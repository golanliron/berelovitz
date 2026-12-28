# Writes partners/clean/*: every partner logo on a transparent background, trimmed to its content.
# Originals in partners/ are never touched. Prints width/height per file for make_v3.py.
import os, re, json, io
import hashlib, struct
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(SITE, "partners"); DST = os.path.join(SRC, "clean")
os.makedirs(DST, exist_ok=True)
sizes = {}
def clean_raster(path, out):
    from PIL import Image, ImageDraw, ImageFilter, ImageChops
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
def _measure(path):
    """width, height without any library (png / jpg / webp / svg)."""
    b = open(path, "rb").read()
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", b[16:24])
    if b[:4] == b"RIFF" and b[8:12] == b"WEBP":
        if b[12:16] == b"VP8X":
            return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
        if b[12:16] == b"VP8L":
            n = int.from_bytes(b[21:25], "little"); return 1 + (n & 0x3FFF), 1 + ((n >> 14) & 0x3FFF)
        w, h = struct.unpack("<HH", b[26:30]); return w & 0x3FFF, h & 0x3FFF
    if b[:2] == b"\xff\xd8":
        i = 2
        while i < len(b) - 9:
            if b[i] != 0xFF: i += 1; continue
            m = b[i + 1]
            if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
                h, w = struct.unpack(">HH", b[i + 5:i + 9]); return w, h
            i += 1 if m == 0xFF else 2 if (0xD0 <= m <= 0xD9 or m == 1) else 2 + struct.unpack(">H", b[i + 2:i + 4])[0]
    m = re.search(rb'viewBox="([\d.\s-]+)"', b)
    if m:
        v = m.group(1).split(); return float(v[2]), float(v[3])
    raise ValueError("cannot measure " + path)
def uploaded(rel):
    """A logo that was uploaded or chosen in the admin. Never stops the build: when the background
    cannot be cleaned (no Pillow, white artwork), the file is shown as it is, in the right size."""
    p = os.path.join(SITE, *rel.split("/")); name, ext = os.path.splitext(os.path.basename(p))
    tag = "up-" + hashlib.sha1(rel.encode("utf-8")).hexdigest()[:10]
    if ext.lower() != ".svg":
        out = os.path.join(DST, tag + ".png")
        try:
            w, h = clean_raster(p, out)
            if w >= 8 and h >= 8: return (tag + ".png", w, h)
        except Exception as e:
            print("logo kept as is:", rel, type(e).__name__)
    import shutil
    shutil.copyfile(p, os.path.join(DST, tag + ext.lower()))
    return (tag + ext.lower(),) + tuple(_measure(p))
def save(d):
    json.dump(d, io.open(os.path.join(HERE, "logo-sizes.json"), "w", encoding="utf-8", newline="\n"), indent=0)
def main():
    sizes.update({k: v for k, v in json.load(io.open(os.path.join(HERE, "logo-sizes.json"), encoding="utf-8")).items() if "/" in k})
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
    save(sizes)
    for k, v in sizes.items(): print(k, "->", v)

if __name__ == "__main__":
    main()
