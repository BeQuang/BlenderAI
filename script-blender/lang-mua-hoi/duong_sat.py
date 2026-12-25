"""Đường sắt trên cao: đầu tàu, toa khách, sân ga, tháp thang máy, cửa ga dưới đất.

Chạy: python3 duong_sat.py  (hoặc blender -b -P duong_sat.py)
Trục z là chiều tàu chạy, y = 0 là mặt ray; sân ga nằm phía +x.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *

don_canh()
mac_dinh(nau="go-tron", xam="kim-loai", be="voi", trang="voi", do="kim-loai", xanh_la="kim-loai", toi="kim-loai")
KEM, DO, VANG, XAM, TOI, KINH, GO, NGOI = "#f6f0e2", "#d9402f", "#ffcf3a", "#9aa3ad", "#3a404a", "#2f4f6f", "#b9834f", "#c25a3a"
RONG, DAI = 1.38, 5.6  # nửa bề ngang, nửa chiều dài toa


def gam(k):
    """Gầm và bánh, dùng chung cho mọi toa."""
    k.hop(TOI, 0, .52, 0, 2.3, .36, DAI * 2 - .4)
    for z in (-3.7, 3.7):
        k.hop(TOI, 0, .36, z, 2, .3, 2.6)
        for dz in (-.8, .8):
            for s in (-1, 1):
                k.vanh(XAM, s * .82, .34, z + dz, .28, .07, rz=TAU / 4, canh=12, ngang=5)


def than(k, z0, z1):
    """Thân toa có ô cửa sổ trống, nhìn thấy người ngồi bên trong."""
    z, d = (z0 + z1) / 2, z1 - z0
    k.hop(GO, 0, .98, z, 2.6, .12, d)  # sàn
    for s in (-1, 1):
        x = s * RONG
        with k.o("mau"):
            k.hop("#ffffff", x, 1.22, z, .1, .56, d)
        k.hop(KEM, x, 1.72, z, .1, .44, d)
        k.hop(KEM, x, 3.02, z, .1, .3, d)
        n = max(2, round(d / 1.9))
        for i in range(n + 1):
            k.hop(KEM, x, 2.42, z0 + .07 + i * (d - .14) / n, .1, .96, .14 if 0 < i < n else .2)
        for i in range(n):  # ghế dọc hai bên
            hop_nhe(k, DO, s * (RONG - .36), 1.36, z0 + (i + .5) * d / n, .5, .12, d / n - .5)
            hop_nhe(k, DO, s * (RONG - .1), 1.68, z0 + (i + .5) * d / n, .1, .5, d / n - .5)
    # Mái cong
    V, F, m = [], [], 9
    for zz in (z0 - .06, z1 + .06):
        for i in range(m):
            a = math.pi * i / (m - 1)
            V.append((math.cos(a) * 1.5, 3.14 + math.sin(a) * .42, zz))
    for i in range(m - 1):
        F.append([i, i + 1, m + i + 1, m + i])
    F += [list(range(m))[::-1], [m + i for i in range(m)]]
    k.them(V, F, XAM)
    for i in range(2):
        hop_nhe(k, "#c3c9d0", 0, 3.6, z0 + d * (.27 + .46 * i), 1.1, .2, 1.8)
    with k.o("den"):
        for i in range(3):
            k.hop("#fff0c0", 0, 3.1, z0 + d * (.2 + .3 * i), .3, .05, 1)


k = Khoi("tau-toa")  # toa khách dài 11,2 m
gam(k)
than(k, -DAI, DAI)
for s in (-1, 1):
    k.hop(TOI, 0, .8, s * (DAI + .16), .3, .2, .5)
nhe_xong(k, dam=.85, tia=20)

k = Khoi("tau-dau")  # đầu tàu mũi vát, quay về +z
gam(k)
than(k, -DAI, 3.1)
mui = [(-RONG - .05, .94, 3.1), (RONG + .05, .94, 3.1), (RONG + .05, 1.94, 3.1), (-RONG - .05, 1.94, 3.1), (-.98, .8, 5.7), (.98, .8, 5.7), (1.02, 1.5, 5.45), (-1.02, 1.5, 5.45)]
with k.o("mau"):
    k.them(mui, [[3, 7, 6, 2], [4, 5, 6, 7], [0, 4, 7, 3], [1, 2, 6, 5], [0, 1, 5, 4]], "#ffffff")
kinh = [(-RONG, 1.95, 3.1), (RONG, 1.95, 3.1), (RONG, 3.2, 3.1), (-RONG, 3.2, 3.1), (-1.02, 1.52, 5.4), (1.02, 1.52, 5.4), (.95, 3.1, 3.7), (-.95, 3.1, 3.7)]
k.them(kinh, [[4, 5, 6, 7], [0, 4, 7, 3], [5, 1, 2, 6], [7, 6, 2, 3]], KINH)
k.hop(XAM, 0, 3.24, 3.3, 2.5, .16, .9)
k.hop(VANG, 0, 1.18, 5.62, 1.5, .1, .1)
with k.o("den"):
    for s in (-1, 1):
        k.cau("#fff6d0", s * .66, 1.12, 5.6, .17, .14, .1, 2)
k.hop(TOI, 0, .62, 5.5, 1.7, .34, .5)
nhe_xong(k, dam=.85, tia=20)

k = Khoi("san-ga")  # sân ga dài 34 m, mặt sân cao 1 m so với ray, mép sân cách tim ray 1,55 m
k.hop("#d8d0be", 4.1, .78, 0, 5, .44, 34)
k.hop("#a89f8d", 4.1, .4, 0, 4.4, .34, 33)
k.hop(VANG, 1.86, 1.012, 0, .3, .03, 34)
for z in range(-16, 17, 1):  # gạch dẫn đường
    if z % 2:
        k.hop("#c4bba6", 4.4, 1.008, z, 3.6, .02, .94)
for i in range(7):  # cột mái kiểu đình
    z = -15 + i * 5
    k.tru(GO, 5.7, 1, z, .13, .16, 2.9, 8)
    k.hop(GO, 4.4, 3.86, z, 3.4, .16, .16)
    k.hop(GO, 3.4, 3.62, z, .9, .1, .1)
MAI1 = [(1.9, 3.96, -17.4), (6.7, 3.96, -17.4), (4.3, 5.1, -16.4), (1.9, 3.96, 17.4), (6.7, 3.96, 17.4), (4.3, 5.1, 16.4)]
k.them(MAI1, [[0, 3, 5, 2], [1, 2, 5, 4], [0, 2, 1], [3, 4, 5], [0, 1, 4, 3]], NGOI)
for s in (-1, 1):  # đầu đao cong
    for x, dx in ((1.9, -1), (6.7, 1)):
        k.ong(DO, [(x, 3.98, s * 17.4), (x + dx * .35, 4.1, s * 17.75), (x + dx * .55, 4.5, s * 18)], [.09, .07, .02], 5)
k.ong(DO, [(4.3, 5.14, -16.4), (4.3, 5.14, 16.4)], [.1, .1], 6)
for i in range(4):  # ghế chờ
    z = -12 + i * 6 + (3 if i > 1 else 0)
    hop_nhe(k, GO, 5.2, 1.46, z, .5, .08, 2)
    hop_nhe(k, GO, 5.46, 1.78, z, .08, .46, 2)
    for d in (-.8, .8):
        k.hop(TOI, 5.2, 1.2, z + d, .4, .4, .08)
for z0, z1 in ((-17, -2.4), (2.4, 17)):  # lan can sau lưng, chừa cửa thang máy
    k.hop(TOI, 6.52, 2.02, (z0 + z1) / 2, .07, .07, z1 - z0)
    k.hop(TOI, 6.52, 1.55, (z0 + z1) / 2, .05, .05, z1 - z0)
    n = 8
    for i in range(n + 1):
        k.hop(TOI, 6.52, 1.5, z0 + (z1 - z0) * i / n, .06, 1.04, .06)
for s in (-1, 1):
    k.hop(TOI, 4.2, 2.02, s * 16.95, 4.6, .07, .07)
    for x in (2, 3.5, 5, 6.5):
        k.hop(TOI, x, 1.5, s * 16.95, .06, 1.04, .06)
with k.o("den"):
    for i in range(6):
        k.cau("#ffb84a", 3, 3.45, -12.5 + i * 5, .2, .24, .2, 2)
k.hop(DO, 4.2, 3.1, 9, .08, .6, 4.4).hop(DO, 4.2, 3.1, -9, .08, .6, 4.4)
nhe_xong(k, dam=.85, tia=18)

k = Khoi("ga-thap")  # tháp thang máy cao 1 m, kéo giãn theo chiều cao cần thiết
for sx in (-1, 1):
    for sz in (-1, 1):
        k.hop(TOI, sx * 1.7, .5, sz * 1.7, .22, 1, .22)
k.hop("#8fb9cf", 1.72, .5, 0, .06, 1, 3.3)
for s in (-1, 1):
    k.hop("#a5cadb", 0, .5, s * 1.72, 3.3, 1, .06)
nhe_xong(k, dam=.95, tia=10)

k = Khoi("ga-cua")  # cửa ga dưới đất: bậc thềm, mái nhỏ, bảng hiệu; cửa quay về +x
k.hop("#d8d0be", .6, .06, 0, 6.4, .3, 5.6)
for z in (-1.9, 1.9):
    k.tru(GO, 3.1, .2, z, .11, .13, 2.6, 8)
MAI2 = [(1.6, 2.8, -2.7), (4, 2.7, -2.7), (1.6, 3.7, -2.1), (1.6, 2.8, 2.7), (4, 2.7, 2.7), (1.6, 3.7, 2.1)]
k.them(MAI2, [[1, 2, 5, 4], [0, 2, 1], [3, 4, 5], [0, 1, 4, 3], [0, 3, 5, 2]], NGOI)
k.hop(DO, 3.5, 2.42, 0, .1, .5, 3.4)
k.hop(TOI, 1.74, 1.25, 0, .08, 2.2, 1.7).hop(XAM, 1.8, 1.25, 0, .05, 2.1, .05)
with k.o("den"):
    k.hop("#ffe9a8", 3.57, 2.42, 0, .04, .3, 2.8)
    k.hop("#8fff9a", 1.8, 2.5, 0, .05, .14, .4)
nhe_xong(k, dam=.85, tia=18)

xuat("duong-sat", cach=6)
