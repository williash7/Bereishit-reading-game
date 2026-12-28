import bpy, math, os
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
def mat(n,c):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=0.55; return m
skin=mat('skin',(1,0.8,0.65)); navy=mat('navy',(0.1,0.15,0.45)); white=mat('white',(1,1,1)); gold=mat('gold',(1,0.72,0.15)); red=mat('red',(0.9,0.3,0.35)); brown=mat('brown',(0.4,0.25,0.15)); teal=mat('teal',(0.15,0.7,0.65))
def box(n,loc,dim,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot); o=bpy.context.object; o.name=n; o.dimensions=dim; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m)
    bev=o.modifiers.new('soft','BEVEL'); bev.width=0.04; bev.segments=3; return o
def cyl(n,loc,r,d,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=rot); o=bpy.context.object; o.name=n; o.data.materials.append(m); return o
def sph(n,loc,r,m,scale=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc); o=bpy.context.object; o.name=n; o.scale=scale; o.data.materials.append(m); return o
root=bpy.data.objects.new('child_root',None); bpy.context.collection.objects.link(root)
parts=[]
parts.append(sph('head',(0,0,1.32),0.27,skin))
parts.append(box('body_suit',(0,0,0.82),(0.52,0.34,0.62),navy))
parts.append(box('shirt',(0,-0.19,0.88),(0.34,0.04,0.45),white))
for x in (-0.36,0.36): parts.append(cyl('arm',(x,0,0.82),0.09,0.55,navy,rot=(0,math.radians(12 if x<0 else -12),0)))
for x in (-0.15,0.15):
    parts.append(cyl('leg',(x,0,0.32),0.11,0.5,navy))
    parts.append(box('boot',(x,-0.08,0.09),(0.2,0.34,0.18),red))
# kippah + crown of letters
k=sph('kippah',(0,0,1.55),0.22,navy,scale=(1,1,0.45)); parts.append(k)
parts.append(cyl('crown_band',(0,0,1.66),0.3,0.16,gold))
for i in range(6):
    a=i*math.pi/3; x=0.3*math.cos(a); y=0.3*math.sin(a)
    bpy.ops.mesh.primitive_cone_add(radius1=0.08,depth=0.3,location=(x,y,1.88)); o=bpy.context.object; o.name='crown_point'; o.data.materials.append(gold); parts.append(o)
# backpack, umbrella, glasses
parts.append(box('backpack',(0,0.28,0.88),(0.44,0.2,0.55),teal))
parts.append(cyl('umbrella_pole',(0.52,-0.1,1.25),0.025,1.25,brown,rot=(math.radians(8),0,0)))
bpy.ops.mesh.primitive_cone_add(radius1=0.72,depth=0.32,location=(0.58,-0.18,1.92)); o=bpy.context.object; o.name='umbrella'; o.data.materials.append(red); parts.append(o)
for x in (-0.11,0.11):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.085,minor_radius=0.015,location=(x,-0.26,1.36)); o=bpy.context.object; o.name='glasses'; o.data.materials.append(brown); parts.append(o)
for o in parts: o.parent=root
# walk bob animation
for frame,z,ry in [(1,0,0),(12,0.07,math.radians(4)),(24,0,0),(36,0.07,math.radians(-4)),(48,0,0)]:
    root.location.z=z; root.rotation_euler.y=ry
    root.keyframe_insert(data_path='location',frame=frame); root.keyframe_insert(data_path='rotation_euler',frame=frame)
bpy.context.scene.frame_start=1; bpy.context.scene.frame_end=48
box('ground',(0,0,-0.05),(5,4,0.1),mat('ground',(0.6,0.85,0.6)))
bpy.ops.object.camera_add(location=(3.4,-5.2,2.6)); cam=bpy.context.object; bpy.context.scene.camera=cam
from mathutils import Vector
cam.rotation_euler=(Vector((0,0,0.95))-cam.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.light_add(type='SUN',location=(3,-2,6)); bpy.context.object.data.energy=4
out='/home/hatch/workspace/bereishit-reading-game/models'
bpy.ops.export_scene.gltf(filepath=os.path.join(out,'child-with-clothing.glb'),export_format='GLB',export_animations=True)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.view_settings.view_transform='Standard'; sc.render.resolution_x=760; sc.render.resolution_y=760; sc.render.filepath=os.path.join(out,'child-with-clothing.png'); sc.frame_set(12)
bpy.ops.render.render(write_still=True); print('DONE')
