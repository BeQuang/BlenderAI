"""Tạo linh thú NGHÊ CON: hình, màu, bộ xương và 3 động tác, rồi xuất sang trang xem.

Cách chạy: kéo file này thả vào  chay-script.bat,
hoặc trong Blender mở thẻ Scripting > Open > chọn file này > Run Script.
Lưu ý: script xoá mọi thứ trong file Blender đang mở, nên hãy chạy ở file mới.
"""
import math
import os
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix, Vector

GOC = Path(__file__).resolve().parent.parent if "__file__" in globals() else Path(r"D:\BlenderAI")
if not (GOC / "mo-hinh").exists():
    GOC = Path(r"D:\BlenderAI")
LOAI = "dong-vat/linh-vat"  # folder con trong file-blender/ và mo-hinh/; dời nghê con bằng kho.py thì sửa cả ở đây

# ===== BẢNG MÀU: đổi ở đây để ra skin khác =====
MAU = {
    "long": "#f2a33a",   # lông thân
    "bung": "#ffe9c4",   # bụng, mõm
    "bom": "#1f9e93",    # bờm, đuôi
    "bom2": "#8fe0c8",   # ngọn bờm
    "vong": "#d92b2b",   # vòng cổ
    "vang": "#ffc933",   # chuông, ngọc trán
    "mui": "#8a2f2a",
    "mat": "#2a1712",
    "trang": "#ffffff",
}


def mau(ten):
    """Mã màu hex sang giá trị tuyến tính mà Blender dùng."""
    h = MAU.get(ten, ten).lstrip("#")
    c = np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


# ===== DỌN CẢNH =====
bpy.ops.object.select_all(action="DESELECT")
for khoi in (bpy.data.objects, bpy.data.meshes, bpy.data.armatures, bpy.data.materials, bpy.data.actions):
    for x in list(khoi):
        khoi.remove(x)
scene = bpy.context.scene
scene.render.fps = 24

# ===== THÂN: nhiều khối bầu dục hoà vào nhau =====
# (tâm, bán kính, góc nghiêng quanh trục trước-sau, xương, màu). Mặt hướng về -Y, đơn vị mét.
KHOI = [
    ((0, .20, .38), (.235, .24, .23), 0, "hong", "long"),
    ((0, .06, .38), (.225, .25, .215), 0, "hong", "long"),
    ((0, -.10, .43), (.24, .24, .24), 0, "nguc", "long"),
    ((0, -.20, .38), (.17, .17, .19), 0, "nguc", "bung"),
    ((0, .06, .29), (.17, .24, .15), 0, "hong", "bung"),
    ((0, -.17, .60), (.19, .18, .18), 0, "nguc", "long"),
    ((0, -.28, .83), (.345, .30, .30), 0, "dau", "long"),
    ((0, -.545, .73), (.165, .13, .105), 0, "dau", "bung"),
    ((0, -.47, .655), (.14, .13, .075), 0, "dau", "bung"),
]
for s, ten in ((1, "T"), (-1, "P")):  # Trái, Phải
    KHOI += [
        ((s * .18, -.42, .72), (.14, .13, .13), 0, "dau", "long"),
        ((s * .15, -.20, .20), (.095, .10, .20), 0, f"chan_truoc_{ten}", "long"),
        ((s * .15, -.245, .075), (.115, .14, .078), 0, f"chan_truoc_{ten}", "bung"),
        ((s * .17, .23, .22), (.12, .14, .20), 0, f"chan_sau_{ten}", "long"),
        ((s * .17, .19, .075), (.115, .145, .078), 0, f"chan_sau_{ten}", "bung"),
        ((s * .37, -.22, .90), (.075, .055, .16), s * .75, f"tai_{ten}", "long"),
    ]


def qua_cau(tam, r, nghieng=0, chi_tiet=2):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=chi_tiet, radius=1)
    o = bpy.context.object
    m = Matrix.Translation(tam) @ Matrix.Rotation(nghieng, 4, "Y") @ Matrix.Diagonal((*r, 1))
    o.data.transform(m)
    return o


