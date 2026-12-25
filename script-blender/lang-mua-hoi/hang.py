"""Hang Sơn Rồng: cửa hang, nhũ đá, măng đá, cột đá, rồng đá, đàn đá, xe goòng, ga goòng, dơi, nấm sáng, đèn bão.

Chạy: python3 hang.py  rồi  python3 dong_goi.py
"""
from nhe import *
from thu_vien import _cau as bau

don_canh()
mac_dinh(nau="go-tron", be="dat-nung", xam="da", trang="dat-nung", xanh_la="la-xanh", toi="da")
DA, DA2, DA3, KEM, REU, GO, GO2, SAT, VANG = "#8c8478", "#a89f8f", "#6a6459", "#d8ccb2", "#6f9a55", "#8a5a34", "#b07a48", "#5b6474", "#ffc933"


def tang_da(k, x, y, z, rx, ry, rz, c1=DA3, c2=DA2, muc=2, hat=0.0):
    P, F = bau(muc)
    go = 1 + .16 * np.sin(P[:, 0] * 3.1 + hat * 7) * np.cos(P[:, 2] * 3.7 + P[:, 1] * 2.3 + hat * 3) + .07 * np.sin(P[:, 1] * 8 + hat)
    k.them(P * go[:, None] * (rx, ry, rz) + (x, y, z), F, np.array([tron(mau(c1), mau(c2), float(t)) for t in np.clip((P[:, 1] + 1) / 2 + .1 * np.sin(P[:, 0] * 9 + hat), 0, 1)]))


def nhu(k, x, y, z, r, dai, chieu, c=KEM, c2=DA2, nghieng=0.0, canh=9):
    """Nhũ (chieu = -1) hoặc măng (chieu = 1): thân thắt ngấn như nến chảy."""
    n = 8
    d = [(x + nghieng * (i / n) ** 2 * dai, y + chieu * dai * i / n, z) for i in range(n + 1)]
    k.ong(c2, d, [max(.012, r * (1 - i / n) ** .8 * (1 + .14 * math.sin(i * 2.6 + x * 3))) for i in range(n + 1)], canh, c2=c)


# Cửa hang: vòm đá rộng 15 m, miệng tối cao 6 m, dây leo, bảng gỗ và hai đèn bão.
k = Khoi("mieng-hang")
for i in range(11):
    a = math.pi * i / 10
    r = 5.7 + .5 * math.sin(i * 2.3)
    tang_da(k, r * math.cos(a), .4 + 5.6 * math.sin(a), -1.2 + .5 * math.sin(i * 1.7), 2.5 + .5 * math.sin(i * 3.1), 2.2 + .4 * math.cos(i * 2.2), 3.0, hat=i)
for i, (x, y, z, r) in enumerate(((-4.6, 3.2, -4.6, 4.4), (4.4, 3.4, -4.8, 4.6), (0, 7.4, -4.4, 4.2), (-8, 1, -3, 2.6), (8.2, .9, -3.2, 2.8), (0, 3, -7.6, 5.2))):
    tang_da(k, x, y, z, r, r * .92, r, hat=20 + i, muc=3)
k.them([(-4.4, 0, -1.7), (4.4, 0, -1.7), (4.4, 4.2, -1.7), (2.4, 5.9, -1.7), (-2.4, 5.9, -1.7), (-4.4, 4.2, -1.7)], [(0, 1, 2, 3, 4, 5)], "#0b0a10")
for i in range(9):
    x = -3.6 + i * .9
    nhu(k, x, 5.7 - abs(x) * .33, .3 + .3 * math.sin(i * 2), .24 + .06 * (i % 3), .9 + .6 * abs(math.sin(i * 1.9)), -1)
for i in range(12):
    a = math.pi * (.12 + .76 * i / 11)
    x, y = 6.4 * math.cos(a), 1.2 + 6.8 * math.sin(a)
    tang_da(k, x, y, .2, .95, .36, .8, "#4f7f42", "#83b35a", 1, i)
    if i % 2:
        k.ong("#4f7f42", [(x * .82, y - .5, 1.5), (x * .8, y - 1.3, 1.75), (x * .82, y - 2.0 - .5 * math.sin(i), 1.7)], [.05, .045, .02], 5)
for s in (-1, 1):
    k.ong(GO, [(s * 4.6, 0, 2.6), (s * 4.6, 2.3, 2.6), (s * 4.1, 2.5, 2.6)], .07, 6)
    k.tru(SAT, s * 4.1, 2.38, 2.6, .05, .16, .12, 8).tru(SAT, s * 4.1, 1.94, 2.6, .15, .15, .05, 8)
    with k.o("sang"):
        k.tru("#e8791f", s * 4.1, 2.15, 2.6, .12, .12, .34, 8)
