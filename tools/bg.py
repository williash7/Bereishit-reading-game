# רקעים וחלקים למשחקים: python3 bg.py [שמות]  →  bg/*.png
src=open('/home/claude/bl/icons.py').read();exec(src[:src.index("if __name__=='__main__'")])
OUT='/home/claude/bl/bg/';os.makedirs(OUT,exist_ok=True)
def grad(name,stops,emit=1):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear()
    t=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial')
    l.new(t.outputs['Generated'],s.inputs[0]);l.new(s.outputs['Z'],r.inputs[0]);l.new(r.outputs[0],e.inputs[0]);l.new(e.outputs[0],o.inputs[0]);e.inputs[1].default_value=emit
    c=r.color_ramp
    while len(c.elements)<len(stops):c.elements.new(.5)
    for q,(p,h) in zip(c.elements,stops):q.position=p;q.color=srgb(h)
    return m
def back(y,W,H,z,m):
    me=bpy.data.meshes.new('bk');me.from_pydata([(-W/2,y,z-H/2),(W/2,y,z-H/2),(W/2,y,z+H/2),(-W/2,y,z+H/2)],[],[(0,1,2,3)]);me.materials.append(m);o=link(bpy.data.objects.new('bk',me));o.visible_shadow=False;o.visible_diffuse=False;return o
def hill(x,y,rx,rz,c,z=0,ry=3):return ball(1,c,(x,y,z),None,(rx,ry,rz),ro=.8,seg=64)
def cloud(x,y,z,s,c='FFFFFF'):
    for a,b,r in((-1.1,-.1,.62),(-.4,.25,.85),(.45,.18,.78),(1.15,-.12,.58),(0,-.25,.8)):ball(r*s,c,(x+a*s,y,z+b*s),None,(1.1,.8,.85),ro=.9,emit=.18)
def flower(x,y,s,c,z=0):
    tube([(x,y,z),(x,y,z+.5*s)],.035*s,'3F9E4D')
    for i in range(5):a=i*1.2566;ball(.12*s,c,(x+math.cos(a)*.14*s,y-.02,z+.55*s+math.sin(a)*.14*s),None,(1,.5,1),seg=12)
    ball(.09*s,YL,(x,y-.07*s,z+.55*s),None,seg=12)
def grass(x,y,s,z=0,c='4FAF45'):
    for i in range(5):q=(i-2)*.09*s;tube([(x+q,y,z),(x+q*1.5,y,z+.2*s),(x+q*2.6,y,z+(.42-.04*abs(i-2))*s)],.028*s,c)
def btree(x,y,s,z=0,c='6CC45A'):
    cone(.16*s,.12*s,.9*s,WD,(x,y,z+.4*s));[ball(r*s,c,(x+a*s,y,z+b*s),ro=.7,seg=24) for a,b,r in((0,1.5,.62),(-.42,1.15,.44),(.42,1.12,.44))]
def b_pond(W,H):
    back(9,W*1.6,H*1.3,H/2,grad('w',[(0,'1C86C4'),(.35,'2FA5DE'),(.72,'5CC9EE'),(1,'C4F3FF')]))
    for i in range(int(W*1.6)):x=-W/2+R.random()*W;h=1.2+R.random()*2.6;y=6+R.random()*2;tube([(x,y,.4),(x+.25,y,h*.4),(x-.25,y,h*.75),(x+.1,y,h)],.13,['3FA9C9','4BB5CE'][i%2],ro=.9)
    hill(-W*.3,7,W*.36,1.5,'63BFDD');hill(W*.32,7.5,W*.4,1.9,'57B4D6')
    hill(0,4,W*.9,1.25,'F2DDA0',-.3,5);hill(-W*.36,1,W*.34,1.25,'F7E4AE',-.3,3);hill(W*.36,.5,W*.36,1.0,'F0D795',-.3,3)
    def weed(x,y,h,c,n=4):
        for i in range(n):q=(i-(n-1)/2)*.3;k=h*(.7+R.random()*.4);tube([(x+q,y,.3),(x+q+.3,y,.3+k*.35),(x+q-.3,y,.3+k*.7),(x+q+.15,y,.3+k)],.115,c)
    def coral(x,y,s,c):
        for a,h in((-.5,1),(-.2,1.5),(.12,1.7),(.45,1.2)):tube([(x,y,.4),(x+a*.6*s,y,.4+h*.5*s),(x+a*1.5*s,y,.4+h*s)],.15*s,c);ball(.19*s,c,(x+a*1.5*s,y,.4+h*s),seg=16)
    weed(-W*.43,-.6,3.1,'3DB36B');weed(W*.44,-.6,3.6,'46BF72');weed(-W*.16,1.2,1.9,'58C97F',3);weed(W*.2,1.4,1.5,'3DB36B',3)
    coral(-W*.29,-.4,.95,'FF8FA3');coral(W*.31,-.5,1,'FFA35C');coral(W*.06,1.6,.6,'C79BF2')
    for x,y,r,c in((-W*.36,-1.6,.5,'A9B7C4'),(W*.4,-1.7,.55,'9FB0BF'),(W*.15,-1.2,.34,'B9C6D1'),(-W*.06,-1.2,.26,'C9B69A')):ball(r,c,(x,y,.62),None,(1.3,1,.8),ro=.8)
    o=E((W*.02,-1.9,.62),(math.radians(-55),0,.3),.36);poly(star(1,.52),.12,'FF7A66',o,bev=.18)
    for i in range(22):ball(.05+R.random()*.13,'E9FBFF',(R.uniform(-W/2,W/2),3+R.random()*3,1.5+R.random()*(H-2)),ro=.05,seg=16,emit=.35)
def b_orch(W,H):
    back(14,W*1.8,H*1.4,H/2,grad('s',[(0,'E4F8FF'),(.4,'BDEBFF'),(1,'63BFF2')]))
    cloud(-W*.4,11,H*.93,.62);cloud(W*.42,11,H*.86,.55)
    hill(-W*.4,10,W*.55,2.7,'A5DE86');hill(W*.42,9,W*.6,2.3,'93D676');hill(0,3,W*1.1,1.5,'7CCB5E',-.2,7)
    for i,x in enumerate((-.46,-.36,.35,.45)):btree(x*W,7,1.05+.15*(i%2),1.5,['6CC45A','5DB850'][i%2])
    k=W/2*.95;cx=0
    tube([(0,0,.6),(-.1,0,2),(0,0,3.4),(0,.3,4.6)],.62,'A8703F');tube([(0,0,2.9),(-k*.3,0,4),(-k*.5,.5,5.4)],.3,'A8703F');tube([(0,0,2.9),(k*.3,0,3.9),(k*.5,.5,5.4)],.3,'A8703F')
    for a in(-1,1):tube([(a*.2,-.1,1.4),(a*.6,-.25,.95),(a*1.15,-.4,.75)],.24,'A8703F')
    n=int(26*W/9)
    for i in range(n*2):
        a=i*2.39996;q=math.sqrt((i+.5)/(n*2));x=math.cos(a)*q*k*.86;z=6.75+math.sin(a)*q*2.35;ball(1.0+.25*R.random(),['58B84A','66C555','4FAC44','72CE5C'][i%4],(x,-.45+.8*q+R.random()*.4,z),None,(1.15,.85,.9),ro=.75,seg=26)
    for i in range(int(W*3)):x=R.uniform(-W/2,W/2);y=R.uniform(-3,1.2);(grass if i%3 else lambda a,b,s,z:flower(a,b,s,['FFFFFF','FFB3C7','FFE066','D9B8FF'][i%4],z))(x,y,.9,1.12+.05*y)
    # סל
    bx=-W*.33;o=E((bx,-1.6,1.0),s=1.1);cone(.62,.85,.85,'D99A52',(0,0,.4),o,seg=40);[tube([(math.cos(j*math.pi/10)*r,math.sin(j*math.pi/10)*r,z) for j in range(21)],.075,'B9783A',o) for r,z in((.68,.12),(.76,.42),(.87,.82))];tube([(-.82,0,.8),(-.7,0,1.7),(.7,0,1.7),(.82,0,.8)],.07,'B9783A',o)
    for x,y,c in((-.35,-.2,RD),(.1,-.35,'FFB347'),(.45,-.05,RD),(0,.2,'FFD34D')):ball(.3,c,(x,y,.95),o)
def b_room(W,H):
    FL=H*.42
    box(W*1.4,.3,H*1.3,'FFEFC9',(0,5,FL+H*.62),bev=0,ro=.9)
    n=int(W/1.1)
    for i in range(-n,n+1):box(.42,.06,H,'FFE2AE',(i*1.1,4.83,FL+H*.5+.1),bev=0,ro=.9)
    box(W*1.4,.24,.5,'FFFFFF',(0,4.75,FL+.12),bev=.06);box(W*1.4,.3,.35,'FFFFFF',(0,4.75,H*1.0+.9),bev=.08)
    box(W*1.6,14,.1,'B9824E',(0,-2,FL-.2),bev=0)
    for j in range(24):
        for i in range(-6,7):box(2.9,.5,.2,['D8A066','CF955A','E0AC74','D29C62'][(i*3+j*5+R.randrange(2))%4],(i*2.95+(j%3)*.95,4.6-j*.53,FL-.2),bev=.03,ro=.35)
    o=E((0,-.2,FL-.02));sx=min(W*.3,3.8)
    for r,c,z in((1,'FF9DB5',0),(.82,'FFF3DC',.03),(.62,'8FCBF5',.06),(.34,'FFD75E',.09)):q=cone(1,1,.1,c,(0,0,z+.04),o,seg=96,ro=.95);q.scale=(sx*r,2.6*r,1)
    for i in range(44):a=i*math.pi/22;ball(.13,'FFFFFF',(math.cos(a)*sx*1.01,math.sin(a)*2.62,.05),o,seg=10,ro=.9)
    # חלון פתוח לנוף
    x=0;z=FL+H*.36;w=min(W*.26,3.3);h=2.6
    back(4.72,w,h,z,grad('v',[(0,'8BD36C'),(.33,'A9E08A'),(.36,'D9F4FF'),(1,'6FC6F4')]))
    for a in((x,z+h/2,w+.5,.26),(x,z-h/2,w+.8,.3),(x,z,w,.13)):box(a[2],.3,a[3],'FFFFFF',(a[0],4.6,a[1]),bev=.06)
    for a in(-w/2,0,w/2):box(.24 if a else .13,.3,h+.2,'FFFFFF',(x+a,4.57,z),bev=.06)
    for s in(-1,1):
        for i in range(4):tube([(s*(w/2+.75-i*.26),4.3,z+h/2+.35),(s*(w/2+.75-i*.2),4.25,z+.2),(s*(w/2+.85-i*.12),4.3,z-h/2-.35)],.17,['FF8FA3','FFA5B5'][i%2],ro=.9)
    tube([(-w/2-1.2,4.25,z+h/2+.42),(w/2+1.2,4.25,z+h/2+.42)],.09,YL)
