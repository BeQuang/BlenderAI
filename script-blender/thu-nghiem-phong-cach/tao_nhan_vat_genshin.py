"""
Dung MOI HOAN TOAN nhan vat 3D phong cach Genshin Impact (khong dung luoi 3D cu!)
dua tren dac trung ban 2D cua Xuan Linh (guong-mat.png & toan-than-v2.png):
  - Ty le nam thanh nien Genshin (~6.8 dau, cao 1.72m, duong cong bo net muot ma)
  - Dau/mat anime min voi Face Normal Transfer (bi quyet cua Genshin de bong mat luon dep)
  - Toc 3D bo khoi thanh manh (flat-ribbon sculpted locks), re ngoi lech trai giong 2D
  - Ao polo xanh navy co co be 3D + nep cuc ao + tay ao bo gon, quan kaki, giay sneaker trang
  - Cel-shading 2-3 bac + bong am mau + vien muc mong thanh manh
  - Co Armature co ban va xuat thang ra .glb

Chay:
  blender --background --factory-startup --python tao_nhan_vat_genshin.py -- --out <dir> --glb <path.glb>
"""

import argparse
import math
import os
import random
import sys
import bmesh
import bpy
import mathutils

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)
try:
    import tao_texture_genshin as texgen
except Exception:
    texgen = None


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True)
    p.add_argument("--glb", default="")
    p.add_argument("--blend", default="")
    return p.parse_args(argv)


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def set_smooth(obj):
    if obj and obj.type == "MESH":
        for p in obj.data.polygons:
            p.use_smooth = True


def create_lathe_part(name, rings, n_seg=28, cap_top=True, cap_bot=True, u_scale=1.0):
    """
    Tao khoi tron xoay bien dang tu danh sach vong:
    rings: list of (z, rx, ry, y_off, x_off)
    """
    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")
    ring_verts = []
    for z, rx, ry, y_off, x_off in rings:
        row = []
        for i in range(n_seg):
            a = (i / n_seg) * math.tau
            x = x_off + math.cos(a) * rx
            y = y_off + math.sin(a) * ry
            row.append(bm.verts.new((x, y, z)))
        ring_verts.append(row)

    n_r = len(ring_verts)
    for r in range(n_r - 1):
        for i in range(n_seg):
            ni = (i + 1) % n_seg
            f = bm.faces.new((ring_verts[r][i], ring_verts[r][ni], ring_verts[r + 1][ni], ring_verts[r + 1][i]))
            u0, u1 = (i / n_seg) * u_scale, ((i + 1) / n_seg) * u_scale
            v0, v1 = r / max(1, n_r - 1), (r + 1) / max(1, n_r - 1)
            for loop, uv in zip(f.loops, ((u0, v0), (u1, v0), (u1, v1), (u0, v1))):
                loop[uv_layer].uv = uv

    if cap_bot:
        z, _, _, y_off, x_off = rings[0]
        c = bm.verts.new((x_off, y_off, z))
        for i in range(n_seg):
            ni = (i + 1) % n_seg
            bm.faces.new((c, ring_verts[0][ni], ring_verts[0][i]))
    if cap_top:
        z, _, _, y_off, x_off = rings[-1]
        c = bm.verts.new((x_off, y_off, z))
        for i in range(n_seg):
            ni = (i + 1) % n_seg
            bm.faces.new((c, ring_verts[-1][i], ring_verts[-1][ni]))

    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    obj = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(obj)
    set_smooth(obj)
    return obj


