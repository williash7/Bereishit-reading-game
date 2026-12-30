import json,numpy as np,soundfile as sf,os
P={'בַּחַג':'baxˈaɡ','הַחַלּוֹ':'haxˈalo','בּוֹאוֹ':'bˈoʔo','הַיּוֹינוֹ':'hajˈojno','בַּגַּן':'baɡˈan','שׁוֹר':'ʃˈoɾ','חוֹדוֹשׁ':'xˈodoʃ','לְשַׁבּוֹס':'leʃˈabos','גְּדוֹילוֹ':'ɡdˈojlo','קְדוֹישׁוֹ':'kdˈojʃo','לַבַּיִס':'labˈajis','הַתַּפּוּחַ':'hatapˈuax','הוֹרַכֶּבֶס':'hoɾakˈeves','הַיֶּלֶד':'hajˈeled','לַגַּן':'laɡˈan','זֶה':'zˈe','טֶס':'tˈes'}
T=list(P)
if __name__=='__main__':
    from kk import k
    os.makedirs('wd2',exist_ok=True);L=[]
    for i,t in enumerate(T):
        z,s=k.create(', '.join([P[t]]*3)+'.',voice='em_alex',speed=.82,is_phonemes=True);f=f'wd2/{i:02d}.wav';sf.write(f,z.astype('float32'),s);L.append([f,f'wd2_{i:02d}'])
    json.dump(L,open('vl.json','w'))
