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
assert 'src="beri-cover-2026.jpg"' in out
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
# Hero photo (Liron, 26.12: did not like the oval). Same blend as the live home page:
# the photo runs to the edge of the page, from the header down, and melts into the cream toward the text.
out = out.replace("</style>", """.hero{max-width:none;--hp:max(var(--gutter),calc((100vw - 1600px)/2 + var(--gutter)));padding-inline:var(--hp);overflow:hidden}
.hero-media figure,body.lang-en .hero-media figure{background:none;border-radius:0;overflow:visible;inset-block:-32px -60px;inset-inline:30% calc(-1*var(--hp))}
.hero-media img{-webkit-mask-image:linear-gradient(to right,#000 72%,transparent 100%),linear-gradient(to bottom,#000 84%,transparent 100%);mask-image:linear-gradient(to right,#000 72%,transparent 100%),linear-gradient(to bottom,#000 84%,transparent 100%);-webkit-mask-composite:source-in;mask-composite:intersect}
body.lang-en .hero-media img{-webkit-mask-image:linear-gradient(to left,#000 72%,transparent 100%),linear-gradient(to bottom,#000 84%,transparent 100%);mask-image:linear-gradient(to left,#000 72%,transparent 100%),linear-gradient(to bottom,#000 84%,transparent 100%)}
.hero-media img{object-position:100% 0}
body.lang-en .hero-media img{object-position:0 0}
.hero-media:hover img{transform:none}
.hero-media figcaption{background:none;color:var(--purple-75);padding:0 4px 2px;text-align:start;bottom:-34px}
@media(max-width:760px){.hero-media figure,body.lang-en .hero-media figure{inset-block:0 -52px;inset-inline:calc(-1*var(--hp))}
.hero-media img,body.lang-en .hero-media img{-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 20%,#000 86%,transparent 100%);mask-image:linear-gradient(to bottom,transparent 0,#000 20%,#000 86%,transparent 100%)}
.hero-media figcaption{padding:0 2px;bottom:-30px;text-align:center}}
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
