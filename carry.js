/* ===== חפצים ביד ובתיק, ובקשות עזרה =====
   חפץ קטן אפשר לקחת מהבית: אחד בכל יד, ומי שיש לו יַלְקוּט או תיק מכניס לשם עוד ארבעה. הולכים איתם בכל העיר, ומניחים בבית שרוצים.
   בקשות: ילד בעיר צריך חפץ. החפץ תמיד מחכה במקום ידוע בעיר, חינם, והכפתור מוביל אליו ואחר כך אל הילד. לכן אי אפשר להיתקע:
   הבקשה היא תוספת, המשימות הרגילות ממשיכות כרגיל, ואין זמן ואין עונש. */
window.HANDS=(function(){
if(!window.THREE||!renderer||!window.BUILD||!BUILD.homeDef||!window.LIVE)return null;
var KEY='bereishit.hands',S={h:['',''],b:[],n:0,w:0};try{S=Object.assign(S,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(e){}
function save(){if(wiped)return;try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
var PI=Math.PI,T=0,CAP=4,ready=false;function need(f){BUILD.need(function(){ready=true;f&&f()})}
function raw(x){return String(x||'').replace('!','')}
function isQ(x){return String(x||'').charAt(0)==='!'}
function hasBag(){try{var L=MARKET.state().S,g=gender==='girl'?'g:':'b:';if(L.own[g+'x_bag']||L.own[g+'i_tote'])return true}catch(e){}var B=BUILD.state().S;return!!(B.inv.bag||Object.keys(B.rooms).some(function(k){return(B.rooms[k]||[]).some(function(d){return d.i==='bag'})}))}
/* ---------- הכפתורים: שתי ידיים ותיק ---------- */
var el=document.createElement('div');el.id='hands';document.body.appendChild(el);
var qe=document.createElement('button');qe.id='hq';qe.setAttribute('aria-label','בקשת עזרה');document.body.appendChild(qe);
var pn=document.createElement('div');pn.id='hbag';document.body.appendChild(pn);
var css=document.createElement('style');css.textContent='#hands{position:fixed;z-index:59;left:50%;transform:translateX(-50%);bottom:max(12px,env(safe-area-inset-bottom,0px));display:none;gap:8px;direction:ltr;pointer-events:none}#hands.on{display:flex}#hands.inr{bottom:auto;top:auto;left:8px;transform:none;flex-direction:column;bottom:calc(min(22vw,14vh)*1.14 + 116px)}#hands button{pointer-events:auto;position:relative;width:54px;height:54px;min-height:0;padding:0;border-radius:18px;border:3px solid #17324a;background:#fffdf4;box-shadow:0 4px 0 #17324a;display:flex;align-items:center;justify-content:center;font-size:28px;line-height:1}#hands button.e{opacity:.62;background:#ffffffb0}#hands canvas{width:46px;height:46px;object-fit:contain}#hands i{position:absolute;right:-8px;bottom:-8px;min-width:24px;height:24px;border-radius:12px;background:#2e9e5b;color:#fff;font:900 15px/24px sans-serif}'+
'#hands button.q{background:#ffe27a}#hq{position:fixed;left:10px;top:calc(216px + env(safe-area-inset-top,0px));z-index:29;width:62px;height:62px;min-height:0;padding:0;border:3px solid #17324a;border-radius:20px;background:#ffe9f1;box-shadow:0 4px 0 #17324a;display:none;align-items:center;justify-content:center}#hq.on{display:flex}#hq canvas{width:50px;height:50px;object-fit:contain}#hq i{position:absolute;right:-9px;bottom:-9px;width:28px;height:28px;border-radius:50%;background:#e2578c;color:#fff;font:900 17px/28px sans-serif}#hq.go{background:#d6f7de}#hq.go i{background:#2e9e5b}@media(max-height:500px){#hq{left:84px;top:calc(66px + env(safe-area-inset-top,0px))}}'+
'#hbag{position:fixed;inset:0;z-index:70;display:none;align-items:center;justify-content:center;background:#17324a99}#hbag.on{display:flex}#hbag>div{background:#fffdf4;border:4px solid #17324a;border-radius:30px;padding:18px;display:grid;grid-template-columns:1fr 1fr;gap:14px;box-shadow:0 8px 0 #17324a}#hbag button{width:min(34vw,130px);height:min(34vw,130px);min-height:0;border:3px solid #17324a;border-radius:24px;background:#fff6dc;padding:6px;display:flex;align-items:center;justify-content:center}#hbag button.e{opacity:.4;border-style:dashed}#hbag canvas{width:100%;height:100%;object-fit:contain}';document.head.appendChild(css);
function pic(id){return ready?BUILD.pic(raw(id)):null}
var sig='';function paint(force){var m=BUILD.state().mode,k=window.MARKET?MARKET.state().mode:null,any=S.h[0]||S.h[1]||S.b.length||Q,vis=started&&!restShown&&!window.CINE&&!intro&&!k&&(m==='room'||!m&&!uiBlocked()&&!window.tripOn)&&any,s=[vis,m,S.h,S.b,Q&&Q.st,hasBag(),ready].join();if(s===sig&&!force)return;sig=s;
 el.className=(vis?'on':'')+(m==='room'?' inr':'');if(vis){el.innerHTML='';[0,1].forEach(function(i){var b=document.createElement('button'),id=S.h[i];b.className=id?isQ(id)?'q':'':'e';b.setAttribute('aria-label',i?'יד ימין':'יד שמאל');var c=id&&pic(id);if(c)b.appendChild(c);else b.textContent=id?'🎁':'✋';b.addEventListener('click',function(e){e.stopPropagation();tapHand(i)});el.appendChild(b)});
  if(hasBag()){var g=document.createElement('button');g.innerHTML='🎒'+(S.b.length?'<i>'+S.b.length+'</i>':'');g.className=S.b.length?'':'e';g.setAttribute('aria-label','תיק');g.addEventListener('click',function(e){e.stopPropagation();openBag()});el.appendChild(g)}}
 var qv=Q&&started&&!m&&!k&&!uiBlocked()&&!window.tripOn&&!intro;qe.className=(qv?'on':'')+(Q&&Q.st?' go':'');if(qv){qe.innerHTML='';var n=nextNeed(),c=pic(n||Q.items[0]);if(c)qe.appendChild(c);qe.insertAdjacentHTML('beforeend','<i>'+(Q.st?'▶':'?')+'</i>')}}
function name(id){var d=BUILD.homeDef(raw(id));return d?d[2].split(' ').map(wordSay).join(' '):''}
function free(){return S.h[0]?S.h[1]?-1:1:0}
function put(id){var i=free();if(i>=0){S.h[i]=id;return true}if(hasBag()&&S.b.length<CAP){S.b.push(id);speak('שַׂמְנוּ בַּתִּיק!');return true}return false}
function full(){chime([240,200]);speak('הַיָּדַיִם מְלֵאוֹת!');el.animate&&el.animate([{transform:'translateX(-50%) rotate(-4deg)'},{transform:'translateX(-50%) rotate(4deg)'},{transform:'translateX(-50%)'}],{duration:180,iterations:2})}
/* לוקחים חפץ מהחדר ליד */
function take(id){if(!put(id)){full();return false}sfx(420,760,0,.18,.07);save();attach();paint(1);return true}
function tapHand(i){var id=S.h[i];if(!id)return;if(BUILD.state().mode==='room'){if(isQ(id)){chime([240,200]);return}BUILD.armHand(id,function(){S.h[i]='';if(S.b.length){S.h[i]=S.b.shift()}save();attach();paint(1)});return}
 if(use(id,i))return;if(!BUILD.sound(raw(id)))chime([660,880]);speak(name(id)+'!');hopT[i]=.6}
function openBag(){pn.innerHTML='<div></div>';var d=pn.firstChild;for(var i=0;i<CAP;i++)(function(i){var b=document.createElement('button'),id=S.b[i],c=id&&pic(id);b.className=id?'':'e';if(c)b.appendChild(c);
  b.addEventListener('click',function(e){e.stopPropagation();if(id){var f=free();if(f>=0){S.h[f]=S.b.splice(i,1)[0]}else{S.b[i]=S.h[0];S.h[0]=id}speak(name(id)+'!')}else{var f2=S.h[1]?1:S.h[0]?0:-1;if(f2>=0){S.b.push(S.h[f2]);S.h[f2]='';speak('שַׂמְנוּ בַּתִּיק!')}}sfx(500,800,0,.12,.06);save();attach();paint(1);pn.className=''});d.appendChild(b)})(i);pn.className='on'}
pn.addEventListener('click',function(){pn.className=''});
/* ---------- רואים את החפץ ביד ---------- */
var hopT=[0,0],G=[null,null];
function who(){var b=BUILD.state();return b.mode==='room'&&BUILD.kid?BUILD.kid():player}
function attach(){if(!ready){if(S.h[0]||S.h[1])need(attach);return}var p=who();if(!p||!p.userData.armL)return;[0,1].forEach(function(i){var arm=i?p.userData.armR:p.userData.armL,id=raw(S.h[i]),g=G[i];if(g&&(g.parent!==arm||g.userData.id!==id)){if(g.parent)g.parent.remove(g);g=G[i]=null}
  if(id&&!g){var m=BUILD.shot(id);if(!m)return;var b=new THREE.Box3().setFromObject(m),s=b.getSize(new THREE.Vector3()),c=b.getCenter(new THREE.Vector3()),k=.95/Math.max(s.x,s.y,s.z);m.scale.multiplyScalar(k);m.position.set(-c.x*k,-b.min.y*k-.12,-c.z*k);g=new THREE.Group();g.add(m);g.userData.id=id;g.position.set(0,-1.02,.3);arm.add(g);G[i]=g}
  p.userData[i?'hold':'holdL']=id?1:i&&p.userData.armR.children.some(function(q){return q.userData.wear})?1:0})}
/* ---------- שימושים: חפץ מתאים במקום מתאים ---------- */
var FOOD={kapple:1,kgezer:1,chala:1,bread:1,cookies:1,cake:1},WAT={cup:1,kettle:1,negel:1},BOOK={book:1,sidurb:1,chumashb:1,tehilim:1,chitat:1,scroll:1,sipur:1},FLOW={rose:1,bouquet:1,hadas:1};
function near(x,z,r){return Math.hypot(playerPos.x-x,playerPos.z-z)<r}
function animal(){var b=null;LIVE.sheep.forEach(function(s){if(near(s.g.position.x,s.g.position.z,6.5))b={hop:function(){s.hop=1},x:s.g.position.x,z:s.g.position.z,snd:function(){for(var i=0;i<5;i++)sfx(400-i*8,345,i*.1,.1,.09)}}});if(!b&&BUILD.cityG)BUILD.cityG().forEach(function(q){if(q.df[6]==='a'&&near(q.g.position.x,q.g.position.z,6))b={hop:function(){q.hop=1},x:q.g.position.x,z:q.g.position.z,snd:function(){BUILD.sound(q.d.i)}}});return b}
function kidNear(){return LIVE.kids.filter(function(k){return near(k.x,k.z,4.8)})[0]}
function water(){return near(0,-3,7)||near(-22,-31,9)}
function plant(){return(Math.abs(Math.abs(playerPos.x)-4.75)<3&&playerPos.z>12&&playerPos.z<32)||(Math.abs(Math.abs(playerPos.z)-4.75)<3&&Math.abs(playerPos.x)>12&&Math.abs(playerPos.x)<32)||near(24,-29,9)}
function act(id){id=raw(id);var a;if(FOOD[id]&&(a=animal()))return{k:'feed',i:'❤️',x:a.x,z:a.z,f:function(){a.hop();a.snd()}};if(WAT[id]){if(!S.w&&water())return{k:'fill',i:'💧',f:function(){S.w=1;for(var i=0;i<6;i++)sfx(500+Math.random()*500,900,i*.09,.09,.05)}};if(S.w&&plant())return{k:'pour',i:'🌷',f:function(){S.w=0;for(var i=0;i<6;i++)sfx(900-i*80,700-i*60,i*.09,.1,.05)}}}
 if(id==='pushka'&&(a=kidNear()))return{k:'tzedaka',i:'🪙',x:a.x,z:a.z,f:function(){a.joy=2;sfx(1900,1700,0,.08,.08);sfx(1300,1300,.16,.12,.08);sfx(1700,1700,.26,.3,.08)}};if(id==='kadur'&&(a=kidNear()))return{k:'ball',i:'⭐',x:a.x,z:a.z,f:function(){a.joy=2.2;for(var i=0;i<4;i++)sfx(260,420,i*.3,.12,.1)}};
 if(FLOW[id]&&(a=kidNear()))return{k:'flower',i:'❤️',x:a.x,z:a.z,f:function(){a.joy=2;chime([660,784,988])}};if(BOOK[id]&&near(0,-9,7))return{k:'learn',i:'✨',x:0,z:-11,f:function(){chime([523,659,784,1046])}};return null}
function use(id,i){var a=act(id);if(!a)return false;hopT[i]=.7;a.f();var x=a.x==null?playerPos.x:a.x,z=a.z==null?playerPos.z:a.z;if(window.sparkTo&&a.x!=null)sparkTo({x:x,z:z});say(a.i,null,1800);var d=MARKET.today(),u=S.u&&S.u.d===d?S.u:(S.u={d:d});if(!u[a.k]){u[a.k]=1;earn(2);say(a.i+' 🪙 2',null,2600);if(window.TR)TR.stars(8)}save();paint(1);return true}
var UI={x:999,z:0,r:9,label:'✨ ▶',top:1,open:function(){for(var i=1;i>=0;i--)if(S.h[i]&&act(S.h[i])){use(S.h[i],i);lastU=T;return}}},lastU=-9;INTERACTS.unshift(UI);
/* ---------- בקשות עזרה ---------- */
var Q=null,nextQ=55,pk=[],bub=null;
var POOL=['chala','kapple','kgezer','kpot','kmilk','kjug','cup','plate','kettle','book','hadas','rose','bouquet','raash','kadur','doll','svivon','bread','cookies','cake','honey','sidurb','chumashb','tehilim','shofarf','etrogf','pushka','chitat','guitar','flute','drum','toytrain','bag'];
function open(id){var d=BUILD.homeDef(id);return d&&stageLetters(gate).some(function(l){return l.charAt(0)===d[1].charAt(0)})}
function start(){var L=POOL.filter(open);if(L.length<2)L=['chala','cup','book','kadur','rose'];L=L.filter(function(i){return i!==S.last});var n=S.n>=6&&hasBag()?3:S.n>=3?2:1,room=(S.h[0]?0:1)+(S.h[1]?0:1)+(hasBag()?CAP-S.b.length:0);n=Math.min(n,room,L.length);if(n<1)return;
 var K=LIVE.kids.filter(function(k){return!k.rest&&!k.br&&Math.hypot(k.x,k.z)<42});if(!K.length)return;K.sort(function(a,b){return Math.hypot(a.x-playerPos.x,a.z-playerPos.z)-Math.hypot(b.x-playerPos.x,b.z-playerPos.z)});L=L.sort(function(){return Math.random()-.5}).slice(0,n);
 need(function(){Q={items:L,k:K[0],st:0,got:[]};S.last=L[0];L.forEach(function(id){spot(id)});var k=Q.k;k.b.visible=false;if(bub)k.g.remove(bub);bub=bubble(L[0]);k.g.add(bub);paint(1)})}
/* מקום גלוי וקרוב, שתמיד אפשר להגיע אליו */
function spot(id){var x,z;for(var i=0;i<60;i++){var a=Math.random()*6.283,r=9+i*.3;x=playerPos.x+Math.cos(a)*r;z=playerPos.z+Math.sin(a)*r;if(freeAt(x,z)&&Math.hypot(x,z)<40===Math.hypot(playerPos.x,playerPos.z)<45&&pk.every(function(q){return Math.hypot(q.x-x,q.z-z)>5}))break}
 var g=new THREE.Group(),m=BUILD.shot(id),b=new THREE.Box3().setFromObject(m),s=b.getSize(new THREE.Vector3()),c=b.getCenter(new THREE.Vector3()),k=1.7/Math.max(s.x,s.y,s.z);m.scale.multiplyScalar(k);m.position.set(-c.x*k,-b.min.y*k,-c.z*k);var h=new THREE.Group();h.position.y=1.5;h.add(m);g.add(h);cyl(1,1.15,.5,0xffe9a8,0,.25,0,g);cyl(1.1,1.1,.12,0xd9a400,0,.55,0,g);
 var bm=new THREE.Mesh(new THREE.CylinderGeometry(1,.7,8,20,1,true),new THREE.MeshBasicMaterial({color:0xffe27a,transparent:true,opacity:.25,side:THREE.DoubleSide,depthWrite:false}));bm.position.y=4.5;g.add(bm);g.position.set(x,0,z);scene.add(g);pk.push({id:id,g:g,h:h,x:x,z:z})}
function bubble(id){var c=BUILD.pic(id,256),cv=document.createElement('canvas');cv.width=cv.height=256;var g=cv.getContext('2d');g.fillStyle='#fff';g.strokeStyle='#e2578c';g.lineWidth=14;g.beginPath();g.arc(128,118,108,0,7);g.fill();g.stroke();g.beginPath();g.moveTo(104,220);g.lineTo(128,254);g.lineTo(152,220);g.fillStyle='#e2578c';g.fill();if(c)g.drawImage(c,38,28,180,180);var t=new THREE.CanvasTexture(cv);t.colorSpace=THREE.SRGBColorSpace;var s=new THREE.Sprite(new THREE.SpriteMaterial({map:t,transparent:true,depthWrite:false,toneMapped:false}));s.scale.setScalar(2.6);s.position.y=5.1;return s}
function has(id){return S.h.indexOf('!'+id)>=0||S.b.indexOf('!'+id)>=0}
function nextNeed(){return Q?Q.items.filter(function(i){return!has(i)})[0]:null}
function target(){if(!Q)return null;var n=nextNeed();if(n){var p=pk.filter(function(q){return q.id===n})[0];if(!p){spot(n);p=pk[pk.length-1]}return p}return{x:Q.k.x,z:Q.k.z,kid:1}}
function ask(){if(!Q)return;var n=nextNeed();speak(n?name(n)+'! תּוּכְלוּ לְהָבִיא לִי?':'תּוֹדָה!')}
qe.addEventListener('click',function(e){e.stopPropagation();var t=target();if(!t)return;ask();autoWalk=false;walkTarget={x:t.x,z:t.z};Q.chase=T;chime([523,659])});
function give(){var k=Q.k;Q.items.forEach(function(id){var i=S.h.indexOf('!'+id);if(i>=0)S.h[i]='';else{i=S.b.indexOf('!'+id);if(i>=0)S.b.splice(i,1)}});if(bub){k.g.remove(bub);bub.material.map.dispose();bub=null}k.b.visible=true;k.done&&k.done();k.joy=2.4;S.n++;var n=2+Q.items.length*2;Q=null;nextQ=80;earn(n);confetti();if(window.TR)TR.stars(14);say('❤️ 🪙 '+n,'תּוֹדָה רַבָּה!',3600);save();attach();paint(1)}
var GI={x:999,z:0,r:5,label:'🎁 ▶',top:1,open:function(){if(!Q)return;if(!nextNeed())give();else ask()}};INTERACTS.unshift(GI);
/* אחרי טעינה מחדש: חפץ של בקשה שכבר לא קיימת לא נשאר ביד */
S.h=S.h.map(function(x){return isQ(x)?'':x});S.b=S.b.filter(function(x){return!isQ(x)});
var ck=0;function tick(dt){T+=dt;ck-=dt;if(ck<0){ck=.25;attach();paint()}var p=who();if(p&&p.userData.armL)[0,1].forEach(function(i){var a=i?p.userData.armR:p.userData.armL;if(S.h[i]&&G[i]){hopT[i]=Math.max(0,hopT[i]-dt);a.rotation.x=-1.05-Math.sin(hopT[i]*9)*.5*(hopT[i]>0)}});
 pk.forEach(function(q){q.h.rotation.y+=dt*1.2;q.h.position.y=1.5+Math.sin(T*2.2+q.x)*.18});if(bub)bub.position.y=5.1+Math.sin(T*2.4)*.15;
 UI.x=999;GI.x=999;if(!started||!playing||intro||uiBlocked()||window.tripOn)return;
 if(!Q){nextQ-=dt;if(nextQ<0&&!spk&&(!MISSIONS[missionIdx]||MISSIONS[missionIdx].type!=='find'||!autoWalk)){nextQ=30;start()}}
 else{Q.k.b.visible=false;Q.k.pause=.6;for(var i=pk.length-1;i>=0;i--){var q=pk[i];if(near(q.x,q.z,2.6)){if(put('!'+q.id)){scene.remove(q.g);pk.splice(i,1);sfx(500,900,0,.2,.08);chime([660,880,1175]);say('🎁',name(q.id)+'!',2400);save();attach();Q.st=nextNeed()?0:1;Q.chase=0;paint(1)}else if(!q.f||T-q.f>4){q.f=T;full()}}}
  if(Q.chase&&!nextNeed()&&walkTarget&&!walkTarget.orb){walkTarget.x=Q.k.x;walkTarget.z=Q.k.z}
  if(near(Q.k.x,Q.k.z,4.6)){GI.x=playerPos.x;GI.z=playerPos.z;GI.label=nextNeed()?'👂 ▶':'🎁 ▶';if(!Q.said&&!spk){Q.said=1;ask()}}}
 if(GI.x>900&&T-lastU>4&&(S.h[0]&&act(S.h[0])||S.h[1]&&act(S.h[1]))){UI.x=playerPos.x;UI.z=playerPos.z}}
var w0=window.worldTick;window.worldTick=function(dt){w0(dt);tick(dt)};
return{take:take,put:put,start:start,state:function(){return{S:S,Q:Q,pk:pk}},hasBag:hasBag,attach:attach,target:target,tick:tick,use:use}})();
