import json,numpy as np,soundfile as sf,os
from kk import k
from ipa import ipa
W=json.load(open('sdw.json'));P={w:ipa(w) for w in W}
P.update({'הַשֵּׁם':'haʃˈem','שֶׁהַשֵּׁם':'ʃehaʃˈem','אֲשֶׁר':'aʃˈeɾ','נְטִילַס':'netilˈas','אֱלוֹיקוֹיו':'elojkˈojv','מִן':'mˈin','אֶחוֹד':'exˈod','מַלְכוּסוֹי':'malxusˈoj','וּבְכוֹל':'uvxˈol','יַעֲקוֹיב':'jakˈojv','לוֹהֶם':'lohˈem','שֶׁאֵין':'ʃeˈejn','אַשְׁרֵי':'aʃɾˈej','יוֹישְׁבֵי':'jojʃvˈej','שִׁעוּר':'ʃiˈuɾ','וְקַיּוֹם':'vekajˈom','הוֹעוֹם':'hoˈom','וְהוֹרְאוֹיוֹין':'vehoɾojˈojn','קְהִלַּס':'kehilˈas','נַפְשְׁכוֹ':'nafʃexˈo','לְבוֹבְכוֹ':'levovxˈo','רַבּוֹ':'ɾabˈo','שְׁלָאס מֶם':'ʃlˈos mˈem','הַפְתּוֹעוֹ':'haftoˈo','מַטְבְּעוֹת':'matbeˈot','כָּל הַכָּבוֹד':'kˈol hakavˈod','מֶדַלְיָה':'medˈalja','אֲרוֹין הַקּוֹידֶשׁ':'ˈaɾojn hakˈojdeʃ','פּוֹרוֹיכֶס':'poɾˈojxes','נִסְלַבֵּישׁ':'nislˈabejʃ'})
json.dump(P,open('sdP.json','w'),ensure_ascii=False);os.makedirs('sd',exist_ok=True);L=[]
for i,(t,p) in enumerate(P.items()):
    z,s=k.create(p+'.',voice='pf_dora',speed=.84,is_phonemes=True);f=f'sd/{i:03d}.wav';sf.write(f,np.concatenate([np.zeros(3600),z,np.zeros(4800)]).astype('float32'),s);L.append([f,f'sd{i:03d}'])
json.dump(L,open('vl.json','w'));print(len(L))
