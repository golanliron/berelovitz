# -*- coding: utf-8 -*-
"""
ספריית סיפורי ההשפעה בעמוד impact-v3.html#stories (28.12.2026, לפי ההנחיה של לירון).

במקום שלוש הלשוניות: סיפור נבחר גדול, לצידו אינדקס סיפורים, סינון לפי שני תחומי המיקוד, ועד שישה סיפורים ברשימה עם "עוד סיפורים".
הבאנר המתחלף שמעל נשאר כמו שהוא.

איך מוסיפים סיפור: שורה אחת נוספת ב-STORIES. אין צורך לגעת בעיצוב או בקוד.
    S(מזהה, תחום, ארגון, כותרת, תיאור, מספר, מה המספר אומר, עוד נתונים, מקור)
    כל טקסט הוא זוג (עברית, אנגלית). תחום: "edu", "war" או None. מספר / עוד נתונים: None כשאין.

מקור התוכן: מאגר העמותות ודיווחי הארגונים לקרן (אותם סיפורים ונתונים שכבר הופיעו באתר, בלי שום נתון חדש).
לסיפורים אין תמונות, כי אין שיוך מאומת של תמונה לפרויקט.
⚠️ השיוך של כל סיפור לתחום מיקוד הוא שלי (לפי תיאור הפרויקט) וממתין לאישור לירון. סיפור בלי שיוך ברור מופיע רק ב"כל הסיפורים".
"""
import json

PAGE_SIZE = 6
TONE_NONE = "#B79B67"
SRC_ORG = ("לפי דיווח הארגון לקרן", "As reported by the organization to the foundation")


def S(_id, focus, org, title, text, num, cap, more=None, src=SRC_ORG):
    return {"id": _id, "focus": focus, "org": org, "title": title, "text": text, "num": num, "cap": cap, "more": more, "src": src}


