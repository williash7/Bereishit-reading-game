/* ===== שוק עיר מצוות: רחוב חנויות, קונים, מתלבשים מול הראי, והפתעה אחת בכל יום =====
   הרעיון והרשימה: מיוז (content/design/market-and-surprises.md, content/shop/market.json) */
window.MARKET=(function(){
if(!window.THREE||!renderer||!window.MD||!window.BUILD||!BUILD.shot)return{open:function(r){openShop(r)},exit:function(){},act:function(){return false},dressMe:function(g){return g},state:function(){return{}}};
var KEY='bereishit.market',S={own:{},wear:{},day:''};
try{var o=JSON.parse(localStorage.getItem(KEY)||'null');if(o)for(var k in o)S[k]=o[k]}catch(e){}
function save(){if(wiped)return;try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
/* הבגדים: id, מקום, שם, מחיר (0 = שלו מההתחלה), דגמים */
/* כל פריט שייך לאות ונפתח כשלומדים אותה (רשימת אשר ומיוז: content/shop/clothing-by-letter.json).
   id, מקום, שם, מחיר, אות, למי (b בן, g בת, ריק = שניהם) */
var ALLW=[['h_black','hat','כִּפָּה',0,'','b'],['h_bow','hat','סֶרֶט',0,'','g'],['blue','body','חֻלְצָה',0,'','b'],['pink','body','שִׂמְלָה',0,'','g'],['dress','shoe','נַעֲלַיִם',0,'',''],
['avnet','waist','אַבְנֵט',5,'א',''],['i_purse','hand','אַרְנָק',5,'א',''],['green','body','בֶּגֶד',6,'ב','b'],['purple','body','בֶּגֶד',6,'ב','g'],['i_bottle','hand','בַּקְבּוּק',4,'ב',''],
['s_sock','sock','גַּרְבַּיִם',3,'ג',''],['robe','body','גְּלִימָה',12,'ג',''],['dubon','body','דֻּבּוֹן',11,'ד',''],['i_hadas','hand','הֲדַס',4,'ה',''],['vest','body','וֶסְט',8,'ו',''],['jacket','body','זַ׳קֶט',10,'ז',''],
['belt','waist','חֲגוֹרָה',5,'ח',''],['white','body','חֻלְצָה',7,'ח','b'],['blouse','body','חֻלְצָה',7,'ח','g'],['suit','body','חֲלִיפָה',15,'ח',''],['o_talit','over','טַלִּית קָטָן',8,'ט','b'],['x_bag','back','יַלְקוּט',9,'י',''],
['h_crown','hat','כֶּתֶר',20,'כ',''],['h_navy','hat','כִּפָּה',5,'כ','b'],['h_color','hat','כִּפָּה',6,'כ','b'],['h_alef','hat','כִּפָּה',8,'כ','b'],['h_kasket','hat','כּוֹבַע',10,'כ','b'],['lvush','body','לְבוּשׁ',12,'ל','b'],['shabbat','body','לְבוּשׁ',12,'ל','g'],['i_lulav','hand','לוּלָב',6,'ל',''],
['boot','shoe','מַגָּפַיִם',8,'מ',''],['coat','body','מְעִיל',12,'מ',''],['i_umb','hand','מִטְרִיָּה',9,'מ',''],['x_glass','face','מִשְׁקָפַיִם',6,'מ',''],['i_stick','hand','מַקֵּל',5,'מ',''],['i_compass','hand','מַצְפֵּן',7,'מ',''],['i_bino','hand','מִשְׁקֶפֶת',8,'מ',''],
['run','shoe','נַעֲלַיִם',7,'נ',''],['n_sudar','neck','סוּדָר',6,'ס','g'],['stripe','body','סְוֶדֶר',9,'ס','b'],['h_bow2','hat','סֶרֶט',5,'ס','g'],['i_book','hand','סֵפֶר',6,'ס',''],['sandal','shoe','סַנְדָּלִים',6,'ס',''],['n_tie','neck','עֲנִיבָה',6,'ע','b'],
['pj','body','פִּיגָ׳מָה',7,'פ',''],['i_torch','hand','פָּנָס',7,'פ',''],['n_scarf','neck','צָעִיף',5,'צ',''],['croc','shoe','קְרוֹקְסִים',6,'ק',''],['h_keshet','hat','קֶשֶׁת',6,'ק','g'],
['zip','body','רוֹכְסָן',9,'ר',''],['i_raash','hand','רַעֲשָׁן',5,'ר',''],['sky','body','שִׂמְלָה',10,'שׂ','g'],['r_watch','wrist','שָׁעוֹן',8,'שׁ',''],['n_chain','neck','שַׁרְשֶׁרֶת',7,'שׁ','g'],['h_wreath','hat','זֵר',8,'ז','g'],['i_tote','hand','תִּיק',6,'ת','']];
var SLOTS=['hat','body','shoe','face','back','neck','waist','over','sock','wrist','hand'];
function isG(){return gender==='girl'}
function wears(){var g=isG()?'g':'b';return ALLW.filter(function(x){return !x[5]||x[5]===g})}
function opened(d){return !d[4]||mineW(d[0])||stageLetters(gatesOpen-1).some(function(l){return l.charAt(0)===d[4].charAt(0)})}
/* לא מבקשים לקרוא ניקוד שטרם נלמד: עד אז תמונה, אות ראשונה ושמיעה */
function canRead(w){return w.split(' ').every(function(q){return allowedWord(q,gatesOpen-1)})}
function look(){var L={};SLOTS.forEach(function(s){L[s]=worn(s)});return L}
function wdef(id){return wears().filter(function(x){return x[0]===id})[0]}
function wkey(id){return(isG()?'g:':'b:')+id}
function mineW(id){var d=wdef(id);return !!d&&(!d[3]||!!S.own[wkey(id)])}
function worn(slot){var w=S.wear[isG()?'g':'b']||{},id=w[slot];if(id===undefined||(id&&!wdef(id)))id={hat:isG()?'h_bow':'h_black',body:isG()?'pink':'blue',shoe:'dress'}[slot]||'';return id}
function setWorn(slot,id){var g=isG()?'g':'b';(S.wear[g]=S.wear[g]||{})[slot]=id;save()}
function wmesh(id){var d=wdef(id);return d[1]==='body'?(isG()?'w_gb_':'w_bb_')+id:d[1]==='shoe'?(isG()?'w_gl_':'w_bl_')+id:d[1]==='waist'?(isG()?'w_g_':'w_b_')+id:'w_'+id}
/* מלבישים את הילד: ראש, גוף, ידיים, רגליים וכובע — כל חלק בנפרד. מתחת לכתר תמיד יש כיפה */
var wearOn=false,mine=[];
function put(g,n){var m=MD.G[n]&&MD.mesh(n);if(m){m.userData.wear=1;g.add(m)}}
function dress(g,L){if(!wearOn||!g||!g.userData.legL)return g;var u=g.userData,G=isG(),s=G?'g':'b';u.dressed=1;L=L||look();u.hold=0;
 [g,u.armL,u.armR,u.legL,u.legR].forEach(function(q){q.children.slice().forEach(function(c){if(c.isMesh||c.userData.wear)q.remove(c)})});
 put(g,'w_'+s+'head');put(g,'w_'+s+'b_'+L.body);if(L.hat)put(g,'w_'+L.hat);if(!G&&L.hat==='h_crown')put(g,'w_h_black');if(L.face)put(g,'w_'+L.face);if(L.back)put(g,'w_'+L.back);if(L.neck)put(g,'w_'+L.neck);if(L.over)put(g,'w_'+L.over);if(L.waist)put(g,'w_'+s+'_'+L.waist);
 [u.armL,u.armR].forEach(function(a){put(a,'w_'+s+'a_'+L.body)});[u.legL,u.legR].forEach(function(a){put(a,'w_'+s+'l_'+L.shoe);if(L.sock)put(a,'w_'+L.sock)});if(L.wrist)put(u.armL,'w_'+L.wrist);
 if(L.hand){var h=new THREE.Group();h.userData.wear=1;h.position.set(0,-1.02,.08);h.rotation.x=.6;put(h,'w_'+L.hand);u.armR.add(h);u.hold=1;u.armR.rotation.x=-.6}
 u.armL.position.set(-.58,1.98,0);u.armR.position.set(.58,1.98,0);u.armL.rotation.z=-.16;u.armR.rotation.z=.16;return g}
function dressMe(g){if(!g)return g;mine=mine.filter(function(q){return q.parent});if(mine.indexOf(g)<0)mine.push(g);return dress(g)}
function redress(){mine.forEach(function(g){dress(g)});if(player)dress(player)}
function wearLoad(){MD.load('assets/wear.dat').then(function(){wearOn=true;redress();setTimeout(function(){need(function(){scene.children.forEach(function(g){if(g.userData.what==='cave'&&!g.children.length)g.add(MD.mesh('k_cave'))})})},window.FAST?0:3000)}).catch(function(){})}
if(window.modelsReady)wearLoad();else{var om=window.onModels;window.onModels=function(){if(om)om();wearLoad()}}

/* ---------- החנויות ---------- */
var SHOPS=[{id:'clothes',m:'k_sclothes',n:'בְּגָדִים',c:'#5aaef5'},
{id:'toys',m:'k_stoys',n:'צַעֲצוּעִים',c:'#ff7fa6',g:['raash','kadur','blocks','balloon','svivon','kite','doll','toytrain']},
{id:'bake',m:'k_sbake',n:'מַאֲפִיָּה',c:'#f0a24e',g:['bread','chala','cookies','cake','honey','candles','kmilk','keggs','kapple','kgezer','kfish','ksoup','ksalt']},
{id:'gift',m:'k_sgift',n:'הַפְתָּעָה',c:'#9b7bef'},
{id:'furn',m:'k_sfurn',n:'רָהִיטִים',c:'#e2574c',g:['chair','table','bed','closet','sofa','shelf','rug','lampf','window','curtn','mirror','picture','clock','plant','etree','gstar']},
{id:'kitch',m:'k_skitch',n:'כְּלֵי מִטְבָּח',c:'#4b8be8',g:['kcount','ksink','stove','fridge','kpot','kpan','kbowl','plate','cup','kettle','kspoon','kjug','ktrash','ktowel','kapron']},
{id:'books',m:'k_sbooks',n:'סְפָרִים',c:'#3558a8',g:['sipur','sidurb','chumashb','tehilim']},
{id:'hag',m:'k_shag',k:.78,n:'חַגִּים',c:'#4f8fd8',g:['chnk','megil','misl','shofarf','etrogf','lulavf']},
{id:'music',m:'k_smusic',n:'כְּלֵי נְגִינָה',c:'#e2574c',g:['drum','flute','guitar','violin']},
{id:'garden',m:'k_sgarden',n:'גִּנָּה',c:'#3fae5a'}];
var GAP=10.5,mode=null,MS=null,cam=new THREE.PerspectiveCamera(38,1,.1,300),run=0,T0=0,T=0,ret='menu',done=null,bought=false,foc=0,fx=0,shop=null,shops=[],me=null,keep=null,goods=[],sel=null,walkX=null,dolly=0,dollyT=0,tryL=null,spin=0,jump=0,busy=false,loaded=0,flags=[],tab='hat';
var css=document.createElement('style');css.textContent=
'#mkt{position:fixed;inset:0;z-index:58;display:none;touch-action:none;user-select:none;-webkit-user-select:none;direction:rtl;--u:max(64px,min(15vw,8.4vh));--c:min(22vw,14vh)}#mkt.on{display:block}#mkt button{min-height:0}'+
'#mkt .bt{position:absolute;top:max(10px,env(safe-area-inset-top,0px));left:12px;right:12px;display:flex;justify-content:space-between;align-items:center;pointer-events:none}#mkt .bt>*{pointer-events:auto}#mkt .bt button{width:var(--u);height:var(--u);border-radius:22px;border:3px solid #17324a;background:#ffd75e;box-shadow:0 5px 0 #17324a;font-size:calc(var(--u)*.56);line-height:1;padding:0}#mkt .bt .pill{font-size:calc(var(--u)*.31);padding:.45em .9em;pointer-events:none}#mkt .coin2{animation:mkC .5s}@keyframes mkC{40%{transform:scale(1.35)}}'+
'#mkt .ar{position:absolute;top:50%;width:calc(var(--u)*1.05);height:calc(var(--u)*1.05);border-radius:50%;border:4px solid #17324a;background:#fff8e2;box-shadow:0 6px 0 #17324a;padding:0;animation:mkA 1.1s infinite alternate ease-in-out}#mkt .ar:before{content:"";position:absolute;inset:0;margin:auto;width:0;height:0;border:solid transparent;border-width:calc(var(--u)*.23) calc(var(--u)*.32)}#mkt .ar.r{right:10px}#mkt .ar.l{left:10px}#mkt .ar.r:before{border-right-width:0;border-left-color:#e2574c}#mkt .ar.l:before{border-left-width:0;border-right-color:#e2574c}@keyframes mkA{to{transform:scale(1.1)}}'+
'#mkt .go{position:absolute;left:50%;bottom:max(26px,4vh);transform:translateX(-50%);border:4px solid #17324a;border-radius:999px;background:#2e9e5b;color:#fff;font:700 min(9vw,5.6vh)/1.5 "Frank Ruhl Libre","Heebo",serif;padding:.15em 1.1em .3em;box-shadow:0 7px 0 #17324a;animation:mkB .9s infinite alternate ease-in-out}@keyframes mkB{to{transform:translateX(-50%) translateY(-7px)}}'+
'#mkt .buyc{position:absolute;left:50%;bottom:max(20px,3vh);transform:translateX(-50%);width:min(94vw,560px);display:none;flex-direction:column;align-items:center;gap:10px;background:linear-gradient(#fffdf4,#ffeec6);border:4px solid #17324a;border-radius:30px;padding:10px 14px 16px;box-shadow:0 8px 0 #17324a;animation:mkU .35s cubic-bezier(.2,1.5,.5,1)}#mkt .buyc.on{display:flex}@keyframes mkU{from{translate:0 120%}}#mkt .buyc b{font:700 min(15vw,8.4vh)/1.35 "Frank Ruhl Libre","Heebo",serif;color:#17324a}#mkt .buyc div{display:flex;gap:12px;width:100%}#mkt .buyc button{flex:1;border:3px solid #17324a;border-radius:20px;background:#2e9e5b;color:#fff;font-weight:900;font-size:min(8vw,4.4vh);padding:10px;box-shadow:0 5px 0 #17324a}#mkt .buyc .x{flex:0 0 22%;background:#e2574c}#mkt .buyc button.no{animation:sh .4s}#mkt .buyc button[disabled]{background:#b9c6d0}'+
'#mkt .tray{position:absolute;left:0;right:0;bottom:0;padding:10px 10px calc(10px + env(safe-area-inset-bottom,0px));background:linear-gradient(#d99a52,#b9783a);border-top:4px solid #8a5a33;box-shadow:inset 0 4px 0 #f0bd7c;display:flex;gap:10px;overflow-x:auto;touch-action:pan-x;scrollbar-width:none}#mkt .tray::-webkit-scrollbar{display:none}#mkt .tray button,#mkt .tabs button{position:relative;flex:0 0 auto;width:var(--c);height:calc(var(--c)*1.14);border:3px solid #17324a;border-radius:18px;background:linear-gradient(#fffdf4,#ffeec6);padding:0;box-shadow:0 4px 0 #17324a66}#mkt .tray canvas{position:absolute;left:6%;top:5%;width:88%;height:74%;object-fit:contain;pointer-events:none}#mkt .tray small{position:absolute;left:0;right:0;bottom:3px;font-weight:900;font-size:calc(var(--c)*.18);line-height:1.1;color:#8a5a00}#mkt .tray b{position:absolute;right:-3px;top:-3px;min-width:calc(var(--c)*.34);height:calc(var(--c)*.36);border-radius:0 15px 0 12px;background:#ffd75e;font:700 calc(var(--c)*.27)/1.25 "Frank Ruhl Libre","Heebo",serif;color:#17324a}#mkt .tray .lk{filter:grayscale(.85);opacity:.6}#mkt .tray .no{animation:sh .4s}#mkt .tray .w{border-color:#2e9e5b;outline:5px solid #8be0a8;background:#e9ffe9}'+
'#mkt .tabs{position:absolute;right:10px;top:calc(var(--u) + 34px);display:flex;flex-direction:column;gap:10px}#mkt .tabs button{width:calc(var(--u)*1.02);height:calc(var(--u)*1.02);border-radius:20px}#mkt .tabs .s{background:#ffd75e;transform:translateX(-7px)}#mkt .tabs canvas{width:90%;height:90%;object-fit:contain;display:block;margin:auto}@media(min-aspect-ratio:1/1){#mkt .tabs{flex-direction:row;top:auto;bottom:calc(var(--c)*1.14 + 34px)}#mkt .tabs .s{transform:translateY(-6px)}#mkt .buyc{left:auto;right:12px;transform:none;width:min(44vw,460px)}#mkt .buyc.dr{bottom:calc(var(--c)*1.14 + 34px);right:auto;left:12px;width:auto!important;min-width:0!important;max-width:250px}}#mkt .buyc.dr{bottom:calc(var(--c)*1.14 + 34px)}#mkt .buyc.dr b{font-size:min(10vw,5.6vh);line-height:1.2;background:#fffdf4;border:4px solid #17324a;border-radius:18px;padding:0 .7em .1em}#mkt .buyc.dr{background:none;border:0;box-shadow:none;width:auto;min-width:46vw}'+
'#mkt .sp{position:absolute;pointer-events:none;width:44px;height:44px;margin:-22px;animation:tsp 1s ease-out forwards}';document.head.appendChild(css);
var box=document.createElement('div');box.id='mkt';document.body.appendChild(box);
function $q(s){return box.querySelector(s)}
function ns(n){return n.split(' ').map(wordSay).join(' ')}
function buzz(b){if(b){b.classList.remove('no');void b.offsetWidth;b.classList.add('no')}chime([240,200])}
function need(f){if(loaded===2){f();return}MD.load('assets/market.dat').then(function(){loaded=2;f()}).catch(function(e){try{console.error('market',e&&e.stack||e)}catch(_){}exit(1)})}
function light(sc,bg,far){sc.background=new THREE.Color(bg);sc.environment=scene.environment;sc.environmentIntensity=.55;sc.add(new THREE.HemisphereLight(0xffffff,0xd8c8a8,1.15));var l=new THREE.DirectionalLight(0xfff2da,2.1);l.position.set(8,18,16);l.castShadow=true;l.shadow.mapSize.set(LOWEND?512:1024,LOWEND?512:1024);var c=l.shadow.camera,w=far||9;c.left=-w;c.right=w;c.top=w;c.bottom=-w;c.near=1;c.far=60;l.shadow.normalBias=.05;sc.add(l,l.target);sc.userData.sun=l}
function kid(){var g=makeChild(gender,isG()?0xe2578c:0x2e7fc2,0x2b3a67);scene.remove(g);MS.add(g);dressMe(g);return g}
function npc(k,c){var g=makeChild(k,c,0x5a3a1e);scene.remove(g);MS.add(g);return g}
function sign(t,w,h,col){var cv=document.createElement('canvas');cv.width=512;cv.height=Math.round(512*h/w);var x=cv.getContext('2d'),H=cv.height;x.fillStyle=col||'#fffdf4';x.beginPath();x.roundRect?x.roundRect(6,6,500,H-12,40):x.rect(6,6,500,H-12);x.fill();x.lineWidth=12;x.strokeStyle='#17324a';x.stroke();x.fillStyle=col?'#fff':'#17324a';x.textAlign='center';x.textBaseline='middle';
 function p(){var s=H*.62;x.font='700 '+s+'px "Frank Ruhl Libre","Heebo",serif';var m=x.measureText(t).width;if(m>440){s*=440/m;x.font='700 '+s+'px "Frank Ruhl Libre","Heebo",serif'}x.fillText(t,256,H*.53)}p();var tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;return new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:tx,transparent:true,toneMapped:false,side:THREE.DoubleSide}))}
