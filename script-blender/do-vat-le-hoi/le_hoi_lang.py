"""Bộ lễ hội làng: rồng múa, lân múa, giá đầu lân, mặt nạ, trống lân, kiệu rước, lọng, cờ hội, cổng chào, múa rối nước, đèn Hội An, tò he, diều sáo, hàng Trung thu, ông đồ.

Chạy: python script-blender/do-vat-le-hoi/le_hoi_lang.py [tên mẫu ...]
"""
from contextlib import nullcontext

from chung import *

TRANG, LUC, HOE, SON_TOI, VANG_TOI = "#e6decc", "#2c6b45", "#d8a53c", "#7a1c16", "#9a6a1e"
VANG_2 = [VANG, HOE]
DO_2 = [SON_DO, "#bf3a2c"]


def hai_mat(k, V, F, C):
    """Mặt mỏng nhìn thấy cả hai phía: mỗi phía một bộ đỉnh riêng."""
    k.them(V, F, C)
    k.them(V, [f[::-1] for f in F], C)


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
    k.them(V, F, np.array([mau(c if c2 is None else c2)] * (n + 1) + [mau(c)] * n))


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
        hai_mat(k, V, [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(n)], np.array(C))


def vong_tron(R, y, n=40):
    return [(math.sin(a) * R, y, math.cos(a) * R) for a in np.linspace(0, TAU, n + 1)]


# ===== LÔNG XÙ, THÂN VẢI =====
def long_xu(k, G, H, dai, rong, c, toe=.18, ru=.3, hat_=1, tam_=None, hai=False):
    """Lông xù may viền: mỗi điểm gốc G, hướng H là một túm dẹt vót nhọn; chân túm tối, ngọn sáng. tam_: các túm quay mặt ra xa điểm này. hai: thấy cả từ phía sau."""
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
        if hai:
            k.them(V, [f[::-1] for f in F], C * .85, uv=uv)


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
            F += [[o, o + 1, o + 2, o + 4], [o + 4, o + 2, o + 3]]
            s, i = s + buoc, i + 1
        with k.chat(chat, co=.4):
            hai_mat(k, V, F, np.array(C))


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
        with k.chat("thep"), k.chi("gan"):
            k.ong(INOX, [(p[0], .03, p[2]), (p[0], p[1], p[2])], .016, 7)
        with k.chi("xa"):
            k.hop("#8a4a42", p[0], p[1] / 2, p[2], .04, p[1], .04)
        with k.chat("vai", co=.3):
            k.ong(SON_DO, [(p[0], .62, p[2]), (p[0], 1.22, p[2])], .02, 7)
        with k.chat("cao-su"):
            k.tru(DEN, p[0], .02, p[2], .022, .024, .04, 9)
        if i:
            k.ong(HOE, [than.diem(a, s, .016) for a in np.linspace(-2.1, 2.1, 15)], .014, 4)
    # ngọc châu
    x, y, z = .35, 2.42, 4.75
    with k.chat("thep"), k.chi("gan"):
        k.ong(INOX, [(x, .03, z), (x, y - .2, z)], .015, 7)
    with k.chi("xa"):
        k.hop("#8a4a42", x, y / 2, z, .04, y, .04)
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
        ((0, .1, .8), (.2, .09, .13), tran, .12), ((0, -.09, .7), (.5, .045, .3), van, .25), ((.44, .0, .32), (.09, .09, .16), "#d9826a" if kieu != "den" else "#8a8a88", .4), ((0, .12, -.6), (.6, .6, .14), "#2a1a14", .1)], co=.3, bien=.07)
    with k.chat("son"):
        V, _ = hoa(k, [so_, *doi(bau((.27, .2, .4), (.225, .225, .16))), *doi(bau((.4, .02, .4), (.15, .13, .2))), bau((0, .1, .74), (.12, .085, .1)), *doi(bau((.115, .07, .755), (.075, .06, .065)))],
            .02, int(3000 * d ** .5), [(.13, -.5), (.2, 0), (0, .8)], to=ve, muot=4, tao=[((.12, .06, .83), .03, -.03), ((.2, -.02, .8), (.1, .012, .1), -.012)])
        Q = np.r_[V, V * (-1, 1, 1)]
        for s in (1, -1):  # dây kim tuyến uốn hình ngọn lửa trên má và trán
            for (x0, y0, z0), (x1, y1, z1), c in (((.5, .02, .3), (.5, .5, -.3), van), ((.52, -.1, .15), (.54, .3, -.42), TRANG), ((.1, .6, .4), (.2, .68, -.35), TRANG), ((.24, .5, .4), (.36, .6, -.35), van)):
                D = [len_da(Q, ((x0 + (x1 - x0) * t) * s, y0 + (y1 - y0) * t + .05 * math.sin(t * 13), z0 + (z1 - z0) * t)) for t in np.linspace(0, 1, 13)]
                D = [p for i, p in enumerate(D) if not i or np.linalg.norm(p - D[i - 1]) > 1e-3 and (i < 2 or np.linalg.norm(p - D[i - 2]) > 1e-3)]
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
        with k.chi("gan") if vong in (1, 3) else nullcontext():
            long_xu(k, np.stack([np.sin(a) * R, .15 + np.cos(a) * R * .93, 0 * a + z], 1), np.stack([np.sin(a), np.cos(a) * .92, 0 * a - .6 - vong * .16], 1), dai, .044, c, toe=.12, ru=.25, hat_=10 + vong, tam_=(0, .1, -.45), hai=vong == 3)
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
            with k.chi("gan") if r == 1 else nullcontext():
                vien_long(k, [(x * (1 - r * .1), -.03, z - r * .06) for x, _, z in moi], [(x * .1, -1, .06 - r * .08) for x, _, z in moi], 110 * d, .27, .028, (rau_, lg if kieu == "vang" else VANG_2, rau_)[r], toe=.06, ru=0, hat_=2 + r, tam_=(0, .2, .1))
    with k.chi("xa"):
        for s in (1, -1):
            for c, z, R in (("#ece4d2", .665, .15), ("#a8641c", .672, .09), ("#0d0a09", .679, .055)):  # mắt vẽ bằng tám cạnh chồng lớp
                a = np.arange(8) * TAU / 8
                k.them(np.c_[(.285 + (.665 - z) * -.4) * s + np.cos(a) * R, .21 + np.sin(a) * R, 0 * a + z + np.cos(a) * R * -.25 * s], [list(range(8))], c)


def chan_lan(k, x, z, ry=0.0, rx=0.0, c=VANG, v=DO_2):
    """Chân người múa: quần tua lông, giày vải. Gốc ở hông, cao 0,87 m tới đất."""
    with k.tai(x, .865, z, ry=ry):
        with k.tai(rx=rx), k.chat("vai"):
            k.tien(c, [(-.72, .1), (-.62, .14), (-.4, .15), (-.15, .145), (.05, .14), (.2, .12)], 16, nep=.008, so_nep=5)
            for j, y in enumerate((-.6, -.38, -.16)):
                for d, cc in ((0, TRANG), (-.045, v)):
                    a = np.linspace(0, TAU, 56, endpoint=False)
                    with k.chi("gan") if d else nullcontext():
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


@mau_vat("lan-mua", ao=.45, xa=3200)
def _(k):
    """Lân đỏ vàng hai người múa, đang đứng tấn, đầu hơi nghiêng."""
    than = Than([(0, 1.2, .36), (0, 1.12, .14), (0, .95, -.15), (0, .89, -.45), (0, .93, -.75), (0, .88, -.95), (0, .74, -1.05)], [.3, .38, .42, .43, .42, .36, .24], 3, thang=True)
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


@mau_vat("gia-dau-lan", ao=.35, xa=3000)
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
            dau_lan(k, kieu, .4, .1)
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
        with k.chi("gan"):
            k.ong(SON_DO, [(0, .06, 0), (0, 1.3, 0), (0, 2.48, 0)], .021, 10)
        with k.chi("xa"):
            k.hop(SON_DO, 0, 1.25, 0, .05, 2.4, .05).tien(SON_TOI, [(0, .19), (.05, .17), (.12, .04)], 8)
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
    with k.chat(chat), k.chi("xa"):  # bản xa: năm vuông lồng nhau trên một lưới, hai mặt
        V, F, C = [], [], []
        for q, r in enumerate(np.linspace(-.06, .5 - tam_, 5)):
            c = mau(mau_[::-1][q])
            goc = [(r, r), (1 - r, r), (1 - r, 1 - r), (r, 1 - r)]
            r2 = np.linspace(-.06, .5 - tam_, 5)[min(q + 1, 4)]
            goc2 = [(r2, r2), (1 - r2, r2), (1 - r2, 1 - r2), (r2, 1 - r2)]
            for a, b, c2, d in ([goc] if q == 4 else [[goc[i], goc[(i + 1) % 4], goc2[(i + 1) % 4], goc2[i]] for i in range(4)]):
                n = len(V)
                V += [f(*p) for p in (a, b, c2, d)] * 2
                F += [[n, n + 1, n + 2, n + 3], [n + 7, n + 6, n + 5, n + 4]]
                C += [c] * 8
        k.them(V, F, np.array(C))
    with k.chi("gan"):
        _co_ngu_sac_gan(k, f, mau_, tam_, rang, dai, chat, min_)


def _co_ngu_sac_gan(k, f, mau_, tam_, rang, dai, chat, min_):
    """Phần đầy đủ của cờ ngũ sắc."""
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
                F.append([n, n + 1, n + 2, n + 3, n + 4])
                C += [mau((SON_DO, HOE)[i % 2])] * 2 + [mau((SON_DO, HOE)[i % 2]) * 1.08] * 3
        hai_mat(k, V, F, np.array(C))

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
    tam_cong(k, lambda u, v: g(U(u), W(1 - v)), 6, 10, lambda u, v: HOE if U(u) < .073 or U(u) > .927 or W(1 - v) < .027 else SON_DO, "vai", .003, .6)
    for i, s in enumerate(("LỄ", "HỘI", "ĐẦU", "XUÂN")):
        p = g(.5, .15 + i * .2)
        chu(k, s, p[0], p[1], p[2] + .025, .15, HOE, rong=.42, o="goc", chat="son", day=.004)
    for s in (0, 1):  # hai đuôi nheo của phướn
        tam_cong(k, lambda u, v: g((.5 * s + .5 * u) * (1 - v) + s * v, 1 + .16 * v), 2, 3, HOE, "vai", .003, .6)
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