# ---------------------------------------------------------------------------
# 1. DAU & MAT ANIME GENSHIN (Smooth Curves + Front UV + Sphere Normal Transfer)
# ---------------------------------------------------------------------------
def build_head():
    # Tam dau o z = 1.565, cam o z = 1.448, dinh dau o z = 1.678
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=32, radius=1.0)
    uv_layer = bm.loops.layers.uv.new("UVMap")

    cx, cy, cz = 0.0, 0.0, 1.568
    rx, ry, rz = 0.095, 0.106, 0.114

    for v in bm.verts:
        nx, ny, nz = v.co.x, v.co.y, v.co.z
        # 1) Dang mat anime thanh thoat (cam V mem, ma tron nhe, tran gon)
        x = nx * rx
        y = ny * ry
        z = nz * rz

        if nz < 0.0:
            # Thuon dan ve cam thanh duong cong mem mai kieu Genshin
            t = -nz  # 0..1
            taper = 1.0 - 0.44 * (t ** 1.35)
            x *= taper
            # Day nhe cam ra truoc mot chut cho goi cam & thanh thoat
            if ny < 0:
                y *= 0.94 - 0.10 * (t ** 1.5)
                z -= 0.006 * (t ** 2)
            else:
                y *= 0.85
        else:
            # Dinh dau tron deu, hoi gon phan thai duong
            x *= 1.0 - 0.05 * (nz ** 1.5)

        # 2) Bo phang nhe mat truoc (ny < 0) de mat anime khong bi loi bong
        if ny < -0.25:
            flat = (-ny - 0.25) / 0.75
            # Vung mat hoi lom rat nhe, ma hoi bau nhe
            eye_l = math.exp(-((nx + 0.34) / 0.20) ** 2 - ((nz - 0.03) / 0.15) ** 2)
            eye_r = math.exp(-((nx - 0.34) / 0.20) ** 2 - ((nz - 0.03) / 0.15) ** 2)
            y += 0.0045 * (eye_l + eye_r)

            # Song mui thanh manh nho nhe kieu anime (khong to be!)
            nose = math.exp(-((nx) / 0.09) ** 2 - ((nz + 0.14) / 0.18) ** 2) * max(0.0, -ny)
            nose_tip = math.exp(-((nx) / 0.075) ** 2 - ((nz + 0.22) / 0.09) ** 2)
            y -= 0.009 * nose + 0.007 * nose_tip

            # Moi hoi nho nhe mem mai
            lip = math.exp(-((nx) / 0.18) ** 2 - ((nz + 0.45) / 0.08) ** 2)
            y -= 0.004 * lip

        v.co = mathutils.Vector((cx + x, cy + y, cz + z))

    # Front-projected UV chinh xac cho face_genshin.png
    # Trung tam mat o (x=0, z=1.568), pham vi x in [-0.115, 0.115], z in [1.430, 1.690]
    for f in bm.faces:
        for loop in f.loops:
            p = loop.vert.co
            if p.y < 0.02:
                u = 0.5 + (p.x / 0.235)
                v = 0.5 + ((p.z - 1.564) / 0.255)
                loop[uv_layer].uv = (max(0.02, min(0.98, u)), max(0.02, min(0.98, v)))
            else:
                # Sau gay lay mau da deu
                loop[uv_layer].uv = (0.12, 0.88)

    me = bpy.data.meshes.new("Head")
    bm.to_mesh(me)
    bm.free()
    head = bpy.data.objects.new("Head", me)
    bpy.context.scene.collection.objects.link(head)
    set_smooth(head)

    # Tai anime 2 ben (bo tron mem mai)
    for side in (-1, 1):
        bm_e = bmesh.new()
        bmesh.ops.create_uvsphere(bm_e, u_segments=16, v_segments=12, radius=1.0)
        uv_e = bm_e.loops.layers.uv.new("UVMap")
        for v in bm_e.verts:
            v.co = mathutils.Vector((
                side * (0.094 + v.co.x * 0.013),
                0.008 + v.co.y * 0.016 - side * v.co.x * 0.005,
                1.555 + v.co.z * 0.025,
            ))
        for f in bm_e.faces:
            for l in f.loops:
                l[uv_e].uv = (0.15, 0.85)
        me_e = bpy.data.meshes.new(f"Ear_{side}")
        bm_e.to_mesh(me_e)
        bm_e.free()
        ear = bpy.data.objects.new(f"Ear_{side}", me_e)
        bpy.context.scene.collection.objects.link(ear)
        set_smooth(ear)

    # Bi quyet Genshin Impact: Sphere Normal Transfer cho Head de bong mat luon muot!
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.14, location=(0, -0.02, 1.57))
    proxy = bpy.context.active_object
    proxy.name = "FaceNormalProxy"
    set_smooth(proxy)
    proxy.hide_render = True
    proxy.hide_viewport = True

    dt = head.modifiers.new("SmoothFaceNormals", "DATA_TRANSFER")
    dt.object = proxy
    dt.use_loop_data = True
    dt.data_types_loops = {"CUSTOM_NORMAL"}
    dt.loop_mapping = "POLYINTERP_NEAREST"
    dt.mix_factor = 0.72  # Giu 28% chi tiet mui/cam, 72% tron muot kieu anime

    return head


