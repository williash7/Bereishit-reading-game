/* ===== תחנות מוחשיות, שדה המסעות והנסיעה ברכבת =====
   לכל משחק יש דבר אמיתי בעיר: עגלת בלונים, גרמופון, לוח קלפים, מטרה ועגורן.
   מעבר לגשר מחכים כלי התחבורה של המסעות, והרכבת עוצרת בתחנה ולוקחת לסיור.
   מודלים: assets/rides.dat (מקור: tools/rides.py) */
window.SPOTS=(function(){
if(!window.THREE||!renderer)return null;
var T=0,PI=Math.PI,ready=false,q0=new THREE.Vector3();
function std(c,o){return new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.5},o||{}))}
/* ---------- תחנות המשחק ---------- */
/* p: מקומות אפשריים. אם הילד העמיד שם בית, התחנה עוברת למקום הפנוי הבא */
var ST={
 catch:{m:'r_bcart',i:'🎈',r:2.7,p:[[-8.5,24],[-11,31],[28,15],[33,11],[-35,-6],[20,-20]],open:function(){GAMES.catch()},keys:/^catch/},
 listen:{m:'r_gram',i:'👂',r:3,p:[[29,15],[33,11],[20,-20],[-28,-6],[35,-6],[-11,31]],open:function(){openListen()},keys:/^listen/},
 nikud:{m:'r_easel',i:'🎯',r:2.8,p:[[-18.5,3.6],[-20,9],[-28,-6],[20,-20],[-15,-21],[30,20]],open:function(){openNikud()},keys:/^(nikud|point)/},
 memory:{m:'r_rack',i:'🧠',r:3.4,p:[[-16,-21.5],[20,-20],[28,-5],[-15,-21],[20,-20],[-28,-6]],open:function(){GAMES.memory()},keys:/^memory/},
 crane:{m:'r_crane',i:'🚃',r:2.7,p:[[-11.5,33],[10,35],[-20,31],[20,31]],open:function(){words()?GAMES.train():speak('נִלְמַד עוֹד קְצָת, וְאָז נִבְנֶה כָּאן מִלִּים!')},keys:/^(train|sent)/}};
function words(){return stageWords(gate).filter(function(w){return w.s.length>1}).length>1}
Object.keys(ST).forEach(function(k){var s=ST[k];s.k=k;s.g=new THREE.Group();s.g.visible=false;scene.add(s.g);s.x=s.z=999;
 collide(999,999,-9);s.c=colliders[colliders.length-1];s.o={g:s.g,x:999,z:999,r:-9};occluders.push(s.o);
 s.it={x:999,z:999,r:3.6,label:s.i+' ▶',open:s.open};INTERACTS.push(s.it)});
/* שתי התחנות הישנות בלי מבנה כבר לא נחוצות */
INTERACTS.forEach(function(t){if(/^(👂|🎯) ▶$/.test(t.label)&&!Object.keys(ST).some(function(k){return ST[k].it===t}))t.x=t.z=999});
function free(x,z,me){return houses.every(function(h){return h.g.userData.off||Math.hypot(h.x-x,h.z-z)>6.7})&&Object.keys(ST).every(function(k){var s=ST[k];return s===me||Math.hypot(s.x-x,s.z-z)>8})&&
 !decor().some(function(d){return Math.hypot(d.x-x,d.z-z)<me.r+1.6})}
/* כל המקומות הקבועים תפוסים: מחפשים מקום פנוי בכל העיר, הקרוב ביותר למקום הרגיל */
function anywhere(s){var b=null,bd=1e9;for(var x=-36;x<=36;x+=2)for(var z=-32;z<=34;z+=2){var d=Math.hypot(x-s.p[0][0],z-s.p[0][1]);if(d>=bd||Math.hypot(x,z)>37||Math.hypot(x,z)<14||Math.abs(x)<5.5+s.r||Math.abs(z)<3+s.r||!free(x,z,s)||!colliders.every(function(c){return c===s.c||Math.hypot(c.x-x,c.z-z)>c.r+s.r+.8}))continue;b=[x,z];bd=d}return b}
function decor(){return window.BUILD&&BUILD.state?BUILD.state().S.city||[]:[]}
function layout(){Object.keys(ST).forEach(function(k){var s=ST[k];if(s.x<900&&free(s.x,s.z,s))return;
  var p=s.p.filter(function(p){return free(p[0],p[1],s)})[0]||anywhere(s);if(!p){s.x=s.z=s.mx=s.mz=s.it.x=999;s.g.position.x=999;s.c.r=s.o.r=-9;return}var d=Math.hypot(p[0],p[1]-6)||1;
  s.x=p[0];s.z=p[1];s.g.position.set(p[0],0,p[1]);s.fx=-p[0]/d;s.fz=(6-p[1])/d;if(k==='crane'){s.fx=p[0]<0?.86:-.86;s.fz=-.5}s.g.rotation.y=Math.atan2(s.fx,s.fz);
  s.c.x=s.o.x=p[0];s.c.z=s.o.z=p[1];s.c.r=s.r;s.o.r=s.r;s.it.x=s.mx=p[0]+s.fx*(s.r+1.9);s.it.z=s.mz=p[1]+s.fz*(s.r+1.9)});
 V.forEach(function(v){if(!v.hid&&freeV(v.x,v.z,v,v.a))return;var A0=v.A0==null?(v.A0=v.a):v.A0;for(var k=0;k<=45;k++)for(var q=1;q>=-1;q-=2){var a=A0+q*k*4,t=a*PI/180;if(freeV(Math.cos(t)*v.R,Math.sin(t)*v.R,v,a)){v.hid=0;setV(v,a);return}}v.hid=1});
 fix()}
/* המשימות מצביעות אל התחנות האמיתיות */
function fix(){MISSIONS.forEach(function(m){if(m.type==='find'||m.type==='collect')return;for(var k in ST)if(ST[k].keys.test(m.key)&&ST[k].x<900){if(m.x!==ST[k].mx||m.z!==ST[k].mz){m.x=ST[k].mx;m.z=ST[k].mz}return}
  if(m.key==='trip'&&window.TRIPS){var v=by(m.tr||(m.tr=TRIPS.forStage(gate)));if(v){m.x=v.mx;m.z=v.mz;m.short=v.i}}})}
