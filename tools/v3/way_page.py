# -*- coding: utf-8 -*-
"""
עמוד "דרכי הפעולה" (way-v3.html) כעמוד תוכן עצמאי בסגנון מגזין (28.12.2026, לפי ההנחיה של לירון).

28.12 (ערב): דיוק עיצובי לפי ההנחיה של לירון. גריד אחד, שמנת כרקע, מקטעים קצרים, תרשימים קומפקטיים.
בלי גושי צבע, בלי ריבועים דקורטיביים, בלי באנר סיום. התוכן לא השתנה.

שישה מקטעים, לכל אחד קומפוזיציה משלו:
  פתיחה · טיפוח יזמות חברתית · חיזוק וצמיחת ארגונים · קידום מהלכים אסטרטגיים · כשהמציאות משתנה · סיום.

מקורות התוכן (לא ממציאים דבר):
  - כותרת הפתיחה ושמות המקטעים: הנוסח של לירון.
  - מצגת החזון 2036 (vision-2036.html): "מה מנחה אותנו", "מה אנחנו עושים", "מה יש לנו",
    "השלד לחשיבה: מה נבנה" ו"איך נפעל" (מענים מהירים לחירום), "שני המעגלים" (מודל גמיש של מענקים).
  - הנוסחים הקצרים שכבר באתר (WAY_SIMPLE, WAY3_PATHS ב-site_content.py).
  - "חונכות" במקטע הצמיחה: מתוך ההנחיה של לירון למקטע.

צילומים: רק מתמונות השאלון 2026 שיש להן אישור שימוש (photos/), ורק כאלה שלא מופיעות בשום עמוד אחר באתר
(לירון 28.12: בלי חזרה על אותן תמונות). way-ideas = ניצן, way-grow = הדסה נעורים. במקטע החירום: way-change, צילום אמיתי של שינוע חברתי (פריקת ציוד, חיתוך לאורך מתוך shinua-1), במקום תמונת ה-AI של הכביש (לירון, 28.12, ליטוש סופי).
בלי מספור, בלי כרטיסים, בלי אייקונים.

28.12 (לילה), לפי ההנחיה של לירון: העמקת התוכן בשלושת האפיקים (רק מחומרי הקרן: מצגת החזון 2036, סיכום שנת 2026, עמוד הפרס),
צילומים בצבע טבעי, כותרות מקטעים מעט גדולות יותר, אלמנט גרפי משלו לכל אפיק (נבטים · ציר "מדידה לאורך זמן" · שלושה מסלולים שמתכנסים לקו אחד),
ושני קישורים בסיום. הפניה לסיפור עשייה רק כשהקשר לאפיק מאומת: נבט במהלכים האסטרטגיים ("הזנה" מופיעה במצגת החזון כפרויקט אסטרטגי).
לשני האפיקים האחרים אין כרגע סיפור מאומת, ולכן אין הפניה.
"""

