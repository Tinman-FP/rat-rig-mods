"""Join the left/right figure pairs, convert every step figure to JPEG and write figures.json.

usage: python3 finish_figs.py <guide dir>"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

G = sys.argv[1]
S = os.path.join(G, "img", "steps")
J = os.path.join(G, "img", "jpg")
os.makedirs(J, exist_ok=True)
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 34)


def pair(key, left, right, labels=("Left", "Right")):
    a, b = Image.open(os.path.join(S, left)).convert("RGB"), Image.open(os.path.join(S, right)).convert("RGB")
    gap = 12
    out = Image.new("RGB", (a.width + b.width + gap, max(a.height, b.height)), "white")
    out.paste(a, (0, 0))
    out.paste(b, (a.width + gap, 0))
    d = ImageDraw.Draw(out)
    for x, t in ((20, labels[0]), (a.width + gap + 20, labels[1])):
        l, tp, r, bt = d.textbbox((x + 12, 22), t, font=font)
        d.rounded_rectangle((l - 12, tp - 9, r + 12, bt + 9), radius=8, fill=(255, 255, 255), outline=(213, 218, 224))
        d.text((x + 12, 22), t, fill=(31, 41, 51), font=font)
    out.save(os.path.join(S, key + ".png"))


pair("s5_front", "s5_front_L.png", "s5_front_R.png", ("Left front", "Right front"))
pair("s6_joints", "s6_joints_L.png", "s6_joints_R.png", ("Left joint", "Right joint"))

keys = ["cover", "overview", "s2_stripped", "s3_bed", "s4_left", "s4_right", "s5_front", "s6_joints", "s7_carriage",
        "s8_belts", "s9_docks", "s9_station", "s10_tubes", "s10_chain", "s11_deck", "i_head", "i_docks",
        "i_dock_side", "i_tubes", "i_chain", "i_front_plan", "i_station_top", "i_bed_plan"]
src = {k: os.path.join(S, k + ".png") for k in keys}
src["overview"] = os.path.join(G, "img", "test", "sc_view1.png")
figs, missing = {}, []
for k in keys:
    if not os.path.exists(src[k]):
        missing.append(k)
        continue
    out = os.path.join(J, k + ".jpg")
    Image.open(src[k]).convert("RGB").save(out, quality=88, optimize=True)
    figs[k] = {"file": os.path.relpath(out, G)}
json.dump(figs, open(os.path.join(G, "figures.json"), "w"), indent=1)
print(len(figs), "figures;", "missing: " + ", ".join(missing) if missing else "none missing")
