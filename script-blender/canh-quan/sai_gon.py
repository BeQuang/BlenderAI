"""Sài Gòn (nhà thờ Đức Bà, chợ Bến Thành, Bưu điện, UBND, Nhà hát, Bitexco, Landmark, cao ốc, nhà ống, Hồ Con Rùa) và cảng Hải Phòng.

Toạ độ riêng từng mô hình: mặt tiền +z, gốc giữa chân. Mô hình to đều có bản `-xa` dựng tay.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chung import *  # noqa: E402,F403

don_canh()
P = math.pi
V2 = P / 2
KINH_X = ("#5b7f8e", "#6a8f9d", "#4c6d7c", "#7a9daa")   # kính xanh xám
KINH_T = ("#3f535c", "#4a6069", "#374a53")              # kính cửa sổ nhà dân
NGOI, NGOI2 = "#a4553a", "#8e4a35"
TRANG, KEM = "#ece6d8", "#e6d3a4"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CHOP = "#34616a"


# ===== ĐỒ NGHỀ =====
def H(k, c, x, y0, z, w, h, d, o=None, **kw):
    """Hộp đặt theo mặt đáy y0."""
    with k.o(o or k.o_mau):
        hop_nhe(k, c, x, y0 + h / 2, z, w, h, d, **kw)


def xong(k, ao=2.2, dam=.55, tia=10):
    """Bóng khe cho mảng tường rộng: dò tia ở điểm lùi vào giữa mặt, để góc tường chạm phào không kéo tối cả mảng."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    V, F = np.concatenate(k.V), k.F
    y0 = V[:, 1].min() - .001
    san = [(-60, y0, 60), (60, y0, 60), (60, y0, -60), (-60, y0, -60)]
    cay = BVHTree.FromPolygons(V.tolist() + san, F + [[len(V) + i for i in range(4)]])
    P_, N_ = V.copy(), np.zeros_like(V)
    co = np.zeros(len(V))
    for f in F:
        q = V[f]
        g = q.mean(0)
        n = np.cross(q[1] - q[0], q[2] - q[0])
        n = n / (np.linalg.norm(n) + 1e-9)
        d = np.linalg.norm(q - g, axis=1)
        for i, v in enumerate(f):
            N_[v] += n
            if d[i] > co[v]:
                co[v] = d[i]
                P_[v] = q[i] + (g - q[i]) * min(.45, .12 + d[i] * .06)
    N_ /= np.linalg.norm(N_, axis=1, keepdims=True) + 1e-9
    i = np.arange(tia) + .5
    ph, r = i * 2.39996, np.sqrt(i / tia)
    T = np.stack([np.cos(ph) * r, np.sin(ph) * r, np.sqrt(1 - r * r)], 1)
    t = np.cross(N_, np.where(np.abs(N_[:, 1:2]) < .9, [[0, 1.0, 0]], [[1.0, 0, 0]]))
    t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9
    b = np.cross(N_, t)
    che = np.zeros(len(V))
    for j in range(len(V)):
        p = Vector(P_[j] + N_[j] * .03)
        for d in T[:, :1] * t[j] + T[:, 1:2] * b[j] + T[:, 2:] * N_[j]:
            q = cay.ray_cast(p, Vector(d), ao)[3]
            if q is not None:
                che[j] += 1 - q / ao
    am = np.clip(1 - dam * che / tia * 1.25, .4, 1) * (.93 + .07 * (N_[:, 1] + 1) / 1.3)
    C = np.concatenate(k.C) * np.stack([am ** .85, am, am ** 1.1], 1)
    for i, f in enumerate(F):  # gờ phào nhỏ sơn trơn, vân vôi chỉ để cho mảng tường
        if k.O[i] == "goc.voi" and np.linalg.norm(np.cross(V[f[2]] - V[f[0]], V[f[-1]] - V[f[1]])) / 2 < 1.6:
            k.O[i] = "goc"
    voi = np.ones(len(V))
    for f, o in zip(F, k.O):  # vân vôi, bê tông làm tối màu nên bù lại
        voi[f] = 1.28 if o == "goc.voi" else 1.15 if o == "goc.be-tong" else 1
    C = np.clip(C * voi[:, None], 0, 1)
    k.C = [C]
    k.V, k.N = [V], [np.concatenate(k.N)]
    return k.xong(dam=0)


def mat(k, c, *p):
    return k.them(p, [list(range(len(p)))], c)


