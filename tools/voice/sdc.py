from splice import *
import json,difflib
from nzm import nz,eq
P=json.load(open('sdP.json'));O={}
for i,(t,p) in enumerate(P.items()):
    a,s=sf.read(f'vc/sd{i:03d}.wav');h=''.join(q for q,_ in ht(a,s)).translate(eq).replace('h','');g=nz(p).translate(eq);O[t]=[round(difflib.SequenceMatcher(None,g,h).ratio(),2),f'vc/sd{i:03d}.wav',h,g]
json.dump(O,open('sdr.json','w'),ensure_ascii=False)
for t,r in sorted(O.items(),key=lambda x:x[1][0])[:34]:print(t,*r)
print(sum(r[0]>=.7 for r in O.values()),len(O))
