"""Bộ lễ hội làng: rồng múa, lân múa, giá đầu lân, mặt nạ, trống lân, kiệu rước, lọng, cờ hội, cổng chào, múa rối nước, đèn Hội An, tò he, diều sáo, hàng Trung thu, ông đồ.

Chạy: python script-blender/do-vat-le-hoi/le_hoi_lang.py [tên mẫu ...]
"""
from chung import *

TRANG, LUC, HOE, SON_TOI, VANG_TOI = "#e6decc", "#2c6b45", "#d8a53c", "#7a1c16", "#9a6a1e"
VANG_2 = [VANG, HOE]
DO_2 = [SON_DO, "#bf3a2c"]


# ===== VẼ TRÊN MẶT CONG: f(x, y) -> điểm 3D, x sang phải, y lên, nhìn từ ngoài =====
def phang(z=0.0):
    return lambda x, y: (x, y, z)


def quanh(R, a0=0.0):
    """Mặt trụ bán kính R; x là chiều dài cung tính từ góc a0."""
    return lambda x, y: (math.sin(a0 + x / R) * R, y, math.cos(a0 + x / R) * R)


def net(k, f, Q, w, c):
    """Nét bút dẹt theo đường Q trên mặt f; w: nửa bề rộng nét, một số hoặc từng điểm."""
    Q = np.array(Q, float)
    d = np.gradient(Q, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    n, e = len(Q), np.stack([-d[:, 1], d[:, 0]], 1) * np.broadcast_to(np.asarray(w, float), (len(Q),))[:, None]
    k.them([f(*q) for q in np.concatenate([Q - e, Q + e])], [[i, i + 1, n + i + 1, n + i] for i in range(n - 1)], c)


def dom(k, f, x, y, rx, ry, c, rz=0.0, n=16, c2=None):
    """Đốm bầu dục trên mặt f; c2: màu ở giữa."""
    a = np.arange(n) * TAU / n
    V = [(0, 0)] + [(math.cos(q) * rx * t, math.sin(q) * ry * t) for t in (.55, 1) for q in a]
    V = [f(x + p * math.cos(rz) - q * math.sin(rz), y + p * math.sin(rz) + q * math.cos(rz)) for p, q in V]
    F = [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)] + [[1 + i, 1 + n + i, 1 + n + (i + 1) % n, 1 + (i + 1) % n] for i in range(n)]
    k.them(V, F, np.array([mau(c2 or c)] * (n + 1) + [mau(c)] * n))


def xoan(k, f, x, y, r, c, s=1, a0=0.0, w=None, vong=1.4, n=14):
    """Cụm mây xoắn chạm hoặc thêu: một nét cuộn, đuôi bay ra. s: chiều cuộn."""
    t = np.linspace(0, 1, n)
    a, R = a0 + s * vong * TAU * t, r * (.18 + .82 * t ** 1.2)
    net(k, f, np.stack([x + np.cos(a) * R, y + np.sin(a) * R], 1), (w or r * .16) * (1 - .75 * np.abs(2 * t - 1) ** 3), c)


def dien_tua(k, P, dai, c, n=80, day=1.0):
    """Diềm tua chỉ rủ xuống dọc đường P: mỗi túm một tam giác nhọn nhìn thấy cả hai mặt."""
    P = np.array(P, float)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    u = np.linspace(0, L[-1], n + 1)
    Q = np.stack([np.interp(u, L, P[:, i]) for i in range(3)], 1)
    ds = np.stack([mau(q) for q in ([c] if isinstance(c, str) else c)])
    V, C = [], []
    for i in range(n):
        a, b = Q[i], Q[i] + (Q[i + 1] - Q[i]) * day
        m, h = ds[i % len(ds)] * rng.uniform(.82, 1.12), dai * rng.uniform(.9, 1.05)
        V += [a, b, a * .3 + b * .7 - (0, h, 0), a * .7 + b * .3 - (0, h, 0)]
        C += [m * .7, m * .7, m * 1.05, m * 1.05]
    with k.chat("vai", co=.3):
        k.them(V, [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3][::s] for i in range(n) for s in (1, -1)], np.array(C))


def vong_tron(R, y, n=40):
    return [(math.sin(a) * R, y, math.cos(a) * R) for a in np.linspace(0, TAU, n + 1)]


# ===== LÔNG XÙ, THÂN VẢI =====
def long_xu(k, G, H, dai, rong, c, toe=.18, ru=.3, hat_=1, tam_=None):
    """Lông xù may viền: mỗi điểm gốc G, hướng H là một túm dẹt vót nhọn; chân túm tối, ngọn sáng. tam_: các túm quay mặt ra xa điểm này."""
    r_, G, H = np.random.default_rng(hat_), np.asarray(G, float), np.asarray(H, float)
    n = len(G)
    d = H / np.linalg.norm(H, axis=1, keepdims=True) + r_.normal(0, toe, (n, 3))
    ng = np.cross(d, r_.normal(0, 1, (n, 3)))
    if tam_ is not None:
        ng = np.cross(d, G - np.asarray(tam_, float)) + r_.normal(0, .12, (n, 3)) * np.linalg.norm(G - tam_, axis=1, keepdims=True)
    ng /= np.linalg.norm(ng, axis=1, keepdims=True) + 1e-9
    L, w = (dai * r_.uniform(.7, 1.12, n))[:, None], (rong * r_.uniform(.6, 1.1, n))[:, None] / 2
    roi = np.array([0, 1.0, 0]) * L * ru
    m, t = G + d * L * .5 - roi * .28, G + d * L - roi
    V = np.stack([G - ng * w * .8, G + ng * w * .8, m + ng * w, m - ng * w, t], 1).reshape(-1, 3)
    F = [f for i in range(0, 5 * n, 5) for f in ([i, i + 1, i + 2, i + 3], [i + 3, i + 2, i + 4])]
    ds = np.stack([mau(q) for q in ([c] if isinstance(c, str) else c)])
    C = np.repeat(ds[r_.integers(0, len(ds), n)] * r_.uniform(.82, 1.08, (n, 1)), 5, 0) * np.tile([.62, .62, .9, .9, 1.05], n)[:, None]
    l1, w1 = L[:, 0], w[:, 0]
    uv = np.stack([np.stack([-w1, w1, w1, -w1, w1 * 0], 1), np.stack([l1 * 0, l1 * 0, l1 / 2, l1 / 2, l1], 1)], -1).reshape(-1, 2)
    with k.chat("long"):
        k.them(V, F, C, uv=uv)


def vien_long(k, P, H, n, dai, rong, c, **kw):
    """Viền lông chạy theo đường P (vài điểm), hướng H nội suy theo đường."""
    P, H, n = noi_suy(np.array(P, float), 4), noi_suy(np.array(H, float), 4), int(n)
    t, u = np.linspace(0, 1, len(P)), np.linspace(0, 1, n)
    long_xu(k, np.stack([np.interp(u, t, P[:, i]) for i in range(3)], 1), np.stack([np.interp(u, t, H[:, i]) for i in range(3)], 1), dai, rong, c, **kw)


def cum_len(k, tam_, r, c, n=60, hat_=6):
    """Quả bông len xù."""
    H = np.random.default_rng(hat_).normal(0, 1, (n, 3))
    H /= np.linalg.norm(H, axis=1, keepdims=True)
    with k.chat("long"):
        k.cau(mau(c[0]) * .8, *tam_, r * .62, muc=1)
    long_xu(k, np.array(tam_) + H * r * .4, H, r * .7, r * .38, c, toe=.1, ru=0, hat_=hat_)


