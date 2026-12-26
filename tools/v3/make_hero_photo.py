# -*- coding: utf-8 -*-
"""Builds beri-hero-wide-2026.jpg (the hero photo of home-v3) from the original photo.
The original is soft. Keep it natural: gentle sharpening only, and show it small on the page.
Run: python tools/v3/make_hero_photo.py "C:/Users/golan/Downloads/Dad photo - new.jpg"
"""
import os, sys
from PIL import Image, ImageFilter

SITE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = Image.open(sys.argv[1]).convert("RGB").crop((0, 80, 4952, 5878))
im = src.resize((1700, 1990), Image.LANCZOS)
im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))  # gentle only: strong sharpening looked worse (Liron, 26.12)
im.save(os.path.join(SITE, "beri-hero-wide-2026.jpg"), quality=80, optimize=True, progressive=True)
print("beri-hero-wide-2026.jpg", im.size)
