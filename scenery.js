/* ===== הנוף: שמיים מצוירים, אדמה בגוונים, אופק רחוק, דשא ברוח, שמש נמוכה, חיצים על הדרך ואבק מתחת לרגליים ===== */
(function(){
if(!window.THREE||!renderer||!scene||!ground)return;
var T=0,W=THREE;
function R(i){var x=Math.sin(i*91.7+13.1)*43758.5453;return x-Math.floor(x)}
function canvas(w,h){var c=document.createElement('canvas');c.width=w;c.height=h;return c}
function tex(c,rep){var t=new W.CanvasTexture(c);t.colorSpace=W.SRGBColorSpace;t.anisotropy=Math.min(8,renderer.capabilities.getMaxAnisotropy());if(rep){t.wrapS=t.wrapT=W.RepeatWrapping}return t}
/* --- רעש רך --- */
var P=[];for(var i=0;i<65536;i++)P[i]=R(i);
function vn(x,y){var a=Math.floor(x),b=Math.floor(y),u=x-a,v=y-b;u=u*u*(3-2*u);v=v*v*(3-2*v);function g(i,j){return P[((i&255)+(j&255)*256)&65535]}return (g(a,b)*(1-u)+g(a+1,b)*u)*(1-v)+(g(a,b+1)*(1-u)+g(a+1,b+1)*u)*v}
function fbm(x,y){return vn(x,y)*.5+vn(x*2.1+7,y*2.1+3)*.27+vn(x*4.3+1,y*4.3+9)*.15+vn(x*8.7,y*8.7)*.08}
/* --- שמיים: כחול עמוק למעלה, בהיר באופק, ועננים בצורת מכחול --- */
(function(){var w=LOWEND?1024:2048,h=w/2,c=canvas(w,h),g=c.getContext('2d'),gr=g.createLinearGradient(0,0,0,h*.53);
 gr.addColorStop(0,'#1a72bd');gr.addColorStop(.55,'#2f93d6');gr.addColorStop(.8,'#5cb6e8');gr.addColorStop(.94,'#a6dbf3');gr.addColorStop(1,'#e2f4f2');g.fillStyle=gr;g.fillRect(0,0,w,h);
 function cloud(cx,cy,s,k){var L=[],n=9+k%5;for(var i=0;i<n;i++){var t=i/(n-1)-.5;L.push([cx+t*s*3.6,cy-Math.cos(t*2.9)*s*.42*(.6+R(k*31+i)),s*(.30+.42*Math.cos(t*2.8)*(.55+R(k*17+i)*.6))])}
  [[0,5,'#a9cfe6',1],[0,0,'#ffffff',.98],[-.12,-.2,'#ffffff',.6]].forEach(function(p){g.globalAlpha=p[3];g.fillStyle=p[2];g.beginPath();L.forEach(function(q){for(var d=-1;d<=1;d++){g.moveTo(q[0]+d*w+q[2],q[1]+p[1]);g.ellipse(q[0]+d*w,q[1]+p[1],q[2]*1.25,q[2]*(p[0]?.6:.78),0,0,7)}});g.fill()});
  g.globalAlpha=.9;g.fillStyle='#f3faff';for(i=0;i<3;i++){g.beginPath();g.ellipse(cx+(R(k+i*3)-.5)*s*5,cy+s*(.35+.1*i),s*(1.1+R(k*3+i)),s*.09,0,0,7);g.fill()}g.globalAlpha=1}
 for(var k=0;k<11;k++)cloud((k+.5+R(k)*.5)/11*w,h*(.375+R(k*7)*.06),w*(.013+R(k*5)*.013),k);for(k=20;k<26;k++)cloud((k-20+R(k))/6*w,h*(.17+R(k*7)*.1),w*(.02+R(k*5)*.02),k);
 var t=tex(c);skyMesh.material.map.dispose();skyMesh.material.map=t;skyMesh.material.needsUpdate=true;skyMesh.rotation.y=1.1;
 clouds.forEach(function(q){q.visible=false});sunBall.visible=sunHalo.visible=false})();
scene.fog=new W.Fog(0xdff0ea,60,190);
/* --- אדמה מצוירת: דשא בכמה גוונים, שבילי עפר עם שוליים לא ישרים, וסימני גלגלים --- */
(function(){var S=LOWEND?1024:2048,c=canvas(S,S),g=c.getContext('2d'),im=g.createImageData(S,S),D=im.data,k=220/S;
 var G=[[92,158,58],[128,184,74],[164,205,98],[196,205,116]],E=[[226,196,140],[205,168,112],[238,214,165]];
 function mix(a,b,t){return[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t]}
 function sm(a,b,x){x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)}
 for(var y=0;y<S;y++)for(var x=0;x<S;x++){var X=x*k-110,Z=y*k-110,r=Math.hypot(X,Z),n=fbm(X*.055+40,Z*.055+40),m=fbm(X*.22+9,Z*.22+80),f=vn(X*1.9+30,Z*1.9+30);
  var t=n*2.6-.35,col=t<1?mix(G[0],G[1],Math.max(0,t)):mix(G[1],G[2],Math.min(1,t-1));col=mix(col,G[3],sm(.56,.75,m)*.5);
  var wob=(m-.5)*3.2+(f-.5)*.9,d=99;
  if(r<49){d=Math.min(Math.abs(X)-3.5,Math.abs(Z)-3.5);if(r>45.5)d=Math.max(d,r-47.5)}
  d=Math.min(d,r-11,Math.abs(r-61.2)-2,Math.max(Math.abs(Z)-2.6,Math.abs(Math.abs(X)-58)-4));
  var e=1-sm(-.7,1.5,d+wob*.55);
  if(e>0){var q=mix(E[1],E[0],sm(.25,.6,m));q=mix(q,E[2],sm(.5,.8,f)*.6);if(d<-1.2){var tr=Math.min(Math.abs(Math.abs(X)-1.25),Math.abs(Math.abs(Z)-1.25));if(r>11.5&&tr<.5)q=mix(q,E[1],.5*(1-tr/.5))}col=mix(col,q,e)}
  else{var h=sm(.62,.78,fbm(X*.08+90,Z*.08+15));if(h>0)col=mix(col,E[0],h*.55)}
  var s=.93+f*.14,i=(y*S+x)*4;D[i]=col[0]*s;D[i+1]=col[1]*s;D[i+2]=col[2]*s;D[i+3]=255}
 g.putImageData(im,0,0);
 var dc=canvas(256,256),dg=dc.getContext('2d');dg.fillStyle='#fff';dg.fillRect(0,0,256,256);for(var j=0;j<1500;j++){dg.strokeStyle=j%2?'rgba(40,70,20,.13)':'rgba(255,255,220,.35)';dg.lineWidth=1.4;var a=R(j)*256,b=R(j+.4)*256;dg.beginPath();dg.moveTo(a,b);dg.lineTo(a+(R(j+.7)-.5)*7,b-4-R(j+.2)*8);dg.stroke()}
 var dt=new W.CanvasTexture(dc);dt.wrapS=dt.wrapT=W.RepeatWrapping;dt.anisotropy=4;
 var mt=new W.MeshStandardMaterial({map:tex(c),roughness:.95,metalness:0,envMapIntensity:.45});
 mt.onBeforeCompile=function(s){s.uniforms.dtl={value:dt};s.fragmentShader='uniform sampler2D dtl;\n'+s.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\n vec3 dd=texture2D(dtl,vMapUv*64.).rgb*texture2D(dtl,vMapUv*19.+.37).rgb;diffuseColor.rgb*=mix(vec3(1.),dd*1.12,.75);')};
 var c0=mt.onBeforeCompile;mt.transparent=true;mt.onBeforeCompile=function(s){c0(s);s.fragmentShader=s.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\n diffuseColor.a*=smoothstep(108.,90.,length(vMapUv-.5)*220.);')};
 ground.material=mt;window.GRASS={sm:sm,R:R,dt:dt};
 scene.children.slice().forEach(function(o){if(o===ground||o===plazaRing||!o.isMesh||!o.geometry)return;var q=o.geometry.type;if((q==='PlaneGeometry'||q==='CircleGeometry'||q==='RingGeometry')&&o.position.y<.045&&Math.abs(o.rotation.x+Math.PI/2)<.01)o.visible=false})})();
/* --- האופק: גבעות, עצים וכיפות רחוקות, דהויים כמו באוויר --- */
var hz=[];window.HZ=hz;
(function(){function ring(rad,h,y,draw,rep){var c=canvas(2048,256),g=c.getContext('2d');draw(g,2048,256);var t=tex(c);t.wrapS=W.RepeatWrapping;t.repeat.x=rep;
  var m=new W.Mesh(new W.CylinderGeometry(rad,rad,h,64,1,true),new W.MeshBasicMaterial({map:t,transparent:true,side:W.BackSide,fog:false,depthWrite:false,toneMapped:false}));m.position.y=y+h/2;m.renderOrder=-6+hz.length;scene.add(m);hz.push(m);return m}
 ring(222,34,-9,function(g,w,h){[['#b4dbe0',92,60,.7],['#a3cfb8',150,44,1.3]].forEach(function(q){g.fillStyle=q[0];g.beginPath();g.moveTo(0,h);for(var x=0;x<=w;x+=8){var a=x/w*6.2832;g.lineTo(x,q[1]+Math.sin(a*3)*q[2]*.6+Math.sin(a*7+q[3])*q[2]*.4+Math.sin(a*13)*q[2]*.16)}g.lineTo(w,h);g.fill()})},1);
 ring(150,21,-1.5,function(g,w,h){function T1(x,s,c){g.fillStyle='#8a9a7a';g.fillRect(x-s*.05,h-s*.75,s*.1,s*.75);g.fillStyle=c;[[0,-.95,.36],[-.27,-.74,.27],[.27,-.76,.28],[0,-.62,.3]].forEach(function(q){g.beginPath();g.arc(x+q[0]*s,h+q[1]*s,q[2]*s,0,7);g.fill()})}
  function C1(x,s,c){g.fillStyle=c;g.beginPath();g.moveTo(x-s*.13,h);g.quadraticCurveTo(x-s*.2,h-s*.6,x,h-s*1.35);g.quadraticCurveTo(x+s*.2,h-s*.6,x+s*.13,h);g.fill()}
  function B1(x,s){g.fillStyle='#e6e3d0';g.fillRect(x-s*.6,h-s*.62,s*1.2,s*.62);g.fillRect(x+s*.62,h-s*.44,s*.6,s*.44);g.fillStyle='#e8cf8e';g.beginPath();g.arc(x,h-s*.62,s*.34,Math.PI,0);g.fill();g.fillStyle='#b5c4b4';for(var i=-1;i<2;i++){g.fillRect(x+i*s*.36-s*.06,h-s*.4,s*.12,s*.2)}}
  [260,980,1560].forEach(function(x,i){B1(x,88+i*14)});
  for(var i=0;i<120;i++){var x=R(i+.11)*w,s=50+R(i+.5)*70,c=['#9cc79a','#8dbd8c','#a9d0a0'][i%3];(i%4===0?C1:T1)(x,s,c)}g.fillStyle='#a4c993';g.fillRect(0,h-22,w,22)},2);
})();
/* --- דשא חי: קבוצות של עלים שזזות ברוח --- */
var wind={value:0};
(function(){var N=LOWEND?1100:3400,B=5,v=[],n=[],ix=[];for(var b=0;b<B;b++){var a=b/B*6.283+.4,l=.5+R(b)*.35,ox=Math.cos(a)*.1,oz=Math.sin(a)*.1,tx=Math.cos(a)*.3,tz=Math.sin(a)*.3,px=-Math.sin(a)*.045,pz=Math.cos(a)*.045,o=v.length/3;v.push(ox-px,0,oz-pz,ox+px,0,oz+pz,ox+tx*.35+px*.7,l*.6,oz+tz*.35+pz*.7,ox+tx*.35-px*.7,l*.6,oz+tz*.35-pz*.7,ox+tx,l,oz+tz);for(var q=0;q<5;q++)n.push(0,1,0);ix.push(o,o+1,o+2,o,o+2,o+3,o+3,o+2,o+4)}
 var g=new W.BufferGeometry();g.setAttribute('position',new W.Float32BufferAttribute(v,3));g.setAttribute('normal',new W.Float32BufferAttribute(n,3));g.setIndex(ix);
 var mt=new W.MeshStandardMaterial({color:0xffffff,roughness:.9,side:W.DoubleSide,envMapIntensity:.5});
 mt.onBeforeCompile=function(s){s.uniforms.wt=wind;s.vertexShader='uniform float wt;varying float vH;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n vH=position.y;float ph=instanceMatrix[3].x*.35+instanceMatrix[3].z*.27;transformed.x+=sin(wt*1.7+ph)*.16*position.y;transformed.z+=cos(wt*1.3+ph)*.1*position.y;');s.fragmentShader='varying float vH;\n'+s.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n diffuseColor.rgb*=mix(.62,1.18,clamp(vH*1.6,0.,1.));')};
 var m=new W.InstancedMesh(g,mt,N),d=new W.Object3D(),c=new W.Color(),k=0;
 function open(x,z){var r=Math.hypot(x,z);if(r<12.5||Math.abs(r-45)<2.4||(r<48&&(Math.abs(x)<5||Math.abs(z)<5))||Math.abs(r-61.2)<3.2||(Math.abs(z)<4&&r<64&&r>47)||Math.hypot(x+22,z+31)<5.8)return false;return colliders.every(function(q){return Math.hypot(q.x-x,q.z-z)>q.r+.3})}
 for(var i=0;i<N*6&&k<N;i++){var A=R(i+.21)*6.283,r=12+Math.sqrt(R(i+.63))*70,x=Math.cos(A)*r,z=Math.sin(A)*r;if(vn(x*.16+5,z*.16+5)<.42||!open(x,z))continue;d.position.set(x,0,z);d.rotation.y=A*5;d.scale.setScalar(.7+R(i+.9)*.95);d.updateMatrix();m.setMatrixAt(k,d.matrix);m.setColorAt(k++,c.set([0x7cc24a,0x97d05a,0x6bb144,0xb4d56c][i%4]))}
 m.count=k;m.receiveShadow=!LOWEND;m.frustumCulled=false;scene.add(m)})();
/* --- אור: שמש חמה ונמוכה יותר, צללים ארוכים וחדים שהולכים עם הילד --- */
sun.color.set(0xffdda0);sun.intensity=2.45;(function(){var q=sun.shadow.camera,r=LOWEND?30:38;q.left=q.bottom=-r;q.right=q.top=r;q.updateProjectionMatrix();if(!LOWEND){sun.shadow.mapSize.set(2048,2048);if(sun.shadow.map){sun.shadow.map.dispose();sun.shadow.map=null}}sun.shadow.radius=4;sun.shadow.normalBias=.35})();
scene.traverse(function(o){if(o.isHemisphereLight){o.color.set(0xd6ecff);o.groundColor.set(0xa8b46a);o.intensity=.75}});
window.sunFollow=function(x,z){var s=2,a=Math.round(x/s)*s,b=Math.round(z/s)*s;if(sun.target.position.x!==a||sun.target.position.z!==b){sun.target.position.set(a,0,b);sun.position.set(44+a,40,30+b);sun.target.updateMatrixWorld()}};
if(!sun.target.parent)scene.add(sun.target);
/* --- חיצים על האדמה, מהילד אל היעד --- */
var arrows=[];(function(){var s=new W.Shape();s.moveTo(-.62,-.42);s.lineTo(0,.12);s.lineTo(.62,-.42);s.lineTo(.62,-.02);s.lineTo(0,.52);s.lineTo(-.62,-.02);s.closePath();var g=new W.ShapeGeometry(s);g.rotateX(-Math.PI/2);
 for(var i=0;i<9;i++){var m=new W.Mesh(g,new W.MeshBasicMaterial({color:0xffb31a,transparent:true,opacity:.9,depthWrite:false,toneMapped:false}));m.visible=false;m.renderOrder=2;scene.add(m);arrows.push(m)}})();
function tickArrows(){var t=playing&&started&&!uiBlocked()&&!onBridge?missionTarget():null,dx,dz,D;if(t){dx=t.x-playerPos.x;dz=t.z-playerPos.z;D=Math.hypot(dx,dz)}
 arrows.forEach(function(m,i){var k=(i+(T*1.1)%1)*1.55+2.2;if(!t||D<5||k>D-2.4){m.visible=false;return}m.visible=true;m.position.set(playerPos.x+dx/D*k,.075,playerPos.z+dz/D*k);m.rotation.y=Math.atan2(-dx,-dz);m.material.opacity=.92*Math.min(1,(k-2.2)/1.2)*Math.max(0,1-k/17)})}
/* --- אבק קטן מתחת לרגליים כשרצים --- */
var dust=[],dn=0,da=0;(function(){var c=canvas(64,64),g=c.getContext('2d'),q=g.createRadialGradient(32,32,2,32,32,30);q.addColorStop(0,'rgba(255,246,222,.85)');q.addColorStop(1,'rgba(255,246,222,0)');g.fillStyle=q;g.fillRect(0,0,64,64);var t=tex(c);for(var i=0;i<10;i++){var s=new W.Sprite(new W.SpriteMaterial({map:t,transparent:true,depthWrite:false,opacity:0}));s.visible=false;scene.add(s);dust.push({s:s,t:9})}})();
function tickDust(dt){da+=dt;if(moving&&playing&&!uiBlocked()&&da>.13&&jumpT<0){da=0;var p=dust[dn++%10];p.t=0;p.s.position.set(playerPos.x-Math.sin(playerAngle)*.5+(Math.random()-.5)*.5,player.position.y+.16,playerPos.z-Math.cos(playerAngle)*.5+(Math.random()-.5)*.5)}
 dust.forEach(function(p){if(p.t>.7){p.s.visible=false;return}p.t+=dt;p.s.visible=true;var k=p.t/.7;p.s.scale.setScalar(.4+k*1.1);p.s.material.opacity=.6*(1-k);p.s.position.y+=dt*.5})}
/* סימני השאלה מעל הילדים לא מכסים את המסך כשהם קרובים למצלמה */
function tickBadges(){if(window.LIVE)LIVE.kids.forEach(function(k){if(!k.b)return;var d=Math.hypot(k.g.position.x-camera.position.x,k.g.position.z-camera.position.z);k.b.scale.setScalar(1.7*Math.max(.001,Math.min(1,(d-3.5)/8)))})}
var w1=window.worldTick;window.worldTick=function(dt){w1(dt);T+=dt;wind.value=T;tickArrows();tickDust(dt);tickBadges()};
})();
