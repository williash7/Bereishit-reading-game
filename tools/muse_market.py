import bpy, math, os
# clean
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
def mat(name,color):
    m=bpy.data.materials.new(name); m.use_nodes=True
    m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*color,1)
    m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=0.55
    return m
gold=mat('gold',(1,0.72,0.15)); red=mat('red',(0.9,0.25,0.3)); cream=mat('cream',(1,0.93,0.8)); wood=mat('wood',(0.55,0.35,0.2)); teal=mat('teal',(0.15,0.7,0.65))
def box(name,loc,scale,material,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if material: o.data.materials.append(material)
    bev=o.modifiers.new('soft','BEVEL'); bev.width=0.03; bev.segments=3
    return o
def cyl(name,loc,radius,depth,material,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=radius,depth=depth,location=loc,rotation=rot); o=bpy.context.object; o.name=name
    if material: o.data.materials.append(material)
    return o
# market stall
box('stall_counter',(0,0,0.55),(2.4,0.9,1.1),wood)
for x in (-1.05,1.05):
    for y in (-0.35,0.35): cyl('post',(x,y,1.35),0.06,2.7,wood)
for i in range(6):
    box('awning_stripe',(-1.25+i*0.5,0,2.75),(0.5,1.5,0.08),red if i%2==0 else cream,rot=(math.radians(12),0,0))
for i,x in enumerate((-0.8,-0.4,0,0.4,0.8)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.17,location=(x,-0.15,1.28)); o=bpy.context.object; o.name='fruit'; o.data.materials.append([red,gold,teal][i%3])
# letter crown beside stall
cyl('crown_band',(1.9,0,0.35),0.42,0.35,gold)
for i in range(8):
    a=i*math.pi/4; x=1.9+0.42*math.cos(a); y=0.42*math.sin(a)
    bpy.ops.mesh.primitive_cone_add(radius1=0.11,depth=0.42,location=(x,y,0.72)); o=bpy.context.object; o.name='crown_point'; o.data.materials.append(gold)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07,location=(x,y,0.98)); o=bpy.context.object; o.name='crown_gem'; o.data.materials.append(red if i%2 else teal)
# treasure chest with animated lid
box('chest_base',(-1.9,0,0.35),(0.95,0.65,0.7),wood)
lid=box('chest_lid',(-1.9,-0.32,0.72),(0.95,0.65,0.16),gold)
lid.rotation_euler.x=math.radians(-18)
lid.keyframe_insert(data_path='rotation_euler',frame=1)
lid.rotation_euler.x=math.radians(-72); lid.keyframe_insert(data_path='rotation_euler',frame=24)
lid.rotation_euler.x=math.radians(-18); lid.keyframe_insert(data_path='rotation_euler',frame=48)
bpy.context.scene.frame_start=1; bpy.context.scene.frame_end=48
# camera + light + ground for preview
box('ground',(0,0,-0.05),(8,5,0.1),mat('ground',(0.55,0.85,0.55)))
bpy.ops.object.camera_add(location=(6.5,-9.5,5.2))
cam=bpy.context.object; bpy.context.scene.camera=cam
from mathutils import Vector
direction=Vector((0,0,1.1))-cam.location
cam.rotation_euler=direction.to_track_quat('-Z','Y').to_euler()
bpy.ops.object.light_add(type='SUN',location=(3,-2,6)); bpy.context.object.data.energy=4
out='/home/hatch/workspace/bereishit-reading-game/models'
bpy.ops.export_scene.gltf(filepath=os.path.join(out,'market-stall-crown-chest.glb'),export_format='GLB',export_animations=True)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.render.resolution_x=960; sc.render.resolution_y=640
sc.render.filepath=os.path.join(out,'market-stall-crown-chest.png'); sc.cycles.samples=16; sc.view_settings.view_transform='Standard'; sc.frame_set(24)
bpy.ops.render.render(write_still=True)
print('DONE')
