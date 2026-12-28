"""Đồ nghề dựng bộ phương tiện Việt Nam: bảng màu, nhuộm sọc, kẻ chữ lên vỏ xe, nướng bóng khe, xuất bản đủ và bản nhẹ.

Hình khối dùng chung với bộ thương hiệu (lam-dep/khoi_mem.py, van_tai.py, o_to.py, hai_banh.py).
Trục như Blender: mũi xe nhìn về -y, z lên trên, đơn vị mét. Hông trái của xe là +x.
"""
import math
import os
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

DAY = Path(__file__).resolve().parent
sys.path[:0] = [str(DAY.parent), str(DAY.parent / "lam-dep"), str(DAY.parent / "lang-mua-hoi")]
import kho  # noqa: E402
import nuong as nu  # noqa: E402
from khoi_mem import (Gom, buoc, cat, cau, chuan, cong, da_giac, doi_xung, ep, giam, giao, hop, hop_bo, hop_lai, huong, luoi, me_vien, nghieng, ong, que, tien, tru, vien)  # noqa: E402,F401
from nuong import VL  # noqa: E402

NHANH = bool(os.environ.get("NHANH"))  # nướng ảnh nhỏ, ít tia, để xem thử

# vật liệu nướng bóng khe và bụi: (màu, độ nhám, kim loại)
MAU = {
    "nhua": ("#1d1e20", .62, 0), "den-bong": ("#0b0c0e", .12, 0), "trong": ("#1b1a1a", .75, 0), "trong-sang": ("#8d8c86", .7, 0), "ghe": ("#a98662", .62, 0), "ghe-xanh": ("#2f4f78", .7, 0),
    "ghe-xam": ("#4a4d52", .75, 0), "long-den": ("#1a1c20", .30, .6), "bac": ("#b9bcc0", .24, 1), "chrome": ("#e3e5e8", .10, 1), "mam": ("#a4a8ae", .27, 1), "lop": ("#1c1c1d", .86, 0),
    "sat": ("#33353a", .5, .7), "thep": ("#8b9095", .42, .9), "nhom": ("#c3c7ca", .35, .85), "dong": ("#b9853c", .28, .95), "gi": ("#6b4a35", .85, .2),
    "go": ("#8a5a34", .6, 0), "go-sang": ("#b98a58", .65, 0), "go-sam": ("#5a3a26", .65, 0), "tre": ("#b59a5c", .7, 0), "bia": ("#b98a58", .85, 0), "da": ("#5b3a26", .5, 0), "da-do": ("#7e2a22", .45, 0),
    "vai": ("#2b2a2b", .9, 0), "vai-xanh": ("#2d5c86", .9, 0), "vai-reu": ("#4d5a3c", .92, 0), "vai-do": ("#a32a22", .9, 0), "vai-kem": ("#d9ccad", .9, 0), "vai-cam": ("#d9641e", .85, 0), "day": ("#b7a27a", .9, 0),
    "trang": ("#f1efe9", .5, 0), "cao-su": ("#232425", .85, 0), "dat": ("#7a5a3c", .95, 0), "cat": ("#c4a877", .95, 0), "la": ("#4d7a35", .7, 0),
}
SON = {  # sơn bóng có lớp phủ
    "son-trang": "#eef0ee", "son-nga": "#e9e0c8", "son-do": "#b3150f", "son-xanh": "#0f4a9c", "son-xanh-dam": "#12305c", "son-xanh-la": "#1f7a46", "son-reu": "#4c5a34", "son-vang": "#e9b01a", "son-cam": "#dd5a12",
    "son-xanh-ngoc": "#1d8a8a", "son-xanh-nhat": "#6fa9cf", "son-den": "#17181b", "son-xam": "#8b9094", "son-nau": "#6d3a22", "son-hong": "#c94f7c", "son-tim": "#54357e", "son-day": "#6d231c",
}
MAU |= {k: (v, .36, .12) for k, v in SON.items()}
CHU = {"chu-trang": "#f6f6f2", "chu-do": "#c01812", "chu-xanh": "#0f4a9c", "chu-den": "#16171a", "chu-vang": "#eab41c", "chu-xanh-la": "#1c7a43"}  # chữ, tem phẳng: không nướng
ANH = {f.stem: f for f in (DAY / "anh").glob("*.png")}  # biển số, bảng tuyến
KINH = {"kinh": ("#0a0e10", .03, .42), "kinh-trong": ("#9fb4b8", .03, .20), "kinh-den": ("#dfe6ea", .03, .14), "kinh-xanh": ("#1d4a5c", .03, .5)}
DEN = {"den-do": ("#7a0a0c", .08, .78, None, 0), "den-vang": ("#ff9a1f", .1, .85, None, 0), "den-trang": ("#ffffff", .3, 1, (1, .97, .92), 2.6), "den-hau": ("#ff2a1a", .3, 1, (1, .06, .03), 2.2),
       "den-xanh": ("#0b39d8", .1, 1, (.03, .16, 1), 1.5), "den-quay-do": ("#d8120c", .1, 1, (1, .03, .02), 1.3), "den-cam": ("#ff8a12", .15, 1, (1, .36, .03), 1.4), "den-am": ("#ffd9a0", .3, 1, (1, .72, .40), 1.6), "den-luc": ("#17a24a", .15, 1, (.03, .8, .2), 1.4)}