MAU_DEN = ("#a8241c", "#c0801c", "#1f5f70", "#8a2450", "#54782a", "#bc5a1c", "#4c3478", "#bfa468")
LANH = (2, 4, 6)  # màu lạnh để riêng ô "den": màu tự phát sáng tính chung cả ô, trộn nóng lạnh thì nhợt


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
        den_lua(k, (i - 2.5) * .385, H - .085, .02 * (-1) ** i, d, r, MAU_DEN[i], .06 + .05 * (i % 2), o=("sang", "den")[i in LANH])
    for i, (d, r) in enumerate(duoi):
        den_lua(k, (i - 2) * .43, 1.093, .02 * (-1) ** i, d, r, MAU_DEN[j := (i * 3 + 5) % 8], .05 + .05 * (i % 2), o=("sang", "den")[j in LANH])



# ===== MẶT NẠ =====
def chieu(V, F, ra=.002):
    """f(x, y) -> điểm trên mặt trước của lưới (V, F), nhô ra `ra`; dùng để vẽ nét lên tượng."""
    cay = BVHTree.FromPolygons(np.asarray(V).tolist(), F)

    def f(x, y):
        p, n = cay.ray_cast(Vector((x, y, 9)), Vector((0, 0, -1)))[:2]
        if p is None:
            p, n = cay.find_nearest(Vector((x, y, 0)))[:2]
        return tuple(p + n * ra)
    return f


def mang(k, f, A, B, c, m=3):
    """Mảng màu giữa hai đường cong: A ở dưới, B ở trên, cùng số điểm, đi từ trái sang phải."""
    A, B = np.array(A, float), np.array(B, float)
    n = len(A)
    k.them([f(*(A[i] * (1 - j / m) + B[i] * j / m)) for j in range(m + 1) for i in range(n)],
           [[j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i] for j in range(m) for i in range(n - 1)], c)


def cung_(w, y, vong, n=11, mu=2):
    """Đường cong ngang rộng 2w quanh x = 0, giữa thấp hơn hai đầu `vong`."""
    x = np.linspace(-w, w, n)
    return np.stack([x, y + vong * np.abs(x / w) ** mu], 1)


def mat_giay(k, w, h, d, nen, go=(), dang=None, vet=(), m=9, n=26, dom_=.015):
    """Vỏ mặt nạ giấy bồi hai mặt, vành bầu dục w x h (nửa cỡ), phồng d. go: [(x, y, rx, ry, cao)] gồ lõm, x > 0 thì hai bên. Trả về hàm lớp i -> f(x, y)."""
    def z(x, y):
        r = np.hypot(x / w, y / h) / (dang(np.arctan2(y / h, x / w)) if dang else 1)
        q = d * np.maximum(0, 1 - r * r) ** .7
        for gx, gy, rx, ry, c in go:
            for s in ((1, -1) if gx > 0 else (1,)):
                q = q + c * np.exp(-2 * (((x - s * gx) / rx) ** 2 + ((y - gy) / ry) ** 2)) * np.maximum(0, 1 - r ** 6)
        return q
    a, r = np.arange(n) * TAU / n, np.sin(np.linspace(0, math.pi / 2, m + 1))[1:]
    R = np.outer(r, dang(a) if dang else np.ones(n))
    X, Y = np.r_[0, (R * np.cos(a) * w).ravel()], np.r_[0, (R * np.sin(a) * h).ravel()]
    V = np.stack([X, Y, z(X, Y)], 1)
    F = [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)] + [[1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n] for j in range(m - 1) for i in range(n)]
    with k.chat("son"):
        k.them(V, F, to_mau(V, nen, vet, co=.6, bien=.04))
        with k.chi("gan"):
            k.them(V - (0, 0, dom_ * 1.2), [f[::-1] for f in F], "#c2b494")
        k.ong(mau(nen) * .75, np.r_[V[-n:], V[-n:][:1]], .018, 4)
    return lambda i=1: lambda x, y: (x, y, float(z(x, y)) + dom_ * i)


def mat_ve(k, L, x, y, rx, ry, c="#17120f", tr="#efe8da", rz=0.0, vien="#17120f"):
    """Đôi mắt vẽ: viền, tròng trắng, con ngươi, đốm sáng."""
    for s in (1, -1):
        dom(k, L(1), s * x, y, rx * 1.18, ry * 1.25, vien, s * rz, 12)
        dom(k, L(2), s * x, y, rx, ry, tr, s * rz, 12)
        dom(k, L(3), s * x * .97, y, min(rx, ry) * .72, min(rx, ry) * .72, c, n=10)
        dom(k, L(4), s * x * .97 + rx * .15, y + ry * .25, ry * .18, ry * .18, "#ffffff", n=6)


def mat_na(k, kieu):
    """Mặt nạ giấy bồi Trung thu, bán kính chừng 1 đơn vị, tâm ở gốc, mặt nhìn về +z. Thu nhỏ bằng k.tai."""
    DEN_, DO, HONG = "#17120f", "#b3281f", "#cf7466"
    with k.chat("son"):
        doi_net = lambda L, Q, w, c, i=1: [net(k, L(i), [(s * x, y) for x, y in Q], w, c) for s in (1, -1)]
        if kieu in ("teu", "dia"):
            dia = kieu == "dia"
            L = mat_giay(k, .95 if dia else .82, .92 if dia else 1, .5, "#d98a72" if dia else "#dfae8c", [(.44, -.2, .3, .28, .16), (0, .0, .17, .2, .26), (0, -.72, .3, .2, .1), (.35, .26, .2, .14, -.06)])
            for s in (1, -1):
                dom(k, L(), s * .47, -.17, .19, .17, "#c4452f" if dia else "#cf6a55", c2="#b3281f")
                k.cau("#d98a72" if dia else "#dfae8c", s * (.96 if dia else .84), .0, .06, .1, .24, .08, 1)
            if dia:
                doi_net(L, [(.2, .19), (.32, .3), (.46, .28), (.56, .15)], .035, DEN_)
                doi_net(L, [(.14, .45), (.3, .57), (.5, .55), (.64, .42)], [.05, .08, .07, .02], DEN_)
            else:
                mat_ve(k, L, .33, .2, .16, .09)
                doi_net(L, [(.14, .42), (.3, .5), (.5, .46), (.6, .36)], [.02, .045, .035, .01], DEN_)
            mang(k, L(), cung_(.42, -.62, .28), cung_(.42, -.42, .08), DO)
            mang(k, L(2), cung_(.36, -.49, .14), cung_(.36, -.43, .08), "#efe8da", 2)
            net(k, L(3), cung_(.46, -.41, .09), .02, "#7a1c16")
            for x, y in ((0, .8), (.6, .56), (-.6, .56)) if not dia else ((.72, .38), (-.72, .38)):
                dom(k, L(), x, y, .2, .13, DEN_, 0 if not x else -.8 * np.sign(x))
        elif kieu == "tho":
            L = mat_giay(k, .8, .85, .5, "#e6dfd2", [(.24, -.3, .24, .22, .16), (0, -.12, .12, .1, .16), (.36, .2, .2, .16, -.05)])
            tai(k, (.3, .68, .1), (.44, 1.75, -.05), .42, sau=.25, huong=(.1, 0, 1), c="#e6dfd2", c2="#d58f8c", day=.03)
            mat_ve(k, L, .36, .16, .15, .16, "#7a1c16")
            dom(k, L(), 0, -.12, .1, .07, HONG)
            for s in (1, -1):
                dom(k, L(), s * .52, -.2, .15, .12, "#dfa396", c2=HONG)
                for i in range(3):
                    net(k, L(), [(s * .2, -.32 - i * .06), (s * .4, -.32 - i * .1), (s * .62, -.28 - i * .13)], .01, "#6a5a50")
            net(k, L(), [(0, -.17), (0, -.3)], .014, DEN_)
            doi_net(L, [(0, -.3), (.1, -.38), (.22, -.33)], .018, DEN_)
            k.hop("#efe8da", 0, -.45, .52, .14, .16, .04, vat=.02)
        elif kieu in ("ho", "meo"):
            ho = kieu == "ho"
            nen = "#cf8420" if ho else "#e2d8c4"
            L = mat_giay(k, .92, .85, .48, nen, [(.2, -.32, .22, .18, .18), (0, -.08, .13, .16, .16), (.4, .2, .2, .16, -.05)], vet=[((.2, -.38, 0), (.3, .22, 9), "#e6dcc4", .3), ((.38, .32, 0), (.2, .14, 9), "#e6dcc4", .3)] if ho else [((.6, .5, 0), (.5, .5, 9), "#3a3430", .1)])
            if ho:
                tai(k, (.55, .55, .1), (.86, .98, .0), .5, sau=.3, huong=(.1, 0, 1), c=nen, c2="#d9a29a", day=.03, vong=1)
            else:
                tai(k, (.52, .5, .12), (.72, 1.2, .0), .55, sau=.25, huong=(.1, 0, 1), c="#3a3430", c2="#d9a29a", day=.03, vong=0)
            mat_ve(k, L, .38, .13, .17, .13, tr="#e8d9a0" if ho else "#b9c47a", rz=.25)
            dom(k, L(), 0, -.12, .13, .08, "#7a2a22" if ho else HONG)
            net(k, L(), [(0, -.18), (0, -.34)], .018, DEN_)
            doi_net(L, [(0, -.34), (.14, -.43), (.32, -.36), (.4, -.26)], [.022, .028, .024, .01], DEN_)
            for s in (1, -1):
                for i in range(3):
                    if ho:
                        net(k, L(), [(s * .9, .1 - i * .22), (s * .72, .05 - i * .2), (s * .56, .02 - i * .17)], [.05, .045, .006], DEN_)
                    net(k, L(2), [(s * .26, -.28 - i * .06), (s * .5, -.26 - i * .1), (s * .74, -.18 - i * .15)], .009, "#efe8da" if ho else DEN_)
            if ho:  # vằn trán hình chữ vương
                for y, w in ((.74, .2), (.58, .26), (.42, .16)):
                    net(k, L(), cung_(w, y, .05, 7), [.005, .03, .04, .045, .04, .03, .005], DEN_)
                net(k, L(2), [(0, .8), (0, .38)], .03, DEN_)
                for s in (1, -1):
                    dom(k, L(), s * .12, -.5, .045, .08, "#efe8da")
        elif kieu == "su-tu":
            L = mat_giay(k, .95, .85, .5, SON_DO, [(.42, .22, .26, .24, .12), (0, -.06, .24, .16, .3), (.5, -.25, .24, .2, .12), (0, .62, .2, .22, .14)], vet=[((0, -.5, 0), (.6, .3, 9), "#e6dcc4", .1)])
            tai(k, (.75, .4, .1), (1.2, .62, .0), .42, sau=.3, huong=(.1, 0, 1), c=SON_DO, c2=HOE, day=.03)
            mat_ve(k, L, .4, .22, .2, .2, vien=HOE)
            doi_net(L, [(.1, .4), (.3, .56), (.55, .54), (.74, .36)], [.03, .07, .07, .02], "#efe8da")
            dom(k, L(), 0, -.06, .22, .12, LUC)
            mang(k, L(), cung_(.6, -.62, .3), cung_(.6, -.4, .06), "#4a1410")
            mang(k, L(2), cung_(.54, -.52, .18), cung_(.54, -.4, .06), "#efe8da", 2)
            for i in range(9):
                x = (i - 4) * .12
                net(k, L(3), [(x, -.41 + .06 * (x / .54) ** 2), (x, -.52 + .18 * (x / .54) ** 2)], .008, DEN_)
            dom(k, L(), 0, .66, .13, .13, HOE)
            for s in (1, -1):
                xoan(k, L(), s * .66, -.14, .17, HOE, s)
                xoan(k, L(), s * .32, .74, .12, HOE, -s)
        elif kieu == "lon":
            L = mat_giay(k, .88, .84, .5, "#d99a92", [(.45, -.2, .28, .26, .12), (.36, .2, .18, .14, -.05)])
            tai(k, (.42, .62, .15), (.86, .98, .28), .5, sau=.25, huong=(.1, -.2, 1), c="#d99a92", c2="#b86a68", day=.03, cup=.12, vong=.4)
            mat_ve(k, L, .36, .2, .12, .13)
            for s in (1, -1):
                dom(k, L(), s * .56, -.14, .15, .13, "#cf7a74", c2="#c2504a")
            net(k, L(), cung_(.34, -.55, .13), .022, "#7a2a22")
            doi_net(L, [(.22, .42), (.36, .48), (.5, .42)], .018, DEN_)
        elif kieu == "trau":
            L = mat_giay(k, .72, .92, .5, "#5c5750", [(0, -.5, .5, .3, .16), (.34, .22, .2, .16, -.05), (0, .5, .3, .3, .08)], vet=[((0, -.56, 0), (.52, .3, 9), "#a58f80", .2)])
            tai(k, (.62, .3, .1), (1.16, .2, .05), .34, sau=.3, huong=(0, .1, 1), c="#5c5750", c2="#a57a72", day=.03)
            for s in (1, -1):
                k.ong("#2f2a26", [(s * .4, .62, .1), (s * .85, .78, .06), (s * 1.08, 1.1, .02), (s * .92, 1.42, .06)], [.15, .13, .09, .015], 8, c2="#8a8070")
                dom(k, L(), s * .2, -.46, .07, .055, DEN_, s * .5)
            mat_ve(k, L, .36, .2, .15, .13)
            net(k, L(), cung_(.32, -.74, .08), .022, DEN_)
            k.vanh(HOE, 0, -.6, .62, .1, .02, rx=1.3, canh=12, ngang=4)


