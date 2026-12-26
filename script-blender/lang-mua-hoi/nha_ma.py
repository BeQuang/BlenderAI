"""Nhà Ma Ông Kẹ: biệt thự gỗ kiểu Pháp bỏ hoang, vách mê cung giấy dán tường bong tróc, ma Ú Oà đội nón lá, Ông Kẹ vác bao, tủ trốn, đèn lồng, nến.

Chạy: python3 nha_ma.py  rồi  python3 dong_goi.py
"""
from pho_that import *
from giam_tai import giam

don_canh()
mac_dinh(mau_o={"mau": "#8d8676"}, nau="go-tron", be="voi", xam="voi", tim="vai", do="vai", toi="go-tron")
GO, GO2, GO3, GIAY, GIAY2 = "#4b3526", "#382619", "#614631", "#66715f", "#7b8370"
DONG, SAP, XAM_GO = "#7d6637", "#cfc5a8", "#80796c"
LUA = "#ffb45a"


def hai_mat(k, c, V, F):
    """Tấm mỏng nhìn được cả hai mặt."""
    k.them(V, F, c)
    k.them(V, [f[::-1] for f in F], c)


def cu(c, a=.72, b=1.12):
    """Một sắc gỗ, vôi cũ quanh màu c."""
    return mau(c) * rgb.uniform(a, b)


# ===== VÁCH MÊ CUNG: dài 6 m theo trục x, cao 4 m, hai mặt như nhau =====
def mat_vach(k, treo=False):
    """Một mặt vách nhìn về +z: giấy dán sọc ố ẩm, mảng bong lòi vữa, lambri pa nô."""
    n, cao = 24, np.array([1.08, 1.5, 2.1, 2.8, 3.4, 3.8])
    vet = rgb.uniform(0, 1, n + 1) ** 2
    with k.chat("vua-min"):
        for i in range(n):  # sọc giấy, ố dần từ trần xuống và từ lambri lên
            x0, x1 = -3 + i * .25, -3 + (i + 1) * .25
            V = [(x, y, .11) for y in cao for x in (x0, x1)]
            o = np.array([.72 * vet[i + s] * math.exp(-(3.8 - y) / .7) + .4 * vet[(i * 5 + s) % n] * math.exp(-(y - 1.08) / .5) for y in cao for s in (0, 1)])[:, None]
            k.them(V, [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(5)], mau((GIAY, GIAY2)[i % 2]) * (1 - o * .75) * np.array([1, .96, .86]) ** (o * 2))
    ds = ((-2.35, 3.05, .34, .72), (2.2, 1.65, .4, .5)) if treo else ((-1.9, 2.9, .42, .8), (1.35, 1.75, .5, .55), (2.45, 3.3, .3, .45))
    for x, y, w, h in ds:  # mảng giấy rách: lòi vữa, mép giấy cuộn ra
        a = np.linspace(0, TAU, 9, endpoint=False)
        r = rgb.uniform(.62, 1.05, 9)
        with k.chat("voi"):
            k.them([(x + math.cos(b) * w / 2 * q, y + math.sin(b) * h / 2 * q, .1135) for b, q in zip(a, r)], [list(range(9))], "#a0937c")
        with k.chat("vua-min"), k.chi("gan"):
            q = np.linspace(0, 1, 5)
            hai_mat(k, "#8b8670", [(x + s * w * .36 * (1 - .5 * t), y - h * .1 - h * .55 * math.sin(t * 1.9) + .0, .118 + .17 * t ** 1.5) for t in q for s in (-1, 1)], [[2 * j + 1, 2 * j, 2 * j + 2, 2 * j + 3] for j in range(4)])
    with k.chat("go-tron"):
        tam(k, cu(GO, .8, .9), 0, .54, .125, 6, .86)
        for i in range(7):  # đố đứng và pa nô
            thanh(k, cu(GO3), -2.95 + i * .983, .55, .14, .12, .84, .05)
        for i in range(6):
            x = -2.4585 + i * .983
            thanh(k, cu(GO3), x, .2, .14, .864, .12, .05), thanh(k, cu(GO3), x, .92, .14, .864, .1, .05)
            if not (i == 4 and not treo):
                k.hop(cu(GO3, .8, 1.05), x, .56, .135, .66, .44, .03, vat=.018)
        k.hop(cu(GO2), 0, .08, .15, 6.02, .16, .07, vat=.02, chia=3)
        k.hop(cu(GO), 0, 1.0, .155, 6.02, .05, .07, vat=.012, chia=3).hop(cu(GO3), 0, 1.045, .15, 6.02, .05, .09, vat=.015, chia=3)
        k.hop(cu(GO2), 0, 3.86, .13, 6.02, .1, .06, vat=.015, chia=3).hop(cu(GO2), 0, 3.95, .145, 6.02, .1, .1, vat=.025, chia=3)


def vach_ma(k, treo=False):
    with k.chat("go-tron"):
        for x in (-3, 3):
            k.hop(GO2, x * .999, 2, 0, .012, 4, .22, vat=.002)
        k.hop(GO2, 0, 3.97, 0, 6.0, .05, .24, vat=.005, chia=3)
    for ry in (0, math.pi):
        with k.tai(0, 0, 0, ry=ry):
            mat_vach(k, treo)


k = Khoi("nm-vach")
vach_ma(k)
k.xong(dam=.35, tia=2)

k = Khoi("nm-vach-tranh")  # vách treo chân dung ông bà nhìn theo người
vach_ma(k, True)


def bau_duc(k, c, x, y, z, rx, ry, n=14, c2=None):
    """Mảng sơn dầu hình bầu dục; c2: màu nửa dưới."""
    a = np.linspace(0, TAU, n, endpoint=False)
    P = np.c_[x + np.cos(a) * rx, y + np.sin(a) * ry, np.full(n, z)]
    t = (.5 + .5 * np.sin(a))[:, None]
    k.them(P, [list(range(n))], mau(c2 or c) * (1 - t) + mau(c) * t)


for ry in (0, math.pi):
    with k.tai(0, 0, 0, ry=ry):
        for x, ao, toc, nghieng, ba in ((-1.35, "#2b2a35", "#25211e", .035, 0), (1.3, "#4a2523", "#8f8a80", -.05, 1)):
            with k.tai(x, 2.5, .12, rz=nghieng):
                with k.chat("vang"):  # khung thếp vàng xỉn, hai nấc
                    for s in (-1, 1):
                        k.hop("#6d5528", s * .43, 0, .03, .1, 1.2, .06, vat=.02).hop("#6d5528", 0, s * .555, .03, .76, .1, .06, vat=.02)
                        k.hop("#8a6d35", s * .375, 0, .035, .025, 1.03, .05, vat=.008).hop("#8a6d35", 0, s * .5, .035, .76, .025, .05, vat=.008)
                        for e in (-1, 1):
                            k.cau("#8a6d35", s * .43, e * .555, .055, .06, .06, .025, 1)
                with k.chat("vua-min"):
                    C = np.array([mau("#1b1713"), mau("#1b1713"), mau("#40382a"), mau("#2c261d")])
                    tam(k, C, 0, 0, .02, .74, 1.0)
                    P = [(-.31, -.5), (.31, -.5), (.3, -.26), (.2, -.13), (.07, -.08), (-.07, -.08), (-.2, -.13), (-.3, -.26)]
                    k.them([(a, b, .023) for a, b in P], [list(range(8))], ao)
                    k.them([(-.07, -.09, .0245), (0, -.27, .0245), (.07, -.09, .0245)], [[0, 1, 2]], "#b0a68f")
                    bau_duc(k, toc, 0, .12 if ba else .125, .0245, .155 + .03 * ba, .2)
                    bau_duc(k, "#7d6a54", 0, -.06, .0255, .05, .08)
                    bau_duc(k, "#a08a6f", 0, .07, .0265, .115, .165, c2="#6a563f")
                    for s in (-1, 1):
                        bau_duc(k, "#3a2c20", s * .046, .085, .0275, .034, .026, 8), bau_duc(k, toc, s * .048, .122, .0277, .034, .008, 6)
                    bau_duc(k, "#5a4231", 0, .035, .0275, .014, .03, 6), bau_duc(k, "#4d2a22", 0, -.02, .0275, .04, .008, 8)
                with k.chat("son"), k.o("sang"):
                    for s in (-1, 1):
                        bau_duc(k, "#d9a24a", s * .046, .085, .0285, .011, .012, 6)
                with k.chat("son"), k.chi("gan"):
                    k.ong("#4a4438", [(-.3, .56, .0), (0, .86, -.005), (.3, .56, .0)], .005, 3)
