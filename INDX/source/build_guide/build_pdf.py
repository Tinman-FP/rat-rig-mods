"""Build the INDX conversion build guide PDF.
usage: python3 build_pdf.py <guide dir> <out.pdf>"""
import json
import os
import sys

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, Image, NextPageTemplate, PageBreak, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle)
from reportlab.platypus.tableofcontents import TableOfContents

G, OUT = sys.argv[1], sys.argv[2]
sys.path.insert(0, G)

FONTS = "/System/Library/Fonts/Supplemental/"
pdfmetrics.registerFont(TTFont("Arial", FONTS + "Arial.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Bold", FONTS + "Arial Bold.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Italic", FONTS + "Arial Italic.ttf"))
pdfmetrics.registerFont(TTFont("Arial-BoldItalic", FONTS + "Arial Bold Italic.ttf"))
from reportlab.lib.fonts import addMapping  # noqa: E402
addMapping("Arial", 0, 0, "Arial")
addMapping("Arial", 1, 0, "Arial-Bold")
addMapping("Arial", 0, 1, "Arial-Italic")
addMapping("Arial", 1, 1, "Arial-BoldItalic")

import mdpdf  # noqa: E402
from mdpdf import ACCENT, INK, MUTED, RULE  # noqa: E402

PW, PH = letter
M = 18 * mm
W = PW - 2 * M
TITLE = "Rat Rig V-Core 4.1 500 · 12 mm CoreXY + Bondtech INDX"
DATE = "7 December 2026"

figs = json.load(open(os.path.join(G, "figures.json")))
FIGS = {k: (os.path.join(G, v["file"]), v.get("caption", "")) for k, v in figs.items()}


class Doc(BaseDocTemplate):
    def __init__(self, path):
        super().__init__(path, pagesize=letter, leftMargin=M, rightMargin=M, topMargin=20 * mm, bottomMargin=17 * mm,
                         title="INDX Conversion Build Guide", author="Tinman",
                         subject="V-Core 4.1 500 IDEX to 12 mm CoreXY with Bondtech INDX: build and INDX setup",
                         creator="SolidCraft renders; reportlab")
        body = Frame(M, 17 * mm, W, PH - 37 * mm, id="body", leftPadding=0, rightPadding=0, topPadding=0,
                     bottomPadding=0)
        cover = Frame(0, 0, PW, PH, id="cover", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate("cover", [cover], onPage=self.draw_cover),
                               PageTemplate("body", [body], onPageEnd=self.draw_body)])
        self.part = ""

    def afterFlowable(self, f):
        if isinstance(f, Paragraph):
            st = f.style.name
            if st == "h1":
                txt = f.getPlainText()
                if txt != "Contents":
                    self.notify("TOCEntry", (0, txt, self.page))
                self.part = txt
            elif st == "h2":
                self.notify("TOCEntry", (1, f.getPlainText(), self.page))

    def draw_cover(self, c, doc):
        c.saveState()
        c.setFillColor(colors.HexColor("#1f2933"))
        c.rect(0, PH - 92 * mm, PW, 92 * mm, fill=1, stroke=0)
        c.setFillColor(ACCENT)
        c.rect(0, PH - 94.2 * mm, PW, 2.2 * mm, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont("Arial-Bold", 30)
        c.drawString(M, PH - 38 * mm, "INDX Conversion")
        c.drawString(M, PH - 50 * mm, "Build Guide")
        c.setFont("Arial", 12.5)
        c.drawString(M, PH - 63 * mm, "Rat Rig V-Core 4.1 500: IDEX to single-carriage 12 mm CoreXY")
        c.drawString(M, PH - 70 * mm, "with a Bondtech INDX Smart Head and five tools")
        c.setFont("Arial", 9.5)
        c.setFillColor(colors.HexColor("#c9d1da"))
        c.drawString(M, PH - 82 * mm, "Part 1: building the gantry   ·   Part 2: INDX setup on this machine   ·   " + DATE)
        path = FIGS["cover"][0]
        from PIL import Image as P
        w, h = P.open(path).size
        box_w, box_h = PW - 2 * M, PH - 94 * mm - 40 * mm
        k = min(box_w / w, box_h / h)
        c.drawImage(path, (PW - w * k) / 2, 30 * mm + (box_h - h * k) / 2, w * k, h * k, mask="auto")
        c.setFillColor(MUTED)
        c.setFont("Arial", 8.2)
        c.drawString(M, 18 * mm, "Images rendered in SolidCraft from assembly/Rat Rig Vcore 4.1 INDX Core XY.solidcraft.")
        c.drawString(M, 13.5 * mm, "Development design: checked in CAD only, not yet built. The Kalico config is a draft, checked offline.")
        c.restoreState()

    def draw_body(self, c, doc):
        c.saveState()
        c.setStrokeColor(RULE)
        c.setLineWidth(0.6)
        c.line(M, PH - 13 * mm, PW - M, PH - 13 * mm)
        c.setFont("Arial", 7.8)
        c.setFillColor(MUTED)
        c.drawString(M, PH - 11 * mm, TITLE)
        c.drawRightString(PW - M, PH - 11 * mm, self.part or "Build guide")
        c.line(M, 12 * mm, PW - M, 12 * mm)
        c.drawString(M, 8 * mm, "Draft: CAD-checked, not yet built · " + DATE)
        c.drawRightString(PW - M, 8 * mm, "Page %d" % doc.page)
        c.restoreState()


def main():
    doc = Doc(OUT)
    r = mdpdf.Renderer(FIGS, os.path.join(G, "img", "parts"), W)
    story = [NextPageTemplate("body"), Spacer(1, 1), PageBreak()]
    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle("t0", fontName="Arial-Bold", fontSize=10.5, leading=15, textColor=INK, spaceBefore=6),
        ParagraphStyle("t1", fontName="Arial", fontSize=9.4, leading=12.5, leftIndent=14, textColor=INK)]
    story += [Paragraph("Contents", r.s["h1"]),
              Table([[""]], colWidths=[W], rowHeights=[2.2], style=[("BACKGROUND", (0, 0), (-1, -1), ACCENT)]),
              Spacer(1, 8), toc, PageBreak()]
    for f in ("gantry.md", "indx.md", "appendix.md"):
        p = os.path.join(G, f)
        if os.path.exists(p):
            story += r.render(open(p).read())
            story.append(PageBreak())
    if isinstance(story[-1], PageBreak):
        story.pop()
    doc.multiBuild(story)
    print("wrote", OUT)


main()
