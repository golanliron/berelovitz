# -*- coding: utf-8 -*-
"""
עמוד "דרכי הפעולה" (way-v3.html) כעמוד תוכן עצמאי בסגנון מגזין (28.12.2026, לפי ההנחיה של לירון).

שישה מקטעים, לכל אחד קומפוזיציה משלו:
  פתיחה · טיפוח יזמות חברתית · חיזוק וצמיחת ארגונים · קידום מהלכים אסטרטגיים · כשהמציאות משתנה · סיום.

מקורות התוכן (לא ממציאים דבר):
  - כותרת הפתיחה ושמות המקטעים: הנוסח של לירון.
  - מצגת החזון 2036 (vision-2036.html): "מה מנחה אותנו", "מה אנחנו עושים", "מה יש לנו",
    "השלד לחשיבה: מה נבנה" ו"איך נפעל" (מענים מהירים לחירום), "שני המעגלים" (מודל גמיש של מענקים).
  - הנוסחים הקצרים שכבר באתר (WAY_SIMPLE, WAY3_PATHS ב-site_content.py).
  - "חונכות" במקטע הצמיחה: מתוך ההנחיה של לירון למקטע.

צילומים: רק מתמונות השאלון 2026 שיש להן אישור שימוש (photos/). כל תמונה מוצגת ביחס המקורי שלה, בלי חיתוך.
בלי מספור, בלי כרטיסים, בלי אייקונים.
"""

