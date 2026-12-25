"""Dựng khối cong mềm bằng công thức: mô tả vật bằng một hàm f(điểm) (âm là bên trong), rồi lấy lưới của mặt f = 0.

Hợp với thân xe, mâm, ghế: bo góc bao nhiêu cũng được, cắt khe cửa đúng theo mặt cong, và pháp tuyến lấy thẳng từ công thức nên
phản chiếu mượt dù lưới ít tam giác. Trục như Blender: x sang phải, y ra sau, z lên trên. Đơn vị mét.
"""
import sys
from pathlib import Path

import bpy
import numpy as np

try:
    import openvdb
except ImportError:  # bpy cài bằng pip để openvdb trong folder riêng
    sys.path += [str(p) for p in Path(bpy.utils.resource_path("LOCAL")).glob("python/lib/python*/site-packages")]
    import openvdb


# ----- hàm một biến và phép ghép -----
def cong(diem, muot=.05):
    """Đường cong mềm qua gần các điểm (t, giá trị). muot: bán kính làm mềm, tính theo t."""
    t, v = np.array(diem, float).T
    b = .002
    luoi = np.arange(t[0] - 4 * muot, t[-1] + 4 * muot, b)
    dau, cuoi = (v[1] - v[0]) / (t[1] - t[0]), (v[-1] - v[-2]) / (t[-1] - t[-2])
    y = np.interp(luoi, t, v) + np.minimum(luoi - t[0], 0) * dau + np.maximum(luoi - t[-1], 0) * cuoi
    k = np.arange(-3 * muot, 3 * muot + b, b)
    w = np.exp(-(k / muot) ** 2 / 2)
    y2 = np.convolve(np.pad(y, len(k) // 2, mode="reflect", reflect_type="odd"), w / w.sum(), "valid")[:len(luoi)]
    return lambda x: np.interp(x, luoi, y2)


def giao(a, b, k=.02):
    """Phần chung của hai khối, cạnh bo mềm cỡ k."""
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.maximum(a, b) + h * h * k / 4


def hop_lai(a, b, k=.02):
    return -giao(-a, -b, k)


def tru(a, b, k=.01):
    return giao(a, -b, k)


def buoc(t, a, b):
    t = np.clip((t - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def hop(P, tam, nua, r=.01):
    q = np.abs(P - np.asarray(tam)) - (np.asarray(nua) - r)
    return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - r


def cau(P, tam, ban):
    k = np.asarray(ban, float)
    q = (P - np.asarray(tam)) / k
    d = np.linalg.norm(q, axis=1)
    return (d - 1) * k.min()


def que(P, a, b, r):
    a, b = np.asarray(a, float), np.asarray(b, float)
    t = np.clip((P - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1)
    return np.linalg.norm(P - a - t[:, None] * (b - a), axis=1) - r


def da_giac(X, Y, dinh, r=0.0):
    """Khoảng cách tới đa giác phẳng, góc bo bán kính r. Âm là bên trong."""
    D = np.asarray(dinh, float)
    if r:  # lùi từng cạnh vào r rồi phồng ra lại
        if np.sum(D[:, 0] * np.roll(D[:, 1], -1) - np.roll(D[:, 0], -1) * D[:, 1]) < 0:
            D = D[::-1]
        e = np.roll(D, -1, 0) - D
        e /= np.linalg.norm(e, axis=1, keepdims=True)
        n = np.c_[-e[:, 1], e[:, 0]]
        n0 = np.roll(n, 1, 0)
        D = D + (n + n0) / (1 + np.sum(n * n0, 1, keepdims=True)) * r
    d2, trong = np.full(X.shape, np.inf), np.zeros(X.shape, bool)
    for a, b in zip(D, np.roll(D, -1, 0)):
        ex, ey = b - a
        wx, wy = X - a[0], Y - a[1]
        t = np.clip((wx * ex + wy * ey) / (ex * ex + ey * ey), 0, 1)
        d2 = np.minimum(d2, (wx - t * ex) ** 2 + (wy - t * ey) ** 2)
        c = (a[1] <= Y) != (b[1] <= Y)
        trong ^= c & (wx < wy * ex / (ey if ey else 1e-12))
    return np.where(trong, -1, 1) * np.sqrt(d2) - r


# ----- từ công thức ra lưới -----
def huong(f, P, e=.0015):
    """Pháp tuyến (chưa chuẩn hoá) của f tại P."""
    G = np.empty_like(P)
    for i in range(3):
        d = np.zeros(3)
        d[i] = e
        G[:, i] = (f(P + d) - f(P - d)) / (2 * e)
    return G


def chuan(N):
    return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)


def ep(f, P, lan=3, giu_x0=False):
    """Ép các điểm về đúng mặt f = 0."""
    for _ in range(lan):
        G = huong(f, P)
        if giu_x0:
            G[np.abs(P[:, 0]) < 1e-6, 0] = 0
        b = (f(P) / np.maximum((G * G).sum(1), 1e-6))[:, None] * G
        P = P - b * np.minimum(1, .01 / np.maximum(np.linalg.norm(b, axis=1, keepdims=True), 1e-9))
    return P


def luoi(f, lo, hi, o=.01):
    """Lưới tam giác của mặt f = 0 trong hộp lo..hi, ô cỡ o."""
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    n = np.ceil((hi - lo) / o).astype(int) + 1
    a = np.empty(n, "f4")
    y, z = np.meshgrid(np.arange(n[1]) * o + lo[1], np.arange(n[2]) * o + lo[2], indexing="ij")
    for i in range(0, n[0], 8):
        x = np.arange(i, min(i + 8, n[0])) * o + lo[0]
        P = np.stack([np.broadcast_to(x[:, None, None], (len(x), *y.shape)), np.broadcast_to(y, (len(x), *y.shape)), np.broadcast_to(z, (len(x), *y.shape))], -1).reshape(-1, 3)
        a[i:i + 8] = f(P).reshape(len(x), *y.shape)
    g = openvdb.FloatGrid(background=1.0)
    g.copyFromArray(np.clip(a, -3 * o, 3 * o))
    P, T, Q = g.convertToPolygons(isovalue=0.0, adaptivity=0.0)
    T = np.vstack([T.reshape(-1, 3), Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]).astype(int)
    P = ep(f, P.astype(float) * o + lo, 2)
    # openvdb trả mặt quay vào hay ra tuỳ bản, nên tự kiểm lại bằng công thức
    m = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]])
    if (m * huong(f, P[T].mean(1))).sum() < 0:
        T = T[:, ::-1]
    return P, T


def gon(P, T):
    """Bỏ đỉnh thừa và mặt bẹp."""
    T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]
    d, v = np.unique(T, return_inverse=True)
    return P[d], v.reshape(T.shape)