def thanh(k, c, a, b, w, h=None, day=False):
    """Thanh chữ nhật nối hai điểm."""
    a, b, h = np.array(a, float), np.array(b, float), h or w
    t = (b - a) / np.linalg.norm(b - a)
    e = np.cross(t, (0, 1.0, 0) if abs(t[1]) < .95 else (0, 0, 1.0))
    e /= np.linalg.norm(e)
    f = np.cross(e, t)
    g = [a + e * sx * w / 2 + f * sy * h / 2 for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    q = [p + b - a for p in g]
    m = [[q[i], q[(i + 1) % 4], g[(i + 1) % 4], g[i]] for i in range(4)] + ([g, q[::-1]] if day else [])
    return k.them(np.concatenate(m), [[4 * i + j for j in range(4)] for i in range(len(m))], c)


def chu(k, c, loi, x, y, z, co, sau=.12):
    """Chữ nổi ít mảnh, y là chân chữ, quay mặt +z."""
    d = bpy.data.curves.new("chu", "FONT")
    d.body, d.size, d.resolution_u, d.extrude = loi, co, 1, sau / 2
    d.font = bpy.data.fonts.load(FONT, check_existing=True)
    d.align_x = "CENTER"
    o = bpy.data.objects.new("chu", d)
    bpy.context.scene.collection.objects.link(o)
    me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    V, F = np.array([v.co for v in me.vertices]), [list(p.vertices) for p in me.polygons if p.area > 1e-5]
    bpy.data.objects.remove(o)
    with k.tai(x, y, z):
        k.them(V, F, c)


def kinh(k, x, y, z, w, h, ry=0, sang=.5, mau_=KINH_T):
    with k.o("den.kinh" if rng.random() < sang else "goc.kinh"):
        tam(k, mau_[rng.integers(len(mau_))], x, y, z, w, h, ry)


def diem_vom(w, h, n=6, cao=1.0):
    """Đường viền cửa vòm từ chân trái lên đỉnh rồi xuống chân phải."""
    r = w / 2
    return [(-r, 0.0)] + [(-r * math.cos(a), h - r * cao + r * cao * math.sin(a)) for a in np.linspace(0, P, n + 1)] + [(r, 0.0)]


def vien_vom(k, c, x, y0, z, w, h, day=.18, sau=.14, n=6, cao=1.0):
    """Viền nổi quanh cửa vòm."""
    I, O = diem_vom(w, h, n, cao), diem_vom(w + 2 * day, h + day, n, cao)
    V, F = [], []
    for i in range(len(I) - 1):
        (a, b), (e, f), (p, q), (r, s) = I[i], I[i + 1], O[i], O[i + 1]
        for t in (((p, q, sau), (a, b, sau), (e, f, sau), (r, s, sau)), ((p, q, 0), (p, q, sau), (r, s, sau), (r, s, 0)), ((a, b, sau), (a, b, 0), (e, f, 0), (e, f, sau))):
            F.append(list(range(len(V), len(V) + 4)))
            V += t
    k.them(np.array(V) + (x, y0, z), F, c)


def mat_vom(k, c, x, y0, z, w, h, n=6, cao=1.0):
    k.them([(x + a, y0 + b, z) for a, b in diem_vom(w, h, n, cao)][::-1], [list(range(n + 3))], c)


def cua_vom(k, x, y0, z, w, h, vien=TRANG, day=.18, sau=.14, n=6, chop=None, sang=.7, mk=KINH_T, do=True, ov="goc.voi"):
    """Cửa vòm: kính, viền nổi, đố giữa, cánh chớp mở hai bên."""
    with k.o("den.kinh" if rng.random() < sang else "goc.kinh"):
        mat_vom(k, mk[rng.integers(len(mk))], x, y0, z + .03, w, h, n)
    with k.o(ov):
        vien_vom(k, vien, x, y0, z, w, h, day, sau, n)
    if do:
        with k.o("goc"):
            tam(k, "#e4dcc8", x, y0 + h * .48, z + .05, .07, h * .95)
            tam(k, "#e4dcc8", x, y0 + h - w / 2, z + .05, w, .07)
    if chop:
        with k.o("goc.go"):
            for s in (-1, 1):
                H(k, chop, x + s * (w / 2 + day + w * .2), y0, z + .05, w * .42, h - w / 2, .06, ry=-s * .25)


def cua_so(k, x, y, z, w, h, khung="#d9d4c6", day=.09, sau=.1, do=1, sang=.5, mk=KINH_T, bau=True, o="goc"):
    """Cửa sổ chữ nhật khung nổi, bệ cửa."""
    kinh(k, x, y, z + .025, w, h, 0, sang, mk)
    with k.o(o):
        for s in (-1, 1):
            thanh(k, khung, (x + s * (w / 2 + day / 2), y - h / 2, z + sau / 2), (x + s * (w / 2 + day / 2), y + h / 2, z + sau / 2), day, sau)
        thanh(k, khung, (x - w / 2 - day, y + h / 2 + day / 2, z + sau / 2), (x + w / 2 + day, y + h / 2 + day / 2, z + sau / 2), sau, day)
        for i in range(do):
            tam(k, khung, x - w / 2 + (i + 1) * w / (do + 1), y, z + .05, .06, h)
        if bau:
            H(k, khung, x, y - h / 2 - .12, z + sau * .8, w + .3, .12, sau * 2.4)


def lan_can(k, x0, x1, y, z, c="#3c4448", cao=.95, thua=.24):
    """Lan can sắt dọc trục x."""
    thanh(k, c, (x0, y + cao, z), (x1, y + cao, z), .06)
    n = max(2, int((x1 - x0) / thua))
    for i in range(n + 1):
        tam(k, c, x0 + (x1 - x0) * i / n, y + cao / 2, z, .035, cao)


def lan_can_con_tien(k, x0, x1, y, z, c=TRANG, cao=.8, thua=.42):
    H(k, c, (x0 + x1) / 2, y, z, x1 - x0, .12, .24)
    H(k, c, (x0 + x1) / 2, y + cao - .13, z, x1 - x0, .13, .28)
    n = max(1, int((x1 - x0) / thua))
    for i in range(n):
        x = x0 + (i + .5) * (x1 - x0) / n
        thanh(k, c, (x, y + .1, z), (x, y + cao - .12, z), .14)


def mai_ho(k, c, x, y, z, w, d, h, nho=.4, noc=None, noc_d=0.0, day=.18, bo=None, duoi="#b9ad97", tren="goc.ngoi", cong=0):
    """Mái bốn dốc: đáy w x d cộng `nho`, nóc dài `noc` (mặc định w-d), sâu noc_d. bo: màu bờ mái."""
    noc = max(0, w - d) if noc is None else noc
    X, Z, a, b = w / 2 + nho, d / 2 + nho, noc / 2, noc_d / 2
    A = [(-X, 0, Z), (X, 0, Z), (X, 0, -Z), (-X, 0, -Z)]
    B = [(-a, h, b), (a, h, b), (a, h, -b), (-a, h, -b)]
    with k.tai(x, y, z):
        tang = [A, B]
        if cong:  # mái mansard võng
            M = [tuple(np.array(p) * (1 - .55) + np.array(q) * .55 - (0, h * cong, 0)) for p, q in zip(A, B)]
            tang = [A, M, B]
        with k.o(tren):
            for L, U in zip(tang, tang[1:]):
                for i in range(4):
                    j = (i + 1) % 4
                    q = [L[i], L[j], U[j], U[i]]
                    if np.linalg.norm(np.subtract(U[i], U[j])) < 1e-6:
                        q = q[:3]
                    mat(k, mau(c) * (.93, 1, .9, .97)[i], *q)
            if noc_d:
                mat(k, c, *B)
        for i in range(4):
            j = (i + 1) % 4
            mat(k, mau(duoi) * .9, tuple(np.subtract(A[i], (0, day, 0))), tuple(np.subtract(A[j], (0, day, 0))), A[j], A[i])
        mat(k, mau(duoi) * .6, *[(p[0], -day, p[2]) for p in A[::-1]])
        if bo:
            with k.o("goc.voi"):
                for L, U in zip(tang, tang[1:]):
                    for i in range(4):
                        if np.linalg.norm(np.subtract(L[i], U[i])) > .1:
                            thanh(k, bo, L[i], U[i], .26, .2)
                if a > .05:
                    thanh(k, bo, (-a, h + .05, 0), (a, h + .05, 0), .3, .3, day=True)


def phao(k, c, x, y, z, w, d, sau=.25, h=.3, o="goc.voi"):
    """Gờ phào hai cấp chạy quanh khối."""
    H(k, c, x, y, z, w + sau, h * .5, d + sau, o)
    H(k, c, x, y + h * .5, z, w + sau * 2, h * .5, d + sau * 2, o)


def dieu_hoa(k, x, y, z, ry=0):
    with k.tai(x, y, z, ry=ry):
        H(k, "#d6d8d4", 0, 0, .2, .82, .56, .34)
        k.them([(-.12 + math.cos(a) * .2, .28 + math.sin(a) * .2, .385) for a in np.linspace(0, TAU, 8, endpoint=False)], [list(range(8))], "#5d6669")


def bon_nuoc(k, x, y, z, ry=0, nho=1):
    """Bồn inox nằm trên chân sắt."""
    with k.tai(x, y, z, ry=ry, s=nho):
        with k.o("goc"):
            k.ong("#c4ccd0", [(-.85, .95, 0), (.85, .95, 0)], .52, 9)
        for s in (-.55, .55):
            H(k, "#5d6669", s, 0, 0, .1, .5, .8)


def day_la(k, x, y, z, n, c, c2, to=.32, rong=.5, ru=.5):
    """Chậu cây, dây leo rủ."""
    for _ in range(n):
        a = rng.uniform(0, TAU)
        k.la(c, (x + rng.uniform(-rong, rong), y + rng.uniform(-ru, .12), z + rng.uniform(-.08, .12)), (math.cos(a), rng.uniform(-.2, .9), math.sin(a) + .5), to * rng.uniform(.8, 1.3), to * .55, c2, .4, dot=2)


def co_do(k, x, y, z, w=1.6):
    """Cờ đỏ sao vàng trên cột."""
    h = w * .66
    k.them([(x, y, z), (x + w * .5, y - .06, z + .12), (x + w, y, z), (x + w, y + h, z), (x + w * .5, y + h - .06, z + .12), (x, y + h, z)], [[0, 1, 4, 5], [1, 2, 3, 4]], "#c0281f")
    for s in (.14, -.14):
        k.them([(x + w / 2 + math.sin(a) * r, y + h / 2 - .06 + math.cos(a) * r, z + .1 + s) for a, r in [(i * TAU / 10, (h * .32, h * .13)[i % 2]) for i in range(10)]], [list(range(10))[::-1]], "#f2c832")


def bon_hoa(k, x, z, w, d, y=0, h=.4, c="#c3baa8", n=None, mau_hoa=("#b8473c", "#d8a23c", "#b85a86")):
    """Bồn hoa chữ nhật bó vỉa đá."""
    H(k, c, x, y, z, w, h, d, "goc.da")
    H(k, "#5c4a36", x, y + h - .02, z, w - .3, .06, d - .3, "goc.dat")
    k.o_mau = "goc.co"
    H(k, "#5f8447", x, y + h, z, w - .4, .28, d - .4)
    k.o_mau = "goc"
    for _ in range(n or int(w * d * 1.6)):
        a, b = rng.uniform(-w / 2 + .3, w / 2 - .3), rng.uniform(-d / 2 + .3, d / 2 - .3)
        g = rng.uniform(0, TAU)
        k.la(mau_hoa[rng.integers(len(mau_hoa))], (x + a, y + h + .22, z + b), (math.cos(g), .7, math.sin(g)), .34, .24, "#e8c98a", .2, dot=2)


def kinh_ho_xa(k, w, d, y0, y1, cot, hang, cot_b, mk=KINH_T, ty=(.62, .56), sang=.5, x=0, z=0):
    """Lưới cửa cho bản nhìn xa."""
    for m in range(4):
        L, xa, n = (w, d / 2, cot) if m % 2 == 0 else (d, w / 2, cot_b)
        if not n:
            continue
        with k.tai(x, 0, z, ry=m * V2):
            for i in range(n):
                for j in range(hang):
                    kinh(k, -L / 2 + (i + .5) * L / n, y0 + (j + .5) * (y1 - y0) / hang, xa + .04, L / n * ty[0], (y1 - y0) / hang * ty[1], 0, sang, mk)


# ===== NHÀ THỜ ĐỨC BÀ =====
GD, GD2 = "#b0583e", "#a04e38"  # gạch Marseille


def nha_tho(xa=False):
    k = Khoi("sg-nha-tho-duc-ba" + ("-xa" if xa else ""))
    G, DAV = "goc.gach", "#d8cdb6"
    H(k, "#b3aa9a", 0, 0, -2.3, 13, .45, 23.6, "goc.da")
    # gian giữa, hai gian bên thấp, hậu cung tròn
    H(k, GD, 0, .4, -2.6, 6.2, 11.2, 15.6, G)
    H(k, GD2, 0, .4, -2.6, 11.8, 6.2, 15.6, G)
    mai_doc(k, "#8a5346", 0, 11.5, -2.6, 6.2, 15.6, 3.1, ngang=False, nho=.3, o="goc.ngoi", hoi=None)
    with k.o("goc.ngoi"):
        for s in (-1, 1):
            q = [(s * 6.2, 6.4, 5.3), (s * 6.2, 6.4, -10.5), (s * 3.0, 8.6, -10.5), (s * 3.0, 8.6, 5.3)]
            mat(k, "#8a5346", *(q if s > 0 else q[::-1]))
    with k.o(G):
        k.tien(GD, [(.4, 3.05), (10.2, 3.05)], 6 if xa else 12, dau=False, tam=(0, -10.4))
        k.tien(GD2, [(.4, 5), (4.6, 5)], 6 if xa else 12, dau=False, tam=(0, -9.4))
        for z in (5.2, -10.4):
            k.them([(-3.1, 11.5, z), (3.1, 11.5, z), (0, 14.5, z)], [[0, 1, 2] if z > 0 else [2, 1, 0]], GD)
    with k.o("goc.ngoi"):
        k.tien("#8a5346", [(10.2, 3.4), (12.8, .1)], 6 if xa else 12, dau=False, tam=(0, -10.4))
        k.tien("#8a5346", [(4.6, 5.3), (6.6, 2.9)], 6 if xa else 12, dau=False, tam=(0, -9.4))
    for s in (-1, 1):
        for i in range(5):
            z = 3.6 - i * 3.1
            with k.tai(s * 5.9, 0, z, ry=s * V2):
                if xa:
                    kinh(k, 0, 3.6, .04, 1.1, 2.8, 0, .8)
                else:
                    cua_vom(k, 0, 1.9, 0, 1.15, 3.3, DAV, .2, .14, 6, sang=.8, mk=("#7a4a42", "#3f6272", "#8a7a48"))
                    H(k, GD2, -1.55, .4, .3, .55, 5.6, .7, G, tren=(1, .3))
                    H(k, DAV, -1.55, 6, .15, .7, .22, .5, "goc.da")
            if not xa:
                with k.tai(s * 3.1, 0, z, ry=s * V2):
                    for u in (-.55, .55):
                        cua_vom(k, u, 8.9, 0, .6, 1.9, DAV, .12, .1, 4, sang=.8, do=False)
        H(k, DAV, s * 3.2, 11.1, -2.6, .3, .35, 15.8, "goc.da")
        H(k, DAV, s * 6.0, 6.2, -2.6, .35, .25, 15.8, "goc.da")
    # hai tháp chuông
    for s in (-1, 1):
        with k.tai(s * 4.25, 0, 7.1):
            W = 4.3
            H(k, GD, 0, .4, 0, W, 18.8, W, G)
            for y in (6.2, 10.4, 14.4, 18.9):
                H(k, DAV, 0, y, 0, W + .35, .32, W + .35, "goc.da")
            for m in range(4):
                with k.tai(0, 0, 0, ry=m * V2):
                    if xa:
                        kinh(k, 0, 3, W / 2 + .04, 1.5, 3.6, 0, .8)
                        kinh(k, 0, 16.6, W / 2 + .04, 2.2, 2.6, 0, .6)
                        kinh(k, 0, 12.4, W / 2 + .04, 1.8, 2.2, 0, .6)
                        continue
                    for a in (-1, 1):  # trụ góc
                        H(k, GD2, a * (W / 2 - .3), .4, W / 2 + .06, .62, 18.6, .18, G)
                    trong = (m == 1 and s < 0) or (m == 3 and s > 0) or m == 2
                    if m == 0:
                        cua_vom(k, 0, .45, W / 2, 1.9, 4.7, DAV, .3, .3, 8, sang=0, mk=("#4a3022",), do=False)
                        with k.o("goc.go"):
                            for u in (-.45, .45):
                                tam(k, "#6a4530", u, 2.1, W / 2 + .07, .8, 3.2)
                    elif not trong:
                        cua_vom(k, 0, 1.9, W / 2, 1.1, 3.4, DAV, .2, .16, 6, sang=.8)
                    if not (trong and m != 2):
                        for u in (-.62, .62):
                            cua_vom(k, u, 7.1, W / 2, .7, 2.6, DAV, .14, .14, 5, sang=.6, do=False)
                    for u in (-.62, .62):  # tầng ba
                        cua_vom(k, u, 11.2, W / 2, .72, 2.6, DAV, .14, .14, 5, sang=.4, do=False)
                    for u in (-.75, .75):  # tầng chuông, cửa chớp sẫm
                        cua_vom(k, u, 15.1, W / 2, .95, 3.2, DAV, .16, .18, 5, sang=0, mk=("#3a2c28",), do=False)
                        with k.o("goc"):
                            for q in range(5):
                                tam(k, "#7d6a5c", u, 15.4 + q * .45, W / 2 + .07, .9, .14)
                    # đầu hồi nhỏ và chóp góc
                    with k.o("goc.da"):
                        k.them([(-1.1, 19.2, W / 2 + .05), (1.1, 19.2, W / 2 + .05), (0, 21.6, W / 2 - .3)], [[0, 1, 2]], DAV)
                    H(k, DAV, W / 2 - .25, 19.2, W / 2 - .25, .6, 1.1, .6, "goc.da")
                    H(k, "#7f8a90", W / 2 - .25, 20.3, W / 2 - .25, .6, 1.5, .6, "goc", tren=(.05, .05))
            with k.o("goc"):
                k.tien("#8d989d", [(19.2, 2.5), (21, 1.95), (30, .12)], 8, dau=False)
                if not xa:
                    for y in (22.2, 24.6):
                        r = 1.95 * (30 - y) / 9
                        for a in range(4):
                            with k.tai(0, y, 0, ry=a * V2):
                                H(k, "#a9b2b5", 0, 0, r * .8, .5, .8, .5, tren=(.2, 1))
            H(k, "#d9d3c2", 0, 30, 0, .12, 2, .12)
            H(k, "#d9d3c2", 0, 31.1, 0, 1, .13, .12)
    # mặt tiền giữa: cổng ba vòm, hoa hồng, đầu hồi
    H(k, GD, 0, .4, 7.2, 4.4, 13, 3.9, G)
    zf = 9.16
    with k.o(G):
        k.them([(-2.2, 13.4, zf - .05), (2.2, 13.4, zf - .05), (0, 16.4, zf - .05), (-2.2, 13.4, 5.3), (2.2, 13.4, 5.3), (0, 16.4, 5.3)], [[0, 1, 2], [5, 4, 3]], GD)
    with k.o("goc.ngoi"):
        mat(k, "#8a5346", (2.2, 13.4, zf), (2.2, 13.4, 5.2), (0, 16.4, 5.2), (0, 16.4, zf))
        mat(k, "#8a5346", (-2.2, 13.4, 5.2), (-2.2, 13.4, zf), (0, 16.4, zf), (0, 16.4, 5.2))
    H(k, DAV, 0, 6.2, 7.3, 4.6, .3, 4, "goc.da")
    H(k, DAV, 0, 13.2, 7.3, 4.5, .3, 4, "goc.da")
    H(k, "#ece6d8", 0, 16.4, zf - .3, .12, 1.5, .12)
    H(k, "#ece6d8", 0, 17.3, zf - .3, .8, .12, .12)
    if xa:
        kinh(k, 0, 2.7, zf + .03, 2.4, 4, 0, 1, ("#4a3022",))
        kinh(k, 0, 9.4, zf + .03, 2.6, 2.6, 0, 1)
    else:
        with k.o("goc.da"):
            for s in (-1, 1):
                thanh(k, DAV, (s * 2.35, 13.4, zf), (0, 16.5, zf), .22, .3)
        cua_vom(k, 0, .45, zf, 2.3, 5.0, DAV, .38, .42, 10, sang=0, mk=("#432b1f",), do=False)
        with k.o(G):
            vien_vom(k, GD2, 0, .45, zf, 1.6, 4.5, .3, .2, 8)
        with k.o("goc.go"):
            for u in (-.4, .4):
                tam(k, "#6f4a33", u, 2, zf + .08, .74, 3)
        with k.o("den.kinh"):
            k.them([(math.cos(a) * 1.3, 9.5 + math.sin(a) * 1.3, zf + .04) for a in np.linspace(0, TAU, 20, endpoint=False)], [list(range(20))], "#a8683e")
        with k.o("goc.da"):
            k.vanh(DAV, 0, 9.5, zf + .06, 1.5, .16, rx=V2, canh=20, ngang=4)
            k.vanh(DAV, 0, 9.5, zf + .06, .42, .08, rx=V2, canh=10, ngang=3)
            for i in range(8):
                a = i * TAU / 8
                thanh(k, DAV, (math.cos(a) * .4, 9.5 + math.sin(a) * .4, zf + .08), (math.cos(a) * 1.4, 9.5 + math.sin(a) * 1.4, zf + .08), .09)
        for u in (-1.35, -.45, .45, 1.35):
            cua_vom(k, u, 6.7, zf, .5, 1.1, DAV, .1, .1, 4, sang=.5, do=False)
        for u in (-.9, 0, .9):
            cua_vom(k, u, 11.3, zf, .5, 1.6, DAV, .11, .12, 5, sang=.6, do=False)
        with k.o("den.kinh"):  # đồng hồ trên đầu hồi
            k.them([(math.cos(a) * .55, 14.4 + math.sin(a) * .55, zf + .02) for a in np.linspace(0, TAU, 14, endpoint=False)], [list(range(14))], "#e8e0c8")
        with k.o("goc"):
            k.vanh(DAV, 0, 14.4, zf + .03, .6, .07, rx=V2, canh=14, ngang=3)
            tam(k, "#2c2622", 0, 14.55, zf + .06, .06, .4)
            tam(k, "#2c2622", .13, 14.4, zf + .06, .3, .05)
    # bậc thềm, tượng Đức Mẹ Hoà Bình trong bồn hoa trước sân
    for i in range(2):
        H(k, "#c2b9a8", 0, 0, 9.4 + (1 - i) * .4, 11.6 - i * .4, .2 * (i + 1), .5 + .4 * i, "goc.da")
    H(k, "#a9a294", 0, 0, 13.2, 1.7, .5, 1.7, "goc.da")
    H(k, "#c9c1b0", 0, .5, 13.2, 1.05, 2.3, 1.05, "goc.da")
    H(k, "#b8b0a0", 0, 2.8, 13.2, 1.3, .2, 1.3, "goc.da")
    n = 6 if xa else 12
    with k.o("goc.da"):
        k.tien("#e8e3d8", [(3, .46), (3.7, .36), (4.6, .27), (5.05, .36), (5.3, .2), (5.42, .1)], n, tam=(0, 13.2))
        k.cau("#e8e3d8", 0, 5.6, 13.2, .19, muc=1)
        if not xa:
            k.tien("#dcd6ca", [(4.6, .3), (5.3, .3), (5.86, .18), (5.92, .05)], 10, tam=(0, 13.13), cung=(V2, 3 * V2))
            k.ong("#e8e3d8", [(-.3, 5.15, 13.2), (-.36, 4.8, 13.38), (-.05, 4.72, 13.55)], .08, 5).ong("#e8e3d8", [(.3, 5.15, 13.2), (.36, 4.8, 13.38), (.05, 4.72, 13.55)], .08, 5)
            k.cau("#c9c2b4", 0, 4.75, 13.62, .13, muc=1)
    if not xa:
        for a in range(4):
            with k.tai(0, 0, 13.2, ry=a * V2 + P / 4):
                bon_hoa(k, 0, 1.75, 1.7, .7, h=.22, n=7)
    xong(k)


# ===== CHỢ BẾN THÀNH =====
def cho(xa=False):
    k = Khoi("sg-cho-ben-thanh" + ("-xa" if xa else ""))
    VT, GO_, MAI = "#f3e2b6", "#efe6d0", "#9c5238"
    H(k, "#a89e8d", 0, 0, 0, 32, .15, 28, "goc.gach-san")
    H(k, VT, 0, .1, -1.6, 27.6, 5, 22.8, "goc.voi")
    H(k, "#8e4a35", 0, .1, -1.6, 27.8, .7, 23, "goc.voi")
    phao(k, GO_, 0, 4.9, -1.6, 27.6, 22.8, .2, .3)
    # nhà lồng: mái lớn, tầng thông gió, mái trên
    mai_ho(k, MAI, 0, 5.3, -1.6, 27.6, 22.8, 3.3, .9, noc=15, noc_d=9.6, bo=None if xa else "#b9775a")
    H(k, VT, 0, 8.3, -1.6, 14.4, 1.3, 9, "goc.voi")
    mai_ho(k, MAI, 0, 9.6, -1.6, 14.4, 9, 2.6, .9, bo=None if xa else "#b9775a")
    if xa:
        kinh_ho_xa(k, 27.6, 22.8, 1, 4.6, 7, 1, 6, z=-1.6, ty=(.6, .8))
        kinh_ho_xa(k, 14.4, 9, 8.6, 9.4, 1, 1, 1, z=-1.6, ty=(.9, .8), mk=("#4a4038",))
    else:
        for m in range(4):  # cửa chớp gió tầng thông hơi
            L, xx = (14.4, 4.5) if m % 2 == 0 else (9, 7.2)
            with k.tai(0, 0, -1.6, ry=m * V2):
                n = int(L / 1.5)
                for i in range(n):
                    u = -L / 2 + (i + .5) * L / n
                    tam(k, "#4a4038", u, 8.98, xx + .03, 1.15, .75)
                    for q in range(3):
                        tam(k, "#8b7d68", u, 8.75 + q * .24, xx + .05, 1.15, .07)
        # tường ngoài: vòm cửa, ô thoáng hoa gió
        for m in range(4):
            L, xx, n = (27.6, 11.4, 8) if m % 2 == 0 else (22.8, 13.8, 7)
            with k.tai(0, 0, -1.6, ry=m * V2):
                for i in range(n):
                    u = -L / 2 + (i + .5) * L / n
                    if m == 0 and i in (3, 4):
                        continue
                    H(k, GO_, u - L / n / 2, .1, xx + .1, .4, 4.8, .25, "goc.voi")
                    with k.o("goc.kinh"):
                        tam(k, "#3d342b", u, 1.6, xx + .03, L / n * .72, 2.9)
                    for q in range(4):
                        with k.o("den"):
                            tam(k, "#e8dcb8", u + (q - 1.5) * .62, 4.15, xx + .04, .42, .5)
                H(k, GO_, L / 2 - .1, .1, xx + .1, .4, 4.8, .25, "goc.voi")
    # dãy sạp ngoài: khung sắt, mái bạt, hàng hoá
    VAI = ("#8f3b32", "#2f6a66", "#c79a45", "#486784", "#b4663a")
    HANG = ("#b8452f", "#d99a2f", "#6f9440", "#e2c65a", "#8a4f7a", "#c9c2b0", "#56809a", "#d6714a")
    sap = [(s * 13.8, -11.2 + i * 3.6, s * V2) for s in (-1, 1) for i in range(6)] + [(s * (6 + i * 3.4), 9.8, 0) for s in (-1, 1) for i in range(3)]
    for j, (x, z, ry) in enumerate(sap):
        with k.tai(x, 0, z, ry=ry):
            c = VAI[(j * 2) % 5]
            with k.o("goc.vai"):
                mat(k, c, (-1.65, 2.55, 2.1), (1.65, 2.55, 2.1), (1.65, 3.25, .05), (-1.65, 3.25, .05))
                mat(k, mau(c) * .8, (-1.65, 2.3, 2.12), (1.65, 2.3, 2.12), (1.65, 2.55, 2.1), (-1.65, 2.55, 2.1))
            if xa:
                H(k, HANG[j % 8], 0, .15, .9, 2.8, .9, 1)
                continue
            for u in (-1.55, 1.55):
                thanh(k, "#6b6f70", (u, .1, 2), (u, 2.5, 2), .06)
            H(k, "#7a6248", 0, .15, .85, 3, .7, 1.2, "goc.go")
            for q in range(6):
                H(k, "#9a7c56", -1.2 + (q % 3) * 1.2 * .95, .85, .55 + (q // 3) * .6, .95, .12, .52)
                H(k, HANG[(j * 3 + q) % 8], -1.2 + (q % 3) * 1.2 * .95, .95, .55 + (q // 3) * .6, .82, .2, .42, tren=(.75, .6), lech=.12)
            for q in range(4):  # quần áo, túi treo
                tam(k, HANG[(j + q * 3) % 8], -1.1 + q * .74, 2.3, .35, .5, .7)
    # cổng nam: khối cổng ba vòm, tháp đồng hồ
    H(k, VT, 0, .1, 11.6, 9.4, 6.2, 4.4, "goc.voi")
    phao(k, GO_, 0, 6.2, 11.6, 9.4, 4.4, .25, .4)
    H(k, VT, 0, 6.6, 11.6, 5.4, 5.4, 4, "goc.voi")
    phao(k, GO_, 0, 11.7, 11.6, 5.4, 4, .25, .4)
    mai_ho(k, MAI, 0, 12.1, 11.6, 5.4, 4, 2.3, .55, noc=1.9, bo=None if xa else "#b9775a", cong=.12)
    H(k, GO_, 0, 14.4, 11.6, .35, 1.3, .35, tren=(.1, .1))
    for s in (-1, 1):  # vai mái hai bên tháp
        mai_ho(k, MAI, s * 3.75, 6.6, 11.6, 1.9, 4.4, 1.2, .3, noc=0, noc_d=0)
    zf = 13.8
    for m in (0, 1, 3):
        with k.tai(0, 9.4, 11.6, ry=m * V2):
            z = 2.02 if m == 0 else 2.72
            with k.o("den.tron"):
                k.them([(math.cos(a) * 1.2, math.sin(a) * 1.2, z + .02) for a in np.linspace(0, TAU, 18, endpoint=False)], [list(range(18))], "#efe8d2")
            if xa:
                continue
            with k.o("goc.voi"):
                k.vanh(GO_, 0, 0, z + .02, 1.32, .14, rx=V2, canh=18, ngang=4)
                for a in (-1, 1):
                    H(k, GO_, a * (1.72 if m == 0 else 1.6), -2.7, z, .4, 5.2, .22)
            for i in range(12):
                a = i * TAU / 12
                tam(k, "#3a2d24", math.cos(a) * 1.0, math.sin(a) * 1.0, z + .04, .09, .09)
            thanh(k, "#2c221c", (0, 0, z + .07), (.02, .85, z + .07), .09, .05)
            thanh(k, "#2c221c", (0, 0, z + .07), (.55, .2, z + .07), .1, .05)
    if xa:
        kinh(k, 0, 2.3, zf + .03, 6.4, 4, 0, .5, ("#3d342b",))
        tam(k, "#8e3a2c", 0, 5.55, zf + .05, 7, .8)
    else:
        for x, w in ((-3.05, 1.9), (0, 2.6), (3.05, 1.9)):
            cua_vom(k, x, .15, zf, w, 4.6 if x == 0 else 4.0, GO_, .22, .2, 8, sang=.5, mk=("#3d342b",), do=False)
        for x in (-4.5, -1.68, 1.68, 4.5):
            H(k, GO_, x, .1, zf + .1, .4, 6.1, .3, "goc.voi")
        with k.o("goc"):
            H(k, "#8e3a2c", 0, 5.1, zf + .16, 6.6, .85, .1)
            chu(k, "#f0dfae", "CHỢ BẾN THÀNH", 0, 5.3, zf + .24, .56, .05)
        with k.o("goc.voi"):
            H(k, GO_, 0, 4.86, zf + .5, 9.6, .14, 1.1, day=True)
        for s in (-1, 1):  # phù điêu, đèn cổng
            H(k, "#c98f5a", s * 3.9, 7.3, 13.2, .5, .6, .5, "goc.voi", tren=(.4, .4))
            with k.o("den"):
                k.cau("#ffe6b0", s * 4.5, 4.4, zf + .5, .18, muc=1)
    # ba cổng phụ đông, tây, bắc
    for m, xx in ((1, 13.8), (3, 13.8), (2, 13.0)):
        with k.tai(0, 0, -1.6 if m != 2 else 0, ry=m * V2):
            H(k, VT, 0, .1, xx + .5, 6, 6.2, 1.6, "goc.voi")
            phao(k, GO_, 0, 6.2, xx + .5, 6, 1.6, .2, .35)
            with k.o("goc.voi"):
                k.them([(-3, 6.5, xx + 1.2), (3, 6.5, xx + 1.2), (0, 7.9, xx + 1.2), (-3, 6.5, xx - .2), (3, 6.5, xx - .2), (0, 7.9, xx - .2)], [[0, 1, 2], [5, 4, 3], [1, 4, 5, 2], [3, 0, 2, 5]], GO_)
            if xa:
                kinh(k, 0, 2.2, xx + 1.33, 3, 4, 0, .5, ("#3d342b",))
            else:
                cua_vom(k, 0, .15, xx + 1.3, 3, 4.8, GO_, .24, .2, 8, sang=.5, mk=("#3d342b",), do=False)
                for s in (-1, 1):
                    H(k, GO_, s * 2.7, .1, xx + 1.36, .45, 6.1, .25, "goc.voi")
    xong(k)


# ===== BƯU ĐIỆN THÀNH PHỐ =====
def buu_dien(xa=False):
    k = Khoi("sg-buu-dien" + ("-xa" if xa else ""))
    VC, HO, TR = "#f2d59c", "#c98a68", "#efe7d4"
    H(k, "#b9b0a0", 0, 0, .1, 24.6, .5, 12, "goc.da")
    H(k, VC, 0, .5, -.6, 23.6, 7.6, 9.6, "goc.voi")
    H(k, HO, 0, .5, -.6, 23.75, .8, 9.75, "goc.voi")
    for y in (4.2, 7.9):
        phao(k, TR, 0, y, -.6, 23.6, 9.6, .14, .28)
    H(k, VC, 0, 8.2, -.6, 23.4, .5, 9.4, "goc.voi")
    with k.o("goc.ton"):  # mái vòm nhà giao dịch
        a = np.linspace(0, P, 5 if xa else 9)
        R = [(math.cos(t) * 3.6, 8.5 + math.sin(t) * 2.3) for t in a]
        for (z0, y0), (z1, y1) in zip(R, R[1:]):
            mat(k, "#7f8b86", (-11, y0, z0 - 1), (11, y0, z0 - 1), (11, y1, z1 - 1), (-11, y1, z1 - 1))
        for s in (-1, 1):
            q = [(s * 11, y, z - 1) for z, y in R]
            k.them(q, [list(range(len(q)))[::-s]], VC)
    # khối giữa nhô ra, cao thêm một tầng
    H(k, VC, 0, .5, 1.1, 8.8, 11.2, 8, "goc.voi")
    zf = 5.1
    phao(k, TR, 0, 7.9, 1.1, 8.8, 8, .16, .3)
    phao(k, TR, 0, 11.5, 1.1, 8.8, 8, .4, .5)
    H(k, VC, 0, 12, 1.1, 8.2, .55, 7.4, "goc.voi")
    for s in (-1, 1):
        H(k, VC, s * 3.9, 12, zf - .5, 1, 1, 1, "goc.voi")
        H(k, TR, s * 3.9, 13, zf - .5, 1.2, .18, 1.2, "goc.voi")
        for q in range(0 if xa else 2):
            H(k, TR, s * (3.05 + q * 1.0), 0.5, zf + .1, .5, 7.4, .25, "goc.voi")
    # cổng vòm lớn, đồng hồ
    if xa:
        kinh(k, 0, 3, zf + .04, 4, 5, 0, .9)
        with k.o("den.tron"):
            tam(k, "#f3ecd6", 0, 6.4, zf + .08, 1.3, 1.3)
        for x in (-2.6, 0, 2.6):
            kinh(k, x, 9.8, zf + .04, 1.1, 2, 0)
    else:
        with k.o("den.kinh"):
            mat_vom(k, "#58706e", 0, .5, zf + .03, 4.6, 6.7, 12)
        with k.o("goc.voi"):
            vien_vom(k, TR, 0, .5, zf, 4.6, 6.7, .5, .4, 12)
            vien_vom(k, HO, 0, .5, zf, 5.7, 7.25, .14, .25, 12)
        with k.o("goc"):
            for i in range(1, 6):  # nan quạt
                g = i * P / 6
                thanh(k, "#3d5a56", (0, 4.9, zf + .07), (math.cos(g) * 2.25, 4.9 + math.sin(g) * 2.25, zf + .07), .07)
            thanh(k, "#3d5a56", (-2.3, 4.85, zf + .1), (2.3, 4.85, zf + .1), .16)
            for x in (-1.15, 0, 1.15):
                thanh(k, "#3d5a56", (x, .5, zf + .07), (x, 4.85, zf + .07), .1)
            H(k, "#465f5b", 0, 3.5, zf + .9, 5, .12, 1.9, day=True)  # mái hiên sắt kính
            for x in (-2.3, 2.3):
                thanh(k, "#465f5b", (x, 3.5, zf + 1.8), (x, 5, zf + .2), .06)
        with k.o("den.tron"):
            k.them([(math.cos(a) * .8, 6.1 + math.sin(a) * .8, zf + .3) for a in np.linspace(0, TAU, 16, endpoint=False)], [list(range(16))], "#f3ecd6")
        with k.o("goc.voi"):
            k.vanh(TR, 0, 6.1, zf + .28, .95, .2, rx=V2, canh=16, ngang=5)
        thanh(k, "#2c221c", (0, 6.1, zf + .35), (-.18, 6.6, zf + .35), .07, .04)
        thanh(k, "#2c221c", (0, 6.1, zf + .35), (.45, 6.28, zf + .35), .06, .04)
        for x in (-3.0, -1.9, 1.9, 3.0, -.55, .55):  # hàng cửa tầng trên
            cua_vom(k, x, 8.6, zf, .72, 2.3, TR, .14, .14, 5, chop=None, sang=.6, do=False)
        for x in (-2.45, 2.45, 0):
            H(k, TR, x, 8.35, zf + .1, .28, 3.1, .2, "goc.voi")
        chu(k, "#7a4a30", "BƯU ĐIỆN", 0, 7.98, zf + .36, .42, .05)
        for s in (-1, 1):  # hông khối giữa
            with k.tai(s * 4.4, 0, 1.1, ry=s * V2):
                for u in (-2.4, 0, 2.4):
                    cua_vom(k, u, 8.9, 0, .9, 2, TR, .14, .12, 5, sang=.5, do=False)
    # hai cánh: ba nhịp, hai tầng cửa vòm cửa chớp xanh; lưng và hồi cũng vậy
    zc = 4.2
    if xa:
        kinh_ho_xa(k, 23.6, 9.6, .9, 8, 9, 2, 3, z=-.6, ty=(.45, .6), mk=(CHOP, "#49626a"))
    else:
        for m in range(4):
            n, L, xx = (4, 23.6, 4.8) if m % 2 == 0 else (3, 9.6, 11.8)
            with k.tai(0, 0, -.6, ry=m * V2):
                ds = [s * (5.6 + i * 2.35) for s in (-1, 1) for i in range(3)] if m == 0 else [-L / 2 + (i + .5) * L / (9 if m == 2 else 3) for i in range(9 if m == 2 else 3)]
                for u in ds:
                    if m == 0:
                        for a in (-1.17, 1.17):
                            H(k, TR, u + a, .5, xx + .07, .3, 7.5, .16, "goc.voi")
                    for y, h in ((1.35, 2.5), (4.95, 2.6)):
                        cua_vom(k, u, y, xx, .95, h, TR, .13, .13, 5, chop=CHOP, sang=.6, do=False)
                        H(k, TR, u, y - .18, xx + .12, 1.35, .16, .3, "goc.voi")
                    if m == 0:  # phù hiệu tròn giữa hai tầng
                        k.them([(u + math.cos(a) * .22, 8.44 + math.sin(a) * .22, xx + .02) for a in np.linspace(0, TAU, 8, endpoint=False)], [list(range(8))], HO)
    # bậc thềm, cột cờ, trụ ăng ten đỏ trắng trên nóc
    for i in range(3):
        H(k, "#c4bbaa", 0, 0, 5.5 + (2 - i) * .3, 9.5, .17 * (i + 1), .7, "goc.da")
    if xa:
        thanh(k, "#b8493a", (0, 12.5, 1), (0, 21, 1), .3)
    else:
        for i in range(8):
            r0, r1 = .55 * (1 - i / 9), .55 * (1 - (i + 1) / 9)
            c = ("#b8493a", "#e8e4da")[i % 2]
            y0, y1 = 12.5 + i * 1.1, 13.6 + i * 1.1
            G = [(r0, r0), (-r0, r0), (-r0, -r0), (r0, -r0)]
            for q in range(4):
                a, b = G[q], G[(q + 1) % 4]
                thanh(k, c, (a[0], y0, 1 + a[1]), (a[0] * r1 / r0, y1, 1 + a[1] * r1 / r0), .07)
                thanh(k, c, (a[0], y0, 1 + a[1]), (b[0] * r1 / r0, y1, 1 + b[1] * r1 / r0), .045)
    thanh(k, "#d9d6cc", (0, 12.5, zf - .6), (0, 16.8, zf - .6), .08)
    co_do(k, 0, 15.5, zf - .6, 1.7)
    if not xa:
        for s in (-1, 1):
            bon_hoa(k, s * 8.3, 5.1, 5.6, .9, h=.4, y=.1)
    xong(k)


# ===== UỶ BAN NHÂN DÂN THÀNH PHỐ và quảng trường bồn hoa =====
def ubnd(xa=False):
    """Nhà ở z -14..-3, quảng trường z -3..15; toàn khu 31 x 30."""
    k = Khoi("sg-ubnd" + ("-xa" if xa else ""))
    VK, TR, CM = "#e9d9b0", "#f2ecdd", "#b0603e"
    zc = -8.6
    H(k, "#bcb4a4", 0, 0, 0, 31, .12, 30.4, "goc.gach-san")
    H(k, "#c9c1b1", 0, .1, zc, 30.6, .6, 11, "goc.da")
    H(k, VK, 0, .7, zc, 29.6, 8, 9.2, "goc.voi")
    for y in (4.6, 8.5):
        phao(k, TR, 0, y, zc, 29.6, 9.2, .14, .3)
    mai_ho(k, CM, 0, 9.2, zc, 29, 8.6, 2.2, .1, bo=None if xa else "#d8b48c")
    if not xa:
        for s in (-1, 1):
            lan_can_con_tien(k, *(sorted((s * 9.6, s * 14.8))), 8.8, zc + 4.7, TR, .7, .5)
    # khối giữa và hai góc nhô mái dốc
    zf = zc + 5.6
    H(k, VK, 0, .7, zc + .5, 8.4, 9.4, 10.2, "goc.voi")
    phao(k, TR, 0, 9.9, zc + .5, 8.4, 10.2, .2, .4)
    for s in (-1, 1):
        H(k, VK, s * 6.7, .7, zc + .3, 4.6, 9.8, 10.2, "goc.voi")
        phao(k, TR, s * 6.7, 10.3, zc + .3, 4.6, 10.2, .22, .4)
        mai_ho(k, CM, s * 6.7, 10.7, zc + 2.6, 4.6, 5.6, 4, .1, noc=1.2, noc_d=1.6, bo=None if xa else TR, cong=.1)
        if not xa:
            lan_can_con_tien(k, s * 6.7 - .7, s * 6.7 + .7, 14.5, zc + 2.6, TR, .5, .3)
        if not xa:
            H(k, TR, s * 6.7, 10.7, zc + 5.3, 1.5, 1.9, .5, "goc.voi")  # cửa mái
            cua_vom(k, s * 6.7, 11, zc + 5.55, .7, 1.3, TR, .1, .08, 5, sang=.8, do=False)
            H(k, TR, s * 6.7, 12.6, zc + 5.3, 1.7, .5, .6, "goc.voi", tren=(.2, 1))
    # đầu hồi giữa có phù điêu
    with k.o("goc.voi"):
        k.them([(-3.4, 10.3, zf + .1), (3.4, 10.3, zf + .1), (2, 11.8, zf + .1), (0, 12.8, zf + .1), (-2, 11.8, zf + .1), (-3.4, 10.3, zf - .6), (3.4, 10.3, zf - .6), (2, 11.8, zf - .6), (0, 12.8, zf - .6), (-2, 11.8, zf - .6)],
               [[0, 1, 2, 3, 4], [1, 6, 7, 2], [2, 7, 8, 3], [3, 8, 9, 4], [4, 9, 5, 0]], TR)
        if not xa:
            for x, y, r in ((-1.3, 10.95, .45), (0, 11.3, .75), (1.3, 10.95, .45)):
                k.cau("#dccba2", x, y, zf + .1, r, r, .22, muc=1)
    # tháp đồng hồ
    z = zc + 1.6
    for y, w, h in ((10.3, 3.4, 4.2), (14.8, 2.7, 3.4), (18.5, 2, 2.6)):
        H(k, VK, 0, y, z, w, h, w, "goc.voi")
        phao(k, TR, 0, y + h, z, w, w, .16, .32)
        for m in range(4):
            with k.tai(0, 0, z, ry=m * V2):
                if y > 14 and y < 15:
                    with k.o("den.tron"):
                        k.them([(math.cos(a) * .85, y + 1.7 + math.sin(a) * .85, w / 2 + .05) for a in np.linspace(0, TAU, 8 if xa else 16, endpoint=False)], [list(range(8 if xa else 16))], "#f3ecd6")
                    if not xa:
                        with k.o("goc.voi"):
                            k.vanh(TR, 0, y + 1.7, w / 2 + .05, .95, .11, rx=V2, canh=16, ngang=4)
                        thanh(k, "#2c221c", (0, y + 1.7, w / 2 + .1), (0, y + 2.3, w / 2 + .1), .07, .04)
                        thanh(k, "#2c221c", (0, y + 1.7, w / 2 + .1), (.4, y + 1.6, w / 2 + .1), .06, .04)
                elif xa:
                    kinh(k, 0, y + h * .5, w / 2 + .04, w * .4, h * .6)
                else:
                    cua_vom(k, 0, y + .5, w / 2, w * .42, h * .72, TR, .16, .14, 6, sang=.7, do=False)
                if not xa:
                    H(k, TR, w / 2 - .1, y, w / 2 - .1, .4, h, .4, "goc.voi")
                    H(k, TR, w / 2, y + h + .3, w / 2, .35, .9, .35, "goc.voi", tren=(.2, .2))
    with k.o("goc.voi"):
        k.tien(TR, [(21.4, 1.0), (21.7, 1.1), (22.4, .95), (23, .55), (23.2, .35), (24, .3), (24.3, .1)], 6 if xa else 10, tam=(0, z))
    thanh(k, "#d9d6cc", (0, 24, z), (0, 28.4, z), .1)
    co_do(k, 0, 26.7, z, 2.4)
    # cửa: tầng trệt hành lang vòm, tầng trên cửa chớp
    if xa:
        kinh_ho_xa(k, 29.6, 9.2, 1, 8.4, 11, 2, 3, z=zc, ty=(.45, .65))
        for x in (-6.7, 0, 6.7):
            for y in (2.8, 6.9):
                kinh(k, x, y, zf + .1, 2, 2.8, 0, .7)
    else:
        for s in (-1, 1):
            for i in range(3):
                x = s * (10.1 + i * 1.95)
                cua_vom(k, x, .75, zc + 4.6, 1.15, 3.3, TR, .16, .16, 6, sang=.7)
                cua_vom(k, x, 5.2, zc + 4.6, .95, 2.6, TR, .15, .14, 6, chop=None, sang=.7)
                H(k, TR, x - .97, .7, zc + 4.7, .3, 7.9, .24, "goc.voi")
                H(k, TR, x, 4.95, zc + 4.75, 1.4, .2, .35, "goc.voi")
            for a in (-1, 1):
                H(k, TR, s * 6.7 + a * 2.05, .7, zc + 5.5, .42, 9.6, .24, "goc.voi")
            cua_vom(k, s * 6.7, .75, zc + 5.4, 1.7, 3.5, TR, .22, .2, 8, sang=.8)
            cua_vom(k, s * 6.7, 5.4, zc + 5.4, 1.6, 3.6, TR, .22, .2, 8, sang=.8)
            H(k, TR, s * 6.7, 5, zc + 5.9, 3, .2, 1, "goc.voi", day=True)
            lan_can_con_tien(k, s * 6.7 - 1.5, s * 6.7 + 1.5, 5.2, zc + 6.25, TR, .7, .32)
            with k.tai(s * 14.8, 0, zc, ry=s * V2):
                for u in (-3, 0, 3):
                    for y in (1, 5.2):
                        cua_vom(k, u, y, 0, 1.05, 2.8, TR, .15, .14, 5, sang=.6)
        for x in (-2.7, 0, 2.7):
            cua_vom(k, x, .75, zf, 1.8, 3.6, TR, .24, .24, 8, sang=.9)
            cua_vom(k, x, 5.3, zf, 1.5, 3.5, TR, .2, .2, 8, sang=.9)
        for x in (-4, -1.35, 1.35, 4):
            H(k, TR, x, .7, zf + .15, .45, 9, .35, "goc.voi")
        H(k, TR, 0, 4.95, zf + .6, 8.4, .2, 1.3, "goc.voi", day=True)
        lan_can_con_tien(k, -4.1, 4.1, 5.15, zf + 1.1, TR, .7, .36)
        with k.tai(0, 0, zc - 4.6, ry=P):
            for i in range(11):
                for y in (1.4, 5.3):
                    cua_so(k, -13.4 + i * 2.68, y + 1.2, 0, 1, 2.1, TR, sang=.5, o="goc.voi")
    for i in range(3):
        H(k, "#d2cabb", 0, 0, zf + .7 + (2 - i) * .35, 9 - i * .4, .2 * (i + 1), 1, "goc.da")
    # quảng trường: hồ sen tròn có đài phun, bốn bồn hoa, cây cảnh xén, đèn
    with k.o("goc.da"):
        k.tien("#cfc7b6", [(.1, 3.2), (.6, 3.25), (.66, 2.95), (.3, 2.85)], 10 if xa else 20, tam=(0, 7.4), dau=False)
    with k.o("goc.kinh"):
        k.tien("#4f8794", [(.42, 2.9), (.43, .05)], 10 if xa else 20, tam=(0, 7.4))
    with k.o("goc.da"):
        k.tien("#d8d1c2", [(.3, .5), (.9, .3), (1.4, .26), (1.5, 1.0), (1.62, 1.05), (1.6, .2), (2.2, .14), (2.3, .5), (2.4, .05)], 6 if xa else 12, tam=(0, 7.4))
    for i in range(0 if xa else 14):
        a = i * TAU / 14
        k.la("#d5859c" if i % 3 == 0 else "#527f4a", (math.sin(a) * 2, .48, 7.4 + math.cos(a) * 2), (math.sin(a * 3), .25, math.cos(a * 3)), .5, .5, "#e8b8c4" if i % 3 == 0 else "#7da564", .1, dot=2)
    for s in (-1, 1):
        for zz, d in ((3.2, 5.4), (11.2, 5.4)):
            if xa:
                H(k, "#5f8447", s * 9.2, 0, zz, 9, .7, d, "goc.co")
            else:
                bon_hoa(k, s * 9.2, zz, 9, d, y=.1, n=60)
                for q in (-3.3, 0, 3.3):  # cây xén tròn
                    k.tru("#6b5540", s * 9.2 + q, 1.1, zz, .09, .11, 1.3, 5)
                    with k.o("goc.co"):
                        k.cau("#557a42", s * 9.2 + q, 2.1, zz, .75, muc=1, lech=.12)
        for zz in ((-.4, 7.2, 14.2) if not xa else ()):
            thanh(k, "#3c4448", (s * 4, .1, zz), (s * 4, 3.4, zz), .12)
            with k.o("den"):
                for a in (-.4, 0, .4):
                    k.cau("#fff0cc", s * 4 + a, 3.4 + (.35 if a == 0 else 0), zz, .17, muc=1)
            thanh(k, "#3c4448", (s * 4 - .4, 3.2, zz), (s * 4 + .4, 3.2, zz), .06)
    xong(k)


# ===== NHÀ HÁT THÀNH PHỐ =====
def nha_hat(xa=False):
    """Nhà ở z -15..7, thềm và quảng trường tới z 15."""
    k = Khoi("sg-nha-hat" + ("-xa" if xa else ""))
    VK, TR, NG = "#e6d5b8", "#f1ebde", "#8b5548"
    H(k, "#bcb4a4", 0, 0, 0, 31, .12, 30.4, "goc.gach-san")
    H(k, "#cfc7b8", 0, .1, -4.4, 17.6, 1.3, 21, "goc.da")
    H(k, VK, 0, 1.4, -5, 15.4, 8.6, 18.6, "goc.voi")
    phao(k, TR, 0, 9.8, -5, 15.4, 18.6, .25, .45)
    phao(k, TR, 0, 5.4, -5, 15.4, 18.6, .1, .24)
    mai_ho(k, NG, 0, 10.25, -6.6, 14.6, 15, 3.2, .1, noc=6, noc_d=8, bo=None if xa else "#b9a08c")
    H(k, VK, 0, 10.2, -10.6, 11.4, 5.4, 6, "goc.voi")  # hộp sân khấu
    phao(k, TR, 0, 15.6, -10.6, 11.4, 6, .2, .35)
    mai_ho(k, NG, 0, 15.95, -10.6, 11.4, 6, 1.6, .1, bo=None if xa else "#b9a08c")
    # mặt tiền: vòm lớn lõm sâu giữa hai trụ
    zf = 4.3
    for s in (-1, 1):
        H(k, VK, s * 6.15, 1.4, zf + .5, 3.1, 9.6, 1.6, "goc.voi")
        phao(k, TR, s * 6.15, 11, zf + .5, 3.1, 1.6, .2, .4)
        H(k, TR, s * 6.15, 11.4, zf + .5, 1.6, 1.1, 1, "goc.voi", tren=(.5, .5))
        with k.o("goc.voi"):
            k.cau(TR, s * 6.15, 12.9, zf + .5, .45, muc=1)
    R, yc = 4.6, 7.9
    n = 8 if xa else 16
    aa = np.linspace(0, P, n + 1)
    with k.o("goc.voi"):
        tren_ = lambda x: 11.4 + 1.6 * max(0, 1 - (x / 4.6) ** 2)  # noqa: E731  diềm cong
        zt = zf + 1.3
        for a, b in zip(aa, aa[1:]):
            x0, y0, x1, y1 = R * math.cos(a), yc + R * math.sin(a) * .8, R * math.cos(b), yc + R * math.sin(b) * .8
            mat(k, VK, (x0, y0, zt), (x0, tren_(x0), zt), (x1, tren_(x1), zt), (x1, y1, zt))
            mat(k, TR, (x0, y0, zt - 1.3), (x0, y0, zt), (x1, y1, zt), (x1, y1, zt - 1.3))
            mat(k, TR, (x0, tren_(x0), zt), (x0, tren_(x0), zt - 1.3), (x1, tren_(x1), zt - 1.3), (x1, tren_(x1), zt))
            if not xa:
                thanh(k, TR, (x0 * 1.02, y0 + .12, zt + .05), (x1 * 1.02, y1 + .12, zt + .05), .3, .16)
                thanh(k, TR, (x0, tren_(x0), zt), (x1, tren_(x1), zt), .26, .3)
        # nền vòm lõm
        k.them([(R * math.cos(a), yc + R * math.sin(a) * .8, zt - 1.18) for a in aa], [list(range(n + 1))], "#d8b98e")
        H(k, "#d9c4a0", 0, 1.4, zt - 1.4, 9.2, 6.5, .4)
    if xa:
        kinh(k, 0, 3.4, zt - 1.15, 7, 3.6, 0, 1)
        kinh(k, 0, 8.6, zt - 1.15, 5, 2.6, 0, 1)
        kinh_ho_xa(k, 15.4, 18.6, 1.8, 9.4, 0, 2, 5, z=-5, ty=(.4, .6))
    else:
        for x in (-3, 0, 3):  # cửa vào, cửa sổ sau vòm
            cua_vom(k, x, 1.45, zt - 1.18, 1.7, 3.5, TR, .2, .16, 7, sang=1, mk=("#6a4a34",))
            cua_vom(k, x * .82, 6.6, zt - 1.18, 1.4, 2.6 if x else 3.2, TR, .18, .14, 7, sang=1, mk=("#9a7a4e",))
        H(k, TR, 0, 5.75, zt - .65, 9.2, .25, 1.2, "goc.voi", day=True)
        lan_can_con_tien(k, -4.5, 4.5, 6, zt - .4, TR, .7, .4)
        for x in (-4.1, -1.5, 1.5, 4.1):  # cột đôi đỡ ban công
            with k.o("goc.voi"):
                k.tru(TR, x, 3.55, zt - .5, .2, .25, 4.2, 9)
                H(k, TR, x, 1.4, zt - .5, .6, .25, .6)
                H(k, TR, x, 5.5, zt - .5, .6, .25, .6)
        for s in (-1, 1):  # tượng nữ thần đội vòm, hốc cửa hai trụ
            with k.o("goc.da"):
                k.tien("#e9e3d6", [(6, .4), (7, .3), (7.6, .22), (8, .3), (8.25, .12)], 9, tam=(s * 4.25, zt + .15))
                k.cau("#e9e3d6", s * 4.25, 8.5, zt + .15, .2, muc=1)
                k.ong("#e9e3d6", [(s * 4.25, 8.05, zt + .15), (s * 3.85, 8.6, zt + .2), (s * 3.95, 9.1, zt + .1)], .08, 5)
                H(k, TR, s * 4.25, 5.6, zt + .1, 1, .4, .8)
            cua_vom(k, s * 6.15, 1.9, zt, 1.2, 3, TR, .18, .16, 6, sang=.8)
            cua_vom(k, s * 6.15, 6.4, zt, 1.1, 2.7, TR, .18, .16, 6, sang=.8)
            for a in (-1.25, 1.25):
                H(k, TR, s * 6.15 + a, 1.4, zt + .08, .32, 9.4, .22, "goc.voi")
            with k.tai(s * 7.7, 0, -5, ry=s * V2):
                for i in range(6):
                    u = -7.6 + i * 3
                    cua_vom(k, u, 1.9, 0, 1.3, 3, TR, .17, .14, 6, sang=.7)
                    cua_vom(k, u, 6.2, 0, 1.2, 2.8, TR, .17, .14, 6, sang=.7)
                    H(k, TR, u + 1.5, 1.4, .08, .4, 8.4, .25, "goc.voi")
        with k.o("goc.voi"):  # đàn lia trên đỉnh
            k.vanh(TR, 0, 13.7, zt - .2, .45, .09, rx=V2, canh=12, ngang=4)
            H(k, TR, 0, 12.8, zt - .2, .8, .5, .5)
        with k.tai(0, 0, -14.3, ry=P):
            for x in (-5, -2.5, 0, 2.5, 5):
                cua_so(k, x, 3.6, 0, 1.2, 2.2, TR, sang=.4, o="goc.voi")
                cua_so(k, x, 8, 0, 1.2, 1.8, TR, sang=.4, o="goc.voi")
    # thềm cao, bồn hoa, đèn
    for i in range(7):
        H(k, "#cfc7b8", 0, 0, 6 + (6 - i) * .42 / 1, 12.4, .2 * (i + 1), .9, "goc.da")
    for s in (-1, 1):
        H(k, "#d8d1c2", s * 6.6, 0, 7.3, .7, 1.5, 3.4, "goc.da")
        if xa:
            H(k, "#5f8447", s * 11.6, 0, 9, 6, .7, 6, "goc.co")
            H(k, "#5f8447", s * 11.8, 0, -4, 4, .7, 18, "goc.co")
            continue
        bon_hoa(k, s * 11.4, 11, 6.4, 6, y=.1, n=46)
        bon_hoa(k, s * 11.8, -4, 4.4, 17, y=.1, n=50)
        for zz in (-10, -4, 2):
            with k.o("goc.co"):
                k.cau("#4f7440", s * 11.8, 1.5, zz, 1.05, 1.2, 1.05, muc=1, lech=.1)
        for x, zz in ((s * 6.6, 8.5), (s * 6.6, 13.6)):
            y = 1.5 if zz < 9 else .1
            thanh(k, "#3c4448", (x, y, zz), (x, y + 2.7, zz), .12)
            with k.o("den"):
                for a in (-.36, 0, .36):
                    k.cau("#fff0cc", x + a, y + 2.7 + (.3 if a == 0 else 0), zz, .17, muc=1)
    xong(k)


# ===== THÁP BITEXCO: vỏ búp sen, sân đỗ trực thăng ở y = 3.2 + 92*.72 + .3 =====
def bitexco(xa=False):
    k = Khoi("sg-bitexco" + ("-xa" if xa else ""))
    H(k, "#c9ccc8", 0, 0, 0, 25.6, .5, 25.6, "goc.da")
    H(k, "#aeb6b6", 0, .5, 0, 24.4, 9, 24.4, "goc.da")
    for y in (.6, 3.6, 6.6, 9.3):
        H(k, "#dfe2df", 0, y, 0, 25.2, .3, 25.2, "goc")
    for m in range(4):
        with k.tai(0, 0, 0, ry=m * V2):
            for i in range(4 if xa else 10):
                n = 4 if xa else 10
                for y in (2.25, 5.25, 8.1) if not xa else (5,):
                    kinh(k, -12 + (i + .5) * 24 / n, y, 12.26, 24 / n * .94, 2.5 if not xa else 8, 0, .8, KINH_X)
            if not xa:
                H(k, "#dfe2df", 0, 3.3, 12.9, 7, .25, 1.6, "goc", day=True)
    T0, Hh = 9.6, 88.0
    tang, canh = (11, 12) if xa else (44, 28)
    def vong(t):
        r = 9.9 * (.86 + .16 * math.sin(min(1, t * 1.9) * P)) * (1 - .30 * t ** 1.7) * (1 - .62 * max(0, (t - .62) / .38) ** 2.1)
        dz = -4.2 * max(0, t - .45) ** 1.4
        a = np.linspace(0, TAU, canh, endpoint=False) + TAU / canh / 2
        c, s = np.sin(a), np.cos(a)
        e = 2.6
        x = np.sign(c) * np.abs(c) ** (2 / e) * r * 1.0
        z = np.sign(s) * np.abs(s) ** (2 / e) * r * .92 + dz
        # đỉnh vát chéo: phía sau cao hơn phía sân đỗ, thành mũi búp sen
        y = T0 + t * Hh - max(0, t - .72) * 26 * (z - dz + r) / (2 * r + 1e-6) * min(1, r / 4 + .3)
        return np.stack([x, y, z], 1)
    G = [vong(i / tang) for i in range(tang + 1)]
    for i in range(tang):
        A, B = G[i], G[i + 1]
        M = A + (B - A) * .82
        for j in range(canh):
            q = (j + 1) % canh
            with k.o("den.kinh" if rng.random() < .38 else "goc.kinh"):
                k.them([A[j], A[q], M[q], M[j]], [[0, 1, 2, 3]], KINH_X[(i // 3 + j * 3 + rng.integers(2)) % 4])
        ra = np.array([1.025, 1, 1.025])
        t = np.array([0, 0, A[:, 2].mean()])
        N0, N1 = (M - t) * ra + t, (B - t) * ra + t
        with k.o("goc"):
            k.them(np.concatenate([M, N0, N1, B]), [[a * canh + j, a * canh + (j + 1) % canh, (a + 1) * canh + (j + 1) % canh, (a + 1) * canh + j] for a in range(3 if not xa else 0) for j in range(canh)] if not xa else [[canh + j, canh + (j + 1) % canh, 2 * canh + (j + 1) % canh, 2 * canh + j] for j in range(canh)], "#cdd3d4")
    k.them(G[-1], [list(range(canh))], "#cdd3d4")
    with k.o("goc"):  # hai gân dọc ôm búp sen, mũi chóp
        for s in (-1, 1):
            j = int(round((s * P * .30 % TAU) / TAU * canh - .5)) % canh
            for a, b in zip(G[::1 if xa else 2], G[1 if xa else 2::1 if xa else 2]):
                thanh(k, "#e6e9e8", a[j] * (1.03, 1, 1.03), b[j] * (1.03, 1, 1.03), .5, .4)
        dinh = G[-1]
        z = dinh[:, 2].min()
        thanh(k, "#e6e9e8", (0, dinh[:, 1].max() - 2, z + .8), (0, T0 + Hh + 9, z + 1.2), .35)
    # sân đỗ trực thăng
    y = 3.2 + 92 * .72
    n = 14 if xa else 32
    with k.o("goc"):
        k.tien("#c3cacb", [(y - 5.4, 2.2, 2.0, 0, 4.6), (y - 3, 4.4, 4.2, 0, 7), (y - 1.1, 7.2, 7, 0, 10.6), (y - .5, 8.2, 8.2, 0, 11.5), (y + .3, 8.4, 8.4, 0, 11.5)], n, dau=False)
    with k.o("goc.be-tong"):
        k.tien("#5e7168", [(y + .3, 8.4), (y + .31, .02)], n, tam=(0, 11.5), dau=False)
    with k.o("goc"):
        if not xa:
            k.vanh("#e3b93c", 0, y + .32, 11.5, 5.6, .14, canh=32, ngang=3).vanh("#ece9df", 0, y + .32, 11.5, 7.7, .1, canh=32, ngang=3)
        for x, z, w, d in ((-1.5, 0, .6, 4.4), (1.5, 0, .6, 4.4), (0, 0, 2.4, .6)):
            H(k, "#f0ede2", x, y + .3, 11.5 + z, w, .04, d)
        if not xa:
            for i in range(12):  # lưới an toàn, đèn mép
                a = i * TAU / 12
                with k.o("den"):
                    k.cau("#9fe0a8", math.sin(a) * 8.3, y + .36, 11.5 + math.cos(a) * 8.3, .12, muc=1)
            for i in range(24):
                a, b = i * TAU / 24, (i + .9) * TAU / 24
                mat(k, "#8a9496", (math.sin(a) * 8.4, y, 11.5 + math.cos(a) * 8.4), (math.sin(b) * 8.4, y, 11.5 + math.cos(b) * 8.4), (math.sin(b) * 9.3, y + .22, 11.5 + math.cos(b) * 9.3), (math.sin(a) * 9.3, y + .22, 11.5 + math.cos(a) * 9.3))
    xong(k, ao=3, dam=.45, tia=8)


# ===== THÁP DÁNG LANDMARK 81: bó ống vuông so le, đỉnh 120 m =====
def landmark(xa=False):
    k = Khoi("sg-landmark" + ("-xa" if xa else ""))
    H(k, "#c4bdae", 0, 0, 0, 30.6, .3, 30.6, "goc.gach-san")
    H(k, "#a9afae", 0, .3, 0, 27, 8.4, 27, "goc.da")
    for y in (4, 8.5):
        H(k, "#dcdcd4", 0, y, 0, 27.8, .4, 27.8, "goc.da")
    for m in range(4):
        with k.tai(0, 0, 0, ry=m * V2):
            n = 5 if xa else 12
            for i in range(n):
                for y, h in ((2.2, 3.3), (6.5, 3.6)) if not xa else ((4.3, 7),):
                    kinh(k, -13 + (i + .5) * 26 / n, y, 13.56, 26 / n * .86, h, 0, .85, KINH_X)
            if not xa:
                H(k, "#8a7a5c", 0, 3.6, 14.5, 9, .3, 2.4, "goc", day=True)
                for s in (-1, 1):
                    bon_hoa(k, s * 9.8, 14.5, 6, 1.1, y=.2, n=9)
    W = 4.2
    C = np.array([[52, 66, 74, 60, 46], [70, 88, 98, 84, 64], [78, 102, 112, 104, 80], [62, 82, 100, 90, 72], [44, 58, 76, 68, 54]], float)
    Y0, tg = 8.9, (12.0 if xa else 3.6)
    cao = lambda i, j: C[i, j] if 0 <= i < 5 and 0 <= j < 5 else Y0  # noqa: E731
    for i in range(5):
        for j in range(5):
            x, z, h = (i - 2) * W, (j - 2) * W, C[i, j]
            for m, (di, dj) in enumerate(((0, 1), (1, 0), (0, -1), (-1, 0))):
                h0 = cao(i + di, j + dj)
                if h0 >= h:
                    continue
                with k.tai(x, 0, z, ry=m * V2):
                    r = max(1, round((h - h0) / tg))
                    d = (h - h0) / r
                    for q in range(r):
                        y = h0 + q * d
                        if xa:
                            kinh(k, 0, y + d / 2, W / 2, W, d, 0, .4, KINH_X)
                            continue
                        for u in (-1, 1):
                            kinh(k, u * W / 4, y + d / 2, W / 2, W / 2, d, 0, .42, KINH_X)
                        if q % 2 == 0:
                            with k.o("goc"):
                                tam(k, "#b9c0bf", 0, y + .16, W / 2 + .05, W, .32)
                    with k.o("goc"):
                        for u in (-W / 2 + .12, W / 2 - .12) if not xa else ():
                            thanh(k, "#d5d5cb", (u, h0, W / 2 + .1), (u, h + .7, W / 2 + .1), .26, .3)
                        if not xa:
                            thanh(k, "#aeb5b4", (0, h0, W / 2 + .06), (0, h, W / 2 + .06), .1, .14)
                        thanh(k, "#d5d5cb", (-W / 2, h + .35, W / 2), (W / 2, h + .35, W / 2), .3, .8)
            H(k, "#8f9694", x, h - .1, z, W, .12, W, "goc.be-tong")
            if not xa and h < 90 and (i + j) % 2 == 0:
                H(k, "#a4a9a5", x, h, z, 1.8, .9, 1.6, "goc.ton")
    with k.o("goc"):  # vương miện và cột thu lôi
        for w, y0, y1 in ((3, 112, 116), (2, 116, 119)):
            H(k, "#cfd2cc", 0, y0, 0, w, y1 - y0, w)
            with k.o("den"):
                for m in range(4):
                    tam(k, "#f3e6bd", math.sin(m * V2) * (w / 2 + .03), (y0 + y1) / 2, math.cos(m * V2) * (w / 2 + .03), w * .5, (y1 - y0) * .8, m * V2)
        k.tien("#dcdcd4", [(119, .5), (124, .28), (131, .05)], 6, dau=False)
    with k.o("den"):
        k.cau("#ff5a44", 0, 131, 0, .3, muc=1)
    xong(k, ao=3, dam=.5, tia=8)


# ===== CAO ỐC =====
def mai_ky_thuat(k, W, D, y, xa, ds=1):
    """Lan can mái, tum thang, giàn lạnh, bồn nước, ống gió."""
    for s in (-1, 1):
        H(k, "#b7b3a8", s * (W / 2 - .15), y, 0, .3, 1.1, D, "goc.be-tong")
        H(k, "#b7b3a8", 0, y, s * (D / 2 - .15), W, 1.1, .3, "goc.be-tong")
    H(k, "#c2beb2", -W * .18, y, 0, W * .3, 3, D * .4, "goc.voi")
    if xa:
        return
    H(k, "#a7a397", -W * .18, y + 3, 0, W * .33, .25, D * .45, "goc.be-tong")
    for i in range(3):
        x = W * .14 + i * 2.2
        if x + 1 > W / 2 - .4:
            break
        H(k, "#c9ccc8", x, y + .3, -D * .22, 1.7, 1.5, 1.7, "goc.ton")
        k.them([(x + math.cos(a) * .6, y + 1.82, -D * .22 + math.sin(a) * .6) for a in np.linspace(0, TAU, 8, endpoint=False)][::-1], [list(range(8))], "#3f474a")
        bon_nuoc(k, x, y, D * .22, 0, 1.5)
    thanh(k, "#9aa09f", (-W * .18, y + 3, 0), (-W * .18, y + 7, 0), .14)


def thap_kinh(xa=False):
    """Tháp văn phòng vỏ kính, box 20x20x60: góc vát, gờ dọc, hai khối so le."""
    k = Khoi("sg-thap-kinh" + ("-xa" if xa else ""))
    H(k, "#bab6aa", 0, 0, 0, 19.8, .4, 19.8, "goc.da")
    H(k, "#c6c3b8", 0, .4, 0, 18.8, 6.4, 18.8, "goc.da")
    def khoi(W, D, y0, y1, x=0, z=0):
        n = max(1, round((y1 - y0) / (3.5 if not xa else 9)))
        d = (y1 - y0) / n
        H(k, "#7d8a8e", x, y0, z, W - .1, y1 - y0, D - .1, "goc")
        for m in range(4):
            L, xx = (W, D / 2) if m % 2 == 0 else (D, W / 2)
            c = max(2, round(L / (1.9 if not xa else 5)))
            with k.tai(x, 0, z, ry=m * V2):
                for j in range(n):
                    for i in range(c):
                        kinh(k, -L / 2 + (i + .5) * L / c, y0 + (j + .5) * d + .12, xx + .02, L / c * .95, d - .35, 0, .45, KINH_X)
                    if not xa:
                        with k.o("goc"):
                            thanh(k, "#c7cbc8", (-L / 2, y0 + j * d, xx + .08), (L / 2, y0 + j * d, xx + .08), .2, .28)
                for i in range(0 if xa else c + 1):
                    with k.o("goc"):
                        thanh(k, "#c7cbc8", (-L / 2 + i * L / c, y0, xx + .12), (-L / 2 + i * L / c, y1 + .4, xx + .12), .1, .3)
    khoi(16.4, 16.4, 6.8, 48)
    khoi(12.4, 17.2, 6.8, 57)
    H(k, "#9a9f9c", 0, 48, 0, 16.4, .15, 16.4, "goc.be-tong")
    for m in range(4):  # sảnh hai tầng cao, cột
        with k.tai(0, 0, 0, ry=m * V2):
            for i in range(3 if xa else 7):
                n = 3 if xa else 7
                kinh(k, -9 + (i + .5) * 18 / n, 3.4, 9.44, 18 / n * .86, 5.2, 0, .9, KINH_X)
            if not xa:
                for i in range(8):
                    H(k, "#d6d3c8", -9 + i * 18 / 7, .4, 9.5, .5, 6.4, .5, "goc.da")
    H(k, "#5f6668", 0, 4.4, 10, 8, .3, 2, "goc", day=True)
    with k.tai(0, 57, 0):
        mai_ky_thuat(k, 12.4, 17.2, 0, xa)
    if not xa:
        for s in (-1, 1):  # vườn mái chỗ giật cấp
            with k.o("goc.co"):
                H(k, "#5f8447", s * 7.1, 48.1, 0, 1.4, .7, 13)
        for s in (-1, 1):
            bon_hoa(k, s * 7.4, 9.7 - .1, 3.6, .8, y=.3, n=6)
    thanh(k, "#b9493c", (0, 60, 0), (0, 70, 0), .22)
    xong(k, ao=2.6, dam=.5, tia=8)


def van_phong(xa=False):
    """Toà văn phòng 23x16x46: băng cửa ngang, lam che nắng, khối lõi đá."""
    k = Khoi("sg-van-phong" + ("-xa" if xa else ""))
    H(k, "#b7b0a2", 0, 0, 0, 23, .4, 16, "goc.da")
    H(k, "#cfc8b8", 0, .4, 0, 20.6, 44, 13.4, "goc.voi")
    H(k, "#a08f78", -7.6, .4, .2, 4.4, 47, 14.2, "goc.da")
    n = 12
    for j in range(n):
        y = 5 + j * 3.3
        if xa:
            if j % 2 == 0:
                H(k, "#ddd8ca", 2.4, y - .3, 0, 16.6, .8, 14.8, "goc.voi")
                kinh(k, 2.4, y + 3.2, 6.75, 16, 4.6, 0, .5, KINH_X), kinh(k, 2.4, y + 3.2, -6.75, 16, 4.6, P, .5, KINH_X)
                kinh(k, 10.35, y + 3.2, 0, 12.6, 4.6, V2, .5, KINH_X)
            continue
        H(k, "#ddd8ca", 2.4, y - .25, 0, 16.6, .75, 14.8, "goc.voi", day=True)
        for m in (0, 1, 2):
            with k.tai(2.4 if m != 1 else 0, 0, 0, ry=m * V2):
                L, xx, c = (15.8, 6.72, 7) if m != 1 else (13, 10.32, 5)
                for i in range(c):
                    kinh(k, -L / 2 + (i + .5) * L / c, y + 1.75, xx, L / c * .95, 2.5, 0, .5, KINH_X)
                    if m != 1:  # lam đứng
                        thanh(k, "#b8b3a4", (-L / 2 + i * L / c, y + .4, xx + .45), (-L / 2 + i * L / c, y + 3.1, xx + .45), .12, .6)
                thanh(k, "#8f9694", (-L / 2, y + 1.1, xx + .5), (L / 2, y + 1.1, xx + .5), .06)
        if j % 2:
            kinh(k, -7.6, y + 1.6, 7.33, 1.4, 2, 0, .6)
    H(k, "#d6d0c0", 1.6, 44.4, 0, 18, .3, 14.4, "goc.voi")
    with k.tai(1.8, 44.6, 0):
        mai_ky_thuat(k, 17, 13.6, 0, xa)
    for i in range(1 if xa else 6):
        kinh(k, 2.4 if xa else -4.6 + i * 2.6, 2.4, 6.75, 15 if xa else 2.4, 3.6, 0, .95, KINH_X)
    if not xa:
        H(k, "#6d6457", 2, 4, 7.6, 10, .3, 2.2, "goc", day=True)
        for x in (-2.6, 6.6):
            k.tru("#c9c3b4", x, 2.2, 8.2 - .6, .28, .28, 3.8, 10)
        for i in range(7):  # khe đá lõi thang
            tam(k, "#7e705d", -7.6, 5 + i * 6, 7.32, 4.4, .1)
        bon_hoa(k, 8.6, 7.4, 4, .8, y=.1, n=8)
    xong(k, ao=2.6, dam=.55, tia=8)


def khach_san(xa=False):
    """Khách sạn 25x14x36: ban công so le, đế vòm kiểu Pháp, mái vòm góc."""
    k = Khoi("sg-khach-san" + ("-xa" if xa else ""))
    VK, TR = "#dccfb6", "#efe9da"
    H(k, "#b7b0a2", 0, 0, 0, 25, .3, 14, "goc.da")
    H(k, VK, 0, .3, -.5, 23.4, 33, 11.6, "goc.voi")
    H(k, "#c8ba9f", 0, .3, -.3, 24, 5.4, 12.6, "goc.da")
    phao(k, TR, 0, 5.6, -.3, 24, 12.6, .2, .4)
    phao(k, TR, 0, 29.6, -.5, 23.4, 11.6, .3, .45)
    phao(k, TR, 0, 33.2, -.5, 23.4, 11.6, .5, .6)
    for s in (-1, 1):
        H(k, TR, s * 11.2, 5.8, 4.7, 1.4, 27.4, 1.3, "goc.voi")
        H(k, TR, s * 3.6, 5.8, 4.8, .8, 27.4, 1.1, "goc.voi")
    for j in range(8):
        y = 6.2 + j * 3
        if j == 7:
            y = 30.1
        for m in (0, 2):
            with k.tai(0, 0, -.5, ry=m * V2):
                for i in range(7):
                    x = -9.45 + i * 3.15 if abs(i - 3) else 0
                    if xa:
                        if j % 2 == 0:
                            kinh(k, x, y + 2.9, 5.84, 1.9, 4.4, 0, .5)
                        continue
                    if m == 0:
                        kinh(k, x, y + 1.25, 5.83, 1.9, 2.35, 0, .55)
                        thanh(k, "#e4dcc8", (x, y + .1, 5.86), (x, y + 2.4, 5.86), .08, .06)
                        H(k, TR, x, y - .15, 6.45, 2.5, .2, 1.3, "goc.voi", day=True)
                        lan_can(k, x - 1.2, x + 1.2, y + .05, 7.05, "#4a4f50", .95, .34)
                        if (i * 5 + j * 3) % 7 < 2:
                            day_la(k, x + .5, y + .5, 6.95, 5, "#4c7a3c", "#86ad58", .4, .5, .3)
                    else:
                        cua_so(k, x, y + 1.4, 5.8, 1.5, 1.6, TR, sang=.5, o="goc.voi")
        for s in (-1, 1):
            with k.tai(s * 11.7, 0, -.5, ry=s * V2):
                for u in (-3, 0, 3) if not xa else (0,):
                    if xa:
                        if j % 2 == 0:
                            kinh(k, 0, y + 2.9, .04, 6, 3, 0, .5)
                    else:
                        cua_so(k, u, y + 1.4, 0, 1.3, 1.7, TR, sang=.5, o="goc.voi")
    for i in range(7):  # đế vòm
        x = -9.9 + i * 3.3
        if xa:
            kinh(k, x, 2.5, 6.04, 2, 3.8, 0, .9)
        else:
            cua_vom(k, x, .4, 6, 2.1, 4.5, TR, .24, .22, 8, sang=.95)
    H(k, "#7c3b30", 0, 4.2, 7, 7, .22, 2.6, "goc.vai", day=True)
    H(k, "#b08a48", 0, 3.95, 7.6 + .7, 7.05, .4, .06)
    if not xa:
        for x in (-3.2, 3.2):
            k.tru("#b08a48", x, 2.1, 8.1, .09, .09, 4.1, 8)
        for s in (-1, 1):
            bon_hoa(k, s * 7.6, 6.7, 5, .7, y=.2, n=8)
    with k.tai(0, 33.8, -.5):
        mai_ky_thuat(k, 23, 11, 0, xa)
    for s in (-1, 1):  # hai chòi mái mansard ở góc trước
        H(k, VK, s * 9.4, 33.8, 2.6, 4.2, 2.4, 4.6, "goc.voi")
        mai_ho(k, "#6f7672", s * 9.4, 36.2, 2.6, 4.2, 4.6, 2.6, .2, noc=1.4, noc_d=1.6, tren="goc.ton", cong=.1)
        if not xa:
            cua_vom(k, s * 9.4, 34.1, 4.9, 1.3, 1.9, TR, .16, .12, 6, sang=.8)
    H(k, "#6d3a2c", 0, 34.2, 5.3, 9, 1.8, .3)
    with k.o("den.tron"):
        for i in range(5):
            tam(k, "#f3d79a", -3.2 + i * 1.6, 35.1, 5.47, .9, .9)
    xong(k, ao=2, dam=.6, tia=8)


def chung_cu(xa=False):
    """Chung cư 26x11x33: logia sâu, ban công lộn xộn đồ đạc, dây phơi, cục nóng. Tường nhuộm màu."""
    k = Khoi("sg-chung-cu" + ("-xa" if xa else ""))
    H(k, "#b3ac9e", 0, 0, 0, 26, .3, 11, "goc.be-tong")
    H(k, "#ffffff", 0, .3, 0, 25, 32, 8 if not xa else 8, "tuong.voi")
    for s in (-1, 1):
        H(k, "#ffffff", s * 12.7, .3, 0, .4, 32.6, 10.6, "tuong.voi")
        for x in (-8.4, -4.2, 0, 4.2, 8.4):
            H(k, "#f4f2ea", x, 3.4, s * 4.7, .24, 29.2, 1.4, "tuong.voi")
    DO = ("#a8483c", "#e4dfd2", "#47718c", "#c9a045", "#6d5a84", "#577a56")
    for t in range(10):
        y = 3.3 + t * 2.95
        for m in (0, 2):
            with k.tai(0, 0, 0, ry=m * V2):
                H(k, "#d2ccbe", 0, y - .1, 4.75, 25.2, .22, 1.5, "goc.be-tong", day=True)
                H(k, "#ffffff", 0, y + .1, 5.38, 25.2, .55 if (t % 2) else .85, .12, "tuong.voi")
                for i in range(6):
                    x = -10.6 + i * 4.23
                    if xa:
                        if t % 2 == 0:
                            kinh(k, x, y + 1.6, 4.04, 3.4, 2, 0, .5)
                        continue
                    kinh(k, x - .8, y + 1.25, 4.03, 1.5, 2.3, 0, .55)
                    kinh(k, x + .95, y + 1.55, 4.03, 1.3, 1.4, 0, .5)
                    r = rng.random()
                    if t % 2:
                        thanh(k, "#5b6468", (x - 2, y + 1.0, 5.4), (x + 2, y + 1.0, 5.4), .05)
                    if r < .3:  # quần áo phơi
                        for q in range(4):
                            tam(k, DO[rng.integers(6)], x - 1.2 + q * .65, y + 1.6, 5.15, .46, .75)
                    elif r < .5:
                        dieu_hoa(k, x + .9, y + .55, 4.95)
                    elif r < .68:  # khung sắt
                        for q in range(8):
                            tam(k, "#6d7678", x - 1.8 + q * .52, y + 1.7, 5.42, .035, 2)
                        thanh(k, "#6d7678", (x - 1.9, y + 2.65, 5.42), (x + 1.9, y + 2.65, 5.42), .05)
                    elif r < .85:
                        day_la(k, x, y + .8, 5.35, 6, "#4c7a3c", "#86ad58", .45, 1.2, .3)
                    else:  # mái che bạt
                        with k.o("goc.vai"):
                            c = DO[rng.integers(6)]
                            mat(k, c, (x - 1.9, y + 2.1, 6.0), (x + 1.9, y + 2.1, 6.0), (x + 1.9, y + 2.7, 5.4), (x - 1.9, y + 2.7, 5.4))
        for s in (-1, 1):
            for z in (-2.4, 2.4):
                if not xa:
                    with k.tai(s * 12.9, 0, z, ry=s * V2):
                        cua_so(k, 0, y + 1.5, 0, 1.1, 1.2, "#cfc9ba", sang=.5)
                elif t % 3 == 0:
                    kinh(k, s * 12.94, y + 3, z, 1.2, 5, s * V2, .5)
    for i in range(6):  # tầng trệt cửa hàng
        for m in (0, 2):
            with k.tai(0, 0, 0, ry=m * V2):
                x = -10.6 + i * 4.23
                with k.o("goc.ton" if i % 3 == 1 else "den.kinh"):
                    tam(k, "#8c9698" if i % 3 == 1 else "#8f8264", x, 1.6, 4.06, 3.5, 2.5)
                if not xa:
                    H(k, ("#7c3b30", "#3c5f5a", "#a07c3a", "#41586c")[(i + m) % 4], x, 2.45, 5.5, 3.7, .6, .14)
    H(k, "#8b8f88", 0, 32.2, 0, 25, .2, 10, "goc.be-tong")
    with k.tai(0, 32.3, 0):
        mai_ky_thuat(k, 25.4, 10.6, 0, xa)
        if not xa:
            for x in (-11, -9):
                bon_nuoc(k, x, 0, 2, V2, 1.6)
            H(k, "#8d5a48", 7.6, 2.4, 0, 6, .12, 5, "goc.ton", rz=.06, day=True)
            for a in (-2.7, 2.7):
                for b in (-2.2, 2.2):
                    thanh(k, "#6d7678", (7.6 + a, 0, b), (7.6 + a, 2.4, b), .08)
    xong(k, ao=2, dam=.6, tia=8)


def benh_vien(xa=False):
    """Bệnh viện 26x12x14: khối trắng xanh, sảnh cấp cứu, chữ thập đỏ sáng đêm."""
    k = Khoi("sg-benh-vien" + ("-xa" if xa else ""))
    TR, X = "#e4e6e0", "#6f9c98"
    H(k, "#b9b4a8", 0, 0, 0, 26.6, .3, 13.4, "goc.gach-san")
    H(k, TR, 0, .3, -.4, 25, 12.6, 10.4, "goc.voi")
    H(k, X, 8.6, .3, 0, 6.4, 15, 11.4, "goc.voi")
    H(k, "#cfd4cf", -12.4, .3, 0, .8, 13.4, 11.4, "goc.voi")
    for t in range(4):
        y = .5 + t * 3.2
        for m in (0, 2):
            with k.tai(0, 0, -.4, ry=m * V2):
                q = 1 if m == 0 else -1
                if t:
                    H(k, "#d2d6d0", -3.6 * q, y - .15, 5.5, 17.6, .25, .9, "goc.voi", day=True)
                for i in range(6):
                    x = q * (-10.7 + i * 2.85)
                    if m == 0 and t == 0 and i in (1, 2, 3):
                        continue
                    if xa:
                        if t % 2 == 0:
                            kinh(k, x, y + 3, 5.24, 1.9, 4.4, 0, .75)
                    else:
                        cua_so(k, x, y + 1.7, 5.2, 2.0, 1.6, "#c7ccc6", do=2, sang=.75, mk=KINH_X)
                        if t and (i + t) % 3 == 0:
                            dieu_hoa(k, x + 1.0, y, 5.5)
        if not xa:
            for u in (-1.6, 0, 1.6):
                kinh(k, 8.6 + u, y + 1.8, 5.74, 1.45, 2.7, 0, .85, KINH_X)
            for s in (-1, 1):
                with k.tai(s * (11.8 if s > 0 else 12.8), 0, -.3, ry=s * V2):
                    for u in (-3, 0, 3):
                        cua_so(k, u, y + 1.7, 0, 1.4, 1.5, "#c7ccc6", sang=.7, mk=KINH_X)
    if xa:
        kinh(k, 8.6, 7, 5.75, 4.4, 12, 0, .9, KINH_X)
    # sảnh cấp cứu
    H(k, TR, -5.2, 3.6, 7.2 - .4, 10, .5, 4, "goc.voi", day=True)
    H(k, "#a8372e", -5.2, 3.68, 8.82, 9.6, .34, .06)
    for x in (-9.4, -1):
        H(k, TR, x, .3, 8.2, .5, 3.4, .5, "goc.voi")
    kinh(k, -5.2, 1.8, 4.86, 7, 2.9, 0, 1, KINH_X)
    with k.o("den"):
        for x0, y0, z0, w in ((8.6, 13.2, 5.9, 1), (-5.2, 5, 8.6, .55)):
            hop_nhe(k, "#c8352c", x0, y0, z0, 2.4 * w, .8 * w, .2)
            hop_nhe(k, "#c8352c", x0, y0, z0 + .01, .8 * w, 2.4 * w, .2)
    H(k, "#9da09a", -3.6, 12.9, -.4, 17.4, .15, 10, "goc.be-tong")
    with k.tai(-3.7, 13, -.4):
        mai_ky_thuat(k, 17.2, 10.2, 0, xa)
    if not xa:
        chu(k, "#a8372e", "CẤP CỨU", -5.2, 4.12 - .5, 8.88, .01 + .32, .03)
        for s in (4.6, 11.6):
            bon_hoa(k, s, 6.1, 2.8, .8, y=.2, n=6)
        for x in (-8.4, -2):
            for q in range(5):
                thanh(k, "#8f9694", (x + q * .4 - .8, 1, 4.95), (x + q * .4 - .8, 2.6, 4.95), .04)
    xong(k, ao=2, dam=.6, tia=8)


def cong_an(xa=False):
    """Trụ sở phường 16x10x8: tường vàng, viền trắng, mái ngói, cột cờ."""
    k = Khoi("sg-cong-an" + ("-xa" if xa else ""))
    VT, TR = "#efd797", "#ece5d3"
    H(k, "#b9b0a0", 0, 0, .2, 16.8, .5, 10.6, "goc.gach-san")
    H(k, VT, 0, .5, -.5, 15.4, 6.6, 8.2, "goc.voi")
    H(k, "#9a5f48", 0, .5, -.5, 15.55, .6, 8.35, "goc.voi")
    H(k, TR, 0, 3.65, -.2, 15.8, .24, 9.2, "goc.voi", day=True)
    phao(k, TR, 0, 7, -.5, 15.4, 8.2, .3, .35)
    mai_ho(k, NGOI, 0, 7.35, -.5, 15.4, 8.2, 2.4, .5, bo=None if xa else "#c08a6c")
    H(k, VT, 0, .5, 1.2, 5.2, 7.4, 6.6, "goc.voi")
    phao(k, TR, 0, 7.9, 1.2, 5.2, 6.6, .24, .35)
    with k.o("goc.voi"):
        k.them([(-2.6, 8.2, 4.55), (2.6, 8.2, 4.55), (0, 9.7, 4.55), (-2.6, 8.2, -1), (2.6, 8.2, -1), (0, 9.7, -1)], [[0, 1, 2], [2, 1, 4, 5], [0, 2, 5, 3]], TR)
    with k.o("goc"):  # sao vàng nền đỏ
        k.them([(math.cos(a) * .6, 8.75 + math.sin(a) * .6, 4.6) for a in np.linspace(0, TAU, 14, endpoint=False)], [list(range(14))], "#a8281f")
        k.them([(math.sin(a) * r, 8.75 + math.cos(a) * r, 4.63) for a, r in [(i * TAU / 10, (.45, .18)[i % 2]) for i in range(10)]], [list(range(10))[::-1]], "#f2c832")
    if xa:
        kinh_ho_xa(k, 15.4, 8.2, .8, 7, 7, 2, 3, z=-.5, ty=(.5, .5))
        kinh(k, 0, 2, 4.54, 2.6, 2.8, 0, 1)
    else:
        for y in (2.1, 5.4):
            for s in (-1, 1):
                for x in (3.9, 6.2):
                    cua_so(k, s * x, y, 3.6, 1.4, 1.6, TR, sang=.7, o="goc.voi")
                    with k.o("goc.go"):
                        for a in (-1, 1):
                            H(k, "#3f6b5c", s * x + a * .93, y - .8, 3.68, .4, 1.6, .06, ry=-a * .3)
                with k.tai(s * 7.7, 0, -.5, ry=s * V2):
                    for u in (-2.4, 0, 2.4):
                        cua_so(k, u, y, 0, 1.2, 1.5, TR, sang=.6, o="goc.voi")
            with k.tai(0, 0, -4.6, ry=P):
                for i in range(6):
                    cua_so(k, -6.2 + i * 2.48, y, 0, 1.2, 1.4, TR, sang=.6, o="goc.voi")
        for x in (-1.2, 0, 1.2):
            cua_so(k, x, 5.5, 4.5, .9, 1.9, TR, sang=.9, o="goc.voi")
        kinh(k, 0, 1.85, 4.53, 2.8, 2.6, 0, 1)
        thanh(k, "#7a5a3c", (0, .5, 4.6), (0, 3.2, 4.6), .1)
        H(k, TR, 0, 3.4, 5.1, 4.6, .24, 1.5, "goc.voi", day=True)
        for x in (-2, 2):
            k.tru(TR, x, 1.95, 5.5, .17, .19, 2.9, 8)
        H(k, "#8a2c24", 0, 3.64, 5.7, 4.2, .62, .1)
        H(k, "#e4c46a", 0, 3.86, 5.76, 3.3, .16, .03)
        for s in (-1, 1):
            bon_hoa(k, s * 5.2, 4.7, 4.4, .8, y=.4, h=.3, n=8)
        dieu_hoa(k, 7.7, 4.1, -2.8, V2), dieu_hoa(k, -7.7, 4.1, 1.4, -V2)
        with k.tai(5.6, 8.6, -1.6):
            H(k, "#5d6669", 0, -.3, 0, 1.8, .3, 1.2)
            bon_nuoc(k, 0, 0, 0, 0, 1.1)
    thanh(k, "#d9d6cc", (6.6, .4, 5), (6.6, 9.4, 5), .09)
    co_do(k, 6.6, 8.1, 5, 1.8)
    xong(k, ao=1.8, tia=10)


# ===== NHÀ ỐNG PHỐ 5,6 x 9: tường mặt tiền nhuộm màu, hông trát xi măng =====
def nha_ong(ten, tang, kieu, bien, mai, xa=False):
    """kieu: kiểu mặt tiền từng lầu ('kinh' cửa lùa, 'chuong' khung sắt, 'chop' cửa chớp, 'ban' ban công chìa)."""
    k = Khoi(ten + ("-xa" if xa else ""))
    T, W, zl = 3.1, 5.6, 3.55
    h = T * tang
    TRG, XM = "#e8e2d4", "#cbc6bb"
    with k.o("tuong.voi"):  # hông, lưng: màu tường pha bụi
        for s in (-1, 1):
            q = [(s * W / 2, 0, 4.5), (s * W / 2, 0, -4.5), (s * W / 2, h, -4.5), (s * W / 2, h, 4.5)]
            mat(k, XM, *(q if s > 0 else q[::-1]))
        mat(k, mau(XM) * .95, (W / 2, 0, -4.5), (-W / 2, 0, -4.5), (-W / 2, h, -4.5), (W / 2, h, -4.5))
    with k.o("tuong.voi"):
        mat(k, "#ffffff", (-W / 2, 0, zl), (W / 2, 0, zl), (W / 2, h, zl), (-W / 2, h, zl))
        for s in (-1, 1):
            H(k, "#ffffff", s * (W / 2 - .12), 0, 4.05, .26, h + .1, 1.0)
        H(k, "#ffffff", 0, h - .35, 4.42, W, .75, .2)
    with k.o("goc.be-tong"):
        mat(k, "#a39c90", (-W / 2, h, 4.5), (W / 2, h, 4.5), (W / 2, h, -4.5), (-W / 2, h, -4.5))
    # tầng trệt: cửa cuốn kéo dở, trong nhà sáng đèn
    kinh(k, 0, 1.3, zl + .04, W - .7, 2.55, 0, 1, ("#7d6a4c",))
    with k.o("goc.ton"):
        tam(k, "#8b9496", 0, 2.3 if kieu[0] == "hang" else 1.95, zl + .1, W - .8, .8 if kieu[0] == "hang" else 1.4)
    H(k, bien[0], 0, 2.72, 4.62, W - .3, .72, .16)
    if not xa:
        H(k, bien[1], 0, 2.78, 4.71, W - .62, .5, .02)
        with k.o("den"):
            tam(k, "#f3e4b8", 0, 2.6, 4.72, W - .8, .05)
        H(k, "#7a756c", 0, 0, 4.4, W - .5, .14, 1.1, "goc.gach-san")
    c = bien[2]
    with k.o("goc.vai"):
        n = 1 if xa else 7
        for i in range(n):
            a, b = -W / 2 + .15 + i * (W - .3) / n, -W / 2 + .15 + (i + 1) * (W - .3) / n
            mat(k, (c, "#ded6c4")[i % 2], (a, 2.18, 5.75), (b, 2.18, 5.75), (b, 2.66, 4.6), (a, 2.66, 4.6))
            mat(k, mau((c, "#ded6c4")[i % 2]) * .85, (a, 1.98, 5.76), (b, 1.98, 5.76), (b, 2.18, 5.75), (a, 2.18, 5.75))
    HANG = ("#b8452f", "#d99a2f", "#6f9440", "#e2c65a", "#c9c2b0", "#56809a", "#d6714a")
    if not xa and kieu[0] == "hang":  # quầy trái cây, tạp hoá
        H(k, "#7a6248", -.7, .14, 4.7, 3.4, .55, 1.1, "goc.go")
        for q in range(8):
            H(k, HANG[q % 7], -2.0 + (q % 4) * .85, .69 + (q // 4) * .16, 5.0 - (q // 4) * .5, .74, .22, .44, tren=(.8, .6), lech=.15)
        for q in range(5):
            H(k, HANG[(q * 3) % 7], 1.6 + (q % 2) * .5, .14 + (q // 2) * .42, 4.4, .46, .4, .46, lech=.1)
        for q in range(6):
            tam(k, HANG[(q * 2 + 1) % 7], -2.1 + q * .5, 1.85, 4.35, .3, .5)
    elif not xa:  # bàn ghế nhựa, xe dựng, chậu cây trước cửa
        for x, z in ((-1.7, 4.75), (1.2, 4.7)):
            H(k, "#8f3b32", x, .5, z, .6, .05, .6, day=True)
            for a in (-.22, .22):
                thanh(k, "#8f3b32", (x + a, .1, z), (x + a, .5, z), .05)
            H(k, "#3f627c", x + .6, .12, z, .32, .36, .32, tren=(.8, .8))
        H(k, "#9a5f48", 2.25, .1, 4.8, .42, .42, .42, "goc.gach", tren=(1.15, 1.15))
        day_la(k, 2.25, .75, 4.75, 9, "#47763a", "#86ad58", .5, .14, .1)
    # các lầu
    for t in range(1, tang):
        y, kk = t * T, kieu[t]
        chia = 1.05 if kk == "ban" else 0
        H(k, TRG, 0, y - .12, 4.05 + chia / 2, W, .22, 1.0 + chia, "goc.voi", day=True)
        zb = 4.5 + chia - .06
        if xa:
            kinh(k, 0, y + 1.45, zl + .04, 4, 2, 0, .5)
            if kk in ("ban", "kinh"):
                with k.o("goc"):
                    tam(k, "#5a6264", 0, y + .5, zb, W - .4, .7)
            continue
        if kk in ("ban", "kinh"):
            kinh(k, -.75, y + 1.35, zl + .03, 3.0, 2.45, 0, .55)
            for x in (-2.25, -1.25, -.25, .75):
                thanh(k, "#6b5240" if kk == "ban" else "#c3c6c1", (x, y + .1, zl + .06), (x, y + 2.6, zl + .06), .08)
            thanh(k, "#6b5240" if kk == "ban" else "#c3c6c1", (-2.3, y + 2.62, zl + .06), (.8, y + 2.62, zl + .06), .1)
            lan_can(k, -W / 2 + .25, W / 2 - .25, y + .1, zb, "#3f4648", .95, .3)
            if chia:
                for s in (-1, 1):
                    thanh(k, "#3f4648", (s * (W / 2 - .25), y + 1.05, 4.5), (s * (W / 2 - .25), y + 1.05, zb), .06)
            dieu_hoa(k, 1.7, y + 1.7, zl)
            for x in (-2, 1.7):
                H(k, "#9a5f48", x, y + .1, zb - .3, .5, .32, .36, "goc.gach")
                day_la(k, x, y + .75, zb - .2, 7, "#47763a", "#86ad58", .42, .3, .5)
        elif kk == "chuong":
            for x in (-1.3, 1.3):
                cua_so(k, x, y + 1.5, zl, 1.7, 1.5, "#c9c4b6", sang=.55)
            H(k, "#8b9294", 0, y + .1, 4.62, W - .5, .06, .7, day=True)
            for i in range(17):
                tam(k, "#7c8486", -W / 2 + .3 + i * (W - .6) / 16, y + 1.3, 4.95, .035, 2.4)
            for yy in (.15, 1.0, 1.75, 2.5):
                thanh(k, "#7c8486", (-W / 2 + .3, y + yy, 4.95), (W / 2 - .3, y + yy, 4.95), .05)
            for q in range(4):
                tam(k, HANG[(q * 2 + t) % 7], -1.6 + q * .6, y + 1.7, 4.7, .42, .7)
            day_la(k, 1.7, y + .6, 4.8, 8, "#47763a", "#86ad58", .4, .4, .2)
            with k.o("goc.ton"):
                mat(k, "#7d8f86", (-W / 2 + .2, y + 2.42, 5.35), (W / 2 - .2, y + 2.42, 5.35), (W / 2 - .2, y + 2.85, 4.4), (-W / 2 + .2, y + 2.85, 4.4))
        else:  # cửa chớp kiểu cũ
            for x in (-1.45, 1.45) if t % 2 else (-1.75, 0, 1.75):
                w = 1.1 if t % 2 else .85
                cua_so(k, x, y + 1.45, zl, w, 1.9, TRG, sang=.6, o="goc.voi")
                with k.o("goc.go"):
                    for a in (-1, 1):
                        H(k, "#5d8078", x + a * (w * .74), y + .5, zl + .12, w * .46, 1.9, .05, ry=-a * .45)
                thanh(k, TRG, (x - w * .7, y + 2.65, zl + .15), (x + w * .7, y + 2.65, zl + .15), .3, .14)
            for i in range(9):
                thanh(k, TRG, (-2.4 + i * .6, y + .1, 4.42), (-2.4 + i * .6, y + .7, 4.42), .13)
            thanh(k, TRG, (-W / 2 + .2, y + .76, 4.42), (W / 2 - .2, y + .76, 4.42), .24, .14)
            dieu_hoa(k, 0 if t % 2 else .88, y + .2, zl + .1)
    if xa:
        for t in range(1, tang):
            for s_ in (-1, 1):
                kinh(k, s_ * (W / 2 + .03), t * T + 1.7, -1.6, .9, 1, s_ * V2, .5)
            kinh(k, 0, t * T + 1.7, -4.54, 3.4, 1.1, P, .5)
    else:
        for t in range(tang):  # cửa sổ hông và lưng
            for x in (-1.3, 1.3):
                kinh(k, x, t * T + 1.7, -4.53, 1.1, 1.2, P, .5)
            for s in (-1, 1):
                if t:
                    kinh(k, s * (W / 2 + .02), t * T + 1.7, -1.6, .8, 1, s * V2, .5)
        dieu_hoa(k, .1, T + .5, -4.5, P)
        thanh(k, "#c9c6bb", (2.4, 0, -4.58), (2.4, h, -4.58), .12)
        # biển dọc, dây hoa giấy
        if tang >= 3:
            H(k, bien[0], -W / 2 + .2, T * 1.35, 5.1, .14, 2.4, .8, day=True)
            H(k, bien[1], -W / 2 + .2, T * 1.35 + .15, 5.1, .16, 2.1, .56, day=True)
    if not xa and tang <= 3:  # dây leo phủ một góc mặt tiền, đèn hắt biển hiệu, đồng hồ điện
        for q in range(34):
            y = h - .3 - rng.uniform(0, 1) ** 1.4 * (h - 3.2)
            day_la(k, W / 2 - .15 - rng.uniform(0, .5) * (y / h), y, 4.62, 1, "#47763a", "#7fa454", .42, .1, .15)
        for x in (-2.1, -.7, .7, 2.1):
            thanh(k, "#3f4648", (x, 3.5, 4.6), (x, 3.62, 5.1), .04)
            H(k, "#3f4648", x, 3.5, 5.12, .26, .12, .16, day=True)
        for s in (-1, 1):
            thanh(k, "#c9c6bb", (s * (W / 2 - .05), .1, 4.6), (s * (W / 2 - .05), h, 4.6), .1)
        H(k, "#a9a89e", -W / 2 + .12, 1.5, 4.58, .22, .5, .12)
    if mai == "san":
        for s in (-1, 1):
            H(k, XM, s * (W / 2 - .08), h, 0, .16, .8, 9, "goc.voi")
        H(k, XM, 0, h, -4.42, W, .8, .16, "goc.voi")
        H(k, "#ffffff", -.9, h, -2.4, 3.4, 2.3, 3.4, "tuong.voi")
        H(k, "#8d5a48", -.9, h + 2.3, -2.2, 3.9, .1, 4.2, "goc.ton", rx=.05, day=True)
        if xa:
            H(k, "#c4ccd0", 1.8, h + .4, -2.4, 1, .9, 1.7, "goc")
        else:
            lan_can(k, -W / 2 + .2, W / 2 - .2, h + .35, 4.42, "#3f4648", .8, .35)
            kinh(k, -1.3, h + 1.05, -.68, .9, 2, 0, .6)
            bon_nuoc(k, 1.8, h, -2.4, V2, 1)
            for i in range(4):
                tam(k, HANG[(i * 3 + tang) % 7], -1.8 + i * .6, h + 1.35, 1.2, .46, .75)
            thanh(k, "#6d7678", (-2.4, h + 1.75, 1.2), (2.4, h + 1.75, 1.2), .03)
            day_la(k, .6, h + .5, 4.3, 12, "#8f3a68" if tang == 5 else "#47763a", "#c06a94" if tang == 5 else "#86ad58", .5, 1.8, .7)
    elif mai == "ton":
        with k.o("goc.voi"):
            for s in (-1, 1):
                k.them([(s * W / 2, h, 4.4), (s * W / 2, h, -4.5), (s * W / 2, h + 1.7, -4.5), (s * W / 2, h + .9, 4.4)], [[0, 1, 2, 3][::s]], XM)
            mat(k, XM, (W / 2, h, -4.5), (-W / 2, h, -4.5), (-W / 2, h + 1.7, -4.5), (W / 2, h + 1.7, -4.5))
        with k.o("goc.ton"):
            mat(k, "#8a5b49" if tang == 3 else "#75837f", (-W / 2 - .1, h + .82, 5.0), (W / 2 + .1, h + .82, 5.0), (W / 2 + .1, h + 1.75, -4.8), (-W / 2 - .1, h + 1.75, -4.8))
        with k.o("tuong.voi"):
            H(k, "#ffffff", 0, h, 4.4, W, 1.05, .2)
        if not xa:
            H(k, TRG, 0, h + 1.05, 4.42, W + .1, .14, .34, "goc.voi")
            with k.tai(1.3, h + 1.4, -2.2):
                bon_nuoc(k, 0, 0, 0, 0, .9)
            day_la(k, -1.6, h + .3, 4.55, 12, "#8f3a68", "#c06a94", .45, .8, .9)
    else:
        mai_ho(k, NGOI if tang == 2 else NGOI2, 0, h + .05, 0, W, 9, 1.9, .28, noc=0, noc_d=4.4, bo=None if xa else "#b9806a")
    xong(k, ao=1.4, dam=.62, tia=8)


NHA = [
    ("sg-nha-a", 3, ("thuong", "ban", "kinh"), ("#7c3b30", "#e4d9bd", "#8f3b32"), "san"),
    ("sg-nha-b", 4, ("hang", "chop", "ban", "chop"), ("#35605a", "#dfe3d8", "#35605a"), "ton"),
    ("sg-nha-c", 5, ("thuong", "chuong", "kinh", "ban", "kinh"), ("#3f5870", "#e6e2d6", "#c2954a"), "san"),
    ("sg-nha-d", 2, ("hang", "chop"), ("#a07c3a", "#ece2c4", "#a86a3c"), "ngoi"),
    ("sg-nha-e", 3, ("thuong", "chop", "chuong"), ("#5c4a66", "#e3dccf", "#4a6b86"), "ton"),
]


# ===== HỒ CON RÙA: gốc ở mặt nước, bờ hồ cao BO so với gốc =====
def con_rua(BO, xa=False):
    k = Khoi("sg-ho-con-rua" + ("-xa" if xa else ""))
    BT, BT2 = "#c6bfb0", "#aaa394"
    goc8 = lambda r, i: (r * math.sin(i * P / 4 + P / 8), r * math.cos(i * P / 4 + P / 8))  # noqa: E731
    R0, R1 = 10.2, 13.9  # mép trong, mép ngoài bờ bát giác
    for i in range(8):
        (a, b), (c, d), (e, f), (g, h) = goc8(R0, i), goc8(R0, i + 1), goc8(R1, i + 1), goc8(R1, i)
        with k.o("goc.gach-san"):
            mat(k, "#b8a591", (a, BO, b), (g, BO, h), (e, BO, f), (c, BO, d))
        with k.o("goc.be-tong"):
            mat(k, BT2, (c, -2.6, d), (a, -2.6, b), (a, BO, b), (c, BO, d))
            mat(k, BT, (g, BO - .8, h), (e, BO - .8, f), (e, BO, f), (g, BO, h))
            (a, b), (c, d) = goc8(R0 + .2, i), goc8(R0 + .2, i + 1)
            thanh(k, BT, (a, BO + .16, b), (c, BO + .16, d), .5, .34)
            if not xa:  # ghế bê tông quanh hồ
                u, v = (a + c) / 2 * 1.2, (b + d) / 2 * 1.2
                with k.tai(u, BO, v, ry=(i + 1) * P / 4):
                    H(k, BT, 0, .36, 0, 2.6, .14, .55, day=True)
                    for s in (-.9, .9):
                        H(k, BT2, s, 0, 0, .25, .36, .45)
    # cầu bộ hành: hai nhánh cong xoắn từ bờ vào đài giữa
    for nh in range(2):
        n = 6 if xa else 12
        T_ = [nh * P + i / n * P * .95 for i in range(n + 1)]
        q = [((R0 + .3 - (R0 - 3.1) * i / n), BO + .06 + .84 * i / n) for i in range(n + 1)]
        for i in range(n):
            pt = []
            for j in (i, i + 1):
                r, y = q[j]
                for dr in (-.95, .95):
                    pt.append((math.sin(T_[j]) * (r + dr), y, math.cos(T_[j]) * (r + dr)))
            A, B, C, D = pt  # trong-ngoài của i, trong-ngoài của i+1
            with k.o("goc.be-tong"):
                mat(k, BT, A, B, D, C)
                mat(k, BT2, *[(p[0], p[1] - .3, p[2]) for p in (C, D, B, A)])
                for p, r in ((A, C), (B, D)):
                    thanh(k, BT, (p[0], p[1] - .02, p[2]), (r[0], r[1] - .02, r[2]), .22, .6)
                    if not xa:
                        thanh(k, "#8b8478", (p[0], p[1] + .8, p[2]), (r[0], r[1] + .8, r[2]), .09)
                        thanh(k, BT, (p[0], p[1], p[2]), (p[0], p[1] + .8, p[2]), .12)
                if i % 3 == 1:
                    m = np.mean([A, B, C, D], 0)
                    thanh(k, BT2, (m[0], -2.5, m[2]), (m[0], m[1] - .3, m[2]), .5)
    # đài giữa và trụ hoa bê tông
    yd = BO + .9
    with k.o("goc.be-tong"):
        k.tien(BT, [(-2.6, 2.6), (yd - .7, 2.9), (yd - .3, 3.7), (yd, 3.7)], 8, dau=False)
        k.tien("#b8b0a0", [(yd, 3.7), (yd + .001, .1)], 8, dau=False)
        n = 4
        for i in range(n):  # bốn thân mảnh chụm lại
            a = i * TAU / n + P / 4
            thanh(k, BT, (math.sin(a) * 1.15, yd, math.cos(a) * 1.15), (math.sin(a) * .55, yd + 9.6, math.cos(a) * .55), .5, .62)
        for y in (3, 6, 8.6):
            H(k, BT2, 0, yd + y, 0, 1.7 - y * .06, .3, 1.7 - y * .06, day=True)
        k.tien(BT, [(yd + 9.2, .5), (yd + 9.9, 1.1), (yd + 10.6, 1.5)], 8 if xa else 14)
        m = 8 if xa else 18
        for i in range(m):  # cánh hoa xoè
            a = i * TAU / m
            with k.tai(0, yd + 9.7, 0, ry=a):
                w = 1.5 if xa else .62
                L = [(.7, 0, .3), (1.9, 1.1, .5), (3.2, 2.6, .8), (3.9, 3.9, 1.0)]
                for (z0, y0, r0), (z1, y1, r1) in zip(L, L[1:]):
                    for o, cc in ((0, BT), (-.2, BT2)):
                        g = [(-w * r0, y0 + o, z0), (w * r0, y0 + o, z0), (w * r1, y1 + o, z1), (-w * r1, y1 + o, z1)]
                        mat(k, cc, *(g if o else g[::-1]))
                    for s in (-1, 1):
                        mat(k, BT2, *[(s * w * r0, y0 - .2, z0), (s * w * r1, y1 - .2, z1), (s * w * r1, y1, z1), (s * w * r0, y0, z0)][::s])
                z, y, r = L[-1]
                mat(k, BT, (-w * r, y - .2, z), (w * r, y - .2, z), (w * r, y, z), (-w * r, y, z))
    with k.o("goc.da"):  # rùa đá đội bia dưới chân đài
        k.cau("#7f7a6c", 0, yd + .35, 2.7, .55, .38, .7, muc=1)
        k.cau("#7f7a6c", 0, yd + .5, 3.45, .18, muc=1)
        H(k, "#8b867a", 0, yd + .6, 2.6, .7, 1.2, .2)
    if not xa:
        with k.o("goc.co"):  # bèo, sen trên mặt nước
            for i in range(26):
                a, r = rng.uniform(0, TAU), rng.uniform(4.4, 9.6)
                k.them([(math.sin(a) * r + math.cos(b) * .4, .05, math.cos(a) * r + math.sin(b) * .4) for b in np.linspace(0, TAU, 6, endpoint=False)][::-1], [list(range(6))], "#5f8a4c", lech=.15)
        for i in range(8):
            a = i * P / 4
            with k.o("den"):
                k.cau("#fff0cc", math.sin(a) * 10.3, BO + .5, math.cos(a) * 10.3, .16, muc=1)
    xong(k, ao=2, dam=.55)


# ===== CẢNG HẢI PHÒNG =====
def cau_sts(xa=False):
    """Cẩu bờ: ray cách 10 m, cần vươn ra biển (+z) 27 m, đỉnh tháp chữ A 35 m. Sơn nhuộm màu."""
    k = Khoi("sg-cau-sts" + ("-xa" if xa else ""))
    S, YC = "mau", 21.0
    with k.o(S):
        for x in (-6, 6):
            for z in (-5, 5):
                H(k, "#ffffff", x, 1.5, z, 1.05, YC - .6, 1.3)
            H(k, "#ffffff", x, 1.6, 0, .9, 1.2, 10, day=True)
            H(k, "#ffffff", x, 10.6, 0, .8, 1.2, 10, day=True)
            thanh(k, "#ffffff", (x, 11.6, -5), (x, YC, 5), .55)
            H(k, "#ffffff", x, YC, -.5, .9, 1.1, 13, day=True)
            thanh(k, "#ffffff", (x, YC + 1, 5), (x * .3, 34, 2.6), .8)
            thanh(k, "#ffffff", (x, YC + 1, -5), (x * .3, 34, 1.6), .6)
        for z in (-5, 5):
            H(k, "#ffffff", 0, 10.6, z, 12, 1.1, .8, day=True)
            H(k, "#ffffff", 0, YC, z, 13, 1.3, 1, day=True)
        H(k, "#ffffff", 0, 33.4, 2.1, 4.6, 1, 1.6, day=True)
        H(k, "#ffffff", 0, 27.2, 4, 7.6, .6, .6, day=True)
        for s in (-1, 1):  # cần hai dầm
            H(k, "#ffffff", s * 1.9, YC - 1.5, 6, .75, 1.5, 43, day=True)
        for z in (range(-14, 28, 14) if xa else range(-14, 28, 5)):
            H(k, "#ffffff", 0, YC - .3, z, 3.4, .35, .4, day=True)
        H(k, "#ffffff", 0, YC - 1.5, 27.3, 4.6, 1.5, .5, day=True)
        for s in (-1, 1):  # dây văng
            for z in (14, 25.5):
                thanh(k, "#ffffff", (s * 1.6, 34, 2.4), (s * 1.9, YC, z), .26)
            thanh(k, "#ffffff", (s * 1.6, 34, 1.8), (s * 1.9, YC, -14), .26)
    H(k, "#d8dad4", 0, YC + 1.2, -9.4, 5.6, 3.4, 7.4, "goc.ton", day=True)  # nhà máy tời
    H(k, "#8f9694", 0, YC + 4.6, -9.4, 6, .2, 7.8, "goc.ton")
    zt = 16.5  # xe con, cabin, ngáng
    H(k, "#4f585c", 0, YC - 2, zt, 4.8, .7, 3.4, "goc", day=True)
    H(k, "#e2e2da", 2.7, YC - 4.7, zt - 2.4, 1.9, 2.4, 2.2, "goc", day=True)
    for ry, x, z in ((0, 2.7, zt - 1.28), (V2, 3.67, zt - 2.4)):
        kinh(k, x, YC - 3.6, z, 1.6, 1.5, ry, 1, KINH_X)
    with k.o("goc"):
        H(k, "#c79a35", 0, 13.4, zt, 6, .5, 1.6, day=True)
        H(k, "#8f6f2c", 0, 13.9, zt, 2.4, .6, 1.2, day=True)
        for a in (-1, 1):
            for b in (-.5, .5):
                thanh(k, "#33383a", (a * 1.1, 14.4, zt + b), (a * 1.6, YC - 2, zt + b * 2), .06)
    for x in (-6, 6):  # cụm bánh xe trên ray
        for z in (-5, 5):
            H(k, "#c79a35", x, .7, z, 2.6, .9, .9, "goc", day=True)
            for a in (-1.4, -.5, .5, 1.4) if not xa else ():
                k.ong("#2f3436", [(x + a, .36, z - .25), (x + a, .36, z + .25)], .36, 8)
    with k.o("den"):
        k.cau("#ff5a44", 0, 35, 2.1, .3, muc=1)
        for x in (-5.4, 5.4):
            for z in (5.7, -5.7):
                H(k, "#fff2cc", x, YC - .5, z, 1, .35, .4, day=True)
    if not xa:
        with k.o("goc"):
            # lối đi trên cần, lan can
            for s in (-1, 1):
                H(k, "#7d8587", s * 2.75, YC - .2, 6, .8, .08, 42, day=True)
                thanh(k, "#c79a35", (s * 3.1, YC + .9, -15), (s * 3.1, YC + .9, 27), .06)
                for z in range(-15, 28, 3):
                    thanh(k, "#c79a35", (s * 3.1, YC - .15, z), (s * 3.1, YC + .9, z), .05)
            # thang gấp khúc ở chân sau
            for i in range(6):
                y0, y1 = 2.4 + i * 3.1, 5.5 + i * 3.1
                a, b = (-4.2, -1) if i % 2 else (-1, -4.2)
                for w in (0, .7):
                    thanh(k, "#8b9294", (6.9 + w, y0, a), (6.9 + w, y1, b), .1, .2)
                for q in range(9):
                    t = (q + .5) / 9
                    H(k, "#8b9294", 7.25, y0 + (y1 - y0) * t, a + (b - a) * t, .7, .04, .25, day=True)
                H(k, "#7d8587", 7.2, y1 - .06, b + (.4 if b > -2 else -.4), .9, .08, 1, day=True)
            for z in (5, -5):  # hộp số tời, cáp điện
                H(k, "#4f585c", -7, 2.8, z, .8, 1.4, 1)
            k.tru("#4f585c", -6.9, 4.4, -2, .9, .9, .5, 12)
        with k.o(S):
            for s in (-1, 1):  # giằng chéo sau
                thanh(k, "#ffffff", (s * 6, 11.7, -5), (-s * .2, YC, -5), .35)
    xong(k, ao=2, dam=.35, tia=6)


def container(xa=False):
    """Thùng 20 feet 6,06 x 2,6 x 2,44 vách lượn sóng, cửa hậu ở +x. Sơn nhuộm màu."""
    k = Khoi("sg-container" + ("-xa" if xa else ""))
    L, C, R = 3.03, 2.6, 1.22
    if xa:
        H(k, "#e8e8e8", 0, 0, 0, L * 2, C, R * 2, "mau.ton", day=True)
        return k.xong(dam=0)
    with k.o("mau"):
        for s in (-1, 1):  # vách sóng hình thang
            n = 14
            xs, zs = [], []
            b = (2 * L - .3) / n
            for i in range(n):
                x = -L + .15 + i * b
                xs += [x, x + b * .3, x + b * .5, x + b * .8]
                zs += [R - .02, R - .02, R - .09, R - .09]
            xs.append(L - .15)
            zs.append(R - .02)
            V = [(x, y, s * z) for y in (.16, C - .12) for x, z in zip(xs, zs)]
            m = len(xs)
            c = np.array([mau("#ffffff") * (1 if z > R - .05 else .8) for _ in (0, 1) for z in zs])
            k.them(V, [[i, i + 1, m + i + 1, m + i][::s] for i in range(m - 1)], c)
        mat(k, "#e6e6e6", (-L + .05, C - .04, R - .05), (L - .05, C - .04, R - .05), (L - .05, C - .04, -R + .05), (-L + .05, C - .04, -R + .05))
        for i in range(6):
            H(k, "#dcdcdc", -2.5 + i, C - .05, 0, .5, .035, 2.2)
        for x in (-L + .06, L - .06):
            s = 1 if x > 0 else -1
            tam(k, "#f0f0f0", x, 1.3, 0, 2.3, 2.3, s * V2)
        for x in (-L + .07, L - .07):  # khung góc, dầm
            for z in (-R + .07, R - .07):
                H(k, "#d4d4d4", x, 0, z, .14, C, .14)
        for y in (0, C - .12):
            for z in (-R + .06, R - .06):
                H(k, "#d4d4d4", 0, y, z, L * 2 - .2, .16 if not y else .12, .12, day=True)
            for x in (-L + .06, L - .06):
                H(k, "#d4d4d4", x, y, 0, .12, .16 if not y else .12, 2.3, day=True)
    for z in (-.85, -.3, .3, .85):  # then khoá cửa
        thanh(k, "#b9bfbf", (L + .01, .18, z), (L + .01, 2.45, z), .045)
        H(k, "#8f9694", L + .02, .95, z, .05, .07, .3)
    H(k, "#d9d6cc", L - .035, 1.9, .55, .02, .3, .5)
    k.xong(dam=.3, tia=5)


MAU_T = ("#8f3a30", "#2f5878", "#b8873a", "#3f6b52", "#8a8f8f", "#6b3f50", "#a65a34", "#3f7a82")


def tau(xa=False):
    """Tàu container dài 62 m, rộng 11,6 m, mớn nước y=0, mũi +z. Vỏ nhuộm màu."""
    k = Khoi("sg-tau-container" + ("-xa" if xa else ""))
    canh = 8 if xa else 16
    with k.o("mau"):
        vo(k, "#ffffff", [(-30, 4.6, .7, 5), (-28.5, 5.6, -.6, 5), (-24, 5.8, -1.6, 5), (17, 5.8, -1.6, 5), (24, 4.5, -1.5, 5.7), (28.6, 2.1, -.8, 6.4), (31, .35, 1.2, 6.9)], 6, canh)
    with k.o("goc"):
        vo(k, "#7c3428", [(-29.4, 4.6, -1.8, .55), (-26, 5.84, -1.8, .6), (17, 5.84, -1.8, .6), (23.8, 4.3, -1.7, .6), (27.8, 1.8, -1.4, .55), (30.4, .5, -.9, .1)], 6, canh)
    H(k, "#7a4a3c", 0, 4.96, -3.5, 10.8, .12, 41, "goc")
    with k.o("goc"):
        k.them([(-5.4, 5.1, 17), (5.4, 5.1, 17), (4.2, 5.75, 24), (1.8, 6.4, 28.4), (0, 6.8, 30), (-1.8, 6.4, 28.4), (-4.2, 5.75, 24)], [[0, 1, 2, 3, 4, 5, 6][::-1]], "#7a4a3c")
    if not xa:  # chắn sóng mũi, neo, tời
        for s in (-1, 1):
            Q = [(s * 5.5, 5.1, 17), (s * 4.35, 5.8, 24), (s * 1.95, 6.5, 28.6), (s * .1, 7, 30.9)]
            with k.o("mau"):
                for a, b in zip(Q, Q[1:]):
                    mat(k, "#f0f0f0", a, b, (b[0] * 1.02, b[1] + 1, b[2]), (a[0] * 1.02, a[1] + 1, a[2]))
            H(k, "#3a3f42", s * 3.25, 3.4, 26.4, .3, 1.2, .8, ry=s * .5)
            k.ong("#4f585c", [(s * 1.6 - .5, 6.5, 23.6), (s * 1.6 + .5, 6.5, 23.6)], .45, 8)
            # lan can mạn
            thanh(k, "#d8d6cc", (s * 5.65, 6, -29), (s * 5.65, 6, 16.5), .06)
            for i in range(16):
                thanh(k, "#d8d6cc", (s * 5.65, 5, -29 + i * 3), (s * 5.65, 6, -29 + i * 3), .05)
    thanh(k, "#e6e2d6", (0, 6.6, 26), (0, 13, 26), .22)
    # tháp lái ở đuôi
    TR = "#e6e3d9"
    for i in range(4):
        H(k, TR, 0, 5 + i * 2.6, -25, 10 - (i > 0) * .8, 2.6, 6 - i * .3, "goc")
        if not xa:
            H(k, "#cfccc0", 0, 7.5 + i * 2.6, -25, 10.8, .12, 6.8, "goc", day=True)
            for m in (0, 2):
                with k.tai(0, 0, -25, ry=m * V2):
                    for q in range(6):
                        kinh(k, -3.6 + q * 1.44, 6.4 + i * 2.6, 3.03 - i * .15 if i else 3.03, .6, .7, 0, .6)
                    lan_can(k, -5.3, 5.3, 7.6 + i * 2.6, 3.3, "#d8d6cc", .9, .9)
    H(k, TR, 0, 15.4, -24.6, 13, 2.5, 4.4, "goc", day=True)  # buồng lái, cánh gà
    for i in range(1 if xa else 9):
        kinh(k, 0 if xa else -5.2 + i * 1.3, 16.8, -22.36, 11.6 if xa else 1.1, 1.1, 0, .9, KINH_X)
    H(k, TR, 0, 17.9, -24.6, 13.3, .18, 4.8, "goc")
    H(k, "#7c3428", 0, 15.4, -28, 2.6, 5, 2.4, "goc", tren=(.85, .85))
    H(k, "#2f3436", 0, 20.4, -28, 2.3, .5, 2.1, "goc")
    thanh(k, TR, (0, 18, -24), (0, 23.4, -24), .25)
    if not xa:
        H(k, "#d8d6cc", 0, 21.4, -24, 2.6, .18, .3, day=True)
        with k.o("goc"):
            k.cau(TR, 2.6, 18.9, -25, .8, muc=1)
        for s in (-1, 1):  # xuồng cứu sinh cam
            vo(k, "#c9622c", [(-1.7, .3, 9.1, 9.9), (-1, .75, 8.8, 10.2), (1, .75, 8.8, 10.2), (1.7, .3, 9.1, 9.9)], 3, 8) if False else None
            with k.tai(s * 5.7, 0, -25):
                vo(k, "#c9622c", [(-1.7, .3, 9.1, 9.9), (-1, .7, 8.8, 10.2), (1, .7, 8.8, 10.2), (1.7, .3, 9.1, 9.9)], 3, 8)
    # bảy khoang x bốn hàng container, cao so le
    for r in range(6):
        z = -16.6 + r * 6.45
        cao = [3 + (r * 3 + c * 5) % 3 - (r == 5) - (r == 0) for c in range(4)]
        for c in range(4):
            x = -3.75 + c * 2.5
            for hh in range(cao[c]):
                ho = c in (0, 3) or hh >= min(cao) - 1 or r in (0, 5)
                if not ho:
                    continue
                m = MAU_T[(r * 5 + c * 3 + hh * 7) % 8]
                H(k, m, x, 5.15 + hh * 2.6, z, 2.42, 2.54, 6.05, "goc.ton", lech=.06)
                if not xa and (c in (0, 3)):
                    s = -1 if c == 0 else 1
                    for q in range(7):
                        tam(k, mau(m) * .72, x + s * 1.225, 6.42 + hh * 2.6, z - 2.6 + q * .87, .12, 2.2, s * V2)
        if not xa and r < 5:  # khung chằng giữa khoang
            for x in (-5, 0, 5):
                thanh(k, "#5a6265", (x, 5, z + 3.22), (x, 9.6, z + 3.22), .16)
            H(k, "#5a6265", 0, 9.5, z + 3.22, 10.4, .14, .3, day=True)
    xong(k, ao=2, dam=.4, tia=6)


def nha_kho(xa=False):
    """Kho 20x12x8: khung thép vách tôn, cửa cuốn, cửa trời, gờ bốc hàng. Vách nhuộm màu."""
    k = Khoi("sg-nha-kho" + ("-xa" if xa else ""))
    H(k, "#aaa69a", 0, 0, .3, 20.6, .3, 13.2, "goc.be-tong")
    H(k, "#c3beb0", 0, .3, 0, 20, 1.3, 12, "goc.be-tong")
    H(k, "#f2f0ea", 0, 1.6, 0, 19.9, 4.3, 11.9, "tuong.ton")
    for s in (-1, 1):
        with k.o("tuong.ton"):
            k.them([(s * 9.95, 5.9, 6), (s * 9.95, 5.9, -6), (s * 9.95, 7.8, 0)], [[0, 1, 2][::s]], "#f2f0ea")
        with k.o("goc.ton"):
            q = [(-10.3, 5.75, s * 6.5), (10.3, 5.75, s * 6.5), (10.3, 7.9, 0), (-10.3, 7.9, 0)]
            mat(k, "#8b9596", *(q if s > 0 else q[::-1]))
            for x in (-6, -2, 2, 6):  # tấm lấy sáng
                with k.o("den.kinh"):
                    q = [(x - .5, 6.05, s * 5.7), (x + .5, 6.05, s * 5.7), (x + .5, 7.6, s * 1), (x - .5, 7.6, s * 1)]
                    mat(k, "#c9d6cf", *(q if s > 0 else q[::-1]))
        thanh(k, "#6d7678", (-10.3, 5.8, s * 6.5), (10.3, 5.8, s * 6.5), .2)
    H(k, "#7d8789", 0, 7.85, 0, 15, .5, 1.2, "goc.ton")
    H(k, "#8b9596", 0, 8.35, 0, 15.6, .12, 1.9, "goc.ton", day=True)
    for x in (-6.4, 0, 6.4):
        with k.o("goc.ton"):
            tam(k, "#66757c", x, 2.35, 6.03, 4.2, 4)
        H(k, "#4f585c", x, 4.3, 6.1, 4.6, .4, .3)
        if xa:
            continue
        for s in (-1, 1):
            H(k, "#c79a35", x + s * 2.25, .3, 6.08, .22, 4, .2)
            H(k, "#2f3436", x + s * 1.6, .3, 6.5, .3, .5, .2)
        H(k, "#7d8789", x, 4.8, 6.9, 5, .1, 1.8, "goc.ton", rx=.12, day=True)
        with k.o("den"):
            k.cau("#fff0cc", x + 2.9, 4.6, 6.2, .16, muc=1)
    if not xa:
        for x in (-10, -3.3, 3.3, 10):
            for s in (-1, 1):
                H(k, "#d8d3c6", x, .3, s * 6, .3, 5.6, .3)
        for s in (-1, 1):
            with k.tai(s * 9.98, 0, 0, ry=s * V2):
                for u in (-3.6, 0, 3.6):
                    kinh(k, u, 4.9, .04, 2.2, .8, 0, .6)
        with k.tai(0, 0, -5.98, ry=P):
            for u in range(5):
                kinh(k, -7.6 + u * 3.8, 4.9, .04, 2.4, .8, 0, .6)
        # pa-lét, thùng gỗ, bình chữa cháy
        for x, z in ((-3.2, 6.7), (3.3, 6.8), (9.2, 6.6)):
            H(k, "#8a6d4a", x, .3, z, 1.1, .14, .8, "goc.go")
            H(k, "#a5835a", x, .44, z, 1, .7, .7, "goc.go", lech=.1)
        H(k, "#a8372e", -9.3, .8, 6.1, .35, .7, .2)
    xong(k, ao=1.8, dam=.5, tia=8)


def bon_dau(xa=False):
    """Bồn dầu tròn 10 m, cao 8 m, thang xoắn, lan can nóc, đê chắn."""
    k = Khoi("sg-bon-dau" + ("-xa" if xa else ""))
    c = 14 if xa else 28
    with k.o("goc.be-tong"):
        k.tien("#a8a294", [(0, 5.35), (.25, 5.3)], c)
    for i in range(4):
        with k.o("goc"):
            k.tien(("#d9dad3", "#d2d3cc")[i % 2], [(.25 + i * 1.8, 4.95), (2.05 + i * 1.8, 4.95)], c, dau=False)
    with k.o("goc"):
        k.tien("#c9cbc5", [(7.45, 4.95), (7.5, 5.02), (7.6, 5.0), (8.3, 0.05)], c, dau=False)
    with k.o("goc"):
        k.tien("#8f3a30", [(5.0, 4.975), (5.55, 4.975)], c, dau=False)
    if not xa:
        for y in (2.05, 3.85, 5.65):
            k.vanh("#b5b7b0", 0, y, 0, 4.96, .05, canh=c, ngang=3)
        for i in range(26):  # thang xoắn
            a = i * .062
            H(k, "#7d8587", math.cos(a) * 5.35, .3 + i * .285, math.sin(a) * 5.35, .75, .05, .3, ry=-a, day=True)
            if i % 2 == 0:
                thanh(k, "#c79a35", (math.cos(a) * 5.7, .3 + i * .285, math.sin(a) * 5.7), (math.cos(a) * 5.7, 1.3 + i * .285, math.sin(a) * 5.7), .04)
        Q = [(math.cos(i * .062) * 5.7, 1.3 + i * .285, math.sin(i * .062) * 5.7) for i in range(0, 27, 5)]
        for a, b in zip(Q, Q[1:]):
            thanh(k, "#c79a35", a, b, .05)
        for i in range(20):
            a, b = i * TAU / 20, (i + 1) * TAU / 20
            p, q = (math.sin(a) * 4.85, math.cos(a) * 4.85), (math.sin(b) * 4.85, math.cos(b) * 4.85)
            thanh(k, "#c79a35", (p[0], 7.6, p[1]), (p[0], 8.5, p[1]), .05)
            thanh(k, "#c79a35", (p[0], 8.5, p[1]), (q[0], 8.5, q[1]), .05)
        for s in (-1, 1):  # đường ống, van
            k.ong("#a9aca5", [(s * 1.2, .9, 4.8), (s * 1.2, .9, 5.7), (s * 1.2, .2, 5.9)], .2, 8)
            k.vanh("#8f3a30", s * 1.2, 1.4, 5.3, .22, .04, canh=8, ngang=3)
        k.tru("#b5b7b0", 0, 8.5, 0, .3, .3, .6, 8)
    xong(k, ao=1.6, dam=.4, tia=8)


def ben_cang(xa=False):
    """Đoạn bến 20x16, mặt y=0: tấm bê tông trên cọc, ray cẩu, bích neo, đệm va lốp."""
    k = Khoi("sg-ben-cang" + ("-xa" if xa else ""))
    with k.o("goc.be-tong"):
        for i in range(1 if xa else 4):
            for j in range(1 if xa else 3):
                w, d = (20, 16) if xa else (5, 16 / 3)
                H(k, "#b3aea2", 0 if xa else -7.5 + i * 5, -.5, 0 if xa else -16 / 3 + j * 16 / 3, w - .04 * (not xa), .5, d - .04 * (not xa), lech=.05)
        H(k, "#98938a", 0, -1.3, 0, 20, .85, 15.8, day=True)
        H(k, "#a8a398", 0, -2, 7.7, 20, 1.7, .8, day=True)
        for x in (-7.5, -2.5, 2.5, 7.5) if not xa else (-5, 5):
            for z in (-6, 0, 6):
                k.tru("#8b867c", x, -4.4, z, .5, .5, 6.4, 5 if xa else 8)
    H(k, "#c79a35", 0, 0, 7.75, 20, .22, .3)
    if not xa:
        for i in range(10):
            H(k, "#2f3436", -9 + i * 2, .005, 7.75, .9, .222, .305)
    # Cẩu đứng giữa hai ray: z = -6 và 4 (gốc cẩu ở z = -1)
    for z in (-6, 4):
        with k.o("goc"):
            H(k, "#6a6058", 0, 0, z, 20, .05, .22)
        if not xa:
            for s in (-.25, .25):
                tam(k, "#5d594f", 0, .012, z + s, 20, .14, rx=-V2)
    if xa:
        return xong(k, dam=.3)
    with k.o("goc"):
        for z in (-2.6, 1.2):
            for i in range(5):
                tam(k, "#d8d3c2", -8 + i * 4, .012, z, 2, .16, rx=-V2)
    for x in (-5, 5):  # bích neo gang
        with k.o("goc"):
            k.tien("#c79a35", [(0, .5), (.08, .5), (.1, .28), (.42, .24), (.5, .42), (.62, .4), (.66, .1)], 10, tam=(x, 6.7))
    for x in (-7.5, 0, 7.5):  # đệm va: tấm cao su và chùm lốp
        H(k, "#2b2e30", x, -2.1, 8.18, 1.3, 1.9, .2, day=True)
        for y in (-.75, -1.6):
            k.vanh("#23262a", x, y, 8.42, .42, .17, rx=V2, canh=12, ngang=5)
        for s in (-.5, .5):
            thanh(k, "#5d594f", (x + s, -.1, 8.12), (x + s, -.7, 8.42), .05)
    for y in range(6):  # thang sắt xuống nước
        H(k, "#8b8f8a", 3, -.5 - y * .4, 8.16, .6, .05, .05, day=True)
    for s in (-.3, .3):
        thanh(k, "#8b8f8a", (3 + s, .3, 8.14), (3 + s, -2.7, 8.14), .05)
    xong(k, ao=1.6, dam=.4, tia=8)


CHI = sys.argv[sys.argv.index("--chi") + 1].split(",") if "--chi" in sys.argv else None
for f in (nha_tho, cho, buu_dien, ubnd, nha_hat, bitexco, landmark, thap_kinh, van_phong, khach_san, chung_cu, benh_vien, cong_an, cau_sts, container, tau, nha_kho, bon_dau, ben_cang):
    if CHI and f.__name__ not in CHI:
        continue
    for xa_ in (False, True):
        f(xa_)
for a in NHA:
    for xa_ in (False, True):
        nha_ong(*a, xa=xa_)
for xa_ in (False, True):
    con_rua(2.45, xa_)
xuat_nhom("sai-gon", {})
