"""Tàu lượn Rồng Lửa: đầu tàu hình rồng, toa, nhà ga, cột đỡ, cổng, vòng sao.

Chạy: python3 tau_luon.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", xam="kim-loai", trang="kim-loai", be="voi")
DO, DO2, VANG, CAM, KEM, SAT, DEN, XANH, GO = "#e02f2a", "#9c1a1c", "#ffc93a", "#ff8a3d", "#fff3d9", "#66727c", "#22242c", "#2fa88a", "#8a5a34"


def than(k, dai=2.5):
    """Thân toa: đáy, hai vách, hai hàng ghế, thanh chắn; mũi hướng +z."""
    k.hop(DO2, 0, .3, 0, 1.3, .16, dai)
    for s in (-1, 1):
        k.ong(DO, [(s * .66, .5, -dai / 2 + .1), (s * .74, .62, -.4), (s * .74, .62, .5), (s * .66, .52, dai / 2 - .1)], .17, 8)
        k.ong(VANG, [(s * .7, .8, -dai / 2 + .15), (s * .77, .82, 0), (s * .7, .8, dai / 2 - .15)], .05, 6)
        for z in (-.8, .8):
            k.tru(DEN, s * .5, .06, z, .1, .1, .14, 10); k.hop(SAT, s * .5, .1, z, .16, .22, .5)
    for z in (-.72, .42):
        for s in (-1, 1):
            k.hop(DEN, s * .33, .5, z, .54, .16, .52); k.hop(DEN, s * .33, .86, z - .3, .54, .72, .14, rx=-.14); k.hop(VANG, s * .33, 1.2, z - .36, .34, .14, .16, rx=-.14)
        k.ong(SAT, [(-.55, .82, z + .42), (.55, .82, z + .42)], .045, 6)


k = Khoi("tl-toa")
than(k)
k.xong(dam=.3, tia=2)

k = Khoi("tl-dau")  # toa đầu có đầu rồng nhô ra phía trước
than(k)
k.ong(DO, [(0, .35, 1.1), (0, .62, 1.6), (0, 1.02, 1.95), (0, 1.25, 2.3)], [.5, .44, .38, .36], 10)
k.cau(DO, 0, 1.32, 2.5, .46, .4, .55, 3); k.cau(DO, 0, 1.2, 3.0, .34, .2, .42, 2); k.cau(CAM, 0, .98, 2.85, .28, .1, .42, 2)
for s in (-1, 1):
    k.cau(KEM, s * .24, 1.58, 2.78, .15, .16, .12, 2); k.cau(DEN, s * .25, 1.6, 2.88, .07, .09, .05, 1)
    k.cau(VANG, s * .13, 1.36, 3.32, .09, .08, .08, 1)
    k.ong(VANG, [(s * .2, 1.66, 2.4), (s * .3, 2.0, 2.2), (s * .28, 2.3, 1.95)], [.08, .06, .02], 6); k.ong(VANG, [(s * .28, 1.95, 2.22), (s * .5, 2.1, 2.2)], [.045, .015], 5)
    k.ong(VANG, [(s * .26, 1.18, 3.2), (s * .62, 1.1, 3.1), (s * .8, 1.3, 2.7), (s * .95, 1.2, 2.3)], [.035, .03, .025, .01], 5)
    for i in range(4):
        k.cau(CAM, s * (.44 + .03 * i), 1.35 - i * .2, 2.2 - i * .24, .09, .16, .22, 1)
    for i in range(3):
        k.cau(KEM, s * (.1 + i * .08), 1.08, 3.28 - i * .16, .03, .07, .03, 1)
for i in range(5):
    k.cau(VANG, 0, 1.76 - i * .2, 2.25 - i * .25, .06, .2, .16, 1)
k.xong(dam=.3, tia=2)

k = Khoi("tl-ga")  # nhà ga 7 x 20 m dọc trục z; tàu chạy giữa, hai bên là sân đứng cao 3,3 m
for s in (-1, 1):
    k.hop(GO, s * 2.75, 3.2, 0, 3.1, .2, 20); k.hop(DO2, s * 2.75, 3.02, 0, 3.2, .18, 20.2); k.hop(VANG, s * 1.24, 3.31, 0, .1, .03, 20)
    for z in (-9, -3, 3, 9):
        k.tru(DO, s * 4.0, 4.1, z, .14, .18, 8.2, 10); k.tru(KEM, s * 1.6, 1.5, z, .14, .16, 3.0, 8); k.cau(VANG, s * 4.0, 7.0, z, .24, .2, .24, 2)
    k.ong(SAT, [(s * 4.05, 4.25, -9.8), (s * 4.05, 4.25, 9.8)], .05, 6)
    for i in range(20):
        k.tru(SAT, s * 4.05, 3.77, -9.5 + i, .025, .025, .95, 5)
n = 12
for j in range(n):  # mái cong lợp ngói hai màu
    a0, a1 = math.pi * (.08 + .84 * j / n), math.pi * (.08 + .84 * (j + 1) / n)
    p = [(4.9 * math.cos(a), 6.9 + 1.9 * math.sin(a)) for a in (a0, a1)]
    c = (DO, KEM)[j % 2]
    k.them([(p[0][0], p[0][1], -10.6), (p[1][0], p[1][1], -10.6), (p[1][0], p[1][1], 10.6), (p[0][0], p[0][1], 10.6)], [(0, 1, 2, 3)], c)
    k.them([(p[0][0], p[0][1] - .12, -10.6), (p[1][0], p[1][1] - .12, -10.6), (p[1][0], p[1][1] - .12, 10.6), (p[0][0], p[0][1] - .12, 10.6)], [(3, 2, 1, 0)], c)
for z in (-10.6, 10.6):
    k.ong(VANG, [(4.9 * math.cos(a), 6.85 + 1.9 * math.sin(a), z) for a in np.linspace(math.pi * .08, math.pi * .92, 13)], .13, 6)
    with k.o("sang"):
        for a in np.linspace(math.pi * .12, math.pi * .88, 9):
            k.cau(VANG, 4.9 * math.cos(a), 6.65 + 1.9 * math.sin(a), z, .13, .13, .13, 1)
# cầu thang bên phía tây (x âm) đi xuống theo trục x
for i in range(11):
    k.hop(GO, -4.6 - i * .5, 3.0 - i * .3, 0, .52, .12, 3)
for s in (-1.5, 1.5):
    k.ong(DO, [(-4.3, 4.1, s), (-9.7, .95, s)], .06, 6); k.ong(SAT, [(-4.3, 3.0, s), (-9.8, -.2, s)], .09, 6)
k.xong(dam=.25, tia=2)

k = Khoi("tl-cot")  # cột đỡ cao 1 m để kéo giãn theo chiều cao
k.tru(KEM, 0, .5, 0, .17, .2, 1, 10)
k.xong(dam=.35, tia=1)

k = Khoi("tl-cong")  # cổng vào: hai trụ lửa, bảng tên, rồng cuộn
for s in (-1, 1):
    k.tru(DO, s * 3, 2.1, 0, .3, .42, 4.2, 12); k.tru(VANG, s * 3, .2, 0, .55, .6, .4, 12)
    with k.o("sang"):
        k.cau(CAM, s * 3, 4.55, 0, .42, .6, .42, 2); k.cau(VANG, s * 3, 5.05, 0, .22, .5, .22, 2)
k.hop(DO2, 0, 3.5, 0, 5.6, 1.2, .18); k.hop(VANG, 0, 3.5, -.02, 5.8, 1.4, .12)
for i in range(7):
    k.hop(KEM, -2.1 + i * .7, 3.52, .12, .42, .62 if i % 2 else .5, .05)
k.ong(DO, [(-2.6 + i * .4, 4.45 + .28 * math.sin(i * 1.2), .1) for i in range(14)], [.08 + .1 * math.sin(math.pi * i / 13) for i in range(14)], 8)
k.cau(DO, 2.75, 4.62, .15, .34, .26, .26, 2); k.cau(KEM, 2.85, 4.75, .36, .07, .07, .05, 1)
k.xong(dam=.3, tia=2)

k = Khoi("tl-sao")  # vòng sao để giơ tay đúng lúc, tâm ở gốc, mặt vòng nhìn theo z
with k.o("sang"):
    with k.o("mau"):
        k.vanh(VANG, 0, 0, 0, 2.3, .09, rx=math.pi / 2, canh=30, ngang=6)
    for i in range(5):
        a = i * TAU / 5
        k.cau(VANG, math.sin(a) * 2.3, math.cos(a) * 2.3, 0, .24, .24, .14, 1)
k.xong(dam=.1, tia=1)
xuat("tau-luon", 12)
