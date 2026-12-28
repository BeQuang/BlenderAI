"""
Quy trinh thu nghiem nang cap nhan vat 3D tu ban 2D & .blend co san (Blender 5.3).
Tao va render 4 phong cach de so sanh truc tiep:
  1. gta6      : Game Next-Gen ta thuc kieu GTA 6 (PBR chuan, xuat duoc .glb)
  2. cinematic : Dien anh ta thuc (Cycles + SSS Random Walk + Toc soi Particle Hair)
  3. anime     : Anime 3D (Cel-shading + Vien muc + Toc khoi stylized)
  4. arcane    : Ban ta thuc / Stylized PBR (kieu Arcane / Valorant)
"""

import argparse
import math
import os
import random
import sys
import bmesh
import bpy
import mathutils


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True)
    p.add_argument("--style", default="all", choices=["all", "orig", "gta6", "cinematic", "anime", "arcane"])
    p.add_argument("--export-glb", default="")
    return p.parse_args(argv)


def mix_rgba(nt, blend_type, fac, sock_a, sock_b):
    """Helper an toan cho ShaderNodeMix (RGBA) tren Blender 4/5: dung socket index 6, 7 -> 2."""
    m = nt.nodes.new("ShaderNodeMix")
    m.data_type = "RGBA"
    m.blend_type = blend_type
    m.inputs[0].default_value = fac
    nt.links.new(sock_a, m.inputs[6])
    nt.links.new(sock_b, m.inputs[7])
    return m.outputs[2]


# ---------------------------------------------------------------------------
# 1. SUA HINH KHOI (MESH FIXES): Ti le dau, nach ao, smooth shading
# ---------------------------------------------------------------------------
def sua_ty_le_dau():
    """Dieu chinh ty le dau/mat khop anh 2D: giam phinh thai duong, day quai ham."""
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


def sua_ao_quan():
    """Lam muot vung nach ao bi keo mang va bat smooth shading."""
    ao = bpy.data.objects.get("Ao")
    if ao and ao.type == "MESH":
        bm = bmesh.new()
        bm.from_mesh(ao.data)
        mw = ao.matrix_world
        armpit_verts = [
            v for v in bm.verts
            if 1.11 < (mw @ v.co).z < 1.27 and 0.145 < abs((mw @ v.co).x) < 0.235
        ]
        if armpit_verts:
            bmesh.ops.smooth_vert(bm, verts=armpit_verts, factor=0.55, use_axis_x=True, use_axis_y=True, use_axis_z=True)
            bmesh.ops.smooth_vert(bm, verts=armpit_verts, factor=0.45, use_axis_x=True, use_axis_y=True, use_axis_z=True)
        bm.to_mesh(ao.data)
        bm.free()
        ao.data.update()

    for name in ("Da", "Ao", "Quan", "Giay", "Mat", "Toc", "Soi"):
        o = bpy.data.objects.get(name)
        if o and o.type == "MESH":
            for poly in o.data.polygons:
                poly.use_smooth = True


def _get_head_bone():
    arm = next((o for o in bpy.data.objects if o.type == "ARMATURE"), None)
    if not arm:
        return None, None
    for b in arm.data.bones:
        if "head" in b.name.lower() or "dau" in b.name.lower():
            return arm, b.name
    return arm, None


