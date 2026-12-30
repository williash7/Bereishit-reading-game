/* ===== העיר בלי גבול =====
   מעבר לכביש הטבעת העיר נמתחת: ככל שהילד מתרחק, רחובות, בתים, גנים ופרדסים צומחים לפניו. כל משבצת קבועה (אותו מקום נראה תמיד אותו דבר),
   ורק מה שקרוב לילד נמצא בזיכרון. בכל שכונה מחכה אות על עמוד: מי שמגלה אותה מקבל מטבעות. */
window.XW=(function(){
if(!window.THREE||!renderer||!window.MD||!window.SPOTS)return null;
var C=40,R0=79,KEY='bereishit.far',S={c:{},m:0};try{S=Object.assign(S,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(e){}
function save(){if(wiped)return;try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
var cells={},T=0,PI=Math.PI,grow=[],fc={x:0,z:0};
function h(i,j,k){var a=Math.sin(i*127.1+j*311.7+k*74.7)*43758.5453;return a-Math.floor(a)}
/* ---------- הדשא נמשך עד האופק ---------- */
var N=512,cv=document.createElement('canvas');cv.width=cv.height=N;(function(){var g=cv.getContext('2d');g.fillStyle='#86b84a';g.fillRect(0,0,N,N);function blob(x,y,r,c){for(var a=-1;a<2;a++)for(var b=-1;b<2;b++){var X=x+a*N,Y=y+b*N,q=g.createRadialGradient(X,Y,0,X,Y,r);q.addColorStop(0,c);q.addColorStop(1,c.replace(/[\d.]+\)$/,'0)'));g.fillStyle=q;g.fillRect(X-r,Y-r,r*2,r*2)}}
 for(var i=0;i<90;i++)blob(h(i,1,1)*N,h(i,2,1)*N,30+h(i,3,1)*70,['rgba(92,158,58,.42)','rgba(164,205,98,.4)','rgba(128,184,74,.5)','rgba(196,205,116,.22)'][i%4]);for(i=0;i<5200;i++){g.fillStyle=i%2?'rgba(50,90,24,.16)':'rgba(230,245,170,.16)';g.fillRect(h(i,4,1)*N,h(i,5,1)*N,1.4,3+h(i,6,1)*4)}})();
var gt=new THREE.CanvasTexture(cv);gt.colorSpace=THREE.SRGBColorSpace;gt.wrapS=gt.wrapT=THREE.RepeatWrapping;gt.anisotropy=4;var GS=720,GT=46;gt.repeat.set(GS/GT,GS/GT);
var gr=new THREE.Mesh(new THREE.PlaneGeometry(GS,GS),new THREE.MeshStandardMaterial({map:gt,roughness:.95,envMapIntensity:.45}));gr.rotation.x=-PI/2;gr.position.y=-.05;gr.receiveShadow=true;gr.renderOrder=-1;scene.add(gr);
function follow(x,z){gr.position.x=x;gr.position.z=z;gt.offset.set((x/GT)%1-GS/GT/2%1,(-z/GT)%1-GS/GT/2%1);(window.HZ||[]).forEach(function(m){m.position.x=x;m.position.z=z});if(skyMesh){skyMesh.position.x=x;skyMesh.position.z=z}}
/* ---------- רחובות ---------- */
var W=2.7;
function road(x,z,m){var a=Math.abs(((x+C/2)%C+C)%C),b=Math.abs(((z+C/2)%C+C)%C);a=Math.min(a,C-a);b=Math.min(b,C-b);return Math.hypot(x,z)>62&&Math.min(a,b)<W+(m||0)}
var rm=new THREE.MeshStandardMaterial({color:0xe3c78f,roughness:1,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}),rb=new THREE.MeshStandardMaterial({color:0xc9a869,roughness:1,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1});
function block(x,z,r){return colliders.some(function(c){return c.r>0&&!c.xw&&Math.hypot(c.x-x,c.z-z)<c.r+r})||(window.BUILD&&BUILD.state?BUILD.state().S.city||[]:[]).some(function(d){return Math.hypot(d.x-x,d.z-z)<r+1.4})||houses.some(function(q){return!q.g.userData.off&&Math.hypot(q.x-x,q.z-z)<r+3.8})}
function strips(i,j){var a=[],b=[];for(var k=0;k<8;k++){[0,1].forEach(function(d){var u=(k+.5)*C/8-C/2,x=i*C+(d?u:-C/2),z=j*C+(d?-C/2:u);if(Math.hypot(x,z)<63.5||block(x,z,2.4))return;a.push([x,z,d?C/8+.05:W*2,d?W*2:C/8+.05]);b.push([x,z,d?C/8+.05:W*2+1,d?W*2+1:C/8+.05])})}
 function geo(L,y){var g=new THREE.BufferGeometry(),p=[],n=[],q=[];L.forEach(function(s,k){var x0=s[0]-s[2]/2,x1=s[0]+s[2]/2,z0=s[1]-s[3]/2,z1=s[1]+s[3]/2;p.push(x0,y,z0,x0,y,z1,x1,y,z1,x1,y,z0);for(var e=0;e<4;e++)n.push(0,1,0);q.push(k*4,k*4+1,k*4+2,k*4,k*4+2,k*4+3)});g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(n,3));g.setIndex(q);return g}
 var g=new THREE.Group();if(!a.length)return g;[[a,rm,.02],[b,rb,0]].forEach(function(q){var m=new THREE.Mesh(geo(q[0],q[2]),q[1]);m.receiveShadow=true;g.add(m)});return g}
/* ---------- מה צומח בכל משבצת ---------- */
var TN=[0xffffff,0xcfe2ff,0xffd9e4,0xd9f7cf,0xffefb8,0xe9dcff].map(function(c){var m=MD.M.clone();m.color.set(c);return m});
var TYPE=['street','park','street','grove','play','street','orchard','meadow'];
function make(i,j){var c={i:i,j:j,k:i+','+j,g:new THREE.Group(),col:[],occ:[],O:[],X:i*C,Z:j*C,ty:TYPE[Math.floor(h(i,j,1)*TYPE.length)]};scene.add(c.g);c.g.add(strips(i,j));var n=0;
 function add(id,x,z,r,s,ry,tint,cr){x+=c.X;z+=c.Z;if(!MD.G[id]||Math.hypot(x,z)<R0+r||block(x,z,r))return null;var m=MD.mesh(id,s);if(tint)m.material=TN[tint];m.position.set(x,0,z);m.rotation.y=ry||0;var g=new THREE.Group();g.add(m);g.userData.m=m;c.g.add(g);m.userData.s=s;m.scale.setScalar(.001);grow.push({m:m,s:s,t:-.07*n++});
  if(cr!==0){var q={x:x,z:z,r:cr||r,xw:1};colliders.push(q);c.col.push(q);var o={g:g,x:x,z:z,r:(cr||r)+.8,xw:1};occluders.push(o);c.occ.push(o)}c.O.push({g:g,m:m,id:id,x:x,z:z});return g}
 function v(k){return h(i,j,k)}
 function trees(L,ids){L.forEach(function(p,q){add(ids[Math.floor(v(q+20)*ids.length)],p[0]+(v(q+30)-.5)*3,p[1]+(v(q+40)-.5)*3,1.1,.8+v(q+50)*.35,v(q+60)*6,0,.8)})}
 var t=c.ty;
 if(t==='street'){[[-11,-10,PI],[11,-10,PI],[-11,10,0],[11,10,0]].forEach(function(p,q){if(v(q+2)<.86)add(v(q+12)<.8?'r_home':'r_work',p[0],p[1],4,.92,p[2]===PI?PI:0,Math.floor(v(q+7)*6),3.6)});trees([[0,-13],[0,13],[-3.5,0],[3.5,0]],['tree','pine'])}
 else if(t==='park'){add('fountain',0,6,3.3,1,0,0,3.2);add('r_gaz',-10,-9,3.6,.95,0,Math.floor(v(3)*6),3);trees([[10,-10],[13,3],[-13,5],[6,-3],[-6,13],[11,13]],['tree','fruit','pine'])}
 else if(t==='grove')trees([[-11,-11],[-3,-12],[7,-10],[13,-5],[-13,0],[-5,-3],[10,4],[-12,11],[0,13],[9,13]],['pine','pine','tree']);
 else if(t==='orchard')trees([[-11,-11],[0,-12],[11,-11],[-12,0],[12,0],[-11,11],[0,12],[11,11]],['fruit']);
 else if(t==='play'){add('r_tent',-9,-8,3.6,.95,0,0,3.2);add('r_tower',10,-9,3,.95,0,0,2.7);add('r_bcart',10,10,2.6,1,PI,0,2.3);trees([[-12,8],[-5,13],[14,1]],['tree'])}
 else{add('r_lake',8,-7,5.6,.48,0,0,5.3);[[-9,-9],[-12,3],[-5,11],[6,11]].forEach(function(p,q){add('sheep',p[0],p[1],1.4,1.05,v(q+3)*6,0,1.1)});trees([[13,8],[-13,12]],['tree'])}
 [[-W-1.4,-W-1.4]].forEach(function(p){add('lamp',-C/2+W+1.2,-C/2+W+1.2,.6,.9,0,0,.5)});
 /* האות של השכונה */
 var L=stageSyl(gate).filter(function(x){return learnedSyl[x[0]]}).map(function(x){return[x[0],x[1]]});if(!L.length)L=stageLetters(gate).map(function(l){return[l,letterSay(LETTERS.filter(function(q){return q[0]===l})[0])]});
 var q=L[Math.floor(v(9)*L.length)],lx=c.X+(t==='park'?1:0),lz=c.Z+(t==='park'?-3:0);if(q&&Math.hypot(lx,lz)>R0+2&&!block(lx,lz,2)){var g=new THREE.Group(),b=cyl(1.35,1.6,.9,0xf3e6c4,0,.45,0,g),l=makeLetter3D(q[0],S.c[c.k]?0xffc400:PASTEL[Math.floor(v(5)*PASTEL.length)],2.6,false);cyl(1.55,1.55,.2,0xd9a400,0,.95,0,g);l.position.y=2.7;g.add(l);g.position.set(lx,0,lz);c.g.add(g);c.L={g:g,l:l,x:lx,z:lz,q:q};var cc={x:lx,z:lz,r:1.7,xw:1};colliders.push(cc);c.col.push(cc);if(!S.c[c.k]){var st=makePic('⭐');st.scale.setScalar(1.5);st.position.y=5.2;g.add(st);c.L.st=st}}
 cells[c.k]=c;return c}
function drop(c){scene.remove(c.g);c.col.forEach(function(q){var i=colliders.indexOf(q);if(i>=0)colliders.splice(i,1)});c.occ.forEach(function(q){var i=occluders.indexOf(q);if(i>=0)occluders.splice(i,1)});c.g.traverse(function(o){if(o.isMesh&&o.geometry&&!Object.keys(MD.G).some(function(k){return MD.G[k]===o.geometry}))o.geometry.dispose()});grow=grow.filter(function(q){return!c.O.some(function(o){return o.m===q.m})});delete cells[c.k]}
function need(i,j){var d=0;[[-.5,-.5],[.5,-.5],[-.5,.5],[.5,.5]].forEach(function(p){d=Math.max(d,Math.hypot((i+p[0])*C,(j+p[1])*C))});return d>R0+4}
/* איפה מסתכלים עכשיו: הילד, המפה, או עורך העיר */
function focus(){if(window.CMENU&&CMENU.on())return CMENU.pan;var b=window.BUILD&&BUILD.state?BUILD.state():{};if(b.mode==='city')return b.look;return playerPos}
var nx=0,lg=gate;
function tick(dt){T+=dt;for(var i=grow.length-1;i>=0;i--){var g=grow[i];g.t+=dt*1.5;if(g.t<0)continue;var k=Math.min(1,g.t),e=k===1?1:1-Math.pow(2,-9*k)*Math.cos(k*9);g.m.scale.set(g.s*(1+(1-e)*.2),g.s*Math.max(.001,e),g.s*(1+(1-e)*.2));if(k===1){g.m.scale.setScalar(g.s);grow.splice(i,1)}}
 for(var q in cells){var c=cells[q];if(c.L){c.L.l.rotation.y=Math.sin(T*.8+c.i)*.45;if(c.L.st)c.L.st.position.y=5.2+Math.sin(T*2.4)*.25}}
 nx-=dt;if(nx>0||!window.modelsReady||!SPOTS.ready())return;nx=.3;var f=focus();fc=f;follow(Math.round(f.x*.5)*2,Math.round(f.z*.5)*2);if(intro)return;
 var ci=Math.round(f.x/C),cj=Math.round(f.z/C),best=null,bd=1e9;for(var a=-1;a<2;a++)for(var b=-1;b<2;b++){var x=ci+a,z=cj+b;if(cells[x+','+z]||!need(x,z))continue;var d=Math.hypot(x*C-f.x,z*C-f.z);if(d<bd){bd=d;best=[x,z]}}
 if(best&&Math.hypot(f.x,f.z)>34){make(best[0],best[1]);nx=.09}
 for(q in cells){c=cells[q];if(Math.abs(c.i-ci)>2||Math.abs(c.j-cj)>2||Math.hypot(f.x,f.z)<22)drop(c)}
 if(!started||!playing||uiBlocked())return;var r=Math.hypot(playerPos.x,playerPos.z);if(r>(S.m||0)+8){S.m=Math.round(r);save()}
 for(q in cells){c=cells[q];if(!c.L||S.c[c.k])continue;if(Math.hypot(c.L.x-playerPos.x,c.L.z-playerPos.z)<4.6){S.c[c.k]=1;save();c.L.g.remove(c.L.st);c.L.st=null;earn(2);learn(c.L.q[0]);if(window.TR)TR.stars(10);say('<span class="serif">'+c.L.q[0]+'</span> 🪙 2',c.L.q[1]+'!',4000);chime([523,659,784,1046]);break}}}
/* אחרי בנייה: מה שהילד הניח נשאר, והמשבצת מתאימה את עצמה סביבו */
var bm=false;setInterval(function(){var m=window.BUILD&&BUILD.state?BUILD.state().mode==='city':false;if(bm&&!m)for(var q in cells)drop(cells[q]);bm=m},400);
function taps(add){for(var q in cells){(function(c){if(c.L)add(c.L.g,function(){say('<span class="serif">'+c.L.q[0]+'</span>',c.L.q[1]+'!',3000)});c.O.forEach(function(o){add(o.g,function(){grow.push({m:o.m,s:o.m.userData.s,t:.12});if(o.id==='sheep'){for(var i=0;i<5;i++)sfx(400-i*8,345,i*.1,.1,.09)}else if(/home|work/.test(o.id)){sfx(784,784,0,.2,.07);sfx(622,622,.22,.4,.07);speak('שָׁלוֹם!')}else sfx(520,700,0,.14,.05)})})})(cells[q])}}
var w0=window.worldTick;window.worldTick=function(dt){w0(dt);tick(dt)};
return{road:road,taps:taps,cells:function(){return cells},S:S,reach:function(){return Math.max(110,(S.m||0)+90)},tick:tick,follow:follow}})();