def b_sky(W,H):
    back(20,W*1.8,H*1.5,H/2,grad('s2',[(0,'EAFBFF'),(.3,'BCEBFF'),(1,'4FB4F0')]))
    o=ball(.95,'FFE27A',(-W*.36,16,H*.86),emit=1.2)
    for i in range(12):a=i*math.pi/6;tube([(-W*.36+math.cos(a)*1.25,16,H*.86+math.sin(a)*1.25),(-W*.36+math.cos(a)*1.65,16,H*.86+math.sin(a)*1.65)],.09,'FFD75E',emit=.6)
    for i,c in enumerate(('FF8A8A','FFB86B','FFE27A','8FE08A','7CC8FF','B79BF5')):
        r=W*.40-i*.2;tube([(W*.12+math.cos(j*math.pi/24)*r,14,H*.12+math.sin(j*math.pi/24)*min(r,H*.62-i*.2)) for j in range(25)],.11,c,emit=.45)
    cloud(W*.3,11,H*.84,.8);cloud(-W*.12,12,H*.66,.6);cloud(W*.46,10,H*.5,.62);cloud(-W*.45,10,H*.48,.7)
    hill(-W*.42,9,W*.5,2.9,'A5DE86');hill(W*.36,8,W*.6,2.4,'8FD474');hill(-W*.05,3,W*1.05,1.6,'74C858',-.2,6)
    for i,x in enumerate((-.44,-.33,.27,.38,.47)):btree(x*W,6,1.0+.2*(i%2),1.4,['5DB850','6CC45A'][i%2])
    for x,c,r,y in((-.2,'FFE3B8',RD,5),(.1,'FFFFFF','4F8FE0',5.4),(.21,'FFD9C2','F2A33C',5)):house(E((x*W,y,1.5),s=.75),c,r)
    for i in range(int(W*4)):x=R.uniform(-W/2,W/2);y=R.uniform(-2.5,1.5);(grass if i%3 else lambda a,b,s,z:flower(a,b,s,['FFFFFF','FFB3C7','FFE066','D9B8FF'][i%4],z))(x,y,.85,1.2+.05*y)
CO=['FFD86B','8FD0FF','FFA9B8','A8E59A','D3B8FF','FFBE85']
def b_fish(c,i):
    ball(1,c,(0,0,0),None,(1.12,.55,.92),seg=48);ball(.99,'FFFFFF',(0,-.02,-.12),None,(1.02,.5,.72),seg=40) if 0 else None
    d=['F0A93A','4A9BE6','F0708A','5DBB57','9A74E8','F0853F'][i]
    for q in(-1,1):ball(.5,d,(1.32,.03,q*.36),None,(.78,.2,.62)).rotation_euler.y=-q*.6
    ball(.5,d,(.1,.05,.88),None,(1.2,.2,.55));ball(.3,d,(.15,.05,-.9),None,(1,.2,.6))
    ball(.17,'FFFFFF',(-.72,-.42,.26),None,(1,.6,1.1),ro=.1);ball(.1,'14213D',(-.76,-.52,.26),None,(1,.5,1.1),ro=.1);ball(.035,'FFFFFF',(-.79,-.58,.32),emit=1)
    tube([(-1.02,-.2,-.16),(-.9,-.34,-.25),(-.76,-.42,-.2)],.035,'7A3B4B')
def b_balloon(c,i):
    ball(1,c,(0,0,0),None,(.93,.93,1.08),ro=.12,seg=48);cone(.17,.05,.2,c,(0,0,-1.14))
def b_fruit(c,i):
    if i==0:
        for a in range(5):q=a*1.2566+.3;ball(.8,'FF6A5C',(math.cos(q)*.24,math.sin(q)*.24,0),None,(1,1,.98),ro=.22,seg=40)
    elif i==1:ball(1,'FFD34D',(0,0,-.12),None,(1,.95,.9),ro=.3,seg=40);ball(.62,'FFD34D',(0,0,.55),None,(1,1,1),ro=.3,seg=40)
    else:ball(1,'FFA743',(0,0,0),None,(1,1,.95),ro=.45,seg=40)
    z=[.72,1.1,.9][i];tube([(0,0,z),(.02,0,z+.22),(.1,0,z+.42)],.06,'7A4A25');o=ball(.3,'4FAF45',(.34,0,z+.26),None,(1.2,.35,.5));o.rotation_euler.y=-.4
def b_car(c,i):
    box(2.6,1.3,1.75,c,(0,0,.3),bev=.2);box(2.75,1.45,.22,YL,(0,0,1.2),bev=.09);box(2.7,1.4,.24,NV,(0,0,-.62),bev=.08)
    for x in(-.75,.75):
        for r,h,k in((.36,.2,'39435E'),(.2,.26,YL)):cone(r,r,h,k,(x,-.68,-.78)).rotation_euler.x=math.pi/2
def b_carE(c,i):
    box(2.6,1.3,.3,'E6D3B0',(0,0,-.42),bev=.08);box(2.7,1.4,.24,NV,(0,0,-.62),bev=.08)
    for x in(-1.2,1.2):
        for y in(-.55,.55):box(.16,.16,1.75,'F7E6C6',(x,y,.4),bev=.05)
    for y in(-.55,.55):box(2.55,.12,.16,'F7E6C6',(0,y,1.2),bev=.05)
    for x in(-.75,.75):
        for r,h,k in((.36,.2,'39435E'),(.2,.26,YL)):cone(r,r,h,k,(x,-.68,-.78)).rotation_euler.x=math.pi/2
def b_chest(c,i):
    box(2.6,1.7,1.25,'C67F43',(0,0,.62),bev=.12)
    for x in(-1.05,1.05):box(.26,1.8,1.32,YL,(x,0,.64),bev=.07)
    box(2.66,1.76,.18,YL,(0,0,1.2),bev=.06);box(.5,.2,.62,YL,(0,-.92,1.0),bev=.1);ball(.1,NV,(0,-1.04,1.0))
def b_lid(c,i):
    o=cone(.86,.86,2.6,'D9914F',(0,0,0),seg=64);o.rotation_euler.y=math.pi/2;o.scale=(1,1,1)
    for x in(-1.05,1.05):q=cone(.92,.92,.26,YL,(x,0,0),seg=64);q.rotation_euler.y=math.pi/2
# ===== מסעות =====
def b_plane(c,i): # פונה שמאלה, כיוון הקריאה
    p=E(rot=(0,0,math.radians(10)))
    o=E((.1,0,2.0),(0,0,0),.62,p);d_alef(o)
    ball(1,RD,(0,0,1.35),p,(2.1,.78,.82),seg=48);ball(.6,YL,(-1.72,0,1.35),p,(.75,1,1),seg=32);ball(.17,NV,(-2.25,0,1.35),p,(1.3,1,1))
    tube([(1.2,0,1.5),(2.0,0,1.75),(2.55,0,2.0)],.32,RD,p);poly([(2.1,1.8),(2.75,1.9),(3.0,3.05),(2.55,3.05)],.09,YL,p,bev=.1);box(.8,2.1,.12,YL,(2.6,0,2.05),p,bev=.06)
    box(1.35,5.0,.17,YL,(-.25,-.1,1.18),p,bev=.08)
    tube([(math.cos(a*math.pi/12)*.72+.1,math.sin(a*math.pi/12)*.5,2.08) for a in range(25)],.1,NV,p)
    for x in(-.75,.35):
        tube([(x,-.5,.95),(x-.1,-.6,.35)],.07,NV,p)
    for x in(-.85,.25):w=cone(.3,.3,.2,'39435E',(x,-.66,.2),p);w.rotation_euler.x=math.pi/2;w=cone(.13,.13,.24,YL,(x,-.66,.2),p);w.rotation_euler.x=math.pi/2
    for x in(-.7,.55,1.15):ball(.17,'FFFFFF',(x,-.76+.1*abs(x),1.55),p,(1,.4,1));ball(.12,'8FDCFF',(x,-.81+.1*abs(x),1.55),p,(1,.4,1),ro=.1)
def b_puff(c,i):
    for a,b,r in((-1.25,-.12,.66),(-.62,.3,.8),(.1,.42,.9),(.78,.22,.76),(1.35,-.14,.6),(-.45,-.35,.72),(.5,-.38,.72)):ball(r,'FFFFFF',(a,0,b),None,(1.05,.75,.95),ro=.95,emit=.12,seg=36)
