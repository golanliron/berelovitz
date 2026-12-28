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
(לירון 28.12: בלי חזרה על אותן תמונות). way-ideas = ניצן, way-grow = הדסה נעורים. במקטע החירום: way-bg-3, תמונת AI (דרך מתפתלת).
בלי מספור, בלי כרטיסים, בלי אייקונים.
"""

CSS = """<style>
/* 28.12 (דיוק עיצובי, לפי ההנחיה של לירון): גריד אחד של 12 עמודות, סולם טיפוגרפי אחד,
   שמנת כרקע לכל העמוד (רק הפתיחה בסגול), זהב וטרקוטה כהדגשות דקות, מקטעים קצרים. */
#wx{direction:rtl;color:var(--purple);background:var(--ivory);overflow:hidden;
--wx-gap:clamp(16px,2vw,32px);--wx-pad:clamp(44px,4.8vw,80px);
--wx-h2:clamp(30px,3.3vw,56px);--wx-lead:clamp(20px,1.6vw,27px);--wx-body:clamp(16px,1.2vw,19px);--wx-small:clamp(14px,.95vw,15.5px)}
body.lang-en #wx{direction:ltr}
#wx h1,#wx h2,#wx p,#wx ul,#wx ol,#wx figure{margin:0;padding:0}
#wx ul,#wx ol{list-style:none}
#wx h1,#wx h2,.wx-serif{font-family:var(--serif);font-weight:300;letter-spacing:-.035em}
body.lang-en #wx h1,body.lang-en #wx h2,body.lang-en .wx-serif{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
#wx>section{position:relative;margin:0;padding:var(--wx-pad) var(--gutter)!important;scroll-margin-top:70px;
display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--wx-gap);align-items:center;background:var(--ivory)}
#wx>section+section:not(.wx-a)::before{content:"";position:absolute;top:0;inset-inline:var(--gutter);height:1px;background:#B79B67}
#wx h2{font-size:var(--wx-h2);line-height:1.08}
.wx-lead{font-size:var(--wx-lead);line-height:1.3;letter-spacing:-.02em!important;margin-top:clamp(14px,1.4vw,22px)!important;max-width:24em}
.wx-text{font-family:var(--sans);font-size:var(--wx-body);line-height:1.7;margin-top:clamp(12px,1.2vw,18px)!important;max-width:34em}
.wx-fig img{display:block;width:100%;height:auto;filter:grayscale(1) contrast(1.04)}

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

