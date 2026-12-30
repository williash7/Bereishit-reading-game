/* ===== העולם החי של עיר מצוות: כל דבר שנוגעים בו עושה משהו ומלמד לקרוא ===== */
(function(){
if(!window.THREE||!renderer||!scene)return;
var V=THREE.Vector3,dummy=new THREE.Object3D(),T=0;
/* --- ברק רך: השתקפות של שמיים ואדמה על כל החפצים --- */
try{var es=new THREE.Scene(),cv0=document.createElement('canvas');cv0.width=8;cv0.height=128;var g0=cv0.getContext('2d'),gr=g0.createLinearGradient(0,0,0,128);
 gr.addColorStop(0,'#ffffff');gr.addColorStop(.35,'#bfe9ff');gr.addColorStop(.52,'#fff3d6');gr.addColorStop(.6,'#a8dc84');gr.addColorStop(1,'#6fae5a');g0.fillStyle=gr;g0.fillRect(0,0,8,128);
 var et=new THREE.CanvasTexture(cv0);et.colorSpace=THREE.SRGBColorSpace;
 es.add(new THREE.Mesh(new THREE.SphereGeometry(40,24,16),new THREE.MeshBasicMaterial({map:et,side:THREE.BackSide})));
 var pm=new THREE.PMREMGenerator(renderer);scene.environment=pm.fromScene(es,.03).texture;scene.environmentIntensity=.55;pm.dispose()}catch(e){}
skyMesh.material.toneMapped=false;
function std(c,ro,o){var m=new THREE.MeshStandardMaterial({color:c,roughness:ro==null?.45:ro});for(var k in o||{})m[k]=o[k];return m}
function rnd(i){var x=Math.sin(i*127.1+3.7)*43758.5453;return x-Math.floor(x)}
function clear(x,z,p){return Math.abs(x)>4.6&&Math.abs(z)>4.6&&Math.hypot(x,z)>13&&Math.hypot(x,z)<42.5&&Math.hypot(x+22,z+31)>5.6&&Math.hypot(x-24,z+29)>2&&colliders.every(function(c){return Math.hypot(c.x-x,c.z-z)>c.r+(p||.4)})&&
 SHOP.every(function(c){return Math.hypot(c.x-x,c.z-z)>4.3})}
/* --- דשא ופרחי בר --- */
(function(){var N=900,m=new THREE.InstancedMesh(new THREE.ConeGeometry(.09,.62,4),std(0xffffff,.8),N),c=new THREE.Color(),n=0;
 for(var i=0;i<5000&&n<N;i++){var a=rnd(i)*6.283,d=13+Math.sqrt(rnd(i+.3))*46,x=Math.cos(a)*d,z=Math.sin(a)*d;
  if(Math.abs(d-45)<2.2||(d<43&&!clear(x,z)))continue;
  dummy.position.set(x,.24,z);dummy.rotation.set((rnd(i+.5)-.5)*.6,a,(rnd(i+.7)-.5)*.6);dummy.scale.setScalar(.7+rnd(i+.9)*.8);dummy.updateMatrix();m.setMatrixAt(n,dummy.matrix);
  m.setColorAt(n,c.set([0x6cc24f,0x8ad95f,0x57b14a][i%3]));n++}
 m.count=n;scene.add(m)})();
var petalG=new THREE.SphereGeometry(.17,7,5),coreG=new THREE.SphereGeometry(.13,7,5),stemG=new THREE.CylinderGeometry(.035,.045,1,6);
(function(){var N=130,p=new THREE.InstancedMesh(petalG,std(0xffffff,.5),N*5),c=new THREE.InstancedMesh(coreG,std(0xffd23f,.5),N),s=new THREE.InstancedMesh(stemG,std(0x4fae4a,.7),N),col=new THREE.Color(),n=0;
 for(var i=0;i<1500&&n<N;i++){var a=rnd(i+9)*6.283,d=13+rnd(i+9.4)*29,x=Math.cos(a)*d,z=Math.sin(a)*d;if(!clear(x,z,.8))continue;
  var h=.4+rnd(i)*.35;dummy.rotation.set(0,0,0);dummy.position.set(x,h/2,z);dummy.scale.set(1,h,1);dummy.updateMatrix();s.setMatrixAt(n,dummy.matrix);
  dummy.scale.setScalar(1);dummy.position.set(x,h+.05,z);dummy.updateMatrix();c.setMatrixAt(n,dummy.matrix);
  for(var k=0;k<5;k++){var b=k/5*6.283;dummy.position.set(x+Math.cos(b)*.19,h,z+Math.sin(b)*.19);dummy.scale.set(1,.55,1);dummy.updateMatrix();p.setMatrixAt(n*5+k,dummy.matrix);
   p.setColorAt(n*5+k,col.set([0xff7fa8,0xffffff,0xc79bf2,0xff9a62,0xfff07a][i%5]))}
  n++}
 p.count=n*5;c.count=s.count=n;scene.add(p,c,s)})();
/* --- אבני שביל ברחובות --- */
(function(){var m=new THREE.InstancedMesh(new THREE.CylinderGeometry(.5,.56,.1,9),std(0xffffff,.7),200),c=new THREE.Color(),n=0;
 for(var i=0;i<100;i++)[0,1].forEach(function(ax){var t=-42+i*.85;if(Math.abs(t)<11.4)return;var o=(rnd(i+ax*7)-.5)*5.4;
  dummy.position.set(ax?t:o,.03,ax?o:t);dummy.rotation.set(0,i,0);dummy.scale.set(.5+rnd(i+.2)*.5,1,.5+rnd(i+.6)*.4);dummy.updateMatrix();m.setMatrixAt(n,dummy.matrix);m.setColorAt(n++,c.set([0xf4dfb0,0xe6cc97,0xfff0cd][i%3]))});
 m.count=n;m.receiveShadow=true;scene.add(m)})();
/* --- מזרקה בכיכר --- */
var fountain=new THREE.Group(),drops,FN=90;fountain.position.set(0,0,-3);fountain.userData.what='fountain';scene.add(fountain);
(function(){cyl(2.6,2.8,.75,0xfff3da,0,.38,0,fountain,32);var w=cyl(2.3,2.3,.1,0x5cc8f2,0,.76,0,fountain,32);w.material=std(0x5cc8f2,.08);
 cyl(.32,.5,1.7,0xfff3da,0,1.3,0,fountain);cyl(1.15,.5,.35,0xfff3da,0,2.2,0,fountain,28);var w2=cyl(1,1,.08,0x5cc8f2,0,2.4,0,fountain,28);w2.material=w.material;sph(.26,0xf6c95c,0,2.6,0,fountain);
 var g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(FN*3),3));
 drops=new THREE.Points(g,new THREE.PointsMaterial({color:0xe6faff,size:.2,transparent:true,opacity:.9}));drops.frustumCulled=false;fountain.add(drops);collide(0,-3,3)})();
