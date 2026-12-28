"""Miền Trung và Tây Nguyên: Cầu Rồng, tháp Chăm, nhà rông, nhà dài, tháp Phước Duyên, cầu Trường Tiền, Cầu Vàng, nhà thờ Con Gà,
ga Đà Lạt, hội quán Phúc Kiến, nhà thờ gỗ Kon Tum, Hiển Lâm Các, Tháp Trầm Hương."""
from bo_phan import *

don_canh()
mac_dinh()


# ===== HÀM RIÊNG =====
def dun(k, c, P, z0, z1, sau=True, c_vien=None):
    """Đùn hình phẳng P (ngược chiều kim đồng hồ, nhìn từ +z) từ z0 tới z1. sau=False: bỏ mặt lưng."""
    n = len(P)
    V, F = [(a, b, z1) for a, b in P], [list(range(n))]
    if sau:
        V += [(a, b, z0) for a, b in P]
        F.append(list(range(n, 2 * n))[::-1])
    k.them(V, F, c)
    V, F = [], []
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        F.append([len(V) + j for j in range(4)])
        V += [(a[0], a[1], z1), (a[0], a[1], z0), (b[0], b[1], z0), (b[0], b[1], z1)]
    k.them(V, F, c if c_vien is None else c_vien)


def luoi_mat(k, f, us, ts, c, lat=False, lech=0.0):
    """Mặt cong f(u, t) -> (x, y, z); mặt nhìn thấy là phía u x t."""
    V = [f(u, t) for u in us for t in ts]
    m = len(ts)
    F = [[i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1] for i in range(len(us) - 1) for j in range(m - 1)]
    C = mau(c) * (1 + rng_uv.uniform(-lech, lech, len(V)))[:, None] if lech else c
    k.them(V, [q[::-1] for q in F] if lat else F, C)


def ngon_lua(w, h, n=5):
    """Hình vòm mũi giáo (vòm ngọn lửa) rộng w cao h, chân ở (0, 0)."""
    t = np.linspace(0, 1, n + 1)
    phai = [(w / 2 * (1 + .12 * math.sin(PI * a) - a ** 2.2), h * a) for a in t]
    return phai + [(-x, y) for x, y in phai[-2::-1]]


