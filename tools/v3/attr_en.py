# -*- coding: utf-8 -*-
"""
תיאורי תמונות ותוויות לקוראי מסך (alt / aria-label) באנגלית.

הטקסט הגלוי עובר לאנגלית דרך data-he / data-en, אבל תכונות נשארו בעברית. כאן כל תכונה בעברית שיש לה תרגום
מקבלת לידה data-en-<תכונה>, והסקריפט של החלפת השפה (JS) מחליף ביניהן.
שמות הארגונים בקיר הלוגואים מגיעים מהאדמין (שותפים ⟵ שם באנגלית), דרך tools/build-home.mjs.
"""
import re

LABELS = {
    "ניווט": "Navigation",
    "תחומי המיקוד": "Focus areas",
    "פרקי הסיפור": "Chapters of the story",
    "דרכי הפעולה": "How we work",
    "להמשך": "Continue",
    "סגירה": "Close",
    "ברי ברלוביץ׳ ז״ל": "Barry Berelowitz",
    "קרן ברלוביץ׳": "Berelowitz Family Foundation",
}
PHOTO = ("תצלום מפעילות ", "Photograph from the work of ")

JS = """
  ["alt","title","aria-label"].forEach(function(a){ document.querySelectorAll("[data-en-"+a+"]").forEach(function(e){
    if(!e.hasAttribute("data-he-"+a)) e.setAttribute("data-he-"+a,e.getAttribute(a)||"");
    e.setAttribute(a,e.getAttribute((currentLang==="he"?"data-he-":"data-en-")+a)); }); });"""


def _esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def apply(html, stories):
    words = dict(LABELS)
    for s in stories:
        words[_esc(PHOTO[0] + s["org"][0])] = _esc(PHOTO[1] + s["org"][1])

    def sub(m):
        en = words.get(m.group(2))
        return m.group(0) + (' data-en-%s="%s"' % (m.group(1), en) if en else "")
    # data-t-aria וכדומה: תכונות שכבר מתורגמות מטבלת הטקסטים לא מופיעות ב-LABELS
    return re.sub(r'(?<=\s)(alt|aria-label)="([^"]*)"(?! data-en-)', sub, html)
