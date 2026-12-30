import json,numpy as np,soundfile as sf,os,sys
from kk import k
from ipa import ipa
W=json.load(open('nw.json'));V=sys.argv[1];only=set(sys.argv[2].split(',')) if len(sys.argv)>2 else None
P={w:ipa(w) for w in W}
FX={'יַלְ':'jˈal','הַבֶּגֶד':'habˈeged','לַיְ':'lˈaj','לַיְלוֹ':'lˈajlo','יַחַד':'jˈaxad','הֶחוֹג':'hexˈog','הַיּוֹד':'hajˈod','הַגַּג':'haɡˈaɡ','בַּגַּג':'baɡˈaɡ','הַדּוֹג':'hadˈoɡ'}
P.update({a:b for a,b in FX.items() if a in P});os.makedirs('wn',exist_ok=True)
json.dump(P,open('wnP.json','w'),ensure_ascii=False);L=[]
for i,(t,p) in enumerate(P.items()):
    if only is not None and str(i) not in only:continue
    q=p.replace('ɡ','ɡ').replace('g','ɡ')
    z,s=k.create(', '.join([q]*3)+'.',voice=V,speed=.82,is_phonemes=True);f=f'wn/{V}{i:03d}.wav';sf.write(f,z.astype('float32'),s);L.append([f,f'wn_{V}_{i:03d}'])
json.dump(L,open('vl.json','w'));print(len(L),list(P.items())[:200])
