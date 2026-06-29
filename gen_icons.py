#!/usr/bin/env python3
"""Generate app icons (green marathon badge). Re-run if you change the look:
   python gen_icons.py
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

HERE = Path(__file__).parent
GREEN = (46, 158, 91)   # matches the "today" green theme
WHITE = (255, 255, 255)

def font(sz):
    for p in (r"C:\Windows\Fonts\arialbd.ttf", "/Library/Fonts/Arial Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        try: return ImageFont.truetype(p, sz)
        except OSError: continue
    return ImageFont.load_default()

def draw(size):
    img = Image.new("RGB", (size, size), GREEN)
    d = ImageDraw.Draw(img)
    big = font(int(size * 0.46))
    d.text((size/2, size*0.43), "42", font=big, fill=WHITE, anchor="mm")
    small = font(int(size * 0.13))
    d.text((size/2, size*0.74), "MARATHON", font=small, fill=WHITE, anchor="mm")
    return img

for sz, name in [(192, "icon-192.png"), (512, "icon-512.png"), (180, "apple-touch-icon.png")]:
    draw(sz).save(HERE / name)
    print("wrote", name)
