"""Nông trại Dì Tư: luống đất, bảy loại cây lúc lớn và lúc chín, nhà kho, giếng, máy bơm, sạp cân hàng.

Mỗi mô hình cây là sáu gốc trồng sẵn trên một luống 4 x 3 m. Chạy: python3 nong_trai.py  rồi  python3 dong_goi.py
"""
from nhe import *
import cay_that
from cay_that import *

don_canh()
mac_dinh(nau="dat", be="tranh", xam="kim-loai", xanh_la="la-xanh", trang="la-xanh")
DAT, DAT2, XANH, XANH2, LA2, DO, VANG, GO_, GO2, BAC = "#7a4a2a", "#5f3820", "#5fae3a", "#3f8a34", "#a8d85a", "#e23b2e", "#ffd23f", "#9a6236", "#6f4325", "#c9d2d8"
GOC = [(x, z) for z in (-.72, .72) for x in (-1.25, 0, 1.25)]

k = Khoi("luong-dat")
hop_nhe(k, DAT2, 0, .06, 0, 4.1, .12, 3.1)
for z in (-.72, .72):
    k.ong(DAT, [(-1.95, .12, z), (-.6, .15, z), (.7, .13, z), (1.95, .12, z)], .42, 8, det=.42)
nhe_xong(k, dam=.2, tia=4)


def cay_trong(ten, ve, xa=700, quay=1.3):
    """Sáu gốc trên một luống, mỗi gốc xoay và lệch chỗ một chút."""
    k = bat_dau(ten)
    for i, (x, z) in enumerate(GOC):
        with k.tai(x + gieo(.05), .24, z + gieo(.05), ry=i * quay + gieo(.3), s=1 + gieo(.07)):
            ve(k)
    xong(k, ao=.4, dat=False, xa=xa)


def gieo(r):
    return float(cay_that.g.uniform(-r, r))


def huong(a, y=0.0):
    return np.array([math.cos(a), y, math.sin(a)])


def mam(k):
    ong(k, "#8fae5a", [(0, -.05, 0), (.006, .06, 0), (0, .11, 0)], .008, 5, 3, chat="son")
    for a in (0, math.pi):  # hai lá mầm tròn, rồi cặp lá thật nhỏ hơn
        la(k, (0, .105, 0), huong(a, .35), .14, .075, "#5c8a38", "#8fb25a", .3, 3, 0, .2, "xeng")
        la(k, (0, .11, 0), huong(a + 1.5, 1.1), .10, .045, "#5f9238", "#a2c268", .3, 3)


def lua(chin):
    def ve(k):
        chum_lua(k, 24, .72, chin, 6 if chin else 0, .09)
    return ve


def rau(s, cuon):
    """Cải bắp: lá ngoài xoè to xanh sẫm phủ phấn, lá trong khum dần, bắp cuộn tròn."""
    def ve(k):
        for lop, (n, ngua, L, c, c2) in enumerate(((6, .30, .36, "#476b3c", "#7c9c62"), (6, .75, .31, "#54783f", "#8fab6a"), (5, 1.5, .25, "#6a8c48", "#a5bc78"))):
            for i in range(n):
                a = i * TAU / n + lop * .55 + gieo(.15)
                la(k, huong(a) * .02 + UP * .02 * lop, huong(a, ngua), L * s * (1 + gieo(.1)), L * s * .95, c, c2, .45 - .2 * lop, 4, .055, .16, "xeng", ngoc=.25 + .15 * lop)
        if cuon:
            with k.chat("la-xanh"):
                k.nan([((0, .13, 0), (.125, .11, .125), 0, "#9db878"), ((.03, .17, .02), (.09, .07, .09), .4, "#b4c78c")], luoi=.03, muot=3, giu=.5)
            for i in range(4):
                a = i * 1.7
                la(k, huong(a) * .10 + UP * .02, huong(a, 3.2), .21, .2, "#8aa862", "#b7c98e", .0, 4, .02, -.22, "xeng", len_=huong(a), phap=huong(a, .8))
    return ve


