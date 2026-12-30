# -*- coding: utf-8 -*-
"""סבב בדיקות מובייל + אנגלית, 28.12.2026. תיקוני תקלות בלבד, בלי שינוי בשפה העיצובית.
מוזרק בסוף ה-head של כל עמוד חי (make_v3.py), אחרי כל שאר העיצוב."""
import re

_OPEN = "<!--qa-fixes-->"
CSS = _OPEN + """<style>
/* חזון, אנגלית בטלפון (30.12): השורה המוזהבת נשברת אחרי generations ולא אחרי and for */
@media(max-width:700px){body.lang-en #vv .vv-hero h1 .vv-gold{text-wrap:wrap}}
/* תחומי המיקוד: כותרת התחום השני הייתה סגולה על סגול ולא נראתה */
#fa .fd-war h2{color:var(--ivory)}
/* פרס: הנקודה המפרידה נשארת בסוף השורה ולא פותחת שורה חדשה */
.im-group li+li::before{content:none!important}
.im-group li:not(:last-child)::after{content:"";display:inline-block;width:5px;height:5px;border-radius:50%;background:#B79B67;vertical-align:middle;margin-inline-start:18px}
/* טאבלט: הלוגו נמעך כי התפריט תפס את כל הרוחב */
@media(min-width:761px){.hdr-in .brand,.hdr-in .brand img{flex-shrink:0}.hdr-in .brand .brand-logo{width:51px}.hdr-in .brand .brand-name{width:110px}}
@media(min-width:761px) and (max-width:1100px){.hdr .nav-item>a{padding-inline:7px}.hdr-in .brand{padding-right:16px}.hdr-in .lang-toggle{margin-left:14px}}
@media(min-width:761px) and (max-width:900px){.hdr-in .brand .brand-name{display:none!important}}
@media(max-width:760px){
/* אנגלית: התפריט בטלפון נצמד לשמאל */
body.lang-en .hdr .nav a{text-align:left}
.hdr .lang-toggle{min-height:36px}
/* יצירת קשר: הקישור יורד שורה ונשאר עם היסט קטן */
.cx-top .cx-note a{margin-inline-start:0}
}
@media(max-width:900px){
/* אנגלית: הכותרת גבוהה יותר מבעברית ויצאה מאזור ההכהיה של הסרטון */
body.lang-en .hero-film .hero-veil{background:linear-gradient(to top,rgba(53,45,74,.86) 0%,rgba(53,45,74,.76) 45%,rgba(53,45,74,.66) 72%,rgba(53,45,74,.3) 100%)}
/* אנגלית: כותרות ארוכות יותר בכרטיסי תחומי המיקוד */
body.lang-en .f4-tile.has-ph::after{background:linear-gradient(to bottom,rgba(53,45,74,.95) 0%,rgba(53,45,74,.82) 44%,rgba(53,45,74,.12) 70%,rgba(53,45,74,.2) 78%,rgba(53,45,74,.8) 100%)}
}
/* שבירת שורות (לירון 28.12): לא נשארת מילה אחת לבד בשורה האחרונה. כותרות מתחלקות לשורות מאוזנות, פסקאות נסגרות יפה */
body{text-wrap:pretty}
h1,h2,h3,h4,.wx-lead,.fd-lead,.mg-t,.mg-cp,.f4-t,.w2-l,.w2-title,.sc-living,.sc-lead,.cl-em,.fa-tabs span,.im-links span,.wx-c li,.im-hero p,.hero-film .hl,.vv-hero span{text-wrap:balance}
@media(min-width:1101px){body:not(.lang-en) #strategic h2{white-space:nowrap}}
@media(min-width:761px){.im-stories .mg-head h2{white-space:nowrap!important;max-width:none!important}}
</style>
"""


def _bind(s):
    """רווח קשיח בין שתי המילים האחרונות, כדי שמילה אחת לא תרד לבד לשורה. רק במשפט של שלוש מילים ומעלה וכשהזוג קצר."""
    if "\u00a0" in s or "&nbsp;" in s or "<" in s or "&lt;" in s:
        return s
    w = s.rstrip().rsplit(" ", 2)
    if len(w) < 3 or not w[0].strip() or not w[1] or len(w[1]) + len(w[2]) > 24 or len(w[1]) > 12:
        return s
    return w[0] + " " + w[1] + "\u00a0" + w[2] + s[len(s.rstrip()):]


_PAIR = re.compile(r'data-he="([^"]*)" data-en="([^"]*)"([^>]*>)([^<]*)')


def _bind_all(html):
    def f(m):
        he, en, mid, txt = m.groups()
        return 'data-he="%s" data-en="%s"%s%s' % (_bind(he), _bind(en), mid, _bind(txt) if txt.strip() == he.strip() else txt)
    html = _PAIR.sub(f, html)
    html = html.replace("impact for generations.</span>", "impact for\u00a0generations.</span>")
    # המילון של עמוד הבית והסיפור (T.he / T.en), והטקסט ההתחלתי שלו בעמוד
    parts = lambda s: "<br>".join(_bind(x) for x in s.split("<br>"))
    html = re.sub(r'(?m)^(    \w+:")([^"\\]*)(",?)$', lambda m: m.group(1) + parts(m.group(2)) + m.group(3), html)
    html = re.sub(r'(<(?:h[1-4]|p|span)[^>]* data-t="[^"]*"[^>]*>)([^<]+)(</)', lambda m: m.group(1) + _bind(m.group(2)) + m.group(3), html)
    return re.sub(r'(<h[1-4]>)([^<]+)(</h)', lambda m: m.group(1) + _bind(m.group(2)) + m.group(3), html)


def apply(html):
    html = _bind_all(html)
    if _OPEN in html:
        a = html.index(_OPEN)
        html = html[:a] + html[html.index("</style>\n", a) + len("</style>\n"):]
    i = html.index("</head>")
    return html[:i] + CSS + html[i:]
