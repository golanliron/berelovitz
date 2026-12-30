# -*- coding: utf-8 -*-
"""
היררכיית התוכן של גרסה 3 (אושרה ע"י לירון 27.12.2026).

עמוד הבית: פתיחה וחזון · דרך הפעולה · תחומי המיקוד · ההשפעה שלנו · הסיפור המשפחתי · השותפים · מענקים.
עמודים פנימיים: vision-v3 · way-v3 · focus-v3 · impact-v3 (לצד story-v3, grants-v3, call-v3).

מקורות התוכן (לא ממציאים דבר):
  - טקסטים קיימים באתר (data-t = מפתח קיים באדמין).
  - מצגת החזון 2036 (vision-2036.html): מה מנחה אותנו, השאיפות ל-2036, הייחוד שלנו, מה אנחנו עושים, אפיקי הפעולה.
  - מאגר 36 העמותות (דיווחי הארגונים לקרן): הדוגמאות וסיפורי העשייה, והנתונים שבהם.
  - קובץ זוכי הפרס (tools/partners/orgs_data.py): רשימת הזוכים והציונים לשבח.
  - נתוני 2026 שלירון אישרה: 97 מענקים (65 פעילות, 32 ייעוץ) ו-15 מלגות אישיות.

⚠️ ממתין לאימות לירון: התיאורים הקצרים של שלושת תחומי המיקוד ושיוך העמותות לתחומים (ניסוח וסיווג שלי מתוך המאגר),
   שנת הפרס (2025), נוסח אפיקי הפעולה מהמצגת, נוסח המענקים. חסר לגמרי: ערכי הקרן, תוכן על מרלין, תיאור הפרס.
ל-data-he/data-en אין עדיין מפתחות באדמין.
"""

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M12 5l-7 7 7 7"/></svg>'


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def T(tag, he, en, cls="", attrs=""):
    return '<%s%s%s data-he="%s" data-en="%s">%s</%s>' % (
        tag, (' class="%s"' % cls) if cls else "", (" " + attrs) if attrs else "", esc(he), esc(en), he, tag)


def K(tag, key, he, cls=""):
    """Text that already has a key in the admin."""
    return '<%s%s data-t="%s">%s</%s>' % (tag, (' class="%s"' % cls) if cls else "", key, he, tag)


def link(href, he, en, cls="x-link"):
    return '<a class="%s" href="%s">%s%s</a>' % (cls, href, T("span", he, en), ARROW)


def rows(items, href=None):
    """items: (title_html, text_html[, id])"""
    out = ['<div class="x-rows">']
    for it in items:
        _id = (' id="%s"' % it[2]) if len(it) > 2 else ""
        if href:
            out.append('<a class="x-row fu"%s href="%s">%s%s<span class="x-go">%s</span></a>' % (_id, href, it[0], it[1], ARROW))
        else:
            out.append('<div class="x-row fu"%s>%s%s</div>' % (_id, it[0], it[1]))
    out.append("</div>")
    return "\n".join(out)


def nums(items, cls=""):
    return '<div class="x-nums%s fu">' % ((" " + cls) if cls else "") + "".join(
        '<div class="x-num"><strong>%s</strong>%s</div>' % (n, T("span", he, en)) for n, he, en in items) + "</div>"


NUMS_2026 = [
    ("97", "מענקים בסך הכול בשנת 2026", "grants in total in 2026"),
    ("65", "מענקי פעילות", "activity grants"),
    ("32", "מענקי ייעוץ", "consulting grants"),
    ("15", "מלגות אישיות", "personal scholarships"),
]

CHANNELS = [
    ("טיפוח יזמות חברתית", "Nurturing social entrepreneurship", "build1Text", "הצמחת ארגונים קטנים, יוזמות, רעיונות ואנשים."),
    ("חיזוק וצמיחת ארגונים", "Strengthening and growing organizations", "build2Text", "מענקי צמיחה, ליווי ומדידה לאורך זמן."),
    ("קידום מהלכים אסטרטגיים", "Advancing strategic initiatives", "build3Text", "פרויקטים אסטרטגיים שמובילים לשינוי מערכתי."),
]

# נוסח מורחב מתוך מצגת החזון 2036 ("השלד לחשיבה: מה נבנה"), בלי שמות התוכניות שבסוגריים
CHANNELS_FULL = [
    ("נבנה תשתית לעשייה יזמית ולרעיונות שנרצה לקדם, באמצעות פרס ברלוביץ׳ או מענק אחר, לצד מענקי ליווי שתפקידם להצמיח ארגונים קטנים, יוזמות, רעיונות או אנשים.",
     "We build infrastructure for entrepreneurial work and ideas we want to advance, through the Berelowitz Prize or another grant, alongside mentoring grants meant to grow small organizations, initiatives, ideas or people."),
    ("תשתית לעמותות שזיהינו שהיינו רוצים שיגדלו, בזכות מענקי צמיחה. נמדוד את עצמנו שנה ושלוש שנים מתום המענק: האם הייתה הצלחה למהלכים שביצענו?",
     "Infrastructure for nonprofits we identified as ones we want to grow, through growth grants. We measure ourselves one and three years after the grant ends: were our moves successful?"),
    ("פרויקטים אסטרטגיים שנעמוד מאחורי שינוי מערכתי: חקיקה, תוכנית שהמדינה מאמצת או שמאמצים בעולם. בזכות מענקים מתמשכים ותוכנית בנויה, ונגבה זאת בכנסים ארציים, מידע, מחקרים ותקשורת.",
     "Strategic projects where we stand behind a systemic change: legislation, a program the state adopts, or one adopted worldwide. Through sustained grants and a structured plan, backed by national conferences, information, research and media."),
]

AREAS = [
    ("edu", "חינוך ונוער", "Education and youth",
     "מדריכי נוער, חינוך בלתי פורמלי וחוסן כיתתי, בעיקר ביישובי הצפון וקו העימות.",
     "Youth leaders, informal education and classroom resilience, mainly in northern and border communities.",
     [
         ("בייסקאמפ", "Basecamp", "מדריכי נוער בגליל העליון", "Youth leaders in the Upper Galilee",
          "גיוס, הכשרה וליווי של מדריכי נוער בקהילות קו העימות בתקופת חירום מתמשכת.",
          "Recruiting, training and supporting youth leaders in border communities during a prolonged emergency.",
          "עלייה של כ-30% בהשתתפות בני נוער בפעילויות קהילתיות · 200+ מפגשים · פעילות רציפה ב-10+ קהילות",
          "About 30% rise in youth participation in community activities · 200+ sessions · continuous activity in 10+ communities"),
         ("אקדמיית מצמיחים", "Matzmichim Academy", "ממשבר לצמיחה", "From Crisis to Growth",
          "הכשרת מחנכות ליצירת מרחב כיתתי מצמיח בבתי ספר על יסודיים ביישובי הצפון.",
          "Training homeroom teachers to create a nurturing classroom space in secondary schools in northern communities.",
          "מתוך 258 תלמידים שענו על שאלון: 69% מרגישים שייכים ובטוחים יותר בכיתה · 81% הכירו טוב יותר את חבריהם",
          "Of 258 students surveyed: 69% feel a greater sense of belonging and safety in class · 81% got to know their classmates better"),
         ("המדרשה למנהיגות, מכינה קדם צבאית גליל עליון", "The Leadership Academy, Upper Galilee pre-army academy", "שאגת הנוער", "Sha'agat HaNoar",
          "נוער מוביל נוער: חניכי המכינה משמשים מנטורים ומדריכים לבני נוער בקיבוצי הגליל העליון.",
          "Youth leading youth: academy trainees serve as mentors and leaders for teenagers in Upper Galilee kibbutzim.",
          "200 בני נוער השתתפו · 20 קבוצות קבועות · 10 יישובים קיבלו מענה קבוע",
          "200 teenagers took part · 20 regular groups · 10 communities received regular support"),
         ("קיבוץ דפנה", "Kibbutz Dafna", "גרעין שנת שירות בקיבוץ", "A service-year group in the kibbutz",
          "חמישה מדריכים צעירים השתלבו במערכת החינוך הבלתי פורמלי של הקיבוץ, שהושבתה בזמן הפינוי.",
          "Five young leaders joined the kibbutz's informal education system, which had been shut down during the evacuation.",
          "111 ילדים בכיתות א עד ו · מערכת החינוך פועלת 4 פעמים בשבוע במקום פעמיים",
          "111 children in grades 1 to 6 · activities four times a week instead of twice"),
     ]),
    ("equal", "שוויון הזדמנויות", "Equal opportunity",
     "הכשרה מקצועית, צמצום פערים לימודיים ושילוב חברתי לנוער ולצעירים מהפריפריה החברתית והגיאוגרפית.",
     "Vocational training, closing learning gaps and social inclusion for young people from the social and geographic periphery.",
     [
         ("בית השם", "Beit Hashem", "מעבדת חשמל", "Electricity lab",
          "מעבדת חשמל פעילה לתלמידי תיכון בבית שמש, להתנסות מעשית לצד הלימוד התיאורטי.",
          "A working electricity lab for high-school students in Beit Shemesh, combining hands-on practice with theory.",
          "78 תלמידים · עלייה של 22% בנוכחות בשיעורי המגמה · 87% השלימו בהצלחה פרויקטים מעשיים",
          "78 students · 22% rise in attendance in the track's classes · 87% successfully completed practical projects"),
         ("אור שמחה", "Or Simcha", "צמצום פערים", "Closing gaps",
          "הוראה מתקנת בקבוצות קטנות לילדים בסיכון המתגוררים בפנימייה: קריאה, כתיבה ואיות.",
          "Remedial teaching in small groups for at-risk children living in a residential home: reading, writing and spelling.",
          "שיפור ממוצע של כ-50% במיומנויות הלימודיות, לפי הערכת הצוות המקצועי",
          "An average improvement of about 50% in learning skills, according to the professional staff's assessment"),
         ("מגן המשפחה", "Magen HaMishpacha", "המפגש", "HaMifgash",
          "קבוצה חברתית בבאר שבע לשילוב בני נוער עם ובלי מוגבלויות וילדי עולים.",
          "A social group in Be'er Sheva bringing together teenagers with and without disabilities and children of immigrants.",
          "20 בני נוער באופן קבוע · נוכחות ממוצעת של כ-85% · 26 מפגשים בשנת 2025",
          "20 regular participants · about 85% average attendance · 26 sessions in 2025"),
         ("פורום נראות", "Visibility Forum", "ליווי תעסוקתי ברגישות מגדרית", "Gender-sensitive employment guidance",
          "קורס הכשרה למלוות תעסוקתיות של צעירות במצבי סיכון.",
          "A training course for employment counsellors working with at-risk young women.",
          "8 מלוות תעסוקתיות מ-7 ארגונים עברו הכשרה של 15 שעות",
          "8 counsellors from 7 organizations completed 15 hours of training"),
     ]),
    ("well", "רווחה וחוסן", "Well-being and resilience",
     "תמיכה רגשית וטיפולית לילדים, לצעירים ולמשפחות שנפגעו מהמלחמה וממצבי משבר.",
     "Emotional and therapeutic support for children, young people and families affected by war and crisis.",
     [
         ("פלא יועץ", "Pele Yoetz", "תמיכה וטיפול לבני נוער שחזרו לשלומי", "Support for young people returning to Shlomi",
          "תמיכה טיפולית במשך שלושה חודשים לילדים ולבני נוער שחזרו לשלומי אחרי הפינוי.",
          "Three months of therapeutic support for children and teenagers who returned to Shlomi after the evacuation.",
          "100 ילדים ובני נוער · 94% העידו על חזרה לאיזון נפשי · 98% חשים שייכות לקהילה",
          "100 children and teenagers · 94% reported regaining emotional balance · 98% feel they belong to the community"),
         ("סה״ר, סיוע והקשבה ברשת", "Sahar, Online Support and Listening", "סיירת סה״ר", "The Sahar patrol",
          "הכשרת מתנדבים שמאתרים פוסטים של מצוקה נפשית קשה ברשתות ופונים לכותבים באופן יזום.",
          "Training volunteers who locate posts expressing severe emotional distress online and proactively reach out to the writers.",
          "17 מתנדבים סיימו הכשרה",
          "17 volunteers completed training"),
         ("עמותת ורטיגו למחול", "Vertigo Dance", "מרחב נשימה", "Breathing Space",
          "סדנאות תנועה, אמנות ושיח קבוצתי לנשות מילואימניקים וכוחות הביטחון.",
          "Movement, art and group discussion workshops for partners of reservists and security personnel.",
          "כ-136 נשים השתתפו · שיפור במצב הרגשי של כ-90% מהמשתתפות, לפי משוב אישי",
          "About 136 women took part · about 90% reported improved emotional well-being, according to personal feedback"),
         ("ווסטה צגה", "Wuste Tsega", "טיפול נפשי מותאם תרבות", "Culturally adapted mental health care",
          "טיפול נפשי מותאם תרבות לקהילה האתיופית.",
          "Culturally adapted mental health care for the Ethiopian community.",
          "כ-100 מטופלים · כ-75% השלימו לפחות 8 מפגשי טיפול · כ-60% דיווחו על ירידה במצוקה הנפשית",
          "About 100 clients · about 75% completed at least 8 sessions · about 60% reported reduced distress"),
     ]),
]

STORIES = [
    ("כפר הנוער הדסה נעורים", "Hadassah Neurim Youth Village", "כלביה שיקומית", "Rehabilitation kennel",
     "בני נוער לומדים לטפל, לאמן ולהוביל כלבים נטושים, ותוך כדי כך מפתחים אחריות, ביטחון עצמי ומיומנויות חיים.",
     "Teenagers learn to care for, train and lead abandoned dogs, building responsibility, self-confidence and life skills along the way.",
     "20 חניכות וחניכים · ירידה של 80% בנשירה · 90% דיווחו על שיפור בביטחון העצמי",
     "20 participants · 80% drop in dropout · 90% reported improved self-confidence"),
    ("נירים", "Nirim", "נירים בשכונות נהריה", "Nirim in the neighbourhoods of Nahariya",
     "מפגשי קבוצה שבועיים, ליווי אישי וטיפול באמצעות שטח לבני ובנות נוער משכונות נהריה.",
     "Weekly group sessions, personal mentoring and outdoor therapy for teenagers from Nahariya's neighbourhoods.",
     "30 בני ובנות נוער · עלייה של כ-10% בהתמדה במסגרות חינוכיות · עלייה של כ-15% בציונים",
     "30 teenagers · about 10% rise in persistence in education · about 15% rise in grades"),
    ("עמותת 121 מנוע לשינוי חברתי", "121 Engine for Social Change", "הזנה בבתי הספר", "School meals",
     "הזנה איכותית בבית הספר לנערים ולנערות הסובלים מחוסר ביטחון תזונתי, כדי שיוכלו להתמקד בלימודים.",
     "Quality meals at school for teenagers facing food insecurity, so they can focus on their studies.",
     "לפי סקר הערכה: 67% מהמורים דיווחו על שיפור ברמת הריכוז · 16.7% חזרו לבית הספר בעקבות הארוחות",
     "From an evaluation survey: 67% of teachers reported better concentration · 16.7% returned to school thanks to the meals"),
]

PRIZE_WINNERS = [("עמותת גוונים", "Gvanim"), ("נט״ל", "NATAL"), ("מרכז משאבים", "Community Stress Prevention Center"),
                 ("מדברים ביחד, הורים וילדים", "Medabrim Beyachad")]
PRIZE_COMMEND = [("October 7: Justice Without Borders", "October 7: Justice Without Borders"), ("בית דניאלה", "Beit Daniella"),
                 ("First Line Med", "First Line Med"), ("עמותת עדן", "Eden Association"), ("בשביל המחר", "Bishvil Hamachar"),
                 ("הותיר אחריו חבר.ה", "Hotir Acharav Chavera"), ("מפרשים: ים, אדם, חברה", "Mifrasim"), ("Tut-a-Tet", "Tut-a-Tet")]

GRANTS_HE = "הקרן תומכת בארגונים ובעמותות הפועלים בתחומי המיקוד שלה: מתן הזדמנויות בחינוך לאוכלוסיות מוחלשות, וסיוע לנפגעי מלחמת חרבות ברזל בדגש על לוחמים. הבקשות מוגשות במסגרת קול קורא שהקרן מפרסמת."
GRANTS_EN = "The foundation supports organizations and nonprofits working in its focus areas: educational opportunities for disadvantaged populations, and support for those affected by the Swords of Iron war, with an emphasis on combat soldiers. Requests are submitted through a call for proposals published by the foundation."


def card(o):
    return ('<article class="x-card fu">%s%s%s<p class="x-res">%s</p></article>' % (
        T("h3", o[0], o[1]), T("p", o[2], o[3], "x-proj"), T("p", o[4], o[5]), T("span", o[6], o[7])))


WAY_PHOTOS = ["photos/home-way-1.jpg", "photos/home-way-2.jpg", "photos/way-3-family.jpg"]   # מתוך תמונות השאלון 2026 (עם אישור שימוש): ג׳סטה, הדסה נעורים, ג׳סטה. 28.12: תמונות שלא מופיעות בשום עמוד אחר
WAY_ACC = ["#C68E74", "#AAB19A", "#B79B67"]


def home_way():
    """דרך הפעולה: צילום משמאל, תוכן מימין, שלושה אפיקים שמחליפים צילום, תיאור וצבע."""
    items = ""
    for i, (he, en, key, txt) in enumerate(CHANNELS):
        items += """
        <div class="w2-item%s" data-i="%d">
          <button class="w2-tab" type="button" id="w2-t%d" aria-controls="w2-p%d" aria-expanded="%s">%s<span class="w2-mark" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 9l7 7 7-7"/></svg></span></button>
          <div class="w2-panel" id="w2-p%d" role="region" aria-labelledby="w2-t%d"><div>%s</div></div>
        </div>""" % (" on" if i == 0 else "", i, i, i, "true" if i == 0 else "false", T("span", he, en, "w2-title"), i, i, K("p", key, txt))
    imgs = "".join('<img class="w2-img%s" src="%s" alt="" width="1000" height="1250" loading="lazy" decoding="async">' % (" on" if i == 0 else "", src)
                   for i, src in enumerate(WAY_PHOTOS))
    return """
<!-- ===================== 1 · HOW WE WORK ===================== -->
<section class="x-sec x-way2" id="way" data-acc="0">
  <div class="wrap w2">
    <div class="w2-copy">
      <div class="w2-head fu">""" + T("p", "דרך הפעולה", "How we work", "x-eyebrow") + '<h2 class="x-h2">' + T("span", "שותפות לטווח ארוך.", "Long-term partnership.", "w2-l") + " " + T("span", "שינוי משמעותי.", "Meaningful change.", "w2-l") + "</h2>" + """</div>
      <div class="w2-tabs fu">""" + items + """
      </div>
      <div class="x-end w2-end fu">""" + link("way-v3.html#channels", "לדרך הפעולה", "How we work") + """</div>
    </div>
    <div class="w2-media fu">
      <span class="w2-block" aria-hidden="true"></span>
      <div class="w2-frame">""" + imgs + """</div>
      <svg class="w2-line" viewBox="0 0 900 160" aria-hidden="true"><path pathLength="1" d="M8,96 C150,70 250,112 400,92 C520,76 590,84 640,60 C676,42 704,46 704,78 C704,112 644,112 646,82 C650,50 730,74 800,78 C840,80 866,76 892,70"/></svg>
    </div>
  </div>
  <script>
  (function(){
    var sec=document.currentScript.parentNode,items=sec.querySelectorAll('.w2-item'),imgs=sec.querySelectorAll('.w2-img'),path=sec.querySelector('.w2-line path');
    function pick(i){
      if(+sec.getAttribute('data-acc')===i)return;
      sec.setAttribute('data-acc',i);
      for(var k=0;k<items.length;k++){var on=k===i;items[k].classList.toggle('on',on);items[k].querySelector('.w2-tab').setAttribute('aria-expanded',on?'true':'false');imgs[k].classList.toggle('on',on);}
      path.style.animation='none';void path.getBoundingClientRect();path.style.animation='';
    }
    for(var k=0;k<items.length;k++)(function(i){
      var b=items[i].querySelector('.w2-tab');
      b.addEventListener('click',function(){pick(i)});
      b.addEventListener('focus',function(){pick(i)});
      if(window.matchMedia&&matchMedia('(hover:hover)').matches)items[i].addEventListener('mouseenter',function(){pick(i)});
    })(k);
  })();
  </script>
</section>

"""


FOCUS_PHOTOS = ["photos/focus-1.jpg", "photos/focus-2.jpg", "photos/focus-3.jpg"]   # צבע, מתמונות השאלון 2026: הדסה נעורים, מגרש ביתי, ג׳סטה
FOCUS_DIMS = [(1100, 1375), (1600, 900), (900, 1200)]


def home_focus_mosaic():
    """תחומי המיקוד: פסיפס מגזיני בגריד אחד. ימין: חינוך ונוער בתמונה גדולה. שמאל: שני תחומים זה מעל זה, באותו גובה כולל."""
    def item(i):
        a = AREAS[i]
        return """
        <a class="f2-item f2-%s" href="focus-v3.html#%s">
          <span class="f2-ph"><img src="%s" alt="" width="%d" height="%d" loading="lazy" decoding="async"></span>
          <span class="f2-cap">%s%s<span class="f2-go">%s%s</span></span>
        </a>""" % ("abc"[i], a[0], FOCUS_PHOTOS[i], FOCUS_DIMS[i][0], FOCUS_DIMS[i][1], T("h3", a[1], a[2], "f2-t"),
                   T("span", a[3], a[4], "f2-p"), T("span", "לעמוד התחום", "Go to this area"), ARROW)
    return """
<!-- ===================== 2 · FOCUS AREAS ===================== -->
<section class="x-sec x-focus2" id="focus">
  <div class="wrap">
    <div class="f2-head fu">""" + T("p", "תחומי המיקוד", "Focus areas", "x-eyebrow") + T("h2", "השקעה באנשים ובקהילות.", "Investment in people and communities.", "x-h2") + """
      <svg class="f2-line" viewBox="0 0 900 120" aria-hidden="true"><path pathLength="1" d="M8,78 C150,52 250,94 400,74 C520,58 590,66 640,42 C676,24 704,28 704,60 C704,94 644,94 646,64 C650,32 730,56 800,60 C840,62 866,58 892,52"/></svg>
    </div>
    <div class="f2-grid fu">
      <div class="f2-col">""" + item(0) + """
      </div>
      <div class="f2-col">""" + item(1) + item(2) + """
      </div>
    </div>
  </div>
</section>

"""


# עמוד הבית: מטרת ההשקעה בכל תחום (הנוסח של לירון, 27.12). הדוגמאות נשארות בעמודים הפנימיים.
HOME_GOALS = [
    ("השקעה בחינוך ובילדים ובני נוער, כדי לאפשר להם לממש את יכולותיהם ולעצב את עתידם.",
     "Investing in education and in children and young people, so they can fulfil their potential and shape their future."),
    ("צמצום פערים ופתיחת הזדמנויות להתפתחות ולהשתלבות, ללא תלות בנקודת הפתיחה בחיים.",
     "Narrowing gaps and opening opportunities to grow and take part, regardless of one's starting point in life."),
    ("חיזוק הרווחה האישית והקהילתית והיכולת של אנשים וקהילות להתמודד עם אתגרי החיים.",
     "Strengthening personal and community well-being, and the ability of people and communities to cope with life's challenges."),
]
FOCUS_GO = [("לתחום החינוך", "To education"), ("לתחום ההזדמנות", "To equal opportunity"), ("לתחום הרווחה", "To well-being")]


def home_focus():
    """תחומי המיקוד בעמוד הבית: תערוכה. שלוש כרזות, הנבחרת במרכז וגדולה; לחיצה על כרזה צדדית מחליפה מקומות."""
    import json
    slots = ["center", "right", "left"]
    posters = ""
    for i in range(3):
        a = AREAS[i]
        posters += """
      <button type="button" class="fe-poster" data-i="%d" data-slot="%s" aria-pressed="%s" aria-controls="fe-detail">
        <span class="fe-photo"><img src="%s" alt="" width="%d" height="%d" loading="lazy" decoding="async"></span>
        %s
      </button>""" % (i, slots[i], "true" if i == 0 else "false", FOCUS_PHOTOS[i], FOCUS_DIMS[i][0], FOCUS_DIMS[i][1],
                      T("span", a[1], a[2], "fe-title"))
    data = json.dumps([{"he": HOME_GOALS[i][0], "en": HOME_GOALS[i][1], "goHe": FOCUS_GO[i][0], "goEn": FOCUS_GO[i][1],
                        "url": "focus-v3.html#" + AREAS[i][0]} for i in range(3)], ensure_ascii=False)
    return """
<!-- ===================== 2 · FOCUS AREAS ===================== -->
<section class="x-sec x-focus3" id="focus" data-active="0">
  <div class="wrap">
    <div class="fe-head fu">""" + T("p", "תחומי המיקוד", "Focus areas", "x-eyebrow") + T("h2", "השקעה באנשים ובקהילות.", "Investment in people and communities.", "x-h2") + """</div>
    <div class="fe-stage fu" role="group" """ + 'data-he-label="בחירת תחום מיקוד" aria-label="בחירת תחום מיקוד"' + """>""" + posters + """
    </div>
    <div class="fe-detail fu" id="fe-detail" aria-live="polite">
      """ + T("p", HOME_GOALS[0][0], HOME_GOALS[0][1], "fe-copy") + """
      <a class="fe-more" href="focus-v3.html#edu">""" + T("span", FOCUS_GO[0][0], FOCUS_GO[0][1], "fe-more-t") + """<span class="fe-dot" aria-hidden="true">""" + ARROW + """</span></a>
    </div>
  </div>
  <script>
  (function(){
    var sec=document.currentScript.parentNode,items=""" + data + """;
    var posters=[].slice.call(sec.querySelectorAll('.fe-poster')),copy=sec.querySelector('.fe-copy'),more=sec.querySelector('.fe-more'),label=sec.querySelector('.fe-more-t'),active=0;
    function en(){return document.body.classList.contains('lang-en');}
    function select(i){
      if(i===active)return;
      var old=posters[active],next=posters[i],side=next.getAttribute('data-slot');
      old.setAttribute('data-slot',side);next.setAttribute('data-slot','center');active=i;
      for(var n=0;n<posters.length;n++)posters[n].setAttribute('aria-pressed',n===i?'true':'false');
      sec.setAttribute('data-active',i);
      var it=items[i];
      copy.setAttribute('data-he',it.he);copy.setAttribute('data-en',it.en);copy.textContent=en()?it.en:it.he;
      label.setAttribute('data-he',it.goHe);label.setAttribute('data-en',it.goEn);label.textContent=en()?it.goEn:it.goHe;
      more.setAttribute('href',it.url);
    }
    posters.forEach(function(p,i){p.addEventListener('click',function(){select(i);});});
  })();
  </script>
</section>

"""


# ───────────────────────── עמוד הבית ─────────────────────────
def home_top():
    return """
""" + home_way() + """
""" + home_focus() + """
<!-- ===================== 4 · OUR IMPACT ===================== -->
<section class="x-sec x-impact" id="impact">
  <div class="wrap">
    <div class="x-head fu">
      <div>""" + T("p", "ההשפעה שלנו", "Our impact", "x-eyebrow") + K("h2", "impactTitle", "מצמיחים השפעה לדורות", "x-h2") + """</div>
    </div>
    <div class="x-msg fu">
      """ + K("p", "quote", "מחווה אחת יכולה לשנות מסלול חיים שלם.\nברי ברלוביץ׳ ידע זאת מניסיון חייו.\nהאמונה הזו מנחה את דרכנו עד היום.") + """
      """ + link("impact-v3.html", "לתוצאות ולסיפורי העשייה", "Results and stories", "x-link x-light") + """
    </div>
  </div>
</section>
"""


def home_grants():
    # 28.12 (לפי לירון): פס צר, משפט אחד וכפתור
    return """
<!-- ===================== 7 · GRANTS ===================== -->
<style>
.x-callbar{background:#AAB19A;padding:clamp(22px,2.4vw,38px) 0!important}
.x-callbar .wrap{display:flex;align-items:center;justify-content:space-between;gap:clamp(16px,3vw,48px);flex-wrap:wrap}
.x-callbar-t{font-family:var(--serif);font-weight:300;font-size:clamp(24px,2.6vw,44px);line-height:1.2;letter-spacing:-.03em;color:var(--purple);margin:0}
body.lang-en .x-callbar-t{font-family:'Cormorant Garamond',serif;font-weight:500;letter-spacing:-.01em}
.x-callbar .x-end{margin:0}
</style>
<section class="x-callbar" id="grants">
  <div class="wrap fu">
    """ + T("p", "קול קורא יעלה במהלך חודש מרץ 2027", "A call for proposals will open during March 2027", "x-callbar-t") + """
    <div class="x-end">""" + link("call-v3.html", "לקול הקורא", "To the call", "x-link x-fill") + """</div>
  </div>
</section>

"""


# ───────────────────────── העמודים הפנימיים ─────────────────────────
def _top(eyebrow_he, eyebrow_en, he, en, lead=""):
    return """<section class="gr x-top" id="top">
  <div class="wrap">
    <p class="gr-eyebrow">""" + T("span", eyebrow_he, eyebrow_en) + """</p>
    """ + T("h1", he, en) + lead + """
  </div>
</section>
"""


def _sec(_id, eyebrow, h2, body, cls=""):
    return """<section class="x-sec x-in%s" id="%s">
  <div class="wrap">
    <div class="x-head fu"><div>%s%s</div></div>
    %s
  </div>
</section>
""" % ((" " + cls) if cls else "", _id, eyebrow, h2, body)


def page_vision():
    unique = [
        (T("h3", "פתרונות ברי קיימא", "Sustainable solutions"), T("p", "ארוכי טווח, לאתגרים חברתיים עמוקים.", "Long-term answers to deep social challenges.")),
        (T("h3", "אנשים שמובילים שינוי", "People who lead change"), T("p", "נשקיע במי שמוביל שינוי.", "We invest in those who lead change.")),
        (T("h3", "מקומות שנשארים מאחור", "Places left behind"), T("p", "נגיע לאוכלוסייה ולמקומות שנשארים מאחור.", "We reach populations and places that are left behind.")),
        (T("h3", "תשתיות שנשארות", "Infrastructure that endures"), T("p", "שימשיכו להשפיע גם אחרי שנסיים לתמוך.", "That keeps having impact even after our support ends.")),
        (T("h3", "מורשת ברי ברלוביץ׳", "Barry Berelowitz's legacy"), T("p", "נשמר את המורשת של ברי ברלוביץ׳.", "We preserve the legacy of Barry Berelowitz.")),
    ]
    aims = nums([
        ("100+", "ארגונים חזקים ומקצועיים", "strong, professional organizations"),
        ("100K+", "בוגרים, צעירים וצעירות שחוו הזדמנות בזכות הקרן", "graduates and young people who experienced opportunity thanks to the foundation"),
    ], "x-two") + T("p", "קידום החינוך בפריפריה, בהשפעה ארוכת טווח על מדינת ישראל.", "Advancing education in the periphery, with long-term impact on the State of Israel.", "x-lead x-after fu")
    return (_top("על הקרן", "About the Foundation", "החזון והערכים", "Vision and values",
                 T("p", "ביחד עם שותפים, לחזק אנשים וארגונים ליצירת שינוי חברתי, למען שינוי שנשאר לאורך זמן.",
                   "Together with partners, to strengthen people and organizations for long-lasting social change.", "x-big x-lead-top"))
            + """<section class="x-sec x-in x-vision" id="statement"><div class="wrap">""" + T("p", "החזון", "Our vision", "x-eyebrow fu")
            + K("p", "statement", "אנו משקיעים באנשים וברעיונות היום, כדי שקהילות יוכלו לפרוח מחר, ולדורות הבאים.", "x-big fu") + """</div></section>
"""
            + _sec("aims", T("p", "חזון 2036", "Vision 2036", "x-eyebrow"),
                   T("h2", "לאן אנחנו שואפים", "Where we aim", "x-h2")
                   + T("p", "אלה שאיפות לעשר השנים הבאות, ולא תוצאות שכבר הושגו.", "These are aspirations for the next ten years, not results already achieved.", "x-note"),
                   aims, "x-tint")
            + _sec("unique", T("p", "חזון 2036", "Vision 2036", "x-eyebrow"),
                   T("h2", "מה יהיה הייחוד שלנו", "What will make us unique", "x-h2"), rows(unique)),
            "החזון והערכים", "Vision and values", "story-v3.html")


