"""Đĩa bay lái được, bãi đáp, chuồng thú, cột bắt sóng, mảnh vỏ đĩa bay và hạt sao cho câu chuyện của Tí Sao.

Chạy: python3 dia_bay.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", xam="thep", trang="kim-loai")
XAM, XAM2, XAM3, NGOC, VANG, HONG, XANH = "#c3ccd8", "#8d98a9", "#5b6474", "#8ff0d8", "#ffd23f", "#ff6fae", "#6fd0ff"

k = Khoi("dia-bay-nho")  # đĩa bay một người lái: rộng 5 m, bụng cao .55 m, buồng lái hở phía trên
with k.o("mau"):
    k.tien("#ffffff", [(.62, .9), (.74, 1.5), (.95, 2.3), (1.08, 2.5), (1.2, 2.44), (1.42, 1.7), (1.56, 1.12)], 36, dau=False)
k.tien(XAM3, [(.55, .02), (.56, .92), (.63, .9)], 28, dau=False)
k.vanh(XAM2, 0, 1.08, 0, 2.5, .09, canh=36, ngang=5)
k.vanh(XAM3, 0, 1.56, 0, 1.08, .09, canh=28, ngang=6)
k.tien("#3a4150", [(1.54, 1.05), (1.1, .95), (.98, .02)], 24, dau=False)  # lòng buồng lái
k.tru("#4d5566", 0, 1.05, -.42, .4, .44, .16, 14)  # ghế
k.tru("#4d5566", 0, 1.4, -.72, .34, .4, .7, 10)
k.ong(XAM, [(0, 1.02, .5), (0, 1.35, .42), (0, 1.5, .32)], .035, 6); k.cau(HONG, 0, 1.53, .3, .08, .08, .08, 2)
for s in (-1, 1):
    k.ong(XAM2, [(s * .72, 1.5, -.7), (s * .95, 2.05, -.95), (s * 1.0, 2.35, -1.0)], [.035, .025, .02], 5)
for i in range(3):  # ba chân đáp
    a = i * TAU / 3 + .52
    x, z = math.cos(a), math.sin(a)
    k.ong(XAM2, [(x * 1.25, .75, z * 1.25), (x * 1.6, .12, z * 1.6)], .06, 6); k.tru(XAM3, x * 1.62, .06, z * 1.62, .2, .26, .12, 10)
with k.o("sang"):
    k.vanh(NGOC, 0, .57, 0, .82, .07, canh=28, ngang=5)
    for s in (-1, 1):
        k.cau(VANG, s * 1.0, 2.42, -1.0, .1, .1, .1, 2)
    for i in range(12):
        a = i * TAU / 12
        k.cau((VANG, HONG, XANH)[i % 3], 2.1 * math.cos(a), 1.25, 2.1 * math.sin(a), .13, .09, .13, 1)
k.xong(dam=.22, tia=2, dat=False)

k = Khoi("bai-dap")  # bãi đáp tròn, rộng 9 m
k.tru("#7f8a9a", 0, .1, 0, 4.4, 4.6, .2, 40)
k.tru("#a9b4c2", 0, .21, 0, 3.6, 3.6, .04, 40)
k.vanh("#ffffff", 0, .235, 0, 2.6, .12, canh=40, ngang=4)
k.tru("#7f8a9a", 0, .235, 0, 1.1, 1.1, .03, 28)
for i in range(8):
    a = i * TAU / 8
    k.tru(XAM3, 4.05 * math.cos(a), .24, 4.05 * math.sin(a), .2, .24, .12, 10)
    with k.o("sang"):
        k.cau((NGOC, VANG)[i % 2], 4.05 * math.cos(a), .33, 4.05 * math.sin(a), .15, .12, .15, 2)
k.xong(dam=.2, tia=2)

k = Khoi("cot-song")  # cột bắt sóng tự chế: tre, mâm đồng và dây đèn
for i in range(3):
    a = i * TAU / 3
    k.ong("#c9a24a", [(.75 * math.cos(a), 0, .75 * math.sin(a)), (.08 * math.cos(a), 2.7, .08 * math.sin(a))], [.05, .035], 7)
k.ong("#c9a24a", [(0, 2.3, 0), (0, 3.6, 0)], .05, 8)
k.tien("#d99a3a", [(3.1, .04), (3.16, .5), (3.36, .85), (3.62, 1.02)], 26, dau=False).tien("#a86d22", [(3.62, 1.02), (3.34, .82), (3.14, .5), (3.08, .04)], 26, dau=False)
k.vanh("#f0bc5a", 0, 3.62, 0, 1.02, .035, canh=28, ngang=5)
k.ong(XAM, [(0, 3.1, 0), (0, 4.1, 0)], .025, 6)
with k.o("sang"):
    k.cau(HONG, 0, 4.18, 0, .12, .12, .12, 2)
    for i in range(9):
        a = i * TAU / 9
        k.cau((VANG, NGOC, XANH)[i % 3], .62 * math.cos(a) * (1 - i * .07), .55 + i * .2, .62 * math.sin(a) * (1 - i * .07), .06, .06, .06, 1)
k.hop("#7a5a3a", .55, .3, .55, .55, .6, .4); k.hop("#2c3340", .55, .42, .76, .36, .2, .03)
k.xong(dam=.22, tia=2)

k = Khoi("manh-dia-bay")  # mảnh vỏ đĩa bay cong, còn một bóng đèn
V, F = [], []
for j in range(4):
    for i in range(7):
        a, r = -.55 + i * .18, .9 + j * .28
        V.append((r * math.sin(a), .14 + .16 * j - .035 * j * j, r * math.cos(a) - 1.3))
for j in range(3):
    for i in range(6):
        p = j * 7 + i
        F.append((p, p + 7, p + 8, p + 1))
k.them(V, F, XAM); k.them(V, [f[::-1] for f in F], XAM3)
k.ong(XAM2, [V[21 + i] for i in range(7)], .05, 5)
with k.o("sang"):
    for x in (-.32, 0, .32):
        k.cau((VANG, HONG, XANH)[int(x * 3.2 + 1)], x * 1.5, .34, 1.7 * math.cos(x * .9) - 1.3, .1, .09, .1, 1)
k.xong(dam=.15, tia=1, dat=False)

k = Khoi("hat-sao")  # hạt sao năm cánh phồng: nhiên liệu của đĩa bay
with k.o("sang"):
    vien = [(math.sin(i * TAU / 10) * (.44 if i % 2 == 0 else .2), .46 + math.cos(i * TAU / 10) * (.44 if i % 2 == 0 else .2), 0) for i in range(10)]
    for s in (1, -1):
        V = vien + [(0, .46, s * .17)]
        F = [(i, (i + 1) % 10, 10) if s < 0 else ((i + 1) % 10, i, 10) for i in range(10)]
        k.them(V, F[::2], "#ffd23f"); k.them(V, F[1::2], "#ffab1f")
k.xong(dam=0, tia=1, dat=False)

k = Khoi("rao-go")  # một đoạn rào gỗ quanh chuồng, dài 2,6 m
for x in (-1.2, 0, 1.2):
    k.hop("#a9713c", x, .55, 0, .13, 1.15, .1)
for y in (.42, .86):
    k.hop("#c98f4e", 0, y, .07, 2.7, .13, .06)
k.xong(dam=.2, tia=1)

xuat("dia-bay", 1.0)
