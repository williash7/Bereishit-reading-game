# רהיטים, חפצים לבית ופריטים לבניית העיר: python3 home.py [שמות] → mdl2/*.npz ; python3 pack.py home
src=open('/home/claude/bl/icons.py').read();exec(src[:src.index("if __name__=='__main__'")])
_b,_c,_t,_x=ball,cone,tube,box
def ball(r,h,loc,p=None,sc=(1,1,1),ro=.42,seg=28,**k):return _b(r,h,loc,p,sc,ro,min(seg,8 if r<.12 else 12 if r<.35 else 16 if r<.8 else 20),**k)
def cone(r1,r2,h,c,loc,p=None,seg=32,**k):return _c(r1,r2,h,c,loc,p,min(seg,12 if max(r1,r2)<.4 else 22),**k)
WL='C98A4E';WH='FFFDF7';GR='58BE5F'
M_=open('/home/claude/bl/models.py').read();LIMB=set()
def at(f,**k):
    def g(p):e=E(p=p,**k);f(e)
    return g
F={}
for n in 'closet bed sofa chair window door clock phone plant rose bouquet kettle plate cup dove balloon picture hadas chala candles book scroll bag garden'.split():F[n]=globals()['d_'+n]
F['toytrain']=d_train;F['blocks']=d_games
def table(p):
    c=cone(1.7,1.7,.22,WL,(0,0,1.62),p);cone(1.78,1.78,.08,'FFF3DA',(0,0,1.75),p);cone(.2,.26,1.5,'A8703F',(0,0,.8),p);cone(.95,.8,.18,'A8703F',(0,0,.1),p)
def rug(p):
    for r_,c,z in((2.5,'FF9DB5',.04),(2.05,'FFF3DC',.07),(1.55,'8FCBF5',.1),(.85,'FFD75E',.13)):cone(r_,r_,.08,c,(0,0,z),p,seg=22)
    for i in range(24):a=i*math.pi/12;ball(.13,WH,(math.cos(a)*2.52,math.sin(a)*2.52,.07),p)
def lampf(p):
    cone(.75,.65,.16,NV,(0,0,.08),p);cone(.07,.07,3.1,YL,(0,0,1.65),p);cone(.95,.55,1,'FFE9B0',(0,0,3.45),p,emit=.3);ball(.12,YL,(0,0,4.02),p)
def shelf(p):
    box(3.1,.95,.16,WL,(0,0,.1),p,bev=.04)
    for x in(-1.5,1.5):box(.16,.95,4,WL,(x,0,2.02),p,bev=.04)
    box(3.0,.1,4,'A8703F',(0,.42,2.02),p,bev=.02);box(3.3,1.05,.18,WL,(0,0,4.06),p,bev=.06)
    for z in(1.35,2.65):box(3.0,.9,.14,WL,(0,0,z),p,bev=.03)
    cs=[RD,BL,YL,'67CB6A',PU,'FF9A4D',NV]
    for k,z in enumerate((.2,1.45,2.75)):
        x=-1.32
        for j in range(3 if k==1 else 9): # המדף האמצעי פנוי לחפצים של הילד
            w=.2+.05*((j*3+k)%3);h=.8+.1*((j+k*2)%3);
            if x+w>1.4:break
            box(w,.62,h,cs[(j*2+k*3)%7],(x+w/2,-.06,z+h/2),p,bev=.03);x+=w+.045
def basketf(p):
    cone(.72,.95,.95,'D99A52',(0,0,.48),p)
    for r_,z in((.78,.12),(.86,.45),(.97,.9)):tube([(math.cos(a*math.pi/8)*r_,math.sin(a*math.pi/8)*r_,z) for a in range(17)],.08,'B9783A',p)
    for x,y,c in((-.35,-.2,RD),(.15,-.35,'FFB347'),(.45,.1,'67CB6A'),(-.05,.3,YL)):ball(.36,c,(x,y,1.0),p)
def fridge(p):
    box(1.9,1.5,4,'E9F4FA',(0,0,2.05),p,bev=.2);box(1.92,.12,.06,'A9BDCB',(0,-.74,2.75),p,bev=.01)
    for z in(3.2,2.1):box(.1,.16,.6,'8FA3B8',(-.68,-.82,z),p,bev=.04)
    ball(.14,RD,(.35,-.78,3.4),p);ball(.14,YL,(.05,-.78,3.2),p);ball(.14,'67CB6A',(.4,-.78,3.05),p)
def stove(p):
    box(2.2,1.5,1.9,'FFF3DA',(0,0,.98),p,bev=.12);box(2.3,1.6,.14,NV,(0,0,1.98),p,bev=.05);box(1.5,.1,.95,'39435E',(0,-.74,.85),p,bev=.06);box(1.4,.14,.1,'A9BDCB',(0,-.82,1.42),p,bev=.04)
    for x in(-.55,.55):cone(.4,.4,.06,'5B768C',(x,0,2.08),p)
    cone(.42,.42,.55,RD,(-.55,0,2.38),p);cone(.45,.45,.08,YL,(-.55,0,2.68),p);ball(.09,NV,(-.55,0,2.78),p)
for n in 'table rug lampf shelf basketf fridge stove'.split():F[n]=globals()[n]
# --- עיר ---
def flowerc(c):
    def f(p):
        for x,y,h,s in((0,0,1.5,1),(-.5,.2,1.1,.8),(.5,.12,1.2,.85)):
            tube([(x,y,0),(x+.03,y,h)],.06,'3F9E4D',p);[ball(.27*s,c,(x+math.cos(a*1.2566)*.25*s,y-.05,h+math.sin(a*1.2566)*.25*s),p,(1,.55,1),seg=10) for a in range(5)];ball(.18*s,YL if c!='FFC928' else 'FF7A4D',(x,y-.15,h),p,seg=10)
            ball(.2,GR,(x+.16,y,h*.4),p,(1.4,.4,.5),seg=8)
    return f
for n,c in(('fl1','FF7FA6'),('fl2','FFC928'),('fl3','9B7BEF'),('fl4','FF7A4D'),('fl5','FFFFFF'),('fl6','5AAEF5')):F[n]=flowerc(c)
def bench(p):
    for y in(-.35,0,.35):box(3.2,.28,.14,WL,(0,y,.95),p,bev=.05)
    for z in(1.45,1.85):box(3.2,.14,.3,WL,(0,.55,z),p,bev=.05)
    for x in(-1.3,1.3):box(.2,1.1,.16,NV,(x,.05,.82),p,bev=.04);box(.2,.2,.85,NV,(x,-.35,.42),p,bev=.04);box(.2,.2,2,NV,(x,.5,1),p,bev=.04)
def bushf(p):
    for a,b,s in((-.7,0,.7),(0,.1,.95),(.75,-.05,.72)):ball(s,'58BE5F',(a,b,s*.72),p)
    for x,z,c in((-.6,.9,'FF9DB5'),(.1,1.25,YL),(.7,.85,WH),(0,.6,'FF9DB5')):ball(.13,c,(x,-.75,z),p)
def swing(p):
    for x in(-1.9,1.9):
        for y in(-.9,.9):tube([(x*1.05,y,0),(x,0,3.9)],.12,RD,p)
    tube([(-2.05,0,3.9),(2.05,0,3.9)],.13,YL,p)
    for x,c in((-.85,BL),(.85,'67CB6A')):
        for q in(-.38,.38):tube([(x+q,0,3.85),(x+q,0,1.1)],.035,'8FA3B8',p)
        box(1,.5,.13,c,(x,0,1.05),p,bev=.05)
def slide(p):
    for x in(-.5,.5):tube([(x,1.6,0),(x,1.3,2.9)],.1,BL,p)
    for k in range(5):tube([(-.5,1.55-.06*k,.5+k*.5),(.5,1.55-.06*k,.5+k*.5)],.07,YL,p)
    box(1.35,.9,.14,YL,(0,.95,2.75),p,bev=.04);o=box(1.2,3.5,.12,RD,(0,-1.0,1.5),p,bev=.04);o.rotation_euler.x=math.radians(43)
    for x in(-.6,.6):o=box(.12,3.55,.4,'FF8F8F',(x,-1.0,1.62),p,bev=.04);o.rotation_euler.x=math.radians(43)
    box(1.2,.9,.12,RD,(0,-2.55,.28),p,bev=.04)
    for x in(-.55,.55):tube([(x,.6,2.8),(x,.6,3.5),(x,1.3,3.5),(x,1.3,2.8)],.06,BL,p)
def fence(p):
    for x in(-1.5,-.75,0,.75,1.5):box(.36,.14,1.2,WH,(x,0,.62),p,bev=.1)
    for z in(.42,.88):box(3.7,.1,.17,WH,(0,.08,z),p,bev=.03)
def mail(p):
    box(.24,.24,1.7,'A8703F',(0,0,.85),p,bev=.05);box(.95,1.35,.75,RD,(0,0,2.0),p,bev=.24);box(.7,.08,.1,NV,(0,-.68,2.05),p,bev=.02);box(.06,.5,.12,YL,(.52,.1,2.35),p,bev=.02);box(.06,.14,.4,YL,(.52,.3,2.5),p,bev=.02)
def sand(p):
    for a in range(4):box(3.6,.4,.4,YL if a%2 else RD,(math.sin(a*math.pi/2)*1.7,math.cos(a*math.pi/2)*1.7,.2),p,bev=.08,rot=a*math.pi/2)
    box(3.2,3.2,.2,'F0D79A',(0,0,.12),p,bev=.02);cone(.62,.35,.62,'E9C97F',(-.6,.5,.5),p);cone(.4,.05,.4,'E9C97F',(-.6,.5,1.0),p);cone(.3,.42,.5,BL,(.8,-.4,.45),p);tube([(.42,-.4,.7),(.8,-.4,1.15),(1.18,-.4,.7)],.04,WH,p);o=box(.24,.8,.08,'67CB6A',(.2,-1.0,.3),p,bev=.03)
def miniF(p):
    cone(1.7,1.75,.5,'E8DCC4',(0,0,.25),p);cone(1.45,1.45,.1,'5CC9EE',(0,0,.5),p);cone(.25,.32,1.3,'E8DCC4',(0,0,1),p);cone(.75,.35,.35,'E8DCC4',(0,0,1.7),p);cone(.62,.62,.06,'5CC9EE',(0,0,1.88),p);ball(.2,YL,(0,0,2.05),p)
def rocks(p):
    for x,y,r_,c in((0,0,.8,'B9C6D1'),(.85,-.2,.5,'A9B7C4'),(-.7,-.3,.45,'C9D3DC')):ball(r_,c,(x,y,r_*.5),p,(1.2,1,.8))
for n in 'bench bushf swing slide fence mail sand miniF rocks'.split():F[n]=globals()[n]
# --- חיות טהורות, עצים ופרחים לפי האותיות ---
def eyes(p,x,y,z,r_=.075):
    for q in(-1,1):ball(r_,'16203A',(q*x,y,z),p,(1,.7,1.2));ball(r_*.35,WH,(q*x+r_*.35,y-r_*.7,z+r_*.5),p)
