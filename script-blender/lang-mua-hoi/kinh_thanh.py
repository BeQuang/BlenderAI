"""Kinh Thành: tường thành, Ngọ Môn, điện Thái Hoà, Kỳ Đài, đỉnh đồng, nhà bát giác, ngựa, bia và cung tên.

Chạy: python3 kinh_thanh.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", be="dat-nung", xam="da", vang="vang", do="go-tron")
GACH, GACH2, DA, DA2, SON, SON2, VANG, NGOI, NGOI_X, DONG, GO, GO2, TRANG = "#a8553c", "#8c4431", "#cfc6b4", "#aba291", "#b3261e", "#7c1a16", "#f0b429", "#e8a21c", "#2f7f5f", "#6f7f5c", "#9a6a3e", "#5f3b22", "#f6f0e2"


def hai_mat(k, V, c):
    """Một miếng mỏng nhìn được cả hai mặt."""
    f = list(range(len(V)))
    k.them(V, [f], c).them(V, [f[::-1]], c)


k = Khoi("tuong-thanh")  # một đoạn tường dài 8 m theo x, cao 4 m, dày 1,8 m
hop_nhe(k, DA2, 0, .3, 0, 8, .6, 2.2)
hop_nhe(k, GACH, 0, 1.9, 0, 8, 2.8, 1.8)
for i in range(3):  # đường mạch gạch
    for s in (-1, 1):
        hop_nhe(k, GACH2, 0, 1.0 + i * .8, s * .91, 8, .07, .03)
hop_nhe(k, DA, 0, 3.36, 0, 8, .16, 2)
for i in range(4):
    for s in (-1, 1):
        hop_nhe(k, GACH, -3 + i * 2, 3.74, s * .75, 1.2, .6, .3)
nhe_xong(k, dam=.45, tia=6)

k = Khoi("vong-canh")  # chòi góc thành 5,4 m
hop_nhe(k, DA2, 0, .3, 0, 5.8, .6, 5.8)
hop_nhe(k, GACH, 0, 2.2, 0, 5.2, 3.4, 5.2, tren=(.94, .94))
hop_nhe(k, DA, 0, 3.98, 0, 5.3, .2, 5.3)
for x in (-1.5, 1.5):
    for z in (-1.5, 1.5):
        k.tru(SON, x, 5.1, z, .13, .14, 2.1, 7)
hop_nhe(k, SON2, 0, 6.1, 0, 3.5, .22, 3.5, day=True)
mai_ngoi(k, 5, 5, 1.7, .4, 6.2, up=.6, cot=.6, hang=3, c1=NGOI, o="goc", dau_dao=.6, bo=NGOI_X)
k.cau(VANG, 0, 8.15, 0, .2, .3, .2, 1)
nhe_xong(k, dam=.5, tia=8)

k = Khoi("ngo-mon")  # cổng chính rộng 34 m, lối giữa rộng 7,6 m cao 5 m; mặt tiền hướng +z
for s in (-1, 1):
    hop_nhe(k, DA2, s * 10.4, .3, 0, 13.4, .6, 9.4)
    hop_nhe(k, GACH, s * 10.4, 3.1, 0, 13.2, 5.6, 9)
    for z in (-4.52, 4.52):
        for i in range(5):
            hop_nhe(k, GACH2, s * 10.4, 1.1 + i * .95, z, 13.2, .07, .04)
        # cửa bên giả, vòm đá
        hop_nhe(k, "#2c1a16", s * 8.2, 1.7, z, 2.6, 3.4, .1)
        k.vanh(DA, s * 8.2, 3.4, z, 1.4, .18, rx=math.pi / 2, canh=12, ngang=4)
        with k.tai(s * 8.2, 3.4, z + (.05 if z > 0 else -.05), rx=math.pi / 2):
            k.tien("#2c1a16", [(-.05, 0), (-.05, 1.3), (.05, 1.3), (.05, 0)], 14)
        hop_nhe(k, DA, s * 4.05, 2.5, z, .5, 5, .3)
hop_nhe(k, GACH, 0, 5.5, 0, 7.8, .9, 9, day=True)
hop_nhe(k, SON2, 0, 5.4, 4.6, 5.4, .8, .12)
hop_nhe(k, VANG, 0, 5.4, 4.68, 4.8, .5, .04)
hop_nhe(k, DA, 0, 6.06, 0, 34.2, .3, 9.4)
for s in (-1, 1):  # lan can
    for i in range(18):
        hop_nhe(k, NGOI_X if i % 2 else VANG, -16.2 + i * 1.906, 6.6, s * 4.5, 1.3, .7, .12)
        hop_nhe(k, DA, -17.1 + i * 1.906, 6.7, s * 4.5, .26, 1, .26)
# Lầu Ngũ Phụng
for x in np.linspace(-13.5, 13.5, 10):
    for z in (-2.7, 2.7):
        k.tru(SON, x, 8, z, .18, .2, 3.6, 7)
hop_nhe(k, SON2, 0, 7.7, -.4, 22, 3, 3.2)
for i in range(9):
    with k.o("den"):
        hop_nhe(k, "#e8b04a", -9.6 + i * 2.4, 7.5, 1.24, 1.4, 1.9, .06)
hop_nhe(k, SON, 0, 9.75, 0, 28.4, .35, 6.2, day=True)
for s in (-1, 1):
    with k.tai(s * 10.6, 0, 0):
        mai_ngoi(k, 8.8, 8.2, 2, 5, 9.9, up=.7, cot=.7, hang=3, c1=NGOI_X, o="goc", dau_dao=.8, bo=VANG)
mai_ngoi(k, 15, 8.8, 1.7, 10.6, 9.95, up=.6, cot=.7, hang=3, c1=NGOI, o="goc", dau_dao=.6, bo="#fff0c0")
for x in (-4.6, -1.6, 1.6, 4.6):
    k.tru(SON, x, 12.1, 1.7, .15, .16, 1.6, 6)
hop_nhe(k, SON2, 0, 12.1, 0, 10, 1.6, 2.8)
with k.o("den"):
    for x in (-3.1, 0, 3.1):
        hop_nhe(k, "#e8b04a", x, 12.1, 1.44, 1.6, 1, .05)
mai_ngoi(k, 12.6, 6.6, 2.2, 7.8, 12.9, up=.8, cot=.7, hang=4, c1=NGOI, o="goc", dau_dao=.9, bo="#fff0c0")
k.cau(VANG, 0, 15.6, 0, .4, .5, .4, 1)
for s in (-1, 1):
    k.ong(NGOI_X, [(s * 3.6, 15.2, 0), (s * 3, 15.6, 0), (s * 2.2, 15.3, 0), (s * 1.4, 15.7, 0), (s * .9, 16, 0)], [.06, .13, .15, .15, .2], 6)
for s in (-1, 1):
    with k.o("sang"):
        k.cau("#ff5a3a", s * 3.1, 4.3, 4.9, .32, .42, .32, 1)
nhe_xong(k, dam=.5, tia=8)

k = Khoi("dien-thai-hoa")  # điện 32 x 18 m trên nền 1,2 m, bậc thềm trước cao dần; mặt tiền +z
hop_nhe(k, DA, 0, .6, 0, 34, 1.2, 20)
hop_nhe(k, DA2, 0, 1.22, 0, 33.4, .06, 19.4)
for s in (-1, 1):  # rồng đá hai bên bậc
    k.ong(NGOI_X, [(s * 4.6, 1.5, 9.8), (s * 4.6, 1.75, 10.6), (s * 4.6, 1.15, 11.4), (s * 4.6, 1.0, 12.2), (s * 4.6, 1.25, 12.7)], [.12, .2, .24, .26, .32], 7)
for i in range(4):
    hop_nhe(k, DA, 0, .15 + i * .3, 11.7 - i * .55, 8.6, .3, .6 + .0)
    hop_nhe(k, DA, 0, .15 + i * .3 - .15, 10.6, 8.6, .02, 1)
for x in np.linspace(-14.4, 14.4, 9):
    for z in (-7.4, 4.4, 7.6):
        k.tru(SON, x, 3.6, z, .27, .3, 4.8, 9)
        k.tru(VANG, x, 1.5, z, .33, .36, .3, 9)
        if z > 7:  # rồng vàng quấn cột
            k.ong(VANG, [(x + math.cos(a) * .32, 1.9 + a * .42, z + math.sin(a) * .32) for a in np.linspace(0, 7.6, 14)], .07, 4)
hop_nhe(k, SON2, 0, 3.6, -7.6, 29, 4.8, .3)
for s in (-1, 1):
    hop_nhe(k, SON2, s * 14.6, 3.6, -1.6, .3, 4.8, 12)
for i in range(8):  # cửa bức bàn mở phía sau hàng cột
    if i in (3, 4):
        continue
    hop_nhe(k, SON, -12.6 + i * 3.6, 3.2, 4.4, 3, 4, .1)
    with k.o("den"):
        hop_nhe(k, "#e8b04a", -12.6 + i * 3.6, 3.9, 4.46, 2.5, 1.9, .05)
hop_nhe(k, SON, 0, 6, 0, 30, .5, 16.6, day=True)
hop_nhe(k, VANG, 0, 6, 8.32, 29.4, .2, .05)
# ngai vàng
hop_nhe(k, SON2, 0, 1.4, -4.4, 6, .4, 4).hop(VANG, 0, 1.75, -4.6, 3.6, .3, 2.6)
hop_nhe(k, VANG, 0, 2.3, -4.8, 1.5, .8, 1.1)
hop_nhe(k, SON, 0, 3.2, -5.3, 1.7, 1.6, .18).cau(VANG, 0, 4.15, -5.3, .3, muc=1)
for s in (-1, 1):
    hop_nhe(k, VANG, s * .78, 2.85, -4.8, .14, .34, 1.1)
    k.tru(VANG, s * 2.6, 3.7, -4.4, .1, .1, 4.4, 6)
hop_nhe(k, VANG, 0, 5.6, -4.4, 6, .5, 3.6, day=True)
y = mai_ngoi(k, 34, 20.4, 2.4, 25, 6.3, up=1, cot=.8, hang=4, c1=NGOI, o="goc", dau_dao=1.1, bo="#fff0c0")
hop_nhe(k, SON2, 0, 9, 0, 25.4, 1.4, 9.4)
for i in range(11):
    hop_nhe(k, VANG if i % 2 else NGOI_X, -11.5 + i * 2.3, 9.1, 4.74, 1.8, .8, .06)
mai_ngoi(k, 28, 12.4, 3.4, 20, 9.7, up=1, cot=.8, hang=4, c1=NGOI, o="goc", dau_dao=1.1, bo="#fff0c0")
with k.tai(0, 14, 0, rx=math.pi / 2):  # mặt nguyệt
    k.tien("#ff7a3a", [(-.12, 0), (-.12, .8), (.12, .8), (.12, 0)], 16)
for s in (-1, 1):
    k.ong(NGOI_X, [(s * 8.5, 13.3, 0), (s * 7.4, 13.9, 0), (s * 6, 13.4, 0), (s * 4.6, 14, 0), (s * 3.2, 13.6, 0), (s * 2.2, 14.1, 0)], [.1, .22, .27, .28, .28, .36], 7)
    k.ong(VANG, [(s * 2.2, 14.3, .1), (s * 2.6, 14.9, .2)], [.08, .02], 4).ong(VANG, [(s * 2.2, 14.3, -.1), (s * 2.6, 14.9, -.2)], [.08, .02], 4)
nhe_xong(k, dam=.55, tia=8)

k = Khoi("ky-dai")  # kỳ đài ba tầng 18 m, cột cờ ngũ sắc cao 24 m
for i, (w, h, y) in enumerate(((18, 2.4, 1.2), (12.4, 2.4, 3.6), (7.4, 2.4, 6))):
    hop_nhe(k, GACH, 0, y, 0, w, h, w, tren=(.95, .95))
    hop_nhe(k, DA, 0, y + h / 2 - .1, 0, w * .96, .22, w * .96)
    for a in range(4):
        for j in range(int(w / 1.7)):
            u = -w * .46 + (j + .5) * w * .92 / int(w / 1.7)
            hop_nhe(k, GACH, u * math.cos(a * TAU / 4) + w * .465 * math.sin(a * TAU / 4), y + h / 2 + .3, -u * math.sin(a * TAU / 4) + w * .465 * math.cos(a * TAU / 4), .9, .6, .22, ry=a * TAU / 4)
hop_nhe(k, "#2c1a16", 0, 1, 8.92, 1.8, 2, .1)
k.tru(TRANG, 0, 12.4, 0, .22, .34, 10.4, 9).tru(TRANG, 0, 20.6, 0, .12, .2, 6.4, 8).cau(VANG, 0, 24, 0, .3, muc=1)
nhe_xong(k, dam=.45, tia=8)

k = Khoi("co-ngu-sac")  # lá cờ hội năm màu 6 m, mép trái ở gốc; răng cưa quanh viền
for i, (c, r) in enumerate((("#e02a22", 1), ("#ffd23f", .8), ("#2f7fd6", .6), ("#3fae5a", .4), ("#fff6e0", .2))):
    for s in (-1, 1):
        hop_nhe(k, c, 3, 0, s * (.012 + i * .012), 6 * r, 4.4 * r, .01, day=True)
for i in range(9):
    for s in (-1, 1):
        x = .35 + i * .66
        hai_mat(k, [(x - .3, s * 2.2, 0), (x + .3, s * 2.2, 0), (x + .12, s * 2.62, 0)], "#ffd23f")
for i in range(6):
    y = -1.8 + i * .72
    hai_mat(k, [(6, y - .3, 0), (6, y + .3, 0), (6.45, y, 0)], "#ffd23f")
nhe_xong(k, dam=.1, tia=4, dat=False)

k = Khoi("dinh-dong")  # đỉnh đồng cao 2,3 m
hop_nhe(k, DA, 0, .16, 0, 1.9, .32, 1.9)
for i in range(3):
    a = i * TAU / 3
    k.ong(DONG, [(math.sin(a) * .62, .3, math.cos(a) * .62), (math.sin(a) * .52, .6, math.cos(a) * .52), (math.sin(a) * .58, 1, math.cos(a) * .58)], [.13, .1, .15], 7)
k.tien(DONG, [(.85, 0), (.9, .5), (1.15, .76), (1.55, .8), (1.75, .68), (1.86, .7), (1.92, .8), (1.98, .8), (1.98, .66), (1.7, .55), (1.6, 0)], 18)
k.vanh("#8f9a6a", 0, 1.36, 0, .8, .05, canh=18, ngang=4)
for s in (-1, 1):
    k.ong(DONG, [(s * .56, 1.95, 0), (s * .62, 2.3, 0), (s * .62, 2.3, .0), (s * .4, 2.32, 0), (s * .42, 1.95, 0)], .07, 5)
nhe_xong(k, dam=.5, tia=10)

k = Khoi("tuong-quan")  # tượng quan đá chầu, 2,1 m
hop_nhe(k, DA2, 0, .15, 0, 1, .3, 1)
k.tien("#b7afa0", [(.3, .42), (.8, .34), (1.35, .33), (1.6, .2), (1.66, .1)], 10)
k.cau("#c2baa9", 0, 1.84, 0, .19, .22, .19, 1)
hop_nhe(k, "#a39b8b", 0, 2.03, -.02, .4, .16, .36).hop("#a39b8b", 0, 2.12, -.1, .3, .2, .16)
for s in (-1, 1):
    hop_nhe(k, "#a39b8b", s * .34, 2.0, -.06, .32, .06, .1)
    k.ong("#b7afa0", [(s * .32, 1.5, 0), (s * .42, 1.2, .12), (s * .08, 1.22, .36)], [.13, .15, .13], 6)
hop_nhe(k, DA, 0, 1.42, .42, .1, .6, .04)
nhe_xong(k, dam=.5, tia=8)

k = Khoi("nha-bat-giac")  # nhà bát giác 8 m trên hồ sen
k.tru(DA, 0, .4, 0, 4.4, 4.6, .8, 8)
for i in range(8):
    a = (i + .5) * TAU / 8
    k.tru(SON, math.sin(a) * 3.4, 2.4, math.cos(a) * 3.4, .15, .16, 3.2, 7)
    b = i * TAU / 8
    if i:
        with k.tai(math.sin(b) * 3.15, 1.3, math.cos(b) * 3.15, ry=b):
            hop_nhe(k, SON, 0, .15, 0, 2.5, .1, .12, day=True).hop(NGOI_X, 0, -.2, 0, 2.4, .5, .05)
    with k.o("sang"):
        k.cau("#ffb04a", math.sin(b) * 3.7, 3.4, math.cos(b) * 3.7, .2, .28, .2, 1)
for y, R, r, h in ((3.9, 4.9, 2.4, 1.3), (5.7, 3.1, .15, 1.7)):
    for i in range(8):
        a, b = (i - .5) * TAU / 8, (i + .5) * TAU / 8
        P = [(math.sin(a) * R, y + .25, math.cos(a) * R), (math.sin((a + b) / 2) * R * .95, y, math.cos((a + b) / 2) * R * .95), (math.sin(b) * R, y + .25, math.cos(b) * R), (math.sin(b) * r, y + h, math.cos(b) * r), (math.sin(a) * r, y + h, math.cos(a) * r)]
        hai_mat(k, P, NGOI if i % 2 else "#dc951a")
        k.ong(NGOI_X, [P[2], P[3]], .09, 4)
k.tru(SON2, 0, 5.35, 0, 2.2, 2.2, .8, 8).cau(VANG, 0, 7.6, 0, .24, .4, .24, 1)
nhe_xong(k, dam=.5, tia=8)

k = Khoi("binh-phong")  # bình phong đá 7 m chạm chữ thọ
hop_nhe(k, DA2, 0, .3, 0, 7.4, .6, 1.2)
hop_nhe(k, TRANG, 0, 1.9, 0, 6.6, 2.8, .5)
hop_nhe(k, NGOI, 0, 3.4, 0, 7.2, .3, .9, tren=(.96, .3))
for s in (-1, 1):
    with k.tai(0, 1.9, s * .28, ry=0 if s > 0 else math.pi):
        k.vanh(SON, 0, 0, 0, 1, .09, rx=math.pi / 2, canh=20, ngang=4)
        for i in range(4):
            hop_nhe(k, SON, 0, -.6 + i * .4, 0, 1.1 - abs(i - 1.5) * .25, .12, .06)
        hop_nhe(k, SON, 0, 0, 0, .12, 1.5, .06)
        for q in (-1, 1):
            hop_nhe(k, NGOI_X, q * 2.3, 0, 0, 1.3, 1.7, .04)
nhe_xong(k, dam=.4, tia=8)


def nguoi_ngua(k, m, bom, yen=True):
    """Thân ngựa không chân: chân là mô hình riêng để phi nước đại."""
    k.nan([((0, 1.32, -.5), (.34, .38, .48), 0, m), ((0, 1.3, .1), (.33, .37, .6), 0, m), ((0, 1.36, .6), (.3, .4, .34), 0, m)], .07, 6, .3)
    k.ong(m, [(0, 1.45, .66), (0, 1.85, .98), (0, 2.12, 1.14)], [.27, .2, .15], 9)
    k.ong(m, [(0, 2.2, 1.06), (0, 2.12, 1.34), (0, 1.92, 1.68), (0, 1.86, 1.78)], [.14, .16, .11, .09], 8)
    k.cau("#2a2020", 0, 1.86, 1.8, .085, .07, .06, 1)
    for s in (-1, 1):
        k.ong(m, [(s * .09, 2.3, 1.06), (s * .11, 2.5, 1.08)], [.05, .015], 5)
        k.cau("#17131a", s * .14, 2.14, 1.34, .03, muc=1)
    for i in range(9):  # bờm
        t = i / 8
        k.la(bom, (0, 2.36 - t * .8, 1.06 - t * .5), (0, .1, -1), .34, .2, cong=.9)
    for i in range(6):  # đuôi
        k.la(bom, ((i - 2.5) * .03, 1.6, -.93), ((i - 2.5) * .1, .25, -1), .95, .16, cong=1.5)
    if yen:
        k.nan([((0, 1.5, .0), (.36, .24, .4), 0, "#c9304b")], .06, 4, .3)
        k.nan([((0, 1.73, -.02), (.2, .08, .3), 0, GO2)], .05, 4, .3)
        k.ong(VANG, [(-.13, 1.98, 1.5), (0, 2.06, 1.52), (.13, 1.98, 1.5)], .02, 4)
        for s in (-1, 1):
            k.ong(GO2, [(s * .13, 1.98, 1.5), (s * .24, 1.9, .9), (s * .1, 1.95, .35)], .018, 4)
            k.ong(GO2, [(s * .34, 1.5, .1), (s * .4, 1.0, .12)], .02, 4).vanh(VANG, s * .4, .93, .12, .08, .02, ry=math.pi / 2, rx=math.pi / 2, canh=8, ngang=4)


for ten, m, bom in (("ngua", "#8a4f2c", "#2c1c18"), ("ngua-trang", "#efe8dc", "#cfc4b4")):
    k = Khoi(ten)
    nguoi_ngua(k, m, bom)
    k.xong(dam=.4, tia=8, dat=False)
    k = Khoi(ten + "-dui")  # khớp háng ở gốc
    k.tien(m, [(-.52, .075), (-.3, .1), (-.05, .15), (.1, .14), (.16, 0)], 8)
    k.xong(dam=.2, tia=6, dat=False)
    k = Khoi(ten + "-cang")  # khớp gối ở gốc
    k.tien(m, [(-.42, .05), (-.2, .05), (.02, .078), (.05, 0)], 8)
    k.tien("#2a2020", [(-.56, .085), (-.52, .085), (-.42, .058), (-.41, 0)], 8)
    k.xong(dam=.2, tia=6, dat=False)

k = Khoi("bia-cung")  # bia rơm tròn đường kính 1,5 m, tâm cao 1,5 m, mặt +z
with k.tai(0, 1.5, 0, rx=math.pi / 2):
    k.tien("#d9b45a", [(-.16, 0), (-.16, .75), (0, .78), (.02, .74)], 22, dau=False)
    for i, (r, c) in enumerate(((.74, "#f6f0e2"), (.56, "#2f7fd6"), (.37, "#e02a22"), (.18, "#ffd23f"))):
        k.tien(c, [(.02 + i * .008, r), (.021 + i * .008, 0)], 22, dau=False)
for s in (-1, 1):
    k.ong(GO, [(s * .2, 2.1, -.2), (s * .62, 0, .1)], .05, 5)
k.ong(GO, [(0, 2.1, -.2), (0, 0, -.8)], .05, 5)
nhe_xong(k, dam=.3, tia=8)

k = Khoi("cung")  # cây cung cầm tay cao 1,3 m, thân cung ở gốc, dây phía -z
k.ong(GO2, [(0, .66, -.3), (0, .58, -.16), (0, .34, .0), (0, 0, .02), (0, -.34, .0), (0, -.58, -.16), (0, -.66, -.3)], [.012, .02, .026, .032, .026, .02, .012], 6)
k.ong(SON, [(0, .1, .02), (0, -.1, .02)], .04, 6).ong(TRANG, [(0, .65, -.29), (0, -.65, -.29)], .006, 3)
k.xong(dam=.1, tia=4, dat=False)

k = Khoi("mui-ten")  # mũi tên dài 0,9 m hướng +z, gốc ở giữa
k.ong(GO, [(0, 0, -.42), (0, 0, .4)], .013, 4).ong("#3a3f48", [(0, 0, .38), (0, 0, .5)], [.035, .002], 4)
for i in range(3):
    a = i * TAU / 3
    hai_mat(k, [(0, 0, -.42), (math.sin(a) * .07, math.cos(a) * .07, -.42), (math.sin(a) * .06, math.cos(a) * .06, -.26), (0, 0, -.2)], "#e02a22")
k.xong(dam=0, tia=4, dat=False)

k = Khoi("ban-thi")  # chiếu thi: bàn thấp, giấy, bút, nghiên
hop_nhe(k, "#d9b45a", 0, .02, 0, 1.6, .04, 1.8)
hop_nhe(k, GO, 0, .42, .3, 1.3, .08, .6, day=True)
for x in (-.55, .55):
    hop_nhe(k, GO2, x, .2, .3, .08, .4, .5)
hop_nhe(k, TRANG, -.1, .47, .3, .6, .02, .42).hop("#22242a", .42, .5, .22, .2, .06, .16).ong(GO2, [(.36, .52, .42), (.52, .5, .3)], .012, 4)
nhe_xong(k, dam=.2, tia=6)

k = Khoi("san-chau")  # sân đại triều lát đá 15 x 36 m, lối giữa sẫm hơn
hop_nhe(k, "#9d9584", 0, .02, 0, 15, .1, 36)
for i in range(6):
    for j in range(15):
        hop_nhe(k, ("#d8cfbc", "#cfc5b0", "#c6bca6")[(i * 7 + j * 5) % 3] if i not in (2, 3) else ("#c9a98a", "#c09e7e")[(i + j) % 2], -6.2 + i * 2.48, .075, -16.8 + j * 2.4, 2.36, .02, 2.28)
nhe_xong(k, dam=.1, tia=4)

k = Khoi("boc-vai")  # cái bọc vải thắt nút, thò ra cuộn giấy và cái bay thợ hồ
k.cau("#2f3550", 0, .2, 0, .28, .2, .24, 2)
for s in (-1, 1):
    k.ong("#3d4566", [(0, .38, 0), (s * .1, .48, .02), (s * .2, .44, .05)], [.06, .05, .01], 6)
k.ong("#f4ecd6", [(-.3, .3, .1), (.3, .42, -.1)], .05, 8).ong(GO, [(.05, .3, .2), (.2, .5, .32)], .025, 5)
hop_nhe(k, "#b8c0c8", .27, .58, .39, .12, .02, .18, day=True, rx=-.7)
k.xong(dam=.3, tia=6)

k = Khoi("chong-ngoi")  # chồng ngói lưu ly trên kệ gỗ
hop_nhe(k, GO2, 0, .08, 0, 1, .1, .8, day=True)
for i in range(6):
    for j in range(4):
        hop_nhe(k, (NGOI, "#dc951a", "#f0b429")[(i + j) % 3], -.36 + j * .24, .18 + i * .1, .02 * (i % 2), .22, .06, .7, day=True)
k.xong(dam=.3, tia=6)

k = Khoi("cot-chong")  # cây chống xiên 3,4 m tựa vào mái, chân kê đá
hop_nhe(k, DA2, 0, .12, 0, .6, .24, .6)
k.ong(GO, [(0, .2, 0), (0, 3.4, -.9)], .1, 7).ong(GO2, [(-.5, .1, .1), (0, 1.7, -.4)], .06, 6).ong(GO2, [(.5, .1, .1), (0, 1.7, -.4)], .06, 6)
k.vanh("#d9c7a0", 0, 1.7, -.4, .12, .03, canh=10, ngang=4)
k.xong(dam=.3, tia=6)
xuat("kinh-thanh", 1.2)
