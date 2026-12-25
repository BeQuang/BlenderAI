"""Bộ mảnh ghép cho Bãi Đất Trống: vách, cửa, sàn, cầu thang, mái, cột, khối, nệm nhún, giàn pháo bông.

Mảnh nào cũng theo lưới 1,5 m, vách rộng 3 m cao 3 m, chân ở y = 0 để chồng tầng khớp nhau.
Chạy: python3 xay.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go", be="go", trang="voi", xam="be-tong", do="gach")
GO, GO2, KEM, SAT, KINH = "#8a5a34", "#b07a48", "#fff3d9", "#5b6474", "#bfe3ee"
D = .18


def vien(k, w=3.0, cao=3.0):
    """Nẹp gỗ chân tường và đầu tường."""
    k.hop(GO, 0, .09, 0, w, .18, D + .05); k.hop(GO, 0, cao - .07, 0, w, .14, D + .05)


k = Khoi("x-tuong")
with k.o("tuong"):
    k.hop("#ffffff", 0, 1.5, 0, 3, 3, D)
vien(k)
k.xong(dam=.12, tia=2, dat=False)

k = Khoi("x-tuong-cua")
with k.o("tuong"):
    for s in (-1, 1):
        k.hop("#ffffff", s * 1.075, 1.5, 0, .85, 3, D)
    k.hop("#ffffff", 0, 2.68, 0, 1.3, .64, D)
k.hop(GO, 0, 2.93, 0, 3, .14, D + .05)
for s in (-1, 1):
    k.hop(GO, s * 1.075, .09, 0, .85, .18, D + .05); k.hop(GO, s * .68, 1.18, 0, .1, 2.36, D + .08)
k.hop(GO, 0, 2.38, 0, 1.46, .1, D + .08)
k.xong(dam=.12, tia=2, dat=False)

k = Khoi("x-tuong-so")
with k.o("tuong"):
    for s in (-1, 1):
        k.hop("#ffffff", s * 1.1, 1.5, 0, .8, 3, D)
    k.hop("#ffffff", 0, .5, 0, 1.4, 1.0, D); k.hop("#ffffff", 0, 2.65, 0, 1.4, .7, D)
vien(k)
with k.o("den"):
    k.hop("#ffd98a", 0, 1.65, 0, 1.4, 1.3, .04)
for x in (-.7, 0, .7):
    k.hop(GO, x, 1.65, 0, .07, 1.36, D + .06)
for y in (1.0, 1.65, 2.3):
    k.hop(GO, 0, y, 0, 1.5, .07, D + .06)
k.xong(dam=.12, tia=2, dat=False)

k = Khoi("x-san")
with k.o("mau"):
    for i in range(6):
        k.hop(("#ffffff", "#ece6da")[i % 2], -1.25 + i * .5, .09, 0, .49, .18, 3)
k.xong(dam=.12, tia=1, dat=False)

k = Khoi("x-thang")  # đi lên về phía +z, độ cong khớp với sàn dốc trong game
for i in range(12):
    z0 = i / 12
    y = 3 * ((i + 1) / 12) ** 1.35
    k.hop(GO2, 0, y - .06, -1.5 + (z0 + 1 / 24) * 3, 1.4, .12, .3)
for s in (-1, 1):
    k.ong(GO, [(s * .72, 3 * (t / 8) ** 1.35 - .02, -1.5 + t / 8 * 3) for t in range(9)], .08, 6)
    with k.o("mau"):
        k.ong("#ffffff", [(s * .72, 3 * (t / 8) ** 1.35 + .85, -1.5 + t / 8 * 3) for t in range(9)], .05, 6)
    for t in range(0, 9, 2):
        k.tru(GO, s * .72, 3 * (t / 8) ** 1.35 + .42, -1.5 + t / 8 * 3, .03, .03, .86, 6)
k.xong(dam=.15, tia=2, dat=False)

k = Khoi("x-mai")  # nửa mái ngói: thấp ở -z, cao ở +z
for i in range(8):
    t = i / 8
    with k.o("mau"):
        k.hop(("#ffffff", "#e2dcd2")[i % 2], 0, .12 + t * 1.6 + .1, -1.62 + (t + 1 / 16) * 3.2, 3.2, .1, .5, rx=-math.atan(.5))
        for j in range(8):
            k.cau("#ffffff", -1.4 + j * .4, .12 + t * 1.6 + .15, -1.62 + (t + .02) * 3.2, .16, .07, .1, 1)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("x-chop")  # mái chóp vuông 3 x 3
with k.o("mau"):
    for i in range(6):
        r0, r1 = 1.75 * (1 - i / 6), 1.75 * (1 - (i + 1.15) / 6)
        for a in range(4):
            q = a * math.pi / 2
            P = [(-r0, i * .32, r0), (r0, i * .32, r0), (max(r1, .02), i * .32 + .36, max(r1, .02)), (-max(r1, .02), i * .32 + .36, max(r1, .02))]
            V, c = [(x * math.cos(q) + z * math.sin(q), y, -x * math.sin(q) + z * math.cos(q)) for x, y, z in P], ("#ffffff", "#e2dcd2")[i % 2]
            k.them(V, [(0, 1, 2, 3)], c); k.them([(x, y - .02, z) for x, y, z in V], [(3, 2, 1, 0)], c)
k.cau("#ffc93a", 0, 2.1, 0, .16, .2, .16, 2)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("x-cot")
with k.o("mau"):
    k.tru("#ffffff", 0, 1.5, 0, .15, .17, 2.7, 14)
k.tru(KEM, 0, .1, 0, .26, .3, .2, 14).tru(KEM, 0, 2.9, 0, .3, .22, .2, 14)
k.xong(dam=.12, tia=1, dat=False)

k = Khoi("x-lan-can")
with k.o("mau"):
    k.hop("#ffffff", 0, .95, 0, 3, .1, .12)
k.hop(GO, 0, .14, 0, 3, .08, .1)
for i in range(11):
    k.tru(KEM, -1.4 + i * .28, .53, 0, .035, .045, .76, 7)
for s in (-1, 1):
    k.hop(GO, s * 1.44, .52, 0, .12, 1.04, .14)
k.xong(dam=.12, tia=1, dat=False)

k = Khoi("x-khoi")
with k.o("mau"):
    k.hop("#ffffff", 0, .5, 0, .98, .98, .98)
for s in (-1, 1):
    for t in (-1, 1):
        k.hop(KEM, s * .47, .5, t * .47, .08, 1.0, .08); k.hop(KEM, 0, .5 + s * .47, t * .47, 1.0, .08, .08); k.hop(KEM, s * .47, .5 + t * .47, 0, .08, .08, 1.0)
k.xong(dam=.12, tia=1, dat=False)

k = Khoi("x-nem")  # nệm nhún
k.vanh(SAT, 0, .42, 0, 1.15, .07, canh=28, ngang=7)
with k.o("mau"):
    k.vanh("#ffffff", 0, .46, 0, 1.02, .12, canh=28, ngang=6)
k.tru("#23252e", 0, .43, 0, .95, .95, .03, 28)
for i in range(3):
    k.vanh(("#ffd23f", "#ef7fa6", "#6fd0e8")[i], 0, .45, 0, .75 - i * .26, .025, canh=24, ngang=4)
for i in range(6):
    a = i * TAU / 6
    k.ong(SAT, [(1.1 * math.cos(a), .4, 1.1 * math.sin(a)), (1.22 * math.cos(a), .02, 1.22 * math.sin(a))], .045, 6)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("x-phao")  # giàn pháo bông
k.hop(GO, 0, .18, 0, 1.5, .36, .7)
for i in range(5):
    x = -.56 + i * .28
    k.tru(("#d8362f", "#ffd23f", "#2f8fb8", "#3f9f4a", "#b04fc0")[i], x, .72, 0, .11, .11, .8, 12); k.tru(KEM, x, 1.0, 0, .117, .117, .08, 12); k.tru("#23252e", x, 1.125, 0, .08, .08, .02, 12)
with k.o("mau"):
    k.hop("#ffffff", 0, .2, .36, 1.3, .22, .03)
k.xong(dam=.15, tia=1, dat=False)

k = Khoi("x-bang")  # bảng tên khu đất
for s in (-1, 1):
    k.tru(GO, s * .95, 1.1, 0, .08, .1, 2.2, 8)
with k.o("mau"):
    k.hop("#ffffff", 0, 1.65, .03, 2.1, .95, .08)
k.hop(GO, 0, 1.65, 0, 2.26, 1.1, .06)
for i, w in enumerate((1.5, 1.1, 1.3)):
    k.hop(GO, 0, 1.92 - i * .26, .08, w, .09, .02)
k.tien("#d8362f", [(2.25, 1.35), (2.32, 1.3), (2.62, .05)], 4)
k.xong(dam=.2, tia=2)
xuat("xay", 1.4)
