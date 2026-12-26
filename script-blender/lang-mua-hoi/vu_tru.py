"""Bãi phóng Sao Vàng và Mặt Trăng: tên lửa, tháp phóng, nhà điều khiển, ăng ten, trạm trăng, xe trăng, pha lê, người sao.

Chạy: python3 vu_tru.py  (hoặc blender -b -P vu_tru.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *
from kien_truc import tuong, cua_so, cua_di, may_lanh, mang_dien
from thu_vien import _cau as bau
from giam_tai import giam

don_canh()
mac_dinh(xam="son", trang="son", nau="dat-nung")
TRANG, DO, VANG, XAM, XAM2, DEN = "#d9d8d2", "#a23029", "#d0a035", "#8d9396", "#53585c", "#212326"
BAC_CACH = "#b98f3e"  # màng cách nhiệt vàng


def sao(k, c, x, y, z, r, ry=0.0, day=.12):
    P = [(math.sin(i * TAU / 10) * (r if i % 2 == 0 else r * .42), math.cos(i * TAU / 10) * (r if i % 2 == 0 else r * .42)) for i in range(10)]
    with k.tai(x, y, z, ry=ry):
        k.them([(p, q, 0) for p, q in P] + [(0, 0, day * r)], [[10, (i + 1) % 10, i] for i in range(10)], c)


def chu(k, s, x, y, z, cao, c, rong=None, ry=0, o="goc", chat="son", day=.01, min_=2):
    """Chữ thật căn giữa tại (x, y, z), cao là chiều cao chữ hoa, rong là bề rộng tối đa. Bản xa thay bằng một vạch màu."""
    cv = bpy.data.curves.new("chu", "FONT")
    cv.body, cv.resolution_u, cv.align_x, cv.extrude = s, min_, "CENTER", day / 2
    ob = bpy.data.objects.new("chu", cv)
    me = ob.to_mesh()
    V, F = np.array([v.co for v in me.vertices]), [list(p.vertices) for p in me.polygons]
    ob.to_mesh_clear(); bpy.data.objects.remove(ob); bpy.data.curves.remove(cv)
    t = cao / .73
    ngang = min(1, rong / (np.ptp(V[:, 0]) * t)) if rong else 1
    V = np.c_[(V[:, 0] - (V[:, 0].max() + V[:, 0].min()) / 2) * t * ngang, V[:, 1] * t - cao / 2, V[:, 2] + day / 2]
    with k.tai(x, y, z, ry=ry), k.o(o), k.chat(chat):
        with k.chi("gan"):
            k.them(V, F, c)
        with k.chi("xa"):
            tam(k, c, 0, 0, .01, np.ptp(V[:, 0]) * .94, cao * .5)


def vai2(k, c, f, n, m):
    """Tấm vải hai mặt: f(u, v) -> điểm, u, v chạy 0..1."""
    V = [f(i / n, j / m) for i in range(n + 1) for j in range(m + 1)]
    F = [[i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1] for i in range(n) for j in range(m)]
    k.them(V, F, c).them(V, [g[::-1] for g in F], c)


def khung(k, c, a, b, r, canh=6):
    k.ong(c, [a, b], r, canh)


def pin(k, x, y, z, w, d, rx=0.0, cot=6, hang=3):
    """Tấm pin mặt trời: khung nhôm, ô tế bào xanh thẫm có khe, lưng trắng."""
    with k.tai(x, y, z, rx=rx):
        with k.chat("thep"):
            k.hop("#9ca1a3", 0, 0, 0, w, .05, d, vat=.006)
        with k.chat("son"), k.chi("xa"):
            k.hop("#1c2a49", 0, .03, 0, w - .06, .06, d - .06, vat=0)
        with k.chat("kinh"), k.chi("gan"):
            for i in range(cot):
                for j in range(hang):
                    a, b = w / cot, d / hang
                    tam(k, ("#1c2a49", "#203156", "#19253f")[(i * 2 + j) % 3], -w / 2 + (i + .5) * a, .028, -d / 2 + (j + .5) * b, a - .05, b - .05, rx=-TAU / 4)


# ===== TÊN LỬA =====
k = Khoi("ten-lua")  # tên lửa ba tầng cao 27 m, gốc toạ độ ở chân
with k.chat("son"):
    k.tien(TRANG, [(3.2, 1.7), (3.6, 1.7), (5.5, 1.7), (7.5, 1.7), (9.5, 1.7), (11.4, 1.7)], 32, dau=False)
    k.tien(TRANG, [(12.5, 1.55), (14.2, 1.55), (16.2, 1.55), (18.1, 1.55)], 32, dau=False)
    k.tien(TRANG, [(18.7, 1.53), (20.5, 1.3), (21.6, 1.12), (22.5, .92), (23.3, .72), (24, .5), (24.6, .28)], 32, dau=False)
    k.tien(DO, [(24.6, .28), (24.9, .16), (25.05, .06)], 20, dau=False)
    for a0 in range(4):  # ô sơn đen để theo dõi độ xoay thân
        for y0, y1, r in ((9.6, 11.3, 1.706), (12.7, 13.7, 1.556)):
            A = np.linspace(a0 * TAU / 4, a0 * TAU / 4 + TAU / 8, 6)
            k.them([(math.cos(a) * r, y, math.sin(a) * r) for y in (y0, y1) for a in A], [[i + 1, i, 6 + i, 7 + i] for i in range(5)], DEN)
            with k.chi("xa"):
                k.them([(math.cos(a) * (r + .05), y, math.sin(a) * (r + .05)) for y in (y0, y1) for a in A[::2 if len(A) % 2 else 5]], [[1, 0, 2, 3]], DEN)
    k.tien(DO, [(3.2, 1.71), (4.3, 1.71)], 32, dau=False).tien(DO, [(18.68, 1.54), (19.3, 1.462)], 32, dau=False)
with k.chat("son"):  # khoang nối tầng có gân dọc
    for y0, y1, r0, r1, n in ((11.4, 12.5, 1.7, 1.55, 60), (18.1, 18.7, 1.56, 1.54, 54), (2.95, 3.2, 1.62, 1.7, 48)):
        V = []
        for y, r in ((y0, r0), (y1, r1)):
            for i in range(n * 2):
                a = i * TAU / (n * 2)
                V.append((math.cos(a) * (r + .02 * (i % 2)), y, math.sin(a) * (r + .02 * (i % 2))))
        q = n * 2
        k.them(V, [[(i + 1) % q, i, q + i, q + (i + 1) % q] for i in range(q)], "#8b8f90")
    for y, r in ((11.4, 1.715), (12.5, 1.57), (18.1, 1.57), (18.7, 1.55), (3.2, 1.72)):
        k.tien("#75797b", [(y - .05, r), (y - .04, r + .03), (y + .04, r + .03), (y + .05, r)], 32, dau=False)
with k.chi("gan"), k.chat("son"):  # đường ghép tấm vỏ và đinh tán
    for y, r in ((5.5, 1.702), (7.5, 1.702), (9.5, 1.702), (14.2, 1.552), (16.2, 1.552), (20.5, 1.302), (22.5, .922)):
        k.tien("#97968f", [(y - .012, r + .001), (y + .012, r + .001)], 32, dau=False)
with k.chat("son"):
    for a, y0, y1, r in ((.0, 3.4, 11.3, 1.7), (math.pi, 3.4, 11.3, 1.7), (0, 12.6, 18, 1.55)):  # máng cáp chạy dọc thân
        k.hop("#c4c3bc", math.cos(a) * (r + .04), (y0 + y1) / 2, math.sin(a) * (r + .04), .12, y1 - y0, .22, ry=-a, vat=.02)
    for i in range(4):  # cánh đuôi mỏng, mép vát
        a = i * TAU / 4 + TAU / 8
        c, s = math.cos(a), math.sin(a)
        P = [(1.62, 7.2), (3.5, 3.4), (3.7, .5), (3.45, .4), (1.62, 2.9)]
        giua = [(1.62, 6.6), (3.2, 3.4), (3.4, 1.0), (3.2, .95), (1.62, 3.3)]
        for d in (1, -1):
            V = [(c * u, y, s * u) for u, y in P] + [(c * u - s * .08 * d, y, s * u + c * .08 * d) for u, y in giua]
            F = [[j, (j + 1) % 5, 5 + (j + 1) % 5, 5 + j] for j in range(4)] + [[5, 6, 7, 8, 9]]
            k.them(V, [f[::-d] for f in F], DO)
with k.chat("kim-loai"):
    k.tien("#3b3e40", [(2.72, 0), (2.72, 1.5), (2.95, 1.62)], 28, dau=False)
    for i in range(4):  # loa phụt chuông, có vòng ống làm mát
        a = i * TAU / 4
        t = (math.cos(a) * .82, math.sin(a) * .82)
        k.tien("#5e5a55", [(1.35, .62), (1.55, .585), (1.9, .5), (2.25, .37), (2.5, .22), (2.62, .2), (2.8, .3)], 22, dau=False, tam=t)
        k.tien("#1d1b1a", [(2.5, .2), (2.25, .35), (1.9, .48), (1.55, .565), (1.35, .6)], 22, dau=False, tam=t)
        for y, r in ((1.36, .625), (1.62, .575), (1.9, .505), (2.18, .405)):
            k.vanh("#77716a", t[0], y, t[1], r, .018, canh=18, ngang=5)
for y, r in ((15.4, 1.55), (17, 1.55)):  # cửa sổ tròn
    for i in range(3):
        a = i * TAU / 3 + .52
        with k.tai(math.cos(a) * r, y, math.sin(a) * r, ry=-a + TAU / 4, rx=0):
            with k.chat("thep"):
                k.vanh("#85898b", 0, 0, .0, .3, .05, rx=TAU / 4, canh=18, ngang=6)
                with k.chi("gan"):
                    for q in range(8):
                        k.cau("#6a6e70", .3 * math.cos(q * TAU / 8), .3 * math.sin(q * TAU / 8), .05, .014, muc=1)
            with k.o("den"), k.chat("kinh"), k.tai(0, 0, .0, rx=TAU / 4):
                k.tien("#41586a", [(.02, .27), (.035, .15), (.04, 0)], 16)
with k.chat("son"):
    for sg in (0, math.pi):  # cờ và chữ hai bên thân
        with k.tai(0, 0, 0, ry=sg):
            f = lambda x, y, e=.0: (x, y, math.sqrt(1.7 ** 2 - x * x) + e)
            A = np.linspace(-.9, .9, 9)
            k.them([f(x, y, .006) for y in (8.0, 9.2) for x in A], [[i, i + 1, 10 + i, 9 + i] for i in range(8)], "#b0261f")
            with k.chi("xa"):
                k.them([f(x, y, .05) for y in (8.0, 9.2) for x in (-.9, 0, .9)], [[0, 1, 4, 3], [1, 2, 5, 4]], "#b0261f")
            P = [f(math.sin(i * TAU / 10) * (.42 if i % 2 == 0 else .165), 8.6 + math.cos(i * TAU / 10) * (.42 if i % 2 == 0 else .165), .014) for i in range(10)] + [f(0, 8.6, .014)]
            k.them(P, [[10, (i + 1) % 10, i] for i in range(10)], "#e0b53c")
            for j, ch in enumerate("SAOVÀNG"):
                chu(k, ch, 0, 7.5 - j * .5 - (.12 if j > 2 else 0), 1.69, .36, "#2b2f35", day=.012)
            k.hop("#c9c8c1", 0, 13.9, 1.545, .55, .8, .03, vat=.01)
with k.chat("thep"):
    k.ong("#8f9496", [(0, 25, 0), (0, 26.6, 0)], [.05, .015], 6)
    k.tru("#8f9496", 0, 25.5, 0, .06, .06, .1, 8)
k.xong(ao=1.5, dam=.55, tia=8)

# ===== THÁP PHÓNG =====
k = Khoi("thap-phong")  # bệ và tháp phóng cao 26 m, đứng ở phía -z của tên lửa
with k.chat("be-tong"):
    V = [(math.cos(i * TAU / 8) * q, y, math.sin(i * TAU / 8) * q) for q, y in ((10, 0), (9.24, .95), (9.14, 1), (6.5, 1), (3.5, 1)) for i in range(8)]
    k.them(V, [[8 * j + i, 8 * j + 8 + i, 8 * j + 8 + (i + 1) % 8, 8 * j + (i + 1) % 8] for j in range(4) for i in range(8)], "#96938a")
    k.vanh("#7c7a72", 0, 1.02, 0, 4.2, .14, canh=32, ngang=6)
with k.chat("kim-loai"):
    k.tien("#3a3a38", [(1.0, 4.1), (1.03, 4.1), (1.03, 2.2)], 32, dau=False).tien("#181716", [(1.02, 2.3), (1.015, 0)], 28)
    for i in range(12):  # vệt cháy toả ra và bu lông neo
        a = i * TAU / 12
        k.tru("#5f6264", math.cos(a) * 3.8, 1.09, math.sin(a) * 3.8, .07, .07, .12, 6)
    for i in range(4):  # chân kẹp giữ tên lửa
        a = i * TAU / 4
        with k.tai(math.cos(a) * 2.6, 1.0, math.sin(a) * 2.6, ry=-a):
            k.hop("#6d3a2a", 0, .5, 0, .7, 1.0, .5, vat=.03).hop("#53585c", -.45, 1.1, 0, .8, .22, .34, rz=.3, vat=.02)
for i in range(8):  # vạch cảnh báo sơn trên mặt vát của bệ
    a = i * TAU / 8 + TAU / 16
    with k.chat("voi"):
        for j in range(9):
            u = -3 + j * .75
            R = lambda y: (10 - .8 * y) * math.cos(TAU / 16) + .012
            V = [(R(y), y, u + e + (y - .3) * .5) for y, e in ((.35, 0), (.35, .37), (.85, .37), (.85, 0))]
            with k.tai(ry=-a):
                k.them(V, [[3, 2, 1, 0]], "#c49a35" if j % 2 else "#2a2a28")
D1, T1 = "#9a3b2c", "#c9c6bb"
with k.chat("kim-loai"):
    for y0 in range(0, 24, 4):  # cột góc sơn khoang đỏ trắng như tháp thật
        c = D1 if (y0 // 4) % 2 == 0 else T1
        for x in (-1.6, 1.6):
            for z in (-7, -4.2):
                k.hop(c, x, 3 + y0, z, .24, 4, .24, vat=.012)
    for x in (-1.6, 1.6):
        for z in (-7, -4.2):
            k.hop(D1, x, 25.6, z, .24, 1.3, .24, vat=.012).hop("#6d7072", x, 1.06, z, .7, .1, .7, vat=.01)
    for i in range(8):
        y = 1.2 + i * 3.1
        c = D1 if int((y + .5) // 4) % 2 == 0 else T1
        for z in (-7, -4.2):
            for e in (1, -1):
                k.ong(c, [(-1.6 * e, y, z), (1.6 * e, y + 3.1, z)], .055, 6)
            k.hop(c, 0, y + 3.1, z, 3.2, .16, .12, vat=.01)
        for x in (-1.6, 1.6):
            for e in (0, 1):
                k.ong(c, [(x, y, -7 + 2.8 * e), (x, y + 3.1, -4.2 - 2.8 * e)], .055, 6)
            k.hop(c, x, y + 3.1, -5.6, .12, .16, 2.8, vat=.01)
        k.hop("#5d6163", 0, y + 3.16, -5.6, 3.1, .05, 2.7, vat=.008)
        with k.tai(0, y, -5.6):  # cầu thang nghiêng
            s = 1 if i % 2 else -1
            for e in (-.35, .35):
                k.hop("#74797b", 0, 1.6, .7 + e, 3.95, .16, .04, rz=s * math.atan2(3.1, 2.4), vat=.006)
            with k.chi("gan"):
                for j in range(9):
                    k.hop("#74797b", s * (-1.1 + j * .275), .25 + j * .34, .7, .26, .03, .68, vat=.004)
        with k.chi("gan"):  # lan can
            for h in (.55, 1.05):
                k.ong("#b78f34", [(-1.75, y + 3.18 + h, -7.15), (-1.75, y + 3.18 + h, -4.05), (1.75, y + 3.18 + h, -4.05), (1.75, y + 3.18 + h, -7.15), (-1.75, y + 3.18 + h, -7.15)], .022, 5)
    for y in (9, 16.4):  # tay nối sang tên lửa, giàn thép có sàn
        for x in (-.6, .6):
            for h in (0, 1.1):
                k.hop("#8d9396", x, y + h, -2.95, .09, .09, 2.5, vat=.008)
            for j in range(4):
                z = -4.2 + j * .625
                k.ong("#8d9396", [(x, y, z), (x, y + 1.1, z + .625)], .03, 5).ong("#8d9396", [(x, y, z), (x, y + 1.1, z)], .03, 5)
        k.hop("#5d6163", 0, y + .03, -2.95, 1.2, .04, 2.5, vat=.006)
        k.hop("#53585c", 0, y + .5, -1.72, 1.3, 1.2, .14, vat=.02)
    # phòng đỉnh tháp vách tôn
    k.hop("#bdbab0", 0, 26.75, -5.6, 3.6, 1.5, 3.2, vat=.02)
    for i in range(12):
        for z in (-3.98, -7.22):
            k.hop("#a9a69c", -1.65 + i * .3, 26.75, z, .07, 1.44, .04, vat=.006)
    k.hop("#6d7072", 0, 27.53, -5.6, 3.8, .08, 3.4, vat=.01)
    for x in (-1.6, 1.6):
        k.ong("#8d9396", [(x, 27.5, -7), (x, 28.2, -7)], [.03, .008], 5)
    k.hop("#33373a", .9, 26.9, -3.95, .9, .6, .05, vat=.01)
with k.chat("cao-su"):  # ống nạp nhiên liệu, cáp thõng
    for x, y in ((-.3, 9), (.3, 9), (0, 16.4)):
        k.ong("#1e1f20", [(x, y + .7, -4.1), (x, y + .1, -3.2), (x, y + .1, -2.4), (x, y + .6, -1.75)], .09, 8)
    for x in (-1.2, -1.0, -.8):
        k.ong("#2a2b2c", [(x, 1, -4.0), (x, 16.6, -4.0)], .05, 6)
for x in (-1.9, 1.9):
    for y in (10.8, 20.1):
        with k.chat("kim-loai"):
            k.hop("#2b2d2f", x, y, -3.9, .5, .4, .25, rx=.4, vat=.02)
        with k.o("sang"):
            tam(k, "#fff2cc", x, y - .05, -3.76, .42, .32, rx=.4)
with k.o("sang"):
    k.cau("#ff4a3a", 0, 27.75, -5.6, .16, .2, .16, muc=2)
k.xong(ao=1.5, dam=.65, tia=6)

# ===== NHÀ ĐIỀU KHIỂN =====
k = Khoi("nha-dieu-khien")  # nhà điều khiển 18 x 10 m, mặt tiền +z
SON_T, NHOM = "#cfcbbf", "#5c6265"
with k.chat("be-tong"):
    k.hop("#8f8c82", 0, .22, 0, 18.6, .44, 10.6, vat=.03)
    for i in range(2):
        k.hop("#a09c91", 0, .11 + i * .15, 5.75 - i * .3, 5 - i * .5, .22, .9, vat=.015)
u = lambda x: x + 9
MT = [(u(x) - 1, u(x) + 1, 1.0, 3.5) for x in (-7, -4.4, 4.4, 7)]
dat, ry = tuong(k, (-9, 5), (9, 5), 4.8, .25, .44, lo=[(7.3, 10.7, 0, 2.9)] + MT, c=SON_T)
for a, b, _, _ in MT:
    cua_so(k, *dat((a + b) / 2, 2.25), 2, 2.5, c=NHOM, canh=2, hang=2)
for a, b, L in (((9, 5), (9, -5), 10), ((9, -5), (-9, -5), 18), ((-9, -5), (-9, 5), 10)):
    n = 3 if L < 12 else 5
    lo = [((i + .5) * L / n - .9, (i + .5) * L / n + .9, 1.2, 3.3) for i in range(n)]
    d2, r2 = tuong(k, a, b, 4.8, .25, .44, lo=lo, c=SON_T)
    for q in lo:
        cua_so(k, *d2((q[0] + q[1]) / 2, 2.25), 1.8, 2.1, ry=r2, c=NHOM, canh=2, hang=2)
with k.chat("be-tong"):
    k.hop("#a5a196", 0, 5.27, 0, 18.4, .3, 10.4, vat=.03)
    for w, d, x, z in ((18.4, .16, 0, 5.12), (18.4, .16, 0, -5.12), (.16, 10.4, 9.12, 0), (.16, 10.4, -9.12, 0)):
        k.hop("#b5b1a6", x, 5.58, z, w, .36, d, vat=.02)
    k.hop("#8a867b", 0, 5.43, 0, 18.1, .04, 10.1, vat=.005)
    k.hop("#a5a196", 0, 8.15, .6, 13.8, .3, 7.8, vat=.03)
    k.hop("#b5b1a6", 0, 5.72, .6, 13, .55, 7, vat=.02)
with k.chat("son"):
    k.hop("#8f342c", 0, 5.27, 5.215, 18.3, .16, .03, vat=.005).hop("#8f342c", 0, 8.15, 4.51, 13.7, .14, .03, vat=.005)
for m, (W, D, n) in enumerate(((13, 7, 8), (7, 13, 4), (13, 7, 8), (7, 13, 4))):  # tầng quan sát: vách kính khung nhôm
    with k.tai(0, 0, .6, ry=m * TAU / 4):
        for i in range(n):
            with k.o("den" if (i + m) % 3 else "goc"), k.chat("kinh"):
                tam(k, ("#3b5360", "#455e6b", "#344a56")[i % 3], -W / 2 + (i + .5) * W / n, 7.0, D / 2 - .06, W / n, 2.05)
        with k.chat("son"):
            for i in range(n + 1):
                k.hop(NHOM, -W / 2 + i * W / n * .998, 7.0, D / 2 - .02, .08, 2.05, .12, vat=.008)
            for y in (6.02, 6.6, 7.98):
                k.hop(NHOM, 0, y, D / 2 - .02, W, .06, .1, vat=.008)
cua_di(k, 0, .44, 5, 3.4, 2.9, canh=4, c=NHOM, chat="son", kinh=.8, o="goc")
with k.chat("be-tong"):
    k.hop("#a5a196", 0, 3.6, 6.05, 4.8, .2, 2.2, vat=.02)
with k.chat("thep"):
    for x in (-2.1, 2.1):
        k.tru("#9a9fa1", x, 1.85, 6.0, .06, .06, 3.4, 12)
        k.tru("#7d8284", x, .27, 6.0, .13, .13, .06, 12)
chu(k, "TRUNG TÂM ĐIỀU KHIỂN BAY", 0, 4.38, 5.13, .42, "#3a4650", rong=8.5, day=.05)
for x, z in ((-8, -1.5), (-8, -3), (8, -2)):
    may_lanh(k, x, 5.85, z)
with k.chat("thep"):
    for x in (-4.5, 4.5):  # cột ăng ten có dây neo
        k.ong("#85898b", [(x, 8.25, -1), (x, 11.45, -1)], [.045, .02], 7)
        for y, w in ((9.8, .5), (10.3, .4), (10.8, .3)):
            k.ong("#85898b", [(x - w, y, -1), (x + w, y, -1)], .012, 5)
        with k.chi("gan"):
            for i in range(3):
                a = i * TAU / 3
                k.ong("#6d7072", [(x, 10.6, -1), (x + math.cos(a) * 1.3, 8.3, -1 + math.sin(a) * 1.3)], .006, 4)
with k.chat("son"), k.tai(0, 8.3, -.8, rx=-.5):
    k.tru("#85898b", 0, .2, 0, .07, .1, .5, 8)
    k.tien("#d0cfc9", [(.45, 0), (.5, .4), (.68, .8), (.7, .82), (.7, .8), (.52, .38), (.48, 0)], 20, dau=False)
    k.ong("#85898b", [(0, .48, 0), (0, 1.05, 0)], .02, 5)
for x in (-4.5, 4.5):
    with k.o("sang"):
        k.cau("#ff4a3a", x, 11.52, -1, .07, .1, .07, muc=1)
mang_dien(k, 5.8, 1.7, 5.14, .5, .7)
k.xong(ao=1.4, dam=.8, tia=8)

# ===== ĂNG TEN CHẢO =====
k = Khoi("ang-ten")  # chảo ăng ten đường kính 9 m
with k.chat("be-tong"):
    k.tien("#928f85", [(0, 2.4), (.5, 2.4), (.56, 2.34), (.8, 2.0), (.8, 0)], 8)
with k.chat("son"):
    k.tien("#c2c1ba", [(.8, 1.15), (.9, 1.15), (.92, 1.0), (4.4, .72), (4.5, .85), (4.75, .85), (4.8, .7), (5.0, .7)], 24)
    for i in range(12):
        a = i * TAU / 12
        k.tru("#73777a", math.cos(a) * 1.08, .95, math.sin(a) * 1.08, .04, .04, .1, 6)
    k.hop("#a9a8a1", 0, 2.0, 1.0, .75, 1.7, .08, rx=-.08, vat=.02)
    for s in (1, -1):  # càng ngẩng và hộp động cơ
        k.hop("#b3b2ab", s * .62, 5.4, 0, .2, 1.5, .9, vat=.04)
        k.ong("#6a6e70", [(s * .5, 5.8, 0), (s * .86, 5.8, 0)], .2, 12)
    k.hop("#7f8486", 1.05, 5.2, 0, .5, .6, .6, vat=.03)
with k.tai(0, 5.8, 0, rx=-.75):
    H = [(-.28, 0), (-.24, .7), (-.08, 1.6), (.2, 2.4), (.5, 3.05), (.95, 3.85), (1.38, 4.4)]
    with k.chat("son"):
        k.tien("#d6d5cf", [(y, r) for y, r in H[::-1]], 40, dau=False)
        k.tien("#a7a8a4", [(y - .05, r) for y, r in H] + [(1.38, 4.42), (1.4, 4.4)], 40, dau=False)
        with k.chi("gan"):  # khe ghép 20 tấm phản xạ
            for i in range(20):
                a = i * TAU / 20
                k.ong("#8f908b", [(math.cos(a) * r, y + .004, math.sin(a) * r) for y, r in H[1:]], .009, 4)
            for y, r in (H[2], H[4]):
                k.vanh("#8f908b", 0, y + .006, 0, r, .01, canh=36, ngang=4)
    with k.chat("thep"):  # giàn đỡ lưng chảo
        k.tru("#84888a", 0, -.4, 0, .6, .75, .5, 16)
        for i in range(12):
            a = i * TAU / 12
            c, s = math.cos(a), math.sin(a)
            k.ong("#84888a", [(c * .7, -.55, s * .7), (c * 2.2, -.35, s * 2.2), (c * 4.1, 1.05, s * 4.1)], .04, 5)
            for r, y0, y1 in ((1.5, -.45, -.15), (2.2, -.35, .06), (3.1, .32, .48)):
                k.ong("#84888a", [(c * r, y0, s * r), (c * (r + .3), y1 + .1, s * (r + .3))], .025, 4)
        for r, y in ((2.2, -.35), (3.2, .4)):
            k.vanh("#84888a", 0, y, 0, r, .03, canh=24, ngang=5)
        for i in range(4):  # chân đỡ đầu thu
            a = i * TAU / 4 + TAU / 8
            k.ong("#9a9fa1", [(math.cos(a) * 3.2, .58, math.sin(a) * 3.2), (math.cos(a) * .2, 3.6, math.sin(a) * .2)], .04, 6)
    with k.chat("son"):
        k.tien("#c2c1ba", [(3.35, .1), (3.45, .28), (3.75, .28), (3.9, .2), (4.0, 0)], 16)
        k.tien("#5d6163", [(-.27, .35), (.3, .22), (.55, .22), (.6, .1)], 14)
with k.chat("kim-loai"):  # thang leo
    for x in (-.22, .22):
        k.ong("#8f7a3a", [(x, .8, -1.3), (x, 5.0, -.98)], .022, 5)
    with k.chi("gan"):
        for i in range(13):
            k.ong("#8f7a3a", [(-.22, 1.1 + i * .3, -1.28 + i * .0229), (.22, 1.1 + i * .3, -1.28 + i * .0229)], .014, 4)
k.xong(ao=1.2, dam=.6, tia=8)

# ===== TRẠM MẶT TRĂNG =====
k = Khoi("tram-trang")  # trạm trên mặt trăng: ba vòm nối nhau, bệ rộng 22 m
def vom(x, z, r, nR=12):
    """Vòm vỏ phồng nhiều lớp: 12 múi bạt căng, đai thép ngang, chân bệ kim loại, bụi trăng bám chân."""
    with k.chat("hat"):  # đất trăng đắp quanh chân chắn bức xạ
        V, m = [], 40
        for q, y in ((r + .95, 0), (r + .62, .34), (r + .2, .62), (r - .1, .62)):
            for i in range(m):
                a = i * TAU / m
                e = .12 * math.sin(a * 5 + x) + .08 * math.sin(a * 11 + z)
                V.append((x + math.cos(a) * (q + e * (y < .6)), y * (1 + e), z + math.sin(a) * (q + e * (y < .6))))
        k.them(V, [[j * m + i, (j + 1) * m + i, (j + 1) * m + (i + 1) % m, j * m + (i + 1) % m] for j in range(3) for i in range(m)], "#77756f")
    with k.chat("son"):
        k.tien("#7f8486", [(.4, r + .12), (.95, r + .12), (1.05, r)], 36, dau=False, tam=(x, z))
        T, m = np.linspace(.04, 1.5, 10), 48
        V, M = [], []
        for t in T:
            for i in range(m):
                a = i * TAU / m
                p = 1 + .022 * abs(math.sin(a * nR / 2)) ** .5 * math.cos(t) ** .4
                V.append((x + math.cos(a) * math.cos(t) * r * p, 1 + math.sin(t) * r * .86, z + math.sin(a) * math.cos(t) * r * p))
                M.append(mau("#d2d1ca") * (.74 + .26 * min(1, t * 2.2)) * float(rng.uniform(.97, 1.02)))
        k.them(V, [[j * m + i, (j + 1) * m + i, (j + 1) * m + (i + 1) % m, j * m + (i + 1) % m] for j in range(9) for i in range(m)], np.array(M))
        for t in (.42, .95):
            k.vanh("#a3a49f", x, 1 + math.sin(t) * r * .86, z, math.cos(t) * r * 1.012, .05, canh=36, ngang=5)
        k.tien("#8d9396", [(1 + r * .845, r * .16), (1 + r * .885, r * .15), (1 + r * .895, 0)], 20, tam=(x, z))
    for i in range(6):
        a = i * TAU / 6 + (.52 if r > 4 else 0)
        if abs(math.sin(a) - 1) < .2 or (r < 4 and (math.cos(a) * -np.sign(x)) > .4 and math.sin(a) < .3):
            continue
        t = .3
        with k.tai(x + math.cos(a) * r * .955, 1 + math.sin(t) * r * .86, z + math.sin(a) * r * .955, ry=-a + TAU / 4, rx=-t):
            with k.chat("thep"):
                k.vanh("#7b8082", 0, 0, .1, .44, .08, rx=TAU / 4, canh=20, ngang=6)
                with k.chi("gan"):
                    for q in range(10):
                        k.cau("#5d6163", .44 * math.cos(q * TAU / 10), .44 * math.sin(q * TAU / 10), .18, .02, muc=1)
            with k.o("sang"), k.tai(0, 0, .06, rx=TAU / 4):
                k.tien("#f2d9a0" if i % 2 else "#bfd8dd", [(.0, .42), (.06, .25), (.08, 0)], 16)
for x, z, r in ((0, 0, 5), (-9, 3, 3.4), (9, 3, 3.4)):
    vom(x, z, r)
for s in (1, -1):  # ống nối có gân
    with k.chat("son"):
        k.ong("#b4b4ad", [(s * 4, 1.9, 1.2), (s * 6.8, 1.9, 2.3)], 1.05, 18)
        for i in range(6):
            t = .22 + i * .13
            k.ong("#8d9396", [(s * (4 + 2.8 * t), 1.9, 1.2 + 1.1 * t), (s * (4 + 2.8 * t + .1), 1.9, 1.2 + 1.1 * t + .04)], 1.12, 18)
with k.chat("son"):  # buồng khí
    k.hop("#b4b4ad", 0, 1.9, 4.8, 2.9, 2.9, 1.5, vat=.18).hop("#6b7072", 0, 1.75, 5.54, 2.3, 2.6, .08, vat=.05)
    for s in (1, -1):
        k.hop("#b5902f", s * 1.27, 1.75, 5.56, .1, 2.6, .06, vat=.01)
        k.ong("#c9a23a", [(s * 1.36, 1.2, 5.56), (s * 1.36, 1.2, 5.7), (s * 1.36, 2.3, 5.7), (s * 1.36, 2.3, 5.56)], .025, 6)
    k.hop("#8d9396", 0, 1.65, 5.6, 1.5, 2.2, .06, vat=.02).vanh("#5d6163", 0, 1.3, 5.7, .2, .025, rx=TAU / 4, canh=16, ngang=5)
    k.ong("#5d6163", [(-.2, 1.3, 5.7), (.2, 1.3, 5.7)], .015, 5).ong("#5d6163", [(0, 1.1, 5.7), (0, 1.5, 5.7)], .015, 5)
    chu(k, "KHOANG 1", 0, 3.1, 5.56, .2, "#2f3436", day=.012)
with k.chat("kinh"), k.o("den"), k.tai(0, 2.2, 5.62, rx=TAU / 4):
    k.tien("#9fc4cc", [(.0, .26), (.03, .24), (.04, 0)], 16)
with k.chat("kim-loai"):
    for i in range(3):
        k.hop("#74797b", 0, .12 + i * .17, 6.05 - i * .2, 2.0, .05, .3, vat=.008)
    k.ong("#8d9396", [(0, 5.2, 0), (0, 9, 0)], [.07, .03], 7)
    for i in range(3):
        a = i * TAU / 3
        k.ong("#6d7072", [(0, 7.6, 0), (math.cos(a) * 1.8, 4.95, math.sin(a) * 1.8)], .012, 4)
    for y, w in ((7.8, .6), (8.3, .45)):
        k.ong("#8d9396", [(-w, y, 0), (w, y, 0)], .018, 5)
    for x, z in ((-4.6, -3.6), (4.9, -3.2)):  # bình ôxy, nước
        for i in range(3):
            k.tien("#c2c1ba" if i else "#7d8c94", [(.3, .1), (.4, .34), (.5, .4), (1.7, .4), (1.8, .34), (1.92, .08)], 14, tam=(x + i * .85 * np.sign(x), z))
        k.hop("#53585c", x + .85 * np.sign(x), .2, z, 2.7, .1, .9, vat=.01)
with k.o("sang"):
    k.cau("#ff4a3a", 0, 9.1, 0, .09, .14, .09, muc=1)
for s in (1, -1):  # tấm pin mặt trời
    with k.chat("kim-loai"):
        k.ong("#7d8284", [(s * 12, 0, -4), (s * 12, 2.95, -4)], .08, 8).tru("#5d6163", s * 12, .05, -4, .4, .45, .1, 12)
        k.ong("#7d8284", [(s * 12 - 2.2, 2.92, -4), (s * 12 + 2.2, 2.92, -4)], .05, 6)
    pin(k, s * 12, 3.0, -4, 5, 2.6, .5, 10, 5)
k.xong(ao=1.4, dam=.7, tia=8)

# ===== XE MẶT TRĂNG =====
k = Khoi("xe-trang")  # xe tự hành trên mặt trăng, đầu về +z
NH = "#a7abac"
with k.chat("thep"):  # khung ống nhôm
    for x in (-.5, .5):
        k.ong(NH, [(x, .72, -1.44), (x, .72, 1.44)], .035, 8)
    for z in (-1.42, -.7, 0, .55, 1.42):
        k.ong(NH, [(-.5, .72, z), (.5, .72, z)], .028, 7)
    for s in (1, -1):
        k.ong(NH, [(s * .64, .72, -1.3), (s * .64, .72, 1.25)], .022, 6)
        for z in (-1.12, 1.12):  # càng treo đôi, giảm xóc
            for y0, y1 in ((.66, .42), (.78, .54)):
                for e in (-.12, .12):
                    k.ong(NH, [(s * .5, y0, z + e), (s * .92, y1, z + e * .4)], .018, 6)
            k.ong("#6d7072", [(s * .52, .86, z), (s * .84, .52, z)], .03, 8)
    for x in (-.36, .36):  # khung ghế ống
        for e in (-.26, .26):
            k.ong(NH, [(x + e, .74, .3), (x + e, .9, .32), (x + e, .92, -.18), (x + e, 1.66, -.32)], .014, 6)
        k.ong(NH, [(x - .26, 1.66, -.32), (x + .26, 1.66, -.32)], .014, 6)
    k.ong(NH, [(.5, .72, 1.25), (.5, 2.1, 1.25)], .022, 8)
    k.ong(NH, [(0, .76, .75), (0, 1.12, .6), (0, 1.22, .55)], .03, 8)
    for s in (1, -1):  # giá đồ sau
        k.ong(NH, [(s * .6, .74, -.62), (s * .6, 1.25, -.62), (s * .6, 1.25, -1.42), (s * .6, .74, -1.42)], .018, 6)
with k.chat("son"):
    k.hop("#8b8f8f", 0, .75, .1, 1.24, .02, 1.6, vat=.004)
    with k.chi("gan"):
        for i in range(9):
            k.hop("#74797a", 0, .765, -.6 + i * .18, 1.2, .012, .02, vat=.002)
    k.hop("#c2c1ba", 0, 1.24, .55, .4, .26, .1, rx=-.4, vat=.015)  # bảng đồng hồ
    for x in (-.11, .02, .13):
        with k.tai(x, 1.27, .5, rx=-.4 - TAU / 4):
            k.tien("#232527", [(0, .04), (.012, .04), (.012, 0)], 10)
    k.ong(DEN, [(0, 1.02, .28), (0, 1.17, .26)], .022, 8).ong(NH, [(0, .77, .3), (0, 1.02, .28)], .014, 6)
    for s in (1, -1):  # chắn bụi cong
        for z in (1.12, -1.12):
            T = np.linspace(-.95, .95, 9)
            P = [(s * 1.0 + e, .48 + .56 * math.cos(t), z + .56 * math.sin(t)) for t in T for e in (-.2, .2)]
            F = [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(8)]
            k.them(P, F, "#a8682f").them([(x, y - .012, c) for x, y, c in P], [f[::-1] for f in F], "#6d4526")
            k.ong(NH, [(s * .8, .6, z), (s * .8, 1.03, z)], .012, 5)
            k.hop("#6d7072", s * .86, .48, z, .16, .2, .2, vat=.02)  # mô tơ trong bánh
    for z, w in ((1.36, .8),):
        k.hop("#c2c1ba", 0, .84, z, w, .2, .16, vat=.02)
with k.chat("vai"):
    for x in (-.36, .36):
        with k.o("mau"):
            k.hop("#e6e6e6", x, .93, .06, .5, .035, .48, vat=.012).hop("#e6e6e6", x, 1.36, -.262, .5, .58, .035, rx=-.19, vat=.012)
        with k.chi("gan"):
            k.ong("#5a5648", [(x - .2, .955, -.16), (x - .02, .965, .02), (x + .2, .955, -.16)], .016, 5, det=.3)
    k.hop("#b9b4a4", -.3, .98, -1.02, .5, .4, .62, vat=.05).hop("#a7a293", .28, .92, -1.02, .5, .28, .62, vat=.04)
with k.chat("vang"):
    k.hop(BAC_CACH, 0, .64, .95, .8, .14, .7, vat=.02).hop(BAC_CACH, 0, .64, -1.05, .8, .14, .6, vat=.02)
with k.chat("thep"), k.tai(.5, 2.1, 1.25, rx=.9):  # chảo lưới hình ô
    k.tien("#b5b8b8", [(0, 0), (.02, .1), (.08, .22), (.2, .37)], 24, dau=False).tien("#c4c6c4", [(.205, .37), (.085, .22), (.025, .1), (.005, 0)], 24, dau=False)
    for i in range(12):
        a = i * TAU / 12
        k.ong("#7d8284", [(math.cos(a) * r, y + .012, math.sin(a) * r) for y, r in ((.0, .02), (.085, .22), (.205, .37))], .005, 4)
    k.ong("#7d8284", [(0, 0, 0), (0, .24, 0)], .012, 6).cau("#c2c1ba", 0, .24, 0, .03, muc=1)
for sx in (1, -1):
    with k.chat("son"), k.tai(sx * .5, .86, 1.44, rx=TAU / 4):
        k.tien("#2b2d2f", [(-.06, .06), (.03, .085), (.045, .085), (.045, .07)], 14)
    with k.o("sang"), k.tai(sx * .5, .86, 1.482, rx=TAU / 4):
        k.tien("#fff3cf", [(0, .072), (.012, 0)], 14)
k.xong(ao=.6, dam=.6, tia=8, xa=1100)

k = Khoi("banh-trang")  # bánh lưới dây thép, đệm chữ V bằng titan
giam(k, sai=.003, be=.01)
with k.tai(rz=TAU / 4):
    with k.chat("thep"):
        n = 30
        P = lambda a, u: (math.cos(a) * (.445 - .05 * abs(u) ** 2.5), u * .18, math.sin(a) * (.445 - .05 * abs(u) ** 2.5))
        with k.chi("gan"):
            for i in range(n):
                for e in (1, -1):
                    k.ong("#8b8d8c", [P((i + e * u * .9) * TAU / n, u) for u in (-1, 0, 1)], .0045, 3)
        with k.chi("xa"):
            k.tien("#6d7070", [(-.18, .38), (-.1, .44), (.1, .44), (.18, .38)], 16, dau=False)
        k.tien("#4e5253", [(-.16, .385), (-.09, .425), (.09, .425), (.16, .385)], 30, dau=False)
        k.tien("#3d4041", [(.16, .37), (-.16, .37)], 30, dau=False)
        for s in (1, -1):
            k.vanh("#a7abac", 0, s * .175, 0, .388, .016, canh=30, ngang=6)
        k.tien("#a7abac", [(-.1, .1), (-.03, .3), (-.03, .38), (.03, .38), (.03, .3), (.1, .1)], 28, dau=False)
        for s in (1, -1):
            for i in range(10):  # lỗ giảm nặng trên đĩa vành
                a = i * TAU / 10
                with k.tai(math.cos(a) * .23, s * .062, math.sin(a) * .23, rz=0):
                    k.tien("#2b2d2e", [(-.01, .032), (.01, .032)], 6)
    with k.chat("son"):
        k.tien("#6d7072", [(-.17, 0), (-.17, .06), (-.15, .09), (.15, .09), (.17, .06), (.17, 0)], 18)
        for s in (1, -1):
            for i in range(6):
                k.tru("#3a3d3e", math.cos(i * TAU / 6) * .065, s * .168, math.sin(i * TAU / 6) * .065, .009, .009, .02, 6)
    with k.chat("kim-loai"):
        for i in range(20):  # đệm chữ V
            a0 = i * TAU / 20
            Q = lambda a, u, e: (math.cos(a) * (.456 + e - .045 * abs(u) ** 2.5), u * .155, math.sin(a) * (.456 + e - .045 * abs(u) ** 2.5))
            V = [Q(a0 + abs(u) * .16 + d, u, e) for e in (0, .012) for d in (0, .1) for u in (-1, 0, 1)]
            k.them(V, [[7, 10, 9, 6], [8, 11, 10, 7], [1, 7, 6, 0], [2, 8, 7, 1], [3, 9, 10, 4], [4, 10, 11, 5], [0, 6, 9, 3], [5, 11, 8, 2]], "#8a7560")
k.xong(ao=.2, dam=.6, tia=8, xa=420)

# ===== ĐỒ NHỎ =====
k = Khoi("pha-le-trang")  # cụm pha lê phát sáng, lăng trụ sáu mặt không đều, gốc bám đá
rr = np.random.default_rng(5)
for i, (x, z, h, ng, nx_) in enumerate(((0, 0, 1.5, .03, 0), (.35, .1, 1, .4, .1), (-.3, .2, .9, -.45, .15), (.05, -.35, .8, .2, -.5), (-.1, .4, .6, -.2, .5), (.22, .36, .42, .5, .5), (-.42, -.1, .5, -.6, -.1), (.42, -.2, .45, .6, -.3))):
    with k.o("sang"), k.chat("kinh"), k.tai(x, -.03, z * .68, rz=-ng, rx=nx_, ry=0):
        r = .075 + h * .075
        A = [(q + float(rr.uniform(-.22, .22))) * TAU / 6 for q in range(6)]
        R = [r * float(rr.uniform(.82, 1.12)) for _ in range(6)]
        dx, dz = float(rr.uniform(-.4, .4)) * r, float(rr.uniform(-.4, .4)) * r
        vai = [h * float(rr.uniform(.68, .84)) for _ in range(6)]
        V, M = [], []
        c0, c1 = mau(("#5f9fb0", "#8f7fb8", "#6f93b8")[i % 3]), mau(("#c4eef2", "#dccdf0", "#c9e2f2")[i % 3])
        for q in range(6):  # mỗi mặt đỉnh riêng cho cạnh sắc
            p = (q + 1) % 6
            for j, y in ((q, 0), (p, 0), (p, vai[p]), (q, vai[q])):
                e = .85 if y == 0 else 1
                V.append((math.cos(A[j]) * R[j] * e, y, math.sin(A[j]) * R[j] * e)); M.append(tron(c0, c1, y / h) * (.86 + .14 * (q % 2)))
            V += [V[-1], V[-2], (dx, h, dz)]; M += [M[-1], M[-2], c1 * 1.05]
        k.them(V, [f for q in range(6) for f in ([7 * q + 1, 7 * q, 7 * q + 3, 7 * q + 2], [7 * q + 5, 7 * q + 4, 7 * q + 6])], np.array(M))
with k.chat("be-tong"):
    for i in range(9):
        a = i * 2.4
        k.cau("#6c6a68", math.cos(a) * .4, .02, math.sin(a) * .3, .2, .09 + .03 * (i % 3), .17, 1, lech=.12)
k.xong(ao=.4, dam=.25, tia=6)

k = Khoi("da-mat-trang")  # tảng đá trăng: mặt vỡ góc, hố va chạm nhỏ, chân lún bụi
P, F = bau(4)
P = np.array(P)
rr = np.random.default_rng(11)
D0 = 1 + .17 * np.sin(P[:, 0] * 3.7) * np.cos(P[:, 2] * 4.1 + P[:, 1] * 2) + .05 * np.sin(P[:, 0] * 9 + P[:, 1] * 7) * np.cos(P[:, 2] * 8)
for _ in range(11):  # chặt phẳng vài mặt
    n = rr.normal(size=3); n /= np.linalg.norm(n)
    t = P @ n
    D0 = np.where(t > 0, np.minimum(D0, float(rr.uniform(.84, .98)) / np.maximum(t, .05)), D0)
sam = np.zeros(len(P))
for _ in range(16):  # hố nhỏ có gờ
    n = rr.normal(size=3); n[1] = abs(n[1]); n /= np.linalg.norm(n)
    w = float(rr.uniform(.09, .24))
    t = np.arccos(np.clip(P @ n, -1, 1)) / w
    D0 += w * .5 * (-np.exp(-(t / .6) ** 2 * 1.4) + .35 * np.exp(-((t - 1) / .25) ** 2)); sam += .3 * np.exp(-(t / .6) ** 2)
D0 += rr.normal(size=len(P)) * .006
Q = P * D0[:, None] * (1.25, .92, 1.065) + (0, .5, 0)
C0 = np.array([tron(mau("#605e5b"), mau("#9a9791"), float(np.clip((y + .3) / 1.4, 0, 1))) for y in Q[:, 1]]) * (1 - sam)[:, None]
with k.chat("be-tong"):  # "da" có rêu, trên trăng thì không
    k.them(Q, F, C0)
k.xong(ao=.6, dam=.5, tia=8, xa=160)

k = Khoi("co-trang")  # cờ đỏ sao vàng cắm trên mặt trăng, vải nhăn vì gấp lâu, thanh ngang căng mép trên
with k.chat("thep"):
    k.ong("#a7abac", [(0, 0, 0), (0, 2.2, 0)], .032, 10).ong("#b8bbbb", [(0, 2.2, 0), (0, 4.38, 0)], .024, 10).cau("#b8bbbb", 0, 4.385, 0, .03, .02, .03, 1)
    k.tru("#7d8284", 0, 2.2, 0, .04, .04, .07, 10)
    k.ong("#b8bbbb", [(0, 4.3, 0), (2.5, 4.3, 0)], .014, 7).tru("#7d8284", 0, 4.3, 0, .036, .036, .08, 10)
def song(x, y):
    v = (4.27 - y) / 1.58
    return .035 * math.sin(x * 5.2 + v * 1.6) * (.35 + v) + .014 * math.sin(x * 13 + v * 5) + .012 * math.sin(y * 11 + x * 2) + .02 * v * math.sin(x * 2.1)
with k.chat("vai"):
    A, B = 30, 14
    ds = lambda i, j: (.02 + 2.46 * i / A, 4.28 - 1.58 * j / B - .02 * math.sin(i / A * 3.1) * (j == B))
    with k.chi("gan"):
        for s in (1, -1):
            V = [(*ds(i, j), song(*ds(i, j)) + s * .003) for i in range(A + 1) for j in range(B + 1)]
            k.them(V, [[i * (B + 1) + j, i * (B + 1) + j + 1, (i + 1) * (B + 1) + j + 1, (i + 1) * (B + 1) + j][::s] for i in range(A) for j in range(B)], "#a5241e")
            # ngôi sao chia nhỏ để bám theo nếp vải
            R = [(math.sin(i * TAU / 10) * (.48 if i % 2 == 0 else .183), math.cos(i * TAU / 10) * (.48 if i % 2 == 0 else .183)) for i in range(10)]
            V, G, m = [], [], 5
            for i in range(10):
                a, b, o = R[i], R[(i + 1) % 10], len(V)
                for q in range(m + 1):
                    for e in (0, 1):
                        x, y = 1.25 + (a if e == 0 else b)[0] * q / m, 3.49 + (a if e == 0 else b)[1] * q / m
                        V.append((x, y, song(x, y) + s * .026))
                G += [[o + 2 * q, o + 2 * q + 1, o + 2 * q + 3, o + 2 * q + 2][::s] for q in range(m)]
            k.them(V, G, "#d9ab35")
    with k.chi("xa"):  # bản xa: lá cờ phẳng, sao nổi hẳn ra để không chìm vào vải
        for s in (1, -1):
            k.them([(.02, 4.28, 0), (2.48, 4.28, 0), (2.48, 2.7, 0), (.02, 2.7, 0)], [[0, 3, 2, 1][::s]], "#a5241e")
            k.them([(1.25 + a, 3.49 + b, s * .03) for a, b in R] + [(1.25, 3.49, s * .03)], [[10, (i + 1) % 10, i][::s] for i in range(10)], "#d9ab35")
    for i in range(6):
        k.vanh("#c9c4b4", .02, 4.2 - i * .29, 0, .03, .006, canh=8, ngang=4)
with k.chi("xa"), k.chat("thep"):
    k.ong("#a7abac", [(0, 0, 0), (0, 4.38, 0)], .05, 4)
k.xong(ao=.3, dam=0, tia=6, xa=560)

k = Khoi("mu-phi-hanh")  # cổ mũ và bình dưỡng khí, đeo theo đầu và lưng người chơi; gốc ở chân người
with k.chat("son"):
    k.vanh("#c8c7c1", 0, 1.165, .02, .2, .03, canh=30, ngang=8)
    k.hop("#cfcec8", 0, .95, -.25, .35, .45, .18, vat=.035)
    k.hop("#b9b8b2", 0, .9, -.345, .27, .26, .012, vat=.004)
    k.hop("#8a8d8e", 0, 1.19, -.25, .26, .05, .14, vat=.012)
    for s in (1, -1):  # bình ôxy hai bên lưng
        k.tien("#a9b0b2", [(.74, .03), (.755, .045), (1.09, .045), (1.12, .03), (1.14, .012)], 14, tam=(s * .195, -.25))
    k.hop("#9a2f28", 0, 1.06, -.342, .2, .022, .012, vat=.003)
with k.chat("thep"):
    k.vanh("#a7abac", 0, 1.198, .02, .2, .012, canh=30, ngang=6).vanh("#a7abac", 0, 1.13, .02, .205, .012, canh=30, ngang=6)
    with k.chi("gan"):
        for i in range(8):
            a = i * TAU / 8 + .2
            k.hop("#7d8284", math.cos(a) * .226, 1.17, .02 + math.sin(a) * .226, .014, .03, .034, ry=-a, vat=.003)
        for s in (1, -1):
            for y in (.76, 1.13):
                k.cau("#8d9294", s * .15, y, -.342, .008, muc=1)
            k.ong("#8d9294", [(s * .195, 1.14, -.25), (s * .195, 1.165, -.25), (s * .1, 1.18, -.25)], .008, 6)
with k.chat("cao-su"):
    for s, c in ((1, "#7a2a25"), (-1, "#2c4a68")):  # ống khí có gân
        P = [(s * .12, 1.15, -.2), (s * .2, 1.19, -.09), (s * .235, 1.17, .04), (s * .19, 1.11, .15), (s * .1, 1.08, .2)]
        k.ong(c, P, .016, 8)
        with k.chi("gan"):
            for i in range(4):
                for t in (.2, .5, .8):
                    a, b = np.array(P[i]), np.array(P[i + 1])
                    k.ong(c, [a + (b - a) * (t - .06), a + (b - a) * (t + .06)], .02, 7)
k.xong(ao=.2, dam=.5, tia=8, xa=320)

k = Khoi("nguoi-sao")  # người sao da xanh rêu cao 1,1 m, ba ngón tay, hai râu
G, G2, G3 = "#7d9a68", "#5c7a4e", "#a3b48a"
khoi = [((0, .43, -.01), (.105, .14, .085), 0, G), ((0, .3, 0), (.12, .11, .1), 0, G3), ((0, .22, -.005), (.1, .07, .08), 0, G), ((0, .52, -.01), (.12, .05, .06), 0, G2), ((0, .6, 0), (.038, .08, .04), 0, G),
        ((0, .87, -.02), (.2, .175, .2), 0, G), ((0, .95, -.05), (.18, .13, .17), 0, G2), ((0, .75, .055), (.105, .095, .11), 0, G), ((0, .69, .085), (.06, .045, .06), 0, G3), ((0, .755, .165), (.022, .03, .02), 0, G),
        ((0, .7, .145), (.045, .012, .015), 0, G2), ((0, .683, .14), (.038, .012, .015), 0, G3)]
for s in (1, -1):
    khoi += [((s * .095, .865, .135), (.07, .022, .035), s * .12, G2), ((s * .085, .757, .1), (.045, .03, .045), 0, G)]  # gờ mày, gò má
    for A, B, r0, r1, n in (((s * .12, .51, 0), (s * .235, .4, .05), .034, .026, 7), ((s * .235, .4, .05), (s * .32, .32, .18), .027, .02, 8),
                            ((s * .065, .22, 0), (s * .09, .12, .035), .052, .036, 5), ((s * .09, .12, .035), (s * .09, .035, 0), .034, .027, 5)):
        for i in range(n + 1):
            t = i / n
            khoi.append((tuple(A[q] + (B[q] - A[q]) * t for q in range(3)), (r0 + (r1 - r0) * t,) * 3, 0, G if t < .7 else G2))
    khoi += [((s * .325, .315, .195), (.03, .022, .032), 0, G2), ((s * .09, .022, .04), (.045, .022, .07), 0, G2)]
    for e in (-1, 0, 1):
        for q in range(4):  # ngón tay, ngón chân
            khoi.append(((s * .33 + e * (.018 + q * .004), .31 - q * .012, .215 + q * .017), (.0125, .0115, .013), 0, G2))
        khoi.append(((s * .09 + e * .03, .016, .1), (.018, .016, .028), 0, G2))
with k.chat("da-nguoi"):
    k.nan(khoi, luoi=.0105, muot=5, giu=.2)
    for s in (1, -1):
        k.ong(G, [(s * .075, 1.0, -.02), (s * .12, 1.13, 0), (s * .165, 1.21, .03), (s * .195, 1.26, .055)], [.017, .011, .008, .009], 8, c2=G2)
with k.chat("men"):
    for s in (1, -1):  # mắt hạnh nhân đen bóng chìm trong hốc
        k.cau("#0c0d10", s * .082, .82, .14, .062, .038, .036, 3, xoay_=(0, s * .42, s * .42))
with k.chat("da-nguoi"), k.chi("gan"):
    k.ong("#3c4d34", [(-.036, .694, .153), (0, .69, .162), (.036, .694, .153)], .003, 5)
    for s in (1, -1):
        k.cau("#33412d", s * .009, .738, .183, .004, .006, .003, 1)
with k.o("sang"):
    for s in (1, -1):
        with k.chi("gan"):
            k.cau("#ffe59a", s * .2, 1.285, .06, .03, .034, .03, muc=2)
        with k.chi("xa"):
            k.cau("#ffe59a", s * .2, 1.285, .06, .036, muc=1)
k.xong(ao=.3, dam=.6, tia=8, xa=700)

xuat("vu-tru", cach=26)
