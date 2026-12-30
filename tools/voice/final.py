from splice import *;import pickle,shutil
from fix_ import xf
P,L,G=pickle.load(open('parts.pkl','rb'));O=pickle.load(open('sel.pkl','rb'));F=pickle.load(open('fix.pkl','rb'));C=json.load(open('cp/r.json'))
hr=lambda y:''.join(q for q,_ in ht(y,SR))
Z=lambda t:np.zeros(int(t*SR))
# שמות
tz=[c for c in O['צֵיירֵי'] if c[2]=='h2/p012.wav'][0][5];d=[t for q,t in ht(tz,SR) if q in'dtb'];
if len(d)>1:tz=tz[:int((d[-1]-.01)*SR)]
NM={k:O[k][0][5] for k in O if k[0]!='_' and k!='חֲטַף'};NM['צֵיירֵי']=tz;
T=[('cut',tz)]+[(c[2]+c[3],c[5]) for c in O['צֵיירֵי'][:4]];bz=[]
for n,y in T:
    for l in('בֵּייס','גִימֶל','מֶם'):
        h=ht(np.concatenate([lv(fade(y,o=.025)),Z(.05),lv(fade(O[l][0][5])),Z(.2),lv(G['בּוֹ'][0][2])]),SR);h=[q for q,_ in h];r=al('t s e I r e I'.split(),h[:-5]);bz.append((sum(1 for j,q in enumerate('t s e I r e I'.split()) if r[j] is None or h[r[j]]!=q),n,l,''.join(h)))
[print(b) for b in bz]
av={n:sum(b[0] for b in bz if b[1]==n) for n,_ in T};w=min(av,key=av.get);tz=dict(T)[w];print('tz',w,av)
NM={k:lv(fade(v,o=.04 if k=='צֵיירֵי' else .02)) for k,v in NM.items()};ch=lv(F['חֲטַף'])
def name(w):
    p=w.split(' ')
    return np.concatenate([ch,Z(.035),NM[p[1]]]) if len(p)==2 and p[0]=='חֲטַף' else NM[w]
# הברות
SY={}
for x in items:
    s=x['s']
    if s not in SY:
        r=C[x['k']];f=f"cp/s_{r[5]:03d}.wav";y=sf.read(f)[0];SY[s]=y[:-int(.03*SR)] if len(y)>.1*SR else y
kei=O['_כֵּי'][0][5];te=[t for q,t in ht(kei,SR) if q=='e'][0];ei=fade(kei[int((te+.02)*SR):],i=.018,o=.05)
OV={'גֵי':F['_גֵי'],'חֵי':O['_חֵי'][0][5],'כֵי':O['_חֵי'][2][5],'טֵי':F['_טֵי'],'תֵּי':F['_טֵי'],'כֵּי':kei,'קֵי':O['_כֵּי'][1][5],'לֵי':O['_לֵי'][0][5],'פֵי':O['_פֵי'][0][5],'אֵי':ei,'עֵי':ei}
for s,y in OV.items():
    if s in SY:SY[s]=fade(y,i=.004,o=.05)
sh={x['s']:x['sh'] for x in items}
for s in SY:
    d=len(SY[s])/SR
    if sh[s] and d>.3 or d>.75:
        c=[q for q in G[s] if q[3]<(.3 if sh[s] else .75)];print('long',s,round(d,2),[(q[0],q[3]) for q in c[:3]])
        SY[s]=c[0][2] if c else fade(SY[s][:int((.28 if sh[s] else .6)*SR)],o=.06)
    SY[s]=lv(SY[s],.1 if sh[s] else .14)
if os.path.exists('ref.pkl'):SY.update(pickle.load(open('ref.pkl','rb')))
HEI=1;NM['הֵי']=lv(SY['הֵי'],.13) # שם האות ה הוא בדיוק הצליל של צירי ה
for _w,_t in(('אַלֶף',.06),('דַלֶד',.06),('ווֹב',.03)):NM[_w]=lv(fade(NM[_w][int(_t*SR):],i=.012,o=.02)) # שאריות צליל מלפני האות
NM['ווֹב']=lv(fade(NM['ווֹב'][:int(.31*SR)],i=.006,o=.05)) # בהקלטה נוספה תנועה אחרי הוו (vovi)
NM['צֵיירֵי']=lv(fade(NM['צֵיירֵי'][:int(.56*SR)],i=.006,o=.05)) # סוף נקי, בלי ד קטנה
_t=sf.read('tes.wav')[0];NM['טֵיס']=lv(fade(_t,i=.004,o=.04)) # שם האות ט: tes
for _w,_f in(('לַמֶד','lam'),('צַדִיק','tza'),('שִׂין','sin')):NM[_w]=lv(fade(sf.read(f'nm_{_f}.wav')[0],i=.004,o=.04)) # הטעמה בהתחלה: LA-med, TZA-dik; sin
SOFT={'הֵי','אַלֶף','עַיִן'} # אותיות שמתחילות ברוך: רווח ארוך יותר, שהצדי של קומץ לא יידבק
os.makedirs('fin2',exist_ok=True);os.makedirs('nmz',exist_ok=True);R={'_done':[]}
for w in list(NM)+['חֲטַף קוֹמַץ','חֲטַף פַּתַח','חֲטַף סֶגוֹל']:sf.write(f'nmz/{w}.wav',np.concatenate([name(w),Z(.02)]),SR)
bad=[]
for i,x in enumerate(items):
    k=x['k'].split(',')[0].split(' ');z=np.concatenate([name(' '.join(k[:-1])),Z(.16 if k[-1] in SOFT else .05),NM[k[-1]],Z(.2),SY[x['s']],Z(.03)]);sf.write(f'fin2/f{i:03d}.wav',z,SR);sf.write(f'fin2/s{i:03d}.wav',SY[x['s']],SR);R[x['k']]=[1,i,'','',round(len(SY[x['s']])/SR,2),'']
json.dump(R,open('fin2/r.json','w'),ensure_ascii=False)