/* מתחילים */
function show(m){hide();mode=m;window.tripOn=true;document.body.classList.add('trip');menuOpen=false;panelOpen=true;['ov-menu','ov-panel','ov-parent','ov-friend'].forEach(function(i){$(i).classList.remove('on')});document.body.classList.remove('fresh');try{$('vLoop').pause()}catch(e){}
 run++;MS=new THREE.Scene();box.className='on m-'+m;sel=null;goods=[];shops=[];flags=[];me=keep=null;walkX=null;dolly=dollyT=0;spin=jump=0;busy=false;tryL=null;T0=performance.now();var r=run;requestAnimationFrame(function(){loop(r)})}
function hide(){if(!mode)return;mode=null;run++;if(MS)MS.traverse(function(o){if(o.isMesh&&o.material&&o.material!==MD.M&&o.material.map&&o.material.map.dispose)o.material.map.dispose()});MS=null;window.tripOn=false;document.body.classList.remove('trip');panelOpen=false;box.className='';box.innerHTML=''}
function bar(x){return '<div class="bt"><button data-act="kBack" aria-label="חזרה">'+(mode==='street'?'🏠':'▶')+'</button><span class="pill">🪙 <span id="kCoins">'+coins+'</span></span><span style="width:var(--u)"></span></div>'+(x||'')}
function coinsUp(){var e=$('kCoins');if(e){e.textContent=coins;var p=e.parentNode;p.classList.remove('coin2');void p.offsetWidth;p.classList.add('coin2')}}
function open(r,cb){if(shabbatLocked(new Date())||restShown)return;ret=r==='menu'||menuOpen||!started?'menu':'world';if(cb!==undefined){done=cb;bought=false}BUILD.need(function(){need(function(){street(0)})})}
function street(at){show('street');light(MS,0xaee6f7,13);MS.fog=new THREE.Fog(0xc9eefb,34,90);box.innerHTML=bar('<button class="ar r" data-act="kMove" data-arg="1" aria-label="הלאה"></button><button class="ar l" data-act="kMove" data-arg="-1" aria-label="חזרה"></button><button class="go" data-act="kIn"></button>');
 var W=SHOPS.length*GAP+60,gr=new THREE.Mesh(new THREE.PlaneGeometry(W,120),new THREE.MeshStandardMaterial({color:0x6fce55,roughness:.9}));gr.rotation.x=-Math.PI/2;gr.receiveShadow=true;MS.add(gr);
 var rd=new THREE.Mesh(new THREE.PlaneGeometry(W,7),new THREE.MeshStandardMaterial({color:0xf0dcab,roughness:1}));rd.rotation.x=-Math.PI/2;rd.position.set(0,.03,7.2);rd.receiveShadow=true;MS.add(rd);
 var st=new THREE.InstancedMesh(new THREE.CylinderGeometry(.55,.6,.1,9),new THREE.MeshStandardMaterial({roughness:.7}),160),d=new THREE.Object3D(),c=new THREE.Color();for(var i=0;i<160;i++){d.position.set((Math.sin(i*12.9)*.5+.5)*W-W/2,.06,4.3+(Math.sin(i*78.2)*.5+.5)*5.8);d.scale.setScalar(.6+(i%5)*.12);d.updateMatrix();st.setMatrixAt(i,d.matrix);st.setColorAt(i,c.set([0xf4dfb0,0xe6cc97,0xfff0cd][i%3]))}MS.add(st);
 [[-1,18,-34,16],[1,24,-40,20],[0,-14,-46,24],[1,-42,-36,17],[0,48,-38,18]].forEach(function(h){var m=new THREE.Mesh(new THREE.SphereGeometry(h[3],24,16),new THREE.MeshStandardMaterial({color:h[0]?0x5fb85a:0x74c868,roughness:1}));m.position.set(h[1],-h[3]*.62,h[2]);MS.add(m)});
 SHOPS.forEach(function(s,i){var g=new THREE.Group(),x=sx(i);g.position.set(x,0,0);g.add(MD.mesh(s.m,s.k));MS.add(g);
  var b=new THREE.Group(),sg=sign(s.n,5.2,1.5,s.c);b.add(sg);var bx=new THREE.Box3().setFromObject(g);b.position.set(0,Math.min(bx.max.y+1.15,9.6),1.2);g.add(b);
  var k=npc(i%2?'girl':'boy',[0xff9d5c,0x9b6fe0,0x35b37e][i%3]);k.scale.setScalar(.8);k.position.set(x+(i%2?-3.6:3.6),0,3.5);k.rotation.y=i%2?.35:-.35;
  shops.push({s:s,g:g,b:b,k:k,x:x,t:i*.7});
  var t=MD.mesh(i%3===1?'pine':'tree');t.position.set(x+GAP/2,0,-4-(i%2)*2);t.scale.setScalar(1.15);MS.add(t);var l=MD.mesh('lamp');l.position.set(x+GAP/2,0,3.4);MS.add(l)});
 /* חוט דגלים מעל הרחוב */
 var fg=new THREE.BufferGeometry();fg.setAttribute('position',new THREE.BufferAttribute(new Float32Array([-.42,0,0,.42,0,0,0,-.95,0]),3));fg.computeVertexNormals();
 for(i=0;i<SHOPS.length*5;i++){var u=(i%5)/5,x=sx(0)+GAP/2-(i/5)*GAP,m=new THREE.Mesh(fg,new THREE.MeshStandardMaterial({color:[0xff5d7d,0xffc93a,0x4fa9f0,0x5cbb4c,0x9b7bef][i%5],side:THREE.DoubleSide,roughness:.6}));m.position.set(x,4.15-Math.sin(u*Math.PI)*.9+3.2,9.6);MS.add(m);flags.push(m)}
 me=kid();me.scale.setScalar(.92);foc=at;fx=sx(at);me.position.set(fx+3,0,7);me.rotation.y=-Math.PI/2;walkX=fx-2.5;focus();fit();chime([523,659,784]);if(!at)speak('הַשּׁוּק! לְאָן נִכָּנֵס?');else spk()}