# עמוד החזון והערכים לפי ההדמיה של לירון (27.12). עד לאישור שלה הוא יוצא כ-vision-preview.html.
VISION_MAG_CSS = """<style>
#vz{direction:rtl;color:var(--purple);background:var(--ivory)}
body.lang-en #vz{direction:ltr}
#vz h1,#vz h2,#vz h3,#vz p{margin:0}
#vz h1,#vz h2,#vz h3{font-family:var(--serif);letter-spacing:-.035em}
body.lang-en #vz h1,body.lang-en #vz h2,body.lang-en #vz h3,body.lang-en .vz-end a{font-family:'Cormorant Garamond',Georgia,serif;letter-spacing:-.01em}
.vz-hero{background:var(--purple);color:var(--ivory);padding:clamp(48px,5.4vw,104px) var(--gutter) clamp(44px,4.8vw,92px)!important;margin:0}
.vz-title{display:flex;align-items:center;gap:14px;margin-bottom:clamp(30px,3.6vw,66px)!important;font-family:var(--sans);font-size:clamp(15px,1.1vw,19px);font-weight:600;letter-spacing:.04em}
.vz-title::before{content:"";height:1px;width:44px;background:#B79B67}
.vz-hero h1{font-size:clamp(30px,5vw,96px);font-weight:300;line-height:1.3;color:var(--ivory)}
.vz-line{display:block}
.vz-hero h1 em{font-style:normal;color:#AAB19A;font-weight:400}
.vz-last{display:flex;align-items:center;gap:clamp(14px,2vw,36px);color:#B79B67;font-size:1.14em}
.vz-pen{flex:1;min-width:0;height:.95em;overflow:visible;transform:scaleX(-1);animation:vzPen 1.8s cubic-bezier(.4,0,.2,1) .35s both}
body.lang-en .vz-pen{transform:none}
.vz-pen path{fill:none;stroke:#B79B67;stroke-width:1.6;stroke-linecap:round;vector-effect:non-scaling-stroke}
@keyframes vzPen{from{clip-path:inset(-20% 100% -20% 0)}to{clip-path:inset(-20% 0 -20% 0)}}
@media(prefers-reduced-motion:reduce){.vz-pen{animation:none}}
@keyframes vzGrow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.vz-sub{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;margin-top:clamp(28px,3vw,56px)}
.vz-sub p{max-width:32em;font-size:clamp(17px,1.6vw,28px);line-height:1.55}
.vz-scroll{color:#B79B67;height:56px;width:56px;border:1px solid #B79B67;border-radius:50%;display:flex;align-items:center;justify-content:center;flex-shrink:0;transition:background .3s ease,color .3s ease}
.vz-scroll:hover{background:#B79B67;color:var(--purple)}
.vz-scroll:focus-visible{outline:2px solid var(--ivory);outline-offset:3px}
.vz-scroll svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.6;transform:rotate(-90deg)}
.vz-horizon{display:grid;grid-template-columns:.87fr 1.13fr;min-height:min(64vh,640px);padding:0!important;scroll-margin-top:62px}
.vz-year{background:#AAB19A;display:flex;flex-direction:column;justify-content:space-between;gap:20px;padding:clamp(34px,3.8vw,72px) var(--gutter) clamp(30px,3.2vw,60px);min-width:0}
.vz-year h2{font-size:clamp(26px,2.8vw,52px);font-weight:400;line-height:1.2}
.vz-date{font-family:'Heebo',sans-serif;font-size:clamp(84px,14vw,280px);font-weight:300;letter-spacing:-.08em;direction:ltr;line-height:.98;display:block;text-align:right;white-space:nowrap;font-variant-numeric:lining-nums}
body.lang-en .vz-date{text-align:left}
.vz-year p{font-size:clamp(16px,1.2vw,21px);font-weight:600;line-height:1.4;max-width:17em}
.vz-targets{padding:clamp(34px,3.8vw,72px) var(--gutter) clamp(30px,3.2vw,60px);display:flex;flex-direction:column;gap:clamp(16px,1.8vw,32px);min-width:0;justify-content:center}
.vz-target{display:grid;grid-template-columns:minmax(130px,1fr) 1fr;align-items:center;gap:clamp(16px,2vw,40px);padding:10px 0 clamp(16px,1.8vw,30px);border-bottom:1px solid var(--purple)}
.vz-target strong{font-family:'Heebo',sans-serif;font-weight:300;font-size:clamp(40px,6vw,120px);line-height:1.1;letter-spacing:-.065em;direction:ltr;white-space:nowrap;text-align:right;font-variant-numeric:lining-nums}
body.lang-en .vz-target strong{text-align:left}
.vz-target p{font-size:clamp(16px,1.6vw,28px);line-height:1.4;font-weight:500}
.vz-targets>p{font-size:clamp(18px,1.6vw,28px);line-height:1.4;max-width:26em}
.vz-targets>p strong{font-weight:700}
.vz-principles{padding:clamp(54px,6vw,116px) var(--gutter) clamp(58px,6.4vw,124px)!important;display:grid;grid-template-columns:.79fr 1.21fr;gap:7%;align-items:start;border-top:1px solid #AAB19A;scroll-margin-top:62px}
.vz-pintro h2{font-size:clamp(34px,4.4vw,86px);font-weight:300;line-height:1.25;max-width:7.5em;margin-bottom:clamp(20px,2vw,36px)!important}
.vz-pintro::after{content:"";display:block;width:72px;height:4px;background:#C68E74}
.vz-list{list-style:none;margin:0;padding:0;display:grid}
.vz-list li{display:grid;grid-template-columns:40px 1fr;gap:16px;border-top:1px solid var(--purple);padding:clamp(18px,1.9vw,34px) 0}
.vz-list li:last-child{border-bottom:1px solid var(--purple)}
.vz-list li::before{content:"";width:22px;height:22px;margin-top:.35em;border:1px solid #B79B67;border-radius:50%;transition:background .25s ease}
.vz-list li:hover::before{background:#B79B67}
.vz-list h3{font-size:clamp(22px,2.3vw,42px);line-height:1.25;font-weight:400;margin-bottom:6px!important}
.vz-list p{font-size:clamp(16px,1.25vw,21px);line-height:1.55}
.vz-end{display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap;padding:clamp(28px,3.2vw,58px) var(--gutter)!important;background:var(--purple);color:var(--ivory);border-bottom:1px solid #B79B67}
.vz-end a{display:inline-flex;align-items:center;gap:18px;font-family:var(--serif);font-weight:400;font-size:clamp(19px,2vw,36px);line-height:1.35;color:var(--ivory);text-decoration:none;transition:gap .35s ease}
.vz-end a:hover{gap:28px}
.vz-end a svg{width:clamp(20px,1.6vw,28px);height:auto;fill:none;stroke:#B79B67;stroke-width:1.6}
body.lang-en .vz-end a svg{transform:scaleX(-1)}
@media(max-width:800px){
.vz-horizon{grid-template-columns:1fr;min-height:0}
.vz-year{display:grid;grid-template-columns:1fr auto;align-items:center;gap:8px 14px}
.vz-year h2{grid-column:1}.vz-date{grid-column:2;grid-row:1/3;font-size:clamp(66px,19vw,130px)}.vz-year p{grid-column:1;font-size:15px}
.vz-target{grid-template-columns:1fr 1fr}
.vz-principles{grid-template-columns:1fr;gap:26px}
.vz-pintro h2{max-width:none}
.vz-list li{grid-template-columns:28px 1fr;gap:10px}
.vz-list li::before{width:18px;height:18px}
.vz-scroll{width:48px;height:48px}
}
@media(prefers-reduced-motion:reduce){#vz *,#vz *::after{animation:none!important;transition:none!important}}
</style>
"""


def page_vision_mag(name="vision-v3.html"):
    # 28.12 (לפי לירון): "מה מנחה אותנו", בלשון הווה, ועיצוב חדש לחלק הזה
    guide = [("פתרונות בני קיימא", "Sustainable solutions", "ארוכי טווח, לאתגרים חברתיים עמוקים.", "Long-term answers to deep social challenges."),
             ("אנשים שמובילים שינוי", "People who lead change", "משקיעים במי שמוביל שינוי.", "We invest in those who lead change."),
             ("מקומות שנשארים מאחור", "Places left behind", "מגיעים לאוכלוסיות ולמקומות שנשארים מאחור.", "We reach populations and places that are left behind."),
             ("תשתיות שנשארות", "Infrastructure that endures", "שממשיכות להשפיע גם אחרי שסיימנו לתמוך.", "That keeps having impact even after our support ends."),
             ("מורשת ברי ברלוביץ׳", "Barry Berelowitz's legacy", "שומרים על המורשת של ברי ברלוביץ׳.", "We preserve the legacy of Barry Berelowitz.")]
    tones = ["#AAB19A", "#C68E74", "#B79B67", "#AAB19A", "#352D4A;--ink:#F3F0E8"]
    lst = "".join('<li style="--tone:%s"><span class="vz-n" aria-hidden="true">0%d</span>%s%s</li>' % (tones[i], i + 1, T("h3", a, b), T("p", c, d))
                  for i, (a, b, c, d) in enumerate(guide))
    # 28.12 (לפי לירון): העמוד היה כולו סגול. החלק הזה עובר לרקע בהיר עם חמישה כרטיסים צבעוניים, כדי להפריד בין החלקים.
    return (VISION_MAG_CSS + """<style>
#vz .vz-principles{display:block;background:var(--ivory);color:var(--purple);border-top:0}
#vz .vz-pintro{display:flex;align-items:center;gap:clamp(18px,2.4vw,44px);margin-bottom:clamp(30px,3.6vw,64px)}
#vz .vz-pintro::after{display:none}
#vz .vz-pintro h2{max-width:none;margin:0!important;color:var(--purple);white-space:nowrap;font-size:clamp(34px,4.6vw,88px)}
.vz-pen2{flex:1;min-width:0;height:clamp(40px,4.6vw,84px);overflow:visible;transform:scaleX(-1)}
body.lang-en .vz-pen2{transform:none}
.vz-pen2 path{fill:none;stroke:#B79B67;stroke-width:1.8;stroke-linecap:round;vector-effect:non-scaling-stroke}
#vz .vz-list{grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(10px,1.1vw,20px);border:0}
#vz .vz-list li{display:flex;flex-direction:column;gap:12px;border:0;background:var(--tone);color:var(--ink,#352D4A);padding:clamp(22px,2.2vw,40px) clamp(16px,1.6vw,30px) clamp(26px,2.6vw,46px);min-height:clamp(260px,23vw,400px);position:relative;transition:transform .45s cubic-bezier(.2,.7,.2,1),box-shadow .45s ease}
#vz .vz-list li:nth-child(even){margin-top:clamp(0px,2.4vw,44px)}
#vz .vz-list li::before{display:none}
#vz .vz-list li:hover{transform:translateY(-8px);box-shadow:0 26px 44px rgba(53,45,74,.18)}
.vz-n{font-family:'Heebo',sans-serif;font-weight:300;font-size:clamp(34px,3.4vw,64px);line-height:1;letter-spacing:-.05em;color:inherit;opacity:.7;direction:ltr;text-align:start;margin-bottom:auto}
body.lang-en .vz-n{text-align:left}
#vz .vz-list h3{font-size:clamp(22px,2vw,38px);line-height:1.2;font-weight:400;margin:0!important;color:inherit}
#vz .vz-list p{font-size:clamp(15px,1.1vw,19px);line-height:1.55;color:inherit}
@media(max-width:1100px){#vz .vz-list{grid-template-columns:repeat(2,minmax(0,1fr))}#vz .vz-list li{min-height:200px}#vz .vz-list li:nth-child(even){margin-top:0}}
@media(max-width:620px){#vz .vz-list{grid-template-columns:1fr}#vz .vz-list li{min-height:0;gap:8px}.vz-n{margin-bottom:6px}#vz .vz-pintro h2{white-space:normal}.vz-pen2{display:none}}
</style>
<div id="vz">
<section class="vz-hero" id="top">
  """ + T("p", "החזון והערכים", "Vision and values", "vz-title") + """
  <h1 id="statement"><span class="vz-line">""" + T("span", "אנו משקיעים באנשים וברעיונות", "We invest in people and ideas") + " <em>" + T("span", "היום,", "today,") + """</em></span>
  <span class="vz-line">""" + T("span", "כדי שקהילות יוכלו לפרוח", "so that communities can thrive") + " <em>" + T("span", "מחר,", "tomorrow,") + """</em></span>
  """ + '<span class="vz-last">' + T("span", "ולדורות הבאים.", "and for generations to come.") + '<svg class="vz-pen" viewBox="0 0 600 120" preserveAspectRatio="none" aria-hidden="true"><path d="M4,74 C70,38 130,104 210,70 C262,48 296,12 314,50 C330,86 294,112 284,78 C274,44 332,42 384,64 C452,92 522,44 596,62"/></svg></span>' + """</h1>
  <div class="vz-sub">""" + T("p", "יחד עם שותפים, אנו מחזקים אנשים וארגונים כדי ליצור שינוי חברתי שנשאר לאורך זמן.",
                               "Together with partners, we strengthen people and organizations to create social change that lasts.")
            + '<a href="#unique" class="vz-scroll" aria-label="מה ינחה אותנו בדרך">' + ARROW + """</a></div>
</section>
<section class="vz-principles" id="unique">
  <div class="vz-pintro fu">""" + T("h2", "מה מנחה אותנו בדרך?", "What guides us along the way?") + '<svg class="vz-pen2" viewBox="0 0 600 120" preserveAspectRatio="none" aria-hidden="true"><path d="M4,74 C70,38 130,104 210,70 C262,48 296,12 314,50 C330,86 294,112 284,78 C274,44 332,42 384,64 C452,92 522,44 596,62"/></svg>' + """</div>
  <ul class="vz-list fu">""" + lst + """</ul>
</section>
</div>
""", "החזון והערכים", "Vision and values", "story-v3.html")


WAY3_ARROW = '<svg class="w3-arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6L6 18M6 8v10h10" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="square"/></svg>'

WAY3_PATHS = [
    ("טיפוח יוזמות חדשות, רעיונות ואנשים בתחילת דרכם, והנחת תשתית לצמיחתם.",
     "Nurturing new initiatives, ideas and people at the start of their journey, and laying the groundwork for their growth.",
     "פרס ברלוביץ׳, מענקים ומענקי ליווי.", "The Berelowitz Prize, grants and mentoring grants."),
    ("תמיכה בעמותות בעלות פוטנציאל לצמיחה. במסגרת הגישה, הקרן מתכננת לבחון את הצלחת המהלכים שנה ושלוש שנים מתום המענק.",
     "Support for nonprofits with potential for growth. As part of this approach, the foundation plans to review the success of its moves one year and three years after the grant ends.",
     "מענקי צמיחה, ליווי ומדידה לאורך זמן.", "Growth grants, mentoring and measurement over time."),
    ("חתירה לקידום מהלכים אסטרטגיים לשינוי מערכתי, למשל באמצעות חקיקה או אימוץ תוכניות.",
     "Working to advance strategic initiatives for systemic change, for example through legislation or the adoption of programs.",
     "מענקים מתמשכים, תוכנית עבודה, מחקר, מידע, כנסים ותקשורת.", "Sustained grants, a work plan, research, information, conferences and media."),
]

WAY3_CSS = """<style>
.w3-open,.w3-deep,.w3-methods,.w3-cta{direction:rtl;color:var(--purple)}
body.lang-en .w3-open,body.lang-en .w3-deep,body.lang-en .w3-methods,body.lang-en .w3-cta{direction:ltr}
.w3-open{padding:0!important;margin:0;display:grid;grid-template-columns:1.06fr .94fr;align-items:stretch;min-height:min(78vh,820px);background:var(--ivory)}
.w3-intro{padding:clamp(48px,6vw,110px) var(--gutter);display:flex;flex-direction:column;justify-content:center;gap:clamp(18px,1.8vw,30px)}
.w3-crumb{font-family:var(--sans);font-size:15px;font-weight:600;letter-spacing:.05em;margin:0}
.w3-intro h1{font-family:var(--serif);font-size:clamp(46px,6.3vw,124px);font-weight:300;line-height:1.1;letter-spacing:-.035em;margin:0}
.w3-intro h1 span{display:block}
.w3-intro h1 .w3-strong{font-weight:500}
.w3-intro .w3-lead{font-size:clamp(17px,1.5vw,25px);line-height:1.7;max-width:30em;margin:0}
.w3-model{background:var(--purple);color:var(--ivory);padding:clamp(40px,5vw,90px) var(--gutter);display:flex;flex-direction:column;justify-content:center;min-width:0;position:relative;overflow:hidden}
.w3-model::before{content:"";position:absolute;top:50%;inset-inline-start:-90px;height:min(70%,460px);width:280px;transform:translateY(-50%) rotate(-16deg);border:1px solid #B79B67;border-radius:50%;pointer-events:none}
body.lang-en .w3-model::before{transform:translateY(-50%) rotate(16deg)}
.w3-model-title{font-family:var(--sans);font-size:clamp(15px,1.1vw,19px);font-weight:400;margin:0 0 clamp(10px,1vw,18px);position:relative}
.w3-routes{display:flex;flex-direction:column;position:relative}
.w3-route{--route:#C68E74;appearance:none;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:16px;align-items:center;text-align:start;width:100%;padding:clamp(18px,2vw,34px) 0 clamp(16px,1.8vw,30px);background:none;border:0;border-bottom:1px solid #F3F0E8;font-family:inherit;color:var(--ivory);cursor:pointer;transition:transform .35s ease}
.w3-route:nth-child(2){--route:#AAB19A}
.w3-route:nth-child(3){--route:#B79B67;border-bottom:0}
.w3-route:focus-visible{outline:2px solid var(--route);outline-offset:6px}
.w3-route:hover{transform:translateX(-6px)}
body.lang-en .w3-route:hover{transform:translateX(6px)}
.w3-route-label{font-family:var(--serif);font-size:clamp(23px,2.7vw,52px);font-weight:300;line-height:1.25;letter-spacing:-.02em;display:block}
.w3-track{display:block;height:3px;background:var(--route);width:24%;margin-top:clamp(10px,1vw,16px);transition:width .5s ease}
.w3-route:hover .w3-track,.w3-route:focus-visible .w3-track,.w3-route[aria-pressed="true"] .w3-track{width:100%}
.w3-arrow{width:clamp(24px,2.2vw,38px);height:auto;color:var(--route)}
body.lang-en .w3-arrow{transform:scaleX(-1)}
.w3-deep{background:var(--ivory);padding:clamp(60px,7vw,130px) var(--gutter) clamp(64px,7.5vw,140px);scroll-margin-top:62px}
.w3-deep-head{display:grid;grid-template-columns:1fr 1fr;gap:clamp(24px,4vw,70px);align-items:end;margin-bottom:clamp(30px,3.6vw,64px)}
.w3-deep h2,.w3-methods h2{font-family:var(--serif);font-size:clamp(32px,4vw,76px);font-weight:300;line-height:1.15;letter-spacing:-.03em;margin:0}
.w3-deep-head p{font-size:clamp(17px,1.35vw,23px);line-height:1.6;max-width:26em;margin:0}
.w3-paths{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-bottom:1px solid #352D4A}
.w3-path{--route:#C68E74;display:flex;flex-direction:column;gap:clamp(16px,1.6vw,28px);border-top:5px solid var(--route);padding:clamp(24px,2.4vw,44px) clamp(18px,2vw,40px) clamp(26px,2.6vw,46px);min-width:0;transition:background .5s ease;scroll-margin-top:110px;outline:1px solid transparent;outline-offset:-1px}
.w3-path:nth-child(2){--route:#AAB19A}
.w3-path:nth-child(3){--route:#B79B67}
.w3-path+.w3-path{border-inline-start:1px solid #AAB19A}
.w3-path.w3-selected{background:color-mix(in srgb,var(--route) 16%,#F3F0E8);outline-color:var(--route)}
.w3-path h3{font-family:var(--serif);font-size:clamp(25px,2.7vw,50px);font-weight:400;line-height:1.18;letter-spacing:-.025em;min-height:2.4em;max-width:7.2em;margin:0}
.w3-path>p{font-size:clamp(16px,1.25vw,21px);line-height:1.68;flex:1;margin:0}
.w3-tools{border-top:1px solid var(--route);padding-top:clamp(13px,1.2vw,20px);min-height:5.6em;font-size:clamp(15px,1.15vw,19px);line-height:1.55}
.w3-tools strong{display:block;font-weight:700;font-size:clamp(13px,.95vw,16px);letter-spacing:.04em;margin-bottom:5px}
.w3-methods{background:#AAB19A;padding:clamp(54px,6vw,112px) var(--gutter);display:grid;grid-template-columns:.9fr 1.1fr;gap:clamp(30px,7vw,140px);align-items:center}
.w3-method-intro{display:flex;flex-direction:column;gap:clamp(12px,1.2vw,20px)}
.w3-method-intro p{font-size:clamp(17px,1.35vw,23px);line-height:1.6;max-width:20em;margin:0}
.w3-method-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 clamp(20px,3vw,54px);list-style:none;padding:0;margin:0}
.w3-method-list li{padding:clamp(14px,1.5vw,24px) 0;border-bottom:1px solid #352D4A;display:flex;align-items:center;gap:12px;font-size:clamp(16px,1.3vw,22px);font-weight:500;line-height:1.4}
.w3-method-list li::before{content:"";width:18px;height:2px;background:#352D4A;flex-shrink:0}
.w3-cta{background:var(--purple);color:var(--ivory);padding:clamp(30px,3.4vw,60px) var(--gutter);display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;border-bottom:1px solid #B79B67}
.w3-cta b{font-family:var(--serif);font-weight:300;font-size:clamp(24px,2.8vw,50px);letter-spacing:-.02em}
.w3-cta a{display:inline-flex;gap:14px;align-items:center;font-size:clamp(16px,1.25vw,21px);font-weight:600;padding:8px 0;border-bottom:1px solid #B79B67;color:var(--ivory);text-decoration:none;transition:gap .35s ease}
.w3-cta a:hover{gap:22px}
.w3-cta a svg{width:20px;height:auto;fill:none;stroke:currentColor;stroke-width:1.6}
body.lang-en .w3-cta a svg{transform:scaleX(-1)}
body.lang-en .w3-intro h1,body.lang-en .w3-route-label,body.lang-en .w3-deep h2,body.lang-en .w3-methods h2,body.lang-en .w3-path h3,body.lang-en .w3-cta b{font-family:'Cormorant Garamond',Georgia,serif;letter-spacing:-.01em}
body.lang-en .w3-intro h1{font-weight:400}
body.lang-en .w3-intro h1 .w3-strong{font-weight:600}
body.lang-en .w3-path h3{max-width:9em;font-weight:500}
@media(max-width:900px){
.w3-open,.w3-deep-head,.w3-methods{grid-template-columns:1fr}
.w3-open{min-height:0}
.w3-intro{padding-block:44px 48px}
.w3-model{padding-block:36px 40px}
.w3-deep-head{gap:12px;align-items:start}
.w3-paths{grid-template-columns:1fr;border-bottom:0}
.w3-path{padding:22px 0 30px;gap:12px}
.w3-path.w3-selected{padding-inline:16px}
.w3-path+.w3-path{border-inline-start:0}
.w3-path h3{min-height:0;max-width:none}
.w3-tools{min-height:0}
.w3-methods{gap:22px}
}
@media(max-width:520px){.w3-method-list{gap:0 16px}.w3-method-list li{font-size:15px;gap:8px}.w3-method-list li::before{width:12px}}
@media(prefers-reduced-motion:reduce){.w3-route,.w3-track,.w3-path,.w3-cta a{transition:none!important}.w3-route:hover{transform:none!important}}
</style>
"""

WAY3_JS = """<script>(function(){var r=[].slice.call(document.querySelectorAll('.w3-route')),p=[].slice.call(document.querySelectorAll('.w3-path'));
r.forEach(function(b,i){b.addEventListener('click',function(){p.forEach(function(x,j){x.classList.toggle('w3-selected',i===j)});
r.forEach(function(x,j){x.setAttribute('aria-pressed',String(i===j))});
var calm=matchMedia('(prefers-reduced-motion: reduce)').matches,tall=p[i].offsetHeight>innerHeight-180;
p[i].scrollIntoView({behavior:calm?'auto':'smooth',block:tall?'start':'center'});});});})();</script>
"""


def page_way():
    do = [("מענקים אסטרטגיים", "Strategic grants"), ("ידע וכלים לצמיחה", "Knowledge and tools for growth"),
          ("תשתיות ארוכות טווח", "Long-term infrastructure"), ("מרחב לחדשנות ולניסוי", "Room for innovation and experimentation"),
          ("מדידה ולמידה", "Measurement and learning"), ("חיבורים בין אנשים", "Connections between people")]
    routes = "".join(
        '<button class="w3-route" type="button" aria-controls="w3-path-%d" aria-pressed="false"><span>%s<span class="w3-track"></span></span>%s</button>'
        % (i + 1, T("span", c[0], c[1], "w3-route-label"), WAY3_ARROW) for i, c in enumerate(CHANNELS))
    paths = "".join(
        '<article class="w3-path fu" id="w3-path-%d">%s%s<div class="w3-tools">%s%s</div></article>'
        % (i + 1, T("h3", c[0], c[1]), T("p", f[0], f[1]), T("strong", "כלי התמיכה", "Support tools"), T("span", f[2], f[3]))
        for i, (c, f) in enumerate(zip(CHANNELS, WAY3_PATHS)))
    return (WAY3_CSS + """<section class="w3-open" id="top">
  <div class="w3-intro">
    """ + T("p", "דרך הפעולה", "How we work", "w3-crumb") + """
    <h1>""" + T("span", "מענקים הם רק", "Grants are only") + T("span", "ההתחלה.", "the beginning.", "w3-strong") + """</h1>
    """ + T("p", "אנחנו מחזקים אנשים וארגונים כדי ליצור שינוי חברתי שנשאר לאורך זמן, באמצעות מענקים אסטרטגיים, שותפויות, למידה ומדידה.",
            "We strengthen people and organizations to create social change that lasts, through strategic grants, partnerships, learning and measurement.", "w3-lead") + """
  </div>
  <div class="w3-model">
    """ + T("p", "שלושה אפיקי פעולה", "Three avenues of action", "w3-model-title") + """
    <div class="w3-routes">""" + routes + """</div>
  </div>
</section>
<section class="w3-deep" id="channels">
  <div class="w3-deep-head fu">""" + T("h2", "כך אנחנו פועלים", "This is how we work")
            + T("p", "מתאימים את אופי התמיכה לצרכים של יוזמות, ארגונים ומהלכים מערכתיים.",
                "We match the kind of support to the needs of initiatives, organizations and systemic efforts.") + """</div>
  <div class="w3-paths">""" + paths + """</div>
</section>
<section class="w3-methods" id="approach">
  <div class="w3-method-intro fu">""" + T("h2", "שותפות לטווח ארוך.", "Long-term partnership.")
            + T("p", "הכלים שמלווים את שלושת אפיקי הפעולה.", "The tools that accompany the three avenues of action.") + """</div>
  <ul class="w3-method-list fu">""" + "".join(T("li", he, en) for he, en in do) + """</ul>
</section>
<section class="w3-cta">""" + T("b", "מהדרך אל העשייה.", "From the way to the work.")
            + '<a href="impact-v3.html">' + T("span", "ההשפעה שלנו", "Our impact") + ARROW + """</a></section>
""" + WAY3_JS,
            "דרך הפעולה", "How we work", "way-v3.html")


# עמוד תחומי המיקוד כמגזין אינטראקטיבי (27.12, לפי ההדמיה של לירון).
# הנתון על היקף הפוסטים של סה״ר נשאר בחוץ עד לאימות.
def _fs(org, title, text, number, unit, extra, tab=None):
    return {"org": org, "tab": tab or org, "title": title, "text": text, "number": number, "unit": unit, "extra": extra}


