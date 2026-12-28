# -*- coding: utf-8 -*-
"""
סיפורי העשייה כמגזין (impact-v3.html#stories), 28.12.2026, לפי ההנחיה של לירון.

מחליף את הבאנר המתחלף ואת מנגנון הבחירה (סיפור נבחר + רשימה) בקומפוזיציה מגזינית א־סימטרית:
סיפור מוביל גדול ולצידו סיפורים בגדלים משתנים. לחיצה על סיפור פותחת חלונית רחבה עם התוכן המלא והנתונים.

הסיפורים עצמם (טקסט, נתונים, תמונות, קרדיטים) נשארים בקובץ impact_library.py, ברשימה STORIES, בלי שינוי.
איך מוסיפים סיפור: שורת S(...) אחת שם + התמונה ב-photos/. המיקום בעמוד נקבע לבד (ראו _arrange).
הראשון ברשימה הוא הסיפור המוביל.

התקציר שמתחת לכותרת: ברירת המחדל היא המשפט הראשון של התיאור. ב-TEASER אפשר לבחור משפט אחר מתוך אותו תיאור
(מילה במילה, בלי לנסח מחדש), כדי שהתקציר ידבר על האנשים ולא על המבנה של הארגון.

הכללים של לירון שנשמרים: התמונות בשלמותן (המסגרת ביחס של התמונה) · בלי מספור · בלי סינון לפי תחומים ·
בלי מסגרות צבעוניות, כרטיסים וצללים.
"""
import json
import os

import impact_library

# משפט מתוך התיאור הקיים של הסיפור (עברית, אנגלית). מי שלא מופיע כאן מקבל את המשפט הראשון של התיאור.
TEASER = {
    "neurim": ("בכלבייה בני נוער לומדים לטפל, לאמן ולהוביל כלבים נטושים, ותוך כדי כך מפתחים אחריות, ביטחון עצמי ומיומנויות חיים.",
               "In the kennel, teenagers learn to care for, train and lead abandoned dogs, building responsibility, self-confidence and life skills along the way."),
    "nevet": ("ארוחות בוקר מזינות מדי יום לתלמידים מאוכלוסיות מוחלשות.",
              "Nutritious breakfasts every day for students from disadvantaged populations."),
    "migrash": ("בירושלים משתלבים צעירים וצעירות בסיכון, בגילי 18 עד 26, בקבוצות כדורגל שיקומיות, ולאחרונה נפתחה גם קבוצה לצעירות.",
                "In Jerusalem, at-risk young men and women aged 18 to 26 join rehabilitative football teams, and a team for young women has recently opened."),
    "jesta": ("ג׳סטה מסייעת בשיפור איכות ורמת החיים של אוכלוסיות מוחלשות בגיל השלישי.",
              "Jesta helps improve the quality and standard of life of disadvantaged older people."),
}

