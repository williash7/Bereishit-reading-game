/* הקול של החבר: קבצים קצרים שהוכנו מראש (assets/voice), בלי ענן ובלי תשלום.
   משפט מורכב מחלקים שיש להם קובץ. אם חסר חלק, הקול של המכשיר אומר את המשפט כולו, כדי שלא יתערבבו שני קולות באמצע משפט. לכל היותר שני חלקים במשפט („מצא” + שם), כדי שהברות לא יורכבו למילים אחרות. */
(function(){
var MAP=null,buf={},src=null,ctx=null,run=0;
window.VOICE={on:true,ready:function(){return !!MAP},has:function(t){var p=parts(t);return !!p&&p.every(function(x){return !x||!x.say})},play:play,stop:stop,parts:parts,map:function(){return MAP},warm:warm};
fetch('assets/voice/list.json').then(function(r){return r.ok?r.json():null}).then(function(j){if(!j)return;MAP={};for(var k in j.k)MAP[norm(k)]=j.k[k]}).catch(function(){});
/* אותו סדר סימנים תמיד, בלי פיסוק */
function norm(t){return t.normalize('NFC').replace(/[^\u05d0-\u05ea\u05b0-\u05bc\u05c1\u05c2\u05c7\u05f3 ]/g,' ').replace(/([\u05b0-\u05bc\u05c1\u05c2\u05c7]+)/g,function(m){return m.split('').sort().join('')}).replace(/\s+/g,' ').trim()}
/* אותו צליל בכתיב אחר, כשהוא חלק ממילה: דגש שלא משנה את הצליל, חיריק וקובוץ בלי אם קריאה, ב רפה */
function same(w){if(/^[א-ת][\u05bc\u05c1]*\u05b6[\u05bc\u05c1]*ה$/.test(w)&&MAP[w.slice(0,-1)])return MAP[w.slice(0,-1)];var L=[w],v=w.replace(/([גדהזטילמנסצקרש])([\u05b0-\u05bb]*)\u05bc/g,'$1$2');L.push(v);if(/^[א-ת][^א-ת]*$/.test(v)){L.push(v+'י',v.replace('\u05bb','')+'ו\u05bc');}if(/^ב(?!\u05bc)[^א-ת]*(ו[\u05b9\u05bc]י?|י)?$/.test(v)){var b='ו'+v.slice(1);L.push(b,b+'י')}
 for(var i=1;i<L.length;i++){if(i===2&&!/\u05b4/.test(v)||i===3&&!/\u05bb/.test(v)&&!/^ב/.test(v))continue;var h=MAP[norm(L[i])];if(h)return h}return null}
/* כל משפט לחוד: או כולו בקול של המשחק, או null ואז המכשיר אומר אותו */
function one(s){var w=norm(s).split(' '),out=[],i=0;if(!w[0])return[];while(i<w.length){var j=w.length,hit=null;for(;j>i;j--){hit=MAP[w.slice(i,j).join(' ')]||(j===i+1?same(w[i]):null);if(hit)break}if(!hit)return null;out.push(hit);i=j;if(out.length>2)return null}return out}
function sents(t){return (t.match(/[^.!?:]+[.!?:]*/g)||[]).filter(function(s){return norm(s)})}
function parts(t){if(!MAP||!t)return null;var out=[],any=false,S=sents(t);S.forEach(function(s,i){var p=one(s);if(p){any=true;out=out.concat(p)}else out.push({say:s});if(i<S.length-1)out.push(0)});return any?out:null}
function ac(){try{ctx=AC=AC||new(window.AudioContext||window.webkitAudioContext)();if(ctx.state==='suspended')ctx.resume()}catch(e){}return ctx}
function get(f){return buf[f]||(buf[f]=fetch('assets/voice/'+f+'.mp3').then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()}).then(function(a){return new Promise(function(ok,no){ac().decodeAudioData(a,ok,no)})}).catch(function(e){delete buf[f];throw e}))}
function warm(t){var p=parts(t);if(p)p.forEach(function(f){if(f&&!f.say)get(f).catch(function(){})})}
function stop(){run++;if(src){try{src.onended=null;src.stop()}catch(e){}src=null}}
function play(t,done,device){var p=parts(t);if(!p||!ac())return false;stop();var id=run;
 Promise.all(p.map(function(f,i){return f&&!f.say?get(f).catch(function(){return{say:null}}):f})).then(function(B){if(id!==run)return;var i=0;
  (function next(){if(id!==run)return;if(i>=B.length){src=null;done&&done();return}var b=B[i++];if(!b){setTimeout(next,170);return}
   if('say' in b){if(b.say===null){stop();device(t,done);return}device(b.say,next);return}
   src=ctx.createBufferSource();src.buffer=b;src.onended=next;var g=ctx.createGain();g.gain.value=1;src.connect(g);g.connect(ctx.destination);src.start()})()});
 return true}
})();