def mui_lon(k):
    """Mõm lợn: trụ dẹt hai lỗ mũi, đặt chồng lên mặt nạ lợn."""
    with k.chat("son"), k.tai(0, -.14, .4, rx=math.pi / 2):
        k.tien("#cc8078", [(.08, .28, .22), (.24, .27, .21), (.28, .23, .17)], 16)
        for s in (1, -1):
            k.cau("#6a2a28", s * .1, .28, 0, .045, .015, .07, 1)


def quat_mo(k, dai=.42):
    """Quạt mo cau: bản quạt loe cong nhẹ, cán liền, gân dọc. Gốc ở đầu cán, quạt chỉ lên +y, mặt trước +z."""
    W = lambda v: np.interp(v, [0, .05, .26, .34, .5, .75, .92, 1], [.016, .021, .024, .06, .118, .15, .14, .1])
    f = lambda u, v: ((2 * u - 1) * W(v), v * dai - .035 * (2 * u - 1) ** 2 * (v > .9), .03 * (2 * u - 1) ** 2 * min(1, v * 2) + .02 * math.sin(v * 3))
    tam_cong(k, f, 12, 14, lambda u, v: tron("#b39058", "#8f6a3a", .5 + .5 * math.sin(u * 40 + math.sin(v * 5))) * (.92 if u in (0, 1) else 1), "go-tron", .006, .8)
    with k.chat("go-tron"), k.chi("gan"):
        for v, w in ((.31, .05), (.36, .075)):  # khâu lạt chỗ bó cán
            k.ong(DAY, [(x, v * dai, .012 + .03 * (x / w) ** 2 * .5) for x in np.linspace(-w, w, 7)], .003, 4)


@mau_vat("mat-na-ong-dia", ao=.25, xa=1400)
def _(k):
    """Mặt nạ Ông Địa trùm đầu bằng giấy bồi, rộng 0,6 m, đặt trên đôn gỗ thấp; quạt mo dựng bên cạnh."""
    with k.chat("go"):
        k.hop(GO_SAM, .06, .2, 0, .86, .035, .46, vat=.008)
        for x in (-.31, .43):
            for z in (-.17, .17):
                k.hop(GO_SAM, x, .092, z, .05, .184, .05, vat=.006)
        for z in (-.17, .17):
            k.hop(GO_SAM, .06, .155, z, .74, .05, .025, vat=.004)
    DA, DA2 = "#cf7f66", "#b8432f"
    with k.tai(-.06, .475, -.02, rx=-.06):
        with k.chat("son"):
            V, F = hoa(k, [bau((0, .0, 0), (.27, .262, .245)), bau((0, .09, .05), (.215, .17, .185)), *doi(bau((.125, -.055, .14), (.115, .1, .105))), bau((0, -.185, .11), (.14, .075, .11)), bau((0, -.005, .262), (.055, .046, .05)), *doi(bau((.045, -.018, .245), (.03, .026, .03))),
                               *doi(bau((.275, -.01, -.02), (.028, .095, .055), (0, .3, 0))), *doi(bau((.283, -.095, -.0), (.024, .036, .03)))], .0085, 7000, [(-.0, -.25), (0, 0), (0, .27)], muot=5,
                       to=lambda V: to_mau(V, DA, [((.145, -.045, .22), (.085, .075, .12), DA2, .6), ((0, -.02, .3), (.05, .04, .06), "#c25a44", .5), ((0, .17, .17), (.16, .08, .15), "#dc9a80", .8), ((0, -.27, 0), (.24, .035, .2), "#2a1a14", .1)], .3, .04),
                       tao=[((0, -.115, .24), (.13, .035, .1), -.03), ((.1, .055, .23), (.075, .03, .1), -.014), ((0, .15, .23), (.1, .012, .1), -.006), ((0, .185, .21), (.08, .01, .1), -.005), ((.285, -.0, .02), (.03, .05, .02), -.02)])
            f, f2, f3 = (chieu(V, F, q) for q in (.0025, .005, .0075))
            mang(k, f, cung_(.135, -.185, .125, 17), cung_(.135, -.088, .028, 17), "#3a100d", 5)
            mang(k, f2, cung_(.075, -.176, .04, 11), cung_(.075, -.15, .014, 11), "#c2514a", 2)
            mang(k, f2, cung_(.118, -.112, .045, 15), cung_(.118, -.089, .022, 15), "#ece4d0", 2)
            for i in range(9):
                x = (i - 4) * .025
                net(k, f3, [(x, -.09 + 1.6 * x * x), (x, -.111 + 3.2 * x * x)], .0012, "#7a5a48")
            net(k, f3, cung_(.146, -.084, .034, 17), .0065, "#8f2018")
            net(k, f3, cung_(.146, -.192, .142, 17), .0065, "#8f2018")
            for s in (1, -1):
                q = lambda P: [(s * x, y) for x, y in P]
                net(k, f2, q(noi_suy([(.045, .042), (.075, .072), (.115, .078), (.155, .06), (.178, .032)], 3)), np.interp(np.linspace(0, 1, 13), [0, .4, 1], [.003, .009, .002]), "#17120f")
                for j in range(3):
                    net(k, f, q([(.185, .035 - j * .012), (.2, .045 - j * .02), (.215, .05 - j * .028)]), [.0025, .002, .0005], "#8a3a2a")
                net(k, f2, q(noi_suy([(.035, .118), (.075, .15), (.125, .155), (.175, .125), (.195, .098)], 3)), np.interp(np.linspace(0, 1, 13), [0, .3, .7, 1], [.006, .017, .014, .001]), "#17120f")
                k.cau("#17120f", s * .2, .175, -.02, .055, .06, .06, 1)  # búi tóc trái đào hai bên
                k.vanh(SON_DO, s * .185, .15, -.015, .045, .009, rz=-s * .75, canh=14, ngang=5)
            dom(k, f, 0, .2, .02, .02, SON_DO, n=14)
            for i in range(4):
                dom(k, f, .034 * math.sin(i * math.pi / 2), .2 + .026 * math.cos(i * math.pi / 2), .008, .008, HOE, n=8)
        with k.chi("xa"):
            k.them([(-.12, -.07, .285), (-.07, -.16, .265), (.07, -.16, .265), (.12, -.07, .285)], [[0, 1, 2, 3]], "#ece4d0")
    with k.tai(.37, .218, .06, rx=-.32, rz=-.12, ry=-.25):
        quat_mo(k)
        with k.chat("go-tron"):  # que chống sau quạt
            for s in (1, -1):
                k.ong(GO_SAM, [(s * .02, .27, -.004), (s * .06, .055, -.17)], .007, 6)


@mau_vat("mat-na-giay-boi", ao=.3, xa=1500)
def _(k):
    """Giá tre treo tám mặt nạ giấy bồi Trung thu."""
    W, H = 1.5, 1.62
    for s in (-1, 1):
        cay_tre(k, (s * W / 2, 0, .24), (s * W / 2, H + .08, -.03), .021, 7)
        cay_tre(k, (s * W / 2, 0, -.34), (s * W / 2, H, -.03), .019, 7)
        cay_tre(k, (s * W / 2, .3, .24), (s * W / 2, .3, -.3), .013, 3)
        buoc(k, (s * W / 2, H - .04, -.02), (0, 1, 0), .034, 5)
    z_ = lambda y: .24 - .27 * y / (H + .08)
    for y in (H - .02, .98, .38):
        cay_tre(k, (-W / 2 - .1, y, z_(y) + .03), (W / 2 + .1, y, z_(y) + .03), .016, 8)
        for s in (-1, 1):
            buoc(k, (s * W / 2, y, z_(y) + .015), (1, 1.2 * s, 0), .03, 3, .004)
    for i, kieu in enumerate(("teu", "ho", "tho", "su-tu", "dia", "lon", "trau", "meo")):
        x, hang = (i % 4 - 1.5) * .37, i // 4
        y = (H - .02, .98)[hang]
        yc = y - (.33 if kieu == "tho" else .26 if kieu == "trau" else .22)
        with k.tai(x, yc, z_(yc) + .05, rx=-.1, s=.135):
            mat_na(k, kieu)
            if kieu == "lon":
                mui_lon(k)
        with k.chat("vai"), k.chi("gan"):
            for s in (-1, 1):
                k.ong("#8a2a22", [(x + s * .11, yc + .02, z_(yc) + .05), (x + s * .05, y - .02, z_(y) + .03), (x, y + .018, z_(y) + .03)], .003, 4)


