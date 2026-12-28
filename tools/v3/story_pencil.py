# -*- coding: utf-8 -*-
"""28.12 (לירון: "הייתה לנו אנימציה של עיפרון שמצייר את ברי, אולי נשים שם באתר"): באזור הסיפור בעמוד הבית
עיפרון משרטט את ברי, ואז הצבע נפרש והאיור המלא מתגלה. פעם אחת, כשמגיעים לאזור. מקור הרעיון: סוף המצגת year-end-2026.
הסקיצה: beri-sketch.webp (נגזרה מהאיור עצמו, אותו גודל). אם האיור יוחלף באדמין, או בלי סקריפט / עם "פחות תנועה": האיור מוצג רגיל."""

ADD = """<style>
.story-photo.pd{position:relative}
.story-photo.pd .pd-color{position:absolute;inset:0;z-index:2;mix-blend-mode:multiply;-webkit-mask:radial-gradient(circle,#000 55%,transparent 72%) center/0% 0% no-repeat;mask:radial-gradient(circle,#000 55%,transparent 72%) center/0% 0% no-repeat}
.story-photo.pd .pd-sk{position:absolute;inset:0;z-index:1;-webkit-mask:linear-gradient(to bottom,#000 88%,transparent) top/100% 0% no-repeat;mask:linear-gradient(to bottom,#000 88%,transparent) top/100% 0% no-repeat}
.pd-pen{position:absolute;z-index:3;width:clamp(84px,9vw,150px);height:auto;left:30%;top:5%;opacity:0;transform-origin:0 50%;transform:rotate(-38deg);pointer-events:none;direction:ltr}
.pd-go .pd-sk{animation:pd-sk 3.4s linear .2s forwards,pd-out 1s ease 4s forwards}
.pd-go .pd-pen{animation:pd-pen 3.4s linear .2s forwards}
.pd-go .pd-color{animation:pd-col 1.8s cubic-bezier(.3,.1,.2,1) 3.4s forwards}
@keyframes pd-sk{from{-webkit-mask-size:100% 0%;mask-size:100% 0%}to{-webkit-mask-size:100% 114%;mask-size:100% 114%}}
@keyframes pd-out{to{opacity:0}}
@keyframes pd-col{to{-webkit-mask-size:260% 260%;mask-size:260% 260%}}
@keyframes pd-pen{0%{left:36%;top:3%;opacity:0}4%{opacity:1}12%{left:72%;top:13%}24%{left:26%;top:25%}36%{left:80%;top:37%}48%{left:20%;top:49%}60%{left:78%;top:61%}72%{left:24%;top:73%}84%{left:70%;top:85%}95%{left:42%;top:96%;opacity:1}100%{left:48%;top:101%;opacity:0}}
</style>
<script>(function(){
var f=document.querySelector('.story-photo'),im=f&&f.querySelector('img');
if(!im||!/beri-memorial-illustration/.test(im.getAttribute('src'))||!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var sk=new Image();sk.alt='';
sk.onload=function(){
 if(!im.complete){im.addEventListener('load',sk.onload,{once:true});return}
 if(!im.naturalWidth||f.getBoundingClientRect().bottom<0)return;
 var c=document.createElement('div'),s=document.createElement('div');c.className='pd-color';s.className='pd-sk';s.setAttribute('aria-hidden','true');
 f.style.height=f.offsetHeight+'px';f.insertBefore(c,im);c.appendChild(im);s.appendChild(sk);f.appendChild(s);
 f.insertAdjacentHTML('beforeend','<svg class="pd-pen" viewBox="0 0 120 24" aria-hidden="true"><path d="M0,12 L16,6 L16,18 Z" fill="#F3F0E8" stroke="#B79B67" stroke-width=".6"/><path d="M0,12 L6,9.7 L6,14.3 Z" fill="#352D4A"/><rect x="16" y="6" width="82" height="12" fill="#B79B67"/><rect x="98" y="5" width="8" height="14" fill="#AAB19A"/><rect x="106" y="5" width="12" height="14" rx="3" fill="#C68E74"/></svg>');
 f.classList.add('pd');
 c.addEventListener('animationend',function(){f.insertBefore(im,c);[].slice.call(f.querySelectorAll('.pd-color,.pd-sk,.pd-pen')).forEach(function(e){e.remove()});f.classList.remove('pd','pd-go');f.style.height=''});
 new IntersectionObserver(function(es,o){if(es[0].isIntersecting){o.disconnect();f.classList.add('pd-go')}},{threshold:.35}).observe(f)};
new IntersectionObserver(function(es,o){if(es[0].isIntersecting){o.disconnect();sk.src='beri-sketch.webp'}},{rootMargin:'1200px'}).observe(f);
})();</script>
"""


def add(html):
    assert html.count('<figure class="story-photo">') == 1
    i = html.rindex("</body>")
    return html[:i] + ADD + html[i:]