FOCUS_MAG = [
    {"id": "edu", "tone": "#AAB19A", "photo": FOCUS_PHOTOS[0], "pos": "50% 30%",
     "he": {"name": "חינוך ונוער", "desc": "מדריכי נוער, חינוך בלתי פורמלי וחוסן כיתתי, בעיקר ביישובי הצפון ובקהילות קו העימות.", "stories": [
         _fs("קיבוץ דפנה", "מחזירים את החינוך לקהילה", "חמישה מדריכי שנת שירות השתלבו במערכת החינוך הבלתי פורמלי של הקיבוץ, שהושבתה בזמן הפינוי.", "111", "ילדים בכיתות א׳ עד ו׳", "המערכת פועלת 4 פעמים בשבוע במקום פעמיים."),
         _fs("בייסקאמפ", "מדריכי נוער בגליל העליון", "גיוס, הכשרה וליווי של מדריכי נוער בקהילות קו העימות בתקופת חירום מתמשכת.", "30%", "עלייה בקירוב בהשתתפות בני נוער בפעילויות קהילתיות", "200+ מפגשים · פעילות רציפה ב-10+ קהילות."),
         _fs("אקדמיית מצמיחים", "ממשבר לצמיחה", "הכשרת מחנכות ליצירת מרחב כיתתי מצמיח בבתי ספר על יסודיים ביישובי הצפון.", "69%", "מרגישים שייכים ובטוחים יותר בכיתה", "מתוך 258 תלמידים שענו על שאלון · 81% הכירו טוב יותר את חבריהם."),
         _fs("המדרשה למנהיגות, מכינת גליל עליון", "שאגת הנוער", "חניכי המכינה משמשים מנטורים ומדריכים לבני נוער בקיבוצי הגליל העליון.", "200", "בני נוער השתתפו", "20 קבוצות קבועות · 10 יישובים קיבלו מענה קבוע.", "מכינת גליל עליון")]},
     "en": {"name": "Education and youth", "desc": "Youth leaders, informal education and classroom resilience, mainly in northern and border communities.", "stories": [
         _fs("Kibbutz Dafna", "Bringing education back to the community", "Five service-year leaders joined the kibbutz's informal education system, which had been shut down during the evacuation.", "111", "children in grades 1 to 6", "Activities run four times a week instead of twice."),
         _fs("Basecamp", "Youth leaders in the Upper Galilee", "Recruiting, training and supporting youth leaders in border communities during a prolonged emergency.", "30%", "approximate rise in youth participation in community activities", "200+ sessions · continuous activity in 10+ communities."),
         _fs("Matzmichim Academy", "From Crisis to Growth", "Training homeroom teachers to create a nurturing classroom space in secondary schools in northern communities.", "69%", "feel a greater sense of belonging and safety in class", "Of 258 students who answered a survey · 81% got to know their classmates better."),
         _fs("The Leadership Academy, Upper Galilee pre-army academy", "Sha'agat HaNoar", "Academy trainees serve as mentors and leaders for teenagers in Upper Galilee kibbutzim.", "200", "teenagers took part", "20 regular groups · 10 communities received regular support.", "Upper Galilee Academy")]}},
    {"id": "equal", "tone": "#C68E74", "photo": FOCUS_PHOTOS[1], "pos": "53% 50%",
     "he": {"name": "שוויון הזדמנויות", "desc": "הכשרה מקצועית, צמצום פערים לימודיים ושילוב חברתי לנוער ולצעירים מהפריפריה החברתית והגיאוגרפית.", "stories": [
         _fs("בית השם", "מעבדת חשמל", "מעבדת חשמל פעילה לתלמידי תיכון בבית שמש, להתנסות מעשית לצד הלימוד התיאורטי.", "78", "תלמידים", "עלייה של 22% בנוכחות בשיעורי המגמה · 87% השלימו פרויקטים מעשיים בהצלחה."),
         _fs("אור שמחה", "צמצום פערים", "הוראה מתקנת בקבוצות קטנות לילדים בסיכון המתגוררים בפנימייה: קריאה, כתיבה ואיות.", "50%", "שיפור ממוצע במיומנויות הלימודיות, בקירוב", "לפי הערכת הצוות המקצועי."),
         _fs("מגן המשפחה", "המפגש", "קבוצה חברתית בבאר שבע לשילוב בני נוער עם ובלי מוגבלויות וילדי עולים.", "20", "בני נוער משתתפים בקביעות", "נוכחות ממוצעת של כ-85% · 26 מפגשים בשנת 2025."),
         _fs("פורום נראות", "ליווי תעסוקתי ברגישות מגדרית", "קורס הכשרה למלוות תעסוקתיות של צעירות במצבי סיכון.", "8", "מלוות תעסוקתיות עברו הכשרה", "מ-7 ארגונים · 15 שעות הכשרה.")]},
     "en": {"name": "Equal opportunity", "desc": "Vocational training, closing learning gaps and social inclusion for young people from the social and geographic periphery.", "stories": [
         _fs("Beit Hashem", "Electricity lab", "A working electricity lab for high-school students in Beit Shemesh, combining hands-on practice with theory.", "78", "students", "22% rise in attendance in the track's classes · 87% successfully completed practical projects."),
         _fs("Or Simcha", "Closing gaps", "Remedial teaching in small groups for at-risk children living in a residential home: reading, writing and spelling.", "50%", "average improvement in learning skills, approximately", "According to the professional staff's assessment."),
         _fs("Magen HaMishpacha", "HaMifgash", "A social group in Be'er Sheva bringing together teenagers with and without disabilities and children of immigrants.", "20", "teenagers take part regularly", "About 85% average attendance · 26 sessions in 2025."),
         _fs("Visibility Forum", "Gender-sensitive employment guidance", "A training course for employment counsellors working with at-risk young women.", "8", "employment counsellors completed training", "From 7 organizations · 15 hours of training.")]}},
    {"id": "well", "tone": "#B79B67", "photo": FOCUS_PHOTOS[2], "pos": "50% 37%",
     "he": {"name": "רווחה וחוסן", "desc": "תמיכה רגשית וטיפולית לילדים, לצעירים ולמשפחות שנפגעו מהמלחמה וממצבי משבר.", "stories": [
         _fs("פלא יועץ", "חוזרים הביתה, חוזרים לשגרה", "תמיכה טיפולית במשך שלושה חודשים לילדים ולבני נוער שחזרו לשלומי אחרי הפינוי.", "100", "ילדים ובני נוער", "94% העידו על חזרה לאיזון נפשי · 98% חשים שייכות לקהילה."),
         _fs("סה״ר, סיוע והקשבה ברשת", "סיירת סה״ר", "הכשרת מתנדבים שמאתרים פוסטים של מצוקה נפשית קשה ברשת ופונים לכותבים באופן יזום.", "17", "מתנדבים סיימו הכשרה", "", "סה״ר"),
         _fs("עמותת ורטיגו למחול", "מרחב נשימה", "סדנאות תנועה, אמנות ושיח קבוצתי לנשות מילואימניקים וכוחות הביטחון.", "136", "נשים השתתפו, בקירוב", "כ-90% דיווחו על שיפור במצב הרגשי, לפי משוב אישי.", "ורטיגו"),
         _fs("ווסטה צגה", "טיפול נפשי מותאם תרבות", "טיפול נפשי מותאם תרבות לקהילה האתיופית.", "100", "מטופלים, בקירוב", "כ-75% השלימו לפחות 8 מפגשים · כ-60% דיווחו על ירידה במצוקה הנפשית.")]},
     "en": {"name": "Well-being and resilience", "desc": "Emotional and therapeutic support for children, young people and families affected by war and crisis.", "stories": [
         _fs("Pele Yoetz", "Coming home, back to routine", "Three months of therapeutic support for children and teenagers who returned to Shlomi after the evacuation.", "100", "children and teenagers", "94% reported regaining emotional balance · 98% feel they belong to the community."),
         _fs("Sahar, Online Support and Listening", "The Sahar patrol", "Training volunteers who locate posts expressing severe emotional distress online and proactively reach out to the writers.", "17", "volunteers completed training", "", "Sahar"),
         _fs("Vertigo Dance", "Breathing Space", "Movement, art and group discussion workshops for partners of reservists and security personnel.", "136", "women took part, approximately", "About 90% reported improved emotional well-being, according to personal feedback.", "Vertigo"),
         _fs("Wuste Tsega", "Culturally adapted mental health care", "Culturally adapted mental health care for the Ethiopian community.", "100", "clients, approximately", "About 75% completed at least 8 sessions · about 60% reported reduced distress.")]}},
]

FOCUS_MAG_CSS = """<style>
#fm{--tone:#AAB19A;direction:rtl;color:var(--purple);background:var(--ivory)}
body.lang-en #fm{direction:ltr}
#fm h1,#fm h2,#fm h3,#fm p,#fm figure{margin:0}
#fm h1,#fm h2,#fm h3{font-family:var(--serif);letter-spacing:-.035em}
body.lang-en #fm h1,body.lang-en #fm h2,body.lang-en #fm h3,body.lang-en .fm-tab{font-family:'Cormorant Garamond',Georgia,serif;letter-spacing:-.01em}
.fm-mast{background:var(--purple);color:var(--ivory);padding:clamp(44px,5vw,96px) var(--gutter) 0!important;margin:0}
.fm-intro{display:grid;grid-template-columns:1.22fr .78fr;gap:7%;align-items:end;padding-bottom:clamp(30px,3.4vw,60px)}
.fm-kicker{font-family:var(--sans);font-size:15px;font-weight:600;letter-spacing:.05em;margin-bottom:clamp(12px,1.2vw,20px)!important}
.fm-intro h1{font-size:clamp(44px,6.2vw,120px);font-weight:300;line-height:1.1;color:var(--ivory)}
.fm-intro h1 span{display:block}
.fm-intro h1 .fm-em{color:var(--tone);transition:color .45s ease}
.fm-intro>p{font-size:clamp(17px,1.4vw,24px);line-height:1.7;max-width:24em;padding-bottom:8px}
.fm-tabs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.fm-tab{--tt:#AAB19A;appearance:none;border:0;border-top:3px solid var(--tt);border-inline-end:1px solid #F3F0E8;color:var(--ivory);background:transparent;text-align:start;display:flex;align-items:center;justify-content:space-between;gap:10px;min-width:0;font-family:var(--serif);font-weight:400;font-size:clamp(17px,2vw,36px);line-height:1.25;padding:clamp(16px,1.7vw,30px) clamp(12px,1.6vw,30px);min-height:64px;cursor:pointer;transition:background .35s ease,color .35s ease;scroll-margin-top:62px}
.fm-tab:nth-child(2){--tt:#C68E74}
.fm-tab:nth-child(3){--tt:#B79B67;border-inline-end:0}
.fm-tab[aria-pressed="true"]{background:var(--tt);color:var(--purple)}
.fm-tab:not([aria-pressed="true"]):hover{background:#463D5E}
.fm-tab:focus-visible{outline:2px solid var(--ivory);outline-offset:-5px}
.fm-tab svg{width:clamp(18px,1.6vw,30px);height:auto;flex-shrink:0;fill:none;stroke:currentColor;stroke-width:1.6}
body.lang-en .fm-tab svg,body.lang-en .fm-page svg{transform:scaleX(-1)}
.fm-spread{padding:0!important;display:grid;grid-template-columns:39fr 61fr;min-height:min(72vh,780px);margin:0 var(--gutter);border-inline-end:1px solid #AAB19A;border-bottom:1px solid #AAB19A}
.fm-cover{display:flex;flex-direction:column;min-width:0;background:var(--tone);transition:background .45s ease;overflow:hidden}
.fm-photo{position:relative;min-height:300px;flex:1;overflow:hidden}
.fm-photo img{position:absolute;inset:0;width:100%;height:100%;display:block;object-fit:cover;opacity:0;transition:opacity .6s ease}
.fm-photo img.on{opacity:1}
.fm-cover-copy{padding:clamp(22px,2.2vw,40px) clamp(20px,2.6vw,48px) clamp(24px,2.4vw,44px);display:flex;flex-direction:column;gap:10px}
.fm-cover-copy h2{font-size:clamp(27px,3vw,56px);font-weight:400;line-height:1.15}
.fm-cover-copy p{font-size:clamp(15px,1.15vw,20px);line-height:1.6;max-width:30em}
.fm-story{padding:clamp(28px,3.4vw,70px) clamp(22px,4.6vw,96px);display:flex;flex-direction:column;justify-content:center;min-width:0;gap:clamp(14px,1.5vw,26px)}
.fm-story-top{display:flex;justify-content:space-between;align-items:center;gap:12px}
.fm-org{font-size:clamp(15px,1.1vw,19px);font-weight:700;line-height:1.3}
.fm-pos{font-size:clamp(13px,1vw,17px);white-space:nowrap;font-variant-numeric:tabular-nums;direction:ltr}
.fm-story h2{font-size:clamp(28px,3.5vw,66px);line-height:1.13;font-weight:400;max-width:15em}
.fm-text{font-size:clamp(16px,1.3vw,22px);line-height:1.7;max-width:34em}
.fm-stat{display:grid;grid-template-columns:minmax(0,auto) minmax(110px,1fr);align-items:center;gap:clamp(16px,2.2vw,44px);padding:clamp(14px,1.5vw,26px) 0;border-top:1px solid var(--purple);border-bottom:1px solid var(--purple)}
.fm-num{font-family:'Heebo',sans-serif;font-weight:300;font-size:clamp(72px,10.5vw,210px);line-height:.98;letter-spacing:-.07em;direction:ltr;white-space:nowrap;font-variant-numeric:lining-nums tabular-nums;position:relative;padding:0 .06em .08em;z-index:0}
.fm-num::after{content:"";height:.2em;background:var(--tone);position:absolute;bottom:.1em;inset-inline:0;z-index:-1;transition:background .45s ease}
.fm-unit{font-size:clamp(16px,1.6vw,28px);line-height:1.35;font-weight:500;max-width:14em}
.fm-extra{font-size:clamp(15px,1.15vw,20px);line-height:1.6;font-weight:500}
.fm-extra:empty{display:none}
.fm-index{padding:clamp(26px,3vw,56px) var(--gutter) clamp(34px,4vw,76px);display:grid;gap:clamp(12px,1.3vw,22px)}
.fm-index-top{display:flex;align-items:center;justify-content:space-between;gap:12px}
.fm-index-top h3{font-size:clamp(23px,2.1vw,38px);font-weight:400}
.fm-pages{display:flex;gap:8px}
.fm-page{appearance:none;border:1px solid var(--purple);border-radius:50%;width:48px;height:48px;display:grid;place-items:center;background:transparent;color:var(--purple);cursor:pointer;transition:background .25s ease}
.fm-page:hover{background:var(--tone)}
.fm-page:focus-visible,.fm-stab:focus-visible{outline:2px solid var(--purple);outline-offset:2px}
.fm-page svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.7}
.fm-page.fm-prev svg{transform:scaleX(-1)}
body.lang-en .fm-page.fm-prev svg{transform:none}
.fm-stabs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--purple);border-bottom:1px solid var(--purple)}
.fm-stab{appearance:none;display:flex;flex-direction:column;justify-content:space-between;align-items:flex-start;gap:8px;border:0;border-inline-end:1px solid #AAB19A;border-top:4px solid transparent;background:transparent;color:var(--purple);text-align:start;min-height:clamp(92px,7.4vw,140px);padding:clamp(12px,1.2vw,22px) clamp(12px,1.3vw,24px);font-family:var(--sans);cursor:pointer;transition:background .25s ease,border-color .25s ease;min-width:0}
.fm-stab:last-child{border-inline-end:0}
.fm-stab[aria-pressed="true"]{border-top-color:var(--tone);background:color-mix(in srgb,var(--tone) 30%,#F3F0E8)}
.fm-stab:hover{background:color-mix(in srgb,var(--tone) 20%,#F3F0E8)}
.fm-stab-org{font-size:clamp(13px,.95vw,16px);font-weight:700;line-height:1.25}
.fm-stab-title{font-size:clamp(16px,1.3vw,23px);font-weight:500;line-height:1.3}
.fm-source{font-size:clamp(13px,.95vw,16px);line-height:1.5}
.fm-foot{padding:clamp(28px,3.2vw,58px) var(--gutter);background:var(--purple);color:var(--ivory);display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap;border-bottom:1px solid #B79B67}
.fm-foot b{font-family:var(--serif);font-weight:300;font-size:clamp(23px,2.6vw,48px);letter-spacing:-.02em}
body.lang-en .fm-foot b{font-family:'Cormorant Garamond',Georgia,serif}
.fm-foot a{display:inline-flex;gap:14px;align-items:center;font-size:clamp(16px,1.25vw,21px);font-weight:600;padding:8px 0;border-bottom:1px solid var(--tone);color:var(--ivory);text-decoration:none;transition:gap .35s ease}
.fm-foot a:hover{gap:22px}
.fm-foot a svg{width:20px;height:auto;fill:none;stroke:currentColor;stroke-width:1.6}
body.lang-en .fm-foot a svg{transform:scaleX(-1)}
.fm-change{animation:fmReveal .45s ease-out}
@keyframes fmReveal{from{opacity:.35;transform:translateY(6px)}to{opacity:1;transform:none}}
@media(max-width:900px){
.fm-intro{grid-template-columns:1fr;gap:14px}
.fm-tab{font-size:clamp(13px,3.6vw,19px);padding:12px 8px;gap:4px;min-height:58px}
.fm-tab svg{width:14px}
.fm-spread{grid-template-columns:1fr;min-height:0;border-inline-start:1px solid #AAB19A}
.fm-photo{min-height:250px}
.fm-stat{gap:14px}
.fm-num{font-size:clamp(68px,19vw,120px)}
.fm-stabs{grid-template-columns:repeat(2,minmax(0,1fr))}
.fm-stab:nth-child(2){border-inline-end:0}
.fm-stab:nth-child(n+3){border-top:1px solid #AAB19A}
.fm-stab:nth-child(n+3)[aria-pressed="true"]{border-top:4px solid var(--tone)}
}
@media(prefers-reduced-motion:reduce){#fm *{transition:none!important;animation:none!important}}
</style>
"""

FOCUS_MAG_JS = """<script>(function(){
var D=__DATA__,root=document.getElementById('fm'),ad=0,as=0,q=function(s){return root.querySelector(s)},qa=function(s){return [].slice.call(root.querySelectorAll(s))};
var dbs=qa('.fm-tab'),sbs=qa('.fm-stab'),imgs=qa('.fm-photo img');
function L(){return document.body.classList.contains('lang-en')?'en':'he'}
function anim(el){el.classList.remove('fm-change');void el.offsetWidth;el.classList.add('fm-change')}
function story(n,a){as=(n+4)%4;var s=D[ad][L()].stories[as];
q('.fm-org').textContent=s.org;q('.fm-story h2').textContent=s.title;q('.fm-text').textContent=s.text;q('.fm-num').textContent=s.number;
q('.fm-unit').textContent=s.unit;q('.fm-extra').textContent=s.extra;q('.fm-pos').textContent=(as+1)+' / 4';
sbs.forEach(function(b,i){b.setAttribute('aria-pressed',String(i===as))});if(a)anim(q('.fm-story'))}
function domain(n,a){ad=n;var d=D[n],t=d[L()];root.style.setProperty('--tone',d.tone);
dbs.forEach(function(b,i){b.setAttribute('aria-pressed',String(i===n))});
imgs.forEach(function(im,i){im.classList.toggle('on',i===n);im.alt=i===n?(L()==='en'?'Photograph from the '+t.name+' focus area':'תצלום מתוך תחום '+t.name):''});
q('.fm-cover-copy h2').textContent=t.name;q('.fm-cover-copy p').textContent=t.desc;
sbs.forEach(function(b,i){b.querySelector('.fm-stab-org').textContent=t.stories[i].tab;b.querySelector('.fm-stab-title').textContent=t.stories[i].title});
q('.fm-prev').setAttribute('aria-label',L()==='en'?'Previous story':'הסיפור הקודם');q('.fm-next').setAttribute('aria-label',L()==='en'?'Next story':'הסיפור הבא');
story(a?0:as,a);if(a)anim(q('.fm-cover'))}
dbs.forEach(function(b,i){b.addEventListener('click',function(){domain(i,true);if(history.replaceState)history.replaceState(null,'','#'+D[i].id)})});
sbs.forEach(function(b,i){b.addEventListener('click',function(){story(i,true)})});
q('.fm-prev').addEventListener('click',function(){story(as-1,true)});q('.fm-next').addEventListener('click',function(){story(as+1,true)});
function fromHash(){var h=location.hash.replace('#','');for(var i=0;i<D.length;i++)if(D[i].id===h){domain(i,true);return}}
window.addEventListener('hashchange',fromHash);
new MutationObserver(function(){domain(ad,false)}).observe(document.body,{attributes:true,attributeFilter:['class']});
domain(0,false);fromHash();
})();</script>
"""


def page_focus_mag(name="focus-v3.html"):
    import json
    tabs = "".join(
        '<button class="fm-tab" id="%s" type="button" aria-pressed="%s" aria-controls="fm-content">%s%s</button>'
        % (d["id"], "true" if i == 0 else "false", T("span", d["he"]["name"], d["en"]["name"]), WAY3_ARROW.replace(' class="w3-arrow"', ""))
        for i, d in enumerate(FOCUS_MAG))
    photos = "".join('<img%s src="%s" alt="" style="object-position:%s"%s>' % (
        ' class="on"' if i == 0 else "", d["photo"], d["pos"], "" if i == 0 else ' loading="lazy"') for i, d in enumerate(FOCUS_MAG))
    d0 = FOCUS_MAG[0]["he"]; s0 = d0["stories"][0]
    stabs = "".join(
        '<button type="button" class="fm-stab" aria-pressed="%s" aria-controls="fm-story"><span class="fm-stab-org">%s</span><span class="fm-stab-title">%s</span></button>'
        % ("true" if i == 0 else "false", st["tab"], st["title"]) for i, st in enumerate(d0["stories"]))
    data = json.dumps([{k: d[k] for k in ("id", "tone", "he", "en")} for d in FOCUS_MAG], ensure_ascii=False)
    return (FOCUS_MAG_CSS + """<div id="fm">
<section class="fm-mast" id="top">
  <div class="fm-intro">
    <div>""" + T("p", "תחומי המיקוד", "Focus areas", "fm-kicker") + """
      <h1>""" + T("span", "שינוי שמתחיל", "Change that begins") + T("span", "באנשים.", "with people.", "fm-em") + """</h1></div>
    """ + T("p", "הכירו את העשייה של הארגונים שבהם הקרן תומכת, בתחומי החינוך, ההזדמנות והחוסן.",
            "Get to know the work of the organizations the foundation supports, in education, opportunity and resilience.") + """
  </div>
  <nav class="fm-tabs" aria-label="בחירת תחום מיקוד">""" + tabs + """</nav>
</section>
<section class="fm-spread" id="fm-content">
  <div class="fm-cover"><figure class="fm-photo">""" + photos + """</figure>
    <div class="fm-cover-copy"><h2>""" + d0["name"] + "</h2><p>" + d0["desc"] + """</p></div></div>
  <article class="fm-story" id="fm-story" aria-live="polite">
    <div class="fm-story-top"><span class="fm-org">""" + s0["org"] + """</span><span class="fm-pos">1 / 4</span></div>
    <h2>""" + s0["title"] + """</h2>
    <p class="fm-text">""" + s0["text"] + """</p>
    <div class="fm-stat"><div class="fm-num">""" + s0["number"] + """</div><div class="fm-unit">""" + s0["unit"] + """</div></div>
    <p class="fm-extra">""" + s0["extra"] + """</p>
  </article>
</section>
<section class="fm-index">
  <div class="fm-index-top">""" + T("h3", "סיפורי העשייה", "Stories of impact") + """
    <div class="fm-pages"><button type="button" class="fm-page fm-prev" aria-label="הסיפור הקודם">""" + ARROW + """</button><button type="button" class="fm-page fm-next" aria-label="הסיפור הבא">""" + ARROW + """</button></div></div>
  <div class="fm-stabs">""" + stabs + """</div>
  """ + T("p", "הנתונים מבוססים על דיווחי הארגונים לקרן. התצלומים מוצגים לפי תחומי המיקוד, לא בהכרח לפי הפרויקט הנבחר.",
          "Figures are based on the organizations' reports to the foundation. Photographs are shown by focus area, not necessarily by the selected project.", "fm-source") + """
</section>
<section class="fm-foot">""" + T("b", "מצמיחים השפעה לדורות.", "Growing impact for generations.")
            + '<a href="impact-v3.html">' + T("span", "להשפעה שלנו", "Our impact") + ARROW + """</a></section>
</div>
""" + FOCUS_MAG_JS.replace("__DATA__", data),
            "תחומי המיקוד", "Focus areas", name)


# הגרסה החיה עד שלירון מאשרת את המגזין (focus-preview.html)
def page_focus():
    secs = ""
    for i, a in enumerate(AREAS):
        secs += _sec(a[0], T("p", "תחום מיקוד", "Focus area", "x-eyebrow"), T("h2", a[1], a[2], "x-h2"),
                     '<div class="x-cards">' + "".join(card(o) for o in a[5]) + "</div>", "x-tint" if i % 2 == 0 else "")
    return (_top("תחומי המיקוד", "Focus areas", "תחומי המיקוד", "Focus areas",
                 T("p", "דוגמאות מתוך פעילות הארגונים שהקרן תומכת בהם. הנתונים מתוך דיווחי הארגונים לקרן.",
                   "Examples from the work of organizations the foundation supports. Figures as reported by the organizations to the foundation.", "x-lead x-lead-top"))
            + secs, "תחומי המיקוד", "Focus areas", "focus-v3.html")


def page_impact():
    measure = [(K("h3", "success%dTitle" % i, t), K("p", "success%dText" % i, x)) for i, (t, x) in enumerate([
        ("שינוי בחיי אנשים וקהילות", "אנחנו בוחנים את השינוי בחייהם של אנשים ובחוסן של קהילות לאורך זמן."),
        ("חיזוק ארגונים ותשתיות", "אנחנו מחזקים ארגונים ותשתיות כדי שיוכלו להתרחב, להתמקצע ולהשפיע יותר."),
        ("השפעה מערכתית", "אנחנו פועלים לשינוי מדיניות, תוכניות ומערכות כדי לפתור את שורשי האתגרים החברתיים."),
        ("למידה מתמדת ושינוי", "אנחנו לומדים, מתאימים ובונים ידע כדי להגדיל את ההשפעה שלנו ושל שותפינו.")], 1)]

    def names(lst):
        return '<ul class="x-names fu">' + "".join(T("li", he, en) for he, en in lst) + "</ul>"
    prize = ('<div class="x-prize"><div>' + T("h3", "זוכים", "Winners") + names(PRIZE_WINNERS) + "</div><div>"
             + T("h3", "ציון לשבח", "Commendation") + names(PRIZE_COMMEND) + "</div></div>")
    return (_top("ההשפעה שלנו", "Our impact", "ההשפעה שלנו", "Our impact")
            + _sec("numbers", T("p", "תוצאות בפועל", "Actual results", "x-eyebrow"),
                   T("h2", "העשייה במספרים, 2026", "Our work in numbers, 2026", "x-h2"), nums(NUMS_2026), "x-dark")
            + _sec("stories", T("p", "תוצאות בפועל", "Actual results", "x-eyebrow"),
                   T("h2", "סיפורי עשייה", "Stories of impact", "x-h2")
                   + T("p", "הנתונים מתוך דיווחי הארגונים לקרן.", "Figures as reported by the organizations to the foundation.", "x-note"),
                   '<div class="x-cards x-three">' + "".join(card(o) for o in STORIES) + "</div>")
            + _sec("prize", T("p", "2025", "2025", "x-eyebrow"),
                   T("h2", "פרס ע״ש ברי ברלוביץ׳", "The Barry Berelowitz Prize", "x-h2"), prize, "x-tint")
            + _sec("measure", T("p", "תפיסת המדידה של הקרן", "How the foundation measures", "x-eyebrow"),
                   K("h2", "successTitle", "כך אנחנו מודדים הצלחה", "x-h2"), rows(measure)),
            "ההשפעה שלנו", "Our impact", "impact-v3.html")


# ───────────────────────── ההשפעה שלנו: תערוכה (27.12, לפי ההדמיה של לירון) ─────────────────────────
IMPACT_STORIES = [
    {"id": "neurim", "tone": "#AAB19A",
     "org": ("כפר הנוער הדסה נעורים", "Hadassah Neurim Youth Village"),
     "title": ("כלבייה שיקומית", "Rehabilitation kennel"),
     "text": ("בני ובנות נוער מטפלים בכלבים נטושים ומשקמים אותם.", "Teenagers care for abandoned dogs and rehabilitate them."),
     "more": [("20 חניכות וחניכים", "20 participants"), ("ירידה של 80% בנשירה, לפי דיווח הארגון.", "An 80% drop in dropout, as reported by the organization.")],
     "num": "90%", "cap": ("דיווחו על שיפור בביטחון העצמי", "reported improved self-confidence"),
     "src": ("לפי דיווח הארגון", "As reported by the organization")},
    {"id": "nirim", "tone": "#C68E74",
     "org": ("נירים", "Nirim"),
     "title": ("נירים בשכונות נהריה", "Nirim in the neighbourhoods of Nahariya"),
     "text": ("מפגשים שבועיים, ליווי אישי וטיפול בשטח לבני ובנות נוער בשכונות העיר.", "Weekly sessions, personal mentoring and outdoor therapy for teenagers in the city's neighbourhoods."),
     "more": [("30 בני ובנות נוער", "30 teenagers"), ("עלייה של כ-10% בהתמדה במסגרות חינוכיות.", "About a 10% rise in persistence in education.")],
     "num": "15%", "cap": ("עלייה בציונים, בקירוב", "rise in grades, approximately"),
     "src": ("לפי דיווח הארגון", "As reported by the organization")},
    {"id": "meals", "tone": "#B79B67",
     "org": ("עמותת 121 מנוע לשינוי חברתי", "121 Engine for Social Change"),
     "title": ("הזנה בבתי הספר", "School meals"),
     "text": ("הזנה איכותית בבית הספר לבני ובנות נוער המתמודדים עם חוסר ביטחון תזונתי.", "Quality meals at school for teenagers facing food insecurity."),
     "more": [("16.7% חזרו לבית הספר בעקבות הארוחות, לפי סקר ההערכה.", "16.7% returned to school thanks to the meals, according to the evaluation survey.")],
     "num": "67%", "cap": ("מהמורים דיווחו על שיפור בריכוז", "of teachers reported better concentration"),
     "src": ("לפי סקר הערכה", "From an evaluation survey")},
]