CSS = """<style>
#wx{direction:rtl;color:var(--purple);overflow:hidden}
body.lang-en #wx{direction:ltr}
#wx h1,#wx h2,#wx p,#wx ul,#wx ol,#wx figure{margin:0;padding:0}
#wx ul,#wx ol{list-style:none}
#wx h1,#wx h2,.wx-serif{font-family:var(--serif);font-weight:300;letter-spacing:-.04em}
body.lang-en #wx h1,body.lang-en #wx h2,body.lang-en .wx-serif{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
#wx>section{position:relative;margin:0;padding:clamp(64px,8vw,150px) var(--gutter)!important;scroll-margin-top:70px}
#wx h2{font-size:clamp(42px,7.4vw,150px);line-height:1}
.wx-lead{font-size:clamp(24px,2.7vw,50px);line-height:1.22;letter-spacing:-.025em!important}
.wx-text{font-family:var(--sans);font-size:clamp(17px,1.35vw,23px);line-height:1.7;max-width:30em}
.wx-fig{position:relative}
.wx-fig img{display:block;width:100%;height:auto;position:relative;z-index:1;filter:grayscale(1) contrast(1.04)}
.wx-blk{position:absolute;z-index:0;background:var(--tone);will-change:transform}

/* ---- פתיחה: סגול, כותרת בשתי שורות מוסטות, קו עט ---- */
#wx>.wx-hero{background:var(--purple);color:var(--ivory);padding-top:clamp(52px,6vw,112px)!important;padding-bottom:clamp(34px,3.6vw,64px)!important}
.wx-label{font-family:var(--sans);font-size:clamp(14px,1.05vw,18px);font-weight:600;letter-spacing:.06em;display:flex;align-items:center;gap:14px;margin-bottom:clamp(20px,2.4vw,44px)!important}
.wx-label::before{content:"";width:44px;height:2px;background:#C68E74}
#wx .wx-hero h1{font-size:clamp(33px,6vw,124px);line-height:1.06;color:var(--ivory)}
.wx-mask{display:block;overflow:hidden;padding-bottom:.12em}
.wx-mask>span{display:block}
.wx-hero h1 .wx-mask+.wx-mask{color:#C68E74;padding-inline-start:clamp(0px,6vw,130px)}
.wx-pen{display:block;width:min(100%,980px);height:clamp(40px,4.6vw,84px);margin:clamp(12px,1.6vw,28px) 0 clamp(14px,1.8vw,30px);overflow:visible;transform:scaleX(-1)}
body.lang-en .wx-pen{transform:none}
.wx-pen path{fill:none;stroke:#B79B67;stroke-width:1.5;stroke-linecap:round;vector-effect:non-scaling-stroke}
.wx-hero .wx-sub{font-family:var(--sans);font-size:clamp(18px,1.7vw,30px);line-height:1.55;max-width:31em}
.wx-idx{display:flex;flex-wrap:wrap;gap:clamp(10px,1vw,16px) clamp(24px,3.4vw,68px);margin-top:clamp(34px,4.6vw,88px);padding-top:clamp(16px,1.6vw,26px);border-top:1px solid #B79B67}
.wx-idx a{color:var(--ivory);text-decoration:none;font-family:var(--sans);font-weight:600;font-size:clamp(15px,1.15vw,20px);display:inline-flex;gap:10px;align-items:center;padding:6px 0}
.wx-idx a i{font-style:normal;color:#C68E74;transition:transform .35s ease}
.wx-idx a:hover i{transform:translateY(5px)}
.wx-idx a:focus-visible,.wx-end a:focus-visible{outline:3px solid #C68E74;outline-offset:5px}

/* ---- טיפוח יזמות חברתית: שמנת, כותרת ענקית, צילום לאורך וגוש טרקוטה מוסט ---- */
.wx-a{background:var(--ivory);--tone:#C68E74;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:clamp(16px,2vw,36px);align-items:start}
.wx-a h2{grid-column:1 / span 8;grid-row:1;max-width:6.6em}
.wx-a .wx-copy{grid-column:2 / span 6;grid-row:2;margin-top:clamp(28px,3.4vw,64px)}
.wx-a .wx-fig{grid-column:9 / span 4;grid-row:1 / span 2;margin-top:clamp(30px,5vw,96px)!important}
.wx-a .wx-blk{inset:-9% -11% auto auto;width:72%;height:58%}
body.lang-en .wx-a .wx-blk{inset:-9% auto auto -11%}
.wx-a .wx-lead{max-width:15em}
.wx-a .wx-text{margin-top:clamp(18px,2vw,34px)!important}
.wx-tools{margin-top:clamp(26px,3vw,54px)!important;padding-top:clamp(14px,1.4vw,22px)!important;border-top:1px solid var(--purple);display:flex;flex-wrap:wrap;align-items:baseline;gap:6px clamp(16px,1.8vw,32px);max-width:36em}
.wx-tools li{font-family:var(--serif);font-weight:400;font-size:clamp(20px,1.9vw,34px);letter-spacing:-.02em}
body.lang-en .wx-tools li{font-family:'Cormorant Garamond',Georgia,serif;letter-spacing:0}
.wx-tools li+li::before{content:"";display:inline-block;width:clamp(14px,1.6vw,28px);height:2px;background:#C68E74;vertical-align:middle;margin-inline-end:clamp(16px,1.8vw,32px)}

/* ---- חיזוק וצמיחת ארגונים: מרווה, ציר זמן שגדל בקנה המידה ---- */
.wx-b{background:#AAB19A;--tone:#B79B67}
.wx-b-top{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:clamp(16px,2vw,36px);align-items:end}
.wx-b .wx-fig{grid-column:1 / span 3;grid-row:1}
.wx-b .wx-blk{inset:auto auto -8% -12%;width:64%;height:52%}
body.lang-en .wx-b .wx-blk{inset:auto -12% -8% auto}
.wx-b .wx-copy{grid-column:5 / span 8;grid-row:1}
.wx-b h2{max-width:7.2em}
.wx-b .wx-lead{margin-top:clamp(20px,2.4vw,44px)!important;max-width:17em}
.wx-b .wx-text{margin-top:clamp(14px,1.6vw,28px)!important}
.wx-time{margin-top:clamp(56px,7vw,130px);position:relative}
.wx-time-cap{font-family:var(--sans);font-size:clamp(16px,1.25vw,21px);font-weight:600;line-height:1.5;max-width:30em;margin-bottom:clamp(20px,2.4vw,44px)!important}
.wx-stops{display:grid;grid-template-columns:1fr 1.25fr 1.9fr;align-items:end;column-gap:clamp(14px,2vw,40px);position:relative;padding-bottom:clamp(20px,2vw,34px)!important}
.wx-rule{position:absolute;inset-inline:0;bottom:0;height:2px;background:var(--purple);transform-origin:100% 50%}
body.lang-en .wx-rule{transform-origin:0 50%}
.wx-stops li{position:relative;line-height:1;font-family:var(--serif);font-weight:200;letter-spacing:-.05em;white-space:nowrap}
body.lang-en .wx-stops li{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.02em}
.wx-stops li::after{content:"";position:absolute;inset-inline-start:0;bottom:calc(clamp(20px,2vw,34px) * -1 - 7px);width:14px;height:14px;border-radius:50%;background:var(--purple)}
.wx-stops li:nth-child(1){font-size:clamp(22px,2.5vw,46px)}
.wx-stops li:nth-child(2){font-size:clamp(34px,4.8vw,92px)}
.wx-stops li:nth-child(3){font-size:clamp(46px,7.6vw,150px)}
.wx-stops li:nth-child(3)::after{background:#F3F0E8;box-shadow:0 0 0 2px var(--purple)}
.wx-q{margin-top:clamp(34px,4vw,76px)!important;font-size:clamp(26px,3.2vw,60px);line-height:1.15;max-width:14em;margin-inline-start:auto!important}

/* ---- קידום מהלכים אסטרטגיים: סגול, מדרגות טיפוגרפיות, רצועת צילום שנמסה ---- */
#wx>.wx-c{background:var(--purple);color:var(--ivory);padding-bottom:0!important}
.wx-c h2{color:var(--ivory);max-width:7em}
.wx-c .wx-lead{margin-top:clamp(20px,2.4vw,44px)!important;max-width:17em;color:#B79B67}
.wx-k{font-family:var(--sans);font-size:clamp(14px,1.05vw,18px);font-weight:600;letter-spacing:.06em;display:flex;align-items:center;gap:14px;margin:clamp(44px,5.4vw,100px) 0 clamp(10px,1.2vw,20px)!important}
.wx-k::before{content:"";width:44px;height:2px;background:#C68E74}
.wx-stairs li{font-size:clamp(28px,5.2vw,104px);line-height:1.1;padding:clamp(10px,1.1vw,20px) 0;border-bottom:1px solid #B79B67;width:fit-content;max-width:100%}
.wx-stairs li:nth-child(2){margin-inline-start:clamp(18px,9vw,180px)}
.wx-stairs li:nth-child(3){margin-inline-start:clamp(36px,18vw,360px)}
.wx-c .wx-text{margin-top:clamp(34px,4vw,72px)!important;max-width:32em}
.wx-band{margin:clamp(40px,5vw,96px) calc(var(--gutter) * -1) 0!important;position:relative}
.wx-band img{display:block;width:100%;height:auto;filter:grayscale(1) contrast(1.05);opacity:.5;-webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 46%);mask-image:linear-gradient(180deg,transparent 0%,#000 46%)}

/* ---- כשהמציאות משתנה: שמנת, קצר. צילום לרוחב שגולש לקצה, קו טרקוטה ---- */
#wx>.wx-d{background:var(--ivory);display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:clamp(16px,2vw,36px);align-items:center;padding-block:clamp(56px,6.4vw,120px)!important}
.wx-d .wx-copy{grid-column:1 / span 5;grid-row:1;padding-inline-start:clamp(18px,2vw,36px);position:relative}
.wx-bar{position:absolute;inset-inline-start:0;top:0;bottom:0;width:3px;background:#C68E74;transform-origin:50% 0}
#wx .wx-d h2{font-size:clamp(36px,4.6vw,92px);line-height:1.04;max-width:6em}
.wx-d .wx-text{margin-top:clamp(18px,2vw,36px)!important;max-width:26em}
.wx-d .wx-fig{grid-column:7 / span 6;grid-row:1;margin-inline-end:calc(var(--gutter) * -1)!important}

/* ---- סיום: רצועת זהב, מעבר להשפעה ולסיפורים ---- */
#wx>.wx-end{background:#B79B67;padding-block:clamp(44px,5vw,96px)!important;display:flex;align-items:flex-end;justify-content:space-between;gap:clamp(24px,4vw,80px);flex-wrap:wrap}
.wx-end .wx-serif{font-size:clamp(34px,5vw,100px);line-height:1.02}
.wx-end nav{display:flex;flex-direction:column;gap:clamp(10px,1.2vw,20px);align-items:flex-start}
.wx-end a{display:inline-flex;align-items:center;gap:16px;font-family:var(--serif);font-weight:400;font-size:clamp(22px,2.3vw,42px);letter-spacing:-.02em;color:var(--purple);text-decoration:none;padding-bottom:6px;border-bottom:2px solid var(--purple);transition:gap .35s ease}
body.lang-en .wx-end a{font-family:'Cormorant Garamond',Georgia,serif;letter-spacing:0}
.wx-end a:hover{gap:28px}
.wx-end svg{width:clamp(20px,1.7vw,30px);height:auto;fill:none;stroke:currentColor;stroke-width:1.6}
body.lang-en .wx-end svg{transform:scaleX(-1)}

/* ---- אנימציות גלילה (רק כשיש JS ואין העדפה לצמצום תנועה) ---- */
#wx.wx-anim [data-rv]{opacity:0;transform:translateY(32px);transition:opacity .95s cubic-bezier(.2,.7,.2,1),transform .95s cubic-bezier(.2,.7,.2,1);transition-delay:var(--d,0s)}
#wx.wx-anim [data-rv].on{opacity:1;transform:none}
#wx.wx-anim [data-rv=clip]{opacity:1;transform:none;clip-path:inset(0 0 100% 0);transition:clip-path 1.25s cubic-bezier(.7,0,.2,1)}
#wx.wx-anim [data-rv=clip].on{clip-path:inset(0 0 0 0)}
#wx.wx-anim [data-rv=rule]{opacity:1;transform:scaleX(0);transition:transform 1.7s cubic-bezier(.6,0,.2,1)}
#wx.wx-anim [data-rv=rule].on{transform:scaleX(1)}
#wx.wx-anim [data-rv=bar]{opacity:1;transform:scaleY(0);transition:transform 1.1s cubic-bezier(.6,0,.2,1)}
#wx.wx-anim [data-rv=bar].on{transform:scaleY(1)}
#wx.wx-anim .wx-stops li{opacity:0;transform:translateY(24px);transition:opacity .8s ease,transform .8s cubic-bezier(.2,.7,.2,1)}
#wx.wx-anim .wx-stops.on li{opacity:1;transform:none}
#wx.wx-anim .wx-stops.on li:nth-child(2){transition-delay:.45s}
#wx.wx-anim .wx-stops.on li:nth-child(3){transition-delay:.9s}
#wx.wx-anim .wx-mask>span{transform:translateY(108%);transition:transform 1.15s cubic-bezier(.2,.7,.2,1)}
#wx.wx-anim .wx-mask+.wx-mask>span{transition-delay:.16s}
#wx.wx-anim.wx-go .wx-mask>span{transform:none}
#wx.wx-anim .wx-pen{clip-path:inset(-40% 100% -40% 0);transition:clip-path 1.9s cubic-bezier(.6,0,.2,1) .5s}
#wx.wx-anim.wx-go .wx-pen{clip-path:inset(-40% 0 -40% 0)}
#wx.wx-anim .wx-hero .wx-sub,#wx.wx-anim .wx-idx,#wx.wx-anim .wx-label{opacity:0;transition:opacity 1s ease .7s}
#wx.wx-anim .wx-label{transition-delay:0s}
#wx.wx-anim.wx-go .wx-hero .wx-sub,#wx.wx-anim.wx-go .wx-idx,#wx.wx-anim.wx-go .wx-label{opacity:1}

@media(max-width:900px){
#wx>section{padding-block:clamp(52px,13vw,84px)!important}
.wx-a,.wx-b-top,#wx>.wx-d{display:block}
.wx-a .wx-fig{width:78%;margin:44px 0 0!important;margin-inline-start:auto!important}
.wx-a .wx-copy{margin-top:26px}
.wx-b .wx-fig{width:62%;margin:0 0 54px!important}
.wx-stops{display:block;padding:0 0 0 0!important;padding-inline-start:30px!important}
.wx-rule{inset-inline:auto;inset-inline-start:6px;top:8px;bottom:8px;width:2px;height:auto;transform-origin:50% 0!important}
#wx.wx-anim [data-rv=rule]{transform:scaleY(0)}
#wx.wx-anim [data-rv=rule].on{transform:scaleY(1)}
.wx-stops li{padding:14px 0;white-space:normal}
.wx-stops li::after{inset-inline-start:-30px;bottom:auto;top:50%;margin-top:-7px}
.wx-stops li:nth-child(1){font-size:24px}.wx-stops li:nth-child(2){font-size:40px}.wx-stops li:nth-child(3){font-size:58px}
.wx-q{margin-inline-start:0!important}
#wx>.wx-c{padding-bottom:0!important}
.wx-d .wx-fig{margin:36px calc(var(--gutter) * -1) 0!important}
#wx>.wx-end{flex-direction:column;align-items:flex-start}
}
@media(prefers-reduced-motion:reduce){.wx-idx a i,.wx-end a{transition:none}}

/* 28.12 (לירון: "לא מעוצב נכון, לא לוגית ולא עיצובית"): קודם השאלה, אחריה ההסבר, ואז ציר זמן פשוט:
   שלוש תחנות שוות, הנקודה מעל כל תחנה, ושתי נקודות המדידה מודגשות */
.wx-q{margin:0!important;margin-inline-start:0!important;font-size:clamp(30px,4vw,76px);line-height:1.12;max-width:13em}
.wx-time-cap{margin:clamp(14px,1.6vw,28px) 0 clamp(34px,4vw,72px)!important;font-weight:400;font-size:clamp(17px,1.4vw,24px);max-width:32em}
@media(min-width:901px){
.wx-stops{grid-template-columns:repeat(3,minmax(0,1fr));align-items:start;column-gap:0;padding:0!important}
.wx-rule{bottom:auto;top:9px;inset-inline:0 14%;background:linear-gradient(to left,var(--purple) 72%,transparent)}
body.lang-en .wx-rule{background:linear-gradient(to right,var(--purple) 72%,transparent)}
.wx-stops li,.wx-stops li:nth-child(1),.wx-stops li:nth-child(2),.wx-stops li:nth-child(3){font-size:clamp(26px,3vw,56px);font-weight:300;letter-spacing:-.035em;padding-top:clamp(40px,3.6vw,64px);line-height:1.1}
.wx-stops li::after{top:2px;bottom:auto;width:16px;height:16px;z-index:1}
.wx-stops li:nth-child(n+2)::after{top:-3px;width:26px;height:26px;background:#C68E74;box-shadow:0 0 0 5px rgba(198,142,116,.28)}
}
@media(max-width:900px){
.wx-stops li:nth-child(1),.wx-stops li:nth-child(2),.wx-stops li:nth-child(3){font-size:28px}
.wx-stops li::after{z-index:2}
.wx-stops li:nth-child(n+2)::after{background:#C68E74;box-shadow:0 0 0 4px #AAB19A,0 0 0 5px #C68E74}
.wx-rule{top:24px;bottom:28px}
}
</style>
"""

