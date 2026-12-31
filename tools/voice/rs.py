import json,re,soundfile as sf,numpy as np,glob,os
from scipy.signal import resample_poly
from rk import rk
L=dict(json.load(open('heb.json')));O=json.load(open('rs2.json')) if os.path.exists('rs2.json') else {}
for d in sorted(glob.glob('hh[1-9]')):
    W=json.load(open(d+'/w.json'))
    for k,v in W.items():
        if d+k in O or v[2]<=v[1]:continue
        a,s=sf.read(f'{d}/{k}.wav');z=resample_poly(a,2,3).astype('float32')[int(max(0,v[1]-.1)*16000):int((v[2]+.15)*16000)]
        if len(z)<3000:continue
        r,n,h=rk(None,z,16000);O[d+k]=[r,n,h]
    json.dump(O,open('rs2.json','w'),ensure_ascii=False)