/* ---------- שדה המסעות ---------- */
var V=[
 {id:'sea',m:'r_ship',i:'⛵',a:0,R:78,r:11.6,s:1.15,sx:0,sz:4.6,seat:[[-1.5,1.85,.35],[1.75,1.85,-.35]],k:.66,sit:0},
 {id:'moon',m:'r_rocket',i:'🚀',a:-16,R:69,r:3,s:1,k:.6,seat:null},
 {id:'kotel',m:'r_balloon',i:'🎈',a:16,R:69,r:2.6,s:1.05,k:.56,seat:[[-.42,.8,.3],[.45,.8,-.2]],sit:0},
 {id:'snow',m:'r_mount',i:'🏔️',a:-34,R:70.5,r:5.2,s:1,k:.72,hop:[[-1.5,.95,2.2],[1.1,2.55,1.8],[-.9,4.25,1],[.7,6.05,.1],[.75,9.5,-1.75]]},
 {id:'monkey',m:'r_jung',i:'🌴',a:33,R:69.5,r:3.4,s:1,k:.72,hop:[[-1.6,1,1.7],[1.4,2.6,1.4],[-1.3,4.3,.9],[1.1,6.1,.5],[0,9.6,-1]]},
 {id:'lion',m:'r_plane',i:'✈️',a:24.5,R:53.4,r:3.7,s:.92,k:.56,seat:[[-.35,2.25,0],[-1.6,2.6,0]],sit:1},
 {id:'camel',m:'r_jeep',i:'🚙',a:-24.5,R:53.4,r:3.2,s:.95,k:.6,seat:[[-.55,1.25,.6],[-.55,1.25,-.6]],sit:1}];
function by(id){return V.filter(function(v){return v.id===id})[0]}
/* יש מקום לכלי תחבורה: לא על דבר שהילד בנה, לא על גשר, לא על גבעה ולא על כלי אחר */
var HILL=[[-95,-40,24],[116,-40,28],[-80,55,21],[104,78,25],[0,-115,31]];
function freeV(x,z,v,a){var f=v.R<61?1:-1,t=a*PI/180,d=v.id==='sea'?11.9:v.r+2,mx=Math.cos(t)*(v.R+f*d),mz=Math.sin(t)*(v.R+f*d);if(v.R<61&&Math.abs(z)<v.r+4.5)return false;
 return !decor().some(function(o){return Math.hypot(o.x-x,o.z-z)<v.r+1.6||Math.hypot(o.x-mx,o.z-mz)<2})&&!houses.some(function(h){return!h.g.userData.off&&(Math.hypot(h.x-x,h.z-z)<v.r+4.4||Math.hypot(h.x-mx,h.z-mz)<5)})&&HILL.every(function(h){return Math.hypot(h[0]-x,h[1]-z)>h[2]+v.r*.8})&&V.every(function(w){return w===v||w.hid||w.x==null||Math.hypot(w.x-x,w.z-z)>w.r+v.r+1})}
function setV(v,deg){v.a=deg;var a=deg*PI/180,out=v.R<61,d=(out?1:-1)*(v.id==='sea'?11.9:v.r+2);v.x=Math.cos(a)*v.R;v.z=Math.sin(a)*v.R;v.ry=out?Math.atan2(v.x,v.z):Math.atan2(-v.x,-v.z);v.g.position.set(v.x,0,v.z);v.g.rotation.y=v.ry;v.mx=Math.cos(a)*(v.R+d);v.mz=Math.sin(a)*(v.R+d);v.c.x=v.x;v.c.z=v.z;v.it.x=v.mx;v.it.z=v.mz;if(v.o){v.o.x=v.x;v.o.z=v.z}}
V.forEach(function(v){var a=v.a*PI/180,out=v.R<61;v.x=Math.cos(a)*v.R;v.z=Math.sin(a)*v.R;v.ry=out?Math.atan2(v.x,v.z):Math.atan2(-v.x,-v.z);
 v.g=new THREE.Group();v.g.position.set(v.x,0,v.z);v.g.rotation.y=v.ry;v.g.visible=false;scene.add(v.g);v.b=new THREE.Group();v.b.scale.setScalar(v.s);v.g.add(v.b);
 var d=(out?1:-1)*(v.id==='sea'?11.9:v.r+2);v.mx=Math.cos(a)*(v.R+d);v.mz=Math.sin(a)*(v.R+d);
 if(v.id==='sea')v.b.position.set(0,.05,4.6);
 collide(v.x,v.z,v.r);v.c=colliders[colliders.length-1];if(v.id!=='sea'){v.o={g:v.g,x:v.x,z:v.z,r:v.r+.6};occluders.push(v.o)}
 v.it={x:v.mx,z:v.mz,r:4,label:v.i+' ▶',open:function(){TRIPS.go(v.id)}};INTERACTS.push(v.it)});
var sign=new THREE.Group();sign.position.set(58,0,-5.6);sign.visible=false;scene.add(sign);collide(58,-5.6,1);
function put(g,n,s,x,y,z){var m=MD.mesh(n,s);if(x!=null)m.position.set(x,y,z);g.add(m);return m}
function load(){MD.load('assets/rides.dat').then(function(){ready=true;
 var A=ST;put(A.catch.g,'r_bcart',1.05);put(A.listen.g,'r_gram',.95);put(A.nikud.g,'r_easel',1);put(A.memory.g,'r_rack',.98);put(A.crane.g,'r_crane',.95);
 /* בלונים קשורים לעגלה, על כל אחד אות */
 A.catch.b=[0xff5d5d,0xffc62e,0x4fb5f5,0x67cb6a,0xb07bf0,0xff8fb0].map(function(c,i){var b=new THREE.Group(),m=new THREE.Mesh(MD.G.r_ball,new THREE.MeshStandardMaterial({color:c,vertexColors:true,roughness:.25}));m.castShadow=true;b.add(m);b.scale.setScalar(.92);
  b.userData.p=[[-2.6,7.2,.4],[2.7,7,.3],[-1.35,8.6,-.5],[1.3,8.4,.1],[0,7.6,.9],[0,9.7,-.5]][i];b.position.fromArray(b.userData.p);A.catch.g.add(b);return b});
 /* תקליט שמסתובב ותווים שעולים */
 A.listen.n=['🎵','🎶','🎵'].map(function(e,i){var p=makePic(e);p.scale.setScalar(1.5);p.userData.ph=i/3;A.listen.g.add(p);return p});
 /* שישה קלפים שמתהפכים */
 A.memory.n=[];for(var i=0;i<6;i++){var c=new THREE.Group();c.position.set(-2+(i%3)*2,i<3?4.55:2.2,.55);A.memory.g.add(c);var bk=new THREE.Mesh(new THREE.BoxGeometry(1.6,2,.14),[0,1,2,3,4,5].map(function(f){return std(f===4?0xfffaf0:f===5?0x3f7fd0:0xffd75e)}));bk.castShadow=true;c.add(bk);
  var s=new THREE.Mesh(new THREE.CircleGeometry(.45,5),std(0xffd75e));s.position.z=-.08;s.rotation.y=PI;c.add(s);c.rotation.y=PI;A.memory.n.push(c)}
 A.crane.n=new THREE.Group();A.crane.g.add(A.crane.n);var rope=new THREE.Mesh(new THREE.CylinderGeometry(.04,.04,1,6),std(0x3a4560));rope.name='rope';A.crane.n.add(rope);
 V.forEach(function(v){put(v.b,v.m,1);if(v.id==='sea')put(v.g,'r_lake',1);else if(v.id==='lion'||v.id==='moon'||v.id==='kotel'||v.id==='camel')put(v.g,'r_pad',v.R<61?.8:.98);
  if(v.id==='lion'){v.pr=put(v.b,'r_prop',1,2.75,2.15,0)}
  if(v.id==='moon'){v.fl=new THREE.Mesh(new THREE.ConeGeometry(.7,2.8,18),new THREE.MeshBasicMaterial({color:0xffa31a,transparent:true,opacity:.95}));v.fl.rotation.x=PI;v.fl.position.y=-.8;v.fl.visible=false;v.b.add(v.fl)}});
 put(sign,'r_sign',1.15);sign.rotation.y=-PI/2;
 /* קרון סיור פתוח במקום הקרון השני */
 (function wagon(){if(!window.modelsReady){setTimeout(wagon,300);return}var c=trainCars[1];c.children.slice().forEach(function(m){if(m.isMesh)c.remove(m)});c.add(MD.mesh('r_open',1))})();
 letters();layout();show()}).catch(function(e){try{console.error('rides',e&&e.stack||e)}catch(_){}})}