k.hop(GO, 6.6, .75, 2.6, .14, 1.5, .14); k.hop(GO2, 6.6, 1.5, 2.68, 2.1, .8, .1)
for i in range(3):
    k.hop("#5a3a20", 6.6, 1.68 - i * .19, 2.74, 1.5 - i * .3, .06, .03)
k.xong(dam=.35, tia=2)

k = Khoi("nhu-tran")  # chùm nhũ treo trần, gốc ở y = 0, thả xuống
tang_da(k, 0, .1, 0, 1.5, .5, 1.3, DA3, DA, 2, 3)
for i in range(9):
    a, r = i * 2.4, .36 * math.sqrt(i)
    nhu(k, r * math.cos(a), .05, r * math.sin(a), .36 - .02 * i, 3.1 - .26 * i + .5 * math.sin(i * 3), -1)
k.xong(dam=.3, tia=1, dat=False)

k = Khoi("mang-da")  # cụm măng đá
tang_da(k, 0, .05, 0, 1.4, .35, 1.2, DA3, DA, 2, 5)
for i in range(6):
    a, r = i * 2.4 + .5, .42 * math.sqrt(i)
    nhu(k, r * math.cos(a), 0, r * math.sin(a), .44 - .04 * i, 2.5 - .33 * i, 1)
k.xong(dam=.3, tia=2)

k = Khoi("cot-da")  # cột đá nối nền với trần, cao 10 m, kéo dài được
R = [(0, 1.5), (.5, 1.15), (1.6, .82), (3, .68), (4.4, .6), (5.2, .57), (6.4, .66), (7.8, .86), (9.2, 1.25), (10, 1.7)]
k.tien(DA2, [(y, r * (1 + .07 * math.sin(y * 3))) for y, r in R], 18, dau=False, nep=.12, so_nep=9)
for i in range(7):
    a = i * TAU / 7
    k.ong(KEM, [(.95 * math.cos(a), .5 + .1 * i, .95 * math.sin(a)), (.68 * math.cos(a), 3.2, .68 * math.sin(a)), (.62 * math.cos(a), 6, .62 * math.sin(a)), (1.0 * math.cos(a), 9 - .12 * i, 1.0 * math.sin(a))], [.05, .1, .1, .05], 5)
k.xong(dam=.3, tia=2, dat=False)

# Rồng đá cuộn quanh viên ngọc, cao 11 m.
k = Khoi("rong-da")
than, day = [], []
for i in range(46):
    t = i / 45
    a = -.4 + t * TAU * 1.75
    r = 6.6 - 3.3 * t
    y = 1.0 + 1.5 * math.sin(t * TAU * 1.75 * 1.5) * (1 - t) * .5 + t ** 2.2 * 6.4
    than.append((r * math.cos(a), y, r * math.sin(a)))
    day.append(.25 + 1.0 * math.sin(min(1, t * 1.5 + .06) * math.pi / 2) - (.25 * max(0, t - .7) / .3))
k.ong(DA, than, day, 12, c2=DA2)
for i in range(2, 44, 2):  # vây lưng
    p, q = np.array(than[i]), np.array(than[i + 1])
    h = (q - p) / np.linalg.norm(q - p)
    k.la(DA3, p + (0, day[i] * .86, 0), (h * -.45 + (0, 1, 0)), .75, .8, None, .1, len_=h, dot=2)
    k.la(DA3, p + (0, day[i] * .86, 0), (h * -.45 + (0, 1, 0)), .75, .8, None, .1, len_=-h, dot=2)
dau = np.array(than[-1])
ngang = np.array([than[-1][0] - than[-3][0], 0, than[-1][2] - than[-3][2]])
ngang /= np.linalg.norm(ngang)
goc = math.atan2(ngang[0], ngang[2])
C, S = math.cos(goc), math.sin(goc)
D = lambda x, y, z: (dau[0] + x * C + z * S, dau[1] + y, dau[2] - x * S + z * C)
for x, y, z, rx, ry, rz in ((0, .25, .7, 1.05, .9, 1.35), (0, .1, 2.0, .7, .45, 1.15), (0, -.55, 1.7, .6, .28, 1.2), (.62, .75, .9, .4, .34, .45), (-.62, .75, .9, .4, .34, .45)):
    p = D(x, y, z)
    P, F = bau(3)
    V = P * (rx, ry, rz)
    V = np.stack([V[:, 0] * C + V[:, 2] * S, V[:, 1], -V[:, 0] * S + V[:, 2] * C], 1) + p
    k.them(V, F, np.array([tron(mau(DA3), mau(DA2), float(t)) for t in (P[:, 1] + 1) / 2]))