RIENG = (*KINH, *DEN, *CHU, *ANH, "guong", "nuoc")
CO_LOP = {"nen": "son-trang", "chinh": "son-do", "nhan": "sat"}  # tên màu của bộ thương hiệu


def doi_ten(g, **k):
    """Đổi vật liệu của các mảnh lấy từ bộ thương hiệu: doi_ten(g, son_nen="son-trang")."""
    k = {a.replace("_", "-"): b for a, b in k.items()}
    moi, so = [], []
    for v in g.vl:
        t = k.get(v, v)
        if t not in moi:
            moi.append(t)
        so.append(moi.index(t))
    g.vl, g.M = moi, [so[i] for i in g.M]
    return g


def bo_vl(g, *ten):
    """Bỏ các mảnh mang vật liệu cho trước (logo hãng...)."""
    q = Gom()
    n = dau = 0
    for P, T, N, uv, C in zip(g.P, g.T, g.N, g.uv, g.C):
        if g.vl[g.M[dau]] not in ten:
            q.them(g.vl[g.M[dau]], P, T - n, N, uv, C)
        n, dau = n + len(P), dau + len(T)
    return q


def nhuom(g, ham, moi, vl=("son-trang",)):
    """Cắt phần lưới của vật liệu `vl` nằm trong vùng `ham` thành màu `moi`: sọc sơn sắc nét, đúng theo vỏ cong.

    ham: một hàm hoặc danh sách hàm (x, y, z, nx, ny, nz), âm là bên trong; danh sách thì lấy phần chung. Sọc mảnh phải tách
    thành hai hàm (mép trên, mép dưới), vì mỗi hàm được cắt thẳng qua từng tam giác."""
    ham = ham if isinstance(ham, (list, tuple)) else [ham]
    q = Gom()
    n = dau = 0
    for P, T, N, uv, C in zip(g.P, g.T, g.N, g.uv, g.C):
        v = g.vl[g.M[dau]]
        t = T - n
        n, dau = n + len(P), dau + len(T)
        A = np.hstack([P, N])
        if v not in vl or not len(T) or any(h(*A.T).min() >= 0 for h in ham):
            q.them(v, P, t, N, uv, C)
            continue
        for h in ham:
            s = h(*A.T)
            B, k = cat(A, t, -s)
            if len(k):
                q.them(v, B[:, :3], k, chuan(B[:, 3:]))
            if not (s < 0).any():
                t = t[:0]
                break
            A, t = cat(A, t, s)
            if not len(t):
                break
        if len(t):
            q.them(moi, A[:, :3], t, chuan(A[:, 3:]))
    g.P, g.T, g.N, g.M, g.vl, g.n, g.uv, g.C = q.P, q.T, q.N, q.M, q.vl, q.n, q.uv, q.C
    return g


def dai(duoi, tren, y0=-99, y1=99, nx=0.0):
    """Dải sơn dọc hông, giữa hai đường cao độ duoi(y), tren(y) (số hoặc hàm), từ y0 tới y1."""
    f = lambda k: k if callable(k) else (lambda y: k)
    ra = [lambda x, y, z, *_: f(duoi)(y) - z, lambda x, y, z, *_: z - f(tren)(y), lambda x, y, z, *_: y0 - y, lambda x, y, z, *_: y - y1]
    return ra + ([lambda x, y, z, a, *_: nx - np.abs(a)] if nx else [])


HUONG = {"truoc": ((0, 1, 0), (1, 0, 0)), "sau": ((0, -1, 0), (-1, 0, 0)), "trai": ((-1, 0, 0), (0, 1, 0)), "phai": ((1, 0, 0), (0, -1, 0)), "tren": ((0, 0, -1), (1, 0, 0))}


