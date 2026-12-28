# מרכיב כל ביטוי חיידר מחלקים שנבדקו: שם הנקודה, שם האות, ההברה
import json,os,sys,time,numpy as np,soundfile as sf
from comp import H,S,N,by,items,al
from strict import VW;from jl import ht;from tidy import tidy;from form import fm
from lat import PT,LT
SR=24000;os.makedirs('cp',exist_ok=True);_c={}
def load(f):
    if f not in _c:
        a,s=sf.read(f);assert s==SR;_c[f]=tidy(a,s,'V')[0]
        if len(_c)>300:_c.pop(next(iter(_c)))
    return _c[f]
hop=120
def env(z):return np.sqrt(np.convolve(z**2,np.ones(240)/240,'same')[::hop]+1e-12)
def quiet(e,t1,t2): # הנקודה השקטה בין שני צלילים, וכמה היא שקטה
    a=max(0,int(t1*SR/hop));b=max(a+2,min(len(e),int((t2+.015)*SR/hop)));i=a+int(np.argmin(e[a:b]));return i*hop,float(e[i]/np.percentile(e,95))
def fade(y,i=.006,o=.012):
    y=y.copy();n=int(i*SR);m=int(o*SR);y[:n]*=np.linspace(0,1,n);y[-m:]*=np.cos(np.linspace(0,np.pi/2,m))**2;return y
def info(f):
    k,h=H[f];x=by[k];e=x['E']+x['es'];r=al(e,[q for q,_ in h]);return x,h,e,r
PP={};LP={}
def bad(e,h,r,a,b):
    t=0
    for i in range(a,b):
        y=h[r[i]][0] if r[i] is not None else '-'
        if y!=e[i] and (e[i],y) not in(('z','s'),('j','i'),('j','I'),('i','j'),('I','i')):t+=1 if e[i] in VW else .3
    return t
for f in H:
    x,h,e,r=info(f);k=x['k'].split(',')[0].split(' ');let=k[-1];pt=' '.join(k[:-1]);n=len(x['E']);p=n-len(LT[let][2].split())
    if len(h)<4:continue
    L=[r[i] for i in range(p-2,p) if r[i] is not None];R=[r[i] for i in range(p,min(p+2,n)) if r[i] is not None];Q=[r[i] for i in range(n-1,n) if r[i] is not None];W=[r[i] for i in range(n,len(e)) if r[i] is not None]
    if L and R and R[0]>L[-1]:
        g=h[R[0]][1]-h[L[-1]][1];PP.setdefault(pt,[]).append((bad(e,h,r,0,p),-g,f,h[L[-1]][1],h[R[0]][1]))
        if Q and W and W[0]>Q[-1]:LP.setdefault(let,[]).append((bad(e,h,r,p,n),-g,f,h[L[-1]][1],h[R[0]][1],h[Q[-1]][1],h[W[0]][1]))
def part(v,kind):
    o=[]
    for c in sorted(v)[:14]:
        z=load(c[2]);e=env(z);a,qa=quiet(e,c[3],c[4])
        if kind=='p':y=z[:a];q=qa
        else:
            b,qb=quiet(e,c[5],c[6]);y=z[a:b];q=max(qa,qb)
        if len(y)<.15*SR or len(y)>1.1*SR:continue
        o.append((round(c[0]+q*2,2),c[0],round(q,2),c[2],y))
    o.sort(key=lambda t:t[0]);return o
def syl(s,sh):
    o=[]
    for er,f,_ in S[s]:
        if er>S[s][0][0]+.01:break
        x,h,e,r=info(f);n=len(x['E']);W=[r[i] for i in range(n,len(e)) if r[i] is not None];Q=[r[i] for i in range(n) if r[i] is not None]
        if not W or not Q or W[0]<=Q[-1]:continue
        z=load(f);en=env(z);a,q=quiet(en,h[Q[-1]][1],h[W[0]][1]);tl=h[W[-1]][1]
        pk=en[a//hop:].max()
        if x['sh']:
            v=[h[i][1] for i in W if h[i][0] in VW];b=int(((v[0] if v else tl+.08)+.035)*SR);b=max(a+int(.07*SR),b);y=fade(z[a:b],o=.03)
        else:
            i=int((tl+.06)*SR/hop);c=0
            while i<len(en):
                c=c+1 if en[i]<.1*pk else 0
                if c>=5:break
                i+=1
            y=fade(z[a:min(len(z),i*hop+240)],o=.045)
        d=len(y)/SR;pen=0
        if x['sh'] and not .06<d<.35 or not x['sh'] and not .16<d<.7:pen+=1
        if not x['sh']:
            pen+=abs(d-.38)
            if x['es'][-1] in('o','u') and len(x['es'])<3:
                p=int(np.argmax(env(y)))*hop;F=fm(y[max(0,p-300):p+800],SR)
                if len(F)==2:pen+=max(0,(540-F[0])/150 if x['es'][-1]=='o' else (F[0]-520)/150)
        o.append((round(pen+q+er,2),f,y,round(d,2)))
    o.sort(key=lambda t:t[0]);return o
def lv(y,t=.13):
    a=y[np.abs(y)>.05*np.abs(y).max()];return np.clip(y*min(t/np.sqrt(np.mean(a**2)+1e-9),.9/np.abs(y).max()),-.95,.95)
if __name__=='__main__':
    P={k:part(v,'p') for k,v in PP.items()};L={k:part(v,'l') for k,v in LP.items()}
    print('points');[print(k,[c[:4] for c in v[:2]]) for k,v in P.items()];print('letters');[print(k,[c[:4] for c in v[:2]]) for k,v in L.items()]
    G={}
    for x in items:
        if x['s'] not in G:G[x['s']]=syl(x['s'],x['sh'])
    print('syl none',[s for s,v in G.items() if not v]);print('syl weak',[(s,v[0][0],v[0][3],v[0][1]) for s,v in G.items() if v and v[0][0]>.6])
    import pickle;pickle.dump((P,L,G),open('parts.pkl','wb'))
