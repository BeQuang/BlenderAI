"""Đồ thể thao và sân khấu: khung thành lớn, khán đài, dốc nhảy xe, sân khấu ngoài trời, quả bóng, cột đèn sân bóng.

Chạy: python3 the_thao.py  (hoặc blender -b -P the_thao.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *
from xe_co_khuon import hai_mat, hoan

don_canh()
mac_dinh(nau="go-tron", xam="be-tong", trang="son", be="go-tron")
MAU = ("#e23b3b", "#ffb52e", "#4fae4a", "#2f7fd6", "#8a5fd0", "#ef7fa6")

k = Khoi("cau-mon")  # khung thành 7,3 x 2,4 m, lưới mắt cáo; mặt trước hướng +z
for s in (1, -1):
    k.ong("#ffffff", [(s * 3.66, 0, 0), (s * 3.66, 2.44, 0)], .065, 8)
    k.ong("#dfe4e8", [(s * 3.66, 2.44, 0), (s * 3.66, 2.3, -.9), (s * 3.66, 0, -2.0), (s * 3.66, 0, 0)], .03, 5)
k.ong("#ffffff", [(-3.72, 2.44, 0), (3.72, 2.44, 0)], .065, 8).ong("#dfe4e8", [(-3.66, 0, -2.0), (3.66, 0, -2.0)], .03, 5)
SAU = [(2.44, 0), (2.3, -.9), (1.53, -1.27), (.77, -1.63), (0, -2.0)]
for i in range(25):  # dây dọc
    x = -3.66 + i * .305
    k.ong("#eef2f4", [(x, y, z) for y, z in SAU], .008, 3)
for j in range(10):  # dây ngang
    t = (j + 1) / 10 * 4
    a, f = SAU[min(3, int(t))], t - min(3, int(t))
    b = SAU[min(3, int(t)) + 1]
    y, z = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
    k.ong("#eef2f4", [(-3.66, y, z), (3.66, y, z)], .008, 3)
k.xong(dam=0, dat=False)

k = Khoi("khan-dai")  # khán đài 5 bậc, dài 14 m, mặt ngồi hướng +z
for i in range(5):
    hop_nhe(k, "#cfcabb", 0, .25 + i * .22, 1.6 - i * .85, 14, .5 + i * .44, .85, day=True)
    for j in range(18):
        hop_nhe(k, MAU[(j // 3 + i) % 6], -6.65 + j * .782, .56 + i * .44, 1.52 - i * .85, .6, .1, .46, day=True)
        hop_nhe(k, MAU[(j // 3 + i) % 6], -6.65 + j * .782, .8 + i * .44, 1.27 - i * .85, .6, .42, .08, day=True)
for x in (-6.8, -2.3, 2.3, 6.8):
    k.ong("#e8edf0", [(x, 0, -2.4), (x, 5.2, -2.4), (x, 5.7, -.4), (x, 5.5, 1.9)], .07, 6)
for i in range(14):
    hop_nhe(k, "#2f7fd6" if i % 2 else "#f4f1e8", -6.5 + i, 5.64, -.25, 1.0, .07, 4.7, day=True)
k.xong(dam=.45, tia=8)

k = Khoi("den-san")  # cột đèn sân bóng
k.ong("#c9d2d8", [(0, 0, 0), (0, 11, 0)], [.16, .1], 8)
hop_nhe(k, "#5a6068", 0, 11.2, 0, 2.3, 1.2, .2, day=True)
with k.o("den"):
    for i in range(4):
        for j in range(2):
            k.cau("#fff6d6", -.84 + i * .56, 10.93 + j * .54, .12, .2, .2, .08, 1)
k.xong(dam=.2, tia=6)

k = Khoi("bong-da")  # quả bóng 22 cm, phóng to một chút cho dễ thấy
k.cau("#ffffff", 0, 0, 0, .15, muc=2)
import itertools
G = (1 + 5 ** .5) / 2
for a, b in itertools.product((1, -1), (G, -G)):
    for p in ((0, a, b), (a, b, 0), (b, 0, a)):
        n = np.array(p) / math.hypot(1, G)
        k.cau("#23232b", *(n * .118), .045, muc=1)
k.xong(dam=0, dat=False)

k = Khoi("doc-nhay")  # dốc nhảy xe dài 9, rộng 4,4, cao 2,3 m; đầu cao ở +z
D, W, H = 4.5, 2.2, 2.3
N = 12
def cao(t):
    return H * t ** 1.35
for i in range(N):
    a, b = i / N, (i + 1) / N
    z0, z1, y0, y1 = -D + a * 2 * D, -D + b * 2 * D, cao(a), cao(b)
    c = "#d9843b" if i % 2 else "#c98f4e"
    k.them([(-W, y0, z0), (W, y0, z0), (W, y1, z1), (-W, y1, z1)], [[3, 2, 1, 0]], c)
    for s in (1, -1):
        V = [(s * W, 0, z0), (s * W, 0, z1), (s * W, y1, z1), (s * W, y0, z0)]
        k.them(V, [[3, 2, 1, 0] if s > 0 else [0, 1, 2, 3]], "#8a4a26" if i % 2 else "#7a4020")
k.them([(-W, 0, D), (W, 0, D), (W, H, D), (-W, H, D)], [[0, 1, 2, 3]], "#7a4020")
for i in range(3):  # mũi tên vàng chỉ hướng phóng
    t = .3 + i * .2
    z, y = -D + t * 2 * D, cao(t) + .03
    z2, y2 = z + .9, cao(t + .1) + .03
    for s in (1, -1):
        V = [(0, y2 + .02, z2), (0, y2 - .05, z2 - .4), (s * 1.3, y - .0, z - .4), (s * 1.3, y + .1, z)]
        k.them(V, [[0, 1, 2, 3] if s < 0 else [3, 2, 1, 0]], "#ffd23f", phap=np.array([(0, 1, -.3)] * 4))
with k.o("den"):
    for s in (1, -1):
        for i in range(5):
            t = .1 + i * .22
            k.cau("#ff5a3a", s * (W + .02), cao(t) + .04, -D + t * 2 * D, .08, muc=1)
k.xong(dam=.35, tia=6)

k = Khoi("san-khau")  # sân khấu ngoài trời: mặt sàn cao 0,6, mặt trước +z
hop_nhe(k, "#4a3f5c", 0, .3, 0, 10, .6, 6, day=True)
for i in range(10):
    for j in range(6):
        with k.o("den" if (i * 3 + j * 5) % 7 < 2 else "goc"):
            hop_nhe(k, MAU[(i + j * 2) % 6], -4.5 + i, .62, -2.5 + j, .94, .05, .94, day=True)
for s in (1, -1):
    k.ong("#8f979c", [(s * 4.9, 0, -2.9), (s * 4.9, 6.2, -2.9)], .09, 6).ong("#8f979c", [(s * 4.9, 0, 2.6), (s * 4.9, 6.2, 2.6)], .09, 6).ong("#8f979c", [(s * 4.9, 6.2, -2.9), (s * 4.9, 6.2, 2.6)], .09, 6)
    for j in range(3):  # chồng loa
        hop_nhe(k, "#23232b", s * 4.1, 1.05 + j * .92, 1.9, 1.05, .88, .8, day=True)
        k.vanh("#5a6068", s * 4.1, 1.05 + j * .92, 2.31, .3, .03, rx=math.pi / 2, canh=14, ngang=4)
        k.cau("#6b7280", s * 4.1, 1.05 + j * .92, 2.28, .2, .2, .06, 1)
for z in (-2.9, 2.6):
    k.ong("#8f979c", [(-4.9, 6.2, z), (4.9, 6.2, z)], .09, 6)
hop_nhe(k, "#d92b3a", 0, 3.5, -2.95, 9.6, 5.0, .08, day=True)
for i in range(16):
    k.ong("#b3202e", [(-4.6 + i * .613, 1.0, -2.88), (-4.6 + i * .613, 6.0, -2.88)], .1, 4)
with k.o("den"):
    k.cau("#ffd23f", 0, 4.2, -2.8, .95, .95, .08, 2)
    for i in range(8):
        k.cau(MAU[i % 6], -4.2 + i * 1.2, 6.0, 2.6, .16, muc=1)
        k.cau(MAU[(i + 3) % 6], -4.2 + i * 1.2, 6.0, -2.7, .16, muc=1)
k.xong(dam=.4, tia=8)

xuat("the-thao", 1.5)
