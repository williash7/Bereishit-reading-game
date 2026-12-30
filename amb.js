/* ===== העיר מגיבה כשעוברים לידה =====
   לכל תחנה, חיה, בית וכלי תחבורה יש צליל קצר ותנועה. הצלילים נוצרים במכשיר, חלשים, ולא נשמעים בזמן דיבור או משחק. */
window.AMB=(function(){
if(!window.THREE||!renderer||!window.LIVE)return null;
var T=0,PI=Math.PI,A=[],near={},last={},hot=0,nb=null;
function ok(){return started&&playing&&!uiBlocked()&&!intro&&!window.tripOn&&!window.CINE&&player}
/* רעש מסונן: מים, רוח, אדים, חץ */
function noise(t,d,v,f,f2){try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();if(!nb){nb=AC.createBuffer(1,AC.sampleRate,AC.sampleRate);var D=nb.getChannelData(0);for(var i=0;i<D.length;i++)D[i]=Math.random()*2-1}
 var s=AC.createBufferSource(),b=AC.createBiquadFilter(),g=AC.createGain(),n=AC.currentTime+t;s.buffer=nb;s.loop=true;b.type='bandpass';b.Q.value=.8;b.frequency.setValueAtTime(f,n);if(f2)b.frequency.exponentialRampToValueAtTime(f2,n+d);g.gain.setValueAtTime(.0001,n);g.gain.linearRampToValueAtTime(v,n+Math.min(.05,d*.3));g.gain.exponentialRampToValueAtTime(.0008,n+d);s.connect(b);b.connect(g);g.connect(AC.destination);s.start(n);s.stop(n+d+.02)}catch(e){}}
/* תנועה זמנית: f(k) מ־0 עד 1, ובסוף חוזרים למצב הקודם */
function act(key,d,f,end){for(var i=0;i<A.length;i++)if(A[i].key===key)return;A.push({key:key,d:d,t:0,f:f,end:end})}
function wob(g,d,p){var s=g.scale.clone();p=p||.07;act(g,d||.9,function(k){var w=Math.sin(k*PI*5)*(1-k)*p;g.scale.set(s.x*(1-w*.6),s.y*(1+w),s.z*(1-w*.6))},function(){g.scale.copy(s)})}
function puff(x,y,z,n,e){if(window.FXP)FXP(x,y,z,n);var L=[];for(var i=0;i<n;i++){var p=makePic(e);p.scale.setScalar(.9);p.position.set(x,y,z);scene.add(p);var a=i/n*6.283+Math.random();L.push([p,Math.cos(a)*(1+Math.random()*1.5),3+Math.random()*2.4,Math.sin(a)*(1+Math.random()*1.5)])}
 act({},1.3,function(k){L.forEach(function(q){q[0].position.set(x+q[1]*k*1.3,y+q[2]*k*1.3-4*k*k,z+q[3]*k*1.3);q[0].material.opacity=1-k*k})},function(){L.forEach(function(q){scene.remove(q[0]);q[0].material.map&&q[0].material.map.dispose();q[0].material.dispose()})})}
var baa=function(){for(var i=0;i<5;i++)sfx(400-i*8,345,i*.1,.1,.09)};
/* ---------- מה קורה בכל תחנה ---------- */
var arrow=null;
function shoot(s){if(!arrow){arrow=new THREE.Group();var m=new THREE.MeshStandardMaterial({color:0x8a5a33}),f=new THREE.MeshStandardMaterial({color:0x4fa9f0}),h=new THREE.MeshStandardMaterial({color:0x3a4560}),c=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,2.2,8),m);c.rotation.x=PI/2;arrow.add(c);var t=new THREE.Mesh(new THREE.ConeGeometry(.17,.45,10),h);t.rotation.x=-PI/2;t.position.z=-1.3;arrow.add(t);[0,PI/2].forEach(function(r){var q=new THREE.Mesh(new THREE.BoxGeometry(.6,.05,.55),f);q.position.z=1;q.rotation.z=r;arrow.add(q)})}
 var o=[[-.75,.55],[.7,.6],[-.5,-.75],[.65,-.6]][Math.floor(Math.random()*4)];s.g.add(arrow);arrow.scale.setScalar(1);arrow.position.set(2.5,3.4,11);noise(0,.3,.12,2400,700);
 act(arrow,2.6,function(k){var q=Math.min(1,k/.14);arrow.position.set(2.5+(o[0]-2.5)*q,3.4+(3.7+o[1]-3.4)*q+Math.sin(q*PI)*.8,11+(1.75-11)*q);arrow.rotation.y=(1-q)*.2;if(q>=1){arrow.rotation.x=Math.sin(k*90)*.12*Math.max(0,1-(k-.14)*3);if(!arrow.hit){arrow.hit=1;sfx(170,95,0,.16,.2);noise(0,.09,.12,900);wob(s.g,.7,.05)}}},function(){arrow.hit=0;s.g.remove(arrow)})}
