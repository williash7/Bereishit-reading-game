/* ===== התפריט הוא העיר עצמה =====
   המצלמה עולה מעל העיר, וכל דבר בתפריט הוא בניין אמיתי במקום שלו. גוררים כדי להזיז, נוגעים בבניין ונכנסים.
   בלי תלת־ממד נשאר התפריט המצויר. */
window.CMENU=(function(){
if(!window.THREE||!renderer||!window.SPOTS)return null;
var M=$('ov-menu'),W=M.querySelector('.wmap'),PI=Math.PI,B=document.body,T=0,applied=false,dv=null,pan={x:0,z:0},P=new THREE.Vector3(),L=new THREE.Vector3(),fresh=true,F0=55,near=60,far=190,wait=true,v=new THREE.Vector3();
var css=document.createElement('style');css.textContent=
'body.c3 #film{display:none!important}body.c3 #ov-menu{background:none!important;touch-action:none}body.c3 .wmap{background:none!important}body.c3 #wmPath,body.c3 .wmPlane{display:none}'+
'body.c3 .wp{left:0!important;top:0!important;animation:none!important;transition:opacity .35s;opacity:0}body.c3 .wp.in{opacity:1}body.c3 .wp.hid{visibility:hidden}body.c3 .wp img{display:none}'+
'body.c3 .wp span{margin:0;transform:translateY(62%);font-size:clamp(13px,min(4vw,4.1vh),20px);padding:2px 10px 3px}body.c3 .wp:active span{transform:translateY(62%) scale(1.12)}'+
'body.c3 .wp-play{left:50%!important;top:auto!important;bottom:max(22px,env(safe-area-inset-bottom,0px));width:auto!important;height:auto!important;transform:translateX(-50%)!important;opacity:1;z-index:60}body.c3 .wp-play span{transform:none;font-size:clamp(22px,min(8vw,8vh),40px);padding:5px 34px 8px}body.c3 .wp-play:active span{transform:scale(1.06)}'+
'@media(min-aspect-ratio:1/1){body.c3 .wp-play{left:auto!important;right:16px;transform:none!important}}'+
'body.c3 #menuParentBtn{right:10px!important;left:auto!important;top:max(12px,env(safe-area-inset-top,0px))!important;transform:none!important;z-index:60;min-height:44px!important}body.c3 #fsBtn{right:10px;top:max(64px,calc(env(safe-area-inset-top,0px) + 62px));background:#ffffffe0}body.c3.dive #fsBtn{opacity:0}body.c3 .wmTitle{left:12px!important;top:max(8px,env(safe-area-inset-top,0px))!important;transform:none!important;width:min(42vw,26vh,230px)!important;z-index:59}'+
'.wq{position:absolute;left:0;top:0;width:38px;height:38px;min-height:0;padding:0;margin:0;border:3px solid #17324a;border-radius:50%;background:#fffdf4;font-size:22px;line-height:1;display:none;align-items:center;justify-content:center;box-shadow:0 3px 0 #17324a;pointer-events:none}body.c3 .wq{display:flex}'+
'body.c3w #ov-menu{background:linear-gradient(#7fd0f2,#c9f0fb 45%,#a9dc7c 46%,#8fcf63)!important}body.c3w .wmap{background:none!important}body.c3w #wmPath,body.c3w .wp:not(.wp-play),body.c3w .wmPlane{display:none!important}'+
'body.c3.dive .wp,body.c3.dive .wq,body.c3.dive .wmTitle,body.c3.dive #menuParentBtn{opacity:0!important;transition:opacity .2s;pointer-events:none}';document.head.appendChild(css);
/* איפה כל דבר עומד: רדיוס, גובה */
var S=SPOTS.ST;function st(k){return function(){var s=S[k];return s.x<900?[s.x,s.z,s.r,s.m==='r_sign'?6:6.5]:null}}
var N={airb:st('trips'),letters:function(){return[7.5,5,3,6]},stages:st('stages'),city:st('bcity'),train:function(){return[0,36.5,2.6,5]},shop:function(){return[shopPos.x,shopPos.z,3,5]},games:st('games'),home:st('home'),pond:function(){return[-22,-31,5,2]},orch:function(){return[24,-29,4.4,5]},garden:function(){return[-4.75,29.4,1.6,1.5]},missions:st('missions'),coll:st('coll'),friend:st('friend'),story:st('story')},E={};
Object.keys(N).forEach(function(k){E[k]=M.querySelector('.wp-'+k)});var cb=E.city;
var Q=['catch','listen','nikud','memory','crane'].map(function(k){var b=document.createElement('span');b.className='wq';b.innerHTML=S[k].i;W.appendChild(b);return{k:k,b:b}});
INTERACTS.push({x:-4.4,z:29,r:2.4,label:'🌷 ▶',open:function(){SPOTS.fire('garden')}});
function shown(){return M.classList.contains('on')&&!intro&&!/splash|film/.test(B.className)}
function able(){return SPOTS.ready()&&window.modelsReady}
var t0=performance.now();
function on(){return shown()&&able()}
/* מצב התצוגה מתעדכן לפי מה שבאמת פתוח */
function sync(){var o=on(),w=shown()&&!able()&&performance.now()-t0<14000;B.classList.toggle('c3w',w);if(o===applied)return;applied=o;B.classList.toggle('c3',o);
 if(o){near=scene.fog.near;far=scene.fog.far;F0=camera.fov;scene.fog.near=900;scene.fog.far=1500;fresh=true;dv=null;pan.x=0;pan.z=0;T=0;try{$('vLoop').pause()}catch(e){}cb.dataset.act='bCity';cb.lastElementChild.textContent='בונים'}
 else{scene.fog.near=near;scene.fog.far=far;camera.fov=F0;camera.updateProjectionMatrix();B.classList.remove('dive');occluders.forEach(function(q){q.g.visible=!q.g.userData.off})}}
function view(){var A=innerWidth/innerHeight,t=Math.tan(50*PI/360),el=1.0,D=Math.max(25/(t*A),40*Math.sin(el)/t);D=Math.min(D,innerHeight/(2*t*6.4));return{D:D,el:el,t:t,A:A,hw:D*t*A,hh:D*t/Math.sin(el)}}
function cam(dt){T+=dt;var V=view(),k=Math.min(1,dt*(window.FAST?20:3.2));if(camera.fov!==50){camera.fov=50;camera.updateProjectionMatrix()}
 pan.x=Math.max(Math.min(-52+V.hw,0),Math.min(Math.max(86-V.hw,0),pan.x));pan.z=Math.max(Math.min(-50+V.hh*.8,0),Math.min(Math.max(50-V.hh*.8,0),pan.z));
 var tx,ty,tz,lx,ly,lz,oz=innerHeight>innerWidth?6:9;if(dv){tx=dv.x+(dv.a?dv.a[0]*15:0);ty=8;tz=dv.z+(dv.a?dv.a[1]*15:15);lx=dv.x;ly=2.6;lz=dv.z;k=Math.min(1,dt*(window.FAST?30:4.6))}else{tx=pan.x;ty=Math.sin(V.el)*V.D;tz=pan.z+oz+Math.cos(V.el)*V.D;lx=pan.x;ly=0;lz=pan.z+oz}
 if(fresh){fresh=false;if(!started){P.set(tx,ty*1.25,tz*1.2);L.set(lx,0,lz)}else{P.copy(camera.position);L.set(playerPos.x,2,playerPos.z)}}
 if(drag&&!dv)k=1;P.lerp(v.set(tx,ty,tz),k);L.lerp(v.set(lx,ly,lz),k);camera.position.copy(P);camera.lookAt(L);camera.updateMatrixWorld();if(window.sunFollow)sunFollow(Math.round(pan.x/12)*12,Math.round(pan.z/12)*12);
 occluders.forEach(function(q){q.g.visible=!q.g.userData.off});
 if(dv){B.classList.add('dive');dv.t+=dt;if(dv.t>(window.FAST?.02:.72)){var f=dv.f;dv=null;B.classList.remove('dive');f()}return}
 place()}
function pr(x,y,z){v.set(x,y,z).project(camera);return[(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]}
function place(){var rdy=T>(window.FAST?0:.55);Object.keys(N).forEach(function(k,i){var n=N[k](),b=E[k];if(!n){b.classList.add('hid');return}b.classList.remove('hid');var a=pr(n[0],0,n[1]+n[2]*.95),l=pr(n[0]-n[2],0,n[1]),r=pr(n[0]+n[2],0,n[1]),h=pr(n[0],n[3],n[1]),w=Math.max(54,r[0]-l[0]),H=Math.max(50,a[1]-h[1]);
  b.style.width=w+'px';b.style.height=H+'px';b.style.transform='translate('+(a[0]-w/2)+'px,'+(a[1]-H)+'px)';b.style.zIndex=11+Math.round((n[1]+40)/3);b.classList.toggle('in',rdy&&T>.55+i*.03)});
 Q.forEach(function(q){var s=S[q.k];if(s.x>900||!rdy){q.b.style.visibility='hidden';return}q.b.style.visibility='visible';var a=pr(s.x,q.k==='catch'?1.2:s.k==='crane'?1.4:2.6,s.z+s.r*.8);q.b.style.transform='translate('+(a[0]-19)+'px,'+(a[1]-19)+'px)';q.b.style.zIndex=10+Math.round((s.z+40)/3)})}
/* ---------- נגיעה וגרירה ---------- */
var drag=null,moved=0;
M.addEventListener('pointerdown',function(e){if(!on()||dv)return;drag={x:e.clientX,y:e.clientY,px:pan.x,pz:pan.z,m:0};moved=0});
addEventListener('pointermove',function(e){if(!drag||!on())return;var dx=e.clientX-drag.x,dy=e.clientY-drag.y;if(!drag.m&&Math.hypot(dx,dy)<9)return;drag.m=1;moved=1;var V=view(),q=2*V.hw/innerWidth;pan.x=drag.px-dx*q;pan.z=drag.pz-dy*q/Math.sin(V.el)});
addEventListener('pointerup',function(){drag=null;setTimeout(function(){moved=0},60)});addEventListener('pointercancel',function(){drag=null;moved=0});
function go(x,z,f){if(dv)return;chime([523,659,784]);var a=null;Object.keys(S).forEach(function(k){var s=S[k];if(s.x===x&&s.z===z)a=[s.fx,s.fz]});dv={x:x,z:z,t:0,f:f,a:a}}
M.addEventListener('click',function(e){if(!on())return;if(moved||dv){e.stopPropagation();e.preventDefault();return}
 var b=e.target.closest('button');if(b){var k=Object.keys(E).filter(function(q){return E[q]===b})[0];if(!k||b.__in){return}var n=N[k]();if(!n)return;e.stopPropagation();e.preventDefault();go(n[0],n[1],function(){b.__in=1;b.__go=1;b.click();b.__in=0;b.__go=0});return}
 tap(e)},true);
/* נגיעה בבניין עצמו, גם אם אין לו שלט */
var rc=new THREE.Raycaster();
function tap(e){rc.setFromCamera(new THREE.Vector2(e.clientX/innerWidth*2-1,1-e.clientY/innerHeight*2),camera);var b=null;function add(o,x,z,f){if(!o||!o.visible)return;var h=rc.intersectObject(o,true)[0];if(h&&(!b||h.distance<b.d))b={d:h.distance,x:x,z:z,f:f}}
 function btn(k){return function(){var q=E[k];q.__in=1;q.__go=1;q.click();q.__in=0;q.__go=0}}
 var BT={home:'home',stages:'stages',missions:'missions',games:'games',bcity:'city',coll:'coll',friend:'friend',story:'story',trips:'airb'},GA={catch:'gKatch',listen:'gListen',nikud:'gNikud',memory:'gMemory',crane:'gTrain'};
 Object.keys(S).forEach(function(k){var s=S[k];if(s.x<900)add(s.g,s.x,s.z,BT[k]?btn(BT[k]):function(){SPOTS.fire(GA[k])})});
 SPOTS.V.forEach(function(q){if(!q.hid)add(q.g,q.x,q.z,function(){SPOTS.fire('tripGo',q.id)})});
 houses.forEach(function(h){if(!h.g.userData.off)add(h.g,h.x,h.z,function(){BUILD.enter(h.kind)})});
 scene.children.forEach(function(g){var w=g.userData&&g.userData.what;if(w==='mikdash')add(g,0,-14,function(){BUILD.enter('mikdash')});else if(w==='cave')add(g,0,-37,function(){BUILD.enter('cave')});else if(w==='stall')add(g,shopPos.x,shopPos.z,btn('shop'));else if(w==='station')add(g,0,38,btn('train'));else if(w==='orchard')add(g,24,-29,btn('orch'))});
 if(b)go(b.x,b.z,b.f)}
setInterval(sync,120);var s0=showMenu;showMenu=function(){s0();sync()};
return{on:function(){if(on()!==applied)sync();return applied},cam:cam,go:go,pan:pan,view:view,state:function(){return{applied:applied,dv:!!dv,able:able()}}}})();