var gush=0;
function tickFountain(){var p=drops.geometry.attributes.position,up=5.2+gush*4;
 for(var i=0;i<FN;i++){var t=((T*.75+i/FN*3)%1)*1.15,a=i*2.4,sp=.75+rnd(i)*.75;p.setXYZ(i,Math.cos(a)*sp*t,2.7+up*t-6.5*t*t,Math.sin(a)*sp*t);if(p.getY(i)<.7)p.setY(i,.7)}p.needsUpdate=true}
/* --- יונים ופרפרים --- */
var birds=[],flies=[];
for(var bi=0;bi<5;bi++){(function(i){var g=new THREE.Group();var b=sph(.34,0xffffff,0,0,0,g);b.scale.set(.8,.75,1.4);sph(.2,0xffffff,0,.2,.45,g);var bk=new THREE.Mesh(new THREE.ConeGeometry(.06,.2,6),std(0xffa94d));bk.rotation.x=Math.PI/2;bk.position.set(0,.18,.7);g.add(bk);
 var wg=new THREE.SphereGeometry(.4,10,6),w=[-1,1].map(function(s){var h=new THREE.Group(),m=new THREE.Mesh(wg,std(0xeaf4ff));m.scale.set(1.25,.12,.65);m.position.x=s*.5;h.add(m);h.position.x=s*.15;g.add(h);return h});
 g.children.forEach(function(c){c.castShadow=false});scene.add(g);birds.push({g:g,w:w,i:i,up:0})})(bi)}
