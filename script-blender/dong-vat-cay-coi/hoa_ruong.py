"""Hoa, ruộng lúa, cây công nghiệp, rau: sen, mai, đào, lúa, cà phê, chè, hoa giấy, tiêu, lục bình, dã quỳ, súng, thanh long, dứa, cải, bí.

Hoa lá vẽ trong bảng chat-lieu/la-4-mau.png (bang_la_4.py). Một mẫu là một hàm có @mau_cay; chạy cả file là dựng hết.
Thử một mẫu: CHI="dam-sen" KHONG_BLEND=1 TIA=5 python hoa_ruong.py (TIA: số tia bóng, chỉ để thử cho nhanh)
"""
import os
import sys
from pathlib import Path

DAY = Path(__file__).resolve().parent
sys.path[:0] = [str(DAY), str(DAY.parent / "lang-mua-hoi")]
import cay_that  # noqa: E402
from cay_that import *  # noqa: E402,F403
import bang_la_4 as B4  # noqa: E402
from thu_vien import _cau  # noqa: E402
from khai import khai  # noqa: E402

cay_that.bang_chat.CO_LA["la-4"] = "la-4-mau.png"
BO, MAU = "hoa-ruong-moi", []
if os.environ.get("TIA"):  # bản thử: ít tia bóng
    _bong_du = Khoi._bong
    Khoi._bong = lambda s, B, C, N0, F, ao, dam, dat, tia, *r: _bong_du(s, B, C, N0, F, ao, dam, dat, int(os.environ["TIA"]), *r)


def g():
    """Bộ gieo ngẫu nhiên đang dùng (bat_dau gieo lại theo tên mẫu)."""
    return cay_that.g


def mau_cay(ten, kieu, **kw):
    def bao(f):
        MAU.append((ten, kieu, f, kw))
        return f
    return bao


