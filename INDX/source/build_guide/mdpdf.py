"""Small Markdown-to-reportlab renderer for the build guide.

Supports: # / ## / ### headings, paragraphs, - and 1. lists (one nested level), pipe tables,
``` code blocks, > callouts (first bold word becomes the title), **bold**, *italic*, `code`,
[FIG: key | caption] figures, [PAGEBREAK], [PARTS: key, key, ...] part-image grids.
"""
import html
import os
import re

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (CondPageBreak, Image, KeepTogether, PageBreak, Paragraph, Preformatted, Spacer,
                                Table, TableStyle)

INK = colors.HexColor("#1f2933")
MUTED = colors.HexColor("#5b6572")
ACCENT = colors.HexColor("#e8772e")
RULE = colors.HexColor("#d5dae0")
TINT = colors.HexColor("#f3f5f7")
NOTE_BG = colors.HexColor("#fff4ea")
CODE_BG = colors.HexColor("#f1f3f5")

BASE = "Arial"


def styles():
    s = {}
    s["body"] = ParagraphStyle("body", fontName=BASE, fontSize=9.6, leading=13.4, textColor=INK, spaceAfter=5)
    s["h1"] = ParagraphStyle("h1", fontName=BASE + "-Bold", fontSize=21, leading=25, textColor=INK, spaceBefore=2,
                             spaceAfter=8)
    s["h2"] = ParagraphStyle("h2", fontName=BASE + "-Bold", fontSize=13.5, leading=17, textColor=INK, spaceBefore=10,
                             spaceAfter=5)
    s["h3"] = ParagraphStyle("h3", fontName=BASE + "-Bold", fontSize=10.6, leading=14, textColor=INK, spaceBefore=7,
                             spaceAfter=3)
    s["li"] = ParagraphStyle("li", parent=s["body"], spaceAfter=2.5)
    s["cell"] = ParagraphStyle("cell", fontName=BASE, fontSize=8.4, leading=10.6, textColor=INK)
    s["cellh"] = ParagraphStyle("cellh", fontName=BASE + "-Bold", fontSize=8.4, leading=10.6, textColor=colors.white)
    s["cap"] = ParagraphStyle("cap", fontName=BASE + "-Italic", fontSize=8.4, leading=11, textColor=MUTED,
                              spaceBefore=2, spaceAfter=8)
    s["note"] = ParagraphStyle("note", parent=s["body"], spaceAfter=2)
    s["code"] = ParagraphStyle("code", fontName="Courier", fontSize=8.2, leading=10.4, textColor=INK)
    s["partcap"] = ParagraphStyle("partcap", fontName=BASE, fontSize=7.8, leading=9.6, textColor=INK, alignment=1)
    return s


