# -*- coding: utf-8 -*-
"""Preview only: the home page with Beri's photograph in the top banner instead of the film.
Reads the built home.html and writes home-beri-preview.html (noindex, not linked from anywhere).
Run after make_v3.py:  python tools/v3/make_beri_preview.py
"""
import io, os, re
from PIL import Image, ImageOps

SITE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC, OUT, IMG = "home.html", "home-beri-preview.html", "beri-banner-bw.jpg"

def photo():
    im = Image.open(os.path.join(SITE, "beri-hero-wide-2026.jpg")).convert("RGB")
    im = im.crop((0, 0, 1400, im.size[1]))          # drop the dark smudge on the far edge
    im = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=0.5)
    im.save(os.path.join(SITE, IMG), quality=86, optimize=True, progressive=True)

CSS = """
<style id="beri-banner">
/* preview: Beri's photograph in the opening instead of the film */
.hero-film{background:var(--purple)!important}
.hero-film .hero-beri{position:absolute;z-index:0;top:76px;bottom:0;left:0;width:min(48%,calc(100svh * .74));
  background:url(__IMG__) 50% 0/cover no-repeat;opacity:.9;
  -webkit-mask-image:linear-gradient(to right,#000 46%,transparent 100%),linear-gradient(to top,transparent 0,#000 34%);
  -webkit-mask-composite:source-in;mask-image:linear-gradient(to right,#000 46%,transparent 100%),linear-gradient(to top,transparent 0,#000 34%);mask-composite:intersect}
body.lang-en .hero-film .hero-beri{left:auto;right:0;transform:scaleX(1);
  -webkit-mask-image:linear-gradient(to left,#000 46%,transparent 100%),linear-gradient(to top,transparent 0,#000 34%);
  mask-image:linear-gradient(to left,#000 46%,transparent 100%),linear-gradient(to top,transparent 0,#000 34%)}
.hero-film .hero-veil,body.lang-en .hero-film .hero-veil{background:linear-gradient(to bottom,rgba(53,45,74,.5) 0,rgba(53,45,74,0) 20%),rgba(53,45,74,.12)!important}
.hero-film .hero-beri-cap{position:absolute;z-index:2;bottom:clamp(86px,10vw,170px);left:clamp(20px,3vw,56px);margin:0;font-family:'Assistant',system-ui,sans-serif;font-size:15px;letter-spacing:.04em;color:rgba(243,240,232,.86)}
body.lang-en .hero-film .hero-beri-cap{left:auto;right:clamp(20px,3vw,56px)}

.hero-beri-cap .he{direction:rtl;unicode-bidi:isolate}
body.lang-en .hero-film .hero-beri{width:min(42%,calc(100svh * .66))}
.hero-beri-cap .en,body.lang-en .hero-beri-cap .he{display:none}body.lang-en .hero-beri-cap .en{display:inline}
@media(max-width:760px){
.hero-film .hero-beri,body.lang-en .hero-film .hero-beri{left:0;right:0;width:100%;top:0;bottom:auto;top:0;height:58svh;background-position:50% 12%;
  -webkit-mask-image:linear-gradient(to top,transparent 0,#000 42%);mask-image:linear-gradient(to top,transparent 0,#000 42%)}
.hero-film .hero-beri-cap{display:none}}
</style>
""".replace("__IMG__", IMG)

def main():
    photo()
    doc = io.open(os.path.join(SITE, SRC), encoding="utf-8").read()
    doc, n = re.subn(r'<video class="hero-video".*?</video>',
        '<div class="hero-beri" role="img" aria-label="ברי ברלוביץ׳ ז״ל, מייסד הקרן"></div>'
        '<p class="hero-beri-cap"><span class="he">ברי ברלוביץ׳ ז״ל · <bdi dir="ltr">1938–2022</bdi></span><span class="en" dir="ltr">Barry Berelowitz · 1938–2022</span></p>',
        doc, count=1, flags=re.S)
    assert n == 1, "hero video not found"
    doc = doc.replace("</head>", '<meta name="robots" content="noindex">\n' + CSS + "</head>", 1)
    io.open(os.path.join(SITE, OUT), "w", encoding="utf-8", newline="\n").write(doc)
    print("wrote", OUT)

if __name__ == "__main__":
    main()