IMPACT_CSS = """<style>
#im{direction:rtl;color:var(--purple);--line:rgba(53,45,74,.24);--pad:var(--gutter)}
body.lang-en #im{direction:ltr}
#im h1,#im h2,#im h3,#im p,#im figure,#im ul{margin:0}
#im h1,#im h2,#im h3{font-family:var(--serif);font-weight:300;line-height:1.12;letter-spacing:-.04em}
body.lang-en #im h1,body.lang-en #im h2,body.lang-en #im h3{font-family:'Cormorant Garamond',serif;font-weight:500;letter-spacing:-.015em}
#im section{scroll-margin-top:70px}
.im-hero{background:var(--purple);color:var(--ivory);position:relative;padding:clamp(55px,7vw,124px) var(--pad) 0!important;overflow:hidden}
.im-top{display:grid;grid-template-columns:1fr 1.08fr;gap:clamp(24px,8vw,150px);align-items:center;padding-bottom:clamp(36px,5.5vw,84px)}
.im-year{font-family:'Heebo',sans-serif;font-weight:500;font-size:18px;letter-spacing:.02em;color:#B79B67;display:flex;align-items:center;gap:12px;margin-bottom:25px}
.im-year::before{content:"";width:35px;height:1px;background:#B79B67}
#im .im-title h1{font-size:clamp(60px,7.7vw,136px);line-height:1.03;color:var(--ivory);max-width:6.2em}
.im-title p{font-family:var(--sans);font-size:clamp(19px,1.8vw,28px);margin-top:30px!important;max-width:16em;line-height:1.5;color:var(--ivory)}
.im-art{min-width:0}
.im-grant{display:flex;flex-wrap:wrap;gap:19px;align-items:baseline;margin:0 0 13px}
.im-grant strong{font-family:'Heebo',sans-serif;font-weight:300;font-size:clamp(104px,13vw,220px);line-height:.8;letter-spacing:-.085em;color:var(--ivory);font-variant-numeric:tabular-nums;direction:ltr}
.im-grant span{font-family:var(--sans);font-size:clamp(20px,2.25vw,32px);line-height:1.2;max-width:7em}
.im-dots{display:grid;grid-template-columns:repeat(20,minmax(0,1fr));gap:clamp(4px,.6vw,12px);padding:16px 0 20px;direction:rtl}
.im-dots i{display:block;width:100%;aspect-ratio:1;border-radius:50%;background:#AAB19A;opacity:0;transform:scale(.3);transition:opacity .5s ease,transform .6s cubic-bezier(.2,.7,.2,1);transition-delay:calc(var(--i)*14ms)}
.im-dots i.c{background:#C68E74}
.im-dots.in i{opacity:1;transform:none}
.im-legend{display:flex;gap:18px;justify-content:space-between;border-top:1px solid rgba(243,240,232,.3);padding-top:14px;flex-wrap:wrap;font-family:var(--sans);font-size:17px}
.im-legend span{display:flex;align-items:center;gap:8px}
.im-legend b{font-family:'Heebo',sans-serif;font-weight:400;font-size:29px;line-height:1;direction:ltr}
.im-key{width:10px;height:10px;border-radius:50%;background:#AAB19A;display:inline-block}.im-key.c{background:#C68E74}
.im-schol{display:flex;align-items:center;gap:20px;border-top:1px solid rgba(243,240,232,.3);margin-top:27px;padding-top:22px}
.im-schol strong{font-family:'Heebo',sans-serif;font-weight:300;font-size:53px;line-height:.95;color:#B79B67;direction:ltr;letter-spacing:-.05em}
.im-schol p{font-family:var(--sans);font-size:19px;line-height:1.3;color:var(--ivory)}
.im-schol small{display:block;opacity:.8;font-size:14px;margin-top:4px}
.im-links{display:flex;align-items:center;border-top:1px solid rgba(243,240,232,.27)}
.im-links a{flex:1;display:flex;align-items:center;justify-content:space-between;padding:17px 0;gap:16px;font-family:var(--sans);font-size:18px;color:var(--ivory);text-decoration:none}
.im-links a+a{padding-inline-start:30px;border-inline-start:1px solid rgba(243,240,232,.27)}
.im-links a:first-child{padding-inline-end:30px}
.im-links a i{font-style:normal;font-size:24px;color:#B79B67;transition:transform .2s}
.im-links a:hover i{transform:translateY(4px)}
.im-links a:focus-visible,.im-tab:focus-visible,#im summary:focus-visible{outline:3px solid #C68E74;outline-offset:4px}

.im-stories{background:var(--ivory);padding:clamp(55px,8vw,127px) var(--pad) clamp(65px,8vw,130px)!important}
.im-shead{display:grid;grid-template-columns:1fr 1fr;gap:clamp(22px,6vw,100px);align-items:end;margin-bottom:clamp(26px,4vw,60px)}
#im .im-shead h2{font-size:clamp(45px,5.8vw,91px);max-width:7.5em;color:var(--purple)}
.im-shead p{font-family:var(--sans);font-size:clamp(17px,1.55vw,23px);max-width:22em;margin-top:15px!important;line-height:1.48}
.im-strip .im-photos{display:grid;grid-template-columns:1fr 1fr 1fr;gap:5px;overflow:hidden}
.im-strip img{width:100%;height:clamp(95px,12vw,178px);object-fit:cover;object-position:center 70%;display:block}
.im-strip img:nth-child(2){object-position:center 62%}.im-strip img:nth-child(3){object-position:center 38%}
.im-strip figcaption{font-family:var(--sans);font-size:13px;margin-top:7px;text-align:end;color:var(--purple)}
.im-tabs{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.im-tab{border:0;border-radius:0;background:transparent;padding:18px 17px 20px;min-width:0;text-align:start;position:relative;border-inline-end:1px solid var(--line);transition:background .25s;display:flex;gap:13px;align-items:center;justify-content:space-between;font-family:var(--sans);color:var(--purple);cursor:pointer}
.im-tab:last-child{border-inline-end:0}
.im-tab:hover{background:rgba(170,177,154,.15)}
.im-tab[aria-selected=true]{background:rgba(255,255,255,.28)}
.im-tab[aria-selected=true]::after{content:"";position:absolute;bottom:-1px;right:0;left:0;height:4px;background:var(--tone)}
.im-tab span{font-weight:600;font-size:clamp(15px,1.55vw,21px);line-height:1.25}
.im-tab svg{width:22px;height:22px;flex-shrink:0;stroke:currentColor;fill:none;stroke-width:1.6;transform:rotate(-45deg);transition:transform .3s}
body.lang-en .im-tab svg{transform:scaleX(-1) rotate(-45deg)}
.im-tab[aria-selected=true] svg{transform:none}
body.lang-en .im-tab[aria-selected=true] svg{transform:scaleX(-1)}
.im-panel{background:var(--tone);display:grid;grid-template-columns:1fr 1fr;min-height:370px;isolation:isolate;position:relative;margin-top:17px;overflow:hidden}
.im-panel[hidden]{display:none}
.im-panel:not([hidden]){animation:imIn .45s ease-out both}
@keyframes imIn{from{opacity:.5;transform:translateY(9px)}to{opacity:1;transform:none}}
.im-info{padding:clamp(27px,4.8vw,68px);display:flex;flex-direction:column;justify-content:center;align-items:flex-start;gap:18px;z-index:1}
.im-org{font-family:var(--sans);font-size:17px;font-weight:700;line-height:1.25}
#im .im-info h3{font-size:clamp(32px,4.5vw,61px);line-height:1.14;color:var(--purple)}
.im-info>p{font-family:var(--sans);font-size:clamp(18px,1.65vw,24px);line-height:1.55;max-width:21em}
.im-more{border-top:1px solid var(--line);padding-top:6px;width:100%;margin-top:6px}
.im-more summary{display:flex;gap:20px;align-items:center;justify-content:space-between;list-style:none;font-family:var(--sans);font-weight:700;font-size:17px;padding:10px 0;cursor:pointer}
.im-more summary::-webkit-details-marker,.im-commend summary::-webkit-details-marker{display:none}
.im-more summary i{font-style:normal;font-family:'Heebo',sans-serif;font-weight:400;font-size:24px;line-height:1;transition:transform .3s}
.im-more[open] summary i{transform:rotate(45deg)}
#im .im-more ul{margin:3px 0 10px;padding-inline-start:20px;font-family:var(--sans);font-size:17px;line-height:1.6}
.im-metric{min-width:0;display:flex;flex-direction:column;align-items:flex-start;justify-content:center;padding:clamp(27px,4.2vw,60px);position:relative;overflow:hidden;border-inline-start:1px solid rgba(53,45,74,.15)}
.im-metric::before,.im-metric::after{content:"";position:absolute;pointer-events:none;aspect-ratio:1;border:1px solid rgba(53,45,74,.17);border-radius:50%;z-index:-1}
.im-metric::before{width:96%;left:-26%;top:-29%}
.im-metric::after{width:100%;right:-26%;bottom:-39%}
.im-metric strong{font-family:'Heebo',sans-serif;font-weight:300;font-size:clamp(94px,13.7vw,220px);line-height:.9;letter-spacing:-.08em;direction:ltr;white-space:nowrap}
.im-cap{font-family:var(--sans);font-size:clamp(20px,2.3vw,34px);max-width:10em;line-height:1.28;margin-top:18px;font-weight:500}
.im-src{font-family:var(--sans);font-size:14px;line-height:1.4;margin-top:13px}

.im-prize{display:grid;grid-template-columns:1fr 1.1fr;min-height:450px;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:0!important;background:var(--ivory)}
.im-pintro{background:var(--purple);color:var(--ivory);padding:clamp(45px,7vw,100px) var(--pad) clamp(40px,6vw,90px);position:relative;overflow:hidden}
#im .im-pintro h2{font-size:clamp(42px,5.8vw,89px);line-height:1.18;position:relative;z-index:1;color:var(--ivory)}
.im-pintro h2 span{display:block}
.im-pintro h2 span:first-child{color:#B79B67}
.im-pintro p{font-family:var(--sans);font-size:clamp(19px,1.9vw,28px);line-height:1.5;margin-top:22px!important;max-width:15em;position:relative;z-index:1;color:var(--ivory)}
.im-ring{position:absolute;width:400px;aspect-ratio:1;border:1px solid rgba(183,155,103,.33);border-radius:50%;inset-inline-end:-180px;bottom:-170px}
.im-ring::after{content:"";position:absolute;border:1px solid rgba(183,155,103,.33);border-radius:50%;inset:18px}
.im-hon{padding:clamp(40px,6.5vw,88px) var(--pad) clamp(40px,6vw,80px) }
#im .im-hon h3{font-size:clamp(29px,3vw,44px);margin-bottom:24px;color:var(--purple)}
.im-group{border-top:1px solid var(--line);padding:15px 0 18px}
.im-group p{font-family:var(--sans);font-size:15px;font-weight:700;margin-bottom:12px!important}
#im .im-group ul{padding:0;list-style:none;display:flex;flex-wrap:wrap;font-family:var(--sans);font-size:clamp(22px,2vw,30px);line-height:1.44;font-weight:500;gap:4px 20px}
.im-group li+li::before{content:"";display:inline-block;width:5px;height:5px;border-radius:50%;background:#B79B67;vertical-align:middle;margin-inline-end:18px}
.im-commend{border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin-top:7px}
.im-commend summary{display:flex;justify-content:space-between;align-items:center;gap:15px;list-style:none;font-family:var(--sans);font-size:18px;font-weight:700;min-height:55px;cursor:pointer}
.im-commend summary::after{content:"+";font-size:26px;font-weight:400}
.im-commend[open] summary::after{content:"−"}
#im .im-commend ul{margin:0 0 18px;padding:0;list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:7px 20px;font-family:var(--sans);font-size:16.5px}
.im-commend li{overflow-wrap:anywhere}
@media(max-width:1020px){.im-top{gap:35px}.im-dots{grid-template-columns:repeat(17,minmax(0,1fr))}.im-panel{min-height:340px}}
@media(max-width:760px){
.im-top{grid-template-columns:1fr;gap:45px}
#im .im-title h1{font-size:clamp(58px,13vw,92px)}
.im-title p{margin-top:18px!important}
.im-grant strong{font-size:clamp(114px,25vw,175px)}.im-grant span{font-size:23px}
.im-dots{grid-template-columns:repeat(20,minmax(0,1fr));gap:5px}
.im-legend{font-size:16px}
.im-links a{font-size:16px}.im-links a+a{padding-inline-start:18px}.im-links a:first-child{padding-inline-end:18px}
.im-shead{grid-template-columns:1fr;gap:22px}
#im .im-shead h2{font-size:clamp(44px,10vw,65px)}
.im-strip img{height:clamp(105px,22vw,157px)}
.im-tab{padding:13px 10px;gap:6px}.im-tab span{font-size:14px}.im-tab svg{width:16px;height:16px}
.im-panel{grid-template-columns:1fr;min-height:0;margin-top:12px}
.im-info{padding:27px 25px;gap:15px}
.im-metric{border-inline-start:0;border-top:1px solid var(--line);padding:32px 25px}
.im-metric strong{font-size:clamp(95px,23vw,155px)}.im-cap{font-size:24px;margin-top:10px}
.im-prize{grid-template-columns:1fr}
.im-pintro,.im-hon{padding:40px var(--pad)}
#im .im-pintro h2{font-size:clamp(46px,10vw,65px)}
#im .im-group ul{font-size:22px}
}
@media(max-width:380px){.im-tab svg{display:none}#im .im-commend ul{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){.im-panel:not([hidden]){animation:none}.im-dots i{opacity:1;transform:none;transition:none}}
</style>
"""

IMPACT_JS = """<script>(function(){
  var root=document.getElementById('im');if(!root)return;
  var tabs=[].slice.call(root.querySelectorAll('.im-tab')),panels=tabs.map(function(t){return document.getElementById(t.getAttribute('aria-controls'));});
  function select(n,focus){
    tabs.forEach(function(t,i){t.setAttribute('aria-selected',i===n?'true':'false');t.tabIndex=i===n?0:-1;panels[i].hidden=i!==n;});
    if(focus)tabs[n].focus();
  }
  tabs.forEach(function(t,i){
    t.addEventListener('click',function(){select(i);});
    t.addEventListener('keydown',function(e){
      var rtl=!document.body.classList.contains('lang-en'),n;
      if(e.key==='ArrowLeft')n=rtl?(i+1)%tabs.length:(i+tabs.length-1)%tabs.length;
      else if(e.key==='ArrowRight')n=rtl?(i+tabs.length-1)%tabs.length:(i+1)%tabs.length;
      else if(e.key==='Home')n=0;else if(e.key==='End')n=tabs.length-1;else return;
      e.preventDefault();select(n,true);
    });
  });
  select(0);
  var dots=root.querySelector('.im-dots'),num=root.querySelector('.im-grant strong');
  function show(){
    dots.classList.add('in');
    if(window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches)return;
    var end=parseInt(num.textContent,10),t0=null;if(isNaN(end))return;
    num.setAttribute('aria-label',end);
    (function step(t){if(t0===null)t0=t;var k=Math.min(1,(t-t0)/1500),e=1-Math.pow(1-k,3);num.textContent=Math.round(end*e);if(k<1)requestAnimationFrame(step);})(performance.now());
  }
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(en){if(en[0].isIntersecting){show();io.disconnect();}},{threshold:.3});io.observe(dots);}
  else dots.classList.add('in');
})();</script>
"""


def page_impact_show(name="impact-v3.html"):
    dots = "".join('<i%s style="--i:%d"></i>' % (' class="c"' if i >= 65 else "", i) for i in range(97))
    tabs = panels = ""
    for i, st in enumerate(IMPACT_STORIES):
        tabs += ('<button id="im-tab-%s" class="im-tab" type="button" role="tab" aria-selected="%s" aria-controls="im-%s" style="--tone:%s">%s%s</button>'
                 % (st["id"], "true" if i == 0 else "false", st["id"], st["tone"], T("span", *st["title"]), ARROW))
        more = "".join(T("li", he, en) for he, en in st["more"])
        panels += """
  <article class="im-panel" id="im-%s" role="tabpanel" aria-labelledby="im-tab-%s" style="--tone:%s"%s>
    <div class="im-info">%s%s%s
      <details class="im-more"><summary>%s<i aria-hidden="true">+</i></summary><ul>%s</ul></details>
    </div>
    <div class="im-metric"><strong>%s</strong>%s%s</div>
  </article>""" % (st["id"], st["id"], st["tone"], "" if i == 0 else " hidden",
                   T("p", st["org"][0], st["org"][1], "im-org"), T("h3", *st["title"]), T("p", *st["text"]),
                   T("span", "עוד על הפעילות והתוצאות", "More on the activity and results"), more,
                   st["num"], T("span", st["cap"][0], st["cap"][1], "im-cap"), T("span", st["src"][0], st["src"][1], "im-src"))
    lst = lambda items: "".join(T("li", he, en) for he, en in items)
    measure = [(K("h3", "success%dTitle" % i, t), K("p", "success%dText" % i, x)) for i, (t, x) in enumerate([
        ("שינוי בחיי אנשים וקהילות", "אנחנו בוחנים את השינוי בחייהם של אנשים ובחוסן של קהילות לאורך זמן."),
        ("חיזוק ארגונים ותשתיות", "אנחנו מחזקים ארגונים ותשתיות כדי שיוכלו להתרחב, להתמקצע ולהשפיע יותר."),
        ("השפעה מערכתית", "אנחנו פועלים לשינוי מדיניות, תוכניות ומערכות כדי לפתור את שורשי האתגרים החברתיים."),
        ("למידה מתמדת ושינוי", "אנחנו לומדים, מתאימים ובונים ידע כדי להגדיל את ההשפעה שלנו ושל שותפינו.")], 1)]
    return (IMPACT_CSS + """<div id="im">
<section class="im-hero" id="numbers">
  <div class="im-top">
    <div class="im-title"><div class="im-year">2026</div>""" + T("h1", "ההשפעה שלנו.", "Our impact.")
            + T("p", "מבט על היקף התמיכה של הקרן ועל השינוי שמתרחש בשטח.", "A look at the scope of the foundation's support and at the change happening on the ground.") + """</div>
    <div class="im-art">
      <div class="im-grant"><strong>97</strong>""" + T("span", "מענקים בסך הכול", "grants in total") + """</div>
      <div class="im-dots" aria-hidden="true">""" + dots + """</div>
      <div class="im-legend"><span><i class="im-key" aria-hidden="true"></i><b>65</b> """ + T("em", "מענקי פעילות", "activity grants", "", 'style="font-style:normal"')
            + """</span><span><i class="im-key c" aria-hidden="true"></i><b>32</b> """ + T("em", "מענקי ייעוץ", "consulting grants", "", 'style="font-style:normal"') + """</span></div>
      <div class="im-schol"><strong>15</strong><p>""" + T("span", "מלגות אישיות", "personal scholarships") + T("small", "בנוסף למענקים", "in addition to the grants") + """</p></div>
    </div>
  </div>
  <nav class="im-links"><a href="#stories">""" + T("span", "סיפורי עשייה", "Stories of impact") + """<i aria-hidden="true">↓</i></a></nav>
</section>
<section class="im-stories" id="stories">
  <div class="im-shead">
    <div>""" + T("h2", "השפעה שפוגשת אנשים.", "Impact that reaches people.")
            + T("p", "סיפורים מתוך פעילות הארגונים הנתמכים. הנתונים מבוססים על דיווחי הארגונים לקרן.",
                "Stories from the work of the supported organizations. Figures are based on the organizations' reports to the foundation.") + """</div>
    <figure class="im-strip">
      <div class="im-photos">""" + "".join('<img src="%s" alt="" loading="lazy" decoding="async">' % ph for ph in FOCUS_PHOTOS) + """</div>
      """ + T("figcaption", "תצלומים מפעילות ארגונים שהקרן תומכת בהם", "Photographs from the work of organizations the foundation supports") + """
    </figure>
  </div>
  <div class="im-tabs" role="tablist">""" + tabs + """</div>""" + panels + """
</section>
</div>
""" + _sec("measure", T("p", "תפיסת המדידה של הקרן", "How the foundation measures", "x-eyebrow"),
           K("h2", "successTitle", "כך אנחנו מודדים הצלחה", "x-h2"), rows(measure)) + IMPACT_JS,
            "ההשפעה שלנו", "Our impact", name)


# 27.12 ערב: העיצובים החדשים של החזון ושל תחומי המיקוד עלו לאתר החי (page_vision / page_focus הישנים נשארים בקובץ לגיבוי)
PAGES = {"vision-v3.html": page_vision_mag, "way-v3.html": page_way, "focus-v3.html": page_focus_mag, "impact-v3.html": page_impact_show,
         "focus-preview.html": lambda: page_focus_mag("focus-preview.html"),
         "vision-preview.html": lambda: page_vision_mag("vision-preview.html")}

CSS = """
/* ---- content hierarchy (27.12): home sections and inner pages ---- */
#vision,#way,#focus,#impact,#grants,#aims,#unique,#approach,#channels,#edu,#equal,#well,#numbers,#stories,#prize,#measure{scroll-margin-top:90px}
.x-sec{--ln:#AAB19A;position:relative;padding:clamp(64px,8vw,150px) 0;background:var(--ivory);color:var(--purple)}
.x-sec .wrap{max-width:1600px;margin:0 auto;padding-inline:var(--gutter)}
.x-eyebrow{font-family:var(--sans);font-size:15px;font-weight:600;letter-spacing:.05em;color:var(--purple);margin:0 0 22px}
.x-h2{font-size:clamp(38px,5.4vw,104px);line-height:1.04;letter-spacing:-.03em;margin:0;max-width:24ch}
.x-lead{font-family:var(--sans);font-size:clamp(18px,1.5vw,25px);line-height:1.55;color:var(--purple);margin:0;max-width:32em}
.x-note{font-family:var(--sans);font-size:16px;line-height:1.5;color:var(--purple);margin:18px 0 0}
.x-head{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);gap:clamp(28px,6vw,110px);align-items:end;margin-bottom:clamp(40px,5vw,84px)}
.x-end{display:flex;margin-top:clamp(26px,3vw,44px)}
.x-callnote{font-family:var(--serif);font-weight:300;font-size:clamp(28px,3vw,52px);line-height:1.2;letter-spacing:-.03em;color:var(--purple);margin:0 0 clamp(16px,1.8vw,28px)!important;padding-bottom:clamp(14px,1.6vw,24px);border-bottom:1px solid rgba(53,45,74,.4)}
body.lang-en .x-callnote{font-family:'Cormorant Garamond',serif;font-weight:500;letter-spacing:-.01em}
.x-big{font-family:var(--serif);font-weight:200;font-size:clamp(30px,4.2vw,76px);line-height:1.16;letter-spacing:-.025em;color:var(--purple);margin:0;max-width:30ch}
body.lang-en .x-big{font-weight:400}
.x-link{display:inline-flex;align-items:center;gap:14px;font-family:var(--sans);font-size:19px;font-weight:600;color:var(--ivory);background:var(--purple);border:1px solid var(--purple);border-radius:999px;padding:19px 36px;text-decoration:none;transition:background .3s ease,color .3s ease,border-color .3s ease}
.x-link svg{transition:transform .3s ease}
.x-link:hover svg{transform:translateX(-5px)}
body.lang-en .x-link:hover svg{transform:scaleX(-1) translateX(-5px)}
.x-link svg,.x-go svg{width:18px;height:18px;stroke:currentColor;fill:none;stroke-width:1.7}
body.lang-en .x-link svg,body.lang-en .x-go svg{transform:scaleX(-1)}
.x-link:hover,.x-link.x-fill:hover{background:#C68E74;color:var(--purple);border-color:#C68E74}
.x-link.x-light{background:var(--ivory);color:var(--purple);border-color:var(--ivory)}
.x-link.x-light:hover{background:#B79B67;color:var(--purple);border-color:#B79B67}
/* numbered rows */
.x-rows{counter-reset:xr;border-bottom:1px solid var(--ln)}
.x-row{counter-increment:xr;display:grid;grid-template-columns:clamp(54px,6vw,110px) minmax(0,1.25fr) minmax(0,1fr) auto;align-items:center;gap:0 clamp(20px,3vw,56px);padding:clamp(24px,2.8vw,46px) clamp(14px,1.6vw,28px);border-top:1px solid var(--ln);color:var(--purple);text-decoration:none;transition:background .35s ease,color .35s ease}
.x-row::before{content:"0" counter(xr);font-family:var(--serif);font-size:clamp(19px,1.6vw,28px);color:var(--terracotta);direction:ltr;transition:color .35s ease}
.x-row h3{font-size:clamp(27px,3.1vw,56px);line-height:1.06;letter-spacing:-.025em;margin:0;color:inherit}
.x-row p{font-family:var(--sans);font-size:clamp(17px,1.3vw,22px);line-height:1.5;margin:0;color:inherit;max-width:34em}
.x-go{display:grid;place-items:center;width:clamp(46px,4vw,66px);height:clamp(46px,4vw,66px);border:1px solid var(--purple);border-radius:50%;transition:background .35s ease,color .35s ease,border-color .35s ease}
@media(hover:hover){
a.x-row:hover,.x-area:hover{background:var(--purple);color:var(--ivory)}
a.x-row:hover::before{color:var(--mustard)}
a.x-row:hover .x-go,.x-area:hover .x-go{background:var(--ivory);color:var(--purple);border-color:var(--ivory)}
}
/* focus areas on the home page */

.x-areas{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid var(--ln);border-bottom:1px solid var(--ln)}
.x-area{display:flex;flex-direction:column;gap:18px;padding:clamp(26px,3vw,50px) clamp(18px,2.2vw,40px);color:var(--purple);text-decoration:none;border-inline-start:1px solid var(--ln);transition:background .35s ease,color .35s ease}
.x-area:first-child{border-inline-start:0}
.x-area h3{font-size:clamp(28px,3vw,54px);line-height:1.06;letter-spacing:-.025em;margin:0;color:inherit}
.x-area p{font-family:var(--sans);font-size:clamp(16.5px,1.2vw,20px);line-height:1.55;margin:0;color:inherit;flex:1}
/* numbers */
.x-nums{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid currentColor}
.x-nums.x-two{grid-template-columns:repeat(2,minmax(0,1fr))}
.x-num{padding:clamp(24px,3vw,48px) clamp(16px,2vw,36px) 0;border-inline-start:1px solid var(--ln)}
.x-num:first-child{border-inline-start:0;padding-inline-start:0}
.x-num strong{display:block;font-family:var(--serif);font-weight:200;font-size:clamp(54px,7.4vw,140px);line-height:1;letter-spacing:-.04em;direction:ltr;text-align:start}
[dir="rtl"] .x-num strong{text-align:right}
.x-num span{display:block;font-family:var(--sans);font-size:clamp(16px,1.2vw,20px);line-height:1.45;margin-top:14px;max-width:22ch}
/* impact band */
.x-impact,.x-dark{background:var(--purple);color:var(--ivory);--ln:#B79B67}
.x-impact .x-eyebrow,.x-dark .x-eyebrow{color:#B79B67!important}
.x-impact .x-num strong,.x-dark .x-num strong{color:#B79B67}
.x-impact .x-eyebrow,.x-impact .x-h2,.x-dark .x-eyebrow,.x-dark .x-h2{color:var(--ivory)}
.x-impact .x-nums,.x-dark .x-nums{border-top-color:var(--ln)}
.x-msg{display:grid;grid-template-columns:minmax(0,1.5fr) auto;gap:clamp(28px,5vw,90px);align-items:end;margin-top:clamp(52px,6.5vw,120px)}
.x-msg p{white-space:pre-line;max-width:none!important;font-family:var(--serif);font-weight:200;font-size:clamp(25px,2.9vw,52px);line-height:1.22;letter-spacing:-.02em;color:var(--ivory);margin:0;max-width:26ch}
body.lang-en .x-msg p{font-weight:400}
.x-grants{background:#AAB19A;--ln:#352D4A}
.x-vision{padding:clamp(48px,5.5vw,104px) 0 clamp(40px,4.5vw,84px)}
.x-vision .x-big{font-size:clamp(32px,4.8vw,92px);line-height:1.1}
/* inner pages */
.x-top{padding-bottom:clamp(40px,5vw,80px)}
.x-lead-top{margin-top:clamp(28px,3.4vw,54px)}
.x-in{padding:clamp(52px,6.5vw,116px) 0;border-top:1px solid var(--ln)}
.x-in .x-h2{font-size:clamp(34px,4.4vw,84px)}
.x-in .x-head{margin-bottom:clamp(30px,4vw,62px)}
.x-tint{background:#AAB19A;--ln:#352D4A}
.x-after{margin-top:clamp(30px,3.6vw,56px)}
.x-cta{padding-top:0;border-top:0}
.x-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border-top:1px solid var(--ln)}
.x-list li{font-family:var(--serif);font-weight:300;font-size:clamp(20px,1.9vw,32px);line-height:1.25;padding:clamp(20px,2.2vw,34px) clamp(14px,1.6vw,26px);border-bottom:1px solid var(--ln);border-inline-start:1px solid var(--ln)}
.x-list li:nth-child(3n+1){border-inline-start:0;padding-inline-start:0}
.x-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(16px,1.8vw,28px)}
.x-cards.x-three{grid-template-columns:repeat(3,minmax(0,1fr))}
.x-card{display:flex;flex-direction:column;gap:12px;padding:clamp(24px,2.6vw,42px);background:var(--ivory);border-top:2px solid var(--terracotta)}
.x-card h3{font-size:clamp(24px,2.2vw,38px);line-height:1.12;letter-spacing:-.02em;margin:0}
.x-card p{font-family:var(--sans);font-size:clamp(16.5px,1.15vw,19px);line-height:1.55;margin:0;color:var(--purple)}
.x-card .x-proj{font-weight:600;font-size:15.5px;letter-spacing:.02em}
.x-card .x-res{margin-top:auto;padding-top:16px;border-top:1px solid var(--ln);font-weight:600}
.x-prize{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr);gap:clamp(28px,5vw,90px)}
.x-prize h3{font-family:var(--sans);font-size:15px;font-weight:600!important;letter-spacing:.05em;margin:0 0 14px}
.x-names{list-style:none;margin:0;padding:0;border-top:1px solid var(--ln)}
.x-names li{font-family:var(--serif);font-weight:300;font-size:clamp(20px,1.9vw,32px);line-height:1.25;padding:16px 0;border-bottom:1px solid var(--ln)}
.x-prize>div:last-child .x-names{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:clamp(20px,3vw,50px)}
.x-prize>div:last-child .x-names li{font-size:clamp(18px,1.5vw,25px)}
@media(max-width:900px){
.x-head,.x-msg,.x-prize{grid-template-columns:1fr;align-items:start}
.x-row{grid-template-columns:auto minmax(0,1fr) auto;gap:8px 14px;align-items:start}
.x-row::before{padding-top:.35em}
.x-row p{grid-column:2;grid-row:2}
.x-row .x-go{grid-column:3;grid-row:1;width:42px;height:42px}
.x-areas{grid-template-columns:1fr}
.x-area{border-inline-start:0;border-top:1px solid var(--ln)}
.x-area:first-child{border-top:0}
.x-nums{grid-template-columns:repeat(2,minmax(0,1fr))}
.x-num{border-inline-start:0;padding-inline:0 12px;padding-bottom:22px}
.x-list,.x-cards,.x-cards.x-three,.x-prize>div:last-child .x-names{grid-template-columns:1fr}
.x-list li{border-inline-start:0;padding-inline-start:0}
}

/* ── דרך הפעולה בעמוד הבית: צילום + שלושה אפיקים ── */
.x-way2{--acc:#C68E74;overflow:hidden;padding:clamp(72px,8.5vw,160px) 0 clamp(80px,9vw,170px)}
.x-way2[data-acc="1"]{--acc:#AAB19A}.x-way2[data-acc="2"]{--acc:#B79B67}
.w2{display:grid;grid-template-columns:minmax(0,1.12fr) minmax(0,.88fr);gap:clamp(40px,7vw,130px);align-items:center}
.w2-head{margin-bottom:clamp(30px,3.6vw,60px)}
.x-way2 .x-h2{font-size:clamp(34px,3.7vw,72px);max-width:none;line-height:1.1}
.w2-l{display:block}
.w2-tabs{border-top:1px solid var(--ln)}
.w2-item{position:relative;border-bottom:1px solid var(--ln)}
.w2-item::before{content:"";position:absolute;inset-inline-start:0;bottom:-1px;height:2px;width:100%;background:var(--acc);transform:scaleX(0);transform-origin:right;transition:transform .7s cubic-bezier(.2,.7,.2,1),background .6s ease}
body.lang-en .w2-item::before{transform-origin:left}
.w2-item.on::before{transform:scaleX(1)}
.w2-tab{all:unset;box-sizing:border-box;display:flex;align-items:baseline;gap:clamp(16px,2vw,34px);width:100%;padding:clamp(20px,2vw,32px) 0;cursor:pointer;color:var(--purple)}
.w2-tab:focus-visible{outline:2px solid var(--purple);outline-offset:4px}
.w2-n{font-family:var(--sans);font-size:15px;font-weight:600;letter-spacing:.06em;opacity:.5;min-width:2.2em;transition:color .6s ease,opacity .4s ease}
.w2-item.on .w2-n{color:var(--acc);opacity:1}
.w2-title{flex:1;font-family:var(--serif);font-size:clamp(24px,2.5vw,44px);font-weight:300;line-height:1.15;letter-spacing:-.015em;transition:color .4s ease}
body.lang-en .w2-title{font-family:'Cormorant Garamond',serif;font-weight:500}
.w2-mark{width:22px;height:22px;align-self:center;flex:none;color:var(--purple);transition:transform .5s cubic-bezier(.2,.7,.2,1),color .5s ease}
.w2-mark svg{display:block;width:100%;height:100%;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.w2-item.on .w2-mark{transform:rotate(180deg);color:var(--acc)}
.w2-panel{display:grid;grid-template-rows:0fr;transition:grid-template-rows .6s cubic-bezier(.2,.7,.2,1)}
.w2-panel>div{overflow:hidden;min-height:0}
.w2-item.on .w2-panel{grid-template-rows:1fr}
.w2-panel p{font-family:var(--sans);font-size:clamp(18px,1.45vw,24px);line-height:1.55;margin:0;padding:0 0 clamp(22px,2.2vw,34px);max-width:30em;opacity:0;transform:translateY(8px);transition:opacity .5s ease .1s,transform .6s ease .1s}
.w2-item.on .w2-panel p{opacity:1;transform:none}
.w2-media{position:relative;margin-block:clamp(0px,2vw,40px);width:100%;max-width:560px;justify-self:end}
.w2-block{position:absolute;inset-inline-end:clamp(-22px,-1.3vw,-12px);top:clamp(-22px,-1.3vw,-12px);width:34%;height:26%;background:var(--acc);transition:background .7s ease}
.w2-frame{position:relative;aspect-ratio:4/5;overflow:hidden;background:var(--purple)}
.w2-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.045);transition:opacity .9s ease,transform 1.6s cubic-bezier(.2,.7,.2,1)}
.w2-img.on{opacity:1;transform:none}
.w2-credit{position:absolute;inset-inline-end:12px;bottom:10px;font-family:var(--sans);font-size:12px;color:var(--ivory);opacity:0;transition:opacity .5s ease;text-shadow:0 1px 6px rgba(0,0,0,.6)}
.x-way2[data-acc="2"] .w2-credit{opacity:.85}
.w2-line{position:absolute;z-index:2;bottom:11%;left:34%;width:calc(66% + clamp(40px,7vw,130px));overflow:visible;pointer-events:none}
body.lang-en .w2-line{left:auto;right:34%;transform:scaleX(-1)}
.w2-line path{fill:none;stroke:var(--acc);stroke-width:2.2;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke .7s ease}
.w2-media.in .w2-line path{animation:w2draw 1.7s cubic-bezier(.4,0,.2,1) .15s both}
@keyframes w2draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
@media(max-width:900px){
.w2{grid-template-columns:1fr;gap:0}
.w2-copy{display:contents}
.w2-head{order:1;margin-bottom:28px}.w2-media{order:2;max-width:none;width:auto;justify-self:stretch;margin:14px 0 34px;margin-inline-start:18px}.w2-tabs{order:3}.w2-end{order:4}
.w2-frame{aspect-ratio:5/4}
.w2-block{top:-10px;inset-inline-end:-10px;width:34%;height:30%}
.w2-line{left:8%;width:88%;bottom:8%}body.lang-en .w2-line{right:8%}
.w2-panel p{padding-inline-start:0;font-size:17px}
.w2-title{font-size:24px}
}
@media(prefers-reduced-motion:reduce){.w2-img,.w2-panel,.w2-panel p,.w2-item::before{transition:none}.w2-media .w2-line path{animation:none!important;stroke-dashoffset:0}}

/* ── תחומי המיקוד בעמוד הבית: פסיפס מגזיני בגריד אחד ── */
.x-focus2{overflow:hidden;padding:clamp(40px,5vw,96px) 0 clamp(72px,8vw,150px)}
.f2-head{position:relative;margin-bottom:clamp(30px,3.6vw,64px)}
.x-focus2 .x-h2{font-size:clamp(34px,3.7vw,72px);max-width:none}
.f2-line{position:absolute;inset-inline-end:0;bottom:-6px;width:min(44%,620px);overflow:visible;pointer-events:none}
body.lang-en .f2-line{transform:scaleX(-1)}
.f2-line path{fill:none;stroke:#B79B67;stroke-width:2.2;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1}
.f2-head.in .f2-line path{animation:w2draw 2s cubic-bezier(.4,0,.2,1) .2s both}
.f2-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,3.4vw,64px);align-items:stretch}
.f2-col{display:flex;flex-direction:column;gap:clamp(28px,3vw,56px);min-width:0}
.f2-item{color:var(--purple);text-decoration:none;--acc:#C68E74;min-width:0}
.f2-b{--acc:#AAB19A}.f2-c{--acc:#B79B67}
.f2-t{position:relative;font-size:clamp(34px,3.3vw,64px);line-height:1.04;letter-spacing:-.03em;margin:0;padding-bottom:.26em;color:var(--purple)}
.f2-t::after{content:"";position:absolute;inset-inline-start:0;bottom:0;height:4px;width:1.5em;background:var(--acc);transition:width .7s cubic-bezier(.2,.7,.2,1)}
.f2-item:hover .f2-t::after,.f2-item:focus-visible .f2-t::after{width:100%}
.f2-p{font-family:var(--sans);font-size:clamp(16.5px,1.2vw,20px);line-height:1.5;color:var(--purple);max-width:30em}
.f2-go{display:inline-flex;align-items:center;gap:10px;font-family:var(--sans);font-size:15.5px;font-weight:700;color:var(--purple);align-self:flex-start;border-bottom:1.5px solid transparent;padding-bottom:2px;transition:border-color .4s ease,gap .4s ease}
.f2-item:hover .f2-go,.f2-item:focus-visible .f2-go{border-color:var(--acc);gap:16px}
.f2-go svg{width:17px;height:17px;stroke:currentColor;fill:none;stroke-width:1.8}
body.lang-en .f2-go svg{transform:scaleX(-1)}
.f2-item:focus-visible{outline:2px solid var(--purple);outline-offset:6px}
.f2-ph{position:relative;display:block;overflow:hidden;background:var(--purple)}
.f2-ph img{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:cover;transition:transform 1.6s cubic-bezier(.2,.7,.2,1)}
.f2-a .f2-ph img{object-position:50% 70%}.f2-c .f2-ph img{object-position:50% 40%}
.f2-item:hover .f2-ph img,.f2-item:focus-visible .f2-ph img{transform:scale(1.04)}
/* ימין: חינוך ונוער. כותרת גדולה, תמונה, תיאור */
.f2-a{display:flex;flex-direction:column;gap:clamp(16px,1.6vw,26px)}
.f2-a .f2-cap{display:contents}
.f2-a .f2-t{order:1;font-size:clamp(40px,4.4vw,86px)}
.f2-a .f2-ph{order:2;aspect-ratio:16/10}
.f2-a .f2-p{order:3}.f2-a .f2-go{order:4}
/* שמאל: שני תחומים, טקסט לצד תמונה קטנה */
.f2-b,.f2-c{flex:1 1 0;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,40%);gap:clamp(18px,2vw,36px);align-items:stretch}
.f2-b .f2-ph,.f2-c .f2-ph{grid-column:2;grid-row:1;min-height:clamp(190px,15vw,280px)}
.f2-b .f2-cap,.f2-c .f2-cap{grid-column:1;grid-row:1;display:flex;flex-direction:column;gap:clamp(12px,1.2vw,20px);justify-content:center}
@media(max-width:900px){
.f2-grid{grid-template-columns:1fr;gap:44px}
.f2-col{gap:44px}
.f2-item,.f2-b,.f2-c{display:flex;flex-direction:column;gap:14px;flex:none}
.f2-item .f2-cap{display:contents}
.f2-item .f2-t,.f2-a .f2-t{order:1;font-size:38px}
.f2-item .f2-ph{order:2;aspect-ratio:16/10;min-height:0}
.f2-item .f2-p{order:3}.f2-item .f2-go{order:4}
.f2-line{width:60%;bottom:-18px}
}
@media(prefers-reduced-motion:reduce){.f2-ph img,.f2-go,.f2-t::after{transition:none}.f2-line path{animation:none!important;stroke-dashoffset:0}}
"""


