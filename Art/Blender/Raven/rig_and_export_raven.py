import bpy
from mathutils import Vector
import os

# Raven prototype rig builder.
# Run AFTER build_raven_blender.py, with Raven_Blockout scene open.
# This creates a simple Unreal-friendly deform skeleton and rigidly binds
# each blockout mesh part to its nearest logical bone. It is a blockout rig,
# not final smooth deformation / production skinning.

def activate(obj):
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj

# Remove previous generated rig so rerunning is safe.
old = bpy.data.objects.get("Raven_GameRig")
if old:
    bpy.data.objects.remove(old, do_unlink=True)

arm_data = bpy.data.armatures.new("Raven_GameRigData")
rig = bpy.data.objects.new("Raven_GameRig", arm_data)
bpy.context.collection.objects.link(rig)
activate(rig)
bpy.ops.object.mode_set(mode="EDIT")

bones = {}
def bone(name, head, tail, parent=None, deform=True):
    b = arm_data.edit_bones.new(name)
    b.head = head
    b.tail = tail
    b.use_deform = deform
    if parent:
        b.parent = bones[parent]
        b.use_connect = False
    bones[name] = b
    return b

# Root, pelvis and spine
bone("root", (0,0,0.02), (0,0,0.18), None, False)
bone("pelvis", (0,0,1.20), (0,0,1.43), "root")
bone("spine_01", (0,0,1.43), (0,0,1.68), "pelvis")
bone("spine_02", (0,0,1.68), (0,0,1.90), "spine_01")
bone("neck", (0,0,1.90), (0,0,2.06), "spine_02")
bone("head", (0,0,2.06), (0,0,2.38), "neck")

for side, s in (("L",-1),("R",1)):
    bone("clavicle_"+side, (0,0,1.84), (s*0.28,0,1.84), "spine_02")
    bone("upperarm_"+side, (s*0.28,0,1.84), (s*0.40,0,1.59), "clavicle_"+side)
    bone("lowerarm_"+side, (s*0.40,0,1.59), (s*0.44,0,1.34), "upperarm_"+side)
    bone("hand_"+side, (s*0.44,0,1.34), (s*0.44,-0.03,1.23), "lowerarm_"+side)
    bone("thigh_"+side, (s*0.14,0,1.34), (s*0.14,0,0.91), "pelvis")
    bone("calf_"+side, (s*0.14,0,0.91), (s*0.14,0,0.27), "thigh_"+side)
    bone("foot_"+side, (s*0.14,0,0.27), (s*0.14,-0.22,0.08), "calf_"+side)

bpy.ops.object.mode_set(mode="OBJECT")
rig.show_in_front = True
rig.data.display_type = "OCTAHEDRAL"

def choose_bone(obj):
    n = obj.name.lower()
    # Props and clothing attached to torso/back
    if any(k in n for k in ("katana","backpack","hood","collar","harness","jacket","inner torso","zipper","neck")):
        return "spine_02" if "neck" not in n else "neck"
    if any(k in n for k in ("head","hair","eye","eyebrow","nose","side hair")):
        return "head"
    if any(k in n for k in ("boot","sole")):
        return "foot_L" if "l " in n or n.startswith("l ") else ("foot_R" if "r " in n or n.startswith("r ") else "foot_L")
    if "thigh" in n or "knee" in n or "cargo thigh" in n or "pouch" in n and ("thigh" in n):
        return "thigh_L" if n.startswith("l ") else ("thigh_R" if n.startswith("r ") else "pelvis")
    if "shin" in n or "lower trouser" in n:
        return "calf_L" if n.startswith("l ") else ("calf_R" if n.startswith("r ") else "calf_L")
    if any(k in n for k in ("sleeve","shoulder","elbow","glove","patch")):
        return "upperarm_L" if n.startswith("l ") else ("upperarm_R" if n.startswith("r ") else "spine_02")
    if any(k in n for k in ("belt","pelvis")):
        return "pelvis"
    return "spine_02"

# Bind each visible character mesh as a rigid weighted part.
# Rigid part weights keep the first prototype predictable; replace with
# continuous skinning after rebuilding a unified retopologized body mesh.
bound = 0
for obj in list(bpy.context.scene.objects):
    if obj.type != "MESH" or obj.name == "Ground":
        continue
    target = choose_bone(obj)
    if target not in rig.data.bones:
        target = "spine_02"
    group = obj.vertex_groups.get(target) or obj.vertex_groups.new(name=target)
    if len(obj.data.vertices):
        group.add(list(range(len(obj.data.vertices))), 1.0, "REPLACE")
    mod = obj.modifiers.new("Raven Armature", "ARMATURE")
    mod.object = rig
    obj.parent = rig
    bound += 1

# Set rest pose and select rig + character for export.
bpy.context.scene.unit_settings.system = "METRIC"
bpy.context.scene.unit_settings.scale_length = 1.0
out_dir = os.path.dirname(bpy.data.filepath)  # Keep exports beside the input .blend; avoid nested Raven_Exports folders
os.makedirs(out_dir, exist_ok=True)

bpy.ops.object.select_all(action="DESELECT")
rig.select_set(True)
for obj in bpy.context.scene.objects:
    if obj.type == "MESH" and obj.name != "Ground":
        obj.select_set(True)
bpy.context.view_layer.objects.active = rig

# Save a rigged Blender scene and export a skeletal FBX for Unreal.
blend_path = os.path.join(out_dir, "Raven_Rigged_Blockout.blend")
fbx_path = os.path.join(out_dir, "Raven_Rigged_Blockout.fbx")
bpy.ops.wm.save_as_mainfile(filepath=blend_path)
bpy.ops.export_scene.fbx(
    filepath=fbx_path,
    use_selection=True,
    object_types={"ARMATURE","MESH"},
    add_leaf_bones=False,
    bake_anim=False,
    apply_scale_options="FBX_SCALE_ALL",
    axis_forward="-Y",
    axis_up="Z",
)
print("Raven rig complete:", bound, "mesh parts bound")
print("Blender:", blend_path)
print("Unreal skeletal FBX:", fbx_path)
print("NOTE: rigid-part blockout weights; smooth deformation and animation are next.")