# ===== ĐÀ NẴNG =====
def cau_rong():
    """Cầu Rồng Đà Nẵng (2013): cầu thật dài 666 m, thu nhỏ khoảng 1:10, bề ngang và rồng nới 1,5 lần cho rõ dáng.
    Năm nhịp 64-128-200-128-72 m; rồng thép năm ống vàng đầu nhìn về +x, thân uốn ba vòm, đuôi cuộn ở -x."""
    k = mo("cau-rong", sai=.012)
    Y, W = 3.0, 3.1  # mặt cầu, nửa bề ngang
    TRU = (-23.0, -10.0, 10.0, 23.0)
    L = 31.0
    with k.chat("nhua-duong"):
        for s in (1, -1):
            hop(k, "#55565a", 0, Y - .12, s * 1.55, 2 * L, .12, 2.1, vat=0)
    with k.chat("be-tong"):
        for s in (1, -1):
            hop(k, "#c8c4ba", 0, Y - .12, s * (W - .25), 2 * L, .22, .6, vat=.015)
            k.hop("#a9a79f", 0, Y - .3, s * (W - .1), 2 * L, .36, .22, vat=.02)
        hop(k, "#b9b5aa", 0, Y - .12, 0, 2 * L, .24, .95, vat=.015)
    with k.chat("son"):
        for s in (1, -1):  # dầm hộp thép vát đáy
            P = [(0, 0), (W - .2, -.28), (W - .2, -.42), (1.1, -.95), (0, -.95)]
            for (a, b), (c, d) in zip(P[1:], P[2:]):
                for x0 in np.arange(-L, L - .1, 3.1):
                    V = [(x0, Y + b, s * a), (x0 + 3.1, Y + b, s * a), (x0 + 3.1, Y + d, s * c), (x0, Y + d, s * c)]
                    k.them(V, [[0, 1, 2, 3][::-s]], "#7f97a8")
            for e in (1, -1):
                k.them([(e * L, Y + b, s * a) for a, b in P], [list(range(5))[::-s * e]], "#7f97a8")
            with k.chi("gan"):
                for x in np.arange(-L + 1, L, 2.4):  # vạch làn
                    tam(k, "#e8e6dc", x, Y + .006, s * 1.55, 1.1, .07, rx=-V2)
            for v in (.32, .58):
                k.hop("#dfe3e4", 0, Y + v, s * (W - .02), 2 * L, .05, .05, vat=0, chia=99)
            for x in np.arange(-L + .3, L, 1.16):
                k.hop("#dfe3e4", x, Y + .34, s * (W - .02), .07, .5, .07, vat=0)
            for x in np.arange(-L + 2, L, 5.8):  # đèn đường
                k.ong("#c9ced0", [(x, Y + .1, s * (W - .12)), (x, Y + 1.75, s * (W - .12)), (x, Y + 1.98, s * (W - .4)), (x, Y + 2.0, s * (W - .85))], [.045, .035, .03, .03], 5)
                with k.o("den"):
                    k.hop("#fff0c8", x, Y + 1.97, s * (W - .85), .16, .05, .3, vat=0)
    with k.chat("be-tong"):  # trụ hình chữ V xoè ra đỡ dầm
        for x in TRU:
            hop(k, "#a8a49a", x, 0, 0, 3.4, .5, 5.0, vat=.06)
            for sx in (1, -1):
                for s in (1, -1):
                    P = np.array([(x + sx * .25, .5, s * 1.0), (x + sx * 1.25, Y - .9, s * 1.5)])
                    thanh(k, "#bdb9ae", P[0], P[1], 1.0, .8)
            hop(k, "#bdb9ae", x, .5, 0, 1.3, .7, 3.0, vat=.05)
            k.hop("#bdb9ae", x, Y - 1.02, 0, 3.4, .25, 3.6, vat=.04)
        for e in (1, -1):  # mố cầu
            hop(k, "#a8a49a", e * (L - .5), 0, 0, 1.0, Y - .9, 5.4, vat=.05), hop(k, "#b5b1a6", e * (L - .9), Y - 1.2, 0, 1.6, .3, 5.6, vat=.04)
    # ----- thân rồng -----
    VANG, VANG2 = "#eeb02a", "#d98d17"

    def cung(x0, x1, cao, n):
        return [(x0 + (x1 - x0) * t, Y - .5 + (cao + .5) * math.sin(PI * t) ** .85) for t in np.linspace(0, 1, n)]
    P = [(-30.0, Y + 3.3), (-29.45, Y + 3.75), (-28.7, Y + 3.7), (-28.1, Y + 3.15), (-27.3, Y + 2.35), (-26.3, Y + 1.5), (-25.2, Y + .65), (-24.2, Y - .1)]
    nd = len(P)
    P += cung(-23.0, -10.0, 4.0, 15) + cung(-10.0, 10.0, 6.2, 23)[1:] + cung(10.0, 23.0, 4.0, 15)[1:]
    P += [(23.9, Y + .3), (24.7, Y + 1.5), (25.4, Y + 2.8), (26.1, Y + 4.0), (26.9, Y + 4.9), (27.8, Y + 5.35)]
    P = np.array([(a, b, 0) for a, b in P])
    n = len(P)
    T = np.gradient(P, axis=0)
    T /= np.linalg.norm(T, axis=1)[:, None]
    N = np.c_[-T[:, 1], T[:, 0], T[:, 2]]  # phía lưng
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    co = np.interp(s, [0, 2, 8, 20, s[-1]], [.12, .4, .85, 1.0, 1.0])  # đuôi thon
    with k.chat("son"):
        for a, b in ((0, .46), (.42, .14), (-.42, .14), (.27, -.34), (-.27, -.34)):  # năm ống thép
            k.ong(VANG, P + N * (b * co)[:, None] + np.array([0, 0, 1.0]) * (a * co)[:, None], .185 * co, 7, lech=.03)
        # vảy lưng, vành nối
        d, j = .7, 0
        while d < s[-1] - .4:
            q = np.array([np.interp(d, s, P[:, i]) for i in range(3)])
            t = np.array([np.interp(d, s, T[:, i]) for i in range(2)])
            t /= np.linalg.norm(t)
            c = float(np.interp(d, s, co))
            if q[1] > Y - .1:
                with k.tai(*q, rz=math.atan2(t[1], t[0])):
                    # vảy: tấm nhọn ngả về phía đuôi
                    dun(k, VANG if j % 2 else "#f4c04a", [(.42 * c, .5 * c), (-.1 * c, 1.02 * c), (-.75 * c, 1.18 * c), (-.42 * c, .5 * c)], -.05, .05)
                    for e in (1, -1):
                        with k.tai(0, 0, e * .5 * c, rx=e * .5):
                            dun(k, VANG2, [(.34 * c, -.12 * c), (.34 * c, .4 * c), (-.12 * c, .52 * c), (-.55 * c, .3 * c), (-.2 * c, -.05 * c)], -.03, .03)
            d, j = d + .92 * max(c, .5), j + 1
        # cáp treo xuống mặt cầu
        for i in range(nd + 1, n - 7):
            if P[i][1] > Y + 1.2:
                k.ong("#e9e4d4", [(P[i][0], Y + .1, 0), (P[i][0], P[i][1] - .3, 0)], .03, 4)
        # chóp đuôi: ba tấm lửa
        with k.tai(-30.0, Y + 3.3, 0, rz=.5):
            for r, a in ((0, 1.0), (.65, .8), (-.65, .8)):
                with k.tai(rz=r):
                    dun(k, "#f4c04a" if r else VANG, [(.35, .16), (-.7 * a, .34), (-1.7 * a, .1), (-.8 * a, -.12), (.35, -.16)], -.07, .07)
        dau_rong(k, 27.7, Y + 5.3, VANG, VANG2)
    with k.chi("xa"), k.chat("son"):
        k.ong(VANG, P, .6 * co, 6)
        for x in TRU:
            hop(k, "#aaa69c", x, 0, 0, 2.6, Y - .9, 3.4)
        for e in (1, -1):
            hop(k, "#a8a49a", e * (L - .5), 0, 0, 1.0, Y - .9, 5.4)
        with k.tai(27.7, Y + 5.3, 0):
            dun(k, VANG, [(-1.6, -.9), (.2, -1.3), (2.6, -.5), (2.5, .6), (.9, 1.3), (-2.3, 1.9)], -.6, .6)
    k.xong(ao=1.4, dam=.65, xa=5000)


