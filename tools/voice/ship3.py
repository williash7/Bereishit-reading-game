import json,os,glob,hashlib,subprocess,re,numpy as np,soundfile as sf
from lat import items;from tidy import tidy,last
R0='/home/claude/bereishit-reading-game/';V=R0+'assets/voice/'
F=json.load(open('fin2/r.json'));R=json.load(open('ash/r.json'));I=json.load(open('inv2.json'));BK=json.load(open('Bkey.json'));K=json.load(open('K.json'));L=dict(json.load(open('L.json')));old=json.load(open(V+'list.json'))['k'];M=json.load(open('mm/r.json'))
OK={'s012','s026','s059','s083','s123','s150','s159','s161','s171','s175','s148','s061','s075','s181','s191','s192','s184','s193'};BAD=set()
src={};G=[]
def add(g,k,f):src[k]=f;g.append(k)
sent=[]
for k,t in K.items():
    if t in old and os.path.exists(f'ts/{k}.wav'):add(sent,t,f'ts/{k}.wav')
    elif k in M and k not in BAD and(M[k][0]>=.9 or k in OK):add(sent,t,f'mm/{k}.wav')
ch=[];sy=[];miss=[];alias={}
for i,x in enumerate(items):
    r=F.get(x['k'])
    if not r or r[0]<.75:miss.append(x['k']);continue
    add(ch,x['k'],f'fin2/f{i:03d}.wav')
    ln=sf.info(f'fin2/s{i:03d}.wav').duration
    if x['s'] in src:continue
    if 1:add(sy,x['s'],f'fin2/s{i:03d}.wav')
    else:alias.setdefault(x['s'],x['k'])
for x in items:
    if x['s'] not in src and x['s'] not in alias and x['k'] in src:alias[x['s']]=x['k']
sm=[s for s in dict.fromkeys(x['s'] for x in items) if s not in src]
HN={'בֵייס':0,'קוֹמַץ':1,'אַלֶף':2,'כוֹף':3,'שִׂין':5,'פַּתַח':6}
def half(n):
    a,s=sf.read(f'hn/n{n:02d}.wav');e=np.convolve(np.abs(a),np.ones(960)/960,'same');m=len(a)//2;w=int(.35*s);c=m-w+int(np.argmin(e[m-w:m+w]));z,_=tidy(a[:c],s,'F' if n in(0,1) else 'N');p=f'hn/h{n}.wav';sf.write(p,z,s);return p
nm=[]
for k in I['let']+I['pt']:
    q=k.replace('קוֹמֶץ','קוֹמַץ')
    if os.path.exists(f'nmz/{q}.wav'):add(nm,q,f'nmz/{q}.wav')
    elif q in HN:add(nm,q,half(HN[q]))
    elif k in R and R[k][0]>=.7 and q==k:add(nm,k,f'td/{R[k][4]}.wav')
wd=[]
for w in BK.values():
    if w in src or w in I['let'] or w in I['pt']:continue
    if w in R and R[w][0]>=.7:add(wd,w,f'td/{R[w][4]}.wav')
XX=json.load(open('x.json'));XX.pop('_t',None)
for _w,_f in XX.items():
    if _w in src:src[_w]=_f
    else:add(sent if ' ' in _w else wd,_w,_f)
tot=0;C={};[os.remove(f) for f in glob.glob(V+'*.mp3')+glob.glob(V+'ash/*')]
for k,f in src.items():
    a,s=sf.read(f);d=len(a)/s;af='apad=pad_len=1200' if d<.45 else 'loudnorm=I=-17:TP=-1.5,apad=pad_len=1200'
    if d<.45:
        act=a[np.abs(a)>.02*np.abs(a).max()];a=np.clip(a*min(.9/np.abs(a).max(),.17/np.sqrt(np.mean(act**2)+1e-9)),-.95,.95)
    sf.write('x.wav',a,s);h=hashlib.md5(open('x.wav','rb').read()+b'3').hexdigest()[:8];p=f'{V}{h}.mp3';subprocess.run(['ffmpeg','-loglevel','error','-y','-i','x.wav','-af',af,'-ar','24000','-ac','1','-b:a','64k',p],check=True);tot+=os.path.getsize(p);C[k]=h
k=dict(C);k.update({s:C[p] for s,p in alias.items() if s not in C and p in C})
k={q.replace('טֵיס','טֶס'):v for q,v in k.items()};ch,nm=[[q.replace('טֵיס','טֶס') for q in l] for l in(ch,nm)]
json.dump({'k':k,'g':[['הברות בשיטת החיידר',ch],['הברות לבד',sy],['אותיות ונקודות',nm],['מילים',wd],['משפטים',sent]]},open(V+'list.json','w'),ensure_ascii=False,separators=(',',':'))
j=[x for x in json.load(open(R0+'assets/list.json')) if '/voice/' not in x]+['assets/voice/'+h+'.mp3' for h in sorted(set(C.values()))];json.dump(j,open(R0+'assets/list.json','w'))
if os.path.exists(V+'ash.json'):os.remove(V+'ash.json')
print('ch',len(ch),'sy',len(sy),'alias',len(alias),'names',len(nm),'words',len(wd),'sent',len(sent),tot//1024,'KB');print(miss);print('syl missing',[s for s in sm if s not in alias]);print('names missing',[q for q in I['let']+I['pt'] if q.replace('קוֹמֶץ','קוֹמַץ') not in nm]);print('words missing',[w for w in BK.values() if w not in src and w.replace('קוֹמֶץ','קוֹמַץ') not in src])