function sx(i){return -(i)*GAP}
function focus(){$q('.go').textContent='▶';$q('.ar.r').style.display=foc>0?'':'none';$q('.ar.l').style.display=foc<SHOPS.length-1?'':'none';$q('.ar.r').dataset.arg=-1;$q('.ar.l').dataset.arg=1}
function spk(){speak(ns(SHOPS[foc].n)+'!')}
function move(d){var n=Math.max(0,Math.min(SHOPS.length-1,foc+d));if(n===foc)return;foc=n;walkX=sx(n)-2.5;focus();spk();sfx(500,700,0,.12,.05)}
function goIn(){if(busy)return;var s=SHOPS[foc];busy=true;dollyT=1;walkX=sx(foc);if(s.id==='gift'){setTimeout(function(){if(mode==='street')gift()},window.FAST?20:700);return}
 TR.run('door',function(){inside(s)},window.FAST?0:380)}
/* ---------- בתוך החנות ---------- */
function inside(s){if(s.id==='clothes'){dressing();return}if(s.id==='garden'){var r=ret;hide();if(r==='menu')openShop('menu');else{resumeWorld();openShop('world')}done=null;return}
 shop=s;show('shop');light(MS,new THREE.Color(s.c).lerp(new THREE.Color(0xffffff),.72).getHex());
 var land=innerWidth>innerHeight,cols=land?Math.min(6,Math.ceil(s.g.length/2)):Math.min(3,s.g.length),rows=Math.ceil(s.g.length/cols),cw=2.25,rh=2.75,w=cols*cw;
 var wall=new THREE.Mesh(new THREE.PlaneGeometry(60,40),new THREE.MeshStandardMaterial({map:stripes(s.c),roughness:.9}));wall.position.set(0,10,-1.2);wall.receiveShadow=true;MS.add(wall);
 var fl=new THREE.Mesh(new THREE.PlaneGeometry(60,20),new THREE.MeshStandardMaterial({color:0xd9a066,roughness:.6}));fl.rotation.x=-Math.PI/2;fl.position.z=8;fl.receiveShadow=true;MS.add(fl);
 s.g.forEach(function(id,i){var c=i%cols,r=Math.floor(i/cols),n=r===rows-1?s.g.length-r*cols:cols,x=((n-1)/2-c)*cw,y=1.0+(rows-1-r)*rh,df=BUILD.homeDef(id),m=BUILD.shot(id);if(!df||!m)return;
  var g=new THREE.Group(),bx=new THREE.Box3().setFromObject(m),sz=bx.getSize(new THREE.Vector3()),ct=bx.getCenter(new THREE.Vector3()),k=1.62/Math.max(sz.x,sz.y,sz.z*.8);m.scale.setScalar(k);m.position.set(-ct.x*k,-bx.min.y*k,-ct.z*k);g.add(m);g.position.set(x,y+.12,.2);MS.add(g);
  var tg=sign(canRead(df[2])?df[2]:df[2].match(/^.[\u05c1\u05c2]?/)[0],canRead(df[2])?1.75:.8,.62);tg.position.set(x,y-.4,1.02);MS.add(tg);goods.push({id:id,df:df,g:g,x:x,y:y+.12,h:sz.y*k,t:i,k:0,tg:tg})});
 for(var r=0;r<rows;r++){var sh=new THREE.Mesh(new THREE.BoxGeometry(w+.7,.22,1.9),new THREE.MeshStandardMaterial({color:0xb97b45,roughness:.55}));sh.position.set(0,.95+r*rh,.05);sh.castShadow=sh.receiveShadow=true;MS.add(sh)}
 [-1,1].forEach(function(q){var p=new THREE.Mesh(new THREE.BoxGeometry(.25,rows*rh+.6,1.9),new THREE.MeshStandardMaterial({color:0xa8703f,roughness:.55}));p.position.set(q*(w/2+.42),rows*rh/2+.3,.05);p.castShadow=true;MS.add(p)});
 var sg=sign(s.n,3.6,1.05,s.c);sg.position.set(0,rows*rh+1.15,.6);MS.add(sg);
 keep=npc(SHOPS.indexOf(s)%2?'girl':'boy',0x35b37e);keep.scale.setScalar(.72);keep.position.set(land?w/2+2.4:-w/2+.5,0,land?1:3.4);keep.rotation.y=land?-.4:.4;me=kid();me.scale.setScalar(.7);me.position.set(land?-w/2-2.4:w/2-.5,0,land?1.4:3.4);me.rotation.y=land?.5:2.6;
 MS.userData.v=land?{w:w/2+4,y0:-.2,y1:rows*rh+3}:{w:w/2+.55,y0:-1.9,y1:rows*rh+1.9};box.innerHTML=bar('<div class="buyc"><b></b><div><button class="x" data-act="kNo" aria-label="לא">✕</button><button class="y" data-act="kBuy"></button></div></div><button class="go hm" data-act="kHome" style="display:none">🏡</button>');fit();speak('שָׁלוֹם! מָה תִּקְנוּ?')}
