# בחירת ההקלטה הטובה לכל משפט: מילים נכונות, ואז ר' וכ' ישראליות. חותך בסוף המילה האחרונה
import json,re,glob,os,numpy as np,soundfile as sf,difflib
L=dict(json.load(open('heb.json')));HK=json.load(open('hebk.json'));HK=dict(HK) if isinstance(HK,list) else HK;O=json.load(open('rs2.json'))
M=str.maketrans({'ע':'','א':'','ה':'','ט':'ת','ק':'כ','ח':'כ','ך':'כ','ש':'ש','ם':'מ','ן':'נ','ץ':'צ','ף':'פ','ו':'','י':''})
n=lambda t:re.sub('[^א-ת]','',re.sub('[\u0591-\u05c7]','',t)).translate(M)
kh=lambda t:len(re.findall('ח|כ(?![\u05b0-\u05bb]*\u05bc)|ך',t))
os.makedirs('ka',exist_ok=True)
def cut(f,t0,t1,o):
    a,s=sf.read(f);e=np.convolve(np.abs(a),np.ones(480)/480,'same');b=max(0,int((t0-.05)*s));j=min(len(a)-1,int(t1*s));m=min(len(a),j+int(.25*s));th=max(.012,.06*e[b:j].max())
    while j<m and e[j]>th:j+=120
    i=b
    while i<j and e[i]<th*.6:i+=120
    z=a[max(0,i-600):j+300].copy();q=int(.01*s);z[:q]*=np.linspace(0,1,q);q=int(.04*s);z[-q:]*=np.linspace(1,0,q);sf.write(o,z,s);return len(z)/s
W={d:json.load(open(d+'/w.json')) for d in sorted(glob.glob('hh[1-9]')) if os.path.exists(d+'/w.json')};R={}
for k,t in L.items():
    c=[]
    for d,w in W.items():
        if k not in w:continue
        v=w[k];h=v[4];g=n(t);H=n(h);r=max(v[0],difflib.SequenceMatcher(None,g,H[:len(g)+1]).ratio());o=O.get(d+k,[[],0,''])
        tr=bool(o[0]) and min(o[0])<.3;s=r-(.2 if tr else 0)-(.1 if kh(t) and not o[1] else 0)+(.03 if o[0] and max(o[0])>.6 else 0)
        D=v[2]-v[1];N=len(re.sub('[^א-ת]','',t));s-=.5*(D<.05*N+.08)+.3*(D>.12*N+.75)
        if v[2]-v[1]>.25:c.append((round(s,3),round(r,2),d,v,tr))
    c.sort(key=lambda x:-x[0]);s,r,d,v,tr=c[0];ln=cut(f'{d}/{k}.wav',v[1],v[2],f'ka/{k}.wav');R[HK[k]]=[r,f'ka/{k}.wav',tr,round(ln,2),d,v[4][:50]]
C=dict(json.load(open('cry.json')))
for k,d in {'c0':'hc2','c1':'hc3','c2':'hc3','c3':'hc2','c4':'hc3'}.items():
    v=json.load(open(d+'/w.json'))[k];t=C[k].strip('!?');ln=cut(f'{d}/{k}.wav',v[1],v[2],f'ka/{k}.wav');R[t]=[v[0],f'ka/{k}.wav',False,round(ln,2),d,v[4][:50]];print(t,ln)
json.dump(R,open('ka.json','w'),ensure_ascii=False)
x=sorted(R.items(),key=lambda q:q[1][0]);print(len(R),'trilled',sum(q[2] for q in R.values()))
for t,q in x[:40]:print(q[0],t,q[3],q[4],q[5])
print('long',[(t,q[3]) for t,q in R.items() if q[3]>.17*len(re.sub('[^א-ת]','',t))+.7][:20])
