"""Tranh Quà Noel: xe tuần lộc bay rải quà, hộp quà thả dù, quà vàng, cục than, kẹo gậy.

Chạy: python3 noel.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="long", do="vai", trang="vai", xanh_la="vai")
DO, DO2, KEM, VANG, NAU, NAU2, THAN = "#d92b3a", "#a81c2a", "#fff6e4", "#f2b92e", "#8a5a34", "#6b4226", "#2a2a32"


def hop_qua(k, c, no, r=.42):
    hop_nhe(k, c, 0, r, 0, r * 2, r * 1.8, r * 2)
    hop_nhe(k, c, 0, r * 1.98, 0, r * 2.2, r * .34, r * 2.2)
    return k


k = Khoi("qua-noel")
with k.o("mau"):
    hop_qua(k, "#ffffff", KEM)
for a in (0, math.pi / 2):
    hop_nhe(k, KEM, 0, .43, 0, .17, .79, .875, ry=a); hop_nhe(k, KEM, 0, .84, 0, .17, .15, .945, ry=a)
for s in (-1, 1):
    k.ong(KEM, [(0, .92, 0), (s * .2, 1.12, .02), (s * .3, 1.0, 0), (0, .92, 0)], .05, 6)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("qua-vang")  # quà vàng có ngôi sao
with k.o("sang"):
    hop_qua(k, "#ffd23f", DO)
for a in (0, math.pi / 2):
    hop_nhe(k, DO, 0, .43, 0, .17, .79, .875, ry=a); hop_nhe(k, DO, 0, .84, 0, .17, .15, .945, ry=a)
with k.o("sang"):
    for i in range(5):
        a = i * TAU / 5 + math.pi / 2
        k.ong("#fff0a8", [(0, 1.28, 0), (.3 * math.cos(a), 1.28 + .3 * math.sin(a), 0)], [.12, .02], 5)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("cuc-than")  # than cho đứa nào giành quà
for x, y, z, r in ((0, .3, 0, .36), (.3, .22, .1, .24), (-.26, .2, .14, .22), (.02, .22, -.28, .24)):
    k.cau(THAN, x, y, z, r, r * .85, r, 1, lech=.05)
k.cau("#5a5a6a", .1, .52, .12, .1, .05, .08, 1)
k.xong(dam=.3, tia=1, dat=False)

k = Khoi("du-qua")  # dù nhỏ sọc, gốc ở mặt hộp quà
for i in range(8):
    a, b = i * TAU / 8, (i + 1) * TAU / 8
    P = lambda t, r, y: (r * math.cos(t), y, r * math.sin(t))
    c = DO if i % 2 else KEM
    V = [P(a, .95, 1.7), P(b, .95, 1.7), P(b, .6, 2.2), P(a, .6, 2.2), (0, 2.38, 0)]
    k.them(V, [[3, 2, 1, 0], [4, 2, 3]], c)
    k.them([(x, y - .02, z) for x, y, z in V], [[0, 1, 2, 3], [3, 2, 4]], c)
    if i % 2 == 0:
        k.ong("#ffffff", [P(a, .95, 1.7), (0, .9, 0)], .012, 3)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("tuan-loc")  # tuần lộc đang phi, mặt hướng +z, chân rời sàn
k.cau(NAU, 0, 1.0, 0, .3, .32, .62, 2)
k.cau("#c9a27a", 0, .9, .1, .24, .24, .5, 2)
k.ong(NAU, [(0, 1.1, .45), (0, 1.45, .72)], [.2, .14], 8)
k.cau(NAU, 0, 1.58, .86, .17, .18, .28, 2).cau("#c9a27a", 0, 1.5, 1.08, .1, .1, .12, 1)
with k.o("sang"):
    k.cau("#ff3a3a", 0, 1.54, 1.2, .065, .065, .065, 1)
for s in (-1, 1):
    k.cau(THAN, s * .14, 1.64, .98, .035, .045, .035, 1)
    k.cau(NAU2, s * .24, 1.68, .74, .1, .05, .04, 1)
    k.ong(KEM, [(s * .08, 1.72, .78), (s * .24, 2.0, .7), (s * .26, 2.3, .8)], [.035, .028, .02], 5)
    k.ong(KEM, [(s * .2, 1.93, .72), (s * .38, 2.1, .84)], [.025, .015], 4)
    k.ong(NAU, [(s * .16, .85, .42), (s * .17, .6, .85), (s * .17, .38, .72)], [.09, .06, .05], 6)
    k.ong(NAU, [(s * .16, .85, -.42), (s * .17, .55, -.8), (s * .17, .3, -1.05)], [.1, .06, .05], 6)
k.cau(KEM, 0, 1.18, -.64, .09, .11, .09, 1)
k.vanh(DO, 0, 1.22, .55, .2, .04, rx=1.0, canh=12, ngang=4)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("xe-qua")  # xe trượt chở bao quà
hop_nhe(k, DO, 0, .62, -.1, 1.5, .5, 2.4, day=True, tren=(1.12, 1.06)); hop_nhe(k, DO2, 0, 1.12, -1.15, 1.6, .7, .16, rx=-.2)
k.ong(DO, [(-.8, .9, 1.1), (0, 1.15, 1.45), (.8, .9, 1.1)], .16, 8)
for s in (-1, 1):
    k.ong(VANG, [(s * .72, .16, -1.4), (s * .72, .14, .9), (s * .72, .3, 1.5), (s * .72, .72, 1.75), (s * .72, .85, 1.5)], .055, 6)
    for z in (-.9, .6):
        k.ong(VANG, [(s * .72, .15, z), (s * .66, .5, z)], .045, 5)
    k.ong(VANG, [(s * .84, .9, -1.2), (s * .84, .9, 1.1)], .05, 5)
k.cau("#7a4a2a", 0, 1.35, -.75, .68, .72, .6, 2).ong("#7a4a2a", [(0, 1.85, -.75), (0, 2.12, -.8)], [.3, .38], 10)
for x, y, z, c in ((-.3, 2.1, -.7, "#3f9f5a"), (.25, 2.15, -.85, "#2f8fd6"), (0, 2.25, -.6, VANG)):
    hop_nhe(k, c, x, y, z, .34, .34, .34, ry=x * 3)
k.xong(dam=.25, tia=1, dat=False)

k = Khoi("keo-gay")  # kẹo gậy cao 2,6 m
P = [(0, y, 0) for y in np.linspace(0, 1.9, 9)] + [(.42 - .42 * math.cos(a), 1.9 + .42 * math.sin(a), 0) for a in np.linspace(.35, math.pi + .2, 8)]
for i in range(len(P) - 1):
    k.ong(DO if i % 2 else KEM, [P[i], P[i + 1]], .13, 8)
nhe_xong(k, dam=.2, tia=4)
xuat("noel", 1.4)
