# python judge.py  : בודק צליל־צליל את ההברות, האותיות והמילים, וחותך
import os,sys,glob,json,numpy as np,soundfile as sf,torch,librosa
from ash import *
import ph
AK=json.load(open('Akey.json'));BK=json.load(open('Bkey.json'))
R=json.load(open('ash/r.json')) if os.path.exists('ash/r.json') else {};os.makedirs('ash',exist_ok=True);DONE=set(R.get('_done',[]))
def segs(a,sr,gap):
    h=int(.01*sr);e=np.sqrt(np.convolve(a**2,np.ones(int(.03*sr))/int(.03*sr),'same'))[::h];on=e>max(.01,e.max()*.03);o=[];i=0
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and on[j:j+gap].any():j+=1
            if j-i>9:o.append((i*h,min(len(a),j*h)))
            i=j
        else:i+=1
    return o
def hear(z,sr):
    z=np.concatenate([np.zeros(int(.25*sr)),z,np.zeros(int(.35*sr))]);sf.write('_h.wav',z,sr);return heard(ph.hear('_h.wav'))
def put(key,e,z,sr,tail=None):
    h=hear(z,sr);s=score(e,h)
    if tail:s=round(min(s+.05,max(score(tail,h[-n:]) if n else 0 for n in(len(tail)-1,len(tail),len(tail)+1))),2)
    if key not in R or s>R[key][0]:
        n='x%05d'%(abs(hash(key))%99999);R[key]=[s,round(len(z)/sr,2),''.join(e),''.join(h),n];sf.write(f'ash/{n}.wav',z,sr)
for d in sorted(glob.glob('w[0-9]')+glob.glob('a[0-9]')):
    for f in sorted(glob.glob(d+'/*.wav')):
        if f in DONE:continue
        a,sr=sf.read(f);k=os.path.basename(f)[:-4]
        if d[0]=='w':
            K=k.split('_')[0].split('+')
            for g in(18,12,8):
                S=segs(a,sr,g)
                if len(S)>=len(K):break
            if len(S)>=len(K):
                for q,s in zip(K,S):put(BK[q],exp(BK[q]),a[max(0,s[0]-700):s[1]+1500],sr)
        else:
            t=AK[k];nm,sy=t.split(', ');E=exp(nm);es=exp(sy)
            if re.fullmatch('[א-ת][\u05bc\u05c1]*\u05b0',sy):es=es+['e']
            S=segs(a,sr,30)
            if not S:continue
            full=a[max(0,S[0][0]-700):S[-1][1]+1500];put(t,E+es,full,sr,es)
            for g in(14,9,6,4):
                s2=segs(a,sr,g)
                if len(s2)>=2:break
            if len(s2)>=2:
                s=s2[-1];put(sy,es,a[max(0,s[0]-500):s[1]+1500],sr)
        DONE.add(f);R['_done']=sorted(DONE)
        if len(DONE)%20==0:json.dump(R,open('ash/r.json','w'),ensure_ascii=False)
json.dump(R,open('ash/r.json','w'),ensure_ascii=False)
V=[(k,v) for k,v in R.items() if k!='_done'];print(len(V),[sum(v[0]>=q for _,v in V) for q in(1,.9,.8,.7,.6,.5)])
for kind,f in(('ch',lambda k:', ' in k),('oth',lambda k:', ' not in k)):
    L=sorted([(v[0],k,v[2],v[3],v[1]) for k,v in V if f(k)]);print(kind,len(L));[print(*x) for x in L[:35]];print('--');[print(*x) for x in L[len(L)//2:len(L)//2+12]]
