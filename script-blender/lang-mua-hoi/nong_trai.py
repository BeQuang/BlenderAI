"""Nông trại Dì Tư: luống đất, bảy loại cây lúc lớn và lúc chín, nhà kho, giếng, máy bơm, sạp cân hàng.

Mỗi mô hình cây là sáu gốc trồng sẵn trên một luống 4 x 3 m. Chạy: python3 nong_trai.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="dat", be="tranh", xam="kim-loai", xanh_la="la-xanh", trang="la-xanh")
DAT, DAT2, XANH, XANH2, LA2, DO, VANG, GO_, GO2, BAC = "#7a4a2a", "#5f3820", "#5fae3a", "#3f8a34", "#a8d85a", "#e23b2e", "#ffd23f", "#9a6236", "#6f4325", "#c9d2d8"
GOC = [(x, z) for z in (-.72, .72) for x in (-1.25, 0, 1.25)]

k = Khoi("luong-dat")
hop_nhe(k, DAT2, 0, .06, 0, 4.1, .12, 3.1)
for z in (-.72, .72):
    k.ong(DAT, [(-1.95, .12, z), (-.6, .15, z), (.7, .13, z), (1.95, .12, z)], .42, 8, det=.42)
nhe_xong(k, dam=.2, tia=4)


def cay(ten, ve, dam=.3):
    k = Khoi(ten)
    for i, (x, z) in enumerate(GOC):
        ve(k, x + rng.uniform(-.06, .06), .24, z + rng.uniform(-.05, .05), i * 1.3 + rng.uniform(0, 1))
    k.xong(dam=dam, tia=2, dat=False)


def vong(k, c, x, y, z, a0, n, dai, rong, ngua=.5, c2=None, dot=2, cong=.35):
    for j in range(n):
        a = a0 + j * TAU / n
        k.la(c, (x, y, z), (math.sin(a), ngua, math.cos(a)), dai, rong, c2, cong, dot=dot)


cay("cay-mam", lambda k, x, y, z, a: (k.ong(XANH, [(x, y - .05, z), (x, y + .12, z)], .025, 4), vong(k, LA2, x, y + .1, z, a, 3, .22, .1)))


def lua(chin):
    def ve(k, x, y, z, a):
        for j in range(9):
            b, r = a + j * .7, .06 + .2 * (j % 3) / 2
            px, pz, h = x + math.sin(b) * r, z + math.cos(b) * r, .62 + .12 * (j % 2)
            k.la("#d8c04a" if chin else XANH, (px, y - .04, pz), (math.sin(b) * .22, 1, math.cos(b) * .22), h, .05, "#f0dc78" if chin else LA2, .3, dot=3)
            if chin and j % 2 == 0:
                ux, uz = math.sin(b), math.cos(b)
                k.ong("#f2c230", [(px + ux * .1, y + h * .82, pz + uz * .1), (px + ux * .24, y + h * .9, pz + uz * .24), (px + ux * .36, y + h * .66, pz + uz * .36)], [.03, .055, .02], 5)
    return ve


cay("cay-lua-lon", lua(0)); cay("cay-lua-chin", lua(1))


def rau(s):
    def ve(k, x, y, z, a):
        vong(k, XANH2, x, y, z, a, 7, .42 * s, .24 * s, .35, XANH, 3)
        vong(k, LA2, x, y + .04, z, a + .4, 5, .3 * s, .2 * s, .9, "#d4f08a", 2)
        if s > .8:
            k.cau("#cdea86", x, y + .14, z, .15, .13, .15, 1)
    return ve


cay("cay-rau-lon", rau(.65)); cay("cay-rau-chin", rau(1.12))


def bap(chin):
    def ve(k, x, y, z, a):
        h = 1.5 if chin else 1.0
        k.ong(XANH, [(x, y - .05, z), (x + .02, y + h, z)], [.045, .025], 5)
        for j in range(6):
            b = a + j * 2.4
            k.la(XANH2 if j % 2 else XANH, (x, y + h * (.18 + j * .12), z), (math.sin(b), .75, math.cos(b)), .6, .11, LA2, .6, dot=3)
        if chin:
            for s in (0, 2.6):
                ux, uz = math.sin(a + s), math.cos(a + s)
                y0 = y + (.62 if s else .82)
                k.ong(VANG, [(x + ux * .06, y0, z + uz * .06), (x + ux * .13, y0 + .16, z + uz * .13), (x + ux * .17, y0 + .32, z + uz * .17)], [.07, .08, .03], 7)
                k.la(LA2, (x + ux * .04, y0 - .02, z + uz * .04), (ux * .5, 1, uz * .5), .26, .12, None, .2, dot=2)
            vong(k, "#e8c860", x, y + h, z, a, 4, .26, .035, 1.6, dot=2)
    return ve


cay("cay-bap-lon", bap(0)); cay("cay-bap-chin", bap(1))


def ca_chua(chin):
    def ve(k, x, y, z, a):
        k.ong(GO_, [(x, y - .05, z), (x, y + .95, z)], .025, 4)
        for j in range(8):
            b = a + j * 2.4
            k.la(XANH2 if j % 2 else XANH, (x, y + .16 + j * .09, z), (math.sin(b), .3, math.cos(b)), .36, .2, LA2, .4, dot=2)
        for j in range(6 if chin else 0):
            b = a + 1 + j * 2.1
            k.cau(DO if j < 5 else "#ff9a3c", x + math.sin(b) * .22, y + .2 + j * .1, z + math.cos(b) * .22, .095, .085, .095, 1)
    return ve


cay("cay-ca-chua-lon", ca_chua(0)); cay("cay-ca-chua-chin", ca_chua(1))


def dua_hau(chin):
    def ve(k, x, y, z, a):
        k.ong(XANH2, [(x - .4, y, z), (x - .1, y + .05, z + .12), (x + .2, y, z - .1), (x + .5, y + .02, z + .1)], .025, 4)
        for j in range(7):
            b = a + j * 1.9
            k.la(XANH if j % 2 else XANH2, (x + math.sin(b) * .2, y + .02, z + math.cos(b) * .2), (math.sin(b), .5, math.cos(b)), .32, .22, LA2, .4, dot=2)
        if chin:
            k.tien("#2f7a34", [(y - .1, .1), (y, .27), (y + .16, .32), (y + .33, .26), (y + .42, .06)], 14, tam=(x + .05, z + .08))
            for j in range(7):
                b = j * TAU / 7
                k.ong("#a9dd7c", [(x + .05 + math.sin(b) * r, y + h, z + .08 + math.cos(b) * r) for h, r in ((0, .275), (.16, .326), (.32, .268), (.42, .05))], .024, 3)
    return ve


cay("cay-dua-hau-lon", dua_hau(0)); cay("cay-dua-hau-chin", dua_hau(1))


def huong_duong(chin):
    def ve(k, x, y, z, a):
        h = 1.35 if chin else .85
        k.ong(XANH, [(x, y - .05, z), (x, y + h, z), (x, y + h + .06, z + .08)], [.045, .035, .03], 5)
        for j in range(5):
            b = a + j * 2.4
            k.la(XANH2, (x, y + .2 + j * h * .15, z), (math.sin(b), .35, math.cos(b)), .36, .22, XANH, .5, dot=2)
        if chin:
            for j in range(13):
                b = j * TAU / 13
                k.la("#ffc21f", (x + math.sin(b) * .13, y + h + .08 + math.cos(b) * .13, z + .13), (math.sin(b), math.cos(b), .18), .22, .11, "#ffe45c", .1, (0, 0, 1), dot=1)
            k.cau("#6b3a1c", x, y + h + .08, z + .12, .16, .16, .07, 1)
        else:
            k.cau(LA2, x, y + h + .06, z + .06, .1, .1, .08, 1)
    return ve


cay("cay-huong-duong-lon", huong_duong(0)); cay("cay-huong-duong-chin", huong_duong(1))


def thanh_long(chin):
    def ve(k, x, y, z, a):
        hop_nhe(k, "#b9b3a6", x, y + .5, z, .13, 1.1, .13)
        for j in range(8):
            b = a + j * TAU / 8
            ux, uz = math.sin(b), math.cos(b)
            k.ong(XANH2 if j % 2 else XANH, [(x + ux * .06, y + .98, z + uz * .06), (x + ux * .3, y + 1.14, z + uz * .3), (x + ux * .46, y + .86, z + uz * .46), (x + ux * .5, y + .5, z + uz * .5)], [.06, .065, .05, .03], 4, det=.6)
            if chin and j % 2 == 0:
                q = (x + ux * .5, y + .44, z + uz * .5)
                k.cau("#e8347f", *q, .1, .13, .1, 1)
                for i in range(4):
                    c = i * TAU / 4
                    k.la("#ff7fb0", (q[0], q[1] + .02, q[2]), (math.sin(c), -.9, math.cos(c)), .16, .06, "#a8d85a", .2, dot=1)
    return ve


cay("cay-thanh-long-lon", thanh_long(0)); cay("cay-thanh-long-chin", thanh_long(1))

k = Khoi("kho-thoc")  # kho thóc 9 x 7 m, cửa hướng +z
for i in range(18):
    x = -4.25 + i * .5
    for s in (-1, 1):
        if s < 0 or abs(x) > 1.7:
            hop_nhe(k, "#b8402e" if i % 2 else "#a83626", x, 1.9, s * 3.4, .5, 3.8, .16)
for i in range(14):
    z = -3.25 + i * .5
    for s in (-1, 1):
        hop_nhe(k, "#b8402e" if i % 2 else "#a83626", s * 4.42, 1.9, z, .16, 3.8, .5)
for s in (-1, 1):
    k.them(np.array([(-4.4, 3.8, s * 3.4), (4.4, 3.8, s * 3.4), (2.6, 5.4, s * 3.4), (-2.6, 5.4, s * 3.4)]), [[0, 1, 2, 3] if s > 0 else [3, 2, 1, 0]], "#a83626")
    k.them(np.array([(-2.6, 5.4, s * 3.4), (2.6, 5.4, s * 3.4), (0, 6.3, s * 3.4)]), [[0, 1, 2] if s > 0 else [2, 1, 0]], "#b8402e")
    for a, b in (((s * 4.9, 3.6), (s * 2.7, 5.5)), ((s * 2.8, 5.45), (0, 6.45))):
        dx, dy = b[0] - a[0], b[1] - a[1]
        hop_nhe(k, "#5a6b78", (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + .05, 0, math.hypot(dx, dy) + .1, .14, 7.8, rz=math.atan2(dy, dx), day=True)
    hop_nhe(k, "#f3ead6", s * 1.72, 1.7, 3.5, .22, 3.4, .14)
    # Hai cánh cửa mở ra
    with k.tai(s * 1.75, 0, 3.55, s * .5):
        hop_nhe(k, "#c2563c", s * .85, 1.6, 0, 1.6, 3.2, .1)
        for q in (-1, 1):
            hop_nhe(k, "#f3ead6", s * .85, 1.6, q * .06, 1.9, .14, .03, rz=.95 * q)
hop_nhe(k, "#f3ead6", 0, 3.42, 3.5, 3.7, .22, .14); hop_nhe(k, GO2, 0, .03, 0, 8.7, .06, 6.7)
hop_nhe(k, "#33241a", 0, 4.7, 3.42, 1.3, 1, .06); hop_nhe(k, "#f3ead6", 0, 4.7, 3.44, .1, 1.1, .06)
for i, (x, y, z) in enumerate(((-3, .5, -2.3), (-1.7, .5, -2.3), (-2.4, 1.4, -2.3), (3, .5, -2.2), (2.9, .5, -.9))):
    k.ong("#e8c45a", [(x - .6, y, z), (x + .6, y, z)], .48, 10); k.vanh("#b98a34", x, y, z, .485, .02, rz=math.pi / 2, canh=10, ngang=3)
nhe_xong(k, dam=.35, tia=6)

k = Khoi("gieng-nuoc")
k.tien("#a9a296", [(0, .95), (.8, .9), (.85, .98), (.95, .98), (.96, .78)], 14, dau=False); k.tru("#2f7fb0", 0, .55, 0, .8, .8, .04, 14); k.tien("#8a8478", [(.95, .78), (.5, .76)], 14, dau=False)
for s in (-1, 1):
    k.ong(GO2, [(s * .95, 0, 0), (s * .95, 2.2, 0)], .08, 6)
    hop_nhe(k, "#c2563c", 0, 2.42, s * .42, 2.5, .09, 1.05, rx=s * .55, day=True)
k.ong(GO_, [(-1.15, 1.75, 0), (1.15, 1.75, 0)], .08, 6); k.ong("#e8dcc0", [(0, 1.75, .06), (0, 1.1, .06)], .02, 4); k.tru(GO_, 0, .98, .06, .17, .13, .28, 8)
nhe_xong(k, dam=.4, tia=4)

k = Khoi("may-bom")
hop_nhe(k, "#3a3d46", 0, .1, 0, 1.3, .2, .8); hop_nhe(k, "#2f7fd6", -.15, .5, 0, .7, .6, .56); k.ong(BAC, [(.2, .5, 0), (.55, .5, 0)], .2, 10); k.vanh("#e23b2e", -.52, .55, 0, .24, .04, rz=math.pi / 2, canh=12, ngang=4)
k.ong("#4a4f58", [(.45, .5, 0), (.5, 1.1, 0), (.9, 1.25, 0)], .07, 6); k.ong("#4a4f58", [(-.1, .8, .1), (-.1, 1.2, .1), (-.2, 1.3, .1)], .04, 5)
nhe_xong(k, dam=.3, tia=2)

k = Khoi("voi-tuoi")  # cần tưới xoay giữa ruộng
k.ong(BAC, [(0, 0, 0), (0, 1.35, 0)], .05, 6); k.cau("#2f7fd6", 0, 1.38, 0, .11, .11, .11, 1)
for s in (-1, 1):
    k.ong("#2f7fd6", [(0, 1.38, 0), (s * .55, 1.48, 0), (s * .62, 1.6, 0)], .035, 5)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("sap-can")  # sạp cân nông sản: quầy, mái bạt, cân, sọt rau quả; người bán đứng phía -z
hop_nhe(k, GO_, 0, .5, 0, 3.4, 1, .9); hop_nhe(k, "#c98f4e", 0, 1.03, 0, 3.6, .1, 1.1)
for x in (-1.75, 1.75):
    for z in (-1.4, .6):
        k.ong(GO2, [(x, 0, z), (x, 2.6 - z * .12, z)], .06, 5)
for i in range(8):
    hop_nhe(k, "#fff4de" if i % 2 else "#3f9f5a", -1.75 + i * .5, 2.7, -.35, .5, .08, 2.7, rx=.12, day=True)
k.tru(BAC, -1.1, 1.14, 0, .22, .26, .14, 10); k.tru(BAC, -1.1, 1.42, 0, .32, .32, .04, 12); k.ong(BAC, [(-1.1, 1.2, 0), (-1.1, 1.42, 0)], .05, 5); k.ong("#ffffff", [(-1.1, 1.22, .22), (-1.1, 1.22, .3)], .15, 10)
for i, (c, n) in enumerate(((DO, 9), ("#ffb52e", 8), ("#e8347f", 7))):
    x = -.15 + i * .72
    k.tien("#c99a56", [(1.08, .22), (1.32, .32), (1.36, .33)], 10, tam=(x, .02))
    for j in range(n):
        a = j * 2.4
        r = .055 * math.sqrt(j) * 1.6
        k.cau(c, x + math.sin(a) * r, 1.38 + .05 * (j < 3), .02 + math.cos(a) * r, .085, .08, .085, 1)
for i, x in enumerate((-2.3, 2.35)):
    k.tien("#c99a56", [(0, .32), (.5, .45), (.55, .46)], 10, tam=(x, .3))
    for j in range(6):
        a = j * 1.05
        k.cau(XANH if i else "#f2c230", x + math.sin(a) * .22, .58, .3 + math.cos(a) * .22, .16, .15, .16, 1)
nhe_xong(k, dam=.4, tia=6)
xuat("nong-trai", 1.4)
