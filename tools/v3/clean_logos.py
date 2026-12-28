# Writes partners/clean/*: every partner logo on a transparent background, trimmed to its content.
# Originals in partners/ are never touched. Prints width/height per file for make_v3.py.
import os, re, json, io
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import os
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(SITE, "partners"); DST = os.path.join(SRC, "clean")
os.makedirs(DST, exist_ok=True)
sizes = {}
def clean_raster(path, out):
    im = Image.open(path).convert("RGBA")
    w, h = im.size
    # flatten on white, find near-white, flood from a 1px white border so only edge-connected white goes
    flat = Image.alpha_composite(Image.new("RGBA", im.size, (255,255,255,255)), im).convert("RGB")
    near = flat.convert("L").point(lambda v: 255 if v > 238 else 0)
    mn = Image.merge("RGB", flat.split())
    r, g, b = flat.split()
    darkest = ImageChops.darker(ImageChops.darker(r, g), b).point(lambda v: 255 if v > 232 else 0)
    canvas = Image.new("L", (w + 2, h + 2), 255)
    canvas.paste(darkest, (1, 1))
    ImageDraw.floodfill(canvas, (0, 0), 128)
    bg = canvas.crop((1, 1, w + 1, h + 1)).point(lambda v: 255 if v == 128 else 0)
    keep = ImageChops.invert(bg).filter(ImageFilter.GaussianBlur(0.7))
    alpha = ImageChops.darker(im.split()[3], keep)
    im.putalpha(alpha)
    bb = alpha.point(lambda v: 255 if v > 24 else 0).getbbox()
    im = im.crop(bb)
    im.save(out, optimize=True)
    return im.size
for f in sorted(os.listdir(SRC)):
    p = os.path.join(SRC, f)
    if os.path.isdir(p): continue
    name, ext = os.path.splitext(f)
    if ext.lower() not in (".svg", ".png", ".jpg", ".jpeg", ".webp", ".gif"): continue  # README.md, logos.html
    if ext.lower() == ".svg":
        s = io.open(p, encoding="utf-8").read()
        if name in ("bnai-zion", "spca"):  # white artwork made for dark backgrounds: white becomes the brand plum
            s = re.sub(r"(?i)#fff(fff)?\b", "#352D4A", s)
        if name == "bnai-zion":
            s = s.replace('viewBox="0 0 595.28 154.44"', 'viewBox="32.5 29.3 541.5 94.9"', 1)
        io.open(os.path.join(DST, f), "w", encoding="utf-8", newline="\n").write(s)
        vb = re.search(r'viewBox="([\d.\s-]+)"', s).group(1).split()
        sizes[f] = (f, float(vb[2]), float(vb[3]))
    else:
        out = name + ".png"
        sizes[f] = (out,) + clean_raster(p, os.path.join(DST, out))
# Hadassah Neurim: the .svg the admin points to is only a decorative line, the real logo is the .png beside it
sizes["hadassah-neurim.svg"] = sizes["hadassah-neurim.png"]
json.dump(sizes, open(os.path.join(os.path.dirname(__file__), "logo-sizes.json"), "w"), indent=0)
for k, v in sizes.items(): print(k, "->", v)
