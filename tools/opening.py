import bpy,math,random,sys
from mathutils import Vector,noise
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
R=random.Random(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;C=bpy.context.collection
FPS=20;END=200
def srgb(h):
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple((x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in c)+(1,)
M={}
def mat(h,ro=.42,emit=0,coat=.25,sss=.0):
    k=(h,ro,emit)
    if k in M:return M[k]
    m=bpy.data.materials.new(h);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];i=b.inputs
    i['Base Color'].default_value=srgb(h);i['Roughness'].default_value=ro;i['Coat Weight'].default_value=coat;i['Coat Roughness'].default_value=.2
    if emit:i['Emission Color'].default_value=srgb(h);i['Emission Strength'].default_value=emit
    M[k]=m;return m
def link(o,p=None):
    C.objects.link(o)
    if p:o.parent=p
    return o
def empty(n,loc=(0,0,0),p=None):
    o=bpy.data.objects.new(n,None);o.location=loc;return link(o,p)
import bmesh
MC={}
def ball(r,h,loc,p=None,sc=(1,1,1),ro=.42,seg=28,**k):
    if('b',seg)not in MC:
        me=bpy.data.meshes.new('b');bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg*2//3,radius=1);bm.to_mesh(me);bm.free()
        for f in me.polygons:f.use_smooth=True
        MC[('b',seg)]=me
    me=MC[('b',seg)].copy();me.materials.append(mat(h,ro,**k));o=bpy.data.objects.new('b',me);o.location=loc;o.scale=(r*sc[0],r*sc[1],r*sc[2]);return link(o,p)
def box(w,d,h,c,loc,p=None,bev=.12,rot=0,**k):
    me=bpy.data.meshes.new('x');bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(w,d,h),verts=bm.verts);bm.to_mesh(me);bm.free();me.materials.append(mat(c,**k))
    o=bpy.data.objects.new('x',me);o.location=loc;o.rotation_euler.z=rot;link(o,p)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=min(bev,w*.45,d*.45,h*.45);q.segments=4;q.harden_normals=False
        for f in me.polygons:f.use_smooth=True
    return o
def cone(r1,r2,h,c,loc,p=None,seg=32,**k):
    me=bpy.data.meshes.new('c');bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r1,radius2=r2,depth=h);bm.to_mesh(me);bm.free();me.materials.append(mat(c,**k))
    for f in me.polygons:f.use_smooth=len(f.vertices)==4
    o=bpy.data.objects.new('c',me);o.location=loc;return link(o,p)
def tube(pts,r,c,p=None,cyc=False,**k):
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=8;cu.use_fill_caps=True;cu.resolution_u=16
    s=cu.splines.new('NURBS' if len(pts)>2 else 'POLY');s.points.add(len(pts)-1)
    for a,b in zip(s.points,pts):a.co=(*b,1)
    if len(pts)>2:s.order_u=min(4,len(pts));s.use_endpoint_u=True
    s.use_cyclic_u=cyc;cu.materials.append(mat(c,**k));o=bpy.data.objects.new('t',cu);return link(o,p)