/* האותיות על התחנות: רק מה שכבר נלמד */
var lk='';function letters(){var L=stageLetters(gate),k=L.join('')+gate;if(k===lk||!ready)return;lk=k;function pickL(i){return L[(i*7+gate)%L.length]}
 function on(g,t,c,s,x,y,z){var o=g.getObjectByName('lt');if(o)g.remove(o);var l=makeLetter3D(t,c,s,false);l.name='lt';l.position.set(x,y,z);g.add(l)}
 ST.catch.b.forEach(function(b,i){on(b,pickL(i),0xffffff,1.15,0,.05,1.02)});
 ST.memory.n.forEach(function(c,i){on(c,pickL([0,1,2,1,2,0][i]),0x17324a,1.3,0,0,.1)});
 var n=ST.crane.n,b=n.getObjectByName('bx');if(!b){b=new THREE.Mesh(new THREE.BoxGeometry(1.7,1.7,1.7),std(0xff8a4d));b.name='bx';b.castShadow=true;n.add(b)}on(n,pickL(3),0xffffff,1.5,-3.9,0,.9)}
function show(){var on=ready&&started&&!intro;Object.keys(ST).forEach(function(k){var g=ST[k].g;g.userData.off=!on;if(!on)g.visible=false;else if(!g.visible&&!ST[k].vis)g.visible=true;ST[k].vis=on});
 V.forEach(function(v){var o=v.g.userData;o.off=!on||v.hid;if(o.off)v.g.visible=false;else if(o.was!==1)v.g.visible=true;o.was=o.off?0:1;v.c.r=on&&!v.hid?v.r:-9;v.it.x=on&&!v.hid?v.mx:999});sign.visible=on}
/* ---------- חיים בתחנות ---------- */
var chk=0,puffs=[];
function live(dt){chk-=dt;if(chk<0){chk=.5;if(ready){show();if(started){if(!(window.BUILD&&BUILD.state().mode))layout();letters()}}trainNear()}
 if(!ready)return;var A=ST,far=function(s){return Math.hypot(s.x-playerPos.x,s.z-playerPos.z)>48};
 if(!far(A.catch))A.catch.b.forEach(function(b,i){var p=b.userData.p;b.position.set(p[0]+Math.sin(T*.8+i*2)*.22,p[1]+Math.sin(T*1.3+i)*.2,p[2]);b.rotation.z=Math.sin(T*.8+i*2)*.09});
 if(!far(A.listen))A.listen.n.forEach(function(p){var k=(T*.28+p.userData.ph)%1;p.position.set(-1.6-k*1.6+Math.sin(k*9)*.4,5.2+k*3.4,2.2+k*1.2);p.material.opacity=k<.15?k/.15:1-Math.max(0,k-.6)/.4;p.scale.setScalar(1+k*.8)});
 if(!far(A.memory))A.memory.n.forEach(function(c,i){var w=(T*.5+i*.37)%3.2,k=Math.max(0,Math.min(1,w<1.6?(w-.2)*2.2:(3.1-w)*2.2));k=k*k*(3-2*k);c.rotation.y=PI*(1-k);c.position.z=.6+Math.sin(k*PI)*.7});
 if(!far(A.crane)){var n=A.crane.n,h=3.1+Math.sin(T*.55)*1.3,b=n.getObjectByName('bx'),r=n.getObjectByName('rope'),l=n.getObjectByName('lt');if(b){b.position.set(-3.9,h,0);r.scale.y=5.9-h;r.position.set(-3.9,(5.9+h)/2,0);l.position.set(-3.9,h,.88)}}
 V.forEach(function(v){if(v.go)return;if(v.id==='sea'){v.b.rotation.x=Math.sin(T*1.1)*.06;v.b.position.y=.05+Math.sin(T*1.4)*.08}else if(v.id==='kotel')v.b.rotation.z=Math.sin(T*.9)*.03;if(v.pr)v.pr.rotation.x+=dt*1.2});
 for(var i=puffs.length-1;i>=0;i--){var p=puffs[i];p.t+=dt;var k=p.t/p.d;if(k>=1){scene.remove(p.m);p.m.visible=false;bin.push(p.m);puffs.splice(i,1);continue}p.m.position.x+=p.v[0]*dt;p.m.position.y+=p.v[1]*dt;p.m.position.z+=p.v[2]*dt;p.m.scale.setScalar(p.s*(.5+k*1.4));p.m.material.opacity=.85*(1-k)}}
