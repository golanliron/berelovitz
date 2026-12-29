# -*- coding: utf-8 -*-
"""
הכותרת והתיאור של כל עמוד פנימי, כמו שגוגל (וגם תצוגה מקדימה בוואטסאפ) מציגים אותם.

הנוסח כאן הוא ברירת המחדל. הוא נכנס לרשימת הטקסטים (section=meta), נערך במערכת ב"האתר" ⟵ טקסטים ⟵ "כותרות לגוגל",
וחוזר לכאן דרך admin-texts.json כמו כל טקסט אחר. הנוסחים לקוחים מהטקסטים שכבר כתובים בעמודים.
עמוד הבית: הכותרת והתיאור הם title / desc בטבלת TEXT של home-base.html.
"""
import json, re
import admin_texts as AT

_F = ("קרן משפחת ברלוביץ׳", "Berelowitz Family Foundation")


def _t(he, en):
    return (he + " | " + _F[0], en + " | " + _F[1])


# (עמוד, שם העמוד באדמין, כותרת, תיאור)
META = {
    "story-v3.html": ("הסיפור המשפחתי", _t("הסיפור של ברי ברלוביץ׳", "The story of Barry Berelowitz"),
        ("סיפורו של ברי ברלוביץ׳ ז״ל: חינוך, קהילה וציונות.",
         "The story of Barry Berelowitz: education, community and Zionism.")),
    "vision-v3.html": ("החזון והערכים", _t("החזון והערכים", "Vision and values"),
        ("אנו משקיעים באנשים וברעיונות היום, כדי שקהילות יוכלו לפרוח מחר, ולדורות הבאים.",
         "We invest in people and ideas today, so that communities can thrive tomorrow, and for generations to come.")),
    "way-v3.html": ("דרך הפעולה", _t("דרכי הפעולה", "How we work"),
        ("ביחד עם שותפים, אנחנו מחזקים אנשים וארגונים באמצעות מענקים אסטרטגיים, שותפויות, למידה ומדידה.",
         "Together with partners, we strengthen people and organizations through strategic grants, partnerships, learning and measurement.")),
    "focus-v3.html": ("תחומי המיקוד", _t("תחומי המיקוד", "Focus areas"),
        ("מתן הזדמנויות בחינוך לאוכלוסיות מוחלשות, וסיוע לנפגעי מלחמת חרבות ברזל, בדגש על לוחמים.",
         "Educational opportunities for disadvantaged populations, and support for those affected by the Swords of Iron war, with an emphasis on combat soldiers.")),
    "impact-v3.html": ("ההשפעה שלנו", _t("ההשפעה שלנו", "Our impact"),
        ("מבט על השינוי שמתרחש בשטח, בחיי אנשים ובקהילות. סיפורים מתוך פעילות הארגונים שהקרן תומכת בהם.",
         "A look at the change happening on the ground, in people's lives and in communities. Stories from the work of the organizations the foundation supports.")),
    "grants-v3.html": ("פרס ברלוביץ׳", _t("פרס ברלוביץ׳", "The Berelowitz Prize"),
        ("פרס ברלוביץ׳ לחיזוק אימפקט בעולם החברתי. הפרס מוענק לעמותות וליזמים חברתיים.",
         "The Berelowitz Prize, for strengthening impact in the social sector. The prize is awarded to nonprofits and social entrepreneurs.")),
    "call-v3.html": ("קולות קוראים", _t("קול קורא", "Call for proposals"),
        ("הקול הקורא של קרן משפחת ברלוביץ׳: הזדמנויות בחינוך לאוכלוסיות מוחלשות, וסיוע לנפגעי מלחמת חרבות ברזל.",
         "The call for proposals of the Berelowitz Family Foundation: educational opportunities for disadvantaged populations, and support for those affected by the Swords of Iron war.")),
    "contact-v3.html": ("יצירת קשר", _t("יצירת קשר", "Contact"),
        ("יצירת קשר עם קרן משפחת ברלוביץ׳.", "Contact the Berelowitz Family Foundation.")),
    "privacy-v3.html": ("מדיניות פרטיות ועוגיות", _t("מדיניות פרטיות ועוגיות", "Privacy and cookies policy"),
        ("איזה מידע נאסף באתר של קרן משפחת ברלוביץ׳, למה, ומה הזכויות שלכם.",
         "What information is collected on the Berelowitz Family Foundation website, why, and what your rights are.")),
}


def manifest_rows():
    rows = []
    for label, title, desc in META.values():
        for what, (he, en) in (("הכותרת", title), ("התיאור", desc)):
            rows.append({"id": AT.text_id(he, en), "he": he, "en": en, "pages": [], "section": "meta", "label": label + ": " + what})
    assert len({r["id"] for r in rows}) == len(rows)
    return rows


def _attr(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def _static(html, title, desc):
    html, a = re.subn(r"<title>.*?</title>", lambda m: "<title>" + _attr(title).replace("&quot;", '"') + "</title>", html, count=1, flags=re.S)
    html, b = re.subn(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + _attr(desc) + m.group(2), html, count=1)
    assert a and b, "title / description not found"
    return html


def _home_text(html, lang, key):
    """הערך של title / desc מטבלת TEXT שבעמוד (מה שנערך באדמין)."""
    s = html.index("var TEXT = {"); s = html.index("  %s: {" % lang, s)
    m = re.compile(r'^\s*%s:("(?:[^"\\]|\\.)*")' % key, re.M).search(html, s)
    return json.loads(m.group(1).replace("<\\/", "</").replace("<\\!--", "<!--"))


def apply(name, html, overrides, desc_now=None):
    """desc_now: תיאור (עברית, אנגלית) שגובר על הרגיל, כשיש קול קורא פתוח."""
    if name not in META:
        return _static(html, _home_text(html, "he", "title"), _home_text(html, "he", "desc"))
    _, title, desc = META[name]
    pick = lambda p: (lambda o: (o["he"], o["en"]) if o else p)(overrides.get(AT.text_id(*p)))
    title, desc = pick(title), desc_now or pick(desc)
    html = _static(html, title[0], desc[0])
    data = json.dumps({"he": [title[0], desc[0]], "en": [title[1], desc[1]]}, ensure_ascii=False).replace("<", "\\u003c")
    js = ('<script>(function(){var M=%s;function set(){var v=M[currentLang]||M.he;document.title=v[0];'
          'var d=document.querySelector(\'meta[name="description"]\');if(d)d.setAttribute("content",v[1])}'
          'var tl=window.toggleLang;window.toggleLang=function(){tl.apply(this,arguments);set()};set()})();</script>\n' % data)
    i = html.rindex("</body>")
    return html[:i] + js + html[i:]
