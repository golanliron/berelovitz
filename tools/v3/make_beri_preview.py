# -*- coding: utf-8 -*-
"""Preview only: the home page with Beri's photograph in the top banner instead of the film.
Reads the built home.html and writes home-beri-preview.html (noindex, not linked from anywhere).
Run after make_v3.py:  python tools/v3/make_beri_preview.py
"""
import io, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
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
body .hero-film .lead{color:#fff;font-weight:500}
body .hero-film .lead strong{font-weight:700}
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
    # Barry already opens the page, so "In memory of Barry" moves to the end, just before the partners strip
    a = doc.index('<!-- ===================== STORY'); w = doc.index('<!-- ===================== 1 \u00b7 HOW WE WORK')
    b = doc.index('<!-- ===================== PARTNERS')
    assert a < w < b
    block = doc[a:w]
    m = re.search(r'<svg class="thread[^>]*>.*?</svg>\s*', block, re.S)
    assert m
    block = m.group(0).rstrip() + "\n" + block[:m.start()].rstrip() + "\n\n"   # the pen line opens the story again
    doc = doc[:a] + doc[w:b] + block + doc[b:]
    # the banner button now leads to Barry's page, with the menu's own label (Liron 30.12)
    doc, n1 = re.subn(r'heroBtn:"הכירו[^"]*"', 'heroBtn:"הסיפור\u00a0המשפחתי"', doc)
    doc, n2 = re.subn(r'heroBtn:"Explore[^"]*"', 'heroBtn:"The family\u00a0story"', doc)
    a_ = '<a class="btn btn-primary" href="impact-v3.html#stories">האימפקט שלנו'
    assert n1 == 1 and n2 == 1 and doc.count(a_) == 1
    doc = doc.replace(a_, '<a class="btn btn-primary" href="%s?draw=1">הסיפור המשפחתי' % ST_OUT)
    doc = doc.replace('href="impact-v3.html', 'href="impact-video-preview.html')   # so the preview pair can be clicked through
    doc = doc.replace("</head>", '<meta name="robots" content="noindex">\n' + CSS + "</head>", 1)
    io.open(os.path.join(SITE, OUT), "w", encoding="utf-8", newline="\n").write(doc)
    print("wrote", OUT)

# ---- second preview: the Nagaria film moves to the top of the impact page ----
IMP_SRC, IMP_OUT = "impact-v3.html", "impact-video-preview.html"
IMP_CSS = """
<style id="impact-film">
/* preview: the film that used to open the home page, behind the impact page title */
.im-hero.im-general{min-height:calc(100svh - 76px);display:flex;flex-direction:column;justify-content:flex-end}
.im-hero .im-film{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 32%;filter:grayscale(1) contrast(1.05) brightness(1.08);z-index:0}
.im-hero .im-film-veil{position:absolute;inset:0;z-index:1;background:
  linear-gradient(to top,rgba(53,45,74,.95) 0%,rgba(53,45,74,.74) 40%,rgba(53,45,74,.22) 76%),
  rgba(53,45,74,.34)}
.im-hero>.im-top,.im-hero>.im-links{position:relative;z-index:2}
.im-hero .im-title h1,.im-hero .im-title p{text-shadow:0 2px 22px rgba(53,45,74,.8),0 1px 3px rgba(53,45,74,.55)}
#im .im-general .im-title h1,.im-general .im-title h1{font-weight:400!important;color:#fff}
.im-general .im-title p{font-weight:500;color:#fff}
.im-hero .im-links a{font-weight:600;color:#fff}
@media(max-width:760px){.im-hero.im-general{min-height:76svh}}
@media(prefers-reduced-motion:reduce){.im-hero .im-film{display:none}.im-hero.im-general{background:var(--purple) url(video/hero-nagaria-calm.jpg) center/cover}}
</style>
"""

def impact():
    doc = io.open(os.path.join(SITE, IMP_SRC), encoding="utf-8").read()
    tag = '<section class="im-hero im-general" id="top">'
    assert doc.count(tag) == 1, "impact hero not found"
    doc = doc.replace(tag, tag +
        '\n  <video class="im-film" autoplay muted loop playsinline preload="metadata" poster="video/hero-nagaria-calm.jpg" aria-hidden="true"><source src="video/hero-nagaria-calm.mp4" type="video/mp4"></video>'
        '\n  <div class="im-film-veil" aria-hidden="true"></div>', 1)
    if 'content="noindex"' not in doc:
        doc = doc.replace("</head>", '<meta name="robots" content="noindex">\n</head>', 1)
    doc = doc.replace("</head>", IMP_CSS + "</head>", 1)
    io.open(os.path.join(SITE, IMP_OUT), "w", encoding="utf-8", newline="\n").write(doc)
    print("wrote", IMP_OUT)

# ---- third preview: the pencil draws Barry on the story page, only when arriving from the banner button (?draw=1) ----
ST_SRC, ST_OUT = "story-v3.html", "story-draw-preview.html"

def story():
    import story_pencil as SP
    add = SP.ADD.replace(".story-photo.pd", ".sc-figure.pd").replace("querySelector('.story-photo')", "querySelector('.sc-figure')")
    assert ".story-photo" not in add
    add = add.replace("<script>(function(){", "<script>(function(){\nif(!/[?&]draw=1/.test(location.search))return;", 1)
    doc = io.open(os.path.join(SITE, ST_SRC), encoding="utf-8").read()
    assert doc.count('<figure class="sc-figure') == 1
    if 'content="noindex"' not in doc:
        doc = doc.replace("</head>", '<meta name="robots" content="noindex">\n</head>', 1)
    i = doc.rindex("</body>")
    io.open(os.path.join(SITE, ST_OUT), "w", encoding="utf-8", newline="\n").write(doc[:i] + add + doc[i:])
    print("wrote", ST_OUT)

if __name__ == "__main__":
    main()
    impact()
    story()
