"""Đường Lên Mây: các bậc bay (lá sen, nón, mây, trống, cầu tre, bánh chưng), mâm quay, trạm nghỉ, đảo mây trên đỉnh, Cân Đẩu Vân.

Mặt đứng của mọi bậc nằm ở y = 0. Chạy: python3 duong_may.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", trang="hat", be="hat", xanh_la="la-xanh")
SEN, SEN2, HONG, NON, NON2, TRE, TRE2, DO, VANG, KEM = "#4f9a4a", "#2f7038", "#f08fb0", "#efdca6", "#c9a765", "#b9a24a", "#8f7a30", "#c0282c", "#f2b92e", "#fff6e4"
rng2 = np.random.default_rng(5)


def may(k, r, day, c="#ffffff", c2="#dfe9f5", n=9, y=0.0):
    """Đám mây dẹt: mặt trên phẳng ở y, bụng phồng xuống dưới."""
    k.cau(c, 0, y - day * .5, 0, r * .92, day * .5, r * .92, 2)
    for i in range(n):
        a = i * TAU / n + rng2.random() * .3
        s = r * (.34 + rng2.random() * .12)
        k.cau(c if i % 2 else c2, r * .72 * math.cos(a), y - day * .55 - .04, r * .72 * math.sin(a), s, day * .5, s, 2)


k = Khoi("bac-sen")  # lá sen r = 1,7
k.tru(SEN, 0, -.06, 0, 1.7, 1.5, .12, 20)
for i in range(10):
    a = i * TAU / 10
    k.ong(SEN2, [(.15 * math.cos(a), .012, .15 * math.sin(a)), (1.6 * math.cos(a), .012, 1.6 * math.sin(a))], .025, 3)
k.ong(SEN2, [(0, -.1, 0), (.1, -.8, 0), (-.05, -1.6, .1)], [.12, .09, .03], 6)
for i in range(6):
    a = i * TAU / 6
    k.la(HONG, (1.35 + .06 * math.cos(a), .05, .06 * math.sin(a)), (math.cos(a) * .7, 1, math.sin(a) * .7), .34, .17, None, -.2, dot=2)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("bac-non")  # nón lá úp ngược thành đĩa, r = 1,1
k.tien(NON, [(-.75, .05), (-.4, .6), (-.05, 1.12), (0, 1.1), (0, .02)], 20)
for y, r in ((-.55, .38), (-.35, .69), (-.15, .98)):
    k.vanh(NON2, 0, y, 0, r, .02, canh=20, ngang=3)
k.ong(DO, [(-1, -.05, 0), (-.5, -1.1, 0), (0, -1.4, 0), (.5, -1.1, 0), (1, -.05, 0)], .03, 4)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("bac-may")  # mây tan, r = 1,6
may(k, 1.6, .9)
k.xong(dam=.15, tia=1, dat=False)

k = Khoi("bac-trong")  # trống bật, r = 1,35
k.tien(DO, [(-1.3, .95), (-1.0, 1.22), (-.6, 1.34), (-.2, 1.3), (-.06, 1.24)], 20)
k.tru(KEM, 0, -.05, 0, 1.22, 1.24, .1, 20).tru("#d9b98a", 0, .004, 0, .5, .5, .012, 16)
for y in (-.14, -1.18):
    k.vanh(VANG, 0, y, 0, 1.27 if y > -.5 else 1.08, .06, canh=20, ngang=4)
for i in range(14):
    a = i * TAU / 14
    k.cau(VANG, 1.3 * math.cos(a), -.32, 1.3 * math.sin(a), .05, .05, .05, 1)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("bac-tre")  # cầu tre dọc trục z, 6 x 0,9 m
for i in range(3):
    x = -.3 + i * .3
    k.ong(TRE if i % 2 else TRE2, [(x, -.13, -3), (x, -.13, 3)], .13, 7)
    for z in (-2, -.7, .8, 2.1):
        k.vanh(TRE2, x, -.13, z + i * .15, .135, .018, rx=math.pi / 2, canh=7, ngang=3)
for z in (-2.6, 0, 2.6):
    k.hop("#7a5a2a", 0, -.12, z, .98, .1, .12)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("bac-banh")  # bánh chưng bay 2,8 m
hop_nhe(k, "#4f8f3a", 0, -.42, 0, 2.8, .84, 2.8, day=True, tren=(.97, .97))
for s in (-1, 1):
    k.hop("#e6d9a0", s * .5, .004, 0, .09, .03, 2.74); k.hop("#e6d9a0", 0, .004, s * .5, 2.74, .03, .09)
    for q in (-1, 1):
        k.hop("#e6d9a0", s * .5, -.42, q * 1.4, .09, .84, .04); k.hop("#e6d9a0", q * 1.4, -.42, s * .5, .04, .84, .09)
for s in (-1, 1):
    k.cau("#ffffff", s * 1.0, -.95, 0, .7, .3, .8, 2)
k.xong(dam=.25, tia=1, dat=False)

k = Khoi("bac-mam")  # mâm quay, r = 3,6
k.tru(DO, 0, -.15, 0, 3.6, 3.3, .3, 32).tru(VANG, 0, -.02, 0, 3.0, 3.0, .05, 32).tru("#8a1f22", 0, .0, 0, 2.7, 2.7, .012, 32)
k.tru(VANG, 0, .5, 0, .28, .4, 1.0, 12).cau(VANG, 0, 1.1, 0, .3, .3, .3, 2)
for i in range(8):
    a = i * TAU / 8
    k.la(VANG, (1.0 * math.cos(a), .02, 1.0 * math.sin(a)), (math.cos(a), 0, math.sin(a)), 1.5, .5, None, 0, dot=2)
k.xong(dam=.2, tia=1, dat=False)
k = Khoi("thanh-quet")  # thanh quét dài 3,5 m dọc +z, đuôi rồng
for i in range(7):
    k.ong(DO if i % 2 else VANG, [(0, .38, .3 + i * .45), (0, .38, .78 + i * .45)], .17, 9)
k.cau(VANG, 0, .38, 3.5, .24, .24, .24, 2)
k.xong(dam=.1, tia=1, dat=False)

k = Khoi("tram-may")  # trạm nghỉ 5 m: mây lớn, bốn cọc đèn lồng
may(k, 3.0, 1.5, n=12)
k.tru("#e9dcc0", 0, -.03, 0, 2.3, 2.3, .07, 24)
for sx in (-1, 1):
    k.tru("#7a4526", sx * 2.1, 1.3, 0, .06, .08, 2.6, 7)
    k.ong("#7a4526", [(sx * 2.1, 2.55, 0), (sx * 1.6, 2.7, 0)], .04, 5)
    with k.o("sang"):
        k.cau("#ff5a3a", sx * 1.6, 2.3, 0, .26, .32, .26, 2)
    k.tru(VANG, sx * 1.6, 2.64, 0, .1, .1, .06, 8).tru(VANG, sx * 1.6, 1.96, 0, .1, .1, .06, 8)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("dinh-may")  # đảo mây trên đỉnh, r = 9
may(k, 9.4, 4.2, n=16)
k.tru("#8cc05a", 0, -.08, 0, 8.2, 8.0, .18, 36).tru("#e9dcc0", 0, .02, 0, 4.6, 4.6, .03, 32)
for i in range(9):
    a = i * TAU / 9 + .2
    x, z = 6.9 * math.cos(a), 6.9 * math.sin(a)
    k.cau("#f08fb0" if i % 2 else "#ffd0dc", x, .45, z, .5, .42, .5, 1)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("can-dau-van")  # Cân Đẩu Vân: mây vàng cưỡi được, mũi hướng +z
with k.o("mau"):
    k.cau("#ffffff", 0, .1, 0, .95, .32, 1.35, 3)
    for x, z, r in ((-.6, .6, .5), (.6, .55, .5), (-.75, -.3, .55), (.75, -.35, .55), (0, 1.05, .5), (-.35, -1.0, .5), (.38, -1.05, .48)):
        k.cau("#ffffff", x, .06, z, r, .3, r, 2)
    for s in (-1, 1):
        P = [(s * (.2 + .32 * t * math.cos(5 * t)), .1, -1.5 - .9 * t) for t in np.linspace(0, 1, 8)]
        k.ong("#ffffff", P, list(np.linspace(.3, .05, 8)), 8)
k.xong(dam=.12, tia=1, dat=False)
xuat("duong-may", 1.4)
