"""Sân Gôn Cánh Cò: cờ lỗ gôn, ba cây gậy, túi gậy, bảng lỗ, nhà câu lạc bộ mái lá.

Chạy: python3 gon.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", xam="thep", trang="voi", xanh_la="co", be="hat")
GO, GO2, LA, TRANG, DO, BAC, DEN, KEM, NGOI = "#9a6a3c", "#6e4626", "#c9a45c", "#fffaf0", "#d8302f", "#c9ced6", "#26262e", "#f1e4c4", "#b5482f"

k = Khoi("co-gon")  # cờ cao 2,6 m, gốc ở miệng lỗ; nhuộm màu lá cờ
k.tru(TRANG, 0, 1.3, 0, .022, .026, 2.6, 7)
for y in (.5, 1.1):
    k.tru(DO, 0, y, 0, .027, .027, .22, 7)
with k.o("mau"):
    for s in (1, -1):
        V = [(0, 2.55, 0), (.28, 2.5, .05), (.62, 2.3, -.03), (.28, 2.14, .05), (0, 2.0, 0)]
        k.them(V, [(0, 1, 3, 4), (1, 2, 3)] if s > 0 else [(4, 3, 1, 0), (3, 2, 1)], "#ffffff")
k.cau("#ffcf3f", 0, 2.62, 0, .05, .05, .05, 1)
k.tru("#14301c", 0, .012, 0, .2, .2, .02, 16)
k.xong(dam=.05, tia=1, dat=False)

for ten, dau in (("gay-phat", 0), ("gay-sat", 1), ("gay-gat", 2)):  # tay nắm ở gốc, cán chúc xuống -y dài 1,05 m
    k = Khoi(ten)
    k.ong(DEN, [(0, .06, 0), (0, -.24, 0)], .026, 6)
    k.ong(BAC, [(0, -.24, 0), (0, -1.02, 0)], .013, 5)
    if dau == 0:
        k.cau("#1f3f8a", 0, -1.04, .07, .075, .06, .11, 2).hop("#ffcf3f", 0, -1.04, .165, .05, .05, .01)
    elif dau == 1:
        k.hop(BAC, 0, -1.03, .06, .03, .08, .15)
    else:
        k.hop(BAC, 0, -1.05, .03, .06, .045, .2).hop(DO, 0, -1.024, .03, .01, .01, .19)
    k.xong(dam=.1, tia=1, dat=False)

k = Khoi("tui-gay")
k.tru("#1f5f3a", 0, .45, 0, .17, .15, .8, 10).tru(DEN, 0, .87, 0, .18, .18, .06, 10).tru(DEN, 0, .06, 0, .16, .16, .1, 10)
k.hop("#184a2d", 0, .4, .17, .2, .3, .08)
for i, c in enumerate(("#1f3f8a", BAC, DO, BAC)):
    a = i * TAU / 4 + .4
    x, z = .08 * math.cos(a), .08 * math.sin(a)
    k.ong(BAC, [(x, .85, z), (x * 1.5, 1.22 + .04 * i, z * 1.5)], .012, 4).cau(c, x * 1.6, 1.26 + .04 * i, z * 1.6, .055, .05, .07, 1)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("bang-lo")  # bảng gỗ ở chỗ phát bóng, nhuộm màu mặt bảng
k.ong(GO2, [(-.3, 0, 0), (-.3, 1.05, 0)], .05, 6).ong(GO2, [(.3, 0, 0), (.3, 1.05, 0)], .05, 6)
hop_nhe(k, GO, 0, .72, 0, .9, .5, .08, day=True)
with k.o("mau"):
    k.hop("#ffffff", 0, .72, .046, .76, .36, .01)
k.cau("#ffffff", .22, .72, .07, .07, .07, .05, 1)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("nha-gon")  # nhà câu lạc bộ 12 x 7 m, hiên trước hướng +z
hop_nhe(k, "#8a8f96", 0, .2, 0, 13, .4, 9.4, day=True)
with k.o("tuong"):
    hop_nhe(k, KEM, 0, 1.9, -1.2, 11, 3.0, 5.4, day=True)
k.hop("#7fc4d8", -3.2, 1.8, 1.53, 3.2, 2.0, .06).hop("#7fc4d8", 3.2, 1.8, 1.53, 3.2, 2.0, .06).hop(GO2, 0, 1.6, 1.54, 1.7, 2.4, .08)
for x in (-3.2, 3.2):
    for d in (-1.6, 0, 1.6):
        k.hop(TRANG, x + d, 1.8, 1.58, .1, 2.1, .06)
for x in (-5.8, -2.0, 2.0, 5.8):
    k.tru(GO, x, 1.85, 4.0, .13, .16, 2.9, 8)
k.hop(GO2, 0, 3.35, 4.0, 12.4, .22, .24)
for s in (-1, 1):  # mái hai tầng
    k.them([(-7, 3.3, s * 5.2), (7, 3.3, s * 5.2), (5.2, 5.2, s * .9), (-5.2, 5.2, s * .9)], [(0, 1, 2, 3)] if s > 0 else [(3, 2, 1, 0)], NGOI)
    k.them([(s * 7, 3.3, 5.2), (s * 7, 3.3, -5.2), (s * 5.2, 5.2, -.9), (s * 5.2, 5.2, .9)], [(0, 1, 2, 3)] if s > 0 else [(3, 2, 1, 0)], "#9c3c27")
hop_nhe(k, TRANG, 0, 5.5, 0, 8, .7, 1.5, day=True)
for s in (-1, 1):
    k.them([(-5, 5.8, s * 1.7), (5, 5.8, s * 1.7), (3.8, 6.9, 0), (-3.8, 6.9, 0)], [(0, 1, 2, 3)] if s > 0 else [(3, 2, 1, 0)], NGOI)
    k.them([(s * 5, 5.8, 1.7), (s * 5, 5.8, -1.7), (s * 3.8, 6.9, 0)], [(0, 1, 2)] if s > 0 else [(2, 1, 0)], "#9c3c27")
k.hop("#7a5a3a", 0, 3.28, 0, 13.6, .06, 10)
with k.o("mau"):
    hop_nhe(k, "#ffffff", 0, 3.9, 4.75, 5.4, .9, .16, day=True)
with k.o("den"):
    for x in (-3.9, 0, 3.9):
        k.cau("#ffd98a", x, 3.05, 4.0, .16, .2, .16, 1)
for i in range(3):
    k.hop("#a8adb3", 0, .32 - i * .11, 4.95 + i * .3, 3, .16, .34)
k.xong(dam=.25, tia=2, dat=False)
xuat("gon", 1.0)
