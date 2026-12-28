"""
Mau chuan game 3D ban ta thuc muot ma (kieu InZOI / FF7 Remake / Genshin-smooth contours)
giu 100% guong mat that cua nhan vat (Xuan Linh) nhung khu sach luoi lom chom, bong gat va loi nach/toc:
  - Nan ty le dau/ham khop anh 2D guong-mat.png
  - Subdivision Surface + Smooth + Genshin Face Normal Transfer (mix 0.38) -> duong cong mat/ma/cam muot ma
  - Lam min da bao toan canh (edge-preserving skin polish) tren texture da -> giu net mat/moi/not ruoi, xoa nhieu
  - Sua loi nach ao + Subsurf ao/quan/giay + khoi phuc mau xanh navy dam (bo loi Sheen trang bac mau)
  - Tinh chinh toc den muot tu nhien + lap kin khe thai duong
  - Giu nguyen 53 xuong Armature & 3 animation (Di bo, Dung tho, Vay tay), xuat .blend & .glb sach

Chay:
  blender --background xuan-linh.blend --python mau_chuan_game_muot.py -- --out <dir> --blend <out.blend> --glb <out.glb>
"""

import argparse
import math
import os
import sys
import bmesh
import bpy
import mathutils
import numpy as np


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True)
    p.add_argument("--blend", default="")
    p.add_argument("--glb", default="")
    return p.parse_args(argv)


def mix_rgba(nt, blend_type, fac, sock_a, sock_b):
    m = nt.nodes.new("ShaderNodeMix")
    m.data_type = "RGBA"
    m.blend_type = blend_type
    m.inputs[0].default_value = fac
    nt.links.new(sock_a, m.inputs[6])
    nt.links.new(sock_b, m.inputs[7])
    return m.outputs[2]


def find_img_node(nt, keyword=""):
    for n in nt.nodes:
        if n.type == "TEX_IMAGE" and n.image:
            if not keyword or keyword in n.image.name.lower():
                return n
    return None


# ---------------------------------------------------------------------------
# 1. LAM MIN TEXTURE DA BAO TOAN CANH (Bilateral-like NumPy polish)
# ---------------------------------------------------------------------------
def polish_skin_image(img):
    """Lam min nhe nhieu JPEG & dom da nhung giu sac net mat, long may, moi, not ruoi."""
    w, h = img.size
    if w == 0 or h == 0:
        return
    px = np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4)
    rgb = px[..., :3]

    # Simple 5x5 edge-preserving bilateral approximation in pure NumPy (fast!)
    pad = np.pad(rgb, ((2, 2), (2, 2), (0, 0)), mode="edge")
    acc = np.zeros_like(rgb)
    wsum = np.zeros((h, w, 1), dtype=np.float32)
    sigma_r2 = 2.0 * (0.048 ** 2)  # Nho -> giu chat bien sac net (long may, moi, not ruoi)
    for dy in (-2, -1, 0, 1, 2):
        for dx in (-2, -1, 0, 1, 2):
            sp_w = math.exp(-(dx * dx + dy * dy) / 4.5)
            nbr = pad[2 + dy : 2 + dy + h, 2 + dx : 2 + dx + w]
            diff2 = np.sum((nbr - rgb) ** 2, axis=-1, keepdims=True)
            wt = sp_w * np.exp(-diff2 / sigma_r2)
            acc += nbr * wt
            wsum += wt
    smooth_rgb = acc / np.maximum(wsum, 1e-6)

    # Pha 62% min + 38% goc de giu net tu nhien cua nguoi that (khong gia nhua)
    out_rgb = rgb * 0.38 + smooth_rgb * 0.62
    # Tang nhe do trong treo & am ap kieu game AAA
    out_rgb = np.clip(out_rgb * np.array([1.02, 1.005, 0.995], dtype=np.float32), 0.0, 1.0)
    px[..., :3] = out_rgb
    img.pixels.foreach_set(px.ravel())
    img.update()
    try:
        img.pack()
    except Exception:
        pass