CSS = """<style>
.mg{--g:clamp(18px,2.2vw,40px);color:var(--purple)}
.mg button{appearance:none;-webkit-appearance:none;background:none;border:0;border-radius:0;padding:0;margin:0;font:inherit;color:inherit;text-align:start;cursor:pointer}
.mg [hidden]{display:none!important}
#im .mg-head{margin-bottom:clamp(16px,1.8vw,32px)}
#im .mg-head h2{font-size:clamp(36px,5.2vw,104px);line-height:1;color:var(--purple);max-width:7em}
#im .mg-head p{font-family:var(--sans);font-size:clamp(18px,1.7vw,30px);line-height:1.5;margin-top:clamp(10px,1.1vw,20px)!important;max-width:30em}
.mg-pen{display:block;width:min(100%,620px);height:clamp(28px,3vw,52px);margin-top:clamp(8px,.9vw,16px);overflow:visible;transform:scaleX(-1)}
body.lang-en .mg-pen{transform:none}
.mg-pen path{fill:none;stroke:#B79B67;stroke-width:1.4;stroke-linecap:round;vector-effect:non-scaling-stroke}
#im .mg-grid{display:flex;flex-wrap:wrap;column-gap:var(--g);row-gap:clamp(40px,4.6vw,84px);align-items:flex-start;list-style:none;margin:0;padding:0}
.mg-it{min-width:0;flex:0 0 auto;width:calc((100% - var(--g)) * var(--f,1))}
.mg-card{display:block!important;width:100%}
.mg-ph{display:block;overflow:hidden;width:var(--w,100%);aspect-ratio:var(--ar)}
.mg-ph img{display:block;width:100%;height:100%;object-fit:cover;transition:transform 1.3s cubic-bezier(.2,.7,.2,1)}
.mg-card:hover .mg-ph img,.mg-card:focus-visible .mg-ph img{transform:scale(1.035)}
.mg-org{display:block;font-family:var(--sans);font-size:clamp(13px,1vw,16px);font-weight:700;letter-spacing:.04em;line-height:1.35;margin-top:clamp(14px,1.5vw,26px)}
.mg-t{display:block;font-family:var(--serif);font-weight:300;letter-spacing:-.03em;font-size:clamp(25px,2.5vw,46px);line-height:1.12;margin-top:6px}
body.lang-en .mg-t{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
.mg-t>span{background:linear-gradient(#C68E74,#C68E74) no-repeat 100% 100%/0 2px;transition:background-size .6s cubic-bezier(.2,.7,.2,1);padding-bottom:.06em}
body.lang-en .mg-t>span{background-position:0 100%}
.mg-card:hover .mg-t>span,.mg-card:focus-visible .mg-t>span{background-size:100% 2px}
.mg-x{display:block;font-family:var(--sans);font-size:clamp(15px,1.15vw,19px);line-height:1.6;margin-top:clamp(8px,.9vw,14px);max-width:29em}
.mg-go{display:inline-flex;align-items:center;gap:10px;margin-top:clamp(12px,1.2vw,20px);font-family:var(--sans);font-weight:600;font-size:clamp(14px,1.05vw,17px);padding-bottom:4px;border-bottom:1px solid var(--purple);transition:gap .35s ease}
.mg-card:hover .mg-go,.mg-card:focus-visible .mg-go{gap:18px}
.mg-go svg{width:17px;height:auto;fill:none;stroke:currentColor;stroke-width:1.6}
body.lang-en .mg-go svg{transform:scaleX(-1)}
.mg-card:focus-visible,.mg-d button:focus-visible{outline:3px solid #C68E74;outline-offset:6px}
/* נתון ההשפעה בתצוגה הראשית (אותו נתון מאומת שמופיע בחלונית) */
.mg-st{display:flex;align-items:flex-end;flex-wrap:wrap;gap:4px 14px;margin-top:clamp(12px,1.3vw,22px)}
.mg-n{position:relative;z-index:0;font-family:'Heebo',sans-serif;font-weight:200;font-size:clamp(38px,3.3vw,60px);line-height:.86;letter-spacing:-.05em;direction:ltr;white-space:nowrap;padding:0 .04em .06em}
.mg-n::after{content:"";position:absolute;z-index:-1;inset-inline:0;bottom:.08em;height:.13em;background:#C68E74}
.mg-cp{font-family:var(--sans);font-size:clamp(14px,1.05vw,17px);font-weight:500;line-height:1.3;max-width:12em;padding-bottom:.25em}
.mg-cw{display:block;min-width:0}
.mg-cw .mg-cp{display:block}
.mg-sc,.mg-d-scope{display:block;font-family:var(--sans);font-size:clamp(12px,.85vw,14px);font-weight:700;letter-spacing:.04em;line-height:1.3;margin-bottom:3px}
.mg-d-capw{display:block;min-width:0}
.mg-d-capw .mg-d-cap{display:block}
#im .mg-note{font-family:var(--sans);font-size:clamp(13px,.95vw,15px);line-height:1.5;margin-top:clamp(28px,3vw,52px)!important;padding-top:clamp(12px,1.2vw,18px);border-top:1px solid #B79B67}
/* הסיפור המוביל: שורה משלו עם הסיפור הצדדי, גדול בבירור מכל השאר */
.mg-side{align-self:flex-end}
.mg-lead.mg-p .mg-card{display:grid!important;grid-template-columns:minmax(0,5.5fr) minmax(0,4.5fr);column-gap:var(--g);align-items:end}
.mg-lead .mg-t{font-size:clamp(36px,4.6vw,88px);line-height:1.04;margin-top:10px}
.mg-lead .mg-x{font-size:clamp(17px,1.35vw,23px);line-height:1.65}
.mg-lead.mg-p .mg-org{margin-top:0}
.mg-lead .mg-st{gap:6px 20px;margin-top:clamp(18px,2vw,36px)}
.mg-lead .mg-n{font-size:clamp(64px,6.4vw,124px)}
.mg-lead .mg-cp{font-size:clamp(17px,1.4vw,24px);max-width:10em}
/* שאר הסיפורים: זוגות בשורה, הרוחב לפי יחס התמונה כך שהתמונות באותו גובה. כותרת בגודל אחיד */
.mg-it:not(.mg-lead) .mg-t{font-size:clamp(23px,2.05vw,37px)}
.mg-it:not(.mg-lead) .mg-x{font-size:clamp(15px,1.05vw,17px);line-height:1.55}
/* הופעה בגלילה */
.mg.mg-anim .mg-it{opacity:0;transform:translateY(14px);transition:opacity .4s ease-out,transform .4s cubic-bezier(.2,.7,.2,1)}
.mg.mg-anim .mg-it .mg-ph img{transform:scale(1.025);transition-duration:.5s}
.mg.mg-anim .mg-it.on{opacity:1;transform:none}
.mg.mg-anim .mg-it.on .mg-ph img{transform:none}
.mg.mg-anim .mg-it.on .mg-card:hover .mg-ph img{transform:scale(1.035)}
.mg.mg-anim .mg-pen{clip-path:inset(-40% 100% -40% 0);transition:clip-path .7s cubic-bezier(.6,0,.2,1)}
.mg.mg-anim .mg-head.on .mg-pen{clip-path:inset(-40% 0 -40% 0)}
/* החלונית */
html:has(.mg-dlg[open]){overflow:hidden}
.mg-dlg{border:0;padding:0;margin:auto;background:#F3F0E8;color:#352D4A;width:min(1320px,94vw);max-width:none;max-height:92vh;overflow:auto;overscroll-behavior:contain}
.mg-dlg::backdrop{background:rgba(53,45,74,.88)}
.mg-dlg[open]{animation:mgIn .55s cubic-bezier(.2,.7,.2,1) both}
.mg-dlg[open]::backdrop{animation:mgFade .45s ease both}
@keyframes mgIn{from{opacity:0;transform:translateY(26px)}to{opacity:1;transform:none}}
@keyframes mgFade{from{opacity:0}to{opacity:1}}
.mg-d{position:relative;display:grid;align-items:center}
.mg-d.mg-port{grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr)}
.mg-d.mg-land{grid-template-columns:minmax(0,1.2fr) minmax(0,1fr)}
#im .mg-d-ph{position:relative;margin:0;align-self:stretch;display:flex;align-items:center;background:#352D4A}
.mg-d-ph img{display:block;width:100%;height:auto}
.mg-d-credit{position:absolute;bottom:12px;inset-inline-start:12px;font-family:var(--sans);font-size:12px;line-height:1.3;color:#F3F0E8;background:rgba(53,45,74,.74);padding:3px 9px}
.mg-d-body{padding:clamp(34px,4vw,76px) clamp(26px,4vw,80px) clamp(30px,3.4vw,60px);min-width:0}
#im .mg-d-org{font-family:var(--sans);font-size:clamp(15px,1.2vw,20px);font-weight:700;letter-spacing:.03em;display:flex;align-items:center;gap:14px}
.mg-d-org::before{content:"";width:44px;height:2px;background:#C68E74;flex:none}
#im .mg-d-title{font-size:clamp(32px,3.6vw,68px);line-height:1.06;color:#352D4A;margin-top:clamp(10px,1vw,18px)!important}
#im .mg-d-text{font-family:var(--sans);font-size:clamp(17px,1.3vw,22px);line-height:1.7;margin-top:clamp(16px,1.6vw,28px)!important;max-width:32em}
.mg-d-stat{display:flex;align-items:flex-end;flex-wrap:wrap;gap:8px clamp(16px,2vw,36px);margin-top:clamp(26px,3vw,54px)}
.mg-d-num{position:relative;z-index:0;font-family:'Heebo',sans-serif;font-weight:200;font-size:clamp(66px,6.4vw,128px);line-height:.84;letter-spacing:-.06em;direction:ltr;white-space:nowrap;padding:0 .04em .06em}
.mg-d-num::after{content:"";position:absolute;z-index:-1;inset-inline:0;bottom:.08em;height:.14em;background:#C68E74}
.mg-d-cap{font-family:var(--sans);font-size:clamp(17px,1.45vw,25px);font-weight:500;line-height:1.3;max-width:11em;padding-bottom:.3em}
#im .mg-d-more{font-family:var(--sans);font-size:clamp(15px,1.15vw,19px);font-weight:500;line-height:1.55;margin-top:clamp(16px,1.6vw,28px)!important;padding-top:clamp(12px,1.2vw,20px);border-top:1px solid #352D4A;max-width:36em}
#im .mg-d-src{font-family:var(--sans);font-size:clamp(13px,.95vw,15px);line-height:1.4;margin-top:12px!important}
.mg-d-nav{display:flex;justify-content:space-between;gap:20px;margin-top:clamp(28px,3.2vw,56px);padding-top:clamp(14px,1.4vw,22px);border-top:1px solid #352D4A}
.mg-d-nav button{display:inline-flex!important;align-items:center;gap:10px;font-family:var(--sans)!important;font-weight:600!important;font-size:clamp(15px,1.1vw,18px)!important;padding:6px 0!important;transition:gap .3s ease}
.mg-d-nav button:hover{gap:18px}
.mg-d-nav svg{width:17px;height:auto;fill:none;stroke:currentColor;stroke-width:1.6}
.mg-prev svg{transform:scaleX(-1)}
body.lang-en .mg-prev svg{transform:none}
body.lang-en .mg-next svg{transform:scaleX(-1)}
.mg-close{position:absolute!important;top:0;inset-inline-end:0;z-index:3;width:54px;height:54px;display:grid!important;place-items:center;background:#F3F0E8!important;font-family:'Heebo',sans-serif!important;font-weight:200!important;font-size:38px!important;line-height:1!important;transition:background .3s ease,color .3s ease}
.mg-close:hover{background:#352D4A!important;color:#F3F0E8!important}
.mg-d.mg-swap .mg-d-body>*{animation:mgIn .5s cubic-bezier(.2,.7,.2,1) both}
.mg-d.mg-swap .mg-d-ph img{animation:mgFade .7s ease both}
@media(max-width:900px){
#im .mg-grid{display:block}
.mg-it{width:auto}
.mg-it+.mg-it{margin-top:clamp(40px,11vw,60px)!important}
.mg-lead.mg-p .mg-card{display:block!important}
.mg-lead.mg-p .mg-org{margin-top:16px}
.mg-it.mg-p{--w:82%}
.mg-it.mg-p:nth-child(even) .mg-ph{margin-inline-start:auto}
.mg-lead.mg-p{--w:100%}
.mg-dlg{width:100vw;max-height:100dvh;height:100dvh}
.mg-d.mg-port,.mg-d.mg-land{display:block}
.mg-d-ph img{max-height:62vh;object-fit:contain}
.mg-d-nav{padding-bottom:10px}
}
@media(prefers-reduced-motion:reduce){.mg *,.mg *::before,.mg-dlg,.mg-dlg *,.mg-dlg::backdrop{animation:none!important;transition:none!important}}
</style>
"""