STORIES = [
    S("neurim", "edu", ("כפר הנוער הדסה נעורים", "Hadassah Neurim Youth Village"), ("כלבייה שיקומית", "Rehabilitation kennel"),
      ("בני נוער לומדים לטפל, לאמן ולהוביל כלבים נטושים, ותוך כדי כך מפתחים אחריות, ביטחון עצמי ומיומנויות חיים.",
       "Teenagers learn to care for, train and lead abandoned dogs, building responsibility, self-confidence and life skills along the way."),
      "90%", ("דיווחו על שיפור בביטחון העצמי", "reported improved self-confidence"),
      ("20 חניכות וחניכים · ירידה של 80% בנשירה", "20 participants · 80% drop in dropout")),
    S("dafna", "war", ("קיבוץ דפנה", "Kibbutz Dafna"), ("מחזירים את החינוך לקהילה", "Bringing education back to the community"),
      ("חמישה מדריכי שנת שירות השתלבו במערכת החינוך הבלתי פורמלי של הקיבוץ, שהושבתה בזמן הפינוי.",
       "Five service-year leaders joined the kibbutz's informal education system, which had been shut down during the evacuation."),
      "111", ("ילדים בכיתות א׳ עד ו׳", "children in grades 1 to 6"),
      ("המערכת פועלת 4 פעמים בשבוע במקום פעמיים", "Activities run four times a week instead of twice")),
    S("meals", "edu", ("עמותת 121 מנוע לשינוי חברתי", "121 Engine for Social Change"), ("הזנה בבתי הספר", "School meals"),
      ("הזנה איכותית בבית הספר לנערים ולנערות הסובלים מחוסר ביטחון תזונתי, כדי שיוכלו להתמקד בלימודים.",
       "Quality meals at school for teenagers facing food insecurity, so they can focus on their studies."),
      "67%", ("מהמורים דיווחו על שיפור בריכוז", "of teachers reported better concentration"),
      ("16.7% חזרו לבית הספר בעקבות הארוחות", "16.7% returned to school thanks to the meals"),
      ("לפי סקר הערכה", "From an evaluation survey")),
    S("pele", "war", ("פלא יועץ", "Pele Yoetz"), ("חוזרים הביתה, חוזרים לשגרה", "Coming home, back to routine"),
      ("תמיכה טיפולית במשך שלושה חודשים לילדים ולבני נוער שחזרו לשלומי אחרי הפינוי.",
       "Three months of therapeutic support for children and teenagers who returned to Shlomi after the evacuation."),
      "100", ("ילדים ובני נוער", "children and teenagers"),
      ("94% העידו על חזרה לאיזון נפשי · 98% חשים שייכות לקהילה", "94% reported regaining emotional balance · 98% feel they belong to the community")),
    S("beit-hashem", "edu", ("בית השם", "Beit Hashem"), ("מעבדת חשמל", "Electricity lab"),
      ("מעבדת חשמל פעילה לתלמידי תיכון בבית שמש, להתנסות מעשית לצד הלימוד התיאורטי.",
       "A working electricity lab for high-school students in Beit Shemesh, combining hands-on practice with theory."),
      "78", ("תלמידים", "students"),
      ("עלייה של 22% בנוכחות בשיעורי המגמה · 87% השלימו פרויקטים מעשיים בהצלחה", "22% rise in attendance in the track's classes · 87% successfully completed practical projects")),
    S("basecamp", "war", ("בייסקאמפ", "Basecamp"), ("מדריכי נוער בגליל העליון", "Youth leaders in the Upper Galilee"),
      ("גיוס, הכשרה וליווי של מדריכי נוער בקהילות קו העימות בתקופת חירום מתמשכת.",
       "Recruiting, training and supporting youth leaders in border communities during a prolonged emergency."),
      "30%", ("עלייה בקירוב בהשתתפות בני נוער בפעילויות קהילתיות", "approximate rise in youth participation in community activities"),
      ("200+ מפגשים · פעילות רציפה ב-10+ קהילות", "200+ sessions · continuous activity in 10+ communities")),
    S("nirim", "edu", ("נירים", "Nirim"), ("נירים בשכונות נהריה", "Nirim in the neighbourhoods of Nahariya"),
      ("מפגשי קבוצה שבועיים, ליווי אישי וטיפול באמצעות שטח לבני ובנות נוער משכונות נהריה.",
       "Weekly group sessions, personal mentoring and outdoor therapy for teenagers from Nahariya's neighbourhoods."),
      "15%", ("עלייה בציונים, בקירוב", "rise in grades, approximately"),
      ("30 בני ובנות נוער · עלייה של כ-10% בהתמדה במסגרות חינוכיות", "30 teenagers · about 10% rise in persistence in education")),
    S("vertigo", "war", ("עמותת ורטיגו למחול", "Vertigo Dance"), ("מרחב נשימה", "Breathing Space"),
      ("סדנאות תנועה, אמנות ושיח קבוצתי לנשות מילואימניקים וכוחות הביטחון.",
       "Movement, art and group discussion workshops for partners of reservists and security personnel."),
      "136", ("נשים השתתפו, בקירוב", "women took part, approximately"),
      ("כ-90% דיווחו על שיפור במצב הרגשי, לפי משוב אישי", "About 90% reported improved emotional well-being, according to personal feedback")),
    S("or-simcha", "edu", ("אור שמחה", "Or Simcha"), ("צמצום פערים", "Closing gaps"),
      ("הוראה מתקנת בקבוצות קטנות לילדים בסיכון המתגוררים בפנימייה: קריאה, כתיבה ואיות.",
       "Remedial teaching in small groups for at-risk children living in a residential home: reading, writing and spelling."),
      "50%", ("שיפור ממוצע במיומנויות הלימודיות, בקירוב", "average improvement in learning skills, approximately"),
      None, ("לפי הערכת הצוות המקצועי", "According to the professional staff's assessment")),
    S("matzmichim", "war", ("אקדמיית מצמיחים", "Matzmichim Academy"), ("ממשבר לצמיחה", "From Crisis to Growth"),
      ("הכשרת מחנכות ליצירת מרחב כיתתי מצמיח בבתי ספר על יסודיים ביישובי הצפון.",
       "Training homeroom teachers to create a nurturing classroom space in secondary schools in northern communities."),
      "69%", ("מרגישים שייכים ובטוחים יותר בכיתה", "feel a greater sense of belonging and safety in class"),
      ("מתוך 258 תלמידים שענו על שאלון · 81% הכירו טוב יותר את חבריהם", "Of 258 students who answered a survey · 81% got to know their classmates better")),
    S("mechina", None, ("המדרשה למנהיגות, מכינת גליל עליון", "The Leadership Academy, Upper Galilee pre-army academy"), ("שאגת הנוער", "Sha'agat HaNoar"),
      ("חניכי המכינה משמשים מנטורים ומדריכים לבני נוער בקיבוצי הגליל העליון.",
       "Academy trainees serve as mentors and leaders for teenagers in Upper Galilee kibbutzim."),
      "200", ("בני נוער השתתפו", "teenagers took part"),
      ("20 קבוצות קבועות · 10 יישובים קיבלו מענה קבוע", "20 regular groups · 10 communities received regular support")),
    S("magen", None, ("מגן המשפחה", "Magen HaMishpacha"), ("המפגש", "HaMifgash"),
      ("קבוצה חברתית בבאר שבע לשילוב בני נוער עם ובלי מוגבלויות וילדי עולים.",
       "A social group in Be'er Sheva bringing together teenagers with and without disabilities and children of immigrants."),
      "20", ("בני נוער משתתפים בקביעות", "teenagers take part regularly"),
      ("נוכחות ממוצעת של כ-85% · 26 מפגשים בשנת 2025", "About 85% average attendance · 26 sessions in 2025")),
    S("sahar", None, ("סה״ר, סיוע והקשבה ברשת", "Sahar, Online Support and Listening"), ("סיירת סה״ר", "The Sahar patrol"),
      ("הכשרת מתנדבים שמאתרים פוסטים של מצוקה נפשית קשה ברשת ופונים לכותבים באופן יזום.",
       "Training volunteers who locate posts expressing severe emotional distress online and proactively reach out to the writers."),
      "17", ("מתנדבים סיימו הכשרה", "volunteers completed training")),
    S("nirut", None, ("פורום נראות", "Visibility Forum"), ("ליווי תעסוקתי ברגישות מגדרית", "Gender-sensitive employment guidance"),
      ("קורס הכשרה למלוות תעסוקתיות של צעירות במצבי סיכון.",
       "A training course for employment counsellors working with at-risk young women."),
      "8", ("מלוות תעסוקתיות עברו הכשרה", "employment counsellors completed training"),
      ("מ-7 ארגונים · 15 שעות הכשרה", "From 7 organizations · 15 hours of training")),
    S("wuste", None, ("ווסטה צגה", "Wuste Tsega"), ("טיפול נפשי מותאם תרבות", "Culturally adapted mental health care"),
      ("טיפול נפשי מותאם תרבות לקהילה האתיופית.", "Culturally adapted mental health care for the Ethiopian community."),
      "100", ("מטופלים, בקירוב", "clients, approximately"),
      ("כ-75% השלימו לפחות 8 מפגשים · כ-60% דיווחו על ירידה במצוקה הנפשית", "About 75% completed at least 8 sessions · about 60% reported reduced distress")),
]