class Dan:
    """Dán chữ, tem lên vỏ xe đã dựng. Mặt dán được làm trơn nên chữ không lún xuống khe cửa."""

    def __init__(self, g, bo=("kinh-den", "chrome", "bac")):
        self.g = g
        T, dau = [], 0
        for t in g.T:
            if g.vl[g.M[dau]] not in bo:
                T.append(t)
            dau += len(t)
        self.V = np.vstack(g.P)
        self.cay = BVHTree.FromPolygons(self.V.tolist(), np.vstack(T).tolist())

    def cham(self, A, h):
        h = Vector(h)
        r = [self.cay.ray_cast(Vector(a), h) for a in A]
        return np.array([x[3] if x[3] is not None else np.nan for x in r])

    def mat(self, tam, rong, cao, phia, bac=2):
        """Mặt cong bậc hai khớp với vỏ quanh vùng dán. Trả về hàm (u, w) -> (điểm, pháp tuyến); u ngang, w dọc, mét, gốc ở tâm."""
        h, u = (np.array(x, float) for x in HUONG[phia])
        w = np.array([0, 1., 0]) if phia == "tren" else np.array([0, 0, 1.])
        goc = tam[0] * np.abs(u) + tam[1] * np.abs(w) - h * 30
        a, b = np.meshgrid(np.linspace(-.5, .5, 13) * rong, np.linspace(-.5, .5, 7) * cao)
        a, b = a.ravel(), b.ravel()
        d = self.cham(goc + a[:, None] * u + b[:, None] * w, h)
        M = lambda a, b: np.stack([np.ones_like(a), a, b, a * a, b * b, a * b][:6 if bac == 2 else 3], 1)
        ok = ~np.isnan(d)
        assert ok.sum() > 8, f"không có vỏ ở {tam} {phia}"
        for _ in range(5):
            k = np.linalg.lstsq(M(a[ok], b[ok]), d[ok], rcond=None)[0]
            sai = d - M(a, b) @ k
            moi = np.nan_to_num(np.abs(sai), nan=9) < max(.004, 1.5 * np.median(np.abs(sai[ok])))
            if moi.sum() < 8:
                break
            ok = moi

        def f(a, b, day):
            a, b = np.asarray(a, float), np.asarray(b, float)
            t = M(a, b) @ k
            t = np.fmin(t, np.where(np.abs(np.nan_to_num(r := self.cham(goc + a[:, None] * u + b[:, None] * w, h), nan=99) - t) < .03, r, t))  # chỗ vỏ gồ hơn mặt trơn thì theo vỏ
            P = goc + a[:, None] * u + b[:, None] * w + (t - day)[:, None] * h
            q = np.r_[k, np.zeros(6 - len(k))]
            N = -h + (q[1] + 2 * q[3] * a + q[5] * b)[:, None] * u + (q[2] + 2 * q[4] * b + q[5] * a)[:, None] * w
            return P, chuan(N)
        return f

    def hinh(self, vl, uv, T, tam, phia, day=.003, anh=None):
        """Dán lưới phẳng uv (mét, gốc ở tâm) lên vỏ."""
        uv = np.asarray(uv, float)
        r = np.abs(uv).max(0) * 2 + .02
        P, N = self.mat(tam, *r, phia)(uv[:, 0], uv[:, 1], day)
        T = np.asarray(T)
        a, b, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]
        T = np.where((np.cross(b - a, c - a) * N[T[:, 0]]).sum(1)[:, None] < 0, T[:, ::-1], T)
        self.g.them(vl, P, T, N, anh)

    def chu(self, vl, s, tam, cao, phia, rong=None, day=.003, dam=.0, nghieng_=0):
        uv, T = luoi_chu(s, cao, rong, dam)
        if nghieng_:
            a = math.radians(nghieng_)
            uv = uv @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
        self.hinh(vl, uv, T, tam, phia, day)

    def da_giac(self, vl, dg, tam, phia, day=.003):
        from mathutils.geometry import delaunay_2d_cdt
        dg = np.asarray(dg, float)
        V, _, F, *_ = delaunay_2d_cdt([Vector(p) for p in dg], [], [list(range(len(dg)))], 1, 1e-6, True)
        self.hinh(vl, [v[:] for v in V], [f for f in F], tam, phia, day)

    def anh(self, vl, tam, rong, cao, phia, day=.003, n=10):
        u, w = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, 4), indexing="ij")
        q = np.c_[u.ravel(), w.ravel()]
        T = np.array([t for i in range(n) for j in range(3) for b in [i * 4 + j] for t in ([b, b + 4, b + 5], [b, b + 5, b + 1])])
        self.hinh(vl, (q - .5) * [rong, cao], T, tam, phia, day, q)