function stripes(c){var cv=document.createElement('canvas');cv.width=256;cv.height=8;var x=cv.getContext('2d'),a=new THREE.Color(c).lerp(new THREE.Color(0xffffff),.62),b=new THREE.Color(c).lerp(new THREE.Color(0xffffff),.74);x.fillStyle='#'+a.getHexString();x.fillRect(0,0,128,8);x.fillStyle='#'+b.getHexString();x.fillRect(128,0,128,8);var t=new THREE.CanvasTexture(cv);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=THREE.RepeatWrapping;t.repeat.set(22,1);return t}
function pick(it){if(busy)return;sel=it;var c=$q('.buyc'),pr=it.df[3];var cr=canRead(it.df[2]);c.querySelector('b').textContent=cr?it.df[2]:it.df[2].charAt(0);c.querySelector('.y').innerHTML='🪙 '+pr;c.classList.toggle('poor',coins<pr);c.classList.remove('on');void c.offsetWidth;c.classList.add('on');$q('.hm').style.display='none';chime([523,784]);speak(cr?'קִרְאוּ מָה כָּתוּב, וּקְנוּ!':ns(it.df[2])+'!')}
function unpick(){sel=null;var c=$q('.buyc');if(c)c.classList.remove('on')}
function buyIt(b){if(mode==='dress'){buyWear(b);return}if(!sel||busy)return;var it=sel,pr=it.df[3];if(coins<pr){buzz(b);speak('עוֹד קְצָת מַטְבְּעוֹת! בּוֹאוּ נְשַׂחֵק!');return}
 busy=true;setCoins(coins-pr);coinsUp();BUILD.addInv(it.id);BUILD.paid(it.id);bought=true;if(window.DAY)DAY.hit('buy');save();[880,1175,1568].forEach(function(f,i){sfx(f,f,i*.07,.12,.06)});jump=1;it.fly=.001;unpick();sparks(innerWidth/2,innerHeight*.5,'star',10);confetti();speak(ns(it.df[2])+'! '+['תִּתְחַדְּשׁוּ!','אֵיזֶה יֹפִי!','תּוֹדָה רַבָּה!'][Math.floor(Math.random()*3)]);
 var r=run;setTimeout(function(){if(r!==run)return;busy=false;$q('.hm').style.display='block'},1100)}