def gop(ds):
    bpy.ops.object.select_all(action="DESELECT")
    for o in ds:
        o.select_set(True)
    bpy.context.view_layer.objects.active = ds[0]
    if len(ds) > 1:
        bpy.ops.object.join()
    return bpy.context.object


than = gop([qua_cau(c, r, g, 3) for c, r, g, _, _ in KHOI])
m = than.modifiers.new("Hoa khoi", "REMESH")
m.mode, m.voxel_size = "VOXEL", .016
m = than.modifiers.new("Lam min", "SMOOTH")
m.factor, m.iterations = .5, 14
m = than.modifiers.new("Giam luoi", "DECIMATE")
m.ratio = .22
for md in list(than.modifiers):
    bpy.ops.object.modifier_apply(modifier=md.name)

P = np.array([v.co for v in than.data.vertices])


def khoang_cach(P, c, r, g):
    """Khoảng cách gần đúng tới từng khối, để chia màu và trọng số xương cho mềm."""
    d = P - np.array(c)
    cos, sin = math.cos(-g), math.sin(-g)
    d = np.stack([d[:, 0] * cos + d[:, 2] * sin, d[:, 1], -d[:, 0] * sin + d[:, 2] * cos], 1)
    k = np.linalg.norm(d / np.array(r), axis=1)
    return (k - 1) * min(r)


D = np.stack([khoang_cach(P, c, r, g) for c, r, g, _, _ in KHOI], 1)


def mem(D, k):
    w = np.exp(-(D - D.min(1, keepdims=True)) / k)
    return w / w.sum(1, keepdims=True)


W_xuong, W_mau = mem(D, .022), mem(D, .010)
mau_than = W_mau @ np.stack([mau(c) for *_, c in KHOI])


def gan_mau(o, ds_mau):
    a = o.data.color_attributes.new("Mau", "FLOAT_COLOR", "POINT")
    a.data.foreach_set("color", np.concatenate([ds_mau, np.ones((len(ds_mau), 1))], 1).astype("f4").ravel())


gan_mau(than, mau_than)
for ten in sorted({k[3] for k in KHOI}):
    g = than.vertex_groups.new(name=ten)
    cot = W_xuong[:, [i for i, k in enumerate(KHOI) if k[3] == ten]].sum(1)
    for i in np.nonzero(cot > .01)[0]:
        g.add([int(i)], float(cot[i]), "REPLACE")

