# -*- coding: utf-8 -*-
"""28.12 (לירון: "תעצב את העמוד יצירת קשר אחרת"): עמוד יצירת קשר בקומפוזיציה חדשה.
רצועה סגולה עם צילום הידיים בשחור לבן, הכותרת ומתחתיה המשפט על הקול הקורא,
והטופס ככרטיס נייר בהיר שיושב על התפר בין הסגול לשמנת.
הנוסחים, השדות והשליחה לא השתנו: הסקריפט נלקח כמו שהוא מ-page_contact הישנה (שנשארת לגיבוי).
צבעים: רק חמשת צבעי המותג (ושקיפויות שלהם)."""

CSS = """<style>
#cx{direction:rtl;color:var(--purple);background:var(--ivory);position:relative}
body.lang-en #cx{direction:ltr}
#cx h1,#cx p{margin:0}
.cx-top{position:relative;overflow:hidden;background:var(--purple);color:var(--ivory);padding:clamp(56px,6.4vw,120px) var(--gutter) clamp(170px,15vw,270px)!important}
.cx-photo{position:absolute;inset:0 auto 0 0;width:58%;height:100%;object-fit:cover;object-position:50% 46%;opacity:.36;mix-blend-mode:luminosity;-webkit-mask-image:linear-gradient(to right,#000 30%,transparent 96%);mask-image:linear-gradient(to right,#000 30%,transparent 96%);pointer-events:none}
body.lang-en .cx-photo{inset:0 0 0 auto;-webkit-mask-image:linear-gradient(to left,#000 30%,transparent 96%);mask-image:linear-gradient(to left,#000 30%,transparent 96%)}
.cx-head{position:relative;max-width:1180px;margin:0 auto}
.cx-head h1{font-family:var(--sans);font-weight:200;font-size:clamp(54px,7.6vw,150px);line-height:1;letter-spacing:-.045em;color:var(--ivory)}
body.lang-en .cx-head h1{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
.cx-note{margin-top:clamp(20px,2.2vw,40px)!important;font-family:var(--sans);font-size:clamp(18px,1.5vw,26px);line-height:1.55;max-width:26em;color:var(--ivory)}
.cx-note a{display:inline-flex;align-items:center;gap:10px;margin-inline-start:.35em;color:#C68E74;font-weight:600;text-decoration:none;border-bottom:1.5px solid #C68E74;padding-bottom:2px;white-space:nowrap;transition:color .25s ease,border-color .25s ease}
.cx-note a:hover{color:var(--ivory);border-color:var(--ivory)}
.cx-note a svg{width:18px;height:auto;fill:none;stroke:currentColor;stroke-width:1.8}
body.lang-en .cx-note a svg{transform:scaleX(-1)}
.cx-pen{display:block;width:min(100%,560px);height:clamp(40px,4.2vw,74px);overflow:visible;margin-top:clamp(18px,2vw,34px);transform:scaleX(-1);clip-path:inset(-20% 100% -20% 0);animation:cx-draw 2s .35s cubic-bezier(.6,.05,.2,1) forwards}
body.lang-en .cx-pen{transform:none}
.cx-pen path{fill:none;stroke:#B79B67;stroke-width:1.4;stroke-linecap:round;vector-effect:non-scaling-stroke}
@keyframes cx-draw{to{clip-path:inset(-20% 0 -20% 0)}}
.cx-wrap{position:relative;padding:0 var(--gutter) clamp(64px,7vw,130px)!important}
.cx-card{position:relative;max-width:1180px;margin:calc(-1 * clamp(120px,11vw,200px)) auto 0;background:var(--ivory);border-radius:clamp(20px,2vw,34px);border-top:5px solid #B79B67;box-shadow:0 34px 90px rgba(53,45,74,.22),0 4px 14px rgba(53,45,74,.08);padding:clamp(28px,3.6vw,68px)!important;animation:cx-rise .9s .1s cubic-bezier(.2,.7,.2,1) both}
@keyframes cx-rise{from{opacity:0;transform:translateY(34px)}to{opacity:1;transform:none}}
.cx-form{display:grid;grid-template-columns:1fr 1fr;gap:clamp(16px,1.6vw,26px)}
.ct-f{position:relative;display:flex;flex-direction:column;background:rgba(170,177,154,.4);border-radius:clamp(12px,1vw,18px);padding:clamp(13px,1.1vw,18px) clamp(16px,1.5vw,26px) clamp(11px,1vw,16px);border:1.5px solid transparent;cursor:text;transition:background .25s ease,border-color .25s ease,box-shadow .25s ease}
.ct-f.ct-wide{grid-column:1/-1}
.ct-f:hover{background:rgba(170,177,154,.55)}
.ct-f:focus-within{background:var(--ivory);border-color:#352D4A;box-shadow:0 0 0 4px rgba(198,142,116,.45)}
.ct-f label{font-family:var(--sans);font-size:clamp(14px,1vw,17px);font-weight:600;color:var(--purple);cursor:text}
.ct-f input{appearance:none;border:0;border-radius:0;background:transparent;font-family:var(--sans);font-size:clamp(19px,1.5vw,25px);line-height:1.4;color:var(--purple);padding:4px 0 2px;outline:none;width:100%}
.ct-f textarea{appearance:none;display:block;border:0;border-radius:0;background:transparent;font-family:var(--sans);font-size:clamp(17px,1.3vw,21px);line-height:1.55;color:var(--purple);padding:6px 0 2px;outline:none;width:100%;min-height:5.2em;resize:vertical}
.ct-f input[type=tel],.ct-f input[type=email]{direction:ltr;text-align:right}
body.lang-en .ct-f input[type=tel],body.lang-en .ct-f input[type=email]{text-align:left}
.ct-hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.cx-priv{grid-column:1/-1;margin:0!important;font-family:var(--sans);font-size:clamp(14px,1vw,16px);line-height:1.6;color:rgba(53,45,74,.75)}
.cx-priv a{color:inherit;text-decoration:none;border-bottom:1px solid #B79B67;white-space:nowrap}
.cx-priv a:hover{border-bottom-color:var(--purple)}
.cx-act{grid-column:1/-1;display:flex;align-items:center;gap:clamp(16px,2vw,32px);flex-wrap:wrap;margin-top:clamp(8px,1vw,18px)}
.cx-btn{appearance:none;border:0;background:var(--purple);color:var(--ivory);font-family:var(--sans);font-size:clamp(18px,1.35vw,23px);font-weight:600;padding:clamp(16px,1.35vw,22px) clamp(40px,3.6vw,64px);border-radius:999px;cursor:pointer;display:inline-flex;align-items:center;gap:14px;transition:background .3s ease,transform .3s ease}
.cx-btn:hover{background:#C68E74;transform:translateY(-2px)}
.cx-btn:hover svg{transform:translateX(-5px)}
.cx-btn:focus-visible{outline:3px solid #C68E74;outline-offset:4px}
.cx-btn[disabled]{opacity:.55;cursor:default;transform:none}
.cx-btn svg{width:20px;height:auto;fill:none;stroke:currentColor;stroke-width:1.6;transition:transform .3s ease}
body.lang-en .cx-btn svg,body.lang-en .cx-btn:hover svg{transform:scaleX(-1)}
.ct-msg{font-family:var(--sans);font-size:clamp(16px,1.2vw,20px);line-height:1.5;color:var(--purple)}
.ct-msg.err{font-weight:600;border-inline-start:3px solid #C68E74;padding-inline-start:12px}
.ct-done{display:none;font-family:var(--sans);font-weight:200;font-size:clamp(32px,3.6vw,66px);line-height:1.2;letter-spacing:-.03em;text-align:center;padding:clamp(30px,5vw,90px) 0!important;outline:none}
body.lang-en .ct-done{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;letter-spacing:-.01em}
.ct-done small{display:block;font-family:var(--sans);font-weight:400;font-size:clamp(17px,1.3vw,22px);letter-spacing:0;margin-top:14px}
.cx-card.sent .cx-form{display:none}.cx-card.sent .ct-done{display:block}
@media(max-width:900px){.cx-form{grid-template-columns:1fr}.cx-photo{width:100%;opacity:.26;-webkit-mask-image:linear-gradient(to top,#000 20%,transparent 95%);mask-image:linear-gradient(to top,#000 20%,transparent 95%)}.cx-top{padding-bottom:150px!important}.cx-card{margin-top:-110px}.cx-btn{width:100%;justify-content:center}}
@media(prefers-reduced-motion:reduce){.cx-card,.cx-pen{animation:none}.cx-pen{clip-path:none}.cx-btn,.cx-btn svg,.ct-f{transition:none}}
</style>
"""


