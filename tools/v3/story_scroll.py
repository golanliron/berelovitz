# -*- coding: utf-8 -*-
"""עמוד הסיפור של ברי (story-v3.html) כסיפור שמתקדם בגלילה.

כל הטקסטים הם הטקסטים הקיימים של העמוד (אותם מפתחות באדמין: storyLead, row1..row5, time1..3,
storyQuote, memory1..3, finalTitle, finalText). לא נוסף שום פרט ביוגרפי.
טקסט חדש יחיד: הכותרת "סיפורו של ברי ברלוביץ׳" (לירון, 27.12) ותוויות הקישורים בסיום.
"""
import site_content as SC

T, K, ARROW = SC.T, SC.K, SC.ARROW

# קו החתימה: אותו מבנה פקודות בכל הסצנות, כדי שהקו יוכל להשתנות בצורה חלקה מפרק לפרק
def _line(dx, ay, lift=0):
    pts = [(20, 120), (110, 90), (170, 140), (260, 118), (330, 100), (372, 70), (400, 96), (424, 120), (384, 150),
           (366, 124), (350, 98), (420, 84), (470, 104), (520, 122), (560, 110), (580, 100)]
    out = []
    for i, (x, y) in enumerate(pts):
        if 3 < i < 13:
            x += dx
        y = 115 + (y - 115) * ay + lift
        out.append("%d,%d" % (round(x), round(y)))
    return "M" + out[0] + " C" + " ".join(out[1:4]) + " C" + " ".join(out[4:7]) + " C" + " ".join(out[7:10]) + \
           " C" + " ".join(out[10:13]) + " C" + " ".join(out[13:16])

LINES = [_line(-150, .7), _line(-40, 1.5), _line(90, 1.0), _line(0, .45, 10), _line(-90, 1.8), _line(60, 1.15, -6)]

CHAPTERS = [
    # (id, kicker key or None, title key, title he, text key, text he, token html for phones)
    ("row1", "time1", "תחילת הדרך ביוהנסבורג", "row1Title", "בסיס של אחריות והתמדה", "row1Text",
     "ברי נולד ביוהנסבורג למשפחה של מהגרים. אחרי שאיבד את אביו בילדות ואת אמו בגיל צעיר, גדל עם אחותו אצל דוד ודודה, ולמד מוקדם מהי אחריות, התמדה ומשפחה.",
     '<span class="sc-tok sc-tok-num" data-he="1938" data-en="1938">1938</span>'),
    ("row2", None, "", "row2Title", "מחווה קטנה, חיים שלמים", "row2Text",
     "באוניברסיטת ויטווטרסרנד כמעט נאלץ לפרוש כי לא יכול היה לרכוש ספרים. מלגה קטנה פתחה לו דלת, והוא סיים חשבונאות שני בהצטיינות. את הכוח של הזדמנות אחת הוא לא שכח.",
     '<span class="sc-tok sc-tok-quote sc-quote-b">הזדמנות אחת יכולה לשנות מסלול,<br>ואז להפוך לאחריות.</span>'),
    ("row3", "time2", "פרק חדש בלוס אנג׳לס", "row3Title", "מצוינות עם תעוזה", "row3Text",
     "כישרונו החשבונאי בלט במהירות. הוא התקדם לשותפות ניהול, היגר ללוס אנג׳לס בשנת 1978, פעל באחד ממשרדי ראיית החשבון הגדולים בארה״ב, ובהמשך הקים משרד משלו בסן דייגו.",
     '<span class="sc-tok sc-tok-num" data-he="1978" data-en="1978">1978</span>'),
    ("row4", None, "", "row4Title", "נתינה שהולכת לשטח", "row4Text",
     "ברי תמך ביוזמות חינוך, קהילה וציונות, בעיקר בפרויקטים בישראל. הוא האמין בעזרה שמגיעה לאנשים עצמם, ובשותפות שמחזיקה לאורך זמן.",
     ""),
    ("row5", "time3", "רוח של פתרון ונתינה", None, "L.I.T.B.", "row5Text",
     "<em>Leave It To Barry</em>: תשאירו את זה לברי. כך זוכרים אותו: חד, סקרן, אוהב פתרונות, עם חוש הומור ואנרגיה של אדם שלא משאיר בעיה בלי תשובה.",
     ""),
    ("final", None, "", "finalTitle", "זיכרון חי", "finalText",
     "ברי היה אב אוהב, מנטור נדיב ואדם רחב אופקים. הקרן ממשיכה את הרוח הזו: לתת לאנשים הזדמנות, ולגדל ממנה שינוי שנשאר.",
     '<span class="sc-tok sc-tok-photo"><img src="beri-hero-wide-2026.jpg" alt="ברי ברלוביץ׳ ז״ל" loading="lazy" decoding="async"></span>'),
]