k.xong(dam=.35, tia=2)

k = Khoi("nm-vach-nen")  # vách có đế nến
vach_ma(k)
for ry in (0, math.pi):
    with k.tai(0, 0, 0, ry=ry):
        with k.chat("dong"):
            k.hop(DONG, 0, 2.0, .125, .1, .34, .025, vat=.01)
            for y in (1.8, 2.2):
                k.cau(DONG, 0, y, .13, .055, .045, .02, 1)
            k.ong(DONG, [(0, 1.92, .13), (0, 1.84, .22), (0, 1.88, .32), (0, 2.12, .36)], .014, 5)
            k.tien(DONG, [(2.1, .02), (2.13, .05), (2.15, .1), (2.17, .11), (2.165, .09), (2.16, .04)], 8, tam=(0, .36))
        with k.chat("men"):
            k.tien(SAP, [(2.16, .06), (2.2, .052), (2.3, .047), (2.42, .044), (2.445, .038), (2.435, 0)], 8, tam=(0, .36))
            for a, h in ((.3, .16), (2.1, .1), (3.6, .2), (5.0, .12)):  # sáp chảy
                k.ong(SAP, [(math.sin(a) * .043, 2.43, .36 + math.cos(a) * .043), (math.sin(a) * .049, 2.43 - h * .6, .36 + math.cos(a) * .049), (math.sin(a) * .052, 2.43 - h, .36 + math.cos(a) * .052)], [.007, .01, .013], 4)
        with k.chat("vua-min"):  # muội khói trên tường
            k.them([(-.07, 2.62, .1145), (.07, 2.62, .1145), (.16, 3.1, .1145), (.05, 3.45, .1145), (-.08, 3.4, .1145), (-.15, 3.05, .1145)], [list(range(6))], "#46483c")
        with k.chat("son"), k.o("sang"):
            k.tien("#ffc070", [(2.45, .004), (2.47, .017), (2.5, .02), (2.54, .012), (2.6, 0)], 7, tam=(0, .36))
k.xong(dam=.35, tia=2)

k = Khoi("nm-cot")  # cột gỗ vuông có pa nô, nứt chân chim
with k.chat("go-tron"):
    k.hop(cu(GO2, .9, 1), 0, 2, 0, .5, 3.9, .5, vat=.02, chia=.8)
    for y, w, h in ((.17, .66, .34), (.38, .6, .08), (1.12, .575, .07), (3.55, .575, .06), (3.72, .62, .1), (3.88, .66, .24)):
        k.hop(cu(GO3, .8, 1), 0, y, 0, w, h, w, vat=.022)
    for m in range(4):
        with k.tai(0, 0, 0, ry=m * math.pi / 2):
            for s in (-1, 1):
                thanh(k, cu(GO), s * .2, 2.33, .255, .08, 2.36, .03), thanh(k, cu(GO), s * .2, .755, .255, .08, .66, .03)
            with k.chi("gan"):
                for i in range(3):
                    x, y = rgb.uniform(-.13, .13), rgb.uniform(1.6, 3)
                    k.them([(x, y, .252), (x + .012, y + .3, .252), (x - .004, y + .62, .252)], [[0, 1, 2]], "#140e0a")
k.xong(dam=.35, tia=2)

k = Khoi("nm-san")  # ô sàn 6 x 6 ván gỗ cũ, khe hở, đầu ván so le
with k.chat("go-tron"):
    for i in range(24):
        cat = [-3, rgb.uniform(-1.8, 1.8), 3]
        for z0, z1 in zip(cat, cat[1:]):
            k.hop(cu(("#5a4330", "#4e3a2a", "#665038")[i * 5 % 3], .7, 1.1), -2.875 + i * .25, -.05 - rgb.uniform(0, .006), (z0 + z1) / 2, .24, .1, z1 - z0 - .008, rz=rgb.uniform(-.012, .012), vat=.006, chia=3)
            with k.chi("gan"):
                for z in (z0 + .06, z1 - .06):
                    for s in (-1, 1):
                        x = -2.875 + i * .25 + s * .07
                        k.them([(x - .008, .0015, z + .008), (x + .008, .0015, z + .008), (x + .008, .0015, z - .008), (x - .008, .0015, z - .008)], [[0, 1, 2, 3]], "#1c1512")
    k.hop("#120e0c", 0, -.105, 0, 6, .05, 6, vat=.002, chia=6)
k.xong(dam=.2, tia=1)

# ===== THẢM DÀI kiểu Ba Tư, sờn rách =====
k = Khoi("nm-tham")
song = lambda x, z: .012 + .007 * math.sin(z * 3.1 + x) * math.sin(x * 2.2 + 1) + .02 * math.exp(-((z - 1.1 + x * .4) / .09) ** 2)


def mang(k, c, x0, x1, z0, z1, cao, nx=4, nz=20, xin=.25):
    """Mảng hoa văn trải theo nếp thảm."""
    X, Z = np.linspace(x0, x1, nx + 1), np.linspace(z0, z1, nz + 1)
    V = [(x, song(x, z) + cao, z) for x in X for z in Z]
    m = nz + 1
    C = np.outer(1 - rgb.uniform(0, xin, len(V)), mau(c))
    k.them(V, [[i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j, i * m + j] for i in range(nx) for j in range(nz)], C)


with k.chat("vai"):
    mang(k, "#4a1f1f", -.95, .95, -2.3, 2.3, 0, 6, 30)
    for s in (-1, 1):  # đường viền
        for a, b, c in ((.88, .84, "#a08552"), (.8, .62, "#2f3242"), (.58, .55, "#a08552")):
            mang(k, c, min(s * a, s * b), max(s * a, s * b), -2.23 + (.88 - a), 2.23 - (.88 - a), .0025, 1, 30)
            z = s * (2.23 - (.88 - a))
            w = s * (2.23 - (.88 - b))
            mang(k, c, -b, b, min(z, w), max(z, w), .0025, 6, 1)
    thoi = lambda x, z, a, b, c, h: k.them([(x, song(x, z) + h, z)] + [(x + math.cos(t) * a, song(x + math.cos(t) * a, z + math.sin(t) * b) + h, z + math.sin(t) * b) for t in np.arange(8) * TAU / 8], [[0, 1 + (i + 1) % 8, 1 + i] for i in range(8)], cu(c, .8, 1.05))
    for i in range(3):  # huy hiệu giữa thảm
        z = -1.25 + i * 1.25
        for r, c, h in ((1, "#a08552", .003), (.88, "#2f3242", .0045), (.6, "#7f6a45", .006), (.45, "#5b2323", .0075), (.18, "#b09a68", .009)):
            thoi(0, z, .44 * r, .54 * r, c, h)
        for s in (-1, 1):
            thoi(s * .45, z + .62 if i < 2 else z + .55, .08, .11, "#a08552", .003)
    for i in range(17):  # hoa nhỏ trong viền
        for s in (-1, 1):
            thoi(s * .71, -2.0 + i * .25, .045, .06, ("#a08552", "#7a3630")[i % 2], .0045)
    for i in range(46):  # tua hai đầu, rụng vài chỗ
        for s in (-1, 1):
            if rgb.random() > .2:
                x = -.93 + i * .0413
                k.them([(x, .008, s * 2.29), (x + .022, .008, s * 2.29), (x + rgb.uniform(-.02, .03), .003, s * (2.29 + rgb.uniform(.05, .1)))], [[0, 1, 2][:: s * -1]], "#8f8262")
k.xong(dam=.2, tia=1)

