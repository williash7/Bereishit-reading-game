P={'תּוּכְלוּ לְהָבִיא לִי':'tuxlˈu lehavˈi lˈi','שַׂמְנוּ בַּתִּיק':'sˈamnu batˈik','הַיָּדַיִם מְלֵאוֹת':'hajadˈajim meleˈot'}
T=list(P)
if __name__=='__main__':
    import json,numpy as np,soundfile as sf,os
    from kk import k
    L=[]
    for v in('em_alex','pf_dora'):
        for i,t in enumerate(T):
            z,s=k.create(P[t]+'!',voice=v,speed=.86,is_phonemes=True);f=f'rd/o{i:02d}_{v}.wav';sf.write(f,np.concatenate([np.zeros(3600),z,np.zeros(4800)]).astype('float32'),s);L.append([f,f'ro{i:02d}_{v}'])
    json.dump(L,open('vl.json','w'))
