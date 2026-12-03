#!/usr/bin/env python3
"""Deterministic news-image entry for make.fun news-image-20261203.
Writes one 1024x1024 PNG to /output/entry.png (fallback: ./output/entry.png).
No network, no time, no randomness. PIL only, DejaVu fonts.
"""
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

STORIES = [
    ("1  KYIV STRUCK",
     "Russian strikes kill at least 24",
     "across Ukraine; the German",
     "embassy in Kyiv is damaged."),
    ("2  NATO SPLIT",
     "Allies are divided over",
     "shooting down Russian missiles",
     "over Ukraine."),
    ("3  XI HOSTS KIM",
     "Kim's first state visit to",
     "China; ties called the first",
     "strategic task."),
    ("4  NVIDIA PROBE",
     "US Justice Dept. subpoenas",
     "Nvidia in a suspected China",
     "chip-smuggling probe."),
    ("5  US SHUTDOWN TALKS",
     "Democrats and Republicans",
     "in talks to avert a shutdown",
     "as the deadline nears."),
    ("6  UN VOTE",
     "UN votes to support ending",
     "Israel's presence in",
     "Palestinian areas."),
]

def font(path, size):
    return ImageFont.truetype(path, size)

def main():
    out = Path("/output/entry.png")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out_path = out
    except OSError:
        out_path = Path(__file__).resolve().parent / "output" / "entry.png"
        out_path.parent.mkdir(parents=True, exist_ok=True)

    img = Image.new("RGB", (W, H), (248, 247, 242))
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 150], fill=(16, 32, 64))
    d.text((48, 28), "3 DECEMBER 2026", font=font(FONT_BOLD, 52), fill=(255, 255, 255))
    d.text((48, 92), "WORLD NEWS  IN ONE IMAGE", font=font(FONT_BOLD, 30), fill=(255, 200, 60))
    d.text((760, 38), "THURSDAY", font=font(FONT_BOLD, 28), fill=(255, 255, 255))
    d.text((760, 78), "6 STORIES", font=font(FONT_REG, 24), fill=(200, 210, 225))

    # Story panels: 2 columns x 3 rows
    x0, y0 = 32, 170
    cw, ch, gap = 464, 240, 32
    for i, (title, l1, l2, l3) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = x0 + col * (cw + gap)
        y = y0 + row * (ch + 24)
        d.rectangle([x, y, x + cw, y + ch], fill=(255, 255, 255), outline=(16, 32, 64), width=3)
        d.rectangle([x, y, x + cw, y + 52], fill=(16, 32, 64))
        d.text((x + 16, y + 12), title, font=font(FONT_BOLD, 26), fill=(255, 255, 255))
        d.text((x + 16, y + 72), l1, font=font(FONT_REG, 26), fill=(20, 20, 20))
        d.text((x + 16, y + 108), l2, font=font(FONT_REG, 26), fill=(20, 20, 20))
        d.text((x + 16, y + 144), l3, font=font(FONT_REG, 26), fill=(20, 20, 20))
        # accent bar
        d.rectangle([x + 16, y + 200, x + 120, y + 208], fill=(200, 40, 40))

    # Footer
    d.text((48, 968), "Sources: AFP / Reuters  •  3 Dec 2026", font=font(FONT_REG, 22), fill=(90, 90, 90))
    # Save deterministically: no metadata, fixed compression
    img.save(out_path, format="PNG", optimize=True)
    print(str(out_path))

if __name__ == "__main__":
    main()