# ===== TỦ ÁO để trốn =====
k = Khoi("nm-tu")
with k.chat("go-tron"):
    for s in (-1, 1):
        k.hop(cu(GO, .8, .95), s * .82, 1.28, 0, .06, 2.34, .92, vat=.008, chia=.6)
        k.hop(cu(GO2), s * .8, 1.28, .455, .1, 2.34, .06, vat=.012)
        for zz in (-.36, .4):  # chân cong
            k.ong(cu(GO2), [(s * .78, .22, zz), (s * .84, .12, zz * 1.05), (s * .82, .0, zz * 1.08)], [.065, .05, .035], 6)
        # cánh cửa: khung, chớp thoáng ở trên, pa nô dưới
        with k.tai(s * .755, 0, .49, ry=-s * (.0 if s < 0 else .05)):
            x = -s * .375
            for e in (-1, 1):
                thanh(k, cu(GO), x + e * .325, 1.29, 0, .09, 2.2, .045)
            for y, h in ((.25, .13), (1.12, .1), (2.33, .12)):
                thanh(k, cu(GO), x, y, 0, .56, h, .045)
            tam(k, "#17100c", x, 1.7, -.018, .56, 1.1)
            for i in range(13):
                thanh(k, cu(GO3, .7, 1.05), x, 1.21 + i * .082, .0, .56, .075, .012, rx=.6 if i != 6 or s < 0 else 1.1)
            tam(k, cu(GO, .7, .8), x, .69, -.008, .56, .76)
            k.hop(cu(GO3), x, .69, .0, .42, .6, .03, vat=.02)
    k.hop(cu(GO2), 0, 1.28, -.44, 1.66, 2.3, .03, vat=.005, chia=.8)
    k.hop(cu(GO2), 0, .2, 0, 1.76, .1, .98, vat=.02).hop(cu(GO), 0, .27, 0, 1.7, .06, .95, vat=.015)
    k.hop(cu(GO), 0, 2.45, 0, 1.74, .08, .98, vat=.015).hop(cu(GO3), 0, 2.52, 0, 1.82, .07, 1.04, vat=.025).hop(cu(GO2), 0, 2.59, 0, 1.9, .06, 1.1, vat=.015)
    k.hop("#100b08", 0, 1.3, .42, 1.6, 2.1, .02, vat=.002)
with k.chat("dong"), k.chi("gan"):
    for s in (-1, 1):
        k.hop(DONG, s * .055, 1.12, .52, .035, .16, .008, vat=.003).cau(DONG, s * .055, 1.14, .545, .018, .018, .018, 1)
        for y in (.45, 2.1):
            k.tru(DONG, s * .765, y, .52, .012, .012, .1, 6)
k.xong(dam=.35, tia=2)

# ===== GHẾ BẬP BÊNH =====
k = Khoi("nm-ghe")
tien_go = lambda a, b, r: k.ong(cu(GO3, .75, 1.05), [tuple(np.array(a) + (np.array(b) - np.array(a)) * t) for t in (0, .12, .2, .24, .45, .55, .76, .8, .88, 1)], [r * q for q in (.7, .75, 1.15, .7, 1.05, 1.05, .7, 1.15, .75, .7)], 5)
with k.chat("go-tron"):
    for s in (-1, 1):
        k.ong(cu(GO, .8, 1), [(s * .32, .19 + .0, -.6), (s * .32, .075, -.35), (s * .32, .028, -.05), (s * .32, .035, .2), (s * .32, .1, .45), (s * .32, .17, .6)], .026, 6)
        tien_go((s * .32, .06, -.24), (s * .3, .47, -.28), .032), tien_go((s * .32, .05, .22), (s * .32, .73, .28), .032)
        k.ong(cu(GO3), [(s * .3, .45, -.28), (s * .3, .9, -.34), (s * .29, 1.33, -.44)], [.024, .022, .018], 6)
        k.ong(cu(GO), [(s * .3, .74, -.32), (s * .33, .755, 0), (s * .335, .745, .28), (s * .335, .72, .36)], [.022, .03, .034, .02], 6, det=.6)
        k.ong(cu(GO), [(s * .32, .22, -.25), (s * .32, .22, .23)], .013, 5)
        k.cau(cu(GO3), s * .29, 1.36, -.445, .024, .035, .024, 1)
    for z in (-.25, .23):
        k.ong(cu(GO), [(-.32, .27, z), (.32, .27, z)], .014, 5)
    k.hop(cu(GO), 0, .45, .27, .64, .045, .05, vat=.012).hop(cu(GO), 0, .45, -.27, .6, .045, .05, vat=.012)
    for i in range(6):
        if i != 4:  # gãy mất một nan
            x = -.21 + i * .084
            k.ong(cu(GO3), [(x, .47, -.27), (x * 1.02, .85, -.31), (x, 1.24, -.415)], [.009, .013, .008], 5)
    k.ong(cu(GO3), [(.126, .47, -.27), (.13, .66, -.285)], [.009, .011], 5)
    k.hop(cu(GO), 0, 1.255, -.42, .56, .12, .024, rx=-.2, vat=.01).hop(cu(GO), 0, .5, -.28, .56, .04, .03, vat=.008)
with k.chat("tranh"):  # mặt ghế đan mây, võng
    X, Z = np.linspace(-.3, .3, 6), np.linspace(-.26, .26, 6)
    V = [(x, .465 - .035 * (1 - (x / .3) ** 2) * (1 - (zz / .26) ** 2), zz) for x in X for zz in Z]
    hai_mat(k, "#8a7348", V, [[i * 6 + j + 1, (i + 1) * 6 + j + 1, (i + 1) * 6 + j, i * 6 + j] for i in range(5) for j in range(5)])
k.xong(dam=.3, tia=1)

# ===== ĐÈN LỒNG CÁ CHÉP khung tre phất giấy kiếng =====
k = Khoi("nm-long-den")
tram = [(-.42, .035, .05, .64), (-.32, .07, .1, .63), (-.18, .13, .18, .62), (0, .175, .235, .62), (.16, .185, .24, .62), (.28, .15, .19, .62), (.37, .09, .11, .6), (.42, .03, .04, .59)]
n, V, C = 14, [], []
for z, rx, ry, y in tram:
    for i in range(n):
        a = i * TAU / n
        V.append((math.cos(a) * rx, y + math.sin(a) * ry, z))
        t = .5 + .5 * math.sin(a)
        vay = .12 * ((i + round(z * 20)) % 2)
        C.append(tron(tron("#e2a24e", "#c2512c", t), "#7f2a1c", max(0, -.2 - z) + vay) if z < .3 else mau("#d07a34"))
with k.chat("son"), k.o("sang"):
    m = len(tram)
    k.them(V, [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(m - 1) for i in range(n)] + [list(range(n))[::-1], list(range((m - 1) * n, m * n))], np.array(C))
with k.chat("go-tron"):
    for z, rx, ry, y in tram[1:-1]:  # vành tre
        k.ong("#8a6d42", [(math.cos(a) * (rx + .004), y + math.sin(a) * (ry + .004), z) for a in np.linspace(0, TAU, 15)], .0045, 3)
    k.ong("#7a5c38", [(0, .84, .02), (0, 1.2, .02), (0, 1.36, .4)], .009, 5)
    k.ong("#6b4f33", [(0, 1.36, .4), (0, 1.32, .3), (0, 1.2, .02)], .013, 5)
with k.chat("son"):
    for s in (-1, 1):
        for r, c, d in ((.055, "#e6dcc0", 0), (.036, "#1b1714", .004), (.012, "#e6dcc0", .008)):  # mắt vẽ sơn
            a = np.linspace(0, TAU, 12, endpoint=False)
            nn, g = np.array([s * .8, .25, .55]), np.array([s * .152, .69, .285])
            nn /= np.linalg.norm(nn)
            e1 = np.cross((0, 1, 0), nn)
            e1 /= np.linalg.norm(e1)
            k.them(g + nn * (.006 + d) + np.outer(np.cos(a) * r, e1) + np.outer(np.sin(a) * r, np.cross(nn, e1)), [list(range(12))], c)
        V = [(s * .16, .6, .1), (s * .32, .55, .04), (s * .45, .44, -.08), (s * .33, .44, -.12), (s * .15, .52, -.1)]
        hai_mat(k, np.array([mau("#c8643a"), mau("#b84a2c"), mau("#8f2f22"), mau("#9f3626"), mau("#b84a2c")]), V, [[0, 1, 2, 3, 4]])
        k.ong("#8a6d42", [V[0], V[1], V[2]], .005, 3)
    D = [(0, .64, -.4), (0, .8, -.56), (0, .97, -.74), (0, .8, -.7), (0, .64, -.63), (0, .5, -.7), (0, .33, -.76), (0, .48, -.56)]
    hai_mat(k, np.array([mau("#c8643a")] * 2 + [mau("#8f2f22")] + [mau("#a83c28")] * 3 + [mau("#8f2f22"), mau("#b84a2c")]), D, [[0, 1, 2, 3, 4], [0, 4, 5, 6, 7]])
    k.ong("#8a6d42", D[:3], .005, 3).ong("#8a6d42", [D[0], D[7], D[6]], .005, 3)
    L = [(0, .84, .15), (0, .97, .04), (0, 1.05, -.12), (0, .92, -.2), (0, .78, -.26), (0, .83, -.02)]
    hai_mat(k, np.array([mau("#c98a3c")] * 2 + [mau("#8f4a22")] * 2 + [mau("#c98a3c")] * 2), L, [[0, 1, 2, 3, 4, 5]])
    for s in (-1, 1):  # tua giấy
        for i in range(3):
            k.ong("#a8472c", [(s * .02 * i, .37 + .0 * i, .1 + i * .03), (s * .03 * i, .3, .1 + i * .03), (s * .025 * i, .22 + i * .02, .11 + i * .03)], .005, 3)