F={}
def text(t,size,c,loc,p=None,depth=.13,bevel=.035,font='frank',center=True,**k):
    if font not in F:
        d=open(f'/home/claude/bl/{font}.ttf','rb').read();tt=TTFont(f'/home/claude/bl/{font}.ttf');F[font]=(hb.Font(hb.Face(d)),tt,tt.getGlyphSet(),tt['head'].unitsPerEm)
    hf,tt,gs,em=F[font];bf=hb.Buffer();bf.add_str(t);bf.guess_segment_properties();hb.shape(hf,bf,{})
    cu=bpy.data.curves.new(t,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=depth*size;cu.bevel_depth=bevel*size;cu.bevel_resolution=4
    x=0;pts=[];polys=[]
    for g,po in zip(bf.glyph_infos,bf.glyph_positions):
        pen=DecomposingRecordingPen(gs);gs[tt.getGlyphName(g.codepoint)].draw(pen);cur=[];ox,oy=x+po.x_offset,po.y_offset
        def ad(q):cur.append((q[0]+ox,q[1]+oy))
        for op,a in pen.value:
            if op=='moveTo':cur=[];ad(a[0]);last=a[0]
            elif op=='lineTo':ad(a[0]);last=a[0]
            elif op=='qCurveTo':
                cs=list(a)
                if cs[-1] is None:continue
                on=[];
                for i in range(len(cs)-1):
                    e=cs[i+1] if i==len(cs)-2 else((cs[i][0]+cs[i+1][0])/2,(cs[i][1]+cs[i+1][1])/2);on.append((cs[i],e))
                for ct,e in on:
                    for j in range(1,7):
                        u=j/6;ad(((1-u)**2*last[0]+2*u*(1-u)*ct[0]+u*u*e[0],(1-u)**2*last[1]+2*u*(1-u)*ct[1]+u*u*e[1]))
                    last=e
            elif op=='curveTo':
                a1,b1,e=a
                for j in range(1,9):
                    u=j/8;v=1-u;ad(tuple(v**3*last[i]+3*v*v*u*a1[i]+3*v*u*u*b1[i]+u**3*e[i] for i in(0,1)))
                last=e
            elif op in('closePath','endPath') and len(cur)>2:polys.append(cur)
        x+=po.x_advance
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    ar=lambda q:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]))
    big=max(polys,key=lambda q:abs(ar(q)));sg=ar(big)>0
    pos=unary_union([Polygon(q).buffer(0) for q in polys if (ar(q)>0)==sg]);neg=[Polygon(q).buffer(0) for q in polys if (ar(q)>0)!=sg]
    if neg:pos=pos.difference(unary_union(neg))
    polys=[]
    for g in (pos.geoms if hasattr(pos,'geoms') else [pos]):
        polys.append(list(g.exterior.coords));polys+=[list(i.coords) for i in g.interiors]
    xs=[q[0] for s in polys for q in s];ys=[q[1] for s in polys for q in s];mx=(min(xs)+max(xs))/2 if center else 0;my=0 if not center else(min(ys)+max(ys))/2
    for s in polys:
        if math.dist(s[0],s[-1])<1:s=s[:-1]
        sp=cu.splines.new('POLY');sp.points.add(len(s)-1);sp.use_cyclic_u=True
        for a,q in zip(sp.points,s):a.co=((q[0]-mx)/em*size,(q[1]-my)/em*size,0,1)
    cu.materials.append(mat(c,**k));o=bpy.data.objects.new('txt',cu);o.location=loc;o.rotation_euler.x=math.pi/2;return link(o,p)
# ---------- terrain
def G(x,y,cx,cy,r,h):return h*math.exp(-((x-cx)**2+(y-cy)**2)/(r*r))
def H(x,y):
    b=.016*max(0,y-9)**1.45+G(x,y,-17,24,8,4.2)+G(x,y,17,26,9,4.6)+G(x,y,0,46,13,5)+G(x,y,-30,50,16,9)+G(x,y,32,52,17,9)+G(x,y,-9,1,4,.7)+G(x,y,10,0,4.5,.8)
    return b+.12*noise.noise((x*.25,y*.25,0))*min(1,max(0,(abs(x)+y-2)/6))
def grid():
    n=170;me=bpy.data.meshes.new('g');v=[];f=[]
    for j in range(n+1):
        y=-12+112*(j/n)**1.5
        for i in range(n+1):
            x=(i/n*2-1)*(16+y*.75 if y>0 else 16);v.append((x,y,H(x,y)))
    for j in range(n):
        for i in range(n):a=j*(n+1)+i;f.append((a,a+1,a+n+2,a+n+1))
    me.from_pydata(v,[],f)
    for q in me.polygons:q.use_smooth=True
    m=bpy.data.materials.new('grass');m.use_nodes=True;nt=m.node_tree;bs=nt.nodes['Principled BSDF'];bs.inputs['Roughness'].default_value=.85
    nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.35;tc=nt.nodes.new('ShaderNodeTexCoord');cr=nt.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].position=.35;cr.color_ramp.elements[0].color=srgb('4DB04A');cr.color_ramp.elements[1].position=.65;cr.color_ramp.elements[1].color=srgb('9ADB58')
    nt.links.new(tc.outputs['Object'],nz.inputs['Vector']);nt.links.new(nz.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],bs.inputs['Base Color']);me.materials.append(m)
    link(bpy.data.objects.new('ground',me))
grid()
for x,y,r_,c in((-60,104,34,'8FCF86'),(-22,112,30,'A5DBA0'),(24,110,34,'93D08C'),(66,104,36,'86C97F'),(0,122,40,'B4DFC4')):ball(r_,c,(x,y,-r_*.45),None,(1.25,.6,.85),ro=1,seg=48,coat=0)
# ---------- track
KEY=[(-34,62),(-14,56),(8,47),(13,37),(2,29.5),(-10,23.5),(-9.5,15.5),(-2,10.2),(7,8.2),(16,8.6),(28,10)]
def cr(p0,p1,p2,p3,t):return tuple(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3) for a,b,c,d in zip(p0,p1,p2,p3))
PL=[]
for i in range(len(KEY)-1):
    q=[KEY[max(0,i-1)],KEY[i],KEY[i+1],KEY[min(len(KEY)-1,i+2)]]
    for j in range(60):PL.append(cr(*q,j/60))
