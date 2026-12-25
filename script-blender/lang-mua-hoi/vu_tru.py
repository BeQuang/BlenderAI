"""Bãi phóng Sao Vàng và Mặt Trăng: tên lửa, tháp phóng, nhà điều khiển, ăng ten, trạm trăng, xe trăng, pha lê, người sao.

Chạy: python3 vu_tru.py  (hoặc blender -b -P vu_tru.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *

don_canh()
mac_dinh(xam="kim-loai", trang="kim-loai", nau="dat-nung")
TRANG, DO, VANG, XAM, XAM2, KINH = "#f4f2ec", "#d9303a", "#ffcf3a", "#9aa3ad", "#5b636e", "#2f5f8f"

k = Khoi("ten-lua")  # tên lửa ba tầng cao 27 m, gốc toạ độ ở chân
k.tien(TRANG, [(3.2, 1.7), (12, 1.7), (12.4, 1.55), (18.5, 1.55), (20.5, 1.3), (22.5, .92), (24, .5), (25, .12), (25.1, 0)], 20)
k.tien(DO, [(3.2, 1.74), (4.6, 1.74)], 20, dau=False).tien(DO, [(11.4, 1.74), (12.5, 1.6)], 20, dau=False).tien(DO, [(18.3, 1.6), (20.5, 1.33), (22.6, .94)], 20, dau=False)
k.ong(XAM, [(0, 25, 0), (0, 27, 0)], [.08, .02], 6)
for i in range(4):
    a = i * TAU / 4 + TAU / 8
    c, s = math.cos(a), math.sin(a)
    k.them([(c * 1.6, 7.4, s * 1.6), (c * 3.5, 3.4, s * 3.5), (c * 3.7, .4, s * 3.7), (c * 1.6, 2.8, s * 1.6), (c * 1.6 - s * .12, 7.4, s * 1.6 + c * .12), (c * 3.5 - s * .12, 3.4, s * 3.5 + c * .12), (c * 3.7 - s * .12, .4, s * 3.7 + c * .12), (c * 1.6 - s * .12, 2.8, s * 1.6 + c * .12)],
           [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3]], DO)
    k.tien(XAM2, [(1.5, .82), (2.2, .58), (3.3, .42)], 12, dau=False, tam=(math.cos(a + .78) * .82, math.sin(a + .78) * .82))
k.tru(XAM2, 0, 3, 0, 1.6, 1.4, .5, 20)
for y, r in ((15.4, 1.55), (17, 1.55)):  # cửa sổ tròn
    for i in range(3):
        a = i * TAU / 3 + .52
        k.vanh(XAM, math.cos(a) * r, y, math.sin(a) * r, .42, .07, rx=TAU / 4, ry=-a + TAU / 4, canh=14, ngang=5)
        with k.o("den"):
            k.cau("#8fd8ff", math.cos(a) * (r - .06), y, math.sin(a) * (r - .06), .36, .36, .36, 2)
P = [(math.sin(i * TAU / 10) * (1.0 if i % 2 == 0 else .42), 8.6 + math.cos(i * TAU / 10) * (1.0 if i % 2 == 0 else .42)) for i in range(10)]
for sg in (1, -1):  # ngôi sao vàng hai bên thân
    V = [(x, y, sg * (math.sqrt(1.7 ** 2 - x * x) + .03)) for x, y in P] + [(0, 8.6, sg * 1.76)]
    k.them(V, [[10, i, (i + 1) % 10][::(-1 if sg > 0 else 1)] for i in range(10)], VANG)
nhe_xong(k, dam=.35, tia=8)

k = Khoi("thap-phong")  # bệ và tháp phóng cao 26 m, đứng ở phía -z của tên lửa
k.tru("#8d949c", 0, .5, 0, 9, 10, 1, 8).tru("#6d747c", 0, 1.05, 0, 4.4, 4.4, .12, 20)
for i in range(8):
    a = i * TAU / 8 + .39
    tam(k, VANG if i % 2 else "#22242a", math.cos(a) * 9.35, .55, math.sin(a) * 9.35, 6.6, .5, -a + TAU / 4)
for x in (-1.6, 1.6):
    for z in (-7, -4.2):
        hop_nhe(k, DO, x, 13.5, z, .32, 25, .32)
for i in range(8):
    y = 1.6 + i * 3.1
    for z in (-7, -4.2):
        k.ong(DO, [(-1.6, y, z), (1.6, y + 3, z)], .1, 4)
    for x in (-1.6, 1.6):
        k.ong(TRANG, [(x, y, -7), (x, y + 3, -4.2)], .1, 4)
    hop_nhe(k, XAM2, 0, y + 3, -5.6, 3.5, .14, 3.1)
for y in (9, 16.4):
    hop_nhe(k, XAM, 0, y, -3, 1.3, .3, 2.9)
hop_nhe(k, TRANG, 0, 26.8, -5.6, 3.6, 1.4, 3.2)
with k.o("sang"):
    k.cau("#ff4a3a", 0, 28, -5.6, .28, muc=1)
nhe_xong(k, dam=.4, tia=8)

k = Khoi("nha-dieu-khien")  # nhà điều khiển 18 x 10 m, mặt tiền +z
hop_nhe(k, TRANG, 0, 2.6, 0, 18, 5.2, 10)
hop_nhe(k, XAM2, 0, .25, 0, 18.6, .5, 10.6)
hop_nhe(k, KINH, 0, 6.6, .6, 13, 2.8, 7)
hop_nhe(k, TRANG, 0, 8.2, .6, 13.8, .5, 7.8)
hop_nhe(k, DO, 0, 5.3, 0, 18.4, .3, 10.4)
for x in np.linspace(-5.4, 5.4, 6):
    o_kinh(k, float(x), 6.6, 4.13, 1.8, 2.1)
for x in (-7, -4.6, 4.6, 7):
    o_kinh(k, x, 2.9, 5.03, 1.8, 2.2)
hop_nhe(k, XAM2, 0, 1.7, 5.05, 3.4, 3.4, .16)
with k.o("den"):
    tam(k, "#9fe4ff", 0, 1.7, 5.16, 2.9, 3)
hop_nhe(k, DO, 0, 3.7, 6, 4.6, .22, 2.2)
for i, x in enumerate((-4.5, 4.5)):
    k.ong(XAM, [(x, 8.4, -1), (x, 11.4, -1)], .06, 5)
    with k.o("sang"):
        k.cau("#ff4a3a", x, 11.5, -1, .14, muc=1)
nhe_xong(k, dam=.4, tia=8)

k = Khoi("ang-ten")  # chảo ăng ten đường kính 9 m
k.tru(XAM2, 0, .4, 0, 2, 2.4, .8, 10).tru(TRANG, 0, 3, 0, .7, 1.1, 4.6, 10)
with k.tai(0, 5.8, 0, rx=-.75):
    k.tien(TRANG, [(-.4, 0), (-.2, 1.6), (.4, 3.1), (1.3, 4.4), (1.4, 4.42)], 20, dau=False)
    k.tien("#c9d3dc", [(1.4, 4.4), (.5, 3.05), (-.08, 1.6), (-.28, 0)], 20, dau=False)
    for i in range(3):
        a = i * TAU / 3
        k.ong(XAM, [(math.cos(a) * 3.4, .8, math.sin(a) * 3.4), (0, 3.7, 0)], .06, 4)
    k.cau(DO, 0, 3.75, 0, .3, muc=1)
nhe_xong(k, dam=.3, tia=6)

k = Khoi("tram-trang")  # trạm trên mặt trăng: ba vòm nối nhau, bệ rộng 22 m
for x, z, r in ((0, 0, 5), (-9, 3, 3.4), (9, 3, 3.4)):
    k.tru(XAM, x, .5, z, r + .3, r + .6, 1, 18)
    k.tien(TRANG, [(1, r)] + [(1 + math.sin(t) * r * .86, math.cos(t) * r) for t in np.linspace(.12, 1.571, 8)], 18, tam=(x, z))
    for i in range(6):
        a = i * TAU / 6 + (.52 if r > 4 else 0)
        if abs(math.sin(a) - 1) < .2:
            continue
        with k.o("sang"):
            k.cau("#ffe9a0" if i % 2 else "#8fe4ff", x + math.cos(a) * r * .93, 2.3, z + math.sin(a) * r * .93, .55, .55, .55, 2)
for s in (1, -1):
    k.ong("#c9d3dc", [(s * 4, 1.9, 1.2), (s * 6.6, 1.9, 2.4)], 1.1, 12)
hop_nhe(k, XAM2, 0, 1.8, 4.9, 3, 3.2, 1.2)
with k.o("den"):
    tam(k, "#9fe4ff", 0, 1.7, 5.53, 2, 2.5)
k.ong(XAM, [(0, 5.1, 0), (0, 9, 0)], .09, 5)
with k.o("sang"):
    k.cau("#ff4a3a", 0, 9.1, 0, .2, muc=1)
for s in (1, -1):  # tấm pin mặt trời
    k.ong(XAM, [(s * 12, .3, -4), (s * 12, 2.6, -4)], .1, 5)
    hop_nhe(k, "#1f3f8f", s * 12, 3, -4, 5, .1, 2.6, rx=.5)
    for i in range(4):
        hop_nhe(k, "#4f7fd0", s * 12 - 1.9 + i * 1.27, 3.07, -3.97, 1.1, .1, 2.3, rx=.5)
nhe_xong(k, dam=.35, tia=8)

k = Khoi("xe-trang")  # xe tự hành trên mặt trăng, đầu về +z
hop_nhe(k, XAM, 0, .72, 0, 1.3, .16, 2.9)
hop_nhe(k, "#d9b24a", 0, .9, -.95, 1.4, .3, .9)
for x in (-.36, .36):
    with k.o("mau"):
        hop_nhe(k, "#ffffff", x, .95, .05, .56, .14, .56)
        hop_nhe(k, "#ffffff", x, 1.32, -.24, .56, .66, .12, rx=-.15)
k.ong(XAM2, [(0, .8, .7), (0, 1.35, .55)], .05, 5).cau(DO, 0, 1.4, .54, .09, muc=1)
k.ong(XAM, [(.5, .8, 1.25), (.5, 2.1, 1.25)], .03, 4)
with k.tai(.5, 2.15, 1.25, rx=.9):
    k.tien("#e8ecef", [(0, 0), (.08, .22), (.2, .4)], 12, dau=False).tien("#c9d3dc", [(.21, .4), (.09, .21), (.01, 0)], 12, dau=False)
for sx in (1, -1):
    for z in (1.12, -1.12):
        k.ong(XAM2, [(sx * .5, .7, z), (sx * .92, .48, z)], .06, 5)
        with k.tai(sx * 1, .98, z):
            k.them([(-.2, 0, -.5), (.2, 0, -.5), (.2, .12, 0), (-.2, .12, 0), (.2, 0, .5), (-.2, 0, .5)], [[0, 3, 2, 1], [3, 5, 4, 2]], "#e08a2f")
    with k.o("sang"):
        k.cau("#fff6c0", sx * .5, .82, 1.48, .1, muc=1)
nhe_xong(k, dam=.35, tia=6)
k = Khoi("banh-trang")
with k.tai(rz=TAU / 4):
    k.tien("#c9ced4", [(-.17, .3), (-.19, .46), (.19, .46), (.17, .3)], 14, dau=False).tru(XAM2, 0, 0, 0, .3, .3, .3, 10)
    for i in range(7):
        a = i * TAU / 7
        hop_nhe(k, "#e08a2f", math.cos(a) * .465, 0, math.sin(a) * .465, .05, .36, .08, ry=-a)
nhe_xong(k, dam=.2, tia=4)

k = Khoi("pha-le-trang")  # cụm pha lê phát sáng
with k.o("sang"):
    for i, (x, z, h, ng) in enumerate(((0, 0, 1.5, 0), (.35, .1, 1, .4), (-.3, .2, .9, -.45), (.05, -.35, .8, .2), (-.1, .4, .6, -.2))):
        with k.tai(x, 0, z, rz=-ng):
            k.tien(("#9ff4ff", "#c9a8ff", "#8fd0ff")[i % 3], [(0, .1 + h * .06), (h * .72, .15 + h * .06), (h, .01)], 6)
nhe_xong(k, dam=0)

k = Khoi("da-mat-trang")
P, F = [], []
from thu_vien import _cau as bau
P, F = bau(2)
go = 1 + .2 * np.sin(P[:, 0] * 3.7) * np.cos(P[:, 2] * 4.1 + P[:, 1] * 2)
k.them(P * go[:, None] * (1.3, .95, 1.1) + (0, .5, 0), F, np.array([tron(mau("#6b6e78"), mau("#b9bcc6"), float(t)) for t in (P[:, 1] + 1) / 2]))
nhe_xong(k, dam=.4, tia=4)

k = Khoi("co-trang")  # cờ đỏ sao vàng cắm trên mặt trăng
k.ong("#e8ecef", [(0, 0, 0), (0, 4.4, 0)], .05, 6).ong("#e8ecef", [(0, 4.3, 0), (2.5, 4.3, 0)], .03, 5)
for s in (1, -1):
    k.them([(0, 4.28, s * .012), (2.5, 4.28, s * .012), (2.5, 2.7, s * .012 + .06), (0, 2.7, s * .012)], [[0, 3, 2, 1][::s]], DO)
    Q = [(1.25 + math.sin(i * TAU / 10) * (.48 if i % 2 == 0 else .19), 3.5 + math.cos(i * TAU / 10) * (.48 if i % 2 == 0 else .19), s * .045 + .03) for i in range(10)] + [(1.25, 3.5, s * .045 + .03)]
    k.them(Q, [[10, i, (i + 1) % 10][::-s] for i in range(10)], VANG)
nhe_xong(k, dam=0)

k = Khoi("mu-phi-hanh")  # mũ và bình dưỡng khí, đeo theo đầu và lưng người chơi; gốc ở chân người
k.vanh(TRANG, 0, 1.17, .02, .2, .05, canh=16, ngang=6)
hop_nhe(k, TRANG, 0, .95, -.25, .36, .46, .2)
hop_nhe(k, XAM, 0, 1.2, -.25, .28, .06, .16)
for s in (1, -1):
    k.ong(DO, [(s * .12, 1.15, -.2), (s * .2, 1.2, 0), (s * .1, 1.08, .17)], .025, 5)
nhe_xong(k, dam=.2, tia=4)

k = Khoi("nguoi-sao")  # người sao xanh lá cao 1,1 m, ba ngón tay, hai râu
G, G2 = "#7fe06a", "#4fae4a"
k.cau(G, 0, .34, 0, .2, .26, .17, 3).cau("#d9ffc9", 0, .34, .06, .14, .19, .13, 2).cau(G, 0, .8, .02, .3, .25, .25, 3)
for s in (1, -1):
    k.cau("#17171d", s * .115, .82, .225, .075, .1, .05, 2, xoay_=(0, 0, s * .3)).cau("#ffffff", s * .115 + .02, .86, .27, .022, muc=1)
    k.ong(G, [(s * .1, 1.02, 0), (s * .16, 1.18, .02), (s * .2, 1.26, .05)], .018, 5)
    with k.o("sang"):
        k.cau("#ffe96a", s * .205, 1.29, .055, .045, muc=1)
    k.ong(G, [(s * .17, .46, .02), (s * .3, .36, .1), (s * .34, .3, .2)], [.05, .04, .045], 6)
    k.ong(G2, [(s * .09, .16, 0), (s * .1, .03, .02)], [.06, .05], 6).cau(G2, s * .1, .03, .06, .06, .035, .1, 1)
k.ong("#2f5f2a", [(-.07, .7, .255), (0, .675, .268), (.07, .7, .255)], .012, 4)
nhe_xong(k, dam=.2, tia=6)

xuat("vu-tru", cach=26)