# ===== TRỐNG, CHIÊNG =====
def trong_cai(k, r, h, c=SON_DO, van=True):
    """Trống cái đứng, đáy ở y = 0: tang mít sơn đỏ phình bụng, mặt da trâu, hai hàng đinh tre, vòng tay cầm."""
    with k.chat("son"):
        P = [(0, r * .98), (h * .03, r), (h * .13, r * 1.06), (h * .3, r * 1.14), (h * .5, r * 1.17), (h * .7, r * 1.14), (h * .87, r * 1.06), (h * .97, r), (h, r * .98)]
        k.tien(np.array([mau(c) * t for t in (.7, .85, .95, 1, 1.05, 1, .95, .85, .7)]), P, 24)
        fr = lambda y: float(np.interp(y, [p[0] for p in P], [p[1] for p in P]))
        for y in (h * .16, h * .84):
            k.vanh(HOE, 0, y, 0, fr(y), r * .018, canh=26, ngang=5)
        if van:  # mây vàng vẽ quanh tang
            for j in range(6):
                f = lambda x, y, a=j * TAU / 6: quanh(fr(y) + r * .006, a)(x, y)
                dom(k, f, 0, h * .5, r * .13, r * .13, HOE, n=12, c2="#b8761f")
                for s in (-1, 1):
                    xoan(k, f, s * r * .3, h * .5, r * .17, HOE, -s, math.pi / 2 - s * math.pi / 2)
    with k.chat("da-thu"):
        for y, s in ((h, 1), (0, -1)):
            P = [(y - s * h * .075, fr(h * .925) * 1.012), (y - s * h * .02, r * 1.02), (y + s * h * .008, r * .97), (y + s * h * .01, r * .5), (y + s * h * .01, 0)]
            M = [mau("#c7ae82") * t for t in (.8, .95, 1, .97, .85)]
            tien_tho(k, M if s > 0 else M[::-1], P if s > 0 else P[::-1], 32)
    with k.chat("go-tron"), k.chi("gan"):
        for y in (h * .945, h * .055):
            for i in range(36):
                a = i * TAU / 36
                k.cau("#4a2a18", math.sin(a) * fr(y) * 1.015, y, math.cos(a) * fr(y) * 1.015, r * .022, muc=0)
    with k.chat("thep"):
        for i in range(4):
            a = i * TAU / 4 + math.pi / 4
            with k.tai(math.sin(a) * r * 1.18, h * .6, math.cos(a) * r * 1.18, ry=a):
                k.vanh("#4a4a4c", 0, -r * .1, r * .02, r * .1, r * .014, rx=math.pi / 2, canh=14, ngang=5).cau("#4a4a4c", 0, 0, 0, r * .035, muc=1)


def thanh_la(k, r):
    """Thanh la đồng treo bằng dây đỏ: tâm ở gốc, mặt nhìn +z, thành quay ra sau."""
    with k.tai(rx=math.pi / 2), k.chat("dong"):
        D = mau("#c08f38")
        tien_tho(k, [D * t for t in (.75, .9, 1.1, 1, .85, 1.08, .9, 1.1, 1.15)], [(-r * .22, r * .93), (-r * .04, r), (0, r * .97), (r * .004, r * .8), (0, r * .78), (r * .006, r * .76), (r * .01, r * .5), (r * .012, r * .3), (r * .014, 0)], 32)
        tien_tho(k, D * .55, [(r * .002, 0), (-r * .02, r * .92), (-r * .22, r * .92)], 32)
    with k.chat("vai"):
        for s in (-1, 1):
            k.ong(SON_DO, [(s * r * .45, r * .82, -r * .08), (s * r * .3, r * 1.3, -r * .04)], r * .022, 5)


def dui_trong(k, a, b, r=.016, boc=SON_DO):
    """Dùi trống gỗ, đầu b bọc vải."""
    a, b = np.array(a, float), np.array(b, float)
    with k.chat("go-tron"):
        k.ong("#b08a58", [a, a * .5 + b * .5, b], [r * .8, r, r], 7)
    if boc:
        with k.chat("vai"):
            k.ong(boc, [a * .22 + b * .78, a * .18 + b * .82, a * .03 + b * .97, b * 1.02 - a * .02], [r, r * 1.8, r * 1.8, r], 9)


@mau_vat("xe-trong-lan", ao=.45, xa=2600)
def _(k):
    """Xe đẩy trống lân hai bánh: trống cái, chũm choẹ, thanh la, cờ đuôi nheo. Càng đẩy ở phía sau."""
    W, D, Y = .95, 1.5, .52
    with k.chat("son"):
        for s in (-1, 1):
            k.hop(SON_TOI, s * (W / 2 - .03), Y - .04, 0, .06, .08, D, vat=.008)
            k.ong(SON_TOI, [(s * .36, Y - .03, -D / 2), (s * .36, Y + .12, -D / 2 - .28), (s * .36, Y + .32, -D / 2 - .5)], .022, 8)
            k.hop(SON_TOI, s * .36, (Y - .06) / 2, D / 2 - .12, .05, Y - .06, .05, vat=.006)
        for z in (-D / 2 + .03, 0, D / 2 - .03):
            k.hop(SON_TOI, 0, Y - .045, z, W - .08, .06, .05, vat=.006)
        k.hop(SON_TOI, 0, .16, D / 2 - .12, .7, .04, .035, vat=.005)
    with k.chat("vai"):
        k.ong(DEN, [(-.4, Y + .32, -D / 2 - .5), (.4, Y + .32, -D / 2 - .5)], .024, 8)
    with k.chat("go"):
        for i in range(7):
            k.hop(tron(GO, GO_SANG, (i * .37) % 1), (i - 3) * .135, Y + .012, 0, .13, .024, D, vat=.004)
    with k.chat("thep"):
        k.ong("#55575a", [(-W / 2 - .1, .33, -.12), (W / 2 + .1, .33, -.12)], .018, 8)
        for s in (-1, 1):
            k.hop("#55575a", s * (W / 2 - .03), .41, -.12, .04, .18, .06, vat=.005)
    for s in (-1, 1):
        banh_xe(k, s * (W / 2 + .065), .33, -.12, .33, nan=16)
    # diềm vải đỏ quanh sàn xe
    for s, ry, w in ((1, 0, W), (-1, math.pi, W)):
        with k.tai(0, Y + .02, s * (D / 2 + .012), ry=ry):
            tam_cong(k, lambda u, v: ((u - .5) * (w + .02), -.26 * (1 - v), .012 * math.sin(u * 26) * (1 - v)), 26, 3, lambda u, v: HOE if v == 0 else SON_DO, "vai", .003, .5)
            dien_tua(k, [((u - .5) * (w + .02), -.255, .006) for u in (0, .5, 1)], .06, VANG_2, 24)
    chu(k, "TRỐNG HỘI LÀNG", 0, Y - .09, D / 2 + .035, .085, HOE, rong=.8, o="goc", chat="son", day=.004)
    # giá trống và trống cái
    with k.tai(0, Y + .024, .12):
        with k.chat("son"):
            for i in range(4):
                a = i * TAU / 4 + math.pi / 4
                k.ong(SON_TOI, [(math.sin(a) * .42, .0, math.cos(a) * .42), (math.sin(a) * .39, .16, math.cos(a) * .39), (math.sin(a) * .43, .34, math.cos(a) * .43)], [.03, .026, .02], 7)
            k.vanh(SON_TOI, 0, .15, 0, .38, .02, canh=24, ngang=6)
        with k.tai(0, .17, 0):
            trong_cai(k, .36, .62)
            dui_trong(k, (-.3, .655, -.08), (.12, .655, .16))
            dui_trong(k, (.28, .655, -.14), (-.08, .655, -.24))
    # khung treo thanh la phía sau, móc chũm choẹ
    z = -D / 2 + .16
    with k.chat("son"):
        for s in (-1, 1):
            k.ong(SON_DO, [(s * .4, Y + .02, z), (s * .4, 1.62, z)], .019, 8)
            k.tien(HOE, [(1.62, .02), (1.64, .034), (1.67, .03), (1.72, .003)], 9, tam=(s * .4, z))
        k.ong(SON_DO, [(-.47, 1.56, z), (.47, 1.56, z)], .019, 8)
    with k.tai(-.02, 1.27, z):
        thanh_la(k, .2)
    with k.tai(.27, .02, 0):
        dui_trong(k, (0, 1.53, z + .03), (0, 1.3, z + .03), .011)
    for s, x in ((1, -.33), (-1, -.33)):
        chum_choe(k, x + .02, Y + .026 + (.0 if s > 0 else .02), z + .16 + (.03 if s < 0 else 0), .15, rz=.0 if s > 0 else .1)
    for x, zz, c, c2, ry in ((-.44, D / 2 - .06, SON_DO, HOE, -.5), (.44, D / 2 - .06, HOE, SON_DO, -.3), (-.4, z, "#3a7a4a", HOE, -.6), (.4, z, "#2f6a96", HOE, -.4)):
        y0, y1 = (Y, 2.1) if zz > 0 else (1.6, 2.45)
        with k.chat("go-tron"):
            k.ong(TRE, [(x, y0, zz), (x, y1, zz)], .011, 6, c2=TRE_SANG)
        co_duoi_nheo(k, (x, y1 - .2, zz), .62, .36, c, c2, ry)