# כל הכפתורים באותה צורה (27.12, לירון: "כל הכפתורים צריכים להיות אותה צורה"): מעוגל, מלא, עם חץ.
CSS += """
.btn,.gr-btn{border-radius:999px!important}
.story-more{display:inline-flex!important;align-items:center;gap:14px;font-family:var(--sans);font-size:19px!important;font-weight:600;padding:19px 36px!important;min-height:0!important;letter-spacing:0;background:var(--purple)!important;color:var(--ivory)!important;border:1px solid var(--purple)!important;transition:background .3s ease,color .3s ease,border-color .3s ease}
.story-more::after{content:"";width:18px;height:18px;flex-shrink:0;background:currentColor;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='1.7'%3E%3Cpath d='M19 12H5M12 5l-7 7 7 7'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='1.7'%3E%3Cpath d='M19 12H5M12 5l-7 7 7 7'/%3E%3C/svg%3E") center/contain no-repeat;transition:transform .3s ease}
.story-more:hover{background:#C68E74!important;color:var(--purple)!important;border-color:#C68E74!important;transform:none!important}
.story-more:hover::after{transform:translateX(-5px)}
body.lang-en .story-more::after{transform:scaleX(-1)}
body.lang-en .story-more:hover::after{transform:scaleX(-1) translateX(-5px)}
.gr-btn:hover{background:#C68E74!important;color:var(--purple)!important;transform:none!important}
"""


# ── תחומי המיקוד בעמוד הבית: תערוכה (27.12) ──
CSS += """
.x-focus3{--active:#C68E74;overflow:hidden;padding:clamp(40px,5vw,96px) 0 clamp(64px,7vw,130px)}
.x-focus3[data-active="1"]{--active:#AAB19A}.x-focus3[data-active="2"]{--active:#B79B67}
.x-focus3 .fe-head{margin-bottom:clamp(22px,2.6vw,44px)}
.x-focus3 .x-h2{font-size:clamp(34px,3.7vw,72px);max-width:none}
.fe-stage{height:clamp(340px,min(38vw,58vh),600px);position:relative;isolation:isolate;direction:ltr}
.fe-stage::before{content:"";position:absolute;left:0;right:0;top:24%;bottom:8%;background:var(--purple);z-index:-1}
.fe-poster{position:absolute;display:block;border:0;border-radius:0;background:var(--purple);padding:0;margin:0;overflow:visible;-webkit-appearance:none;appearance:none;font-family:inherit;cursor:pointer;isolation:isolate;box-sizing:border-box;width:30%;height:72%;top:13%;left:0;z-index:1;--tone:#C68E74;
  transition:width .62s cubic-bezier(.25,.75,.25,1),height .62s cubic-bezier(.25,.75,.25,1),left .62s cubic-bezier(.25,.75,.25,1),top .62s cubic-bezier(.25,.75,.25,1)}
.fe-poster[data-i="1"]{--tone:#AAB19A}.fe-poster[data-i="2"]{--tone:#B79B67}
.fe-poster[data-slot="right"]{left:70%}
.fe-poster[data-slot="left"]{left:0}
.fe-poster[data-slot="center"]{left:26%;width:48%;height:94%;top:0;z-index:3;cursor:default}
.fe-poster::before{content:"";position:absolute;inset:0;z-index:-1;background:var(--tone);opacity:0;transition:transform .5s,opacity .4s}
.fe-poster[data-slot="center"]::before{transform:translate(-14px,14px);opacity:1}
.fe-photo{position:absolute;inset:0;overflow:hidden;display:block;background:var(--purple)}
.fe-photo img{width:100%;height:100%;display:block;object-fit:cover;object-position:50% 71%;transition:transform .65s}
.fe-poster[data-i="1"] img{object-position:50% 60%}
.fe-poster[data-i="2"] img{object-position:50% 34%}
.fe-photo::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 40%,rgba(35,29,49,.75) 85%,rgba(35,29,49,.91) 100%)}
.fe-poster:not([data-slot="center"]) .fe-photo::after{background:linear-gradient(180deg,rgba(53,45,74,.08) 0%,transparent 35%,rgba(32,27,47,.79) 85%,rgba(32,27,47,.87) 100%)}
.fe-title{position:absolute;display:block;color:var(--ivory);z-index:2;bottom:18px;right:18px;left:18px;font-family:var(--serif);font-weight:400;font-size:clamp(23px,2.5vw,40px);line-height:1.15;letter-spacing:-.03em;text-align:right;transition:font-size .5s;pointer-events:none}
body.lang-en .fe-title{text-align:left;letter-spacing:-.01em}
.fe-poster[data-slot="center"] .fe-title{font-size:clamp(32px,4.2vw,72px);bottom:24px;right:26px;left:26px}
.fe-poster[data-slot="left"] .fe-title{right:20%;left:14px}
.fe-poster[data-slot="right"] .fe-title{left:20%;right:14px}
.fe-poster[data-slot="center"] .fe-title::after{content:"";display:block;width:52px;height:4px;margin-top:14px;background:var(--tone)}
body:not(.lang-en) .fe-poster[data-slot="center"] .fe-title::after{margin-right:0;margin-left:auto}
.fe-poster:focus-visible{outline:3px solid #B79B67;outline-offset:4px}
@media(hover:hover){.fe-poster:not([data-slot="center"]):hover img{transform:scale(1.04)}}
.fe-detail{margin:6px auto 0;display:grid;grid-template-columns:1fr auto;align-items:center;gap:28px;min-height:96px;width:95%;padding:20px 0 0;border-top:1px solid rgba(53,45,74,.31)}
.fe-copy{margin:0;font-family:var(--sans);font-size:clamp(17px,1.5vw,24px);font-weight:500;line-height:1.45;max-width:34em;color:var(--purple)}
.fe-more{color:var(--purple);display:flex;align-items:center;min-height:44px;gap:14px;font-family:var(--sans);font-size:clamp(16px,1.15vw,19px);font-weight:700;text-decoration:none;white-space:nowrap}
.fe-dot{width:48px;height:48px;background:var(--active);border-radius:50%;display:flex;align-items:center;justify-content:center;transition:background .4s,transform .3s}
.fe-dot svg{width:22px;height:22px;stroke:var(--purple);fill:none;stroke-width:1.8}
body.lang-en .fe-dot svg{transform:scaleX(-1)}
.fe-more:hover .fe-dot{transform:translateX(-5px)}
body.lang-en .fe-more:hover .fe-dot{transform:translateX(5px)}
.fe-more:focus-visible{outline:2px solid var(--purple);outline-offset:6px}
@media(max-width:700px){
.fe-stage{height:clamp(320px,96vw,430px)}
.fe-stage::before{top:28%;bottom:0}
.fe-poster[data-slot="center"]{left:4%;width:92%;height:67%;top:0}
.fe-poster[data-slot="right"]{left:51%;width:48%;height:28%;top:72%}
.fe-poster[data-slot="left"]{left:1%;width:48%;height:28%;top:72%}
.fe-poster[data-slot="left"] .fe-title,.fe-poster[data-slot="right"] .fe-title{font-size:19px;left:9px;right:9px;bottom:8px}
.fe-poster[data-slot="center"] .fe-title{font-size:34px;bottom:16px;right:16px;left:16px}
.fe-poster[data-slot="center"]::before{transform:translate(-6px,6px)}
.fe-detail{width:100%;grid-template-columns:1fr;gap:8px;margin-top:22px;padding-top:16px;min-height:0}
.fe-copy{font-size:17px}
.fe-more{font-size:15.5px;justify-self:start}
.fe-dot{width:42px;height:42px}
}
@media(prefers-reduced-motion:reduce){.fe-poster,.fe-poster::before,.fe-photo img,.fe-title,.fe-dot{transition:none!important}}
"""

# ── עמוד הבית, "לזכר ברי": האיור על חצי מהעמוד, נמס לתוך הרקע בלי מסגרת (27.12) ──
CSS += """
body.page-home .story-photo{background:none;border-radius:0;overflow:visible;aspect-ratio:1}
body.page-home .story-photo img{mix-blend-mode:multiply;-webkit-mask-image:radial-gradient(ellipse 53% 53% at 50% 50%,#000 76%,transparent 100%);mask-image:radial-gradient(ellipse 53% 53% at 50% 50%,#000 76%,transparent 100%)}
@media(min-width:981px){
body.page-home .story-hero{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(16px,2.4vw,48px)}
body.page-home .story-hero{align-items:center}
body.page-home .story-photo{max-width:none;width:min(49vw,84vh,880px);justify-self:end;margin:clamp(-60px,-3vw,-20px) 0}
}
"""


# ---- עמודי המענקים והקול הקורא (28.12): עיצוב חדש. רק תוכן קיים ומאושר, בלי תאריכים מומצאים. ----
GRANTS_CSS = """<style>
#gp{direction:rtl;color:var(--purple);--line:rgba(53,45,74,.22);--pad:var(--gutter)}
body.lang-en #gp{direction:ltr}
#gp h1,#gp h2,#gp h3,#gp p,#gp ul{margin:0}
#gp h1,#gp h2,#gp h3{font-family:var(--serif);font-weight:300;line-height:1.08;letter-spacing:-.04em}
body.lang-en #gp h1,body.lang-en #gp h2,body.lang-en #gp h3{font-family:'Cormorant Garamond',serif;font-weight:500;letter-spacing:-.015em}
#gp svg{width:18px;height:18px;stroke:currentColor;fill:none;stroke-width:1.8;flex:none}
body.lang-en #gp svg{transform:scaleX(-1)}
.gp-crumb{font-family:var(--sans);font-size:17px;font-weight:600;display:flex;align-items:center;gap:12px;margin-bottom:26px!important}
.gp-crumb::before{content:"";width:35px;height:1px;background:currentColor}
.gp-crumb a{color:inherit;text-decoration:none;border-bottom:1px solid currentColor}

/* פתיחה */
.gp-hero{background:#AAB19A;padding:clamp(56px,7vw,120px) var(--pad) clamp(60px,7vw,116px)!important;position:relative;overflow:hidden}
.gp-hero::after{content:"";position:absolute;inset-inline-end:-9vw;bottom:-18vw;width:46vw;aspect-ratio:1;border-radius:50%;border:1px solid rgba(53,45,74,.28);pointer-events:none}
.gp-hero-grid{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.85fr);gap:clamp(30px,7vw,130px);align-items:end;position:relative;z-index:1}
#gp .gp-hero h1{font-size:clamp(56px,7.6vw,138px);max-width:7em}
.gp-lead{font-family:var(--sans);font-size:clamp(19px,1.6vw,27px);line-height:1.55;max-width:27em;margin-top:clamp(24px,2.6vw,40px)!important}
.gp-slip{display:block;background:var(--ivory);color:var(--purple);text-decoration:none;padding:clamp(26px,2.6vw,42px);border-radius:4px;transform:rotate(-2.2deg);box-shadow:0 26px 50px -28px rgba(53,45,74,.55);transition:transform .45s cubic-bezier(.2,.7,.2,1),box-shadow .45s ease;position:relative}
body.lang-en .gp-slip{transform:rotate(2.2deg)}
.gp-slip.fu.in{transform:rotate(-2.2deg)}body.lang-en .gp-slip.fu.in{transform:rotate(2.2deg)}
.gp-slip.fu.in:hover,.gp-slip.fu.in:focus-visible{transform:rotate(0) translateY(-6px)}
.gp-slip:hover,.gp-slip:focus-visible{transform:rotate(0) translateY(-6px);box-shadow:0 34px 60px -28px rgba(53,45,74,.6)}
.gp-slip::before{content:"";position:absolute;top:0;inset-inline:clamp(26px,2.6vw,42px);height:5px;background:#C68E74}
.gp-slip-k{font-family:var(--sans);font-size:15px;font-weight:600;letter-spacing:.04em;opacity:.7}
.gp-slip-t{display:flex;align-items:flex-start;gap:14px;font-family:var(--serif);font-weight:300;font-size:clamp(28px,2.7vw,46px);line-height:1.15;letter-spacing:-.03em;margin:16px 0 clamp(26px,3vw,46px)}
body.lang-en .gp-slip-t{font-family:'Cormorant Garamond',serif;font-weight:500;letter-spacing:-.01em}
.gp-pulse{flex:none;width:12px;height:12px;border-radius:50%;background:#C68E74;margin-top:.5em;box-shadow:0 0 0 0 rgba(198,142,116,.55);animation:gpPulse 2.4s ease-out infinite}
@keyframes gpPulse{0%{box-shadow:0 0 0 0 rgba(198,142,116,.55)}70%,100%{box-shadow:0 0 0 16px rgba(198,142,116,0)}}
.gp-slip-go{display:flex;align-items:center;justify-content:space-between;gap:14px;border-top:1px solid var(--line);padding-top:18px;font-family:var(--sans);font-size:18px;font-weight:600}
.gp-slip-go svg{transition:transform .3s ease}
.gp-slip:hover .gp-slip-go svg{transform:translateX(-6px)}
body.lang-en .gp-slip:hover .gp-slip-go svg{transform:scaleX(-1) translateX(-6px)}

/* תחומי התמיכה */
.gp-areas{padding:clamp(60px,7vw,120px) var(--pad) clamp(50px,6vw,100px)!important}
.gp-head{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,6vw,110px);align-items:end;margin-bottom:clamp(30px,4vw,60px)}
#gp .gp-head h2{font-size:clamp(40px,4.8vw,84px)}
.gp-head p{font-family:var(--sans);font-size:clamp(18px,1.4vw,23px);line-height:1.55;max-width:28em}
.gp-list{list-style:none;padding:0;border-top:1px solid var(--line)}
.gp-item{border-bottom:1px solid var(--line)}
.gp-item a{display:grid;grid-template-columns:clamp(54px,6vw,110px) minmax(0,.9fr) minmax(0,1.25fr) clamp(120px,14vw,230px) 54px;gap:clamp(16px,2.4vw,44px);align-items:center;padding:clamp(22px,2.4vw,38px) clamp(0px,1vw,18px);color:inherit;text-decoration:none;position:relative;transition:padding .4s ease}
.gp-item a::before{content:"";position:absolute;inset:0;background:var(--tone);transform:scaleY(0);transform-origin:bottom;transition:transform .45s cubic-bezier(.2,.7,.2,1);z-index:0}
.gp-item a:hover::before,.gp-item a:focus-visible::before{transform:scaleY(1)}
.gp-item a>*{position:relative;z-index:1}
.gp-item a:hover,.gp-item a:focus-visible{padding-inline:clamp(14px,2vw,34px)}
.gp-n{font-family:'Heebo',sans-serif;font-weight:300;font-size:clamp(34px,3.6vw,64px);line-height:1;letter-spacing:-.05em;color:var(--tone);transition:color .3s ease;direction:ltr;text-align:start}
.gp-item a:hover .gp-n,.gp-item a:focus-visible .gp-n{color:var(--purple)}
#gp .gp-item h3{font-size:clamp(30px,3.3vw,58px)}
.gp-item p{font-family:var(--sans);font-size:clamp(17px,1.3vw,22px);line-height:1.55}
.gp-ph{display:block;aspect-ratio:16/10;overflow:hidden;border-radius:3px;background:var(--tone)}
.gp-ph img{width:100%;height:100%;object-fit:cover;display:block;filter:grayscale(1);mix-blend-mode:multiply;transition:filter .5s ease,transform .7s ease}
.gp-item a:hover .gp-ph img,.gp-item a:focus-visible .gp-ph img{filter:none;mix-blend-mode:normal;transform:scale(1.05)}
.gp-arrow{width:54px;height:54px;border-radius:50%;border:1px solid var(--purple);display:grid;place-items:center;transition:background .3s ease,color .3s ease}
.gp-item a:hover .gp-arrow,.gp-item a:focus-visible .gp-arrow{background:var(--purple);color:var(--ivory)}

/* מספרי השנה */
.gp-year{background:var(--purple);color:var(--ivory);padding:clamp(54px,6vw,104px) var(--pad)!important}
.gp-year-grid{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.6fr);gap:clamp(30px,6vw,110px);align-items:start}
#gp .gp-year h2{font-size:clamp(36px,4vw,70px);color:var(--ivory)}
.gp-year-k{font-family:var(--sans);font-size:17px;font-weight:600;color:#B79B67;margin-bottom:18px!important}
.gp-nums{display:grid;grid-template-columns:1.25fr 1fr 1fr 1fr;border-top:1px solid rgba(243,240,232,.3)}
.gp-num{padding:clamp(20px,2vw,34px) clamp(14px,1.6vw,28px) 0;border-inline-start:1px solid rgba(243,240,232,.3)}
.gp-num:first-child{border-inline-start:0;padding-inline-start:0}
.gp-num strong{display:block;font-family:'Heebo',sans-serif;font-weight:300;font-size:clamp(52px,5.4vw,100px);line-height:.9;letter-spacing:-.06em;font-variant-numeric:tabular-nums;direction:ltr;text-align:start}
body.lang-en .gp-num strong{text-align:start}
.gp-num:first-child strong{font-size:clamp(76px,8.6vw,160px);color:#AAB19A}
.gp-num span{display:block;font-family:var(--sans);font-size:clamp(16px,1.25vw,21px);margin-top:14px;line-height:1.3}
.gp-year-go{display:inline-flex;align-items:center;gap:12px;margin-top:clamp(30px,3.4vw,54px);font-family:var(--sans);font-size:18px;font-weight:600;color:var(--ivory);text-decoration:none;border:1px solid rgba(243,240,232,.55);border-radius:999px;padding:15px 28px;transition:background .3s ease,color .3s ease}
.gp-year-go:hover,.gp-year-go:focus-visible{background:var(--ivory);color:var(--purple)}

/* סיום */
.gp-end{padding:clamp(56px,6.5vw,110px) var(--pad)!important;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(26px,6vw,110px);align-items:center}
#gp .gp-end h2{font-size:clamp(40px,5vw,90px)}
.gp-end-links{display:flex;flex-direction:column;border-top:1px solid var(--line)}
.gp-end-links a{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:22px 0;border-bottom:1px solid var(--line);font-family:var(--sans);font-size:clamp(19px,1.5vw,24px);font-weight:600;color:var(--purple);text-decoration:none;transition:padding .3s ease,color .3s ease}
.gp-end-links a:hover,.gp-end-links a:focus-visible{padding-inline:14px;color:#9a6248}

/* עמוד הקול הקורא */
.cp-hero{background:var(--purple);color:var(--ivory);padding:clamp(56px,7vw,120px) var(--pad) clamp(54px,6vw,100px)!important;position:relative;overflow:hidden}
.cp-hero::after{content:"";position:absolute;inset-inline-end:-12vw;top:-20vw;width:52vw;aspect-ratio:1;border-radius:50%;border:1px solid rgba(243,240,232,.2);pointer-events:none}
.cp-hero .gp-crumb{color:#B79B67}
#gp .cp-hero h1{font-size:clamp(64px,10vw,180px);color:var(--ivory);position:relative;z-index:1}
.cp-status{display:inline-flex;align-items:center;gap:16px;margin-top:clamp(28px,3.4vw,54px)!important;font-family:var(--sans);font-size:clamp(20px,1.9vw,31px);font-weight:500;background:rgba(243,240,232,.09);border:1px solid rgba(243,240,232,.3);border-radius:999px;padding:14px 28px;position:relative;z-index:1}
.cp-status .gp-pulse{margin-top:0}
.cp-cards{padding:0 var(--pad) clamp(40px,5vw,80px)!important;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(14px,1.6vw,28px);margin-top:calc(-1*clamp(26px,3vw,48px));position:relative;z-index:2}
.cp-card{background:var(--tone);padding:clamp(24px,2.5vw,42px);min-height:clamp(220px,19vw,330px);display:flex;flex-direction:column;justify-content:space-between;gap:26px;border-radius:4px;transition:transform .45s cubic-bezier(.2,.7,.2,1)}
.cp-card:hover{transform:translateY(-8px)}
.cp-card.fu{transition:opacity .9s ease,transform .9s ease}
.cp-card.fu.in:nth-child(2){transition-delay:.12s}.cp-card.fu.in:nth-child(3){transition-delay:.24s}
.cp-card-top{display:flex;align-items:baseline;justify-content:space-between;gap:14px}
#gp .cp-card h2,body.lang-en #gp .cp-card h2{font-family:var(--sans);font-size:clamp(17px,1.3vw,21px);font-weight:600;letter-spacing:0;line-height:1.3}
.cp-card-n{font-family:'Heebo',sans-serif;font-weight:300;font-size:clamp(30px,3vw,52px);line-height:1;letter-spacing:-.05em;opacity:.55;direction:ltr}
.cp-val{font-family:var(--serif);font-weight:300;font-size:clamp(30px,3vw,54px);line-height:1.1;letter-spacing:-.035em}
body.lang-en .cp-val{font-family:'Cormorant Garamond',serif;font-weight:500;letter-spacing:-.01em}
.cp-topics{list-style:none;padding:0;display:flex;flex-direction:column;border-top:1px solid rgba(53,45,74,.3)}
.cp-topics a{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:1px solid rgba(53,45,74,.3);font-family:var(--serif);font-weight:300;font-size:clamp(22px,2vw,34px);letter-spacing:-.03em;color:var(--purple);text-decoration:none;transition:padding .3s ease}
body.lang-en .cp-topics a{font-family:'Cormorant Garamond',serif;font-weight:500;letter-spacing:-.01em}
.cp-topics a:hover,.cp-topics a:focus-visible{padding-inline:10px}
.cp-end{padding:clamp(20px,3vw,50px) var(--pad) clamp(60px,7vw,116px)!important;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(26px,6vw,110px);align-items:end}
.cp-end p{font-family:var(--sans);font-size:clamp(19px,1.6vw,27px);line-height:1.55;max-width:27em}

@media(max-width:900px){
  .gp-hero-grid,.gp-head,.gp-year-grid,.gp-end,.cp-end{grid-template-columns:1fr}
  .gp-slip{max-width:440px}
  .gp-item a{grid-template-columns:44px minmax(0,1fr) 46px;row-gap:12px}
  .gp-item p{grid-column:2/4}
  .gp-ph{grid-column:2/4;grid-row:4}
  .gp-ph img{filter:none;mix-blend-mode:normal}
  .gp-arrow{grid-column:3;grid-row:1;width:46px;height:46px}
  .gp-nums{grid-template-columns:1fr 1fr}
  .gp-num{padding-bottom:22px}
  .gp-num:nth-child(3){border-inline-start:0;padding-inline-start:0}
  .gp-num:nth-child(n+3){border-top:1px solid rgba(243,240,232,.3)}
  .cp-cards{grid-template-columns:1fr}
  .cp-card{min-height:0}
  .cp-status{border-radius:18px;align-items:flex-start}
  .cp-status .gp-pulse{margin-top:.55em}
}
@media(prefers-reduced-motion:reduce){.gp-pulse{animation:none}.gp-slip,.gp-item a::before,.cp-card{transition:none}}
.cp-topics li>span{display:block;padding:14px 0;border-bottom:1px solid rgba(53,45,74,.3);font-family:var(--serif);font-weight:300;font-size:clamp(21px,1.8vw,30px);line-height:1.3;letter-spacing:-.03em;color:var(--purple)}
body.lang-en .cp-topics li>span{font-family:'Cormorant Garamond',serif;font-weight:500;letter-spacing:-.01em}
/* 28.12: ההודעה על מועד הקול הקורא גדולה ובולטת */
#gp .cp-hero h1{font-size:clamp(40px,5.4vw,96px)}
.cp-status{display:flex;align-items:flex-start;gap:clamp(14px,1.6vw,28px);max-width:15em;background:none;border:0;border-radius:0;padding:0;font-family:var(--serif);font-weight:300;font-size:clamp(38px,6.2vw,118px);line-height:1.1;letter-spacing:-.035em;color:var(--ivory)}
body.lang-en .cp-status{font-family:'Cormorant Garamond',serif;font-weight:500;letter-spacing:-.01em}
.cp-status .gp-pulse{margin-top:.42em;flex-shrink:0}
.gp-slip-t{font-size:clamp(30px,3vw,52px)}
</style>"""

