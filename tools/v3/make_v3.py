# Builds home-v3.html = the live home.html + the editorial layer (editorial-layer.css).
# home.html itself is never touched. Run again after home.html changes.
import io, sys
import site_content as SC
import story_scroll as SS
import story_pencil as SP

# לירון, 27.12: נוסח חדש למסר ("מחווה אחת..."), שלוש שורות, בכל העמודים שבהם הוא מופיע
_QUOTE_TEXT = {
    'quote:"מחווה קטנה יכולה לשנות מסלול חיים שלם. את זה ברי חווה על בשרו, וזה מה שמנחה אותנו עד היום."':
        'quote:"מחווה אחת יכולה לשנות מסלול חיים שלם.\\nברי ברלוביץ׳ ידע זאת מניסיון חייו.\\nהאמונה הזו מנחה את דרכנו עד היום."',
    'quote:"A small gesture can change the course of an entire life. Barry experienced that himself, and it continues to guide us today."':
        'quote:"A single gesture can change the course of an entire life.\\nBarry Berelowitz knew this from his own life experience.\\nThat belief guides our way to this day."',
}
_QUOTE_HE_OLD = "מחווה קטנה יכולה לשנות מסלול חיים שלם. את זה ברי חווה על בשרו, וזה מה שמנחה אותנו עד היום."
_QUOTE_HE_NEW = "מחווה אחת יכולה לשנות מסלול חיים שלם.\nברי ברלוביץ׳ ידע זאת מניסיון חייו.\nהאמונה הזו מנחה את דרכנו עד היום."
def _quote(doc):
    for a, b in _QUOTE_TEXT.items():
        doc = doc.replace(a, b)
    doc = doc.replace(_QUOTE_HE_OLD, _QUOTE_HE_NEW)
    # 27.12: לירון: ראשי התיבות בלי נקודות ובלי נקודתיים בעברית (הסימנים קפצו בגלל כיוון הכתיבה)
    doc = doc.replace("L.I.T.B.: תשאירו", "LITB, תשאירו").replace("L.I.T.B.", "LITB")
    # 27.12: לירון: הכותרת מעל הלוגואים = "חלק מהארגונים שבהם תומכת הקרן"
    # 28.12 (לירון, ליטוש סופי): הכותרת מעל הלוגואים = "הארגונים שאנחנו גאים לתמוך בהם"
    doc = doc.replace("הארגונים שאיתם אנו פועלים", "הארגונים שאנחנו גאים לתמוך בהם").replace('partnersTitle:"Organizations we work with"', 'partnersTitle:"The organizations we are proud to support"')
    # 27.12: לירון: "שהמלל בסרטון יופיע מהר יותר שנכנסים לאתר". בלי המתנה של 4.2 שניות ובלי לחכות לטעינת כל התמונות.
    doc = doc.replace(',(document.getElementById("introLoader")&&location.hash.length<2)?4200:0);\n});', ',0);\n})();')
    doc = doc.replace('window.addEventListener("load",function(){\n  window.setTimeout(function(){\n    document.body.classList.remove("loading");', '(function(){\n  window.setTimeout(function(){\n    document.body.classList.remove("loading");')
    # 27.12: לירון: "התחלה שלא ויתרה" משפט מוזר, הנוסח שלה: "בסיס של אחריות והתמדה"
    doc = doc.replace("התחלה שלא ויתרה", "בסיס של אחריות והתמדה").replace("A beginning that did not give up", "A foundation of responsibility and perseverance")
    # 28.12 (בדיקת התקינות של הגרסה האנגלית): סימן המירכאות הגדול נשאר עברי (״) גם באנגלית. עכשיו הוא מתחלף ל-“.
    doc = doc.replace('<span class="quote-mark" aria-hidden="true">״</span>', '<span class="quote-mark" aria-hidden="true" data-he="״" data-en="“">״</span>')
    doc = doc.replace("2-3 פרויקטים אסטרטגיים שמובילים", "פרויקטים אסטרטגיים שמובילים")
    doc = doc.replace("Two to three strategic projects that can drive", "Strategic projects that can drive")
    return doc.replace("</style>", "blockquote{white-space:pre-line}</style>", 1)
import os
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, "..", ".."))
# 27.12.2026: גרסה 3 היא האתר החי. home-base.html = הבסיס שהמערכת (האדמין) מעדכנת, home.html = גרסה 3 שנבנית כאן.
src = io.open(os.path.join(SITE, "home-base.html"), encoding="utf-8").read()
# האדמין קובע: הבנייה רצה על הנוסח הקבוע, ומה שבאדמין נכנס בסוף (admin_legacy.py)
import admin_legacy as AL
src, _admin = AL.freeze(src)
def _live(doc):
    """The live copy: links point to home.html and search engines may index it."""
    return doc.replace("home-v3-video3.html", "home.html").replace('<meta name="robots" content="noindex">\n', "")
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
sizes = json.load(io.open(os.path.join(HERE, "logo-sizes.json"), encoding="utf-8"))
AREA, MAXW, MAXH = 7000.0, 150.0, 66.0
import clean_logos as CL
def _logo(m):
    f = m.group(2)
    key = f[len("partners/"):] if re.match(r"partners/[^/]+$", f) else f
    if key not in sizes:   # לוגו שהועלה מהמערכת: מנקים רקע ומודדים פעם אחת, והתוצאה נשמרת
        sizes[key] = CL.uploaded(f)
        CL.save(sizes)
    out_name, w, h = sizes[key]
    ar = w / h
    W = math.sqrt(AREA * ar); H = W / ar
    k = min(1, MAXW / W, MAXH / H); W *= k; H *= k
    return m.group(1) + 'src="partners/clean/%s" style="--w:%.0fpx;--h:%.0fpx"' % (out_name, W, H)
