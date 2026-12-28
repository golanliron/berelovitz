# -*- coding: utf-8 -*-
"""
חיבור הטקסטים של כל עמודי האתר לאדמין (מערכת הקרן ⟵ מסך "האתר" ⟵ טקסטים).

כל טקסט שנכתב בקוד כ-data-he / data-en מקבל מזהה קבוע = טביעה של הנוסח המקורי (עברית + אנגלית).
  - texts-manifest.json : רשימת כל הטקסטים המקוריים ובאיזה עמוד הם מופיעים. המערכת קוראת אותה כדי להציג אותם לעריכה.
  - admin-texts.json    : הנוסחים שנערכו באדמין ופורסמו (נכתב ב-tools/build-home.mjs). כאן הם מוחלפים בעמודים.
הנוסח בקוד נשאר המקור: מי שמשנה טקסט בקוד מקבל מזהה חדש, ולכן אחרי שינוי כזה מריצים במערכת
  npx tsx scripts/sync-site-texts.ts --apply
עריכה שוטפת של נוסח נעשית באדמין ולא בקוד.
"""
import hashlib, io, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OVERRIDES = os.path.join(HERE, "admin-texts.json")
MANIFEST = os.path.join(HERE, "texts-manifest.json")

PAGE_ID = {"home.html": "home", "story-v3.html": "story", "vision-v3.html": "vision", "way-v3.html": "way",
           "focus-v3.html": "focus", "impact-v3.html": "impact", "grants-v3.html": "prize", "call-v3.html": "call",
           "contact-v3.html": "contact"}
ORDER = ["home", "story", "vision", "way", "focus", "impact", "prize", "call", "contact"]
SHARED_FROM = 5   # טקסט שמופיע בחמישה עמודים ומעלה = תפריט ותחתית, נערך פעם אחת

_RX = re.compile(r'data-he="([^"]*)" data-en="([^"]*)"([^>]*)>')


def _un(s):
    return s.replace("&quot;", '"').replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")


def _attr(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def _inner(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def text_id(he, en):
    return hashlib.sha1((he + "\n" + en).encode("utf-8")).hexdigest()[:10]


def load_overrides():
    if not os.path.exists(OVERRIDES):
        return {}
    data = json.load(io.open(OVERRIDES, encoding="utf-8"))
    return {k: v for k, v in data.items() if isinstance(v, dict) and v.get("he") and v.get("en")}


def scan(html):
    """[(id, he, en)] לפי סדר ההופעה בעמוד, מהנוסח המקורי שבקוד."""
    out = []
    for m in _RX.finditer(html):
        he, en = _un(m.group(1)), _un(m.group(2))
        out.append((text_id(he, en), he, en))
    return out


def apply(html, overrides):
    """מחליף בעמוד כל טקסט שנערך באדמין: שתי התכונות וגם הטקסט שמוצג בטעינה."""
    if not overrides:
        return html
    out, pos = [], 0
    for m in _RX.finditer(html):
        he_a, en_a = m.group(1), m.group(2)
        he, en = _un(he_a), _un(en_a)
        ov = overrides.get(text_id(he, en))
        if not ov or (ov["he"] == he and ov["en"] == en):
            continue
        out.append(html[pos:m.start()])
        out.append('data-he="%s" data-en="%s"%s>' % (_attr(ov["he"]), _attr(ov["en"]), m.group(3)))
        pos = m.end()
        for shown in (he, he_a):        # הטקסט שמוצג מיד אחרי התגית, בשתי צורות הכתיבה האפשריות
            if html.startswith(shown, pos):
                out.append(_inner(ov["he"]))
                pos += len(shown)
                break
    out.append(html[pos:])
    return "".join(out)


def write_manifest(pages, skip=(), extra=()):
    """pages: {שם קובץ: html מקורי}. כותב את רשימת הטקסטים, יציבה ומסודרת לפי עמוד ומיקום."""
    seen, order = {}, []
    skip = {text_id(he, en) for he, en in skip}     # סיפורי העשייה: נערכים בלשונית משלהם
    for pid in ORDER:
        name = [n for n, p in PAGE_ID.items() if p == pid][0]
        if name not in pages:
            continue
        for tid, he, en in scan(pages[name]):
            if tid in skip:
                continue
            if tid not in seen:
                seen[tid] = {"id": tid, "he": he, "en": en, "pages": []}
                order.append(tid)
            if pid not in seen[tid]["pages"]:
                seen[tid]["pages"].append(pid)
    texts = []
    for tid in order:
        t = seen[tid]
        t["section"] = "all" if len(t["pages"]) >= SHARED_FROM else t["pages"][0]
        texts.append(t)
    texts += list(extra)     # כותרות ותיאורים לגוגל (page_meta.py): לא מופיעים בגוף העמוד
    body = json.dumps({"texts": texts}, ensure_ascii=False, indent=1) + "\n"
    io.open(MANIFEST, "w", encoding="utf-8", newline="\n").write(body)
    return len(texts)
