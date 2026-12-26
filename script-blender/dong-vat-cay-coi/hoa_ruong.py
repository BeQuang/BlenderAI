"""Hoa, ruộng lúa, cây công nghiệp, rau: sen, mai, đào, lúa, cà phê, chè, hoa giấy, tiêu, lục bình, dã quỳ, súng, thanh long, dứa, cải, bí.

Hoa lá vẽ trong bảng chat-lieu/la-4-mau.png (bang_la_4.py). Một mẫu là một hàm có @mau_cay; chạy cả file là dựng hết.
Thử một mẫu: CHI="dam-sen" KHONG_BLEND=1 python hoa_ruong.py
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
        self.V.append(V); self.C.append(C); self.N.append(N)
        self.U.append(np.asarray(U) * (w, h) + (u, v))
        self.n += len(V)

    def mat(self, ten, V, F, U, C, N):
        self.F += [[i + self.n for i in f] for f in F]
        V = np.asarray(V, float)
        self._ghi(ten, V, U, np.broadcast_to(np.asarray(C, float), V.shape), np.broadcast_to(np.asarray(N, float), V.shape))

    def xa(self, V, F, c, N):
        V = np.asarray(V, float)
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
            self.xa([G[0], G[j] + ng * rong * .42, G[-1], G[j] - ng * rong * .42], [[0, 1, 2, 3]], mau(B4.TB[ten]) * C, N[j, cot // 2])
        return G

    def hoa(self, ten, tam, huong, r, khum=.25, c=1.0, xoay_=None, xa=0.0, phap=None, tron_=.45):
        """Bông nhỏ là một tấm lõm lòng chén: bốn tam giác. r: nửa bề rộng."""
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
        self.mat(ten, V, [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 1]], np.vstack([[(.5, .5)], G / 2 + .5]), c, N)
        if xa and g().random() < xa:
            self.xa(tam + np.array([u, v, -u, -v]) * r * .92, [[0, 1, 2, 3]], mau(B4.TB[ten]) * c, h if phap is None else phap)

    def the(self, ten, goc, b, t, rong, cao, c=1.0, N=UP, c_duoi=.6):
        """Tấm phẳng dựng từ gốc: b hướng ngang, t hướng lên."""
        V = np.array([goc - b * rong / 2, goc + b * rong / 2, goc + b * rong / 2 + t * cao, goc - b * rong / 2 + t * cao])
        self.mat(ten, V, [[0, 1, 2, 3]], [(0, 0), (1, 0), (1, 1), (0, 1)], np.array([[c_duoi], [c_duoi], [1], [1]]) * c, N)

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
def canh_sen(G, tam, a, nang, L, W, khum=.32, ngon=.25, dot=5, cot=5, c=1.0, truc=UP):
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
    G.luoi("canh-sen", V, U, m, dv(dv(N) + UP * .45))
    trong = V - ra[:, None] * L * .006
    G.luoi("canh-sen", trong[:, ::-1], U[:, ::-1], m, dv(truc * 1.0 - dv(N)[:, ::-1] * .55 + UP * .2))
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
        F += [[o, o + 1, o + 2, o + 3], [o + 4, o + 5, o + 6]]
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
