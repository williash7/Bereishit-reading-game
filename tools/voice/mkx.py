# קבצים נוספים: xw/*.wav + x.json (טקסט → קובץ)
from splice import *
import subprocess
V='/home/claude/bereishit-reading-game/assets/voice/';L=json.load(open(V+'list.json'))['k'];os.makedirs('xw',exist_ok=True);X={};CN=[0]
import re as _re
_n=lambda t:_re.sub('[\u05b0-\u05c7]+',lambda m:''.join(sorted(m.group())),t)
L={**{_n(q):v for q,v in L.items()},**L}
def clip(t):
    t=t if t in L else _n(t)
    subprocess.run(['ffmpeg','-v','error','-y','-i',V+L[t]+'.mp3','-ar',str(SR),'-ac','1','/tmp/c.wav']);a=sf.read('/tmp/c.wav')[0];e=np.convolve(np.abs(a),np.ones(240)/240,'same');on=np.where(e>.03*e.max())[0];return fade(a[max(0,on[0]-300):on[-1]+500],o=.03)
def put(t,z,lvl=.13):CN[0]+=1;f=f'xw/{CN[0]:03d}.wav';sf.write(f,np.concatenate([lv(fade(z,o=.04),lvl),np.zeros(int(.03*SR))]),SR);X[t]=f
def join(*w):
    z=clip(w[0]);z=fade(z[:int(.24*SR)],o=.03) if len(w)==2 else z
    return np.concatenate([lv(z)]+[lv(clip(q)) for q in w[1:]])
for t,w in {'הַחַלּוֹ':('הַ','חַלּוֹ'),'הַיּוֹינוֹ':('הַ','יוֹינוֹ'),'הַתַּפּוּחַ':('הַ','תַּפּוּחַ'),'הוֹרַכֶּבֶס':('הוֹ','רַכֶּבֶס'),'הַיֶּלֶד':('הַ','יֶלֶד'),'בּוֹאוֹ':('בּוֹ','אוֹ'),'לַבַּיִס':('לַ','בַּיִס')}.items():put(t,join(*w))
for t,f in {'בַּחַג':'wd200_0','בַּגַּן':'wd204_1','שׁוֹר':'wd305_1','חוֹדוֹשׁ':'wd306_2','לְשַׁבּוֹס':'wd207_1','גְּדוֹילוֹ':'wd208_2','קְדוֹישׁוֹ':'wd209_1','לַגַּן':'wd214_1'}.items():put(t,sf.read(f'wc/{f}.wav')[0])
z,s=sf.read('ts/s176.wav');put('זֶה',z[int(.02*s):int(.47*s)])
for t,r in json.load(open('rd.json')).items():
    if r[0]>=.74:put(t,sf.read(r[1])[0],.12)
    else:print('skip',t,r)
for t,r in json.load(open('rn.json')).items():
    if r[0]>=.7:put(t,sf.read(r[1])[0],.12)
for t,r in json.load(open('ro.json')).items():put(t,sf.read(r[1])[0],.12)
for t,r in json.load(open('rp.json')).items():
    f={'שַׁיִשׁ':'sh1.wav','פַּח':'pach25.wav'}.get(t,r[1]);put(t,sf.read(f)[0],.12)
for t,r in json.load(open('rv.json')).items():put(t,sf.read({'אָבַד לִי':'avad1.wav','אָבְדָה לִי':'avad2.wav','אָבְדוּ לִי':'avad3.wav'}.get(t,r[1]))[0],.12)
for t,r in json.load(open('ru.json')).items():put(t,sf.read(r[1])[0],.12)
for t,r in json.load(open('rs.json')).items():put(t,sf.read(r[1])[0],.12)
put('כְּלֵי מִטְבּוֹח',sf.read('vc/rq300_em_alex.wav')[0],.12)
_s=sf.read('tes.wav')[0];_h=clip('חִי');_t=clip('טַ');_n=int(.03*SR);_t=fade(_t[:int(.26*SR)],o=.03);_e=_s[-int(.17*SR):]
_z=np.concatenate([lv(fade(_h[:int(.3*SR)],o=.03)),np.zeros(int(.03*SR)),lv(_t)[:-_n],lv(_t)[-_n:]*np.linspace(1,0,_n)+_e[:_n]*np.linspace(0,1,_n)*.6,_e[_n:]*.6]);put('חִתַּס',_z)
for t,r in json.load(open('sdr2.json')).items():
    if t not in('שְׁלָאס מֶם','כָּל הַכָּבוֹד'):put(t,sf.read(r[1])[0],.12)
