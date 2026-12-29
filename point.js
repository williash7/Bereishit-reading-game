/* ===== צורת הנקודה לפני הכול: מכירים את הקמץ לבדו, ורק אחר כך קוֹמַץ אַלֶף =====
   בכל שלב שיש בו נקודה חדשה: מציירים אותה בנגיעות, שומעים את שמה, ומוצאים אותה בין צורות אחרות. */
window.POINT=(function(){
var KEY='bereishit.pt',seen={};try{seen=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){}
function save(){if(wiped)return;try{localStorage.setItem(KEY,JSON.stringify(seen))}catch(e){}}
var D=function(x,y){return '<circle cx="'+x+'" cy="'+y+'" r="12"/>'},B=function(x,w){return '<rect x="'+x+'" y="150" width="'+w+'" height="20" rx="7"/>'},ST=function(x){return '<rect x="'+x+'" y="160" width="20" height="46" rx="8"/>'};
/* חלקי הציור, לפי סדר הנגיעות */
var P={k:[B(54,92),ST(90)],p:[B(54,92)],e:[D(74,162),D(126,162)],s:[D(72,158),D(128,158),D(100,196)],v:[D(100,156),D(100,198)],i:[D(100,164)],u:[D(64,152),D(100,176),D(136,200)],
 o:[D(84,20)],w:[D(66,92)],hk:[D(140,156),D(140,198),B(40,76),ST(68)],hp:[D(140,156),D(140,198),B(40,76)],hs:[D(140,156),D(140,198),D(48,158),D(98,158),D(73,196)]};
var VOV='<path class="vv" d="M70 44 h46 q16 0 16 16 v116 q0 10 -10 10 h-6 q-10 0 -10 -10 V72 H76 q-12 0 -12 -12 q0 -16 6 -16z"/>',BOX='<rect class="bx" x="44" y="18" width="112" height="112" rx="20"/>';
function svg(p,n,c){var a=P[p]||[];return '<svg class="pt '+(c||'')+'" viewBox="0 0 200 220" aria-hidden="true">'+(p==='o'||p==='w'?VOV:BOX)+a.map(function(x,i){return '<g class="'+(n===undefined||i<n?'on':'')+(i===n?' nx':'')+'">'+x+'</g>'}).join('')+'</svg>'}
function name(p){return POINTS[p][pron==='chabad'?1:2]}
function mark(p){return p==='o'||p==='w'?POINTS[p][0]:'\u25cc'+POINTS[p][0]}
function need(){return STAGES[gate].p.filter(function(p){return!seen[p]})}
var S=null;
function open(then,list){S={L:(list||need()),i:0,n:0,then:then||null,run:Math.random()};if(!S.L.length)S.L=STAGES[gate].p.slice();if(!S.L.length){S=null;if(then)then();return}
 openPanel(panelHead('')+'<div id="ptBody"></div>','world');draw(true)}
function draw(first){S.k='draw';S.n=0;S.lock=false;paint();speak(first?'לוֹמְדִים נְקֻדָּה חֲדָשָׁה!':name(cur())+'!');coach('#ptBig','point')}
function cur(){return S.L[S.i]}
function paint(){$('ptBody').innerHTML='<div class="center"><button id="ptBig" data-act="ptTap" aria-label="'+name(cur())+'">'+svg(cur(),S.n)+'</button></div>'}
function tap(){if(!S||S.k!=='draw'||S.lock)return;var N=P[cur()].length;S.n++;chime([520+S.n*110]);paint();
 if(S.n>=N){S.lock=true;var r=S.run;$('ptBig').classList.add('done');chime([660,880,1175]);speak(name(cur())+'!',function(){setTimeout(function(){if(S&&S.run===r&&panelOpen){S.q=0;quiz()}},700)})}}
/* שלוש פעמים מוצאים את הצורה. בין האחרות: רק נקודות ואותיות שכבר נלמדו */
function quiz(){S.k='quiz';S.lock=false;S.bad=0;var t=cur(),o=stagePoints(gate).filter(function(p){return p!==t&&(seen[p]||STAGES[gate].p.indexOf(p)<0)}),ls=shuffle(stageLetters(gate));
 var a=shuffle(o).slice(0,3).map(function(p){return[p,svg(p)]});if(a.length<3)a.push(['',svg('')]);while(a.length<3&&ls.length)a.push(['','<span class="serif L">'+ls.pop()+'</span>']);
 a.push([t,svg(t)]);$('ptBody').innerHTML='<div class="ptQ">'+shuffle(a).map(function(x){return '<button data-act="ptPick" data-arg="'+x[0]+'" data-ok="'+(x[0]===t?1:0)+'">'+x[1]+'</button>'}).join('')+'</div><p class="feedback">'+[0,1,2].map(function(i){return i<S.q?'⭐':'☆'}).join('')+'</p>';ask()}
function ask(){speak((gender==='girl'?'מִצְאִי ':'מְצָא ')+name(cur())+'!')}
function pick(b){if(!S||S.k!=='quiz'||S.lock)return;
 if(b.dataset.ok!=='1'){b.classList.add('bad');setTimeout(function(){b.classList.remove('bad')},500);S.bad++;if(S.bad>1)document.querySelector('.ptQ [data-ok="1"]').classList.add('hint');ask();return}
 S.lock=true;S.q++;b.classList.add('good');chime([660,880,1100]);document.querySelector('#ptBody .feedback').textContent=[0,1,2].map(function(i){return i<S.q?'⭐':'☆'}).join('');
 var r=S.run;speak(name(cur())+'!',function(){setTimeout(function(){if(!S||S.run!==r||!panelOpen)return;if(S.q<3){quiz();return}
  seen[cur()]=1;save();if(++S.i<S.L.length){draw();return}
  var th=S.then;S=null;closePanel();confetti();if(MISSIONS[missionIdx]&&MISSIONS[missionIdx].key==='point')completeMission('point',4);if(th)setTimeout(th,350)},450)})}
var css=document.createElement('style');css.textContent='svg.pt{width:100%;height:100%;display:block}svg.pt .bx{fill:#fff;stroke:#b9c6d3;stroke-width:5;stroke-dasharray:13 11}svg.pt .vv{fill:#17324a}svg.pt g{fill:#dfe6ee;stroke:#a9b8c8;stroke-width:3;stroke-dasharray:6 5}svg.pt g.on{fill:#e4572e;stroke:none}svg.pt g.nx{fill:#ffe08a;stroke:#e39b00;animation:ptN .7s infinite alternate ease-in-out}@keyframes ptN{to{fill:#ffc93a;stroke-width:7}}'+
 '#ptBig{width:min(300px,62vw,52vh);aspect-ratio:10/11;background:linear-gradient(#fff,#fff0cf);border:4px solid #17324a;border-radius:34px;box-shadow:0 8px 0 #d9c9a8;padding:12px}#ptBig.done{animation:ptD .6s ease-in-out}@keyframes ptD{40%{transform:scale(1.09) rotate(-2deg)}70%{transform:scale(.98) rotate(1.5deg)}}'+
 '.ptQ{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;max-width:640px;margin:6px auto}.ptQ button{background:#fff;border:3px solid #17324a;border-radius:22px;box-shadow:0 6px 0 #d9c9a8;padding:8px;aspect-ratio:10/11;display:flex;align-items:center;justify-content:center;min-width:0}.ptQ .L{font-size:76px;line-height:1}.ptQ .good{background:#c9f0d2}.ptQ .bad{background:#ffd9d2}.ptQ .hint{animation:mkA .6s infinite alternate ease-in-out;border-color:#e39b00}@media(max-width:560px) and (orientation:portrait){.ptQ{grid-template-columns:1fr 1fr;max-width:360px}}';document.head.appendChild(css);
/* שום משחק ושום לוח לא נפתחים בשלב לפני שמכירים את צורת הנקודה שלו */
var k0=window.openKamatz;window.openKamatz=function(ret){if(renderer&&started&&need().length){open(function(){k0(ret)});return}k0(ret)};
if(window.GAMES){var a0=GAMES.act,R=/^(gFishing|gFruit|gKatch|gTrain|gSent|gMemory|gPics|gRecord|gListen|gNikud)$/;GAMES.act=function(a,arg,b){if(R.test(a)&&need().length){open(function(){a0(a,arg,b)});return true}return a0(a,arg,b)}}
return{open:open,need:need,mark:mark,svg:svg,name:name,act:function(a,b){if(a==='ptTap')tap();else if(a==='ptPick')pick(b);else return false;return true},state:function(){return S},seen:function(){return seen}}})();
