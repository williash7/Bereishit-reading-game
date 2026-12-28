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
JOBS={}
for n in('pond','orch','room','sky','savana'):
    JOBS[n+'-p']=(globals()['b_'+n],'bg',(800,920));JOBS[n+'-l']=(globals()['b_'+n],'bg',(1360,560))
for n,cs in(('fish',CO),('balloon',['FF6F7D','FFC93C','5AAEF5','67CB6A','A98BF2','FF9A4D']),('car',CO)):
    for i,c in enumerate(cs):JOBS[n+str(i)]=(globals()['b_'+n],'sp',(c,i))
for i in range(3):JOBS['fruit'+str(i)]=(b_fruit,'sp',('',i))
JOBS['carE']=(b_carE,'sp',('',0));JOBS['chest']=(b_chest,'sp',('',0));JOBS['lid']=(b_lid,'sp',('',0));JOBS['loco']=(lambda c,i:loco(E(rot=(0,0,0))),'sp',('',0))
for n in('plane','puff','lion'):JOBS[n]=(globals()['b_'+n],'sp',('',0))
JOBS['land']=(b_land,'strip',('',0))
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
        elif kind=='strip':
            f(*a);co.rotation_euler=(math.radians(82),0,0);bpy.context.view_layer.update();co.location=Vector((0,0,2))+co.matrix_world.to_3x3()@Vector((0,0,40));cam.ortho_scale=24
            S.render.film_transparent=True;S.cycles.samples=32;S.render.resolution_x,S.render.resolution_y=1440,300;bgn.inputs[1].default_value=.8
        else:
            f(*a);co.rotation_euler=(math.radians(82),0,0);bpy.context.view_layer.update();inv=co.matrix_world.to_3x3().inverted();dg=bpy.context.evaluated_depsgraph_get();q=[]
            for o in bpy.data.objects:
                if o in keep or o.type not in('MESH','CURVE'):continue
                ev=o.evaluated_get(dg);q+=[inv@(ev.matrix_world@Vector(c)) for c in ev.bound_box]
            xs=[v.x for v in q];ys=[v.y for v in q];cam.ortho_scale=max(max(xs)-min(xs),max(ys)-min(ys))*1.03
            co.location=co.matrix_world.to_3x3()@Vector(((min(xs)+max(xs))/2,(min(ys)+max(ys))/2,max(v.z for v in q)+9))
            S.render.film_transparent=True;S.cycles.samples=24;S.render.resolution_x=S.render.resolution_y=340;bgn.inputs[1].default_value=.8
        S.render.filepath=OUT+n+'.png';bpy.ops.render.render(write_still=True);print('B',n,round(time.time()-t,1),flush=True)
        for o in list(bpy.data.objects):
            if o not in keep:bpy.data.objects.remove(o,do_unlink=True)
