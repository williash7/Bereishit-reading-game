import json,numpy as np,soundfile as sf,os
from kk import k
os.makedirs('k5',exist_ok=True)
P={'w054':'tˈojv','w165':'ˈeɾev','w166':'xˈedeɾ','w188':'meˈoɾo','w190':'ˈoɾojn','w310':'mˈoɾojɾ','w311':'xaɾˈojses','w316':'tˈojf','w320':'ˈejʦ esɾˈojɡim','s162':'tafɾˈit','s168':'alˈuf','s170':'haˈiɾ','s001':'ʃˈono tˈojvo','s195':'paɾpaɾˈim baɡinˈa'}
for v in('em_alex','pf_dora'):
    for a,p in P.items():
        z,s=k.create(', '.join([p]*3)+'.',voice=v,speed=.82,is_phonemes=True);sf.write(f'k5/{a}_{v}5.wav',z.astype('float32'),s)
json.dump([[f'k5/{a}_{v}5.wav',f'{a}_{v}5'] for v in('em_alex','pf_dora') for a in P],open('vl.json','w'))