def luoi_chu(s, cao, rong=None, dam=0.0):
    """Chữ thật thành lưới phẳng căn giữa; cao là chiều cao chữ hoa."""
    cv = bpy.data.curves.new("chu", "FONT")
    cv.body, cv.resolution_u, cv.align_x, cv.offset = s, 2, "CENTER", dam
    f = DAY / "phong-chu.otf"
    if f.exists():
        cv.font = bpy.data.fonts.load(str(f), check_existing=True)
    o = bpy.data.objects.new("chu", cv)
    me = o.to_mesh()
    me.calc_loop_triangles()
    V, T = np.array([v.co[:2] for v in me.vertices]), np.array([t.vertices[:] for t in me.loop_triangles])
    o.to_mesh_clear()
    bpy.data.objects.remove(o)
    bpy.data.curves.remove(cv)
    k = cao / .73
    V = V * k
    V[:, 0] -= (V[:, 0].max() + V[:, 0].min()) / 2
    V[:, 1] -= cao / 2
    if rong:
        V[:, 0] *= min(1, rong / np.ptp(V[:, 0]))
    return V, T


def tam_chu(g, vl, s, tam, cao, phia, rong=None):
    """Chữ trên mặt phẳng, tâm đặt đúng tại `tam` (x, y, z)."""
    uv, T = luoi_chu(s, cao, rong)
    h, u = (np.array(x, float) for x in HUONG[phia])
    w = np.array([0, 1., 0]) if phia == "tren" else np.array([0, 0, 1.])
    P = np.asarray(tam, float) + uv[:, :1] * u + uv[:, 1:] * w
    a, b, c = P[T[0]]
    g.them(vl, P, T if np.cross(b - a, c - a) @ h < 0 else T[:, ::-1], np.tile(-h, (len(P), 1)))


def den_uu_tien(g, y, z, rong=1.15, sau=.26, cao=.115, mau=("den-xanh", "den-quay-do")):
    """Dàn đèn ưu tiên trên nóc: chụp hai màu, giữa có loa."""
    g.them("nhua", *hop_bo(0, y, z, rong, sau * .9, .035, .012))
    for s in (1, -1):
        g.them("nhua", *hop_bo(s * rong * .36, y, z - .055, .07, sau * .55, .06, .01))
        for i in range(2):
            g.them(mau[0 if s > 0 else 1], *hop_bo(s * rong * (.17 + .205 * i + .015), y, z + .034, rong * .195, sau, cao, .03))
        g.them("chrome", *hop_bo(s * rong * .287, y, z + .034, .012, sau * .96, cao * .96, .004))
    g.them("nhua", *hop_bo(0, y, z + .034, rong * .13, sau * .92, cao * .9, .02))
    for i in range(4):
        g.them("sat", *hop_bo(0, y - sau * .455, z + .05 + i * .02, rong * .11, .012, .008, .002))


def xoay_z(P, N, do, tam=(0, 0, 0)):
    return nghieng(np.asarray(P, float), np.asarray(N, float), do, "z", tam)


def them_xoay(g, vl, q, do, truc="x", tam=(0, 0, 0), dich=(0, 0, 0)):
    """Thêm mảnh (P, T, N) sau khi xoay quanh một trục rồi dời."""
    P, T, N = q
    P, N = nghieng(np.asarray(P, float), np.asarray(N, float), do, truc, tam)
    g.them(vl, P + np.asarray(dich), T, N)


def tam_day(g, vl, dg, x0, x1, truc="x"):
    """Tấm phẳng dày: đa giác kéo từ x0 tới x1. truc x: đa giác viết (y, z); y: (x, z); z: (x, y)."""
    from mathutils.geometry import delaunay_2d_cdt
    dg = np.asarray(dg, float)
    if np.sum(dg[:, 0] * np.roll(dg[:, 1], -1) - np.roll(dg[:, 0], -1) * dg[:, 1]) < 0:
        dg = dg[::-1]
    V, _, F, *_ = delaunay_2d_cdt([Vector(p) for p in dg], [], [list(range(len(dg)))], 1, 1e-6, True)
    V, F = np.array([v[:] for v in V]), np.array([f[:] for f in F])
    i, (a, b) = {"x": (0, (1, 2)), "y": (1, (0, 2)), "z": (2, (0, 1))}[truc]

    def dat(Q, t):
        P = np.zeros((len(Q), 3))
        P[:, a], P[:, b], P[:, i] = Q[:, 0], Q[:, 1], t
        return P
    for t, s in ((x0, -np.sign(x1 - x0)), (x1, np.sign(x1 - x0))):
        n = np.zeros(3)
        n[i] = s
        P = dat(V, t)
        A, B, C = P[F[0]]
        g.them(vl, P, F if np.cross(B - A, C - A) @ n > 0 else F[:, ::-1], np.tile(n, (len(P), 1)))
    E = np.roll(dg, -1, 0) - dg
    m = np.c_[E[:, 1], -E[:, 0]]
    m /= np.linalg.norm(m, axis=1, keepdims=True) + 1e-12
    for p, q, n2 in zip(dg, np.roll(dg, -1, 0), m):
        P = np.vstack([dat(np.array([p, q]), x0), dat(np.array([q, p]), x1)])
        n = dat(n2[None], 0)[0]
        T = np.array([[0, 1, 2], [0, 2, 3]])
        g.them(vl, P, T if np.cross(P[1] - P[0], P[2] - P[0]) @ n > 0 else T[:, ::-1], np.tile(n, (4, 1)))


