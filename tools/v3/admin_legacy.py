# -*- coding: utf-8 -*-
"""
מה שכתוב באדמין הוא מה שמוצג באתר, גם בטקסטים ובתמונות הוותיקים (המפתחות heroTitle, row1Text, quote...).

make_v3.py נבנה סביב הנוסחים הישנים של home-base.html ומחליף אותם תוך כדי הבנייה. לכן:
  freeze() : לפני הבנייה, הבסיס חוזר לנוסח הישן הקבוע (legacy-texts.json) כדי שהבנייה תמיד תצליח,
             והערכים האמיתיים מהאדמין נשמרים בצד.
  apply()  : בסוף הבנייה, הערכים מהאדמין נכנסים לכל עמוד: לטבלת TEXT ולטקסט שמוצג בטעינה.
לא מוסיפים יותר ב-make_v3.py החלפות של נוסח ותיק: משנים אותו באדמין.
"""
import io, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
FROZEN = os.path.join(HERE, "legacy-texts.json")
PORTRAIT = "beri-memorial-illustration.png"
SLOT_SRC = {"logo": "bff-logo-ink.png", "heroPhoto": "beri-cover-2026.jpg", "storyPortrait": PORTRAIT}

_ROW = re.compile(r'^\s*([A-Za-z_$][\w$]*):("(?:[^"\\]|\\.)*"),?\s*$')


def _dump(v):
    return json.dumps(v, ensure_ascii=False).replace("</script", "<\\/script").replace("<!--", "<\\!--")


def _load(s):
    return json.loads(s.replace("<\\!--", "<!--"))


def _block(html):
    a = html.index("var TEXT = {")
    m = re.compile(r"^\};", re.M).search(html, a)
    return a, m.end()


def read_table(html):
    a, b = _block(html)
    out, lang = {}, None
    for line in html[a:b].splitlines():
        h = re.match(r"^\s*(he|en): \{\s*$", line)
        if h:
            lang = out[h.group(1)] = {}
            continue
        m = _ROW.match(line)
        if m:
            lang[m.group(1)] = _load(m.group(2))
    assert len(out) == 2 and len(out["he"]) == len(out["en"]) > 50, "TEXT table"
    return out


def write_table(html, table):
    a, b = _block(html)
    langs = ["  %s: {\n%s\n  }" % (l, ",\n".join("    %s:%s" % (k, _dump(v)) for k, v in table[l].items())) for l in ("he", "en")]
    return html[:a] + "var TEXT = {\n" + ",\n".join(langs) + "\n};" + html[b:]


def _slot_re(key):
    return re.compile(r'(<img\b[^>]*\bdata-slot="%s"[^>]*\bsrc=")([^"]*)(")' % key)


def freeze(src):
    """מחזיר (בסיס בנוסח הקבוע, מה שבאדמין)."""
    src = src.replace("\r\n", "\n")
    admin = {"texts": read_table(src), "portrait": _slot_re("storyPortrait").search(src).group(2)}
    frozen = json.load(io.open(FROZEN, encoding="utf-8"))
    # עד שהנוסחים המעודכנים הוכנסו למערכת (28.12.2026) האדמין זהה לנוסח הישן, והעמוד נשאר כמו שהוא
    admin["moved"] = admin["texts"] != frozen
    src = write_table(src, frozen)
    for key, val in SLOT_SRC.items():
        src = _slot_re(key).sub(lambda m: m.group(1) + val + m.group(3), src)
    # שם של ארגון יכול להכיל מקף: בקיר הלוגואים הוא נשאר כמו שנכתב באדמין, ולא נתפס בהחלפת המקפים של העמוד
    a = src.index('<div class="logo-wall">'); b = src.index("\n      </div>", a)
    wall = src[a:b].replace("\u2014", "&#8212;").replace("\u05be", "&#1470;")
    return src[:a] + wall + src[b:], admin


def _hero_lines(v):
    """כותרת הפתיחה: כל שורה (מופרדת ב-<br>) נכנסת לאנימציה בנפרד."""
    if 'class="hl"' in v:
        return v
    return "".join('<span class="hl">%s</span>' % p.strip() for p in re.split(r"<br\s*/?>", v) if p.strip())


def _esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def apply(html, admin):
    if not admin["moved"]:
        return html.replace('src="%s"' % PORTRAIT, 'src="%s"' % admin["portrait"])
    page = read_table(html)
    final = {l: dict(page[l]) for l in page}
    for l in final:
        for k, v in admin["texts"][l].items():
            final[l][k] = _hero_lines(v) if k == "heroTitle" else v
    html = write_table(html, final)
    # הטקסט שמוצג לפני שהסקריפט רץ (וגם מה שגוגל קורא)
    for k, new in final["he"].items():
        old = page["he"].get(k)
        if not old or old == new:
            continue
        if re.search(r"(Aria|Alt)$", k):
            html = html.replace('alt="%s"' % _esc(old), 'alt="%s"' % _esc(new)).replace('aria-label="%s"' % _esc(old), 'aria-label="%s"' % _esc(new))
            continue

        def sub(m):
            t = re.search(r'data-t="(\w+)"', m.group(1))
            return m.group(0) if "data-he=" in m.group(1) or (t and t.group(1) != k) else m.group(1) + m.group(2) + new + m.group(3)
        html = re.sub(r"(<\w[^<>]*>)(\s*)" + re.escape(old) + r"(\s*<)", sub, html)
    return html.replace('src="%s"' % PORTRAIT, 'src="%s"' % admin["portrait"])
