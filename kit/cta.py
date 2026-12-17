#!/usr/bin/env python3
"""Make the Dr NIYO phone-number CTA card.
usage: python3 cta.py <primary_hex> <accent_hex> <ink_hex> out.png
"""
import sys
from PIL import Image, ImageDraw, ImageFont
primary, accent, ink, out = sys.argv[1:5]
F = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
W, H = 1020, 300
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, W - 1, H - 1], radius=48, fill=primary)
d.rounded_rectangle([40, 40, 260, 260], radius=36, fill=accent)
d.rounded_rectangle([110, 75, 190, 225], radius=14, outline=ink, width=10)
d.ellipse([140, 200, 160, 215], fill=ink)
d.text((300, 62), "Call / WhatsApp", font=ImageFont.truetype(F, 52), fill=accent)
d.text((300, 135), "+91 81293 68559", font=ImageFont.truetype(F, 84), fill='white')
im.save(out)
