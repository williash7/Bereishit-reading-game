# כלי תחבורה למסעות ותחנות משחק מוחשיות: python3 rides.py [שמות] → mdl5/*.npz ; python3 pack.py rides
src=open('/home/claude/bl/models.py').read();exec(src[:src.index("if __name__=='__main__'")])
NV2='3A4560';SN='F4FAFF'
def rotY(o,a=math.pi/2):o.rotation_euler.y=a;return o
def tor(p,r,t,c,loc,rx=0,ry=0,n=33):
    e=E(loc,p=p);e.rotation_euler=(rx,ry,0);ring(e,r,0,t,c,n);return e
R={}
def m(f):R[f.__name__]=f;return f
@m
def r_plane(p): # האף לכיוון +X, תא פתוח
    lathe(E((0,0,2.1),p=p),[(0,0)],'FF6257') if 0 else None
    e=E((0,0,2.15),p=p);e.rotation_euler.y=math.pi/2
    lathe(e,[(0,-3.6),(.22,-3.5),(.5,-2.4),(.95,-.9),(1.12,.5),(1.08,1.7),(.9,2.3),(0,2.45)],RD)
    e2=E((0,0,2.15),p=p);e2.rotation_euler.y=math.pi/2;lathe(e2,[(1.1,1.75),(1.16,1.8),(1.16,2.1),(1,2.3)],YL);ball(.42,YL,(2.62,0,2.15),p,seg=16)
    ball(.95,'7A2F2A',(-.25,0,2.95),p,(1.15,.8,.42),seg=20);tor(p,.86,.13,CR,(-.25,0,3.08));box(.12,1.2,.55,WIN,(.72,0,3.4),p,bev=.05).rotation_euler.y=-.3
    box(1.7,8.4,.22,YL,(.75,0,1.45),p,bev=.1);box(1.6,8.0,.2,YL,(.75,0,4.9),p,bev=.09)
    for q in(-1,1):
        for x in(.25,1.25):cone(.08,.08,3.4,WH,(x,q*3,3.15),p,seg=8);cone(.07,.07,1.9,WH,(x,q*.75,4),p,seg=8)
        for y in(2.1,3.7):box(1.72,.55,.05,RD,(.75,q*y,1.57),p,bev=.02);box(1.62,.55,.05,RD,(.75,q*y,5.01),p,bev=.02)
        tube([(.9,q*.5,1.4),(1.1,q*1.0,.75)],.09,NV2,p);o=cone(.5,.5,.3,NV2,(1.1,q*1.12,.5),p,seg=22);o.rotation_euler.x=math.pi/2;o=cone(.24,.24,.36,YL,(1.1,q*1.12,.5),p,seg=16);o.rotation_euler.x=math.pi/2
        ball(.3,WH,(1.75,q*.72,2.6),p,(.7,.6,1),seg=14);ball(.15,'14213D',(1.95,q*.84,2.62),p,(.6,.5,1),seg=10)
    box(1.1,3,.16,YL,(-3.1,0,2.35),p,bev=.07);o=box(1.1,.18,1.5,YL,(-3.2,0,3.1),p,bev=.08);tube([(-3.2,0,1.9),(-3.3,0,.5)],.08,NV2,p);ball(.2,NV2,(-3.3,0,.25),p,seg=10)
    tube([(2.2,-.42,1.75),(2.32,0,1.6),(2.2,.42,1.75)],.07,'7A2F2A',p)
@m
def r_prop(p): # סביב ציר X
    for a in(0,math.pi/2):o=box(.12,.42,3.6,WL,(0,0,0),p,bev=.06);o.rotation_euler.x=a
    ball(.3,YL,(.1,0,0),p,seg=12)
@m
def r_jeep(p):
    G='6FB24A';box(5.4,2.7,.5,NV2,(0,0,1.05),p,bev=.15);box(1.9,2.7,1.15,G,(1.75,0,1.75),p,bev=.28);box(3.6,.3,1.05,G,(-.85,1.22,1.75),p,bev=.12);box(3.6,.3,1.05,G,(-.85,-1.22,1.75),p,bev=.12);box(.3,2.7,1.2,G,(-2.55,0,1.8),p,bev=.12);box(3.3,2.2,.2,'C9B27C',(-.85,0,1.35),p,bev=.05)
    for y in(-.6,.6):box(.9,.95,.35,WL,(-.55,y,1.62),p,bev=.12);box(.3,.95,1.0,WL,(-1.1,y,2.1),p,bev=.12)
    o=box(.12,2.5,1.0,WIN,(.72,0,2.75),p,bev=.05);o.rotation_euler.y=-.22;tube([(.85,-1.25,2.2),(.6,-1.25,3.3),(.6,1.25,3.3),(.85,1.25,2.2)],.1,NV2,p)
    tor(p,.42,.08,NV2,(.35,-.6,2.45),0,-1.0)
    for x in(1.7,-1.6):
        for q in(-1,1):
            for rr,w,c in((.92,.6,'2E3647'),(.5,.66,YL),(.2,.72,NV2)):o=cone(rr,rr,w,c,(x,q*1.45,.92),p,seg=26);o.rotation_euler.x=math.pi/2
            box(2.1,.75,.2,G,(x,q*1.45,1.95),p,bev=.09)
    for q in(-1,1):o=cone(.34,.34,.2,'FFF3B0',(2.75,q*.8,1.95),p,seg=18);rotY(o);tor(p,.36,.07,WH,(2.8,q*.8,1.95),0,math.pi/2)
    for k in range(4):box(.12,.13,.7,CR,(2.75,-.36+k*.24,1.8),p,bev=.04)
    box(.35,2.9,.35,CR,(2.95,0,1.05),p,bev=.12);o=cone(.75,.75,.42,'2E3647',(-2.95,0,2.0),p,seg=24);rotY(o);o=cone(.36,.36,.5,YL,(-2.95,0,2.0),p,seg=18);rotY(o)
