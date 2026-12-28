# -*- coding: utf-8 -*-
"""
ספריית סיפורי ההשפעה בעמוד impact-v3.html#stories (28.12.2026, לפי ההנחיות של לירון).

סיפור נבחר לכל רוחב העמוד (תמונה גדולה ולצידה הטקסט), מתחתיו שורת הסיפורים, ועד שישה סיפורים ברשימה עם "עוד סיפורים".
בלי חלוקה לפי נושאים (לירון, 28.12: "פשוט להציג את סיפורי העשייה"). התחום של כל סיפור נשאר בנתונים וקובע רק את צבע ההדגשה.
הבאנר המתחלף שמעל נשאר כמו שהוא. בלי מספור (לירון, 28.12).

התמונות מוצגות תמיד בשלמותן, בלי חיתוך (לירון, 28.12): המסגרת מקבלת את היחס של התמונה עצמה.

הכללים של לירון לסיפור בספרייה (28.12):
  1. רק פעילות שהארגון שלח עליה תמונה ואישר שימוש בה (שאלון סיכום 2026, העמודה "אישור שימוש בתמונות").
  2. אין חלוקה לפי תחומים בתצוגה. סיפור בלי שיוך ברור לתחום נכנס רק באישור שלה.
  מוצג רק חלק מהסיפורים של הקרן, וזה בסדר.

מ-28.12 התצוגה עצמה (מגזין + חלונית) נמצאת ב-impact_magazine.py; כאן נשארים הסיפורים (STORIES). התקציר שמתחת לכותרת: TEASER בקובץ ההוא.

איך מוסיפים סיפור: שורת S(...) אחת ב-STORIES, והתמונה בתיקייה photos/. אין צורך לגעת בעיצוב או בקוד.
    S(מזהה, תחומים, ארגון, כותרת, תיאור, מספר, מה המספר אומר, תמונה, יחס רוחב לגובה של התמונה, עוד נתונים, קרדיט צילום)
    כל טקסט הוא זוג (עברית, אנגלית). תחומים: ["edu"], ["war"] או שניהם. מספר / עוד נתונים / קרדיט: None כשאין.

מקור התוכן: תשובות הארגונים בשאלון סיכום 2026 (הגיליון "תשובות שאלון סיכום 2026"). המספר = "מוטבים השנה בפרויקט" כפי שהארגון דיווח.
התמונות: C:/dev/berelovitz-map-calm/assets/photos/all (רק מי שאישר), הועתקו ל-photos/lib-*.jpg.
השיוך לתחומים לפי מה שהארגון עצמו סימן בשאלון (נושא: חינוך / השפעות המלחמה, אוכלוסייה: נפגעי מלחמה).
מגרש ביתי וג׳סטה נכנסו באישור לירון (28.12) בלי שיוך לתחום (תחומים = []). לא נכנסו: בית השם (התמונות הגיעו ריקות) · עתיד פלוס (אין אישורי פרסום לכולם).
"""
import json

PAGE_SIZE = 6
SRC = ("לפי דיווח הארגון בשאלון סיכום 2026", "As reported by the organization in the 2026 year-end survey")

# תווית למספר שמתאר את היקף הפעילות של הארגון כולו, ולא את תוצאות המענק של הקרן (בלי התווית: המספר הוא של הפרויקט שהקרן תמכה בו)
ORG_SCOPE = ("היקף פעילות הארגון", "The organization's overall activity")
# 28.12 (לירון, ליטוש סופי): הבחנה ברורה בכל סיפור. מספר בלי scope מקבל את התווית הזו: הוא של הפעילות שהקרן תמכה בה (המוטבים בפרויקט, לפי דיווח הארגון).
PROJECT_SCOPE = ("הפעילות הנתמכת על ידי הקרן", "Activity supported by the foundation")


def S(_id, focus, org, title, text, num, cap, photo, ar, more=None, credit=None, src=SRC, scope=None):
    return {"id": _id, "focus": focus, "org": org, "title": title, "text": text, "num": num, "cap": cap,
            "photo": photo, "ar": ar, "more": more, "credit": credit, "src": src, "scope": scope}