def _chapters():
    out = ""
    for i, (cid, kkey, khe, tkey, the, pkey, phe, tok) in enumerate(CHAPTERS):
        kick = K("span", kkey, khe, "sc-kick") if kkey else ""
        title = K("h2", tkey, the, "sc-h") if tkey else '<h2 class="sc-h sc-h-en" data-he="%s" data-en="%s" dir="ltr">%s</h2>' % (the, the, the)
        p = ('<p class="sc-p sc-p5">%s</p>' % phe) if pkey == "row5Text" else K("p", pkey, phe, "sc-p")
        extra = ""
        if cid == "final":
            extra = ('<div class="sc-links">' + SC.link("way-v3.html", "דרך הפעולה", "How we work", "x-link x-fill")
                     + SC.link("impact-v3.html", "ההשפעה שלנו", "Our impact") + "</div>")
        out += """
      <article class="sc-ch%s" id="%s" data-i="%d">
        <div class="sc-ch-in">%s%s%s%s%s</div>
      </article>""" % (" on" if i == 0 else "", cid, i, tok, kick, title, p, extra)
    return out


def _stage():
    words = "".join(T("span", he, en) for he, en in [("חינוך", "Education"), ("קהילה", "Community"), ("ציונות", "Zionism")])
    litb = "".join('<span><b>%s</b>%s</span>' % (w[0], w[1:]) for w in ["Leave", "It", "To", "Barry"])
    scenes = [
        '<span class="sc-num" data-he="1938" data-en="1938">1938</span>' + K("span", "time1", "תחילת הדרך ביוהנסבורג", "sc-cap"),
        '<span class="sc-quote sc-quote-a">הזדמנות אחת יכולה לשנות מסלול,<br>ואז להפוך לאחריות.</span>',
        '<span class="sc-num" data-he="1978" data-en="1978">1978</span>' + K("span", "time2", "פרק חדש בלוס אנג׳לס", "sc-cap"),
        '<span class="sc-words">' + words + "</span>",
        '<span class="sc-litb" dir="ltr">' + litb + "</span>" + K("span", "time3", "רוח של פתרון ונתינה", "sc-cap") + '<img class="sc-sign" src="bff-mark-ink.png" alt="" loading="lazy" decoding="async">',
        '<img class="sc-photo" src="beri-hero-wide-2026.jpg" alt="" loading="lazy" decoding="async"><span class="sc-veil"></span>' + '<span class="sc-living"><span data-he="ברי ברלוביץ׳" data-en="Barry Berelowitz">ברי ברלוביץ׳</span><small data-he="1938–2022" data-en="1938–2022" dir="ltr">1938–2022</small></span>',
    ]
    return "".join('<div class="sc-scene s%d%s">%s</div>' % (i, " on" if i == 0 else "", s) for i, s in enumerate(scenes))


