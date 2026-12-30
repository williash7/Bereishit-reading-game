import json,numpy as np,soundfile as sf
from kk import k
P=json.load(open('sdP.json'));R=json.load(open('sdr.json'));L=[]
P['שְׁלָאס מֶם']='ʃlˈɔs'
for i,(t,p) in enumerate(P.items()):
    if R[t][0]>=.7 and i!=77:continue
    q=p.replace('o','ɔ').replace('ɔj','oɪ') if 'j' not in p else p
    z,s=k.create(', '.join([q]*3)+'.',voice='em_alex',speed=.82,is_phonemes=True);f=f'sd/b{i:03d}.wav';sf.write(f,z.astype('float32'),s);L.append([f,f'sb{i:03d}'])
json.dump(L,open('vl.json','w'));print(len(L))