class Than:
    """Thân dài uốn theo đường P, đi từ đầu về đuôi, bán kính R từng điểm. Góc a đo từ sống lưng, s là chiều dài dọc thân.

    thang: vải phủ, quá ngang sườn thì buông thẳng xuống."""

    def __init__(self, P, R, dot=6, thang=False):
        Q = noi_suy(np.c_[np.array(P, float), np.broadcast_to(np.asarray(R, float), (len(P),))], dot)
        self.P, self.R, self.thang = Q[:, :3], Q[:, 3], thang
        self.S = np.r_[0, np.cumsum(np.linalg.norm(np.diff(self.P, axis=0), axis=1))]
        t = np.gradient(self.P, axis=0)
        self.t = t / np.linalg.norm(t, axis=1, keepdims=True)
        b = np.cross(self.t, (0, 1.0, 0))
        self.b = b / np.linalg.norm(b, axis=1, keepdims=True)
        self.n = np.cross(self.b, self.t)
        self.dai = self.S[-1]

    def _tai(self, M, s):
        return np.stack([np.interp(s, self.S, M[:, i]) for i in range(3)], -1)

    def diem(self, a, s, ra=0.0):
        a, s = np.broadcast_arrays(np.asarray(a, float), np.asarray(s, float))
        r = np.interp(s, self.S, self.R) + ra
        x, y = np.sin(a) * r, np.cos(a) * r
        if self.thang:
            q = np.abs(a) > math.pi / 2
            x, y = np.where(q, np.sign(a) * r, x), np.where(q, -(np.abs(a) - math.pi / 2) * r, y)
        return self._tai(self.P, s) + x[..., None] * self._tai(self.b, s) + y[..., None] * self._tai(self.n, s)

    def vo(self, k, c, n=16, a0=-math.pi, a1=math.pi, chat="vai", ra=0.0, trong=False, co=.6):
        """Lớp vỏ từ góc a0 tới a1. c: màu hoặc hàm (a, s) -> màu. trong: mặt quay vào."""
        A, m = np.linspace(a0, a1, n + 1), len(self.S)
        V = np.concatenate([self.diem(A, s, ra) for s in self.S])
        C = np.array([mau(c(a, s)) for s in self.S for a in A]) if callable(c) else c
        F = [[i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j][::1 if trong else -1] for i in range(m - 1) for j in range(n)]
        with k.chat(chat, co=co):
            k.them(V, F, C, uv=np.stack([np.tile(A * self.R.max(), m), np.repeat(self.S, n + 1)], 1))

    def vay(self, k, rong, dai, goc, c, c2, nho=.012, s0=0.0, s1=None, chat="vai", thon=False):
        """Vảy xếp lớp phủ nửa cung `goc` hai bên sống lưng, chóp chỉ về đuôi. thon: vảy nhỏ dần theo thân."""
        V, F, C, s, j, s1 = [], [], [], s0, 0, s1 or self.dai
        while s < s1 - dai * .4:
            r = float(np.interp(s, self.S, self.R))
            q = r / self.R.max() if thon else 1
            L, w = dai * q, rong * q
            m = max(3, int(2 * goc * r / w))
            for i in range(m):
                a = ((i + .5 * (j % 2) + .25) / m - .5) * 2 * goc
                w2 = goc * r / m * 1.12 / r
                o = len(V)
                V += [*self.diem(np.array([-.8, -1, 0, 1, .8]) * w2 + a, np.minimum(s + L * np.array([0, .55, 1.12, .55, 0]), self.dai), nho * q * np.array([.1, .6, 1, .6, .1]))]
                F.append([o, o + 4, o + 3, o + 2, o + 1])
                m_ = rng.uniform(.88, 1.1)
                C += [mau(c) * m_, tron(c, c2, .75) * m_, mau(c2) * m_, tron(c, c2, .75) * m_, mau(c) * m_]
            s, j = s + L * .62, j + 1
        with k.chat(chat, co=.4):
            k.them(V, F, np.array(C))

    def gai(self, k, cao, buoc, c, c2, s0=0.0, s1=None, chat="vai", nga=1.1):
        """Vây lưng hình ngọn lửa ngả về đuôi, hai mặt."""
        V, C, F, s, i, s1 = [], [], [], s0, 0, s1 or self.dai
        while s < s1:
            h = cao * (.72 + .28 * (i % 2)) * float(np.interp(s, self.S, self.R)) / self.R.max()
            o, lay = len(V), lambda ds, ra: self.diem(0.0, min(s + ds, self.dai), ra - .01)
            V += [lay(0, 0), lay(buoc * 1.25, 0), lay(buoc * 1.0, h * .45), lay(buoc * nga * 1.35, h), lay(buoc * .25, h * .5)]
            C += [mau(c), mau(c), tron(c, c2, .6), mau(c2), tron(c, c2, .5)]
            F += [f[::d] for d in (1, -1) for f in ([o, o + 1, o + 2, o + 4], [o + 4, o + 2, o + 3])]
            s, i = s + buoc, i + 1
        with k.chat(chat, co=.4):
            k.them(V, F, np.array(C))