def main_html():
    mem = "".join('<div class="sc-mem m%d">%s%s</div>' % (i, K("h3", "memory%dTitle" % i, t), K("p", "memory%dText" % i, p))
                  for i, t, p in [(1, "רוח של פתרון", "L.I.T.B.: תשאירו את זה לברי, בגישה אנושית ומעשית."),
                                  (2, "נתינה פעילה", "מחויבות עמוקה לחינוך, לקהילה ולפרויקטים בישראל."),
                                  (3, "חוסן אישי", "סיפור חיים של התמדה, מצוינות והזדמנות ששינתה מסלול.")])
    return """<section class="sc-open" id="top">
  <div class="sc-wrap">
    <div class="sc-open-grid">
      <div class="sc-open-copy fu">
        """ + K("p", "storyEyebrow", "הסיפור שלנו", "sc-eyebrow") + """
        """ + T("h1", "הסיפור של ברי ברלוביץ׳", "The story of Barry Berelowitz", "sc-title") + """
        """ + T("p", "ברי ברלוביץ׳ ז״ל היה פילנתרופ שראה בנתינה דרך חיים. סיפור חייו האישי עיצב את אמונתו בכוחו של החינוך לשנות מציאות ואת מחויבותו לקידום שוויון הזדמנויות, ליציאה ממעגל העוני, לחיזוק הקהילה היהודית ולציונות.", "Barry Berelowitz was a philanthropist who saw giving as a way of life. His own life story shaped his belief in the power of education to change reality, and his commitment to advancing equal opportunity, breaking the cycle of poverty, strengthening the Jewish community and Zionism.", "sc-lead") + """
        """ + T("p", "מורשתו וערכיו ממשיכים להוביל את עשיית הקרן גם היום.", "His legacy and values continue to lead the foundation's work today.", "sc-lead sc-lead2") + """
      </div>
      <figure class="sc-figure fu"><img class="sc-portrait" data-slot="storyPortrait" src="beri-memorial-illustration.png" alt="איור של ברי ברלוביץ׳ ז״ל"></figure>
    </div>
    <div class="sc-mems fu">""" + mem + """</div>
    <script>
    (function(){ // המילה האחרונה בכותרת מודגשת בשורה משלה, בכל שפה ובכל נוסח שמגיע מהאדמין
      document.querySelectorAll(".sc-mem h3").forEach(function(h){
        function split(){
          if(h.querySelector("b"))return;
          var t=h.textContent.trim(),i=t.lastIndexOf(" ");
          if(i<0)return;
          var b=document.createElement("b");b.textContent=t.slice(i+1);
          h.textContent=t.slice(0,i+1);h.appendChild(b);
        }
        split();new MutationObserver(split).observe(h,{childList:true});
      });
    })();
    </script>
  </div>
</section>

<section class="sc-story" data-scene="0" aria-label="פרקי הסיפור">
  <div class="sc-col">
    <span class="sc-prog" aria-hidden="true"><i></i></span>""" + _chapters() + """
  </div>
  <div class="sc-stage" aria-hidden="true">
    <div class="sc-bg"></div>
    """ + _stage() + """
    <svg class="sc-line" viewBox="0 0 600 230" preserveAspectRatio="xMidYMid meet"><path d=\"""" + LINES[0] + """\"/></svg>
  </div>
  <script>
  (function(){
    var sec=document.currentScript.parentNode,chs=sec.querySelectorAll('.sc-ch'),scs=sec.querySelectorAll('.sc-scene'),
        path=sec.querySelector('.sc-line path'),bar=sec.querySelector('.sc-prog i'),col=sec.querySelector('.sc-col'),
        L=""" + repr(LINES).replace("'", '"') + """,cur=0;
    function show(i){
      if(i===cur)return;cur=i;sec.setAttribute('data-scene',i);
      for(var k=0;k<chs.length;k++){chs[k].classList.toggle('on',k===i);scs[k].classList.toggle('on',k===i);}
      path.setAttribute('d',L[i]);try{path.style.setProperty('d','path("'+L[i]+'")');}catch(e){}
    }
    if('IntersectionObserver' in window){
      var io=new IntersectionObserver(function(en){
        for(var k=0;k<en.length;k++)if(en[k].isIntersecting)show(+en[k].target.getAttribute('data-i'));
      },{rootMargin:'-48% 0px -48% 0px',threshold:0});
      for(var k=0;k<chs.length;k++)io.observe(chs[k]);
    }
    var tick=false;
    function prog(){tick=false;var r=col.getBoundingClientRect(),h=window.innerHeight,p=(h*.5-r.top)/r.height;
      bar.style.transform='scaleY('+Math.max(0,Math.min(1,p))+')';}
    window.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(prog);}},{passive:true});
    prog();
  })();
  </script>
</section>
"""