def beast(c,leg,s=1,neck=.35,mz='F6DCC2',hoof='4A3A32',horn=None,spots=None,belly=None,tail=None,fat=1,ear=None):
    def f(p):
        e=E(s=s,p=p);ball(.66,c,(0,.12,1.28),e,(.86*fat,1.32,.86*fat));
        if belly:ball(.6,belly,(0,.1,1.12),e,(.84*fat,1.25,.82*fat))
        for x in(-.3*fat,.3*fat):
            for y in(-.42,.66):cone(.12*fat,.15*fat,.95,leg,(x,y,.55),e);ball(.15*fat,hoof,(x,y-.03,.09),e,(1,1.15,.7))
        hz=1.62+neck;tube([(0,-.5,1.45),(0,-.78,1.5+neck*.5),(0,-.98,hz)],.27*fat,c,e);ball(.38,c,(0,-1.08,hz+.08),e,(.86,1.05,.95));ball(.25,mz,(0,-1.42,hz-.06),e,(1,.85,.8));eyes(e,.2,-1.36,hz+.2)
        for q in(-1,1):ball(.05,'5A3A32',(q*.09,-1.63,hz),e);o=ball(.2,ear or c,(q*.46,-.98,hz+.2),e,(1.35,.5,.65));o.rotation_euler.y=q*.35;ball(.09,'FF9DB0',(q*.24,-1.42,hz-.06),e,(1,.5,.7))
        tube([(-.1,-1.6,hz-.17),(0,-1.63,hz-.22),(.1,-1.6,hz-.17)],.022,'8A4B45',e)
        if horn=='cow':
            for q in(-1,1):tube([(q*.2,-1.02,hz+.38),(q*.42,-1.02,hz+.5),(q*.44,-1.04,hz+.72)],.075,'FFF3DA',e)
        elif horn=='goat':
            for q in(-1,1):tube([(q*.13,-1.05,hz+.38),(q*.2,-.95,hz+.72),(q*.27,-.62,hz+.85),(q*.3,-.4,hz+.7)],.08,'B9A98C',e)
            cone(.13,.02,.36,WH,(0,-1.42,hz-.42),e)
        elif horn=='gaz':
            for q in(-1,1):tube([(q*.12,-1.02,hz+.38),(q*.2,-.86,hz+.75),(q*.16,-.86,hz+1.15)],.06,'5A4634',e)
        elif horn=='deer':
            for q in(-1,1):
                tube([(q*.14,-1.0,hz+.36),(q*.35,-.9,hz+.8),(q*.62,-.86,hz+1.2),(q*.58,-.95,hz+1.65)],.07,'B98A58',e);tube([(q*.35,-.9,hz+.8),(q*.3,-1.2,hz+1.15)],.055,'B98A58',e);tube([(q*.58,-.86,hz+1.12),(q*.92,-.95,hz+1.4)],.055,'B98A58',e)
        if spots:
            for a,b,y,r_ in((1,.35,-.15,.13),(1,.62,.25,.12),(1,.2,.5,.12),(-1,.4,-.1,.13),(-1,.62,.3,.12),(-1,.2,.55,.12),(1,.05,.12,.1),(-1,.05,.15,.1)) if spots!='cow' else ((1,.25,-.15,.36),(-1,.45,.45,.38),(1,.7,.7,.27),(-1,.05,-.3,.26),(1,.6,-.62,.24),(-1,.35,-.68,.25)):
                X=math.cos(b)*.58*fat*math.sqrt(max(.2,1-(y/.9)**2));ball(r_,'4A3428' if spots=='cow' else WH,(a*X,.12+y,1.28+math.sin(b)*.57*fat),e,(.35,1,1))
        if tail=='cow':tube([(0,.98,1.5),(0,1.2,1.2),(.05,1.18,.75)],.05,c,e);ball(.12,'4A3428',(.05,1.18,.66),e,(1,1,1.4));ball(.26,'FFB3BE',(0,.42,.72),e,(1,1,.7));tube([(math.cos(a*.7854)*.3,-.74+math.sin(a*.7854)*.24,1.55+neck*.3) for a in range(9)],.05,RD,e);ball(.14,YL,(0,-1.02,1.4+neck*.3),e)
        else:ball(.17,tail or c,(0,1.0,1.45),e,(1,1,1.2))
    return f
F['cow']=beast('FFFDF7','FFFDF7',1.32,.12,'FFC7B8',horn='cow',spots='cow',tail='cow',fat=1.16)
F['ox']=beast('B4703F','A5632F',1.42,.08,'F3D3B0',horn='cow',tail='cow',fat=1.24)
F['goat']=beast('FFFDF7','F3ECDD',.92,.3,'FFE3CF',horn='goat',ear='F3D9B8')
F['deer']=beast('C98449','B06F39',1.12,.62,'FFE7C6',horn='deer',belly='F3D5A8',tail=WH)
F['fawn']=beast('D9955A','C98449',.72,.42,'FFE7C6',spots='dot',belly='F8DDB4',tail=WH)
F['gazelle']=beast('E0AC6C','D39C5C',.92,.6,'FFF1DA',horn='gaz',belly='FFF6E6',tail='4A3428',fat=.9)
def lambf(p):
    e=E(s=.68,p=p);R2=random.Random(4)
    for i in range(24):
        z=1-2*(i+.5)/24;a=i*2.4;r_=math.sqrt(1-z*z);ball(.36,['FFFFFF','FBF6EC'][i%2],(math.cos(a)*r_*.5,math.sin(a)*r_*.66+.1,1.1+z*.45),e)
    ball(.44,'F6DCC2',(0,-.85,1.55),e,(.9,.95,1));ball(.3,WH,(0,-.75,1.95),e,(1.1,.9,.7));eyes(e,.18,-1.24,1.62,.085);ball(.07,'E9A7A0',(0,-1.29,1.46),e)
    for q in(-1,1):ball(.19,'F6DCC2',(q*.5,-.76,1.62),e,(1.3,.6,.55));ball(.09,'FFA9B4',(q*.26,-1.18,1.44),e,(1,.5,.7))
    for x in(-.28,.28):
        for y in(-.35,.5):cone(.11,.13,.62,'F6DCC2',(x,y,.34),e);ball(.13,'5A4A42',(x,y-.02,.08),e,(1,1.1,.7))
F['lamb']=lambf
def fowl(c,w,comb,tailc,s=1,bk='FFA94D',big=0):
    def f(p):
        e=E(s=s,p=p);ball(.55,c,(0,.05,.85),e,(.86,1.12,.92));tube([(0,-.25,1.05),(0,-.42,1.35),(0,-.46,1.6)],.26,c,e);ball(.31,c,(0,-.48,1.68),e);cone(.12,.01,.3,bk,(0,-.86,1.64),e).rotation_euler.x=math.pi/2;eyes(e,.17,-.72,1.76,.06)
        for q in(-1,1):ball(.36,w,(q*.45,.12,.92),e,(.35,1.1,.72));tube([(q*.18,.02,.42),(q*.18,.0,.06)],.045,bk,e);[tube([(q*.18,0,.05),(q*.18+d,-.2,.04)],.035,bk,e) for d in(-.1,0,.1)]
        for i in range(4 if comb else 0):ball(.1+.03*big,comb,(0,-.66+i*.13,1.98+.05*big+(.05 if i in(1,2) else 0)),e,(.6,1,1.2))
        if comb:ball(.09,comb,(0,-.74,1.42),e,(.7,.7,1.5))
        for i,a in enumerate((-.5,-.25,0,.25,.5) if big else (-.25,0,.25)):
            L=1 if big else .45;tube([(a*.3,.5,1.0),(a*.7,.75+.3*L,1.2+.6*L),(a*1.1,1.0+.35*L,1.15+.55*L),(a*1.3,1.1+.45*L,.95+.15*L)] if big else [(a*.5,.5,1.0),(a,.85,1.3)],.1,tailc[i%len(tailc)],e)
    return f
F['rooster']=fowl('D9703A','B8502A',RD,['2F8F63',NV,'3DB87A'],1.0,big=1)
_hen=fowl('FFFDF7','F3E6CF',RD,[WH])
def hen(p):
    _hen(p)
    for x,y in((.95,-.35),(-.9,-.2),(.75,.65)):ball(.22,'FFD94D',(x,y,.27),p);ball(.16,'FFD94D',(x,y-.12,.5),p);cone(.05,.01,.12,'FF9A3D',(x,y-.3,.5),p).rotation_euler.x=math.pi/2;eyes(p,.0,-9,0,.01) if 0 else [ball(.03,'16203A',(x+q*.08,y-.25,.55),p) for q in(-1,1)]
F['hen']=hen
def duck(p):
    ball(.5,'FFFDF7',(0,.1,.62),p,(.85,1.25,.8));ball(.2,'FFFDF7',(0,.75,.8),p,(.8,1,.9));tube([(0,-.35,.75),(0,-.5,1.05),(0,-.5,1.35)],.19,'3DA873',p);tube([(math.cos(a*.7854)*.2,-.48+math.sin(a*.7854)*.2,1.02) for a in range(9)],.05,WH,p);ball(.29,'3DA873',(0,-.54,1.45),p);ball(.17,'FFB02E',(0,-.88,1.4),p,(1,1.3,.45));eyes(p,.16,-.76,1.54,.055)
    for q in(-1,1):ball(.34,'E5D9C4',(q*.4,.15,.7),p,(.35,1.2,.7));tube([(q*.18,.05,.3),(q*.18,0,.05)],.045,'FF9A3D',p);ball(.13,'FF9A3D',(q*.18,-.08,.05),p,(1,1.4,.3))
F['duck']=duck
def bird(p):
    tube([(0,0,0),(0,0,1.7)],.11,WD,p);tube([(-.75,0,1.72),(.75,0,1.78)],.1,WD,p);ball(.2,GR,(.72,0,1.9),p,(1.4,.6,.5));ball(.2,GR,(-.7,0,1.86),p,(1.4,.6,.5))
    ball(.36,'5AAEF5',(0,.05,2.17),p,(.9,1.15,.95));ball(.25,'FFF3DA',(0,-.15,2.08),p,(.95,.9,1));ball(.26,'5AAEF5',(0,-.22,2.5),p);cone(.08,.01,.2,'FFA94D',(0,-.53,2.48),p).rotation_euler.x=math.pi/2;eyes(p,.13,-.42,2.57,.05);tube([(0,.35,2.2),(0,.8,2.35)],.1,'3C86D0',p)
    for q in(-1,1):ball(.24,'3C86D0',(q*.3,.1,2.2),p,(.35,1.15,.7))
F['bird']=bird
def trunk(p,h=1.7,r_=.24):tube([(0,0,0),(.06,0,h/2),(0,0,h)],r_,'A8703F',p)
def leafy(p,cs,b,fr=None,fs=.2,crown=None):
    for i,a in enumerate(b):ball(a[3],cs[i%len(cs)],a[:3],p)
    if fr:
        for i in range(12):
            a=i*2.4;z=2+.17*(i%9);r_=1.6-.32*abs(z-2.6);x,y=math.cos(a)*r_,math.sin(a)*r_;ball(fs,fr,(x,y,z),p)
            if crown:cone(.05,.1,.12,crown,(x,y,z-fs),p)
B7=((0,0,2.9,1.3),(.85,.1,2.35,.92),(-.85,.05,2.4,.95),(.1,-.75,2.3,.85),(0,.75,2.4,.85),(.4,-.3,3.55,.75),(-.5,.1,3.45,.7))
def ftree(cs,fr,fs=.2,crown=None):
    def f(p):trunk(p);leafy(p,cs,B7,fr,fs,crown)
    return f
F['lemon']=ftree(['58BE5F','49AC55','6CCB6A'],'FFE03A',.21);F['rimon']=ftree(['4FA858','62B867','459A50'],'E2394A',.25,'FFB347');F['fig']=ftree(['6BB85A','5AA64E','7CC769'],'6B3F98',.2)
def olive(p):
    tube([(-.15,0,0),(.2,.05,.7),(-.12,0,1.3),(.1,0,1.9)],.3,'8E7A5E',p);tube([(-.05,0,1.2),(-.6,.1,1.8),(-.9,.1,2.3)],.17,'8E7A5E',p);leafy(p,['9DB58A','8AA678','AFC49C'],((.35,0,2.6,1.0),(-.9,.1,2.5,.8),(0,-.6,2.4,.75),(.1,.6,2.5,.8),(-.2,0,3.2,.85),(.95,.1,2.3,.6)))
    for i in range(14):a=i*2.4;r_=1.5-.05*(i%5);ball(.15,['3E4A22','5E7A2C'][i%2],(math.cos(a)*r_-.1,math.sin(a)*r_*.8,2.1+.14*(i%7)),p,(1,1,1.3))
