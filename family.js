/* ===== ילדים באותו מכשיר, והמשך ממכשיר אחר =====
   הילד הפעיל שמור במפתחות הרגילים של המשחק (bereishit.*). שאר האחים ארוזים במפתחות brsfam.d.*
   הקובץ נטען ראשון, לפני שהמשחק קורא את השמירה. */
window.FAM=(function(){
var LS=null;try{LS=window.localStorage;LS.getItem('x')}catch(e){LS=null}
var PRE='bereishit.',SKIP={'bereishit.intro':1,'bereishit.new':1},KEY='brsfam',F=null,frozen=false,cloud=null,busy=false,lastPull=0;
function get(k){try{return LS?LS.getItem(k):null}catch(e){return null}}
function set(k,v){try{if(LS){LS.setItem(k,v);return true}}catch(e){}return false}
function del(k){try{if(LS)LS.removeItem(k)}catch(e){}}
function store(){set(KEY,JSON.stringify(F))}
function rid(){var a=new Uint8Array(14),s='';crypto.getRandomValues(a);for(var i=0;i<14;i++)s+='abcdefghijklmnopqrstuvwxyz012345'[a[i]&31];return s}
function hash(s){var a=5381,b=52711;for(var i=0;i<s.length;i++){var c=s.charCodeAt(i);a=(a*33)^c;b=(b*31)^c}return(a>>>0).toString(36)+(b>>>0).toString(36)+s.length.toString(36)}
/* --- מה שמור לילד --- */
function liveKeys(){var o={};if(LS)for(var i=0;i<LS.length;i++){var k=LS.key(i);if(k&&k.indexOf(PRE)===0&&!SKIP[k])o[k]=LS.getItem(k)}return o}
function wipeLive(){Object.keys(liveKeys()).forEach(del)}
function kid(id){return F.kids.filter(function(k){return k.id===id})[0]}
function alive(){return F.kids.filter(function(k){return !k.del})}
function keysOf(id){if(id===F.active)return liveKeys();try{return JSON.parse(get('brsfam.d.'+id)||'{}')||{}}catch(e){return{}}}
function putKeys(id,o){if(id===F.active){wipeLive();for(var k in o)if(k.indexOf(PRE)===0&&!SKIP[k])set(k,o[k])}else set('brsfam.d.'+id,JSON.stringify(o))}
function pack(k){return{v:1,name:k.name||'',g:k.g||'',ep:k.ep||0,del:k.del?1:0,ts:k.ts||0,pic:k.pic||'',pw:k.pw||'',pin:k.pin||'',ag:k.ag||0,at:k.at||0,keys:k.del?{}:keysOf(k.id)}}
/* טביעת אצבע לפי התוכן, לפי סדר קבוע, כדי לדעת אם השתנה משהו מאז השמירה האחרונה */
function sig(p){return hash(JSON.stringify([p.name,p.g,p.ep,p.del,p.pic,p.pin||'',p.ag||0,Object.keys(p.keys).sort().map(function(k){return[k,p.keys[k]]})]))}
/* --- מיזוג: כשאותו ילד שיחק בשני מכשירים, לא מאבדים התקדמות --- */
var LAST={gate:1,minutes:1,pitch:1,fresh:1,v:1,v2:1,v3:1};
function join(n,o,k){if(n===undefined||n===null)return o;if(o===undefined||o===null)return n;
 if(Array.isArray(n)&&Array.isArray(o)){if(k!=='room'&&n.concat(o).every(function(x){return typeof x==='string'})){var r=n.slice();o.forEach(function(x){if(r.indexOf(x)<0)r.push(x)});return r}return n.length?n:o}
 if(typeof n==='object'&&typeof o==='object'&&!Array.isArray(n)&&!Array.isArray(o)){var m={},q;for(q in o)m[q]=o[q];for(q in n)m[q]=q in o?join(n[q],o[q],q):n[q];return m}
 if(typeof n==='number'&&typeof o==='number'&&!LAST[k])return Math.max(n,o);return n}
function merge(a,b){if((a.ep||0)!==(b.ep||0))return(a.ep||0)>(b.ep||0)?a:b;if(a.del||b.del)return a.del?a:b;
 var n=(a.ts||0)>=(b.ts||0)?a:b,o=n===a?b:a,r={v:1,name:n.name||o.name,g:n.g||o.g,ep:n.ep||0,del:0,ts:n.ts,pic:n.pic||o.pic,pw:n.pic?n.pw:o.pw,pin:n.pin||'',ag:n.ag||o.ag||0,at:n.ag?n.at:o.at||0,keys:{}},k;
 for(k in o.keys)r.keys[k]=o.keys[k];
 for(k in n.keys){if(!(k in o.keys)){r.keys[k]=n.keys[k];continue}try{r.keys[k]=JSON.stringify(join(JSON.parse(n.keys[k]),JSON.parse(o.keys[k]),k))}catch(e){r.keys[k]=n.keys[k]}}return r}
function unpack(id,p,rev){var k=kid(id);if(!k){k={id:id};F.kids.push(k)}k.name=p.name;k.g=p.g;k.ep=p.ep||0;k.del=p.del?1:0;k.ts=p.ts||0;k.pic=p.pic||'';k.pw=p.pw||'';k.pin=p.pin||'';k.ag=p.ag||0;k.at=p.at||0;if(rev!==undefined)k.rev=rev;if(k.del){del('brsfam.d.'+id);if(id===F.active)wipeLive()}else putKeys(id,p.keys||{});return k}
/* --- עלייה --- */
function load(){try{F=JSON.parse(get(KEY)||'null')}catch(e){F=null}
 if(!F||!F.kids||!F.kids.length){F={v:1,active:'',kids:[],code:'',pend:{}};var k={id:rid(),name:'',ep:0,rev:0,ts:Date.now()};F.kids.push(k);F.active=k.id;store()}
 F.pend=F.pend||{};
 /* מעבר בין ילדים שנקטע באמצע: משלימים אותו. מה ששיחק קודם כבר ארוז בצד */
 if(F.sw&&kid(F.sw)){var t=F.sw,o={};try{o=JSON.parse(get('brsfam.d.'+t)||'{}')||{}}catch(e){}wipeLive();F.active=t;putKeys(t,o);del('brsfam.d.'+t);delete F.sw;store()}
 if(!kid(F.active)||kid(F.active).del){var l=alive()[0];if(!l){l={id:rid(),name:'',ep:0,rev:0,ts:Date.now()};F.kids.push(l)}var d=keysOf(l.id);F.active=l.id;putKeys(l.id,d);del('brsfam.d.'+l.id);store()}
 /* עדכון שהגיע ממכשיר אחר בזמן המשחק */
 for(var id in F.pend){var p=F.pend[id];delete F.pend[id];try{take(id,p.data,p.rev)}catch(e){}}store()}
/* מה שהגיע מהענן: אם אין כאן שינוי שלא נשמר — לוקחים; אחרת ממזגים, והמיזוג יעלה בשמירה הבאה */
function take(id,data,rev){var c=JSON.parse(data),k=kid(id);if(!k){unpack(id,c,rev);kid(id).sig=kid(id).last=sig(pack(kid(id)));return true}
 var me=pack(k),clean=k.sig===sig(me),r=clean||!k.rev&&!Object.keys(me.keys).length?c:merge(me,c);var b4=core(me);unpack(id,r,rev);k.sig=sig(c);var now=pack(k);k.last=sig(now);return b4!==core(now)}
/* האם השתנה המשחק עצמו (ולא רק השם או התמונה) */
function core(p){return hash(JSON.stringify([p.ep,p.del,Object.keys(p.keys).sort().map(function(k){return[k,p.keys[k]]})]))}
load();
/* --- הענן --- */
/* הסיסמה לא נשמרת ולא נשלחת. נגזר ממנה מפתח, והוא נשמר במכשיר */
function derive(p,cd){var e=new TextEncoder();return crypto.subtle.importKey('raw',e.encode(p.trim().normalize('NFC')),'PBKDF2',false,['deriveBits']).then(function(k){return crypto.subtle.deriveBits({name:'PBKDF2',hash:'SHA-256',salt:e.encode('bereishit|'+cd),iterations:210000},k,256)}).then(function(b){return Array.prototype.map.call(new Uint8Array(b),function(x){return('0'+x.toString(16)).slice(-2)}).join('')})}
function api(b,keep){if(!b.key&&F.key)b.key=F.key;return fetch('api/family',{method:'POST',headers:{'content-type':'application/json'},body:b=JSON.stringify(b),keepalive:!!keep&&b.length<60000}).then(function(r){return r.json().then(function(j){j.st=r.status;return j},function(){return{err:'net',st:r.status}})},function(){return{err:'net',st:0}})}
function holy(){try{return typeof holyNow==='function'&&holyNow(new Date())}catch(e){return false}}
function touch(){var k=kid(F.active);if(!k||frozen)return;var s=sig(pack(k));if(s!==k.last){k.last=s;k.ts=Date.now();store()}}
/* מעלים כל ילד שהשתנה. אם מכשיר אחר הקדים — ממזגים ומנסים שוב */
function push(keep){if(!F.code||frozen||busy||F.bad==='none'||F.bad==='pass'||holy())return Promise.resolve();touch();var L=F.kids.filter(function(k){return k.sig!==sig(pack(k))&&!F.pend[k.id]});if(!L.length)return Promise.resolve();busy=true;
 return L.reduce(function(p,k){return p.then(function(){return one(k,keep,0)})},Promise.resolve()).then(function(){busy=false;store();status()},function(){busy=false})}
function one(k,keep,n){var p=pack(k),s=sig(p),id=k.id;return api({op:'push',code:F.code,id:id,rev:k.rev||0,data:JSON.stringify(p)},keep).then(function(j){
  if(j.ok){k.rev=j.rev;k.sig=s;F.saved=Date.now();F.bad='';return}
  if(j.err==='old'&&j.kid&&n<2){if(id===F.active&&playingNow()){F.pend[id]={data:j.kid.data,rev:j.kid.rev};return}var ch=take(id,j.kid.data,j.kid.rev);store();if(id===F.active&&ch){reload();return}return one(k,keep,n+1)}
  F.bad=j.err==='none'||j.err==='pass'?j.err:'net'})}
function playingNow(){function on(i){var e=document.getElementById(i);return !!e&&e.classList.contains('on')}if(!document.body)return false;
 return !on('ov-menu')||on('ov-panel')||on('ov-parent')||on('ov-friend')||!!window.tripOn||document.body.classList.contains('intro')||(scr!==''&&scr!=='pick')}
function pull(){if(!F.code||frozen||holy())return Promise.resolve(false);lastPull=Date.now();return api({op:'pull',code:F.code}).then(function(j){if(frozen)return false;if(!j.ok){F.bad=j.err==='none'||j.err==='pass'?j.err:'net';status();if(j.err==='pass')ui();return false}F.bad='';F.saved=F.saved||Date.now();var again=false;touch();
  j.kids.forEach(function(c){var k=kid(c.id);if(k&&k.rev===c.rev)return;if(c.id===F.active&&playingNow()){F.pend[c.id]={data:c.data,rev:c.rev};return}var a=F.active;if(take(c.id,c.data,c.rev)&&c.id===a)again=true});
  if(kid(F.active).del)again=true;store();status();if(again){reload();return true}ui();return push().then(function(){return false})})}
function reload(){if(frozen)return;freeze();if(scr!=='pick'&&scr!=='code'&&scr!=='who')try{sessionStorage.setItem('brs.hi','1')}catch(e){}cover();location.reload()}
/* עוצרים את השמירות של המשחק, כדי שלא ידרסו את מה שהוחלף */
function freeze(){frozen=true;try{wiped=true}catch(e){}}
/* מספר סודי לילד: 4 ספרות, נגד אחים סקרנים. נשמר כטביעת אצבע */
function pinOf(id,p){return hash('pin|'+id+'|'+p)}
/* --- החלפת ילד --- */
function sw(id){if(frozen)return;if(id===F.active){hide();hi();return}try{saveState()}catch(e){}touch();
 if(!set('brsfam.d.'+F.active,JSON.stringify(liveKeys()))){say2('אֵין מָקוֹם בַּמַּכְשִׁיר');return}
 F.sw=id;store();if(F.code)push(true);freeze();try{sessionStorage.setItem('brs.hi','1')}catch(e){}
 function go(){cover();location.reload()}setTimeout(go,window.FAST?20:450)}
/* הגיל נשמר עם התאריך שבו נבחר, וגדל לבד בכל שנה */
function age(k){k=k||kid(F.active);return k&&k.ag?Math.min(18,k.ag+Math.floor((Date.now()-(k.at||Date.now()))/31557600000)):0}
function setAge(k,a){a=+a||0;if(a===age(k))return;k.ag=a;k.at=Date.now();k.ts=Date.now()}
function add(name,g){var c=kid(F.active),k={id:rid(),name:name,g:g,ep:0,rev:0,ts:Date.now()};F.kids.push(k);
 /* אח חדש מקבל את ההגדרות של ההורה, ומתחיל מהתחלה */
 try{var s=JSON.parse(get('bereishit.save')||'null')||{};set('brsfam.new.'+k.id,JSON.stringify({gender:g,pron:s.pron,finalName:s.finalName,pitch:s.pitch,minutes:s.minutes,place:s.place,voice:s.voice}))}catch(e){}store();return k}
/* נקרא מ־loadState כשאין עדיין שמירה לילד */
function fresh(){try{return JSON.parse(get('brsfam.new.'+F.active)||'null')||(kid(F.active).g?{gender:kid(F.active).g}:null)}catch(e){return null}}
function remove(id){var k=kid(id);if(!k)return;k.del=1;k.ts=Date.now();k.pic='';del('brsfam.d.'+id);del('brsfam.new.'+id);store();
 if(id===F.active){var n=alive()[0]||add('','');F.sw=n.id;wipeLive();store();if(F.code)push(true);freeze();setTimeout(function(){cover();location.reload()},400);return}
 push();ui()}
/* התחלה מחדש לילד אחד: גם בשאר המכשירים */
function reset(){var k=kid(F.active);k.ep=(k.ep||0)+1;k.ts=Date.now();k.pic='';delete F.pend[k.id];store();frozen=true}
/* --- קוד המשפחה --- */
function code(){var a=new Uint32Array(10),s='';crypto.getRandomValues(a);for(var i=0;i<10;i++)s+=a[i]%10;return s}
/* שם משתמש: אותיות בעברית או באנגלית, ספרות, נקודה ומקף. אותיות גדולות וקטנות שוות */
function user(s){return String(s||'').normalize('NFC').replace(/[\u0591-\u05c7\u200e\u200f\s]/g,'').toLowerCase()}
function okUser(u){return /^[a-z0-9\u05d0-\u05ea._-]{3,24}$/.test(u)&&!/^\d+$/.test(u)}
function legacy(){return /^\d{10}$/.test(F.code)}
function nice(c){return !/^\d{10}$/.test(c)?c:c.slice(0,3)+'-'+c.slice(3,6)+'-'+c.slice(6)}
function turnOn(pw,u){var c=u||code(),ky;return derive(pw,c).then(function(k){ky=k;return api({op:'new',code:c,key:k})}).then(function(j){if(j.ok){F.code=c;F.key=ky;F.bad='';store();return push().then(function(){return true})}return j.err||'net'})}
function rename(u,pw){var ky;return push().then(function(){return derive(pw,u)}).then(function(k){ky=k;return api({op:'rename',code:F.code,to:u,next:k})}).then(function(j){if(j.ok){F.code=u;F.key=ky;F.bad='';store();return true}return j.err||'net'})}
/* יציאה מהחשבון במחשב שאינו שלנו: קודם מוודאים שהכול נשמר בענן, ואז מנקים את המכשיר */
function out(){try{saveState()}catch(e){}return pull().then(function(){return push()}).then(function(){if(F.bad||F.kids.some(function(k){return k.sig!==sig(pack(k))}))return false;freeze();if(LS){var L=[];for(var i=0;i<LS.length;i++){var k=LS.key(i);if(/^(bereishit\.|brsfam|brstime|brsparent)/.test(k)&&k!=='bereishit.intro')L.push(k)}L.forEach(del)}cover();location.reload();return true})}
function link(){return location.origin+location.pathname.replace(/index\.html$/,'')+'#k='+encodeURIComponent(F.code)}
/* התחברות במכשיר חדש. who: לאיזה ילד לצרף משחק שכבר היה כאן */
function setPass(pw){return derive(pw,F.code).then(function(k){if(F.bad==='pass')return api({op:'pull',code:F.code,key:k}).then(function(j){if(j.ok){F.key=k;F.bad='';store();push()}return j});return api({op:'pass',code:F.code,next:k}).then(function(j){if(j.ok){F.key=k;store()}return j})})}
function join2(c,who,ky){return api({op:'pull',code:c,key:ky}).then(function(j){if(!j.ok)return j;var a=F.active,me=kid(a),had=has(a),L=j.kids.filter(function(k){try{return !JSON.parse(k.data).del}catch(e){return false}});
  if(had&&who===undefined&&L.length){j.ask=L.map(function(k){var d=JSON.parse(k.data);return{id:k.id,name:d.name,pic:d.pic,g:d.g}});return j}
  try{saveState()}catch(e){}touch();var mine=pack(me);F.code=c;F.key=ky;F.bad='';F.pend={};F.kids.forEach(function(k){k.rev=0;k.sig=''});
  j.kids.forEach(function(k){if(k.id!==a)take(k.id,k.data,k.rev);else take(a,k.data,k.rev)});
  if(who&&kid(who)&&who!==a){var t=kid(who),p=pack(t);mine.ep=p.ep;mine.name=p.name;mine.g=p.g;mine.pin=p.pin;if(p.ag){mine.ag=p.ag;mine.at=p.at}var rv=t.rev,sg=t.sig;unpack(who,merge(mine,p),rv);t.sig=sg;drop(a,who)}
  else if(!had&&L.length&&!L.some(function(k){return k.id===a}))drop(a,L[0].id);
  store();return{ok:1,moved:true}})}
/* הפרופיל הריק שהיה במכשיר לא נחוץ יותר */
function drop(a,to){var o=keysOf(to);F.kids=F.kids.filter(function(k){return k.id!==a});wipeLive();F.active=to;putKeys(to,o);del('brsfam.d.'+to)}
function has(id){try{var s=JSON.parse(keysOf(id)['bereishit.save']||'null');return !!(s&&(s.friend||Object.keys(s.syl||{}).length))}catch(e){return false}}
function off(erase){var c=F.code;function end(){F.code='';F.key='';F.bad='';F.saved=0;F.pend={};F.kids=F.kids.filter(function(k){return !k.del});F.kids.forEach(function(k){k.rev=0;k.sig=''});store();ui()}
 if(!erase){return push().then(end)}return api({op:'erase',code:c}).then(function(j){if(j.ok||j.err==='none')end();else{F.bad='net';ui()}return j})}

/* ================= מסכים ================= */
var el=null,scr='',st={};
var css='#fam{position:fixed;inset:0;z-index:97;display:none;overflow:auto;background:#8fd3f4 url(assets/bg/map-p.webp) center/cover;font-family:Rubik,Heebo,sans-serif;color:#17324a;direction:rtl;text-align:center}#fam.on{display:flex}@media(min-aspect-ratio:1/1){#fam{background-image:url(assets/bg/map-l.webp)}}'+
'#fam .in{margin:auto;width:min(94vw,860px);padding:18px 10px;display:flex;flex-direction:column;align-items:center;gap:min(2.6vh,20px)}#fam h1{margin:0;font:700 clamp(38px,8.4vw,76px)/1.25 "Frank Ruhl Libre","Heebo",serif;background:#fffdf4;border:4px solid #17324a;border-radius:28px;padding:0 .7em .1em;box-shadow:0 7px 0 #17324a}'+
'#fam .ks{display:flex;flex-wrap:wrap;justify-content:center;gap:min(3.4vw,22px)}#fam .kd{width:min(41vw,30vh,220px);border:4px solid #17324a;border-radius:32px;background:linear-gradient(#fffdf4,#ffeec6);box-shadow:0 8px 0 #17324a;padding:8px 6px 10px;color:#17324a;animation:tlIn .45s cubic-bezier(.2,1.6,.5,1) backwards}#fam .kd:nth-child(2){animation-delay:.07s}#fam .kd:nth-child(3){animation-delay:.14s}#fam .kd:nth-child(4){animation-delay:.21s}#fam .kd:nth-child(n+5){animation-delay:.28s}#fam .kd img,#fam .kd .no{display:block;width:100%;aspect-ratio:1;object-fit:contain;border-radius:24px;background:#c9ecfb}#fam .kd.g img,#fam .kd.g .no{background:#ffdbe8}#fam .kd b{display:block;font-size:clamp(20px,5vw,34px);line-height:1.35;min-height:1.35em;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#fam .kd b img{display:inline-block!important;width:1em!important;height:1em!important;aspect-ratio:auto;background:none!important;border-radius:0;vertical-align:-.12em}#fam .kd.me{outline:7px solid #ffd75e}#fam .plus .no{background:#ffffffaa;font:900 min(24vw,18vh,130px)/1 Rubik,sans-serif;display:flex;align-items:center;justify-content:center;color:#2e9e5b}#fam .many .kd{width:min(28vw,21vh,180px)}'+
'#fam .bx{background:#fffdf4;border:4px solid #17324a;border-radius:28px;box-shadow:0 8px 0 #17324a;padding:20px 18px;width:min(92vw,520px);box-sizing:border-box;display:flex;flex-direction:column;gap:14px;font-size:19px;line-height:1.45}#fam .bx h2{margin:0;font-size:28px}#fam .bx p{margin:0}#fam input{font:900 30px Rubik,Heebo,sans-serif;text-align:center;padding:12px;border:3px solid #17324a;border-radius:18px;width:100%;box-sizing:border-box;background:#fff;color:#17324a}#fam .rw{display:flex;gap:12px}#fam .bt{flex:1;min-height:62px;border:3px solid #17324a;border-radius:20px;background:#ffd75e;color:#17324a;font-weight:900;font-size:22px;box-shadow:0 5px 0 #17324a;padding:8px 12px}#fam .bt.ok{background:#2e9e5b;color:#fff}#fam .bt.w{background:#fff}#fam .bt.s{background:#8be0a8}#fam .bt[disabled]{opacity:.5}#fam .er{color:#c0392b;font-weight:800;min-height:1.4em}#fam .bk{position:fixed;top:12px;right:12px;width:62px;height:62px;border-radius:20px;border:3px solid #17324a;background:#ffd75e;box-shadow:0 5px 0 #17324a;font-size:32px;z-index:2;padding:0}'+
'#famChip{direction:rtl;position:absolute;z-index:5;left:8px;top:12.6%;display:flex;align-items:center;gap:7px;border:3px solid #17324a;border-radius:999px;background:#fffdf4;color:#17324a;font-weight:900;font-size:clamp(15px,3.6vw,20px);padding:3px 5px 3px 14px;box-shadow:0 4px 0 #17324a;min-height:0;max-width:44vw}#famChip img,#famChip i{width:44px;height:44px;border-radius:50%;background:#c9ecfb;object-fit:contain;font-style:normal;font-size:28px;line-height:44px}#famChip span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'+
'#famP{grid-column:1/-1;text-align:right}#fam .pn{align-items:center;gap:9px;padding:12px 16px 18px}#fam .pn>img{width:min(26vw,13vh);height:min(26vw,13vh);border-radius:50%;background:#c9ecfb;object-fit:contain}#fam .dt{display:flex;gap:12px;direction:ltr}#fam .dt i{width:46px;height:52px;border:3px solid #17324a;border-radius:14px;background:#fff;font:900 32px/52px Rubik,sans-serif;font-style:normal}#fam .dt .f{background:#ffd75e}#fam .kp{display:grid;grid-template-columns:repeat(3,min(23vw,96px));gap:9px}#fam .kp .bt{min-height:min(8.6vh,66px);font-size:min(5vh,34px);padding:0}@media(max-height:520px){#fam .pn{display:grid;grid-template-columns:1fr 1fr;width:min(92vw,680px)}#fam .pn>img{grid-column:1;justify-self:center;height:22vh;width:22vh}#fam .pn>h2,#fam .pn>.dt,#fam .pn>.er{grid-column:1;justify-self:center}#fam .pn .kp{grid-column:2;grid-row:1/5;justify-content:center}#fam .kp .bt{min-height:17vh;font-size:8vh}}#famP .ln{flex-wrap:wrap;display:flex;align-items:center;gap:10px;padding:7px 0;border-bottom:1px solid #d7e4ec}#famP .ln img,#famP .ln i{width:46px;height:46px;border-radius:50%;background:#c9ecfb;object-fit:contain;flex:none;font-style:normal;text-align:center;font-size:26px;line-height:46px}#famP .ln b{flex:1 1 90px;font-size:19px;overflow:hidden;text-overflow:ellipsis}#famP .sb{min-height:46px;border:2px solid #9db8c9;border-radius:14px;background:#fff;color:#17324a;font-weight:800;font-size:16px;padding:6px 13px}#famP .sb.g{background:#2e9e5b;border-color:#2e9e5b;color:#fff}#famP .sb.r{color:#c0392b;border-color:#e3b4ae}#famP .sb.r.x{background:#c0392b;color:#fff}#famP .fbr{display:flex;flex-wrap:wrap;gap:9px;margin-top:11px}#famP .cd{direction:ltr;text-align:center;font:900 clamp(26px,7vw,38px)/1.3 Rubik,sans-serif;letter-spacing:.04em;background:#fff7dc;border:2px dashed #e0a92e;border-radius:16px;padding:8px;margin:8px 0;user-select:all;-webkit-user-select:all}#famP svg{display:block;width:180px;height:180px;margin:8px auto;background:#fff;border-radius:12px}#famP h3{margin:16px 0 4px;font-size:18px}'+
'#fam .ac{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:center}#fam .ac span{background:#fffdf4;border:3px solid #17324a;border-radius:999px;padding:7px 16px;font-weight:800;font-size:17px;unicode-bidi:isolate}#fam .sb2{border:3px solid #17324a;border-radius:16px;background:#fff;color:#17324a;font-weight:800;font-size:17px;padding:8px 16px;min-height:48px}#fam .sb2.g{background:#2e9e5b;color:#fff}#fam .pf{position:relative}#fam .pf input{padding-left:62px}#fam #famCode,#fam #famPass{font-size:23px}#fam .ey{position:absolute;left:8px;top:50%;transform:translateY(-50%);width:46px;height:46px;min-height:0;border:0;border-radius:12px;background:#eaf3f8;font-size:22px;padding:0;opacity:.6}#fam .ey.on{opacity:1;background:#ffd75e}#fam .nt{font-size:15px;opacity:.8}#fam .ages{display:grid;grid-template-columns:repeat(4,min(20vw,16vh,130px));gap:min(3vw,16px);justify-content:center;direction:rtl}#fam .an{aspect-ratio:1;border:4px solid #17324a;border-radius:28px;background:linear-gradient(#fffdf4,#ffeec6);box-shadow:0 6px 0 #17324a;color:#17324a;font:900 min(11vw,9vh,70px)/1 Rubik,sans-serif;padding:0;min-height:0}#fam .an.on{background:#8be0a8}#fam .ages.sm{grid-template-columns:repeat(8,1fr);gap:6px}#fam .ages.sm .an{font-size:20px;border-width:3px;border-radius:12px;box-shadow:0 3px 0 #17324a;aspect-ratio:.9}'+
'#famCover{position:fixed;inset:0;z-index:300;background:#8fd3f4 url(assets/bg/map-p.webp) center/cover;display:flex;align-items:center;justify-content:center}#famCover img{width:110px;animation:famS 1.1s linear infinite}@keyframes famS{to{transform:rotate(360deg)}}';
function esc(s){return String(s||'').replace(/[&<>"']/g,function(c){return'&#'+c.charCodeAt(0)+';'})}
function clean(s){return String(s||'').replace(/[<>"&]/g,'').replace(/\s+/g,' ').trim().slice(0,16)}
function face(k,no){return k.pic&&/^data:image\/(webp|png);base64,[A-Za-z0-9+\/=]+$/.test(k.pic)?'<img src="'+k.pic+'" alt="">':no}
function label(k){return k.name||(k.g==='girl'?'ילדה':'ילד')}
function cover(){if(document.getElementById('famCover'))return;var d=document.createElement('div');d.id='famCover';d.innerHTML='<img src="assets/ic/star.webp" alt="">';(document.body||document.documentElement).appendChild(d)}
function say2(t){try{speak(t)}catch(e){}}
function hi(){var k=kid(F.active);if(k.name)say2('שָׁלוֹם '+k.name+'!')}
function show(s,o){scr=s;st=o||{};draw();el.classList.add('on');try{coachOff()}catch(e){}}
function hide(){scr='';if(el){el.classList.remove('on');el.innerHTML=''}ui()}
function btn(f,t,c,a){return '<button class="'+(c||'bt')+'" data-f="'+f+'"'+(a!==undefined?' data-a="'+a+'"':'')+'>'+t+'</button>'}
function tile(k,f){return '<button class="kd'+(k.g==='girl'?' g':'')+(k.id===F.active&&f==='pick'?' me':'')+'" data-f="'+f+'" data-a="'+k.id+'" aria-label="'+esc(label(k))+'">'+face(k,'<img src="assets/ic/'+(k.g==='girl'?'girl':'boy')+'.webp" alt="">')+'<b>'+(k.pin&&f==='pick'?'🔒 ':'')+esc(label(k))+'</b></button>'}
function draw(){var h='',b='<button class="bk" data-f="back" aria-label="חזרה">▶</button>';
 if(scr==='pick'){var L=alive();h=(st.back?b:'')+'<h1>מִי מְשַׂחֵק?</h1><div class="ks'+(L.length>5?' many':'')+'">'+L.map(function(k){return tile(k,'pick')}).join('')+(L.length<12?'<button class="kd plus" data-f="add" aria-label="ילד חדש"><span class="no">+</span><b>חדש</b></button>':'')+'</div>'+(cloud?'<div class="ac">'+(F.code?'<span>👤 '+esc(nice(F.code))+'</span>'+btn('out','יציאה מהחשבון','sb2'):btn('code','כניסה לחשבון','sb2 g')+btn('pass','פתיחת חשבון','sb2'))+'</div>':'')}
 else if(scr==='age'){var ak=kid(F.active);h=b+'<h1>'+(ak.g==='girl'||!ak.g&&typeof gender!=='undefined'&&gender==='girl'?'בַּת כַּמָּה אַתְּ?':'בֶּן כַּמָּה אַתָּה?')+'</h1><div class="ages">'+ages(0,'myAge')+'</div>'}
 else if(scr==='form'){var k=st.id?kid(st.id):null;h=b+'<div class="bx"><h2>'+(st.first?'איך קוראים לילד שכבר משחק כאן?':k?'שינוי שם':'ילד חדש')+'</h2><input id="famName" maxlength="16" placeholder="שם פרטי" autocomplete="off" value="'+esc(k?k.name:'')+'"><div class="rw">'+btn('sex','בן','bt'+(st.g!=='girl'?' s':' w'),'boy')+btn('sex','בת','bt'+(st.g==='girl'?' s':' w'),'girl')+'</div><p>גיל</p><div class="ages sm">'+ages(st.ag===undefined?(st.ag=k?age(k):0):st.ag,'age')+'</div><div class="er"></div>'+btn('okForm','✓ '+(k?'שמירה':'מתחילים'),'bt ok')+'</div>'}
 else if(scr==='pin'){var q=kid(st.id);h=b+'<div class="bx pn">'+face(q,'')+'<h2>'+(st.set?(st.one?'שוב, כדי לוודא':'בוחרים 4 ספרות'):'שָׁלוֹם '+esc(q.name)+'!')+'</h2><div class="dt">'+[0,1,2,3].map(function(i){return '<i class="'+(i<st.v.length?'f':'')+'">'+(st.set&&i<st.v.length?st.v[i]:'')+'</i>'}).join('')+'</div><div class="er">'+(st.er||'')+'</div><div class="kp" dir="ltr">'+[1,2,3,4,5,6,7,8,9,'',0,'⌫'].map(function(n){return n===''?'<span></span>':btn('dig',n,'bt w',n==='⌫'?'x':n)}).join('')+'</div></div>'}
 else if(scr==='gate'){h=b+'<div class="bx"><h2>שאלה להורה</h2><p style="font-size:34px;font-weight:900" dir="ltr">'+st.x+' × '+st.y+' = ?</p><input id="famAns" inputmode="numeric" maxlength="4" dir="ltr" autocomplete="off"><div class="er"></div>'+btn('okGate','✓ המשך','bt ok')+'</div>'}
 else if(scr==='pins'){var z=kid(st.id);h=b+'<div class="bx"><h2>מספר סודי: '+esc(label(z))+'</h2><p>'+(z.pin?'לילד הזה יש מספר סודי. שכחתם? פשוט בוחרים חדש.':'עם מספר סודי של 4 ספרות, אח או אחות לא ייכנסו למשחק בטעות.')+'</p>'+btn('newPin',z.pin?'מספר חדש':'בחירת מספר','bt ok')+(z.pin?btn('noPin','בלי מספר סודי','bt w'):'')+'</div>'}
 else if(scr==='code'){h=b+'<div class="bx"><h2>כניסה לחשבון</h2>'+unf(st.c?nice(st.c):'')+pwf(st.pw||'','current-password','סיסמה')+'<div class="er">'+(st.er||'')+'</div>'+btn('okCode',st.wait?'רגע…':'✓ כניסה','bt ok')+btn('pass','אין לי חשבון עדיין','sb2')+'</div>'}
 else if(scr==='pass'){h=b+'<div class="bx"><h2>'+(F.bad==='pass'?'הסיסמה הוחלפה':st.ren?'בחירת שם משתמש':F.code?'סיסמה חדשה':'פתיחת חשבון')+'</h2><p>'+(F.bad==='pass'?'הסיסמה הוחלפה במכשיר אחר. כתבו את הסיסמה החדשה.':F.code&&!st.ren?'אחרי השינוי, בכל מכשיר אחר יהיה צריך לכתוב את הסיסמה החדשה.':'עם השם והסיסמה נכנסים מכל מחשב או טלפון, וממשיכים מאותו מקום. חשבון אחד לכל הילדים.')+'</p>'+(F.code&&!st.ren?'':unf(''))+pwf('','new-password',F.bad==='pass'?'סיסמה':'סיסמה, לפחות 6 תווים')+(F.code&&!st.ren?'':'<p class="nt">כתבו לעצמכם את הסיסמה. אין דוא״ל בחשבון, ולכן אי אפשר לשחזר אותה. מכל מכשיר שכבר מחובר אפשר להחליף אותה.</p>')+'<div class="er"></div>'+btn('okPass','✓ '+(F.code?'שמירה':'פתיחת חשבון'),'bt ok')+(F.code?'':btn('code','כבר יש לי חשבון','sb2'))+'</div>'}
 else if(scr==='who'){h=b+'<h1>של מי המשחק שכבר כאן?</h1><div class="ks many">'+st.ask.map(function(k){return tile(k,'whoIs')}).join('')+'<button class="kd plus" data-f="whoIs" data-a="" aria-label="ילד אחר"><span class="no">+</span><b>ילד אחר</b></button></div>'}
 el.innerHTML='<div class="in">'+h+'</div>'}
/* שדות: דפדפן שמכיר שם משתמש וסיסמה מציע לשמור אותם */
function unf(v){return '<input id="famCode" name="username" maxlength="24" placeholder="שם משתמש" autocomplete="username" autocapitalize="off" spellcheck="false" value="'+esc(v)+'">'}
function pwf(v,ac,ph){return '<div class="pf"><input id="famPass" name="password" type="password" maxlength="40" placeholder="'+ph+'" autocomplete="'+ac+'" autocapitalize="off" spellcheck="false" value="'+esc(v)+'">'+btn('eye','👁','ey')+'</div>'}
function ages(v,f){return [3,4,5,6,7,8,9,10].map(function(n){return btn(f,n===10?'<span dir="ltr" style="font-size:.66em">10+</span>':n,'an'+(v&&(n===v||n===10&&v>10)?' on':''),n)}).join('')}
var EM={taken:'השם הזה כבר תפוס. בחרו שם אחר.',user:'בשם צריך 3 עד 24 אותיות או ספרות, ולא רק ספרות.',none:'אין חשבון בשם הזה. בדקו איך כתבתם.',slow:'יותר מדי ניסיונות. נסו שוב בעוד שעה.',net:'אין חיבור לאינטרנט. נסו שוב.',code:'כתבו את שם המשתמש.',pass:'הסיסמה לא נכונה.',off:'השמירה בענן עוד לא פועלת.'};
function er(t){var e=el.querySelector('.er');if(e)e.textContent=t}
function connect(c,who,pw,ky){st.wait=1;return(ky?Promise.resolve(ky):derive(pw,c)).then(function(k){ky=k;return join2(c,who,k)}).then(function(j){st.wait=0;if(j.ask){show('who',{c:c,ask:j.ask,ky:ky});return}if(j.ok){try{sessionStorage.removeItem('brs.hi')}catch(e){}set('bereishit.intro','1');reload();return}show('code',{c:c,pw:pw,er:EM[j.err]||EM.net})},function(){show('code',{c:c,pw:pw,er:EM.net})})}
function click(e){var b=e.target.closest&&e.target.closest('[data-f]');if(!b||b.disabled||frozen)return;e.stopPropagation();var f=b.dataset.f,a=b.dataset.a,k;
 /* נגמר הזמן של הילד הזה: מחליפים ילד רק דרך ההורה */
 if(/^(open|pick|add|code|out)$/.test(f)&&a!==F.active&&window.TIME&&!TIME.free()&&!(document.getElementById('ov-parent').classList.contains('on'))){TIME.gate(function(){TIME.ok();b.isConnected?b.click():show('pick',{back:1})});return}
 if(f==='pick'&&kid(a).pin&&!(a===F.active&&st.back)){show('pin',{id:a,v:'',back:st.back});say2('מָה הַמִּסְפָּר הַסּוֹדִי?')}
 else if(f==='dig')dig(a);
 else if(f==='pins')show('gate',{id:a,to:'pins',x:12+Math.floor(Math.random()*8),y:6+Math.floor(Math.random()*4)});
 else if(f==='okGate'){if(+el.querySelector('#famAns').value===st.x*st.y)show(st.to,{id:st.id});else er('לא נכון. נסו שוב')}
 else if(f==='newPin')show('pin',{id:st.id,v:'',set:1});
 else if(f==='noPin'){k=kid(st.id);k.pin='';k.ts=Date.now();store();push();hide()}
 else if(f==='pick'){try{chime([523,784])}catch(x){}k=kid(a);say2('שָׁלוֹם '+(k.name||'')+'!');sw(a)}
 else if(f==='open')show('pick',{back:1});
 else if(f==='eye'){var pi=el.querySelector('#famPass');pi.type=pi.type==='password'?'text':'password';b.classList.toggle('on',pi.type==='text')}
 else if(f==='myAge'){setAge(kid(F.active),a);store();push();try{chime([523,659,784])}catch(x){}say2('יָפֶה מְאֹד!');hide()}
 else if(f==='age'){st.ag=+a;var nv=el.querySelector('#famName').value;draw();el.querySelector('#famName').value=nv}
 else if(f==='ren')show('pass',{ren:1});
 else if(f==='report'){if(window.STAT)STAT.report(a||F.active)}
 else if(f==='stat'){if(window.STAT)STAT.toggle();ui()}
 else if(f==='out'){if(!b.dataset.x){b.dataset.x=1;b.textContent='לצאת? לחצו שוב';return}b.textContent='שומר…';out().then(function(r){if(!r&&b.isConnected){delete b.dataset.x;b.textContent='לא נשמר עדיין. בדקו את האינטרנט'}})}
 else if(f==='back'){if(scr==='pin'&&!st.set)show('pick',{back:st.back});else if((scr==='form'||scr==='pass')&&st.ret==='pick')show('pick',{back:1});else hide()}
 else if(f==='add'){var c=kid(F.active),ret=scr==='pick'?'pick':'';if(!c.name)show('form',{id:c.id,g:c.g||(typeof gender!=='undefined'?gender:'boy'),first:has(c.id),then:has(c.id),ret:ret});else show('form',{g:'boy',ret:ret})}
 else if(f==='edit'){k=kid(a);show('form',{id:a,g:k.g||(a===F.active&&typeof gender!=='undefined'?gender:'boy')})}
 else if(f==='sex'){st.g=a;var v=el.querySelector('#famName').value;draw();el.querySelector('#famName').value=v}
 else if(f==='okForm'){var n=clean(el.querySelector('#famName').value);if(!n){er('כתבו שם');return}
  if(alive().some(function(q){return q.name===n&&q.id!==st.id})){er('כבר יש כאן ילד בשם הזה');return}
  if(!st.ag){er('בחרו גיל');return}
  if(st.id){k=kid(st.id);k.name=n;setAge(k,st.ag);var sx=k.g!==st.g;k.g=st.g;k.ts=Date.now();if(sx&&k.id===F.active&&typeof gender!=='undefined'&&gender!==st.g){gender=st.g;try{syncSeg('seg-gender',gender);saveState()}catch(x){}}store();push();if(st.then)show('form',{g:'boy',ret:st.ret});else if(st.ret==='pick')show('pick',{back:1});else hide()}
  else{k=add(n,st.g);setAge(k,st.ag);store();sw(k.id)}}
 else if(f==='code')show('code',{});
 else if(f==='okCode'){if(st.wait)return;var d=user(el.querySelector('#famCode').value);if(/^[\d-]+$/.test(d)&&d.replace(/\D/g,'').length===10)d=d.replace(/\D/g,'');if(d.length<3){er(EM.code);return}if(!/^\d{10}$/.test(d)&&!okUser(d)){er(EM.none);return}var w=el.querySelector('#famPass').value;if(!w.trim()){er('כתבו גם את הסיסמה');return}b.textContent='רגע…';connect(d,undefined,w)}
 else if(f==='pass')show('pass',{ret:scr==='pick'?'pick':''});
 else if(f==='okPass'){if(st.wait)return;var q=el.querySelector('#famPass').value,old=F.bad==='pass';var nu=el.querySelector('#famCode')?user(el.querySelector('#famCode').value):'';if(el.querySelector('#famCode')&&!okUser(nu)){er(EM.user);return}if(q.trim().length<6&&!old){er('בסיסמה צריך לפחות 6 תווים');return}st.wait=1;b.textContent='רגע…';(st.ren?rename(nu,q):F.code?setPass(q).then(function(j){return j.ok||j.err}):turnOn(q,nu)).then(function(k){st.wait=0;if(k===true||k===1){hide();return}b.textContent='✓ שמירה';er(EM[k]||EM.net)},function(){st.wait=0;er(EM.net)})}
 else if(f==='whoIs'){if(!st.wait)connect(st.c,a||null,'',st.ky)}
 else if(f==='del'||f==='erase'||f==='off'){if(!b.dataset.x){b.dataset.x=1;b.classList.add('x');b.textContent={del:'למחוק? לחצו שוב',erase:'בטוח? לחצו שוב',off:'לנתק? לחצו שוב'}[f];setTimeout(function(){if(b.isConnected)ui()},5000);return}if(f==='del')remove(a);else off(f==='erase')}
 else if(f==='share'){var t='ממשיכים לשחק ב„בראשית” ממכשיר אחר: '+link()+'\nשם המשתמש: '+nice(F.code)+'\nצריך גם את הסיסמה.';if(navigator.share)navigator.share({text:t}).catch(function(){});else window.open('https://wa.me/?text='+encodeURIComponent(t),'_blank','noopener')}
 else if(f==='qr'){st.qr=!st.qr;if(window.qrcode||!st.qr)ui();else{var sc=document.createElement('script');sc.src='qr.js';sc.onload=ui;document.head.appendChild(sc)}}}
function dig(a){if(st.wait)return;var k=kid(st.id);st.er='';if(a==='x')st.v=st.v.slice(0,-1);else if(st.v.length<4){st.v+=a;try{sfx(520+a*40,700+a*40,0,.07,.05)}catch(e){}}draw();if(st.v.length<4)return;st.wait=1;setTimeout(function(){st.wait=0;if(scr!=='pin')return;
 if(st.set){if(!st.one){st.one=st.v;st.v='';draw();return}if(st.one!==st.v){st.one='';st.v='';st.er='המספרים לא זהים. מתחילים שוב';draw();return}k.pin=pinOf(k.id,st.v);k.ts=Date.now();store();push();hide();return}
 if(pinOf(k.id,st.v)===k.pin){try{chime([523,784])}catch(e){}say2('שָׁלוֹם '+(k.name||'')+'!');sw(k.id);return}
 st.v='';st.n=(st.n||0)+1;st.er=st.n>2?'שכחתם? ההורה יכול לבחור חדש בעמוד ההורים':'לא נכון. נסו שוב';draw();say2('עוֹד פַּעַם!');if(st.n%5===0){st.wait=1;setTimeout(function(){st.wait=0},15000);var e=el.querySelector('.er');if(e)e.textContent='מחכים 15 שניות'}},220)}
/* --- עמוד ההורים וכפתור הילד במפה --- */
function qr(){try{var q=qrcode(0,'M');q.addData(link());q.make();var n=q.getModuleCount(),p='';for(var y=0;y<n;y++)for(var x=0;x<n;x++)if(q.isDark(y,x))p+='M'+(x+2)+' '+(y+2)+'h1v1h-1z';return '<svg viewBox="0 0 '+(n+4)+' '+(n+4)+'" shape-rendering="crispEdges"><path fill="#000" d="'+p+'"/></svg>'}catch(e){return''}}
function ago(){if(F.bad==='none')return'⚠️ החשבון הזה כבר לא קיים בענן';if(F.bad==='pass')return'⚠️ הסיסמה הוחלפה במכשיר אחר. ההתקדמות נשמרת כאן במכשיר בלבד';if(F.bad)return'⚠️ אין חיבור כרגע. ההתקדמות נשמרת במכשיר, ותעלה כשיהיה אינטרנט';if(!F.saved)return'';var m=Math.round((Date.now()-F.saved)/6e4);return'✓ נשמר '+(m<1?'עכשיו':m===1?'לפני דקה':m<60?'לפני '+m+' דקות':'היום או קודם')}
function status(){var e=document.getElementById('famSt');if(e)e.textContent=ago()}
function ui(){var p=document.getElementById('famP'),c=document.getElementById('famChip'),L=alive(),me=kid(F.active);
 if(c)c.innerHTML=face(me,'<i>🙂</i>')+'<span><small style="display:block;font-size:.72em;opacity:.75;line-height:1">מי משחק?</small>'+esc(me.name||'בחירת ילד')+'</span>';
 var r=document.getElementById('resetBtn');if(r&&!r.dataset.sure)r.textContent='התחלה מחדש'+(me.name?' של '+me.name:'')+': מחיקת כל ההתקדמות וניקוי המטמון';
 var s=document.getElementById('famHave');if(s)s.style.display=cloud?'':'none';
 if(!p)return;
 p.innerHTML='<legend>ילדים במכשיר הזה</legend>'+L.map(function(k){return '<div class="ln">'+face(k,'<i>🙂</i>')+'<b>'+esc(label(k))+(k.id===F.active&&L.length>1?' ⭐':'')+'</b>'+btn('report','📊 סיכום','sb g',k.id)+btn('edit','שם וגיל','sb',k.id)+btn('pins',k.pin?'🔒 מספר':'מספר סודי','sb',k.id)+(L.length>1?btn('del','מחיקה','sb r',k.id):'')+'</div>'}).join('')+'<div class="fbr">'+(L.length<12?btn('add','+ הוספת ילד','sb g'):'')+(L.length>1?btn('open','החלפת ילד','sb'):'')+'</div>'+
 (!cloud?'':'<h3>החשבון שלנו</h3>'+(F.code?'<p class="note">'+(legacy()?'זה קוד המשפחה. עכשיו אפשר לבחור במקומו שם משתמש.':'נכנסים עם שם המשתמש הזה והסיסמה מכל מחשב או טלפון.')+' מי שיש לו את שניהם רואה את שמות הילדים ואת ההתקדמות.</p><div class="cd">'+nice(F.code)+'</div>'+(st.qr?qr():'')+'<p class="note" id="famSt">'+ago()+'</p><div class="fbr">'+(legacy()?btn('ren','בחירת שם משתמש','sb g'):'')+btn('share','שליחה למכשיר אחר','sb g')+btn('qr',st.qr?'הסתרת הברקוד':'ברקוד לסריקה','sb')+btn('pass',F.bad==='pass'?'כתיבת הסיסמה החדשה':'שינוי סיסמה',F.bad==='pass'?'sb g':'sb')+btn('out','יציאה מהחשבון','sb r')+btn('erase','מחיקה מהענן','sb r')+'</div>':
  '<p class="note">ההתקדמות של כל הילדים נשמרת גם בענן, ואפשר להמשיך מטלפון או ממחשב אחר. נשמרים רק השם שכתבתם, התמונה של הדמות וההתקדמות. נכנסים עם שם משתמש וסיסמה, בלי דוא״ל.</p>'+(F.bad?'<p class="note">⚠️ לא הצליח. נסו שוב.</p>':'')+'<div class="fbr">'+btn('pass','פתיחת חשבון','sb g')+btn('code','כניסה לחשבון','sb')+'</div>'))+'<h3>נתוני שימוש</h3><p class="note">כדי לשפר את המשחק נספרים נתונים בלי שמות: מדינה, גיל, זמן משחק, שלב ותשובות.</p><div class="fbr">'+btn('stat',window.STAT&&STAT.off()?'לספור גם את המכשיר הזה':'לא לספור את המכשיר הזה','sb')+'</div>'}
/* שואלים את הילד בן כמה הוא: פעם אחת, במפה, אחרי שהכול נטען */
var asked=false;function askAge(){if(asked||frozen||scr||holy()||window.FAST||age()||!document.body.classList.contains('c3')||document.body.classList.contains('dive')||typeof started!=='undefined'&&started)return;asked=true;show('age');say2((kid(F.active).g||gender)==='girl'?'בַּת כַּמָּה אַתְּ?':'בֶּן כַּמָּה אַתָּה?')}
/* תמונת הילד עם הבגדים שלו */
var shot='';
function photo(){var k=kid(F.active);if(frozen||!window.MARKET||!MARKET.state||!MARKET.state().wearOn||!window.BUILD||!BUILD.portrait||typeof hasSave==='undefined')return;var w=gender+(get('bereishit.market')||'').replace(/"day":"[^"]*"/,'');if(w===shot)return;shot=w;if(k.pw===hash(w)&&k.pic)return;try{var u=BUILD.portrait();if(u){k.pic=u;k.pw=hash(w);k.g=gender;store();ui()}}catch(e){console.error(e)}}
function boot(){var s=document.createElement('style');s.textContent=css;document.head.appendChild(s);el=document.createElement('div');el.id='fam';document.body.appendChild(el);document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('[data-f]'))click(e)},true);
 var g=document.querySelector('#ov-parent .grid');if(g){var f=document.createElement('fieldset');f.id='famP';g.insertBefore(f,g.firstChild)}
 var m=document.querySelector('#ov-menu .wmap');if(m){var c=document.createElement('button');c.id='famChip';c.dataset.f='open';c.setAttribute('aria-label','מי משחק');m.appendChild(c)}
 var o=document.getElementById('ov-start');if(o){var q=document.createElement('button');q.id='famHave';q.dataset.f='code';q.textContent='👤 כניסה לחשבון';q.style.cssText='display:none;border:3px solid #17324a;border-radius:18px;background:#fffdf4;color:#17324a;font-weight:900;font-size:18px;padding:10px 18px;min-height:0';o.appendChild(q)}
 ui();var just=false;try{just=!!sessionStorage.getItem('brs.hi');sessionStorage.removeItem('brs.hi')}catch(e){}
 var hs=(location.hash.match(/^#k=([^&]{3,90})$/)||[])[1];if(hs)try{hs=user(decodeURIComponent(hs))}catch(e){hs=''}if(hs)try{history.replaceState(null,'',location.pathname+location.search)}catch(e){}
 if(hs&&hs!==F.code)show('code',{c:hs});else if((alive().length>1||kid(F.active).pin)&&!just&&!holy())show('pick');
 var ok=/^https?:$/.test(location.protocol);
 if(ok)api({op:'ping'}).then(function(j){cloud=!!j.ok;if(scr==='code'&&!cloud&&j.err!=='net')er(EM.off);ui();if(cloud&&F.code)pull()});
 setInterval(function(){if(frozen)return;try{if(restShown&&scr)hide()}catch(e){}photo();askAge();if(F.pend[F.active]&&!playingNow()&&!scr)reload()},2500);
 setInterval(function(){if(!cloud){if(F.code&&ok)api({op:'ping'}).then(function(j){if(j.ok){cloud=true;pull()}});return}push()},45000);setInterval(status,20000);
 document.addEventListener('visibilitychange',function(){if(!F.code||!cloud||frozen)return;if(document.hidden){try{saveState()}catch(e){}push(true)}else if(Date.now()-lastPull>40000)pull()})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
return{age:age,keysOf:keysOf,cloud:function(){return cloud},holy:holy,fresh:fresh,reset:reset,merge:merge,pull:pull,push:push,show:show,ui:ui,state:function(){return{F:F,cloud:cloud,scr:scr,frozen:frozen}},_:{sw:sw,add:add,turnOn:turnOn,join:connect,sig:sig,pack:pack,kid:kid}}})();