CSS = """
/* ── עמוד הסיפור של ברי: סיפור שמתקדם בגלילה ── */
.sc-open,.sc-story{direction:rtl}
body.lang-en .sc-open,body.lang-en .sc-story{direction:ltr}
.sc-wrap{max-width:1600px;margin:0 auto;padding-inline:var(--gutter)}
.sc-open{background:var(--ivory);color:var(--purple);padding:clamp(48px,6vw,110px) 0 clamp(48px,5.5vw,96px)}
.sc-open-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(20px,3vw,60px);align-items:center}
.sc-eyebrow{font-family:var(--sans);font-size:15px;font-weight:600;letter-spacing:.05em;color:var(--purple);margin:0 0 22px}
.sc-title{font-size:clamp(40px,4.2vw,84px);white-space:nowrap;line-height:1.02;letter-spacing:-.035em;margin:0 0 clamp(22px,2.6vw,44px);color:var(--purple)}
.sc-lead2{margin-top:clamp(14px,1.2vw,22px)!important}
.sc-lead{font-family:var(--sans);font-size:clamp(19px,1.6vw,27px);line-height:1.55;margin:0;max-width:30em;color:var(--purple)}
body.lang-en .sc-title{font-size:clamp(36px,3.5vw,70px)}
.sc-figure{margin:clamp(-50px,-2.5vw,-16px) 0;justify-self:end;width:min(46vw,80vh,840px);max-width:none}
.sc-figure img{display:block;width:100%;height:auto;mix-blend-mode:multiply;-webkit-mask-image:radial-gradient(ellipse 53% 53% at 50% 50%,#000 76%,transparent 100%);mask-image:radial-gradient(ellipse 53% 53% at 50% 50%,#000 76%,transparent 100%)}
/* שלוש העדויות, מדורגות (הדוגמה של לירון, 28.12): קו דק עם פס צבע קצר, מילה דקה ומתחתיה מילה מודגשת */
.sc-mems{--step:clamp(28px,5.2vw,96px);display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:clamp(24px,3.6vw,68px);align-items:start;margin-top:clamp(44px,5.5vw,96px);padding-block:clamp(40px,5.4vw,100px) clamp(16px,2vw,36px);border-top:1px solid rgba(53,45,74,.16)}
.sc-mem{--c:#B79B67;position:relative;min-width:0;padding-top:clamp(28px,3.1vw,56px);transition:transform .9s cubic-bezier(.2,.7,.2,1),opacity .8s ease}
.sc-mem.m2{--c:#C68E74;margin-top:var(--step)}
.sc-mem.m3{--c:#AAB19A;margin-top:calc(var(--step) * 2)}
.sc-mem::before{content:"";position:absolute;top:2px;inset-inline:0;height:1px;background:rgba(53,45,74,.24)}
.sc-mem::after{content:"";position:absolute;top:0;inset-inline-start:0;width:20%;height:5px;background:var(--c);transition:width .7s cubic-bezier(.2,.7,.2,1)}
.sc-mem:hover::after{width:100%}
.sc-mem h3{font-size:clamp(38px,4.7vw,86px);font-weight:200;line-height:1.06;letter-spacing:-.045em;margin:0 0 clamp(18px,2vw,36px);color:var(--purple)}
.sc-mem h3 b{display:block;font-weight:500}
body.lang-en .sc-mem h3{font-size:clamp(34px,4vw,74px);font-weight:400;letter-spacing:-.02em}
body.lang-en .sc-mem h3 b{font-weight:700}
.sc-mem p{font-family:var(--sans);font-size:clamp(17px,1.45vw,25px);line-height:1.65;margin:0;color:rgba(53,45,74,.82);max-width:21em;text-wrap:balance}
.sc-mems.fu{opacity:1;transform:none}
.sc-mems.fu .sc-mem{opacity:0;transform:translateY(46px)}
.sc-mems.fu.in .sc-mem{opacity:1;transform:none}
.sc-mems.fu.in .sc-mem.m2{transition-delay:.14s}.sc-mems.fu.in .sc-mem.m3{transition-delay:.28s}
@media(prefers-reduced-motion:reduce){.sc-mems.fu .sc-mem{opacity:1;transform:none;transition:none}}

.sc-story{position:relative;display:grid;grid-template-columns:minmax(0,46fr) minmax(0,54fr);background:var(--ivory);color:var(--purple);--acc:#AAB19A;--ink:#352D4A;--bg:#AAB19A}
.sc-story[data-scene="1"]{--acc:#C68E74;--ink:#F3F0E8;--bg:#352D4A}
.sc-story[data-scene="2"]{--acc:#C68E74;--ink:#352D4A;--bg:#C68E74}
.sc-story[data-scene="3"]{--acc:#B79B67;--ink:#352D4A;--bg:#F3F0E8}
.sc-story[data-scene="4"]{--acc:#B79B67;--ink:#352D4A;--bg:#B79B67}
.sc-story[data-scene="5"]{--acc:#B79B67;--ink:#F3F0E8;--bg:#352D4A}
.sc-col{position:relative;padding-inline:var(--gutter) clamp(28px,4.5vw,84px)}
.sc-prog{position:absolute;inset-inline-end:0;top:0;bottom:0;width:3px;background:#AAB19A}
.sc-prog i{display:block;width:100%;height:100%;background:var(--purple);transform-origin:top;transform:scaleY(0)}
.sc-ch{min-height:82vh;display:flex;align-items:center;padding:8vh 0}
.sc-ch-in{max-width:34em}
.sc-kick{display:inline-block;font-family:var(--sans);font-size:15px;font-weight:700;letter-spacing:.05em;color:var(--purple);padding-bottom:8px;margin-bottom:20px;border-bottom:3px solid var(--acc);transition:border-color .7s ease}
.sc-h{position:relative;font-size:clamp(36px,4vw,76px);line-height:1.05;letter-spacing:-.03em;margin:0 0 clamp(18px,1.8vw,30px);color:var(--purple)}
.sc-h-en{font-family:'Cormorant Garamond',serif!important;font-weight:500!important;letter-spacing:.02em;text-align:end}
body.lang-en .sc-h-en{text-align:start}
.sc-p{font-family:var(--sans);font-size:clamp(18px,1.45vw,24px);line-height:1.65;margin:0;color:var(--purple)}
.sc-p em{font-family:'Cormorant Garamond',serif;font-size:1.25em;font-style:italic}
.sc-ch-in>*{opacity:.001;transform:translateY(26px);transition:opacity .9s ease,transform 1s cubic-bezier(.2,.7,.2,1)}
.sc-ch.on .sc-ch-in>*,.sc-ch.seen .sc-ch-in>*{opacity:1;transform:none}
.sc-ch.on .sc-ch-in>*:nth-child(2){transition-delay:.08s}.sc-ch.on .sc-ch-in>*:nth-child(3){transition-delay:.16s}.sc-ch.on .sc-ch-in>*:nth-child(4){transition-delay:.24s}
.sc-links{display:flex;flex-wrap:wrap;gap:14px;margin-top:clamp(26px,3vw,44px)}
.sc-tok{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}

.sc-stage{position:sticky;top:62px;height:calc(100vh - 62px);align-self:start;overflow:hidden;background:var(--bg);color:var(--ink);transition:background-color .9s ease,color .9s ease}
.sc-story[data-scene="3"] .sc-stage{box-shadow:inset 3px 0 0 #B79B67}
.sc-scene{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:clamp(14px,1.6vw,26px);padding:clamp(28px,4vw,80px);text-align:center;opacity:0;visibility:hidden;transition:opacity .8s ease,visibility 0s linear .8s}
.sc-scene.on{opacity:1;visibility:visible;transition:opacity .9s ease .15s,visibility 0s}
.sc-scene>*{transform:translateY(34px);transition:transform 1.2s cubic-bezier(.2,.7,.2,1) .1s}
.sc-scene.on>*{transform:none}
.sc-num{font-family:'Heebo',sans-serif;font-weight:200;font-size:clamp(120px,min(17vw,34vh),330px);line-height:.86;letter-spacing:-.05em;font-variant-numeric:lining-nums}
.sc-cap{font-family:var(--sans);font-size:clamp(17px,1.4vw,23px);font-weight:600;letter-spacing:.03em}
.sc-quote{font-family:var(--serif);font-weight:200;font-size:clamp(30px,3.2vw,60px);line-height:1.18;letter-spacing:-.025em;max-width:none}
body.lang-en .sc-quote{font-family:'Cormorant Garamond',serif;font-weight:500}
.sc-quote::before{content:"";display:block;width:84px;height:4px;background:#C68E74;margin:0 auto clamp(22px,2.4vw,40px)}
.sc-words{display:flex;flex-direction:column;align-items:flex-start;gap:.06em;font-family:var(--serif);font-weight:200;font-size:clamp(60px,7.6vw,150px);line-height:1;letter-spacing:-.04em}
body.lang-en .sc-words{font-family:'Cormorant Garamond',serif;font-weight:500}
.sc-words span{display:block;transform:translateX(0);transition:transform 1.3s cubic-bezier(.2,.7,.2,1) .2s}
.sc-words span:nth-child(2){margin-inline-start:1.1em;color:#C68E74}
.sc-words span:nth-child(3){margin-inline-start:2.2em;color:#B79B67}
.sc-scene:not(.on) .sc-words span:nth-child(2){transform:translateX(40px)}.sc-scene:not(.on) .sc-words span:nth-child(3){transform:translateX(80px)}
.sc-litb{display:flex;flex-direction:column;align-items:flex-start;font-family:'Cormorant Garamond',serif;font-weight:500;font-size:clamp(30px,min(4.2vw,6.4vh),78px);line-height:1.02;letter-spacing:.01em;text-align:left}
.sc-litb span{display:block;transition:transform 1.1s cubic-bezier(.2,.7,.2,1),opacity .9s ease}
.sc-litb b{font-weight:600;font-size:1.9em;line-height:.8;margin-right:.03em}
.sc-scene:not(.on) .sc-litb span{opacity:0;transform:translateX(-36px)}
.sc-scene.on .sc-litb span:nth-child(2){transition-delay:.14s}.sc-scene.on .sc-litb span:nth-child(3){transition-delay:.28s}.sc-scene.on .sc-litb span:nth-child(4){transition-delay:.42s}
.sc-scene{padding-bottom:calc((100vh - 62px)*.33)}
/* תמונת רקע עדינה של ברי מאחורי הסצנות (תצלום אמיתי, שחור לבן), זזה מעט בין סצנה לסצנה */
.sc-bg{position:absolute;inset:0;background:url(beri-hero-wide.png) 0% 60%/auto 150% no-repeat;mix-blend-mode:multiply;opacity:.34;filter:grayscale(1) contrast(1.08);transition:background-position 2.6s cubic-bezier(.3,.6,.2,1),opacity .9s ease;pointer-events:none}
.sc-story[data-scene="1"] .sc-bg{background-position:9% 60%;opacity:.5}
.sc-story[data-scene="2"] .sc-bg{background-position:18% 60%}
.sc-story[data-scene="3"] .sc-bg{background-position:22% 60%;opacity:.2}
.sc-story[data-scene="4"] .sc-bg{background-position:28% 60%}
.sc-story[data-scene="5"] .sc-bg{opacity:0}
/* סצנת LITB: החתימה האמיתית במקום הקו המצויר */
.sc-line{transition:opacity .6s ease}
.sc-story[data-scene="4"] .sc-line{opacity:0}
.sc-sign{position:absolute;left:0;right:0;bottom:5%;margin:0 auto;height:25%;width:auto;display:block}
.sc-scene.s5{padding:0;justify-content:flex-end}
.sc-photo{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 6%;transform:scale(1.06)!important;transition:transform 2.4s cubic-bezier(.2,.7,.2,1)!important}
.sc-scene.on .sc-photo{transform:none!important}
.sc-photo,.sc-tok-photo img{filter:grayscale(1) contrast(1.06) brightness(1.03)}
.sc-veil{position:absolute;inset:auto 0 0 0;height:52%;background:linear-gradient(to top,#352D4A 8%,rgba(53,45,74,0));transform:none!important}
.sc-scene.s5 .sc-living{position:absolute;z-index:2;inset-inline:0;bottom:clamp(22px,4.5vh,54px);margin:0;text-align:center}
.sc-story[data-scene="5"] .sc-line{opacity:0}
.sc-scene.s5 .sc-veil{background:linear-gradient(to top,#352D4A 0%,rgba(53,45,74,.92) 16%,rgba(53,45,74,0) 42%)!important}
.sc-living small{display:block;font-family:var(--sans);font-size:.3em;font-weight:500;letter-spacing:.14em;margin-top:.5em}
.sc-living{font-family:var(--serif);font-weight:200;font-size:clamp(30px,3vw,58px);line-height:1.05;letter-spacing:-.03em}
body.lang-en .sc-living{font-family:'Cormorant Garamond',serif;font-weight:500}
.sc-line{position:absolute;inset-inline:6%;bottom:5%;width:88%;height:auto;max-height:26%;pointer-events:none;overflow:visible}
body.lang-en .sc-line{transform:scaleX(-1)}
.sc-line path{fill:none;stroke:var(--ink);stroke-width:2.2;stroke-linecap:round;transition:d 1.3s cubic-bezier(.4,0,.2,1),stroke .9s ease}

@media(max-width:900px){
.sc-open-grid{grid-template-columns:1fr}
.sc-figure{order:-1;width:100%;max-width:320px;justify-self:start;margin:0}
.sc-title{font-size:clamp(28px,8.6vw,52px)}
body.lang-en .sc-title{font-size:clamp(30px,9vw,50px);white-space:normal}
.sc-mems{display:block;border-top:0;padding-block:0 8px}
.sc-mem,.sc-mem.m2,.sc-mem.m3{margin-top:0;padding-top:26px}
.sc-mem+.sc-mem{margin-top:44px!important}
.sc-mem.m2{margin-inline-start:7vw}.sc-mem.m3{margin-inline-start:14vw}
.sc-mem h3,body.lang-en .sc-mem h3{font-size:clamp(36px,11vw,54px);margin-bottom:14px}
.sc-story{display:block}
.sc-stage,.sc-prog{display:none}
.sc-col{padding-inline:var(--gutter)}
.sc-ch{min-height:0;display:block;padding:44px 0;border-top:3px solid #AAB19A}
.sc-ch:nth-child(3n){border-top-color:#C68E74}.sc-ch:nth-child(3n+1){border-top-color:#B79B67}
.sc-ch-in>*{opacity:1;transform:none}
.sc-tok{position:static;width:auto;height:auto;overflow:visible;clip:auto;white-space:normal;display:block;margin-bottom:18px}
.sc-tok-num{font-family:'Heebo',sans-serif;font-weight:200;font-size:96px;line-height:.9;letter-spacing:-.05em;color:var(--purple)}
.sc-tok-photo img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover;object-position:50% 15%}
.sc-tok-quote{font-family:var(--serif);font-weight:300;font-size:27px;line-height:1.2;color:#C68E74}
.sc-h{font-size:36px}
}
@media(prefers-reduced-motion:reduce){
.sc-ch-in>*,.sc-scene>*,.sc-words span,.sc-litb span{opacity:1!important;transform:none!important;transition:none!important}
.sc-scene,.sc-stage,.sc-line path{transition:none!important}
}
"""


