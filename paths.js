/* ===== שבילים =====
   בבניית העיר בוחרים סוג שביל, ומעבירים אצבע על הדשא. מי שמתחיל על שביל קיים מאותו סוג, מוחק. חינם.
   השבילים נשמרים לכל ילד, ורואים אותם גם במשחק ובמפה. */
window.PATHS=(function(){
if(!window.THREE||!renderer||!window.BUILD)return null;
var KEY='bereishit.paths',P={},Q=2,MAX=1600;try{P=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
function save(){if(wiped)return;try{localStorage.setItem(KEY,JSON.stringify(P))}catch(e){}}
/* הציור של כל שביל. x = הקשר, s = גודל; נמשך ברצף בכל כיוון */
function rnd(i){var v=Math.sin(i*127.1+3.7)*43758.5;return v-Math.floor(v)}
var K={s:{edge:0xcfa565,n:'חוֹל',d:function(x,s){x.fillStyle='#efd9a4';x.fillRect(0,0,s,s);for(var i=0;i<260;i++){x.fillStyle=['#e2c488','#f8e8c0','#d9b878'][i%3];x.beginPath();x.arc(rnd(i)*s,rnd(i+400)*s,1+rnd(i+90)*2.6,0,7);x.fill()}}},
 e:{edge:0x8c98a3,n:'אֲבָנִים',d:function(x,s){x.fillStyle='#a5b0ba';x.fillRect(0,0,s,s);var n=4,c=s/n;for(var r=0;r<n;r++)for(var i=-1;i<=n;i++){var o=r%2*c/2,q=(r*5+((i+n)%n)*3)%5;x.fillStyle=['#dfe5ea','#cfd7de','#eaeef1','#d5cfc6','#c5d2dc'][q];rr(x,i*c+o+4,r*c+4,c-8,c-8,c*.3);x.fillStyle='#ffffff55';rr(x,i*c+o+10,r*c+8,c*.5,c*.18,c*.09)}}},
 b:{edge:0x8a4630,n:'לְבֵנִים',d:function(x,s){x.fillStyle='#e9c3a6';x.fillRect(0,0,s,s);var n=6,h=s/n,w=s/3;for(var r=0;r<n;r++)for(var i=-1;i<=3;i++){x.fillStyle=['#cf6b4a','#d97c58','#c25f42'][(r*2+(i+3)%3)%3];rr(x,i*w+r%2*w/2+3,r*h+3,w-6,h-6,6)}}},
 c:{edge:0x4a7fd0,n:'צִבְעוֹנִי',d:function(x,s){x.fillStyle='#fff6dc';x.fillRect(0,0,s,s);var n=4,c=s/n,C=['#ff8fb0','#ffd35c','#8fd0fb','#9be08a','#c3a6f7'];for(var r=0;r<n;r++)for(var i=0;i<n;i++){x.fillStyle=C[(r*2+i*3+(r*i)%2)%5];rr(x,i*c+4,r*c+4,c-8,c-8,14)}}}};
function rr(x,a,b,w,h,r){x.beginPath();x.moveTo(a+r,b);x.arcTo(a+w,b,a+w,b+h,r);x.arcTo(a+w,b+h,a,b+h,r);x.arcTo(a,b+h,a,b,r);x.arcTo(a,b,a+w,b,r);x.fill()}
function tex(k){var c=document.createElement('canvas');c.width=c.height=256;K[k].d(c.getContext('2d'),256);K[k].c=c;var t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;return t}
Object.keys(K).forEach(function(k){var q=K[k];q.top=new THREE.Mesh(new THREE.BufferGeometry(),new THREE.MeshStandardMaterial({map:tex(k),roughness:.85,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}));q.rim=new THREE.Mesh(new THREE.BufferGeometry(),new THREE.MeshStandardMaterial({color:q.edge,roughness:.95,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1}));[q.top,q.rim].forEach(function(m){m.receiveShadow=true;m.frustumCulled=false;m.visible=false;m.raycast=function(){};scene.add(m)})});
/* כל משבצת היא ריבוע; פינה שאין לה שכנים מתעגלת. השוליים הם אותה צורה, קצת גדולה יותר */
function shape(cs,k,g,y,V,U){var h=Q/2,D=[[1,1],[-1,1],[-1,-1],[1,-1]];cs.forEach(function(c){var x=c[0]*Q,z=c[1]*Q,pts=[];
 D.forEach(function(d,i){var nx=P[(c[0]+d[0])+','+c[1]],nz=P[c[0]+','+(c[1]+d[1])],ax=h+(nx?0:g),az=h+(nz?0:g),r=!nx&&!nz?.75+g:0;if(!r){pts.push([d[0]*ax,d[1]*az]);return}for(var j=0;j<=4;j++){var t=(i%2?1-j/4:j/4)*Math.PI/2;pts.push([d[0]*(ax-r+Math.cos(t)*r),d[1]*(az-r+Math.sin(t)*r)])}});
 for(var i=0;i<pts.length;i++){var a=pts[i],b=pts[(i+1)%pts.length];[[0,0],b,a].forEach(function(p){V.push(x+p[0],y,z+p[1]);U.push((x+p[0])/4,(z+p[1])/4)})}})}
function draw(){var by={};Object.keys(P).forEach(function(q){var c=q.split(',');(by[P[q]]=by[P[q]]||[]).push([+c[0],+c[1]])});
 Object.keys(K).forEach(function(k){var q=K[k],cs=by[k]||[];[[q.top,0,.07],[q.rim,.2,.045]].forEach(function(m){m[0].visible=!!cs.length;if(!cs.length)return;var V=[],U=[];shape(cs,k,m[1],m[2],V,U);var g=m[0].geometry;g.dispose();g=m[0].geometry=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(V,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));var N=new Float32Array(V.length);for(var i=1;i<N.length;i+=3)N[i]=1;g.setAttribute('normal',new THREE.BufferAttribute(N,3))})})}
/* לא על הפסים, לא במים ולא מתחת לבניין */
function ok(x,z){var q=Math.hypot(x,z);return!(q>41.2&&q<49)&&Math.hypot(x,z+3)>5.2&&Math.hypot(x+22,z+31)>6.4&&colliders.every(function(c){return Math.hypot(c.x-x,c.z-z)>c.r*.8})}
var cur='',last=null,erase=false,n=0,dirty=false;
function cell(gx,gz){var k=gx+','+gz;if(erase){if(P[k]){delete P[k];dirty=true;sfx(420,260,0,.07,.04)}return}if(P[k]===cur||!ok(gx*Q,gz*Q)||Object.keys(P).length>=MAX)return;P[k]=cur;dirty=true;n++;sfx(420+n%6*60,560+n%6*60,0,.07,.05)}
function down(p){if(!p)return;var g=[Math.round(p.x/Q),Math.round(p.z/Q)];last=g;erase=P[g[0]+','+g[1]]===cur;n=0;cell(g[0],g[1]);if(!dirty&&!erase&&!ok(g[0]*Q,g[1]*Q))chime([240,200]);flush()}
function move(p){if(!p||!last)return;var X=Math.round(p.x/Q),Z=Math.round(p.z/Q),i=0;while((last[0]!==X||last[1]!==Z)&&i++<200){var dx=X-last[0],dz=Z-last[1];if(Math.abs(dx)>=Math.abs(dz))last[0]+=dx>0?1:-1;else last[1]+=dz>0?1:-1;cell(last[0],last[1])}flush()}
function flush(){if(dirty){dirty=false;draw();last&&(last.ch=1)}}
function up(){if(last&&last.ch)save();last=null}
function mark(){[].forEach.call(document.querySelectorAll('.tray [data-act="bPath"]'),function(b){b.classList.toggle('arm',b.dataset.arg===cur)})}
function pick(k){cur=cur===k?'':k;mark();chime(cur?[523,659]:[520,390]);if(cur)speak('שְׁבִיל! הַעֲבִירוּ אֶצְבַּע עַל הַדֶּשֶׁא!')}
function tray(t){Object.keys(K).forEach(function(k){var b=document.createElement('button'),c=document.createElement('canvas');b.dataset.act='bPath';b.dataset.arg=k;b.className='fr3';b.setAttribute('aria-label','שביל');c.width=c.height=132;var x=c.getContext('2d');x.lineCap='round';x.lineWidth=52;x.strokeStyle='#'+K[k].edge.toString(16).padStart(6,'0');function l(){x.beginPath();x.moveTo(34,112);x.bezierCurveTo(30,60,104,78,98,24);x.stroke()}l();x.lineWidth=42;var p=x.createPattern(K[k].c,'repeat');p.setTransform&&p.setTransform(new DOMMatrix().scale(.3));x.strokeStyle=p;l();b.appendChild(c);b.insertAdjacentHTML('beforeend','<small>✎</small>');t.appendChild(b)});mark()}
draw();
return{on:function(){return!!cur},off:function(){if(cur){cur='';mark()}last=null},pick:pick,tray:tray,down:down,move:move,up:up,state:function(){return P},draw:draw}})();
