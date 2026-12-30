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
def cap(p,R,loc,ang=55,tilt=0,cols=(NV,),panels=6,rim=None,seam=None,rt=.045,sc=(1,1,1),n=24,m=7):
    """כיפה אמיתית: כיפת בד שיושבת על כדור הראש, תפורה מפלחים, עם שוליים"""
    e=E(loc,p=p);e.rotation_euler.x=-math.radians(tilt);e.scale=sc;A=math.radians(ang)
    P=lambda a,t:(math.cos(a)*math.sin(t)*R,math.sin(a)*math.sin(t)*R,math.cos(t)*R)
    for q in range(panels):
        me=bpy.data.meshes.new('k');v=[];f=[];k=max(2,n//panels)
        for j in range(m+1):
            for i in range(k+1):u=i/k;x=P((q+u)*2*math.pi/panels,A*j/m);b=1+.018*math.sin(math.pi*u)*min(1,j/2);v.append(tuple(c*b for c in x))
        for j in range(m):
            for i in range(k):a=j*(k+1)+i;f.append((a,a+k+1,a+k+2,a+1))
        me.from_pydata(v,[],f);me.materials.append(mat(cols[q%len(cols)],.75));[setattr(g,'use_smooth',True) for g in me.polygons];link(bpy.data.objects.new('k',me),e)
        if seam:tube([P(q*2*math.pi/panels,A*j/5) for j in range(6)],rt*.5*R,seam,e)
    tube([P(i*math.pi/14,A) for i in range(29)],rt*R,rim or cols[0],e);return e,P
def rwin(p,x,y,z,r_=.5,rz=0,rx=0,c=WH,fl=True,box_c=WL,n=26):
    """חלון עגול (או משושה) בתוך החפץ, עם אדנית פרחים"""
    e=E((x,y,z),rz,p=p);e.rotation_euler.x=rx;g=E(p=e);g.rotation_euler.x=math.pi/2;cone(r_,r_,.24,c,(0,0,0),g,seg=n);cone(r_*.76,r_*.76,.3,WIN,(0,0,0),g,seg=n);box(.09,.36,r_*1.5,c,(0,0,0),e,bev=.02);box(r_*1.5,.36,.09,c,(0,0,0),e,bev=.02)
    if fl:
        w=r_*2.3;box(w,.36,.24,box_c,(0,-.2,-r_-.14),e,bev=.06)
        for i in range(5):q=(-.4+i*.2)*w;ball(.15,GR,(q,-.24,-r_+.02),e,seg=8);ball(.115,[PK,YL,WH,'FF7A6B',PU][i],(q,-.32,-r_+.13),e,seg=8)
def chim(p,x,y,z,h=1.1,c='D9785A',s=1):
    e=E((x,y,z),s=s,p=p);box(.62,.62,h,c,(0,0,h/2),e,bev=.07);box(.8,.8,.2,'F5E8CC',(0,0,h),e,bev=.05)
    for k,(a,b) in enumerate(((0,.42),(.2,.85),(.05,1.3))):ball(.2+.07*k,WH,(a,0,h+b),e,seg=10)
def pot(p,x,y,s=1,c='E8743B'):
    e=E((x,y,.2),s=s,p=p);cone(.26,.36,.5,c,(0,0,.25),e,seg=14);cone(.4,.4,.12,c,(0,0,.52),e,seg=14);ball(.38,GR,(0,0,.82),e,seg=10);[ball(.13,[PK,YL,WH,PU,'FF7A6B'][k],(.28*math.cos(k*1.257),.26*math.sin(k*1.257)-.08,.95+.1*(k%2)),e,seg=8) for k in range(5)]
def m_kipa(p): # כיפה ענקית מונחת על הדשא, ובתוכה דלת
    base(p,3.9);e,P=cap(p,4.1,(0,0,-.62),ang=79,cols=('27355F',),panels=6,rim='1D2848',seam='5E74B8',rt=.045,n=60,m=12,sc=(.88,.88,1))
    for i in range(56):x=P(i*math.pi/28,math.radians(70 if i%2 else 66));ball(.12,'CFE0FF' if i%2 else 'F5D27A',x,e,seg=8)
    for i in range(28):x=P(i*math.pi/14,math.radians(60));ball(.1,'CFE0FF',x,e,seg=6)
    cone(.3,.36,.12,'1D2848',(0,0,3.5),p,seg=18);door(p,0,-3.42,2.3,c='3558A8',w=1.2);[rwin(p,q*2.0,-2.62,1.3,.46,q*.65,-.5,YL,box_c='4660B8') for q in(-1,1)];chim(p,1.7,1.0,2.5,1.0,'5E74B8')
def m_chumash(p): # חומש ענקי עומד פתוח, והדלת באמצע
    base(p,3.9)
    for q in(-1,1):
        e=E((0,.75,0),-q*.42,p=p);box(3.5,.34,5.6,'2F8F63',(q*1.75,0,3.05),e,bev=.14);box(3.25,.7,5.2,'FFFDF2',(q*1.65,-.42,3.1),e,bev=.12)
        for k in range(7):box(1.9 if k%3 else 1.5,.06,.13,'A9BDD0',(q*(1.85),-.79,5.1-k*.42),e,bev=.02)
        box(1.0,.06,.42,'2F8F63',(q*1.75,-.79,5.45),e,bev=.03) if q<0 else None
    tube([(0,.2,5.9),(0,-.35,5.5),(.05,-.6,4.6),(.2,-.7,3.7)],.12,RD,p);text('חֻמָּשׁ',1.05,'2F8F63',(0,-.62,6.35),p,depth=.12,bevel=.02);door(p,0,-.75,2.4,c='2F8F63',w=1.15);[rwin(p,q*2.4,-1.3,1.75,.42,-q*.42,0,'2F8F63',box_c='2F8F63') for q in(-1,1)];chim(p,2.6,.35,5.6,.8,'2F8F63',.8);[pot(p,q*1.25,-2.3,.9) for q in(-1,1)]
def m_sefer(p):
    base(p,3.8);box(4.3,3,4.3,'FFFAEE',(0,0,2.3),p,bev=.45);box(4.42,3.12,.75,NV,(0,0,3.75),p,bev=.2)
    for q in(-.9,0,.9):poly([(.32*math.sin(i*math.pi/6)*(1 if i%2 else .55),.32*math.cos(i*math.pi/6)*(1 if i%2 else .55)) for i in range(12)],.04,YL,p,bev=.03).location=(q*1.2,-1.6,3.75)
    for q in(-1,1):
        cone(.36,.36,5.6,WL,(q*2.55,0,2.8),p,seg=18);cone(.7,.7,.26,WD,(q*2.55,0,.75),p,seg=24);cone(.7,.7,.26,WD,(q*2.55,0,4.95),p,seg=24);ball(.52,YL,(q*2.55,0,6),p,seg=18);cone(.2,.05,.5,YL,(q*2.55,0,6.6),p,seg=12)
    cone(1.05,1.3,.95,YL,(0,0,4.9),p,seg=30);ring(p,1.32,5.4,.14,'FFE08A')
    for i in range(8):a=i*math.pi/4;ball(.21,['FF6B8A',BL,'7ED06A'][i%3],(math.cos(a)*1.32,math.sin(a)*1.32,5.62),p,seg=10)
    ball(.85,YL,(0,0,5.4),p,(1,1,.85),seg=20);ball(.2,'FFE9A8',(0,0,6.2),p,seg=10);door(p,0,-1.52);win(p,-1.45,-1.53,1.8,.85);win(p,1.45,-1.53,1.8,.85)
def m_tefilin(p): # תפילין של ראש, ענק
    base(p,3.9);K='242838';box(5.6,5.2,.55,K,(0,.1,.55),p,bev=.1);box(5.6,1.2,.8,K,(0,2.5,.75),p,bev=.2);box(4.2,4.0,4.3,K,(0,-.05,2.95),p,bev=.16)
    for x in(-1.05,0,1.05):box(.07,4.06,3.6,'10131E',(x,-.05,3.3),p,bev=0);box(.07,3.4,.06,'10131E',(x,-.05,5.1),p,bev=0)
    for i in range(12):ball(.07,'C9CFDF',(-2.5+i*.455,-2.52,.55),p,seg=6)
    text('שׁ',2.0,'4B5166',(0,-2.08,4.0),p,depth=.05,bevel=.02)
    for q in(-1,1):tube([(q*2.6,2.5,.8),(q*3.6,1.4,.5),(q*3.7,-1.2,.3),(q*2.9,-2.9,.28),(q*1.7,-3.3,.28)],.2,'1B1F2D',p)
    door(p,0,-2.1,2.2,c='4B5166',w=1.1);[rwin(p,q*1.35,-2.08,1.75,.36,0,0,'C9CFDF',box_c='4B5166') for q in(-1,1)];[pot(p,q*2.3,-3.0,.8,'4B5166') for q in(-1,1)]
def m_etrog(p):
    base(p,3.4,'A7D98A');o=ball(2.75,'FFD02E',(0,0,2.9),p,(1,1,1.2),seg=44)
    for v in o.data.vertices:n=noise.noise(v.co*3.2)+.5*noise.noise(v.co*7);v.co*=1+.035*n
    cone(.45,.16,.8,'E0B020',(0,0,6.3),p,seg=16);cone(.2,.13,.4,'8A6A3A',(0,0,6.75),p,seg=10)
    for q,a in((1,.35),(-1,-.3)):o=ball(1,GR,(q*1,0,6.45),p,(1.15,.55,.14),seg=16);o.rotation_euler.y=-q*.38
    door(p,0,-2.62,2.5)
    [rwin(p,q*1.6,-2.18,3.1,.5,q*.62,0,'FFF4DF',box_c='5CBB4C') for q in(-1,1)];chim(p,1.35,.9,5.3,.9,'5CBB4C',.8);pot(p,-2.2,-2.1,.9)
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
    rwin(p,0,-2.5,5.1,.4,0,.25,YL,fl=False);[rwin(p,q*1.2,-1.12,1.9,.34,q*.8,0,YL,box_c='9A6BE8') for q in(-1,1)];pot(p,-2.4,-1.4,1,'9A6BE8');pot(p,2.4,-1.4,1,'9A6BE8')
def m_dvash(p):
    base(p,3.5);lathe(p,[(0,.2),(2.3,.2),(2.6,.5),(2.7,1.5),(2.65,3.2),(2.35,3.9),(2.2,4.1),(0,4.1)],'FFAE2B');cone(2.55,2.5,.7,'E8743B',(0,0,4.45),p,seg=36);ring(p,2.5,4.2,.12,'FFC98A')
    for a,l in((-2.3,1.1),(-1.95,.6),(-1.1,.9),(-.75,1.4),(.3,.8),(2.6,1.2)):x,y=math.cos(a)*2.62,math.sin(a)*2.62;tube([(x*.94,y*.94,4),(x*1.02,y*1.02,3.6),(x*1.04,y*1.04,3.9-l)],.24,'FFD45A',p);ball(.32,'FFD45A',(x*1.05,y*1.05,3.85-l),p,(1,1,1.25),seg=12)
    e=E((.9,.3,4.7),p=p);tube([(0,0,0),(.55,0,1),(1.1,0,2)],.15,WL,e)
    for i in range(4):ball(.52-.05*abs(i-1.5),WL,(-.05+i*.1,0,.15+i*.2),e,(1,1,.26),seg=16)
    door(p,0,-2.64)
    for x,y,z in((-3,-1.2,4.9),(2.8,-1.6,5.4)):ball(.26,YL,(x,y,z),p,(1.3,1,1),seg=12);ball(.17,'3A2A1E',(x+.05,y,z),p,(.5,1.6,1.6),seg=10);[ball(.2,WH,(x,y+q*.16,z+.27),p,(.8,1,.2),seg=8) for q in(-1,1)]
    [rwin(p,q*1.72,-2.08,2.1,.55,q*.68,0,'FFE08A',box_c='E8743B',n=6) for q in(-1,1)];chim(p,-1.3,.8,4.7,.9,'E8743B',.8)
def m_raashan(p):
    base(p,3.5);cone(1.5,1.2,2.9,'FFD75E',(0,0,1.6),p,seg=26);cone(.42,.42,1,WD,(0,0,3.4),p,seg=14)
    box(5,3.4,3,'FF6F61',(.2,0,5.1),p,bev=.4);box(5.1,3.5,.4,YL,(.2,0,6.3),p,bev=.14);box(5.1,3.5,.4,YL,(.2,0,3.9),p,bev=.14)
    for i in range(3):box(.32,3.6,1.7,'FFF4DF',(-1.2+i*1.4,0,5.1),p,bev=.1)
    ball(.7,'8F7BF0',(-2.7,0,5.1),p,seg=18);door(p,0,-1.4,2.3,w=1.1)
    [rwin(p,.2+q*1.35,-1.72,5.1,.5,0,0,YL,box_c='8F7BF0') for q in(-1,1)];chim(p,1.8,.6,6.5,.9,'FFB347',.85);[pot(p,q*2.2,-1.7,1,'8F7BF0') for q in(-1,1)]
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
def m_shofar(p): # שופר ענקי, והפתח הרחב שלו הוא הכניסה
    base(p,4.0);pts=[(-1.2,-1.75,1.75),(-1.25,-.4,1.8),(-.9,.9,1.9),(.3,1.3,2.5),(1.6,.8,3.8),(2.1,.2,5.4),(1.9,-.2,7.0)];rr=[1.75,1.55,1.3,1.1,.85,.6,.38]
    cu=bpy.data.curves.new('sh','CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=8;cu.use_fill_caps=False;q_=cu.splines.new('NURBS');q_.points.add(6)
    for a,b,r_ in zip(q_.points,pts,rr):a.co=(*b,1);a.radius=r_
    q_.order_u=4;q_.use_endpoint_u=True;q_.resolution_u=9;cu.materials.append(mat('E3B273'));link(bpy.data.objects.new('sh',cu),p)
    e=E((-1.2,-1.75,1.75),p=p);g=E(p=e);g.rotation_euler.x=math.pi/2;ring(g,1.75,0,.15,'C58E4F');cone(1.68,1.68,.1,'7A4A28',(0,0,-.12),g,seg=36);ball(.42,'F6DDB0',(1.9,-.22,7.05),p,(1,1,.6),seg=14)
    door(p,-1.2,-1.72,2.35,c='C98A55',w=1.1)
    for x,z in((-2.2,2.05),(-.2,2.05)):rwin(p,x,-1.72,z,.3,0,0,'F6DDB0',fl=False)
    rwin(p,.55,-.05,2.5,.4,.3,0,'F6DDB0');chim(p,-1.2,.5,3.2,.8,'C58E4F',.85);pot(p,1.6,-2.2,1.1);pot(p,2.5,-1.5,.9,'4FA9F0')
def candle(p,x,y,z,h):
    cone(.85,.6,.3,YL,(x,y,z+.15),p,seg=24);cone(.2,.3,.5,YL,(x,y,z+.5),p,seg=16);cone(.55,.4,.3,YL,(x,y,z+.85),p,seg=22);cone(.33,.33,h,WH,(x,y,z+1+h/2),p,seg=20);ball(.4,'FFB02E',(x,y,z+1.55+h),p,(1,1,1.75),seg=16);ball(.22,'FFF6C2',(x,y-.28,z+1.42+h),p,(1,.6,1.6),seg=12)
def m_nerot(p): # שני פמוטי שבת ענקיים
    base(p,3.9);S_='DDE6F0'
    for q in(-1,1):
        e=E((q*1.6,0,.1),p=p);lathe(e,[(0,0),(1.5,0),(1.55,.2),(1.4,.4),(.95,.75),(.95,2.7),(.6,3.0),(.42,3.3),(.6,3.55),(.42,3.8),(.42,4.1),(.95,4.45),(1.05,4.7),(.9,4.75),(0,4.7)],S_,30)
        for z,r_ in((.3,1.5),(2.75,.96),(3.55,.6),(4.68,1.02)):ring(e,r_,z,.08,YL,25)
        cone(.5,.5,2.3,WH,(0,0,5.8),e,seg=22);[ball(.17,'FFFDF2',(math.cos(a)*.48,math.sin(a)*.48,6.6-.25*k),e,(1,1,1.6),seg=8) for k,a in enumerate((-2,-.6,1.4))];tube([(0,0,6.9),(0,0,7.25)],.06,'3A2A1E',e);ball(.5,'FFB02E',(0,0,7.75),e,(1,1,1.7),seg=16);ball(.27,'FFF6C2',(0,-.36,7.55),e,(1,.6,1.6),seg=12)
        door(e,0,-.98,1.85,c='C9A227',w=.9);rwin(e,0,-.93,2.42,.27,0,0,YL,fl=False)
    pot(p,0,-2.3,1,'C9A227')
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
def m_mezuza(p): # מזוזה ענקית, והדלת בתוכה
    base(p,3.5);e=E((0,0,0),p=p);box(2.9,2.3,7.2,NV,(0,0,3.75),e,bev=.45);box(2.1,.3,5.9,'4B6FC4',(0,-1.14,3.8),e,bev=.14)
    for z in(.55,6.95):box(3.2,2.6,.6,YL,(0,0,z),e,bev=.2)
    cone(1.0,.35,.8,YL,(0,0,7.6),e,seg=26);ball(.4,YL,(0,0,8.15),e,seg=16)
    for q in(-1,1):tube([(q*1.2,-1.22,1.1),(q*1.2,-1.22,6.4)],.1,YL,e);[ball(.15,'FFE08A',(q*1.2,-1.3,1.4+i*.98),e,seg=8) for i in range(6)]
    text('שׁ',2.1,YL,(0,-1.36,5.1),e,depth=.07,bevel=.02);door(p,0,-1.3,2.4,c='E0A92E',w=1.15);rwin(p,0,-1.32,3.5,.42,0,0,YL,box_c='E0A92E');[rwin(p,q*1.48,0,3.9,.42,q*math.pi/2,0,YL,box_c='E0A92E') for q in(-1,1)];[pot(p,q*1.9,-1.6,1,'3558A8') for q in(-1,1)];chim(p,.85,.6,7.2,.8,'4B6FC4',.75)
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
def m_kupa(p): # קופת צדקה ענקית
    base(p,3.6);box(4.5,3.6,4.9,'3F9BE8',(0,0,2.75),p,bev=.4);box(4.95,4.05,.5,YL,(0,0,5.25),p,bev=.2);box(4.95,4.05,.45,YL,(0,0,.42),p,bev=.16);box(2.3,.75,.2,NV,(0,0,5.55),p,bev=.06)
    o=cone(1.05,1.05,.26,'FFD34D',(.1,0,6.25),p,seg=32);o.rotation_euler=(math.pi/2,.12,0);o=cone(.8,.8,.3,'FFE79A',(.1,0,6.25),p,seg=28);o.rotation_euler=(math.pi/2,.12,0)
    text('צְדָקָה',1.35,WH,(0,-1.84,4.15),p,depth=.06,bevel=.015);door(p,0,-1.85,2.45,c='E0A92E');[rwin(p,q*1.5,-1.82,1.95,.42,0,0,YL,box_c='E0A92E') for q in(-1,1)];chim(p,1.75,1.0,5.4,.9,'3F9BE8',.85)
def m_lulav(p): # ארבעת המינים אגודים, ענק
    base(p,3.6)
    for k,(x,y,h) in enumerate(((0,.1,9),(-.4,.2,8.5),(.4,.2,8.5),(-.75,.1,7.7),(.75,.1,7.7))):tube([(x,y,.2),(x*1.05,y,4.5),(x*1.35,y,h)],.42-.03*k,['7CB342','8BC34A','6FA83A','9CCC65','7CB342'][k],p)
    cone(1.55,1.6,2.9,'D9B45A',(0,0,1.65),p,seg=30);[ring(p,1.6,z,.09,'B98A3A') for z in(.4,2.95,3.1)];ring(p,1.15,5.2,.12,'E9C46A');ring(p,1.0,6.3,.1,'E9C46A')
    for q in(-1,1):
        tube([(q*1.1,0,2.8),(q*1.6,0,4.4),(q*1.8,0,6.4 if q<0 else 5.9)],.1,'6B4A2C',p)
        for j in range(11):z=3.2+j*.3;x=q*(1.3+.05*j);a=j*2.1;ball(.36,['2F8F4E','3DA35C'][j%2] if q<0 else '9CCB6B',(x+math.cos(a)*.3,math.sin(a)*.3,z),p,(.75,.75,1.1) if q<0 else (.42,.42,1.6),seg=8)
    ball(1.1,'FFD93B',(2.35,-1.2,1.3),p,(.9,.9,1.12),seg=22);ball(.24,'FFD93B',(2.35,-1.2,2.55),p,seg=10);cone(.09,.09,.24,'8A6A3A',(2.35,-1.2,2.8),p,seg=8);door(p,0,-1.6,2.2,c='7FA83A',w=1.05);[rwin(p,q*1.12,-1.18,2.0,.3,q*.76,0,'FFF4DF',box_c='7FA83A') for q in(-1,1)];rwin(p,0,-.32,5.75,.3,0,0,'FFF4DF',fl=False);pot(p,-2.2,-1.5,1)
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
KP='20263A'
def kipah(p,cols=(KP,),rim='141826',seam='39415C',letter=None,tc=YL,band=None):
    e,P=cap(p,.88,(0,.12,2.735),ang=50,tilt=11,cols=cols,panels=6,rim=rim,seam=seam,rt=.036)
    if band:[ball(.045,band[i%2],P(i*math.pi/14,math.radians(40+3*(i%2))),e,seg=6) for i in range(28)]
    if letter:x=P(-math.pi/2,math.radians(20));o=text(letter,.5,tc,(x[0],x[1],x[2]+.02),e,depth=.03,bevel=0);o.rotation_euler.x=math.radians(20)
def boyb(c,v):
    def f(p):
        z=2.62;ball(.82,SK,(0,0,z),p,(1,.97,.98),seg=30);ball(.86,HB,(0,.12,z+.12),p,(1,.98,.98),seg=26)
        for i in range(6):a=-.75+i*.3;ball(.2,HB,(math.sin(a)*.62,-math.cos(a)*.56,z+.6),p,(1.1,.8,.7),seg=10)
        kipah(p)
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
def m_havdala(p): # מגדל בשמים ענקי, נר הבדלה וכוס
    base(p,3.9);S_='DDE6F0';lathe(p,[(0,.2),(1.9,.2),(1.95,.45),(1.5,.7),(1.4,.9)],S_,30);box(2.9,2.9,3.3,S_,(0,0,2.5),p,bev=.18)
    for z in(.95,4.15):box(3.2,3.2,.3,YL,(0,0,z),p,bev=.1)
    for q in(-1,1):box(.12,1.0,1.3,'7D5BD0',(q*1.45,0,2.7),p,bev=.03);[tube([(q*1.55,y,2.0),(q*1.55,y,3.4)],.05,YL,p) for y in(-.3,0,.3)]
    cone(1.75,.12,2.5,YL,(0,0,5.5),p,seg=4);ball(.2,YL,(0,0,6.85),p,seg=10);tube([(0,0,6.9),(0,0,7.7)],.05,YL,p);box(.6,.05,.36,'9B7BEF',(.33,0,7.5),p,bev=.02)
    for x in(-1.35,1.35):
        for y in(-1.35,1.35):cone(.17,.17,.7,YL,(x,y,4.6),p,seg=10);cone(.26,.02,.5,YL,(x,y,5.15),p,seg=10)
    for k,c in enumerate((WH,'6FA8FF','FFD75E')):tube([(-2.65+math.cos(k*2.094+i*.62)*.26,-.7+math.sin(k*2.094+i*.62)*.26,.2+i*.3) for i in range(15)],.24,c,p)
    ball(.42,'FFB02E',(-2.65,-.7,4.85),p,(1,1,1.7),seg=14);ball(.23,'FFF6C2',(-2.65,-1.0,4.7),p,(1,.6,1.6),seg=10)
    e=E((2.65,-.8,.15),p=p);lathe(e,[(0,0),(.7,0),(.72,.15),(.2,.35),(.18,1),(.6,1.35),(.85,2.4),(.75,2.42),(0,2.25)],S_,24);cone(.74,.74,.05,'8E2A4E',(0,0,2.33),e,seg=22)
    door(p,0,-1.47,2.2,c='7D5BD0',w=1.05);rwin(p,0,-1.47,3.35,.36,0,0,YL,box_c='7D5BD0');rwin(p,0,-.85,5.0,.26,0,-.55,WH,fl=False);chim(p,.75,.75,5.1,1.0,'9B7BEF',.7)
def heart(s,n=60):
    from shapely.geometry import Polygon
    q=[(s*math.sin(i*6.2832/n)**3,s*(13*math.cos(i*6.2832/n)-5*math.cos(i*12.5664/n)-2*math.cos(i*18.85/n)-math.cos(i*25.133/n))/16) for i in range(n)]
    g=Polygon(q).buffer(-.16*s).buffer(.3*s).buffer(-.14*s).simplify(.012*s);return list(g.exterior.coords)[:-1]
def m_lev(p):
    base(p,3.6,'F6C9D6');poly(heart(3.05),1.0,'FF5D7D',p,bev=.45).location=(0,0,3.75);poly(heart(2.5),.12,'FF8FA6',p,bev=.1).location=(0,-1.42,3.85)
    box(4.4,2.6,1.1,'FF5D7D',(0,0,.75),p,bev=.4)
    text('וְאָהַבְתָּ',1.25,WH,(0,-1.62,4.75),p,depth=.05,bevel=0);door(p,0,-1.5,2.4,c='B83A5A',w=1.15)
    for x,y,z,s in((-3,.2,6.2,.42),(3.05,-.2,6.7,.34),(2.9,.1,1.9,.3)):poly(heart(s),.08,['FF9DB5',YL,'FF9DB5'][int(s*10)%3],p,bev=.08).location=(x,y,z)
    [(poly(heart(.62),.1,WH,p,bev=.06).__setattr__('location',(q*1.45,-1.55,3.0)),poly(heart(.44),.1,WIN,p,bev=.03).__setattr__('location',(q*1.45,-1.66,3.0))) for q in(-1,1)];chim(p,1.5,.3,6.2,1.0,'FF8FA6',.85);[pot(p,q*2.4,-1.9,1,'B83A5A') for q in(-1,1)]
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
    [rwin(p,q*1.75,-1.92,2.3,.4,q*.72,0,'F0C08A',box_c='7C9A3C') for q in(1,)];rwin(p,-1.05,-1.55,4.2,.32,-.6,-.6,'F0C08A',fl=False);chim(p,1.2,.9,4.6,1.0,'C67B42',.8)
def cylY(r,l,c,loc,p,seg=36,**k):o=cone(r,r,l,c,loc,p,seg=seg,**k);o.rotation_euler.x=math.pi/2;return o
def m_talit(p): # טלית ענקית מקופלת, והדלת בתוכה
    base(p,3.9)
    for k,(w,d,z,h) in enumerate(((5.6,4.0,1.35,2.3),(5.2,3.7,3.35,1.9),(4.8,3.4,4.9,1.4))):
        box(w,d,h,'FFFDF6',(0,0,z),p,bev=.55)
        for x in(-.36,-.29,-.24,.24,.29,.36):box(w*(.055 if abs(x)==.29 else .028),d+.07,h+.05,'242C44',(x*w,0,z),p,bev=.3)
    box(2.0,3.5,.14,'E3CE8A',(0,0,5.62),p,bev=.05);[ball(.13,'FFF3CF',(-.75+.3*i,-1.4+j*.7,5.7),p,(1,1,.4),seg=8) for i in range(6) for j in range(5)]
    for q in(-1,1):
        X,Y=q*2.35,-2.05;ball(.17,'EAF1FA',(X,Y,2.3),p,seg=10);[cone(.14,.14,.15,'F6F9FD',(X,Y,2.1-j*.19),p,seg=8) for j in range(5)];[tube([(X,Y,1.3),(X+(j-1.5)*.14,Y-.05,.8),(X+(j-1.5)*.24,Y-.15,.25)],.055,WH,p) for j in range(4)]
    door(p,0,-2.03,2.45,c=NV,w=1.15);[rwin(p,q*.85,-1.88,3.5,.42,0,0,NV,box_c=NV) for q in(-1,1)];rwin(p,0,-1.72,5.0,.3,0,0,NV,fl=False);chim(p,1.5,.9,5.4,.9,'3558A8',.85)
def m_yayin(p): # בקבוק יין ענקי לקידוש, עם ענבים
    base(p,3.8,'E3C9A0');lathe(p,[(0,.2),(1.85,.2),(2.0,.5),(2.0,4.2),(1.75,4.9),(.95,5.7),(.68,6.2),(.64,7.6),(.82,7.65),(.82,8.0),(0,8.0)],'2F6B46',40);cone(.8,.8,.95,'8E2A4E',(0,0,7.65),p,seg=26);cone(2.05,2.05,1.5,'FFF4DF',(0,0,3.7),p,seg=40);ring(p,2.06,4.42,.07,YL);ring(p,2.06,2.98,.07,YL)
    text('יַיִן',1.35,'8E2A4E',(0,-2.12,3.72),p,depth=.05,bevel=0);bunch(p,-2.5,-1.1,1.75,1.25);bunch(p,2.55,-1.0,1.6,1.15,('6E3FB8','8E5BE0','5A2F9E'));door(p,0,-2.02,2.35,c='8E2A4E',w=1.1);[rwin(p,q*1.42,-1.47,1.75,.36,q*.77,0,'FFF4DF',fl=True,box_c='8E2A4E') for q in(-1,1)];rwin(p,0,-1.42,5.35,.32,0,-.75,'FFF4DF',fl=False);[ball(.2+.07*k,WH,(.15*(k%2),0,8.4+k*.45),p,seg=10) for k in range(3)]
def m_sidur(p):
    base(p,3.6);box(4.5,2.5,.4,'7A2E4A',(0,0,.42),p,bev=.1);box(4.3,2.0,5.9,'FFF8E6',(.1,.0,3.5),p,bev=.12)
    for y in(-1.12,1.12):box(4.8,.34,6.5,'A8385F',(0,y,3.5),p,bev=.14)
    box(.5,2.5,6.5,'A8385F',(-2.3,0,3.5),p,bev=.2)
    for i in range(7):box(.06,1.9,5.8,'E5D9BC',(2.24,-.02,3.5),p,bev=0) if i==0 else box(.04,.05,5.7,'D9CBA8',(2.29,-.8+i*.24,3.5),p,bev=0)
    for z in(1.0,2.3,4.7,6):box(.62,2.6,.16,YL,(-2.32,0,z),p,bev=.05)
    for x,z,w,h in((0,6.35,4,.12),(0,3.35,4,.12),(-1.95,4.85,.12,3),(1.95,4.85,.12,3)):box(w,.1,h,YL,(x,-1.3,z),p,bev=.03)
    text('סִדּוּר',1.6,YL,(0,-1.33,4.9),p,depth=.05,bevel=0);tube([(.9,.2,6.5),(1,-.3,6.9),(1.05,-1.35,6.6),(1.1,-1.45,5.9)],.09,'5CBB4C',p)
    door(p,0,-1.32,2.35,w=1.1)
    [rwin(p,q*1.5,-1.3,1.95,.4,0,0,YL,box_c=YL) for q in(-1,1)];chim(p,1.3,.3,6.6,.8,'A8385F',.85);[pot(p,q*1.6,-2.3,.9) for q in(-1,1)]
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
    rwin(p,.0,-1.02,3.6,.4,0,0,'FFF4DF',box_c='6B4A2C');pot(p,1.7,-1.9,.9);chim(p,.9,.9,6.6,.9,'9A6A40',.8)
def matza(p,r_,z,x=0,y=0,rx=0):
    e=E((x,y,z),p=p);e.rotation_euler.x=rx;cone(r_,r_,.26,'F0D49A',(0,0,0),e,seg=34)
    R2=random.Random(int(r_*100+z*10))
    for i in range(26):a=R2.random()*6.28;q=math.sqrt(R2.random())*r_*.92;ball(.16+.14*R2.random(),['C98B45','DDAE66','B87636'][i%3],(math.cos(a)*q,math.sin(a)*q,.12),e,(1,1,.22),seg=8)
    for i in range(16):a=i*.3927;ball(.16,'E3BE7A',(math.cos(a)*r_,math.sin(a)*r_,0),e,(1,1,.9),seg=8)
def m_pesach(p): # מצה עגולה ענקית
    base(p,3.8);box(3.6,1.8,.8,WL,(0,.1,.6),p,bev=.2);e=E((0,.0,3.75),p=p);e.rotation_euler.x=math.pi/2;cone(3.2,3.2,.75,'F0D49A',(0,0,0),e,seg=48);R2=random.Random(5)
    for i in range(60):a=R2.random()*6.28;q=math.sqrt(R2.random())*2.9;ball(.13+.2*R2.random(),['C98B45','DDAE66','B87636','E3BE7A'][i%4],(math.cos(a)*q,math.sin(a)*q,.37),e,(1,1,.22),seg=8)
    for i in range(30):a=i*.2094;ball(.32,'E9C684' if i%2 else 'E0B56C',(math.cos(a)*3.15,math.sin(a)*3.15,0),e,(1,1,1.1),seg=8)
    door(p,0,-.42,2.5,c='B87636',w=1.2);[rwin(p,q*1.65,-.42,3.6,.5,0,0,WH,box_c='B87636') for q in(-1,1)];rwin(p,0,-.42,5.4,.36,0,0,WH,fl=False);chim(p,1.75,0,6.2,1.0,'C98B45',.85);pot(p,-2.3,-1.4,1,'4FA9F0');e=E((2.5,-1.5,.15),p=p);lathe(e,[(0,0),(.6,0),(.6,.13),(.17,.3),(.16,.85),(.55,1.1),(.75,2),(.65,2.02),(0,1.85)],'DDE6F0',22);cone(.64,.64,.05,'8E2A4E',(0,0,1.93),e,seg=20)
def m_shma(p): # סידור ענקי פתוח לקריאת שמע, עם ירח וכוכבים
    base(p,3.9);box(6.4,1.6,.7,NV,(0,.5,.5),p,bev=.2)
    for q in(-1,1):
        e=E((0,.55,0),-q*.26,p=p);box(3.3,.3,5.2,'2B3F8F',(q*1.65,.1,3.4),e,bev=.13);box(3.05,.55,4.8,'FFFBEF',(q*1.55,-.28,3.45),e,bev=.12)
        for k in range(5):box(1.9 if k%3 else 1.4,.06,.14,'B9C3DE',(q*1.6,-.57,3.75-k*.42),e,bev=.02)
    text('שְׁמַע',2.1,NV,(0,-.42,5.0),p,depth=.05,bevel=0)
    ball(1.0,'FFE9A0',(2.0,.6,7.0),p,seg=26);[ball(r_,'F3D27A',(2.0+x,.6-.93*math.sqrt(max(0,1-x*x-z*z)),7.0+z),p,(1,.3,1),seg=10) for x,z,r_ in((-.35,.3,.2),(.3,-.2,.26))]
    for x,z,q in((-2.2,6.9,1),(-.9,7.3,.8),(.4,6.8,.7)):
        t=.42*q;poly([(t*math.sin(i*math.pi/5)*(1 if i%2==0 else .5),t*math.cos(i*math.pi/5)*(1 if i%2==0 else .5)) for i in range(10)],.06,'FFE07A',p,bev=.05).location=(x,.3,z)
    door(p,0,-.5,2.4,c='39509A',w=1.15);[rwin(p,q*2.35,-.72,1.95,.42,-q*.26,0,'2B3F8F',box_c='2B3F8F') for q in(-1,1)];chim(p,-2.6,.6,5.7,.8,'4660B8',.8);[pot(p,q*1.3,-2.2,.9,'4660B8') for q in(-1,1)]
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
# --- ארון הבגדים של הילד: ראש, גוף, זרוע, רגל וכובעים בנפרד ---
def bhead(p):
    z=2.62;ball(.82,SK,(0,0,z),p,(1,.97,.98),seg=30);ball(.86,HB,(0,.12,z+.12),p,(1,.98,.98),seg=26)
    for i in range(6):a=-.75+i*.3;ball(.2,HB,(math.sin(a)*.62,-math.cos(a)*.56,z+.6),p,(1.1,.8,.7),seg=10)
    face(p,z)
    for q in(-1,1):tube([(q*.77,-.22,z-.02),(q*.84,-.28,z-.3),(q*.76,-.28,z-.5),(q*.82,-.26,z-.68)],.085,HB,p)
def ghead(p):
    z=2.62;ball(.82,SK,(0,0,z),p,(1,.97,.98),seg=30);ball(.9,HB,(0,.14,z+.1),p,(1,.97,1),seg=26)
    for i in range(7):a=-.9+i*.3;ball(.24,HB,(math.sin(a)*.66,-math.cos(a)*.55,z+.55),p,(1.1,.7,.8),seg=10)
    face(p,z)
    for q in(-1,1):
        for k in range(4):ball(.24-.03*k,HB,(q*(.88+.03*k),.1,z-.28-k*.3),p,(1,1,.95),seg=12)
        ball(.13,YL,(q*.97,.05,z-1.36),p,seg=10)
def tzit(p):
    for x in(-.52,.52):
        for y in(-.3,.3):
            for k in range(3):tube([(x+(k-1)*.05,y,1),(x+(k-1)*.09,y,.7),(x+(k-1)*.12,y,.42)],.022,WH,p)
def bbody(c,kind=''):
    def f(p):
        pt='39456B' if kind!='suit' else '20263A';cone(.62,.44,1.2,c,(0,0,1.42),p,seg=24);ball(.46,c,(0,0,1.94),p,(1.15,.95,.55),seg=18);cone(.635,.62,.3,pt,(0,0,.92),p,seg=24);tzit(p)
        if kind=='suit':
            cone(.675,.47,1.0,c,(0,.02,1.42),p,seg=24);poly([(-.24,0),(.24,0),(.05,-.85),(-.05,-.85)],.03,WH,p,bev=.03).location=(0,-.47,2.03);poly([(-.07,0),(.07,0),(.1,-.5),(0,-.62),(-.1,-.5)],.03,'2E7FC2',p,bev=.02).location=(0,-.54,1.98)
            for q in(-1,1):o=poly([(0,0),(q*.24,-.05),(q*.05,-.8)],.03,'2E3650',p,bev=.02);o.location=(q*.13,-.52,2.0)
            [ball(.05,YL,(.02,-.66-.02*i,1.12-i*.18),p,seg=8) for i in range(2)]
        elif kind=='stripe':
            for k,z in enumerate((1.0,1.25,1.5,1.75)):cone(.62-.15*(z-.82)/1.2*1.02+.02,.6-.15*(z-.82)/1.2*1.02+.02,.13,[YL,WH][k%2],(0,0,z),p,seg=24)
            tube([(math.cos(i*.524)*.4,math.sin(i*.524)*.36,2.12) for i in range(13)],.075,WH,p)
        elif kind=='coat':
            cone(.78,.5,1.45,c,(0,0,1.3),p,seg=26);[ball(.07,WH,(0,-.62-.1*i,1.75-i*.33),p,seg=8) for i in range(4)];[box(.3,.08,.26,'F2A92B',(q*.36,-.62,1.05),p,bev=.03) for q in(-1,1)];tube([(math.cos(i*.524)*.45,.05+math.sin(i*.524)*.42,2.1) for i in range(13)],.12,'F2A92B',p)
        elif kind=='vest':
            cone(.68,.51,.98,'2F6FB8',(0,.02,1.4),p,seg=24);poly([(-.2,0),(.2,0),(0,-.62)],.03,WH,p,bev=.03).location=(0,-.48,2.03);[ball(.05,YL,(0,-.55-.035*i,1.36-i*.2),p,seg=8) for i in range(3)]
        elif kind=='jacket':
            cone(.71,.53,1.02,'8A5A33',(0,.02,1.38),p,seg=24);poly([(-.17,0),(.17,0),(.12,-.95),(-.12,-.95)],.03,WH,p,bev=.03).location=(0,-.53,2.0);[box(.24,.08,.2,'6B4424',(q*.36,-.56,1.12),p,bev=.03) for q in(-1,1)];tube([(math.cos(i*.524)*.42,.04+math.sin(i*.524)*.39,2.1) for i in range(13)],.1,'F0DFC0',p)
        elif kind=='dubon':
            [ball(.8-.06*k,c,(0,.02,.98+k*.33),p,(1,.94,.3),seg=22) for k in range(4)];tube([(0,-.72,.9),(0,-.72,1.4),(0,-.55,1.98)],.035,WH,p);tube([(math.cos(i*.524)*.5,.06+math.sin(i*.524)*.46,2.13) for i in range(13)],.15,'F6E7CB',p)
        elif kind=='pj':
            for i in range(12):a=i*.5236;ball(.075,[YL,WH][i%2],(math.cos(a)*(.6-.05*(i%3)),math.sin(a)*(.6-.05*(i%3)),1.15+.27*(i%3)),p,(1,1,1),seg=6)
            poly([(-.24,.0),(.24,0),(0,-.2)],.03,WH,p,bev=.03).location=(0,-.44,2.04);[ball(.05,WH,(0,-.52-.045*i,1.72-i*.25),p,seg=8) for i in range(3)]
        elif kind=='zip':
            cone(.68,.51,1.02,c,(0,.02,1.4),p,seg=24);tube([(0,-.67,.9),(0,-.58,1.45),(0,-.48,1.98)],.04,'DDE6F0',p);box(.09,.06,.2,YL,(0,-.6,1.5),p,bev=.02);ball(.46,c,(0,.36,2.1),p,(1.15,.7,.6),seg=16);[tube([(q*.13,-.47,1.98),(q*.15,-.56,1.65)],.03,WH,p) for q in(-1,1)];box(.7,.1,.3,'2F8F63',(0,-.63,1.1),p,bev=.05)
        elif kind=='lvush':
            [tube([(q*.24,-.44,2.05),(q*.27,-.56,1.5),(q*.3,-.64,.98)],.05,'20263A',p) for q in(-1,1)];poly([(-.24,0),(-.03,-.1),(-.24,-.2)],.04,'E2394A',p,bev=.02).location=(0,-.47,2.08);poly([(.24,0),(.03,-.1),(.24,-.2)],.04,'E2394A',p,bev=.02).location=(0,-.47,2.08);[ball(.05,YL,(0,-.5-.05*i,1.75-i*.27),p,seg=8) for i in range(3)]
        elif kind=='robe':
            cone(1.0,.5,1.75,c,(0,.06,1.16),p,seg=28);tube([(math.cos(i*.2618)*1.0,.06+math.sin(i*.2618)*1.0,.32) for i in range(25)],.12,WH,p);tube([(math.cos(i*.524)*.5,.02+math.sin(i*.524)*.46,2.08) for i in range(13)],.15,WH,p);tube([(0,-.5,2.0),(0,-.75,1.2),(0,-.98,.4)],.09,WH,p)
            [ball(.06,'2B2440',(math.cos(i*.785)*1.08,.06+math.sin(i*.785)*1.08,.36),p,seg=6) for i in range(8)];[ball(.09,YL,(q*.5,-.62,1.2+.4*k),p,seg=8) for q in(-1,1) for k in range(2)]
        else:
            poly([(-.2,.0),(.2,0),(0,-.24)],.03,WH,p,bev=.03).location=(0,-.44,2.02);[ball(.055,WH,(0,-.5-.05*i,1.75-i*.27),p,seg=8) for i in range(3)]
    return f
def gbody(c,v=YL,kind=''):
    def f(p):
        cone(1.08,.42,1.75,c,(0,0,1.18),p,seg=30);ball(.45,c,(0,0,1.95),p,(1.1,.95,.5),seg=18);tube([(math.cos(i*math.pi/12)*1.07,math.sin(i*math.pi/12)*1.07,.36) for i in range(25)],.075,WH if kind!='robe' else YL,p);tube([(math.cos(i*math.pi/12)*.68,math.sin(i*math.pi/12)*.68,1.42) for i in range(25)],.065,v,p)
        if kind=='robe':
            tube([(math.cos(i*.524)*.5,.02+math.sin(i*.524)*.46,2.08) for i in range(13)],.15,WH,p);tube([(math.cos(i*.2618)*1.1,math.sin(i*.2618)*1.1,.34) for i in range(25)],.13,WH,p);[ball(.09,YL,(math.cos(a)*(.98-.36*k),math.sin(a)*(.98-.36*k),.75+.6*k),p,seg=8) for k in range(2) for a in(-2.2,-1.57,-.94)]
        else:
            for q in(-1,1):ball(.2,WH,(q*.17,-.36,2.06),p,(1,.4,.6),seg=12)
            if kind=='flowers':
                for i in range(18):
                    a=i*2.4;h=.5+.16*(i%5);r_=1.08-.37*(h-.3)+.02
                    for k in range(5):ball(.06,[WH,'FF8FB0'][i%2],(math.cos(a)*r_+.07*math.cos(k*1.257)*-math.sin(a),math.sin(a)*r_+.07*math.cos(k*1.257)*math.cos(a),h+.07*math.sin(k*1.257)),p,seg=6)
            elif kind in('vest','jacket','dubon','zip','suit','blouse','pj'):
                T=dict(vest='2F6FB8',jacket='8A5A33',dubon='E2574C',zip='3DB87A',suit='20263A',blouse=WH,pj=None)[kind]
                if T and kind!='dubon':cone(.75,.47,.78,T,(0,0,1.7),p,seg=28);ball(.47,T,(0,.0,1.97),p,(1.1,.95,.5),seg=18)
                if kind=='dubon':[ball(.86-.09*k,T,(0,0,1.15+k*.3),p,(1,.95,.3),seg=22) for k in range(4)];tube([(math.cos(i*.524)*.48,.04+math.sin(i*.524)*.44,2.13) for i in range(13)],.15,'F6E7CB',p);tube([(0,-.79,1.0),(0,-.7,1.5),(0,-.52,1.98)],.035,WH,p)
                if kind in('vest','suit','blouse'):[ball(.05,YL,(0,-.5-.1*i,1.8-i*.25),p,seg=8) for i in range(3)]
                if kind=='jacket':tube([(math.cos(i*.524)*.42,.04+math.sin(i*.524)*.39,2.12) for i in range(13)],.1,'F0DFC0',p);[box(.24,.08,.2,'6B4424',(q*.38,-.66,1.25),p,bev=.03) for q in(-1,1)]
                if kind=='zip':tube([(0,-.81,1.03),(0,-.64,1.5),(0,-.47,1.98)],.04,'DDE6F0',p);ball(.46,T,(0,.36,2.1),p,(1.15,.7,.6),seg=16);box(.09,.06,.2,YL,(0,-.68,1.45),p,bev=.02)
                if kind=='pj':[ball(.08,[YL,WH][i%2],(math.cos(i*2.4)*(1.05-.37*(.2+.2*(i%5))),math.sin(i*2.4)*(1.05-.37*(.2+.2*(i%5))),.5+.2*(i%5)),p,seg=6) for i in range(20)]
            elif kind=='shabbat':[ball(.05,YL,(0,-.47-.05*i,1.8-i*.2),p,seg=8) for i in range(3)];[tube([(math.cos(i*math.pi/12)*R_,math.sin(i*math.pi/12)*R_,z) for i in range(25)],.05,YL,p) for R_,z in((.96,.62),(.9,.78))]
            else:[ball(.09,WH,(math.cos(i*math.pi/4+.2)*.93,math.sin(i*math.pi/4+.2)*.93,.75),p,seg=8) for i in range(8)]
    return f
def hbow(c):
    def f(p):
        for q in(-1,1):o=ball(.27,c,(q*.27,-.26,3.53),p,(1,.5,.75),seg=12);o.rotation_euler.y=q*.35
        ball(.12,YL,(0,-.33,3.51),p,seg=10)
    return f
def hcrown(p): # כתר האותיות
    n=30;R_=.66;Z=3.22;Y=.06
    for i in range(n):a=i*6.2832/n;box(.17,.08,.36,YL,(math.cos(a)*R_,Y+math.sin(a)*R_,Z),p,bev=.02,rot=a+math.pi/2)
    ring_=lambda z,t,c:tube([(math.cos(i*.2094)*R_,Y+math.sin(i*.2094)*R_,z) for i in range(31)],t,c,p)
    ring_(Z-.18,.06,'FFE08A');ring_(Z+.17,.05,'FFE08A')
    for k,(ch,c) in enumerate(zip('אבגדהו',('FF5D7D','4FA9F0','5CBB4C','9B7BEF','FF9A4D','2EC4B6'))):
        a=-math.pi/2-k*math.pi/3;o=text(ch,.62,c,(math.cos(a)*(R_+.05),Y+math.sin(a)*(R_+.05),Z+.42),p,depth=.09,bevel=.02);o.rotation_euler.z=a+math.pi/2
        b=a+math.pi/6;ball(.1,['FF5D7D','4FA9F0'][k%2],(math.cos(b)*R_,Y+math.sin(b)*R_,Z+.32),p,seg=10)
def hkasket(p): # כובע קסקט
    cap(p,.98,(0,.1,2.78),ang=62,tilt=8,cols=('3B4A6B','34425F'),panels=8,rim='2A3650',seam=None,rt=.05,sc=(1.06,1.08,.86));ball(.09,'2A3650',(0,.0,3.66),p,(1,1,.5),seg=8)
    o=ball(.62,'2A3650',(0,-.74,3.1),p,(1,.72,.1),seg=20);o.rotation_euler.x=.22
def hwreath(p):
    for i in range(20):
        a=i*.314;x,y=math.cos(a)*.8,.1+math.sin(a)*.78;ball(.12,GR,(x,y,3.12),p,(1.2,1.2,.7),seg=8)
        if i%2==0:[ball(.085,['FF8FB0',WH,YL,'9B7BEF'][(i//2)%4],(x*1.06+.1*math.cos(k*1.257)*-math.sin(a),.1+(y-.1)*1.06+.1*math.cos(k*1.257)*math.cos(a),3.16+.1*math.sin(k*1.257)),p,seg=6) for k in range(5)];ball(.06,'FFB31F',(x*1.13,.1+(y-.1)*1.13,3.16),p,seg=6)
def hkeshet(p):
    tube([(math.cos(a)*.93,.0,2.72+math.sin(a)*.93) for a in[math.pi*k/12 for k in range(13)]],.085,'9B7BEF',p)
    for k in range(6):a=.75+.2*0;x,z=math.cos(.95)*.98,2.72+math.sin(.95)*.98;ball(.13,'FF8FB0',(x+.13*math.cos(k*1.047),-.1,z+.13*math.sin(k*1.047)),p,(1,.6,1),seg=8)
    ball(.09,YL,(math.cos(.95)*.98,-.19,2.72+math.sin(.95)*.98),p,seg=8)
def xglass(p):
    for q in(-1,1):tube([(q*.28+math.cos(i*.524)*.24,-.86,2.66+math.sin(i*.524)*.24) for i in range(13)],.035,'E2394A',p);tube([(q*.5,-.84,2.7),(q*.74,-.5,2.72),(q*.82,.0,2.7)],.03,'E2394A',p)
    tube([(-.06,-.87,2.7),(0,-.9,2.73),(.06,-.87,2.7)],.035,'E2394A',p)
def xbag(p):
    box(.95,.5,1.05,'FF7A4D',(0,.66,1.5),p,bev=.2);box(.7,.2,.5,'FFB347',(0,.96,1.32),p,bev=.1);tube([(-.15,.68,2.02),(0,.7,2.15),(.15,.68,2.02)],.05,'B8502A',p);ball(.07,YL,(0,1.07,1.5),p,seg=8)
    for q in(-1,1):tube([(q*.34,.5,1.98),(q*.42,.0,2.16),(q*.4,-.42,1.85),(q*.44,-.46,1.4),(q*.5,.35,1.12)],.065,'B8502A',p)
def leg2(c,kind):
    def f(p):
        tube([(0,0,.05),(0,0,-.45),(0,0,-.85)],.18,c,p)
        if kind=='boot':cone(.25,.235,.45,'FFC93A',(0,-.02,-.68),p,seg=16);ball(.29,'FFC93A',(0,-.12,-.92),p,(.88,1.4,.62),seg=16);box(.44,.72,.1,'E2A21F',(0,-.1,-1.03),p,bev=.04)
        elif kind=='run':ball(.28,'F0465A',(0,-.12,-.92),p,(.86,1.42,.64),seg=16);box(.44,.76,.12,WH,(0,-.11,-1.02),p,bev=.05);[box(.24,.05,.045,WH,(0,-.24-.1*i,-.76-.03*i),p,bev=.01) for i in range(3)]
        elif kind=='sandal':ball(.24,SK if c!='FFFFFF' else WH,(0,-.12,-.94),p,(.85,1.35,.5),seg=16);box(.44,.76,.1,'8A5A33',(0,-.11,-1.03),p,bev=.04);[tube([(-.22,y,-.98),(0,y-.02,-.79),(.22,y,-.98)],.045,'B9743C',p) for y in(-.3,-.08)]
        elif kind=='croc':ball(.3,'4FA9F0',(0,-.13,-.92),p,(.9,1.4,.66),seg=16);box(.5,.8,.12,'2E7FC2',(0,-.12,-1.02),p,bev=.05);[ball(.04,'20507F',(x,y,-.735-.04*abs(x)*4+(.02 if y>-.2 else -.03)),p,seg=6) for x in(-.1,0,.1) for y in(-.18,-.32)]
        else:ball(.27,'20263A',(0,-.12,-.93),p,(.85,1.4,.62),seg=16);box(.42,.7,.1,'3A4157',(0,-.1,-1.03),p,bev=.04);ball(.1,'FFE9A8',(0,-.36,-.86),p,(1,.6,.5),seg=8)
    return f
W={'bhead':bhead,'ghead':ghead}
for k,(c,kd) in dict(blue=(BL,''),green=('3DB87A',''),stripe=('F0563F','stripe'),suit=('20263A','suit'),coat=('FFC93A','coat'),robe=('7A3FC0','robe'),white=('FFFFFF',''),vest=('FFFFFF','vest'),jacket=('8A5A33','jacket'),dubon=('E2574C','dubon'),pj=('8FCBF5','pj'),zip=('3DB87A','zip'),lvush=('FFFFFF','lvush')).items():W['bb_'+k]=bbody(c,kd);W['ba_'+k]=arm(c)
for k,(c,v,kd) in dict(pink=('FF7FA6',YL,''),purple=(PU,YL,''),sky=('5CC4F0','FF8FB0','flowers'),shabbat=('33457F',YL,'shabbat'),coat=('FFC93A','F2A92B',''),robe=('D9447C',YL,'robe'),blouse=('33457F',YL,'blouse'),vest=('FFFFFF','2F6FB8','vest'),jacket=('F2C14E','8A5A33','jacket'),dubon=('5B7FC4',YL,'dubon'),pj=('B9A3F2',WH,'pj'),zip=('33457F',YL,'zip'),suit=('20263A',YL,'suit')).items():W['gb_'+k]=gbody(c,v,kd);W['ga_'+k]=arm(c)
for k in('dress','run','boot','sandal','croc'):W['bl_'+k]=leg2('39456B',k);W['gl_'+k]=leg2('FFFFFF',k)
W['h_black']=kipah;W['h_navy']=lambda p:kipah(p,('2F5FC4','F7FAFF'),'1F4596','DCE7FF');W['h_alef']=lambda p:kipah(p,('2B3F8F',),'E8B93A','4660B8','א');W['h_color']=lambda p:kipah(p,('E2394A','FFC93A','3DB87A','4FA9F0','9B7BEF','FF9A4D'),'20263A',None)
W['h_crown']=hcrown;W['h_kasket']=hkasket;W['h_bow']=hbow('FF5D8F');W['h_bow2']=hbow('4FA9F0');W['h_wreath']=hwreath;W['h_keshet']=hkeshet;W['x_glass']=xglass;W['x_bag']=xbag
# --- אביזרים: אותיות (רשימה: content/shop/clothing-by-letter.json) ---
def rg(p,rx,ry,z,t,c,y0=0,n=25):tube([(math.cos(i*6.2832/(n-1))*rx,y0+math.sin(i*6.2832/(n-1))*ry,z) for i in range(n)],t,c,p)
def nscarf(p):
    [rg(p,.52,.48,z,.13,c,-.02) for z,c in((2.02,'E2574C'),(2.16,'FFC93A'))];tube([(.2,-.5,2.05),(.27,-.66,1.7),(.28,-.72,1.15)],.13,'E2574C',p);[tube([(.2+k*.07,-.72,1.1),(.2+k*.07,-.74,.95)],.025,'FFC93A',p) for k in range(3)];rg(E((.28,-.71,1.3),p=p),.14,.14,0,.04,'FFC93A',n=13)
def nsudar(p):
    for a in range(13):t=-2.6+a*.4333;ball(.24,['9B7BEF','B79CF5'][a%2],(math.sin(t)*.62,-math.cos(t)*-.5 if 0 else .02+math.cos(t)*.5,1.98-.05*abs(a-6)),p,(1,1,.7),seg=10)
    for q in(-1,1):tube([(q*.25,-.5,1.95),(q*.16,-.7,1.6),(q*.22,-.76,1.25)],.1,'9B7BEF',p)
    ball(.13,YL,(0,-.6,1.8),p,seg=8)
def ntie(p):poly([(-.09,0),(.09,0),(.07,-.14),(-.07,-.14)],.04,'C23A4B',p,bev=.02).location=(0,-.56,2.03);o=poly([(-.06,0),(.06,0),(.13,-.62),(0,-.78),(-.13,-.62)],.035,'E2394A',p,bev=.02);o.location=(0,-.59,1.89);o.rotation_euler.x=math.pi/2-.16;[box(.2,.03,.05,YL,(0,-.68-.05*k,1.62-k*.2),p,bev=.01,rot=0) for k in range(2)]
def nchain(p):
    for i in range(13):a=math.pi+i*math.pi/12;ball(.075,['FF8FB0',WH,YL][i%3],(math.cos(a)*.46,-.38-.2*math.sin(i*math.pi/12),2.04-.26*math.sin(i*math.pi/12)),p,seg=8)
    poly(heart(.14),.04,'E2394A',p,bev=.03).location=(0,-.66,1.68)
def wbelt(R_,z,av):
    def f(p):
        if av:[rg(p,R_,R_*.97,z+.09*k,.075,c) for k,c in enumerate(('E2394A',YL,'E2394A'))];[tube([(q*.05-.12,-R_-.04,z),(q*.09-.14,-R_-.1,z-.3),(q*.1-.16,-R_-.12,z-.55)],.055,'E2394A',p) for q in(-1,1)];ball(.13,YL,(-.12,-R_-.05,z+.07),p,seg=8)
        else:cone(R_+.03,R_+.02,.17,'5A3A22',(0,0,z+.03),p,seg=26);box(.27,.08,.24,YL,(0,-R_-.03,z+.03),p,bev=.03);box(.14,.1,.11,'5A3A22',(0,-R_-.04,z+.03),p,bev=.01)
    return f
def otalit(c,st,L):
    def f(p):
        for y,rr in((-1,.0),(1,.0)):
            for z,w,yy in((1.15,1.02,.665),(1.45,.98,.61),(1.75,.9,.545)):box(w,.09,.33,c,(0,y*yy,z),p,bev=.04)
            for z in(1.08,1.2):box(1.03,.1,.045,st,(0,y*.675,z),p,bev=.01)
            for x in(-.44,.44):
                [ball(.045,WH,(x,y*.72,1.0-k*.07),p,seg=6) for k in range(3)];[tube([(x+k*.03,y*.72,.8),(x+k*.06,y*.74,.62),(x+k*.08,y*.75,L)],.024,WH,p) for k in(-1,0,1)]
        for x in(-.33,.33):tube([(x,-.5,1.85),(x*1.1,-.3,2.17),(x*1.1,.3,2.17),(x,.5,1.85)],.1,c,p)
    return f
def rwatch(p):cone(.2,.2,.09,'2E7FC2',(0,-.05,-.76),p,seg=16);o=cone(.12,.12,.08,YL,(0,-.25,-.76),p,seg=16);o.rotation_euler.x=math.pi/2;o=cone(.09,.09,.1,WH,(0,-.26,-.76),p,seg=14);o.rotation_euler.x=math.pi/2;box(.015,.02,.07,NV,(0,-.32,-.74),p,bev=0);box(.05,.02,.015,NV,(.02,-.32,-.76),p,bev=0)
def ssock(p):[cone(.205-.005*k,.205-.005*k,.09,[RD,WH][k%2],(0,0,-.46-k*.085),p,seg=16) for k in range(5)]
def ipurse(p):box(.62,.24,.46,'D9447C',(0,-.05,-.28),p,bev=.09);box(.64,.26,.12,'B52F63',(0,-.05,-.1),p,bev=.05);ball(.06,YL,(0,-.2,-.16),p,seg=8);tube([(-.24,-.05,-.08),(0,-.05,.16),(.24,-.05,-.08)],.035,YL,p)
def ibottle(p):cone(.2,.2,.62,'4FC3F0',(0,-.08,.05),p,seg=16);cone(.2,.1,.16,'4FC3F0',(0,-.08,.44),p,seg=16);cone(.12,.12,.14,'E2574C',(0,-.08,.57),p,seg=12);cone(.21,.21,.2,WH,(0,-.08,.02),p,seg=16)
def ihadas(p):
    for x in(-.12,0,.12):
        tube([(0,-.05,-.25),(x*.6,-.05,.3),(x*1.6,-.05,.95)],.03,'7A4A28',p)
        for k in range(5):[ball(.09,['2F8F4E','3DA35C'][k%2],(x*(.5+.25*k)+q*.09,-.05,.15+k*.18),p,(1,.5,1.2),seg=6) for q in(-1,1)]
def ilulav(p):
    for x,h in((0,2.1),(-.05,1.95),(.05,1.95)):tube([(x,-.05,-.4),(x,-.05,.8),(x*1.8,-.05,h)],.055,['8BC34A','7CB342','9CCC65'][int(abs(x)*20)+(x>0)],p)
    for q in(-1,1):[ball(.09,'2F8F4E' if q<0 else '9CCB6B',(q*(.15+.02*k),-.05,.2+k*.17),p,(.8,.6,1.3),seg=6) for k in range(6)]
    cone(.12,.13,.4,'D9B45A',(0,-.05,-.05),p,seg=10)
def iumb(p):
    e=E((-.3,0,0),p=p);tube([(.3,-.05,-.35),(.3,-.05,1.2),(0,-.05,2.1),(0,-.05,3.1)],.045,'8A5A33',e);tube([(.3,-.05,-.33),(.3,-.17,-.45),(.3,-.28,-.35)],.05,'E2394A',e)
    for k in range(8):
        me=bpy.data.meshes.new('u');v=[];f=[]
        for j in range(6):
            for i in range(4):a=(k+i/3)*math.pi/4;t=j/5*1.12;rr=1.55*math.sin(t);v.append((math.cos(a)*rr,-.05+math.sin(a)*rr,2.05+1.2*math.cos(t)-(.08*math.sin(i/3*math.pi) if j==5 else 0)*-1))
        for j in range(5):
            for i in range(3):q=j*4+i;f+=[(q,q+4,q+5,q+1)]
        n0=len(v);v+=[(x,y,z-.03) for x,y,z in v];f+=[tuple(n0+i for i in reversed(g)) for g in f[:15]];me.from_pydata(v,[],f);me.materials.append(mat([RD,YL][k%2]));[setattr(g,'use_smooth',True) for g in me.polygons];link(bpy.data.objects.new('u',me),e)
    ball(.08,YL,(0,-.05,3.3),e,seg=8)
def istick(p):tube([(0,-.05,.55),(0,-.05,-.3),(0,-.05,-.98)],.055,'8A5A33',p);tube([(0,-.05,.5),(0,-.12,.72),(0,-.3,.72),(0,-.38,.56)],.06,'8A5A33',p);[rg(E((0,-.05,z),p=p),.06,.06,0,.03,YL,n=9) for z in(.4,-.85)]
def icompass(p):
    e=E((0,-.2,.05),p=p);e.rotation_euler.x=.5;g=E(p=e);g.rotation_euler.x=math.pi/2;cone(.3,.3,.12,YL,(0,0,0),g,seg=22);cone(.24,.24,.14,WH,(0,0,0),g,seg=22);poly([(-.05,0),(.05,0),(0,.2)],.02,'E2394A',e,bev=.01).location=(0,-.09,0);poly([(-.05,0),(.05,0),(0,-.2)],.02,NV,e,bev=.01).location=(0,-.09,0);ball(.07,YL,(0,0,.34),e,seg=8)
def ibino(p):
    for q in(-1,1):o=cone(.15,.12,.46,'2E3650',(q*.17,-.22,.06),p,seg=14);o.rotation_euler.x=math.pi/2;o=cone(.16,.16,.08,'5A6484',(q*.17,-.44,.06),p,seg=14);o.rotation_euler.x=math.pi/2;o=cone(.12,.12,.1,'9FE3FF',(q*.17,-.45,.06),p,seg=14);o.rotation_euler.x=math.pi/2
    box(.2,.2,.1,YL,(0,-.2,.08),p,bev=.03)
def ibook(p):e=E((0,-.2,.12),p=p);e.rotation_euler.x=-.25;box(.62,.16,.8,'FFF8E6',(.02,0,0),e,bev=.03);[box(.68,.05,.86,'3558A8',(0,y,0),e,bev=.02) for y in(-.1,.1)];box(.07,.24,.86,'3558A8',(-.33,0,0),e,bev=.03);poly([(.16*math.sin(i*math.pi/5)*(1 if i%2==0 else .5),.16*math.cos(i*math.pi/5)*(1 if i%2==0 else .5)) for i in range(10)],.02,YL,e,bev=.01).location=(.03,-.14,.05)
def itorch(p):
    tube([(0,-.05,.0),(0,-.05,-.2)],.035,NV,p);cone(.23,.26,.1,NV,(0,-.05,-.75),p,seg=14);cone(.19,.21,.4,'FFE99A',(0,-.05,-.5),p,seg=14);[tube([(math.cos(a)*.22,-.05+math.sin(a)*.22,-.72),(math.cos(a)*.2,-.05+math.sin(a)*.2,-.28)],.025,NV,p) for a in(.8,2.4,3.9,5.5)];cone(.26,.06,.17,NV,(0,-.05,-.22),p,seg=14);rg(E((0,-.05,.02),p=p),.1,.03,0,.03,YL,n=11)
def iraash(p):tube([(0,-.05,-.3),(0,-.05,.45)],.06,'A8703F',p);box(.72,.3,.32,RD,(.14,-.05,.5),p,bev=.05);[box(.75,.32,.06,YL,(.14,-.05,z),p,bev=.02) for z in(.33,.67)];ball(.09,'9B7BEF',(0,-.05,-.32),p,seg=8)
def itote(p):box(.72,.26,.68,'3DB87A',(0,-.05,-.52),p,bev=.08);box(.74,.28,.14,'2F8F63',(0,-.05,-.8),p,bev=.05);tube([(-.22,-.05,-.2),(-.16,-.05,.05),(.16,-.05,.05),(.22,-.05,-.2)],.04,'2F8F63',p);poly(heart(.17),.03,YL,p,bev=.02).location=(0,-.21,-.48)
for k,f_ in dict(n_scarf=nscarf,n_sudar=nsudar,n_tie=ntie,n_chain=nchain,b_belt=wbelt(.7,1.02,0),g_belt=wbelt(.74,1.36,0),b_avnet=wbelt(.72,1.0,1),g_avnet=wbelt(.76,1.34,1),o_talit=otalit('FFFDF6','2E3345',.3),o_tzitzit=otalit('F6EBD0','20263A',.16),r_watch=rwatch,s_sock=ssock,i_purse=ipurse,i_bottle=ibottle,i_hadas=ihadas,i_lulav=ilulav,i_umb=iumb,i_stick=istick,i_compass=icompass,i_bino=ibino,i_book=ibook,i_torch=itorch,i_raash=iraash,i_tote=itote).items():W[k]=f_
LIMB={'boyleg','girlleg'}|{'boyarm'+k for k in BC}|{'girlarm'+k for k in GC}
# --- רחוב השוק: כל חנות היא חפץ ענק ---
def awn(p,w,y,z,c,d=1.3):
    n=int(w/.62)
    for i in range(n):
        x=-w/2+w*(i+.5)/n;q=[c,WH][i%2];o=box(w/n+.02,d,.13,q,(x,y-d/2+.1,z),p,bev=.03);o.rotation_euler.x=.4;ball(w/n/2,q,(x,y-d*.93+.08,z-d*.21),p,(1,.35,.9),seg=10)
def stall(p,x,y,w,c):
    box(w,.9,1.1,c,(x,y,.75),p,bev=.1);box(w+.2,1.1,.16,WL,(x,y,1.36),p,bev=.05)
def m_sclothes(p):
    base(p,4.1);box(5.6,3.0,6.0,'C98A55',(0,.5,3.2),p,bev=.22);box(5.0,.3,5.2,'7A4A28',(0,-.95,3.3),p,bev=.06);box(6.0,3.5,.45,WD,(0,.5,6.35),p,bev=.14)
    for q in(-1,1):o=box(2.5,.22,5.2,'E0A468',(q*3.55,-2.0,3.3),p,bev=.1,rot=-q*1.05);box(1.4,.08,3.6,'F3C88F',(q*3.55-q*.09,-2.12,3.4),p,bev=.05,rot=-q*1.05)
    tube([(-2.4,-1.2,5.3),(2.4,-1.2,5.3)],.08,YL,p)
    for x,c,k in((-1.75,BL,0),(-.6,'FF7FA6',1),(.6,'7A3FC0',1),(1.75,'20263A',0)):
        tube([(x-.4,-1.2,4.85),(x,-1.2,5.05),(x+.4,-1.2,4.85)],.05,WH,p);cone(.42 if k==0 else .6,.3,1.5,c,(x,-1.2,4.05),p,seg=16);[flat(cone(.13,.17,.8,c,(x+q*.45,-1.2,4.3),p,seg=10),rotation_euler=(0,-q*.35,0)) for q in(-1,1)];ball(.32,c,(x,-1.2,4.75),p,(1.1,.8,.5),seg=12)
    door(p,0,-1.15,2.5,c='E0A92E');chim(p,1.9,.8,6.5,.8,WD,.8);cap(p,1.0,(-1.2,.3,6.0),ang=60,cols=(BL,WH),panels=6,rim='1F4596',rt=.06,n=24,m=6)
def m_sfurn(p):
    base(p,4.1,'E3C9A0');R_='E2574C';box(6.0,3.6,1.9,R_,(0,.3,1.3),p,bev=.5);box(5.4,1.4,6.0,R_,(0,1.7,3.6),p,bev=.7);[box(1.25,3.8,3.3,'C9443A',(q*2.7,.1,2.0),p,bev=.55) for q in(-1,1)];box(3.9,2.9,.9,'FF8A7D',(0,-.15,2.65),p,bev=.35);[ball(.13,YL,(x,.98,z),p,seg=8) for x in(-1.4,0,1.4) for z in(4.0,5.2)];[cone(.3,.2,.5,WD,(q*2.6,-1.4,.3),p,seg=10) for q in(-1,1)]
    door(p,0,-1.52,2.3,c=WL);[rwin(p,q*1.45,.95,4.6,.5,0,0,YL) for q in(-1,1)];chim(p,1.8,1.7,6.5,.8,'C9443A',.85);pot(p,-3.2,-2.2,1);cone(.1,.1,3.4,YL,(3.3,-2.2,1.8),p,seg=8);cone(.75,.4,.8,'FFE9A8',(3.3,-2.2,3.7),p,seg=16);cone(.5,.5,.12,YL,(3.3,-2.2,.2),p,seg=14)
def m_stoys(p):
    base(p,4.1,'F3D9E6')
    for x,y,z,w,c,t,rz in((-1.45,.4,1.65,2.9,'FF5D7D','א',.0),(1.5,.4,1.65,2.9,'4FA9F0','ב',.06),(0,.5,4.4,2.6,'FFC93A','ג',-.08)):
        e=E((x,y,z),rz,p=p);box(w,w,w,c,(0,0,0),e,bev=.28);box(w*.74,.1,w*.74,WH,(0,-w/2-.01,.0),e,bev=.05);text(t,w*.62,c,(0,-w/2-.1,.05),e,depth=.05,bevel=.01) if t!='א' and t!='ב' else text(t,w*.52,c,(-.3 if t=='א' else .3,-w/2-.1,.25),e,depth=.05,bevel=.01)
    door(p,0,-1.35,2.4,c='9B7BEF');[rwin(p,q*1.05,-.83,5.35,.26,-.08,0,'FF5D7D',fl=False) for q in(-1,1)] if 0 else None;ball(.85,'5CBB4C',(3.1,-1.7,.95),p,seg=22);ball(.86,WH,(3.1,-1.7,.95),p,(1,1,.3),seg=22)
    e=E((-3.1,-1.7,.2),p=p);cone(.05,.6,.7,'9B7BEF',(0,0,.4),e,seg=4);box(.85,.85,.85,'9B7BEF',(0,0,1.15),e,bev=.08);cone(.1,.1,.6,YL,(0,0,1.8),e,seg=10);text('נ',.6,WH,(0,-.45,1.15),e,depth=.03,bevel=0);chim(p,.8,.9,5.6,.8,'FF5D7D',.8)
def m_sbake(p):
    base(p,4.1,'F0DDB8')
    for i in range(6):
        x=-2.4+i*.96;q=1.95-.25*abs(i-2.5)
        for t in(-1,1):o=ball(q,'DE9147' if (i+t)%2 else 'EBAA5E',(x,t*.6+.3,2.6),p,(.62,.78,1.05),seg=20);o.rotation_euler.y=t*.42
    R2=random.Random(5);[ball(.1,'FFF6DC',(-2.5+R2.random()*5,-1.0+R2.random()*2,4.45-.1*R2.random()),p,(1.4,1,.7),seg=6) for i in range(50)]
    door(p,0,-1.95,2.4,c='B5562B');[rwin(p,q*1.75,-1.68,2.5,.48,q*.2,0,'FFF4DF') for q in(-1,1)];box(1.3,1.3,2.0,'C9744A',(1.9,1.0,4.7),p,bev=.1);box(1.6,1.6,.3,'F5E8CC',(1.9,1.0,5.8),p,bev=.08);[ball(.4+.16*k,WH,(1.9+k*.35,1.0,6.5+k*.75),p,seg=12) for k in range(3)]
    stall(p,-3.0,-2.5,1.9,'E8743B');ball(.36,'D98B42',(-3.4,-2.6,1.62),p,(1.4,.9,.75),seg=12);ball(.36,'EBAA5E',(-2.6,-2.6,1.62),p,(1.2,.9,.8),seg=12)
def m_sbooks(p):
    base(p,4.1);z=.3
    for w,d,h,c,rz in((6.2,4.2,1.5,'2F8F63',.03),(5.7,3.9,1.4,'A8385F',-.06),(5.2,3.6,1.35,'3558A8',.05)):
        e=E((0,.3,z+h/2),rz,p=p);box(w-.35,d-.3,h-.4,'FFF8E6',(.1,0,0),e,bev=.05);[box(w,d,.24,c,(0,0,q*(h/2-.12)),e,bev=.09) for q in(-1,1)];box(.35,d,h,c,(-w/2+.1,0,0),e,bev=.14);[box(w-.6,.04,.05,'DCCFAE',(.1,-d/2+.13,-.25+k*.17),e,bev=0) for k in range(4)];z+=h
    e=E((0,.3,z+.05),0,p=p)
    for q in(-1,1):o=box(2.2,2.5,.3,'FFFDF2',(q*1.05,0,.45),e,bev=.08);o.rotation_euler.y=-q*.3;o=box(2.35,2.7,.16,RD,(q*1.08,0,.25),e,bev=.06);o.rotation_euler.y=-q*.3
    door(p,0,-1.95,2.7,c='E0A92E');[rwin(p,q*1.75,-1.75,2.35,.42,0,0,YL) for q in(-1,1)];chim(p,1.8,1.0,4.6,1,'A8385F',.9)
def m_sgarden(p):
    base(p,4.1,'A7D98A');cone(2.1,2.75,3.4,'D9785A',(0,.3,1.9),p,seg=36);cone(3.0,3.05,.8,'E58C6C',(0,.3,3.7),p,seg=36);cone(2.7,2.7,.1,'6B4A2C',(0,.3,4.08),p,seg=30)
    for x,y,h,c in((-1.5,0,2.6,'FF7FA6'),(0,.6,3.7,YL),(1.5,0,2.8,'9B7BEF')):
        tube([(x*.8,y+.3,4),(x,y+.2,4+h*.5),(x,y,4+h)],.14,'3F9E4D',p)
        for k in range(8):a=k*.785;ball(.48,c,(x+math.cos(a)*.62,y-.05,4+h+math.sin(a)*.62),p,(1,.45,1),seg=12)
        ball(.45,'7A4A28' if c==YL else YL,(x,y-.25,4+h),p,(1,.6,1),seg=14);[flat(ball(.5,GR,(x+q*.45,y+.1,4+h*.4),p,(1.4,.5,.35),seg=10),rotation_euler=(0,-q*.5,0)) for q in(-1,1)]
    door(p,0,-2.12,2.4,c='3F9E4D');[rwin(p,q*1.55,-1.6,2.1,.42,q*.6,0,WH,box_c='3F9E4D') for q in(-1,1)];[pot(p,x,y,1,c) for x,y,c in((-3.1,-2.0,'4FA9F0'),(3.1,-2.0,YL),(-3.6,-.8,'FF7FA6'))]
def m_sgift(p):
    base(p,4.1,'E6DAFB');box(5,4,4.2,'9B7BEF',(0,.2,2.3),p,bev=.3);box(5.5,4.5,1.1,'8161DE',(0,.2,4.75),p,bev=.25)
    for w,d,z,h in((1.0,4.12,2.3,4.2),(5.12,1.0,2.3,4.2),(1.05,4.62,4.75,1.14),(5.62,1.05,4.75,1.14)):box(w,d,h,YL,(0,.2,z),p,bev=.08)
    for q in(-1,1):tube([(0,.2,5.3),(q*1.5,.2,6.9),(q*2.2,.2,6.0),(q*1.2,.2,5.35),(0,.2,5.3)],.3,YL,p);tube([(0,-.2,5.4),(q*.9,-1.4,5.45),(q*1.3,-2.1,4.9)],.2,YL,p)
    ball(.55,'FFE08A',(0,.1,5.6),p,seg=16);door(p,0,-1.95,2.4,c='FF5D8F')
    for x,z in((-1.65,3.2),(1.65,3.3),(-1.7,1.5),(1.7,1.6)):t=.42;poly([(t*math.sin(i*math.pi/5)*(1 if i%2==0 else .5),t*math.cos(i*math.pi/5)*(1 if i%2==0 else .5)) for i in range(10)],.05,WH,p,bev=.04).location=(x,-1.85,z)
def m_smusic(p): # תוף ענק
    base(p,4.1,'F6E3C0');cone(3.0,3.0,4.4,RD,(0,.3,2.6),p,seg=40)
    for z in(.65,4.65):cone(3.16,3.16,.5,YL,(0,.3,z),p,seg=40)
    cone(2.95,2.95,.2,'FFFDF0',(0,.3,4.95),p,seg=40)
    for k in range(14):
        a=k*math.pi/7;b=a+math.pi/14
        if k%14 in(10,):continue
        for a1,a2 in((a,b),(b,a+math.pi/7)):
            up=a1==a;tube([(3.08*math.cos(a1),.3+3.08*math.sin(a1),.95 if up else 4.35),(3.08*math.cos(a2),.3+3.08*math.sin(a2),4.35 if up else .95)],.07,WH,p)
    for q in(-1,1):tube([(q*.4,-.2,5.35),(q*3.4,.9,6.5)],.17,WL,p);ball(.42,'FFF4DF',(q*.4,-.25,5.45),p,seg=16)
    door(p,0,-2.75,2.5,c='4FA9F0');[rwin(p,q*1.75,-2.2,2.7,.46,q*.55,0,YL) for q in(-1,1)];chim(p,-1.6,1.7,5.1,.8,'C9443A',.8);pot(p,-3.3,-1.9,1,'FF7FA6')
    e=E((3.3,-1.9,.2),p=p);ball(.5,'D98A3A',(0,0,.5),e,(1,.4,1),seg=16);ball(.38,'D98A3A',(0,0,1.05),e,(1,.45,.9),seg=14);box(.14,.12,1.1,'7A4A28',(0,-.05,1.8),e,bev=.03);cone(.14,.14,.05,'4A2A16',(0,-.2,.75),e,seg=12).rotation_euler.x=math.pi/2
def m_shag(p): # חנוכייה ענקית: בניין לבן וזהב, ועל הגג שמונה נרות בגובה אחד ושמש
    base(p,4.1,'DDEBFA');box(6.6,3.4,3.0,'FFF8E6',(0,.3,1.8),p,bev=.25);box(7.0,3.8,.5,YL,(0,.3,3.5),p,bev=.15);box(5.2,2.6,.5,'FFF8E6',(0,.3,3.95),p,bev=.14)
    cone(.26,.26,3.3,YL,(0,.3,5.6),p,seg=16);ball(.42,YL,(0,.3,4.7),p,seg=16)
    for i in range(1,5):
        x=.82*i
        for q in(-1,1):tube([(0,.3,6.35-x*.62),(q*x,.3,6.35)],.15,YL,p);cone(.24,.32,.3,YL,(q*x,.3,6.45),p,seg=14);cone(.17,.17,.9,[WH,'8FCBF5'][i%2],(q*x,.3,7.0),p,seg=14);ball(.2,'FFB52E',(q*x,.3,7.65),p,(.75,.75,1.5),seg=10)
    cone(.3,.38,.34,YL,(0,.3,7.35),p,seg=14);cone(.19,.19,1.0,'FFB3C7',(0,.3,7.95),p,seg=14);ball(.22,'FFB52E',(0,.3,8.68),p,(.75,.75,1.5),seg=10)
    door(p,0,-1.45,2.4,c='2F6FC2');[rwin(p,q*2.0,-1.42,2.1,.5,0,0,YL) for q in(-1,1)];chim(p,2.5,1.1,3.7,.8,'C9A25A',.75);pot(p,-3.6,-2.0,1,'4FA9F0');pot(p,3.6,-2.0,1,YL)
def m_cave(p):
    for i in range(26):a=i*2.4;r_=.62*math.sqrt(i);ball(1.05,['A9B7C4','B9C6D1','97A6B4','7CC45A'][i%4 if i>4 else i%3],(math.cos(a)*r_*.95,1.9+math.sin(a)*r_*.55,.4+1.9*max(0,1-r_/3.4)),p,(1.1,1,.9),seg=10)
    cylY(.95,.5,'2B2440',(0,-1.1,1.0),p,seg=22);cylY(.8,.3,'8A5A33',(0,-1.36,.95),p,seg=22);ball(.1,YL,(.45,-1.55,.95),p,seg=8);[box(.05,.06,1.4,'6B4424',(x,-1.53,.95),p,bev=0) for x in(-.4,0,.4)];tube([(1.05*math.cos(k*math.pi/8),-1.35,1.0+1.05*math.sin(k*math.pi/8)) for k in range(9)],.16,'D8E0E8',p)
def m_skitch(p): # סיר ענק על כירה
    base(p,4.1,'F3E6D0');cone(3.1,3.3,3.9,'4B8BE8',(0,.4,2.35),p,seg=30,ro=.25);cone(3.45,3.45,.3,WH,(0,.4,4.4),p,seg=30);cone(3.3,1.2,1.0,'7FB2F5',(0,.4,5.0),p,seg=30,ro=.25);cone(.35,.3,.35,YL,(0,.4,5.65),p,seg=14);ball(.62,YL,(0,.4,6.15),p,seg=18)
    for q in(-1,1):tube([(q*3.15,-.2,3.3),(q*4.0,-.2,3.4),(q*4.0,1.0,3.4),(q*3.15,1.0,3.3)],.2,YL,p)
    cone(3.32,3.32,.32,'E2574C',(0,.4,1.35),p,seg=30);door(p,0,-2.95,2.4,c='E2574C');[rwin(p,q*1.75,-2.42,3.0,.45,0,0,YL) for q in(-1,1)]
    e=E((-3.3,-2.6,.2),p=p);cone(.1,.1,2.7,WL,(0,0,1.35),e,seg=10);ball(.55,'DCE6EE',(0,0,3.0),e,(1,.35,1.3),seg=16)
    e=E((3.3,-2.6,.2),p=p);cone(.1,.1,2.3,WL,(0,0,1.15),e,seg=10);box(1.0,.2,.4,'DCE6EE',(0,0,2.4),e,bev=.08);[box(.17,.17,.95,'DCE6EE',(k*.38,0,2.95),e,bev=.05) for k in(-1,0,1)]
MK={'k_'+n[2:]:globals()[n] for n in('m_sclothes','m_sfurn','m_stoys','m_sbake','m_sbooks','m_sgarden','m_sgift','m_smusic','m_shag','m_cave','m_skitch')}
ALL={k[2:]:v for k,v in list(globals().items()) if k.startswith('m_')};WR={'w_'+k:v for k,v in W.items()};ALL.update(WR);[ALL.pop(n[2:]) for n in list(ALL) if 0];[ALL.pop(k[2:],None) for k in MK];ALL.update(MK);LIMB|={k for k in WR if k[2:5] in('ba_','ga_','bl_','gl_') or k[2:4] in('i_','r_','s_')}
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
    want=sys.argv[1:] or list(ALL);want=list(WR) if want==['wear'] else list(MK) if want==['market'] else want;[os.makedirs(d,exist_ok=True) for d in('mdl','mdl3','mdl4')]
    for n in want:
        t=time.time();V,N,C2,I=bake(n);np.savez_compressed(f'{"mdl3" if n in WR else "mdl4" if n in MK else "mdl"}/{n}.npz',V=V,N=N,C=C2,I=I);print('M',n,len(V),len(I),round(time.time()-t,1),flush=True)
