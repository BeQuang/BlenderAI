"""Bộ Đồ trong nhà, từ thời bao cấp tới nay: quạt, phích nước, ấm chén, ti vi, máy khâu, tủ chè, chõng tre, võng, ghế nhựa, bàn inox, trường kỷ, tủ thờ, đèn dầu, tủ lạnh, đồng hồ.

Chạy: python script-blender/do-vat-le-hoi/do_nha.py [tên mẫu ...]
"""
from chung import *

DONG_THAU, GANG = "#a8823c", "#2b2d30"
XA_CU = ("#cfe0d2", "#e8dfcc", "#d9c9d6", "#bcd6d2", "#efe7d8", "#c9d8e0")
PI2 = math.pi / 2


# ===== HOA VĂN VẼ TRÊN MẶT: f(x, y, h) -> điểm cao h trên mặt vật =====
def mat_tron(P, r0=None):
    """Mặt của vật tiện tròn có đường sinh P = [(y, r)]; x là độ dài cung tính ở bán kính r0."""
    Y, R = np.array(P, float).T
    r0 = r0 or R.max()
    return lambda x, y, h=0: (math.sin(x / r0) * (np.interp(y, Y, R) + h), y, math.cos(x / r0) * (np.interp(y, Y, R) + h))


def mat_phang(z, x0=0.0, y0=0.0):
    return lambda x, y, h=0: (x + x0, y + y0, z + h)


def ve(k, f, P, c, h=.0006, c2=None):
    """Tô một mảng lồi trên mặt f; c ở giữa, c2 ở mép. P ngược chiều kim đồng hồ."""
    P = np.array(P, float)
    n = len(P)
    k.them([f(*p, h) for p in (P.mean(0), *P)], [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)], np.array([mau(c)] + [mau(c if c2 is None else c2)] * n))


def ve_la(k, f, x, y, a, dai, rong, c, h=.0006, c2=None, tu=0):
    """Cánh hoa hay lá thuôn, gốc ở (x, y), chỉ về hướng a. tu: 0 nhọn đầu, 1 tròn đầu."""
    d, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    B = [(0, 0), (.3, -.38), (.68, -.5), (.92, -.3 * tu - .1), (1, 0), (.92, .3 * tu + .1), (.68, .5), (.3, .38)]
    ve(k, f, [np.array([x, y]) + d * dai * t + n * rong * w for t, w in B], c, h, c2)


def ve_day(k, f, P, w, c, h=.0005, dot=3):
    """Nét vẽ mềm qua các điểm P, bề rộng w thon về cuối."""
    P = noi_suy(P, dot)
    t = np.gradient(P, axis=0)
    n = np.stack([-t[:, 1], t[:, 0]], 1) / (np.linalg.norm(t, axis=1, keepdims=True) + 1e-9)
    w = np.linspace(w, w * .45, len(P))[:, None] / 2
    m = len(P)
    k.them([f(*p, h) for p in np.concatenate([P - n * w, P + n * w])], [[i, i + 1, m + i + 1, m + i] for i in range(m - 1)], c)


def ve_hoa(k, f, x, y, r, n, c, c2=None, nhi=VANG, h=.0008, a0=.3):
    """Bông hoa nhìn thẳng, n cánh tròn."""
    for i in range(n):
        ve_la(k, f, x, y, a0 + i * TAU / n, r, r * 3.9 / n, c, h + .0002 * (i % 2), c2, 1)
    ve(k, f, tron_phang(r * .24, 7, x, y), nhi, h + .0006)


def ve_mau_don(k, f, x, y, r, c, c2, la="#4d7040", la2="#7d9a5a", nhi=VANG, a0=0.0):
    """Bông mẫu đơn ba lớp cánh, năm lá xoè phía sau."""
    for i in range(5):
        a = a0 + .5 + i * TAU / 5
        ve_la(k, f, x + math.cos(a) * r * .7, y + math.sin(a) * r * .7, a + .25 * (-1) ** i, r * .95, r * .5, la, .0004 + .0001 * (i % 2), la2)
    for q, (s, n) in enumerate(((1, 8), (.72, 6), (.44, 5))):
        for i in range(n):
            ve_la(k, f, x, y, a0 + q * .4 + i * TAU / n, r * s, r * s * 4.6 / n, tron(c, c2, q * .2), .0007 + .0003 * q + .0001 * (i % 2), tron(c, c2, .55 + .2 * q), 1)
    ve(k, f, tron_phang(r * .14, 7, x, y), nhi, .0018)


def xa_cu():
    return mau(XA_CU[rng.integers(len(XA_CU))]) * rng.uniform(.75, 1.1)


def ve_chim(k, f, x, y, s, chieu=1, c=xa_cu):
    """Con chim đậu nhìn ngang bằng mảnh trai ghép; dài chừng s."""
    g = lambda X, Y, h=0: f(x + X * chieu, y + Y, h)
    ve_ = lambda P, h: ve(k, g, P if chieu > 0 else P[::-1], c(), h)
    e = lambda cx, cy, rx, ry, a: [(cx + rx * math.cos(q) * math.cos(a) - ry * math.sin(q) * math.sin(a), cy + rx * math.cos(q) * math.sin(a) + ry * math.sin(q) * math.cos(a)) for q in np.linspace(0, TAU, 10, endpoint=False)]
    ve_(e(0, 0, s * .27, s * .15, .5), .0008)
    ve_(e(s * .25, s * .2, s * .11, s * .1, 0), .001)
    ve_([(s * .34, s * .17), (s * .46, s * .19), (s * .34, s * .23)], .0009)
    for i in range(3):
        ve_(e(-s * (.06 + .1 * i), s * (.02 - .05 * i), s * .16, s * .05, .75 + .12 * i), .0012 + .0002 * i)
        ve_(e(-s * (.42 + .04 * i), -s * (.2 + .05 * i), s * .24, s * .03, .42 + .16 * i), .0006 + .0002 * i)


def kham_canh(k, f, w, h, hat=0, chim=True, o_hoa=5):
    """Tranh khảm trai trong ô w x h, tâm ở gốc của f: gốc mai uốn, hoa, lá, chim đậu, tảng đá."""
    g = np.random.default_rng(hat)
    s = 1 if hat % 2 else -1
    X = lambda t: s * w * t
    than = [(X(-.36), -h * .44), (X(-.26), -h * .2), (X(-.34), h * .02), (X(-.12), h * .16), (X(.08), h * .12), (X(.34), h * .3)]
    with k.chat("ngoc"), k.chi("gan"):
        d = min(w, h)
        ve_day(k, f, than, d * .055, xa_cu())
        nh = [[than[1], (X(-.05), -h * .16), (X(.16), -h * .26), (X(.36), -h * .2)], [than[3], (X(-.2), h * .32), (X(-.06), h * .42)], [than[2], (X(-.42), h * .2)], [than[4], (X(.2), -h * .02), (X(.4), h * .02)]]
        for p in nh:
            ve_day(k, f, p, d * .03, xa_cu())
        for p in [than[5], *[q[-1] for q in nh], than[3], nh[0][1], nh[3][1]][:o_hoa + 1]:
            ve_hoa(k, f, p[0], p[1], d * g.uniform(.075, .1), 5, xa_cu(), xa_cu(), "#c9a860", a0=g.uniform(0, 2))
            for i in range(3):
                a = g.uniform(0, TAU)
                ve_la(k, f, p[0] + d * .09 * math.cos(a), p[1] + d * .09 * math.sin(a), a, d * .1, d * .04, mau("#9fb8a0") * g.uniform(.8, 1.1), .0005)
        y0 = -h * .485
        for i, (x, b, c) in enumerate(((-.38, .17, .13), (-.26, .12, .08), (-.44, .1, .07))):  # hòn non bộ và cỏ dưới gốc
            ve(k, f, [(X(x) + d * b * u, y0 + d * c * v) for u, v in ((-1, 0), (1, 0), (.82, .5), (.45, .62), (.2, 1), (-.25, .9), (-.5, .5), (-.85, .45))], xa_cu() * (.9 - .1 * i), .0005 + .0002 * i)
        for i in range(7):
            ve_la(k, f, X(-.12 + .07 * i), y0, PI2 + g.uniform(-.5, .5), d * g.uniform(.06, .11), d * .022, mau("#9fb8a0") * g.uniform(.8, 1.1), .0004)
        if chim:
            ve_chim(k, f, X(.06), h * .12 + d * .1, d * .3, s)


def vien_chi(k, f, w, h, day=.004, c=None):
    """Đường chỉ khảm chạy quanh ô w x h."""
    with k.chat("ngoc"), k.chi("gan"):
        for a, b, ww, hh in ((0, h / 2, w, day), (0, -h / 2, w, day), (w / 2, 0, day, h), (-w / 2, 0, day, h)):
            ve(k, f, [(a - ww / 2, b - hh / 2), (a + ww / 2, b - hh / 2), (a + ww / 2, b + hh / 2), (a - ww / 2, b + hh / 2)], c or xa_cu(), .0006)


# ===== ĐỒ NGHỀ =====
def vong_dem(k, trong, ngoai, c, chat="nhua"):
    """Dải nối hai đường khép kín cùng số điểm 3D (viền màn hình, khung); mặt ngửa về phía người nhìn khi cả hai ngược chiều kim đồng hồ."""
    n = len(trong)
    with k.chat(chat):
        k.them([*trong, *ngoai], [[i, n + i, n + (i + 1) % n, (i + 1) % n] for i in range(n)], c)


def day_dien(k, P, c="#2a2a2c", r=.003):
    """Dây điện bò trên đất, cuối dây có phích cắm hai chấu."""
    P = noi_suy(P, 4)
    d = P[-1] - P[-2]
    with k.chat("cao-su"):
        k.ong(c, P, r, 5)
        with k.tai(*P[-1], ry=math.atan2(d[0], d[2])):
            k.ong(c, [(0, .006, 0), (0, .009, .012), (0, .009, .034)], [.004, .009, .011], 8)
    with k.tai(*P[-1], ry=math.atan2(d[0], d[2])), k.chat("thep"), k.chi("gan"):
        for s in (-1, 1):
            k.ong(DONG_THAU, [(s * .005, .009, .032), (s * .005, .009, .052)], .0018, 5)


def num(k, x, y, z, r, c, chat="nhua", khia=0, day=.012, vach=None):
    """Núm vặn tròn mặt nhìn ra +z; khia: số khía tay vặn; vach: màu vạch chỉ."""
    with k.tai(x, y, z, rx=PI2):
        with k.chat(chat):
            k.tien(c, [(0, r), (day * .8, r * .94), (day, r * .82)], 16, nep=.05 if khia else 0, so_nep=khia)
        if vach:
            with k.chat("son"), k.chi("gan"):
                k.hop(vach, 0, day + .0003, -r * .4, r * .14, .0008, r * .7, vat=.0002)


def canh_quat(k, n, r0, R, rong, xoan, c, chat="nhua", day=.0015, luoi=(6, 6)):
    """Cánh quạt quay quanh trục z, bầu ở gốc: bản cánh phình ở ngoài, vặn theo xoan."""
    for i in range(n):
        a0 = i * TAU / n + .3

        def f(u, v):
            r = r0 + (R * (1 - .13 * abs(2 * u - 1) ** 3) - r0) * v
            a = a0 + (u - .5) * rong * np.interp(v, [0, .3, .7, 1], [.42, .78, 1, .95]) / max(r, r0) + .25 * v
            return r * math.sin(a), r * math.cos(a), -(u - .5) * xoan * (1 - .4 * v) + .012 * math.sin(u * math.pi)
        tam_cong(k, f, *luoi, c, chat, day)


# ===== QUẠT, PHÍCH, ẤM CHÉN =====
@mau_vat("quat-ban", ao=.12, xa=1700)
def _(k):
    XANH, KEM_ = "#6f9a94", "#d8d2bf"
    yt, zt = .315, .01
    with k.chat("son"):  # đế gang sơn, cổ, bầu máy
        k.tien(np.array([mau(XANH) * t for t in (.6, .8, 1, 1.05, 1.05, 1)]), [(0, .092, .118), (.01, .1, .127), (.026, .097, .123), (.042, .078, .1, 0, -.004), (.052, .046, .058, 0, -.016), (.056, .03, .036, 0, -.024)], 32)
        k.ong(XANH, [(0, .05, -.03), (0, .08, -.034), (0, .16, -.042), (0, .235, -.052), (0, .262, -.055)], [.026, .021, .0175, .017, .021], 14)
        k.hop(KEM_, 0, .0365, .083, .096, .003, .046, rx=.42, vat=.001)
        with k.tai(0, yt, zt, rx=PI2):
            k.tien(np.array([mau(c) for c in (XANH, XANH, XANH, KEM_, KEM_, XANH, XANH)]), [(-.15, .012), (-.146, .034), (-.128, .05), (-.112, .054), (-.106, .055), (-.103, .054), (-.03, .058)], 28)
            with k.chi("gan"):
                for i in range(10):  # khe tản nhiệt sau bầu
                    a = i * TAU / 10
                    k.hop("#2f4442", math.sin(a) * .042, -.137, math.cos(a) * .042, .004, .003, .016, ry=a, rx=.72, vat=.0008)
        k.hop(XANH, 0, yt - .052, -.055, .034, .03, .036, vat=.006)
    for i, c in enumerate(("#a83228", KEM_, KEM_, KEM_)):  # bốn phím bấm
        with k.chat("nhua"):
            k.hop(c, -.033 + i * .022, .0405, .084, .016, .012, .03, rx=.42, vat=.003)
    with k.chat("thep"):
        k.tru(INOX, 0, yt + .062, -.05, .005, .005, .022, 8).cau(INOX, 0, yt + .078, -.05, .009, .007, .009, muc=1)
        # lồng quạt: hai vành ôm nhau, nan toả từ tâm
        R, c = .188, "#c4c6c2"
        for z, r, d in ((.047, R, .0036), (.04, R - .001, .003), (.088, .112, .0016), (-.003, .112, .0016), (.0935, .05, .0018)):
            k.vanh(c, 0, yt, zt + z, r, d, rx=PI2, canh=24, ngang=5)
        for noi, n, d in (("gan", 44, .0011), ("xa", 12, .0018)):
            with k.chi(noi):
                for i in range(n):
                    s_, c_ = math.sin(i * TAU / n), math.cos(i * TAU / n)
                    for M in (((.034, .097), (.112, .0895), (.166, .073), (R, .047)), ((.05, -.008), (.112, -.0045), (.168, .012), (R, .04))):
                        k.ong(c, [(s_ * r, yt + c_ * r, zt + z) for r, z in M], d, 3)
    with k.tai(0, yt, zt + .04):
        canh_quat(k, 4, .02, .168, .15, .055, "#4f86a4")
    with k.tai(0, yt, zt, rx=PI2):
        with k.chat("nhua"):
            k.tien("#3f7492", [(.012, .03), (.05, .03), (.062, .026), (.07, .012)], 18)
        with k.chat("son"):
            k.tien(np.array([mau(c) for c in (KEM_, KEM_, SON_DO, SON_DO)]), [(.092, .037), (.099, .036), (.0995, .024), (.1, .001)], 22)
    day_dien(k, [(0, .02, -.115), (.03, .003, -.16), (.13, .003, -.17), (.19, .003, -.1), (.17, .003, -.02)])