/* ---- חיזוק וצמיחת ארגונים: צילום, תוכן ותרשים מדידה קומפקטי ---- */
.wx-b .wx-fig{grid-column:1 / span 4}
.wx-b .wx-copy{grid-column:6 / span 7}
.wx-meas{margin-top:clamp(24px,2.4vw,38px);padding-top:clamp(16px,1.5vw,24px);border-top:1px solid #B79B67;max-width:560px}
.wx-q{font-size:var(--wx-lead);line-height:1.25}
.wx-time-cap{font-family:var(--sans);font-size:var(--wx-small);line-height:1.6;margin-top:6px!important}
.wx-stops{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));position:relative;margin-top:clamp(18px,1.7vw,26px)!important}
.wx-stops::before{content:"";position:absolute;top:6px;inset-inline:0 33.333%;height:1px;background:var(--purple)}
.wx-stops li{position:relative;padding-top:24px!important;padding-inline-end:10px!important;font-family:var(--sans);font-weight:600;font-size:var(--wx-small);line-height:1.35}
.wx-stops li::before{content:"";position:absolute;top:2px;inset-inline-start:0;width:9px;height:9px;border-radius:50%;background:var(--purple)}
.wx-stops li:nth-child(n+2)::before{top:0;width:13px;height:13px;background:#C68E74;box-shadow:0 0 0 3px var(--ivory),0 0 0 4px #C68E74}

/* ---- קידום מהלכים אסטרטגיים: התוכן ולצידו תרשים אחד של מרכיבי השינוי המערכתי ---- */
.wx-c .wx-copy{grid-column:1 / span 5}
.wx-sys{grid-column:7 / span 6;display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;--arm:clamp(22px,3vw,48px);--tick:clamp(18px,2.2vw,36px)}
.wx-hub{width:clamp(104px,10.5vw,164px);aspect-ratio:1;border-radius:50%;background:var(--purple);color:var(--ivory);display:grid;place-items:center;text-align:center;font-size:clamp(17px,1.5vw,24px);line-height:1.15;padding:12px!important;box-sizing:border-box}
.wx-parts{position:relative;margin-inline-start:var(--arm)!important}
.wx-parts::before{content:"";position:absolute;top:50%;inset-inline-start:calc(var(--arm) * -1);width:var(--arm);height:1px;background:#B79B67}
.wx-parts li{position:relative;font-size:clamp(21px,2.1vw,36px);line-height:1.2;padding:clamp(11px,1.2vw,19px) 0!important;padding-inline-start:calc(var(--tick) + 20px)!important;background:linear-gradient(#B79B67,#B79B67) right top/1px 100% no-repeat}
.wx-parts li:first-child{background-position:right bottom;background-size:1px 50%}
.wx-parts li:last-child{background-size:1px 50%}
body.lang-en .wx-parts li{background-position:left top}
body.lang-en .wx-parts li:first-child{background-position:left bottom}
.wx-parts li::before{content:"";position:absolute;top:50%;inset-inline-start:0;width:var(--tick);height:1px;background:#B79B67}
.wx-parts li::after{content:"";position:absolute;top:50%;inset-inline-start:var(--tick);width:9px;height:9px;margin-top:-4px;margin-inline-start:-4px;border-radius:50%;background:#C68E74}

/* ---- כשהמציאות משתנה: מקטע משני, קצר ---- */
#wx>.wx-d{padding-block:clamp(32px,3.4vw,54px)!important}
.wx-d .wx-copy{grid-column:1 / span 6}
#wx .wx-d h2{font-size:clamp(24px,2.3vw,38px)}
.wx-d .wx-fig{grid-column:10 / span 3}

/* ---- סיום: שורה אחת וקישור לעמוד ההשפעה ---- */
#wx>.wx-end{display:flex;align-items:baseline;justify-content:space-between;gap:12px clamp(24px,4vw,64px);flex-wrap:wrap;padding-block:clamp(24px,2.4vw,38px)!important}
.wx-end .wx-serif{font-size:var(--wx-lead);line-height:1.2}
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
.wx-sys{margin-top:30px;--arm:16px;--tick:14px}
.wx-hub{width:92px;font-size:16px}
.wx-parts li{font-size:20px;padding-inline-start:28px!important}
.wx-pen{width:78%}
#wx>.wx-end{display:flex}
}
@media(prefers-reduced-motion:reduce){.wx-idx a i,.wx-end a{transition:none}}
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
    """ + T("p", "הקרן בונה תשתית לעשייה יזמית ולרעיונות שהיא מבקשת לקדם, לצד מענקי ליווי שתפקידם להצמיח ארגונים קטנים, יוזמות, רעיונות ואנשים. אנחנו משקיעים במי שמוביל שינוי.",
            "The foundation builds infrastructure for entrepreneurial work and for ideas it wants to advance, alongside mentoring grants meant to grow small organizations, initiatives, ideas and people. We invest in those who lead change.", "wx-text") + """
  </div>
  """ + fig("photos/way-ideas.jpg", 1000, 1250) + """
</section>
""")

        b = ("""<section class="wx-b" id="grow">
  """ + fig("photos/way-grow.jpg", 1000, 1250) + """
  <div class="wx-copy" data-rv>
    """ + T("h2", "חיזוק וצמיחת ארגונים", "Strengthening and growing organizations") + """
    """ + T("p", "תמיכה בעמותות בעלות פוטנציאל לצמיחה.", "Support for nonprofits with potential for growth.", "wx-lead wx-serif") + """
    """ + T("p", "מענקי צמיחה, ליווי וחונכות לעמותות שהקרן זיהתה ורוצה לראות צומחות, ומדידה לאורך זמן. כך נבנות תשתיות שממשיכות להשפיע גם אחרי שהתמיכה מסתיימת.",
            "Growth grants, mentoring and guidance for nonprofits the foundation has identified as ones it wants to see grow, with measurement over time. This is how infrastructure is built that keeps having impact after the support ends.", "wx-text") + """
    <div class="wx-meas">
      """ + T("p", "האם הייתה הצלחה למהלכים שביצענו?", "Were our moves successful?", "wx-q wx-serif") + """
      """ + T("p", "הקרן מתכננת לבחון את הצלחת המהלכים שנה ושלוש שנים מתום המענק.",
              "The foundation plans to review the success of its moves one year and three years after the grant ends.", "wx-time-cap") + """
      <ol class="wx-stops">""" + T("li", "תום המענק", "Grant ends") + T("li", "שנה אחרי", "One year on") + T("li", "שלוש שנים אחרי", "Three years on") + """</ol>
    </div>
  </div>
</section>
""")

        c = ("""<section class="wx-c" id="strategic">
  <div class="wx-copy" data-rv>
    """ + T("h2", "קידום מהלכים אסטרטגיים", "Advancing strategic initiatives") + """
    """ + T("p", "חתירה לקידום מהלכים אסטרטגיים לשינוי מערכתי.", "Working to advance strategic initiatives for systemic change.", "wx-lead wx-serif") + """
    """ + T("p", "פרויקטים אסטרטגיים נשענים על מענקים מתמשכים ועל תוכנית עבודה בנויה, ומגובים בכנסים ארציים, במידע, במחקרים ובתקשורת.",
            "Strategic projects rest on sustained grants and a structured work plan, and are backed by national conferences, information, research and media.", "wx-text") + """
  </div>
  <div class="wx-sys" data-rv>
    """ + T("p", "שינוי מערכתי", "Systemic change", "wx-hub wx-serif") + """
    <ul class="wx-parts wx-serif">""" + T("li", "חקיקה", "Legislation") + T("li", "תוכנית שהמדינה מאמצת", "A program the state adopts")
             + T("li", "תוכנית שמאמצים בעולם", "A program adopted worldwide") + """</ul>
  </div>
</section>
""")

        d = ("""<section class="wx-d" id="change">
  <div class="wx-copy" data-rv>
    """ + T("h2", "כשהמציאות משתנה", "When reality changes") + """
    """ + T("p", "לצד העבודה ארוכת הטווח, הקרן נותנת מענים מהירים לחירום: אסונות, מלחמות ומצבים לא צפויים. היכרות עמוקה עם השדה ומודל גמיש של מענקים מאפשרים לה להסתגל במהירות למצבי קיצון.",
            "Alongside its long-term work, the foundation responds quickly to emergencies: disasters, wars and unforeseen situations. Deep knowledge of the field and a flexible grants model allow it to adapt quickly to extreme situations.", "wx-text") + """
  </div>
  """ + fig("photos/way-bg-3.jpg", 820, 1028) + """
</section>
""")

        end = ("""<section class="wx-end">
  """ + T("p", "מהדרך אל העשייה.", "From the way to the work.", "wx-serif") + """
  <a href="impact-v3.html">""" + T("span", "ההשפעה שלנו", "Our impact") + ARROW + """</a>
</section>
""")
        return (CSS + '<div id="wx">\n' + hero + a + b + c + d + end + "</div>\n" + JS, "דרכי הפעולה", "How we work", name)

    g["PAGES"]["way-v3.html"] = page_way_mag