CSS = """<style>
.sl{--tone:#AAB19A;position:relative;margin-top:clamp(30px,3.6vw,64px)}
.sl button{appearance:none;-webkit-appearance:none;background:none;border:0;border-radius:0;padding:0;margin:0;font:inherit;color:inherit;text-align:start;cursor:pointer}
.sl [hidden]{display:none!important}
/* סינון: שלוש כניסות לאינדקס, לא שלוש לשוניות שוות */
.sl-filters{display:grid;grid-template-columns:.62fr 1.1fr 1.28fr;column-gap:clamp(18px,2.6vw,52px);border-bottom:1px solid var(--purple)}
.sl-f{--ft:#352D4A;position:relative;display:flex;align-items:flex-end;gap:clamp(10px,1.1vw,18px);padding:clamp(12px,1.2vw,20px) 0 clamp(14px,1.4vw,24px)!important;min-width:0}
.sl-f b{font-family:'Heebo',sans-serif;font-weight:200;font-size:clamp(40px,4.4vw,84px);line-height:.82;letter-spacing:-.06em;direction:ltr;font-variant-numeric:lining-nums;transition:transform .45s cubic-bezier(.2,.7,.2,1)}
.sl-f span{font-family:var(--sans);font-size:clamp(15px,1.2vw,20px);font-weight:500;line-height:1.3;max-width:15em;padding-bottom:2px}
.sl-f::after{content:"";position:absolute;inset-inline:0;bottom:-1px;height:5px;background:var(--ft);transform:scaleX(0);transform-origin:right;transition:transform .5s cubic-bezier(.2,.7,.2,1)}
body.lang-en .sl-f::after{transform-origin:left}
.sl-f[aria-pressed="true"]::after{transform:scaleX(1)}
.sl-f[aria-pressed="true"] span{font-weight:700}
.sl-f:not([aria-pressed="true"]):hover b{transform:translateY(-5px)}
.sl-f:focus-visible,.sl-item:focus-visible,.sl-load:focus-visible{outline:3px solid #C68E74;outline-offset:4px}
/* הבמה: הסיפור הנבחר גולש עד קצה העמוד, האינדקס מתחיל נמוך יותר */
.sl-stage{display:grid;grid-template-columns:minmax(0,7.2fr) minmax(0,4.8fr);column-gap:clamp(34px,5vw,104px);align-items:start;margin-top:clamp(26px,3vw,56px)}
.sl-wrap{position:relative;margin-inline-start:calc(var(--pad) * -1);scroll-margin-top:86px}
.sl-wrap::before{content:"";position:absolute;inset-block:clamp(26px,3vw,56px) clamp(-22px,-1.4vw,-10px);inset-inline:clamp(40px,6vw,120px) clamp(-22px,-1.4vw,-10px);background:var(--tone);transition:background .6s ease}
.sl-feat{position:relative;isolation:isolate;overflow:hidden;background:var(--purple);color:var(--ivory);display:flex;flex-direction:column;align-items:flex-start;min-height:clamp(540px,45vw,820px);padding:clamp(30px,3.6vw,68px) clamp(26px,4.4vw,88px) clamp(58px,5.4vw,100px);padding-inline-start:max(var(--pad),clamp(26px,4.4vw,88px))}
.sl-ghost{position:absolute;z-index:-1;top:clamp(6px,.8vw,16px);inset-inline-end:clamp(14px,2vw,40px);font-family:'Heebo',sans-serif;font-weight:200;font-size:clamp(130px,17vw,320px);line-height:.8;letter-spacing:-.07em;color:transparent;-webkit-text-stroke:1px rgba(243,240,232,.3);pointer-events:none;user-select:none}
.sl-meta{display:flex;align-items:baseline;gap:14px;min-height:22px;font-family:var(--sans);font-size:clamp(13px,1vw,16px);font-weight:600;letter-spacing:.04em;max-width:62%}
.sl-meta::before{content:"";flex:none;align-self:flex-start;margin-top:.62em;width:44px;height:2px;background:var(--tone);transition:background .6s ease}
.sl-pos{direction:ltr;font-family:'Heebo',sans-serif;font-weight:400;white-space:nowrap;font-variant-numeric:tabular-nums}
.sl-area{line-height:1.3}
.sl-area:not([hidden])::before{content:"·";margin-inline-end:14px}
#im .sl-org{font-family:var(--sans);font-size:clamp(16px,1.25vw,21px);font-weight:700;line-height:1.3;margin-top:clamp(40px,5.4vw,104px)!important}
#im .sl-title{font-size:clamp(36px,4.6vw,88px);line-height:1.06;color:var(--ivory);max-width:11em;margin-top:clamp(8px,.8vw,14px)!important}
#im .sl-text{font-family:var(--sans);font-size:clamp(17px,1.35vw,23px);line-height:1.65;max-width:29em;margin-top:clamp(16px,1.6vw,28px)!important}
.sl-stat{display:flex;align-items:flex-end;flex-wrap:wrap;gap:clamp(8px,1.2vw,22px) clamp(18px,2.2vw,44px);margin-top:auto;padding-top:clamp(30px,3.4vw,62px)}
.sl-num{position:relative;z-index:0;font-family:'Heebo',sans-serif;font-weight:200;font-size:clamp(104px,12.5vw,240px);line-height:.84;letter-spacing:-.07em;direction:ltr;white-space:nowrap;font-variant-numeric:lining-nums;padding:0 .04em .06em}
.sl-num::after{content:"";position:absolute;z-index:-1;inset-inline:0;bottom:.08em;height:.14em;background:var(--tone);transition:background .6s ease}
.sl-cap{font-family:var(--sans);font-size:clamp(19px,1.8vw,32px);font-weight:500;line-height:1.3;max-width:10.5em;padding-bottom:.35em}
#im .sl-more{font-family:var(--sans);font-size:clamp(15px,1.15vw,19px);font-weight:500;line-height:1.55;margin-top:clamp(16px,1.6vw,28px)!important;padding-top:clamp(12px,1.2vw,20px);border-top:1px solid rgba(243,240,232,.38);width:100%;max-width:38em}
#im .sl-src{font-family:var(--sans);font-size:clamp(13px,.95vw,15px);line-height:1.4;margin-top:10px!important}
.sl-pen{position:absolute;z-index:-1;inset-inline:0;bottom:clamp(6px,.8vw,14px);width:100%;height:clamp(30px,3.2vw,58px);overflow:visible;opacity:.7;pointer-events:none;transform:scaleX(-1)}
body.lang-en .sl-pen{transform:none}
.sl-pen path{fill:none;stroke:#B79B67;stroke-width:1.3;stroke-linecap:round;vector-effect:non-scaling-stroke}
/* החלפת סיפור: התוכן עולה בעדינות, שורה אחרי שורה */
.sl-feat.sl-go>*{animation:slUp .7s cubic-bezier(.2,.7,.2,1) both}
.sl-feat.sl-go>.sl-org{animation-delay:.05s}.sl-feat.sl-go>.sl-title{animation-delay:.1s}.sl-feat.sl-go>.sl-text{animation-delay:.17s}
.sl-feat.sl-go>.sl-stat{animation-delay:.25s}.sl-feat.sl-go>.sl-more{animation-delay:.32s}.sl-feat.sl-go>.sl-src{animation-delay:.36s}
.sl-feat.sl-go>.sl-ghost{animation:slGhost 1s cubic-bezier(.2,.7,.2,1) both}
.sl-feat.sl-go>.sl-pen{animation:none}
@keyframes slUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes slGhost{from{opacity:0;transform:translateY(-26px)}to{opacity:1;transform:none}}
/* האינדקס */
.sl-index{padding-top:clamp(44px,6.4vw,128px);min-width:0}
#im .sl-ih{display:flex;align-items:baseline;justify-content:space-between;gap:14px;font-family:var(--sans);font-size:clamp(14px,1.05vw,17px);font-weight:600;letter-spacing:.05em;padding-bottom:clamp(10px,1vw,16px);border-bottom:1px solid var(--purple)}
.sl-ih b{font-family:'Heebo',sans-serif;font-weight:400;direction:ltr;letter-spacing:0}
#im .sl-list{list-style:none;margin:0;padding:0}
.sl-list li{border-bottom:1px solid var(--line)}
.sl-item{--it:#AAB19A;position:relative;display:grid!important;grid-template-columns:auto minmax(0,1fr) auto;column-gap:clamp(14px,1.5vw,26px);row-gap:3px;align-items:baseline;width:100%;padding:clamp(14px,1.35vw,24px) 0!important;transition:padding .4s cubic-bezier(.2,.7,.2,1),background .4s ease}
.sl-n{grid-row:1 / span 2;font-family:'Heebo',sans-serif;font-weight:300;font-size:clamp(15px,1.15vw,19px);direction:ltr;font-variant-numeric:tabular-nums;min-width:1.6em}
.sl-io{grid-column:2;font-family:var(--sans);font-size:clamp(13px,.95vw,16px);font-weight:700;line-height:1.3}
.sl-it{grid-column:2;font-family:var(--serif);font-weight:400;font-size:clamp(21px,1.95vw,35px);line-height:1.18;letter-spacing:-.025em}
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
.sl-load b{font-family:'Heebo',sans-serif;font-weight:400;direction:ltr}
.sl-load i{font-style:normal;font-size:20px;color:#B79B67;line-height:1}
#im .sl-note{font-family:var(--sans);font-size:clamp(13px,.95vw,15px);line-height:1.5;margin-top:clamp(26px,3vw,52px)!important}
@media(min-width:901px) and (min-height:800px){.sl-wrap{position:sticky;top:96px}}
@media(max-width:900px){
.sl-filters{grid-template-columns:1fr;border-bottom:0;border-top:1px solid var(--purple)}
.sl-f{align-items:center;border-bottom:1px solid var(--line);padding:12px 0!important;min-height:56px}
.sl-f b{font-size:34px;min-width:1.3em;line-height:1}
.sl-f span{max-width:none;font-size:16px}
.sl-f::after{inset-inline:0 auto;bottom:0;top:0;width:5px;height:auto;transform:scaleY(0);transform-origin:top}
.sl-f[aria-pressed="true"]::after{transform:none}
.sl-f[aria-pressed="true"]{padding-inline-start:16px!important}
.sl-f{transition:padding .35s ease}
.sl-stage{grid-template-columns:1fr}
.sl-wrap{margin-inline:calc(var(--pad) * -1)}
.sl-wrap::before{display:none}
.sl-feat{min-height:0;padding:28px var(--pad) 62px}
.sl-ghost{font-size:clamp(92px,27vw,150px)}
.sl-meta{max-width:66%;flex-wrap:wrap;row-gap:8px}
.sl-area{flex-basis:100%}
.sl-area:not([hidden])::before{display:none}
#im .sl-org{margin-top:58px!important}
.sl-num{font-size:clamp(96px,27vw,150px)}
.sl-index{padding-top:34px}
.sl-item:hover{padding-inline:0!important}
.sl-item[aria-current="true"]{padding-inline:16px 8px!important}
.sl-item svg{opacity:1;transform:none}
body.lang-en .sl-item svg{transform:scaleX(-1)}
}
@media(prefers-reduced-motion:reduce){.sl *,.sl *::before,.sl *::after{animation:none!important;transition:none!important}}
</style>
"""

