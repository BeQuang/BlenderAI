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
    k.them([f(*p, h) for p in (P.mean(0), *P)], [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)], np.array([mau(c)] + [mau(c2 or c)] * n))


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
        for i in range(5):  # tảng đá và cỏ dưới gốc
            ve(k, f, tron_phang(d * g.uniform(.05, .08), 6, X(-.42 + .1 * i), -h * .45 + d * .02), xa_cu(), .0005 + .0001 * i)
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
@mau_vat("quat-ban", ao=.12)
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
    NHUA = "#9c2f28"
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
        k.tien(np.array([tron("#c98a72", "#e6d9bd", min(1, abs(t - 0) * 1.6)) for t in np.linspace(0, 1, 9)]), [(y, .0625) for y in Y], 36)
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
            k.ong(NHUA, [(math.cos(a) * .071, .27 + .16 * math.sin(a) ** .75, 0) for a in np.linspace(1.1, math.pi - 1.1, 7)], .006, 8)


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
        with k.tai(s * .066, .186, 0):
            pass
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


chay("dl-do-nha")