var bin=[],PG=new THREE.SphereGeometry(1,12,10);
function puff(x,y,z,s,v,d){var m=bin.pop();if(!m){if(puffs.length>36)return;m=new THREE.Mesh(PG,new THREE.MeshStandardMaterial({color:0xffffff,emissive:0x777777,transparent:true,roughness:1,depthWrite:false}))}m.visible=true;m.position.set(x,y,z);scene.add(m);puffs.push({m:m,s:s,v:v||[0,1,0],t:0,d:d||1.3})}
/* ---------- סצנות: המצלמה והילדים בידי הסרט ---------- */
var C=null,x=document.createElement('button');x.id='cineX';x.textContent='✕';x.setAttribute('aria-label','יציאה');document.body.appendChild(x);
var fl=document.createElement('div');fl.id='cineF';document.body.appendChild(fl);
var css=document.createElement('style');css.textContent='body.cine #hud,body.cine #joy,body.cine #jumpBtn,body.cine #hammer,body.cine #prompt,body.cine #homeBtn,body.cine #info{display:none!important}#cineX{position:fixed;z-index:58;display:none;top:max(12px,env(safe-area-inset-top,0px));left:12px;width:64px;height:64px;min-height:0;padding:0;border-radius:22px;border:3px solid #17324a;background:#ffd75e;box-shadow:0 5px 0 #17324a;font-size:30px;font-weight:900;color:#17324a}body.cine #cineX{display:block}#cineF{position:fixed;inset:0;background:#fff;opacity:0;pointer-events:none;z-index:57;transition:opacity .35s}#cineF.on{opacity:1}';document.head.appendChild(css);
x.addEventListener('click',function(){if(C&&C.quit)C.quit()});
function sit(g,on){var u=g.userData;if(!u.legL)return;u.legL.rotation.x=u.legR.rotation.x=on?-1.45:0;u.armL.rotation.x=u.armR.rotation.x=on?-.55:0;g.rotation.x=g.rotation.z=0}
function begin(o){C=o;C.L=[];C.t=0;C.fs=friend?friend.scale.x:1;walkTarget=null;autoWalk=false;walkW=0;marker.visible=false;document.body.classList.add('cine');window.CINE=tick;occluders.forEach(function(o){o.g.visible=!o.g.userData.off});$('bubbleWrap').style.display='none'}
function over(){document.body.classList.remove('cine');window.CINE=null;C=null;fl.classList.remove('on');player.scale.setScalar(1);if(friend){friend.scale.setScalar(1);friend.visible=true}player.visible=true;[player,friend].forEach(function(g){if(g&&g.userData.legL)sit(g,false)});camera.up.set(0,1,0)}
function step(d,f,end){C.L.push({d:d,f:f,e:end})}
function tick(dt){var c=C;if(!c)return;c.t+=dt;if(c.every)c.every(dt);var s=c.L[0];if(s&&C===c){s.t=(s.t||0)+(window.FAST?dt*4:dt);var k=Math.min(1,s.t/s.d);s.f&&s.f(k,dt);if(k>=1){c.L.shift();s.e&&s.e()}}
 if(C===c&&c.cam)c.cam(dt);if(window.sunFollow&&C===c&&c.sun)sunFollow(c.sun.x,c.sun.z)}