def cat(P, T, s):
    """Giữ phần lưới có s < 0, cắt ngang tam giác ở đúng chỗ s = 0."""
    s = np.where(np.abs(s) < 1e-7, 1e-7, s)
    am = s < 0
    dem = am[T].sum(1)
    ra, moi, so = [T[dem == 3]], [], {}

    def giua(a, b):
        k = (a, b) if a < b else (b, a)
        if k not in so:
            so[k] = len(P) + len(moi)
            t = s[k[0]] / (s[k[0]] - s[k[1]])
            moi.append(P[k[0]] * (1 - t) + P[k[1]] * t)
        return so[k]

    them = []
    for t in T[(dem == 1) | (dem == 2)].tolist():
        i = next(j for j in range(3) if am[t[j]] != am[t[(j + 1) % 3]] and am[t[j]] != am[t[(j + 2) % 3]])
        a, b, c = t[i], t[(i + 1) % 3], t[(i + 2) % 3]
        p, q = giua(a, b), giua(a, c)
        them += [[a, p, q]] if am[a] else [[p, b, c], [p, c, q]]
    if them:
        ra.append(np.array(them))
    return gon(np.vstack([P, np.array(moi)]) if moi else P, np.vstack(ra))


def han(P, T, sai=1e-5):
    _, dau, v = np.unique(np.round(P / sai).astype(np.int64), axis=0, return_index=True, return_inverse=True)
    return gon(P[dau], v.ravel()[T])


def doi_xung(P, T):
    """Nhân đôi nửa x ≥ 0 sang bên kia và hàn đường giữa."""
    return han(np.vstack([P, P * [-1, 1, 1]]), np.vstack([T, T[:, ::-1] + len(P)]))


def vien(T):
    """Các cạnh biên, theo chiều của mặt."""
    E = np.vstack([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]])
    k = np.sort(E, 1)
    _, i, n = np.unique(k, axis=0, return_index=True, return_counts=True)
    return E[i[n == 1]]