function sparks(x,y,ic,n){for(var i=0;i<n;i++){var s=document.createElement('img'),a=i/n*6.283;s.className='sp';s.src='assets/ic/'+ic+'.webp';s.style.left=x+'px';s.style.top=y+'px';s.style.setProperty('--x',Math.cos(a)*(110+i%3*50)+'px');s.style.setProperty('--y',Math.sin(a)*(110+i%3*50)+'px');box.appendChild(s);setTimeout(function(q){q.remove()},1000,s)}}
/* ---------- מול הראי ---------- */
var TABS=[['body','בְּגָדִים'],['hat','כּוֹבָעִים'],['shoe','נַעֲלַיִם'],['x','עוֹד'],['hand','בַּיָּד']],XS=['face','back','neck','waist','over','wrist'];
function dressing(){show('dress');light(MS,0xffe9f1);tab='body';var wall=new THREE.Mesh(new THREE.PlaneGeometry(60,40),new THREE.MeshStandardMaterial({map:stripes('#ff9dbb'),roughness:.9}));wall.position.set(0,10,-3);wall.receiveShadow=true;MS.add(wall);
 var fl=new THREE.Mesh(new THREE.PlaneGeometry(60,24),new THREE.MeshStandardMaterial({color:0xd9a066,roughness:.6}));fl.rotation.x=-Math.PI/2;fl.position.z=8;fl.receiveShadow=true;MS.add(fl);
 var gold=new THREE.MeshStandardMaterial({color:0xf2b705,roughness:.35}),mr=new THREE.Mesh(new THREE.CircleGeometry(2.55,48),new THREE.MeshStandardMaterial({color:0xd9f1fb,roughness:.12,metalness:.35}));mr.scale.y=1.25;mr.position.set(0,2.9,-2.4);MS.add(mr);var fr=new THREE.Mesh(new THREE.TorusGeometry(2.6,.2,14,60),gold);fr.scale.y=1.25;fr.position.set(0,2.9,-2.4);fr.castShadow=true;MS.add(fr);
 for(var i=0;i<14;i++){var a=i/14*6.283,b=new THREE.Mesh(new THREE.SphereGeometry(.17,12,8),new THREE.MeshStandardMaterial({color:0xfff3c4,emissive:0xffd98a,emissiveIntensity:.9}));b.position.set(Math.cos(a)*2.62,2.9+Math.sin(a)*3.27,-2.12);MS.add(b)}
 [[1.5,.3,0xf6d7e2,.15],[1.62,.12,0xf2b705,.04]].forEach(function(q){var c=new THREE.Mesh(new THREE.CylinderGeometry(q[0],q[0]*1.03,q[1],44),new THREE.MeshStandardMaterial({color:q[2],roughness:.5}));c.position.y=q[3];c.receiveShadow=c.castShadow=true;MS.add(c)});
 me=kid();me.scale.setScalar(1.12);me.position.set(0,.36,0);me.rotation.y=0;MS.userData.v={w:2.5,y0:-.1,y1:5.3};
 box.innerHTML=bar('<div class="tabs"></div><div class="buyc dr"><b></b><div><button class="y" data-act="kBuy"></button></div></div><div class="tray"></div>');tabs();tray();fit();speak('מָה נִלְבַּשׁ הַיּוֹם?')}
