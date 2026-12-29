# -*- coding: utf-8 -*-
"""
עמוד "מדיניות פרטיות ועוגיות" (privacy-v3.html), 29.12.2026, לבקשת לירון.

הנוסח נכתב לפי מה שהאתר עושה בפועל (נבדק בקוד ב-29.12.2026), ולפי דרישות היידוע של
חוק הגנת הפרטיות, התשמ"א 1981 (סעיף 11 וזכויות העיון והתיקון בסעיפים 13 ו-14), כולל תיקון 13:
  - טופס יצירת קשר: שם מלא, שם הארגון, נושא, טלפון, דוא"ל, תוכן הפנייה
    ⟵ גיליון Google, הודעת דוא"ל לצוות הקרן, ומערכת הקרן (Vercel + Neon).
  - טופס הקול הקורא (כשקול קורא פתוח) ⟵ מערכת הקרן.
  - בדפדפן: בחירת השפה (localStorage: bffLang), וסימונים לביקור הנוכחי (sessionStorage).
  - אין עוגיות, אין כלי סטטיסטיקה, אין פרסום. הגופנים נטענים מ-Google Fonts. האתר מאוחסן ב-GitHub Pages.
אם משהו מאלה משתנה (למשל מוסיפים Google Analytics), חובה לעדכן את העמוד, ואז גם תידרש חלונית הסכמה.

✅ 29.12: לירון אישרה את הנוסח. הקישור בפוטר (make_v3.py), ושורת היידוע ליד הטפסים (contact_page.py, live_call.py).
"""

DRAFT = False
UPDATED = ("29 בדצמבר 2026", "December 29, 2026")
MAIL = "brachabach.impact@gmail.com"   # אותה כתובת שבתחתית האתר; להחליף יחד איתה

CSS = """<style>
#pv{direction:rtl;color:var(--purple);background:var(--ivory)}
body.lang-en #pv{direction:ltr}
#pv h1,#pv h2,#pv p,#pv ul{margin:0;padding:0}
#pv h1,#pv h2{font-family:var(--serif);font-weight:300;letter-spacing:-.03em}
body.lang-en #pv h1,body.lang-en #pv h2{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
.pv-top{padding:clamp(44px,5vw,92px) var(--gutter) clamp(30px,3.2vw,56px)!important;max-width:1320px;margin:0 auto}
#pv .pv-top h1{font-size:clamp(32px,3.75vw,64px);line-height:1.12}
.pv-meta{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:clamp(14px,1.4vw,22px)!important;font-family:var(--sans);font-size:clamp(14px,1vw,16px);color:rgba(53,45,74,.7)}
.pv-draft{font-weight:700;color:var(--purple);background:rgba(198,142,116,.26);border:1px dashed #C68E74;border-radius:999px;padding:3px 12px}
#pv .pv-intro{margin-top:clamp(20px,2vw,34px)!important;font-family:var(--sans);font-size:clamp(18px,1.4vw,22px);line-height:1.6;max-width:40em}
.pv-body{max-width:1320px;margin:0 auto;padding:0 var(--gutter) clamp(56px,6vw,110px)!important}
.pv-sec{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:clamp(16px,2vw,32px);padding-block:clamp(26px,2.6vw,44px);border-top:1px solid rgba(183,155,103,.7);scroll-margin-top:90px}
#pv .pv-sec h2{grid-column:1 / span 4;font-size:clamp(23px,2vw,32px);line-height:1.2}
.pv-txt{grid-column:5 / -1;font-family:var(--sans);font-size:clamp(16px,1.2vw,18px);line-height:1.7;max-width:44em}
#pv .pv-txt p+p,#pv .pv-txt p+ul,#pv .pv-txt ul+p{margin-top:.8em}
#pv .pv-txt ul{list-style:none}
#pv .pv-txt li{position:relative;padding-inline-start:20px}
#pv .pv-txt li+li{margin-top:.45em}
.pv-txt li::before{content:"";position:absolute;inset-inline-start:0;top:.78em;width:9px;height:1px;background:#B79B67}
.pv-txt a{color:inherit;text-decoration:none;border-bottom:1px solid #B79B67}
.pv-txt a:hover{border-bottom-color:var(--purple)}
.pv-txt a:focus-visible{outline:2px solid var(--purple);outline-offset:4px}
.pv-ltr{direction:ltr;unicode-bidi:embed}
@media(max-width:860px){
.pv-sec{display:block}
#pv .pv-sec h2{margin-bottom:12px!important}
}
</style>
"""

