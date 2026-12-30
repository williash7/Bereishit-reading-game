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
'#hands button.q{background:#ffe27a}#hq{position:fixed;left:10px;top:calc(216px + env(safe-area-inset-top,0px));z-index:29;width:62px;height:62px;min-height:0;padding:0;border:3px solid #17324a;border-radius:20px;background:#ffe9f1;box-shadow:0 4px 0 #17324a;display:none;align-items:center;justify-content:center}#hq.on{display:flex}#hq canvas{width:50px;height:50px;object-fit:contain}#hq i{position:absolute;right:-9px;bottom:-9px;width:28px;height:28px;border-radius:50%;background:#e2578c;color:#fff;font:900 17px/28px sans-serif}#hq em{font-style:normal;font-size:36px;line-height:1}#hq.go{background:#d6f7de}#hq.go i{background:#2e9e5b}@media(max-height:500px){#hq{left:84px;top:calc(66px + env(safe-area-inset-top,0px))}}'+
'#hbag{position:fixed;inset:0;z-index:70;display:none;align-items:center;justify-content:center;background:#17324a99}#hbag.on{display:flex}#hbag>div{background:#fffdf4;border:4px solid #17324a;border-radius:30px;padding:18px;display:grid;grid-template-columns:1fr 1fr;gap:14px;box-shadow:0 8px 0 #17324a}#hbag button{width:min(34vw,130px);height:min(34vw,130px);min-height:0;border:3px solid #17324a;border-radius:24px;background:#fff6dc;padding:6px;display:flex;align-items:center;justify-content:center}#hbag button.e{opacity:.4;border-style:dashed}#hbag canvas{width:100%;height:100%;object-fit:contain}';css.textContent+='body.talk #hud,body.talk #joy,body.talk #jumpBtn,body.talk #dayBtn{opacity:0!important;pointer-events:none!important}';document.head.appendChild(css);
function pic(id){return ready?BUILD.pic(raw(id)):null}
var sig='';function paint(force){var m=BUILD.state().mode,k=window.MARKET?MARKET.state().mode:null,any=S.h[0]||S.h[1]||S.b.length||Q,vis=started&&!restShown&&$('bubbleWrap').style.display!=='flex'&&!window.CINE&&!intro&&!k&&(m==='room'||!m&&!uiBlocked()&&!window.tripOn)&&any,s=[vis,uiBlocked(),!!window.tripOn,m,S.h,S.b,Q&&Q.st,hasBag(),ready].join();if(s===sig&&!force)return;sig=s;
 el.className=(vis?'on':'')+(m==='room'?' inr':'');if(vis){el.innerHTML='';[0,1].forEach(function(i){var b=document.createElement('button'),id=S.h[i];b.className=id?isQ(id)?'q':'':'e';b.setAttribute('aria-label',i?'יד ימין':'יד שמאל');var c=id&&pic(id);if(c)b.appendChild(c);else b.textContent=id?'🎁':'✋';b.addEventListener('click',function(e){e.stopPropagation();tapHand(i)});el.appendChild(b)});
  if(hasBag()){var g=document.createElement('button');g.innerHTML='🎒'+(S.b.length?'<i>'+S.b.length+'</i>':'');g.className=S.b.length?'':'e';g.setAttribute('aria-label','תיק');g.addEventListener('click',function(e){e.stopPropagation();openBag()});el.appendChild(g)}}
 var qv=Q&&Q.st>=0&&started&&!m&&!k&&!uiBlocked()&&!window.tripOn&&!intro;qe.className=(qv?'on':'')+(Q&&Q.st>0?' go':'');if(qv){qe.innerHTML=Q.st<0?'<em>😢</em>':'';var n=nextNeed(),c=Q.st<0?null:pic(n||Q.items[0]);if(c)qe.appendChild(c);qe.insertAdjacentHTML('beforeend','<i>'+(Q.st>0?'▶':'?')+'</i>')}}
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
var POOL=['kadur','doll','svivon','raash','kite','blocks','book','sidurb','chumashb','tehilim','chitat','guitar','flute','drum','toytrain','bag','shofarf','etrogf','cup','bouquet','chala'];
/* אָבַד לִי, אָבְדָה לִי, אָבְדוּ לִי */
var FEM={doll:1,guitar:1,toytrain:1,chala:1},PLU={blocks:1};function lost(id){return(PLU[id]?'אָבְדוּ':FEM[id]?'אָבְדָה':'אָבַד')+' לִי'}
function open(id){var d=BUILD.homeDef(id);return d&&stageLetters(gate).some(function(l){return l.charAt(0)===d[1].charAt(0)})}
function start(){var L=POOL.filter(open);if(L.length<2)L=['chala','cup','book','kadur','svivon'];L=L.filter(function(i){return i!==S.last});var n=S.n>=6&&hasBag()?3:S.n>=3?2:1,room=(S.h[0]?0:1)+(S.h[1]?0:1)+(hasBag()?CAP-S.b.length:0);n=Math.min(n,room,L.length);if(n<1)return;
 var K=LIVE.kids.filter(function(k){return!k.rest&&!k.br&&Math.hypot(k.x,k.z)<42});if(!K.length)return;K.sort(function(a,b){return Math.hypot(a.x-playerPos.x,a.z-playerPos.z)-Math.hypot(b.x-playerPos.x,b.z-playerPos.z)});L=L.sort(function(){return Math.random()-.5}).slice(0,n);
 need(function(){Q={items:L,k:K[0],st:-1,got:[]};S.last=L[0];var k=Q.k;k.b.visible=false;setBub(null);sad(k);paint(1)})}