for(var fi=0;fi<9;fi++){(function(i){var g=new THREE.Group(),m=std([0xff7fa8,0xffb03b,0x8f7bf0,0x49b9f2][i%4],.5,{side:THREE.DoubleSide}),c=new THREE.CircleGeometry(.2,12);
 var w=[-1,1].map(function(s){var h=new THREE.Group(),q=new THREE.Mesh(c,m);q.rotation.x=-Math.PI/2;q.scale.set(1,1.3,1);q.position.x=s*.18;h.add(q);g.add(h);return h});scene.add(g);
 var a=i/9*6.283;flies.push({g:g,w:w,x:Math.cos(a)*(16+i%3*6),z:Math.sin(a)*(16+i%3*6),i:i})})(fi)}
/* --- בריכת הדגים והפרדס --- */
var pond=new THREE.Group(),jump=[];pond.position.set(-22,0,-31);scene.add(pond);
(function(){var a=cyl(4.9,5.2,.35,0xf0dcab,0,.16,0,pond,36);a.scale.z=.85;var w=cyl(4.3,4.3,.12,0x46bdec,0,.33,0,pond,36);w.scale.z=.85;w.material=std(0x46bdec,.06);
 for(var i=0;i<11;i++){var q=i/11*6.283;var st=sph(.45+rnd(i)*.3,0xd8d3c8,Math.cos(q)*4.9,.3,Math.sin(q)*4.2,pond);st.scale.y=.7}
 [[-1.8,1.2],[1.6,-1.6],[2,1.4]].forEach(function(p){var l=cyl(.6,.6,.06,0x5fbf5a,p[0],.43,p[1],pond);sph(.18,0xff9fc0,p[0],.55,p[1],pond)});
 [0xff9a62,0xffd34d,0x8fcbf5].forEach(function(c,i){var g=new THREE.Group(),b=sph(.5,c,0,0,0,g);b.scale.set(1.35,.8,.55);var t=new THREE.Mesh(new THREE.ConeGeometry(.42,.6,4),std(c));t.rotation.z=-Math.PI/2;t.position.x=-.85;t.scale.z=.35;g.add(t);sph(.09,0x17324a,.42,.12,.22,g);sph(.09,0x17324a,.42,.12,-.22,g);
  var l=makeLetter3D(['א','ב','ג'][i],0xffffff,.62,false);l.position.set(-.05,0,.3);g.add(l);pond.add(g);jump.push(g)});
 var pole=cyl(.07,.09,4,0x8a5a33,4.6,2.1,1.6,pond);pole.rotation.z=.55;var s=makePic('🎣');s.position.set(0,6,0);pond.add(s)})();
var orchard=new THREE.Group();orchard.position.set(24,0,-29);orchard.userData.what='orchard';scene.add(orchard);
[[-2.2,-1.6],[2.2,-1.6],[0,1.8]].forEach(function(p,i){cyl(.28,.4,2,0x8a5a33,p[0],1,p[1],orchard);sph(1.7,0x57b368,p[0],3.1,p[1],orchard);
 for(var k=0;k<6;k++){var q=k*1.05+i;var f=sph(.27,[0xff6f5e,0xffd34d,0xffa04d][k%3],p[0]+Math.cos(q)*1.5,2.7+k%3*.5,p[1]+Math.sin(q)*1.5,orchard);f.material=std([0xff6f5e,0xffd34d,0xffa04d][k%3],.25)}});