# ── סיום עמוד הסיפור: הציטוט כפתק שקט שנכתב אות אחרי אות (27.12, לירון: "כמו משהו שנראה מוקלד ולא כזה גדול") ──
QUOTE_CSS = """
body.page-story .quote{background:var(--ivory);border:0;border-top:1px solid rgba(53,45,74,.18);padding:clamp(56px,6vw,110px) 0 clamp(64px,7vw,120px);text-align:start}
body.page-story .quote .wrap{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:clamp(18px,2.4vw,44px);align-items:start;max-width:1100px}
body.page-story .quote-mark{grid-row:1 / span 2;color:#C68E74;font-size:clamp(64px,6vw,104px);line-height:.72;height:auto;padding-top:.08em}
body.page-story .quote blockquote{grid-column:2;margin:0;max-width:none;color:var(--purple);font-family:var(--serif);font-weight:300;font-size:clamp(21px,1.9vw,31px);line-height:1.65;letter-spacing:0;white-space:pre-line;text-align:start}
body.lang-en.page-story .quote blockquote{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:clamp(23px,2.1vw,35px);line-height:1.5}
body.page-story .quote cite{grid-column:2;margin-top:clamp(18px,1.8vw,28px);color:rgba(53,45,74,.66);font-size:15px;letter-spacing:.04em;text-align:start;opacity:0;transition:opacity .8s ease}
body.page-story .quote.typed cite{opacity:1}
body.page-story .quote .q-caret{display:inline-block;width:2px;height:1.05em;margin-inline-start:3px;background:#C68E74;vertical-align:-.16em;animation:qblink 1s steps(1) infinite}
body.page-story .quote.typed .q-caret{animation-iteration-count:4;animation-fill-mode:forwards;opacity:0}
@keyframes qblink{0%{opacity:1}50%{opacity:0}100%{opacity:1}}
@media(max-width:700px){
body.page-story .quote .wrap{grid-template-columns:1fr}
body.page-story .quote-mark{grid-row:auto;font-size:60px;line-height:.6;height:30px}
body.page-story .quote blockquote,body.page-story .quote cite{grid-column:1}
body.page-story .quote blockquote{font-size:19.5px;line-height:1.6;margin-top:10px}
}
@media(prefers-reduced-motion:reduce){body.page-story .quote cite{opacity:1}}
"""
QUOTE_JS = """<script>
(function(){
  var sec=document.querySelector('body.page-story .quote');if(!sec)return;
  var bq=sec.querySelector('blockquote');if(!bq)return;
  var still=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;
  if(still||!('IntersectionObserver' in window)){sec.classList.add('typed');return;}
  var started=false;
  function type(){
    if(started)return;started=true;
    var full=bq.textContent,i=0,shown='';
    bq.style.minHeight=bq.offsetHeight+'px';
    var caret=document.createElement('span');caret.className='q-caret';
    bq.textContent='';bq.appendChild(caret);
    function done(){sec.classList.add('typed');bq.style.minHeight='';}
    function step(){
      if(bq.firstChild!==caret&&bq.textContent!==shown){done();return;}   /* the text was replaced (language switch): leave it as it is */
      if(i>=full.length){done();return;}
      var ch=full.charAt(i++);shown+=ch;
      bq.textContent=shown;bq.appendChild(caret);
      setTimeout(step,ch==='\\n'?420:(ch==='.'||ch===',')?170:34);
    }
    setTimeout(step,350);
  }
  var io=new IntersectionObserver(function(en){for(var k=0;k<en.length;k++)if(en[k].isIntersecting){type();io.disconnect();}},{threshold:.5});
  io.observe(bq);
})();
</script>
"""


def apply(doc):
    """Replace the old story section with the scroll-driven one."""
    a = doc.index('<section class="story" id="top">')
    b = doc.index("</section>", a) + len("</section>")
    doc = doc[:a] + main_html() + doc[b:]
    old = '[".story-row:nth-child(5) p","row5Text","html"]'
    assert old in doc
    doc = doc.replace(old, old + ',[".sc-p5","row5Text","html"],[".sc-quote-a","storyQuote","html"],[".sc-quote-b","storyQuote","html"],[".sc-portrait","storyAlt","alt"]', 1)
    k = doc.rindex("</body>")
    doc = doc[:k] + QUOTE_JS + doc[k:]
    return doc.replace("</style>", SC.CSS + CSS + QUOTE_CSS + "</style>", 1)