@mau_vat("quat-tran", ao=.25, dat=False)
def _(k):
    """Quạt treo: móc ở y = 0, cánh ở y = -0,46; sải cánh 1,4 m."""
    XANH, KEM_, y = "#7c9a8c", "#d9d3c0", -.47
    with k.chat("son"):
        k.tien(np.array([mau(XANH) * t for t in (.85, 1, 1, .9)]), [(-.075, .022), (-.06, .034), (-.012, .066), (0, .068)], 26)
        k.tien(np.array([mau(XANH) * t for t in (.9, 1, 1.05, .9)]), [(y + .075, .06), (y + .09, .052), (y + .15, .028), (y + .155, .022)], 26)
    with k.chat("thep"):
        k.ong("#c2c4c0", [(0, -.06, 0), (0, y + .14, 0)], .0115, 12)
        k.tien("#c2c4c0", [(y - .004, .1375), (y + .006, .1375)], 40)
    with k.chat("son"):  # bầu máy hai nửa úp
        k.tien(np.array([mau(c) for c in (XANH, XANH, XANH, KEM_, KEM_, KEM_, XANH, XANH, XANH)]), [(y - .058, .03), (y - .054, .07), (y - .044, .098), (y - .036, .112), (y - .02, .13), (y + .02, .13), (y + .038, .112), (y + .056, .085), (y + .08, .058)], 40)
        k.tien(np.array([mau(c) for c in (SON_DO, KEM_, KEM_)]), [(y - .066, .012), (y - .064, .026), (y - .056, .034)], 20)
        with k.chi("gan"):  # khe thoáng quanh nắp trên
            for i in range(18):
                a = i * TAU / 18
                k.hop("#33443c", math.sin(a) * .1, y + .049, math.cos(a) * .1, .005, .003, .026, ry=a, rx=.62, vat=.001)
    for i in range(3):
        with k.tai(0, y - .012, 0, ry=i * TAU / 3 + .35):
            with k.chat("son"):  # tay bắt cánh toè chữ Y
                k.hop(XANH, 0, -.004, .155, .042, .008, .11, vat=.002).hop(XANH, 0, -.004, .235, .105, .006, .06, vat=.002)
            with k.chat("thep"), k.chi("gan"):
                for x, z in ((-.035, .245), (.035, .245), (0, .222), (-.012, .125), (.012, .125)):
                    k.cau("#c2c4c0", x, .0015, z, .006, .004, .006, muc=1).cau("#c2c4c0", x, -.008, z, .006, .004, .006, muc=1)

            def f(u, v):
                x = 2 * u - 1
                w = np.interp(v, [0, .06, .5, 1], [.115, .125, .138, .15])
                return x * w / 2, x * .013 * (1 - .3 * v) + .003 + .006 * (1 - x * x), .215 + (.485 - .02 * abs(x) ** 4 - (.03 * abs(x) ** 3 if v < .02 else 0)) * v
            tam_cong(k, f, 8, 9, lambda u, v: KEM_ if v < .86 or v > .94 else XANH, "son", .003)


@mau_vat("phich-nuoc", ao=.12)
def _(k):
    NHUA = "#8e2c26"
    P = [(.026, .0625), (.262, .0625)]
    with k.chat("nhua"):
        k.tien(np.array([mau(NHUA) * t for t in (.7, .95, 1, 1, .85)]), [(0, .062), (.004, .066), (.024, .067), (.029, .0665), (.0305, .063)], 36)
        k.tien(np.array([mau(NHUA) * t for t in (.85, 1, 1, 1.05, 1, .95, .9)]), [(.259, .064), (.261, .067), (.272, .067), (.292, .057), (.308, .044), (.316, .041), (.32, .038)], 36)
        # nắp cốc úp, có gờ khía
        k.tien(np.array([mau(KEM) * t for t in (.85, 1, 1, 1, 1.02, 1)]), [(.318, .0385), (.32, .0405), (.334, .0405), (.336, .0385), (.385, .0345), (.39, .031)], 32)
        with k.chi("gan"):
            for i in range(30):
                a = i * TAU / 30
                k.hop(KEM, math.sin(a) * .0405, .327, math.cos(a) * .0405, .003, .013, .002, ry=a, vat=.0006)
        k.tien(np.array([mau(NHUA)] * 3), [(.389, .021), (.393, .02), (.394, .001)], 20)
    f = mat_tron(P)
    with k.chat("son"):  # vỏ sắt tây in hoa, nền loang từ kem sang hồng
        Y = np.linspace(.03, .26, 9)
        k.tien(np.array([tron("#c98a72", "#e6d9bd", min(1, t * 1.6)) for t in np.linspace(0, 1, 9)]), [(y, .0625) for y in Y], 36)
        with k.chi("gan"):
            for y in (.036, .254):
                k.vanh(DONG_THAU, 0, y, 0, .0625, .0012, canh=24, ngang=4)
            for x0 in (0, TAU * .0625 / 2):
                for p in ([(-.03, .062), (-.02, .1), (.0, .128), (.004, .16)], [(.0, .128), (.022, .15), (.028, .19), (.012, .222)], [(-.02, .1), (.012, .09), (.032, .078)]):
                    ve_day(k, f, [(x + x0, y) for x, y in p], .0024, "#55703e", .0005)
                ve_mau_don(k, f, x0 - .012, .142, .031, "#e0a0a0", "#a8323a", a0=.2)
                ve_mau_don(k, f, x0 + .026, .198, .021, "#ecc6bc", "#c25a62", a0=1.1)
                ve_mau_don(k, f, x0 + .03, .08, .018, "#e8d3a0", "#c98a3a", a0=2)
                for x, y, a in ((-.036, .078, 2.2), (-.03, .062, 4), (.004, .222, 2.4), (.05, .15, .4), (-.045, .118, 2.8), (.042, .11, .2), (-.026, .188, 2.0), (-.05, .17, 2.5)):
                    ve_la(k, f, x0 + x, y, a, .021, .01, "#4d7040", .0006, "#8aa860")
                for x, y in ((-.038, .2), (-.046, .092), (.052, .125)):
                    ve_hoa(k, f, x0 + x, y, .008, 5, "#c25a62", "#e8c0b8")
    with k.tai(ry=1.15):  # tay cầm bên hông
        with k.chat("nhua"):
            k.ong(NHUA, noi_suy([(0, .24, .062), (0, .243, .082), (0, .226, .101), (0, .16, .104), (0, .118, .092), (0, .105, .062)], 3), .0075, 9, det=1.5)
        with k.chat("thep"):
            for y in (.24, .105):
                k.hop(INOX, 0, y, .0635, .026, .02, .003, vat=.001)
    with k.tai(ry=1.15 - PI2), k.chat("thep"):  # quai xách
        for s in (-1, 1):
            k.cau(INOX, s * .069, .27, 0, .005, .008, .008, muc=1)
        q = np.linspace(0, math.pi, 19)
        k.ong(INOX, [(math.cos(a) * .071, .27 + .16 * math.sin(a) ** .75, 0) for a in q], .0021, 6)
        with k.chat("nhua"):
            k.ong(NHUA, [(math.cos(a) * .071, .27 + .16 * math.sin(a) ** .75, 0) for a in np.linspace(1.1, math.pi - 1.1, 11)], .006, 8)


P_AM = noi_suy([(0, .036), (.012, .05), (.034, .062), (.056, .06), (.074, .045), (.082, .036)], 3)


def ve_lam(k, f, x, y, s, hat=0):
    """Khóm hoa vẽ men lam."""
    g = np.random.default_rng(hat)
    ve_day(k, f, [(x - s * .5, y - s * .3), (x - s * .15, y - s * .1), (x + s * .1, y + s * .12), (x + s * .5, y + s * .2)], s * .035, LAM)
    ve_hoa(k, f, x, y + s * .05, s * .24, 6, LAM, "#7f98c4", "#e6e3da")
    ve_hoa(k, f, x + s * .38, y + s * .18, s * .14, 5, LAM, "#7f98c4", "#e6e3da")
    for i in range(7):
        a = g.uniform(0, TAU)
        ve_la(k, f, x + s * (-.45 + .14 * i), y - s * .2 + s * .07 * i, a, s * .17, s * .07, LAM, .0005, "#5a78ac")


def am_tra(k, x, y, z, s=1.0, ry=0.0):
    """Ấm sứ men lam, vòi về phía -x. Cao 11 cm."""
    with k.tai(x, y, z, s=s, ry=ry), k.chat("men"):
        n = len(P_AM)
        tien_tho(k, [SU, SU] + [LAM if i in (1, n - 2) else SU for i in range(n)], [(0, .032), (0, .035)] + [tuple(p) for p in P_AM], 32)
        tien_tho(k, [SU, LAM, SU, SU, SU, SU, SU, LAM, SU, SU], [(.081, .036), (.083, .0385), (.0855, .037), (.093, .026), (.097, .01), (.099, .0065), (.102, .0075), (.107, .0085), (.111, .006), (.113, 0)], 28)
        k.ong(SU, noi_suy([(-.05, .036, 0), (-.07, .042, 0), (-.084, .06, 0), (-.094, .08, 0), (-.102, .086, 0)], 3), np.interp(np.linspace(0, 1, 13), [0, .25, .6, 1], [.0165, .013, .0085, .0065]), 11)
        k.tru("#5a5248", -.1025, .0864, 0, .0045, .0045, .002, 8)
        k.ong(SU, noi_suy([(.05, .066, 0), (.075, .076, 0), (.094, .066, 0), (.092, .042, 0), (.072, .026, 0), (.055, .024, 0)], 3), .0052, 8, det=1.35)
        with k.chi("gan"):
            f = mat_tron(P_AM)
            for t in (0, 1):
                ve_lam(k, f, t * math.pi * .062, .042, .056, t)


def chen_tra(k, x, y, z, s=1.0, dia=True):
    """Chén quân có đĩa lót, nước chè xanh vàng."""
    with k.tai(x, y, z, s=s):
        if dia:
            dia_su(k, 0, 0, 0, .037, .009)
        bat_su(k, 0, .003 if dia else 0, 0, .026, .034, nuoc="#a8923a", day_=.78)
        with k.chi("gan"), k.chat("men"):
            ve_lam(k, mat_tron([(.003, .012), (.012, .018), (.024, .0235), (.037, .026)], .026), .002, .02, .022, 3)


@mau_vat("bo-am-chen", ao=.1)
def _(k):
    W, D = .42, .28
    with k.chat("go"):  # khay gỗ thành nghiêng, có tay cầm hai đầu
        k.hop("#6a3f28", 0, .012, 0, W - .02, .012, D - .02, vat=.002)
        for s in (-1, 1):
            k.hop(GU, 0, .026, s * D / 2, W + .012, .042, .012, rx=s * .16, vat=.003)
            k.hop(GU, s * W / 2, .026, 0, .012, .042, D, rz=-s * .16, vat=.003)
            k.ong(GU, noi_suy([(s * (W / 2 + .003), .04, -.045), (s * (W / 2 + .008), .062, -.032), (s * (W / 2 + .009), .067, 0), (s * (W / 2 + .008), .062, .032), (s * (W / 2 + .003), .04, .045)], 2), .006, 8)
            for t in (-1, 1):
                k.hop(GU, s * (W / 2 - .02), .004, t * (D / 2 - .02), .024, .008, .024, vat=.002)
    f = lambda x, y, h=0: (x, .018 + h, -y)
    vien_chi(k, f, W - .05, D - .05, .002)
    am_tra(k, -.035, .018, -.035, 1.0, .45)
    with k.tai(.135, .018, -.075):  # lọ chè có nắp
        P = [(0, .026), (.004, .031), (.03, .038), (.06, .039), (.074, .033), (.08, .024)]
        with k.chat("men"):
            tien_tho(k, [SU, LAM, SU, SU, LAM, SU], P, 28)
            tien_tho(k, [LAM, SU, SU, SU, LAM, SU], [(.076, .0265), (.09, .0275), (.096, .024), (.099, .006), (.104, .0075), (.108, 0)], 24)
            with k.chi("gan"):
                ve_lam(k, mat_tron(P), .01, .044, .05, 5)
    chen_tra(k, -.155, .018, .065, 1.35, False)  # chén tống
    for x, z in ((-.08, .083), (.005, .072), (.088, .085), (.16, .03), (.075, .0)):
        chen_tra(k, x, .018, z)
    with k.tai(-.165, .018, -.05, ry=.4), k.chat("go-tron"):  # thìa xúc chè bằng tre
        k.ong(TRE_SANG, [(0, .004, -.05), (0, .004, .03), (0, .006, .055)], [.003, .004, .009], 7, det=.4)


# ===== TI VI, ĐÀI, MÁY KHÂU =====
def man_hinh(k, x, y, z, w, h, phong=.02, c="#3b4440"):
    """Màn hình đèn hình phồng bốn cạnh cong; trả về đường mép (28 điểm)."""
    m = 14
    S = np.linspace(-1, 1, m + 1)
    g = lambda a, b: (x + a * w / 2 * (1 - .06 * b * b), y + b * h / 2 * (1 - .06 * a * a), z + phong * (1 - .5 * a * a - .5 * b * b))
    k.them([g(a, b) for b in S for a in S], [[j * (m + 1) + i, j * (m + 1) + i + 1, (j + 1) * (m + 1) + i + 1, (j + 1) * (m + 1) + i] for j in range(m) for i in range(m)],
           np.array([mau(c) * (1 + .5 * max(0, .5 * (b - a))) for b in S for a in S]))
    q = np.linspace(-1, 1, 8)
    return [g(a, -1) for a in q] + [g(1, b) for b in q[1:]] + [g(a, 1) for a in q[-2::-1]] + [g(-1, b) for b in q[-2:0:-1]]