# ===== RỒNG GỖ CHẠM =====
def dau_rong_go(k, c="#c98f2a", c2=SON_DO, tg=1300, bom=True, sung=HOE):
    """Đầu rồng gỗ sơn, dài 1 đơn vị, cổ ở gốc, mõm về +z."""
    with k.chat("son"):
        V, F = hoa(k, [loft([(0, -.05, .19, .19, .19), (.04, .18, .24, .22, .19), (.06, .4, .21, .17, .12), (.05, .62, .16, .1, .06), (.06, .84, .16, .1, .06), (.05, .96, .1, .06, .05)], 18),
                       *doi(bau((.13, .22, .34), (.09, .07, .13))), *doi(bau((.2, -.02, .2), (.08, .13, .16))), *doi(bau((.08, .14, .87), (.07, .06, .08)))], .022, tg, [(0, -.05), (.05, .5), (.05, .96)], muot=3,
                   to=lambda V: to_mau(V, c, [((0, 0, .72), (.3, .035, .4), c2, .3), ((.09, .15, .93), (.09, .06, .1), c2, .4), ((.21, -.02, .2), (.12, .12, .13), c2, .6)], .3, .06), tao=[((.09, .14, .96), .035, -.03)])
        with k.tai(0, -.06, .16, rx=.36):  # hàm dưới, lưỡi, răng
            V, F = loft([(0, -.06, .16, .05, .09), (0, .2, .16, .03, .08), (0, .48, .15, .03, .07), (.02, .66, .09, .03, .05)], 12, 2)
            k.them(V, F, c)
            k.ong("#a83a34", [(0, .05, .05), (0, .08, .35), (0, .13, .6), (0, .2, .68)], [.08, .08, .06, .01], 7, det=.3)
            for s in (1, -1):
                for z in (.3, .42, .54):
                    k.ong(TRANG, [(s * .12, .02, z), (s * .12, .11, z)], [.022, .003], 4)
        for s in (1, -1):
            for z, h in ((.5, .08), (.62, .08), (.74, .08), (.86, .14)):
                k.ong(TRANG, [(s * .135, .0, z), (s * .13, -h, z + .01)], [.026, .003], 4)
            k.cau("#ece6d6", s * .165, .2, .44, .062, .062, .06, 1).cau("#14100e", s * .19, .205, .485, .03, .034, .03, 1)
            k.ong(sung, [(s * .1, .22, .16), (s * .15, .4, -.0), (s * .19, .54, -.2), (s * .17, .66, -.38)], [.045, .036, .026, .005], 6)
            k.ong(sung, [(s * .165, .44, -.06), (s * .24, .56, -.06)], [.026, .004], 5)
            k.ong(HOE, [(s * .13, .1, .92), (s * .3, .13, .88), (s * .42, .05, .7), (s * .48, .12, .5)], [.022, .02, .015, .003], 5)
            if bom:  # bờm tia lửa, râu cằm
                for j, (x, y, l) in enumerate(((.15, .2, .42), (.21, .1, .46), (.23, -.03, .44), (.2, -.15, .38))):
                    k.ong((c2, HOE)[j % 2], [(s * x, y, .08), (s * (x + .1), y * 1.35, -.1), (s * (x + .1), y * 1.7 + .02, -.24), (s * (x + .2), y * 2.1 + .06, -.08 - l * .75)], [.06, .06, .045, .004], 5, det=.45)
        if bom:
            k.ong(c2, [(0, .22, .1), (0, .32, -.1), (0, .36, -.3), (0, .5, -.42)], [.05, .06, .045, .004], 5, det=.5)
            for x in (-.08, 0, .08):
                k.ong(HOE, [(x, -.24, .5), (x * 1.4, -.38, .52), (x * 1.6, -.52, .46)], [.035, .03, .003], 5)


def cham(k, f, w, h, c=HOE, hoa_=True):
    """Hoạ tiết chạm đối xứng trong ô w x h: bông hoa giữa, mây xoắn toả hai bên."""
    r = h * .32
    if hoa_:
        dom(k, f, 0, 0, r, r, c, n=8, c2=mau(c) * .7)
    m = max(1, int((w / 2 - r) / (r * 2.1)))
    for s in (-1, 1):
        for j in range(m):
            xoan(k, f, s * (r * 1.5 + (j + .5) * r * 2), 0, r * .95, c, -s * (-1) ** j, math.pi / 2 - s * math.pi / 2, n=11)


@mau_vat("kieu-ruoc", ao=.4, xa=3200)
def _(k):
    """Kiệu bát cống: hai đòn dọc đầu rồng, bốn đòn con ngang vai, ngai thờ, bốn lọng nhỏ. Kê trên hai mễ gỗ."""
    Y = .8
    with k.chat("son"):
        for z in (-.62, .62):  # mễ kê kiệu
            k.hop(SON_TOI, 0, Y - .085, z, 1.1, .07, .1, vat=.01)
            for s in (-1, 1):
                for t in (-1, 1):
                    k.hop(SON_TOI, s * .46, (Y - .11) / 2, z + t * .1, .055, Y - .1, .05, rx=-t * .16, vat=.008)
            k.hop(SON_TOI, 0, .22, z, .9, .05, .04, vat=.006)
        for s in (-1, 1):
            k.ong(SON_DO, [(s * .42, Y, -1.72), (s * .42, Y, 0), (s * .42, Y, 1.72)], .048, 12)
            for z in (-1.7, -1.32, -.98, -.74, .74, .98, 1.32, 1.7):
                k.ong(HOE, [(s * .42, Y, z - .025), (s * .42, Y, z + .025)], .054, 12)
            with k.tai(s * .42, Y, 1.7, s=.42):
                dau_rong_go(k, tg=900)
            k.ong(HOE, [(s * .42, Y, -1.7), (s * .42, Y + .02, -1.86), (s * .42, Y + .12, -1.98), (s * .42, Y + .27, -1.96), (s * .42, Y + .3, -1.86)], [.05, .05, .042, .03, .006], 7)  # đuôi rồng
            for h, dz in ((.1, -.08), (.18, -.02), (-.06, -.1)):
                k.ong(SON_DO, [(s * .42, Y + h * .6, -1.85), (s * .42, Y + h, -1.98), (s * .42, Y + h + .1, -2.06 + dz)], [.03, .028, .003], 5, det=.4)
        for z in (-1.14, 1.14):  # đòn ngang và đòn con trên vai phu kiệu
            k.ong(SON_DO, [(-1.0, Y + .085, z), (0, Y + .085, z), (1.0, Y + .085, z)], .04, 10)
            for s in (-1, 1):
                buoc(k, (s * .42, Y + .045, z), (1, 0, s), .075, 4, .01, SON_TOI, "vai")
                x = s * .92
                k.ong(SON_DO, [(x, Y + .16, z - .42), (x, Y + .16, z + .42)], .034, 9)
                for t in (-1, 1):
                    k.ong(HOE, [(x, Y + .16, z + t * .4), (x, Y + .16, z + t * .44), (x, Y + .175, z + t * .5)], [.038, .04, .012], 9)
                buoc(k, (x, Y + .122, z), (1, 0, s), .062, 4, .009, SON_TOI, "vai")
        # bệ kiệu thắt cổ bồng
        y = Y + .05
        for h, w, d, c in ((.05, 1.06, 1.36, SON_DO), (.03, 1.0, 1.3, HOE), (.12, .92, 1.22, SON_DO), (.03, 1.0, 1.3, HOE), (.06, 1.08, 1.38, SON_DO), (.02, 1.02, 1.32, "#8f2018")):
            k.hop(c, 0, y + h / 2, 0, w, h, d, vat=.008)
            y += h
        S = y  # mặt kiệu
        for ry, w, d in ((0, .92, .611), (math.pi, .92, .611), (math.pi / 2, 1.22, .461), (-math.pi / 2, 1.22, .461)):
            with k.tai(0, Y + .19, 0, ry=ry):
                cham(k, phang(d + .004), w * .92, .11)
        for ry, w, d in ((0, 1.08, .69), (math.pi, 1.08, .69), (math.pi / 2, 1.38, .54), (-math.pi / 2, 1.38, .54)):
            with k.tai(0, Y + .31, 0, ry=ry):
                cham(k, phang(d + .003), w * .9, .05)
        for sx in (-1, 1):
            for sz in (-1, 1):  # trụ góc lan can
                k.hop(SON_DO, sx * .49, S + .12, sz * .64, .05, .24, .05, vat=.008)
                k.tien(HOE, [(S + .24, .02), (S + .26, .036), (S + .29, .034), (S + .34, .004)], 9, tam=(sx * .49, sz * .64))
        for sx in (-1, 1):
            for h, r in ((.2, .016), (.05, .012)):
                k.hop(HOE, sx * .49, S + h, 0, r * 2, r * 2, 1.24, vat=.004)
            for i in range(9):
                k.tien((HOE, SON_DO)[i % 2], [(S + .05, .01), (S + .09, .019), (S + .125, .01), (S + .16, .019), (S + .2, .01)], 6, tam=(sx * .49, (i - 4) * .134))
            for t in (-1, 1):  # lan can trước chừa lối
                if t > 0:
                    k.hop(HOE, sx * .33, S + .2, .64, .28, .03, .03, vat=.004).hop(HOE, sx * .33, S + .05, .64, .28, .024, .024, vat=.004)
        for h in (.2, .05):
            k.hop(HOE, 0, S + h, -.64, .94, .03, .03, vat=.004)
        for i in range(6):
            k.tien((HOE, SON_DO)[i % 2], [(S + .05, .01), (S + .09, .019), (S + .125, .01), (S + .16, .019), (S + .2, .01)], 6, tam=((i - 2.5) * .15, -.64))
        # ngai thờ
        with k.tai(0, S, -.2):
            for h0, h, w, d, c in ((0, .05, .62, .52, SON_DO), (.05, .025, .57, .47, HOE), (.075, .13, .52, .42, SON_DO), (.205, .025, .57, .47, HOE), (.23, .04, .62, .52, SON_DO)):
                k.hop(c, 0, h0 + h / 2, 0, w, h, d, vat=.006)
            with k.tai(0, .14, 0):
                cham(k, phang(.214), .48, .11)
            for s in (-1, 1):  # tay ngai uốn, đầu rồng nhỏ
                k.ong(HOE, [(s * .2, .56, -.21), (s * .3, .53, -.1), (s * .31, .5, .06), (s * .27, .47, .2)], [.022, .026, .026, .024], 8)
                with k.tai(s * .27, .47, .19, s=.17):
                    dau_rong_go(k, tg=260, bom=False)
                for z, x in ((.12, .29), (-.02, .31)):
                    k.tien(np.array([mau(c) for c in (HOE, SON_DO, HOE, SON_DO, HOE)]), [(.26, .016), (.31, .026), (.37, .014), (.43, .024), (.5, .014)], 8, tam=(s * x * .98, z))
                k.ong(SON_DO, [(s * .24, .25, -.21), (s * .245, .6, -.23), (s * .22, .88, -.25)], .024, 8)
                k.tien(HOE, [(.87, .02), (.89, .034), (.92, .03), (.96, .003)], 9, tam=(s * .22, -.25))
            P = [(-.21, .27), (.21, .27), (.21, .8), (.15, .86), (.1, .87), (.05, .95), (0, .98), (-.05, .95), (-.1, .87), (-.15, .86), (-.21, .8)]
            with k.tai(0, 0, -.235, rx=-.03):
                mieng(k, P, -.012, .03, SON_DO)
                k.ong(HOE, [(x, y, .018) for x, y in P + P[:1]], .009, 5)
                f = lambda x, y: (x, y, .021)
                dom(k, f, 0, .8, .055, .055, HOE, n=20, c2="#c2502a")
                for s in (-1, 1):
                    xoan(k, f, s * .125, .79, .05, HOE, -s, math.pi / 2 - s * math.pi / 2)
                    xoan(k, f, s * .13, .67, .05, HOE, s, math.pi / 2 - s * math.pi / 2)
            # bài vị trên ngai
            k.hop(HOE, 0, .285, -.06, .2, .03, .12, vat=.006).hop(SON_DO, 0, .33, -.06, .15, .06, .08, vat=.006)
            mieng_ = [(-.065, .36), (.065, .36), (.065, .58), (.04, .63), (0, .65), (-.04, .63), (-.065, .58)]
            mieng(k, mieng_, -.075, .025, HOE)
            k.hop(SON_DO, 0, .475, -.047, .085, .2, .006, vat=.002)
        # áo gấm phủ trước bệ, đồ thờ
    with k.chat("dong"), k.tai(0, S, .32):
        D = mau("#b3853a")
        k.tien(np.array([D * t for t in (.8, .9, .8, 1, 1.05, 1.1, .8)]), [(0, .06), (.015, .065), (.03, .045), (.08, .09), (.12, .098), (.15, .092), (.15, .07)], 24)
        for s in (-1, 1):
            k.ong(D, [(s * .09, .1, 0), (s * .13, .12, 0), (s * .13, .18, 0), (s * .105, .19, 0)], [.01, .012, .011, .006], 6)
            k.tien(np.array([D * t for t in (.8, 1, .8, 1.1, .8, 1, 1.1)]), [(0, .045), (.015, .048), (.04, .015), (.09, .02), (.15, .012), (.17, .035), (.18, .032)], 14, tam=(s * .28, 0))
    with k.chat("nhua"), k.tai(0, S, .32):
        for s in (-1, 1):
            k.tru("#a82a22", s * .28, .235, 0, .013, .015, .11, 8)
        with k.chi("gan"):
            for i in range(7):
                a = i * 2.4
                k.ong("#a8402c", [(math.sin(a) * .03, .14, math.cos(a) * .03), (math.sin(a) * .05, .33, math.cos(a) * .05)], .0035, 4)
    # lọng bốn góc
    for sx in (-1, 1):
        for sz in (-1, 1):
            x, z, h = sx * .4, sz * .55, S + (1.22 if sz > 0 else 1.42)
            with k.chat("son"):
                k.ong(SON_DO, [(x, S, z), (x, h + .1, z)], .014, 7)
                k.tien(HOE, [(h + .24, .012), (h + .26, .026), (h + .28, .012), (h + .3, .02), (h + .35, .002)], 9, tam=(x, z))
                k.tien(HOE, [(S, .04), (S + .03, .035), (S + .06, .018)], 9, tam=(x, z))
            with k.tai(x, h, z):
                long(k, 0, [(0, .27, .1)], *((SON_DO, HOE) if sz > 0 else (HOE, SON_DO)), theu=7, day_=1.0)