GRANT_TONES = ["#C68E74", "#AAB19A", "#B79B67"]
CALL_CLOSED = ("הקול הקורא ייפתח במהלך חודש מרץ 2027.", "The call for proposals will open during March 2027.")   # 28.12, לפי לירון
# 28.12 (הנוסח של לירון): לקרן שני תחומי מיקוד. אין עדיין תיאור ותמונה לתחום השני.
PEN_LINE = "M4,74 C70,38 130,104 210,70 C262,48 296,12 314,50 C330,86 294,112 284,78 C274,44 332,42 384,64 C452,92 522,44 596,62"
FOCUS2 = [
    # 28.12 (לירון: שלא יחזרו תמונות): לכל עמוד תמונה משלו. photo = עמוד תחומי המיקוד, home = עמוד הבית, call = הקול הקורא.
    # 28.12 (לירון): אין יותר תמונות AI כאן. הקול הקורא: call-edu-dafna (קיבוץ דפנה), call-war-dialog (דיאלוג לחיים), שתיהן מהשאלון עם אישור.
    # 28.12: home-war-ai הוחלפה מ"יד על כתף" (לירון: "תמונה מפחידה מאוד") לשדה כלניות, ואז (לירון: "תמונה אמיתית מהמאגר שלנו") לצילום של זק״א מהשאלון: מתנדב עם סוס, תוכנית החוסן, יש אישור פרסום.
    {"id": "edu", "tone": "#AAB19A", "photo": "photos/focus-1.jpg", "pos": "50% 30%",
     "home": "photos/home-edu.jpg", "hpos": "50% 40%", "call": "photos/call-edu-dafna.jpg", "cpos": "50% 50%",
     "he": "מתן הזדמנויות בחינוך לאוכלוסיות מוחלשות", "en": "Educational opportunities for disadvantaged populations",
     "goal": ("השקעה בחינוך ובילדים ובני נוער, כדי לאפשר להם לממש את יכולותיהם ולעצב את עתידם.",
              "Investing in education and in children and young people, so they can fulfil their potential and shape their future.")},
    {"id": "war", "tone": "#C68E74", "photo": "photos/focus-war.jpg", "pos": "38% 50%",   # 28.12 (לירון: "עדיף תמונה אמיתית"): הצילום של שינוע חברתי במקום תמונת ה-AI
     "home": "photos/home-war-zaka.jpg", "hpos": "50% 0%", "call": "photos/call-war-dialog.jpg", "cpos": "50% 50%",
     "he": "סיוע לנפגעי מלחמת חרבות ברזל, בדגש על לוחמים", "en": "Support for those affected by the Swords of Iron war, with an emphasis on combat soldiers",
     "goal": None},
]
CALL_TOPICS = [(f["he"], f["en"]) for f in FOCUS2]
CALL_NEXT = ("במהלך חודש מרץ 2027", "During March 2027")
CALL_TBA = ("יפורסם כאן", "To be published here")


def page_grants_show(name="grants-v3.html"):
    items = "".join(
        '<li class="gp-item fu" style="--tone:%s"><a href="focus-v3.html#%s"><span class="gp-n" aria-hidden="true">0%d</span>%s%s'
        '%s<span class="gp-arrow" aria-hidden="true">%s</span></a></li>'
        % (f["tone"], f["id"], i + 1, T("h3", f["he"], f["en"]), T("p", *f["goal"]) if f["goal"] else "<p></p>",
           ('<span class="gp-ph"><img src="%s" alt="" loading="lazy"></span>' % f["photo"]) if f["photo"] else '<span aria-hidden="true"></span>', ARROW)
        for i, f in enumerate(FOCUS2))
    nums = [("97", "מענקים", "grants"), ("65", "מענקי פעילות", "activity grants"),
            ("32", "מענקי ייעוץ", "consulting grants"), ("15", "מלגות אישיות", "personal scholarships")]
    numbers = "".join('<div class="gp-num"><strong>%s</strong>%s</div>' % (n, T("span", he, en)) for n, he, en in nums)
    return (GRANTS_CSS + """<div id="gp">
<section class="gp-hero" id="top">
  <div class="gp-hero-grid">
    <div>
      """ + T("p", "מענקים", "Grants", "gp-crumb") + """
      """ + T("h1", "מענקים לארגונים", "Grants for organizations") + """
      """ + T("p", GRANTS_HE, GRANTS_EN, "gp-lead") + """
    </div>
    <a class="gp-slip fu" href="call-v3.html">
      """ + T("span", "קול קורא", "Call for proposals", "gp-slip-k") + """
      <span class="gp-slip-t"><i class="gp-pulse" aria-hidden="true"></i>""" + T("span", CALL_CLOSED[0], CALL_CLOSED[1]) + """</span>
      <span class="gp-slip-go">""" + T("span", "לעמוד הקול הקורא", "To the call page") + ARROW + """</span>
    </a>
  </div>
</section>
<section class="gp-areas" id="areas">
  <div class="gp-head fu">""" + T("h2", "שני תחומי מיקוד.", "Two focus areas.")
            + T("p", "הקרן תומכת בארגונים ובעמותות הפועלים בתחומי המיקוד שלה.", "The foundation supports organizations and nonprofits working in its focus areas.") + """</div>
  <ul class="gp-list">""" + items + """</ul>
</section>
<section class="gp-year" id="numbers">
  <div class="gp-year-grid">
    <div class="fu">""" + T("p", "2026", "2026", "gp-year-k") + T("h2", "שנה של מענקים.", "A year of grants.") + """</div>
    <div class="fu"><div class="gp-nums">""" + numbers + """</div>
      <a class="gp-year-go" href="impact-v3.html">""" + T("span", "ההשפעה שלנו", "Our impact") + ARROW + """</a></div>
  </div>
</section>
<section class="gp-end">
  <h2 class="fu">""" + T("span", "מענקים הם רק ", "Grants are only ") + T("span", "ההתחלה.", "the beginning.") + """</h2>
  <div class="gp-end-links fu">
    <a href="way-v3.html">""" + T("span", "דרך הפעולה", "How we work") + ARROW + """</a>
    <a href="call-v3.html">""" + T("span", "קול קורא", "Call for proposals") + ARROW + """</a>
    <a href="#contact"><span data-t="footerContact">יצירת קשר</span>""" + ARROW + """</a>
  </div>
</section>
</div>""", "מענקים", "Grants", "grants-v3.html")


def page_call_show(name="call-v3.html"):
    topics = "".join('<li><a href="focus-v3.html#%s">%s%s</a></li>' % (a[0], T("span", a[1], a[2]), ARROW) for a in AREAS[:3])
    return (GRANTS_CSS + """<div id="gp">
<section class="cp-hero" id="top">
  <p class="gp-crumb"><a href="grants-v3.html" data-he="מענקים" data-en="Grants">מענקים</a></p>
  """ + T("h1", "קול קורא", "Call for proposals") + """
  <p class="cp-status"><i class="gp-pulse" aria-hidden="true"></i>""" + T("span", CALL_CLOSED[0], CALL_CLOSED[1]) + """</p>
</section>
<section class="cp-cards" id="details">
  <article class="cp-card fu" style="--tone:#AAB19A"><div class="cp-card-top">""" + T("h2", "מתי נפתח הקול הקורא הבא", "When the next call opens")
            + '<span class="cp-card-n" aria-hidden="true">01</span></div>' + T("p", CALL_NEXT[0], CALL_NEXT[1], "cp-val") + """</article>
  <article class="cp-card fu" style="--tone:#C68E74"><div class="cp-card-top">""" + T("h2", "מתי אפשר להגיש", "When to submit")
            + '<span class="cp-card-n" aria-hidden="true">02</span></div>' + T("p", CALL_TBA[0], CALL_TBA[1], "cp-val") + """</article>
  <article class="cp-card fu" style="--tone:#E4DFD2"><div class="cp-card-top">""" + T("h2", "באילו נושאים", "Topics")
            + '<span class="cp-card-n" aria-hidden="true">03</span></div><ul class="cp-topics">' + "".join("<li>" + T("span", he, en) + "</li>" for he, en in CALL_TOPICS) + """</ul></article>
</section>
<section class="cp-end">
  """ + T("p", GRANTS_HE, GRANTS_EN, "fu") + """
  <div class="gp-end-links fu">
    <a href="grants-v3.html">""" + T("span", "מענקים לארגונים", "Grants for organizations") + ARROW + """</a>
    <a href="#contact"><span data-t="footerContact">יצירת קשר</span>""" + ARROW + """</a>
  </div>
</section>
</div>""", "קול קורא", "Call for proposals", "grants-v3.html")


PAGES["grants-v3.html"] = page_grants_show
PAGES["call-v3.html"] = page_call_show


# 28.12 (לפי לירון): עמוד תחומי המיקוד בלי סיפורים. רק שלושת התחומים והפירוט עליהם.
# הסיפורים והנתונים של הארגונים נשארים ב-AREAS / FOCUS_MAG ובעמוד "ההשפעה שלנו".
FOCUS_AREAS_CSS = """<style>
#fa{direction:rtl;color:var(--purple);background:var(--ivory)}
body.lang-en #fa{direction:ltr}
#fa h1,#fa h2,#fa p,#fa figure{margin:0}
#fa h1,#fa h2{font-family:var(--serif);letter-spacing:-.035em}
body.lang-en #fa h1,body.lang-en #fa h2,body.lang-en #fa .fa-tab{font-family:'Cormorant Garamond',Georgia,serif;letter-spacing:-.01em}
.fa-mast{background:var(--purple);color:var(--ivory);padding:clamp(44px,5vw,96px) var(--gutter) 0!important;margin:0}
.fa-intro{display:grid;grid-template-columns:1.22fr .78fr;gap:7%;align-items:end;padding-bottom:clamp(30px,3.4vw,60px)}
.fa-kicker{font-family:var(--sans);font-size:15px;font-weight:600;letter-spacing:.05em;margin-bottom:clamp(12px,1.2vw,20px)!important}
.fa-intro h1{font-size:clamp(44px,6.2vw,120px);font-weight:300;line-height:1.1;color:var(--ivory)}
.fa-intro h1 span{display:block}
.fa-intro h1 .fa-em{color:#AAB19A}
.fa-intro>p{font-size:clamp(17px,1.4vw,24px);line-height:1.7;max-width:24em;padding-bottom:8px}
.fa-tabs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.fa-tab{--tt:#AAB19A;border-top:3px solid var(--tt);border-inline-end:1px solid #F3F0E8;color:var(--ivory);text-decoration:none;display:flex;align-items:center;justify-content:space-between;gap:10px;min-width:0;font-family:var(--serif);font-weight:400;font-size:clamp(17px,2vw,36px);line-height:1.25;padding:clamp(16px,1.7vw,30px) clamp(12px,1.6vw,30px);min-height:64px;transition:background .35s ease,color .35s ease}
.fa-tab:nth-child(2){--tt:#C68E74}
.fa-tab:nth-child(3){--tt:#B79B67;border-inline-end:0}
.fa-tab:hover{background:var(--tt);color:var(--purple)}
.fa-tab:focus-visible{outline:2px solid var(--ivory);outline-offset:-5px}
.fa-tab svg{width:clamp(18px,1.6vw,30px);height:auto;flex-shrink:0;fill:none;stroke:currentColor;stroke-width:1.6;transform:rotate(-90deg)}
.fa-area{--tone:#AAB19A;padding:0!important;margin:0;display:grid;grid-template-columns:39fr 61fr;min-height:min(62vh,640px);border-bottom:1px solid var(--tone);scroll-margin-top:70px}
.fa-area:nth-of-type(odd){grid-template-columns:61fr 39fr}
.fa-area:nth-of-type(odd) .fa-photo{order:2}
.fa-photo{position:relative;min-height:300px;overflow:hidden;background:var(--tone)}
.fa-photo img{position:absolute;inset:0;width:100%;height:100%;display:block;object-fit:cover}
.fa-copy{padding:clamp(32px,4.4vw,90px) clamp(22px,5vw,104px);display:flex;flex-direction:column;justify-content:center;gap:clamp(14px,1.6vw,28px);min-width:0}
.fa-no{font-family:'Heebo',sans-serif;font-weight:300;font-size:clamp(40px,4.4vw,84px);line-height:1;letter-spacing:-.05em;color:var(--tone);direction:ltr;text-align:start;font-variant-numeric:lining-nums}
body.lang-en .fa-no{text-align:left}
.fa-copy h2{font-size:clamp(34px,4.4vw,84px);font-weight:400;line-height:1.1}
.fa-goal{font-size:clamp(19px,1.7vw,30px);line-height:1.5;font-weight:400;max-width:26em}
.fa-detail{border-top:1px solid var(--purple);padding-top:clamp(14px,1.4vw,24px);display:grid;gap:8px;max-width:38em}
.fa-detail b{font-size:clamp(14px,1.05vw,18px);font-weight:700;letter-spacing:.04em}
.fa-detail p{font-size:clamp(17px,1.45vw,25px);line-height:1.7}
.fa-foot{padding:clamp(28px,3.2vw,58px) var(--gutter);background:var(--purple);color:var(--ivory);display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap;border-bottom:1px solid #B79B67}
.fa-foot b{font-family:var(--serif);font-weight:300;font-size:clamp(23px,2.6vw,48px);letter-spacing:-.02em}
body.lang-en .fa-foot b{font-family:'Cormorant Garamond',Georgia,serif}
.fa-foot a{display:inline-flex;gap:14px;align-items:center;font-size:clamp(16px,1.25vw,21px);font-weight:600;padding:8px 0;border-bottom:1px solid #AAB19A;color:var(--ivory);text-decoration:none;transition:gap .35s ease}
.fa-foot a:hover{gap:22px}
.fa-foot a svg{width:20px;height:auto;fill:none;stroke:currentColor;stroke-width:1.6}
body.lang-en .fa-foot a svg{transform:scaleX(-1)}
@media(max-width:900px){
.fa-intro{grid-template-columns:1fr;gap:14px}
.fa-tab{font-size:clamp(13px,3.6vw,19px);padding:12px 8px;gap:4px;min-height:58px}
.fa-tab svg{width:14px}
.fa-area,.fa-area:nth-of-type(odd){grid-template-columns:1fr;min-height:0}
.fa-area:nth-of-type(odd) .fa-photo{order:0}
.fa-photo{min-height:240px}
}
@media(prefers-reduced-motion:reduce){#fa *{transition:none!important}}
</style>
"""


def page_focus_areas(name="focus-v3.html"):
    tabs = "".join('<a class="fa-tab" href="#%s">%s%s</a>' % (d["id"], T("span", d["he"]["name"], d["en"]["name"]), ARROW)
                   for d in FOCUS_MAG)
    secs = ""
    for i, d in enumerate(FOCUS_MAG):
        g = HOME_GOALS[i]
        secs += ('<section class="fa-area" id="%s" style="--tone:%s">' % (d["id"], d["tone"])
                 + '<figure class="fa-photo"><img src="%s" alt="" style="object-position:%s"%s></figure>' % (
                     d["photo"], d["pos"], "" if i == 0 else ' loading="lazy"')
                 + '<div class="fa-copy"><span class="fa-no">0%d</span>' % (i + 1)
                 + T("h2", d["he"]["name"], d["en"]["name"])
                 + T("p", g[0], g[1], "fa-goal")
                 + '<div class="fa-detail">' + T("b", "במה אנחנו תומכים", "What we support")
                 + T("p", d["he"]["desc"], d["en"]["desc"]) + "</div></div></section>\n")
    return (FOCUS_AREAS_CSS + """<div id="fa">
<section class="fa-mast" id="top">
  <div class="fa-intro">
    <div>""" + T("p", "תחומי המיקוד", "Focus areas", "fa-kicker") + """
      <h1>""" + T("span", "שינוי שמתחיל", "Change that begins") + T("span", "באנשים.", "with people.", "fa-em") + """</h1></div>
    """ + T("p", "השקעה באנשים ובקהילות.", "Investing in people and communities.") + """
  </div>
  <nav class="fa-tabs" aria-label="תחומי המיקוד">""" + tabs + """</nav>
</section>
""" + secs + """<section class="fa-foot">""" + T("b", "מצמיחים השפעה לדורות.", "Growing impact for generations.")
            + '<a href="impact-v3.html#stories">' + T("span", "לסיפורי העשייה", "Stories of impact") + ARROW + """</a></section>
</div>
""", "תחומי המיקוד", "Focus areas", name)


PAGES["focus-v3.html"] = page_focus_areas
PAGES["focus-preview.html"] = lambda: page_focus_areas("focus-preview.html")


# 28.12 (לפי לירון): פרס ברלוביץ׳ עבר מעמוד "ההשפעה שלנו" לעמוד המענקים (grants-v3.html#prize).
PRIZE_CSS = """<style>
#pz{direction:rtl;color:var(--purple);--line:rgba(53,45,74,.24);--pad:var(--gutter);scroll-margin-top:70px}
body.lang-en #pz{direction:ltr}
#pz h2,#pz h3,#pz p,#pz ul{margin:0}
#pz h2,#pz h3{font-family:var(--serif);font-weight:300;line-height:1.12;letter-spacing:-.04em}
body.lang-en #pz h2,body.lang-en #pz h3{font-family:'Cormorant Garamond',serif;font-weight:500;letter-spacing:-.015em}
.im-commend summary::-webkit-details-marker{display:none}
#pz .im-prize{scroll-margin-top:76px}
.im-prize{display:grid;grid-template-columns:1fr 1.1fr;min-height:450px;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:0!important;background:var(--ivory)}
.im-pintro{background:var(--purple);color:var(--ivory);padding:clamp(45px,7vw,100px) var(--pad) clamp(40px,6vw,90px);position:relative;overflow:hidden}
#pz .im-pintro h2{font-size:clamp(42px,5.8vw,89px);line-height:1.18;position:relative;z-index:1;color:var(--ivory)}
.im-pintro h2 span{display:block}
.im-pintro h2 span:first-child{color:#B79B67}
.im-pintro p{font-family:var(--sans);font-size:clamp(19px,1.9vw,28px);line-height:1.5;margin-top:22px!important;max-width:15em;position:relative;z-index:1;color:var(--ivory)}
.im-ring{position:absolute;width:400px;aspect-ratio:1;border:1px solid rgba(183,155,103,.33);border-radius:50%;inset-inline-end:-180px;bottom:-170px}
.im-ring::after{content:"";position:absolute;border:1px solid rgba(183,155,103,.33);border-radius:50%;inset:18px}
.im-hon{padding:clamp(40px,6.5vw,88px) var(--pad) clamp(40px,6vw,80px) }
#pz .im-hon h3{font-size:clamp(29px,3vw,44px);margin-bottom:24px;color:var(--purple)}
.im-group{border-top:1px solid var(--line);padding:15px 0 18px}
.im-group p{font-family:var(--sans);font-size:15px;font-weight:700;margin-bottom:12px!important}
#pz .im-group ul{padding:0;list-style:none;display:flex;flex-wrap:wrap;font-family:var(--sans);font-size:clamp(22px,2vw,30px);line-height:1.44;font-weight:500;gap:4px 20px}
.im-group li+li::before{content:"";display:inline-block;width:5px;height:5px;border-radius:50%;background:#B79B67;vertical-align:middle;margin-inline-end:18px}
.im-commend{border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin-top:7px}
.im-commend summary{display:flex;justify-content:space-between;align-items:center;gap:15px;list-style:none;font-family:var(--sans);font-size:18px;font-weight:700;min-height:55px;cursor:pointer}
.im-commend summary::after{content:"+";font-size:26px;font-weight:400}
.im-commend[open] summary::after{content:"−"}
#pz .im-commend ul{margin:0 0 18px;padding:0;list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:7px 20px;font-family:var(--sans);font-size:16.5px}
.im-commend li{overflow-wrap:anywhere}
@media(max-width:900px){
.im-prize{grid-template-columns:1fr}
.im-pintro,.im-hon{padding:40px var(--pad)}
#pz .im-pintro h2{font-size:clamp(46px,10vw,65px)}
#pz .im-group ul{font-size:22px}
}
@media(max-width:380px){#pz .im-commend ul{grid-template-columns:1fr}}
</style>
"""


def prize_block():
    lst = lambda items: "".join(T("li", he, en) for he, en in items)
    return (PRIZE_CSS + """<div id="pz"><section class="im-prize" id="prize">
  <div class="im-pintro"><h2>""" + T("span", "פרס", "Prize") + T("span", "ברי ברלוביץ׳ ז״ל", "in memory of Barry Berelowitz") + "</h2>"
            + T("p", "לחיזוק אימפקט בעולם החברתי. הפרס מוענק לעמותות וליזמים חברתיים.",
                "For strengthening impact in the social sector. The prize is awarded to nonprofits and social entrepreneurs.") + """<div class="im-ring" aria-hidden="true"></div></div>
  <div class="im-hon">""" + T("h3", "בין הזוכים", "Among the winners") + """
    <div class="im-group">""" + T("p", "מסלול העמותות", "Nonprofit track") + "<ul>" + lst(PRIZE_WINNERS[:3]) + """</ul></div>
    <div class="im-group">""" + T("p", "מסלול המיזמים", "Initiatives track") + "<ul>" + lst(PRIZE_WINNERS[3:]) + """</ul></div>
    <details class="im-commend"><summary>""" + T("span", "בין מקבלי ציון לשבח", "Among those commended") + "</summary><ul>" + lst(PRIZE_COMMEND) + """</ul></details>
  </div>
</section></div>
""")


_grants_no_prize = page_grants_show
def page_grants_prize(name="grants-v3.html"):
    html, he, en, cur = _grants_no_prize(name)
    mark = '<section class="gp-year" id="numbers">'
    assert mark in html
    return html.replace(mark, "</div>" + prize_block() + '<div id="gp">' + mark, 1), he, en, cur
PAGES["grants-v3.html"] = page_grants_prize


# 28.12 (לפי לירון): עמוד "ההשפעה שלנו" נפתח בפתיחה כללית, בלי מספרי המענקים של 2026.
_impact_with_numbers = page_impact_show
def page_impact_general(name="impact-v3.html"):
    html, he, en, cur = _impact_with_numbers(name)
    a = html.index('<div class="im-art">'); b = html.index('  </div>\n  <nav class="im-links">', a)
    html = html[:a].rstrip() + "\n" + html[b:]
    for old, new in [
        ('<div class="im-year">2026</div>', ""),
        ('<section class="im-hero" id="numbers">', '<section class="im-hero im-general" id="top">'),
        (T("p", "מבט על היקף התמיכה של הקרן ועל השינוי שמתרחש בשטח.", "A look at the scope of the foundation's support and at the change happening on the ground."),
         T("p", "מבט על השינוי שמתרחש בשטח, בחיי אנשים ובקהילות.", "A look at the change happening on the ground, in people's lives and in communities.")),
        ('<nav class="im-links">', '<nav class="im-links"><a href="#measure">' + K("span", "successTitle", "כך אנחנו מודדים הצלחה") + '<i aria-hidden="true">↓</i></a>'),
        ("if('IntersectionObserver' in window){var io", "if(!dots){}else if('IntersectionObserver' in window){var io"),
    ]:
        assert old in html, old[:60]
        html = html.replace(old, new, 1)
    css = """<style>
.im-general .im-top{grid-template-columns:1fr;padding-bottom:clamp(44px,6vw,100px)}
#im .im-general .im-title h1{max-width:none;font-size:clamp(64px,9.5vw,170px)}
.im-general .im-title p{max-width:26em;font-size:clamp(20px,2vw,32px)}
</style>
"""
    # 28.12 (לפי לירון): "כך אנחנו מודדים הצלחה" כמסלול מתקדם עם ארבע תחנות
    a = html.rindex("<section", 0, html.index('id="measure"')); b = html.index("</section>", a) + len("</section>")
    stops = "".join('<li style="--i:%d"><span class="mp-pin" aria-hidden="true">0%d</span>%s%s</li>'
                    % (i, i, K("h3", "success%dTitle" % i, t), K("p", "success%dText" % i, x)) for i, (t, x) in enumerate([
        ("שינוי בחיי אנשים וקהילות", "אנחנו בוחנים את השינוי בחייהם של אנשים ובחוסן של קהילות לאורך זמן."),
        ("חיזוק ארגונים ותשתיות", "אנחנו מחזקים ארגונים ותשתיות כדי שיוכלו להתרחב, להתמקצע ולהשפיע יותר."),
        ("השפעה מערכתית", "אנחנו פועלים לשינוי מדיניות, תוכניות ומערכות כדי לפתור את שורשי האתגרים החברתיים."),
        ("למידה מתמדת ושינוי", "אנחנו לומדים, מתאימים ובונים ידע כדי להגדיל את ההשפעה שלנו ושל שותפינו.")], 1))
    html = html[:a] + MEASURE_MAP_CSS + """<section class="mp" id="measure">
  <div class="mp-head">""" + T("p", "תפיסת המדידה של הקרן", "How the foundation measures", "mp-eyebrow") + K("h2", "successTitle", "כך אנחנו מודדים הצלחה") + """</div>
  <div class="mp-map">
    <svg class="mp-road" viewBox="0 0 1200 220" preserveAspectRatio="none" aria-hidden="true"><path d="M0,110 C50,140 100,140 150,140 C250,140 350,80 450,80 C550,80 650,140 750,140 C850,140 950,80 1050,80 C1100,80 1150,95 1200,110"/><path class="mp-prog" d="M0,110 C50,140 100,140 150,140 C250,140 350,80 450,80 C550,80 650,140 750,140 C850,140 950,80 1050,80 C1100,80 1150,95 1200,110"/></svg>
    <ol class="mp-stops">""" + stops + """</ol>
  </div>
  <script>(function(){var m=document.currentScript.parentNode;if(!('IntersectionObserver' in window)){m.classList.add('go');return}
  var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){m.classList.add('go');io.disconnect()}},{threshold:.5});io.observe(m.querySelector('.mp-map'))})();</script>
</section>""" + html[b:]
    return css + html, he, en, cur


MEASURE_MAP_CSS = """<style>
.mp{direction:rtl;background:var(--ivory);color:var(--purple);padding:clamp(54px,6vw,116px) var(--gutter) clamp(60px,6.6vw,128px)!important;scroll-margin-top:70px;overflow:hidden}
body.lang-en .mp{direction:ltr}
.mp h2,.mp h3,.mp p,.mp ol{margin:0;padding:0}
.mp-eyebrow{font-family:var(--sans);font-size:15px;font-weight:600;letter-spacing:.05em;margin-bottom:12px!important}
.mp-head h2{font-family:var(--serif);font-weight:300;font-size:clamp(36px,4.8vw,92px);line-height:1.1;letter-spacing:-.035em}
body.lang-en .mp-head h2,body.lang-en .mp-stops h3{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
.mp-map{position:relative;margin-top:clamp(30px,3.6vw,64px);--road:clamp(120px,12vw,190px)}
.mp-road{position:absolute;top:0;inset-inline:0;width:100%;height:var(--road);overflow:visible;clip-path:inset(-30% 0 -30% 100%);transition:clip-path 2.4s cubic-bezier(.45,0,.2,1)}
body.lang-en .mp-road{clip-path:inset(-30% 100% -30% 0)}
.mp.go .mp-road{clip-path:inset(-30% 0 -30% 0)}
.mp-road path{fill:none;stroke:#352D4A;stroke-width:1.6;stroke-linecap:round;stroke-dasharray:2 9;vector-effect:non-scaling-stroke}
.mp-stops{list-style:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));position:relative}
.mp-stops li{--tone:#AAB19A;--y:.3636;padding:calc(var(--road) + clamp(16px,1.8vw,30px)) clamp(10px,1.4vw,26px) 0;text-align:center;position:relative;opacity:0;transform:translateY(14px);transition:opacity .7s ease,transform .7s ease;transition-delay:calc(var(--i) * .5s - .2s)}
.mp.go .mp-stops li{opacity:1;transform:none}
.mp-stops li:nth-child(2){--tone:#C68E74}.mp-stops li:nth-child(3){--tone:#B79B67}.mp-stops li:nth-child(4){--tone:#352D4A}
.mp-stops li:nth-child(even){--y:.6364}
body.lang-en .mp-stops li:nth-child(odd){--y:.6364}
body.lang-en .mp-stops li:nth-child(even){--y:.3636}
.mp-pin{position:absolute;top:calc(var(--road) * var(--y));left:50%;transform:translate(-50%,-50%);width:clamp(52px,4.6vw,78px);aspect-ratio:1;border-radius:50%;background:var(--tone);color:#352D4A;display:grid;place-items:center;font-family:'Heebo',sans-serif;font-weight:400;font-size:clamp(18px,1.6vw,27px);box-shadow:0 0 0 8px var(--ivory)}
.mp-stops li:nth-child(4) .mp-pin{color:var(--ivory)}
.mp-stops h3{font-family:var(--serif);font-weight:400;font-size:clamp(22px,2.1vw,40px);line-height:1.2;letter-spacing:-.03em;margin-bottom:10px!important}
.mp-stops p{font-size:clamp(15px,1.15vw,20px);line-height:1.6;max-width:17em;margin-inline:auto!important}
@media(max-width:900px){
.mp-road{display:none}
.mp-stops{grid-template-columns:1fr;gap:0}
.mp-stops li{padding:0 0 30px;padding-inline-start:74px;text-align:start;min-height:84px}
.mp-stops li::before{content:"";position:absolute;inset-inline-start:26px;top:0;bottom:0;border-inline-start:2px dashed rgba(53,45,74,.45)}
.mp-stops li:last-child::before{display:none}
.mp-pin{top:0;left:auto;inset-inline-start:0;transform:none;width:54px;font-size:18px;box-shadow:0 0 0 6px var(--ivory)}
.mp-stops p{margin-inline:0!important;max-width:none}
}
@media(prefers-reduced-motion:reduce){.mp-road,.mp-stops li{transition:none!important}}
</style>
"""
PAGES["impact-v3.html"] = page_impact_general


