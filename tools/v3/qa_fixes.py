# -*- coding: utf-8 -*-
"""סבב בדיקות מובייל + אנגלית, 28.12.2026. תיקוני תקלות בלבד, בלי שינוי בשפה העיצובית.
מוזרק בסוף ה-head של כל עמוד חי (make_v3.py), אחרי כל שאר העיצוב."""
_OPEN = "<!--qa-fixes-->"
CSS = _OPEN + """<style>
/* תחומי המיקוד: כותרת התחום השני הייתה סגולה על סגול ולא נראתה */
#fa .fd-war h2{color:var(--ivory)}
/* פרס: הנקודה המפרידה נשארת בסוף השורה ולא פותחת שורה חדשה */
.im-group li+li::before{content:none!important}
.im-group li:not(:last-child)::after{content:"";display:inline-block;width:5px;height:5px;border-radius:50%;background:#B79B67;vertical-align:middle;margin-inline-start:18px}
/* טאבלט: הלוגו נמעך כי התפריט תפס את כל הרוחב */
@media(min-width:761px){.hdr-in .brand,.hdr-in .brand img{flex-shrink:0}.hdr-in .brand .brand-logo{width:51px}.hdr-in .brand .brand-name{width:110px}}
@media(min-width:761px) and (max-width:1100px){.hdr .nav-item>a{padding-inline:7px}.hdr-in .brand{padding-right:16px}.hdr-in .lang-toggle{margin-left:14px}}
@media(min-width:761px) and (max-width:900px){.hdr-in .brand .brand-name{display:none}}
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
</style>
"""


def apply(html):
    if _OPEN in html:
        a = html.index(_OPEN)
        html = html[:a] + html[html.index("</style>\n", a) + len("</style>\n"):]
    i = html.index("</head>")
    return html[:i] + CSS + html[i:]