# ---------------------------------------------------------------------------
# 2. TOC 3D GENSHIN (Ribbon-profile sculpted locks, re ngoi lech trai giong 2D)
# ---------------------------------------------------------------------------
def build_genshin_hair():
    # Tao scalp cap tron min om sat dinh & sau dau
    bm_c = bmesh.new()
    bmesh.ops.create_uvsphere(bm_c, u_segments=32, v_segments=20, radius=1.0)
    uv_c = bm_c.loops.layers.uv.new("UVMap")
    for v in bm_c.verts:
        nx, ny, nz = v.co.x, v.co.y, v.co.z
        # Chi phu phan toc (khong che mat truoc)
        if ny < -0.15 and nz < 0.35:
            v.co = mathutils.Vector((nx * 0.088, ny * 0.088, 1.568 + nz * 0.095))
        else:
            v.co = mathutils.Vector((nx * 0.101, ny * 0.112 + 0.004, 1.576 + nz * 0.118))
    for f in bm_c.faces:
        for l in f.loops:
            l[uv_c].uv = (0.5, 0.2)
    me_c = bpy.data.meshes.new("HairCap")
    bm_c.to_mesh(me_c)
    bm_c.free()
    cap = bpy.data.objects.new("HairCap", me_c)
    bpy.context.scene.collection.objects.link(cap)
    set_smooth(cap)

    # Profile tiet dien det hinh luoi liem (flat crescent ribbon) dac trung toc Genshin!
    prof_data = bpy.data.curves.new("HairRibbonProf", type="CURVE")
    prof_data.dimensions = "2D"
    ps = prof_data.splines.new("POLY")
    ps.use_cyclic_u = True
    prof_pts = [
        (-0.018, 0.000, 0, 1),
        (-0.010, 0.0055, 0, 1),
        (0.000, 0.0075, 0, 1),
        (0.010, 0.0055, 0, 1),
        (0.018, 0.000, 0, 1),
        (0.008, -0.0025, 0, 1),
        (-0.008, -0.0025, 0, 1),
    ]
    ps.points.add(len(prof_pts) - 1)
    for i, pt in enumerate(prof_pts):
        ps.points[i].co = pt
    prof_obj = bpy.data.objects.new("HairRibbonProfObj", prof_data)
    bpy.context.scene.collection.objects.link(prof_obj)
    prof_obj.hide_render = True
    prof_obj.hide_viewport = True

    # Taper curve (nhon muot o ngon, day o giua)
    taper_data = bpy.data.curves.new("HairTaper", type="CURVE")
    taper_data.dimensions = "2D"
    ts = taper_data.splines.new("POLY")
    t_pts = [(0.0, 0.55, 0, 1), (0.22, 1.0, 0, 1), (0.62, 0.85, 0, 1), (0.86, 0.36, 0, 1), (1.0, 0.02, 0, 1)]
    ts.points.add(len(t_pts) - 1)
    for i, pt in enumerate(t_pts):
        ts.points[i].co = pt
    taper_obj = bpy.data.objects.new("HairTaperObj", taper_data)
    bpy.context.scene.collection.objects.link(taper_obj)
    taper_obj.hide_render = True
    taper_obj.hide_viewport = True

    curve_data = bpy.data.curves.new("GenshinHair", type="CURVE")
    curve_data.dimensions = "3D"
    curve_data.resolution_u = 10
    curve_data.bevel_mode = "OBJECT"
    curve_data.bevel_object = prof_obj
    curve_data.taper_object = taper_obj
    curve_data.use_fill_caps = True

    def add_lock(pts, rad=1.0, tilt=0.0):
        sp = curve_data.splines.new("NURBS")
        sp.points.add(len(pts) - 1)
        for i, p in enumerate(pts):
            sp.points[i].co = (p[0], p[1], p[2], 1.0)
            sp.points[i].radius = rad
            sp.points[i].tilt = tilt
        sp.use_endpoint_u = True
        sp.order_u = min(4, len(pts))

    # A. Mai truoc re ngoi lech trai (parted bangs giong guong-mat.png, lo tran chu V thanh thoat)
    bang_specs = [
        # (x_start, x_mid, x_end, z_end, rad, tilt)
        # Ben phai ngoi re (vuot nhe sang phai)
        (-0.015, 0.008, 0.032, 1.612, 0.92, -0.25),
        (-0.005, 0.026, 0.056, 1.598, 1.05, -0.35),
        (0.014, 0.048, 0.078, 1.584, 1.02, -0.45),
        (0.036, 0.072, 0.095, 1.565, 0.95, -0.60),
        # Ben trai ngoi re (vuot nhe sang trai)
        (-0.022, -0.044, -0.068, 1.602, 0.96, 0.30),
        (-0.036, -0.066, -0.088, 1.586, 1.02, 0.45),
        (-0.052, -0.080, -0.098, 1.562, 0.92, 0.62),
        # 2 soi mai mong buong nhe giua tran (tao net tu nhien anime)
        (-0.012, -0.006, 0.004, 1.606, 0.55, 0.0),
        (-0.020, -0.030, -0.040, 1.608, 0.52, 0.15),
    ]
    for xs, xm, xe, ze, rad, tilt in bang_specs:
        add_lock(
            [
                (xs * 0.75, -0.025, 1.696),
                (xs, -0.082, 1.682),
                (xm, -0.106, (1.682 + ze) * 0.52),
                (xe, -0.098 + abs(xe) * 0.25, ze),
            ],
            rad=rad,
            tilt=tilt,
        )

    # B. Mai toc hai ben tai (sideburns om gon, duong cong mem)
    for side in (-1, 1):
        for k, (y0, z_end, rad) in enumerate([(-0.050, 1.525, 0.85), (-0.025, 1.515, 0.95), (0.008, 1.512, 1.00), (0.040, 1.505, 1.05)]):
            add_lock(
                [
                    (side * 0.045, y0 * 0.6, 1.692),
                    (side * 0.096, y0 - 0.008, 1.648),
                    (side * 0.108, y0 - 0.005, 1.585),
                    (side * 0.098, y0 + 0.002, z_end),
                ],
                rad=rad,
                tilt=side * 1.35,
            )

    # C. Dinh dau bong benh (crown volume locks - tao dang dau dep kieu Genshin)
    for i in range(12):
        ang = (i / 12.0) * math.tau
        ca, sa = math.cos(ang), math.sin(ang)
        if sa < -0.55:
            continue
        add_lock(
            [
                (-0.012, 0.005, 1.702),
                (ca * 0.058, sa * 0.065, 1.706),
                (ca * 0.105, sa * 0.114, 1.645),
                (ca * 0.108, sa * 0.116, 1.565),
            ],
            rad=1.08,
            tilt=ang + math.pi * 0.5,
        )

    # D. Sau gay (back layered locks bo gon ve co)
    for i in range(11):
        t = (i / 10.0) * 2.0 - 1.0
        ang = t * 1.15
        sx, sy = math.sin(ang), math.cos(ang)
        z_bot = 1.472 + 0.018 * abs(t)
        add_lock(
            [
                (sx * 0.06, sy * 0.06, 1.675),
                (sx * 0.102, sy * 0.114, 1.615),
                (sx * 0.096, sy * 0.108, 1.540),
                (sx * 0.072, sy * 0.088, z_bot),
            ],
            rad=1.05,
            tilt=t * 0.5,
        )

    # 1 cong toc ahoge rat nhe o ngoi re cho sinh dong
    add_lock([(-0.014, -0.01, 1.698), (-0.002, -0.02, 1.724), (0.022, -0.025, 1.716)], rad=0.38, tilt=0.0)

    hair_obj = bpy.data.objects.new("HairLocks", curve_data)
    bpy.context.scene.collection.objects.link(hair_obj)
    bpy.context.view_layer.objects.active = hair_obj
    hair_obj.select_set(True)
    bpy.ops.object.convert(target="MESH")
    hair_obj.select_set(False)
    set_smooth(hair_obj)

    # UV cho HairLocks (trai doc theo Z de an angel-ring highlight!)
    bm_h = bmesh.new()
    bm_h.from_mesh(hair_obj.data)
    uv_h = bm_h.loops.layers.uv.verify()
    for f in bm_h.faces:
        for l in f.loops:
            p = l.vert.co
            ang = (math.atan2(p.y, p.x) + math.pi) / math.tau
            v = max(0.0, min(1.0, (1.72 - p.z) / 0.25))
            l[uv_h].uv = (ang * 3.0, v)
    bm_h.to_mesh(hair_obj.data)
    bm_h.free()

    return cap, hair_obj