@mau_vat("ti-vi-cu", ao=.25)
def _(k):
    W, H, D, y0 = .56, .4, .3, .2
    yt, x0 = y0 + H / 2, -.075
    with k.chat("go"):  # vỏ gỗ dán đánh véc ni, mặt trước thụt vào
        for s in (-1, 1):
            k.hop(GO, 0, yt + s * (H / 2 - .008), 0, W, .016, D, vat=.005).hop(GO, s * (W / 2 - .008), yt, 0, .016, H - .02, D, vat=.004)
    with k.chat("nhua"):
        k.hop("#2c2b2a", 0, yt, -.01, W - .026, H - .026, D - .04, vat=.002)
        with k.tai(0, yt, -D / 2 + .012, rx=-PI2):  # bầu đuôi đèn hình
            k.tien("#33312f", [(0, .235, .165), (.05, .2, .14), (.085, .12, .1), (.11, .07, .07)], 4 * 6)
        with k.chi("gan"):
            for i in range(9):
                for s in (-1, 1):
                    k.hop("#111111", s * .2, yt - .11 + i * .02, -D / 2 + .0085, .08, .006, .003, vat=.0005)
    zf = D / 2 - .03
    w, h = .37, .3
    with k.chat("kinh"):
        mep = man_hinh(k, x0, yt, zf + .004, w, h, .022)
    # viền nhựa kem dốc vào màn hình
    q = np.linspace(-1, 1, 8)
    ow, oh = w / 2 + .021, h / 2 + .029
    n_ = [(a, -1) for a in q] + [(1, b) for b in q[1:]] + [(a, 1) for a in q[-2::-1]] + [(-1, b) for b in q[-2:0:-1]]
    vong_dem(k, [(a, b, c - .001) for a, b, c in mep], [(x0 + a * ow * .97, yt + b * oh * .97, zf + .018) for a, b in n_], "#b9b09a")
    vong_dem(k, [(x0 + a * ow * .97, yt + b * oh * .97, zf + .018) for a, b in n_], [(x0 + a * ow, yt + b * oh, zf + .002) for a, b in n_], "#d2c9b2")
    xp = W / 2 - .073
    with k.chat("thep"):  # bảng nút bên phải
        k.hop("#a8a69c", xp, yt, zf + .002, .098, H - .044, .012, vat=.003)
    num(k, xp, yt + .13, zf + .008, .029, "#3a3734", khia=12, day=.02, vach=KEM)
    num(k, xp, yt + .058, zf + .008, .023, "#3a3734", khia=12, day=.018, vach=KEM)
    with k.chat("son"), k.chi("gan"):
        for yy, r, m in ((yt + .13, .036, 13), (yt + .058, .029, 9)):
            for i in range(m):
                a = i * TAU / m
                k.hop("#2a2826", xp + math.sin(a) * r, yy + math.cos(a) * r, zf + .0085, .0016, .005, .001, rz=-a, vat=.0002)
    for i in range(3):
        num(k, xp - .028 + i * .028, yt + .006, zf + .008, .0085, "#c9c2b0", day=.012)
    with k.chat("nhua"):
        k.hop("#24211f", xp, yt - .087, zf + .007, .082, .135, .006, vat=.002)
        with k.chi("gan"):
            for i in range(13):
                k.hop("#8f8a7c", xp, yt - .147 + i * .01, zf + .011, .076, .0035, .004, vat=.0008)
    with k.chat("go-tron"):  # bốn chân gỗ choãi, đầu bịt đồng
        for s in (-1, 1):
            for t in (-1, 1):
                a, b = np.array([s * .2, y0, t * .09]), np.array([s * .25, .0, t * .135])
                k.ong(GO_SAM, [a, a + (b - a) * .82], [.018, .012], 10)
                with k.chat("dong"):
                    k.ong(DONG_THAU, [a + (b - a) * .8, b], [.0128, .0105], 10)
        k.hop(GO_SAM, 0, y0 - .007, 0, .46, .016, .22, vat=.003)
    yn = y0 + H
    # khăn móc trắng phủ nóc, rủ xuống mặt trước
    mau_ren = lambda u, v: mau("#e4dfd0") * (.78 if (int(u * 24) + int(v * 20)) % 3 == 0 else 1)
    tam_cong(k, lambda u, v: ((u - .5) * .32, yn + (.0045 if v > .22 else .0045 - (.22 - v) * .36 - .012 * abs(math.sin(u * 5 * math.pi)) * (v < .05)), D / 2 + .004 if v < .22 else D / 2 + .004 - (v - .22) * .3), 30, 18, mau_ren, "vai", .002, .3)
    with k.chat("nhua"):  # ăng ten râu
        k.tien("#2f2d2b", [(yn + .004, .055, .042), (yn + .012, .054, .041), (yn + .03, .03, .024), (yn + .042, .022, .016)], 20)
    with k.chat("thep"):
        for s in (-1, 1):
            p, d = np.array([s * .012, yn + .04, 0]), np.array([s * .42, 1, -.08 * s])
            d = d / np.linalg.norm(d)
            k.cau("#c4c6c2", *p, .009, muc=1)
            for i, (a, b, r) in enumerate(((0, .17, .0032), (.165, .32, .0024), (.315, .46, .0017))):
                k.ong("#c4c6c2", [p + d * a, p + d * b], r, 6)
            k.cau("#c4c6c2", *(p + d * .462), .0042, muc=1)


def loa(k, x, y, z, r, c="#1f2022", vien="#b4b6b4"):
    """Mặt loa tròn: viền kim loại, màng loa lõm, lưới vòng đồng tâm."""
    with k.tai(x, y, z, rx=PI2):
        with k.chat("thep"):
            tien_tho(k, vien, [(0, r), (.008, r), (.01, r * .96), (.007, r * .88), (.0, r * .87)], 36)
        with k.chat("nhua"):
            tien_tho(k, [c, "#34363a", c, "#3a3c40", "#4a4c50"], [(.0015, r * .88), (.003, r * .78), (-.012, r * .34), (-.006, r * .26), (-.001, 0)], 32)
        with k.chat("thep"), k.chi("gan"):
            for i in range(5):
                k.vanh("#5a5d60", 0, .007, 0, r * (.2 + .15 * i), .0009, canh=20, ngang=4)
            for i in range(12):
                a = i * TAU / 12
                k.ong("#5a5d60", [(math.sin(a) * r * .06, .0068, math.cos(a) * r * .06), (math.sin(a) * r * .9, .0068, math.cos(a) * r * .9)], .0009, 3)
        with k.chat("thep"):
            k.tien("#6a6d70", [(.006, r * .1), (.0085, r * .08)], 12)


@mau_vat("dai-cat-xet", ao=.12)
def _(k):
    W, H, D, BAC, DEN_ = .5, .25, .115, "#a9aba8", "#26272a"
    zf = D / 2
    with k.chat("nhua"):
        k.hop(DEN_, 0, H / 2 + .006, -.008, W, H, D - .016, vat=.012)
        for s in (-1, 1):
            k.hop("#17181a", s * .19, .004, 0, .05, .008, .07, vat=.002)
    with k.chat("thep"):
        k.hop(BAC, 0, H / 2 + .006, zf - .01, W - .012, H - .012, .014, vat=.006)
    z1 = zf - .003
    for s in (-1, 1):
        loa(k, s * .165, .098, z1, .078)
    with k.chat("nhua"):  # dải dò sóng trên cùng
        k.hop("#1c1d20", 0, .216, z1, W - .05, .052, .006, vat=.002)
    with k.chat("son"), k.chi("gan"):
        k.hop("#d9cfae", -.045, .218, z1 + .0032, .27, .03, .001, vat=.0003)
        for i in range(27):
            for t in (0, 1):
                k.hop("#2a2826", -.171 + i * .0097, .225 - t * .014, z1 + .0039, .001, .007 if i % 5 == 0 else .004, .0006, vat=.0001)
        k.hop("#b3261e", .012, .218, z1 + .0045, .002, .03, .001, vat=.0003)
    num(k, .127, .217, z1 + .003, .0175, "#8f9294", "thep", 14, .014, DEN_)
    num(k, .17, .217, z1 + .003, .0175, "#8f9294", "thep", 14, .014, DEN_)
    with k.chat("nhua"):  # cửa băng giữa, hé thấy cuộn băng
        k.hop("#1c1d20", 0, .105, z1, .148, .104, .012, vat=.004)
        k.hop("#d2c8ae", 0, .11, z1 + .0065, .104, .064, .002, vat=.001)
        k.hop("#a84a34", 0, .128, z1 + .0078, .094, .014, .001, vat=.0003)
        k.hop("#1a1a1c", 0, .105, z1 + .0078, .056, .018, .001, vat=.0003)
    for s in (-1, 1):
        with k.tai(s * .021, .105, z1 + .008, rx=PI2), k.chat("son"):
            k.tien(KEM, [(0, .0075), (.0012, .007)], 12, nep=.12, so_nep=6)
    with k.chat("kinh-trong"):
        k.hop("#8a9496", 0, .107, z1 + .0118, .118, .076, .002, vat=.0008)
    with k.chat("thep"), k.chi("gan"):
        k.hop("#c9cbc8", 0, .063, z1 + .007, .12, .005, .004, vat=.001)
        for i in range(3):  # đèn báo và lỗ cắm dưới cửa băng
            k.tru("#4a4c50", -.03 + i * .03, .033, z1 + .001, .004, .004, .008, 8)
    with k.chat("nhua"):
        for i in range(6):  # phím bấm băng trên nóc
            k.hop("#b3261e" if i == 0 else "#c4c6c2", -.075 + i * .03, H + .013, .022, .026, .016, .03, vat=.003)
        k.hop("#1c1d20", 0, H + .0055, .022, .2, .005, .042, vat=.001)
    with k.chat("thep"):  # quai xách và ăng ten
        for s in (-1, 1):
            k.ong("#b4b6b4", [(s * (W / 2 + .004), H * .86, -.012), (s * (W / 2 + .004), H + .06, -.016), (s * (W / 2 - .02), H + .078, -.017)], .0065, 8, det=.7)
            k.tru("#8f9294", s * (W / 2), H * .86, -.012, .012, .012, .012, 12)
        k.ong(DEN_, [(-W / 2 + .025, H + .078, -.017), (W / 2 - .025, H + .078, -.017)], .011, 12)
        p, d = np.array([W / 2 - .05, H + .01, -.045]), np.array([.35, 1, -.12])
        d /= np.linalg.norm(d)
        k.cau("#c4c6c2", *p, .008, muc=1)
        for a, b, r in ((0, .12, .003), (.118, .22, .0022), (.218, .31, .0015)):
            k.ong("#c4c6c2", [p + d * a, p + d * b], r, 6)
        k.cau("#c4c6c2", *(p + d * .312), .0036, muc=1)


def chan_gang(k, x):
    """Khung chân gang của máy khâu, nằm trong mặt phẳng yz, uốn hoa văn."""
    with k.tai(x, 0, 0), k.chat("son"):
        for s in (-1, 1):
            k.ong(GANG, noi_suy([(0, .735, s * .165), (0, .66, s * .15), (0, .54, s * .085), (0, .42, s * .055), (0, .28, s * .085), (0, .14, s * .165), (0, .045, s * .2)], 3), .0125, 8, det=1.5)
            k.ong(GANG, noi_suy([(0, .6, s * .115), (0, .66, s * .07), (0, .7, s * .03), (0, .665, s * .012), (0, .64, s * .035), (0, .655, s * .05)], 3), .0055, 6)
            k.ong(GANG, noi_suy([(0, .2, s * .12), (0, .13, s * .085), (0, .1, s * .035), (0, .145, s * .014), (0, .17, s * .04), (0, .15, s * .055)], 3), .0055, 6)
            k.ong(GANG, noi_suy([(0, .5, s * .07), (0, .54, s * .03), (0, .6, s * .0), (0, .56, -s * .02)], 3), .005, 6)
            with k.tai(0, .02, s * .2, rz=PI2):
                k.tru("#3a3c40", 0, 0, 0, .02, .02, .016, 14)
            k.hop(GANG, 0, .042, s * .2, .026, .02, .03, vat=.004)
        k.hop(GANG, 0, .742, 0, .03, .016, .38, vat=.003)
        k.ong(GANG, [(0, .2, -.13), (0, .2, .13)], .008, 7)
        k.ong(GANG, [(0, .42, -.055), (0, .42, .055)], .01, 7)
        k.vanh(GANG, 0, .32, 0, .042, .0055, rz=PI2, canh=16, ngang=5)