# ---------------------------------------------------------------------------
# 2. SUA HINH KHOI & BO MUOT LUOI (Ty le dau, nach ao, Subsurf, Face Normals)
# ---------------------------------------------------------------------------
def sua_hinh_khoi_muot():
    # A. Nan ty le dau/mat khop anh 2D guong-mat.png
    for name in ("Da", "Toc", "Soi"):
        obj = bpy.data.objects.get(name)
        if not obj or obj.type != "MESH":
            continue
        mw = obj.matrix_world
        mwi = mw.inverted()
        for v in obj.data.vertices:
            p = mw @ v.co
            if p.z < 1.42:
                continue
            w_temple = math.exp(-((p.z - 1.595) / 0.042) ** 2)
            w_jaw = math.exp(-((p.z - 1.482) / 0.032) ** 2)
            scale_x = 1.0 - 0.105 * w_temple + 0.085 * w_jaw
            p.x *= scale_x
            if p.y < -0.05:
                p.y += 0.004 * w_temple
            v.co = mwi @ p
        obj.data.update()

    # B. Lap nhe phan vien thai duong cua Toc de khong bi ho mang toi
    toc = bpy.data.objects.get("Toc")
    if toc and toc.type == "MESH":
        mw = toc.matrix_world
        mwi = mw.inverted()
        for v in toc.data.vertices:
            p = mw @ v.co
            if 1.54 < p.z < 1.63 and abs(p.x) > 0.062 and p.y < -0.02:
                p.x *= 1.022
                v.co = mwi @ p
        toc.data.update()

    # C. Sua loi keo mang nach ao (Ao)
    ao = bpy.data.objects.get("Ao")
    if ao and ao.type == "MESH":
        mw = ao.matrix_world
        mwi = mw.inverted()
        for v in ao.data.vertices:
            p = mw @ v.co
            # Vung nach bi phong ra ngoai (z = 1.06..1.19, |x| = 0.165..0.228)
            if 1.05 < p.z < 1.20 and 0.165 < abs(p.x) < 0.228:
                wz = math.exp(-((p.z - 1.135) / 0.042) ** 2)
                wx = math.exp(-((abs(p.x) - 0.195) / 0.025) ** 2)
                p.x *= (1.0 - 0.11 * wz * wx)
                v.co = mwi @ p
        ao.data.update()

        bm = bmesh.new()
        bm.from_mesh(ao.data)
        armpit_vs = [
            v for v in bm.verts
            if 1.06 < (mw @ v.co).z < 1.24 and 0.145 < abs((mw @ v.co).x) < 0.235
        ]
        if armpit_vs:
            for _ in range(3):
                bmesh.ops.smooth_vert(bm, verts=armpit_vs, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
        bm.to_mesh(ao.data)
        bm.free()
        ao.data.update()

    # D. Bat Smooth Shading + Subdivision Surface (bo tron moi goc canh lom chom!)
    for name, lv in (("Da", 1), ("Ao", 1), ("Quan", 1), ("Giay", 1), ("Mat", 1), ("Toc", 1)):
        o = bpy.data.objects.get(name)
        if not o or o.type != "MESH":
            continue
        for poly in o.data.polygons:
            poly.use_smooth = True
        # Chen Subsurf truoc Armature de bien dang xuong muot hon
        sub = o.modifiers.new("SmoothSubsurf", "SUBSURF")
        sub.levels = lv
        sub.render_levels = lv
        # Dat Smooth nhe sau Subsurf cho Ao/Quan
        if name in ("Ao", "Quan"):
            sm = o.modifiers.new("GentleSmooth", "SMOOTH")
            sm.factor = 0.35
            sm.iterations = 2

    # E. Bi quyet Genshin / InZOI: Face Normal Transfer (mix 0.36) tren phan dau cua Da
    # giup anh sang tren ma, song mui, cam chuyen cuc muot ma khong mat net nguoi that!
    da = bpy.data.objects.get("Da")
    if da and da.type == "MESH":
        mw = da.matrix_world
        vg = da.vertex_groups.new(name="HeadSmoothNormals")
        for v in da.data.vertices:
            z = (mw @ v.co).z
            if z > 1.43:
                w = min(1.0, (z - 1.43) / 0.05)
                vg.add([v.index], w, "REPLACE")

        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.115, location=(0.0, -0.055, 1.545))
        proxy = bpy.context.active_object
        proxy.name = "FaceNormalProxy"
        proxy.scale = (0.85, 1.0, 1.15)
        bpy.ops.object.transform_apply(scale=True)
        for p in proxy.data.polygons:
            p.use_smooth = True
        proxy.hide_render = True
        proxy.hide_viewport = True

        dt = da.modifiers.new("GenshinFaceNormals", "DATA_TRANSFER")
        dt.object = proxy
        dt.vertex_group = "HeadSmoothNormals"
        dt.use_loop_data = True
        dt.data_types_loops = {"CUSTOM_NORMAL"}
        dt.loop_mapping = "POLYINTERP_NEAREST"
        dt.mix_factor = 0.36


