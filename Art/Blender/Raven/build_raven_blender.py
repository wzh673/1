import bpy, math, os
from mathutils import Vector

# Raven / 林鸦 - stylized post-apocalyptic survivor blockout.
# Blender 3.6+ / 4.x / 5.x. Run from Blender's Scripting workspace.
# Front of character is -Y; feet at Z=0.

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

def material(name, color, metal=0.0, rough=0.7):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1)
    m.use_nodes=True
    bs=m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value=(*color,1)
    bs.inputs["Metallic"].default_value=metal
    bs.inputs["Roughness"].default_value=rough
    return m

yellow=material("Worn mustard jacket",(0.48,0.29,0.055))
ochre=material("Dark ochre details",(0.22,0.13,0.035))
black=material("Charcoal tactical fabric",(0.025,0.028,0.032))
armor=material("Graphite armor",(0.07,0.075,0.08),0.25)
leather=material("Harness leather",(0.10,0.07,0.045))
steel=material("Aged steel",(0.25,0.27,0.27),0.8,0.3)
gold=material("Antique gold",(0.55,0.34,0.075),0.75,0.28)
skin=material("Skin",(0.48,0.31,0.23))
hair=material("Near-black hair",(0.018,0.016,0.02))

def finish(o,n,m,bevel=0):
    o.name=n
    if m: o.data.materials.append(m)
    if bevel:
        b=o.modifiers.new("Soft edges","BEVEL"); b.width=bevel; b.segments=2
        o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return o

def cube(n,loc,scale,m,bevel=.04):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object
    o.dimensions=scale; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return finish(o,n,m,bevel)

def ball(n,loc,scale,m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=12,radius=1,location=loc)
    o=bpy.context.object; o.scale=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return finish(o,n,m)

def rod(n,a,b,r,m,vertices=12,r2=None):
    a,b=Vector(a),Vector(b); d=b-a
    bpy.ops.mesh.primitive_cone_add(vertices=vertices,radius1=r,radius2=r if r2 is None else r2,
                                   depth=d.length,location=(a+b)/2)
    o=bpy.context.object; o.rotation_mode="QUATERNION"; o.rotation_quaternion=d.to_track_quat("Z","Y")
    return finish(o,n,m,.008)

# Boots, cargo trousers, knee pads and thigh pouches
for s,side in [(-1,"L"),(1,"R")]:
    x=.14*s
    cube(side+" boot sole",(x,-.07,.07),(.25,.42,.08),armor,.025)
    cube(side+" combat boot",(x,-.04,.19),(.22,.33,.24),black,.045)
    ball(side+" lower trouser leg",(x,0,.59),(.13,.15,.31),black)
    ball(side+" shin guard",(x,-.11,.54),(.105,.055,.26),armor)
    ball(side+" knee pad",(x,-.12,.86),(.13,.065,.11),armor)
    ball(side+" cargo thigh",(x,0,1.1),(.16,.17,.27),black)
    cube(side+" thigh pouch",(x+s*.105,-.15,1.06),(.13,.12,.21),armor,.02)
ball("Pelvis",(0,0,1.34),(.30,.20,.22),black)
cube("Utility belt",(0,-.01,1.43),(.62,.39,.075),leather,.02)
cube("Gold belt buckle",(0,-.22,1.43),(.11,.03,.085),gold,.008)
for x in (-.23,.23): cube("Belt pouch",(x,-.21,1.4),(.12,.12,.14),armor,.015)

# Torso, layered yellow jacket, arms, gloves and hood
ball("Black inner torso",(0,0,1.66),(.34,.22,.34),black)
for s,side in [(-1,"L"),(1,"R")]:
    ball(side+" yellow shoulder",(s*.30,0,1.86),(.19,.22,.16),yellow)
    ball(side+" upper sleeve",(s*.39,0,1.68),(.13,.15,.23),yellow)
    ball(side+" forearm sleeve",(s*.43,0,1.43),(.115,.13,.18),black)
    ball(side+" elbow pad",(s*.44,-.1,1.49),(.12,.06,.10),armor)
    ball(side+" glove",(s*.44,-.03,1.27),(.095,.10,.10),black)
    cube(side+" sleeve patch",(s*.49,-.145,1.78),(.095,.025,.12),ochre,.008)
