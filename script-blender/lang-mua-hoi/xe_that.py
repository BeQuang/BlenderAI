"""Vỏ xe, vỏ tàu, vỏ máy bay như thật: mặt cong liền, trên đó cắt khe cửa, kính, đèn theo đúng đường nét bằng ít tam giác.

Cách làm: dựng một lưới cong thưa (vo_xe hoặc vo_doc), rồi chiếu các đa giác (cửa, kính, sọc sơn) lên lưới mà cắt.
Pháp tuyến lấy từ mặt cong gốc nên chỗ cắt không gợn. Kính, đèn thụt vào có gờ quanh mép.
Trục của game: x ngang, y lên, z ra mũi. Đa giác hông viết (z, y), mặt trước và sau viết (x, y), mặt trên viết (x, z).
"""
from mathutils.geometry import delaunay_2d_cdt

from nhe import *

KINH_XE, NHUA_DEN, CAO_SU, CROM = "#27343b", "#1d1f22", "#17181a", "#c6ccd0"


def cong(P, k):
    """Đường cong mềm qua các điểm P (mảng n x ...), mỗi đoạn chia k. Catmull-Rom, không vọt quá đà."""
    P = np.asarray(P, float)
    if k <= 1:
        return P
    n = len(P)
    d = np.zeros_like(P)
    s = np.diff(P, axis=0)
    d[1:-1] = np.where(s[:-1] * s[1:] > 0, 2 * s[:-1] * s[1:] / np.where(s[:-1] + s[1:] == 0, 1, s[:-1] + s[1:]), 0)
    d[0], d[-1] = s[0], s[-1]
    t = (np.arange(k) / k).reshape([-1] + [1] * (P.ndim - 1))
    h = lambda i: (2 * t ** 3 - 3 * t ** 2 + 1) * P[i] + (t ** 3 - 2 * t ** 2 + t) * d[i] + (-2 * t ** 3 + 3 * t ** 2) * P[i + 1] + (t ** 3 - t ** 2) * d[i + 1]
    return np.concatenate([h(i) for i in range(n - 1)] + [P[-1:]])


def ham(*diem):
    """Hàm từ bảng (z, giá trị), nối mềm."""
    P = cong(np.array(sorted(diem), float), 8)
    return lambda z: np.interp(z, P[:, 0], P[:, 1])


def vong_bang(zs, zt, W, n, K):
    """Đường bao nhìn từ trên: nửa bên phải từ đuôi zs tới mũi zt, K điểm, dồn điểm ở góc bo. W: nửa rộng, số hoặc hàm theo z."""
    a = np.linspace(0, math.pi, 1200)
    x, z = np.abs(np.sin(a)) ** (2 / n), -np.sign(np.cos(a)) * np.abs(np.cos(a)) ** (2 / n)
    z = (zs + zt) / 2 + z * (zt - zs) / 2
    x = x * (W(z) if callable(W) else W)
    d = np.stack([np.diff(x), np.diff(z)], 1)
    L = np.linalg.norm(d, axis=1) + 1e-9
    g = np.unwrap(np.arctan2(d[:, 1], d[:, 0]))
    w = L / L.sum() + .30 * np.abs(np.gradient(g)) / math.pi
    c = np.r_[0, np.cumsum(w)]
    q = np.linspace(0, c[-1], K)
    return np.stack([np.interp(q, c, x), np.interp(q, c, z)], 1)


