/* ===== מסעות בעולם האותיות =====
   לכל אות יעד משלה. בדרך עוברים רק דרך מה שכבר נלמד, בלי מרוץ נגד הזמן: העננים מחכים לילד. */
var TRIPS=(function(){
var LIST=[
 {id:'lion',letter:'א',veh:'plane',item:'puff',ground:'land',scene:'savana',host:'lion',sky:'#58b8f1,#a9e0fb 62%,#e9faff',
  go:'טָסִים אֶל הָאַרְיֵה! דֶּרֶךְ אֵיזֶה עָנָן נָטוּס?',arrive:'הִגַּעְנוּ אֶל הָאַרְיֵה! הוּא רָעֵב! מָה נִתֵּן לוֹ?',bye:'תּוֹדָה! הָיָה טָעִים!'}];
var css=document.createElement('style'),B='assets/bg/';css.textContent=
'body.trip #homeBtn{display:none!important}#trip{position:fixed;inset:0;z-index:60;overflow:hidden;display:none;direction:ltr;touch-action:manipulation;user-select:none;-webkit-user-select:none}#trip.on{display:block}'+
'#trip .ground{position:absolute;left:0;right:0;bottom:0;height:min(26vh,210px);background:repeat-x 0 100%/auto 100%;animation:tgr 26s linear infinite}@keyframes tgr{to{background-position-x:var(--gw)}}#trip.fast .ground{animation-duration:9s}'+
'#trip .far{position:absolute;width:120px;aspect-ratio:1.7;background:url('+B+'puff.webp) center/100% 100% no-repeat;opacity:.55;animation:tfar linear infinite}@keyframes tfar{from{left:-140px}to{left:105%}}'+
'#trip .tc{--w:min(46vw,230px,48vh);position:absolute;width:var(--w);aspect-ratio:1.68;border:0;padding:0 0 calc(var(--w)*.02);min-height:0;background:center/100% 100% no-repeat;font:700 calc(var(--w)*.34)/1.3 "Frank Ruhl Libre","Heebo",serif;color:#17324a;transition:left .9s cubic-bezier(.2,.9,.3,1),transform .3s,opacity .3s;filter:drop-shadow(0 10px 10px #17324a33);z-index:3;box-shadow:none}'+
'#trip .tc.w3{font-size:calc(var(--w)*.22)}#trip .tc.out{left:-60%!important}#trip .tc.pop{transform:scale(1.5);opacity:0}#trip .tc.no{animation:sh .4s}#trip .tc.lit{filter:drop-shadow(0 0 8px #fff) drop-shadow(0 0 16px #ffc400)}'+
'#trip .tv{position:absolute;width:min(40vw,300px,62vh);aspect-ratio:var(--ar);right:3%;background:center/contain no-repeat;transition:top .55s cubic-bezier(.4,0,.3,1),right .55s cubic-bezier(.4,0,.3,1);z-index:4;pointer-events:none;filter:drop-shadow(0 14px 12px #17324a2e)}#trip .tv i{position:absolute;inset:0;background:inherit;animation:tbob 2.2s ease-in-out infinite alternate}#trip .tv{background-color:transparent}@keyframes tbob{from{transform:translateY(-5px) rotate(-1.5deg)}to{transform:translateY(6px) rotate(1.5deg)}}'+
'#trip .prop{position:absolute;left:-1%;top:52%;width:7%;height:38%;margin-top:-1%;border-radius:50%;background:linear-gradient(#17324a00,#17324a88 45%,#17324a88 55%,#17324a00);animation:tpr .12s linear infinite alternate}@keyframes tpr{from{transform:scaleY(1)}to{transform:scaleY(.45)}}'+
'#trip .top{position:absolute;top:max(12px,env(safe-area-inset-top,0px));left:12px;right:12px;display:flex;align-items:center;justify-content:space-between;gap:10px;z-index:6;pointer-events:none}#trip .top button{pointer-events:auto;width:64px;height:64px;min-height:0;padding:0;border-radius:22px;border:3px solid #17324a;background:#ffd75e;box-shadow:0 5px 0 #17324a;font-size:34px;line-height:1}#trip .top .say{background:#2e7fc2;width:86px}'+
'#trip .way{display:flex;align-items:center;gap:7px;background:#ffffffc9;border-radius:30px;padding:5px 12px}#trip .way b{width:14px;height:14px;border-radius:50%;background:#17324a2e;transition:.3s}#trip .way b.d{background:#ffb800;transform:scale(1.3)}#trip .way u{width:40px;height:44px;background:center/contain no-repeat}'+
'#trip .spark{position:absolute;font-size:34px;z-index:5;pointer-events:none;animation:tsp .8s ease-out forwards}@keyframes tsp{to{transform:translate(var(--x),var(--y)) rotate(160deg);opacity:0}}'+
'#trip .scene{position:absolute;inset:0;background:center bottom/cover no-repeat;opacity:0;transition:opacity .7s;z-index:5;pointer-events:none}#trip.there .scene{opacity:1;pointer-events:auto}'+
'#trip .host{position:absolute;left:50%;bottom:27%;width:min(64vw,330px,44vh);aspect-ratio:var(--ha);transform:translate(-50%,0);background:center/contain no-repeat;border:0;padding:0;min-height:0;box-shadow:none;transform-origin:50% 100%;animation:thost 1.6s ease-in-out infinite alternate;filter:drop-shadow(0 14px 10px #5a3a1055)}@keyframes thost{from{transform:translate(-50%,0) scale(1,1)}to{transform:translate(-50%,0) scale(1.02,.975)}}#trip .host.yum{animation:tyum .7s}@keyframes tyum{30%{transform:translate(-50%,-26px) scale(1.06,1.08) rotate(-4deg)}60%{transform:translate(-50%,0) scale(1.08,.9)}100%{transform:translate(-50%,0)}}'+
'#trip .gifts{position:absolute;left:0;right:0;bottom:max(3%,env(safe-area-inset-bottom,0px));display:flex;justify-content:center;gap:min(5vw,40px);z-index:6}#trip .gf{width:min(26vw,140px,27vh);aspect-ratio:1;border:0;padding:4% 0 0;min-height:0;box-shadow:none;background:center/contain no-repeat;font:700 min(13vw,66px,13vh)/1.2 "Frank Ruhl Libre","Heebo",serif;color:#17324a;filter:drop-shadow(0 8px 6px #5a3a1066);transition:transform .6s cubic-bezier(.4,-.2,.6,1),opacity .2s .5s}#trip .gf.w3{font-size:min(9vw,44px,9vh)}#trip .gf.no{animation:sh .4s}#trip .gf.lit{filter:drop-shadow(0 0 8px #fff) drop-shadow(0 0 14px #ffb800)}#trip .gf.eat{opacity:0}'+
'@media(max-aspect-ratio:1/1){#trip .host{bottom:29%}}'+
'.trips{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin-top:10px}.trips button{position:relative;aspect-ratio:1.05;max-height:46vh;border:3px solid #17324a;border-radius:26px;overflow:hidden;padding:0;background:center bottom/cover no-repeat;box-shadow:0 6px 0 #17324a}.trips u{position:absolute;inset:14% 8% 5%;background:center bottom/contain no-repeat}.trips b{position:absolute;top:8px;right:8px;width:58px;height:58px;border-radius:18px;background:#fff8e2;border:3px solid #17324a;font:700 40px/52px "Frank Ruhl Libre","Heebo",serif;color:#17324a}.trips s{position:absolute;left:8px;top:8px;font-size:38px;text-decoration:none;line-height:1}.trips .lock{filter:grayscale(.75) brightness(.92)}';
document.head.appendChild(css);
var AR={plane:'281/208',lion:'223/283'},box=document.createElement('div');box.id='trip';document.body.appendChild(box);
var T=null,run=0,done={};try{done=JSON.parse(localStorage.getItem('bereishit.trips')||'{}')||{}}catch(e){}
function u(n){return 'url('+B+n+'.webp)'}
function wide(){return innerWidth>=innerHeight}
function q(s){return box.querySelector(s)}
function later(ms,f){var r=run;setTimeout(function(){if(T&&r===run)f()},ms)}
function known(l){return stageLetters(gate).some(function(x){return x.charAt(0)===l})}
function map(){end();openPanel(panelHead('🗺️')+'<div class="trips">'+LIST.map(function(t){var k=known(t.letter);
  return '<button data-act="tripGo" data-arg="'+t.id+'" class="'+(k?'':'lock')+'" style="background-image:'+u(t.scene+(wide()?'-l':'-p'))+'"><u style="background-image:'+u(t.host)+'"></u><b>'+t.letter+'</b>'+(k?done[t.id]?'<s>⭐</s>':'':'<s>🔒</s>')+'</button>'}).join('')+'</div>',menuOpen||!started?'menu':'world');
 speak('לְאָן נִסַּע?')}
function go(id){var t=LIST.filter(function(x){return x.id===id})[0];if(!t)return;
 if(!known(t.letter)){speak('קֹדֶם נִלְמַד אֶת הָאוֹת '+letterSay(LETTERS.filter(function(l){return l[0].charAt(0)===t.letter})[0])+'!');return}
 var back=panelReturn;$('ov-panel').classList.remove('on');panelOpen=true;window.tripOn=true;document.body.classList.add('trip');run++;T={t:t,n:0,goal:6,eat:0,back:back,lock:true,miss:0,last:''};
 box.className='on';box.innerHTML='<div class="far" style="top:12%;animation-duration:38s;animation-delay:-9s"></div><div class="far" style="top:34%;width:80px;animation-duration:52s;animation-delay:-30s"></div><div class="far" style="top:56%;width:100px;animation-duration:45s;animation-delay:-20s"></div>'+
  '<div class="ground"></div><div id="tcs"></div><div class="tv" style="top:46%;right:-60%;--ar:'+AR[t.veh]+'"><i style="background:'+u(t.veh)+' center/contain no-repeat">'+(t.veh==='plane'?'<span class="prop"></span>':'')+'</i></div>'+
  '<div class="scene" style="background-image:'+u(t.scene+(wide()?'-l':'-p'))+'"><button class="host" data-act="tripHost" aria-label="" style="background-image:'+u(t.host)+';--ha:'+AR[t.host]+'"></button><div class="gifts" id="tgs"></div></div>'+
  '<div class="top"><button data-act="tripEnd" aria-label="חזרה">🏠</button><span class="way">'+'<u style="background-image:'+u(t.host)+'"></u>'+'<b></b>'.repeat(T.goal)+'</span><button class="say" data-act="tripSay" aria-label="שוב">🔊</button></div>';
 box.style.background='linear-gradient('+t.sky+')';var g=q('.ground'),h=g.clientHeight;g.style.backgroundImage=u(t.ground);g.style.setProperty('--gw',Math.round(h*GR[t.ground])+'px');
 later(60,function(){q('.tv').style.right='3%'});chime([392,523,659]);speak(t.go,once(function(){wave()},5200))}
var GR={land:1440/241};
/* גם אם הקול לא מודיע שסיים, ממשיכים */
function once(f,ms){var d=0,r=run,g=function(){if(d||!T||r!==run)return;d=1;f()};setTimeout(g,ms);return g}
function choose(n){var p=listenPool(),own=p.filter(function(x){return x.label.charAt(0)===T.t.letter&&x.label!==T.last}),t=own.length&&Math.random()<.55?pickWeak(own):pickWeak(p);
 if(t.label===T.last&&p.length>1)t=shuffle(p.filter(function(x){return x.label!==T.last}))[0];T.last=t.label;T.c=t;T.miss=0;
 var s={};s[soundKey(t.say)]=1;return shuffle([t].concat(shuffle(p).filter(function(x){var k=soundKey(x.say);if(s[k])return false;s[k]=1;return true}).slice(0,n-1)))}
function lanes(n){var L=wide()?[[4,13],[27,36],[5,59]]:[[3,14],[13,35],[4,56]];return n<3?[L[0],L[2]]:L}
function wave(){var o=choose(3),L=lanes(o.length);$('tcs').innerHTML=o.map(function(x,i){return '<button class="tc out'+(x.label.length>4?' w3':'')+'" data-act="tripPick" data-arg="'+(x===T.c?1:0)+'" data-say="'+x.say+'" data-i="'+i+'" style="left:'+L[i][0]+'%;top:'+L[i][1]+'%;background-image:'+u(T.t.item)+'">'+x.label+'</button>'}).join('');
 later(50,function(){[].forEach.call(box.querySelectorAll('.tc'),function(b){b.classList.remove('out')});say();T.lock=false})}
function say(){if(T&&T.c)speak(T.c.say)}
function sparks(b){var r=b.getBoundingClientRect();for(var i=0;i<8;i++){var s=document.createElement('span'),a=i*Math.PI/4;s.className='spark';s.textContent='⭐';s.style.left=(r.left+r.width/2-17)+'px';s.style.top=(r.top+r.height/2-17)+'px';s.style.setProperty('--x',Math.cos(a)*120+'px');s.style.setProperty('--y',Math.sin(a)*95+'px');box.appendChild(s);setTimeout(function(x){x.remove()},850,s)}}
function pick(ok,b){if(!T||T.lock)return;T.lock=true;var v=q('.tv'),r=b.getBoundingClientRect(),vh=v.offsetHeight;
 v.style.top=(r.top+r.height/2-vh*.6)+'px';
 later(430,function(){v.style.right=(innerWidth-r.right-v.offsetWidth*(ok==='1'?.05:-.02))+'px'});
 later(880,function(){
  if(ok==='1'){b.classList.add('pop');sparks(b);chime([660,880,1100]);learn(T.c.label);streak=0;goodAnswer(T.c.label);T.n++;box.querySelectorAll('.way b')[T.goal-T.n].classList.add('d');box.classList.add('fast');speak(T.c.say);
   later(420,function(){[].forEach.call(box.querySelectorAll('.tc'),function(x){x.classList.add('pop')});v.style.right='3%';v.style.top='44%'});
   later(1500,function(){box.classList.remove('fast');if(T.n>=T.goal)arrive();else wave()})}
  else{b.classList.remove('no');void b.offsetWidth;b.classList.add('no');chime([240,200]);badAnswer(T.c.label);T.miss++;v.style.right='3%';speak('זֶה '+b.dataset.say+'. נְחַפֵּשׂ '+T.c.say+'!');
   if(T.miss>1)hint('.tc');later(500,function(){T.lock=false})}})}
function hint(c){var g=q(c+'[data-arg="1"]');if(g)g.classList.add('lit')}
/* היעד: המארח מחכה, והילד נותן לו את מה שהוא מבקש */
function arrive(){T.lock=true;$('tcs').innerHTML='';var v=q('.tv');v.style.right='110%';
 later(700,function(){box.classList.add('there');chime([523,659,784,1046]);confetti();speak(T.t.arrive,once(feed,6000))})}
function feed(){var o=choose(3);$('tgs').innerHTML=o.map(function(x,i){return '<button class="gf'+(x.label.length>4?' w3':'')+'" data-act="tripFeed" data-arg="'+(x===T.c?1:0)+'" data-say="'+x.say+'" style="background-image:'+u('fruit'+(i+T.eat)%3)+'">'+x.label+'</button>'}).join('');T.lock=false;say()}
function give(ok,b){if(!T||T.lock)return;
 if(ok==='1'){T.lock=true;var h=q('.host').getBoundingClientRect(),r=b.getBoundingClientRect();b.style.transform='translate('+(h.left+h.width*.5-r.left-r.width/2)+'px,'+(h.top+h.height*.44-r.top-r.height/2)+'px) scale(.35)';b.classList.add('eat');learn(T.c.label);streak=0;goodAnswer(T.c.label);speak(T.c.say);
  later(620,function(){host();chime([500,640,760]);T.eat++});
  later(1700,function(){if(T.eat>=3)finish();else feed()})}
 else{b.classList.remove('no');void b.offsetWidth;b.classList.add('no');chime([240,200]);badAnswer(T.c.label);T.miss++;speak('זֶה '+b.dataset.say+'. נְחַפֵּשׂ '+T.c.say+'!');if(T.miss>1)hint('.gf')}}
function host(){var h=q('.host');h.classList.remove('yum');void h.offsetWidth;h.classList.add('yum');setTimeout(function(){h.classList.remove('yum')},720)}
function finish(){$('tgs').innerHTML='';var first=!done[T.t.id];done[T.t.id]=(done[T.t.id]||0)+1;try{localStorage.setItem('bereishit.trips',JSON.stringify(done))}catch(e){}
 host();confetti();earn(first?12:6);speak(T.t.bye);later(2600,map)}
function end(){if(!T)return;panelReturn=T.back;T=null;run++;window.tripOn=false;document.body.classList.remove('trip');panelOpen=false;box.className='';box.innerHTML=''}
function act(a,arg,b){if(a==='journeys'){map();return true}if(a==='tripGo'){go(arg);return true}if(a.indexOf('trip')!==0||!T)return false;
 if(a==='tripEnd')map();else if(a==='tripSay')say();else if(a==='tripPick')pick(arg,b);else if(a==='tripFeed')give(arg,b);else if(a==='tripHost'){host();chime([300,360])}return true}
addEventListener('resize',function(){if(!T)return;var L=lanes(box.querySelectorAll('.tc').length);[].forEach.call(box.querySelectorAll('.tc'),function(b,i){b.style.left=L[i][0]+'%';b.style.top=L[i][1]+'%'});q('.scene').style.backgroundImage=u(T.t.scene+(wide()?'-l':'-p'));var g=q('.ground');g.style.setProperty('--gw',Math.round(g.clientHeight*GR[T.t.ground])+'px')});
return{act:act,map:map,go:go,end:end,state:function(){return T}}})();