# ===== VẬT LIỆU =====
def vat_lieu(ten, nham, kim_loai=0):
    v = bpy.data.materials.new(ten)
    v.use_nodes = True
    n = v.node_tree.nodes
    bsdf = next(x for x in n if x.type == "BSDF_PRINCIPLED")
    a = n.new("ShaderNodeVertexColor")
    a.layer_name = "Mau"
    v.node_tree.links.new(a.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = nham
    bsdf.inputs["Metallic"].default_value = kim_loai
    return v


VL = {"long": vat_lieu("Long", .62), "bong": vat_lieu("Bong", .18), "kim": vat_lieu("Kim loai", .3, .75)}
than.data.materials.append(VL["long"])

# ===== CHI TIẾT GẮN CỨNG VÀO XƯƠNG =====
chi_tiet = []


def gan(o, xuong, mau1, vl="long", mau2=None, truc=None):
    """Gắn cả vật vào một xương; mau2 là màu chuyển dần dọc theo `truc` (mảng 0-1)."""
    n = len(o.data.vertices)
    c = np.tile(mau(mau1), (n, 1))
    if mau2 is not None:
        t = np.clip(truc, 0, 1)[:, None]
        c = c * (1 - t) + mau(mau2) * t
    gan_mau(o, c)
    o.vertex_groups.new(name=xuong).add(list(range(n)), 1, "REPLACE")
    o.data.materials.clear()
    o.data.materials.append(VL[vl])
    chi_tiet.append(o)
    return o


def ong(diem, ban_kinh, canh=8):
    """Ống uốn theo đường điểm, to nhỏ theo ban_kinh."""
    diem = np.array(diem, float)
    n, v, f, t = len(diem), [], [], []
    tt = np.gradient(diem, axis=0)
    tt /= np.linalg.norm(tt, axis=1, keepdims=True)
    chuan = np.cross(tt[0], (0, 0, 1.0) if abs(tt[0][2]) < .9 else (1.0, 0, 0))
    for i in range(n):
        chuan = chuan - tt[i] * (chuan @ tt[i])
        chuan /= np.linalg.norm(chuan)
        b = np.cross(tt[i], chuan)
        for j in range(canh):
            a = 2 * math.pi * j / canh
            v.append(diem[i] + ban_kinh[i] * (math.cos(a) * chuan + math.sin(a) * b))
            t.append(i / (n - 1))
    for i in range(n - 1):
        for j in range(canh):
            k = (j + 1) % canh
            f.append((i * canh + j, i * canh + k, (i + 1) * canh + k, (i + 1) * canh + j))
    f += [tuple(range(canh))[::-1], tuple(range((n - 1) * canh, n * canh))]
    me = bpy.data.meshes.new("ong")
    me.from_pydata([tuple(map(float, x)) for x in v], [], f)
    me.update()
    o = bpy.data.objects.new("ong", me)
    scene.collection.objects.link(o)
    return o, np.array(t)


def xoan(tam, r, phai, len_tren, xuong, chieu=1, vong=1.45, day=.42):
    """Lọn bờm cuộn xoáy: hoa văn đặc trưng của nghê. Bắt đầu từ ngoài, cuộn vào tâm."""
    tam, phai, len_tren = map(np.array, (tam, phai, len_tren))
    phai = phai / np.linalg.norm(phai)
    len_tren = len_tren - phai * (len_tren @ phai)
    len_tren = len_tren / np.linalg.norm(len_tren)
    ngoai = np.cross(phai, len_tren)
    s = np.linspace(0, 1, 20)
    goc = chieu * s * vong * 2 * math.pi
    ban = r * (1 - .80 * s)
    diem = tam + np.outer(ban * np.cos(goc), phai) + np.outer(ban * np.sin(goc), len_tren) + np.outer(-s * r * .38, ngoai)
    day_ong = r * day * (1 - .30 * s) * np.clip(s * 7 + .25, 0, 1)
    o, t = ong(diem, day_ong)
    gan(o, xuong, "bom", mau2="bom2", truc=t ** 1.5)


# Bờm quanh đầu: ba hàng lọn xoáy
for y, ban_x, ban_z, r, so, mo in ((-.20, .335, .315, .098, 9, 118), (-.055, .30, .29, .112, 8, 122), (.07, .20, .20, .10, 5, 100)):
    for i in range(so):
        a = math.radians(-mo + 2 * mo * i / (so - 1))
        ra = np.array([math.sin(a), 0, math.cos(a)])
        c = (ra[0] * ban_x, y, .84 + ra[2] * ban_z)
        ngang = np.array([math.cos(a), 0, -math.sin(a)])
        s = 1 if a >= 0 else -1
        xoan(c, r, ra, ngang * s + np.array([0, .25, 0]), "dau", chieu=s)
# Lông mày và râu cuộn
for s, ten in ((1, "T"), (-1, "P")):
    xoan((s * .165, -.535, 1.01), .052, (s, 0, .1), (0, .2, 1), "dau", chieu=s, vong=1.2, day=.5)
    xoan((s * .285, -.46, .665), .058, (-s, .3, 0), (0, .1, -1), "dau", chieu=s, vong=1.2, day=.5)
# Vảy lưng
for i in range(5):
    y = .02 + i * .085
    gan(qua_cau((0, y, .615 - .9 * max(0, y - .12) ** 2 - i * .004), (.045, .055, .05)), "hong", "bom2")
# Đuôi: ba lọn lửa, mỗi lọn theo một xương để vẫy mềm
goc_duoi = [((0, .40, .42), (0, .50, .50), (0, .56, .60)), ((0, .54, .57), (0, .60, .70), (0, .56, .83))]
o, t = ong(goc_duoi[0], [.075, .08, .07], 10); gan(o, "duoi_1", "long", mau2="bom", truc=t * 2)
o, t = ong(goc_duoi[1], [.095, .10, .06], 10); gan(o, "duoi_2", "bom")
xoan((0, .50, .87), .125, (0, 1, .1), (0, 0, 1), "duoi_3", chieu=1, vong=1.35)
for s in (1, -1):
    xoan((s * .10, .59, .72), .085, (s, .3, 0), (0, 0, 1), "duoi_2", chieu=1, vong=1.3)

# Mắt
for s, ten in ((1, "T"), (-1, "P")):
    b = f"mat_{ten}"
    gan(qua_cau((s * .145, -.530, .855), (.086, .050, .104), s * .08, 3), b, "trang", "bong")
    gan(qua_cau((s * .138, -.556, .850), (.063, .034, .080), s * .08, 3), b, "mat", "bong")
    gan(qua_cau((s * .138 + .022, -.587, .885), (.021, .010, .026)), b, "trang", "bong")
    gan(qua_cau((s * .138 - .020, -.586, .822), (.010, .007, .012)), b, "trang", "bong")
    # má hồng, răng nanh
    gan(qua_cau((s * .262, -.505, .742), (.042, .020, .028)), "dau", "#ff8a6b")
    gan(qua_cau((s * .072, -.640, .672), (.016, .014, .032)), "dau", "trang", "bong")
gan(qua_cau((0, -.668, .775), (.060, .034, .040), 0, 3), "dau", "mui", "bong")
# Miệng cười
for s in (1, -1):
    u = np.linspace(0, 1, 9)
    d = [(s * .108 * x, -.672 + .055 * x ** 2, .705 - .028 * math.sin(math.pi * x) + .014 * x) for x in u]
    o, _ = ong(d, [.009] * 8 + [.004], 6); gan(o, "dau", "mui")
# Ngọc trán, vòng cổ, chuông
gan(qua_cau((0, -.560, 1.00), (.040, .026, .050), 0, 3), "dau", "vang", "kim")
u = np.linspace(0, 2 * math.pi, 29)
o, _ = ong([(.222 * math.sin(a), -.185 - .205 * math.cos(a), .545 - .055 * math.cos(a)) for a in u], [.034] * 29, 8)
gan(o, "nguc", "vong")
gan(qua_cau((0, -.415, .455), (.058, .055, .058), 0, 3), "nguc", "vang", "kim")
gan(qua_cau((0, -.462, .438), (.012, .014, .026)), "nguc", "mat")

# ===== GỘP MỘT MESH =====
nghe = gop([than] + chi_tiet)
nghe.name = nghe.data.name = "Nghe con"
bpy.ops.object.shade_smooth()
# Sáng trên, tối dưới: bước đơn giản nhất của kiểu màu vẽ tay
me = nghe.data
N = np.array([v.normal for v in me.vertices])
Z = np.array([v.co.z for v in me.vertices])
c = np.empty(len(me.vertices) * 4, "f4")
me.color_attributes["Mau"].data.foreach_get("color", c)
c = c.reshape(-1, 4)
do_sang = .80 + .22 * (N[:, 2] * .5 + .5) + .10 * np.clip(Z, 0, 1)
am = np.stack([do_sang ** .8, do_sang, do_sang ** 1.25], 1)  # vùng tối ngả ấm
c[:, :3] = np.clip(c[:, :3] * am, 0, 1)
me.color_attributes["Mau"].data.foreach_set("color", c.ravel())
me.color_attributes.active_color_name = "Mau"

# ===== BỘ XƯƠNG =====
XUONG = {  # tên: (gốc, ngọn, xương cha)
    "goc": ((0, .05, 0), (0, .05, .15), None),
    "hong": ((0, .16, .36), (0, -.02, .40), "goc"),
    "nguc": ((0, -.02, .40), (0, -.16, .60), "hong"),
    "dau": ((0, -.18, .62), (0, -.24, 1.02), "nguc"),
    "duoi_1": ((0, .40, .42), (0, .55, .57), "hong"),
    "duoi_2": ((0, .55, .57), (0, .57, .80), "duoi_1"),
    "duoi_3": ((0, .57, .80), (0, .50, 1.0), "duoi_2"),
}
for s, ten in ((1, "T"), (-1, "P")):
    XUONG[f"chan_truoc_{ten}"] = ((s * .15, -.18, .34), (s * .15, -.20, .04), "nguc")
    XUONG[f"chan_sau_{ten}"] = ((s * .17, .22, .34), (s * .17, .20, .04), "hong")
    XUONG[f"tai_{ten}"] = ((s * .28, -.22, .99), (s * .47, -.22, .80), "dau")
    XUONG[f"mat_{ten}"] = ((s * .145, -.53, .855), (s * .145, -.53, .96), "dau")
arm = bpy.data.armatures.new("Xuong nghe con")
rig = bpy.data.objects.new("Bo xuong", arm)
scene.collection.objects.link(rig)
bpy.ops.object.select_all(action="DESELECT")
rig.select_set(True)
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode="EDIT")
for ten, (a, b, cha) in XUONG.items():
    e = arm.edit_bones.new(ten)
    e.head, e.tail = a, b
    if cha:
        e.parent = arm.edit_bones[cha]
