"""Người làng bản chân thực (người tưởng tượng, không dựa theo ai).

Dáng người lấy từ MPFB (phần bổ trợ MakeHuman cho Blender), da, tóc, quần áo lấy từ kho MakeHuman (CC0).
Chạy trong Blender đã cài MPFB:
    blender -b --python nguoi_lang_that.py -- <thư mục kho MakeHuman> <thư mục ảnh xem thử> [tên ...]
"""
import math
import sys
from math import cos, sin, tau
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix, Vector
from bl_ext.user_default.mpfb.services.humanservice import HumanService as H
from bl_ext.user_default.mpfb.services.targetservice import TargetService as TS

GOC = Path(__file__).resolve().parents[2]
tham = sys.argv[sys.argv.index("--") + 1:]
KHO, XEM = Path(tham[0]), Path(tham[1])
NHAC = "nhan-vat/lang-que"

# tên: giới (1 nam), tuổi, cơ, nặng, cao (m), da, sạm, tóc, áo, màu áo, màu quần, giày, nón, dáng ngực
NGUOI = {
    "co-ban-rau": dict(gioi=0, tuoi=.6, co=.36, nang=.44, cao=1.55, da="middleage_asian_female", sam=.80, toc="ponytail01", ao="male_casualsuit01", mau=(.33, .10, .13), quan=(.022, .02, .024), giay="shoes03", non=1),
    "ba-ban-qua": dict(gioi=0, tuoi=.84, co=.32, nang=.50, cao=1.50, da="old_asian_female", sam=.86, toc="ponytail01", ao="male_casualsuit01", mau=(.17, .11, .25), quan=(.02, .02, .026), giay="shoes03", non=1, bac=1),
    "anh-tho": dict(gioi=1, tuoi=.52, co=.72, nang=.45, cao=1.69, da="young_asian_male", sam=.74, toc="short02", ao="male_casualsuit06", mau=(.05, .13, .24), quan=(.09, .10, .12), giay="shoes01", non=0),
    "chu-xe-om": dict(gioi=1, tuoi=.68, co=.55, nang=.60, cao=1.66, da="middleage_asian_male", sam=.76, toc="short04", ao="male_casualsuit03", mau=(.26, .34, .40), quan=(.08, .07, .06), giay="shoes01", non=0),
    "hoc-sinh": dict(gioi=0, tuoi=.42, co=.32, nang=.36, cao=1.56, da="young_asian_female", sam=.92, toc="long01", ao="male_casualsuit01", mau=(.74, .75, .78), quan=(.018, .026, .07), giay="shoes05", non=0),
}

sm = lambda a, b, x: (lambda q: q * q * (3 - 2 * q))(np.clip((x - a) / (b - a), 0, 1))
co = lambda o: np.array([v.co for v in o.data.vertices])


def dat(o, V):
    o.data.vertices.foreach_set("co", V.astype("f4").ravel())
    o.data.update()