cube("Jacket left panel",(-.16,-.205,1.70),(.18,.055,.36),yellow,.025)
cube("Jacket right panel",(.16,-.205,1.70),(.18,.055,.36),yellow,.025)
cube("Zipper",(0,-.24,1.68),(.02,.02,.34),steel,.004)
ball("High collar",(0,-.015,1.99),(.25,.20,.13),black)
ball("Mustard hood",(0,.16,1.94),(.27,.12,.18),yellow)
rod("Front harness left",(-.27,-.245,1.92),(.23,-.245,1.49),.03,leather,8)
rod("Front harness right",(.27,-.247,1.92),(-.23,-.247,1.49),.03,leather,8)
for x in (-.22,.22): cube("Harness buckle",(x,-.28,1.69),(.06,.025,.07),steel,.006)

# Backpack and webbing
cube("Survival backpack",(0,.235,1.72),(.43,.22,.48),armor,.05)
for s in (-1,1):
    cube("Backpack side pouch",(s*.245,.20,1.66),(.12,.18,.25),black,.025)
    cube("Backpack rear strap",(s*.17,.115,1.86),(.06,.035,.32),leather,.01)
for z in (1.57,1.77,1.91): cube("Backpack webbing",(0,.36,z),(.38,.025,.035),leather,.006)

# Neck, young male face, dark messy hair
rod("Neck",(0,0,1.94),(0,0,2.08),.08,skin,16)
ball("Head",(0,-.015,2.18),(.145,.14,.205),skin)
ball("Nose",(0,-.15,2.17),(.028,.035,.05),skin)
for s in (-1,1):
    ball("Eye",(s*.055,-.145,2.215),(.024,.012,.012),armor)
    ball("Eyebrow",(s*.055,-.15,2.245),(.04,.012,.012),hair)
ball("Hair cap",(0,.005,2.32),(.16,.15,.12),hair)
for i,x in enumerate([-.11,-.06,0,.06,.11]):
    ball("Hair fringe "+str(i),(x,-.125,2.285+.018*(i%2)),(.045,.045,.09),hair)
for s in (-1,1): ball("Side hair",(s*.13,-.005,2.22),(.045,.09,.12),hair)

# Black-gold katana diagonally across back
start=Vector((-.29,.31,.78)); end=Vector((.30,.31,2.02))
rod("Black katana scabbard",start,end,.045,black)
rod("Dark steel blade",start+Vector((.02,-.04,.05)),end-Vector((.02,-.04,.22)),.017,steel,8,.005)
hilt_end=end+Vector((.10,0,.24))
rod("Katana handle",end,hilt_end,.035,leather,10)
for t in (.2,.4,.6,.8):
    p=end.lerp(hilt_end,t)
    bpy.ops.mesh.primitive_torus_add(major_radius=.036,minor_radius=.006,location=p)
    finish(bpy.context.object,"Gold handle wrap",gold)
rod("Katana guard",end-Vector((.04,0,.015)),end+Vector((.04,0,.015)),.07,gold,12)

# Studio ground, camera and lights
ground=material("Studio ground",(.11,.12,.13))
cube("Ground",(0,0,-.12),(200,200,.2),ground,0)
bpy.ops.object.camera_add(location=(3.4,-6.5,2.6))
cam=bpy.context.object; cam.name="Raven Preview Camera"
cam.rotation_euler=(Vector((0,0,1.15))-cam.location).to_track_quat("-Z","Y").to_euler()
cam.data.lens=55; bpy.context.scene.camera=cam
for name,loc,power,size in [("Key",(-3,-4,5),900,4),("Fill",(4,-2,3),550,3),("Rim",(1,3,4),1100,3)]:
    bpy.ops.object.light_add(type="AREA",location=loc); l=bpy.context.object
    l.name=name; l.data.energy=power; l.data.shape="DISK"; l.data.size=size
    l.rotation_euler=(Vector((0,0,1.1))-l.location).to_track_quat("-Z","Y").to_euler()

# Save .blend, FBX and GLB beside this script.
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"Raven_Exports")
os.makedirs(out,exist_ok=True)
scene=bpy.context.scene
scene.render.resolution_x=1200; scene.render.resolution_y=1200; scene.render.resolution_percentage=100
scene.render.filepath=os.path.join(out,"Raven_Blockout_Preview.png")
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out,"Raven_Character_Blockout.blend"))
bpy.ops.object.select_all(action="DESELECT")
for ob in scene.objects:
    if ob.name not in {"Ground","Raven Preview Camera","Key","Fill","Rim"}: ob.select_set(True)
bpy.ops.export_scene.fbx(filepath=os.path.join(out,"Raven_Character_Blockout.fbx"),use_selection=True)
bpy.ops.export_scene.gltf(filepath=os.path.join(out,"Raven_Character_Blockout.glb"),export_format="GLB",use_selection=True)
bpy.ops.render.render(write_still=True)
print("Raven blockout exported to:",out)