# ---------------------------------------------------------------------------
# 3. THAN NGUOI, AO POLO, QUAN KAKI, GIAY SNEAKER (Bo net, gon gang, ty le game)
# ---------------------------------------------------------------------------
def build_body_and_outfit():
    objs = {}

    # Co (Neck)
    objs["Neck"] = create_lathe_part(
        "Neck",
        [
            (1.375, 0.056, 0.052, 0.004, 0.0),
            (1.410, 0.049, 0.047, 0.004, 0.0),
            (1.448, 0.047, 0.046, 0.002, 0.0),
            (1.472, 0.050, 0.050, 0.000, 0.0),
        ],
        n_seg=24,
        cap_top=False,
        cap_bot=False,
    )

    # Ao Polo xanh navy (than bo gon kieu thanh nien game, vai vuong dep, gau ao muot)
    objs["PoloBody"] = create_lathe_part(
        "PoloBody",
        [
            (0.895, 0.168, 0.110, 0.002, 0.0),
            (0.920, 0.166, 0.109, 0.002, 0.0),
            (1.010, 0.156, 0.104, 0.000, 0.0),
            (1.120, 0.162, 0.112, -0.004, 0.0),
            (1.240, 0.184, 0.120, -0.006, 0.0),
            (1.335, 0.194, 0.114, -0.002, 0.0),
            (1.382, 0.152, 0.090, 0.004, 0.0),
            (1.404, 0.072, 0.068, 0.004, 0.0),
        ],
        n_seg=36,
        cap_top=False,
        cap_bot=True,
    )

    # Co ao Polo 3D be ra hai ben (co do day that, khong mong dinh!)
    bm_col = bmesh.new()
    uv_col = bm_col.loops.layers.uv.new("UVMap")
    n_c = 28
    # Tao dai co ao ho chu V phia truoc
    ring_in, ring_top, ring_out = [], [], []
    for i in range(n_c + 1):
        # Goc tu -145 do den +145 do (bo ho phia truoc -Y)
        a = math.radians(-145 + (290.0 * i / n_c))
        # -Y la phia truoc -> x = sin(a), y = cos(a) (a=0 la +Y sau gay)
        sx, cy_ = math.sin(a), math.cos(a)
        front_drop = 0.018 * (1.0 - max(0.0, cy_))
        ring_in.append(bm_col.verts.new((sx * 0.056, cy_ * 0.055 + 0.004, 1.402 - front_drop * 0.5)))
        ring_top.append(bm_col.verts.new((sx * 0.065, cy_ * 0.064 + 0.004, 1.425 - front_drop * 0.6)))
        ring_out.append(bm_col.verts.new((sx * 0.090, cy_ * 0.086 + 0.004, 1.396 - front_drop * 1.1)))
    for i in range(n_c):
        bm_col.faces.new((ring_in[i], ring_in[i + 1], ring_top[i + 1], ring_top[i]))
        bm_col.faces.new((ring_top[i], ring_top[i + 1], ring_out[i + 1], ring_out[i]))
    for f in bm_col.faces:
        for l in f.loops:
            l[uv_col].uv = (0.5, 0.15)
    me_col = bpy.data.meshes.new("PoloCollar")
    bm_col.to_mesh(me_col)
    bm_col.free()
    collar = bpy.data.objects.new("PoloCollar", me_col)
    bpy.context.scene.collection.objects.link(collar)
    set_smooth(collar)
    sol = collar.modifiers.new("Solid", "SOLIDIFY")
    sol.thickness = 0.0055
    objs["PoloCollar"] = collar

    # Nep cuc ao (placket) + 2 cuc ao nho xinh
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, -0.106, 1.318))
    placket = bpy.context.active_object
    placket.name = "PoloPlacket"
    placket.scale = (0.028, 0.012, 0.125)
    placket.rotation_euler = (math.radians(11), 0, 0)
    bpy.ops.object.transform_apply(scale=True, rotation=True)
    set_smooth(placket)
    objs["PoloPlacket"] = placket

    for idx, bz in enumerate((1.352, 1.305)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.006, depth=0.005, location=(0.0, -0.114 - idx * 0.006, bz))
        btn = bpy.context.active_object
        btn.name = f"Button_{idx}"
        btn.rotation_euler = (math.radians(82), 0, 0)
        set_smooth(btn)
        objs[f"Button_{idx}"] = btn

    # Tay ao ngan + Canh tay + Ban tay (2 ben doi xung, khong dinh nach!)
    for side, tag in ((-1, "L"), (1, "R")):
        # Tay ao (sleeve)
        slv_rings = []
        for t, r in [(0.0, 0.068), (0.35, 0.064), (0.78, 0.056), (1.0, 0.054)]:
            x = side * (0.188 + t * 0.072)
            z = 1.335 - t * 0.145
            slv_rings.append((z, r, r * 0.96, -0.004, x))
        slv = create_lathe_part(f"Sleeve_{tag}", slv_rings, n_seg=24, cap_top=True, cap_bot=False)
        objs[f"Sleeve_{tag}"] = slv

        # Canh tay (arm: bap tay -> khuyu -> co tay)
        arm_rings = [
            (1.210, 0.046, 0.044, -0.004, side * 0.252),
            (1.095, 0.040, 0.039, 0.000, side * 0.280),
            (0.975, 0.036, 0.034, -0.008, side * 0.305),
            (0.865, 0.027, 0.024, -0.018, side * 0.322),
        ]
        objs[f"Arm_{tag}"] = create_lathe_part(f"Arm_{tag}", arm_rings, n_seg=22, cap_top=True, cap_bot=True)

        # Ban tay stylized gon dep
        hand_rings = [
            (0.868, 0.025, 0.020, -0.018, side * 0.322),
            (0.830, 0.030, 0.017, -0.022, side * 0.326),
            (0.790, 0.026, 0.014, -0.024, side * 0.324),
            (0.752, 0.014, 0.010, -0.022, side * 0.316),
        ]
        objs[f"Hand_{tag}"] = create_lathe_part(f"Hand_{tag}", hand_rings, n_seg=18, cap_top=True, cap_bot=True)

    # Hong quan kaki (Pelvis)
    objs["PantsPelvis"] = create_lathe_part(
        "PantsPelvis",
        [
            (0.765, 0.162, 0.106, 0.002, 0.0),
            (0.835, 0.168, 0.110, 0.002, 0.0),
            (0.915, 0.162, 0.104, 0.002, 0.0),
        ],
        n_seg=32,
        cap_top=True,
        cap_bot=True,
    )

    # 2 ong quan kaki + Giay sneaker trang
    for side, tag in ((-1, "L"), (1, "R")):
        leg_rings = [
            (0.088, 0.056, 0.060, 0.000, side * 0.102),
            (0.115, 0.060, 0.064, 0.000, side * 0.102),
            (0.280, 0.066, 0.070, 0.002, side * 0.100),
            (0.470, 0.074, 0.078, -0.004, side * 0.098),
            (0.660, 0.086, 0.092, 0.000, side * 0.092),
            (0.815, 0.092, 0.098, 0.002, side * 0.084),
        ]
        objs[f"Leg_{tag}"] = create_lathe_part(f"Leg_{tag}", leg_rings, n_seg=26, cap_top=True, cap_bot=True)

        # Co chan / tat trang
        objs[f"Sock_{tag}"] = create_lathe_part(
            f"Sock_{tag}",
            [(0.055, 0.044, 0.048, 0.000, side * 0.102), (0.095, 0.046, 0.050, 0.000, side * 0.102)],
            n_seg=18,
            cap_top=True,
            cap_bot=True,
        )

        # Giay sneaker trang (bo tron hien dai, co de day)
        bm_s = bmesh.new()
        bmesh.ops.create_uvsphere(bm_s, u_segments=24, v_segments=16, radius=1.0)
        uv_s = bm_s.loops.layers.uv.new("UVMap")
        for v in bm_s.verts:
            nx, ny, nz = v.co.x, v.co.y, v.co.z
            x = side * 0.104 + nx * 0.052
            y = -0.038 + ny * 0.118
            # De phang o z=0, mu giay cong mem
            z = 0.042 + nz * 0.046
            if z < 0.004:
                z = 0.004
            if ny < -0.2 and nz > 0.1:
                z -= 0.015 * (-ny - 0.2)  # Mui giay thuon thap
            v.co = mathutils.Vector((x, y, z))
        for f in bm_s.faces:
            for l in f.loops:
                l[uv_s].uv = (0.5, 0.5)
        me_s = bpy.data.meshes.new(f"Shoe_{tag}")
        bm_s.to_mesh(me_s)
        bm_s.free()
        shoe = bpy.data.objects.new(f"Shoe_{tag}", me_s)
        bpy.context.scene.collection.objects.link(shoe)
        set_smooth(shoe)
        objs[f"Shoe_{tag}"] = shoe

    return objs