@m
def r_balloon(p): # כדור פורח, הסל פתוח
    prof=[(.95,3.9),(1.3,4.6),(2.5,6.4),(3.2,8.0),(3.35,9.2),(3.0,10.5),(2.1,11.6),(1.0,12.2),(0,12.4)];C=[RD,YL,WH,BL,RD,YL,WH,BL];n=48
    for q in range(8):
        me=bpy.data.meshes.new('g');v=[];f=[];k=n//8
        for r_,z in prof:
            for i in range(k+1):u=(q+i/k)*2*math.pi/8;b=1+.03*math.sin(math.pi*i/k);v.append((r_*b*math.cos(u),r_*b*math.sin(u),z))
        for j in range(len(prof)-1):
            for i in range(k):a=j*(k+1)+i;f.append((a,a+1,a+k+2,a+k+1))
        me.from_pydata(v,[],f);me.materials.append(mat(C[q]));[setattr(g,'use_smooth',True) for g in me.polygons];link(bpy.data.objects.new('g',me),p)
    ring(p,1.0,3.9,.12,YL);cone(1.25,1.25,.2,'A8703F',(0,0,.2),p,seg=8)
    for i in range(8):
        a=(i+.5)*math.pi/4;o=box(1.0,.16,1.35,['D99A52','C98744'][i%2],(math.cos(a)*1.22,math.sin(a)*1.22,.85),p,bev=.06);o.rotation_euler.z=a+math.pi/2
        a=i*math.pi/4
        if i%2:tube([(math.cos(a)*1.25,math.sin(a)*1.25,1.5),(math.cos(a)*1.0,math.sin(a)*1.0,3.9)],.05,WD,p)
    ring(p,1.32,1.55,.14,'8A5A33');ring(p,1.32,.75,.08,'8A5A33')
    for i in range(4):a=i*math.pi/2+.4;ball(.3,'E8C48A',(math.cos(a)*1.5,math.sin(a)*1.5,.95),p,(.8,.8,1.2),seg=12)
@m
def r_rocket(p):
    lathe(p,[(.85,1.2),(1.25,2.0),(1.55,3.6),(1.5,5.4),(1.15,7.0),(.6,8.2),(0,8.9)],WH);lathe(p,[(1.2,6.95),(1.17,7.05),(.62,8.25),(0,9.0)],RD)
    lathe(p,[(1.58,3.15),(1.62,3.3),(1.62,3.6),(1.57,3.75)],BL);lathe(p,[(.6,.55),(.95,.75),(.8,1.35),(.7,1.4)],NV2)
    for i in range(3):
        a=math.pi/2+i*2*math.pi/3;e=E(rz=a-math.pi/2+math.pi/2,p=p);poly([(1.1,1.4),(2.6,.1),(2.75,1.6),(1.45,3.5)],.14,RD,e)
    o=E((0,-1.42,5.1),p=p);o.rotation_euler.x=math.pi/2;cone(.72,.72,.35,YL,(0,0,0),o,seg=26);cone(.52,.52,.42,WIN,(0,0,0),o,seg=24)
    box(1.35,.4,2.0,YL,(0,-1.42,2.55),p,bev=.2);box(1.05,.4,1.7,BL,(0,-1.5,2.5),p,bev=.16);ball(.1,YL,(.35,-1.74,2.45),p,seg=8)
    for k in range(4):box(1.3,.45,.16,'C9D3E2',(0,-3.3+k*.42,.25+k*.38),p,bev=.05)
    for q in(-1,1):tube([(q*.62,-3.45,.2),(q*.62,-1.8,1.65)],.07,NV2,p)
    for x,z in((.75,4.3),(-.8,4.6),(.5,6.2),(-.45,6.0)):ball(.11,YL,(x,-math.sqrt(max(.1,(1.5 if z<5.5 else 1.3)**2-x*x)),z),p,seg=8)