def vo_xe(hang, K=20, chia=2, noc=.03, oc=.3, day=True):
    """Vỏ kín đối xứng, dựng từ dưới lên. hang: [(y, zs, zt, W, n)] với y và W là số hoặc hàm theo z. noc: độ vồng mặt trên.

    Trả về (V, F tam giác)."""
    R = []
    for y, zs, zt, W, n in hang:
        p = vong_bang(zs, zt, W, n, K)
        p[0, 0] = p[-1, 0] = 0
        R.append(np.stack([p[:, 0], y(p[:, 1]) if callable(y) else np.full(K, float(y)), p[:, 1]], 1))
    R = cong(np.array(R), chia)
    m = len(R)
    T = R[:, 1:-1] * (-1, 1, 1)
    V = np.concatenate([R, T[:, ::-1]], 1)  # phải: đuôi tới mũi, rồi trái: mũi về đuôi
    L = V.shape[1]
    V = V.reshape(-1, 3)
    F = []
    for i in range(m - 1):
        for j in range(L):
            a, b, c, d = i * L + j, i * L + (j + 1) % L, (i + 1) * L + (j + 1) % L, (i + 1) * L + j
            F += [[a, c, b], [a, d, c]]
    # mặt trên: lưới trong đường bao, vồng nhẹ
    y1 = hang[-1][0]
    r = V[(m - 1) * L:]
    zz, ww = r[:K, 2], r[:K, 0]
    G = [(x, z) for z in np.arange(zz.min() + oc * .6, zz.max() - oc * .3, oc) for x in np.arange(-3, 3.01, oc) if abs(x) < np.interp(z, zz, ww) - oc * .35]
    P2 = [Vector((p[0], p[2])) for p in r] + [Vector(g) for g in G]
    q = delaunay_2d_cdt(P2, [], [list(range(L))], 1, 1e-6, True)
    goc = [(m - 1) * L + o[0] if o and o[0] < L else None for o in q[3]]
    them_, bo = [], []
    for p, g in zip(q[0], goc):
        if g is None:
            x, z = p
            w = max(1e-3, float(np.interp(z, zz, ww)))
            h = float(y1(z) if callable(y1) else y1)
            them_.append((x, h + noc * (1 - (x / w) ** 2), z))
            bo.append(len(V) + len(them_) - 1)
        else:
            bo.append(g)
    for f in q[2]:
        f = [bo[i] for i in f]
        A = np.array([V[i] if i < len(V) else them_[i - len(V)] for i in f])
        F.append(f if np.cross(A[1] - A[0], A[2] - A[0])[1] > 0 else f[::-1])
    if day:
        q = delaunay_2d_cdt([Vector((p[0], p[2])) for p in V[:L]], [], [list(range(L))], 1, 1e-6, True)
        for f in q[2]:
            f = [q[3][i][0] for i in f]
            A = V[f]
            F.append(f if np.cross(A[1] - A[0], A[2] - A[0])[1] < 0 else f[::-1])
    return np.concatenate([V, them_]) if them_ else V, np.array(F)


def vo_doc(tram, K=16, chia=2, dau=True):
    """Vỏ dựng từ các mặt cắt dọc trục z (thân máy bay, mũi tàu). tram: [(z, nửa rộng, y dưới, y trên, độ vuông n)]."""
    a = np.linspace(0, TAU, K, endpoint=False) + TAU / K / 2
    q = cong(np.array(tram, float), chia)
    n = q[:, 4][:, None]
    cx, sy = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** (2 / n), np.sign(np.sin(a)) * np.abs(np.sin(a)) ** (2 / n)
    V = np.stack([cx * q[:, 1:2], (q[:, 2:3] + q[:, 3:4]) / 2 + sy * (q[:, 3:4] - q[:, 2:3]) / 2, np.repeat(q[:, :1], K, 1)], -1).reshape(-1, 3)
    F = []
    for i in range(len(q) - 1):
        for j in range(K):
            b, c, d, e = i * K + j, i * K + (j + 1) % K, (i + 1) * K + (j + 1) % K, (i + 1) * K + j
            F += [[b, c, d], [b, d, e]]
    if q[0, 0] < q[-1, 0]:
        F = [f[::-1] for f in F]
    if dau:
        for o, s in ((0, -1), ((len(q) - 1) * K, 1)):
            t = len(V)
            V = np.concatenate([V, [V[o:o + K].mean(0)]])
            f = [[t, o + j, o + (j + 1) % K] for j in range(K)]
            z = np.cross(V[f[0][1]] - V[t], V[f[0][2]] - V[t])[2]
            s = s if q[0, 0] < q[-1, 0] else -s
            F += f if z * s > 0 else [g[::-1] for g in f]
    return V, np.array(F)


def phap_tuyen(V, F):
    m = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    m /= np.linalg.norm(m, axis=1, keepdims=True) + 1e-12
    N = np.zeros_like(V)
    for i in range(3):  # cân theo góc, để tam giác to nhỏ không kéo lệch
        a, b = V[F[:, (i + 1) % 3]] - V[F[:, i]], V[F[:, (i + 2) % 3]] - V[F[:, i]]
        g = np.arccos(np.clip((a * b).sum(1) / (np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1) + 1e-12), -1, 1))
        np.add.at(N, F[:, i], m * g[:, None])
    return N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-12)


