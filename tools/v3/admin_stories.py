# -*- coding: utf-8 -*-
"""
סיפורי העשייה מהאדמין (מערכת הקרן ⟵ מסך "האתר" ⟵ סיפורי עשייה).

tools/build-home.mjs כותב את הסיפורים שפורסמו ל-admin-stories.json, וכאן הם מחליפים את STORIES שב-impact_library.py.
אין קובץ או שהוא ריק: האתר מציג את הסיפורים שבקוד. מרגע שיש, מוסיפים, עורכים ומסדרים סיפורים רק באדמין.
"""
import io, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "admin-stories.json")


def _clean(v):
    """הטקסטים נכנסים ישר ל-HTML. המערכת חוסמת < ו->, וכאן זו הגנה שנייה."""
    if isinstance(v, str):
        return v.replace("<", "").replace(">", "")
    if isinstance(v, list):
        return tuple(_clean(x) for x in v)
    return v


def load(default, org_scope, project_scope):
    if not os.path.exists(FILE):
        return default
    rows = json.load(io.open(FILE, encoding="utf-8"))
    if not rows:
        return default
    out = []
    for r in rows:
        num = _clean(r.get("num"))
        out.append({"id": r["id"], "focus": list(r.get("focus") or []), "org": _clean(r["org"]), "title": _clean(r["title"]), "text": _clean(r["text"]),
                    "teaser": _clean(r.get("teaser")), "num": num, "cap": _clean(r.get("cap")), "photo": r["photo"], "ar": r["width"] / r["height"],
                    "more": _clean(r.get("more")), "credit": _clean(r.get("credit")), "src": _clean(r.get("source")),
                    "scope": (org_scope if r.get("orgScope") else project_scope) if num else None})
    return out


def text_pairs(stories, teaser, extra=()):
    """כל זוגות הטקסט של הסיפורים: הם נערכים בלשונית הסיפורים, ולכן לא נכנסים לרשימת הטקסטים הכללית."""
    out = set(extra)
    for s in stories:
        for k in ("org", "title", "cap"):
            if s.get(k):
                out.add(tuple(s[k]))
        out.add(tuple(teaser(s)))
    return out