D=[0]
for a,b in zip(PL,PL[1:]):D.append(D[-1]+math.dist(a,b))
import bisect
def at(d):
    d=max(0,min(D[-1]-.01,d));i=max(0,bisect.bisect(D,d)-1);u=(d-D[i])/(D[i+1]-D[i]);a,b=PL[i],PL[i+1];x,y=a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u
    return x,y,math.atan2(b[1]-a[1],b[0]-a[0])
def off(d,o):
    x,y,a=at(d);px,py=x-math.sin(a)*o,y+math.cos(a)*o;return px,py,(H(x,y)+.16)
for o in(-.42,.42):tube([off(d*.8,o) for d in range(int(D[-1]/.8))],.045,'8FA3B5',ro=.25)
tie=box(.2,1.3,.1,'A9714B',(0,0,-50),bev=.03)
for d in range(int(D[-1]/.62)):
    x,y,a=at(d*.62);o=bpy.data.objects.new('tie',tie.data);o.modifiers.new('b','BEVEL').width=.03;o.location=(x,y,H(x,y)+.07);o.rotation_euler.z=a;link(o)
def clear(x,y,r):return all(math.dist((x,y),p)>r for p in PL[::6])
# ---------- town
def window(p,x,y,z,s=.3):box(s,.06,s*1.15,'FFE08A',(x,y,z),p,bev=.03,emit=2.2);box(s*1.25,.05,s*1.4,'FFFFFF',(x,y+.02,z),p,bev=.04)
def door(p,x,y,h=.8):box(.5,.08,h,'A9633A',(x,y,h/2),p,bev=.06);ball(.035,'FFD75E',(x+.15,y-.06,h/2),p)
def base(x,y,rot=0,s=1):
    e=empty('h',(x,y,H(x,y)-.05),None);e.rotation_euler.z=rot;e.scale=(s,s,s);return e
def flowerbox(p,x,y,z):
    box(.5,.14,.1,'B9744A',(x,y,z),p,bev=.03)
    for i in range(5):ball(.06,R.choice(['FF7FA8','FFFFFF','FFD34D']),(x-.2+i*.1,y-.03,z+.08),p,seg=12)
def h_kipa(x,y,r,s):
    e=base(x,y,r,s);cone(1.15,1.05,1.3,'FFF3DC',(0,0,.65),e);ball(1.2,'3E62B8',(0,0,1.25),e,(1,1,.72));tube([(math.cos(a*math.pi/12)*1.19,math.sin(a*math.pi/12)*1.19,1.27) for a in range(25)],.06,'F6C445',e)
    door(e,0,-1.12);window(e,-.55,-.97,.85);window(e,.55,-.97,.85)
def h_sefer(x,y,r,s):
    e=base(x,y,r,s);box(1.9,1.2,2,'FFF7E6',(0,0,1),e,bev=.2)
    for q in(-1.12,1.12):cone(.17,.17,2.7,'B87445',(q,0,1.25),e);ball(.26,'F6C445',(q,0,2.72),e)
    box(2.05,1.25,.28,'3E62B8',(0,0,1.75),e,bev=.08)
    cone(.42,.55,.4,'F6C445',(0,0,2.2),e)
    for i in range(6):a=i/6*6.283;ball(.09,'FFE28A',(math.cos(a)*.45,math.sin(a)*.45,2.48),e,seg=12)
    door(e,0,-.62);window(e,-.6,-.6,1.05);window(e,.6,-.6,1.05)
def h_tefilin(x,y,r,s):
    e=base(x,y,r,s);box(1.9,1.7,1.35,'33384A',(0,0,.68),e,bev=.14);box(2.1,1.9,.16,'4A5168',(0,0,.08),e,bev=.05);box(1,1,.85,'33384A',(0,0,1.7),e,bev=.12);door(e,0,-.87);window(e,-.6,-.86,.8);window(e,.6,-.86,.8)