def bap(chin):
    def ve(k):
        h = 1.38 if chin else .92
        P = ong(k, "#6f8a42", [(0, -.05, 0), (.015, h * .5, 0), (0, h, 0)], [.024, .019, .009], 6, 6, "#8ea256", chat="son")
        for a in np.arange(5) * TAU / 5:  # rễ chân nơm
            ong(k, "#8a7a4c", [UP * .07, huong(a) * .05 - UP * .04], [.006, .003], 3, 1, chat="son", xa=False)
        for j in range(9 if chin else 7):  # lá mọc hai bên, bẹ ôm thân, phiến dài rủ, mép gợn
            a = j * math.pi + gieo(.45)
            y = h * (.12 + j * (.085 if chin else .12))
            la(k, huong(a) * .012 + UP * y, huong(a, 1.25 + .1 * j), (.70 if chin else .62) * (1 - .035 * j), .075, "#476f2c" if j or not chin else "#9c8a4c", "#8aa648" if j or not chin else "#c0ab6c", .95 - .05 * j, 7, .06, .22, "dai", ngoc=-.05)
        if chin:
            for a, y in ((.4, .52), (3.4, .68)):
                d = huong(a)
                g0 = d * .02 + UP * y
                with k.chat("la-xanh"):
                    ong(k, "#8aa04e", [g0, g0 + d * .035 + UP * .09, g0 + d * .07 + UP * .19, g0 + d * .085 + UP * .245], [.018, .034, .031, .012], 8, 6, "#b2b868", chat="la-xanh")
                ong(k, "#dcae34", [g0 + d * .062 + UP * .165, g0 + d * .083 + UP * .235, g0 + d * .097 + UP * .28], [.027, .024, .006], 9, 4, "#e8c858", chat="vay")
                for q in (-1, 1):
                    la(k, g0 + d * .03 + UP * .07, d * .35 + UP + huong(a + 1.57) * .18 * q, .21, .06, "#7f984a", "#b7b468", -.05, 3, 0, .3, len_=d)
                n = 9
                co(k, np.tile(g0 + d * .097 + UP * .27, (n, 1)), a + np.linspace(-1.6, 1.6, n), .09, .6, .005, "#8a4f2c", "#5c301c", 2, .9)
            n = 9  # cờ bắp
            co(k, np.tile(P[-1] - UP * .02, (n, 1)), np.arange(n) * 2.4, [.30, .26, .24] * 3, [.05, .35, .5] * 3, .014, "#a89a52", "#cbb478", 3, .3)
    return ve


def la_ca(k, y0, y1, n, r, co_, loai=LA_KEP, sac=("#c8d8b4", "#f4f4cc")):
    """Lá kép quanh thân, bằng thẻ lá, thêm khối xanh thay thế ở bản xa."""
    g = cay_that.g
    a = np.arange(n) * 2.39996
    y = np.linspace(y0, y1, n)
    D = np.stack([np.cos(a), .15 + 0 * a, np.sin(a)], 1)
    R = r * (1 - .45 * ((y - y0) / (y1 - y0 + 1e-6)))
    the(k, D * R[:, None] * .55 + np.outer(y, UP), D * .5 + UP * .8 + g.normal(0, .3, (n, 3)), co_ * g.uniform(.8, 1.15, n), loai, nhuom(sac, n) * (1.3 * g.uniform(.85, 1.1, (n, 1))), np.outer(y, UP) - UP * .25)
    mui(k, UP * (y0 + y1) / 2, (r * .66, (y1 - y0) / 2 + co_ * .1, r * .66), mau(loai[2]) * .8, loai[2], 2)