# ---------------------------------------------------------------------------
# 4. SHADER PHONG CACH GENSHIN IMPACT (Cel 2-3 bac + Bong am + Rim + Vien muc)
# ---------------------------------------------------------------------------
def make_genshin_mat(name, img_path=None, base_color=(0.95, 0.82, 0.72, 1.0), shadow_tint=(0.82, 0.62, 0.58, 1.0), mid_pos=0.38, rim_color=(1.0, 0.96, 0.90, 1.0), rim_strength=0.14):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    # Diffuse -> ShaderToRGB -> Soft-step ColorRamp (kieu Genshin co vien chuyen mem rat nhe)
    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    diff.inputs["Color"].default_value = (1, 1, 1, 1)
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    bw = nt.nodes.new("ShaderNodeRGBToBW")

    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "LINEAR"
    ramp.color_ramp.elements[0].position = max(0.0, mid_pos - 0.05)
    ramp.color_ramp.elements[0].color = shadow_tint
    ramp.color_ramp.elements[1].position = min(1.0, mid_pos + 0.05)
    ramp.color_ramp.elements[1].color = (1.03, 1.02, 1.01, 1.0)

    nt.links.new(diff.outputs["BSDF"], s2r.inputs["Shader"])
    nt.links.new(s2r.outputs["Color"], bw.inputs["Color"])
    nt.links.new(bw.outputs["Val"], ramp.inputs["Fac"])

    # Base color source
    if img_path:
        tex = nt.nodes.new("ShaderNodeTexImage")
        img = bpy.data.images.load(img_path, check_existing=True)
        img.pack()
        tex.image = img
        col_sock = tex.outputs["Color"]
    else:
        rgb = nt.nodes.new("ShaderNodeRGB")
        rgb.outputs["Color"].default_value = base_color
        col_sock = rgb.outputs["Color"]

    # Multiply base * cel shadow
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = 1.0
    nt.links.new(col_sock, mix.inputs[6])
    nt.links.new(ramp.outputs["Color"], mix.inputs[7])

    # Subtle Fresnel rim highlight (tao cam giac game 3D lung linh kieu Genshin!)
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.22
    rim_ramp = nt.nodes.new("ShaderNodeValToRGB")
    rim_ramp.color_ramp.elements[0].position = 0.62
    rim_ramp.color_ramp.elements[0].color = (0, 0, 0, 1)
    rim_ramp.color_ramp.elements[1].position = 0.85
    rim_ramp.color_ramp.elements[1].color = (rim_strength, rim_strength, rim_strength, 1)
    nt.links.new(lw.outputs["Facing"], rim_ramp.inputs["Fac"])

    add_rim = nt.nodes.new("ShaderNodeMix")
    add_rim.data_type = "RGBA"
    add_rim.blend_type = "ADD"
    nt.links.new(rim_ramp.outputs["Color"], add_rim.inputs[0])
    nt.links.new(mix.outputs[2], add_rim.inputs[6])
    add_rim.inputs[7].default_value = rim_color

    nt.links.new(add_rim.outputs[2], out.inputs["Surface"])
    return mat