_M = '<a class="pv-ltr" href="mailto:%s">%s</a>' % (MAIL, MAIL)

# כל מקטע: (מזהה, כותרת עברית, כותרת אנגלית, [פריטים]).
# פריט: ("p", עברית, אנגלית) או ("ul", [(עברית, אנגלית), ...]).
SECTIONS = [
    ("who", "מי אנחנו", "Who we are", [
        ("p", "האתר מופעל על ידי קרן משפחת ברלוביץ׳ (להלן: הקרן). הקרן היא בעלת השליטה במידע האישי שנמסר דרך האתר.",
              "This website is operated by the Berelowitz Family Foundation (the Foundation). The Foundation is the controller of the personal information submitted through the website."),
        ("p", "לכל שאלה או בקשה בנושא פרטיות אפשר לפנות אלינו בכתובת {M}.",
              "For any question or request about privacy, you can write to us at {M}."),
    ]),
    ("what", "איזה מידע נאסף", "What information we collect", [
        ("p", "אנחנו אוספים רק מידע שאתם בוחרים למסור לנו, ומידע טכני מצומצם שנרשם באופן אוטומטי בכל אתר.",
              "We collect only information you choose to give us, and the limited technical information that every website records automatically."),
        ("ul", [
            ("טופס יצירת קשר: שם מלא, שם הארגון, נושא הפנייה, טלפון, כתובת דואר אלקטרוני ותוכן הפנייה.",
             "Contact form: full name, organization name, subject, phone number, email address and the content of your message."),
            ("הגשת בקשה במסגרת קול קורא, כשקול קורא פתוח: פרטי הארגון, פרטי אנשי הקשר, התשובות לשאלון והמסמכים שתצרפו.",
             "An application to a call for proposals, when a call is open: details of the organization, details of the contact people, your answers to the questionnaire and the documents you attach."),
            ("מידע טכני: כתובת IP, סוג הדפדפן והמכשיר ומועד הכניסה. המידע הזה נרשם אצל ספקי האחסון שלנו לצורכי תפעול ואבטחה.",
             "Technical information: IP address, browser and device type, and time of access. This information is recorded by our hosting providers for operation and security."),
        ]),
        ("p", "אנא אל תכללו בפנייה מידע רגיש שאינו נדרש, כמו מידע רפואי או פרטים מזהים של מוטבים.",
              "Please do not include sensitive information that is not needed, such as medical information or identifying details of beneficiaries."),
    ]),
    ("duty", "האם חובה למסור את המידע", "Whether you must provide the information", [
        ("p", "אין עליכם חובה חוקית למסור מידע. מסירת המידע תלויה ברצונכם ובהסכמתכם. עם זאת, בלי הפרטים המסומנים כחובה בטופס לא נוכל להשיב לפנייה או לבחון בקשה.",
              "You are under no legal obligation to provide information. Providing it depends on your wish and your consent. However, without the details marked as required in a form, we will not be able to answer your message or review an application."),
    ]),
    ("why", "לאילו מטרות", "What we use it for", [
        ("ul", [
            ("מענה לפניות שנשלחו אלינו.", "Answering the messages sent to us."),
            ("בחינת בקשות לתמיכה, ניהול הליך הקול הקורא, קשר עם הארגונים המגישים וליווי המענקים.",
             "Reviewing applications for support, running the call for proposals, staying in touch with applicant organizations and following up on grants."),
            ("תפעול האתר ושמירה על אבטחתו.", "Operating the website and keeping it secure."),
            ("עמידה בדרישות הדין.", "Complying with legal requirements."),
        ]),
        ("p", "איננו שולחים דיוור שיווקי, ואיננו מוכרים מידע או מעבירים אותו לצורכי פרסום.",
              "We do not send marketing messages, and we do not sell information or share it for advertising."),
    ]),
    ("share", "למי המידע נמסר", "Who receives the information", [
        ("ul", [
            ("צוות הקרן, ומי שפועל מטעמה בבחינת הבקשות ובליווי המענקים.",
             "The Foundation's team, and those who act on its behalf in reviewing applications and following up on grants."),
            ("ספקי שירותי מחשוב שמאחסנים ומעבדים את המידע בשבילנו: Google (הטפסים, הגיליון, הדואר האלקטרוני והגופנים), חברת Vercel וחברת Neon (מערכת הקרן ומסד הנתונים שלה) וחברת GitHub (אחסון האתר).",
             "Technology providers that store and process the information for us: Google (forms, spreadsheet, email and fonts), Vercel and Neon (the Foundation's system and its database) and GitHub (website hosting)."),
            ("רשויות מוסמכות, כאשר הדין מחייב זאת.", "Competent authorities, where the law requires it."),
        ]),
        ("p", "השרתים של הספקים האלה עשויים להימצא מחוץ לישראל, ולכן ייתכן שהמידע יישמר ויעובד גם מחוץ לישראל.",
              "The servers of these providers may be located outside Israel, so the information may also be stored and processed outside Israel."),
    ]),
    ("keep", "כמה זמן המידע נשמר", "How long we keep it", [
        ("p", "המידע נשמר כל עוד הוא נדרש למטרות שלשמן נמסר, או כל עוד הדין מחייב אותנו לשמור אותו. אפשר לבקש מאיתנו בכל עת למחוק מידע שנמסר לנו.",
              "Information is kept for as long as it is needed for the purposes for which it was provided, or for as long as the law requires us to keep it. You may ask us at any time to delete information you gave us."),
    ]),
    ("secure", "אבטחת מידע", "Security", [
        ("p", "אנחנו נוקטים אמצעים מקובלים לשמירה על המידע, והגישה אליו מוגבלת למורשים בלבד. עם זאת, שום מערכת אינה חסינה לחלוטין, ואיננו יכולים להבטיח הגנה מוחלטת.",
              "We take accepted measures to protect the information, and access to it is limited to authorized people only. However, no system is completely immune, and we cannot guarantee absolute protection."),
    ]),
    ("rights", "הזכויות שלכם", "Your rights", [
        ("p", "לפי חוק הגנת הפרטיות, התשמ״א 1981, אתם זכאים לעיין במידע שנשמר עליכם, ולבקש לתקן או למחוק מידע שאינו נכון, שלם, ברור או מעודכן.",
              "Under the Israeli Protection of Privacy Law, 5741 1981, you are entitled to review the information kept about you, and to ask for information that is not correct, complete, clear or up to date to be corrected or deleted."),
        ("p", "לבקשות כאלה, או כדי לחזור בכם מהסכמה שנתתם, כתבו לנו בכתובת {M}. נשיב בתוך המועדים הקבועים בדין. אם אינכם מרוצים מהמענה, אפשר לפנות לרשות להגנת הפרטיות.",
              "For such requests, or to withdraw a consent you have given, write to us at {M}. We will reply within the time set by law. If you are not satisfied with our answer, you may contact the Israeli Privacy Protection Authority."),
    ]),
    ("cookies", "עוגיות ואחסון בדפדפן", "Cookies and browser storage", [
        ("p", "האתר אינו משתמש בעוגיות (Cookies) של מעקב, פרסום או סטטיסטיקה, ואין בו כלים שעוקבים אחרי הגולשים. לכן אין באתר חלונית הסכמה לעוגיות.",
              "This website does not use tracking, advertising or analytics cookies, and it has no tools that follow visitors. That is why there is no cookie consent banner on the site."),
        ("p", "כדי שהאתר יפעל כראוי נשמרים בדפדפן שלכם פרטים טכניים בלבד:",
              "For the website to work properly, only technical details are saved in your browser:"),
        ("ul", [
            ("השפה שבחרתם, עברית או אנגלית. נשמרת במכשיר עד שתמחקו אותה.",
             "The language you chose, Hebrew or English. Kept on your device until you delete it."),
            ("סימונים טכניים לביקור הנוכחי, למשל שסרטון הפתיחה כבר הוצג. נמחקים כשסוגרים את הלשונית.",
             "Technical markers for the current visit, for example that the opening film has already been shown. Deleted when you close the tab."),
        ]),
        ("p", "הפרטים האלה נשארים במכשיר שלכם, אינם מזהים אתכם ואינם נשלחים אלינו. אפשר למחוק אותם בכל עת דרך הגדרות הדפדפן.",
              "These details stay on your device, do not identify you and are not sent to us. You can delete them at any time in your browser settings."),
        ("p", "הגופנים באתר נטענים משירות Google Fonts, ולשם כך הדפדפן שלכם פונה לשרתי Google. הקישור ״כניסה למורשים״ מוביל למערכת נפרדת של הקרן, שמשתמשת בעוגייה הכרחית לצורך ההתחברות בלבד.",
              "The fonts on this website are loaded from Google Fonts, which means your browser contacts Google's servers. The \u201cAuthorized access\u201d link leads to a separate system of the Foundation, which uses a strictly necessary cookie for signing in only."),
    ]),
    ("links", "קישורים לאתרים אחרים", "Links to other websites", [
        ("p", "באתר יש קישורים לאתרים של ארגונים שהקרן תומכת בהם. המדיניות הזו אינה חלה עליהם, ומומלץ לקרוא את מדיניות הפרטיות של כל אתר.",
              "The website includes links to the websites of organizations the Foundation supports. This policy does not apply to them, and we recommend reading the privacy policy of each website."),
    ]),
    ("changes", "שינויים במדיניות", "Changes to this policy", [
        ("p", "אם נעדכן את המדיניות, הנוסח המעודכן יפורסם בעמוד הזה, עם תאריך העדכון.",
              "If we update this policy, the updated text will be published on this page, with the date of the update."),
    ]),
]


