import sys,glob,os,json,re,numpy as np,soundfile as sf,torch,librosa
import ph
from ash import heard,score;from tidy import tidy
from lat import items
OUT='fin';os.makedirs(OUT,exist_ok=True);RF=OUT+'/r.json';R=json.load(open(RF)) if os.path.exists(RF) else {'_done':[]};D=set(R['_done'])
def ht(z,sr): # צלילים עם זמן
    pad=.25;y=np.concatenate([np.zeros(int(pad*sr)),z,np.zeros(int(.35*sr))]);a=librosa.resample(y,orig_sr=sr,target_sr=16000);a=(a-a.mean())/(a.std()+1e-7)
    with torch.no_grad():i=ph.M(torch.tensor(a.astype(np.float32))[None]).logits[0].argmax(-1).tolist()
    o=[];p=-1
    for t,x in enumerate(i):
        if x!=p and ph.V[x] not in('<pad>','<s>','</s>'):
            for q in heard(ph.V[x]):o.append((q,t*.02-pad))
        p=x
    return o
VW=set('aeiou')
def one(x,f):
    a,s=sf.read(f);v=x['es'][-1];z,_=tidy(a,s,'V');h=ht(z,s);H=[q for q,_ in h]
    if len(H)<4:return
    n=len(x['es']);full=score(x['E']+x['es'],H);best=max((score(x['es'],H[-m:]),m) for m in(n-1,n,n+1) if 0<m<len(H));q=round(min(full+.12,best[0]),2)
    if x['k'] in R and R[x['k']][0]>=q:return
    m=best[1];t0=h[-m][1];h0=int(.005*s)
    # נקודת החיתוך: המקום השקט ביותר ב־170 מ״ש שלפני הצליל הראשון
    e=np.array([np.sqrt(np.mean(z[i:i+h0]**2)+1e-12) for i in range(0,len(z)-h0,h0)]);b=int(t0*s/h0);lo=max(0,b-34);c=lo+int(np.argmin(np.convolve(e,np.ones(4)/4,'same')[lo:b+2]));
    sy=z[c*h0:].copy();g=min(int(.008*s),len(sy)//5);sy[:g]*=np.linspace(0,1,g)
    if x['sh']: # שווא: רק העיצור
        w=[t for (p,t) in h[-m:] if p in VW];tv=(w[0] if w else t0+.08)-c*h0/s+.035;tv=max(.07,tv)
        def ct(y,T):
            y=y[:int(T*s)].copy();g=int(.03*s);y[-g:]*=np.cos(np.linspace(0,np.pi/2,g))**2;return y
        z=ct(z,c*h0/s+tv);sy=ct(sy,tv)
    i=items.index(x);sf.write(f'{OUT}/f{i:03d}.wav',z,s);sf.write(f'{OUT}/s{i:03d}.wav',sy,s);R[x['k']]=[q,i,''.join(x['E']+x['es']),''.join(H),round(len(sy)/s,2),f]
if __name__=='__main__':
    A={k:t for k,t in json.load(open('Akey.json')).items()};by={x['k']:x for x in items}
    J=[(x,f'{d}/{k}.wav') for d in('a1','a2','a3') for k,t in A.items() for x in [by.get(t)] if x and 'בֵייס' not in t and os.path.exists(f'{d}/{k}.wav')]
    J+=[(items[int(os.path.basename(f)[1:4])],f) for d in('h1','g5','h2','h3') for f in sorted(glob.glob(d+'/*.wav'))]
    for n,(x,f) in enumerate(J):
        if f in D:continue
        one(x,f);D.add(f)
        if n%25==0:R['_done']=sorted(D);json.dump(R,open(RF,'w'),ensure_ascii=False)
    R['_done']=sorted(D);json.dump(R,open(RF,'w'),ensure_ascii=False);V=[(v[0],k,v[2],v[3],v[4]) for k,v in R.items() if k!='_done'];print(len(V),[sum(v[0]>=q for v in V) for q in(.95,.85,.8,.7,.6)]);[print(*v) for v in sorted(V)[:30]]
