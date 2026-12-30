import json,soundfile as sf
from kk import k
from wd2 import T,P
Q={1:'haxˈaloʊ',2:'bˈo.oʊ',5:'ʃˈoʊɾ',6:'xˈoʊdoʊʃ',8:'ɡədˈojloʊ',11:'hatapˈuʔax',12:'hoʊɾakˈevɛs',13:'hajˈɛlɛd',16:'tˈɛs'};L=[]
for i,p in Q.items():
    z,s=k.create('. '.join([p]*3)+'.',voice='pf_dora',speed=.8,is_phonemes=True);f=f'wd2/d{i:02d}.wav';sf.write(f,z.astype('float32'),s);L.append([f,f'wd3_{i:02d}'])
json.dump(L,open('vl.json','w'))
