import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kk/kokoro-v1.0.onnx','kk/voices-v1.0.bin')
P={'w054':'tˈɔjv','w165':'ˈɛɾɛv','w166':'xˈɛdɛɾ','w188':'mɛˈɔɾɔ','w190':'ˈɔɾɔjn','w310':'mˈɔɾɔjɾ','w311':'xaɾˈɔjsɛs','w316':'tˈɔjf','w320':'ˈejʦ ɛsɾˈɔjɡim',
's001':'ʃˈɔnɔ tˈɔjvɔ','s045':'ɾoˈim ˈot','s054':'ˈen mˈikɾofon','s081':'bˈoʊ nofˈɛ xalˈa','s095':'ˈejzo ˈot mistatˈɛɾɛt kˈan','s096':'mˈa nasˈim bˈo','s097':'bonˈim ˈiɾ','s114':'tasˈim ˈɛl haaɾjˈe','s118':'mˈa nitˈen lˈo','s137':'tasˈim ˈɛl hakˈotɛl','s154':'ˈot meofˈɛfɛt','s162':'tafɾˈit','s168':'alˈuf','s170':'haˈiɾ','s180':'pˈuɾim baˈiɾ','s195':'paɾpaɾˈim baɡinˈa','s197':'mˈa bifnˈim'}
P['s081']='bˈou nofˈɛ xalˈa'
json.dump(P,open('kk/P.json','w'),ensure_ascii=False)
if __name__=='__main__':
    print([v for v in k.get_voices() if v[0] in 'eipf'])
    for v in('ef_dora','if_sara','af_heart','pf_dora'):
        for a,p in P.items():
            z,s=k.create('. '+p+'!',voice=v,speed=.85,is_phonemes=True);sf.write(f'kk/{a}_{v}.wav',np.concatenate([np.zeros(4800),z,np.zeros(6000)]).astype('float32'),s)
