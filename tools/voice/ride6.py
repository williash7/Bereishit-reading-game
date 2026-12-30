P={'לַמֶד':['lˈaːmed','lˈamed','lˈaməd'],'צַדִיק':['ʦˈaːdik','ʦˈadik','ʦˈaːdɪk'],'שִׂין':['sˈin','sˈiːn','sˈinː'],'כְּלֵי מִטְבּוֹח':['klˈej mitbˈax']}
if __name__=='__main__':
    import json,numpy as np,soundfile as sf,os
    from kk import k
    L=[];M={}
    for v in('em_alex','pf_dora'):
        for i,t in enumerate(P):
            for j,p in enumerate(P[t]):
                for e,end in enumerate(('.','!')):
                    z,s=k.create(p+end,voice=v,speed=.8,is_phonemes=True);n=f'rq{i}{j}{e}_{v}';f=f'rd/{n}.wav';sf.write(f,np.concatenate([np.zeros(3600),z,np.zeros(4800)]).astype('float32'),s);L.append([f,n]);M[n]=t
    json.dump(L,open('vl.json','w'));json.dump(M,open('rq.json','w'),ensure_ascii=False);print(len(L))
