"""Nông trại Dì Tư: luống đất, bảy loại cây lúc lớn và lúc chín, nhà kho, giếng, máy bơm, sạp cân hàng.

Mỗi mô hình cây là sáu gốc trồng sẵn trên một luống 4 x 3 m. Chạy: python3 nong_trai.py  rồi  python3 dong_goi.py
"""
from nhe import *
import cay_that
from cay_that import *
from mat_sau import cua_sau, ong_sau, so_sau

don_canh()
mac_dinh(nau="dat", be="tranh", xam="kim-loai", xanh_la="la-xanh", trang="la-xanh")
DAT, DAT2, XANH, XANH2, LA2, DO, VANG, GO_, GO2, BAC = "#7a4a2a", "#5f3820", "#5fae3a", "#3f8a34", "#a8d85a", "#e23b2e", "#ffd23f", "#9a6236", "#6f4325", "#c9d2d8"
GOC = [(x, z) for z in (-.72, .72) for x in (-1.25, 0, 1.25)]

def ro_tre(k, x, y, z, r0, r1, h, c="#b8935a"):
    """Rổ, sọt tre đan: thân thuôn, cạp quấn, nan đứng nổi."""
    with k.chat("tranh"):
        k.tien(c, [(y, r0), (y + h * .5, r0 + (r1 - r0) * .62), (y + h, r1), (y + h, r1 * .94), (y + h * .72, r1 * .86)], 10, tam=(x, z), dau=False)
        k.tien(tron(c, "#3a2a18", .5), [(y + h * .72, r1 * .87), (y + h * .721, .001)], 10, tam=(x, z), dau=False)
        k.vanh(tron(c, "#ffffff", .1), x, y + h, z, r1, .018, canh=16, ngang=5)
        with k.chi("gan"):
            k.vanh(c, x, y + h * .4, z, r0 + (r1 - r0) * .5 + .008, .01, canh=16, ngang=4)


k = Khoi("luong-dat")  # hai luống đất cày: rãnh thấp, mặt lổn nhổn cục đất
nx, nz = 27, 20
X, Z = np.meshgrid(np.linspace(-2.05, 2.05, nx + 1), np.linspace(-1.55, 1.55, nz + 1), indexing="ij")
bo_ = np.clip(np.minimum(2.05 - abs(X), 1.55 - abs(Z)) / .22, 0, 1)
goi = np.clip(1 - ((abs(Z) - .72) / .56) ** 2, 0, 1) ** .7 * np.clip((2.05 - abs(X)) / .3, 0, 1)
nhieu = rng_uv.uniform(-1, 1, X.shape)
Y = .02 + bo_ * .07 + goi * .215 + nhieu * .026 * bo_ + .012 * np.sin(X * 5 + Z * 3) * bo_
V = np.stack([X + rng_uv.uniform(-.03, .03, X.shape) * bo_, Y, Z + rng_uv.uniform(-.03, .03, X.shape) * bo_], -1).reshape(-1, 3)
C = np.stack([mau("#5b3b26") * (.62 + .42 * g + .16 * n) for g, n in zip(goi.ravel(), nhieu.ravel())])
F = [[i * (nz + 1) + j, i * (nz + 1) + j + 1, (i + 1) * (nz + 1) + j + 1, (i + 1) * (nz + 1) + j] for i in range(nx) for j in range(nz)]
ix, iz = [0, 3, 14, 24, 27], [0, 2, 5, 8, 10, 12, 15, 18, 20]
gi = [i * (nz + 1) + j for i in ix for j in iz]
with k.chat("dat"):
    k.them(V, F, C, nhe=(V[gi], [[i * 9 + j, i * 9 + j + 1, i * 9 + j + 10, i * 9 + j + 9] for i in range(4) for j in range(8)], gi))
    with k.chi("gan"):
        for _ in range(5):
            x, z = rng_uv.uniform(-1.8, 1.8), rng_uv.choice([-1, 1]) * rng_uv.uniform(.35, 1.2)
            k.cau("#5b3b26", x, .27 - .3 * (abs(z) - .72) ** 2, z, .045, .035, .05, 1)
k.xong(ao=.4, dam=.3, tia=16)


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

