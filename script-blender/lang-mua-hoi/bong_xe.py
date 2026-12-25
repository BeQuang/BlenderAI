"""Sân Bóng Xe: mặt sân, vách kính, khung thành, khán đài, bảng tỉ số, trái bóng khổng lồ.

Chạy: python3 bong_xe.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(xam="kim-loai", trang="kim-loai", xanh_la="co")
CO, CO2, TRANG, XAM, DEN, CAM, XANH, VANG = "#4f9f4a", "#46923f", "#f6f4ec", "#8d97a2", "#262a33", "#ff7a2e", "#2f8fe8", "#ffd23f"

k = Khoi("mat-san-xe")  # sân 80 x 48 m, vạch trắng
for i in range(10):
    hop_nhe(k, CO if i % 2 else CO2, -36 + i * 8, .03, 0, 8, .06, 48)
for s in (-1, 1):
    hop_nhe(k, CAM if s < 0 else XANH, s * 37, .068, 0, .35, .012, 20)
    hop_nhe(k, CAM if s < 0 else XANH, s * 38.6, .068, 0, 2.8, .012, 12)
    for z in (-10, 10):
        hop_nhe(k, TRANG, s * 35.5, .068, z, 9, .012, .3)
    hop_nhe(k, TRANG, s * 31, .068, 0, .3, .012, 20)
hop_nhe(k, TRANG, 0, .068, 0, .35, .012, 48)
k.vanh(TRANG, 0, .062, 0, 7, .16, canh=44, ngang=4)
k.tru(TRANG, 0, .07, 0, .6, .6, .02, 16)
nhe_xong(k, dam=0, tia=2)

k = Khoi("vach-san")  # vách 8 m theo x: chân đệm, kính trong phía trên chỉ có khung
hop_nhe(k, DEN, 0, .7, 0, 8, 1.4, .5)
for i, c in enumerate((CAM, TRANG, XANH, VANG)):
    for s in (-1, 1):
        hop_nhe(k, c, -3 + i * 2, .7, s * .26, 1.9, 1, .03)
for x in (-3.9, 0, 3.9):
    hop_nhe(k, XAM, x, 3, 0, .12, 3.4, .16)
for y in (1.5, 4.7):
    hop_nhe(k, XAM, 0, y, 0, 8, .12, .2)
nhe_xong(k, dam=.2, tia=4)

k = Khoi("khung-thanh-xe")  # khung thành rộng 12 m cao 5,2 m sâu 4 m, mở hướng +z
with k.o("mau"):
    for s in (-1, 1):
        k.tru("#ffffff", s * 6, 2.6, 0, .28, .28, 5.2, 10)
    k.ong("#ffffff", [(-6, 5.2, 0), (6, 5.2, 0)], .28, 10)
    for s in (-1, 1):
        k.ong("#ffffff", [(s * 6, 5.2, 0), (s * 6, 4.2, -4), (s * 6, .1, -4)], .14, 6)
    k.ong("#ffffff", [(-6, 4.2, -4), (6, 4.2, -4)], .14, 6)
for i in range(1, 16):  # lưới
    x = -6 + i * .75
    k.ong(TRANG, [(x, 5.2, 0), (x, 4.2, -4), (x, .1, -4)], .025, 3)
for i in range(1, 8):
    k.ong(TRANG, [(-6, i * .55, -4), (6, i * .55, -4)], .025, 3)
    for s in (-1, 1):
        k.ong(TRANG, [(s * 6, i * .6, 0), (s * 6, i * .54, -4)], .025, 3)
nhe_xong(k, dam=0, tia=4)

k = Khoi("khan-dai-xe")  # khán đài 16 m theo x, bốn bậc, mặt hướng +z, có khán giả vẫy tay
MAU = (CAM, XANH, VANG, "#e0457b", TRANG, "#7de06a", "#8a5fd0")
for i in range(4):
    hop_nhe(k, XAM if i % 2 else "#a3adb8", 0, .45 + i * .5, -i * 1.4, 16, .9 + i * 1.0, 1.4)
    for j in range(18):
        x, y, z = -7.6 + j * .9 + rng.uniform(-.1, .1), .9 + i * 1.0, -i * 1.4
        if rng.random() < .16:
            continue
        c = MAU[rng.integers(len(MAU))]
        hop_nhe(k, c, x, y + .32, z, .46, .64, .34, tren=(.8, .8))
        k.cau("#e8b48a", x, y + .82, z, .17, .19, .17, 1).cau("#22242a", x, y + .9, z - .04, .18, .15, .17, 1)
        if rng.random() < .35:
            for s in (-1, 1):
                k.ong("#e8b48a", [(x + s * .22, y + .55, z), (x + s * .34, y + 1.1, z + .05)], .05, 4)
hop_nhe(k, DEN, 0, 5.6, -3.4, 16.6, .2, 6, rx=.12, day=True)
for x in (-7.8, 0, 7.8):
    hop_nhe(k, XAM, x, 3.4, -5.4, .3, 4.8, .3)
nhe_xong(k, dam=.4, tia=6)

k = Khoi("bang-ti-so")  # khung bảng tỉ số 12 x 4,6 m trên hai cột, mặt +z để trống cho game vẽ chữ
for s in (-1, 1):
    hop_nhe(k, XAM, s * 5, 4.5, -.2, .5, 9, .5)
hop_nhe(k, DEN, 0, 9.6, 0, 12.6, 5.2, .6, day=True)
hop_nhe(k, CAM, -3.2, 12.5, 0, 6.2, .5, .7, day=True).hop(XANH, 3.2, 12.45, 0, 6.2, .5, .7)
nhe_xong(k, dam=.2, tia=4)

k = Khoi("bong-lon")  # trái bóng bán kính 1 m, game phóng to; mảng năm cạnh cam xanh
k.cau("#fbfaf4", 0, 0, 0, 1, muc=3)
G = (1 + 5 ** .5) / 2
for i, p in enumerate([(0, a, b * G) for a in (-1, 1) for b in (-1, 1)] + [(a, b * G, 0) for a in (-1, 1) for b in (-1, 1)] + [(b * G, 0, a) for a in (-1, 1) for b in (-1, 1)]):
    n = np.array(p) / np.linalg.norm(p)
    u = np.cross(n, (0.1, 1, .3)); u /= np.linalg.norm(u); v = np.cross(n, u)
    V = [n * 1.03] + [(lambda q: q / np.linalg.norm(q) * 1.02)(n + (u * math.cos(a) + v * math.sin(a)) * .36) for a in np.arange(10) * TAU / 10]
    k.them(V, [[0, j + 1, (j + 1) % 10 + 1] for j in range(10)], (CAM, XANH, DEN)[i % 3])
k.xong(dam=0, tia=2, dat=False)
xuat("bong-xe", 1.5)