def install(g):
    T, ARROW, PEN, field, old = g["T"], g["ARROW"], g["_PEN_SVG"], g["_ct_field"], g["page_contact"]

    def page_contact_card(name="contact-v3.html"):
        src = old(name)[0]
        script = src[src.index("<script>"):]          # השליחה, הבדיקות והמלכודת: בדיוק כמו בעמוד הקודם
        # 28.12 (לירון, ליטוש סופי): שדה "תוכן הפנייה". נשלח בשם message לשיטס, למייל ולמערכת, והוא שדה חובה כמו השאר.
        need = "['name','org','phone','email','subject']"
        assert script.count(need) == 1
        script = script.replace(need, "['name','org','phone','email','subject','message']")
        pen = PEN % "cx-pen"
        form = (field("name", "שם מלא", "Full name", auto="name") + field("org", "שם הארגון", "Organization", auto="organization")
                + field("phone", "טלפון", "Phone", typ="tel", auto="tel") + field("email", "מייל", "Email", typ="email", auto="email")
                + field("subject", "נושא", "Subject", wide=True)
                + '<div class="ct-f ct-wide"><label for="ct-message" data-he="תוכן הפנייה" data-en="Your message">תוכן הפנייה</label>'
                  '<textarea id="ct-message" name="message" rows="4" required maxlength="1500"></textarea></div>'
                + '<div class="ct-hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>')
        return (CSS + """<div id="cx">
<section class="cx-top" id="top">
  <img class="cx-photo" src="photos/way-bg-2.jpg" alt="" width="948" height="1179" decoding="async">
  <div class="cx-head">
    <h1>""" + T("span", "יצירת קשר", "Contact") + """</h1>
    <p class="cx-note"><span data-he="בקשות לתמיכה ניתן להגיש רק באמצעות הקול הקורא, שייפתח במהלך חודש מרץ 2027." data-en="Requests for support can be submitted only through the call for proposals, which will open during March 2027.">בקשות לתמיכה ניתן להגיש רק באמצעות הקול הקורא, שייפתח במהלך חודש מרץ 2027.</span> <a href="call-v3.html"><span data-he="לקול הקורא" data-en="To the call for proposals">לקול הקורא</span>""" + ARROW + """</a></p>
    """ + pen + """
  </div>
</section>
<section class="cx-wrap" id="form">
  <div class="cx-card">
    <form class="cx-form" id="ct-form" novalidate>""" + form + """
      <p class="cx-priv">""" + T("span", "הפרטים ישמשו למענה לפנייתכם בלבד. אין חובה חוקית למסור אותם.", "Your details will be used only to answer your message. You are not legally required to provide them.") + """ <a href="privacy-v3.html">""" + T("span", "מדיניות הפרטיות", "Privacy policy") + """</a></p>
      <div class="cx-act"><button class="cx-btn" type="submit">""" + T("span", "שליחה", "Send") + ARROW + """</button>
      <p class="ct-msg" id="ct-msg" role="status" aria-live="polite"></p></div>
    </form>
    <p class="ct-done" id="ct-done" tabindex="-1">""" + T("span", "תודה, הפנייה התקבלה.", "Thank you, your message was received.") + T("small", "נחזור אליכם בהקדם.", "We will get back to you soon.") + """</p>
  </div>
</section>
</div>
""" + script, "יצירת קשר", "Contact", name)

    g["page_contact_card"] = page_contact_card
    if g["CONTACT_ENDPOINT"]:
        g["PAGES"]["contact-v3.html"] = page_contact_card
