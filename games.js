/* ===== משחקי הקריאה =====
   כל משחק משתמש רק באותיות ובנקודות שכבר נלמדו. טעות = רמז עדין, אף פעם לא עונש. */
var GAMES=(function(){
var css=document.createElement('style');css.textContent=
'.sky{position:relative;height:max(210px,min(58vh,470px,100vh - 350px));overflow:hidden;border-radius:24px;border:3px solid #17324a;background:linear-gradient(#6fcdf5,#c9f0ff 60%,#b6e89a 60%,#8fd66f);touch-action:manipulation}'+
'.sky:after{content:"";position:absolute;left:8%;top:9%;width:62px;height:62px;border-radius:50%;background:radial-gradient(circle,#fff6c2 35%,#ffd75e);box-shadow:0 0 44px #ffe9a8}'+
'.bal{position:absolute;bottom:-150px;width:104px;height:124px;min-height:0;border:0;padding:0 0 10px;border-radius:50% 50% 48% 48%/46% 46% 54% 54%;font:700 58px/1.3 "Frank Ruhl Libre","Heebo",serif;color:#17324a;z-index:2;animation:rise linear infinite;box-shadow:inset -10px -14px 22px #0002,inset 12px 14px 20px #ffffffa8,0 8px 16px #17324a33}'+
'.bal:after{content:"";position:absolute;left:50%;top:100%;width:2px;height:46px;background:#17324a66}'+
'.bal.w3{font-size:42px}.bal.pop{animation-play-state:paused!important;transform:scale(1.5);opacity:0;transition:.25s}.bal.no{filter:saturate(.35)}'+
'.sky{container-type:size}@keyframes rise{from{transform:translateY(0)}to{transform:translateY(calc(-112cqh - 150px))}}'+
'.track{position:relative;margin:14px 0 4px;padding:0 6px 20px;display:flex;align-items:flex-end;gap:6px;justify-content:center;overflow:visible;transition:transform 1.7s cubic-bezier(.5,0,.9,.5)}'+
'.track:after{content:"";position:absolute;inset:auto -40px 6px;height:8px;border-radius:4px;background:repeating-linear-gradient(90deg,#8a5a33 0 16px,#0000 16px 30px),linear-gradient(#5b768c,#5b768c) 0 0/100% 3px no-repeat}'+
'.track.go{transform:translateX(-130vw)}'+
'.car{position:relative;z-index:1;min-width:84px;flex:0 1 128px;height:92px;border-radius:18px 18px 12px 12px;border:3px solid #17324a;background:#fff8e2;display:flex;align-items:center;justify-content:center;font:700 clamp(30px,8.4vw,48px)/1.3 "Frank Ruhl Libre","Heebo",serif;box-shadow:inset 0 -10px 0 #0001,inset 0 8px 0 #fff9}'+
'.car:before,.car:after{content:"";position:absolute;bottom:-15px;width:22px;height:22px;border-radius:50%;background:radial-gradient(#ffd75e 30%,#17324a 34%)}.car:before{left:12px}.car:after{right:12px}'+
'.car.empty{border-style:dashed;background:#ffffff88}.car.loco{flex:0 0 74px;min-width:74px;font-size:40px;background:linear-gradient(#8ed0f5,#4fa3dc)}.car.on{animation:plop .35s}'+
'@keyframes plop{0%{transform:translateY(-26px)}70%{transform:translateY(4px)}}'+
'.pcs{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:20px}'+
'.pc{border:3px solid #17324a;border-radius:20px;padding:4px 18px 12px;min-width:84px;font:700 clamp(38px,10vw,56px)/1.35 "Frank Ruhl Libre","Heebo",serif;color:#17324a;box-shadow:0 6px 0 #17324a,inset 0 8px 10px #fffa}.pc.small{font-size:clamp(28px,7.6vw,40px)}.pc[disabled]{opacity:.22;box-shadow:none}.pc.no{animation:sh .4s}'+
'@keyframes sh{25%{transform:translateX(-9px)}75%{transform:translateX(9px)}}'+
'.bigpic{font-size:86px;line-height:1.15;text-align:center;min-height:98px;filter:drop-shadow(0 6px 6px #17324a33)}'+
'.mem{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:14px}.mc{aspect-ratio:3/4;min-height:0;border:3px solid #17324a;border-radius:18px;padding:0;background:linear-gradient(135deg,#5bb3ea,#2e7fc2);color:#fff;font:700 clamp(28px,7.6vw,46px)/1.3 "Frank Ruhl Libre","Heebo",serif;box-shadow:0 5px 0 #17324a;transition:transform .2s}'+
'.mc.up{background:#fffdf4;color:#17324a;transform:translateY(-3px)}.mc.ok{background:#d6f5dd}'+
'.pick{display:flex;gap:12px;justify-content:center;margin-top:16px}.pick button{flex:1;max-width:150px;font-size:66px;line-height:1.2;border:3px solid #17324a;border-radius:24px;background:#fff;padding:12px 0;box-shadow:0 6px 0 #17324a}.pick .no{opacity:.3}.pick .hint{outline:6px solid #ffd75e}'+
'.hub{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:12px;margin-top:8px}.hub button{aspect-ratio:1;border:3px solid #17324a;border-radius:26px;font-size:50px;padding:0;box-shadow:0 6px 0 #17324a,inset 0 9px 12px #fffb}'+
'#chest{position:fixed;inset:0;z-index:93;display:none;flex-direction:column;align-items:center;justify-content:center;background:#17324a88}#chest.on{display:flex}#chest button{background:none;border:0;padding:0;width:230px;height:210px;position:relative}'+
'.lid,.bod{position:absolute;left:15px;width:200px;border:5px solid #17324a}.bod{bottom:0;height:110px;border-radius:10px 10px 22px 22px;background:linear-gradient(#d98a4b,#a9653a)}.lid{bottom:104px;height:70px;border-radius:70px 70px 6px 6px;background:linear-gradient(#f0b06a,#c9793f);transform-origin:50% 100%;transition:transform .45s cubic-bezier(.3,1.6,.5,1)}'+
'.lid:after{content:"";position:absolute;left:78px;bottom:-24px;width:34px;height:38px;border-radius:8px;background:#ffd75e;border:4px solid #17324a}#chest.open .lid{transform:translateY(-44px) rotate(-16deg)}'+
'#chest .fly{position:absolute;left:92px;bottom:80px;font-size:42px;opacity:0}#chest.open .fly{animation:fly 1.1s ease-out forwards}@keyframes fly{20%{opacity:1}to{opacity:1;transform:translate(var(--x),var(--y))}}'+
'.rec{width:130px;height:130px;border-radius:50%;font-size:60px;border:4px solid #17324a;background:#ff8f84;box-shadow:0 7px 0 #17324a}.rec.on{animation:glow .6s infinite alternate;background:#e2574c}'+
'.sky,.pond,.orch,.room{direction:ltr}.want{display:inline-flex;align-items:center;justify-content:center;min-width:92px;height:92px;border-radius:26px;background:#fff3c4;border:3px solid #17324a;font:700 58px/1.3 "Frank Ruhl Libre","Heebo",serif}'+
'.pond,.orch{position:relative;height:min(52vh,430px);margin-top:12px;border-radius:24px;border:3px solid #17324a;overflow:hidden}.pond{background:radial-gradient(60% 22% at 30% 92%,#e9d08b 0 60%,#0000 62%),radial-gradient(50% 18% at 80% 96%,#d8bd74 0 60%,#0000 62%),linear-gradient(#c9f3ff 0 7%,#5fd0f0 8%,#2a9fd6 60%,#1b7fb8)}'+
'.fi{position:absolute;left:-130px;width:122px;height:76px;min-height:0;border:0;padding:0;background:none;animation:swim linear infinite;z-index:2}.fi b{position:absolute;inset:2px 22px 2px 2px;border-radius:50%;background:radial-gradient(circle at 82% 38%,#17324a 0 4px,#fff 5px 9px,#0000 10px),linear-gradient(#ffffffb0,#0000 45%),var(--c);display:flex;align-items:center;justify-content:center;font:700 46px/1.2 "Frank Ruhl Libre","Heebo",serif;color:#17324a;box-shadow:inset 0 -9px 12px #0002;padding-left:0}'+
'.fi:before{content:"";position:absolute;right:0;top:14px;width:36px;height:48px;background:var(--c);clip-path:polygon(0 50%,100% 0,78% 50%,100% 100%)}.fi b{background:radial-gradient(circle at 13% 36%,#17324a 0 4px,#fff 5px 9px,#0000 10px),linear-gradient(#ffffffb0,#0000 45%),var(--c)}.fi.rv{animation-name:swimR}.fi.rv:before{right:auto;left:0;transform:scaleX(-1)}.fi.rv b{inset:2px 2px 2px 22px;background:radial-gradient(circle at 87% 36%,#17324a 0 4px,#fff 5px 9px,#0000 10px),linear-gradient(#ffffffb0,#0000 45%),var(--c)}'+
'.pond{container-type:size}@keyframes swim{from{transform:translate(calc(104cqw + 130px),0)}50%{transform:translate(calc(52cqw + 60px),-14px)}to{transform:translate(0,0)}}@keyframes swimR{from{transform:translate(0,0)}50%{transform:translate(calc(52cqw + 60px),14px)}to{transform:translate(calc(104cqw + 130px),0)}}.fi.reel{transition:top .7s .1s,transform .6s;top:-110px!important;transform:rotate(80deg)}.fi.no b,.fr.no{animation:sh .4s}.fi.lit b,.fr.lit{outline:6px solid #ffd75e}'+
'.rod{position:absolute;top:0;width:3px;height:0;background:#17324a;z-index:3;transition:height .15s}'+
'.orch{background:linear-gradient(#8fdcff,#d9f5ff 72%,#8fd66f 73%,#6cc24f)}.orch i{position:absolute}.tr{left:44%;width:12%;top:52%;bottom:9%;background:linear-gradient(90deg,#8a5a33,#b07a4f,#8a5a33);border-radius:12px}.cr{border-radius:50%;background:radial-gradient(circle at 35% 28%,#9be27c,#4fae4a 75%);box-shadow:inset -12px -16px 26px #0002}.c1{left:3%;top:14%;width:52%;height:54%}.c2{right:3%;top:14%;width:52%;height:54%}.c3{left:20%;top:1%;width:60%;height:56%}'+
'.fr{position:absolute;width:84px;height:84px;min-height:0;margin-left:-26px;padding:0;border:0;border-radius:48% 48% 50% 50%;background:radial-gradient(circle at 32% 26%,#fff9,#0000 34%),var(--c);font:700 46px/1.2 "Frank Ruhl Libre","Heebo",serif;color:#17324a;box-shadow:inset -8px -10px 14px #0002,0 5px 8px #17324a44;animation:sway 2.4s ease-in-out infinite alternate;transform-origin:50% -10px;z-index:2}.fr:before{content:"";position:absolute;left:46%;top:-9px;width:24px;height:13px;border-radius:0 100% 0 100%;background:#3f9e4d}@keyframes sway{from{transform:rotate(-5deg)}to{transform:rotate(5deg)}}.fr.got{transition:top .7s cubic-bezier(.5,0,.9,.6),opacity .3s .6s;top:88%!important;opacity:0}'+
'.room{position:relative;height:min(50vh,430px);border-radius:24px;border:3px solid #17324a;overflow:hidden;background:repeating-linear-gradient(90deg,#fff1cf 0 34px,#ffe9bb 34px 68px) 0 0/100% 58% no-repeat,repeating-linear-gradient(90deg,#d9a066 0 58px,#cf935a 58px 60px) 0 100%/100% 42% no-repeat}.room:before{content:"";position:absolute;left:0;right:0;top:57%;height:10px;background:#fffaf0;border-bottom:3px solid #17324a33}.rug{position:absolute;left:24%;top:68%;width:52%;height:25%;border-radius:50%;background:radial-gradient(#ffd75e 0 30%,#ff9db5 31% 60%,#8fcbf5 61%)}'+
'.th{position:absolute;transform:translate(-50%,-50%);background:none;border:0;padding:0;line-height:1.1;min-height:0;filter:drop-shadow(0 7px 5px #17324a55)}.th.mv{animation:bounceC .5s infinite alternate;filter:drop-shadow(0 0 12px #ffd000)}.th.new{animation:dropC .6s cubic-bezier(.3,1.5,.5,1)}@keyframes bounceC{to{transform:translate(-50%,-62%) scale(1.12)}}@keyframes dropC{from{transform:translate(-50%,-260%)}}'+
'.keys{display:grid;grid-template-columns:repeat(auto-fill,minmax(88px,1fr));gap:10px;margin-top:12px}.keys button{border:3px solid #17324a;border-radius:20px;padding:4px;box-shadow:0 5px 0 #17324a;display:grid;grid-template-columns:1fr 1fr;align-items:center;min-height:86px}.keys b{font:700 40px/1.2 "Frank Ruhl Libre","Heebo",serif}.keys span{font-size:32px}.keys small{grid-column:1/-1;font-weight:900;font-size:15px;min-height:18px}.keys .lock{background:#e8eef2;opacity:.75}.keys .own{background:#d6f5dd!important}.keys .no{animation:sh .4s}'+
'@media(max-height:500px){.pond,.orch,.room{height:230px}.fr{width:62px;height:62px;font-size:34px}.fi{transform:scale(.8)}.want{height:56px;min-width:60px;font-size:36px}.sky{height:210px}.bal{width:78px;height:92px;font-size:42px}.bal.w3{font-size:30px}.bigpic{font-size:48px;min-height:54px}.mem{grid-template-columns:repeat(8,1fr)}.car{height:66px}.pick button{font-size:46px}.pcs{margin-top:8px}.hub button{aspect-ratio:auto;height:86px}}';
document.head.appendChild(css);
var COL=['#ffd75e','#ff9db5','#8fe0a5','#8fcbf5','#c9a7ee','#ffb07a'],st=null,run=0;
/* רקעים וחלקים שרונדרו בבלנדר (tools/bg.py) */
function pic3(n){return 'url(assets/bg/'+n+'.webp)'}
var css3=document.createElement('style');css3.textContent=['sky','pond','orch','room'].map(function(n){
 return '.'+n+'{background:#9bdcf7 '+pic3(n+'-p')+' center bottom/cover no-repeat}@media(min-aspect-ratio:1/1){.'+n+'{background-image:'+pic3(n+'-l')+'}}'}).join('')+
'.sky:after,.room:before,.fi:before,.fr:before,.bal:after,.lid:after,.car:before,.car:after{display:none}'+
'.bal{background:var(--s) center top/100% 100% no-repeat;border-radius:0;box-shadow:none;filter:drop-shadow(0 8px 8px #17324a33);padding-bottom:16px}'+
'.pond{--fh:104px}.fi{width:138px;height:var(--fh)}.fi b,.fr{font-size:54px!important}@media(max-height:500px){.pond{--fh:80px}.fi{width:106px}.fi b,.fr{font-size:44px!important}.fr{width:76px}}.fi b,.fi.rv b{inset:0;background:var(--s) center/100% 100% no-repeat;box-shadow:none;border-radius:0;filter:drop-shadow(0 6px 5px #0b4a7a55);padding:0 14px 0 0}.fi.rv b{background:none;padding:0 0 0 14px}'+
'.fi.rv:before{display:block;content:"";inset:0;width:auto;height:auto;clip-path:none;transform:scaleX(-1);background:var(--s) center/100% 100% no-repeat;filter:drop-shadow(0 6px 5px #0b4a7a55)}.fi.lit b,.fr.lit{outline:0;filter:drop-shadow(0 0 7px #fff) drop-shadow(0 0 12px #ffd000)}'+
'.fr{width:92px;height:auto;aspect-ratio:1;background:var(--s) center/contain no-repeat;border-radius:0;box-shadow:none;filter:drop-shadow(0 7px 6px #17324a66);padding-top:16px}'+
'.car,.car.empty,.car.loco{border:0;border-radius:0;box-shadow:none;background:var(--s,'+pic3('carE')+') center/100% 100% no-repeat;padding-bottom:14px;height:104px}.car.loco{flex:0 0 104px;min-width:84px;background:'+pic3('loco')+' center bottom/contain no-repeat;height:128px}.track{padding-bottom:12px;gap:2px}.track:after{bottom:4px;left:0;right:0}.car{font-size:clamp(34px,9.6vw,58px)}'+
'.lid,.bod{border:0;border-radius:0}.bod{height:126px;background:'+pic3('chest')+' center/100% 100% no-repeat}.lid{background:'+pic3('lid')+' center/100% 100% no-repeat;bottom:108px;height:76px}'+
'#chest{background:radial-gradient(#17324a55,#17324acc)}#chest button{width:min(82vw,58vh);height:min(82vw,58vh)}#chest img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 22px 18px #0007)}#chest .c1{opacity:0}#chest.on .c0{animation:chJ 1s ease-in-out infinite}#chest.open .c0{opacity:0;animation:none}#chest.open .c1{opacity:1;animation:chO .55s cubic-bezier(.3,1.7,.5,1)}'+
'@keyframes chJ{0%,55%,100%{transform:none}65%{transform:rotate(-4deg) scale(1.03)}75%{transform:rotate(4deg) scale(1.05)}85%{transform:rotate(-3deg)}}@keyframes chO{from{transform:scale(.8,.7)}}'+
'#chest .ray{position:absolute;left:50%;top:50%;width:170vmax;height:170vmax;margin:-85vmax 0 0 -85vmax;background:repeating-conic-gradient(#ffe27a55 0 10deg,#0000 10deg 22deg);-webkit-mask:radial-gradient(#000,#0000 45%);mask:radial-gradient(#000,#0000 45%);opacity:0;transition:opacity .5s;animation:chR 24s linear infinite}@keyframes chR{to{transform:rotate(360deg)}}#chest.open .ray{opacity:1}'+
'#chest .fly{left:45%;bottom:48%;font-size:min(14vw,64px)}';document.head.appendChild(css3);
function mission(){return MISSIONS[missionIdx]}
/* מה שהילד כבר למד */
function syllables(){return listenPool()}
function words(){var n=stageWords(gate).map(function(w){return{w:w.w,s:w.s,pic:w.pic,isNew:gate>0&&!allowedWord(w.w,gate-1)}});return freshFirst(n)}
function distinct(pool,target,n){var u={};u[soundKey(target.say)]=1;
 return shuffle(pool).filter(function(x){var k=soundKey(x.say);if(u[k])return false;u[k]=1;return true}).slice(0,n)}
function dots(n,t){var s='';for(var i=0;i<t;i++)s+=i<n?'⭐':'☆';return s}
function open(kind,title,html,line,next){run++;st={kind:kind,n:0,run:run};
 openPanel(panelHead(title)+html+'<p class="feedback" id="gFb"></p>',menuOpen||hubOpen?'menu':'world');
 var r=run;speak(line,function(){if(st&&st.run===r&&panelOpen)next()})}
var hubOpen=false;
function live(r){return st&&st.run===r&&panelOpen}
function finish(coinsGain){var k=st.kind,kf=st.fix,m=mission(),r=st.run;if(kf)learn(kf.label);chime([523,659,784,1046]);confetti();speak(['יָפֶה מְאֹד!','כָּל הַכָּבוֹד!','אַלּוּף!'][st.run%2]);
 setTimeout(function(){if(!live(r))return;st=null;hubOpen=false;
  if(m&&m.key.indexOf(k)===0&&started&&(!m.target||kf&&kf.label===m.target.label)){panelReturn='world';closePanel();completeMission(m.key,coinsGain)}
  else{earn(coinsGain);closePanel()}},1500)}
function after(ms,fn){var r=st.run;setTimeout(function(){if(live(r))fn()},ms)}

/* 1. תופסים את הבלון */
function katch(tg){open('catch','🎈','<div class="center"><button class="listen" data-act="gSay">🔊</button></div><div class="sky" id="sky" style="margin-top:12px"></div>',
 'אֲנִי אוֹמֶרֶת, וְאַתֶּם תּוֹפְסִים אֶת הַבַּלּוֹן!',function(){sayT()});st.fix=tg&&tg.say?tg:null;st.goal=st.fix?4:6;katchRound();coach('#panelCard .listen','catch')}
function katchRound(){var p=syllables(),t=target(p),o=shuffle([t].concat(distinct(p.filter(function(x){return x!==t}),t,3)));st.t=t;st.miss=0;
 var W=$('sky').clientWidth||320,bw=innerHeight<=500?78:104,gap=(W-bw)/Math.max(1,o.length-1);
 $('sky').innerHTML=o.map(function(x,i){return '<button class="bal'+(x.label.length>4?' w3':'')+'" data-act="gCatch" data-arg="'+(x===t?1:0)+'" style="left:'+Math.round(Math.min(gap,bw+30)*i+Math.max(0,(W-bw-Math.min(gap,bw+30)*(o.length-1))/2))+'px;--s:'+pic3('balloon'+(i+st.n)%6)+';animation-duration:'+(11+i%3*1.6)+'s;animation-delay:-'+(2.2+[1.6,0,2.4,.8][i%4])+'s">'+x.label+'</button>'}).join('');
 $('gFb').textContent=dots(st.n,st.goal)}
/* כשהמשימה היא אות מסוימת — דווקא היא המטרה */
function target(p){st.had=st.had||[];if(!st.fix||st.had.length&&st.had.length%3){var z=pickNext(p,st.had);st.had.push(z.label);return z}st.had.push(st.fix.label);var h=p.filter(function(x){return x.label===st.fix.label})[0];if(!h){h=st.fix;p.push(h)}return h}
function sayT(){if(st&&st.t)speak(st.kind==='pics'&&!st.lock?READ:st.t.say)}
function doCatch(ok,b){if(b.classList.contains('pop')||st.lock)return;
 if(ok==='1'){st.lock=true;b.classList.add('pop');chime([660,880]);st.n++;goodAnswer(st.t.label);speak(st.t.say);$('gFb').textContent=dots(st.n,st.goal);
  if(st.n>=st.goal)finish(5);else after(1100,function(){st.lock=false;katchRound();sayT()})}
 else{b.classList.add('no');st.miss++;badAnswer(st.t.label);sayT();
  if(st.miss>=2)[].forEach.call(document.querySelectorAll('.bal[data-arg="1"]'),function(x){x.style.filter='drop-shadow(0 0 7px #fff) drop-shadow(0 0 14px #ffb800)'})}}

/* 2. בונים מילה ברכבת */
function train(){open('train','🚂','<div class="bigpic" id="gPic"></div><div class="center"><button class="listen" data-act="gSay">🔊</button></div><div class="track" id="gTr" dir="rtl"></div><div class="pcs" id="gPc" dir="rtl"></div>',
  'שִׁמְעוּ אֶת הַמִּלָּה, וּבְנוּ אוֹתָהּ בַּקְּרוֹנוֹת!',function(){sayT()});
 st.list=words().filter(function(w){return w.s.length>1}).slice(0,3);trainRound()}
/* 3ב. רכבת המשפטים: כל קרון הוא מילה */
function sent(){open('sent','🚂','<div class="bigpic" id="gPic"></div><div class="center"><button class="listen" data-act="gSay">🔊</button></div><div class="track" id="gTr" dir="rtl"></div><div class="pcs" id="gPc" dir="rtl"></div>',
  'שִׁמְעוּ אֶת הַמִּשְׁפָּט, וּבְנוּ אוֹתוֹ בַּקְּרוֹנוֹת!',function(){sayT()});
 var a=stageSentences(gate),n=a.map(function(x){x.isNew=gate>0&&!allowedWord(x.w.replace(/ /g,''),gate-1);return x});st.list=freshFirst(n).slice(0,3);trainRound()}
function sentSay(t){return t.split(' ').map(wordSay).join('. ')}
function trainRound(){var w=st.list[st.n];sawWord(w.w);st.t={label:w.w,say:sentSay(w.w)};st.w=w;st.at=0;st.miss=0;
 st.parts=w.s.map(function(x){return{t:x,say:wordSay(x)}});
 $('gPic').textContent=w.pic||'🔊';$('gPic').style.display=w.pic?'':'none';
 var extra=words().filter(function(q){return q.w!==w.w&&(st.kind==='sent'?w.s.indexOf(q.w)<0&&q.w.length<11&&q.w.length>5:q.s.length>1)&&w.s.indexOf(q.s[0])<0&&soundKey(wordSay(q.s[0]))!==soundKey(st.parts[0].say)})[0];
 var pcs=st.parts.map(function(x,i){return{t:x.t,i:i}});if(extra)pcs.push({t:st.kind==='sent'?extra.w:extra.s[0],i:-1});
 cars();pieces(shuffle(pcs));$('gFb').textContent=dots(st.n,st.list.length)}
function cars(){$('gTr').className='track';$('gTr').innerHTML='<div class="car loco"></div>'+st.parts.map(function(x,i){
  return '<div class="car'+(i<st.at||x.fixed?(i===st.at-1?' on':''):' empty')+'" style="'+(i<st.at||x.fixed?'--s:'+pic3('car'+i%6):'')+(st.parts.length>3||st.kind==='sent'?';flex-basis:auto;min-width:'+(st.kind==='sent'?66:i<st.at||x.fixed?0:46)+'px;padding:0 8px 12px;height:76px;font-size:clamp(19px,5.4vw,38px)':'')+'">'+(i<st.at||x.fixed?x.t:'')+'</div>'}).join('')}
function pieces(p){$('gPc').innerHTML=p.map(function(x,i){return '<button class="pc'+(x.t.length>7?' small':'')+'" style="background:'+COL[(i+2)%6]+'" data-act="gPiece" data-arg="'+x.i+'">'+x.t+'</button>'}).join('')}
function piece(i,b){if(st.lock)return;i=+i;
 if(i===st.at){b.disabled=true;b.classList.remove('hint');st.at++;st.miss=0;var x=st.parts[i];chime([523+90*i,659+90*i]);speak(x.say);
  while(st.parts[st.at]&&st.parts[st.at].fixed)st.at++;
  cars();
  if(st.at>=st.parts.length){st.lock=true;goodAnswer();if(window.DAY&&st.kind==='train')DAY.hit('word');
   after(1000,function(){sayT();$('gTr').classList.add('go');chime([784,988,784,988])});
   st.n++;$('gFb').textContent=dots(st.n,st.list.length);
   after(3100,function(){if(st.kind==='order'||st.n>=st.list.length)finish(st.kind==='order'?8:6);else{st.lock=false;trainRound();sayT()}})}}
 else{b.classList.remove('no');void b.offsetWidth;b.classList.add('no');st.miss++;badAnswer();speak(st.parts[st.at].say);
  if(st.miss>=2){var h=document.querySelector('.pc[data-arg="'+st.at+'"]');if(h)h.classList.add('coached')}}}
/* 4. זיכרון */
function memory(){open('memory','🧠','<div class="mem" id="gMem"></div>','הִפְכוּ קְלָפִים, וּמִצְאוּ זוּגוֹת!',function(){});
 var c=[];
 if(words().filter(function(w){return w.pic}).length<4){var p=syllables(),t=pickWeak(p);[t].concat(distinct(p.filter(function(x){return x!==t}),t,3)).forEach(function(x,i){c.push({k:i,h:x.label,say:x.say},{k:i,h:x.label,say:x.say})})}
 else{var seen={};words().filter(function(w){if(!w.pic||seen[w.pic])return false;return seen[w.pic]=1}).slice(0,4).forEach(function(w,i){sawWord(w.w);c.push({k:i,h:w.w,say:wordSay(w.w)},{k:i,h:w.pic,say:wordSay(w.w)})})}
 st.c=shuffle(c);st.up=[];
 $('gMem').innerHTML=st.c.map(function(x,i){return '<button class="mc" data-act="gFlip" data-arg="'+i+'">⭐</button>'}).join('');coach('#gMem .mc','memory')}
function flip(i,b){if(st.lock||b.classList.contains('up'))return;var x=st.c[i];b.classList.add('up');b.textContent=x.h;speak(x.say);st.up.push([x,b]);
 if(st.up.length<2)return;st.lock=true;var a=st.up;st.up=[];
 if(a[0][0].k===a[1][0].k){a.forEach(function(q){q[1].classList.add('ok')});chime([660,880]);st.n++;goodAnswer();st.lock=false;if(st.n*2>=st.c.length)finish(5)}
 else after(1300,function(){a.forEach(function(q){q[1].classList.remove('up');q[1].textContent='⭐'});st.lock=false})}

/* 5. קוראים מילה ובוחרים תמונה */
/* הילד קורא לבד: את המילה שומעים רק אחרי שבחר בתמונה הנכונה */
var READ='קִרְאוּ אֶת הַמִּלָּה, וּמִצְאוּ אֶת הַתְּמוּנָה!';
function pics(){var up={};open('pics','🖼️','<div class="verse" id="gW"></div><div class="pick" id="gP"></div>','קִרְאוּ אֶת הַמִּלָּה, וּמִצְאוּ אֶת הַתְּמוּנָה!',function(){});
 st.list=words().filter(function(w){if(!w.pic||up[w.pic])return false;return up[w.pic]=1}).slice(0,5);picRound()}
function picRound(){var w=st.list[st.n];sawWord(w.w);var u={};u[w.pic]=1;st.miss=0;st.t={label:w.w,say:wordSay(w.w)};
 var o=shuffle([w].concat(words().filter(function(q){if(!q.pic||u[q.pic])return false;return u[q.pic]=1}).slice(0,2)));
 $('gW').textContent=w.w;$('gP').innerHTML=o.map(function(x){return '<button data-act="gPic" data-arg="'+(x.w===w.w?1:0)+'">'+x.pic+'</button>'}).join('');$('gFb').textContent=dots(st.n,st.list.length)}
function pic(ok,b){if(st.lock)return;
 if(ok==='1'){if(window.DAY)DAY.hit('word');st.lock=true;st.n++;chime([660,880]);speak(st.t.say);b.style.background='#b9ecc6';goodAnswer(st.t.label);$('gFb').textContent=dots(st.n,st.list.length);
  if(st.n>=st.list.length)finish(5);else after(1500,function(){st.lock=false;picRound()})}
 else{b.classList.add('no');st.miss++;badAnswer(st.t.label);speak(READ);if(st.miss>=2)document.querySelector('#gP [data-arg="1"]').classList.add('hint')}}

/* 6. מקליטים ושומעים את עצמנו: נשאר בזיכרון בלבד ונמחק מיד */
var recd=null,stream=null,url=null;
function wipe(){try{if(recd&&recd.state==='recording')recd.stop()}catch(e){}if(stream)stream.getTracks().forEach(function(t){t.stop()});if(url)URL.revokeObjectURL(url);recd=stream=url=null}
function record(){wipe();open('record','🎙️','<div class="verse" id="gW"></div><div class="center" style="margin:22px 0;display:flex;gap:18px;justify-content:center;align-items:center"><button class="rec" id="gRec" data-act="gRec">🎙️</button><button class="listen" data-act="gSay">🔊</button><button class="listen" data-act="gNext">▶</button></div>',
 'קִרְאוּ בְּקוֹל, וְאָז תִּשְׁמְעוּ אֶת עַצְמְכֶם!',function(){});st.list=words();recShow();coach('#gRec','record')}
function recShow(){var w=st.list[st.n%st.list.length];st.t={label:w.w,say:wordSay(w.w)};$('gW').textContent=w.w}
function rec(){var r=st.run,b=$('gRec');
 if(recd&&recd.state==='recording'){recd.stop();return}
 if(!navigator.mediaDevices||!window.MediaRecorder){speak('אֵין מִיקְרוֹפוֹן!');return}
 hush();
 navigator.mediaDevices.getUserMedia({audio:true}).then(function(s){
  if(!live(r)){s.getTracks().forEach(function(t){t.stop()});return}
  stream=s;var ch=[];recd=new MediaRecorder(s);recd.ondataavailable=function(e){ch.push(e.data)};
  recd.onstop=function(){b.classList.remove('on');s.getTracks().forEach(function(t){t.stop()});
   if(!live(r))return;url=URL.createObjectURL(new Blob(ch,{type:recd.mimeType}));var a=new Audio(url),u=url;ch=[];
   a.onended=function(){URL.revokeObjectURL(u);if(live(r)){sayT();$('gFb').textContent='⭐'}};a.play()};
  recd.start();b.classList.add('on');setTimeout(function(){if(recd&&recd.state==='recording')recd.stop()},6000)
 }).catch(function(){speak('אֵין מִיקְרוֹפוֹן!')})}

/* 7. עוזרים לילד ברחוב */
function help(n){var p=syllables(),t=pickWeak(p);open('help','🙋','<div class="center"><span id="gHelp"></span><br><button class="listen" data-act="gSay">🔊</button></div><div class="opts" id="gO"></div>',
  'אֲנִי מְחַפֵּשׂ אֶת הָאוֹת. תַּעַזְרוּ לִי?',function(){sayT()});
 st.npc=n;st.t=t;st.miss=0;$('gHelp').innerHTML=avatarSVG(n.kind,110);
 $('gO').innerHTML=shuffle([t].concat(distinct(p.filter(function(x){return x!==t}),t,2))).map(function(x){return '<button class="opt" data-act="gHelp" data-arg="'+(x===t?1:0)+'">'+x.label+'</button>'}).join('')}
function helped(ok,b){if(st.lock)return;
 if(ok==='1'){st.lock=true;b.classList.add('good');goodAnswer(st.t.label);speak('תּוֹדָה רַבָּה!');chime([660,880,990]);var n=st.npc;n.done();earn(2);after(1500,function(){st=null;closePanel()})}
 else{b.classList.add('bad');st.miss++;badAnswer(st.t.label);sayT();if(st.miss>=2)document.querySelector('#gO [data-arg="1"]').classList.add('hint')}}

/* 8. דגים את האות  9. קוטפים בפרדס: אוספים דווקא אות אחת, או דווקא נקודה אחת */
function gather(kind,tg){var fish=kind==='fish';
 open(kind,fish?'🎣':'🍎','<div class="center" style="display:flex;gap:14px;justify-content:center;align-items:center"><span class="want" id="gWant"></span><button class="listen" data-act="gSay">🔊</button></div><div class="'+(fish?'pond':'orch')+'" id="gA">'+(fish?'<span class="rod" id="gRod"></span>':'')+'</div>',
  fish?'דּוּגוּ רַק אֶת הָאוֹת שֶׁאֲנִי אוֹמֶרֶת!':'קִטְפוּ רַק מָה שֶׁאֲנִי אוֹמֶרֶת!',function(){sayT()});
 st.n=0;st.fix=tg&&tg.say?tg:null;gatherRound()}
function gatherRound(){st.q=null;var fish=st.kind==='fish',p=syllables(),byMark=!fish&&gate>0&&st.n===1,all=[],t;
 if(byMark){ /* אוספים לפי הנקודה: אותיות שונות, אותה נקודה */
  var K=stagePoints(gate).filter(function(q){return 'kpesiu'.indexOf(q)>-1&&q.length===1}),kk=STAGES[gate].p.filter(function(q){return K.indexOf(q)>-1})[0]||K[Math.floor(Math.random()*K.length)],ms=K.map(function(q){return POINTS[q][0]}),m=POINTS[kk][0],nm=POINTS[kk][pron==='chabad'?1:2],L=shuffle(stageLetters(gate).filter(function(l){return !/[ךםןףץ]/.test(l)}));while(L.length<8)L=L.concat(L);
  t={label:'◌'+m,say:nm};for(var i=0;i<4;i++)all.push({h:L[i]+m,ok:1});var o=ms.filter(function(x){return x!==m});for(i=4;i<8;i++)all.push({h:L[i]+o[i%o.length],ok:0})}
 else{ /* ארבע הברות שונות, אחת אחרי השנייה; השאר מסיחים */
  st.had=[];var q4=[];for(i=0;i<4;i++){var z=target(p);if(i&&st.fix&&i===3&&z.label===st.fix.label&&p.length>3)z=pickNext(p,st.had);for(var tr=0;tr<6&&i&&q4.some(function(w){return w.label!==z.label&&soundKey(w.say)===soundKey(z.say)});tr++)z=pickNext(p,st.had);q4.push(z)}
  q4.forEach(function(z){all.push({h:z.label,say:z.say,ok:0})});var hv=q4.map(function(z){return soundKey(z.say)}),d=shuffle(p).filter(function(x){var k=soundKey(x.say);if(hv.indexOf(k)>-1)return false;hv.push(k);return true}).slice(0,4);for(i=0;i<4;i++){var y=d[i]||p[i%p.length];all.push({h:y.label,say:y.say,ok:0})}
  st.q=q4;t=q4[0]}
 st.t=t;st.miss=0;st.got=0;st.lock=false;$('gWant').textContent=t.label;all=shuffle(all);
 [].forEach.call($('gA').querySelectorAll('.fi,.fr'),function(x){x.remove()});
 var pos=[[20,15],[43,7],[66,15],[10,36],[33,30],[56,33],[78,37],[45,53]];
 $('gA').insertAdjacentHTML('beforeend',all.map(function(x,i){
  return fish?'<button class="fi'+(i%2?' rv':'')+'" data-act="gTake" data-arg="'+x.ok+'" data-h="'+x.h+'" data-say="'+(x.say||'')+'" style="top:calc((100% - var(--fh))*'+(.02+i*.137).toFixed(3)+');--s:'+pic3('fish'+i%6)+';animation-duration:'+(13+i%4*2.2)+'s;animation-delay:-'+(i*3.7%13)+'s"><b>'+x.h+'</b></button>'
   :'<button class="fr" data-act="gTake" data-arg="'+x.ok+'" data-h="'+x.h+'" data-say="'+(x.say||'')+'" style="left:'+pos[i][0]+'%;top:'+pos[i][1]+'%;--s:'+pic3('fruit'+i%3)+';animation-delay:-'+i*.4+'s">'+x.h+'</button>'}).join(''));
 basket()}
function basket(){$('gFb').textContent=(st.kind==='fish'?'🪣 ':'🧺 ')+dots(st.got,4)}
function take(ok,b){if(st.lock||b.classList.contains('got'))return;var fish=st.kind==='fish';if(st.q)ok=b.dataset.h===st.t.label?'1':'0';
 if(ok==='1'){b.classList.add('got');st.got++;chime([520+st.got*70,700+st.got*70]);basket();speak(st.t.say);
  if(fish){var a=$('gA').getBoundingClientRect(),q=b.getBoundingClientRect(),rod=$('gRod');b.style.left=(q.left-a.left)+'px';b.style.top=(q.top-a.top)+'px';b.style.animation='none';void b.offsetWidth;rod.style.left=(q.left-a.left+q.width/2)+'px';rod.style.height=(q.top-a.top+10)+'px';b.classList.add('reel');after(650,function(){rod.style.height='0'})}
  if(st.got>=4){st.lock=true;goodAnswer(st.t.label);st.n++;if(st.n>=(st.fix&&(fish||gate<1)?1:2))finish(st.fix?3:6);else after(1500,function(){gatherRound();sayT()})}
  else if(st.q){goodAnswer(st.t.label);st.lock=true;st.miss=0;after(fish?1150:1000,function(){st.t=st.q[st.got];st.lock=false;$('gWant').textContent=st.t.label;$('gWant').animate&&$('gWant').animate([{transform:'scale(.6)'},{transform:'scale(1.25)'},{transform:'scale(1)'}],{duration:420});sayT()})}}
 else{b.classList.remove('no');void b.offsetWidth;b.classList.add('no');st.miss++;badAnswer(st.t.label);speak((b.dataset.say?'זֶה '+b.dataset.say+'. ':'')+st.t.say);
  if(st.miss>=2)[].forEach.call($('gA').querySelectorAll('[data-act="gTake"]:not(.got)'),function(x){if(st.q?x.dataset.h===st.t.label:x.dataset.arg==='1')x.classList.add('lit')})}}

/* 10. הבית שלי: אות שנאספה היא מפתח לחפצים שמתחילים בה */
var STUFF=[['א','אֲרוֹן','🗄️',0,5],['ב','בַּלּוֹן','🎈',0,4],['ג','גָּבִיעַ','🏆','גּוֹבִיעַ',6],['ד','דֶּלֶת','🚪','דֶּלֶס',5],['ה','הֲדַס','🌿',0,4],['ו','וֶרֶד','🌹',0,4],['ז','זֵר','💐','זֵייר',4],
 ['ח','חַלּוֹן','🪟',0,6],['ט','טֶלֶפוֹן','☎️',0,6],['י','יוֹנָה','🕊️','יוֹינוֹ',5],['כ','כִּסֵּא','🪑','כִּסֵּיי',5],['ל','לֶחֶם','🍞',0,3],['מ','מִטָּה','🛏️','מִטּוֹ',8],['נ','נֵרוֹת','🕯️🕯️','נֵירוֹיס',5],
 ['ס','סַפָּה','🛋️','סַפּוֹ',8],['ע','עָצִיץ','🪴','עוֹצִיץ',4],['פ','פְּרָחִים','🌷','פְּרוֹחִים',4],['צ','צַלַּחַת','🍽️','צַלַּחַס',3],['ק','קֻמְקוּם','🫖',0,5],['ר','רַכֶּבֶת','🚂','רַכֶּבֶס',6],['ש','שָׁעוֹן','🕰️','שׁוֹעוֹן',7],['ת','תְּמוּנָה','🖼️','תְּמוּנוֹ',5]];
var SPOT={'🗄️':[80,52],'🎈':[60,22],'🏆':[44,50],'🚪':[92,48],'🌿':[8,68],'🌹':[36,52],'💐':[52,54],'🪟':[50,20],'☎️':[28,54],'🕊️':[70,14],'🪑':[62,74],'🍞':[46,72],'🛏️':[18,78],'🕯️🕯️':[40,68],'🛋️':[74,78],'🪴':[92,74],'🌷':[30,86],'🍽️':[54,74],'🫖':[38,76],'🚂':[52,92],'🕰️':[32,20],'🖼️':[14,24]};
function has(b){return collected.concat(Object.keys(learnedSyl)).some(function(l){var c=l.charAt(0);return ({'ך':'כ','ם':'מ','ן':'נ','ף':'פ','ץ':'צ'}[c]||c)===b})}
function thingSay(x){return pron==='chabad'&&x[3]?x[3]:x[1]}
function home(sel){st=null;var mine=room.map(function(o){return o.e});
 openPanel(panelHead('🏡')+'<div class="room" id="gRoom">'+room.map(function(o,i){return '<button class="th" data-act="hThing" data-arg="'+i+'" style="left:'+o.x+'%;top:'+o.y+'%;font-size:'+(/🛏️|🛋️|🗄️|🚪|🪟/.test(o.e)?'clamp(58px,17vw,96px)':'clamp(42px,11vw,64px)')+'">'+o.e+'</button>'}).join('')+'</div>'+
  '<p class="center" style="margin:10px 0 0"><span class="pill" style="display:inline-flex">🪙 <span id="hCoins">'+coins+'</span></span></p><div class="keys">'+STUFF.map(function(x,i){var h=has(x[0]),o=mine.indexOf(x[2])>-1;
   return '<button data-act="hBuy" data-arg="'+i+'" class="'+(h?'':'lock')+(o?' own':'')+'" style="background:'+(h?COL[i%6]:'')+'"><b>'+x[0]+'</b><span>'+(h?x[2]:'🔒')+'</span><small>'+(o?'✓':h?'🪙 '+x[4]:'')+'</small></button>'}).join('')+'</div>',started?'world':'menu');
 if(!sel)speak(collected.length||Object.keys(learnedSyl).length?'הַבַּיִת שֶׁלָּכֶם! כָּל אוֹת שֶׁאֲסַפְתֶּם פּוֹתַחַת חֵפֶץ!':'אִסְפוּ אוֹתִיּוֹת, וְתִפְתְּחוּ חֲפָצִים לַבַּיִת!')}
var mv=null;
function homeAct(a,arg,b,ev){if(a==='hBuy'){var x=STUFF[+arg],k=b.closest('.keys').scrollTop;
  if(!has(x[0])){b.classList.remove('no');void b.offsetWidth;b.classList.add('no');var l=LETTERS.filter(function(q){return q[0].charAt(0)===x[0]})[0];speak('קֹדֶם נִמְצָא אֶת הָאוֹת '+letterSay(l)+'!');return}
  if(room.some(function(o){return o.e===x[2]})){speak(thingSay(x));return}
  if(coins<x[4]){b.classList.remove('no');void b.offsetWidth;b.classList.add('no');speak('עוֹד קְצָת מַטְבְּעוֹת! בּוֹאוּ נְשַׂחֵק!');return}
  setCoins(coins-x[4]);room.push({e:x[2],x:SPOT[x[2]][0],y:SPOT[x[2]][1]});chime([523,659,784]);confetti();home(1);speak(thingSay(x)+'!');$('gRoom').lastElementChild.classList.add('new');$('panelCard').scrollIntoView&&($('ov-panel').scrollTop=0);return}
 var o=room[+arg],s=STUFF.filter(function(q){return q[2]===o.e})[0];if(mv!==null&&document.querySelector('.th.mv'))document.querySelector('.th.mv').classList.remove('mv');
 if(mv===+arg){mv=null;return}mv=+arg;b.classList.add('mv');speak(thingSay(s))}
/* נוגעים בחפץ, ואז נוגעים במקום החדש שלו */
document.addEventListener('click',function(e){var r=e.target.closest&&e.target.closest('#gRoom');if(!r||mv===null||e.target.closest('.th'))return;var q=r.getBoundingClientRect(),el=document.querySelector('.th.mv');if(!el){mv=null;return}
 room[mv].x=Math.round(Math.max(7,Math.min(93,(e.clientX-q.left)/q.width*100)));room[mv].y=Math.round(Math.max(12,Math.min(92,(e.clientY-q.top)/q.height*100)));
 el.style.left=room[mv].x+'%';el.style.top=room[mv].y+'%';el.classList.remove('mv');mv=null;chime([660])});

/* אוצר: תמיד אותו פרס, אחרי חמש תשובות נכונות ברצף */
var ch=document.createElement('div');ch.id='chest';ch.innerHTML='<i class="ray"></i><button data-act="gChest" aria-label="אוצר"><img class="c0" src="assets/bg/chest0.webp" alt=""><img class="c1" src="assets/bg/chest1.webp" alt="">'+
 [[-120,-120],[-60,-170],[0,-190],[60,-170],[120,-120]].map(function(p){return '<span class="fly" style="--x:'+p[0]+'px;--y:'+p[1]+'px">🪙</span>'}).join('')+'</button>';document.body.appendChild(ch);
var chT=null;
window.openTreasure=function(){if(document.body.classList.contains('intro')||menuOpen||restShown)return;ch.className='on';speak('תֵּבַת אוֹצָר!');clearTimeout(chT);chT=setTimeout(openChest,4200)};
function openChest(){if(ch.className!=='on')return;clearTimeout(chT);ch.className='on open';earn(5);confetti();speak('חָמֵשׁ מַטְבְּעוֹת!');setTimeout(function(){ch.className=''},2900)}

function hub(){hubOpen=true;var g=[['gFishing','🎣'],['gFruit','🍎'],['gKatch','🎈'],['gTrain','🚂'],['gSent','🚃'],['gMemory','🧠'],['gPics','🖼️'],['gListen','👂']];
 var ww=stageWords(gate);if(gate>0)g.push(['gNikud','🎯']);if(window.SIDDUR&&SIDDUR.open())g.push(['sdList','📖']);if(micOK)g.push(['gRecord','🎙️']);
 g=g.filter(function(x){return(x[0]!=='gSent'||stageSentences(gate).length>1)&&(x[0]!=='gTrain'||ww.filter(function(w){return w.s.length>1}).length>1)&&(x[0]!=='gPics'||ww.filter(function(w){return w.pic}).length>2)});
 openPanel(panelHead('🎮')+'<div class="hub">'+g.map(function(x,i){return '<button data-act="'+x[0]+'" style="background:'+COL[i%6]+'">'+x[1]+'</button>'}).join('')+'</div>','menu');
 speak('בְּמָה נְשַׂחֵק?')}
function act(a,arg,b){
 if(a==='games'){hub();return true}
 if(a==='garden'){goPlace(0,21,Math.PI,'🌷','גַּן הָאוֹתִיּוֹת!');return true}
 if(a==='home'){if(window.BUILD)BUILD.enter('home');else home();return true}
 if(a==='hBuy'||a==='hThing'){homeAct(a,arg,b);return true}
 var starts={gFishing:function(){gather('fish')},gFruit:function(){gather('pick')},gKatch:katch,gTrain:train,gSent:sent,gMemory:memory,gPics:pics,gRecord:record,gListen:openListen,gNikud:openNikud};
 if(starts[a]){starts[a]();if(a==='gListen'||a==='gNikud')panelReturn='menu';return true}
 if(a==='gChest'){openChest();return true}
 if(!/^g[A-Z]/.test(a)||!st)return false;
 ({gSay:sayT,gCatch:function(){doCatch(arg,b)},gPiece:function(){piece(arg,b)},gFlip:function(){flip(+arg,b)},gPic:function(){pic(arg,b)},
  gRec:rec,gNext:function(){st.n++;$('gFb').textContent='';recShow()},gHelp:function(){helped(arg,b)},gTake:function(){take(arg,b)}}[a]||function(){})();return true}
/* יציאה מכל משחק עוצרת אותו */
var _cp=closePanel;closePanel=function(){st=null;hubOpen=false;wipe();_cp()};
var _sm=showMenu;showMenu=function(){st=null;hubOpen=false;wipe();_sm()};
return{fish:function(t){gather('fish',t)},fruit:function(t){gather('pick',t)},home:home,catch:katch,train:train,sent:sent,memory:memory,pics:pics,record:record,help:help,act:act,hub:hub,state:function(){return st}}})();