k = Khoi("kho-thoc")  # kho thóc 9 x 7 m vách ván sơn cũ, mái tôn gãy, cửa hướng +z
SON_, GO_K = "#8a4334", "#6d5038"
doc = lambda x: 6.3 - .9 / 2.6 * abs(x) if abs(x) <= 2.6 else 5.4 - (abs(x) - 2.6) * 1.6 / 1.8


def van_dung(x0, x1, y0, z, c, day=.045):  # ván đứng, đầu trên cắt theo dốc mái
    h0, h1 = doc(x0) - .02, doc(x1) - .02
    for s, zz in ((1, z + day / 2), (-1, z - day / 2)):
        k.them([(x0, y0, zz), (x1, y0, zz), (x1, h1, zz), (x0, h0, zz)], [[0, 1, 2, 3][::s]], c)
    for s, x, h in ((-1, x0, h0), (1, x1, h1)):
        k.them([(x, y0, z - day / 2), (x, y0, z + day / 2), (x, h, z + day / 2), (x, h, z - day / 2)], [[0, 1, 2, 3][::-s]], c)


with k.chat("be-tong"):
    for s in (-1, 1):
        k.hop("#98928a", s * 3.1, .11, 3.4, 2.8, .22, .3, vat=.02).hop("#98928a", s * 2.25, .11, -3.4, 4.5, .22, .3, vat=.02)
        k.hop("#98928a", s * 4.42, .11, 0, .3, .22, 7.0, vat=.02)
    k.hop("#8f897e", 0, .03, 0, 8.6, .06, 6.9, vat=.01).hop("#98928a", 0, .04, 3.65, 3.6, .08, .5, vat=.02)
with k.chat("go"):
    for s in (-1, 1):
        for i in range(30):
            x0, x1 = -4.42 + i * .2947, -4.42 + (i + 1) * .2947 - .008
            y0 = 3.36 if s > 0 and -1.75 < (x0 + x1) / 2 < 1.75 else .2
            van_dung(x0, x1, y0, s * 3.4 + .006 * (i % 2), mau(SON_) * rng_uv.uniform(.68, 1.08))
        for i in range(23):
            z = -3.4 + (i + .5) * .2957
            k.them(np.array([(s * (4.42 + d), y, z + e) for d in (-.022, .022) for y, e in ((.2, -.144), (.2, .144), (3.8, .144), (3.8, -.144))]), [[0, 1, 2, 3][::s], [4, 5, 6, 7][::-s]], mau(SON_) * rng_uv.uniform(.68, 1.08))
    # hai cánh cửa ván mở ra, nẹp chữ Z
    for s in (-1, 1):
        with k.tai(s * 1.75, 0, 3.5, s * .5):
            for i in range(6):
                k.hop(mau(SON_) * rng_uv.uniform(.75, 1.05), s * (.17 + i * .272), 1.68, 0, .266, 3.2, .04, vat=.004)
            for q in (-1, 1):
                for y in (.4, 1.68, 2.96):
                    k.hop("#b5a88f", s * .85, y, q * .035, 1.6, .16, .03, vat=.004)
                for y in (1.04, 2.32):
                    k.hop("#b5a88f", s * .85, y, q * .035, 1.86, .13, .026, rz=q * .62, vat=.004)
with k.chat("go-tron"):
    for s in (-1, 1):
        k.hop("#b5a88f", s * 1.76, 1.76, 3.44, .16, 3.4, .1, vat=.006)
        for z in (-3.36, 3.36):
            k.hop("#b5a88f", s * 4.44, 2.0, z, .14, 3.6, .14, vat=.006)
        for z in (-2.2, -1.1, 0, 1.1, 2.2):  # cột, kèo bên trong
            k.hop(GO_K, s * 4.32, 1.95, z, .12, 3.7, .14)
            k.ong(GO_K, [(s * 4.35, 3.7, z), (s * 2.55, 5.28, z), (0, 6.16, z)], .06, 5)
    for z in (-2.2, 0, 2.2):
        k.hop(GO_K, 0, 3.74, z, 8.7, .16, .12)
    k.hop("#b5a88f", 0, 3.44, 3.44, 3.7, .18, .1, vat=.006)
    k.hop("#33241a", 0, 4.7, 3.43, 1.2, .95, .02)
    for s in (-1, 1):  # cửa gác xép
        for i in range(2):
            k.hop(mau(SON_) * (.8 + .15 * i), s * (.15 + i * .285), 4.7, 3.46, .28, .94, .035, vat=.004)
        k.hop("#b5a88f", s * .29, 4.98, 3.485, .56, .09, .02, vat=.003).hop("#b5a88f", s * .29, 4.42, 3.485, .56, .09, .02, vat=.003)
        k.hop("#b5a88f", s * .66, 4.7, 3.45, .1, 1.14, .06, vat=.004).hop("#b5a88f", 0, 4.7 + s * .52, 3.45, 1.42, .1, .06, vat=.004)
    k.hop(GO_K, 0, 5.75, 3.62, .12, .14, .5, vat=.006)
