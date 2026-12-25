"""Đồ cho các chuyện dọc đường: đĩa bay, đèn trời, bó hoa, chùm bóng bay, hoa gắn xe cưới, vịt con, ngọn lửa, giếng nước nhỏ.

Chạy: python3 su_kien.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", xam="kim-loai", xanh_la="la-xanh")
TRANG, HONG, HONG2, VANG, LA, DO, XAM = "#fffaf0", "#f08fb0", "#e2577f", "#ffc93a", "#4f9a4a", "#c8262c", "#aeb8c6"

k = Khoi("dia-bay")  # rộng 9 m, bụng ở y = 0
k.tien(XAM, [(0, 1.2), (.35, 2.4), (.9, 4.2), (1.2, 4.5), (1.5, 4.2), (1.95, 2.2), (2.05, 1.7)], 32)
k.tru("#7d8798", 0, .1, 0, 1.3, 1.0, .5, 24)
k.vanh("#6b7485", 0, 1.2, 0, 4.45, .16, canh=32, ngang=5)
with k.o("sang"):
    k.tien("#8ff0d8", [(2.0, 1.72), (2.6, 1.55), (3.1, 1.05), (3.35, .45), (3.4, .02)], 24)
    k.tru("#b8ffe8", 0, -.16, 0, .95, .95, .06, 20)
    for i in range(12):
        a = i * TAU / 12
        k.cau(("#ffd23f", "#ff6fae", "#6fd0ff")[i % 3], 3.5 * math.cos(a), .58, 3.5 * math.sin(a), .26, .2, .26, 1)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("den-troi")  # đèn trời giấy, cao 1,1 m
with k.o("sang"):
    k.tien("#d8500f", [(0, .3), (.45, .42), (.85, .42), (1.05, .28), (1.12, .02)], 10)
    k.cau("#fff2b0", 0, .06, 0, .12, .14, .12, 1)
k.vanh("#8a5a2a", 0, 0, 0, .3, .02, canh=10, ngang=3)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("bo-hoa")
k.tien(TRANG, [(-.5, .05), (-.1, .2), (.05, .24)], 10)
k.vanh(DO, 0, -.32, 0, .13, .03, canh=10, ngang=3)
for i in range(9):
    a, r = i * 2.4, .055 * math.sqrt(i) * 1.1
    k.cau((HONG, HONG2, TRANG)[i % 3], r * math.cos(a) * 1.15, .12 + .05 * (i % 2), r * math.sin(a) * 1.15, .1, .09, .1, 1)
for i in range(5):
    a = i * TAU / 5
    k.la(LA, (.18 * math.cos(a), .02, .18 * math.sin(a)), (math.cos(a), .5, math.sin(a)), .22, .1, None, .1, dot=2)
k.xong(dam=.15, tia=1, dat=False)

k = Khoi("chum-bong")  # tay cầm ở y = 0, bóng ở trên
for i, c in enumerate(("#e2574c", "#ffc93a", "#2f8fd6", "#4fae5a", "#f08fb0", "#a45fd0", "#ff8a3c")):
    a = i * TAU / 6
    r = 0 if i == 6 else .52
    x, z, y = r * math.cos(a), r * math.sin(a), 1.9 + .28 * (i % 2) + (.35 if i == 6 else 0)
    k.cau(c, x, y, z, .3, .36, .3, 2)
    k.ong("#e8e2d4", [(x, y - .36, z), (x * .3, y * .5, z * .3), (0, 0, 0)], .012, 3)
k.xong(dam=.1, tia=1, dat=False)

k = Khoi("hoa-xe")  # vòng hoa đặt trên nóc và nơ trước mũi xe con
for i in range(16):
    a = i * TAU / 16
    k.cau((HONG, TRANG, HONG2, TRANG)[i % 4], .5 * math.cos(a), 1.62, .62 * math.sin(a) - .2, .13, .11, .13, 1)
for s in (-1, 1):
    k.ong(DO, [(0, 1.0, 2.0), (s * .45, 1.02, 1.3), (s * .72, 1.35, .75)], .03, 4)
    k.la(DO, (0, 1.02, 2.02), (s, .35, .1), .42, .3, None, .1, dot=2); k.la(DO, (0, 1.02, 2.02), (s, .35, -.1), .42, .3, None, .1, dot=2)
k.cau(VANG, 0, 1.04, 2.03, .08, .08, .08, 1)
for i in range(5):
    k.ong("#c9ccd2", [((i - 2) * .22, .35, -2.15), ((i - 2) * .26, .12, -2.7 - .12 * (i % 2))], .012, 3).tru("#c9ccd2", (i - 2) * .26, .12, -2.78 - .12 * (i % 2), .06, .06, .14, 7)
k.xong(dam=.15, tia=1, dat=False)

k = Khoi("vit-con")  # vịt con cao 0,45 m, mỏ hướng +z
k.cau("#ffe14d", 0, .2, -.02, .15, .13, .2, 2).cau("#ffe98a", 0, .38, .13, .105, .1, .105, 2)
k.la("#ff9a2e", (0, .36, .21), (0, -.1, 1), .1, .09, None, 0, dot=2)
k.hop("#ff9a2e", 0, .36, .26, .08, .025, .09)
for s in (-1, 1):
    k.cau("#1b1b22", s * .055, .41, .215, .016, .018, .012, 1).cau("#f2c92e", s * .14, .22, -.03, .035, .08, .13, 1)
    k.hop("#ff9a2e", s * .06, .015, .02, .06, .03, .11).ong("#ff9a2e", [(s * .06, .02, 0), (s * .06, .11, 0)], .014, 4)
k.la("#f2c92e", (0, .24, -.19), (0, .6, -1), .12, .1, None, .1, dot=2)
k.xong(dam=.15, tia=1, dat=False)

k = Khoi("ngon-lua")  # cụm lưỡi lửa hoạt hình cao 1,6 m
def luoi(c, x, z, r, h, nx=0.0, nz=0.0):
    k.ong(c, [(x, 0, z), (x * 1.15, h * .28, z * 1.15), (x * .9 + nx * .5, h * .62, z * .9 + nz * .5), (x * .7 + nx, h, z * .7 + nz)], [r * .8, r, r * .55, .01], 7)
with k.o("sang"):
    for i in range(6):
        a = i * TAU / 6
        luoi("#e8471a" if i % 2 else "#ff6a1f", .42 * math.cos(a), .42 * math.sin(a), .2, .85 + .35 * (i % 3) / 2, .1 * math.sin(a * 2), .12 * math.cos(a * 3))
    for i in range(3):
        a = i * TAU / 3 + .5
        luoi("#ff9a2e", .2 * math.cos(a), .2 * math.sin(a), .2, 1.25 + .15 * i, .12, -.06)
    luoi("#ffd23f", 0, 0, .3, 1.6, -.08, .06)
for i in range(4):
    a = i * TAU / 4
    k.ong("#4a2f1c", [(.6 * math.cos(a), .05, .6 * math.sin(a)), (-.3 * math.cos(a), .16, -.3 * math.sin(a))], .06, 5)
k.xong(dam=0, tia=1, dat=False)
xuat("su-kien", .7)
