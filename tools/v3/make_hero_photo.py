# -*- coding: utf-8 -*-
"""Builds beri-hero-wide-2026.jpg (the hero photo of home-v3) from the original photo.
The original is soft, so we sharpen at three scales and add a very fine grain.
Run: python tools/v3/make_hero_photo.py "C:/Users/golan/Downloads/Dad photo - new.jpg"
"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter

SITE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = Image.open(sys.argv[1]).convert("RGB").crop((0, 80, 4952, 5878))
im = src.resize((1700, 1990), Image.LANCZOS)
im = im.filter(ImageFilter.UnsharpMask(radius=24, percent=20, threshold=0))   # local contrast
im = im.filter(ImageFilter.UnsharpMask(radius=5, percent=135, threshold=1))   # detail
im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=95, threshold=1))  # fine edges
a = np.asarray(im).astype(np.float32)
g = np.random.default_rng(7).normal(0, 5.0, a.shape[:2]).astype(np.float32)
g = np.asarray(Image.fromarray(np.clip(g + 128, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) - 128
im = Image.fromarray(np.clip(a + g[..., None] * 1.4, 0, 255).astype(np.uint8))
im.save(os.path.join(SITE, "beri-hero-wide-2026.jpg"), quality=80, optimize=True, progressive=True)
print("beri-hero-wide-2026.jpg", im.size)