# ===== CỔNG CHÀO =====
def man_vong(k, a, b, vong, cao, c, c2, n=14):
    """Tấm lụa võng giữa hai điểm a, b (theo x): mép trên võng `vong`, thòng thêm `cao`, có nếp xếp."""
    a, b = np.array(a, float), np.array(b, float)

    def f(u, v):
        q = 4 * u * (1 - u)
        p = a + (b - a) * u
        return p[0], p[1] - vong * .35 * q - (1 - v) * (.05 + (cao + vong * .65) * q), p[2] + .03 * math.sin(v * 15) * q ** .5 + .05 * q
    tam_cong(k, f, n, 8, lambda u, v: c2 if v == 0 else mau(c) * (.86 + .2 * math.sin(v * 15 + 1)), "vai", .004, .6)


def no_vai(k, x, y, z, r, c, dai):
    """Nơ vải buộc đầu cột, hai dải buông."""
    with k.chat("vai"):
        k.cau(c, x, y, z, r * .55, muc=1)
        for s in (-1, 1):
            k.ong(c, [(x, y, z), (x + s * r * .9, y + r * .55, z), (x + s * r * 1.5, y + r * .15, z), (x + s * r * .9, y - r * .35, z), (x, y, z + .01)], [r * .15, r * .34, r * .42, r * .32, r * .12], 6, det=.5)
    for s in (-1, 1):
        tam_cong(k, lambda u, v: (x + s * r * (.15 + .5 * (1 - v)) + (u - .5) * r * (.9 - .4 * v), y - dai * (1 - v), z + .02 + .015 * math.sin(v * 9 + s)), 2, 6, c, "vai", .003, .5)


def co_nho(k, p, cao, w=.42, hat_=0, ry=0.0):
    """Cờ ngũ sắc nhỏ vuông trên cán tre."""
    x, y, z = p
    with k.chat("go-tron"):
        k.ong(TRE, [(x, y, z), (x, y + cao, z)], .012, 5)
    with k.tai(x, y + cao - w * 1.08, z, ry=ry):
        co_ngu_sac(k, lambda u, v: (u * w, v * w - .05 * w * u, .1 * w * math.sin(u * 5 + v + hat_) * u), rang=6, min_=2)


@mau_vat("cong-chao-hoi", ao=.6, xa=3000)
def _(k):
    """Cổng chào hội làng rộng 6 m, cao 5 m: hai trụ tre bốn chân, xà tre, băng vải đỏ, lụa vàng đỏ, đèn lồng, cờ."""
    X, T, D, H = 2.62, .34, .34, 4.15
    for s in (-1, 1):
        for dx in (-T, T):
            for dz in (-D, D):
                x = s * X + dx
                cay_tre(k, (x, -.02, dz), (x, H + (.5 if dz < 0 else .3), dz), .05, 11)
        for y in (.55, 1.65, 2.75, 3.85):
            for dz in (-D, D):
                cay_tre(k, (s * X - T - .1, y, dz * 1.12), (s * X + T + .1, y, dz * 1.12), .027, 3)
            for dx in (-T, T):
                cay_tre(k, (s * X + dx * 1.12, y + .06, -D - .1), (s * X + dx * 1.12, y + .06, D + .1), .027, 3)
                with k.chi("gan"):
                    buoc(k, (s * X + dx, y + .02, D), (.3, 1, 0), .062, 4, .008)
        for i, (y0, y1) in enumerate(((.55, 1.65), (1.65, 2.75))):  # giằng chéo
            for q in (-1, 1):
                cay_tre(k, (s * X - q * T, y0, D * 1.05), (s * X + q * T, y1, D * 1.05 + q * .02), .02, 4)
        # vải đỏ quấn thân trụ, câu chữ dọc
        tam_cong(k, lambda u, v: (s * X + (u - .5) * .56, 1.05 + 2.6 * v, D + .1 + .018 * math.sin(u * 9 + v * 4)), 8, 10, lambda u, v: HOE if u in (0, 1) or v in (0, 1) else SON_DO, "vai", .006, .6)
        for i, w in enumerate((("QUÊ", "HƯƠNG", "TƯƠI", "ĐẸP"), ("XÓM", "LÀNG", "VUI", "HỘI"))[s > 0]):
            chu(k, w, s * X, 3.28 - i * .6, D + .13, .19, HOE, rong=.42, o="goc", chat="son", day=.006)
        cay_tre(k, (s * X - .36, 3.68, D + .09), (s * X + .36, 3.68, D + .09), .018, 3)
        no_vai(k, s * X, 3.86, D + .14, .2, HOE, .55)
        for dz in (-D, D):
            for dx in (-T, T):  # chân trụ kê đá, đắp đất
                with k.chat("da"):
                    k.cau("#8d877a", s * X + dx * 1.25, .05, dz * 1.3, .13, .08, .11, muc=1, xoay_=(dx, dz * 9, 0))
    # xà tre trên cao và khung vòm
    for y, dz in ((H - .1, D), (H - .1, -D), (3.18, D), (3.18, -D)):
        cay_tre(k, (-X - .75, y, dz), (X + .75, y, dz), .046, 13)
    n = 15
    P = np.array([(x, H + .1 + .72 * math.cos(x / (X + .3) * math.pi / 2), D) for x in np.linspace(-X - .3, X + .3, n)])
    for a, b in zip(P, P[1:]):
        with k.chat("go-tron", co=1.3):
            k.ong(TRE, [a, b], .036, 7)
        with k.chat("go-tron"), k.chi("gan"):
            k.ong(mau(TRE) * .6, [b - (b - a) * .02, b + (b - a) * .02], .041, 7)
    for i in range(1, n - 1):
        with k.chat("go-tron"):
            k.ong(TRE_SANG, [(P[i, 0], H - .1, D), P[i]], .018, 6)
    # nan quạt mặt trời giữa vòm
    with k.chat("son"):
        with k.tai(0, H + .33, D + .05):
            mieng(k, tron_phang(.27, 28), 0, .03, SON_DO, c_canh=HOE)
            mieng(k, sao(.2, .1, 8), .031, .012, HOE)
            k.vanh(HOE, 0, 0, .02, .27, .018, rx=math.pi / 2, canh=28, ngang=5)
    # băng chữ
    W, y0, y1 = 4.42, 3.22, 4.0
    f = lambda u, v: ((u - .5) * W, y0 + (y1 - y0) * v, D + .075 + .012 * math.sin(u * 21) * (1 - v) + .01 * math.sin(v * 5))
    vm = [0, .07, .075, .5, .925, .93, 1]
    um = [0, .012, .013, *np.linspace(.08, .92, 13), .987, .988, 1]
    tam_cong(k, lambda u, v: f(um[round(u * 18)], vm[round(v * 6)]), 18, 6, lambda u, v: HOE if round(u * 18) in (0, 1, 17, 18) or round(v * 6) in (0, 1, 5, 6) else SON_DO, "vai", .008, 1)
    chu(k, "CHÀO MỪNG LỄ HỘI LÀNG", 0, 3.6, D + .1, .33, HOE, rong=3.95, o="goc", chat="son", day=.01)
    for i in range(9):
        buoc(k, ((i - 4) * .54, 4.02, D), (1, 0, 0), .055, 2, .006)
    # lụa võng, đèn lồng, cờ
    m = 5
    for i in range(m):
        a, b = -X + .36 + (i) * (2 * X - .72) / m, -X + .36 + (i + 1) * (2 * X - .72) / m
        man_vong(k, (a, 3.2, D + .1), (b, 3.2, D + .1), .1, .26, (SON_DO, "#c8912a")[i % 2], (HOE, SON_DO)[i % 2], 10)
    for i in range(1, m):
        x = -X + .36 + i * (2 * X - .72) / m
        den_lua(k, x, 3.16, D + .14, "tron", .17, "#a8241c", .06)
        no_vai(k, x, 3.2, D + .16, .06, HOE, .16)
    for s in (-1, 1):
        den_lua(k, s * (X + .68), H - .14, D, "tron", .2, "#a8241c", .1)
        for j, (dx, dz) in enumerate(((-T, -D), (T, -D))):
            co_nho(k, (s * X + dx, H + .42, dz), .95, .5, j + s, -.3)
        co_duoi_nheo(k, (s * (X + .72), 4.62, -D), .6, .34, (SON_DO, "#3a7a4a")[s > 0], HOE, -.3)
        with k.chat("go-tron"):
            k.ong(TRE, [(s * (X + .72), H - .14, -D), (s * (X + .72), 4.85, -D)], .013, 6)


