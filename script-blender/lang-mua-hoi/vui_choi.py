"""Đồ cho cốt truyện và khu vui chơi: trống đồng, bia đá, rạp xiếc, vòng quay, đu quay, khinh khí cầu, xe cứu thương, cá heo...

Chạy: python3 vui_choi.py  (hoặc blender -b -P vui_choi.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *
from xe_co_khuon import *

don_canh()
mac_dinh(nau="go-tron", xam="kim-loai", trang="kim-loai")
DONG, DONG2, GO = "#b8863a", "#7f6a33", "#8a4a26"

# ----- Cốt truyện -----
k = Khoi("trong-dong")  # trống đồng trên giá gỗ
with k.tai(0, 1.02, 0, rx=.5):
    k.tien(DONG2, [(-.62, .5), (-.5, .52), (-.2, .4), (.05, .42), (.28, .6), (.46, .62), (.5, .66), (.53, .66)], 28)
    k.tien(DONG, [(.525, .64), (.54, .62), (.545, .0)], 28)
    for r, d in ((.55, .012), (.42, .01), (.29, .01)):
        k.vanh("#e6bd62", 0, .548, 0, r, d, canh=28, ngang=4)
    for i in range(14):  # sao 14 cánh giữa mặt trống
        a = i * TAU / 14
        k.them([(math.cos(a - .16) * .07, .552, math.sin(a - .16) * .07), (math.cos(a + .16) * .07, .552, math.sin(a + .16) * .07), (math.cos(a) * .24, .552, math.sin(a) * .24)], [[0, 2, 1]], "#ffe08a")
    for i in range(10):  # chim Lạc bay vòng quanh
        a = i * TAU / 10
        with k.tai(math.cos(a) * .485, .552, math.sin(a) * .485, ry=-a):
            k.them([(0, 0, -.07), (.03, 0, 0), (0, 0, .07), (-.045, 0, .01)], [[0, 3, 2, 1]], "#ffe08a")
    for s in (1, -1):
        k.vanh(DONG2, s * .5, .02, 0, .1, .025, rx=math.pi / 2, canh=12, ngang=5)
for s in (1, -1):
    hop_nhe(k, GO, s * .74, .62, 0, .12, 1.24, .14)
    hop_nhe(k, GO, s * .74, .06, 0, .16, .12, 1.0)
k.ong(GO, [(-.74, .95, 0), (.74, .95, 0)], .05, 6)
k.xong(dam=.5, tia=10)

k = Khoi("bia-da")  # trụ đá chạm hoa văn, ô `den` phát sáng khi tối
k.hop("#8d8a7c", 0, .16, 0, 1.5, .34, 1.1, vat=.08, lech=.05).hop("#a39f8e", 0, 1.35, 0, .95, 2.1, .55, vat=.12, lech=.06)
k.hop("#8d8a7c", 0, 2.5, 0, 1.15, .28, .72, vat=.08)
for s in (1, -1):
    with k.o("den"):
        k.vanh("#ffcf6a", 0, 1.62, s * .285, .26, .028, rx=math.pi / 2, canh=20, ngang=4)
        for i in range(8):
            a = i * TAU / 8
            hop_nhe(k, "#ffcf6a", math.cos(a) * .15, 1.62 + math.sin(a) * .15, s * .285, .11, .03, .02, rz=a, day=True)
        for i in range(3):
            hop_nhe(k, "#ffcf6a", 0, .72 + i * .16, s * .285, .5 - i * .08, .035, .02, day=True)
k.cau("#6f9a4a", .5, 2.6, .2, .22, .1, .2, 1).cau("#6f9a4a", -.6, .34, .4, .25, .1, .16, 1)
k.xong(dam=.6, tia=10)

k = Khoi("binh-dau")
k.hop("#c9342b", 0, .3, 0, .42, .56, .24, vat=.05).hop("#a82822", 0, .64, 0, .3, .05, .06)
k.ong("#a82822", [(-.12, .56, 0), (-.12, .66, 0), (.12, .66, 0), (.12, .56, 0)], .025, 5)
k.ong("#ffd23f", [(.15, .56, 0), (.27, .72, 0)], .035, 6)
hop_nhe(k, "#ffe9a8", 0, .3, .125, .22, .2, .01, day=True)
k.xong(dam=.4, tia=6)

k = Khoi("rap-xiec")  # rạp xiếc sọc đỏ trắng, đường kính 18 m
n = 24
for i in range(n):
    c = "#e23b3b" if i % 2 else "#fff4de"
    a, b = i * TAU / n, (i + 1) * TAU / n
    P = lambda q, r, y: (math.cos(q) * r, y, math.sin(q) * r)
    if i not in (5, 6):
        k.them([P(a, 9, 0), P(b, 9, 0), P(b, 9.2, 3.6), P(a, 9.2, 3.6)], [[3, 2, 1, 0]], c)
    k.them([P(a, 9.5, 3.5), P(b, 9.5, 3.5), P(b, 5.4, 5.6), P(a, 5.4, 5.6)], [[3, 2, 1, 0]], c)
    k.them([P(a, 5.4, 5.6), P(b, 5.4, 5.6), P(b, .5, 9.6), P(a, .5, 9.6)], [[3, 2, 1, 0]], c)
    k.them([P(a, 9.5, 3.5), P(b, 9.5, 3.5), P((a + b) / 2, 9.55, 2.9)], [[0, 1, 2]], "#ffd23f")
    with k.o("den"):
        k.cau("#ffe08a", *P(a, 9.55, 3.6), .13, muc=1)
k.ong("#c9d2d8", [(0, 9, 0), (0, 12.4, 0)], .09, 6)
hai_mat(k, [(0, 12.3, 0), (0, 11.4, 0), (1.9, 11.85, 0)], "#ffd23f")
for s in (1, -1):
    k.ong("#ffd23f", [(s * 1.6, 0, 9.3), (s * 1.6, 3.4, 9.5)], .14, 8)
    k.cau("#e23b3b", s * 1.6, 3.7, 9.5, .3, muc=1)
hop_nhe(k, "#7a1f6b", 0, 4.25, 9.7, 5.2, 1.3, .16, day=True)
with k.o("den"):
    for i in range(9):
        k.cau("#ffe08a", -2.4 + i * .6, 4.98, 9.8, .1, muc=1).cau("#ffe08a", -2.4 + i * .6, 3.55, 9.8, .1, muc=1)
    for i in range(5):  # sao băng trên biển hiệu
        k.them([(math.cos(a) * r - 1.6 + i * .8, 4.25 + math.sin(a) * r, 9.8) for j in range(10) for a, r in [(math.pi / 2 + j * math.pi / 5, .34 if j % 2 == 0 else .15)]], [list(range(10))], "#ffd23f")
k.xong(dam=.35, tia=8, dat=False)

# ----- Khu vui chơi bên biển -----
MAU = ("#e23b3b", "#ffb52e", "#4fae4a", "#2f7fd6", "#8a5fd0", "#ef7fa6")
R = 13.0
k = Khoi("vong-quay-chan")  # chân đỡ, trục ở độ cao 15 m
for s in (1, -1):
    for q in (1, -1):
        k.ong("#f2f0ea", [(q * 6.5, 0, s * 2.6), (0, 15, s * 1.5)], .32, 8)
    k.ong("#d9d4c6", [(-3.2, 7.6, s * 2.05), (3.2, 7.6, s * 2.05)], .16, 6)
k.ong("#e23b3b", [(0, 15, -2), (0, 15, 2)], .6, 12)
hop_nhe(k, "#c9c3b2", 0, .18, 0, 16, .36, 7)
hop_nhe(k, "#2f7fd6", 6.4, 1.4, 4.4, 2.2, 2.4, 1.8)
hop_nhe(k, "#ffd23f", 6.4, 2.75, 4.4, 2.6, .3, 2.2)
k.xong(dam=.4, tia=8)
k = Khoi("vong-quay-banh")  # quay quanh trục z, tâm ở gốc
for s in (1, -1):
    k.vanh("#f2f0ea", 0, 0, s * 1.1, R, .16, rx=math.pi / 2, canh=48, ngang=5)
    k.vanh("#ef7fa6", 0, 0, s * 1.1, R * .62, .1, rx=math.pi / 2, canh=36, ngang=4)
    for i in range(12):
        a = i * TAU / 12
        k.ong("#f2f0ea", [(0, 0, s * 1.1), (math.cos(a) * R, math.sin(a) * R, s * 1.1)], .07, 4)
        with k.o("den"):
            for j in range(3):
                k.cau(MAU[(i + j) % 6], math.cos(a + j * .175) * R, math.sin(a + j * .175) * R, s * 1.32, .19, muc=1)
            k.cau("#ffe08a", math.cos(a) * R * .62, math.sin(a) * R * .62, s * 1.24, .15, muc=1)
            k.cau("#ffe08a", math.cos(a) * R * .82, math.sin(a) * R * .82, s * 1.2, .12, muc=1)
for i in range(12):
    a = i * TAU / 12
    k.ong("#c9d2d8", [(math.cos(a) * R, math.sin(a) * R, -1.2), (math.cos(a) * R, math.sin(a) * R, 1.2)], .09, 5)
k.xong(dam=0, dat=False)
k = Khoi("vong-quay-buong")  # buồng treo, móc ở gốc
with k.o("mau"):
    k.tien("#ffffff", [(-2.5, .55), (-2.35, .85), (-1.6, .95), (-1.55, .95)], 14)
    k.tien("#ffffff", [(-.62, 1.05), (-.5, .95), (-.2, .25), (-.1, .1)], 14)
for i in range(6):
    a = i * TAU / 6
    k.ong("#f2f0ea", [(math.cos(a) * .9, -1.6, math.sin(a) * .9), (math.cos(a) * .92, -.6, math.sin(a) * .92)], .04, 4)
k.ong("#c9d2d8", [(0, -.15, 0), (0, .05, 0)], .06, 5)
k.xong(dam=.3, tia=6, dat=False)

k = Khoi("du-quay-san")  # đu quay: sàn và mái quay cùng nhau
k.tien("#e8d5a8", [(.1, 5.2), (.4, 5.3), (.45, 5.2), (.46, .1)], 28)
k.tien("#ffb52e", [(.45, .8), (1.2, .7), (3.4, .7), (4.0, 1.1)], 16)
with k.o("den"):
    for i in range(16):
        a = i * TAU / 16
        k.cau("#ffe08a", math.cos(a) * 5.35, 4.02, math.sin(a) * 5.35, .13, muc=1)
        tam(k, "#bfe3f0", math.sin(a) * .74, 2.2, math.cos(a) * .74, .2, 1.4, a)
for i in range(16):
    a, b = i * TAU / 16, (i + 1) * TAU / 16
    P = lambda q, r, y: (math.cos(q) * r, y, math.sin(q) * r)
    k.them([P(a, 5.4, 4), P(b, 5.4, 4), P(b, .2, 6.2), P(a, .2, 6.2)], [[3, 2, 1, 0]], "#e23b3b" if i % 2 else "#fff4de")
    hai_mat(k, [P(a, 5.4, 4), P(b, 5.4, 4), P((a + b) / 2, 5.4, 3.45)], MAU[i % 6])
k.cau("#ffd23f", 0, 6.4, 0, .4, muc=2)
for i in range(8):  # ngựa và phượng nhún quanh cột vàng
    a = i * TAU / 8 + .2
    x, z = math.cos(a) * 3.9, math.sin(a) * 3.9
    k.ong("#ffd23f", [(x, .45, z), (x, 4.2, z)], .05, 6)
    with k.tai(x, 1.25 + (i % 2) * .3, z, ry=-a):
        c = ("#fff7ea", "#ef9fb8", "#a9d6ee", "#ffe3a0")[i % 4]
        k.cau(c, 0, 0, 0, .3, .34, .68, 2).ong(c, [(0, .15, .5), (0, .62, .82)], [.2, .13], 8).cau(c, 0, .74, .96, .13, .14, .26, 1)
        k.ong("#6b3a2a", [(0, .35, .45), (0, .84, .72)], [.05, .06], 5).ong("#6b3a2a", [(0, .12, -.62), (0, -.2, -.95)], [.09, .03], 5)
        hop_nhe(k, MAU[i % 6], 0, .3, -.05, .42, .1, .5, day=True)
        for sx in (1, -1):
            k.ong(c, [(sx * .15, -.15, .42), (sx * .17, -.5, .72), (sx * .17, -.72, .55)], [.09, .06, .05], 5).ong(c, [(sx * .15, -.15, -.42), (sx * .17, -.52, -.62), (sx * .17, -.82, -.52)], [.1, .06, .05], 5)
k.xong(dam=.4, tia=8, dat=False)

k = Khoi("cong-vui")  # cổng khu vui chơi
for s in (1, -1):
    with k.tai(s * 5, 0, 0):
        k.tien("#2f7fd6", [(0, 1.0), (.4, 1.0), (.5, .7), (5.2, .62), (5.4, .95), (5.6, .95)], 14)
        k.tien("#ffb52e", [(5.6, 1.15), (5.7, 1.1), (7.6, .06)], 14)
        for j in range(3):
            k.vanh("#fff4de", 0, 1.4 + j * 1.3, 0, .68, .09, canh=14, ngang=5)
k.ong("#e23b3b", [(-5, 5, 0), (-2.6, 6.2, 0), (0, 6.6, 0), (2.6, 6.2, 0), (5, 5, 0)], .3, 8)
with k.o("den"):
    for i in range(11):
        t = -1 + i * .2
        k.cau(MAU[i % 6], t * 4.6, 7.05 - 1.55 * t * t, 0, .3, muc=1)
k.xong(dam=.35, tia=6)

k = Khoi("bia-ban")  # bia tròn cho trò bắn ná
k.ong(GO, [(0, 0, 0), (0, 1.5, 0)], .05, 5)
with k.tai(0, 1.55, 0, rx=math.pi / 2):
    for i, (r, c) in enumerate(((.55, "#fff7ea"), (.44, "#e23b3b"), (.32, "#fff7ea"), (.2, "#e23b3b"), (.09, "#ffd23f"))):
        k.tien(c, [(-.04 + i * .012, r), (.03 + i * .012, r), (.032 + i * .012, 0)], 18)
k.xong(dam=0)

k = Khoi("hoa-dang")  # đèn hoa đăng thả nước
for i in range(8):
    a = i * TAU / 8
    k.la("#ef7fa6", (math.cos(a) * .1, .04, math.sin(a) * .1), (math.cos(a), .75, math.sin(a)), .32, .2, "#ffd6e4", -.3, dot=3)
with k.o("den"):
    k.tru("#ffd27a", 0, .16, 0, .05, .06, .2, 8).cau("#ffb52e", 0, .32, 0, .05, .09, .05, 1)
k.xong(dam=0)

k = Khoi("o-che")  # ô che mưa, cán ở gốc tay
with k.o("mau"):
    n = 10
    for i in range(n):
        a, b = i * TAU / n, (i + 1) * TAU / n
        V = [(0, 1.32, 0)] + [(math.cos(q) * r, y, math.sin(q) * r) for q in (a, b) for r, y in ((.42, 1.22), (.78, .98))]
        k.them(V, [[0, 3, 1], [1, 3, 4, 2]], np.array([mau("#ffffff") * (.86 if i % 2 else 1)] * 5))
k.ong("#4a3a2a", [(0, 0, 0), (0, 1.4, 0)], .018, 5)
k.xong(dam=0)

# ----- Muông thú ngoài khơi -----
k = Khoi("ca-heo")
P = [(0, 0, -1.25), (0, .08, -.7), (0, .12, 0), (0, .08, .6), (0, 0, .95)]
k.ong("#6f8ea6", P, [.09, .26, .36, .28, .14], 10).cau("#dfe9ee", 0, -.06, .3, .25, .22, .7, 2).ong("#6f8ea6", [(0, -.02, .9), (0, -.05, 1.28)], [.11, .045], 8)
hai_mat(k, [(0, .4, .15), (0, .4, -.25), (0, .78, -.35)], "#57748c")
for s in (1, -1):
    k.la("#57748c", (0, .02, -1.2), (s * .8, 0, -.6), .55, .28, dot=3, cong=0)
    k.la("#57748c", (s * .25, -.08, .35), (s * .9, -.5, -.3), .5, .22, dot=3, cong=0)
    k.cau("#1b1b22", s * .22, .1, .78, .035, muc=1)
k.xong(dam=0)

# ----- Xe mới -----
def cap_cuu(k):
    hop_nhe(k, "#e23b3b", 0, .98, -.4, 2.06, .16, 3.5, day=True)
    for s in (1, -1):
        hop_nhe(k, "#e23b3b", s * 1.025, 1.42, -.7, .02, .5, .16, day=True)
        hop_nhe(k, "#e23b3b", s * 1.025, 1.42, -.7, .02, .16, .5, day=True)
    with k.o("den"):
        hop_nhe(k, "#4a7dff", .45, 2.3, .9, .5, .16, .3)
        hop_nhe(k, "#ff4a3a", -.45, 2.3, .9, .5, .16, .3)
xe("xe-cuu-thuong", [(-2.5, .86, .42, 2.1), (-2.4, .98, .36, 2.24), (.9, .98, .36, 2.24), (1.2, .96, .36, 1.9), (1.75, .94, .38, 1.14), (2.4, .86, .42, .96), (2.5, .74, .5, .88)],
   [(.9, .95, 1.2, 2.06), (1.08, .94, 1.18, 2.0), (1.25, .93, 1.14, 1.84), (1.8, .84, 1.08, 1.22)], 1.0, z0=-2.5, z1=2.5, them=cap_cuu)

def cuu_hoa(k):
    hop_nhe(k, "#c9d2d8", 0, 2.3, -1.1, .9, .12, 4.6, day=True)
    for i in range(9):  # thang
        hop_nhe(k, "#e8edf0", 0, 2.42, -3.2 + i * .55, .86, .06, .08, day=True)
    for s in (1, -1):
        hop_nhe(k, "#e8edf0", s * .42, 2.44, -.95, .08, .12, 5.0, day=True)
        hop_nhe(k, "#ffd23f", s * 1.16, 1.0, -.6, .02, .14, 5.2, day=True)
        for z in (-2.6, -1.5, -.4):
            hop_nhe(k, "#8f979c", s * 1.155, 1.5, z, .03, .62, .9, day=True)
    with k.o("den"):
        hop_nhe(k, "#4a7dff", .5, 2.5, 2.2, .6, .18, .3)
        hop_nhe(k, "#ff4a3a", -.5, 2.5, 2.2, .6, .18, .3)
xe("xe-cuu-hoa", [(-3.5, 1.0, .5, 2.05), (-3.4, 1.13, .42, 2.2), (1.2, 1.13, .42, 2.2), (1.4, 1.12, .42, 2.36), (2.9, 1.12, .42, 2.36), (3.3, 1.08, .44, 1.3), (3.5, .98, .5, 1.2)],
   [(1.5, 1.09, 1.34, 2.2), (2.95, 1.08, 1.32, 2.16), (3.32, 1.0, 1.28, 1.42)], 1.14, z0=-3.5, z1=3.5, den=(.8, .8), them=cuu_hoa, bong=.44)

k = Khoi("khinh-khi-cau")  # khinh khí cầu: giỏ ở gốc, bóng cao 13 m
n = 16
S = [(2.6, .7), (3.6, 1.6), (5.2, 3.1), (7, 4.1), (9, 4.35), (10.8, 3.7), (12.2, 2.1), (12.8, .2)]
for i in range(n):
    a, b = i * TAU / n, (i + 1) * TAU / n
    V = [(math.cos(q) * r, y, math.sin(q) * r) for y, r in S for q in (a, b)]
    k.o_mau = "mau" if i % 2 else "goc"
    N = [(math.cos((a + b) / 2) * .9, (y - 7) / 9, math.sin((a + b) / 2) * .9) for y, r in S for _ in (0, 1)]
    k.them(V, [[2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1] for j in range(len(S) - 1)], "#ffffff" if i % 2 else "#fff0cf", np.array(N))
k.o_mau = "goc"
with k.o("den"):
    k.cau("#ff9a3a", 0, 2.5, 0, .16, .34, .16, 1)
hop_nhe(k, "#a8713d", 0, .1, 0, 1.7, .12, 1.7, day=True)
for s in (1, -1):
    hop_nhe(k, "#b9824a", s * .82, .55, 0, .1, .86, 1.74, day=True)
    hop_nhe(k, "#b9824a", 0, .55, s * .82, 1.74, .86, .1, day=True)
    k.ong("#6b3a2a", [(s * .84, 1.0, -.84), (s * .84, 1.0, .84)], .07, 6).ong("#6b3a2a", [(-.84, 1.0, s * .84), (.84, 1.0, s * .84)], .07, 6)
    for q in (1, -1):
        k.ong("#4a3a2a", [(s * .8, 1, q * .8), (s * .5, 2.7, q * .5)], .02, 3)
k.xong(dam=.3, tia=6)
xuat("vui-choi", 1.5)