_m=clip('מֶם');_mt=_m[-int(.13*SR):]
def chain(*w):
    o=[]
    for i,q in enumerate(w):
        if q=='_s':z=_s[-int(.17*SR):]*.6
        elif q=='_m':z=_mt
        else:
            z=lv(clip(q));sh='\u05b0' in q;last=i==len(w)-1 or w[i+1][0]=='_';z=z[:int((.17 if sh else .34 if last else .24)*SR)]
        n=int(.022*SR);z=z.copy();z[:n//2]*=np.linspace(0,1,n//2);z[-n:]*=np.linspace(1,0,n);o.append(z)
    n=int(.012*SR);y=o[0]
    for z in o[1:]:y=np.concatenate([y[:-n],y[-n:]+z[:n],z[n:]])
    return y
for t,w in {'מֶלֶךְ':('מֶ','לֶ','כְ'),'לוֹנוּ':('לוֹ','נוּ'),'בּוֹרוּךְ':('בּוֹ','רוּ','כְ'),'אֵיס':('אֵי','_s'),'עוֹיד':('עוֹי','דְ'),'אַשְׁרֵי':('אַ','שְׁ','רֵי'),'הוֹאוֹרֶץ':('הוֹ','אוֹ','רֶ','צְ'),'הוֹעוֹילוֹם':('הוֹ','עוֹי','לוֹ','_m'),'הוֹעוֹם':('הוֹ','עוֹ','_m')}.items():put(t,chain(*w))
_z=chain('שְׁ','לוֹ','_s');put('שְׁלָאס מֶם',np.concatenate([_z,np.zeros(int(.09*SR)),lv(_m)]))
# מילים לשלבים הראשונים וחלקי המילים של הרכבת
for t,r in json.load(open('wnR.json')).items():put(t,sf.read(r[1])[0],.12)
for t,w in {'חַד':('חַ','דְ'),'כוֹם':('כוֹ','_m'),'חֶם':('חֶ','_m'),'חֶמְ':('חֶ','_m'),'הֵיב':('הֵי','וְ'),'הוֹב':('הוֹ','וְ'),'חוֹג':('חוֹ','גְ'),'אֵיד':('אֵי','דְ'),'הֵיד':('הֵי','דְ'),'כּוֹךְ':('כּוֹ','כְ'),'טַח':('טַ','חְ'),'דִּיק':('דִי','קְ'),'רֶד':('רֶ','דְ'),'רֶץ':('רֶ','צְ'),'חוֹיט':('חוֹי','טְ'),'צִיס':('צִי','_s'),'צִיץ':('צִי','צְ'),'הַב':('הַ','וְ'),'מִגְ':('מִי','גְ'),'יִם':('יִי','_m'),'טְלֶה':('טְ','לֶ'),'בִּנְ':('בִּי','נְ'),'גֵין':('גֵי','נְ'),'סֶף':('סֶ','פְ'),'דֶר':('דֶ','רְ')}.items():
    try:put(t,chain(*w))
    except KeyError as e:print('chain?',t,e)
for t,w in {'סֵּיא':'סֵי','בִיא':'וִי','ווֹו':'ווֹב'}.items():put(t,clip(w))
for t,w in {'בּוֹכוֹ':('בּוֹ','כוֹ')}.items():put(t,join(*w))
# קול א לכל המשפטים, וקול ב לילדים הבוכים
for t,r in json.load(open('ka.json')).items():put(t,sf.read(r[1])[0],.12)
json.dump(X,open('x.json','w'),ensure_ascii=False)
a=sf.read('nmz/טֵיס.wav')[0];b=sf.read('nmz/חֶס.wav')[0];c=int(.105*SR);d=int(.172*SR);n=int(.012*SR);k=np.linspace(0,1,n)
T=np.concatenate([a[:c-n],a[c-n:c]*(1-k)+b[d-n:d]*k,b[d:]]);sf.write('tes.wav',T,SR);put('_t',T);y=sf.read(X['_t'])[0]
print('tes',''.join(q for q,_ in ht(np.concatenate([np.zeros(2400),y]),SR)),len(T)/SR)
for t,f in X.items():
    y=sf.read(f)[0];print(t,''.join(q for q,_ in ht(np.concatenate([np.zeros(2400),y]),SR)),round(len(y)/SR,2)) if ' ' not in t else 0