@mau_vat("may-khau", ao=.35)
def _(k):
    H = .765
    with k.chat("go"):  # mặt bàn, diềm, ngăn kéo hai bên
        k.hop(GO_SANG, 0, H, 0, 1.02, .026, .44, vat=.006)
        for s in (-1, 1):
            k.hop(GO, s * .425, H - .092, 0, .15, .155, .38, vat=.005)
            for t in (0, 1):
                k.hop(GO_SANG, s * .425, H - .055 - t * .072, .192, .132, .064, .012, vat=.004)
            k.hop(GO, 0, H - .032, s * .19, .72, .04, .016, vat=.003)
    with k.chat("dong"):
        for s in (-1, 1):
            for t in (0, 1):
                k.cau(DONG_THAU, s * .425, H - .055 - t * .072, .205, .009, muc=1)
                k.vanh(DONG_THAU, s * .425, H - .063 - t * .072, .208, .011, .002, rx=PI2 - .2, canh=10, ngang=4)
    for s in (-1, 1):
        chan_gang(k, s * .305)
    with k.chat("son"):  # giằng chữ X sau lưng, bàn đạp mắt lưới
        for s in (-1, 1):
            k.ong(GANG, noi_suy([(s * .3, .62, -.13), (s * .15, .5, -.115), (0, .4, -.11), (-s * .15, .3, -.12), (-s * .3, .2, -.14)], 2), .008, 7)
        k.vanh(GANG, 0, .4, -.11, .05, .007, rx=PI2, canh=18, ngang=5)
        k.ong(GANG, [(-.305, .1, -.0), (.305, .1, 0)], .009, 8)
        with k.tai(-.03, .115, .01, rx=.16):
            for s in (-1, 1):
                k.hop(GANG, s * .17, 0, 0, .016, .014, .25, vat=.003).hop(GANG, 0, 0, s * .118, .34, .014, .016, vat=.003)
            for i in range(9):
                k.hop(GANG, -.136 + i * .034, 0, 0, .009, .008, .23, vat=.001)
            for i in range(5):
                k.hop(GANG, 0, .001, -.08 + i * .04, .33, .008, .009, vat=.001)
        xb, yb, R = .255, .34, .155  # bánh đà
        k.vanh(GANG, xb, yb, .0, R, .011, rz=PI2, canh=24, ngang=7)
        for i in range(5):
            a = i * TAU / 5
            k.ong(GANG, noi_suy([(xb, yb + .02 * math.cos(a), .02 * math.sin(a)), (xb, yb + .08 * math.cos(a + .25), .08 * math.sin(a + .25)), (xb, yb + R * math.cos(a), R * math.sin(a))], 2), [.009, .008, .007, .006, .007], 6)
        with k.tai(xb, yb, 0, rz=PI2):
            k.tru("#4a4c50", 0, .0, 0, .024, .024, .05, 14)
        k.ong("#4a4c50", [(xb, yb, 0), (.305, yb, 0)], .009, 8)
        k.ong("#4a4c50", [(xb - .022, yb - .05, .03), (.12, .125, .05)], .006, 7)
    y0, xv, yv, rv = H + .013, .205, H + .205, .066
    with k.chat("go-tron"):  # dây cu roa da
        for s in (-1, 1):
            k.ong("#6a4a30", [(xb, yb, s * .165), (xb - .01, H, s * .095), (xv + .012, yv, s * (rv + .008))], .0032, 5)
        k.ong("#6a4a30", [(xv + .012, yv + (rv + .008) * math.sin(a), (rv + .008) * math.cos(a)) for a in np.linspace(0, math.pi, 13)], .0032, 5)
    with k.chat("men"):  # đầu máy sơn đen bóng
        k.hop("#1d1d20", .015, y0 + .012, 0, .4, .026, .17, vat=.006)
        with k.tai(0, y0, 0, ry=PI2):
            V, F = loft([(0, .02, .115, .05, .055, .055), (0, .06, .118, .04, .042, .042), (0, .13, .12, .036, .038, .038), (0, .185, .098, .036, .036, .036), (0, .2, .04, .031, .026, .03), (0, .2, -.06, .028, .024, .026), (0, .2, -.14, .032, .03, .034), (0, .2, -.165, .032, .03, .034)], 24, 3, 3.2)
            k.them(V, F, "#1d1d20")
        k.hop("#1d1d20", -.152, y0 + .165, 0, .05, .115, .06, vat=.012)
    with k.chat("thep"):
        with k.tai(xv, yv, 0, rz=PI2):  # vô lăng tay quay
            k.tien("#b4b6b4", [(-.03, .014), (.03, .014)], 14)
            k.tien("#8f9294", [(-.026, .026), (-.02, .03), (-.012, .026)], 20)
        k.vanh("#c4c6c4", xv, yv, 0, rv, .009, rz=PI2, canh=24, ngang=8)
        for i in range(3):
            a = i * TAU / 3
            k.ong("#a4a6a4", [(xv, yv + .02 * math.cos(a), .02 * math.sin(a)), (xv, yv + rv * math.cos(a), rv * math.sin(a))], .007, 7)
        x = -.152
        k.hop("#c9cbc8", x - .0255, y0 + .165, 0, .004, .1, .05, vat=.0015)
        k.ong("#c9cbc8", [(x, y0 + .22, 0), (x, y0 + .245, 0)], .006, 8)
        k.ong("#c9cbc8", [(x, y0 + .11, .0), (x, y0 + .06, .0)], .005, 8)
        k.ong("#c9cbc8", [(x, y0 + .06, .0), (x, y0 + .028, .0)], .0014, 5)
        k.ong("#c9cbc8", [(x, y0 + .245, -.015), (x, y0 + .05, -.015)], .004, 7)
        k.hop("#c9cbc8", x, y0 + .032, -.004, .02, .004, .034, vat=.001)
        k.hop("#c9cbc8", x, y0 + .026, 0, .09, .003, .13, vat=.001)
        num(k, x, y0 + .175, .03, .012, "#c9cbc8", "thep", 10, .02)
        k.ong("#c9cbc8", [(.05, y0 + .222, 0), (.05, y0 + .285, 0)], .0022, 5)
    with k.chat("vai", co=.2):
        k.tien(np.array([mau(c) for c in (GO_SANG, GO_SANG, "#2f6a96", "#2f6a96", GO_SANG, GO_SANG)]), [(y0 + .228, .015), (y0 + .232, .015), (y0 + .233, .0135), (y0 + .263, .0135), (y0 + .264, .015), (y0 + .268, .015)], 14, tam=(.05, 0))
    with k.chat("son"), k.chi("gan"):  # sợi chỉ, hoa văn nhũ vàng
        k.ong("#2f6a96", [(.05, y0 + .25, .0135), (-.06, y0 + .235, .02), (-.152, y0 + .232, .026), (-.152, y0 + .175, .045), (-.152, y0 + .06, .008)], .0007, 3)
        f = mat_phang(.0325, 0, y0 + .2)
        for s in (-1, 1):
            ve_day(k, f, [(-.03, 0), (-.03 + s * .02, .009), (-.03 + s * .045, -.004), (-.03 + s * .07, .008), (-.03 + s * .085, -.002)], .0035, VANG, 0)
            for a in (.03, .055):
                ve_la(k, f, -.03 + s * a, 0, PI2 + s * .6, .013, .006, VANG, 0)
        ve_hoa(k, f, -.03, 0, .013, 6, VANG, "#a87a24", SON_DO, 0)
        f = mat_phang(.04, .118, y0 + .1)
        ve_hoa(k, f, 0, 0, .02, 8, VANG, "#a87a24", SON_DO, 0)
        for s in (-1, 1):
            ve_day(k, f, [(0, s * .022), (.012, s * .034), (-.006, s * .044), (.006, s * .056)], .003, VANG, 0)
            k.hop(VANG, .015, y0 + .0254, s * .076, .37, .0008, .003, vat=.0002).hop(VANG, .015 + s * .184, y0 + .0254, 0, .003, .0008, .152, vat=.0002)
    # mảnh vải hoa đang may
    vai = lambda u, v: mau("#c9b8a0") if (int(u * 17) * 3 + int(v * 21) * 5) % 7 else mau("#a8484a")
    tam_cong(k, lambda u, v: (-.26 + u * .2, y0 + (.03 if v > .45 else .003 + .027 * max(0, (v - .3) / .15) + .003 * math.sin(u * 9 + v * 5)) - (0 if v > .08 else (.08 - v) * 1.4), .245 - max(0, v - .08) * .36 if v > .08 else .245), 18, 22, vai, "vai", .002, .3)


# ===== ĐỒ GỖ KHẢM TRAI =====
def chan_quy(k, x, z, h, sx, sz, r=.034, c=GU):
    """Chân quỳ: vai phình ra, cổ thắt, mũi hất ra ngoài; sx, sz là hướng chìa."""
    V, F = loft([(x + sx * o, y * h, z + sz * o, q * r, q * r, q * r) for y, o, q in ((1, 0, 1), (.78, .012, 1.12), (.42, .004, .8), (.16, .006, .72), (.05, .016, .95), (0, .018, .92))], 12, 2, 5)
    with k.chat("go", huong="y"):
        k.them(V, F, c)


def diem_go(k, w, h, y, z, c=GU, day=.018):
    """Diềm dạ cá dưới mặt bàn, chân tủ: mép trên thẳng, mép dưới lượn mây, sâu nhất h."""
    U = np.linspace(-1, 1, 27)
    d = .42 + .58 * abs(U) ** 7 + .42 * np.exp(-(U / .13) ** 2) + .12 * np.cos(U * 3 * math.pi) * (abs(U) < .85)
    mieng(k, [(-w / 2, y), *[(u * w / 2, y - h * min(1, q)) for u, q in zip(U, d)], (w / 2, y)], z - day / 2, day, c, "go")


def o_kham(k, x, y, z, w, h, hat, vien=.03, noi=.012, chim=True, c=GU, c_nen="#3a2018", o_hoa=5):
    """Ô ván khảm trai có khung nổi: ván ở z, khung nhô thêm noi."""
    with k.chat("go"):
        k.hop(c_nen, x, y, z - .006, w - vien, h - vien, .012, vat=.001)
        for s in (-1, 1):
            k.hop(c, x, y + s * (h - vien) / 2, z + noi / 2 - .006, w, vien, noi + .012, vat=.004)
            k.hop(c, x + s * (w - vien) / 2, y, z + noi / 2 - .006, vien, h - vien * 2, noi + .012, vat=.004)
    f = mat_phang(z, x, y)
    vien_chi(k, f, w - vien * 2 - .012, h - vien * 2 - .012, .003)
    kham_canh(k, f, w - vien * 2 - .03, h - vien * 2 - .03, hat, chim, o_hoa)


def ngan_keo(k, x, y, z, w, h, c=GU):
    """Mặt ngăn kéo khảm cành hoa, núm đồng."""
    with k.chat("go"):
        k.hop(c, x, y, z, w, h, .02, vat=.004)
    f = mat_phang(z + .01, x, y)
    vien_chi(k, f, w - .03, h - .024, .0022)
    with k.chat("ngoc"), k.chi("gan"):
        for s in (-1, 1):
            ve_day(k, f, [(s * w * .08, 0), (s * w * .18, h * .14), (s * w * .28, -h * .08), (s * w * .4, h * .1)], .004, xa_cu())
            ve_hoa(k, f, s * w * .26, .002, h * .2, 5, xa_cu(), xa_cu(), "#c9a860")
            for t in (.15, .36):
                ve_la(k, f, s * w * t, 0, PI2 + s * (.7 - t), h * .2, h * .09, "#9fb8a0", .0006)
    with k.chat("dong"):
        k.cau(DONG_THAU, x, y, z + .02, .009, .009, .008, muc=2)
        with k.tai(x, y, z + .01, rx=PI2):
            k.tien(DONG_THAU, [(0, .013), (.003, .011), (.008, .005)], 12)


def goc_vom(k, x, y, z, a, s, c=GU):
    """Miếng chạm lượn ở góc trên ô kính; s = 1 góc phải, -1 góc trái."""
    mieng(k, [(x, y), (x - s * a, y), *[(x - s * a * q, y - a * p) for q, p in ((.82, .14), (.62, .16), (.5, .3), (.34, .36), (.24, .52), (.12, .6), (.1, .85))], (x, y - a)], z - .005, .01, c, "go")


@mau_vat("tu-che", ao=.35)
def _(k):
    W, D, y0, y1 = 1.66, .42, .2, .98
    zf = D / 2
    with k.chat("go"):  # hai tầng phào mặt tủ, khung thân, hậu
        k.hop(GU, 0, y1 + .038, 0, W + .1, .026, D + .08, vat=.008).hop(GU, 0, y1 + .014, 0, W + .05, .026, D + .045, vat=.01)
        k.hop(GU, 0, y0 + .012, 0, W + .05, .034, D + .045, vat=.01)
        k.hop("#3a2018", 0, (y0 + y1) / 2, -zf + .01, W - .02, y1 - y0, .014, vat=.002)
        for s in (-1, 1):
            k.hop("#3a2018", s * (W / 2 - .02), (y0 + y1) / 2, 0, .016, y1 - y0, D - .05, vat=.002)
            for t in (-1, 1):
                k.hop(GU, s * (W / 2 - .02), (y0 + y1) / 2, t * (zf - .02), .044, y1 - y0, .044, vat=.007)
            k.hop(GU, s * (W / 2 - .014), .82, 0, .024, .03, D - .08, vat=.004)
            k.hop(GU, s * .415, (y0 + .82) / 2, 0, .03, .82 - y0, D - .03, vat=.005)
        k.hop(GU, 0, .826, zf - .02, W - .04, .026, .038, vat=.005)
        k.hop(GU, 0, .826, -.02, W - .06, .012, D - .07, vat=.002)
        k.hop("#5a3424", 0, .53, -.01, .8, .016, D - .07, vat=.003)
        k.hop("#5a3424", 0, y0 + .035, -.01, .8, .012, D - .07, vat=.002)
    for x, w in ((-.6, .41), (-.19, .37), (.19, .37), (.6, .41)):
        ngan_keo(k, x, .907, zf - .012, w - .014, .118)
    for s in (-1, 1):
        o_kham(k, s * .612, .522, zf - .012, .36, .57, 2 if s < 0 else 3, .034)
        for t in (-1, 1):  # chân quỳ
            chan_quy(k, s * (W / 2 - .03), t * (zf - .02), y0, s, t, .04)
        with k.chat("go"):  # cánh kính
            for t in (-1, 1):
                k.hop(GU, s * .2 + t * .182, .522, zf - .008, .03, .57, .022, vat=.005)
                k.hop(GU, s * .2, .522 + t * .27, zf - .008, .34, .032, .022, vat=.005)
        for t in (-1, 1):
            goc_vom(k, s * .2 + t * .167, .776, zf - .006, .075, t)
        with k.chat("kinh-trong"):
            k.hop("#c4d2d2", s * .2, .522, zf - .01, .336, .51, .003, vat=.0005)
        with k.chat("dong"):
            k.cau(DONG_THAU, s * .018, .54, zf + .012, .008, muc=2)
        with k.tai(s * (W / 2 - .008), 0, 0, ry=s * PI2):
            diem_go(k, D - .06, .1, y0 + .004, -.02)
    diem_go(k, W - .08, .13, y0 + .004, zf - .02)
    f = mat_phang(zf - .0105, 0, y0 - .045)
    with k.chat("ngoc"), k.chi("gan"):
        for s in (-1, 1):
            ve_day(k, f, [(s * .06, 0), (s * .2, .016), (s * .36, 0), (s * .52, .018), (s * .68, .006)], .006, xa_cu())
            for i in range(6):
                ve_la(k, f, s * (.12 + .1 * i), .008, PI2 + s * (.9 if i % 2 else 2.2), .024, .011, xa_cu())
        ve_hoa(k, f, 0, -.012, .03, 8, xa_cu(), xa_cu(), "#c9a860")
    # đồ sứ bày trong tủ
    am_tra(k, -.19, .539, -.02, 1.05, .3)
    for x, z in ((-.33, .07), (-.24, .11), (-.13, .11)):
        chen_tra(k, x, .539, z, 1, False)
    for x, y, r in ((.1, .539, .1), (.31, .539, .1)):
        with k.tai(x, y + r * .98, -.12, rx=PI2 - .16):
            dia_su(k, 0, 0, 0, r, .018)
            with k.chi("gan"), k.chat("men"):
                g = lambda a, b, h=0: (a, .0068 + h, -b)
                ve_mau_don(k, g, 0, 0, r * .4, LAM, "#7f98c4", LAM, "#5a78ac")
    for x, h, r in ((.205, .16, .05), (-.3, .21, .062), (.3, .19, .058)):  # lọ hoa
        y = .539 if x == .205 else y0 + .042
        P = noi_suy([(0, r * .55), (h * .06, r * .58), (h * .35, r * .95), (h * .55, r), (h * .78, r * .5), (h * .88, r * .4), (h, r * .62)], 2)
        with k.tai(x, y, 0), k.chat("men"):
            tien_tho(k, [LAM if i in (1, 9, 12) else SU for i in range(len(P))], [tuple(p) for p in P], 20)
            tien_tho(k, [SU, "#6a6c70"], [(h, r * .62), (h * .9, r * .34)], 20)
            with k.chi("gan"):
                ve_lam(k, mat_tron(P), 0, h * .46, r * 1.5, int(h * 100))
    for i in range(5):
        bat_su(k, 0, y0 + .042 + i * .022, .02, .062, .05)


def con_tien(k, x, z, y0, y1, r, c=GU):
    """Con tiện: trụ gỗ tiện nhiều ngấn."""
    P = [(0, .8), (.04, 1), (.08, 1), (.1, .55), (.14, .5), (.2, .85), (.34, .95), (.46, .6), (.49, .85), (.51, .85), (.54, .6), (.66, .95), (.8, .85), (.86, .5), (.9, .55), (.92, 1), (.96, 1), (1, .8)]
    with k.chat("go", huong="y"):
        k.tien(c, [(y0 + (y1 - y0) * t, r * q) for t, q in P], 14, tam=(x, z))