STORIES = [
    S("neurim", ["edu"], ("כפר הנוער הדסה נעורים", "Hadassah Neurim Youth Village"), ("הכלבייה השיקומית", "The rehabilitation kennel"),
      ("כפר חינוכי הכולל פנימייה, תיכון ומשק חקלאי. בכלבייה בני נוער לומדים לטפל, לאמן ולהוביל כלבים נטושים, ותוך כדי כך מפתחים אחריות, ביטחון עצמי ומיומנויות חיים.",
       "An educational village with a boarding school, a high school and a farm. In the kennel, teenagers learn to care for, train and lead abandoned dogs, building responsibility, self-confidence and life skills along the way."),
      "70", ("חניכות וחניכים בפרויקט השנה", "participants in the project this year"),
      "photos/lib-neurim.jpg", 1200 / 1600),
    S("nitzan", ["edu", "war"], ("אגודת ניצן", "Nitzan Association"), ("שוויון הזדמנויות בחינוך העל יסודי", "Equal opportunity in secondary education"),
      ("תלמידי חטיבת הביניים והתיכון בקריית שמונה, שנפגעו רגשית וחברתית בעקבות המלחמה, קיבלו ליווי בתוכנית קבוצתית לחיזוק כישורים חברתיים וחוסן רגשי.",
       "Middle and high school students in Kiryat Shmona, who were affected emotionally and socially by the war, were supported through a group program that strengthens social skills and emotional resilience."),
      "205", ("תלמידים בפרויקט השנה", "students in the project this year"),
      "photos/lib-nitzan.jpg", 1600 / 748, None, ("צילום: storytime", "Photo: storytime")),
    S("nevet", ["edu"], ("נבט", "Nevet"), ("תוכנית הזנה לאומית במערכת החינוך", "A national school meals program"),
      ("מיזם לאומי למתן מענה לאי ביטחון תזונתי במערכת החינוך: ארוחות בוקר מזינות מדי יום לתלמידים מאוכלוסיות מוחלשות. תמיכת הקרן אפשרה לנבט לפעול באופן אסטרטגי ושיטתי לקידום ביטחון תזונתי במערכת החינוך.",
       "A national initiative addressing food insecurity in the education system: nutritious breakfasts every day for students from disadvantaged populations. The foundation's support enabled Nevet to work strategically and systematically to advance food security in schools."),
      "20,000", ("תלמידים מקבלים ארוחת בוקר מדי יום, בקירוב", "students receive breakfast every day, approximately"),
      "photos/lib-nevet.jpg", 1600 / 1200,
      ("בכ-500 מסגרות חינוכיות · ב-180 רשויות מקומיות", "In about 500 educational settings · in 180 local authorities"),
      scope=ORG_SCOPE),
    S("shinua", ["war"], ("שינוע חברתי", "Shinua Hevrati"), ("שיקום קהילות בצפון", "Rebuilding communities in the north"),
      ("שינוע חברתי מחבר בין עודפי ייצור של חברות עסקיות בישראל לבין קהילות ואנשים שזקוקים להם, בשגרה ובחירום. הפרויקט פעל ביישובים ברחבי הצפון.",
       "Shinua Hevrati connects surplus production from Israeli businesses with communities and people who need it, in routine times and in emergencies. The project operated in communities across the north."),
      "25,000", ("מוטבים בפרויקט השנה", "beneficiaries of the project this year"),
      "photos/lib-shinua.jpg", 1600 / 721),
    S("migrash", [], ("מגרש ביתי", "Migrash Beiti"), ("מגרש של תקווה", "A Field of Hope"),
      ("שילוב חברתי, שיקום והעצמה של אוכלוסיות במצבי סיכון והדרה באמצעות ספורט, תרבות וקהילה. בירושלים משתלבים צעירים וצעירות בסיכון, בגילי 18 עד 26, בקבוצות כדורגל שיקומיות, ולאחרונה נפתחה גם קבוצה לצעירות.",
       "Social inclusion, rehabilitation and empowerment of at-risk and excluded populations through sport, culture and community. In Jerusalem, at-risk young men and women aged 18 to 26 join rehabilitative football teams, and a team for young women has recently opened."),
      "28", ("צעירים וצעירות בפרויקט השנה", "young people in the project this year"),
      "photos/lib-migrash.jpg", 1600 / 778),
    S("jesta", [], ("ג׳סטה", "Jesta"), ("דורות", "Dorot"),
      ("ג׳סטה מסייעת בשיפור איכות ורמת החיים של אוכלוסיות מוחלשות בגיל השלישי: הפגת בדידות, תיקונים ושיפוצים, שינוע עבור תרופות ובדיקות, וסיוע טכנולוגי ודיגיטלי.",
       "Jesta helps improve the quality and standard of life of disadvantaged older people: easing loneliness, repairs and renovations, transport for medication and tests, and technological and digital help."),
      "1,524", ("מוטבים בפרויקט השנה", "beneficiaries of the project this year"),
      "photos/lib-jesta.jpg", 1200 / 1600),
]