# ===== MÚA RỐI NƯỚC =====
def song_nuoc(k, y, luoi, c="#4d6a58", c2="#7f9a80"):
    """Mặt nước gợn: luoi = (x0, x1, m, z0, z1, n)."""
    x0, x1, m, z0, z1, n = luoi
    X, Z = np.meshgrid(np.linspace(x0, x1, m + 1), np.linspace(z0, z1, n + 1))
    g = np.sin(X * 9 + np.sin(Z * 4) * 1.4) * np.sin(Z * 13 + X * 3)
    V = np.stack([X, y + g * .006, Z], -1).reshape(-1, 3)
    F = [[j * (m + 1) + i, (j + 1) * (m + 1) + i, (j + 1) * (m + 1) + i + 1, j * (m + 1) + i + 1] for j in range(n) for i in range(m)]
    with k.chat("nuoc"):
        k.them(V, F, tron(c, c2, np.clip(.3 + g.ravel() * .5, 0, 1)))


def than_teu(k, tg=5200):
    """Tượng Chú Tễu gỗ sơn cao 0,55 m, chân ở y = 0. Tay phải chỉ lên, tay trái đưa ra mời."""
    DA, HONG = "#dba57f", "#c9705a"
    with k.chat("son"):
        V, F = hoa(k, [bau((0, .205, .016), (.092, .088, .085)), bau((0, .285, .002), (.08, .066, .06)), bau((0, .345, .004), (.036, .04, .036)), bau((0, .418, .01), (.08, .082, .077)), *doi(bau((.036, .394, .046), (.037, .035, .034))), bau((0, .36, .042), (.032, .02, .028)),
                           *doi(bau((.082, .415, -.002), (.012, .028, .018))), bau((0, .412, .09), (.015, .013, .014)), *doi(loft([(.042, .16, .004, .05, .05, .05), (.05, .1, .008, .043, .043, .043), (.054, .05, .004, .031, .032, .034), (.055, .018, .0, .026, .026, .026)], 14)),
                           *doi(bau((.058, .017, .024), (.027, .017, .05)))], .0052, tg, [(0, 0), (.2, 0), (.45, 0)], muot=4,
                   to=lambda V: to_mau(V, DA, [((.045, .392, .08), (.026, .022, .04), HONG, .7), ((0, .2, .1), (.05, .05, .05), "#e4b592", .8), ((0, .39, -.05), (.07, .02, .05), "#c98f6c", .8)], .2, .03),
                   tao=[((0, .195, .1), .009, -.012), ((0, .315, .06), (.05, .008, .04), -.004), ((.055, .02, .075), (.004, .02, .02), -.004)])
        f, f2, f3 = (chieu(V, F, q) for q in (.0008, .0016, .0024))
        mang(k, f, cung_(.04, .366, .024, 11), cung_(.04, .381, .009, 11), "#5a1614", 3)
        mang(k, f2, cung_(.034, .374, .014, 11), cung_(.034, .381, .007, 11), "#ece4d0", 2)
        net(k, f2, cung_(.044, .382, .012, 13), .0018, SON_DO)
        net(k, f2, cung_(.044, .364, .03, 13), .0022, SON_DO)
        for s in (1, -1):
            q = lambda P: noi_suy([(s * x, y) for x, y in P], 3)
            dom(k, f, s * .033, .43, .019, .011, "#17120f", s * .12, 14)
            dom(k, f2, s * .033, .4295, .016, .0085, "#ece4d0", s * .12, 14)
            dom(k, f3, s * .032, .43, .0075, .0075, "#17120f", n=10)
            net(k, f, q([(.012, .449), (.03, .46), (.05, .457), (.062, .446)]), np.interp(np.linspace(0, 1, 10), [0, .4, 1], [.001, .0036, .0006]), "#17120f")
            net(k, f, q([(.048, .384), (.056, .392), (.054, .402)]), .0007, "#a85a44")
            dom(k, f, s * .036, .288, .006, .006, HONG, n=8)
        # tóc trái đào: chỏm đỉnh và hai bên
        for x, y, r, rz in ((0, .492, .034, 0), (.07, .465, .021, -.95), (-.07, .465, .021, .95)):
            with k.tai(x, y, -.004, rz=rz):
                k.tien("#17120f", [(-r * .4, r * .7), (0, r), (r * .5, r * .95), (r * 1.1, r * .55), (r * 1.7, r * .12)], 14)
        k.vanh(SON_DO, 0, .497, -.004, .03, .0055, canh=16, ngang=5)
        # quần cộc đỏ, thắt lưng, vạt khố
        for s in (1, -1):
            k.tien(np.array([mau(c) for c in (HOE, HOE, SON_DO, SON_DO, SON_DO)]), [(.072, .054, .056), (.08, .055, .057), (.081, .054, .056), (.12, .056, .062), (.165, .05, .068)], 14, tam=(s * .046, .006), nep=.05, so_nep=5)
        k.tien(SON_DO, [(.125, .07, .062), (.145, .094, .082), (.175, .099, .094), (.192, .097, .096)], 20, tam=(0, .014))
        k.tien(np.array([mau(HOE), mau("#c8912a"), mau(HOE)]), [(.182, .099, .098), (.192, .102, .102), (.202, .098, .098)], 20, tam=(0, .015))
        tam_cong(k, lambda u, v: ((u - .5) * (.075 - .015 * v), .075 + .115 * v, .108 + .01 * math.sin(v * 3) + .004 * math.cos(u * 12)), 6, 6, lambda u, v: HOE if v == 0 else "#bf3a2c", "son", .004)
        for s in (1, -1):
            k.ong(HOE, [(0, .192, .118), (s * .03, .17, .124), (s * .036, .13, .125)], [.007, .008, .003], 6, det=.5)
        # áo cộc hở bụng
        A = lambda u: .62 + (TAU - 1.24) * u
        rx = lambda v: np.interp(v, [0, .35, .7, .9, 1], [.108, .1, .094, .082, .05])
        rz = lambda v: np.interp(v, [0, .35, .7, .9, 1], [.1, .09, .074, .062, .045])
        ao = "#2f5a72"
        tam_cong(k, lambda u, v: (math.sin(A(u) + .18 * (.5 - u) * v * 2) * rx(v) * (1 + .03 * math.cos(u * 40) * (1 - v)), .175 + .168 * v, .004 + math.cos(A(u) + .18 * (.5 - u) * v * 2) * rz(v)), 30, 8, lambda u, v: HOE if u in (0, 1) or v == 0 else ao, "son", .007)
        for s, P, R in ((-1, [(.072, .302, 0), (.118, .312, .012), (.146, .36, .03), (.15, .412, .038)], [.028, .024, .02, .015]), (1, [(.072, .302, 0), (.12, .275, .014), (.15, .262, .055), (.172, .268, .1)], [.028, .024, .02, .015])):
            Q = noi_suy([(s * x, y, z) for x, y, z in P], 3)
            k.ong(DA, Q, noi_suy(np.array(R)[:, None], 3)[:, 0], 10)
            k.ong(ao, Q[:5], [.036, .036, .034, .032, .031], 10)
            k.ong(HOE, Q[4:6], [.0325, .0318], 10)
            k.vanh(HOE, *Q[-2], .017, .003, rx=1.2 if s > 0 else 0, canh=12, ngang=4)
            h = Q[-1]
            if s < 0:  # bàn tay chỉ trời
                k.cau(DA, *(h + (0, .012, .002)), .019, .021, .014, 1)
                k.ong(DA, [h + (.006, .02, .003), h + (.007, .062, .004)], [.007, .005], 6)
                for i in range(3):
                    k.ong(DA, [h + (-.001 - i * .008, .024, .008), h + (-.001 - i * .008, .036, .014), h + (-.001 - i * .008, .024, .022)], [.0065, .0065, .005], 6)
                k.ong(DA, [h + (.016, .01, .006), h + (.016, .022, .018), h + (.004, .026, .022)], [.007, .006, .005], 6)
            else:  # bàn tay ngửa
                k.cau(DA, *(h + (.003, .001, .012)), .02, .0095, .022, 1)
                for i in range(4):
                    k.ong(DA, [h + (-.011 + i * .0095, .002, .026), h + (-.012 + i * .0115, .005, .047), h + (-.012 + i * .012, .012, .06)], [.006, .0055, .004], 6)
                k.ong(DA, [h + (-.014, .004, .006), h + (-.026, .012, .022)], [.007, .005], 6)


@mau_vat("chu-teu", ao=.2)
def _(k):
    """Rối nước Chú Tễu gỗ sơn cao 0,6 m, đứng trên bệ gỗ tròn."""
    with k.chat("son"):
        k.tien(np.array([mau(c) for c in (SON_TOI, SON_TOI, HOE, HOE, SON_DO, SON_DO)]), [(0, .125), (.022, .128), (.026, .124), (.034, .12), (.036, .112), (.045, .108)], 28)
    with k.tai(0, .044, 0, s=1.02):
        than_teu(k)