def ghe_go(k, w, d=.5, n=1, hat=0):
    """Ghế trường kỷ: chân quỳ, tay vịn con tiện, lưng khảm n ô, đỉnh lưng cuốn thư."""
    ys, zs = .42, -d / 2 + .025
    with k.chat("go"):
        k.hop(GU, 0, ys, 0, w, .032, d, vat=.008)
        k.hop("#5a3424", 0, ys + .0165, .012, w - .1, .002, d - .1, vat=.0006)
        k.hop(GU, 0, ys - .03, 0, w - .04, .034, d - .04, vat=.006)
        for s in (-1, 1):
            k.hop(GU, s * (w / 2 - .024), .67, zs, .042, .5, .04, vat=.007)
            k.hop(GU, s * (w / 2 - .024), .665, .01, .05, .028, d - .03, vat=.009)
            k.hop(GU, s * (w / 2 - .024), .545, d / 2 - .035, .04, .23, .04, vat=.007)
        k.hop(GU, 0, .885, zs, w - .02, .034, .04, vat=.007)
    for s in (-1, 1):
        for t in (-1, 1):
            chan_quy(k, s * (w / 2 - .045), t * (d / 2 - .045), ys - .04, s, t, .034)
        for i in range(3):
            con_tien(k, s * (w / 2 - .024), -.13 + i * .11, ys + .015, .655, .013)
        with k.tai(s * (w / 2 - .035), 0, 0, ry=s * PI2):
            diem_go(k, d - .1, .075, ys - .042, 0)
        diem_go(k, w - .1, .085, ys - .042, s * (d / 2 - .035))
    wo = (w - .09) / n
    for i in range(n):
        o_kham(k, (i - (n - 1) / 2) * wo, .655, zs + .004, wo - .004, .43, hat + i, .028, .009, c_nen="#3a2018")
    # đỉnh lưng: hai đầu cuộn mây, giữa vồng lên
    U = np.linspace(1, -1, 45)
    b = min(.3, .36 / w)
    P = [(u * (w / 2 - .01), .9 + .03 + .085 * math.exp(-(u / b) ** 4) + .018 * math.cos(u * 6 * math.pi) * (abs(u) > b) + .02 * math.exp(-((abs(u) - .93) / .06) ** 2)) for u in U]
    mieng(k, [(-w / 2 + .01, .9), (w / 2 - .01, .9), *P], zs - .012, .024, GU, "go")
    f = mat_phang(zs + .012, 0, .95)
    with k.chat("ngoc"), k.chi("gan"):
        ve_hoa(k, f, 0, .008, .034, 8, xa_cu(), xa_cu(), "#c9a860")
        for s in (-1, 1):
            q = min(w / 2 - .06, .5)
            ve_day(k, f, [(s * .04, .0), (s * q * .4, -.012), (s * q * .65, -.03), (s * q, -.03)], .006, xa_cu())
            for i in range(3):
                ve_la(k, f, s * q * (.3 + .2 * i), -.012 - .008 * i, PI2 + s * (1.1 if i % 2 else 2.1), .022, .01, xa_cu())


@mau_vat("truong-ky", ao=.4)
def _(k):
    with k.tai(0, 0, -.62):
        ghe_go(k, 1.75, .52, 3, 0)
    for s in (-1, 1):
        with k.tai(s * 1.08, 0, .2, ry=-s * PI2):
            ghe_go(k, .6, .5, 1, 4 if s < 0 else 7)
    with k.tai(0, 0, .2):  # bàn thấp mặt khảm viền
        W, D, H = 1.1, .56, .56
        with k.chat("go"):
            k.hop(GU, 0, H - .014, 0, W, .028, D, vat=.009).hop(GU, 0, H - .045, 0, W - .06, .036, D - .06, vat=.007)
            k.hop("#5a3424", 0, H + .0005, 0, W - .1, .002, D - .1, vat=.0006)
            k.hop(GU, 0, .16, 0, W - .16, .018, D - .14, vat=.004)
        for s in (-1, 1):
            for t in (-1, 1):
                chan_quy(k, s * (W / 2 - .06), t * (D / 2 - .06), H - .06, s, t, .034)
            diem_go(k, W - .12, .1, H - .06, s * (D / 2 - .045))
            with k.tai(s * (W / 2 - .045), 0, 0, ry=s * PI2):
                diem_go(k, D - .12, .09, H - .06, 0)
        f = lambda x, y, h=0: (x, H + .0015 + h, -y)
        vien_chi(k, f, W - .13, D - .13, .004)
        with k.chat("ngoc"), k.chi("gan"):
            for s in (-1, 1):
                for t in (-1, 1):
                    ve_hoa(k, f, s * .43, t * .165, .026, 6, xa_cu(), xa_cu(), "#c9a860")
                    ve_la(k, f, s * .39, t * .165, PI2 + s * PI2, .04, .014, xa_cu())
        am_tra(k, -.08, H + .001, -.04, 1, .4)
        for x, z in ((.08, .06), (.17, -.03), (-.16, .1), (-.02, .11)):
            chen_tra(k, x, H + .001, z)


@mau_vat("tu-tho", ao=.35)
def _(k):
    """Tủ thờ kiểu Gò Công: mặt chính giữa nhô ra, trụ tiện chia ô, ô nào cũng khảm xà cừ."""
    W, D, H, y0 = 1.56, .56, 1.26, .17
    zf = D / 2 - .05
    with k.chat("go"):
        k.hop(GU, 0, H - .015, 0, W + .12, .03, D + .08, vat=.009).hop(GU, 0, H - .045, 0, W + .06, .034, D + .03, vat=.012)
        k.hop(GU, 0, H - .075, 0, W + .01, .03, D - .02, vat=.006)
        for y in (y0 + .016, y0 + .05):
            k.hop(GU, 0, y, 0, W + (.07 if y < .2 else .03), .034, D + (.04 if y < .2 else 0), vat=.01)
        k.hop("#3a2018", 0, (y0 + H) / 2, -.03, W - .03, H - y0 - .06, D - .08, vat=.004)
        for s in (-1, 1):  # hông tủ: khung chia hai ô
            for t in (-1, 1):
                k.hop(GU, s * (W / 2 - .02), (y0 + H) / 2, -.03 + t * (D / 2 - .06), .05, H - y0 - .08, .05, vat=.007)
            for y in (.27, .62, .67, 1.13):
                k.hop(GU, s * (W / 2 - .012), y, -.03, .03, .035, D - .16, vat=.005)
        for y in (.625, .945):
            k.hop(GU, 0, y, zf + .015, .76, .03, .05, vat=.007)
            for s in (-1, 1):
                k.hop(GU, s * .565, y, zf - .012, .37, .03, .04, vat=.007)
        k.hop("#3a2018", 0, .71, zf + .002, .7, .9, .03, vat=.003)
    zg = zf + .024
    o_kham(k, 0, .43, zg, .66, .355, 0, .03, .01)
    o_kham(k, 0, .785, zg, .66, .285, 3, .03, .01)
    for s in (-1, 1):
        ngan_keo(k, s * .168, 1.055, zg, .322, .165)
        o_kham(k, s * .565, .43, zf - .01, .31, .355, 5 + s, .026, .01)
        o_kham(k, s * .565, .785, zf - .01, .31, .285, 8 + s, .026, .01)
        ngan_keo(k, s * .565, 1.055, zf - .008, .31, .165)
        for x, z in ((s * .375, zf + .022), (s * .755, zf + .0)):
            for a, b in ((y0 + .065, .612), (.638, .932), (.958, H - .088)):
                con_tien(k, x, z, a, b, .023)
        for t in (-1, 1):
            chan_quy(k, s * (W / 2 - .02), t * (D / 2 - .03), y0, s, t, .042)
        with k.tai(s * (W / 2 - .005), 0, 0, ry=s * PI2):
            diem_go(k, D - .08, .085, y0 + .004, -.01)
    diem_go(k, W - .06, .11, y0 + .004, D / 2 - .035)
    f = mat_phang(D / 2 - .0255, 0, y0 - .04)
    with k.chat("ngoc"), k.chi("gan"):
        for s in (-1, 1):
            ve_day(k, f, [(s * .06, 0), (s * .2, .014), (s * .36, 0), (s * .5, .016), (s * .64, .004)], .006, xa_cu())
            for i in range(6):
                ve_la(k, f, s * (.12 + .095 * i), .006, PI2 + s * (.9 if i % 2 else 2.2), .024, .011, xa_cu())
        ve_hoa(k, f, 0, -.01, .028, 8, xa_cu(), xa_cu(), "#c9a860")
        g = mat_phang(D / 2 + .015, 0, H - .045)  # hồi văn chạy dưới mặt tủ
        for i in range(27):
            x = (i - 13) * .057
            ve(k, g, [(x - .02, 0), (x, -.008), (x + .02, 0), (x, .008)], xa_cu())
            if i < 26:
                ve(k, g, tron_phang(.003, 6, x + .0285), xa_cu())


# ===== CHÕNG, VÕNG =====
@mau_vat("chong-tre", ao=.35)
def _(k):
    TRE_GIA, TRE_VANG = "#a5834a", "#c4a264"  # tre lâu năm lên nước vàng nâu
    L, D, H = 1.86, .86, .42
    for x in (-L / 2 + .1, 0, L / 2 - .1):  # vì chân: hai chân, thang trên, giằng dưới
        for s in (-1, 1):
            cay_tre(k, (x, 0, s * (D / 2 - .06)), (x, H - .03, s * (D / 2 - .06)), .027, 3, c=TRE_GIA, c2=TRE_VANG)
            with k.chi("gan"):
                buoc(k, (x, H - .055, s * (D / 2 - .06)), (0, 0, 1), .031, 3, .004)
        cay_tre(k, (x, H - .045, -D / 2), (x, H - .045, D / 2), .025, 4, c=TRE_GIA, c2=TRE_VANG)
        cay_tre(k, (x, .14, -D / 2 + .02), (x, .14, D / 2 - .02), .018, 4, c=TRE_GIA, c2=TRE_VANG)
    for s in (-1, 1):
        cay_tre(k, (-L / 2, H - .02, s * (D / 2 - .015)), (L / 2, H - .02, s * (D / 2 - .015)), .026, 8, c=TRE_GIA, c2=TRE_VANG)
        cay_tre(k, (-L / 2 + .04, .17, s * (D / 2 - .06)), (L / 2 - .04, .17, s * (D / 2 - .06)), .018, 7, c=TRE_GIA, c2=TRE_VANG)
    n = 21
    with k.chat("go-tron", co=.8):  # giát: thanh tre chẻ, mặt cật khum
        for i in range(n):
            z = (i - (n - 1) / 2) * (D - .085) / n
            m = tron(TRE_GIA, TRE_VANG, rng.uniform(0, 1)) * rng.uniform(.85, 1.08)
            x0, r = rng.uniform(-.012, .012), .016
            X = [-L / 2 + .012, L / 2 - .012]
            V = [(x + x0, H - .006 + y, z + q) for x in X for q, y in ((-r, 0), (-r * .8, .006), (0, .0095), (r * .8, .006), (r, 0))]
            k.them(V, [[j, j + 5, j + 6, j + 1][::-1] for j in range(4)] + [[0, 4, 9, 5][::-1], [4, 3, 2, 1, 0], [5, 6, 7, 8, 9]], m)
            with k.chi("gan"):  # mắt tre
                for q in range(6):
                    x = -L / 2 + .16 + q * .31 + .11 * math.sin(i * 2.4)
                    k.them([(x + d, H - .006 + y * 1.12, z + g * 1.03) for d in (-.004, .004) for g, y in ((-r, .001), (-r * .8, .0068), (0, .0102), (r * .8, .0068), (r, .001))], [[j, j + 5, j + 6, j + 1][::-1] for j in range(4)], m * .6)
    for x in (-.62, 0, .62):  # lạt đan giát
        with k.chat("go-tron", co=.3), k.chi("gan"):
            k.ong("#8f7a44", [(x + .006 * (-1) ** i, H + .0055 - .009 * (i % 2), (i / 2 - n / 2) * (D - .085) / n) for i in range(2 * n + 1)], .0028, 4)
    # chiếu cói cuộn ở đầu chõng
    with k.tai(-L / 2 + .16, H + .062, 0, rx=PI2):
        q = np.linspace(0, 3.2 * TAU, 72)
        r = .018 + .037 * q / q[-1]
        coi = lambda v: mau("#c9b67c") if abs(v - .5) < .36 else mau("#a8483a") if .4 < abs(v - .5) < .44 or abs(v - .5) > .485 else mau("#5f7a4a")
        Z = np.array([0, .015, .06, .1, .14, .3, .5, .7, .86, .9, .94, .985, 1])
        V = np.array([(math.sin(a) * b, (v - .5) * .76, math.cos(a) * b) for v in Z for a, b in zip(q, r)])
        F = [[j * 72 + i, j * 72 + i + 1, j * 72 + i + 73, j * 72 + i + 72] for j in range(len(Z) - 1) for i in range(71)]
        M = np.repeat([coi(v) for v in Z], 72, 0)
        ngoai = [f for f in F if f[0] % 72 > 46]
        with k.chat("vai", co=.4):
            k.them(V, ngoai, M)
            for j in (0, len(Z) - 1):  # hai đầu cuộn: mép chiếu xoáy ốc
                A, B = V[j * 72:(j + 1) * 72], V[j * 72:(j + 1) * 72] * np.array([.9, 1, .9])
                k.them(np.r_[A, B], [[i, i + 1, 73 + i, 72 + i][::1 if j else -1] for i in range(71)], coi(0))


def mat_vong(L, y0, y1, rong, sau, mu=.55):
    """Mặt võng: u dọc theo x, v ngang; chùng ở giữa, túm hai đầu."""
    def f(u, v):
        t, q = -math.cos(u * math.pi), 2 * v - 1  # dày điểm về hai đầu cho chỗ túm tròn trịa
        w = (1 - abs(t) ** 2.6) ** mu + .03
        return t * L / 2 * (1 - .03 * q * q * abs(t)), y0 + (y1 - y0) * abs(t) ** 1.9 + sau * w * q * q, -q * rong / 2 * w * (1 - .12 * q * q)
    return f