def h_honey(x,y,r,s):
    e=base(x,y,r,s);cone(1,1.05,1.5,'F7A928',(0,0,.75),e,ro=.15);cone(1.12,1.12,.3,'E07B3C',(0,0,1.62),e);ball(1.1,'FFC94A',(0,0,1.5),e,(1,1,.18),ro=.1)
    for q in(-.6,.1,.65):ball(.17,'FFC94A',(q,-.88,1.25+q*.1),e,(1,.6,1.8),ro=.1)
    door(e,0,-1.02);window(e,-.55,-.86,.8);window(e,.55,-.86,.8)
def h_nerot(x,y,r,s):
    e=base(x,y,r,s);box(2,1.5,1.3,'FFE3EC',(0,0,.65),e,bev=.18);box(2.2,1.7,.2,'FF9DB5',(0,0,1.36),e,bev=.08)
    for q in(-.5,.5):cone(.26,.18,.22,'F6C445',(q,0,1.55),e);cone(.12,.12,.8,'FFFFFF',(q,0,2),e);fl=ball(.13,'FFB52E',(q,0,2.6),e,(1,1,1.8),emit=7);FL.append(fl)
    door(e,0,-.77);window(e,-.6,-.75,.8);window(e,.6,-.75,.8);flowerbox(e,-.6,-.82,.55);flowerbox(e,.6,-.82,.55)
FL=[]
def h_book(x,y,r,s):
    e=base(x,y,r,s);box(1.9,1.4,1.4,'5CBF8A',(0,0,.7),e,bev=.16)
    for q in(-1,1):
        o=box(1.25,1.7,.16,'FFFDF4',(q*.56,0,1.72),e,bev=.05);o.rotation_euler.y=q*.42
        o=box(1.34,1.8,.08,'2F8F63',(q*.6,0,1.84),e,bev=.03);o.rotation_euler.y=q*.42
    door(e,0,-.72);window(e,-.58,-.7,.85);window(e,.58,-.7,.85)
def temple(x,y,s):
    e=base(x,y,0,s);box(5,3,.3,'FFF3DC',(0,0,.15),e,bev=.08);box(4.4,2.6,.3,'FFFAF0',(0,0,.42),e,bev=.08);box(2.7,2,2.3,'FFFAF0',(0,.2,1.7),e,bev=.1);box(3,2.3,.3,'F6C445',(0,.2,2.95),e,bev=.09)
    ball(.8,'F6C445',(0,.2,3.05),e,(1,1,.8),ro=.22);ball(.13,'FFE28A',(0,.2,3.78),e)
    for q in(-1.1,-.55,.55,1.1):cone(.13,.12,2,'FFFFFF',(q,-1.1,1.55),e)
    box(2.9,.5,.25,'FFFAF0',(0,-1.1,2.65),e,bev=.06);box(.6,.1,1.5,'C98A4B',(0,-.85,1.3),e,bev=.05,emit=.0)
    for q in(-1.9,1.9):box(.75,.75,2.9,'FFFAF0',(q,-.3,1.8),e,bev=.08);cone(.6,.02,.8,'F6C445',(q,-.3,3.62),e,seg=4)
temple(1.4,36,2.1)
for f,a in((h_kipa,(-6.2,18.5,.15,1.25)),(h_sefer,(5.2,17.5,-.2,1.2)),(h_nerot,(-14.8,20.5,.35,1.35)),(h_honey,(10.6,20.8,-.3,1.25)),(h_book,(-13.5,33,.2,1.5)),(h_tefilin,(17,24.5,-.45,1.3)),
 (h_kipa,(9.6,31,-.2,1.5)),(h_nerot,(6.6,43,0,1.7)),(h_book,(-18,31,.3,1.6)),(h_sefer,(-9.5,41,.1,1.8)),(h_honey,(20,37,-.3,1.8)),(h_kipa,(-24,40,.3,2))):f(*a)
# ---------- trees, letters planted, flowers, grass
def tree(x,y,s,kind):
    e=base(x,y,R.random()*6,s);cone(.17,.12,1.1,'A9714B',(0,0,.5),e,seg=14)
    if kind==0:
        for a in((0,0,1.75,.8),(.5,.1,1.4,.55),(-.5,.15,1.45,.58),(.05,-.45,1.4,.5)):ball(a[3],R.choice(['4FAE4A','6CC45A','3F9E55']),a[:3],e,ro=.7,seg=20)
        for i in range(7):a=i*.9;ball(.09,'FFC928',(math.cos(a)*.72,math.sin(a)*.72,1.35+(i%3)*.3),e,seg=12,ro=.3)
    else:
        for i,q in enumerate((.95,.75,.5)):cone(q,.05,.95,['3F9E55','4FB062','63C476'][i],(0,0,1.05+i*.55),e,ro=.7,seg=22)
