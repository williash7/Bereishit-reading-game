import sys,json,re,numpy as np,soundfile as sf,difflib,os,time
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
W=WhisperModel('large-v3-turbo',compute_type='int8',cpu_threads=3)
n=lambda t:re.sub('[^א-ת]','',t.replace('ם','מ').replace('ן','נ').replace('ץ','צ').replace('ף','פ').replace('ך','כ')).replace('ו','').replace('י','')
L=dict(json.load(open(sys.argv[1])));d=sys.argv[2];P=d+'/w.json';R=json.load(open(P)) if os.path.exists(P) else {};T=time.time()
for k,t in L.items():
    f=f'{d}/{k}.wav'
    if k in R or not os.path.exists(f):continue
    if time.time()-T>float(sys.argv[3]):print('more');break
    a,sr=sf.read(f);z=resample_poly(a,2,3).astype(np.float32)
    s,_=W.transcribe(z,language='he',beam_size=1,temperature=0,word_timestamps=True,condition_on_previous_text=False,max_new_tokens=60);w=[[x.word,round(float(x.start),2),round(float(x.end),2)] for q in s for x in q.words]
    # הקטע הרציף שהכי דומה למשפט
    best=(0,0,0)
    for i in range(len(w)):
        for j in range(i+1,len(w)+1):
            r=difflib.SequenceMatcher(None,n(t),n(''.join(x[0] for x in w[i:j]))).ratio()
            if r>best[0]+.001:best=(r,i,j)
    r,i,j=best;R[k]=[round(r,2),w[i][1] if w else 0,w[j-1][2] if w else 0,round(len(z)/16000,1),''.join(x[0] for x in w)]
    json.dump(R,open(P,'w'),ensure_ascii=False)
print(len(R),'done')
