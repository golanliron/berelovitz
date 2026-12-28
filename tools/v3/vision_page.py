# -*- coding: utf-8 -*-
"""
עמוד "החזון והערכים" (vision-v3.html), 28.12.2026, לפי ההנחיה של לירון.

שלושה מקטעים:
  פתיחה (סגול, החזון הקיים, רק "ולדורות הבאים" בזהב) ·
  ארבעה עקרונות כמניפסט טיפוגרפי (שמנת, בלי קוביות, בלי מספור) ·
  מורשת ברי כמקטע מסכם עם קישור לסיפור המשפחתי.

מקורות התוכן (לא ממציאים דבר):
  - החזון ומשפט המשנה: הנוסח שכבר בעמוד (page_vision_mag ב-site_content.py).
  - ארבעת העקרונות: הנוסח של לירון מ-28.12, מילה במילה (בלי המקף, לפי הכלל שלה).
  - מורשת ברי: המשפט שכבר היה בעמוד ("שומרים על המורשת של ברי ברלוביץ׳").
אין כאן חזון 2036 ואין יעדים מספריים.
"""

CSS = """<style>
#vv{direction:rtl;color:var(--purple);background:var(--ivory);overflow:hidden}
body.lang-en #vv{direction:ltr}
#vv h1,#vv h2,#vv h3,#vv p,#vv ol{margin:0;padding:0}
#vv ol{list-style:none}
#vv h1,#vv h2,#vv h3,.vv-serif{font-family:var(--serif);font-weight:300;letter-spacing:-.035em}
body.lang-en #vv h1,body.lang-en #vv h2,body.lang-en #vv h3,body.lang-en .vv-serif{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
.vv-label{font-family:var(--sans);font-size:clamp(14px,1vw,17px);font-weight:600;letter-spacing:.06em;display:flex;align-items:center;gap:14px}
.vv-label::before{content:"";width:44px;height:1px;background:currentColor}

/* ---- פתיחה: סגול. הזהב רק על "ולדורות הבאים" ---- */
.vv-hero{background:var(--purple);color:var(--ivory);margin:0;padding:clamp(48px,5.4vw,104px) var(--gutter) clamp(44px,4.8vw,92px)!important}
.vv-hero .vv-label{margin-bottom:clamp(30px,3.6vw,66px)!important}
#vv .vv-hero h1{font-size:clamp(30px,5vw,96px);line-height:1.3;color:var(--ivory)}
.vv-hero h1>span{display:block}
#vv .vv-hero h1 .vv-gold{color:#B79B67;font-weight:400}
.vv-sub{font-family:var(--sans);font-size:clamp(17px,1.6vw,28px);line-height:1.55;max-width:32em;margin-top:clamp(28px,3vw,56px)!important}

/* ---- העקרונות: מניפסט טיפוגרפי על שמנת ---- */
.vv-man{margin:0;padding:clamp(60px,7vw,132px) var(--gutter) clamp(56px,6.4vw,120px)!important;scroll-margin-top:70px}
.vv-man .vv-label{margin-bottom:clamp(40px,5vw,96px)!important}
.vv-man .vv-label::before{background:#B79B67;height:2px}
.vv-list{display:grid;row-gap:clamp(40px,4.6vw,88px)}
.vv-list li{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:clamp(16px,2vw,32px);align-items:end}
#vv .vv-list h2{grid-column:1 / span 8;padding-inline-start:calc(var(--i) * 3.2vw);font-size:clamp(40px,6vw,108px);line-height:1.02;color:var(--purple)}
.vv-list p{grid-column:9 / span 4;font-family:var(--sans);font-size:clamp(16px,1.25vw,20px);line-height:1.6;padding-bottom:.5em;max-width:22em}
.vv-list p::before{content:"";display:block;width:36px;height:2px;background:#B79B67;margin-bottom:clamp(10px,1vw,16px)}

/* ---- מורשת ברי: מקטע מסכם ---- */
.vv-legacy{position:relative;margin:0;padding:clamp(48px,5.4vw,100px) var(--gutter) clamp(56px,6.4vw,120px)!important;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:clamp(16px,2vw,32px);align-items:start}
.vv-legacy::before{content:"";position:absolute;top:0;inset-inline:var(--gutter);height:1px;background:#B79B67}
.vv-legacy .vv-label{grid-column:1 / span 4;padding-top:.9em}
.vv-legacy .vv-label::before{background:#B79B67;height:2px}
.vv-legacy>div{grid-column:5 / span 8}
.vv-say{font-size:clamp(28px,3.6vw,64px);line-height:1.15;max-width:16em}
.vv-go{display:inline-flex;align-items:center;gap:14px;margin-top:clamp(22px,2.4vw,40px);padding-bottom:8px;border-bottom:2px solid #B79B67;font-family:var(--sans);font-weight:600;font-size:clamp(17px,1.25vw,21px);color:var(--purple);text-decoration:none;transition:gap .25s ease}
.vv-go:hover{gap:22px}
.vv-go:focus-visible{outline:3px solid #C68E74;outline-offset:6px}
.vv-go svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.6}
body.lang-en .vv-go svg{transform:scaleX(-1)}

@media(max-width:860px){
.vv-list li{display:block}
#vv .vv-list h2{padding-inline-start:0;font-size:clamp(36px,10.5vw,60px);margin-bottom:14px!important}
.vv-list p{padding-bottom:0;max-width:none}
.vv-legacy{display:block}
.vv-legacy .vv-label{padding-top:0;margin-bottom:22px!important}
}
@media(prefers-reduced-motion:reduce){#vv *{animation:none!important;transition:none!important}}
</style>
"""