n=0
while n<62:
    y=6+R.random()*56;x=(R.random()*2-1)*(9+y*.62)
    if abs(x)<4.2+y*.05 and y<17 or not clear(x,y,2.1) or any(math.dist((x,y),o.location[:2])<2.9 for o in C.objects if o.name.startswith('h')):continue
    tree(x,y,.8+R.random()*.7,int(R.random()<.35));n+=1
def scatter(protos,cnt,gen):
    k=0
    while k<cnt:
        x,y=gen()
        if not clear(x,y,1):continue
        q=R.choice(protos);s=.7+R.random()*.7;a=R.random()*6.28
        for o0 in q:
            o=bpy.data.objects.new('i',o0.data);o.location=(x+(o0.location.x*math.cos(a)-o0.location.y*math.sin(a))*s,y+(o0.location.x*math.sin(a)+o0.location.y*math.cos(a))*s,H(x,y)+(o0.location.z+60)*s);o.scale=[v*s for v in o0.scale];o.rotation_euler=(o0.rotation_euler.x,o0.rotation_euler.y,o0.rotation_euler.z+a);link(o)
        k+=1
def fl(c):
    o=[cone(.018,.018,.34,'4FAE4A',(0,0,-59.83),seg=6),ball(.055,'FFD23F',(0,0,-59.64),seg=10)]
    for i in range(6):a=i/6*6.283;o.append(ball(.07,c,(math.cos(a)*.1,math.sin(a)*.1,-59.65),None,(1,1,.45),seg=10))
    return o
def tuft(c):
    o=[]
    for i in range(6):
        a=i*1.05;q=cone(.028,.002,.3+.1*(i%3),c,(math.cos(a)*.06,math.sin(a)*.06,-59.86),seg=5,ro=.8);q.rotation_euler=(math.sin(a)*-.35,math.cos(a)*.35,0);o.append(q)
    return o
scatter([tuft('5CBB4C'),tuft('86D25A'),tuft('4AA545')],520,lambda:((R.random()*2-1)*11,-5+R.random()**1.4*24))
scatter([fl('FF7FA8'),fl('FFFFFF'),fl('C79BF2'),fl('FF9A62'),fl('FFF07A')],150,lambda:((R.random()*2-1)*10,-4.5+R.random()**1.3*22))
for t,x,y,s,c,r in(('שׁ',4.1,4.6,1.7,'9B6FE0',-.25),):
    o=text(t,s,c,(x,y,H(x,y)+s*.42));o.rotation_euler.z=r
# ---------- train
def wheel(p,x,y,r=.3):
    w=cone(r,r,.14,'39435E',(x,y,r),p);w.rotation_euler.x=math.pi/2;q=cone(r*.5,r*.5,.17,'FFD75E',(x,y,r),p);q.rotation_euler.x=math.pi/2;return w
cars=[]
def car(c,ch,cc):
    e=empty('car');b=empty('body',(0,0,0),e);box(2.1,1.25,.25,'39435E',(0,0,.5),b,bev=.07);box(2.1,1.25,.75,c,(0,0,.92),b,bev=.14);box(2.2,1.35,.12,'FFF7E6',(0,0,1.28),b,bev=.05)
    for x in(-.62,.62):
        for y in(-.58,.58):wheel(e,x,y)
    l=empty('l',(0,0,1.3),b);t=text(ch,1.75,cc,(0,0,.72),l,depth=.12);ey=[]
    for q in(-.17,.17):ball(.13,'FFFFFF',(q,-.27,.98),l,seg=18,ro=.15);ball(.065,'1D2B45',(q,-.385,.98),l,seg=14,ro=.1)
    tube([(-.13,-.33,.72),(0,-.36,.62),(.13,-.33,.72)],.028,'7A2B20',l);cars.append((e,b,l));return e