for s in (-1, 1):
    k.ong(KEM, [D(s * .4, .9, .1), D(s * .8, 1.7, -.8), D(s * 1.2, 2.2, -2.0), D(s * 1.1, 2.7, -3.0)], [.22, .18, .12, .03], 8)
    k.ong(KEM, [D(s * .8, 1.7, -.8), D(s * 1.3, 2.4, -.8), D(s * 1.4, 3.0, -.6)], [.13, .09, .02], 7)
    k.ong(DA2, [D(s * .45, -.05, 2.8), D(s * 1.4, .1, 3.3), D(s * 2.0, -.7, 2.9), D(s * 2.6, -.5, 2.2)], [.09, .07, .05, .015], 6)
    for i in range(5):
        k.ong(KEM, [D(s * .45, -.2, 1.5 + i * .3), D(s * .43, -.52, 1.5 + i * .3)], [.07, .01], 5)
    for i in range(4):
        k.la(DA3, D(s * .8, .3 - i * .25, .1 - i * .1), np.array(D(s * 1.6, .4 - i * .2, -1)) - np.array(D(0, 0, 0)), 1.3, .5, None, .1, dot=2)
    with k.o("sang"):
        p = D(s * .72, .84, 1.24)
        k.cau("#1fb8a0", *p, .2, .2, .2, 2)
for i in range(9):
    a = i * TAU / 9
    tang_da(k, 7.4 * math.cos(a), .3, 7.4 * math.sin(a), 1.3, .8, 1.1, hat=i)
k.tien(DA3, [(0, 2.2), (.4, 2.0), (1.1, 1.2), (1.5, .95)], 18)
with k.o("sang"):
    k.cau("#1f9fd0", 0, 2.5, 0, 1.12, 1.12, 1.12, 3)
k.xong(dam=.35, tia=2)

k = Khoi("gia-dan")  # giá đàn đá: hai thanh gỗ kê rơm
for z in (-.42, .42):
    k.ong(GO, [(-2.9, .55, z), (2.9, .55, z)], .09, 8)
    for x in (-2.6, 0, 2.6):
        k.ong(GO2, [(x, 0, z * 1.5), (x, .55, z)], .07, 6)
    for i in range(5):
        k.tru("#d9b45a", -2.2 + i * 1.1, .66, z, .2, .22, .1, 8)
k.xong(dam=.25, tia=2)
k = Khoi("thanh-dan")  # một thanh đá: đổi màu, kéo dài được
with k.o("mau"):
    P, F = bau(3)
    V = np.sign(P) * np.abs(P) ** .62 * (.43, .13, .95)
    V[:, 1] += .02 * np.sin(P[:, 0] * 5 + P[:, 2] * 7)
    k.them(V, F, "#ffffff")
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("xe-goong")  # xe goòng: mặt trước +z, sàn cao .62 m
with k.o("mau"):
    for x in (-.72, .72):
        k.hop("#ffffff", x, 1.0, 0, .1, .75, 2.0, rz=-.12 * (1 if x > 0 else -1))
    for z in (-1.0, 1.0):
        k.hop("#ffffff", 0, 1.0, z, 1.5, .75, .1)
k.hop(GO, 0, .64, 0, 1.4, .1, 1.95)
for x in (-.78, .78):
    k.hop(SAT, x, 1.38, 0, .12, .08, 2.15)
for z in (-1.04, 1.04):
    k.hop(SAT, 0, 1.38, z, 1.66, .08, .12)
    for x in (-.6, 0, .6):
        k.cau("#c9ccd2", x, 1.2, z * 1.055, .04, .04, .04, 1)
k.hop(SAT, 0, .5, 0, .9, .14, 2.2)
for z in (-.68, .68):
    k.ong(SAT, [(-.7, .3, z), (.7, .3, z)], .05, 6)
    for x in (-.66, .66):
        k.vanh("#3a404c", x, .3, z, .26, .06, rz=math.pi / 2, canh=16, ngang=5); k.ong("#7d8798", [(x - .04, .3, z), (x + .04, .3, z)], .2, 12)
k.tru(SAT, 0, 1.0, 1.16, .2, .2, .1, 12)
with k.o("sang"):
    k.cau("#f0a52e", 0, 1.0, 1.24, .16, .16, .08, 2)
k.xong(dam=.25, tia=2, dat=False)

k = Khoi("ga-goong")  # sân ga gỗ dài 7 m, cao .5 m, đứng bên phải đường ray
for i in range(9):
    k.hop(GO2 if i % 2 else "#a06c3e", 0, .46, -3.1 + i * .78, 2.6, .1, .72)
for x in (-1.1, 1.1):
    for z in (-3, 0, 3):
        k.hop(GO, x, .2, z, .16, .42, .16)
k.hop(GO, 1.1, 1.5, -3, .12, 2.1, .12); k.hop(GO, 1.1, 1.5, 3, .12, 2.1, .12); k.hop(GO2, 1.1, 2.4, 0, .1, .6, 3.6)
for i in range(4):
    k.hop("#5a3a20", 1.03, 2.4, -1.2 + i * .8, .03, .26, .5)