function setBub(id){var k=Q.k;if(bub){k.g.remove(bub);bub.material.map.dispose()}bub=bubble(id);k.g.add(bub)}
/* הילד בוכה: יושב, ידיים בעיניים, דמעות. כשמדברים איתו הוא קם ומספר מה אבד לו */
var FC=null;function sad(k){if(FC)unsad();var g=new THREE.Group(),z=.7,sk=new THREE.MeshStandardMaterial({color:0xFFD9B8,roughness:.42}),p=new THREE.Mesh(new THREE.SphereGeometry(.25,18,12),sk);p.scale.set(1.36,.62,.58);p.position.set(0,2.345,z);g.add(p);
 var m=new THREE.Mesh(new THREE.TorusGeometry(.12,.03,8,16,Math.PI),new THREE.MeshStandardMaterial({color:0xa33b3b}));m.position.set(0,2.27,z+.135);g.add(m);var T2=[-1,1,-1,1].map(function(s,i){var d=new THREE.Mesh(new THREE.SphereGeometry(.085,12,10),new THREE.MeshStandardMaterial({color:0x5ab8ff,roughness:.1,transparent:true,opacity:.92}));d.scale.y=1.5;d.userData={s:s,o:i*.27};g.add(d);return d});k.g.add(g);FC={g:g,t:T2,k:k,z:z,n:0}}
function unsad(){if(!FC)return;var k=FC.k,u=k.g.userData;k.g.remove(FC.g);k.g.rotation.x=0;[u.armL,u.armR].forEach(function(a){a.rotation.x=0;a.rotation.z=0});u.legL.rotation.x=u.legR.rotation.x=0;FC=null}
function sadTick(dt){if(!FC)return;var k=FC.k,u=k.g.userData,cry=Q&&Q.st<0,d=Math.hypot(k.x-playerPos.x,k.z-playerPos.z);k.pause=.6;u.legL.rotation.x=u.legR.rotation.x=cry?-1.45:0;FC.t.forEach(function(t){var q=(T*.9+t.userData.o)%1;t.visible=cry;t.position.set(t.userData.s*(.26+q*.12),2.5-q*1.5,FC.z+.18+q*.28)});
 if(cry){var s=Math.sin(T*9)*.5+Math.sin(T*23)*.2;k.g.position.y=-.62+s*.035;k.g.rotation.x=.1+s*.025;u.armL.rotation.x=u.armR.rotation.x=-2.02+s*.07;u.armL.rotation.z=.4;u.armR.rotation.z=-.4;FC.n-=dt;if(FC.n<0&&d<17){FC.n=2.4;if(!spk){var v=.055*Math.max(.25,1-d/18);sfx(560,350,0,.26,v);sfx(520,330,.36,.2,v*.8);sfx(480,300,.64,.3,v)}}}
 else{k.g.rotation.x=0;u.armL.rotation.x=u.armR.rotation.x=0;u.armL.rotation.z=-.12;u.armR.rotation.z=.12;k.g.position.y=0}}