for _s in STORIES:
    if _s["num"] and not _s["scope"]:
        _s["scope"] = PROJECT_SCOPE

# סיפורים שפורסמו מהאדמין מחליפים את הרשימה שלמעלה (tools/v3/admin_stories.py)
import admin_stories
CODE_STORIES = STORIES
STORIES = admin_stories.load(CODE_STORIES, ORG_SCOPE, PROJECT_SCOPE)

CSS = """<style>
.sl{--tone:#AAB19A;position:relative;margin-top:clamp(30px,3.6vw,64px)}
.sl button{appearance:none;-webkit-appearance:none;background:none;border:0;border-radius:0;padding:0;margin:0;font:inherit;color:inherit;text-align:start;cursor:pointer}
.sl [hidden]{display:none!important}
/* סינון: שלוש כניסות בכתב, בלי מספרים */
.sl-filters{display:flex;align-items:flex-end;column-gap:clamp(28px,4.6vw,96px);border-bottom:1px solid var(--purple)}
.sl-f{--ft:#352D4A;position:relative;flex:0 1 auto;max-width:12.5em;padding:clamp(10px,1vw,16px) 0 clamp(14px,1.5vw,26px)!important;font-family:var(--serif)!important;font-weight:300!important;font-size:clamp(19px,1.7vw,31px)!important;line-height:1.22;letter-spacing:-.025em}
body.lang-en .sl-f{font-family:'Cormorant Garamond',Georgia,serif!important;font-weight:500!important;letter-spacing:-.01em}
.sl-f::after{content:"";position:absolute;inset-inline:0;bottom:-1px;height:5px;background:var(--ft);transform:scaleX(0);transform-origin:right;transition:transform .5s cubic-bezier(.2,.7,.2,1)}
body.lang-en .sl-f::after{transform-origin:left}
.sl-f[aria-pressed="true"]::after{transform:scaleX(1)}
.sl-f[aria-pressed="true"]{font-weight:400!important}
body.lang-en .sl-f[aria-pressed="true"]{font-weight:600!important}
.sl-f:not([aria-pressed="true"]):hover::after{transform:scaleX(.28)}
.sl-f:focus-visible,.sl-item:focus-visible,.sl-load:focus-visible{outline:3px solid #C68E74;outline-offset:4px}
/* הבמה: הסיפור הנבחר גולש עד קצה העמוד, הרשימה מתחילה נמוך יותר */
.sl-stage{display:block;margin-top:clamp(10px,1.4vw,24px)}
.sl-wrap{position:relative;margin-inline-start:calc(var(--pad) * -1);scroll-margin-top:86px}
.sl-wrap::before{content:"";position:absolute;inset-block:clamp(26px,3vw,56px) clamp(-22px,-1.4vw,-10px);inset-inline:clamp(40px,6vw,120px) clamp(-22px,-1.4vw,-10px);background:var(--tone);transition:background .6s ease}
.sl-feat{--ps:max(var(--pad),clamp(26px,4.4vw,88px));--pe:clamp(26px,4.4vw,88px);position:relative;isolation:isolate;overflow:hidden;background:var(--purple);color:var(--ivory);display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center}
.sl-body{display:flex;flex-direction:column;align-items:flex-start;min-width:0;padding:clamp(34px,3.6vw,72px) clamp(28px,4.6vw,96px) clamp(58px,5vw,96px)}
/* התמונה: צמודה למעלה ולקצה העמוד, ונעצרת לפני הקצה השני */
#im .sl-ph{--ar:1.5;--mh:clamp(400px,46vw,760px);position:relative;align-self:stretch;display:flex;align-items:center;margin:0;width:min(54vw,calc(var(--mh) * var(--ar)));min-height:calc(min(54vw,var(--mh) * var(--ar)) / var(--ar));overflow:hidden;background:var(--purple)}
.sl-ph img{width:100%;height:auto;aspect-ratio:var(--ar);display:block}
.sl-ph::after{content:"";position:absolute;inset-block:0;inset-inline-end:0;width:6px;height:auto;background:var(--tone);transition:background .6s ease}
.sl-credit{position:absolute;bottom:16px;inset-inline-end:10px;font-family:var(--sans);font-size:12px;line-height:1.3;color:var(--ivory);background:rgba(53,45,74,.74);padding:3px 9px}
#im .sl-meta{display:flex;align-items:baseline;gap:14px;font-family:var(--sans);font-size:clamp(13px,1vw,16px);font-weight:600;letter-spacing:.04em;line-height:1.35;margin-top:clamp(26px,2.8vw,52px)!important}
.sl-meta::before{content:"";flex:none;align-self:flex-start;margin-top:.62em;width:44px;height:2px;background:var(--tone);transition:background .6s ease}
#im .sl-org{font-family:var(--sans);font-size:clamp(16px,1.25vw,21px);font-weight:700;line-height:1.3;margin-top:0!important}
#im .sl-title{font-size:clamp(32px,3.5vw,66px);line-height:1.08;color:var(--ivory);max-width:12em;margin-top:clamp(8px,.8vw,14px)!important}
#im .sl-text{font-family:var(--sans);font-size:clamp(17px,1.3vw,22px);line-height:1.65;max-width:31em;margin-top:clamp(16px,1.6vw,28px)!important}
.sl-stat{display:flex;align-items:flex-end;flex-wrap:wrap;gap:clamp(8px,1.2vw,22px) clamp(18px,2.2vw,44px);margin-top:clamp(28px,3.2vw,60px)}
.sl-num{position:relative;z-index:0;font-family:'Heebo',sans-serif;font-weight:200;font-size:clamp(72px,7vw,140px);line-height:.84;letter-spacing:-.06em;direction:ltr;white-space:nowrap;font-variant-numeric:lining-nums;padding:0 .04em .06em}
.sl-num::after{content:"";position:absolute;z-index:-1;inset-inline:0;bottom:.08em;height:.14em;background:var(--tone);transition:background .6s ease}
.sl-cap{font-family:var(--sans);font-size:clamp(18px,1.6vw,28px);font-weight:500;line-height:1.3;max-width:11em;padding-bottom:.3em}
#im .sl-more{font-family:var(--sans);font-size:clamp(15px,1.15vw,19px);font-weight:500;line-height:1.55;margin-top:clamp(16px,1.6vw,28px)!important;padding-top:clamp(12px,1.2vw,20px);border-top:1px solid rgba(243,240,232,.38);width:100%;max-width:38em}
#im .sl-src{font-family:var(--sans);font-size:clamp(13px,.95vw,15px);line-height:1.4;margin-top:12px!important}
.sl-pen{position:absolute;z-index:-1;inset-inline:0;bottom:clamp(6px,.8vw,14px);width:100%;height:clamp(30px,3.2vw,58px);overflow:visible;opacity:.7;pointer-events:none;transform:scaleX(-1)}
body.lang-en .sl-pen{transform:none}
.sl-pen path{fill:none;stroke:#B79B67;stroke-width:1.3;stroke-linecap:round;vector-effect:non-scaling-stroke}
/* החלפת סיפור: התמונה מתחלפת והתוכן עולה בעדינות, שורה אחרי שורה */
.sl-feat.sl-go .sl-body>*{animation:slUp .7s cubic-bezier(.2,.7,.2,1) both}
.sl-feat.sl-go>.sl-ph{animation:slFade .9s ease both}
.sl-feat.sl-go .sl-org{animation-delay:.13s}.sl-feat.sl-go .sl-title{animation-delay:.18s}.sl-feat.sl-go .sl-text{animation-delay:.25s}
.sl-feat.sl-go .sl-stat{animation-delay:.33s}.sl-feat.sl-go .sl-more{animation-delay:.4s}.sl-feat.sl-go .sl-src{animation-delay:.44s}
@keyframes slUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes slFade{from{opacity:0}to{opacity:1}}
/* הרשימה */
.sl-index{padding-top:clamp(34px,4vw,72px);min-width:0}
#im .sl-ih{font-family:var(--sans);font-size:clamp(14px,1.05vw,17px);font-weight:600;letter-spacing:.05em;padding-bottom:clamp(10px,1vw,16px);border-bottom:1px solid var(--purple)}
#im .sl-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));column-gap:clamp(22px,2.6vw,48px)}
.sl-list li{border-bottom:1px solid var(--line)}
.sl-item{--it:#AAB19A;position:relative;display:grid!important;grid-template-columns:auto minmax(0,1fr) auto;height:100%;column-gap:clamp(14px,1.6vw,28px);row-gap:4px;width:100%;padding:clamp(12px,1.2vw,20px) 0!important;transition:padding .4s cubic-bezier(.2,.7,.2,1),background .4s ease}
.sl-th{grid-row:1 / span 2;align-self:center;height:clamp(64px,5.6vw,96px);width:auto;max-width:clamp(110px,10vw,170px);object-fit:contain;display:block}
.sl-io{grid-column:2;align-self:end;font-family:var(--sans);font-size:clamp(13px,.95vw,16px);font-weight:700;line-height:1.3}
.sl-it{grid-column:2;align-self:start;font-family:var(--serif);font-weight:400;font-size:clamp(20px,1.8vw,32px);line-height:1.18;letter-spacing:-.025em}
body.lang-en .sl-it{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
.sl-item svg{grid-column:3;grid-row:1 / span 2;align-self:center;width:clamp(18px,1.5vw,26px);height:auto;fill:none;stroke:currentColor;stroke-width:1.6;opacity:0;transform:translateX(10px);transition:opacity .35s ease,transform .35s ease}
body.lang-en .sl-item svg{transform:scaleX(-1) translateX(10px)}
.sl-item::before{content:"";position:absolute;inset-block:0;inset-inline-start:0;width:5px;background:var(--it);transform:scaleY(0);transform-origin:top;transition:transform .4s cubic-bezier(.2,.7,.2,1)}
.sl-item:hover{padding-inline:clamp(10px,1vw,18px)!important}
.sl-item:hover svg{opacity:1;transform:none}
body.lang-en .sl-item:hover svg{transform:scaleX(-1)}
.sl-item[aria-current="true"]{background:color-mix(in srgb,var(--it) 32%,#F3F0E8);padding-inline:clamp(16px,1.6vw,28px) clamp(10px,1vw,18px)!important}
.sl-item[aria-current="true"]::before{transform:none}
.sl-item[aria-current="true"] svg{opacity:1;transform:none}
body.lang-en .sl-item[aria-current="true"] svg{transform:scaleX(-1)}
.sl-list li.sl-new{animation:slUp .55s cubic-bezier(.2,.7,.2,1) both;animation-delay:calc(var(--k,0) * .06s)}
.sl-load{display:inline-flex!important;align-items:center;gap:12px;margin-top:clamp(18px,1.8vw,30px)!important;padding:8px 0!important;font-family:var(--sans)!important;font-size:clamp(16px,1.2vw,20px)!important;font-weight:600!important;border-bottom:2px solid #C68E74!important;transition:gap .35s ease}
.sl-load:hover{gap:20px}
.sl-load i{font-style:normal;font-size:20px;color:#B79B67;line-height:1}
#im .sl-note{font-family:var(--sans);font-size:clamp(13px,.95vw,15px);line-height:1.5;margin-top:clamp(26px,3vw,52px)!important}
@media(max-width:900px){
.sl-filters{flex-direction:column;align-items:stretch;border-bottom:0;border-top:1px solid var(--purple)}
.sl-f{max-width:none;border-bottom:1px solid var(--line)!important;padding:14px 0!important;font-size:21px!important;transition:padding .35s ease}
.sl-f::after{inset-inline:0 auto;bottom:0;top:0;width:5px;height:auto;transform:scaleY(0);transform-origin:top}
.sl-f[aria-pressed="true"]::after{transform:none}
.sl-f:not([aria-pressed="true"]):hover::after{transform:scaleY(0)}
.sl-f[aria-pressed="true"]{padding-inline-start:16px!important}
.sl-wrap{margin-inline:calc(var(--pad) * -1)}
.sl-wrap::before{display:none}
.sl-feat{grid-template-columns:minmax(0,1fr)}
#im .sl-ph{--mh:140vw;width:min(100%,calc(var(--mh) * var(--ar)));min-height:0}
.sl-ph::after{inset-block:auto 0;inset-inline:0;width:auto;height:6px}
.sl-body{padding:28px var(--pad) 62px}
.sl-num{font-size:clamp(72px,21vw,120px)}
.sl-index{padding-top:34px}
.sl-th{height:64px;max-width:110px}
.sl-item:hover{padding-inline:0!important}
.sl-item[aria-current="true"]{padding-inline:12px 8px!important}
.sl-item svg{opacity:1;transform:none}
body.lang-en .sl-item svg{transform:scaleX(-1)}
}
@media(prefers-reduced-motion:reduce){.sl *,.sl *::before,.sl *::after{animation:none!important;transition:none!important}}
</style>
"""