def loco():
    e=empty('car');b=empty('body',(0,0,0),e);box(2.5,1.3,.28,'39435E',(0,0,.5),b,bev=.08);o=cone(.56,.56,1.6,'4FA9F0',(.42,0,1.15),b);o.rotation_euler.y=math.pi/2;ball(.56,'4FA9F0',(1.22,0,1.15),b,(.45,1,1))
    box(1,1.3,1.5,'FF7F8F',(-.75,0,1.35),b,bev=.16);box(1.3,1.6,.18,'FFD75E',(-.75,0,2.16),b,bev=.08);box(.5,1.34,.5,'BDEBFF',(-.75,0,1.6),b,bev=.06,ro=.1)
    cone(.15,.2,.6,'39435E',(.75,0,1.85),b);cone(.28,.2,.22,'FFD75E',(.75,0,2.2),b);ball(.2,'FFD75E',(.2,0,1.72),b,ro=.2);ball(.17,'FFF3B0',(1.5,0,1.2),b,emit=5)
    for x in(-.8,0,.8):
        for y in(-.6,.6):wheel(e,x,y,.34)
    text('א',.85,'FFFFFF',(-.75,-.7,1.12),b,depth=.05);cars.append((e,b,None))
loco()
for a in(('FFD34D','בּ','F0568C'),('FF9DB5','ג','2FB98A'),('8FE0A5','ד','FF8A3D'),('C9A7EE','ה','3F8FE8'),('8FCBF5','ו','F0568C')):car(*a)
puffs=[ball(.3,'FFFFFF',(0,0,-60),seg=20,ro=.9) for _ in range(7)]
# ---------- Alef
A=empty('Alef');AB=empty('AB',(0,0,0),A);GO='FFC02E'
Zo=1.78
def st(p,r):
    q=[(x,0,z+Zo) for x,z in p];tube(q,r,GO,AB,ro=.3)
    for e in(q[0],q[-1]):ball(r,GO,e,AB,ro=.3)
st([(-.86,.98),(-.45,.55),(0,0),(.45,-.55),(.9,-.98)],.31);st([(.86,1.02),(.94,.72),(.8,.3),(.34,-.12)],.25);st([(-.36,.1),(-.76,-.12),(-.96,-.55),(-.9,-1)],.25)
eyes=[]
for x,z in((-.42,.62),(.12,.5)):
    e=empty('eye',(x,-.27,z+Zo),AB);ball(.25,'FFFFFF',(0,0,0),e,(1,.8,1),ro=.08);ball(.135,'2A6FD6',(.02,-.15,-.01),e,(1,.5,1),ro=.1);ball(.085,'14213D',(.025,-.195,-.01),e,(1,.5,1),ro=.05);ball(.035,'FFFFFF',(.07,-.235,.05),e,emit=2);eyes.append(e)
mouth=empty('m',(-.1,-.3,Zo+.16),AB)
me=bpy.data.meshes.new('mo');vv=[(0,-.05,0)];n=20
for i in range(n+1):a=math.pi*i/n;vv.append((math.cos(a)*.24,-.03,-math.sin(a)*.23))
me.from_pydata(vv,[],[(0,i,i+1) for i in range(1,n+1)]);me.materials.append(mat('8A2433',.5));link(bpy.data.objects.new('mo',me),mouth)
ball(.13,'FF8FA3',(0,-.035,-.17),mouth,(1,.25,.45),ro=.5);tube([(-.27,-.05,.02),(-.12,-.06,-.02),(.12,-.06,-.02),(.27,-.05,.02)],.022,'8A2433',mouth)
for x,z in((-.72,.3),(.4,.12)):ball(.12,'FF9DB5',(x,-.26,z+Zo),AB,(1,.35,.8))
def limb(loc,l,r,c,hand,hr):
    e=empty('limb',loc,AB);tube([(0,0,0),(.03,0,-l*.5),(0,0,-l)],r,c,e);hand and ball(hr,hand,(0,-.02,-l-.05),e,ro=.4);return e
aL=limb((-1,-.05,Zo+.72),.72,.085,GO,'FFFFFF',.19);aR=limb((1.08,-.05,Zo+.6),.72,.085,GO,'FFFFFF',.19)
def leg(x):
    e=empty('leg',(x,0,.72),A);tube([(0,0,.1),(0,0,-.25),(0,0,-.55)],.11,'3F8FE8',e);ball(.24,'FF5D5D',(0,-.08,-.58),e,(.95,1.35,.62),ro=.25);return e
lL,lR=leg(-.88),leg(.9)
# ---------- balloons, clouds, sun, title
bal=[]
for ch,x,y,z,c,s in(('ש',-6.8,20,9.6,'FF7F8F',1.5),('ל',7.6,24,11.5,'8F7BF0',1.7),('ם',-2.5,40,15.5,'35C28E',2)):
    e=empty('bal',(x,y,z));e.scale=(s,s,s);ball(1,c,(0,0,0),e,(1,1,1.12),ro=.3,seg=36)
    for i in range(3):o=ball(1.012,'FFFFFF',(0,0,0),e,(.16,1,1.12),ro=.3,seg=36);o.rotation_euler.z=i*1.047+.5
    cone(.26,.36,.34,'C98A4B',(0,0,-1.65),e)
    for q in(-.25,.25):tube([(q,0,-1.5),(q*2,0,-.95)],.015,'8A5A33',e)
    ball(.62,'FFF7E6',(0,-.62,0),e,(1,.75,1));text(ch,1,c,(0,-1.1,-.02),e,depth=.04);bal.append((e,x,y,z))