def giam(P, T, con):
    """Giảm lưới còn khoảng `con` tam giác."""
    if len(T) <= con:
        return P, T
    me = bpy.data.meshes.new("t")
    me.from_pydata(P.tolist(), [], T.tolist())
    o = bpy.data.objects.new("t", me)
    bpy.context.scene.collection.objects.link(o)
    m = o.modifiers.new("d", "DECIMATE")
    m.ratio, m.use_collapse_triangulate = con / len(T), True
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    P2 = np.empty(len(e.vertices) * 3)
    e.vertices.foreach_get("co", P2)
    T2 = np.array([p.vertices[:] for p in e.polygons])
    bpy.data.objects.remove(o)
    bpy.data.meshes.remove(me)
    return gon(P2.reshape(-1, 3), T2)


def me_vien(P, T, N, sau=.012, bo=.0015):
    """Gập mép tấm vào trong: một dải bo nhỏ rồi thành khe sâu `sau`. Trả về lưới có thêm mép và pháp tuyến từng đỉnh."""
    E = vien(T)
    E = E[~((np.abs(P[E[:, 0], 0]) < 1e-5) & (np.abs(P[E[:, 1], 0]) < 1e-5))]
    if not len(E):
        return P, T, N
    ngoai = np.zeros_like(P)
    t = chuan(P[E[:, 1]] - P[E[:, 0]])
    for c in (0, 1):
        np.add.at(ngoai, E[:, c], np.cross(t, N[E[:, c]]))
    d = np.unique(E)
    o = chuan(ngoai[d])
    v = np.full(len(P), -1)
    v[d] = np.arange(len(d))
    n0, k = len(P), len(d)
    P1 = P[d] + o * bo - N[d] * bo
    P2 = P1 - N[d] * sau
    a, b = E.T
    a1, b1, a2, b2 = n0 + v[a], n0 + v[b], n0 + k + v[a], n0 + k + v[b]
    T = np.vstack([T, np.c_[a, a1, b1], np.c_[a, b1, b], np.c_[a1, a2, b2], np.c_[a1, b2, b1]])
    return np.vstack([P, P1, P2]), T, np.vstack([N, o, o])


# ----- vật trong Blender -----
class Gom:
    """Gom nhiều mảnh theo vật liệu thành một lưới Blender."""

    def __init__(self):
        self.P, self.T, self.N, self.M, self.vl, self.n, self.uv, self.C = [], [], [], [], [], 0, [], []

    def them(self, vl, P, T, N=None, uv=None, mau=None):
        """uv: theo từng đỉnh, hoặc theo từng góc mặt (dài 3 x số mặt). mau: màu tuyến tính nhuộm lên ảnh."""
        P, T = np.asarray(P, float), np.asarray(T, int)
        q = np.zeros((T.size, 2)) if uv is None else np.asarray(uv, float)
        if len(q) != T.size or (uv is not None and len(q) == len(P)):
            q = q[T.ravel()]
        if N is None:  # mặt phẳng từng miếng
            m = chuan(np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]))
            P, N, T = P[T.ravel()], np.repeat(m, 3, 0), np.arange(T.size).reshape(-1, 3)
        if vl not in self.vl:
            self.vl.append(vl)
        self.P.append(P), self.N.append(N), self.T.append(T + self.n), self.uv.append(q)
        self.C.append(np.broadcast_to((1., 1, 1) if mau is None else mau, (len(P), 3)))
        self.M += [self.vl.index(vl)] * len(T)
        self.n += len(P)

    def hai_ben(self, vl, P, T, N=None, uv=None):
        P, T = np.asarray(P, float), np.asarray(T, int)
        self.them(vl, P, T, N, uv)
        if uv is not None and len(uv) != len(P):
            uv = np.asarray(uv).reshape(-1, 3, 2)[:, ::-1].reshape(-1, 2)
        self.them(vl, P * [-1, 1, 1], T[:, ::-1], None if N is None else N * [-1, 1, 1], uv)

    def mem(self, vl, f, lo, hi, o, con, hai_ben=False, xong=None):
        """Lấy lưới của f, giảm còn `con` tam giác rồi thêm vào. xong(P): dời chỗ sau cùng."""
        P, T = giam(*luoi(f, lo, hi, o), con)
        P = ep(f, P)
        (self.hai_ben if hai_ben else self.them)(vl, P, T, chuan(huong(f, P)))

    def them_gom(self, b, do=0, dich=(0, 0, 0)):
        """Chép mọi mảnh của một Gom khác, xoay `do` độ quanh trục đứng rồi dời."""
        n = dau = 0
        for P, T, N, uv, C in zip(b.P, b.T, b.N, b.uv, b.C):
            P2, N2 = nghieng(P, N, do, "z")
            self.them(b.vl[b.M[dau]], P2 + dich, T - n, N2, uv, C)
            n, dau = n + len(P), dau + len(T)

    def tam_giac(self):
        return sum(map(len, self.T))

    def ra(self, ten, vat_lieu):
        P, T, N = np.vstack(self.P), np.vstack(self.T), np.vstack(self.N)
        _, dau, v = np.unique(np.round(P, 5), axis=0, return_index=True, return_inverse=True)
        T2 = v.ravel()[T]
        ok = (T2[:, 0] != T2[:, 1]) & (T2[:, 1] != T2[:, 2]) & (T2[:, 0] != T2[:, 2])
        k = np.sort(T2, 1)
        _, i = np.unique(k, axis=0, return_index=True)
        mot = np.zeros(len(T), bool)
        mot[i] = True
        ok &= mot
        T, T2 = T[ok], T2[ok]
        me = bpy.data.meshes.new(ten)
        me.from_pydata(P[dau].tolist(), [], T2.tolist())
        for m in self.vl:
            me.materials.append(vat_lieu[m])
        me.polygons.foreach_set("material_index", np.array(self.M)[ok])
        me.polygons.foreach_set("use_smooth", np.ones(len(T2), bool))
        me.uv_layers.new(name="Anh").data.foreach_set("uv", np.vstack(self.uv)[np.repeat(ok, 3)].ravel())
        C = np.vstack(self.C)
        if (C != 1).any():
            C = np.c_[np.clip(C[T.ravel()], 0, 1), np.ones(T.size)]
            me.color_attributes.new("Mau", "BYTE_COLOR", "CORNER").data.foreach_set("color", C.ravel())
        me.normals_split_custom_set(N[T.ravel()].tolist())
        o = bpy.data.objects.new(ten, me)
        bpy.context.scene.collection.objects.link(o)
        return o


