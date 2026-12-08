"""Render the build-guide figures through one warm headless SolidCraft MCP session.

usage: python3 render_mcp.py <guide dir> [figure keys...]
Needs <guide dir>/mcp_info.json (from `solidcraft-cli mcp --headless --http ... --http-info-file`),
bodies.json (names) and fig_specs.py. Fetches every body's bounding box once into bbox.json.

Per figure: hide the bodies of later steps (and anything the spec adds), grey out printed parts that are
not this figure's subject, colour the subject orange (second and third groups blue and green), render,
then undo every change so the next figure starts from the design as saved."""
import json
import math
import os
import re
import sys
import time

G = sys.argv[1]
ONLY = sys.argv[2:]
sys.path.insert(0, G)
from mcp_client import MCP  # noqa: E402

ORANGE, BLUE, GREEN, MUTED = "#e8772e", "#2f7fd1", "#2e9e5b", "#b9c1c9"
info = json.load(open(os.path.join(G, "mcp_info.json")))
m = MCP(info["url"], info["token"])

bpath = os.path.join(G, "bbox.json")
if not os.path.exists(bpath):
    t = time.time()
    r = json.loads(m.text("measure", {"summary": True}))
    bb = {b["name"]: [b["bbox"]["min"], b["bbox"]["max"]] for b in r["bodies"] if b.get("bbox")}
    json.dump(bb, open(bpath, "w"))
    print("bboxes", len(bb), "in %.0f s" % (time.time() - t), flush=True)
BBOX = json.load(open(bpath))
NAMES = list(BBOX)
base = lambda s: re.sub(r" \(\d+\)$", "", s)

GROUPS = {  # build step -> regex on the base name
    3: r"^NEW bed spacer",
    4: r"^PPS-CF rear_corner_|^MOTOR [AB]|^BEARING 625ZZ|^PULLEY 20T|^IDLER smooth (C_|R1_|R2_)",
    5: r"^PPS-CF front_idler_|^IDLER smooth F_",
    6: r"^PPS-CF joint_|^IDLER (toothed|smooth) J_",
    7: r"^PPS-CF carriage$|^INDX Smart Head|^INDX tool T0 \(on head\)",
    8: r"^BELT [AB]|^PPS-CF carriage clamp cap",
    9: r"^PPS-CF (dock_bracket|station_bracket|station_cradle|purge_bucket)_|^INDX dock|^INDX tool T\d \(parked\)"
       r"|^STATION rail|^WIPER",
    10: r"^PPS-CF ptfe_coupler_block|^PTFE tube|^PPS-CF chain_|^CABLE CHAIN",
    11: r"^PPS-CF deck_foot|^SPOOL DECK|^DRYER|^PTFE feed",
}
TOPHAT = r"^TOP HAT|^LID"
PANELS = r"^STOCK Panel Assembly"
PRINTED = r"^PPS-CF |^NEW bed spacer"


def members(rx):
    if not rx:
        return []
    r = re.compile(rx)
    return [n for n in NAMES if r.search(base(n))]


def bbox_of(names):
    bs = [BBOX[n] for n in names if n in BBOX]
    lo = [min(b[0][i] for b in bs) for i in range(3)]
    hi = [max(b[1][i] for b in bs) for i in range(3)]
    return lo, hi


def axes(yaw, pitch):
    d = (math.sin(yaw) * math.cos(pitch), math.cos(yaw) * math.cos(pitch), -math.sin(pitch))
    r = (d[1], -d[0], 0.0)  # d x z
    n = math.hypot(r[0], r[1]) or 1.0
    r = (r[0] / n, r[1] / n, 0.0)
    u = (r[1] * d[2] - r[2] * d[1], r[2] * d[0] - r[0] * d[2], r[0] * d[1] - r[1] * d[0])  # r x d
    return d, r, u