def bo_goc(P, r=.03, k=3):
    """Bo tròn góc đa giác."""
    P, ra = np.asarray(P, float), []
    for i in range(len(P)):
        a, b, c = P[i - 1], P[i], P[(i + 1) % len(P)]
        u, v = a - b, c - b
        lu, lv = np.linalg.norm(u), np.linalg.norm(v)
        d = min(r, lu * .45, lv * .45)
        p, q = b + u / lu * d, b + v / lv * d
        ra += [(1 - t) ** 2 * p + 2 * t * (1 - t) * b + t * t * q for t in np.linspace(0, 1, k)]
    return np.array(ra)


def tron_dg(x, y, r, k=18, r2=None, a0=0, a1=TAU):
    kin = abs(a1 - a0 - TAU) < 1e-6
    return [(x + math.cos(a) * r, y + math.sin(a) * (r2 or r)) for a in np.linspace(a0, a1, k, endpoint=not kin)]


def vach(P, w=.008, kin=True):
    """Dải mảnh chạy theo đường P: khe cửa, nẹp. Trả về danh sách tứ giác."""
    P = np.asarray(P, float)
    n = len(P)
    t = np.roll(P, -1, 0) - P
    if not kin:
        t[-1] = t[-2]
    t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-12
    m = np.stack([-t[:, 1], t[:, 0]], 1)
    m0 = np.roll(m, 1, 0)
    if not kin:
        m0[0] = m[0]
    g = (m + m0) / np.maximum(1 + (m * m0).sum(1, keepdims=True), .4) * w / 2
    A, B = P + g, P - g
    return [[A[i], A[(i + 1) % n], B[(i + 1) % n], B[i]] for i in range(n if kin else n - 1)]


