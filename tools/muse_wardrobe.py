import bpy, math, os
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
def mat(n,c):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=0.5; return m
wood=mat('wood',(0.55,0.35,0.2)); gold=mat('gold',(1,0.72,0.15)); mirror=mat('mirror',(0.75,0.9,1)); red=mat('red',(0.9,0.3,0.35)); teal=mat('teal',(0.15,0.7,0.65)); navy=mat('navy',(0.1,0.15,0.45)); pink=mat('pink',(1,0.6,0.75)); white=mat('white',(1,1,1))
def box(n,loc,dim,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot); o=bpy.context.object; o.name=n; o.dimensions=dim; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m)
    bev=o.modifiers.new('soft','BEVEL'); bev.width=0.03; bev.segments=3; return o
def cyl(n,loc,r,d,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=rot); o=bpy.context.object; o.name=n; o.data.materials.append(m); return o
# clothing rack
for x in (-1.4,1.4): cyl('rack_post',(x,0,1.0),0.05,2.0,wood)
cyl('rack_bar',(0,0,1.95),0.04,2.9,wood,rot=(0,math.radians(90),0))
clothes=[(-1.05,navy,'suit'),(-0.55,white,'shirt'),(0,red,'dress'),(0.55,teal,'shirt2'),(1.05,pink,'dress2')]
for x,m,n in clothes:
    box(n,(x,0,1.35),(0.42,0.1,1.05),m)
    cyl('hanger',(x,0,1.92),0.02,0.18,gold)
# mirror
box('mirror_frame',(2.3,0,1.15),(0.75,0.08,2.1),gold)
box('mirror_glass',(2.3,-0.05,1.15),(0.62,0.03,1.95),mirror)
# kippot shelf
box('shelf',(-2.3,0,0.75),(0.95,0.55,0.08),wood)
for i,m in enumerate([navy,red,teal]):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.19,location=(-2.6+i*0.32,0,0.86)); o=bpy.context.object; o.name='kippah'; o.scale.z=0.45; o.data.materials.append(m)
box('ground',(0,0,-0.05),(8,4.5,0.1),mat('ground',(0.8,0.7,0.55)))
bpy.ops.object.camera_add(location=(5.5,-8.5,4.2)); cam=bpy.context.object; bpy.context.scene.camera=cam
from mathutils import Vector
cam.rotation_euler=(Vector((0,0,1.0))-cam.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.light_add(type='SUN',location=(3,-2,6)); bpy.context.object.data.energy=4
out='/home/hatch/workspace/bereishit-reading-game/models'
bpy.ops.export_scene.gltf(filepath=os.path.join(out,'wardrobe-rack-mirror.glb'),export_format='GLB')
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.view_settings.view_transform='Standard'; sc.render.resolution_x=960; sc.render.resolution_y=640; sc.render.filepath=os.path.join(out,'wardrobe-rack-mirror.png')
bpy.ops.render.render(write_still=True); print('DONE')
