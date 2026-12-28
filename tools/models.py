exec(open('/home/claude/bl/kit.py').read())
# מודלי העיר: יחידות המשחק, חזית לכיוון -Y, ראשית הצירים בקרקע
WD='A9693A';WL='C98A55';CR='FFF4DF';YL='FFC93A';RD='FF6257';BL='4FA9F0';NV='3558A8';PK='FF8FB0';GR='5CBB4C';PU='9B7BEF';WIN='9FE3FF';WH='FFFFFF'
_t=tube
def tube(pts,r,c,p=None,cyc=False,**k):
    o=_t(pts,r,c,p,cyc);o.data.bevel_resolution=1 if r<.1 else 2;o.data.resolution_u=5;return o
_x=text
def text(*a,**k):
    o=_x(*a,**k);o.data.bevel_resolution=1;return o
_b=box
def box(*a,**k):
    o=_b(*a,**k)
    for m in o.modifiers:m.segments=1 if max(a[0],a[1],a[2])<.7 else 2
    return o
def poly(pts,d,c,p=None,bev=.12):
    cu=bpy.data.curves.new('p','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=d;cu.bevel_depth=bev;cu.bevel_resolution=2
    sp=cu.splines.new('POLY');sp.points.add(len(pts)-1);sp.use_cyclic_u=True
    for a,q in zip(sp.points,pts):a.co=(q[0],q[1],0,1)
    cu.materials.append(mat(c));o=bpy.data.objects.new('p',cu);o.rotation_euler.x=math.pi/2;return link(o,p)
def E(loc=(0,0,0),rz=0,s=1,p=None):
    e=empty('e',loc,p);e.rotation_euler.z=rz;e.scale=(s,s,s);return e
def door(p,x=0,y=0,h=2.6,c=WD,w=1.3):
    e=E((x,y,0),p=p);box(w+.5,.34,h+.3,WH,(0,.06,(h+.3)/2),e,bev=.13);box(w,.3,h,c,(0,-.06,h/2+.03),e,bev=.12)
    for z in(.32,.7):box(w*.62,.12,h*.26,WL,(0,-.21,h*z),e,bev=.06)
    ball(.1,YL,(w*.34,-.28,h*.48),e,seg=10);box(w+1,1,.2,'E9D7B4',(0,-.55,.1),e,bev=.08);box(w+.6,.62,.18,'F5E8CC',(0,-.35,.27),e,bev=.07)
    mz=box(.13,.1,.5,YL,(w*.5+.13,-.17,h*.66),e,bev=.04);mz.rotation_euler.y=-.22
def win(p,x,y,z,s=1,fl=True,rz=0):
    e=E((x,y,z),rz,p=p);box(1.15*s,.2,1.25*s,WH,(0,.03,0),e,bev=.09);box(.88*s,.2,.98*s,WIN,(0,-.03,0),e,bev=.04);box(.09,.26,1*s,WH,(0,-.03,0),e,bev=.03);box(.9*s,.26,.09,WH,(0,-.03,0),e,bev=.03)
    if fl:
        box(1.25*s,.36,.26,WL,(0,-.17,-.74*s),e,bev=.07)
        for i in range(5):q=(-.46+i*.23)*s;ball(.16,GR,(q,-.24,-.58*s),e,seg=8);ball(.12,[PK,YL,WH,'FF7A6B',PU][i],(q,-.32,-.47*s),e,seg=8)
def base(p,r,c='D9C49A'):
    cone(r,r*.96,.24,c,(0,0,.1),p,seg=30)
    for i in range(16):a=i*.3927;ball(.3,['CFC8BC','E2DCD0','BDB6AA'][i%3],(math.cos(a)*r,math.sin(a)*r,.12),p,(1,1,.62),seg=8)
    for i in range(6):
        a=.6+i*.42 if i<3 else math.pi-.6-(i-3)*.42;x,y=math.cos(a)*(r-.55),math.sin(a)*(r-.55);ball(.55,GR,(x,y,.45),p,(1,1,.85),seg=12);ball(.12,[PK,YL,WH][i%3],(x-.1,y-.48,.6),p,seg=8)
def ring(p,r,z,t,c,n=33):tube([(math.cos(a*2*math.pi/(n-1))*r,math.sin(a*2*math.pi/(n-1))*r,z) for a in range(n)],t,c,p)
def m_kipa(p):
    base(p,3.5);cone(2.75,2.6,2.7,CR,(0,0,1.5),p,seg=36);ball(2.95,NV,(0,0,2.75),p,(1,1,.66),seg=40);ring(p,2.9,2.82,.17,YL)
    for i in range(12):a=i*math.pi/6;tube([(math.cos(a)*2.96*math.cos(b),math.sin(a)*2.96*math.cos(b),2.75+1.96*math.sin(b)) for b in(.15,.5,.9,1.25,1.5)],.045,'5C80D6',p)
    ball(.24,YL,(0,0,4.75),p,seg=14);door(p,0,-2.62);win(p,-1.66,-2.12,1.75,.95,rz=-.62);win(p,1.66,-2.12,1.75,.95,rz=.62)
def m_chumash(p):
    base(p,3.7);box(5,3.7,3,'8ED1A8',(0,0,1.6),p,bev=.35)
    for q in(-1,1):
        for i,(c,h,t) in enumerate((('2F8F63',4.1,.2),('FFFDF2',3.95,.55))):o=box(3.05-i*.12,4.5-i*.3,t,c,(q*1.42,0,3.62+i*.42),p,bev=.08);o.rotation_euler.y=-q*.24
        for k in range(4):o=box(1.8,.14,.05,'B9CBDD',(q*1.45,1.1-k*.68,4.42),p,bev=.02);o.rotation_euler.y=-q*.24
    tube([(0,-2.25,3.6),(0,-2.35,2.9),(.12,-2.3,2.2)],.12,RD,p);door(p,0,-1.86);win(p,-1.65,-1.87,1.9);win(p,1.65,-1.87,1.9)
def m_sefer(p):
    base(p,3.8);box(4.3,3,4.3,'FFFAEE',(0,0,2.3),p,bev=.45);box(4.42,3.12,.75,NV,(0,0,3.75),p,bev=.2)
    for q in(-.9,0,.9):poly([(.32*math.sin(i*math.pi/6)*(1 if i%2 else .55),.32*math.cos(i*math.pi/6)*(1 if i%2 else .55)) for i in range(12)],.04,YL,p,bev=.03).location=(q*1.2,-1.6,3.75)
    for q in(-1,1):
        cone(.36,.36,5.6,WL,(q*2.55,0,2.8),p,seg=18);cone(.7,.7,.26,WD,(q*2.55,0,.75),p,seg=24);cone(.7,.7,.26,WD,(q*2.55,0,4.95),p,seg=24);ball(.52,YL,(q*2.55,0,6),p,seg=18);cone(.2,.05,.5,YL,(q*2.55,0,6.6),p,seg=12)
    cone(1.05,1.3,.95,YL,(0,0,4.9),p,seg=30);ring(p,1.32,5.4,.14,'FFE08A')
    for i in range(8):a=i*math.pi/4;ball(.21,['FF6B8A',BL,'7ED06A'][i%3],(math.cos(a)*1.32,math.sin(a)*1.32,5.62),p,seg=10)
    ball(.85,YL,(0,0,5.4),p,(1,1,.85),seg=20);ball(.2,'FFE9A8',(0,0,6.2),p,seg=10);door(p,0,-1.52);win(p,-1.45,-1.53,1.8,.85);win(p,1.45,-1.53,1.8,.85)
def m_tefilin(p):
    base(p,3.8);box(5.2,5,.42,'4B5166',(0,0,.5),p,bev=.14);box(4.4,4.2,3.2,'2E3345',(0,0,2.1),p,bev=.32);box(2.5,2.3,2,'2E3345',(0,0,4.5),p,bev=.26);box(4.55,4.35,.2,YL,(0,0,3.35),p,bev=.07)
    text('שׁ',1.7,'4B5166',(0,-1.18,4.55),p,depth=.05)
    tube([(-2.6,-.6,.5),(-3.5,-1.4,.34),(-3.4,-2.5,.34),(-2.3,-2.9,.34)],.17,'1F2331',p);tube([(2.6,-.6,.5),(3.5,-1.4,.34),(3.4,-2.5,.34),(2.3,-2.9,.34)],.17,'1F2331',p);door(p,0,-2.12);win(p,-1.5,-2.13,1.9,.9);win(p,1.5,-2.13,1.9,.9)
def m_etrog(p):
    base(p,3.4,'A7D98A');o=ball(2.75,'FFD02E',(0,0,2.9),p,(1,1,1.2),seg=44)
    for v in o.data.vertices:n=noise.noise(v.co*3.2)+.5*noise.noise(v.co*7);v.co*=1+.035*n
    cone(.45,.16,.8,'E0B020',(0,0,6.3),p,seg=16);cone(.2,.13,.4,'8A6A3A',(0,0,6.75),p,seg=10)
    for q,a in((1,.35),(-1,-.3)):o=ball(1,GR,(q*1,0,6.45),p,(1.15,.55,.14),seg=16);o.rotation_euler.y=-q*.38
    door(p,0,-2.62,2.5);win(p,-1.55,-2.12,3.2,.85,rz=-.5);win(p,1.55,-2.12,3.2,.85,rz=.5)
def lathe(p,prof,c,n=40):
    me=bpy.data.meshes.new('l');v=[];f=[]
    for r_,z in prof:v+=[(r_*math.cos(2*math.pi*i/n),r_*math.sin(2*math.pi*i/n),z) for i in range(n)]
    for j in range(len(prof)-1):f+=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
    me.from_pydata(v,[],f);me.materials.append(mat(c))
    for q in me.polygons:q.use_smooth=True
    return link(bpy.data.objects.new('l',me),p)
def m_gavia(p):
    base(p,3.4);S_='D5E0EC';lathe(p,[(0,.22),(2.2,.22),(2.3,.4),(2.1,.6),(1.75,.8),(1.65,1.2),(1.6,3),(1.35,3.2),(1.35,3.5),(1.9,3.9),(2.5,4.8),(2.72,5.9),(2.8,6.3),(2.65,6.35),(2.55,6),(0,5.95)],S_);cone(2.56,2.56,.1,'8E2A4E',(0,0,6),p,seg=36);ring(p,2.76,6.32,.11,YL);ring(p,1.42,3.35,.2,YL)
    for i in range(9):a=i*2*math.pi/9;ball(.27,'9A6BE8',(math.cos(a)*2.52,math.sin(a)*2.52,4.95),p,seg=10);ball(.22,'B58CF2',(math.cos(a+.14)*2.42,math.sin(a+.14)*2.42,4.6),p,seg=10);ball(.24,GR,(math.cos(a-.2)*2.6,math.sin(a-.2)*2.6,5.2),p,(1,1,.5),seg=8)
    door(p,0,-1.62,2.3,w=1.1)
def m_dvash(p):
    base(p,3.5);lathe(p,[(0,.2),(2.3,.2),(2.6,.5),(2.7,1.5),(2.65,3.2),(2.35,3.9),(2.2,4.1),(0,4.1)],'FFAE2B');cone(2.55,2.5,.7,'E8743B',(0,0,4.45),p,seg=36);ring(p,2.5,4.2,.12,'FFC98A')
    for a,l in((-2.3,1.1),(-1.95,.6),(-1.1,.9),(-.75,1.4),(.3,.8),(2.6,1.2)):x,y=math.cos(a)*2.62,math.sin(a)*2.62;tube([(x*.94,y*.94,4),(x*1.02,y*1.02,3.6),(x*1.04,y*1.04,3.9-l)],.24,'FFD45A',p);ball(.32,'FFD45A',(x*1.05,y*1.05,3.85-l),p,(1,1,1.25),seg=12)
    e=E((.9,.3,4.7),p=p);tube([(0,0,0),(.55,0,1),(1.1,0,2)],.15,WL,e)
    for i in range(4):ball(.52-.05*abs(i-1.5),WL,(-.05+i*.1,0,.15+i*.2),e,(1,1,.26),seg=16)
    door(p,0,-2.64);win(p,-1.7,-2.12,1.9,.9,rz=-.62);win(p,1.7,-2.12,1.9,.9,rz=.62)
    for x,y,z in((-3,-1.2,4.9),(2.8,-1.6,5.4)):ball(.26,YL,(x,y,z),p,(1.3,1,1),seg=12);ball(.17,'3A2A1E',(x+.05,y,z),p,(.5,1.6,1.6),seg=10);[ball(.2,WH,(x,y+q*.16,z+.27),p,(.8,1,.2),seg=8) for q in(-1,1)]
def m_raashan(p):
    base(p,3.5);cone(1.5,1.2,2.9,'FFD75E',(0,0,1.6),p,seg=26);cone(.42,.42,1,WD,(0,0,3.4),p,seg=14)
    box(5,3.4,3,'FF6F61',(.2,0,5.1),p,bev=.4);box(5.1,3.5,.4,YL,(.2,0,6.3),p,bev=.14);box(5.1,3.5,.4,YL,(.2,0,3.9),p,bev=.14)
    for i in range(3):box(.32,3.6,1.7,'FFF4DF',(-1.2+i*1.4,0,5.1),p,bev=.1)
    ball(.7,'8F7BF0',(-2.7,0,5.1),p,seg=18);door(p,0,-1.4,2.3,w=1.1)
def m_suka(p):
    base(p,3.9)
    for x in(-2.6,2.6):
        for y in(-2,2):cone(.2,.2,4.3,WD,(x,y,2.2),p,seg=12)
    for i in range(9):box(.58,.2,3.4,['F3CE93','E9BE7D'][i%2],(-2.35+i*.59,2,1.9),p,bev=.05)
    for q in(-1,1):
        for i in range(6):box(.2,.62,3.4,['F3CE93','E9BE7D'][i%2],(q*2.6,-1.6+i*.64,1.9),p,bev=.05)
    for i in range(10):o=cone(.13,.13,6,WL,(0,-2.2+i*.49,4.35),p,seg=8);o.rotation_euler.y=math.pi/2
    R2=random.Random(3)
    for i in range(46):o=ball(.62,[GR,'4AA545','7CCB5A'][i%3],(-2.8+R2.random()*5.6,-2.3+R2.random()*4.7,4.62+R2.random()*.2),p,(1.35,.36,.14),seg=8);o.rotation_euler.z=R2.random()*6;o.rotation_euler.x=R2.random()*.5
    for i in range(6):x=-2.1+i*.84;tube([(x,-1.9,4.3),(x,-1.9,3.75)],.025,WD,p);ball(.28,[RD,YL,'9A6BE8','FF9A3D'][i%4],(x,-1.9,3.55),p,seg=12)
    box(2.4,1.3,.2,WL,(0,.4,1.35),p,bev=.07);[cone(.11,.11,1.2,WD,(x,y,.7),p,seg=8) for x in(-1,1) for y in(0,.8)];cone(.16,.3,.5,'D5E0EC',(0,.4,1.7),p,seg=14);box(5.2,.2,.8,PK,(0,-2.1,4),p,bev=.08)
def m_shofar(p):
    base(p,3.9);pts=[(-2.9,0,1.1),(-1.7,0,1.2),(-.4,0,1.9),(.8,0,3.2),(1.9,0,4.9),(2.2,0,6.2)];rr=[.55,.7,.9,1.1,1.35,1.75]
    cu=bpy.data.curves.new('sh','CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=7;cu.use_fill_caps=False;s=cu.splines.new('NURBS');s.points.add(5)
    for a,b,r_ in zip(s.points,pts,rr):a.co=(*b,1);a.radius=r_
    s.order_u=4;s.use_endpoint_u=True;s.resolution_u=10;cu.materials.append(mat('E3B273'));o=link(bpy.data.objects.new('sh',cu),p);o.scale.y=.8
    cone(1.55,1.62,.12,'7A4A28',(2.2,0,6.05),p,seg=26).scale=(1,.8,1);ball(.6,'F6DDB0',(-2.95,0,1.1),p,(.5,1,1),seg=14)
    for i in range(3):o=cone(1.02+i*.12,1.02+i*.12,.16,'C58E4F',(-.1+i*.62,0,2.2+i*.85),p,seg=24);o.rotation_euler.y=.75-i*.12;o.scale.y=.8
    box(3.2,2.6,2.6,CR,(-1.5,-.2,1.4),p,bev=.4);poly([(-1.95,0),(1.95,0),(0,1.5)],1.4,RD,p,bev=.16).location=(-1.5,-.2,2.75);door(p,-1.5,-1.52,2.3,w=1.1)
def candle(p,x,y,z,h):
    cone(.85,.6,.3,YL,(x,y,z+.15),p,seg=24);cone(.2,.3,.5,YL,(x,y,z+.5),p,seg=16);cone(.55,.4,.3,YL,(x,y,z+.85),p,seg=22);cone(.33,.33,h,WH,(x,y,z+1+h/2),p,seg=20);ball(.4,'FFB02E',(x,y,z+1.55+h),p,(1,1,1.75),seg=16);ball(.22,'FFF6C2',(x,y-.28,z+1.42+h),p,(1,.6,1.6),seg=12)
def m_nerot(p):
    base(p,3.7);box(5,3.8,3.2,'FFE1EA',(0,0,1.75),p,bev=.38);box(5.4,4.2,.42,'FF9DB5',(0,0,3.45),p,bev=.16)
    for i in range(9):ball(.31,WH,(-2.5+i*.625,-2.08,3.3),p,(1,.6,1),seg=12)
    candle(p,-1.25,0,3.6,1.9);candle(p,1.25,0,3.6,1.9);door(p,0,-1.92,c='B06A8A');win(p,-1.7,-1.92,1.95);win(p,1.7,-1.92,1.95)
def m_tzitzit(p):
    base(p,3.9);box(5,3.8,3.8,'FFFDF6',(0,0,2.05),p,bev=.36);box(5.7,4.5,.3,WH,(0,0,4.1),p,bev=.13)
    for x in(-2.35,-1.95,1.95,2.35):box(.2,4.56,.34,'2E3345' if abs(x)>2 else '4B5166',(x,0,4.11),p,bev=.04)
    for x in(-1,1):
        for y in(-1,1):
            X,Y=x*2.72,y*2.12;ball(.17,'EAF1FA',(X,Y,3.9),p,seg=10)
            for k in range(5):cone(.13,.13,.16,'F6F9FD',(X,Y,3.7-k*.2),p,seg=10)
            for k in range(4):tube([(X,Y,2.8),(X+(k-1.5)*.12,Y,2.2),(X+(k-1.5)*.2,Y+.05,1.45)],.05,'FFFFFF' if k else 'BFD3EC',p)
    door(p,0,-1.92,c=NV);win(p,-1.6,-1.92,2.1);win(p,1.6,-1.92,2.1)
def m_chala(p):
    base(p,3.8)
    for i in range(6):
        x=-2.2+i*.88;s=1.62-.22*abs(i-2.5)
        for q in(-1,1):o=ball(s,'DE9147' if (i+q)%2 else 'EBAA5E',(x,q*.55,2.15),p,(.62,.78,1),seg=20);o.rotation_euler.y=q*.42
    R2=random.Random(5)
    for i in range(60):
        x=-2.3+R2.random()*4.6;y=-1.2+R2.random()*2.2;ball(.085,'FFF6DC',(x,y,3.72-.13*(x*.8)**2*.6-.16*y*y),p,(1.4,1,.7),seg=6)
    box(6.4,4.4,.3,WL,(0,0,.4),p,bev=.12);cone(.4,.5,1.2,'C9743F',(1.9,.9,4),p,seg=16);[ball(.36+.12*k,WH,(1.9+k*.35,.9,5+k*.62),p,seg=12) for k in range(3)];door(p,0,-1.78,2.3,w=1.15)
def m_mezuza(p):
    base(p,3.6)
    for q in(-1,1):box(1.25,1.4,5.6,CR,(q*2.35,0,2.8),p,bev=.22);box(1.6,1.75,.5,YL,(q*2.35,0,.4),p,bev=.14);ball(.62,YL,(q*2.35,0,6.6),p,seg=18)
    box(6.6,1.6,1,GR,(0,0,5.7),p,bev=.26);box(6.7,1.7,.24,YL,(0,0,5.15),p,bev=.08)
    e=E((2.35,-.86,3.1),p=p);e.rotation_euler.y=-.2;box(.7,.34,2.4,NV,(0,0,0),e,bev=.17);box(.78,.4,.28,YL,(0,0,1.02),e,bev=.09);box(.78,.4,.28,YL,(0,0,-1.02),e,bev=.09);text('שׁ',.75,YL,(0,-.19,.1),e,depth=.05)
    for i in range(7):ball(.42,GR,(-2.4+i*.8,-.7,6.05),p,seg=10);ball(.17,[PK,WH,YL][i%3],(-2.4+i*.8,-1.02,6.2),p,seg=8)
def tr(p,x,y,s,kind,fr=None):
    e=E((x,y,0),s=s,p=p);tube([(0,0,0),(.06,0,.8),(0,0,1.7)],.26,WD,e);[ball(.2,WD,(math.cos(a)*.26,math.sin(a)*.26,.08),e,(1.4,1,.6),seg=8) for a in(0,2,4)]
    if kind==0:
        for a in((0,0,2.9,1.3),(.85,.1,2.35,.92),(-.85,.05,2.4,.95),(.1,-.75,2.3,.85),(0,.75,2.4,.85),(.4,-.3,3.55,.75),(-.5,.1,3.45,.7)):ball(a[3],['5CBB4C','6CC95A','4DAE48'][int(a[3]*100)%3],a[:3],e,seg=16)
        if fr:
            for i in range(12):a=i*2.4;z=2+.17*(i%9);r_=1.55-.32*abs(z-2.6);ball(.2,fr,(math.cos(a)*r_,math.sin(a)*r_,z),e,seg=10)
    else:
        for i,q in enumerate((1.55,1.25,.95,.6)):cone(q,.08,1.35,['3F9E55','4FB062','5BBE6E','6FCB80'][i],(0,0,1.75+i*.72),e,seg=20)
def m_garden(p):
    for x,y in((-1.9,-1.5),(1.9,-1.4),(-1.9,1.6),(1.9,1.7)):tr(p,x,y,.72,0,'FFD02E')
    for q in(-1,1):
        for i in range(9):box(.2,.14,.95,WH,(-2.8+i*.7,q*3,.5),p,bev=.06)
        box(5.9,.1,.14,WH,(0,q*3,.62),p,bev=.03)
def m_kupa(p):
    base(p,3.4);box(4.3,3.4,3.9,'3F9BE8',(0,0,2.2),p,bev=.35);box(4.75,3.85,.55,YL,(0,0,4.3),p,bev=.2);box(4.75,3.85,.4,YL,(0,0,.42),p,bev=.14);box(1.9,.7,.2,NV,(0,0,4.6),p,bev=.06)
    tube([(-1.5,0,4.6),(-1.4,0,5.7),(1.4,0,5.7),(1.5,0,4.6)],.17,YL,p)
    for x,z,r in((-.5,5.1,-.3),(.35,5.35,.25)):o=cone(.55,.55,.14,YL,(x,-.1,z),p,seg=28);o.rotation_euler=(math.pi/2,0,r)
    door(p,0,-1.72);win(p,-1.5,-1.78,2.3,.72);win(p,1.5,-1.78,2.3,.72)
    for q in(-1,1):ball(.34,'FF6F86',(q*.27,-1.72,3.72),p,(1,.45,1),seg=14)
    ball(.4,'FF6F86',(0,-1.72,3.45),p,(1,.4,1),seg=14)
def m_lulav(p):
    base(p,3.5);cone(1.9,2.35,2.9,'D9A35A',(0,0,1.6),p,seg=32)
    for z in(.6,1.4,2.2,2.95):ring(p,1.98+.155*z,z,.1,'B9783A')
    door(p,0,-2.05,2.3,w=1.1)
    for k,(x,y,h) in enumerate(((0,.1,8.3),(-.28,.2,7.7),(.28,.2,7.7),(-.5,.1,7.0),(.5,.1,7.0))):tube([(x*.8,y,2.8),(x,y,5),(x*1.25,y,h)],.24-.02*k,['7CB342','8BC34A','6FA83A','9CCC65','7CB342'][k],p)
    for q in(-1,1):
        for j in range(8):z=3.3+j*.36;a=j*1.9;ball(.3,'2F8F4E' if q<0 else '9CCB6B',(q*(1.15+.05*j)+math.cos(a)*.26,.1+math.sin(a)*.26,z),p,(.75,.75,1.15) if q<0 else (.45,.45,1.5),seg=8)
    ball(.85,'FFD93B',(1.35,-1.35,3.55),p,(.9,.9,1.12),seg=20);ball(.2,'FFD93B',(1.35,-1.35,4.52),p,seg=10);tube([(1.35,-1.35,2.6),(1.35,-1.35,2.8)],.1,'8A5A33',p)
    ring(p,.95,3.6,.12,'E9C46A');ring(p,.95,5.2,.1,'E9C46A')
def m_tree(p):tr(p,0,0,1,0)
def m_fruit(p):tr(p,0,0,1,0,RD)
def m_pine(p):tr(p,0,0,1,1)
def m_mikdash(p):
    box(20,13,1,'EBDDBD',(0,0,.5),p,bev=.16);box(18,11.4,.6,'F6ECD6',(0,0,1.2),p,bev=.12)
    for i in range(3):box(8-i*.8,1,.34,'FFF7E8',(0,-6.9+i*.55,.2+i*.33),p,bev=.07)
    box(12,8,6.2,'FFF9EC',(0,1,4.5),p,bev=.22);box(13,9,.9,YL,(0,1,7.8),p,bev=.24);box(12.4,8.4,.4,'FFE9B0',(0,1,7.2),p,bev=.1);ball(3.2,YL,(0,1,8.1),p,(1,1,.8),seg=40);ball(.5,'FFE9A8',(0,1,10.9),p,seg=16)
    for i in range(10):a=i*math.pi/5;tube([(math.cos(a)*3.2*math.cos(b),1+math.sin(a)*3.2*math.cos(b),8.1+2.56*math.sin(b)) for b in(.1,.5,.9,1.3)],.07,'E9A91F',p)
    for x in(-5.2,-3.1,3.1,5.2):cone(.62,.52,5.2,WH,(x,-4.3,4.1),p,seg=20);box(1.5,1.5,.5,YL,(x,-4.3,6.9),p,bev=.13);cone(.78,.78,.35,YL,(x,-4.3,1.65),p,seg=20)
    box(13.4,2,.9,'FFF9EC',(0,-4.3,7.6),p,bev=.18);box(13.6,2.2,.28,YL,(0,-4.3,8.1),p,bev=.09);box(3.6,.4,4.8,YL,(0,-3.05,3.9),p,bev=.16)
    box(6.4,.3,1.5,'2F4A8A',(0,-5.38,7.72),p,bev=.14);text('בית כנסת',1.55,'FFE9A8',(0,-5.55,7.72),p,depth=.05,bevel=.02)
    for q in(-1,1):
        box(1.5,.3,4.4,WL,(q*.8,-3.25,3.7),p,bev=.1);[box(1,.2,1.1,'E0A566',(q*.8,-3.42,2.5+k*1.35),p,bev=.07) for k in range(3)];ball(.13,YL,(q*.2,-3.55,3.7),p,seg=8)
        box(2.9,2.9,8.4,'FFF9EC',(q*7.8,-3,4.7),p,bev=.2);box(3.3,3.3,.5,YL,(q*7.8,-3,9),p,bev=.14);cone(2.3,.05,2.6,YL,(q*7.8,-3,10.5),p,seg=4).rotation_euler.z=math.pi/4;ball(.3,'FFE9A8',(q*7.8,-3,11.9),p,seg=10)
        for z in(3.4,6.4):box(1.1,.2,1.7,YL,(q*7.8,-4.47,z),p,bev=.08);box(.8,.22,1.4,WIN,(q*7.8,-4.52,z),p,bev=.05)
def m_stall(p):
    box(5.4,2.4,1.6,'E79A5C',(0,0,.8),p,bev=.2);box(5.7,2.7,.22,WL,(0,0,1.65),p,bev=.08);[box(.14,2.46,1.3,'D5854A',(-2+i,0,.8),p,bev=.04) for i in range(5)]
    for x in(-2.5,2.5):
        for y in(-1,1):cone(.14,.14,3.9,WD,(x,y,1.95),p,seg=10)
    for i in range(8):
        c=[RD,WH][i%2];o=box(.74,3.7,.18,c,(-2.6+i*.743,-.1,4),p,bev=.05);o.rotation_euler.x=.24;ball(.37,c,(-2.6+i*.743,-1.93,3.52),p,(1,.32,1),seg=12)
    R2=random.Random(2)
    for k,(x,c) in enumerate(((-1.85,RD),(-.62,YL),(.62,'9A6BE8'),(1.85,'FF9A3D'))):
        cone(.42,.58,.42,WL,(x,-.4,1.95),p,seg=16)
        for i in range(7):a=i*1.05;ball(.21,c,(x+(math.cos(a)*.3 if i<6 else 0),-.4+(math.sin(a)*.3 if i<6 else 0),2.2+(.16 if i==6 else 0)),p,seg=10)
def m_fountain(p):
    lathe(p,[(0,.0),(2.9,.0),(3,.2),(2.85,.45),(2.8,.8),(2.95,.95),(2.7,1),(2.55,.9),(2.5,.7),(0,.68)],'FFF1D6');lathe(p,[(.75,.6),(.5,.9),(.36,1.4),(.42,1.9),(1.2,2.2),(1.35,2.45),(1.2,2.5),(1.05,2.38),(0,2.34)],'FFF1D6');[ball(.24,YL,(math.cos(i*math.pi/4)*2.88,math.sin(i*math.pi/4)*2.88,1),p,seg=10) for i in range(8)];ball(.32,YL,(0,0,2.65),p,seg=14)
def m_lamp(p):
    cone(.32,.2,.4,NV,(0,0,.2),p,seg=16);cone(.1,.08,3.3,NV,(0,0,1.9),p,seg=12);ball(.17,YL,(0,0,2.4),p,seg=10);cone(.2,.42,.3,NV,(0,0,3.55),p,seg=16);ball(.42,'FFE99A',(0,0,3.95),p,seg=18);cone(.46,.08,.34,NV,(0,0,4.4),p,seg=16)
def wh(p,x,y,r=.62):
    for rr,w,c in((r,.26,'3A4560'),(r*.62,.32,YL),(r*.25,.38,RD)):o=cone(rr,rr,w,c,(x,y,r),p,seg=22);o.rotation_euler.x=math.pi/2
def m_loco(p): # חזית לכיוון +X כמו במשחק
    box(5,2.5,.5,'3A4560',(0,0,1.05),p,bev=.15);o=cone(1.12,1.12,2.9,BL,(.85,0,2.35),p,seg=32);o.rotation_euler.y=math.pi/2;ball(1.12,'7CC4F7',(2.25,0,2.35),p,(.42,1,1),seg=26)
    for x in(-.2,.8,1.8):o=cone(1.17,1.17,.16,YL,(x,0,2.35),p,seg=32);o.rotation_euler.y=math.pi/2
    box(2,2.7,3,'FF7484',(-1.5,0,2.75),p,bev=.32);box(2.5,3.1,.34,YL,(-1.5,0,4.4),p,bev=.15)
    for q in(-1,1):box(1.2,.16,1.1,WH,(-1.5,q*1.36,3.3),p,bev=.07);box(.95,.18,.86,WIN,(-1.5,q*1.38,3.3),p,bev=.04)
    cone(.3,.38,1.2,'3A4560',(1.55,0,3.85),p,seg=18);cone(.58,.4,.46,YL,(1.55,0,4.55),p,seg=20);ball(.4,YL,(.35,0,3.5),p,seg=16);ball(.34,'FFF3B0',(2.75,0,2.45),p,seg=14)
    for q in(-1,1):ball(.4,WH,(2.35,q*.45,3),p,(.6,1,1.1),seg=14);ball(.2,'14213D',(2.62,q*.45,3),p,(.5,1,1.1),seg=10)
    [wh(p,x,q*1.3) for x in(-1.6,0,1.6) for q in(-1,1)]
def wag(c,d):
    def f(p):
        box(4.6,2.5,.4,'3A4560',(0,0,.98),p,bev=.13);box(4.5,2.5,1.7,c,(0,0,1.95),p,bev=.3);box(4.75,2.75,.26,'FFF7E6',(0,0,2.85),p,bev=.1)
        for q in(-1,1):box(3.9,.14,1.1,d,(0,q*1.24,1.95),p,bev=.06)
        o=cone(.12,.12,1.2,'3A4560',(2.7,0,.95),p,seg=8);o.rotation_euler.y=math.pi/2;[wh(p,x,q*1.3) for x in(-1.45,1.45) for q in(-1,1)]
    return f
m_wagon1=wag('FFC93A','FFDE85');m_wagon2=wag('FF9DB5','FFC1D0');m_wagon3=wag('7ED08C','AEE5B7');m_wagon4=wag('FF9A4D','FFC08F')
def m_station(p):
    box(13,5,.8,'EBDDBD',(0,0,.4),p,bev=.14);[box(1.25,5.1,.16,['F6C945','FFE08A'][i%2],(-5.8+i*1.29,0,.86),p,bev=.04) for i in range(10)]
    for x in(-5.2,5.2):cone(.24,.2,6.6,NV,(x,1.4,3.5),p,seg=14);ball(.34,YL,(x,1.4,6.9),p,seg=14);tube([(x,1.4,5.6),(x*.93,1.4,6.2),(x*.82,1.4,6.4)],.09,YL,p)
    for x in(-2.8,2.8):
        box(3.2,1,.22,WL,(x,-.6,1.65),p,bev=.08);o=box(3.2,.2,.95,WL,(x,-.12,2.25),p,bev=.08);o.rotation_euler.x=-.15;[box(.22,.85,.8,NV,(x+q*1.2,-.6,1.25),p,bev=.06) for q in(-1,1)]
SK='FFD9B8';HB='6B4226'
def face(p,z,s=1):
    for q in(-1,1):
        ball(.215*s,WH,(q*.27*s,-.66*s,z+.05*s),p,(1,.55,1.18),seg=16);ball(.135*s,'4A7BD0' if s>.99 else '6B4226',(q*.255*s,-.755*s,z+.04*s),p,(1,.45,1.15),seg=14);ball(.085*s,'16203A',(q*.25*s,-.795*s,z+.04*s),p,(1,.45,1.15),seg=12);ball(.04*s,WH,(q*.25*s+.05*s,-.835*s,z+.11*s),p,seg=8)
        tube([(q*.4*s,-.7*s,z+.35*s),(q*.28*s,-.77*s,z+.42*s),(q*.14*s,-.78*s,z+.385*s)],.032*s,HB,p);ball(.14*s,'FF9FA8',(q*.5*s,-.6*s,z-.2*s),p,(1,.4,.75),seg=12);ball(.16*s,SK,(q*.8*s,-.02,z-.02),p,(.55,.9,1.15),seg=12)
    ball(.085*s,'FFC49E',(0,-.83*s,z-.1*s),p,seg=10);tube([(-.2*s,-.75*s,z-.22*s),(-.1*s,-.79*s,z-.32*s),(.1*s,-.79*s,z-.32*s),(.2*s,-.75*s,z-.22*s)],.036*s,'A33B3B',p)
def boyb(c,v):
    def f(p):
        z=2.62;ball(.82,SK,(0,0,z),p,(1,.97,.98),seg=30);ball(.86,HB,(0,.12,z+.12),p,(1,.98,.98),seg=26)
        for i in range(6):a=-.75+i*.3;ball(.2,HB,(math.sin(a)*.62,-math.cos(a)*.56,z+.6),p,(1.1,.8,.7),seg=10)
        ball(.7,NV,(0,.1,z+.62),p,(1,1,.6),seg=26);ring_=[(math.cos(i*math.pi/10)*.69,.1+math.sin(i*math.pi/10)*.69,z+.64) for i in range(21)];tube(ring_,.045,YL,p);ball(.07,YL,(0,.1,z+1.04),p,seg=8)
        face(p,z)
        for q in(-1,1):tube([(q*.77,-.22,z-.02),(q*.84,-.28,z-.3),(q*.76,-.28,z-.5),(q*.82,-.26,z-.68)],.085,HB,p)
        cone(.62,.44,1.2,c,(0,0,1.42),p,seg=24);ball(.46,c,(0,0,1.94),p,(1.15,.95,.55),seg=18);cone(.635,.62,.3,'39456B',(0,0,.92),p,seg=24)
        poly([(-.2,.0),(.2,0),(0,-.24)],.03,WH,p,bev=.03).location=(0,-.44,2.02)
        for i in range(3):ball(.055,WH,(0,-.5-.05*i,1.75-i*.27),p,seg=8)
        for x in(-.52,.52):
            for y in(-.3,.3):
                for k in range(3):tube([(x+(k-1)*.05,y,1),(x+(k-1)*.09,y,.7),(x+(k-1)*.12,y,.42)],.022,WH,p)
    return f
def girlb(c,v):
    def f(p):
        z=2.62;ball(.82,SK,(0,0,z),p,(1,.97,.98),seg=30);ball(.9,HB,(0,.14,z+.1),p,(1,.97,1),seg=26)
        for i in range(7):a=-.9+i*.3;ball(.24,HB,(math.sin(a)*.66,-math.cos(a)*.55,z+.55),p,(1.1,.7,.8),seg=10)
        face(p,z)
        for q in(-1,1):
            for k in range(4):ball(.24-.03*k,HB,(q*(.88+.03*k),.1,z-.28-k*.3),p,(1,1,.95),seg=12)
            ball(.13,c,(q*.97,.05,z-1.36),p,seg=10)
            o=ball(.24,c,(q*.24,-.3,z+.9),p,(1,.5,.72),seg=12);o.rotation_euler.y=q*.35
        ball(.11,YL,(0,-.36,z+.88),p,seg=10);cone(1.08,.42,1.75,c,(0,0,1.18),p,seg=30);ball(.45,c,(0,0,1.95),p,(1.1,.95,.5),seg=18)
        tube([(math.cos(i*math.pi/12)*1.07,math.sin(i*math.pi/12)*1.07,.36) for i in range(25)],.075,WH,p);tube([(math.cos(i*math.pi/12)*.68,math.sin(i*math.pi/12)*.68,1.42) for i in range(25)],.065,v,p)
        for q in(-1,1):o=ball(.2,WH,(q*.17,-.36,2.06),p,(1,.4,.6),seg=12)
        for i in range(8):a=i*math.pi/4+.2;ball(.09,WH,(math.cos(a)*.93,math.sin(a)*.93,.75),p,seg=8)
    return f
def arm(c):
    def f(p):tube([(0,0,0),(0,-.03,-.4),(0,-.05,-.82)],.16,c,p);cone(.185,.185,.12,WH,(0,-.05,-.82),p,seg=14);ball(.17,SK,(0,-.06,-1),p,seg=14);ball(.18,c,(0,0,0),p,seg=14)
    return f
def leg(c,sh):
    def f(p):tube([(0,0,.05),(0,0,-.45),(0,0,-.85)],.18,c,p);o=ball(.27,sh,(0,-.12,-.93),p,(.85,1.4,.62),seg=16);box(.42,.7,.1,WH,(0,-.1,-1.03),p,bev=.04)
    return f
BC={'1':BL,'2':'3DB87A','3':'FF9A4D'};GC={'1':'FF7FA6','2':PU}
for k,c in BC.items():globals()['m_boy'+k]=boyb(c,0);globals()['m_boyarm'+k]=arm(c)
for k,c in GC.items():globals()['m_girl'+k]=girlb(c,YL);globals()['m_girlarm'+k]=arm(c)
m_boyleg=leg('39456B','2B3350');m_girlleg=leg('FFFFFF','C9486B')
def m_sheep(p):
    for i in range(34):
        z=1-2*(i+.5)/34;a=i*2.4;r_=math.sqrt(1-z*z);ball(.36,['FFFFFF','FBF6EC'][i%2],(math.cos(a)*r_*.62,math.sin(a)*r_*.85+.05,1.12+z*.55),p,seg=12)
    ball(.4,'F6DCC2',(0,-1.02,1.42),p,(.88,.95,1.05),seg=18);ball(.3,WH,(0,-.9,1.78),p,(1.1,.9,.7),seg=12);ball(.2,WH,(.18,-.98,1.76),p,seg=10)
    for q in(-1,1):ball(.17,'F6DCC2',(q*.45,-.92,1.5),p,(1.3,.6,.55),seg=10);ball(.075,'16203A',(q*.16,-1.38,1.5),p,(1,.6,1.2),seg=10);ball(.025,WH,(q*.16+.03,-1.43,1.54),p,seg=6);ball(.08,'FFA9B4',(q*.24,-1.34,1.34),p,(1,.5,.7),seg=8)
    tube([(-.09,-1.4,1.27),(0,-1.42,1.22),(.09,-1.4,1.27)],.022,'A35B5B',p);ball(.06,'E9A7A0',(0,-1.42,1.36),p,(1.2,.6,.8),seg=8)
    for x in(-.33,.33):
        for y in(-.45,.5):cone(.11,.12,.62,'F6DCC2',(x,y,.34),p,seg=12);ball(.13,'5A4A42',(x,y-.02,.08),p,(1,1.1,.7),seg=10)
    ball(.2,WH,(0,.95,1.2),p,seg=10)
# --- בתי האותיות: ה ו ז ט י ס ע פ ק ---
def flat(o,**k):
    for a,b in k.items():setattr(o,a,b)
    return o
def bunch(p,x,y,z,s=1,c=('8E5BE0','A97BF0','7A48CC')):
    for k,(n,q) in enumerate(((4,0),(4,.36),(3,.72),(2,1.05),(1,1.35))):
        for i in range(n):a=i*6.283/n+k*.6;r_=.3*(n>1)*(1.25-.18*k);ball(.27*s,c[(i+k)%3],(x+math.cos(a)*r_*s,y+math.sin(a)*r_*s,z-q*.8*s),p,seg=10)
    for q in(-1,1):ball(.42*s,GR,(x+q*.35*s,y,z+.3*s),p,(1.2,.7,.3),seg=10)
    tube([(x,y,z+.1*s),(x,y,z+.7*s)],.07*s,WD,p)
def m_havdala(p):
    base(p,3.8);box(5,3.8,3,'D9C8FA',(0,0,1.7),p,bev=.38);box(5.4,4.2,.42,'9B7BEF',(0,0,3.3),p,bev=.16)
    for k,c in enumerate((WH,'6FA8FF','FFD75E')):tube([(math.cos(k*2.094+i*.62)*.3,math.sin(k*2.094+i*.62)*.3,3.5+i*.27) for i in range(14)],.27,c,p)
    cone(.95,.7,.35,YL,(0,0,3.62),p,seg=24);ball(.5,'FFB02E',(0,0,7.65),p,(1,1,1.7),seg=16);ball(.27,'FFF6C2',(0,-.34,7.45),p,(1,.6,1.6),seg=12)
    e=E((-1.75,-.3,3.5),p=p);S_='D5E0EC';cone(.55,.4,.2,S_,(0,0,.1),e,seg=18);cone(.14,.14,.6,S_,(0,0,.45),e,seg=10);box(.85,.85,.8,S_,(0,0,1.1),e,bev=.1);box(.45,.9,.4,NV,(0,0,1.1),e,bev=.08);cone(.62,.04,.8,YL,(0,0,1.9),e,seg=4);ball(.1,YL,(0,0,2.35),e,seg=8)
    [flat(cone(.03,.03,.3,YL,(x,y,1.6),e,seg=6)) for x in(-.38,.38) for y in(-.38,.38)]
    e=E((1.75,-.3,3.5),p=p);lathe(e,[(0,0),(.5,0),(.5,.1),(.14,.25),(.12,.7),(.45,.95),(.6,1.6),(.52,1.62),(0,1.5)],S_,22);cone(.52,.52,.05,'8E2A4E',(0,0,1.56),e,seg=20)
    door(p,0,-1.92,c='7D5BD0');win(p,-1.7,-1.92,1.9);win(p,1.7,-1.92,1.9)
def heart(s,n=60):
    from shapely.geometry import Polygon
    q=[(s*math.sin(i*6.2832/n)**3,s*(13*math.cos(i*6.2832/n)-5*math.cos(i*12.5664/n)-2*math.cos(i*18.85/n)-math.cos(i*25.133/n))/16) for i in range(n)]
    g=Polygon(q).buffer(-.16*s).buffer(.3*s).buffer(-.14*s).simplify(.012*s);return list(g.exterior.coords)[:-1]
def m_lev(p):
    base(p,3.6,'F6C9D6');poly(heart(3.05),1.0,'FF5D7D',p,bev=.45).location=(0,0,3.75);poly(heart(2.5),.12,'FF8FA6',p,bev=.1).location=(0,-1.42,3.85)
    box(4.4,2.6,1.1,'FF5D7D',(0,0,.75),p,bev=.4)
    text('וְאָהַבְתָּ',1.25,WH,(0,-1.62,4.75),p,depth=.05,bevel=0);door(p,0,-1.5,2.4,c='B83A5A',w=1.15)
    for x,y,z,s in((-3,.2,6.2,.42),(3.05,-.2,6.7,.34),(2.9,.1,1.9,.3)):poly(heart(s),.08,['FF9DB5',YL,'FF9DB5'][int(s*10)%3],p,bev=.08).location=(x,y,z)
def m_zayit(p):
    base(p,3.7,'C9D7A0');lathe(p,[(0,.2),(1.5,.2),(2.1,.7),(2.55,1.8),(2.6,3),(2.2,4.1),(1.3,4.8),(1.05,5.2),(1.1,5.7),(1.4,5.95),(1.3,6.1),(.95,6),(0,5.9)],'D98F55')
    ring(p,2.62,2.95,.12,'F0C08A');ring(p,2.3,3.95,.1,'F0C08A');cone(.92,.92,.08,'B9C23A',(0,0,5.98),p,seg=26)
    for q in(-1,1):tube([(q*1.15,0,5.3),(q*2.1,0,5.5),(q*2.5,0,4.6),(q*2.2,0,3.9)],.2,'C67B42',p)
    tube([(.9,-.7,6.05),(1.35,-1.05,5.8),(1.6,-1.35,4.9),(1.7,-1.55,4.2)],.17,'D5C93C',p);flat(ball(.26,'D5C93C',(1.72,-1.6,3.85),p,(1,1,1.4),seg=12))
    e=E((-2.75,-1.7,0),p=p);cone(1.15,1.2,.5,'CFC8BC',(0,0,.35),e,seg=26);cone(.95,.95,.06,'8E9A3A',(0,0,.62),e,seg=22);o=cone(.62,.62,.34,'E2DCD0',(.35,0,1.2),e,seg=22);o.rotation_euler.y=math.pi/2;tube([(-.5,0,1.2),(1.35,0,1.2)],.08,WD,e)
    for i in range(6):a=i*1.05;ball(.15,['5E7A2C','3E5426'][i%2],(math.cos(a)*.65-.1,math.sin(a)*.65,.72),e,seg=8)
    for q,x in((-1,-1.3),(1,1.0)):
        tube([(x,-2.35,3.3),(x+q*.6,-2.45,3.75),(x+q*1.1,-2.2,3.6)],.06,WD,p)
        for i in range(5):o=ball(.3,['8FB06A','A9C585'][i%2],(x+q*i*.27,-2.5+.04*i,3.3+.12*i+.2*(i%2)),p,(1.5,.4,.45),seg=8);o.rotation_euler.y=-q*.6
        for i in range(2):ball(.2,'4C6428',(x+q*(.2+i*.45),-2.62,3.2+.16*i),p,(1,1,1.2),seg=10)
    door(p,0,-2.38,2.4,w=1.1)
def cylY(r,l,c,loc,p,seg=36,**k):o=cone(r,r,l,c,loc,p,seg=seg,**k);o.rotation_euler.x=math.pi/2;return o
def m_talit(p):
    base(p,3.9);box(5,3.9,2.4,'FFFDF6',(0,0,1.4),p,bev=.2);cylY(2.62,3.9,'FFFDF6',(0,0,2.5),p,seg=44)
    for y in(-1.6,-1.25,-.9,.9,1.25,1.6):w=.2 if abs(y)!=1.25 else .26;cylY(2.68,w,'2E3345',(0,y,2.5),p,seg=44);[box(.12,w,2.2,'2E3345',(q*2.52,y,1.5),p,bev=.02) for q in(-1,1)]
    cylY(2.8,1.1,WH,(0,0,2.52),p,seg=44);cylY(2.86,.7,'E3CE8A',(0,0,2.54),p,seg=44)
    for x in(-1,1):
        for y in(-1,1):
            X,Y=x*2.72,y*1.75;ball(.16,'EAF1FA',(X,Y,1.55),p,seg=10);[cone(.12,.12,.13,'F6F9FD',(X,Y,1.4-k*.15),p,seg=8) for k in range(4)]
            for k in range(4):tube([(X,Y,.85),(X+(k-1.5)*.12,Y,.5),(X+(k-1.5)*.2,Y+.05,.2)],.045,'FFFFFF',p)
    door(p,0,-1.97,c=NV);win(p,-1.55,-1.97,2,.85);win(p,1.55,-1.97,2,.85)
def m_yayin(p):
    base(p,3.8,'E3C9A0');cylY(2.35,3.9,'B9743C',(0,.1,2.75),p,seg=40);cylY(2.48,1.8,'C4803F',(0,.1,2.75),p,seg=40)
    for y in(-1.55,-.8,1,1.75):cylY(2.54 if abs(y)<1.2 else 2.44,.2,'5B6478',(0,y,2.75),p,seg=40)
    cylY(2.1,.1,'D9A062',(0,-1.86,2.75),p,seg=36)
    for x in(-2,2):box(.9,3.6,1,WD,(x,.1,.6),p,bev=.16)
    for x in(-1.35,-.9,.9,1.35):box(.05,.06,3,'A9693A',(x,-1.93,2.9),p,bev=0)
    bunch(p,-.95,-.3,6.3,1.15);bunch(p,.95,-.1,6.4,1.15,('6E3FB8','8E5BE0','5A2F9E'));[ball(.55,[GR,'4AA545'][i%2],(-1.8+i*.72,.2,5.3+.3*math.sin(i*.7)),p,(1.2,1,.5),seg=10) for i in range(6)]
    e=E((2.75,-1.5,.1),p=p);lathe(e,[(0,0),(.55,0),(.62,.15),(.62,1.5),(.5,1.85),(.22,2.15),(.2,2.75),(.26,2.8),(.26,2.95),(0,2.95)],'2F6B46',20);cone(.64,.64,.8,'FFF4DF',(0,0,.85),e,seg=20);bunch(e,0,-.62,1.12,.3);cone(.24,.24,.3,'8E2A4E',(0,0,2.95),e,seg=12)
    door(p,0,-1.92,2.4,w=1.15)
def m_sidur(p):
    base(p,3.6);box(4.5,2.5,.4,'7A2E4A',(0,0,.42),p,bev=.1);box(4.3,2.0,5.9,'FFF8E6',(.1,.0,3.5),p,bev=.12)
    for y in(-1.12,1.12):box(4.8,.34,6.5,'A8385F',(0,y,3.5),p,bev=.14)
    box(.5,2.5,6.5,'A8385F',(-2.3,0,3.5),p,bev=.2)
    for i in range(7):box(.06,1.9,5.8,'E5D9BC',(2.24,-.02,3.5),p,bev=0) if i==0 else box(.04,.05,5.7,'D9CBA8',(2.29,-.8+i*.24,3.5),p,bev=0)
    for z in(1.0,2.3,4.7,6):box(.62,2.6,.16,YL,(-2.32,0,z),p,bev=.05)
    for x,z,w,h in((0,6.35,4,.12),(0,3.35,4,.12),(-1.95,4.85,.12,3),(1.95,4.85,.12,3)):box(w,.1,h,YL,(x,-1.3,z),p,bev=.03)
    text('סִדּוּר',1.6,YL,(0,-1.33,4.9),p,depth=.05,bevel=0);tube([(.9,.2,6.5),(1,-.3,6.9),(1.05,-1.35,6.6),(1.1,-1.45,5.9)],.09,'5CBB4C',p)
    door(p,0,-1.32,2.35,w=1.1)
def m_arava(p):
    base(p,3.9,'A7D98A');tube([(0,.3,0),(.15,.3,1.6),(-.05,.2,3.2),(0,.2,4.4)],1.25,'9A6A40',p);[ball(.8,'8A5C36',(math.cos(a)*1.25,.3+math.sin(a)*1.15,.3),p,(1.3,1,.6),seg=12) for a in(0,1.1,2,3.14,4,5.4)]
    for a in(.2,1.4,2.6,3.8,5):tube([(0,.2,3.6),(math.cos(a)*1,.2+math.sin(a)*1,4.9),(math.cos(a)*1.7,.2+math.sin(a)*1.7,5.3)],.28,'9A6A40',p)
    for a in((0,.2,5.9,1.9),(1.5,.1,5.4,1.3),(-1.5,.1,5.4,1.3),(0,-1.2,5.4,1.2),(0,1.5,5.4,1.3)):ball(a[3],['7CC45A','8FD06C'][int(a[3]*10)%2],a[:3],p,(1,1,.72),seg=18)
    R2=random.Random(8)
    for i in range(30):
        a=i*6.283/30;r_=2.65+.35*(i%2);x,y=math.cos(a)*r_,.1+math.sin(a)*r_*.95;b=2.9 if abs(math.cos(a))<.42 and y<0 else 1.0+R2.random()*1.1
        tube([(x*.72,y*.72,5.6),(x*1.0,y,5.2),(x*1.08,y*1.06,(5.2+b)/2),(x*1.05,y*1.05,b)],.055,'5DA845',p)
        for j in range(int((5-b)/.42)):o=ball(.26,['7CC45A','A2DB7C','63B24A'][(i+j)%3],(x*1.07+(.13 if j%2 else -.13),y*1.06,4.9-j*.42),p,(.34,.3,1.05),seg=6)
    door(p,0,-1.05,2.4,w=1.1);tube([(-3.4,-2.6,.16),(-1.8,-3.1,.16),(1.6,-3.2,.16),(3.4,-2.6,.16)],.34,'5CC9EE',p)
def matza(p,r_,z,x=0,y=0,rx=0):
    e=E((x,y,z),p=p);e.rotation_euler.x=rx;cone(r_,r_,.26,'F0D49A',(0,0,0),e,seg=34)
    R2=random.Random(int(r_*100+z*10))
    for i in range(26):a=R2.random()*6.28;q=math.sqrt(R2.random())*r_*.92;ball(.16+.14*R2.random(),['C98B45','DDAE66','B87636'][i%3],(math.cos(a)*q,math.sin(a)*q,.12),e,(1,1,.22),seg=8)
    for i in range(16):a=i*.3927;ball(.16,'E3BE7A',(math.cos(a)*r_,math.sin(a)*r_,0),e,(1,1,.9),seg=8)
def m_pesach(p):
    base(p,3.7);cone(2.6,2.5,2.9,'FFF4DF',(0,0,1.6),p,seg=38);ring(p,2.62,2.75,.14,'4FA9F0')
    for z,r_ in((3.25,3.1),(3.75,2.95),(4.25,2.8)):matza(p,r_,z)
    matza(p,1.75,6.0,0,.3,math.radians(78));box(2.6,.9,.4,WL,(0,.2,4.5),p,bev=.12)
    e=E((-2,-.6,4.4),p=p);lathe(e,[(0,0),(.45,0),(.45,.1),(.13,.22),(.12,.6),(.42,.8),(.56,1.4),(.48,1.42),(0,1.3)],'D5E0EC',20);cone(.48,.48,.05,'8E2A4E',(0,0,1.36),e,seg=18)
    door(p,0,-2.52);win(p,-1.6,-2.02,1.75,.9,rz=-.62);win(p,1.6,-2.02,1.75,.9,rz=.62)
def m_shma(p):
    base(p,3.7);box(4.9,3.8,3.1,'5470C4',(0,0,1.75),p,bev=.4);poly([(-2.9,0),(2.9,0),(.9,2.5),(-.9,2.5)],1.95,NV,p,bev=.2).location=(0,0,3.35);box(6.2,4.5,.3,YL,(0,0,3.3),p,bev=.12)
    for x,z,q in((-1.9,4.0,1),(1.95,4.05,1),(-1.2,5.3,.8),(1.25,5.25,.8),(0,5.6,1)):
        t=.3*q;poly([(t*math.sin(i*math.pi/5)*(1 if i%2==0 else .5),t*math.cos(i*math.pi/5)*(1 if i%2==0 else .5)) for i in range(10)],.03,'FFE07A',p,bev=.03).location=(x,-2.2,z)
    ball(1.05,'FFE9A0',(1.5,.3,6.9),p,seg=26);[ball(r_,'F3D27A',(1.5+x,.3-.96*math.sqrt(max(0,1-x*x-z*z)),6.9+z),p,(1,.3,1),seg=10) for x,z,r_ in((-.35,.3,.2),(.3,-.2,.26),(.1,.55,.13))]
    e=E((0,-2.32,4.45),p=p)
    for q in(-1,1):o=box(1.3,.16,1.25,'FFFBEF',(q*.63,0,0),e,bev=.07);o.rotation_euler.z=-q*.16;o=box(1.42,.12,1.37,'8A5A33',(q*.64,.1,-.02),e,bev=.05);o.rotation_euler.z=-q*.16
    text('שְׁמַע',1.0,NV,(0,-.34,.05),e,depth=.03,bevel=0)
    door(p,0,-1.92,2.3,c='39509A');win(p,-1.65,-1.92,1.75,.9);win(p,1.65,-1.92,1.75,.9)
def bh(x):
    t=max(0,(abs(x)/12-.15)/.85);t=min(1,t);return 6.2*(1-(.5*t+.5*t*t*(3-2*t)))
def m_bridge(p): # לאורך X, מרכז מעל הפסים, קשת פתוחה לרכבת
    n=30
    for i in range(n):
        x=-12+24*(i+.5)/n;z=bh(x);a=math.atan2(bh(x+.4)-bh(x-.4),.8);o=box(.86/math.cos(a),4.2,.3,['D99A5E','C98A55'][i%2],(x,0,z-.14),p,bev=.05);o.rotation_euler.y=-a
    for q in(-1,1):
        tube([(-12+i*1.0,q*2.05,bh(-12+i*1.0)+1.15) for i in range(25)],.15,RD,p);tube([(-12+i*1.0,q*2.05,bh(-12+i*1.0)+.6) for i in range(25)],.08,WH,p)
        for i in range(13):x=-12+i*2;box(.26,.26,1.4,WH,(x,q*2.05,bh(x)+.5),p,bev=.07);ball(.2,YL,(x,q*2.05,bh(x)+1.32),p,seg=8)
        for s in(-1,1):
            for x in(3.4,6.2):box(1.0,.9,bh(x)-.1,'E2DCD0',(s*x,q*1.5,bh(x)/2-.1),p,bev=.12);box(1.25,1.1,.4,'CFC8BC',(s*x,q*1.5,.2),p,bev=.1)
            box(.8,.8,2,'F1E6CE',(s*12.1,q*2.05,1),p,bev=.14);ball(.42,YL,(s*12.1,q*2.05,2.25),p,seg=12)
LIMB={'boyleg','girlleg'}|{'boyarm'+k for k in BC}|{'girlarm'+k for k in GC}
ALL={k[2:]:v for k,v in list(globals().items()) if k.startswith('m_')}
def bake(name):
    """AO לכל קודקוד בעזרת קרניים, צבע אפוי, ונרמול לקובץ קטן"""
    import numpy as np
    from mathutils.bvhtree import BVHTree
    root=empty('root');ALL[name](root);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
    V=[];N=[];Cc=[];I=[];polys=[];pv=[]
    for o in list(bpy.data.objects):
        if o.type not in('MESH','CURVE'):continue
        ev=o.evaluated_get(dg);me=ev.to_mesh();col=[tuple(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value[:3]) for m in o.data.materials][0]
        bm=bmesh.new();bm.from_mesh(me);bm.transform(ev.matrix_world);bmesh.ops.triangulate(bm,faces=bm.faces)
        for _ in range(3):
            L=1.25 if name not in('mikdash','bridge') else 2.6;es=[e for e in bm.edges if e.calc_length()>L]
            if not es:break
            bmesh.ops.subdivide_edges(bm,edges=es,cuts=1);bmesh.ops.triangulate(bm,faces=bm.faces)
        if ev.matrix_world.determinant()<0:bmesh.ops.reverse_faces(bm,faces=bm.faces)
        bm.normal_update();bm.verts.ensure_lookup_table();sharp=o.type=='CURVE' and o.data.dimensions=='2D'
        cm={}
        for f in bm.faces:
            tri=[]
            for l in f.loops:
                smooth=(l.vert.normal.dot(f.normal)>.8) and not sharp;n=l.vert.normal if smooth else f.normal;k=(l.vert.index,tuple(round(c,1) for c in n))
                if k not in cm:cm[k]=len(V);V.append(tuple(l.vert.co));N.append(tuple(n));Cc.append(col)
                tri.append(cm[k])
            I.append(tri)
        ev.to_mesh_clear();bm.free()
    g=60;b=len(V);bv=BVHTree.FromPolygons([Vector(v) for v in V]+[Vector((-g,-g,0)),Vector((g,-g,0)),Vector((g,g,0)),Vector((-g,g,0))],I+([] if name in LIMB else [[b,b+1,b+2],[b,b+2,b+3]]));dirs=[]
    for i in range(26):z=1-(i+.5)/26;a=i*2.39996;r_=math.sqrt(1-z*z);dirs.append(Vector((r_*math.cos(a),r_*math.sin(a),z)))
    D=6 if name=='mikdash' else 3.2;out=[];cache={}
    for v,n,c in zip(V,N,Cc):
        k=(tuple(round(x,2) for x in v),tuple(round(x,1) for x in n))
        if k not in cache:
            nn=Vector(n).normalized();q=nn.to_track_quat('Z','Y');o_=Vector(v)+nn*.03;s=0;w=0
            for d in dirs:
                h=bv.ray_cast(o_,q@d,D);wt=d.z+.15;w+=wt
                if h[0] is not None:s+=wt*(1-min(1,h[3]/D))**.6
            cache[k]=max(0,1-s/w*1.15)
        ao=cache[k];sh=.42+.58*ao;up=.94+.06*n[2];lin=[max(0,x)*sh*up for x in c]
        warm=1-ao;lin=[lin[0]*(1+.10*warm),lin[1]*(1-.02*warm),lin[2]*(1+.06*warm)];out.append(lin)
    V=np.array(V,dtype=np.float32);N=np.array(N,dtype=np.float32);C2=np.clip(np.array(out),0,1);I=np.array(I,dtype=np.uint32)
    V=np.stack([V[:,0],V[:,2],-V[:,1]],1);N=np.stack([N[:,0],N[:,2],-N[:,1]],1)
    for o in list(bpy.data.objects):bpy.data.objects.remove(o,do_unlink=True)
    for d in(bpy.data.meshes,bpy.data.curves):
        for m in list(d):
            if m.users==0:d.remove(m)
    MC.clear();return V,N,C2,I
if __name__=='__main__':
    import json,numpy as np,os,time
    want=sys.argv[1:] or list(ALL);os.makedirs('mdl',exist_ok=True)
    for n in want:
        t=time.time();V,N,C2,I=bake(n);np.savez_compressed(f'mdl/{n}.npz',V=V,N=N,C=C2,I=I);print('M',n,len(V),len(I),round(time.time()-t,1),flush=True)