class Vo:
    """Lưới vỏ mang nhãn vùng. cat() cắt đa giác, ve() đổ vào Khoi."""

    def __init__(self, V, F, N=None):
        self.V, self.F = np.asarray(V, float), np.asarray(F)
        self.N = phap_tuyen(self.V, self.F) if N is None else N
        self.M = np.zeros(len(self.F), int)
        self.vung = [None]

    def cat(self, truc, dg, c, o="goc", chat="son", sau=0.0, gioi=None, huong=.12, khe=False, w=.008, kin=True, tren=None):
        """truc: "x" (cả hai hông), "x+", "x-", "z+", "z-", "y+". dg: một đa giác. khe: chỉ vẽ viền rộng w. sau: độ thụt vào.

        gioi: hàm (tâm các mặt) -> bool, để chỉ cắt đúng phần vỏ cần. tren: chỉ cắt trên vùng có số này."""
        if truc == "x":
            i = self.cat("x+", dg, c, o, chat, sau, gioi, huong, khe, w, kin, tren)
            return self.cat("x-", dg, c, o, chat, sau, gioi, huong, khe, w, kin, tren, )
        ax, s = "xyz".index(truc[0]), 1 if truc[1] == "+" else -1
        u, v = {0: (2, 1), 1: (0, 2), 2: (0, 1)}[ax]
        self.vung.append((c, o, chat, sau))
        so = len(self.vung) - 1
        ds = vach(dg, w, kin) if khe else [np.asarray(dg, float)]
        lo, hi = np.min([np.min(q, 0) for q in ds], 0) - 1e-4, np.max([np.max(q, 0) for q in ds], 0) + 1e-4
        A = self.V[self.F]
        m = np.cross(A[:, 1] - A[:, 0], A[:, 2] - A[:, 0])
        m = m[:, ax] * s / (np.linalg.norm(m, axis=1) + 1e-15)
        P = A[:, :, [u, v]]
        chon = (m > huong) & (P.max(1) > lo).all(1) & (P.min(1) < hi).all(1)
        if gioi is not None:
            chon &= gioi(A.mean(1))
        if tren is not None:
            chon &= self.M == tren
        f = np.nonzero(chon)[0]
        if not len(f):
            return so
        dv, lai = np.unique(self.F[f], return_inverse=True)
        lai = lai.reshape(-1, 3)
        xy = self.V[dv][:, [u, v]]
        verts, faces = [Vector(p) for p in xy], [list(map(int, t)) for t in lai]
        nf = len(faces)
        for q in ds:
            faces.append(list(range(len(verts), len(verts) + len(q))))
            verts += [Vector(p) for p in q]
        q = delaunay_2d_cdt(verts, [], faces, 1, 1e-6, True)
        P2 = np.array([p[:] for p in q[0]])
        moi, chi, Fm, Mm = {}, [], [], []
        Vn, Nn = list(self.V), list(self.N)
        for i, g in enumerate(q[3]):
            g = [e for e in g if e < len(dv)]
            if g:
                moi[i] = int(dv[g[0]])
        for t, g in zip(q[2], q[5]):
            me = [e for e in g if e < nf]
            if not me:
                continue
            e, trong = f[me[0]], any(x >= nf for x in g)
            for i in t:
                if i not in moi:
                    B = self.F[e]
                    a, b, c2 = self.V[B][:, [u, v]]
                    d = np.linalg.det(np.stack([b - a, c2 - a]))
                    w1, w2 = np.linalg.det(np.stack([P2[i] - a, c2 - a])) / d, np.linalg.det(np.stack([b - a, P2[i] - a])) / d
                    r = np.array([1 - w1 - w2, w1, w2])
                    Vn.append(r @ self.V[B])
                    n = r @ self.N[B]
                    Nn.append(n / (np.linalg.norm(n) + 1e-12))
                    moi[i] = len(Vn) - 1
            t = [moi[i] for i in t]
            if len(set(t)) < 3:
                continue
            X = np.array([Vn[i] for i in t])
            n = np.cross(X[1] - X[0], X[2] - X[0])
            if np.linalg.norm(n) < 1e-10:
                continue
            Fm.append(t if n[ax] * s > 0 else t[::-1])
            Mm.append(so if trong else self.M[e])
        self.V, self.N = np.array(Vn), np.array(Nn)
        self.F = np.concatenate([self.F[~chon], np.array(Fm).reshape(-1, 3)])
        self.M = np.concatenate([self.M[~chon], np.array(Mm, int)])
        return so

    def ve(self, k, c="#ffffff", o="mau", chat="men", vien=NHUA_DEN):
        """Vùng cùng kiểu được gộp. c có thể là hàm (V) -> màu từng đỉnh."""
        nhom = {}
        for i in np.unique(self.M):
            nhom.setdefault(self.vung[i] if i else (c, o, chat, 0.0), []).append(i)
        for (c_, o_, chat_, sau), ds in nhom.items():
            if c_ is None:  # vùng khoét bỏ
                continue
            chon = np.isin(self.M, ds)
            F = self.F[chon]
            dv, lai = np.unique(F, return_inverse=True)
            V, N = self.V[dv], self.N[dv]
            with k.o(o_), k.chat(chat_):
                k.them(V - N * sau, lai.reshape(-1, 3), c_(V) if callable(c_) else c_, phap=N)
            if sau:
                self._go_vien(k, chon, sau, vien if sau > 0 else c_, "goc" if sau > 0 else o_, "nhua" if sau > 0 else chat_)

    def bien(self, chon):
        """Các cạnh ở mép vùng, theo chiều của mặt trong vùng."""
        F = self.F[chon]
        E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]])
        co = {tuple(e) for e in E.tolist()}
        return np.array([e for e in E.tolist() if (e[1], e[0]) not in co])

    def _go_vien(self, k, chon, sau, c, o, chat):
        E = self.bien(chon)
        if not len(E):
            return
        A, B, n1, n2 = self.V[E[:, 0]], self.V[E[:, 1]], self.N[E[:, 0]], self.N[E[:, 1]]
        V = np.stack([A, B, B - n2 * sau, A - n1 * sau], 1).reshape(-1, 3)
        with k.o(o), k.chat(chat):
            k.them(V, [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(len(E))], c)


def hoc_banh(k, vo, x, y, z, r, sau=.3, c=NHUA_DEN):
    """Khoét vòm bánh ở hông và lót lòng vòm. vo: Vo, x: nửa rộng thân xe chỗ đó."""
    a0 = -math.asin(min(.98, max(-.9, (y - vo.V[:, 1].min() + .02) / r)))
    dg = tron_dg(z, y, r, 17, a0=a0, a1=math.pi - a0)
    vo.cat("x", dg, None)
    lot_banh(k, x, y, z, r, sau, a0, c)


