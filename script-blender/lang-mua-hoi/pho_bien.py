"""Phố Biển Đèn Màu: khách sạn Art Deco bo góc viền đèn ống, nhà bowling ba làn, quán game thùng, chòi cứu hộ, dù biển, cầu tàu.

Chạy: python3 pho_bien.py  rồi  python3 dong_goi.py
"""
from kien_truc import bon_nuoc, cua_cuon
from pho_that import *
from mat_sau import cua_sau, ong_sau, so_sau

don_canh()
mac_dinh(mau_o={"mau": "#cfae94"}, nau="go-tron", be="voi", trang="voi", xam="be-tong", do="voi", xanh="voi", tim="voi", vang="voi", xanh_la="voi")
TRANG, XAM, GO, GO2, DEN, HONG, XANH, VANG, TIM = "#ebe5d8", "#a9a69e", "#9a7550", "#6d4c33", "#26262b", "#ee5f9c", "#45c4d4", "#efc04a", "#9a74dc"


# ===== KHỐI NHÀ BO GÓC =====
class Duong:
    """Đường viền chữ nhật bo góc, đo bằng mét chu vi u, đi từ trái sang phải khi đứng ngoài nhìn vào.

    Mặt 0 trước, 1 phải, 2 sau, 3 trái. Tường, gờ, lan can, ống đèn đều quét dọc đường này nên khít nhau ở góc cong."""
    def __init__(self, W, D, r, n=6):
        self.r, self.q, self.nua, self.dai_, self.dau, u = r, r * math.pi / 2, (D / 2, W / 2), (W - 2 * r, D - 2 * r), [], 0.0
        moc = []
        for i in range(4):
            self.dau.append(u)
            u += self.dai_[i % 2]
            moc += [u - self.dai_[i % 2]] + [u + self.q * j / n for j in range(n)]
            u += self.q
        self.L, self.moc_ = u, moc

    def giua(self, mat, s=0.0):
        return self.dau[mat] + self.dai_[mat % 2] / 2 + s

    def goc(self, i):
        return self.dau[i] + self.dai_[i % 2] + self.q / 2

    def __call__(self, u, ra=0.0):
        """(x, z, ry) tại u, cách mặt tường ra."""
        u = u % self.L
        i = max(j for j in range(4) if self.dau[j] <= u + 1e-9)
        t, L, a = u - self.dau[i], self.dai_[i % 2], i * math.pi / 2
        T, N = np.array([math.cos(a), -math.sin(a)]), np.array([math.sin(a), math.cos(a)])
        if t <= L:
            p = T * (t - L / 2) + N * (self.nua[i % 2] + ra)
        else:
            p = T * L / 2 + N * (self.nua[i % 2] - self.r)
            a += (t - L) / self.r
            p = p + np.array([math.sin(a), math.cos(a)]) * (self.r + ra)
        return p[0], p[1], a

    def chia(self, u0, u1, oc=9.0, them=()):
        m = sorted({round(v, 5) for v in [u0, u1, *them, *[a + k * self.L for a in self.moc_ for k in (-1, 0, 1)]] if u0 - 1e-6 <= v <= u1 + 1e-6})
        ra = [m[0]]
        for p, q in zip(m, m[1:]):
            if q - p > .004:
                n = max(1, math.ceil((q - p) / oc))
                ra += [p + (q - p) * (i + 1) / n for i in range(n)]
        return ra