JS = """<script>(function(){
var root=document.getElementById('mg');if(!root)return;
var D=__DATA__,dlg=document.getElementById('mg-dlg'),box=dlg.querySelector('.mg-d'),img=dlg.querySelector('.mg-d-ph img'),
    cards=[].slice.call(root.querySelectorAll('.mg-card')),cur=0,last=null,calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
function L(){return document.body.classList.contains('lang-en')?1:0}
function put(sel,txt){var e=dlg.querySelector(sel);e.textContent=txt||'';e.hidden=!txt}
function paint(swap){var l=L(),s=D[cur];
  box.className='mg-d '+(s.ar<1?'mg-port':'mg-land');
  if(img.getAttribute('src')!==s.photo)img.setAttribute('src',s.photo);
  img.style.aspectRatio=s.ar;img.alt=(l?'Photograph from the work of ':'תצלום מפעילות ')+s.org[l];
  put('.mg-d-credit',s.credit?s.credit[l]:'');put('.mg-d-org',s.org[l]);put('.mg-d-title',s.title[l]);put('.mg-d-text',s.text[l]);
  put('.mg-d-num',s.num);put('.mg-d-scope',s.num&&s.scope?s.scope[l]:'');put('.mg-d-cap',s.num?s.cap[l]:'');dlg.querySelector('.mg-d-stat').hidden=!s.num;
  put('.mg-d-more',s.more?s.more[l]:'');put('.mg-d-src',s.src?s.src[l]:'');
  dlg.querySelector('.mg-close').setAttribute('aria-label',l?'Close':'סגירה');
  if(swap&&!calm){void box.offsetWidth;box.classList.add('mg-swap')}
}
function open(i,btn){cur=i;last=btn;paint(false);if(dlg.showModal){if(!dlg.open)dlg.showModal()}else dlg.setAttribute('open','');dlg.scrollTop=0}
function shut(){if(dlg.close)dlg.close();else dlg.removeAttribute('open')}
cards.forEach(function(b){b.addEventListener('click',function(){open(+b.getAttribute('data-i'),b)})});
dlg.querySelector('.mg-close').addEventListener('click',shut);
dlg.addEventListener('click',function(e){if(e.target===dlg)shut()});
dlg.addEventListener('close',function(){if(last)last.focus({preventScroll:true})});
function step(n){cur=(cur+n+D.length)%D.length;last=cards[cur]||last;paint(true);dlg.scrollTop=0}
dlg.querySelector('.mg-prev').addEventListener('click',function(){step(-1)});
dlg.querySelector('.mg-next').addEventListener('click',function(){step(1)});
var hm=(location.hash||'').match(/^#story-([\\w-]+)$/);
if(hm)D.forEach(function(s,i){if(s.id===hm[1]){var b=root.querySelector('.mg-card[data-i="'+i+'"]');if(b)b.scrollIntoView({block:'center'});open(i,b)}});
new MutationObserver(function(){if(dlg.open)paint(false)}).observe(document.body,{attributes:true,attributeFilter:['class']});
if(calm||!('IntersectionObserver' in window))return;
root.classList.add('mg-anim');
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:0,rootMargin:'0px 0px 25% 0px'});
[].forEach.call(root.querySelectorAll('.mg-it,.mg-head'),function(el){io.observe(el)});
})();</script>
"""