@mau_vat("vong-dua", ao=.4)
def _(k):
    Xk, H = 1.42, 1.32
    for s in (-1, 1):  # hai vì chữ A
        for t in (-1, 1):
            cay_tre(k, (s * (Xk + .1), 0, t * .5), (s * (Xk - .02), H + .16, -t * .06), .036, 6)
        cay_tre(k, (s * (Xk + .075), .32, -.5), (s * (Xk + .075), .32, .5), .024, 4)
        for t in (-1, 1):
            buoc(k, (s * (Xk + .075), .32, t * .385), (0, 1, 0), .042, 3, .005)
        buoc(k, (s * Xk, H + .03, 0), (1, 0, 0), .075, 6, .007)
    cay_tre(k, (-Xk - .24, H + .075, 0), (Xk + .24, H + .075, 0), .04, 9)
    for t in (-1, 1):
        cay_tre(k, (-Xk - .06, .33, t * .42), (Xk + .06, .33, t * .42), .02, 8)
    DUA, DUA2 = "#a5824e", "#c2a068"
    L, y0, y1 = 2.0, .5, .98
    f = mat_vong(L, y0, y1, .86, .2)
    with k.chat("tranh", co=.4):
        with k.chi("gan"):  # lưới dây dừa bện chéo mắt cáo
            n, so = 13, 4
            for d in (-1, 1):
                for i in range(n):
                    P = []
                    for u in np.linspace(.0, 1, 41):
                        a = (i / n * 2 + d * u * so + (.5 / n if d > 0 else 0)) % 2
                        P.append(np.array(f(u, a if a <= 1 else 2 - a)) + (0, .0035 * d, 0))
                    k.ong(tron(DUA, DUA2, rng.uniform(0, 1)), P, .0042, 3)
        for v in (0, 1):
            k.ong(DUA, [f(u, v) for u in np.linspace(0, 1, 25)], .009, 6)
    with k.chi("xa"):
        tam_cong(k, f, 14, 4, DUA, "tranh", .01)
    for s in (-1, 1):  # túm đầu võng, dây treo lên đòn
        a, b = np.array([s * L / 2, y1 + .003, 0]), np.array([s * (Xk - .12), H + .045, 0])
        with k.chat("tranh", co=.4):
            k.ong(DUA, [a - (s * .05, .02, 0), a, a + (b - a) * .25], [.03, .024, .013], 8)
            k.ong(DUA2, [a, a + (b - a) * .5, b], .011, 6)
            buoc(k, a + (b - a) * .1, b - a, .02, 5, .005, DUA2)
            buoc(k, (s * (Xk - .12), H + .075, 0), (1, 0, 0), .046, 4, .009, DUA2)


@mau_vat("xa-gia-vong", ao=.35)
def _(k):
    """Võng xếp khung sắt sơn, vải dù kẻ sọc."""
    SON, Z, r = "#3a5a78", .37, .0165
    X1, H = .98, 1.0
    with k.chat("son"):
        for t in (-1, 1):
            z = t * Z
            k.ong(SON, noi_suy([(-.84, .024, z), (-.4, .024, z), (.4, .024, z), (.84, .024, z)], 1), r, 10)
            for s in (-1, 1):
                k.ong(SON, noi_suy([(s * .36, .03, z), (s * .5, .3, z), (s * .68, .62, z), (s * .84, .86, z), (s * X1, H, z)], 3), r, 10)
                k.ong(SON, [(s * .8, .03, z - t * .03), (s * .64, .55, z - t * .03)], .0125, 8)
        for s in (-1, 1):
            k.ong(SON, [(s * .84, .024, -Z), (s * .84, .024, Z)], r, 10)
            k.ong(SON, [(s * X1, H, -Z), (s * X1, H, Z)], r, 10)
            k.ong(SON, [(s * .5, .3, -Z), (s * .5, .3, Z)], .0125, 8)
    with k.chat("cao-su"):
        for s in (-1, 1):
            for t in (-1, 1):
                k.ong("#2a2a2c", [(s * .84, .02, t * (Z - .03)), (s * .84, .02, t * (Z + .025))], .0225, 10)
                k.cau("#2a2a2c", s * X1, H, t * Z, .022, muc=2)
    with k.chat("thep"), k.chi("gan"):  # bu lông khớp gập
        for s in (-1, 1):
            for t in (-1, 1):
                for x, y in ((.38, .055), (.64, .55), (.8, .035)):
                    with k.tai(s * x, y, t * Z, rx=PI2):
                        k.tru(INOX, 0, 0, 0, .009, .009, .046, 8)
    soc = ("#a8453a", KEM, "#35618a", KEM, "#35618a", "#35618a", KEM, "#35618a", KEM, "#a8453a")
    f = mat_vong(1.62, .35, .9, .74, .15, .3)
    n = 20
    for i in range(10):
        tam_cong(k, lambda u, v: f(u, (i + v) / 10), n, 2, soc[i], "vai", .004, .4)
    for s in (-1, 1):  # đầu vải luồn thanh ngang, dây dù toả về móc
        e = np.array([f((s + 1) / 2, v) for v in np.linspace(0, 1, 9)])
        moc = np.array([s * X1, H - .02, 0])
        with k.chat("vai", co=.3):
            for p in e[::2]:
                k.ong("#d8d2c0", [p, (p + moc) / 2 * (1, 1, .9), moc], .0036, 5)
            k.ong("#d8d2c0", [moc - (s * .03, .012, 0), moc + (s * .0, .0, 0), (s * (X1 + .019), H, 0), (s * X1, H + .02, 0), (s * (X1 - .02), H, 0), moc - (s * .03, .012, 0)], .006, 6)


# ===== GHẾ NHỰA, BÀN INOX =====
def ghe_dau(k, c, cao=.45, a=.135, b=.172, ky=True):
    """Ghế đẩu nhựa đúc: bốn vách loe khoét vòm thành chân chữ L, giằng giữa, mặt vuông bo góc. ky: thêm gân, lỗ, hoa văn."""
    c = mau(c)
    nghieng = math.atan2(b - a, cao)
    S = (cao - .012) / math.cos(nghieng)
    w = lambda s: b + (a - b) * s / S  # nửa bề rộng vách ở độ cao s
    vom = [(w(0) - .046, 0), (w(.1) - .043, .1), (w(.24) - .041, .24)]
    v1 = S - .062
    cung = [((w(.3) - .04) * math.cos(q) ** .8, .3 * cao / .45 + (v1 - .3 * cao / .45) * math.sin(q) ** .8) for q in np.linspace(0, PI2, 7)]
    phai = [(x, y * cao / .45) for x, y in vom] + cung
    trong = phai + [(-x, y) for x, y in phai[-2::-1]]
    for i in range(4):
        with k.tai(ry=i * PI2), k.tai(0, 0, b, rx=-nghieng):
            mieng(k, [(w(0), 0), (w(S), S), (-w(S), S), (-w(0), 0), *trong[::-1]], -.003, .003, c, "nhua")
            with k.chat("nhua"):
                if ky:
                    k.ong(c * 1.04, [(x, y, 0) for x, y in trong], .0036, 6)
                    for s in (-1, 1):
                        k.ong(c * 1.04, [(s * (w(y) - .022), y, .0005) for y in (.012, S - .075)], .0034, 5)
                    k.hop(c, 0, .15, -.004, w(.15) * 2 - .02, .024, .006, vat=.002)
                k.ong(c, [(w(0) - .003, 0, -.003), (w(S) - .003, S, -.003)], .0065, 6)
    vong = lambda e, y: [(x, y, -z) for x, z in bo_goc(2 * a + e, 2 * a + e, .035 + e / 2, 5)]
    tang = [vong(.012, cao - .034), vong(.016, cao - .012), vong(.01, cao - .003), vong(-.004, cao), vong(-.022, cao - .001), vong(-.032, cao - .0045)]
    n = len(tang[0])
    with k.chat("nhua"):
        k.them([p for t in tang for p in t] + [(0, cao - .0045, 0)], [[j * n + i, j * n + (i + 1) % n, j * n + n + (i + 1) % n, j * n + n + i] for j in range(5) for i in range(n)] + [[5 * n + i, 5 * n + (i + 1) % n, 6 * n] for i in range(n)], c)
        if ky:
            k.them([(p[0], cao - .02, p[2]) for p in tang[0]], [list(range(n))[::-1]], c * .6)
    if ky:
        f = lambda x, y, h=0: (x, cao - .0045 + h, -y)
        with k.chat("nhua"), k.chi("gan"):
            ve(k, f, bo_goc(.1, .026, .0125, 5), c * .14, .0004)  # lỗ xách
            for s in (-1, 1):
                k.ong(c * 1.05, [(x, cao - .004, z) for x, z in bo_goc(.114, .04, .0195, 5)] + [(.057, cao - .004, 0)], .0022, 5) if s > 0 else None
            for i in range(4):  # hoa văn nổi bốn góc: ba lỗ giọt nước
                q = PI2 * i + PI2 / 2
                for d in (-.52, 0, .52):
                    ve_la(k, f, math.cos(q) * .05, math.sin(q) * .05, q + d, .062 if d == 0 else .046, .015, c * .16, .0004, tu=1)
                ve_la(k, f, .0, math.copysign(.03, math.sin(q)) * 1, PI2 * math.copysign(1, math.sin(q)), .055, .014, c * .16, .0004, tu=1)


@mau_vat("ghe-dau-nhua", ao=.2)
def _(k):
    ghe_dau(k, "#a8281e")


@mau_vat("chong-ghe-nhua", ao=.25)
def _(k):
    MAU = ("#a8281e", "#2a5a96", "#2f7a4c", "#a8281e", "#c9922c", "#2a5a96", "#a8281e", "#2f7a4c")
    for x, z, n, ry, d in ((-.2, 0, 11, .1, 0), (.22, .06, 5, -.22, 3)):
        for i in range(n):
            with k.tai(x + rng.uniform(-.002, .002), i * .052, z + rng.uniform(-.002, .002), ry=ry + rng.uniform(-.012, .012)):
                ghe_dau(k, mau(MAU[(i + d) % 8]) * rng.uniform(.9, 1.08), ky=i == n - 1)


@mau_vat("ghe-tua-nhua", ao=.25)
def _(k):
    c = mau("#2c5f8c")
    W, D, H = .43, .42, .43
    with k.chat("nhua"):
        for s in (-1, 1):  # chân trước, chân sau choãi, có gân
            for t, z1 in ((1, D / 2 + .015), (-1, -D / 2 - .05)):
                a, b = np.array([s * (W / 2 - .03), H - .02, t * (D / 2 - .03)]), np.array([s * (W / 2 + .012), 0, z1])
                V, F = loft([(*(a + (b - a) * q), r, r, r) for q, r in ((0, .028), (.35, .023), (1, .017))], 12, 2, 5)
                k.them(V, F, c)
                k.ong(c * 1.06, [a + (0, -.03, t * .028), a + (b - a) * .5 + (0, 0, t * .0225), b + (0, .01, t * .0165)], .004, 5)
        for i in range(3):  # diềm vòm nối chân
            with k.tai(ry=(0, PI2, -PI2)[i]):
                U = np.linspace(1, -1, 15)
                w = W if i == 0 else D
                mieng(k, [(-w / 2 + .03, H - .012), (-w / 2 + .03, H - .11), *[(-u * (w / 2 - .05), H - .048 - .055 * abs(u) ** 3) for u in U], (w / 2 - .03, H - .11), (w / 2 - .03, H - .012)], w / 2 * (.97 if i else .955) - .008, .006, c, "nhua")
        # mặt ghế lõm nhẹ, mép trước cong xuống
        def mat(u, v):
            x, z = 2 * u - 1, 1 - 2 * v
            return x * W / 2 * math.sqrt(1 - z * z * .09), H + .006 - .014 * (1 - x * x) * (1 - z * z) - .02 * max(0, z - .8) ** 2 * 25, z * D / 2 * math.sqrt(1 - x * x * .09)
        tam_cong(k, mat, 14, 14, c, "nhua", .012)
        P = [mat(u, 0) for u in np.linspace(0, 1, 9)] + [mat(1, v) for v in np.linspace(0, 1, 9)[1:]] + [mat(u, 1) for u in np.linspace(1, 0, 9)[1:]] + [mat(0, v) for v in np.linspace(1, 0, 9)[1:]]
        k.ong(c, np.array(P) - (0, .006, 0), .009, 7)
    with k.chat("nhua"), k.chi("gan"):  # khe thoáng trên mặt ghế
        g = lambda x, y, h=0: (np.array(mat(x / W + .5, .5 + y / D)) + (0, h, 0)) * (1, 1, 1)
        for i in range(-4, 5):
            L = .11 - .004 * i * i
            ve(k, g, [(i * .034 + q, r) for q, r in ((-.0045, -L), (0, -L - .006), (.0045, -L), (.0045, -.02), (0, -.014), (-.0045, -.02))][::-1], c * .16, .0012)
            ve(k, g, [(i * .034 + q, r) for q, r in ((-.0045, .02), (0, .014), (.0045, .02), (.0045, L), (0, L + .006), (-.0045, L))][::-1], c * .16, .0012)
    # lưng tựa: tấm cong ngả ra sau, khung viền dày, nan toả hình quạt từ bông hoa
    y0, y1 = H - .01, .84
    def lung(x, y, h=0):
        t = (y - y0) / (y1 - y0)
        return np.array([x, y, -D / 2 + .018 - .085 * t - .03 * (1 - (x / .21) ** 2) + h])
    khung = noi_suy([(-.192, y0), (-.2, .56), (-.205, .7), (-.185, .79), (-.11, .832), (0, .842), (.11, .832), (.185, .79), (.205, .7), (.2, .56), (.192, y0)], 4)
    with k.chat("nhua"):
        k.ong(c, [lung(x, y) for x, y in khung], [.017] * len(khung), 9, det=.75)
        k.ong(c, [lung(x, .53) for x in np.linspace(-.2, .2, 9)], .012, 8, det=.7)
        tam = (0, .575)
        for i in range(9):  # nan quạt
            q = PI2 + (i - 4) * .33
            d = np.array([math.cos(q), math.sin(q)])
            R = next(r for r in np.arange(.02, .5, .004) if np.linalg.norm(khung - (np.array(tam) + d * r), axis=1).min() < .017 or r > .45)
            R = min(R, .4)
            P = [np.array(tam) + d * r for r in np.linspace(.04, R, 6)]
            P = [p for p in P if p[1] > .53]
            k.ong(c, [lung(*p) for p in P], np.linspace(.0065, .0105, len(P)), 7, det=.6)
        k.ong(c, [lung(.125 * math.cos(q), .575 + .125 * math.sin(q)) for q in np.linspace(-.3, math.pi + .3, 17)], .006, 7)
        with k.tai(*lung(0, .575), rx=PI2 - .19):
            k.tien(c, [(-.008, .05), (.004, .052), (.009, .046)], 22)
        k.tien
    f = lambda x, y, h=0: tuple(lung(0, .575) + (x, y + h * .19, .0105 + h - y * .19))
    with k.chat("nhua"), k.chi("gan"):
        ve_hoa(k, f, 0, 0, .042, 8, c * 1.25, c * 1.05, c * .8, .0005)


def ghe_inox(k, x, z, cao=.45, r=.15, ry=0.0):
    """Ghế inox mặt tròn dập, bốn chân ống có vòng giằng."""
    with k.tai(x, 0, z, ry=ry):
        with k.chat("thep"):
            tien_tho(k, ["#8f9292", "#c9cccc", "#d4d7d7", "#b4b7b7", "#c9cccc", "#c4c7c7", "#a4a7a7", "#c9cccc"], [(cao - .03, r * .97), (cao - .026, r), (cao - .006, r), (cao, r * .95), (cao - .003, r * .8), (cao - .003, r * .45), (cao - .0055, r * .42), (cao - .0055, 0)], 30)
            tien_tho(k, "#5a5d5d", [(cao - .012, 0), (cao - .03, r * .97)][::1], 30)
            for i in range(4):
                a = PI2 * i + PI2 / 2
                s, c = math.sin(a), math.cos(a)
                k.ong(INOX, [(s * r * .78, cao - .02, c * r * .78), (s * r * .86, cao * .5, c * r * .86), (s * r * 1.06, .008, c * r * 1.06)], .0095, 8)
            k.vanh(INOX, 0, cao * .36, 0, r * .915, .006, canh=22, ngang=6)
        with k.chat("cao-su"):
            for i in range(4):
                a = PI2 * i + PI2 / 2
                k.tru("#2a2a2c", math.sin(a) * r * 1.06, .008, math.cos(a) * r * 1.06, .012, .0125, .016, 8)


