import json,re,random
D='\u05bc';V={'\u05b0':'e','\u05b1':'e','\u05b2':'a','\u05b3':'o','\u05b4':'i','\u05b5':'eI','\u05b6':'e','\u05b7':'a','\u05b8':'o','\u05b9':'oI','\u05bb':'u'}
def ashk(w):
    J='\u0001'
    w=re.sub('ת(?![\u05b0-\u05bb]*\u05bc)','ס',w);w=re.sub('ש([\u05b0-\u05bc]*)\u05c2',r'ס\1',w).replace('ו\u05b9',J).replace('\u05b9\u05bc','\u05bc\u05b9').replace('\u05b9',J)
    w=re.sub('[\u05b8\u05b3]([\u05bc\u05c1]*)',r'\1ו'+'\u05b9',w);w=re.sub('\u05b5([\u05bc\u05c1]*)(?!י)','\u05b5\\1י',w);w=re.sub('ו\u05b9[הא]$','ו\u05b9',w).replace(J,'ו\u05b9י').replace('ך\u05d5\u05b9','כו\u05b9');return w
def ms(t): # כתיב למודל
    out=[]
    for w in t.split(' '):
        p=re.search('[,.!?]*$',w).group();w=w[:len(w)-len(p)] if p else w
        w=re.sub('([א-ת][\u05bc\u05c1\u05c2]*)\u05bb(?!ו)',r'\1וּ',w).replace('\u05c2','')
        w=w.replace('פַּתַח','פַּאתַח')
        w=re.sub('\u05b5([\u05bc\u05c1]*)י(?!י)','\u05b5\\1יי',w);w=re.sub('\u05b4([\u05bc\u05c1]*)(?=[א-הז-טכ-ת]\u05bc)','\u05b4\\1י',w)
        if re.fullmatch('[א-ת][\u05bc\u05c1]*[\u05b0\u05b6][\u05bc\u05c1]*',w):w=re.sub('\u05b0','\u05b6',w)+'ה'
        elif re.fullmatch('[א-ת][\u05bc\u05c1]*\u05b7[\u05bc\u05c1]*',w):w+='ה'
        out.append(w+p)
    return ' '.join(out)
C={'א':'','ב':'v','ג':'g','ד':'d','ה':'h','ו':'v','ז':'z','ח':'x','ט':'t','י':'j','כ':'x','ך':'x','ל':'l','מ':'m','ם':'m','נ':'n','ן':'n','ס':'s','ע':'','פ':'f','ף':'f','צ':'ts','ץ':'ts','ק':'k','ר':'r','ש':'S','ת':'t'}
def exp(w): # צלילים צפויים מכתיב אשכנזי
    r=[]
    for w in re.findall('[א-ת\u05b0-\u05c2]+',w):
        g=re.findall('([א-ת])([\u05b0-\u05c2]*)',w);i=0
        while i<len(g):
            c,m=g[i];nx=g[i+1] if i+1<len(g) else None
            if c=='ו' and '\u05b9' in m and i and not any(x in V for x in g[i-1][1]):r.append('o')
            elif c=='ו' and m=='\u05bc' and (not i or not any(x in V for x in g[i-1][1])):r.append('u')
            elif c=='י' and not m and r and i:
                p=r[-1]
                if p=='i':pass
                elif p in('eI',):pass
                elif p in('o','u'):r[-1]=p+'I' if p=='o' else p
                else:r.append('j')
            elif c in 'הא' and not m and i:pass
            elif c=='ח' and '\u05b7' in m and not nx and i:r+=['a','x'] if r and r[-1] not in('a',) else ['x']
            else:
                k=C[c]
                if '\u05bc' in m:k={'ב':'b','כ':'k','ך':'k','פ':'p'}.get(c,k)
                if c=='ש' and '\u05c2' in m:k='s'
                if k=='ts':r+=['t','s']
                elif k:r.append(k)
                for x in m:
                    if x in V:
                        if x=='\u05b0' and (not nx or i>0):
                            continue
                        r.append(V[x])
            i+=1
    return ' '.join(r).replace('eI','e I').replace('oI','o I').split()
def heard(s):
    r=[]
    for x in s.split():
        x=re.sub('[ː0-9.ʲˤ̞̩̃\\[\\]ʔ]','',x)
        for a,b in [('tʃ','t S'),('ts','t s'),('dʒ','d Z'),('eɪ','e I'),('ei','e I'),('aɪ','a I'),('ai','a I'),('əɪ','e I'),('ɛɪ','e I'),('ɔɨ','o I'),('oɨ','o I'),('ʊɪ','o I'),('uɪ','o I'),('ɑɪ','a I'),('əɨ','e I'),('eɨ','e I'),('oɪ','o I'),('ɔɪ','o I'),('ɔø','o I'),('ɔʏ','o I'),('oʊ','o'),('ou','o'),('əʊ','o'),('aʊ','a u'),('ɑu','o')]:
            if x==a:x=b
        for y in x.split():
            y={'ʃ':'S','ɕ':'S','ʂ':'S','χ':'x','ç':'x','h':'h','ɦ':'h','ʁ':'r','ɹ':'r','ɾ':'r','ʀ':'r','ɡ':'g','ɔ':'o','ɒ':'o','ɑ':'a','ɐ':'a','ʌ':'a','æ':'e','ɛ':'e','ə':'e','ɚ':'e r','ɪ':'i','ɨ':'i','ɐ̯':'','ʔ':'','ħ':'x','ʒ':'S','ʑ':'S','ʐ':'S','[':'',']':'','̞':'','θ':'t','ð':'d','ɣ':'r','ŋ':'n','ɲ':'n','ɯ':'u','ʉ':'u','q':'k','c':'k','ʊ':'u','y':'u','w':'v','β':'v','ʋ':'v','ø':'e','œ':'e','th':'t','kh':'k','ph':'p','j':'I','i':'i'}.get(y,y);r+=y.split()
    return [q for q in r if q]
NEAR={frozenset(p):.4 for p in [('i','I'),('j','I'),('j','i'),('b','p'),('d','t'),('g','k'),('z','s'),('v','f'),('m','n'),('x','h'),('o','a'),('e','i'),('e','a'),('o','u'),('e','I'),('r','x'),('r','a'),('r','l'),('a','I'),('o','e'),('u','e')]}
def score(e,h):
    n,m=len(e),len(h);d=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1):d[i][0]=i
    for j in range(m+1):d[0][j]=j*.8
    for i in range(1,n+1):
        for j in range(1,m+1):
            s=0 if e[i-1]==h[j-1] else NEAR.get(frozenset((e[i-1],h[j-1])),1);d[i][j]=min(d[i-1][j-1]+s,d[i-1][j]+(.3 if e[i-1] in 'Irj' else 1),d[i][j-1]+.8)
    return round(1-d[n][m]/max(1,n),2)