# ----- nướng và vật liệu -----
def hoan_thien(ten, ham, co=2048, tia=6, bui=1.0, dat=True):
    """ham(bảng vật liệu tạm) trả về [thân, bánh...]. Nướng bóng khe và bụi rồi gắn vật liệu thật. dat=False: tàu thuyền, máy bay không có đất bên dưới."""
    tam = {k: bpy.data.materials.new(k) for k in (*MAU, *RIENG)}
    vat = ham(tam)
    rieng = list({o.data: o for o in reversed(vat)}.values())[::-1]
    nu.trai(rieng, "Nen", RIENG, .0014)
    co, tia = (co // 2, 2) if NHANH else (co, tia)
    z0 = min((o.matrix_world @ v.co).z for o in rieng for v in o.data.vertices)

    def bong(t):
        def f(n, l):
            ao = n.new("ShaderNodeAmbientOcclusion")
            ao.samples, ao.inputs["Distance"].default_value = 16, .45
            v, g, m, nh = n.new("ShaderNodeNewGeometry"), n.new("ShaderNodeSeparateXYZ"), n.new("ShaderNodeMapRange"), n.new("ShaderNodeTexNoise")
            l.new(v.outputs["Position"], g.inputs[0]), l.new(g.outputs[2], m.inputs[0])
            for i, x in zip((1, 2, 3, 4), (z0 + .12, z0 + .85, 1, 0)):
                m.inputs[i].default_value = x
            l.new(v.outputs["Position"], nh.inputs["Vector"])
            nh.inputs["Scale"].default_value, nh.inputs["Detail"].default_value = 7, 6
            k, c = n.new("ShaderNodeMath"), n.new("ShaderNodeCombineColor")
            k.operation = "MULTIPLY"
            l.new(m.outputs[0], k.inputs[0]), l.new(nh.outputs[0], k.inputs[1])
            l.new(ao.outputs["AO"], c.inputs[0]), l.new(k.outputs[0], c.inputs[1])
            c.inputs[2].default_value = MAU[t][1] + 10 * round(MAU[t][2] * 10)
            return c.outputs[0]
        return nu.nut_tam(t, f)
    a = nu.nuong(rieng, "Nen", RIENG, bong, co, tia, dat=dat)
    khe = nu.khu_hat(a[..., 0])
    d = np.clip((a[..., 1] - .28) * 1.6, 0, 1) ** 1.4
    d = np.clip(d * .55 * bui + np.clip(.55 - khe, 0, 1) * .5, 0, .8)
    kim, nham = np.floor(a[..., 2] / 10 + 1e-4) / 10, a[..., 2] % 10
    nham = nham + (.88 - nham) * d * .8
    orm = nu.thanh_anh("bong-khe", np.dstack([khe ** 1.15, nham, kim * (1 - .7 * d)]), chat=86)
    do = (1 - d[..., None] * (1 - np.array([.70, .62, .53]))) * (.62 + .38 * np.clip(khe * 1.5, 0, 1))[..., None]
    im = nu.thanh_anh("bui", np.clip(do, 0, 1) ** (1 / 2.2), True, 80)
    for o in rieng:
        U, V = o.data.uv_layers["Anh"], o.data.uv_layers["Nen"]
        tv = [m.name.split(".")[0] in RIENG for m in o.data.materials]
        n = len(o.data.loops)
        u, v, mi, dai = np.empty(n * 2, "f4"), np.empty(n * 2, "f4"), np.empty(len(o.data.polygons), "i4"), np.empty(len(o.data.polygons), "i4")
        U.data.foreach_get("uv", u), V.data.foreach_get("uv", v)
        o.data.polygons.foreach_get("material_index", mi), o.data.polygons.foreach_get("loop_total", dai)
        r = np.repeat(np.array(tv)[mi], dai)[:, None]
        U.data.foreach_set("uv", np.where(r, u.reshape(-1, 2), v.reshape(-1, 2)).ravel())
        o.data.uv_layers.remove(o.data.uv_layers["Nen"])
        o.data.uv_layers.active = o.data.uv_layers["Anh"]
    dung = {m.name.split(".")[0] for o in rieng for m in o.data.materials}
    vl = {}
    for k in dung:
        if k in MAU:
            v = vl[k] = VL(k, MAU[k][0], 1, MAU[k][2])
            v.nhan_mau(v.anh(im).outputs[0], v.mau)
            t = v.nut("SeparateColor")
            v.l.new(v.anh(orm, mau=False).outputs[0], t.inputs[0])
            v.l.new(t.outputs[1], v.p.inputs["Roughness"]), v.l.new(t.outputs[2], v.p.inputs["Metallic"])
            v.bong_khe(t.outputs[0])
            if k in SON:
                v.p.inputs["Coat Weight"].default_value, v.p.inputs["Coat Roughness"].default_value = 1, .03
            v.v.use_backface_culling = not (k == "trong" or k.startswith("vai"))
        elif k in KINH:
            c, nh, duc = KINH[k]
            v = vl[k] = VL(k, c, nh, 0, duc)
            v.v.use_backface_culling = k != "kinh-trong"
        elif k in DEN:
            c, nh, duc, s, manh = DEN[k]
            v = vl[k] = VL(k, c, nh, 0, duc)
            if s:
                v.sang(s, manh)
        elif k in CHU:
            vl[k] = VL(k, CHU[k], .42)
        elif k in ANH:
            v = vl[k] = VL(k, nham=.5)
            v.nhan_mau(v.anh(bpy.data.images.load(str(ANH[k]), check_existing=True)).outputs[0])
        else:
            vl[k] = VL(k, *(("#dfe4e8", .02, 1) if k == "guong" else ("#3c6b72", .05, 0, .6)))
    for o in rieng:
        for i, m in enumerate(o.data.materials):
            o.data.materials[i] = vl[m.name.split(".")[0]].v
    for m in tam.values():
        bpy.data.materials.remove(m)
    for k, v in vl.items():
        v.v.name = k
    vat[0].name = vat[0].data.name = ten
    return vat


# ----- bản nhẹ -----
def ban_nhe(p, han=4500, truc=None, o_mau=None, bo=(), bo_vat=()):
    """Rút mô hình vừa xuất thành bản màu đỉnh trong mo-hinh-xa/. truc: (x, z trước, z sau, y) trục bánh trong game; có thì bỏ bánh khỏi mẫu vì game tự gắn.

    o_mau: tên vật liệu sơn mà game được tô màu khác. bo_vat: đầu tên các vật con game tự gắn (cánh quạt)."""
    import bmesh
    import chat
    import thu_vien as tv
    import xe_hang
    ten = p.rsplit("/", 1)[-1]
    tv.don_canh()
    bpy.ops.import_scene.gltf(filepath=str(kho.MO_HINH / f"{p}.glb"))
    bpy.context.view_layer.update()
    vat = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    banh = [o for o in vat if o.name.startswith("banh-")]
    V, F, O, C, M, so_vl, k = [], [], [], [], [], {}, 0
    for o in vat:
        if truc and o in banh or o.name.startswith(tuple(bo_vat)):
            continue
        me = o.data
        c = xe_hang.mau_goc(me)
        P = np.array([o.matrix_world @ v.co for v in me.vertices])
        vl = [m.name.split(".")[0] for m in me.materials]
        for q in me.polygons:
            t = vl[q.material_index]
            if t in bo or t in ("trong", "long-den"):
                continue
            F.append([i + k for i in q.vertices])
            g = "den" if t in DEN else "mau" if t == o_mau else "goc"
            O.append(g)
            M.append(so_vl.setdefault(t, len(so_vl)))
            c_ = c[list(q.loop_indices)]
            C.append(c_ / np.maximum(nu.tuyen_tinh(MAU[t][0]), .02) if g == "mau" else c_)
        V.append(P)
        k += len(P)
    V = np.concatenate(V)
    if truc:
        T = np.array([tuple(o.matrix_world.translation) for o in banh])
        x, zt, zs, y = truc
        yt, ys = T[:, 1].min(), T[:, 1].max()
        V[:, 1] = -zt + (V[:, 1] - yt) / (ys - yt) * (zt - zs)
        V[:, 2] += y - T[:, 2].mean()
    me = bpy.data.meshes.new(ten)
    me.from_pydata(V.tolist(), [], F)
    ds = sorted(set(O), key=lambda s: (s != "goc", s))
    for s in ds:
        me.materials.append(tv.vat_lieu(s))
    me.polygons.foreach_set("material_index", [ds.index(s) for s in O])
    C = np.concatenate(C)
    a = me.color_attributes.new("Mau", "FLOAT_COLOR", "CORNER")
    a.data.foreach_set("color", np.c_[np.clip(C, 0, 1), np.ones(len(C))].astype("f4").ravel())
    me.color_attributes.active_color_name = "Mau"
    o = bpy.data.objects.new(ten, me)
    bpy.context.scene.collection.objects.link(o)
    b = bmesh.new()
    b.from_mesh(me)
    # chỉ hàn đỉnh trong cùng một màu, nhờ đó mép sọc sơn là mép lưới và lệnh rút không làm nham nhở
    lop = b.faces.layers.int.new("vl")
    b.faces.ensure_lookup_table()
    for f, m in zip(b.faces, M):
        f[lop] = m
    b.verts.index_update()
    for m in sorted(set(M)):
        bmesh.ops.remove_doubles(b, verts=list({v for f in b.faces if f[lop] == m for v in f.verts}), dist=.002)
    # bỏ các mảnh rời bé xíu trước khi rút, để số tam giác dành cho hình lớn
    dai = max(np.ptp(V, axis=0))
    tham, nho = set(), []
    for v in b.verts:
        if v in tham:
            continue
        cum, cho = [], [v]
        tham.add(v)
        while cho:
            q = cho.pop()
            cum.append(q)
            for e in q.link_edges:
                w = e.other_vert(q)
                if w not in tham:
                    tham.add(w)
                    cho.append(w)
        X = np.array([q.co for q in cum])
        kt = np.sort(np.ptp(X, axis=0))
        if kt[2] < dai * .018 or kt[1] < dai * .0022:
            nho += cum
    bmesh.ops.delete(b, geom=nho, context="VERTS")
    b.to_mesh(me)
    b.free()
    tg = sum(len(q.vertices) - 2 for q in me.polygons)
    if tg > han:
        m = o.modifiers.new("a", "DECIMATE")
        m.ratio, m.use_collapse_triangulate = han / tg, True
        me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.set_sharp_from_angle(angle=math.radians(42))
    mau = {"mau": MAU[o_mau][0]} if o_mau else {}
    kho.ghi_file(kho.XA / f"{p}.glb", chat.ghi_glb(ten, tv._manh_glb(me, True), len(p.split("/")), mau, xa=True))
    return sum(len(q.vertices) - 2 for q in me.polygons)


# ----- ảnh xem thử -----
def chup(f, vat, goc=(-38, 14), co=(900, 620), tia=20, xa=1.0, tam=None, nen=(.62, .72, .80), ong_kinh=60):
    """Chụp cảnh đang mở bằng Cycles để xem thử."""
    s = bpy.context.scene
    P = np.array([o.matrix_world @ Vector(c) for o in vat for c in o.bound_box])
    lo, hi = P.min(0), P.max(0)
    c = (lo + hi) / 2 if tam is None else np.array(tam)
    r = np.linalg.norm(hi - lo) / 2
    a, e = np.radians(goc)
    h = np.array([math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)])
    cam = bpy.data.objects.new("may", bpy.data.cameras.new("may"))
    cam.data.lens, cam.data.clip_end = ong_kinh, 1000
    s.collection.objects.link(cam)
    cam.location = c + h * r * xa * ong_kinh / 36 * 2.0
    cam.rotation_euler = Vector(-h).to_track_quat("-Z", "Y").to_euler()
    s.camera = cam
    w = s.world or bpy.data.worlds.new("w")
    s.world, w.use_nodes = w, True
    n, l = w.node_tree.nodes, w.node_tree.links
    n.clear()
    b, ra, gr, tc, sp = n.new("ShaderNodeBackground"), n.new("ShaderNodeOutputWorld"), n.new("ShaderNodeValToRGB"), n.new("ShaderNodeTexCoord"), n.new("ShaderNodeSeparateXYZ")
    l.new(tc.outputs["Generated"], sp.inputs[0]), l.new(sp.outputs[2], gr.inputs[0]), l.new(gr.outputs[0], b.inputs[0]), l.new(b.outputs[0], ra.inputs[0])
    gr.color_ramp.elements[0].position, gr.color_ramp.elements[0].color = .0, (.85, .88, .90, 1)
    gr.color_ramp.elements[1].position, gr.color_ramp.elements[1].color = .55, (*nen, 1)
    b.inputs[1].default_value = .85
    den = bpy.data.objects.new("nang", bpy.data.lights.new("nang", "SUN"))
    den.data.energy, den.data.angle, den.rotation_euler = 3.4, .05, (math.radians(48), 0, math.radians(-28))
    s.collection.objects.link(den)
    bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, lo[2] - .002))
    dat = bpy.context.object
    m = bpy.data.materials.new("dat-xem")
    m.use_nodes = True
    next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (.22, .23, .24, 1)
    dat.data.materials.append(m)
    x = s.render
    x.engine, s.cycles.device, s.cycles.samples, s.cycles.use_denoising = "CYCLES", "CPU", tia, True
    s.cycles.max_bounces, s.cycles.transparent_max_bounces = 5, 12
    x.resolution_x, x.resolution_y, x.resolution_percentage, x.filepath = *co, 100, str(f)
    x.image_settings.file_format, s.view_settings.view_transform = "JPEG", "AgX"
    s.view_settings.look = "AgX - Medium High Contrast"
    bpy.ops.render.render(write_still=True)
    for o in (cam, den, dat):
        bpy.data.objects.remove(o)