function ease(k){return k*k*(3-2*k)}
/* קפיצה בקשת מנקודה לנקודה */
function hop(g,a,b,k,h){g.position.lerpVectors(a,b,k);g.position.y+=Math.sin(k*PI)*(h||1.6)}
function face(g,a,b){if(Math.hypot(b.x-a.x,b.z-a.z)>.1)g.rotation.y=Math.atan2(b.x-a.x,b.z-a.z)}
/* ---------- עולים על כלי התחבורה, ואז המסע נפתח ---------- */
function board(v,go){var tall=innerWidth<innerHeight,G=v.g,B=v.b,st=new THREE.Vector3(v.mx,0,v.mz),kid=[player,friend],from=[],k=v.k*v.s;
 v.go=1;flash(function(){begin({quit:function(){end(false)},sun:{x:v.x,z:v.z}});
 playerPos.set(v.mx,0,v.mz);var tx=-Math.sin(Math.atan2(v.z,v.x)),tz=Math.cos(Math.atan2(v.z,v.x));friendPos.set(v.mx+tx*2.4,0,v.mz+tz*2.4);player.position.copy(playerPos);friend.position.copy(friendPos);
 kid.forEach(function(g){g.rotation.x=g.rotation.z=0;face(g,g.position,G.position)});from=[player.position.clone(),friend.position.clone()];
 var f=v.R<61?1:-1,c0=new THREE.Vector3(v.x,0,v.z),dir=c0.clone().normalize().multiplyScalar(f),side=new THREE.Vector3(-dir.z,0,dir.x),H=v.hop||v.id==='moon'||v.id==='kotel'?1:0,D=(v.id==='sea'?21:H?17:12.5)*(tall?1.28:1),cp=c0.clone().addScaledVector(dir,D).addScaledVector(side,(v.id==='sea'?3:v.id==='moon'?-D*.42:D*.42));cp.y=(H?6.5:6)*(tall?1.12:1);
 var lk=new THREE.Vector3(v.x,H?5:2.4,v.z),look=lk.clone();camera.position.copy(cp);
 C.cam=function(dt){camera.position.lerp(cp,Math.min(1,dt*2.5));look.lerp(lk,Math.min(1,dt*4));camera.lookAt(look)};
 function seatW(i){var s=v.seat[i];return B.localToWorld(q0.set(s[0],s[1],s[2])).clone()}
 function ride(i){return function(){}}
 C.every=function(){if(!C.on)return;kid.forEach(function(g,i){if(!C.on[i]||!g)return;g.position.copy(seatW(i));B.updateMatrixWorld();g.rotation.set(0,0,0);g.rotation.y=v.ry+B.rotation.y+PI/2+(v.id==='kotel'||v.id==='sea'?C.look?C.look:0:0);if(v.sit)sit(g,true);else if(g.userData.armR){g.userData.armR.rotation.x=-2.6;g.userData.armR.rotation.z=.3+Math.sin(T*9)*.35}})};
 step(.35,null,function(){chime([392,523,659]);speak({lion:'עוֹלִים עַל הַמָּטוֹס!',camel:'עוֹלִים עַל הַגִּ׳יפּ!',sea:'עוֹלִים עַל הַסְּפִינָה!',kotel:'עוֹלִים עַל הַכַּדּוּר הַפּוֹרֵחַ!',moon:'עוֹלִים עַל הַטִּיל!',snow:'מְטַפְּסִים עַל הָהָר!',monkey:'מְטַפְּסִים עַל הָעֵץ!'}[v.id])});
 function shrink(e){player.scale.setScalar(1+(k-1)*e)}function shrinkF(e){friend.scale.setScalar(1+(k-1)*e)}
 if(v.seat){C.on=[0,0];
  if(v.id==='sea'){ /* הולכים על המזח */
   var dk=[G.localToWorld(q0.set(-.4,.9,7.4)).clone(),G.localToWorld(q0.set(.5,.9,9)).clone()];
   step(1.5,function(e){player.position.lerpVectors(from[0],dk[0],e);friend.position.lerpVectors(from[1],dk[1],e);player.position.y=.9*Math.min(1,e*3)+Math.abs(Math.sin(e*14))*.12;friend.position.y=.9*Math.min(1,e*3)+Math.abs(Math.cos(e*14))*.12;walk(player,e*14);walk(friend,e*14+2)},function(){from=dk;kid.forEach(function(g){walk(g,0)})})}
  step(.75,function(e){var s=seatW(0);hop(player,from[0],s,ease(e),2.2);shrink(e)},function(){C.on[0]=1;sfx(300,520,0,.14,.09);if(v.id==='camel'||v.id==='lion')bump(B)});
  step(.75,function(e){var s=seatW(1);hop(friend,from[1],s,ease(e),2.2);shrinkF(e)},function(){C.on[1]=1;sfx(360,600,0,.14,.09)});
  step(.3)}
 var x0=B.position.clone(),r0=B.rotation.clone(),w=new THREE.Vector3();
 function tail(dx,dy,dz,s,n){for(var i=0;i<(n||1);i++){B.localToWorld(w.set(dx,dy,dz));puff(w.x+(Math.random()-.5),w.y,w.z+(Math.random()-.5),s*(.7+Math.random()*.6),[(Math.random()-.5)*2,.7,(Math.random()-.5)*2],1.1)}}
 function fol(h){B.getWorldPosition(w);lk.set(w.x,w.y+(h==null?2.2:h),w.z)}
 var pt=0;function eve(dt,g){pt-=dt;if(pt<0){pt=g;return true}}
 if(v.id==='lion'){step(1,function(e,dt){v.pr.rotation.x+=dt*(4+e*34);B.position.y=Math.sin(T*40)*.03;if(eve(dt,.12))tone2(90+e*60)});
  step(3.1,function(e,dt){v.pr.rotation.x+=dt*40;var q=e*e;B.position.set(q*46,Math.max(0,e-.35)*Math.max(0,e-.35)*34,q*q*-10);B.rotation.z=Math.min(.32,Math.max(0,e-.3)*.8);B.rotation.x=-Math.max(0,e-.5)*.5;fol();if(e<.45&&eve(dt,.09))tail(-3.4,.3,0,.4);if(eve(dt,.12))tone2(150+e*90)})}
 else if(v.id==='camel'){step(.8,function(e,dt){B.position.y=Math.abs(Math.sin(T*26))*.06;if(eve(dt,.12))tone2(70)});
  step(3,function(e,dt){var q=e*e;B.position.set(q*30,Math.abs(Math.sin(T*9))*.35*(.3+e),0);B.rotation.z=Math.sin(T*11)*.05;fol();if(eve(dt,.09))tail(-3,.3,0,.5);if(eve(dt,.12))tone2(80+e*50)})}
 else if(v.id==='sea'){step(3.6,function(e,dt){var q=ease(e);B.position.set(q*3,.05+Math.sin(T*2)*.12,4.6-q*q*9);B.rotation.y=q*1.2;B.rotation.x=Math.sin(T*1.8)*.08;fol(3);if(eve(dt,.2)){B.localToWorld(w.set(-2.6,.3,0));puff(w.x,w.y,w.z,.45,[0,.5,0],1);sfx(500,300,0,.2,.02)}})}
 else if(v.id==='kotel'){step(4,function(e,dt){var q=e*e;B.position.set(Math.sin(e*3)*1.2,q*20,-q*4);B.rotation.z=Math.sin(T*1.2)*.05;C.look=PI;fol(5-e*2);if(eve(dt,.8))sfx(120,200,0,.5,.05)})}
 else if(v.id==='moon'){var P=[[.62,.25,3.6],[0,.6,3.2],[0,1.35,2.35],[0,1.9,1.4]].map(function(p){return G.localToWorld(q0.set(p[0]*0,p[1],p[2])).clone()});
  step(1.5,function(e){[player,friend].forEach(function(g,i){var u=Math.max(0,Math.min(1,e*1.35-i*.35)),n=u*3,j=Math.min(2,Math.floor(n)),a=i&&u<=.001?from[1]:P[j];if(u<=0)return;hop(g,P[j],P[j+1],n-j,.35);g.scale.setScalar(k);g.rotation.y=v.ry+PI;walk(g,e*16)});if(e<.05)player.position.lerpVectors(from[0],P[0],e*20)},function(){player.visible=friend.visible=false;sfx(300,180,0,.16,.12);bump(B)});
  step(1.5,function(e,dt){v.fl.visible=true;v.fl.scale.set(1,.3+e*.5+Math.random()*.2,1);B.position.x=(Math.random()-.5)*.09;if(eve(dt,.07))tail(0,.4,0,1);if(eve(dt,.1))tone2(60+e*40);if(C.n!==(C.n=3-Math.floor(e*2.99)))sfx(660,660,0,.12,.1)});
  step(2.6,function(e,dt){v.fl.visible=true;v.fl.scale.set(1,1+Math.random()*.4,1);B.position.set(0,e*e*e*70,0);fol(3.5);cp.y+=dt*2;if(eve(dt,.05))tail(0,-1.5,0,1.1);if(eve(dt,.1))tone2(100+e*160)})}
 else{ /* מטפסים בקפיצות, החבר קפיצה אחת אחריו */
  var S=v.hop.map(function(p){return G.localToWorld(q0.set(p[0],p[1],p[2])).clone()}),N=S.length,at=[from[0]].concat(S),bt=[from[1]].concat(S);
  for(var i=0;i<N;i++)(function(i){step(.62,function(e){hop(player,at[i],at[i+1],ease(e),1.5);face(player,at[i],at[i+1]);shrink(i?1:e);if(i){hop(friend,bt[i-1],bt[i],ease(e),1.5);face(friend,bt[i-1],bt[i]);shrinkF(i>1?1:e)}lk.y=3.2+at[i+1].y*.55;cp.y+=.02},function(){sfx(330+i*70,520+i*80,0,.13,.1);puff(player.position.x,player.position.y+.1,player.position.z,.35,[0,.5,0],.6)});step(.12)})(i);
  step(1.1,function(e){player.rotation.y=Math.atan2(camera.position.x-player.position.x,camera.position.z-player.position.z);if(player.userData.armR){player.userData.armR.rotation.z=2.6+Math.sin(T*12)*.3;player.userData.armL.rotation.z=-2.6}player.position.y=S[N-1].y+Math.abs(Math.sin(e*9))*.4})}
 step(.01,null,function(){end(true)})});
 function end(ok){if(!C)return;fl.classList.add('on');var c=C;C.L=[];C.every=C.on?C.every:null;C.quit=null;setTimeout(function(){if(C!==c)return;over();v.go=0;B.position.copy(v.id==='sea'?q0.set(0,.05,4.6):q0.set(0,0,0));B.rotation.set(0,0,0);if(v.fl)v.fl.visible=false;
  player.userData.armL&&(player.userData.armL.rotation.z=-.16,player.userData.armR.rotation.z=.16);if(friend.userData.armR&&friendKind!=='alef'){friend.userData.armL.rotation.z=-.16;friend.userData.armR.rotation.z=.16}
  playerPos.set(v.mx,0,v.mz);friendPos.set(v.mx,0,v.mz+2);if(ok)go();else resumeWorld()},window.FAST?30:380)}}