bpy.ops.object.mode_set(mode="OBJECT")
rig.show_in_front = True
nghe.parent = rig
nghe.modifiers.new("Bo xuong", "ARMATURE").object = rig

# ===== DIỄN HOẠT =====
# Mỗi động tác là một hàm theo t (0 đến 1). Góc tính theo trục thế giới: x gật, y nghiêng, z xoay.
sin, tau = math.sin, 2 * math.pi
NGHI = {b.name: b.matrix_local.to_3x3() for b in arm.bones}


class Dang:
    def __init__(self):
        self.x, self.d, self.g = {}, {}, {}

    def xoay(self, b, x=0, y=0, z=0):
        self.x[b] = (x, y, z)

    def doi(self, b, x=0, y=0, z=0):
        self.d[b] = Vector((x, y, z))

    def gian(self, b, ngang, cao):  # bẹp hoặc giãn, giữ nguyên thể tích cho mềm
        self.g[b] = (ngang, cao)


def dung_tho(t):
    p, h = Dang(), sin(tau * t)
    p.gian("nguc", 1 + .025 * h, 1 + .02 * h)
    p.xoay("dau", .045 * sin(tau * t - .7), .05 * sin(tau * t), .06 * sin(tau * t))
    for i, b in enumerate(("duoi_1", "duoi_2", "duoi_3")):
        p.xoay(b, .05 * h, 0, .24 * sin(2 * tau * t - i * .7))
    for s, n in ((1, "T"), (-1, "P")):
        p.xoay(f"tai_{n}", 0, s * .13 * sin(tau * t - 1.1), 0)
        nham = max(0, 1 - abs(t - .62) / .035)  # chớp mắt
        p.gian(f"mat_{n}", 1, 1 - .92 * nham)
    return p