class Gom:
    """Gom hàng trăm hoa lá trong bảng la-4 vào một lưới, kèm bản xa là mảnh màu trơn."""

    def __init__(self, k):
        self.k, self.n, self.m = k, 0, 0
        self.V, self.F, self.C, self.N, self.U = [], [], [], [], []
        self.xV, self.xF, self.xC, self.xN = [], [], [], []

    def luoi(self, ten, V, U, C, N):
        """Mảng lưới V (hàng, cột, 3), U (hàng, cột, 2) trong ô 0..1. C: hệ số màu. N: pháp tuyến cùng cỡ V."""
        a, b = V.shape[:2]
        i = np.arange((a - 1) * b).reshape(a - 1, b)[:, :-1].ravel() + self.n
        self.F += np.stack([i, i + 1, i + b + 1, i + b], 1).tolist()
        self._ghi(ten, V.reshape(-1, 3), U.reshape(-1, 2), np.broadcast_to(C, V.shape).reshape(-1, 3), N.reshape(-1, 3))

    def _ghi(self, ten, V, U, C, N):
        u, v, w, h = B4.uv(ten)
        V = np.array(V, float)
        V[:, 1] = np.maximum(V[:, 1], .003)  # lá rủ chạm đất thì nằm trên đất
        self.V.append(V); self.C.append(C); self.N.append(N)
        self.U.append(np.asarray(U) * (w, h) + (u, v))
        self.n += len(V)

    def mat(self, ten, V, F, U, C, N):
        self.F += [[i + self.n for i in f] for f in F]
        V = np.asarray(V, float)
        self._ghi(ten, V, U, np.broadcast_to(np.asarray(C, float), V.shape), np.broadcast_to(np.asarray(N, float), V.shape))

    def xa(self, V, F, c, N):
        V = np.array(V, float)
        V[:, 1] = np.maximum(V[:, 1], .003)
        self.xF += [[i + self.m for i in f] for f in F]
        self.xV.append(V); self.xC.append(np.broadcast_to(mau(c), V.shape)); self.xN.append(np.broadcast_to(np.asarray(N, float), V.shape))
        self.m += len(V)

    def la(self, ten, goc, h, dai, rong, cong_=.3, gap=.12, dot=3, c=1.0, len_=UP, phap=None, xa=0.0, v0=0.0, gon=0.0, cot=3, ru_mep=0.0):
        """Lá có gân giữa: cong_ độ rủ, gap mép vểnh, ru_mep mép cụp. phap: hướng trộn vào pháp tuyến cho tán mềm. xa: xác suất có ở bản xa."""
        goc, h = np.asarray(goc, float), dv(h)
        ng = np.cross(h, len_)
        ng = dv(ng) if np.linalg.norm(ng) > .05 else np.array([1.0, 0, 0])
        t = np.linspace(0, 1, dot + 1)
        G = goc + h * dai * t[:, None] - UP * (cong_ * dai * t ** 2)[:, None]
        up = np.cross(ng, dv(np.gradient(G, axis=0)))
        s = np.linspace(-1, 1, cot)
        ph = g().uniform(0, 6)
        cao = np.abs(s)[None] * gap * rong - (s ** 2)[None] * ru_mep * rong + gon * rong * np.sin(t[:, None] * 9 + ph + s[None] * 2) * np.abs(s)[None]
        V = G[:, None] + ng * (s * rong / 2)[None, :, None] + up[:, None] * cao[..., None]
        N = up[:, None] - ng * (s * (gap - 2 * ru_mep * np.abs(s)) * 1.6)[None, :, None]
        if phap is not None:
            N = dv(N) * .55 + dv(phap) * .8
        U = np.stack(np.broadcast_arrays((s[None] + 1) / 2, v0 + (1 - v0) * t[:, None]), -1)
        self.luoi(ten, V, U, C := np.asarray(c, float) * g().uniform(.86, 1.12), dv(N))
        if xa and g().random() < xa:
            j = dot // 2 + dot % 2
            self.xa([G[0], G[j] + ng * rong * .42 / xa ** .5, G[-1], G[j] - ng * rong * .42 / xa ** .5], [[0, 1, 2, 3]], mau(B4.TB[ten]) * C, N[j, cot // 2])
        return G

    def hoa(self, ten, tam, huong, r, khum=.25, c=1.0, xoay_=None, xa=0.0, phap=None, tron_=.45, gap=False):
        """Bông nhỏ là một tấm lõm lòng chén: bốn tam giác (gap: chỉ gập đôi, hai tam giác). r: nửa bề rộng."""
        h, tam = dv(huong), np.asarray(tam, float)
        u = dv(np.cross(h, (.31, .22, 1))); v = np.cross(h, u)
        a = g().uniform(0, 6.3) if xoay_ is None else xoay_
        u, v = u * math.cos(a) + v * math.sin(a), v * math.cos(a) - u * math.sin(a)
        G = np.array([(-1, -1), (1, -1), (1, 1), (-1, 1)], float)
        V = np.vstack([[tam - h * r * khum * .5], tam + (G[:, :1] * u + G[:, 1:] * v) * r + h * r * khum])
        N = np.vstack([[h], dv(h - (G[:, :1] * u + G[:, 1:] * v) * khum * .7)])
        if phap is not None:
            N = dv(N * (1 - tron_) + dv(phap) * tron_)
        c = np.asarray(c, float) * g().uniform(.9, 1.08)
        if gap:
            V[[1, 3]] -= h * r * khum
            self.mat(ten, V[1:], [[0, 1, 2], [0, 2, 3]], G / 2 + .5, c, N[1:])
        else:
            self.mat(ten, V, [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 1]], np.vstack([[(.5, .5)], G / 2 + .5]), c, N)
        if xa and g().random() < xa:
            self.xa(tam + np.array([u, v, -u, -v]) * r * .92 / min(1, xa) ** .5, [[0, 1, 2, 3]], mau(B4.TB[ten]) * c, h if phap is None else phap)

    def the(self, ten, goc, b, t, rong, cao, c=1.0, N=UP, c_duoi=.6, cat=1.0):
        """Tấm phẳng dựng từ gốc: b hướng ngang, t hướng lên."""
        V = np.array([goc - b * rong / 2, goc + b * rong / 2, goc + b * rong / 2 + t * cao, goc - b * rong / 2 + t * cao])
        self.mat(ten, V, [[0, 1, 2, 3]], [(0, 0), (1, 0), (1, cat), (0, cat)], np.array([[c_duoi], [c_duoi], [1], [1]]) * c, N)

    def dung_hoa(self, ten, tam, h, r, c=1.0, xa=0.0):
        """Hoa có chiều trên dưới (lục bình, lan): tấm quay mặt về h, đỉnh hình hướng lên."""
        h = dv(h)
        b = dv(np.cross(UP, h))
        t = np.cross(h, b)
        self.the(ten, np.asarray(tam, float) - t * r, b, t, 2 * r, 2 * r, c, h, .92)
        if xa and g().random() < xa:
            q = r / xa ** .5
            self.xa(tam + np.array([b, t, -b, -t]) * q, [[0, 1, 2, 3]], mau(B4.TB[ten]) * c, h)

    def tam_la(self, ten, tam, h, dau, r, long=.15, gon=.05, c=1.0, n=4, tamv=.5, xa=0.0, phap=None):
        """Lá tròn hay chia thuỳ, cuống đính ở giữa phiến: lưới n x n, lòng hơi trũng, mặt gợn. dau: hướng mũi lá."""
        h = dv(h)
        t = dv(np.asarray(dau, float) - h * (np.asarray(dau, float) @ h))
        b = np.cross(t, h)
        s = np.linspace(-1, 1, n + 1)
        X, Y = np.meshgrid(s, s)
        ph = g().uniform(0, 6)
        Z = long * (X ** 2 + (Y - (tamv * 2 - 1)) ** 2) * .5 + gon * np.sin(X * 4 + ph) * np.cos(Y * 4 + ph) - long * .5 * (X ** 4 + Y ** 4) * .5
        V = np.asarray(tam, float) + r * (X[..., None] * b + (Y - (tamv * 2 - 1))[..., None] * t + Z[..., None] * h)
        N = np.broadcast_to(h, V.shape) - (X[..., None] * b + Y[..., None] * t) * long * .8 if phap is None else np.broadcast_to(dv(h * .7 + dv(phap) * .6), V.shape)
        self.luoi(ten, V, np.stack([X, Y], -1) / 2 + .5, np.asarray(c, float) * g().uniform(.9, 1.1), dv(N))
        if xa and g().random() < xa:
            self.xa([V[0, n // 2], V[n // 2, n], V[n, n // 2], V[n // 2, 0]], [[0, 1, 2, 3]], mau(B4.TB[ten]) * c, h)

    def do(self):
        k = self.k
        if self.V:
            with k.chat("la-4"), k.chi("gan"):
                k.them(np.concatenate(self.V), self.F, np.clip(np.concatenate(self.C), 0, 1), np.concatenate(self.N), uv=np.concatenate(self.U))
        if self.xV:
            with k.chat("la-xanh"), k.chi("xa"):
                k.them(np.concatenate(self.xV), self.xF, np.concatenate(self.xC), np.concatenate(self.xN))


def huong(a, nang=0.0):
    """Hướng quay quanh trục đứng góc a, ngóc lên nang (radian)."""
    return np.array([math.cos(a) * math.cos(nang), math.sin(nang), math.sin(a) * math.cos(nang)])


def mat_nuoc(k, ban, c="#24403a", y=.012, n=40, meo=.05, c2="#3d5a48"):
    """Vũng nước mép lượn; ngoài mép là bờ bùn mỏng."""
    a = np.arange(n) * TAU / n
    r = ban * (1 + meo * np.sin(a * 3 + 1) + meo * .6 * np.sin(a * 5 + 2.2))
    d = np.stack([np.cos(a), 0 * a, np.sin(a)], 1)
    V = np.vstack([[UP * y]] + [d * (r * q)[:, None] + UP * y for q in (.5, 1)])
    F = [[0, 1 + (j + 1) % n, 1 + j] for j in range(n)] + [[1 + j, 1 + (j + 1) % n, 1 + n + (j + 1) % n, 1 + n + j] for j in range(n)]
    with k.chat("nuoc"):
        k.them(V, F, np.vstack([np.tile(mau(c), (1 + n, 1)), np.tile(mau(c2), (n, 1))]), np.tile(UP, (len(V), 1)))
    return a, r


# ===== SEN =====
def canh_sen(G, tam, a, nang, L, W, khum=.32, ngon=.25, dot=5, cot=5, c=1.0, truc=UP, ten="canh-sen"):
    """Một cánh sen lòng thuyền. nang: góc với trục hoa ở gốc; ngon: cong vào (dương) hay ngả ra (âm) ở đầu cánh."""
    d0 = huong(a)
    if truc is not UP:  # nghiêng cả bông
        M = _xoay_toi(truc); d0 = M @ d0
    t = 1 - (1 - np.linspace(0, 1, dot + 1)) ** 1.45  # chia dày ở mũi cánh cho tròn
    th = nang + .30 * np.sin(np.pi * np.minimum(t * 1.5, 1)) - ngon * 2 * t ** 1.6
    b = d0 * np.sin(th)[:, None] + truc * np.cos(th)[:, None]
    P = tam + d0 * L * .05 + np.r_[np.zeros((1, 3)), np.cumsum((b[1:] + b[:-1]) / 2 * np.diff(t)[:, None], 0)] * L
    ng = np.cross(truc, d0)
    s = np.linspace(-1, 1, cot)
    w = W / 2 * np.clip(np.sin(np.pi * np.clip(.07 + .93 * t, 0, 1) ** 1.05), 0, 1) ** .74
    w[-1] = W * .015
    ra = np.cross(b, ng)  # phía ngoài bông
    ra = ra * np.sign((ra @ d0).sum())
    V = P[:, None] + ng * (s[None] * w[:, None])[..., None] - ra[:, None] * (khum * W * s[None] ** 2 * (w / w.max())[:, None])[..., None]
    N = ra[:, None] + ng * (s * khum * 1.7)[None, :, None]
    U = np.stack(np.broadcast_arrays((s[None] + 1) / 2, t[:, None]), -1)
    if np.cross(V[0, 1] - V[0, 0], V[1, 0] - V[0, 0]) @ ra[0] < 0:
        V, N, U = V[:, ::-1], N[:, ::-1], U[:, ::-1]
    m = np.asarray(c, float) * g().uniform(.93, 1.05)
    # hai mặt riêng: mặt lòng hứng sáng từ trên, như cánh thật mỏng cho nắng xuyên qua
    G.luoi(ten, V, U, m, dv(dv(N) + UP * .45))
    trong = V - ra[:, None] * L * .006
    G.luoi(ten, trong[:, ::-1], U[:, ::-1], m, dv(truc * 1.0 - dv(N)[:, ::-1] * .55 + UP * .2))
    j = dot // 2 + 1
    return np.array([P[0], V[j, 0], V[-1, cot // 2], V[j, -1]]), ra[j]


def _xoay_toi(h):
    """Ma trận đưa trục đứng tới hướng h."""
    h = dv(h)
    v, c = np.cross(UP, h), h[1]
    K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return np.eye(3) + K + K @ K / (1 + c)


def hoa_sen(k, G, tam, L, no=1.0, ky=False, truc=UP, xa=True):
    """Bông sen. no: 1 nở bung, .5 hé, 0 nụ. ky: nhiều lớp cánh và chia lưới mịn để nhìn gần."""
    lop = ([(5, 1.42, .84, .47, -.12), (7, 1.18, 1.0, .53, .06), (7, .90, 1.02, .53, .16), (7, .66, .94, .48, .22), (5, .52, .76, .40, .22)] if ky else
           [(6, 1.42, .92, .52, -.12), (7, 1.0, 1.0, .52, .08), (6, .58, .92, .48, .2)] if no > .7 else
           [(5, .80, .95, .52, .30), (5, .52, 1.0, .55, .33), (4, .3, .92, .5, .30)] if no > .3 else [(4, .42, .92, .62, .36), (4, .26, 1.0, .58, .30)])
    for i, (n, th, dai, rong, ngon) in enumerate(lop):
        for j in range(n):
            a = (j + .5 * (i % 2) + g().uniform(-.10, .10)) * TAU / n + i * .23
            q, ra = canh_sen(G, tam, a, th + g().uniform(-.08, .08), L * dai * g().uniform(.94, 1.05), L * rong, .34 if no > .3 else .42, ngon + g().uniform(-.05, .05), 7 if ky else 4, 7 if ky else 4, 1.0, truc)
            if xa and (j % 2 == 0 or n < 6):
                m = (q[1] + q[3]) / 2
                e = (q[1] - q[3]) * .75
                G.xa([q[0], m + e, q[2], m - e], [[0, 1, 2], [0, 2, 3]], tron("#f3d3d4", "#d9628f", [.1, .55, 1, .55]), ra * .5 + UP)
    if no < .4:
        return
    M = _xoay_toi(truc)
    guong(k, tam + truc * L * .03, L * .17, L * .30, truc, "#c3b84c", ky)
    n = 130 if ky else 34  # nhị vàng, đầu gạo trắng
    V, F, C = [], [], []
    for i in range(n):
        a, r = i * 2.39996, L * (.19 + .15 * g().random())
        d = M @ huong(a)
        p0, p1 = tam + d * L * .10 + truc * L * .05, tam + d * r + truc * L * g().uniform(.17, .33)
        b, m = np.cross(truc, d) * L * .008, p0 * .3 + p1 * .7 + d * L * .02
        o, e = len(V), dv(p1 - m) * L * .055
        V += [p0 - b, p0 + b, p1 + b, p1 - b, p1 - b * 2.2, p1 + b * 2.2, p1 + e]
        F += [[o + 3, o + 2, o + 1, o], [o + 6, o + 5, o + 4]]
        C += [mau("#e8c14a")] * 2 + [mau("#f2d566")] * 2 + [mau("#fbf0bf")] * 3
    with k.chat("la-xanh"), k.chi("gan"):
        k.them(V, F, np.array(C), np.tile(truc, (len(V), 1)))


def guong(k, tam, r, cao, truc=UP, c="#7fa048", ky=False, hat="#e4dc8c"):
    """Gương sen: nón ngược, mặt phẳng có hạt nằm trong lỗ."""
    n = 18 if ky else 10
    a, M = np.arange(n) * TAU / n, _xoay_toi(truc)
    vong = [(0, .24), (.35, .52), (.75, .93), (.92, 1.02), (1, .97), (1.0, .88)]
    V = np.concatenate([np.stack([np.cos(a) * r * q * (1 + .03 * np.cos(a * 6)), 0 * a + y * cao, np.sin(a) * r * q], 1) for y, q in vong] + [[(0, cao * .985, 0)]])
    m = len(vong)
    F = [[i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n] for i in range(m - 1) for j in range(n)] + [[(m - 1) * n + (j + 1) % n, (m - 1) * n + j, m * n] for j in range(n)]
    s = np.r_[np.repeat([.55, .7, .9, 1.05, 1.15, 1.1], n), 1.1]
    with k.chat("son"):
        k.them((M @ V.T).T + tam, F, mau(c) * s[:, None])
    P, Fh = _cau(1 if ky else 0)
    for i in range(13 if ky else 7):
        q = r * .24 * math.sqrt(i + (.0 if i else 0))
        p = tam + M @ np.array([math.cos(i * 2.4) * q, cao * 1.0, math.sin(i * 2.4) * q])
        with k.chat("son"), k.chi("gan"):
            k.them((M @ (P * (r * .10, r * .09, r * .10)).T).T + p, Fh, tron(mau(c) * .45, hat, P[:, 1] * 2), (M @ P.T).T)


def la_sen(k, G, tam, R, kieu, truc=UP, c=1.0, n=20):
    """Lá sen. kieu "noi": nằm trên mặt nước; "dung": lòng chảo; "non": hai mép còn cuộn vào."""
    M, ph = _xoay_toi(truc), g().uniform(0, 6)
    a = np.arange(n + 1) * TAU / n
    rr = np.array([0, .14, .42, .74, 1.0])
    V, N = [], []
    for r in rr:
        s = 1 + (.035 * np.sin(a * 5 + ph) + .02 * np.sin(a * 9 + ph)) * r
        if kieu == "noi":
            y = R * (.02 * r ** 6 * (1 + np.sin(a * 4 + ph)) + .012 * (1 - r))
            ng = .02 * r
        else:
            sau = .34 if kieu == "dung" else .85
            # lòng chảo, mép lượn sóng vểnh lên rủ xuống
            y = R * (sau * (r ** 1.35) * (1 - .30 * r ** 3) - .02 + (.085 * np.sin(a * 4 + ph) + .05 * np.sin(a * 7 + ph * 2)) * r ** 3.2)
            ng = sau * .9 * (1 - .7 * r)
        d = np.stack([np.cos(a), 0 * a, np.sin(a)], 1)
        x = d * (R * r * s)[:, None]
        if kieu == "non":  # cuộn hai mép theo trục x
            x[:, 0] *= .55
        V.append(x + UP * np.asarray(y).reshape(-1, 1)); N.append(UP - d * ng)
    V, N = np.array(V), dv(np.array(N))
    U = np.stack([np.outer(rr * .485, np.cos(a)) + .5, np.outer(rr * .485, np.sin(a)) + .5], -1)
    V, N = (M @ V.reshape(-1, 3).T).T.reshape(V.shape) + tam, (M @ N.reshape(-1, 3).T).T.reshape(V.shape)
    C = np.broadcast_to(np.asarray(c, float), V.shape).copy()
    # vòng trong cùng là quạt tam giác
    G.mat("la-sen", np.vstack([V[0, :1], V[1]]), [[0, j + 2, j + 1] for j in range(n)], np.vstack([[(.5, .5)], U[1]]), C[0, 0], np.vstack([N[0, :1], N[1]]))
    G.luoi("la-sen", V[1:], U[1:], C[1:], N[1:])
    G.xa(np.vstack([V[0, :1], V[-1, :-1:2]]), [[0, 1 + (j + 1) % (n // 2), 1 + j] for j in range(n // 2)], mau("#5f8f50") * np.asarray(c), M @ UP)


def cuong_sen(k, a, b, r=.008, c="#4f7a3a", gai=0):
    P = ong(k, c, [a, (np.asarray(a) + b) / 2 + g().normal(0, .02, 3) * (1, 0, 1), b], [r * 1.1, r, r * .85], 6 if gai else 5, 5 if gai else 3, "#7f9f4c", chat="son")
    if gai:
        V = []
        for i in range(gai):
            t, q = g().random(), huong(g().uniform(0, 6.28))
            p = np.array([np.interp(t, np.linspace(0, 1, len(P)), P[:, j]) for j in range(3)])
            V += [p + UP * .0014, p - UP * .0014, p + q * r * 1.5]
        with k.chat("la-xanh"), k.chi("gan"):
            k.them(V, np.arange(len(V)).reshape(-1, 3), "#5a6b34", np.tile(UP, (len(V), 1)))


@mau_cay("dam-sen", "hoa-canh", ao=.35, dam=.6, xa=1500)
def dam_sen(k):
    G = Gom(k)
    mat_nuoc(k, 1.62, "#1c3830", c2="#2f4f3c", n=56)
    noi = [(1.12, .30, .34), (-1.15, .55, .31), (.35, 1.2, .30), (-.42, 1.12, .24), (1.0, -.72, .30), (-1.05, -.55, .27), (-.25, -1.28, .30), (.42, -1.22, .20), (1.28, .92, .17), (-1.32, -.02, .17), (.72, .86, .20), (-.86, 1.10, .15)]
    for x, z, r in noi:
        la_sen(k, G, np.array([x, .022 + g().uniform(0, .006), z]), r, "noi", c=tron("#ffffff", "#d8e0a0", g().random() * .8))
    dung = [(-.55, -.55, .62, .40), (.35, -.70, .92, .43), (-.05, -.15, .74, .37), (.78, -.10, .55, .36), (-.90, .10, .84, .39), (-.35, .52, .46, .33), (.42, .45, .60, .34), (.02, -1.0, .58, .33), (-.52, -1.05, .95, .34), (.98, -.52, .98, .33)]
    for i, (x, z, y, r) in enumerate(dung):
        h = dv(np.array([x * .22, 1, z * .22 + .10]) + g().normal(0, .10, 3))
        p = np.array([x, y, z])
        la_sen(k, G, p, r, "dung", h, tron("#ffffff", "#c6d8a0", g().random() * .7) * (.9 + .1 * (i % 3)))
        cuong_sen(k, (x * .88, -.02, z * .88), p, .0085)
    for x, z, y in ((-.72, .82, .36), (.70, .62, .30)):  # lá non cuộn
        la_sen(k, G, np.array([x, y, z]), .13, "non", dv((.2, 1, .3)), (.95, 1, .7), 12)
        cuong_sen(k, (x, -.02, z), (x, y, z), .006)
    for x, z, y, L, no, tr in ((.10, .20, 1.10, .185, 1, (.05, 1, .22)), (-.62, -.12, 1.22, .175, 1, (-.2, 1, .2)), (.66, -.40, 1.26, .17, .5, (.1, 1, .1)), (.95, .30, .82, .165, 1, (.25, 1, .28)),
                               (-.15, -.72, 1.34, .145, 0, (.02, 1, 0)), (-1.02, .46, .92, .13, 0, (-.12, 1, .05)), (.30, .78, .74, .12, 0, (.1, 1, .1))):
        p, h = np.array([x, y, z]), dv(tr)
        hoa_sen(k, G, p, L, no, truc=h)
        cuong_sen(k, (x * .9, -.02, z * .9), p + h * .01, .0075)
    for x, z, y, c, h in ((-.30, .30, .96, "#7f9c46", (-.1, 1, .25)), (.48, -1.02, 1.10, "#8a7a45", (.3, 1, .2)), (-.98, -.45, 1.08, "#86a04a", (-.3, 1, .15))):
        p, h = np.array([x, y, z]), dv(h)
        guong(k, p, .055, .065, h, c)
        cuong_sen(k, (x * .9, -.02, z * .9), p + h * .01, .007)
    for x, z in ((.75, 1.22), (-1.28, .28), (.12, .82), (1.25, -.15), (-.75, -1.1)):
        G.hoa("bui-nuoc", (x, .022, z), UP, .15, 0, .8)
    G.do()


@mau_cay("bong-sen", "hoa-canh", ao=.05, dam=.55, xa=900)
def bong_sen(k):
    G, h = Gom(k), dv((.06, 1, .16))
    p = np.array([0, .52, 0])
    hoa_sen(k, G, p, .155, 1, True, h)
    cuong_sen(k, (.01, 0, -.03), p + h * .004, .0062, gai=70)
    G.do()


# ===== RUỘNG LÚA 4 x 4 m: hàng cách 20 cm, ghép cạnh nhau liền hàng =====
def ruong(k, ten, cao, rong, c_dat, nuoc=None, moi=2, sang=1.0, xa_c=("#2f4a1c", "#86a848"), n=20, cat=.95):
    """moi: số tấm bắt chéo mỗi khóm (mỗi tấm hai mặt). nuoc: màu nước, bỏ trống là ruộng đã tháo cạn. cat: phần hình lúa lấy từ dưới lên."""
    G, b = Gom(k), 4 / n
    s = np.linspace(-2, 2, 17)
    X, Z = np.meshgrid(s, s)
    # loang màu tuần hoàn 4 m để mảng nọ nối mảng kia không lộ đường ghép
    song = lambda x, z: np.sin(x * TAU / 4 * 2 + 1) * np.sin(z * TAU / 4 + .6) * .5 + np.sin(x * TAU / 4 * 3 + z * TAU / 4 * 2) * .5
    V = np.stack([X, 0 * X + (.03 if nuoc else .012) + .01 * song(X, Z) * (nuoc is None), Z], -1).reshape(-1, 3)
    F = [[i * 17 + j, (i + 1) * 17 + j, (i + 1) * 17 + j + 1, i * 17 + j + 1] for i in range(16) for j in range(16)]
    q = (song(X, Z).ravel() * .5 + .5)
    with k.chat("nuoc" if nuoc else "dat"):
        k.them(V, F, tron(nuoc, tron(nuoc, c_dat, .55), q) if nuoc else tron(c_dat, mau(c_dat) * .7, q), np.tile(UP, (len(V), 1)))
    i, j = [x.ravel() for x in np.meshgrid(np.arange(n), np.arange(n))]
    P = np.stack([b * (i + .5) - 2, 0 * i + .0, b * (j + .5) - 2], 1) + g().normal(0, .012, (n * n, 3)) * (1, 0, 1)
    for p in P:
        w = 1 + .07 * song(p[0], p[2]) + g().uniform(-.07, .07)
        a0, m = g().uniform(0, math.pi), g().uniform(.86, 1.12) * sang * (1 + .06 * song(p[0] + 1, p[2])) * np.array([1 + g().uniform(-.04, .06), 1, 1])
        for t in range(moi):
            a = a0 + t * math.pi / moi
            d, ng = huong(a), huong(a + math.pi / 2)
            for sg in (1, -1):  # hai mặt riêng, khỏi bị lật pháp tuyến
                e = d * sg
                G.the(ten, p + ng * sg * .012, e, dv(UP + ng * sg * .05), rong * w * g().choice((1, 1.04)), cao * w * cat, m, dv(UP * .3 + ng * sg), .42, cat)
    G.do()
    # bản xa: mỗi hàng một dải mái nhà mép răng cưa
    m = 12
    x = np.linspace(-2, 2, m + 1)
    for z in np.arange(10) * .4 - 1.8:
        t = cao * (.80 + .10 * (np.arange(m + 1) % 2) + .06 * song(x, z))
        t[-1] = t[0]
        V = np.concatenate([np.stack([x, 0 * x + cao * .12, 0 * x + z + .2], 1), np.stack([x, t, 0 * x + z], 1), np.stack([x, 0 * x + cao * .12, 0 * x + z - .2], 1)])
        with k.chat("la-xanh"), k.chi("xa"):
            k.them(V, [[r * (m + 1) + c, r * (m + 1) + c + 1, (r + 1) * (m + 1) + c + 1, (r + 1) * (m + 1) + c] for r in (0, 1) for c in range(m)], np.repeat([mau(xa_c[0]), mau(xa_c[1]), mau(xa_c[0])], m + 1, 0),
                   np.repeat([(0, 1, .5), (0, 1, 0), (0, 1, -.5)], m + 1, 0))


@mau_cay("ruong-lua-xanh", "nong-san", ao=.25, dam=.3, xa=900)
def ruong_lua_xanh(k):
    ruong(k, "lua-xanh", .56, .34, "#5a4a30", "#5d6c5c", sang=1.25, n=16)


@mau_cay("ruong-lua-tro", "nong-san", ao=.3, dam=.3, xa=900)
def ruong_lua_tro(k):
    ruong(k, "lua-tro", .92, .50, "#4f4129", "#434a36", sang=1.25, xa_c=("#46542a", "#a3b25a"))


@mau_cay("ruong-lua-chin", "nong-san", ao=.3, dam=.3, xa=900)
def ruong_lua_chin(k):
    ruong(k, "lua-chin", 1.02, .56, "#6b5436", sang=1.2, xa_c=("#6a5c30", "#c6ac5e"), cat=.77)


# ===== CÂY THẾ TRONG CHẬU =====
def tien_tron(k, chat, vong, canh=32, c=None):
    """Vật tiện tròn: vong là [(bán kính, cao, màu)]."""
    a = np.arange(canh) * TAU / canh
    V = np.concatenate([np.stack([np.cos(a) * r, 0 * a + y, np.sin(a) * r], 1) for r, y, _ in vong])
    F = [[i * canh + j, (i + 1) * canh + j, (i + 1) * canh + (j + 1) % canh, i * canh + (j + 1) % canh] for i in range(len(vong) - 1) for j in range(canh)]
    b = np.arange(0, canh, 4)
    i2 = [i * canh + j for i in range(len(vong)) for j in b]
    m = len(b)
    F2 = [[i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(len(vong) - 1) for j in range(m)]
    with k.chat(chat):
        k.them(V, F, np.repeat([mau(q) for *_, q in vong], canh, 0), nhe=(V[i2], F2, i2))


def chau(k, R, H, men, vien, lam=False, G=None):
    """Chậu tròn miệng loe, có chân, đất phủ rêu. lam: vẽ hoa lam quanh bụng chậu."""
    vong = [(R * .60, 0, vien), (R * .64, H * .05, vien), (R * .66, H * .10, men), (R * .78, H * .24, men), (R * .90, H * .48, men), (R * .965, H * .72, men), (R * .97, H * .84, men),
            (R * .975, H * .85, vien), (R * 1.07, H * .88, vien), (R * 1.09, H * .94, vien), (R * 1.06, H * .995, vien), (R * 1.0, H, men), (R * .95, H * .98, men), (R * .93, H * .86, men)]
    tien_tron(k, "men", vong)
    n = 24
    a = np.arange(n) * TAU / n
    r = np.array([.93, .6, .25])
    V = np.concatenate([[(0, H * .97, 0)]] + [np.stack([np.cos(a) * R * q, 0 * a + H * (.90 + .07 * (1 - q)) + g().normal(0, .003, n), np.sin(a) * R * q], 1) for q in r[::-1]])
    F = [[0, 1 + (j + 1) % n, 1 + j] for j in range(n)] + [[1 + i * n + j, 1 + i * n + (j + 1) % n, 1 + (i + 1) * n + (j + 1) % n, 1 + (i + 1) * n + j] for i in (0, 1) for j in range(n)]
    with k.chat("dat"):
        k.them(V, F, tron("#4a3a28", "#5f6f34", g().random(len(V))))
    if lam:
        m, y = 36, np.array([.14, .24, .48, .72, .83])
        rr = np.interp(y, [.10, .24, .48, .72, .84], [.66, .78, .90, .965, .97]) * R + .0025
        a = np.linspace(0, TAU, m + 1)
        V = np.stack([np.stack([np.cos(a) * q, 0 * a + H * z, np.sin(a) * q], 1) for q, z in zip(rr, y)])
        N = np.stack([np.cos(a), 0 * a - .15, np.sin(a)], 1)
        # dải hoa lam lặp hai lần quanh chậu
        for nua in (0, 1):
            c = slice(nua * m // 2, nua * m // 2 + m // 2 + 1)
            W = V[:, c]
            U = np.stack(np.broadcast_arrays(np.linspace(1, 0, W.shape[1])[None], ((y - .14) / .69)[:, None]), -1)
            G.luoi("hoa-lam", W[:, ::-1], U[:, ::-1], 1.0, np.broadcast_to(N[None, c], W.shape)[:, ::-1])


def than_the(k, P, r, vo, vo2, canh=12, doan=22, re=6):
    """Thân cây thế: u bướu, gốc bạnh rễ nổi."""
    f = g().uniform(0, 6, 4)
    song = lambda a, t: (1 + .75 * math.exp(-t * 13) * (.35 + np.maximum(0, np.cos(a * re + f[0])) ** 1.4) + .10 * np.sin(a * 2 + t * 17 + f[1]) + .09 * np.sin(a * 3 - t * 26 + f[2]) + .06 * np.sin(t * 60 + f[3]))
    return ong(k, vo, P, r, canh, doan, vo2, song=song, nut=.05)


def canh_the(k, goc, h, L, r, vo, vo2, so=7, xoe=.55, ngoc=.25, con=3, dep=.5):
    """Cành thế: trục khúc khuỷu, tay rẽ hai bên, mỗi tay thêm nhánh con. Trả về [(điểm, hướng)] dọc các nhánh nhỏ."""
    h = dv(h)
    b = dv(np.cross(h, UP))
    P = [np.asarray(goc, float)]
    d = h
    for i in range(5):
        d = dv(h + b * (-1) ** i * g().uniform(.2, .5) + UP * (ngoc * (i / 4) + g().uniform(-.18, .18)))
        P.append(P[-1] + d * L / 5)
    Q = ong(k, vo, P, [r, r * .75, r * .5, r * .25], 6, 8, vo2, nut=.07)
    cho = []

    def nhanh(p, d, l, ban, cap):
        m = p + d * l * .5 + g().normal(0, .05, 3) * l
        e = p + d * l + UP * l * g().uniform(-.02, .16)
        if cap == 0 or ban > .003:
            ong(k, vo, [p, m, e], [ban, ban * .7, ban * .35], 3, 1 if cap else 2, vo2, xa=cap == 0)
        for t in (.45, .75, 1.0) if cap else (.6, 1.0):
            cho.append((p + (e - p) * t, d))
        if cap < 1:
            for i in range(con):
                t = (i + 1) / con
                s = (-1) ** i
                nhanh(p + (e - p) * t, dv(d + np.cross(d, UP) * s * g().uniform(.6, 1.1) + UP * g().uniform(-.1, dep)), l * g().uniform(.45, .7), ban * .6, cap + 1)
    for i in range(so):
        t = .28 + .72 * (i + .5) / so
        p = np.array([np.interp(t, np.linspace(0, 1, len(Q)), Q[:, j]) for j in range(3)])
        s = (-1) ** i
        nhanh(p, dv(h * .7 + b * s * xoe * 1.6 + UP * g().uniform(-.05, dep)), L * g().uniform(.28, .42) * (1.15 - .4 * t), r * .34, 0)
    nhanh(Q[-1], dv(h + UP * .4), L * .28, r * .25, 0)
    return cho


def rac_hoa(G, cho, ten, r, moi, tam, loc=0.0, xa=.5, lech=.03, cl=1.0, s_loc=1.4, thua=0.0):
    """Hoa bám dày dọc cành nhỏ, quay ra ngoài tán; loc: tỉ lệ nhánh lộc non."""
    for p, d in cho:
        if g().random() < thua:
            continue
        ra = dv(p - tam)
        for i in range(moi):
            h = dv(ra * .55 + g().normal(0, .7, 3) + UP * .25)
            q = p + h * lech * g().uniform(.6, 1.3) + g().normal(0, lech * .8, 3)
            G.hoa(ten[g().integers(len(ten))], q, h, r * g().uniform(.72, 1.1), .3, .86 + .2 * np.clip((q - tam) @ ra * 1.2 + .6, 0, 1), xa=xa, phap=h + ra * .5, gap=True)
        if g().random() < loc:
            h = dv(ra + UP * .8 + g().normal(0, .3, 3))
            b = dv(np.cross(h, g().normal(0, 1, 3)))
            G.the("loc", p, b, h, r * s_loc, r * s_loc, cl, dv(np.cross(b, h) * .4 + ra + UP * .5), .8)


def bup(k, cho, r, c, ti, dai=1.5):
    """Nụ nhỏ bám cành: bầu tám mặt."""
    B = np.array([(1, 0, 0), (0, 0, 1), (-1, 0, 0), (0, 0, -1), (0, dai, 0), (0, -dai, 0)], float)
    Fb = [[4, 1, 0], [4, 2, 1], [4, 3, 2], [4, 0, 3], [5, 0, 1], [5, 1, 2], [5, 2, 3], [5, 3, 0]]
    V, F, C, N = [], [], [], []
    for p, d in cho:
        if g().random() < ti:
            F += [[len(V) * 6 + i for i in f] for f in Fb]
            V.append(B * r * g().uniform(.7, 1.1) + p + g().normal(0, r * 1.6, 3) + UP * r); N.append(B); C.append(np.tile(tron(c[0], c[1], g().random()), (6, 1)) * np.array([1, 1, 1, 1, 1.2, .7])[:, None])
    if V:
        with k.chat("men"), k.chi("gan"):
            k.them(np.concatenate(V), F, np.concatenate(C), dv(np.concatenate(N)))


@mau_cay("mai-vang", "hoa-canh", ao=.3, dam=.55, xa=1500)
def mai_vang(k):
    G = Gom(k)
    H = .40
    chau(k, .42, H, "#f1f3f0", "#2f4f9c", True, G)
    # gốc cổ thụ nghiêng rồi vặn lại, ngọn về đúng tâm chậu
    P = than_the(k, [(-.05, H * .9, 0), (-.02, H + .14, .02), (.13, H + .34, .05), (.10, H + .58, -.02), (-.07, H + .80, -.04), (-.06, H + 1.02, .03), (.03, H + 1.24, .02)], [.105, .095, .082, .062, .045, .028, .012], "#6b5a48", "#8a7660")
    tam = np.array([0, H + .62, 0])
    cho = []
    for t, a, L, r in ((.30, .1, .62, .036), (.36, 3.0, .66, .036), (.44, 1.6, .50, .030), (.50, 4.5, .52, .030), (.58, 5.7, .50, .027), (.62, 2.5, .48, .025), (.72, .9, .36, .020), (.76, 3.8, .36, .019), (.86, 5.3, .26, .014), (.88, 2.0, .26, .013)):
        i = t * (len(P) - 1)
        p = np.array([np.interp(i, np.arange(len(P)), P[:, j]) for j in range(3)])
        cho += canh_the(k, p, huong(a, .10), L, r, "#6b5a48", "#86705a", 5, .55, .10, 3, .35)
    cho += canh_the(k, P[-2], (.1, 1, 0), .22, .012, "#6b5a48", "#86705a", 4, .8, .1, 2)
    rac_hoa(G, cho, ("mai",), .036, 2, tam, .28, .30, .026, 1.0, 1.9, .12)
    bup(k, cho, .0085, ("#9fb03c", "#e8c83a"), .30)
    for i in range(9):  # cánh rụng trên mặt chậu
        a, r = g().uniform(0, 6.3), .37 * math.sqrt(g().random())
        G.hoa("mai", (math.cos(a) * r, H * .955, math.sin(a) * r), UP, .026, .1, .95)
    G.do()


@mau_cay("dao-bich", "hoa-canh", ao=.35, dam=.55, xa=1500)
def dao_bich(k):
    G = Gom(k)
    H = .34
    chau(k, .38, H, "#4a2a1c", "#2e1a12")
    P = than_the(k, [(0, H * .9, 0), (.03, H + .16, .01), (-.05, H + .36, .04), (.05, H + .58, 0), (.0, H + .82, -.03)], [.080, .066, .056, .042, .014], "#4c3a34", "#6a5248", 10, 16, 5)
    tam = np.array([0, H + .75, 0])
    cho = []
    for t, a, L, r, ng in ((.34, .3, .78, .032, .45), (.42, 2.5, .82, .032, .42), (.50, 4.4, .80, .031, .45), (.60, 5.6, .78, .028, .62), (.66, 1.4, .80, .028, .62), (.76, 3.4, .78, .026, .72), (.90, .8, .76, .022, 1.0), (.95, 4.9, .72, .020, 1.05), (1, 2.6, .72, .020, 1.15)):
        i = t * (len(P) - 1)
        p = np.array([np.interp(i, np.arange(len(P)), P[:, j]) for j in range(3)])
        cho += canh_the(k, p, huong(a, ng), L, r, "#4c3a34", "#75544a", 6, .42, .35, 3, .75)
    rac_hoa(G, cho, ("dao",), .029, 2, tam, .22, .32, .022, 1.0, 2.2, .08)
    bup(k, cho, .0085, ("#c22a5c", "#e8537f"), .55, 1.25)
    G.do()


# ===== CÀ PHÊ =====
def ca_phe(k, hoa_=False):
    """Bụi cà phê ba thân: cành ngang dài trĩu xuống, lá to bóng mọc đối, mỗi đốt cành một chùm quả hay hoa."""
    G = Gom(k)
    vo, vo2 = "#75654f", "#8f8468"
    tam = np.array([0, .72, 0])
    for q, (a0, nga, H) in enumerate(((.4, .16, 1.72), (2.5, .20, 1.52), (4.6, .19, 1.60))):
        d0 = huong(a0)
        P = ong(k, vo, [d0 * .05 - UP * .03, d0 * (.05 + nga * .5) + UP * H * .35, d0 * (.05 + nga) + UP * H * .7, d0 * (.05 + nga * 1.1) + UP * H], [.028, .023, .016, .006], 6, 8, "#7d8a4a", song=goc_re(4, .5, .04), nut=.05)
        tang = 8
        for i in range(tang):
            t = i / (tang - 1)
            y = .24 + (H - .30) * t
            goc = np.array([np.interp(y, P[:, 1], P[:, j]) for j in range(3)])
            for s in range(2 if t < 1 else 3):
                a = a0 + (s * math.pi + i * math.pi / 2 if t < 1 else s * TAU / 3) + g().uniform(-.3, .3) + (.6 if q % 2 else 0)
                h = huong(a)
                ra = h @ d0  # cành quay ra ngoài bụi dài hơn cành quay vào trong
                l = (.36 + .36 * math.sin(math.pi * min(1, .22 + .72 * t))) * (1 + .22 * ra) * g().uniform(.9, 1.1)
                h, b = huong(a), huong(a + math.pi / 2)
                ngoc, ru = .42 + .45 * t, .95 - .25 * t if not hoa_ else .75 - .25 * t
                f = lambda v: goc + h * l * (v - .12 * v * v) + UP * l * (ngoc * v - ru * v * v)
                ong(k, vo2, [f(0), f(.35), f(.7), f(1)], [.0085, .006, .0045, .003], 4, 4, "#86944e", xa=False)
                dot_ = max(3, round(l / .098))
                for j in range(dot_ + 1):
                    v = .14 + .86 * j / dot_
                    p, tr_ = f(v), j == dot_
                    for sg in (-1, 1):  # lá mọc đối hai bên đốt, đầu cành là đôi lá non
                        if v < .30 and ra < .2:
                            continue
                        d = dv(b * sg * (1 if not tr_ else .55) + h * (.40 if not tr_ else 1) + UP * g().uniform(.0, .35))
                        G.la("la-caphe", p, d, (.185 if not tr_ else .125) * g().uniform(.86, 1.12), .086 if not tr_ else .052, .50, .10, 2, (.80 + .28 * v) * np.array([1, 1, 1]) if not tr_ else np.array([1.25, 1.25, .9]), phap=dv(p - tam) + UP * .9, xa=.55, cot=3)
                    if .15 < v < .95:
                        for m in range(3):
                            e = dv(b * (0 if m == 2 else (-1) ** m) * .9 + UP * (1.0 if m == 2 else -.10) + h * g().uniform(-.25, .25))
                            if hoa_:
                                G.hoa("caphe-chum", p + e * .012, e, g().uniform(.034, .046), .5, 1.05, xa=.4 if m == 2 else 0, phap=e + UP * .5)
                            else:
                                G.hoa("caphe-qua", p + e * .008 - UP * .004, e, g().uniform(.032, .042) * (1.1 - .3 * t), .75, 1.05, xa=.35 if m == 2 else .1, phap=e + UP * .3)
    G.do()


@mau_cay("ca-phe-chin", "nong-san", ao=.3, dam=.55, xa=1500)
def ca_phe_chin(k):
    ca_phe(k)


@mau_cay("ca-phe-hoa", "nong-san", ao=.3, dam=.55, xa=1500)
def ca_phe_hoa(k):
    ca_phe(k, True)



# ===== ĐỒI CHÈ =====
@mau_cay("doi-che", "nong-san", ao=.35, dam=.6, xa=1500)
def doi_che(k):
    """Gò chè bát úp 4 m: luống uốn tròn đồng tâm, có lối hái chia luống, đất đỏ lộ giữa các hàng."""
    G = Gom(k)
    cao = lambda r: .78 * (1 - (np.minimum(r, 2) / 2) ** 2) ** 1.15
    n = 40
    a = np.arange(n) * TAU / n
    rr = np.linspace(0, 2, 11)[1:]
    V = np.concatenate([[(0, cao(0), 0)]] + [np.stack([np.cos(a) * r, 0 * a + cao(r) + (g().normal(0, .006, n) if r < 1.9 else 0), np.sin(a) * r], 1) for r in rr])
    F = [[0, 1 + (j + 1) % n, 1 + j] for j in range(n)] + [[1 + i * n + j, 1 + i * n + (j + 1) % n, 1 + (i + 1) * n + (j + 1) % n, 1 + (i + 1) * n + j] for i in range(9) for j in range(n)]
    s = np.r_[0, np.repeat(rr, n)]
    with k.chat("dat"):
        k.them(V, F, tron(tron("#8a4a2c", "#a05a36", g().random(len(V))), "#7c8a44", np.clip((s - 1.72) / .25, 0, 1) * .85))
    # tiết diện luống: vai tròn, mặt tán bằng
    dang = np.array([(-1.0, .02), (-1.08, .45), (-.80, .88), (-.30, 1.0), (.30, 1.0), (.80, .88), (1.08, .45), (1.0, .02)])
    for lu, (R, W, H) in enumerate(((.0, .36, .30), (.62, .165, .30), (1.10, .165, .30), (1.58, .165, .29))):
        kho = R + W
        if R == 0:
            P = [(W * x, H * y) for x, y in dang[4:][::-1]]
            m, goc = 18, np.linspace(0, TAU, 19)
        else:
            m = int(14 + R * 16)
            ho = .11 / R + .02  # lối đi cắt ngang các luống, xoắn nhẹ theo sườn
            goc = np.linspace(ho, TAU - ho, m + 1) + .5 + lu * .22
            P = [(R + W * x, H * y) for x, y in dang]
        for noi, c1, c2 in (("gan", "#1e3414", "#33541f"), ("xa", "#38601f", "#7f9f3a")):
            V, C, N = [], [], []
            for i, b in enumerate(goc):
                e = 1 if R == 0 else min(1, .55 + min(i, m - i) * .3)  # hai đầu luống thấp dần
                vh = 1 + .05 * math.sin(b * 7 + lu) + (.05 * (-1) ** i if noi == "xa" else 0)
                d = huong(b)
                for (r, y), (x, yy) in zip(P, dang if R else dang[4:][::-1]):
                    r2 = R + (r - R) * (e ** .5 * (1 + .06 * math.sin(b * 11 + lu * 2))) * (.93 if noi == "gan" else 1.05)
                    V.append(d * r2 + UP * (cao(r2) + y * e * vh * (.92 if noi == "gan" else 1.06) - (.03 if yy < .1 else 0)))
                    C.append(tron(c1, c2, yy)); N.append(d * x * (1.2 - yy) + UP * (.15 + yy))
            q = len(P)
            F = [[i * q + j, i * q + j + 1, (i + 1) * q + j + 1, (i + 1) * q + j] for i in range(m) for j in range(q - 1)]
            V = np.array(V)
            if np.cross(V[F[1][1]] - V[F[1][0]], V[F[1][3]] - V[F[1][0]]) @ N[F[1][0]] < 0:
                F = [f[::-1] for f in F]
            with k.chat("la-xanh"), k.chi(noi):
                k.them(V, F, np.array(C), dv(np.array(N)))
                if R:
                    k.them(np.concatenate([V[:q], V[-q:]]), [list(range(q)), list(range(2 * q - 1, q - 1, -1))], c1, np.tile(UP, (2 * q, 1)))
        # tấm lá búp phủ quanh luống
        for x, y, nx in ((-1.0, .42, -1.2), (-.62, .93, -.35), (0, 1.02, 0), (.62, .93, .35), (1.0, .42, 1.2)):
            r = R + W * x
            if R == 0:
                if x < 0:
                    continue
                if x == 0:
                    G.hoa("che", (0, cao(0) + H * 1.02, 0), UP, .20, -.15, 1.1, xa=0, phap=UP)
                    continue
            dai = (TAU if R == 0 else goc[-1] - goc[0]) * r
            sl = max(5, int(dai / (.20 if y < .9 else .215)))
            for j in range(sl):
                b = goc[0] + (goc[-1] - goc[0]) * (j + .5 + g().uniform(-.2, .2)) / sl
                e = 1 if R == 0 else min(1, .62 + min(j, sl - 1 - j) * .22)
                d = huong(b)
                h = dv(d * nx + UP * (.9 if y > .9 else .55) + g().normal(0, .10, 3))
                r2 = R + (r - R) * e
                G.hoa("che", d * r2 + UP * (cao(r2) + H * y * e * (1 + .05 * math.sin(b * 7 + lu)) + g().uniform(-.01, .015)), h, g().uniform(.145, .18) * (1 if y > .9 else .92), -.18, (.70 if y < .9 else 1.05) * np.array([1, 1, .95]) * g().uniform(.94, 1.06), phap=h + UP * .4)
    G.do()


# ===== HOA GIẤY =====
@mau_cay("hoa-giay", "hoa-canh", ao=.4, dam=.55, xa=1500)
def hoa_giay(k):
    """Giàn gỗ 2,6 x 1,9 m, hoa giấy phủ kín mặt giàn rồi đổ xuống hai bên."""
    G = Gom(k)
    X, Z, H = 1.15, .80, 2.15
    with k.chat("go"):
        for x in (-X, X):
            for z in (-Z, Z):
                k.hop("#8a6844", x, H / 2, z, .10, H, .10, vat=.008)
                k.hop("#9a958a", x, .06, z, .17, .12, .17, vat=.01)
        for z in (-Z, Z):
            k.hop("#7d5c3a", 0, H + .05, z, X * 2 + .44, .11, .07, vat=.006)
        for x in np.linspace(-X, X, 6):
            k.hop("#8a6844", x, H + .13, 0, .055, .08, Z * 2 + .50, vat=.005)
    # hai gốc già bò quanh cột lên mặt giàn
    vo, vo2 = "#6f5d49", "#8c7860"
    for sx, sz, le in ((-1, 1, 0), (1, -1, 2)):
        c = np.array([sx * X, 0, sz * Z])
        P = [c + np.array([-sx * .16, -.03, -sz * .02])] + [c + huong(le + t * 5.2) * .085 + UP * H * t for t in (.18, .36, .54, .72, .9)] + [c + np.array([-sx * .3, H + .20, -sz * .2]), c + np.array([-sx * 1.0, H + .22, -sz * .5])]
        ong(k, vo, P, [.062, .045, .042, .038, .034, .030, .022, .012], 8, 22, vo2, song=goc_re(5, .8, .04), nut=.08)
        for i in range(4):
            a = g().uniform(0, 6.3)
            q = c + np.array([-sx * .4, H + .20, -sz * .3])
            ong(k, vo, [q, q + huong(a) * .45 + UP * .06, q + huong(a) * .9 + UP * .02], [.018, .012, .006], 5, 3, vo2, xa=False)

    def bui(p, h, r, sang=1.0, la_=.0):
        G.hoa("giay-cum", p, h, r, -.30, np.array([1, 1, 1.02]) * sang, xa=.55, phap=h + UP * .3)
        if g().random() < .55:
            G.hoa("che", np.asarray(p) - dv(h) * r * .45, h + g().normal(0, .3, 3), r * .95, -.2, np.array([.70, .72, .75]) * sang, phap=h + UP * .3)
    nx, nz = 11, 8
    for i in range(nx):  # mặt giàn: phồng ở giữa
        for j in range(nz):
            x, z = (i + .5 + g().uniform(-.3, .3)) / nx * 2 - 1, (j + .5 + g().uniform(-.3, .3)) / nz * 2 - 1
            y = H + .20 + .20 * (1 - x * x) * (1 - z * z) + .07 * math.sin(x * 7) * math.sin(z * 5 + 1) + g().uniform(-.03, .05)
            bui((x * (X + .22), y, z * (Z + .24)), UP + np.array([x * .8, 0, z * .8]) + g().normal(0, .25, 3), g().uniform(.17, .23))
    # dây hoa rủ quanh mép, dài ngắn từng cụm
    vien = [(x, sg) for sg in (-1, 1) for x in np.linspace(-1, 1, 13)]
    for x, sg in vien:
        dai = max(.05, .22 + .34 * abs(x) ** 2 + .22 * math.sin(x * 5 + sg * 2)) * (1.15 if sg > 0 else .9)
        p0, ra = np.array([x * (X + .26), H + .14, sg * (Z + .26)]), np.array([x * .25, 0, sg])
        for t in range(1 + int(dai / .16)):
            bui(p0 + ra * (.07 - .02 * t) + UP * (-.17 * t) + g().normal(0, .03, 3), ra + UP * (.5 - .12 * t) + g().normal(0, .2, 3), g().uniform(.13, .19) * (1 - .07 * t), .97 - .04 * t)
    for z in np.linspace(-1, 1, 9):
        for sg in (-1, 1):
            p0, ra = np.array([sg * (X + .30), H + .14, z * (Z + .15)]), np.array([sg, 0, z * .3])
            for t in range(1 + int(max(0, .22 + .20 * math.sin(z * 4 + sg)) / .16)):
                bui(p0 + ra * .05 + UP * (-.17 * t) + g().normal(0, .03, 3), ra + UP * (.5 - .12 * t), g().uniform(.13, .19), .97 - .04 * t)
    for i in range(16):  # ngọn vươn, bông lẻ
        a = g().uniform(0, TAU)
        p = np.array([math.cos(a) * (X + .30), H + g().uniform(.05, .30), math.sin(a) * (Z + .30)])
        h = dv(huong(a, .5) + g().normal(0, .3, 3))
        L = g().uniform(.25, .45)
        Q = ong(k, "#7c8a4a", [p, p + h * L * .6, p + h * L - UP * L * .25], [.006, .004, .002], 3, 3, "#8f9a58", chat="vo-cay", xa=False)
        for m in range(5):
            q = Q[-1 - m % 3] + g().normal(0, .025, 3)
            G.hoa("giay", q, h + g().normal(0, .6, 3), g().uniform(.030, .040), .35, 1.05, phap=h)
            G.la("la-che", q, dv(huong(g().uniform(0, 6.3), .2)), .07, .055, .2, dot=1)
    for i in range(26):  # hoa rụng dưới gốc
        G.hoa("giay", (g().uniform(-1.3, 1.3), .006, g().uniform(-1.05, 1.05)), UP, .028, .2, .95)
    G.do()


# ===== HỒ TIÊU =====
@mau_cay("ho-tieu", "nong-san", ao=.3, dam=.6, xa=1300)
def ho_tieu(k):
    """Nọc tiêu: trụ gỗ cao 2,9 m, dây tiêu ôm kín thành cột lá, gié tiêu xanh lẫn chín buông quanh."""
    G = Gom(k)
    H = 2.75
    ong(k, "#7a6852", [(0, -.03, 0), (.02, 1.4, 0), (0, H + .20, .01)], [.085, .075, .062], 8, 8, "#8f7d66", nut=.05)
    rad = lambda y: (.30 + .08 * math.sin(min(1, y / H * 1.25) * math.pi)) * min(1, .55 + y * 1.2) * (1 - .40 * max(0, y / H - .82) / .18)
    for i in range(6):  # dây leo bám trụ
        a0 = i * TAU / 6
        ong(k, "#5d5a38", [huong(a0) * .20 - UP * .02, huong(a0 + .3) * .10 + UP * .25, huong(a0 + .8) * .095 + UP * .9, huong(a0 + .4) * .09 + UP * 1.7], [.013, .011, .009, .006], 5, 8, "#6f7a3c", xa=False)
    n = 12
    a = np.arange(n) * TAU / n
    ys = np.linspace(.30, H - .05, 9)
    for noi, he, c1, c2 in (("gan", .60, "#16260f", "#20361a"), ("xa", .95, "#2f5426", "#4d8038")):
        V = np.concatenate([np.stack([np.cos(a), 0 * a, np.sin(a)], 1) * (rad(y) * he * (1 + (.18 if noi == "xa" else .08) * (-1) ** (np.arange(n) + i)))[:, None] * (.35 if i in (0, 8) else 1) + UP * y for i, y in enumerate(ys)])
        F = [[i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n] for i in range(8) for j in range(n)]
        with k.chat("la-xanh"), k.chi(noi):
            k.them(V, F, tron(c1, c2, g().random(len(V))), np.tile(np.stack([np.cos(a), 0 * a + .3, np.sin(a)], 1), (9, 1)))
    m = 560
    for i in range(m):
        y = .16 + (H - .10) * ((i + .5) / m) ** .94
        b = i * 2.39996 + g().uniform(-.3, .3)
        bump = 1 + .14 * math.sin(b * 2 + y * 5) + g().uniform(-.16, .12)
        d = huong(b)
        p = d * rad(y) * bump * .80 + UP * (y + .04)
        h = dv(d + huong(b + math.pi / 2) * g().uniform(-.7, .7) + UP * g().uniform(-.55, .15))
        non = y > H - .25 and g().random() < .5
        G.la("la-tieu", p, h, .165 * g().uniform(.78, 1.12), .155 * g().uniform(.85, 1.05), .40, .14, 2, (np.array([1.35, 1.35, .9]) if non else .80 + .28 * g().random()), phap=d + UP * .5, xa=.22, cot=3)
    for i in range(170):
        y = .28 + (H - .55) * (i + .5) / 170
        b = i * 2.39996 * 1.7 + g().uniform(-.4, .4)
        d = huong(b)
        s = g().uniform(.125, .155)
        p = d * rad(y) * g().uniform(1.0, 1.14) + UP * y
        bb = np.cross(UP, d)
        G.the("tieu-qua", p - UP * s, bb, dv(UP - d * .12), s, s, 1.12, dv(d + UP * .4), .95)
        if i % 9 == 0:
            G.xa([p - UP * s * .8, p + bb * .035, p, p - bb * .035], [[0, 1, 2, 3]], "#8f9a40", d)
    G.do()


# ===== LỤC BÌNH =====
@mau_cay("luc-binh", "hoa-canh", ao=.25, dam=.6, xa=1400)
def luc_binh(k):
    G = Gom(k)
    mat_nuoc(k, 1.12, "#2a4238", c2="#3c5644", n=44)
    cay_ = [(.0, .05, 1.1), (.42, .10, 1.0), (-.40, .20, 1.05), (.12, .46, .95), (-.18, -.36, 1.05), (.30, -.36, .95), (-.62, -.14, .9), (.72, -.22, .85), (.60, .48, .85), (-.34, .62, .85), (-.52, -.55, .8), (.06, -.74, .8), (-.80, .28, .7), (.86, .16, .7), (.30, .82, .65)]
    for x, z, s in cay_:
        o = np.array([x, .0, z])
        n = 8 if s > .8 else 6
        for i in range(n):
            t = i / (n - 1)  # lá ngoài thấp ngả ra, lá trong đứng
            a = i * 2.39996 + x * 5
            d, L = huong(a), s * (.13 + .13 * t) * g().uniform(.9, 1.1)
            nga = .85 - .50 * t
            p1 = o + d * L * nga + UP * (L * (1.15 - .35 * (1 - t)) + .01)
            c = ("#5f9a3c", "#6fa844", "#579038")[i % 3]
            ong(k, "#8fb556", [o + d * .012 + UP * .0, o + d * L * nga * .30 + UP * L * .30, o + d * L * nga * .66 + UP * L * .70, p1], [.007 * s, .020 * s, .016 * s, .006 * s], 6, 5, "#7fae4c", chat="la-xanh", xa=False)
            la(k, p1 - d * .008, dv(d * (.75 - .2 * t) + UP * (.55 + .35 * t)), .135 * s * g().uniform(.9, 1.12), .150 * s, c, "#86bd50", .22, 4, .02, .22, "tim", phap=UP + d * .35)
    for x, z, y, s in ((.06, .02, .47, 1.1), (.38, .16, .42, 1), (-.36, .14, .44, 1.05), (-.14, -.30, .45, 1), (.16, .52, .38, .92), (-.58, -.20, .37, .9), (.64, .40, .35, .85), (.30, -.42, .39, .95)):
        o, top = np.array([x, 0, z]), np.array([x * 1.04, y, z * 1.04])
        ong(k, "#7ea64c", [o, (o + top) / 2 + g().normal(0, .008, 3), top], [.008, .007, .004], 5, 3, "#8f9f70", chat="la-xanh")
        for i in range(17):
            t = i / 16
            a = i * 2.39996
            q = top - UP * (.155 * s * (1 - t)) + UP * .012
            h = huong(a, .10 + 1.1 * max(0, t - .72) / .28)
            G.dung_hoa("luc-binh", q + h * .028 * s * (1 - .35 * t), h, .034 * s * (1.05 - .30 * t), np.array([1, .98, 1.02]) * g().uniform(.94, 1.06), xa=.5)
    for x, z in ((.52, -.58), (-.9, -.02), (-.1, .95), (.92, -.42)):
        G.hoa("bui-nuoc", (x, .018, z), UP, .11, 0, .85)
    G.do()


# ===== DÃ QUỲ =====
@mau_cay("hoa-da-quy", "hoa-canh", ao=.35, dam=.55, xa=1500)
def hoa_da_quy(k):
    """Bụi dã quỳ cao 1,9 m: nhiều thân toả từ gốc, lá xẻ thuỳ, hoa vàng to đầu cành."""
    G = Gom(k)
    tam = np.array([0, .75, 0])
    n = 24
    for i in range(n):
        t = math.sqrt((i + .5) / n)
        a = i * 2.39996
        d = huong(a)
        H = (1.80 - .85 * t ** 2.2) * g().uniform(.92, 1.08)
        o = d * .20 * t
        top = d * (.85 * t) * g().uniform(.9, 1.1) + UP * H
        P = ong(k, "#7a7a44", [o - UP * .02, o + (top - o) * .5 + UP * .14 * t, top], [.013, .010, .005], 5, 5, "#7f9a4a", xa=i % 2 == 0)
        at = lambda v: np.array([np.interp(v * (len(P) - 1), np.arange(len(P)), P[:, j]) for j in range(3)])
        sl = 13 if t > .5 else 9
        for j in range(sl):
            v = (.20 if t > .55 else .48) + (.97 - (.20 if t > .55 else .48)) * j / (sl - 1)
            b = j * 2.39996 + i
            h = dv(huong(b, .25) + d * .45 * t)
            L = (.235 - .09 * v) * g().uniform(.85, 1.15)
            p = at(v)
            G.la("la-daquy", p + h * .015, h, L, L * .92, .42, .12, 2, .72 + .38 * v, phap=dv(p - tam) + UP * .8, xa=.55, gon=.02)
        for m in range(4 if t > .4 else 3):  # cành hoa
            v = 1 if m == 0 else .80 + .05 * m
            p = at(v)
            h = dv(huong(a + (m - 1.5) * 1.5, .9) + d * .35) if m else dv(UP + d * .7 * t)
            e = p + h * (.05 if m == 0 else g().uniform(.12, .22))
            ong(k, "#7f9a4a", [p, e], [.004, .003], 3, 1, chat="vo-cay", xa=False)
            mat_ = dv(h * .5 + UP * .55 + dv(e - tam) * .8 + g().normal(0, .15, 3))
            if m == 3 and g().random() < .5:  # nụ
                bup(k, [(e, h)], .016, ("#8a9a3c", "#d8a92c"), 1, 1.2)
                continue
            r = g().uniform(.058, .074)
            G.hoa("da-quy", e, mat_, r, .16, 1.05, xa=.95, phap=mat_ + UP * .2)
            G.hoa("la-che", e - mat_ * .012, -mat_, r * .30, .6, .8)
    G.do()


# ===== SÚNG =====
def la_sung(G, x, z, R, a0, c=1.0, y=.02, n=22):
    """Lá súng nổi: tròn, khía răng, xẻ một khe tới cuống, mép hơi vênh."""
    a = np.linspace(.13, TAU - .13, n + 1) + a0
    V, N, U = [], [], []
    for q in (0, .55, 1.0):
        s = 1 + (.022 * (-1) ** np.arange(n + 1) if q == 1 else 0)
        d = np.stack([np.cos(a), 0 * a, np.sin(a)], 1)
        V.append(np.array([x, y, z]) + d * (R * q * s * np.ones(n + 1))[:, None] + UP * (R * (.035 * (1 + np.sin(a * 3 + a0 * 7)) * (q == 1)))[:, None] if q == 1 else np.array([x, y, z]) + d * R * q)
        N.append(UP - d * .06 * q); U.append(np.stack([np.cos(a), np.sin(a)], 1) * q * .465 + .5)
    V, N, U = np.array(V), dv(np.array(N)), np.array(U)
    G.luoi("la-sen", V[:, ::-1], U[:, ::-1], np.asarray(c, float), N[:, ::-1])
    i = np.r_[0:n + 1:3, n]
    G.xa(np.vstack([V[0, :1], V[2, i]]), [[0, 2 + j, 1 + j] for j in range(len(i) - 1)], mau("#5c8a48") * c, UP)


@mau_cay("hoa-sung", "hoa-canh", ao=.25, dam=.6, xa=1300)
def hoa_sung(k):
    G = Gom(k)
    mat_nuoc(k, 1.12, "#1e3a3a", c2="#345248", n=44)
    la_ = [(.02, .30, .24), (.46, .06, .25), (-.44, .10, .26), (.30, .56, .19), (-.22, .70, .22), (.72, .42, .18), (-.02, -.28, .22), (.42, -.48, .23), (-.46, -.40, .23), (.84, -.16, .17), (-.84, -.06, .15), (-.70, .48, .19), (-.10, -.76, .20), (.14, .93, .12), (-.76, -.62, .12), (.72, -.68, .13)]
    for i, (x, z, r) in enumerate(la_):
        c = tron("#ffffff", "#c98f6a", .75 * g().random() ** 2.5) * (.74, .86, .72)
        la_sung(G, x, z, r, i * 2.1, c, .017 + .0035 * (i % 4))
    for x, z, y, L, no, tr in ((.22, .20, .24, .135, 1, (.08, 1, .15)), (-.20, .38, .19, .125, 1, (-.15, 1, .2)), (.18, -.52, .26, .13, 1, (.12, 1, -.1)), (-.62, -.12, .21, .12, 1, (-.2, 1, .1)), (.62, -.24, .15, .115, .5, (.12, 1, .05)), (-.26, -.12, .20, .105, 0, (-.05, 1, .05)), (.50, .36, .13, .095, 0, (.15, 1, .1))):
        p, h = np.array([x, y, z]), dv(tr)
        ong(k, "#7a5a3c", [(x * .92, -.01, z * .92), (x * .96, y * .5, z * .96), p], [.008, .007, .007], 5, 3, "#8f8a4a", chat="son")
        lop = [(8, 1.30, .98, .30, -.02), (8, 1.05, 1.0, .29, .04), (8, .78, .94, .27, .08), (6, .50, .80, .24, .10)] if no == 1 else [(7, .72, 1.0, .32, .16), (6, .45, .98, .30, .2)] if no else [(5, .26, 1.0, .40, .26)]
        for i, (n, th, dai, rong, ngon) in enumerate(lop):
            for j in range(n):
                a = (j + .5 * (i % 2) + g().uniform(-.06, .06)) * TAU / n + i * .1
                q, ra = canh_sen(G, p, a, th + g().uniform(-.06, .06), L * dai, L * rong, .20, ngon, 3, 3, np.array([1.0, .96, 1.04]) if i or no < 1 else np.array([.92, .95, .98]), h, "canh-sung")
                if j % 2 == 0:
                    m, e = (q[1] + q[3]) / 2, (q[1] - q[3]) * .9
                    G.xa([q[0], m + e, q[2], m - e], [[0, 1, 2], [0, 2, 3]], tron("#ead9ee", "#b060c8", [.1, .5, 1, .5]), ra * .5 + UP)
        if no:  # nhị vàng dựng chụm
            M, V, F, C = _xoay_toi(h), [], [], []
            for i in range(44 if no == 1 else 16):
                a, r1 = i * 2.39996, L * .20 * math.sqrt((i + .5) / 44)
                d = M @ huong(a)
                b = np.cross(h, d) * L * .020
                q0, q1 = p + d * r1 * .7 + h * L * .02, p + d * r1 * 1.55 + h * L * (.42 - .10 * i / 44)
                F.append([len(V) + 2, len(V) + 1, len(V)]); V += [q0 - b, q0 + b, q1]
                C += [mau("#e0951e"), mau("#e0951e"), mau("#fbd84a")]
            with k.chat("la-xanh"), k.chi("gan"):
                k.them(V, F, np.array(C), np.tile(h, (len(V), 1)))
            with k.chat("la-xanh"), k.chi("xa"):
                k.them([p + h * L * .3 + M @ v * L * .16 for v in ((1, 0, 0), (0, 0, 1), (-1, 0, 0), (0, 0, -1))], [[3, 2, 1, 0]], "#f0b830", np.tile(h, (4, 1)))
    for x, z in ((.80, .78 * .3), (-.42, -.78), (-.95, .20), (.45, .84)):
        G.hoa("bui-nuoc", (x, .016, z), UP, .10, 0, .8)
    G.do()


# ===== DỨA =====
def la_dua(k, goc, h, L, W, ru, c, c2, gai=0, dot=4):
    """Lá dứa: dải dài lòng máng, mép có gai nhỏ, mút nhọn."""
    h = dv(h)
    ng = dv(np.cross(h, UP)) if abs(h[1]) < .98 else np.array([1.0, 0, 0])
    t = np.linspace(0, 1, dot + 1)
    G = goc + h * L * t[:, None] - UP * (ru * L * t ** 2.2)[:, None]
    up = np.cross(ng, dv(np.gradient(G, axis=0)))
    w = W / 2 * np.minimum(1, .85 + t) * (1 - t ** 3.0) + .0008
    V = np.stack([G - ng * w[:, None] + up * w[:, None] * .75, G, G + ng * w[:, None] + up * w[:, None] * .75], 1)
    N = np.stack([up + ng * .55, up, up - ng * .55], 1) + UP * .25
    C = np.stack([tron(c, c2, t * .8 + .1) * q for q in (1.10, .86, 1.10)], 1) * g().uniform(.88, 1.12)
    F = [[3 * i + m, 3 * i + m + 1, 3 * i + m + 4, 3 * i + m + 3] for i in range(dot) for m in (0, 1)]
    V, N, C = V.reshape(-1, 3), dv(N.reshape(-1, 3)), C.reshape(-1, 3)
    i2 = [0, 2, 3 * (dot // 2), 3 * (dot // 2) + 2, 3 * dot + 1]
    with k.chat("la-xanh"):
        k.them(V, F, C, N, nhe=(V[i2], [[0, 1, 3, 2], [2, 3, 4]], i2))
        if gai:
            tt = np.repeat(np.linspace(.08, .9, gai), 2)
            P = np.stack([np.interp(tt, t, G[:, j]) for j in range(3)], 1)
            u, ww, sg = np.stack([np.interp(tt, t, up[:, j]) for j in range(3)], 1), np.interp(tt, t, w)[:, None], np.tile([-1, 1], gai)[:, None]
            e = P + ng * sg * ww + u * ww * .75
            f = dv(np.stack([np.interp(tt, t, np.gradient(G[:, j])) for j in range(3)], 1))
            with k.chi("gan"):
                k.them(np.stack([e - f * .006, e + f * .004, e + ng * sg * .008 + f * .010 + u * .003], 1).reshape(-1, 3), np.arange(6 * gai).reshape(-1, 3), "#a8764a", np.repeat(u, 3, 0))


@mau_cay("dua-thom", "nong-san", ao=.25, dam=.6, xa=900)
def dua_thom(k):
    """Khóm dứa: lá mũi mác toả đều, quả chín vàng mắt nổi trên cuống giữa khóm, chồi ngọn."""
    n = 40
    for i in range(n):
        t = i / (n - 1)
        a = i * 2.39996 + g().uniform(-.12, .12)
        h = huong(a, .22 + 1.0 * t)
        la_dua(k, huong(a) * .045 * (1 - .4 * t) + UP * (.03 + .13 * t), h, (.62 + .10 * math.sin(math.pi * t) - .26 * t ** 2) * g().uniform(.9, 1.08), .050 - .012 * t, .52 - .26 * t, "#4f7a48", "#8fa35c" if i % 5 else "#b07a52", 9, 5)
    ong(k, "#6f8a4a", [(0, 0, 0), (.003, .2, 0), (0, .40, 0)], [.035, .024, .022], 7, 3, "#8a9a55", chat="la-xanh")
    y0, H, R = .385, .215, .074
    dang = lambda t: R * np.clip(np.sin(np.pi * np.clip(.13 + .76 * t, 0, 1)), 0, 1) ** .55
    v = np.linspace(0, 1, 9)
    tien_tron(k, "son", [(.012, y0 - .002, "#a86a20")] + [(dang(t) * .93, y0 + H * t, tron("#c8741c", "#b98a26", t)) for t in v] + [(.02, y0 + H + .004, "#7f8a3a")], 16)
    V, F, C, N = [], [], [], []
    tang, vong = 11, 11
    for i in range(tang):  # mắt dứa: múi thoi lồi, giữa có vảy nhọn hất lên
        for j in range(vong):
            t = (i + .5) / tang + (j / vong) * (1 / tang) * .0
            a = (j + .5 * (i % 2)) * TAU / vong + i * .05
            rr = dang(t)
            d, ng = huong(a), huong(a + math.pi / 2)
            o = d * rr * .94 + UP * (y0 + H * t)
            w, hh = rr * math.pi / vong * 1.02, H / tang * 1.0
            db = len(V)
            tam = o + d * R * .13
            V += [o - ng * w, o - UP * hh, o + ng * w, o + UP * hh, tam, tam + UP * .016 + d * .004, tam - ng * .006, tam + ng * .006]
            F += [[db + 4, db + 1, db], [db + 4, db + 2, db + 1], [db + 4, db + 3, db + 2], [db + 4, db, db + 3], [db + 6, db + 5, db + 7]]
            c = tron("#eba526", "#b9a437", np.clip(t * 1.25 - .35 + g().uniform(-.1, .1), 0, 1))
            C += [c * .62] * 4 + [c * 1.12] + [mau("#8a5a2c")] * 3
            N += [d - ng * .6, d - UP * .6, d + ng * .6, d + UP * .6, d, d, d, d]
    F = [f[::-1] if np.cross(np.subtract(V[f[1]], V[f[0]]), np.subtract(V[f[2]], V[f[0]])) @ np.array(N[f[0]]) < 0 else f for f in F]
    with k.chat("son"), k.chi("gan"):
        k.them(np.array(V), F, np.array(C), dv(np.array(N)))
    for i in range(34):  # chồi ngọn
        t = i / 33
        a = i * 2.39996
        la_dua(k, huong(a) * .016 * (1 - .5 * t) + UP * (y0 + H - .004 + .035 * t), huong(a, .30 + 1.15 * t), .10 + .055 * math.sin(math.pi * min(1, t * 1.1)), .019, .30 - .4 * t, "#4a7a3e", "#8fae58", 0, 3)
    for a, s in ((1.1, .5), (3.9, .42)):  # chồi con nách lá
        o = huong(a) * .10 + UP * .02
        for i in range(9):
            la_dua(k, o, huong(a + (i - 4) * .55, .5 + .09 * i), s * g().uniform(.6, .85), .028, .30, "#5a8a48", "#9fb868", 0, 3)


# ===== RAU, BÍ =====
def luong(k, X, Z, H, c="#5f4530"):
    """Luống đất vun cao, vai tròn."""
    n, m = 22, 14
    x, z = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, m))
    y = H * np.clip((1 - np.abs(x) ** 9) * (1 - np.abs(z) ** 5), 0, 1) ** .8 * (1 + g().normal(0, .06, x.shape)) + .01 * np.sin(x * 23) * (np.abs(z) < .8) * (np.abs(x) < .95)
    V = np.stack([x * X * (1 + .015 * np.sin(z * 9)), np.maximum(y, 0), z * Z * (1 + .03 * np.sin(x * 11))], -1).reshape(-1, 3)
    F = [[i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1] for i in range(m - 1) for j in range(n - 1)]
    with k.chat("dat"):
        k.them(V, F, tron(c, mau(c) * .68, g().random(len(V))))


@mau_cay("cai-xanh", "nong-san", ao=.2, dam=.6, xa=1000)
def cai_xanh(k):
    """Luống cải bẹ xanh 1,5 x 0,95 m, hai hàng tám cây so le."""
    G = Gom(k)
    luong(k, .78, .48, .10)
    for i in range(8):
        x, z = -.57 + .38 * (i // 2) + (.07 if i % 2 else -.07), (.20 if i % 2 else -.20)
        o, s = np.array([x + g().uniform(-.02, .02), .095, z]), g().uniform(.88, 1.10)
        n = 9
        for j in range(n):
            t = j / (n - 1)
            a = j * 2.39996 + i * 1.3
            d = huong(a)
            L = s * (.32 - .11 * t) * g().uniform(.92, 1.08)
            G.la("la-cai", o + d * .012 * (1 - t) - UP * .008, huong(a, .62 + .75 * t), L, L * .78, .42 - .20 * t, .20, 4, (.82 + .10 * (1 - t) if t < .75 else 1.05) * np.array([1, 1, .96]), phap=UP + d * .3, xa=.9, gon=.030, cot=5)
    G.do()


def qua_bi(k, p, R, H, c, a0=0, mui_=10, nghieng=(0, 1, 0)):
    """Bí đỏ dẹt có khía, cuống khía cong."""
    M = _xoay_toi(np.array(nghieng, float))
    canh, m = mui_ * 4, 9
    a = np.arange(canh) * TAU / canh
    kh = np.abs(np.cos(a * mui_ / 2 + a0)) ** .5  # khía sâu giữa hai múi
    V, C = [], []
    for i in range(m + 1):
        f = math.pi * i / m
        r, y = R * math.sin(f) ** .82, H * .5 * (1 - math.cos(f))
        lom = .10 * H * math.exp(-((r / R) / .30) ** 2)
        y = y + lom if i < m / 2 else y - lom * 1.6
        q = 1 - .13 * (1 - kh) * math.sin(f) ** .5
        V.append((M @ np.stack([np.cos(a) * r * q, 0 * a + y, np.sin(a) * r * q]).astype(float)).T + p)
        t = i / m
        cc = tron(mau(c) * .50, mau(c), np.clip(kh * 1.25 - .15, 0, 1)) * (.80 + .30 * t)
        C.append(cc + (mau("#7d8a4a") - cc) * (.38 * max(0, t - .72) / .28) + g().normal(0, .015, (canh, 1)))
    V, C = np.concatenate(V), np.clip(np.concatenate(C), 0, 1)
    F = [[i * canh + j, (i + 1) * canh + j, (i + 1) * canh + (j + 1) % canh, i * canh + (j + 1) % canh] for i in range(m) for j in range(canh)]
    b = [i * canh + j for i in (0, 2, 4, 6, 8, 9) for j in range(0, canh, 4)]
    q = canh // 4
    F2 = [[i * q + j, (i + 1) * q + j, (i + 1) * q + (j + 1) % q, i * q + (j + 1) % q] for i in range(5) for j in range(q)]
    with k.chat("son"):
        k.them(V, F, C, nhe=(V[b], F2, b))
    e = lambda x, y, z: M @ np.array([x, y, z]) + p
    ong(k, "#8a9450", [e(0, H * .80, 0), e(.004, H * 1.0, 0), e(.02, H * 1.16, .012), e(.055, H * 1.24, .02)], [.026, .017, .014, .013], 10, 5, "#a8a868", chat="la-xanh", song=lambda x, t: 1 + .16 * np.cos(x * 5))


@mau_cay("bi-do", "nong-san", ao=.25, dam=.6, xa=1200)
def bi_do(k):
    """Dây bí đỏ bò 2,4 m: lá to năm góc trên cuống, hoa loa vàng, ba quả nằm dưới lá."""
    G = Gom(k)
    qua_ = [(np.array([.12, .0, .30]), .185, .225, "#d9772a", 0, (.05, 1, .10)), (np.array([-.68, 0, .22]), .155, .195, "#cf6a24", 1, (-.12, 1, .06)), (np.array([.78, 0, -.12]), .125, .165, "#b98a34", 2, (.05, 1, .05))]
    for p, R, H, c, a0, h in qua_:
        qua_bi(k, p, R, H, c, a0, 10, dv(h))
    day_ = [cong([(-.05, .02, -.12), (-.40, .03, -.02), (-.72, .025, -.12), (-1.02, .03, .10), (-1.22, .06, .02)], 26), cong([(-.05, .02, -.12), (.30, .03, -.02), (.62, .025, .12), (.92, .03, .10), (1.20, .07, .28)], 26),
            cong([(-.05, .02, -.12), (.10, .03, -.40), (.42, .025, -.50), (.72, .03, -.46), (.98, .06, -.60)], 24), cong([(-.05, .02, -.12), (-.22, .03, -.44), (-.52, .025, -.52), (-.82, .05, -.60)], 20)]
    che = [(p, R) for p, R, *_ in qua_]
    for q, P in enumerate(day_):
        ong(k, "#6f8f3e", P, [.013, .010, .007, .004], 5, 14, "#8fae52", chat="la-xanh")
        so = 11 if q < 2 else 9
        for i in range(so):
            t = (i + .6) / so
            p = np.array([np.interp(t * (len(P) - 1), np.arange(len(P)), P[:, j]) for j in range(3)])
            tt = dv(np.array([np.interp(min(1, t + .04) * (len(P) - 1), np.arange(len(P)), P[:, j]) for j in range(3)]) - p)
            ben = np.cross(tt, UP) * (-1) ** i
            R = (.155 - .075 * max(0, t - .55) / .45) * g().uniform(.88, 1.12)
            cao = g().uniform(.17, .30) * (1.05 - .6 * max(0, t - .5))
            e = p + ben * g().uniform(.05, .15) + UP * cao
            for c, rq in che:  # lá né quả để quả lộ ra phía trước
                d = (e - c) * (1, 0, 1)
                kc = np.linalg.norm(d)
                if kc < rq + .10 and e[2] > c[2] - .10:
                    e = e + np.array([dv(d)[0] * (rq + .10 - kc), .04, -.16])
            h = dv(UP + ben * .25 + np.array([0, 0, .30]) + g().normal(0, .16, 3))
            ong(k, "#8aa852", [p, (p + e) / 2 + ben * .02, e], [.0065, .005, .0045], 5, 3, "#9fbc62", chat="la-xanh", xa=False)
            G.tam_la("la-bi", e, h, dv(ben * .7 + tt * .8), R, .30, .05, (.86 + .25 * g().random()) * (np.array([1, 1, 1]) if t < .85 else np.array([1.2, 1.2, .9])), 4, .42, xa=1.0, phap=h + UP * .4)
        for v in (.97, .70):  # tua cuốn
            p = P[int(v * (len(P) - 1))]
            u = np.linspace(0, 1, 13)
            s = huong(q * 1.7 + v * 9)
            b = np.cross(UP, s)
            ong(k, "#a8c468", [p + s * (.10 * x) + UP * (.05 * x + .018 * x * math.sin(x * 19)) + b * .018 * x * math.cos(x * 19) for x in u], [.0022, .0012], 3, 12, chat="la-xanh", xa=False)
    for q, v, cao in ((0, .52, .20), (1, .62, .22), (1, .30, .26), (2, .55, .22), (3, .62, .19)):  # hoa bí: loa năm cánh
        P = day_[q]
        p = P[int(v * (len(P) - 1))]
        d = dv(np.array([p[0] * .3, 0, .6]))
        o, h = p + UP * cao + d * .10, dv(d * .55 + UP)
        ong(k, "#8aa852", [p, p + UP * cao * .6 + d * .03, o], [.005, .0045, .006], 5, 3, "#9fbc62", chat="la-xanh", xa=False)
        M, n = _xoay_toi(h), 20
        a = np.arange(n) * TAU / n
        mui_ = np.cos(a * 5)
        V, C, N = [], [], []
        for i, (y, r) in enumerate(((0, .012), (.030, .024), (.062, .046), (.080, .082))):
            rr = r * (1 + (.26 * mui_ if i == 3 else .06 * mui_ if i == 2 else 0))
            V.append((M @ np.stack([np.cos(a) * rr, 0 * a + y - (.012 * mui_ if i == 3 else 0), np.sin(a) * rr])).T + o)
            C.append(np.tile(mau(("#a8b04a", "#eda61c", "#f5b01e", "#fbc22c")[i]), (n, 1)) * (1 + .06 * mui_)[:, None])
            N.append(np.tile(h, (n, 1)) - (M @ np.stack([np.cos(a), 0 * a, np.sin(a)])).T * .4)
        F = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j][::-1] for i in range(3) for j in range(n)]
        i2 = [i * n + j for i in (0, 3) for j in range(0, n, 2)]
        V = np.concatenate(V)
        with k.chat("la-xanh"):
            k.them(V, F, np.clip(np.concatenate(C), 0, 1), dv(np.concatenate(N)), nhe=(V[i2], [[j, 10 + j, 10 + (j + 1) % 10, (j + 1) % 10] for j in range(10)], i2))
            ong(k, "#e8951a", [o + h * .012, o + h * .058], [.007, .006], 5, 1, "#f5c23a", chat="la-xanh", xa=False)
    G.do()



def dung():
    don_canh()
    mac_dinh(nau="vo-cay", be="tranh", vang="tranh", xam="da", xanh_la="la-xanh")
    chi = os.environ.get("CHI", "").split()
    for ten, kieu, f, kw in MAU:
        if chi and ten not in chi:
            continue
        khai(BO, ten, f"cay-coi/{kieu}")
        k = bat_dau(ten)
        k.bam_bui = 0
        f(k)
        k.xong(**({"tia": 16, "goc_nhon": 60} | kw))
    xuat(BO)


if __name__ == "__main__":
    dung()
