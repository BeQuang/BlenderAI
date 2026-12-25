"""Đồ cho các trò câu cá và trò chơi dân gian: cá, mực, tôm, cua, cần câu, quả còn, cột còn, niêu đất, giá treo niêu...

Chạy: python3 tro_choi.py  (hoặc blender -b -P tro_choi.py)
Cá dài khoảng 1 mét, đầu quay về phía trước, ô `mau` là phần được nhuộm màu trong game.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *

don_canh()
mac_dinh(nau="go-tron", be="tranh", xam="vay", do="son", trang="dat-nung")
DEN, TRE, TRE2, DO, VANG = "#1b1b22", "#d9b45f", "#b98f3f", "#d92b3a", "#ffd23f"


def thon(a, b, n):
    """Bán kính nhỏ dần đều từ a tới b qua n điểm."""
    return [a + (b - a) * i / (n - 1) for i in range(n)]


def ca(ten, cao, day, mom=.06, duoi=.2, vi=.16, rau=False, soc=0):
    """Thân cá thuôn dẹp hai bên, bụng sáng, vây và đuôi."""
    k = Khoi(ten)
    with k.o("mau"):
        for z, r in ((-.02, 1), (.2, .86), (-.24, .7)):
            k.cau("#ffffff", 0, 0, z, day * r, cao * r, .3, 2)
        k.ong("#ffffff", [(0, 0, -.3), (0, 0, -.46)], [cao * .5, cao * .24], 8)
        for s in (1, -1):
            k.la("#e8e8e8", (0, 0, -.42), (0, s * .8, -.6), duoi, .13, dot=3, cong=0, phap=(1, 0, 0))
            k.la("#e8e8e8", (s * day * .8, -cao * .2, .16), (s * .8, -.5, -.6), vi, .08, dot=2, cong=0)
        k.la("#e8e8e8", (0, cao * .8, .06), (0, .8, -.7), vi * 1.5, .16, dot=3, cong=0, phap=(1, 0, 0))
    k.cau("#fbf3e2", 0, -cao * .32, .06, day * .86, cao * .72, .3, 2)
    k.cau("#f2c9b0", 0, -cao * .1, .46, day * .5, mom, .06, 1)
    for i in range(soc):
        hop_nhe(k, "#4a4f5a", 0, cao * .5, .16 - i * .13, day * 1.7, cao * .7, .03)
    for s in (1, -1):
        k.cau("#ffffff", s * day * .72, cao * .22, .34, .034, muc=1).cau(DEN, s * day * .86, cao * .24, .355, .022, muc=1)
        if rau:
            k.ong(DEN, [(s * .05, -.04, .47), (s * .16, -.1, .56), (s * .24, -.05, .6)], thon(.012, .004, 3), 4)
    k.xong(dam=0)


ca("ca-thon", .15, .1)
ca("ca-tron", .27, .1, duoi=.22, vi=.2)
ca("ca-dai", .1, .08, duoi=.17, rau=True)
ca("ca-ngu", .2, .15, duoi=.3, vi=.2, soc=3)

k = Khoi("muc")
with k.o("mau"):
    k.tien("#ffffff", [(-.5, .02), (-.3, .1), (0, .14), (.12, .12), (.16, .06)], 12)
    for s in (1, -1):
        k.la("#ffffff", (s * .06, -.36, 0), (s, -.1, 0), .26, .3, dot=3, cong=0, phap=(0, 0, 1))
    k.cau("#f2f2f2", 0, .24, 0, .1, .1, .1, 2)
    for i in range(8):
        a = i * TAU / 8
        k.ong("#f2f2f2", [(math.cos(a) * .06, .3, math.sin(a) * .06), (math.cos(a) * .12, .46, math.sin(a) * .12), (math.cos(a + .4) * .1, .66, math.sin(a + .4) * .1)], thon(.026, .006, 3), 5)
for s in (1, -1):
    k.cau("#ffffff", s * .09, .25, .03, .035, muc=1).cau(DEN, s * .115, .25, .035, .02, muc=1)
k.xong(dam=0)

k = Khoi("tom")
with k.o("mau"):
    for i in range(7):
        a = i * .32
        k.cau("#ffffff", 0, -.02 + math.sin(a) * .12, .28 - i * .11, .085 - i * .007, .1 - i * .008, .085, 1)
    for s in (1, 0, -1):
        k.la("#ffffff", (0, .12, -.4), (s * .5, .1, -.8), .16, .07, dot=2, cong=0)
    for s in (1, -1):
        k.ong("#ffffff", [(s * .06, 0, .3), (s * .2, -.04, .42), (s * .16, .02, .6)], thon(.02, .03, 3), 5).cau("#ffffff", s * .15, .03, .64, .04, .03, .09, 1)
        k.ong("#f2b0a0", [(s * .04, .06, .34), (s * .16, .3, .3), (s * .22, .34, -.2)], thon(.008, .003, 3), 4)
        for i in range(4):
            k.ong("#f2f2f2", [(s * .05, -.05, .2 - i * .1), (s * .14, -.18, .2 - i * .1)], [.012, .006], 4)
for s in (1, -1):
    k.cau(DEN, s * .07, .07, .34, .022, muc=1)
k.xong(dam=0)

k = Khoi("cua")
with k.o("mau"):
    k.cau("#ffffff", 0, 0, 0, .34, .13, .24, 2)
    for s in (1, -1):
        k.ong("#ffffff", [(s * .28, 0, .12), (s * .46, .04, .26), (s * .36, .08, .42)], thon(.05, .06, 3), 6)
        k.cau("#ffffff", s * .33, .1, .48, .1, .07, .13, 1)
        k.la("#ffffff", (s * .36, .12, .54), (-s * .3, .1, .8), .16, .07, dot=2, cong=0)
        for i in range(4):
            z = .06 - i * .09
            k.ong("#f2f2f2", [(s * .28, -.02, z), (s * .5, .08, z * 1.5), (s * .62, -.14, z * 1.9)], thon(.026, .008, 3), 5)
for s in (1, -1):
    k.ong("#ffffff", [(s * .08, .08, .2), (s * .09, .18, .23)], .014, 4).cau(DEN, s * .09, .19, .23, .03, muc=1)
k.xong(dam=0)

k = Khoi("ca-duoi-bien")  # cá đuối
with k.o("mau"):
    k.cau("#ffffff", 0, .02, .02, .22, .08, .34, 2)
    for s in (1, -1):
        k.them([(0, .06, .3), (s * .62, .02, -.02), (s * .16, .05, -.3), (0, .08, 0), (0, 0, 0)], [[0, 1, 3], [3, 1, 2], [0, 4, 1], [4, 2, 1]] if s < 0 else [[0, 3, 1], [3, 2, 1], [0, 1, 4], [4, 1, 2]], "#ffffff")
    k.ong("#e8e8e8", [(0, .03, -.28), (0, .03, -.6), (0, .06, -.95)], thon(.03, .006, 3), 5)
for s in (1, -1):
    k.cau(DEN, s * .1, .09, .24, .026, muc=1)
k.xong(dam=0)

k = Khoi("dep-to-ong")  # dép tổ ong, món cá hiếm có khó tìm
with k.o("mau"):
    for z, w in ((-.3, .3), (-.1, .26), (.12, .32), (.32, .28)):
        k.cau("#ffffff", 0, 0, z, w * .55, .06, .17, 1)
    k.ong("#ffffff", [(-.17, .02, .04), (-.12, .2, .12), (.12, .2, .12), (.17, .02, .04)], .07, 6, det=.5)
for i in range(5):
    k.cau("#8a7f6a", -.08 + i * .04, .235, .12, .016, muc=0)
k.xong(dam=0)

k = Khoi("can-cau")  # cần câu trúc, tay cầm ở gốc, ngọn chúi về trước
P = [(0, 0, 0), (0, .5, .75), (0, 1.0, 1.5), (0, 1.45, 2.2), (0, 1.75, 2.9)]
k.ong(TRE, P, [.028, .024, .019, .013, .007], 6)
for i, (x, y, z) in enumerate(P[1:4]):
    k.cau(TRE2, x, y, z, .03 - i * .004, muc=1)
k.ong("#4a2b1c", [(0, -.12, -.18), (0, .1, .15)], .036, 7)
k.vanh(DEN, .05, .16, .2, .06, .022, rz=math.pi / 2, canh=12, ngang=5)
k.xong(dam=0)

k = Khoi("phao")
k.cau("#ffffff", 0, 0, 0, .1, .1, .1, 2).cau(DO, 0, .035, 0, .103, .085, .103, 2).ong(DO, [(0, .1, 0), (0, .24, 0)], .012, 5)
k.xong(dam=0)

# ----- Trò dân gian -----
k = Khoi("qua-con")  # quả còn vải múi màu, đuôi tua
MUI = [DO, VANG, "#2fa36b", "#2f7fd6", "#ff7fc0", "#ff8a3d"]
for i in range(6):
    a0, a1 = i * TAU / 6, (i + 1) * TAU / 6
    V, F = [], []
    for j in range(6):
        b = -math.pi / 2 + j * math.pi / 5
        for a in (a0, (a0 + a1) / 2, a1):
            r = .13 * math.cos(b) * (1.0 if a != (a0 + a1) / 2 else 1.08)
            V.append((math.cos(a) * r, .13 * math.sin(b), math.sin(a) * r))
    for j in range(5):
        for t in range(2):
            p = j * 3 + t
            F.append([p, p + 3, p + 4, p + 1])
    k.them(V, F, MUI[i])
for i in range(5):
    a = i * TAU / 5
    k.ong(MUI[i], [(0, -.12, 0), (math.cos(a) * .05, -.32, math.sin(a) * .05), (math.cos(a) * .03, -.5, math.sin(a) * .03)], thon(.014, .008, 3), 4)
k.xong(dam=0)

k = Khoi("cot-con")  # cây còn: thân tre cao, vòng tròn dán giấy hồng tâm
k.ong(TRE, [(0, 0, 0), (0, 4, .02), (.04, 8.4, 0)], [.13, .1, .07], 8)
for y in (1, 2, 3, 4, 5, 6, 7):
    k.vanh(TRE2, 0, y, 0, .115 - y * .006, .022, canh=10, ngang=4)
k.vanh(DO, 0, 9.35, 0, .95, .075, rx=math.pi / 2, canh=28, ngang=6)
k.vanh(VANG, 0, 9.35, 0, .82, .035, rx=math.pi / 2, canh=28, ngang=5)
for i in range(9):  # lá phướn rủ xuống
    y = 8.0 - i * .34
    hop_nhe(k, MUI[i % 6], .32 + math.sin(i * .8) * .06, y, 0, .4, .3, .02, day=True)
for i in range(3):
    a = i * TAU / 3
    k.ong("#c9b48a", [(0, 5.6, 0), (math.cos(a) * 3.4, .05, math.sin(a) * 3.4)], .02, 4)
    hop_nhe(k, "#6b4a2a", math.cos(a) * 3.4, .16, math.sin(a) * 3.4, .1, .32, .1)
k.cau(TRE2, 0, .06, 0, .42, .12, .42, 1)
k.xong(dam=.3, tia=6)

k = Khoi("nieu-dat")  # niêu đất nung buộc dây, treo ở miệng
k.tien("#c26a3c", [(-.34, .06), (-.32, .2), (-.16, .31), (0, .29), (.1, .19), (.13, .19), (.17, .25), (.19, .24)], 14)
k.vanh("#8f4526", 0, -.08, 0, .31, .02, canh=16, ngang=4)
hop_nhe(k, DO, 0, -.1, .3, .22, .22, .02, day=True)
for s in (1, -1):
    k.ong("#c9b48a", [(s * .2, .16, 0), (0, .62, 0)], .014, 4)
k.xong(dam=.2, tia=6)

k = Khoi("manh-nieu")  # mảnh vỡ
k.them([(-.12, 0, -.08), (.13, .02, -.05), (.06, .05, .12), (-.1, .04, .08), (0, -.03, 0)], [[0, 3, 2, 1], [0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]], "#c26a3c")
k.xong(dam=0)

k = Khoi("gia-nieu")  # giá tre treo niêu, rộng 9 m
for s in (1, -1):
    for d in (.5, -.5):
        k.ong(TRE, [(s * 4.7, 0, d * 1.5), (s * 4.5, 3.4, 0)], .075, 7)
    k.ong(TRE2, [(s * 4.62, 1.2, .5), (s * 4.62, 1.2, -.5)], .05, 6)
k.ong(TRE, [(-5, 3.3, 0), (5, 3.3, 0)], .085, 8)
for i in range(21):
    x = -4.6 + i * .46
    for z, f in ((.09, [0, 2, 1]), (.07, [0, 1, 2])):
        k.them([(x, 3.24, z), (x + .34, 3.24, z), (x + .17, 2.86, z)], [f], MUI[i % 6])
k.xong(dam=.2, tia=6)

k = Khoi("gay-tre")
k.ong(TRE, [(0, 0, 0), (0, 0, 1.5)], .03, 7).ong(DO, [(0, 0, -.02), (0, 0, .28)], .036, 7)
k.xong(dam=0)

k = Khoi("sung-nuoc")  # súng nước nhựa, bình trong suốt trên lưng, nòng quay về phía trước
with k.o("mau"):
    k.ong("#ffffff", [(0, .1, -.2), (0, .1, .34)], .062, 8)
    hop_nhe(k, "#ffffff", 0, .08, -.02, .09, .13, .34)
k.ong("#ff8a3d", [(0, .1, .34), (0, .1, .44), (0, .1, .56)], [.05, .034, .03], 8).cau("#ffd23f", 0, .1, .57, .042, .042, .03, 1)
k.cau("#59c8ff", 0, .24, -.04, .095, .1, .16, 2).ong("#ffd23f", [(0, .3, .06), (0, .36, .1)], .03, 7)
hop_nhe(k, "#2b2b38", 0, -.04, -.12, .055, .17, .075, rx=.25)
hop_nhe(k, "#ff8a3d", 0, .0, .2, .06, .1, .14)
k.ong("#2b2b38", [(0, .02, -.06), (0, -.05, -.02), (0, -.01, .04)], .011, 4)
k.xong(dam=0)
xuat("tro-choi", 1.6)
