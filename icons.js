/* ===== אייקונים תלת־ממדיים מקוריים (נוצרו בבלנדר, tools/icons.py) במקום אימוג׳י ===== */
(function(){
var M={'👨‍👩‍👧':'parent','🏙️':'city','🗄️':'closet','🎙️':'mic','🖼️':'picture','🗺️':'map','🛋️':'sofa','🛏️':'bed','🍽️':'plate','☎️':'phone','🕊️':'dove','🕰️':'clock','☁️':'cloud','☀️':'sun','🌧️':'rain','🕯️':'candle','▶️':'play',
'🏠':'menu','🪙':'coin','⭐':'star','🚂':'train','👧':'girl','🧒':'boy','🚃':'wagon','🛒':'shop','🎮':'games','🏡':'home','🎣':'fish','🐟':'fish','🍎':'apple','🌷':'garden','🎒':'bag','👥':'friend','🔊':'voice','🎬':'story','👂':'ear','🎯':'target','🧠':'memory','📜':'scroll','🎈':'balloon','❓':'ask','🙋':'ask','🪣':'bucket','🧺':'basket','🏆':'cup','🚪':'door','🌿':'hadas','🌹':'rose','💐':'bouquet','🪟':'window','🪑':'chair','🍞':'chala','🪴':'plant','🫖':'kettle','🥛':'milk','🌴':'palm','📄':'page','🥄':'spoon','🌳':'tree','💛':'heart','🔥':'fire','🚢':'ark','🍇':'grapes','📖':'book','🚩':'flag','👕':'shirt','🔍':'search','🔒':'lock','👨':'abba','🛖':'roof','📕':'hagada','🪝':'hook','🥇':'gold','🪿':'goose','1️⃣':'echad','👨‍🍳':'chef','✋':'hand','🧵':'thread','🏺':'jug','🌾':'wheat','🐑':'lamb','🦌':'deer','⛺':'tent','🌙':'moon','🛞':'wheel','🍦':'icecream','🌊':'sea','🪆':'doll','🧈':'butter','🗼':'tower','🍌':'banana','🍋':'lemon','🫙':'pail'};
var keys=Object.keys(M).sort(function(a,b){return b.length-a.length}),re=new RegExp('('+keys.join('|')+')\uFE0F?','g');
window.ICONS=M;window.iconURL=function(e){var n=M[e]||M[e.replace('\uFE0F','')];return n?'assets/ic/'+n+'.webp':null};
var st=document.createElement('style');st.textContent='.emo{display:inline-block;width:1.3em;height:1.3em;vertical-align:-.3em;object-fit:contain;pointer-events:none;-webkit-user-drag:none}'+
'.menuGrid .ic .emo{width:1.75em;height:1.75em;vertical-align:middle}.menuGrid .ic{line-height:1!important}.menuGrid .ic.serif{font-size:0!important}.menuGrid .ic.serif:before{content:"";display:inline-block;width:56px;height:56px;background:center/contain no-repeat url(assets/ic/letter.webp)}.menuGrid [data-arg=map] .ic.serif:before{background-image:url(assets/ic/nikud.webp)}'+
'.choose .av{width:100%!important;height:auto!important;max-width:104px}.choose button{min-width:0}#homeBtn .emo{width:46px;height:46px}#parentBtn .emo{width:34px;height:34px;margin:-6px}.card>h2 .emo{width:1.9em;height:1.9em}.hub button .emo{width:1.55em;height:1.55em}.pick button .emo{width:1.5em;height:1.5em}.bigpic .emo{width:1.35em;height:1.35em}.th .emo{width:1.6em;height:1.6em}.keys span .emo{width:1.5em;height:1.5em}.mc .emo{width:1.7em;height:1.7em}.feedback .emo,.progress .emo{letter-spacing:0;margin:0 1px}.item .emoji .emo{width:1.5em;height:1.5em}#missionText .emo{width:1.5em;height:1.5em}#walkBtn .emo{width:1.7em;height:1.7em}.listen .emo{width:1.9em;height:1.9em;margin:-6px 0}.star0{opacity:.22;filter:grayscale(1)}@media(max-width:640px){.menuGrid .ic.serif:before{width:52px;height:52px}}';
document.head.appendChild(st);
function img(n,cls){var i=new Image();i.src='assets/ic/'+n+'.webp';i.className='emo'+(cls?' '+cls:'');i.alt='';i.draggable=false;return i}
var rs=new RegExp(re.source+'|☆','g');
function walk(n){if(n.nodeType===3){var t=n.nodeValue;rs.lastIndex=0;if(!rs.test(t))return;var p=n.parentNode;if(!p||/^(SCRIPT|STYLE|OPTION|TEXTAREA|TITLE)$/.test(p.nodeName))return;
  var f=document.createDocumentFragment(),l=0,m;rs.lastIndex=0;while(m=rs.exec(t)){if(m.index>l)f.appendChild(document.createTextNode(t.slice(l,m.index)));f.appendChild(m[0]==='☆'?img('star','star0'):img(M[m[1]]));l=rs.lastIndex}
  if(l<t.length)f.appendChild(document.createTextNode(t.slice(l)));p.replaceChild(f,n)}
 else if(n.nodeType===1&&!/^(SCRIPT|STYLE|SELECT|CANVAS|svg|VIDEO)$/.test(n.nodeName)){for(var c=n.firstChild;c;){var x=c.nextSibling;walk(c);c=x}}}
walk(document.body);
new MutationObserver(function(r){r.forEach(function(q){if(q.type==='characterData')walk(q.target);else q.addedNodes.forEach(function(n){if(n.parentNode)walk(n)})})}).observe(document.body,{childList:true,subtree:true,characterData:true});
/* דמויות החבר */
window.avatarSVG=function(k,s){return '<img class="emo av" src="assets/ic/'+(k==='girl'?'girl':k==='alef'?'alef':'boy')+'.webp" alt="" style="width:'+(s||96)+'px;height:'+(s||96)+'px">'};
document.querySelectorAll('[data-avatar]').forEach(function(e){e.innerHTML=avatarSVG(e.dataset.avatar,104)});
if(typeof updateMenu==='function')updateMenu();
/* ציור אייקון על קנבס של שלט בעולם */
window.drawIcon=function(cv,e,x,y,w,tex){var u=iconURL(e);if(!u)return false;var i=new Image();i.onload=function(){cv.getContext('2d').drawImage(i,x,y,w,w);tex.needsUpdate=true};i.src=u;return true};
})();
