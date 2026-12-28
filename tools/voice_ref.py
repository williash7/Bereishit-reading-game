from say import *
T="hɐlˈO! mI nˈAm ɪz bˈɛni. aɪ lˈʌv tə ɹˈid, ænd aɪ lˈʌv tə plˈA wɪð mI fɹˈɛndz. tədˈA wi ɑɹ ɡˈOɪŋ tə bˈɪld ɐ hˈWl sˈɪɾi! ɑɹ ju ɹˈɛdi? lˈɛts ɡˈO!"
for n,v,f,fm in [('a',{'af_heart':1},1.32,1.2),('b',{'am_puck':1},2.0,1.35),('c',{'af_bella':.5,'af_heart':.5},1.45,1.24)]:
    y,m=child(tts(T,v,.95),f,fm);sf.write(f'ref_{n}.wav',y,24000);print(n,m,len(y)/24000)