# ===== ĐẦU RỒNG VẢI =====
def dau_rong(k, d=1.0, nen="#c08d2c", bom=("#a02419", "#bf3a24", "#8a1c16")):
    """Đầu rồng múa: cốt tre bồi giấy sơn vàng đỏ, sừng, râu bờm lông. Gốc ở giữa đầu, cổ ở z = -0,6, mõm ở z = 1,2 (đơn vị riêng, thu nhỏ bằng k.tai)."""
    bom = list(bom)
    ve = lambda V: to_mau(V, nen, [((0, -.3, .2), (.4, .2, 1.1), TRANG, .3), ((.4, -.05, .1), (.2, .16, .42), "#a5281c", .2), ((.3, .35, .34), (.2, .15, .24), LUC, .2), ((0, .32, -.1), (.13, .25, .6), "#a5281c", .25), ((0, .14, 1.14), (.3, .11, .2), LUC, .3), ((.24, -.02, .8), (.12, .035, .5), "#8f1d17", .3)], co=.3, bien=.08)
    with k.chat("son"):
        hoa(k, [loft([(-.02, -.6, .4, .36, .36), (.03, -.3, .47, .42, .4), (.06, 0, .46, .38, .32), (.07, .3, .36, .3, .22), (.05, .6, .27, .17, .15), (.05, .9, .25, .14, .13), (.03, 1.12, .2, .1, .1), (0, 1.2, .1, .05, .06)], 26),
                *doi(bau((.24, .33, .3), (.17, .13, .24))), *doi(bau((.34, -.04, .08), (.17, .22, .3))), *doi(bau((.13, .15, 1.08), (.1, .09, .12)))], .03, int(4200 * d), [(-.02, -.6), (.06, 0), (.0, 1.2)], muot=4, to=ve,
            tao=[((.31, .27, .43), (.1, .09, .1), -.06), ((.17, .17, 1.19), .045, -.05), ((.22, .1, .75), (.1, .05, .25), -.03), ((.12, .2, .7), (.06, .05, .4), .03), ((0, .2, .9), (.05, .06, .3), .025)])
        with k.tai(0, -.24, .1, rx=.34):
            V, F = loft([(.02, -.2, .22, .08, .1), (0, .1, .25, .06, .1), (0, .4, .22, .05, .085), (0, .7, .19, .05, .085), (.01, .9, .14, .05, .08), (.01, .97, .07, .03, .05)], 18, 3, vuong=2.5)
            k.them(V, F, to_mau(V, nen, [((0, -.1, .4), (.25, .06, .7), TRANG, .4), ((0, .04, .5), (.3, .035, .6), "#a5281c", .3)], co=.2, bien=.1))
            V, F = loft([(.05, 0, .12, .03, .02), (.08, .3, .13, .035, .02), (.1, .6, .11, .03, .02), (.16, .82, .06, .015, .015)], 12)
            k.them(V, F, "#b0383c")
            for s in (1, -1):
                for i in range(7):
                    z = .2 + i * .105
                    k.ong(TRANG, [((.19 - i * .008) * s, .03, z), ((.185 - i * .008) * s, (.2 if i == 6 else .14), z - .01)], [.032, .002], 5)
        for s in (1, -1):
            for i in range(8):
                z = .35 + i * .098
                k.ong(TRANG, [((.235 - .004 * i) * s, -.045, z), ((.225 - .004 * i) * s, (-.27 if i == 6 else -.16), z - .01)], [.036, .002], 5)
            # mắt lồi, sừng nai, tai, râu mép
            with k.tai(.31 * s, .29, .42, ry=.55 * s, rx=-.08):
                k.cau("#ece6d6", 0, 0, 0, .12, .12, .11, 2).cau("#c4701c", 0, 0, .06, .075, .075, .06, 2).cau("#12100e", 0, 0, .085, .05, .05, .045, 1)
                k.vanh(HOE, 0, 0, .03, .122, .016, rx=math.pi / 2, canh=16, ngang=5)
            P = noi_suy([(.21 * s, .36, -.15, .085), (.29 * s, .7, -.42, .066), (.38 * s, 1.0, -.82, .046), (.37 * s, 1.2, -1.19, .012)], 3)
            k.ong(LUC, P[:, :3], P[:, 3], 7, c2=HOE)
            for Q, rr in (([(.29 * s, .74, -.46), (.42 * s, .98, -.44), (.47 * s, 1.18, -.38)], .046), ([(.37 * s, .98, -.8), (.5 * s, 1.13, -.84), (.59 * s, 1.31, -.83)], .038)):
                k.ong(LUC, Q, [rr, rr * .7, .008], 6, c2=HOE)
            P = np.array([((.22 + .77 * t) * s, .06 + .28 * math.sin(t * 5.5), 1.1 - 1.0 * t * t) for t in np.linspace(0, 1, 12)])
            k.ong(HOE, P, np.linspace(.034, .005, 12), 5, c2=SON_DO)
        with k.chat("vai"):
            tai(k, (.42, .22, -.22), (.9, .36, -.58), .28, sau=.45, huong=(.2, .1, 1), c=nen, c2="#b8402c", day=.012)
    for s in (1, -1):
        long_xu(k, np.array([.2 * s, .44, .4]) + np.c_[np.linspace(0, .26, 60) * s, np.linspace(.04, -.1, 60), np.linspace(.05, -.14, 60)], np.tile((.35 * s, .9, .1), (60, 1)), .22, .045, TRANG, toe=.2, hat_=5, tam_=(.25 * s, .3, 0))
    n = int(130 * d)
    A = np.linspace(-1, 1, n)
    with k.tai(0, -.24, .1, rx=.34):
        for q, c in ((0, bom), (.1, TRANG)):
            long_xu(k, np.stack([A * .19, 0 * A - .05, .88 - q - np.abs(A) * .5], 1), np.stack([A * .4, 0 * A - 1, 0 * A - .1], 1), .42, .045, c, toe=.12, ru=0, hat_=3, tam_=(0, .1, .3))
    for vong in range(4):  # bờm
        n = int(170 * d)
        a = np.linspace(-2.9, 2.9, n)
        long_xu(k, np.stack([np.sin(a) * (.46 - vong * .02), .03 + np.cos(a) * .42, 0 * a - .2 - vong * .12], 1), np.stack([np.sin(a) * .75, np.cos(a) * .75 + .1, 0 * a - 1.0], 1), .5 + vong * .03, .052, (TRANG, bom, VANG_2, bom)[vong], toe=.12, ru=.25, hat_=20 + vong, tam_=(0, 0, -.6))
    with k.chi("xa"):
        for s in (1, -1):
            k.cau("#ece6d6", .33 * s, .3, .48, .1, .1, .09, 1).cau("#12100e", .385 * s, .305, .54, .055, .055, .04, 1)


@mau_vat("rong-mua", ao=.6, xa=3200)
def _(k):
    """Rồng chín khúc: đầu quay ra +z, thân lượn sóng, chín gậy chống đất, người múa cầm ngọc châu đi trước."""
    t = np.linspace(0, 1, 23)
    P = np.stack([.95 * np.sin(t * 10.2 + .1) * (.25 + .75 * np.minimum(1, t * 4)), 2.12 + .33 * np.cos(t * 13.5 - .3), 3.0 - 7.9 * t], 1)
    than = Than(P, np.interp(t, [0, .1, .6, .9, 1], [.25, .3, .29, .17, .07]), 4)
    do = lambda a, s: tron(SON_DO, HOE, .85) if abs(abs(a) - 2.2) < .12 else "#c9973a" if abs(a) > 2.2 else "#8f2018"
    than.vo(k, do, 14, chat="vai")
    than.vay(k, .165, .25, 2.05, "#9c241a", "#d8a032", nho=.028, thon=True)
    with k.chat("vai"):  # nếp bụng ngang
        for s in np.arange(.15, than.dai - .5, .3):
            A = np.linspace(-.8, .8, 6) + math.pi
            V = np.concatenate([than.diem(A, s, .004), than.diem(A, s + .07, .02), than.diem(A, s + .12, .004)])
            k.them(V, [[i * 6 + j, (i + 1) * 6 + j, (i + 1) * 6 + j + 1, i * 6 + j + 1][::-1] for i in range(2) for j in range(5)], tron(VANG, TRANG, .45))
    than.gai(k, .34, .17, "#a5281c", HOE, .1, than.dai - .1)
    for sd in (1, -1):  # diềm lông hai bên bụng
        n = 270
        S = np.linspace(.05, than.dai - .3, n)
        G = than.diem(np.full(n, 2.12 * sd), S, .012)
        long_xu(k, G, than.diem(np.full(n, 2.12 * sd), S, .1) - G + (0, -.12, 0), .15, .05, [TRANG, TRANG, HOE], toe=.12, ru=.1, hat_=4, tam_=than.P.mean(0) * (0, 1, 0) + (0, .8, 0))
    # đuôi xoè lông
    e, h = than.P[-1], than.t[-1]
    u = np.linspace(-1, 1, 170)
    long_xu(k, e + np.outer(u, than.n[-1]) * .06 - h * .1, h + np.outer(u, than.n[-1]) * .75 + np.outer(np.sin(u * 40), than.b[-1]) * .2, .85, .06, ["#a02419", "#bf3a24", HOE, TRANG], toe=.05, ru=.05, hat_=8)
    with k.tai(*(P[0] + (0, .02, .3)), ry=math.atan2(P[0, 0] - P[2, 0], P[0, 2] - P[2, 2]) * .6, rx=-.05, s=.62):
        dau_rong(k)
    # gậy inox: mỗi gậy đỡ một đai tre trong thân, tay cầm quấn băng đỏ
    for i in range(9):
        s = .02 if i == 0 else than.dai * (.03 + .108 * i)
        p = than.diem(math.pi, s, -.02)
        with k.chat("thep"):
            k.ong(INOX, [(p[0], .03, p[2]), (p[0], p[1], p[2])], .016, 7)
        with k.chat("vai", co=.3):
            k.ong(SON_DO, [(p[0], .62, p[2]), (p[0], 1.22, p[2])], .02, 7)
        with k.chat("cao-su"):
            k.tru(DEN, p[0], .02, p[2], .022, .024, .04, 9)
        if i:
            k.ong(HOE, [than.diem(a, s, .016) for a in np.linspace(-2.1, 2.1, 15)], .014, 4)
    # ngọc châu
    x, y, z = .35, 2.42, 4.75
    with k.chat("thep"):
        k.ong(INOX, [(x, .03, z), (x, y - .2, z)], .015, 7)
    with k.chat("vai"):
        k.ong(SON_DO, [(x, .62, z), (x, 1.3, z)], .02, 7)
    with k.chat("son"):
        k.cau(SON_DO, x, y, z, .17, muc=2)
        for i in range(3):
            k.vanh(HOE, x, y, z, .185, .011, rx=math.pi / 2, ry=i * math.pi / 3, canh=22, ngang=5)
        k.vanh(HOE, x, y, z, .185, .011, canh=22, ngang=5)
        for i in range(4):  # ngọn lửa bốn phía
            a = i * TAU / 4 + math.pi / 4
            d = np.array([math.cos(a), math.sin(a), 0])
            q = np.array([x, y, z])
            k.ong(HOE, [q + d * .17, q + d * .27 + (.03, .03, 0), q + d * .4 + (-.02, .06, 0)], [.05, .035, .004], 5, c2=SON_DO, det=.4)
    dien_tua(k, [(x + p[0], y - .17, z + p[2]) for p in vong_tron(.045, 0, 10)], .22, VANG_2, 20)