def b_land(c,i): # רצועה מחזורית ברוחב 24
    W=24
    def rep(f):
        for k in(-1,0,1):f(k*W)
    for x,r,h,c in((-9,6,2.0,'A5DE86'),(0,7,2.5,'97D87A'),(8,6,1.9,'A9E08A')):rep(lambda k:hill(x+k,7,r,h,c))
    for x,r,h,c in((-6,7,1.3,'84CF66'),(3,6,1.1,'8BD36C'),(11,6.5,1.35,'7ECB60')):rep(lambda k:hill(x+k,3,r,h,c))
    hill(0,-1,60,.7,'74C858',-.1,3)
    for j,x in enumerate((-11,-9.8,-5.2,-4.2,1.6,2.7,3.6,8.2,10.3)):rep(lambda k:btree(x+k,1.5-(j%3)*.5,.72+.12*(j%2),.75,['5DB850','6CC45A'][j%2]))
    for x,c,r in((-7.6,'FFE3B8',RD),(-2.2,'FFFFFF','4F8FE0'),(-.6,'FFD9C2','F2A33C'),(5.6,'FFE3B8','6FBF73'),(7,'FFFFFF',RD)):rep(lambda k:house(E((x+k,.6,.75),s=.52),c,r))
    R.seed(3)
    for j in range(46):x=R.uniform(-12,12);y=R.uniform(-2.6,-1.2);rep(lambda k:(grass(x+k,y,.7,.45) if j%3 else flower(x+k,y,.7,['FFFFFF','FFB3C7','FFE066'][j%9//3],.45)))
def b_lion(c,i):
    A='F6B94C';D='C9702B';L='FFE0A3'
    ball(1,A,(0,.35,1.25),None,(1.0,.9,1.25),seg=40);ball(.72,L,(0,-.28,1.15),None,(.9,.5,1.1),seg=30)
    tube([(.7,.7,.5),(1.7,.6,.45),(2.0,.4,1.2),(1.75,.3,1.9)],.13,A);ball(.32,D,(1.74,.3,2.05),None,(.9,.8,1.15))
    for q in(-1,1):
        ball(.62,A,(q*.88,.05,.6),None,(.8,1.05,.95),seg=28);tube([(q*.45,-.42,1.5),(q*.5,-.72,.8),(q*.5,-.8,.3)],.27,A);ball(.34,L,(q*.5,-.95,.24),None,(1,1.2,.68),seg=24);ball(.32,L,(q*1.08,-.75,.22),None,(1,1.2,.66),seg=24)
        for k in(-1,0,1):ball(.035,D,(q*.5+k*.12,-1.33,.24),seg=8)
    for r_,n,s_,y in((1.42,15,.5,.15),(1.12,13,.5,-.12)):
        for k in range(n):a=k*2*math.pi/n+.2*(n%2);ball(s_,D if (k+n)%2 else 'DB8238',(math.cos(a)*r_,y,3.05+math.sin(a)*r_*.98),None,(1,.7,1),ro=.6,seg=20)
    ball(1.12,A,(0,-.35,3.0),None,(1.05,.9,.98),seg=44)
    for q in(-1,1):
        ball(.36,A,(q*.88,-.4,3.95),None,(1,.6,1),seg=24);ball(.21,'FFB3A7',(q*.88,-.6,3.95),None,(1,.4,1),seg=18)
        ball(.24,'FFFFFF',(q*.42,-1.2,3.2),None,(1,.6,1.18),ro=.1);ball(.155,'6B3F1D',(q*.4,-1.31,3.2),None,(1,.5,1.15),ro=.1);ball(.09,'14213D',(q*.39,-1.38,3.2),None,(1,.4,1.1),ro=.05);ball(.045,'FFFFFF',(q*.39+.06,-1.43,3.28),emit=1)
        ball(.37,L,(q*.26,-1.25,2.68),None,(1.05,.7,.8),seg=26);ball(.15,'FF9FA0',(q*.78,-1.08,2.78),None,(1,.4,.75),seg=14)
        tube([(q*.6,-1.13,3.55),(q*.42,-1.2,3.65),(q*.22,-1.24,3.58)],.05,D)
    ball(.17,'7A3B2B',(0,-1.5,2.86),None,(1.35,.8,.85),ro=.15);ball(.25,'8A2433',(0,-1.22,2.42),None,(1.1,.6,.75));ball(.16,'FF8FA3',(0,-1.33,2.33),None,(1,.5,.6))
def b_savana(W,H):
    back(14,W*1.8,H*1.4,H/2,grad('sv',[(0,'FFF1C9'),(.35,'FFE1A0'),(.6,'BFE9FA'),(1,'62C0F2')]))
    ball(1.0,'FFE27A',(W*.3,13,H*.84),emit=1.1);cloud(-W*.28,11,H*.88,.6);cloud(W*.46,11,H*.7,.5)
    hill(-W*.35,10,W*.5,3.4,'D9C27A');hill(W*.35,9.5,W*.55,3.0,'CDB66C');hill(0,3,W*1.1,1.9,'E6CF83',-.2,7)
    def ac(x,y,s):
        tube([(x,y,1.6),(x+.1*s,y,1.6+1.2*s),(x-.05*s,y,1.6+2.2*s)],.14*s,'8A5A33')
        for a,b,r in((-.9,2.4,.6),(0,2.6,.8),(.9,2.45,.62),(.4,2.3,.55),(-.4,2.3,.55)):ball(r*s,'7DB548',(x+a*s,y,1.6+b*s),None,(1.25,.9,.5),ro=.8,seg=22)
    ac(-W*.38,6,1.25);ac(W*.4,6.5,1.05);ac(W*.17,8,.7)
    for x,y,r in((-W*.42,-.6,.6),(-W*.33,-1.0,.34),(W*.43,-.8,.7)):ball(r,'B9A58A',(x,y,1.6),None,(1.3,1,.8),ro=.85)
    for j in range(int(W*4)):x=R.uniform(-W/2,W/2);y=R.uniform(-3,2);grass(x,y,1.2,1.45+.05*y,['C9A94E','B79C45','8FB04E'][j%3])
# --- ים ---
def b_ship(c,i):
    p=E(rot=(0,0,math.radians(10)));d_alef(E((-.95,0,1.75),s=.6,p=p))
    H_=[(-2.6,1.75),(-2.1,.75),(-1.3,.1),(1.5,.1),(2.3,.8),(2.6,1.75)];poly(H_,.62,'C67F43',p,bev=.18);poly([(-2.75,2.0),(-2.62,1.6),(2.62,1.6),(2.75,2.0)],.72,YL,p,bev=.1)
    for x in(-1.2,-.1,1.0):o=cone(.27,.27,.12,YL,(x,-.84,1.0),p);o.rotation_euler.x=math.pi/2;o=cone(.18,.18,.16,'8FDCFF',(x,-.86,1.0),p,ro=.1);o.rotation_euler.x=math.pi/2
    tube([(.55,0,1.8),(.55,0,5.3)],.1,'8A5A33',p);poly([(.4,2.35),(.4,4.95),(-.75,4.2),(-1.25,3.6)] if 0 else [(.75,2.3),(2.5,2.45),(2.15,3.7),(.75,5.0)],.05,'FFFFFF',p,bev=.09);poly([(.85,2.95),(2.38,3.05),(2.25,3.5),(.8,3.6)],.08,'5AAEF5',p,bev=.06);poly([(.55,5.2),(1.35,5.45),(.55,5.75)],.04,RD,p,bev=.05)
def b_buoy(c,i):
    ball(1,'FFFFFF',(0,0,.15),None,(1.25,.8,.86),seg=44)
    tube([(math.cos(a*math.pi/16)*1.32,math.sin(a*math.pi/16)*.85,-.42) for a in range(33)],.27,RD)
    for a in(-1.57,-.6,.6,-2.5,2.5):ball(.3,'FFFFFF',(math.cos(a)*1.32,math.sin(a)*.85,-.42),None,(.75,1.1,1.02),seg=18) if a<0 else None
    tube([(0,0,.95),(0,0,1.35)],.05,NV);poly([(0,1.05),(.5,1.2),(0,1.38)],.03,YL,bev=.04)
def b_sea(c,i): # רצועת גלים מחזורית
    W=24
    for y,z,cc,n,h in((6,1.05,'4FB4E6',6,.75),(3,.6,'379FDB',5,.8),(0,.1,'2388C9',4,.9)):
        for k in range(-n,2*n+1):ball(1,cc,(-12+(k+.5)*W/n+(y*.35),y,z-.35),None,(W/n*.62,1.6,h),ro=.25,seg=44)
        box(80,1.6,2,cc,(0,y,z-1.3),bev=0)
        for k in range(-n,2*n+1):x=-12+(k+.5)*W/n+(y*.35);tube([(x-W/n*.3,y-1.45,z+h*.22),(x,y-1.62,z+h*.42),(x+W/n*.3,y-1.45,z+h*.22)],.055,'E9FAFF')
def b_ripple(c,i):tube([(-1.2,0,0),(-.6,0,.25),(0,0,0),(.6,0,.25),(1.2,0,0)],.09,'FFFFFF')
def b_dolphin(c,i): # קופץ מן המים, פונה שמאלה
    A='4F9FE0';L='F2FAFF'
    def P(t):return (-2.1+4.1*t, 2.55+1.15*math.sin(math.pi*(.18+.8*t)))
    def rr(t):return .30+.62*math.sin(math.pi*min(1,(t+.16)/1.05))**.8*(1-.42*t) if t<.9 else .2
    n=44
    for k in range(n+1):
        t=k/n;x,z=P(t);r=rr(t);ball(r,A,(x,0,z),None,(1,.86,1),seg=30)
        if .02<t<.72:ball(r*.86,L,(x-.03,-.2,z-.24*r-.1),None,(1,.9,.86),seg=26)
    x,z=P(0);tube([(x+.1,-.02,z-.05),(x-.45,-.02,z-.28),(x-.8,-.02,z-.36)],.21,A);tube([(x+.1,-.04,z-.28),(x-.4,-.04,z-.5),(x-.68,-.04,z-.55)],.15,L)
    tube([(x-.78,-.2,z-.5),(x-.35,-.24,z-.46),(x+.05,-.5,z-.3),(x+.3,-.62,z-.02)],.03,'2C5F8F')
    ball(.19,'FFFFFF',(x+.42,-.6,z+.28),None,(1,.6,1.1),ro=.1);ball(.125,'14213D',(x+.38,-.7,z+.28),None,(1,.5,1.1),ro=.05);ball(.045,'FFFFFF',(x+.42,-.77,z+.35),emit=1);ball(.14,'FF9DB5',(x+.52,-.68,z-.08),None,(1,.4,.7),seg=14)
    x,z=P(.47);poly([(-.5,0),(.55,-.05),(.75,.95),(.3,.75)],.07,A,bev=.12).location=(x,0,z+rr(.47)*.86)
    x,z=P(.33);o=poly([(-.3,0),(.35,0),(.75,-1.05),(.25,-.75)],.06,'3F8ED2',bev=.11);o.location=(x,-.72,z-.35)
    x,z=P(1);
    for q in(-1,1):o=ball(.62,A,(x+.35,q*.28,z-.12+q*.22),None,(.95,.4,.26));o.rotation_euler.y=.75-q*.5
    ball(1.7,'E9FAFF',(.1,0,.55),None,(1.35,.9,.2),ro=.3);ball(1.25,'8FD8F7',(.1,-.1,.72),None,(1.35,.9,.2),ro=.2)
    for j in range(13):a=j*.52;h=.35*(j%4);ball(.09+.05*(j%3),'E9FAFF',(.1+math.cos(a)*(1.9-.2*(j%3)),-.5+math.sin(a)*.6,.95+h),ro=.1,seg=14)
def b_ball(c,i):
    k=[('FF6F7D','FFFFFF'),('FFC93C','FFFFFF'),('67CB6A','FFFFFF')][i];ball(1,'FFFFFF',(0,0,0),ro=.2,seg=48)
    for q,s_ in((-1,1),(1,1)):ball(.72,k[0],(q*.62,0,0),None,(.58,1.12,1.18),ro=.2,seg=40)
    ball(.3,YL if i!=1 else RD,(0,0,.86),None,(1,1,.5),ro=.2)
def b_beach(W,H):
    back(14,W*1.8,H*1.4,H/2,grad('be',[(0,'BFEBFA'),(.45,'DDF6FF'),(1,'58B6F0')]));ball(.95,'FFE27A',(-W*.3,13,H*.84),emit=1.1);cloud(W*.3,11,H*.86,.7);cloud(-W*.1,12,H*.72,.45);cloud(-W*.48,11,H*.62,.5)
    for y,z,cc in((9,4.0,'54B7E8'),(6,3.3,'43A9E0'),(3,2.5,'3399D6'),(0,1.55,'2589CA'),(-3,.55,'1D7ABB')):
        n=int(W/2.6)
        for k in range(-n,n+1):x=k*2.6+y*.4;ball(1,cc,(x,y,z-.35),None,(1.75,1.5,.6),ro=.2,seg=40);tube([(x-.7,y-1.35,z-.12),(x,y-1.5,z+.02),(x+.7,y-1.35,z-.12)],.04,'E9FAFF')
        box(W*2,1.5,3,cc,(0,y,z-1.75),bev=0)
    for q in(-1,1):
        x=q*W*.42;hill(x,7.5,1.9,1.0,'F2DDA0',4.1,1.5);tube([(x,7,4.6),(x+q*.1,7,6),(x-q*.25,7,7.2)],.15,'A8703F')
        for a in range(6):b=a*1.047;tube([(x-q*.25,7,7.2),(x-q*.25+math.cos(b)*.7,7+math.sin(b)*.5,7.55),(x-q*.25+math.cos(b)*1.35,7+math.sin(b)*.9,6.95)],.13,'4FAF45')
# --- הכותל ---
def b_airb(c,i):
    p=E();ball(2.1,RD,(0,0,5.0),p,(1,1,1.08),ro=.25,seg=60)
    for k in range(6):
        a=k*math.pi/3+.26;pts=[(math.cos(a)*2.1*math.sin(t)*1.0,math.sin(a)*2.1*math.sin(t),5.0+2.27*math.cos(t)) for t in [j*math.pi/14 for j in range(1,14)]];tube(pts,.3,[YL,'FFFFFF'][k%2],p)
    cone(.75,.95,.4,YL,(0,0,2.75),p);d_alef(E((0,0,.75),s=.62,p=p))
    for x in(-.72,.72):
        for y in(-.4,.45):tube([(x,y,.9),(x*1.05,y,2.7)],.045,'8A5A33',p)
    box(1.75,1.15,1.05,'D99A52',(0,0,.5),p,bev=.2);box(1.9,1.3,.2,'A9653A',(0,0,1.02),p,bev=.09)
    for z in(.25,.6):box(1.8,1.2,.09,'B9783A',(0,0,z),p,bev=.04)
def b_tzbox(c,i): # קופת צדקה
    box(2.5,1.7,2.4,'4FA9F0',(0,0,1.3),bev=.26);box(2.75,1.95,.36,YL,(0,0,2.55),bev=.14);box(2.75,1.95,.3,YL,(0,0,.18),bev=.12);box(1.15,.5,.14,NV,(0,-.35,2.76),bev=.05)
    text('צדקה',.95,'FFFFFF',(0,-.93,1.72),depth=.05,bevel=.02)
    poly([(.42*math.sin(t)**3*1.05,.1+.36*math.cos(t)-.14*math.cos(2*t)-.06*math.cos(3*t)) for t in [j*math.pi/20 for j in range(40)]],.06,RD,bev=.09).location=(0,-.92,.78)
    tube([(-.62,0,2.75),(-.55,0,3.35),(.55,0,3.35),(.62,0,2.75)],.1,YL)
def b_coinb(c,i):
    o=cone(1,1,.2,['FFC93C','FFD75E','FFB92E'][i],(0,0,0),seg=64,ro=.2);o.rotation_euler.x=math.pi/2;tube([(math.cos(a*math.pi/20)*.93,-.08,math.sin(a*math.pi/20)*.93) for a in range(41)],.09,'F0A21E',ro=.2)
def b_kotel(W,H):
    back(14,W*1.8,H*1.4,H/2,grad('ko',[(0,'E4F8FF'),(.6,'BDEBFF'),(1,'5AB8F0')]));cloud(-W*.3,12,H*.93,.5);cloud(W*.33,12,H*.95,.45)
    z=2.75;row=0;top=H*.86
    while z<top:
        h=[1.12,1.0,1.04,.86,.72,.62,.56,.5,.5,.5][min(row,9)];x=-W*.75-R.random()*1.2
        while x<W*.75:
            w=h*(1.5+R.random()*1.0);c=['E9D3A4','E2C893','EFDCB4','DDC08A','E6CD9C'][R.randrange(5)];box(w-.05,1.0+.14*R.random(),h-.05,c,(x+w/2,5+R.random()*.1,z+h/2),bev=.09,ro=.85);x+=w
        z+=h;row+=1
    box(W*1.6,.6,top-2.6,'BFA06A',(0,5.35,(top+2.6)/2),bev=0,ro=.9)
    for i in range(int(W*.9)):
        x=R.uniform(-W*.5,W*.5);zz=R.choice([4.85,5.9,6.75,7.45]);
        if abs(x)<1.7 and zz<6:continue
        for j in range(6):ball(.13+.1*R.random(),['5DB850','4FA548','74C35F'][j%3],(x+R.uniform(-.32,.32),4.35-R.random()*.1,zz+R.uniform(-.22,.2)),ro=.8,seg=12)
    for j in range(16):
        for i in range(-10,11):box(1.62,2.15,.2,['EADBB8','E3D1A9','F0E3C6','DECBA0'][(i*3+j*5+R.randrange(2))%4],(i*1.66+(j%2)*.8,3.6-j*2.2,2.6),bev=.05,ro=.7)
    box(W*1.6,60,.1,'CDB586',(0,-24,2.62),bev=0)
    for x,y,q in((-W*.33,.6,1),(W*.31,1.2,-1),(W*.4,-.6,-1)):
        o=E((x,y,2.75),s=.62);ball(.42,'FFFFFF',(0,0,.42),o,(1.3,.8,.85));ball(.26,'FFFFFF',(q*.42,-.05,.88),o);o2=cone(.07,.0,.2,'F0A21E',(q*.72,-.05,.86),o);o2.rotation_euler.y=q*math.pi/2;ball(.045,'14213D',(q*.5,-.28,.94),o);ball(.3,'E3EAF2',(-q*.1,-.25,.48),o,(1.3,.4,.6));ball(.25,'FFFFFF',(-q*.62,0,.5),o,(1.4,.6,.3))
# --- הר ---
def b_climber(c,i):
    p=E();d_alef(E(s=1,p=p));e=E((.05,.45,.95),p=p);box(1.15,.6,1.25,'5AAEF5',(0,0,.55),e,bev=.22);box(.7,.25,.5,YL,(0,.35,.4),e,bev=.1)
    tube([(-.62,-.32,2.55),(-.1,-.42,2.38),(.5,-.36,2.5)],.14,RD,p) if 0 else None
def b_ledge(c,i):
    ball(1,'8FA3B8',(0,.1,-.25),None,(1.5,.95,.72),ro=.8,seg=40);ball(.55,'9DB0C4',(-.85,-.25,-.35),None,(1.1,.9,.9),ro=.8);ball(.5,'8599AF',(.9,-.2,-.4),None,(1.1,.9,.85),ro=.8)
    for x,z,r in((-1.0,.25,.5),(-.4,.42,.6),(.35,.42,.62),(1.0,.24,.5)):ball(r,'FFFFFF',(x,-.05,z),None,(1.15,1.25,.55),ro=.7,seg=28)
    box(2.25,.2,1.42,'C98A4E',(0,-1.0,-.34),bev=.16);box(2.02,.22,1.2,'FFF3DA',(0,-1.05,-.34),bev=.12)
def b_wall(c,i): # קיר הר מחזורי לגובה 14
    P=14;R.seed(5)
    box(40,1,60,'A9BDD2',(0,6,0),bev=0,ro=.9)
    L=[(R.uniform(-12,12),R.uniform(0,P),R.uniform(1.1,2.3),R.randrange(3)) for _ in range(46)]
    for x,z,r,k in L:
        for q in(-1,0,1):ball(r,['9FB4CA','B4C7DA','95ABC3'][k],(x,5.4,z+q*P),None,(1.3,.55,.85),ro=.9,seg=24)
    L=[(R.uniform(-12,12),(j+.5)*P/16,R.uniform(.7,1.4)) for j in range(16)]
    for x,z,s_ in L:
        for q in(-1,0,1):
            for a,b,r in((-.9,0,.45),(-.2,.12,.6),(.55,.06,.52),(1.1,-.05,.35)):ball(r*s_,'FFFFFF',(x+a*s_,4.5,z+b*s_+q*P),None,(1.25,.8,.55),ro=.7,seg=20)
    for x,z,s_ in((-10.4,2,1.0),(10.6,5,1.1),(-9.4,9,.9),(9.6,11.5,.95),(-5.2,12.5,.6),(4.8,7.2,.6)):
        for q in(-1,0,1):
            o=E((x,3.8,z+q*P),s=s_);cone(.16,.13,.5,WD,(0,0,.1),o)
            for j in range(3):cone(.95-.22*j,.1,.95,'3F9E6B',(0,0,.75+j*.55),o);cone(.62-.16*j,.08,.5,'FFFFFF',(0,-.04,.98+j*.55),o)
def b_snow(c,i):
    ball(1.7,'FFFFFF',(0,.1,-.05),None,(1.35,.9,.3),ro=.7)
    ball(1.15,'FFFFFF',(0,0,1.0),ro=.7,seg=44)
    if i>1:
        ball(.86,'FFFFFF',(0,0,2.45),ro=.7,seg=40);[ball(.1,NV,(0,-.84-.02*k,2.7-.3*k),seg=12) for k in range(3)]
        for q in(-1,1):tube([(q*.7,0,2.6),(q*1.3,-.1,2.95),(q*1.75,-.1,3.35)],.07,'8A5A33');tube([(q*1.4,-.1,3.03),(q*1.75,-.1,2.98)],.05,'8A5A33')
    if i>2:
        ball(.74,'FFFFFF',(0,-.05,3.65),ro=.7,seg=40)
        tube([(math.cos(a*math.pi/12)*.62,math.sin(a*math.pi/12)*.6-.02,3.12) for a in range(25)],.17,RD);tube([(.35,-.6,3.05),(.45,-.85,2.7),(.42,-.9,2.35)],.16,RD)
        for q in(-1,1):ball(.1,'14213D',(q*.26,-.72,3.82),seg=14);ball(.12,'FF9DB5',(q*.44,-.64,3.55),None,(1,.4,.7),seg=12)
        o=cone(.13,.02,.6,'FF9A3D',(0,-1.0,3.64));o.rotation_euler.x=math.pi/2;tube([(-.25,-.72,3.42),(-.1,-.78,3.32),(.1,-.78,3.32),(.25,-.72,3.42)],.035,NV)
        ball(.62,'4FA9F0',(0,.02,4.1),None,(1.05,1.05,.75));tube([(math.cos(a*math.pi/12)*.68,.0+math.sin(a*math.pi/12)*.68,4.03) for a in range(25)],.13,'FFFFFF');ball(.18,'FFFFFF',(0,0,4.62))
def b_snowball(c,i):ball(1,['FFFFFF','F2F9FF','FFFFFF'][i],(0,0,0),ro=.75,seg=48)
def b_summit(W,H):
    back(14,W*1.8,H*1.4,H/2,grad('su',[(0,'E6F7FF'),(.5,'AEE0FA'),(1,'4BA8EA')]));ball(.9,'FFE27A',(W*.33,13,H*.86),emit=1.1);cloud(-W*.32,11,H*.85,.6);cloud(W*.1,12,H*.7,.4)
    for x,h,c in((-.42,6.6,'93A9C2'),(.02,5.8,'A3B8CE'),(.4,7.0,'8BA2BC'),(-.18,5.0,'B4C6D9'),(.22,5.0,'AEC1D5')):
        o=cone(2.9,.05,h-1,c,(x*W,10 if h>5.5 else 8,1+(h-1)/2),seg=9,ro=.9);q=cone(1.14,.05,(h-1)*.36,'FFFFFF',(x*W,(10 if h>5.5 else 8)-.12,h-(h-1)*.17),seg=9,ro=.7)
    hill(-W*.3,5,W*.5,2.6,'EAF5FF');hill(W*.32,4.5,W*.55,2.4,'F2F9FF');hill(0,1,W*1.1,1.7,'FFFFFF',-.2,6)
    for x,y,s_ in((-.44,3.2,1.25),(-.33,3.8,.95),(.36,3.4,1.1),(.46,2.8,1.4)):
        o=E((x*W,y,1.7),s=s_);cone(.16,.13,.5,WD,(0,0,.1),o)
        for j in range(3):cone(.95-.22*j,.1,.95,'3F9E6B',(0,0,.75+j*.55),o);cone(.62-.16*j,.08,.5,'FFFFFF',(0,-.04,.98+j*.55),o)
    for j in range(int(W*4)):ball(.05+.05*R.random(),'FFFFFF',(R.uniform(-W/2,W/2),-3,R.uniform(1,H)),seg=8,emit=.3)
# --- מדבר (ג) ---
def b_jeep(c,i): # פונה שמאלה
    p=E(rot=(0,0,math.radians(10)));d_alef(E((.35,.1,1.35),s=.62,p=p))
    box(4.0,1.75,.85,'3DB87A',(0,0,1.05),p,bev=.26);box(1.35,1.65,.42,'3DB87A',(-1.25,0,1.6),p,bev=.2);box(4.15,1.85,.2,NV,(0,0,.68),p,bev=.08)
    tube([(-.62,-.72,1.75),(-.42,-.72,2.55),(-.42,.72,2.55),(-.62,.72,1.75)],.07,NV,p);tube([(1.55,-.72,1.4),(1.55,-.72,2.35),(1.55,.72,2.35),(1.55,.72,1.4)],.09,NV,p)
    for x in(-1.25,1.25):
        for r_,h,k,y in((.62,.42,'39435E',-.86),(.3,.5,YL,-.88),(.62,.42,'39435E',.86)):cone(r_,r_,h,k,(x,y,.6),p,seg=40).rotation_euler.x=math.pi/2
    for y in(-.5,.5):ball(.2,'FFF3B0',(-2.0,y,1.2),p,(.5,1,1),emit=.5)
    o=cone(.45,.45,.22,'39435E',(2.1,0,1.35),p);o.rotation_euler.y=math.pi/2;star_=poly(star(.3,.14),.03,YL,p,bev=.04);star_.location=(.55,-.9,1.12)
def b_sign(c,i):
    for x in(-.75,.75):cone(.1,.1,1.3,'A8703F',(x,.05,-.55),None)
    box(2.7,.22,1.5,'C98A4E',(0,0,.35),bev=.2);box(2.42,.25,1.24,'FFF3DA',(0,-.03,.35),bev=.14)
    ball(.55,'E9BE72',(-.75,-.1,-1.15),None,(1.4,.9,.4),ro=.9);ball(.55,'E9BE72',(.75,-.1,-1.15),None,(1.4,.9,.4),ro=.9)
    ball(.34,'57B35A',(1.45,-.1,-.62),None,(.7,.7,1.7),ro=.7);tube([(1.45,-.1,-.55),(1.85,-.1,-.5),(1.88,-.1,-.1)],.14,'57B35A',ro=.7)
def b_dunes(c,i):
    W=24
    for y,cc,L in((6,'F6D48C',((-8,1.5),(0,1.9),(8,1.6))),(2,'EFC677',((-11,1.0),(-4,1.2),(4,.95),(11,1.05))),(-1,'E6B765',((-7,.75),(1,.65),(9,.8)))):
        for x,h in L:
            for k in(-1,0,1):hill(x+k*W,y,5.6,h,cc,-.1,2.4)
        box(90,2,2,cc,(0,y,-.75),bev=0,ro=.9)
    for x in(-9,-1.5,6.5):
        for k in(-1,0,1):
            ball(.3,'57B35A',(x+k*W,-1.8,1.05),None,(.8,.8,2),ro=.7);tube([(x+k*W,-1.8,1.1),(x+k*W+.45,-1.8,1.15),(x+k*W+.48,-1.8,1.55)],.12,'57B35A',ro=.7);tube([(x+k*W,-1.8,.9),(x+k*W-.42,-1.8,.95),(x+k*W-.45,-1.8,1.3)],.11,'57B35A',ro=.7)
def b_camel(c,i): # גמל, פונה שמאלה
    A='E3AE6B';D='B97A3E';L='F7DDB0'
    ball(1.25,A,(.5,0,2.45),None,(1.35,.85,.85),seg=40);ball(.72,A,(.55,0,3.4),None,(.95,.75,.95),seg=30);ball(.42,D,(.55,0,3.95),None,(1.05,.85,.62),ro=.8)
    for x in(-.55,1.45):
        for y in(-.42,.42):tube([(x,y,2.1),(x+.03,y,1.2),(x,y,.3)],.24,A if y<0 else 'CF9A58');ball(.31,D,(x-.05,y,.18),None,(1.15,1,.6),ro=.6)
    tube([(-.7,0,2.3),(-1.5,0,2.2),(-1.75,0,3.1),(-1.65,0,4.05)],.42,A);ball(.68,A,(-1.75,0,4.35),None,(1.0,.86,.88),seg=32);ball(.5,L,(-2.3,-.03,4.1),None,(1.05,.92,.75),seg=28)
    for q in(-1,1):ball(.22,A,(-1.35,q*.5,4.75),None,(.6,.6,1.15),seg=16)
    ball(.34,D,(-1.6,0,4.95),None,(1,.8,.6),ro=.8)
    ball(.21,'FFFFFF',(-1.95,-.56,4.52),None,(1,.55,1.15),ro=.1);ball(.135,'5B3A1C',(-1.99,-.66,4.52),None,(1,.5,1.15),ro=.1);ball(.085,'14213D',(-2.0,-.72,4.52),None,(1,.4,1.1));ball(.04,'FFFFFF',(-1.96,-.76,4.6),emit=1)
    tube([(-2.16,-.62,4.8),(-1.98,-.7,4.86),(-1.76,-.66,4.8)],.045,D);ball(.05,D,(-2.68,-.25,4.22),seg=8);tube([(-2.7,-.28,3.98),(-2.45,-.46,3.9),(-2.15,-.5,3.98)],.035,'7A3B2B');ball(.14,'FF9FA0',(-2.0,-.56,4.18),None,(1,.4,.75),seg=12)
    tube([(1.95,0,2.7),(2.35,0,2.3),(2.4,0,1.75)],.09,A);ball(.17,D,(2.4,0,1.62),ro=.8)
    o=poly([(-.85,.2),(.85,.2),(.75,-.95),(-.75,-.95)],.05,'E2574C',bev=.08);o.location=(.5,-1.08,2.85);tube([(-.2,-1.17,2.2),(1.2,-1.17,2.2)],.07,YL)
def b_pail(c,i):
    k=['4FA9F0','5BC0DE','6C8CF0'][i];o=cone(.78,1.0,1.55,k,(0,0,0),seg=48,ro=.25);tube([(math.cos(a*math.pi/16)*1.0,math.sin(a*math.pi/16)*1.0,.78) for a in range(33)],.09,'FFFFFF');ball(.93,'BDEBFF',(0,0,.72),None,(1,1,.16),ro=.05)
    tube([(-1.02,0,.72),(-.8,0,1.6),(.8,0,1.6),(1.02,0,.72)],.055,'8FA3B8',ro=.2);ball(.74,'FFFFFF',(0,-.72,-.02),None,(.98,.42,.84),ro=.35,seg=40)
def b_desert(W,H):
    back(14,W*1.8,H*1.4,H/2,grad('de',[(0,'FFF0CC'),(.4,'FFE3AE'),(.62,'CDECF9'),(1,'63BFF2')]));ball(1.05,'FFE27A',(-W*.3,13,H*.84),emit=1.2);cloud(W*.32,11,H*.86,.5)
    hill(-W*.35,10,W*.5,3.7,'F6D48C');hill(W*.38,9.5,W*.55,3.2,'F2CC7E');hill(0,3,W*1.1,2.0,'EDC374',-.2,7)
    for x,y,s_ in((-W*.4,5,1.15),(-W*.31,6,.9),(W*.4,5.4,1.05)):
        tube([(x,y,1.9),(x+.15*s_,y,1.9+1.6*s_),(x-.1*s_,y,1.9+2.9*s_)],.17*s_,'A8703F')
        for a in range(7):b=a*.9;tube([(x-.1*s_,y,1.9+2.9*s_),(x-.1*s_+math.cos(b)*.7*s_,y+math.sin(b)*.5,1.9+3.25*s_),(x-.1*s_+math.cos(b)*1.4*s_,y+math.sin(b)*.9,1.9+2.6*s_)],.14*s_,'4FAF45')
    ball(1,'6CC6EE',(W*.22,1.0,1.86),None,(1.8,1.6,.07),ro=.05,seg=48)
    for j in range(12):ball(.1+.14*R.random(),'D9A659',(R.uniform(-W/2,W/2),R.uniform(-3,0),1.55),None,(1.2,1,.7),ro=.9,seg=14)
# --- לבנה (ל) ---
def b_rocket(c,i): # פונה שמאלה
    p=E(rot=(0,0,0));o=ball(1,'FFFFFF',(0,0,0),p,(2.2,.95,.95),seg=56,ro=.2);o=ball(.96,RD,(-1.05,0,0),p,(1.28,.84,.84),seg=48,ro=.2)
    tube([(-.62,math.cos(a*math.pi/16)*.94,math.sin(a*math.pi/16)*.94) for a in range(33)],.08,YL,p)
    cone(.72,.72,.2,YL,(.25,-.72,.12),p,seg=48).rotation_euler.x=math.pi/2;cone(.58,.58,.24,'9ADCFB',(.25,-.76,.12),p,seg=48,ro=.1).rotation_euler.x=math.pi/2;d_alef(E((.25,-1.0,-.38),s=.36,p=p))
    for q,z in((1,.75),(-1,-.75)):poly([(1.0,z*.9),(1.95,z*.55),(2.6,z*2.1),(2.05,z*2.15)],.09,RD,p,bev=.12)
    o=cone(.5,.62,.4,NV,(2.15,0,0),p);o.rotation_euler.y=math.pi/2
    for r_,x,k in((.5,2.65,'FF9A3D'),(.36,2.95,'FFC93C'),(.24,3.3,'FFF3B0')):ball(r_,k,(x,0,0),p,(1.7,.9,.9),emit=.7)
def b_planet(c,i):
    k,d=[('FFE3A3','F5C76B'),('BDEBFF','8CD0F2'),('FFC9D6','F59DB4')][i];ball(1,k,(0,0,0),seg=56,ro=.5)
    for x,z,r in((-.62,.55,.16),(.7,-.42,.2),(.55,.66,.11),(-.55,-.68,.13)):ball(r,d,(x*.94,-.42,z*.94),None,(1,.5,1),ro=.7,seg=18)
def b_star1(c,i):poly(star(1,.5),.16,'FFE27A',bev=.16,emit=.35)
def b_moon(c,i):
    L='FFF1B8';ball(2,L,(0,0,0),seg=72,ro=.7,emit=.12)
    for x,z,r in((-1.25,.95,.32),(1.3,1.0,.24),(1.45,-.75,.3),(-1.45,-.6,.2),(.2,1.55,.2)):ball(r,'F2D98A',(x,-math.sqrt(max(.1,4-x*x-z*z))+.08,z),None,(1,.4,1),ro=.8,seg=22)
    for q in(-1,1):
        ball(.34,'FFFFFF',(q*.62,-1.82,.32),None,(1,.5,1.2),ro=.1);ball(.22,'4A7BD0',(q*.6,-1.95,.32),None,(1,.5,1.15),ro=.1);ball(.13,'14213D',(q*.59,-2.04,.32),None,(1,.4,1.1));ball(.06,'FFFFFF',(q*.59+.08,-2.1,.44),emit=1);ball(.26,'FFB3A7',(q*1.12,-1.62,-.3),None,(1,.35,.7),seg=18)
    tube([(-.5,-1.88,-.42),(-.25,-1.95,-.68),(.25,-1.95,-.68),(.5,-1.88,-.42)],.07,'A35B3B')
def b_starb(c,i):poly(star(1.25,.78),.2,['FFD84D','FFE27A','FFC93C'][i],bev=.24,ro=.3)
def b_space(W,H):
    back(14,W*1.8,H*1.4,H/2,grad('sp',[(0,'7A6FE0'),(.4,'4B4BB8'),(1,'23235F')]))
    for j in range(int(W*9)):ball(.03+.05*R.random(),'FFFFFF',(R.uniform(-W/2,W/2),12,R.uniform(1.5,H)),seg=8,emit=2)
    for x,z,r,k,ri in((-.36,.78,.62,'FFB07A',1),(.38,.66,.45,'8FE0C0',0),(.3,.9,.28,'FF9DB5',0)):
        ball(r,k,(x*W,10,z*H),seg=36)
        if ri:q=E((x*W,10,z*H),(math.radians(20),math.radians(18),0));tube([(math.cos(a*math.pi/16)*r*1.7,math.sin(a*math.pi/16)*r*1.7,0) for a in range(33)],.07,'FFE3A3',q)
    for a,y,z,s_ in((-W*.42,3,1.0,1.5),(-W*.2,1.5,.6,1.7),(W*.05,2.5,.5,1.6),(W*.28,1.5,.7,1.7),(W*.46,3,1.0,1.5)):cloud(a,y,z,s_,'E6E2FF')
    for x in range(-int(W/2)-1,int(W/2)+2):ball(1.1,'D8D3FA',(x,-1.5,-.2+.2*(x%2)),None,(1.2,.8,.85),ro=.9)
def b_night(c,i): # שכבת עננים מחזורית ללילה
    W=24
    for j in range(16):
        x=-12+j*1.5;r=[1.0,1.35,1.15,1.5][j%4]
        for k in(-1,0,1):ball(r,'C9C4F5',(x+k*W,3,.3),None,(1.15,.8,.9),ro=.9);ball(r*.8,'E9E6FF',(x+.8+k*W,0,-.1),None,(1.2,.8,.85),ro=.9)
# --- ג'ונגל (ק) ---
def b_leaf(c,i):
    for a,s_,k in((-1.25,1.0,'3FA04D'),(1.25,1.0,'3FA04D'),(-.75,1.15,'58BE5F'),(.75,1.15,'58BE5F'),(0,1.25,'6BCB6C')):o=ball(1,k,(a,.2,.38),None,(1.15*s_,.75,.3*s_),ro=.5,seg=30);o.rotation_euler.y=a*.22
    tube([(-1.9,.3,.1),(-.6,.25,-.05),(.6,.25,-.05),(1.9,.3,.1)],.2,'8A5A33',ro=.8)
    box(2.35,.2,1.42,'C98A4E',(0,-.85,-.42),bev=.16);box(2.1,.22,1.2,'FFF3DA',(0,-.9,-.42),bev=.12)
def b_jwall(c,i):
    P=14;R.seed(9);box(40,1,60,'4C9F57',(0,7,0),bev=0,ro=.9)
    L=[(R.uniform(-12.5,12.5),R.uniform(0,P),R.uniform(.9,1.9),R.randrange(4)) for _ in range(80)]
    for x,z,r_,k in L:
        for q in(-1,0,1):ball(r_,['57B060','66BE6B','4FA658','72C875'][k],(x,6,z+q*P),None,(1.2,.55,.95),ro=.8,seg=22)
    for x,w in((-8.6,.75),(8.9,.7),(0.2,.55)):
        cone(w,w,60,'A8763F',(x,5.0,7),seg=36,ro=.85)
        for j in range(7):
            for q in(-1,0,1):tube([(x-w*.75,5.0-w*.72,j*2+q*P),(x,5.0-w*1.03,j*2-.12+q*P),(x+w*.75,5.0-w*.72,j*2+q*P)],.055,'8A5A33',ro=.9)
    for x0,ph in((-4.6,0),(4.4,2),(-11.2,1),(11.4,3)):
        tube([(x0+.45*math.sin(z*2*math.pi/P+ph),4.4,z) for z in [j*P/14-P for j in range(43)]],.1,'3C8B45')
        for j in range(14):
            for q in(-1,0,1):z=j*P/14;ball(.3,'7ED67F',(x0+.45*math.sin(z*2*math.pi/P+ph)+(.28 if j%2 else -.28),4.25,z+q*P),None,(1.2,.5,.6),ro=.6,seg=14)
    for x,z,k in((-6.4,3,'FF7FA6'),(6.7,5.5,'FFC93C'),(-2.6,9.5,'FFC93C'),(2.6,12.4,'FF7FA6'),(10.2,10,'C79BF2'),(-10.2,7,'FF9A4D')):
        for q in(-1,0,1):
            for a in range(6):b=a*1.047;ball(.24,k,(x+math.cos(b)*.3,4.1,z+math.sin(b)*.3+q*P),None,(1,.5,1),seg=14)
            ball(.17,YL if k!='FFC93C' else 'FF7A4D',(x,3.95,z+q*P),seg=12)
def b_monkey(c,i):
    A='9A623A';L='F6D3A6'
    ball(1,A,(0,.1,1.35),None,(.95,.82,1.12),seg=40);ball(.7,L,(0,-.42,1.3),None,(.85,.5,1.05),seg=30)
    for q in(-1,1):
        tube([(q*.5,.1,.75),(q*1.25,-.3,.85),(q*1.05,-.6,.25)],.26,A);ball(.32,L,(q*1.05,-.8,.2),None,(1,1.25,.65),seg=20)
        tube([(q*.75,0,1.95),(q*1.45,-.25,1.75),(q*1.35,-.55,2.55)] if q>0 else [(q*.75,0,1.95),(q*1.35,-.35,1.45),(q*.75,-.85,1.2)],.2,A);ball(.25,L,(q*1.35,-.6,2.7) if q>0 else (q*.68,-.92,1.2),seg=18)
        ball(.42,A,(q*1.08,.05,3.35),None,(.9,.55,1),seg=24);ball(.27,L,(q*1.12,-.16,3.35),None,(.9,.4,1),seg=20)
    tube([(.6,.7,.7),(1.7,.8,.7),(2.1,.7,1.7),(1.7,.6,2.3),(1.45,.6,1.9)],.13,A)
    ball(1.02,A,(0,0,3.25),None,(1.02,.92,1),seg=44)
    for q in(-1,1):ball(.5,L,(q*.33,-.58,3.38),None,(.85,.75,1),seg=28);ball(.22,'FFFFFF',(q*.33,-.98,3.42),None,(1,.55,1.18),ro=.1);ball(.14,'5B3A1C',(q*.31,-1.08,3.42),None,(1,.5,1.15));ball(.085,'14213D',(q*.3,-1.14,3.42),None,(1,.4,1.1));ball(.042,'FFFFFF',(q*.3+.05,-1.18,3.5),emit=1);ball(.14,'FF9FA0',(q*.66,-.88,3.0),None,(1,.4,.75),seg=12);tube([(q*.5,-.98,3.76),(q*.32,-1.03,3.84),(q*.15,-1.02,3.78)],.045,'6B3F1D')
    ball(.6,L,(0,-.72,2.82),None,(1.12,.72,.72),seg=30);ball(.07,'6B3F1D',(-.1,-1.17,2.98),seg=8);ball(.07,'6B3F1D',(.1,-1.17,2.98),seg=8);ball(.2,'8A2433',(0,-1.08,2.66),None,(1.3,.5,.65));ball(.13,'FF8FA3',(0,-1.14,2.6),None,(1.1,.4,.5));tube([(-.2,-.2,4.2),(0,-.3,4.5),(.15,-.3,4.35)],.09,A)
def b_jungle(W,H):
    back(14,W*1.8,H*1.4,H/2,grad('ju',[(0,'D8F5C8'),(.5,'C4F0D8'),(1,'7CCFF0')]));cloud(W*.1,12,H*.85,.5)
    for j in range(int(W*5)):x=R.uniform(-W*.55,W*.55);d=abs(x)/(W/2);ball(.8+R.random()*.7,['57B060','66BE6B','4FA658','7BCF7D'][j%4],(x,9+R.random()*2,1.2+R.random()*(1.8+4.5*d*d)),None,(1.2,.7,.9),ro=.8,seg=22)
    hill(0,3,W*1.1,1.9,'6FC65B',-.2,7)
    for x,w in((-W*.45,.55),(W*.45,.6)):
        cone(w*1.15,w*.85,14,'A8763F',(x,4.5,7),seg=32,ro=.85)
        for j in range(8):tube([(x-w*.75,4.5-w*.7,2+j),(x,4.5-w*1.03,1.88+j),(x+w*.75,4.5-w*.7,2+j)],.05,'8A5A33')
    for j in range(14):x=-W*.55+W*1.1*j/13;ball(1.0+.3*R.random(),['58B84A','66C555','4FAC44'][j%3],(x,3.8,H*.99+.35*math.sin(j*2)),None,(1.2,.8,.75),ro=.75,seg=24)
    for x,l in((-W*.33,3.4),(W*.31,2.7),(-W*.18,1.9),(W*.17,1.6)):tube([(x,3.4,H),(x+.2,3.4,H-l*.5),(x,3.4,H-l)],.07,'3C8B45');[ball(.22,'7ED67F',(x+(.2 if k%2 else -.15),3.3,H-l*(k+1)/5),None,(1.2,.5,.6),seg=12) for k in range(5)]
    for j in range(int(W*3)):x=R.uniform(-W/2,W/2);y=R.uniform(-3,1.5);(grass if j%3 else lambda a,b,s,z:flower(a,b,s,['FFFFFF','FF9DB5','FFE066','D9B8FF'][j%4],z))(x,y,1.1,1.5+.05*y)
JOBS={}
for n in('pond','orch','room','sky','savana','beach','kotel','summit','desert','space','jungle'):
    JOBS[n+'-p']=(globals()['b_'+n],'bg',(800,920));JOBS[n+'-l']=(globals()['b_'+n],'bg',(1360,560))
for n,cs in(('fish',CO),('balloon',['FF6F7D','FFC93C','5AAEF5','67CB6A','A98BF2','FF9A4D']),('car',CO)):
    for i,c in enumerate(cs):JOBS[n+str(i)]=(globals()['b_'+n],'sp',(c,i))
for i in range(3):JOBS['fruit'+str(i)]=(b_fruit,'sp',('',i))
JOBS['carE']=(b_carE,'sp',('',0));JOBS['chest']=(b_chest,'sp',('',0));JOBS['lid']=(b_lid,'sp',('',0));JOBS['loco']=(lambda c,i:loco(E(rot=(0,0,0))),'sp',('',0))
for n in('plane','puff','lion','ship','buoy','ripple','dolphin','airb','tzbox','climber','ledge','jeep','sign','camel','rocket','star1','moon','leaf','monkey'):JOBS[n]=(globals()['b_'+n],'sp',('',0))
JOBS['land']=(b_land,'strip',('',0));JOBS['sea']=(b_sea,'strip',('',0));JOBS['wall']=(b_wall,'vert',('',0))
JOBS['dunes']=(b_dunes,'strip',('',0));JOBS['night']=(b_night,'strip',('',0));JOBS['jwall']=(b_jwall,'vert',('',0))
for n in('ball','coinb','snowball','pail','planet','starb'):
    for i in range(3):JOBS[n+str(i)]=(globals()['b_'+n],'sp',('',i))
for i in(1,2,3):JOBS['snow'+str(i)]=(b_snow,'sp',('',i))
# ===== מפת התפריט: כל מקום הוא כפתור =====
def _md():
    src=open('/home/claude/bl/models.py').read().split("\n",1)[1];ns=dict(globals());exec(src[:src.index("ALL={k[2:]")],ns);return ns
def base(r=2.2,c='F3DFAE'):
    q=cone(r,r*.96,.24,c,(0,0,-.1),seg=64,ro=.9);
    for i in range(int(r*9)):
        a=i*2*math.pi/int(r*9);ball(.17+.05*(i%3),['E9E2D6','D9D0C3','F4EEE4'][i%3],(math.cos(a)*r,math.sin(a)*r,.02),None,(1.15,1,.7),ro=.8,seg=12)
def bush(x,y,s=.35):
    for a in(-.6,0,.6):ball(s*(1 if a else 1.2),'58BE5F',(x+a*s*1.2,y,s*.7),ro=.7,seg=16)
def v_letters(c,i):
    base(2.2);text('א',4.6,'FFB92E',(0,0,2.0),depth=.16,bevel=.05);bush(-1.6,-.8);bush(1.65,-.7,.28);text('ב',1.7,'FF7FA6',(1.75,-.9,.95),depth=.16,bevel=.05);text('ג',1.6,'5AAEF5',(-1.65,-1.2,.85),depth=.16,bevel=.05)
def v_stages(c,i):
    base(2.3)
    for k,cc in enumerate(('FF8A8A','FFB86B','FFE27A','8FE08A','7CC8FF')):box(.86,1.7,.55*(k+1),cc,(1.55-k*.78,0,.275*(k+1)),bev=.1)
    tube([(-1.56,0,2.7),(-1.56,0,4.6)],.07,'8A5A33');poly([(0,0),(1.35,-.42),(0,-.85)],.05,RD,bev=.07).location=(-1.5,0,4.55);ball(.13,YL,(-1.56,0,4.66));o=poly(star(.42,.2),.08,YL,bev=.08);o.location=(-1.56,-.55,3.05);bush(1.7,-1.1,.28)
def v_city(c,i):
    M_=_md();base(3.3);M_['m_mikdash'](E((0,.7,0),s=.42));house(E((-2.1,-.9,0),s=.72),'FFE3B8',RD);house(E((2.1,-.9,0),s=.72),'FFFFFF','4F8FE0');btree(-2.6,.6,.7);btree(2.7,.7,.75)
def v_train(c,i):
    base(2.9)
    for y in(-.75,.35):box(5.9,.12,.12,'8FA3B8',(0,y,.12),bev=.03,ro=.2)
    for k in range(9):box(.24,1.7,.1,'8A5A33',(-2.6+k*.65,-.2,.05),bev=.03)
    loco(E((.95,-.2,.1),s=.95));p=E((-1.75,-.2,.1),s=.95);box(1.7,1.2,.28,NV,(0,0,.5),p,bev=.08);box(1.6,1.15,.85,'FFC928',(0,0,1.05),p,bev=.14)
    for x in(-.45,.45):cone(.32,.32,.18,'39435E',(x,-.62,.34),p).rotation_euler.x=math.pi/2;cone(.15,.15,.22,YL,(x,-.64,.34),p).rotation_euler.x=math.pi/2
    for x,cc in((-.4,RD),(.15,'8FE08A'),(.5,'FF9A4D')):ball(.33,cc,(x,0,1.62),p)
def v_shop(c,i):M_=_md();base(2.5);M_['m_stall'](E(rot=(0,0,math.radians(14)),s=.8))
def v_games(c,i):base(2.1);d_games(E((0,.2,0),s=1.15));ball(.5,RD,(1.55,-1.1,.5),ro=.2);ball(.505,'FFFFFF',(1.55,-1.1,.5),None,(1,1,.28),ro=.2);cone(.5,.05,.9,'8FCBF5',(-1.6,-.9,.45))
def v_home(c,i):
    base(2.5);house(E(rot=(0,0,math.radians(16)),s=1.35),'FFF1D2',RD)
    for x in(-2,-1.6,1.45,1.85):box(.16,.12,.75,'FFFFFF',(x,-1.35,.36),bev=.05)
    for x in(-1.8,1.65):box(.75,.08,.12,'FFFFFF',(x,-1.35,.45),bev=.03)
    flower(-.9,-1.75,1,'FF9DB5');flower(1.0,-1.8,1,'FFE066');btree(2.0,.7,.75)
def v_pond(c,i):
    base(2.6);ball(1,'5CC9EE',(0,0,.02),None,(2.3,2.3,.12),ro=.05,seg=64)
    for r_ in(.7,1.25):tube([(-.2+math.cos(a*math.pi/16)*r_,-.5+math.sin(a*math.pi/16)*r_,.13) for a in range(33)],.035,'E9FAFF')
    p=E((-.2,-.5,1.15),(0,math.radians(35),0),.72);ball(1,'FFA24D',(0,0,0),p,(1.12,.55,.88),seg=40)
    for q in(-1,1):ball(.5,'F0853F',(1.3,.03,q*.36),p,(.78,.2,.62)).rotation_euler.y=-q*.6
    ball(.5,'F0853F',(.1,.05,.84),p,(1.2,.2,.5));ball(.19,'FFFFFF',(-.66,-.42,.26),p,(1,.6,1.1),ro=.1);ball(.11,'14213D',(-.7,-.52,.26),p,(1,.5,1.1));ball(.04,'FFFFFF',(-.73,-.58,.33),p,emit=1);tube([(-1.0,-.2,-.16),(-.88,-.36,-.25),(-.72,-.44,-.2)],.04,'7A3B4B',p)
    for x,y,h in((1.75,.9,1.7),(1.95,.5,1.3),(1.5,1.3,1.4)):tube([(x,y,0),(x+.1,y,h*.5),(x+.05,y,h)],.06,'3F9E4D');ball(.13,'9A623A',(x+.05,y,h+.15),None,(.8,.8,2),seg=12)
    ball(.55,'58BE5F',(-1.4,.7,.14),None,(1,1,.12));ball(.42,'58BE5F',(1.1,-1.3,.14),None,(1,1,.12));ball(.16,'FF9DB5',(-1.4,.7,.3))
    tube([(-2.2,1.2,.1),(-1.6,.8,2.4),(-.6,.2,3.4)],.07,'8A5A33');tube([(-.6,.2,3.4),(-.45,-.1,2.4)],.02,'FFFFFF')
def v_orch(c,i):
    M_=_md();base(2.5);M_['m_fruit'](E((-.95,.5,0),s=.92));M_['m_fruit'](E((1.05,.2,0),(0,0,1.2),.8))
    o=E((.1,-1.35,0),s=.75);cone(.62,.85,.85,'D99A52',(0,0,.4),o,seg=40);tube([(-.82,0,.8),(-.7,0,1.6),(.7,0,1.6),(.82,0,.8)],.07,'B9783A',o)
    for x,y,k in((-.35,-.2,RD),(.1,-.35,'FFB347'),(.45,-.05,RD),(0,.2,'FFD34D')):ball(.3,k,(x,y,.95),o)
def v_garden(c,i):
    base(2.4,'A9744A')
    for j,(y,n) in enumerate(((.9,4),(0,5),(-.95,4))):
        for k in range(n):
            x=(k-(n-1)/2)*.92;q=['FF7FA6','FFC928','9B7BEF','FF8A5C','FFFFFF'][(k+j*2)%5];h=1.25-.1*j;tube([(x,y,.05),(x+.03,y,h)],.07,'3F9E4D');[ball(.27,q,(x+math.cos(a*1.2566)*.26,y-.05,h+.15+math.sin(a*1.2566)*.26),None,(1,.55,1),seg=16) for a in range(5)];ball(.19,YL if q!='FFC928' else 'FF7A4D',(x,y-.2,h+.15),seg=14);ball(.2,'58BE5F',(x+.2,y,.5),None,(1.3,.4,.6),seg=12)
def v_missions(c,i):
    base(2.0);tube([(0,0,0),(0,0,2.4)],.16,'A8703F');box(2.5,.24,.8,'C98A4E',(.1,-.14,1.35),bev=.12);o=poly(star(1.25,.68),.2,YL,bev=.25,ro=.25);o.location=(0,-.05,3.3);eyes(E(),0,-.5,3.4,.85);smile(E(),0,-.52,3.05,1);bush(-1.3,-.7);flower(1.2,-.9,1.1,'FF9DB5')
def v_coll(c,i):base(2.1);d_bag(E((0,.1,0),(0,0,math.radians(12)),1.4));poly(star(.45,.22),.09,YL,bev=.1).location=(1.55,-1.1,.6);ball(.34,'5AAEF5',(-1.5,-1.1,.34),ro=.15)
def v_friend(c,i):
    M_=_md();base(2.3)
    for x,b in((-.98,'girl'),(1.0,'boy')):
        p=E((x,0,0),(0,0,-x*.18));M_['m_'+b+'1'](p)
        for q in(-1,1):M_['m_'+b+'leg'](E((q*.3,0,1.05),p=p));M_['m_'+b+'arm1'](E((q*.58,0,1.98),(0,-q*.16 if q*x<0 or b=='girl' else -q*2.6,0),p=p))
def v_voice(c,i):base(2.0);d_voice(E((0,.1,.1),s=1.25));bush(1.4,-.9,.26)
def v_story(c,i):base(2.3);d_story(E((0,0,.1),s=1.3))
def v_play(c,i):base(2.6);d_alef(E((0,0,.05),s=1.5))
def v_title(c,i):
    t='בְּרֵאשִׁית';text(t,3,'2F4A8A',(.06,.3,-.06),depth=.12,bevel=.06);text(t,3,'FFE9A8',(0,-.2,0),depth=.08,bevel=.03)
def b_map(W,H): # רקע: אחו רחב, גבעות ושמיים
    back(40,W*2.4,H*1.6,H*.95,grad('mp',[(0,'EAFBFF'),(.45,'BDEBFF'),(1,'5DB9F2')]))
    T=math.tan(math.radians(34))
    ball(1,'8FD96C',(0,0,-1.0),None,(W*2.2,H*1.45,1.0),ro=.95,seg=96)
    for x,y,r_,c in((-.5,.98,.42,'A5DE86'),(.05,1.05,.5,'B4E697'),(.52,.98,.4,'9BD97B')):ball(1,c,(x*W,y*H,-.6),None,(r_*W+2,2.6,2.2),ro=.9,seg=60)
    n=int(W*H*1.1)
    for j in range(n):
        x=R.uniform(-W*.62,W*.62);y=R.uniform(-H*.75,H*.82);k=j%7
        if k==0:flower(x,y,.75,['FFFFFF','FFB3C7','FFE066','D9B8FF'][j//7%4])
        else:grass(x,y,.75,0,['6FC255','7ACB5E','5FB548'][k%3])
    for j in range(int(H*1.3)):
        for q in(-1,1):
            y=-H*.7+j*1.18+R.random()*.5
            if y>H*.86:continue
            x=q*(W*.5+R.uniform(-.1,.9));btree(x,y,.85+R.random()*.3,0,['5DB850','6CC45A','4FAC54'][j%3])
    for j in range(int(W*.9)):x=-W*.45+j*1.1+R.random()*.4;btree(x,H*.84+R.random(),.7,0,['5DB850','6CC45A'][j%2])
    cloud(-W*.3,34,H*1.32,1.1);cloud(W*.33,34,H*1.42,.95);cloud(W*.02,35,H*1.22,.7)
for n in('letters','stages','city','train','shop','games','home','pond','orch','garden','missions','coll','friend','voice','story','play'):JOBS['v_'+n]=(globals()['v_'+n],'pl',('',0))
JOBS['v_title']=(v_title,'sp',('',0));JOBS['map-p']=(b_map,'map',(900,1800));JOBS['map-l']=(b_map,'map',(1600,800))
def v_chest(c,i):
    A='B8692F';B='D98A45';p=E(rot=(0,0,math.radians(16)))
    box(3.5,2.2,1.65,B,(0,0,.92),p,bev=.16)
    for z in(.5,1.05,):box(3.56,2.26,.07,A,(0,0,z),p,bev=.02)
    for x in(-1.4,1.4):
        box(.42,2.36,1.8,YL,(x,0,.92),p,bev=.1,ro=.22)
        for z in(.35,.95,1.5):ball(.09,'FFF0B0',(x,-1.19,z),p,(1,.6,1),ro=.15,seg=12)
    box(3.62,2.34,.24,YL,(0,0,1.72),p,bev=.1,ro=.22)
    for x in(-1.55,1.55):
        for y in(-.9,.9):ball(.24,'F0A21E',(x,y,.12),p,seg=16)
    def lid(q):
        for a in range(9):
            t=math.pi*a/8
            o=box(3.45,.52,.2,B if a%2 else 'CC7C3A',(0,-math.cos(t)*1.02,math.sin(t)*.92),q,bev=.06);o.rotation_euler.x=math.pi/2-t
        for x in(-1.4,1.4):tube([(x,-math.cos(math.pi*a/12)*1.13,math.sin(math.pi*a/12)*1.04) for a in range(13)],.17,YL,q,ro=.22)
        for x in(-1.72,1.72):o=cone(1.0,1.0,.12,A,(x,0,0),q,seg=48);o.rotation_euler.y=math.pi/2;o.scale=(.9,1,1)
        box(.72,.24,.8,YL,(0,-1.16,-.12),q,bev=.12,ro=.2);ball(.13,NV,(0,-1.29,-.05),q);box(.1,.08,.26,NV,(0,-1.28,-.24),q,bev=.02)
    if i==0:lid(E((0,0,1.86),p=p))
    else:
        lid(E((0,.95,2.35),(math.radians(-78),0,0),p=p));box(3.1,1.8,.1,'5A3216',(0,0,1.76),p,bev=0)
        rr=random.Random(4)
        for k in range(70):
            x=rr.uniform(-1.4,1.4);y=rr.uniform(-.85,.8);z=1.85+.62*(1-(x/1.6)**2)*(1-(y/1.2)**2)+rr.random()*.1;o=cone(.3,.3,.09,['FFC93C','FFD75E','FFB92E'][k%3],(x,y,z),p,seg=24,ro=.15);o.rotation_euler=(rr.uniform(-.7,.7),rr.uniform(-.7,.7),0)
        for x,y,z,k in((-.9,-.5,2.35,'FF6F9C'),(.75,-.55,2.35,'5AAEF5'),(.05,-.2,2.62,'67CB6A'),(1.1,.2,2.3,'9B7BEF')):ball(.24,k,(x,y,z),p,(1,1,1.15),ro=.05,seg=8)
JOBS['chest0']=(v_chest,'pl',('',0));JOBS['chest1']=(v_chest,'pl',('',1))
def v_hammer(c,i):
    house(E((-.25,.5,0),s=1.0),'FFE3B8',RD);p=E((1.05,-1.2,.2),(0,math.radians(28),0));tube([(0,0,0),(0,0,2.3)],.17,WD,p);box(1.7,.7,.62,'5B7FA6',(0,0,2.45),p,bev=.12);box(.3,.76,.7,'39435E',(-.75,0,2.45),p,bev=.06);flower(-1.4,-.9,1.2,'FF7FA6')
JOBS['hammer']=(v_hammer,'pl',('',0))
def _house(n):
    def f(c,i):
        src=open('/home/claude/bl/models.py').read().split("\n",1)[1];ns=dict(globals());exec(src[:src.index("ALL={k[2:]")],ns);ns['m_'+n](E(rot=(0,0,math.radians(16))))
    return f
for n in('suka','shofar','nerot','tzitzit','chala','mezuza','garden','gavia','kipa','chumash','sefer','tefilin','etrog','dvash','raashan','kupa','lulav','havdala','lev','zayit','talit','yayin','sidur','arava','pesach','shma'):JOBS['h_'+n]=(_house(n),'sp',('',0))
if __name__=='__main__':
    want=sys.argv[1:] or list(JOBS)
    if want[0]=='bg':want=[k for k in JOBS if JOBS[k][1]=='bg']
    if want[0]=='sp':want=[k for k in JOBS if JOBS[k][1]=='sp']
    W_=bpy.data.worlds.new('w');S.world=W_;W_.use_nodes=True;bgn=W_.node_tree.nodes['Background'];bgn.inputs[0].default_value=srgb('E6F2FF')
    def sun(rot,en,c,ang):
        l=bpy.data.lights.new('s','SUN');l.energy=en;l.color=srgb(c)[:3];l.angle=ang;o=bpy.data.objects.new('s',l);o.rotation_euler=rot;link(o)
    sun((math.radians(46),0,math.radians(-30)),2.9,'FFF0D6',.3);sun((math.radians(-60),0,math.radians(30)),.9,'BFD8FF',.4)
    cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.clip_end=200;co=bpy.data.objects.new('c',cam);link(co);S.camera=co
    S.render.engine='CYCLES';S.cycles.use_denoising=True;S.cycles.max_bounces=4;S.view_settings.view_transform='Khronos PBR Neutral';S.view_settings.exposure=.1
    S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';keep=set(bpy.data.objects)
    from PIL import Image
    for n in want:
        R.seed(7);f,kind,a=JOBS[n];t=time.time()
        if kind=='bg':
            H=10;Wd=H*a[0]/a[1];f(Wd,H);tilt={'room':22,'pond':8}.get(n[:-2],8);co.rotation_euler=(math.radians(90-tilt),0,0);bpy.context.view_layer.update()
            # מרכז התמונה = גובה H/2 במישור הקיר (y ייחוס)
            y0={'room':4.7}.get(n[:-2],0);d=co.matrix_world.to_3x3()@Vector((0,0,1));co.location=Vector((0,y0,H/2/ math.cos(math.radians(tilt)) if n[:-2]!='room' else H*.42+H*.08))+d*40
            cam.ortho_scale=max(Wd,H);S.render.film_transparent=False;S.cycles.samples=40;S.render.resolution_x,S.render.resolution_y=a;bgn.inputs[1].default_value=.8
        elif kind=='map':
            Wd,Hd=(10,20) if a[0]<a[1] else (22,11);f(Wd,Hd);co.rotation_euler=(math.radians(56),0,0);bpy.context.view_layer.update();co.location=Vector((0,Hd*.12,0))+co.matrix_world.to_3x3()@Vector((0,0,60));cam.ortho_scale=max(Wd,Hd)
            S.render.film_transparent=False;S.cycles.samples=32;S.render.resolution_x,S.render.resolution_y=a;bgn.inputs[1].default_value=.8
        elif kind=='vert':
            f(*a);co.rotation_euler=(math.radians(90),0,0);co.location=(0,-40,7);cam.ortho_scale=24;S.render.film_transparent=False;S.cycles.samples=32;S.render.resolution_x,S.render.resolution_y=1200,700;bgn.inputs[1].default_value=.8
        elif kind=='strip':
            f(*a);co.rotation_euler=(math.radians(82),0,0);bpy.context.view_layer.update();co.location=Vector((0,0,2))+co.matrix_world.to_3x3()@Vector((0,0,40));cam.ortho_scale=24
            S.render.film_transparent=True;S.cycles.samples=32;S.render.resolution_x,S.render.resolution_y=1440,300;bgn.inputs[1].default_value=.8
        else:
            f(*a);co.rotation_euler=(math.radians(66 if kind=='pl' else 82),0,0);bpy.context.view_layer.update();inv=co.matrix_world.to_3x3().inverted();dg=bpy.context.evaluated_depsgraph_get();q=[]
            for o in bpy.data.objects:
                if o in keep or o.type not in('MESH','CURVE'):continue
                ev=o.evaluated_get(dg);q+=[inv@(ev.matrix_world@Vector(c)) for c in ev.bound_box]
            xs=[v.x for v in q];ys=[v.y for v in q];cam.ortho_scale=max(max(xs)-min(xs),max(ys)-min(ys))*1.03
            co.location=co.matrix_world.to_3x3()@Vector(((min(xs)+max(xs))/2,(min(ys)+max(ys))/2,max(v.z for v in q)+9))
            S.render.film_transparent=True;S.cycles.samples=24;S.render.resolution_x=S.render.resolution_y=420 if kind=='pl' or n=='v_title' else 340;bgn.inputs[1].default_value=.8
        S.render.filepath=OUT+n+'.png';bpy.ops.render.render(write_still=True);print('B',n,round(time.time()-t,1),flush=True)
        for o in list(bpy.data.objects):
            if o not in keep:bpy.data.objects.remove(o,do_unlink=True)
