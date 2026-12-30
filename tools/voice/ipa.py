import re,unicodedata
C={'א':'','ב':'v','ג':'ɡ','ד':'d','ה':'h','ו':'v','ז':'z','ח':'x','ט':'t','י':'j','כ':'x','ך':'x','ל':'l','מ':'m','ם':'m','נ':'n','ן':'n','ס':'s','ע':'','פ':'f','ף':'f','צ':'ʦ','ץ':'ʦ','ק':'k','ר':'ɾ','ש':'ʃ','ת':'s'}
D={'ב':'b','כ':'k','ך':'k','פ':'p','ת':'t'}
V={'\u05b7':'a','\u05b2':'a','\u05b6':'e','\u05b1':'e','\u05b5':'ej','\u05b4':'i','\u05bb':'u','\u05b8':'o','\u05b3':'o','\u05b9':'oj','\u05c7':'o'}
def ipa(w):
    w=unicodedata.normalize('NFD',w);L=re.findall('([א-ת])([\u0591-\u05c7]*)',w);S=[];i=0 # הברות: [פתיחה, תנועה]
    seq=[]
    while i<len(L):
        c,m=L[i]
        if c=='ו' and '\u05b9' in m:
            if seq and seq[-1][1]=='' : 
                oy=i+1<len(L) and L[i+1][0]=='י' and not re.search('[\u05b0-\u05b8\u05bb]',L[i+1][1]);seq[-1][1]='oj' if oy else 'o';i+=2 if oy else 1;continue
        if c=='ו' and '\u05bc' in m and not re.search('[\u05b0-\u05b9\u05bb]',m) and seq and seq[-1][1]=='':seq[-1][1]='u';i+=1;continue
        if c=='ו' and '\u05bc' in m and not seq and not re.search('[\u05b0-\u05b9\u05bb]',m):seq.append(['','u']);i+=1;continue
        if c=='י' and not re.search('[\u05b0-\u05bb]',m) and seq and seq[-1][1] in('i','ej'):i+=1;continue
        k=D[c] if c in D and '\u05bc' in m else C[c]
        if c=='ש' and '\u05c2' in m:k='s'
        v=next((V[x] for x in m if x in V),'')
        if c in 'הא' and i==len(L)-1 and not v and '\u05bc' not in m:i+=1;continue
        if c=='ח' and v=='a' and i==len(L)-1 and len(seq):seq.append(['','a']);seq.append([k,'']);i+=1;continue
        if '\u05b0' in m:v='ə' if not seq or (seq[-1][1]=='ə' or (seq[-1][1]=='' )) else ''
        seq.append([k,v]);i+=1
    n=[j for j,(k,v) in enumerate(seq) if v and v!='ə'];st=n[-2] if len(n)>1 else n[0] if n else -1
    return ''.join(k+('ˈ' if j==st else '')+(v if v!='ə' else 'e') for j,(k,v) in enumerate(seq))
if __name__=='__main__':
    import json;print(' | '.join(w+' '+ipa(w) for w in json.load(open('sdw.json'))))
