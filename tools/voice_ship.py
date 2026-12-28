import json,os,re,hashlib,subprocess,numpy as np,soundfile as sf,glob,difflib
R0='/home/claude/bereishit-reading-game/';K=json.load(open('K.json'));L=dict(json.load(open('L.json')))
OK=json.load(open('ok.json')) if os.path.exists('ok.json') else [];NO=json.load(open('no.json')) if os.path.exists('no.json') else []
def T(a,s=24000,L=None):
    e=np.sqrt(np.convolve(a**2,np.ones(720)/720,'same'));i=np.where(e>max(.01,e.max()*.03))[0];z=a[max(0,i[0]-700):i[-1]+2000].copy();f=min(480,len(z)//4);z[:f]*=np.linspace(0,1,f);z[-1200:]*=np.linspace(1,0,1200);return z
best={}
for d in('tr','g3','cut','e_v3','g1','e_he'):
    for k,r in json.load(open(d+'/r.json')).items():
        q=r[0]
        n=len(re.sub('[^א-ת]','',L[k]));dur=r[1]
        if dur>1.4+n*.13:q-=.12 # זנב חשוד
        if k not in best or q>best[k][0]:best[k]=[q,d,r[2]]
os.makedirs(R0+'assets/voice',exist_ok=True);[os.remove(f) for f in glob.glob(R0+'assets/voice/*.mp3')]
out={};tot=0
for k in K:
    b=best.get(k)
    if k in NO or not b or(b[0]<.9 and k not in OK):continue
    a,s=sf.read(f'{b[1]}/{k}.wav');sf.write('x.wav',T(a),s);h=hashlib.md5(open('x.wav','rb').read()).hexdigest()[:8];p=R0+f'assets/voice/{h}.mp3'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i','x.wav','-af','loudnorm=I=-17:TP=-1.5','-ar','24000','-ac','1','-b:a','48k',p],check=True);tot+=os.path.getsize(p);out[K[k]]=h
json.dump({'k':out},open(R0+'assets/voice/list.json','w'),ensure_ascii=False,indent=0)
j=[x for x in json.load(open(R0+'assets/list.json')) if '/voice/' not in x]+[f'assets/voice/{h}.mp3' for h in sorted(set(out.values()))];json.dump(j,open(R0+'assets/list.json','w'))
print(len(out),tot//1024,'KB');print('LOW',[(k,L[k],round(best[k][0],2),best[k][2]) for k in K if K[k] not in out])