F['olive']=olive
def cypress(p):trunk(p,.9,.2);[ball(r_,c,(0,0,z),p,(1,1,1.5)) for r_,z,c in((.72,1.6,'2F8A52'),(.68,2.5,'389A5C'),(.54,3.4,'2F8A52'),(.36,4.2,'44A868'))]
F['cypress']=cypress
def palm(dates):
    def f(p):
        pts=[(0,0,0),(.12,0,1.1),(.3,0,2.3),(.35,0,3.5)];tube(pts,.24,'B98350',p);[ball(.29,'A8703F',(.05+.032*k*1.1,0,.35+k*.42),p,(1,1,.4)) for k in range(8)]
        for i in range(8):
            a=i*.7854;c,s=math.cos(a),math.sin(a);tube([(.35,0,3.5),(.35+c*.8,s*.8,4.05),(.35+c*1.6,s*1.6,3.7),(.35+c*2.0,s*2.0,2.9)],.09,'3F9E4D',p)
            for k in range(1,7):
                t=k/6;x=.35+c*2.0*t;y=s*2.0*t;z=3.5+1.55*t-2.1*t*t
                for q in(-1,1):o=ball(.3,['58BE5F','49AC55'][k%2],(x-s*q*.2,y+c*q*.2,z-.07),p,(1.25,.32,.18),seg=8);o.rotation_euler.z=a+q*.85
        if dates:
            for a in(.4,2.5,4.6):[ball(.13,['B5562B','8A3E20'][k%2],(.35+math.cos(a)*.62+.15*math.cos(k*2),math.sin(a)*.62+.15*math.sin(k*2),3.3-k*.1),p,(1,1,1.3)) for k in range(10)]
    return f
F['palm']=palm(0);F['tamar']=palm(1)
def vine(p):
    for x in(-1.4,1.4):
        for y in(-.7,.7):box(.18,.18,2.7,WL,(x,y,1.35),p,bev=.04)
    for x in(-1.6,-.8,0,.8,1.6):box(.12,1.9,.12,WL,(x,0,2.76),p,bev=.03)
    for i in range(20):a=i*2.4;ball(.36,['58BE5F','49AC55','74CC70'][i%3],(1.6*math.cos(a)*math.sqrt(i/20),.75*math.sin(a)*math.sqrt(i/20)*1.1,2.92),p,(1.1,1,.4))
    for x,y in((-1,-.55),(0,-.65),(1,-.55),(-.5,.4),(.6,.4)):
        for k,(n,q) in enumerate(((3,0),(3,.2),(2,.4),(1,.58))):
            for i in range(n):a=i*6.283/n+k;ball(.14,['8E5BE0','7A48CC'][(i+k)%2],(x+math.cos(a)*.15*(n>1),y+math.sin(a)*.15*(n>1),2.5-q),p)
    tube([(1.4,-.85,0),(1.5,-.85,1),(1.35,-.8,2.6)],.09,'A8703F',p)
F['vine']=vine
def clump(head,st=((0,0,1.5,1),(-.5,.2,1.1,.85),(.5,.12,1.2,.9)),leaf=GR):
    def f(p):
        for x,y,h,s in st:tube([(x,y,0),(x+.04,y,h*.5),(x+.03,y,h)],.06,'3F9E4D',p);head(E((x+.03,y-.05,h),s=s,p=p));o=ball(.28,leaf,(x+.2,y,h*.38),p,(1.3,.35,.45));o.rotation_euler.y=-.6;o=ball(.26,leaf,(x-.2,y,h*.28),p,(1.3,.35,.45));o.rotation_euler.y=.6
    return f
def sunh(e):
    for a in range(14):t=a*.4488;o=ball(.2,['FFC928','FFB31F'][a%2],(math.cos(t)*.42,0,math.sin(t)*.42),e,(1.25,.35,.62));o.rotation_euler.y=-t
    cylb=cone(.32,.32,.16,'7A4A28',(0,-.06,0),e);cylb.rotation_euler.x=math.pi/2;[ball(.045,'A8703F',(math.cos(k*2.4)*.05*math.sqrt(k)*1.7,-.15,math.sin(k*2.4)*.05*math.sqrt(k)*1.7),e) for k in range(12)]
F['sunf']=clump(sunh,((0,0,2.3,1.15),(-.75,.25,1.6,.9),(.75,.2,1.8,.95)))
def irish(e):
    for a in(0,2.09,4.19):o=ball(.24,'7B5BE8',(math.cos(a)*.2,math.sin(a)*.2,.02),e,(.8,.8,.5));ball(.21,'A98CF5',(math.cos(a+1.05)*.09,math.sin(a+1.05)*.09,.3),e,(.7,.7,1.35));ball(.08,'FFD75E',(math.cos(a)*.24,math.sin(a)*.24-.02,.14),e)
F['iris']=clump(irish)
def narh(e):
    for a in range(6):t=a*1.0472;o=ball(.2,WH,(math.cos(t)*.27,.02,math.sin(t)*.27),e,(1.15,.35,.72));o.rotation_euler.y=-t
    o=cone(.13,.19,.22,'FFB31F',(0,-.12,0),e);o.rotation_euler.x=math.pi/2;ball(.1,'FF8A2B',(0,-.2,0),e,(1,.4,1))
F['narkis']=clump(narh)
def kalh(e):
    for a in range(7):t=a*.8976;ball(.22,['F0343F','E02936'][a%2],(math.cos(t)*.26,.02,math.sin(t)*.26),e,(1,.4,1))
    ball(.12,'3A2A58',(0,-.12,0),e,(1,.6,1));[ball(.035,'FFE07A',(math.cos(a*.785)*.17,-.13,math.sin(a*.785)*.17),e) for a in range(8)]
F['kalanit']=clump(kalh,((0,0,1.15,1.1),(-.55,.2,.85,.95),(.55,.12,.95,1)))
def rakh(e):
    for a in range(5):t=a*1.2566;o=ball(.15,['FF8FC0','F573AE'][a%2],(math.cos(t)*.13,math.sin(t)*.13,.2),e,(.75,.75,1.9));o.rotation_euler=(-math.sin(t)*.35,math.cos(t)*.35,0)
    ball(.13,'D93F8C',(0,0,-.03),e)
def rak(p):
    clump(rakh,((0,0,1.0,1.15),(-.4,.2,.8,1),(.42,.1,.85,1),(.05,.4,.75,.95)))(p)
    for i in range(7):a=i*.9;ball(.34,['3F9E5B','69B97C'][i%2],(math.cos(a)*.55,math.sin(a)*.5,.14),p,(1,1,.3))
F['rakefet']=rak
def flag(p):
    cone(.42,.36,.24,'E2DCD0',(0,0,.12),p);tube([(0,0,0),(0,0,4.1)],.09,WL,p);ball(.17,YL,(0,0,4.2),p)
    for k,c in enumerate((BL,WH,YL)):
        for i in range(6):o=box(.42,.07,.48,c,(.27+i*.38,.13*math.sin(i*1.1),3.8-k*.45+.05*math.sin(i*1.1)),p,bev=.02)
F['flag']=flag
def kupas(p):cone(.62,.55,.2,'CFC8BC',(0,0,.1),p);cone(.14,.16,1.1,NV,(0,0,.7),p);q_kupa(E((0,0,1.2),s=.85,p=p))
def well(p):
    for i in range(14):
        a=i*.4488
        for k in range(3):box(.52,.36,.33,['CFC8BC','E2DCD0','BDB6AA'][(i+k)%3],(math.cos(a+k*.2)*1.12,math.sin(a+k*.2)*1.12,.18+k*.33),p,bev=.07,rot=a+k*.2+math.pi/2)
    cone(1,1,.08,'5CC9EE',(0,0,.7),p)
    for x in(-1.15,1.15):box(.18,.18,2.4,WD,(x,0,1.6),p,bev=.04)
    tube([(-1.25,0,2.2),(1.25,0,2.2)],.1,WL,p);tube([(0,0,2.2),(0,0,1.5)],.035,'E9D7B4',p);cone(.22,.3,.4,WL,(0,0,1.3),p)
    for q in(-1,1):o=box(3,1.15,.14,RD,(0,q*.48,3.0),p,bev=.04);o.rotation_euler.x=-q*.62
F['well']=well
def pondc(p):
    for i in range(12):a=i*.5236;ball(.4,['CFC8BC','E2DCD0','BDB6AA'][i%3],(math.cos(a)*1.9,math.sin(a)*1.45,.12),p,(1.1,1,.6))
    cone(1.85,1.85,.16,'5CC9EE',(0,0,.1),p).scale=(1,.76,1)
    for x,y in((-.8,.4),(.8,-.3)):cone(.36,.36,.05,'58BE5F',(x,y,.2),p);ball(.13,'FF9FC0',(x,y,.28),p)
    for x in(-1.5,-1.3,-1.68):tube([(x,.75,.1),(x+.05,.75,1.3)],.04,'4FA858',p);ball(.09,'8A5A33',(x+.05,.75,1.35),p,(1,1,2.4))
F['pondc']=pondc
def lul(p):
    for x in(-.9,.9):
        for y in(-.6,.6):box(.16,.16,.8,WD,(x,y,.4),p,bev=.03)
    box(2.3,1.7,1.5,'F3B562',(0,0,1.4),p,bev=.08);cyl=cone(.4,.4,.1,'4A3428',(-.45,-.86,1.35),p);cyl.rotation_euler.x=math.pi/2;box(.6,.08,.55,WH,(.6,-.86,1.45),p,bev=.03);[box(.05,.12,.55,WD,(.45+i*.15,-.88,1.45),p,bev=.01) for i in range(3)]
    for q in(-1,1):o=box(2.7,1.25,.14,RD,(0,q*.5,2.5),p,bev=.04);o.rotation_euler.x=-q*.6
    o=box(.55,1.5,.08,WL,(-.45,-1.45,.5),p,bev=.02);o.rotation_euler.x=.72;[ball(.13,'FFF3DA',(.5+i*.25,-1.15,.13),p,(1,1,1.3)) for i in range(3)]
F['lul']=lul
def mill(p):
    cone(1.45,.95,3.6,'FFF4DF',(0,0,1.8),p);cone(1.2,.08,1.1,'4F8FE0',(0,0,4.1),p);box(.75,.2,1.3,WD,(0,-1.36,.7),p,bev=.06);box(.55,.2,.55,'9FE3FF',(0,-1.1,2.4),p,bev=.06)
F['mill']=mill
def millw(p):
    for a in range(4):
        e=E((0,0,0),p=p);e.rotation_euler.y=a*math.pi/2+.4;box(.12,.1,2.1,WD,(0,0,1.05),e,bev=.02);box(.6,.06,1.5,WH,(.32,0,1.3),e,bev=.02);[box(.62,.09,.06,'C98A4E',(.32,0,.7+i*.4),e,bev=.01) for i in range(4)]
    ball(.2,YL,(0,-.1,0),p)
F['millw']=millw
LIMB.add('f_millw')
def arch(p):
    P=[(-1.55,.15+k*.33) for k in range(6)]+[(-1.55*math.cos(k*math.pi/12),2.05+1.35*math.sin(k*math.pi/12)) for k in range(13)]+[(1.55,1.8-k*.33) for k in range(6)]
    for i,(x,z) in enumerate(P):ball(.36,['58BE5F','49AC55','74CC70'][i%3],(x,0,z),p);ball(.17,['FF7FA6','FFC928',WH,'9B7BEF','FF7A4D'][i%5],(x+.13*(-1)**i,-.32,z+.05),p)