with k.chat("ton"):  # mái tôn hai độ dốc, tấm có độ dày
    for s in (-1, 1):
        for a, b in (((s * 4.92, 3.52), (s * 2.62, 5.56)), ((s * 2.76, 5.5), (0, 6.5))):
            for i in range(3):
                z1 = 3.9 - i * 2.6
                P = [(a[0], a[1], z1), (a[0], a[1], z1 - 2.6), (b[0], b[1], z1 - 2.6), (b[0], b[1], z1)]
                c = mau("#7d8a8f") * rng_uv.uniform(.86, 1.02)
                L = math.hypot(a[0] - b[0], a[1] - b[1])
                uv = [(0, 0), (2.6, 0), (2.6, L), (0, L)]
                k.them(P, [[0, 1, 2, 3][::s]], c, uv=uv)
                k.them(np.array(P) - (0, .05, 0), [[0, 1, 2, 3][::-s]], c * .5, uv=uv)
with k.chat("son"):
    k.ong("#6b777b", [(0, 6.5, -3.95), (0, 6.5, 3.95)], .09, 8)
    for s in (-1, 1):
        for z in (-3.9, 3.9):  # diềm hồi
            k.hop("#b5a88f", s * 3.77, 4.5, z, 3.07, .16, .04, rz=-s * math.atan2(2.04, 2.3), vat=.004)
            k.hop("#b5a88f", s * 1.38, 5.96, z, 2.95, .16, .04, rz=-s * math.atan2(1.0, 2.76), vat=.004)
with k.chat("tranh"):  # rơm cuộn
    for i, (x, y, z) in enumerate(((-3, .54, -2.3), (-1.7, .54, -2.3), (-2.4, 1.4, -2.3), (3, .54, -2.2))):
        with k.tai(x, y, z, rz=math.pi / 2):
            k.tien("#b8964e", [(-.6, .001), (-.6, .44), (-.56, .48), (.56, .48), (.6, .44), (.6, .001)], 10, dau=False)
with k.chat("vai"):  # bao thóc
    for i, (x, y, z) in enumerate(((2.6, .2, -.6), (3.4, .2, -.5), (3.0, .2, .3), (3.0, .5, -.4), (-3.6, .2, .4), (-3.5, .5, .3))):
        k.hop("#a8946c", x, y + .06, z, .8, .3, .5, ry=i * 1.3, vat=.12)
# lưng nhà
for x in (-2.4, 2.4):
    so_sau(k, x, 1.9, -3.43, .95, .9, "van", c="#b5a88f", canh="#7a3b2f", nguong="#b5a88f")
so_sau(k, 0, 4.4, -3.43, 1.2, 1.1, "van", c="#b5a88f", canh="#7a3b2f", nguong="#b5a88f")
k.xong(ao=1.2, dam=.4, tia=16)

k = Khoi("gieng-nuoc")  # giếng xây có mái ngói, tời quay, gàu gỗ
with k.chat("be-tong"):
    k.tien("#a39d90", [(0, .95), (.06, .95), (.07, .87), (.78, .85), (.8, .93), (.86, .95), (.92, .94), (.93, .74), (.5, .73)], 14, dau=False)
with k.chat("nuoc"):
    k.tien("#2a4a4c", [(.52, .74), (.5201, .001)], 14, dau=False)