def dau_rong(k, x, y, V1, V2_):
    """Đầu rồng ghép nhiều lớp tấm thép phẳng như thật: mõm vểnh, mắt hình trái tim, bờm lửa bay ra sau."""
    SANG, dau_ = "#f4c04a", len(k.V)
    with k.tai(x, y, 0, rz=.06, s=1.12):
        # sọ và mõm trên
        SO = [(-1.3, -.7), (-.2, -.95), (.75, -.62), (1.45, -.5), (2.3, -.3), (2.75, -.05), (2.95, .35), (2.8, .72), (2.4, .82), (2.05, .62), (1.6, .72), (1.2, 1.0), (.7, 1.22), (0, 1.3), (-.8, 1.15), (-1.4, .5)]
        dun(k, V1, SO, -.62, .62)
        # hàm dưới há
        dun(k, V2_, [(-.5, -.9), (.3, -1.55), (1.1, -1.62), (1.95, -1.3), (2.35, -1.02), (2.1, -.98), (1.2, -1.1), (.6, -.72)], -.45, .45)
        dun(k, "#a8321f", [(-.1, -.95), (1.2, -1.2), (1.9, -1.02), (2.15, -.7), (1.5, -.85), (.7, -.7)], -.12, .12)  # lưỡi
        for e in (1, -1):
            z = e * .62
            with k.tai(0, 0, z, ry=0 if e > 0 else PI):
                m = 1 if e > 0 else -1  # mặt trái thì lật x
                L = lambda Q: [(a * m, b) for a, b in (Q if m > 0 else Q[::-1])]
                # gò má, viền răng cưa
                dun(k, SANG, L([(-.9, -.75), (-.35, -1.2), (-.1, -.8), (.3, -1.0), (.5, -.62), (.95, -.72), (1.05, -.3), (.8, .2), (0, .25), (-.8, 0)]), 0, .12)
                dun(k, V2_, L([(-.5, -.45), (0, -.62), (.45, -.35), (.4, .1), (-.2, .15)]), .12, .2)
                # lông mày
                dun(k, V2_, L([(.25, .62), (.9, .52), (1.4, .72), (1.0, .92), (.6, 1.3), (-.3, 1.75), (.0, 1.2)]), 0, .22)
                # mắt trái tim
                tim = [(.62, .12), (.95, .38), (.98, .55), (.82, .62), (.64, .5), (.46, .62), (.3, .55), (.3, .36)]
                dun(k, "#f3efe2", L(tim), .0, .2)
                dun(k, "#1c1a19", L([(.62 + .1 * math.cos(a), .42 + .1 * math.sin(a)) for a in np.linspace(0, TAU, 8, endpoint=False)]), .2, .24)
                # lỗ mũi, răng
                dun(k, V2_, L([(2.25, .2), (2.7, .1), (2.85, .45), (2.55, .66), (2.2, .5)]), 0, .14)
                dun(k, "#5b3512", L([(2.42, .3), (2.62, .28), (2.66, .45), (2.48, .48)]), .14, .16)
                for a, h in ((2.45, .36), (2.05, .24), (1.7, .24), (1.35, .22)):
                    v = -.5 + max(0, a - 1.45) * .235 + .06
                    dun(k, "#f3efe2", L([(a - .1, v), (a + .02, v - h), (a + .12, v)]), -.14, -.04)
                for a in (1.95, 1.55, 1.15):
                    dun(k, "#f3efe2", L([(a - .1, -1.12), (a + .1, -1.08), (a, -.82)]), -.3, -.2)
                # bờm: các lưỡi lửa xếp lớp, càng ra ngoài càng ngắn
                for j, (g, d, lop) in enumerate(((1.15, 1.5, 0), (.8, 2.1, 1), (.45, 2.5, 0), (.1, 2.6, 1), (-.25, 2.3, 0), (-.6, 1.9, 1), (-.95, 1.5, 0))):
                    ca, sa = -math.cos(g), math.sin(g)
                    u = lambda r, v: (-.55 + ca * r - sa * v, .05 + sa * r + ca * v)
                    Q = [u(.2, .42), u(d * .45, .5), u(d * .8, .36), u(d * 1.05, .52), u(d, .05), u(d * .7, -.2), u(d * .35, -.32), u(.2, -.32)]
                    ar = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(Q, Q[1:] + Q[:1]))
                    Q = Q if ar > 0 else Q[::-1]
                    dun(k, (V1, SANG)[lop], L(Q), -.14 + .1 * lop - .012 * j, .1 * lop - .012 * j)
        # râu mép và sừng
        for e in (1, -1):
            k.ong(SANG, [(2.4, .3, e * .7), (2.9, .0, e * 1.0), (2.8, -.6, e * 1.15), (2.3, -1.0, e * 1.1), (2.2, -1.3, e * 1.0)], [.09, .08, .06, .045, .015], 6)
            k.ong(V2_, [(.1, 1.1, e * .35), (-.5, 1.75, e * .5), (-1.3, 2.05, e * .62), (-2.0, 2.0, e * .7), (-2.4, 2.35, e * .72)], [.17, .15, .11, .08, .02], 6)
        for i, (a, b) in enumerate(((1.75, .6), (1.3, .85), (.8, 1.1), (.2, 1.2))):  # gai sống mũi
            dun(k, SANG, [(a + .2, b), (a - .1, b + .55), (a - .25, b + .05)], -.07, .07)
    for i in range(dau_, len(k.V)):  # bóp mõm nhỏ dần về phía trước
        k.V[i][:, 2] *= np.interp(k.V[i][:, 0] - x, [-1.5, 1.0, 3.3], [1.12, 1.0, .55])