F['arch']=arch
def cart(p):
    box(2.2,1.3,.7,'C98A4E',(0,0,1.0),p,bev=.08);box(2.3,1.4,.12,'A8703F',(0,0,1.36),p,bev=.03)
    for y in(-.8,.8):o=cone(.55,.55,.14,RD,(.35,y,.56),p);o.rotation_euler.x=math.pi/2;o=cone(.2,.2,.2,YL,(.35,y,.56),p);o.rotation_euler.x=math.pi/2
    for y in(-.45,.45):tube([(-1.05,y,1.0),(-2.0,y,.75)],.07,'A8703F',p)
    cone(.1,.1,.8,'A8703F',(-.8,0,.4),p)
    for i in range(16):a=i*2.4;r_=.24*math.sqrt(i);ball(.26,['FF7FA6','FFC928','58BE5F',WH,'9B7BEF'][i%5],(math.cos(a)*r_,math.sin(a)*r_*.6,1.62-.02*i),p)
F['cart']=cart
def ballc(p):
    ball(.7,RD,(0,0,.7),p);[ball(.705,c,(0,0,.7),p,(1.005,.36,1.005) if k else (.36,1.005,1.005)) for k,c in enumerate((WH,YL))]
F['kadur']=ballc
# --- תחנות הבתים ---
def stand(p,r=1.5):cone(r,r*.92,.75,'E9D7B4',(0,0,.38),p);cone(r*1.06,r*1.06,.14,YL,(0,0,.8),p)
def st(f,z=.87,s=1):
    def g(p):stand(p);f(E((0,0,z),s=s,p=p))
    return g
def q_kipa(p):
    for x,y,z,c in((-.75,0,0,NV),(.75,0,0,RD),(0,-.55,0,'3DB87A'),(0,.2,.45,'9B7BEF')):ball(.62,c,(x,y,z+.1),p,(1,1,.72));tube([(x+math.cos(a*math.pi/8)*.6,y+math.sin(a*math.pi/8)*.6,z+.16) for a in range(17)],.045,YL,p)
def q_tefilin(p):
    for x in(-.7,.7):box(1.0,1.15,.18,'20263A',(x,0,.1),p,bev=.04);box(.78,.78,.72,'20263A',(x,-.08,.52),p,bev=.05)
    tube([(-.7,.5,.12),(-.2,.9,.1),(.3,.7,.1),(.7,.5,.12)],.06,'20263A',p)
def q_etrog(p):
    box(1.9,1.4,.7,'C98A4E',(0,0,.35),p,bev=.1);ball(.68,'FFD93B',(0,-.05,1.0),p,(.85,.85,1.15));ball(.16,'FFD93B',(0,-.05,1.78),p);tube([(0,-.05,1.82),(0,-.05,1.98)],.05,'8A5A33',p)
    for a in range(7):ball(.24,'FFF3DA',(math.cos(a*.9)*.72,math.sin(a*.9)*.45,.74),p)
def q_dvash(p):cone(.85,.95,1.4,'FFAE2B',(0,0,.7),p);cone(1.0,1.0,.22,'E8743B',(0,0,1.5),p);e=E((.25,0,1.6),(0,.35,0),p=p);tube([(0,0,0),(0,0,1.1)],.07,WL,e);[ball(.24,WL,(0,0,.1+k*.14),e,(1,1,.35)) for k in range(4)];ball(.2,YL,(-1.1,-.4,1.7),p,(1.3,1,1));ball(.13,NV,(-1.3,-.4,1.7),p)
def q_raashan(p):tube([(0,0,0),(0,0,1.5)],.13,'A8703F',p);box(1.7,.7,.75,RD,(.35,0,1.5),p,bev=.1);box(1.75,.75,.12,YL,(.35,0,1.9),p,bev=.04);box(1.75,.75,.12,YL,(.35,0,1.1),p,bev=.04);ball(.22,'9B7BEF',(0,0,.0),p)
def q_suka(p):
    for x in(-1,1):
        for y in(-.6,.6):box(.14,.14,1.8,WL,(x,y,.9),p,bev=.03)
    for k in range(5):tube([(-1.2+k*.6,-.9,1.86),(-1.2+k*.6,.9,1.86)],.1,'58BE5F',p)
    for x,c in((-.6,RD),(0,YL),(.6,PU)):ball(.2,c,(x,-.5,1.45),p)
def q_shofar(p):
    pts=[(-1.1,0,.5),(-.4,0,.35),(.4,0,.6),(.95,0,1.5)];
    for i in range(13):
        t=i/12;x=-1.1+2.05*t;z=.55-.5*math.sin(t*2.1)*.35+1.1*t*t;ball(.13+.3*t*t,['D9B27A','C99A5E'][i%2] if 0 else 'D3A468',(x,0,z),p)
    cone(.45,.5,.12,'A8703F',(.98,0,1.72),p).rotation_euler.y=.5
def q_tzitzit(p):
    box(1.9,.2,1.9,WH,(0,0,1.35),p,bev=.06);cone(.42,.42,.3,'E9D7B4',(0,-.02,2.05),p).rotation_euler.x=math.pi/2
    for z in(.62,.8):box(1.92,.22,.09,NV,(0,0,z),p,bev=.02)
    for x in(-.82,.82):
        for k in(-1,0,1):tube([(x+k*.05,0,.42),(x+k*.08,0,-.1)],.03,WH,p)
def q_kupa(p):b=.45;box(2.5*b*1.3,1.7*b*1.3,2.4*b*1.2,'4FA9F0',(0,0,.68),p,bev=.12);box(1.65,1.15,.2,YL,(0,0,1.36),p,bev=.07);box(.7,.24,.08,NV,(0,-.1,1.48),p,bev=.02);ball(.2,'FF6F86',(-.13,-.52,.8),p,(1,.4,1));ball(.2,'FF6F86',(.13,-.52,.8),p,(1,.4,1));ball(.2,'FF6F86',(0,-.52,.62),p,(1,.4,1))
def q_lulav(p):
    for x,h in((0,2.9),(-.12,2.6),(.12,2.6)):tube([(x,0,.1),(x,0,h)],.08,'8BC34A',p)
    for q in(-1,1):
        for j in range(5):ball(.15,'2F8F4E' if q<0 else '9CCB6B',(q*(.3+.03*j),0,.7+j*.25),p,(1,.6,1))
    ball(.42,'FFD93B',(.95,-.2,.45),p,(.88,.88,1.1))
def q_havdala(p):
    for k,c in enumerate((WH,'6FA8FF','FFD75E')):tube([(math.cos(k*2.094+i*.7)*.13,math.sin(k*2.094+i*.7)*.13,.2+i*.16) for i in range(11)],.13,c,p)
    cone(.42,.3,.2,YL,(0,0,.12),p);ball(.2,'FFB02E',(0,0,2.05),p,(1,1,1.7));cone(.3,.22,.12,'D5E0EC',(-.85,0,.06),p);cone(.07,.07,.35,'D5E0EC',(-.85,0,.3),p);box(.46,.46,.45,'D5E0EC',(-.85,0,.66),p,bev=.05);cone(.34,.03,.42,YL,(-.85,0,1.08),p);d_cup(E((.9,0,0),s=.5,p=p))
def hrt(s,n=40):
    from shapely.geometry import Polygon
    q=[(s*math.sin(i*6.2832/n)**3,s*(13*math.cos(i*6.2832/n)-5*math.cos(i*12.5664/n)-2*math.cos(i*18.85/n)-math.cos(i*25.133/n))/16) for i in range(n)]
    return list(Polygon(q).buffer(-.16*s).buffer(.3*s).buffer(-.14*s).simplify(.02*s).exterior.coords)[:-1]