/* שואלים מה קרה, והוא עונה. רק אז החפץ מחכה בעיר */
function what(){if(!Q||Q.st!==-1)return;Q.st=-.5;Q.said=1;var q=Q,gone=false;autoWalk=false;walkTarget=null;talk(q.k,11);paint(1);
 function answer(){if(gone||Q!==q)return;gone=true;q.st=0;q.items.forEach(function(id){spot(id)});setBub(q.items[0]);paint(1);var t=q.items.map(function(id){return lost(id)+'! '+name(id)+'!'}).join(' ');
  say('😢 '+q.items.map(function(id){return lost(id)+' '+BUILD.homeDef(id)[2]}).join(' , '),null,6500);speak(t+' תּוּכְלוּ לַעֲזֹר לִי לִמְצֹא?',function(){if(TK)TK.end=Math.min(TK.end,TK.t+.7)})}
 speak('מָה קָרָה?',answer);setTimeout(answer,3500)}
/* מצלמת שיחה: מהצד, רואים את שני הילדים. נגיעה במסך מדלגת */
var TK=null;function talk(k,sec){var dx=playerPos.x-k.x,dz=playerPos.z-k.z,d=Math.hypot(dx,dz)||1;dx/=d;dz/=d;var w=Math.max(3,Math.min(3.6,d));playerPos.x=k.x+dx*w;playerPos.z=k.z+dz*w;var cx=k.x+dx*w/2,cz=k.z+dz*w/2,b=null,bs=-1;
 [[-dz,dx],[dz,-dx]].forEach(function(s){[.35,0,-.35].forEach(function(o){var x=cx+(s[0]+dx*o)*6.6,z=cz+(s[1]+dz*o)*6.6,m=9;colliders.concat(LIVE.kids.filter(function(q){return q!==k}).map(function(q){return{x:q.x,z:q.z,r:.8}})).forEach(function(c){[.35,.65,1].forEach(function(f){m=Math.min(m,Math.hypot(cx+(x-cx)*f-c.x,cz+(z-cz)*f-c.z)-c.r)})});if(o)m-=.4;if(m>bs+.01){bs=m;b=[x,z]}})});if(!b)b=[cx-dz*6.6,cz+dx*6.6];
 friendPos.x=playerPos.x+dx*2.6;friendPos.z=playerPos.z+dz*2.6;playerAngle=Math.atan2(-dx,-dz);TK={k:k,t:0,end:sec,x:b[0],z:b[1],cx:cx,cz:cz};window.CINE=talkCam;document.body.classList.add('talk');$('prompt').style.display='none'}
var TL=new THREE.Vector3();function talkCam(dt){var c=TK;if(!c){window.CINE=null;return}c.t+=dt;var e=1-Math.exp(-dt*4.2);if(c.t-dt<=0)TL.set(playerPos.x,2.4,playerPos.z);TL.lerp(new THREE.Vector3(c.cx,2.35,c.cz),e);camera.position.lerp(new THREE.Vector3(c.x,3.3,c.z),e);camera.lookAt(TL);player.position.set(playerPos.x,0,playerPos.z);player.rotation.y=playerAngle;var u=player.userData;u.legL.rotation.x=u.legR.rotation.x=0;c.k.g.rotation.y=Math.atan2(playerPos.x-c.k.x,playerPos.z-c.k.z);if(friend)friend.position.set(friendPos.x,.03,friendPos.z);
 occluders.forEach(function(o){if(Math.hypot(o.x-c.x,o.z-c.z)<(o.r||0)+1)o.g.visible=false});if(c.t>c.end||!Q&&c.k.joy<=0||restShown)talkEnd()}