# ---------------------------------------------------------------------------
# 2. HE THONG TOC THEO PHONG CACH
# ---------------------------------------------------------------------------
def tao_toc_particle_cinematic():
    """Dung Blender Particle Hair that (hang ngan soi manh) cho ban Cinematic Cycles."""
    soi_cu = bpy.data.objects.get("Soi")
    if soi_cu:
        soi_cu.hide_render = True
        soi_cu.hide_viewport = True

    toc_cap = bpy.data.objects.get("Toc")
    if not toc_cap:
        return None

    # Tao mat hair Principled Hair BSDF (den tu nhien, mem mai, khong bong nhua)
    mat_hair = bpy.data.materials.new("CyclesRealHair")
    mat_hair.use_nodes = True
    nt = mat_hair.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    hair_bsdf = nt.nodes.new("ShaderNodeBsdfHairPrincipled")
    hair_bsdf.parametrization = "MELANIN"
    hair_bsdf.inputs["Melanin"].default_value = 0.94
    hair_bsdf.inputs["Melanin Redness"].default_value = 0.15
    hair_bsdf.inputs["Roughness"].default_value = 0.42
    hair_bsdf.inputs["Radial Roughness"].default_value = 0.48
    hair_bsdf.inputs["Coat"].default_value = 0.05
    nt.links.new(hair_bsdf.outputs["BSDF"], out.inputs["Surface"])

    # Mat scalp cap (toi, mo li, khong bong)
    mat_cap = bpy.data.materials.new("ScalpMatte")
    mat_cap.use_nodes = True
    cnt = mat_cap.node_tree
    bsdf = next(n for n in cnt.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (0.012, 0.011, 0.011, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.92
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.08

    toc_cap.data.materials.clear()
    toc_cap.data.materials.append(mat_cap)
    toc_cap.data.materials.append(mat_hair)

    # Them Particle Hair len Toc cap
    ps_mod = toc_cap.modifiers.new("RealHair", "PARTICLE_SYSTEM")
    ps = ps_mod.particle_system
    s = ps.settings
    s.type = "HAIR"
    s.count = 1600
    s.hair_length = 0.036
    s.hair_step = 5
    s.render_step = 4
    s.child_type = "INTERPOLATED"
    s.rendered_child_count = 14
    s.clump_factor = 0.32
    s.clump_shape = 0.45
    s.roughness_1 = 0.004
    s.roughness_2 = 0.008
    s.roughness_endpoint = 0.012
    s.root_radius = 0.00045
    s.tip_radius = 0.00008
    s.radius_scale = 1.0
    s.material = 2  # CyclesRealHair
    s.use_advanced_hair = True
    # Huong toc hoi xuong duoi & ve truoc tu nhien
    s.factor_random = 0.012
    s.tangent_factor = 0.015
    return toc_cap


def tao_toc_anime_clumps(style_mode="anime"):
    """Tao cac lon toc stylized gon gang, om sat dau, mai phu nhe xuong tran (khong bong nhua)."""
    soi_cu = bpy.data.objects.get("Soi")
    if soi_cu:
        soi_cu.hide_render = True
        soi_cu.hide_viewport = True

    toc_cap = bpy.data.objects.get("Toc")
    if not toc_cap:
        return None

    mw = toc_cap.matrix_world
    pts = [mw @ v.co for v in toc_cap.data.vertices]
    cx = sum(p.x for p in pts) / len(pts)
    cy = sum(p.y for p in pts) / len(pts)
    min_x, max_x = min(p.x for p in pts), max(p.x for p in pts)
    min_y, max_y = min(p.y for p in pts), max(p.y for p in pts)
    max_z = max(p.z for p in pts)
    rx = (max_x - min_x) * 0.50
    ry = (max_y - min_y) * 0.50

    curve_data = bpy.data.curves.new(f"TocStylized_{style_mode}", type="CURVE")
    curve_data.dimensions = "3D"
    curve_data.resolution_u = 8
    curve_data.bevel_resolution = 3
    curve_data.bevel_depth = 0.0095 if style_mode == "anime" else 0.0085

    taper_data = bpy.data.curves.new(f"Taper_{style_mode}", type="CURVE")
    taper_data.dimensions = "2D"
    ts = taper_data.splines.new("POLY")
    ts.points.add(4)
    for i, pt in enumerate([(0.0, 0.45, 0, 1), (0.2, 1.0, 0, 1), (0.62, 0.80, 0, 1), (0.88, 0.35, 0, 1), (1.0, 0.04, 0, 1)]):
        ts.points[i].co = pt
    taper_obj = bpy.data.objects.new(f"TaperObj_{style_mode}", taper_data)
    bpy.context.scene.collection.objects.link(taper_obj)
    taper_obj.hide_render = True
    taper_obj.hide_viewport = True
    curve_data.taper_object = taper_obj

    bm_cap = bmesh.new()
    bm_cap.from_mesh(toc_cap.data)
    bm_cap.transform(mw)
    bvh = mathutils.bvhtree.BVHTree.FromBMesh(bm_cap)

    def proj(pt, offset=0.002):
        loc, norm, _, _ = bvh.find_nearest(pt)
        return (loc + norm * offset) if loc else pt

    def add_clump(points, rad=1.0):
        sp = curve_data.splines.new("NURBS")
        sp.points.add(len(points) - 1)
        for i, p in enumerate(points):
            sp.points[i].co = (p.x, p.y, p.z, 1.0)
            sp.points[i].radius = rad
        sp.use_endpoint_u = True
        sp.order_u = min(4, len(points))

    rng = random.Random(7)
    # 1) Mai truoc om sat tran (bat dau thap hon de che kin duong chan toc!)
    for i in range(15):
        t = (i / 14.0) * 2.0 - 1.0
        side = -1.0 if t < -0.15 else 1.0
        x0 = cx + t * rx * 0.85
        y0 = cy - ry * (0.55 + 0.35 * (1.0 - abs(t)))
        z0 = max_z - 0.015 - 0.028 * (t * t)
        p0 = proj(mathutils.Vector((x0, y0, z0)), 0.002)
        drop = 0.044 + 0.022 * abs(t) + rng.uniform(-0.005, 0.006)
        sweep = side * (0.010 + 0.012 * (1.0 - abs(t)))
        p1 = mathutils.Vector((p0.x + sweep * 0.35, p0.y - 0.012, p0.z + 0.004))
        p2 = mathutils.Vector((p0.x + sweep * 0.75, p0.y - 0.016, p0.z - drop * 0.52))
        p3 = mathutils.Vector((p0.x + sweep * 1.0, p0.y - 0.012 + 0.005 * abs(t), p0.z - drop))
        add_clump([p0, p1, p2, p3], rad=rng.uniform(0.85, 1.2))

    # 2) Lop phu dinh dau & hai ben (om gon, khong xu phong)
    for i in range(28):
        ang = rng.uniform(0, math.tau)
        rad = math.sqrt(rng.uniform(0.05, 0.90))
        x0 = cx + math.cos(ang) * rx * 0.85 * rad
        y0 = cy + math.sin(ang) * ry * 0.85 * rad
        p0 = proj(mathutils.Vector((x0, y0, max_z + 0.01)), 0.002)
        dx = 1.0 if p0.x >= cx - 0.012 else -1.0
        dy = -0.5 if p0.y < cy else 0.75
        dvec = mathutils.Vector((dx * 0.7, dy * 0.7, -0.45)).normalized()
        L = rng.uniform(0.036, 0.052)
        p1 = proj(p0 + dvec * (L * 0.35), 0.007)
        p2 = proj(p0 + dvec * (L * 0.72), 0.006)
        p3 = proj(p0 + dvec * L, 0.002)
        add_clump([p0, p1, p2, p3], rad=rng.uniform(0.8, 1.15))

    for side in (-1.0, 1.0):
        for i in range(9):
            u = i / 8.0
            y0 = cy - ry * 0.65 + u * ry * 1.2
            z0 = max_z - 0.045 - rng.uniform(0, 0.045)
            p0 = proj(mathutils.Vector((cx + side * (rx + 0.01), y0, z0)), 0.002)
            drop = rng.uniform(0.030, 0.048)
            p1 = proj(p0 + mathutils.Vector((side * 0.003, -0.004, -drop * 0.4)), 0.005)
            p2 = proj(p0 + mathutils.Vector((0, -0.006, -drop)), 0.001)
            add_clump([p0, p1, p2], rad=rng.uniform(0.75, 1.05))

    bm_cap.free()

    hair_obj = bpy.data.objects.new(f"TocStylized_{style_mode}", curve_data)
    bpy.context.scene.collection.objects.link(hair_obj)
    bpy.context.view_layer.objects.active = hair_obj
    hair_obj.select_set(True)
    bpy.ops.object.convert(target="MESH")
    hair_obj.select_set(False)
    for poly in hair_obj.data.polygons:
        poly.use_smooth = True

    arm, head_bone = _get_head_bone()
    if arm and head_bone:
        vg = hair_obj.vertex_groups.new(name=head_bone)
        vg.add(range(len(hair_obj.data.vertices)), 1.0, "REPLACE")
        mod = hair_obj.modifiers.new("Armature", "ARMATURE")
        mod.object = arm
    return hair_obj


# ---------------------------------------------------------------------------
# 3. VAT LIEU THEO 4 PHONG CACH
# ---------------------------------------------------------------------------
def _find_img_node(nt, keyword=""):
    for n in nt.nodes:
        if n.type == "TEX_IMAGE" and n.image:
            if not keyword or keyword in n.image.name.lower():
                return n
    return None


def _nang_cap_da_ao_quan_pbr(sss_w=0.25, sss_scale=0.008, pore_str=0.06, ao_fac=0.55, sat_da=1.06, painterly=False):
    # Da
    da = bpy.data.materials.get("Da")
    if da and da.node_tree:
        nt = da.node_tree
        bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        tex_col = _find_img_node(nt, "t_da.jpg")
        nrm_node = next((n for n in nt.nodes if n.type == "NORMAL_MAP"), None)

        if tex_col:
            hsv = nt.nodes.new("ShaderNodeHueSaturation")
            hsv.inputs["Saturation"].default_value = sat_da
            hsv.inputs["Value"].default_value = 0.96
            ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
            ao.samples = 8
            ao.inputs["Distance"].default_value = 0.045
            ao_ramp = nt.nodes.new("ShaderNodeValToRGB")
            ao_ramp.color_ramp.elements[0].position = 0.20
            ao_ramp.color_ramp.elements[0].color = (0.74, 0.58, 0.52, 1.0)
            ao_ramp.color_ramp.elements[1].position = 0.95
            ao_ramp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
            nt.links.new(tex_col.outputs["Color"], hsv.inputs["Color"])
            nt.links.new(ao.outputs["AO"], ao_ramp.inputs["Fac"])
            res = mix_rgba(nt, "MULTIPLY", ao_fac, hsv.outputs["Color"], ao_ramp.outputs["Color"])
            nt.links.new(res, bsdf.inputs["Base Color"])

            bw = nt.nodes.new("ShaderNodeRGBToBW")
            mr = nt.nodes.new("ShaderNodeMapRange")
            mr.inputs["From Min"].default_value = 0.15
            mr.inputs["From Max"].default_value = 0.78
            mr.inputs["To Min"].default_value = 0.36 if not painterly else 0.42
            mr.inputs["To Max"].default_value = 0.56 if not painterly else 0.62
            nt.links.new(tex_col.outputs["Color"], bw.inputs["Color"])
            nt.links.new(bw.outputs["Val"], mr.inputs["Value"])
            nt.links.new(mr.outputs["Result"], bsdf.inputs["Roughness"])

        if "Subsurface Weight" in bsdf.inputs:
            bsdf.inputs["Subsurface Weight"].default_value = sss_w
        if "Subsurface Scale" in bsdf.inputs:
            bsdf.inputs["Subsurface Scale"].default_value = sss_scale
        if "Subsurface Radius" in bsdf.inputs:
            bsdf.inputs["Subsurface Radius"].default_value = (1.0, 0.38, 0.22)
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = 0.42

        if nrm_node:
            nrm_node.inputs["Strength"].default_value = 0.40 if painterly else 0.72
            if pore_str > 0:
                noise = nt.nodes.new("ShaderNodeTexNoise")
                noise.inputs["Scale"].default_value = 500.0
                noise.inputs["Detail"].default_value = 7.0
                bump = nt.nodes.new("ShaderNodeBump")
                bump.inputs["Strength"].default_value = pore_str
                bump.inputs["Distance"].default_value = 0.0008
                nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
                nt.links.new(nrm_node.outputs["Normal"], bump.inputs["Normal"])
                nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    # Mat (uon uot tu nhien)
    mat_eye = bpy.data.materials.get("Mat")
    if mat_eye and mat_eye.node_tree:
        bsdf = next(n for n in mat_eye.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        bsdf.inputs["Roughness"].default_value = 0.03
        if "Coat Weight" in bsdf.inputs:
            bsdf.inputs["Coat Weight"].default_value = 1.0
            bsdf.inputs["Coat Roughness"].default_value = 0.015

    # Ao (xanh navy dam nhu 2D!), Quan (kaki), Giay (trang)
    for mname, val, sat, rough, sheen in (
        ("Ao", 0.55 if not painterly else 0.48, 1.18 if not painterly else 1.32, 0.88, 0.35),
        ("Quan", 0.90, 1.06 if not painterly else 1.16, 0.85, 0.25),
        ("Giay", 0.96, 0.95, 0.45, 0.05),
    ):
        m = bpy.data.materials.get(mname)
        if not m or not m.node_tree:
            continue
        nt = m.node_tree
        bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        tex = _find_img_node(nt, f"t_{mname.lower()}.jpg")
        if tex:
            hsv = nt.nodes.new("ShaderNodeHueSaturation")
            hsv.inputs["Value"].default_value = val
            hsv.inputs["Saturation"].default_value = sat
            ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
            ao.samples = 8
            ao.inputs["Distance"].default_value = 0.09
            nt.links.new(tex.outputs["Color"], hsv.inputs["Color"])
            res = mix_rgba(nt, "MULTIPLY", 0.45, hsv.outputs["Color"], ao.outputs["Color"])
            nt.links.new(res, bsdf.inputs["Base Color"])
        bsdf.inputs["Roughness"].default_value = rough
        if "Sheen Weight" in bsdf.inputs:
            bsdf.inputs["Sheen Weight"].default_value = sheen
            bsdf.inputs["Sheen Roughness"].default_value = 0.70


def ap_dung_gta6():
    """Style 1: GTA 6 Game-ready PBR (giu toc Soi/Toc duoc tinh chinh den muot, khong bong nhua, xuat .glb sach)."""
    _nang_cap_da_ao_quan_pbr(sss_w=0.25, sss_scale=0.008, pore_str=0.06, ao_fac=0.55, sat_da=1.06)
    # Tinh chinh Soi.001 va Toc: den tu nhien, do nham mem (0.52), khong bi xam bac hay nhua bong
    for mname, val, rough, spec in (("Soi.001", 0.14, 0.52, 0.32), ("Toc", 0.09, 0.72, 0.15)):
        m = bpy.data.materials.get(mname)
        if not m or not m.node_tree:
            continue
        nt = m.node_tree
        bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        if bsdf.inputs["Base Color"].is_linked:
            src = bsdf.inputs["Base Color"].links[0].from_socket
            hsv = nt.nodes.new("ShaderNodeHueSaturation")
            hsv.inputs["Saturation"].default_value = 0.45
            hsv.inputs["Value"].default_value = val
            nt.links.new(src, hsv.inputs["Color"])
            nt.links.new(hsv.outputs["Color"], bsdf.inputs["Base Color"])
        bsdf.inputs["Roughness"].default_value = rough
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = spec


def ap_dung_cinematic():
    """Style 2: Cinematic Cycles + Random Walk SSS + Blender Real Particle Hair."""
    tao_toc_particle_cinematic()
    _nang_cap_da_ao_quan_pbr(sss_w=0.58, sss_scale=0.011, pore_str=0.07, ao_fac=0.45, sat_da=1.05)


def ap_dung_anime():
    """Style 3: Anime 3D (Cel-shading 3 bac, bong do am, vien muc sach, toc anime om gon)."""
    hair_obj = tao_toc_anime_clumps("anime")

    def make_cel(mat, shadow_tint, mid_boost=1.04, hi_boost=1.15, sat=1.16, val=1.04, pos_mid=0.30, pos_hi=0.78):
        if not mat or not mat.node_tree:
            return
        nt = mat.node_tree
        tex_col = _find_img_node(nt)
        img = tex_col.image if tex_col else None
        nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
        diff.inputs["Color"].default_value = (1, 1, 1, 1)
        s2r = nt.nodes.new("ShaderNodeShaderToRGB")
        bw = nt.nodes.new("ShaderNodeRGBToBW")
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.interpolation = "CONSTANT"
        ramp.color_ramp.elements[0].position = 0.0
        ramp.color_ramp.elements[0].color = shadow_tint
        ramp.color_ramp.elements[1].position = pos_mid
        ramp.color_ramp.elements[1].color = (mid_boost, mid_boost, mid_boost, 1.0)
        e_hi = ramp.color_ramp.elements.new(pos_hi)
        e_hi.color = (hi_boost, hi_boost, hi_boost, 1.0)
        nt.links.new(diff.outputs["BSDF"], s2r.inputs["Shader"])
        nt.links.new(s2r.outputs["Color"], bw.inputs["Color"])
        nt.links.new(bw.outputs["Val"], ramp.inputs["Fac"])
        if img:
            t = nt.nodes.new("ShaderNodeTexImage")
            t.image = img
            hsv = nt.nodes.new("ShaderNodeHueSaturation")
            hsv.inputs["Saturation"].default_value = sat
            hsv.inputs["Value"].default_value = val
            nt.links.new(t.outputs["Color"], hsv.inputs["Color"])
            res = mix_rgba(nt, "MULTIPLY", 1.0, hsv.outputs["Color"], ramp.outputs["Color"])
            nt.links.new(res, out.inputs["Surface"])
        else:
            nt.links.new(ramp.outputs["Color"], out.inputs["Surface"])

    make_cel(bpy.data.materials.get("Da"), (0.78, 0.58, 0.54, 1.0), 1.04, 1.10, sat=1.18, val=1.08, pos_mid=0.32, pos_hi=0.82)
    make_cel(bpy.data.materials.get("Ao"), (0.45, 0.50, 0.68, 1.0), 1.0, 1.15, sat=1.35, val=0.62, pos_mid=0.28, pos_hi=0.76)
    make_cel(bpy.data.materials.get("Quan"), (0.72, 0.66, 0.60, 1.0), 1.02, 1.10, sat=1.12, val=0.98)
    make_cel(bpy.data.materials.get("Giay"), (0.75, 0.78, 0.85, 1.0), 1.02, 1.08, sat=1.0, val=1.02)

    mat_eye = bpy.data.materials.get("Mat")
    if mat_eye and mat_eye.node_tree:
        bsdf = next(n for n in mat_eye.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        bsdf.inputs["Roughness"].default_value = 0.02
        if "Coat Weight" in bsdf.inputs:
            bsdf.inputs["Coat Weight"].default_value = 1.0

    # Vat lieu toc Anime (cel-shaded voi anh tim xanh nhe + highlight angel-ring)
    mat_toc = bpy.data.materials.new("MatTocAnime")
    mat_toc.use_nodes = True
    nt = mat_toc.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    diff.inputs["Color"].default_value = (1, 1, 1, 1)
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    bw = nt.nodes.new("ShaderNodeRGBToBW")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.025, 0.028, 0.048, 1.0)
    ramp.color_ramp.elements[1].position = 0.25
    ramp.color_ramp.elements[1].color = (0.055, 0.060, 0.088, 1.0)
    e2 = ramp.color_ramp.elements.new(0.72)
    e2.color = (0.16, 0.17, 0.24, 1.0)
    nt.links.new(diff.outputs["BSDF"], s2r.inputs["Shader"])
    nt.links.new(s2r.outputs["Color"], bw.inputs["Color"])
    nt.links.new(bw.outputs["Val"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], out.inputs["Surface"])

    for o in (hair_obj, bpy.data.objects.get("Toc")):
        if o:
            o.data.materials.clear()
            o.data.materials.append(mat_toc)

    # Vien muc sach
    outline_mat = bpy.data.materials.new("AnimeOutline")
    outline_mat.use_nodes = True
    outline_mat.use_backface_culling = True
    ont = outline_mat.node_tree
    ont.nodes.clear()
    em = ont.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (0.05, 0.03, 0.04, 1.0)
    oout = ont.nodes.new("ShaderNodeOutputMaterial")
    ont.links.new(em.outputs["Emission"], oout.inputs["Surface"])

    for obj, thick in (
        (bpy.data.objects.get("Da"), 0.0012),
        (bpy.data.objects.get("Ao"), 0.0020),
        (bpy.data.objects.get("Quan"), 0.0020),
        (hair_obj, 0.0016),
    ):
        if obj and obj.type == "MESH":
            obj.data.materials.append(outline_mat)
            mod = obj.modifiers.new("Outline", "SOLIDIFY")
            mod.thickness = thick
            mod.offset = 1.0
            mod.use_flip_normals = True
            mod.material_offset = len(obj.data.materials) - 1


def ap_dung_arcane():
    """Style 4: Ban ta thuc / Stylized PBR kieu Arcane / Valorant (da painterly, toc matte khong nhua, rim teal-orange)."""
    hair_obj = tao_toc_anime_clumps("arcane")
    _nang_cap_da_ao_quan_pbr(sss_w=0.38, sss_scale=0.010, pore_str=0.015, ao_fac=0.65, sat_da=1.18, painterly=True)

    # Toc stylized painterly (MATTE - Roughness 0.65, khong Coat bong nhua!)
    mat_toc = bpy.data.materials.new("MatTocArcane")
    mat_toc.use_nodes = True
    nt = mat_toc.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    coord = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 35.0
    noise.inputs["Detail"].default_value = 4.0
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.25
    ramp.color_ramp.elements[0].color = (0.016, 0.018, 0.026, 1.0)
    ramp.color_ramp.elements[1].position = 0.80
    ramp.color_ramp.elements[1].color = (0.055, 0.052, 0.068, 1.0)
    nt.links.new(coord.outputs["Object"], noise.inputs["Vector"])
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.66
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.28
    if "Sheen Weight" in bsdf.inputs:
        bsdf.inputs["Sheen Weight"].default_value = 0.35

    for o in (hair_obj, bpy.data.objects.get("Toc")):
        if o:
            o.data.materials.clear()
            o.data.materials.append(mat_toc)


# ---------------------------------------------------------------------------
# 4. ANH SANG & CAMERA
# ---------------------------------------------------------------------------
def setup_scene(style_mode):
    scene = bpy.context.scene
    for o in list(bpy.data.objects):
        if o.type in ("LIGHT", "CAMERA"):
            bpy.data.objects.remove(o, do_unlink=True)
    if "Xa" in bpy.data.objects:
        bpy.data.objects["Xa"].hide_render = True

    scene.render.resolution_x = 900
    scene.render.resolution_y = 900
    scene.render.film_transparent = False

    if style_mode == "cinematic":
        scene.render.engine = "CYCLES"
        scene.cycles.device = "CPU"
        scene.cycles.samples = 48
        scene.cycles.use_denoising = True
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "AgX - Punchy"
    elif style_mode == "anime":
        scene.render.engine = "BLENDER_EEVEE"
        scene.view_settings.view_transform = "Standard"
        scene.view_settings.look = "None"
    else:
        scene.render.engine = "BLENDER_EEVEE"
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "AgX - Medium High Contrast"

    if not scene.world:
        scene.world = bpy.data.worlds.new("World")
    bg = scene.world.node_tree.nodes.get("Background")

    def add_light(name, loc, rot, energy, size, color):
        ld = bpy.data.lights.new(name, "AREA")
        ld.energy = energy
        ld.size = size
        ld.color = color
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        lo.rotation_euler = rot
        scene.collection.objects.link(lo)

    if style_mode == "gta6":
        if bg:
            bg.inputs[0].default_value = (0.16, 0.22, 0.30, 1.0)
            bg.inputs[1].default_value = 0.72
        add_light("KeySun", (1.6, -2.0, 2.3), (math.radians(58), 0, math.radians(38)), 175, 1.1, (1.0, 0.93, 0.82))
        add_light("SkyFill", (-2.0, -1.6, 1.7), (math.radians(72), 0, math.radians(-50)), 58, 2.6, (0.75, 0.88, 1.0))
        add_light("GoldRim", (-1.1, 1.7, 2.1), (math.radians(118), 0, math.radians(-30)), 145, 1.0, (1.0, 0.86, 0.68))
    elif style_mode == "cinematic":
        if bg:
            bg.inputs[0].default_value = (0.04, 0.048, 0.065, 1.0)
            bg.inputs[1].default_value = 0.48
        add_light("KeyFilm", (1.5, -1.8, 2.2), (math.radians(58), 0, math.radians(40)), 200, 0.9, (1.0, 0.94, 0.86))
        add_light("CoolFill", (-1.9, -1.5, 1.6), (math.radians(76), 0, math.radians(-52)), 42, 2.4, (0.68, 0.84, 1.0))
        add_light("RimFilm", (-0.8, 1.8, 2.2), (math.radians(122), 0, math.radians(-22)), 165, 0.9, (0.95, 0.96, 1.0))
    elif style_mode == "anime":
        if bg:
            bg.inputs[0].default_value = (0.88, 0.92, 0.98, 1.0)
            bg.inputs[1].default_value = 0.85
        add_light("KeyAnime", (1.3, -2.2, 2.3), (math.radians(60), 0, math.radians(30)), 180, 1.5, (1.0, 0.99, 0.97))
        add_light("FillAnime", (-1.6, -2.0, 1.5), (math.radians(80), 0, math.radians(-35)), 65, 2.5, (0.95, 0.97, 1.0))
    elif style_mode == "arcane":
        if bg:
            bg.inputs[0].default_value = (0.06, 0.09, 0.14, 1.0)
            bg.inputs[1].default_value = 0.55
        add_light("KeyWarm", (1.6, -1.9, 2.2), (math.radians(58), 0, math.radians(38)), 175, 1.0, (1.0, 0.86, 0.72))
        add_light("TealFill", (-1.9, -1.5, 1.6), (math.radians(74), 0, math.radians(-50)), 80, 2.0, (0.38, 0.88, 1.0))
        add_light("OrangeRim", (1.1, 1.7, 2.1), (math.radians(118), 0, math.radians(30)), 175, 1.0, (1.0, 0.58, 0.28))
    else:
        if bg:
            bg.inputs[0].default_value = (0.82, 0.84, 0.88, 1.0)
            bg.inputs[1].default_value = 0.75
        add_light("Key", (1.5, -2.0, 2.2), (math.radians(60), 0, math.radians(35)), 120, 1.2, (1, 1, 1))
        add_light("Fill", (-1.8, -1.8, 1.6), (math.radians(75), 0, math.radians(-45)), 50, 2.0, (1, 1, 1))


def render_shots(out_dir, tag, use_dof=False):
    scene = bpy.context.scene
    pts = [
        o.matrix_world @ mathutils.Vector(v)
        for o in bpy.data.objects
        if o.type == "MESH" and not o.hide_render and o.name != "Xa"
        for v in o.bound_box
    ]
    min_z = min(p.z for p in pts)
    max_z = max(p.z for p in pts)

    cam_d = bpy.data.cameras.new("Cam")
    cam_d.lens = 68
    cam = bpy.data.objects.new("Cam", cam_d)
    scene.collection.objects.link(cam)
    scene.camera = cam

    # 1) Face close-up (lay net chuan ngay tren mat y = -0.115!)
    cam.location = (0.14, -0.76, max_z - 0.145)
    target_eyes = mathutils.Vector((0.0, -0.115, max_z - 0.145))
    cam.rotation_euler = (target_eyes - cam.location).to_track_quat("-Z", "Y").to_euler()
    if use_dof:
        cam_d.dof.use_dof = True
        cam_d.dof.focus_distance = (target_eyes - cam.location).length
        cam_d.dof.aperture_fstop = 5.6
    scene.render.filepath = os.path.join(out_dir, f"{tag}_face.png")
    bpy.ops.render.render(write_still=True)

    # 2) Full body 3/4 view (lui xa hon de khong cat dinh dau)
    cam_d.dof.use_dof = False
    cam.location = (0.55, -3.45, (min_z + max_z) * 0.50)
    target_body = mathutils.Vector((0.0, 0.0, (min_z + max_z) * 0.50))
    cam.rotation_euler = (target_body - cam.location).to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = os.path.join(out_dir, f"{tag}_full.png")
    bpy.ops.render.render(write_still=True)


def run_style(blend_path, out_dir, style_mode, export_glb=""):
    bpy.ops.wm.open_mainfile(filepath=blend_path)
    if style_mode != "orig":
        sua_ty_le_dau()
        sua_ao_quan()
        if style_mode == "gta6":
            ap_dung_gta6()
        elif style_mode == "cinematic":
            ap_dung_cinematic()
        elif style_mode == "anime":
            ap_dung_anime()
        elif style_mode == "arcane":
            ap_dung_arcane()

        if style_mode == "gta6" and export_glb:
            os.makedirs(os.path.dirname(export_glb), exist_ok=True)
            bpy.ops.export_scene.gltf(
                filepath=export_glb,
                export_format="GLB",
                export_animations=True,
                export_apply=False,
            )
            print("EXPORTED_GLB:", export_glb)

    setup_scene(style_mode)
    render_shots(out_dir, style_mode, use_dof=(style_mode == "cinematic"))


def main():
    args = parse_args()
    os.makedirs(args.out, exist_ok=True)
    blend_path = bpy.data.filepath
    styles = ["orig", "gta6", "cinematic", "anime", "arcane"] if args.style == "all" else [args.style]
    for st in styles:
        print(f"=== RENDERING STYLE: {st} ===", flush=True)
        run_style(blend_path, args.out, st, export_glb=args.export_glb if st == "gta6" else "")


if __name__ == "__main__":
    main()