# ───────── 28.12: שני תחומי מיקוד (הנוסח של לירון) ─────────
FOCUS2_CSS = """<style>
.f4-grid{display:grid;grid-template-columns:1fr 1fr;gap:clamp(14px,1.6vw,28px);margin-top:clamp(26px,3vw,50px)}
.f4-tile{--tone:#AAB19A;position:relative;display:flex;flex-direction:column;justify-content:flex-end;min-height:clamp(340px,34vw,560px);padding:clamp(22px,2.6vw,46px);overflow:hidden;background:var(--purple);color:var(--ivory);text-decoration:none;isolation:isolate}
.f4-tile img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2;transition:transform .9s cubic-bezier(.2,.7,.2,1)}
.f4-tile:hover img{transform:scale(1.04)}
.f4-tile.has-ph::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(to bottom,rgba(53,45,74,.95) 0%,rgba(53,45,74,.72) 30%,rgba(53,45,74,0) 58%,rgba(53,45,74,0) 78%,rgba(53,45,74,.7) 100%)}
.f4-tile{justify-content:flex-start}
.f4-tile .f4-go{margin-top:auto}
.f4-pen{position:absolute;inset-inline:8%;top:16%;width:84%;height:38%;z-index:-1;overflow:visible;transform:scaleX(-1)}
body.lang-en .f4-pen{transform:none}
.f4-pen path{fill:none;stroke:var(--tone);stroke-width:1.6;stroke-linecap:round;vector-effect:non-scaling-stroke}
.f4-n{font-family:'Heebo',sans-serif;font-weight:300;font-size:clamp(30px,2.8vw,52px);line-height:1;color:var(--tone);direction:ltr;text-align:start;margin-bottom:10px}
body.lang-en .f4-n{text-align:left}
.f4-t{font-family:var(--serif);font-weight:300;font-size:clamp(27px,3vw,54px);line-height:1.14;letter-spacing:-.035em;margin:0;color:var(--ivory);max-width:13em}
body.lang-en .f4-t{font-family:'Cormorant Garamond',serif;font-weight:500;letter-spacing:-.01em}
.f4-go{display:inline-flex;align-items:center;gap:12px;margin-top:clamp(14px,1.6vw,26px);font-family:var(--sans);font-size:clamp(15px,1.1vw,18px);font-weight:600;padding-bottom:6px;border-bottom:1px solid var(--tone);align-self:flex-start;transition:gap .35s ease}
.f4-tile:hover .f4-go{gap:20px}
.f4-go svg{width:18px;height:auto;fill:none;stroke:currentColor;stroke-width:1.6}
body.lang-en .f4-go svg{transform:scaleX(-1)}
.f4-tile:focus-visible{outline:3px solid #C68E74;outline-offset:4px}
@media(max-width:760px){.f4-grid{grid-template-columns:1fr}.f4-tile{min-height:320px}.f4-pen{top:7%;height:24%}}
.fa-photo.fa-nophoto{background:var(--purple);display:grid;place-items:center}
.fa-photo.fa-nophoto svg{width:76%;height:34%;overflow:visible;transform:scaleX(-1)}
body.lang-en .fa-photo.fa-nophoto svg{transform:none}
.fa-photo.fa-nophoto path{fill:none;stroke:var(--tone);stroke-width:1.8;stroke-linecap:round;vector-effect:non-scaling-stroke}
#fa .fa-tabs{grid-template-columns:repeat(2,minmax(0,1fr))}
#fa .fa-tab:nth-child(2){border-inline-end:0}
#fa .fa-tab{font-size:clamp(16px,1.7vw,30px)}
</style>
"""
_PEN_SVG = '<svg class="%s" viewBox="0 0 600 120" preserveAspectRatio="none" aria-hidden="true"><path d="' + PEN_LINE + '"/></svg>'


def home_focus():
    """תחומי המיקוד בעמוד הבית: שני אריחים גדולים זה לצד זה."""
    tiles = ""
    for i, f in enumerate(FOCUS2):
        tiles += ('<a class="f4-tile%s" href="focus-v3.html#%s" style="--tone:%s">' % (" has-ph" if f["photo"] else "", f["id"], f["tone"])
                  + ('<img src="%s" alt="" loading="lazy" decoding="async" style="object-position:%s">' % (f["home"], f["hpos"]) if f["photo"] else _PEN_SVG % "f4-pen")
                  + '<span class="f4-n" aria-hidden="true">0%d</span>' % (i + 1) + T("h3", f["he"], f["en"], "f4-t")
                  + '<span class="f4-go">' + T("span", "לעמוד התחום", "Go to this area") + ARROW + "</span></a>")
    return """
<!-- ===================== 2 · FOCUS AREAS ===================== -->
""" + FOCUS2_CSS + """<section class="x-sec x-focus4" id="focus">
  <div class="wrap">
    <div class="fe-head fu">""" + T("p", "תחומי המיקוד", "Focus areas", "x-eyebrow") + T("h2", "השקעה באנשים ובקהילות.", "Investment in people and communities.", "x-h2") + """</div>
    <div class="f4-grid fu">""" + tiles + """</div>
  </div>
</section>

"""


def page_focus_two(name="focus-v3.html"):
    tabs = "".join('<a class="fa-tab" href="#%s">%s%s</a>' % (f["id"], T("span", f["he"], f["en"]), ARROW) for f in FOCUS2)
    secs = ""
    for i, f in enumerate(FOCUS2):
        ph = ('<figure class="fa-photo"><img src="%s" alt="" style="object-position:%s"></figure>' % (f["photo"], f["pos"])) if f["photo"] \
            else '<figure class="fa-photo fa-nophoto">' + _PEN_SVG % "fa-penline" + "</figure>"
        secs += ('<section class="fa-area" id="%s" style="--tone:%s">' % (f["id"], f["tone"]) + ph
                 + '<div class="fa-copy"><span class="fa-no">0%d</span>' % (i + 1) + T("h2", f["he"], f["en"])
                 + (T("p", f["goal"][0], f["goal"][1], "fa-goal") if f["goal"] else "") + "</div></section>\n")
    return (FOCUS_AREAS_CSS + FOCUS2_CSS + """<style>#fa .fa-copy h2{font-size:clamp(30px,3.6vw,68px);max-width:12em}</style>
<div id="fa">
<section class="fa-mast" id="top">
  <div class="fa-intro">
    <div><h1>""" + T("span", "תחומי המיקוד", "Focus areas") + """</h1>
    """ + T("p", "השקעה באנשים ובקהילות.", "Investment in people and communities.", "fa-sub") + """</div>
  </div>
  <nav class="fa-tabs" aria-label="תחומי המיקוד">""" + tabs + """</nav>
</section>
""" + secs + """</div>
<style>#fa .fa-intro{display:block}#fa .fa-sub{margin-top:clamp(14px,1.6vw,28px)!important;max-width:none;font-size:clamp(18px,1.7vw,30px);line-height:1.5;padding:0}</style>
""", "תחומי המיקוד", "Focus areas", name)


PAGES["focus-v3.html"] = page_focus_two
PAGES["focus-preview.html"] = lambda: page_focus_two("focus-preview.html")


# 28.12 (לפי לירון): עמוד "דרך הפעולה" קצר. פתיחה ושלוש הדרכים בלבד, בלי כלי התמיכה ובלי דוגמאות.
WAY_SIMPLE = [
    ("טיפוח יוזמות חדשות, רעיונות ואנשים בתחילת דרכם, והנחת תשתית לצמיחתם.",
     "Nurturing new initiatives, ideas and people at the start of their journey, and laying the groundwork for their growth."),
    ("תמיכה בעמותות בעלות פוטנציאל לצמיחה.", "Support for nonprofits with potential for growth."),
    ("חתירה לקידום מהלכים אסטרטגיים לשינוי מערכתי.", "Working to advance strategic initiatives for systemic change."),
]
WAY_SIMPLE_CSS = """<style>
#wy{direction:rtl;color:var(--purple)}
body.lang-en #wy{direction:ltr}
#wy h1,#wy h2,#wy p{margin:0}
#wy h1,#wy h2{font-family:var(--serif);font-weight:300;letter-spacing:-.035em}
body.lang-en #wy h1,body.lang-en #wy h2{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
.wy-hero{background:var(--purple);color:var(--ivory);padding:clamp(48px,5.6vw,104px) var(--gutter) clamp(40px,4.6vw,84px)!important;margin:0;display:grid;grid-template-columns:1.1fr .9fr;gap:7%;align-items:end}
.wy-crumb{font-family:var(--sans);font-size:15px;font-weight:600;letter-spacing:.05em;margin-bottom:clamp(12px,1.2vw,20px)!important}
.wy-hero h1{font-size:clamp(44px,6.2vw,120px);line-height:1.1;color:var(--ivory)}
.wy-hero h1 span{display:block}
.wy-hero h1 .wy-em{color:#C68E74}
.wy-lead{font-size:clamp(17px,1.45vw,25px);line-height:1.7;max-width:26em;padding-bottom:8px}
.wy-three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));padding:0!important;margin:0;scroll-margin-top:70px}
.wy-way{--tone:#C68E74;background:var(--tone);min-height:clamp(380px,58vh,640px);padding:clamp(26px,3vw,56px) clamp(22px,2.6vw,48px) clamp(30px,3.4vw,60px);display:flex;flex-direction:column;position:relative;overflow:hidden;min-width:0}
.wy-way:nth-child(2){--tone:#AAB19A}
.wy-way:nth-child(3){--tone:#B79B67}
.wy-n{font-family:'Heebo',sans-serif;font-weight:300;font-size:clamp(56px,7vw,132px);line-height:.95;letter-spacing:-.06em;color:var(--purple);direction:ltr;text-align:start}
body.lang-en .wy-n{text-align:left}
.wy-pen{position:absolute;inset-inline:-6%;top:34%;width:112%;height:clamp(60px,7vw,120px);overflow:visible;transform:scaleX(-1);opacity:.55}
body.lang-en .wy-pen{transform:none}
.wy-pen path{fill:none;stroke:#F3F0E8;stroke-width:1.5;stroke-linecap:round;vector-effect:non-scaling-stroke}
.wy-way h2{font-size:clamp(30px,3.3vw,62px);line-height:1.12;font-weight:400;margin-top:auto!important;max-width:7.5em;position:relative}
.wy-way p{font-size:clamp(16px,1.3vw,22px);line-height:1.6;margin-top:clamp(12px,1.2vw,20px)!important;max-width:22em;position:relative;padding-top:clamp(12px,1.2vw,20px);border-top:1px solid var(--purple)}
.wy-foot{padding:clamp(28px,3.2vw,58px) var(--gutter);background:var(--purple);color:var(--ivory);display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap;border-bottom:1px solid #B79B67}
.wy-foot b{font-family:var(--serif);font-weight:300;font-size:clamp(23px,2.6vw,48px);letter-spacing:-.02em}
body.lang-en .wy-foot b{font-family:'Cormorant Garamond',Georgia,serif}
.wy-foot a{display:inline-flex;gap:14px;align-items:center;font-size:clamp(16px,1.25vw,21px);font-weight:600;padding:8px 0;border-bottom:1px solid #B79B67;color:var(--ivory);text-decoration:none;transition:gap .35s ease}
.wy-foot a:hover{gap:22px}
.wy-foot a svg{width:20px;height:auto;fill:none;stroke:currentColor;stroke-width:1.6}
body.lang-en .wy-foot a svg{transform:scaleX(-1)}
@media(max-width:900px){.wy-hero{grid-template-columns:1fr;gap:14px}.wy-three{grid-template-columns:1fr}.wy-way{min-height:0;gap:10px}.wy-way h2{margin-top:clamp(40px,12vw,70px)!important;max-width:none}.wy-pen{top:18%}}
</style>
"""


def page_way_simple(name="way-v3.html"):
    ways = "".join(
        '<article class="wy-way fu" id="wy-%d"><img class="wy-bg" src="photos/way-bg-%d.jpg" alt="" loading="lazy"><span class="wy-n" aria-hidden="true">0%d</span>%s%s%s</article>'
        % (i + 1, i + 1, i + 1, _PEN_SVG % "wy-pen", T("h2", c[0], c[1]), T("p", w[0], w[1]))
        for i, (c, w) in enumerate(zip(CHANNELS, WAY_SIMPLE)))
    return (WAY_SIMPLE_CSS + """<div id="wy">
<section class="wy-hero" id="top">
  <div><h1>""" + T("span", "דרכי הפעולה", "How we work") + """</h1></div>
  """ + T("p", "אנחנו מחזקים אנשים וארגונים כדי ליצור שינוי חברתי שנשאר לאורך זמן.",
          "We strengthen people and organizations to create social change that lasts.", "wy-lead") + """
</section>
<section class="wy-three" id="channels">""" + ways + """</section>
</div>
""", "דרך הפעולה", "How we work", name)


PAGES["way-v3.html"] = page_way_simple


# 28.12 (לפי לירון): עמוד הקול הקורא בעיצוב חדש, בלי לחזור פעמיים על "קול קורא" ועל המועד.
CALL2_CSS = """<style>
#cl{direction:rtl;color:var(--purple)}
body.lang-en #cl{direction:ltr}
#cl h1,#cl h2,#cl h3,#cl p{margin:0}
#cl h1,#cl h2,#cl h3{font-family:var(--serif);font-weight:300;letter-spacing:-.035em}
body.lang-en #cl h1,body.lang-en #cl h2,body.lang-en #cl h3{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
.cl-hero{background:var(--purple);color:var(--ivory);padding:clamp(44px,5vw,92px) var(--gutter) clamp(40px,4.6vw,84px)!important;margin:0;position:relative;overflow:hidden}
.cl-kicker{display:flex;align-items:center;gap:14px;font-family:var(--sans);font-size:clamp(15px,1.15vw,19px);font-weight:600;letter-spacing:.05em;color:#B79B67;margin-bottom:clamp(16px,1.8vw,30px)!important}
.cl-kicker::before{content:"";width:44px;height:1px;background:#B79B67}
.cl-kicker a{color:inherit;text-decoration:none}
.cl-hero h1{font-size:clamp(46px,8.2vw,160px);line-height:1.04;color:var(--ivory)}
.cl-hero h1 span{display:block}
.cl-hero h1 .cl-em{color:#C68E74}
.cl-row{display:flex;align-items:center;gap:clamp(16px,2.4vw,44px);margin-top:clamp(18px,2vw,34px)}
.cl-note{display:flex;align-items:center;gap:12px;font-family:var(--sans);font-size:clamp(16px,1.3vw,22px);line-height:1.5;white-space:nowrap}
.cl-note i{width:10px;height:10px;border-radius:50%;background:#C68E74;flex-shrink:0;animation:clPulse 2.4s ease-in-out infinite}
@keyframes clPulse{0%,100%{box-shadow:0 0 0 0 rgba(198,142,116,.6)}50%{box-shadow:0 0 0 10px rgba(198,142,116,0)}}
.cl-pen{flex:1;min-width:0;height:clamp(40px,4.4vw,80px);overflow:visible;transform:scaleX(-1)}
body.lang-en .cl-pen{transform:none}
.cl-pen path{fill:none;stroke:#B79B67;stroke-width:1.6;stroke-linecap:round;vector-effect:non-scaling-stroke}
.cl-topics{padding:clamp(40px,4.6vw,88px) var(--gutter) clamp(44px,5vw,96px)!important;background:var(--ivory)}
.cl-topics>h2{font-size:clamp(30px,3.6vw,68px);line-height:1.15;margin-bottom:clamp(20px,2.4vw,42px)!important}
.cl-grid{display:grid;grid-template-columns:1fr 1fr;gap:clamp(14px,1.6vw,28px)}
.cl-topic{--tone:#AAB19A;background:var(--tone);color:var(--purple);text-decoration:none;display:flex;flex-direction:column;min-height:clamp(220px,20vw,340px);padding:clamp(22px,2.4vw,44px);transition:transform .45s cubic-bezier(.2,.7,.2,1)}
.cl-topic:hover{transform:translateY(-6px)}
.cl-topic:focus-visible{outline:3px solid var(--purple);outline-offset:4px}
.cl-n{font-family:'Heebo',sans-serif;font-weight:300;font-size:clamp(40px,4.4vw,84px);line-height:1;letter-spacing:-.05em;direction:ltr;text-align:start}
body.lang-en .cl-n{text-align:left}
.cl-topic h3{font-size:clamp(26px,2.9vw,54px);line-height:1.14;font-weight:400;margin-top:auto!important;max-width:13em}
.cl-go{display:inline-flex;align-items:center;gap:12px;margin-top:clamp(12px,1.4vw,22px);font-family:var(--sans);font-size:clamp(15px,1.1vw,18px);font-weight:600;padding-bottom:6px;border-bottom:1px solid var(--purple);align-self:flex-start;transition:gap .35s ease}
.cl-topic:hover .cl-go{gap:20px}
.cl-go svg,.cl-foot a svg{width:18px;height:auto;fill:none;stroke:currentColor;stroke-width:1.6}
body.lang-en .cl-go svg,body.lang-en .cl-foot a svg{transform:scaleX(-1)}
.cl-foot{padding:clamp(26px,3vw,54px) var(--gutter);background:var(--purple);color:var(--ivory);display:flex;align-items:center;justify-content:flex-end;gap:clamp(20px,3vw,54px);flex-wrap:wrap;border-bottom:1px solid #B79B67}
.cl-foot a{display:inline-flex;gap:14px;align-items:center;font-size:clamp(16px,1.25vw,21px);font-weight:600;padding:8px 0;border-bottom:1px solid #B79B67;color:var(--ivory);text-decoration:none;transition:gap .35s ease}
.cl-foot a:hover{gap:22px}
@media(max-width:760px){.cl-grid{grid-template-columns:1fr}.cl-topic{min-height:190px}.cl-row{flex-direction:column;align-items:flex-start}.cl-pen{width:100%;flex:none;height:44px}.cl-note{white-space:normal}.cl-foot{justify-content:flex-start}}
@media(prefers-reduced-motion:reduce){#cl *{animation:none!important;transition:none!important}}
</style>
"""


def page_call_two(name="call-v3.html"):
    topics = "".join(
        '<a class="cl-topic fu" href="focus-v3.html#%s" style="--tone:%s"><img class="cl-bg" src="%s" alt="" loading="lazy" style="object-position:%s"><span class="cl-n" aria-hidden="true">0%d</span>%s<span class="cl-go">%s%s</span></a>'
        % (f["id"], f["tone"], f["call"], f["cpos"], i + 1, T("h3", f["he"], f["en"]), T("span", "לעמוד התחום", "Go to this area"), ARROW)
        for i, f in enumerate(FOCUS2))
    return (CALL2_CSS + """<div id="cl">
<section class="cl-hero" id="top">
  <p class="cl-kicker"><span data-he="מענקים" data-en="Grants">מענקים</span></p>
  <h1>""" + T("span", "קול קורא ייפתח", "A call for proposals opens") + T("span", "במהלך חודש מרץ 2027.", "during March 2027.", "cl-em") + """</h1>
  <div class="cl-row"><p class="cl-note"><i aria-hidden="true"></i>""" + T("span", "מועד ההגשה יפורסם כאן.", "The submission date will be published here.") + "</p>" + _PEN_SVG % "cl-pen" + """</div>
</section>
<section class="cl-topics" id="details">
  """ + T("h2", "באילו נושאים", "Topics", "fu") + """
  <div class="cl-grid">""" + topics + """</div>
</section>
</div>""", "קול קורא", "Call for proposals", "call-v3.html")


PAGES["call-v3.html"] = page_call_two


# 28.12 (לפי לירון): פלח "מצמיחים השפעה לדורות" יורד מעמוד הבית (נשאר בעמוד ההשפעה שלנו).
def home_top():
    return "\n" + home_way() + "\n" + home_focus() + "\n"


# 28.12 (לפי לירון): פלח הקול הקורא בעמוד הבית בעיצוב מעניין יותר: סגול, קו העט, והמועד מודגש.
def home_grants():
    return """
<!-- ===================== 7 · GRANTS ===================== -->
<style>
.x-callbar{background:var(--purple);color:var(--ivory);padding:clamp(30px,3.4vw,60px) 0!important;position:relative;overflow:hidden}
.x-callbar-pen{position:absolute;inset-inline:0;top:50%;width:100%;height:clamp(90px,11vw,190px);transform:translateY(-50%) scaleX(-1);overflow:visible;pointer-events:none;opacity:.5}
body.lang-en .x-callbar-pen{transform:translateY(-50%)}
.x-callbar-pen path{fill:none;stroke:#B79B67;stroke-width:1.4;stroke-linecap:round;vector-effect:non-scaling-stroke}
.x-callbar .wrap{position:relative;display:flex;align-items:flex-end;justify-content:space-between;gap:clamp(18px,3vw,56px)}
@media(max-width:760px){.x-callbar .wrap{flex-direction:column;align-items:flex-start}}
.x-callbar-k{display:flex;align-items:center;gap:12px;font-family:var(--sans);font-size:clamp(14px,1.05vw,18px);font-weight:600;letter-spacing:.05em;color:#B79B67;margin:0 0 clamp(8px,.9vw,14px)!important}
.x-callbar-k i{width:9px;height:9px;border-radius:50%;background:#C68E74;animation:xcbPulse 2.4s ease-in-out infinite}
@keyframes xcbPulse{0%,100%{box-shadow:0 0 0 0 rgba(198,142,116,.6)}50%{box-shadow:0 0 0 10px rgba(198,142,116,0)}}
.x-callbar-t{font-family:var(--serif);font-weight:300;font-size:clamp(28px,3.5vw,62px);line-height:1.1;letter-spacing:-.035em;color:var(--ivory);margin:0}
.x-callbar-t em{font-style:normal;color:#C68E74;white-space:nowrap}
body.lang-en .x-callbar-t{font-family:'Cormorant Garamond',serif;font-weight:500;letter-spacing:-.01em}
.x-callbar .x-end{margin:0}
@media(prefers-reduced-motion:reduce){.x-callbar-k i{animation:none}}
</style>
<section class="x-callbar" id="grants">
  <div class="wrap fu">
    <div>
      <p class="x-callbar-k"><i aria-hidden="true"></i>""" + T("span", "מענקים", "Grants") + """</p>
      <p class="x-callbar-t">""" + T("span", "קול קורא יעלה במהלך חודש", "A call for proposals will open during") + " " + T("em", "מרץ 2027", "March 2027") + """</p>
    </div>
    <div class="x-end">""" + link("call-v3.html", "לקול הקורא", "To the call", "x-link x-light") + """</div>
  </div>
</section>

"""


# 28.12 (לפי לירון): סדר בעמודי המענקים. כל עמוד מדבר על דבר אחד:
# grants-v3.html = פרס ברלוביץ׳ בלבד · call-v3.html = הקול הקורא ונושאיו. (העמוד הישן "מענקים לארגונים" נשאר בקוד כגיבוי.)
def page_prize_only(name="grants-v3.html"):
    css = """<style>
#pz .im-prize{min-height:min(74vh,720px);border-top:0}
#pz .im-pintro{display:flex;flex-direction:column;justify-content:center}
#pz .im-hon{display:flex;flex-direction:column;justify-content:center}
</style>
"""
    foot = ""  # 28.12 (לפי לירון): בלי כפתורים בתחתית
    return CALL2_CSS + prize_block() + css + foot, "פרס ברלוביץ׳", "The Berelowitz Prize", "call-v3.html"


PAGES["grants-v3.html"] = page_prize_only


# 28.12 (לפי לירון): בעמוד הקול הקורא, תמונות התחומים בשחור לבן ברקע של שני הנושאים.
CALL2_CSS = CALL2_CSS.replace("</style>", """.cl-topic{position:relative;overflow:hidden;isolation:isolate;background:#352D4A;color:var(--ivory);min-height:clamp(280px,26vw,440px);border-top:5px solid var(--tone)}
.cl-bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2;filter:grayscale(1) contrast(1.05);opacity:.68;transition:transform 1.4s cubic-bezier(.2,.7,.2,1),opacity .5s ease}
.cl-topic::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(53,45,74,.86) 0%,rgba(53,45,74,.72) 18%,rgba(53,45,74,.16) 34%,rgba(53,45,74,.8) 56%,rgba(53,45,74,.95) 100%)}
.cl-topic:hover .cl-bg{transform:scale(1.05);opacity:.8}
.cl-topic .cl-n{color:var(--tone)}
.cl-topic h3{color:var(--ivory);text-shadow:0 1px 18px rgba(0,0,0,.45)}
.cl-topic .cl-go{border-bottom-color:var(--tone);color:var(--ivory)}
.cl-topic:focus-visible{outline-color:var(--tone)}
@media(max-width:760px){.cl-topic{min-height:240px}}
</style>""")


# 28.12 (לפי לירון): במסלול "כך אנחנו מודדים הצלחה" הכותרות והטקסטים מתיישרים על אותו קו, גם כשכותרת אחת יורדת לשתי שורות.
MEASURE_MAP_CSS = MEASURE_MAP_CSS.replace("</style>", """@media(min-width:901px){.mp-stops h3{display:flex;align-items:flex-end;justify-content:center;min-height:2.4em}}
</style>""")


# 28.12 (לפי לירון): בעמוד ההשפעה סיפורי העשייה באים ראשונים, ולכן גם בשורת הקישורים הם ראשונים (מימין). הקישור נשאר בתוך העמוד.
_impact_general_0 = page_impact_general
def page_impact_order(name="impact-v3.html"):
    html, he, en, cur = _impact_general_0(name)
    a = html.index('<nav class="im-links">'); b = html.index("</nav>", a)
    nav = ('<nav class="im-links"><a href="impact-v3.html#stories">' + T("span", "סיפורי עשייה", "Stories of impact") + '<i aria-hidden="true">↓</i></a>'
           + '<a href="#measure">' + K("span", "successTitle", "כך אנחנו מודדים הצלחה") + '<i aria-hidden="true">↓</i></a>')
    return html[:a] + nav + html[b:], he, en, cur
PAGES["impact-v3.html"] = page_impact_order


# 28.12 (לפי לירון): בדרך הפעולה, תמונת רקע בשחור לבן (תמונות AI מקנבה) בכל אחת משלוש הדרכים.
WAY_SIMPLE_CSS = WAY_SIMPLE_CSS.replace("</style>", """.wy-way{isolation:isolate}
.wy-bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-1;filter:grayscale(1) contrast(1.05);mix-blend-mode:multiply;opacity:.3;transition:opacity .6s ease,transform 1.4s cubic-bezier(.2,.7,.2,1)}
.wy-way:hover .wy-bg{opacity:.44;transform:scale(1.04)}
</style>""")

# 28.12 (לפי לירון): כשמגיעים למסלול "כך אנחנו מודדים הצלחה" רואים את התהליך מתקדם: קו שמתמלא, ותחנה אחרי תחנה נדלקת.
MEASURE_MAP_CSS = MEASURE_MAP_CSS.replace("</style>", """.mp-road{clip-path:none!important;transition:none!important}
.mp-road path{opacity:.45}
.mp-road .mp-prog{opacity:1;stroke:#C68E74;stroke-width:3;stroke-dasharray:none;clip-path:inset(-30% 0 -30% 100%);transition:clip-path 3.4s linear}
body.lang-en .mp-road .mp-prog{clip-path:inset(-30% 100% -30% 0)}
.mp.go .mp-road .mp-prog{clip-path:inset(-30% 0 -30% 0)}
.mp-stops li{opacity:1;transform:none;transition:none}
.mp-stops li h3,.mp-stops li p{opacity:0;transform:translateY(16px);transition:opacity .7s ease,transform .7s ease;transition-delay:calc(var(--i) * .8s - .25s)}
.mp.go .mp-stops li h3,.mp.go .mp-stops li p{opacity:1;transform:none}
.mp-pin{filter:grayscale(1);opacity:.35;transition:filter .5s ease,opacity .5s ease;transition-delay:calc(var(--i) * .8s - .5s)}
.mp.go .mp-pin{filter:none;opacity:1}
.mp-pin::after{content:"";position:absolute;inset:0;border-radius:50%;border:2px solid var(--tone);opacity:0}
.mp.go .mp-pin::after{animation:mpRing 1.1s ease-out both;animation-delay:calc(var(--i) * .8s - .5s)}
@keyframes mpRing{0%{opacity:.9;transform:scale(1)}100%{opacity:0;transform:scale(2.1)}}
@media(min-width:901px){.mp.go .mp-pin{animation:mpPop .75s cubic-bezier(.3,1.7,.5,1) both;animation-delay:calc(var(--i) * .8s - .5s)}}
@keyframes mpPop{0%{transform:translate(-50%,-50%) scale(.6)}100%{transform:translate(-50%,-50%) scale(1)}}
@media(prefers-reduced-motion:reduce){.mp-road .mp-prog,.mp-stops li h3,.mp-stops li p,.mp-pin{transition:none!important;animation:none!important}.mp-pin::after{animation:none!important}}
</style>""")


# 28.12 (לפי לירון): בדרך הפעולה הכותרת למעלה ותת הכותרת מתחתיה, לא זו מול זו.
WAY_SIMPLE_CSS = WAY_SIMPLE_CSS.replace("</style>", """.wy-hero{display:block}
.wy-hero .wy-lead{margin-top:clamp(14px,1.6vw,28px)!important;padding-bottom:0;max-width:none;font-size:clamp(18px,1.7vw,30px);line-height:1.5}
</style>""")


# 28.12 (לפי לירון): סיפורי העשייה נפתחים בבאנר תמונות מתחלף, עם עוד תמונות מהשאלון 2026 (רק ארגונים שאישרו שימוש בתמונות).
STORY_BANNER = [("photos/story-1.jpg", "50% 38%"), ("photos/focus-1.jpg", "50% 72%"), ("photos/story-2.jpg", "50% 45%"),
                ("photos/way-1.jpg", "50% 30%"), ("photos/story-4.jpg", "50% 55%"), ("photos/focus-2.jpg", "50% 60%"),
                ("photos/story-3.jpg", "50% 45%"), ("photos/focus-3.jpg", "50% 35%"), ("photos/focus-war.jpg", "50% 50%")]
STORY_BANNER_CSS = """<style>
.sb{position:relative;height:clamp(340px,62vh,680px);overflow:hidden;background:#352D4A;isolation:isolate;margin-bottom:clamp(22px,2.6vw,44px)}
.sb-slides img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.07);transition:opacity 1.3s ease,transform 7s linear}
.sb-slides img.on{opacity:1;transform:scale(1)}
.sb::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(53,45,74,.08) 0%,rgba(53,45,74,.16) 45%,rgba(53,45,74,.86) 100%);z-index:1;pointer-events:none}
.sb-text{position:absolute;inset-inline:0;bottom:0;z-index:2;padding:clamp(22px,3vw,56px);display:flex;align-items:flex-end;justify-content:space-between;gap:clamp(18px,3vw,60px);color:var(--ivory)}
#im .sb-text h2{font-size:clamp(38px,5.4vw,96px);line-height:1.05;color:var(--ivory);margin:0;max-width:8em}
.sb-text p{font-family:var(--sans);font-size:clamp(15px,1.25vw,20px);line-height:1.5;max-width:24em;margin:0 0 8px!important;color:var(--ivory)}
.sb-dots{position:absolute;top:clamp(16px,1.8vw,28px);inset-inline-start:clamp(22px,3vw,56px);z-index:3;display:flex;gap:7px;direction:ltr}
.sb-dots button{appearance:none;border:0;padding:0;width:clamp(18px,2.2vw,34px);height:3px;background:rgba(243,240,232,.42);cursor:pointer;transition:background .3s ease}
.sb-dots button::before{content:"";position:absolute;margin-top:-10px;width:inherit;height:22px}
.sb-dots button.on{background:#C68E74}
.sb-dots button:focus-visible{outline:2px solid var(--ivory);outline-offset:4px}
.sb-pen{position:absolute;inset-inline:0;bottom:-1px;width:100%;height:clamp(30px,3.4vw,60px);z-index:2;overflow:visible;transform:scaleX(-1);opacity:.75;pointer-events:none}
body.lang-en .sb-pen{transform:none}
.sb-pen path{fill:none;stroke:#B79B67;stroke-width:1.4;stroke-linecap:round;vector-effect:non-scaling-stroke}
@media(max-width:760px){.sb{height:clamp(360px,64vh,520px)}.sb-text{flex-direction:column;align-items:flex-start;gap:8px}}
@media(prefers-reduced-motion:reduce){.sb-slides img{transition:none;transform:none}}
</style>
"""
STORY_BANNER_JS = """<script>(function(){var b=document.getElementById('sb');if(!b)return;var im=[].slice.call(b.querySelectorAll('.sb-slides .sb-s')),d=[].slice.call(b.querySelectorAll('.sb-dots button')),i=0,t=null;
function go(n){i=(n+im.length)%im.length;im.forEach(function(x,k){x.classList.toggle('on',k===i)});d.forEach(function(x,k){x.classList.toggle('on',k===i)})}
function play(){stop();if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;t=setInterval(function(){go(i+1)},4200)}
function stop(){if(t){clearInterval(t);t=null}}
d.forEach(function(x,k){x.addEventListener('click',function(){go(k);play()})});
b.addEventListener('mouseenter',stop);b.addEventListener('mouseleave',play);
if('IntersectionObserver' in window){new IntersectionObserver(function(e){e[0].isIntersecting?play():stop()},{threshold:.2}).observe(b)}else play();})();</script>
"""

