#!/usr/bin/env python3
"""Regenerate the logo assets. Needs Pillow (pip install pillow). Pillow is NOT needed to use bionic-prose.
Writes .claude-plugin/icon.png (1024x1024) and docs/logo.svg."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = "C:/Windows/Fonts" if os.name == "nt" else "/usr/share/fonts/truetype/dejavu"
BOLD = os.path.join(FONTS, "arialbd.ttf" if os.name == "nt" else "DejaVuSans-Bold.ttf")
LIGHT = os.path.join(FONTS, "arial.ttf" if os.name == "nt" else "DejaVuSans.ttf")

S = 1024
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rounded_rectangle((0, 0, S - 1, S - 1), radius=210, fill=(17, 24, 39, 255))
SIZE = 260
fb, fl = ImageFont.truetype(BOLD, SIZE), ImageFont.truetype(LIGHT, SIZE)
w1, w2 = d.textlength("PR", font=fb), d.textlength("ose", font=fl)
x = (S - (w1 + w2)) / 2
base = 600                                    # shared baseline so both parts line up
d.text((x, base), "PR", font=fb, fill=(255, 255, 255, 255), anchor="ls")
d.text((x + w1, base), "ose", font=fl, fill=(148, 163, 184, 255), anchor="ls")
d.rounded_rectangle((x, base + 50, x + w1, base + 72), radius=11, fill=(59, 130, 246, 255))   # accent bar under the bold part
out = os.path.join(ROOT, ".claude-plugin", "icon.png")
img.save(out)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512" role="img" aria-label="bionic-prose">
  <rect width="512" height="512" rx="105" fill="#111827"/>
  <text x="256" y="300" font-family="Arial, Helvetica, sans-serif" font-size="130" text-anchor="middle">
    <tspan font-weight="700" fill="#ffffff">PR</tspan><tspan font-weight="400" fill="#94a3b8">ose</tspan>
  </text>
  <rect x="128" y="325" width="116" height="11" rx="5.5" fill="#3b82f6"/>
</svg>
'''
open(os.path.join(ROOT, "docs", "logo.svg"), "w", encoding="utf-8").write(svg)
print("wrote", out, img.size)
