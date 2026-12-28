# -*- coding: utf-8 -*-
"""
עמוד "החזון והערכים" (vision-v3.html), 28.12.2026, לפי ההנחיה של לירון.

שלושה מקטעים:
  פתיחה (סגול, החזון הקיים, רק "ולדורות הבאים" בזהב) ·
  מורשת משפחתית (שמנת, א־סימטרי, קישור לסיפורו של ברי; מחליף את "מורשת ברי" שהיה בסוף) ·
  ארבעה עקרונות כמניפסט טיפוגרפי (שמנת, בלי קוביות, בלי מספור).

מקורות התוכן (לא ממציאים דבר):
  - החזון ומשפט המשנה: הנוסח שכבר בעמוד (page_vision_mag ב-site_content.py).
  - ארבעת העקרונות: הנוסח של לירון מ-28.12, מילה במילה (בלי המקף, לפי הכלל שלה).
  - מורשת משפחתית: הנוסח של לירון מ-28.12, מילה במילה.
    התמונה: ברי עם העניבה (בקשת לירון, 28.12). תמונה משותפת של ברי ומרלין אין במאגר.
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

/* ---- מורשת משפחתית: כותרת גדולה בצד אחד, הטקסט מוסט לצד השני ---- */
.vv-fam{margin:0;padding:clamp(60px,7vw,132px) var(--gutter) clamp(56px,6.4vw,120px)!important;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:clamp(16px,2vw,32px);row-gap:clamp(36px,4.4vw,84px);align-items:start;scroll-margin-top:70px}
#vv .vv-fam h2{grid-column:1 / -1;font-size:clamp(38px,6vw,108px);line-height:1.12;color:var(--purple)}
.vv-fam h2>span{display:block}
.vv-fam h2>span+span{padding-inline-start:12.8vw}
.vv-fam-text{grid-column:7 / span 6;font-family:var(--sans)}
.vv-fam-text p{font-size:clamp(17px,1.3vw,21px);line-height:1.7;max-width:34em}
#vv .vv-fam-text p+p{margin-top:1.1em}
#vv .vv-fam-text .vv-lead{font-size:clamp(20px,1.85vw,32px);line-height:1.5;max-width:26em}
.vv-fam-photo{grid-column:1 / span 5;margin:0}
.vv-fam-photo img{display:block;width:100%;aspect-ratio:1/1;object-fit:cover;object-position:50% 12%;filter:grayscale(1)}
.vv-man{position:relative}
.vv-man::before{content:"";position:absolute;top:0;inset-inline:var(--gutter);height:1px;background:#B79B67}
.vv-go{display:inline-flex;align-items:center;gap:14px;margin-top:clamp(22px,2.4vw,40px);padding-bottom:8px;border-bottom:2px solid #B79B67;font-family:var(--sans);font-weight:600;font-size:clamp(17px,1.25vw,21px);color:var(--purple);text-decoration:none;transition:gap .25s ease}
.vv-go:hover{gap:22px}
.vv-go:focus-visible{outline:3px solid #C68E74;outline-offset:6px}
.vv-go svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.6}
body.lang-en .vv-go svg{transform:scaleX(-1)}

@media(max-width:860px){
.vv-list li{display:block}
#vv .vv-list h2{padding-inline-start:0;font-size:clamp(36px,10.5vw,60px);margin-bottom:14px!important}
.vv-list p{padding-bottom:0;max-width:none}
.vv-fam{display:block}
.vv-fam h2>span+span{padding-inline-start:0}
.vv-fam-text{margin-top:30px}
.vv-fam-photo{margin:30px 0 0}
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

        photo = '<figure class="vv-fam-photo fu"><img src="beri-hero-wide-2026.jpg" alt="ברי ברלוביץ׳ ז״ל" loading="lazy" decoding="async"></figure>'
        legacy = ("""<section class="vv-fam" id="legacy">
  <h2 class="fu">""" + T("span", "מורשת משפחתית.", "A family legacy.")
                  + T("span", "מחויבות לדורות.", "A commitment for generations.") + """</h2>
  """ + photo + """
  <div class="vv-fam-text fu">
    """ + T("p", "שורשיה של קרן משפחת ברלוביץ׳ נטועים בשנים רבות של עשייה פילנתרופית של ברי ומרלין ברלוביץ׳, מתוך מחויבות לחינוך, לחברה הישראלית ולהרחבת הזדמנויות.",
            "The Berelowitz Family Foundation is rooted in many years of philanthropy by Barry and Marlene Berelowitz, grounded in a commitment to education, to Israeli society and to expanding opportunity.", "vv-lead") + """
    """ + T("p", "לאורך השנים תמכו בני הזוג ביוזמות חינוכיות וביצירת הזדמנויות לילדים ולבני נוער, מתוך אמונה בכוחו של החינוך לשנות מסלולי חיים.",
            "Over the years, the couple supported educational initiatives and the creation of opportunities for children and teenagers, believing in the power of education to change the course of a life.") + """
    """ + T("p", "כיום ממשיכה הקרן את מורשת הנתינה הזו באמצעות השקעה באנשים, בארגונים וביוזמות המבקשים ליצור שינוי חברתי לאורך זמן.",
            "Today, the foundation carries this legacy of giving forward by investing in people, organizations and initiatives that seek to create lasting social change.") + """
    <a class="vv-go" href="story-v3.html">""" + T("span", "לסיפורו של ברי", "Barry's story") + ARROW + """</a>
  </div>
</section>
""")
        return (CSS + '<div id="vv">\n' + hero + legacy + man + "</div>\n", "החזון והערכים", "Vision and values", "story-v3.html")

    g["page_vision_manifest"] = page_vision_manifest
    g["PAGES"]["vision-v3.html"] = page_vision_manifest
    g["PAGES"]["vision-preview.html"] = lambda: page_vision_manifest("vision-preview.html")