def add_colored_outline(obj, color, thickness):
    mat = bpy.data.materials.new(f"Outline_{obj.name}")
    mat.use_nodes = True
    mat.use_backface_culling = True
    nt = mat.node_tree
    nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = color
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])

    obj.data.materials.append(mat)
    mod = obj.modifiers.new("Outline", "SOLIDIFY")
    mod.thickness = thickness
    mod.offset = 1.0
    mod.use_flip_normals = True
    mod.material_offset = len(obj.data.materials) - 1


# ---------------------------------------------------------------------------
# 5. ARMATURE & EXPORT GLB
# ---------------------------------------------------------------------------
def build_simple_rig(all_meshes):
    arm_data = bpy.data.armatures.new("XuanLinhGenshinRig")
    arm = bpy.data.objects.new("XuanLinhGenshinRig", arm_data)
    bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm_data.edit_bones

    def bone(name, head, tail, parent=None):
        b = eb.new(name)
        b.head = head
        b.tail = tail
        if parent:
            b.parent = eb[parent]
        return b

    bone("Root", (0, 0, 0), (0, 0, 0.15))
    bone("pelvis", (0, 0, 0.86), (0, 0, 1.02), "Root")
    bone("spine", (0, 0, 1.02), (0, 0, 1.38), "pelvis")
    bone("neck", (0, 0, 1.38), (0, 0, 1.46), "spine")
    bone("head", (0, 0, 1.46), (0, 0, 1.70), "neck")
    for side, tag in ((-1, "l"), (1, "r")):
        bone(f"upperarm_{tag}", (side * 0.17, 0, 1.34), (side * 0.28, 0, 1.10), "spine")
        bone(f"lowerarm_{tag}", (side * 0.28, 0, 1.10), (side * 0.32, -0.02, 0.86), f"upperarm_{tag}")
        bone(f"thigh_{tag}", (side * 0.09, 0, 0.84), (side * 0.10, 0, 0.47), "pelvis")
        bone(f"calf_{tag}", (side * 0.10, 0, 0.47), (side * 0.10, 0, 0.08), f"thigh_{tag}")
    bpy.ops.object.mode_set(mode="OBJECT")

    # Parent meshes to rig so GLB hierarchy is clean
    for o in all_meshes:
        o.parent = arm
    return arm


