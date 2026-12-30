import json,numpy as np,soundfile as sf,sys
from kk import k
V=sys.argv[1];P=json.load(open('wnP.json'));T=list(P);sel=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(len(T))
packs=[];cur=[];n=0;Z=[]
def flush():
    global cur,Z,n
    if not cur:return
    f=f'wn/P{V}{len(packs):02d}.wav';sf.write(f,np.concatenate(Z).astype('float32'),24000);packs.append([f,f'wp_{V}_{len(packs):02d}',cur]);cur=[];Z=[];n=0
for i in sel:
    q=P[T[i]].replace('g','ɡ');z,s=k.create(', '.join([q]*2)+'.',voice=V,speed=.82,is_phonemes=True);e=np.convolve(np.abs(z),np.ones(480)/480,'same');on=np.where(e>.02*e.max())[0];z=z[max(0,on[0]-800):on[-1]+1500]
    if n+len(z)>15*s:flush()
    pad=np.zeros(int(.45*s));Z+=[pad,z];cur.append([i,(n+len(pad))/s,(n+len(pad)+len(z))/s]);n+=len(pad)+len(z)
flush();json.dump([[a,b] for a,b,_ in packs],open('vl.json','w'));json.dump({b:c for _,b,c in packs},open(f'wp_{V}.json','w'));print(len(packs))