CSS = """<style>
/* 28.12 (דיוק עיצובי, לפי ההנחיה של לירון): גריד אחד של 12 עמודות, סולם טיפוגרפי אחד,
   שמנת כרקע לכל העמוד (רק הפתיחה בסגול), זהב וטרקוטה כהדגשות דקות, מקטעים קצרים. */
#wx{direction:rtl;color:var(--purple);background:var(--ivory);overflow:hidden;
--wx-gap:clamp(16px,2vw,32px);--wx-pad:clamp(44px,4.8vw,80px);
--wx-h2:clamp(34px,3.8vw,64px);--wx-lead:clamp(20px,1.6vw,27px);--wx-body:clamp(16px,1.2vw,19px);--wx-small:clamp(14px,.95vw,15.5px)}
body.lang-en #wx{direction:ltr}
#wx h1,#wx h2,#wx h3,#wx p,#wx ul,#wx ol,#wx figure{margin:0;padding:0}
#wx ul,#wx ol{list-style:none}
#wx h1,#wx h2,.wx-serif{font-family:var(--serif);font-weight:300;letter-spacing:-.035em}
body.lang-en #wx h1,body.lang-en #wx h2,body.lang-en .wx-serif{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
#wx>section{position:relative;margin:0;padding:var(--wx-pad) var(--gutter)!important;scroll-margin-top:70px;
display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--wx-gap);align-items:center;background:var(--ivory)}
#wx>section+section:not(.wx-a)::before{content:"";position:absolute;top:0;inset-inline:var(--gutter);height:1px;background:#B79B67}
#wx h2{font-size:var(--wx-h2);line-height:1.08}
.wx-lead{font-size:var(--wx-lead);line-height:1.3;letter-spacing:-.02em!important;margin-top:clamp(14px,1.4vw,22px)!important;max-width:24em}
.wx-text{font-family:var(--sans);font-size:var(--wx-body);line-height:1.7;margin-top:clamp(12px,1.2vw,18px)!important;max-width:34em}
.wx-fig img{display:block;width:100%;height:auto}
.wx-more{display:inline-flex;align-items:center;gap:10px;margin-top:clamp(16px,1.5vw,24px);font-family:var(--sans);font-weight:600;font-size:var(--wx-body);line-height:1.4;color:var(--purple);text-decoration:none;padding-bottom:3px;border-bottom:1px solid #B79B67;transition:gap .2s ease,border-color .2s ease}
.wx-more:hover{gap:16px;border-color:#C68E74}
.wx-more svg{flex:none;width:17px;height:auto;fill:none;stroke:#C68E74;stroke-width:1.8}
body.lang-en .wx-more svg{transform:scaleX(-1)}
.wx-more:focus-visible{outline:3px solid #C68E74;outline-offset:5px}
.wx-gt{font-family:var(--serif);font-weight:300;font-size:var(--wx-lead);line-height:1.25;letter-spacing:-.02em}
body.lang-en .wx-gt{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:0}

/* ---- פתיחה: סגול, נמוכה ---- */
#wx>.wx-hero{display:block;background:var(--purple);color:var(--ivory);padding-top:clamp(40px,4.2vw,72px)!important;padding-bottom:clamp(22px,2.2vw,36px)!important}
.wx-label{font-family:var(--sans);font-size:var(--wx-small);font-weight:600;letter-spacing:.06em;display:flex;align-items:center;gap:12px;margin-bottom:clamp(14px,1.4vw,22px)!important}
.wx-label::before{content:"";width:36px;height:2px;background:#C68E74}
#wx .wx-hero h1{font-size:clamp(31px,4.3vw,76px);line-height:1.1;color:var(--ivory)}
#wx .wx-hero h1>span{display:block}
#wx .wx-hero h1>span+span{color:#C68E74}
.wx-pen{display:block;width:min(62%,560px);height:clamp(22px,2.4vw,40px);margin:clamp(8px,.9vw,14px) 0 clamp(10px,1.1vw,18px);overflow:visible;transform:scaleX(-1)}
body.lang-en .wx-pen{transform:none}
.wx-pen path{fill:none;stroke:#B79B67;stroke-width:1.5;stroke-linecap:round;vector-effect:non-scaling-stroke}
.wx-hero .wx-sub{font-family:var(--sans);font-size:clamp(17px,1.3vw,21px);line-height:1.6;max-width:38em}
.wx-idx{display:flex;flex-wrap:wrap;gap:6px clamp(22px,3vw,52px);margin-top:clamp(22px,2.4vw,40px);padding-top:clamp(12px,1.1vw,18px);border-top:1px solid #B79B67}
.wx-idx a{color:var(--ivory);text-decoration:none;font-family:var(--sans);font-weight:600;font-size:var(--wx-small);display:inline-flex;gap:8px;align-items:center;padding:6px 0}
.wx-idx a i{font-style:normal;color:#C68E74;transition:transform .2s ease}
.wx-idx a:hover i{transform:translateY(3px)}
.wx-idx a:focus-visible,.wx-end a:focus-visible{outline:3px solid #C68E74;outline-offset:5px}

/* ---- טיפוח יזמות חברתית: התוכן וצילום לצידו ---- */
.wx-a .wx-copy{grid-column:1 / span 6}
.wx-a .wx-fig{grid-column:9 / span 4}
/* האלמנט של האפיק: נבטים. מנקודת ההתחלה על הקו ועד צמיחה */
.wx-sprout{margin-top:clamp(24px,2.4vw,38px);max-width:560px}
.wx-sp-row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));align-items:end;height:clamp(78px,6.6vw,108px);border-bottom:1px solid var(--purple)}
.wx-sp-row i{position:relative;justify-self:start;margin-inline-start:12px;width:1px;height:calc(var(--h) * 1%);background:#B79B67;transform-origin:bottom}
.wx-sp-row i::after{content:"";position:absolute;top:0;left:50%;width:var(--d);height:var(--d);border-radius:50%;background:#AAB19A;transform:translate(-50%,-50%)}
.wx-sp-row i:first-child::after{background:var(--purple)}
.wx-sp-row i:last-child::after{box-shadow:0 0 0 3px var(--ivory),0 0 0 4px #AAB19A}
.wx-sp-cap{display:flex;justify-content:space-between;gap:16px;margin-top:10px!important;font-family:var(--sans);font-weight:600;font-size:var(--wx-small);line-height:1.35}
.wx-sp-cap span:last-child{flex:0 0 25%}
#wx.wx-anim .wx-sprout .wx-sp-row i{transform:scaleY(0);transition:transform .5s ease-out}
#wx.wx-anim .wx-sprout.on .wx-sp-row i{transform:none}

/* ---- חיזוק וצמיחת ארגונים: צילום, תוכן ותרשים מדידה קומפקטי ---- */
.wx-b .wx-fig{grid-column:1 / span 4}
.wx-b .wx-copy{grid-column:6 / span 7}
.wx-meas{margin-top:clamp(24px,2.4vw,38px);padding-top:clamp(16px,1.5vw,24px);border-top:1px solid #B79B67;max-width:560px}
.wx-time-cap{font-family:var(--sans);font-size:var(--wx-small);line-height:1.6;margin-top:6px!important}
.wx-stops{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));position:relative;margin-top:clamp(18px,1.7vw,26px)!important}
.wx-stops::before{content:"";position:absolute;top:6px;inset-inline:0 33.333%;height:1px;background:var(--purple)}
.wx-stops li{position:relative;padding-top:24px!important;padding-inline-end:10px!important;font-family:var(--sans);font-weight:600;font-size:var(--wx-small);line-height:1.35}
.wx-stops li::before{content:"";position:absolute;top:2px;inset-inline-start:0;width:9px;height:9px;border-radius:50%;background:var(--purple)}
.wx-stops li:nth-child(n+2)::before{top:0;width:13px;height:13px;background:#C68E74;box-shadow:0 0 0 3px var(--ivory),0 0 0 4px #C68E74}

/* ---- קידום מהלכים אסטרטגיים: התוכן ולצידו תרשים אחד של מרכיבי השינוי המערכתי ---- */
.wx-c .wx-copy{grid-column:1 / span 5}
.wx-flow{grid-column:7 / span 6;display:grid;grid-template-columns:minmax(0,1.25fr) clamp(52px,7vw,120px) minmax(0,1fr);align-items:stretch}
.wx-flow ul{display:grid;grid-auto-rows:1fr}
.wx-flow li{display:flex;align-items:center;font-size:clamp(19px,1.75vw,30px);line-height:1.2;padding-block:clamp(13px,1.4vw,22px)!important;padding-inline-end:14px!important}
.wx-flow svg{display:block;width:100%;height:0;min-height:100%;overflow:visible;transform:scaleX(-1)}
body.lang-en .wx-flow svg{transform:none}
.wx-flow path{fill:none;stroke:#B79B67;stroke-width:1.25;vector-effect:non-scaling-stroke}
.wx-out{position:relative;align-self:center;height:0}
.wx-out::after{content:"";position:absolute;top:-1px;inset-inline:0;height:2px;background:var(--purple)}
.wx-out::before{content:"";position:absolute;z-index:1;top:-6px;inset-inline-start:-6px;width:12px;height:12px;border-radius:50%;background:#C68E74}
.wx-out b{position:absolute;bottom:12px;inset-inline:16px 0;font-weight:inherit;font-size:clamp(23px,2.5vw,42px);line-height:1.08}
.wx-out em{position:absolute;top:12px;inset-inline:16px 0;font-style:normal;font-family:var(--sans);font-weight:600;font-size:var(--wx-small);line-height:1.4;letter-spacing:0}

/* ---- כשהמציאות משתנה: מקטע משני, קצר ---- */
#wx>.wx-d{padding-block:clamp(32px,3.4vw,54px)!important}
.wx-d .wx-copy{grid-column:1 / span 6}
#wx .wx-d h2{font-size:clamp(27px,2.6vw,43px)}
.wx-d .wx-fig{grid-column:10 / span 3}

/* ---- סיום: שורה אחת וקישור לעמוד ההשפעה ---- */
#wx>.wx-end{display:flex;align-items:baseline;justify-content:space-between;gap:12px clamp(24px,4vw,64px);flex-wrap:wrap;padding-block:clamp(24px,2.4vw,38px)!important}
.wx-end .wx-serif{font-size:var(--wx-lead);line-height:1.2}
.wx-end nav{display:flex;flex-wrap:wrap;gap:12px clamp(26px,3.4vw,56px)}
.wx-end a{display:inline-flex;align-items:center;gap:12px;font-family:var(--serif);font-weight:400;font-size:var(--wx-lead);letter-spacing:-.02em;color:var(--purple);text-decoration:none;padding-bottom:4px;border-bottom:1px solid var(--purple);transition:gap .2s ease,border-color .2s ease}
body.lang-en .wx-end a{font-family:'Cormorant Garamond',Georgia,serif;letter-spacing:0}
.wx-end a:hover{gap:18px;border-color:#C68E74}
.wx-end svg{width:clamp(18px,1.4vw,24px);height:auto;fill:none;stroke:#C68E74;stroke-width:1.8}
body.lang-en .wx-end svg{transform:scaleX(-1)}

/* ---- אנימציות: עדינות ומהירות, בלי השהיות. התוכן שבראש העמוד מוצג מיד ---- */
#wx.wx-anim [data-rv]{opacity:0;transform:translateY(10px);transition:opacity .4s ease-out,transform .4s ease-out}
#wx.wx-anim [data-rv].on{opacity:1;transform:none}

@media(max-width:900px){
#wx{--wx-pad:44px}
#wx>section{display:block}
.wx-fig{margin-top:28px!important}
.wx-a .wx-fig,.wx-b .wx-fig{width:72%;max-width:340px}
.wx-d .wx-fig{width:56%;max-width:260px}
#wx>.wx-b{display:flex;flex-direction:column;align-items:stretch}
.wx-b .wx-fig{order:2}
.wx-flow{margin-top:34px;grid-template-columns:minmax(0,1.2fr) 44px minmax(0,1fr)}
.wx-flow li{font-size:18px}
.wx-out b{font-size:21px;inset-inline-start:12px}
.wx-out em{inset-inline-start:12px}
.wx-pen{width:78%}
#wx>.wx-end{display:flex}
}
@media(prefers-reduced-motion:reduce){.wx-idx a i,.wx-end a,.wx-more{transition:none}}
</style>
"""

