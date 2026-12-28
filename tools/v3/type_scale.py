# -*- coding: utf-8 -*-
"""סולם גדלים אחד לכל העמודים הפנימיים (לירון אישרה 28.12.2026). עמוד הבית לא נוגעים.
במסך 1440: כותרת ראשית 80 · משנית 54 · רמה שלישית 32 · משפט פתיחה 23 · פסקה 19. בטלפון הכול קטן באותו היגיון.
לשנות גודל = לשנות משתנה אחד כאן. מספרים גדולים, ציטוטים ותוויות קטנות נשארו כמו שהיו."""
_OPEN = "<!--type-scale-->"
_ROLES = [
    ("--t-h1", "#vv .vv-hero h1,#wx .wx-hero h1,.fa-mast h1,#im .im-title h1,.im-hero h1,.im-prize h1,.im-prize h2,#cl .co-item .co-name,.cl-hero h1,.cx-top h1,.sc-open .sc-title"),
    ("--t-h2", "#vv .vv-fam h2,#vv .vv-man h2,#vv .vv-next h2,#wx h2,.fd h2,.im-stories .mg-head h2,.mg-lead .mg-t,.mp h2,.cl-topics h2,.sc-story .sc-h,.sc-open h3"),
    ("--t-h3", ".fd .fd-lead,.im-prize h3,.cl-topics h3,.mg-card .mg-t"),
    ("--t-lead", "#vv .vv-hero .vv-sub,#vv .vv-fam-text .vv-lead,#wx .wx-sub,#wx .wx-lead,.fa-mast .fa-sub,.im-hero p,.im-stories .mg-head p,.im-prize h1+p,.im-prize h2+p,.cx-top .cx-note,.sc-open .sc-lead"),
    ("--t-body", "#vv .vv-fam-text p:not(.vv-lead),#vv .vv-list p,#vv .vv-next p,#wx .wx-text,.fd .fd-text,.mg-card .mg-x,.mp li p,.sc-mem p,.sc-story .sc-p"),
]


def css():
    out = [":root{--t-h1:clamp(38px,5.556vw,112px);--t-h2:clamp(30px,3.75vw,76px);--t-h3:clamp(23px,2.22vw,44px);--t-lead:clamp(19px,1.6vw,32px);--t-body:clamp(17px,1.32vw,26px)}"]
    for var, sel in _ROLES:
        out.append("%s{font-size:var(%s)!important}" % (sel, var))
    # הכרטיס המוביל בסיפורי העשייה הוא כותרת משנית, לא כותרת כרטיס
    out.append(".mg-lead .mg-card .mg-t{font-size:var(--t-h2)!important}")
    # המשפט בתחומי המיקוד קטן יותר מקודם, ולכן מותר לו רוחב מלא
    out.append(".fd .fd-lead{line-height:1.25!important;max-width:24em!important}")
    # המספר 02 צריך מקום מעל התמונה, כי הטקסט לידה התקצר. באנגלית המספר 01 עובר לצד התמונה, כמו בעברית
    out.append("@media(min-width:901px){#fa .fd.fd-war{padding-top:calc(clamp(120px,19vw,360px)*.8 + clamp(10px,1.4vw,26px) + 14px)!important}body.lang-en .fd-edu .fd-no{inset-inline-start:auto;inset-inline-end:var(--gutter)}}")
    # הסיפור של ברי: הכותרת בשתי שורות ולא נוגעת בדיוקן
    out.append("@media(min-width:761px){.sc-open .sc-title{white-space:normal!important;line-height:1.08}}")
    # יצירת קשר: אותו פונט כותרות כמו בכל האתר
    out.append("body:not(.lang-en) .cx-top h1{font-family:var(--serif)!important}")
    return "\n".join(out)


def apply(name, html):
    if _OPEN in html:
        a = html.index(_OPEN)
        html = html[:a] + html[html.index("</style>\n", a) + len("</style>\n"):]
    if name == "home.html":
        return html
    i = html.index("</head>")
    return html[:i] + _OPEN + "<style>\n" + css() + "\n</style>\n" + html[i:]