JS = """<script>(function(){
var root=document.getElementById('sl');if(!root)return;
var D=__DATA__,F=__FOCUS__,PAGE=__PAGE__,NONE='__NONE__';
var feat=root.querySelector('.sl-feat'),wrap=root.querySelector('.sl-wrap'),load=root.querySelector('.sl-load'),
    items=[].slice.call(root.querySelectorAll('.sl-item')),fbs=[].slice.call(root.querySelectorAll('.sl-f'));
var cur=0,flt='all',limit=PAGE;
function L(){return document.body.classList.contains('lang-en')?1:0}
function pad(n){return (n<10?'0':'')+n}
function vis(){var v=[];D.forEach(function(s,i){if(flt==='all'||s.focus===flt)v.push(i)});return v}
function put(sel,txt){var e=feat.querySelector(sel);e.textContent=txt||'';e.hidden=!txt}
function paint(anim,grow){
  var l=L(),v=vis();if(v.indexOf(cur)<0){cur=v[0]}
  var k=v.indexOf(cur);if(k>=limit)limit=Math.ceil((k+1)/PAGE)*PAGE;
  var s=D[cur],f=s.focus?F[s.focus]:null;
  wrap.style.setProperty('--tone',f?f.tone:NONE);
  put('.sl-ghost',pad(k+1));put('.sl-pos',pad(k+1)+' / '+pad(v.length));put('.sl-area',f?f.name[l]:'');
  put('.sl-org',s.org[l]);put('.sl-title',s.title[l]);put('.sl-text',s.text[l]);
  put('.sl-num',s.num);put('.sl-cap',s.num?s.cap[l]:'');feat.querySelector('.sl-stat').hidden=!s.num;
  put('.sl-more',s.more?s.more[l]:'');put('.sl-src',s.src?s.src[l]:'');
  items.forEach(function(b,i){var n=v.indexOf(i),li=b.parentNode,was=li.hidden;li.hidden=n<0||n>=limit;
    li.classList.toggle('sl-new',!!grow&&was&&!li.hidden);if(grow)li.style.setProperty('--k',Math.max(0,n-(limit-PAGE)));
    if(i===cur)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current');
    if(n>=0)b.querySelector('.sl-n').textContent=pad(n+1)});
  var rest=v.length-limit;load.hidden=rest<=0;load.querySelector('b').textContent=rest>0?'('+rest+')':'';
  root.querySelector('.sl-ih b').textContent=pad(v.length);
  fbs.forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-f')===flt))});
  if(anim){feat.classList.remove('sl-go');void feat.offsetWidth;feat.classList.add('sl-go')}
}
items.forEach(function(b,i){b.addEventListener('click',function(){
  if(i===cur)return;cur=i;paint(true);
  var r=wrap.getBoundingClientRect(),h=window.innerHeight;
  if(r.top<0||r.top>h*.55)wrap.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});
})});
fbs.forEach(function(b){b.addEventListener('click',function(){var f=b.getAttribute('data-f');if(f===flt)return;flt=f;limit=PAGE;var c=cur;paint(false,true);if(c!==cur)paint(true)})});
load.addEventListener('click',function(){var first=limit;limit+=PAGE;paint(false,true);
  var v=vis();if(v[first]!=null)items[v[first]].focus({preventScroll:true})});
new MutationObserver(function(){paint(false)}).observe(document.body,{attributes:true,attributeFilter:['class']});
paint(false);
})();</script>
"""