(function(){var s=makePic('🍎');s.position.set(0,6.8,0);orchard.add(s)})();
/* --- כבשים במרעה --- */
var sheep=[[-30,-26],[31,-24],[38,38],[-39,38],[12,-54]].map(function(p,i){var g=new THREE.Group();g.position.set(p[0],0,p[1]);
 [[0,1,0,.72],[.45,1.05,.1,.5],[-.45,1.05,.1,.5],[0,1.3,-.35,.5],[0,1.05,.5,.5],[0,1.4,.2,.45]].forEach(function(q){sph(q[3],0xffffff,q[0],q[1],q[2],g)});
 sph(.32,0xf3d9c0,0,1.3,.98,g).scale.set(.85,1,1.1);[-.13,.13].forEach(function(x){sph(.055,0x17324a,x,1.4,1.27,g).castShadow=false});
 [[-.35,-.35],[.35,-.35],[-.35,.45],[.35,.45]].forEach(function(q){cyl(.09,.09,.6,0xf3d9c0,q[0],.3,q[1],g)});scene.add(g);return{g:g,x:p[0],z:p[1],i:i,hop:0}});
/* --- גן האותיות: כל אות שנלמדה פורחת לאורך הרחובות --- */
var beds=[],grown={},garden=[];
for(var k=0;k<8;k++){beds.push([4.75,14+k*2.15],[-4.75,14+k*2.15])}for(k=0;k<8;k++){beds.push([13.4+k*2.3,-4.75],[-13.4-k*2.3,-4.75])}
var bedM=new THREE.InstancedMesh(new THREE.CylinderGeometry(.62,.7,.22,18),std(0x9a6a42,.9),32),gStem=new THREE.InstancedMesh(stemG,std(0x4fae4a,.6),32),gPet=new THREE.InstancedMesh(petalG,std(0xffffff,.4),32*7);
bedM.receiveShadow=true;scene.add(bedM,gStem,gPet);
beds.forEach(function(b,i){dummy.rotation.set(0,0,0);dummy.scale.setScalar(1);dummy.position.set(b[0],.11,b[1]);dummy.updateMatrix();bedM.setMatrixAt(i,dummy.matrix);setFlower(i,0)});
function setFlower(i,s){var b=beds[i],h=1.5*s+.001;dummy.rotation.set(0,0,0);dummy.position.set(b[0],h/2,b[1]);dummy.scale.set(1.6,h,1.6);dummy.updateMatrix();gStem.setMatrixAt(i,dummy.matrix);
 for(var k=0;k<7;k++){var a=k/7*6.283;dummy.position.set(b[0]+Math.cos(a)*.56*s,h+.6*s+Math.sin(a)*.56*s,b[1]-.2);dummy.scale.set(1.7*s+.001,1.7*s+.001,.6*s+.001);dummy.updateMatrix();gPet.setMatrixAt(i*7+k,dummy.matrix)}
 gStem.instanceMatrix.needsUpdate=gPet.instanceMatrix.needsUpdate=true}
function baseIdx(label){var b=label.replace(/[\u05b0-\u05b8\u05bb]/g,'').replace(/ו[\u05b9\u05bc]$/,'')||'ו';for(var i=0;i<LETTERS.length;i++)if(LETTERS[i][0]===b)return i;return -1}
function grow(label,quiet){var i=baseIdx(label);if(i<0||grown[i])return;grown[i]=1;var c=new THREE.Color(PASTEL[i%PASTEL.length]).lerp(new THREE.Color(0xffffff),.45);
 for(var k=0;k<7;k++)gPet.setColorAt(i*7+k,c);if(gPet.instanceColor)gPet.instanceColor.needsUpdate=true;
 var l=makeLetter3D(LETTERS[i][0],PASTEL[i%PASTEL.length],1.3,false);l.position.set(beds[i][0],2.1,beds[i][1]+.12);l.userData.i=i;scene.add(l);
 var o={i:i,l:l,t:quiet?1:0};l.scale.setScalar(o.t||.01);garden.push(o);setFlower(i,o.t)}