# ===== LÂN =====
LAN = {  # nền sọ, hoa văn, trán, bờm và râu
    "do": ("#a01f1b", "#c98f2a", LUC, [SON_DO, "#bf3a2c"], TRANG),
    "vang": ("#c8921f", "#a5281c", LUC, [HOE, "#c98f2a"], TRANG),
    "den": ("#232226", "#d9d2c2", "#3a7a52", ["#1f1e22", "#35333a"], "#e6decc"),
}


def dau_lan(k, kieu="do", d=1.0, ham_=.22):
    """Đầu lân: sọ tre bồi giấy vẽ sơn, viền lông cừu, hàm dưới có râu. Gốc ở cổ, mặt nhìn về +z, rộng chừng 1,1 đơn vị."""
    nen, van, tran, lg, rau_ = LAN[kieu]
    so_ = loft([(.13, -.5, .4, .34, .34), (.16, -.28, .51, .47, .43), (.2, -.02, .54, .53, .42), (.2, .22, .47, .47, .34), (.13, .42, .41, .33, .24), (.05, .57, .42, .17, .15), (.01, .7, .42, .1, .12), (-.02, .8, .35, .06, .08)], 24)
    ve = lambda V: to_mau(V, nen, [((0, .52, .22), (.27, .2, .34), van, .12), ((0, .56, .24), (.15, .13, .27), tran, .1), ((.27, .2, .5), (.27, .26, .3), "#e2d6bc", .1), ((.28, .2, .5), (.195, .195, .3), "#2a1c16", .06),
        ((0, .1, .8), (.2, .09, .13), tran, .12), ((0, -.09, .7), (.5, .045, .3), van, .25), ((.44, .0, .32), (.09, .09, .16), "#d9826a" if kieu != "den" else "#8a8a88", .4)], co=.3, bien=.07)
    with k.chat("son"):
        V, _ = hoa(k, [so_, *doi(bau((.27, .2, .4), (.225, .225, .16))), *doi(bau((.4, .02, .4), (.15, .13, .2))), bau((0, .1, .74), (.12, .085, .1)), *doi(bau((.115, .07, .755), (.075, .06, .065)))],
            .02, int(3000 * d ** .5), [(.13, -.5), (.2, 0), (0, .8)], to=ve, muot=4, tao=[((.12, .06, .83), .03, -.03), ((.2, -.02, .8), (.1, .012, .1), -.012)])
        Q = np.r_[V, V * (-1, 1, 1)]
        for s in (1, -1):  # dây kim tuyến uốn hình ngọn lửa trên má và trán
            for (x0, y0, z0), (x1, y1, z1), c in (((.5, .02, .3), (.5, .5, -.3), van), ((.52, -.1, .15), (.54, .3, -.42), TRANG), ((.1, .6, .4), (.2, .68, -.35), TRANG), ((.24, .5, .4), (.36, .6, -.35), van)):
                D = [len_da(Q, ((x0 + (x1 - x0) * t) * s, y0 + (y1 - y0) * t + .05 * math.sin(t * 13), z0 + (z1 - z0) * t)) for t in np.linspace(0, 1, 13)]
                k.ong(c, noi_suy(D, 2) if d > .8 else D, .014, 5)
        for i in range(10):  # răng tấm sơn trắng
            a = (i - 4.5) / 4.5
            k.hop("#e6dcc4", a * .33, -.125, .775 - a * a * .15, .058, .075, .016, ry=a * .5, vat=.004)
        P = noi_suy([(0, .6, .13, .125), (0, .82, .1, .092), (0, 1.0, -.01, .058), (0, 1.09, -.17, .014)], 4)  # sừng
        k.ong(tran, P[:, :3], P[:, 3] * (1 + .06 * np.cos(np.arange(len(P)) * math.pi)), 8, c2=HOE)
        with k.tai(0, .47, .56, rx=1.02):  # gương trừ tà
            k.tien(HOE, [(-.02, .13), (.02, .135), (.03, .12), (.022, .1)], 20)
            with k.chat("kinh"):
                k.tru("#aab8bc", 0, .018, 0, .102, .102, .02, 20)
        for s in (1, -1):
            with k.chat("men"), k.tai(.28 * s, .21, .5, ry=.22 * s, rx=-.06):  # mắt gỗ tiện sơn bóng
                k.cau("#ece4d2", 0, 0, 0, .165, .165, .15, 2)
                k.cau("#a8641c", 0, 0, .095, .092, .092, .068, 1).cau("#0d0a09", 0, 0, .125, .058, .058, .048, 1)
                k.vanh(HOE, 0, 0, .035, .168, .013, rx=1.57, canh=18, ngang=5)
            k.ong(HOE, [(.4 * s, .0, .66), (.52 * s, .06, .68), (.6 * s, .19, .62)], [.028, .022, .006], 6)
    for s in (1, -1):  # chân mày lông trắng, lớp sau màu
        A = np.linspace(-.35, 2.6, 7)
        vong = [((.28 + .185 * math.cos(a)) * s, .22 + .19 * math.sin(a), .53 - .03 * abs(math.cos(a))) for a in A]
        huong = [(math.cos(a) * .6 * s, math.sin(a) * .8 + .1, .5) for a in A]
        with k.chi("gan"):
            vien_long(k, vong, huong, 80 * d, .095, .026, TRANG, hat_=3, tam_=(.28 * s, .1, .2))
            vien_long(k, [(x * 1.02, y + .03, z - .05) for x, y, z in vong], huong, 50 * d, .14, .03, VANG_2 if kieu != "vang" else DO_2, hat_=4, tam_=(.28 * s, .1, .2))
        with k.chat("vai"):
            u = np.linspace(0, 1, 6)
            k.ong("#9a9a94", np.c_[(.2 + .19 * u) * s, .66 + .34 * u ** .8, .05 + .05 * u], .006, 4)
        vien_long(k, [(.47 * s, .46, 0), (.62 * s, .47, .01), (.75 * s, .39, .03)], [(.1 * s, 1, .1), (.3 * s, 1, .1), (1 * s, .4, .1)], 36 * d, .08, .024, TRANG, hat_=5, tam_=(.6 * s, .2, -.3))
        cum_len(k, (.39 * s, 1.04, .1), .085, ["#2c78a8", "#3f93bd"] if kieu != "den" else DO_2, int(56 * d))
        cum_len(k, (.48 * s, .05, .42), .08, VANG_2 if kieu != "vang" else DO_2, int(40 * d))
    with k.chat("vai"):
        tai(k, (.47, .38, 0), (.79, .36, .03), .2, sau=.3, huong=(0, .1, 1), c=nen, c2="#c77a72")
    vien_long(k, [(-.42, -.03, .56), (-.36, -.03, .74), (-.18, -.05, .81), (0, -.05, .83), (.18, -.05, .81), (.36, -.03, .74), (.42, -.03, .56)],
              [(-1, .3, .3), (-.6, .3, .8), (-.2, .3, 1), (0, .3, 1), (.2, .3, 1), (.6, .3, .8), (1, .3, .3)], 100 * d, .06, .024, TRANG, ru=.5, hat_=7, tam_=(0, -.1, .4))
    for vong, (c, n, z, R, dai) in enumerate(((TRANG, 150, -.12, .5, .17), (VANG_2 if kieu != "vang" else DO_2, 140, -.2, .5, .19), (lg, 130, -.28, .48, .21), (TRANG, 130, -.35, .43, .23))):  # bờm quanh cổ
        a = np.linspace(-2.6, 2.6, int(n * d))
        long_xu(k, np.stack([np.sin(a) * R, .15 + np.cos(a) * R * .93, 0 * a + z], 1), np.stack([np.sin(a), np.cos(a) * .92, 0 * a - .6 - vong * .16], 1), dai, .044, c, toe=.12, ru=.25, hat_=10 + vong, tam_=(0, .1, -.45))
    with k.tai(0, -.2, .27, rx=ham_):  # hàm dưới
        with k.chat("son"):
            V, F = loft([(.0, -.06, .33, .035, .06), (0, .1, .37, .045, .075), (0, .28, .36, .05, .08), (.005, .42, .3, .05, .07), (.01, .5, .2, .035, .045)], 18, vuong=2.6)
            k.them(V, F, to_mau(V, nen, [((0, .06, .25), (.5, .035, .5), van, .3)], co=.2))
            V, F = loft([(.05, .02, .15, .02, .02), (.065, .2, .19, .03, .02), (.07, .36, .17, .028, .02), (.06, .45, .1, .016, .012)], 12)
            k.them(V, F, "#a8434a")
            for i in range(8):
                a = (i - 3.5) / 3.5
                k.hop("#e6dcc4", a * .27, .085, .445 - a * a * .14, .056, .075, .016, ry=a * .55, vat=.004)
        moi = [(-.36, .03, .1), (-.35, .03, .3), (-.22, .035, .47), (0, .035, .515), (.22, .035, .47), (.35, .03, .3), (.36, .03, .1)]
        vien_long(k, moi, [(-1, .1, 0), (-1, .1, .4), (-.4, .1, 1), (0, .1, 1), (.4, .1, 1), (1, .1, .4), (1, .1, 0)], 110 * d, .035, .017, TRANG, ru=.5, hat_=1, tam_=(0, 0, .15))
        for r in range(3):  # râu ba lớp
            vien_long(k, [(x * (1 - r * .1), -.03, z - r * .06) for x, _, z in moi], [(x * .1, -1, .06 - r * .08) for x, _, z in moi], 110 * d, .27, .028, (rau_, lg if kieu == "vang" else VANG_2, rau_)[r], toe=.06, ru=0, hat_=2 + r, tam_=(0, .2, .1))
    with k.chi("xa"):
        for s in (1, -1):
            k.cau("#ece4d2", .3 * s, .21, .59, .13, .13, .09, 1).cau("#0d0a09", .32 * s, .21, .67, .06, .06, .04, 1)


