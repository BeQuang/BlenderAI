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
    if q[0, 0] > q[-1, 0]:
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
        for i, t in enumerate(faces):  # bộ cắt chỉ nhận đa giác ngược chiều kim đồng hồ
            p = np.array([verts[j][:] for j in t])
            if (p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]).sum() < 0:
                faces[i] = t[::-1]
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
        self.F = np.concatenate([self.F[~chon], np.array(Fm, int).reshape(-1, 3)])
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
    lot_banh(k, x - .012, y, z, r, sau, -math.asin(min(.98, max(-.9, (y - vo.V[:, 1].min() - .09) / r))), c)  # vỏ thu vào ở đáy nên vành dừng sớm


def lot_banh(k, x, y, z, r, sau, a0, c=NHUA_DEN):
    P = np.array(tron_dg(z, y, r, 15, a0=a0, a1=math.pi - a0))
    m = len(P)
    with k.chat("nhua"):
        for s in (1, -1):
            V = [(s * (x - e), p[1], p[0]) for e in (-.0, sau) for p in P]
            F = [[j, j + 1, m + j + 1, m + j] for j in range(m - 1)]
            k.them(V, F if s < 0 else [f[::-1] for f in F], "#151618")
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
                        hop_nhe(k, "#0f1011", math.sin(a) * r * .957, s * h * .66, math.cos(a) * r * .957, r * .035, h * .5, r * .055, ry=a, tren=(1, 1))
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


class Xe(Khoi):
    """Khoi gộp các chất liệu gần giống nhau để một chiếc xe không quá 8 lần vẽ."""
    doi = {"cao-su": "nhua", "kim-loai": "nhua", "son": "nhua"}

    def chat(self, ten, co=1.0, huong=None):
        return super().chat(self.doi.get(ten, ten), co, huong)


# ----- xe hơi, xe van, xe tải trọn chiếc -----
def den_vuot(k, vo, truc, dg, sau=False):
    """Cụm đèn cắt trên vỏ: lòng tối, chóa sáng nằm trong. Dùng ô den để đêm sáng."""
    vo.cat(truc, dg, "#a81712" if sau else "#cfd8dc", o="den", chat="kinh", sau=.012)


def soc(vo, ds, c, tren=0, o="goc"):
    """Sọc sơn trên hông; chỉ phủ lên phần vỏ còn trơn."""
    for dg in ds:
        vo.cat("x", dg, c, o=o, chat="men", tren=tren)


def den_uu_tien(k, y, z, w, d=.27, h=.12):
    """Dàn đèn xanh đỏ trên nóc xe công vụ."""
    with k.chat("nhua"):
        k.hop(NHUA_DEN, 0, y - h * .62, z, w, h * .4, d, vat=.012)
        k.hop("#d9dcdd", 0, y, z, w * .16, h, d * .9, vat=.012)
        for s in (1, -1):
            k.hop(NHUA_DEN, s * w * .38, y - h * 1.0, z, .06, h * .7, d * .7, vat=.006)
    with k.o("den"), k.chat("kinh"):
        for s, c in ((1, "#1f4fe0"), (-1, "#e02a20")):
            k.hop(c, s * w * .29, y, z, w * .40, h, d * .94, vat=.03)


def vong_guong(P, s=1):
    return [(s * a, b) for a, b in P]


def khe(vo, truc, dg, kin=True, w=.009, gioi=None):
    vo.cat(truc, dg, NHUA_DEN, chat="nhua", khe=True, w=w, kin=kin, gioi=gioi)