function walk(g,t){var u=g.userData;if(!u.legL)return;var s=t?Math.sin(t)*.8:0;u.legL.rotation.x=-s;u.legR.rotation.x=s;u.armL.rotation.x=s;u.armR.rotation.x=-s}
function bump(B){var n=0,s=B.scale.x,i=setInterval(function(){n++;B.scale.y=s*(1-.05*Math.sin(n*.9)*(1-n/10));if(n>=10){B.scale.y=s;clearInterval(i)}},30)}
function tone2(f){sfx(f,f*.92,0,.13,.035)}
function flash(f){fl.classList.add('on');setTimeout(function(){f();setTimeout(function(){fl.classList.remove('on')},60)},window.FAST?20:340)}
/* עוטף את המסעות: קודם עולים, אחר כך המשחק */
if(window.TRIPS){var go0=TRIPS.go;TRIPS.go=function(id){var v=by(id),t=TRIPS.letter?TRIPS.letter(id):'';
 if(!v||window.NORIDE||!ready||v.hid||v.go||C||!started||!player||!playing||menuOpen||(t&&!TRIPS.known(id)))return go0(id);
 if(panelOpen){$('ov-panel').classList.remove('on');panelOpen=false}
 board(v,function(){go0(id)})}}
/* ---------- הרכבת: עוצרת בתחנה, ואפשר לעלות ---------- */
var A0=PI/2+.145,R={v:.055,stop:0,left:0,near:false,told:0},ride=null;
var TI={x:999,z:37,r:9.5,label:'🚂 ▶',top:1,open:function(){getOn()}};INTERACTS.unshift(TI);
function mod(a){return(a%6.28318+6.28318)%6.28318}
function trainNear(){R.near=!!(started&&playing&&!intro&&player&&Math.hypot(playerPos.x,playerPos.z-34)<11);if(!R.near)R.told=0;
 if(R.near&&!R.stop&&!R.told&&!spk&&!uiBlocked()&&!autoWalk&&!walkTarget&&ready){R.told=1;if(mod(A0-trainAngle)>.5)say('🚂 …','הָרַכֶּבֶת בַּדֶּרֶךְ! עוֹד מְעַט הִיא תַּגִּיעַ!',4000)}
 TI.x=R.stop>0&&R.near&&!ride&&ready?0:999}
/* מחזיר כמה הרכבת מתקדמת. כשילד מחכה בתחנה היא ממהרת להגיע */
function train(dt){if(ride)return ride.move(dt);if(R.stop>0){R.stop-=dt;if(R.stop<=0){R.left=.25;R.v=0;TI.x=999;if(R.near)toot()}return 0}
 var d=mod(A0-trainAngle);if(R.left>0)d+=6.283;var want=Math.min(R.near?.5:.055,.02+d*.55);R.v=want<R.v?want:softTo(R.v,want,1.1,dt);var s=R.v*dt;if(R.left>0)R.left-=s;
 if(s>=d||d<.004){s=d;R.stop=R.near?16:5;R.v=0;if(R.near)arrive()}return s}