_impact_order_0 = page_impact_order
def page_impact_banner(name="impact-v3.html"):
    html, he, en, cur = _impact_order_0(name)
    a = html.index('<div class="im-shead">'); b = html.index('<div class="im-tabs"', a)
    # כל תמונה מוצגת בשלמותה (בלי לחתוך פנים), ומאחוריה אותה תמונה מטושטשת שממלאת את הרוחב
    slides = "".join('<div class="sb-s%s" style="--pos:%s"><img src="%s" alt="" %s></div>'
                     % (" on" if k == 0 else "", pos, src, 'decoding="async"' if k == 0 else 'loading="lazy" decoding="async"')
                     for k, (src, pos) in enumerate(STORY_BANNER))
    dots = "".join('<button type="button"%s aria-label="%d"></button>' % (' class="on"' if k == 0 else "", k + 1) for k in range(len(STORY_BANNER)))
    banner = (STORY_BANNER_CSS + '<div class="sb" id="sb"><div class="sb-slides">' + slides + '</div><div class="sb-dots">' + dots + '</div>'
              + '<div class="sb-text">' + T("h2", "השפעה שפוגשת אנשים.", "Impact that reaches people.")
              + T("p", "סיפורים ותצלומים מתוך פעילות הארגונים שהקרן תומכת בהם.", "Stories and photographs from the work of the organizations the foundation supports.")
              + '</div>' + _PEN_SVG % "sb-pen" + '</div>\n  ' + STORY_BANNER_JS)
    return html[:a] + banner + html[b:], he, en, cur
PAGES["impact-v3.html"] = page_impact_banner


STORY_BANNER_CSS = STORY_BANNER_CSS.replace("</style>", """.sb{height:clamp(380px,72vh,760px)}
.sb-s{position:absolute;inset:0;background-size:cover;background-position:center;opacity:0;transition:opacity 1.3s ease;overflow:hidden}
.sb-s.on{opacity:1}
.sb-s::before{content:"";position:absolute;inset:-40px;background:inherit;filter:blur(26px) brightness(.62) saturate(.8)}
.sb-slides .sb-s img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;opacity:1;transform:none;transition:none}
.sb::after{background:linear-gradient(180deg,rgba(53,45,74,0) 0%,rgba(53,45,74,0) 55%,rgba(53,45,74,.82) 100%)}
#im .sb-text h2{font-size:clamp(30px,3.6vw,64px);max-width:none}
.sb-text{padding-block:clamp(16px,1.8vw,30px)}
</style>""")


# 28.12 (לפי לירון, "עדיין לא מיושר"): בעברית כל ארבע הכותרות בשורה אחת, ולכן הכותרות והטקסטים מתחילים באותו קו.
MEASURE_MAP_CSS = MEASURE_MAP_CSS.replace("</style>", """@media(min-width:901px){body:not(.lang-en) .mp-stops h3{display:block;min-height:0;white-space:nowrap;font-size:clamp(17px,1.6vw,31px)}
body:not(.lang-en) .mp-stops li{padding-inline:clamp(6px,.8vw,16px)}}
</style>""")


# 28.12 (לפי לירון): בבאנר רק תמונות לרוחב, שממלאות את כל הרוחב. המיקום בכל תמונה נבחר כך שהפנים לא נחתכות.
STORY_BANNER = [("photos/story-1.jpg", "50% 12%"), ("photos/story-2.jpg", "50% 40%"), ("photos/story-4.jpg", "50% 62%"),
                ("photos/focus-2.jpg", "50% 55%"), ("photos/story-6.jpg", "50% 35%"), ("photos/story-5.jpg", "50% 48%"),
                ("photos/story-7.jpg", "50% 30%"), ("photos/focus-war.jpg", "50% 50%")]
STORY_BANNER_CSS = STORY_BANNER_CSS.replace("</style>", """.sb-s::before{display:none}
.sb-slides .sb-s img{object-fit:cover;object-position:var(--pos,50% 50%);transform:scale(1.06);transition:transform 7s linear}
.sb-slides .sb-s.on img{transform:scale(1)}
.sb{height:clamp(360px,36vw,720px)}
@media(max-width:760px){.sb{height:clamp(300px,74vw,460px)}}
@media(prefers-reduced-motion:reduce){.sb-slides .sb-s img{transition:none;transform:none}}
</style>""")


# 28.12 (לפי ההנחיה של לירון): עמוד תחומי המיקוד מעמיק. לכל תחום מקטע עצמאי: תמונה, משפט מוביל ופסקה (הנוסח שלה, התרגום שלי).
FOCUS_DEEP = {
    "edu": ("נקודת הפתיחה בחיים אינה צריכה לקבוע את עתידו של אדם.",
            "Where a person starts in life should not determine their future.",
            "הקרן מבקשת להרחיב הזדמנויות חינוכיות עבור ילדים, בני נוער וצעירים המתמודדים עם חסמים חברתיים, כלכליים וגיאוגרפיים. באמצעות תמיכה בארגונים וביוזמות חינוכיות, אנו שואפים לצמצם פערים, לאפשר מימוש פוטנציאל וליצור בסיס לצמיחה אישית וחברתית לאורך זמן.",
            "The foundation seeks to expand educational opportunities for children, teenagers and young adults facing social, economic and geographic barriers. By supporting educational organizations and initiatives, we aim to narrow gaps, enable people to fulfil their potential and build a basis for personal and social growth over time."),
    "war": ("עומדים לצד מי שנושאים את השלכות המלחמה.",
            "Standing beside those who carry the consequences of the war.",
            "הקרן מבקשת לעמוד לצד נפגעי המלחמה, בדגש על לוחמים, ולתמוך ביוזמות המסייעות בהתמודדות עם השלכות המלחמה, בחיזוק החוסן ובתהליכי התאוששות.",
            "The foundation seeks to stand beside those affected by the war, with an emphasis on combat soldiers, and to support initiatives that help in coping with the consequences of the war, in strengthening resilience and in recovery."),
}
FOCUS_DEEP_CSS = """<style>
#fa .fd{position:relative;padding:clamp(56px,6.4vw,124px) var(--gutter)!important;overflow:hidden;scroll-margin-top:70px;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:clamp(16px,2vw,36px);align-items:center}
#fa .fd h2,#fa .fd p{margin:0}
.fd-no{position:absolute;top:clamp(10px,1.4vw,26px);inset-inline-start:var(--gutter);font-family:'Heebo',sans-serif;font-weight:200;font-size:clamp(120px,19vw,360px);line-height:.8;letter-spacing:-.07em;color:var(--tone);opacity:.34;direction:ltr;pointer-events:none;user-select:none}
.fd-fig{margin:0;position:relative;grid-row:1}
.fd-fig img{display:block;width:100%;height:100%;object-fit:cover}
.fd-fig::before{content:"";position:absolute;background:var(--tone);z-index:0}
.fd-fig img{position:relative;z-index:1}
.fd-copy{position:relative;z-index:2;grid-row:1}
.fd-k{display:flex;align-items:center;gap:14px;font-family:var(--sans);font-size:clamp(14px,1.05vw,18px);font-weight:600;letter-spacing:.05em;margin-bottom:clamp(14px,1.4vw,24px)!important}
.fd-k::before{content:"";width:44px;height:2px;background:var(--tone)}
#fa .fd h2{font-family:var(--serif);font-weight:400;font-size:clamp(24px,2.2vw,42px);line-height:1.2;letter-spacing:-.025em;max-width:16em}
#fa .fd .fd-lead{font-family:var(--serif);font-weight:300;font-size:clamp(34px,4.6vw,88px);line-height:1.08;letter-spacing:-.04em;margin:clamp(16px,1.8vw,32px) 0 clamp(18px,2vw,36px)!important;max-width:11em}
#fa .fd .fd-text{font-family:var(--sans);font-size:clamp(17px,1.35vw,23px);line-height:1.7;max-width:31em}
body.lang-en #fa .fd h2,body.lang-en #fa .fd .fd-lead{font-family:'Cormorant Garamond',Georgia,serif;letter-spacing:-.01em}
body.lang-en #fa .fd .fd-lead{font-weight:500}
.fd-pen{position:absolute;inset-inline:0;bottom:clamp(8px,1vw,18px);width:100%;height:clamp(34px,3.8vw,68px);overflow:visible;opacity:.6;pointer-events:none;transform:scaleX(-1)}
body.lang-en .fd-pen{transform:none}
.fd-pen path{fill:none;stroke:#B79B67;stroke-width:1.3;stroke-linecap:round;vector-effect:non-scaling-stroke}
/* 01: בהיר. התמונה לאורך בצד, גוש צבע מוסט מאחוריה, הטקסט רחב */
.fd-edu{background:var(--ivory);color:var(--purple)}
.fd-edu .fd-copy{grid-column:1 / span 7}
.fd-edu .fd-fig{grid-column:9 / span 4;aspect-ratio:4/5}
.fd-edu .fd-fig::before{inset:clamp(-34px,-2.4vw,-14px) clamp(14px,2.4vw,44px) clamp(14px,2.4vw,44px) clamp(-34px,-2.4vw,-14px)}
/* 02: סגול. התמונה לרוחב גולשת עד קצה המסך, הטקסט עולה עליה */
.fd-war{background:var(--purple);color:var(--ivory)}
.fd-war .fd-fig{grid-column:1 / span 7;aspect-ratio:16/10;margin-inline-start:calc(var(--gutter) * -1)}
.fd-war .fd-fig::before{inset:auto 0 clamp(-26px,-1.8vw,-10px) clamp(40px,6vw,120px);height:38%}
.fd-war .fd-copy{grid-column:7 / span 6;background:var(--purple);padding:clamp(22px,2.6vw,48px);padding-inline-end:0;margin-block:clamp(20px,3vw,60px)}
.fd-war .fd-no{inset-inline-start:auto;inset-inline-end:var(--gutter);opacity:.5}
.fd-war .fd-lead{color:var(--ivory)}
.fd-go{background:var(--ivory);padding:clamp(30px,3.4vw,62px) var(--gutter)!important;display:flex;justify-content:flex-end}
.fd-go a{display:inline-flex;align-items:center;gap:16px;font-family:var(--serif);font-weight:400;font-size:clamp(22px,2.4vw,44px);letter-spacing:-.02em;color:var(--purple);text-decoration:none;padding-bottom:8px;border-bottom:2px solid #C68E74;transition:gap .35s ease}
body.lang-en .fd-go a{font-family:'Cormorant Garamond',Georgia,serif}
.fd-go a:hover{gap:28px}
.fd-go a:focus-visible{outline:3px solid #C68E74;outline-offset:6px}
.fd-go svg{width:clamp(20px,1.7vw,30px);height:auto;fill:none;stroke:currentColor;stroke-width:1.6}
body.lang-en .fd-go svg{transform:scaleX(-1)}
@media(max-width:900px){
#fa .fd{display:block}
#fa .fd-edu .fd-fig{aspect-ratio:4/4;margin:54px 0 0!important;margin-inline-start:14px!important}
.fd-war .fd-fig{margin-inline:calc(var(--gutter) * -1);aspect-ratio:16/11}
.fd-war .fd-copy{padding:26px 0 0;margin:0}
.fd-war .fd-fig::before{display:none}
.fd-no{font-size:clamp(110px,34vw,190px)}
/* בטלפון שני התחומים באותו מבנה (לירון 30.12): הספרה למעלה באותו צד, מתחתיה הכותרת והטקסט, ואז התמונה */
#fa .fd{display:flex;flex-direction:column;padding-top:calc(clamp(110px,34vw,190px)*.8 + 34px)!important}
#fa .fd .fd-copy{order:1}
#fa .fd .fd-fig{order:2}
.fd-war .fd-no{inset-inline-start:var(--gutter);inset-inline-end:auto}
.fd-no{opacity:.5}
#fa .fd-edu .fd-fig{margin-top:38px!important;width:calc(100% - 14px);align-self:flex-end}
#fa .fd-war .fd-fig{margin:38px 0 0!important;width:100%}
.fd-war .fd-copy{padding:0}
.fd-go{justify-content:flex-start}
}
@media(prefers-reduced-motion:reduce){.fd-go a{transition:none}}
</style>
"""


# 28.12 (לירון, ליטוש סופי): מכל תחום קישורים לסיפורי העשייה שלו. השיוך לפי מה שהארגון עצמו סימן בשאלון 2026
# (השדה focus ב-impact_library.STORIES); כל קישור פותח את החלונית של הסיפור בעמוד ההשפעה. סיפור חדש עם שיוך לתחום מצטרף לבד.
FOCUS_DEEP_CSS = FOCUS_DEEP_CSS.replace("</style>", """#fa .fd .fd-st{margin-top:clamp(24px,2.6vw,46px)!important;padding-top:clamp(14px,1.4vw,22px);border-top:1px solid var(--tone);max-width:38em;display:flex;flex-wrap:wrap;align-items:baseline;gap:10px clamp(18px,2vw,34px);font-family:var(--sans)}
.fd-st-k{flex-basis:100%;font-size:clamp(14px,1.05vw,17px);font-weight:600;letter-spacing:.05em}
.fd-st a{display:inline-flex;align-items:center;gap:10px;font-size:clamp(16px,1.2vw,20px);font-weight:600;color:inherit;text-decoration:none;padding-bottom:3px;border-bottom:1.5px solid #C68E74;transition:gap .3s ease}
.fd-st a:hover{gap:16px}
.fd-st a:focus-visible{outline:3px solid #C68E74;outline-offset:4px}
.fd-st svg{width:16px;height:auto;fill:none;stroke:currentColor;stroke-width:1.8;flex:none}
body.lang-en .fd-st svg{transform:scaleX(-1)}
@media(prefers-reduced-motion:reduce){.fd-st a{transition:none}}
</style>""")


def _focus_story_links(focus_id):
    import impact_library
    links = "".join('<a href="impact-v3.html#story-%s">%s%s</a>' % (st["id"], T("span", st["org"][0], st["org"][1]), ARROW)
                    for st in impact_library.STORIES if focus_id in st["focus"])
    if not links:
        return ""
    return '<p class="fd-st">' + T("span", "סיפורי עשייה בתחום", "Stories of impact in this area", "fd-st-k") + links + "</p>"


def page_focus_deep(name="focus-v3.html"):
    tabs = "".join('<a class="fa-tab" href="#%s">%s%s</a>' % (f["id"], T("span", f["he"], f["en"]), ARROW) for f in FOCUS2)
    secs = ""
    for i, f in enumerate(FOCUS2):
        lead_he, lead_en, txt_he, txt_en = FOCUS_DEEP[f["id"]]
        fig = '<figure class="fd-fig fu"><img src="%s" alt="" %s style="object-position:%s"></figure>' % (f["photo"], "" if i == 0 else 'loading="lazy"', f["pos"])
        copy = ('<div class="fd-copy fu">' + T("p", "תחום מיקוד", "Focus area", "fd-k") + T("h2", f["he"], f["en"])
                + T("p", lead_he, lead_en, "fd-lead") + T("p", txt_he, txt_en, "fd-text") + "</div>")  # לירון 30.12: בלי רשימת סיפורים בתחומי המיקוד, הסיפורים רק בעמוד ההשפעה
        secs += ('<section class="fd fd-%s" id="%s" style="--tone:%s"><span class="fd-no" aria-hidden="true">0%d</span>' % (f["id"], f["id"], f["tone"], i + 1)
                 + (copy + fig if i == 0 else fig + copy) + (_PEN_SVG % "fd-pen" if i == 1 else "") + "</section>\n")
    return (FOCUS_AREAS_CSS + FOCUS2_CSS + FOCUS_DEEP_CSS + """<div id="fa">
<section class="fa-mast" id="top">
  <div class="fa-intro">
    <div><h1>""" + T("span", "תחומי המיקוד", "Focus areas") + """</h1>
    """ + T("p", "השקעה באנשים ובקהילות.", "Investment in people and communities.", "fa-sub") + """</div>
  </div>
  <nav class="fa-tabs" aria-label="תחומי המיקוד">""" + tabs + """</nav>
</section>
""" + secs + """<section class="fd-go"><a href="impact-v3.html#stories">""" + T("span", "לסיפורי העשייה", "To the stories of impact") + ARROW + """</a></section>
</div>
<style>#fa .fa-intro{display:block}#fa .fa-sub{margin-top:clamp(14px,1.6vw,28px)!important;max-width:none;font-size:clamp(18px,1.7vw,30px);line-height:1.5;padding:0}</style>
""", "תחומי המיקוד", "Focus areas", name)


PAGES["focus-v3.html"] = page_focus_deep
PAGES["focus-preview.html"] = lambda: page_focus_deep("focus-preview.html")


# 28.12 (לפי לירון): סיפורי העשייה בעמוד ההשפעה הם ספריית סיפורים (סיפור נבחר, אינדקס, סינון לפי תחומי המיקוד). הכול בקובץ impact_library.py, ושם מוסיפים סיפורים.
import impact_library
impact_library.install(globals())


# 28.12 (לפי לירון): עמוד יצירת קשר עם טופס פנייה. הפניות נשלחות לכתובת CONTACT_ENDPOINT
# (סקריפט של גוגל שיטס: שורה בקובץ הפניות + מייל). כתובות מייל לא נשמרות כאן, הריפו ציבורי.
# כל עוד CONTACT_ENDPOINT ריק, העמוד לא נבנה והתפריט נשאר כמו שהיה.
import os as _os
CONTACT_ENDPOINT = "https://script.google.com/macros/s/AKfycbwtrd8g6-KXIeG1rUK2hdg2zLqn7Nkd5eGF2tpIDRkPh9xIfdZDG-KNwPaw3NIhpk7veQ/exec"
if _os.environ.get("BFF_CONTACT_PREVIEW"):
    CONTACT_ENDPOINT = CONTACT_ENDPOINT or "about:blank"

CONTACT_CSS = """<style>
#ct{direction:rtl;color:var(--purple);display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);min-height:calc(100vh - 80px)}
body.lang-en #ct{direction:ltr}
#ct h1,#ct p{margin:0}
.ct-side{background:var(--purple);color:var(--ivory);padding:clamp(44px,5.4vw,104px) var(--gutter) clamp(40px,5vw,90px)!important;position:relative;overflow:hidden;display:flex;flex-direction:column}
.ct-side h1{font-family:var(--serif);font-weight:300;font-size:clamp(46px,6.2vw,120px);line-height:1.04;letter-spacing:-.04em;color:var(--ivory)}
body.lang-en .ct-side h1{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
.ct-sub{font-family:var(--sans);font-size:clamp(18px,1.55vw,27px);line-height:1.5;margin-top:clamp(14px,1.6vw,28px)!important;color:rgba(243,240,232,.9);max-width:17em}
.ct-pen{display:block;width:100%;height:clamp(40px,4.4vw,78px);overflow:visible;opacity:.7;margin:clamp(22px,2.6vw,46px) 0;transform:scaleX(-1)}
body.lang-en .ct-pen{transform:none}
.ct-pen path{fill:none;stroke:#B79B67;stroke-width:1.3;stroke-linecap:round;vector-effect:non-scaling-stroke}
.ct-note{margin-top:clamp(22px,2.6vw,46px)!important;border-inline-start:3px solid #C68E74;padding-inline-start:clamp(14px,1.4vw,24px);font-family:var(--sans);font-size:clamp(16px,1.25vw,21px);line-height:1.6;max-width:24em}
.ct-note a{color:#C68E74;text-decoration:underline;text-underline-offset:5px;white-space:nowrap}
.ct-main{background:var(--ivory);padding:clamp(44px,5.4vw,104px) var(--gutter) clamp(44px,5vw,90px)!important;display:flex;align-items:center}
.ct-form{width:100%;max-width:760px;display:grid;grid-template-columns:1fr 1fr;gap:clamp(26px,2.8vw,48px) clamp(22px,2.6vw,44px)}
.ct-f{display:flex;flex-direction:column;gap:8px}
.ct-f.ct-wide{grid-column:1/-1}
.ct-f label{font-family:var(--sans);font-size:clamp(14px,1vw,17px);font-weight:600;letter-spacing:.04em;color:#6b6480}
.ct-f input,.ct-f textarea{appearance:none;border:0;border-bottom:1.5px solid rgba(53,45,74,.35);border-radius:0;background:transparent;font-family:var(--sans);font-size:clamp(19px,1.5vw,26px);line-height:1.4;color:var(--purple);padding:8px 0 12px;outline:none;width:100%;transition:border-color .25s ease}
.ct-f textarea{resize:vertical;min-height:3.2em}
.ct-f input:focus,.ct-f textarea:focus{border-bottom-color:#C68E74;box-shadow:0 2px 0 #C68E74}
.ct-f input[type=tel],.ct-f input[type=email]{direction:ltr;text-align:right}
body.lang-en .ct-f input[type=tel],body.lang-en .ct-f input[type=email]{text-align:left}
.ct-hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.ct-act{grid-column:1/-1;display:flex;align-items:center;gap:clamp(16px,2vw,32px);flex-wrap:wrap}
.ct-btn{appearance:none;border:0;background:var(--purple);color:var(--ivory);font-family:var(--sans);font-size:clamp(17px,1.3vw,22px);font-weight:600;padding:clamp(15px,1.3vw,21px) clamp(34px,3.2vw,56px);border-radius:999px;cursor:pointer;display:inline-flex;align-items:center;gap:14px;transition:background .3s ease,transform .3s ease}
.ct-btn:hover{background:#C68E74;transform:translateY(-2px)}
.ct-btn:focus-visible{outline:3px solid #C68E74;outline-offset:4px}
.ct-btn[disabled]{opacity:.55;cursor:default;transform:none}
.ct-btn svg{width:20px;height:auto;fill:none;stroke:currentColor;stroke-width:1.6}
body.lang-en .ct-btn svg{transform:scaleX(-1)}
.ct-msg{font-family:var(--sans);font-size:clamp(16px,1.2vw,20px);line-height:1.5}
.ct-msg.err{color:#a4472f}
.ct-done{display:none;font-family:var(--serif);font-weight:300;font-size:clamp(30px,3.4vw,62px);line-height:1.2;letter-spacing:-.03em}
body.lang-en .ct-done{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
.ct-done small{display:block;font-family:var(--sans);font-size:clamp(17px,1.3vw,22px);letter-spacing:0;margin-top:14px}
.ct-main.sent .ct-form{display:none}.ct-main.sent .ct-done{display:block}
@media(max-width:900px){#ct{grid-template-columns:1fr;min-height:0}.ct-form{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){.ct-btn,.ct-f input,.ct-f textarea{transition:none}}
</style>
"""


def _ct_field(name, he, en, typ="text", wide=False, auto="", area=False):
    ctl = ('<textarea id="ct-%s" name="%s" rows="2" required maxlength="600"></textarea>' % (name, name) if area else
           '<input id="ct-%s" name="%s" type="%s" required maxlength="120"%s>' % (name, name, typ, (' autocomplete="%s"' % auto) if auto else ""))
    return '<div class="ct-f%s"><label for="ct-%s" data-he="%s" data-en="%s">%s</label>%s</div>' % (" ct-wide" if wide else "", name, he, en, he, ctl)


def page_contact(name="contact-v3.html"):
    form = (_ct_field("name", "שם מלא", "Full name", auto="name") + _ct_field("org", "שם הארגון", "Organization", auto="organization")
            + _ct_field("phone", "טלפון", "Phone", typ="tel", auto="tel") + _ct_field("email", "מייל", "Email", typ="email", auto="email")
            + _ct_field("subject", "נושא", "Subject", wide=True)
            + '<div class="ct-hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>')
    return (CONTACT_CSS + """<div id="ct">
<section class="ct-side" id="top">
  <h1>""" + T("span", "יצירת קשר", "Contact") + """</h1>
  <p class="ct-note"><span data-he="בקשות לתמיכה ניתן להגיש רק באמצעות הקול הקורא, שייפתח במהלך חודש מרץ 2027." data-en="Requests for support can be submitted only through the call for proposals, which will open during March 2027.">בקשות לתמיכה ניתן להגיש רק באמצעות הקול הקורא, שייפתח במהלך חודש מרץ 2027.</span> <a href="call-v3.html" data-he="לקול הקורא" data-en="To the call for proposals">לקול הקורא</a></p>
  """ + _PEN_SVG % "ct-pen" + """
</section>
<section class="ct-main" id="form">
  <form class="ct-form" id="ct-form" novalidate>""" + form + """
    <div class="ct-act"><button class="ct-btn" type="submit">""" + T("span", "שליחה", "Send") + ARROW + """</button>
    <p class="ct-msg" id="ct-msg" role="status" aria-live="polite"></p></div>
  </form>
  <p class="ct-done" id="ct-done" tabindex="-1">""" + T("span", "תודה, הפנייה התקבלה.", "Thank you, your message was received.") + T("small", "נחזור אליכם בהקדם.", "We will get back to you soon.") + """</p>
</section>
</div>
<script>(function(){var f=document.getElementById('ct-form');if(!f)return;var URL_='""" + CONTACT_ENDPOINT + """';
var m=document.getElementById('ct-msg'),b=f.querySelector('button');
function en(){return document.body.classList.contains('lang-en')}
function say(he,e,err){m.textContent=en()?e:he;m.className='ct-msg'+(err?' err':'')}
f.addEventListener('submit',function(ev){ev.preventDefault();
 var d=new FormData(f),miss=null;['name','org','phone','email','subject'].forEach(function(k){if(!miss&&!String(d.get(k)||'').trim())miss=k});
 if(miss){say('נא למלא את כל השדות.','Please fill in all the fields.',1);f.elements[miss].focus();return}
 if(String(d.get('phone')).replace(/[^0-9]/g,'').length<7){say('נא להזין מספר טלפון תקין.','Please enter a valid phone number.',1);f.elements.phone.focus();return}
 if(!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(String(d.get('email')).trim())){say('נא להזין כתובת מייל תקינה.','Please enter a valid email address.',1);f.elements.email.focus();return}
 if(d.get('website')){f.parentNode.classList.add('sent');return}
 d.append('lang',en()?'en':'he');d.append('page',location.pathname.split('/').pop());
 b.disabled=true;say('שולחים...','Sending...');
 try{fetch('https://berelovitz-system.vercel.app/api/public/contact',{method:'POST',mode:'no-cors',keepalive:true,body:new URLSearchParams(d)}).catch(function(){})}catch(e){}
 fetch(URL_,{method:'POST',mode:'no-cors',body:new URLSearchParams(d)}).then(function(){f.parentNode.classList.add('sent');document.getElementById('ct-done').focus()})
 .catch(function(){b.disabled=false;say('השליחה לא הצליחה. נסו שוב בעוד רגע.','Sending failed. Please try again in a moment.',1)})})})();</script>
""", "יצירת קשר", "Contact", name)


if CONTACT_ENDPOINT:
    PAGES["contact-v3.html"] = page_contact


# 28.12 (לירון: "זה לא ישר, הטקסטים מתחילים כל פעם ממקום אחר"): בשלוש הדרכים הכותרת, הקו והטקסט
# יושבים על שורות משותפות לשלושת הכרטיסים, כך שכולם מתחילים באותו גובה גם כשכותרת אחת קצרה יותר.
WAY_SIMPLE_CSS = WAY_SIMPLE_CSS.replace("</style>", """.wy-three{grid-template-rows:1fr auto auto;min-height:clamp(380px,58vh,640px)}
.wy-way{grid-row:span 3;display:grid;grid-template-rows:subgrid;min-height:0}
.wy-way h2{margin-top:clamp(24px,3vw,56px)!important;align-self:start}
.wy-way p{align-self:start}
@media(max-width:900px){.wy-three{grid-template-rows:none;min-height:0}.wy-way{grid-row:auto;display:flex}.wy-way h2{margin-top:clamp(40px,12vw,70px)!important}}
</style>""")


# 28.12 (לפי לירון: "תוריד את הקול קורא מהעמוד הראשי, אין צורך בזה שם"): פלח הקול הקורא ירד מעמוד הבית.
# הקול הקורא נשאר בתפריט "מענקים" ובעמוד call-v3.html. הפלח הקודם שמור למעלה (home_grants הקודמת).
_home_grants_callbar = home_grants
def home_grants():
    return "\n"


# 28.12 (לפי ההנחיה של לירון): עמוד "דרכי הפעולה" כעמוד תוכן עצמאי בסגנון מגזין, שישה מקטעים. הכול בקובץ way_page.py.
import way_page
way_page.install(globals())


# 28.12 (לפי ההנחיה של לירון): סיפורי העשייה כמגזין. קומפוזיציה א־סימטרית וחלונית לסיפור המלא, בלי הבאנר המתחלף. הכול בקובץ impact_magazine.py; הסיפורים עצמם נשארים ב-impact_library.py.
import impact_magazine
impact_magazine.install(globals())


# 28.12 (לירון: "תעצב את העמוד יצירת קשר אחרת"): עמוד יצירת קשר בקומפוזיציה חדשה (רצועה סגולה עם צילום, הטופס ככרטיס על התפר). הכול בקובץ contact_page.py; page_contact הקודמת נשארת לגיבוי.
import contact_page
contact_page.install(globals())


# 28.12 (לפי ההנחיה של לירון): עמוד החזון והערכים מחדש. פתיחה סגולה עם זהב רק על "ולדורות הבאים", ארבעה עקרונות כמניפסט טיפוגרפי על שמנת (בלי קוביות ובלי מספור), ומורשת ברי כמקטע מסכם עם קישור לסיפור המשפחתי. הכול בקובץ vision_page.py; page_vision_mag הקודמת נשארת לגיבוי.
import vision_page
vision_page.install(globals())


# 29.12 (לירון: "בוא נכתוב מדיניות פרטיות, קוקיז לפי הכללים"): עמוד מדיניות פרטיות ועוגיות. הכול בקובץ privacy_page.py.
import privacy_page
privacy_page.install(globals())