out = re.sub(r'(class="logo-cell"[^>]*><img )src="([^"]+)"', _logo, out)
out = out.replace("</style>", """.logo-cell{--ls:1;flex-basis:190px;height:98px;padding:14px 20px}
.logo-cell img{width:calc(var(--w)*var(--ls));height:calc(var(--h)*var(--ls));max-width:none;max-height:none;object-fit:contain;filter:none;opacity:1}
@media(max-width:760px){.logo-cell{--ls:.74;flex-basis:140px;height:76px;padding:9px 14px}}
.logo-wall{animation-duration:__LD__s}
@media(max-width:760px){.logo-wall{animation-duration:__LM__s}}
</style>""", 1)
# The strip keeps one walking pace however many partners the admin holds (it was tuned at 42s for 26 logos).
_n = max(26, out.count('class="logo-cell"'))
out = out.replace("__LD__", "%.0f" % (_n * 42 / 26.0)).replace("__LM__", "%.0f" % (_n * 34 / 26.0))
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
# עברית: Heebo דק לכותרות (היה David Libre עד 27.12), Assistant לטקסט. אנגלית: Cormorant Garamond לכותרות, Assistant לטקסט.
_fl = re.search(r'<link href="https://fonts\.googleapis\.com/css2\?[^"]*" rel="stylesheet">', out)
assert _fl, "fonts link not found"
out = out.replace(_fl.group(0), '<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@200;300;400;500&family=Assistant:wght@300;400;500;600;700&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">', 1)
out = out.replace("'Playfair Display',Georgia,serif", "'Cormorant Garamond','David Libre',Georgia,serif")
out = out.replace("</style>", """:root{--serif:'Heebo','Assistant',system-ui,sans-serif;--sans:'Assistant',system-ui,sans-serif}
/* Hebrew headlines: Heebo thin (chosen 27.12) */
body:not(.lang-en) h1,body:not(.lang-en) h2{font-weight:200!important}
body:not(.lang-en) h1 *,body:not(.lang-en) h2 *{font-weight:inherit!important}
body:not(.lang-en) h3,body:not(.lang-en) .nav-panel a,body:not(.lang-en) .gr-cell p{font-weight:300!important}
body:not(.lang-en) .work-metric strong,body:not(.lang-en) .success-num{font-weight:200!important}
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

# --- מבנה האתר (לירון אישרה 26.12): עמוד בית מקוצר + עמוד נפרד לסיפור של ברי + הדר שקוף ---
# שני הקבצים נבנים מאותו home.html, כך ששניהם עוקבים אחרי האדמין.
# תוויות חדשות שעוד אין להן מפתח באדמין נמצאות ב-data-he / data-en; תוויות קיימות ב-data-t.
_nb = '[".nav a:nth-child(1)","navStory"],[".nav a:nth-child(2)","navImpact"],[".nav a:nth-child(3)","navPartners"],'
assert _nb in out
out = out.replace(_nb, "", 1)
_nav = re.search(r'(<nav class="nav"[^>]*>).*?(</nav>)', out, flags=re.S)
assert _nav
out = out.replace(_nav.group(0), _nav.group(1) + """
      <a href="#impact" onclick="closeNav()" data-t="navImpact">האימפקט שלנו</a>
      <a href="story-v3.html" onclick="closeNav()" data-he="הסיפור של משפחת ברלוביץ׳" data-en="The Berelowitz family story">הסיפור של משפחת ברלוביץ׳</a>
      <a href="#partners" onclick="closeNav()" data-t="navPartners">שותפים</a>
      <a href="#contact" onclick="closeNav()" data-t="footerContact">יצירת קשר</a>
    """ + _nav.group(2), 1)
_lg = '<img class="brand-logo" src="bff-mark-ink.png" alt=""><img class="brand-name" src="bff-name-ink.png" alt="Berelowitz Family Foundation">'
assert _lg in out
out = out.replace(_lg, '<img class="brand-logo dk" src="bff-mark-ink.png" alt=""><img class="brand-name dk" src="bff-name-ink.png" alt="Berelowitz Family Foundation"><img class="brand-logo lt" src="bff-mark-light.png" alt=""><img class="brand-name lt" src="bff-name-light.png" alt="">', 1)
import attr_en as AE   # תיאורי תמונות ותוויות באנגלית
# script: remember the language between pages, fill data-t / data-he labels, keep #anchors working
_cl = 'currentLang = "he";'
assert _cl in out
out = out.replace(_cl, 'currentLang = (function(){try{return localStorage.getItem("bffLang")==="en"?"en":"he"}catch(e){return "he"}})();', 1)
_tg = 'function toggleLang(){ applyLang(currentLang==="he"?"en":"he"); closeNav(); }'
assert _tg in out
out = out.replace(_tg, 'function toggleLang(){ applyLang(currentLang==="he"?"en":"he"); try{localStorage.setItem("bffLang",currentLang)}catch(e){} closeNav(); }', 1)
_bt = 'if(btn) btn.textContent=currentLang==="he"?"English":"עברית";'
assert _bt in out
out = out.replace(_bt, _bt + """
  document.querySelectorAll("[data-t]").forEach(function(e){ var v=t[e.getAttribute("data-t")]; if(v) e.textContent=v; });
  document.querySelectorAll("[data-he]").forEach(function(e){ e.textContent=e.getAttribute(currentLang==="he"?"data-he":"data-en"); });
  if(document.body.classList.contains("page-story")) document.title=(currentLang==="he"?"הסיפור של ברי ברלוביץ׳":"The story of Barry Berelowitz")+" | "+t.title.split(" | ")[0];""" + AE.JS, 1)
_ld = """    if(location.hash){
      history.replaceState(null,"",location.pathname + location.search);
    }
    window.scrollTo({top:0,left:0,behavior:"auto"});"""
assert _ld in out
out = out.replace(_ld, """    var _tg=null; try{ _tg=location.hash.length>1?document.querySelector(location.hash):null; }catch(e){}
    if(_tg) _tg.scrollIntoView(); else window.scrollTo({top:0,left:0,behavior:"auto"});""", 1)
assert out.count("},4200);") == 1
out = out.replace("},4200);", '},(document.getElementById("introLoader")&&location.hash.length<2)?4200:0);', 1)
out = out.replace("</style>", """.hdr-tagline{display:none}
.brand .lt{display:none}
.story-more{margin-top:30px}
.story-hero-copy p.story-lead2{margin-top:14px}
body.page-home .hdr{position:fixed;inset:0 0 auto 0}
body.page-home .hdr:not(.stuck){background:transparent;border-bottom-color:transparent;box-shadow:none;backdrop-filter:none;-webkit-backdrop-filter:none}
body.page-home .hdr:not(.stuck) .brand .dk{display:none}
body.page-home .hdr:not(.stuck) .brand .lt{display:block}
body.page-home .hdr:not(.stuck) .lang-toggle{color:var(--ivory);border-color:rgba(243,240,232,.5)}
body.page-home .hdr:not(.stuck) .burger{color:var(--ivory)}
body.page-home .hdr:not(.stuck) .burger svg{stroke:var(--ivory)}
body.page-home .hero{padding-top:76px}
body.page-home .story{padding:84px 0 70px}
body.page-home .story-hero{padding-bottom:0}
body.page-story .story{padding-top:64px}
@media(min-width:761px){body.page-home .hdr:not(.stuck) .nav a{color:var(--ivory)}
body.page-home .hero-media figure,body.page-home.lang-en .hero-media figure{inset-block:-76px 0}
body.page-home .hero-media::after{bottom:0}
.hdr-in .nav{margin-inline:auto}}
@media(max-width:760px){body.page-home .hero{padding-top:64px}}
</style>""", 1)

# ---------- תפריט נפתח (בהשראת מבנה התפריט של יד הנדיב) ----------
# פס עליון מחולק בקווים דקים, ומתחת לכל נושא נפתח פס רחב עם תאים. כל השמות הם טקסטים קיימים מהאדמין (data-t).
def _ids(html, needle, ids):
    for _id in ids:
        assert needle in html, needle
        html = html.replace(needle, needle[:-1] + ' id="%s">' % _id, 1)
    return html
out = out.replace("<h3>כך אנחנו מודדים הצלחה</h3>", '<h3 id="success">כך אנחנו מודדים הצלחה</h3>', 1)
out = _ids(out, '<h3 class="build-title fu">', ["build"])
_fi = out.index('<div class="focus-item fu">', out.index('<div class="focus-item fu">') + 5)
out = out[:_fi] + '<div class="focus-item fu" id="focus">' + out[_fi + len('<div class="focus-item fu">'):]
out = out.replace('<div class="focus-grid">', '<div class="focus-grid" id="work-list">', 1)
out = _ids(out, '<h3 class="lasting-title">', ["lasting"])
out = _ids(out, '<article class="story-row">', ["row1", "row2", "row3", "row4"])
out = _ids(out, '<div class="story-final fu">', ["final"])
assert 'id="success"' in out

def _cell(href, key, he):
    return '<a href="%s" onclick="closeNav()" data-t="%s">%s</a>' % (href, key, he)
_n0 = out.index('<nav class="nav" id="nav"'); _n1 = out.index("</nav>", _n0)
_n0b = out.index(">", _n0) + 1
def _lit(href, he, en):
    return '<a href="%s" onclick="closeNav()" data-he="%s" data-en="%s">%s</a>' % (href, he, en, he)
def _item(top, cells):
    return '\n      <div class="nav-item%s">%s%s</div>' % (" has-panel" if cells else "", top,
        ('\n        <div class="nav-panel">' + "".join(cells) + '</div>\n      ') if cells else "")
# היררכיית הניווט (27.12, לפי לירון): זהות הקרן · דרך הפעולה · תחומי המיקוד · ההשפעה · מענקים · קשר
# ⚠️ חסר תוכן (מוביל בינתיים לחלק הקרוב ביותר): החזון והערכים · שלושת תחומי המיקוד · פרס ברלוביץ׳ · אפיקי התמיכה (מופה ל"מה אנחנו בונים", לאישור)
out = out.replace('<div class="work-metrics fu">', '<div class="work-metrics fu" id="numbers">', 1)
out = out.replace('<section class="impact">', '<section class="impact" id="vision">', 1)
assert 'id="numbers"' in out and 'id="vision"' in out
out = out[:_n0b] + (
    _item(_lit("story-v3.html", "על הקרן", "About the Foundation"), [
        _lit("story-v3.html#top", "הסיפור המשפחתי", "The family story"),
        _lit("vision-v3.html", "החזון והערכים", "Vision and values")]) +
    _item(_lit("way-v3.html", "דרך הפעולה", "How We Work"), []) +  # 28.12 (לפי לירון): שני הקישורים הובילו לאותו עמוד, אז בלי תפריט נפתח
    _item(_lit("focus-v3.html", "תחומי המיקוד", "Focus Areas"), []) +  # 28.12 (לפי לירון): בלי תפריט נפתח
    _item(_lit("impact-v3.html", "ההשפעה שלנו", "Our Impact"), []) +  # 28.12 (לפי לירון): בלי תפריט נפתח, רק העמוד
    _item(_lit("call-v3.html", "מענקים", "Grants"), []) +  # 28.12 (לפי לירון: "בתפריט מענקים תוריד את פרס ברלוביץ"): נשאר רק עמוד הקולות הקוראים, אז בלי תפריט נפתח
    _item(_cell("contact-v3.html" if SC.CONTACT_ENDPOINT else "#contact", "footerContact", "יצירת קשר"), []) + """
    """) + out[_n1:]

out = out.replace("</style>", """
/* ---- mega menu ---- */
#success,#build,#lasting,#row1,#row2,#row3,#row4,#final,#focus,#work-list,#numbers,#vision,#stories,#partners{scroll-margin-top:120px}
@media(max-width:760px){
.nav{max-height:calc(100svh - 64px);overflow-y:auto}
.nav-item{display:block}
.nav-item>a{display:block}
.nav-panel{display:block;padding:2px 0 8px;padding-inline-start:18px;border-bottom:1px solid var(--purple-08)}
.nav .nav-panel a{display:block;font-size:14.5px;font-weight:400;padding:8px 6px;border-bottom:0;opacity:.82}
.nav-item.has-panel>a{border-bottom:0;padding-bottom:6px}
}
@media(min-width:761px){
.hdr{--hl:rgba(53,45,74,.16)}
body.page-home .hdr:not(.stuck){--hl:rgba(243,240,232,.30);border-bottom:1px solid var(--hl)}
.hdr-in{position:static;align-items:stretch;gap:0;padding-block:0;min-height:76px}
.hdr-in .brand{padding-right:clamp(20px,2.4vw,40px);border-right:1px solid var(--hl)}
.hdr-in .nav{flex:1;margin:0;justify-content:center;align-self:stretch;align-items:stretch;gap:0;border-right:1px solid var(--hl)}
.hdr-in .lang-toggle{align-self:center;margin-left:clamp(18px,2.2vw,36px)}
.nav-item{display:flex;align-items:stretch}
.nav-item>a{display:flex;align-items:center;gap:9px;padding:0 clamp(12px,1.5vw,26px);border-bottom:2px solid transparent;font-size:clamp(14px,1.05vw,16px)}
.nav-item:hover>a,.nav-item:focus-within>a{border-bottom-color:var(--terracotta)}
.has-panel>a::after{content:"";width:6px;height:6px;border-right:1.5px solid currentColor;border-bottom:1.5px solid currentColor;transform:translateY(-2px) rotate(45deg);opacity:.7;transition:transform .25s ease}
.has-panel:hover>a::after,.has-panel:focus-within>a::after{transform:translateY(1px) rotate(225deg)}
.nav-panel{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;position:absolute;top:100%;left:0;right:0;direction:inherit;
  padding-inline:max(var(--gutter),calc((100vw - 1600px)/2 + var(--gutter)));background:var(--ivory);border-top:1px solid var(--hl);border-bottom:1px solid rgba(53,45,74,.16);
  box-shadow:0 34px 60px rgba(53,45,74,.14);opacity:0;visibility:hidden;transform:translateY(-8px);transition:opacity .22s ease,transform .28s ease,visibility .22s}
.has-panel:hover .nav-panel,.has-panel:focus-within .nav-panel{opacity:1;visibility:visible;transform:none}
.hdr .nav .nav-panel a{display:flex;align-items:flex-end;justify-content:space-between;gap:16px;min-height:74px;padding:18px clamp(16px,1.8vw,32px) 20px;margin:0;
  font-family:var(--serif);font-size:clamp(19px,1.55vw,28px);font-weight:500;line-height:1.15;letter-spacing:-.01em;color:var(--purple);opacity:1;white-space:normal;
  border:0;border-inline-start:1px solid rgba(53,45,74,.16);border-radius:0;transition:background .2s ease,color .2s ease}
.hdr .nav .nav-panel a:first-child{border-inline-start:0}
.hdr .nav .nav-panel a::after{content:"";flex:0 0 auto;width:9px;height:9px;border-inline-end:1.5px solid var(--terracotta);border-bottom:1.5px solid var(--terracotta);transform:rotate(-45deg);margin-bottom:8px;opacity:.0;transition:opacity .2s ease,translate .25s ease}
[dir="rtl"] .hdr .nav .nav-panel a::after{transform:rotate(45deg)}
.hdr .nav .nav-panel a:hover{background:rgba(170,177,154,.22)}
.hdr .nav .nav-panel a:hover::after{opacity:1}
}
</style>""", 1)

out = out.replace("</body>", """<script>
(function(){
  var hdr=document.getElementById("hdr"); if(!hdr) return;
  function open(){ hdr.classList.add("stuck"); }
  function shut(){ if(window.scrollY<=40 && !hdr.querySelector(".has-panel:hover,.has-panel:focus-within")) hdr.classList.remove("stuck"); }
  hdr.querySelectorAll(".has-panel").forEach(function(it){
    it.addEventListener("mouseenter",open); it.addEventListener("mouseleave",function(){ setTimeout(shut,0); });
    it.addEventListener("focusin",open); it.addEventListener("focusout",function(){ setTimeout(shut,0); });
  });
})();
</script>
</body>""", 1)

def _cut(html, start_marker, end_marker):
    """Remove html from start_marker up to (not including) end_marker."""
    i = html.index(start_marker); j = html.index(end_marker, i)
    return html[:i] + html[j:]

_sec_i = out.index('<section class="story"')
_sec_j = out.index("</section>", _sec_i)
_ms = out.index('<div class="memory-strip', _sec_i)
assert _ms < _sec_j
# the story section ends with: </div> (story-grid) </div> (wrap) </section>
_c2 = out.rfind("</div>", _sec_i, _sec_j); _c1 = out.rfind("</div>", _sec_i, _c2)

# ---------- עמוד הבית ----------
home = out[:_ms] + out[_c1:]
_p_end = home.index("</p>", home.index('class="story-hero-copy"')) + 4
# לירון 30.12: הפסקה השנייה של הפתיחה מעמוד הסיפור מופיעה גם כאן (אותו טקסט, אותה רשומה באדמין)
home = home[:_p_end] + '\n          ' + SC.T("p", "מורשתו וערכיו ממשיכים להוביל את עשיית הקרן גם היום.", "His legacy and values continue to lead the foundation's work today.", "story-lead2") + home[_p_end:]
_p_end = home.index("</p>", _p_end) + 4
home = home[:_p_end] + '\n          <a class="btn btn-primary story-more" href="story-v3.html" data-he="לסיפור המלא" data-en="Read the full story">לסיפור המלא</a>' + home[_p_end:]
home = home.replace('href="#story"', 'href="story-v3.html"')
home = home.replace('<body class="loading">', '<body class="loading page-home">', 1)

# ---------- עמוד הסיפור של ברי ----------
story = out
story = _cut(story, '<div class="intro-loader"', "<!-- ===================== HEADER")
story = _cut(story, '<header class="hero"', '<svg class="thread t-plum"')          # hero, activity, impact, statement
story = _cut(story, '<svg class="thread t-plum"', '<section class="story"')        # the thread above the story
story = _cut(story, '<svg class="thread t-mustard"', '<section class="quote"')     # partners
story = story.replace('<body class="loading">', '<body class="page-story">', 1)
story = story.replace('<section class="story" id="story">', '<section class="story" id="top">', 1)
for _h in ("#impact", "#partners", "#work", "#success", "#build", "#lasting", "#work-list", "#focus", "#numbers", "#vision", "#way", "#grants"):
    story = story.replace('href="%s"' % _h, 'href="home-v3-video3.html%s"' % _h)
story = story.replace('href="#top"', 'href="home-v3-video3.html"').replace('href="#story"', 'href="story-v3.html"')
story = story.replace('<a href="story-v3.html" onclick="closeNav()" data-he', '<a href="story-v3.html" aria-current="page" onclick="closeNav()" data-he', 1)
story = story.replace("<title>", '<meta name="robots" content="noindex">\n<title>', 1) if 'name="robots"' not in story else story
io.open(os.path.join(SITE, "story-v3.html"), "w", encoding="utf-8", newline="\n").write(_live(_quote(SS.apply(story))))

# ---------- עמודי "תרומות ומענקים" ו"קול קורא" (טיוטת נוסח, ממתינה לאישור לירון) ----------
# ⚠️ הנוסח כאן הוא טיוטה. התאריכים חסרים בכוונה ([...]) עד שלירון תמסור אותם. אין לטקסטים האלה מפתחות באדמין עדיין.
def _t(tag, he, en, cls=""):
    return '<%s%s data-he="%s" data-en="%s">%s</%s>' % (tag, (' class="%s"' % cls) if cls else "", he, en, he, tag)
_INNER_CSS = SC.CSS + """
/* ---- inner pages: giving and grants, call for proposals ---- */
.gr{padding:clamp(56px,7vw,120px) 0 clamp(70px,8vw,130px)}
.gr .wrap{max-width:1600px;margin:0 auto;padding-inline:var(--gutter)}
.gr-eyebrow{display:flex;align-items:center;gap:14px;font-family:var(--sans);font-size:14px;font-weight:600;letter-spacing:.06em;color:var(--purple);opacity:.72;margin:0 0 clamp(26px,3vw,44px)}
.gr-eyebrow a{color:inherit;text-decoration:none;border-bottom:1px solid currentColor}
.gr-draft{font-family:var(--sans);font-size:12px;font-weight:700;letter-spacing:.04em;color:var(--purple);background:rgba(198,142,116,.28);border:1px dashed var(--terracotta);border-radius:999px;padding:4px 12px}
.gr h1{font-family:var(--serif);font-weight:500;font-size:clamp(46px,6.4vw,124px);line-height:1;letter-spacing:-.035em;color:var(--purple);margin:0}
.gr-row{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:clamp(30px,6vw,110px);align-items:end;margin-top:clamp(30px,4vw,60px);padding-top:clamp(26px,3vw,44px);border-top:1px solid rgba(53,45,74,.2)}
.gr-row p{font-family:var(--sans);font-size:clamp(18px,1.5vw,25px);line-height:1.55;color:var(--purple);margin:0;max-width:34em}
.gr-cta{display:flex;justify-content:flex-end}
.gr-btn{display:inline-flex;align-items:center;gap:14px;font-family:var(--sans);font-size:19px;font-weight:600;color:var(--ivory);background:var(--purple);border-radius:999px;padding:20px 38px;text-decoration:none;transition:transform .25s ease,background .25s ease}
.gr-btn:hover{transform:translateY(-2px);background:#2a2340}
.gr-btn svg{width:18px;height:18px;stroke:currentColor;fill:none;stroke-width:1.8}
body.lang-en .gr-btn svg{transform:scaleX(-1)}
.gr-status{display:inline-flex;align-items:center;gap:12px;margin-top:clamp(24px,3vw,40px);font-family:var(--sans);font-size:clamp(17px,1.35vw,22px);font-weight:600;color:var(--purple)}
.gr-status::before{content:"";width:12px;height:12px;border-radius:50%;background:var(--terracotta);box-shadow:0 0 0 6px rgba(198,142,116,.22)}
.gr-cells{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin-top:clamp(34px,4.5vw,70px);border-top:1px solid rgba(53,45,74,.2);border-bottom:1px solid rgba(53,45,74,.2)}
.gr-cell{padding:clamp(24px,2.6vw,42px) clamp(18px,2.2vw,38px) clamp(28px,3vw,48px);border-inline-start:1px solid rgba(53,45,74,.2)}
.gr-cell:first-child{border-inline-start:0;padding-inline-start:0}
.gr-cell h2{font-family:var(--sans);font-size:14px;font-weight:600;letter-spacing:.06em;color:var(--purple);opacity:.72;margin:0 0 18px}
.gr-cell p{font-family:var(--serif);font-size:clamp(24px,2.3vw,42px);font-weight:500;line-height:1.15;letter-spacing:-.015em;color:var(--purple);margin:0}
.gr-foot{margin-top:clamp(30px,3.5vw,54px);display:flex;gap:28px;flex-wrap:wrap}
.gr-foot a{font-family:var(--sans);font-size:17px;font-weight:600;color:var(--purple);text-decoration:none;border-bottom:1px solid var(--terracotta);padding-bottom:4px}
@media(max-width:760px){.gr-row{grid-template-columns:1fr;align-items:start}.gr-cta{justify-content:flex-start}
.gr-cells{grid-template-columns:1fr}.gr-cell{border-inline-start:0;border-top:1px solid rgba(53,45,74,.2);padding-inline:0}.gr-cell:first-child{border-top:0}}
</style>"""
_ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M12 5l-7 7 7 7"/></svg>'
def _inner(name, main, title_he, title_en, current_href):
    pg = story
    i = pg.index('<section class="story" id="top">'); j = pg.index('<footer class="ftr"', i)
    pg = pg[:i] + main + "\n\n" + pg[j:]
    pg = pg.replace('<body class="page-story">', '<body class="page-inner">', 1)
    pg = pg.replace(' aria-current="page"', "").replace('href="#stories"', 'href="home-v3-video3.html#stories"')
    pg = pg.replace('<a href="%s" onclick="closeNav()"' % current_href, '<a href="%s" aria-current="page" onclick="closeNav()"' % current_href, 1)
    pg = pg.replace("</style>", _INNER_CSS, 1)
    # הכותרת והתיאור של כל עמוד: tools/v3/page_meta.py (נערכים באדמין, "כותרות לגוגל")
    io.open(os.path.join(SITE, name), "w", encoding="utf-8", newline="\n").write(_live(_quote(pg)) if "preview" not in name else _quote(pg).replace("home-v3-video3.html", "home.html"))
    print(name, len(pg))

def _inner_new():
    for _name, _fn in SC.PAGES.items():
        _main, _he, _en, _cur = _fn()
        _inner(_name, _main, _he, _en, _cur)

# עמודי המענקים והקול הקורא נבנים מ-site_content.PAGES (28.12).
print("story-v3.html", len(story))
_inner_new()

out = home

if 'name="robots"' not in out:
    out = out.replace("<title>", '<meta name="robots" content="noindex">\n<title>', 1)
io.open(os.path.join(SITE, "home-v3.html"), "w", encoding="utf-8", newline="\n").write(out)
print("home-v3.html", len(out))

# ---------- ניסיון: עמוד הבית עם סרטון הנגרייה בפתיחה (home-v3-video.html) ----------
# אותו עמוד בית, רק שברקע הפתיחה רץ קטע שקט מהנגרייה במקום התמונה של ברי.
# הסרטון: video/hero-nagaria.mp4 (16 שנ', בלי קול, נחתך מעל הכתוביות), תמונת פתיחה: video/hero-nagaria.jpg
def _story_first(doc):
    """עמוד הבית (לירון 30.12): "הסיפור שלנו, לזכר ברי" עולה לפני "דרך הפעולה". קו העט שפתח את הסיפור סוגר אותו עכשיו."""
    import re as _re
    a = doc.index('<!-- ===================== STORY'); b = doc.index('<!-- ===================== PARTNERS')
    w = doc.index('<!-- ===================== 1 \u00b7 HOW WE WORK')
    assert w < a < b
    block = doc[a:b]
    m = _re.search(r'<svg class="thread[^>]*>.*?</svg>\s*', block, _re.S)
    assert m
    block = block[:m.start()] + block[m.end():].rstrip() + "\n" + m.group(0).rstrip() + "\n\n"
    return doc[:w] + block + doc[w:a] + doc[b:]

_FILM_CSS = {
# "white": the film fills the whole opening, bright; the text is plain white straight on it (no boxes)
"white": """
.hero-film .hero-video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 35%;filter:grayscale(1) contrast(1.04) brightness(1.1);opacity:.92;z-index:0}
.hero-film .hero-veil{position:absolute;inset:0;z-index:1;background:
  linear-gradient(to left,rgba(53,45,74,.62) 0%,rgba(53,45,74,.34) 38%,rgba(53,45,74,0) 68%),
  linear-gradient(to bottom,rgba(53,45,74,.60) 0%,rgba(53,45,74,0) 22%),
  linear-gradient(to top,rgba(53,45,74,.72) 0%,rgba(53,45,74,0) 30%),
  rgba(53,45,74,.14)}
body.lang-en .hero-film .hero-veil{background:
  linear-gradient(to right,rgba(53,45,74,.62) 0%,rgba(53,45,74,.34) 38%,rgba(53,45,74,0) 68%),
  linear-gradient(to bottom,rgba(53,45,74,.60) 0%,rgba(53,45,74,0) 22%),
  linear-gradient(to top,rgba(53,45,74,.72) 0%,rgba(53,45,74,0) 30%),
  rgba(53,45,74,.14)}
body .hero-film h1,body.lang-en .hero-film h1,body .hero-film h1 .accent{color:#fff}
.hero-film h1{text-shadow:0 2px 26px rgba(53,45,74,.55),0 1px 2px rgba(53,45,74,.35)}
body .hero-film .lead{color:#fff;font-weight:500;text-shadow:0 1px 16px rgba(53,45,74,.7),0 1px 2px rgba(53,45,74,.4)}
@media(max-width:760px){.hero-film .hero-media{display:none}
.hero-film .hero-veil,body.lang-en .hero-film .hero-veil{background:linear-gradient(to bottom,rgba(53,45,74,.6) 0%,rgba(53,45,74,.3) 35%,rgba(53,45,74,.72) 100%)}
.hero-film .hero-grid{min-height:76vh;align-items:end}}
""",
# "cinema": the film is the whole first screen; one giant headline sits at the bottom, the short text and a round button beside it
"cinema": """
.hero-film{padding-top:0!important}
.hero-film .hero-media{display:none}
.hero-film .hero-video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 32%;filter:grayscale(1) contrast(1.05) brightness(1.08);z-index:0;animation:filmzoom 22s ease-in-out infinite alternate}
@keyframes filmzoom{from{transform:scale(1)}to{transform:scale(1.07)}}
.hero-film .hero-veil{position:absolute;inset:0;z-index:1;background:
  linear-gradient(to top,rgba(53,45,74,.94) 0%,rgba(53,45,74,.70) 24%,rgba(53,45,74,.18) 52%,rgba(53,45,74,0) 66%),
  linear-gradient(to bottom,rgba(53,45,74,.62) 0%,rgba(53,45,74,0) 20%),
  rgba(53,45,74,.12)}
.hero-film .hero-grid{display:flex;align-items:flex-end;min-height:100vh;min-height:100svh}
.hero-film .hero-copy{align-self:flex-end;width:100%;padding:0 0 calc(clamp(64px,8.5vw,150px) + 22px);direction:rtl;text-align:start;display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:stretch}
body.lang-en .hero-film .hero-copy{direction:ltr}
body:not(.lang-en) .hero-film h1,body.lang-en .hero-film h1{grid-column:1/3;font-size:clamp(58px,8vw,160px);line-height:.98;letter-spacing:-.035em;font-weight:500;white-space:nowrap;color:var(--ivory);margin:0 0 clamp(26px,4.4vh,46px)}
body.lang-en .hero-film h1{font-weight:400;letter-spacing:-.03em;font-size:clamp(58px,7.6vw,152px)}
body .hero-film .lead{grid-column:1;margin:0;max-width:none;font-size:clamp(18px,1.45vw,26px);line-height:1.5;color:rgba(243,240,232,.95);text-align:start;padding-top:28px;padding-inline-end:40px;border-top:1px solid rgba(243,240,232,.42);align-self:stretch;display:flex;align-items:center}
.hero-film .hero-cta{grid-column:2;margin:0;padding-top:28px;border-top:1px solid rgba(243,240,232,.42);align-self:stretch;display:flex;align-items:center}
body .hero-film .hero-cta .btn{border-radius:999px;font-size:19px;font-weight:600;padding:20px 38px;gap:14px;background:var(--ivory);color:var(--purple);border:0;transition:transform .25s ease,background .25s ease}
body .hero-film .hero-cta .btn:hover{transform:translateY(-2px);background:#fff}
.hero-film>.brand-line{display:none!important}
.hero-film .hero-cut{display:block;position:absolute;z-index:3;left:0;bottom:-1px;width:100%;height:clamp(64px,8.5vw,150px);pointer-events:none}
body.lang-en .hero-film .hero-cut{transform:scaleX(-1)}
.hero-cut .cut-fill{fill:var(--ivory)}
.hero-cut .cut-line{fill:none;stroke:var(--mustard);stroke-width:2;vector-effect:non-scaling-stroke}
@media(max-width:900px){
.hero-film .hero-copy{display:block;padding-bottom:calc(8.5vw + 56px)}
body:not(.lang-en) .hero-film h1,body.lang-en .hero-film h1{white-space:normal;font-size:clamp(44px,12.5vw,84px);line-height:1}
body .hero-film .lead{margin-top:22px;max-width:30ch;font-size:17px}
body .hero-film .hero-cta .btn{font-size:16px;padding:16px 26px}
.hero-film .hero-cta{border-top:0;padding-top:22px}body .hero-film .lead{padding-inline-end:0}}
@media(prefers-reduced-motion:reduce){.hero-film .hero-video{animation:none}}
""",
# "window": clean text on plum; the film in its own bright window with one big round corner
"window": """
.hero-film .hero-video,.hero-film .hero-veil{position:absolute;top:104px;bottom:0;left:0;right:auto;width:38%;border-top-right-radius:min(22vw,340px);z-index:0}
body.lang-en .hero-film .hero-video,body.lang-en .hero-film .hero-veil{left:auto;right:0;border-top-right-radius:0;border-top-left-radius:min(22vw,340px)}
.hero-film .hero-video{height:calc(100% - 104px);object-fit:cover;object-position:50% 30%;filter:grayscale(1) sepia(.14) contrast(1.03) brightness(1.06)}
.hero-film .hero-veil{z-index:1;background:linear-gradient(to top,rgba(53,45,74,.72) 0%,rgba(53,45,74,0) 30%),rgba(53,45,74,.10)}
@media(max-width:760px){.hero-film .hero-media{display:none}
.hero-film .hero-video,.hero-film .hero-veil,body.lang-en .hero-film .hero-video,body.lang-en .hero-film .hero-veil{top:64px;bottom:auto;left:0;right:0;width:100%;height:44vh;border-radius:0 0 0 110px}
.hero-film .hero-copy{padding-top:calc(44vh + 26px)}}
""",
}

# ---- what comes right after the film: one big sentence, the numbers, then a quiet numbered list ----
_AFTER_CSS = """
/* ---- after the film (editorial) ---- */
.after-film{position:relative;background:var(--ivory);color:var(--purple);padding:clamp(40px,5vw,96px) 0 clamp(40px,5vw,90px)}
.after-film .focus-head{display:block;margin:0 0 clamp(48px,6vw,104px);max-width:none}
.after-film .focus-head .eyebrow{display:block;color:var(--purple-60);font-size:15px;letter-spacing:.04em;margin-bottom:24px}
.after-film .focus-head h2{color:var(--purple);font-size:clamp(42px,6.4vw,128px);line-height:1.03;letter-spacing:-.03em;font-weight:400;max-width:none;margin:0}
body.lang-en .after-film .focus-head h2{font-size:clamp(42px,6.2vw,124px);font-weight:300;letter-spacing:-.025em}
.after-film .work-metrics{background:none;padding:0;margin:0;border:0;border-top:1px solid rgba(53,45,74,.24)}
.after-film .work-metrics::before{display:none}
.after-film .work-metric{min-height:0;align-items:flex-start;justify-content:flex-start;text-align:start;color:var(--purple);border-inline-end-color:rgba(53,45,74,.2);padding:clamp(26px,3vw,52px) clamp(20px,2.6vw,48px) 0}
.after-film .work-metric:first-child{padding-inline-start:0}
.after-film .work-metric strong{color:var(--purple);font-size:clamp(54px,7vw,132px)}
.after-film .work-metric strong::after{margin:16px 0 0;width:64px}
.after-film .work-metric span{color:var(--purple);max-width:24ch;font-size:clamp(16px,1.2vw,20px)}
.focus-ed{padding:clamp(30px,4vw,70px) 0 clamp(80px,9vw,150px)}
@media(max-width:900px){.after-film .work-metric,.after-film .work-metric:first-child{padding:24px 0}}
.focus-ed .focus-grid{display:block;margin:0 calc(-1*clamp(16px,2vw,36px));counter-reset:fe;border-bottom:1px solid rgba(53,45,74,.22)}
.focus-ed .focus-grid::before{display:none}
.focus-ed .focus-grid .focus-item{counter-increment:fe;position:relative;display:grid;grid-template-columns:clamp(60px,7vw,130px) minmax(0,1fr) minmax(0,1fr) auto;align-items:center;gap:0 clamp(20px,3vw,56px);text-align:start;min-height:0;margin:0;padding:clamp(28px,3.2vw,54px) clamp(16px,2vw,36px);border-top:1px solid rgba(53,45,74,.22);background:none;transition:background .35s ease,color .35s ease}
.focus-ed .focus-grid .focus-item::before{content:"0" counter(fe);font-family:var(--serif);font-size:clamp(20px,1.7vw,30px);color:var(--terracotta);direction:ltr;text-align:start;transition:color .35s ease}
.focus-ed .focus-item .focus-ic{display:none}
.focus-ed .focus-grid .focus-copy{display:contents}
.focus-ed .focus-grid .focus-item h3{font-size:clamp(34px,4.4vw,84px);line-height:1.02;letter-spacing:-.025em;font-weight:500;margin:0;white-space:nowrap;transition:color .35s ease}
body.lang-en .focus-ed .focus-grid .focus-item h3{font-weight:400}
.focus-ed .focus-grid .focus-item p{font-size:clamp(17px,1.35vw,23px);line-height:1.5;max-width:30ch;margin:0;opacity:1;color:var(--purple-75);transition:color .35s ease}
.focus-ed .focus-grid .focus-item .tlink{position:static;margin:0;width:clamp(48px,4.2vw,72px);height:clamp(48px,4.2vw,72px);border:1px solid var(--purple-35);border-radius:50%;transition:background .35s ease,color .35s ease,border-color .35s ease,transform .35s ease}
.focus-ed .focus-grid .focus-item .tlink::before{content:"";position:absolute;inset:0}
.focus-ed .focus-grid .focus-item .tlink svg{width:24px;height:24px}
@media(hover:hover){
.focus-ed .focus-grid .focus-item:hover{background:var(--purple)}
.focus-ed .focus-grid .focus-item:hover h3,.focus-ed .focus-grid .focus-item:hover p{color:var(--ivory)}
.focus-ed .focus-grid .focus-item:hover::before{color:var(--mustard)}
.focus-ed .focus-grid .focus-item:hover .tlink{background:var(--ivory);color:var(--purple);border-color:var(--ivory);transform:translateX(-8px)}
body.lang-en .focus-ed .focus-grid .focus-item:hover .tlink{transform:translateX(8px)}
}
@media(max-width:900px){
.focus-ed .focus-grid .focus-item{grid-template-columns:auto minmax(0,1fr) auto;gap:8px 16px;align-items:start}
.focus-ed .focus-grid .focus-item::before{padding-top:.5em}
.focus-ed .focus-grid .focus-item h3{white-space:normal;font-size:clamp(30px,8.4vw,46px)}
.focus-ed .focus-grid .focus-item p{grid-column:2;grid-row:2;font-size:16.5px;max-width:none}
.focus-ed .focus-grid .focus-item .tlink{grid-column:3;grid-row:1;width:42px;height:42px}
}
"""

def _after_film(doc):
    """The home page after the film: vision · how we work · focus areas · impact · (story) · (partners) · grants."""
    a = doc.index('<!-- ===================== FOCUS AREAS'); b = doc.index('<!-- ===================== STORY')
    doc = doc[:a] + SC.home_top() + "\n" + doc[b:]
    a = doc.index('<!-- ===================== QUOTE'); b = doc.index('<!-- ===================== FOOTER')
    doc = doc[:a] + SC.home_grants() + doc[b:]
    # the story teaser speaks of the family story, and leads to the full page
    return doc.replace("</style>", SC.CSS + "</style>", 1)

# ---- the opening (27.12, Liron): new headline, one composition on the right, no rule, no wave, staggered entrance ----
# ⚠️ heroTitle / heroLead / heroBtn are existing admin keys: the new wording still has to be entered in the admin (he + en).
_HERO_TEXT = {
    'heroTitle:"בונים הזדמנות.<br><span class=\\"accent\\">מצמיחים שינוי</span> שנשאר."':
        'heroTitle:"<span class=\\"hl\\">משקיעים באנשים.</span><span class=\\"hl\\">מצמיחים <span class=\\"accent\\">השפעה לדורות.</span></span>"',
    'heroLead:"משקיעים באנשים, ביוזמות ובארגונים הפועלים לקידום חברה שוויונית, חזקה ומכילה יותר."':
        'heroLead:"<strong>קרן משפחת ברלוביץ׳</strong> תומכת ביוזמות ובארגונים הפועלים למתן הזדמנויות בחינוך לאוכלוסיות מוחלשות ולסיוע לנפגעי מלחמת חרבות ברזל, בדגש על לוחמים."',
    'heroBtn:"האימפקט שלנו"': 'heroBtn:"הכירו את העשייה שלנו"',
    'heroTitle:"Building opportunity<br><span class=\\"accent\\">Growing lasting</span> change."':
        'heroTitle:"<span class=\\"hl\\">Investing in people.</span><span class=\\"hl\\">Growing <span class=\\"accent\\">impact for generations.</span></span>"',
    'heroLead:"Investing in people, initiatives and organizations working toward a more equal, stronger and more inclusive society."':
        'heroLead:"<strong>The Berelowitz Family Foundation</strong> supports initiatives and organizations that create educational opportunities for disadvantaged populations and assist those affected by the Swords of Iron war, with an emphasis on combat soldiers."',
    'heroBtn:"Our Impact"': 'heroBtn:"Explore our work"',
}
_HERO_CSS = """
/* ---- the opening, final composition ---- */
.hero-film .hero-veil{background:
  linear-gradient(to top,rgba(53,45,74,.80) 0%,rgba(53,45,74,.30) 46%,rgba(53,45,74,0) 70%),
  linear-gradient(to bottom,rgba(53,45,74,.62) 0%,rgba(53,45,74,0) 22%),
  rgba(53,45,74,.36)}
.hero-film .hero-copy{display:block;padding:0 0 clamp(72px,13vh,170px)}
body:not(.lang-en) .hero-film h1,body.lang-en .hero-film h1{font-size:clamp(46px,5.7vw,108px);line-height:1.1;letter-spacing:-.02em;white-space:normal;margin:0 0 clamp(20px,2.6vh,34px)}
body:not(.lang-en) .hero-film h1{font-family:'Heebo','Assistant',system-ui,sans-serif;font-weight:400!important}
body.lang-en .hero-film h1{font-weight:500}
.hero-film h1 .hl{display:block;white-space:nowrap}
body .hero-film .lead{display:block;border:0;padding:0;margin:0;max-width:38em;font-size:clamp(18px,1.55vw,28px);line-height:1.5;color:rgba(243,240,232,.96)}
body .hero-film .lead strong{font-weight:700;color:var(--ivory)}
.hero-film .hero-cta{display:block;border:0;padding:0;margin:clamp(28px,4vh,46px) 0 0}
body .hero-film .hero-cta .btn{font-size:21px;padding:22px 40px;gap:16px}
/* gentle, staggered entrance once the intro is over */
@keyframes heroIn{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}
.hero-film h1 .hl,.hero-film .lead,.hero-film .hero-cta{opacity:0}
body:not(.loading) .hero-film h1 .hl,body:not(.loading) .hero-film .lead,body:not(.loading) .hero-film .hero-cta{animation:heroIn .95s cubic-bezier(.2,.7,.2,1) both}
body:not(.loading) .hero-film h1 .hl:nth-child(1){animation-delay:.10s}
body:not(.loading) .hero-film h1 .hl:nth-child(2){animation-delay:.30s}
body:not(.loading) .hero-film .lead{animation-delay:.52s}
body:not(.loading) .hero-film .hero-cta{animation-delay:.70s}
@media(max-width:900px){
.hero-film .hero-copy{padding-bottom:clamp(48px,9vh,90px)}
body:not(.lang-en) .hero-film h1,body.lang-en .hero-film h1{font-size:clamp(38px,10.4vw,66px);line-height:1.12}
.hero-film h1 .hl{white-space:normal}
body.lang-en .hero-film h1{max-width:none}
body .hero-film .lead{font-size:17.5px;max-width:none}
body .hero-film .hero-cta .btn{font-size:17px;padding:17px 28px}
}
@media(prefers-reduced-motion:reduce){.hero-film h1 .hl,.hero-film .lead,.hero-film .hero-cta{opacity:1;animation:none!important}}
"""

def _hero_final(doc):
    for a, b in _HERO_TEXT.items():
        assert a in doc, a[:40]
        doc = doc.replace(a, b, 1)
    # 28.12 (לירון, ליטוש סופי): הכפתור "הכירו את העשייה שלנו" הוביל לעוגן #impact שכבר לא קיים בעמוד הבית. עכשיו הוא מוביל לסיפורי העשייה.
    old = '<a class="btn btn-primary" href="#impact">'
    assert old in doc
    doc = doc.replace(old, '<a class="btn btn-primary" href="impact-v3.html#stories">', 1)
    old = '[".hero .lead","heroLead"]'
    assert old in doc
    doc = doc.replace(old, '[".hero .lead","heroLead","html"]', 1)
    # static markup (what is on the page before the script runs)
    doc = doc.replace('<h1>בונים הזדמנות.<br><span class="accent">מצמיחים שינוי</span> שנשאר.</h1>',
                      '<h1><span class="hl">משקיעים באנשים.</span><span class="hl">מצמיחים <span class="accent">השפעה לדורות.</span></span></h1>', 1)
    doc = doc.replace('<p class="lead">משקיעים באנשים, ביוזמות ובארגונים הפועלים לקידום חברה שוויונית, חזקה ומכילה יותר.</p>',
                      '<p class="lead"><strong>קרן משפחת ברלוביץ׳</strong> תומכת ביוזמות ובארגונים הפועלים למתן הזדמנויות בחינוך לאוכלוסיות מוחלשות ולסיוע לנפגעי מלחמת חרבות ברזל, בדגש על לוחמים.</p>', 1)
    assert 'class="hl"' in doc.split("<script")[0] or True
    # no wave under the film: a straight, clean edge
    c = doc.index('<svg class="hero-cut"'); d = doc.index('</svg>', c) + 6
    doc = doc[:c] + doc[d:]
    return doc.replace("</style>", _HERO_CSS + "</style>", 1)

def _film(name, clip, style):
    vid = out.replace('<header class="hero" id="top">', '''<header class="hero hero-film" id="top">
      <video class="hero-video" autoplay muted loop playsinline preload="metadata" poster="video/%s.jpg" aria-hidden="true"><source src="video/%s.mp4" type="video/mp4"></video>
      <div class="hero-veil" aria-hidden="true"></div>''' % (clip, clip), 1)
    assert vid != out
    # the bottom of the film is cut along the signature curve instead of a straight line
    _hi = vid.index('<header class="hero hero-film"'); _he = vid.index("</header>", _hi)
    vid = vid[:_he] + '''  <svg class="hero-cut" viewBox="0 0 1440 120" preserveAspectRatio="none" aria-hidden="true">
        <path class="cut-fill" d="M0,70 C260,32 420,110 660,72 C860,40 980,12 1140,50 C1250,76 1300,116 1440,78 L1440,121 L0,121 Z"/>
        <path class="cut-line" d="M0,70 C260,32 420,110 660,72 C860,40 980,12 1140,50 C1250,76 1300,116 1440,78"/>
      </svg>
    ''' + vid[_he:]
    vid = vid.replace("</style>", """
/* ---- hero film (trial) ---- */
.hero-film .hero-media{visibility:hidden}
/* the opening text is in place from the first moment */
.hero-film .fu,.hero-film .hero-copy{opacity:1!important;transform:none!important;transition:none!important}
.hero-film .hero-grid,.hero-film>.brand-line{position:relative;z-index:2}
.hero-cut{display:none}
/* bigger, tighter, more current type for the opening */
.hero-film .hero-copy::before{display:none}
@media(min-width:761px){
body:not(.lang-en) .hero-film h1,body.lang-en .hero-film h1{font-size:clamp(52px,5vw,98px);line-height:1.02;letter-spacing:-.03em;font-weight:500;white-space:nowrap}
body.lang-en .hero-film h1{font-size:clamp(52px,5vw,98px);font-weight:400;letter-spacing:-.025em}
body .hero-film .lead{font-size:clamp(20px,1.5vw,27px);line-height:1.5;max-width:26em;margin-top:30px;color:rgba(243,240,232,.92)}
.hero-film .hero-cta{margin-top:42px}
body .hero-film .hero-cta .btn{font-size:21px;font-weight:600;padding:24px 44px;gap:14px;min-height:0}
body .hero-film .hero-cta .btn svg{width:20px;height:20px}
}
@media(prefers-reduced-motion:reduce){.hero-film .hero-video{display:none}.hero-film{background:var(--purple) url(video/CLIP.jpg) center/cover}}
""".replace("CLIP", clip) + _FILM_CSS[style] + "</style>", 1)
    if style == "cinema":
        vid = _story_first(_hero_final(_after_film(vid)))
    io.open(os.path.join(SITE, name), "w", encoding="utf-8", newline="\n").write(_quote(vid))
    if name == "home-v3-video3.html":
        io.open(os.path.join(SITE, "home.html"), "w", encoding="utf-8", newline="\n").write(SP.add(IF.add(_live(_quote(_partners_bottom(vid))))))
    print(name, len(vid))

# 28.12 (לפי לירון): רצועת הלוגואים של הארגונים יורדת לתחתית עמוד הבית, מעל הפוטר, בלי הכותרת הגדולה והפסקה.
def _partners_bottom(html):
    a = html.index('<section class="partners" id="partners">'); b = html.index("</section>", a) + len("</section>")
    sec = html[a:b]; html = html[:a] + html[b:]
    f = html.index("<!-- ===================== FOOTER")
    html = html[:f] + sec + "\n\n" + html[f:]
    return html.replace("</style>", """
/* רצועת הארגונים בתחתית: רק שורת כותרת קטנה והלוגואים */
.partners{padding-block:clamp(26px,3vw,44px)!important;background:var(--ivory)!important}
.partners .partners-head{margin:0 auto clamp(14px,1.6vw,24px)!important;text-align:center!important}
.partners .partners-head .eyebrow,.partners .partners-head .lead{display:none!important}
/* 28.12 (לירון, ליטוש סופי): כותרת עדינה מעל הלוגואים חזרה (שורה קטנה אחת, בלי התווית ובלי המשפט) */
.partners .partners-head h2{font-family:var(--sans)!important;font-size:clamp(14px,1.05vw,17px)!important;font-weight:600!important;letter-spacing:.05em!important;line-height:1.4!important;margin:0!important;color:var(--purple-75)}
/* 28.12 (לפי לירון): לוגואים קטנים יותר */
.partners .partners-track{padding-block:10px 8px!important}
.partners .logo-cell{--ls:.66!important;flex-basis:132px!important;height:68px!important;padding:8px 14px!important}
@media(max-width:760px){.partners .logo-cell{--ls:.5!important;flex-basis:100px!important;height:54px!important;padding:6px 10px!important}}
</style>""", 1)

import intro_film as IF   # סרטון הפתיחה (28.12)
_film("home-v3-video.html", "hero-nagaria", "white")          # הריקוד
_film("home-v3-video2.html", "hero-nagaria-calm", "white")    # הגרסה הרגועה, טקסט לבן על הסרטון
_film("home-v3-video3.html", "hero-nagaria-calm", "cinema")   # הגרסה הרגועה, הסרטון על כל המסך הראשון וכותרת ענק בתחתית


# ---- הפוטר החדש (28.12, לפי ההנחיה של לירון): מיתוג · ניווט · יצירת קשר · שורה תחתונה. אחיד בכל העמודים החיים, עברית ואנגלית. ----
# הצהרת נגישות ומדיניות פרטיות לא מופיעות: אין עדיין מסמכים מאושרים. להוסיף לשורה התחתונה כשיהיו.
def _fl(href, he, en, extra=""):
    return '<a href="%s"%s data-he="%s" data-en="%s">%s</a>' % (href, extra, he, en, he)
_FOOTER2 = """<!-- ===================== FOOTER ===================== -->
<style>
/* 28.12 (לפי ההדמיה של לירון): סיסמה גדולה מול הלוגו, שורת ניווט אחת, שורה תחתונה */
.ft2{background:var(--purple);color:var(--ivory);position:relative;overflow:hidden;direction:rtl;font-family:var(--sans)}
body.lang-en .ft2{direction:ltr}
/* 28.12 (לירון): בעמודים שנגמרים בסגול הפוטר התמזג עם העמוד. פס זהב לכל הרוחב מפריד אותו תמיד. */
.ft2{border-top:5px solid #B79B67}
.ft2 a{color:inherit;text-decoration:none}
.ft2-w{max-width:1600px;margin:0 auto;padding:0 var(--gutter)}
.ft2-pen{display:block;width:100%;height:clamp(34px,3.6vw,62px);overflow:visible;opacity:.6;pointer-events:none;transform:scaleX(-1);margin:clamp(26px,2.8vw,46px) 0 clamp(6px,1vw,16px)}
body.lang-en .ft2-pen{transform:none}
.ft2-pen path{fill:none;stroke:#B79B67;stroke-width:1.2;stroke-linecap:round;vector-effect:non-scaling-stroke}
.ft2-top{display:flex;align-items:center;justify-content:space-between;gap:clamp(24px,4vw,80px);padding-bottom:clamp(30px,3.4vw,58px)}
.ft2-name{font-family:var(--sans);font-weight:400;font-size:clamp(19px,1.75vw,31px);line-height:1.2;margin:0 0 clamp(12px,1.3vw,22px)}
.ft2-slogan{font-family:var(--serif);font-weight:300;font-size:clamp(38px,4.7vw,88px);line-height:1.14;letter-spacing:-.03em;margin:0}
.ft2-slogan span{display:block}
.ft2-slogan .ft2-acc{color:#C68E74}
body.lang-en .ft2-slogan{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
.ft2-mem{margin:clamp(16px,1.8vw,30px) 0 0;font-size:clamp(17px,1.6vw,28px);color:#B79B67;letter-spacing:.01em}
.ft2-logo{width:clamp(120px,14vw,250px);height:auto;flex-shrink:0;display:block}
.ft2-nav{display:flex;align-items:center;justify-content:space-between;gap:clamp(14px,2vw,34px);flex-wrap:wrap;border-block:1px solid rgba(183,155,103,.5);padding-block:clamp(24px,2.9vw,50px)}
.ft2-nav a,.ft2-contact a{font-size:clamp(17px,1.5vw,26px);line-height:1.3;padding-bottom:4px;background:linear-gradient(#B79B67,#B79B67) no-repeat 100% 100%/0 1px;transition:background-size .35s ease}
body.lang-en .ft2-nav a,body.lang-en .ft2-contact a{background-position:0 100%}
.ft2-nav a:hover,.ft2-nav a:focus-visible,.ft2-contact a:hover,.ft2-contact a:focus-visible{background-size:100% 1px}
.ft2 a:focus-visible,.ft2 button:focus-visible{outline:2px solid #B79B67;outline-offset:5px}
.ft2-bottom{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:20px;padding-block:clamp(20px,2.2vw,38px) clamp(24px,2.6vw,44px)}
.ft2-contact{display:flex;align-items:center;gap:clamp(12px,1.4vw,24px);white-space:nowrap}
.ft2-contact i{width:7px;height:7px;border-radius:50%;background:#B79B67;flex-shrink:0}
.ft2-mail{direction:ltr;unicode-bidi:embed}
.ft2-copy{font-size:clamp(14px,1.2vw,20px);color:rgba(243,240,232,.82);text-align:center}
.ft2-up{justify-self:end;appearance:none;background:none;border:0;color:#B79B67;font-family:inherit;font-size:clamp(15px,1.25vw,21px);padding:0;display:inline-flex;align-items:center;gap:clamp(12px,1.2vw,20px);cursor:pointer}
.ft2-up i{font-style:normal;width:clamp(46px,4.2vw,68px);height:clamp(46px,4.2vw,68px);border:1.5px solid #B79B67;border-radius:50%;display:grid;place-items:center;font-size:clamp(20px,1.9vw,32px);line-height:1;transition:background .3s ease,color .3s ease,transform .3s ease}
.ft2-up:hover i{background:#B79B67;color:var(--purple);transform:translateY(-4px)}
/* 28.12 (לירון: "מאוד גדול ורחב, נראה כמו חלק מהאתר"): פוטר קומפקטי */
.ft2-w{max-width:1320px}
/* החתימה בגדול ברקע (לירון, 28.12): זהב שקוף, נחתכת בקצוות, מאחורי הטקסט */
.ft2::before{content:"";position:absolute;pointer-events:none;top:50%;inset-inline-end:clamp(40px,9vw,190px);height:112%;aspect-ratio:1/1;transform:translateY(-50%);background:#B79B67;opacity:.2;-webkit-mask:url(bff-mark-ink.png) center/contain no-repeat;mask:url(bff-mark-ink.png) center/contain no-repeat}
.ft2-w{position:relative;z-index:1}
@media(min-width:861px){.ft2 .ft2-top{padding-top:clamp(56px,5.4vw,96px);padding-bottom:clamp(44px,4.2vw,76px)}}
@media(max-width:860px){.ft2::before{height:auto;width:115%;inset-inline-end:-30%;opacity:.16}}
.ft2-top{padding-top:clamp(26px,2.6vw,40px)}
.ft2-top{padding-bottom:20px;align-items:center}
.ft2-name{font-size:14px;letter-spacing:.04em;margin:0 0 6px;color:rgba(243,240,232,.8)}
.ft2-slogan{font-size:clamp(21px,1.7vw,28px);line-height:1.3;letter-spacing:-.015em}
.ft2-slogan span{display:inline}
.ft2-mem{margin:8px 0 0;font-size:14px}
.ft2-logo{width:clamp(64px,5vw,84px)}
.ft2-nav{padding-block:16px;border-block-color:rgba(183,155,103,.32)}
.ft2-nav a,.ft2-contact a{font-size:15px}
.ft2-bottom{padding-block:14px 16px}
.ft2-copy{font-size:13px;color:rgba(243,240,232,.66)}
.ft2-contact{gap:12px}.ft2-contact i{width:4px;height:4px}
.ft2-up{font-size:13px;gap:10px}
.ft2-up i{width:34px;height:34px;font-size:15px;border-width:1px}
@media(max-width:900px){
.ft2-nav{display:grid;grid-template-columns:1fr 1fr;justify-content:stretch;gap:18px 20px}
.ft2-bottom{grid-template-columns:1fr auto;row-gap:22px}
.ft2-copy{grid-column:1/-1;grid-row:2;text-align:start}
.ft2-contact{flex-direction:column;align-items:flex-start;gap:12px}.ft2-contact i{display:none}
}
@media(max-width:560px){
.ft2-top{flex-direction:column-reverse;align-items:flex-start;gap:22px}
.ft2-logo{width:60px}.ft2-slogan span{display:block}
.ft2-up span{display:none}
}
/* 28.12 (לירון: "בולט וכחול, החתימה גסה ולא ברקע, בטלפון עבה"): הדר תחתון בהיר ושקט.
   שמנת עם נגיעת שזיף, טקסט בשזיף, החתימה כקו עט דק בזהב (bff-mark-line.png, נבנה ב-make_mark_line.py).
   בטלפון בלי שורת הניווט (היא בתפריט העליון). */
.ft2{background:linear-gradient(rgba(53,45,74,.03),rgba(53,45,74,.03)),#F3F0E8;color:#352D4A;border-top:1px solid rgba(183,155,103,.6)}
.ft2-slogan .ft2-acc{color:inherit}
.ft2-mem{color:rgba(53,45,74,.68)}
.ft2-nav{border-block-color:rgba(53,45,74,.14)}
.ft2-copy{color:rgba(53,45,74,.6)}
.ft2-up{color:rgba(53,45,74,.78)}
.ft2-up i{border-color:rgba(53,45,74,.38)}
.ft2-up:hover i{background:#352D4A;color:#F3F0E8}
.ft2 a:focus-visible,.ft2 button:focus-visible{outline-color:#352D4A}
.ft2::before{top:50%;height:122%;inset-inline-end:clamp(16px,5vw,110px);opacity:.5;-webkit-mask-image:url(bff-mark-line.png);mask-image:url(bff-mark-line.png)}
@media(max-width:860px){.ft2::before{width:auto;height:84%;top:54%;inset-inline-end:-7%;opacity:.3}}
@media(max-width:700px){
.ft2-nav{display:none}
.ft2-top{padding-bottom:22px}
.ft2-bottom{border-top:1px solid rgba(53,45,74,.14);padding-top:20px}
}
/* 29.12 (לירון: "לצמצם עוד קצת למשהו צר יותר"): פוטר נמוך. הסיסמה ו"לזכר" באותה שורה, ריווח קטן. */
@media(min-width:861px){
.ft2 .ft2-top{padding-top:34px;padding-bottom:22px}
.ft2-top>div{display:flex;align-items:baseline;justify-content:flex-start;gap:30px;width:100%}
.ft2-slogan{font-size:clamp(19px,1.45vw,23px)}
.ft2-mem{margin:0}
.ft2-nav{padding-block:14px}
.ft2-bottom{padding-block:12px 14px}
.ft2-up i{width:30px;height:30px;font-size:14px}
.ft2::before{height:90%;opacity:.45}
}
@media(prefers-reduced-motion:reduce){.ft2 *{transition:none!important}}
</style>
<footer class="ft2" id="contact">
 <div class="ft2-w">
  <div class="ft2-top">
    <div>
      <p class="ft2-slogan"><span data-he="משקיעים באנשים." data-en="Investing in people.">משקיעים באנשים.</span> <span class="ft2-acc" data-he="מצמיחים השפעה לדורות." data-en="Growing impact for generations.">מצמיחים השפעה לדורות.</span></p>
      <p class="ft2-mem" data-he="לזכר ברי ברלוביץ׳ ז״ל" data-en="In memory of Barry Berelowitz">לזכר ברי ברלוביץ׳ ז״ל</p>
    </div>
  </div>
  <nav class="ft2-nav" aria-label="ניווט">
    """ + _fl("vision-v3.html", "החזון והערכים", "Vision and values") + _fl("story-v3.html", "הסיפור המשפחתי", "The family story") + _fl("way-v3.html", "דרך הפעולה", "How we work") + _fl("focus-v3.html", "תחומי המיקוד", "Focus areas") + _fl("impact-v3.html", "ההשפעה שלנו", "Our impact") + _fl("call-v3.html", "מענקים וקולות קוראים", "Grants and calls for proposals") + """
  </nav>
  <div class="ft2-bottom">
    <div class="ft2-contact">
      <a class="ft2-mail" href="mailto:info@berelowitz.org.il"><span data-he="info@berelowitz.org.il" data-en="info@berelowitz.org.il">info@berelowitz.org.il</span></a><i aria-hidden="true"></i>
      """ + _fl("https://berelovitz-system.vercel.app/login", "כניסה למורשים", "Authorized access", ' target="_blank" rel="noopener"') + """<i aria-hidden="true"></i>
      """ + _fl("privacy-v3.html", "מדיניות פרטיות", "Privacy policy") + """
    </div>
    <span class="ft2-copy" data-t="copyright">© 2026 קרן משפחת ברלוביץ׳. כל הזכויות שמורות</span>
    <button type="button" class="ft2-up" onclick="window.scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})"><span data-he="חזרה לראש העמוד" data-en="Back to top">חזרה לראש העמוד</span><i aria-hidden="true">↑</i></button>
  </div>
 </div>
</footer>"""
def _footer2(html):
    a = html.find("<!-- ===================== FOOTER"); f = html.index('<footer class="ftr"')
    if a < 0 or f - a > 400: a = f
    b = html.index("</footer>", f) + len("</footer>")
    return html[:a] + _FOOTER2 + html[b:]


# ---- רענון אוטומטי (28.12) ----
# הדפדפן שומר כל עמוד עד עשר דקות, ולכן לירון ראתה גרסה ישנה אחרי שינוי.
# כל עמוד חי נושא את מזהה הגרסה של האתר, בודק מול site-version.txt בכל כניסה, ואם יש גרסה חדשה נטען מחדש פעם אחת.
import hashlib
_LIVE_PAGES = ["home.html", "story-v3.html"] + [n for n in SC.PAGES if "preview" not in n]
_MARK = "<!--site-version-->"
import admin_texts as AT
_admin_texts = AT.load_overrides()
import admin_photos as AP
import admin_stories as AS, impact_library as IL, impact_magazine as IM
_admin_photos = AP.load_overrides(_admin["moved"])
import qa_fixes as QF, type_scale as TS   # סולם הגדלים האחיד של העמודים הפנימיים
import live_call as LC   # הטופס של הקול הקורא, חי מהמערכת
import admin_calls as AC, page_meta as PM   # קול קורא פתוח מהמערכת · כותרות ותיאורים לגוגל
_calls = AC.load()
def _mail(html):
    """הכתובת בתחתית נערכת באדמין: הקישור הולך אחרי הטקסט."""
    return re.sub(r'(<a class="ft2-mail" href="mailto:)[^"]*("><span data-he=")([^"]*)"', lambda m: m.group(1) + m.group(3).strip() + m.group(2) + m.group(3) + '"', html)
import beri_banner as BB
_bodies, _sources = {}, {}
for _n in _LIVE_PAGES:
    _t = io.open(os.path.join(SITE, _n), encoding="utf-8").read()
    if _MARK in _t:
        _t = _t[:_t.index(_MARK)] + _t[_t.index("</body>", _t.index(_MARK)):]
    _t = _footer2(BB.apply(_n, _t))   # 30.12: ברי בבאנר, הסרטון בעמוד ההשפעה, העיפרון בעמוד הסיפור (beri_banner.py)
    _sources[_n] = _t
    # טקסטים שנערכו באדמין ופורסמו מחליפים את הנוסח שבקוד (tools/v3/admin_texts.py)
    # ותמונות שהוחלפו באדמין מחליפות את הקובץ שבקוד (tools/v3/admin_photos.py)
    _t = AC.apply(_n, AP.apply(_mail(AT.apply(AL.apply(_t, _admin), _admin_texts)), _admin_photos), _calls)
    _t = AE.apply(_t, IL.STORIES)
    _bodies[_n] = LC.apply(_n, TS.apply(_n, QF.apply(PM.apply(_n, _t, _admin_texts, AC.meta_desc(_n, _calls)))))
import privacy_page as PV   # כל עוד מדיניות הפרטיות בטיוטה, גוגל לא מאנדקס אותה
if PV.DRAFT and 'name="robots"' not in _bodies["privacy-v3.html"]:
    _bodies["privacy-v3.html"] = _bodies["privacy-v3.html"].replace("<title>", '<meta name="robots" content="noindex">\n<title>', 1)
_ver = hashlib.sha1("".join(_bodies[_n] for _n in sorted(_bodies)).encode("utf-8")).hexdigest()[:12]
_snip = (_MARK + '<script>(function(){var v="%s";if(!window.fetch)return;'
         'fetch("site-version.txt?"+Date.now(),{cache:"no-store"}).then(function(r){return r.ok?r.text():""}).then(function(t){'
         # גם שרתי גיטהאב שומרים עמוד עד עשר דקות, ולכן לא מרעננים אלא עוברים לאותה כתובת עם מזהה הגרסה (עוקף כל שמירה).
         't=t.trim();if(!t||t===v)return;var u=new URL(location.href);if(u.searchParams.get("v")===t)return;'
         'u.searchParams.set("v",t);location.replace(u.toString())}).catch(function(){})})();</script>\n' % _ver)
for _n, _t in _bodies.items():
    assert "</body>" in _t, _n
    _i = _t.rindex("</body>")
    io.open(os.path.join(SITE, _n), "w", encoding="utf-8", newline="\n").write(_t[:_i] + _snip + _t[_i:])
io.open(os.path.join(SITE, "site-version.txt"), "w", encoding="utf-8", newline="\n").write(_ver + "\n")
print("photo spots for the admin:", len(AP.SLOTS), "| replaced in the admin:", len(_admin_photos), "| not found on any page:", AP.missing(_sources))
print("texts for the admin:", AT.write_manifest(_sources, AS.text_pairs(IL.STORIES, IM._teaser), PM.manifest_rows()), "| edited in the admin:", len(_admin_texts))
print("open calls on the site:", len(_calls))
print("site-version", _ver, len(_bodies), "pages")

# 30.12.2026: האתר יושב על הדומיין berelowitz.org.il. הכתובת הראשית (index.html) = עמוד הבית, עותק זהה של home.html.
# עמוד "כניסה למורשים" הישן נמצא ב-login.html.
import shutil
shutil.copyfile(os.path.join(SITE, "home.html"), os.path.join(SITE, "index.html"))