def sedan(k, them=None):
    """Xe bốn chỗ có cốp, bánh ở z -1,302 và 1,344, tâm bánh cao 0,36."""
    ca_po = ham((-2.2, .93), (-1.6, .965), (-.6, .95), (1.0, .93), (1.6, .865), (2.0, .76), (2.2, .70))
    V, F = vo_xe([(.25, -1.95, 1.98, .80, 5), (.36, -2.07, 2.10, .885, 5), (.56, -2.11, 2.13, .915, 4.6), (.70, -2.10, 2.10, .915, 4.6),
                  (ca_po, -2.06, 2.02, .875, 4.4), (lambda z: ca_po(z) + .028, -1.84, 1.22, .775, 4.4),
                  (1.20, -1.46, .74, .70, 4.6), (1.39, -1.16, .38, .625, 4.4), (1.455, -.98, .18, .54, 4)], K=26, oc=.34)
    v = Vo(V, F)
    tren = lambda T: T[:, 1] > .9
    v.cat("z+", bo_goc([(-.70, .985), (.70, .985), (.565, 1.39), (-.565, 1.39)], .06), KINH_XE, chat="kinh", sau=.008, gioi=lambda T: (T[:, 1] > .9) & (T[:, 2] > .2))
    v.cat("z-", bo_goc([(-.66, 1.02), (.66, 1.02), (.53, 1.38), (-.53, 1.38)], .06), KINH_XE, chat="kinh", sau=.008, gioi=lambda T: (T[:, 1] > .98) & (T[:, 2] < -.9))
    for dg in ([(.93, .985), (-.17, 1.0), (-.17, 1.375), (.33, 1.355)], [(-.25, 1.0), (-1.05, 1.015), (-1.0, 1.36), (-.25, 1.378)], [(-1.11, 1.02), (-1.52, 1.045), (-1.10, 1.33), (-1.06, 1.34)]):
        v.cat("x", bo_goc(dg, .035), KINH_XE, chat="kinh", sau=.006, gioi=tren)
    hoc_banh(k, v, .905, .36, 1.344, .415), hoc_banh(k, v, .905, .36, -1.302, .415)
    for dg in ([(.90, .97), (.90, .62), (.80, .34), (-.21, .34), (-.21, 1.0)], [(-.21, 1.0), (-.21, .34), (-.80, .34), (-.95, .60), (-1.10, .80), (-1.10, 1.0)]):
        khe(v, "x", dg)
    khe(v, "y+", [(-.76, 1.12), (-.72, 1.7), (-.60, 2.0), (.60, 2.0), (.72, 1.7), (.76, 1.12)], kin=False)
    khe(v, "z-", [(-.70, .93), (-.66, .62), (.66, .62), (.70, .93)], kin=False, gioi=lambda T: T[:, 2] < -1.9)
    # mặt trước: đèn vuốt, lưới tản nhiệt, hốc gió dưới; mặt sau: đèn hậu, biển số
    for s in (1, -1):
        den_vuot(k, v, "z+", bo_goc(vong_guong([(.44, .60), (.82, .655), (.86, .75), (.48, .70)], s)[::s], .02))
        den_vuot(k, v, "z-", bo_goc(vong_guong([(.48, .69), (.88, .70), (.86, .86), (.50, .84)], s)[::s], .02), True)
        v.cat("z+", bo_goc(vong_guong([(.58, .36), (.76, .38), (.76, .47), (.60, .46)], s)[::s], .02), "#131415", chat="nhua", sau=.02)
    v.cat("z+", bo_goc([(-.40, .575), (.40, .575), (.43, .69), (-.43, .69)], .03), "#131415", chat="nhua", sau=.02)
    v.cat("z+", bo_goc([(-.50, .345), (.50, .345), (.46, .455), (-.46, .455)], .03), "#131415", chat="nhua", sau=.02)
    v.cat("z-", bo_goc([(-.70, .30), (.70, .30), (.66, .40), (-.66, .40)], .03), "#1a1b1d", chat="nhua")
    if them:
        them(v)
    v.ve(k)
    with k.chat("thep"), k.chi("gan"):
        for y in (.60, .632, .664):
            k.hop(CROM, 0, y, 2.112 - abs(y - .60) * .2, .80, .009, .012, vat=.002)
        k.ong("#7d8284", [(-.5, .27, -1.9), (-.5, .27, -2.13)], .03, 8)
    with k.o("den"), k.chat("kinh"):
        for s in (1, -1):  # bóng cầu trong cụm đèn
            for x, z in ((.56, 2.055), (.70, 2.0)):
                k.cau("#fff6de", s * x, .672 + (x - .56) * .12, z, .036, .036, .03, 1)
    bien_so_xe(k, .52, 2.145), bien_so_xe(k, .56, -2.125, True)
    for s in (1, -1):
        guong(k, .87, 1.03, .74, s, w=.16, h=.12)
        tay_nam(k, .912, .84, -.10, s), tay_nam(k, .912, .85, -.98, s)
    gat_mua(k, [((.45, .985, 1.17), (-.02, 1.05, 1.07)), ((-.12, .99, 1.21), (-.56, 1.06, 1.02))])


def dg_hop(x0, y0, x1, y1, r=.03):
    return bo_goc([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], r)


