/* ===== סידור: שלבים 25–28 לפי סדר „מבוא לקריאה”, אחרי שנלמדו כל האותיות והנקודות =====
   שמות הקודש על המסך רק בכתיב שאשר קבע: ה׳, א־לוהים, ש־די, צבא־ות, א־ל, אדנ־י. בקול: הַשֵּׁם, אֱלוֹקֵינוּ, קֵל. */
window.SIDDUR=(function(){
var L=[ /* שלב, כותרת, מילים */
[25,'מוֹדֶה אֲנִי','מוֹדֶה אֲנִי לְפָנֶיךָ מֶלֶךְ חַי וְקַיָּם שֶׁהֶחֱזַרְתָּ בִּי נִשְׁמָתִי בְּחֶמְלָה רַבָּה אֱמוּנָתֶךָ'],
[25,'תּוֹרָה צִוָּה','תּוֹרָה צִוָּה לָנוּ מֹשֶׁה מוֹרָשָׁה קְהִלַּת יַעֲקֹב'],
[25,'נְטִילַת יָדַיִם','בָּרוּךְ אַתָּה ה׳ אֱ־לֹהֵינוּ מֶלֶךְ הָעוֹלָם אֲשֶׁר קִדְּשָׁנוּ בְּמִצְוֹתָיו וְצִוָּנוּ עַל נְטִילַת יָדָיִם'],
[25,'הַמּוֹצִיא','בָּרוּךְ אַתָּה ה׳ אֱ־לֹהֵינוּ מֶלֶךְ הָעוֹלָם הַמּוֹצִיא לֶחֶם מִן הָאָרֶץ'],
[25,'אַשְׁרֵי','אַשְׁרֵי יוֹשְׁבֵי בֵיתֶךָ עוֹד יְהַלְלוּךָ סֶּלָה אַשְׁרֵי הָעָם שֶׁכָּכָה לּוֹ אַשְׁרֵי הָעָם שֶׁה׳ אֱ־לֹהָיו'],
[26,'אֵלּוּ דְבָרִים','אֵלּוּ דְבָרִים שֶׁאֵין לָהֶם שִׁעוּר הַפֵּאָה וְהַבִּכּוּרִים וְהָרֵאָיוֹן וּגְמִילוּת חֲסָדִים וְתַלְמוּד תּוֹרָה'],
[27,'שְׁמַע','שְׁמַע יִשְׂרָאֵל ה׳ אֱ־לֹהֵינוּ ה׳ אֶחָד בָּרוּךְ שֵׁם כְּבוֹד מַלְכוּתוֹ לְעוֹלָם וָעֶד וְאָהַבְתָּ אֵת ה׳ אֱ־לֹהֶיךָ בְּכָל לְבָבְךָ וּבְכָל נַפְשְׁךָ וּבְכָל מְאֹדֶךָ'],
[28,'אֵ־ל בָּרוּךְ','אֵ־ל בָּרוּךְ גְּדוֹל דֵּעָה הֵכִין וּפָעַל זָהֳרֵי חַמָּה'],
[28,'תִּקַּנְתָּ שַׁבָּת','תִּקַּנְתָּ שַׁבָּת רָצִיתָ קָרְבְּנוֹתֶיהָ']];
var SAY={'ה׳':'הַשֵּׁם','שֶׁה׳':'שֶׁהַשֵּׁם','אֱ־לֹהֵינוּ':'אֱלֹקֵינוּ','אֱ־לֹהֶיךָ':'אֱלֹקֶיךָ','אֱ־לֹהָיו':'אֱלֹקָיו','אֵ־ל':'קֵל','בְּמִצְוֹתָיו':'בְּמִצְווֹתָיו','בְּכָל':'בְּכוֹל','וּבְכָל':'וּבְכוֹל'},KEY='bereishit.siddur',done={};
try{done=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){}
function say1(w){var s=SAY[w];if(/כָל$/.test(w))return pron==='chabad'?s:w;if(/הַשֵּׁם$/.test(s||''))return s;return wordSay(s||w)}
function open(){return gatesOpen>=24&&gate===23||gatesOpen>24||done.on||(prog&&(prog['points23']||0)>0)}
function ok(i){return open()&&(i===0||done[i-1])}
var css=document.createElement('style');css.textContent='.sdl{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;margin-top:10px}.sdl button{position:relative;min-height:104px;border:3px solid #17324a;border-radius:22px;background:linear-gradient(#fffdf4,#ffedc2);box-shadow:0 6px 0 #17324a;font:700 clamp(25px,6.4vw,36px)/1.35 "Frank Ruhl Libre","Heebo",serif;color:#17324a;padding:12px 8px}.sdl .lock{filter:grayscale(.8);opacity:.6}.sdl em{position:absolute;left:4px;top:-8px;font-style:normal;font-size:32px;line-height:1}'+
'.sdp{background:linear-gradient(90deg,#f3dfae,#fffaf0 6%,#fffaf0 94%,#f3dfae);border:3px solid #8a5a33;border-radius:22px;padding:18px 14px 22px;margin-top:10px;display:flex;flex-wrap:wrap;gap:6px 8px;justify-content:center;direction:rtl;box-shadow:inset 0 0 26px #d9b77a88}.sdp button{border:0;background:none;box-shadow:none;border-radius:16px;min-height:0;padding:2px 9px 10px;font:700 clamp(34px,9.4vw,60px)/1.45 "Frank Ruhl Libre","Heebo",serif;color:#17324a}.sdp .r{background:#d6f5dd}.sdp .c{background:#ffe27a;box-shadow:0 0 0 4px #ffc400}.sdp .no{animation:sh .4s}';document.head.appendChild(css);
var cur=null,at=0,all=null;
function list(){all=null;openPanel(panelHead('📖')+'<div class="sdl">'+L.map(function(x,i){return '<button data-act="sdOpen" data-arg="'+i+'" class="'+(ok(i)?'':'lock')+'">'+(done[i]?'<em>⭐</em>':ok(i)?'':'<em>🔒</em>')+x[1]+'</button>'}).join('')+'</div>',started&&!menuOpen?panelReturn||'world':'menu');speak('קוֹרְאִים בַּסִּדּוּר!')}
function show(i){if(!ok(i)){speak('עוֹד נָעוּל!');return}cur=i;at=0;var w=L[i][2].split(' ');openPanel(panelHead('📖')+'<div class="center"><button class="listen" data-act="sdAll">🔊</button></div><div class="sdp" id="sdp">'+w.map(function(q,k){return '<button data-act="sdWord" data-arg="'+k+'"'+(k?'':' class="c"')+'>'+q+'</button>'}).join('')+'</div><p class="feedback" id="sdF"></p>',panelReturn);speak('קִרְאוּ מִלָּה, וְגְעוּ בָּהּ!')}
function word(k,b){k=+k;var bs=$('sdp').children,w=L[cur][2].split(' ');all=null;speak(say1(w[k]));if(k!==at)return;b.className='r';at++;if(at<w.length){bs[at].className='c';if(at%4===0)bs[at].scrollIntoView({block:'center',behavior:'smooth'});return}
 var first=!done[cur],me=cur;done[cur]=1;done.on=1;try{localStorage.setItem(KEY,JSON.stringify(done))}catch(e){}setTimeout(function(){if(cur!==me||!panelOpen||!$('sdp'))return;$('sdF').textContent='⭐⭐⭐';confetti();earn(first?10:3);speak('יָפֶה מְאֹד! קְרָאתֶם בַּסִּדּוּר!',function(){if(cur===me&&$('sdp'))setTimeout(list,700)})},1500)}
/* אלף קורא הכול, מילה אחרי מילה, והמילה מוארת */
function read(){var w=L[cur][2].split(' '),me=all={},i=0;function n(){if(all!==me||!$('sdp'))return;[].forEach.call($('sdp').children,function(b,k){b.style.outline=k===i?'5px solid #2e9e5b':''});if(i>=w.length)return;var g=[];sayNow(say1(w[i++]),n)}spkQ=[];n()}
function gates(){var o=open();return [25,26,27,28].map(function(s){var a=L.map(function(x,i){return[x,i]}).filter(function(q){return q[0][0]===s}),f=o&&ok(a[0][1]),d=a.every(function(q){return done[q[1]]});return '<button class="gate '+(f?'open':'locked')+'" data-act="'+(f?'sdList':'lockedGate')+'"><span class="ex" style="font-size:30px">📖</span>'+(d?'⭐':f?'▶':'🔒')+'</button>'}).join('')}
function act(a,arg,b){if(a==='sdList')list();else if(a==='sdOpen')show(+arg);else if(a==='sdWord')word(arg,b);else if(a==='sdAll')read();else return false;return true}
return{list:list,act:act,gates:gates,open:open,L:L,say:say1}})();
