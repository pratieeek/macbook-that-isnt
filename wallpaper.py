#!/usr/bin/env python3
"""Generate a sleek 4K macOS-style wallpaper (dark glow + light ribbons)."""
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import math, os
w, h = 3840, 2160
img = Image.new("RGB", (w, h), (8, 8, 24))
glow = Image.new("RGB", (w, h), (0, 0, 0)); d = ImageDraw.Draw(glow)
d.ellipse([-900, -700, 2100, 1200], fill=(80, 30, 150))
d.ellipse([1800, 400, 4800, 2400], fill=(15, 70, 170))
d.ellipse([900, 1200, 3000, 3000], fill=(140, 30, 110))
d.ellipse([2600, -600, 4600, 900], fill=(30, 120, 160))
img = ImageChops.add(img, glow.filter(ImageFilter.GaussianBlur(420)))
overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); od = ImageDraw.Draw(overlay)
for amp, phase, color, width in [(180,0,(168,85,247,90),6),(260,1.2,(96,165,250,70),4),(140,2.4,(236,72,153,60),3)]:
    pts = [(x, h*0.62 + math.sin(x/w*math.pi*2+phase)*amp + math.sin(x/w*math.pi*5+phase)*40) for x in range(0, w+40, 40)]
    od.line(pts, fill=color, width=width)
img = Image.alpha_composite(img.convert("RGBA"), overlay.filter(ImageFilter.GaussianBlur(6))).convert("RGB")
out = os.path.expanduser("~/Pictures/jeeves-wallpaper-4k.jpg")
img.save(out, quality=92)
print("saved", out, img.size)
