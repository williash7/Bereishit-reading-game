from splice import *
import json,difflib,glob
from nzm import nz,eq
P=json.load(open('sdP.json'));R=json.load(open('sdr.json'));T=list(P);P2=dict(P);P2['שְׁלָאס מֶם']='ʃlˈos';os.makedirs('sbw',exist_ok=True)
for f in sorted(glob.glob('vc/sb*.wav')):
    i=int(f[-7:-4]);t=T[i];a,s=sf.read(f);e=np.convolve(np.abs(a),np.ones(480)/480,'same');on=np.where(e>.04*e.max())[0];b,c=on[0],on[-1];L=c-b;m=[]
    for q in(1,2):o=int(b+L*q/3);w=int(L*.08);m.append(o-w+int(e[o-w:o+w].argmin()))
    B=[max(0,b-700),m[0],m[1],min(len(a),c+1500)];g=nz(P2[t]).translate(eq);best=None
    for q in range(3):
        z=a[B[q]:B[q+1]].copy();n=int(.008*s);z[:n]*=np.linspace(0,1,n);n=int(.05*s);z[-n:]*=np.linspace(1,0,n);h=''.join(x for x,_ in ht(np.concatenate([np.zeros(3000),z,np.zeros(3000)]),s)).translate(eq).replace('h','');r=difflib.SequenceMatcher(None,g,h).ratio()
        if best is None or r>best[0]:best=[r,q,h,z]
    if i==77 or best[0]>R[t][0]:
        o=f'sbw/{i:03d}.wav';sf.write(o,best[3],s);R[t]=[round(best[0],2),o,best[2],g]
    print(t,R[t],flush=True)
json.dump(R,open('sdr2.json','w'),ensure_ascii=False)