def _teaser(s):
    if s.get("teaser"):
        return s["teaser"]
    if "teaser" not in s and s["id"] in TEASER:
        return TEASER[s["id"]]
    out = []
    for t in s["text"]:
        first = t.split(". ")[0]
        out.append(first if first.endswith(".") else first + ".")
    return tuple(out)


def _cap(T, s):
    """הכיתוב שליד המספר. כשהמספר מתאר את היקף הפעילות של הארגון כולו (ולא את הפרויקט שהקרן תמכה בו), מופיעה מעליו תווית."""
    cap = T("span", s["cap"][0], s["cap"][1], "mg-cp")
    if not s.get("scope"):
        return cap
    return '<span class="mg-cw">' + T("span", s["scope"][0], s["scope"][1], "mg-sc") + cap + "</span>"


def _arrange(stories):
    """הראשון מוביל, ולצידו סיפור צדדי (עדיף תמונה לאורך). השאר בזוגות, שורה לזוג:
    הרוחב של כל אחד בזוג הוא החלק היחסי של יחס התמונה שלו, כך ששתי התמונות יוצאות בדיוק באותו גובה.
    מחזיר [(סיפור, מחלקה, חלק מרוחב השורה)]."""
    rest = list(stories[1:])
    if not rest:
        return [(stories[0], "mg-lead", 1)]
    out = [(stories[0], "mg-lead", .76)]
    side = next((s for s in rest if s["ar"] < 1), rest[0])
    rest.remove(side)
    out.append((side, "mg-side", .24))
    while rest:
        pair, rest = rest[:2], rest[2:]
        if len(pair) == 1:
            out.append((pair[0], "mg-row", .58))
            break
        f = pair[0]["ar"] / (pair[0]["ar"] + pair[1]["ar"])
        if not .34 <= f <= .66:          # יחסים קיצוניים: מגבילים את הרוחב, והגבהים כבר לא זהים
            f = max(.34, min(.66, f))
        out += [(pair[0], "mg-row", f), (pair[1], "mg-row", 1 - f)]
    return out


