# שמות אותיות עם הטעמה בהתחלה: LA-med, TZA-dik; ושׂין = sin
from splice import *
import subprocess
def H(z):return ''.join(q for q,_ in ht(np.concatenate([np.zeros(2400),z]),SR))
def rs(a,s):
    if s==SR:return a
    return np.interp(np.arange(int(len(a)*SR/s))/SR,np.arange(len(a))/s,a)
def on(a):e=np.convolve(np.abs(a),np.ones(240)/240,'same');w=np.where(e>.05*e.max())[0];return w[0],w[-1]
a,s=sf.read('vc/rq011_em_alex.wav');a=rs(a,s);b,e=on(a);h=ht(a,SR);d=[t for q,t in h if q=='d'];end=int((d[-1]+.09)*SR) if d else e
L=fade(a[max(0,b-200):min(end,e+400)],i=.012,o=.05);print('=> lamed',H(L),len(L)/SR)
t=sf.read('/tmp/tsa.wav')[0];b,_=on(t);va=[x for q,x in ht(t,SR) if q=='a'][0];a,s=sf.read('vc/rq111_em_alex.wav');a=rs(a,s);n=int(.02*SR);k=np.linspace(0,1,n)
best=None
for dt in(-.02,0,.02,.04):
    c=int((va+dt)*SR);p=int((.35+dt)*SR);A=lv(t[max(0,b-200):]);c2=c-max(0,b-200);B=lv(a[int(.2*SR):int(.8*SR)]);p2=p-int(.2*SR)
    z=np.concatenate([A[:c2-n],A[c2-n:c2]*(1-k)+B[p2-n:p2]*k,B[p2:]]);z=fade(z,i=.004,o=.02);print('=> tzadik',dt,H(z),round(len(z)/SR,2))
    if dt==.02:best=z
a,s=sf.read('vc/rq220_pf_dora.wav');a=rs(a,s);h=ht(a,SR);print('=> h',h);nt=[x for q,x in h if q=='n'][0];b,_=on(a);S=fade(a[max(0,b-200):int((nt+.065)*SR)],i=.01,o=.06);print('=> sin',H(S),len(S)/SR)
for w,z in(('lam',L),('tza',best),('sin',S)):sf.write(f'nm_{w}.wav',lv(z,.13),SR)