k.xong(dam=.1, tia=1, xa=950)

# ===== MA Ú OÀ: tấm ra cũ trùm người giơ hai tay, đội nón lá =====
k = Khoi("nm-ma")


def ra_giuong(a, y):
    """Bán kính tấm ra ở góc a (0 là phía trước), cao y: người, hai tay giơ ra trước, vải rủ thẳng từ bàn tay xuống."""
    than = np.interp(y, [.02, .5, .9, 1.08, 1.2, 1.32, 1.42, 1.5, 1.55], [.47, .42, .36, .33, .25, .2, .185, .12, .01])
    o = 0
    for s in (-1, 1):
        g = math.exp(-(((a - s * .72 + math.pi) % TAU - math.pi) / .27) ** 2)
        o = max(o, g * np.interp(y, [.02, .5, .95, 1.04, 1.1, 1.2, 1.3], [.1, .19, .33, .34, .27, .1, 0]))
    nep = (1.1 - y) * .055 if y < 1.1 else 0
    return than + o + nep * (math.sin(a * 11 + 2 * math.sin(y * 2)) + .6 * math.sin(a * 17 + 1))


def dinh_ra(a, y, ra=0.0):
    r = ra_giuong(a, y) + ra
    return (math.sin(a) * r, y, math.cos(a) * r)


n, cao = 68, [.02, .14, .3, .48, .66, .82, .94, 1.02, 1.08, 1.14, 1.2, 1.26, 1.32, 1.38, 1.44, 1.5, 1.55]
with k.o("mau"), k.chat("vai"):
    V, C = [], []
    for j, y in enumerate(cao):
        for i in range(n):
            a = i * TAU / n
            q = y + (.05 * math.sin(a * 3 + 1) + .03 * math.sin(a * 8)) * (j == 0) + .02 * (j == 0)
            V.append(dinh_ra(a, q if j else max(.0, q)))
            nep = 1 + 2.2 * (ra_giuong(a, y) - (ra_giuong(a - .1, y) + ra_giuong(a + .1, y)) / 2) / .05 * .06
            C.append(mau("#e9e5da") * np.clip(nep, .7, 1.1) * (1 - .45 * math.exp(-y / .16) * rgb.uniform(.5, 1)))
    F = [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(len(cao) - 1) for i in range(n)]
    k.them(V, F, np.array(C))
    k.them(np.array(V) * (.985, 1, .985), [f[::-1] for f in F], "#6d6a66", nhe=(np.zeros((3, 3)), [[0, 1, 2]], [0, 0, 0]))
with k.chat("phang"):  # hốc mắt và miệng: lỗ rách tối om, mép chảy dài
    for x, y, w, h, m in ((-.42, 1.275, .16, .05, 0), (.42, 1.275, .16, .05, 0), (0, 1.115, .15, .062, 1)):
        P = []
        for i in range(12):
            t = i * TAU / 12
            yy = y + math.sin(t) * h * (1.35 if math.sin(t) < 0 else 1)
            P.append(dinh_ra(x + math.cos(t) * w * (1 - .3 * (math.sin(t) < 0)), yy, .009))
        k.them(P + [dinh_ra(x, y, .008)], [[12, i, (i + 1) % 12] for i in range(12)], "#0a090a")
with k.chat("tranh"):  # nón lá mười sáu vành
    k.tien("#bfa671", [(1.395, .5), (1.4, .505), (1.53, .36), (1.66, .215), (1.78, .085), (1.86, .012), (1.865, 0)], 14, dau=False)
    k.tien("#8f7a4c", [(1.86, .0), (1.78, .075), (1.53, .35), (1.4, .495)], 14, dau=False)
with k.chat("go-tron"):
    for y, r in ((1.402, .503), (1.47, .43), (1.54, .352), (1.61, .273), (1.68, .195), (1.75, .118)):
        k.vanh("#8d7443", 0, y, 0, r, .004 + .004 * (r > .5), canh=20, ngang=3)
k.xong(dam=.2, tia=1, xa=1400)

# ===== ÔNG KẸ: gã khổng lồ lông lá, lưng gù, vác bao bố =====
k = Khoi("nm-ke")
TOI, SAM = "#3b3438", "#2a2528"
KHOI = [((0, .95, -.05), (.84, .72, .72), 0, TOI), ((0, 1.55, -.12), (.86, .6, .62), 0, TOI), ((0, .55, 0), (.72, .45, .62), 0, SAM), ((0, 2.02, .22), (.42, .42, .42), 0, TOI), ((0, 1.86, .48), (.33, .22, .24), 0, "#4a4044"), ((0, 2.16, .5), (.36, .09, .14), 0, SAM)]
for s in (-1, 1):
    KHOI += [((s * .74, 1.68, .0), (.34, .34, .34), 0, TOI), ((s * .93, 1.38, .14), (.21, .34, .22), s * .25, TOI), ((s * .98, 1.05, .4), (.17, .24, .24), 0, SAM), ((s * .95, .86, .62), (.15, .15, .2), 0, SAM), ((s * .43, .3, .06), (.27, .34, .3), 0, SAM), ((s * .45, .12, .26), (.24, .13, .36), 0, SAM)]
with k.chat("long"):
    k.nan(KHOI, luoi=.05, giu=.32)


def chom(k, P, h, dai, c):
    """Một chỏm lông bết nhọn đầu, rủ xuống."""
    k.la(c, P, h, dai, dai * .34, tron(c, "#6b5f5c", .45), .5, dot=2)


with k.chat("long"), k.chi("gan"):
    for (tam_, r, _, c) in KHOI:
        if r[0] < .3 and r[1] < .3 or r[1] < .15:
            continue
        for i in range(round(170 * max(r) ** 2 + 26)):
            p = rgb.normal(size=3)
            p /= np.linalg.norm(p)
            P = np.array(tam_) + p * np.array(r) * .97
            if (P[2] > .45 and P[1] > 1.62 and abs(P[0]) < .4) or any(sum(((P - np.array(q)) / np.array(u)) ** 2) < .85 for q, u, _, _ in KHOI if q != tam_):
                continue
            chom(k, tuple(P), (p[0] * .55 + rgb.uniform(-.15, .15), -1 + .4 * max(p[1], 0), p[2] * .55 + rgb.uniform(-.15, .15)), rgb.uniform(.22, .38), cu(("#443b3e", "#352e32", "#4f4546")[i % 3], .8, 1.1))
    for i in range(26):  # bờm quanh đầu
        a = -1.9 + i * 3.8 / 25
        chom(k, (math.sin(a) * .4, 2.0 + .4 * math.cos(a), .16), (math.sin(a) * .8, .25 + math.cos(a) * .3, -.35), .34, cu("#4f4546", .8, 1.1))
        chom(k, (math.sin(a * .55) * .3, 1.7, .52 + .1 * math.cos(a)), (math.sin(a) * .2, -1, .25), .3, cu("#5b504e", .8, 1.1))
