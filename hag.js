/* ===== חגים בעיר לפי התאריך העברי, ומשימה אחת לכל יום (READ-033, 038, 039) ===== */
(function(){
if(!window.THREE||!renderer||!scene||!window.BUILD||!BUILD.need)return;
var T=0,KEY='bereishit.day',S={d:'',i:0,n:0,ok:0,seen:{}};try{S=JSON.parse(localStorage.getItem(KEY)||'null')||S}catch(e){}
function save(){if(wiped)return;try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function dayKey(){var d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()}
function fresh(){var k=dayKey();if(S.d!==k){S={d:k,i:Math.floor(Date.now()/864e5)%5,n:0,ok:0,seen:{}};save()}}
/* ---------- מה מתקרב ---------- */
var H={
hanuka:{c:[0x4fa9f0,0xffffff,0xffc93a],big:'chnk',items:[['chnk','חֲנֻכִּיָּה',0],['f_svivon','סְבִיבוֹן',.62],['latke','לְבִיבָה',.62],['flame','נֵר',0]],line:'חֲנֻכָּה בָּעִיר!'},
purim:{c:[0xff5d7d,0xffc93a,0x9b7bef],big:'megil',items:[['megil','מְגִלָּה',0],['raash','רַעֲשָׁן',.6],['misl','מִשְׁלוֹחַ מָנוֹת',.7],['w_h_crown','תַּחְפֹּשֶׂת',.7]],line:'פּוּרִים בָּעִיר!'},
pesach:{c:[0xf0d49a,0x9b7bef,0xffffff],big:'matza',items:[['matza','מַצָּה',.62],['maror','מָרוֹר',.62],['charos','חֲרֹסֶת',.62],['afiko','אֲפִיקוֹמָן',.62]],line:'פֶּסַח בָּעִיר!'},
sukot:{c:[0x5cbb4c,0xffc93a,0xff9f3a],big:'@suka',items:[['@suka','סֻכָּה',0],['lulavf','לוּלָב',.62],['etrogf','אֶתְרוֹג',.8],['hadas','הֲדַס',.62]],line:'סֻכּוֹת בָּעִיר!'},
shabat:{c:[0xffffff,0xffe08a,0x8fcbf5],big:'',items:[['candles','נֵרוֹת',.7],['chala','חַלָּה',.62],['cup','קִדּוּשׁ',.62]],line:'שַׁבָּת מִתְקָרֶבֶת!'}};
function which(now){var h=hebDate(now),m=h.m,d=h.d;
 if(m==='כסלו'&&d>=18||m==='טבת'&&d<=2||m==='טבת'&&d===3&&hebDate(new Date(+now-3*864e5)).d===29)return 'hanuka';
 if((m==='אדר'||m==='אדר ב')&&d<=15)return 'purim';if(m==='ניסן'&&d<=22)return 'pesach';if(m==='תשרי'&&d>=11&&d<=23)return 'sukot';
 return now.getDay()===5||now.getDay()===4&&now.getHours()>=15?'shabat':''}
/* כמה נרות דולקים: ביום רואים את נרות הערב שעבר, ומהערב את הנרות של היום הבא */
function lights(now){var h=hebDate(now),n=0;if(h.m==='כסלו'&&h.d>=24)n=h.d-24;else if(h.m==='טבת'){var k=hebDate(new Date(+now-h.d*864e5)).d;n=k-24+h.d}if(now.getHours()>=17&&(n||h.m==='כסלו'&&h.d===24))n++;return Math.max(0,Math.min(8,n))}
/* ---------- העיר מתקשטת ---------- */
var grp=null,cur='',tap=[],flags=[],fl=[],colN=0;
function mdl(id){return id.charAt(0)==='w'?(MD.G[id]?(function(){var g=new THREE.Group();g.add(MD.mesh(id));return g})():null):BUILD.shot(id)}
function clearH(){if(grp)scene.remove(grp);grp=null;tap=[];flags=[];fl=[];while(colN>0){colliders.pop();colN--}cur=''}
function deco(k,now){clearH();cur=k;if(!k)return;var q=H[k];grp=new THREE.Group();scene.add(grp);
 /* שרשרת דגלונים בין הפנסים */
 var G=new THREE.BufferGeometry();G.setAttribute('position',new THREE.Float32BufferAttribute([-.32,0,0,.32,0,0,0,-.72,0],3));G.computeVertexNormals();var P=[[-6,6],[6,6],[6,-6],[-6,-6],[-6,6]];
 for(var s=0;s<4;s++)for(var i=0;i<9;i++){var t=(i+.5)/9,a=P[s],b=P[s+1],m=new THREE.Mesh(G,new THREE.MeshStandardMaterial({color:q.c[(i+s)%q.c.length],side:THREE.DoubleSide,roughness:.7}));m.position.set(a[0]+(b[0]-a[0])*t,3.95-Math.sin(t*Math.PI)*.75,a[1]+(b[1]-a[1])*t);m.rotation.y=s%2?Math.PI/2:0;m.castShadow=true;grp.add(m);flags.push(m)}
 /* שולחן חג עגול בכיכר, והחפצים עליו */
 var X=-6.3,Z=2.6,tb=new THREE.Group();tb.position.set(X,0,Z);grp.add(tb);
 function cy(r1,r2,h,c,y){var m=new THREE.Mesh(new THREE.CylinderGeometry(r1,r2,h,40),new THREE.MeshStandardMaterial({color:c,roughness:.6}));m.position.y=y;m.castShadow=m.receiveShadow=true;tb.add(m)}
 cy(.35,.6,1.15,0xb97b45,.58);cy(2.1,2.1,.16,0xffffff,1.22);cy(2.16,2.3,.42,q.c[0],1.05);collide(X,Z,2.3);colN++;
 var I=q.items.filter(function(x){return x[2]});I.forEach(function(x,i){var a=i/I.length*6.283+.5,g=mdl(x[0]);if(!g)return;var o=new THREE.Group();g.scale.setScalar(x[2]*1.25);if(x[0].charAt(0)==='w')g.position.y=-1.55;o.add(g);o.position.set(X+Math.cos(a)*1.22,1.3,Z+Math.sin(a)*1.22);o.rotation.y=.5;grp.add(o);item(o,x[1])});
 /* החפץ הגדול של החג */
 if(q.big&&q.big!=='matza'){var B=mdl(q.big);if(B){var o=new THREE.Group(),sc={chnk:2.1,megil:1.9,'@suka':1.5}[q.big]||1.6;B.scale.setScalar(sc);o.add(B);o.position.set(4.9,0,-2.4);o.rotation.y=-.25;grp.add(o);collide(4.9,-2.4,1.8);colN++;item(o,q.items[0][1]);
  if(k==='hanuka'){var n=lights(now),L=n?[[0,2.5]]:[];for(i=0;i<n;i++){var j=i<4?4-i:i-3;L.push([(i<4?1:-1)*.36*j,2.12])}L.forEach(function(p){var f=BUILD.shot('flame');if(!f)return;f.scale.setScalar(1.15);f.position.set(p[0]*sc,p[1]*sc,0);f.traverse(function(z){if(z.isMesh){z.material=z.material.clone();z.material.emissive=new THREE.Color(0xffa030);z.material.emissiveIntensity=.7;z.castShadow=false}});o.add(f);fl.push(f)});if(n){var pl=new THREE.PointLight(0xffb45a,18,12,1.7);pl.position.set(0,5,1.2);o.add(pl)}}}}}
function item(o,w){o.userData.y=o.position.y;tap.push({g:o,w:w,h:0})}
function touch(q){q.h=1;var s=q.w.split(' ').map(wordSay).join(' ');say('<span class="serif">'+q.w+'</span>',s+'!',4200);chime([660,880]);hit('word');
 if(!S.seen[q.w]){S.seen[q.w]=1;save();earn(1);if(tap.every(function(x){return S.seen[x.w]})&&!S.seen['*']){S.seen['*']=1;save();setTimeout(function(){confetti();if(window.TR)TR.stars(14);earn(3)},1300)}}}
function refresh(now){now=now||new Date();fresh();var k=shabbatLocked(now)?'':which(now);if(k===cur)return;if(!k){clearH();return}
 BUILD.need(function(){deco(k,now);if(started&&playing&&!uiBlocked()&&H[k])setTimeout(function(){if(!uiBlocked()&&!spk)speak(H[k].line)},9000)})}
/* ---------- משימה יומית ---------- */
var M=[{k:'find',t:'נִמְצָא אוֹת אַחַת!',n:1,ic:'🔍'},{k:'word',t:'נִקְרָא שָׁלוֹשׁ מִלִּים!',n:3,ic:'📖',ok:function(){return tap.length>2||gate>0}},{k:'buy',t:'נִקְנֶה דָּבָר אֶחָד בַּשּׁוּק!',n:1,ic:'🛒',ok:function(){return coins>=3}},{k:'visit',t:'נְבַקֵּר בְּבַיִת אֶחָד!',n:1,ic:'🏡'},{k:'jump',t:'נִקְפֹּץ חָמֵשׁ פְּעָמִים!',n:5,ic:'⭐'}];
var bt=document.createElement('button');bt.id='dayBtn';bt.dataset.act='dayTask';bt.setAttribute('aria-label','המשימה של היום');
var css=document.createElement('style');css.textContent='#dayBtn{position:fixed;left:12px;top:calc(66px + env(safe-area-inset-top,0px));z-index:29;width:62px;height:62px;border-radius:20px;border:3px solid #17324a;background:#fff3c9;box-shadow:0 4px 0 #17324a;font-size:32px;line-height:1;padding:0;display:none}#dayBtn i{position:absolute;right:-9px;bottom:-9px;min-width:27px;height:27px;border-radius:14px;background:#2e9e5b;color:#fff;border:2.5px solid #fff;font:800 14px/22px Heebo,sans-serif;padding:0 3px}#dayBtn.ok{background:#c9f0d2}#dayBtn.go{animation:mkA .9s infinite alternate ease-in-out}body.trip #dayBtn{display:none!important}@media(max-width:700px) and (orientation:portrait){#dayBtn{top:calc(138px + env(safe-area-inset-top,0px))}}@media(max-height:500px){#dayBtn{width:52px;height:52px;font-size:26px;top:60px}}';document.head.appendChild(css);document.body.appendChild(bt);
function task(){fresh();var m=M[S.i%M.length],g=0;while(m.ok&&!S.ok&&!S.n&&!m.ok()&&g++<5){S.i++;m=M[S.i%M.length]}return m}
function paint(){var m=task(),on=started&&playing&&$('hud').style.display!=='none'&&!uiBlocked();bt.style.display=on?'block':'none';var k=S.i+'|'+S.n+'|'+S.ok;if(bt.__k===k)return;bt.__k=k;bt.innerHTML=m.ic+'<i>'+(S.ok?'✓':S.n+'/'+m.n)+'</i>';bt.classList.toggle('ok',!!S.ok);bt.classList.toggle('go',!S.ok&&!S.told)}
function hit(k){var m=task();if(S.ok||m.k!==k)return;S.n++;if(S.n>=m.n){S.ok=1;setTimeout(function(){confetti();if(window.TR)TR.stars(18);earn(5);say('🏅','כָּל הַכָּבוֹד! סִיַּמְנוּ אֶת הַמְּשִׂימָה שֶׁל הַיּוֹם!',5000)},1500)}save();bt.__k=''}
function tell(){var m=task();S.told=1;save();bt.__k='';say((S.ok?'🏅 ':m.ic+' ')+'<span class="serif">'+m.t+'</span>',S.ok?'סִיַּמְנוּ אֶת הַמְּשִׂימָה שֶׁל הַיּוֹם!':'הַמְּשִׂימָה שֶׁל הַיּוֹם! '+m.t,6000)}
window.DAY={hit:hit,tell:tell,refresh:refresh,which:which,lights:lights,state:function(){return{S:S,cur:cur,tap:tap}},reset:function(){S={d:'',i:0,n:0,ok:0,seen:{}}}};
if(window.FUN){var f0=FUN.taps;FUN.taps=function(add){f0&&f0(add);tap.forEach(function(q){add(q.g,function(){touch(q)})})}}
var w0=window.worldTick,nx=0;window.worldTick=function(dt){w0(dt);T+=dt;nx-=dt;if(nx<0&&started&&window.modelsReady){nx=30;refresh()}
 flags.forEach(function(m,i){m.rotation.x=Math.sin(T*2.2+i*.7)*.22});fl.forEach(function(f,i){f.scale.set(1.15,1.15*(1+Math.sin(T*9+i*2)*.12),1.15)});
 tap.forEach(function(q){if(q.h>0){q.h=Math.max(0,q.h-dt*1.5);q.g.position.y=q.g.userData.y+Math.abs(Math.sin(q.h*9.42))*.6*q.h}})};
setInterval(paint,400);
})();
