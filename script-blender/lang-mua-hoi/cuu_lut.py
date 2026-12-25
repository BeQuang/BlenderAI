"""Đồ nghề mùa nước nổi: xuồng cứu hộ, bè cứu hộ, thùng mì, khúc gỗ trôi.

Chạy: python3 cuu_lut.py  rồi  python3 dong_goi.py
"""
from xe_co_khuon import *

don_canh()
mac_dinh(nau="go", be="vai", xam="kim-loai")
CAM, VANG, GO, GO2, TRANG, DO = "#f2701d", "#ffcf3f", "#a8713d", "#6f4526", "#f7f4ea", "#d9382e"

k = Khoi("xuong-cuu-ho")  # xuồng hơi có máy, mũi hướng +z, dài 5 m, mặt sàn cao 0,35 m
for s in (1, -1):  # hai phao hông chụm ở mũi
    with k.o("mau"):
        k.ong("#ffffff", [(s * .92, .38, -2.4), (s * .95, .38, -.6), (s * .92, .4, 1), (s * .62, .52, 2), (0, .66, 2.55)], [.3, .33, .33, .3, .26], 12)
    k.ong(TRANG, [(s * 1.22, .42, -2.2), (s * 1.25, .42, -.6), (s * 1.21, .44, 1), (s * .86, .58, 1.98)], .035, 6)  # dây bám
    for z in (-1.8, -.9, 0, .9):
        k.vanh(DEN, s * .94, .38, z, .335, .025, rx=0, canh=14, ngang=5)
vo(k, "#3a4048", [(-2.3, .7, .05, .32), (0, .8, .0, .32), (1.4, .66, .05, .34), (2.2, .2, .3, .5)], 3, 14)
hop_nhe(k, "#565e68", 0, .34, -.3, 1.36, .05, 3.8, day=True)
for z in (-1.25, -.1, .95):  # băng ghế
    hop_nhe(k, CAM if z > -1 else "#3a4048", 0, .6, z, 1.3, .1, .36, day=True)
hop_nhe(k, DEN, 0, .78, -2.55, .42, .62, .4, day=True)
hop_nhe(k, TRANG, 0, 1.02, -2.55, .38, .1, .36, day=True)
k.ong(DEN, [(0, .9, -2.35), (.08, .95, -1.85)], .035, 6)
k.tru(DEN, 0, .2, -2.6, .06, .06, .9, 8)
k.vanh(DO, 0, .72, 1.75, .26, .08, canh=16, ngang=7)
for a in range(4):
    t = a * math.pi / 2 + .4
    k.cau(TRANG, .26 * math.cos(t), .72 + .26 * math.sin(t), 1.75, .1, .1, .1, 1)
k.tru(DEN, -.6, .95, -2.2, .025, .025, 1.3, 6)
with k.o("den"):
    k.cau("#ffb52e", -.6, 1.68, -2.2, .1, .1, .1, 1)
    k.cau("#fff6d8", 0, .82, 2.5, .12, .1, .08, 1)
hoan(k, dat=False)

k = Khoi("be-cuu-ho")  # bè nổi 11 x 9 m, mặt bè cao 0,55 m so với mặt nước
for x in (-4.4, -1.5, 1.5, 4.4):
    for z in (-3.4, 0, 3.4):
        k.tien("#2f6fae", [(-.45, .42), (-.4, .5), (.33, .5), (.38, .42)], 14, tam=(x, z))
hop_nhe(k, GO, 0, .46, 0, 11, .18, 9)
for i in range(11):
    k.hop("#8f5c30" if i % 2 else "#b98249", -5 + i, .56, 0, .92, .03, 8.8)
for x in (-5.4, 5.4):  # lan can, chừa phía trước và sau cho xuồng cập
    for z in (-4.2, -1.4, 1.4, 4.2):
        k.tru(GO2, x, 1, z, .06, .06, .9, 8)
    k.ong(CAM, [(x, 1.42, -4.2), (x, 1.42, 4.2)], .05, 8)
    for z in (-2.8, 2.8):
        k.vanh(CAM, x * 1.012, 1.02, z, .3, .09, ry=math.pi / 2, canh=16, ngang=7)
for x in (-3.1, 3.1):  # cột lều
    for z in (-2.3, 2.3):
        k.tru(TRANG, x, 1.8, z, .06, .06, 2.5, 8)
