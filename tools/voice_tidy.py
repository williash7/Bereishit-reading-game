import numpy as np,re
from ash import exp
FR=set('sSfxz');ST=set('tkpbdg')
def last(t):
    t=re.sub('[^א-ת\u05b0-\u05c2 ]','',t).strip();e=exp(t);w=t.split(' ')[-1]
    if re.search('[א-ת][\u05b0\u05b6\u05b7\u05b8][\u05bc\u05c1]*$|[הא]$|וֹ$|וּ$|[^\u05b7]י$',w) and not w.endswith('\u05b7'):return 'V'
    x=e[-1] if e else 'e';return 'F' if x in FR else 'S' if x in ST else 'N' if x in 'mnlrv' else 'V'
def tidy(a,s,kind):
    a=a.astype(np.float64);h=int(.01*s);n=len(a)//h
    r=np.sqrt(np.array([np.mean(a[i*h:(i+1)*h]**2) for i in range(n)])+1e-12);d=20*np.log10(r/np.percentile(r,97))
    strong=d>-15;i=n-1
    # גושים חזקים; גוש קצר ומרוחק בסוף הוא רעש ולא דיבור
    runs=[];j=0
    while j<n:
        if strong[j]:
            k=j
            while k<n and strong[k:k+5].any():k+=1
            runs.append([j,k]);j=k
        else:j+=1
    while len(runs)>1:
        g=runs[-1][0]-runs[-2][1];L=runs[-1][1]-runs[-1][0];gap=(d[runs[-2][1]:runs[-1][0]]<-34).sum()
        if gap>=13 and L<9:runs.pop()
        else:break
    e=runs[-1][1]
    lim={'V':-27,'N':-28,'F':-34,'S':-30}[kind];cap={'V':14,'N':18,'F':26,'S':14}[kind];q=e
    while q<n and q-e<cap and d[q]>lim:q+=1
    if kind in 'S' : # עיצור סותם: שתיקה קצרה ואז פיצוץ
        z=d[q:q+13]
        if len(z) and (z>-26).any():
            w=q+int(np.argmax(z>-26));u=w
            while u<n and u-w<9 and d[u]>-32:u+=1
            q=u
    if kind=='F':
        z=d[q:q+12]
        if len(z) and (z>-30).any():
            w=q+int(np.argmax(z>-30));u=w
            while u<n and u-w<20 and d[u]>-34:u+=1
            q=u
    b=0
    while b<n-1 and d[b]<-36:b+=1
    o=a[max(0,b*h-int(.02*s)):min(len(a),q*h+int(.03*s))].copy()
    f=min(int(.045*s),len(o)//4);o[-f:]*=np.cos(np.linspace(0,np.pi/2,f))**2;f=int(.006*s);o[:f]*=np.linspace(0,1,f);return o,len(a)/s-len(o)/s