cl=[]
for x,y,z,s in((-15,55,17,2.4),(13,60,21,2.8),(-4,75,27,3.2),(28,70,16,3),(-32,72,22,3.4),(3,58,30,2.4),(20,80,33,3)):
    e=empty('cl',(x,y,z))
    for a in((0,0,0,1),(1.1,.1,-.15,.72),(-1.1,0,-.12,.78),(.4,-.2,.5,.7),(-.5,.1,.42,.62),(1.9,0,-.3,.45),(-1.9,0,-.3,.5)):ball(a[3]*s,'FFFFFF',(a[0]*s,a[1]*s,a[2]*s),e,ro=1,seg=20,coat=0)
    cl.append((e,x))
TT=empty('title',(0,1.2,5.05));
title=text('בְּרֵאשִׁית',1.6,'FFFBEF',(0,-.1,0),TT,depth=.06,bevel=.02,ro=.22,coat=.9)
tb=text('בְּרֵאשִׁית',1.6,'2F56B8',(0,.16,-.03),TT,depth=.08,bevel=.05,ro=.3,coat=.6)
# ---------- light
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;nt=W.node_tree;bg=nt.nodes['Background'];tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');rp=nt.nodes.new('ShaderNodeValToRGB');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],rp.inputs[0]);nt.links.new(rp.outputs[0],bg.inputs[0])
e=rp.color_ramp.elements;e[0].position=0;e[0].color=srgb('FFD9A0');e[1].position=.75;e[1].color=srgb('3E9BEA')
for p,c in((.1,'FFC7A6'),(.24,'F3C6E4'),(.42,'8FD0FA')):q=e.new(p);q.color=srgb(c)
bg.inputs[1].default_value=.95
def sun(rot,en,c,ang):
    l=bpy.data.lights.new('s','SUN');l.energy=en;l.color=srgb(c)[:3];l.angle=ang;o=bpy.data.objects.new('s',l);o.rotation_euler=rot;link(o);return o
