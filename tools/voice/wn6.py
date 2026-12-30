from splice import *
import json,difflib,sys
from nzm import nz,eq
V=sys.argv[1];P=json.load(open('wnP.json'));T=list(P);R=json.load(open('wnR.json')) if os.path.exists('wnR.json') else {}
tm=lambda x:x[0] if isinstance(x,(tuple,list)) else x
for b,c in json.load(open(f'wp_{V}.json')).items():
    if not os.path.exists(f'vc/{b}.wav'):continue
    a,s=sf.read(f'vc/{b}.wav');H=ht(a,s);E=np.convolve(np.abs(a),np.ones(480)/480,'same')
    for i,t0,t1 in c:
        t=T[i];x=max(0,int((t0-.08)*s));y=min(len(a),int((t1+.12)*s));e=E[x:y];on=np.where(e>.05*e.max())[0];p,q=x+on[0],x+on[-1];L=q-p;w=int(L*.14);o=p+L//2;m=o-w+int(E[o-w:o+w].argmin());g=nz(P[t]).translate(eq).replace('oj','oi');best=None
        for lo,hi,pn in((p-400,m,0),(m,q+700,.03)):
            h=''.join(z for z,tt in H if lo/s-.03<=tm(tt)<=hi/s+.03).translate(eq).replace('h','').replace('dZ','');r=difflib.SequenceMatcher(None,g,h).ratio()-pn
            z=a[max(0,lo):hi].copy();ee=E[max(0,lo):hi];oo=np.where(ee>.05*ee.max())[0];z=z[max(0,oo[0]-350):oo[-1]+500];n=int(.008*s);z[:n]*=np.linspace(0,1,n);n=min(len(z)//4,int(.05*s));z[-n:]*=np.linspace(1,0,n)
            if best is None or r>best[0]:best=[r,h,z]
        if t not in R or best[0]>R[t][0]:o=f'wnw/r{i:03d}{V}.wav';sf.write(o,best[2],s);R[t]=[round(best[0],2),o,best[1],g,round(len(best[2])/s,2)]
json.dump(R,open('wnR.json','w'),ensure_ascii=False)
print(' ; '.join(f'{T.index(t)} {t} {r[0]} {r[2]}/{r[3]} {r[4]}' for t,r in sorted(R.items(),key=lambda x:x[1][0]) if r[0]<.75));print(min(r[4] for r in R.values()),max(r[4] for r in R.values()))