function inTab(d){return tab==='x'?XS.indexOf(d[1])>-1:tab==='shoe'?d[1]==='shoe'||d[1]==='sock':d[1]===tab}
function tabs(){var t=$q('.tabs');t.innerHTML='';TABS.forEach(function(q){var b=document.createElement('button');b.dataset.act='kTab';b.dataset.arg=q[0];b.className=q[0]===tab?'s':'';b.setAttribute('aria-label',q[1]);var id=wears().filter(function(d){return q[0]==='x'?d[0]==='x_glass':q[0]==='hand'?d[0]==='i_umb':q[0]==='hat'?d[0]==='h_crown':d[1]===q[0]})[q[0]==='body'||q[0]==='shoe'?1:0],c=BUILD.pic(wmesh(id[0]));if(c)b.appendChild(c);t.appendChild(b)})}
function cur(slot){return tryL?tryL[slot]:worn(slot)}
function tray(){var t=$q('.tray'),sc=t.scrollLeft;t.innerHTML='';wears().filter(inTab).map(function(d,i){return[mineW(d[0])?0:opened(d)?1:2,i,d]}).sort(function(a,b){return a[0]-b[0]||a[1]-b[1]}).forEach(function(q){var d=q[2],b=document.createElement('button'),on=cur(d[1])===d[0];b.dataset.act='kWear';b.dataset.arg=d[0];b.className=(on?'w':'')+(q[0]===2?' lk':'');b.setAttribute('aria-label',d[2]);var c=BUILD.pic(wmesh(d[0]));if(c)b.appendChild(c);b.insertAdjacentHTML('beforeend',(d[4]?'<b>'+d[4]+'</b>':'')+'<small>'+(q[0]===2?'🔒':q[0]?'🪙 '+d[3]:'✓')+'</small>');t.appendChild(b)});t.scrollLeft=sc}
function wear(id){var d=wdef(id);if(!d||busy)return;if(!opened(d)){buzz(box.querySelector('[data-arg="'+id+'"]'));var lt=LETTERS.filter(function(l){return l[0].charAt(0)===d[4].charAt(0)})[0];speak(ns(d[2])+'! קֹדֶם נִלְמַד אֶת הָאוֹת '+letterSay(lt)+'!');return}
 var s=d[1],L=look(),off=['hat','body','shoe'].indexOf(s)<0&&cur(s)===id;
 L[s]=off?'':id;var c=$q('.buyc');if(off||mineW(id)){tryL=null;setWorn(s,off?'':id);c.classList.remove('on')}else{tryL=L;c.dataset.id=id;c.querySelector('b').textContent=canRead(d[2])?d[2]:d[2].charAt(0);c.querySelector('.y').innerHTML='🪙 '+d[3]+' ✓';c.classList.remove('on');void c.offsetWidth;c.classList.add('on')}
 spin=1;var r=run;setTimeout(function(){if(r===run&&me){dress(me,tryL||undefined);redressOthers();sparks(innerWidth/2,innerHeight*.42,'star',8)}},window.FAST?0:260);[523,659,880].forEach(function(f,i){sfx(f,f*1.3,i*.07,.12,.05)});var rd=tryL&&canRead(d[2])&&d[2].length>1;speak(rd?'קִרְאוּ מָה כָּתוּב, וּקְנוּ!':ns(d[2])+'!');tray()}