@m
def r_ship(p): # על בריכה עגולה, החרטום לכיוון +X
    for k,(z,w,l,c) in enumerate(((.65,.75,2.5,'8A5A33'),(1.05,1.05,2.9,'A9693A'),(1.45,1.25,3.2,WL))):
        o=ball(1,c,(0,0,z),p,(l,w,.42),seg=26)
    ball(1,'E8C48A',(0,0,1.72),p,(2.9,1.05,.16),seg=24)
    pts=[(math.cos(i*2*math.pi/32)*3.15,math.sin(i*2*math.pi/32)*1.24,1.78+.32*abs(math.cos(i*2*math.pi/32))**3) for i in range(33)];tube(pts,.13,CR,p)
    cone(.13,.1,5.6,WD,(.35,0,4.4),p,seg=12);ball(.2,YL,(.35,0,7.25),p,seg=10)
    poly([(.6,2.6),(.6,6.9),(3.0,2.9)],.05,WH,p,.05);poly([(.1,2.8),(.1,6.4),(-2.2,3.1)],.05,RD,p,.05);poly([(.35,7.1),(.35,7.7),(-.7,7.4)],.03,BL,p,.03)
    for q in(-1,1):
        for x in(-1.2,0,1.2):o=cone(.24,.24,.1,YL,(x,q*1.2,1.25),p,seg=16);o.rotation_euler.x=math.pi/2
@m
def r_lake(p): # אגם עם מזח, המזח לכיוון החזית
    cone(11,11,.2,'4FB6EE',(0,0,.12),p,seg=56);cone(9.2,9.2,.05,'6CC8F6',(0,0,.23),p,seg=52);ring(p,11,.2,.3,'F2DDAE',57)
    for i in range(44):
        a=i*2*math.pi/44
        if abs(math.cos(a))<.16 and math.sin(a)<0:continue
        ball(.62,['CFC8BC','E2DCD0','BDB6AA'][i%3],(math.cos(a)*11.1,math.sin(a)*11.1,.25),p,(1.15,1.1,.75),seg=9)
    for i in range(12):box(2.6,.5,.2,['C98A55','B9783F'][i%2],(0,-11.6+i*.58,.75),p,bev=.05)
    for q in(-1,1):
        for y in(-11.2,-8.4,-5.5):cone(.16,.16,1.9,WD,(q*1.35,y,.8),p,seg=10);ball(.22,CR,(q*1.35,y,1.8),p,seg=10)
    for i in range(12):a=i*2.4;r_=3+i*.55;x,y=math.cos(a)*r_,math.sin(a)*r_;tube([(x-.6,y,.27),(x,y+.14,.3),(x+.6,y,.27)],.06,WH,p)
    for x,y in((-7.5,-5),(7.6,4.5),(-6,6.5)):cone(.8,.8,.06,GR,(x,y,.3),p,seg=16);ball(.26,PK,(x,y,.45),p,seg=10)
def rock(p,x,y,z,s,c,sd):
    me=bpy.data.meshes.new('r');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1);rr=random.Random(sd)
    for v in bm.verts:v.co*=1+rr.uniform(-.13,.13)
    bm.to_mesh(me);bm.free();me.materials.append(mat(c));o=link(bpy.data.objects.new('r',me),p);o.location=(x,y,z);o.scale=s;return o
@m
def r_mount(p): # הר מושלג עם מדרגות סלע בחזית
    rock(p,0,1.6,2.2,(4.4,3.2,3.4),'8E9BB0',1);rock(p,.4,2,5,(3,2.4,3.1),'9AA7BC',2);rock(p,-.1,2.1,7.4,(1.9,1.6,2.3),'A9B5C9',3);rock(p,-3,1.2,1.4,(2.2,2,2.2),'8391A8',4);rock(p,3.1,1.3,1.6,(2.1,1.9,2.3),'8391A8',5)
    rock(p,-.1,2.05,8.6,(1.55,1.35,1.5),SN,6);rock(p,.5,1.85,6.6,(1.5,1.1,.7),SN,7);rock(p,-3,1.1,3.1,(1.3,1.2,.7),SN,8);rock(p,3.1,1.2,3.3,(1.3,1.2,.7),SN,9)
    for x,y,z in((-1.5,-2.2,.9),(1.1,-1.8,2.5),(-.9,-1.0,4.2),(.7,-.1,6.0)):rock(p,x,y,z-.45,(1.15,.95,.5),'B9C4D6',int(z*10));ball(1,SN,(x,y,z-.08),p,(1.05,.85,.2),seg=20)
    cone(.07,.07,2.0,WD,(-.1,2,10.6),p,seg=8);poly([(-.1,10.9),(-.1,11.7),(1.2,11.3)],.03,RD,E((0,2,0),p=p),.03)
    for x,y in((-3.8,-1.2),(3.7,-1.1)):tr(p,x,y,.62,1)
