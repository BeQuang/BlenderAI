"""
Script Blender 5.3 tu dong ghep dau 3D moi (tu KeenTools FaceBuilder hoac HRN / MICA)
vao than nhan vat chuan (xuan-linh-muot-chuan.blend), giu nguyen 53 xuong + 3 animation,
ap dung bo muot Genshin Face Normals va xuat .glb de so sanh truc tiep!

Cach dung:
  blender --background xuan-linh-muot-chuan.blend --python ghep_dau_vao_than.py -- ^
    --head-file <duong-dan-dau.obj-hoac-.fbx-hoac-.glb> ^
    --out-glb <xuan-linh-dau-moi.glb> ^
    --render <anh-xem-truoc.png>
"""

import argparse
import math
import os
import sys
import bpy
import mathutils


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--head-file", required=True, help="File dau 3D (.obj, .fbx, .glb)")
    p.add_argument("--out-glb", required=True, help="Duong dan xuat .glb sau khi ghep")
    p.add_argument("--render", default="", help="Duong dan anh render xem truoc")
    p.add_argument("--scale-mult", type=float, default=1.0, help="Tinh chinh nhe ty le dau (mac dinh 1.0)")
    p.add_argument("--z-offset", type=float, default=0.0, help="Tinh chinh nhe cao do dau (met)")
    return p.parse_args(argv)


def import_head(filepath):
    before = set(bpy.data.objects)
    ext = os.path.splitext(filepath)[1].lower()
    if ext == ".obj":
        bpy.ops.wm.obj_import(filepath=filepath)
    elif ext == ".fbx":
        bpy.ops.import_scene.fbx(filepath=filepath)
    elif ext in (".glb", ".gltf"):
        bpy.ops.import_scene.gltf(filepath=filepath)
    else:
        raise ValueError(f"Chua ho tro dinh dang: {ext}")
    imported = [o for o in bpy.data.objects if o not in before and o.type == "MESH"]
    if not imported:
        raise RuntimeError("Khong tim thay mesh nao trong file dau 3D!")
    # Neu co nhieu mesh thi chon mesh lon nhat (hoac join)
    bpy.ops.object.select_all(action="DESELECT")
    for o in imported:
        o.select_set(True)
    bpy.context.view_layer.objects.active = imported[0]
    if len(imported) > 1:
        bpy.ops.object.join()
    head = bpy.context.active_object
    head.name = "DauMoi"
    return head