function talkEnd(){if(!TK)return;TK=null;window.CINE=null;document.body.classList.remove('talk');occluders.forEach(function(o){o.g.visible=!o.g.userData.off})}
addEventListener('pointerdown',function(){if(TK&&TK.t>1.2&&(!Q||Q.st>=0))TK.end=Math.min(TK.end,TK.t+.05)});
/* מקום גלוי וקרוב, שתמיד אפשר להגיע אליו */
function spot(id){var x,z;for(var i=0;i<60;i++){var a=Math.random()*6.283,r=15+(i%30)*.3;x=playerPos.x+Math.cos(a)*r;z=playerPos.z+Math.sin(a)*r;if(freeAt(x,z)&&Math.hypot(x,z)<40===Math.hypot(playerPos.x,playerPos.z)<45&&pk.every(function(q){return Math.hypot(q.x-x,q.z-z)>5}))break}
 var g=new THREE.Group(),m=BUILD.shot(id),b=new THREE.Box3().setFromObject(m),s=b.getSize(new THREE.Vector3()),c=b.getCenter(new THREE.Vector3()),k=1.7/Math.max(s.x,s.y,s.z);m.scale.multiplyScalar(k);m.position.set(-c.x*k,-b.min.y*k,-c.z*k);var h=new THREE.Group();h.position.y=1.5;h.add(m);g.add(h);cyl(1,1.15,.5,0xffe9a8,0,.25,0,g);cyl(1.1,1.1,.12,0xd9a400,0,.55,0,g);
 var bm=new THREE.Mesh(new THREE.CylinderGeometry(1,.7,8,20,1,true),new THREE.MeshBasicMaterial({color:0xffe27a,transparent:true,opacity:.25,side:THREE.DoubleSide,depthWrite:false}));bm.position.y=4.5;g.add(bm);g.position.set(x,0,z);scene.add(g);pk.push({id:id,g:g,h:h,x:x,z:z})}
