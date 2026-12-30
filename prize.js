/* ===== פרסים מכל מיני סוגים =====
   מתי: חמש תשובות נכונות ברצף, שלוש משימות בלי טעות, 25 תשובות נכונות ביום, וסוף שלב.
   מה: מטבעות, חפץ לבית, משהו לעיר, בגד, מדליית אות, או חגיגה בעיר. לא אותו סוג פעמיים ברצף, והפרס תמיד בטוח: אין הפסד ואין הימור.
   תמיד מחכים לרגע שקט בעיר, ולא קוטעים משחק. */
window.PRIZE=(function(){
if(!window.MARKET||!MARKET.reveal||!window.BUILD||!BUILD.pic)return null;
var KEY='bereishit.prize',S={m:[],d:'',n:0,last:[]};try{S=Object.assign(S,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(e){}
function save(){if(wiped)return;try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
var Q=[],clean=0,bad=false,cnt=0,el=document.createElement('div');el.id='prz';document.body.appendChild(el);
var W={five:['חָמֵשׁ בְּרֶצֶף!','⭐'],clean:['שָׁלוֹשׁ מְשִׂימוֹת בְּלִי טָעוּת!','🎯'],day:['עֶשְׂרִים וְחָמֵשׁ תְּשׁוּבוֹת הַיּוֹם!','☀️'],stage:['סִיַּמְתֶּם שָׁלָב!','🏆']};
var css=document.createElement('style');css.textContent='#prz{position:fixed;inset:0;z-index:95;display:none;flex-direction:column;align-items:center;justify-content:center;gap:3vh;background:radial-gradient(circle,#2e7fc2ee,#17324af2);overflow:hidden}#prz.on{display:flex}#prz .ray{position:absolute;left:50%;top:52%;width:190vmax;height:190vmax;margin:-95vmax;background:repeating-conic-gradient(#ffd75e30 0 12deg,transparent 12deg 24deg);animation:przr 26s linear infinite}@keyframes przr{to{transform:rotate(360deg)}}'+
'#prz h2{position:relative;margin:0;padding:8px 24px 10px;background:#fffdf4;border:4px solid #17324a;border-radius:24px;font:700 clamp(25px,7vw,42px)/1.3 "Frank Ruhl Libre",serif;color:#17324a;box-shadow:0 6px 0 #17324a;max-width:88vw;text-align:center}'+
'#prz .bx{position:relative;width:min(58vw,38vh);height:min(58vw,38vh);min-height:0;border:0;background:none;box-shadow:none;padding:0;animation:przw 1.5s ease-in-out infinite}@keyframes przw{0%,60%,100%{transform:none}68%{transform:rotate(-7deg)}76%{transform:rotate(7deg)}84%{transform:rotate(-4deg) translateY(-4%)}}#prz .bx img{width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 12px 12px #0006)}#prz .bx.open{animation:przo .5s forwards}@keyframes przo{40%{transform:scale(1.25)}100%{transform:scale(2);opacity:0}}#prz .bx svg{width:100%;height:100%;filter:drop-shadow(0 12px 12px #0006)}'+
'#prz .md{position:relative;animation:przi .6s cubic-bezier(.2,1.6,.5,1)}@keyframes przi{from{transform:scale(0) rotate(-40deg)}}.medal{display:inline-flex;position:relative;width:var(--z,72px);height:var(--z,72px);border-radius:50%;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 28%,#fff6c8,#ffd034 45%,#e39a08);border:calc(var(--z,72px)*.05) solid #b87400;box-shadow:inset 0 0 0 calc(var(--z,72px)*.05) #ffe58a,0 4px 0 #8a5600;font:700 calc(var(--z,72px)*.52)/1 "Frank Ruhl Libre",serif;color:#7a4300;margin-top:calc(var(--z,72px)*.2)}.medal:before{content:"";position:absolute;z-index:-1;top:calc(var(--z,72px)*-.34);width:42%;height:52%;background:linear-gradient(90deg,#3f8fe0 33%,#fff 33% 66%,#3f8fe0 66%);clip-path:polygon(0 0,100% 0,80% 100%,20% 100%)}.medal.no{filter:grayscale(1) brightness(1.15);opacity:.4}.medals{display:flex;flex-wrap:wrap;gap:12px 12px;justify-content:center;margin:12px 0;isolation:isolate}';document.head.appendChild(css);
function letters(){var o=[];stageLetters(gatesOpen-1).concat(stageLetters(gate)).forEach(function(l){var c=l.replace(/[\u0591-\u05bb]/g,'');if(o.indexOf(c)<0)o.push(c)});return o}
function pick(a){return a[Math.floor(Math.random()*a.length)]}
/* ---------- סוגי הפרסים ---------- */
var KIND={
 coins:function(){var n=pick([5,6,8,10]);earn(n);return{n:'+'+n,ic:'coin',say:'מַטְבְּעוֹת'}},
 home:function(){return MARKET.prize('home')},
 wear:function(){return MARKET.prize('wear')},
 city:function(){var L=BUILD.goods().filter(function(g){return g.open});if(!L.length)return null;var g=pick(L);BUILD.addInv(g.id);return{n:g.name,pic:g.id}},
 medal:function(){var L=letters().filter(function(l){return S.m.indexOf(l)<0&&(learnedSyl[l]||collected.indexOf(l)>=0||stageLetters(gate).indexOf(l)>=0)});if(!L.length)return null;var l=L[0];S.m.push(l);return{medal:l}},
 party:function(){return window.SURP?{party:1}:null}};
var BOX=['chest','gift','gift','balloon','bag','letter'],GC=[['#ff5d7d','#ffd34d'],['#4fa9f0','#fff'],['#5cbb4c','#ffd34d'],['#9b7bef','#ffe08a'],['#ff9a3d','#fff']];
function boxH(k){if(k==='chest')return '<img src="assets/bg/chest0.webp" alt="">';if(k!=='gift')return '<img src="assets/ic/'+k+'.webp" alt="">';var c=pick(GC);return '<svg viewBox="0 0 100 100"><rect x="14" y="42" width="72" height="50" rx="6" fill="'+c[0]+'"/><rect x="9" y="30" width="82" height="19" rx="6" fill="'+c[0]+'"/><rect x="9" y="44" width="82" height="5" fill="#0002"/><rect x="42" y="30" width="16" height="62" fill="'+c[1]+'"/><path d="M50 30C36 30 22 26 26 15S46 14 50 30C54 14 70 4 74 15S64 30 50 30Z" fill="'+c[1]+'" stroke="#0002" stroke-width="2"/><circle cx="50" cy="28" r="6" fill="'+c[1]+'" stroke="#0002" stroke-width="2"/></svg>'}
function choose(){var K=['coins','home','city','medal','wear','party','medal','city'].filter(function(k){return S.last.indexOf(k)<0});for(var i=0;i<12;i++){var k=pick(K),p=null;try{p=KIND[k]()}catch(e){}if(p){S.last=[k].concat(S.last).slice(0,2);save();p.k=k;return p}}var c=KIND.coins();c.k='coins';return c}
function due(w){if(Q.length<3&&Q.indexOf(w)<0)Q.push(w);treasureDue=true}
function show(w){if(el.className||menuOpen||restShown||document.body.classList.contains('intro'))return;w=w||Q.shift()||'five';var b=pick(BOX);el.innerHTML='<i class="ray"></i><h2>'+W[w][1]+' '+W[w][0]+'</h2><button class="bx" aria-label="פרס">'+boxH(b)+'</button>';el.className='on';chime([523,659,784]);speak(b==='chest'?'תֵּבַת אוֹצָר!':'כָּל הַכָּבוֹד!');
 var B=el.querySelector('.bx'),t0=performance.now(),done=0;function open(){if(done||performance.now()-t0<(window.FAST?0:350))return;done=1;B.classList.add('open');[392,523,659,784,1046].forEach(function(f,i){sfx(f,f*1.1,i*.06,.14,.07)});var p=choose();setTimeout(function(){give(p)},window.FAST?20:480)}
 B.addEventListener('click',open);setTimeout(function(){if(el.className&&!done)open()},window.FAST?300:9000)}
function shut(){el.className='';el.innerHTML='';if(Q.length)treasureDue=true;saveState()}
function give(p){if(p.party){shut();confetti();if(window.TR)TR.stars(24);SURP.run(pick(['butterfly','stars','train']));return}
 if(p.medal){el.className='on';el.innerHTML='<i class="ray"></i><h2>מֶדַלְיָה!</h2><span class="md"><span class="medal" style="--z:min(56vw,34vh)">'+p.medal+'</span></span>';confetti();if(window.TR)TR.stars(18);var l=LETTERS.filter(function(q){return q[0]===p.medal})[0];speak(l?letterSay(l)+'!':'כָּל הַכָּבוֹד!');var t=performance.now(),f=0;function fin(){if(f)return;f=1;el.removeEventListener('click',tap);shut()}function tap(){if(performance.now()-t>800)fin()}el.addEventListener('click',tap);setTimeout(fin,window.FAST?300:5600);return}
 BUILD.need(function(){shut();MARKET.reveal(p)})}
/* ---------- מתי ---------- */
var g0=goodAnswer;goodAnswer=function(l){var d=treasureDue;g0(l);if(treasureDue&&!d)due('five');var t=MARKET.today();if(S.d!==t){S.d=t;S.n=0}S.n++;if(S.n===25)due('day');if(S.n%5===0)save()};
var b0=badAnswer;badAnswer=function(l){b0(l);bad=true};
var c0=completeMission;completeMission=function(k,n){var last=MISSIONS[missionIdx]&&MISSIONS[missionIdx].key===k&&missionIdx===MISSIONS.length-1,was=MISSIONS[missionIdx]&&MISSIONS[missionIdx].key===k;c0(k,n);if(!was)return;clean=bad?0:clean+1;bad=false;if(last)due('stage');else if(clean>=3){clean=0;due('clean')}};
window.openTreasure=function(){show()};
/* אלבום המדליות, באוסף */
function album(){return '<div class="medals">'+LETTERS.map(function(q){return '<span class="medal'+(S.m.indexOf(q[0])<0?' no':'')+'" style="--z:clamp(50px,13vw,72px)">'+q[0]+'</span>'}).join('')+'</div>'}
return{show:show,give:give,KIND:KIND,album:album,due:due,state:function(){return{S:S,Q:Q,clean:clean}}}})();