def poly2(pts,d,c,p,bev,loc):
    cu=bpy.data.curves.new('p','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=d;cu.bevel_depth=bev;sp=cu.splines.new('POLY');sp.points.add(len(pts)-1);sp.use_cyclic_u=True
    for a,q in zip(sp.points,pts):a.co=(q[0],q[1],0,1)
    cu.materials.append(mat(c));o=bpy.data.objects.new('p',cu);o.rotation_euler.x=math.pi/2;o.location=loc;return link(o,p)
def q_lev(p):poly2(hrt(1.15),.2,'FF5D7D',p,.2,(0,0,1.25));poly2(hrt(.85),.04,'FF8FA6',p,.05,(0,-.38,1.3));poly2(hrt(.3),.05,YL,p,.05,(1.3,0,.5))
def q_zayit(p):
    cone(.85,.9,.45,'CFC8BC',(-.55,0,.22),p);o=cone(.5,.5,.28,'E2DCD0',(-.35,0,.95),p);o.rotation_euler.y=math.pi/2;tube([(-1.2,0,.95),(.2,0,.95)],.06,'A8703F',p);[ball(.12,['5E7A2C','3E5426'][i%2],(-.55+math.cos(i)*.62,math.sin(i)*.62,.52),p) for i in range(7)]
    cone(.36,.46,.7,'D98F55',(.85,0,.4),p);cone(.46,.2,.4,'D98F55',(.85,0,.95),p);cone(.24,.24,.12,'F0C08A',(.85,0,1.2),p);ball(.17,'D5C93C',(.42,-.35,.35),p,(1,1,1.5))
def q_talit(p):
    box(2.2,1.3,.5,WH,(0,0,.28),p,bev=.14);box(2.0,1.2,.4,WH,(0,0,.7),p,bev=.14)
    for x in(-.75,-.5,.5,.75):box(.14,1.34,.95,'2E3345',(x,0,.47),p,bev=.03)
    box(.7,1.24,.08,'E3CE8A',(0,0,.92),p,bev=.02)
    for x in(-.95,.95):[tube([(x+k*.06,-.62,.3),(x+k*.09,-.85,.02),(x+k*.12,-1.0,-.2)],.03,WH,p) for k in(-1,0,1)]
def q_yayin(p):
    d_cup(E((-.65,0,0),s=.72,p=p));cone(.34,.34,1.1,'2F6B46',(.6,0,.55),p);cone(.34,.12,.35,'2F6B46',(.6,0,1.25),p);cone(.12,.12,.5,'2F6B46',(.6,0,1.6),p);cone(.35,.35,.5,'FFF4DF',(.6,0,.5),p);cone(.14,.14,.2,'8E2A4E',(.6,0,1.85),p)
    for i in range(9):ball(.16,['8E5BE0','7A48CC'][i%2],(1.2+.2*(i%3-1),-.25+.05*i,.16+.2*(i//3)),p)
def q_sidur(p):d_book(E(s=.95,p=p))
def q_arava(p):
    cone(.42,.6,.9,'4FA9F0',(0,0,.45),p);tube([(math.cos(a*.7854)*.6,math.sin(a*.7854)*.6,.88) for a in range(9)],.06,YL,p)
    for i,(x,h) in enumerate(((-.75,2.2),(-.35,2.6),(0,2.8),(.35,2.6),(.75,2.2))):
        tube([(x*.4,0,.7),(x*.8,0,1.6),(x*1.15,0,h)],.05,'8A4B35',p)
        for k in range(6):o=ball(.2,['7CC45A','63B24A'][k%2],(x*(.6+.09*k)+(.14 if k%2 else -.14),-.05,1.15+(h-1.15)*k/5),p,(.4,.35,1.25));o.rotation_euler.y=.5 if k%2 else -.5
def q_pesach(p):
    cone(1.25,1.25,.1,'EAF4FF',(0,0,.05),p)
    for z in(.18,.34,.5):cone(1.05,1.05,.12,'F0D49A',(0,0,z),p);[ball(.1,['C98B45','B87636'][i%2],(math.cos(i*2.4)*.27*math.sqrt(i),math.sin(i*2.4)*.27*math.sqrt(i),z+.06),p,(1,1,.25)) for i in range(13)]
    o=cone(.8,.8,.12,'F0D49A',(0,.35,1.35),p);o.rotation_euler.x=1.3;[ball(.1,['C98B45','B87636'][i%2],(math.cos(i*2.4)*.21*math.sqrt(i),.27+.05*math.sin(i*2.4),1.35+math.sin(i*2.4)*.2*math.sqrt(i)),p,(1,.3,1)) for i in range(12)]
def q_shma(p):
    d_bed(E((0,.1,0),s=.72,p=p));ball(.42,'FFE07A',(.95,.3,2.3),p);[ball(.09,'FFE69A',(x,.3,z),p) for x,z in((-.9,2.2),(-.3,2.6),(.3,2.15))]
F['kupas']=kupas
# --- סחורה לשוק ---
def bk(c,t,tc=YL):
    def f(p):
        box(1.5,.42,1.95,'FFF8E6',(.06,0,1.02),p,bev=.04);[box(1.62,.1,2.05,c,(0,y,1.03),p,bev=.05) for y in(-.24,.24)];box(.16,.56,2.05,c,(-.78,0,1.03),p,bev=.07);[box(w,.05,h_,tc,(x,-.3,z),p,bev=.01) for x,z,w,h_ in((.05,1.88,1.25,.05),(.05,.2,1.25,.05),(-.57,1.04,.05,1.7),(.67,1.04,.05,1.7))]
        t(p,tc)
    return f
def tx(a,s_=.8,z=1.05):return lambda p,c:text(a,s_,c,(.05,-.31,z),p,depth=.04,bevel=0)
F['sidurb']=bk('A8385F',tx('סדור',.52));F['chumashb']=bk('2F8F63',tx('חמש',.58));F['tehilim']=bk('3558A8',tx('תהלים',.42))
def sip(p,c):
    ball(.3,YL,(.05,-.28,1.35),p,(1,.3,1));[tube([(.05+math.cos(a*.785)*.38,-.3,1.35+math.sin(a*.785)*.38),(.05+math.cos(a*.785)*.5,-.3,1.35+math.sin(a*.785)*.5)],.035,YL,p) for a in range(8)];ball(.3,'5CBB4C',(-.2,-.28,.55),p,(1.3,.3,.8));ball(.28,'7CCB5A',(.35,-.28,.5),p,(1.2,.3,.8))
F['sipur']=bk('4FA9F0',sip,WH)
def cake(p):
    cone(1.15,1.15,.08,'EAF4FF',(0,0,.04),p);cone(.95,.95,.45,'F4B6C6',(0,0,.32),p);cone(.97,.97,.1,WH,(0,0,.56),p);cone(.66,.66,.42,'FFE9C9',(0,0,.8),p);cone(.68,.68,.1,'FF8FB0',(0,0,1.02),p);[ball(.12,WH,(math.cos(a*.6283)*.9,math.sin(a*.6283)*.9,.63),p) for a in range(10)];[ball(.13,'E2394A',(math.cos(a*1.2566)*.45,math.sin(a*1.2566)*.45,1.13),p) for a in range(5)];ball(.17,'E2394A',(0,0,1.15),p)
F['cake']=cake
def bread(p):
    box(2.1,1.0,.9,'C9803C',(0,0,.48),p,bev=.3);[ball(.5,'DE9A54',(x,0,.85),p,(.75,1,.62)) for x in(-.75,-.25,.25,.75)];[box(.08,.8,.06,'F3CE93',(x,0,1.14),p,bev=.02) for x in(-.5,0,.5)]
F['bread']=bread;F['honey']=lambda p:q_dvash(E(s=.8,p=p));F['raash']=lambda p:q_raashan(E(s=.9,p=p))
def cookies(p):
    cone(1.05,1.0,.08,'EAF4FF',(0,0,.05),p)
    for i,(x,y,z) in enumerate(((-.4,-.2,.16),(.42,-.15,.16),(0,.4,.16),(0,-.02,.33))):cone(.44,.42,.16,'D9A055',(x,y,z),p);[ball(.06,['6B3A20','E2394A','4FA9F0'][k%3],(x+.24*math.cos(k*1.05+i),y+.24*math.sin(k*1.05+i),z+.09),p) for k in range(6)]
F['cookies']=cookies
def svivon(p):
    e=E((0,0,.05),p=p);e.rotation_euler.y=.12;cone(.03,.52,.6,PU,(0,0,.32),e);box(.78,.78,.8,PU,(0,0,1.0),e,bev=.07);cone(.09,.09,.55,YL,(0,0,1.65),e);ball(.13,YL,(0,0,1.95),e);text('נ',.6,WH,(0,-.41,1.0),e,depth=.03,bevel=0)
F['svivon']=svivon
def doll(p):
    cone(.72,.25,1.15,'FF7FA6',(0,0,.62),p);cone(.74,.74,.09,WH,(0,0,.1),p);ball(.4,'FFD9B3',(0,0,1.5),p);ball(.44,'8A5A33',(0,.08,1.58),p);[ball(.17,'8A5A33',(q*.45,.05,1.38-.18*k),p) for q in(-1,1) for k in range(2)];ball(.41,'FFD9B3',(0,-.05,1.47),p,(.95,.95,.92));eyes(p,.14,-.42,1.52,.05);tube([(-.1,-.42,1.36),(0,-.44,1.31),(.1,-.42,1.36)],.02,'C24A4A',p);[tube([(q*.24,0,1.05),(q*.6,-.05,.8)],.1,'FF7FA6',p) for q in(-1,1)];[ball(.11,'FFD9B3',(q*.63,-.05,.76),p) for q in(-1,1)];[ball(.13,'4FA9F0',(q*.13,-.2,1.95),p,(1,.5,.7)) for q in(-1,1)]
F['doll']=doll
def kite(p):
    e=E((0,0,1.6),p=p);e.rotation_euler.y=.35
    for x,z,c in((-.45,.5,RD),(.45,.5,YL),(-.45,-.62,BL),(.45,-.62,'5CBB4C')):
        me=bpy.data.meshes.new('t');X=1 if x>0 else -1;Z=1.05 if z>0 else -1.35;me.from_pydata([(0,-.04,0),(X*.95,-.04,0),(0,-.04,Z),(0,.04,0),(X*.95,.04,0),(0,.04,Z)],[],[(0,1,2),(3,5,4),(1,4,5,2),(0,2,5,3),(0,3,4,1)]);me.materials.append(mat(c));link(bpy.data.objects.new('t',me),e)
    tube([(0,-.07,-1.35),(0,-.07,1.05)],.03,WD,e);tube([(-.95,-.07,0),(.95,-.07,0)],.03,WD,e);tube([(0,0,-1.35),(.25,0,-1.6),(-.15,0,-1.9),(.2,0,-2.1)],.03,WH,e);[ball(.1,[RD,YL,BL][k],(.12-.1*k,0,-1.55-.2*k),e,(1.4,.5,.7)) for k in range(3)]
F['kite']=kite
# --- בית הכנסת: ספר תורה זקוף, ארון קודש, בימה, ספסלים ומחיצה ---
def torah(p,w=.62,h=1.5): # פתוח: שני עצי חיים זקופים, והיריעה ביניהם
    for q in(-1,1):
        cone(.2,.2,h,'FFF1D2',(q*w,0,h/2+.42),p);cone(.075,.075,h+1.1,WD,(q*w,0,h/2+.42),p)
        for z in(.38,h+.46):cone(.32,.32,.09,WD,(q*w,0,z),p);cone(.27,.27,.04,YL,(q*w,0,z+(.06 if z>1 else -.06)),p)
        for z in(-.1,h+.98):ball(.14,YL,(q*w,0,z),p,(1,1,1.25))
    box(w*2-.05,.05,h,'FFF6E0',(0,-.12,h/2+.42),p,bev=0)
    for k in range(7):
        for x in(-.24,.24):box(.36,.03,.045,'3A3F55',(x,-.155,h+.24-k*.19),p,bev=0)
def d_scroll(p):e=E((0,0,.24),s=.98,p=p);e.rotation_euler.x=-.16;torah(e)
F['scroll']=d_scroll
def mantle(p): # סגור, במעיל ובכתר
    box(.98,.5,1.5,'2F4FA8',(0,0,1.0),p,bev=.2);box(1.0,.52,.1,YL,(0,0,.42),p,bev=.04);box(1.0,.52,.08,YL,(0,0,1.55),p,bev=.03)
    cone(.05,.2,.24,YL,(0,-.27,1.12),p).rotation_euler.x=0;ball(.15,YL,(0,-.26,1.02),p,(1,.4,1))
    for q in(-1,1):cone(.07,.07,.4,WD,(q*.27,0,.12),p);cone(.14,.14,.06,WD,(q*.27,0,-.04),p);cone(.08,.08,.3,WD,(q*.27,0,1.85),p)
    cone(.42,.5,.26,YL,(0,0,1.98),p);[ball(.085,[RD,BL,GR][k%3],(.47*math.cos(k*.785),.47*math.sin(k*.785),2.17),p) for k in range(8)];ball(.17,YL,(0,0,2.2),p)
def aron(p):
    W=3.5
    box(W+1.2,1.9,.3,'E9D7B4',(0,-.1,.15),p,bev=.08);box(W+.7,1.6,.26,'F6E8C8',(0,.02,.42),p,bev=.08)
    box(W,.16,4.0,'8A5028',(0,.62,2.5),p,bev=0)
    for q in(-1,1):
        box(.2,1.2,4.0,WL,(q*(W/2-.1),.06,2.5),p,bev=.05);cone(.21,.21,3.6,'FFF4DF',(q*(W/2+.02),-.66,2.5),p);cone(.3,.26,.22,YL,(q*(W/2+.02),-.66,.7),p);cone(.24,.33,.26,YL,(q*(W/2+.02),-.66,4.35),p)
    box(W+.8,1.65,.42,WL,(0,-.05,4.66),p,bev=.1);box(W+.95,1.75,.12,YL,(0,-.05,4.92),p,bev=.04)
    box(W-.6,1.2,.5,WL,(0,.05,5.18),p,bev=.18);cone(.55,.66,.36,YL,(0,-.05,5.6),p);[ball(.11,[RD,BL,GR][k%3],(.6*math.cos(k*.785),-.05+.6*math.sin(k*.785),5.84),p) for k in range(8)];ball(.24,YL,(0,-.05,5.88),p)
    box(W-.4,1.1,.12,WL,(0,.06,.62),p,bev=.03)
    for x in(-.78,.78):mantle(E((x,.1,.78),s=.96,p=p))
    tube([(-W/2+.1,-.5,4.36),(W/2-.1,-.5,4.36)],.06,YL,p)
    # נר תמיד
    tube([(0,-1.0,5.0),(0,-1.0,4.75)],.025,YL,p)
F['aronk']=aron
def paro(p): # חצי פרוכת, נתלית מהצד השמאלי שלה (x=0) כלפי ימין
    for k in range(6):box(.3,.16,3.45,'7A2348' if k%2 else '8E2A55',(.14+k*.262,-.03*(k%2),-1.75),p,bev=.07)
    box(1.6,.2,.16,YL,(.8,-.02,-3.42),p,bev=.03);[cone(.03,.05,.2,YL,(.1+k*.2,-.02,-3.6),p) for k in range(8)];box(1.6,.2,.4,'5E1738',(.8,-.03,-.14),p,bev=.05);box(1.6,.22,.06,YL,(.8,-.03,-.36),p,bev=.02)
F['paroc']=paro
def bima(p):
    cone(2.2,2.25,.3,'E9D7B4',(0,0,.15),p);cone(2.27,2.27,.07,YL,(0,0,.32),p)
    for k in range(9):
        a=math.radians(-50+k*35)
        if k in(8,):continue
        cone(.07,.07,.95,WL,(2.0*math.cos(a),2.0*math.sin(a),.82),p);ball(.12,YL,(2.0*math.cos(a),2.0*math.sin(a),1.34),p)
    tube([(2.0*math.cos(math.radians(d)),2.0*math.sin(math.radians(d)),1.28) for d in range(-50,196,12)],.07,WL,p)
    box(2.3,1.1,1.25,WL,(0,.1,.95),p,bev=.06);box(1.7,.06,.7,'8A5028',(0,-.46,.95),p,bev=.02)
    e=E((0,.1,1.66),p=p);e.rotation_euler.x=.2;box(2.6,1.7,.16,'8E2A55',(0,0,0),e,bev=.05);box(2.62,.05,.3,'8E2A55',(0,-.84,-.14),e,bev=.02);box(2.62,.06,.05,YL,(0,-.85,-.28),e,bev=0)
    t=E((0,-.95,.17),s=.92,p=e);t.rotation_euler.x=-math.pi/2+.0;torah(t,w=.66,h=1.15)
F['bimat']=bima
def bench(p):
    box(2.7,.95,.16,WL,(0,0,.92),p,bev=.05);b=box(2.7,.14,1.2,WL,(0,.46,1.55),p,bev=.05);b.rotation_euler.x=-.1
    for q in(-1,1):box(.16,1.0,1.35,'8A5028',(q*1.32,.02,.68),p,bev=.05);ball(.13,'8A5028',(q*1.32,-.38,1.38),p)
    box(2.5,.12,.4,'8A5028',(0,.2,.5),p,bev=.03)
F['spsal']=bench
def shten(p):
    box(2.7,.75,.12,WL,(0,0,1.62),p,bev=.04).rotation_euler.x=.22;box(2.6,.14,1.45,'8A5028',(0,.1,.8),p,bev=.04)
    for q in(-1,1):box(.14,.7,1.6,'8A5028',(q*1.28,.05,.8),p,bev=.05);b=box(.62,.42,.14,[BL,RD][q>0],(q*.65,-.04,1.76),p,bev=.04);b.rotation_euler.x=.22
F['shten']=shten
def mech(p):
    box(3.0,.2,1.0,WL,(0,0,.5),p,bev=.05);box(2.7,.23,.6,'8A5028',(0,0,.5),p,bev=.05)
    for q in(-1,0,1):box(.18,.24,3.0,WL,(q*1.45,0,1.5),p,bev=.05)
    box(3.1,.28,.18,WL,(0,0,3.02),p,bev=.06);[ball(.14,YL,(q*1.45,0,3.2),p) for q in(-1,1)]
    for q in(-1,1):
        for k in range(5):
            for d in(-1,1):b=box(.07,.05,1.45,'E3B06C',(q*.73+(k-2)*.0,0,1.18+k*.4),p,bev=0);b.rotation_euler.y=d*1.05
F['mech']=mech
def amud(p):
    box(1.3,.9,1.7,WL,(0,0,.85),p,bev=.08);box(1.0,.05,1.1,'8A5028',(0,-.46,.85),p,bev=.03);b=box(1.5,1.1,.14,WL,(0,0,1.8),p,bev=.05);b.rotation_euler.x=.25;b=box(.8,.6,.12,BL,(0,-.05,1.93),p,bev=.04);b.rotation_euler.x=.25
F['amud']=amud
# --- חגים, כלי נגינה וכלי בית (READ-033, READ-038) ---
def chnk(p,lit=0): # חנוכייה בקנים ישרים באלכסון, כל הנרות בגובה אחד, והשמש גבוה מעליהם
    cone(.62,.5,.16,YL,(0,0,.08),p);cone(.36,.2,.14,YL,(0,0,.22),p);cone(.075,.075,1.72,YL,(0,0,1.1),p);ball(.13,YL,(0,0,.55),p);ball(.11,YL,(0,0,.95),p)
    for i in range(1,5):
        x=.36*i;z0=1.62-x*.92
        for q in(-1,1):tube([(0,0,z0),(q*x,0,1.62)],.05,YL,p);cone(.1,.13,.12,YL,(q*x,0,1.66),p);cone(.055,.055,.4,WH if i%2 else '9AD4FF',(q*x,0,1.9),p)
    cone(.11,.14,.13,YL,(0,0,2.0),p);cone(.06,.06,.42,'FFB3C7',(0,0,2.26),p)
F['chnk']=chnk
def flame(p):ball(.1,'FFB52E',(0,0,.12),p,(.72,.72,1.5));ball(.055,'FFF3B0',(0,-.04,.09),p,(.7,.7,1.4))
F['flame']=flame
def latke(p):
    cone(.95,.75,.12,'EAF4FF',(0,0,.06),p);cone(1.0,1.0,.03,BL,(0,0,.12),p)
    for x,y,z in((-.36,-.12,.2),(.36,-.16,.2),(0,.34,.2),(0,-.03,.34)):b=ball(.4,'D9963A',(x,y,z),p,(1,1,.26));[ball(.07,'F2C063',(x+.24*math.cos(k*1.3),y+.24*math.sin(k*1.3),z+.075),p) for k in range(5)]
F['latke']=latke
def megil(p):
    for x in(-.62,.62):cone(.17,.17,1.25,'FFF1D2',(x,0,.95),p);cone(.06,.06,1.9,WD,(x,0,.95),p);ball(.13,YL,(x,0,1.92),p);ball(.11,YL,(x,0,.04),p)
    box(1.1,.04,1.2,'FFF6E0',(0,-.08,.95),p,bev=0)
    for k in range(6):
        for x in(-.22,.22):box(.36,.03,.04,'3A3F55',(x,-.11,1.4-k*.18),p,bev=0)
F['megil']=megil
def misl(p):
    box(1.5,1.0,.62,'D99A5E',(0,0,.31),p,bev=.1);box(1.56,1.06,.1,RD,(0,0,.6),p,bev=.03);tube([(-.72,0,.6),(-.5,0,1.5),(.5,0,1.5),(.72,0,.6)],.06,'B97B45',p)
    ball(.26,RD,(-.4,-.12,.78),p);ball(.24,'FF9F3A',(.08,.14,.78),p);cone(.13,.13,.62,'7A3FB0',(.46,.1,.95),p);cone(.06,.06,.2,'7A3FB0',(.46,.1,1.34),p)
    for x in(-.08,.2):b=cone(.2,.02,.24,'E9B96A',(x,-.26,.76),p,seg=3)
    ball(.13,YL,(-.18,0,1.5),p,(1.2,.6,.8));ball(.13,YL,(.18,0,1.5),p,(1.2,.6,.8));ball(.08,YL,(0,-.02,1.5),p)
F['misl']=misl
def matza(p):
    cone(1.05,.85,.1,'EAF4FF',(0,0,.05),p)
    for k in range(3):
        cone(.84,.84,.07,'E9C98A' if k%2 else 'F0D49A',(0,0,.15+k*.1),p)
    for i in range(-3,4):
        for j in range(-3,4):
            if i*i+j*j<11:ball(.045,'A9713A',(i*.22,j*.22,.39),p,(1,1,.4))
F['matza']=matza
def maror(p):
    cone(.85,.7,.1,'EAF4FF',(0,0,.05),p)
    for k in range(9):a=k*.698;b=ball(.42,['6CC04A','8FD65E','4FA83F'][k%3],(.34*math.cos(a),.34*math.sin(a),.42+.05*(k%2)),p,(.75,.3,1.05));b.rotation_euler=(0,.35,a)
    ball(.34,'C9EE9A',(0,0,.55),p,(1,1,1.1))
F['maror']=maror
def charos(p):cone(.42,.72,.55,BL,(0,0,.3),p);cone(.74,.74,.07,YL,(0,0,.57),p);ball(.62,'8A4A2A',(0,0,.55),p,(1,1,.42));[ball(.08,'D9963A',(.32*math.cos(k*1.26),.32*math.sin(k*1.26),.77),p) for k in range(5)]
F['charos']=charos
def afiko(p):
    box(1.5,.2,1.2,'7B4FC9',(0,0,.75),p,bev=.1);box(1.36,.24,1.04,'9B7BEF',(0,0,.75),p,bev=.08);cone(.36,.36,.08,'F0D49A',(0,-.14,.78),p).rotation_euler.x=math.pi/2;[ball(.035,'A9713A',(.12*i,-.19,.78+.12*j),p) for i in(-1,0,1) for j in(-1,0,1)]
    for q in(-1,1):ball(.1,YL,(q*.7,0,1.35),p);ball(.1,YL,(q*.7,0,.15),p)
F['afiko']=afiko
def lulavf(p):q_lulav(E(s=.95,p=p))
F['lulavf']=lulavf
def etrogf(p):cone(.5,.42,.16,'EAF4FF',(0,0,.08),p);ball(.42,'FFD93B',(0,0,.6),p,(.9,.9,1.2));ball(.1,'FFD93B',(0,0,1.12),p,(1,1,1.3));ball(.06,'8A5A33',(0,0,1.22),p);cone(.05,.05,.12,'5CBB4C',(0,0,.1),p)
F['etrogf']=etrogf
def shofarf(p):
    pts=[(-.95,0,.35),(-.5,0,.3),(0,0,.42),(.42,0,.72),(.72,0,1.15)]
    for k in range(13):
        t=k/12;i=min(3,int(t*4));u=t*4-i;x=pts[i][0]*(1-u)+pts[i+1][0]*u;z=pts[i][2]*(1-u)+pts[i+1][2]*u;ball(.11+.2*t**1.4,['C98A4E','D9A56B','B97B45'][k%3] if k%4==0 else 'D2A06A',(x,0,z),p)
    c=cone(.3,.42,.22,'E9C79A',(.82,0,1.32),p);c.rotation_euler.y=.6;c=cone(.24,.3,.24,'6B3F22',(.84,0,1.36),p);c.rotation_euler.y=.6;cone(.6,.55,.1,WD,(0,0,.05),p)
F['shofarf']=shofarf
def guitar(p):
    e=E((0,0,0),p=p);e.rotation_euler.y=.18;ball(.62,'D98A3A',(0,0,.62),e,(1,.3,.95));ball(.46,'D98A3A',(0,0,1.28),e,(1,.4,.9));cone(.2,.2,.05,'4A2A16',(0,-.2,.98),e).rotation_euler.x=math.pi/2;box(.2,.14,1.35,'7A4A28',(0,-.06,2.2),e,bev=.03);box(.32,.12,.42,'5A3320',(0,-.04,3.0),e,bev=.05)
    for q in(-.06,0,.06):box(.014,.02,2.2,'FFF6E0',(q,-.21,1.75),e,bev=0)
    box(.36,.07,.09,'5A3320',(0,-.2,.55),e,bev=.02)
    for q in(-1,1):
        for z in(2.9,3.1):ball(.05,YL,(q*.2,-.02,z),e)
F['guitar']=guitar
def violin(p):
    e=E((0,0,0),p=p);e.rotation_euler.y=-.2;ball(.44,'B5562A',(0,0,.45),e,(1,.34,.95));ball(.36,'B5562A',(0,0,1.05),e,(1,.4,.9));box(.5,.2,.3,'B5562A',(0,0,.76),e,bev=.09);box(.13,.12,1.0,'3A2418',(0,-.09,1.7),e,bev=.03);ball(.12,'3A2418',(0,-.03,2.26),e);box(.26,.06,.12,'F0D49A',(0,-.17,.68),e,bev=.02);box(.12,.07,.36,'3A2418',(0,-.15,.32),e,bev=.03)
    b=E((.62,-.2,.1),p=p);b.rotation_euler.y=.12;box(.05,.05,2.1,'8A5028',(0,0,1.05),b,bev=.015);box(.02,.02,1.95,WH,(.07,0,1.05),b,bev=0)
F['violin']=violin
def drum(p):
    cone(.8,.8,.95,RD,(0,0,.55),p);cone(.86,.86,.12,YL,(0,0,.12),p);cone(.86,.86,.12,YL,(0,0,.98),p);cone(.78,.78,.08,'FFFDF0',(0,0,1.05),p)
    for k in range(8):a=k*.785;b=a+.39;tube([(.82*math.cos(a),.82*math.sin(a),.16),(.82*math.cos(b),.82*math.sin(b),.94)],.028,WH,p)
    for q in(-1,1):s=tube([(q*.1,-.3,1.16),(q*.75,.25,1.45)],.045,WD,p);ball(.09,WH,(q*.1,-.3,1.17),p)
F['drum']=drum
def flute(p):
    e=E((0,0,.42),p=p);e.rotation_euler.y=1.22;cone(.13,.11,2.0,'E9C98A',(0,0,0),e);cone(.15,.15,.14,'B97B45',(0,0,.55),e);cone(.15,.17,.16,'B97B45',(0,0,-.98),e);cone(.06,.12,.26,'B97B45',(0,0,1.1),e)
    for k in range(5):ball(.045,'4A2A16',(-.115,0,.3-k*.24),e)
    cone(.5,.45,.1,WD,(0,0,.05),p)
F['flute']=flute
def mirror(p):
    c=ball(1.0,YL,(0,0,1.35),p,(.78,.08,1.05));c=ball(.88,'CFEFFF',(0,-.05,1.35),p,(.78,.08,1.05),ro=.05);box(.3,.03,.9,WH,(-.2,-.125,1.45),p,bev=.01).rotation_euler.y=.45;box(.09,.03,.7,WH,(.1,-.125,1.35),p,bev=.01).rotation_euler.y=.45;[ball(.11,['FF7FA6',BL][k%2],(.78*math.sin(k*1.047),-.04,1.35+1.05*math.cos(k*1.047)),p) for k in range(6)]
F['mirror']=mirror
def curtn(p):
    tube([(-1.1,0,2.3),(1.1,0,2.3)],.06,YL,p);ball(.12,YL,(-1.15,0,2.3),p);ball(.12,YL,(1.15,0,2.3),p)
    for q in(-1,1):
        for k in range(4):box(.24,.16,2.0-.06*k,['8FCBF5','6DB3E8'][k%2],(q*(.98-k*.21),.02*(k%2),1.24+.03*k),p,bev=.07)
        box(.86,.2,.1,YL,(q*.66,-.02,.95),p,bev=.03)
F['curtn']=curtn
def etree(p):
    cone(.6,.48,.6,'C9713F',(0,0,.3),p);cone(.66,.66,.12,'D9834F',(0,0,.58),p);cone(.11,.09,1.0,WD,(0,0,1.05),p)
    for x,y,z,r in((0,0,2.1,.75),(-.5,.1,1.75,.5),(.5,-.1,1.8,.5)):ball(r,'4FAE4A',(x,y,z),p)
    for x,y,z in((-.45,-.5,1.75),(.42,-.55,1.9),(0,-.7,2.3),(-.1,-.55,1.55),(.75,-.3,1.65),(-.8,-.2,1.95)):ball(.14,'FFD93B',(x,y,z),p,(.9,.9,1.25))
F['etree']=etree
def gstar(p):
    pts=[(.95*(1 if k%2==0 else .45)*math.sin(k*math.pi/5),.95*(1 if k%2==0 else .45)*math.cos(k*math.pi/5)) for k in range(10)]
    o=poly(pts,.13,'FFC21F',p,bev=.07);o.location=(0,0,1.15);cone(.42,.36,.12,BL,(0,0,.06),p);cone(.06,.06,.3,YL,(0,0,.2),p)
F['gstar']=gstar
# --- חפצים חסידיים ---
def door0(p): # דלת בלי מזוזה: את המזוזה קובע הילד
    box(1.75,.25,2.9,CR,(0,.05,1.45),p,bev=.08);box(1.4,.24,2.65,'E0774F',(0,-.05,1.36),p,bev=.09)
    for z in(.8,1.95):box(.95,.12,.85,'F08E66',(0,-.17,z),p,bev=.07)
    ball(.1,YL,(.5,-.28,1.35),p)
F['door']=door0
def ring(p,r,z,t,c,n=33):tube([(math.cos(a*2*math.pi/(n-1))*r,math.sin(a*2*math.pi/(n-1))*r,z) for a in range(n)],t,c,p)
# ארון ומקרר שנפתחים: גוף עם מדפים, ודלתות שהציר שלהן ב־x=0
IN='F0C58E'
def closeto(p):
    box(1.9,.1,2.6,'B9783A',(0,.4,1.45),p,bev=.03)
    for q in(-1,1):box(.1,.9,2.6,WD,(q*.9,0,1.45),p,bev=.03);cone(.12,.08,.3,'8A5230',(q*.72,0,.05),p)
    box(2.1,1,.2,'8A5230',(0,0,2.8),p,bev=.07);box(1.9,.9,.12,WD,(0,0,.2),p,bev=.03)
    for z in(1.06,1.9):box(1.72,.74,.07,IN,(0,.0,z),p,bev=.02)
def cdoor(s):
    def f(p):box(.9,.1,2.42,'D9985F',(s*.45,-.05,0),p,bev=.06);box(.62,.05,.95,'E8AC74',(s*.45,-.1,.6),p,bev=.03);box(.62,.05,.95,'E8AC74',(s*.45,-.1,-.6),p,bev=.03);box(.78,.03,2.2,IN,(s*.45,.01,0),p,bev=0);ball(.07,YL,(s*.76,-.15,0),p)
    return f
F['closeto']=closeto;F['closetl']=cdoor(1);F['closetr']=cdoor(-1)
def fridgeo(p):
    CW='E9F4FA';CI='F7FCFF'
    box(1.9,.14,4,CW,(0,.68,2.05),p,bev=.06)
    for q in(-1,1):box(.14,1.4,4,CW,(q*.88,.03,2.05),p,bev=.05)
    for z,h in((.13,.18),(3.97,.18)):box(1.9,1.42,h,CW,(0,.03,z),p,bev=.06)
    for z in(1.12,2.06,3.0):box(1.64,1.2,.05,'A9DDF2',(0,.04,z),p,bev=.01)
    ball(.12,'FFF6C8',(0,.5,3.78),p,emit=1)
def fridged(p):
    box(1.9,.16,3.96,'E9F4FA',(.95,-.08,0),p,bev=.08);box(1.92,.05,.06,'A9BDCB',(.95,-.15,.72),p,bev=.01);box(1.6,.04,3.6,'D3E6F0',(.95,.02,0),p,bev=.01)
    for z in(1.17,.07):box(.1,.16,.6,'8FA3B8',(1.63,-.22,z),p,bev=.04)
    ball(.14,RD,(.6,-.18,1.37),p);ball(.14,YL,(.9,-.18,1.17),p);ball(.14,'67CB6A',(.55,-.18,1.02),p)
    for z in(-1.2,-.2):box(1.5,.24,.3,'B5E2F5',(.95,.12,z),p,bev=.03)
F['fridgeo']=fridgeo;F['fridged']=fridged
# --- מטבח (בקשת אשר) ---
CT='F3E6D0'
def ksink(p): # שני כיורים: אדום וכחול
    box(2.6,1.4,1.9,'8FCBF5',(0,0,1.0),p,bev=.07);box(2.7,1.5,.05,CT,(0,0,1.955),p,bev=.02)
    for x,c in((-.62,'E8505B'),(.62,'4B8BE8')):
        for q in(-1,1):box(.09,.86,.12,c,(x+q*.5,-.12,2.02),p,bev=.02);box(1.09,.09,.12,c,(x,-.12+q*.43,2.02),p,bev=.02)
        box(.95,.8,.03,'B9C7D3',(x,-.12,1.985),p,bev=0);cone(.07,.07,.03,NV,(x,-.12,2.01),p)
        box(1.1,.08,1.35,'B7E0FA',(x,-.7,1.02),p,bev=.04);ball(.07,YL,(x*.35,-.78,1.35),p)
        tube([(x,.42,1.98),(x,.42,2.75),(x,.3,2.95),(x,.02,2.95),(x,-.05,2.78)],.055,'DCE6EE',p)
        for q in(-1,1):ball(.08,RD if q<0 else BL,(x+q*.2,.44,2.08),p)
def kcount(p):
    CB='F7B267'
    for q in(-1,1):box(.1,1.36,1.8,CB,(q*1.2,0,.98),p,bev=.02)
    box(2.5,.1,1.8,CB,(0,.63,.98),p,bev=.02);box(2.5,1.36,.14,CB,(0,0,.17),p,bev=.02);box(2.7,1.5,.16,CT,(0,0,1.94),p,bev=.05);box(2.3,1.15,.06,'FFE3BD',(0,.02,.98),p,bev=.01)
def kcdoor(s):
    def f(p):box(1.2,.09,1.62,'FFC988',(s*.6,-.045,0),p,bev=.05);box(.86,.04,1.24,'FFDCB0',(s*.6,-.09,0),p,bev=.03);ball(.075,RD,(s*1.02,-.14,.3),p)
    return f
def kcountf(p):
    kcount(p)
    for s in(-1,1):kcdoor(s)(E((-s*1.22,-.68,.98),p=p))
def kpot(p):
    cone(.8,.86,.95,RD,(0,0,.5),p,ro=.25);cone(.9,.9,.07,'FFFFFF',(0,0,.98),p);cone(.86,.35,.22,'FF7A80',(0,0,1.12),p);ball(.14,YL,(0,0,1.3),p)
    for q in(-1,1):tube([(q*.84,-.2,.72),(q*1.08,-.2,.74),(q*1.08,.2,.74),(q*.84,.2,.72)],.07,NV,p)
def kpan(p):
    cone(.8,.98,.2,NV,(0,0,.12),p);cone(.86,.86,.04,'55627E',(0,0,.22),p);box(1.2,.2,.12,WL,(1.5,0,.2),p,bev=.05);ball(.5,'FFFFFF',(-.1,0,.24),p,(1.1,.9,.14));ball(.21,YL,(-.05,-.03,.31),p,(1,1,.6))
def kbowl(p):
    cone(.42,.95,.62,'67CB6A',(0,0,.36),p);cone(.45,.42,.08,'4FAE4A',(0,0,.04),p);cone(.97,.97,.07,'FFFFFF',(0,0,.68),p);cone(.84,.84,.03,'C9F2C6',(0,0,.71),p)
def kspoon(p): # כוס ובה כף ומזלג
    cone(.42,.5,.75,YL,(0,0,.38),p);cone(.52,.52,.08,'FF9A4D',(0,0,.74),p)
    a=E((-.16,0,.4),(0,-.2,0),p=p);cone(.05,.05,1.1,'DCE6EE',(0,0,.6),a);ball(.24,'DCE6EE',(0,0,1.3),a,(1,.3,1.35))
    b=E((.16,.05,.4),(0,.2,0),p=p);cone(.05,.05,1.0,'DCE6EE',(0,0,.55),b);box(.4,.08,.16,'DCE6EE',(0,0,1.08),b,bev=.03);[box(.08,.07,.38,'DCE6EE',(q*.14,0,1.3),b,bev=.02) for q in(-1,0,1)]
def kjug(p):
    cone(.62,.7,.5,BL,(0,0,.28),p);cone(.7,.42,.75,BL,(0,0,.9),p);cone(.4,.52,.35,'8FCBF5',(0,0,1.42),p);cone(.44,.44,.03,'D8F2FF',(0,0,1.6),p)
    tube([(.46,0,1.45),(.92,0,1.35),(.95,0,.85),(.64,0,.55)],.08,YL,p);box(1.28,.02,.01,WH,(0,0,.5),p,bev=0)
def kmilk(p):
    box(.95,.95,1.3,'FFFFFF',(0,0,.65),p,bev=.04);box(.98,.98,.42,BL,(0,0,.3),p,bev=.03);o=box(.95,.72,.08,'EAF4FF',(0,-.24,1.5),p,bev=.02);o.rotation_euler.x=.9;o=box(.95,.72,.08,'EAF4FF',(0,.24,1.5),p,bev=.02);o.rotation_euler.x=-.9;box(.95,.09,.24,BL,(0,0,1.86),p,bev=.02)
    text('חלב',.42,NV,(0,-.49,.88),p,depth=.02,bevel=0)
def keggs(p):
    box(1.9,1.0,.34,'C9B79C',(0,0,.17),p,bev=.09)
    for i in(-.6,0,.6):
        for j in(-.24,.24):ball(.25,'FFF1DD' if (i+j)>.1 else 'F2CFA6',(i,j,.44),p,(1,1,1.3))
def kapple(p):
    ball(.62,RD,(0,0,.6),p,(1,1,.93));tube([(0,0,1.05),(.06,0,1.4)],.06,'8A5230',p);o=ball(.24,GR,(.27,0,1.35),p,(1.2,.5,.3));ball(.13,'FF9FA5',(-.28,-.42,.82),p,(1,.6,1.2))
def ktrash(p):
    cone(.62,.78,1.5,'7FC6A4',(0,0,.78),p);cone(.86,.86,.14,'4E9C7B',(0,0,1.56),p);cone(.8,.45,.22,'5FB38F',(0,0,1.72),p);ball(.13,YL,(0,0,1.88),p);box(.5,.3,.12,NV,(0,-.68,.1),p,bev=.04)
def ktowel(p): # תלויה על מוט
    tube([(-.95,-.14,.95),(.95,-.14,.95)],.06,'DCE6EE',p);[ball(.12,YL,(q*.98,-.1,.95),p) for q in(-1,1)];box(1.3,.12,1.75,'FFFFFF',(0,-.2,.12),p,bev=.05)
    for z,c in((-.5,RD),(-.3,YL),(-.1,BL)):box(1.32,.13,.1,c,(0,-.2,z),p,bev=.02)
def ksalt(p):
    cone(.42,.34,.85,'EAF4FF',(0,0,.45),p,ro=.1);cone(.35,.35,.28,'8FA3B8',(0,0,1.0),p,ro=.2);ball(.34,'A9BDCB',(0,0,1.12),p,(1,1,.55));[ball(.045,NV,(.15*math.cos(k*1.2566),.15*math.sin(k*1.2566),1.29),p) for k in range(5)];cone(.38,.36,.4,'FFFFFF',(0,0,.32),p)
def kfish(p):
    cone(1.25,1.0,.12,'FFFFFF',(0,0,.06),p);cone(1.27,1.27,.03,BL,(0,0,.12),p)
    ball(.55,'8FB6D9',(-.12,0,.32),p,(1.45,.75,.42));t=cone(.02,.42,.5,'6F9CC6',(.9,0,.3),p,seg=3);t.rotation_euler=(0,1.57,0);t.scale=(.4,1,1);ball(.09,NV,(-.68,-.18,.47),p)
    for k in range(3):o=box(.05,.5,.05,'6F9CC6',(-.25+k*.28,0,.54),p,bev=.01)
    for x,y in((-.3,-.72),(.35,-.7)):cone(.22,.22,.07,'FFE45C',(x,y,.17),p);cone(.17,.17,.075,'FFF3A8',(x,y,.175),p)
def ksoup(p):
    cone(.42,.95,.55,WH,(0,0,.33),p);cone(.97,.97,.07,'FF9A4D',(0,0,.62),p);cone(.86,.86,.04,'F6B93B',(0,0,.64),p)
    for x,y,c in((-.35,.1,'FF7A2F'),(.2,-.3,'FF7A2F'),(.35,.25,'67CB6A'),(-.1,.4,'67CB6A')):cone(.13,.13,.08,c,(x,y,.68),p)
    ball(.24,'FFF0CF',(0,0,.7),p,(1,1,.7));ball(.22,'FFF0CF',(-.4,-.35,.69),p,(1,1,.7))
def kgezer(p):
    for x,a,s in((-.3,.16,1),(.3,-.16,.92),(0,0,1.08)):
        e=E((x,0 if x else -.2,0),(0,a,0),s=s,p=p);cone(.05,.3,1.35,'FF8A2B',(0,0,.7),e);ball(.29,'FF8A2B',(0,0,1.36),e,(1,1,.5));[ball(.14,GR,(q*.13,0,1.72),e,(.6,.5,2.2)) for q in(-1,0,1)]
def kapron(p):
    box(.8,.12,.7,'FF9DB5',(0,-.14,.75),p,bev=.05);box(1.5,.13,1.45,'FF9DB5',(0,-.14,-.22),p,bev=.1);box(.75,.08,.5,'FFFFFF',(0,-.22,-.15),p,bev=.05);box(1.52,.15,.14,'FFFFFF',(0,-.14,-.85),p,bev=.03)
    tube([(-.34,-.14,1.05),(-.2,-.1,1.5),(.2,-.1,1.5),(.34,-.14,1.05)],.05,'FFFFFF',p);ball(.12,YL,(0,-.06,1.55),p);[tube([(q*.72,-.14,.4),(q*1.0,-.12,.1)],.045,'FFFFFF',p) for q in(-1,1)]
for n in 'ksink kpot kpan kbowl kspoon kjug kmilk keggs kapple ktrash ktowel ksalt kfish ksoup kgezer kapron'.split():F[n]=globals()[n]
F['kcount']=kcountf;F['kcounto']=kcount;F['kcdl']=kcdoor(1);F['kcdr']=kcdoor(-1)
NV2='3A4560'
def negel(p): # נעגל וואסער: קערה וספל עם שתי ידיות, מים בפנים
    cone(1.35,1.0,.16,'8FA3B8',(0,0,.1),p);cone(1.05,1.75,.75,'BFD2E2',(0,0,.5),p,seg=36);ring(p,1.75,.88,.1,'E9F1F8',25);cone(1.55,1.55,.06,'6CC8F6',(0,0,.9),p,seg=30)
    e=E((-.1,-.1,.82),p=p);cone(.62,.72,1.15,'E8EEF4',(0,0,.58),e,seg=28);ring(e,.72,1.16,.07,YL,21);ring(e,.64,.1,.06,YL,21);cone(.62,.62,.05,'6CC8F6',(0,0,1.18),e,seg=24);ring(e,.67,.62,.05,BL,21)
    for q in(-1,1):tube([(q*.64,0,1.0),(q*1.15,0,1.0),(q*1.2,0,.55),(q*.66,0,.3)],.09,YL,e)
F['negel']=negel
def pushka(p): # קופת צדקה לבית
    box(1.7,1.3,1.9,BL,(0,0,1.0),p,bev=.16);box(1.9,1.5,.2,YL,(0,0,2.0),p,bev=.07);box(1.9,1.5,.18,YL,(0,0,.1),p,bev=.06);box(.9,.26,.08,NV,(0,0,2.12),p,bev=.02)
    o=cone(.42,.42,.12,'FFD34D',(.05,0,2.42),p,seg=24);o.rotation_euler=(math.pi/2,.1,0);text('צדקה',.62,WH,(0,-.68,1.05),p,depth=.03,bevel=0)
    ball(.16,RD,(-.42,-.68,.52),p,(1,.4,1));ball(.16,RD,(.42,-.68,.52),p,(1,.4,1));ball(.16,RD,(0,-.68,.42),p,(1,.4,1))
F['pushka']=pushka
def mezuzaf(p): # גב המזוזה בקיר (y=0), החזית לכיוון -Y
    box(.42,.22,1.9,'E9D3A0',(0,-.12,0),p,bev=.09);box(.5,.26,.2,YL,(0,-.13,.92),p,bev=.06);box(.5,.26,.2,YL,(0,-.13,-.92),p,bev=.06);box(.3,.06,1.35,WH,(0,-.24,0),p,bev=.03);text('ש',.42,NV,(0,-.28,.3),p,depth=.02,bevel=0)
    for z in(1.05,-1.05):ball(.07,NV2,(0,-.12,z),p)
F['mezuzaf']=mezuzaf
def otcert(p): # תעודה ממוסגרת: לי יש אות בספר התורה
    box(2.9,.2,2.2,WL,(0,-.1,0),p,bev=.09);box(2.6,.12,1.9,YL,(0,-.18,0),p,bev=.04);box(2.42,.1,1.72,'FFF6DC',(0,-.22,0),p,bev=.03)
    for q in(-1,1):o=cone(.13,.13,1.9,WL,(q*1.02,-.3,0),p);[ball(.15,YL,(q*1.02,-.3,z),p) for z in(-1,1)]
    text('לי יש אות',.36,NV,(0,-.3,.58),p,depth=.02,bevel=0);text('בספר התורה',.32,NV,(0,-.3,-.62),p,depth=.02,bevel=0)
F['otcert']=otcert
F['chitat']=bk('7A2F6E',tx('חת״ת',.5))
NV2='3A4560'
def sevivon2(p):svivon(p)
Q=dict(kipa=st(q_kipa),chumash=st(d_book,.87,.9),sefer=st(d_scroll,.87,.95),tefilin=st(q_tefilin),etrog=st(q_etrog),gavia=st(d_cup,.87,.8),dvash=st(q_dvash),raashan=st(q_raashan,1.0),suka=st(q_suka),shofar=st(q_shofar),nerot=st(d_candles,.87,.85),tzitzit=st(q_tzitzit,1.0),chala=st(d_chala,.87,.95),mezuza=st(d_door,.87,.95),kupa=st(q_kupa),lulav=st(q_lulav),havdala=st(q_havdala),lev=st(q_lev),zayit=st(q_zayit),talit=st(q_talit),yayin=st(q_yayin),sidur=st(q_sidur),arava=st(q_arava),pesach=st(q_pesach),shma=st(q_shma))
ALL={'f_'+k:v for k,v in F.items()};ALL.update({'q_'+k:v for k,v in Q.items()})
i=M_.index("def bake(name):");j=M_.index("if __name__==",i);exec(M_[i:j].replace("ALL[name](root);","ALL[name](root);lite();"))
def lite():
    for o in bpy.data.objects:
        if o.type=='CURVE':o.data.bevel_resolution=1 if o.data.bevel_depth<.1 else 2;o.data.resolution_u=3
        for m in o.modifiers:
            if m.type=='BEVEL':m.segments=1 if m.width<.07 else 2
if __name__=='__main__':
    import numpy as np;os.makedirs('mdl2',exist_ok=True);tot=0
    for n in(sys.argv[1:] or list(ALL)):
        V,N,C2,I=bake(n)
        if n=='f_window':
            q=C2[:,2]>C2[:,0]*1.35;C2[q]=np.array(srgb('A9E6FF')[:3])*1.0
        tot+=len(I);np.savez_compressed(f'mdl2/{n}.npz',V=V,N=N,C=C2,I=I);print('H',n,len(V),len(I),[round(float(x),1) for x in V.max(0)-V.min(0)],flush=True)
    print('TOT',tot)