def build(g):
    """g = globals() של site_content: משתמשים ב-T, ARROW, FOCUS2 וקו העט שכבר קיימים שם."""
    T, ARROW, FOCUS2, PEN = g["T"], g["ARROW"], g["FOCUS2"], g["_PEN_SVG"]
    focus = {f["id"]: {"tone": f["tone"], "name": [f["he"], f["en"]]} for f in FOCUS2}
    for s in STORIES:
        assert s["focus"] is None or s["focus"] in focus, s["id"]
    assert len({s["id"] for s in STORIES}) == len(STORIES), "מזהה סיפור כפול"
    pad = lambda n: "%02d" % n
    count = lambda fid: sum(1 for s in STORIES if s["focus"] == fid)

    filters = ('<button type="button" class="sl-f" data-f="all" aria-pressed="true"><b>%s</b>%s</button>'
               % (pad(len(STORIES)), T("span", "כל הסיפורים", "All stories")))
    for f in FOCUS2:
        filters += ('<button type="button" class="sl-f" data-f="%s" aria-pressed="false" style="--ft:%s"><b>%s</b>%s</button>'
                    % (f["id"], f["tone"], pad(count(f["id"])), T("span", f["he"], f["en"])))

    lis = ""
    for i, s in enumerate(STORIES):
        tone = focus[s["focus"]]["tone"] if s["focus"] else TONE_NONE
        lis += ('<li%s><button type="button" class="sl-item" style="--it:%s"%s><span class="sl-n" aria-hidden="true">%s</span>%s%s%s</button></li>'
                % (" hidden" if i >= PAGE_SIZE else "", tone, ' aria-current="true"' if i == 0 else "", pad(i + 1),
                   T("span", s["org"][0], s["org"][1], "sl-io"), T("span", s["title"][0], s["title"][1], "sl-it"), ARROW))

    s0 = STORIES[0]
    f0 = focus[s0["focus"]] if s0["focus"] else None
    opt = lambda tag, cls, txt: '<%s class="%s"%s>%s</%s>' % (tag, cls, "" if txt else " hidden", txt or "", tag)
    feat = ('<span class="sl-ghost" aria-hidden="true">01</span>'
            + '<p class="sl-meta"><span class="sl-pos">01 / %s</span>%s</p>' % (pad(len(STORIES)), opt("span", "sl-area", f0["name"][0] if f0 else ""))
            + opt("p", "sl-org", s0["org"][0]) + opt("h3", "sl-title", s0["title"][0]) + opt("p", "sl-text", s0["text"][0])
            + '<div class="sl-stat"%s>%s%s</div>' % ("" if s0["num"] else " hidden", opt("strong", "sl-num", s0["num"]), opt("span", "sl-cap", s0["cap"][0] if s0["num"] else ""))
            + opt("p", "sl-more", s0["more"][0] if s0["more"] else "") + opt("p", "sl-src", s0["src"][0] if s0["src"] else "")
            + PEN % "sl-pen")

    rest = len(STORIES) - PAGE_SIZE
    data = [{k: (list(v) if isinstance(v, tuple) else v) for k, v in s.items()} for s in STORIES]
    js = (JS.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
            .replace("__FOCUS__", json.dumps(focus, ensure_ascii=False)).replace("__PAGE__", str(PAGE_SIZE)).replace("__NONE__", TONE_NONE))
    return (CSS + '<div class="sl" id="sl" style="--tone:%s">\n' % (f0["tone"] if f0 else TONE_NONE)
            + '  <div class="sl-filters" role="group" aria-label="סינון סיפורים · Filter stories">' + filters + '</div>\n'
            + '  <div class="sl-stage">\n'
            + '    <div class="sl-wrap"><article class="sl-feat" aria-live="polite">' + feat + '</article></div>\n'
            + '    <div class="sl-index">\n      <p class="sl-ih">' + T("span", "אינדקס סיפורי עשייה", "Index of impact stories") + '<b>%s</b></p>\n' % pad(len(STORIES))
            + '      <ol class="sl-list">' + lis + '</ol>\n'
            + '      <button type="button" class="sl-load"%s>%s<b>%s</b><i aria-hidden="true">↓</i></button>\n'
              % ("" if rest > 0 else " hidden", T("span", "עוד סיפורים", "More stories"), "(%d)" % rest if rest > 0 else "")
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