@m
def r_jung(p): # עץ ג'ונגל עם עלים שקופצים עליהם
    tube([(0,1,0),(.35,1.1,3),(-.25,1,6),(.1,1,8.4)],.85,WD,p);[ball(.7,WD,(math.cos(a)*1.0,1+math.sin(a)*1.0,.2),p,(1.3,1.3,.7),seg=10) for a in(0,1.3,2.6,3.9,5.2)]
    for i in range(9):
        a=i*.7;l=3.6;tube([(0,1,8.4),(math.cos(a)*l*.5,1+math.sin(a)*l*.5,9.4),(math.cos(a)*l,1+math.sin(a)*l,8.2)],.12,'3F9E4D',p)
        for t in(.35,.6,.85,1.0):ball(.62,['4DAE48','5CBB4C','6CC95A'][i%3],(math.cos(a)*l*t,1+math.sin(a)*l*t,8.4+math.sin(t*3.0)*1.1),p,(1.1,1.1,.5),seg=12)
    for a in(.3,2.2,4.1):ball(.34,'FFC928',(math.cos(a)*.95,1+math.sin(a)*.95,7.9),p,(.8,.8,1.2),seg=12)
    for k,(x,y,z) in enumerate(((-1.6,-1.7,.9),(1.4,-1.4,2.5),(-1.3,-.9,4.2),(1.1,-.5,6.0))):
        ball(1,['5CBB4C','6CC95A'][k%2],(x,y,z-.15),p,(1.35,1.05,.16),seg=22);tube([(x*.25,.5,z-.35),(x,y,z-.12)],.13,'3F9E4D',p);tube([(x-1.1,y,z+.02),(x+1.1,y,z+.02)],.05,'3F9E4D',p)
    tube([(.6,.3,7.6),(1.5,-.4,5.4),(.9,-.5,3.6)],.08,'3F9E4D',p)
@m
def r_pad(p): # רחבת יציאה למסעות
    cone(5.6,5.4,.22,'E9D7B4',(0,0,.08),p,seg=44);ring(p,5.45,.2,.16,YL,49);ring(p,4.2,.2,.07,WH,41)
    for i in range(12):
        a=i*math.pi/6+.26;ball(.24,[RD,YL,BL][i%3],(math.cos(a)*5.45,math.sin(a)*5.45,.42),p,seg=10)
@m
def r_sign(p): # עמוד דרכים עם גלובוס
    cone(.55,.45,.3,NV,(0,0,.15),p,seg=18);cone(.15,.13,4.2,WD,(0,0,2.2),p,seg=12)
    for z,c,q in((2.2,RD,1),(2.95,YL,-1),(3.7,BL,1)):poly([(-.9*q,z-.28),(.75*q,z-.28),(1.25*q,z),(.75*q,z+.28),(-.9*q,z+.28)],.09,c,E((.12*q,-.2,0),p=p),.05)
    ball(.85,'4FA9F0',(0,0,5.0),p,seg=26)
    for x,y,z,s in((-.3,-.62,5.3,.42),(.38,-.6,4.9,.36),(0,-.7,4.55,.28),(.5,.4,5.4,.4),(-.6,.3,4.8,.4)):ball(s,'5CBB4C',(x,y,z),p,(1,.55,.9),seg=12)
@m
def r_gram(p): # גרמופון ענק
    base(p,2.9);cone(1.9,1.8,.5,WL,(0,0,.5),p,seg=28);box(3.3,2.7,1.2,'B4532F',(0,0,1.35),p,bev=.18);box(3.6,3,.22,YL,(0,0,.82),p,bev=.08);box(3.6,3,.22,YL,(0,0,1.95),p,bev=.08)
    cone(1.2,1.2,.12,NV2,(-.1,-.1,2.13),p,seg=32);cone(.42,.42,.16,RD,(-.1,-.1,2.15),p,seg=20);[ring(E((-.1,-.1,0),p=p),r_,2.2,.025,'5B6788',25) for r_ in(.62,.82,1.02)]
    tube([(1.35,.8,2),(1.5,.8,3.2),(1.1,.6,3.9),(.35,0,3.75)],.2,YL,p)
    e=E((.55,.2,3.8),p=p);e.rotation_euler=(1.18,0,-.35);lathe(e,[(.22,-.2),(.3,.6),(.55,1.4),(1.0,2.1),(1.7,2.65),(2.35,2.95),(2.42,2.98),(2.3,3.02),(1.6,2.8),(.95,2.25),(.45,1.5),(.18,.7)],YL,40)
    for i in range(10):a=i*math.pi/5;tube([(math.cos(a)*r_,math.sin(a)*r_,z-.02) for r_,z in((.35,.8),(.62,1.45),(1.05,2.1),(1.75,2.63),(2.38,2.93))],.05,'E8743B',e)
    tube([(-.95,-.1,2.3),(-.2,.5,2.7),(1.1,.75,2.9)],.07,WH,p);box(1.4,.12,.55,YL,(0,-1.4,1.35),p,bev=.05);o=tube([(1.65,-.4,1.35),(2.1,-.4,1.35),(2.1,-.4,1.85)],.08,NV2,p);ball(.16,RD,(2.1,-.4,1.95),p,seg=10)