def rong(k, S, da, vay, vang):
    """Cổ và đầu rồng gỗ chạm, S: các điểm sống cổ (y, z, bán kính). Mõm hướng +z."""
    P = cong(np.array(S, float), 3)
    with k.chat("son"):
        k.ong(da, [(0, y, z) for y, z, r in P], list(P[:, 2]), 12)
        t = np.gradient(P[:, :2], axis=0)
        t /= np.linalg.norm(t, axis=1, keepdims=True)
        for i in range(1, len(P) - 1):  # ngấn bụng, vảy hông, kỳ lưng
            (y, z, r), (ty, tz) = P[i], t[i]
            k.cau(vang, 0, y - tz * r * .62, z + ty * r * .62, r * .62, .05, r * .45, 1, xoay_=(math.atan2(-ty, tz), 0, 0))
            for s in (1, -1):
                for a in (.1, .75):
                    k.cau(vay, s * math.cos(a) * r * .93, y + math.sin(a) * tz * r * .93, z - math.sin(a) * ty * r * .93, .025, r * .30, r * .34, 1, xoay_=(math.atan2(-ty, tz), 0, s * a))
            k.them([(e, y + tz * r * .9 + ty * d * r * .8 + tz * h * r, z - ty * r * .9 + tz * d * r * .8 - ty * h * r) for e, d, h in ((.02, -.5, 0), (-.02, -.5, 0), (0, .6, 0), (0, -.65, .75))], [[3, 2, 0], [3, 1, 2], [3, 0, 1], [2, 1, 0]], "#2e6a5c")


def dau_rong(k, x, y, z, g, da, vang, rx=0.0):
    """Đầu rồng kiểu đình chùa: trán gồ, mũi sư tử, hàm há có răng nanh, sừng nai, bờm lửa, râu. g: cỡ (1 là dài khoảng 1 m)."""
    with k.tai(x, y, z, s=g, rx=rx):
        with k.chat("son"):
            k.nan([((0, .02, 0), (.26, .23, .30), 0, da), ((0, .10, .26), (.20, .12, .24), 0, da), ((0, .08, .50), (.17, .10, .17), 0, da), ((0, .16, .60), (.13, .075, .09), 0, vang),
                   ((.10, .13, .66), (.055, .045, .05), 0, vang), ((-.10, .13, .66), (.055, .045, .05), 0, vang),
                   ((.15, .19, .16), (.10, .07, .13), 0, vang), ((-.15, .19, .16), (.10, .07, .13), 0, vang),
                   ((0, -.17, .16), (.19, .07, .24), 0, da), ((0, -.20, .38), (.14, .05, .18), 0, da), ((0, -.21, .52), (.09, .05, .07), 0, vang)], .030, 3, .35)
            k.cau("#7a1712", 0, -.07, .24, .15, .07, .26, 1)  # khoang miệng
            k.cau("#b8433a", 0, -.125, .42, .07, .022, .17, 1, xoay_=(-.18, 0, 0))
            for s in (1, -1):
                k.cau("#efe7cf", s * .165, .165, .27, .052, muc=2).cau("#15110d", s * .182, .168, .305, .027, muc=1)
                k.ong(vang, [(s * .10, .25, .30), (s * .19, .245, .25), (s * .24, .20, .13), (s * .30, .27, .0)], [.022, .034, .028, .006], 5)
                k.ong(vang, [(s * .12, .20, -.02), (s * .17, .42, -.14), (s * .20, .58, -.34), (s * .17, .72, -.52)], [.045, .036, .028, .008], 6).ong(vang, [(s * .175, .45, -.17), (s * .28, .58, -.14)], [.026, .006], 5)
                k.ong(vang, [(s * .13, .06, .62), (s * .30, .0, .66), (s * .42, -.10, .50), (s * .52, -.05, .30), (s * .56, -.16, .12)], [.018, .015, .012, .008, .003], 4)
                k.ong("#efe7cf", [(s * .115, .02, .58), (s * .12, -.09, .61)], [.024, .004], 5).ong("#efe7cf", [(s * .10, -.17, .52), (s * .105, -.07, .53)], [.018, .003], 5)
                for i in range(6):
                    k.ong("#efe7cf", [(s * (.135 + i * .006), .015, .50 - i * .065), (s * (.135 + i * .006), -.035, .50 - i * .065)], [.013, .003], 4)
                for i in range(7):  # bờm lửa
                    a = -.9 + i * .32
                    p = np.array([s * .22, math.sin(a) * .20, -.06 - .03 * math.cos(a)])
                    k.ong(("#2e6a5c", vang)[i % 2], [p, p + (s * .10, math.sin(a) * .12, -.14), p + (s * .10, math.sin(a) * .22 + .05, -.34)], [.055, .045, .004], 5, det=.6)
            k.nan([((0, .30, .02), (.05, .10, .13), 0, vang), ((0, .34, -.12), (.035, .08, .10), 0, vang)], .03, 2, .4)
            for i in range(5):  # râu cằm
                k.ong(vang, [((i - 2) * .035, -.22, .50 - abs(i - 2) * .03), ((i - 2) * .05, -.36, .47), ((i - 2) * .05, -.46, .40)], [.018, .012, .002], 4)
