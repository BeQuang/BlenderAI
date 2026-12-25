"""Phố Biển Đèn Màu: khách sạn bo tròn viền đèn ống, nhà bowling ba làn, quán game thùng, chòi cứu hộ, dù biển, cầu tàu.

Chạy: python3 pho_bien.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(mau_o={"mau": "#d8b48f"}, nau="go-tron", be="voi", trang="voi", xam="be-tong", do="voi", xanh="voi", tim="voi", vang="voi", xanh_la="voi")
TRANG, XAM, GO, GO2, DEN, HONG, XANH, VANG, TIM = "#fbf4e8", "#b8b3bd", "#b98352", "#8a5a34", "#22202b", "#ff5fa8", "#38d6e8", "#ffd23f", "#a06bff"


def khoi_bo(k, c, x, y0, z, w, h, d, r=1.6, n=5, o="goc", nap=True):
    """Khối nhà bo tròn bốn góc."""
    P = []
    for sx, sz, a0 in ((1, 1, 0), (-1, 1, 1), (-1, -1, 2), (1, -1, 3)):
        for i in range(n + 1):
            a = (a0 + i / n) * math.pi / 2
            P.append((x + sx * (w / 2 - r) + math.cos(a) * r, z + sz * (d / 2 - r) + math.sin(a) * r))
    m = len(P)
    V = [(px, y0, pz) for px, pz in P] + [(px, y0 + h, pz) for px, pz in P]
    F = [(j, m + j, m + (j + 1) % m, (j + 1) % m) for j in range(m)]
    with k.o(o):
        k.them(V, F, c)
        if nap:
            k.them([(px, y0 + h, pz) for px, pz in P], [tuple(range(m))[::-1]], c)
            k.them([(px, y0, pz) for px, pz in P], [tuple(range(m))], c)
    return P


def khach_san(ten, tang, neon, neon2, kieu):
    k = Khoi(ten); W, D, T = 17, 12, 3.3; H = tang * T + .6
    khoi_bo(k, "#ffffff", 0, 0, 0, W, H, D, 2.2, o="mau")
    khoi_bo(k, TRANG, 0, 0, 0, W + .5, .5, D + .5, 2.4)
    for t in range(tang):
        y = .6 + t * T
        khoi_bo(k, TRANG, 0, y + 2.75, 0, W + .9, .22, D + .9, 2.6)  # gờ mày che nắng
        with k.o("sang"):
            khoi_bo(k, neon if t % 2 == 0 else neon2, 0, y + 2.98, 0, W + .72, .09, D + .72, 2.5, nap=False)
        for i in range(6):
            u = -W / 2 + 2.6 + i * (W - 5.2) / 5
            if t == 0 and 1 < i < 4:
                continue
            o_kinh(k, u, y + 1.45, D / 2 + .03, 1.7, 1.6, 0, .7)
            o_kinh(k, u, y + 1.45, -D / 2 - .03, 1.7, 1.6, math.pi, .6)
        for i in range(3):
            for s in (-1, 1):
                o_kinh(k, s * (W / 2 + .03), y + 1.45, -3 + i * 3, 1.7, 1.6, s * math.pi / 2, .6)
    # sảnh vào
    khoi_bo(k, TRANG, 0, 3.05, D / 2 + 1.3, 7, .35, 3.4, 1.3)
    with k.o("sang"):
        khoi_bo(k, neon, 0, 3.12, D / 2 + 1.3, 7.12, .14, 3.52, 1.34, nap=False)
    for s in (-1, 1):
        k.tru(TRANG, s * 2.9, 1.52, D / 2 + 2.4, .2, .2, 3.05, 10)
        hop_nhe(k, GO2, s * 3.6, .4, D / 2 + .7, 1.3, .8, .7); k.cau("#3f9f4a", s * 3.6, 1.0, D / 2 + .7, .55, .5, .4, 1)
    with k.o("den"):
        tam(k, "#ffe2a8", 0, 1.45, D / 2 + .04, 3.6, 2.7)
    for x in (-1.8, 0, 1.8):
        hop_nhe(k, DEN, x, 1.45, D / 2 + .07, .09, 2.7, .06)
    # vây đứng giữa mặt tiền
    top = H + (3.2 if kieu != 1 else 1.8)
    if kieu == 0:
        for x in (-.9, 0, .9):
            hop_nhe(k, TRANG, x, (3.4 + top) / 2, D / 2 + .5, .28, top - 3.4, 1.3)
        with k.o("sang"):
            for x, c in ((-1.12, neon), (1.12, neon), (-.45, neon2), (.45, neon2)):
                hop_nhe(k, c, x, (3.6 + top) / 2, D / 2 + 1.0, .1, top - 3.8, .1)
    elif kieu == 1:
        khoi_bo(k, "#ffffff", 0, 3.4, D / 2 - .2, 4.4, top - 3.4, 3, 1.4, o="mau")
        with k.o("sang"):
            for i in range(5):
                khoi_bo(k, neon if i % 2 else neon2, 0, top - .4 - i * .5, D / 2 - .2, 4.55, .12, 3.15, 1.45, nap=False)
        for t in range(1, tang):
            o_kinh(k, 0, .6 + t * T + 1.3, D / 2 + 1.33, 2.0, 1.5, 0, .9)
    else:
        for i, h in enumerate((3.2, 2.4, 1.6)):
            for s in ((0,) if i == 0 else (-1, 1)):
                hop_nhe(k, TRANG, s * i * 1.1, H + h / 2 - 1, D / 2 + .15, .9, h + 2, .6)
                with k.o("sang"):
                    hop_nhe(k, neon if i % 2 == 0 else neon2, s * i * 1.1, H + h / 2 - .8, D / 2 + .5, .14, h + 1.4, .1)
    # mái
    hop_nhe(k, XAM, -4.5, H + .6, -2.5, 3, 1.2, 2.4); hop_nhe(k, XAM, 4.6, H + .45, -3, 2.2, .9, 1.8)
    nhe_xong(k, tia=6)


khach_san("ks-bien-a", 3, HONG, XANH, 0)
khach_san("ks-bien-b", 4, XANH, VANG, 1)
khach_san("ks-bien-c", 5, TIM, HONG, 2)

k = Khoi("nha-pho-bien")  # nhà phố thấp có tiệm ở dưới, 11 x 9
khoi_bo(k, "#ffffff", 0, 0, 0, 11, 6.6, 9, 1.2, o="mau")
khoi_bo(k, TRANG, 0, 6.6, 0, 11.4, .35, 9.4, 1.3)
for i in range(4):
    o_kinh(k, -3.9 + i * 2.6, 4.9, 4.53, 1.5, 1.6, 0, .7); o_kinh(k, -3.9 + i * 2.6, 4.9, -4.53, 1.5, 1.6, math.pi, .6)
with k.o("den"):
    for s in (-1, 1):
        tam(k, "#ffe2a8", s * 3.1, 1.5, 4.54, 3.4, 2.2)
hop_nhe(k, DEN, 0, 1.25, 4.5, 1.5, 2.5, .1)
for i in range(11):
    a = -5 + i
    k.them([(a - .5, 3.3, 4.5), (a - .5, 2.75, 6), (a + .5, 2.75, 6), (a + .5, 3.3, 4.5)], [(0, 1, 2, 3)], HONG if i % 2 else TRANG)
    k.them([(a - .5, 3.28, 4.5), (a - .5, 2.73, 6), (a + .5, 2.73, 6), (a + .5, 3.28, 4.5)], [(3, 2, 1, 0)], "#d9c7c0")
with k.o("sang"):
    khoi_bo(k, XANH, 0, 6.42, 0, 11.15, .1, 9.15, 1.25, nap=False)
nhe_xong(k, tia=6)

k = Khoi("nha-bowling")  # 13 x 26, cửa mở ở +z, sàn cao .2; ba làn dọc trục z
with k.o("am"):
    hop_nhe(k, "#4a3f63", 0, .06, 0, 13.4, .16, 26.4, day=True)
    hop_nhe(k, "#7a6a94", 0, .16, 9.6, 12.8, .1, 6.6)
for i in range(3):
    x = -4 + i * 4
    with k.o("am"):
        hop_nhe(k, "#d3a566", x, .17, -2.7, 1.24, .1, 18.4)
    for j in range(-2, 3):
        hop_nhe(k, "#c99a5a", x + j * .22, .222, -2.7, .012, .004, 18.4)
    for s in (-1, 1):
        hop_nhe(k, "#2f2a3a", x + s * .78, .15, -2.7, .3, .08, 18.4)
        with k.o("sang"):
            hop_nhe(k, (HONG, XANH, VANG)[i], x + s * 1.0, .24, -2.7, .06, .06, 18.4)
    for q in range(-3, 4):  # mũi tên ngắm
        k.them([(x + q * .15 - .03, .225, 2.1 - (3 - abs(q)) * .25), (x + q * .15 + .03, .225, 2.1 - (3 - abs(q)) * .25), (x + q * .15, .225, 1.9 - (3 - abs(q)) * .25)], [(0, 1, 2)], DEN)
    with k.o("am"):  # tấm che máy xếp ky
        hop_nhe(k, "#6b4fa0", x, 1.95, -11.0, 3.7, 1.7, .16)
    with k.o("sang"):
        hop_nhe(k, (HONG, XANH, VANG)[i], x, 1.95, -10.9, 2.2, .3, .04)
    with k.o("sang"):
        hop_nhe(k, (HONG, XANH, VANG)[i], x, 1.16, -10.9, 3.6, .07, .06)
for s in (-1, 1):
    with k.o("am"):
        hop_nhe(k, "#4a3c6b", s * 6.6, 2.4, 0, .3, 4.6, 26, day=True)
    with k.o("sang"):
        for y, c in ((1.6, HONG), (3.4, XANH)):
            hop_nhe(k, c, s * 6.42, y, 0, .05, .08, 25)
with k.o("am"):
    hop_nhe(k, "#3d2d5e", 0, 2.4, -12.9, 13.4, 4.6, .3, day=True)
with k.o("mau"):
    hop_nhe(k, "#ffffff", 0, 5.0, 0, 13.8, .7, 26.8, day=True)
hop_nhe(k, "#ffffff", 0, 5.9, 13.2, 11.4, 1.6, .3, day=True)
with k.o("sang"):
    for y, c in ((5.0, HONG), (6.85, XANH)):
        hop_nhe(k, c, 0, y, 13.42, 11.6, .1, .1)
    for i in range(3):
        hop_nhe(k, "#fff0c8", -4 + i * 4, 4.6, 9, 1.6, .06, 1.0, day=True)
for i in range(3):  # máng trả bóng và ghế
    x = -2 + i * 4
    if i < 2:
        hop_nhe(k, "#55506a", x, .5, 8.2, .8, .6, 1.8); hop_nhe(k, DEN, x, .82, 8.2, .6, .06, 1.6)
        for j, c in enumerate((HONG, XANH, VANG, "#4fbf6a")):
            k.cau(c, x, .94, 7.6 + j * .36, .12, .12, .12, 2)
for s in (-1, 1):
    hop_nhe(k, HONG if s > 0 else XANH, s * 5.4, .6, 11.4, 1.0, .5, 2.4); hop_nhe(k, "#3b3352", s * 6.0, 1.0, 11.4, .3, 1.1, 2.4)
nhe_xong(k, tia=4)

k = Khoi("ky-bowling")
k.tien(TRANG, [(0, .025), (.03, .03), (.11, .06), (.17, .055), (.24, .028), (.28, .026), (.33, .033), (.365, .026), (.38, .008)], 12)
k.tien("#d8302f", [(.225, .0325), (.235, .031), (.242, .0298)], 12).tien("#d8302f", [(.255, .0288), (.265, .028), (.272, .0282)], 12)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("bong-bowling")  # tâm ở gốc
with k.o("mau"):
    k.cau("#ffffff", 0, 0, 0, .108, .108, .108, 2)
for x, z in ((-.02, .012), (.02, .012), (0, -.028)):
    k.tru(DEN, x, .102, z, .011, .011, .012, 8)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("quan-game")  # 14 x 10, cửa mở ở +z
with k.o("am"):
    hop_nhe(k, "#3a2f56", 0, .06, 0, 14.4, .16, 10.4, day=True)
for i in range(7):
    for j in range(5):
        if (i + j) % 2:
            with k.o("am"):
                hop_nhe(k, "#574580", -6 + i * 2, .142, -4 + j * 2, 2, .01, 2)
with k.o("am"):
    hop_nhe(k, "#4c3a7a", 0, 2.3, -5.05, 14.2, 4.4, .3, day=True)
for s in (-1, 1):
    with k.o("am"):
        hop_nhe(k, "#45346e", s * 7.05, 2.3, 0, .3, 4.4, 10.2, day=True)
    with k.o("sang"):
        for y, c in ((1.2, TIM), (2.8, HONG)):
            hop_nhe(k, c, s * 6.87, y, 0, .05, .07, 9.8); hop_nhe(k, c, 0, y + .8, -4.87, 13.6, .07, .05)
with k.o("mau"):
    hop_nhe(k, "#ffffff", 0, 4.75, 0, 14.8, .6, 10.8, day=True)
hop_nhe(k, "#ffffff", 0, 5.8, 5.2, 11, 1.7, .3, day=True)
with k.o("sang"):
    for y, c in ((4.9, VANG), (6.75, HONG)):
        hop_nhe(k, c, 0, y, 5.42, 11.4, .1, .1)
    for x in (-4, 0, 4):
        hop_nhe(k, "#d8c8ff", x, 4.4, 0, 1.4, .06, 1.4, day=True)
    # khối gạch xếp hình trang trí trên mái
    for x, y, c in ((-3, 0, HONG), (-2, 0, HONG), (-2, 1, HONG), (-1, 1, HONG), (1.4, 0, XANH), (2.4, 0, XANH), (3.4, 0, XANH), (2.4, 1, XANH)):
        hop_nhe(k, c, x, 7.4 + y, 5.2, .9, .9, .5, day=True)
nhe_xong(k, tia=4)

k = Khoi("may-game")  # tủ game đứng, màn hình hướng +z ở (0, 1.42, .16)
pr = [(-.42, 0), (.42, 0), (.42, .85), (.55, .98), (.2, 1.08), (.08, 1.7), (.34, 1.78), (.3, 2.05), (-.42, 2.05)]
for s in (-1, 1):
    V = [(s * .4, y, z) for z, y in pr]
    with k.o("mau"):
        k.them(V, [tuple(range(len(pr)))[::1 if s < 0 else -1]], "#ffffff")
for (z0, y0), (z1, y1) in zip(pr, pr[1:] + pr[:1]):
    k.them([(-.4, y0, z0), (.4, y0, z0), (.4, y1, z1), (-.4, y1, z1)], [(0, 1, 2, 3)], "#2a2438")
with k.o("sang"):
    tam(k, "#ffe27a", 0, 1.92, .335, .72, .2, 0, 0)
    for s in (-1, 1):
        hop_nhe(k, HONG, s * .4, 1.0, .43, .03, 1.7, .03)
k.tru("#c9c6d4", -.18, 1.1, .38, .012, .012, .14, 6).cau("#e8322f", -.18, 1.19, .38, .035)
for i, c in enumerate(("#ffd23f", "#38d6e8", "#ff5fa8")):
    k.tru(c, .06 + i * .1, 1.05, .4, .03, .03, .04, 8)
hop_nhe(k, DEN, 0, .5, .43, .3, .4, .02)
k.xong(dam=.2, tia=1)

k = Khoi("choi-cuu-ho")
for sx in (-1, 1):
    for sz in (-1, 1):
        k.ong(TRANG, [(sx * 1.35, 0, sz * 1.35), (sx * 1.0, 1.9, sz * 1.0)], .09, 6)
hop_nhe(k, "#ffd23f", 0, 1.95, 0, 3.4, .14, 3.4, day=True)
with k.o("mau"):
    hop_nhe(k, "#ffffff", 0, 3.0, -.3, 2.1, 2.0, 2.0)
hop_nhe(k, DEN, 0, 3.15, .72, 1.5, 1.0, .04); hop_nhe(k, HONG, 0, 4.1, -.1, 2.9, .2, 2.9, day=True); hop_nhe(k, XANH, 0, 4.28, -.1, 2.2, .18, 2.2)
for s in (-1, 1):
    k.ong(TRANG, [(s * 1.6, 2.0, 1.6), (s * 1.6, 2.75, 1.6), (s * 1.6, 2.75, -1.6)], .045, 5)
    k.ong(GO, [(s * .45 , 0, 3.4), (s * .45, 2.0, 1.65)], .06, 5)
for i in range(6):
    hop_nhe(k, GO, 0, .25 + i * .32, 3.2 - i * .28, .9, .06, .2, day=True)
k.ong(XAM, [(1.2, 4.2, -1), (1.2, 5.7, -1)], .03, 5)
k.them([(1.2, 5.65, -1), (2.2, 5.45, -1), (1.2, 5.1, -1)], [(0, 1, 2)], "#e8322f"); k.them([(1.2, 5.65, -1), (2.2, 5.45, -1), (1.2, 5.1, -1)], [(2, 1, 0)], "#e8322f")
k.xong(dam=.25, tia=3)

k = Khoi("du-bien")  # dù và hai ghế nằm
k.tru(TRANG, 0, 1.2, 0, .035, .04, 2.4, 6)
for i in range(10):
    a, b = i * TAU / 10, (i + 1) * TAU / 10
    V = [(0, 2.65, 0), (math.cos(a) * 1.5, 2.1, math.sin(a) * 1.5), (math.cos(b) * 1.5, 2.1, math.sin(b) * 1.5)]
    with k.o("mau" if i % 2 else "goc"):
        k.them(V, [(0, 2, 1)], "#ffffff"); k.them([(x, y - .03, z) for x, y, z in V], [(0, 1, 2)], "#e8e0d8")
for s in (-1, 1):
    with k.o("mau"):
        hop_nhe(k, "#ffffff", s * .95, .34, .3, .62, .08, 1.3); hop_nhe(k, "#ffffff", s * .95, .6, -.6, .62, .08, .8, rx=.7)
    for z in (-.3, .8):
        hop_nhe(k, GO, s * .95, .16, z, .6, .3, .07)
k.xong(dam=.2, tia=2)

k = Khoi("cau-tau-bien")  # một đoạn cầu tàu 10 m theo trục x, mặt sàn y = 0
for i in range(20):
    hop_nhe(k, GO if i % 3 else "#a87446", -4.75 + i * .5, -.08, 0, .46, .16, 5.6, day=True)
for s in (-1, 1):
    k.hop(GO2, 0, -.3, s * 2.2, 10, .28, .24)
    for x in (-3.5, 1.5):
        k.tru(GO2, x, -2.6, s * 2.2, .2, .22, 5, 7)
    for x in (-5, -2.5, 0, 2.5):
        hop_nhe(k, TRANG, x, .55, s * 2.7, .12, 1.1, .12)
    hop_nhe(k, TRANG, 0, 1.08, s * 2.7, 10, .09, .14); hop_nhe(k, TRANG, 0, .6, s * 2.7, 10, .06, .06)
    with k.o("sang"):
        for x in range(-4, 6, 2):
            k.cau((HONG, XANH, VANG)[x % 3], x - .5, 1.22, s * 2.7, .1, .1, .1, 1)
nhe_xong(k, tia=3)

k = Khoi("cot-neon")  # cột đèn bờ biển: hai vòng đèn ống
k.tru(TRANG, 0, 2.6, 0, .07, .12, 5.2, 8).tru(TRANG, 0, .15, 0, .28, .34, .3, 10)
with k.o("sang"):
    k.vanh(HONG, 0, 5.2, 0, .55, .05, canh=20, ngang=5).vanh(XANH, 0, 4.85, 0, .38, .04, canh=18, ngang=5); k.cau("#fff0c8", 0, 5.25, 0, .2, .2, .2, 1)
k.xong(dam=0, tia=2)
xuat("pho-bien", 12)
