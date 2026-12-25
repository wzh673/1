import bpy
import math
import random
from mathutils import Vector

random.seed(27)

# Reset scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.meshes, bpy.data.curves, bpy.data.materials, bpy.data.cameras, bpy.data.lights):
    pass

def mat(name, color, roughness=0.9, metallic=0.0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    bs = m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (*color, 1)
    bs.inputs["Roughness"].default_value = roughness
    bs.inputs["Metallic"].default_value = metallic
    return m

asphalt = mat("Asphalt | cracked charcoal", (0.075,0.082,0.078))
concrete = mat("Concrete | weathered grey", (0.28,0.29,0.27))
concrete_dark = mat("Concrete | soot stained", (0.13,0.14,0.13))
rust = mat("Metal | oxidized rust", (0.24,0.085,0.035), 0.72, 0.45)
metal = mat("Metal | dark steel", (0.055,0.065,0.063), 0.55, 0.7)
glass = mat("Glass | dusty opaque", (0.045,0.075,0.075), 0.35, 0.15)
dirt = mat("Earth | dead soil", (0.12,0.105,0.075))
yellow = mat("Paint | faded hazard yellow", (0.52,0.36,0.08))
brick = mat("Brick | burnt umber", (0.19,0.105,0.075))

def cube(name, loc, scale, material, bevel=0.0, rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o=bpy.context.object
    o.name=name
    o.dimensions=scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if rot: o.rotation_euler=rot
    if material: o.data.materials.append(material)
    if bevel:
        mod=o.modifiers.new("Worn edges","BEVEL"); mod.width=bevel; mod.segments=2
        o.modifiers.new("Weighted corner normals","WEIGHTED_NORMAL")
    return o

def cyl(name, loc, radius, depth, material, vertices=12, rot=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc, rotation=rot or (0,0,0))
    o=bpy.context.object; o.name=name
    if material:o.data.materials.append(material)
    return o

def beam(name, a, b, radius, material):
    mid=(Vector(a)+Vector(b))/2
    direction=Vector(b)-Vector(a)
    o=cyl(name, mid, radius, direction.length, material, 8)
    o.rotation_euler=direction.to_track_quat('Z','Y').to_euler()
    return o

# Ground and broken roadway
cube("Terrain base",(0,0,-0.55),(48,42,1),dirt)
cube("Broken asphalt road",(0,-2,0.02),(12,42,0.18),asphalt,0.12)
for i in range(18):
    x=random.choice([-5.2,-3.8,3.9,5.3])+random.uniform(-.5,.5)
    y=random.uniform(-18,18)
    cube("Road fracture",(x,y,0.12),(random.uniform(.7,2.2),.07,.025),concrete_dark,0.02, (0,0,random.uniform(-.7,.7)))
# Faded lane markings
for y in range(-17,18,5):
    cube("Faded road marking",(0.0,y,0.125),(.16,2.0,.018),yellow,0.015)

# Ruined building shells on both sides
for side in (-1,1):
    for idx,y in enumerate((-13,-4,5,14)):
        x=side*11.0
        height=random.uniform(8.5,13.5)
        width=random.uniform(6.5,8.0)
        depth=7.0
        cube("Ruined building mass",(x,y,height/2),(width,depth,height),brick if idx%2 else concrete_dark,.12)
        # broken roofline / exposed top slab
        cube("Broken rooftop slab",(x,y,height+.12),(width+.25,depth+.2,.3),concrete,.08)
        # facade windows, some missing
        for row in range(3):
            for col in range(2):
                wx=x-side*(width/2+.015)
                wy=y+(col-.5)*2.5
                wz=2.1+row*2.7
                if random.random()>.18:
                    cube("Black empty window",(wx,wy,wz),(0.06,1.35,1.65),glass,.025)
                    # broken sill
                    cube("Window sill",(wx-side*.05,wy,wz-.9),(.22,1.6,.13),concrete,.025)
        # exposed rebar
        for r in range(4):
            px=x+random.uniform(-width*.42,width*.42)
            py=y+random.uniform(-depth*.4,depth*.4)
            beam("Exposed rebar",(px,py,height),(px+random.uniform(-.4,.4),py+random.uniform(-.3,.3),height+random.uniform(.8,1.8)),.035,rust)
        # collapsed facade rubble
        for n in range(12):
            rx=x-side*random.uniform(4.2,6.0)
            ry=y+random.uniform(-4.5,4.5)
            rz=.25
            cube("Facade rubble",(rx,ry,rz),(random.uniform(.5,1.6),random.uniform(.4,1.3),random.uniform(.3,.9)),random.choice([concrete,brick,concrete_dark]),.06,(random.random(),random.random(),random.random()))

# Scattered debris, slabs, pipes and barriers
for i in range(45):
    x=random.uniform(-8,8); y=random.uniform(-19,19)
    if abs(x)<2 and random.random()<.75: continue
    cube("Scattered rubble",(x,y,.18),(random.uniform(.25,1.2),random.uniform(.25,1.0),random.uniform(.15,.55)),random.choice([concrete,concrete_dark,brick]),.04,(random.random(),random.random(),random.random()))
for x,y in [(-4,-7),(4,8),(-3,15)]:
    cube("Road barricade",(x,y,.65),(2.8,.55,1.25),concrete,.12,(0,0,random.uniform(-.2,.2)))
    for k in range(3):
        cube("Hazard stripe",(x-0.8+k*.8,y-.29,.7),(.28,.025,.9),yellow,.01,(0,0,-.55))

# Rusted abandoned car, simplified readable silhouette
cx,cy=1.8,-6.0
cube("Abandoned car chassis",(cx,cy,.75),(2.0,4.4,.65),rust,.18)
cube("Car cabin",(cx,cy+.15,1.45),(1.75,2.2,.95),concrete_dark,.18)
cube("Windshield",(cx,cy-1.0,1.55),(1.78,.035,.65),glass,.02, (math.radians(18),0,0))
for wx in (-1,1):
    for wy in (-1.45,1.35):
        cyl("Worn rubber tire",(cx+wx*1.02,cy+wy,.55),.48,.22,metal,16,(0,math.pi/2,0))
# broken door panel
cube("Loose car door",(cx+1.45,cy+.3,.85),(.12,1.4,.8),rust,.05,(0,0,.25))

# Barrels and street furniture
for x,y in [(-4,-12),(5,3),(-6,7)]:
    cyl("Rusty oil drum",(x,y,.62),.42,1.2,rust,16)
    cyl("Oil drum rim",(x,y,1.22),.44,.08,metal,16)
# leaning streetlight
beam("Bent streetlight pole",(-6,-2,0),(-6.7,-2,7),.12,metal)
beam("Streetlight arm",(-6.7,-2,7),(-5.7,-2,7.4),.09,metal)
cube("Streetlight lamp",(-5.55,-2,7.35),(.65,.35,.2),yellow,.06)

# Sparse dead trees
for tx,ty in [(-7,12),(7,-14),(7,15)]:
    beam("Dead tree trunk",(tx,ty,0),(tx+.2,ty,4.8),.18,concrete_dark)
    for j in range(5):
        z=1.5+j*.55
        beam("Dead tree branch",(tx+.05,ty,z),(tx+random.uniform(-1.5,1.5),ty+random.uniform(-.5,.5),z+random.uniform(.5,1.4)),.07,concrete_dark)

# Atmosphere, camera and lighting
world=bpy.context.scene.world
world.color=(0.12,0.12,0.12)
world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(0.16,0.18,0.17,1)
world.node_tree.nodes["Background"].inputs[1].default_value=0.35

bpy.ops.object.camera_add(location=(16,-23,10))
cam=bpy.context.object; cam.name="Wasteland cinematic camera"
target=Vector((0,0,4.2))
cam.rotation_euler=(target-Vector(cam.location)).to_track_quat('-Z','Y').to_euler()
cam.data.lens=35
bpy.context.scene.camera=cam

bpy.ops.object.light_add(type='AREA', location=(1,-4,18))
key=bpy.context.object; key.name="Overcast sky softbox"; key.data.energy=3200; key.data.shape='DISK'; key.data.size=18
key.rotation_euler=(Vector((0,0,0))-Vector(key.location)).to_track_quat('-Z','Y').to_euler()

scene=bpy.context.scene
scene.render.engine='BLENDER_EEVEE'
scene.eevee.use_gtao=True
scene.eevee.gtao_distance=3
scene.eevee.gtao_factor=1.35
scene.render.resolution_x=1280
scene.render.resolution_y=720
scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.render.filepath='//Wasteland_Street_Preview.png'
scene.view_settings.view_transform='Standard'
scene.view_settings.look='Medium High Contrast'
scene.view_settings.exposure=-0.4
scene.view_settings.gamma=1.0
scene.render.film_transparent=False
scene.camera.data.dof.use_dof=False

# Fog volume for distant silhouettes
fogmat=bpy.data.materials.new("Atmosphere | dusty fog")
fogmat.use_nodes=True
nodes=fogmat.node_tree.nodes
nodes.clear()
out=nodes.new("ShaderNodeOutputMaterial")
vol=nodes.new("ShaderNodeVolumePrincipled")
vol.inputs["Color"].default_value=(0.48,0.52,0.48,1)
vol.inputs["Density"].default_value=0.012
fogmat.node_tree.links.new(vol.outputs["Volume"],out.inputs["Volume"])
fog=cube("Dust haze volume",(0,0,8),(42,38,18),None)
fog.data.materials.append(fogmat)

# Save editable Blender scene
outdir=bpy.path.abspath("//Scene_Exports")
import os
os.makedirs(outdir,exist_ok=True)
blend_path=os.path.join(outdir,"Wasteland_Ruined_Street.blend")
bpy.ops.wm.save_as_mainfile(filepath=blend_path)

# Render preview
scene.render.filepath=os.path.join(outdir,"Wasteland_Street_Preview.png")
bpy.ops.render.render(write_still=True)

# Export mesh-only FBX for Unreal; keep Blender project with cameras/lights/fog intact
bpy.ops.object.select_all(action='DESELECT')
for obj in scene.objects:
    if obj.type=='MESH' and obj.name!="Dust haze volume":
        obj.select_set(True)
bpy.context.view_layer.objects.active=next((o for o in scene.objects if o.select_get()),None)
fbx_path=os.path.join(outdir,"Wasteland_Ruined_Street.fbx")
bpy.ops.export_scene.fbx(filepath=fbx_path, use_selection=True, apply_unit_scale=True, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y', object_types={'MESH'}, bake_space_transform=True)
print("WASTELAND_SCENE_OK",blend_path,fbx_path)