key=sun((math.radians(52),0,math.radians(-38)),3.6,'FFE0AE',.12);rim=sun((math.radians(-68),0,math.radians(18)),2.2,'FFB27A',.2)
sunb=ball(4.4,'FFE9A8',(-15,98,14),emit=7);halo=None
cam=bpy.data.cameras.new('c');cam.lens=33;co=bpy.data.objects.new('c',cam);link(co);S.camera=co
# ---------- animation
def ss(x):x=max(0,min(1,x));return x*x*(3-2*x)
def lerp(a,b,u):return a+(b-a)*u
def back(x):
    x=max(0,min(1,x));c=1.9;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def pose(f):
    t=f/FPS;L=2*math.pi
    # loop part 8s..10s is exactly periodic
    ph=(t-8)/2
    k=ss(t/5.6);k2=ss((t-3.2)/3.2)
    ey=Vector((lerp(4,0,k),lerp(4,-9.2,k),lerp(15.5,2.75,ss(t/5.9))));la=Vector((lerp(-5,0,k),lerp(48,3,k),lerp(8.5,2.55,ss(t/5.7))))
    co.location=ey;co.rotation_euler=(la-ey).to_track_quat('-Z','Y').to_euler()
    sunb.location.z=lerp(4,20,ss(t/4));
    dd=lerp(34,D[-1]-17.5,1-(1-min(1,t/6.8))**1.9)
    for i,(e,b,l) in enumerate(cars):
        d=dd-(0 if i==0 else 2.75+2.45*(i-1));x,y,a=at(d);x2,y2,_=at(d-1);e.location=(x,y,H(x,y)+.16);e.rotation_euler=(0,-math.atan2(H(x,y)-H(x2,y2),1),a)
        mv=1 if t<6.8 else 0
        b.location.z=.035*math.sin(t*L*3.5+i) if mv else 0;b.rotation_euler.x=.02*math.sin(t*L*2+i)
        if l:
            q=(math.sin(L*(t*1.5)+i*1.1));l.location.z=1.3+max(0,q)*.24;l.scale=(1-.07*q,1,1+.09*q);l.rotation_euler=(0,.1*math.sin(L*t*.5+i),-a*1.0+(math.pi if False else 0))
    x,y,a=at(dd+.75)
    for i,p in enumerate(puffs):
        u=((t*1+i/7)%1);dx,dy,_=at(dd+.75-u*5.5*(1 if t<6.6 else .2));p.location=(dx+u*.4+.15*math.sin(i*2),dy+u*.3,H(dx,dy)+2.75+u*2.9);p.scale=[.1+.42*math.sin(math.pi*min(1,u*1.02))**.8]*3
    # Alef: leaps in at 5.2s, lands 6.0s
    j=(t-5.1)/.95
    if j<0:A.location=(0,-40,-20);A.scale=(1,1,1)
    elif j<1:
        A.location=(lerp(-6,0,j),lerp(3.2,0,j),max(0,4*2.5*j*(1-j))+.02);A.rotation_euler.z=lerp(-1.2,0,ss(j));A.scale=(.93,1,1.1)
    else:
        q=t-6.05;w=math.exp(-5*q)*math.cos(q*17) if q<1.1 else 0;hop=0
        A.location=(0,0,.02);A.rotation_euler.z=0;A.scale=(1+.2*w,1,1-.22*w)
    br=math.sin(L*t);AB.location.z=.03*br;AB.scale.z=1+.012*br
    AB.rotation_euler.y=.05*math.sin(L*t*.5) if t>7 else 0
    if t<6.05:aR.rotation_euler.y=-2.5;aL.rotation_euler.y=2.5;lL.rotation_euler.x=.7;lR.rotation_euler.x=-.7
    else:
        u=ss((t-6.05)/.4);aR.rotation_euler.y=lerp(-2.5,-2.45+.42*math.sin(L*t*1.5),u);aL.rotation_euler.y=lerp(2.5,.5+.08*br,u);lL.rotation_euler.x=lR.rotation_euler.x=0
    bl=min(abs(t-7.3),abs(t-8.6),abs(t-9.4)-.0);cz=max(.06,min(1,bl/.09))
    for q in eyes:q.scale=(1,1,cz)
    mouth.scale=(1,1,1+.22*math.sin(L*t*2)) 
    u=back((t-6.5)/.75) if t>6.5 else 0;TT.scale=[max(.001,u)]*3;TT.location.z=5.05+.05*math.sin(L*t*.5);TT.rotation_euler.x=0
    for i,(e,x,y,z) in enumerate(bal):e.location=(x+.5*math.sin(L*t*.5+i*2),y,z+.35*math.sin(L*t*.5+i));e.rotation_euler.z=.1*math.sin(L*t*.5+i)
    for i,(e,x) in enumerate(cl):e.location.x=x+.5*math.sin(L*t*.5+i) if t>8 else x+.5*math.sin(L*t*.5+i)
    for i,q in enumerate(FL):q.scale.z=.234*(1+.15*math.sin(L*t*3+i))
S.render.engine='CYCLES';cy=S.cycles;cy.samples=int(sys.argv[5]) if len(sys.argv)>5 else 12;cy.use_denoising=True;cy.max_bounces=4;cy.diffuse_bounces=2;cy.glossy_bounces=2;cy.transmission_bounces=1;cy.caustics_reflective=False;cy.caustics_refractive=False;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.05
S.render.use_persistent_data=True;MODE=(sys.argv[4] if len(sys.argv)>4 else 'P');cam.sensor_fit='VERTICAL';cam.sensor_height=36
S.render.resolution_x,S.render.resolution_y=(600,1200) if MODE=='P' else(1440,810)
if MODE!='P':cam.lens=50
S.view_settings.view_transform='Khronos PBR Neutral';S.view_settings.exposure=.1
S.render.image_settings.file_format='JPEG' if hasattr(S.render.image_settings,'file_format') else 'PNG';S.render.image_settings.quality=93
if __name__=='__main__':
    import time,os
    a=sys.argv[1:];sc=int(a[0]);out=a[1];fr=[int(x) for x in a[2].split(',')] if ',' in a[2] or '-' not in a[2] else list(range(*[int(x) for x in a[2].split('-')]))
    S.render.resolution_percentage=sc
    for f in fr:
        p=f'{out}/{f:04d}.jpg'
        if os.path.exists(p):continue
        t=time.time();pose(f);S.render.filepath=p;bpy.ops.render.render(write_still=True);print('F',f,round(time.time()-t,1),flush=True)
