# סרטון הפתיחה של עמוד הבית (28.12.2026, לבקשת לירון): החתימה נכתבת, ברי, הסלוגן. 5 שניות, בלי קול.
# מוצג פעם אחת בכל ביקור (sessionStorage). לחיצה, מקש או גלילה מדלגים. לא מוצג בקישור לאזור מסוים בעמוד (#...),
# ולא למי שביקש פחות תנועה. אם הסרטון לא מתחיל תוך 2.5 שניות, האתר נפתח בלעדיו.
# הקבצים: video/intro-{wide,tall}-{he,en}.mp4. מקור: C:/dev/berelovitz-logo-intro
_HTML = """<!--intro-film--><style>
#introFilm{position:fixed;inset:0;z-index:6000;background:#352D4A;cursor:pointer;transition:opacity .6s ease}
#introFilm.off{opacity:0;pointer-events:none}
#introFilm video{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}
#introFilm.fill video{object-fit:cover}
#introFilm button{position:absolute;bottom:max(24px,env(safe-area-inset-bottom));left:24px;background:none;border:1px solid rgba(243,240,232,.55);border-radius:999px;color:#F3F0E8;font:500 16px/1 'Assistant',system-ui,sans-serif;padding:12px 22px;cursor:pointer}
#introFilm button:focus-visible{outline:3px solid #B79B67;outline-offset:3px}
</style><script>(function(){
var seen=false,en=false;
try{seen=sessionStorage.getItem("bffIntro")==="1"}catch(e){}
try{en=localStorage.getItem("bffLang")==="en"}catch(e){}
if(seen||location.hash.length>1||(window.matchMedia&&matchMedia("(prefers-reduced-motion:reduce)").matches))return;
var r=innerWidth/innerHeight,tall=r<1,box=document.createElement("div"),v=document.createElement("video"),b=document.createElement("button"),done=false,t1,t2;
box.id="introFilm";box.dir=en?"ltr":"rtl";
if(tall?r<.64:(r>1.55&&r<2.05))box.className="fill";
v.muted=true;v.defaultMuted=true;v.playsInline=true;v.setAttribute("muted","");v.setAttribute("playsinline","");v.setAttribute("aria-hidden","true");v.preload="auto";
v.src="video/intro-"+(tall?"tall":"wide")+"-"+(en?"en":"he")+".mp4";
b.type="button";b.textContent=en?"Skip":"דילוג";
box.appendChild(v);box.appendChild(b);document.body.insertBefore(box,document.body.firstChild);
var evs=["keydown","wheel","touchmove"];
function mark(){try{sessionStorage.setItem("bffIntro","1")}catch(e){}}
function end(){if(done)return;done=true;mark();clearTimeout(t1);clearTimeout(t2);
evs.forEach(function(n){removeEventListener(n,end)});
box.classList.add("off");setTimeout(function(){v.pause();box.remove()},650)}
v.addEventListener("ended",end);v.addEventListener("error",end);
v.addEventListener("playing",function(){clearTimeout(t1)});
box.addEventListener("click",end);evs.forEach(function(n){addEventListener(n,end,{passive:true})});
t1=setTimeout(end,2500);t2=setTimeout(end,9000);
var p=v.play();if(p&&p.catch)p.catch(end);
})();</script><!--/intro-film-->
"""

def add(doc):
    tag = '<body class="loading page-home">'
    assert doc.count(tag) == 1
    return doc.replace(tag, tag + "\n" + _HTML, 1)
