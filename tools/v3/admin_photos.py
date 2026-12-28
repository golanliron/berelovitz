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
    "p_homeWar": "photos/home-war-ai.jpg",
    "p_wayIdeas": "photos/way-ideas.jpg",
    "p_wayGrow": "photos/way-grow.jpg",
    "p_wayChange": "photos/way-change.jpg",
    "p_focusEdu": "photos/focus-1.jpg",
    "p_focusWar": "photos/focus-war.jpg",
    "p_storyJesta": "photos/lib-jesta.jpg",
    "p_storyMigrash": "photos/lib-migrash.jpg",
    "p_storyNeurim": "photos/lib-neurim.jpg",
    "p_storyNevet": "photos/lib-nevet.jpg",
    "p_storyNitzan": "photos/lib-nitzan.jpg",
    "p_storyShinua": "photos/lib-shinua.jpg",
    "p_callEdu": "photos/call-edu-ai.jpg",
    "p_callWar": "photos/call-war-ai.jpg",
    "p_contact": "photos/way-bg-2.jpg",
}


# תמונות שלירון ביקשה להוריד מהאתר (28.12: "עדיף תמונה אמיתית"). במערכת המקום עדיין רשום עם הקובץ הישן
# (SiteSlot + SITE_SLOTS ב-src/lib/site.ts), ולכן הפרסום משם היה מחזיר אותן. כאן הן לא נחשבות בחירה מהאדמין.
# כשמעדכנים במערכת את שני המקומות לקבצים החדשים, אפשר לרוקן את הרשימה.
RETIRED = {
    "p_wayChange": "photos/way-bg-3.jpg",      # תמונת AI של כביש ⟵ way-change.jpg (שינוע חברתי)
    "p_focusWar": "photos/focus-war-ai.jpg",   # תמונת AI של נעליים ותיק ⟵ focus-war.jpg (שינוע חברתי)
}


def load_overrides():
    if not os.path.exists(OVERRIDES):
        return {}
    data = json.load(io.open(OVERRIDES, encoding="utf-8"))
    return {k: v for k, v in data.items() if k in SLOTS and isinstance(v, str) and v and v != SLOTS[k] and RETIRED.get(k) != v}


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