# ---------- ảnh ----------
def doc(p, canh):
    """Đọc ảnh thành mảng, thu về cạnh cho trước bằng cách lấy trung bình khối."""
    i = bpy.data.images.load(str(p))
    w, h = i.size
    a = np.empty(w * h * 4, "f4")
    i.pixels.foreach_get(a)
    bpy.data.images.remove(i)
    a = a.reshape(h, w, 4)
    k = max(1, w // canh)
    return a[:h // k * k, :w // k * k].reshape(h // k, k, w // k, k, 4).mean((1, 3))


def anh(ten, a, mau=True, trong=False):
    h, w = a.shape[:2]
    i = bpy.data.images.new(ten, w, h, alpha=trong)
    i.colorspace_settings.name = "sRGB" if mau else "Non-Color"
    q = np.ones((h, w, 4), "f4")
    q[..., :a.shape[2]] = a
    if not trong:
        q[..., 3] = 1
    i.pixels.foreach_set(np.clip(q, 0, 1).ravel())
    i.file_format = "PNG" if trong else "JPEG"
    i.pack()
    return i


def tep(thu_muc, *duoi):
    for d in duoi:
        g = sorted(thu_muc.glob(d))
        if g:
            return g[0]


def vl(ten, mau, noi=None, tho=.8, trong=False, bong=.3, manh=1.0):
    m = bpy.data.materials.new(ten)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value, b.inputs["Specular IOR Level"].default_value = tho, bong
    if isinstance(mau, tuple):
        b.inputs[0].default_value = (*mau, 1)
    else:
        t = nt.nodes.new("ShaderNodeTexImage")
        t.image = mau
        nt.links.new(t.outputs[0], b.inputs[0])
        if trong:
            nt.links.new(t.outputs[1], b.inputs["Alpha"])
    if noi:
        t, n = nt.nodes.new("ShaderNodeTexImage"), nt.nodes.new("ShaderNodeNormalMap")
        t.image, n.inputs[0].default_value = noi, manh
        nt.links.new(t.outputs[0], n.inputs[1])
        nt.links.new(n.outputs[0], b.inputs["Normal"])
    return m


def nhuom(a, ao, mau, tuong_phan):
    """Lấy nếp vải của ảnh gốc, bỏ màu, nhuộm màu mới."""
    l = a[..., :3] @ np.array([.3, .59, .11])
    l = np.clip(l / max(np.median(l[l > .05]), .05), .3, 1.8) ** tuong_phan
    g = np.array(mau) ** (1 / 2.2)
    return np.clip(g * (l * ao)[..., None], 0, 1)


# ---------- động tác ----------
MAP = {"nguc": "spine_03", "lung": "spine_02", "hong": "pelvis", "co": "neck_01", "dau": "head", "goc": "Root"}
for a_, b_ in (("canh", "upperarm"), ("cang", "lowerarm"), ("ban_tay", "hand"), ("dui", "thigh"), ("ong", "calf"), ("ban_chan", "foot")):
    MAP[a_ + "_T"], MAP[a_ + "_P"] = b_ + "_l", b_ + "_r"


class Dang:
    def __init__(self, kh=.13):
        self.x, self.d = {}, {}
        for s, n in ((1, "T"), (-1, "P")):
            self.xoay("canh_" + n, .10, s * kh)
            self.xoay("cang_" + n, .14, s * .05)
            self.xoay("ban_tay_" + n, .12)

    def xoay(self, k, x=0, y=0, z=0):
        k = MAP[k]
        a = self.x.get(k, (0, 0, 0))
        self.x[k] = (a[0] + x, a[1] + y, a[2] + z)


def dung_tho(u):
    q, h = Dang(), sin(tau * u)
    q.xoay("nguc", -.014 * h)
    q.xoay("lung", -.006 * h)
    q.xoay("dau", .014 * h, 0, .05 * sin(tau * u + .6))
    q.xoay("hong", 0, .008 * sin(tau * u + 1))
    for s, n in ((1, "T"), (-1, "P")):
        q.xoay("canh_" + n, 0, -s * .012 * h)
    return q


def di_bo(u):
    q = Dang(.11)
    for n, f in (("T", 0), ("P", .5)):
        a = tau * (u + f)
        gap = .12 + .85 * max(0, cos(a + .25)) ** 1.6
        q.xoay("dui_" + n, -.06 - .42 * sin(a))
        q.xoay("ong_" + n, gap)
        q.xoay("ban_chan_" + n, -(gap - .12) * .35 - .16 * max(0, sin(a)) + .12 * max(0, -sin(a)))
        q.xoay("canh_" + n, .34 * sin(a))
        q.xoay("cang_" + n, -.10 - .14 * max(0, -sin(a)))
    q.d["Root"] = Vector((.012 * sin(tau * u), 0, -.018 + .016 * cos(2 * tau * u)))
    q.xoay("hong", .02, .02 * sin(tau * u), .07 * sin(tau * u))
    q.xoay("nguc", .02, 0, -.11 * sin(tau * u))
    q.xoay("dau", -.02, 0, .05 * sin(tau * u))
    return q


def ghi(rig, ten, ham, nf, buoc):
    act = bpy.data.actions.new(ten)
    act.use_fake_user = True
    rig.animation_data_create()
    rig.animation_data.action = act
    truoc = {}
    ngon = {}
    B = rig.data.bones
    for s in "lr":
        ax = (B[f"index_01_{s}"].head_local - B[f"pinky_01_{s}"].head_local).normalized()
        g = B[f"middle_01_{s}"]
        d = g.tail_local - g.head_local
        pal = B[f"thumb_03_{s}"].tail_local - g.head_local
        pal -= d * (pal.dot(d) / d.dot(d))
        pal -= ax * pal.dot(ax)
        c = 1 if (Matrix.Rotation(.5, 3, ax) @ d - d).dot(pal) > 0 else -1
        for f in ("index", "middle", "ring", "pinky"):
            for i, v in ((1, .22), (2, .34), (3, .2)):
                ngon[f"{f}_0{i}_{s}"] = (ax, v * c)
    for f in range(0, nf + 1, buoc):
        q = ham(f / nf)
        for pb in rig.pose.bones:
            if pb.name not in q.x and pb.name != "Root" and f not in (0, nf):
                continue
            r = B[pb.name].matrix_local.to_3x3()
            pb.rotation_mode = "QUATERNION"
            if pb.name in ngon:
                m = Matrix.Rotation(ngon[pb.name][1], 3, ngon[pb.name][0])
            else:
                x, y, z = q.x.get(pb.name, (0, 0, 0))
                m = Matrix.Rotation(z, 3, "Z") @ Matrix.Rotation(y, 3, "Y") @ Matrix.Rotation(x, 3, "X")
            k = (r.inverted() @ m @ r).to_quaternion()
            if pb.name in truoc and truoc[pb.name].dot(k) < 0:
                k.negate()
            truoc[pb.name] = pb.rotation_quaternion = k
            pb.location = r.inverted() @ q.d.get(pb.name, Vector())
            pb.keyframe_insert("rotation_quaternion", frame=f + 1)
            if pb.name == "Root":
                pb.keyframe_insert("location", frame=f + 1)
    return act


# ---------- dựng một người ----------
def lam(ten, n):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.preferences.addon_enable(module="bl_ext.user_default.mpfb")
    b = H.create_human(macro_detail_dict=dict(gender=float(n["gioi"]), age=n["tuoi"], muscle=n["co"], weight=n["nang"], proportions=.55, height=.5, cupsize=.42, firmness=.45, race=dict(asian=1.0, caucasian=0.0, african=0.0)))
    TS.bake_targets(b)
    H.add_builtin_rig(b, "game_engine")
    rig = b.parent
    mon = {}
    mat_ = "eyes/high-poly/high-poly"
    for k, p, loai in (("mat", mat_, "Eyes"), ("mi", "eyelashes/eyelashes01/eyelashes01", "Eyelashes"), ("may", "eyebrows/{0}/{0}".format("eyebrow012" if n["gioi"] else "eyebrow001"), "Eyebrows"),
                       ("toc", f"hair/{n['toc']}/{n['toc']}", "Hair"), ("ao", f"clothes/{n['ao']}/{n['ao']}", "Clothes"), ("giay", f"clothes/{n['giay']}/{n['giay']}", "Clothes")):
        mon[k] = H.add_mhclo_asset(str(KHO / f"{p}.mhclo"), b, loai, 0)
    bo = [b, *mon.values()]

    # tay buông xuôi rồi lấy đó làm dáng gốc
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="POSE")

    def huong(x, goc, giu_y=1.0):
        bpy.context.view_layer.update()
        pb = rig.pose.bones[x]
        d = (pb.tail - pb.head).normalized()
        s, a, y = 1 if pb.head.x > 0 else -1, math.radians(goc), d.y * giu_y
        r = math.sqrt(max(0, 1 - y * y))
        q = d.rotation_difference(Vector((s * r * sin(a), y, -r * cos(a)))).to_matrix().to_4x4()
        h = Matrix.Translation(pb.head)
        pb.matrix = h @ q @ h.inverted() @ pb.matrix
    for s in "lr":
        for x, g, y in (("upperarm", 19, .4), ("lowerarm", 14, .75), ("hand", 8, .75), ("thigh", 2.4, 1), ("calf", 2, 1)):
            huong(f"{x}_{s}", g, y)
    bpy.ops.object.mode_set(mode="OBJECT")
    for o in bo:
        for q in o.modifiers:
            q.show_viewport = q.type == "ARMATURE"
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    moi = {o: np.array([v.co for v in o.evaluated_get(dg).data.vertices]) for o in bo}
    for o, V in moi.items():
        dat(o, V)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="POSE")
    bpy.ops.pose.select_all(action="SELECT")
    bpy.ops.pose.armature_apply()
    bpy.ops.object.mode_set(mode="OBJECT")

    # bỏ phần da nằm dưới quần áo
    for o in bo:
        bpy.context.view_layer.objects.active = o
        for q in list(o.modifiers):
            if q.type == "MASK":
                q.show_viewport = True
                bpy.ops.object.modifier_apply(modifier=q.name)
            else:
                o.modifiers.remove(q)

    # đúng chiều cao, chân chạm đất
    lo, hi = co(mon["giay"])[:, 2].min(), co(b)[:, 2].max()
    M = Matrix.Scale(n["cao"] / (hi - lo), 4) @ Matrix.Translation((0, 0, -lo))
    for o in [*bo, rig]:
        o.data.transform(M)

    # bỏ lớp giác mạc trong suốt, nếu không mắt bị che mất
    import bmesh
    o = mon["mat"]
    bm = bmesh.new()
    bm.from_mesh(o.data)
    u = bm.loops.layers.uv.active
    c = {f: np.mean([l[u].uv for l in f.loops], 0) for f in bm.faces}
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if c[f][0] > .86 and c[f][1] < .14], context="FACES")
    bm.to_mesh(o.data)
    bm.free()

    # cổ tất lòi qua ống quần: cắt bỏ
    o = mon["giay"]
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > .068 * n["cao"]], context="VERTS")
    bm.to_mesh(o.data)
    bm.free()
    if n["toc"] in ("long01", "ponytail01"):  # tóc dài: đẩy ra sau cho khỏi lút vào lưng áo
        V = co(mon["toc"])
        V[:, 1] += .03 * sm(n["cao"] * .86, n["cao"] * .76, V[:, 2]) * (V[:, 1] > 0)
        dat(mon["toc"], V)

    # chất liệu
    d = doc(tep(KHO / "skins" / n["da"], "*diffuse*.png"), 1024)
    s = n["sam"]
    da = d[..., :3] * np.array([s, s ** 1.35, s ** 1.75])
    k = KHO / "clothes" / n["ao"]
    a, bong = doc(tep(k, "*diffuse*"), 1024), doc(tep(k, "*_ao*"), 1024)[..., 0]
    noi = anh("Vai noi", doc(tep(k, "*normal*"), 1024)[..., :3], False)
    trang = n["ao"] == "male_casualsuit06"
    v_ao = anh("Ao", nhuom(np.ones_like(a) if trang else a, .35 + .65 * bong, n["mau"], .8 if n["ao"] != "male_casualsuit03" else .28))
    v_quan = anh("Quan", nhuom(a, .4 + .6 * bong, n["quan"], .45))
    o = mon["ao"]
    o.data.materials.clear()
    o.data.materials.append(vl("Ao", v_ao, noi, .9))
    o.data.materials.append(vl("Quan", v_quan, noi, .9))
    uv = o.data.uv_layers[0].data
    if n["ao"] == "male_casualsuit01":
        loai = [int(.355 < np.mean([uv[l].uv[0] for l in p.loop_indices]) < .715 or p.center.z < .36 * n["cao"] and abs(p.center.x) < .14 * n["cao"]) for p in o.data.polygons]
    else:  # áo và quần là hai mảnh rời
        cha = list(range(len(o.data.vertices)))

        def r(x):
            while cha[x] != x:
                cha[x] = cha[cha[x]]
                x = cha[x]
            return x
        for e in o.data.edges:
            cha[r(e.vertices[0])] = r(e.vertices[1])
        V, thap = co(o), {}
        for i in range(len(V)):
            thap[r(i)] = min(thap.get(r(i), 9), V[i, 2])
        loai = [int(thap[r(p.vertices[0])] < .4) for p in o.data.polygons]
    o.data.polygons.foreach_set("material_index", loai)

    def mot(o, m):
        o.data.materials.clear()
        o.data.materials.append(m)
        o.data.polygons.foreach_set("material_index", [0] * len(o.data.polygons))
    mot(b, vl("Da", anh("Da", da), None, .55, bong=.4))
    t = doc(KHO / "eyes/materials/brown_eye.png", 512)
    mot(mon["mat"], vl("Mat", anh("Mat", t, trong=False), None, .1, bong=.6))
    for x, thu in (("mi", KHO / "eyelashes/eyelashes01"), ("may", KHO / "eyebrows" / ("eyebrow012" if n["gioi"] else "eyebrow001")), ("toc", KHO / "hair" / n["toc"])):
        t = doc(tep(thu, "*diffuse*.png", "*.png"), 512 if x == "toc" else 256)
        l = t[..., :3] @ np.array([.3, .59, .11])
        l = np.clip(l / max(l[t[..., 3] > .5].mean(), .02), .35, 2.2)[..., None]
        t = np.concatenate([l * (np.array([.50, .49, .48]) if n.get("bac") and x == "toc" else np.array([.115, .095, .085])), t[..., 3:]], -1)
        mot(mon[x], vl({"mi": "Mi", "may": "May", "toc": "Toc"}[x], anh(x, t, trong=True), None, .62, True, .35))
    k = KHO / "clothes" / n["giay"]
    mot(mon["giay"], vl("Giay", anh("Giay", doc(tep(k, "*diffuse*"), 512)[..., :3]), None, .6))

    if n["non"]:  # nón lá, đội theo đỉnh đầu
        V = co(mon["toc"])
        dau = co(b)
        g = dau[dau[:, 2] > n["cao"] - .16]
        c, dinh = (g.min(0) + g.max(0)) / 2, max(V[:, 2].max(), n["cao"])
        S, vong = 40, [(.0, .125), (.012, .118), (.075, .072), (.14, .024), (.205, -.022), (.212, -.028), (.2, -.024), (.13, .022), (.06, .07)]
        P = [(c[0] + r_ * cos(tau * j / S), c[1] + .008 + r_ * sin(tau * j / S), dinh - .035 + z + r_ * sin(tau * j / S) * .10) for r_, z in vong for j in range(S)]
        F = [(i * S + j, (i + 1) * S + j, (i + 1) * S + (j + 1) % S, i * S + (j + 1) % S) for i in range(len(vong) - 1) for j in range(S)]
        me = bpy.data.meshes.new("Non la")
        me.from_pydata(P, [], F)
        u = me.uv_layers.new(name="UVMap")
        for p in me.polygons:
            for l, v in zip(p.loop_indices, p.vertices):
                j, i = v % S, v // S
                if j == 0 and p.index % S == S - 1:
                    j = S
                u.data[l].uv = (j / S, vong[i][0] / .212 * .5 + (.5 if i > 5 else 0))
        yy, xx = np.mgrid[0:512, 0:1024]
        rn = np.random.default_rng(3)
        la = .92 + .08 * np.sin(xx / 1024 * tau * 96) + rn.normal(0, .025, (1, 1024)) + rn.normal(0, .012, (512, 1024))
        vg = 1 - .28 * np.exp(-(((yy % 17) - 8) / 1.6) ** 2)
        mau = np.array([.83, .74, .54]) * (la * vg)[..., None]
        me.materials.append(vl("Non la", anh("Non la", mau), None, .7))
        o = mon["non"] = bpy.data.objects.new("Non la", me)
        bpy.context.scene.collection.objects.link(o)
        bpy.context.view_layer.objects.active = o
        if np.mean([p.normal.z for p in me.polygons[S:S * 4]]) < 0:
            me.flip_normals()

    # nhẹ bớt lưới rồi gắn xương
    bo = [b, *mon.values()]
    xuong = {x.name for x in rig.data.bones}
    han = dict(mat=.35, mi=.5, may=1, toc=1, ao=1, giay=.6, non=1)
    for k, o in [("da", b), *mon.items()]:
        o.name = o.data.name = {"da": "Da", "mat": "Mat", "mi": "Mi", "may": "May", "toc": "Toc", "ao": "Quan ao", "giay": "Giay", "non": "Non la"}[k]
        o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
        so = sum(len(p.vertices) - 2 for p in o.data.polygons)
        tl = min(han.get(k, 1), 9000 / so) if k != "da" else min(1, 11000 / so)
        if tl < .98:
            bpy.context.view_layer.objects.active = o
            m = o.modifiers.new("nhe", "DECIMATE")
            m.ratio = tl
            bpy.ops.object.modifier_apply(modifier="nhe")
        if k in ("mat", "mi", "may", "toc", "non"):
            o.vertex_groups.clear()
            V = co(o)
            w = sm(n["cao"] * .80, n["cao"] * .87, V[:, 2]) if k == "toc" else np.ones(len(V))
            for x, q in (("head", w), ("spine_03", 1 - w)):
                g = o.vertex_groups.new(name=x)
                for i in np.where(q > .003)[0]:
                    g.add([int(i)], float(q[i]), "REPLACE")
        else:
            for g in list(o.vertex_groups):
                if g.name not in xuong:
                    o.vertex_groups.remove(g)
            bpy.context.view_layer.objects.active = o
            bpy.ops.object.vertex_group_normalize_all(lock_active=False)
        o.parent, o.matrix_parent_inverse, o.matrix_basis = rig, Matrix(), Matrix()
        o.modifiers.new("Xuong", "ARMATURE").object = rig
        o.hide_render = o.hide_viewport = False
        o.hide_set(False)
    bo.append(ban_xa(bo, rig))
    rig.name = rig.data.name = ten
    rig.matrix_basis = Matrix()
    for q in list(bpy.data.actions):
        bpy.data.actions.remove(q)
    sc = bpy.context.scene
    sc.render.fps = 24
    A = [ghi(rig, "Dung tho", dung_tho, 72, 4), ghi(rig, "Di bo", di_bo, 26, 2)]
    rig.animation_data.action = A[0]
    sc.frame_start, sc.frame_end = 1, 72
    sc.frame_set(1)
    bpy.data.orphans_purge(do_recursive=True)

    bpy.ops.wm.save_as_mainfile(filepath=str(GOC / f"file-blender/{NHAC}/{ten}-that.blend"), compress=True)
    bpy.ops.object.select_all(action="DESELECT")
    for o in [*bo, rig]:
        o.select_set(True)
    ra = GOC / f"mo-hinh/{NHAC}/{ten}-that.glb"
    bpy.ops.export_scene.gltf(filepath=str(ra), export_format="GLB", use_selection=True, export_animations=True, export_animation_mode="ACTIONS", export_image_format="AUTO", export_jpeg_quality=86)
    cat_trong(ra)
    print("XONG", ten, {o.name: sum(len(p.vertices) - 2 for p in o.data.polygons) for o in bo}, round(ra.stat().st_size / 1e6, 2), "MB")

    # ảnh xem thử
    sc.render.engine = "CYCLES"
    sc.cycles.samples, sc.cycles.use_denoising = 10, True
    w = sc.world = bpy.data.worlds.new("t")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.62, .68, .75, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = .7
    den = bpy.data.objects.new("n", bpy.data.lights.new("n", "SUN"))
    den.data.energy, den.rotation_euler = 2.6, (.8, .1, .6)
    may = bpy.data.objects.new("m", bpy.data.cameras.new("m"))
    for o in (den, may):
        sc.collection.objects.link(o)
    sc.camera, may.data.type = may, "ORTHO"
    sc.view_settings.view_transform = "Standard"
    for i, (h, tam, rong, kt, act, f) in enumerate((((.25, -1, .05), n["cao"] * .5, n["cao"] * 1.1, (360, 640), 0, 1), ((-.9, -.8, .1), n["cao"] * .5, n["cao"] * 1.1, (360, 640), 1, 8), ((.35, -1, .05), n["cao"] * .92, .42, (640, 640), 0, 1))):
        rig.animation_data.action = A[act]
        sc.frame_set(f)
        h = Vector(h).normalized()
        may.location = Vector((0, 0, tam)) + h * 4
        may.rotation_euler = (-h).to_track_quat("-Z", "Y").to_euler()
        may.data.ortho_scale = rong
        sc.render.resolution_x, sc.render.resolution_y = kt
        sc.render.filepath = str(XEM / f"{ten}-{i}.png")
        bpy.ops.render.render(write_still=True)