function redressOthers(){if(player)dress(player)}
function buyWear(b){var id=$q('.buyc').dataset.id,d=wdef(id);if(!d||!tryL)return;if(coins<d[3]){buzz(b);speak('עוֹד קְצָת מַטְבְּעוֹת! בּוֹאוּ נְשַׂחֵק!');return}setCoins(coins-d[3]);coinsUp();S.own[wkey(id)]=1;setWorn(d[1],id);tryL=null;bought=true;save();$q('.buyc').classList.remove('on');confetti();jump=1;chime([523,659,784,1046]);speak(ns(d[2])+'! תִּתְחַדְּשׁוּ!');redress();tray();sparks(innerWidth/2,innerHeight*.42,'star',12)}
/* ---------- הפתעה: פעם אחת בכל יום ---------- */
function today(){var d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()}
function prize(kd){var r=kd==='wear'?0:kd==='home'?.5:Math.random(),W=wears().filter(function(d){return !mineW(d[0])&&opened(d)});if(r<.4&&W.length){var d=W[Math.floor(Math.random()*W.length)];S.own[wkey(d[0])]=1;save();return{n:d[2],pic:wmesh(d[0]),wear:d}}
 if(kd==='wear')return null;var L=[];SHOPS.forEach(function(s){L=L.concat(s.g||[])});if(r<.85){var id=L[Math.floor(Math.random()*L.length)];BUILD.addInv(id);return{n:BUILD.homeDef(id)[2],pic:id,home:id}}setCoins(coins+12);return{n:'מַטְבְּעוֹת',ic:'coin'}}
/* הפרס קופץ לאמצע המסך. נוגעים וממשיכים */
function reveal(p,cb){var d=document.createElement('div');d.className='prize';d.innerHTML='<i></i><div></div><b>'+p.n+'</b>';var c=p.ic?null:BUILD.pic(p.pic,320);if(c)d.children[1].appendChild(c);else d.children[1].innerHTML='<img src="assets/ic/'+(p.ic||'star')+'.webp">';document.body.appendChild(d);confetti();TR.stars(18);chime([523,659,784,1046,1318]);sayNow(p.say?p.say+'!':ns(p.n)+'!');var t=Date.now(),end=false;
 function fin(){if(end)return;end=true;d.classList.add('out');setTimeout(function(){d.remove();cb&&cb()},window.FAST?0:350)}d.addEventListener('click',function(){if(Date.now()-t>(window.FAST?0:900))fin()});setTimeout(fin,window.FAST?300:5200)}
function gift(){var s=shops[foc];if(S.day===today()){speak('הַהַפְתָּעָה שֶׁל הַיּוֹם כְּבָר נִפְתְּחָה. מָחָר תְּחַכֶּה לָכֶם חֲדָשָׁה!');s.hop=1;dollyT=0;busy=false;walkX=sx(foc)-2.5;return}
 S.day=today();save();s.shake=1.5;for(var i=0;i<9;i++)sfx(300+i*70,360+i*80,i*.15,.1,.06);var r=run;setTimeout(function(){if(r!==run)return;var p=prize();s.hop=1;save();coinsUp();reveal(p,function(){if(r!==run)return;busy=false;dollyT=0;walkX=sx(foc)-2.5;redress()})},window.FAST?30:1500)}
/* ---------- מצלמה, מגע ולולאה ---------- */
function fit(){if(!mode||!MS)return;var w=innerWidth,h=innerHeight;cam.aspect=w/h;var t=Math.tan(cam.fov*Math.PI/360);
 if(mode==='street'){var a=cam.aspect,d=Math.max(20.5,4.7/(t*a)+4);MS.userData.d=d}else{var v=MS.userData.v,tr=$q('.tray'),th=tr?tr.offsetHeight/h:0,H=(v.y1-v.y0)/(1-th-.02),D=Math.max(H/2/t,v.w/(t*cam.aspect))+1;var cy=v.y1-H/2;cam.position.set(0,cy+(mode==='dress'?.5:.9),D);cam.lookAt(0,cy,0);cam.clearViewOffset&&cam.clearViewOffset()}cam.updateProjectionMatrix()}
addEventListener('resize',fit);
var rc=new THREE.Raycaster(),dn=null;
function ray(e){rc.setFromCamera(new THREE.Vector2(e.clientX/innerWidth*2-1,1-e.clientY/innerHeight*2),cam);return rc}
box.addEventListener('pointerdown',function(e){if(e.target!==box)return;dn={x:e.clientX,y:e.clientY,mv:0};try{box.setPointerCapture(e.pointerId)}catch(_){}});
box.addEventListener('pointermove',function(e){if(!dn)return;var dx=e.clientX-dn.x;if(Math.abs(dx)>12)dn.mv=1;if(mode==='dress'&&me&&dn.mv){me.rotation.y+=(e.clientX-(dn.lx||dn.x))*.012;dn.lx=e.clientX}if(mode==='street'&&!busy&&Math.abs(dx)>innerWidth*.16){move(dx>0?1:-1);dn=null}});
box.addEventListener('pointerup',function(e){var d=dn;dn=null;if(!d||d.mv||!mode)return;ray(e);
 if(mode==='street'){if(busy)return;var b=null;shops.forEach(function(s,i){[s.g,s.k].forEach(function(o){var h=rc.intersectObject(o,true)[0];if(h&&(!b||h.distance<b.d))b={d:h.distance,i:i,k:o===s.k}})});if(!b)return;if(b.i===foc&&!b.k)goIn();else if(b.i===foc){shops[foc].wave=1;speak('שָׁלוֹם! בּוֹאוּ, בּוֹאוּ!')}else move(b.i-foc)}
 else if(mode==='shop'){var g=null;goods.forEach(function(q){var h=rc.intersectObjects([q.g,q.tg],true)[0];if(h&&(!g||h.distance<g.d))g={d:h.distance,q:q}});if(g&&!g.q.fly)pick(g.q);else if(rc.intersectObject(keep,true)[0]){jump=1;speak('שָׁלוֹם!')}else unpick()}
 else if(rc.intersectObject(me,true)[0]){spin=1;chime([660,880])}});
