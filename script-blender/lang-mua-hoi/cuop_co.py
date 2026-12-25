"""Công viên Té Nước: cổng hơi, tường hơi, trụ hơi, dưa hấu, chồng phao, tháp xô nước, cờ, đế cờ, rào phao.

Chạy: python3 cuop_co.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", be="vai", trang="vai", xam="kim-loai")
TRANG, XANH, XANH2, VANG, HONG, CAM, SAT, LA, LA2, DO = "#f7fbff", "#2fb8d6", "#1b7fa8", "#ffd23f", "#ff7fb4", "#ff8a3d", "#66727c", "#3f9f4a", "#1f6a35", "#e8443a"

k = Khoi("cong-te-nuoc")  # cổng hơi rộng 7 m, sọc trắng xanh, giọt nước trên đỉnh
A = [(3.4 * math.cos(a), .2 + 4.4 * math.sin(a) ** .8, 0) for a in np.linspace(.02, math.pi - .02, 15)]
for i in range(14):
    k.ong((XANH, TRANG)[i % 2], [A[i], A[i + 1]], .52, 10)
for x, y, z in A:
    k.cau(XANH2 if x else VANG, x, y, z, .54, .54, .54, 2)
k.tien(XANH, [(6.75, 0), (6.3, .16), (5.75, .42), (5.4, .5), (5.05, .36), (4.9, 0)], 14)
k.hop(VANG, 0, 3.55, .1, 4.2, .95, .2); k.hop(DO, 0, 3.55, .16, 3.95, .7, .14)
for i in range(6):
    k.hop(TRANG, -1.5 + i * .6, 3.55, .24, .38, .42 if i % 2 else .5, .05)
for s in (-1, 1):
    k.tru(SAT, s * 3.4, .1, 0, .75, .8, .2, 12)
k.xong(dam=.35, tia=2)

k = Khoi("cc-tuong")  # tường hơi dài 4 m theo trục x, cao 1,5 m
for i in range(3):
    with k.o("mau") if i != 1 else k.o("tuong"):
        k.ong(TRANG, [(-1.85, .3 + i * .46, 0), (1.85, .3 + i * .46, 0)], .34 - i * .03, 10)
        for s in (-1, 1):
            k.cau(TRANG, s * 1.85, .3 + i * .46, 0, .16, .33 - i * .03, .33 - i * .03, 2)
for s in (-1.2, 0, 1.2):
    k.hop(VANG, s, .75, 0, .12, 1.5, .74)
k.xong(dam=.4, tia=2)

k = Khoi("cc-tru")  # trụ hơi cao 2,1 m
with k.o("mau"):
    k.tien(TRANG, [(2.2, 0), (2.16, .5), (1.95, .78), (1.5, .82), (.4, .82), (.1, .9), (0, .7)], 16)
for y in (.55, 1.05, 1.55):
    k.vanh(TRANG, 0, y, 0, .82, .1, canh=16, ngang=6)
k.xong(dam=.4, tia=2)

k = Khoi("cc-dua")  # quả dưa hấu khổng lồ cắt một miếng
k.cau(LA, 0, 1.3, 0, 1.55, 1.35, 1.45, 3)
for i in range(8):
    a = i * TAU / 8 + .2
    P = [(1.57 * math.sin(t) * math.cos(a + .1 * math.sin(t * 5)), 1.3 + 1.37 * math.cos(t), 1.47 * math.sin(t) * math.sin(a + .1 * math.sin(t * 5))) for t in np.linspace(.12, math.pi - .5, 9)]
    k.ong(LA2, P, [.03, .08, .11, .13, .13, .13, .11, .08, .04], 5)
k.ong(LA2, [(0, 2.6, 0), (.05, 2.9, .06), (.25, 3.05, .1)], .07, 6)
k.xong(dam=.35, tia=2)

k = Khoi("cc-phao")  # chồng phao bơi
for i, (c, r) in enumerate(((HONG, 1.05), (VANG, .98), (XANH, 1.02), (CAM, .9))):
    k.vanh(c, .05 * (i % 2), .26 + i * .47, .04 * (i % 3), r * .7, .29, canh=18, ngang=8)
    for q in range(4):
        a = q * TAU / 4 + i
        k.vanh(TRANG, .05 * (i % 2) + math.sin(a) * r * .7, .26 + i * .47, .04 * (i % 3) + math.cos(a) * r * .7, .27, .05, rx=math.pi / 2, ry=a + math.pi / 2, canh=10, ngang=4)
k.xong(dam=.35, tia=2)

k = Khoi("cc-thap")  # tháp xô nước giữa sân: bốn chân, sàn, xô lớn
for sx in (-1, 1):
    for sz in (-1, 1):
        k.ong(SAT, [(sx * 1.15, 0, sz * 1.15), (sx * .85, 4.3, sz * .85)], .09, 8)
        k.tru(VANG, sx * 1.15, .1, sz * 1.15, .2, .24, .2, 10)
for y, r in ((1.2, 1.07), (2.8, .96), (4.3, .86)):
    for i in range(4):
        a = i * TAU / 4 + .785
        b = a + TAU / 4
        k.ong((DO, TRANG)[i % 2], [(math.sin(a) * r * 1.414, y, math.cos(a) * r * 1.414), (math.sin(b) * r * 1.414, y, math.cos(b) * r * 1.414)], .06, 6)
k.tru(XANH2, 0, .45, 0, .95, 1.05, .9, 16); k.vanh(TRANG, 0, .9, 0, .95, .08, canh=16, ngang=5)
for i in range(8):
    a = i * TAU / 8
    k.hop((DO, VANG)[i % 2], math.sin(a) * 1.15, 4.75, math.cos(a) * 1.15, .9, .06, .5, ry=a, rx=.45)
k.xong(dam=.3, tia=2)

k = Khoi("cc-xo")  # xô lật, tâm quay ở gốc toạ độ
k.tien(VANG, [(-.75, 0), (-.72, .58), (-.7, .6), (.62, .92), (.66, .98), (.74, .98), (.74, .9), (.64, .86), (.5, .8)], 18)
k.tru(XANH, 0, .5, 0, .82, .8, .04, 18); k.vanh(DO, 0, .1, 0, .8, .05, canh=18, ngang=5)
for s in (-1, 1):
    k.ong(SAT, [(s * .8, 0, 0), (s * 1.25, 0, 0)], .06, 6)
k.xong(dam=.3, tia=2)

k = Khoi("cc-co")  # cây cờ cao 2,8 m, lá cờ mang màu đội
k.ong(TRANG, [(0, 0, 0), (0, 2.8, 0)], .045, 8); k.cau(VANG, 0, 2.86, 0, .09, .09, .09, 2)
with k.o("mau"):
    n = 8; T = [(.05 + i * 1.3 / n, 2.7 - .1 * i / n, .1 * math.sin(i * .9)) for i in range(n + 1)]; D = [(x, 1.85 + .06 * i / n, z) for i, (x, y, z) in enumerate(T)]
    for e in (0, .012):
        V = [(x, y, z + (e if e else 0)) for x, y, z in T + D]
        F = [(i, i + 1, n + 2 + i, n + 1 + i) if e else (i, n + 1 + i, n + 2 + i, i + 1) for i in range(n)]
        k.them(V, F, TRANG)
k.cau(VANG, .62, 2.26, .06, .21, .21, .09, 2)
k.xong(dam=.2, tia=2)

k = Khoi("cc-de")  # đế cờ tròn, bán kính 2,2 m, thấp để bước lên được
with k.o("mau"):
    k.vanh(TRANG, 0, .1, 0, 2.0, .15, canh=28, ngang=6)
k.tru(TRANG, 0, .03, 0, 1.95, 1.95, .06, 28)
for i in range(6):
    a = i * TAU / 6
    with k.o("mau"):
        k.hop(TRANG, math.sin(a) * 1.15, .07, math.cos(a) * 1.15, .5, .03, 1.1, ry=a)
k.tru(SAT, 0, .12, 0, .22, .3, .24, 12)
k.xong(dam=.2, tia=1)

k = Khoi("cc-rao")  # rào phao dài 4,5 m theo trục x
for s in (-2.1, 2.1):
    k.tru(TRANG, s, .5, 0, .07, .09, 1.0, 8); k.cau(VANG, s, 1.05, 0, .13, .13, .13, 2)
for y in (.42, .82):
    k.ong(SAT, [(-2.1, y, 0), (0, y - .07, 0), (2.1, y, 0)], .025, 5)
    for i in range(7):
        x = -1.65 + i * .55
        k.cau((DO, TRANG, XANH, TRANG)[(i + int(y * 5)) % 4], x, y - .07 * (1 - abs(x) / 2.1), 0, .2, .12, .12, 1)
k.xong(dam=.2, tia=1)
xuat("cuop-co", 12)