@m
def r_bcart(p): # עגלת בלונים
    box(3.4,2,1.1,RD,(0,0,1.35),p,bev=.2);box(3.6,2.2,.2,YL,(0,0,1.95),p,bev=.08);box(3.6,2.2,.18,YL,(0,0,.82),p,bev=.07);[box(.32,.06,.8,WH,(-1.3+i*.65,-1.02,1.38),p,bev=.03) for i in range(5)]
    for q in(-1,1):
        o=E((q*1.05,-1.12,.78),p=p);o.rotation_euler.x=math.pi/2;cone(.75,.75,.16,YL,(0,0,0),o,seg=26);cone(.6,.6,.2,CR,(0,0,0),o,seg=24);cone(.18,.18,.3,RD,(0,0,0),o,seg=14)
        o=E((q*1.05,1.12,.78),p=p);o.rotation_euler.x=math.pi/2;cone(.75,.75,.16,YL,(0,0,0),o,seg=26)
        cone(.09,.09,2.4,WH,(q*1.55,.8,3.1),p,seg=10);cone(.09,.09,2.4,WH,(q*1.55,-.8,3.1),p,seg=10)
    for i in range(7):o=box(.56,2.6,.16,[BL,WH][i%2],(-1.68+i*.56,0,4.35),p,bev=.04);ball(.28,[BL,WH][i%2],(-1.68+i*.56,-1.3,4.28),p,(1,.3,.9),seg=10)
    tube([(1.7,0,1.8),(2.4,0,2.1),(2.7,0,2.1)],.09,NV2,p)
    for i,(x,y,c) in enumerate(((-.9,0,RD),(-.1,.2,YL),(.7,-.1,PU))):cone(.24,.2,.5,CR,(x,y,2.25),p,seg=14);ball(.28,c,(x,y,2.62),p,seg=12)
@m
def r_ball(p): # בלון אחד, החוט יורד מהראשית
    ball(1,WH,(0,0,0),p,(1,1,1.18),seg=26);cone(.16,.05,.2,WH,(0,0,-1.22),p,seg=10);tube([(0,0,-1.3),(.1,0,-2.2),(-.05,0,-3.4)],.025,'E9EEF5',p)
@m
def r_rack(p): # שולחן קלפים ענק: מעמד לשישה קלפים
    base(p,3.7);box(6.6,.35,5.3,'2E9E8F',(0,.35,3.4),p,bev=.2);box(7,.6,.35,WL,(0,.3,.75),p,bev=.12);box(7,.6,.35,WL,(0,.3,6.05),p,bev=.12);[box(.4,.6,5.6,WL,(q*3.35,.3,3.4),p,bev=.14) for q in(-1,1)];[ball(.36,YL,(q*3.35,.3,6.4),p,seg=12) for q in(-1,1)]
    for q in(-1,1):tube([(q*2.6,.5,3),(q*2.7,2.2,.2)],.14,WD,p)
@m
def r_easel(p): # כן ציור עם מטרה, חץ ועיפרון ענק
    base(p,2.7)
    for q in(-1,1):tube([(q*.35,.2,6.3),(q*1.6,-.3,.2)],.16,WL,p)
    tube([(0,.3,6.2),(0,2,.2)],.15,WL,p);box(3.6,.7,.24,WL,(0,-.25,1.55),p,bev=.08);e=E((0,-.28,3.7),p=p);e.rotation_euler.x=math.pi/2-.09
    for r_,c,z in((2.05,WH,0),(1.95,RD,.04),(1.5,WH,.08),(1.05,RD,.12),(.6,WH,.16),(.28,YL,.2)):cone(r_,r_,.2,c,(0,0,z),e,seg=40)
    tube([(.1,-.5,3.8),(1.0,-1.9,4.35)],.07,WD,p);[ball(.2,BL,(1.0+.04*k,-1.9-.05*k,4.35),p,(.3,1,.9),seg=8) for k in range(3)]
    e=E((2.15,-.55,.2),p=p);e.rotation_euler.y=.16;cone(.3,.3,3.2,YL,(0,0,1.9),e,seg=8);cone(.3,.05,.6,'F3D9B0',(0,0,3.8),e,seg=8);ball(.1,NV2,(0,0,4.12),e,seg=8);cone(.31,.31,.35,PK,(0,0,.3),e,seg=10)
