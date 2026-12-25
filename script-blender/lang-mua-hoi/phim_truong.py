"""Phim Trường Sao Khuya: trường quay, cảnh dựng, máy quay, đồ đóng thế. Chạy: python3 phim_truong.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *

don_canh()
mac_dinh(nau="go-tron", xam="be-tong", be="go-tron", trang="voi")
TRANG, DO, VANG, DEN, XAM, GO, GO2 = "#f4f0e6", "#d9303a", "#ffcf3a", "#22242a", "#8d949c", "#9a6a3e", "#6b4226"


def sao(k, c, x, y, z, r, ry=0.0):
    P = [(math.sin(i * TAU / 10) * (r if i % 2 == 0 else r * .42), math.cos(i * TAU / 10) * (r if i % 2 == 0 else r * .42)) for i in range(10)]
    with k.tai(x, y, z, ry=ry):
        k.them([(p, q, 0) for p, q in P] + [(0, 0, .12 * r)], [[10, (i + 1) % 10, i] for i in range(10)], c)


k = Khoi("truong-quay")  # nhà trường quay 26 x 18 x 11 m, mặt tiền +z
with k.o("tuong"):
    hop_nhe(k, "#ffffff", 0, 4, 0, 26, 8, 18)
V = [(-13.4, 8, 9.4), (13.4, 8, 9.4), (13.4, 8, -9.4), (-13.4, 8, -9.4)] + [(x, 8 + 3 * math.cos(t), 9.4 * math.sin(t)) for x in (-13.4, 13.4) for t in np.linspace(-TAU / 4, TAU / 4, 9)]
for i in range(8):  # mái vòm
    a, b = 4 + i, 13 + i
    k.them([V[a], V[a + 1], V[b + 1], V[b]], [[0, 1, 2, 3]], "#7d8790" if i % 2 else "#8d979f")
for x, o in ((-13.4, 4), (13.4, 13)):
    P = [V[o + i] for i in range(9)]
    k.them(P, [list(range(9))[::(-1 if x < 0 else 1)]], TRANG)
hop_nhe(k, "#4a525c", 0, 2.9, 9.05, 9, 5.6, .2)
for i in range(7):
    hop_nhe(k, "#5d6671", 0, .7 + i * .75, 9.18, 8.7, .1, .08)
hop_nhe(k, DO, 0, 6.8, 9.15, 14, 1.4, .3)
for i in range(5):
    sao(k, VANG, -5 + i * 2.5, 6.8, 9.32, .5)
hop_nhe(k, GO2, 9.6, 1.2, 9.06, 1.4, 2.4, .16)
with k.o("sang"):
    k.cau("#ff4a3a", 9.6, 2.9, 9.2, .16, muc=1)
nhe_xong(k, dam=.4, tia=8)

k = Khoi("phong-nen-pho")  # cảnh dựng phố xưa: chỉ có mặt tiền, sau lưng là khung gỗ chống; 16 m
for i, (c, h) in enumerate((("#e8c46a", 6.4), ("#c96a4a", 7.4), ("#8fb8a0", 6.0), ("#d9a0a8", 7.0))):
    x = -6 + i * 4
    hop_nhe(k, c, x, h / 2, 0, 3.94, h, .22)
    hop_nhe(k, TRANG, x, h + .12, .06, 4.1, .24, .5)
    for s in (-1, 1):
        hop_nhe(k, GO2, x + s * .95, h - 1.9, .13, 1, 1.7, .1).hop(XAM, x + s * .95, h - 1.9, .19, .8, 1.5, .02)
    hop_nhe(k, GO2, x, 1.25, .13, 1.7, 2.5, .1)
    hop_nhe(k, DO if i % 2 else "#2f7f6f", x, 2.95, .55, 3.4, .1, 1, rx=.3)
    with k.o("sang"):
        k.cau("#ff5a3a", x + 1.6, 3.4, .5, .2, .26, .2, 1)
    k.ong(GO, [(x, h - .6, -.12), (x, 0, -2.6)], .07, 4).ong(GO, [(x, .1, -.12), (x, .1, -2.6)], .07, 4)
nhe_xong(k, dam=.35, tia=6)

k = Khoi("phong-nen-cung")  # cổng cung đình dựng cảnh 16 m
hop_nhe(k, "#b8452f", 0, 2.6, 0, 16, 5.2, .5)
for x in (-5, 0, 5):
    hop_nhe(k, "#5a1f16", x, 1.7, .28, 2.6, 3.4, .1)
    for i in range(3):
        for j in range(3):
            k.cau(VANG, x - .7 + i * .7, .9 + j * .8, .34, .08, muc=1)
for y, w, h in ((5.4, 17, 1.5), (7.9, 10.5, 1.4)):
    k.them([(-w / 2, y, 1.5), (w / 2, y, 1.5), (w / 2 - 1.2, y + h, 0), (-w / 2 + 1.2, y + h, 0), (-w / 2, y, -1.5), (w / 2, y, -1.5)], [[0, 1, 2, 3], [5, 4, 3, 2], [4, 0, 3], [1, 5, 2], [0, 4, 5, 1]], "#d99a2a")
    for s in (1, -1):
        k.ong("#ffcf3a", [(s * w / 2, y, 1.5), (s * (w / 2 + .5), y + .5, 1.6)], [.12, .04], 5)
hop_nhe(k, "#b8452f", 0, 7.4, 0, 8, 1.2, .4)
for x in (-7.4, -2.5, 2.5, 7.4):
    k.tru("#8a2a1c", x, 2.7, .5, .26, .28, 5.4, 10)
for x in (-6, 0, 6):
    k.ong(GO, [(x, 5, -.3), (x, 0, -3)], .08, 4)
nhe_xong(k, dam=.35, tia=6)

k = Khoi("may-quay")  # máy quay phim trên chân ba càng cao 1,8 m, ống kính +z
for i in range(3):
    a = i * TAU / 3
    k.ong(DEN, [(0, 1.3, 0), (math.sin(a) * .5, 0, math.cos(a) * .5)], .03, 5)
hop_nhe(k, "#3a3f4a", 0, 1.55, 0, .3, .34, .56).hop(DEN, 0, 1.57, .36, .2, .2, .18)
k.tru("#2f5f8f", 0, 1.57, .5, .11, .11, .02, 12) if False else None
with k.tai(0, 1.57, .46, rx=TAU / 4):
    k.tien(DEN, [(-.08, .09), (.1, .13)], 12, dau=False).tien("#4f8fd0", [(.06, .1), (.07, 0)], 12)
for z in (-.16, .16):
    with k.tai(0, 1.92, z, rz=TAU / 4):
        k.tru(DEN, 0, 0, 0, .19, .19, .1, 14).tru(XAM, 0, 0, 0, .06, .06, .13, 8)
with k.o("sang"):
    k.cau("#ff3a2a", .1, 1.76, .24, .03, muc=1)
nhe_xong(k, dam=.2, tia=4)

k = Khoi("den-phim")  # đèn phim trường cao 3 m, chiếu +z
for i in range(3):
    a = i * TAU / 3
    k.ong(DEN, [(0, 1, 0), (math.sin(a) * .6, 0, math.cos(a) * .6)], .03, 5)
k.ong(XAM, [(0, .9, 0), (0, 2.9, 0)], .035, 5)
with k.tai(0, 2.95, 0, rx=.35):
    hop_nhe(k, DEN, 0, 0, 0, .7, .7, .4)
    with k.o("sang"):
        tam(k, "#fff3c4", 0, 0, .21, .6, .6)
    for s in (1, -1):
        tam(k, DEN, s * .5, 0, .34, .4, .7, s * -.7)
nhe_xong(k, dam=.2, tia=4)

k = Khoi("ghe-dao-dien")
for s in (1, -1):
    k.ong(GO, [(s * .3, .02, .26), (s * .3, .5, -.2)], .03, 4).ong(GO, [(s * .3, .02, -.26), (s * .3, .5, .2)], .03, 4).ong(GO, [(s * .3, .5, -.22), (s * .3, 1.05, -.26)], .028, 4)
    hop_nhe(k, GO, s * .31, .72, 0, .07, .04, .5)
hop_nhe(k, DO, 0, .5, 0, .58, .03, .44).hop(DO, 0, .92, -.25, .6, .24, .03)
sao(k, VANG, 0, .92, -.28, .08, math.pi)
nhe_xong(k, dam=.2, tia=4)

k = Khoi("bang-keo")  # bảng gõ phim
hop_nhe(k, DEN, 0, .3, 0, .8, .56, .04)
for j, rz in ((0, 0), (1, .32)):
    with k.tai(-.4, .6 + j * .05, 0, rz=rz):
        for i in range(8):
            hop_nhe(k, TRANG if i % 2 else DEN, .05 + i * .1, 0, 0, .1, .1, .05)
for y in (.42, .3, .18):
    hop_nhe(k, TRANG, 0, y, .025, .64, .015, .006)
nhe_xong(k, dam=.1)

k = Khoi("dem-hoi")  # đệm hơi đường kính 14 m, cao 1,6 m
k.tien("#2f6fd0", [(0, 7), (.8, 7.4), (1.5, 6.9), (1.6, 6.4)], 24, dau=False)
for r, c in ((6.45, "#f4f0e6"), (4.6, DO), (2.8, "#f4f0e6"), (1.2, DO)):
    k.tien(c, [(1.6 + (6.5 - r) * .006, r), (1.605 + (6.5 - r) * .006, 0)], 24)
nhe_xong(k, dam=.3, tia=6)

k = Khoi("duong-dien")  # đường nhựa chạy đà 156 x 9 m theo trục z
hop_nhe(k, "#4a4d55", 0, .03, 0, 9, .06, 156)
for i in range(20):
    hop_nhe(k, "#f1eee4", 0, .07, -74 + i * 7.8, .24, .02, 3.6)
for s in (1, -1):
    for i in range(52):
        hop_nhe(k, DO if i % 2 else TRANG, s * 4.6, .1, -76.5 + i * 3, .4, .14, 3)
nhe_xong(k, dam=0)

k = Khoi("vong-lua")  # vòng thép để bốc lửa, tâm cao 5,6 m, bán kính 3 m
k.vanh(DEN, 0, 5.6, 0, 3, .14, rx=TAU / 4, canh=26, ngang=6)
for s in (1, -1):
    k.ong(DEN, [(s * 3, 5.2, 0), (s * 3.4, 0, 0)], .12, 5).ong(DEN, [(s * 3.4, 0, -1), (s * 3.4, 0, 1)], .1, 4).ong(DEN, [(s * 3.2, 2.6, 0), (s * 3.4, 0, 1)], .07, 4)
nhe_xong(k, dam=.1)

k = Khoi("nha-dung")  # khối nhà dựng để chạy mái: 1 x 1 x 1 m, đáy ở 0, kéo giãn theo cảnh
with k.o("tuong"):
    k.hop("#ffffff", 0, .47, 0, .96, .94, .96)
k.hop("#7a4a30", 0, .97, 0, 1, .06, 1)
for ry in range(4):
    with k.tai(0, 0, 0, ry=ry * TAU / 4):
        for x in (-.24, .24):
            tam(k, "#5a3a26", x, .6, .4815, .2, .3)
            tam(k, "#9fc4d6", x, .6, .4825, .15, .24)
nhe_xong(k, dam=.3, tia=4)

k = Khoi("cong-phim")  # cổng phim trường 14 m
for s in (1, -1):
    hop_nhe(k, DO, s * 6.5, 3.2, 0, 1.3, 6.4, 1.3).hop(VANG, s * 6.5, 6.55, 0, 1.6, .3, 1.6)
    with k.o("sang"):
        k.cau("#ffe9a0", s * 6.5, 7.15, 0, .5, muc=2)
hop_nhe(k, DEN, 0, 6.2, 0, 11.8, 1.5, .4)
for i in range(16):
    for y in (5.62, 6.78):
        for z in (1, -1):
            hop_nhe(k, TRANG, -5.4 + i * .72, y, z * .21, .34, .2, .02)
for z in (1, -1):
    for i in range(3):
        sao(k, VANG, -3 + i * 3, 6.2, z * .22, .5, 0 if z > 0 else math.pi)
nhe_xong(k, dam=.3, tia=6)

xuat("phim-truong", cach=30)
