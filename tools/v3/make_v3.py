# Builds home-v3.html = the live home.html + the editorial layer (editorial-layer.css).
# home.html itself is never touched. Run again after home.html changes.
import io, sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", ".."))
src = io.open(os.path.join(SITE, "home.html"), encoding="utf-8").read()
layer = io.open(os.path.join(HERE, "editorial-layer.css"), encoding="utf-8").read().strip()
assert src.count("</style>") >= 1
i = src.index("</style>")
out = src[:i] + layer + "\n" + src[i:]
# The framed hero needs the photo without the baked-in fade to cream.
out = out.replace('src="beri-cover-2026.jpg"', 'src="beri-hero-wide-2026.jpg"', 1)
out = out.replace("</style>", ".hero-media img{object-position:50% 0%;filter:grayscale(1) sepia(.12) contrast(.96) brightness(1.03)}\n@media(max-width:760px){.hero-media img{object-position:50% 0%;filter:grayscale(1) sepia(.12) contrast(.96) brightness(1.03)}}\n</style>", 1)
# Header logo: horizontal lockup. The B mark alone, with the name as live text beside it,
# so the header stays slim and the name stays readable.
old_logo = '<img class="brand-logo" data-slot="logo" src="bff-logo-ink.png" alt="Berelowitz Family Foundation">'
assert old_logo in out
out = out.replace(old_logo, '<img class="brand-logo" src="bff-mark-ink.png" alt=""><img class="brand-name" src="bff-name-ink.png" alt="Berelowitz Family Foundation">', 1)
out = out.replace("</style>", """.hdr-in{min-height:76px;padding-block:8px}
.brand{gap:12px;direction:ltr;text-decoration:none}
.brand-logo{width:auto;height:56px}
.brand-name{height:34px;width:auto;display:block}
.hdr-tagline{border-inline-start:1px solid var(--purple-35);padding-inline-start:18px;max-width:none;white-space:nowrap;font-weight:400;color:var(--purple-75)}
section{scroll-margin-top:86px}.hero{scroll-margin-top:86px}
@media(max-width:760px){.hdr-in{min-height:64px}.brand-logo{width:auto;height:44px}.brand-name{height:27px}.hdr-tagline{display:none}.nav{inset:64px 0 auto 0}}
</style>""", 1)
# Hero (Liron, 26.12: "looks like every other site, give the photo more presence, the text does not work").
# One idea: a plum cover. Barry in black and white, large, melting into the plum; cream headline with a
# terracotta accent; the brand's handwritten signature line drawn across the bottom.
out = out.replace("</style>", """.hero{max-width:none;--hp:max(var(--gutter),calc((100vw - 1600px)/2 + var(--gutter)));padding:0 var(--hp);overflow:hidden;background:var(--purple);position:relative}
.hero-grid{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0;min-height:clamp(540px,calc(100vh - 150px),720px);align-items:stretch}
.hero-copy{align-self:center;padding:48px 0 96px;z-index:3}
.hero-copy::before{background:var(--terracotta);width:72px;height:2px}
.hero h1{color:var(--ivory);font-size:clamp(50px,5.6vw,92px);line-height:1.04;max-width:none}
.hero h1 .accent{color:var(--terracotta);font-weight:400}
.hero .lead{color:rgba(243,240,232,.78)}
.hero .btn-primary{background:var(--ivory);color:var(--purple);border-color:var(--ivory)}
.hero .btn-primary:hover{background:transparent;color:var(--ivory)}
.hero-media{height:auto;z-index:1}
.hero-media{isolation:auto}
.hero-media figure,body.lang-en .hero-media figure{background:none;border-radius:0;overflow:visible;inset-block:0;inset-inline:-12% calc(-1*var(--hp))}
.hero-media img{object-position:50% 8%;opacity:.46;filter:grayscale(1) contrast(1.08) brightness(1.02) blur(.5px);-webkit-mask-image:linear-gradient(to right,#000 38%,transparent 100%);mask-image:linear-gradient(to right,#000 38%,transparent 100%)}
body.lang-en .hero-media img{-webkit-mask-image:linear-gradient(to left,#000 38%,transparent 100%);mask-image:linear-gradient(to left,#000 38%,transparent 100%)}
.hero-media::after{content:"";position:absolute;inset-inline:-12% calc(-1*var(--hp));bottom:0;height:34%;background:linear-gradient(to top,rgba(53,45,74,.82),rgba(53,45,74,0));pointer-events:none}
.hero-media:hover img{transform:none}
.hero-media figcaption{background:none;color:rgba(243,240,232,.86);padding:0;text-align:start;bottom:26px;inset-inline:auto 0;z-index:3;letter-spacing:.02em}
.hero>.brand-line{display:block;position:absolute;inset-inline:0;bottom:18px;width:100%;height:92px!important;margin:0!important;z-index:2;pointer-events:none;transform:none}
.hero>.brand-line path{stroke:var(--mustard,#B79B67);stroke-width:1.4;opacity:.85}
@media(max-width:760px){.hero{padding:0 22px}
.hero-grid{min-height:0}
.hero-copy{padding:34px 0 30px}
.hero h1,body.lang-en .hero h1{color:var(--ivory)}
.hero-media{height:clamp(320px,92vw,480px)}
.hero-media figure,body.lang-en .hero-media figure{inset-block:0;inset-inline:-22px}
.hero-media::after{inset-inline:-22px}
.hero-media img,body.lang-en .hero-media img{-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 26%);mask-image:linear-gradient(to bottom,transparent 0,#000 26%)}
.hero-media figcaption{bottom:16px;inset-inline:0 auto}
.hero>.brand-line{display:none}}
</style>""", 1)
# Partner logos: cleaned transparent copies (clean_logos.py), each sized to the same visual area.
import json, math, re
sizes = json.load(open(os.path.join(HERE, "logo-sizes.json")))
AREA, MAXW, MAXH = 7000.0, 150.0, 66.0
def _logo(m):
    f = m.group(1)
    if f not in sizes: return m.group(0)
    out_name, w, h = sizes[f]
    ar = w / h
    W = math.sqrt(AREA * ar); H = W / ar
    k = min(1, MAXW / W, MAXH / H); W *= k; H *= k
    return 'src="partners/clean/%s" style="--w:%.0fpx;--h:%.0fpx"' % (out_name, W, H)