def quet(k, d, c, mc, u0=None, u1=None, oc=9.0, kin=False):
    """Quét mặt cắt mc [(ra, y)...] dọc đường d; mc đi lên thì mặt quay ra ngoài. kin: mặt cắt khép vòng. Bỏ u0: quét trọn vòng."""
    vong = u0 is None
    us = d.chia(0, d.L, oc)[:-1] if vong else d.chia(u0, u1, oc)
    V, m, n = [], len(mc), len(us)
    for u in us:
        for ra, y in mc:
            x, z, _ = d(u, ra)
            V.append((x, y, z))
    F = [[i * m + j, (i + 1) % n * m + j, (i + 1) % n * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(n if vong else n - 1) for j in range(m if kin else m - 1)]
    if not vong and m > 2:
        F += [list(range(m)), list(range((n - 1) * m, n * m))[::-1]]
    k.them(V, F, c)


def ong_quanh(k, d, c, ra, y, r, u0=None, u1=None, canh=6):
    quet(k, d, c, [(ra - math.sin(a) * r, y - math.cos(a) * r) for a in -np.arange(canh) * TAU / canh], u0, u1, kin=True)


def nap(k, d, c, y, ra=0.0, len_=True):
    P = [d(u, ra) for u in d.chia(0, d.L)[:-1]]
    k.them([(p[0], y, p[1]) for p in P], [list(range(len(P)))[::1 if len_ else -1]], c)


def go(k, d, c, y, h, ra, u0=None, u1=None):
    """Gờ mái che nắng: mép trước vát, mặt trên hơi dốc cho ráo nước."""
    quet(k, d, c, [(-.02, y), (ra - .04, y), (ra, y + .03), (ra, y + h * .8), (ra - .03, y + h), (-.02, y + h + .03)], u0, u1)


def vach_bo(k, d, y0, cao, lo=(), c="#ffffff", o="mau", chat="vua-min", oc=1.0, sau=.18, ban=.4, mx="#3a4a52", xa=None):
    """Tường bo góc có lỗ cửa thụt; lo: (u0, u1, v0, v1). Vết mưa nhuộm theo đỉnh như `vach`.

    Bản xa: tường trơn dán ô cửa; xa: độ cao các hàng đỉnh, né gờ mái và bệ kẻo bắt bóng tối rồi loang ra cả tường."""
    S = d.giua(2)
    lo = [((u0 - S) % d.L + S, (u0 - S) % d.L + S + u1 - u0, v0, v1) for u0, u1, v0, v1 in lo]
    us = np.array(d.chia(S, S + d.L, oc, [round(v, 5) for q in lo for v in q[:2]]))
    vs = [y0]
    for v in sorted({y0 + cao, *[round(float(v), 4) for q in lo for v in q[2:]]}):
        n = max(1, math.ceil((v - vs[-1]) / oc))
        vs += [vs[-1] + (v - vs[-1]) * (i + 1) / n for i in range(n)] if v - vs[-1] > .004 else []
    vs = np.array(vs)
    m, X = len(vs), np.array([d(u) for u in us])
    U, V = np.meshgrid(us, vs, indexing="ij")
    vet = rgb.uniform(0, 1, len(us) - 1)
    vet = np.append(vet, vet[0])[:, None] ** 1.6
    b = ban * (.5 * vet * np.exp(-(y0 + cao - V) / 1.8) + .5 * (.5 + .5 * vet) * np.exp(-(V - y0) / .5) + .2 * rgb.uniform(0, 1, U.shape) ** 2)
    trong = np.zeros((len(us) - 1, m - 1), bool)
    um, vm = (us[1:] + us[:-1]) / 2, (vs[1:] + vs[:-1]) / 2
    for u0, u1, v0, v1 in lo:
        trong |= ((um > u0) & (um < u1))[:, None] & ((vm > v0) & (vm < v1))[None]
        for u in (u0, u1):
            b += ban * .45 * (np.abs(U - u) < .02) * (V <= v0 + .01) * np.exp(-(v0 - V) / .8)
    C = np.outer(1 - np.clip(b, 0, .65), mau(c)) * np.array([1, .985, .95]) ** (b.ravel()[:, None] * 4)
    with k.chat(chat), k.o(o):
        with k.chi("gan"):
            k.them(np.stack([np.repeat(X[:, 0], m), V.ravel(), np.repeat(X[:, 1], m)], 1), [[i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1] for i, j in zip(*np.nonzero(~trong))], C)
            for u0, u1, v0, v1 in lo:  # má cửa
                quet(k, d, mau(c) * .9, [(-sau, v0), (0, v0)][::-1], u0, u1)
                quet(k, d, mau(c) * .8, [(0, v1), (-sau, v1)][::-1], u0, u1)
                for u, s in ((u0, 1), (u1, -1)):
                    (x0, z0, _), (x1, z1, _) = d(u), d(u, -sau)
                    k.them([(x0, v0, z0), (x1, v0, z1), (x1, v1, z1), (x0, v1, z0)], [[0, 1, 2, 3][::s]], mau(c) * .88)
        with k.chi("xa"):
            quet(k, d, mau(c) * (1.15 - ban * .3), [(0, y) for y in xa or (y0, y0 + cao / 2, y0 + cao)], oc=4)
    with k.chat("kinh"), k.chi("xa"):
        for u0, u1, v0, v1 in lo:
            with k.o("den" if rgb.random() < .15 else "goc"):
                quet(k, d, mx, [(.07, v0), (.07, v1)], u0, u1)


def cua_bo(k, d, u0, u1, v0, v1, cot, hang=1, c=NHOM_TRANG, sau=.13, sang=.14, rem=.35, t=.055):
    """Cửa kính khung nhôm uốn theo tường cong."""
    moc = [v0, v1] if hang == 1 else [v0, v0 + (v1 - v0) * .74, v1]
    b = (u1 - u0) / cot
    with k.chi("gan"):
        for i in range(cot):
            C = mau_kinh(rem) * (1.35, 1.6, 1.75)
            for p, q in zip(moc, moc[1:]):
                us = d.chia(u0 + i * b, u0 + (i + 1) * b)
                X = [d(u, -sau) for u in us]
                with k.chat("kinh"), k.o("den" if rgb.random() < sang else "goc"):
                    k.them([(x, y, z) for x, z, _ in X for y in (p, q)], [[2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1] for j in range(len(us) - 1)], np.tile(C[1:3], (len(us), 1)))
        with k.chat("son"):
            for y in moc:
                y = min(max(y, v0 + t / 2), v1 - t / 2)
                quet(k, d, c, [(-sau, y - t / 2), (-sau + .06, y - t / 2), (-sau + .06, y + t / 2), (-sau, y + t / 2)], u0, u1)
            for i in range(cot + 1):
                x, z, a = d(min(max(u0 + i * b, u0 + t / 2), u1 - t / 2), -sau + .035)
                thanh(k, c, x, (v0 + v1) / 2, z, t, v1 - v0, .07, ry=a)


def du(k, x, z, y, r, c, c2, n=8, o1="goc", o2="goc", cao=.42):
    """Tán dù vải: võng giữa các gọng, diềm rủ, gọng sắt bên dưới."""
    for i in range(n):
        a = [(i + j / 3) * TAU / n for j in range(4)]
        P = [(x + math.cos(b) * r * t * (1 - .05 * (j in (1, 2)) * t), y - cao * t ** 1.15 - (.05 * t if j in (1, 2) else 0), z + math.sin(b) * r * t) for t in (.06, .4, .72, 1) for j, b in enumerate(a)]
        P += [(px, py - .13, pz) for px, py, pz in P[-4:]]
        F = [[s * 4 + j, s * 4 + j + 1, s * 4 + j + 5, s * 4 + j + 4] for s in range(4) for j in range(3)]
        cc = mau(c if i % 2 else c2)
        f = np.repeat([1, .97, .92, .86, .8], 4)[:, None]
        with k.o(o1 if i % 2 else o2), k.chat("vai"):
            k.them(P, F, cc * f)
            k.them(np.array(P) - (0, .012, 0), [g[::-1] for g in F], cc * .5)
        with k.chat("son"), k.chi("gan"):
            b = a[0]
            k.ong("#8d8f8c", [(x, y - .06, z), (x + math.cos(b) * r * .97, y - cao - .03, z + math.sin(b) * r * .97)], .009, 4)
            k.ong("#8d8f8c", [(x, y - cao - .25, z), (x + math.cos(b) * r * .5, y - cao * .48, z + math.sin(b) * r * .5)], .007, 4)
    with k.chat("son"):
        k.tien("#8d8f8c", [(y - .06, .03), (y, .045), (y + .03, .03), (y + .1, .012), (y + .11, 0)], 6, tam=(x, z))


def ban_du(k, x, z, c, c2, y=0.0):
    """Bàn cà phê vỉa hè có dù, hai ghế mây."""
    du(k, x, z, y + 2.55, 1.0, c, c2)
    with k.chat("son"):
        k.tru("#b9bab5", x, y + 1.25, z, .022, .022, 2.5, 6)
        k.tien("#6b6d6b", [(y, .26), (y + .05, .25), (y + .07, .05)], 9, tam=(x, z))
        k.tien("#d2cdc0", [(y + .7, .34), (y + .73, .36), (y + .74, .35)], 10, tam=(x, z))
        for s in (1, -1):
            with k.tai(x + s * .68, y, z, ry=-s * math.pi / 2), k.chi("gan"):
                for a in (1, -1):
                    k.ong(SAT, [(a * .2, 0, .2), (a * .2, .44, .2), (a * .2, .44, -.2), (a * .2, .88, -.26)], .013, 4)
                    k.ong(SAT, [(a * .2, 0, -.24), (a * .2, .44, -.2)], .013, 4)
                k.hop("#a58058", 0, .45, 0, .42, .03, .42, vat=.01).hop("#a58058", 0, .74, -.24, .4, .3, .02, rx=-.14, vat=.008)


def ban_cong(k, x, y, z, w, sau_, c=TRANG):
    """Ban công bo góc: sàn, gờ xây thấp, ba ống sắt sơn trắng kiểu mạn tàu."""
    d = Duong(w, sau_ * 2, .62, 4)
    a, b = d.dau[3] + d.dai_[1] / 2 - d.L, d.dau[1] + d.dai_[1] / 2
    with k.tai(x, 0, z):
        with k.chat("vua-min"):
            quet(k, d, c, [(-.5, y - .15), (-.05, y - .15), (0, y - .12), (0, y + .42), (-.02, y + .44), (-.1, y + .44), (-.1, y + .03)], a, b)
            nap(k, d, "#8f887b", y + .03, -.09)
            nap(k, d, tron(c, "#8a8478", .4), y - .15, -.05, False)
        with k.chat("son"):
            for h in (.62, .78, .96):
                ong_quanh(k, d, "#dcdcd6", -.05, y + h, .024 if h > .9 else .015, a, b, 5)
            for u in np.linspace(a + .1, b - .1, 7):
                px, pz, _ = d(u, -.05)
                thanh(k, "#dcdcd6", px, y + .7, pz, .03, .54, .03)


def khach_san(ten, tang, neon, neon2, kieu, bien_ten, xem):
    """Khách sạn ven biển kiểu Art Deco. kieu 0: trụ biển chữ dọc và ban công giữa; 1: tháp tròn; 2: năm trụ nhọn, ban công ôm góc."""
    k = Nha(ten)
    k.mau_san = {"mau": xem}
    k.doi = Nha.doi | {"voi": "vua-min", "vua-min": "vua-min", "vai": "son", "go-tron": "son"}
    W, D, T = 17, 12, 3.3
    H, d, z = tang * T + .6, Duong(W, D, 2.2), D / 2
    lo = []

    def mo(u, w, v0, v1, cot, hang=1, **kw):
        lo.append((u - w / 2, u + w / 2, v0, v1))
        cua_bo(k, d, u - w / 2, u + w / 2, v0, v1, cot, hang, **kw)
    for t in range(tang):
        y = .6 + t * T
        for i in range(4):  # dải kính ôm góc nhà, nét riêng của kiểu này
            if i in (0, 3) or kieu == 1:
                mo(d.goc(i), 4.7, y + (.12 if kieu == 2 and t else .6), y + 2.42, 5, 1 if t else 2, rem=.4 if t else .1)
            else:
                mo(d.goc(i), 1.5, y + .8, y + 2.3, 2)
        for s in (1, -1):
            if t == 0:
                mo(d.giua(0, s * 4.15), 2.4, .75, 3.05, 2, 2, rem=.1)
            elif kieu == 0:
                mo(d.giua(0, s * 3.55), 3.1, y + .12, y + 2.42, 3, rem=.5)
                ban_cong(k, s * 3.55, y, z, 4.1, 1.15)
            else:
                mo(d.giua(0, s * 4.1), 2.0, y + .6, y + 2.42, 2)
            for m in (1, 3):
                mo(d.giua(m, s * 1.35), 1.45, y + .8, y + 2.42, 2)
                if (t + m + s) % 3 == 0:
                    px, pz, a = d(d.giua(m, s * 2.6), 0)
                    cuc_nong(k, px, y - .3, pz, a, True)
        for i, x in enumerate((-4.4, -1.5, 1.5, 4.4)):
            if t or i != 1:
                mo(d.giua(2, x), 1.4, y + .8, y + 2.3, 2)
            if t and i % 2:
                px, pz, a = d(d.giua(2, x + 1.35), 0)
                cuc_nong(k, px, y + .3, pz, a, True)
        with k.chat("vua-min"):
            go(k, d, TRANG, y + 2.62, .15, .5)
            if t:  # hai chỉ nổi chạy quanh nhà dưới hàng cửa
                for h in (.28, .42) if kieu != 2 else (-.12,):
                    quet(k, d, TRANG, [(0, y + h), (.035, y + h), (.035, y + h + .06), (0, y + h + .06)])
        with k.chat("son"), k.o("sang"):
            ong_quanh(k, d, neon if t % 2 == 0 else neon2, .47, y + 2.84, .035, canh=5)
        if kieu == 2 and t:  # ban công ôm góc
            for i in (0, 3):
                a, b = d.goc(i) - 2.5, d.goc(i) + 2.5
                with k.chat("vua-min"):
                    quet(k, d, TRANG, [(0, y - .12), (.76, y - .12), (.8, y - .08), (.8, y + .4), (.7, y + .4), (.7, y + .04), (0, y + .04)], a, b)
                with k.chat("son"):
                    for h in (.6, .78, .96):
                        ong_quanh(k, d, "#dcdcd6", .75, y + h, .024 if h > .9 else .015, a, b, 5)
                    for u in np.linspace(a + .04, b - .04, 7):
                        px, pz, ry = d(u, .75)
                        thanh(k, "#dcdcd6", px, y + .68, pz, .03, .56, .03, ry=ry)
    # sảnh vào nhìn được vào trong
    lo.append((d.giua(0, -2.1), d.giua(0, 2.1), .16, 3.0))
    hoc(k, 0, .16, z - .1, 4.2, 2.84, 2.2, "#c9b48f", "#8a7a66", "vua-min")
    with k.chi("gan"):
        with k.chat("son"):
            k.hop("#5e4632", .3, .72, z - 1.7, 2.2, 1.1, .5, vat=.02).hop("#cfc6b4", .3, 1.29, z - 1.68, 2.35, .05, .62, vat=.01)
            for i in range(9):
                thanh(k, "#7a5c40", -.7 + i * .25, .72, z - 1.44, .1, 1.0, .02)
            thanh(k, "#7b3d33", 0, .175, z + .4, 1.5, .02, 3.6)
            for x in (-2.07, -1.0, 0, 1.0, 2.07):
                thanh(k, "#c7b07a" if abs(x) < 2 else NHOM_TRANG, x, 1.55, z - .12, .06, 2.78, .06)
            thanh(k, NHOM_TRANG, 0, 2.5, z - .12, 4.2, .06, .06)
            for x in (-.12, .12):
                k.ong("#c7b07a", [(x, 1.0, z - .05), (x, 1.5, z - .05)], .016, 5)
        with k.chat("son"), k.o("sang"):
            for x in (-1.2, 0, 1.2):
                thanh(k, "#ffe6b4", x, 2.97, z - 1.1, .5, .03, .5)
        with k.o("den"), k.chat("kinh"):
            tam(k, "#d9b77c", .3, 2.1, z - 2.28, 2.6, .9)
    vach_bo(k, d, 0, H + .55, lo, xa=(.5, H - .1, H + .3))
    with k.chat("be-tong"):
        quet(k, d, "#8a847a", [(0, 0), (.1, 0), (.1, .42), (.07, .46), (0, .46)], d.giua(0, 2.3), d.L + d.giua(0, -2.3))
        k.hop("#a39c8f", 0, .08, z + 1.35, 7.2, .16, 3.0, vat=.02)
        nap(k, d, "#97907f", H + .05, -.15)
        k.hop("#a8a294", -4.5, H + .85, -2.6, 3, 1.6, 2.4, vat=.02)  # tum thang
    with k.chat("vua-min"):
        quet(k, d, TRANG, [(-.02, H + .48), (.12, H + .48), (.14, H + .52), (.14, H + .66), (.1, H + .7), (-.22, H + .7), (-.22, H + .04)])
    may_mai(k, 4.4, H, -2.9)
    with k.chat("son"):
        thanh(k, "#5f6a68", -4.5, H + .75, -1.38, .8, 1.4, .05)
        k.ong("#a8a79c", [(-1.5, .1, -z - .07), (-1.5, H + .3, -z - .07)], .05, 5)
        thanh(k, "#5b6664", 0, 1.15, -z - .02, 1.1, 2.1, .06)
    # mái đón bo tròn, chữ đứng trên mái
    a = Duong(7, 3.4, 1.3, 5)
    with k.tai(0, 0, z + 1.3):
        with k.chat("vua-min"):
            quet(k, a, TRANG, [(-.04, 2.9), (0, 2.94), (0, 3.02)]), quet(k, a, TRANG, [(-.03, 3.02), (-.03, 3.14)]), quet(k, a, TRANG, [(0, 3.14), (0, 3.24), (-.04, 3.28), (-.3, 3.28)])
            nap(k, a, TRANG, 3.28, -.3)
            nap(k, a, "#cfc7b6", 2.9, -.04, False)
            for s in (1, -1):
                k.tien(TRANG, [(.16, .24), (.3, .23), (.34, .17), (2.6, .15), (2.68, .2), (2.8, .28), (2.92, .3)], 10, tam=(s * 2.75, 1.0))
        with k.chat("son"), k.o("sang"):
            ong_quanh(k, a, neon, .01, 3.08, .035, canh=5)
            with k.chi("gan"):
                for x in (-2, 0, 2):
                    k.tru("#ffedc8", x, 2.89, .4, .12, .12, .02, 10)
        chu(k, bien_ten if kieu else "KHÁCH SẠN", 0, 3.72, 1.35, .5, neon2, 5.6, o="sang", chat="son", day=.07)
        with k.chat("son"), k.chi("gan"):
            thanh(k, "#77797a", 0, 3.42, 1.35, 5.4, .04, .05)
    for s in (1, -1):
        chau_cay(k, s * 3.95, 0, z + .75, 1.15, 14, "#a9a08f")
        ban_du(k, s * 6.1, z + 1.75, *((TRANG, "#4f8f97"), (TRANG, "#c9a04a"), (TRANG, "#b5596a"))[kieu])
    top = H + (3.2 if kieu != 1 else 1.8)
    if kieu == 0:  # trụ biển chữ dọc
        with k.chat("vua-min"):
            for x, h, w, zz in ((0, top, 1.5, .95), (-.95, top - 1.0, .3, .7), (.95, top - 1.0, .3, .7), (-1.3, top - 2.0, .3, .5), (1.3, top - 2.0, .3, .5)):
                k.hop(TRANG, x, (3.3 + h) / 2, z + zz / 2 - .1, w, h - 3.3, zz + .2, vat=.05)
        b = (top - 4.6) / len(bien_ten)
        for i, q in enumerate(bien_ten):
            if q != " ":
                chu(k, q, 0, top - .5 - (i + .5) * b, z + .96, min(.62, b * .52), neon, .95, o="sang", chat="son", day=.06)
        with k.chat("son"), k.o("sang"):
            for s in (1, -1):
                k.ong(neon2, [(s * .68, 3.6, z + .98), (s * .68, top - .1, z + .98)], .035, 5)
            k.ong(neon2, [(-.68, top - .1, z + .98), (.68, top - .1, z + .98)], .035, 5)
    elif kieu == 1:  # tháp tròn giữa nhà, dải kính cong
        with k.tai(0, 0, z - .2):
            b = Duong(4.4, 3, 1.4, 5)
            ll = []
            for t in range(1, tang):
                y = .6 + t * T
                ll.append((b.giua(0, -1.75), b.giua(0, 1.75), y + .45, y + 2.42))
                cua_bo(k, b, *ll[-1], 5, rem=.2)
                with k.chat("vua-min"):
                    go(k, b, TRANG, y + 2.62, .13, .22)
            vach_bo(k, b, 3.3, top - 3.3, ll, ban=.3, xa=(3.6, top - 1.9, top))
            with k.chat("vua-min"):
                for i in range(3):
                    quet(k, b, TRANG, [(0, top - .5 - i * .42), (.07, top - .5 - i * .42), (.07, top - .38 - i * .42), (0, top - .38 - i * .42)])
                quet(k, b, TRANG, [(0, top - .02), (.1, top), (.1, top + .1), (-.1, top + .14)])
                nap(k, b, TRANG, top + .14, -.1)
            with k.chat("son"), k.o("sang"):
                for i in range(3):
                    ong_quanh(k, b, neon if i % 2 else neon2, .1, top - .24 - i * .42, .035, canh=5)
    else:  # năm trụ nhọn chạy suốt mặt nhà
        for i in range(-2, 3):
            h = top - abs(i) * .85
            with k.chat("vua-min"):
                k.hop(TRANG, i * .82, (3.3 + h) / 2, z + .2, .3, h - 3.3, .7 - abs(i) * .1, vat=.04)
                k.hop(TRANG, i * .82, h + .1, z + .2, .16, .3, .4, vat=.03)
                if i < 2:
                    k.hop("#ffffff", i * .82 + .41, (H + .7 + H - .6) / 2, z + .04, .52, 1.3, .2, vat=.02)
            with k.chat("son"), k.o("sang"):
                k.ong(neon if i % 2 == 0 else neon2, [(i * .82, 3.6, z + .58 - abs(i) * .05), (i * .82, h - .1, z + .58 - abs(i) * .05)], .03, 5)
            if i < 2:
                for t in range(1, tang):
                    o_cua(k, i * .82 + .41, .6 + t * T + 1.4, z + .14, .5, 2.2, cot=1, hang=2, gon=True)
    nhe_xong(k, tia=10, xa=4200)


khach_san("ks-bien-a", 3, HONG, XANH, 0, "SÓNG BIỂN", "#dfae97")
khach_san("ks-bien-b", 4, XANH, VANG, 1, "HẢI ÂU", "#a5c6ba")
khach_san("ks-bien-c", 5, TIM, HONG, 2, "BÌNH MINH", "#e4d5ae")


# ===== NHÀ PHỐ BIỂN: tiệm cà phê và tiệm kem dưới nhà, 11 x 9 =====
k = Nha("nha-pho-bien")
k.mau_san = {"mau": "#d9c3a0"}
k.doi = Nha.doi | {"voi": "vua-min", "vua-min": "vua-min", "go-tron": "son"}
d, z, lo = Duong(11, 9, 1.2), 4.5, []
hoc(k, -2.75, .14, z - .12, 3.7, 2.5, 1.9, "#c3a985", "#8a6f55", "vua-min")
lo.append((d.giua(0, -4.6), d.giua(0, -.9), .14, 2.64))
with k.chi("gan"):
    with k.chat("son"):  # quầy cà phê, kệ ly
        k.hop("#6b4c34", -3.2, .66, z - 1.05, 2.2, 1.04, .5, vat=.015).hop("#d8d0c0", -3.2, 1.2, z - 1.02, 2.34, .05, .62, vat=.01)
        k.hop("#a9aba9", -3.7, 1.42, z - 1.1, .6, .4, .4, vat=.03).hop("#2f3234", -3.7, 1.36, z - .89, .44, .12, .03)
        for y in (1.62, 2.0):
            thanh(k, "#7a5a3f", -2.9, y, z - 1.9, 2.6, .04, .26)
            for i in range(9):
                k.tru(("#d9d3c4", "#8f4b3c", "#4f7f86")[i % 3], -4.05 + i * .28, y + .1, z - 1.88, .05, .04, .16, 6)
        for x in (-4.57, -.93):
            thanh(k, "#4d5e5f", x, 1.39, z - .1, .06, 2.5, .08)
    with k.chat("son"), k.o("sang"):
        for x in (-3.8, -2.7, -1.6):
            k.tru("#ffe3ac", x, 2.3, z - .8, .1, .16, .14, 10)
for x, w, y0, y1, n in ((2.05, 1.05, .14, 2.64, 1), (3.95, 2.3, .5, 2.64, 2)):
    lo.append((d.giua(0, x - w / 2), d.giua(0, x + w / 2), y0, y1))
    cua_bo(k, d, *lo[-1], n, 2, c="#4d5e5f", rem=0, sang=1)
for x in (-3.9, -1.3, 1.3, 3.9):
    lo.append((d.giua(0, x - .75), d.giua(0, x + .75), 4.0 if abs(x) > 2 else 3.6, 5.75))
    cua_bo(k, d, *lo[-1], 2, 2)
    lo.append((d.giua(2, x - .6), d.giua(2, x + .6), 4.1, 5.6))
    cua_bo(k, d, *lo[-1], 2)
for m in (1, 3):
    for s in (-1.7, 1.7):
        for y in (1.1, 4.1):
            lo.append((d.giua(m, s - .6), d.giua(m, s + .6), y, y + 1.5))
            cua_bo(k, d, *lo[-1], 2)
    x, zz, a = d(d.giua(m), 0)
    cuc_nong(k, x, 4.2, zz, a)
vach_bo(k, d, 0, 6.6, lo, xa=(.4, 5.95, 6.25))
ban_cong(k, 0, 3.5, z, 4.6, .95)
with k.chat("vua-min"):
    go(k, d, TRANG, 5.95, .13, .42)
    for y in (3.18, 3.3):
        quet(k, d, TRANG, [(0, y), (.04, y), (.04, y + .06), (0, y + .06)])
    quet(k, d, TRANG, [(-.02, 6.58), (.14, 6.58), (.18, 6.62), (.18, 6.8), (.14, 6.84), (-.2, 6.84), (-.2, 6.3)])
    for i, h in ((0, .95), (-1, .6), (1, .6), (-2, .3), (2, .3)):  # trán nhà giật cấp
        k.hop(TRANG, i * .75, 6.8 + h / 2, z + .02, .72, h, .3, vat=.03)
with k.chat("be-tong"):
    quet(k, d, "#8a847a", [(0, 0), (.09, 0), (.09, .3), (0, .34)], d.giua(0, 4.0), d.L + d.giua(0, -4.62))
    k.hop("#a39c8f", 0, .06, z + .55, 9.6, .12, 1.3, vat=.015)
    nap(k, d, "#97907f", 6.35, -.15)
with k.chat("son"):
    with k.o("sang"):
        ong_quanh(k, d, XANH, .4, 6.15, .035, canh=5)
    k.ong("#a8a79c", [(-3, .1, -z - .07), (-3, 6.5, -z - .07)], .05, 5)
    thanh(k, "#5b6664", 0, 1.1, -z - .02, 1.0, 2.1, .06)
with k.tai(-2.75, .38, 0):
    bat_che(k, z, 4.2, "#c8697f", "#e6dfd2")
with k.tai(3.1, .38, 0):
    bat_che(k, z, 4.0, "#4f949b", "#e6dfd2")
bien(k, "CÀ PHÊ BIỂN", -2.75, 3.12, z + .12, 3.9, .5, "#5a3a2c")
bien(k, "KEM DỪA", 3.1, 3.12, z + .12, 3.2, .5, "#2f7079")
bon_nuoc(k, 2.6, 6.35, -2.2)
for x in (-4.95, 4.95):
    chau_cay(k, x, 0, z + .75, .9, 12, "#a9a08f")
nhe_xong(k, tia=10)

# ===== NHÀ BOWLING: 13 x 26, cửa mở ở +z, sàn cao .2; ba làn dọc trục z =====
k = Nha("nha-bowling")
k.mau_san = {"mau": "#a8a9a6"}
k.doi = Nha.doi | {"be-tong": "son", "vua-min": "son", "voi": "son"}
SAC = (HONG, XANH, VANG)
with k.o("am"):
    with k.chat("son"):
        k.hop("#3b3745", 0, .06, 0, 13.4, .16, 26.4, vat=.01, chia=2.6)
        for s in (-1, 1):  # vách trong sơn tối, có nẹp và gờ chân tường
            k.hop("#423d50", s * 6.58, 2.4, 0, .26, 4.6, 26, vat=.01, chia=2.2)
            k.hop("#25232b", s * 6.43, .3, 0, .05, .3, 26, vat=.01)
            for i in range(9):
                thanh(k, "#55506a", s * 6.43, 2.5, -12 + i * 3, .05, 4.1, .12)
        k.hop("#342f42", 0, 2.4, -12.9, 13.4, 4.6, .3, vat=.01, chia=2.2)
    with k.chat("go-tron"):
        for i in range(16):  # khu đứng ném lát gỗ
            k.hop(("#b08b60", "#a98359", "#b89468")[i * 7 % 3], -6 + i * .8, .165, 9.6, .795, .09, 6.6, vat=.004, chia=3)
with k.chat("ton"):  # vỏ ngoài bọc tôn
    for s in (-1, 1):
        k.hop("#c0c3c0", s * 6.74, 2.42, 0, .05, 4.7, 26.2, vat=.005, chia=3)
    k.hop("#c0c3c0", 0, 2.42, -13.08, 13.4, 4.7, .05, vat=.005, chia=3)
for i in range(3):
    x = -4 + i * 4
    with k.o("am"), k.chat("go-tron"):
        for j in range(8):
            k.hop(("#c6a06a", "#bd955f", "#cda974", "#c19a64")[(j * 3 + i) % 4], x - .5425 + j * .155, .17, -2.7, .153, .1, 18.4, vat=.002, chia=4.6)
    with k.chat("son"):
        for s in (-1, 1):  # máng lòng cong, mép ngoài gắn đèn
            r = [(-.15, .222), (-.13, .15), (-.06, .125), (.06, .125), (.13, .15), (.15, .222)]
            for (a, ya), (b, yb) in zip(r, r[1:]):
                k.them([(x + s * .78 + a, ya, 6.5), (x + s * .78 + b, yb, 6.5), (x + s * .78 + b, yb, -11.9), (x + s * .78 + a, ya, -11.9)], [[0, 1, 2, 3]], "#3b3a42")
            thanh(k, "#5b5866", x + s * 1.0, .19, -2.7, .12, .1, 18.4)
            with k.o("sang"):
                k.hop(SAC[i], x + s * 1.0, .25, -2.7, .05, .03, 18.4, vat=.01, chia=6)
        for q in range(-3, 4):
            k.them([(x + q * .15 - .03, .2235, 2.1 - (3 - abs(q)) * .25), (x + q * .15 + .03, .2235, 2.1 - (3 - abs(q)) * .25), (x + q * .15, .2235, 1.8 - (3 - abs(q)) * .25)], [(0, 1, 2)], "#4a3428")
        for q in range(-2, 3):
            k.tru("#4a3428", x + q * .2, .2225, 5.2, .02, .02, .003, 6)
        thanh(k, "#3a2c24", x, .2215, 6.45, 1.24, .004, .05)
        with k.o("am"):  # tấm che máy xếp ky, hộc ky tối
            k.hop(("#7d4a63", "#3f6a73", "#8a7440")[i], x, 1.95, -11.0, 3.7, 1.7, .16, vat=.02)
            k.hop("#1f1e24", x, .66, -12.3, 1.9, .9, .8, vat=.01)
        for s in (-1, 1):
            k.hop("#8f9092", x + s * 1.85, 1.4, -11, .1, 2.6, .24, vat=.01)
        with k.o("sang"):
            thanh(k, SAC[i], x, 1.12, -10.9, 3.6, .05, .05)
    chu(k, f"LÀN {i + 1}", x, 2.0, -10.915, .62, "#efe7d2", 3, o="sang", chat="son")
    # màn tính điểm treo trần
    with k.chat("son"):
        k.hop(DEN, x, 3.75, 6.2, 1.7, .95, .09, vat=.02)
        thanh(k, SAT, x, 4.45, 6.2, .05, .5, .05)
        with k.o("sang"):
            tam(k, "#2d4a63", x, 3.75, 6.25, 1.58, .83)
            for r in range(3):
                for q in range(6):
                    tam(k, "#8fb4c2" if (r + q) % 4 else VANG, x - .62 + q * .25, 3.95 - r * .22, 6.253, .19, .14)
with k.o("mau"), k.chat("ton"):
    k.hop("#ffffff", 0, 5.0, 0, 13.8, .7, 26.8, vat=.03, chia=3)
with k.chat("son"):
    for i in range(8):  # vì kèo thép dưới trần
        thanh(k, "#4c4a55", 0, 4.52, -11 + i * 3.2, 13, .2, .1)
    for i in range(14):  # gân tôn trên mái
        thanh(k, "#b9bbb8", -6.5 + i, 5.37, 0, .08, .05, 26.6)
    k.hop("#2d2a38", 0, 5.9, 13.2, 11.4, 1.6, .3, vat=.02)
    k.hop("#8f9092", 0, 6.72, 13.2, 11.6, .08, .4, vat=.01).hop("#8f9092", 0, 5.08, 13.2, 11.6, .08, .4, vat=.01)
    with k.o("sang"):
        for y, c in ((5.18, HONG), (6.6, XANH)):
            k.ong(c, [(-5.6, y, 13.4), (5.6, y, 13.4)], .035, 5)
        for i in range(3):
            thanh(k, "#fff0c8", -4 + i * 4, 4.6, 9, 1.6, .06, 1.0)
            for zz in (-8, -3, 2):
                thanh(k, "#e8dcc4", -4 + i * 4, 4.4, zz, .12, .05, 1.6)
chu(k, "BOWLING", -1.0, 5.9, 13.36, .9, "#ffd98a", 7.6, o="sang", chat="son", day=.08)
with k.chat("son"):
    k.tien("#ece8de", [(5.25, .1), (5.34, .16), (5.52, .19), (5.75, .15), (5.95, .09), (6.1, .085), (6.25, .115), (6.36, .1), (6.45, .03)], 10, tam=(4.3, 13.5))
    k.tien("#b3332f", [(5.97, .096), (6.04, .092)], 10, tam=(4.3, 13.5))
    for s in (-1, 1):  # cột cửa
        k.hop("#55506a", s * 6.55, 2.4, 13.02, .34, 4.7, .3, vat=.02)
    for i in range(2):  # máy trả bóng
        x = -2 + i * 4
        k.hop("#45434d", x, .48, 8.2, .62, .56, 1.8, vat=.06).hop("#77787c", x, .79, 8.2, .82, .07, 1.95, vat=.03).hop(DEN, x, .83, 8.2, .56, .03, 1.7, vat=.01)
        k.tien("#45434d", [(.2, .36), (.95, .33), (1.1, .24), (1.14, .1)], 10, tam=(x, 7.15))
        for s in (-1, 1):
            k.ong("#b9bbbc", [(x + s * .3, .9, 7.35), (x + s * .3, .9, 9.1)], .02, 5)
        for j, c in enumerate(("#a34268", "#2f7f8d", "#b8892f", "#3f7f4d")):
            k.cau(c, x, .94, 7.6 + j * .36, .108, .108, .108, 2)
    for s in (-1, 1):  # ghế nệm dài và bàn nước
        c = "#a34f5e" if s > 0 else "#3f7681"
        k.hop("#2f2d35", s * 5.45, .32, 11.4, 1.0, .2, 2.4, vat=.02)
        for j in range(3):
            k.hop(c, s * 5.4, .52, 10.6 + j * .8, .98, .2, .77, vat=.05).hop(c, s * 6.0, 1.0, 10.6 + j * .8, .24, .82, .77, vat=.05)
        k.tru("#8f9092", s * 4.2, .5, 11.4, .04, .05, .6, 6).tru("#c9c2b2", s * 4.2, .82, 11.4, .42, .42, .04, 14).tru("#8f9092", s * 4.2, .22, 11.4, .26, .28, .04, 10)
# lưng nhà
cua_sau(k, 1.2, 0, -13.12, 1.9, 2.2, c="#4c5256", chat="son", canh="#6b7478", so_canh=2, bac="#8f8b82")
for x in (-4, 4.8):
    so_sau(k, x, 3.3, -13.12, 1.5, .7, "song", c="#7b8488", chat="son", nguong="#7b8488")
for x in (-6.3, 6.3):
    ong_sau(k, x, -13.12, .1, 4.4, chat="son")
nhe_xong(k, tia=8)

k = Khoi("ky-bowling")
with k.chat("men"):
    k.tien("#ece8dd", [(0, .026), (.004, .0285), (.02, .0315), (.06, .045), (.09, .0555), (.114, .0605), (.14, .0585), (.17, .05), (.2, .038), (.225, .0275), (.25, .0235), (.27, .024), (.3, .029), (.325, .0322), (.345, .0318), (.363, .0265), (.375, .016), (.38, 0)], 8)
    k.tien("#a82a28", [(.232, .0268), (.238, .0258), (.244, .025)], 8, dau=False).tien("#a82a28", [(.256, .0242), (.262, .0243), (.268, .0246)], 8, dau=False)
with k.chat("nhua"):
    k.tien("#5a5650", [(-.0, .0275), (.003, .029)], 8)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("bong-bowling")  # tâm ở gốc
k.mau_san = {"mau": "#27507a"}
with k.o("mau"), k.chat("men"):
    k.cau("#ffffff", 0, 0, 0, .108, .108, .108, 3)
with k.chat("phang"):
    for x, z, r in ((-.017, .012, .0105), (.017, .012, .0105), (0, -.03, .0125)):
        k.tru("#0b0b0d", x, .1045, z, r, r, .0065, 10)
k.xong(dam=0, tia=1, dat=False, xa=300)

# ===== QUÁN GAME THÙNG: 14 x 10, cửa mở ở +z =====
k = Nha("quan-game")
k.mau_san = {"mau": "#8f8a96"}
k.doi = Nha.doi | {"be-tong": "son", "vua-min": "son", "voi": "son"}
with k.o("am"):
    with k.chat("son"):
        k.hop("#2f2b3a", 0, .06, 0, 14.4, .16, 10.4, vat=.01, chia=2)
        for i in range(14):  # thảm trải sàn từng ô
            for j in range(10):
                h = (i * 5 + j * 3 + i * j) % 7
                k.hop(("#3d3850", "#393449", "#443e59", "#3d3850", "#4b3f5c", "#35425a", "#3d3850")[h], -6.5 + i, .141, -4.5 + j, .99, .012, .99, vat=.004, chia=2)
        k.hop("#443d58", 0, 2.3, -5.05, 14.2, 4.4, .3, vat=.01, chia=1.8)
        for s in (-1, 1):
            k.hop("#3e3852", s * 7.02, 2.3, 0, .26, 4.4, 10.2, vat=.01, chia=1.8)
            k.hop("#211f28", s * 6.87, .28, 0, .05, .3, 9.9, vat=.01)
            for i in range(5):
                thanh(k, "#57506d", s * 6.88, 2.3, -4 + i * 2, .04, 4.0, .1)
        k.hop("#211f28", 0, .28, -4.88, 13.8, .3, .05, vat=.01)
with k.chat("gach"):  # vỏ ngoài xây gạch
    for s in (-1, 1):
        k.hop("#8a5b48", s * 7.17, 2.3, 0, .06, 4.42, 10.3, vat=.005, chia=1.6)
    k.hop("#8a5b48", 0, 2.3, -5.22, 14.3, 4.42, .06, vat=.005, chia=1.6)
with k.chat("son"):
    with k.o("sang"):
        for s in (-1, 1):
            for y, c in ((1.2, TIM), (2.8, HONG)):
                k.ong(c, [(s * 6.84, y, -4.8), (s * 6.84, y, 4.9)], .03, 5)
        for y, c in ((2.0, TIM), (3.6, HONG)):
            k.ong(c, [(-6.8, y, -4.84), (6.8, y, -4.84)], .03, 5)
        for x in (-4, 0, 4):
            thanh(k, "#d9d0ea", x, 4.4, 0, 1.4, .05, 1.4)
    for x in (-4, 0, 4):
        k.hop("#2a2733", x, 4.44, 0, 1.6, .08, 1.6, vat=.01)
    for i in range(3):
        thanh(k, "#2a2733", 0, 4.4, -3.4 + i * 3.4, 13.8, .12, .1)
with k.o("mau"), k.chat("be-tong"):
    k.hop("#ffffff", 0, 4.75, 0, 14.8, .6, 10.8, vat=.03, chia=2)
with k.chat("son"):
    for s in (-1, 1):
        k.hop("#57506d", s * 6.95, 2.3, 5.12, .5, 4.4, .24, vat=.02)
        thanh(k, "#8f9092", 0, 5.8 + s * .87, 5.2, 11.2, .07, .4)
    k.hop("#2a2536", 0, 5.8, 5.2, 11, 1.7, .3, vat=.02)
    with k.o("sang"):
        for y, c in ((5.06, VANG), (6.54, HONG)):
            k.ong(c, [(-5.4, y, 5.38), (5.4, y, 5.38)], .035, 5)
        for x, y, c in ((-3, 0, HONG), (-2, 0, HONG), (-2, 1, HONG), (-1, 1, HONG), (1.4, 0, XANH), (2.4, 0, XANH), (3.4, 0, XANH), (2.4, 1, XANH)):
            k.hop(tron(c, "#6b6a72", .25), x, 7.4 + y, 5.2, .9, .9, .5, vat=.05)
            k.hop(c, x, 7.4 + y, 5.455, .62, .62, .02, vat=.01)
    for x in (-3, -2, 1.4, 3.4):
        thanh(k, SAT, x, 6.9, 5.2, .06, .3, .06)
chu(k, "GAME THÙNG", 0, 5.78, 5.36, .84, "#ffd98a", 8.6, o="sang", chat="son", day=.08)
may_mai(k, 3.4, 5.05, -2.6)
# lưng nhà
cua_sau(k, 3.4, 0, -5.25, 1.1, 2.15, c="#3b3f44", chat="son", canh="#58606a", bac="#8f8b82")
for x in (-4.6, -1.2):
    so_sau(k, x, 2.7, -5.25, 1.3, .8, "song", c="#4c5256", chat="son")
ong_sau(k, 6.6, -5.25, .1, 4.3, chat="son")
nhe_xong(k, tia=8)

# ===== TỦ GAME ĐỨNG: màn hình hướng +z ở (0, 1.42, .16) =====
k = Khoi("may-game")
k.mau_san = {"mau": "#d8d0c0"}
pr = [(-.42, 0), (.42, 0), (.42, .85), (.55, .98), (.2, 1.08), (.08, 1.7), (.34, 1.78), (.3, 2.05), (-.42, 2.05)]
bo = [(-.42, .02), (.42, .02), (.42, .84), (.56, .95), (.565, 1.02), (.4, 1.1), (.28, 1.2), (.22, 1.68), (.36, 1.76), (.33, 2.06), (-.42, 2.06)]  # má tủ nhô khỏi mặt màn hình
tam_giac = [(0, 1, 2), (0, 2, 5), (2, 3, 4), (2, 4, 5), (0, 5, 6), (0, 6, 7), (0, 7, 10), (7, 9, 10), (7, 8, 9)]
for s in (-1, 1):
    with k.chat("son"):
        k.them([(s * .372, y, z) for z, y in bo], [f if s > 0 else f[::-1] for f in tam_giac], "#2a2832")  # mặt trong má tủ
        with k.o("mau"):
            k.them([(s * .4, y, z) for z, y in bo], [f[::-1] if s > 0 else f for f in tam_giac], "#ffffff")
        # sọc trang trí chéo bên hông
        for j, c in enumerate(("#d9a53c", "#c4533f", "#39444f")):
            q = [(-.42, .5 + j * .13), (.42, .2 + j * .13), (.42, .31 + j * .13), (-.42, .61 + j * .13)]
            k.them([(s * .4015, y, z) for z, y in q], [[3, 2, 1, 0] if s > 0 else [0, 1, 2, 3]], c)
    with k.chat("nhua"):  # nẹp nhựa chữ T bịt mép
        k.ong("#1c1c20", [(s * .386, y, z) for z, y in bo[1:] + bo[:1]], .0135, 4)
with k.chat("son"):
    for i, ((z0, y0), (z1, y1)) in enumerate(zip(pr, pr[1:] + pr[:1])):
        if i not in (4, 6):
            k.them([(-.38, y0, z0), (.38, y0, z0), (.38, y1, z1), (-.38, y1, z1)], [(0, 1, 2, 3)], "#26252c" if i != 3 else "#33323b")
    k.hop("#1d1d22", 0, .46, .425, .5, .6, .02, vat=.006).hop("#8f9092", 0, .6, .437, .3, .24, .012, vat=.004)
    for s in (-1, 1):
        k.hop("#17171a", s * .07, .62, .444, .045, .07, .01, vat=.003)
        with k.o("sang"):
            thanh(k, "#d8644a", s * .07, .6, .4505, .012, .03, .004)
    for i in range(5):
        thanh(k, "#8f9092", 0, .24 + i * .02, .437, .3, .008, .006)
with k.chat("nhua"):
    a = -math.atan2(.12, .62)
    k.them([(-.38, 1.08, .2), (.38, 1.08, .2), (.38, 1.7, .08), (-.38, 1.7, .08)], [(0, 1, 2, 3)], "#141417")
    with k.tai(0, 1.39, .14, rx=a):  # viền màn hình
        for s in (-1, 1):
            k.hop("#222228", s * .345, 0, .012, .07, .6, .03, vat=.008).hop("#222228", 0, s * .275, .012, .62, .05, .03, vat=.008)
with k.chat("kinh"), k.o("sang"):
    with k.tai(0, 1.39, .14, rx=a):
        tam(k, np.array([mau("#17324a"), mau("#17324a"), mau("#2f5f83"), mau("#2f5f83")]), 0, 0, .006, .62, .5)
    tam(k, "#e2b65a", 0, 1.915, .335, .74, .24, 0, -.147)
with k.tai(0, 1.915, .342, rx=-.147):
    chu(k, "SIÊU SAO", 0, 0, 0, .11, "#7a2430", .6, o="goc", chat="son")
with k.chat("nhua"):
    for s, c in ((-1, "#b8302c"), (1, "#2c5fa3")):  # hai bộ cần và nút
        b = math.atan2(.1, .35)
        with k.tai(s * .19, 1.035, .38, rx=b):
            k.tru("#1b1b1f", -.09, .012, .0, .03, .034, .01, 10)
            k.tru("#a9abad", -.09, .05, .0, .006, .006, .09, 6).cau(c, -.09, .105, .0, .02, .02, .02, 2)
            for i in range(6):
                k.tien((c, "#d8d3c6", "#d2a02f")[i % 3], [(.004, .0165), (.014, .0155), (.018, .011), (.018, 0)], 6, tam=(.0 + (i % 3) * .042, -.022 + (i // 3) * .045))
k.xong(dam=.2, tia=1)

# ===== CHÒI CỨU HỘ =====
k = Khoi("choi-cuu-ho")
k.mau_san = {"mau": "#93b8b6"}
with k.chat("go-tron"):
    for sx in (-1, 1):
        for sz in (-1, 1):
            k.ong("#b9b2a2", [(sx * 1.35, -.05, sz * 1.35), (sx * 1.02, 1.8, sz * 1.02)], .085, 7)
        for a, b in (((-1.28, .35), (1.08, 1.6)), ((1.28, .35), (-1.08, 1.6))):
            k.ong("#aaa292", [(sx * (1.31 - .1 * a[1]), a[1], a[0]), (sx * (1.31 - .1 * b[1]), b[1], b[0])], .035, 5)
    for z in (-1.0, 1.0):
        k.hop("#a09784", 0, 1.8, z, 3.3, .16, .1, vat=.01)
    for i in range(20):
        k.hop("#b3a78e", -1.615 + i * .17, 1.93, 0, .163, .05, 3.4, vat=.006, chia=2, lech=.12)
with k.o("mau"), k.chat("go-tron"):  # vách ốp ván chồng mí
    for i in range(13):
        y = 2.03 + i * .155
        for s in (-1, 1):
            k.hop("#f1efe9", s * 1.04, y + .07, -.3, .03, .165, 2.06, rz=-s * .09, vat=.006, chia=3, lech=.07)
            if not (4 <= i <= 9):
                k.hop("#f1efe9", 0, y + .07, .72, 2.06, .165, .03, rx=.09, vat=.006, chia=3, lech=.07)
            else:
                k.hop("#f1efe9", s * .91, y + .07, .72, .24, .165, .03, rx=.09, vat=.006, lech=.07)
        k.hop("#f1efe9", 0, y + .07, -1.32, 2.06, .165, .03, rx=-.09, vat=.006, chia=3, lech=.07)
with k.chat("go-tron"):
    for sx in (-1, 1):
        for z in (-1.31, .71):
            k.hop("#dcd8cc", sx * 1.04, 3.03, z, .09, 2.04, .09, vat=.008)
    k.hop("#dcd8cc", 0, 2.6, .75, 1.72, .07, .16, vat=.01)
    with k.tai(0, 3.58, .76, rx=-1.05):  # cánh chớp chống lên
        for i in range(7):
            k.hop("#c0694e", 0, -.08 - i * .125, 0, 1.6, .115, .025, vat=.005, lech=.08)
        for s in (-1, 1):
            k.hop("#a9583f", s * .7, -.46, -.03, .07, .84, .03, vat=.005)
    for s in (-1, 1):  # lan can, thang
        for z in (1.6, 0, -1.6):
            k.hop("#dcd8cc", s * 1.62, 2.38, z, .07, .86, .07, vat=.008)
        for y in (2.42, 2.78):
            k.hop("#dcd8cc", s * 1.62, y, 0, .05, .08, 3.3, vat=.008, chia=2)
        k.ong("#a58d6b", [(s * .45, 0, 3.4), (s * .45, 1.94, 1.68)], .045, 6)
        k.ong("#c5bfae", [(s * .5, .85, 3.35), (s * .5, 2.75, 1.66)], .025, 5)
        k.ong("#c5bfae", [(s * .5, .16, 3.25), (s * .5, .85, 3.35)], .025, 5)
    for i in range(6):
        k.hop("#a58d6b", 0, .27 + i * .3, 3.16 - i * .266, .94, .045, .2, vat=.008, lech=.1)
with k.chat("nhua"):
    tam(k, "#20242a", 0, 3.06, .6, 1.6, .9), tam(k, "#33302c", 0, 3.06, .55, 1.8, 1.1)
with k.chat("ton"):  # mái tôn bốn dốc
    for lop, (y, a, b, h, c) in enumerate(((4.06, 1.45, .72, .36, "#b5553f"), (4.4, .85, 0, .34, "#b5553f"))):
        for m in range(4):
            with k.tai(0, 0, -.1, ry=m * math.pi / 2):
                A, B = [(-a, y, a), (a, y, a), (b, y + h, b), (-b, y + h, b)], [(-a, y - .03, a), (a, y - .03, a), (b, y + h - .03, b), (-b, y + h - .03, b)]
                k.them(A, [[0, 1, 2, 3]], c)
                k.them(B, [[3, 2, 1, 0]], "#7d6a58")
                k.hop("#8f4331", 0, y - .02, a, a * 2, .1, .03, vat=.006)
    k.ong("#8f4331", [(0, 4.7, -.1), (0, 4.8, -.1)], .06, 6)
with k.chat("son"):
    k.ong("#c4c6c4", [(1.15, 3.95, -1), (1.15, 5.7, -1)], .025, 6)
    q = np.linspace(0, 1, 7)
    V = [(1.17 + .95 * t, 5.62 - .06 * t - v * .52 * (1 - .15 * t), -1 + .09 * math.sin(t * 6 + v)) for t in q for v in (0, .5, 1)]
    F = [[i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3] for i in range(6) for j in range(2)]
    C = np.array([mau("#b7332c") if v < .5 else mau("#d9b13c") for t in q for v in (0, .5, 1)])
    k.them(V, F, C), k.them(V, [f[::-1] for f in F], C)
    for s in (0, 1, 2, 3):  # phao tròn treo vách phải
        a = [s * math.pi / 2 + j * math.pi / 8 for j in range(5)]
        k.ong("#c8452f" if s % 2 else "#e4dfd2", [(1.12, 3.0 + math.sin(b) * .29, -.3 - math.cos(b) * .29) for b in a], .065, 7)
chu(k, "CỨU HỘ", 0, 2.36, .775, .2, "#b7332c", 1.6, o="goc", chat="son")
k.xong(dam=.25, tia=3)

# ===== DÙ BIỂN VÀ HAI GHẾ NẰM =====
k = Khoi("du-bien")
k.mau_san = {"mau": "#3d7e88"}
du(k, 0, 0, 2.62, 1.5, "#ffffff", "#efe9dc", 10, o1="mau", o2="goc", cao=.5)
with k.chat("go-tron"):
    k.tru("#b08a5e", 0, 1.3, 0, .024, .026, 2.6, 8)
    for s in (-1, 1):
        x = s * .95
        for a in (-1, 1):
            k.hop("#96734c", x + a * .3, .27, .3, .045, .07, 1.36, vat=.008)
            for z in (-.3, .88):
                k.hop("#96734c", x + a * .29, .13, z, .05, .26, .05, vat=.006)
        for i in range(9):
            k.hop("#a37d54", x, .315, -.3 + i * .15, .6, .02, .11, vat=.005, lech=.12)
        with k.tai(x, .32, -.36, rx=.75):  # lưng ghế ngả
            for a in (-1, 1):
                k.hop("#96734c", a * .29, 0, -.38, .045, .05, .82, vat=.006)
            for i in range(5):
                k.hop("#a37d54", 0, .025, -.08 - i * .16, .6, .02, .11, vat=.005, lech=.12)
        k.ong("#96734c", [(x, .66, -.72), (x, .2, -.86), (x, .02, -.9)], .022, 5)
with k.o("mau"), k.chat("vai"):  # nệm may ô
    for s in (-1, 1):
        for i in range(3):
            k.hop("#f4f2ec", s * .95, .365, -.12 + i * .43, .58, .075, .425, vat=.03)
        with k.tai(s * .95, .32, -.36, rx=.75):
            for i in range(2):
                k.hop("#f4f2ec", 0, .075, -.24 - i * .38, .58, .075, .375, vat=.03)
with k.chat("vai"):
    for s in (-1, 1):
        with k.tai(s * .95, .32, -.36, rx=.75):
            k.hop("#c9b28c", 0, .15, -.68, .42, .09, .22, vat=.04)
    k.hop("#7fa3a6", .95, .408, .78, .5, .02, .3, vat=.006)
with k.chat("be-tong"):
    k.tien("#a9a294", [(0, .24), (.06, .24), (.09, .21), (.1, .04)], 9)
k.xong(dam=.2, tia=2)

# ===== MỘT ĐOẠN CẦU TÀU 10 M theo trục x, mặt sàn y = 0 =====
k = Khoi("cau-tau-bien")
with k.chat("go-tron"):
    for i in range(34):
        k.hop(("#9c8a72", "#8f7d66", "#a8957a", "#94836e")[(i * 5) % 4], -4.855 + i * .2942, -.045, rng.uniform(-.03, .03), .28, .09, 5.55, vat=.01, chia=2.8, lech=.1)
    for s in (-1, 0, 1):
        k.hop("#73614e", 0, -.22, s * 2.2, 10, .26, .2, vat=.015, chia=2)
    for x in (-3.5, 1.5):
        for z in (-.16, .16):
            k.hop("#73614e", x + z, -.46, 0, .1, .26, 5.3, vat=.012, chia=2.6)
        for s in (-1, 1):
            k.ong("#6a5a49", [(x, -5.1, s * 2.2), (x, -3.2, s * 2.2), (x, -2.9, s * 2.2), (x, -.1, s * 2.2)], [.2, .195, .19, .18], 8, c2="#7d6c58")
            k.tien("#57523f", [(-4.6, .199), (-4.2, .212), (-3.6, .206), (-3.2, .192)], 8, dau=False, tam=(x, s * 2.2))  # hà bám ngang mực nước
            k.ong("#6a5a49", [(x + .2, -3.0, s * 2.15), (x + .2, -.6, -s * 2.15)], .055, 5) if s > 0 else k.ong("#6a5a49", [(x - .2, -3.0, s * 2.15), (x - .2, -.6, -s * 2.15)], .055, 5)
    for s in (-1, 1):
        for x in (-4.9, -2.5, 0, 2.5):
            k.hop("#d5d0c3", x, .5, s * 2.7, .11, 1.16, .11, vat=.01)
            k.hop("#c5bfb1", x, 1.13, s * 2.7, .15, .04, .15, vat=.01)
        for y, h in ((.98, .1), (.62, .08), (.28, .08)):
            k.hop("#d5d0c3", 0, y, s * 2.64, 10, h, .04, vat=.008, chia=2.5)
with k.chat("son"):
    with k.chi("gan"):
        for i in range(34):
            for s in (-1, 1):
                k.tru("#4a4541", -4.855 + i * .2942, .001, s * 2.2, .012, .012, .004, 4)
    for s in (-1, 1):  # dây đèn võng giữa các trụ
        moc = [-4.9, -2.5, 0, 2.5, 5.0]
        for a, b in zip(moc, moc[1:]):
            k.ong("#2f2f31", [(a + (b - a) * t, 1.3 - .28 * t * (1 - t), s * 2.7) for t in np.linspace(0, 1, 6)], .008, 4)
        for x in moc[:-1]:
            k.ong("#6d6f70", [(x, 1.1, s * 2.7), (x, 1.32, s * 2.7)], .014, 5)
        with k.o("sang"):
            for x in range(-4, 6, 2):
                k.cau(("#ec9a8f", "#8fcfd2", "#f0cf83")[x % 3], x - .5, 1.17, s * 2.7, .05, .065, .05, 1)
nhe_xong(k, tia=3)

# ===== CỘT ĐÈN BỜ BIỂN: hai vòng đèn ống =====
k = Khoi("cot-neon")
with k.chat("son"):
    k.tien("#c9cbc7", [(0, .3), (.03, .3), (.05, .28), (.055, .16), (.3, .13), (.34, .12), (.36, .1), (2.6, .085), (5.1, .065), (5.16, .09), (5.22, .09), (5.24, .04)], 10)
    k.tien("#b08d55", [(.62, .1), (.64, .112), (.68, .112), (.7, .1)], 10, dau=False).tien("#b08d55", [(4.6, .076), (4.62, .1), (4.7, .1), (4.72, .074)], 10, dau=False)
    k.hop("#8f918d", 0, .95, .092, .12, .3, .02, vat=.006)
    for i in range(4):
        a = i * TAU / 4 + .4
        k.tru("#6f706c", math.cos(a) * .22, .065, math.sin(a) * .22, .022, .022, .04, 6)
        k.ong("#c9cbc7", [(0, 5.1, 0), (math.cos(a) * .3, 5.13, math.sin(a) * .3), (math.cos(a) * .54, 5.17, math.sin(a) * .54)], .014, 5)
        k.ong("#c9cbc7", [(0, 4.72, 0), (math.cos(a) * .37, 4.82, math.sin(a) * .37)], .012, 5)
    k.vanh("#9fa19d", 0, 5.17, 0, .55, .03, canh=18, ngang=4).vanh("#9fa19d", 0, 4.82, 0, .38, .025, canh=16, ngang=4)
    with k.o("sang"):
        k.vanh(HONG, 0, 5.21, 0, .55, .03, canh=20, ngang=5).vanh(XANH, 0, 4.86, 0, .38, .026, canh=18, ngang=5)
        k.cau("#fff0d2", 0, 5.31, 0, .11, .12, .11, 2)
k.xong(dam=0, tia=2)
xuat("pho-bien", 12)
