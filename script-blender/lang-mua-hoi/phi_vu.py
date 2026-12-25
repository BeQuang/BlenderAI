"""Hầm bí mật của nhóm phi vụ: thùng hàng mở vách trước, bảng ghim kế hoạch, bàn bản đồ.

Chạy: python3 phi_vu.py  rồi  python3 dong_goi.py
"""
from nhe import *
import random

don_canh()
mac_dinh(nau="go-tron", xam="be-tong", vang="vang")
random.seed(7)
XANH, DEN, GO, GO2, DO, GIAY = "#2f6f7f", "#23272e", "#a8713d", "#6f4526", "#e0382e", "#f4ecd6"

k = Khoi("ham-phi-vu")  # thùng dài 7 m theo x, sâu 2,8 m, mặt mở hướng +z
hop_nhe(k, "#4a5158", 0, .08, 0, 7, .16, 2.8)
hop_nhe(k, XANH, 0, 1.5, -1.36, 7, 2.84, .08)
for s in (-1, 1):
    hop_nhe(k, XANH, s * 3.46, 1.5, 0, .08, 2.84, 2.8)
    k.hop("#1f4f5c", s * 3.46, 1.5, 1.38, .14, 2.9, .14)
hop_nhe(k, "#285f6e", 0, 2.94, .1, 7.1, .1, 3.1)
for i in range(18):  # gân tôn
    k.hop("#285f6e", -3.3 + i * .39, 1.5, -1.42, .12, 2.6, .05)
for s in (-1, 1):
    for i in range(6):
        k.hop("#285f6e", s * 3.52, 1.5, -1.1 + i * .44, .05, 2.6, .14)
    # cánh cửa mở dạt sang hai bên
    hop_nhe(k, XANH, s * 4.15, 1.5, 1.75, 1.45, 2.7, .07, ry=s * -.55)
    k.ong("#c9d2d8", [(s * 4.0, .4, 1.88), (s * 4.0, 2.6, 1.88)], .03, 6)
# Bảng ghim
hop_nhe(k, GO2, 0, 1.72, -1.28, 4.3, 1.9, .06)
k.hop("#c9975a", 0, 1.72, -1.24, 4.1, 1.72, .04)
ghim = []
for i, (x, y, w, h, c) in enumerate([(-1.6, 2.2, .5, .38, GIAY), (-1.0, 1.55, .42, .52, "#e8f1f7"), (-1.65, 1.35, .46, .34, "#ffe79a"), (-.2, 2.15, .8, .56, "#bfe0c8"), (.75, 2.25, .4, .5, GIAY), (1.55, 2.1, .56, .42, "#f7c9b8"), (.35, 1.3, .52, .38, "#ffe79a"), (1.15, 1.45, .5, .5, "#e8f1f7"), (1.75, 1.3, .3, .4, GIAY)]):
    k.hop(c, x, y, -1.205, w, h, .015)
    for j in range(3):
        k.hop("#7a6a58", x, y - h * .28 + j * h * .16, -1.195, w * .7, .018, .006)
    if i in (1, 4, 7):  # hình người
        k.cau("#6b4a3a", x, y + h * .18, -1.19, .07, .08, .01, 1).hop("#4a5a7a", x, y - .02, -1.19, .2, .12, .01)
    k.cau(DO, x, y + h / 2 - .03, -1.18, .035, .035, .035, 1)
    ghim.append((x, y + h / 2 - .03, -1.17))
for a, b in ((0, 3), (3, 4), (3, 1), (1, 6), (6, 7), (4, 5), (5, 7), (2, 1), (7, 8)):
    k.ong(DO, [ghim[a], ghim[b]], .011, 4)
# Bàn bản đồ, có mô hình nhà và cờ
hop_nhe(k, GO, 0, .84, .35, 2.5, .08, 1.15)
for x in (-1.1, 1.1):
    for z in (-.1, .8):
        k.hop(GO2, x, .48, z, .08, .66, .08)
k.hop("#dfeccb", 0, .89, .35, 2.1, .02, .9).hop("#8fc9e0", -.6, .903, .2, .7, .01, .35).hop("#f7f4ea", .1, .904, .5, 1.6, .008, .07)
for x, z, h, c in ((.3, .15, .2, "#d9843b"), (.55, .2, .3, "#c9ced6"), (.75, .1, .16, "#d9483b"), (-.1, .68, .12, "#f0c14b")):
    k.hop(c, x, .9 + h / 2, z, .14, h, .14)
for x, z, c in ((-.7, .55, DO), (.85, .6, "#2f7fd6")):
    k.tru(DEN, x, 1.0, z, .008, .008, .22, 5).hop(c, x + .06, 1.07, z, .12, .08, .01)
# Tủ đồ nghề, ghế thùng, vô tuyến cũ
hop_nhe(k, "#8a3f2f", -2.7, .75, -.9, 1.1, 1.2, .6)
for i in range(4):
    k.hop("#c9d2d8", -2.7, .34 + i * .28, -.59, .3, .03, .03)
hop_nhe(k, DEN, 2.75, 1.25, -.95, .8, .6, .5)
hop_nhe(k, GO, 2.75, .56, -.95, 1, .8, .6)
for x, z in ((-1.8, .9), (1.85, .8), (.2, 1.5)):
    hop_nhe(k, "#d9843b", x, .36, z, .42, .4, .42, ry=x)
with k.o("den"):
    k.hop("#6ad6ff", 2.75, 1.27, -.69, .62, .42, .02)
    k.cau("#ffe0a0", 0, 2.35, .3, .16, .1, .16, 2)
    k.cau(DO, 3.3, 3.1, 1.3, .09, .09, .09, 1)
k.tien(DEN, [(2.4, .3), (2.55, .1), (2.6, .04)], 14, tam=(0, .3))
k.tru(DEN, 0, 2.75, .3, .012, .012, .35, 5)
nhe_xong(k, ao=.8, dam=.8, tia=16)
xuat("phi-vu", cach=9)