(function(){for(var i=0;i<32*7;i++)gPet.setColorAt(i,new THREE.Color(0xffffff))})();
window.onLearn=function(l){grow(l)};collected.concat(Object.keys(learnedSyl)).forEach(function(l){grow(l,true)});
/* --- ילדים ברחוב --- */
var PATHS=[[[3,14],[3,31.5],[-3,31.5],[-3,14]],[[14,-1.3],[30,-1.3],[30,-3.2],[14,-3.2]],[[-14,-1.3],[-30,-1.3],[-30,-3.2],[-14,-3.2]],[[9,9.5],[-6,10],[-9.5,2],[9.5,1]]];
var kids=PATHS.map(function(p,i){var kind=i%2?'girl':'boy',g=makeChild(kind,[0xff9d5c,0x9b6fe0,0x35b37e,0xe2578c][i],[0x2b3a67,0,0x5a3a1e,0][i]);g.scale.setScalar(.86);
 var b=makePicS('❓');b.position.y=4.7;b.scale.set(1.7,1.7,1);g.add(b);
 return{g:g,kind:kind,shirt:[0xff9d5c,0x9b6fe0,0x35b37e,0xe2578c][i],p:p,k:0,x:p[0][0],z:p[0][1],b:b,wait:0,rest:0,joy:0,i:i,done:function(){this.rest=45;this.joy=2.2;this.b.visible=false}}});
window.LIVE={kids:kids,sheep:sheep,name:function(k){return NAME[k]},holy:function(k){return !!HOLY[k]},snd:function(k){if(SND[k])SND[k]()}};
function makePicS(e){return makePic(e)}
/* --- שמות הבתים --- */
var NAME={kipa:['כִּפָּה','כִּפּוֹ'],chumash:['חֻמָּשׁ','חֻמַּשׁ'],sefer:['סֵפֶר תּוֹרָה','סֵייפֶר תּוֹירוֹ'],tefilin:['תְּפִלִּין','תְּפִלִּין'],etrog:['אֶתְרוֹג','אֶסְרוֹיג'],gavia:['גָּבִיעַ','גּוֹבִיעַ'],dvash:['דְּבַשׁ','דְּבַשׁ'],raashan:['רַעֲשָׁן','רַעֲשׁוֹן']};
SHOP.forEach(function(s){if(s.kind!=='gavia')NAME[s.kind]=[s.name,s.audio]});
NAME.kupa=['צְדָקָה','צְדוֹקוֹ'];NAME.havdala=['הַבְדָּלָה','הַבְדּוֹלוֹ'];NAME.lev=['לֵב. וְאָהַבְתָּ','לֵייב. וְאוֹהַבְתּוֹ'];NAME.zayit=['זֵיתִים','זֵייסִים'];NAME.talit=['טַלִּית','טַלִּיס'];NAME.yayin=['יַיִן לְקִדּוּשׁ','יַיִן לְקִדּוּשׁ'];NAME.sidur=['סִדּוּר','סִדּוּר'];NAME.arava=['עֲרָבוֹת','עֲרוֹבוֹיס'];NAME.pesach=['פֶּסַח','פֶּסַח'];NAME.shma=['קְרִיאַת שְׁמַע','קְרִיאַס שְׁמַע'];
NAME.cave=['מְעָרָה','מְעוֹרוֹ'];
/* מערה סודית מאחורי בית הכנסת */
var cave=new THREE.Group();cave.position.set(0,0,-38);cave.userData.what='cave';scene.add(cave);collide(0,-39,3.4);
NAME.mikdash=['בֵּית הַכְּנֶסֶת','בֵּייס הַכְּנֶסֶס'];
var HOLY={sidur:1,shma:1,talit:1,sefer:1,tefilin:1,chumash:1,mezuza:1,mikdash:1},FX={dvash:'🍯',etrog:'🍋',chala:'🍞',nerot:'✨',garden:'🍋',suka:'🌿',gavia:'🍇',kipa:'⭐',raashan:'🎵',shofar:'🎵',tzitzit:'⭐'};
var react=[],parts=[],pool=[];
function burst(x,y,z,e,n){for(var i=0;i<n;i++){var s=pool.pop();if(!s){if(parts.length>40)return;s=makeBare(e)}else s.material=bare(e);
  s.position.set(x,y,z);s.scale.setScalar(1.2);scene.add(s);var a=i/n*6.283+Math.random();parts.push({s:s,vx:Math.cos(a)*(1.5+Math.random()*2),vy:5+Math.random()*3,vz:Math.sin(a)*(1.5+Math.random()*2),t:0})}}