out = re.sub(r'src="partners/([^"/]+)"', _logo, out)
out = out.replace("</style>", """.logo-cell{--ls:1;flex-basis:190px;height:98px;padding:14px 20px}
.logo-cell img{width:calc(var(--w)*var(--ls));height:calc(var(--h)*var(--ls));max-width:none;max-height:none;object-fit:contain;filter:none;opacity:1}
@media(max-width:760px){.logo-cell{--ls:.74;flex-basis:140px;height:76px;padding:9px 14px}}
</style>""", 1)
# --- שפה: האתר נפתח בעברית, והכפתור מציג את השפה שאליה עוברים ---
assert 'currentLang = "en";' in out
out = out.replace('currentLang = "en";', 'currentLang = "he";', 1)
_aria = 'if(btn) btn.setAttribute("aria-label",currentLang==="he"?"Switch language to English":"החלפת שפה לעברית");'
assert _aria in out
out = out.replace(_aria, _aria + '\n  if(btn) btn.textContent=currentLang==="he"?"English":"עברית";', 1)
out = out.replace('<html lang="he" dir="ltr">', '<html lang="he" dir="rtl">', 1)
out = out.replace('aria-label="Switch language">HE <span>|</span> EN</button>', 'aria-label="Switch language to English">English</button>', 1)

# --- פונטים (לירון בחרה אפשרות 2, 26.12; ההשוואה ב-docs/fonts.html) ---
# עברית: David Libre לכותרות, Assistant לטקסט. אנגלית: Cormorant Garamond לכותרות, Assistant לטקסט.
_fl = re.search(r'<link href="https://fonts\.googleapis\.com/css2\?[^"]*" rel="stylesheet">', out)
assert _fl, "fonts link not found"
out = out.replace(_fl.group(0), '<link href="https://fonts.googleapis.com/css2?family=David+Libre:wght@400;500;700&family=Assistant:wght@300;400;500;600;700&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">', 1)
out = out.replace("'Playfair Display',Georgia,serif", "'Cormorant Garamond','David Libre',Georgia,serif")
out = out.replace("</style>", """:root{--serif:'David Libre','Cormorant Garamond',Georgia,serif;--sans:'Assistant',system-ui,sans-serif}
body.lang-en{--serif:'Cormorant Garamond','David Libre',Georgia,serif}
body:not(.lang-en) .hero h1{font-size:clamp(42px,3.8vw,74px);letter-spacing:-.02em}
body.lang-en .hero h1{letter-spacing:-.02em}
@media(max-width:760px){body:not(.lang-en) .hero h1{font-size:clamp(38px,10.5vw,54px)}}
</style>""", 1)

# --- טקסטים שעוד לא הוזנו באדמין (מסך "האתר" במערכת הקרן) ---
# כלל (לירון, 26.12): כל שינוי בעברית נכנס גם באנגלית, והמקור של הטקסטים הוא האדמין.
# כל שורה כאן היא גשר זמני: ברגע שהטקסט החדש מוזן ומפורסם באדמין, הישן כבר לא נמצא
# ב-home.html, ההחלפה פשוט לא קורית, והטקסט של האדמין הוא שמופיע.
for _old, _new in [
    ("שותפים לאנשים וארגונים שמצמיחים שינוי שנשאר.",
     "משקיעים באנשים, ביוזמות ובארגונים הפועלים לקידום חברה שוויונית, חזקה ומכילה יותר."),
    ("Partnering with people and organizations to grow lasting change.",
     "Investing in people, initiatives and organizations working toward a more equal, stronger and more inclusive society."),
]:
    print("text bridge:", out.count(_old), "x", _old[:28])
    out = out.replace(_old, _new)

# --- בלי מקפים בטקסט של האתר (לירון, 26.12). נשאר רק טווח השנים 1938–2022 ---
_head, _sep, _rest = out.partition("</style>")
_n = _rest.count("\u2014")
for _a, _b in [
    ("ברלוביץ׳ \u2014 מצמיחים", "ברלוביץ׳ | מצמיחים"),
    ("Foundation \u2014 Growing", "Foundation | Growing"),
    ("L.I.T.B. \u2014 ", "L.I.T.B.: "),
    ("</em> \u2014 ", "</em>: "),
    ("הרוח הזו \u2014 ", "הרוח הזו: "),
    ('"\u2014 ', '"'),
    (">\u2014 ", ">"),
    ("ב\u05be1978", "בשנת 1978"),
]:
    _rest = _rest.replace(_a, _b)
_rest = re.sub(r'((?:title|alt)="[^"\u2014]*) \u2014 ', r'\1: ', _rest)
_rest = _rest.replace(" \u2014 ", ", ")
assert "\u2014" not in _rest and "\u05be" not in _rest, "dash left in text"
out = _head + _sep + _rest
print("dashes removed:", _n)

if 'name="robots"' not in out:
    out = out.replace("<title>", '<meta name="robots" content="noindex">\n<title>', 1)
io.open(os.path.join(SITE, "home-v3.html"), "w", encoding="utf-8", newline="\n").write(out)
print("home-v3.html", len(out))
