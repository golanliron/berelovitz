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
# --- שפת הקרן לאורך כל הדף (לירון, 26.12: "השפה של ברלוביץ עדיין לא באה לידי ביטוי") ---
# 1. קו החתימה עובר כחוט בין האזורים, עם הלולאה של ה-B.
# 2. לכל אזור צורה משלו: חרוזים על חוט, רשימה ממוספרת, מדרגות צמיחה.
# 3. הסיפור של ברי כציר חיים שהקו מצייר.
def _thread(cls, vb, d):
    return '<svg class="thread %s" viewBox="%s" preserveAspectRatio="none" aria-hidden="true"><path d="%s"/></svg>\n' % (cls, vb, d)
_T = [
    ('<section class="work-detail"', _thread("t-terracotta", "0 0 1440 100", "M0,58 C220,34 360,70 560,48 C670,36 710,16 728,44 C750,80 680,82 684,48 C690,16 760,42 920,46 C1110,52 1260,48 1440,40")),
    ('<section class="story"', _thread("t-plum", "0 0 1440 120", "M0,80 C560,80 722,78 852,82 C966,86 1010,98 1080,80 C1106,72 1116,54 1102,46 C1084,34 1062,58 1082,75 C1108,98 1214,78 1440,82")),
    ('<section class="partners"', _thread("t-mustard", "0 20 1440 120", "M0,86 C135,62 250,72 396,82 C520,90 610,88 650,66 C688,45 720,52 718,82 C716,116 652,112 655,84 C662,52 738,78 850,76 C1050,72 1180,84 1440,82")),
]
for _k, _svg in _T:
    if out.count(_k) == 1:
        out = out.replace(_k, _svg + _k, 1)
    else:
        print("thread anchor not found:", _k)
_WAVE = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1440 60' preserveAspectRatio='none'%3E%3Cpath d='M0,30 C240,6 420,54 720,30 C1020,6 1200,54 1440,30' fill='none' stroke='%23352D4A' stroke-opacity='.5' stroke-width='1.4' vector-effect='non-scaling-stroke'/%3E%3C/svg%3E\")"
out = out.replace("</style>", """body{overflow-x:clip}
.thread{display:block;width:100%;height:max(54px,7vw);margin:calc(max(54px,7vw)/-2) 0;position:relative;z-index:3;overflow:visible;pointer-events:none}
.thread path{fill:none;stroke-width:1.5;stroke-linecap:round;vector-effect:non-scaling-stroke}
.t-terracotta path{stroke:var(--terracotta)}.t-plum path{stroke:var(--purple)}.t-mustard path{stroke:var(--mustard)}
.focus-item p,.success-copy p,.build-card p,.memory-mini p{font-size:17px;line-height:1.6;color:var(--purple);opacity:.82}
@media(min-width:761px){
.focus{padding-bottom:110px}
.focus-grid{gap:0;position:relative;margin-top:54px}
.focus-grid::before{content:"";position:absolute;inset-inline:calc(-1*var(--gutter));top:14px;height:60px;background:WAVE center/100% 100% no-repeat;pointer-events:none}
.focus-item,.focus-item:not(:last-child),.focus-item:nth-child(2),.focus-item:nth-child(3){background:none;padding:0 30px;min-height:0;display:block;text-align:center}
.focus-item::after{display:none}
.focus-item:hover{transform:none}
.focus-item .focus-ic{width:88px;height:88px;margin:0 auto 26px;border:0;display:flex;align-items:center;justify-content:center;position:relative;z-index:1;box-shadow:0 0 0 12px var(--ivory)}
.focus-item .focus-ic.sage{background:var(--sage)}.focus-item .focus-ic.terracotta{background:var(--terracotta)}.focus-item .focus-ic.mustard{background:var(--mustard)}
.focus-item .focus-ic svg{width:40px;height:40px}
.focus-item h3{font-size:clamp(27px,2.4vw,36px)}
.focus-item p{max-width:30ch;margin-inline:auto}
.focus-item .tlink{margin:20px auto 0;display:inline-flex;align-items:center;justify-content:center}
.success-flow{display:block}
.success-row,.success-row:last-child{grid-template-columns:clamp(110px,12vw,180px) minmax(0,1fr);gap:28px;align-items:center;min-height:0;padding:30px 0}
.success-num{display:block;grid-column:1;grid-row:1;font-family:var(--serif);font-size:clamp(64px,6.4vw,104px);line-height:.9;color:transparent;-webkit-text-stroke:1.3px var(--terracotta);direction:ltr;text-align:start;letter-spacing:-.02em}
.success-row .success-ic{display:none}
.success-copy{grid-column:2;grid-row:1;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:40px;align-items:center}
.success-copy h4{font-size:clamp(27px,2.5vw,36px);margin:0}
.success-copy p{margin:0}
.build-grid{align-items:end;gap:0;border-bottom:1.5px solid var(--purple);background:none}
.build-card,.build-card:last-child{display:flex;flex-direction:column;justify-content:flex-end;padding:30px 28px}
.build-card:nth-child(1){min-height:210px}.build-card:nth-child(2){min-height:285px}.build-card:nth-child(3){min-height:360px}
.build-card.mustard{background:var(--mustard)}.build-card.terracotta{background:var(--terracotta)}.build-card.sage{background:var(--sage)}
.build-card h4{font-size:clamp(26px,2.3vw,33px)}
.build-card p{opacity:.92}
.story-timeline{position:relative;max-width:none;margin-bottom:74px}
.story-timeline::before{content:"";position:absolute;inset-inline:calc(50% - 50vw);top:-26px;height:60px;background:WAVE center/100% 100% no-repeat;pointer-events:none}
.timepoint{position:relative}
.timepoint strong{font-size:clamp(50px,5.2vw,82px)}
.timepoint span{font-size:17px}
.story-rows{display:block;max-width:880px;margin-inline:auto;position:relative;padding-inline-start:70px}
.story-rows::before{content:"";position:absolute;inset-block:12px 30px;inset-inline-start:17px;width:1.5px;background:var(--purple-35)}
.story-row,.story-row:nth-child(even),.story-row:last-child{display:block;grid-column:auto;border:0;background:none;margin:0;padding:0 0 46px;position:relative}
.story-row::before{content:"";position:absolute;inset-inline-start:-61px;top:9px;width:17px;height:17px;border-radius:50%;background:var(--sage);box-shadow:0 0 0 8px var(--ivory)}
.story-row:nth-child(3n+2)::before{background:var(--terracotta)}.story-row:nth-child(3n)::before{background:var(--mustard)}
.row-copy h3{font-size:clamp(28px,2.6vw,38px)}
.row-copy p{font-size:17.5px;color:var(--purple);opacity:.84}
}
</style>""".replace("WAVE", _WAVE), 1)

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
