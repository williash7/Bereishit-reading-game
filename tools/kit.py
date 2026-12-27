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
