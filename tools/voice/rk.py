# איזה r ואיזה כ' נשמעים: גרוניים (ישראלי) או מתגלגלים
import sys,glob,json,torch,numpy as np,librosa
from ph import M,V
I={v:k for k,v in V.items()};UV=[I[x] for x in('ʁ','ʀ','ɣ','ɣ') if x in I];TR=[I[x] for x in('r','ɾ','rː','ɹ') if x in I];XX=[I[x] for x in('x','χ') if x in I];OT=[I[x] for x in('k','h','ç','kh','ɡ') if x in I]
def rk(f,a=None,s=None):
    if a is None:a,_=librosa.load(f,sr=16000)
    a=(a-a.mean())/(a.std()+1e-7)
    with torch.no_grad():p=M(torch.tensor(a,dtype=torch.float32)[None]).logits[0].softmax(-1).numpy()
    u=p[:,UV].sum(1);t=p[:,TR].sum(1);x=p[:,XX].sum(1);o=[];i=0;q=u+t
    while i<len(q):
        if q[i]>.12:
            j=i
            while j<len(q) and q[j]>.05:j+=1
            o.append(round(float(u[i:j].sum()/(q[i:j].sum())),2));i=j
        i+=1
    n=int(((x[1:]>.3)&(x[:-1]<=.3)).sum());d=p.argmax(-1);h=[];pr=-1
    for z in d:
        if z!=pr and V[z] not in('<pad>','<s>','</s>'):h.append(V[z])
        pr=z
    return o,n,''.join(h)
if __name__=='__main__':
    print([V[i] for i in UV],[V[i] for i in TR],[V[i] for i in XX])
    for d in sys.argv[1:]:
        for f in sorted(glob.glob(d)):print(f,*rk(f),flush=True)