def lo_gia_vi(k, x, y, z, r, h, nuoc, nap, qua=None):
    """Lọ thuỷ tinh quán ăn có nắp nhựa; nuoc: màu bên trong; qua: màu lát ớt tỏi nổi."""
    with k.tai(x, y, z):
        with k.chat("nuoc"):
            tien_tho(k, nuoc, [(.004, r * .88), (h * .72, r * .9), (h * .73, 0)], 16)
        if qua:
            with k.chat("nhua"), k.chi("gan"):
                for i in range(14):
                    a = i * 2.4
                    k.cau(qua[i % len(qua)], math.sin(a) * r * .84, h * rng.uniform(.4, .7), math.cos(a) * r * .84, .0045, .008, .004, muc=1, xoay_=(a, 0, i))
        with k.chat("kinh-trong"):
            tien_tho(k, "#c4d2d2", [(0, 0), (0, r * .95), (.004, r), (h * .8, r), (h * .92, r * .82)], 18)
        with k.chat("nhua"):
            tien_tho(k, nap, [(h * .88, r * .86), (h * 1.04, r * .86), (h * 1.08, r * .78), (h * 1.09, 0)], 18)


@mau_vat("bo-ban-inox", ao=.35)
def _(k):
    W, D, H = 1.1, .65, .72
    with k.chat("thep"):
        for r, y, h, c in ((0, H - .012, .024, "#c9cccc"), (.03, H + .0004, .002, "#d4d7d7")):
            k.hop(c, 0, y, 0, W - r * 2, h, D - r * 2, vat=min(.008, h * .4), chia=.18)
        for s in (-1, 1):  # chân gấp chữ X hai bên, thanh nối
            for t in (-1, 1):
                k.ong(INOX, [(s * (W / 2 - .1 - .013 * t), H - .03, t * (D / 2 - .06)), (s * (W / 2 - .1 - .013 * t), .012, -t * (D / 2 - .05))], .0125, 9)
            with k.tai(s * (W / 2 - .1), H * .505, 0, rz=PI2):
                k.tru("#8f9292", 0, 0, 0, .012, .012, .062, 10)
        for t in (-1, 1):
            k.ong(INOX, [(-W / 2 + .1, H - .032, t * (D / 2 - .06)), (W / 2 - .1, H - .032, t * (D / 2 - .06))], .011, 8)
            k.ong(INOX, [(-W / 2 + .1, .12, t * (D / 2 - .118)), (W / 2 - .1, .12, t * (D / 2 - .118))], .0095, 8)
    with k.chat("cao-su"):
        for s in (-1, 1):
            for t in (-1, 1):
                k.tru("#2a2a2c", s * (W / 2 - .1 + .013 * t), .01, t * (D / 2 - .05), .0165, .0175, .02, 10)
    for x, z, a in ((-.27, .52, .2), (.29, .5, .5), (-.3, -.51, .1), (.25, -.53, .4)):
        ghe_inox(k, x, z, .45, .15, a)
    y = H + .0015
    with k.tai(-.1, y, -.06):  # ống đũa thìa
        with k.chat("nhua"):
            tien_tho(k, ["#a8342a", "#a8342a", "#b8402f", "#8c2a22", "#5a1a16", "#3a1210"], [(0, .036), (.004, .04), (.13, .046), (.13, .042), (.05, .038), (.02, 0)], 20)
            with k.chi("gan"):
                for i in range(20):
                    a = i * TAU / 20
                    k.hop("#5a1a16", math.sin(a) * .0435, .07, math.cos(a) * .0435, .004, .06, .001, ry=a, rx=.05, vat=.0003)
        with k.chat("go-tron"):
            for i in range(16):
                a, q = i * 2.4, .03 * math.sqrt((i + .5) / 16)
                k.ong(tron("#8a5a34", "#c9a468", rng.uniform(0, 1)), [(math.sin(a) * q * .6, .03, math.cos(a) * q * .6), (math.sin(a) * q * 1.75, .235 + rng.uniform(-.008, .008), math.cos(a) * q * 1.75)], [.0024, .0036], 5)
        with k.chat("thep"):
            for i in range(3):  # thìa inox
                a = 1 + i * 2.1
                p = np.array([math.sin(a) * .034, .16, math.cos(a) * .034])
                k.ong(INOX, [(p[0] * .5, .04, p[2] * .5), p], .0024, 5)
                k.cau(INOX, p[0] * 1.15, .178, p[2] * 1.15, .015, .022, .005, muc=2, xoay_=(0, a, 0))
    lo_gia_vi(k, .02, y, -.1, .034, .115, "#c9b06a", "#2f7a4c", ("#b3261e", "#e6dcc0", "#b3261e"))
    lo_gia_vi(k, .075, y, -.03, .03, .1, "#4a2412", "#a8342a")
    with k.tai(.105, y, -.115):  # chai tương ớt
        with k.chat("nhua"):
            tien_tho(k, ["#b3341e", "#b3341e", "#b3341e", "#b3341e", "#c9922c", "#c9922c", "#c9922c"], [(0, .024), (.004, .027), (.12, .027), (.14, .016), (.141, .017), (.156, .015), (.186, .004)], 18)
        with k.chat("son"), k.chi("gan"):
            tien_tho(k, "#e0c060", [(.035, .0274), (.09, .0274)], 18)
            with k.tai(0, 0, .0277):
                chu(k, "ỚT", 0, .062, 0, .016, "#8a1f18", .034, o="goc", chat="son")
    with k.tai(.23, y, -.05, ry=-.2):  # hộp khăn giấy
        with k.chat("nhua"):
            k.hop("#3f7a86", 0, .034, 0, .2, .068, .105, vat=.008).hop("#2a5a66", 0, .0685, 0, .1, .002, .034, vat=.0008)
        tam_cong(k, lambda u, v: ((u - .5) * (.08 + .05 * v), .066 + .062 * v - .02 * v * abs(2 * u - 1), .02 * math.sin(v * 2.2) + .007 * math.sin(u * 11) * v), 12, 5, "#ece8de", "vai", .001, .3)
        with k.chat("son"), k.chi("gan"):
            f = mat_phang(.0527, 0, .034)
            ve_hoa(k, f, -.07, 0, .014, 6, KEM)
            chu(k, "KHĂN GIẤY", .015, .034, .0528, .017, KEM, .12, o="goc", chat="son")


# ===== ĐÈN DẦU, NỒI CƠM, TỦ LẠNH, ĐỒNG HỒ =====
@mau_vat("den-dau", ao=.1)
def _(k):
    n = 28
    with k.chat("kinh-trong"):  # bầu dầu thuỷ tinh xanh có chân
        P = noi_suy([(0, .052), (.006, .054), (.016, .036), (.03, .018), (.042, .019), (.056, .044), (.08, .056), (.1, .05), (.115, .026)], 3)
        tien_tho(k, "#6fa890", [tuple(p) for p in P], n)
    with k.chat("nuoc"):
        tien_tho(k, "#b88a34", [(.05, .02), (.058, .042), (.08, .0535), (.088, .053), (.0885, 0)], n)
    with k.chat("dong"):
        tien_tho(k, DONG_THAU, [(.111, .022), (.112, .03), (.122, .031), (.124, .026), (.13, .024), (.134, .034), (.146, .037), (.15, .036), (.151, .03), (.156, .018), (.17, .0095), (.17, .0)], n)
        with k.chi("gan"):
            for i in range(16):  # tai giữ bóng xoè như cánh hoa, lỗ thông hơi
                a = i * TAU / 16
                k.hop("#c49a4c", math.sin(a) * .0365, .156, math.cos(a) * .0365, .008, .018, .0012, ry=a, rx=.12, vat=.0004)
                k.cau("#2a2016", math.sin(a) * .0355, .14, math.cos(a) * .0355, .0024, muc=0)
        k.ong(DONG_THAU, [(.02, .128, 0), (.052, .128, 0)], .0022, 6)
        with k.tai(.054, .128, 0, rz=-PI2):
            k.tien("#c49a4c", [(-.002, .011), (0, .0125), (.003, .0125), (.005, .01)], 20, nep=.08, so_nep=10)
    with k.chat("vai"):
        k.ong("#d9ceb0", [(0, .168, 0), (0, .178, 0)], .0062, 8, det=.35)
        k.ong("#2a211b", [(0, .177, 0), (0, .182, 0)], .0064, 8, det=.35)
        with k.chat("vai"):  # bấc thả trong dầu
            k.ong("#cfc09a", noi_suy([(0, .112, 0), (.004, .09, .004), (.018, .068, .012), (.03, .063, -.006)], 3), .005, 6, det=.4)
    with k.o("sang"), k.chat("phang"):  # ngọn lửa
        L = [(.181, .003), (.186, .0075), (.194, .0092), (.204, .0072), (.216, .0035), (.227, .0004)]
        k.tien(np.array([mau(c) for c in ("#d9702a", "#f0a03a", "#ffd070", "#ffdc8a", "#ffc04a", "#f08a2a")]), [(y, r, r * .6) for y, r in L], 12)
    with k.chat("kinh-trong"):  # bóng đèn thắt cổ
        P = noi_suy([(.151, .031), (.165, .035), (.19, .043), (.212, .04), (.24, .026), (.28, .021), (.335, .0205), (.345, .0225)], 3)
        tien_tho(k, "#d8dcd4", [tuple(p) for p in P], n)
        tien_tho(k, "#d8dcd4", [(y, r - .0012) for y, r in P[::-1]], n)
    with k.chat("thep"), k.chi("gan"):  # quai xách dây thép
        k.vanh("#8f9294", 0, .3455, 0, .0225, .0009, canh=20, ngang=4)


@mau_vat("noi-com-dien", ao=.15)
def _(k):
    c, X, Z = "#e2dccd", .135, .142
    P = [(.012, .9), (.02, .96), (.05, .995), (.1, 1), (.15, .995), (.185, .97)]
    with k.chat("nhua"):
        k.tien("#5a5650", [(0, X * .84, Z * .84), (.013, X * .88, Z * .88)], 36)
        k.tien(c, [(y, X * r, Z * r) for y, r in P], 40)
        k.tien("#a8a294", [(.184, X * .965, Z * .965), (.19, X * .965, Z * .965)], 40)
        k.tien(c, [(.1895, X * .975, Z * .975), (.196, X * .985, Z * .985), (.212, X * .94, Z * .94), (.228, X * .78, Z * .78), (.238, X * .5, Z * .5), (.241, X * .2, Z * .2)], 40)
        # khoá nắp phía trước, bản lề sau, van hơi
        k.hop("#b8b2a4", 0, .197, Z * .985, .05, .03, .014, vat=.005)
        k.hop("#a83a30", 0, .2, Z * .985 + .008, .03, .013, .006, vat=.002)
        k.hop("#c4beb0", 0, .19, -Z * .97, .09, .034, .026, vat=.007)
        k.tien("#c4beb0", [(.236, .024), (.243, .023), (.246, .018)], 20, tam=(0, -.062))
        with k.chi("gan"):
            for i in range(5):
                a = i * TAU / 5
                k.cau("#2a2826", math.sin(a) * .01, .2462, -.062 + math.cos(a) * .01, .0025, .001, .0025, muc=0)
        for s in (-1, 1):  # quai xách bẻ ngang
            k.cau("#b8b2a4", s * X * 1.0, .165, 0, .008, .014, .014, muc=2)
        q = np.linspace(-.06, math.pi + .06, 21)
        k.ong(c, [(math.cos(a) * (X + .012), .165 + .098 * max(-.02, math.sin(a)) ** .55 if math.sin(a) > 0 else .165, 0) for a in q], .0085, 8, det=1.5)
        # bảng điều khiển
        V = [mat_tron([(0, Z), (1, Z)])]
        f = V[0]
        bang = lambda w, h, y, t, m, r=.01: ve(k, lambda x, yy, hh=0: f(x, yy, hh), [(x, yy + y) for x, yy in bo_goc(w, h, r, 5)], m, t)
        for j in range(9):  # tấm bảng cong ôm thân, ghép dải dọc
            x0, x1 = -.05 + j * .1 / 9, -.05 + (j + 1) * .1 / 9
            ha, hb = [.044 - .012 * max(0, abs(x) / .05 - .6) for x in (x0, x1)]
            k.them([f(x0, .085 - ha, .003), f(x1, .085 - hb, .003), f(x1, .085 + hb, .003), f(x0, .085 + ha, .003)], [[0, 1, 2, 3]], "#3a3836")
        k.hop("#d9d3c4", 0, .063, Z + .008, .03, .028, .014, vat=.004)
        k.hop("#a83a30", 0, .058, Z + .0155, .02, .008, .003, vat=.001)
    with k.chi("gan"):
        for x, m, t in ((-.02, "#c9702a", "NẤU"), (.02, "#3f8a4a", "Ủ ẤM")):
            with k.tai(ry=x / Z):
                with k.o("den"), k.chat("phang"):
                    k.cau(m, 0, .101, Z + .0035, .005, .005, .003, muc=1)
                chu(k, t, 0, .114, Z + .0042, .0068, KEM, .03, o="goc", chat="son")
        with k.chat("son"):  # hoa in hai bên thân
            for s in (-1, 1):
                x = s * .118
                ve_day(k, f, [(x - s * .035, .05), (x - s * .012, .08), (x + s * .012, .1), (x + s * .03, .145)], .0026, "#6a8450", .0007)
                ve_mau_don(k, f, x - s * .004, .09, .026, "#e0a8a4", "#b04a52", a0=.4)
                ve_mau_don(k, f, x + s * .024, .13, .017, "#ecc6bc", "#c25a62", a0=1.4)
                for u, v, a in ((-.036, .062, 2.4), (.03, .098, .3), (.006, .148, 2), (-.014, .125, 2.4), (.022, .062, 5.4)):
                    ve_la(k, f, x + s * u, v, a if s > 0 else math.pi - a, .02, .0095, "#4d7040", .0008, "#8aa860")
            tien_tho(k, "#c25a62", [(.173, Z * .984), (.176, Z * .982)], 40) if False else None
    day_dien(k, [(.05, .02, -Z * .86), (.09, .004, -.17), (.19, .003, -.16), (.22, .003, -.06), (.2, .003, .03)])