# ----- mặt lưới và đồ mượn -----
def mat_luoi(g, vl, P, day=0.0, kin=False, vl2=None, lat=False):
    """Mặt cong từ lưới điểm P[n, m, 3]; day > 0: có mặt trong lùi vào từng ấy mét (vải, tôn, ván). kin: khép vòng theo chiều m. lat: đảo mặt."""
    P = np.asarray(P, float)
    n, m = P.shape[:2]
    a = np.gradient(P, axis=0)
    b = (np.roll(P, -1, 1) - np.roll(P, 1, 1)) if kin else np.gradient(P, axis=1)
    N = np.cross(b, a).reshape(-1, 3) * (-1 if lat else 1)
    N = chuan(N)
    i, j = np.meshgrid(np.arange(n - 1), np.arange(m if kin else m - 1), indexing="ij")
    i, j = i.ravel(), j.ravel()
    k = (j + 1) % m
    T = np.vstack([np.c_[i * m + j, i * m + k, (i + 1) * m + k], np.c_[i * m + j, (i + 1) * m + k, (i + 1) * m + j]])
    Q = P.reshape(-1, 3)
    if ((np.cross(Q[T[:, 1]] - Q[T[:, 0]], Q[T[:, 2]] - Q[T[:, 0]]) * N[T[:, 0]]).sum() < 0):
        T = T[:, ::-1]
    g.them(vl, Q, T, N)
    if day:
        R = Q - N * day
        g.them(vl2 or vl, R, T[:, ::-1], -N)
        for E in (vien(T),):  # mép
            t = chuan(Q[E[:, 1]] - Q[E[:, 0]])
            o = np.cross(t, N[E[:, 0]])
            c = len(E)
            V = np.vstack([Q[E[:, 0]], Q[E[:, 1]], R[E[:, 1]], R[E[:, 0]]])
            s = np.arange(c)
            F = np.vstack([np.c_[s, s + 3 * c, s + 2 * c], np.c_[s, s + 2 * c, s + c]])
            g.them(vl, V, F, np.tile(o, (4, 1)))


