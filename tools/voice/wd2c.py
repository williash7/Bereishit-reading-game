from splice import *
import json,sys
from wd2 import T,P
v=sys.argv[1] if len(sys.argv)>1 else 'wd2'
for i,t in enumerate(T):
    f=f'vc/{v}_{i:02d}.wav'
    if not os.path.exists(f):continue
    a,s=sf.read(f);e=np.convolve(np.abs(a),np.ones(480)/480,'same');on=np.where(e>.04*e.max())[0];b,c=on[0],on[-1];L=c-b;m=[]
    for q in(1,2):
        o=int(b+L*q/3);w=int(L*.07);m.append(o-w+int(e[o-w:o+w].argmin()))
    B=[max(0,b-900),m[0],m[1],min(len(a),c+1500)];r=[]
    for q in range(3):
        z=a[B[q]:B[q+1]].copy();k=int(.008*s);z[:k]*=np.linspace(0,1,k);k=int(.05*s);z[-k:]*=np.linspace(1,0,k);sf.write(f'wc/{v}{i:02d}_{q}.wav',z,s);r.append((''.join(p for p,_ in ht(np.concatenate([np.zeros(3000),z,np.zeros(3000)]),s)),round(len(z)/s,2)))
    print(i,t,P[t],r,flush=True)