box.addEventListener('pointercancel',function(){dn=null});
function swing(g,p,a){var u=g.userData;u.armL.rotation.x=Math.sin(p)*a;u.armR.rotation.x=u.hold?-.6:-Math.sin(p)*a;u.legL.rotation.x=-Math.sin(p)*a;u.legR.rotation.x=Math.sin(p)*a}
function loop(r){if(r!==run||!mode)return;requestAnimationFrame(function(){loop(r)});var n=performance.now(),dt=Math.min(.06,(n-T0)/1000);T0=n;T+=dt;
 try{
 if(jump>0)jump=Math.max(0,jump-dt*.7);var jy=Math.abs(Math.sin(jump*12))*.7*jump;
 if(mode==='street'){dolly+=(dollyT-dolly)*Math.min(1,dt*4);fx+=(sx(foc)-fx)*Math.min(1,dt*4.5);var d=MS.userData.d*(1-dolly*.55);cam.position.set(fx+Math.sin(T*.3)*.35*(1-dolly),5.4-dolly*2.6,d);cam.lookAt(fx,3.5-dolly*1.7,0);var su=MS.userData.sun;su.position.set(fx+8,18,16);su.target.position.set(fx,0,2);su.target.updateMatrixWorld();
  if(me&&walkX!==null){var dx=walkX-me.position.x,tz=dolly>.05?4.4:7,dz=tz-me.position.z,D=Math.hypot(dx,dz);if(D>.15){var v=Math.min(D,dt*(Math.abs(dx)>6?13:7));me.position.x+=dx/D*v;me.position.z+=dz/D*v;swing(me,T*11,.75);me.position.y=Math.abs(Math.sin(T*11))*.12;var ta=Math.atan2(dx,dz)-me.rotation.y;while(ta>Math.PI)ta-=6.2832;while(ta<-Math.PI)ta+=6.2832;me.rotation.y+=ta*Math.min(1,dt*10)}else{swing(me,0,0);me.position.y=Math.abs(Math.sin(T*2))*.04;var tb=(dolly>.05?Math.PI:.35)-me.rotation.y;me.rotation.y+=tb*Math.min(1,dt*4)}}
  shops.forEach(function(s,i){var u=s.k.userData,nr=i===foc;s.b.rotation.z=Math.sin(T*1.3+i)*.045;s.b.scale.setScalar(nr?1.04+Math.sin(T*4)*.04:.92);u.armR.rotation.z=nr?2.5+Math.sin(T*8)*.4:.16;u.armR.rotation.x=0;s.k.position.y=nr?Math.abs(Math.sin(T*4))*.16:0;
   var q=1+Math.sin(T*2+i*1.3)*.008;s.g.scale.set(q,2-q,q);s.g.rotation.z=0;if(s.shake>0){s.shake-=dt;s.g.rotation.z=Math.sin(s.shake*40)*.05*(1.6-s.shake);s.g.scale.y=1+Math.sin(s.shake*32)*.05}if(s.hop>0){s.hop=Math.max(0,s.hop-dt*1.1);s.g.position.y=Math.abs(Math.sin(s.hop*9.4))*1.3*s.hop}});
  flags.forEach(function(f,i){f.rotation.x=Math.sin(T*2.6+i*.8)*.35})}
 else if(mode==='shop'){goods.forEach(function(q){var on=sel===q;q.k+=((on?1:0)-q.k)*Math.min(1,dt*8);var c=cam.position,z=q.k,tx=0,ty=c.y-.9+(innerWidth<innerHeight?1.0:0),tz=c.z-10.5;
   if(q.fly){q.fly=Math.min(1,q.fly+dt*1.25);var e=q.fly,m=me.position;z=1;tx=tx+(m.x-tx)*e;ty=ty+(m.y+1.4-ty)*e+Math.sin(e*Math.PI)*1.6;tz=tz+(m.z-tz)*e;var sc=1-e*.85;q.g.scale.setScalar(sc);if(e>=1){q.fly=0;q.k=0;q.g.scale.setScalar(.01);q.back=1}}
   else if(q.back){q.back=0;q.gr=.01}else if(q.gr){q.gr=Math.min(1,q.gr+dt*2);q.g.scale.setScalar(q.gr);if(q.gr>=1)q.gr=0}else q.g.scale.setScalar(1+.25*q.k);
   q.g.position.set(q.x+(tx-q.x)*z,q.y+(ty-q.h*.5-q.y)*z+(on?0:Math.abs(Math.sin(T*1.6+q.t))*.05),.2+(tz-.2)*z);q.g.rotation.y=on?q.g.rotation.y+dt*1.5:Math.sin(T*.9+q.t)*.3});
  keep.position.y=Math.abs(Math.sin(T*2.2))*.05+jy;keep.userData.armR.rotation.z=2.4+Math.sin(T*7)*.35*(jump>0||T%6<2?1:.1);me.position.y=jy}
 else{var u=me.userData;if(spin>0){spin=Math.max(0,spin-dt*1.7);me.rotation.y=(1-spin)*(1-spin)*(3-2*(1-spin))*6.2832}else if(!dn)me.rotation.y+=(Math.sin(T*.7)*.28-Math.atan2(Math.sin(me.rotation.y),Math.cos(me.rotation.y)))*Math.min(1,dt*1.4);me.position.y=.36+jy+Math.sin((spin)*Math.PI)*.45;u.armL.rotation.z=-.2-Math.abs(Math.sin(T*1.8))*.1-(spin||jump?2:0);u.armR.rotation.z=.2+Math.abs(Math.sin(T*1.8))*.1+((spin||jump)&&!u.hold?2:0);var b=1+Math.sin(T*2.1)*.012;me.scale.set(1.12*b,1.12*(2-b),1.12*b)}
 renderer.render(MS,cam)}catch(err){console.error(err)}}
function back(){if(busy&&mode!=='street')return;if(mode==='street')TR.run('cur',function(){exit()});else{var i=mode==='shop'?SHOPS.indexOf(shop):0,q=from2;if(mode==='dress'){tryL=null;redress();if(q){from2=null;TR.run('door',function(){hide();q()});return}}TR.run('door',function(){street(i);if(!i)spk()})}}
var from2=null;
function exit(quiet){if(!mode)return;hide();if(quiet){done=null;return}var f=bought?done:null;done=null;if(ret==='menu'&&!f)showMenu();else{resumeWorld();if(f)f()}}
/* מהארון שבבית ישר אל הראי */
function closet(cb){BUILD.need(function(){need(function(){from2=cb;dressing()})})}
function act(a,arg,b){if(a==='market'){open(arg);return true}if(!/^k[A-Z]/.test(a)||!mode)return false;
 if(a==='kBack')back();else if(a==='kMove')move(+arg);else if(a==='kIn')goIn();else if(a==='kBuy')buyIt(b);else if(a==='kNo')unpick();else if(a==='kTab'){tab=arg;tabs();tray();sfx(600,800,0,.08,.05)}else if(a==='kWear')wear(arg);else if(a==='kHome'){hide();done&&bought&&(function(f){done=null;f()})(done);BUILD.enter('home')}return true}
return{open:open,exit:exit,act:act,dressMe:dressMe,closet:closet,prize:prize,reveal:reveal,today:today,redress:redress,bought:function(){bought=true},state:function(){return{mode:mode,S:S,foc:foc,goods:goods,shops:shops,sel:sel,busy:busy,tryL:tryL,wearOn:wearOn,cam:cam,me:me}},fresh:function(){return S.day!==today()}}})();
