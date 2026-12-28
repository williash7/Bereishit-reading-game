import json,re,os,sys,time,difflib,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
W=WhisperModel('large-v3-turbo',compute_type='int8',cpu_threads=2);T=time.time()
n=lambda t:re.sub('[^א-ת]','',t.replace('ם','מ').replace('ן','נ').replace('ץ','צ').replace('ף','פ').replace('ך','כ')).replace('ו','').replace('י','')
D=dict(json.load(open('L.json')));src=sys.argv[1];os.makedirs('cut',exist_ok=True)
R=json.load(open('cut/r.json')) if os.path.exists('cut/r.json') else {};done=set(json.load(open('cut/done.json'))) if os.path.exists('cut/done.json') else set()
def segs(a,sr):
    h=int(.01*sr);e=np.sqrt(np.convolve(a**2,np.ones(int(.03*sr))/int(.03*sr),'same'))[::h];on=e>max(.012,e.max()*.035);o=[];i=0
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and on[j:j+22].any():j+=1
            if j-i>12:o.append([i*h,min(len(a),j*h)])
            i=j
        else:i+=1
    return o
def hear(z):
    s,_=W.transcribe(np.concatenate([np.zeros(3200),resample_poly(z,2,3),np.zeros(4800)]).astype(np.float32),language='he',beam_size=1);return ''.join(q.text for q in s)
for f in sorted(os.listdir(src)):
    if not f.endswith('.wav') or f in done:continue
    if time.time()-T>float(sys.argv[2]):print('more');break
    a,sr=sf.read(f'{src}/{f}');K=f[:-4].split('_')[0].split('+');S=segs(a,sr)
    for idx,k in enumerate(K):
        if idx>=len(S):continue
        cand=[S[idx]] if len(S)>=len(K) else []
        for c in cand:
            z=a[max(0,c[0]-900):c[1]+1800];h=hear(z);r=round(difflib.SequenceMatcher(None,n(D[k]),n(h)).ratio(),2)
            if k not in R or r>R[k][0]:R[k]=[r,round(len(z)/sr,1),h];sf.write(f'cut/{k}.wav',z,sr)
    done.add(f);json.dump(R,open('cut/r.json','w'),ensure_ascii=False);json.dump(sorted(done),open('cut/done.json','w'))
print(len(done),len(R),sum(r[0]>=.9 for r in R.values()));print([(D[k],r[2]) for k,r in R.items() if r[0]<.9][:12])