def build(g):
    T, ARROW, PEN, esc = g["T"], g["ARROW"], g["_PEN_SVG"], g["esc"]
    site = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    stories = impact_library.STORIES
    for s in stories:
        assert s["photo"] and os.path.exists(os.path.join(site, s["photo"])), "סיפור בלי תמונה לא נכנס: " + s["id"]
    placed = _arrange(stories)

    lis = ""
    for i, (s, cls, f) in enumerate(placed):
        tz = _teaser(s)
        w = 900 if f >= .5 else 600
        lis += ('<li class="mg-it %s %s" style="--ar:%.4f;--f:%.4f"><button type="button" class="mg-card" data-i="%d" aria-haspopup="dialog">'
                '<span class="mg-ph"><img src="%s" alt="%s" width="%d" height="%d"%s decoding="async"></span>'
                '<span class="mg-tx">%s<span class="mg-t">%s</span>%s%s<span class="mg-go">%s%s</span></span></button></li>\n'
                % (cls, "mg-p" if s["ar"] < 1 else "mg-l", s["ar"], f, i, s["photo"], esc("תצלום מפעילות " + s["org"][0]), w, round(w / s["ar"]),
                   "" if i == 0 else ' loading="lazy"',
                   T("span", s["org"][0], s["org"][1], "mg-org"), T("span", s["title"][0], s["title"][1]), T("span", tz[0], tz[1], "mg-x"),
                   ('<span class="mg-st"><span class="mg-n">%s</span>%s</span>' % (s["num"], _cap(T, s))) if s["num"] else "",
                   T("span", "לסיפור המלא", "Read the full story"), ARROW))

    data = [{k: (list(v) if isinstance(v, tuple) else v) for k, v in s.items() if k in ("id", "org", "title", "text", "num", "cap", "photo", "ar", "more", "credit", "src", "scope")}
            for s, _, _ in placed]
    js = JS.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    dialog = ('<dialog class="mg-dlg" id="mg-dlg" aria-labelledby="mg-d-title"><div class="mg-d">'
              '<button type="button" class="mg-close" aria-label="סגירה">×</button>'
              '<figure class="mg-d-ph"><img src="" alt="" decoding="async"><figcaption class="mg-d-credit" hidden></figcaption></figure>'
              '<div class="mg-d-body"><p class="mg-d-org"></p><h3 class="mg-d-title" id="mg-d-title"></h3><p class="mg-d-text"></p>'
              '<div class="mg-d-stat"><strong class="mg-d-num"></strong><span class="mg-d-capw"><span class="mg-d-scope" hidden></span><span class="mg-d-cap"></span></span></div>'
              '<p class="mg-d-more" hidden></p><p class="mg-d-src" hidden></p>'
              '<div class="mg-d-nav"><button type="button" class="mg-prev">' + ARROW + T("span", "הסיפור הקודם", "Previous story") + '</button>'
              '<button type="button" class="mg-next">' + T("span", "הסיפור הבא", "Next story") + ARROW + '</button></div>'
              '</div></div></dialog>')
    return ("\n  " + CSS + '<div class="mg" id="mg">\n'
            + '  <div class="mg-head">' + T("h2", "השפעה שפוגשת אנשים", "Impact that reaches people")
            + T("p", "סיפורים מתוך פעילות הארגונים שהקרן תומכת בהם.", "Stories from the work of the organizations the foundation supports.")
            + PEN % "mg-pen" + '</div>\n'
            + '  <ul class="mg-grid">\n' + lis + '  </ul>\n'
            + '  ' + dialog + '\n</div>\n' + js)


def install(g):
    """מחליף את כל תוכן המקטע #stories (הבאנר המתחלף והספרייה הקודמת) במגזין. שאר העמוד לא משתנה."""
    prev = g["PAGES"]["impact-v3.html"]
    OPEN = '<section class="im-stories" id="stories">'

    def page_impact_magazine(name="impact-v3.html"):
        html, he, en, cur = prev(name)
        a = html.index(OPEN) + len(OPEN)
        b = html.index("</section>", html.index('class="sl-note"', a))
        return html[:a] + build(g) + html[b:], he, en, cur

    g["PAGES"]["impact-v3.html"] = page_impact_magazine