class _Doi(dict):
    def __init__(self, vl, doi):
        self.vl, self.doi = vl, doi

    def __getitem__(self, k):
        k = self.doi.get(k, k)
        return self.vl[k] if k in self.vl else self.vl["BO"]


def muon(ham, vl, dich=(0, 0, 0), xoay=0, **doi):
    """Mượn một mẫu của bộ thương hiệu, đổi màu theo `doi` (son_nen="son-do"), bỏ logo. Trả về [thân, bánh...]."""
    import bmesh
    vl = dict(vl)
    vl["BO"] = bpy.data.materials.new("BO")
    doi = {"bien-so": "bien-trang", "son-chinh": "son-trang", "son-nen": "son-do", "son-nhan": "sat"} | {k.replace("_", "-"): v for k, v in doi.items()}
    vat = ham(_Doi(vl, doi))
    for me in {o.data for o in vat}:
        ten = [m.name for m in me.materials]
        if "BO" in ten:
            b = bmesh.new()
            b.from_mesh(me)
            bmesh.ops.delete(b, geom=[f for f in b.faces if ten[f.material_index] == "BO"], context="FACES")
            b.to_mesh(me)
            b.free()
            for i, t in enumerate(ten):
                if t == "BO":
                    me.materials[i] = vl["nhua"]
    vat[0].location, vat[0].rotation_euler = dich, (0, 0, math.radians(xoay))
    bpy.context.view_layer.update()
    return vat


def gop_than(than, g, vl):
    """Gộp các mảnh mới dựng trong g vào thân mượn được."""
    o = g.ra("them", vl)
    bpy.ops.object.select_all(action="DESELECT")
    con = [c for c in than.children]
    M = than.matrix_world.copy()
    than.select_set(True), o.select_set(True)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.join()
    for c in con:
        w = M @ c.matrix_basis
        c.parent = o
        c.matrix_parent_inverse.identity()
        c.matrix_basis = w
    return [o, *con]