def align_and_graft(head_obj, scale_mult=1.0, z_offset=0.0):
    da = bpy.data.objects.get("Da")
    if not da:
        raise RuntimeError("Khong tim thay mesh Da trong file than goc!")

    # 1. Tinh bounding box phan dau cu cua Da (z > 1.44)
    mw_da = da.matrix_world
    old_head_pts = [mw_da @ v.co for v in da.data.vertices if (mw_da @ v.co).z > 1.44]
    old_min = mathutils.Vector((min(p.x for p in old_head_pts), min(p.y for p in old_head_pts), min(p.z for p in old_head_pts)))
    old_max = mathutils.Vector((max(p.x for p in old_head_pts), max(p.y for p in old_head_pts), max(p.z for p in old_head_pts)))
    old_center = (old_min + old_max) * 0.5
    old_height = old_max.z - old_min.z

    # 2. Tinh bounding box dau moi va scale + dich chuyen khop tam dau cu
    bpy.ops.object.select_all(action="DESELECT")
    head_obj.select_set(True)
    bpy.context.view_layer.objects.active = head_obj
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

    mw_h = head_obj.matrix_world
    new_pts = [mw_h @ v.co for v in head_obj.data.vertices]
    new_min = mathutils.Vector((min(p.x for p in new_pts), min(p.y for p in new_pts), min(p.z for p in new_pts)))
    new_max = mathutils.Vector((max(p.x for p in new_pts), max(p.y for p in new_pts), max(p.z for p in new_pts)))
    new_center = (new_min + new_max) * 0.5
    new_height = max(1e-4, new_max.z - new_min.z)

    s = (old_height / new_height) * scale_mult
    head_obj.scale = (s, s, s)
    bpy.ops.object.transform_apply(scale=True)

    # Tinh lai tam sau khi scale
    new_pts = [head_obj.matrix_world @ v.co for v in head_obj.data.vertices]
    new_center = (
        mathutils.Vector((min(p.x for p in new_pts), min(p.y for p in new_pts), min(p.z for p in new_pts)))
        + mathutils.Vector((max(p.x for p in new_pts), max(p.y for p in new_pts), max(p.z for p in new_pts)))
    ) * 0.5
    head_obj.location += (old_center - new_center) + mathutils.Vector((0, 0, z_offset))
    bpy.ops.object.transform_apply(location=True)

    # 3. An phan dau cu tren Da (chi giu co & tay chan) bang Mask vertex group
    vg_old = da.vertex_groups.new(name="HideOldHead")
    for v in da.data.vertices:
        z = (mw_da @ v.co).z
        if z <= 1.445:
            vg_old.add([v.index], 1.0, "REPLACE")
    mask = da.modifiers.new("HideOldHeadMask", "MASK")
    mask.vertex_group = "HideOldHead"

    # An mat & mi cu (vi dau FaceBuilder/HRN da co mat moi)
    for old_part in ("Mat", "Mi"):
        o = bpy.data.objects.get(old_part)
        if o:
            o.hide_render = True
            o.hide_viewport = True

    # 4. Gan dau moi vao xuong head cua Armature 53 xuong
    arm = next((o for o in bpy.data.objects if o.type == "ARMATURE"), None)
    if arm:
        head_bone = next((b.name for b in arm.data.bones if "head" in b.name.lower()), "head")
        vg = head_obj.vertex_groups.new(name=head_bone)
        vg.add(range(len(head_obj.data.vertices)), 1.0, "REPLACE")
        mod = head_obj.modifiers.new("Armature", "ARMATURE")
        mod.object = arm

    # 5. Smooth shading + Subsurf nhe + Genshin Face Normal Transfer
    for p in head_obj.data.polygons:
        p.use_smooth = True
    proxy = bpy.data.objects.get("FaceNormalProxy")
    if proxy:
        dt = head_obj.modifiers.new("GenshinFaceNormals", "DATA_TRANSFER")
        dt.object = proxy
        dt.use_loop_data = True
        dt.data_types_loops = {"CUSTOM_NORMAL"}
        dt.loop_mapping = "POLYINTERP_NEAREST"
        dt.mix_factor = 0.25


def main():
    args = parse_args()
    head_obj = import_head(args.head_file)
    align_and_graft(head_obj, scale_mult=args.scale_mult, z_offset=args.z_offset)

    os.makedirs(os.path.dirname(args.out_glb), exist_ok=True)
    bpy.ops.object.select_all(action="DESELECT")
    for o in bpy.data.objects:
        if not o.hide_viewport and o.name != "FaceNormalProxy":
            o.select_set(True)
    bpy.ops.export_scene.gltf(
        filepath=args.out_glb,
        export_format="GLB",
        use_selection=True,
        export_animations=True,
    )
    print("EXPORTED_GRAFTED_GLB:", args.out_glb)

    if args.render:
        scene = bpy.context.scene
        scene.render.engine = "BLENDER_EEVEE"
        scene.render.resolution_x = 900
        scene.render.resolution_y = 900
        cam = next((o for o in bpy.data.objects if o.type == "CAMERA"), None)
        if not cam:
            cd = bpy.data.cameras.new("Cam")
            cd.lens = 70
            cam = bpy.data.objects.new("Cam", cd)
            scene.collection.objects.link(cam)
            scene.camera = cam
        cam.location = (0.22, -0.75, 1.54)
        cam.rotation_euler = (mathutils.Vector((0.0, -0.06, 1.54)) - cam.location).to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = args.render
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
