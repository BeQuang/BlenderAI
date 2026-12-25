"""Các vùng quê: bản mây, đồi chè, rừng tháp, miền Tây, bãi biển, vịnh, sân bay; cây ít mặt để trồng nhiều. Xuất vung-mien.glb."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nhe import *
import cay_that
from cay_that import *

don_canh()
mac_dinh(nau="go", be="voi", trang="voi", xam="be-tong", do="dat-nung", vang="tranh", xanh_la="la-xanh")
GO, GO_SAM, TRANH, TRANH2 = "#8b5e38", "#5a3620", "#b8964f", "#8f7238"
TR = "#f7f2e6"


def mai_tranh(k, x, y, z, w, d, h, noc=.5, nho=.7, dai=4):
    """Mái lá bốn dốc, xoè nhiều tầng."""
    with k.tai(x, y, z):
        for t in range(dai):
            a, b = t / dai, (t + 1) / dai
            r = [(( w / 2 + nho) * (1 - u) + w / 2 * noc * u, (d / 2 + nho) * (1 - u) + .06 * u, -.25 + (h + .25) * u ** .9) for u in (a, min(1, b + .04))]
            V = []
            for (X, Z, Y), q in zip(r, (.0, .0)):
                V += [(-X, Y, Z), (X, Y, Z), (X, Y, -Z), (-X, Y, -Z)]
            C = np.array([mau(TRANH2) * .75] * 4 + [mau(TRANH)] * 4)
            k.them(V, [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], C, lech=.06)
        k.ong("#7d6635", [(-w / 2 * noc - .1, h, 0), (w / 2 * noc + .1, h, 0)], .16, 6)


def cau_thang(k, x, z, h, w=1.4, n=5, c=GO):
    for i in range(n):
        hop_nhe(k, c, x, h * (i + .5) / n, z + (n - i) * .28, w, .1, .3, day=True)


# ===== BẢN MÂY =====
k = Khoi("nha-trinh-tuong")  # nhà tường đất mái rêu
hop_nhe(k, "#8f8672", 0, .25, 0, 9.6, .5, 7.6)
hop_nhe(k, "#d9a55f", 0, 2, 0, 8.6, 3.2, 6.4, tren=(.97, .97))
hop_nhe(k, "#5a3a26", 0, 1.5, 3.24, 1.3, 2.2, .1)
for x in (-2.6, 2.6):
    hop_nhe(k, "#5a3a26", x, 2, 3.2, 1.1, .9, .1)
    o_kinh(k, x, 2, 3.27, .8, .6, sang=1)
mai_tranh(k, 0, 3.6, 0, 8.6, 6.4, 2.9, .45, .9)
for i in range(7):  # ngô treo hiên
    k.cau("#f0b52e", -3.4 + i * 1.1, 2.95, 3.7, .1, .3, .1, 1)
nhe_xong(k)

k = Khoi("nha-san-nhe")
for x in (-3.5, 0, 3.5):
    for z in (-2.6, 2.6):
        k.tru(GO_SAM, x, 1, z, .16, .2, 2.1, 6)
hop_nhe(k, "#9a6a40", 0, 2.05, 0, 8.4, .2, 6.6, day=True)
with k.o("tuong"):
    hop_nhe(k, "#ffffff", 0, 3.3, -.6, 7.4, 2.4, 4.8)
hop_nhe(k, GO_SAM, 0, 3, 1.84, 1.2, 2, .06)
for x in (-2.3, 2.3):
    o_kinh(k, x, 3.4, 1.84, 1.1, 1, sang=1)
hop_nhe(k, GO, 0, 2.75, 3.2, 8.4, .1, .1, day=True)
for i in range(13):
    hop_nhe(k, GO, -4.1 + i * .68, 2.45, 3.2, .07, .7, .07)
cau_thang(k, 2.6, 3.1, 2.1)
mai_tranh(k, 0, 4.5, 0, 8.4, 6.6, 3, .5, .8)
nhe_xong(k)

k = Khoi("nha-rong")  # nhà rông cao vút
for x in (-4, -1.4, 1.4, 4):
    for z in (-2.6, 2.6):
        k.tru(GO_SAM, x, 1.2, z, .2, .24, 2.5, 6)
hop_nhe(k, "#9a6a40", 0, 2.5, 0, 10.6, .24, 7, day=True)
hop_nhe(k, "#a8713d", 0, 3.7, 0, 9.4, 2.2, 5.4)
hop_nhe(k, "#4a2a1c", 0, 3.6, 2.74, 1.5, 2, .06)
for i in range(10):
    hop_nhe(k, ("#c9543a", "#f4e3b8", "#22252b")[i % 3], -4.3 + i * .95, 4.6, 2.74, .5, .24, .05, day=True)
for t in range(8):
    a, b = t / 8, (t + 1.1) / 8
    f = lambda u: (5.8 * (1 - u) + 5.2 * u - 1.6 * math.sin(u * 3.1), 3.9 * (1 - u) ** .8 + .1, 4.6 + 9.4 * u)
    V = [v for u in (a, min(1, b)) for (X, Z, Y) in (f(u),) for v in ((-X, Y, Z), (X, Y, Z), (X, Y, -Z), (-X, Y, -Z))]
    k.them(V, [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], np.array([mau(TRANH2) * .8] * 4 + [mau(TRANH)] * 4))
for i in range(15):
    hop_nhe(k, ("#c9543a", "#22252b")[i % 2], -4.9 + i * .7, 14.4, 0, .16, .9, .08)
cau_thang(k, 0, 3.4, 2.5, 1.8, 6)
nhe_xong(k, ao=1.8)

k = Khoi("coi-nuoc")  # cọn nước, phần quay
for s in (-.35, .35):
    k.vanh(GO, 0, 0, s, 2.6, .06, rx=math.pi / 2, canh=20, ngang=4)
    for i in range(10):
        a = i * TAU / 10
        k.ong(GO, [(0, 0, s), (math.cos(a) * 2.6, math.sin(a) * 2.6, s)], .035, 4)
for i in range(20):
    a = i * TAU / 20
    hop_nhe(k, "#c9a05a", math.cos(a) * 2.65, math.sin(a) * 2.65, 0, .1, .5, .9, rz=a, day=True)
nhe_xong(k, tia=6)

k = Khoi("cot-co")  # cột cờ đỉnh núi
k.tien("#b9b1a2", [(0, 6), (1, 5.8), (1, 5), (2, 4.8), (2, 4), (3, 3.8)], 8)
k.tien("#d9cfba", [(3, 2.6), (12, 2), (12.2, 2.6), (13, 2.6)], 8)
for i in range(8):
    a = (i + .5) * TAU / 8
    k.vanh("#a8713d", math.sin(a) * 2.4, 5, math.cos(a) * 2.4, .7, .1, rx=math.pi / 2, ry=a, canh=12, ngang=4)
k.ong("#e9eef0", [(0, 13, 0), (0, 25, 0)], .12, 6)
nhe_xong(k)
k = Khoi("co-to")
n = 10
V = [(i / n * 7.5, s * 2.5, 0) for i in range(n + 1) for s in (-1, 1)]
k.them(V, [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(n)], "#da251d")
for f in (.03, -.03):
    k.them([(3.75 + math.sin(a) * r, math.cos(a) * r, f) for a, r in [(i * TAU / 10, (1.5, .62)[i % 2]) for i in range(10)]], [list(range(10))[::-1] if f > 0 else list(range(10))], "#ffde2e")
k.xong(dam=0)

k = Khoi("cap-treo")  # cabin
hop_nhe(k, "#ffffff", 0, -2.9, 0, 2.2, .7, 1.7, day=True)
with k.o("mau"):
    hop_nhe(k, "#ffffff", 0, -2.45, 0, 2.3, .3, 1.8, day=True)
    hop_nhe(k, "#ffffff", 0, -1.0, 0, 2.3, .2, 1.8, day=True)
for x in (-1.05, 1.05):
    for z in (-.8, .8):
        hop_nhe(k, "#e9eef0", x, -1.7, z, .1, 1.4, .1)
k.ong("#4b5862", [(0, -.9, 0), (.3, -.4, 0), (0, 0, 0)], .06, 5)
nhe_xong(k, tia=6)
k = Khoi("tru-cap")
k.tien("#8f9aa3", [(0, .8), (14, .4)], 6)
hop_nhe(k, "#5b6770", 0, 14, 0, 5, .4, .8, day=True)
nhe_xong(k, tia=6)
k = Khoi("ga-cap")
hop_nhe(k, "#b9b1a2", 0, .4, 0, 13, .8, 10)
for x in (-5.6, 5.6):
    for z in (-4, 4):
        k.tru("#9c2519", x, 3, z, .25, .3, 5, 8)
hop_nhe(k, "#d9a55f", 0, 2.6, -3.9, 11, 3.8, .4)
k.vanh("#5b6770", 0, 4.4, 0, 1.6, .2, canh=20)
mai_ngoi(k, 14.4, 11.4, 2.4, 8, 5.4, up=.9, cot=.8, hang=3, c1="#3f7f6a", o="goc", dau_dao=.7)
nhe_xong(k)

# ===== CHÙA NÚI =====
k = Khoi("thap-chua")  # bảo tháp 7 tầng
for i in range(7):
    r, y = 4 - i * .42, i * 3.1
    k.tien("#e3bf92", [(y, r), (y + 2.5, r * .97)], 8, dau=False)
    for j in range(8):
        a = (j + .5) * TAU / 8
        if j % 2 == 0:
            with k.o("den"):
                tam(k, "#7a2a1c", math.sin(a) * r * .93, y + 1.2, math.cos(a) * r * .93, r * .34, 1.5, ry=a)
    k.tien("#a8412a", [(y + 2.4, r + .2), (y + 2.45, r + .9), (y + 3.1, r * .9)], 8, dau=False)
    for j in range(8):
        a = j * TAU / 8
        k.ong("#d9c39a", [(math.sin(a) * (r + .6), y + 2.55, math.cos(a) * (r + .6)), (math.sin(a) * (r + 1.3), y + 2.9, math.cos(a) * (r + 1.3))], [.09, .03], 4)
k.tien("#e0ae2c", [(21.7, 1.2), (22.6, .8), (23, .4), (24.5, .2), (25.5, .02)], 10)
nhe_xong(k)
k = Khoi("chua")
hop_nhe(k, "#b9b1a2", 0, .5, 0, 18, 1, 13)
for i in range(4):
    hop_nhe(k, "#b9b1a2", 0, .125 + i * .25, 7.8 - i * .4, 6, .25, .5)
hop_nhe(k, "#9a3a28", 0, 2.9, -1, 14, 3.8, 8)
for x in (-6, -2.2, 2.2, 6):
    k.tien("#7a2018", [(1, .28), (4.9, .24)], 8, tam=(x, 5))
for x in (-4.4, 0, 4.4):
    hop_nhe(k, "#5a2e16", x, 2.6, 3.06, 3, 3, .1)
    o_kinh(k, x, 2.8, 3.13, 2.2, 2, sang=1)
mai_ngoi(k, 19.5, 14.5, 2.4, 13, 5, up=1.2, cot=.8, hang=4, c1="#a8492e", o="goc", dau_dao=1, bo="#d9c39a")
hop_nhe(k, "#9a3a28", 0, 7.5, 0, 10, 1.2, 5)
mai_ngoi(k, 13, 8, 2.2, 8, 8, up=1, cot=.8, hang=3, c1="#a8492e", o="goc", dau_dao=.9, bo="#d9c39a")
nhe_xong(k, ao=1.8)
k = Khoi("tuong-phat")
k.tien("#c9b8a0", [(0, 5.5), (1.2, 5.2), (1.3, 4.4), (2, 4.2)], 16)
for i in range(16):
    a = i * TAU / 16
    k.la("#f0c9c4", (math.sin(a) * 3.6, 2, math.cos(a) * 3.6), (math.sin(a), 1.2, math.cos(a)), 1.7, 1.5, "#ffffff", .2, len_=(math.sin(a), 0, math.cos(a)))
W_ = "#f4f1ea"
k.nan([((0, 3.4, .5), (3.4, 1.0, 2.4), 0, W_), ((0, 5.6, 0), (1.9, 2.4, 1.5), 0, W_), ((-1.7, 5, .5), (.6, 1.7, .8), .2, W_), ((1.7, 5, .5), (.6, 1.7, .8), -.2, W_), ((0, 4.3, 1.7), (1, .4, .6), 0, W_), ((0, 8.6, .1), (1.05, 1.3, 1.1), 0, W_), ((0, 9.9, 0), (.45, .5, .45), 0, W_)], .16, 6, .4)
nhe_xong(k, ao=2)

# ===== ĐỒI CHÈ =====
def hang_cay(k, L, cao, day, loai, n, co_, sac, tron_=.5, go=.05, m=13, muc_xa=1.0, buoc=0):
    """Hàng cây cắt tỉa: lõi tối gợn sóng, ngoài phủ thẻ lá; bản xa chỉ còn lõi. buoc: khoảng cách giữa các gốc, tán nhô lên theo từng gốc."""
    g = cay_that.g
    t, a = np.linspace(-L / 2, L / 2, m), np.linspace(-.16, math.pi + .16, 8)
    f = lambda x, b: np.stack([x, cao * (.24 + .72 * np.sign(np.sin(b)) * np.abs(np.sin(b)) ** tron_), day * np.sign(np.cos(b)) * np.abs(np.cos(b)) ** tron_], -1) * (np.stack([1 + 0 * x, 1 + (.16 * np.cos(x * TAU / buoc) - .1 if buoc else 0 * x), 1 + (.16 * np.cos(x * TAU / buoc) - .1 if buoc else 0 * x)], -1))
    X, B = np.meshgrid(t, a, indexing="ij")
    V = f(X, B) + g.normal(0, go, (*X.shape, 3)) * (0, 1, 1)
    F = [[i * 8 + j, i * 8 + 8 + j, i * 8 + 9 + j, i * 8 + j + 1] for i in range(m - 1) for j in range(7)]
    F += [list(range(8)), list(range(8 * m - 8, 8 * m))[::-1]]
    tb = mau(loai[2])
    C = tron(tb * .35, tb * 1.1, np.clip(V[..., 1] / cao, 0, 1).ravel() ** 1.5) * g.uniform(.8, 1.2, (8 * m, 1))
    with k.chat("phang"):
        with k.chi("gan"):
            k.them(V.reshape(-1, 3) * (1, .88, .85), F, C * .55)
        with k.chi("xa"):
            k.them(V.reshape(-1, 3) * (1, 1.02, 1.05), F, C * 1.2)
    x, b = g.uniform(-L / 2 + co_ * .2, L / 2 - co_ * .2, n), g.uniform(-.1, math.pi + .1, n)
    P = f(x, b)
    N = P - np.stack([x, 0 * x + cao * .35, 0 * x], 1)
    the(k, P, dv(N) + g.normal(0, .35, (n, 3)) + UP * .2, co_ * g.uniform(.8, 1.2, n), loai, nhuom(sac, n) * (1.35 * (.55 + .5 * np.clip(P[:, 1:2] / cao, 0, 1)) * g.uniform(.85, 1.12, (n, 1))), np.stack([x, 0 * x, 0 * x], 1))
    return f


k = bat_dau("luong-che")  # một luống chè dài 6 m, mặt trên hái phẳng, búp non sáng màu
hang_cay(k, 6, .74, .42, NHO, 260, .34, ("#c8d8a4", "#fbffcc"), .45)
for x in np.arange(-2.7, 2.8, .6):
    ong(k, "#6a5442", [(x, -.04, 0), (x + .04, .4, .03)], [.035, .02], 5, 2, xa=False)
xong(k, ao=.35, xa=260)
rng.uniform(size=108)  # giữ nguyên dãy ngẫu nhiên của các mẫu sau
k = Khoi("coi-xay")  # cối xay gió, thân
k.tien("#f4ecd8", [(0, 2.6), (.4, 2.6), (.5, 2.3), (8, 1.6)], 10)
k.tien("#a8412a", [(8, 1.9), (8.3, 1.9), (10, .1)], 10)
hop_nhe(k, "#7a4a2a", 0, 1.3, 2.3, 1.2, 2.4, .3)
for y in (4, 6.2):
    o_kinh(k, 0, y, 2.15 - y * .02, .8, 1, sang=1)
nhe_xong(k)
k = Khoi("coi-canh")
for i in range(4):
    with k.tai(0, 0, 0, rz=i * math.pi / 2):
        hop_nhe(k, GO_SAM, 0, 2.8, 0, .16, 5.6, .12)
        hop_nhe(k, "#fff6e6", .55, 3.4, 0, 1, 4, .05, day=True)
k.cau(GO_SAM, 0, 0, .1, .4, .4, .3, 1)
k.xong(dam=0)

# ===== RỪNG THÁP CỔ =====
def thap_cham(k, w, h, tang, do=1.0):
    G, G2 = "#a85a3a", "#8f4a30"
    y = 0
    hop_nhe(k, G2, 0, .5, 0, w * 1.25, 1, w * 1.25)
    y, r, cao = 1, w, h * .5
    for t in range(tang):
        hop_nhe(k, G, 0, y + cao / 2, 0, r, cao, r, tren=(.97, .97))
        for m in range(4):
            with k.tai(0, 0, 0, ry=m * math.pi / 2):
                for u in (-.36, -.18, .18, .36):
                    hop_nhe(k, G2, u * r, y + cao / 2, r / 2 + .02, r * .07, cao, .24)
                hop_nhe(k, "#5a2e20" if m == 0 and t == 0 else G2, 0, y + cao * .4, r / 2 + .1, r * .26, cao * .72, .3)
                k.tien(G, [(y + cao * .74, r * .2, .3), (y + cao * .95, r * .08, .3), (y + cao * 1.08, .02, .2)], 8, tam=(0, r / 2 + .1))
        hop_nhe(k, G2, 0, y + cao + .15, 0, r * 1.12, .3, r * 1.12)
        for sx in (1, -1):
            for sz in (1, -1):
                k.tien(G, [(y + cao + .3, r * .09), (y + cao + r * .22, r * .06), (y + cao + r * .36, .01)], 6, tam=(sx * r * .46, sz * r * .46))
        y += cao + .3
        r *= .74
        cao *= .62
    k.tien("#c98a5c", [(y, r * .5), (y + r * .5, r * .42), (y + r * 1.1, .02)], 8)
    for i in range(16):  # cỏ mọc trên tháp
        a = rng.uniform(0, TAU)
        k.la("#4f9a3c", (math.cos(a) * w * .5, rng.uniform(1, h), math.sin(a) * w * .5), (math.cos(a), .8, math.sin(a)), .8, .3, "#8fce52", .4, dot=2)


for ten, w, h, t in (("thap-cham-1", 7, 13, 4), ("thap-cham-2", 4.6, 8, 3)):
    k = Khoi(ten)
    thap_cham(k, w, h, t)
    nhe_xong(k)
k = Khoi("tuong-do")  # tường gạch đổ
for i in range(9):
    h = (2.4, 2.9, 2.6, 1.8, 1.2, 1.5, .8, .5, .3)[i]
    hop_nhe(k, "#a0573a", -3.6 + i * .9, h / 2, 0, .9, h, .9, lech=.12)
for i in range(7):
    hop_nhe(k, "#8f4a30", rng.uniform(-3, 4), .18, rng.uniform(.8, 2), .6, .36, .4, ry=rng.uniform(0, 3), lech=.12)
nhe_xong(k, tia=8)
k = Khoi("tuong-da")  # tượng voi đá canh lối
D = "#9a9484"
hop_nhe(k, "#857f70", 0, .3, 0, 2, .6, 2.8)
k.nan([((0, 1.6, -.2), (.7, .7, 1.05), 0, D), ((0, 2.0, 1), (.5, .55, .5), 0, D), ((.45, 1.9, .9), (.1, .45, .35), 0, D), ((-.45, 1.9, .9), (.1, .45, .35), 0, D)] + [((x, .95, z), (.24, .5, .24), 0, D) for x in (-.4, .4) for z in (-.8, .5)], .09, 4, .5)
k.ong(D, [(0, 1.9, 1.4), (0, 1.4, 1.7), (0, .9, 1.7), (0, .8, 1.95)], [.2, .16, .12, .08], 7)
nhe_xong(k, tia=8)
k = Khoi("cua-hang")  # cửa hang đá
for i in range(11):
    a = math.pi * i / 10
    k.cau("#8f8a80", -math.cos(a) * 3.6, math.sin(a) * 4.0, rng.uniform(-.4, .4), rng.uniform(1.2, 1.8), rng.uniform(1.1, 1.6), 1.7, 1, lech=.15)
V = [(-math.cos(a) * 3, math.sin(a) * 3.4, -.5) for a in np.linspace(0, math.pi, 12)]
k.them(V, [list(range(12))[::-1]], "#0d0c12")
nhe_xong(k, tia=8)

# ===== MIỀN TÂY =====
k = Khoi("nha-la")  # nhà lá ven kênh, nửa đất nửa sàn
for x in (-3, 0, 3):
    k.tru(GO_SAM, x, -.4, 3.6, .12, .12, 2.4, 6)
hop_nhe(k, "#a87a4c", 0, .7, 1, 8.4, .16, 7.4, day=True)
hop_nhe(k, "#c9a566", 0, 2, -.3, 7, 2.5, 4.6)
hop_nhe(k, "#4a3324", .9, 1.8, 2.02, 1.2, 2.1, .06)
o_kinh(k, -1.8, 2.1, 2.03, 1.4, 1, sang=1)
mai_tranh(k, 0, 3.2, 0, 7.6, 6, 2.3, .6, .7, 3)
k.tien("#9c5a35", [(.8, .3), (1.1, .44), (1.5, .46), (1.75, .32)], 10, tam=(3.4, 3))
nhe_xong(k)
k = Khoi("cau-khi")  # cầu khỉ dài 14 m
P = [(x, 1.4 + .9 * math.cos(x / 7 * 1.5), 0) for x in np.linspace(-7, 7, 9)]
k.ong("#a87a3e", P, .13, 6)
k.ong("#c9a05a", [(x, y + 1.1, .3) for x, y, _ in P], .05, 5)
for x, y, _ in P[1:-1:2]:
    for s in (1, -1):
        k.ong(GO, [(x, y + (1.1 if s > 0 else .1), .3 * (s > 0)), (x + .1, -2.4, -s * .9)], .07, 5)
nhe_xong(k, tia=6)
k = Khoi("lo-gach")
k.tien("#a8593a", [(0, 3.6), (1, 3.7), (3.4, 3.1), (5.4, 1.9), (7, .9), (8, .8)], 14)
hop_nhe(k, "#22181a", 0, 1.1, 3.55, 1.6, 2.2, .5)
for i in range(3):
    hop_nhe(k, "#b5603f", 5.2, .5 + i, -1 + i * .2, 1.8 - i * .4, 1, 2.6 - i * .4, lech=.1)
nhe_xong(k)
k = bat_dau("cay-ban")  # bụi dừa nước ven sông: tàu lá mọc thẳng từ gốc dưới bùn
for i in range(12):
    a, r = i * 2.39996, .12 + .1 * (i % 3)
    tau(k, np.array([math.cos(a) * r, -.3, math.sin(a) * r]), a, 3.9 - .5 * (i % 3), 1.36 - .10 * (i % 3), 1.25 + .2 * (i % 3), 26, .72, .075, "#486a2c", "#93a04e", 2, .05, vat=.35)
for i in range(3):  # buồng quả nâu
    a = i * 2.1 + .8
    p = np.array([math.cos(a) * .35, .55 + .15 * i, math.sin(a) * .35])
    ong(k, "#8a6a3a", [(p[0] * .4, -.2, p[2] * .4), p], [.03, .022], 5, 2, chat="son")
    for d in huong_cau(9):
        qua(k, p + d * .11, (.05, .06, .05), "#5c3a22", "son")
xong(k, ao=.6, xa=420)

# ===== BÃI BIỂN, VỊNH =====
k = Khoi("hai-dang")
k.tien("#b9b1a2", [(0, 4.6), (1.2, 4.4)], 12)
for i in range(6):
    y0, y1 = 1.2 + i * 3, 1.2 + (i + 1) * 3
    r = lambda y: 2.7 - (y - 1.2) * .065
    k.tien(("#f7f2e6", "#d92b3a")[i % 2], [(y0, r(y0)), (y1, r(y1))], 14, dau=False)
hop_nhe(k, "#5a3620", 0, 2.3, 2.62, 1.1, 2.2, .2)
k.tien("#3d444c", [(19.2, 2.4), (19.5, 2.4)], 14).vanh("#3d444c", 0, 20.4, 0, 2.3, .06, canh=16, ngang=4)
with k.o("den"):
    k.tien("#fff1c4", [(19.5, 1.2), (21.6, 1.2)], 12)
k.tien("#d92b3a", [(21.6, 1.7), (21.8, 1.7), (23.4, .15), (24, .1)], 14)
nhe_xong(k)
k = Khoi("o-bien")  # ô và hai ghế nằm
k.ong("#f7f2e6", [(0, 0, 0), (.1, 2.5, 0)], .04, 5)
with k.o("mau"):
    for i in range(12):
        a, b = i * TAU / 12, (i + 1) * TAU / 12
        k.them([(.1, 2.75, 0), (.1 + math.sin(a) * 1.6, 2.2, math.cos(a) * 1.6), (.1 + math.sin(b) * 1.6, 2.2, math.cos(b) * 1.6)], [[0, 1, 2]], ("#ffffff", "#f7f2e6")[i % 2])
for s in (1, -1):
    hop_nhe(k, "#e9dcb8", s * 1.2, .32, .3, .7, .1, 1.4, day=True)
    hop_nhe(k, "#e9dcb8", s * 1.2, .6, -.65, .7, .1, .8, rx=.8, day=True)
nhe_xong(k, dam=.3, tia=6)
k = Khoi("choi-bien")  # chòi lá bán dừa
for x in (-1.8, 1.8):
    for z in (-1.4, 1.4):
        k.tru(GO, x, 1.3, z, .1, .12, 2.6, 6)
hop_nhe(k, "#c98f4e", 0, .55, 1.4, 3.8, 1.1, .5, day=True)
mai_tranh(k, 0, 2.6, 0, 4, 3.2, 1.5, .2, .7, 3)
for i in range(6):
    k.cau("#5da047", -1.4 + i * .5, 1.27, 1.4, .18, muc=1)
nhe_xong(k, tia=8)
k = Khoi("du-thuyen")  # thuyền buồm nâu trên vịnh
vo(k, "#6b4426", [(-9, 1.6, .6, 2.6), (-7, 2.5, -.6, 2.4), (0, 3, -.9, 1.9), (6, 2.4, -.6, 2.3), (9.5, .4, 1, 3.2)], 3)
hop_nhe(k, "#a8713d", 0, 2, 0, 4.8, .2, 14)
for y, L in ((3.2, 10), (5.6, 7)):
    hop_nhe(k, "#c98f4e", 0, y, -1.4, 4, 2.2, L)
    for s in (1, -1):
        for i in range(int(L / 1.6)):
            o_kinh(k, s * 2.03, y + .1, -1.4 - L / 2 + .9 + i * 1.6, 1.1, 1.1, s * math.pi / 2, .9)
    hop_nhe(k, "#7a4a2a", 0, y + 1.2, -1.4, 4.7, .2, L + .8)
for z, h in ((5, 13), (-1.4, 16), (-7, 11)):
    k.tru(GO_SAM, 0, 2 + h / 2, z, .1, .16, h, 6)
    n = 6
    V, C = [], []
    for i in range(n + 1):
        t = i / n
        w = 3.2 * (1 - t * .45)
        y = 4.6 + t * (h - 4.4)
        V += [(-w * .35, y, z + .3), (w * .3, y + .1, z + .95), (w, y + .3, z + .4)]
        C += [mau("#b5532f") * (.8 + .2 * (i % 2))] * 3
    k.them(V, [[3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3] for i in range(n) for j in range(2)], np.array(C))
nhe_xong(k)
k = Khoi("nha-noi")  # nhà bè làng chài
hop_nhe(k, "#a87a4c", 0, .3, 0, 9, .25, 9, day=True)
for x in (-3.6, 0, 3.6):
    for z in (-3.6, 3.6):
        k.tru("#2f6fa8", x, 0, z, .5, .5, .8, 8)
hop_nhe(k, "#5fa8b8", -1, 1.7, -1.6, 5, 2.6, 4)
hop_nhe(k, "#33454f", -1, 1.5, .44, 1, 2, .06)
o_kinh(k, -2.6, 1.8, .44, 1, .9, sang=1)
mai_doc(k, "#c9543a", -1, 3, -1.6, 5, 4, 1.1, song=6, hoi="goc")
nhe_xong(k, tia=8)

# ===== SÂN BAY =====
k = Khoi("nha-ga")
hop_nhe(k, "#e9eef0", 0, 3, 0, 34, 6, 12)
luoi_kinh(k, 34, 12, .5, 5.5, 14, 1, 5, w=.9, h=.92, sang=.9)
t = np.linspace(-1, 1, 13)
V = [(u * 19, 6.2 + 2.6 * (1 - u * u), z) for u in t for z in (8.5, -7)]
k.them(V, [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(12)], "#ffffff").them([(a, b - .4, c) for a, b, c in V], [[2 * i + 1, 2 * i + 3, 2 * i + 2, 2 * i] for i in range(12)], "#c9d2d8")
bien_c = "#1f5fa8"
hop_nhe(k, bien_c, 0, 7.4, 8.2, 14, 1.3, .3, day=True)
for i in range(9):
    with k.o("den"):
        tam(k, "#ffffff", -5.6 + i * 1.4, 7.4, 8.37, .9, .7)
nhe_xong(k)
k = Khoi("dai-khong-luu")
k.tien("#e9eef0", [(0, 2.4), (.4, 2), (13, 1.5)], 10)
k.tien("#c9d2d8", [(13, 1.6), (14.4, 3.2)], 10, dau=False)
with k.o("den"):
    k.tien("#6f94a8", [(14.4, 3.2), (16.8, 3.7)], 10, dau=False)
k.tien("#d92b3a", [(16.8, 4), (17.4, 4), (18, .3), (22, .06)], 10)
nhe_xong(k)
k = Khoi("nha-chua-may-bay")
t = np.linspace(0, math.pi, 13)
V = [(-math.cos(a) * 9, math.sin(a) * 7.4, z) for a in t for z in (7, -7)]
with k.o("tuong"):
    k.them(V, [[2 * i + 1, 2 * i + 3, 2 * i + 2, 2 * i] for i in range(12)], "#ffffff")
k.them([(a * .97, b * .97, c) for a, b, c in V], [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(12)], "#5b6770")
k.them([(-math.cos(a) * 9, math.sin(a) * 7.4, -6.9) for a in t], [list(range(13))], "#8f9aa3")
k.them([(-math.cos(a) * 9, math.sin(a) * 7.4, -7) for a in t], [list(range(13))[::-1]], "#8f9aa3")
nhe_xong(k)

# ===== CÂY ÍT MẶT =====
k = bat_dau("cay-nhe-1")
cay(k, [(0, -.1, 0), (.08, .8, .04), (-.03, 1.7, 0)], [.24, .18, .15], [((0, 3.6, 0), (1.5, 1.2, 1.45)), ((.95, 2.75, .5), (1, .8, .95)), ((-.95, 2.85, -.4), (1.05, .85, 1.05))], TAN, 100, .95, VO_XAM, ho=.5, canh=8, nhanh=3, sac=("#ccd4b8", "#fff6d0"))
xong(k, xa=300)
k = bat_dau("cay-nhe-2")
cay(k, [(0, -.1, 0), (-.06, 1.2, .04), (.05, 2.5, 0)], [.2, .15, .12], [((0, 5.1, 0), (1.15, 1.35, 1.15)), ((.35, 3.6, .25), (1.05, .8, 1.05)), ((-.4, 4.1, -.3), (.95, .85, 1.0))], LA_KEP, 105, .9, VO, ho=.5, canh=8, nhanh=3, sac=("#ccd8b4", "#fbffd0"))
xong(k, xa=300)
k = bat_dau("phuong-nhe")  # phượng đỏ: tán dù rộng, dẹt, cành uốn ngang
cay(k, [(0, -.1, 0), (.1, .7, .05), (-.02, 1.6, 0)], [.23, .17, .15], [((0, 3.7, 0), (1.35, .62, 1.35)), ((1.2, 3.25, .5), (1.05, .5, 1.05)), ((-1.1, 3.35, .6), (1.1, .5, 1.05)), ((-.1, 3.2, -1.15), (1.15, .5, 1.05))], PHUONG, 130, .66, "#847a6c", ho=.62, canh=8, nhanh=3, sac=("#ffd8d0", "#fff0e0"))
for t_ in ((.6, 3.05, 1.0), (-.9, 2.95, -.4), (.8, 2.95, -.7)):  # lá xanh lộ ra dưới tán hoa
    tan(k, t_, (.95, .3, .9), LA_KEP, 22, .8, ("#c8d4a8", "#eef0c0"), (0, 2, 0), 5, xa=False)
xong(k, xa=340)
k = bat_dau("dua-nhe")
dua(k, [(0, -.03, 0), (.1, 1.2, 0), (.34, 3.2, 0), (.5, 5.35, 0)], [.2, .14, .12, .1], 13, 2.95, 24, .7, 1, 5, 7, 8, .085)
xong(k, xa=300)
k = bat_dau("thong")
thong(k, 7, 1.75, .95, 16, moi=(8, 5))
xong(k, xa=200)
k = bat_dau("tre-nhe")
tre(k, 11, .75, 6.3, 2.9, 15, 1.05, 4, 6, .05, 0)
xong(k, xa=340)
k = bat_dau("co-thu")  # cây cổ thụ rễ khổng lồ, bạnh vè cao, rễ phụ buông
P = cay(k, [(0, -.35, 0), (.15, 1.5, .1), (.1, 3.4, -.05), (-.2, 5.6, .15)], [1.15, .95, .85, .62], [((0, 10.2, 0), (3.6, 2.0, 3.5)), ((3.1, 8.9, 1.1), (2.4, 1.5, 2.3)), ((-3.0, 9.0, -1), (2.5, 1.6, 2.4)), ((.5, 8.7, -3.1), (2.4, 1.4, 2.3)), ((-.9, 8.5, 2.3), (2.2, 1.3, 2.0))],
        NHO, 58, 1.35, "#75695a", "#8a7f6e", re=7, xoe=1.0, ho=.6, canh=14, nhanh=6, sac=("#bccab0", "#f4f4d4"), chum=8)
re_noi(k, .95, 2.4, 9, "#6c604f", 2.3)
for i in range(16):
    a, R = i * 2.39996, 1.3 + 1.9 * cay_that.g.random()
    x, z, h = math.cos(a) * R, math.sin(a) * R, 7.7 + cay_that.g.random()
    b = cay_that.g.uniform(0, 1)
    ong(k, "#7d705c", [(x * .9, h, z * .9), (x + .1, h * .55, z), (x * 1.02, -.1 if i % 3 else h * .3, z)], [.035, .04 + .03 * b, .06 + .06 * b if i % 3 else .008], 5, 4, xa=i % 3 == 1)
xong(k, ao=1.6, xa=760)
k = bat_dau("lua-khom")  # khóm lúa bậc thang, 1 m
g_ = cay_that.g
a = np.arange(9) * 2.39996
for x, z in np.stack([np.cos(a), np.sin(a)], 1) * (.40 * np.sqrt(np.arange(9) / 8))[:, None]:
    n = 11
    b = g_.uniform(0, TAU, n)
    co(k, np.stack([x + np.cos(b) * .03, 0 * b, z + np.sin(b) * .03], 1), b, .66 * g_.uniform(.7, 1.05, n), g_.uniform(.05, .3, n), .02, "#6b7f34", "#cdb85c", 3, g_.uniform(.15, .6, n))
xong(k, ao=.3, xa=300)

# Vật nhặt: chim Lạc vàng, dưa hấu, dừa... dùng cho nhiệm vụ
k = Khoi("chim-lac")
V2 = [(1.35, -.06), (.78, .26), (.28, .5), (.52, .12), (.2, .06), (-.5, .62), (-.25, 0), (-1.1, .1), (-.95, -.18), (-.3, -.24), (.42, -.14)]
k.them([(x * .6, y * .6, s * .06) for s in (1, -1) for x, y in V2], [list(range(11)), list(range(11, 22))[::-1]] + [[i, (i + 1) % 11, 11 + (i + 1) % 11, 11 + i][::-1] for i in range(11)], "#ffcf3f")
k.vanh("#e0a526", 0, 0, 0, 1, .06, rx=math.pi / 2, canh=22, ngang=5)
k.xong(dam=0)
k = Khoi("thung-hang")
hop_nhe(k, "#c98f4e", 0, .4, 0, .9, .8, .9)
for x in (-.38, .38):
    hop_nhe(k, "#a8713d", x, .4, 0, .12, .84, .96)
nhe_xong(k, tia=6)
k = Khoi("ruong-bau")  # rương báu
hop_nhe(k, "#8a4a26", 0, .4, 0, 1.4, .8, .9)
k.ong("#a85a30", [(-.7, .8, 0), (.7, .8, 0)], .45, 10)
for x in (-.5, 0, .5):
    k.vanh("#e0ae2c", x, .8, 0, .46, .05, rz=math.pi / 2, canh=14, ngang=4)
hop_nhe(k, "#ffd23f", 0, .75, .48, .24, .3, .08, day=True)
nhe_xong(k, tia=6)
xuat("vung-mien", 1.2)