@m
def r_crane(p): # עגורן קטן שמרים קוביות של אותיות אל קרון
    base(p,2.6);cone(.95,.8,.6,NV2,(0,0,.5),p,seg=22);box(1.5,1.5,1.5,YL,(0,0,1.5),p,bev=.22);box(1.0,.2,.8,WIN,(0,-.76,1.65),p,bev=.06)
    for q in(-1,1):tube([(q*.4,0,2.2),(q*.4,0,6.2)],.1,YL,p);
    for k in range(5):tube([(-.4,0,2.4+k*.8),(.4,0,2.9+k*.8)],.06,'E9A91F',p)
    box(6.2,.5,.4,YL,(-1.5,0,6.35),p,bev=.1);box(1.3,.9,.9,NV2,(1.5,0,6.0),p,bev=.12);tube([(0,0,7.4),(-4.3,0,6.5)],.05,NV2,p);tube([(0,0,7.4),(1.5,0,6.5)],.05,NV2,p);cone(.12,.06,1.2,YL,(0,0,6.95),p,seg=8);ball(.16,RD,(0,0,7.55),p,seg=10)
@m
def r_open(p): # קרון סיור פתוח, עם ספסלים וגגון
    box(5,2.7,.4,NV2,(0,0,.98),p,bev=.13);box(4.8,2.6,.24,'E8C48A',(0,0,1.25),p,bev=.06)
    for q in(-1,1):box(4.8,.2,.75,YL,(0,q*1.3,1.65),p,bev=.09);box(4.95,.3,.16,CR,(0,q*1.3,2.06),p,bev=.06);[ball(.22,[RD,BL,PU,GR][i],(-1.65+i*1.1,q*1.42,1.66),p,(1,.35,1),seg=12) for i in range(4)]
    for x in(-2.35,2.35):box(.2,2.6,.75,YL,(x,0,1.65),p,bev=.09)
    for x in(-1.25,.95):box(.75,2.2,.3,WL,(x,0,1.6),p,bev=.1);box(.2,2.2,.8,WL,(x-.42,0,2.0),p,bev=.08)
    for x in(-2.3,2.3):
        for y in(-1.25,1.25):cone(.08,.08,3.9,WH,(x,y,3.6),p,seg=10)
    for i in range(9):o=box(.6,3.3,.16,[RD,WH][i%2],(-2.4+i*.6,0,5.6),p,bev=.04);[ball(.3,[RD,WH][i%2],(-2.4+i*.6,q*1.66,5.5),p,(1,.3,.85),seg=10) for q in(-1,1)]
    o=cone(.12,.12,1.2,NV2,(2.85,0,.95),p,seg=8);rotY(o);[wh(p,x,q*1.35) for x in(-1.5,1.5) for q in(-1,1)]
def roof(p,w,d,z,h,c,cy=0): # גג רעפים משופע
    for q in(-1,1):
        l=math.hypot(w/2,h);o=box(l+.35,d,.28,c,(q*w/4,cy,z+h/2),p,bev=.09);o.rotation_euler.y=q*math.atan2(h,w/2)
        for k in range(4):o=box(.12,d+.06,.1,'FFFFFF' if 0 else 'C94F3D',(q*w/2*(.2+.24*k),cy,z+h*(1-(.2+.24*k))+.17),p,bev=.03);o.rotation_euler.y=q*math.atan2(h,w/2)
    box(.4,d+.1,.3,YL,(0,cy,z+h+.08),p,bev=.1)
@m
def r_home(p): # הבית של הילד
    base(p,4.1);box(5.2,4,3.3,'FFF1D6',(0,.3,1.75),p,bev=.16);poly([(-2.6,3.35),(2.6,3.35),(0,5.35)],1.85,'FFF1D6',E((0,.3,0),p=p),.05);roof(p,6.2,4.9,3.25,2.25,'F0705A',.2)
    box(5.3,4.1,.3,'E8743B',(0,.3,.3),p,bev=.08);door(p,0,-1.72,2.35,c='3F9BE8');[win(p,q*1.75,-1.72,1.85,.85) for q in(-1,1)];rwin(p,0,-1.68,4.05,.42,0,0,WH,fl=False);chim(p,1.6,1.2,4.1,1.5)
    for q in(-1,1):
        for i in range(3):box(.16,.14,.9,WH,(q*(1.5+i*.55),-3.3,.5),p,bev=.05)
        box(1.5,.1,.14,WH,(q*2.05,-3.3,.62),p,bev=.03)
    for i in range(3):cone(.42,.42,.1,'E2DCD0',((-1)**i*.12,-2.6-i*.55,.24),p,seg=14)