var bareC={};function bare(e){if(bareC[e])return bareC[e];var cv=document.createElement('canvas');cv.width=cv.height=96;var c=cv.getContext('2d');c.font='72px "Apple Color Emoji","Noto Color Emoji","Segoe UI Emoji",sans-serif';c.textAlign='center';c.textBaseline='middle';
 var t=new THREE.CanvasTexture(cv);t.colorSpace=THREE.SRGBColorSpace;if(!(window.drawIcon&&drawIcon(cv,e,6,6,84,t)))c.fillText(e,48,54);return bareC[e]=new THREE.SpriteMaterial({map:t,transparent:true,depthWrite:false,toneMapped:false})}
function makeBare(e){return new THREE.Sprite(bare(e))}
/* צלילים שנוצרים במכשיר */
function tone(f,t0,d,type,v,to){try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();if(AC.state==='suspended')AC.resume();var o=AC.createOscillator(),g=AC.createGain(),t=AC.currentTime+t0;o.type=type;o.frequency.setValueAtTime(f,t);if(to)o.frequency.linearRampToValueAtTime(to,t+d);g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+.04);g.gain.setValueAtTime(v,t+d*.8);g.gain.linearRampToValueAtTime(.0001,t+d);o.connect(g);g.connect(AC.destination);o.start(t);o.stop(t+d+.02)}catch(e){}}
var SND={shofar:function(){tone(392,0,.25,'sawtooth',.05,587);tone(587,.22,1.1,'sawtooth',.06,592)},raashan:function(){for(var i=0;i<14;i++)tone(120+i%2*50,i*.07,.04,'square',.05)}};
function tapHouse(kind,g,y){var n=NAME[kind]||NAME.mikdash;
 if(HOLY[kind]){burst(g.position.x,y||7,g.position.z,'✨',7);chime([523,659,784])}
 else{react.push({g:g,t:0,k:kind});burst(g.position.x,y||7,g.position.z,FX[kind]||'⭐',7);if(SND[kind])SND[kind]();else chime([660,784])}
 var first=!tapped[kind];if(first){tapped[kind]=1;earn(1)}
 say('<span class="serif">'+n[0]+'</span>'+(first?' 🪙':''),null,4200);
 setTimeout(function(){speak(pron==='chabad'?n[1]:n[0])},SND[kind]?1100:250)}
var temple=scene.children.filter(function(c){return c.isGroup&&c.position.z===-19&&c.position.x===0})[0];
function hits(rc,o){return rc.intersectObject(o,true)[0]}
window.worldTap=function(rc){var best=null;function add(o,fn){if(!o||!o.visible)return;var h=hits(rc,o);if(h&&(!best||h.distance<best.d))best={d:h.distance,fn:fn}}
 kids.forEach(function(k){add(k.g,function(){meet(k)})});
 garden.forEach(function(o){add(o.l,function(){var l=LETTERS[o.i];o.w=1.2;chime([660,880]);say('<span class="serif">'+l[0]+'</span>',letterSay(l),2600)})});
 sheep.forEach(function(s){add(s.g,function(){s.hop=1;tone(420,0,.12,'triangle',.08,380);tone(390,.12,.5,'triangle',.08,360)})});
 birds.forEach(function(b){add(b.g,function(){b.up=3;tone(1500,0,.1,'sine',.06,2000);tone(1700,.16,.12,'sine',.06,2200)})});
 if(window.SPOTS)SPOTS.taps(add);if(window.XW)XW.taps(add);if(window.BUILD&&BUILD.taps)BUILD.taps(add);if(window.FUN)FUN.taps(add);
 add(cave,function(){if(started&&BUILD.ready())flyIn(0,-36,'door',function(){BUILD.enter('cave')})});scene.children.forEach(function(g){if(g.isGroup&&g.userData.what==='stall')add(g,function(){if(started)flyIn(shopPos.x,shopPos.z,'awn',function(){MARKET.open('world')})})});
 add(pond,function(){if(started)GAMES.fish()});add(orchard,function(){if(started)GAMES.fruit()});
 add(fountain,function(){gush=1;for(var i=0;i<8;i++)tone(700+rnd(i)*700,i*.08,.09,'sine',.05,1200)});
 add(train,function(){tone(740,0,.28,'triangle',.09);tone(740,.36,.6,'triangle',.09);puffs=1;say('🚂','רַכֶּבֶת הָאוֹתִיּוֹת!',2600)});
 houses.forEach(function(h){add(h.g,function(){if(window.BUILD&&BUILD.ready()&&started){flyIn(h.x,h.z,'door',function(){BUILD.enter(h.kind)});return}tapHouse(h.kind,h.g)})});add(temple,function(){if(window.BUILD&&BUILD.ready()&&started){flyIn(0,-12,'door',function(){BUILD.enter('mikdash')});return}tapHouse('mikdash',temple,11)});
 if(friend)add(friend,function(){hop=1;var m=MISSIONS[missionIdx];if(!started||!m){if(started)nextStep();else speak('בּוֹאוּ נְשַׂחֵק!');return}
  /* נגיעה בחבר: מסביר מה עושים ומצביע לאן */
  explain()});
 var gh=rc.intersectObject(ground)[0];if(!best||(gh&&gh.distance<best.d))return false;best.fn();return true};