# ----- hình cơ bản có bo cạnh -----
def hop_bo(x, y, z, w, d, h, r=.01):
    """Hộp bo cạnh nhẹ: tâm đáy (x, y, z), rộng w, sâu d, cao h. 44 tam giác."""
    r = min(r, w / 2.01, d / 2.01, h / 2.01)
    P, N, T, so = [], [], [], {}
    S = [(a, b, c) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
    H = np.array([w, d, h]) / 2
    for s in S:
        for k in range(3):
            n = np.zeros(3)
            n[k] = s[k]
            so[s, k] = len(P)
            P.append(np.array(s) * (H - r) + n * r + [x, y, z + h / 2]), N.append(n)

    def mat(i, n):
        a, b, c = (np.asarray(P[q]) for q in i[:3])
        if np.cross(b - a, c - a) @ n < 0:
            i = i[::-1]
        for q in range(1, len(i) - 1):
            T.append([i[0], i[q], i[q + 1]])
    for k in range(3):
        u, v = (k + 1) % 3, (k + 2) % 3
        for s in (-1, 1):
            g = []
            for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                q = [0, 0, 0]
                q[k], q[u], q[v] = s, a, b
                g.append(so[tuple(q), k])
            n = np.zeros(3)
            n[k] = s
            mat(g, n)
        for a in (-1, 1):  # bốn cạnh dọc trục k
            for b in (-1, 1):
                q0, q1 = [0, 0, 0], [0, 0, 0]
                q0[k], q0[u], q0[v] = -1, a, b
                q1[k], q1[u], q1[v] = 1, a, b
                n = np.zeros(3)
                n[u], n[v] = a, b
                mat([so[tuple(q0), u], so[tuple(q1), u], so[tuple(q1), v], so[tuple(q0), v]], n)
    for s in S:
        mat([so[s, 0], so[s, 1], so[s, 2]], np.array(s, float))
    return np.array(P), np.array(T), np.array(N)


def ong(diem, r, n=8, kin=False, det=(1, 1), len_=(0, 0, 1), nap=True):
    """Ống qua các điểm. kin: vòng khép kín. det: ép dẹt hai trục mặt cắt (trục thứ hai gần với len_)."""
    D = np.asarray(diem, float)
    m = len(D)
    if kin:
        t = np.roll(D, -1, 0) - np.roll(D, 1, 0)
    else:
        t = np.gradient(D, axis=0)
    t = chuan(t)
    L = np.broadcast_to(np.asarray(len_, float), D.shape)
    if (np.abs(np.sum(t * L, 1)) > .98).any():  # ống chạy song song với len_ thì đổi hướng tham chiếu
        L = np.broadcast_to((0., 1, 0) if abs(t[0, 1]) < .9 else (1., 0, 0), D.shape)
    u = chuan(np.cross(t, L))
    w = np.cross(u, t)
    g = np.arange(n) * 2 * np.pi / n + np.pi / n
    r = np.broadcast_to(r, m)[:, None, None]
    c, s = np.cos(g)[None, :, None], np.sin(g)[None, :, None]
    P = D[:, None] + (u[:, None] * c * det[0] + w[:, None] * s * det[1]) * r
    N = u[:, None] * c / det[0] + w[:, None] * s / det[1]
    T = []
    for i in range(m if kin else m - 1):
        for j in range(n):
            a, b = i * n + j, i * n + (j + 1) % n
            c_, d = ((i + 1) % m) * n + j, ((i + 1) % m) * n + (j + 1) % n
            T += [[a, b, d], [a, d, c_]]
    P, N, T = P.reshape(-1, 3), chuan(N.reshape(-1, 3)), np.array(T)
    a, b, c_ = P[T[0]]
    if np.cross(b - a, c_ - a) @ N[T[0]].sum(0) < 0:
        T = T[:, ::-1]
    if nap and not kin:
        for i, h in ((0, -1), (m - 1, 1)):
            k = len(P)
            P = np.vstack([P, P[i * n:(i + 1) * n]])
            N = np.vstack([N, np.repeat(t[i][None] * h, n, 0)])
            q = np.array([[k, k + j, k + j + 1] for j in range(1, n - 1)])
            a, b, c_ = P[q[0]]
            T = np.vstack([T, q if np.cross(b - a, c_ - a) @ (t[i] * h) > 0 else q[:, ::-1]])
    return P, T, N


def tien(ho_so, n=24, truc="z", tam=(0, 0, 0), gay=50):
    """Khối tròn xoay từ [(bán kính, cao)]. Góc gãy hơn `gay` độ thì để cạnh sắc."""
    H = np.asarray(ho_so, float)
    d = np.diff(H, axis=0)
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    ph = np.c_[d[:, 1], -d[:, 0]]
    R, M = [], []
    for i in range(len(H)):
        if 0 < i < len(H) - 1 and ph[i - 1] @ ph[i] < np.cos(np.radians(gay)):
            R += [H[i], H[i]]
            M += [ph[i - 1], ph[i]]
        else:
            R.append(H[i])
            M.append(ph[min(i, len(ph) - 1)] if i == 0 else ph[i - 1] if i == len(H) - 1 else ph[i - 1] + ph[i])
    R, M = np.array(R), np.array(M)
    g = np.arange(n) * 2 * np.pi / n
    P = np.stack([R[:, :1] * np.cos(g), R[:, :1] * np.sin(g), np.repeat(R[:, 1:], n, 1)], -1).reshape(-1, 3)
    N = np.stack([M[:, :1] * np.cos(g), M[:, :1] * np.sin(g), np.repeat(M[:, 1:], n, 1)], -1).reshape(-1, 3)
    T = []
    for i in range(len(R) - 1):
        if np.allclose(R[i], R[i + 1]):
            continue
        for j in range(n):
            a, b = i * n + j, i * n + (j + 1) % n
            T += [[a, b, b + n], [a, b + n, a + n]]
    T = np.array(T)
    a, b, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]
    T = T[np.linalg.norm(np.cross(b - a, c - a), axis=1) > 1e-10]
    if truc == "x":
        P, N = P[:, [2, 0, 1]], N[:, [2, 0, 1]]
    elif truc == "y":
        P, N = P[:, [1, 2, 0]], N[:, [1, 2, 0]]
    return P + np.asarray(tam), T, chuan(N)


def nghieng(P, N, do, truc, tam=(0, 0, 0)):
    """Xoay quanh một trục đi qua tam."""
    a, (i, j) = np.radians(do), {"x": (1, 2), "y": (2, 0), "z": (0, 1)}[truc]
    R = np.eye(3)
    R[i, i] = R[j, j] = np.cos(a)
    R[i, j], R[j, i] = -np.sin(a), np.sin(a)
    return (P - tam) @ R.T + tam, N @ R.T