PRINCIPLES = [
    ("חשיבה לטווח ארוך", "Long-term thinking",
     "קידום פתרונות מתמשכים לאתגרים חברתיים עמוקים.", "Advancing lasting solutions to deep social challenges."),
    ("אמונה באנשים", "Belief in people",
     "השקעה באנשים ובארגונים שמובילים שינוי.", "Investing in the people and organizations that lead change."),
    ("הרחבת הזדמנויות", "Expanding opportunity",
     "הגעה לאוכלוסיות ולקהילות בפריפריה החברתית והגיאוגרפית.", "Reaching populations and communities on the social and geographic periphery."),
    ("בניית תשתיות", "Building infrastructure",
     "יצירת יכולות שממשיכות להשפיע גם לאחר סיום התמיכה.", "Creating capabilities that keep making an impact after the support ends."),
]


def install(g):
    T, ARROW = g["T"], g["ARROW"]

    def page_vision_manifest(name="vision-v3.html"):
        hero = ("""<section class="vv-hero" id="top">
  """ + T("p", "החזון והערכים", "Vision and values", "vv-label") + """
  <h1 id="statement">""" + T("span", "אנו משקיעים באנשים וברעיונות היום,", "We invest in people and ideas today,")
                + T("span", "כדי שקהילות יוכלו לפרוח מחר,", "so that communities can thrive tomorrow,")
                + T("span", "ולדורות הבאים.", "and for generations to come.", "vv-gold") + """</h1>
  """ + T("p", "יחד עם שותפים, אנו מחזקים אנשים וארגונים כדי ליצור שינוי חברתי שנשאר לאורך זמן.",
          "Together with partners, we strengthen people and organizations to create social change that lasts.", "vv-sub") + """
</section>
""")

        rows = "".join('<li class="fu" style="--i:%d">%s%s</li>' % (i, T("h2", a, b), T("p", c, d))
                       for i, (a, b, c, d) in enumerate(PRINCIPLES))
        man = ("""<section class="vv-man" id="unique">
  """ + T("p", "מה מנחה אותנו בדרך", "What guides us along the way", "vv-label") + """
  <ol class="vv-list">""" + rows + """</ol>
</section>
""")

        legacy = ("""<section class="vv-legacy" id="legacy">
  """ + T("p", "מורשת ברי", "Barry's legacy", "vv-label") + """
  <div class="fu">
    """ + T("p", "שומרים על המורשת של ברי ברלוביץ׳.", "We preserve the legacy of Barry Berelowitz.", "vv-say vv-serif") + """
    <a class="vv-go" href="story-v3.html">""" + T("span", "לסיפור המשפחתי", "The family story") + ARROW + """</a>
  </div>
</section>
""")
        return (CSS + '<div id="vv">\n' + hero + man + legacy + "</div>\n", "החזון והערכים", "Vision and values", "story-v3.html")

    g["page_vision_manifest"] = page_vision_manifest
    g["PAGES"]["vision-v3.html"] = page_vision_manifest
    g["PAGES"]["vision-preview.html"] = lambda: page_vision_manifest("vision-preview.html")
