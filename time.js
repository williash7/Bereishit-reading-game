/* ===== פס המידע למעלה, זמן המשחק, ובקרת הורים =====
   שלב (עם הבית שלו), משימות, מטבעות וזמן שנשאר. כשהזמן נגמר יוצאים לבקרת ההורים: עוד זמן, או ילד אחר. */
window.TIME=(function(){
var KEY='brstime',PK='brsparent',D={},okd=false;try{D=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){}
function me(){try{return FAM.state().F.active}catch(e){return'x'}}
function day(){var d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()}
function rec(){var i=me(),r=D[i];if(!r||r.d!==day())r=D[i]={d:day(),u:0,x:0};return r}
function save(){try{localStorage.setItem(KEY,JSON.stringify(D))}catch(e){}}
function limited(){return playMinutes<999}
function total(){return (playMinutes+rec().x)*60}
function left(){return limited()?Math.max(0,total()-rec().u):1e9}
function over(){return left()<=0}
function on(i){return $(i).classList.contains('on')}
/* ---------- סיסמה להורים: 4 ספרות, נשמרת כטביעת אצבע במכשיר ---------- */
function hash(s){var a=5381,b=52711;for(var i=0;i<s.length;i++){a=(a*33)^s.charCodeAt(i);b=(b*31)^s.charCodeAt(i)}return(a>>>0).toString(36)+(b>>>0).toString(36)}
function pw(){try{return localStorage.getItem(PK)||''}catch(e){return''}}
function setPw(v){try{if(v)localStorage.setItem(PK,hash('hor|'+v));else localStorage.removeItem(PK)}catch(e){}field()}
var el=document.createElement('div');el.id='pc';document.body.appendChild(el);var G=null;
function face(){var h='<button class="x" data-pc="x" aria-label="חזרה">▶</button>';
 if(G.m==='pin')h+='<h2>'+G.t+'</h2><div class="dt">'+[0,1,2,3].map(function(i){return '<i class="'+(i<G.v.length?'f':'')+'">'+(G.set&&i<G.v.length?G.v[i]:'')+'</i>'}).join('')+'</div><p class="er">'+(G.er||'')+'</p><div class="kp">'+['1','2','3','4','5','6','7','8','9',G.set?'':'?','0','⌫'].map(function(k){return k?'<button data-pc="d" data-v="'+k+'"'+(k==='?'?' class="q"':'')+'>'+(k==='?'?'שכחתי':k)+'</button>':'<span></span>'}).join('')+'</div>';
 else if(G.m==='sum')h+='<h2>שאלה להורה</h2><p class="su">'+G.a+' × '+G.b+' = ?</p><input id="pcA" inputmode="numeric" maxlength="4" autocomplete="off"><p class="er">'+(G.er||'')+'</p><button class="go" data-pc="sum">✓ המשך</button>';
 else{var n=name(),r=rec();h+='<h2>בקרת הורים</h2><p>'+(n?'<b>'+n+'</b> שיחק'+(gender==='girl'?'ה':'')+' היום ':'היום שיחקו ')+Math.max(1,Math.round(r.u/60))+' דקות.</p><p class="lb">להאריך את הזמן</p><div class="ad">'+[5,10,15,30].map(function(m){return '<button data-pc="add" data-v="'+m+'"><b>'+m+'</b>דקות</button>'}).join('')+'</div>'+(window.FAM?'<button class="go b" data-pc="kid">👧 ילד אחר משחק</button>':'')+'<button class="go w" data-pc="set">⚙️ כל ההגדרות</button>'}
 el.innerHTML='<div class="bx">'+h+'</div>';el.classList.add('on');var a=$('pcA');if(a)a.focus()}
function name(){try{var F=FAM.state().F,k=F.kids.filter(function(q){return q.id===F.active})[0];return String(k.name||'').replace(/[<>&"]/g,'')}catch(e){return''}}
function close(){el.classList.remove('on');el.innerHTML='';G=null}
/* שער להורה: סיסמה אם נקבעה, ואחרת שאלת חשבון */
function sum(fn,er){G={m:'sum',a:12+Math.floor(Math.random()*7),b:6+Math.floor(Math.random()*4),fn:fn,er:er||''};face()}
function guard(fn){if(pw()){G={m:'pin',t:'סיסמת הורים',v:'',n:0,fn:fn};face()}else sum(fn)}
function choose(fn){G={m:'pin',t:'בוחרים 4 ספרות',v:'',set:1,fn:fn};face()}
function digit(k){if(G.wait)return;G.er='';if(k==='?'){sum(G.fn);return}if(k==='⌫')G.v=G.v.slice(0,-1);else if(G.v.length<4)G.v+=k;face();if(G.v.length<4)return;var g=G;g.wait=1;setTimeout(function(){if(G!==g)return;g.wait=0;
 if(g.set){if(!g.one){g.one=g.v;g.v='';g.t='שוב, כדי לוודא';face();return}if(g.one!==g.v){g.one='';g.v='';g.t='בוחרים 4 ספרות';g.er='המספרים לא זהים. מתחילים שוב';face();return}setPw(g.v);close();return}
 if(hash('hor|'+g.v)===pw()){close();g.fn();return}g.v='';g.n++;g.er='לא נכון. נסו שוב';face();if(g.n%5===0){g.wait=1;setTimeout(function(){g.wait=0},20000);g.er='מחכים 20 שניות';face()}},180)}
el.addEventListener('click',function(e){var b=e.target.closest('[data-pc]');if(!b||!G)return;var a=b.dataset.pc,v=b.dataset.v;
 if(a==='x')close();else if(a==='d')digit(v);else if(a==='sum'){var g=G;if(+$('pcA').value===g.a*g.b){close();g.fn()}else{g.er='לא נכון. נסו שוב';face()}}
 else if(a==='add'){more(+v);close()}else if(a==='kid'){okd=true;close();FAM.show('pick',{back:1})}
 else if(a==='set'){close();if(restShown){restShown=false;$('ov-rest').classList.remove('on')}raw()}});
el.addEventListener('keydown',function(e){if(e.key==='Enter'&&G&&G.m==='sum')el.querySelector('.go').click()});
function more(m){var r=rec();r.x+=m+Math.max(0,Math.ceil(r.u/60-playMinutes-r.x));save();if(restShown&&!restHoly){restShown=false;$('ov-rest').classList.remove('on')}paint();if(started&&!menuOpen&&!panelOpen&&!window.tripOn)resumeWorld()}
function panel(){G={m:'panel'};face()}
function exit(){guard(panel)}
/* כל כניסה לעמוד ההורים עוברת בסיסמה, אם נקבעה */
var raw=window.openParent;window.openParent=function(){if(pw())guard(raw);else raw()};
var fs=document.createElement('fieldset');fs.id='pcF';(function(){var s=$('seg-time').closest('fieldset');s.parentNode.insertBefore(fs,s.nextSibling)})();
function field(){fs.innerHTML='<legend>סיסמה לבקרת ההורים</legend><div class="pcr"><button type="button" class="back" data-pf="new">'+(pw()?'🔒 החלפת סיסמה':'בחירת סיסמה')+'</button>'+(pw()?'<button type="button" class="back" data-pf="no">ביטול הסיסמה</button>':'')+'</div><p class="note">'+(pw()?'העמוד הזה והארכת הזמן נפתחים רק עם הסיסמה.':'4 ספרות. בלי סיסמה, הארכת הזמן נפתחת בשאלת חשבון.')+'</p>'}
fs.addEventListener('click',function(e){var b=e.target.closest('[data-pf]');if(!b)return;if(b.dataset.pf==='new')choose();else setPw('')});field();
/* ---------- מסך סוף הזמן ---------- */
$('restBtn').innerHTML='🚪 יְצִיאָה';$('restBtn').addEventListener('click',exit);
/* ---------- הפס ---------- */
var bar=document.createElement('div');bar.id='info';bar.innerHTML='<button class="st" data-act="gates" aria-label="שלבים"><img alt=""><span>שלב<b></b></span></button>';
bar.appendChild($('starBar'));var co=$('coinCount').parentNode;bar.appendChild(co);var ck=document.createElement('span');ck.id='clock';ck.setAttribute('role','timer');ck.setAttribute('aria-label','זמן שנשאר');ck.innerHTML='<i></i><b></b>';document.body.appendChild(bar);bar.appendChild(ck);
var css=document.createElement('style');css.textContent='#info{position:fixed;z-index:62;top:calc(6px + env(safe-area-inset-top,0px));left:0;right:0;margin:auto;width:max-content;height:46px;display:none;align-items:center;gap:12px;padding:0 13px 0 13px;background:#17324af2;color:#fff;border-radius:18px;box-shadow:0 3px 0 #0003;font-weight:900;font-size:17px;pointer-events:none;direction:rtl;font-variant-numeric:tabular-nums}#info .st{pointer-events:auto;display:flex;align-items:center;gap:6px;background:none;border:0;color:inherit;padding:0;min-height:46px;font:inherit}#info .st img{width:48px;height:48px;margin:-4px -4px -4px 0;object-fit:contain;filter:drop-shadow(0 0 2px #fff)}#info .st span{display:flex;flex-direction:column;align-items:center;font-size:12px;line-height:1.05}#info .st b{font-size:20px;color:#ffd75e}#info .pill{background:none;box-shadow:none;padding:0;font-size:inherit;gap:4px;letter-spacing:0;white-space:nowrap}'+
 '#clock{display:flex;align-items:center;gap:5px;direction:ltr}#clock i{width:18px;height:18px;border-radius:50%;border:2px solid #fff;background:conic-gradient(#ffd75e calc(var(--p,1)*360deg),#ffffff2e 0)}#clock.last{color:#ffb08a;animation:clk 1s infinite alternate ease-in-out}@keyframes clk{to{transform:scale(1.1)}}#clock.none{display:none}'+
 '#info.room{margin:0;left:10px;right:auto}#info.room #starBar{display:none}#info.solo{margin:0;left:8px;right:auto;top:calc(84px + env(safe-area-inset-top,0px));height:auto;padding:5px 9px;border-radius:14px}#info.solo>*:not(#clock){display:none}#info.solo #clock{flex-direction:column;gap:2px;font-size:15px}#info.solo #clock.none{display:none}#info.solo.empty{visibility:hidden}'+
 '#bld .bt .pill,#mk .bt .pill,.bt>.pill{visibility:hidden}'+
 '@media(max-width:480px){#info{left:56px;right:78px;gap:8px;padding:0 8px;font-size:14px;border-radius:16px}#info .st img{width:40px;height:40px}#info .st{gap:3px}#info .st b{font-size:17px}#info .st span{font-size:11px}#clock i{width:13px;height:13px}}@media(max-width:374px){#info{gap:6px;font-size:13px}#clock i{display:none}}@media(max-height:500px){#info{height:42px;top:5px}#info .st{min-height:42px}#info .st img{width:42px;height:42px}#info.solo{top:62px}#info.solo.fly{top:82px}}'+
 '.gate{position:relative;overflow:hidden;padding:4px 4px 6px!important}.gate .hs{width:100%;max-width:104px;aspect-ratio:1;object-fit:contain;display:block;margin:0 auto}.gate .ro{display:flex;align-items:center;justify-content:space-between;gap:4px;padding:0 4px;direction:rtl}.gate .ro b{font:700 30px/1.15 "Frank Ruhl Libre","Heebo",serif}.gate .ro small{font-size:15px;font-weight:900}.gate .mk{position:absolute;left:6px;top:4px;font-size:20px;line-height:1.2}.gate.locked .hs{filter:grayscale(.75);opacity:.6}.gate.cur{outline:5px solid #ffb400}'+
 '#pc{position:fixed;inset:0;z-index:98;display:none;background:#17324ab3;direction:rtl;overflow:auto;text-align:center;color:#17324a}#pc.on{display:flex}#pc .bx{position:relative;margin:auto;width:min(92vw,430px);box-sizing:border-box;background:#fffdf4;border:4px solid #17324a;border-radius:28px;box-shadow:0 8px 0 #17324a;padding:18px 16px;display:flex;flex-direction:column;gap:12px;font-size:19px}#pc h2{margin:0 44px;font-size:26px}#pc p{margin:0}#pc .x{position:absolute;right:12px;top:12px;width:46px;height:46px;border:3px solid #17324a;border-radius:50%;background:#eaf6ff;font-size:16px;padding:0}#pc .dt{display:flex;gap:10px;justify-content:center;direction:ltr}#pc .dt i{width:44px;height:50px;border:3px solid #17324a;border-radius:14px;background:#fff;font:900 30px/50px Rubik,sans-serif}#pc .dt i.f{background:#ffd75e}#pc .er{min-height:1.3em;color:#c0392b;font-weight:700;font-size:16px}#pc .kp{display:grid;grid-template-columns:repeat(3,1fr);gap:9px;direction:ltr}#pc .kp button{min-height:54px;border:3px solid #17324a;border-radius:16px;background:#fff3c4;font:900 26px Rubik,sans-serif;color:#17324a}#pc .kp .q{font-size:16px;background:#eef3f7}#pc .su{font-size:36px;font-weight:900;direction:ltr}#pc input{font:900 30px Rubik,sans-serif;text-align:center;padding:10px;border:3px solid #17324a;border-radius:16px;direction:ltr;width:100%;box-sizing:border-box}#pc .go{min-height:56px;border:3px solid #17324a;border-radius:18px;background:#2e9e5b;color:#fff;font-weight:900;font-size:20px}#pc .go.b{background:#2e7fc2}#pc .go.w{background:#eef3f7;color:#17324a}#pc .lb{font-weight:900}#pc .ad{display:grid;grid-template-columns:repeat(4,1fr);gap:9px}#pc .ad button{border:3px solid #17324a;border-radius:18px;background:#ffd75e;color:#17324a;font-weight:700;font-size:15px;padding:8px 0}#pc .ad b{display:block;font-size:28px;line-height:1.1}.pcr{display:flex;gap:10px;flex-wrap:wrap}@media(max-height:500px){#pc .bx{padding:10px 14px;gap:7px;width:min(92vw,560px)}#pc .kp{grid-template-columns:repeat(6,1fr)}#pc .kp button{min-height:46px}}';document.head.appendChild(css);
function cls(e,c,v){if(e.classList.contains(c)!==!!v)e.classList.toggle(c,!!v)}
function paint(){var c=document.body.classList,m=window.BUILD&&BUILD.state().mode,k=window.MARKET&&MARKET.state().mode,trip=window.tripOn&&!m&&!k,land=innerHeight<=500,p=on('ov-panel'),
 vis=started&&!restShown&&!intro&&!c.contains('splash')&&!on('ov-parent')&&!on('ov-friend')&&(!menuOpen||m||k||p)&&!on('ov-menu');
 bar.style.display=vis?'flex':'none';var solo=trip||p&&land;c.toggle('barp',vis&&p&&!solo);if(!vis)return;cls(bar,'solo',solo);cls(bar,'fly',trip);cls(bar,'room',!solo&&(m||k));cls(bar,'empty',solo&&!limited());
 var im=bar.querySelector('img');if(im.__g!==gate){im.__g=gate;im.src='assets/st/'+gate+'.webp';bar.querySelector('.st b').textContent=gate+1}
 cls(ck,'none',!limited());if(limited()){var s=Math.ceil(left()),t=Math.floor(s/60)+':'+('0'+s%60).slice(-2);if(ck.lastChild.textContent!==t)ck.lastChild.textContent=t;ck.style.setProperty('--p',Math.min(1,s/total()).toFixed(3));cls(ck,'last',s<=60)}}
/* סופרים רק זמן שבאמת משחקים בו: לא כשהמסך כבוי ולא בעמוד ההורים. נשמר לכל היום, גם אחרי סגירה */
var last=Date.now(),n=0;setInterval(function(){var q=Date.now(),d=Math.min(2,(q-last)/1000);last=q;if(started&&!restShown&&!document.hidden&&!G&&!on('ov-parent')&&!document.body.classList.contains('splash')&&limited()){rec().u+=d;if(++n%10===0)save();
 if(over()&&!shabbatLocked(new Date())){save();showRest(false)}}},500);
addEventListener('pagehide',save);setInterval(paint,300);
return{over:over,left:left,gate:guard,more:more,exit:exit,free:function(){return okd||!over()},ok:function(){okd=true},rec:rec,paint:paint,setPw:setPw}})();