JS = """<script>(function(){var r=document.getElementById('wx');if(!r)return;
if(matchMedia('(prefers-reduced-motion: reduce)').matches||!('IntersectionObserver' in window))return;
r.classList.add('wx-anim');
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.15,rootMargin:'0px 0px -7% 0px'});
[].forEach.call(r.querySelectorAll('[data-rv],.wx-stops'),function(el){io.observe(el)});
requestAnimationFrame(function(){requestAnimationFrame(function(){r.classList.add('wx-go')})});
var ps=[].slice.call(r.querySelectorAll('[data-par]')),busy=false;
function run(){busy=false;var h=innerHeight;ps.forEach(function(el){var b=el.parentNode.getBoundingClientRect();if(b.bottom<-80||b.top>h+80)return;
var k=((b.top+b.height/2)-h/2)/h;el.style.transform='translate3d(0,'+(k*parseFloat(el.getAttribute('data-par'))).toFixed(1)+'px,0)'})}
addEventListener('scroll',function(){if(!busy){busy=true;requestAnimationFrame(run)}},{passive:true});run();})();</script>
"""


def install(g):
    T, ARROW, PEN = g["T"], g["ARROW"], g["_PEN_SVG"]

    def fig(src, w, h, par=None, eager=False):
        blk = '<span class="wx-blk" data-par="%d" aria-hidden="true"></span>' % par if par else ""
        return ('<figure class="wx-fig">%s<img data-rv="clip" src="%s" alt="" width="%d" height="%d"%s decoding="async"></figure>'
                % (blk, src, w, h, "" if eager else ' loading="lazy"'))

    def rv(html, d=0):
        """מוסיף לתגית הראשונה סימון להופעה בגלילה (עם השהיה קלה)."""
        i = html.index(" ")
        return html[:i] + ' data-rv%s' % ((' style="--d:%.2fs"' % d) if d else "") + html[i:]

    def page_way_mag(name="way-v3.html"):
        idx = "".join('<a href="#%s">%s<i aria-hidden="true">↓</i></a>' % (a, T("span", he, en)) for a, he, en in [
            ("channels", "טיפוח יזמות חברתית", "Nurturing social entrepreneurship"),
            ("grow", "חיזוק וצמיחת ארגונים", "Strengthening and growing organizations"),
            ("strategic", "קידום מהלכים אסטרטגיים", "Advancing strategic initiatives")])

        hero = ("""<section class="wx-hero" id="top">
  """ + T("p", "דרכי הפעולה", "How we work", "wx-label") + """
  <h1><span class="wx-mask">""" + T("span", "לא רק לתמוך בעשייה.", "Not only supporting the work.") + """</span><span class="wx-mask">"""
                + T("span", "לחזק את מי שמוביל אותה.", "Strengthening those who lead it.") + """</span></h1>
  """ + PEN % "wx-pen" + """
  """ + T("p", "ביחד עם שותפים, אנחנו מחזקים אנשים וארגונים כדי ליצור שינוי חברתי שנשאר לאורך זמן, באמצעות מענקים אסטרטגיים, שותפויות, למידה ומדידה.",
          "Together with partners, we strengthen people and organizations to create social change that lasts, through strategic grants, partnerships, learning and measurement.", "wx-sub") + """
  <nav class="wx-idx" aria-label="דרכי הפעולה">""" + idx + """</nav>
</section>
""")

        a = ("""<section class="wx-a" id="channels">
  """ + rv(T("h2", "טיפוח יזמות חברתית", "Nurturing social entrepreneurship")) + """
  <div class="wx-copy">
    """ + rv(T("p", "טיפוח יוזמות חדשות, רעיונות ואנשים בתחילת דרכם, והנחת תשתית לצמיחתם.",
               "Nurturing new initiatives, ideas and people at the start of their journey, and laying the groundwork for their growth.", "wx-lead wx-serif")) + """
    """ + rv(T("p", "הקרן בונה תשתית לעשייה יזמית ולרעיונות שהיא מבקשת לקדם, לצד מענקי ליווי שתפקידם להצמיח ארגונים קטנים, יוזמות, רעיונות ואנשים. אנחנו משקיעים במי שמוביל שינוי.",
               "The foundation builds infrastructure for entrepreneurial work and for ideas it wants to advance, alongside mentoring grants meant to grow small organizations, initiatives, ideas and people. We invest in those who lead change.", "wx-text"), .1) + """

  </div>
  """ + fig("photos/way-1.jpg", 1000, 1250, 46) + """
</section>
""")

        b = ("""<section class="wx-b" id="grow">
  <div class="wx-b-top">
    """ + fig("photos/way-2.jpg", 1000, 1250, -40) + """
    <div class="wx-copy">
      """ + rv(T("h2", "חיזוק וצמיחת ארגונים", "Strengthening and growing organizations")) + """
      """ + rv(T("p", "תמיכה בעמותות בעלות פוטנציאל לצמיחה.", "Support for nonprofits with potential for growth.", "wx-lead wx-serif"), .1) + """
      """ + rv(T("p", "מענקי צמיחה, ליווי וחונכות לעמותות שהקרן זיהתה ורוצה לראות צומחות, ומדידה לאורך זמן. כך נבנות תשתיות שממשיכות להשפיע גם אחרי שהתמיכה מסתיימת.",
                 "Growth grants, mentoring and guidance for nonprofits the foundation has identified as ones it wants to see grow, with measurement over time. This is how infrastructure is built that keeps having impact after the support ends.", "wx-text"), .2) + """
    </div>
  </div>
  <div class="wx-time">
    """ + rv(T("p", "האם הייתה הצלחה למהלכים שביצענו?", "Were our moves successful?", "wx-q wx-serif")) + """
    """ + rv(T("p", "הקרן מתכננת לבחון את הצלחת המהלכים שנה ושלוש שנים מתום המענק.",
               "The foundation plans to review the success of its moves one year and three years after the grant ends.", "wx-time-cap"), .1) + """
    <ol class="wx-stops">""" + T("li", "תום המענק", "Grant ends") + T("li", "שנה אחרי", "One year on") + T("li", "שלוש שנים אחרי", "Three years on") + """<span class="wx-rule" data-rv="rule" aria-hidden="true"></span></ol>
  </div>
</section>
""")

        c = ("""<section class="wx-c" id="strategic">
  """ + rv(T("h2", "קידום מהלכים אסטרטגיים", "Advancing strategic initiatives")) + """
  """ + rv(T("p", "חתירה לקידום מהלכים אסטרטגיים לשינוי מערכתי.", "Working to advance strategic initiatives for systemic change.", "wx-lead wx-serif"), .1) + """
  """ + rv(T("p", "שינוי מערכתי", "Systemic change", "wx-k")) + """
  <ul class="wx-stairs wx-serif">""" + rv(T("li", "חקיקה", "Legislation")) + rv(T("li", "תוכנית שהמדינה מאמצת", "A program the state adopts"), .12)
             + rv(T("li", "תוכנית שמאמצים בעולם", "A program adopted worldwide"), .24) + """</ul>
  """ + rv(T("p", "פרויקטים אסטרטגיים נשענים על מענקים מתמשכים ועל תוכנית עבודה בנויה, ומגובים בכנסים ארציים, במידע, במחקרים ובתקשורת.",
             "Strategic projects rest on sustained grants and a structured work plan, and are backed by national conferences, information, research and media.", "wx-text")) + """
  <figure class="wx-band" data-rv><img src="photos/lib-nitzan.jpg" alt="" width="1600" height="748" loading="lazy" decoding="async"></figure>
</section>
""")

        d = ("""<section class="wx-d" id="change">
  <div class="wx-copy"><span class="wx-bar" data-rv="bar" aria-hidden="true"></span>
    """ + rv(T("h2", "כשהמציאות משתנה", "When reality changes")) + """
    """ + rv(T("p", "לצד העבודה ארוכת הטווח, הקרן נותנת מענים מהירים לחירום: אסונות, מלחמות ומצבים לא צפויים. היכרות עמוקה עם השדה ומודל גמיש של מענקים מאפשרים לה להסתגל במהירות למצבי קיצון.",
               "Alongside its long-term work, the foundation responds quickly to emergencies: disasters, wars and unforeseen situations. Deep knowledge of the field and a flexible grants model allow it to adapt quickly to extreme situations.", "wx-text"), .1) + """
  </div>
  """ + fig("photos/focus-war.jpg", 1600, 721) + """
</section>
""")

        end = ("""<section class="wx-end">
  """ + rv(T("p", "מהדרך אל העשייה.", "From the way to the work.", "wx-serif")) + """
  <nav data-rv style="--d:.12s" aria-label="המשך">
    <a href="impact-v3.html">""" + T("span", "ההשפעה שלנו", "Our impact") + ARROW + """</a>
    <a href="impact-v3.html#stories">""" + T("span", "סיפורי העשייה", "Stories of impact") + ARROW + """</a>
  </nav>
</section>
""")
        return (CSS + '<div id="wx">\n' + hero + a + b + c + d + end + "</div>\n" + JS, "דרכי הפעולה", "How we work", name)

    g["PAGES"]["way-v3.html"] = page_way_mag