def ban_xa(bo, rig):
    """Gộp cả người thành một lưới nhẹ, màu nằm ở đỉnh, dùng khi người đứng xa."""
    ds = []
    for o in bo:
        if o.name.split(".")[0] in ("Mat", "Mi", "May"):
            continue
        q = o.copy()
        q.data = o.data.copy()
        bpy.context.scene.collection.objects.link(q)
        for m in list(q.modifiers):
            q.modifiers.remove(m)
        me = q.data
        uv = np.empty(len(me.loops) * 2, "f4")
        me.uv_layers[0].data.foreach_get("uv", uv)
        uv = uv.reshape(-1, 2)
        vl_ = np.empty(len(me.polygons), int)
        me.polygons.foreach_get("material_index", vl_)
        so = np.empty(len(me.polygons), int)
        me.polygons.foreach_get("loop_total", so)
        vl_ = np.repeat(vl_, so)
        mau = np.ones((len(me.loops), 4), "f4")
        for i, m in enumerate(me.materials):
            t = m.node_tree.nodes["Principled BSDF"].inputs[0].links[0].from_node.image
            w, h = t.size
            a = np.empty(w * h * 4, "f4")
            t.pixels.foreach_get(a)
            k = max(1, w // 128)
            a = a.reshape(h, w, 4)[:h // k * k, :w // k * k].reshape(h // k, k, w // k, k, 4)
            tr = a[..., 3:].sum((1, 3))
            a = (a[..., :3] * a[..., 3:]).sum((1, 3)) / np.maximum(tr, 1e-3)
            c = vl_ == i
            g = np.floor(uv[c] % 1 * [a.shape[1], a.shape[0]]).astype(int)
            mau[c, :3] = a[np.minimum(g[:, 1], a.shape[0] - 1), np.minimum(g[:, 0], a.shape[1] - 1)]
        # về một màu mỗi đỉnh để lúc giảm lưới không bị rách
        vi = np.empty(len(me.loops), int)
        me.loops.foreach_get("vertex_index", vi)
        tong, dem = np.zeros((len(me.vertices), 4)), np.bincount(vi, minlength=len(me.vertices))
        np.add.at(tong, vi, mau)
        me.color_attributes.new("Mau", "BYTE_COLOR", "POINT").data.foreach_set("color_srgb", (tong / np.maximum(dem, 1)[:, None]).astype("f4").ravel())
        while me.uv_layers:
            me.uv_layers.remove(me.uv_layers[0])
        me.materials.clear()
        bpy.context.view_layer.objects.active = q
        x = q.modifiers.new("n", "DECIMATE")
        so = sum(len(p.vertices) - 2 for p in me.polygons)
        x.ratio = min(1, {"Da": 1500, "Quan ao": 1500, "Toc": 700, "Giay": 300, "Non la": 240}[q.name.split(".")[0]] / so)
        bpy.ops.object.modifier_apply(modifier="n")
        ds.append(q)
    bpy.ops.object.select_all(action="DESELECT")
    for q in ds:
        q.select_set(True)
    bpy.context.view_layer.objects.active = ds[0]
    bpy.ops.object.join()
    q = bpy.context.view_layer.objects.active
    q.name = q.data.name = "Xa"
    m = vl("Xa", (1, 1, 1), None, .85)
    n = m.node_tree.nodes.new("ShaderNodeVertexColor")
    n.layer_name = "Mau"
    m.node_tree.links.new(n.outputs[0], m.node_tree.nodes["Principled BSDF"].inputs[0])
    q.data.materials.clear()
    q.data.materials.append(m)
    q.data.polygons.foreach_set("material_index", [0] * len(q.data.polygons))
    q.modifiers.new("Xuong", "ARMATURE").object = rig
    q.hide_render = True
    return q


def cat_trong(p):
    """Tóc, mi, mày: cắt theo ngưỡng thay vì trộn, để trình duyệt vẽ đúng thứ tự."""
    import json
    import struct
    b = p.read_bytes()
    n = struct.unpack("<I", b[12:16])[0]
    j = json.loads(b[20:20 + n])
    for m in j["materials"]:
        if m["name"] == "Xa":
            m["doubleSided"] = True
        elif m["name"] in ("Toc", "Mi", "May"):
            m["alphaMode"], m["alphaCutoff"], m["doubleSided"] = "MASK", .4, True
        elif m["name"] != "Non la":
            m.pop("doubleSided", None)
    t = json.dumps(j, ensure_ascii=False).encode()
    t += b" " * (-len(t) % 4)
    r = b[20 + n:]
    p.write_bytes(struct.pack("<III", 0x46546C67, 2, 20 + len(t) + len(r)) + struct.pack("<II", len(t), 0x4E4F534A) + t + r)


for ten in tham[2:] or NGUOI:
    lam(ten, NGUOI[ten])