function bubble(id){var c=id?BUILD.pic(id,256):null,cv=document.createElement('canvas');cv.width=cv.height=256;var g=cv.getContext('2d');g.fillStyle='#fff';g.strokeStyle='#e2578c';g.lineWidth=14;g.beginPath();g.arc(128,118,108,0,7);g.fill();g.stroke();g.beginPath();g.moveTo(104,220);g.lineTo(128,254);g.lineTo(152,220);g.fillStyle='#e2578c';g.fill();if(c)g.drawImage(c,38,28,180,180);else{g.font='130px sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('😢',128,126)}var t=new THREE.CanvasTexture(cv);t.colorSpace=THREE.SRGBColorSpace;var s=new THREE.Sprite(new THREE.SpriteMaterial({map:t,transparent:true,depthWrite:false,toneMapped:false}));s.scale.setScalar(2.6);s.position.y=5.1;return s}
function has(id){return S.h.indexOf('!'+id)>=0||S.b.indexOf('!'+id)>=0}
function nextNeed(){return Q?Q.items.filter(function(i){return!has(i)})[0]:null}
function target(){if(!Q)return null;var n=Q.st<0?null:nextNeed();if(n){var p=pk.filter(function(q){return q.id===n})[0];if(!p){spot(n);p=pk[pk.length-1]}return p}return{x:Q.k.x,z:Q.k.z,kid:1}}
/* נעמדים ליד הילד, ולא עליו: כך רואים אותו */
function side(k){var dx=k.x-playerPos.x,dz=k.z-playerPos.z,d=Math.hypot(dx,dz);if(d<3.4)return{x:playerPos.x,z:playerPos.z};dx/=d;dz/=d;return{x:k.x-dx*2.6-dz*1.7,z:k.z-dz*2.6+dx*1.7}}
function ask(){if(!Q)return;if(Q.st<0){speak('מִישֶׁהוּ בּוֹכֶה! נִשְׁאַל מָה קָרָה.');return}var n=nextNeed();speak(n?name(n)+'! תּוּכְלוּ לְהָבִיא לִי?':'תּוֹדָה!')}
qe.addEventListener('click',function(e){e.stopPropagation();var t=target();if(!t)return;ask();autoWalk=false;if(t.kid)t=side(t);walkTarget={x:t.x,z:t.z};Q.chase=T;chime([523,659])});
function give(){var k=Q.k;unsad();Q.items.forEach(function(id){var i=S.h.indexOf('!'+id);if(i>=0)S.h[i]='';else{i=S.b.indexOf('!'+id);if(i>=0)S.b.splice(i,1)}});if(bub){k.g.remove(bub);bub.material.map.dispose();bub=null}k.b.visible=true;k.done&&k.done();k.joy=2.6;talk(k,2.9);S.n++;var n=2+Q.items.length*2;Q=null;nextQ=80;earn(n);confetti();if(window.TR)TR.stars(14);say('❤️ 🪙 '+n,'תּוֹדָה רַבָּה!',3600);save();attach();paint(1)}
var GI={x:999,z:0,r:5,label:'🎁 ▶',top:1,open:function(){if(!Q||TK)return;if(Q.st<0)what();else if(!nextNeed())give();else ask()}};INTERACTS.unshift(GI);
/* אחרי טעינה מחדש: חפץ של בקשה שכבר לא קיימת לא נשאר ביד */
S.h=S.h.map(function(x){return isQ(x)?'':x});S.b=S.b.filter(function(x){return!isQ(x)});
var ck=0;function tick(dt){T+=dt;ck-=dt;if(ck<0){ck=.25;attach();paint()}var p=who();if(p&&p.userData.armL)[0,1].forEach(function(i){var a=i?p.userData.armR:p.userData.armL;if(S.h[i]&&G[i]){hopT[i]=Math.max(0,hopT[i]-dt);a.rotation.x=-1.05-Math.sin(hopT[i]*9)*.5*(hopT[i]>0)}});
 pk.forEach(function(q){q.h.rotation.y+=dt*1.2;q.h.position.y=1.5+Math.sin(T*2.2+q.x)*.18});sadTick(dt);if(bub)bub.position.y=5.1+Math.sin(T*2.4)*.15;
 UI.x=999;GI.x=999;if(!started||!playing||intro||uiBlocked()||window.tripOn)return;
 if(!Q){nextQ-=dt;if(nextQ<0&&!spk&&(!MISSIONS[missionIdx]||MISSIONS[missionIdx].type!=='find'||!autoWalk)){nextQ=30;start()}}
 else{/* אין סימן במסך: הילדים מבחינים לבד. מי שלא שמו לב אליו נרגע, ואחר כך ילד אחר קרוב */if(Q.st===-1){Q.w=(Q.w||0)+dt;if(Q.w>75&&!near(Q.k.x,Q.k.z,26)||Q.w>240){unsad();Q.k.b.visible=true;Q=null;nextQ=25;paint(1);return}}Q.k.b.visible=false;Q.k.pause=.6;for(var i=pk.length-1;i>=0;i--){var q=pk[i];if(near(q.x,q.z,2.6)){if(put('!'+q.id)){scene.remove(q.g);pk.splice(i,1);sfx(500,900,0,.2,.08);chime([660,880,1175]);say('🎁',name(q.id)+'!',2400);save();attach();Q.st=nextNeed()?0:1;Q.chase=0;paint(1)}else if(!q.f||T-q.f>4){q.f=T;full()}}}
  if(Q.chase&&(Q.st<0||!nextNeed())&&walkTarget&&!walkTarget.orb){var sd=side(Q.k);walkTarget.x=sd.x;walkTarget.z=sd.z}
  if(near(Q.k.x,Q.k.z,4.6)){GI.x=playerPos.x;GI.z=playerPos.z;GI.label=Q.st<0?'💬 ▶':nextNeed()?'👂 ▶':'🎁 ▶';if(Q.st>=0&&!Q.said&&!spk){Q.said=1;ask()}}}
 if(GI.x>900&&T-lastU>4&&(S.h[0]&&act(S.h[0])||S.h[1]&&act(S.h[1]))){UI.x=playerPos.x;UI.z=playerPos.z}}
var w0=window.worldTick;window.worldTick=function(dt){w0(dt);tick(dt)};
return{_sad:function(k,st){unsad();Q={items:['kadur'],k:k,st:st,got:[],said:1};sad(k)},take:take,put:put,start:start,state:function(){return{S:S,Q:Q,pk:pk}},hasBag:hasBag,attach:attach,target:target,tick:tick,use:use}})();
