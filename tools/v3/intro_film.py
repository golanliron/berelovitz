# סרטון הפתיחה של עמוד הבית (28.12.2026, לבקשת לירון): החתימה נכתבת, ברי, הסלוגן. 5 שניות.
# קול: מנסים לנגן עם קול; דפדפן שחוסם קול אוטומטי מקבל ניגון שקט וכפתור "הפעלה עם קול" שמתחיל מההתחלה.
# הכפתורים באנגלית בשתי השפות (לירון, 30.12).
# מוצג פעם אחת בכל ביקור (sessionStorage). כפתור דילוג, מקש או גלילה מדלגים; לחיצה בכל מקום אחר מפעילה קול אם הוא חסום. לא מוצג בקישור לאזור מסוים בעמוד (#...),
# ולא למי שביקש פחות תנועה. אם הסרטון לא מתחיל תוך 3.5 שניות, האתר נפתח בלעדיו.
# הקבצים: video/intro-sound-{wide,tall}-{he-bi,en}.mp4 (he-bi = עברית ומתחתיה הסלוגן באנגלית, לירון 30.12). מקור: C:/dev/berelovitz-logo-intro
_HTML = """<!--intro-film--><style>
#introFilm{position:fixed;inset:0;z-index:6000;background:#352D4A;cursor:pointer;transition:opacity .6s ease}
#introFilm.off{opacity:0;pointer-events:none}
#introFilm video{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}
#introFilm.fill video{object-fit:cover}
#introFilm div{position:absolute;bottom:max(24px,env(safe-area-inset-bottom));left:24px;display:flex;gap:12px;direction:ltr}
#introFilm button[hidden]{display:none}
#introFilm button.snd{background:#F3F0E8;color:#352D4A;font-weight:700}
#introFilm button{background:none;border:1px solid rgba(243,240,232,.55);border-radius:999px;color:#F3F0E8;font:500 16px/1 'Assistant',system-ui,sans-serif;padding:12px 22px;cursor:pointer}
#introFilm button:focus-visible{outline:3px solid #B79B67;outline-offset:3px}
</style><script>(function(){
var seen=false,en=false;
try{seen=sessionStorage.getItem("bffIntro")==="1"}catch(e){}
try{en=localStorage.getItem("bffLang")==="en"}catch(e){}
if(seen||location.hash.length>1||(window.matchMedia&&matchMedia("(prefers-reduced-motion:reduce)").matches))return;
var r=innerWidth/innerHeight,tall=r<1,box=document.createElement("div"),v=document.createElement("video"),b=document.createElement("button"),s=document.createElement("button"),bar=document.createElement("div"),done=false,t1,t2;
box.id="introFilm";box.dir=en?"ltr":"rtl";
if(tall?r<.64:(r>1.55&&r<2.05))box.className="fill";
v.playsInline=true;v.setAttribute("playsinline","");v.setAttribute("aria-hidden","true");v.preload="auto";
v.src="video/intro-sound-"+(tall?"tall":"wide")+"-"+(en?"en.mp4":"he-bi.mp4?2");
b.type="button";b.textContent="Skip";
s.type="button";s.className="snd";s.hidden=true;s.textContent="Play with sound";
bar.appendChild(b);bar.appendChild(s);box.appendChild(v);box.appendChild(bar);document.body.insertBefore(box,document.body.firstChild);
var evs=["keydown","wheel","touchmove"];
function mark(){try{sessionStorage.setItem("bffIntro","1")}catch(e){}}
function end(e){if(done||(e&&e.type==="keydown"&&/^(Tab|Shift|Enter| )$/.test(e.key)))return;done=true;mark();clearTimeout(t1);clearTimeout(t2);
evs.forEach(function(n){removeEventListener(n,end)});
box.classList.add("off");setTimeout(function(){v.pause();box.remove()},650)}
v.addEventListener("ended",end);v.addEventListener("error",end);
v.addEventListener("playing",function(){clearTimeout(t1)});
b.addEventListener("click",function(e){e.stopPropagation();end()});box.addEventListener("click",function(){s.hidden?end():loud()});evs.forEach(function(n){addEventListener(n,end,{passive:true})});
t1=setTimeout(function(){end()},3500);t2=setTimeout(end,9000);
function loud(){if(done)return;s.hidden=true;v.muted=false;v.currentTime=0;clearTimeout(t2);t2=setTimeout(end,9000);var q=v.play();if(q&&q.catch)q.catch(end)}
var p=v.play();if(p&&p.catch)p.catch(function(){if(done)return;v.muted=true;s.hidden=false;var q=v.play();if(q&&q.catch)q.catch(end)});
})();</script><!--/intro-film-->
"""

def add(doc):
    tag = '<body class="loading page-home">'
    assert doc.count(tag) == 1
    return doc.replace(tag, tag + "\n" + _HTML, 1)
