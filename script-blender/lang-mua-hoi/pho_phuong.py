"""Đồ phố phường: tiệm áo Cô Mai. Chạy: python3 pho_phuong.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from pho_that import *
from mat_sau import cua_sau, ong_sau, so_sau

don_canh()
mac_dinh(nau="go-tron", be="voi", trang="voi", xam="be-tong")
GO, GO2, INOX = "#80593a", "#5b3f2a", "#b4b8b9"
VAI_AO = ("#9f3a3c", "#3f6488", "#cfa348", "#56775a", "#6d5480", "#c2714a", "#4d8783", "#dcd8cc", "#2f3440", "#c79aa0")


def ao_treo(k, x, y, z, c, dai, ry=0.0, vay=0.0, tay=.3):
    """Áo treo móc: thân vải phồng có nếp rủ, hai ống tay buông. vay: độ xoè gấu; tay: độ dài tay."""
    with k.tai(x, y, z, ry=ry):
        with k.chat("son"), k.chi("gan"):
            k.ong(INOX, [(.0, .13, .02), (.03, .1, 0), (0, .07, 0), (0, .02, 0)], .004, 3)
            k.ong("#7a5a3c", [(-.2, -.05, 0), (0, .02, 0), (.2, -.05, 0)], .009, 4)
        with k.chat("vai"):
            m = mau(c) * rgb.uniform(.85, 1.12)
            hang = [(-.005, .055), (-.05, .19), (-.12, .215), (-.26, .195), (-.5 * dai - .1, .19 + vay * .4), (-dai, .205 + vay)]
            n, V, C = 14, [], []
            for j, (yy, r) in enumerate(hang):
                for i in range(n):
                    a = i * TAU / n
                    nep = 1 + .16 * math.sin(a * 5 + x * 9) * (j / 5) ** 1.5
                    V.append((math.cos(a) * r, yy - .02 * math.sin(a * 3 + x) * (j > 3) - .025 * (j == 0 and math.sin(a) > .3), math.sin(a) * (.03 + .035 * (j > 0) + vay * .3) * nep))
                    C.append(m * (.92 + .5 * (nep - 1)) * (1 - .05 * (j == 5)))
            k.them(V, [[j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n][::-1] for j in range(5) for i in range(n)], np.array(C))
            for s in (1, -1):
                k.ong(m * .95, [(s * .16, -.06, 0), (s * .225, -.13, .005), (s * (.24 + tay * .15), -.1 - tay, .02)], [.06, .062, .05], 5, det=.55)


# ===== TIỆM ÁO CÔ MAI: sạp 6 x 4 m, mặt tiền +z =====
k = Khoi("tiem-ao")
with k.chat("gach-bong"):
    k.hop("#c9bfa8", 0, .1, 0, 6, .2, 4, vat=.015)
vach(k, (-2.9, -1.82), (2.9, -1.82), 3.0, .2, c="#cdbd9f", o="goc", chat="vua-min", ban=.3)
for s in (1, -1):
    vach(k, *((( -2.84, .3), (-2.84, -1.85)) if s < 0 else ((2.84, -1.85), (2.84, .3))), 3.0, .2, c="#cdbd9f", o="goc", chat="vua-min", ban=.3)
    vach(k, *(((3.0, .3), (3.0, -1.98)) if s > 0 else ((-3.0, -1.98), (-3.0, .3))), 3.0, .2, c="#c4b08c", o="goc", chat="vua-min", ban=.6)
vach(k, (3.0, -1.98), (-3.0, -1.98), 3.0, .2, c="#c4b08c", o="goc", chat="vua-min", ban=.6)
with k.chat("go-tron"):
    for s in (1, -1):
        k.hop(GO, s * 2.92, 1.7, .3, .17, 3.0, .1, vat=.01)
        k.hop(GO, s * 2.9, 1.65, 1.85, .13, 3.1, .13, vat=.012)
        k.ong(GO, [(s * 2.9, 2.75, 1.85), (s * 2.9, 3.15, 1.45)], .035, 4)
        k.hop(GO2, s * 2.9, 3.13, .1, .12, .14, 3.9, vat=.012)
    k.hop(GO2, 0, 3.02, 1.85, 5.9, .16, .11, vat=.012)
    # quầy ván, mặt quầy
    k.hop(GO, -2.1, .68, .6, 1.24, .94, .62, vat=.012)
    for i in range(7):
        thanh(k, GO2, -2.1 - .56 + i * .187, .68, .915, .012, .86, .006)
    k.hop("#a88359", -2.1, 1.17, .6, 1.4, .05, .78, vat=.012)
    # kệ gấp áo bên phải
    for y in (.55, .95, 1.35, 1.75):
        k.hop(GO, 2.6, y, -.75, .46, .035, 1.5, vat=.005)
    for z in (-1.5, 0):
        k.hop(GO, 2.6, 1.0, z, .46, 1.62, .035, vat=.005)
with k.chat("vai"):
    for y in (.57, .97, 1.37):
        for i in range(4):
            for j in range(3 + i % 2):
                k.hop(VAI_AO[(i * 3 + j * 2 + int(y * 10)) % 10], 2.58, y + .03 + j * .055, -1.28 + i * .36, .34, .05, .28, vat=.02, lech=.1)
    # mái bạt sọc võng nhẹ giữa các đòn tay, diềm lượn
    n = 22
    for i in range(n):
        c = mau("#b0506a") if i % 2 else mau("#e3dccd")
        x0, x1 = -2.95 + i * 5.9 / n, -2.95 + (i + 1) * 5.9 / n
        q = np.linspace(0, 1, 7)
        P = [(x, 3.62 - .62 * t - .035 * abs(math.sin(t * math.pi * 3)), -2.15 + 4.65 * t) for t in q for x in (x0, x1)]
        P += [(x0, 2.76, 2.52), (x1, 2.76, 2.52)]
        k.them(P, [[2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1] for j in range(7)], np.outer(np.repeat([.8, .92, 1, .9, 1, .92, .97, .9], 2), c))
        k.them(np.array(P) - (0, .015, .004), [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(7)], c * .5)
        k.them([(x0, 2.76, 2.52), ((x0 + x1) / 2, 2.68, 2.52), (x1, 2.76, 2.52)] * 2, [[0, 1, 2], [5, 4, 3]], c * .9)
with k.chat("son"):
    for x in (-1.0, 1.0):
        k.ong(SAT, [(x, 3.55, -2.0), (x, 2.95, 2.45)], .018, 5)
    k.ong(SAT, [(-2.95, 2.97, 2.48), (2.95, 2.97, 2.48)], .018, 5)
    for s in (1, -1):  # giàn treo áo
        k.ong(INOX, [(s * 2.7, 2.35, -1.45), (s * .7, 2.35, -1.45)], .016, 6)
        for x in (.75, 2.65):
            k.ong(INOX, [(s * x, 2.35, -1.45), (s * x, 2.45, -1.8)], .01, 5)
    # giàn đứng giữa tiệm, áo quay cạnh
    for x in (-.75, .55):
        k.ong(INOX, [(x, .22, .2), (x, 1.75, .2)], .014, 6)
        k.ong(INOX, [(x, .24, -.05), (x, .24, .45)], .014, 6)
    k.ong(INOX, [(-.8, 1.75, .2), (.6, 1.75, .2)], .014, 6)
for s in (1, -1):
    for i in range(5):
        ao_treo(k, s * (.92 + i * .41), 2.24, -1.45, VAI_AO[(i * 3 + (4 if s > 0 else 0)) % 10], (.62, 1.1, .7, 1.2, .66)[i], vay=(0, .1, 0, .13, 0)[i], tay=(.16, .1, .5, .1, .3)[i])
for i in range(11):
    ao_treo(k, -.66 + i * .115, 1.64, .2, VAI_AO[(i * 7 + 2) % 10], .6 + .2 * (i % 3 == 0), ry=math.pi / 2 + rgb.uniform(-.12, .12), tay=.2 + .3 * (i % 2))
with k.chat("go-tron"):  # gương soi khung gỗ
    k.hop(GO2, -.0, 1.35, -1.78, .62, 1.9, .05, vat=.012)
with k.chat("thep"):
    tam(k, "#aebcc0", 0, 1.35, -1.75, .52, 1.8)
with k.chat("tranh"):  # nón và mũ cói trên quầy
    for i, (c, r) in enumerate((("#b99b62", .19), ("#a9854f", .17))):
        k.tien(c, [(1.2, r), (1.21, r), (1.215, r * .6), (1.29, r * .52), (1.315, r * .3), (1.32, 0)], 10, tam=(-2.5 + i * .42, .6))
with k.chat("vai"):
    for j in range(4):
        k.hop(VAI_AO[j * 3 % 10], -1.68, 1.22 + j * .05, .62, .3, .045, .36, vat=.018)
with k.chat("go-tron"):  # ma nơ canh vải trên trụ gỗ
    k.tien(GO2, [(.2, .2), (.23, .19), (.25, .05), (.3, .03), (1.0, .025)], 10, tam=(2.0, .9))
    k.tien(GO2, [(1.79, .035), (1.86, .045), (1.9, .02), (1.91, 0)], 8, tam=(2.0, .9))
with k.chat("vai"):
    k.tien("#9f3a3c", [(.62, .3, .28), (.8, .25, .22), (1.0, .185, .15), (1.12, .165, .125), (1.22, .135, .1), (1.36, .17, .125), (1.46, .18, .13), (1.56, .185, .1), (1.62, .15, .075), (1.66, .06, .055)], 14, tam=(2.0, .9), nep=.05, so_nep=7)
    k.tien("#cdbb9d", [(1.655, .058, .053), (1.72, .05, .048), (1.79, .045, .045)], 10, tam=(2.0, .9))
# biển hiệu, bóng đèn
bien(k, "TIỆM ÁO CÔ MAI", 0, 3.72, 2.1, 4.4, .74, "#8d3148", "#f1e4c4", phu="MAY ĐO  -  ÁO DÀI  -  ĐỒ BỘ")
with k.chat("son"):
    for x in (-1.6, 1.6):
        k.ong(SAT, [(x, 3.0, 1.85), (x, 3.7, 2.02)], .02, 5)
        k.ong(SAT, [(x, 3.9, 2.0), (x, 3.45, 1.0)], .014, 5)
    for x in (-1.8, 0, 1.8):
        k.ong("#2b2b2d", [(x, 3.15, .9), (x, 2.93, .9)], .006, 4)
        k.tien("#3d4a44", [(2.86, .15), (2.9, .12), (2.96, .04), (2.99, .02)], 8, tam=(x, .9))
        with k.o("sang"):
            k.cau("#ffe6b4", x, 2.85, .9, .045, .055, .045, 1)
# lưng nhà
so_sau(k, -1.4, 2.0, -1.98, 1.1, .9, "kinh", c="#7d6a55")
cua_sau(k, 1.4, .2, -1.98, .9, 2.0, c="#7d6a55", canh="#5a6d66")
nhe_xong(k, dam=.4, tia=8)
xuat("pho-phuong", cach=26)