JS = """<script>(function(){
var root=document.getElementById('sl');if(!root)return;
var D=__DATA__,F=__FOCUS__,PAGE=__PAGE__;
var feat=root.querySelector('.sl-feat'),wrap=root.querySelector('.sl-wrap'),load=root.querySelector('.sl-load'),img=feat.querySelector('.sl-ph img'),
    items=[].slice.call(root.querySelectorAll('.sl-item')),fbs=[].slice.call(root.querySelectorAll('.sl-f'));
var cur=0,flt='all',limit=PAGE;
function L(){return document.body.classList.contains('lang-en')?1:0}
function vis(){var v=[];D.forEach(function(s,i){if(flt==='all'||s.focus.indexOf(flt)>=0)v.push(i)});return v}
function put(sel,txt){var e=feat.querySelector(sel);e.textContent=txt||'';e.hidden=!txt}
function paint(anim,grow){
  var l=L(),v=vis();if(v.indexOf(cur)<0){cur=v[0]}
  var k=v.indexOf(cur);if(k>=limit)limit=Math.ceil((k+1)/PAGE)*PAGE;
  var s=D[cur];
  wrap.style.setProperty('--tone',s.tone);
  if(img.getAttribute('src')!==s.photo)img.setAttribute('src',s.photo);
  img.parentNode.style.setProperty('--ar',s.ar);img.alt=(l?'Photograph from the work of ':'תצלום מפעילות ')+s.org[l];
  put('.sl-credit',s.credit?s.credit[l]:'');
  put('.sl-org',s.org[l]);put('.sl-title',s.title[l]);put('.sl-text',s.text[l]);
  put('.sl-num',s.num);put('.sl-cap',s.num?s.cap[l]:'');feat.querySelector('.sl-stat').hidden=!s.num;
  put('.sl-more',s.more?s.more[l]:'');put('.sl-src',s.src?s.src[l]:'');
  items.forEach(function(b,i){var n=v.indexOf(i),li=b.parentNode,was=li.hidden;li.hidden=n<0||n>=limit;
    li.classList.toggle('sl-new',!!grow&&was&&!li.hidden);if(grow)li.style.setProperty('--k',Math.max(0,n-(limit-PAGE)));
    if(i===cur)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')});
  load.hidden=v.length-limit<=0;
  fbs.forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-f')===flt))});
  if(anim){feat.classList.remove('sl-go');void feat.offsetWidth;feat.classList.add('sl-go')}
}
items.forEach(function(b,i){b.addEventListener('click',function(){
  if(i===cur)return;cur=i;paint(true);
  var r=wrap.getBoundingClientRect(),h=window.innerHeight;
  if(r.top<0||r.top>h*.55)wrap.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});
})});
fbs.forEach(function(b){b.addEventListener('click',function(){var f=b.getAttribute('data-f');if(f===flt)return;flt=f;limit=PAGE;paint(true,true)})});
load.addEventListener('click',function(){var first=limit;limit+=PAGE;paint(false,true);
  var v=vis();if(v[first]!=null)items[v[first]].focus({preventScroll:true})});
new MutationObserver(function(){paint(false)}).observe(document.body,{attributes:true,attributeFilter:['class']});
paint(false);
})();</script>
"""


