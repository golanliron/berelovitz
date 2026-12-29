# -*- coding: utf-8 -*-
"""
הטופס של הקול הקורא בתוך האתר, חי מהמערכת (מסלולים ⟵ המסלול ⟵ "הטופס באתר").

call-v3.html שואל את המערכת בכל כניסה אילו טפסים פורסמו. פורסם ⟵ הכותרת מתחלפת והטופס מופיע בתחתית העמוד.
מושהה ⟵ כתוב שההגשה מושהית. נעצר או אין תשובה מהמערכת ⟵ העמוד נשאר כמו שהוא. לא צריך לבנות את האתר מחדש.
contact-v3.html מחליף רק את המשפט שאומר שהקול הקורא "ייפתח".
לבדיקה מקומית: window.BFF_CALLS_ORIGIN לפני הסקריפט.
"""
import admin_calls as AC

ORIGIN = "https://berelovitz-system.vercel.app"
_OPEN, _CLOSE = "<!--live-call-->", "<!--/live-call-->"

CSS = """<style>
#cl .cl-note.co-soft i{background:#B79B67}
.lc-apply{background:#F3F0E8;color:#352D4A;padding:clamp(40px,4.6vw,88px) var(--gutter)!important;scroll-margin-top:90px}
.lc-in{max-width:860px;margin:0 auto}
.lc-in h2{font-family:var(--serif);font-weight:300;font-size:var(--t-h2);line-height:1.12;margin:0 0 clamp(20px,2.4vw,40px);text-wrap:balance}
.lc-lang{display:none;font-family:var(--sans);font-size:var(--t-body);margin:0 0 24px}
body.lang-en .lc-lang{display:block}
.lc-priv{font-family:var(--sans);font-size:clamp(14px,1vw,16px);line-height:1.6;color:rgba(53,45,74,.75);margin:0 0 24px}
.lc-priv a{color:inherit;text-decoration:none;border-bottom:1px solid #B79B67;white-space:nowrap}
.lc-in iframe{display:block;width:100%;height:900px;border:0;background:transparent}
</style>
"""

JS = r"""<script>(function(){
var O=window.BFF_CALLS_ORIGIN||"__ORIGIN__",P="__PAGE__";if(!window.fetch)return;
function en(){return document.body.classList.contains("lang-en")}
function el(tag,cls){var e=document.createElement(tag);if(cls)e.className=cls;return e}
function tx(tag,he,e2,cls){var e=el(tag,cls);e.setAttribute("data-he",he);e.setAttribute("data-en",e2);e.textContent=en()?e2:he;return e}
function day(iso,loc){return new Date(iso).toLocaleDateString(loc,{timeZone:"Asia/Jerusalem",day:"numeric",month:"long",year:"numeric"})}
fetch(O+"/api/public/calls",{cache:"no-store"}).then(function(r){return r.ok?r.json():null}).then(function(d){
  var calls=((d&&d.calls)||[]).filter(function(c){return c&&c.name&&String(c.url).indexOf("/call/")>0});
  if(!calls.length)return;
  if(P==="contact"){
    var s=document.querySelector(".cx-note span[data-he]");if(!s)return;
    var he="בקשות לתמיכה ניתן להגיש רק באמצעות הקול הקורא.",e2="Requests for support can be submitted only through the call for proposals.";
    s.setAttribute("data-he",he);s.setAttribute("data-en",e2);s.textContent=en()?e2:he;return}
  var hero=document.querySelector("#cl .cl-hero"),root=document.getElementById("cl");if(!hero||!root)return;
  var old=hero.querySelectorAll(".co-item"),frames=[];
  if(!old.length)hero.textContent="";
  else{var k0=hero.querySelector(".cl-kicker");if(k0)k0.remove()}
  var many=calls.length+old.length>1,first=hero.firstChild;
  function put(n){hero.insertBefore(n,first)}
  var k=el("p","cl-kicker");
  k.appendChild(many?tx("span","קולות קוראים","Calls for proposals"):tx("span","קול קורא","Call for proposals"));put(k);
  calls.forEach(function(c,i){
    var it=el("div","co-item");it.appendChild(tx(i?"h2":"h1",c.name[0],c.name[1],"co-name"));
    if(c.description)it.appendChild(tx("p",c.description[0],c.description[1],"co-desc"));
    var row=el("div","co-row"),note=el("p","cl-note"+(c.paused?" co-soft":""));note.appendChild(el("i"));
    if(c.paused)note.appendChild(tx("span","ההגשה מושהית כרגע.","Submissions are currently paused."));
    else{
      var id="apply"+(i?"-"+(i+1):""),a=el("a","co-btn");a.href="#"+id;a.appendChild(tx("span","להגשת בקשה","Submit a request"));
      a.insertAdjacentHTML("beforeend",'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12l7 7 7-7"/></svg>');row.appendChild(a);
      note.appendChild(c.until?tx("span","הגשה עד "+day(c.until,"he-IL")+".","Submissions until "+day(c.until,"en-GB")+"."):tx("span","ההגשה פתוחה.","Submissions are open."));
      var sec=el("section","lc-apply"),w=el("div","lc-in"),f=el("iframe");sec.id=id;
      w.appendChild(many?tx("h2",c.name[0],c.name[1]):tx("h2","הגשת בקשה","Submit a request"));
      var l=el("p","lc-lang");l.textContent="The application form is in Hebrew.";w.appendChild(l);
      var pr=el("p","lc-priv");pr.appendChild(tx("span","הפרטים והמסמכים ישמשו לבחינת הבקשה ולליווי המענק. אין חובה חוקית למסור אותם.","The details and documents will be used to review the application and to follow up on the grant. You are not legally required to provide them."));
      pr.appendChild(document.createTextNode(" "));var pa=el("a");pa.href="privacy-v3.html";pa.appendChild(tx("span","מדיניות הפרטיות","Privacy policy"));pr.appendChild(pa);w.appendChild(pr);
      f.title=c.name[0];f.src=O+new URL(c.url).pathname+"?embed=1";w.appendChild(f);sec.appendChild(w);root.appendChild(sec);frames.push(f);
      a.addEventListener("click",function(e){e.preventDefault();sec.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth"})});
    }
    row.appendChild(note);it.appendChild(row);put(it)});
  window.addEventListener("message",function(e){
    if(e.origin!==O||!e.data)return;var f=frames.filter(function(x){return x.contentWindow===e.source})[0];if(!f)return;
    if(e.data.type==="bff-call-height"&&e.data.height>0)f.style.height=Math.min(Math.ceil(e.data.height),30000)+"px";
    if(e.data.type==="bff-call-scroll"&&isFinite(e.data.top))window.scrollTo({top:Math.max(0,f.getBoundingClientRect().top+window.scrollY+Number(e.data.top)-innerHeight/3)})});
}).catch(function(){})})();</script>
"""


def apply(name, html):
    if _OPEN in html:
        a = html.index(_OPEN)
        html = html[:a] + html[html.index(_CLOSE, a) + len(_CLOSE) + 1:]
    page = {"call-v3.html": "call", "contact-v3.html": "contact"}.get(name)
    if not page:
        return html
    style = AC.CSS + CSS if page == "call" else ""
    i = html.rindex("</body>")
    return html[:i] + _OPEN + style + JS.replace("__ORIGIN__", ORIGIN).replace("__PAGE__", page) + _CLOSE + "\n" + html[i:]