var hop=0,puffs=0;
function sparkTo(t){var dx=t.x-playerPos.x,dz=t.z-playerPos.z,d=Math.hypot(dx,dz)||1;for(var i=1;i<9;i++)(function(i){setTimeout(function(){var k=Math.min(d,i*2.6);burst(playerPos.x+dx/d*k,1.2,playerPos.z+dz/d*k,'✨',2)},i*140)})(i)}
function meet(k){if(uiBlocked())return;if(k.rest>0){k.joy=1.4;speak('שָׁלוֹם!');return}if(window.GAMES)GAMES.help(k)}
INTERACTS.push({x:0,z:0,r:3.4,label:'🙋 ▶',kid:null,open:function(){if(this.kid)meet(this.kid)}});
var KI=INTERACTS[INTERACTS.length-1];
/* מכשיר חלש: מורידים עומס לבד כדי שהמשחק יישאר חלק */
var slow=0,seen=0,low=LOWEND?1:0,lastT=0;
function tune(){var n=performance.now(),d=n-lastT;lastT=n;if(d>1000||low>1)return;seen++;if(d>42)slow++;
 if(seen>=150){if(slow>95){low++;renderer.setPixelRatio(low===1?1:.8);if(low===2){renderer.shadowMap.enabled=false;scene.traverse(function(o){if(o.material)[].concat(o.material).forEach(function(m){m.needsUpdate=true})})}}seen=slow=0}}
