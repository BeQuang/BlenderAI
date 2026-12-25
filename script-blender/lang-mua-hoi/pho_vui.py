"""Góc vui trong phố: bàn cờ tướng bằng đá, quán karaoke Sao Đêm, xe phở gánh.

Chạy: python3 pho_vui.py  (hoặc blender -b -P pho_vui.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *

don_canh()
mac_dinh(nau="go-tron", be="voi", trang="voi", xam="be-tong", tim="voi")
DA, DA2, GO, GO2, DO, TOI, TRANG, VANG, INOX, NGOI = "#b8b4aa", "#9c988e", "#b9834f", "#8a5a34", "#d9303a", "#2b2f3a", "#f6f0e2", "#ffcf3a", "#c5ccd2", "#c25a3a"

k = Khoi("ban-co")  # bàn đá cao 0,78 m, hai ghế đá đối nhau theo trục z
k.tien(DA2, [(0, .42), (.08, .44), (.14, .3), (.6, .24), (.68, .36)], 16)
k.tru(DA, 0, .68, 0, .74, .72, .1, 20)
hop_nhe(k, "#e2bd7a", 0, .8, 0, .78, .05, .86)
for i in range(9):  # kẻ ô bàn cờ
    k.hop(GO2, -.32 + i * .08, .829, 0, .006, .004, .72)
for i in range(10):
    k.hop(GO2, 0, .829, -.36 + i * .08, .64, .004, .006)
k.hop("#e2bd7a", 0, .832, 0, .63, .004, .07)
QUAN = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (8, 0), (1, 2), (7, 2), (0, 3), (2, 3), (4, 3), (6, 3), (8, 3)]
for x, z in QUAN:
    for s, c in ((1, DO), (-1, "#23402f")):
        px, pz = -.32 + x * .08, s * (.36 - z * .08)
        k.tru("#f3dfb4", px, .83, pz, .031, .031, .022, 10)
        k.tru(c, px, .852, pz, .02, .02, .003, 8)
for s in (-1, 1):
    k.tien(DA, [(0, .26), (.1, .29), (.3, .27), (.42, .24), (.44, 0)], 14, tam=(0, s * 1.02))
k.tru(TRANG, .52, .78, .12, .05, .06, .08, 10).tru("#8a5a34", .52, .85, .12, .05, .05, .005, 10)  # chén trà
k.cau("#7a4a34", .5, .86, -.16, .1, .085, .1, 2).ong("#7a4a34", [(.58, .86, -.16), (.66, .9, -.16)], [.02, .012], 5)
nhe_xong(k, dam=.8, tia=20)

k = Khoi("karaoke")  # quán rộng 9, sâu 6, mặt tiền quay về +z
k.hop(TOI, 0, 2.7, 0, 9, 5.4, 6)
k.hop("#3a2f55", 0, 2.6, 3.02, 8.6, 5, .1)
for x in (-2.9, 2.9):
    k.hop("#1a1626", x, 1.5, 3.1, 2, 2.3, .1)
    with k.o("den"):
        k.hop("#ff7ad0" if x < 0 else "#6ad6ff", x, 1.5, 3.17, 1.8, 2.1, .03)
k.hop("#1a1626", 0, 1.25, 3.12, 1.9, 2.5, .1)
k.hop("#8f6bd0", -.46, 1.2, 3.18, .86, 2.3, .05).hop("#8f6bd0", .46, 1.2, 3.18, .86, 2.3, .05)
k.hop(VANG, -.1, 1.2, 3.23, .05, .5, .05).hop(VANG, .1, 1.2, 3.23, .05, .5, .05)
k.hop(DO, 0, .04, 4.3, 2.2, .06, 2.6)
k.hop("#51427a", 0, 2.95, 3.6, 9.2, .18, 1.4)
k.hop("#231a38", 0, 4.25, 3.2, 7, 1.7, .3)
with k.o("sang"):
    for i in range(24):  # bóng đèn chạy quanh bảng hiệu
        a = i / 24
        x, y = (-3.4 + 6.8 * a * 2, 5.02) if a < .5 else (3.4 - 6.8 * (a - .5) * 2, 3.48)
        k.cau((VANG, "#ff6fb0", "#6ad6ff")[i % 3], x, y, 3.42, .09, .09, .09, 1)
    # Micro lớn và nốt nhạc
    k.cau("#ff6fb0", -2.3, 4.5, 3.5, .36, .36, .22, 2)
    k.ong("#ffd9ee", [(-2.3, 4.2, 3.5), (-2, 3.75, 3.5)], [.16, .09], 8)
    for x, y in ((-1, 3.95), (-.35, 4.1), (.6, 3.95), (1.25, 4.1), (2.3, 3.95)):
        k.cau("#6ad6ff" if x < .5 else VANG, x, y, 3.45, .17, .13, .08, 2)
        k.hop("#6ad6ff" if x < .5 else VANG, x + .14, y + .38, 3.45, .05, .72, .05)
    for x in (-.84, 1.42):
        k.hop("#6ad6ff" if x < .5 else VANG, x + .02 - .02, y + .72, 3.45, .7, .08, .05)
for s in (-1, 1):
    k.hop("#ff6fb0", s * 4.52, 2.7, 0, .06, .12, 6).hop("#6ad6ff", s * 4.52, 3.6, 0, .06, .12, 6)
k.hop(INOX, -2.6, 5.7, -1.2, 1.4, .6, 1)
nhe_xong(k, dam=.85, tia=18)

k = Khoi("xe-pho")  # xe phở: tủ kính, nồi nước lèo, mái bạt; người bán đứng ở -z, khách ngồi ở +z
hop_nhe(k, GO, 0, .56, 0, 3.4, .8, .9)
hop_nhe(k, INOX, 0, 1, 0, 3.6, .08, 1.1)
for x in (-1.3, 1.3):
    for s in (-1, 1):
        k.vanh(TOI, x, .26, s * .5, .24, .05, canh=14, ngang=5)
k.tien(INOX, [(1.04, .4), (1.62, .42), (1.64, .46), (1.68, .46), (1.68, .38), (1.6, .37)], 18, tam=(1.05, 0))
k.tru("#c98a3a", 1.05, 1.58, 0, .37, .37, .02, 18)
for a in range(5):  # hành nổi trên nồi nước lèo
    k.cau("#5fae4a", 1.05 + math.cos(a * 1.3) * .2, 1.61, math.sin(a * 1.3) * .2, .05, .015, .03, 1)
for x in (-1.6, .3):  # khung tủ kính
    for z in (-.36, .36):
        k.hop(DO, x, 1.42, z, .06, .8, .06)
k.hop(DO, -.65, 1.83, 0, 2, .06, .84)
k.hop("#e9f6fa", -.65, 1.28, 0, 1.8, .03, .7)
for i in range(4):  # thịt treo, bánh phở
    k.hop("#a8483a", -1.35 + i * .28, 1.62, .05, .18, .3, .06)
for i in range(3):
    k.tien(TRANG, [(1.3, .1), (1.38, .2), (1.4, .2), (1.36, .1)], 12, tam=(-.25 - i * .45, .12))
for x in (-1.7, 1.7):  # cọc mái
    k.tru(GO2, x, 1, -.45, .035, .035, 1.7, 6).tru(GO2, x, 1, .45, .035, .035, 1.5, 6)
n = 9
for i in range(n):  # mái bạt sọc
    x0 = -2 + 4 * i / n
    c = DO if i % 2 == 0 else TRANG
    k.them([(x0, 2.75, -.9), (x0 + 4 / n, 2.75, -.9), (x0 + 4 / n, 2.45, 1.5), (x0, 2.45, 1.5), (x0, 2.25, 1.52), (x0 + 4 / n, 2.25, 1.52), (x0, 2.71, -.9), (x0 + 4 / n, 2.71, -.9), (x0 + 4 / n, 2.41, 1.48), (x0, 2.41, 1.48)], [[0, 3, 2, 1], [3, 4, 5, 2], [6, 7, 8, 9]], c)
with k.o("den"):
    k.cau("#ffe0a0", 0, 2.3, .3, .1, .12, .1, 2)
    k.hop("#fff0c0", 0, 2.62, 1.56, 1.5, .4, .05)
k.hop(DO, 0, 2.62, 1.53, 1.7, .5, .04)
for x in (-1.2, 0, 1.2):  # ghế nhựa
    k.tien("#2f7fd6", [(0, .2), (.4, .16), (.43, .17), (.44, 0)], 10, tam=(x, 1.25))
nhe_xong(k, dam=.8, tia=18)

xuat("pho-vui", cach=8)