with k.chat("go-tron"):
    for s in (-1, 1):
        k.hop(GO2, s * .96, 1.17, 0, .13, 2.34, .13, vat=.01)
        k.hop(GO2, s * .96, 2.12, 0, .1, .09, 1.5, vat=.008)
        for q in (-1, 1):
            k.ong(GO2, [(s * .96, 1.7, q * .05), (s * .96, 2.1, q * .52)], .035, 6)
            k.hop(GO_, s * .96, 2.42, q * .4, .08, .08, 1.0, rx=q * .55, vat=.006)
        k.hop(GO_, 0, 2.16, s * .78, 2.3, .06, .06, vat=.006)
    k.hop(GO_, 0, 2.62, 0, 2.4, .1, .07, vat=.006)
    k.ong(GO_, [(-1.0, 1.75, 0), (1.0, 1.75, 0)], .075, 9)
    k.tien("#7a5434", [(.86, .115), (1.12, .14), (1.12, .122), (.94, .1), (.94, .001)], 9, tam=(0, .06), dau=False)
with k.chat("ngoi"):
    for s in (-1, 1):
        P = np.array([(-s * 1.25, 2.2, s * .93), (s * 1.25, 2.2, s * .93), (s * 1.25, 2.72, 0), (-s * 1.25, 2.72, 0)])
        uv = [(0, 0), (2.5, 0), (2.5, 1.07), (0, 1.07)]
        k.them(P, [[0, 1, 2, 3]], "#a0583f", uv=uv)
        with k.chat("go"):
            k.them(P - (0, .05, 0), [[3, 2, 1, 0]], GO_, uv=uv)
            for a, b in ((0, 1), (1, 2), (3, 0)):
                k.them([P[a] - (0, .05, 0), P[b] - (0, .05, 0), P[b], P[a]], [[0, 1, 2, 3]], GO2)
with k.chat("dat-nung"):
    k.ong("#8a4a34", [(-1.25, 2.7, 0), (1.25, 2.7, 0)], .055, 8)
with k.chat("vai"):
    k.ong("#a8946c", [(0, 1.68, .072), (0, 1.3, .066)], .012, 6)
    k.ong("#a8946c", [(-.18 + .36 * t, 1.75 + .083 * math.cos(t * 60), .083 * math.sin(t * 60)) for t in np.linspace(0, 1, 76)], .012, 5)
with k.chat("kim-loai"):
    k.ong("#5a5e5f", [(1.0, 1.75, 0), (1.12, 1.75, 0), (1.12, 1.5, .1), (1.24, 1.5, .1)], .018, 7)
    k.ong("#5a5e5f", [(0, 1.1, -.055), (0, 1.27, .0), (0, 1.3, .06), (0, 1.27, .12), (0, 1.1, .175)], .008, 5)
    for y, r in ((.92, .124), (1.06, .138)):
        k.vanh("#5a5e5f", 0, y, .06, r, .007, canh=16, ngang=4)
k.xong(ao=.8, dam=.4, tia=16)

k = Khoi("may-bom")  # máy nổ kéo bơm nước đặt trên khung sắt
XM_, KL, TH = "#34607f", "#5d6163", "#33373a"
with k.chat("kim-loai"):
    for z in (-.33, .33):
        k.hop(TH, 0, .06, z, 1.3, .1, .07, vat=.008)
    for x in (-.55, 0, .55):
        k.hop(TH, x, .11, 0, .07, .05, .74, vat=.006)
    k.hop(KL, -.12, .36, 0, .6, .44, .4, vat=.03)  # thân máy
    with k.chi("gan"):
        for i in range(7):
            k.hop("#6f7476", -.12, .5 + i * .024, 0, .52, .009, .46, vat=.002)
    with k.tai(-.47, .42, 0, rz=math.pi / 2):  # vô lăng có rãnh dây cu roa
        k.tien("#4a4d4f", [(-.04, .001), (-.04, .22), (-.03, .28), (-.01, .28), (.0, .26), (.01, .28), (.03, .28), (.04, .22), (.04, .001)], 14, dau=False)
        k.tru("#8a8f90", 0, .05, 0, .05, .06, .05, 10)
    with k.tai(.48, .42, 0, rz=-math.pi / 2):  # buồng bơm xoắn
        k.tien(XM_, [(-.24, .08), (-.12, .1), (-.09, .24), (-.07, .26), (.07, .26), (.09, .23), (.14, .12), (.2, .1), (.2, .13), (.24, .13), (.24, .001)], 14, dau=True)
        with k.chi("gan"):
            for i in range(8):
                k.cau("#8a8f90", .215 * math.cos(i * TAU / 8), .092, .215 * math.sin(i * TAU / 8), .017, .014, .017, 1)