def build(g):
    """g = globals() של site_content: משתמשים ב-T, ARROW, FOCUS2 וקו העט שכבר קיימים שם."""
    import os
    T, ARROW, FOCUS2, PEN, esc = g["T"], g["ARROW"], g["FOCUS2"], g["_PEN_SVG"], g["esc"]
    focus = {f["id"]: {"tone": f["tone"], "name": [f["he"], f["en"]]} for f in FOCUS2}
    site = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    for s in STORIES:
        assert all(f in focus for f in s["focus"]), s["id"]
        s["tone"] = focus[s["focus"][0]]["tone"] if s["focus"] else "#B79B67"
        assert s["photo"] and os.path.exists(os.path.join(site, s["photo"])), "סיפור בלי תמונה לא נכנס לספרייה: " + s["id"]
    assert len({s["id"] for s in STORIES}) == len(STORIES), "מזהה סיפור כפול"

    filters = '<button type="button" class="sl-f" data-f="all" aria-pressed="true">%s</button>' % T("span", "כל הסיפורים", "All stories")
    for f in FOCUS2:
        if any(f["id"] in s["focus"] for s in STORIES):
            filters += ('<button type="button" class="sl-f" data-f="%s" aria-pressed="false" style="--ft:%s">%s</button>'
                        % (f["id"], f["tone"], T("span", f["he"], f["en"])))

    lis = ""
    for i, s in enumerate(STORIES):
        lis += ('<li%s><button type="button" class="sl-item" style="--it:%s"%s><img class="sl-th" src="%s" alt="" loading="lazy" decoding="async" width="%d" height="%d">%s%s%s</button></li>'
                % (" hidden" if i >= PAGE_SIZE else "", s["tone"], ' aria-current="true"' if i == 0 else "", s["photo"], 200, round(200 / s["ar"]),
                   T("span", s["org"][0], s["org"][1], "sl-io"), T("span", s["title"][0], s["title"][1], "sl-it"), ARROW))

    s0 = STORIES[0]
    opt = lambda tag, cls, txt: '<%s class="%s"%s>%s</%s>' % (tag, cls, "" if txt else " hidden", txt or "", tag)
    feat = ('<figure class="sl-ph" style="--ar:%.4f"><img src="%s" alt="%s" decoding="async">%s</figure>'
            % (s0["ar"], s0["photo"], esc("תצלום מפעילות " + s0["org"][0]), opt("figcaption", "sl-credit", s0["credit"][0] if s0["credit"] else ""))
            + '<div class="sl-body">' + opt("p", "sl-org", s0["org"][0]) + opt("h3", "sl-title", s0["title"][0]) + opt("p", "sl-text", s0["text"][0])
            + '<div class="sl-stat"%s>%s%s</div>' % ("" if s0["num"] else " hidden", opt("strong", "sl-num", s0["num"]), opt("span", "sl-cap", s0["cap"][0] if s0["num"] else ""))
            + opt("p", "sl-more", s0["more"][0] if s0["more"] else "") + opt("p", "sl-src", s0["src"][0] if s0["src"] else "")
            + "</div>" + PEN % "sl-pen")

    data = [{k: (list(v) if isinstance(v, tuple) else v) for k, v in s.items()} for s in STORIES]
    js = (JS.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
            .replace("__FOCUS__", json.dumps(focus, ensure_ascii=False)).replace("__PAGE__", str(PAGE_SIZE)))
    return (CSS + '<div class="sl" id="sl" style="--tone:%s">\n' % s0["tone"]
            + '  <div class="sl-stage">\n'
            + '    <div class="sl-wrap"><article class="sl-feat" aria-live="polite">' + feat + '</article></div>\n'
            + '    <div class="sl-index">\n      ' + T("p", "סיפורי עשייה", "Stories of impact", "sl-ih") + '\n'
            + '      <ol class="sl-list">' + lis + '</ol>\n'
            + '      <button type="button" class="sl-load"%s>%s<i aria-hidden="true">↓</i></button>\n'
              % ("" if len(STORIES) > PAGE_SIZE else " hidden", T("span", "עוד סיפורים", "More stories"))
            + '    </div>\n  </div>\n'
            + '  ' + T("p", "הנתונים מבוססים על דיווחי הארגונים לקרן.", "Figures are based on the organizations' reports to the foundation.", "sl-note") + '\n'
            + '</div>\n' + js)


def install(g):
    """מחליף את שלוש הלשוניות ואת שלושת הלוחות שמתחתיהן בספרייה. הבאנר שמעל ושאר העמוד לא משתנים."""
    prev = g["PAGES"]["impact-v3.html"]

    def page_impact_library(name="impact-v3.html"):
        html, he, en, cur = prev(name)
        a = html.index('<div class="im-tabs"')
        b = html.index("</section>", a)
        return html[:a] + build(g) + html[b:], he, en, cur

    g["PAGES"]["impact-v3.html"] = page_impact_library