@mau_vat("rong-roi-nuoc", ao=.25, xa=2000)
def _(k):
    """Rối rồng vàng ba khúc lượn trên đế nước hình thuyền, dài 1,4 m theo trục z."""
    VT, B, L = "#c9922c", .21, .72
    n = 40
    Q = np.array([(math.sin(a) * B * (1 - .25 * abs(math.cos(a)) ** 3), math.cos(a) * (L - .02)) for a in np.arange(n) * TAU / n])
    with k.chat("go-tron"):
        V = np.concatenate([np.c_[Q[:, 0] * t, 0 * Q[:, 0] + y, Q[:, 1] * t] for y, t in ((0, .97), (.037, 1), (.045, .99), (.045, .93), (.025, .92))])
        k.them(V, [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(4) for i in range(n)], GO_SAM)
    m = 9  # mặt nước theo vòng đồng tâm, gợn quanh thân rồng
    R = np.linspace(0, .93, m + 1)[1:]
    V = np.concatenate([[(0, 0, 0)], *[np.c_[Q[:, 0] * r, 0 * Q[:, 0], Q[:, 1] * r] for r in R]])
    g = np.sin(V[:, 2] * 38 + np.cos(V[:, 0] * 30) * 1.5)
    V[:, 1] = .036 + g * .0025
    with k.chat("nuoc"):
        k.them(V, [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)] + [[1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n] for j in range(m - 1) for i in range(n)], tron("#3f6a60", "#86a894", np.clip(.35 + g * .4, 0, 1)))

    def khuc(P, R_, s0=0.0, gai=True):
        t = Than(P, R_, 5)
        t.vo(k, lambda a, s: "#a8321f" if abs(a) > 2.5 else VT, 16, chat="son")
        t.vay(k, .034, .036, 2.35, "#b06f1c", "#e0b04a", nho=.005, s0=s0, chat="son", thon=True)
        if gai:
            t.gai(k, .04, .03, SON_DO, HOE, s0, chat="son", nga=1.0)
        return t
    dau = khuc([(0, .295, .45), (0, .27, .385), (0, .19, .345), (0, .1, .335), (0, .0, .3)], [.05, .056, .06, .063, .064], .0)
    for z0, w, h, r in ((.115, .115, .15, .057), (-.165, .1, .12, .05)):  # hai khúc nhô
        a = np.linspace(-.12, math.pi + .12, 9)
        khuc([(.012 * math.sin(q * 2), .03 + h * math.sin(q), z0 + w * math.cos(q)) for q in a], r)
    duoi = khuc([(0, .0, -.34), (0, .075, -.39), (0, .13, -.45), (0, .19, -.505), (0, .27, -.52)], [.042, .038, .031, .022, .012])
    with k.chat("son"):
        for x, l, rr in ((-.5, .1, .013), (0, .13, .016), (.5, .1, .013)):  # chòm đuôi lửa
            e = np.array([0, .262, -.52])
            k.ong(SON_DO, [e, e + (0, l * .4, -x * .06), e + (0, l * .75, -.02 - x * .12), e + (0, l * 1.1, .0 - x * .17)], [.008, rr, rr * .8, .001], 6, c2=HOE, det=.5)
        for s in (1, -1):  # vây bơi hai bên đầu khúc giữa
            k.ong(HOE, [(s * .055, .09, .355), (s * .1, .08, .36), (s * .135, .055, .4)], [.022, .02, .003], 6, det=.35)
    with k.tai(0, .292, .435, rx=.1, s=.27):
        dau_rong_go(k, VT, tg=2600)
    # vòng sóng trắng chỗ thân chạm nước
    with k.chat("nuoc"):
        for z, r in ((.31, .07), (.23, .064), (.0, .064), (-.065, .057), (-.265, .057), (-.345, .05)):
            k.vanh("#b8cabb", 0, .037, z, r, .004, canh=16, ngang=4)


@mau_vat("thuy-dinh-roi-nuoc", ao=1.2, xa=3500)
def _(k):
    """Thuỷ đình múa rối nước: ao gạch 7 m, nhà hai tầng mái đao cong ở phía sau, mành tre buông sát nước, Tễu và rồng ra trò."""
    ZB, YN = -1.45, .34  # tâm nhà, mặt nước
    with k.chat("gach-via"):  # bờ ao
        for z in (-3.32, 3.32):
            k.hop("#a39a88", 0, .23, z, 7.0, .46, .26, vat=.03)
        for x in (-3.37, 3.37):
            k.hop("#a39a88", x, .23, 0, .26, .46, 6.4, vat=.03)
    song_nuoc(k, YN, (-3.25, 3.25, 26, -3.2, 3.2, 24))
    NH = ((-2.6, -.95), (-.95, .95), (.95, 2.6))
    with k.tai(0, 0, ZB):
        with k.chat("gach"):  # nền nhà trong nước
            k.hop("#8f7a68", 0, .28, 0, 5.6, .56, 2.5, vat=.02, chia=1.2)
        with k.chat("son"):
            for x in (-2.6, -.95, .95, 2.6):
                for z in (-1.05, 1.05):
                    k.tru(SON_DO, x, 1.72, z, .095, .11, 2.5, 12)
                    k.tien(SON_TOI, [(.54, .17), (.6, .17), (.66, .13)], 12, tam=(x, z))
                    with k.chi("gan"):
                        k.tien(HOE, [(2.62, .1), (2.66, .115), (2.72, .115), (2.76, .1)], 10, tam=(x, z))
        with k.chat("go"):
            for z in (-1.05, 1.05):
                k.hop(SON_TOI, 0, 2.86, z, 5.7, .2, .12, vat=.012).hop(SON_TOI, 0, 2.42, z, 5.3, .1, .09, vat=.01)
            for x in (-2.6, 2.6):
                k.hop(SON_TOI, x, 2.86, 0, .12, .2, 2.2, vat=.012)
            for a, b in NH:  # vách gỗ sau
                k.hop("#6a3222", (a + b) / 2, 1.5, -1.05, b - a - .18, 1.8, .05, vat=.005, chia=.6)
            for x in (-2.6, 2.6):
                k.hop("#6a3222", x, 1.5, 0, .05, 1.8, 1.9, vat=.005, chia=.6)
        with k.chat("son"):
            for a, b in NH:  # ván gió chạm giữa hai xà
                with k.tai((a + b) / 2, 2.62, 1.05):
                    k.hop(SON_DO, 0, 0, 0, b - a - .2, .28, .04, vat=.005)
                    cham(k, phang(.024), b - a - .3, .24)
        for i, (a, b) in enumerate(NH):  # mành tre
            w, x = b - a - .2, (a + b) / 2
            tam_cong(k, lambda u, v: (x + (u - .5) * w, .3 + 2.05 * v, 1.12 + .02 * math.sin(v * 2.5) + .012 * math.sin(u * 11 + i)), 4, 44, lambda u, v: "#b89a5a" if round(v * 44) % 2 else "#7a5f30", "tranh", .01, .6)
            with k.chat("vai"), k.chi("gan"):
                for t in (-.36, 0, .36):
                    k.ong(SON_DO, [(x + t * w, .34, 1.16), (x + t * w, 1.3, 1.165), (x + t * w, 2.36, 1.15)], .009, 4)
            with k.chat("go-tron"):
                k.ong(TRE, [(a + .06, 2.37, 1.13), (b - .06, 2.37, 1.13)], .03, 7)
        y1 = mai_ngoi(k, 6.7, 3.9, 1.35, 2.9, 2.98, up=.42, cot=.33, hang=8, dau_dao=.62)
        # tầng trên
        with k.chat("go"):
            k.hop("#6a3222", 0, 4.02, 0, 3.3, .85, 1.25, vat=.01, chia=.7)
        with k.chat("son"):
            for x in (-1.6, -.55, .55, 1.6):
                for z in (-.62, .62):
                    k.tru(SON_DO, x, 4.05, z, .065, .065, .85, 9)
            for x in (-1.07, 1.07):
                with k.tai(x, 4.18, .635):
                    k.hop(HOE, 0, 0, 0, .8, .42, .03, vat=.004)
                    for j in range(9):
                        k.hop(SON_DO, (j - 4) * .085, 0, .02, .035, .38, .03, vat=.004)
        with k.tai(0, 4.16, .69, rx=.12), k.chat("son"):  # hoành phi
            k.hop(HOE, 0, 0, 0, 1.02, .42, .05, vat=.012).hop(SON_DO, 0, 0, .012, .94, .34, .05, vat=.008)
            chu(k, "THUỶ ĐÌNH", 0, 0, .04, .16, HOE, rong=.8, o="goc", chat="son", day=.008)
        mai_ngoi(k, 4.5, 2.5, 1.05, 2.3, 4.45, up=.38, cot=.33, hang=6, dau_dao=.55)
        # lưỡng long chầu nguyệt trên nóc
        with k.chat("dat-nung"):
            Y = 5.72
            k.tien("#b07a3c", [(Y - .12, .1), (Y, .08), (Y + .04, .05)], 9)
            with k.tai(0, Y + .24, 0, rx=math.pi / 2):
                k.tru(HOE, 0, 0, 0, .19, .19, .07, 18)
            for j in range(7):
                a = (j - 3) * .5
                k.ong(HOE, [(math.sin(a) * .18, Y + .24 + math.cos(a) * .18, 0), (math.sin(a + .1) * .27, Y + .24 + math.cos(a + .1) * .27, 0), (math.sin(a) * .36, Y + .24 + math.cos(a) * .36, 0)], [.045, .035, .004], 5, det=.5)
            for s in (-1, 1):
                P = noi_suy([(s * 1.38, Y + .42, 0), (s * 1.3, Y + .2, 0), (s * 1.12, Y - .02, 0), (s * .9, Y + .1, 0), (s * .72, Y + .16, 0), (s * .56, Y + .04, 0), (s * .44, Y + .12, 0)], 3)
                k.ong("#7f8a4a", P, np.interp(np.linspace(0, 1, len(P)), [0, .3, .8, 1], [.015, .07, .085, .075]), 8)
                with k.tai(s * .5, Y + .1, 0, ry=-s * math.pi / 2, s=.34):
                    dau_rong_go(k, "#7f8a4a", "#b07a3c", tg=420, bom=False)
                for t in range(6):
                    p = P[2 + t * 2]
                    k.ong(HOE, [p + (0, .05, 0), p + (s * .06, .17, 0)], [.035, .003], 4, det=.5)
        # đèn lồng dưới hiên
        for x in (-2.6, -.95, .95, 2.6):
            den_lua(k, x, 2.78, 1.42, "tron", .17, "#a8241c", .06)
    # cờ hai bên và trên bờ ao
    for s in (-1, 1):
        for z, h, w in ((-.2, 3.2, .8), (1.6, 2.8, .7), (3.2, 2.5, .62)):
            co_nho(k, (s * 3.3, .4, z), h, w, z * 2 + s, -.15 if s > 0 else -.25)
    # rối trên mặt nước
    with k.tai(.95, YN - .03, .75, s=1.25):
        than_teu(k, 1500)
    with k.tai(-.9, YN, 1.35, ry=1.15, s=1.5):
        for z0, w, h, r in ((-.05, .16, .19, .07), (-.45, .13, .14, .055)):
            a = np.linspace(-.12, math.pi + .12, 7)
            t = Than([(0, h * math.sin(q), z0 + w * math.cos(q)) for q in a], r, 3)
            t.vo(k, "#c9922c", 12, chat="son")
            t.gai(k, .05, .05, SON_DO, HOE, chat="son", nga=1.0)
        t = Than([(0, .3, .4), (0, .24, .32), (0, .1, .28), (0, -.04, .26)], [.06, .066, .07, .072], 3)
        t.vo(k, "#c9922c", 12, chat="son")
        with k.tai(0, .3, .38, s=.3):
            dau_rong_go(k, tg=900)


chay("dl-le-hoi", goc_nhon=50)