def chan_lan(k, x, z, ry=0.0, rx=0.0, c=VANG, v=DO_2):
    """Chân người múa: quần tua lông, giày vải. Gốc ở hông, cao 0,87 m tới đất."""
    with k.tai(x, .865, z, ry=ry):
        with k.tai(rx=rx), k.chat("vai"):
            k.tien(c, [(-.72, .1), (-.62, .14), (-.4, .15), (-.15, .145), (.05, .14), (.2, .12)], 16, nep=.008, so_nep=5)
            for j, y in enumerate((-.6, -.38, -.16)):
                for d, cc in ((0, TRANG), (-.045, v)):
                    a = np.linspace(0, TAU, 56, endpoint=False)
                    long_xu(k, np.stack([np.sin(a) * .147, 0 * a + y + d, np.cos(a) * .147], 1), np.stack([np.sin(a) * .45, 0 * a - 1, np.cos(a) * .45], 1), .12, .032, cc, toe=.12, ru=0, hat_=j, tam_=(0, y, 0))
        dz = -.72 * math.sin(rx)
        with k.tai(z=dz), k.chat("vai"):
            V, F = loft([(-.76, -.095, .055, .05, .06), (-.755, -.03, .075, .075, .08), (-.785, .06, .08, .05, .055), (-.805, .16, .078, .032, .04), (-.815, .235, .05, .016, .025)], 14)
            V[:, 1] = np.maximum(V[:, 1], -.845)
            k.them(V, F, "#1d1b1e")
            P, F = loft([(-.852, -.12, .06, .013, .013), (-.852, 0, .076, .013, .013), (-.852, .15, .088, .013, .013), (-.85, .25, .05, .012, .013)], 14, 2, vuong=3)
            k.them(P, F, "#d8d3c8")
            for i in range(3):
                k.ong("#cfc8bb", [(-.05, -.735 - i * .014, .04 + i * .035), (0, -.715 - i * .016, .045 + i * .035), (.05, -.735 - i * .014, .04 + i * .035)], .006, 4)