def chay(t):
    p, h = Dang(), sin(tau * t)
    p.doi("goc", z=.07 * max(0, h))
    p.xoay("hong", .13 * sin(tau * t + .5))
    p.xoay("nguc", -.16 * sin(tau * t + .5))
    p.xoay("dau", .12 * sin(tau * t + .2) + .05)
    for n, le in (("T", 0), ("P", .5)):
        p.xoay(f"chan_truoc_{n}", .85 * sin(tau * t + le))
        p.xoay(f"chan_sau_{n}", .85 * sin(tau * t + math.pi + le))
    for i, b in enumerate(("duoi_1", "duoi_2", "duoi_3")):
        p.xoay(b, .30 * sin(tau * t - .8 - i * .6))
    for s, n in ((1, "T"), (-1, "P")):
        p.xoay(f"tai_{n}", 0, -s * (.35 + .40 * sin(tau * t - 1.2)), 0)
    return p


def muot(a, b, t):
    t = min(1, max(0, (t - a) / (b - a)))
    return t * t * (3 - 2 * t)


def an_mung(t):
    """Nhún lấy đà, nhảy xoay một vòng, đáp đất bẹp mình rồi lắc đuôi."""
    p = Dang()
    da = muot(0, .16, t) - muot(.16, .24, t)
    bay = min(1, max(0, (t - .22) / .33))
    cao = 4 * bay * (1 - bay)
    dap = muot(.54, .58, t) - muot(.58, .74, t)
    vui = muot(.70, .78, t) - muot(.92, 1, t)
    p.doi("goc", z=.45 * cao)
    p.gian("goc", 1 + .12 * da + .16 * dap - .07 * cao, 1 - .20 * da - .24 * dap + .10 * cao)
    p.xoay("goc", 0, 0, tau * muot(.24, .54, t))
    p.xoay("dau", -.30 * cao + .22 * da + .20 * dap, .16 * vui * sin(tau * t * 8))
    for n in "TP":
        p.xoay(f"chan_truoc_{n}", -.95 * cao)
        p.xoay(f"chan_sau_{n}", .85 * cao)
    for i, b in enumerate(("duoi_1", "duoi_2", "duoi_3")):
        tre = 4 * max(0, bay - .12 * (i + 1)) * (1 - bay)
        p.xoay(b, .40 * tre - .15 * dap, 0, .42 * vui * sin(tau * t * 8 - i * .8))
    for s, n in ((1, "T"), (-1, "P")):
        p.xoay(f"tai_{n}", 0, -s * (1.0 * cao * (1 if bay > .5 else .3) - .35 * dap), 0)
        p.gian(f"mat_{n}", 1, 1 - .85 * vui)  # híp mắt cười
    return p


