# -*- coding: utf-8 -*-
"""30.12.2026 (לירון, לבקשת הקרן): בבאנר העליון של עמוד הבית התמונה של ברי במקום סרטון הנגרייה.
- עמוד הבית: התמונה של ברי (אותו מקום באדמין, heroPhoto / p_barry) בשחור לבן בצד שמול הטקסט, נמסה לסגול.
  הקטע "לזכר ברי" יורד לסוף העמוד, לפני רצועת הארגונים, כדי שברי לא יופיע פעמיים ברצף (מחליף את _story_first).
  הכפתור בבאנר מוביל לעמוד הסיפור (הנוסח שלו נערך באדמין, heroBtn).
- עמוד ההשפעה: סרטון הנגרייה עבר לראש העמוד, מאחורי הכותרת (p_heroVideo / p_heroPoster באדמין).
- עמוד הסיפור: העיפרון מצייר את האיור רק כשמגיעים מהכפתור שבבאנר (?draw=1). מהתפריט ומהקטע בעמוד הבית: האיור מוצג רגיל.
מופעל מהלולאה שבסוף make_v3.py, על העמודים החיים בלבד."""
import re

_HOME_CSS = """
<style id="beri-banner">
.hero-film{background:var(--purple)!important}
header.hero.hero-film>.hero-media{border:0!important;outline:0!important;box-shadow:none!important;background:none!important;display:block!important;visibility:visible!important;opacity:1!important;transform:none!important;position:absolute!important;z-index:0!important;top:76px!important;bottom:0!important;left:0!important;width:min(48%,calc(100svh * .74))!important;margin:0!important;padding:0!important;max-width:none!important}
body.lang-en header.hero.hero-film>.hero-media{left:auto!important;right:0!important;width:min(42%,calc(100svh * .66))!important}
header.hero.hero-film>.hero-media::before,header.hero.hero-film>.hero-media::after,header.hero.hero-film>.hero-media figure::before,header.hero.hero-film>.hero-media figure::after{display:none!important}
header.hero.hero-film>.hero-media figure{position:absolute!important;inset:0!important;margin:0!important;padding:0!important;overflow:hidden!important;border-radius:0!important;box-shadow:none!important;background:none!important;aspect-ratio:auto!important;width:auto!important;height:auto!important;max-width:none!important;opacity:.9!important;transform:none!important;-webkit-mask-image:linear-gradient(to right,#000 40%,rgba(0,0,0,.3) 72%,transparent 94%),linear-gradient(to top,transparent 0,#000 34%)!important;-webkit-mask-composite:source-in!important;mask-image:linear-gradient(to right,#000 40%,rgba(0,0,0,.3) 72%,transparent 94%),linear-gradient(to top,transparent 0,#000 34%)!important;mask-composite:intersect!important}
body.lang-en header.hero.hero-film>.hero-media figure{-webkit-mask-image:linear-gradient(to left,#000 40%,rgba(0,0,0,.3) 72%,transparent 94%),linear-gradient(to top,transparent 0,#000 34%)!important;mask-image:linear-gradient(to left,#000 40%,rgba(0,0,0,.3) 72%,transparent 94%),linear-gradient(to top,transparent 0,#000 34%)!important}
/* the photo is a little wider than its frame, so the dark smudge on its far edge stays outside */
header.hero.hero-film>.hero-media img{position:absolute!important;top:0!important;left:0!important;width:121.5%!important;max-width:none!important;height:100%!important;object-fit:cover!important;object-position:50% 0!important;filter:grayscale(1) contrast(1.08)!important;border-radius:0!important;box-shadow:none!important;transform:none!important;-webkit-mask:none!important;mask:none!important;opacity:1!important}
header.hero.hero-film>.hero-media figcaption{display:block!important;position:absolute!important;z-index:2!important;bottom:clamp(86px,10vw,170px)!important;left:clamp(20px,3vw,56px)!important;right:auto!important;margin:0!important;padding:0!important;direction:rtl!important;text-align:left!important;font-family:'Assistant',system-ui,sans-serif!important;font-size:15px!important;font-weight:400!important;letter-spacing:.04em!important;color:rgba(243,240,232,.86)!important;background:none!important;white-space:nowrap!important}
body.lang-en header.hero.hero-film>.hero-media figcaption{left:auto!important;right:clamp(20px,3vw,56px)!important;direction:ltr!important;text-align:right!important}
.hero-film .hero-veil,body.lang-en .hero-film .hero-veil{background:linear-gradient(to bottom,rgba(53,45,74,.5) 0,rgba(53,45,74,0) 20%),rgba(53,45,74,.12)!important}
body .hero-film .lead{color:#fff;font-weight:500}
body .hero-film .lead strong{font-weight:700}
/* a hairline showed on the fading edge at fractional widths */
header.hero.hero-film>.hero-media figure{clip-path:inset(0 3px 0 0)!important}
body.lang-en header.hero.hero-film>.hero-media figure{clip-path:inset(0 0 0 3px)!important}
@media(max-width:760px){
header.hero.hero-film>.hero-media figure,body.lang-en header.hero.hero-film>.hero-media figure{clip-path:none!important}
header.hero.hero-film>.hero-media,body.lang-en header.hero.hero-film>.hero-media{left:0!important;right:0!important;width:100%!important;top:0!important;bottom:auto!important;height:58svh!important}
header.hero.hero-film>.hero-media figure,body.lang-en header.hero.hero-film>.hero-media figure{-webkit-mask-image:linear-gradient(to top,transparent 0,#000 42%)!important;mask-image:linear-gradient(to top,transparent 0,#000 42%)!important}
header.hero.hero-film>.hero-media img{width:100%!important;object-position:50% 12%!important}
header.hero.hero-film>.hero-media figcaption{display:none!important}}
</style>
<script>/* the years stay in reading order (1938 to 2022) inside the right-to-left caption, also after a language switch */
document.addEventListener("DOMContentLoaded",function(){var c=document.querySelector(".hero-film>.hero-media figcaption");if(!c)return;
function fix(){var t=c.textContent,m=t.match(/\d{4}\s*[\u2013-]\s*\d{4}/);if(!m||c.querySelector("bdi"))return;
var i=t.indexOf(m[0]);c.textContent="";c.appendChild(document.createTextNode(t.slice(0,i)));var d=document.createElement("bdi");d.dir="ltr";d.textContent=m[0];c.appendChild(d);c.appendChild(document.createTextNode(t.slice(i+m[0].length)))}
fix();new MutationObserver(fix).observe(c,{childList:true,characterData:true,subtree:true})});</script>
"""