function toot(){sfx(622,622,0,.22,.12);sfx(784,784,0,.22,.1);sfx(622,622,.3,.5,.12);sfx(784,784,.3,.5,.1)}
function arrive(){toot();trainNear();if(!uiBlocked()&&!spk)say('🚂','הָרַכֶּבֶת הִגִּיעָה! מִי עוֹלֶה?',5000);for(var i=0;i<4;i++)puff(trainCars[0].position.x+(Math.random()-.5)*2,1,trainCars[0].position.z,.7,[(Math.random()-.5)*3,.6,(Math.random()-.5)*2],1.4)}
var SEAT=[[1.05,1.02,.62],[1.05,1.02,-.62]];
/* הסיור: [זווית מהתחנה, משפט, לאן מסתכלים, האם מצלמה פונה החוצה] */
var TOUR=[[.12,'יוֹצְאִים לְסִיּוּר בָּעִיר!',0,0],[.5,'זֶה הַשּׁוּק! קוֹנִים בּוֹ דְּבָרִים יָפִים.',[-10,8]],[1.0,'כָּל בַּיִת כָּאן נִבְנָה מֵאוֹת שֶׁלָּמַדְנוּ!',[-22,10]],[1.42,'עוֹבְרִים מִתַּחַת לַגֶּשֶׁר!',[-36,-6]],[2.2,'זֹאת הַבְּרֵכָה! כָּאן דָּגִים אוֹתִיּוֹת.',[-22,-31]],[2.95,'הִנֵּה בֵּית הַכְּנֶסֶת שֶׁלָּנוּ!',[0,-19]],[3.6,'הִנֵּה הַפַּרְדֵּס! יֵשׁ בּוֹ פֵּרוֹת טְעִימִים.',[24,-29]],[4.3,'הִנֵּה שְׂדֵה הַמַּסָּעוֹת!',[68,0],1],[4.75,'מָטוֹס, סְפִינָה וְטִיל! לְאָן הוֹלְכִים?',[70,6],1],[5.45,'כָּאן מְשַׂחֲקִים וְלוֹמְדִים! אֵיזוֹ עִיר יָפָה!',[16,10]],[6.0,'חָזַרְנוּ לַתַּחֲנָה! אֵיזֶה סִיּוּר יָפֶה הָיָה!',[0,34]]];
function getOn(){if(ride||C||!ready)return;var tall=innerWidth<innerHeight,car=trainCars[1],a=playerPos.clone(),b=friendPos.clone(),done=0,cr=tall?60:57.5,lx=new THREE.Vector3(0,3,38),lt=lx.clone(),gone=0,i=0,mv=false,v=0,on=[0,0],vis=[];
 begin({quit:function(){if(!done)leave(true)},sun:{x:0,z:45}});TI.x=999;R.stop=0;
 function sw(i){car.updateMatrixWorld();return car.localToWorld(q0.set(SEAT[i][0],SEAT[i][1],SEAT[i][2])).clone()}
 ride={move:function(dt){if(!mv)return 0;var left=6.28318-gone;v=softTo(v,Math.min(.1,.012+left*.3),.8,dt);var s=Math.min(left,v*dt*(window.FAST?6:1));gone+=s;if(left-s<.001){gone=6.28318;mv=false;R.v=0;leave(false)}return s},st:function(){return{gone:gone,i:i}}};
 camera.position.set(tall?4:6,7,tall?59:56);
 C.every=function(dt){[player,friend].forEach(function(g,j){if(!on[j])return;g.position.copy(sw(j));g.rotation.set(0,car.rotation.y+PI/2,0);sit(g,true);if(g.userData.armR&&Math.sin(T*.7+j)>.2)g.userData.armR.rotation.x=-2.7+Math.sin(T*8)*.25});
  if(mv){C.sun={x:car.position.x,z:car.position.z};while(i<TOUR.length&&gone>=TOUR[i][0]){speak(TOUR[i][1]);i++}
   if(Math.random()<dt*5){var l=trainCars[0];puff(l.position.x,5,l.position.z,.45,[0,2,0],1.4)}if(Math.random()<dt*.12)toot()}};
 C.cam=function(dt){var an=Math.atan2(car.position.z,car.position.x),q=TOUR[Math.max(0,i-1)],out=mv&&i&&q[3]?1:0,near=softTo(cr,out?(tall?29:31):(tall?60:57.5),1.1,dt);if(!mv&&!i){camera.position.lerp(q0.set(tall?2:4,tall?7.5:6.5,tall?60:56),Math.min(1,dt*2));camera.lookAt(.5,3,43);return}
  cr=near;var mid=1-Math.min(1,Math.abs(cr-45)/11),y=(tall?10.5:9)+mid*6,ca=an+(out?.05:.07);q0.set(Math.cos(ca)*cr,y,Math.sin(ca)*cr);camera.position.lerp(q0,Math.min(1,dt*2.6));
  if(q[2]){var dx=q[2][0]-car.position.x,dz=q[2][1]-car.position.z,d=Math.hypot(dx,dz)||1,m=Math.min(d*.3,tall?3:7);lt.set(car.position.x+dx/d*m,3.1,car.position.z+dz/d*m)}else lt.set(car.position.x*.9,3.1,car.position.z*.9);
  lx.lerp(lt,Math.min(1,dt*1.7));camera.lookAt(lx);occluders.forEach(function(o){var h=Math.hypot(o.x-camera.position.x,o.z-camera.position.z)<9;if(h&&o.g.visible&&!o.g.userData.off){o.g.visible=false;vis.push(o)}else if(!h&&vis.indexOf(o)>=0){vis.splice(vis.indexOf(o),1);o.g.visible=!o.g.userData.off}})};
 var p0=new THREE.Vector3(a.x<0?-3:3,.95,41),p1=new THREE.Vector3(a.x<0?-1:5,.95,41),k=.72;
 step(.1,null,function(){chime([392,523,659]);speak('עוֹלִים לָרַכֶּבֶת!')});
 step(1,function(e){player.position.lerpVectors(a,p0,e);friend.position.lerpVectors(b,p1,e);player.position.y=friend.position.y=.95*Math.min(1,e*2)+Math.abs(Math.sin(e*12))*.12;walk(player,e*14);walk(friend,e*14+1);face(player,a,p0);face(friend,b,p1)});
 step(.7,function(e){hop(player,p0,sw(0),ease(e),2);player.scale.setScalar(1+(k-1)*e)},function(){on[0]=1;sfx(300,520,0,.14,.09)});
 step(.7,function(e){hop(friend,p1,sw(1),ease(e),2);friend.scale.setScalar(1+(k-1)*e)},function(){on[1]=1;sfx(360,600,0,.14,.09);toot()});
 step(1.1,null,function(){mv=true});
 function leave(q){if(done)return;done=1;C.quit=null;fl.classList.add('on');var c=C;setTimeout(function(){if(C!==c)return;ride=null;vis.forEach(function(o){o.g.visible=!o.g.userData.off});over();playerPos.set(0,0,32.6);friendPos.set(2.4,0,32.6);camYaw=PI;R.v=0;R.told=1;
   if(q)R.stop=0;else R.stop=9;R.left=q?0:0;resumeWorld();if(window.DAY&&DAY.hit)DAY.hit('ride');if(!q){earn(1);say('🚂 🪙',null,3000)}},q?380:2600)}}
