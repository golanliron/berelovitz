# -*- coding: utf-8 -*-
"""
קול קורא פתוח באתר. מנוהל במערכת: מסלולים ⟵ המסלול ⟵ "הצגה באתר הקרן".

tools/build-home.mjs כותב את הקולות הפתוחים ל-admin-calls.json. כשיש קול פתוח, ראש העמוד call-v3.html מציג אותו
עם המועד האחרון וכפתור הגשה, והמשפט בעמוד יצירת קשר מפסיק לומר שהקול "ייפתח". כשאין, העמודים נשארים כמו שהם.
ההחלפה נעשית אחרי שנאספה רשימת הטקסטים, כך שהטקסטים הרגילים נשארים לעריכה באדמין גם בזמן שקול פתוח.
"""
import io, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "admin-calls.json")

CSS = """<style>
#cl .co-item+.co-item{margin-top:clamp(34px,4vw,72px);padding-top:clamp(30px,3.6vw,64px);border-top:1px solid rgba(183,155,103,.5)}
#cl .co-item .co-name{font-size:clamp(38px,5.8vw,112px);line-height:1.08;color:var(--ivory);text-wrap:balance}
#cl .co-desc{font-family:var(--sans);font-size:clamp(17px,1.4vw,24px);line-height:1.6;max-width:44em;margin-top:clamp(14px,1.5vw,26px);white-space:pre-line}
#cl .co-desc:empty{display:none}
#cl .co-row{display:flex;align-items:center;gap:clamp(18px,2.4vw,44px);flex-wrap:wrap;margin-top:clamp(22px,2.4vw,42px)}
#cl .co-btn{display:inline-flex;align-items:center;gap:14px;font-family:var(--sans);font-size:clamp(17px,1.25vw,21px);font-weight:600;background:var(--ivory);color:var(--purple);border-radius:999px;padding:18px 36px;text-decoration:none;transition:gap .35s ease}
#cl .co-btn:hover{gap:22px}
#cl .co-btn:focus-visible{outline:3px solid #B79B67;outline-offset:4px}
#cl .co-btn svg{width:18px;height:auto;fill:none;stroke:currentColor;stroke-width:1.8}
body.lang-en #cl .co-btn svg{transform:scaleX(-1)}
#cl .co-item.co-over .co-btn{display:none}
</style>
"""
# אם המועד עבר והעמוד עוד לא נבנה מחדש, הכפתור יורד לבד בדפדפן
JS = """<script>(function(){document.querySelectorAll('.co-item[data-until]').forEach(function(c){
if(Date.now()<=Date.parse(c.dataset.until))return;c.classList.add('co-over');var s=c.querySelector('.cl-note span');
s.dataset.he='ההגשה הסתיימה.';s.dataset.en='Submissions have closed.';s.textContent=document.body.classList.contains('lang-en')?s.dataset.en:s.dataset.he})})();</script>
"""
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M12 5l-7 7 7 7"/></svg>'


def load():
    if not os.path.exists(FILE):
        return []
    return json.load(io.open(FILE, encoding="utf-8"))


def _a(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def _t(tag, he, en, cls=""):
    return '<%s%s data-he="%s" data-en="%s">%s</%s>' % (tag, ' class="%s"' % cls if cls else "", _a(he), _a(en), _a(he), tag)


def _until(c):
    return ("הגשה עד %s." % c["untilHe"], "Submissions until %s." % c["untilEn"]) if c.get("until") else ("ההגשה פתוחה.", "Submissions are open.")


def _item(i, c):
    d = _t("p", c["desc"][0], c["desc"][1], "co-desc") if c.get("desc") else ""
    return ('<div class="co-item"%s>%s%s<div class="co-row"><a class="co-btn" href="%s" target="_blank" rel="noopener">%s%s</a>'
            '<p class="cl-note"><i aria-hidden="true"></i>%s</p></div></div>'
            % (' data-until="%s"' % _a(c["until"]) if c.get("until") else "", _t("h2" if i else "h1", c["name"][0], c["name"][1], "co-name"), d,
               _a(c["url"]), _t("span", "להגשת בקשה", "Submit a request"), ARROW, _t("span", *_until(c))))


def apply(name, html, calls):
    if not calls:
        return html
    if name == "call-v3.html":
        many = len(calls) > 1
        hero = (CSS + '<section class="cl-hero" id="top">\n  <p class="cl-kicker">'
                + (_t("span", "קולות קוראים פתוחים", "Open calls for proposals") if many else _t("span", "קול קורא פתוח", "Open call for proposals"))
                + "</p>\n  " + "\n  ".join(_item(i, c) for i, c in enumerate(calls)) + "\n</section>\n" + JS)
        html, n = re.subn(r'<section class="cl-hero" id="top">.*?</section>', lambda m: hero, html, count=1, flags=re.S)
    elif name == "contact-v3.html":
        note = _t("span", "בקשות לתמיכה ניתן להגיש רק באמצעות הקול הקורא.", "Requests for support can be submitted only through the call for proposals.")
        html, n = re.subn(r'(<p class="c[tx]-note">)<span data-he=.*?</span>', lambda m: m.group(1) + note, html, count=1, flags=re.S)
    else:
        return html
    if not n:   # העיצוב השתנה: לא עוצרים את פרסום האתר, אבל משאירים סימן ברור ביומן הבנייה
        print("::warning::open call could not be placed on", name)
    return html


def meta_desc(name, calls):
    if name != "call-v3.html" or not calls:
        return None
    c = calls[0]
    return tuple("%s. %s" % (n.rstrip("."), u) for n, u in zip(c["name"], _until(c)))