# ---------------------------------------------------------------------------
# 3. VAT LIEU BAN TA THUC MUOT MA (InZOI / GTA 6 / Genshin-smooth)
# ---------------------------------------------------------------------------
def nang_cap_vat_lieu():
    # A. Da (min, am ap, co SSS mem, khong lom chom normal)
    da = bpy.data.materials.get("Da")
    if da and da.node_tree:
        nt = da.node_tree
        bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        tex_col = find_img_node(nt, "t_da.jpg")
        nrm_node = next((n for n in nt.nodes if n.type == "NORMAL_MAP"), None)

        if tex_col and tex_col.image:
            polish_skin_image(tex_col.image)
            hsv = nt.nodes.new("ShaderNodeHueSaturation")
            hsv.inputs["Saturation"].default_value = 1.05
            hsv.inputs["Value"].default_value = 0.99

            # AO rat mem co sac hong dao (khong bi den xam!)
            ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
            ao.samples = 8
            ao.inputs["Distance"].default_value = 0.04
            ao_ramp = nt.nodes.new("ShaderNodeValToRGB")
            ao_ramp.color_ramp.elements[0].position = 0.25
            ao_ramp.color_ramp.elements[0].color = (0.82, 0.66, 0.60, 1.0)
            ao_ramp.color_ramp.elements[1].position = 0.95
            ao_ramp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
            nt.links.new(tex_col.outputs["Color"], hsv.inputs["Color"])
            nt.links.new(ao.outputs["AO"], ao_ramp.inputs["Fac"])
            res = mix_rgba(nt, "MULTIPLY", 0.42, hsv.outputs["Color"], ao_ramp.outputs["Color"])
            nt.links.new(res, bsdf.inputs["Base Color"])

            # Roughness mem mai (0.40..0.54) -> da min sang nhu game InZOI / FF7R
            bw = nt.nodes.new("ShaderNodeRGBToBW")
            mr = nt.nodes.new("ShaderNodeMapRange")
            mr.inputs["From Min"].default_value = 0.20
            mr.inputs["From Max"].default_value = 0.80
            mr.inputs["To Min"].default_value = 0.40
            mr.inputs["To Max"].default_value = 0.54
            nt.links.new(tex_col.outputs["Color"], bw.inputs["Color"])
            nt.links.new(bw.outputs["Val"], mr.inputs["Value"])
            nt.links.new(mr.outputs["Result"], bsdf.inputs["Roughness"])

        if "Subsurface Weight" in bsdf.inputs:
            bsdf.inputs["Subsurface Weight"].default_value = 0.38
        if "Subsurface Scale" in bsdf.inputs:
            bsdf.inputs["Subsurface Scale"].default_value = 0.009
        if "Subsurface Radius" in bsdf.inputs:
            bsdf.inputs["Subsurface Radius"].default_value = (1.0, 0.40, 0.25)
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = 0.40
        if nrm_node:
            # Giam normal map tho cu xuong 0.25 de khong con lom chom!
            nrm_node.inputs["Strength"].default_value = 0.25

    # B. Mat (trong den sau, 1 dom sang nho long lanh, khong bi trang duc glare)
    mat_eye = bpy.data.materials.get("Mat")
    if mat_eye and mat_eye.node_tree:
        nt = mat_eye.node_tree
        bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        bsdf.inputs["Roughness"].default_value = 0.12
        if "Coat Weight" in bsdf.inputs:
            bsdf.inputs["Coat Weight"].default_value = 0.18
            bsdf.inputs["Coat Roughness"].default_value = 0.04
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = 0.28

    # C. Toc (den tu nhien mem mai, khong xam, khong bong nhua)
    for mname, val, rough, spec, nstr in (
        ("Soi.001", 0.13, 0.46, 0.36, 0.35),
        ("Toc", 0.085, 0.65, 0.18, 0.25),
    ):
        m = bpy.data.materials.get(mname)
        if not m or not m.node_tree:
            continue
        nt = m.node_tree
        bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        if bsdf.inputs["Base Color"].is_linked:
            src = bsdf.inputs["Base Color"].links[0].from_socket
            hsv = nt.nodes.new("ShaderNodeHueSaturation")
            hsv.inputs["Saturation"].default_value = 0.40
            hsv.inputs["Value"].default_value = val
            nt.links.new(src, hsv.inputs["Color"])
            nt.links.new(hsv.outputs["Color"], bsdf.inputs["Base Color"])
        bsdf.inputs["Roughness"].default_value = rough
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = spec
        nrm = next((n for n in nt.nodes if n.type == "NORMAL_MAP"), None)
        if nrm:
            nrm.inputs["Strength"].default_value = nstr

    # D. Ao Polo (XANH NAVY DAM SAC NET - KHONG BI BAC XAM!), Quan Kaki, Giay Trang
    for mname, val, sat, rough, nstr in (
        ("Ao", 0.56, 1.22, 0.86, 0.38),
        ("Quan", 0.94, 1.06, 0.84, 0.35),
        ("Giay", 0.98, 0.92, 0.42, 0.35),
    ):
        m = bpy.data.materials.get(mname)
        if not m or not m.node_tree:
            continue
        nt = m.node_tree
        bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        tex = find_img_node(nt, f"t_{mname.lower()}.jpg")
        if tex:
            hsv = nt.nodes.new("ShaderNodeHueSaturation")
            hsv.inputs["Value"].default_value = val
            hsv.inputs["Saturation"].default_value = sat
            ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
            ao.samples = 8
            ao.inputs["Distance"].default_value = 0.07
            nt.links.new(tex.outputs["Color"], hsv.inputs["Color"])
            res = mix_rgba(nt, "MULTIPLY", 0.35, hsv.outputs["Color"], ao.outputs["Color"])
            nt.links.new(res, bsdf.inputs["Base Color"])
        bsdf.inputs["Roughness"].default_value = rough
        # QUAN TRONG: Sheen = 0.0 de ao xanh navy khong bi phu suong xam!
        if "Sheen Weight" in bsdf.inputs:
            bsdf.inputs["Sheen Weight"].default_value = 0.0
        nrm = next((n for n in nt.nodes if n.type == "NORMAL_MAP"), None)
        if nrm:
            nrm.inputs["Strength"].default_value = nstr