@m
def r_tent(p): # אוהל המשחקים
    base(p,3.9);n=48
    def seg(r0,z0,r1,z1,N=12):
        for q in range(N):
            me=bpy.data.meshes.new('g');k=n//N;v=[];f=[]
            for r_,z in((r0,z0),(r1,z1)):
                for i in range(k+1):u=(q+i/k)*2*math.pi/N;v.append((r_*math.cos(u),r_*math.sin(u),z))
            for i in range(k):f.append((i,i+1,i+k+2,i+k+1))
            me.from_pydata(v,[],f);me.materials.append(mat([RD,WH][q%2]));link(bpy.data.objects.new('g',me),p)
    seg(3,.2,3.1,2.9);seg(3.5,2.8,.12,5.9);ring(p,3.5,2.8,.13,YL)
    for i in range(16):a=i*math.pi/8;ball(.3,[YL,BL][i%2],(math.cos(a)*3.45,math.sin(a)*3.45,2.62),p,(1,1,.9),seg=8)
    poly([(-.95,.2),(.95,.2),(.75,2.2),(0,2.7),(-.75,2.2)],.12,'7A2F6E',E((0,-3.0,0),p=p));[tube([(q*.95,-3.15,.2),(q*.8,-3.2,1.6),(q*.1,-3.2,2.7)],.16,YL,p) for q in(-1,1)]
    cone(.07,.07,1.6,WD,(0,0,6.5),p,seg=8);poly([(0,6.7),(0,7.4),(1.2,7.05)],.04,BL,p,.03);ball(.16,YL,(0,0,7.4),p,seg=8)
    for x,c in((-2.4,BL),(2.4,YL)):ball(.55,c,(x,-3.5,.75),p,seg=16);tube([(x-.5,-3.55,.8),(x,-4.05,.85),(x+.5,-3.55,.8)],.07,WH,p)
@m
def r_tower(p): # מגדל השלבים: מדרגות צבעוניות שעולות אל כוכב
    base(p,3.3);C=[RD,'FF9A3D',YL,GR,BL,PU]
    for i in range(6):h=.7+i*.72;box(1.0,1.9,h,C[i],(-2.35+i*.86,0,h/2+.15),p,bev=.12);cone(.26,.26,.08,WH,(-2.35+i*.86,-.2,h+.2),p,seg=14)
    e=E((2.0,-.1,5.35),p=p);pts=[(1.15*(1 if k%2==0 else .46)*math.sin(k*math.pi/5),1.15*(1 if k%2==0 else .46)*math.cos(k*math.pi/5)) for k in range(10)];poly(pts,.2,'FFC21F',e,.12)