with k.chat("men"):
    k.ong("#1a0e0e", [(-.24, 1.86, .62), (-.12, 1.8, .7), (0, 1.785, .725), (.12, 1.8, .7), (.24, 1.86, .62)], [.02, .045, .055, .045, .02], 6, det=.9)
    for i in range(9):  # răng lởm chởm ngả vàng
        t = (i - 4) / 4
        x, z = t * .19, .735 - .09 * t * t
        dai = (.05, .035, .06, .03, .045, .035, .07, .03, .05)[i]
        k.tru("#a3946c", x, 1.825 + .035 * t * t, z, .013, .002, dai, 5) if i % 2 else k.tru("#b0a27a", x, 1.79 + .035 * t * t, z, .002, .014, dai, 5)
    for s in (-1, 1):
        for j in range(3):
            x = s * (.95 + (j - 1) * .085)
            k.ong("#4b4238", [(x, .83, .76), (x, .77, .86), (x, .67, .88)], [.03, .022, .003], 5)
            x = s * .45 + (j - 1) * .13
            k.ong("#4b4238", [(x, .11, .52), (x, .08, .63), (x, .015, .69)], [.04, .028, .004], 5)
        k.ong("#6f634f", [(s * .3, 2.28, .14), (s * .44, 2.46, .06), (s * .52, 2.62, .1), (s * .47, 2.74, .2)], [.085, .068, .042, .006], 7, c2="#a39474")
        for t in range(4):
            q = .15 + t * .2
            k.vanh("#5b5040", s * (.3 + .2 * q ** .8), 2.28 + q * .42, .14 - .1 * math.sin(q * 2.6), .078 - .036 * q, .009, rz=-s * .5, canh=9, ngang=4)
    for s in (-1, 1):
        k.cau("#15100f", s * .15, 2.075, .585, .062, .05, .05, 2)
with k.chat("son"), k.o("sang"):
    for s in (-1, 1):
        k.cau("#e8a63c", s * .148, 2.07, .622, .024, .02, .018, 1)
with k.chat("tranh"):  # bao bố vác sau lưng, căng phồng, vá víu
    k.nan([((-.42, 1.62, -.98), (.62, .66, .56), .2, "#7b6a4a"), ((-.5, 2.05, -.8), (.42, .36, .38), 0, "#7b6a4a"), ((-.2, 1.25, -1.0), (.42, .3, .4), 0, "#6b5b3e"), ((-.52, 2.34, -.56), (.17, .2, .18), 0, "#7b6a4a"), ((-.75, 1.45, -1.2), (.28, .3, .26), 0, "#75643f")], luoi=.06, giu=.4)
    k.ong("#7b6a4a", [(-.52, 2.4, -.52), (-.6, 2.44, -.25), (-.72, 2.2, .1), (-.82, 1.75, .32), (-.92, 1.2, .55), (-.95, .95, .62)], [.12, .09, .06, .05, .05, .07], 7)
with k.chat("tranh"):
    for y, r in ((2.4, .15), (2.43, .148)):
        k.vanh("#4a3b26", -.52, y - .03, -.52, r - .01, .016, rx=.5, canh=14, ngang=4)
with k.chat("vai"):
    for P, w, c, g in (((-.62, 1.8, -1.52), .3, "#5a4038", .2), ((-.2, 1.45, -1.5), .24, "#4b4f45", -.25)):
        with k.tai(*P, ry=math.pi + (.35 if P[0] < -.5 else -.35), rz=g):
            k.hop(c, 0, 0, 0, w, w * .9, .03, vat=.012)
            for i in range(5):
                for s in (-1, 1):
                    thanh(k, "#b0a27a", s * w / 2, (-.4 + i * .2) * w * .9, .012, .045, .008, .012)
k.xong(dam=.25, tia=2)

# ===== CỬA RA VÀO BÊN TRONG: vách 6 x 4, hai cánh cửa cao =====
k = Khoi("nm-cua")
with k.chat("go-tron"):
    for x, w in ((-2.29, 1.42), (2.29, 1.42)):
        k.hop(GO2, x, 2, -.02, w, 4, .18, vat=.006, chia=1)
        for i in range(8):  # ván ốp đứng
            k.hop(cu(GO, .65, 1.05), x - w / 2 + (i + .5) * w / 8, 2.0, .075, w / 8 - .008, 3.98, .03, vat=.005, chia=2)
            k.hop(cu(GO, .65, 1.05), x - w / 2 + (i + .5) * w / 8, 2.0, -.105, w / 8 - .008, 3.98, .03, vat=.005, chia=2)
    k.hop(cu(GO2), 0, 3.88, 0, 3.2, .24, .22, vat=.01), k.hop(cu(GO2), 0, 3.3, 0, 3.2, .14, .22, vat=.01)
    for s in (-1, 1):
        k.hop(cu(GO3), s * 1.45, 1.66, .11, .24, 3.32, .1, vat=.02).hop(cu(GO3, .7, .9), s * 1.45, .22, .13, .3, .44, .13, vat=.02)
        for e in (-.06, 0, .06):
            thanh(k, cu(GO), s * 1.45 + e, 1.85, .165, .02, 2.7, .02)
        k.hop(cu(GO3), s * 1.45, 1.66, -.12, .24, 3.32, .06, vat=.015)
        k.hop(cu(GO2), s * 1.5, 3.62, .03, .3, .5, .16, vat=.01)
        with k.tai(s * 1.32, 0, .1, ry=s * (.0 if s < 0 else -.03)):  # cánh cửa
            x = -s * .655
            for e in (-1, 1):
                k.hop(cu("#5b2f28", .75, 1), x + e * .57, 1.62, 0, .16, 3.18, .07, vat=.008, chia=1.6)
            for y, h in ((.18, .3), (1.25, .2), (2.42, .14), (3.12, .18)):
                k.hop(cu("#5b2f28", .75, 1), x, y, 0, .98, h, .066, vat=.008)
            for y, h in ((.74, .82), (1.85, 1.0), (2.76, .54)):
                tam(k, cu("#41211c", .8, 1), x, y, .0, .98, h), tam(k, cu("#41211c", .8, 1), x, y, .0, .98, h, math.pi)
                k.hop(cu("#5b2f28", .75, 1), x, y, 0, .76, h - .2, .056, vat=.022)
    k.hop(cu(GO3), 0, 3.36, .13, 3.3, .1, .16, vat=.03).hop(cu(GO3), 0, 3.96, .1, 6, .1, .1, vat=.02, chia=2)
    for x in np.linspace(-1.0, 1.0, 5):
        thanh(k, cu(GO), x, 3.58, .08, .045, .42, .05)
with k.chat("kinh"), k.o("den"):
    for i in range(6):
        w = 2.7 / 6
        if i != 3:
            ck = tron("#6d4a22", "#b98a3e", rgb.random())
            tam(k, ck, -1.35 + (i + .5) * w, 3.58, .06, w, .42), tam(k, ck * .8 if not isinstance(ck, str) else ck, -1.35 + (i + .5) * w, 3.58, .055, w, .42, math.pi)
with k.chat("dong"):
    for s in (-1, 1):
        k.hop(DONG, s * .16, 1.42, .14, .1, .34, .012, vat=.004)
        k.cau(DONG, s * .16, 1.5, .165, .035, .04, .025, 2)
        k.vanh(DONG, s * .16, 1.41, .175, .08, .012, rx=1.45, canh=14, ngang=5)
        for y in (.5, 1.7, 2.9):
            k.hop(DONG, s * 1.16, y, .14, .3, .05, .01, vat=.003)
k.xong(dam=.3, tia=2)

# ===== BIỆT THỰ BỎ HOANG: rộng 15 m, mặt tiền +z =====
k = Nha("nm-nha")
giam(k, sai=.008, be=.12, chia=2.5)
k.doi = {"go": "go-tron", "voi": "go-tron", "be-tong": "da", "son": "go-tron", "kim-loai": "go-tron", "vua-min": "go-tron"}
SON, MOC = "#a29c86", "#6a6256"  # sơn trắng ngà đã bạc, gỗ mốc


