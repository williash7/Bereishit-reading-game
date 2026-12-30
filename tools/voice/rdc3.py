from splice import *
import json,re,difflib
from ride3 import T,P
def nz(p):
    p=p.replace('ʦ','ts').replace('ʤ','dZ').replace('ʃ','S').replace('ɾ','r').replace('ɡ','g').replace('ɛ','e').replace('h','')
    return re.sub('[^a-zSZ]','',p)
eq=str.maketrans({'I':'i','ɜ':'e','ə':'e','ɛ':'e','ɔ':'o','ʊ':'u','ɡ':'g','j':'i','ɹ':'r','ʁ':'r'})
R={}
for i,t in enumerate(T):
    for v in('em_alex','pf_dora'):
        f=f'vc/rn{i:02d}_{v}.wav'
        if not os.path.exists(f):continue
        a,s=sf.read(f);h=''.join(q for q,_ in ht(a,s)).translate(eq).replace('h','');g=nz(P[t]).translate(eq);r=difflib.SequenceMatcher(None,g,h).ratio()
        if i not in R or r>R[i][0]:R[i]=[round(r,2),f,h,g]
    print(i,t,*R[i],flush=True)
json.dump({T[i]:r for i,r in R.items()},open('rn.json','w'),ensure_ascii=False)
