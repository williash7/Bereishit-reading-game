import re,json
R='/home/claude/bereishit-reading-game/'
N='\u05b0-\u05bc\u05c1\u05c2\u05c7'
SKIP={'שַׁבּוֹס שׁוֹלוֹם','עִיר מִצְווֹת','מוֹדֶה אֲנִי','סוֹפִית','מִצְאִי','הַשֵּׁם','דֶּלֶת'}
def split(t):return [x.strip(' ,') for x in re.split(r'[.!?:…]+',re.sub(r'[^\u0590-\u05ff .!?,:\-]','',t)) if x.strip(' ,')]
ONE='שָׁלוֹם נָכוֹן תַּפְרִיט קָדִימָה בַּחֲרוּ אֹסֶף חָבֵר חֲבֵרָה אַלּוּף אוֹצָר הָעִיר נִתְלַבֵּשׁ תִּתְחַדְּשׁוּ הַשּׁוּק מְצָא מִצְאִי זֶה נְחַפֵּשׂ תּוֹדָה'.split()
seg=[]
for f in ['index.html','games.js','world.js','build.js','market.js','journeys.js','siddur.js','fx.js']:
  for m in re.findall(r"'([^'\n]*["+N+r"][^'\n]*)'",open(R+f,encoding='utf8').read()):
    if '<' in m:continue
    for x in split(m):
      if ' ' not in x or x in SKIP or len(re.findall('['+N+']',x))<2:continue
      if re.search('סוֹפִית$|׳|־|^(נֵרוֹת|נֵירוֹ|קֻפַּ|סֵפֶר|סֵייפֶר|בֵּיי?[תס] הַ|קְרִיאַ|אֲרוֹן|טַלִּית|יַיִן|גַּן הָ|אֵלּוּ דְב|תִּקַּנְתָּ|תּוֹרָה צ|מוֹדֶה|נְטִילַת)',x):continue
      if x not in seg:seg.append(x)
seg+=[o for o in ONE if o not in seg]
def say(t):
  t=re.sub('([א-הז-ת][\u05bc\u05c1\u05c2]*)\u05b9(?!ו)',r'\1וֹ',t);t=re.sub('([א-ת][\u05bc\u05c1\u05c2]*)\u05bb(?!ו)',r'\1וּ',t)
  for a,b in [('מִלָּה','מִילָּה'),('כִּפּוֹת','כִּיפּוֹת'),('תְּפִלִּין','תְּפִילִּין'),('סִיַּמְנוּ','סִיַימְנוּ'),('כָּל ','כֹּל '),('קִבַּלְתֶּם','קִיבַּלְתֶּם'),('בָּתִּים','בָּתִּים'),('נִפְתְּחָה','נִפְתְּחָה'),('נִתֵּן','נִיתֵּן'),('מַתָּנָה','מַתָּנָה')]:t=t.replace(a,b)
  return t
q=re.compile('^(מָה|מִי|לְאָן|אֵיפֹה|אֵיזֶה (דְּלִי|כַּדּוּר|מַטְבֵּעַ|כּוֹכָב|פְּרִי)|אֶל אֵיזֶה|עַל אֵיזֶה|דֶּרֶךְ אֵיזֶה|בְּמָה|אֵיזוֹ אוֹת|רוֹאִים)')
out=[['s%03d'%i,say(x)+('?' if q.match(x) else '.' if re.search('(אֶת הָאוֹת|לַבַּיִת|לָעִיר)$',x) and 'נֵלֵךְ' not in x else '!')] for i,x in enumerate(seg)]
json.dump(out,open('L.json','w'),ensure_ascii=False,indent=0);json.dump({'s%03d'%i:x for i,x in enumerate(seg)},open('K.json','w'),ensure_ascii=False,indent=0)
print(len(out));print(' | '.join(t for _,t in out))
