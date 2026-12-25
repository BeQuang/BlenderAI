"""Sân bay Tân Sơn Nhất: ga quốc tế T2, ga quốc nội, ống lồng, đài không lưu, nhà chứa máy bay, máy bay, sân đỗ, xe phục vụ.

Toạ độ trong các hàm là toạ độ riêng từng mô hình (mặt tiền +z, tức phía đường; lưng -z ra sân đỗ).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chung import *  # noqa: E402,F403

don_canh()
XANH = ("#3b8c80", "#489a8c", "#2f7a71", "#57a594")  # kính ngả lục như ngoài đời
TRANG, BAC, BT, THEP = "#e9ecea", "#cfd6d8", "#b9b7b0", "#a3adb1"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


# ----- đồ nghề riêng -----
def thanh(k, c, a, b, w, h=None, day=True):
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


def mat(k, c, *P):
    return k.them(P, [list(range(len(P)))], c)


def chu(k, c, loi, x, y, z, co, sau=.25, ry=0, giua=True):
    """Chữ nổi, ít mảnh. y là chân chữ."""
    d = bpy.data.curves.new("chu", "FONT")
    d.body, d.size, d.resolution_u, d.extrude = loi, co, 1, sau / 2
    d.font = bpy.data.fonts.load(FONT, check_existing=True)
    d.align_x = "CENTER" if giua else "LEFT"
    o = bpy.data.objects.new("chu", d)
    bpy.context.scene.collection.objects.link(o)
    me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    V, F = np.array([v.co for v in me.vertices]), [list(p.vertices) for p in me.polygons if p.area > 1e-5]
    bpy.data.objects.remove(o)
    with k.tai(x, y, z, ry=ry):
        k.them(V, F, c)


def luoi(k, c, xs, zs, f, o="goc", up=True, chon=None):
    """Mặt cong y=f(x,z) theo lưới. chon(i,j) -> ô màu khác hoặc None."""
    n, m = len(xs), len(zs)
    V = np.array([(x, f(x, z), z) for z in zs for x in xs])
    nhom = {}
    for j in range(m - 1):
        for i in range(n - 1):
            q = [j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1]
            nhom.setdefault((chon and chon(i, j)) or (o, c), []).append(q if up else q[::-1])
    for (oo, cc), F in nhom.items():
        dung = sorted({v for q in F for v in q})
        so = {v: i for i, v in enumerate(dung)}
        with k.o(oo):
            k.them(V[dung], [[so[v] for v in q] for q in F], cc)


def riem(k, c, P, day, huong):
    """Diềm mái theo đường điểm P; huong = +1/-1 lật mặt."""
    n = len(P)
    V = [*P, *[(x, y - day, z) for x, y, z in P]]
    F = [[i, n + i, n + i + 1, i + 1] for i in range(n - 1)]
    k.them(V, F if huong > 0 else [f[::-1] for f in F], c)


def vach_kinh(k, a, b, n, y0, dinh, hang, day=.12, sang=.94, no=THEP):
    """Vách kính từ a tới b (x,z), nhìn từ ngoài thì a ở bên trái. dinh(x,z): mép trên."""
    a, b = np.array(a, float), np.array(b, float)
    P = [a + (b - a) * i / n for i in range(n + 1)]
    t = (b - a) / np.linalg.norm(b - a)
    ra = np.array([-t[1], t[0]]) * .06  # hướng ra ngoài
    Y = [y0 + (dinh(*p) - y0) * np.arange(hang + 1)[:, None][:, 0] / hang for p in P]
    for i in range(n):
        for j in range(hang):
            with k.o("den.kinh" if rng.random() < sang else "goc.kinh"):
                mat(k, XANH[rng.integers(4)], (P[i][0], Y[i][j], P[i][1]), (P[i + 1][0], Y[i + 1][j], P[i + 1][1]), (P[i + 1][0], Y[i + 1][j + 1], P[i + 1][1]), (P[i][0], Y[i][j + 1], P[i][1]))
    with k.o("goc"):
        for i in range(n + 1):
            p = P[i] + ra
            thanh(k, no, (p[0], y0, p[1]), (p[0], Y[i][-1], p[1]), day, day * 1.8, day=False)
        for j in range(1, hang):
            for i in range(0, n, 4):
                e = min(n, i + 4)
                p, q = P[i] + ra, P[e] + ra
                thanh(k, no, (p[0], Y[i][j], p[1]), (q[0], Y[e][j], q[1]), day * .8, day * .8, day=False)


# ===== GA QUỐC TẾ T2: thân 112 x 26, tâm (0,0); cầu cạn z 13..21.5, dốc hai đầu x 56..82 =====
W, D, SAN = 112, 26, 5.2


def mai2(x, z):
    vay = np.clip((z - 13) / 10, 0, 1) ** 2
    return 11.4 + 4.9 * max(0, 1 - (x / 62) ** 2) + 1.25 * math.cos(2 * math.pi * (z - 1) / 23) + .55 * vay * math.cos(x * TAU / 14)


def doc_len(t):
    return SAN * t ** 1.35


k = Khoi("tsn-ga-quoc-te")
xs, zs = np.linspace(-58.4, 58.4, 54), np.linspace(-17, 24, 17)
with k.o("goc"):
    luoi(k, "#dfe5e6", xs, zs, mai2, "goc", True, lambda i, j: ("den.kinh", "#8fb9b8") if i % 9 == 4 and 3 <= j <= 9 else None)
    luoi(k, "#d9dcd9", xs, zs, lambda x, z: mai2(x, z) - .55, "goc", False)
    for z, h in ((24, 1), (-17, -1)):
        riem(k, "#f2f4f3", [(x, mai2(x, z) + .02, z) for x in xs], .85, h)
    for x, h in ((-58.4, 1), (58.4, -1)):
        riem(k, "#f2f4f3", [(x, mai2(x, z) + .02, z) for z in zs], .85, h)
    for i in range(9):  # gờ mái chạy từ sân đỗ ra phía đường
        x = -56 + 14 * i
        P = [(x, mai2(x, z) + .12, z) for z in zs[::2]]
        for a, b in zip(P, P[1:]):
            thanh(k, "#f4f6f5", a, b, .5, .3, day=False)
duoi = lambda x, z: mai2(x, z) - .5  # noqa: E731
# Tầng trệt: ga đến, lùi vào dưới cầu cạn
with k.o("goc.be-tong"):
    hop_nhe(k, "#c9c7c0", 0, .12, 0, W, .24, D)
    for s in (-1, 1):
        hop_nhe(k, "#dcdad3", s * (W / 2 - .5), SAN / 2, 0, 1, SAN, D)
    hop_nhe(k, "#d8d6cf", 0, SAN - .35, 0, W + .4, .9, D + .4, day=True)
vach_kinh(k, (-W / 2 + 1, D / 2 - 1.6), (W / 2 - 1, D / 2 - 1.6), 32, .24, lambda x, z: SAN - .7, 1, sang=.9)
for i in range(8):  # cửa ga đến
    x = -49 + 14 * i
    with k.o("goc"):
        hop_nhe(k, "#e6e8e6", x, 1.75, D / 2 - .9, 5.2, 3.3, 1.5)
    with k.o("den.kinh"):
        for s in (-1, 1):
            tam(k, "#7fb3ae", x + s * 1.1, 1.55, D / 2 - .13, 2.1, 2.7)
    with k.o("den.tron"):
        tam(k, "#f3c23c", x, 3.15, D / 2 - .13, 1.1, .5)
# Lưng tầng trệt: khu hành lý, cửa cuốn
with k.o("goc.voi"):
    hop_nhe(k, "#c4c8c6", 0, SAN / 2, -D / 2 + .5, W - 2, SAN, 1)
for i in range(16):
    x = -52.5 + 7 * i
    with k.o("goc.ton"):
        tam(k, "#7d878b" if i % 3 else "#56636a", x, 1.9, -D / 2 - .06, 4.6, 3.6, ry=math.pi)
    with k.o("den.tron"):
        tam(k, "#ffe9b8", x, 4.15, -D / 2 - .06, 1.6, .22, ry=math.pi)
# Tầng đi: vách kính lớn hai mặt và hai đầu hồi
vach_kinh(k, (-W / 2, D / 2), (W / 2, D / 2), 40, SAN, duoi, 4)
vach_kinh(k, (W / 2, -D / 2), (-W / 2, -D / 2), 40, SAN, duoi, 4)
vach_kinh(k, (W / 2, D / 2), (W / 2, -D / 2), 8, SAN, duoi, 4)
vach_kinh(k, (-W / 2, -D / 2), (-W / 2, D / 2), 8, SAN, duoi, 4)
for i in range(8):  # cửa vào sảnh đi: khung trắng nhô ra, biển sáng
    x = -49 + 14 * i
    with k.o("goc"):
        hop_nhe(k, "#f0f2f1", x, SAN + 1.9, D / 2 + .5, 6, 3.8, 1.1)
    with k.o("den.kinh"):
        for s in (-1.5, -.5, .5, 1.5):
            tam(k, "#8cc0ba", x + s * 1.3, SAN + 1.5, D / 2 + 1.07, 1.22, 2.9)
    with k.o("goc"):
        tam(k, "#1d4f7c", x, SAN + 3.35, D / 2 + 1.07, 5.6, .66)
    with k.o("den.tron"):
        chu(k, "#ffffff", f"CỬA {i + 1}", x, SAN + 3.18, D / 2 + 1.1, .45, .02)
# Cột: hàng trụ tròn đỡ cầu cạn, cột chữ V trắng đỡ mái
for i in range(9):
    x = -56 + 14 * i
    with k.o("goc.be-tong"):
        k.tien("#c8c6bf", [(0, .62), (SAN - 1.2, .55), (SAN - .75, .95)], 10, dau=False, tam=(x, 20.2))
    if i in (0, 8):
        x *= .985
    for s in (-1, 1):
        q = (x + s * 3.1, duoi(x + s * 3.1, 20.3), 20.3)
        with k.o("goc"):
            k.ong("#f4f5f3", [(x, SAN, 20.3), (x + s * .35, SAN + 1.2, 20.3), q], [.42, .36, .22], 7)
            k.ong("#eceeec", [(x, SAN + 1.2, 20.3), (x + s * 1.2, duoi(x, 14) - .1, 14.2)], [.2, .16], 5)
# Cầu cạn: mặt nhựa, vỉa hè trả khách, lan can kính, dốc hai đầu
Z0, Z1 = 13.0, 21.5
with k.o("goc.nhua-duong"):
    mat(k, "#62656b", (-56, SAN, 21.2), (56, SAN, 21.2), (56, SAN, 15.4), (-56, SAN, 15.4))
with k.o("goc.gach-san"):
    hop_nhe(k, "#cfc9bd", 0, SAN + .05, 14.2, W, .12, 2.4)
with k.o("goc.be-tong"):
    mat(k, "#aaa8a1", (-56, SAN - .8, Z0), (56, SAN - .8, Z0), (56, SAN - .8, Z1), (-56, SAN - .8, Z1))
    hop_nhe(k, "#e4e4df", 0, SAN - .25, Z1, W, 1.3, .35, day=True)
with k.o("goc"):
    for i in range(18):
        x = -51 + 6 * i
        mat(k, "#f1efe6", (x - 1.5, SAN + .03, 18.4), (x + 1.5, SAN + .03, 18.4), (x + 1.5, SAN + .03, 18.25), (x - 1.5, SAN + .03, 18.25))
    for x in (-21, 7, 35):
        for j in range(7):
            mat(k, "#f1efe6", (x - 2, SAN + .03, 21 - j * .8), (x + 2, SAN + .03, 21 - j * .8), (x + 2, SAN + .03, 20.6 - j * .8), (x - 2, SAN + .03, 20.6 - j * .8))
n = 10
for s in (-1, 1):
    T = np.linspace(0, 1, n + 1)
    X = [s * (82 - 26 * t) for t in T]
    for i in range(n):
        a, b, ya, yb = X[i], X[i + 1], doc_len(T[i]) + .05, doc_len(T[i + 1]) + .02
        if s > 0:
            a, b, ya, yb = b, a, yb, ya
        with k.o("goc.nhua-duong"):
            mat(k, "#62656b", (a, ya, Z1), (b, yb, Z1), (b, yb, Z0), (a, ya, Z0))
        with k.o("goc.be-tong"):
            for z, h in ((Z1, 1), (Z0, -1)):
                P = [(a, 0, z), (b, 0, z), (b, yb + .85, z), (a, ya + .85, z)]
                mat(k, "#d5d3cb", *(P if h > 0 else P[::-1]))
                P = [(a, ya - .1, z - h * .3), (b, yb - .1, z - h * .3), (b, yb + .85, z - h * .3), (a, ya + .85, z - h * .3)]
                mat(k, "#c9c7bf", *(P[::-1] if h > 0 else P))
                P = [(a, ya + .85, z), (b, yb + .85, z), (b, yb + .85, z - h * .3), (a, ya + .85, z - h * .3)]
                mat(k, "#e2e0d9", *(P if h > 0 else P[::-1]))
with k.o("goc.be-tong"):  # vách bịt đầu cao của dốc
    for s in (-1, 1):
        P = [(s * 56.05, 0, Z1), (s * 56.05, 0, Z0), (s * 56.05, SAN - .1, Z0), (s * 56.05, SAN - .1, Z1)]
        mat(k, "#cfcdc5", *(P[::-1] if s > 0 else P))
with k.o("goc"):
    for y in (.55, 1.05):
        thanh(k, "#dfe3e4", (-56, SAN + .4 + y * .8, Z1), (56, SAN + .4 + y * .8, Z1), .09, day=False)
    for i in range(29):
        thanh(k, "#dfe3e4", (-56 + 4 * i, SAN + .3, Z1), (-56 + 4 * i, SAN + 1.25, Z1), .08, day=False)
# Đèn dưới mái đón và dưới gầm cầu
with k.o("sang"):
    for i in range(16):
        x = -52.5 + 7 * i
        for z in (16.2, 18.8):
            y = duoi(x, z) - .12
            mat(k, "#fff3d6", (x - 1.3, y, z - .15), (x + 1.3, y, z - .15), (x + 1.3, y, z + .15), (x - 1.3, y, z + .15))
        mat(k, "#fff3d6", (x - .8, SAN - .84, 16.8), (x + .8, SAN - .84, 16.8), (x + .8, SAN - .84, 17.1), (x - .8, SAN - .84, 17.1))
# Chữ tên ga dựng trên mép mái: phía đường thật to, phía sân đỗ một hàng dài
with k.o("den.tron"):
    chu(k, "#e8483a", "TÂN SƠN NHẤT", 0, mai2(0, 23) + 1.0, 23, 4.3, .5)
    chu(k, "#2a5f9e", "CẢNG HÀNG KHÔNG QUỐC TẾ TÂN SƠN NHẤT", 0, mai2(0, -16) + .5, -16, 2.1, .3, ry=math.pi)
with k.o("goc"):
    for z, w, y1 in ((22.6, 34, 1.3), (-15.6, 56, .6)):
        for i in range(-4, 5):
            x = i * w / 8
            thanh(k, THEP, (x, mai2(x, z), z), (x, mai2(0, z) + y1 + 1, z), .14, day=False)
        thanh(k, THEP, (-w / 2, mai2(0, z) + y1 - .3, z), (w / 2, mai2(0, z) + y1 - .3, z), .18)
    # máy lạnh, ống thông gió nóc
for i in range(8):
    x = -45.5 + 13 * i
    with k.o("goc.ton"):
        hop_nhe(k, "#b4babb", x, mai2(x, -10) + .5, -10, 3.2, 1.3, 2.2, lech=.05)
xong(k)

k = Khoi("tsn-ga-quoc-te-xa")
xs, zs = np.linspace(-58.4, 58.4, 13), np.array([-17, -10, 1, 12, 18, 24])
mx = lambda x, z: 11.4 + 4.9 * max(0, 1 - (x / 62) ** 2) + 1.25 * math.cos(2 * math.pi * (z - 1) / 23)  # noqa: E731
luoi(k, "#dfe5e6", xs, zs, mx, "goc")
luoi(k, "#b9bcb9", xs, zs, lambda x, z: mx(x, z) - .6, "goc", False)
riem(k, "#f2f4f3", [(x, mx(x, 24), 24) for x in xs], .85, 1)
riem(k, "#f2f4f3", [(x, mx(x, -17), -17) for x in xs], .85, -1)
with k.o("goc.voi"):
    hop_nhe(k, "#a9b0ae", 0, SAN / 2, 0, W, SAN, D - 1.6)
for a, b, n in (((-56, 13), (56, 13), 8), ((56, -13), (-56, -13), 8), ((56, 13), (56, -13), 1), ((-56, -13), (-56, 13), 1)):
    for i in range(n):
        p, q = [np.array(a) + (np.array(b) - np.array(a)) * j / n for j in (i, i + 1)]
        with k.o("den.kinh" if i % 9 != 4 else "goc.kinh"):
            mat(k, XANH[i % 4], (p[0], SAN, p[1]), (q[0], SAN, q[1]), (q[0], mx(*q) - .4, q[1]), (p[0], mx(*p) - .4, p[1]))
with k.o("goc.nhua-duong"):
    mat(k, "#62656b", (-56, SAN, Z1), (56, SAN, Z1), (56, SAN, Z0), (-56, SAN, Z0))
    for s in (-1, 1):
        for t0, t1 in ((0, .5), (.5, 1)):
            P = [(s * (82 - 26 * t0), doc_len(t0) + .05, Z1), (s * (82 - 26 * t1), doc_len(t1), Z1), (s * (82 - 26 * t1), doc_len(t1), Z0), (s * (82 - 26 * t0), doc_len(t0) + .05, Z0)]
            mat(k, "#62656b", *(P if s < 0 else P[::-1]))
with k.o("goc.be-tong"):
    hop_nhe(k, "#e4e4df", 0, SAN - .1, Z1, W, 1.7, .35, day=True)
    for s in (-1, 1):
        P = [(s * 82, 0, Z1), (s * 56, 0, Z1), (s * 56, SAN + .85, Z1), (s * 69, doc_len(.5) + .85, Z1), (s * 82, .9, Z1)]
        mat(k, "#d5d3cb", *(P if s < 0 else P[::-1]))
        mat(k, "#d5d3cb", *[(x, y, Z0) for x, y, _ in (P[::-1] if s < 0 else P)])
for i in range(9):
    x = -55.5 + 111 / 8 * i
    thanh(k, "#c8c6bf", (x, 0, 20.2), (x, SAN, 20.2), 1, day=False)
    for s in (-1, 1):
        thanh(k, "#f4f5f3", (x, SAN, 20.3), (x + s * 3, mx(x, 20) - .5, 20.3), .55, day=False)
with k.o("den.tron"):
    for i in range(12):
        if i not in (3, 7):
            tam(k, "#e8483a", -18 + i * 3.3, mx(0, 23) + 2.6, 23, 2.3, 2.9)
    for i in range(9):
        tam(k, "#2a5f9e", -25 + i * 6.2, mx(0, -16) + 1.3, -16, 4.6, 1.3, ry=math.pi)
xong(k, dam=0)

# ===== GA QUỐC NỘI: thân 56 x 20, mái lượn như tà áo, cột chữ Y trắng =====
SAO = 56


def mai1(x, z):
    return 9.2 + 1.0 * math.sin(x / 56 * 2 * TAU + .8) * (.5 + .5 * np.clip((z + 12) / 27, 0, 1)) + 1.7 * np.clip((z - 2) / 13, 0, 1) ** 1.6 + 1.1 * (1 - (x / 31) ** 2)


k = Khoi("tsn-ga-quoc-noi")
xs, zs = np.linspace(-29, 29, 37), np.linspace(-12.5, 15.5, 11)
luoi(k, "#e6e9e8", xs, zs, mai1, "goc", True, lambda i, j: ("den.kinh", "#8fb9b8") if i % 6 == 2 and 2 <= j <= 6 else None)
luoi(k, "#c79a68", xs, zs, lambda x, z: mai1(x, z) - .5, "goc.go", False)
for z, h in ((15.5, 1), (-12.5, -1)):
    riem(k, "#f6f7f6", [(x, mai1(x, z) + .02, z) for x in xs], .75, h)
for x, h in ((-29, 1), (29, -1)):
    riem(k, "#f6f7f6", [(x, mai1(x, z) + .02, z) for z in zs], .75, h)
duoi1 = lambda x, z: mai1(x, z) - .45  # noqa: E731
with k.o("goc.gach-san"):
    hop_nhe(k, "#d3cec3", 0, .09, 2, 60, .18, 26)
vach_kinh(k, (-28, 10), (28, 10), 20, .18, duoi1, 3)
vach_kinh(k, (28, -10), (-28, -10), 20, 4.4, duoi1, 2)
for a, b in (((28, 10), (28, -10)), ((-28, -10), (-28, 10))):
    vach_kinh(k, a, b, 6, .18, duoi1, 3)
with k.o("goc.voi"):
    hop_nhe(k, "#d9d6cd", 0, 2.2, -9.7, 56, 4.4, .8)
for i in range(8):
    with k.o("goc.ton"):
        tam(k, "#7d878b", -24.5 + 7 * i, 1.8, -10.16, 4.4, 3.3, ry=math.pi)
for i in range(4):
    x = -21 + 14 * i
    with k.o("goc"):
        hop_nhe(k, "#f3f4f3", x, 1.9, 10.6, 6, 3.6, 1.4)
    with k.o("den.kinh"):
        for s in (-1.5, -.5, .5, 1.5):
            tam(k, "#8cc0ba", x + s * 1.3, 1.6, 11.32, 1.22, 2.8)
    with k.o("goc"):
        tam(k, "#c8562f", x, 3.38, 11.32, 5.6, .55)
for i in range(6):  # cột chữ Y
    x = -25 + 10 * i
    with k.o("goc.voi"):
        k.ong("#f7f7f4", [(x, .1, 13.4), (x, 3.6, 13.4)], [.42, .34], 8)
        for s in (-1, 1):
            k.ong("#f7f7f4", [(x, 3.3, 13.4), (x + s * .9, 5, 13.4), (x + s * 2.7, duoi1(x + s * 2.7, 13.4), 13.4)], [.33, .28, .2], 7)
    with k.o("goc.be-tong"):
        k.tien("#a9a69d", [(0, 1.25), (.55, 1.35)], 10, tam=(x, 13.4))
    k.cau("#4c7d3a", x, .7, 13.4, 1.05, .45, 1.05, muc=1)
with k.o("sang"):
    for i in range(12):
        x = -27.5 + 5 * i
        y = duoi1(x, 12) - .14
        mat(k, "#fff0cc", (x - 1.2, y, 11.9), (x + 1.2, y, 11.9), (x + 1.2, y, 12.1), (x - 1.2, y, 12.1))
with k.o("den.tron"):
    chu(k, "#d8433a", "GA QUỐC NỘI", 0, mai1(0, 14.6) + .75, 14.6, 2.3, .35)
with k.o("goc"):
    thanh(k, THEP, (-10, mai1(0, 14.4) + .65, 14.4), (10, mai1(0, 14.4) + .65, 14.4), .16)
    for i in range(-3, 4):
        thanh(k, THEP, (i * 3.2, mai1(i * 3.2, 14.4), 14.4), (i * 3.2, mai1(0, 14.4) + 1.6, 14.4), .12, day=False)
for x in (-21, -7, 7, 21):
    with k.o("goc.ton"):
        hop_nhe(k, "#b4babb", x, mai1(x, -8) + .45, -8, 2.8, 1.1, 1.9, lech=.05)
xong(k)

k = Khoi("tsn-ga-quoc-noi-xa")
xs, zs = np.linspace(-29, 29, 13), np.array([-12.5, 2, 9, 15.5])
luoi(k, "#e6e9e8", xs, zs, mai1, "goc")
luoi(k, "#a9845c", xs, zs, lambda x, z: mai1(x, z) - .8, "goc.go", False)
riem(k, "#f6f7f6", [(x, mai1(x, 15.5), 15.5) for x in xs], .75, 1)
riem(k, "#f6f7f6", [(x, mai1(x, -12.5), -12.5) for x in xs], .75, -1)
for a, b, n in (((-28, 10), (28, 10), 8), ((28, -10), (-28, -10), 4), ((28, 10), (28, -10), 1), ((-28, -10), (-28, 10), 1)):
    for i in range(n):
        p, q = [np.array(a) + (np.array(b) - np.array(a)) * j / n for j in (i, i + 1)]
        with k.o("den.kinh" if i % 9 != 4 else "goc.kinh"):
            mat(k, XANH[i % 4], (p[0], 0, p[1]), (q[0], 0, q[1]), (q[0], mai1(*q) - .3, q[1]), (p[0], mai1(*p) - .3, p[1]))
with k.o("goc.voi"):
    hop_nhe(k, "#d9d6cd", 0, 2.2, -10, 56, 4.4, .5)
for i in range(6):
    x = -25 + 10 * i
    thanh(k, "#f7f7f4", (x, 0, 13.4), (x, 3.6, 13.4), .7, day=False)
    for s in (-1, 1):
        thanh(k, "#f7f7f4", (x, 3.4, 13.4), (x + s * 2.6, mai1(x, 13.4) - .4, 13.4), .5, day=False)
with k.o("den.tron"):
    for i in (0, 1, 3, 4, 5, 6, 8, 9, 10):
        tam(k, "#d8433a", -8.7 + i * 1.75, mai1(0, 14.6) + 1.6, 14.6, 1.25, 1.6)
xong(k, dam=0)

# ===== ỐNG LỒNG: gốc ở chân vách sau ga, ngay trục máy bay; cửa máy bay ở (1.95, 3.4, -12.6) =====
Y0 = 3.35


def hop_ong(k, a, b, w, h, y0, y1, c, kinh=True):
    """Một đoạn hành lang kín từ a tới b (x,z), sàn cao y0 -> y1."""
    a, b = np.array(a, float), np.array(b, float)
    L = np.linalg.norm(b - a)
    t = (b - a) / L
    n = np.array([t[1], -t[0]])

    def P(u, s, y):
        q = a + t * u * L + n * s * w / 2
        return (q[0], y0 + (y1 - y0) * u + y, q[1])
    with k.o("goc"):
        for s in (1, -1):
            q = [P(0, s, 0), P(1, s, 0), P(1, s, h), P(0, s, h)]
            mat(k, c, *(q if s < 0 else q[::-1]))
        mat(k, "#eef0ef", P(0, -1, h), P(1, -1, h), P(1, 1, h), P(0, 1, h))
        mat(k, "#80878a", P(0, 1, 0), P(1, 1, 0), P(1, -1, 0), P(0, -1, 0))
    if kinh:
        m = max(2, round(L / 1.9))
        for s in (1, -1):
            for i in range(m):
                with k.o("den.kinh"):
                    q = [P((i + .12) / m, s * 1.02, .95), P((i + .88) / m, s * 1.02, .95), P((i + .88) / m, s * 1.02, h - .45), P((i + .12) / m, s * 1.02, h - .45)]
                    mat(k, XANH[i % 4], *(q if s < 0 else q[::-1]))
    with k.o("goc"):
        for u in np.linspace(0, 1, max(2, round(L / 2.4))):
            for s in (1, -1):
                thanh(k, "#aeb6b9", P(u, s * 1.04, -.1), P(u, s * 1.04, h + .1), .14, day=False)
            thanh(k, "#aeb6b9", P(u, 1.04, h + .06), P(u, -1.04, h + .06), .14, day=False)


def ong_long(ten, xa=False):
    k = Khoi(ten)
    R, C = (12.0, -5.2), (5.0, -12.1)
    hop_ong(k, (12.0, .4), (12.0, -3.8), 2.9, 2.8, 4.1, 4.1, "#dfe3e2", not xa)
    v = np.array(C) - np.array(R)
    m = np.array(R) + v * .5
    hop_ong(k, np.array(R) + v * .1, m + v * .06, 3.1, 2.9, 4.0, 3.75, "#e4e8e7", not xa)
    hop_ong(k, m, C, 2.7, 2.6, 3.85, Y0, "#d3dadb", not xa)
    hop_ong(k, (5.6, -12.6), (2.35, -12.6), 3.0, 2.7, Y0, Y0, "#e4e8e7", False)
    with k.o("goc.vai"):  # chụp xếp ôm thân máy bay
        for i in range(1 if xa else 3):
            thanh(k, "#3d4246", (2.3 - i * .13, Y0 + 1.35, -11.05), (2.3 - i * .13, Y0 + 1.35, -14.15), .11 if not xa else .4, 2.9 - i * .12)
    with k.o("goc.be-tong"):
        k.tien("#c9c7c0", [(0, 1.5), (.35, 1.3), (.4, .75), (3.9, .65)], 6 if xa else 12, dau=False, tam=R)
    with k.o("goc"):
        k.tien("#e4e8e7", [(3.9, 1.9), (6.95, 1.9), (7.25, 1.2)], 8 if xa else 16, tam=R)
    # chân bánh xe nâng hạ
    q = np.array(R) + v * .72
    e = np.array([v[1], -v[0]]) / np.linalg.norm(v)
    with k.o("goc"):
        for s in (-1, 1):
            p = q + e * s * 1.75
            thanh(k, "#d8a92f", (p[0], .5, p[1]), (p[0], 4.0, p[1]), .38, day=False)
        a, b = q + e * 1.9, q - e * 1.9
        thanh(k, "#d8a92f", (a[0], .75, a[1]), (b[0], .75, b[1]), .5)
        thanh(k, "#8d9598", (a[0], 3.55, a[1]), (b[0], 3.55, b[1]), .35)
    if not xa:
        for s in (-1, 1):
            for w in (-.35, .35):
                p = q + e * (s * 1.3 + w)
                with k.tai(p[0], .5, p[1], ry=math.atan2(e[0], e[1])):
                    k.tien("#25282b", [(-.14, .3), (-.13, .5), (.13, .5), (.14, .3)], 10) if False else None
                    k.ong("#25282b", [(0, 0, -.15), (0, 0, .15)], .5, 12)
        # thang sắt xuống sân
        with k.o("goc"):
            for s in (-.45, .45):
                thanh(k, "#9aa3a7", (6.6, Y0, -14.3 + s), (11.4, .1, -14.3 + s), .1, .24)
                thanh(k, "#d8a92f", (6.6, Y0 + 1, -14.3 + s), (11.4, 1.1, -14.3 + s), .06)
            for i in range(12):
                hop_nhe(k, "#9aa3a7", 6.8 + i * .4, Y0 - .15 - i * .272, -14.3, .32, .05, .9, day=True)
            hop_nhe(k, "#9aa3a7", 5.9, Y0 - .05, -14.1, 1.5, .1, 1.3, day=True)
        with k.o("den.tron"):
            hop_nhe(k, "#ffcf5a", 3.0, Y0 + 2.95, -12.6, .3, .2, .3)
        with k.o("goc.be-tong"):
            for x, z in ((8.2, -13.8), (3.6, -9)):
                k.tien("#d9622b", [(0, .2), (.05, .2), (.6, .04)], 8, tam=(x + 5, z + 6))
    return xong(k, ao=1.2, dam=0 if xa else .2)


ong_long("tsn-ong-long")
ong_long("tsn-ong-long-xa", True)

# ===== ĐÀI KIỂM SOÁT KHÔNG LƯU cao 38 m (kể cả ăng ten 44) =====
for xa in (False, True):
    k = Khoi("tsn-dai-khong-luu" + ("-xa" if xa else ""))
    n = 8 if xa else 24
    with k.o("goc.be-tong"):
        k.tien("#d6d4cc", [(0, 4.3), (1, 4.0), (6, 3.35), (15, 2.85), (25, 2.65), (27, 3.0), (29, 4.5), (30.2, 5.5)], n, dau=False)
        k.tien("#e8e7e1", [(30.2, 5.55), (30.5, 5.55)], n)
        hop_nhe(k, "#dcdad2", 0, 2.4, 6, 15, 4.8, 9)
        hop_nhe(k, "#c3c2bb", 0, 4.95, 6, 15.6, .35, 9.6, day=True)
    with k.o("goc"):
        k.tien("#2f6ea3", [(28.05, 4.0), (28.75, 4.5)], n, dau=False)
    with k.o("goc"):
        k.tien("#eceeed", [(30.5, 4.3), (31.6, 4.4)], n, dau=False)
        k.tien("#f3f4f3", [(35.3, 5.1), (35.5, 6.0), (36.1, 6.0), (36.7, 4.2), (37.3, 1.5), (37.5, .2)], n)
    with k.o("den.kinh"):
        k.tien("#3f6f78", [(31.6, 4.4), (35.35, 5.25)], n, dau=False)
        for i in range(3 if not xa else 0):
            tam(k, "#6fa29c", -4.6 + i * 4.6, 2.4, 10.53, 3.4, 2.4)
        for s in (-1, 1):
            if not xa:
                tam(k, "#6fa29c", s * 7.53, 2.4, 6, 5.5, 2, ry=s * math.pi / 2)
    if not xa:
        with k.o("goc"):
            for i in range(8):  # gân đứng dọc thân
                a = TAU * i / 8 + TAU / 16
                P = [(math.sin(a) * r, y, math.cos(a) * r) for y, r in ((.5, 4.1), (6, 3.4), (15, 2.9), (25, 2.7), (27, 3.05), (29.8, 5.2))]
                for p, q in zip(P, P[1:]):
                    thanh(k, "#f0efe9", p, q, .42, .42, day=False)
        for i in range(4):  # ô thông gió giữa các gân
            a = TAU * i / 4
            for j in range(7):
                y = 6.5 + j * 2.7
                r = np.interp(y, [6, 15, 25], [3.35, 2.85, 2.65]) + .04
                with k.o("den.kinh" if j % 2 else "goc.kinh"):
                    tam(k, "#486c74", math.sin(a) * r, y, math.cos(a) * r, .7, 1.7, ry=a)
        with k.o("goc"):
            for y in (31, 31.5):
                k.vanh("#dfe3e4", 0, y, 0, 5.4, .04, canh=24, ngang=4)
            for i in range(24):
                a = TAU * i / 24
                thanh(k, "#dfe3e4", (math.sin(a) * 5.4, 30.5, math.cos(a) * 5.4), (math.sin(a) * 5.4, 31.5, math.cos(a) * 5.4), .06, day=False)
                if i % 2 == 0:
                    thanh(k, "#e8ebeb", (math.sin(a) * 4.45, 31.6, math.cos(a) * 4.45), (math.sin(a) * 5.3, 35.35, math.cos(a) * 5.3), .13, day=False)
            for x, z, h in ((1.6, .6, 41.5), (-1.4, 1.2, 40.6), (-.6, -1.8, 42)):
                thanh(k, "#d8dcdd", (x, 36.6, z), (x, h, z), .07, day=False)
            thanh(k, "#e3e6e6", (0, 38.2, 0), (0, 38.6, 0), 2.6, .35)
            k.cau("#f3f4f3", 2.6, 37.3, -1.8, .75, muc=2)
        hop_nhe(k, "#3d4246", 0, 1.4, 10.55, 1.8, 2.7, .15)
    with k.o("goc"):
        k.tien("#d6493c", [(37.4, .28), (40, .16)], 6, dau=False)
        k.tien("#f3f4f3", [(40, .16), (42, .1)], 6, dau=False)
        k.tien("#d6493c", [(42, .1), (44, .04)], 6, dau=False)
    with k.o("sang"):
        k.cau("#ff5a48", 0, 44.1, 0, .22, muc=1)
    xong(k, dam=0 if xa else .6)

# ===== NHÀ CHỨA MÁY BAY 31 x 22.5, cao 13, trống mặt trước =====
HW, HD, HT = 31, 22.5, 7.6


def vom(a):
    return (-math.cos(a) * HW / 2, HT + 5.2 * math.sin(a) ** .9)


for xa in (False, True):
    k = Khoi("tsn-hangar" + ("-xa" if xa else ""))
    n = 8 if xa else 22
    A = np.linspace(0, math.pi, n + 1)
    P = [vom(a) for a in A]
    zs = (HD / 2 + .8, -HD / 2 - .3)
    with k.o("goc.ton"):
        V = [(x * 1.02, y + .25, z) for x, y in P for z in zs]
        k.them(V, [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(n)], "#c3cccf")
        V = [(x * .995, y, z) for x, y in P for z in zs]
        k.them(V, [[2 * i + 1, 2 * i + 3, 2 * i + 2, 2 * i] for i in range(n)], "#8b9498")
        for s in (-1, 1):
            hop_nhe(k, "#b9c3c6", s * HW / 2, HT / 2, 0, .35, HT + .3, HD, day=False)
        for z in (-HD / 2 + .1, -HD / 2 - .1):
            q = [(P[0][0], 0, z), (P[-1][0], 0, z), *[(x, y, z) for x, y in P[::-1]]]
            mat(k, "#aeb9bd", *(q if z > -HD / 2 else q[::-1]))
    with k.o("mau.ton"):  # diềm trên cửa, cánh cửa lùa dồn hai bên
        m = 5.9
        V = [(x, max(y, m + 2) if False else y + .2, HD / 2 + .82) for x, y in P]
        low = [(x, 8.7 if abs(x) < 11.4 else 0, HD / 2 + .82) for x, y in P]
        for i in range(n):
            a, b = P[i], P[i + 1]
            z = HD / 2 + .82
            y0 = 9.0
            if min(a[1], b[1]) + .2 > y0 or max(a[1], b[1]) > y0:
                mat(k, "#ffffff", (a[0], min(y0, a[1]), z), (b[0], min(y0, b[1]), z), (b[0], b[1] + .25, z), (a[0], a[1] + .25, z))
        for s in (-1, 1):
            for j in range(3):
                hop_nhe(k, "#ffffff", s * (13.2 - j * .35), 4.5, HD / 2 + .55 - j * .3, 4.2, 9, .2)
    with k.o("goc.be-tong"):
        hop_nhe(k, "#aeaca5", 0, .03, .5, HW, .06, HD + 1)
    if not xa:
        with k.o("goc.kim-loai"):
            for j in range(5):  # vì kèo
                z = -HD / 2 + .7 + j * (HD - 1.2) / 4
                T = [vom(a) for a in np.linspace(.08, math.pi - .08, 11)]
                for p, q in zip(T, T[1:]):
                    thanh(k, "#dadfe0", (p[0] * .98, p[1] - .15, z), (q[0] * .98, q[1] - .15, z), .2, day=False)
                    thanh(k, "#c9cfd1", (p[0] * .93, p[1] - 1.0, z), (q[0] * .93, q[1] - 1.0, z), .14, day=False)
                    thanh(k, "#c9cfd1", (p[0] * .98, p[1] - .2, z), (q[0] * .93, q[1] - 1.0, z), .09, day=False)
                for s in (-1, 1):
                    thanh(k, "#dadfe0", (s * 15.05, 0, z), (s * 15.05, HT + .2, z), .4, day=False)
            for i in range(0, n + 1, 2):  # gờ tôn trên mái
                x, y = P[i]
                thanh(k, "#d6dddf", (x * 1.02, y + .3, zs[0]), (x * 1.02, y + .3, zs[1]), .16, day=False)
            for s in (-1, 1):
                for j in range(4):
                    thanh(k, "#c9d0d2", (s * 13.0 + s * (j * 1.3 - 1.9), .1, HD / 2 + .68), (s * 13.0 + s * (j * 1.3 - 1.9), 8.9, HD / 2 + .68), .1, day=False)
        for s in (-1, 1):
            for j in range(4):
                with k.o("den.kinh"):
                    tam(k, "#8fb4b8", s * (HW / 2 + .2), 5.6, -8.2 + j * 5.4, 3.6, 1.5, ry=s * math.pi / 2)
        with k.o("sang"):
            for z in (-6, 0, 6):
                for x in (-7, 0, 7):
                    hop_nhe(k, "#fff1cf", x, 11.0 if x else 11.6, z, 1.6, .15, .5, day=True)
        with k.o("goc.go"):  # kệ đồ nghề sát vách sau
            for x in (-11, -7.5, 9):
                hop_nhe(k, "#8a6a44", x, 1.0, -HD / 2 + 1.0, 2.6, 2, .9, lech=.1)
        hop_nhe(k, "#c0392f", 12.3, .9, -HD / 2 + 1.2, 1.4, 1.8, .8)
    else:
        with k.o("sang"):
            tam(k, "#ffe9bd", 0, 6, -HD / 2 + .3, 20, .5)
    xong(k, dam=0 if xa else .6)

# ===== MÁY BAY CHỞ KHÁCH THÂN HẸP dài 37 m, mũi hướng +z =====
VO_MB = [(18.5, .05, 3.35), (18.3, .42, 3.38), (17.8, .85, 3.47), (17.0, 1.28, 3.6), (16.0, 1.62, 3.72), (14.8, 1.85, 3.8), (13.2, 1.97, 3.85), (8, 1.98, 3.85), (0, 1.98, 3.85), (-6, 1.98, 3.85), (-8.5, 1.95, 3.88), (-11, 1.72, 4.08), (-13.5, 1.32, 4.42), (-16, .8, 4.85), (-17.8, .38, 5.15), (-18.5, .12, 5.25)]
_Z = np.array([v[0] for v in VO_MB])[::-1]
_R = np.array([v[1] for v in VO_MB])[::-1]
_Y = np.array([v[2] for v in VO_MB])[::-1]


def than(z, a, ho=0.0):
    """Điểm trên vỏ máy bay: a = 0 đỉnh, tăng về phía +x."""
    r, y = np.interp(z, _Z, _R) + ho, np.interp(z, _Z, _Y)
    return (math.sin(a) * r, y + math.cos(a) * r, z)


def canh(k, c, goc, ngon, day_=.13, o="goc", dung=False):
    """Cánh: goc/ngon = (x, y, z mép trước, dây cung). Mặt trên, dưới tách riêng cho cạnh gọn. dung: cánh đứng."""
    H = [(0, 0), (.12, .55), (.38, .6), (1, 0), (.4, -.4), (.12, -.4)]
    A, B = [[((x + dy * d * day_) if dung else x, y if dung else y + dy * d * day_, z - dx * d) for dx, dy in H] for x, y, z, d in (goc, ngon)]
    guong = (ngon[1] < goc[1]) if dung else ngon[0] < goc[0]
    with k.o(o):
        for ds in ((0, 1, 2, 3), (3, 4, 5, 0)):
            V = [A[i] for i in ds] + [B[i] for i in ds]
            F = [[i, i + 1, 5 + i, 4 + i] for i in range(3)]
            k.them(V, F if guong != dung else [f[::-1] for f in F], c)
        mat(k, c, *(B[::-1] if guong != dung else B))


for xa in (False, True):
    k = Khoi("tsn-may-bay" + ("-xa" if xa else ""))
    n = 10 if xa else 28
    An = np.linspace(0, TAU, n + 1)[:-1]
    st = [v[0] for v in VO_MB]
    if xa:
        st = [18.5, 17.4, 14.8, 8, -5.5, -8.5, -11, -16, -18.5]
    # vành cắt nghiêng ở đuôi để mảng sơn chéo
    def diem(z, a):
        n_ = np.clip((-z - 5) / 3, 0, 1) * np.clip((z + 13) / 2.5, 0, 1)
        return than(z + 1.5 * math.cos(a) * n_, a)
    V = np.array([diem(z, a) for z in st for a in An])
    N = []
    for i, z in enumerate(st):
        r0, r1 = np.interp([z - .3, z + .3], _Z, _R)
        y0, y1 = np.interp([z - .3, z + .3], _Z, _Y)
        for a in An:
            d = np.array([math.sin(a), math.cos(a), -(r1 - r0) / .6 - (y1 - y0) / .6 * math.cos(a)])
            if i == 0:
                d = np.array([0, 0, 1.0])
            N.append(d / np.linalg.norm(d))
    N = np.array(N)
    mang_ = {}
    for i in range(len(st) - 1):
        for j in range(n):
            bung = math.cos((j + .5) / n * TAU) < -.62
            oo = ("mau", "#ffffff") if st[i] <= -8.5 else ("goc", "#a9b1b6" if bung else "#f3f5f5")
            mang_.setdefault(oo, []).append([i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j])
    for (oo, cc), F in mang_.items():
        with k.o(oo):
            k.them(V, [f[::-1] for f in F], cc, phap=N)
    # cánh xuôi, winglet, cánh đuôi
    for s in (-1, 1):
        canh(k, "#c3cacd", (s * 1.2, 2.75, 4.6, 8.0), (s * 6.4, 3.05, 1.5, 4.4), .12)
        canh(k, "#cdd3d5", (s * 6.4, 3.05, 1.5, 4.4), (s * 17.0, 3.85, -3.9, 1.7), .11)
        canh(k, "#ffffff", (s * 17.0, 3.85, -3.9, 1.7), (s * 17.75, 6.0, -5.3, .7), .1, "mau")
        canh(k, "#d5dadb", (s * .6, 5.0, -13.2, 3.6), (s * 6.2, 5.55, -16.3, 1.5), .1)
        # động cơ
        with k.o("goc"):
            E = [(5.6, 1.0), (5.3, 1.13), (4.2, 1.2), (2.4, 1.08), (1.2, .82)] if not xa else [(5.6, 1.05), (4, 1.2), (1.2, .85)]
            m = 6 if xa else 18
            aa = np.linspace(0, TAU, m, endpoint=False)
            V2 = [(s * 5.75 + math.sin(a) * r, 1.72 + math.cos(a) * r, z) for z, r in E for a in aa]
            F2 = [[i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(len(E) - 1) for j in range(m)]
            k.them(V2[m:], [[q - m for q in f] for f in F2[m:]], "#eef1f1") if not xa else k.them(V2, F2, "#eef1f1")
            if not xa:
                k.them(V2[:2 * m], F2[:m], "#b8bfc3")
                V3 = [(s * 5.75 + math.sin(a) * r, 1.72 + math.cos(a) * r, z) for z, r in ((5.6, 1.0), (4.7, .93)) for a in aa]
                k.them(V3, [f[::-1] for f in F2[:m]], "#8f979b")
                for i in range(12):  # cánh quạt
                    a = i / 12 * TAU
                    p = lambda r, b, z: (s * 5.75 + math.sin(a + b) * r, 1.72 + math.cos(a + b) * r, z)  # noqa: E731
                    mat(k, "#5b6469", p(.2, 0, 4.8), p(.93, .05, 4.72), p(.93, .42, 4.85), p(.2, .42, 4.85))
                k.ong("#c9cfd2", [(s * 5.75, 1.72, 4.7), (s * 5.75, 1.72, 5.15)], [.3, .03], 10)
                k.ong("#6f777b", [(s * 5.75, 1.72, 1.7), (s * 5.75, 1.72, .5)], [.6, .28], 12)
            mat(k, "#3a4146", *[(s * 5.75 + math.sin(a) * .93, 1.72 + math.cos(a) * .93, 4.68) for a in aa[::-1]])
            canh(k, "#dfe4e5", (s * 5.75, 2.75, 3.6, 4.6), (s * 5.75, 3.05, 2.2, 3.4), .05, "goc", True)
        with k.o("mau"):
            if not xa:
                V4 = [(s * 5.75 + math.sin(a) * r, 1.72 + math.cos(a) * r, z) for z, r in ((3.6, 1.185), (2.7, 1.12)) for a in aa]
                k.them(V4, F2[:m], "#ffffff")
    canh(k, "#ffffff", (0, 5.2, -10.9, 6.6), (0, 11.9, -16.6, 2.3), .09, "mau", True)
    # đoá sen cách điệu trên cánh đuôi
    for s in (-1, 1):
        for g, L in ((0, 1.5), (.62, 1.3), (-.62, 1.3), (1.2, 1.05), (-1.2, 1.05)) if not xa else ((0, 1.6), (.8, 1.3), (-.8, 1.3)):
            y0, z0 = 7.9, -15.3
            e, f = np.array([math.cos(g), math.sin(g)]), np.array([-math.sin(g), math.cos(g)])
            q = [np.array([y0, z0]) + e * u * L + f * w * L for u, w in ((0, 0), (.5, .2), (1, 0), (.5, -.2))]
            q = [(s * .3, p[0], p[1]) for p in q]
            mat(k, "#fff6ee", *(q if s < 0 else q[::-1]))
    # cửa sổ, cửa ra vào, buồng lái
    if xa:
        for s in (-1, 1):
            q = [than(z, s * a, .03) for z, a in ((13, 1.52), (-8, 1.52), (-8, 1.36), (13, 1.36))]
            with k.o("goc"):
                mat(k, "#7b868d", *(q if s < 0 else q[::-1]))
    else:
        for s in (-1, 1):
            for i in range(38):
                z = 12.0 - i * .54
                if i in (18, 20):
                    continue
                q = [than(z + u, s * a, .015) for u, a in ((.13, 1.55), (-.13, 1.55), (-.13, 1.36), (.13, 1.36))]
                with k.o("den.kinh" if rng.random() < .8 else "goc.kinh"):
                    mat(k, "#33434d", *(q if s < 0 else q[::-1]))
            for z, w in ((13.35, .45), (-9.6, .42), (2.1, .3)):
                P = [than(z + u, s * a, .02) for u, a in ((w, 1.75), (-w, 1.75), (-w, 1.0), (w, 1.0))]
                for a, b in zip(P, P[1:] + P[:1]):
                    thanh(k, "#7d878c", a, b, .05, day=False)
    for s in (-1, 1):  # kính buồng lái: ba ô mỗi bên
        for (z0, a0), (z1, a1) in (((16.75, .05), (16.55, .52)), ((16.5, .58), (15.95, .95)), ((15.85, .98), (15.0, 1.12))):
            q = [than(z0, s * a0, .02), than(z1, s * a1, .02), than(z1 - .75, s * (a1 - .16), .02), than(z0 - .85, s * max(a0 - .02, .04), .02)]
            if z0 < 16:
                q = [than(z0, s * a0, .02), than(z0, s * (a0 + .3), .02), than(z1, s * (a1 + .12), .02), than(z1, s * (a1 - .1), .02)]
            with k.o("goc.kinh"):
                mat(k, "#1f2a31", *(q if s < 0 else q[::-1]))
    # vạch sơn mảnh dọc thân
    for s in (-1, 1):
        q = [than(z, s * a, .012) for z, a in ((13.8, 1.98), (-7, 1.98), (-7.5, 1.88), (13.0, 1.9))]
        with k.o("mau"):
            mat(k, "#ffffff", *(q if s < 0 else q[::-1]))
    # càng
    with k.o("goc"):
        for x, z, r in ((0, 13.0, .38), (-3.8, -1.4, .58), (3.8, -1.4, .58)):
            thanh(k, "#b9c0c3", (x, r, z), (x, 2.4 if x == 0 else 2.9, z), .2, day=False)
            for e in (-.3, .3):
                k.ong("#24272a", [(x + e - .13, r, z), (x + e + .13, r, z)], r, 6 if xa else 12)
    if not xa:
        with k.o("den.tron"):
            tam(k, "#ff4a3a", 17.72, 6.05, -5.2, .15, .15)
        with k.o("goc"):
            k.ong("#9aa2a6", [(0, 5.25, -18.4), (0, 5.3, -18.75)], [.2, .14], 8)
            thanh(k, "#dfe3e4", (0, 5.8, 5), (0, 6.15, 4.8), .06, .4)
    xong(k, ao=2, dam=0 if xa else .5)

# ===== XE PHỤC VỤ MẶT ĐẤT, đầu xe hướng +z =====


def banh(k, ds, r=.42, b=.26):
    for x, z in ds:
        k.ong("#24272a", [(x - b / 2, r, z), (x + b / 2, r, z)], r, 10)
        for s in (-1, 1):
            k.ong("#aab1b4", [(x + s * b / 2, r, z), (x + s * (b / 2 + .01), r, z)], [r * .5, r * .45], 8)


def cabin(k, c, z, w=2.1, h=1.5, d=1.7, y=.6):
    with k.o("goc"):
        hop_nhe(k, c, 0, y + h * .25, z, w, h * .5, d)
        hop_nhe(k, c, 0, y + h * .72, z - .08, w * .96, h * .5, d * .85, tren=(.92, .85))
    with k.o("goc.kinh"):
        tam(k, "#31444e", 0, y + h * .73, z + d * .36 + .02, w * .82, h * .36, rx=-.12)
        for s in (-1, 1):
            tam(k, "#31444e", s * (w * .47 + .02), y + h * .73, z - .05, d * .6, h * .34, ry=s * math.pi / 2)
    with k.o("sang"):
        for s in (-1, 1):
            tam(k, "#fff2c8", s * w * .36, y + h * .22, z + d / 2 + .02, .3, .18)


k = Khoi("tsn-xe-thang")  # xe thang lên cửa máy bay
cabin(k, "#eceeed", 2.6)
with k.o("goc"):
    hop_nhe(k, "#d9a42c", 0, .7, -.4, 2.1, .35, 6.4, day=True)
    for s in (-1, 1):
        thanh(k, "#eceeed", (s * .8, .9, -3.6), (s * .8, 3.9, 2.4), .12, .3)
        thanh(k, "#e0e4e5", (s * .82, 1.95, -3.6), (s * .82, 4.95, 2.4), .07)
        thanh(k, "#e0e4e5", (s * .82, 4.95, 2.4), (s * .82, 4.95, 4.1), .07)
        for t in np.linspace(0, 1, 7):
            thanh(k, "#e0e4e5", (s * .82, .9 + 3 * t, -3.6 + 6 * t), (s * .82, 1.95 + 3 * t, -3.6 + 6 * t), .05, day=False)
    for i in range(14):
        hop_nhe(k, "#9ba4a8", 0, 1.0 + i * .22, -3.5 + i * .43, 1.55, .06, .4, day=True)
    hop_nhe(k, "#b9c0c2", 0, 3.95, 3.3, 1.75, .14, 1.9, day=True)
    for z in (-1, 1.2):
        for s in (-1, 1):
            thanh(k, "#7d868a", (s * .75, .8, z - .8), (s * .75, 1.9 + z * .5, z + .7), .12, day=False)
with k.o("goc"):
    for s in (-1, 1):
        q = [(s * .87, .95, -3.6), (s * .87, 3.95, 2.4), (s * .87, 4.6, 2.4), (s * .87, 1.6, -3.6)]
        mat(k, "#2f8f86", *(q if s < 0 else q[::-1]))
banh(k, [(-.95, 2.5), (.95, 2.5), (-.95, -2.2), (.95, -2.2)])
xong(k, ao=1.2)

k = Khoi("tsn-xe-bon")  # xe bồn nhiên liệu
cabin(k, "#e8eaea", 4.0, h=1.9, w=2.35)
with k.o("goc"):
    hop_nhe(k, "#5a6367", 0, .8, -.3, 1.9, .3, 9)
    k.ong("#e9edee", [(0, 2.0, 2.7), (0, 2.0, 2.5), (0, 2.0, -4.3), (0, 2.0, -4.55)], [.7, 1.12, 1.12, .7], 18)
    for z in (1.6, -.9, -3.4):
        k.vanh("#b4bcbf", 0, 2.0, z, 1.13, .05, rx=math.pi / 2, canh=18, ngang=4)
        k.tru("#8c9598", 0, 3.2, z, .28, .3, .2, 10)
    thanh(k, "#b4bcbf", (0, 3.25, 2.2), (0, 3.25, -4), .7, .05)
with k.o("goc"):
    k.ong("#d2602c", [(0, 2.0, .9), (0, 2.0, .2)], 1.14, 18)
    hop_nhe(k, "#c9452f", 0, 1.1, -4.4, 2.1, .7, .5)
    chu(k, "#c9452f", "DỄ CHÁY", 1.16, 1.85, -2.1, .55, .02, ry=math.pi / 2)
    chu(k, "#c9452f", "DỄ CHÁY", -1.16, 1.85, -2.1, .55, .02, ry=-math.pi / 2)
banh(k, [(s * .95, z) for s in (-1, 1) for z in (3.9, -2.2, -3.4)], .48, .3)
xong(k, ao=1.2)

VALI = ("#a33c35", "#2f5f86", "#3b3f45", "#b98a3d", "#4f7d57", "#7b4a75")
k = Khoi("tsn-xe-keo")  # xe kéo và ba xe đẩy hành lý, có mái
with k.o("goc"):
    hop_nhe(k, "#e2b02f", 0, .75, 4.6, 1.5, .7, 2.7)
    hop_nhe(k, "#e2b02f", 0, 1.25, 5.3, 1.4, .35, 1.1)
    hop_nhe(k, "#f1f2f0", 0, 2.25, 4.2, 1.5, .1, 1.7, day=True)
    for x, z in ((-.68, 3.45), (.68, 3.45), (-.68, 4.95), (.68, 4.95)):
        thanh(k, "#3b4246", (x, 1.1, z), (x, 2.25, z), .08, day=False)
    hop_nhe(k, "#3b4246", 0, 1.2, 3.9, 1.1, .5, .5)
banh(k, [(-.68, 5.4), (.68, 5.4), (-.68, 3.8), (.68, 3.8)], .36)
for j in range(3):
    z = 1.4 - j * 3.1
    with k.o("goc"):
        hop_nhe(k, "#667075", 0, .55, z, 1.6, .14, 2.5, day=True)
        thanh(k, "#3b4246", (0, .5, z + 1.25), (0, .5, z + 1.85), .1, day=False)
        for x in (-.76, .76):
            for e in (-1.18, 1.18):
                thanh(k, "#8b9498", (x, .6, z + e), (x, 1.95, z + e), .06, day=False)
        hop_nhe(k, "#3f7fa6", 0, 2.0, z, 1.7, .1, 2.6, day=True)
    for q in range(10):
        with k.o("goc.vai"):
            hop_nhe(k, VALI[rng.integers(6)], -.42 + .8 * (q % 2) + rng.uniform(-.05, .05), .84 + .42 * (q // 6), z - .85 + .8 * ((q % 6) // 2), .68, .4, .62 + rng.uniform(-.1, .1), ry=rng.uniform(-.12, .12), lech=.12)
    banh(k, [(s * .62, z + e) for s in (-1, 1) for e in (-.85, .85)], .24, .16)
xong(k, ao=1)

k = Khoi("tsn-bang-chuyen")  # xe băng chuyền đưa hành lý lên khoang
with k.o("goc"):
    hop_nhe(k, "#d9622b", 0, .7, -.3, 1.8, .6, 4.4)
    hop_nhe(k, "#d9622b", -.62, 1.35, -.6, .55, .8, 1.2)
    thanh(k, "#eceeed", (.25, .95, -3.4), (.25, 2.75, 3.9), .95, .22)
    for s in (-.28, .78):
        thanh(k, "#b9c0c2", (s, 1.2, -3.4), (s, 3.0, 3.9), .07, .16)
    thanh(k, "#7d868a", (.25, .9, -.6), (.25, 2.1, 1.4), .14, day=False)
thanh(k, "#2f3336", (.25, 1.075, -3.4), (.25, 2.875, 3.9), .8, .05)
with k.o("goc.vai"):
    for i, t in enumerate((.12, .3, .47, .66, .85)):
        hop_nhe(k, VALI[i], .25, 1.3 + 1.8 * t, -3.4 + 7.3 * t, .6, .36, .5, rx=-.24)
banh(k, [(-.75, 1.4), (.75, 1.4), (-.75, -1.9), (.75, -1.9)], .36)
xong(k, ao=1)

k = Khoi("tsn-xe-hanh-ly")  # dãy xe đẩy hành lý của khách, lồng vào nhau
with k.o("goc"):
    for i in range(7):
        z = -1.2 + i * .38
        for s in (-.27, .27):
            thanh(k, "#c3cacd", (s, .15, z - .45), (s * .7, .2, z + .5), .05, day=False)
            thanh(k, "#c3cacd", (s, .15, z - .45), (s, 1.02, z - .62), .045, day=False)
        thanh(k, "#c9452f", (-.3, 1.03, z - .62), (.3, 1.03, z - .62), .06)
        hop_nhe(k, "#aab2b5", 0, .24, z, .42, .04, .8)
        thanh(k, "#c3cacd", (-.27, .62, z - .55), (.27, .62, z - .55), .04, day=False)
        for s in (-.25, .25):
            hop_nhe(k, "#2a2d30", s, .07, z - .4, .05, .14, .14)
xong(k, ao=.8)

# ===== Ô TÔ ĐẬU: thân đổi màu =====
k = Khoi("tsn-o-to")
with k.o("mau"):
    vo(k, "#ffffff", [(2.12, .72, .42, .72), (1.95, .82, .3, .84), (1.0, .87, .26, .95), (-1.4, .87, .26, 1.0), (-1.95, .83, .32, .98), (-2.12, .74, .45, .88)], 4.5, 16)
    hop_nhe(k, "#ffffff", 0, 1.42, -.35, 1.3, .06, 1.35)
with k.o("goc.kinh"):
    hop_nhe(k, "#27343c", 0, 1.19, -.35, 1.6, .46, 2.75, tren=(.8, .5))
with k.o("sang"):
    for s in (-1, 1):
        tam(k, "#fff2cf", s * .55, .66, 2.1, .32, .14)
for s in (-1, 1):
    tam(k, "#b3261e", s * .58, .74, -2.1, .28, .14, ry=math.pi)
    tam(k, "#f1f1ec", 0, .55, s * 2.14, .5, .13, ry=0 if s > 0 else math.pi)
banh(k, [(s * .76, z) for s in (-1, 1) for z in (1.3, -1.3)], .32, .2)
xong(k, ao=.9)

# ===== CỘT ĐÈN PHA SÂN ĐỖ 21 m =====
k = Khoi("tsn-den-pha")
with k.o("goc.be-tong"):
    k.tien("#b5b3ac", [(0, .75), (.6, .7), (.65, .5)], 8)
with k.o("goc"):
    k.tien("#a7b0b3", [(.6, .33), (20, .15)], 8, dau=False)
    k.vanh("#8c9598", 0, 19.6, 0, 1.25, .08, canh=12, ngang=4)
    for a in range(4):
        thanh(k, "#8c9598", (0, 19.6, 0), (math.sin(a * TAU / 4) * 1.25, 19.6, math.cos(a * TAU / 4) * 1.25), .08, day=False)
    thanh(k, "#8c9598", (0, 20, 0), (0, 22, 0), .06, day=False)
for i in range(8):
    a = i * TAU / 8
    with k.tai(math.sin(a) * 1.4, 19.5, math.cos(a) * 1.4, ry=a):
        with k.o("goc"):
            hop_nhe(k, "#59636a", 0, 0, 0, .62, .5, .24, rx=.55, day=True)
        with k.o("sang"):
            tam(k, "#fff6dd", 0, -.08, .15, .52, .4, rx=.55)
with k.o("sang"):
    k.cau("#ff5a48", 0, 22, 0, .1, muc=1)
xong(k, ao=1)

# ===== BIỂN CHỈ DẪN: giá long môn 12 m =====
k = Khoi("tsn-bien-chi-dan")
with k.o("goc"):
    for s in (-1, 1):
        k.tien("#9aa3a7", [(-.8, .4), (.15, .4), (.2, .2), (6.8, .17)], 8, tam=(s * 6, 0))
    for y in (5.0, 6.6):
        thanh(k, "#9aa3a7", (-6.1, y, 0), (6.1, y, 0), .16)
    for x, w in ((-2.95, 5.4), (2.95, 5.4)):
        hop_nhe(k, "#e9ecec", x, 5.8, .14, w + .16, 2.16, .1, day=True)
with k.o("goc"):
    for x in (-2.95, 2.95):
        tam(k, "#1c5a8c", x, 5.8, .2, 5.4, 2.0)
        tam(k, "#8c9598", x, 5.8, .08, 5.4, 2.0, ry=math.pi)
with k.o("den.tron"):
    for x, a, b, v in ((-2.95, "GA QUỐC TẾ", "INTERNATIONAL", 1), (2.95, "GA QUỐC NỘI", "DOMESTIC", -1)):
        chu(k, "#ffffff", a, x + .45, 6.0, .23, .62, .02)
        chu(k, "#f3cf5a", b, x + .45, 5.2, .23, .42, .02)
        mx_, my = x - 2.15, 5.8  # mũi tên
        mat(k, "#ffffff", (mx_ - .09, my - .6, .22), (mx_ + .09, my - .6, .22), (mx_ + .09, my + .2, .22), (mx_ - .09, my + .2, .22))
        mat(k, "#ffffff", (mx_ - .3, my + .2, .22), (mx_ + .3, my + .2, .22), (mx_, my + .65, .22))
xong(k, ao=1)

# ===== BỒN HOA dài 7 m =====
k = Khoi("tsn-bon-hoa")
with k.o("goc.da"):
    hop_nhe(k, "#c9c4b8", 0, .25, 0, 7, .5, 1.7)
with k.o("goc.dat"):
    hop_nhe(k, "#5a4632", 0, .3, 0, 6.6, .5, 1.3)
for i in range(14):
    x, z = -3 + i * .46, .22 * (-1) ** i
    k.cau(("#4c7d3a", "#5a8a40", "#3f6f35")[i % 3], x, .68, z, .4, .3, .4, muc=1, lech=.1)
for i in range(46):
    x, z = rng.uniform(-3.1, 3.1), rng.uniform(-.5, .5)
    c = ("#d8486f", "#f0a43a", "#e8e2ea", "#c9372f")[i % 4]
    y = .93 + rng.uniform(-.05, .06)
    for a in (0, math.pi / 2):
        tam(k, c, x, y, z, .17, .17, ry=a + i, rx=-.6)
xong(k, ao=.8)

# ===== HÀNG RÀO lưới thép 12 m =====
k = Khoi("tsn-hang-rao")
with k.o("goc.be-tong"):
    hop_nhe(k, "#b5b3ac", 0, .15, 0, 12, .3, .25)
with k.o("goc"):
    for i in range(5):
        x = -6 + 3 * i
        thanh(k, "#7f8b8d", (x, 0, 0), (x, 2.3, 0), .09, day=False)
        thanh(k, "#7f8b8d", (x, 2.3, 0), (x, 2.7, .35), .07, day=False)
    for y in (.42, 1.35, 2.28):
        thanh(k, "#7f8b8d", (-6, y, 0), (6, y, 0), .05, day=False)
    for y, z in ((2.45, .13), (2.6, .27), (2.7, .35)):
        thanh(k, "#9aa3a5", (-6, y, z), (6, y, z), .025, day=False)
    for i in range(48):  # nan đứng, thưa cho nhẹ
        x = -5.88 + i * .25
        mat(k, "#93a09f", (x - .012, .35, .01), (x + .012, .35, .01), (x + .012, 2.28, .01), (x - .012, 2.28, .01))
        mat(k, "#93a09f", (x + .012, .35, -.01), (x - .012, .35, -.01), (x - .012, 2.28, -.01), (x + .012, 2.28, -.01))
xong(k, ao=.8, dam=.3)

# ===== SÂN ĐỖ: nền bê tông và vạch sơn. Gốc = (580, -232) trong game =====
VANG, DO, TR = "#e3b32e", "#c4412f", "#ece9df"


def vach(k, c, x0, z0, x1, z1, w=.3, y=.085):
    a, b = np.array([x0, z0], float), np.array([x1, z1], float)
    t = (b - a) / np.linalg.norm(b - a)
    e = np.array([-t[1], t[0]]) * w / 2
    P = [a + e, b + e, b - e, a - e]
    k.them([(p[0], y, p[1]) for p in P], [[0, 1, 2, 3]], c)


def cung(k, c, tam_, r, a0, a1, w=.3, n=7):
    A = np.linspace(a0, a1, n)
    for a, b in zip(A, A[1:]):
        vach(k, c, tam_[0] + r * math.cos(a), tam_[1] + r * math.sin(a), tam_[0] + r * math.cos(b), tam_[1] + r * math.sin(b), w)


GX, GZ = 580, -232
k = Khoi("tsn-san-do")
x0, x1, z0, z1 = 463 - GX, 698 - GX, -256 - GZ, -206 - GZ
nx, nz = 47, 10
with k.o("goc.be-tong"):  # tấm bê tông 5 m, đậm nhạt khác nhau
    for i in range(nx):
        for j in range(nz):
            a, b = x0 + i * 5, z0 + j * 5
            mat(k, mau("#aeaca4") * rng.uniform(.9, 1.06), (a, .05, b), (a, .05, b + 5), (a + 5, .05, b + 5), (a + 5, .05, b))
with k.o("goc"):
    for x in (541, 580, 619, 664):  # bốn chỗ đậu
        g, mui = x - GX, (-215 if x < 640 else -218) - GZ
        vach(k, VANG, g, mui + 2, g, -256 - GZ, .32)
        vach(k, VANG, g - 1.6, mui - 5, g + 1.6, mui - 5, .4)
        vach(k, VANG, g - 1.2, mui - 7, g + 1.2, mui - 7, .3)
        for s in (-1, 1):  # khung đỏ an toàn
            vach(k, DO, g + s * 18.6, mui - 14, g + s * 18.6, mui - 36, .28)
            vach(k, DO, g + s * 18.6, mui - 14, g + s * 4.5, mui + 3.5, .28)
            vach(k, TR, g + s * 19.3, mui - 14, g + s * 19.3, mui - 36, .14)
        for q in range(6):  # ô gạch chéo cấm đậu dưới ống lồng
            vach(k, DO, g + 8 + q * 1.3, mui - 1.5, g + 9.5 + q * 1.3, mui + 3, .18)
    for x in (472, 566, 660):
        vach(k, VANG, x - GX, z0, x - GX, z0 + 3, .32)
    vach(k, TR, x0 + 1, z0 + .8, x1 - 1, z0 + .8, .2)
    for i in range(40):  # đường xe phục vụ sát lưng nhà ga
        if i % 2 == 0:
            vach(k, TR, 520 - GX + i * 4.4, -212.6 - GZ, 523 - GX + i * 4.4, -212.6 - GZ, .16)
    vach(k, TR, 516 - GX, -209.2 - GZ, 640 - GX, -209.2 - GZ, .16)
    # ô để xe phục vụ ở phía tây
    for i in range(7):
        vach(k, TR, 499 - GX + i * 3, -214 - GZ, 499 - GX + i * 3, -223 - GZ, .16)
    vach(k, TR, 499 - GX, -223 - GZ, 517 - GX, -223 - GZ, .16)
    cung(k, VANG, (472 - GX + 14, z0 + 3), 14, math.pi, math.pi / 2, .32)
for x, so in ((541, "1"), (580, "2"), (619, "3"), (664, "4")):  # số chỗ đậu, đọc từ phía đường băng nhìn vào
    with k.tai(x - GX - 5.5, .09, (-215 if x < 640 else -218) - GZ - 30, rx=-math.pi / 2, ry=0):
        chu(k, VANG, so, 0, 0, 0, 4.2, .002)
with k.o("goc"):  # vệt dầu, vệt bánh
    pass
xong(k, dam=0)

# ===== SÂN TRƯỚC GA: đường đón dưới cầu, bãi đỗ hai bên đường. Gốc = (580, -165) =====
GX, GZ = 580, -165
k = Khoi("tsn-san-truoc")
with k.o("goc.nhua-duong"):
    def tam_nen(c, xa_, za, xb, zb, y=.05):
        n = max(1, round((xb - xa_) / 14))
        for i in range(n):
            a, b = xa_ + (xb - xa_) * i / n - GX, xa_ + (xb - xa_) * (i + 1) / n - GX
            mat(k, mau(c) * rng.uniform(.94, 1.05), (a, y, za - GZ), (a, y, zb - GZ), (b, y, zb - GZ), (b, y, za - GZ))
    tam_nen("#6b6d72", 498, -182, 662, -173.4)
    tam_nen("#6b6d72", 534, -173.4, 632, -161.4)
    tam_nen("#74767a", 535, -152.6, 645, -136)
with k.o("goc.gach-san"):
    hop_nhe(k, "#cfc8ba", 0, .12, -172.6 - GZ, 98, .16, 1.6)
with k.o("goc"):
    for i in range(34):  # dãy đỗ xe sát ga
        x = 537 + i * 2.75 - GX
        if x + GX < 630:
            vach(k, TR, x, -166.8 - GZ, x, -161.9 - GZ, .12)
    vach(k, TR, 537 - GX, -161.9 - GZ, 628 - GX, -161.9 - GZ, .12)
    for i in range(20):
        vach(k, TR, 538 + i * 4.8 - GX, -169.5 - GZ, 540.4 + i * 4.8 - GX, -169.5 - GZ, .14)
    for i in range(39):  # bãi lớn phía nam đường: hai dãy
        x = 538 + i * 2.75 - GX
        vach(k, TR, x, -151.8 - GZ, x, -147 - GZ, .12)
        vach(k, TR, x, -141.4 - GZ, x, -136.6 - GZ, .12)
    for i in range(16):
        vach(k, TR, 540 + i * 6.4 - GX, -144.2 - GZ, 543 + i * 6.4 - GX, -144.2 - GZ, .14)
    for x in (559, 587, 615):  # vạch qua đường tới ga
        for j in range(8):
            vach(k, TR, x - 2 - GX, -181 + j * .95 - GZ, x + 2 - GX, -181 + j * .95 - GZ, .45)
with k.o("goc.da"):  # bó vỉa
    for a, b, z in ((535, 645, -136), (534, 632, -161.4)):
        hop_nhe(k, "#d8d3c6", (a + b) / 2 - GX, .1, z - GZ, b - a, .2, .25) if z == -136 else None
xong(k, dam=0)

xuat_nhom("tan-son-nhat", {"tsn-ga-quoc-te": "dia-danh"})
