"""Nhân vật: đầu, tóc, khăn nón, áo quần, tay chân; tất cả dùng chung một bộ xương.

Xuất nhan-vat.glb. Game ghép các mảnh theo từng người rồi tự diễn hoạt (đi, chạy, ngồi, vẫy, chớp mắt).
Tên mảnh: dau, mat-*, toc-*, mu-*, ao-*, tay-*, ta-*, quan-*, vay-*, phu-*.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thu_vien import *

don_canh()
VAI = .228
# tên: (gốc xương, xương cha). Số 0 là bên -x, 1 là bên +x.
XUONG = {
    "goc": ((0, 0, 0), None), "hong": ((0, .86, 0), "goc"), "lung": ((0, .98, 0), "hong"), "nguc": ((0, 1.16, 0), "lung"),
    "dau": ((0, 1.42, 0), "nguc"), "mat": ((0, 1.622, .2), "dau"), "toc": ((0, 1.5, -.2), "dau"),
    "ta_truoc": ((0, .97, 0), "hong"), "ta_truoc2": ((0, .6, .24), "ta_truoc"), "ta_sau": ((0, .97, 0), "hong"), "ta_sau2": ((0, .6, -.24), "ta_sau"),
}
for i, s in ((0, -1), (1, 1)):
    XUONG |= {f"vai_{i}": ((s * VAI, 1.285, 0), "nguc"), f"khuyu_{i}": ((s * VAI, 1.045, 0), f"vai_{i}"), f"tay_{i}": ((s * VAI, .81, 0), f"khuyu_{i}"),
              f"dui_{i}": ((s * .1, .82, 0), "hong"), f"goi_{i}": ((s * .1, .45, 0), f"dui_{i}"), f"chan_{i}": ((s * .1, .1, 0), f"goi_{i}")}


def chuyen(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def w_than(V):
    y = V[:, 1]
    a, b = chuyen(y, .88, 1.04), chuyen(y, 1.06, 1.22)
    return {"hong": 1 - a, "lung": a * (1 - b), "nguc": a * b}


def w_chan(i):
    def f(V):
        y = V[:, 1]
        h, g, c = chuyen(y, .76, .90), 1 - chuyen(y, .37, .53), 1 - chuyen(y, .06, .13)
        return {"hong": h, f"dui_{i}": (1 - h) * (1 - g), f"goi_{i}": g * (1 - c), f"chan_{i}": g * c}
    return f


def w_tay(i):
    def f(V):
        y = V[:, 1]
        k, t = 1 - chuyen(y, .97, 1.12), 1 - chuyen(y, .78, .84)
        return {f"vai_{i}": 1 - k, f"khuyu_{i}": k * (1 - t), f"tay_{i}": k * t}
    return f


def w_vay(V):
    """Váy: trên theo hông, dưới chia mềm cho hai đùi."""
    y, x = V[:, 1], V[:, 0]
    h = chuyen(y, .55, .93)
    p = chuyen(x, -.16, .16)
    g = (1 - chuyen(y, .3, .56)) * .9
    return {"hong": h, "dui_0": (1 - h) * (1 - p) * (1 - g), "dui_1": (1 - h) * p * (1 - g), "goi_0": (1 - h) * (1 - p) * g, "goi_1": (1 - h) * p * g}


def w_ta(t):
    def f(V):
        k = chuyen(V[:, 1], .72, .5)
        return {f"ta_{t}": 1 - k, f"ta_{t}2": k}
    return f


def w_toc(V):
    k = 1 - chuyen(V[:, 1], 1.28, 1.55)
    return {"dau": 1 - k, "toc": k}


def xong(k, ao=.16, dam=.65, **kw):
    k.xong(ao=ao, dam=dam, dat=False, tia=20, sang=.08, **kw)


TRANG, DEN = "#ffffff", "#201418"

# ===== ĐẦU =====
k = Khoi("dau")
with k.theo("dau"), k.o("da"):
    hong_ = "#ffc6b4"
    K = [((0, 1.665, 0), (.25, .235, .235), 0, TRANG), ((0, 1.55, .035), (.195, .145, .185), 0, TRANG), ((0, 1.592, .238), (.026, .021, .028), 0, "#ffd2c2")]
    for s in (1, -1):
        K += [((s * .13, 1.545, .118), (.088, .075, .085), 0, hong_), ((s * .25, 1.62, -.012), (.035, .062, .045), -s * .2, "#ffcab8")]
    k.nan(K, .0145, 6, .21, .02)
with k.theo(lambda V: {"dau": chuyen(V[:, 1], 1.34, 1.44), "nguc": 1 - chuyen(V[:, 1], 1.34, 1.44)}), k.o("da"):
    k.tien("#e9c9bd", [(1.27, .1, .085), (1.34, .072, .068), (1.42, .068, .066), (1.5, .08, .075)], 14)
with k.theo("dau"):  # miệng cười
    t = np.linspace(-1, 1, 9)
    k.ong("#8f2f2f", [(.056 * u, 1.505 + .017 * u * u, .2215 - .018 * u * u) for u in t], [.003, .006, .008, .0095, .01, .0095, .008, .006, .003], 6)
xong(k, dam=.35)


def mat(ten, may=1.0, mi=False, hip=False):
    """Mắt, lông mày. mi: hàng mi cong; hip: mắt cười của người già."""
    k = Khoi(ten)
    for s in (1, -1):
        x = s * .092
        g = s * .30
        with k.theo("mat"):
            if hip:
                t = np.linspace(-1, 1, 9)
                k.ong(DEN, [(x + .042 * u, 1.625 + .018 * (1 - u * u), .231 - s * .010 * u - .004 * u * u) for u in t], [.004, .007, .009, .01, .01, .01, .009, .007, .004], 6)
            else:
                k.cau("#ffffff", x, 1.622, .206, .046, .057, .022, 2, xoay_=(0, g, 0))
                k.cau("#4a2a1c", x - s * .003, 1.620, .2165, .034, .046, .0175, 2, xoay_=(0, g, 0))
                k.cau(DEN, x - s * .003, 1.622, .2215, .022, .032, .016, 2, xoay_=(0, g, 0))
                k.cau("#ffffff", x + .012, 1.642, .2325, .012, .015, .007, 2)
                k.cau("#e8c9b0", x - .012, 1.600, .2325, .008, .008, .005, 1)
                t = np.linspace(-1, 1, 9)
                k.ong(DEN, [(x + .05 * u, 1.668 + .015 * (1 - u * u) - .006, .222 - s * .012 * u - .006 * u * u) for u in t], [.003, .006, .008, .009, .009, .009, .008, .006, .003], 5)
                if mi:
                    for j in range(3):
                        u = s * (.62 + j * .24)
                        p = np.array([x + .05 * u, 1.672 + .012 * (1 - u * u), .222 - s * .012 * u])
                        k.ong(DEN, [p, p + (s * .012, .012, .006), p + (s * .022, .03 - j * .006, .006)], [.005, .004, .001], 4)
        with k.theo("dau"), k.o("toc"):
            t = np.linspace(-1, 1, 7)
            k.ong(TRANG, [(x + s * .004 + .043 * u, 1.722 + .012 * (1 - u * u) - s * u * .004, .2075 - s * .014 * u - .006 * u * u) for u in t], np.array([.004, .009, .011, .011, .010, .008, .003]) * may, 6)
    k.xong(dam=0)


mat("mat-nam", 1.0)
mat("mat-nu", .65, mi=True)
mat("mat-gia", 1.25, hip=True)


# ===== TÓC =====
def chom(k, goc, ngon, day, r=(.5, 1, .8, .1), n=7, det=.55, c="#ffffff", c2="#c9b8b0"):
    """Lọn tóc: ống dẹt thon hai đầu qua ba điểm."""
    a, b, d = np.array(goc, float), np.array(day, float), np.array(ngon, float)
    t = np.linspace(0, 1, n)
    P = (1 - t)[:, None] ** 2 * a + 2 * (t * (1 - t))[:, None] * b + t[:, None] ** 2 * d
    k.ong(c, P, np.interp(t, np.linspace(0, 1, len(r)), r) * .062, 7, det=det, c2=c2)


def mu_toc(k, them=()):
    k.nan([((0, 1.705, -.035), (.268, .232, .247), 0, TRANG), ((0, 1.62, -.10), (.248, .21, .185), 0, TRANG), *them], .018, 6, .15)


k = Khoi("toc-nam")
with k.theo("dau"), k.o("toc"):
    mu_toc(k, [((.1, 1.86, .06), (.16, .075, .15), .1, TRANG), ((-.08, 1.86, .02), (.17, .07, .17), 0, TRANG)])
    for i, (x0, x1, y1) in enumerate(((.17, .235, 1.70), (.13, .15, 1.745), (.08, .06, 1.765), (.03, -.03, 1.765), (-.02, -.11, 1.755), (-.08, -.18, 1.735), (-.13, -.235, 1.69))):
        z1 = .232 - abs(x1) ** 2 * 2.1
        chom(k, (x0 * .8, 1.905, .06), (x1, y1, z1), ((x0 + x1) / 2, 1.895, .27), (.7, 1.15, .95, .1))
    for s in (1, -1):
        chom(k, (s * .22, 1.78, .06), (s * .247, 1.60, .055), (s * .272, 1.70, .07), (.6, .8, .6, .1))
xong(k)


def nu(k, mai=True):
    mu_toc(k)
    if mai:
        for s in (1, -1):
            chom(k, (s * .015, 1.935, .03), (s * .215, 1.70, .145), (s * .13, 1.90, .28), (.7, 1.25, 1.2, .35))
            chom(k, (s * .03, 1.93, .0), (s * .25, 1.665, .06), (s * .22, 1.93, .17), (.8, 1.3, 1.2, .4))
            chom(k, (s * .235, 1.72, .08), (s * .235, 1.475, .09), (s * .29, 1.58, .10), (.4, .62, .5, .06))


k = Khoi("toc-dai")
with k.theo(w_toc), k.o("toc"):
    nu(k)
    k.tien("#e2d6d0", [(1.0, .10, .035, 0, -.255), (1.06, .135, .055, 0, -.25), (1.2, .165, .07, 0, -.235), (1.36, .185, .085, 0, -.2), (1.52, .215, .12, 0, -.14), (1.68, .22, .15, 0, -.09)], 18, nep=.07, so_nep=9)
    for i in range(7):
        x = -.15 + i * .05
        chom(k, (x * 1.15, 1.6, -.24), (x * .8, .98 + .03 * (i % 3), -.30), (x * 1.2, 1.25, -.32), (.5, .9, .9, .1))
xong(k)
k = Khoi("toc-mai")  # chỉ mái và tóc ôm đầu, để đội khăn
with k.theo("dau"), k.o("toc"):
    nu(k)
xong(k)
k = Khoi("toc-bui")
with k.theo("dau"), k.o("toc"):
    nu(k)
    k.nan([((0, 1.64, -.31), (.115, .11, .095), 0, TRANG)], .016, 3, .3)
    for a in (0, 1.1, 2.2):
        q = np.linspace(0, TAU, 15)
        k.ong(TRANG, [(math.cos(a) * math.sin(u) * .095, 1.64 + math.sin(a) * math.sin(u) * .095, -.325 - .075 * abs(math.cos(u))) for u in q], .03, 6, c2="#d8c8c0")
with k.theo("dau"):
    k.ong("#e8b02c", [(-.17, 1.72, -.33), (.16, 1.58, -.33)], .009, 6).cau("#e2453c", -.175, 1.722, -.33, .022, muc=2)
xong(k)
k = Khoi("toc-be")  # bé gái: hai chỏm buộc nơ
with k.theo("dau"), k.o("toc"):
    nu(k)
    for s in (1, -1):
        chom(k, (s * .21, 1.80, -.06), (s * .37, 1.52, -.05), (s * .44, 1.86, -.07), (.5, 1.3, 1.2, .1), det=.8)
with k.theo("dau"):
    for s in (1, -1):
        for q in (1, -1):
            k.cau("#ff5f7f", s * .245 + q * .032, 1.835 + .012 * q, -.055, .034, .024, .018, 2)
        k.cau("#ffd23f", s * .245, 1.835, -.045, .014, muc=1)
xong(k)
k = Khoi("rau")
with k.theo("dau"), k.o("toc"):
    for i in range(9):
        s = (i - 4) / 4
        chom(k, (s * .09, 1.485, .185 - abs(s) * .03), (s * .035, 1.235 + abs(s) * .075, .235), (s * .1, 1.36, .245), (.5, .62, .45, .04), 6)
    for s in (1, -1):
        chom(k, (s * .008, 1.548, .238), (s * .115, 1.49, .195), (s * .06, 1.555, .245), (.2, .4, .3, .04), 6)
xong(k)

# ===== MŨ, KHĂN =====
k = Khoi("mu-non")
with k.theo("dau"):
    n = 26
    r = [(1.775, .53), (1.79, .535)] + [(1.79 + .43 * t, .53 * (1 - t) ** .96 + .006) for t in np.linspace(.03, 1, 13)]
    k.tien(np.array([mau("#f3dfa2") * (.80 if i % 2 else 1.02) for i in range(len(r))]), r, n, dau=False)
    k.tien("#cfae68", [(1.775, .528), (1.80, .49), (2.19, .02)], n, dau=False)
    k.vanh("#c79a4a", 0, 1.782, 0, .53, .011, canh=n, ngang=5)
    k.cau("#c79a4a", 0, 2.222, 0, .018, .02, .018, 1)
xong(k, dam=.4)
k = Khoi("phu-quai-non")
with k.theo("dau"), k.o("phu"):
    for s in (1, -1):
        k.ong(TRANG, [(s * .30, 1.93, .03), (s * .268, 1.68, .055), (s * .20, 1.49, .10), (s * .08, 1.425, .135), (0, 1.41, .14)], .02, 5, det=.35)
k.xong(dam=0)

k = Khoi("mu-khan-dong")
with k.theo("dau"), k.o("mu"):
    for i in range(5):
        y, R = 1.775 + i * .026, .262 + .007 * math.sin(i * 1.4)
        q = np.linspace(0, TAU, 27)
        k.ong(np.full(3, .82 + .18 * (i % 2)), [(math.sin(a) * R, y + .028 * math.cos(a), math.cos(a) * R * .96 - .015) for a in q], .03, 7)
    for s in (1, -1):  # nếp chữ nhân trước trán
        k.ong(TRANG, [(s * .10, 1.89, .225), (0, 1.80, .268)], [.02, .028], 6)
xong(k)
k = Khoi("mu-man")
with k.theo("dau"), k.o("mu"):
    for i in range(5):
        q = np.linspace(-2.45, 2.45, 27)
        R, z = .262 + i * .043, -.02 - i * .012
        k.ong(np.full(3, 1.0 if i % 2 == 0 else .72), [(math.sin(a) * R, 1.715 + .055 * i * .35 + math.cos(a) * R * .52 + .045, z + math.cos(a) * R * .42 - .03) for a in q], .027, 7)
with k.theo("dau"):
    for i in range(9):
        a = (i - 4) * .42
        k.cau("#fff3c4", math.sin(a) * .40, 1.79 + math.cos(a) * .36 * .52, math.cos(a) * .36 * .42 - .055, .017, muc=1)
xong(k)
k = Khoi("mu-mo-qua")
with k.theo("dau"), k.o("mu"):
    k.nan([((0, 1.70, -.05), (.285, .25, .265), 0, TRANG), ((.215, 1.585, -.02), (.075, .17, .16), -.1, TRANG), ((-.215, 1.585, -.02), (.075, .17, .16), .1, TRANG)], .02, 5, .16)
    for s in (1, -1):  # mỏ quạ nhọn trước trán
        k.ong(TRANG, [(s * .255, 1.70, .085), (s * .17, 1.80, .185), (s * .07, 1.875, .235), (0, 1.90, .262)], [.05, .06, .055, .03], 8, det=.5)
    k.ong(TRANG, [(0, 1.93, .16), (0, 1.92, .26), (0, 1.865, .315)], [.05, .04, .006], 7, det=.6)
    k.ong(TRANG, [(0, 1.50, -.24), (.05, 1.40, -.29), (.09, 1.27, -.30)], [.05, .055, .02], 7, det=.4).ong(TRANG, [(0, 1.50, -.24), (-.05, 1.42, -.29), (-.10, 1.31, -.29)], [.05, .055, .02], 7, det=.4)
    k.cau(TRANG, 0, 1.50, -.255, .05, .04, .035)
xong(k)
k = Khoi("mu-pieu")
SOC = ("#d6336c", "#f2b632", "#2f9e44", "#e8442e", "#f6f1e2")
with k.theo("dau"):
    with k.o("mu"):
        k.nan([((0, 1.735, -.04), (.285, .225, .265), 0, TRANG)], .02, 4, .16)
        for s in (1, -1):
            k.tien(TRANG, [(1.40, .035, .15, s * .295, -.05), (1.55, .04, .155, s * .30, -.05), (1.72, .05, .16, s * .275, -.05), (1.86, .06, .16, s * .2, -.05)], 12)
        k.hop(TRANG, 0, 1.925, .10, .40, .06, .30, rx=.18, vat=.025)
    for i in range(7):
        k.hop(SOC[i % 5], -.165 + i * .055, 1.905, .262, .052, .075, .02, rx=.15, vat=.008)
    for s in (1, -1):
        for i, c in enumerate(SOC):
            k.hop(c, s * .327, 1.575 - i * .032, -.05, .02, .022, .285, vat=.006)
        for i in range(5):
            k.cau(SOC[i], s * .30, 1.385, -.17 + i * .06, .024, muc=1).ong(SOC[i], [(s * .30, 1.38, -.17 + i * .06), (s * .30, 1.32, -.17 + i * .06)], .012, 4)
xong(k)
k = Khoi("mu-bao-hiem")
with k.theo("dau"):
    with k.o("mu"):
        k.nan([((0, 1.765, -.025), (.335, .262, .335), 0, TRANG)], .02, 3, .22)
        k.hop(TRANG, 0, 1.775, .33, .40, .035, .15, rx=.12, vat=.015)
    k.hop("#22252b", 0, 1.87, .275, .34, .05, .05, rx=-.6, vat=.02)
    for s in (1, -1):
        k.ong("#22252b", [(s * .28, 1.70, .0), (s * .22, 1.52, .08), (0, 1.41, .13)], .013, 5)
xong(k)
k = Khoi("mu-canh-chuon")  # mũ ông Táo
with k.theo("dau"):
    k.tien("#1c1820", [(1.755, .272, .262, 0, -.02), (1.86, .27, .26, 0, -.02), (1.94, .24, .22, 0, -.03), (1.97, .15, .14, 0, -.05)], 20)
    k.tien("#1c1820", [(1.9, .17, .1, 0, -.12), (2.1, .16, .09, 0, -.13), (2.17, .1, .06, 0, -.13)], 16)
    for s in (1, -1):
        k.la("#1c1820", (s * .24, 1.83, -.12), (s, .1, 0), .52, .15, "#3a3340", 0, len_=(0, 0, 1), dot=6)
        k.cau("#ffc933", s * .74, 1.885, -.12, .035).ong("#ffc933", [(s * .24, 1.83, -.115), (s * .72, 1.88, -.115)], .008, 4)
    k.cau("#ffc933", 0, 1.86, .245, .05, .05, .02).cau("#e8302a", 0, 1.86, .262, .022, muc=2)
    k.vanh("#ffc933", 0, 1.775, -.02, .272, .013, canh=24, ngang=5)
xong(k)

# ===== THÂN ÁO =====
VAI_ = [(1.29, .205, .118), (1.345, .135, .092), (1.375, .088, .076)]


def than(k, eo=.158, hong_=None, day=.82, nep=.03):
    """Thân từ gấu áo tới cổ, vai xuôi."""
    v = [(day, *(hong_ or (.205, .15))), (.9, .19, .142), (1.0, eo, eo * .79), (1.1, eo + .02, .13), (1.2, .21, .146)] + VAI_
    v = [(y, a + .008, b + .008) for y, a, b in v]
    k.tien(TRANG, v, 24, dau=False, nep=nep, so_nep=6)
    for s in (1, -1):
        k.cau(TRANG, s * (VAI - .045), 1.268, 0, .078, .062, .086)


def z_than(y, x=0):
    b = np.interp(y, [.82, .9, 1.0, 1.1, 1.2, 1.29, 1.345], [.158, .15, .14, .138, .154, .126, .10])
    a = np.interp(y, [.82, .9, 1.0, 1.1, 1.2, 1.29, 1.345], [.213, .198, .18, .195, .218, .213, .143])
    return b * math.sqrt(max(.05, 1 - (x / a) ** 2))


def nut(k, c, x, y, r=.013):
    k.cau(c, x, y, z_than(y, x) + .006, r, r, r * .7, 2)


def co_dung(k, c=TRANG, r=.088):
    k.tien(c, [(1.335, r + .018, r + .008), (1.36, r + .004, r - .002), (1.405, r - .004, r - .008), (1.41, r - .014, r - .018)], 18, dau=False)


def hoa_theu(k, x, y, z, s=.03):
    for i in range(5):
        a = i * TAU / 5
        k.cau(TRANG, x + math.cos(a) * s * .62, y + math.sin(a) * s * .62, z, s * .42, s * .42, s * .22, 1)


k = Khoi("ao-thun")  # áo cộc, áo sơ mi hiện đại
with k.theo(w_than):
    with k.o("ao"):
        than(k, .175, (.21, .155), .78)
        k.vanh("#dedede", 0, 1.375, .004, .083, .014, rx=.1, canh=18)
        for s in (1, -1):
            k.la(TRANG, (0, 1.375, .092), (s * 1, -.55, .25), .13, .075, cong=.1, len_=(0, .4, 1), dot=3)
        k.hop("#dcdcdc", .1, 1.17, z_than(1.17, .1) + .006, .085, .09, .014, vat=.005, ry=.35)
    for y in (1.27, 1.18, 1.09, 1.0, .91):
        nut(k, "#fff8ea", 0, y, .011)
xong(k)
k = Khoi("ao-ba-ba")
with k.theo(w_than):
    with k.o("ao"):
        than(k, .182, (.232, .172), .66)
        for s in (1, -1):
            k.hop("#e4e4e4", s * .105, .80, .165, .11, .12, .016, vat=.006, ry=s * .35).hop("#c8c8c8", s * .105, .855, .17, .115, .02, .018, vat=.005, ry=s * .35)
    with k.o("phu"):
        k.ong(TRANG, [(0, y, z_than(max(y, .82)) + .006 + max(0, .82 - y) * .08) for y in np.linspace(1.35, .67, 10)], .007, 5)
        k.vanh(TRANG, 0, 1.365, .006, .092, .010, rx=.18, canh=20, ngang=5)
        for i in range(5):
            nut(k, TRANG, .0, 1.28 - i * .11, .015)
xong(k)
k = Khoi("ao-ngu-than")
with k.theo(w_than):
    with k.o("ao"):
        than(k, .185, (.215, .16), .88)
        co_dung(k)
        k.ong("#d2d2d2", [(0, 1.36, .092), (-.06, 1.31, .125), (-.13, 1.24, .13), (-.178, 1.14, .09), (-.19, 1.0, .06), (-.198, .9, .06)], .010, 5)
    co_dung(k, "#ffffff", .080)
    with k.o("phu"):
        for x, y, z in ((0, 1.385, .088), (-.075, 1.30, .128), (-.155, 1.21, .118), (-.19, 1.08, .068), (-.198, .95, .064)):
            k.cau(TRANG, x, y, z, .018, muc=2)
        for sx, r in ((.0, .055),):  # hoa văn tròn trước ngực
            k.vanh(TRANG, sx + .07, 1.13, z_than(1.13, .07) + .004, r, .006, rx=math.pi / 2, ry=.35, canh=18, ngang=4)
            hoa_theu(k, .07, 1.13, z_than(1.13, .07) + .004, .034)
xong(k)
k = Khoi("ao-dai")
with k.theo(w_than):
    with k.o("ao"):
        than(k, .146, (.198, .148), .86, 0)
        co_dung(k)
    with k.o("phu"):
        k.vanh(TRANG, 0, 1.408, 0, .078, .006, canh=18, ngang=4)
        for x, y, s in ((-.07, 1.25, .036), (.055, 1.19, .03), (-.02, 1.12, .028), (.08, 1.08, .022)):
            hoa_theu(k, x, y, z_than(y, x) + .004, s)
xong(k)
k = Khoi("ao-tu-than")
with k.theo(w_than):
    with k.o("ao"):  # áo mở phía trước
        v = [(.9, .20, .155), (1.0, .172, .142), (1.1, .188, .146), (1.2, .22, .16), (1.29, .216, .134), (1.345, .147, .106), (1.372, .102, .09)]
        k.tien(TRANG, v, 24, dau=False, cung=(.52, TAU - .52))
        for s in (1, -1):
            k.cau(TRANG, s * (VAI - .045), 1.268, 0, .078, .062, .086)
            k.ong("#d6d6d6", [(s * .055, 1.372, .078), (s * .085, 1.31, .115), (s * .11, 1.2, .142), (s * .095, 1.08, .13), (s * .088, .97, .13)], .013, 6)
    with k.o("phu"):  # yếm
        k.tien(TRANG, [(.9, .18, .14), (1.0, .153, .126), (1.1, .165, .132), (1.2, .19, .143), (1.27, .175, .125), (1.325, .1, .09)], 24, dau=False, cung=(-1.15, 1.15))
    with k.o("da"):
        k.tien("#f2dcd2", [(1.22, .195, .13), (1.30, .16, .108), (1.36, .09, .082)], 18, dau=False)
    with k.o("dai"):
        k.tien(TRANG, [(.94, .186, .152), (.965, .19, .158), (1.0, .186, .155), (1.035, .182, .152), (1.055, .178, .148)], 24, dau=False)
        k.cau(TRANG, .03, .995, .162, .04, .032, .028)
xong(k)
k = Khoi("phu-dai-lung")  # hai dải lụa buông trước váy
with k.theo(w_ta("truoc")), k.o("dai"):
    for s, L in ((1, .56), (-1, .46)):
        t = np.linspace(0, 1, 8)
        V = [(.03 + s * (.012 + .05 * q) + u * (.022 + .016 * q), .985 - L * q, .175 + .115 * q + .012 * math.sin(q * 9 + s)) for q in t for u in (-1, 1)]
        k.them(V, [[2 * j + 1, 2 * j, 2 * j + 2, 2 * j + 3] for j in range(7)], TRANG)
k.xong(dam=0)
k = Khoi("ao-thai")
with k.theo(w_than):
    with k.o("ao"):
        than(k, .148, (.18, .142), .93, 0)
        co_dung(k)
    with k.o("dai"):
        k.tien(TRANG, [(.90, .188, .15), (.93, .19, .152), (.985, .178, .142), (1.0, .172, .138)], 24, dau=False)
    for i in range(6):  # cúc bạc hình bướm
        y = 1.325 - i * .055
        z = z_than(y) + .008
        for s in (1, -1):
            k.cau("#eef1f5", s * .026, y + .009, z, .022, .013, .007, 2, xoay_=(0, 0, s * .5)).cau("#d5dbe3", s * .021, y - .009, z, .015, .010, .006, 1)
        k.cau("#ffffff", 0, y, z + .004, .008, muc=1)
    q = np.linspace(-.5 * math.pi, .5 * math.pi, 17)
    k.ong("#e6eaf0", [(math.sin(a) * .10, 1.335 - .06 * math.cos(a), .06 + .075 * math.cos(a)) for a in q], .009, 5)
xong(k)


# ===== TAY =====
def ban_tay(k, i, s):
    x = s * VAI
    with k.o("da"):
        k.nan([((x, .775, .004), (.030, .042, .044), 0, TRANG), ((x, .728, .008), (.028, .040, .040), 0, "#ffe2d8"), ((x - s * .008, .757, .048), (.017, .033, .017), 0, TRANG), ((x, .815, 0), (.030, .035, .030), 0, TRANG)], .0095, 4, .2, .02)


def tay(ten, vong, gau=None, da_tu=.86, nep=0):
    """vong: [(y, r)] từ vai xuống cổ tay áo; phần còn lại là da."""
    k = Khoi(ten)
    for i, s in ((0, -1), (1, 1)):
        x = s * VAI
        with k.theo(w_tay(i)):
            with k.o("ao"):
                k.tien(TRANG, vong[::-1], 14, tam=(x, 0), dau=False, nep=nep, so_nep=5)
                k.cau(TRANG, x - s * .008, 1.262, 0, vong[0][1] * .97, vong[0][1] * .82, vong[0][1] * 1.02)
                y, r = vong[-1][:2]
                k.vanh("#d9d9d9", x, y, 0, r - .006, .009, canh=14, ngang=5)
            with k.o("da"):
                k.tien(TRANG, [(.80, .031), (.88, .040), (1.0, .043), (1.08, .046), (1.16, .05)], 12, tam=(x, 0), dau=False)
        with k.theo(f"tay_{i}"):
            ban_tay(k, i, s)
    xong(k)


tay("tay-cut", [(1.265, .074), (1.22, .079), (1.12, .076), (1.055, .080)])
tay("tay-dai", [(1.265, .068), (1.2, .068), (1.08, .058), (1.0, .054), (.9, .049), (.835, .047)])
tay("tay-rong", [(1.265, .072), (1.2, .074), (1.06, .072), (.95, .080), (.87, .092), (.84, .097)], nep=.05)


# ===== CHÂN =====
def dep(k, i, s, c="#6b3f28", quai="#3b2a20"):
    x = s * .1
    with k.theo(f"chan_{i}"):
        with k.o("da"):
            k.nan([((x, .062, .0), (.046, .045, .055), 0, TRANG), ((x, .045, .07), (.050, .034, .075), 0, "#ffe2d8")], .011, 4, .18)
        k.tien(c, [(.0, .058, .118, 0, .038), (.022, .062, .124, 0, .038), (.028, .058, .119, 0, .038)], 18, tam=(x, 0))
        for q in (1, -1):
            k.ong(quai, [(x + q * .056, .03, .035), (x + q * .044, .075, .065), (x + q * .008, .083, .085)], .012, 5, det=.5)


def quan(ten, ong_, nep=0):
    k = Khoi(ten)
    with k.o("quan"):
        with k.theo(w_than):
            k.tien(TRANG, [(.70, .15, .115), (.78, .195, .14), (.88, .19, .14), (.96, .165, .13)], 22)
        for i, s in ((0, -1), (1, 1)):
            with k.theo(w_chan(i)):
                k.tien(TRANG, [(y, r, r * 1.03, 0, 0) for y, r in ong_], 16, tam=(s * .1, 0), dau=False, nep=nep, so_nep=6)
                k.vanh("#d5d5d5", s * .1, ong_[0][0], 0, ong_[0][1] - .008, .010, canh=16, ngang=5)
    for i, s in ((0, -1), (1, 1)):
        with k.theo(w_chan(i)), k.o("da"):
            k.tien(TRANG, [(.06, .040), (.14, .042), (.3, .052)], 10, tam=(s * .1, 0), dau=False)
        dep(k, i, s)
    xong(k)


quan("quan-gon", [(.10, .068), (.2, .070), (.34, .074), (.45, .078), (.52, .084), (.65, .096), (.80, .104)])
quan("quan-rong", [(.075, .125), (.2, .112), (.34, .102), (.45, .096), (.52, .096), (.65, .100), (.80, .106)], .06)
quan("quan-dui", [(.40, .098), (.45, .094), (.52, .094), (.65, .100), (.80, .106)])

for ten, thai in (("vay-dai", False), ("vay-thai", True)):
    k = Khoi(ten)
    with k.theo(w_vay):
        with k.o("quan"):
            g = [(.09, .25, .235), (.2, .235, .215), (.45, .22, .19), (.7, .212, .168), (.86, .193, .145), (.98, .165, .13)] if thai else [(.075, .335, .32), (.2, .302, .285), (.45, .25, .225), (.7, .215, .175), (.86, .19, .145), (.98, .165, .13)]
            k.tien(np.array([mau(TRANG) * f for f in (.95, 1, 1, 1, .95, .9)]), g, 36, dau=False, nep=.028 if thai else .075, so_nep=9)
        if thai:
            for y, c in ((.115, "#f2b632"), (.15, "#e8442e"), (.185, "#f6f1e2"), (.22, "#2f9e44")):
                q = np.linspace(0, TAU, 37)
                r = np.interp(y, [.09, .2], [.253, .238])
                k.ong(c, [(math.sin(a) * r, y, math.cos(a) * r * .94) for a in q], .011, 4)
    for i, s in ((0, -1), (1, 1)):
        with k.theo(w_chan(i)), k.o("da"):
            k.tien(TRANG, [(.06, .038), (.2, .045), (.45, .055)], 10, tam=(s * .1, 0), dau=False)
        dep(k, i, s, "#7a4426" if thai else "#8a2f2a", "#22181a" if thai else "#d9b23a")
    xong(k)


# ===== TÀ ÁO =====
def ta(ten, vong, cung, theo, nep=.03, so=8, canh=17, theu=()):
    k = Khoi(ten)
    with k.theo(w_ta(theo)):
        with k.o("ao"):
            k.tien(TRANG, vong, canh, dau=False, cung=cung, nep=nep, so_nep=so)
            for a in cung:  # viền tà
                P = [(math.sin(a) * v[1] * (1 + nep * (1 - i / (len(vong) - 1)) ** 1.5 * math.cos(a * so)), v[0], math.cos(a) * v[2] * (1 + nep * (1 - i / (len(vong) - 1)) ** 1.5 * math.cos(a * so))) for i, v in enumerate(vong)]
                k.ong("#d8d8d8", P, .008, 5)
        with k.o("phu"):
            for x, y, s in theu:
                r = np.interp(y, [v[0] for v in vong], [v[2] for v in vong])
                rx = np.interp(y, [v[0] for v in vong], [v[1] for v in vong])
                hoa_theu(k, x, y, r * math.sqrt(max(.1, 1 - (x / rx) ** 2)) + .012, s)
    xong(k, dam=.4)


PI = math.pi
dai = [(.17, .285, .262), (.35, .262, .238), (.55, .24, .208), (.75, .222, .178), (.88, .208, .16), (.97, .176, .142)]
ta("ta-dai-truoc", dai, (-1.18, 1.18), "truoc", .035, 7, theu=((-.1, .62, .034), (.07, .5, .04), (-.05, .38, .045), (.12, .3, .036), (-.14, .27, .036), (.02, .24, .028)))
ta("ta-dai-sau", dai, (PI - 1.18, PI + 1.18), "sau", .035, 7)
ngu = [(.34, .30, .27), (.5, .275, .24), (.7, .25, .205), (.86, .228, .175), (.95, .205, .158)]
ta("ta-ngu-truoc", ngu, (-1.42, 1.42), "truoc", .03, 6)
ta("ta-ngu-sau", ngu, (PI - 1.42, PI + 1.42), "sau", .03, 6)
tu = [(.23, .39, .37), (.4, .35, .322), (.6, .302, .265), (.8, .25, .205), (.95, .20, .158)]
k = Khoi("ta-tu-truoc")
with k.theo(w_ta("truoc")), k.o("ao"):
    for c in ((.42, 1.32), (-1.32, -.42)):
        k.tien(TRANG, tu, 9, dau=False, cung=c, nep=.05, so_nep=9)
        for a in c:
            k.ong("#d8d8d8", [(math.sin(a) * v[1] * (1 + .05 * (1 - i / 4) ** 1.5 * math.cos(a * 9)), v[0], math.cos(a) * v[2] * (1 + .05 * (1 - i / 4) ** 1.5 * math.cos(a * 9))) for i, v in enumerate(tu)], .008, 5)
xong(k, dam=.4)
ta("ta-tu-sau", tu, (PI - 1.62, PI + 1.62), "sau", .05, 9, 21)

# ===== PHỤ KIỆN =====
k = Khoi("phu-khan-ran")
with k.theo("nguc"):
    n, m = 28, 4
    R = lambda b: .118 + .040 * math.cos(b)
    for i in range(n):
        for j in range(8):
            V = [((R(b) + .012 * math.sin(a * 3)) * math.sin(a), 1.345 + .036 * math.sin(b) - .028 * math.cos(a), (R(b)) * math.cos(a) * .95 + .004) for a in (i * TAU / n, (i + 1) * TAU / n) for b in (j * TAU / 8, (j + 1) * TAU / 8)]
            k.them(V, [[0, 2, 3, 1]], "#23262c" if (i // 2 + j) % 2 else "#f4f1ea")
    for s, L in ((1, 9), (-1, 7)):
        for a in range(L):
            for b in range(3):
                V = [(s * (.055 + .012 * (a + q) * .3) + (b - 1.5 + p) * .034, 1.315 - (a + q) * .044, .165 + .008 * math.sin((a + q) * .9) - max(0, a - 3) * .004 + .006 * math.cos((b + p) * 2)) for q in (0, 1) for p in (0, 1)]
                k.them(V, [[1, 0, 2, 3]], "#23262c" if (a + b) % 2 else "#f4f1ea")
xong(k, dam=.4)
k = Khoi("phu-quai-thao")
with k.theo("tay_1"):
    with k.tai(VAI + .045, .60, .02, rz=-math.pi / 2 + .08):
        k.tien("#d9bd7a", [(-.03, .37), (-.028, .395), (.03, .40), (.036, .39), (.036, .36), (.012, .35), (.012, .13), (.04, .12), (.075, .11), (.08, .01)], 30)
        for r in (.18, .24, .30):
            k.vanh("#b98a45", 0, .014, 0, r, .007, canh=30, ngang=4)
        for i in range(12):
            a = i * TAU / 12
            k.ong("#c99a55", [(math.sin(a) * .13, .016, math.cos(a) * .13), (math.sin(a) * .35, .016, math.cos(a) * .35)], .005, 3)
    for s in (1, -1):
        k.ong("#f2b632", [(VAI + .07, .62, s * .33), (VAI + .10, .42, s * .30), (VAI + .10, .36, s * .27)], .012, 5)
        for i in range(6):
            a = i * TAU / 6
            k.ong("#f2b632", [(VAI + .10 + math.cos(a) * .01, .37, s * .27 + math.sin(a) * .01), (VAI + .10 + math.cos(a) * .025, .17, s * .27 + math.sin(a) * .025)], .009, 4)
xong(k, dam=.4)

# ===== ĐỒ CỦA TIỆM ÁO CÔ MAI =====
k = Khoi("mu-luoi-trai")
with k.theo("dau"), k.o("mu"):
    k.nan([((0, 1.785, -.03), (.325, .25, .32), 0, TRANG)], .02, 4, .2)
    k.hop("#d8d8d8", 0, 1.80, .36, .38, .026, .24, rx=.16, vat=.012)
    k.cau("#d8d8d8", 0, 2.03, -.03, .024, muc=1).vanh("#d8d8d8", 0, 1.768, -.02, .318, .012, canh=24, ngang=5)
xong(k, dam=.4)
k = Khoi("mu-phot")
with k.theo("dau"):
    with k.o("mu"):
        k.tien(TRANG, [(1.79, .46, .44, 0, -.02), (1.805, .46, .44, 0, -.02), (1.815, .315, .31, 0, -.01), (1.93, .3, .29, 0, -.015), (2.06, .25, .22, 0, -.02), (2.075, .19, .16, 0, -.02), (2.03, .06, .05, 0, -.02)], 24)
    k.tien("#241c1a", [(1.812, .322, .317, 0, -.01), (1.875, .312, .305, 0, -.012)], 24, dau=False)
xong(k, dam=.4)
k = Khoi("mu-len")
with k.theo("dau"), k.o("mu"):
    k.tien(TRANG, [(1.79, .31, .305, 0, -.02), (1.9, .305, .3, 0, -.025), (2.0, .25, .245, 0, -.035), (2.09, .12, .12, 0, -.05), (2.11, 0, 0, 0, -.05)], 24, nep=.03, so_nep=16)
    k.vanh("#dcdcdc", 0, 1.79, -.018, .31, .042, canh=24, ngang=8)
    k.cau(TRANG, 0, 2.16, -.05, .078, muc=2)
xong(k, dam=.4)
k = Khoi("mu-tai-tho")
with k.theo("dau"), k.o("mu"):
    k.ong("#e6e6e6", [(math.sin(a) * .275, 1.70 + math.cos(a) * .255, -.02) for a in np.linspace(-1.5, 1.5, 13)], .02, 6)
    for s in (1, -1):
        k.cau(TRANG, s * .13, 2.12, -.03, .062, .21, .035, 3, xoay_=(-.12, 0, -s * .2))
with k.theo("dau"):
    for s in (1, -1):
        k.cau("#ffb3c4", s * .132, 2.11, -.004, .036, .16, .02, 2, xoay_=(-.12, 0, -s * .2))
xong(k, dam=.3)
k = Khoi("mu-an-ten")  # hai cọng râu bắt sóng của Tí Sao
with k.theo("dau"):
    for s in (1, -1):
        k.ong("#6fbf8f", [(s * .1, 2.0, 0), (s * .15, 2.2, -.03), (s * .24, 2.36, .02)], [.024, .02, .016], 6)
        k.cau("#ffd23f", s * .25, 2.41, .03, .07, .07, .07, 2)
xong(k, dam=.2)
k = Khoi("mu-vuong-mien")
with k.theo("dau"):
    k.tien("#ffc933", [(1.86, .2, .19, 0, -.02), (1.93, .212, .2, 0, -.02)], 20, dau=False).tien("#d99a1a", [(1.93, .2, .188, 0, -.02), (1.86, .188, .178, 0, -.02)], 20, dau=False)
    for i in range(8):
        a = i * TAU / 8
        k.tien("#ffc933", [(1.92, .05, .02, math.sin(a) * .2, math.cos(a) * .19 - .02), (2.05, .004, .004, math.sin(a) * .225, math.cos(a) * .215 - .02)], 6)
        k.cau(("#ff4f6a", "#4fd0ff")[i % 2], math.sin(a) * .226, 2.055, math.cos(a) * .216 - .02, .02, muc=1)
        k.cau(("#4fd08a", "#ff4f6a")[i % 2], math.sin(a) * .21, 1.895, math.cos(a) * .2 - .02, .018, muc=1)
xong(k, dam=.2)
k = Khoi("mu-hoa")
with k.theo("dau"):
    q = np.linspace(0, TAU, 25)
    k.ong("#4f8f3a", [(math.sin(a) * .272, 1.815 + .02 * math.cos(a), math.cos(a) * .262 - .025) for a in q], .018, 5)
    for i in range(11):
        a = i * TAU / 11
        x, y, z, c = math.sin(a) * .285, 1.825 + .02 * math.cos(a), math.cos(a) * .275 - .025, ("#ff8fb0", "#ffffff", "#ffd23f", "#ff6f61")[i % 4]
        for j in range(5):
            b = j * TAU / 5
            k.cau(c, x + math.cos(b) * .032 * math.cos(a), y + math.sin(b) * .032, z - math.cos(b) * .032 * math.sin(a), .024, muc=1)
        k.cau("#f2b632", x + math.sin(a) * .018, y, z + math.cos(a) * .018, .017, muc=1)
xong(k, dam=.2)
k = Khoi("mu-tai-nghe")
with k.theo("dau"):
    k.ong("#22252b", [(math.sin(a) * .3, 1.66 + math.cos(a) * .325, -.02) for a in np.linspace(-1.5, 1.5, 15)], .02, 6)
    with k.o("mu"):
        for s in (1, -1):
            k.cau(TRANG, s * .29, 1.65, -.015, .05, .095, .09, 3).cau("#c9c9c9", s * .335, 1.65, -.015, .012, .055, .052, 2)
xong(k, dam=.3)
k = Khoi("mu-dau-bep")
with k.theo("dau"), k.o("mu"):
    k.tien(TRANG, [(1.79, .305, .3, 0, -.015), (1.97, .3, .295, 0, -.015)], 24, dau=False)
    k.nan([((math.sin(a) * .17, 2.06, math.cos(a) * .17 - .02), (.19, .13, .19), 0, TRANG) for a in np.linspace(0, TAU, 7)[:-1]] + [((0, 2.1, -.02), (.18, .14, .18), 0, TRANG)], .025, 3, .25)
xong(k, dam=.4)

for ten in ("ram", "tron", "sao"):
    k = Khoi(f"phu-kinh-{ten}")
    with k.theo("dau"):
        gong = {"ram": "#17181d", "tron": "#8a5a1e", "sao": "#ff4fa0"}[ten]
        for s in (1, -1):
            x, z = s * .094, .252
            if ten == "ram":
                k.hop("#1d2330", x, 1.62, z, .14, .098, .016, ry=s * .22, vat=.02).hop("#4f6f9f", x - .02, 1.638, z + .009, .06, .02, .004, ry=s * .22, rz=.4, vat=.002)
                k.hop(gong, x, 1.668, z + .002, .155, .018, .022, ry=s * .22, vat=.005)
            elif ten == "tron":
                k.vanh(gong, x, 1.62, z, .068, .009, rx=TAU / 4, rz=-s * .22, canh=20, ngang=5)
            else:
                P = [(math.sin(i * TAU / 10) * (.088 if i % 2 == 0 else .044), math.cos(i * TAU / 10) * (.088 if i % 2 == 0 else .044)) for i in range(10)]
                V = [(x + p * math.cos(s * .22), 1.62 + q, z - p * math.sin(s * .22) + d) for d in (.012, -.004) for p, q in P] + [(x, 1.62, z + .014)]
                k.them(V, [[20, (i + 1) % 10, i] for i in range(10)] + [[i, (i + 1) % 10, 10 + (i + 1) % 10, 10 + i] for i in range(10)], gong)
            k.ong(gong, [(s * .16, 1.655, .235), (s * .255, 1.65, .12), (s * .27, 1.64, -.03)], .008, 5)
        k.ong(gong, [(-.03, 1.635, .26), (0, 1.645, .266), (.03, 1.635, .26)], .008, 5)
    k.xong(dam=0)

k = Khoi("phu-ba-lo")
with k.theo("nguc"):
    with k.o("lung"):
        k.hop(TRANG, 0, 1.11, -.235, .3, .38, .17, vat=.05).hop("#dcdcdc", 0, 1.04, -.335, .22, .17, .06, vat=.025).cau("#efefef", 0, 1.29, -.235, .14, .05, .08, 2)
        for s in (1, -1):
            k.ong("#d0d0d0", [(s * .11, 1.28, -.16), (s * .125, 1.345, -.02), (s * .125, 1.22, .15), (s * .15, 1.03, .1), (s * .13, .96, -.13)], .02, 6, det=.6)
    k.cau("#ffd23f", 0, 1.1, -.372, .016, muc=1)
xong(k, dam=.4)
k = Khoi("phu-canh-buom")
with k.theo("nguc"):
    for s in (1, -1):
        with k.o("lung"):
            for (hx, hy), dai, rong in (((.8, .62), .68, .34), ((.78, -.42), .5, .27)):
                k.la(TRANG, (s * .05, 1.17, -.17), (s * hx, hy, -.28), dai, rong, "#e9d9ff", .04, len_=(0, 0, 1), dot=6)
        for (hx, hy), dai in (((.8, .62), .68), ((.78, -.42), .5)):
            d = math.hypot(hx, hy, .28)
            for t, r in ((.55, .045), (.75, .035)):
                k.cau("#fff6c9", s * (.05 + hx / d * dai * t), 1.17 + hy / d * dai * t, -.17 - .28 / d * dai * t, r, r, .02, 2)
        k.ong("#3a2a20", [(s * .02, 1.27, -.17), (s * .02, 1.05, -.18)], .02, 5)
xong(k, dam=.1)
k = Khoi("phu-ao-choang")


def w_choang(V):
    y = V[:, 1]
    a, b = chuyen(y, 1.12, 1.3), chuyen(y, .55, .8)
    return {"nguc": a, "ta_sau": (1 - a) * b, "ta_sau2": (1 - a) * (1 - b)}


with k.theo(w_choang), k.o("lung"):
    U, H = np.linspace(-1, 1, 15), np.linspace(0, 1, 10)
    V, F = [], []
    for m in (0, 1):
        for h in H:
            for u in U:
                r = .19 + .17 * h
                V.append((math.sin(u * 1.35) * r, 1.34 - h * .95, -math.cos(u * 1.35) * (r * .75) - .02 - .07 * h - m * .012 + .012 * math.sin(u * 14) * h))
    n = len(U)
    for m in (0, 1):
        for j in range(len(H) - 1):
            for i in range(n - 1):
                a = m * n * len(H) + j * n + i
                f = [a, a + 1, a + n + 1, a + n]
                F.append(f if m == 1 else f[::-1])
    k.them(V, F, "#f2f2f2")
    k.vanh("#d8d8d8", 0, 1.35, 0, .12, .022, canh=18, ngang=6)
with k.theo("nguc"):
    k.cau("#ffc933", 0, 1.33, .12, .028, .028, .014, 2)
xong(k, dam=.3)
k = Khoi("phu-dan")  # đàn ghi ta đeo chéo sau lưng
with k.theo("nguc"):
    with k.tai(0, 1.08, -.23, rz=.6):
        with k.o("lung"):
            k.cau(TRANG, 0, -.16, 0, .17, .16, .05, 3).cau(TRANG, 0, .06, 0, .13, .13, .045, 3)
        k.cau("#2b1c14", 0, -.03, -.045, .05, .05, .012, 2).hop("#5a3a24", 0, .36, -.03, .045, .5, .03, vat=.008).hop("#2b1c14", 0, .64, -.03, .075, .12, .03, vat=.01)
        for x in (-.012, 0, .012):
            k.ong("#e8e8e8", [(x, -.2, -.062), (x, .6, -.052)], .002, 3)
    k.ong("#3a2a20", [(-.17, 1.3, -.14), (-.1, 1.345, .03), (.06, 1.16, .165), (.2, .98, .08), (.2, .96, -.12)], .015, 5)
xong(k, dam=.3)

# ===== TÓC MỚI =====
k = Khoi("toc-dung")
with k.theo("dau"), k.o("toc"):
    mu_toc(k)
    for i in range(19):
        a, r = i * 2.4, math.sqrt(i / 19) * .2
        x, z = math.sin(a) * r, math.cos(a) * r - .02
        chom(k, (x, 1.86, z), (x * 1.75, 2.12 - r * .5, z * 1.7 + .02), (x * 1.2, 2.0, z * 1.2), (.75, .7, .45, .04), 5)
    for s in (1, -1):
        chom(k, (s * .22, 1.78, .06), (s * .247, 1.60, .055), (s * .272, 1.70, .07), (.6, .8, .6, .1))
xong(k)
k = Khoi("toc-xoan")
with k.theo("dau"), k.o("toc"):
    mu_toc(k)
    for i in range(62):
        y = 1 - i / 61 * 1.35
        r, a = math.sqrt(max(0, 1 - y * y)), i * 2.39996
        x, z = math.sin(a) * r, math.cos(a) * r
        if y < .32 and z > .25:
            continue
        k.cau("#ffffff" if i % 3 else "#d8c8c0", x * .27, 1.73 + y * .24, z * .26 - .035, .075, muc=2)
xong(k)
k = Khoi("toc-duoi-ngua")
with k.theo("dau"), k.o("toc"):
    nu(k)
with k.theo(w_toc), k.o("toc"):
    for i in range(6):
        x = (i - 2.5) * .022
        chom(k, (x, 1.8, -.25), (x * 2.6, 1.22 + .03 * (i % 3), -.36), (x * 2, 1.72, -.52), (.5, 1.1, .9, .06), 9)
with k.theo("dau"):
    k.vanh("#ff5f7f", 0, 1.795, -.275, .05, .022, rx=1.1, canh=14, ngang=6)
xong(k)
k = Khoi("toc-mohican")
with k.theo("dau"), k.o("toc"):
    k.nan([((0, 1.70, -.035), (.255, .222, .237), 0, "#a89890")], .018, 5, .15)
    for i in range(9):
        a = -1.0 + i * .33
        y, z = 1.7 + math.cos(a) * .22, -math.sin(a) * .24 - .035
        chom(k, (0, y, z), (0, y + math.cos(a) * .25, z - math.sin(a) * .22 - .03), (0, y + math.cos(a) * .12, z - math.sin(a) * .1), (1.1, 1.05, .7, .05), 5, det=.45)
xong(k)

# ===== ÁO MỚI =====
k = Khoi("ao-hoodie")
with k.theo(w_than):
    with k.o("ao"):
        than(k, .195, (.222, .168), .76)
        k.vanh("#d8d8d8", 0, .785, 0, .205, .022, canh=24, ngang=6)
        k.hop("#e2e2e2", 0, .93, z_than(.93) + .028, .23, .13, .03, vat=.02)
        k.nan([((0, 1.36, -.10), (.165, .09, .1), 0, TRANG), ((.11, 1.36, -.01), (.05, .055, .1), 0, TRANG), ((-.11, 1.36, -.01), (.05, .055, .1), 0, TRANG)], .018, 4, .3)
    with k.o("phu"):
        for s in (1, -1):
            k.ong(TRANG, [(s * .04, 1.33, .12), (s * .045, 1.24, z_than(1.24) + .02), (s * .042, 1.14, z_than(1.14) + .02)], .008, 5)
        S5 = [(math.sin(i * TAU / 10) * (.055 if i % 2 == 0 else .024), math.cos(i * TAU / 10) * (.055 if i % 2 == 0 else .024)) for i in range(10)]
        z = z_than(1.08) + .02
        k.them([(p, 1.075 + q, z) for p, q in S5] + [(0, 1.075, z + .008)], [[10, (i + 1) % 10, i] for i in range(10)], TRANG)
xong(k)
k = Khoi("ao-vest")
with k.theo(w_than):
    k.la("#ffffff", (0, 1.36, .1), (0, -1, .1), .36, .15, "#ffffff", 0, len_=(0, 0, 1), dot=4)
    with k.o("ao"):
        than(k, .18, (.216, .16), .74)
        for s in (1, -1):
            k.la("#e2e2e2", (s * .075, 1.36, .085), (-s * .2, -1, .17), .36, .09, "#cfcfcf", 0, len_=(-s * .2, 0, 1), dot=4)
            k.hop("#d2d2d2", s * .12, .9, z_than(.9, .12) + .008, .1, .02, .014, vat=.005, ry=s * .35)
    k.tien("#f8f6f0", [(1.36, .092, .085), (1.4, .084, .078)], 16, dau=False)
    with k.o("phu"):
        k.la(TRANG, (0, 1.345, .118), (0, -1, .16), .24, .06, "#dddddd", 0, len_=(0, 0, 1), dot=4).cau(TRANG, 0, 1.352, .105, .026, .022, .018, 1)
    for y in (1.0, .92):
        nut(k, "#22201f", 0, y, .014)
xong(k)

# ===== BỘ XƯƠNG =====
arm = bpy.data.armatures.new("Xuong")
rig = bpy.data.objects.new("Bo-xuong", arm)
bpy.context.scene.collection.objects.link(rig)
bpy.context.view_layer.objects.active = rig
rig.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")
for ten, ((x, y, z), cha) in XUONG.items():
    e = arm.edit_bones.new(ten)
    e.head, e.tail = (x, -z, y), (x, -z, y + .08)
    if cha:
        e.parent = arm.edit_bones[cha]
bpy.ops.object.mode_set(mode="OBJECT")
for o in [o for o in bpy.context.scene.objects if o.type == "MESH"]:
    o.parent = rig
    o.modifiers.new("Xuong", "ARMATURE").object = rig
xuat("nhan-vat")