window.worldTick=function(dt){T+=dt;tune();gush=Math.max(0,gush-dt*.5);tickFountain();
 birds.forEach(function(b){b.up=Math.max(0,b.up-dt);var a=T*.22+b.i*.5,r=20+b.i*2.2;b.g.position.set(Math.cos(a)*r,11+Math.sin(T*.7+b.i)*1.2+b.up*2+b.i*.6,Math.sin(a)*r);b.g.rotation.y=-a;var f=Math.sin(T*(9+b.i)+b.i)*.75;b.w[0].rotation.z=-f;b.w[1].rotation.z=f});
 flies.forEach(function(b){var t=T*.6+b.i*2;b.g.position.set(b.x+Math.sin(t)*2.6,1.5+Math.sin(t*2.3)*.6,b.z+Math.cos(t*.8)*2.6);b.g.rotation.y=t;var f=.2+Math.abs(Math.sin(T*11+b.i))*1.1;b.w[0].rotation.z=-f;b.w[1].rotation.z=f});
 sheep.forEach(function(s){s.hop=Math.max(0,s.hop-dt);s.g.position.set(s.x+Math.sin(T*.13+s.i)*2,Math.abs(Math.sin(s.hop*6.3))*1.1,s.z+Math.cos(T*.11+s.i)*2);s.g.rotation.y=T*.12+s.i*1.3;s.g.rotation.x=Math.max(0,Math.sin(T*.5+s.i*2))*.12});
 garden.forEach(function(o){if(o.t<1){o.t=Math.min(1,o.t+dt*.9);var s=1+2.2*Math.pow(o.t-1,3)+1.2*Math.pow(o.t-1,2);setFlower(o.i,s);o.l.scale.setScalar(Math.max(.01,s))}
  if(o.w>0)o.w-=dt;o.l.rotation.y=Math.sin(T*.8+o.i)*.18+(o.w>0?Math.sin(o.w*14)*.5:0)});
 jump.forEach(function(g,i){var t=(T*.42+i*.36)%1,k=Math.min(1,t/.55);g.visible=t<.55;var a=i*2.1+Math.floor(T*.42+i*.36);g.rotation.y=a;g.position.set(Math.cos(a)*(k-.5)*4,Math.sin(k*Math.PI)*2.6-.1,-Math.sin(a)*(k-.5)*3.4);g.rotation.z=(.5-k)*2});
 KI.kid=null;KI.x=999;
 kids.forEach(function(k){k.rest=Math.max(0,k.rest-dt);k.joy=Math.max(0,k.joy-dt);if(!k.rest)k.b.visible=true;
  k.g.visible=!intro;var near=playing&&Math.hypot(playerPos.x-k.x,playerPos.z-k.z)<4.2,u=k.g.userData,mv=false;
  if(near){k.g.rotation.y=Math.atan2(playerPos.x-k.x,playerPos.z-k.z);if(!k.rest){KI.kid=k;KI.x=k.x;KI.z=k.z;KI.r=4.2}}
  else{ /* מטיילים בכל העיר, גם מעבר לפסים, ועוברים בגשר */
   if(k.pause>0)k.pause-=dt;else{if(!k.go||k.gt>70){k.gt=0;var out=Math.random()<(Math.hypot(k.x,k.z)>45?.55:.35);for(var n=0;n<12;n++){var a=Math.random()*6.283,r=out?52+Math.random()*16:12+Math.random()*25,x=Math.cos(a)*r,z=Math.sin(a)*r;if(freeAt(x,z)){k.go={x:x,z:z};break}}}
   if(k.go){k.gt+=dt;mv=true;var v=stroll(k,k.go,dt*2.3);k.g.rotation.y=turnTo(k.g.rotation.y,Math.atan2(v[0],v[1]),8,dt);if(Math.hypot(k.go.x-k.x,k.go.z-k.z)<.6){k.go=null;k.pause=1+Math.random()*4}}}}
  var s=mv?Math.sin(T*8+k.i)*.6:0;u.armL.rotation.x=s;u.armR.rotation.x=-s;u.legL.rotation.x=-s;u.legR.rotation.x=s;u.armR.rotation.z=near?2.5+Math.sin(T*8)*.35:.16;
  k.g.position.set(k.x,(k.br?groundY(k.x,k.z):0)+(k.joy?Math.abs(Math.sin(k.joy*7))*1.1:(mv?Math.abs(Math.sin(T*8+k.i))*.1:0)),k.z);k.b.position.y=4.7+Math.sin(T*3+k.i)*.15});
 for(var i=react.length-1;i>=0;i--){var r=react[i];r.t+=dt*1.3;if(r.t>=1){r.g.scale.set(1,1,1);r.g.rotation.z=0;react.splice(i,1);continue}
  var w=Math.sin(r.t*18)*(1-r.t);if(r.k==='raashan'||r.k==='shofar')r.g.rotation.z=w*.13;else r.g.scale.set(1+w*.09,1-w*.12,1+w*.09)}
 for(i=parts.length-1;i>=0;i--){var p=parts[i];p.t+=dt;p.vy-=dt*9;p.s.position.x+=p.vx*dt;p.s.position.y+=p.vy*dt;p.s.position.z+=p.vz*dt;if(p.t>1.5){scene.remove(p.s);pool.push(p.s);parts.splice(i,1)}}
 if(hop>0&&friend){hop-=dt;friend.position.y+=Math.abs(Math.sin(hop*6.3))*1.4;friend.rotation.z=Math.sin(hop*12)*.2;if(hop<=0)friend.rotation.z=0}
};
})();
