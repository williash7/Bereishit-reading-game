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
        for j in range(9):
            w=.2+.05*((j*3+k)%3);h=.8+.1*((j+k*2)%3);
            if j==5 and k==1:x+=.45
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
Q=dict(kipa=st(q_kipa),chumash=st(d_book,.87,.9),sefer=st(d_scroll,.87,.95),tefilin=st(q_tefilin),etrog=st(q_etrog),gavia=st(d_cup,.87,.8),dvash=st(q_dvash),raashan=st(q_raashan,1.0),suka=st(q_suka),shofar=st(q_shofar),nerot=st(d_candles,.87,.85),tzitzit=st(q_tzitzit,1.0),chala=st(d_chala,.87,.95),mezuza=st(d_door,.87,.95),kupa=st(q_kupa),lulav=st(q_lulav))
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
