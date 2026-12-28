# כתיב לועזי לפי הכלל של אשר: קמץ o, פתח a, צירי ey, סגול e, חולם oi, חיריק i, קובוץ ושורוק u, שווא רק העיצור
import json,re
from ash import exp
I=json.load(open('inv2.json'))
PT={'קוֹמֶץ':('komac','komatz','k o m a t s'),'פַּתַח':('patach','patach','p a t a x'),'צֵיירֵי':('cejre','zejre','t s e I r e'),'סֶגוֹל':('segol','ssegol','s e g o l'),'שְׁווֹ':('szwo','schwo','S v o'),'חוֹילֶם':('chojlem','chojlem','x o I l e m'),'חִירִיק':('chirik','chirik','x i r i k'),'קוּבּוּץ':('kubuc','kubutz','k u b u t s'),'שׁוּרוּק':('szuruk','schuruk','S u r u k'),'חֲטַף':('chataf','chataf','x a t a f')}
LT={'אַלֶף':'alef|alef|a l e f','בֵּייס':'bejs|bejs|b e I s','בֵייס':'wejs|wejs|v e I s','גִימֶל':'gimel|gimmel|g i m e l','דַלֶד':'daled|dalled|d a l e d','הֵי':'hej|hej|h e I','ווֹב':'wow|wow|v o v','זַיִן':'zajin|sajin|z a j i n','חֶס':'ches|ches|x e s','טֵיס':'tejs|tejs|t e I s','יוּד':'jud|jud|j u d','כּוֹף':'kof|koff|k o f','כוֹף':'chof|choff|x o f','לַמֶד':'lamed|lammed|l a m e d','מֶם':'mem|mem|m e m','נוּן':'nun|nun|n u n','סַמֶךְ':'samech|ssamech|s a m e x','עַיִן':'ajin|ajin|a j i n','פֵּיי':'pej|pej|p e I','פֵיי':'fej|fej|f e I','צַדִיק':'cadik|zaddik|t s a d i k','קוּף':'kuf|kuff|k u f','רֵיישׁ':'rejsz|rejsch|r e I S','שִׁין':'szin|schin|S i n','שִׂין':'sin|ssin|s i n','תּוֹף':'tof|toff|t o f','סוֹף':'sof|ssoff|s o f'}
LT={k:v.split('|') for k,v in LT.items()}
CP={'':'','v':'w','g':'g','d':'d','h':'h','z':'z','x':'ch','t':'t','j':'j','l':'l','m':'m','n':'n','s':'s','f':'f','ts':'c','k':'k','r':'r','S':'sz','b':'b','p':'p'};CD=dict(CP,z='s',s='ss',ts='z',S='sch')
VP={'o':'o','a':'a','eI':'ej','e':'e','oI':'oj','i':'i','u':'u'}
def syl(s):
    e=exp(s);t=''.join(e);sh=bool(re.fullmatch('[א-ת][\u05bc\u05c1]*\u05b0',s));m=re.fullmatch('(ts|[a-zS]?)(oI|eI|o|a|e|i|u)',t) if not sh else re.fullmatch('(ts|[a-zS]?)(e?)',t)
    if not m:m=re.fullmatch('()(oI|eI|o|a|e|i|u)',t)
    c,v=m.group(1),m.group(2);
    if sh and v and not c:c=''
    return c,v,sh
items=[]
for x in I['ch']:
    k,s=x.split('\t');nm=k.split(', ')[0].split(' ');let=nm[-1];ps=nm[:-1];c,v,sh=syl(s)
    pl=' '.join(PT[p][0] for p in ps)+' '+LT[let][0]+', ';de=' '.join(PT[p][1] for p in ps)+' '+LT[let][1]+', '
    E=[q for p in ps for q in PT[p][2].split()]+LT[let][2].split();vv='e' if sh else v
    es=(list('ts') if c=='ts' else [c] if c else [])+[q for q in vv]
    items.append(dict(k=k.replace('קוֹמֶץ','קוֹמַץ'),s=s,pl=pl+CP[c]+VP[vv]+'!',de=de+CD[c]+VP[vv]+'!',E=E,es=es,sh=sh,c=c))
if __name__=='__main__':
    json.dump(items,open('lat.json','w'),ensure_ascii=False);json.dump([['p%03d'%i,x['pl']] for i,x in enumerate(items)],open('P1.json','w'))
    N=[]
    for i,(k,v) in enumerate(list(PT.items())+list(LT.items())):N.append(['n%02d'%i,(v[0]+'! ')*2])
    json.dump(N,open('N1.json','w'));print(len(items),[x['pl'] for x in items[::17]],[x['pl'] for x in items if x['sh']][:6],N[:3],N[11:14])
