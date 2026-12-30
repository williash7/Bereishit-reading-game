/* ===== יומן הלמידה של הילד, הסיכום להורה, ונתוני שימוש בלי שמות =====
   היומן נשמר עם ההתקדמות של הילד: כל יום [שניות, נכון, טעות, משימות], ולכל צליל כמה פעמים הצליח וכמה התבלבל.
   לשרת נשלחים רק: מספר אקראי של המכשיר, גיל, זמן, שלב וסכומי תשובות. המדינה נקבעת בשרת. */
window.STAT=(function(){
var KEY='bereishit.log',OFF='brsnostat',D={d:{},L:{}};
function read(s){var o;try{o=JSON.parse(s||'null')}catch(e){}o=o||{};return{d:o.d||{},L:o.L||{}}}
try{D=read(localStorage.getItem(KEY))}catch(e){}
function day(t){var d=t?new Date(t):new Date();return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function rec(){var k=day();return D.d[k]=D.d[k]||{t:0,g:0,b:0,m:0}}
var dirty=false;function save(){if(!dirty||typeof wiped!=='undefined'&&wiped)return;dirty=false;var k=Object.keys(D.d).sort();while(k.length>120)delete D.d[k.shift()];try{localStorage.setItem(KEY,JSON.stringify(D))}catch(e){}}
function off(){try{return localStorage.getItem(OFF)==='1'}catch(e){return false}}
function toggle(){try{if(off())localStorage.removeItem(OFF);else localStorage.setItem(OFF,'1')}catch(e){}}
function rid(){var a=new Uint8Array(14),s='';crypto.getRandomValues(a);for(var i=0;i<14;i++)s+='abcdefghijklmnopqrstuvwxyz012345'[a[i]&31];return s}
var dev='';try{dev=localStorage.getItem('brsdev')||'';if(!/^[a-z0-9]{14}$/.test(dev)){dev=rid();localStorage.setItem('brsdev',dev)}}catch(e){dev=rid()}
var N;function fresh(){N={s:rid(),t:0,m:0,g:0,b:0,L:{},sent:-1,last:Date.now()}}fresh();
function ans(l,ok){if(!l)return;l=String(l).normalize('NFC');var r=rec();r[ok?'g':'b']++;var q=D.L[l]=D.L[l]||{g:0,b:0};q[ok?'g':'b']++;var z=N.L[l]=N.L[l]||[0,0];z[ok?0:1]++;N[ok?'g':'b']++;dirty=true;act=Date.now()}
var g0=goodAnswer;goodAnswer=function(l){ans(l,1);return g0(l)};var b0=badAnswer;badAnswer=function(l){ans(l,0);return b0(l)};
var c0=completeMission;completeMission=function(k,c){var i=missionIdx,g=gate,r=c0(k,c);if(missionIdx!==i||gate!==g){rec().m++;N.m++;dirty=true}return r};
/* זמן משחק: רק כשהמסך פתוח ונגעו במשהו בדקה וחצי האחרונות */
var act=Date.now(),lt=Date.now(),n=0;['pointerdown','keydown','touchstart'].forEach(function(e){addEventListener(e,function(){act=Date.now()},{passive:true,capture:true})});
setInterval(function(){var q=Date.now(),s=Math.min(6,(q-lt)/1000);lt=q;if(document.hidden||typeof started==='undefined'||!started||restShown||q-act>90000)return;
 if(q-N.last>9e5)fresh();N.last=q;N.t+=s;rec().t+=s;dirty=true;if(++n%3===0)save();if(n%12===0)send()},5000);
/* ---------- לשרת ---------- */
var ON=/^https:$/.test(location.protocol)&&!navigator.webdriver||window.STATTEST,ls=0;
function send(end){if(!ON||off()||window.FAM&&FAM.holy())return;var t=Math.round(N.t);if(t===N.sent&&!Object.keys(N.L).length)return;var b={op:'beat',d:dev,s:N.s,t:t,a:window.FAM?FAM.age():0,st:gate,m:N.m,ok:N.g,bad:N.b,mob:matchMedia('(pointer:coarse)').matches?1:0,v:+($('verN')||{}).textContent||0},q=Date.now();
 if(end||q-ls>24e4){b.L=N.L;N.L={};ls=q}N.sent=t;var s=JSON.stringify(b);try{if(end&&navigator.sendBeacon&&navigator.sendBeacon('api/stat',new Blob([s],{type:'application/json'})))return;fetch('api/stat',{method:'POST',headers:{'content-type':'application/json'},body:s,keepalive:true}).catch(function(){})}catch(e){}}
setTimeout(function(){ls=Date.now();send()},4000);
function leave(){save();send(true)}addEventListener('pagehide',leave);document.addEventListener('visibilitychange',function(){if(document.hidden)leave()});
/* ---------- הסיכום להורה ---------- */
var el=null;function view(id){if(!id||!window.FAM||id===FAM.state().F.active){save();return{D:D,k:FAM.state().F.kids.filter(function(k){return k.id===FAM.state().F.active})[0]||{},gate:gate,open:gatesOpen,syl:Object.keys(learnedSyl).length,g:gender}}
 var o=FAM.keysOf(id),s={};try{s=JSON.parse(o['bereishit.save']||'{}')||{}}catch(e){}return{D:read(o[KEY]),k:FAM.state().F.kids.filter(function(k){return k.id===id})[0]||{},gate:s.gate||0,open:s.gatesOpen||1,syl:Object.keys(s.syl||{}).length,g:s.gender}}
function min(s){return Math.round(s/60)}
function sum(X,a,b){var r={t:0,g:0,b:0,m:0,n:0};for(var i=a;i<b;i++){var q=X.d[day(Date.now()-i*864e5)];if(q&&q.t>20){r.t+=q.t;r.g+=q.g;r.b+=q.b;r.m+=q.m;r.n++}}return r}
function pct(r){return r.g+r.b?Math.round(100*r.g/(r.g+r.b)):0}
/* ניתוח במילים: רק מה שהמספרים באמת מראים */
function words(V,w,p,wk,gd){var f=V.g==='girl',o=[];if(!w.n)return['עוד אין מספיק נתונים מהשבוע האחרון. אחרי כמה דקות משחק יופיע כאן סיכום.'];
 o.push((f?'שיחקה':'שיחק')+' השבוע '+(w.n===1?'ביום אחד':'ב־'+w.n+' ימים')+', בממוצע '+Math.max(1,min(w.t/w.n))+' דקות ביום.');
 if(w.g+w.b>=10){var a=pct(w);o.push(a>=85?'רוב התשובות נכונות ('+a+'%). אפשר להתקדם.':a>=65?a+'% מהתשובות נכונות. זה קצב טוב, עם מקום לחזרה.':a+'% מהתשובות נכונות. כדאי לחזור על השלב הנוכחי לפני שממשיכים.');
  if(p.g+p.b>=10){var c=a-pct(p);if(Math.abs(c)>=5)o.push(c>0?'שיפור של '+c+' נקודות לעומת השבוע שלפניו.':'ירידה של '+-c+' נקודות לעומת השבוע שלפניו.')}}
 if(wk.length)o.push('כדאי לתרגל יחד: '+wk.slice(0,3).map(function(x){return x.l}).join(' , ')+'.');if(gd.length)o.push((f?'יודעת':'יודע')+' היטב: '+gd.slice(0,4).map(function(x){return x.l}).join(' , ')+'.');return o}
function report(id){if(!window.CH){var s=document.createElement('script');s.src='charts.js';s.onload=function(){report(id)};document.head.appendChild(s);return}
 var V=view(id),X=V.D,w=sum(X,0,7),p=sum(X,7,14),A=Object.keys(X.L).map(function(l){var q=X.L[l],n=q.g+q.b;return{l:l,n:n,r:n?q.g/n:0,q:q}}).filter(function(x){return x.n>=4}),wk=A.filter(function(x){return x.r<.8}).sort(function(a,b){return a.r-b.r}).slice(0,6),gd=A.filter(function(x){return x.r>=.9}).sort(function(a,b){return b.n-a.n}),nm=V.k.name||(V.g==='girl'?'הילדה':'הילד'),ag=window.FAM?FAM.age(V.k):0,run=0;
 for(var i=X.d[day()]?0:1;X.d[day(Date.now()-i*864e5)]||new Date(Date.now()-i*864e5).getDay()===6;i++){if(X.d[day(Date.now()-i*864e5)])run++;if(i>200)break}
 if(!el){el=document.createElement('div');el.id='rep';document.body.appendChild(el);var c=document.createElement('style');c.textContent='#rep{position:fixed;inset:0;z-index:98;display:none;overflow:auto;background:#eaf3f8;direction:rtl;color:#17324a;font-family:Rubik,Heebo,sans-serif;-webkit-overflow-scrolling:touch}#rep.on{display:block}#rep .in{max-width:860px;margin:0 auto;padding:max(14px,env(safe-area-inset-top,0px)) 14px 40px}#rep header{display:flex;align-items:center;gap:12px;margin-bottom:14px}#rep header img{width:72px;height:72px;border-radius:50%;background:#c9ecfb;object-fit:contain}#rep h1{font-size:26px;line-height:1.2;margin:0;flex:1}#rep h1 small{display:block;font-size:16px;font-weight:500;opacity:.8}#rep .x{width:56px;height:56px;min-height:0;border:3px solid #17324a;border-radius:18px;background:#ffd75e;font-size:26px;padding:0;color:#17324a}#rep section{background:#fff;border-radius:20px;padding:16px;margin-bottom:14px}#rep h2{font-size:19px;margin:0 0 10px}#rep .ti{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-bottom:14px}@media(max-width:600px){#rep .ti{grid-template-columns:1fr 1fr}}#rep .ti div{background:#fff;border-radius:18px;padding:12px 14px}#rep .ti b{display:block;font-size:30px;line-height:1.15}#rep .ti span{font-size:15px;opacity:.8}#rep ul{margin:0;padding:0 20px 0 0;font-size:17px;line-height:1.6}#rep .chb b{font:700 30px/1.35 "Frank Ruhl Libre",serif;min-width:44px;text-align:center}';document.head.appendChild(c);el.addEventListener('click',function(e){if(e.target.closest('.x'))el.className=''})}
 var pic=/^data:image\/(webp|png);base64,[A-Za-z0-9+\/=]+$/.test(V.k.pic||'')?'<img src="'+V.k.pic+'" alt="">':'';
 el.innerHTML='<div class="in"><header>'+pic+'<h1>'+CH.esc(nm)+'<small>'+(ag?'גיל '+ag+' · ':'')+'שלב '+(V.gate+1)+' מתוך '+GATE_CFG.length+'</small></h1><button class="x" aria-label="חזרה">▶</button></header><div class="ti"><div><b>'+min(w.t)+'</b><span>דקות השבוע</span></div><div><b>'+(w.g+w.b?pct(w)+'%':'–')+'</b><span>תשובות נכונות השבוע</span></div><div><b>'+V.syl+'</b><span>צלילים שנלמדו</span></div><div><b>'+run+'</b><span>ימים ברצף</span></div></div><section><h2>מה רואים בנתונים</h2><ul>'+words(V,w,p,wk,gd).map(function(t){return'<li>'+t+'</li>'}).join('')+'</ul></section><section><h2>דקות משחק, 14 הימים האחרונים</h2><div id="rpA"></div></section><section><h2>אחוז התשובות הנכונות בכל יום</h2><div id="rpB"></div></section><section><h2>צלילים שכדאי לחזק</h2><div id="rpC"></div></section></div>';el.className='on';el.scrollTop=0;
 var T=[],Q=[];for(i=13;i>=0;i--){var t=Date.now()-i*864e5,q=X.d[day(t)]||{t:0,g:0,b:0,m:0},d=new Date(t),l=d.getDate()+'.'+(d.getMonth()+1),wd='ביום '+['ראשון','שני','שלישי','רביעי','חמישי','שישי','שבת'][d.getDay()]+' '+l;T.push({l:l,v:q.t>20?Math.max(1,min(q.t)):0,t:wd+': '+min(q.t)+' דקות, '+q.m+' משימות'});Q.push({l:l,v:q.g+q.b?pct(q):0,t:wd+': '+(q.g+q.b?pct(q)+'% נכון, '+(q.g+q.b)+' תשובות':'לא שיחקו')})}
 CH.cols($('rpA'),T,{name:'דקות משחק בכל יום'});CH.table($('rpA').parentNode,['יום','דקות','נכון'],T.map(function(x,i){return[x.l,x.v,Q[i].v?Q[i].v+'%':'']}));
 if(Q.some(function(x){return x.v}))CH.cols($('rpB'),Q,{max:100,u:'%',name:'אחוז תשובות נכונות'});else $('rpB').textContent='עוד אין תשובות.';
 if(wk.length)CH.bars($('rpC'),wk.map(function(x){return{l:x.l,v:Math.round(x.r*100),s:Math.round(x.r*100)+'%',t:x.q.g+' נכון מתוך '+x.n}}),{max:100});else $('rpC').textContent=A.length?'אין כרגע צליל שמתבלבלים בו. יפה מאוד!':'אחרי עוד כמה משחקים יופיעו כאן הצלילים שמבלבלים.'}
return{report:report,off:off,toggle:toggle,send:send,save:save,day:day,state:function(){return{D:D,N:N}}}})();