_IMPACT_CSS = """
<style id="impact-film">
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


def home(doc):
    if 'id="beri-banner"' in doc:
        return doc
    doc, n = re.subn(r'\s*<video class="hero-video".*?</video>', "", doc, count=1, flags=re.S)
    assert n == 1, "hero video not found"
    m = re.search(r'\s*<div class="hero-media[^"]*">.*?</figcaption>\s*</div>', doc, re.S)
    assert m, "hero media not found"
    media = m.group(0).strip()
    doc = doc[:m.start()] + doc[m.end():]
    veil = '<div class="hero-veil" aria-hidden="true"></div>'
    assert doc.count(veil) == 1
    doc = doc.replace(veil, media + "\n      " + veil, 1)
    # the button leads to Barry's page, where the pencil draws the illustration
    a = doc.index('<div class="hero-cta">'); b = doc.index("</div>", a)
    cta = doc[a:b]
    assert cta.count('href="impact-v3.html#stories"') == 1
    doc = doc[:a] + cta.replace('href="impact-v3.html#stories"', 'href="story-v3.html?draw=1"') + doc[b:]
    # "In memory of Barry" closes the page, just before the partners strip; the pen line opens it again
    s = doc.index('<!-- ===================== STORY'); w = doc.index('<!-- ===================== 1 \u00b7 HOW WE WORK')
    p = doc.index('<!-- ===================== PARTNERS')
    assert s < w < p
    block = doc[s:w]
    t = re.search(r'<svg class="thread[^>]*>.*?</svg>\s*', block, re.S)
    assert t
    block = t.group(0).rstrip() + "\n" + block[:t.start()].rstrip() + "\n\n"
    doc = doc[:s] + doc[w:p] + block + doc[p:]
    return doc.replace("</head>", _HOME_CSS + "</head>", 1)


def impact(doc):
    if 'id="impact-film"' in doc:
        return doc
    tag = '<section class="im-hero im-general" id="top">'
    assert doc.count(tag) == 1, "impact hero not found"
    doc = doc.replace(tag, tag +
        '\n  <video class="im-film" autoplay muted loop playsinline preload="metadata" poster="video/hero-nagaria-calm.jpg" aria-hidden="true"><source src="video/hero-nagaria-calm.mp4" type="video/mp4"></video>'
        '\n  <div class="im-film-veil" aria-hidden="true"></div>', 1)
    return doc.replace("</head>", _IMPACT_CSS + "</head>", 1)


def story(doc):
    if "draw=1" in doc:
        return doc
    import story_pencil as SP
    add = SP.ADD.replace(".story-photo.pd", ".sc-figure.pd").replace("querySelector('.story-photo')", "querySelector('.sc-figure')")
    assert ".story-photo" not in add
    add = add.replace("<script>(function(){", "<script>(function(){\nif(!/[?&]draw=1/.test(location.search))return;", 1)
    assert doc.count('<figure class="sc-figure') == 1
    i = doc.rindex("</body>")
    return doc[:i] + add + doc[i:]


_PAGES = {"home.html": home, "impact-v3.html": impact, "story-v3.html": story}


def apply(name, doc):
    return _PAGES[name](doc) if name in _PAGES else doc