def vach_van(k, a, b, y0, cao, lo=(), day=.21, c=SON, mat=.45):
    """Vách ốp ván ngang chồng mí: từng tấm một sắc, tróc sơn lòi gỗ, vài tấm rơi mất. lo như `vach`. Trả về dat, ry."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    L = float(np.linalg.norm(b - a))
    ry = math.atan2(-(b - a)[1], (b - a)[0])
    n = round(cao / day)
    h = cao / n
    with k.tai(a[0], y0, a[1], ry=ry), k.chat("go-tron"):
        tam(k, "#17130f", L / 2, cao / 2, -.03, L, cao) if not lo else None
        V, C, F = [], [], []
        for j in range(n):
            v0, v1 = j * h, (j + 1) * h
            doan, u = [], 0.0
            for q in sorted(q for q in lo if q[2] < v1 - .03 and q[3] > v0 + .03) + [(L, L, 0, 0)]:
                if q[0] - u > .03:
                    m = max(1, math.ceil((q[0] - u) / 2.3))
                    cat = [u, *[u + (q[0] - u) * (i + rgb.uniform(-.25, .25)) / m for i in range(1, m)], q[0]]
                    doan += list(zip(cat, cat[1:]))
                u = max(u, q[1])
            for u0, u1 in doan:
                hong = rgb.random() < .035 and u1 - u0 < 2.6
                t = np.clip(mat + .35 * (1 - v0 / cao) ** 2 + rgb.uniform(-.4, .4), 0, 1)
                m = tron(c, MOC, t) * rgb.uniform(.8, 1.1) if not hong else mau("#1a1511")
                r, x = (.0, .0) if hong else (.035, .008)
                lech = rgb.uniform(-.012, .012) if u1 - u0 > .6 else 0
                g = len(V)
                V += [(u0, v0 + lech, x), (u1, v0 - lech, x), (u1, v0 - lech, r), (u0, v0 + lech, r), (u1, v1, x), (u0, v1, x)]
                C += [m * .4, m * .4, m * .92, m * .92, m, m]
                F += [[g, g + 1, g + 2, g + 3], [g + 3, g + 2, g + 4, g + 5]]
        with k.chi("gan"):
            k.them(V, F, np.array(C))
        with k.chi("xa"):
            # bản xa: vách trơn chia bốn dải cho khỏi đều màu
            for j in range(4):
                tam(k, tron(c, MOC, mat + .1) * (.85, 1, .9, 1)[j], L / 2, (j + .5) * cao / 4, .03, L, cao / 4)
    t, nn = (b - a) / L, np.array([-(b - a)[1], (b - a)[0]]) / L

    def dat(u, v, ra=0.0):
        q = a + t * u + nn * ra
        return q[0], y0 + v, q[1]
    return dat, ry


def cua_cu(k, P, w, h, ry, kieu):
    """Cửa sổ Pháp cũ: khung gỗ, ô kính vỡ, cánh chớp xệ. kieu: 0 đủ hai cánh, 1 rơi một cánh, 2 đóng ván, 3 còn ánh đèn."""
    with k.tai(*P, ry=ry):
        tam(k, "#0f0d0c", 0, 0, -.16, w, h)
        with k.chi("gan"):
            for s in (-1, 1):  # má cửa
                k.them([(s * w / 2, -h / 2, .03), (s * w / 2, -h / 2, -.16), (s * w / 2, h / 2, -.16), (s * w / 2, h / 2, .03)], [[0, 1, 2, 3][::-s]], "#3f392f")
        with k.chat("kinh"):
            for i in range(2):
                for j in range(3):
                    if rgb.random() < .7:
                        with k.o("den" if kieu == 3 else "goc"):
                            x, y, a, b = (i - .5) * w / 2, (j - 1) * h / 3, w / 4 - .02, h / 6 - .02
                            C = (mau("#8a5f2c") if kieu == 3 else mau("#46514e")) * rgb.uniform(.7, 1.2)
                            if rgb.random() < .3:  # mảnh vỡ
                                k.them([(x - a, y - b, -.07), (x + a, y - b, -.07), (x + a * .2, y - b * .1, -.07), (x - a, y + b * .8, -.07)], [[0, 1, 2, 3]], C)
                            else:
                                tam(k, C, x, y, -.07, a * 2, b * 2)
        g = tron(SON, MOC, .35)
        for s in (-1, 1):
            thanh(k, g * .8, s * (w / 2 - .03), 0, -.05, .06, h, .07)
            thanh(k, g * .8, 0, s * (h / 2 - .03), -.05, w, .06, .07)
            k.hop(g, s * (w / 2 + .07), 0, .05, .14, h + .1, .07, vat=.012)
        thanh(k, g * .8, 0, 0, -.05, .06, h, .06)
        for j in (-1, 1):
            thanh(k, g * .75, 0, j * h / 6, -.05, w, .035, .04)
        k.hop(g, 0, h / 2 + .12, .07, w + .42, .16, .12, vat=.02).hop(g * .9, 0, h / 2 + .23, .1, w + .52, .06, .2, vat=.015)
        k.hop(g * .85, 0, -h / 2 - .06, .09, w + .4, .1, .2, vat=.02)
        for s in (-1, 1):
            if kieu == 1 and s > 0 or kieu == 2:
                continue
            q = w / 2 - .02
            with k.tai(s * (w / 2 + .03), 0, .11, ry=-s * rgb.uniform(.1, .5), rz=s * rgb.uniform(-.01, .06)):
                c = tron("#4b5a4c", MOC, rgb.uniform(.1, .5))
                for e in (.035, q - .035):
                    thanh(k, c, s * e, 0, 0, .07, h, .04)
                for y in (-h / 2 + .05, 0, h / 2 - .05):
                    thanh(k, c, s * q / 2, y, 0, q, .1, .04)
                with k.chi("gan"):
                    m = round(h / .13)
                    for j in range(m):
                        if rgb.random() > .1 and abs((j + .5) / m - .5) > .03:
                            tam(k, c * rgb.uniform(.7, 1.05), s * q / 2, -h / 2 + (j + .5) * h / m, 0, q - .1, .12, rx=-.5)
                with k.chi("xa"):
                    tam(k, c * .8, s * q / 2, 0, .0, q, h)
        if kieu == 2:
            for y, r in ((-.45, .12), (.05, -.2), (.5, .07)):
                k.hop(cu("#7a6b55", .7, 1), rgb.uniform(-.05, .05), y * h / 1.9, .12, w + .55, .2, .035, rz=r, vat=.006)


def mai_da(k, A, B, C, D, hang, rong, c="#4e4a4b"):
    """Dốc mái lợp ván lợp: A, B mép dưới (trái, phải nhìn từ ngoài), C, D mép trên (phải, trái). Từng viên một sắc, rêu, sứt mẻ, thủng."""
    A, B, C, D = (np.array(p, float) for p in (A, B, C, D))
    nn = np.cross(B - A, D - A)
    nn /= np.linalg.norm(nn)
    P = lambda u, t: (A * (1 - t) + D * t) * (1 - u) + (B * (1 - t) + C * t) * u
    V, F, M = [], [], []
    with k.chat("go-tron"):
        for i in range(hang):
            t0, t1 = i / hang, min(1, (i + 1.12) / hang)
            n = max(1, round(np.linalg.norm(P(1, t0) - P(0, t0)) / rong))
            for j in range(n):
                if rgb.random() < .02 and 0 < i < hang - 1:
                    continue
                le = .5 * (i % 2) / n
                u0, u1 = max(0, (j - le * n) / n), (j + 1 - le * n) / n if j < n - 1 else 1
                s, g = rgb.uniform(0, .035) / hang * 8, len(V)
                r = rgb.random()
                m = tron(c, "#565a3c" if r < .3 else "#6b6459", r * 1.2 if r < .3 else rgb.uniform(0, .45)) * rgb.uniform(.65, 1.12)
                p0, p1 = P(u0 + .012 / n, t0 - s), P(u1 - .012 / n, t0 - s + rgb.uniform(-.01, .01))
                V += [p0 + nn * .03, p1 + nn * .03, p1 + nn * .075, p0 + nn * .075, P(u1 - .012 / n, t1) + nn * .03, P(u0 + .012 / n, t1) + nn * .03]
                M += [m * .35, m * .35, m * .9, m * .9, m, m]
                F += [[g, g + 1, g + 2, g + 3], [g + 3, g + 2, g + 4, g + 5]]
        with k.chi("gan"):
            k.them(V, F, np.array(M))
            Q = [P(u, t) for t in (0, .5, 1) for u in np.linspace(0, 1, 5)]
            k.them(Q, [[a * 5 + j, a * 5 + j + 1, a * 5 + j + 6, a * 5 + j + 5] for a in range(2) for j in range(4)], "#1c1815")
        with k.chi("xa"):
            for t in range(3):
                k.them([P(0, t / 3) + nn * .06, P(1, t / 3) + nn * .06, P(1, (t + 1) / 3) + nn * .06, P(0, (t + 1) / 3) + nn * .06], [[0, 1, 2, 3]], mau(c) * (.95, 1.1, 1)[t])
        k.them([A, B, C, D], [[3, 2, 1, 0]], "#2f2820")


def mai_tum(k, x, z, w, d, y, h, noc, **kw):
    """Mái bốn dốc nóc ngang."""
    X, Z, R = w / 2, d / 2, noc / 2
    G = [(x - X, y, z + Z), (x + X, y, z + Z), (x + X, y, z - Z), (x - X, y, z - Z)]
    N = [(x - R, y + h, z), (x + R, y + h, z)]
    for A, B, C, D in ((G[0], G[1], N[1], N[0]), (G[1], G[2], N[1], N[1]), (G[2], G[3], N[0], N[1]), (G[3], G[0], N[0], N[0])):
        mai_da(k, A, B, C, D, **kw)
    with k.chat("go-tron"):
        for g, m in zip(G, (N[0], N[1], N[1], N[0])):
            k.ong("#3a3432", [np.array(g) + (0, .09, 0), np.array(m) + (0, .09, 0)], .085, 5)
        if noc:
            k.hop("#3a3432", x, y + h + .1, z, noc + .1, .16, .22, vat=.03)
        for m in range(4):  # diềm mái
            L, xa = ((w, Z), (d, X))[m % 2]
            with k.tai(x, y, z, ry=m * math.pi / 2):
                k.hop(tron(SON, MOC, .5), 0, -.1, xa - .04, L, .2, .06, vat=.01, chia=2)


# nền đá, sàn
with k.chat("gach"):
    k.hop("#75594c", 0, .22, 0, 14.0, .45, 10.4, vat=.02, chia=1.4)
with k.chat("da"):
    k.hop("#6f6a5f", 0, .06, 0, 15, .14, 11.4, vat=.03, chia=1.6)
    k.hop("#77716a", 0, .48, 0, 14.1, .1, 10.5, vat=.02, chia=2)
W1, D1, Y1, H1 = 13.6, 10.0, .5, 4.5
# tầng trệt
for i, (a, b, lo) in enumerate((((-W1 / 2, 5), (W1 / 2, 5), [(2.2, .75, 1.3, 2.3, 1), (6.8, 0, 2.3, 2.9, -1), (10.7, .75, 1.3, 2.3, 3)]),
                                ((W1 / 2, 5), (W1 / 2, -5), [(2.2, .9, 1.2, 2.1, 0), (5.0, .9, 1.2, 2.1, 2), (7.8, .9, 1.2, 2.1, 1)]),
                                ((W1 / 2, -5), (-W1 / 2, -5), [(2.4, .9, 1.2, 2.1, 2), (6.8, .9, 1.2, 2.1, 0), (11.2, .9, 1.2, 2.1, 1)]),
                                ((-W1 / 2, -5), (-W1 / 2, 5), [(2.2, .9, 1.2, 2.1, 1), (5.0, .9, 1.2, 2.1, 0), (7.8, .9, 1.2, 2.1, 0)]))):
    dat, ry = vach_van(k, a, b, Y1, H1, [(u - w / 2, u + w / 2, v, v + h) for u, v, w, h, _ in lo], mat=.4)
    for u, v, w, h, kieu in lo:
        if kieu >= 0:
            cua_cu(k, dat(u, v + h / 2), w, h, ry, kieu)
with k.chat("go-tron"):
    g = tron(SON, MOC, .45)
    for sx in (-1, 1):
        for sz in (-1, 1):
            k.hop(g, sx * (W1 / 2), 2.75, sz * 5, .24, 4.5, .24, vat=.015)
    k.hop(g, 0, 5.02, 0, 14.0, .16, 10.4, vat=.02, chia=2).hop(g * .9, 0, 5.15, 0, 14.3, .1, 10.7, vat=.02, chia=2)
# lầu, hơi nghiêng vì lún
with k.tai(-.25, 5.18, 0, rz=.012):
    W2, D2, H2 = 12.4, 9.0, 3.8
    for a, b, lo in (((-W2 / 2, 4.5), (W2 / 2, 4.5), [(1.95, .9, 1.2, 2.1, 2), (4.75, .9, 1.2, 2.1, 0), (7.5, .9, 1.2, 2.1, 1)]),
                     ((W2 / 2, 4.5), (W2 / 2, -4.5), [(5.4, .9, 1.1, 1.9, 0), (7.6, .9, 1.1, 1.9, 1)]),
                     ((W2 / 2, -4.5), (-W2 / 2, -4.5), [(2.2, .9, 1.1, 1.9, 0), (6.2, .9, 1.1, 1.9, 1), (10.2, .9, 1.1, 1.9, 2)]),
                     ((-W2 / 2, -4.5), (-W2 / 2, 4.5), [(2.2, .9, 1.1, 1.9, 3), (6.2, .9, 1.1, 1.9, 0)])):
        dat, ry = vach_van(k, a, b, 0, H2, [(u - w / 2, u + w / 2, v, v + h) for u, v, w, h, _ in lo], mat=.5)
        for u, v, w, h, kieu in lo:
            cua_cu(k, dat(u, v + h / 2), w, h, ry, kieu)
    with k.chat("go-tron"):
        for sx in (-1, 1):
            for sz in (-1, 1):
                k.hop(g, sx * W2 / 2, 1.9, sz * 4.5, .22, 3.8, .22, vat=.015)
        for i in range(13):  # con sơn đỡ mái
            for s in (-1, 1):
                k.hop(g * .9, -5.7 + i * .95, 3.72, s * 4.72, .1, .24, .4, vat=.015)
    mai_tum(k, 0, 0, 13.4, 10.1, 3.88, 3.4, 5.6, hang=12, rong=.42)
    # cửa mái giữa dốc trước
    with k.tai(-1.6, 4.55, 3.1):
        vach_van(k, (-.75, .6), (.75, .6), 0, 1.35, [(.4, 1.1, .3, 1.15)], mat=.5)
        cua_cu(k, (0, .725, .6), .7, .85, 0, 3)
        for s in (1, -1):
            with k.chat("go-tron"):
                k.them([(s * .75, 0, .6), (s * .75, 1.35, .6), (s * .75, 1.35, -1.6), (s * .75, 0, -.4)], [[0, 3, 2, 1][::s]], g * .7)
        mai_da(k, (-1.0, 1.2, -1.6), (-1.0, 1.2, .85), (0, 2.0, .85), (0, 2.0, -2.2), 3, .42)
        mai_da(k, (1.0, 1.2, .85), (1.0, 1.2, -1.6), (0, 2.0, -2.2), (0, 2.0, .85), 3, .42)
        with k.chat("go-tron"):
            k.them([(-.8, 1.33, .62), (.8, 1.33, .62), (0, 1.97, .62)], [[0, 1, 2]], g * .85)
# tháp góc phải
with k.tai(5.05, 4.9, 2.6, rz=-.022):
    w = 4.2
    X = w / 2
    for i, (a, b, lo) in enumerate((((-X, X), (X, X), [(X, 3.6, 1.2, 2.2, 3), (X, .8, 1.2, 1.9, 0)]), ((X, X), (X, -X), [(X, 3.6, 1.2, 2.2, 1), (X, .8, 1.2, 1.9, 2)]), ((X, -X), (-X, -X), [(X, 4.2, 1.0, 1.6, 0)]), ((-X, -X), (-X, X), [(X, 4.4, 1.0, 1.4, 1)]))):
        dat, ry = vach_van(k, a, b, 0, 6.9, [(u - q / 2, u + q / 2, v, v + h) for u, v, q, h, _ in lo], mat=.5)
        for u, v, q, h, kieu in lo:
            cua_cu(k, dat(u, v + h / 2), q, h, ry, kieu)
    with k.chat("go-tron"):
        for sx in (-1, 1):
            for sz in (-1, 1):
                k.hop(g, sx * X, 3.45, sz * X, .22, 6.9, .22, vat=.015)
        for y, q in ((3.1, .3), (6.85, .4)):
            k.hop(g, 0, y, 0, w + q, .14, w + q, vat=.02, chia=1.2)
        for i in range(5):
            for m in range(4):
                with k.tai(0, 0, 0, ry=m * math.pi / 2):
                    k.hop(g * .9, -1.8 + i * .9, 6.65, X + .18, .1, .3, .36, vat=.015)
    mai_tum(k, 0, 0, 5.1, 5.1, 6.98, 4.9, 0, hang=15, rong=.4)
    with k.chat("go-tron"):  # cột thu lôi, chong chóng gió han gỉ
        k.tien("#4b3f36", [(11.7, .16), (11.9, .1), (12.0, .14), (12.1, .05), (13.3, .02)], 6)
        k.ong("#4b3f36", [(-.55, 12.7, 0), (.5, 12.76, 0)], .02, 4)
        hai_mat(k, "#4b3f36", [(-.6, 12.55, 0), (-.25, 12.72, 0), (-.6, 12.9, 0)], [[0, 1, 2]])
# hiên trước: sàn ván, cột tiện, mái xệ
with k.chat("go-tron"):
    for i in range(24):
        k.hop(cu("#7a7060", .65, 1.05), -3.45 + i * .3, .5, 6.65, .285, .07, 3.2, rz=rgb.uniform(-.015, .015), vat=.008, chia=3.3)
    k.hop(cu(MOC), 0, .36, 8.2, 7.1, .2, .08, vat=.01, chia=2)
    for j in range(3):
        k.hop(cu("#756a59", .8, 1), 0, .4 - j * .14, 8.42 + j * .27, 3.4, .06, .32, rz=.006 * j, vat=.01, chia=1.8)
        k.hop("#2c261f", 0, .32 - j * .13, 8.3 + j * .27, 3.3, .14, .03, vat=.005)
    for x in (-3.3, -1.75, 1.75, 3.3):
        k.hop(g, x, .8, 7.95, .26, .55, .26, vat=.015)
        k.tien(g * .95, [(1.07, .1), (1.12, .125), (1.18, .08), (1.35, .105), (2.2, .1), (3.0, .075), (3.06, .11), (3.12, .11), (3.15, .08)], 7, tam=(x, 7.95))
        k.hop(g, x, 3.3, 7.95, .24, .32, .24, vat=.015)
        for s in (-1, 1):  # con sơn cong
            if abs(x + s * .5) < 3.5:
                k.ong(g * .85, [(x + s * .08, 3.0, 7.95), (x + s * .18, 3.25, 7.95), (x + s * .5, 3.42, 7.95)], .035, 4)
    k.hop(g, 0, 3.52, 7.95, 7.2, .16, .2, rz=.008, vat=.015, chia=2)
    for a, b in (((-3.3, 7.95), (-1.75, 7.95)), ((1.75, 7.95), (3.3, 7.95)), ((-3.3, 5.1), (-3.3, 7.95)), ((3.3, 5.1), (3.3, 7.95))):
        a, b = np.array(a), np.array(b)
        L = np.linalg.norm(b - a)
        with k.tai(a[0], 0, a[1], ry=math.atan2(-(b - a)[1], (b - a)[0])):
            for y in (.72, 1.38):
                k.hop(g * .9, L / 2, y, 0, L, .07, .08, vat=.01)
            for i in range(round(L / .2)):
                if rgb.random() > .18:  # rụng vài con tiện
                    k.ong(g * rgb.uniform(.7, 1.05), [((i + .5) * .2, .74, 0), ((i + .5) * .2 + rgb.uniform(-.02, .02), 1.36, 0)], .025, 4)
    mai_da(k, (-3.9, 3.6, 8.45), (3.9, 3.7, 8.45), (3.9, 4.8, 5.05), (-3.9, 4.72, 5.05), 6, .42)
    # cửa chính mở hé vào bóng tối
    for s in (-1, 1):
        k.hop(g, s * 1.24, 1.98, 5.06, .2, 3.0, .16, vat=.02)
        with k.tai(s * 1.13, .53, 5.02, ry=-s * (2.2 if s < 0 else 2.5), rz=.0 if s < 0 else -.03):
            q = 1.1
            for e in (.07, q - .07):
                thanh(k, cu("#4a302a", .8, 1), -s * e, 1.4, 0, .14, 2.8, .06)
            for y, h in ((.12, .24), (1.2, .16), (2.7, .2)):
                thanh(k, cu("#4a302a", .8, 1), -s * q / 2, y, 0, q - .28, h, .06)
            for ry in (0, math.pi):
                tam(k, "#38231f", -s * q / 2, 1.4, 0, q - .2, 2.7, ry)
    k.hop(g, 0, 3.55, 5.1, 2.9, .2, .22, vat=.03)
    # bảng gỗ khắc tên treo xích
    with k.tai(0, 3.08, 8.0, rz=.05):
        k.hop("#4a3a2b", 0, 0, 0, 2.5, .46, .06, vat=.012)
        for s in (-1, 1):
            k.ong("#4b3f36", [(s * 1.0, .2, 0), (s * 1.0, .42, 0)], .012, 4)
with k.chat("kinh"), k.o("goc"):
    tam(k, "#070606", 0, 1.98, 4.86, 2.5, 2.95)
with k.tai(0, 3.08, 8.0, rz=.05):
    chu(k, "NHÀ ÔNG KẸ", 0, 0, .034, .24, "#b7aa88", 2.2, o="goc", chat="go-tron")
for s in (-1, 1):  # đèn bão treo hiên
    with k.chat("go-tron"):
        k.ong("#3a332c", [(s * 1.75, 3.0, 8.15), (s * 1.75, 2.9, 8.25), (s * 1.75, 2.78, 8.25)], .012, 4)
        k.tien("#3a332c", [(2.7, .03), (2.74, .09), (2.78, .02)], 6, tam=(s * 1.75, 8.25)).tien("#3a332c", [(2.38, .08), (2.42, .09), (2.44, .06)], 6, tam=(s * 1.75, 8.25))
    with k.chat("kinh"), k.o("den"):
        k.tien("#c98a3e", [(2.44, .055), (2.55, .075), (2.7, .045)], 6, tam=(s * 1.75, 8.25))
# ống khói gạch sứt
with k.chat("gach"):
    with k.tai(-4.4, 9.4, -1.8, rz=.03):
        k.hop("#6b4a3e", 0, 1.7, 0, 1.0, 3.6, .9, vat=.02, chia=1.2).hop("#6b4a3e", 0, 3.35, 0, 1.2, .22, 1.1, vat=.02).hop("#7a5546", -.2, 3.62, 0, .7, .32, 1.0, vat=.03)
        k.hop("#120f0e", .3, 3.47, 0, .45, .02, .7, vat=.004)


def nhanh(k, P, h, dai, r, cap):
    """Cành khô chia nhánh."""
    P, h = np.array(P, float), np.array(h, float)
    diem = [P]
    for i in range(3):
        h = h / np.linalg.norm(h) + rgb.normal(size=3) * .22 + (0, .06, 0)
        diem.append(diem[-1] + h / np.linalg.norm(h) * dai / 3)
    k.ong("#564c41", diem, np.linspace(r, r * .55 if cap else .006, 4), 6 if cap > 1 else 4)
    if cap:
        for i in range(3 if cap > 1 else 2):
            nhanh(k, diem[3 - i % 2], h + rgb.normal(size=3) * (.75, .35, .75), dai * rgb.uniform(.5, .72), r * .5, cap - 1)


with k.chat("vo-cay"):  # hai cây chết khô
    for s in (-1, 1):
        nhanh(k, (s * 9, -.05, 5.5), (-s * .02, 1, 0), 2.6, .27, 3)
        for i in range(4):
            a = i * TAU / 4 + .5
            k.ong("#564c41", [(s * 9, .35, 5.5), (s * 9 + math.cos(a) * .35, .08, 5.5 + math.sin(a) * .35), (s * 9 + math.cos(a) * .75, -.05, 5.5 + math.sin(a) * .75)], [.16, .09, .02], 5)
with k.chat("la-xanh"), k.chi("gan"):  # dây leo úa bám vách, cỏ dại quanh chân nhà
    for x0, y0, z, cao, n in ((-5.9, .5, 5.06, 5.2, 90), (6.2, .5, 5.06, 3.6, 60)):
        for i in range(n):
            t = rgb.random() ** 1.3
            x = x0 + math.sin(t * 5) * .35 + rgb.normal() * .32 * (1 - t * .6)
            k.la(("#4a4a28", "#5f5530", "#3c4226")[i % 3], (x, y0 + t * cao, z + .02), (rgb.uniform(-1, 1), -.6, .5), rgb.uniform(.16, .3), .14, "#7a6a3c", .3, dot=2)
    for i in range(110):
        a = rgb.uniform(0, 4)
        c = a % 1
        x, z = ((-7.4 + c * 4, 5.6), (3.6 + c * 3.8, 5.6), (7.4, -5.5 + c * 11), (-7.4, -5.5 + c * 11))[int(a)]
        k.la("#54502e", (x + rgb.normal() * .12, 0, z + rgb.normal() * .12), (rgb.uniform(-.5, .5), 1, rgb.uniform(-.5, .5)), rgb.uniform(.3, .7), .035, "#8c7d4a", .5, dot=2)
k.xong(dam=.3, tia=2, xa=4000)
xuat("nha-ma", 14)
