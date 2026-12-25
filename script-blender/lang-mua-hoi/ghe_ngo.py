"""Đua ghe ngo: ghe dài 22 m mũi cong, tay chèo hai bên, bè khán giả, phao làn, cổng đích, trống.

Chạy: python3 ghe_ngo.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", be="go-tron", do="son")
DEN, VANG, DO, KEM, GO, XANH, DA, TOC, SAT = "#2a1c18", "#ffc93a", "#d8322c", "#fff3d9", "#9a6638", "#2f8fb8", "#e9b48a", "#231a18", "#66727c"

def than_ghe(ten, dai, ban, dau):
    """Thân ghe dài 2 * dai theo trục z, mũi hướng +z, mặt nước ở y = 0; `ban` tấm ván ngồi, tấm đầu ở z = `dau`."""
    k, M = Khoi(ten), 28
    Z = np.linspace(-dai, dai, M + 1)

    def mat(z):
        a = abs(z) / dai
        return .62 * max(.05, 1 - a ** 3.2), .12 + 1.75 * a ** 4.2 * (1.25 if z > 0 else 1.0), -.32 + 1.5 * a ** 4.5

    V, F, FT = [], [], []
    for z in Z:
        r, tren, day = mat(z)
        V += [(-r, tren + .3, z), (-r * .72, (tren + day) / 2, z), (0, day, z), (r * .72, (tren + day) / 2, z), (r, tren + .3, z), (0, tren + .08, z)]
    for i in range(M):
        a, b = i * 6, i * 6 + 6
        for j in range(4):
            F.append((a + j, a + j + 1, b + j + 1, b + j))
        FT += [(a + 0, b + 0, b + 5, a + 5), (a + 5, b + 5, b + 4, a + 4)]
    with k.o("mau"):
        k.them(V, F, KEM)
    k.them([(x * .97, y - .02, z) for x, y, z in V], FT, GO)
    for s in (-1, 1):  # viền vàng, vảy rồng chạy dọc thân, con mắt ở mũi
        k.ong(VANG, [(s * mat(z)[0] * 1.02, mat(z)[1] + .31, z) for z in Z], .045, 5)
        for i in range(3, M - 2):
            z = (Z[i] + Z[i + 1]) / 2; r, t, d = mat(z)
            k.cau(VANG if i % 2 else KEM, s * r * .93, t + .1, z, .05, .12, .24, 1)
        r, t, d = mat(dai * .817)
        k.cau(KEM, s * r * .95, t + .12, dai * .817, .06, .15, .2, 2); k.cau(DEN, s * (r * .95 + .045), t + .12, dai * .82, .03, .08, .09, 1)
    k.ong(DO, [(0, 1.95, dai - 0.4), (0, 2.6, dai + 0.2), (0, 3.3, dai + 0.1), (0, 3.7, dai - 0.4)], [.16, .13, .1, .03], 8)  # mũi cong
    k.ong(DO, [(0, 1.6, .3 - dai), (0, 2.5, -dai - .4), (0, 3.3, -dai + 0.1)], [.14, .1, .03], 8)
    k.cau(VANG, 0, 3.72, dai - 0.5, .12, .16, .12, 2)
    for i in range(ban):  # ván ngồi
        k.hop(GO, 0, .3, dau + i * 1.6, 1.12, .06, .3)
    k.xong(dam=.3, tia=2)


than_ghe("gn-ghe", 11.5, 10, -7.2)
than_ghe("gn-ghe-nho", 6.6, 5, -2.4)

for ten, s in (("gn-cheo-t", -1), ("gn-cheo-p", 1)):
    k = Khoi(ten)  # tay chèo ngồi, gốc ở hông; mái chèo chìa sang một bên
    with k.o("mau"):
        k.tien(KEM, [(0, .15), (.2, .17), (.42, .2), (.52, .14)], 8)
    k.cau(DA, 0, .72, .02, .15, .17, .16, 2); k.cau(TOC, 0, .78, -.02, .16, .14, .165, 2); k.vanh(VANG, 0, .77, .0, .155, .022, canh=10, ngang=4)
    for q in (-1, 1):
        k.ong(DEN, [(q * .1, .04, 0), (q * .13, .1, .34), (q * .13, -.12, .5)], [.09, .08, .06], 6)
    k.ong(DA, [(-s * .2, .46, .02), (-s * .1, .5, .3), (s * .14, .62, .42)], [.055, .05, .045], 6)
    k.ong(DA, [(s * .2, .46, .02), (s * .34, .28, .24), (s * .42, .2, .4)], [.055, .05, .045], 6)
    k.ong(GO, [(s * .08, .74, .42), (s * .62, -.12, .4)], .028, 5); k.hop(DO, s * .7, -.26, .4, .05, .42, .2, rz=s * .55)
    k.xong(dam=.35, tia=1)

k = Khoi("gn-trong")  # trống nhỏ đặt trên giá
with k.o("mau"):
    k.tien(DO, [(.45, .3), (.55, .36), (.7, .38), (.85, .36), (.95, .3)], 14)
k.tru(KEM, 0, .955, 0, .3, .3, .02, 14)
for y in (.5, .9):
    k.vanh(VANG, 0, y, 0, .32, .03, canh=14, ngang=4)
for i in range(3):
    a = i * TAU / 3
    k.ong(GO, [(math.sin(a) * .1, .5, math.cos(a) * .1), (math.sin(a) * .36, 0, math.cos(a) * .36)], .035, 5)
k.xong(dam=.3, tia=2)

k = Khoi("gn-be")  # bè khán giả dài 14 m dọc trục z, khán giả nhìn về +x
k.hop(GO, 0, .35, 0, 4.4, .2, 14)
for z in np.arange(-6.2, 6.5, 1.55):
    for x in (-1.6, 0, 1.6):
        k.tru(XANH, x, .02, z, .3, .3, .55, 10)
for j in range(3):
    k.hop(GO, -.6 - j * .75, .62 + j * .42, 0, .7, .1, 13)
    for i in range(10):
        z = -5.8 + i * 1.28 + .3 * (j % 2); c = (DO, VANG, XANH, "#3f9f5a", "#ef7fa6", KEM, "#8a5fd0")[(i * 3 + j) % 7]; y = .67 + j * .42; g = .12 * ((i * 7 + j) % 3)
        k.tru(c, -.6 - j * .75, y + .32, z, .15, .19, .6, 8); k.cau(DA, -.6 - j * .75, y + .8, z, .16, .18, .16, 2); k.cau(TOC, -.62 - j * .75, y + .86, z, .17, .15, .17, 1)
        if (i + j) % 3 == 0:
            k.ong(DA, [(-.6 - j * .75, y + .5, z + .17), (-.5 - j * .75, y + 1.0 + g, z + .3)], .045, 5); k.ong(DA, [(-.6 - j * .75, y + .5, z - .17), (-.5 - j * .75, y + 1.0 + g, z - .3)], .045, 5)
for z in (-6.8, 6.8):
    for x in (-2, 2):
        k.tru(KEM, x, 2.1, z, .06, .07, 3.6, 8)
for j in range(4):
    k.hop((DO, KEM)[j % 2], -1.5 + j, 3.95 + .1 * (1.5 - abs(j - 1.5)), 0, 1.02, .06, 14.4)
k.xong(dam=.3, tia=2)

k = Khoi("gn-phao")
k.tien(DO, [(-.15, .0), (-.1, .3), (.1, .34), (.3, .2), (.34, .05)], 12); k.vanh(KEM, 0, .1, 0, .34, .04, canh=12, ngang=4); k.tru(KEM, 0, .7, 0, .025, .025, .8, 5)
with k.o("mau"):
    k.them([(0, 1.1, 0), (0, .8, 0), (.42, .95, .05)], [(0, 1, 2)], DO); k.them([(0, 1.1, .01), (0, .8, .01), (.42, .95, .06)], [(2, 1, 0)], DO)
k.xong(dam=.2, tia=1)

k = Khoi("gn-dich")  # cổng đích rộng 28 m, đứng trên hai bè
for s in (-1, 1):
    k.hop(GO, s * 14.5, .3, 0, 3, .25, 3); k.tru(DO, s * 14, 3.6, 0, .22, .3, 6.6, 12); k.cau(VANG, s * 14, 7.1, 0, .4, .4, .4, 2)
    for x in (-1, 1):
        k.tru(XANH, s * 14.5 + x, .0, 0, .35, .35, .5, 10)
k.ong(VANG, [(-14 + i * 2, 6.7 - .9 * math.sin(math.pi * i / 14), 0) for i in range(15)], .06, 5)
for i in range(1, 28):
    x = -14 + i; y = 6.7 - .9 * math.sin(math.pi * i / 28); c = (DO, VANG, XANH, "#3f9f5a", "#ef7fa6")[i % 5]
    k.them([(x - .4, y, 0), (x + .4, y, 0), (x, y - .95, .1)], [(0, 1, 2)], c); k.them([(x - .4, y, .012), (x + .4, y, .012), (x, y - .95, .112)], [(2, 1, 0)], c)
k.xong(dam=.2, tia=2)
xuat("ghe-ngo", 12)