def install(g):
    T = g["T"]

    def _p(tag, he, en):
        # פסקה עם כתובת הדואר: הטקסט שלפני ושאחרי הם שני קטעים נפרדים, והקישור ביניהם (כך גם החלפת השפה עובדת)
        if "{M}" not in he:
            return T(tag, he, en)
        (h1, h2), (e1, e2) = he.split("{M}"), en.split("{M}")
        return "<%s>%s %s%s</%s>" % (tag, T("span", h1.rstrip(), e1.rstrip()), _M, T("span", h2, e2), tag)

    def page_privacy(name="privacy-v3.html"):
        top = ('<section class="pv-top" id="top">\n  ' + T("h1", "מדיניות פרטיות ועוגיות", "Privacy and cookies policy")
               + '\n  <p class="pv-meta">' + T("span", "עדכון אחרון: " + UPDATED[0], "Last updated: " + UPDATED[1])
               + (T("span", "טיוטה לאישור", "Draft for approval", "pv-draft") if DRAFT else "") + "</p>\n  "
               + T("p", "קרן משפחת ברלוביץ׳ מכבדת את הפרטיות של המבקרים באתר ושל הפונים אליה. כאן מוסבר בפשטות איזה מידע נאסף באתר, למה, ומה הזכויות שלכם.",
                   "The Berelowitz Family Foundation respects the privacy of the visitors to this website and of those who contact it. This page explains simply what information is collected on the website, why, and what your rights are.", "pv-intro")
               + "\n</section>\n")
        secs = []
        for sid, he, en, items in SECTIONS:
            body = []
            for it in items:
                if it[0] == "p":
                    body.append(_p("p", it[1], it[2]))
                else:
                    body.append("<ul>" + "".join(_p("li", a, b) for a, b in it[1]) + "</ul>")
            secs.append('<section class="pv-sec" id="%s">\n  %s\n  <div class="pv-txt">%s</div>\n</section>\n' % (sid, T("h2", he, en), "\n    ".join(body)))
        return (CSS + '<div id="pv">\n' + top + '<div class="pv-body">\n' + "".join(secs) + "</div>\n</div>\n",
                "מדיניות פרטיות ועוגיות", "Privacy and cookies policy", "")

    g["page_privacy"] = page_privacy
    g["PAGES"]["privacy-v3.html"] = page_privacy