def lot_banh(k, x, y, z, r, sau, a0, c=NHUA_DEN):
    P = np.array(tron_dg(z, y, r, 15, a0=a0, a1=math.pi - a0))
    m = len(P)
    with k.chat("nhua"):
        for s in (1, -1):
            V = [(s * (x - e), p[1], p[0]) for e in (-.0, sau) for p in P]
            F = [[j, j + 1, m + j + 1, m + j] for j in range(m - 1)]
            k.them(V, F if s > 0 else [f[::-1] for f in F], "#151618")
            k.them([(s * (x - sau), p[1], p[0]) for p in P], [list(range(m))[::-1] if s > 0 else list(range(m))], "#101112")
            k.ong(c, [(s * (x + .004), p[1], p[0]) for p in P], .016, 4)


def den_tron(k, x, y, z, r, o="den", c="#fff4d6", ry=0.0, sau=False):
    """Đèn tròn: vành crôm, chóa, mặt kính lồi."""
    with k.tai(x, y, z, ry=ry + (math.pi if sau else 0), rx=math.pi / 2):
        with k.chat("thep"):
            k.vanh(CROM, 0, .005, 0, r, r * .13, canh=14, ngang=5)
        with k.o(o), k.chat("kinh"):
            k.tien(c, [(0, r), (r * .22, r * .8), (r * .32, r * .4), (r * .34, .001)], 10, dau=False)


def bien_so_xe(k, y, z, sau=False, w=.44, h=.13, c="#e9e9e4", chu="#20242a"):
    s = -1 if sau else 1
    with k.chat("son"):
        k.hop(c, 0, y, z, w, h, .012, vat=.004)
    with k.chat("son"), k.chi("gan"):
        for i in range(8):
            if i not in (3,):
                k.hop(chu, (-.17 + i * .0486) * s, y, z + s * .0065, .03, .07, .004, vat=.001)


def guong(k, x, y, z, s, o="mau", w=.19, h=.13):
    """Gương chiếu hậu ngoài: cần, vỏ, mặt gương."""
    with k.chat("nhua"):
        k.ong(NHUA_DEN, [(s * (x - .06), y - .05, z), (s * (x + .03), y - .03, z)], .02, 5)
    with k.o(o), k.chat("men"):
        k.cau("#ffffff", s * (x + .03 + w / 2), y, z, w / 2, h / 2, .055, 2)
    with k.chat("kinh"):
        k.hop("#8fa3ad", s * (x + .03 + w / 2), y, z - .045, w * .78, h * .74, .02, vat=.006)


def tay_nam(k, x, y, z, s, c=CROM, dai=.17):
    with k.chat("thep"), k.chi("gan"):
        k.ong(c, [(s * (x - .01), y, z - dai / 2), (s * (x + .022), y, z - dai * .34), (s * (x + .022), y, z + dai * .34), (s * (x - .01), y, z + dai / 2)], .009, 5, det=1)


def gat_mua(k, diem):
    """Cần gạt mưa: [(chân, đầu), ...]."""
    with k.chat("nhua"), k.chi("gan"):
        for a, b in diem:
            a, b = np.array(a, float), np.array(b, float)
            k.ong(NHUA_DEN, [a, (a + b) / 2 + (0, .012, .012), b], .007, 4)




