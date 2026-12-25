"""Đình làng, nhà ba gian, nhà sàn, nhà ống, vỏ tiệm, cổng làng. Xuất nha-cua.glb."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kien_truc import *


don_canh()
GO, GO_SAM, GO_SANG = "#7a3f1d", "#5a2e16", "#a8713d"
DA, DA_SAM = "#b9b1a2", "#978e7e"


def bac_da(k, w, h, d, y=0, chia=.9):
    k.hop(DA, 0, y + h / 2, 0, w, h, d, vat=.05, chia=chia)


def gach_op(k, w, d, y, h=.12):
    """Hàng đá kè quanh nền."""
    for s in (1, -1):
        n = round(w / .8)
        for i in range(n):
            k.hop(DA_SAM, -w / 2 + (i + .5) * w / n, y, s * d / 2, w / n - .04, h, .12, vat=.03, lech=.12)
        n = round(d / .8)
        for i in range(n):
            k.hop(DA_SAM, s * w / 2, y, -d / 2 + (i + .5) * d / n, .12, h, d / n - .04, vat=.03, lech=.12)


def cot(k, x, z, y0, h, r, c=GO, canh=12):
    k.tien(DA_SAM, [(y0, r * 1.65), (y0 + .1, r * 1.7), (y0 + .16, r * 1.25), (y0 + .2, r * 1.2)], canh, tam=(x, z))
    k.tien(c, [(y0 + .18, r * .92), (y0 + h * .35, r * 1.05), (y0 + h, r * .86)], canh, tam=(x, z))


def canh_cua(k, x, y, z, w, h, c="#8f4a22", so=4, kinh=None):
    """Cửa bức bàn: khung, chấn song trên, ván dưới."""
    k.hop(GO_SAM, x, y, z, w + .16, h + .14, .09)
    b = w / so
    for i in range(so):
        cx = x - w / 2 + (i + .5) * b
        k.hop(c, cx, y, z + .05, b - .03, h, .06, lech=.06)
        k.hop(GO_SAM, cx, y + h * .22, z + .08, b - .14, h * .44, .02)
        for j in range(3):
            k.hop(c, cx + (j - 1) * (b - .16) / 3, y + h * .22, z + .095, .035, h * .44, .025)
        k.hop(GO_SANG if c != "#8f2318" else "#b5402c", cx, y - h * .27, z + .085, b - .16, h * .32, .025)


def cua_so_cu(k, x, y, z, w=1.3, h=1.2, c="#2f7f79"):
    """Cửa sổ hai cánh mở ra; ô kính do game vẽ để sáng đèn ban đêm."""
    k.hop("#e9dcb8", x, y, z - .02, w + .22, h + .22, .1)
    k.hop("#3b5a66", x, y, z + .03, w, h, .04)
    k.hop("#e9dcb8", x, y - h / 2 - .14, z + .06, w + .4, .09, .24)
    for s in (1, -1):
        with k.tai(x + s * (w / 2 + .04), y, z + .05, ry=s * .5):
            k.hop(c, s * w * .23, 0, .02, w * .46, h, .05)
            for j in range(5):
                k.hop(c, s * w * .23, -h * .36 + j * h * .18, .055, w * .36, .06, .03, rx=.5)


# ===== ĐÌNH LÀNG =====
k = Khoi("dinh")
bac_da(k, 17, .7, 10)
gach_op(k, 17, 10, .2, .3)
for i in range(3):
    k.hop(DA, 0, .12 + i * .2, 6.3 - i * .42, 6.4 - i * .3, .24, .5, vat=.04, chia=.9)
for s in (1, -1):  # tay vịn bậc cuộn mây
    k.ong(DA, [(s * 3.35, .55 - .28 * t + .10 * math.sin(t * 3), 5.0 + t * 1.6) for t in np.linspace(0, 1, 7)], [.2, .2, .19, .18, .17, .16, .15], 8)
    k.vanh(DA, s * 3.35, .33, 6.72, .16, .1, rz=math.pi / 2, canh=12)
for i in range(8):
    for j in range(2):
        k.hop("#a8563c", -7.35 + i * 2.1, .705, 2.9 + j * 1.55, 2.04, .03, 1.5, vat=.012, lech=.07)
k.hop("#a5382a", 0, 2.4, -1.2, 12, 3.6, 5.4, vat=.04, chia=.7)
k.hop("#7a2018", 0, .95, -1.2, 12.12, .5, 5.52, chia=.9)
for x in (-6.4, -3.9, -1.6, 1.6, 3.9, 6.4):
    cot(k, x, 3.5, .7, 3.5, .24, "#9c2519", 14)
    # đầu cột chạm và bẩy đỡ mái
    k.hop("#d9a520", x, 4.02, 3.5, .52, .14, .52)
    k.ong("#7a2018", [(x, 3.5, 3.7), (x, 3.75, 4.2), (x, 4.1, 4.9)], [.13, .12, .08], 6)
    for z in (-4.4,):
        cot(k, x, z, .7, 3.5, .2, "#9c2519", 10)
k.hop("#7a2018", 0, 4.02, 3.5, 13.4, .26, .22, chia=1)
k.hop("#d9a520", 0, 3.84, 3.5, 13.2, .05, .26)
# cửa võng chạm mây vàng giữa các cột
for a, b in ((-6.4, -3.9), (-3.9, -1.6), (-1.6, 1.6), (1.6, 3.9), (3.9, 6.4)):
    for t in np.linspace(.12, .88, 7):
        x = a + (b - a) * t
        u = abs(t - .5) * 2
        k.vanh("#e0ae2c", x, 3.68 - u ** 2 * .22, 3.5, .1 + .03 * u, .035, rx=math.pi / 2, canh=10, ngang=5)
for x in (-4.8, -2.4, 0, 2.4, 4.8):
    canh_cua(k, x, 2.15, 1.52, 1.95, 2.7, "#8f2318")
# hoành phi
k.hop("#7a1a12", 0, 3.72, 3.82, 4.2, .82, .12, vat=.05)
k.hop("#e0ae2c", 0, 3.72, 3.86, 3.95, .6, .08, vat=.04)
k.hop("#7a1a12", 0, 3.72, 3.89, 3.7, .44, .06)
for i in range(4):  # nét chữ cách điệu
    x = -1.2 + i * .8
    for (dx, dy, w, h) in ((0, .12, .36, .05), (0, -.02, .28, .05), (0, 0, .05, .36), (-.1, -.13, .05, .14), (.1, -.13, .05, .14)):
        k.hop("#f4c842", x + dx, 3.72 + dy, 3.925, w, h, .02)
y1 = mai_ngoi(k, 19, 12, 2.5, 12.5, 4.15, up=1.15, cot=.42, hang=7, c1="#b5472c", o="goc", dau_dao=.95, bo="#d9c39a")
k.hop("#9a2f22", 0, 6.35, 0, 12.2, .8, 5.2, chia=.8)
for i in range(12):
    k.hop("#e0ae2c", -5.5 + i, 6.42, 2.62, .5, .3, .05)
y2 = mai_ngoi(k, 13.6, 7.8, 2.6, 8.6, 6.55, up=.95, cot=.42, hang=6, c1="#bf4e31", o="goc", dau_dao=.85, bo="#d9c39a")
# lưỡng long chầu nhật trên bờ nóc
k.cau("#f2b72e", 0, y2 + .95, 0, .42, .42, .14, 3)
for i in range(9):
    a = i * TAU / 9
    k.ong("#f0872a", [(math.sin(a) * r, y2 + .95 + math.cos(a) * r, 0) for r in (.4, .52, .66)], [.09, .06, .015], 6, det=.6)
for s in (1, -1):
    t = np.linspace(0, 1, 34)
    P = np.stack([s * (.95 + t * 3.1), y2 + .42 + .2 * np.sin(t * 13 + .6) * (1 - t * .3) + .55 * np.clip(.16 - t, 0, 1) * 4 + .75 * np.clip(t - .8, 0, 1) * 3, np.zeros(34)], 1)
    r = .15 * np.clip(1.15 - t * .95, .14, 1)
    k.ong("#2f8f7f", P, r, 8, c2="#f0c14b")
    for i in range(2, 32, 2):
        k.la("#f0872a", P[i] + (0, r[i] * .8, 0), (s * .3, 1, 0), .2, .12, "#f2c33a", 0, len_=(0, 0, 1), dot=2)
    hx, hy = P[0][0], P[0][1]
    k.cau("#2f8f7f", hx - s * .1, hy + .05, 0, .26, .19, .17).cau("#3fae98", hx - s * .32, hy, 0, .16, .09, .12)
    for z in (.1, -.1):
        k.cau("#fff6dc", hx - s * .16, hy + .16, z, .06).ong("#f0c14b", [(hx, hy + .15, z), (hx + s * .2, hy + .4, z * 1.6), (hx + s * .42, hy + .46, z * 2)], [.045, .035, .012], 5)
    # chân bờ nóc
    k.vanh("#bf4e31", s * 4.45, y2 + .3, 0, .22, .1, rx=math.pi / 2, canh=12)
k.xong(ao=1.8, dam=.85)

# ===== NHÀ BA GIAN =====
k = Khoi("nha-ba-gian")
k.mau_san = {"tuong": "#d9c08a"}
with k.chat("be-tong"):
    bac_da(k, 9, .4, 7)
with k.chat("da"):
    gach_op(k, 9, 7, .12, .24)
    k.hop(DA, 0, .1, 3.85, 2.6, .2, .6, vat=.03)
with k.chat("gach-san"):
    k.hop("#a5604a", 0, .41, 2.55, 8.86, .03, 1.86, vat=.008)
tuong(k, (-4, 1.9), (4, 1.9), 2.9, .22, .36, lo=[(.78, 2.02, 1.0, 2.2), (3.0, 5.0, 0, 2.35), (5.98, 7.22, 1.0, 2.2)], o="tuong")
for a, b, lo in (((4, 1.9), (4, -2.7), [(2.0, 3.1, 1.1, 2.1)]), ((4, -2.7), (-4, -2.7), []), ((-4, -2.7), (-4, 1.9), [(1.5, 2.6, 1.1, 2.1)])):
    dat, ry = tuong(k, a, b, 2.9, .22, .36, lo=lo, o="tuong")
    for u0, u1, v0, v1 in lo:
        cua_so(k, *dat((u0 + u1) / 2, (v0 + v1) / 2), u1 - u0, v1 - v0, ry=ry, c=GO_CU, chat="go", song=True)
with k.chat("be-tong"):  # chân tường trát xi măng
    for x in (-2.52, 2.52):
        k.hop("#8f8878", x, .62, 1.98, 2.94, .5, .12, vat=.015)
    for x in (-4.08, 4.08):
        k.hop("#8f8878", x, .62, -.4, .1, .5, 4.8, vat=.015)
with k.chat("go-tron"):
    for x in (-3.6, -1.3, 1.3, 3.6):
        cot(k, x, 2.9, .4, 2.85, .13, "#5f3d27")
    k.hop("#5a3a25", 0, 3.12, 2.9, 8.2, .2, .16)
    for x in (-3.6, -1.3, 1.3, 3.6):  # kẻ hiên nối cột với tường
        k.hop("#5a3a25", x, 3.02, 2.4, .11, .2, 1.1, vat=.02)
    for x in np.linspace(-3.9, 3.9, 14):
        k.hop(GO_NAU, x, 3.2, 3.2, .08, .1, 1.5)
cua_di(k, 0, .4, 1.9, 1.96, 2.3, canh=4, c="#6d432a", kinh=.0)
with k.chat("go-tron"), k.chi("gan"):  # con tiện nửa trên của cửa bức bàn
    for i in range(16):
        x = -.84 + i * .112
        k.ong("#8a5a38", [(x, 1.55, 1.9), (x, 2.5, 1.9)], .014, 6)
for x in (-2.6, 2.6):
    cua_so(k, x, 1.96, 1.9, 1.24, 1.2, c="#5f4a36", chat="go", chop="#4c6a63", song=True)
y = mai_ngoi(k, 10.2, 8.4, 2.6, 6.6, 3.28, up=.22, cot=.34, hang=11, c1="#a5563a", o="goc", bo="#7d5442")
with k.chat("dat-nung"):
    for s in (1, -1):
        k.ong("#7d5442", [(s * 3.2, y + .1, 0), (s * 3.5, y + .28, 0), (s * 3.62, y + .55, 0)], [.14, .12, .04], 7)
    # chum nước, chậu hoa trước hiên
    k.tien("#7c4a31", [(.42, .2), (.6, .3), (.85, .33), (1.05, .24), (1.1, .27)], 14, tam=(-4.0, 3.0))
    for x in (3.0, -2.2):
        k.tien("#96583f", [(.42, .13), (.66, .2), (.7, .21)], 12, tam=(x, 3.05))
for x in (3.0, -2.2):
    with k.chat("la-xanh"):
        for i in range(34):
            a, e = i * 2.4, 1.5 - i * .03
            k.la("#35572a", (x + math.cos(a) * .05, .7, 3.05 + math.sin(a) * .05), (math.cos(a), e, math.sin(a)), .34, .085, "#6d8f42", .45)
    with k.chat("nhua"), k.chi("gan"):
        for i in range(7):
            for q in range(5):
                a = q * TAU / 5
                k.cau(("#c4473a", "#dcae45")[x > 0], x + math.cos(i * 2.4) * .15 + math.cos(a) * .022, 1.0 + i % 3 * .05, 3.05 + math.sin(i * 2.4) * .15 + math.sin(a) * .022, .02, muc=1)
k.xong(ao=1.4, dam=.85)

# ===== NHÀ SÀN =====
k = Khoi("nha-san")
for x in (-3.7, -1.25, 1.25, 3.7):
    for z in (-2.7, 0, 2.7):
        cot(k, x, z, 0, 1.62, .15, "#6b4426", 9)
for i in range(16):
    k.hop("#9a6a40", -4.03 + i * .537, 1.66, 0, .52, .14, 6.8, vat=.015, chia=1.2, lech=.09)
k.hop("#6b4426", 0, 1.56, 3.35, 8.6, .16, .12).hop("#6b4426", 0, 1.56, -3.35, 8.6, .16, .12)
with k.o("tuong"):  # vách ván
    for i in range(17):
        x = -3.57 + i * .446
        for z in (1.5, -3.1):
            k.hop("#ffffff", x, 2.95, z, .43, 2.45, .08, vat=.02, chia=.8, lech=.1)
    for i in range(10):
        for x in (-3.8, 3.8):
            k.hop("#ffffff", x, 2.95, -2.87 + i * .46, .08, 2.45, .445, vat=.02, chia=.8, lech=.1)
canh_cua(k, 0, 2.75, 1.56, 1.2, 2, so=2)
for x in (-2.4, 2.4):
    k.hop(GO_SAM, x, 3.1, 1.55, 1.24, 1.14, .08).hop("#3b5a66", x, 3.1, 1.57, 1, .9, .06)
for x in (-3.7, 3.7):
    k.tru("#6b4426", x, 2.9, 3, .09, .1, 2.5)
for s in (1, -1):
    for y, h in ((2.42, .09), (1.86, .07)):
        k.hop("#8b5e38", 2.5 * s, y, 3.2, 3.2, h, .08)
    for i in range(8):
        k.hop("#8b5e38", s * (1.05 + i * .41), 2.13, 3.2, .06, .5, .05)
    k.hop("#8b5e38", 3.98 * s, 2.42, 2.3, .08, .09, 1.8)
for i in range(6):
    k.hop("#8b5e38", 0, .2 + i * .27, 4.55 - i * .24, 1.4, .08, .3, lech=.06)
for s in (1, -1):
    k.hop("#6b4426", .74 * s, .86, 3.92, .1, .14, 2.3, rx=.84)
# mái lá: nhiều lớp cỏ tranh xoà xuống
W, D, H, R = 10.4, 8.8, 3.5, 6.2
for lop in range(9):
    t = lop / 9
    t2 = t + .16
    for mat in range(4):
        dai = (W, D, W, D)[mat] * (1 - t) + ((R, 0, R, 0)[mat]) * t
        n = max(3, int(dai / .28))
        V, F, C = [], [], []
        for i in range(n):
            u0, u1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n
            le = rng.uniform(-.05, .03)
            for u, tt in ((u0, t + le), (u1, t + le * .4), (u1, t2), (u0, t2)):
                tt = min(1, max(0, tt))
                X, Z = W / 2 * (1 - tt) + R / 2 * tt, D / 2 * (1 - tt)
                a, b = (u * X, Z) if mat == 0 else (X, -u * Z) if mat == 1 else (-u * X, -Z) if mat == 2 else (-X, u * Z)
                V.append((a, 4.0 + H * tt ** 1.1 + (.10 if tt < t2 - .01 else .0), b))
            F.append([4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3])
            q = rng.uniform(.8, 1.12)
            C += [mau("#8f7238") * q, mau("#8f7238") * q, mau("#c4a45c") * q, mau("#c4a45c") * q]
        k.them(V, F, np.array(C))
k.them([(W / 2, 4.05, D / 2), (-W / 2, 4.05, D / 2), (-W / 2, 4.05, -D / 2), (W / 2, 4.05, -D / 2), (0, 5.2, 0)], [[1, 0, 4], [2, 1, 4], [3, 2, 4], [0, 3, 4]], "#5c4a28")
k.ong("#7d6635", [(-3.3, 7.52, 0), (-1.5, 7.56, 0), (1.5, 7.56, 0), (3.3, 7.52, 0)], .2, 8)
for s in (1, -1):  # khau cút trên nóc
    for z in (1, -1):
        k.ong("#6b4426", [(3.15 * s, 7.2, -z * .3), (3.15 * s, 7.8, z * .15), (3.15 * s, 8.3, z * .5), (3.15 * s, 8.42, z * .28)], [.07, .07, .06, .03], 6)
k.tien("#9c5a35", [(0, .24), (.25, .36), (.55, .38), (.78, .27), (.84, .3)], 14, tam=(-2.4, .8))
for r in range(3):
    for i in range(5 - r):
        k.ong("#7b5030", [(1.5, .14 + r * .23, -1 + (i + r / 2) * .27), (2.9, .14 + r * .23, -1 + (i + r / 2) * .27)], .12, 7, lech=.15)
k.xong(ao=1.4, dam=.8)

# ===== NHÀ ỐNG: tầng trệt, một tầng lầu, mái =====
TR = "#f7f2e6"


def ban_cong(k, y):
    for i in range(11):
        k.ong("#4b5862", [(-2.4 + i * .48, y + .08, 3.98), (-2.4 + i * .48, y + .5, 4.08), (-2.4 + i * .48, y + .92, 3.98)], .022, 5)
    k.hop("#4b5862", 0, y + .95, 3.98, 5, .06, .08).hop("#4b5862", 0, y + .14, 3.98, 5, .04, .05)


k = Khoi("nha-ong-tret")
with k.o("tuong"):
    k.hop("#ffffff", 0, 1.5, -.2, 5, 3, 6.4, vat=.03, chia=.55)
k.hop(DA, 0, .08, .1, 5.2, .16, 7, chia=.9)
k.hop(TR, 0, 3, -.2, 5.14, .16, 6.54, vat=.03)
k.hop("#6d7880", -.8, 1.3, 3.02, 2.75, 2.45, .06)
for i in range(13):
    k.ong("#9aa6ae", [(-2.1, .25 + i * .18, 3.07), (.5, .25 + i * .18, 3.07)], .075, 6, det=.5)
canh_cua(k, 1.6, 1.25, 3.0, 1.1, 2.2, so=2)
for i in range(8):  # mái hiên bạt cong
    x = -2.19 + i * .625
    V = [(x + dx, 2.86 - .5 * t ** 1.6, 3.05 + t * 1.25) for t in np.linspace(0, 1, 5) for dx in (-.31, .31)]
    k.them(V, [[2 * j + 1, 2 * j, 2 * j + 2, 2 * j + 3] for j in range(4)], ("#2f8f86", "#f6f1e2")[i % 2])
for s in (1, -1):
    k.hop(TR, 2.5 * s, 1.7, -1.4, .1, 1.3, 1.2).hop("#4b6f80", 2.54 * s, 1.7, -1.4, .08, 1.05, .95)
for x in (-1.2, 1.2):
    k.hop(TR, x, 1.7, -3.4, 1.2, 1.3, .1).hop("#4b6f80", x, 1.7, -3.44, .95, 1.05, .08)
k.xong(ao=1.2, dam=.8)

k = Khoi("nha-ong-lau")
with k.o("tuong"):
    k.hop("#ffffff", 0, 1.5, -.2, 5, 3, 6.4, vat=.03, chia=.55)
    for s in (1, -1):
        k.hop("#e8e8e8", 2.35 * s, 1.5, 3.06, .3, 2.9, .14, chia=.7)
k.hop(TR, 0, 3, -.2, 5.14, .16, 6.54, vat=.03)
k.hop(TR, 0, .02, 3.45, 5.15, .18, 1.3, vat=.04, chia=.8)
canh_cua(k, -1.2, 1.15, 3.0, 1.2, 2.1, so=2)
k.hop(TR, 1.1, 1.4, 3.02, 1.75, 1.45, .08).hop("#3b5a66", 1.1, 1.4, 3.04, 1.55, 1.25, .06)
k.hop(TR, 1.1, 2.24, 3.15, 1.95, .1, .4, vat=.03)
ban_cong(k, 0)
for s in (1, -1):
    k.tien("#b5563a", [(.1, .11), (.32, .17), (.36, .18)], 10, tam=(2.1 * s, 3.72))
    for i in range(18):
        a = i * 2.4
        k.la("#3f8433", (2.1 * s, .36, 3.72), (math.cos(a), .9, math.sin(a)), .5, .13, "#86c552", .55)
    for i in range(12):  # hoa giấy rủ qua lan can
        a = rng.uniform(0, TAU)
        k.cau("#e6478f", 2.1 * s + math.cos(a) * .32 - s * i * .05, .62 - rng.uniform(0, .45), 3.95 + math.sin(a) * .16, .065, .05, .065, 1, lech=.15)
for s in (1, -1):
    k.hop(TR, 2.5 * s, 1.7, -1.4, .1, 1.3, 1.2).hop("#4b6f80", 2.54 * s, 1.7, -1.4, .08, 1.05, .95)
for x in (-1.2, 1.2):
    k.hop(TR, x, 1.7, -3.4, 1.2, 1.3, .1).hop("#4b6f80", x, 1.7, -3.44, .95, 1.05, .08)
k.xong(ao=1.2, dam=.8)

k = Khoi("nha-ong-phoi")  # dây phơi quần áo ở ban công
k.ong("#5b6770", [(-1.6, 1.75, 3.95), (0, 1.68, 3.95), (1.6, 1.75, 3.95)], .015, 5)
for i, c in enumerate(("#e8442e", "#f4f1ea", "#2f9ad6", "#ffcf3f")):
    x = -.9 + i * .55
    t = np.linspace(0, 1, 5)
    V = [(x + s * .2 * (1 + .1 * math.sin(a * 5)), 1.7 - a * .6, 3.95 + .05 * math.sin(a * 4 + i)) for a in t for s in (-1, 1)]
    k.them(V, [[2 * j + 1, 2 * j, 2 * j + 2, 2 * j + 3] for j in range(4)], c)
    for s in (1, -1):
        k.them([(x + s * .2, 1.7, 3.95), (x + s * .36, 1.52, 3.97), (x + s * .27, 1.42, 3.97), (x + s * .19, 1.52, 3.95)], [[0, 1, 2, 3]], c)
k.xong(ao=.4, dam=.5, dat=False)

k = Khoi("nha-ong-mai")
k.hop(TR, 0, .1, 0, 5.24, .2, 7, vat=.04, chia=1)
with k.o("tuong"):
    k.hop("#ffffff", 0, .5, 3.35, 5.2, .7, .16, chia=.8)
    k.tien("#ffffff", [(.85, .9, .08), (1.15, .75, .08), (1.35, .4, .08), (1.4, .05, .08)], 20, tam=(0, 3.35))
k.hop(TR, 0, .88, 3.35, 5.3, .1, .28, vat=.03)
k.vanh("#e0ae2c", 0, 1.08, 3.44, .16, .035, rx=math.pi / 2, canh=16)
for s in (1, -1):
    k.hop(TR, 2.52 * s, .4, 0, .12, .45, 6.6)
    k.tien(TR, [(.9, .16), (1.0, .2), (1.15, .1), (1.3, .14), (1.42, .02)], 10, tam=(2.45 * s, 3.35))
k.ong("#c3ced5", [(.45, 1.15, -1.6), (.5, 1.15, -1.6), (1.9, 1.15, -1.6), (1.95, 1.15, -1.6)], [.44, .5, .5, .44], 16)
for x in (.7, 1.7):
    k.hop("#5b6770", x, .5, -1.6, .1, .7, .9)
k.tru("#5b6770", -1.7, 1, -1, .03, .03, 1.9, 6)
for y, w in ((1.9, .9), (1.72, .7), (1.54, .5)):
    k.hop("#5b6770", -1.7, y, -1, w, .035, .035)
for x, z in ((-1.6, 2.2), (-.7, 2.4), (.4, 2.3), (1.6, 1.4)):  # vườn sân thượng
    k.hop("#a8643c", x, .35, z, .6, .3, .35, vat=.04)
    for i in range(10):
        a = i * 2.4
        k.la("#4f9a3c", (x + math.cos(a) * .12, .5, z), (math.cos(a), 1.4, math.sin(a)), .45, .12, "#9ed45f", .3)
k.xong(ao=1, dam=.8)

# ===== TIỆM: vỏ (vào được) và mái =====
W, D, H = 9, 7, 3.2
for ten, m1, m2 in (("tiem-vo-gach", "#e6dfcf", "#c4b69c"), ("tiem-vo-go", "#b07a45", "#9c6636")):
    k = Khoi(ten)
    k.hop(DA, 0, 0, 0, W + .3, .16, D + .3, chia=1)
    if "go" in ten:
        for i in range(14):
            for j in range(3):
                k.hop(m1 if (i + j) % 2 else m2, -4.0 + i * .615, .09, -2.3 + j * 2.3 + (i % 2) * .12, .6, .03, 2.27, vat=.008, lech=.06)
    else:
        for i in range(9):
            for j in range(7):
                k.hop((m1, m2)[(i + j) % 2], i - 4, .09, j - 3, .985, .03, .985, vat=.01, lech=.03)
    with k.o("tuong"):
        k.hop("#ffffff", 0, H / 2, -D / 2 + .12, W, H, .24, vat=.03, chia=.45)
        for s in (1, -1):
            k.hop("#ffffff", s * (W - .24) / 2, H / 2, 0, .24, H, D, vat=.03, chia=.45)
    for s in (1, -1):
        cot(k, s * (W / 2 - .12), D / 2 + .05, .06, H - .06, .16)
        k.hop("#6d3416", s * (W / 2 - .26), .3, 0, .04, .34, D - .2)
        # cửa sổ hông nhìn từ ngoài
        with k.tai(s * W / 2, 1.8, -.4, ry=s * math.pi / 2):
            k.hop(TR, 0, 0, 0, 1.5, 1.2, .08).hop("#3b5a66", 0, 0, .03, 1.3, 1, .05).hop(TR, 0, 0, .06, .06, 1, .03).hop(TR, 0, .9, .12, 1.7, .08, .3)
    k.hop("#6d3416", 0, .3, -D / 2 + .26, W - .5, .34, .05)
    k.xong(ao=1.3, dam=.7)

k = Khoi("tiem-mai")
k.hop("#efe3c8", 0, H + .05, 0, W, .1, D, chia=1)
k.hop(GO, 0, H - .12, D / 2 + .02, W, .24, .16, chia=1)
y = mai_ngoi(k, W + 1.2, D + 1.4, 2.0, 6.6, H + .2, up=.3, cot=.44, hang=6, o="mai", dau_dao=.4)
n = 12
for i in range(n):  # bạt sọc có diềm lượn
    x = -4.125 + i * .75
    ts = np.linspace(0, 1, 6)
    V = [(x + dx, H - .3 - .55 * t ** 1.5, D / 2 + .05 + t * 1.55) for t in ts for dx in (-.375, .375)]
    yb, zb = H - .85, D / 2 + 1.6
    V += [(x + .375 * u, yb - .2 * math.sqrt(max(0, 1 - u * u)) - .04, zb) for u in np.linspace(-1, 1, 7)]
    F = [[2 * j + 1, 2 * j, 2 * j + 2, 2 * j + 3] for j in range(5)] + [[10, *range(12, 19), 11]]
    with k.o("goc" if i % 2 else "mau"):
        k.them(V, F, "#f8f2e2" if i % 2 else "#ffffff")
for s in (1, -1):
    k.ong("#7d6a55", [(4.4 * s, H - .85, D / 2 + 1.55), (4.4 * s, H - .75, D / 2 + .1)], .025, 5)
k.xong(ao=1.1, dam=.8, dat=False)

# ===== CỔNG LÀNG =====
k = Khoi("cong-lang")
for s in (1, -1):
    with k.tai(3.1 * s, 0, 0):
        k.hop("#a8412a", 0, .3, 0, 1.25, .6, 1.25, vat=.06, chia=.5)
        k.hop("#e3bf92", 0, 2.3, 0, .9, 3.6, .9, vat=.05, chia=.4)
        k.hop("#a8412a", 0, 4.18, 0, 1.2, .2, 1.2, vat=.05)
        for f in (1, -1):
            k.hop("#8b2318", 0, 2.3, .455 * f, .62, 3, .04, vat=.02)
            k.hop("#c92a2a", 0, 2.3, .475 * f, .52, 2.85, .04, vat=.02)
            for i in range(5):
                y = 3.35 - i * .52
                for dx, dy, w, h in ((0, .1, .28, .05), (0, -.03, .22, .045), (0, 0, .05, .3), (-.09, -.12, .05, .1), (.09, -.12, .05, .1)):
                    k.hop("#ffd23f", dx, y + dy, .5 * f, w, h, .02)
        # cụm lá sen đắp nổi chân cột
        for i in range(8):
            a = i * TAU / 8
            k.la("#c9a06a", (math.sin(a) * .58, .6, math.cos(a) * .58), (math.sin(a) * .2, 1, math.cos(a) * .2), .34, .3, "#e8c994", -.1, len_=(math.sin(a), 0, math.cos(a)))
        # trụ bên nhỏ và búp sen
        k.hop("#e3bf92", 1.25 * s, 1.3, 0, .6, 2.6, .6, vat=.04, chia=.5).hop("#a8412a", 1.25 * s, 2.65, 0, .8, .14, .8)
        k.tien("#d9788a", [(2.7, .16), (2.85, .26), (3.05, .24), (3.3, .1), (3.42, .01)], 12, tam=(1.25 * s, 0))
k.hop("#e3bf92", 0, 4.7, 0, 7.4, .95, .6, vat=.05, chia=.6)
k.hop("#a8412a", 0, 4.26, 0, 5.2, .1, .66).hop("#a8412a", 0, 5.16, 0, 7.6, .1, .72)
t = np.linspace(0, math.pi, 15)
for f in (.24, -.24):  # vòm cuốn
    k.ong("#a8412a", [(-2.62 * math.cos(a), 3.0 + 1.25 * math.sin(a) ** .8, f) for a in t], .07, 6)
y = mai_ngoi(k, 9.2, 2.8, 1.15, 6.4, 5.28, up=.55, cot=.32, hang=5, c1="#b5472c", o="goc", dau_dao=.6, bo="#d9c39a")
k.cau("#f2b72e", 0, y + .62, 0, .26, .26, .1, 2)
for s in (1, -1):
    t = np.linspace(0, 1, 18)
    k.ong("#bf4e31", np.stack([s * (.6 + t * 2.3), y + .3 + .12 * np.sin(t * 12) * (1 - t) + .4 * np.clip(t - .75, 0, 1) * 3, 0 * t], 1), .1 * (1.1 - t * .85), 6, c2="#f0c14b")
k.xong(ao=1.2, dam=.8)

xuat("nha-cua", 1.25)
