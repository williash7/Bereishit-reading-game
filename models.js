/* ===== מודלי העיר מבלנדר: צללים ועומק אפויים בתוך המודל (מקור: tools/models.py) =====
   הבתים הפשוטים נבנים מיד, ומוחלפים כשהמודלים נטענים. אם הטעינה נכשלת, הכול ממשיך לעבוד. */
(function(){
if(!window.THREE||!renderer||!window.DecompressionStream||!window.fetch)return;
var G={},M=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.46,metalness:0});M.envMapIntensity=1;
function mesh(n,s){var m=new THREE.Mesh(G[n],M);m.castShadow=m.receiveShadow=true;if(s)m.scale.setScalar(s);return m}
function strip(g,keep){g.children.slice().forEach(function(c){if(c.isMesh&&!(keep&&keep(c)))g.remove(c)})}
function parse(b){var n=new DataView(b).getUint32(0,true),h=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n))),o0=4+n;
 Object.keys(h).forEach(function(k){var a=h[k],o=o0+a[0],v=a[1],g=new THREE.BufferGeometry(),q=a[3]/32760;
  var P=new Int16Array(b,o,v*4),p=new Float32Array(v*3);for(var i=0;i<v;i++){p[i*3]=P[i*4]*q;p[i*3+1]=P[i*4+1]*q;p[i*3+2]=P[i*4+2]*q}o+=v*8;
  var N=new Int8Array(b,o,v*4),nn=new Int8Array(v*4);nn.set(N);o+=v*4;var C=new Uint16Array(b,o,v*4),c=new Uint16Array(v*4);c.set(C);o+=v*8;
  g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('normal',new THREE.BufferAttribute(nn,4,true));
  var c3=new Uint16Array(v*3);for(i=0;i<v;i++){c3[i*3]=c[i*4];c3[i*3+1]=c[i*4+1];c3[i*3+2]=c[i*4+2]}g.setAttribute('color',new THREE.BufferAttribute(c3,3,true));
  var n3=new Int8Array(v*3);for(i=0;i<v;i++){n3[i*3]=nn[i*4];n3[i*3+1]=nn[i*4+1];n3[i*3+2]=nn[i*4+2]}g.setAttribute('normal',new THREE.BufferAttribute(n3,3,true));
  g.setIndex(new THREE.BufferAttribute(v>65535?new Uint32Array(b,o,a[2]):new Uint16Array(b,o,a[2]),1));g.computeBoundingSphere();G[k]=g})}
var VAR={0x2e7fc2:'1',0x2e9e5b:'2',0xff9d5c:'3',0x35b37e:'2',0xe2578c:'1',0x9b59b6:'2',0x9b6fe0:'2'};
function dress(g,kind,shirt){if(!G.boy1||g.userData.dressed)return g;var v=VAR[shirt]||'1',b=kind==='girl'?'girl':'boy',u=g.userData;if(!G[b+v])v='1';u.dressed=1;
 strip(g);g.add(mesh(b+v));[u.armL,u.armR].forEach(function(a){strip(a);a.add(mesh(b+'arm'+v))});[u.legL,u.legR].forEach(function(a){strip(a);a.add(mesh(b+'leg'))});
 u.armL.position.set(-.58,1.98,0);u.armR.position.set(.58,1.98,0);u.armL.rotation.z=-.16;u.armR.rotation.z=.16;return g}
function apply(){
 Object.keys(BUILDERS).forEach(function(k){if(G[k])BUILDERS[k]=function(g){g.add(mesh(k))}});
 houses.forEach(function(h){if(!G[h.kind])return;strip(h.g);h.g.add(mesh(h.kind))});
 scene.children.slice().forEach(function(g){if(!g.isGroup)return;var t=g.userData.what;if(!t)return;
  if(t==='mikdash'||t==='stall'||t==='station'||t==='lamp'||t==='bridge'){strip(g);g.add(mesh(t));if(t==='stall')g.children.slice().forEach(function(c){if(c.isSprite){g.remove(c);var p=makePic('🛒');p.position.set(0,6,0);g.add(p)}})}
  else if(t==='tree'){var s=g.userData.s;strip(g);var m=mesh(g.userData.i%3===1?'pine':'tree',s*.92);m.rotation.y=g.userData.i*1.7;g.add(m)}
  else if(t==='fountain'){strip(g,function(c){return c.material.roughness<.1});g.add(mesh('fountain'))}
  else if(t==='orchard'){strip(g);[[-2.2,-1.6],[2.2,-1.6],[0,1.8]].forEach(function(p,i){var m=mesh('fruit',1.05);m.position.set(p[0],0,p[1]);m.rotation.y=i*2;g.add(m)})}});
 trainCars.forEach(function(c,i){strip(c,function(x){return x.material.transparent});c.add(mesh(i?'wagon'+i:'loco'))});
 /* ילדים וכבשים */
 var mk0=makeChild;makeChild=function(kind,shirt,pants){return dress(mk0(kind,shirt,pants),kind,shirt)};
 [[player,gender],[friend,friendKind]].forEach(function(q){if(q[0]&&q[1]!=='alef')dress(q[0],q[1])});
 if(window.LIVE){LIVE.kids.forEach(function(k){dress(k.g,k.kind,k.shirt)});LIVE.sheep.forEach(function(s){strip(s.g);s.g.add(mesh('sheep',1.05))})}
 /* צל מתעדכן פעם בשתי תמונות: חוסך עבודה בטלפון */
 renderer.shadowMap.autoUpdate=false;renderer.shadowMap.needsUpdate=true;var n=0,r=renderer.render.bind(renderer);
 renderer.render=function(s,c){if(!(n++%(LOWEND?4:2)))renderer.shadowMap.needsUpdate=true;r(s,c)};window.modelsReady=true}
/* כמה כבר ירד, בשביל האחוזים במסך הטעינה */
function count(r,u){var L=window.LOADP;if(!L||!L.f[u])return r.body;var q=L.f[u],n=+r.headers.get('content-length');if(n>1e5&&!r.headers.get('content-encoding'))q[1]=n;return r.body.pipeThrough(new TransformStream({transform:function(c,k){q[0]+=c.byteLength;k.enqueue(c)}}))}
function load(u){return fetch(u).then(function(r){if(!r.ok)throw 0;return new Response(count(r,u).pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()}).then(parse)}
window.MD={G:G,M:M,mesh:mesh,load:load};
load('assets/models.dat').then(function(){apply();if(window.onModels)onModels()}).catch(function(e){try{console.warn('models',e)}catch(_){}});
})();