@mau_vat("lan-mua", ao=.45, xa=2600)
def _(k):
    """Lân đỏ vàng hai người múa, đang đứng tấn, đầu hơi nghiêng."""
    than = Than([(0, .98, .36), (0, .95, .1), (0, .87, -.2), (0, .88, -.5), (0, .93, -.75), (0, .88, -.95), (0, .74, -1.05)], [.36, .42, .43, .43, .42, .36, .24], 3, thang=True)
    MEP = 1.95
    than.vo(k, SON_DO, 18, -MEP, MEP)
    than.vo(k, "#7a1c16", 18, -MEP, MEP, ra=-.008, trong=True)
    than.vay(k, .115, .15, MEP, "#a8281e", HOE, nho=.022)
    for s in (.42, .85, 1.25):  # dải lông ngang thân
        for d, c in ((0, TRANG), (.045, VANG_2)):
            a = np.linspace(-MEP, MEP, 84)
            G = than.diem(a, s + d, .018)
            long_xu(k, G, than.diem(a, s + d, .2) - G + than.t[len(than.t) // 2] * .25, .09, .034, c, ru=.1, hat_=int(s * 9), tam_=(0, .8, -.3))
    S = np.linspace(.02, than.dai, 80)
    long_xu(k, than.diem(0 * S, S, .01), np.stack([np.resize((-.35, 0, .35), 80), 0 * S + 1, 0 * S - .5], 1), .14, .034, [LUC, "#3f8a58"], ru=0, hat_=9)
    for s in (1, -1):  # diềm lông tua dưới mép vải
        for q, c in ((0, TRANG), (.05, VANG_2)):
            S = np.linspace(.02, than.dai, 110)
            G = than.diem(np.full(110, (MEP - q) * s), S, .006)
            long_xu(k, G, np.tile((.08 * s, -1, 0), (110, 1)), .2 - q, .034, c, toe=.05, ru=0, hat_=12, tam_=(0, .7, -.35))
    chan_lan(k, .2, .3, .25, -.2)
    chan_lan(k, -.21, .06, -.2, .1)
    chan_lan(k, .2, -.62, .2, -.12, SON_DO, VANG_2)
    chan_lan(k, -.2, -.82, -.15, .14, SON_DO, VANG_2)
    u, a = np.linspace(0, 1, 230), np.arange(230) * 2.39996  # đuôi bông
    with k.tai(0, 1.02, -1.04, rx=-.5):
        long_xu(k, np.stack([np.cos(a) * .045, u * .25, -.03 - u * .09 + np.sin(a) * .04], 1), np.stack([np.cos(a) * (.95 - u * .55), .6 + u * .75, np.sin(a) * .6 - .3], 1), .3, .038, [TRANG, TRANG, HOE, SON_DO], toe=.12, ru=.25)
    with k.tai(0, 1.2, .62, ry=.18, rx=.04, rz=-.05, s=.72):
        dau_lan(k, "do", .85)


@mau_vat("gia-dau-lan", ao=.35, xa=2600)
def _(k):
    """Giá gỗ hai tầng bày ba đầu lân, tầng dưới xếp quần tua và chũm choẹ."""
    W, H = 2.3, .72
    with k.chat("go"):
        for y in (H, .2):
            for z in (-.17, 0, .17):
                k.hop(GO, 0, y, z, W, .03, .16, vat=.006, chia=.4)
        for s in (-1, 0, 1):
            for z in (-.21, .21):
                k.hop(GO_SAM, s * (W / 2 - .08), H / 2 - .01, z, .06, H - .02, .05, vat=.008)
            k.hop(GO_SAM, s * (W / 2 - .08), H - .045, 0, .05, .06, .46, vat=.006).hop(GO_SAM, s * (W / 2 - .08), .16, 0, .05, .05, .46, vat=.006)
        k.hop(GO_SAM, 0, H - .05, .245, W - .06, .07, .02, vat=.004)
    for i, kieu in enumerate(("vang", "do", "den")):
        x = (i - 1) * .76
        with k.chat("go"):
            k.tru(GO_SAM, x, H + .03, -.04, .13, .15, .03, 16).tru(GO_SAM, x, H + .14, -.04, .035, .035, .24, 8)
        with k.tai(x, H + .285, -.06, ry=(i - 1) * .1, s=.52):
            dau_lan(k, kieu, .55, .1)
    for i in range(5):  # chồng quần áo múa gấp gọn
        with k.chat("vai"):
            k.hop((SON_DO, HOE, SON_DO, "#2a2a2e", HOE)[i], -.62 + .01 * (-1) ** i, .243 + i * .05, 0, .44, .046, .32, vat=.02, ry=.03 * (-1) ** i)
    for x, z, rx in ((.35, .02, 0), (.72, .0, 0)):
        chum_choe(k, x, .216, z, .15)


def chum_choe(k, x, y, z, r, rx=0.0, rz=0.0):
    """Một lá chũm choẹ đồng úp, dây đỏ ở núm."""
    with k.tai(x, y, z, rx=rx, rz=rz):
        with k.chat("dong"):
            c = [mau("#c9973a") * t for t in (.9, 1.05, .85, 1.05, .95, 1.1, 1.1)]
            tien_tho(k, c, [(0, r), (r * .07, r * .8), (r * .1, r * .6), (r * .13, r * .42), (r * .16, r * .38), (r * .36, r * .22), (r * .42, 0)], 30)
            tien_tho(k, "#8a6526", [(r * .4, 0), (r * .33, r * .2), (r * .14, r * .37), (-.001, r)], 30)
        with k.chat("vai", co=.3):
            k.ong(SON_DO, [(0, r * .4, 0), (.01, r * .4 + .05, 0), (.05, r * .4 + .055, .01), (.09, r * .22, .03)], [.012, .012, .01, .02], 5)


# ===== LỌNG, CỜ, ĐÈN =====
def vong_vai(k, R, y0, y1, c, nep=.018, so=20, vien=HOE, moc=.03):
    """Diềm vải quây tròn hơi lượn nếp, hai mặt; hai mép viền vàng."""
    n = so * 4
    a = np.arange(n + 1) * TAU / n
    Y = [y0, y0 + moc, y0 + moc, (y0 + y1) / 2, y1 - moc, y1 - moc, y1]
    M = [vien, vien, c, c, c, vien, vien]
    V = np.concatenate([np.c_[np.sin(a) * r, 0 * a + y, np.cos(a) * r] for y in Y for r in [R * (1 + nep * (y1 - y) / (y1 - y0) * np.cos(a * so))]])
    C = np.repeat([mau(m) for m in M], n + 1, 0) * np.tile(.94 + .1 * np.cos(a * so), 7)[:, None]
    F = [[i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j] for i in (0, 2, 3, 5) for j in range(n)]
    with k.chat("vai", co=.5):
        k.them(V, F, C)
        k.them(V * (.99, 1, .99), [f[::-1] for f in F], C * .7)


def long(k, y, tang, c1=SON_DO, c2=HOE, theu=8, day_=1.0):
    """Lọng nhiều tầng, đỉnh ở trên cùng. tang: [(y đáy diềm, bán kính, cao diềm)] từ tầng trên xuống, tính từ y."""
    for i, (h, R, cao) in enumerate(tang):
        c = (c1, "#c8912a")[i % 2]
        o = (c2, SON_DO)[i % 2]
        yt = y + h + cao
        with k.chat("vai", co=.6):  # mặt trên hình nón võng, chia múi hai màu
            n, r0 = 32, .02 if i == 0 else tang[i - 1][1] * .75
            a = np.arange(n) * TAU / n
            P = [(yt, R), (yt + (R - r0) * .16, R * .62 + r0 * .38), (yt + (R - r0) * .42, r0)]
            V = np.concatenate([np.c_[np.sin(a) * r, 0 * a + q, np.cos(a) * r] for q, r in P])
            for m in (0, 1):
                k.them(V, [[p * n + j, p * n + (j + 1) % n, (p + 1) * n + (j + 1) % n, (p + 1) * n + j] for p in (0, 1) for j in range(n) if j // 2 % 2 == m], (c, mau(o) * .95)[m])
            k.them(V - (0, .006, 0), [[p * n + j, p * n + n + j, p * n + n + (j + 1) % n, p * n + (j + 1) % n] for p in (0, 1) for j in range(n)], mau(c) * .6)
        vong_vai(k, R, y + h, yt, c, so=max(10, int(R * 34)), vien=o, moc=cao * .13)
        with k.chat("son"):
            k.vanh(c2, 0, yt, 0, R, R * .022, canh=26, ngang=5)
            m = max(4, int(theu * R / tang[-1][1]))
            for j in range(m):  # mây và hoa thêu
                f = quanh(R * 1.022, j * TAU / m)
                dom(k, f, 0, y + h + cao * .5, cao * .13, cao * .13, o, n=8)
                for s in (-1, 1):
                    xoan(k, f, s * cao * .34, y + h + cao * .5, cao * .19, o, -s, math.pi / 2 - s * math.pi / 2, n=11)
        dien_tua(k, vong_tron(R * 1.01, y + h + .004), cao * .38, [c2, "#c98f2a"] if c == c1 else DO_2, int(R * 130 * day_) + 12)


@mau_vat("long-che-hoi", ao=.4)
def _(k):
    """Lọng rước ba tầng, cán son có đế gỗ, cao 2,6 m."""
    long(k, 1.72, [(.56, .3, .13), (.3, .46, .16), (0, .62, .2)], theu=9)
    with k.chat("son"):
        P = [(2.53, .026), (2.55, .05), (2.565, .05), (2.58, .02), (2.6, .042), (2.63, .046), (2.655, .02), (2.67, .012), (2.7, .001)]
        k.tien(HOE, [(2.45 + (y - 2.53) * .9, r) for y, r in P], 14)
        k.ong(SON_DO, [(0, .06, 0), (0, 1.3, 0), (0, 2.48, 0)], .021, 10)
        for y in (.32, .9, 1.45):
            k.tien(HOE, [(y - .035, .022), (y - .025, .029), (y - .01, .025), (y + .01, .025), (y + .025, .029), (y + .035, .022)], 12)
        k.tien(np.array([mau(c) for c in (SON_TOI, SON_TOI, HOE, HOE, SON_DO, SON_DO, HOE, HOE)]), [(0, .19), (.03, .19), (.035, .18), (.05, .175), (.055, .15), (.12, .05), (.13, .05), (.16, .03)], 20)
    with k.chat("go-tron"):  # nan lọng nhìn từ dưới
        for h, R in ((2.41, .29), (2.18, .45), (1.92, .61)):
            for i in range(10):
                a = i * TAU / 10
                k.ong(TRE, [(0, h + .06, 0), (math.sin(a) * R, h - .004, math.cos(a) * R)], .005, 3)
    for i in range(6):
        a = i * TAU / 6 + .3
        tua(k, math.sin(a) * .63, 1.72, math.cos(a) * .63, .26, SON_DO, .014, HOE)


def co_ngu_sac(k, f, mau_=(SON_DO, HOE, "#3a7a4a", KEM, "#2f6a96"), tam_=.17, rang=9, dai=.09, chat="vai", min_=6):
    """Cờ hội năm màu lồng nhau, ba mép răng lửa. f(u, v) -> điểm, u từ cán ra, v từ dưới lên (0..1). Hai mặt."""
    e = np.linspace(.5 - tam_, 0, len(mau_))
    E = [f(u, v) for u, v in ((0, 0), (1, 1))]
    with k.chat(chat, co=.7):
        def o(Pu, m, n, c):
            U = np.array([Pu(i / m, j / n) for j in range(n + 1) for i in range(m + 1)])
            V = np.array([f(*q) for q in U])
            F = [[j * (m + 1) + i, j * (m + 1) + i + 1, (j + 1) * (m + 1) + i + 1, (j + 1) * (m + 1) + i] for j in range(n) for i in range(m)]
            C = np.outer(1 + .07 * np.sin(U[:, 0] * 9 + U[:, 1] * 4), mau(c))
            k.them(V, F, C)
            k.them(V, [q[::-1] for q in F], C * .93)
        a = .5 - tam_
        o(lambda s, t: (a + (1 - 2 * a) * s, a + (1 - 2 * a) * t), 4, 4, mau_[0])
        for q, c in enumerate(mau_[1:]):
            r, b = e[q], e[q + 1]
            for h in range(4):  # bốn cạnh của khung vuông
                def canh(s, t, h=h):
                    w = b + (r - b) * t
                    p = np.array([w + (1 - 2 * w) * s - .5, w - .5])
                    for _ in range(h):
                        p = np.array([-p[1], p[0]])
                    return p + .5
                o(canh, min_ + q, 1, c)
        V, F, C = [], [], []
        for h in range(3):  # răng lửa ba mép
            for i in range(rang):
                q0, q1 = i / rang, (i + 1) / rang
                T = [(q0, 0), (q1, 0), ((q0 + q1) / 2 + .35 / rang, dai * .5), (q1 + .1 / rang, dai), ((q0 + q1) / 2 - .3 / rang, dai * .55)]
                n = len(V)
                V += [f(s, -d) if h == 0 else f(1 + d, s) if h == 1 else f(s, 1 + d) for s, d in T]
                w = [n, n + 4, n + 3, n + 2, n + 1] if h == 0 else [n, n + 1, n + 2, n + 3, n + 4]
                F += [w if h != 2 else [n, n + 1, n + 2, n + 3, n + 4], (w if h != 2 else [n, n + 1, n + 2, n + 3, n + 4])[::-1]]
                C += [mau((SON_DO, HOE)[i % 2])] * 2 + [mau((SON_DO, HOE)[i % 2]) * 1.08] * 3
        k.them(V, F, np.array(C))


def co_duoi_nheo(k, p, w, h, c, c2=HOE, ry=0.0, song=1.0):
    """Cờ đuôi nheo tam giác chẻ đuôi, buộc cán tại p (giữa cạnh cán), bay về phía ry."""
    with k.tai(*p, ry=ry):
        def f(u, v):
            m = 1 - .72 * u
            return (u * w * (1 + .18 * abs(2 * v - 1) * u), (v - .5) * h * m - .06 * w * u * u, .09 * w * math.sin(u * 5.5 * song + v) * u)
        tam_cong(k, f, 9, 4, lambda u, v: c2 if (v in (0, 1) or u == 0) else c, "vai", .002, .5)


@mau_vat("co-hoi-lon", ao=.5)
def _(k):
    """Cờ hội ngũ sắc 1,7 m trên cột tre 6 m, bên kia treo phướn dọc."""
    cay_tre(k, (0, -.02, 0), (0, 6.0, 0), .055, 15)
    with k.chat("son"):
        k.tien(np.array([mau(c) for c in (SON_DO, HOE, HOE, SON_DO)]), [(5.98, .045), (6.03, .06), (6.08, .05), (6.2, .002)], 12)
    f = lambda u, v: (.06 + 1.7 * u - .05 * math.sin(v * 3.1), 4.05 + 1.7 * v - .16 * u * u, .15 * math.sin(u * 5.2 + v * 1.2) * min(1, u * 2.5))
    co_ngu_sac(k, f, rang=10)
    for v in (0, .25, .5, .75, 1):
        buoc(k, (.03, f(0, v)[1], 0), (0, 1, 0), .055, 2, .005)
    # tay đòn và phướn
    cay_tre(k, (.12, 5.3, .06), (-.95, 5.42, .06), .022, 5)
    buoc(k, (0, 5.31, .03), (1, .4, 0), .045, 4)
    g = lambda u, v: (-.86 + .52 * u, 5.3 - 3.1 * v, .06 + .05 * math.sin(v * 7) * v + .02 * math.sin(u * 5 + v * 3))
    vm = np.array([0, .025, .03, .1, .25, .4, .55, .7, .85, .95, 1.0])
    um = np.array([0, .07, .075, .5, .925, .93, 1])
    U = lambda u: float(np.interp(u, np.linspace(0, 1, 7), um))
    W = lambda v: float(np.interp(v, np.linspace(0, 1, 11), vm))
    tam_cong(k, lambda u, v: g(U(u), 1 - W(1 - v)) if False else g(U(u), W(1 - v)), 6, 10, lambda u, v: HOE if U(u) < .073 or U(u) > .927 or W(1 - v) < .027 else SON_DO, "vai", .003, .6)
    for i, s in enumerate(("LỄ", "HỘI", "ĐẦU", "XUÂN")):
        p = g(.5, .15 + i * .2)
        chu(k, s, p[0], p[1], p[2] + .025, .19, HOE, rong=.4, o="goc", chat="son", day=.004)
    for s in (0, 1):  # hai đuôi nheo của phướn
        tam_cong(k, lambda u, v: g(s * .5 + .5 * (u if v == 0 else s + (u - s) * (1 - v)) if False else (.5 * s + .5 * u) * (1 - v) + (s * 1.0) * v, 1 + .16 * v), 2, 3, HOE, "vai", .003, .6)
    with k.chat("go-tron"):
        k.ong(TRE, [(-.9, 5.3, .06), (-.3, 5.3, .06)], .014, 6)
        for x in (-.86, -.34):
            k.ong(DAY, [(x, 5.3, .06), (x, 5.39, .06)], .005, 4)
    # gốc cột: đá chèn trong ụ đất
    with k.chat("dat"):
        k.tien("#7a6248", [(0, .5), (.06, .42), (.13, .24), (.16, .1)], 18)
    for i in range(7):
        a = i * TAU / 7
        with k.chat("da"):
            k.cau("#8d877a", math.sin(a) * .2, .12, math.cos(a) * .2, .11, .085, .1, muc=1, xoay_=(i, i * 2, 0))


DANG_DEN = {  # dáng đèn: (cao, bán kính) theo đơn vị r, từ dưới lên
    "tron": [(-.88, .42), (-.72, .7), (-.42, .92), (0, 1), (.42, .92), (.72, .7), (.88, .42)],
    "tram": [(-1.2, .28), (-.8, .53), (-.4, .78), (-.06, .97), (.06, .97), (.4, .78), (.8, .53), (1.2, .28)],
    "toi": [(-.75, .34), (-.68, .66), (-.42, .95), (-.12, 1), (.2, .84), (.48, .56), (.72, .4), (1.05, .33)],
    "du-du": [(-1.35, .3), (-1.2, .5), (-.8, .7), (-.3, .8), (.3, .76), (.8, .6), (1.2, .4), (1.35, .28)],
    "dia": [(-.5, .4), (-.4, .72), (-.2, 1.05), (0, 1.22), (.2, 1.05), (.4, .72), (.5, .4)],
}


def den_lua(k, x, y, z, dang, r, c, day_=.1, tua_=1.0, o="sang"):
    """Đèn lồng lụa Hội An treo từ (x, y, z) xuống: nan tre căng lụa, đai gỗ, tua chỉ."""
    D = np.array(DANG_DEN[dang])
    top, bot, n = D[-1, 0] * r, D[0, 0] * r, 14
    yc = y - day_ - top - .02
    P = noi_suy(D, 2)
    with k.tai(x, yc, z):
        a = np.arange(2 * n) * TAU / (2 * n)
        go = np.where(np.arange(2 * n) % 2, .93, 1)
        V = np.concatenate([np.c_[np.sin(a) * go * R * r, 0 * a + h * r, np.cos(a) * go * R * r] for h, R in P])
        C = np.concatenate([np.outer(np.where(go < 1, 1.12, .72) * (1.12 - .3 * abs(h) / abs(D[-1, 0])), mau(c)) for h, R in P])
        with k.o(o), k.chat("vai", co=.3):
            m = 2 * n
            k.them(V, [[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j] for i in range(len(P) - 1) for j in range(m)], np.clip(C, 0, 1))
        with k.chat("go-tron", co=.4):
            for h, R in (D[0], D[-1]):
                R = R * r * 1.03
                k.tien("#5a3420", [(h * r - .014, R * .92), (h * r - .01, R), (h * r + .01, R), (h * r + .014, R * .92)], 9)
        k.ong(DAY, [(0, top + .01, 0), (0, top + .02 + day_, 0)], .004, 4)
        if tua_:
            with k.chat("vai", co=.3):
                k.cau(HOE, 0, bot - .035, 0, r * .13, muc=1)
            tua(k, 0, bot - .02, 0, r * 1.1 * tua_, c, r * .13)


MAU_DEN = ("#c2352a", "#d9992c", "#2f7f86", "#a83a6c", "#6a8f3a", "#d4702c", "#6a4a92", "#d8c79a")


@mau_vat("bo-den-hoi-an", ao=.3)
def _(k):
    """Giá gỗ hai tầng treo mười một đèn lồng lụa đủ dáng."""
    W, H = 2.3, 2.15
    with k.chat("go"):
        for s in (-1, 1):
            k.hop(GO_SAM, s * W / 2, H / 2, 0, .07, H, .07, vat=.01).hop(GO_SAM, s * W / 2, .05, 0, .09, .09, .8, vat=.02)
            for t in (-1, 1):
                k.hop(GO_SAM, s * W / 2, .24, t * .15, .04, .045, .42, rx=t * .85, vat=.006)
            k.tien(GO_SAM, [(H, .03), (H + .02, .05), (H + .06, .05), (H + .1, .01)], 10, tam=(s * W / 2, 0))
        k.hop(GO_SAM, 0, H - .05, 0, W + .3, .07, .055, vat=.012).hop(GO_SAM, 0, 1.12, 0, W, .055, .05, vat=.01).hop(GO_SAM, 0, .12, 0, W, .05, .04, vat=.01)
        for s in (-1, 1):  # tay đòn uốn cong đỡ xà
            k.ong(GO_SAM, [(s * W / 2, H - .42, 0), (s * (W / 2 - .1), H - .22, 0), (s * (W / 2 - .3), H - .08, 0)], [.022, .02, .018], 6)
    tren = (("tron", .185), ("tram", .16), ("toi", .195), ("du-du", .17), ("dia", .175), ("tron", .165))
    duoi = (("dia", .17), ("toi", .17), ("tron", .19), ("du-du", .145), ("tram", .15))
    for i, (d, r) in enumerate(tren):
        den_lua(k, (i - 2.5) * .385, H - .085, .02 * (-1) ** i, d, r, MAU_DEN[i], .06 + .05 * (i % 2))
    for i, (d, r) in enumerate(duoi):
        den_lua(k, (i - 2) * .43, 1.093, .02 * (-1) ** i, d, r, MAU_DEN[(i * 3 + 5) % 8], .05 + .05 * (i % 2))


chay("dl-le-hoi", goc_nhon=50)