JS = """<script>(function(){var r=document.getElementById('wx');if(!r)return;
if(matchMedia('(prefers-reduced-motion: reduce)').matches||!('IntersectionObserver' in window))return;
var els=[].slice.call(r.querySelectorAll('[data-rv]')),h=innerHeight;
els.forEach(function(el){if(el.getBoundingClientRect().top<h)el.classList.add('on')});
r.classList.add('wx-anim');
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:0,rootMargin:'0px 0px 12% 0px'});
els.forEach(function(el){if(!el.classList.contains('on'))io.observe(el)});})();</script>
"""


def install(g):
    T, ARROW, PEN = g["T"], g["ARROW"], g["_PEN_SVG"]

    def fig(src, w, h):
        return ('<figure class="wx-fig" data-rv><img src="%s" alt="" width="%d" height="%d" loading="lazy" decoding="async"></figure>' % (src, w, h))

    def page_way_mag(name="way-v3.html"):
        idx = "".join('<a href="#%s">%s<i aria-hidden="true">↓</i></a>' % (a, T("span", he, en)) for a, he, en in [
            ("channels", "טיפוח יזמות חברתית", "Nurturing social entrepreneurship"),
            ("grow", "חיזוק וצמיחת ארגונים", "Strengthening and growing organizations"),
            ("strategic", "קידום מהלכים אסטרטגיים", "Advancing strategic initiatives")])

        hero = ("""<section class="wx-hero" id="top">
  """ + T("p", "דרכי הפעולה", "How we work", "wx-label") + """
  <h1>""" + T("span", "לא רק לתמוך בעשייה.", "Not only supporting the work.") + T("span", "לחזק את מי שמוביל אותה.", "Strengthening those who lead it.") + """</h1>
  """ + PEN % "wx-pen" + """
  """ + T("p", "ביחד עם שותפים, אנחנו מחזקים אנשים וארגונים כדי ליצור שינוי חברתי שנשאר לאורך זמן, באמצעות מענקים אסטרטגיים, שותפויות, למידה ומדידה.",
          "Together with partners, we strengthen people and organizations to create social change that lasts, through strategic grants, partnerships, learning and measurement.", "wx-sub") + """
  <nav class="wx-idx" aria-label="דרכי הפעולה">""" + idx + """</nav>
</section>
""")

        a = ("""<section class="wx-a" id="channels">
  <div class="wx-copy" data-rv>
    """ + T("h2", "טיפוח יזמות חברתית", "Nurturing social entrepreneurship") + """
    """ + T("p", "טיפוח יוזמות חדשות, רעיונות ואנשים בתחילת דרכם, והנחת תשתית לצמיחתם.",
            "Nurturing new initiatives, ideas and people at the start of their journey, and laying the groundwork for their growth.", "wx-lead wx-serif") + """
    """ + T("p", "הקרן תומכת ביוזמות כבר בתחילת דרכן ומאפשרת חדשנות וניסיונות. היא בונה תשתית לעשייה יזמית ולרעיונות שהיא מבקשת לקדם, לצד מענקי ליווי שתפקידם להצמיח ארגונים קטנים, יוזמות, רעיונות ואנשים. אנחנו משקיעים במי שמוביל שינוי.",
            "The foundation supports initiatives from their very first steps and makes room for innovation and experimentation. It builds infrastructure for entrepreneurial work and for ideas it wants to advance, alongside mentoring grants meant to grow small organizations, initiatives, ideas and people. We invest in those who lead change.", "wx-text") + """
    """ + T("p", "פרס ברי ברלוביץ׳ ז״ל לחיזוק אימפקט בעולם החברתי הוא חלק מהאפיק הזה. הפרס מוענק לעמותות וליזמים חברתיים.",
            "The Prize in memory of Barry Berelowitz, for strengthening impact in the social sector, is part of this channel. It is awarded to nonprofits and social entrepreneurs.", "wx-text") + """
    <div class="wx-sprout" data-rv aria-hidden="true">
      <div class="wx-sp-row"><i style="--h:0;--d:9px"></i><i style="--h:30;--d:11px"></i><i style="--h:58;--d:15px"></i><i style="--h:88;--d:21px"></i></div>
      <p class="wx-sp-cap">""" + T("span", "תחילת הדרך", "The start of the journey") + T("span", "צמיחה", "Growth") + """</p>
    </div>
  </div>
  """ + fig("photos/way-ideas.jpg", 1000, 1250) + """
</section>
""")

        b = ("""<section class="wx-b" id="grow">
  """ + fig("photos/way-grow.jpg", 1000, 1250) + """
  <div class="wx-copy" data-rv>
    """ + T("h2", "חיזוק וצמיחת ארגונים", "Strengthening and growing organizations") + """
    """ + T("p", "תמיכה בעמותות בעלות פוטנציאל לצמיחה.", "Support for nonprofits with potential for growth.", "wx-lead wx-serif") + """
    """ + T("p", "הקרן מזהה עמותות שהיא רוצה לראות צומחות, ומחזקת אותן בכמה דרכים: מענקי צמיחה, מענקי ייעוץ לבניית היכולות של הארגון, ליווי וחונכות. לצד המענקים, הקרן מייצרת ידע וכלים לצמיחה. כך נבנות תשתיות שממשיכות להשפיע גם אחרי שהתמיכה מסתיימת.",
            "The foundation identifies nonprofits it wants to see grow and strengthens them in several ways: growth grants, consulting grants that build the organization's capacity, guidance and mentoring. Alongside the grants, the foundation creates knowledge and tools for growth. This is how infrastructure is built that keeps having impact after the support ends.", "wx-text") + """
    <div class="wx-meas">
      """ + T("h3", "מדידה לאורך זמן", "Measurement over time", "wx-gt") + """
      """ + T("p", "תוכנית לעתיד: הקרן מתכננת לבחון שנה ושלוש שנים מתום המענק, האם הייתה הצלחה למהלכים שביצענו.",
              "A plan for the future: the foundation plans to review, one year and three years after a grant ends, whether the moves we made were successful.", "wx-time-cap") + """
      <ol class="wx-stops">""" + T("li", "תום המענק", "Grant ends") + T("li", "שנה אחרי", "One year on") + T("li", "שלוש שנים אחרי", "Three years on") + """</ol>
    </div>
  </div>
</section>
""")

        c = ("""<section class="wx-c" id="strategic">
  <div class="wx-copy" data-rv>
    """ + T("h2", "קידום מהלכים אסטרטגיים", "Advancing strategic initiatives") + """
    """ + T("p", "חתירה לשינוי מערכתי מתמשך, מעבר לתמיכה בפעילות נקודתית.", "Working toward lasting systemic change, beyond support for a single activity.", "wx-lead wx-serif") + """
    """ + T("p", "במהלכים האסטרטגיים הקרן מבקשת פתרונות ברי קיימא וארוכי טווח לאתגרים חברתיים עמוקים. הם נשענים על מענקים מתמשכים ועל תוכנית עבודה בנויה, ומגובים בכנסים ארציים, במידע, במחקרים ובתקשורת.",
            "In its strategic initiatives the foundation seeks sustainable, long-term solutions to deep social challenges. They rest on sustained grants and a structured work plan, and are backed by national conferences, information, research and media.", "wx-text") + """
    <a class="wx-more" href="impact-v3.html#story-nevet">""" + T("span", "סיפור עשייה: נבט, תוכנית הזנה לאומית במערכת החינוך", "A story from the field: Nevet, a national school meals program") + ARROW + """</a>
  </div>
  <div class="wx-flow wx-serif" data-rv>
    <ul>""" + T("li", "חקיקה", "Legislation") + T("li", "תוכנית שהמדינה מאמצת", "A program the state adopts")
             + T("li", "תוכנית שמאמצים בעולם", "A program adopted worldwide") + """</ul>
    <svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="M0 16.67C56 16.67 44 50 100 50"/><path d="M0 50H100"/><path d="M0 83.33C56 83.33 44 50 100 50"/></svg>
    <p class="wx-out">""" + T("b", "שינוי מערכתי", "Systemic change") + T("em", "שינוי שנשאר לאורך זמן", "Change that lasts") + """</p>
  </div>
</section>
""")

        d = ("""<section class="wx-d" id="change">
  <div class="wx-copy" data-rv>
    """ + T("h2", "כשהמציאות משתנה", "When reality changes") + """
    """ + T("p", "לצד העבודה ארוכת הטווח, הקרן נותנת מענים מהירים לחירום: אסונות, מלחמות ומצבים לא צפויים. היכרות עמוקה עם השדה ומודל גמיש של מענקים מאפשרים לה להסתגל במהירות למצבי קיצון.",
            "Alongside its long-term work, the foundation responds quickly to emergencies: disasters, wars and unforeseen situations. Deep knowledge of the field and a flexible grants model allow it to adapt quickly to extreme situations.", "wx-text") + """
  </div>
  """ + fig("photos/way-change.jpg", 577, 721) + """
</section>
""")

        end = ("""<section class="wx-end">
  """ + T("p", "מהדרך אל העשייה.", "From the way to the work.", "wx-serif") + """
  <nav aria-label="להמשך">
    <a href="impact-v3.html">""" + T("span", "ההשפעה שלנו", "Our impact") + ARROW + """</a>
    <a href="call-v3.html">""" + T("span", "מענקים וקולות קוראים", "Grants and calls for proposals") + ARROW + """</a>
  </nav>
</section>
""")
        return (CSS + '<div id="wx">\n' + hero + a + b + c + d + end + "</div>\n" + JS, "דרכי הפעולה", "How we work", name)

    g["PAGES"]["way-v3.html"] = page_way_mag