for z in (-3, 3):
    k.tru(SAT, .8, 2.42, z, .05, .15, .1, 8)
    k.ong(GO, [(1.1, 2.5, z), (.8, 2.5, z)], .04, 5)
    with k.o("sang"):
        k.tru("#e8791f", .8, 2.22, z, .11, .11, .3, 8)
k.xong(dam=.25, tia=2)

k = Khoi("nhu-vang")  # nhũ vàng: báu vật nhỏ
with k.o("sang"):
    for i in range(5):
        a, r = i * 2.4, .1 * math.sqrt(i)
        nhu(k, r * math.cos(a), 0, r * math.sin(a), .13 - .012 * i, .95 - .15 * i, 1, "#ffcf3f", "#e88a12", canh=7)
tang_da(k, 0, 0, 0, .34, .1, .3, DA3, DA, 1, 2)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("nam-sang")  # khóm nấm phát sáng
for i in range(5):
    a, r = i * 2.4, .17 * math.sqrt(i)
    x, z, h = r * math.cos(a), r * math.sin(a), .55 - .08 * i
    k.ong("#cfe8e4", [(x, 0, z), (x * 1.1, h, z * 1.1)], [.045, .03], 6)
    with k.o("sang"):
        k.tien(("#12a5a0", "#2f7fe0", "#8a4fd8")[i % 3], [(h - .03, .17), (h + .02, .19), (h + .1, .13), (h + .14, .02)], 10, tam=(x * 1.1, z * 1.1))
k.xong(dam=0, tia=1, dat=False)

k = Khoi("den-bao")  # đèn bão treo cọc
k.ong(GO, [(0, 0, 0), (0, 1.75, 0), (.32, 1.9, 0)], .05, 6)
k.tru(SAT, .32, 1.8, 0, .04, .13, .1, 8).tru(SAT, .32, 1.42, 0, .13, .13, .05, 8)
with k.o("sang"):
    k.tru("#e8791f", .32, 1.6, 0, .1, .1, .3, 8)
k.xong(dam=.2, tia=1)

k = Khoi("doi-than")
k.cau("#4a3b45", 0, 0, 0, .1, .1, .17, 2).cau("#5a4853", 0, .06, .17, .085, .085, .085, 2)
for s in (-1, 1):
    k.la("#4a3b45", (s * .05, .1, .17), (s * .3, 1, 0), .13, .07, None, 0, dot=2)
k.xong(dam=.1, tia=1, dat=False)
k = Khoi("doi-canh")  # một cánh, bản lề ở gốc, xoè về +x
V = [(0, 0, .12), (.3, .02, .2), (.62, 0, .1), (.52, 0, -.1), (.36, 0, -.04), (.26, 0, -.17), (.12, 0, -.08), (0, 0, -.12)]
k.them(V, [(0, 1, 2, 3, 4, 5, 6, 7)], "#5f4a58"); k.them(V, [(7, 6, 5, 4, 3, 2, 1, 0)], "#5f4a58")
k.xong(dam=0, tia=1, dat=False)

k = Khoi("khung-thap")  # khung gỗ thấp treo nhũ đá: xe goòng tới đây phải cúi đầu
for x in (-1.75, 1.75):
    k.hop(GO, x, 1.6, 0, .2, 3.2, .24)
    k.hop(GO2, x * .8, 2.7, 0, .12, .9, .14, rz=(.7 if x < 0 else -.7))
k.hop(GO, 0, 3.15, 0, 3.9, .26, .3)
for i in range(9):
    nhu(k, -1.35 + i * .34, 3.05, .04 * (-1) ** i, .17, 1.0 + .28 * math.sin(i * 2.1), -1)
for x in (-.9, 0, .9):
    k.hop("#d9483b", x, 2.98, .19, .34, .5, .02)
k.xong(dam=.25, tia=1, dat=False)

k = Khoi("da-chan")  # đống đá lăn chắn ray, cao .55 m: phải nhảy qua
for i, (x, z, r) in enumerate(((-.62, 0, .36), (0, .08, .42), (.6, -.04, .38), (-.3, -.4, .28), (.36, .42, .26))):
    tang_da(k, x, .16, z, r, r * .92, r, hat=i * 2)
k.ong(GO, [(-1.25, 0, 0), (-1.25, 1.5, 0)], .04, 6)
k.them([(-1.25, 1.5, 0), (-1.25, 1.05, 0), (-.7, 1.28, 0)], [(0, 1, 2)], "#e03a2c"); k.them([(-1.25, 1.5, 0), (-1.25, 1.05, 0), (-.7, 1.28, 0)], [(2, 1, 0)], "#e03a2c")
k.xong(dam=.2, tia=1, dat=False)

xuat("hang", 1.5)