def inline(text):
    t = html.escape(text, quote=False)
    t = re.sub(r"`([^`]+)`", r'<font face="Courier" size="8.6" backColor="#eef1f4">\1</font>', t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<i>\1</i>", t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<link href="\2" color="#b2541a">\1</link>', t)
    return t


class Renderer:
    def __init__(self, figures, parts_dir, width, chapter_hook=None):
        self.s = styles()
        self.figures = figures          # key -> (path, default caption)
        self.parts_dir = parts_dir
        self.W = width
        self.chapter_hook = chapter_hook

    def image(self, path, max_w, max_h):
        w, h = PILImage.open(path).size
        k = min(max_w / w, max_h / h)
        return Image(path, width=w * k, height=h * k)

    def figure(self, key, caption):
        if key not in self.figures:
            raise KeyError("no figure " + key)
        path, cap = self.figures[key]
        img = self.image(path, self.W, 100 * mm)
        frame = Table([[img]], colWidths=[self.W])
        frame.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, RULE), ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                                   ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
        return KeepTogether([Spacer(1, 3), frame, Paragraph(inline(caption or cap), self.s["cap"])])

    def parts_grid(self, keys):
        cols = 4
        cw = self.W / cols
        cells, row = [], []
        for k in keys:
            name, _, label = k.partition("=")
            path = os.path.join(self.parts_dir, name.strip() + ".png")
            img = self.image(path, cw - 6, 34 * mm)
            row.append([img, Paragraph(inline(label.strip() or name.strip()), self.s["partcap"])])
            if len(row) == cols:
                cells.append(row)
                row = []
        if row:
            row += [""] * (cols - len(row))
            cells.append(row)
        t = Table(cells, colWidths=[cw] * cols)
        t.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
                               ("BOX", (0, 0), (-1, -1), 0.6, RULE), ("INNERGRID", (0, 0), (-1, -1), 0.4, RULE),
                               ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
        return [t, Spacer(1, 6)]

    def table(self, rows):
        head, body = rows[0], rows[1:]
        n = len(head)
        data = [[Paragraph(inline(c), self.s["cellh"]) for c in head]]
        data += [[Paragraph(inline(c), self.s["cell"]) for c in r + [""] * (n - len(r))] for r in body]
        # column widths: proportional to the longest text, with floors
        lens = [max(len(r[i]) if i < len(r) else 0 for r in body or rows) for i in range(n)]
        lens = [max(min(L, 42), len(head[i]) + 3, 6) for i, L in enumerate(lens)]
        tot = sum(lens)
        cw = [self.W * L / tot for L in lens]
        # floors: no column narrower than its longest word (so "Qty" and "Bondtech" never break)
        from reportlab.pdfbase.pdfmetrics import stringWidth
        plain = lambda c: re.sub(r"[`*]", "", c)
        need = []
        for i in range(n):
            words = plain(head[i]).split() or [""]
            w = max(stringWidth(x, BASE + "-Bold", 8.4) for x in words)
            for r in body:
                if i < len(r):
                    for x in plain(r[i]).split():
                        w = max(w, stringWidth(x, BASE, 8.4))
            need.append(min(w + 9.5, self.W * 0.45))
        for _ in range(4):
            short = [i for i in range(n) if cw[i] < need[i]]
            if not short:
                break
            extra = sum(need[i] - cw[i] for i in short)
            for i in short:
                cw[i] = need[i]
            rest = [i for i in range(n) if i not in short and cw[i] > need[i]]
            room = sum(cw[i] - need[i] for i in rest)
            for i in rest:
                cw[i] -= extra * (cw[i] - need[i]) / room if room else 0
        t = Table(data, colWidths=cw, repeatRows=1, hAlign="LEFT")
        st = [("BACKGROUND", (0, 0), (-1, 0), INK), ("VALIGN", (0, 0), (-1, -1), "TOP"),
              ("LINEBELOW", (0, 1), (-1, -1), 0.4, RULE), ("BOX", (0, 0), (-1, -1), 0.6, RULE),
              ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
              ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4)]
        for i in range(1, len(data)):
            if i % 2 == 0:
                st.append(("BACKGROUND", (0, i), (-1, i), TINT))
        t.setStyle(TableStyle(st))
        return [t, Spacer(1, 7)]

    def callout(self, lines):
        text = " ".join(l.strip() for l in lines)
        m = re.match(r"\*\*([^*]+)\*\*\s*(.*)", text)
        title, rest = (m.group(1), m.group(2)) if m else ("Note", text)
        warn = title.lower().startswith(("warning", "caution", "stop", "danger"))
        bar = colors.HexColor("#c0392b") if warn else ACCENT
        bg = colors.HexColor("#fdeeee") if warn else NOTE_BG
        p = Paragraph("<b>%s</b>&nbsp;&nbsp;%s" % (inline(title), inline(rest)), self.s["note"])
        t = Table([[p]], colWidths=[self.W])
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg), ("LINEBEFORE", (0, 0), (0, -1), 3, bar),
                               ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                               ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
        return [Spacer(1, 2), t, Spacer(1, 7)]

    def code(self, lines):
        p = Preformatted("\n".join(lines), self.s["code"])
        t = Table([[p]], colWidths=[self.W])
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), CODE_BG), ("BOX", (0, 0), (-1, -1), 0.5, RULE),
                               ("LEFTPADDING", (0, 0), (-1, -1), 7), ("TOPPADDING", (0, 0), (-1, -1), 5),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
        return [t, Spacer(1, 7)]

    def lst(self, items):
        out = []
        for kind, depth, num, text in items:
            ind = 12 + depth * 14
            bullet = ("%s." % num) if kind == "ol" else ("•" if depth == 0 else "–")
            st = ParagraphStyle("l%d" % depth, parent=self.s["li"], leftIndent=ind + 4, bulletIndent=ind - 10)
            out.append(Paragraph(inline(text), st, bulletText=bullet))
        out.append(Spacer(1, 4))
        return out

    def render(self, md):
        lines = md.split("\n")
        out, i, para, items = [], 0, [], []

        def flush_para():
            if para:
                out.append(Paragraph(inline(" ".join(para)), self.s["body"]))
                para.clear()

        def flush_list():
            if items:
                out.extend(self.lst(items))
                items.clear()

        while i < len(lines):
            ln = lines[i]
            st = ln.strip()
            m_li = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", ln)
            if st.startswith("```"):
                flush_para(); flush_list()
                j = i + 1
                block = []
                while j < len(lines) and not lines[j].strip().startswith("```"):
                    block.append(lines[j])
                    j += 1
                out.extend(self.code(block))
                i = j + 1
                continue
            if not st:
                flush_para(); flush_list()
                i += 1
                continue
            if st == "[PAGEBREAK]":
                flush_para(); flush_list()
                out.append(PageBreak())
                i += 1
                continue
            m = re.match(r"^\[FIG:\s*([\w.-]+)\s*(?:\|\s*(.*))?\]$", st)
            if m:
                flush_para(); flush_list()
                out.append(self.figure(m.group(1), m.group(2)))
                i += 1
                continue
            m = re.match(r"^\[PARTS:\s*(.*)\]$", st)
            if m:
                flush_para(); flush_list()
                out.extend(self.parts_grid([k for k in m.group(1).split(";") if k.strip()]))
                i += 1
                continue
            m = re.match(r"^(#{1,3})\s+(.*)$", st)
            if m:
                flush_para(); flush_list()
                lvl, text = len(m.group(1)), m.group(2)
                if lvl == 1:
                    if self.chapter_hook:
                        out.extend(self.chapter_hook(text))
                    out.append(Paragraph(inline(text), self.s["h1"]))
                    out.append(Table([[""]], colWidths=[self.W], rowHeights=[2.2],
                                     style=[("BACKGROUND", (0, 0), (-1, -1), ACCENT)]))
                    out.append(Spacer(1, 8))
                elif lvl == 2:
                    out.append(CondPageBreak(55 * mm))
                    out.append(Paragraph(inline(text), self.s["h2"]))
                else:
                    out.append(CondPageBreak(30 * mm))
                    out.append(Paragraph(inline(text), self.s["h3"]))
                i += 1
                continue
            if st.startswith("|"):
                flush_para(); flush_list()
                rows = []
                while i < len(lines) and lines[i].strip().startswith("|"):
                    cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                    if not all(re.match(r"^:?-{2,}:?$", c) for c in cells):
                        rows.append(cells)
                    i += 1
                out.extend(self.table(rows))
                continue
            if st.startswith(">"):
                flush_para(); flush_list()
                block = []
                while i < len(lines) and lines[i].strip().startswith(">"):
                    block.append(lines[i].strip()[1:].strip())
                    i += 1
                out.extend(self.callout(block))
                continue
            if m_li:
                flush_para()
                depth = 1 if len(m_li.group(1).replace("\t", "    ")) >= 2 else 0
                kind = "ol" if m_li.group(2)[0].isdigit() else "ul"
                num = m_li.group(2)[:-1] if kind == "ol" else ""
                text = m_li.group(3)
                # continuation lines (indented, not a new item)
                j = i + 1
                while j < len(lines) and lines[j].strip() and not re.match(r"^\s*([-*]|\d+\.)\s+", lines[j]) \
                        and lines[j].startswith("  ") and not lines[j].strip().startswith(("|", ">", "[", "```")):
                    text += " " + lines[j].strip()
                    j += 1
                items.append((kind, depth, num, text))
                i = j
                continue
            flush_list()
            para.append(st)
            i += 1
        flush_para(); flush_list()
        return out