for s in (1, -1):  # mái lều hai mái, sọc cam trắng
    for i in range(6):
        x0 = -3.4 + i * 6.8 / 6
        k.them([(x0, 4.1, 0), (x0 + 6.8 / 6, 4.1, 0), (x0 + 6.8 / 6, 2.95, s * 2.8), (x0, 2.95, s * 2.8), (x0, 4.06, 0), (x0 + 6.8 / 6, 4.06, 0), (x0 + 6.8 / 6, 2.91, s * 2.8), (x0, 2.91, s * 2.8)],
               [[0, 1, 2, 3] if s < 0 else [3, 2, 1, 0], [7, 6, 5, 4] if s < 0 else [4, 5, 6, 7]], CAM if i % 2 == 0 else TRANG)
hop_nhe(k, "#c98f4e", -1.6, 1.0, -1.4, 2.4, .08, .9)  # bàn, thùng thuốc, nồi cháo
for x in (-2.6, -.6):
    k.hop(GO2, x, .78, -1.4, .08, .44, .7)
hop_nhe(k, TRANG, -2.2, 1.2, -1.4, .5, .34, .36)
k.hop("#2f9f5a", -2.2, 1.2, -1.21, .22, .07, .02).hop("#2f9f5a", -2.2, 1.2, -1.21, .07, .22, .02)
k.tien("#c9d2d8", [(1.04, .24), (1.4, .26), (1.42, .28), (1.38, .24), (1.36, 0)], 14, tam=(-1.1, -1.4))
for i, (x, z) in enumerate([(1.4, -1.6), (2.1, -1.7), (1.75, -1.1), (2.5, -1.15)]):  # thùng mì
    hop_nhe(k, "#c79a5e", x, .78 + (.42 if i == 2 else 0), z if i != 2 else -1.6, .6, .42, .44, ry=i * .2)
    k.hop(DO, x, .78 + (.42 if i == 2 else 0), (z if i != 2 else -1.6), .3, .435, .2)
for i in range(3):  # chiếu và chăn
    hop_nhe(k, ("#e88aa8", "#6fb8c9", "#ffd98a")[i], 1.9, .62 + i * .02, .9 + i * .8, 1.6, .06, .6, ry=.05 * i)
k.tru(TRANG, 4.6, 3, -3.6, .07, .07, 5, 10)  # cột cờ báo
k.them([(4.66, 5.4, -3.6), (6.4, 5.25, -3.4), (6.4, 4.45, -3.4), (4.66, 4.5, -3.6)], [[0, 1, 2, 3]], CAM)
k.them([(4.66, 5.4, -3.61), (6.4, 5.25, -3.41), (6.4, 4.45, -3.41), (4.66, 4.5, -3.61)], [[3, 2, 1, 0]], CAM)
with k.o("den"):
    for x in (-3.1, 3.1):
        k.cau("#ffe0a0", x, 3.0, 2.5, .14, .18, .14, 2)
    k.cau("#ffb52e", 4.6, 5.62, -3.6, .16, .16, .16, 2)
nhe_xong(k, ao=.8, dam=.7, tia=14, dat=False)

k = Khoi("thung-mi")  # thùng mì tiếp tế có dù nhỏ
hop_nhe(k, "#c79a5e", 0, .22, 0, .6, .42, .44)
k.hop(DO, 0, .22, 0, .3, .43, .45).hop(VANG, 0, .22, 0, .2, .2, .46)
nhe_xong(k, ao=.5, dam=.5, dat=False)

k = Khoi("go-troi")  # khúc gỗ trôi, dài 3,4 m theo trục x
k.ong("#6f4a2c", [(-1.7, .06, 0), (-.4, .12, .06), (.8, .08, -.04), (1.7, .1, .05)], [.24, .29, .27, .2], 10)
k.ong("#6f4a2c", [(.5, .2, 0), (.8, .7, .3), (.75, 1.0, .45)], [.09, .06, .03], 7)
k.ong("#6f4a2c", [(-.8, .2, 0), (-1.1, .55, -.3)], [.08, .04], 7)
for x, y, z in ((.8, 1.02, .5), (.65, .95, .35), (-1.15, .6, -.32)):
    k.cau("#5f9f3f", x, y, z, .2, .12, .16, 1)
k.cau("#d8b98a", 1.74, .1, .05, .03, .17, .17, 1)
nhe_xong(k, ao=.5, dam=.6, dat=False)

xuat("cuu-lut", cach=12)