with k.chat("son"):
    k.hop(XM_, -.14, .8, 0, .56, .2, .42, vat=.05)  # bình dầu
    k.tru(TH, -.26, .92, .08, .04, .045, .04, 9)
    k.hop("#c9c4b4", -.14, .8, .212, .26, .1, .004, vat=.001)
    k.hop(XM_, .1, .5, .22, .16, .2, .08, vat=.02)
with k.chat("cao-su"):
    k.ong("#25282a", [(.48, .6, 0), (.49, .85, 0), (.52, 1.05, 0), (.6, 1.17, 0), (.72, 1.24, 0), (.9, 1.27, 0)], .062, 9)
    k.ong("#25282a", [(.7, .42, 0), (.84, .42, 0)], .06, 9)
with k.chat("kim-loai"):
    for p, q in (((.483, .68, 0), (.485, .72, 0)), ((.8, 1.257, 0), (.84, 1.264, 0))):
        k.ong("#a0a5a6", [p, q], .069, 9)
    k.ong("#6a4a38", [(.0, .58, -.18), (.0, .7, -.26), (-.02, 1.1, -.26)], .025, 7).ong("#5a4a40", [(-.02, .92, -.26), (-.02, 1.16, -.26)], .05, 9).ong("#6a4a38", [(-.02, 1.16, -.26), (-.04, 1.28, -.26), (-.12, 1.32, -.26)], .022, 7)
    k.ong(TH, [(-.6, .12, .33), (-.6, .62, .33), (-.6, .66, .28)], .016, 6)
k.xong(ao=.5, dam=.3, tia=16)

k = Khoi("voi-tuoi")  # cần tưới xoay giữa ruộng: ống kẽm, đầu đồng, hai tay phun
with k.chat("kim-loai"):
    k.ong("#8f9594", [(0, 0, 0), (0, 1.3, 0)], .026, 8)
    k.tien("#6f7574", [(.0, .1), (.015, .1), (.02, .045), (.05, .04)], 10).tien("#6f7574", [(.7, .026), (.705, .036), (.76, .036), (.765, .026)], 8)
    k.ong("#6f7574", [(0, .06, 0), (.1, .06, 0), (.13, .03, 0)], .02, 7)
    for s in (-1, 1):
        k.ong("#8f9594", [(0, 1.4, 0), (s * .3, 1.42, 0), (s * .52, 1.48, 0)], .016, 7)
with k.chat("dong"):
    k.tien("#a8823e", [(1.28, .03), (1.3, .046), (1.35, .046), (1.36, .036), (1.38, .05), (1.43, .05), (1.45, .03), (1.47, .02), (1.475, .001)], 9)
    for s in (-1, 1):
        k.ong("#a8823e", [(s * .51, 1.477, 0), (s * .57, 1.52, 0), (s * .64, 1.61, s * .03)], [.024, .022, .011], 8)
        k.hop("#a8823e", s * .63, 1.585, s * .08, .05, .035, .012, ry=.5, vat=.003)
k.xong(ao=.3, dam=.2, tia=16, dat=False)

k = Khoi("sap-can")  # sạp cân nông sản: quầy ván, mái bạt, cân đồng hồ, sọt rau quả; người bán đứng phía -z
with k.chat("go"):
    for i in range(5):
        k.hop(mau("#8a6442") * rng_uv.uniform(.75, 1.05), 0, .2 + i * .172, .42, 3.4, .168, .03, vat=.003)
        k.hop(mau("#a07a50") * rng_uv.uniform(.8, 1.05), 0, 1.055, -.44 + i * .22, 3.6, .04, .216, vat=.004)
    for s in (-1, 1):
        for i in range(5):
            k.hop(mau("#8a6442") * rng_uv.uniform(.75, 1.0), s * 1.68, .2 + i * .172, 0, .03, .168, .84, vat=.003)
with k.chat("go-tron"):
    for x in (-1.6, 0, 1.6):
        for z in (-.38, .38):
            k.hop(GO2, x, .52, z, .08, 1.03, .06, vat=.006)
    for x in (-1.75, 1.75):
        for z in (-1.4, .6):
            k.ong(GO2, [(x, 0, z), (x + .01, 1.3, z), (x, 2.62 - z * .12, z)], [.05, .045, .04], 8)
        k.ong(GO_, [(x, 2.8, -1.62), (x, 2.5, .92)], .032, 7)
    for z in (-1.4, .6):
        k.ong(GO_, [(-1.95, 2.66 - z * .12, z), (1.95, 2.66 - z * .12, z)], .032, 7)
