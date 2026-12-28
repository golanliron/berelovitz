# -*- coding: utf-8 -*-
"""
חיבור התמונות של עמודי האתר לאדמין (מערכת הקרן ⟵ מסך "האתר" ⟵ מדיה ⟵ "התמונות באתר").

לכל מקום באתר שמציג צילום יש מפתח קבוע (p_...) והקובץ שכתוב בקוד.
כשמחליפים תמונה באדמין ומפרסמים, tools/build-home.mjs כותב את הבחירה ל-admin-photos.json,
וכאן הנתיב מוחלף בעמודים. הקוד עצמו לא משתנה: מי שמחליף קובץ בקוד מעדכן גם את SLOTS כאן
ואת SITE_SLOTS במערכת (src/lib/site.ts).
"""
import io, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OVERRIDES = os.path.join(HERE, "admin-photos.json")

SLOTS = {
    "p_homeWay1": "photos/home-way-1.jpg",
    "p_homeWay2": "photos/home-way-2.jpg",
    "p_homeWay3": "photos/way-3-family.jpg",
    "p_homeEdu": "photos/home-edu.jpg",
    "p_homeWar": "photos/home-war-zaka.jpg",
    "p_wayIdeas": "photos/way-ideas.jpg",
    "p_wayGrow": "photos/way-grow.jpg",
    "p_wayChange": "photos/way-change.jpg",
    "p_focusEdu": "photos/focus-1.jpg",
    "p_focusWar": "photos/focus-war.jpg",
    "p_callEdu": "photos/call-edu-dafna.jpg",
    "p_callWar": "photos/call-war-dialog.jpg",
    "p_contact": "photos/way-bg-2.jpg",
    "p_barry": "beri-hero-wide-2026.jpg",
    "p_storyBg": "beri-hero-wide.png",
    # הלוגו בכותרת: סמל ה־B ושם הקרן, כל אחד לרקע בהיר ולרקע כהה. הסמל מופיע גם כעיטור עדין ברקע
    "p_logoMark": "bff-mark-ink.png",
    "p_logoMarkLight": "bff-mark-light.png",
    "p_logoName": "bff-name-ink.png",
    "p_logoNameLight": "bff-name-light.png",
    # סרטון הרקע של עמוד הבית, והתמונה שמוצגת עד שהוא נטען (מגיעה מהמערכת יחד עם הסרטון)
    "p_heroVideo": "video/hero-nagaria-calm.mp4",
    "p_heroPoster": "video/hero-nagaria-calm.jpg",
}


# 28.12: לירון ביקשה תמונה אמיתית במקום הכלניות (AI). במערכת המקום עדיין רשום עם הקובץ הישן, ולכן הוא לא נחשב בחירה מהאדמין.
RETIRED = {"p_homeWar": "photos/home-war-ai.jpg", "p_callEdu": "photos/call-edu-ai.jpg", "p_callWar": "photos/call-war-ai.jpg"}


def load_overrides(moved=True):
    """moved: האדמין כבר יושר לאתר (admin_legacy.py), ומכאן כל בחירה בו קובעת, גם של תמונה ישנה."""
    if not os.path.exists(OVERRIDES):
        return {}
    data = json.load(io.open(OVERRIDES, encoding="utf-8"))
    return {k: v for k, v in data.items() if k in SLOTS and isinstance(v, str) and v and v != SLOTS[k] and (moved or RETIRED.get(k) != v)}


def apply(html, overrides):
    """מחליף את הקובץ שבקוד בקובץ שנבחר באדמין, בכל מקום שבו הוא מופיע בעמוד."""
    if not overrides:
        return html
    # שני שלבים, כדי שהחלפה בין שתי תמונות (א במקום ב, ב במקום א) לא תתנגש
    for i, key in enumerate(sorted(overrides)):
        html = html.replace(SLOTS[key], "\x00photo%d\x00" % i)
    for i, key in enumerate(sorted(overrides)):
        html = html.replace("\x00photo%d\x00" % i, overrides[key])
    return html


def missing(pages):
    """מקומות שהקובץ שלהם כבר לא מופיע באף עמוד: סימן שהקוד השתנה ו-SLOTS לא עודכן."""
    everything = "".join(pages.values())
    return sorted(k for k, p in SLOTS.items() if p not in everything)