def tam_bo(k, w, h, r, z0, z1, vat, c, chat="son"):
    """Tấm dày bo góc trong mặt xy, mép trước lượn tròn (cánh tủ, mặt máy); tâm ở gốc."""
    L = [(0, z0), (0, z1 - vat), (vat * .3, z1 - vat * .3), (vat, z1)]
    V = [(x, y, z) for e, z in L for x, y in bo_goc(w - 2 * e, h - 2 * e, max(.001, r - e), 6)]
    n = len(V) // 4
    with k.chat(chat):
        k.them(V, [[j * n + i, j * n + (i + 1) % n, j * n + n + (i + 1) % n, j * n + n + i] for j in range(3) for i in range(n)] + [list(range(3 * n, 4 * n)), list(range(n))[::-1]], c)


@mau_vat("tu-lanh", ao=.3)
def _(k):
    c, W, H, y0 = "#a9c0b4", .52, 1.06, .05
    yt, zc = y0 + H / 2, .2
    tam = lambda z0, z1, vat, m, w=W, h=H, r=.05, ch="son": tam_bo(k, w, h, r, z0, z1, vat, m, ch)
    with k.tai(0, yt, 0):
        tam(-.25, zc - .012, .004, c)
        tam(zc - .014, zc + .002, .001, "#d8d4c8", W - .02, H - .02, .045, "cao-su")
        tam(zc, zc + .06, .028, c)
    zf = zc + .06
    with k.chat("son"):
        k.hop("#4a4c4c", 0, .04, -.03, W - .08, .05, .4, vat=.006)
    with k.chat("cao-su"):
        for s in (-1, 1):
            for z in (.16, -.21):
                k.tru("#2a2a2c", s * .2, .0125, z, .018, .02, .025, 12)
    with k.chat("thep"):  # tay nắm cần gạt mạ kền, bản lề, nẹp
        k.hop("#c4c6c2", -.2, .68, zf + .004, .036, .17, .012, vat=.004)
        k.ong("#c4c6c2", noi_suy([(-.2, .745, zf + .008), (-.2, .742, zf + .034), (-.2, .7, zf + .04), (-.2, .62, zf + .034), (-.2, .575, zf + .03)], 3), .0095, 9, det=1.4)
        for y in (y0 + .1, y0 + H - .1):
            k.hop("#c4c6c2", W / 2 + .001, y, zc + .015, .012, .06, .05, vat=.003)
        k.hop("#c4c6c2", 0, y0 + .12, zf, W - .1, .008, .005, vat=.0015)
        k.hop("#c4c6c2", .02, .97, zf + .001, .16, .034, .005, vat=.002)
    with k.chat("son"), k.chi("gan"):
        chu(k, "TỦ LẠNH", .02, .97, zf + .0042, .015, "#2f4a5a", .13, o="goc", chat="son")
    # nam châm và giấy nhớ
    with k.tai(.1, .765, zf + .0015, rz=-.05):
        tam_cong(k, lambda u, v: ((u - .5) * .11, (v - .5) * .14, .0015 + .012 * max(0, .35 - v) ** 1.5), 5, 8, "#e9e2cc", "vai", .0008, .3)
        with k.chi("gan"), k.chat("son"):
            for i, t in enumerate(("Mua gạo", "Trả tiền điện", "Gọi bà ngoại")):
                chu(k, t, 0, .024 - i * .022, .0035, .008, "#2c3f7a", .09, o="goc", chat="son")
        with k.tai(0, .06, .004, rx=PI2), k.chat("nhua"):
            k.tien("#a8342a", [(0, .011), (.005, .011), (.007, .008)], 16)
    dua = tron_phang(.03, 14, 0, 0, math.pi, TAU)
    with k.tai(-.07, .86, zf, rz=.25):  # miếng dưa hấu
        mieng(k, dua, 0, .005, "#2f6a3c", "nhua")
        mieng(k, [(x * .88, y * .88 - .0005) for x, y in dua], .005, .0012, "#dfe0b8", "nhua")
        mieng(k, [(x * .8, y * .8 - .001) for x, y in dua], .0062, .0012, "#b8382e", "nhua")
        with k.chi("gan"), k.chat("nhua"):
            for x, y in ((-.012, -.007), (0, -.013), (.012, -.007), (.0, -.004)):
                ve_la(k, mat_phang(.0075), x, y - .003, PI2, .005, .003, "#221a18", .0004)
    with k.tai(.17, .9, zf):
        mieng(k, sao(.024, .0125), 0, .006, "#cf9a2e", "nhua")
    with k.tai(-.02, .6, zf):  # cá vàng
        mieng(k, [(.03 * math.cos(a), .015 * math.sin(a)) for a in np.linspace(0, TAU, 14, endpoint=False)], 0, .006, "#c9702a", "nhua")
        mieng(k, [(-.024, 0), (-.05, .018), (-.044, 0), (-.05, -.018)], 0, .005, "#cf8a3a", "nhua")
        with k.chat("nhua"), k.chi("gan"):
            k.cau("#1f1c1a", .018, .004, .0062, .0024, muc=0)
    with k.tai(.13, .62, zf), k.chat("nhua"):  # bông hoa
        k.cau("#cf9a2e", 0, 0, .005, .009, .009, .004, muc=1)
        for i in range(6):
            a = i * TAU / 6
            k.cau("#b85a72", math.cos(a) * .014, math.sin(a) * .014, .003, .0085, .0085, .003, muc=1)
    # mặt sau: giàn nóng và máy nén
    zb = -.25
    with k.chat("son"):
        k.hop("#3a3c3c", 0, .17, zb - .004, W - .08, .2, .012, vat=.003)
        k.tien("#26282a", [(.07, .06), (.09, .075), (.17, .075), (.2, .055), (.205, .03)], 22, tam=(.08, zb - .05))
        P = []
        for i in range(11):
            P += [(s * .19, .32 + i * .066, zb - .022) for s in ((-1, 1) if i % 2 else (1, -1))]
        k.ong("#26282a", P, .004, 5)
        with k.chi("gan"):
            for i in range(17):
                k.ong("#26282a", [(-.176 + i * .022, .3, zb - .018), (-.176 + i * .022, 1.0, zb - .018)], .0014, 3)
        for s in (-1, 1):
            k.hop("#26282a", s * .195, .65, zb - .01, .012, .74, .022, vat=.002)
    # rổ nhựa đựng hoa quả trên nóc, lót khăn
    yn = y0 + H
    tam_cong(k, lambda u, v: ((u - .5) * .42, yn + .0035, (.5 - v) * .32 - .01), 6, 6, lambda u, v: "#c9bfa4" if .1 < u < .9 and .1 < v < .9 else "#8a4a44", "vai", .002, .4)
    with k.tai(.02, yn + .004, 0):
        R0, R1, h, m = .1, .145, .085, "#3f7f8a"
        with k.chat("nhua"):
            k.tien(m, [(0, R0), (.008, R0 + .003)], 28)
            for t in (.4, 1):
                k.vanh(m, 0, h * t, 0, R0 + (R1 - R0) * t, .0032 if t < 1 else .006, canh=22, ngang=6)
            for i in range(30):
                a = i * TAU / 30
                s_, c_ = math.sin(a), math.cos(a)
                k.ong(m, [(s_ * R0, .004, c_ * R0), (s_ * R1, h, c_ * R1)], .0036, 4)
        with k.chat("da-nguoi"):
            for i, (x, y, z, r, q) in enumerate(((-.05, .045, .04, .038, 0), (.035, .045, .06, .037, 0), (.065, .045, -.03, .037, 1), (-.02, .045, -.06, .038, 0), (-.075, .05, -.025, .034, 1), (0, .085, .01, .037, 0), (-.045, .1, -.02, .033, 1))):
                k.cau("#b8472e" if q else "#c9822a", x, y, z, r, r * .93, r, muc=2)
                with k.chi("gan"):
                    k.tru("#4a5a2a", x, y + r * .93, z, .004, .005, .003, 6)
        for i in range(4):  # nải chuối gác mép rổ
            V, F = loft([(.105, -.055, .004, .004, .004), (.115, -.045, .008, .008, .008), (.118, .0, .015, .016, .015), (.103, .045, .015, .016, .015), (.075, .078, .008, .008, .008), (.068, .085, .004, .004, .004)], 7, 2, 2.6)
            with k.tai(.05 + i * .012, .02 - i * .002, -.01, ry=.9 + i * .2, rz=-.06 * i), k.chat("da-nguoi"):
                k.them(V, F, np.array([tron("#c9a23a", "#5a4a24", max(0, abs(z - .012) / .065 - .72) * 2.4) for _, _, z in V]))


@mau_vat("dong-ho-qua-lac", ao=.2, dat=False)
def _(k):
    """Đồng hồ quả lắc treo tường: lưng ở z = 0, chân đuôi ở y = 0, cao 0,78 m."""
    W, D, y0, y1 = .3, .12, .1, .62
    yt, h, z = (y0 + y1) / 2, y1 - y0, D
    ym = .485  # tâm mặt số
    with k.chat("go"):
        k.hop("#3a2018", 0, yt, .008, W, h, .016, vat=.002)
        for s in (-1, 1):
            k.hop(GU, s * (W / 2 - .008), yt, D / 2, .016, h, D - .004, vat=.003)
            k.hop(GU, 0, yt + s * (h / 2 - .008), D / 2, W, .016, D - .004, vat=.003)
            k.hop(GU, 0, yt + s * (h / 2 + .008), D / 2 + .006, W + .03, .018, D + .012, vat=.005)
            k.hop(GU, 0, yt + s * (h / 2 + .022), D / 2 + .002, W + .012, .014, D + .004, vat=.004)
            # cánh cửa: khung quanh ô kính
            k.hop(GU, s * (W / 2 - .034), yt, z - .002, .02, h - .036, .016, vat=.004)
            k.hop(GU, 0, yt + s * (h / 2 - .028), z - .002, W - .07, .02, .016, vat=.004)
        k.hop(GU, 0, .335, z - .002, W - .08, .014, .014, vat=.003)
    for s in (-1, 1):
        con_tien(k, s * (W / 2 - .01), z + .006, y0 + .002, y1 - .002, .0115)
        with k.chat("go"):  # chóp tiện hai góc nóc và dưới đáy
            for y, g in ((y1 + .029, 1), (y0 - .029, -1)):
                P = [(0, .012), (.006, .013), (.012, .006), (.026, .013), (.036, .01), (.046, .003), (.054, .0015)]
                k.tien(GU, [(y + a, r) for a, r in P] if g > 0 else [(y - a, r) for a, r in P[::-1]], 12, tam=(s * (W / 2 - .012), D / 2 + .03))
    # trán chạm và đuôi chạm
    U = np.linspace(1, -1, 41)
    mieng(k, [(-.11, y1 + .026), (.11, y1 + .026), *[(u * .118, y1 + .03 + .1 * math.exp(-(u / .38) ** 4) + .035 * math.exp(-((abs(u) - .8) / .16) ** 2)) for u in U]], D / 2 + .02, .02, GU, "go")
    mieng(k, [(.13, y0 - .026), (-.13, y0 - .026), *[(-u * .13, y0 - .03 - .068 * math.exp(-(u / .34) ** 4) - .026 * math.exp(-((abs(u) - .72) / .15) ** 2)) for u in U]], .012, .06, GU, "go")
    with k.chat("son"), k.chi("gan"):  # hoa lá thếp vàng trên trán và đuôi
        for f, m in ((mat_phang(D / 2 + .04, 0, y1 + .075), 1), (mat_phang(.072, 0, y0 - .052), .72)):
            ve_hoa(k, f, 0, 0, .024 * m, 8, "#b88a34", "#8a6424", SON_DO)
            for s in (-1, 1):
                ve_day(k, f, [(s * .024 * m, -.004), (s * .05 * m, -.022 * m), (s * .078, -.028 * m), (s * .098, -.012 * m)], .005, "#b88a34")
                for t in range(3):
                    ve_la(k, f, s * (.034 + .02 * t), -.012 * m - .006 * t, PI2 + s * (.8 if t % 2 else 2.2), .018 * m, .008, "#b88a34", tu=0)
    with k.tai(0, ym, z - .034):  # mặt số men trắng, viền đồng
        with k.tai(rx=PI2):
            with k.chat("dong"):
                tien_tho(k, "#c49a4c", [(-.05, .108), (0, .108), (.008, .104), (.006, .096), (.0, .094)], 40)
            with k.chat("men"):
                tien_tho(k, KEM, [(0, .094), (.0012, .055), (.0012, 0)], 40)
        with k.chat("son"), k.chi("gan"):
            for i, t in enumerate(("XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI")):
                with k.tai(rz=-i * TAU / 12):
                    chu(k, t, 0, .073, .002, .018, "#1f1c1a", .024, o="goc", chat="son")
            f = mat_phang(.0008)
            for i in range(60):
                a = i * TAU / 60
                q = np.array([math.sin(a), math.cos(a)])
                n = np.array([q[1], -q[0]]) * (.0012 if i % 5 == 0 else .0005)
                ve(k, f, [q * .086 - n, q * .086 + n, q * .091 + n, q * .091 - n][::-1], "#1f1c1a", .0012)
        for a, L, w in ((-TAU * (10 + 10 / 60) / 12, .046, .0065), (-TAU * 10 / 60, .07, .005)):  # 10 giờ 10
            with k.tai(rz=a):
                mieng(k, [(-w * .3, -.014), (w * .3, -.014), (w * .3, L * .5), (w, L * .66), (0, L), (-w, L * .66), (-w * .3, L * .5)], .004 if L < .05 else .006, .0012, "#1f1c1a", "son")
        with k.chat("dong"):
            k.cau("#c49a4c", 0, 0, .008, .005, .005, .003, muc=1)
            for s in (-1, 1):  # lỗ lên dây cót
                k.tru("#8a6424", s * .03, -.022, .001, .0045, .0045, .0001, 8) if False else k.vanh("#8a6424", s * .03, -.022, .002, .0045, .0012, rx=PI2, canh=10, ngang=4)
    with k.tai(0, .4, .05, rz=.09):  # quả lắc lệch nhẹ
        with k.chat("dong"):
            k.hop("#c49a4c", 0, -.08, 0, .006, .17, .003, vat=.0008)
            for s in (-1, 1):
                k.hop("#c49a4c", s * .012, -.09, 0, .003, .12, .002, vat=.0006)
            k.hop("#c49a4c", 0, -.145, 0, .032, .006, .004, vat=.001)
            with k.tai(0, -.2, 0, rx=PI2):
                tien_tho(k, ["#8a6424", "#c49a4c", "#d9b060", "#c49a4c", "#d9b060"], [(-.004, .036), (.0, .041), (.004, .038), (.0045, .028), (.007, 0)], 30)
    with k.chat("kinh-trong"):
        k.hop("#c4d2d2", 0, yt, z - .004, W - .08, h - .07, .002, vat=.0005)
    with k.chat("dong"):
        k.cau("#c49a4c", W / 2 - .034, yt - .03, z + .01, .006, muc=1)


chay("dl-do-nha")