def camera(names, yaw, pitch, w, h, margin=1.15, target=None):
    """Orthographic camera framing the bodies' boxes. SolidCraft's ortho view shows 0.8 x distance mm
    of height (measured on a 40 x 30 mm box)."""
    lo, hi = bbox_of(names)
    _, r, u = axes(yaw, pitch)
    corners = [(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
    pr = [sum(c[i] * r[i] for i in range(3)) for c in corners]
    pu = [sum(c[i] * u[i] for i in range(3)) for c in corners]
    c = target or [(lo[i] + hi[i]) / 2 for i in range(3)]
    if not target:  # centre on the projected box, not the 3D centre
        cr, cu = (max(pr) + min(pr)) / 2, (max(pu) + min(pu)) / 2
        c0r = sum(c[i] * r[i] for i in range(3))
        c0u = sum(c[i] * u[i] for i in range(3))
        c = [c[i] + (cr - c0r) * r[i] + (cu - c0u) * u[i] for i in range(3)]
    span_h = (max(pu) - min(pu)) * margin
    span_w = (max(pr) - min(pr)) * margin * h / w
    dist = max(span_h, span_w, 60.0) / 0.8
    return {"target": [round(v, 2) for v in c], "yaw": yaw, "pitch": pitch, "distance": round(dist, 1), "fov": 0}


FIGS = {}


def fig(key, step, hi=None, hi2=None, hi3=None, yaw=0.6, pitch=0.4, margin=1.15, frame=None, target=None,
        hide=(), show_only=None, hide_fn=None, view=None, cam=None, w=1500, h=1000, mute=True, markers=None, alpha=()):
    FIGS[key] = dict(step=step, hi=hi, hi2=hi2, hi3=hi3, yaw=yaw, pitch=pitch, margin=margin, frame=frame,
                     target=target, hide=hide, show_only=show_only, hide_fn=hide_fn, view=view, cam=cam, w=w, h=h,
                     mute=mute, markers=markers, alpha=alpha)


exec(open(os.path.join(G, "fig_specs.py")).read())


def ex(cmd, params):
    return m.text("execute", {"command": cmd, "params": params})


def run(key):
    f = FIGS[key]
    t0 = time.time()
    changes = 0
    hid = set()
    for s, rx in GROUPS.items():
        if s > f["step"]:
            hid.update(members(rx))
    if f["step"] < 11:
        hid.update(members(TOPHAT))
    for rx in f["hide"]:
        hid.update(members(rx))
    if f["hide_fn"]:
        protect = set(members(f["hi"]) + members(f["hi2"]) + members(f["hi3"]) + members(f["frame"]))
        hid.update(n for n in NAMES if n not in protect and f["hide_fn"](n, BBOX[n]))
    hi = [n for n in members(f["hi"]) if n not in hid]
    hi2 = [n for n in members(f["hi2"]) if n not in hid]
    hi3 = [n for n in members(f["hi3"]) if n not in hid]
    added = []
    try:
        for i, mk in enumerate(f["markers"] or []):  # ("cyl", x, y, z, r, h, col) or ("box", cx, cy, cz, L, W, H, col)
            nm = "GUIDE MARK %d" % i
            if mk[0] == "cyl":
                ex("solid.cylinder", {"radius": str(mk[4]), "height": str(mk[5]), "base": list(mk[1:4]), "body_name": nm})
            else:
                ex("solid.box", {"center": list(mk[1:4]), "length": str(mk[4]), "width": str(mk[5]),
                                 "height": str(mk[6]), "body_name": nm})
            changes += 1
            added.append((nm, mk[-1]))
        if f["show_only"]:
            keep = [n for n in members(f["show_only"]) if n not in hid] + [a[0] for a in added]
            ex("browser.visibility", {"visible": True, "isolate": True, "items": keep})
            changes += 1
        elif hid:
            ex("browser.visibility", {"visible": False, "items": sorted(hid)})
            changes += 1
        if f["mute"]:
            subj = set(hi + hi2 + hi3)
            grey = [n for n in members(PRINTED) if n not in hid and n not in subj]
            if f["show_only"]:
                keep_set = set(members(f["show_only"]))
                grey = [n for n in grey if n in keep_set]
            if grey:
                ex("appearance.assign", {"bodies": grey, "color": MUTED})
                changes += 1
        for names, col in ((hi, ORANGE), (hi2, BLUE), (hi3, GREEN)):
            if names:
                ex("appearance.assign", {"bodies": names, "color": col})
                changes += 1
        for rx, col, op in f["alpha"]:  # see-through bodies: (regex, colour, opacity)
            names = [n for n in members(rx) if n not in hid]
            if names:
                ex("appearance.assign", {"bodies": names, "color": col, "opacity": op})
                changes += 1
        for col in (ORANGE, BLUE, GREEN):
            mk = [n for n, c in added if c == col]
            if mk:
                ex("appearance.assign", {"bodies": mk, "color": col})
                changes += 1
        args = {"width": f["w"], "height": f["h"], "grid": False, "axes": False}
        if f["view"]:
            args["view"] = f["view"]
        elif f["cam"]:
            args["camera"] = f["cam"]
        else:
            frame = members(f["frame"]) if f["frame"] else (hi + hi2 + hi3)
            args["camera"] = camera(frame, f["yaw"], f["pitch"], f["w"], f["h"], f["margin"], f["target"])
        out = os.path.join(G, "img", "steps", key + ".png")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        m.png(args, out)
        print("ok   %-14s %4d hidden %3d subject %5.0f s  %s" % (
            key, len(hid), len(hi + hi2 + hi3), time.time() - t0, json.dumps(args.get("camera", args.get("view")))),
            flush=True)
    finally:
        undone = []
        for _ in range(changes):
            undone.append(json.loads(m.text("undo", {})).get("undone"))
        if changes:
            print("     undone:", undone, flush=True)


keys = [k for k in FIGS if not ONLY or k in ONLY]
for k in keys:
    try:
        run(k)
    except Exception as e:  # keep going; report at the end
        print("FAIL %s %s" % (k, str(e)[:900]), flush=True)