/* ---------- מפת העיר: המצלמה עולה לשמיים, ועל כל מקום יש תמונה. נוגעים, והולכים לשם ---------- */
var mp=document.createElement('div');mp.id='cmap';document.body.appendChild(mp);var mb=document.createElement('button');mb.id='mapBtn';mb.textContent='🗺️';mb.setAttribute('aria-label','מפת העיר');document.body.appendChild(mb);
var mc=document.createElement('style');mc.textContent='#mapBtn{position:fixed;left:12px;top:calc(142px + env(safe-area-inset-top,0px));z-index:29;width:62px;height:62px;min-height:0;border-radius:20px;border:3px solid #17324a;background:#d9f2ff;box-shadow:0 4px 0 #17324a;font-size:34px;line-height:1;padding:0;display:none}@media(max-height:500px){#mapBtn{top:calc(66px + env(safe-area-inset-top,0px));left:84px}}@media(max-width:480px) and (min-height:501px){#mapBtn{top:calc(216px + env(safe-area-inset-top,0px));left:10px;width:58px;height:58px}}'+
'#cmap{position:fixed;inset:0;z-index:56;display:none;overflow:hidden;direction:ltr}#cmap.on{display:block}#cmap button{position:absolute;left:0;top:0;width:var(--m);height:var(--m);margin:calc(var(--m)*-1.12) 0 0 calc(var(--m)/-2);min-height:0;padding:0;border:3px solid #17324a;border-radius:50% 50% 50% 12%;border-radius:50%;background:#fffdf4;font-size:calc(var(--m)*.62);line-height:1;display:flex;align-items:center;justify-content:center;box-shadow:0 3px 0 #17324a}#cmap button::after{content:"";position:absolute;left:0;right:0;margin:auto;bottom:-11px;width:0;border:7px solid transparent;border-top-color:#17324a;border-bottom:0}#cmap button.h{--m:var(--k);z-index:1}#cmap button.h img{width:88%;height:88%;object-fit:contain}#cmap button.s{z-index:2}#cmap button.v{background:#e4f5ff;z-index:2}#cmap button.t{background:#ffd000;z-index:4;animation:cmt 1s infinite}#cmap button.me{background:#2e9e5b;z-index:5;pointer-events:none;border-color:#fff;box-shadow:0 0 0 3px #17324a}@keyframes cmt{50%{box-shadow:0 3px 0 #17324a,0 0 0 9px #ffd00088}}';document.head.appendChild(mc);
mb.addEventListener('click',function(e){e.stopPropagation();map()});
setInterval(function(){mb.style.display=ready&&started&&playing&&!uiBlocked()&&!intro&&!window.tripOn?'block':'none'},300);
function map(){if(C||!ready||!started||uiBlocked())return;var L=[],m=MISSIONS[missionIdx],mt=missionTarget();
 function pt(c,i,x,z,gx,gz){L.push({c:c,i:i,x:x,z:z,gx:gx==null?x:gx,gz:gz==null?z:gz})}
 houses.forEach(function(h){if(h.g.userData.off)return;var a=h.g.rotation.y;pt('h','<img src="assets/bg/h_'+h.kind+'.webp" alt="">',h.x,h.z,h.x+Math.sin(a)*5.4,h.z+Math.cos(a)*5.4)});
 pt('s','🕍',0,-19,0,-9);pt('s','🛒',shopPos.x,shopPos.z,-10,11.6);pt('s','🎣',-22,-31,FISH.x,FISH.z);pt('s','🍎',24,-29,TREE.x,TREE.z);pt('s','🚂',0,38,0,33);
 Object.keys(ST).forEach(function(k){var s=ST[k];if(s.x<900)pt('s',s.i,s.x,s.z,s.mx,s.mz)});V.forEach(function(v){if(!v.hid)pt('v',v.i,v.x,v.z,v.mx,v.mz)});
 if(mt)L.push({c:'t',i:'⭐',x:mt.x,z:mt.z,gx:mt.x,gz:mt.z,m:1});L.push({c:'me',i:gender==='girl'?'👧':'👦',x:playerPos.x,z:playerPos.z});
 var f=scene.fog,near=f.near,far=f.far,fov=camera.fov,F=innerWidth<innerHeight?72:fov,x0=-46,x1=80,z0=-46,z1=50;L.forEach(function(p){x0=Math.min(x0,p.x-9);x1=Math.max(x1,p.x+9);z0=Math.min(z0,p.z-6);z1=Math.max(z1,p.z+6)});
 begin({quit:close,sun:null});f.near=900;f.far=1200;mp.innerHTML='';var W=Math.min(innerWidth,innerHeight);mp.style.setProperty('--m',Math.max(34,Math.min(58,W*.1))+'px');mp.style.setProperty('--k',Math.max(24,Math.min(44,W*.066))+'px');
 L.forEach(function(p){var b=document.createElement('button');b.className=p.c;b.innerHTML=p.i;if(p.gx!=null)b.addEventListener('click',function(e){e.stopPropagation();go(p)});mp.appendChild(b);p.b=b;b.style.visibility='hidden'});mp.classList.add('on');
 var s0=camera.position.clone(),l0=new THREE.Vector3(playerPos.x,2,playerPos.z),cx=(x0+x1)/2,cz=(z0+z1)/2,e0=0,el=1.12,l1=new THREE.Vector3(cx,0,cz),s1=new THREE.Vector3(),lk=new THREE.Vector3(),v=new THREE.Vector3();
 speak('הִנֵּה מַפַּת הָעִיר! לְאָן הוֹלְכִים?');sfx(300,700,0,.5,.05);
 C.cam=function(dt){e0=Math.min(1,e0+dt*(window.FAST?4:1));var k=ease(e0),t=Math.tan(F*PI/360),A=innerWidth/innerHeight,D=Math.max((x1-x0)/2/(t*A),((z1-z0)/2*Math.sin(el)+9)/t);D=Math.min(D,226);
  s1.set(cx,Math.sin(el)*D,cz+Math.cos(el)*D);camera.position.lerpVectors(s0,s1,k);lk.lerpVectors(l0,l1,k);camera.fov=fov+(F-fov)*k;camera.updateProjectionMatrix();camera.lookAt(lk);camera.updateMatrixWorld();if(window.sunFollow)sunFollow(0,0);
  L.forEach(function(p){v.set(p.x,p.c==='h'?6:3,p.z).project(camera);p.b.style.visibility=e0>.75?'visible':'hidden';p.b.style.transform='translate('+Math.round((v.x+1)/2*innerWidth)+'px,'+Math.round((1-v.y)/2*innerHeight)+'px)'})};
 function close(){if(!C)return;mp.classList.remove('on');mp.innerHTML='';f.near=near;f.far=far;camera.fov=fov;camera.updateProjectionMatrix();over();resumeWorld();camera.position.set(playerPos.x+Math.sin(camYaw)*20,14,playerPos.z+Math.cos(camYaw)*20)}
 function go(p){close();chime([523,659,784]);if(p.m){autoWalk=true;marker.visible=true;return}walkTarget={x:p.gx,z:p.gz}}}
/* ---------- נגיעות ---------- */
function taps(add){if(!ready||!started)return;Object.keys(ST).forEach(function(k){var s=ST[k];add(s.g,function(){if(Math.hypot(playerPos.x-s.mx,playerPos.z-s.mz)<4.5)s.open();else{autoWalk=false;walkTarget={x:s.mx,z:s.mz};chime([523,659]);s.want=T}})});
 V.forEach(function(v){add(v.g,function(){if(Math.hypot(playerPos.x-v.mx,playerPos.z-v.mz)<6)TRIPS.go(v.id);else{autoWalk=false;walkTarget={x:v.mx,z:v.mz};chime([523,659]);v.want=T}})});
 trainCars.forEach(function(c){if(TI.x<900)add(c,getOn)})}
/* נגעו בתחנה מרחוק: הולכים אליה ופותחים */
function wants(){var L=Object.keys(ST).map(function(k){return ST[k]}).concat(V);L.forEach(function(s){if(!s.want)return;if(T-s.want>25||joyVec.x||joyVec.y||(walkTarget&&Math.hypot(walkTarget.x-s.mx,walkTarget.z-s.mz)>.5)){s.want=0;return}
 if(!uiBlocked()&&!C&&Math.hypot(playerPos.x-s.mx,playerPos.z-s.mz)<2.2){s.want=0;walkTarget=null;var m=MISSIONS[missionIdx];if(m&&m.held&&Math.hypot(m.x-s.mx,m.z-s.mz)<1)return;s.it.open()}})}
var w0=window.worldTick;window.worldTick=function(dt){w0(dt);T+=dt;live(dt);if(started)wants()};
if(window.modelsReady||window.MD)load();
return{train:train,taps:taps,layout:layout,ST:ST,V:V,getOn:getOn,map:map,board:board,by:by,state:function(){return{C:!!C,ride:ride&&ride.st(),R:R,ready:ready}},
 near:function(x,z,big){var e=big?4.4:1.6;return Object.keys(ST).some(function(k){var s=ST[k];return s.x<900&&(Math.hypot(s.x-x,s.z-z)<s.r+e||Math.hypot(s.mx-x,s.mz-z)<e+1.5)})||V.some(function(v){return!v.hid&&(Math.hypot(v.x-x,v.z-z)<v.r+e||Math.hypot(v.mx-x,v.mz-z)<e+1.5)})}}
})();