var STF={nikud:shoot,
 listen:function(s){[523,659,784,659,880,784].forEach(function(f,i){sfx(f,f,i*.16,.17,.07)});wob(s.g,1.2,.08)},
 catch:function(s){s.b.forEach(function(b,i){var p=b.userData.p,y=p[1];act(b,1.4,function(k){p[1]=y+Math.sin(k*PI)*1.5*(1+.3*(i%3))},function(){p[1]=y})});noise(0,.25,.07,1200,2600);sfx(700,1250,.05,.22,.05);sfx(800,1400,.25,.2,.05)},
 memory:function(s){s.n.forEach(function(c,i){noise(i*.09,.07,.09,3000,1500);act(c,1+i*.09,function(k){c.rotation.z=Math.max(0,k-i*.05)*PI*2},function(){c.rotation.z=0})})},
 crane:function(s){for(var i=0;i<7;i++)sfx(110+i*9,118+i*9,i*.12,.12,.06);sfx(880,880,.9,.09,.06);sfx(880,880,1.1,.09,.06);var n=s.n;act(n,1.8,function(k){n.rotation.y=Math.sin(k*PI*2)*.22;n.position.x=0},function(){n.rotation.y=0})}};
var VF={lion:function(v){for(var i=0;i<12;i++)sfx(95+i*3,90,i*.1,.1,.06);act(v,1.6,function(k){v.pr&&(v.pr.rotation.x+=.5*Math.sin(k*PI));v.b.position.y=Math.abs(Math.sin(k*40))*.05},function(){v.b.position.y=0})},
 camel:function(v){[0,.26].forEach(function(t){sfx(440,440,t,.16,.09);sfx(554,554,t,.16,.07)});act(v,.9,function(k){v.b.position.y=Math.abs(Math.sin(k*PI*3))*.35*(1-k);v.b.rotation.z=Math.sin(k*PI*4)*.05*(1-k)},function(){v.b.position.y=0;v.b.rotation.z=0})},
 sea:function(v){[0,.45].forEach(function(t){sfx(1180,1175,t,.5,.07);sfx(2360,2350,t,.3,.03)});noise(.1,1,.05,500,300);act(v,2,function(k){v.b.rotation.z=Math.sin(k*PI*4)*.1*(1-k)},function(){v.b.rotation.z=0})},
 kotel:function(v){noise(0,.9,.1,350,900);act(v,2.2,function(k){v.b.position.y=Math.sin(k*PI)*1.5},function(){v.b.position.y=0})},
 moon:function(v){noise(0,1.2,.1,220,500);sfx(60,95,0,1,.07);act(v,1.2,function(k){v.b.position.x=(Math.random()-.5)*.1*(1-k);if(v.fl){v.fl.visible=true;v.fl.scale.set(.8,.25+Math.random()*.2,.8)}},function(){v.b.position.x=0;if(v.fl)v.fl.visible=false})},
 snow:function(v){noise(0,1.5,.07,500,1100);puff(v.x,8,v.z,6,'❄️')},
 monkey:function(v){for(var i=0;i<5;i++)sfx(i%2?620:480,i%2?500:660,i*.13,.12,.07);wob(v.b,1.2,.05)}};