@m
def r_work(p): # בית הבנאי
    base(p,3.8);box(4.6,3.2,2.9,'BFE3F7',(0,.5,1.6),p,bev=.16);roof(p,5.4,4.1,3.0,1.7,'3F9BE8',.4);poly([(-2.3,3.0),(2.3,3.0),(0,4.6)],1.5,'BFE3F7',E((0,.5,0),p=p),.05);box(2.3,.3,2.2,WL,(-.4,-1.12,1.25),p,bev=.1);[box(2.1,.1,.1,WD,(-.4,-1.3,z),p,bev=.03) for z in(.6,1.2,1.8)]
    e=E((1.75,-1.35,3.2),p=p);e.rotation_euler.y=.5;box(.28,.28,2.8,WD,(0,0,0),e,bev=.08);box(1.5,.6,.7,NV2,(0,0,1.5),e,bev=.14);box(.3,.64,.74,YL,(.55,0,1.5),e,bev=.06)
    for i,(x,z,c) in enumerate(((1.6,.45,RD),(2.5,.45,YL),(2.05,1.2,GR))):box(.8,.8,.72,c,(x,-2.3,z+.1),p,bev=.1)
    for i in range(3):o=cone(.2,.2,2.4,['C98A55','B9783F'][i%2],(-1.9,-2.3,.35+.0*i),p,seg=12);o.location=(-1.9,-2.1-.42*(i%2),.35+.36*(i//2));o.rotation_euler.y=math.pi/2
@m
def r_board(p): # לוח המשימות
    base(p,2.7);[cone(.17,.17,4.9,WD,(q*1.9,0,2.45),p,seg=12) for q in(-1,1)];box(4.4,.3,3.0,'C98A55',(0,0,3.1),p,bev=.14);box(4.0,.2,2.6,'F3DDB0',(0,-.12,3.1),p,bev=.06);roof(p,5.2,1.3,4.7,.9,'5CBB4C')
    for i,(x,z,c) in enumerate(((-1.25,3.65,WH),(.05,3.7,'FFE08A'),(1.3,3.6,'BFE3F7'),(-1.2,2.45,'FFC1D0'),(.1,2.45,WH),(1.3,2.4,'AEE5B7'))):
        o=box(1.0,.08,.95,c,(x,-.27,z),p,bev=.03);o.rotation_euler.y=[-.06,.05,-.04,.06,-.03,.05][i];ball(.1,RD,(x,-.36,z+.4),p,seg=8)
        if i<4:tube([(x-.24,-.36,z),(x-.07,-.36,z-.18),(x+.27,-.36,z+.2)],.06,'2E9E5B',p)
@m
def r_chest(p): # אוצר האוסף
    base(p,3.1);box(4,2.6,1.7,'B9743C',(0,.1,1.05),p,bev=.16);[box(.36,2.72,1.8,YL,(x,.1,1.05),p,bev=.07) for x in(-1.55,0,1.55)];e=E((0,1.35,1.95),p=p);e.rotation_euler.x=-1.05
    o=cone(1.3,1.3,3.9,'9A5E2E',(0,-1.3,.05),e,seg=24);o.rotation_euler.y=math.pi/2;[setattr(o2,'rotation_euler',(0,math.pi/2,0)) for o2 in[cone(1.36,1.36,.34,YL,(x,-1.3,.05),e,seg=24) for x in(-1.55,0,1.55)]]
    rr=random.Random(4)
    for i in range(26):o=cone(.34,.34,.1,'FFD34D',(rr.uniform(-1.6,1.6),rr.uniform(-.9,.6),1.95+rr.uniform(0,.35)),p,seg=14);o.rotation_euler=(rr.uniform(-.7,.7),rr.uniform(-.7,.7),0)
    for x,y,c in((-1.1,-.6,RD),(.2,-.75,BL),(1.2,-.4,PU)):ball(.34,c,(x,y,2.3),p,seg=8)
    text('א',1.1,YL,(-.0,-1.32,1.05),p,depth=.05,bevel=0)
@m
def r_gaz(p): # סוכת החברים
    base(p,3.7);cone(3.1,3.1,.3,'E8C48A',(0,0,.35),p,seg=8)
    for i in range(6):
        a=i*math.pi/3+math.pi/6;x,y=math.cos(a)*2.6,math.sin(a)*2.6;cone(.15,.15,3.2,WH,(x,y,2.0),p,seg=12);ball(.22,YL,(x,y,3.6),p,seg=8)
        if i not in(4,):
            b=a+math.pi/3;tube([(x,y,1.2),(math.cos(b)*2.6,math.sin(b)*2.6,1.2)],.09,WH,p)
    cone(3.3,.15,1.9,PU,(0,0,4.5),p,seg=6);ring(p,3.15,3.65,.12,YL,25);ball(.3,YL,(0,0,5.55),p,seg=12)
    for q,c,h in((-1,BL,HB),(1,PK,'8A4B2A')):
        e=E((q*.85,-.6,.5),p=p);cone(.5,.32,1.1,c,(0,0,.85),e,seg=18);ball(.58,SK,(0,0,1.85),e,seg=18);ball(.6,h,(0,.1,1.98),e,(1,1,.85),seg=16);(ball(.42,NV,(0,.05,2.36),e,(1,1,.45),seg=14) if q<0 else ball(.17,RD,(0,-.1,2.55),e,seg=8));[ball(.08,'16203A',(x,-.53,1.85),e,seg=8) for x in(-.2,.2)];tube([(-.16,-.55,1.62),(0,-.58,1.55),(.16,-.55,1.62)],.035,'A33B3B',e);tube([(q*-.4,0,1.2),(q*-.75,-.2,1.5)],.12,c,e)
@m
def r_book(p): # ספר הסיפור
    base(p,3.3)
    e=E((0,.2,.5),p=p);e.rotation_euler.x=.62
    for q in(-1,1):
        o=box(2.6,3.3,.22,'7A2F6E',(q*1.3,0,.0),e,bev=.07);o.rotation_euler.y=-q*.12
        for k in range(3):o=box(2.35-.05*k,3.0,.14,'FFF8E6',(q*1.25,0,.2+.13*k),e,bev=.05);o.rotation_euler.y=-q*(.12+.03*k)
    for k in range(4):box(1.6-.3*(k==3),.14,.05,'8FA3B8',(1.3,.95-k*.55,.72),e,bev=.02)
    ball(.62,YL,(-1.3,.55,.72),e,(1,1,.12),seg=20);[tube([(-1.3+math.cos(a)*.75,.55+math.sin(a)*.75,.72),(-1.3+math.cos(a)*1.0,.55+math.sin(a)*1.0,.72)],.05,YL,e) for a in[i*math.pi/4 for i in range(8)]];tube([(-2.2,-.9,.7),(-1.6,-.5,.74),(-1.0,-.85,.74),(-.4,-.5,.7)],.14,GR,e);box(.3,3.6,.05,RD,(0,-.1,.62),e,bev=.02)
ALL.update(R)
if __name__=='__main__':
    import numpy as np,os,time;os.makedirs('mdl5',exist_ok=True)
    for n in sys.argv[1:] or list(R):
        t=time.time();V,N,C2,I=bake(n);np.savez_compressed(f'mdl5/{n}.npz',V=V,N=N,C=C2,I=I);print('M',n,len(V),len(I),round(time.time()-t,1),flush=True)