def ca_chua(chin):
    def ve(k):
        with k.chat("go-tron"):
            k.ong("#8a6a48", [(.05, -.05, .02), (.05, .93, .02)], .011, 4)
        P = ong(k, "#5f7a3a", [(0, -.05, 0), (.04, .3, .01), (.03, .6, .03), (.05, .84, .02)], [.012, .010, .008, .004], 5, 6, "#7f9a4c", chat="son")
        for y in (.3, .62):  # dây buộc vào cọc
            with k.chat("vai"), ban_gan(k):
                k.vanh("#c9b48a", .045, y, .02, .02, .004, canh=8, ngang=4)
        la_ca(k, .12, .84, 20 if chin else 22, .34, .36)
        for j in range(5 if chin else 0):  # chùm hai quả, quả thấp chín trước
            a, y = 1 + j * 2.4, .22 + j * .115
            for q in range(2):
                p = huong(a + q * .55) * (.17 + .02 * q) + UP * (y - q * .05)
                c = ("#b3261a", "#c23a1e", "#b52c1c", "#cf6a28", "#8f9a3c")[j]
                qua(k, p, (.044, .036, .044), c)
                for e in range(4):
                    la(k, p + UP * .031, huong(e * 1.57, .1), .04, .012, "#4f6f30", "#6f8c42", .5, 1)
                ong(k, "#6a8440", [P[2 + j // 2], (p + P[2 + j // 2]) / 2 + UP * .05, p + UP * .032], .004, 3, 3, chat="son", xa=False)
    return ve


def dua_hau(chin):
    def ve(k):
        for a, L in ((.3, .5), (2.4, .42), (4.4, .46)):
            d, n = huong(a), huong(a + 1.57)
            P = ong(k, "#6f8a48", [UP * .0, d * L * .35 + n * .07 + UP * .03, d * L * .7 - n * .06 + UP * .015, d * L + n * .04 + UP * .03], [.011, .009, .007, .003], 5, 7, "#93a860", chat="long")
            co(k, P[-2:], [a - .6, a + .8], .09, .5, .004, "#8fae5c", "#a8c070", 3, 1.2)  # tua cuốn
            for i in range(1, 7):
                b = a + (1 if i % 2 else -1) * 1.2 + gieo(.3)
                q = P[i] + huong(b) * .05 + UP * .075
                ong(k, "#7d9a50", [P[i], q], .004, 3, 1, chat="son", xa=False)
                for t in (-.95, 0, .95):  # lá xẻ ba thuỳ
                    la(k, q - huong(b) * .02, huong(b + t, .25), .15 if t else .19, .085, "#4c7040", "#86a066", .35, 2, .05, .1, "thuon", len_=UP)
        if chin:
            t, a = np.linspace(0, 1, 11), np.arange(28) * TAU / 28
            th = np.pi * (t * .98 + .01)
            V = np.stack([(np.sin(u) * np.cos(a), -np.cos(u) + 0 * a, np.sin(u) * np.sin(a)) for u in th], 0).transpose(0, 2, 1).reshape(-1, 3)
            soc = np.array([[(j % 4 == 0) * 1.0 + (j % 4 in (1, 3)) * (.45 + .3 * math.sin(i * 2.6 + j)) for j in range(28)] for i in range(11)]).ravel()
            C = tron("#8fa560", "#243f22", soc)  # sọc sẫm răng cưa trên nền xanh nhạt
            F = [[i * 28 + j, (i + 1) * 28 + j, (i + 1) * 28 + (j + 1) % 28, i * 28 + (j + 1) % 28] for i in range(10) for j in range(28)]
            with k.tai(.05, .155, .1, rz=1.15, ry=.5), k.chat("men"):
                with ban_gan(k):
                    k.them(V * (.17, .215, .17), F, C, V)
                with k.chi("xa"):
                    k.cau("#47632f", 0, 0, 0, .17, .215, .17, muc=2)
                ong(k, "#7d8a48", [(0, .21, 0), (.02, .25, .01), (.06, .27, .03)], [.012, .008, .007], 5, 3, chat="son")
    return ve


def huong_duong(chin):
    def ve(k):
        h = 1.42 if chin else .82
        P = ong(k, "#6b8540", [(0, -.05, 0), (.02, h * .5, 0), (0, h, 0), (0, h + .07, .035), (0, h + .055, .09)], [.024, .021, .016, .013, .018], 7, 8, "#86a052", chat="long")
        for j in range(8 if chin else 7):
            a, y = j * 2.39996 + gieo(.2), h * (.16 + j * .1)
            L = .30 - .013 * j
            q = huong(a) * .10 + UP * (y + .07)
            ong(k, "#7d9450", [UP * y, q], [.008, .005], 4, 1, chat="son", xa=False)
            la(k, q, huong(a, .25), L, L * .82, "#3f6229", "#7f984a", .55, 4, .035, .12, "tim")
        if chin:
            tam_, n = np.array([0, h + .06, .115]), dv((0, .12, 1))
            with k.tai(*tam_, rx=1.45):
                with k.chat("hat", co=.25):
                    k.tien("#3c2616", [(-.018, .10), (.004, .125), (.018, .10), (.012, .045), (.010, .002)], 20)
                with k.chat("vay", co=.15), ban_gan(k):
                    k.vanh("#8a5a1c", 0, .014, 0, .088, .016, canh=20, ngang=5)
                with k.chat("la-xanh"):
                    k.tien("#6f8c44", [(-.04, .03), (-.03, .10), (-.012, .135)], 14)
            bong(k, tam_, n, .25, 17, "#d08a12", "#f0b828", .30, .12, lop=2)
            for i in range(11):  # đài lá xanh phía sau
                a = i * TAU / 11
                la(k, tam_ - n * .02 + np.array([math.cos(a), math.sin(a), 0]) * .10, (math.cos(a), math.sin(a), -.1), .09, .045, "#5c7a38", "#86a050", .0, 1, len_=n)
        else:  # nụ còn khép
            with k.tai(0, h + .06, .09, rx=1.1), k.chat("la-xanh"):
                k.tien("#6b8a42", [(-.02, .02), (0, .055), (.035, .06), (.06, .03), (.065, .005)], 10)
                for i in range(9):
                    la(k, huong(i * TAU / 9) * .045, huong(i * TAU / 9, .9), .085, .035, "#5f8038", "#93aa58", .0, 2)
    return ve


def thanh_long(chin):
    def ve(k):
        tru_thanh_long(k, 1.12, .055, 11, .36, .62, 5 if chin else 0)
    return ve


CAY = {"cay-mam": mam, "cay-lua-lon": lua(0), "cay-lua-chin": lua(1), "cay-rau-lon": rau(.8, False), "cay-rau-chin": rau(1.12, True), "cay-bap-lon": bap(0), "cay-bap-chin": bap(1),
       "cay-ca-chua-lon": ca_chua(0), "cay-ca-chua-chin": ca_chua(1), "cay-dua-hau-lon": dua_hau(0), "cay-dua-hau-chin": dua_hau(1),
       "cay-huong-duong-lon": huong_duong(0), "cay-huong-duong-chin": huong_duong(1), "cay-thanh-long-lon": thanh_long(0), "cay-thanh-long-chin": thanh_long(1)}
for ten, ve in CAY.items():
    cay_trong(ten, ve, 1250 if "chin" in ten or "thanh" in ten else 800, 0 if "huong" in ten else 1.3)  # hướng dương cùng ngả về phía nắng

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