# ---------------------------------------------------------------------------
# 6. ANH SANG & RENDER SHOWCASE (4 GOC + CAN MAT)
# ---------------------------------------------------------------------------
def setup_lighting_and_render(out_dir):
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 960
    scene.render.resolution_y = 960
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"

    world = bpy.data.worlds.new("GenshinWorld")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    # Nen xanh troi nhat kieu man hinh chon nhan vat Genshin Impact
    bg.inputs[0].default_value = (0.86, 0.91, 0.97, 1.0)
    bg.inputs[1].default_value = 0.88

    def add_light(name, loc, rot, energy, size, color):
        ld = bpy.data.lights.new(name, "AREA")
        ld.energy = energy
        ld.size = size
        ld.color = color
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        lo.rotation_euler = rot
        scene.collection.objects.link(lo)

    add_light("Key", (1.6, -2.4, 2.3), (math.radians(58), 0, math.radians(32)), 195, 1.8, (1.0, 0.98, 0.95))
    add_light("Fill", (-1.9, -2.0, 1.5), (math.radians(78), 0, math.radians(-40)), 65, 2.8, (0.90, 0.95, 1.0))

    cam_d = bpy.data.cameras.new("Cam")
    cam_d.lens = 70
    cam = bpy.data.objects.new("Cam", cam_d)
    scene.collection.objects.link(cam)
    scene.camera = cam

    shots = [
        ("face_front", (0.0, -0.78, 1.575), (0.0, 0.0, 1.570)),
        ("face_34", (0.28, -0.72, 1.585), (0.0, 0.0, 1.570)),
        ("full_front", (0.0, -3.45, 0.88), (0.0, 0.0, 0.88)),
        ("full_34", (1.05, -3.25, 0.90), (0.0, 0.0, 0.88)),
        ("full_side", (3.35, -0.10, 0.88), (0.0, 0.0, 0.88)),
        ("full_back", (0.0, 3.45, 0.88), (0.0, 0.0, 0.88)),
    ]
    for name, loc, tgt in shots:
        cam.location = loc
        cam.rotation_euler = (mathutils.Vector(tgt) - mathutils.Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = os.path.join(out_dir, f"{name}.png")
        bpy.ops.render.render(write_still=True)


def main():
    args = parse_args()
    os.makedirs(args.out, exist_ok=True)
    tex_dir = os.path.join(args.out, "textures")
    if texgen is not None:
        texs = texgen.generate_all(tex_dir)
    else:
        texs = {
            "face": os.path.join(tex_dir, "face_genshin.png"),
            "polo": os.path.join(tex_dir, "polo_genshin.png"),
            "pants": os.path.join(tex_dir, "pants_genshin.png"),
            "hair": os.path.join(tex_dir, "hair_genshin.png"),
        }

    clear_scene()
    head = build_head()
    cap, hair_locks = build_genshin_hair()
    body = build_body_and_outfit()

    # Tao vat lieu Genshin
    mat_face = make_genshin_mat("MatFace", texs["face"], shadow_tint=(0.86, 0.66, 0.62, 1.0), mid_pos=0.34, rim_strength=0.12)
    mat_skin = make_genshin_mat("MatSkin", base_color=(0.957, 0.831, 0.741, 1.0), shadow_tint=(0.84, 0.63, 0.59, 1.0), mid_pos=0.36, rim_strength=0.12)
    mat_hair = make_genshin_mat("MatHair", texs["hair"], shadow_tint=(0.48, 0.48, 0.62, 1.0), mid_pos=0.35, rim_color=(0.75, 0.82, 1.0, 1.0), rim_strength=0.22)
    mat_polo = make_genshin_mat("MatPolo", texs["polo"], shadow_tint=(0.50, 0.55, 0.72, 1.0), mid_pos=0.36, rim_color=(0.70, 0.80, 1.0, 1.0), rim_strength=0.16)
    mat_pants = make_genshin_mat("MatPants", texs["pants"], shadow_tint=(0.74, 0.66, 0.58, 1.0), mid_pos=0.36, rim_strength=0.10)
    mat_shoe = make_genshin_mat("MatShoe", base_color=(0.96, 0.96, 0.97, 1.0), shadow_tint=(0.76, 0.80, 0.88, 1.0), mid_pos=0.36, rim_strength=0.08)
    mat_btn = make_genshin_mat("MatBtn", base_color=(0.14, 0.18, 0.28, 1.0), shadow_tint=(0.08, 0.10, 0.16, 1.0))

    # Gan vat lieu + vien muc mau thanh manh (khong den dac!)
    head.data.materials.append(mat_face)
    add_colored_outline(head, (0.34, 0.18, 0.16, 1.0), 0.0014)

    for o in [bpy.data.objects.get("Ear_-1"), bpy.data.objects.get("Ear_1"), body["Neck"], body["Arm_L"], body["Arm_R"], body["Hand_L"], body["Hand_R"]]:
        if o:
            o.data.materials.append(mat_skin)
            add_colored_outline(o, (0.34, 0.18, 0.16, 1.0), 0.0014)

    for o in (cap, hair_locks):
        o.data.materials.append(mat_hair)
    add_colored_outline(hair_locks, (0.04, 0.04, 0.08, 1.0), 0.0016)

    for k in ("PoloBody", "PoloCollar", "PoloPlacket", "Sleeve_L", "Sleeve_R"):
        body[k].data.materials.append(mat_polo)
        add_colored_outline(body[k], (0.05, 0.07, 0.14, 1.0), 0.0018)

    for k in ("Button_0", "Button_1"):
        body[k].data.materials.append(mat_btn)

    for k in ("PantsPelvis", "Leg_L", "Leg_R"):
        body[k].data.materials.append(mat_pants)
        add_colored_outline(body[k], (0.28, 0.22, 0.18, 1.0), 0.0018)

    for k in ("Sock_L", "Sock_R", "Shoe_L", "Shoe_R"):
        body[k].data.materials.append(mat_shoe)
        add_colored_outline(body[k], (0.28, 0.30, 0.36, 1.0), 0.0016)

    all_meshes = [o for o in bpy.data.objects if o.type == "MESH" and not o.hide_render]
    build_simple_rig(all_meshes)

    if args.blend:
        os.makedirs(os.path.dirname(args.blend), exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=args.blend)
        print("SAVED_BLEND:", args.blend)

    if args.glb:
        os.makedirs(os.path.dirname(args.glb), exist_ok=True)
        bpy.ops.export_scene.gltf(filepath=args.glb, export_format="GLB", export_apply=True)
        print("EXPORTED_GLB:", args.glb)

    setup_lighting_and_render(args.out)


if __name__ == "__main__":
    main()