# ---------------------------------------------------------------------------
# 4. ANH SANG STUDIO GAME AAA & RENDER 4 GOC
# ---------------------------------------------------------------------------
def setup_and_render(out_dir, prefix="moi"):
    scene = bpy.context.scene
    for o in list(bpy.data.objects):
        if o.type in ("LIGHT", "CAMERA"):
            bpy.data.objects.remove(o, do_unlink=True)
    if "Xa" in bpy.data.objects:
        bpy.data.objects["Xa"].hide_render = True

    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 960
    scene.render.resolution_y = 960
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"

    if not scene.world:
        scene.world = bpy.data.worlds.new("World")
    bg = scene.world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs[0].default_value = (0.84, 0.88, 0.93, 1.0)
        bg.inputs[1].default_value = 0.72

    def add_light(name, loc, rot, energy, size, color):
        ld = bpy.data.lights.new(name, "AREA")
        ld.energy = energy
        ld.size = size
        ld.color = color
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        lo.rotation_euler = rot
        scene.collection.objects.link(lo)

    # Anh sang 3 diem sang dep, ton da & khoi kieu man hinh chon nhan vat game AAA
    add_light("Key", (1.5, -2.1, 2.2), (math.radians(58), 0, math.radians(34)), 175, 1.5, (1.0, 0.96, 0.91))
    add_light("Fill", (-1.9, -1.8, 1.6), (math.radians(75), 0, math.radians(-45)), 70, 2.6, (0.86, 0.93, 1.0))
    add_light("Rim", (-0.8, 1.9, 2.1), (math.radians(118), 0, math.radians(-22)), 130, 1.4, (1.0, 0.95, 0.88))

    pts = [
        o.matrix_world @ mathutils.Vector(v)
        for o in bpy.data.objects
        if o.type == "MESH" and not o.hide_render and o.name != "Xa"
        for v in o.bound_box
    ]
    min_z = min(p.z for p in pts)
    max_z = max(p.z for p in pts)

    cam_d = bpy.data.cameras.new("Cam")
    cam_d.lens = 70
    cam = bpy.data.objects.new("Cam", cam_d)
    scene.collection.objects.link(cam)
    scene.camera = cam

    shots = [
        ("face_front", (0.0, -0.76, max_z - 0.145), (0.0, -0.10, max_z - 0.145)),
        ("face_34", (0.28, -0.70, max_z - 0.140), (0.0, -0.08, max_z - 0.145)),
        ("full_front", (0.0, -3.45, (min_z + max_z) * 0.50), (0.0, 0.0, (min_z + max_z) * 0.50)),
        ("full_34", (0.95, -3.30, (min_z + max_z) * 0.50), (0.0, 0.0, (min_z + max_z) * 0.50)),
    ]
    for name, loc, tgt in shots:
        cam.location = loc
        cam.rotation_euler = (mathutils.Vector(tgt) - mathutils.Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = os.path.join(out_dir, f"{prefix}_{name}.png")
        bpy.ops.render.render(write_still=True)


def main():
    args = parse_args()
    os.makedirs(args.out, exist_ok=True)
    blend_src = bpy.data.filepath

    # 1) Render ban cu truoc de so sanh cong bang cung 1 goc & anh sang
    setup_and_render(args.out, prefix="cu")

    # 2) Mo lai file goc, ap dung quy trinh bo muot moi
    bpy.ops.wm.open_mainfile(filepath=blend_src)
    sua_hinh_khoi_muot()
    nang_cap_vat_lieu()

    if args.blend:
        os.makedirs(os.path.dirname(args.blend), exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=args.blend)
        print("SAVED_BLEND:", args.blend)

    if args.glb:
        os.makedirs(os.path.dirname(args.glb), exist_ok=True)
        # An FaceNormalProxy khoi export glTF
        proxy = bpy.data.objects.get("FaceNormalProxy")
        if proxy:
            proxy.select_set(False)
        for o in bpy.data.objects:
            o.select_set(o.name != "FaceNormalProxy")
        bpy.ops.export_scene.gltf(
            filepath=args.glb,
            export_format="GLB",
            use_selection=True,
            export_animations=True,
            export_apply=False,
        )
        print("EXPORTED_GLB:", args.glb)

    setup_and_render(args.out, prefix="moi")


if __name__ == "__main__":
    main()
