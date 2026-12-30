/* שומר את המשחק במכשיר. קוד: קודם מהרשת, ואם אין — מהשמור. תמונות ומודלים: מהשמור, ומתעדכנים ברקע. */
var C='bereishit-57',CORE=['./','family.js','voice.js','qr.js','three.js','curriculum.js','icons.js','games.js','world.js','models.js','journeys.js','build.js','market.js','scenery.js','fx.js','hag.js','surp.js','point.js','time.js','places.js','amb.js','cmenu.js','prize.js','xw.js','carry.js','paths.js','siddur.js','manifest.webmanifest','assets/models.dat','assets/home.dat','assets/wear.dat','assets/market.dat','assets/rides.dat','assets/hero-p.jpg','assets/hero-l.jpg','assets/list.json','assets/voice/list.json'];
self.addEventListener('install',function(e){self.skipWaiting();e.waitUntil(caches.open(C).then(function(c){return c.addAll(CORE.map(function(u){return new Request(u,{cache:'reload'})}))}))});
self.addEventListener('activate',function(e){e.waitUntil(caches.keys().then(function(k){return Promise.all(k.filter(function(n){return n!==C}).map(function(n){return caches.delete(n)}))}).then(function(){return self.clients.claim()}))});
self.addEventListener('message',function(e){if(e.data!=='all')return;e.waitUntil(caches.open(C).then(function(c){return fetch('assets/list.json').then(function(r){return r.json()}).then(function(l){
 return l.reduce(function(p,u){return p.then(function(){return c.match(u).then(function(h){return h||c.add(u).catch(function(){})})})},Promise.resolve())})}).catch(function(){}))});
function save(q,r){if(r&&(r.status===200||r.type==='opaque')){var k=r.clone();caches.open(C).then(function(c){c.put(q,k)})}return r}
function old(q){return caches.match(q,{ignoreSearch:true}).then(function(h){return h||(q.mode==='navigate'?caches.match('./'):undefined)})}
self.addEventListener('fetch',function(e){var q=e.request,u=new URL(q.url);if(q.method!=='GET'||q.headers.has('range')||/\.mp4$/.test(u.pathname))return;
 var font=/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);if(u.origin!==location.origin&&!font)return;
 if(font||/\/assets\//.test(u.pathname)&&!/list\.json$/.test(u.pathname)){e.respondWith(caches.match(q).then(function(h){var n=fetch(q).then(function(r){return save(q,r)});if(h){n.catch(function(){});return h}return n}));return}
 e.respondWith(new Promise(function(ok,no){var done=0,t=setTimeout(function(){old(q).then(function(h){if(h&&!done){done=1;ok(h)}})},4000);
  fetch(q).then(function(r){save(q,r);clearTimeout(t);if(!done){done=1;ok(r)}}).catch(function(x){clearTimeout(t);old(q).then(function(h){if(!done){done=1;h?ok(h):no(x)}})})}))});