['stages','missions','bcity','coll','friend','story','trips','home','games'].forEach(function(k,q){STF[k]=function(s){({stages:function(){[392,440,494,523,587,659].forEach(function(f,i){sfx(f,f,i*.09,.13,.06)})},bcity:function(){[0,.28,.56].forEach(function(t){sfx(260,140,t,.08,.16)})},coll:function(){for(var i=0;i<6;i++)sfx(1300+Math.random()*900,1500,i*.07,.1,.05)},home:function(){sfx(784,784,0,.2,.07);sfx(622,622,.22,.4,.07)},games:function(){[523,659,784,1046].forEach(function(f,i){sfx(f,f,i*.11,.14,.06)})},story:function(){noise(0,.25,.08,2500,1400);noise(.3,.25,.08,2500,1400)}}[k]||function(){sfx(660,880,0,.2,.06);sfx(880,1175,.15,.25,.05)})();wob(s.g,.9,.06)}});
var HF={shofar:1,raashan:1};
function spots(){var L=[];
 LIVE.sheep.forEach(function(s,i){L.push(['sh'+i,s.g.position.x,s.g.position.z,6,function(){s.hop=1;baa()},9])});
 if(window.BUILD&&BUILD.cityG)BUILD.cityG().forEach(function(q,i){L.push(['c'+i,q.g.position.x,q.g.position.z,q.df[6]==='f'?1.8:4,function(){q.hop=1;BUILD.sound(q.d.i)||(q.df[6]==='f'||q.df[6]==='t'?noise(0,.35,.045,1700,2600):sfx(520,700,0,.14,.05))},q.df[6]==='f'?6:10])});
 if(window.SPOTS&&SPOTS.state().ready){for(var k in SPOTS.ST)(function(s){if(s.x<900&&STF[s.k])L.push(['s'+s.k,s.x,s.z,s.r+5.4,function(){STF[s.k](s)},14])})(SPOTS.ST[k]);
  SPOTS.V.forEach(function(v){if(!v.hid&&!v.go&&VF[v.id])L.push(['v'+v.id,v.x,v.z,v.r+5,function(){VF[v.id](v)},14])})}
 var l=trainCars[0].position;L.push(['train',l.x,l.z,13,function(){sfx(622,622,0,.22,.1);sfx(784,784,0,.22,.08);sfx(622,622,.3,.55,.1);sfx(784,784,.3,.55,.08);for(var i=0;i<6;i++)noise(.9+i*.22,.12,.07,700,300);trainCars.forEach(function(c,i){wob(c,.8+i*.1,.05)})},16]);
 L.push(['pond',-22,-31,8.5,function(){noise(0,.35,.12,900,300);sfx(300,620,0,.12,.07);puff(-21,.8,-29.5,5,'💧')},13]);
 L.push(['orch',24,-29,8,function(){noise(0,.6,.07,2000,3000);noise(.5,.4,.05,2400,1500);sfx(210,130,.75,.1,.12);puff(24,4,-26.5,2,'🍎')},13]);
 L.push(['fount',0,-3,6.5,function(){for(var i=0;i<7;i++)sfx(700+Math.random()*600,1200,i*.09,.09,.04);noise(0,1.1,.05,1500,900)},15]);
 L.push(['shop',shopPos.x,shopPos.z,6.5,function(){sfx(1568,1560,0,.35,.07);sfx(2093,2085,.14,.5,.06)},16]);
 L.push(['shul',0,-10,5.5,function(){[523,659,784].forEach(function(f,i){sfx(f,f,i*.18,.5,.05)})},20]);
 L.push(['br1',45,0,9,function(){for(var i=0;i<6;i++)sfx(190-i%2*40,120,i*.17,.07,.12)},8],['br2',-45,0,9,function(){for(var i=0;i<6;i++)sfx(190-i%2*40,120,i*.17,.07,.12)},8]);
 houses.forEach(function(h){if(!h.g.userData.off)L.push(['h'+h.kind,h.x,h.z,6.4,function(){if(HF[h.kind]&&LIVE.snd)LIVE.snd(h.kind);else{sfx(660,664,0,.16,.05);sfx(880,884,.12,.24,.05)}if(!LIVE.holy(h.kind))wob(h.g,.9,.05)},18])});
 return L}
var w0=window.worldTick;window.worldTick=function(dt){w0(dt);T+=dt;for(var i=A.length-1;i>=0;i--){var a=A[i];a.t+=dt;var k=Math.min(1,a.t/a.d);a.f(k);if(k>=1){A.splice(i,1);a.end&&a.end()}}
 hot-=dt;if(hot>0)return;hot=.2;if(!ok()){return}
 var L=spots(),b=null,now={};L.forEach(function(s){var d=Math.hypot(s[1]-playerPos.x,s[2]-playerPos.z);if(d>=s[3])return;now[s[0]]=1;if(near[s[0]]||T-(last[s[0]]||-99)<s[5])return;if(!b||d<b.d)b={d:d,s:s}});
 if(b&&spk){delete now[b.s[0]];return}
 if(b){last[b.s[0]]=T;b.s[4]();hot=.7;api.n=(api.n||0)+1;api.last=b.s[0];for(var q in now)if(q!==b.s[0]&&!near[q])delete now[q]}near=now};
var api={noise:noise,spots:spots,STF:STF,VF:VF,acts:function(){return A.length}};return api})();