def ghi(ten, ham, so_khung, buoc=1):
    act = bpy.data.actions.new(ten)
    act.use_fake_user = True
    rig.animation_data_create()
    rig.animation_data.action = act
    for f in range(0, so_khung + 1, buoc):
        p = ham(f / so_khung)
        for pb in rig.pose.bones:
            r = NGHI[pb.name]
            pb.rotation_mode = "QUATERNION"
            x, y, z = p.x.get(pb.name, (0, 0, 0))
            q = Matrix.Rotation(z, 3, "Z") @ Matrix.Rotation(y, 3, "Y") @ Matrix.Rotation(x, 3, "X")
            truoc = pb.rotation_quaternion.copy()
            pb.rotation_quaternion = (r.inverted() @ q @ r).to_quaternion()
            if f and truoc.dot(pb.rotation_quaternion) < 0:
                pb.rotation_quaternion.negate()
            pb.location = r.inverted() @ p.d.get(pb.name, Vector())
            ng, ca = p.g.get(pb.name, (1, 1))
            pb.scale = (ng, ca, ng)
            for kenh in ("location", "rotation_quaternion", "scale"):
                pb.keyframe_insert(kenh, frame=f + 1)
    return act


ds = [ghi("Dung tho", dung_tho, 72, 2), ghi("Chay", chay, 14), ghi("An mung", an_mung, 54)]
rig.animation_data.action = ds[0]
scene.frame_start, scene.frame_end = 1, 72
scene.frame_set(1)

# ===== ĐÈN VÀ MÁY QUAY để xem ngay trong Blender =====
den = bpy.data.objects.new("Den", bpy.data.lights.new("Den", "SUN"))
den.data.energy, den.rotation_euler = 3, (.8, .2, -.5)
scene.collection.objects.link(den)
mq = bpy.data.objects.new("May quay", bpy.data.cameras.new("May quay"))
mq.location = (1.7, -2.7, 1.35)
mq.rotation_euler = (Vector((0, 0, .55)) - mq.location).to_track_quat("-Z", "Y").to_euler()
scene.collection.objects.link(mq)
scene.camera = mq

# ===== LƯU VÀ XUẤT =====
BLEND, DICH = GOC / "file-blender" / LOAI, GOC / "mo-hinh" / LOAI
os.makedirs(BLEND, exist_ok=True)
os.makedirs(DICH, exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=str(BLEND / "nghe-con.blend"))
bpy.ops.object.select_all(action="DESELECT")
rig.select_set(True)
nghe.select_set(True)
tam = DICH / "_dang-xuat.glb"
bpy.ops.export_scene.gltf(filepath=str(tam), export_format="GLB", use_selection=True, export_animations=True, export_animation_mode="ACTIONS")
os.replace(tam, DICH / "nghe-con.glb")
print("XONG:", DICH / "nghe-con.glb", "| so tam giac:", sum(len(p.vertices) - 2 for p in me.polygons))