def lop(k, r, w, vanh=.62, nan=5, c=CROM, gai=26, thep=False):
    """Lốp và mâm, trục quay theo x, tâm ở gốc. nan: số chấu kép; thep: mâm sắt dập lỗ của xe tải."""
    with k.tai(rz=-math.pi / 2):
        h, rv = w / 2, r * vanh
        with k.chat("cao-su"):
            q = [(-h * .80, rv), (-h * .97, rv + (r - rv) * .22), (-h, rv + (r - rv) * .52), (-h * .9, r * .955), (-h * .74, r * .992), (-h * .30, r), (-h * .27, r * .974), (-h * .21, r * .974), (-h * .18, r)]
            q += [(-a, b) for a, b in q[::-1]]
            k.tien(CAO_SU, q, 16, dau=False)
            with k.chi("gan"):  # gai vai lốp
                for i in range(gai):
                    for s in (1, -1):
                        a = (i + (s > 0) * .5) * TAU / gai
                        k.hop("#0f1011", math.sin(a) * r * .985, s * h * .70, math.cos(a) * r * .985, r * .035, h * .5, r * .055, ry=a, vat=.002)
        with k.chat("thep"):
            for s in (1, -1):
                k.tien(c, [(s * h * .82, rv * 1.03), (s * h * .86, rv), (s * h * .78, rv * .93), (s * h * .28, rv * .88)][::s], 14, dau=False)
        with k.chat("nhua"):
            k.tien("#26282a", [(-h * .30, rv * .9), (-h * .28, .02)], 14, dau=False)
            k.tien("#26282a", [(h * .28, .02), (h * .30, rv * .9)][::1], 14, dau=False)
        for s in (1, -1):
            with k.chat("thep"):
                if thep:
                    k.tien("#a9aeb0", [(s * h * .34, rv * .9), (s * h * .62, rv * .62), (s * h * .60, rv * .42), (s * h * .84, rv * .34), (s * h * .86, rv * .16), (s * h * .86, .004)][::s], 14, dau=False)
                    for i in range(8):
                        a = i * TAU / 8
                        k.cau("#3a3d3f", math.sin(a) * rv * .76, s * h * .49, math.cos(a) * rv * .76, rv * .10, rv * .05, rv * .10, 1)
                else:
                    for i in range(nan):
                        a = i * TAU / nan
                        for d in (-.13, .13):
                            p = [(math.sin(a + d * e) * rv * t, s * h * y, math.cos(a + d * e) * rv * t) for t, y, e in ((.16, .72, .6), (.55, .70, .9), (.93, .62, 1.35))]
                            k.ong(c, p, [rv * .10, rv * .075, rv * .085], 4, det=.8)
                    k.tru(c, 0, s * h * .66, 0, rv * .24, rv * .24, h * .3, 10)
                m = 5 if not thep else 8
                with k.chi("gan"):
                    for i in range(m):
                        a = (i + .5) * TAU / m
                        k.tru("#7d8284", math.sin(a) * rv * (.16 if not thep else .52), s * h * (.82 if not thep else .64), math.cos(a) * rv * (.16 if not thep else .52), rv * .035, rv * .035, h * .12, 6)


def canh_bay(k, tram, c="#ffffff", K=10, noi="mau", chat="men", dung=False):
    """Cánh máy bay: các mặt cắt giọt nước. tram: [(x, y, z mép trước, bề sâu, bề dày)] từ gốc cánh ra đầu cánh. dung: cánh đứng, x và y đổi vai."""
    t = np.linspace(0, 1, K)
    s = (1 - np.cos(t * math.pi)) / 2
    day = 2.6 * (.2969 * np.sqrt(s) - .126 * s - .3516 * s ** 2 + .2843 * s ** 3 - .1015 * s ** 4) / .5
    vien = np.concatenate([np.stack([s, day * .62], 1)[::-1], np.stack([s, -day * .38], 1)[1:]])
    V = []
    for x, y, z, sau, d in tram:
        q = np.stack([np.full(len(vien), x), y + vien[:, 1] * d, z - vien[:, 0] * sau], 1)
        if dung:
            q = np.stack([y - 0 + (q[:, 1] - y), np.full(len(q), x), q[:, 2]], 1)
        V.append(q)
    n, m = len(tram), len(vien)
    V = np.concatenate(V)
    F = [[i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j] for i in range(n - 1) for j in range(m - 1)]
    F += [list(range(m - 1))[::-1], [(n - 1) * m + j for j in range(m - 1)]]
    # chiều mặt: thử mặt trên đầu tiên
    p = V[F[(m - 1) // 4]]
    g = np.cross(p[1] - p[0], p[2] - p[0])
    tam = V[:m].mean(0)
    if g @ (p.mean(0) - (V[F[(m - 1) // 4]].mean(0) * (1, 0, 1) + (0, tam[1], 0)) if not dung else p.mean(0) * (1, 0, 0) - (tam[0], 0, 0)) < 0:
        F = [f[::-1] for f in F]
    with k.o(noi), k.chat(chat):
        k.them(V, F, c)
    return V