with k.chat("vai"):  # bạt sọc võng nhẹ giữa các xà, diềm trước
    zs = np.linspace(-1.68, .98, 11)
    y_ = lambda x, z: 2.735 - .12 * z - .045 * math.sin(max(0, min(1, (z + 1.4) / 2)) * math.pi) - .02 * math.cos(x * 3.4) ** 2
    for i in range(12):
        x0, x1 = -2.0 + i / 3, -2.0 + (i + 1) / 3
        c = "#d2ccb8" if i % 2 else "#3f7350"
        P = np.array([(x, y_(x, z), z) for z in zs for x in (x0, x1)] + [(x0, y_(x0, .98) - .2, 1.0), (x1, y_(x1, .98) - .2, 1.0)])
        Q = [[2 * j + 2, 2 * j + 3, 2 * j + 1, 2 * j] for j in range(11)]
        k.them(P, Q, c).them(P - (0, .004, .004), [q[::-1] for q in Q], mau(c) * .8)
with k.chat("son"):  # cân đồng hồ lò xo
    k.hop("#3c6b52", -1.1, 1.1, 0, .3, .05, .26, vat=.012)
    k.tien("#3c6b52", [(1.12, .13, .1), (1.2, .115, .085), (1.36, .1, .07), (1.4, .05, .05)], 10, tam=(-1.1, 0))
    with k.tai(-1.1, 1.26, .07, rx=math.pi / 2):
        k.tien("#3c6b52", [(0, .125), (.04, .125), (.045, .115)], 12, dau=False).tien("#d9d5c8", [(.04, .116), (.0402, .001)], 12, dau=False)
        with k.chi("gan"):
            for i in range(12):
                a = i * TAU / 12
                k.hop("#22262a", .095 * math.sin(a), .042, .095 * math.cos(a), .006, .003, .022, ry=a, vat=.0005)
            k.hop("#a8322a", .02, .045, -.03, .008, .003, .1, ry=-.6, vat=.0005)
with k.chat("thep"):
    k.tru("#a0a5a6", -1.1, 1.43, 0, .02, .02, .06, 7).tien("#b4b8b8", [(1.45, .1), (1.455, .29), (1.49, .32), (1.485, .3), (1.462, .001)], 14, tam=(-1.1, 0), dau=False)
for i, (c, n) in enumerate((("#b0352a", 9), ("#c98a34", 8), ("#b03468", 7))):
    x = -.15 + i * .72
    ro_tre(k, x, 1.075, .02, .21, .325, .27)
    with k.chi("xa"), k.chat("son"):
        k.cau(c, x, 1.36, .02, .29, .13, .29, 1)
    with k.chat("son"):
        for j in range(n):
            a, r = j * 2.4, .088 * math.sqrt(j)
            k.cau(mau(c) * rng_uv.uniform(.75, 1.1), x + math.sin(a) * r, 1.37 + .05 * (j < 3), .02 + math.cos(a) * r, .078, (.068, .076, .092)[i], .078, 1)
            with k.chi("gan"):
                k.cau("#4f6a34", x + math.sin(a) * r, 1.37 + .05 * (j < 3) + (.066, .074, .092)[i], .02 + math.cos(a) * r, .022, .01, .022, 1)
for i, x in enumerate((-2.3, 2.35)):
    ro_tre(k, x, 0, .3, .32, .45, .54)
    with k.chi("xa"), k.chat("son"):
        k.cau("#4d6b34" if i else "#b58f3a", x, .54, .3, .4, .2, .4, 1)
    with k.chat("son"):
        for j in range(7):
            a, r = j * 1.05, .23 * (j < 6)
            k.cau(mau("#4d6b34" if i else "#b58f3a") * rng_uv.uniform(.8, 1.08), x + math.sin(a) * r, .55 + .1 * (j == 6), .3 + math.cos(a) * r, .15, .14, .175 if i == 0 else .15, 1, xoay_=(0, a, 0))
k.xong(ao=.8, dam=.4, tia=16)
xuat("nong-trai", 1.4)