# ===== THÁP CHĂM =====
def thap_cham():
    """Tháp chính (kalan) cụm Po Klong Garai, Ninh Thuận (thế kỷ 13-14): cao 20,5 m, thân vuông khoảng 8 m, tiền sảnh quay mặt +z,
    ba mặt kia cửa giả vòm mũi giáo; ba tầng thu dần có tháp góc, đỉnh linga đá."""
    k = mo("thap-cham", sai=.015)
    G, G2, G3, DA = "#b5623c", "#a35333", "#c47650", "#a79a86"

    def go(c, y, w, hs):
        """Chồng gờ gạch vuông: hs = [(cao, rộng thêm)]."""
        for h, r in hs:
            hop(k, c, 0, y, 0, w + 2 * r, h, w + 2 * r, vat=.03, chia=2)
            y += h
        return y

    def vom(w, h, z, day, c=G3, tuong_=True, lop=3):
        """Cung cửa mũi giáo nhiều lớp trên mặt +z, chân ở y = 0."""
        for i in range(lop):
            t = 1 - i * .17
            dun(k, (c, G2, G)[i % 3], ngon_lua(w * t, h * t), z, z + day * (1 + i * .55), sau=False)
        with k.chi("gan"):
            P = ngon_lua(w * 1.02, h * 1.02, 7)
            for (a, b) in P[1:-1]:  # hoa lửa viền
                dun(k, G3, [(a - .06 * w, b - .05 * h), (a + .06 * w, b - .05 * h), (a * 1.12, b + .09 * h)], z + day * .2, z + day * .8, sau=False)

    def tuong_than(x, y, z, s, c=DA):
        """Tượng ngồi trong khám."""
        with k.tai(x, y, z, s=s), k.chat("da"):
            k.tien(c, [(0, .34), (.12, .36), (.2, .2), (.45, .17), (.62, .2), (.7, .08), (.78, .1), (.9, .11), (1.02, .08), (1.15, .02)], 8)
            for e in (1, -1):
                k.ong(c, [(e * .2, .6, 0), (e * .3, .38, .08), (e * .16, .25, .2)], [.06, .05, .045], 5)

    def thap_goc(x, y, z, s):
        """Tháp nhỏ ở góc tầng."""
        with k.tai(x, y, z, s=s), k.chi("xa"):
            lang_tru(k, G, [(0, .45), (.9, .4), (1.0, .52), (1.1, .3), (2.0, .2), (2.6, .02)], 4)
        with k.tai(x, y, z, s=s), k.chi("gan"):
            for (h0, w, h) in ((0, 1.0, .16), (.16, .78, .62), (.78, .95, .12), (.9, 1.08, .1), (1.0, .72, .1), (1.1, .56, .4), (1.5, .72, .12), (1.62, .5, .08), (1.7, .36, .26), (1.96, .46, .1)):
                hop(k, G if h > .15 else G3, 0, h0, 0, w, h, w, vat=.02)
            k.tien(G2, [(2.06, .2), (2.2, .22), (2.42, .1), (2.6, .02)], 6)
            with k.chi("gan"):
                for q in bon_mat(k):
                    with k.tai(0, .2, .39):
                        dun(k, G3, ngon_lua(.42, .62, 3), 0, .08, sau=False)

    def than(y, w, h, tru, hien):
        """Một thân vuông: chân gờ, trụ ốp, diềm mái. Trả về y mặt trên diềm."""
        s = w / 8
        y1 = go(G2, y, w, [(.22 * s, .42 * s), (.2 * s, .3 * s), (.14 * s, .36 * s), (.16 * s, .2 * s)])
        k.hop(G, 0, y1 + h / 2, 0, w - .24 * s, h, w - .24 * s, vat=.02, chia=1.2, lech=.02)
        for q in bon_mat(k):
            for i, u in enumerate(tru):
                b = (.95 if abs(u) > .8 else .72) * s
                uu = u * (w / 2 - b / 2 + (.0 if abs(u) > .8 else 0))
                hop(k, G, uu, y1, w / 2 - .1 * s, b, h, .34 * s, vat=.02, chia=1.4)
                with k.chi("gan"):  # rãnh giữa trụ: hai nẹp
                    for e in (1, -1):
                        op(k, G3, uu + e * b * .32, y1 + h * .5, w / 2 + .07 * s, b * .16, h * .86, .06 * s)
                    for v in (.1, .9):
                        op(k, G3, uu, y1 + h * v, w / 2 + .07 * s, b * .98, .12 * s, .09 * s)
        y2 = go(G2, y1 + h, w, [(.15 * s, .16 * s), (.12 * s, .3 * s), (.2 * s, .2 * s), (.14 * s, .42 * s), (.16 * s, .62 * s), (.1 * s, .5 * s)])
        with k.chi("gan"):
            for q in bon_mat(k):  # hàng gạch chạm dưới diềm
                m = 13
                for i in range(m):
                    k.hop(G3, (i - (m - 1) / 2) * w / m, y2 - .5 * s, w / 2 + .24 * s, w / m * .5, .2 * s, .14 * s, vat=0)
        with k.chat("da"):
            for sx in (1, -1):  # đá điểm góc cong vểnh
                for sz in (1, -1):
                    a = (w / 2 + .55 * s)
                    k.ong(DA, [(sx * a, y2 - .2 * s, sz * a), (sx * (a + .3 * s), y2 - .12 * s, sz * (a + .3 * s)), (sx * (a + .46 * s), y2 + .16 * s, sz * (a + .46 * s)), (sx * (a + .42 * s), y2 + .42 * s, sz * (a + .42 * s))], [.13 * s, .11 * s, .08 * s, .02 * s], 5)
        return y1, y2

    # nền và sân gạch
    with k.chat("gach-san"):
        hop(k, "#9c5a3f", 0, 0, 1.2, 14.4, .7, 16.4, vat=.04)
        hop(k, "#a3603f", 0, .7, .6, 11.6, .55, 13.0, vat=.04)
    with k.chat("da"):
        bac(k, "#9c9482", 0, 0, 11.0, 3.4, .7, 5, .32), bac(k, "#9c9482", 0, .7, 8.35, 3.0, .55, 4, .32)
    with k.chat("gach", 1.0):
        for q in bon_mat(k, 0, 0, .6):
            hop(k, G2, 0, .7, 5.72 + (.7 if q % 2 == 0 else 0), 10.8 if q % 2 == 0 else 12.2, .3, .22, vat=.03) if q else None
        y1, y2 = than(1.25, 8.0, 6.3, (-1, -.52, .52, 1), None)
        # cửa giả ba mặt
        for q in (1, 2, 3):
            with k.tai(ry=q * V2):
                for d, w, h in ((.55, 3.0, 3.5), (.95, 2.3, 3.3)):
                    hop(k, G, 0, y1, 4.0 + d / 2, w, h, d, vat=.03, chia=1.4)
                for e in (1, -1):
                    hop(k, G3, e * .82, y1, 5.02, .42, 3.0, .26, vat=.02)
                    k.hop(G3, e * .82, y1 + 3.08, 5.02, .56, .18, .36, vat=.02)
                op(k, "#7c3e27", 0, y1 + 1.45, 4.95, 1.1, 2.7, .02)
                hop(k, G2, 0, y1 + 3.2, 4.62, 3.1, .28, 1.35, vat=.03)
                with k.tai(0, y1 + 3.48, 0):
                    vom(2.7, 2.75, 4.6, .28)
                    dun(k, "#6b3724", ngon_lua(.95, 1.25), 5.0, 5.14 + .06, sau=False)
                tuong_than(0, y1 + 3.6, 5.24, .82)
        # tiền sảnh có mái vòm mũi giáo
        with k.tai(0, y1 - .72, 0):
            z0, z1 = 3.9, 7.1
            hop(k, G2, 0, -.02, (z0 + z1) / 2, 4.5, .5, z1 - z0 + .3, vat=.03)
            for e in (1, -1):
                tuong_vom(k, *(((e * 1.75, z1), (e * 1.75, z0)) if e > 0 else ((e * 1.75, z0), (e * 1.75, z1))), 3.6, day=.6, y=.45, c=G, chat="gach", oc=1.4)
                for z in (4.6, 5.6, 6.7):
                    hop(k, G3, e * 2.06, .45, z, .16, 3.4, .5, vat=.02)
            dat, ry = tuong_vom(k, (-2.05, z1 - .2), (2.05, z1 - .2), 3.6, [(2.05, 1.5, 0, 2.7, 1.5)], day=.5, y=.45, c=G, chat="gach", oc=1.2, n=8)
            for (h, r) in ((.0, .1), (.2, .26), (.4, .14)):
                hop(k, G2, 0, 3.95 + h, (z0 + z1) / 2, 4.1 + 2 * r, .2, z1 - z0 + 2 * r, vat=.03)
            P = ngon_lua(4.1, 3.0, 6)
            with k.tai(0, 4.5, 0):
                dun(k, G, P, z0, z1 - .15)
                with k.chi("gan"):
                    for z in np.arange(z0 + .5, z1 - .3, .5):  # gân mái vòm
                        dun(k, G2, ngon_lua(4.26, 3.1, 6), z, z + .14)
                vom(4.4, 3.3, z1 - .15, .22)
            # Shiva múa sáu tay trên lá nhĩ đá
            with k.chat("da"):
                with k.tai(0, 4.62, z1 + .4):
                    dun(k, "#b3a78f", ngon_lua(1.95, 2.0, 6), -.1, 0, sau=False)
                    k.ong("#cbbfa6", [(-.32, .1, .06), (-.42, .42, .1), (-.1, .62, .08), (.0, .85, .08), (.0, 1.18, .08)], [.07, .09, .11, .11, .13], 6)
                    k.ong("#cbbfa6", [(.3, .1, .06), (.42, .4, .1), (.1, .62, .08)], [.06, .09, .1], 6)
                    k.cau("#cbbfa6", 0, 1.44, .08, .12, .15, .1, muc=1), k.tien("#cbbfa6", [(1.52, .11), (1.62, .08), (1.72, .02)], 6, tam=(0, .07))
                    for e in (1, -1):
                        for u, v, a, b in ((.38, 1.05, .5, 1.35), (.42, .85, .68, 1.0), (.34, .75, .52, .55)):
                            k.ong("#cbbfa6", [(e * .1, 1.18, .08), (e * u, v, .1), (e * a, b, .1)], [.05, .045, .035], 5)
        with k.chat("da"):  # hai trụ đá khắc chữ Chăm, ngưỡng, linga
            for e in (1, -1):
                hop(k, DA, e * 1.02, y1 - .3, 7.15, .5, 3.0, .5, vat=.03)
                with k.chi("gan"):
                    for i in range(9):
                        for j in range(4):
                            op(k, "#6f6655", e * 1.02 - .15 + j * .1, y1 + .3 + i * .24, 7.4, .05 + .02 * (i * j % 3), .035 + .05 * ((i + j) % 2), .012)
            k.hop(DA, 0, y1 + 2.8, 7.12, 2.8, .3, .6, vat=.03)
        with k.chat("son"):
            tam(k, "#1b1410", 0, y1 + 1.2, 4.05, 3.0, 3.6)
        with k.chat("da"):
            k.tien("#565248", [(y1 - .25, .5), (y1 + .1, .5), (y1 + .2, .36), (y1 + .3, .24), (y1 + .9, .24), (y1 + 1.05, .14)], 10, tam=(0, 5.2))
        # các tầng trên
        y, w = y2, 8.0
        for i, (w2, h) in enumerate(((5.8, 2.7), (4.2, 1.95), (2.8, 1.3))):
            for sx in (1, -1):
                for sz in (1, -1):
                    a = w / 2 - .35 * w / 8
                    thap_goc(sx * a, y, sz * a, (1.45, 1.1, .8)[i])
            yb = y
            y1, y = than(y, w2, h, (-1, 1), None)
            for q in bon_mat(k):
                s = w2 / 5.2
                hop(k, G, 0, y1 - .3 * s, w2 / 2 + .1 * s, 1.75 * s, 1.35 * s, .6 * s, vat=.03)
                with k.tai(0, y1 + 1.0 * s, 0):
                    vom(1.95 * s, 1.75 * s, w2 / 2 + .05, .42 * s, lop=2)
                op(k, "#6b3724", 0, y1 + .55 * s, w2 / 2 + .4 * s, .8 * s, 1.0 * s, .02)
                tuong_than(0, y1 + .1 * s, w2 / 2 + .5 * s, .85 * s)
                with k.chi("gan"), k.chat("da"):  # hươu, ngỗng đá giữa mép tầng
                    for e in (1, -1):
                        k.ong(DA, [(e * w * .27, yb, w / 2 + .3 * s), (e * w * .27, yb + .3 * s, w / 2 + .42 * s), (e * w * .27, yb + .55 * s, w / 2 + .3 * s)], [.16 * s, .12 * s, .05 * s], 5)
            w = w2
        y = go(G2, y, 1.7, [(.2, .1), (.2, -.1), (.18, -.25)])
    with k.chat("da"):
        k.tien(DA, [(y, .62), (y + .16, .66), (y + .3, .46), (y + .5, .44), (y + .95, .4), (y + 1.25, .24), (y + 1.4, .04)], 10)
    k.xong(ao=1.8, dam=.75)


MAU = {"cau-rong": cau_rong, "thap-cham": thap_cham}
for ten, f in MAU.items():
    if can(ten):
        f()
xuat_bo("vn-mien-trung")
