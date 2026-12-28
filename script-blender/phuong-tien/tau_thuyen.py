"""Ghe, thuyền, tàu Việt Nam. Mũi nhìn về -y, mặt nước ở z = 0. Số hiệu trên tàu là số bịa."""
import numpy as np
import nen
from khung_xe import W, bpy, vt
from nen import (Dan, Gom, buoc, cat, cau, chuan, cong, da_giac, dai, giao, hop, hop_bo, hop_lai, luoi_chu, mat_luoi, nghieng, nhuom, ong, que, tam_chu, tam_day, them_xoay, tien, tru, vien)

rng = np.random.default_rng(26)
nen.MAU |= {
    "van-1": ("#8a6240", .72, 0), "van-2": ("#7a5436", .74, 0), "van-3": ("#9a7049", .70, 0), "van-4": ("#6c4930", .76, 0), "van-cu": ("#a18b6d", .82, 0),
    "tre-sang": ("#c4a869", .66, 0), "tre-sam": ("#94753f", .72, 0), "dau-rai": ("#4b3626", .5, 0), "la-dua": ("#a78a57", .88, 0), "la-dua-sam": ("#86693f", .9, 0),
    "ghe-xanh-la": ("#3f7356", .6, 0), "ghe-xanh": ("#1e6aa8", .5, 0), "ghe-do": ("#ad2c20", .55, 0), "ghe-lam": ("#2b9aa8", .55, 0), "ghe-vang": ("#e2b13a", .55, 0), "ghe-day": ("#59271f", .8, 0), "ghe-trang": ("#e9e8e0", .5, 0),
    "dua-hau": ("#2c5a2b", .4, 0), "dua-hau-2": ("#86a653", .4, 0), "bi-do": ("#d9791d", .5, 0), "khom": ("#c8872b", .7, 0), "la-khom": ("#5b7f42", .7, 0), "cai": ("#9cc25e", .6, 0), "cam": ("#ee8a1c", .5, 0), "ca-chua": ("#c9301c", .35, 0), "xoai": ("#e0b43a", .45, 0), "chuoi": ("#e4c23c", .5, 0),
    "dat-nung": ("#a4522f", .85, 0), "luoi-ca": ("#2f8f7a", .95, 0), "phao-cam": ("#e8651f", .5, 0), "ca-bac": ("#a9b6bd", .3, .4), "buom-nau": ("#8e3d22", .9, 0), "buom-sam": ("#6d2c1a", .9, 0), "boong": ("#4f7a63", .75, 0), "boong-do": ("#8a3a2c", .75, 0),
}
VAN = ("van-1", "van-2", "van-3", "van-4")


# ===== đồ nghề của tàu thuyền =====
def hai(g, q):
    """Thêm mọi mảnh của q vào g ở cả hai bên."""
    n = dau = 0
    for P, T, N, uv in zip(q.P, q.T, q.N, q.uv):
        g.hai_ben(q.vl[q.M[dau]], P, T - n, N)
        n, dau = n + len(P), dau + len(T)


class Vo:
    """Vỏ thuyền đối xứng. tram: [(y, nửa rộng, z đáy, z mép, độ vuông)] từ mũi (âm) tới lái. nga: mũi, lái ngả ra ở phía trên."""

    def __init__(self, tram, muot=.5, nga=(0, 0), doan=(.22, .15)):
        T = np.array(tram, float)
        self.y0, self.y1 = T[0, 0], T[-1, 0]
        self.f = [cong(np.c_[T[:, 0], T[:, i]], muot) for i in range(1, 5)]
        self.nga, L = nga, self.y1 - self.y0
        self.doan = (self.y0 + doan[0] * L, self.y1 - doan[1] * L)

    def so(self, y):
        w, a, b, n = (f(y) for f in self.f)
        return np.maximum(w, .012), a, b, n

    def dich(self, y, h):
        """Độ ngả của mũi và lái ở độ cao h (0 đáy, 1 mép)."""
        a = np.clip((self.doan[0] - y) / (self.doan[0] - self.y0), 0, 1) ** 1.5
        b = np.clip((y - self.doan[1]) / (self.y1 - self.doan[1]), 0, 1) ** 1.5
        return -self.nga[0] * a * h + self.nga[1] * b * h

    def rong(self, y, z):
        """Nửa rộng của vỏ tại (y, z)."""
        w, a, b, n = self.so(y)
        s = np.clip((b - z) / (b - a), 0, 1) ** (n / 2)
        return w * np.sqrt(np.clip(1 - s * s, 0, 1)) ** (2 / n)

    def mep(self, y):
        return self.so(y)[2]

    def mat(self, Y, u, lui=0.0):
        """Lưới điểm bên +x. u: 0 mép trên, 1 sống đáy, chia theo độ dài cung."""
        ra = []
        th = np.linspace(0, np.pi / 2, 60)
        for y in Y:
            w, a, b, n = self.so(y)
            x, z = np.cos(th) ** (2 / n) * w, b - np.sin(th) ** (2 / n) * (b - a)
            x[-1] = 0
            c = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(z)))]
            k = np.asarray(u) * c[-1]
            X, Z = np.interp(k, c, x), np.interp(k, c, z)
            if lui:
                tx, tz = np.interp(k, c, np.gradient(x, c)), np.interp(k, c, np.gradient(z, c))
                X, Z = np.maximum(X + tz * lui, 0), Z - tx * lui
            ra.append(np.c_[X, y + self.dich(y, np.clip((Z - a) / (b - a), 0, 1)), Z])
        return np.array(ra)

    def tram_y(self, n=40):
        """Các trạm dọc, dày ở hai đầu."""
        t = np.linspace(-1, 1, n)
        t = np.sign(t) * (1 - (1 - np.abs(t)) ** 1.5) * .6 + t * .4
        return (self.y0 + self.y1) / 2 + t * (self.y1 - self.y0) / 2

    def ve(self, g, son, K=9, n=40, trong="van-3", day=.05, khe=.0025, goi=.006, chia=2):
        """Ván vỏ K lườn mỗi bên. son(j, K) -> tên vật liệu. day: bề dày thành; None: không có lòng."""
        Y, q = self.tram_y(n), Gom()
        for j in range(K):
            a, b = j / K + (khe if j else 0), (j + 1) / K - (khe if j < K - 1 else 0)
            u = np.linspace(a, b, chia + 1)
            P = self.mat(Y, u)
            if goi:  # ván hơi phồng giữa, mép ván bẻ vào tạo rãnh
                P1 = self.mat(Y, [a + .0015, b - .0015], .012)
                P = np.concatenate([P1[:, :1], P, P1[:, 1:]], 1)
            v = son(j, K) if callable(son) else son
            mat_luoi(q, v, P)
        if day:
            for j in range(6):
                mat_luoi(q, trong if isinstance(trong, str) else trong[j % len(trong)], self.mat(Y, np.linspace(j / 6, (j + 1) / 6, 3), -day * -1), lat=True)
        hai(g, q)

    def bit(self, g, vl, y, day=.05, n=2):
        """Tấm bịt ngang ở đầu y (mũi vuông, đuôi vuông)."""
        P = self.mat([y], np.linspace(0, 1, 14))[0]
        P = np.vstack([P, (P * [-1, 1, 1])[-2::-1]])
        s = -1 if y < 0 else 1
        for d, h in ((0, s), (-s * day, -s)):
            c = P.mean(0) * [0, 1, 1] + [0, d, 0]
            V = np.vstack([P + [0, d, 0], c])
            m = len(P)
            T = np.array([[m, i, (i + 1) % m] for i in range(m)])
            A, B, C = V[T[3]]
            g.them(vl, V, T if np.cross(B - A, C - A)[1] * h > 0 else T[:, ::-1], np.tile([0., h, 0], (m + 1, 1)))

    def be(self, g, vl, z=0.0, r=.035, det=(1, 1), n=36, lui=0.0, y0=None, y1=None):
        """Nẹp be chạy dọc, cách mép z mét."""
        Y = self.tram_y(n)
        Y = Y[(Y >= (self.y0 if y0 is None else y0)) & (Y <= (self.y1 if y1 is None else y1))]
        w, a, b, _ = self.so(Y)
        Z = b + z
        X = np.array([self.rong(y, min(q, t)) for y, q, t in zip(Y, Z, b)]) - lui
        g.hai_ben(vl, *ong(np.c_[X, Y + self.dich(Y, (Z - a) / (b - a)), Z], r, 7, det=det))

    def san(self, g, z, y0, y1, buoc_=.2, vl=VAN, day=.03, ho=.006, lui=.05):
        """Sàn ván ngang ở cao độ z (số hoặc hàm)."""
        f = z if callable(z) else (lambda y: z)
        for y in np.arange(y0 + buoc_ / 2, y1, buoc_):
            zz = float(f(y))
            w = min(self.rong(y - buoc_ / 2, zz), self.rong(y + buoc_ / 2, zz)) - lui
            if w > .04:
                g.them(vl[rng.integers(len(vl))] if not isinstance(vl, str) else vl, *hop_bo(0, y, zz - day, 2 * w, buoc_ - ho, day, .006))

    def suon(self, g, Y, vl="van-2", r=.028, z=None, day=.05):
        """Cong ghe: sườn uốn theo lòng thuyền."""
        for y in Y:
            P = self.mat([y], np.linspace(.03, 1, 9), day + r * .6)[0]
            P = np.vstack([P, (P * [-1, 1, 1])[-2::-1]])
            g.them(vl, *ong(P, r, 5, len_=(0, 1, 0)))


def mat_ghe(d, y, z, r, vien_="ghe-do", dai=1.75, nghieng_=0.0):
    """Cặp mắt vẽ hai bên mũi ghe."""
    a = np.arange(28) * 2 * np.pi / 28
    for p, s in (("trai", 1), ("phai", -1)):
        def e(k, kx=dai, nhon=1.35):
            x, v = np.cos(a), np.sin(a)
            v = np.sign(v) * np.abs(v) ** nhon
            c, n = np.cos(nghieng_), np.sin(nghieng_) * s
            P = np.c_[x * r * kx * k, v * r * k]
            return P @ np.array([[c, n], [-n, c]])
        d.da_giac(vien_, e(1.28, dai * .93), (y, z), p, .004)
        d.da_giac("chu-trang", e(1.0), (y, z), p, .007)
        d.da_giac("chu-den", e(.66, 1, 1), (y, z), p, .010)
        d.da_giac("chu-trang", e(.18, 1, 1) + [-.2 * r * s, .25 * r], (y, z), p, .013)


def co_vn(g, goc, rong=.9, cao=.6, song=.05, huong_=(0, 1, 0)):
    """Lá cờ đỏ sao vàng bay về phía huong_, goc: góc trên sát cán."""
    h = chuan(np.array([huong_], float))[0]
    ben = np.cross(h, [0, 0, 1.])
    f = lambda u, v: np.asarray(goc) + h * (u * rong)[..., None] - np.array([0, 0, 1.]) * (v * cao + .10 * cao * u * u)[..., None] + ben * (song * np.sin(u * 7 + v * 1.2) * np.minimum(1, u * 3))[..., None]
    u, v = np.meshgrid(np.linspace(0, 1, 15), np.linspace(0, 1, 5), indexing="ij")
    P = f(u, v)
    mat_luoi(g, "ghe-do", P, .004)
    a = np.pi / 2 + np.arange(10) * np.pi / 5
    k = np.where(np.arange(10) % 2, .115, .30)
    S = np.vstack([[[.5, .5]], np.c_[.5 + k * np.cos(a) * cao / rong, .5 - k * np.sin(a)]])
    Q = f(S[:, 0], S[:, 1])
    T = np.array([[0, 1 + i, 1 + (i + 1) % 10] for i in range(10)])
    n = np.cross(Q[T[0][1]] - Q[0], Q[T[0][2]] - Q[0])
    n = n / np.linalg.norm(n)
    for s in (1, -1):
        g.them("chu-vang", Q + n * s * .008, T[:, ::s], np.tile(n * s, (11, 1)))


def day_ong(g, vl, *diem, r=.008, vong=0.0, n=7):
    """Dây căng giữa hai điểm, võng xuống `vong` mét."""
    for a, b in zip(diem, diem[1:]):
        t = np.linspace(0, 1, n if vong else 2)[:, None]
        g.them(vl, *ong(np.asarray(a, float) * (1 - t) + np.asarray(b, float) * t - [0, 0, 1] * (4 * vong * t * (1 - t)), r, 4, nap=False))


def cuon_day(g, x, y, z, R=.18, r=.018, vong=5, vl="day"):
    t = np.linspace(0, vong * 2 * np.pi, vong * 14)
    k = R - .25 * R * np.abs(np.sin(t / (4 * np.pi) * 2.1))
    g.them(vl, *ong(np.c_[x + k * np.cos(t), y + k * np.sin(t), z + r + t / (2 * np.pi) * r * 1.3], r, 5))


def lop_xe(g, x, y, z, s=1, R=.24, r=.075):
    """Lốp xe cũ treo hông làm đệm va, có dây buộc."""
    a = np.arange(18) * np.pi / 9
    g.them("lop", *ong(np.c_[np.full(18, x), y + (R - r) * np.cos(a), z + (R - r) * np.sin(a)], r, 7, kin=True, len_=(1, 0, 0)))


def tron_qua(vl, c, r, cao=1.0, n=10, m=6, vl2=None, nghieng_=None):
    """Quả tròn: danh sách (vật liệu, P, T, N); vl2: sọc dọc xen kẽ như dưa hấu, bí."""
    t = np.linspace(0, np.pi, m)
    P, T, N = tien([(r * np.sin(q) if 0 < i < m - 1 else 0, -r * cao * np.cos(q)) for i, q in enumerate(t)], n, "z", gay=80)
    if nghieng_ is not None:
        P, N = nghieng(P, N, nghieng_[0], "x")
        P, N = nghieng(P, N, nghieng_[1], "z")
    P = P + np.asarray(c)
    if not vl2:
        return [(vl, P, T, N)]
    k = (T.min(1) % n) if True else 0
    k = np.array([np.bincount(f % n, minlength=n).argmax() for f in T])
    return [(v, P, T[k % 2 == i], N) for i, v in enumerate((vl, vl2)) if (k % 2 == i).any()]


def them_qua(g, *a, **k):
    for q in tron_qua(*a, **k):
        g.them(*q)


def khom(g, c, r=.075, ngua=None):
    """Trái khóm (dứa) có chùm lá."""
    ngua = ngua or (float(rng.uniform(-70, 70)), float(rng.uniform(0, 360)))
    q = Gom()
    q.them("khom", *tien([(0, -r * 1.35), (r * .75, -r * 1.2), (r, -r * .4), (r * .98, r * .5), (r * .62, r * 1.25), (0, r * 1.35)], 9, "z", gay=80))
    for i in range(6):
        a = i * np.pi / 3
        q.them("la-khom", *ong([(.2 * r * np.cos(a), .2 * r * np.sin(a), r * 1.2), (.45 * r * np.cos(a), .45 * r * np.sin(a), r * 2.0), (1.0 * r * np.cos(a), 1.0 * r * np.sin(a), r * 2.7)], [r * .22, r * .18, .001], 4, nap=False))
    q.P, q.N = zip(*[nghieng(P, N, ngua[0], "x") for P, N in zip(q.P, q.N)])
    g.them_gom(q, ngua[1], c)


def ro_tre(g, x, y, z, r=.30, cao=.28, vl="tre", vl2="tre-sam"):
    """Rổ tre đan: thân loe, nan dọc, vành quấn."""
    n = 32
    a = np.arange(n + 1) * 2 * np.pi / n
    for i, (t0, t1) in enumerate(zip(np.linspace(0, 1, 6), np.linspace(0, 1, 6)[1:])):
        R = lambda t: r * (.72 + .28 * t ** .7)
        k = .006 * np.cos(np.arange(n + 1) * np.pi + i * np.pi)
        P = np.stack([np.c_[x + (R(t) + k) * np.cos(a), y + (R(t) + k) * np.sin(a), np.full(n + 1, z + t * cao)] for t in (t1 - .02, t0)], 1)
        mat_luoi(g, vl if i % 2 else vl2, P, .008, lat=False)
    g.them(vl2, *tien([(0, z + .012), (r * .72, z + .012), (r * .72, z), (0, z)][::-1], 16, "z", (x, y, 0)))
    for h, q in ((cao, .016), (cao - .03, .011)):
        g.them(vl, *ong(np.c_[x + r * 1.01 * np.cos(a[:-1]), y + r * 1.01 * np.sin(a[:-1]), np.full(n, z + h)], q, 6, kin=True))


def dong_qua(g, x, y, z, R, loai, r, so):
    """Đống quả vun ngọn trong vòng bán kính R, đáy ở z."""
    h = R * .75
    i = np.arange(so)
    k = np.sqrt((i + .5) / so) * (R - r * .6)
    a = i * 2.39996
    for q, t in zip(k, a):
        c = np.array([x + q * np.cos(t), y + q * np.sin(t), z + r * .6 + h * max(0, 1 - (q / R) ** 2) * .6])
        s = r * rng.uniform(.88, 1.12)
        if loai == "khom":
            khom(g, c, s)
        elif loai == "dua-hau":
            them_qua(g, "dua-hau", c, s, 1.25, 12, 6, "dua-hau-2", (rng.uniform(50, 100), rng.uniform(0, 360)))
        elif loai == "bi-do":
            them_qua(g, "bi-do", c, s, .68, 10, 6, None, (rng.uniform(-20, 20), 0))
            g.them("la-khom", *ong([c + [0, 0, s * .55], c + [.02, 0, s * .95]], [s * .13, s * .09], 5))
        else:
            them_qua(g, loai, c, s, 1.0 if loai != "xoai" else 1.35, 8, 5, None, (rng.uniform(0, 90), rng.uniform(0, 360)))


def lu_nuoc(g, x, y, z, r=.24, cao=.5, vl="dat-nung"):
    g.them(vl, *tien([(0, z), (r * .6, z), (r * .95, z + cao * .35), (r, z + cao * .58), (r * .72, z + cao * .86), (r * .62, z + cao * .92), (r * .70, z + cao), (r * .58, z + cao), (r * .5, z + cao * .9), (0, z + cao * .88)], 18, "z", (x, y, 0)))


def lan_can(g, vl, D, cao=.9, coc=1.0, thanh=(1.0, .55), r=.018, kin=False, r2=None):
    """Lan can theo đường gấp khúc D (điểm chân)."""
    D = [np.asarray(d, float) for d in D]
    if kin:
        D.append(D[0])
    for t in thanh:
        for a, b in zip(D, D[1:]):
            g.them(vl, *ong([a + [0, 0, cao * t], b + [0, 0, cao * t]], r if t == max(thanh) else r2 or r * .7, 6))
    for a, b in zip(D, D[1:]):
        m = max(1, round(np.linalg.norm(b - a) / coc))
        for i in range(m):
            p = a + (b - a) * i / m
            g.them(vl, *ong([p, p + [0, 0, cao]], r, 6))
    if not kin:
        g.them(vl, *ong([D[-1], D[-1] + [0, 0, cao]], r, 6))


def cua_so(g, x, y, z, w, h, phia, khung="ghe-trang", kinh="den-bong", day=.03, song=0, o=.045):
    """Ô cửa sổ gắn lên tường: khung và kính sẫm bóng. (x, y, z) là tâm trên mặt tường."""
    i = 0 if phia in ("truoc", "sau") else 1
    s = {"truoc": (0, -1), "sau": (0, 1), "trai": (1, 0), "phai": (-1, 0)}[phia]
    B = lambda vl, u, v, a, b, d: g.them(vl, *(hop_bo(x + u, y + s[1] * d / 2, z + v - b / 2, a, d, b, .006) if i == 0 else hop_bo(x + s[0] * d / 2, y + u, z + v - b / 2, d, a, b, .006)))
    B(kinh, 0, 0, w, h, day * .4)
    for q in (-1, 1):
        B(khung, 0, q * (h / 2), w + o * 2, o, day), B(khung, q * (w / 2), 0, o, h + o, day)
    for k in range(song):
        B(khung, -w / 2 + w * (k + 1) / (song + 1), 0, o * .6, h, day * .8)


def phao_tron(g, x, y, z, phia="trai", R=.36, r=.075):
    """Phao cứu sinh cam trắng treo tường."""
    a = np.arange(24) * np.pi / 12
    P = np.c_[np.zeros(24), (R - r) * np.cos(a), (R - r) * np.sin(a)]
    if phia in ("truoc", "sau"):
        P = P[:, [1, 0, 2]]
    for k in range(4):
        i = [(k * 6 + j) % 24 for j in range(5)]
        g.them("phao-cam", *ong(P[i] + [x, y, z], r, 8)), g.them("ghe-trang", *ong(P[[(k * 6 + 4 + j) % 24 for j in range(3)]] + [x, y, z], r * 1.04, 8))


def cheo(g, a, b, vl="van-3", rong=.13, dai=.8):
    """Mái chèo từ tay cầm a tới đầu bơi b."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = (b - a) / np.linalg.norm(b - a)
    g.them(vl, *ong([a, b - d * dai], .020, 8))
    g.them(vl, *ong([b - d * dai * 1.1, b - d * dai * .8, b - d * dai * .3, b], [.022, rong * .42, rong * .5, rong * .38], 8, det=(1, .16)))
    g.them(vl, *ong([a - np.cross(d, [0, 0, 1]) * .07, a + np.cross(d, [0, 0, 1]) * .07], .016, 6))


def may_duoi_tom(g, x, y, z):
    """Máy đuôi tôm: máy nổ trên giá xoay, láp dài chân vịt chúc xuống nước."""
    g.them("sat", *ong([(x, y, z - .30), (x, y, z + .02)], .03, 8))
    g.them("ghe-do", *hop_bo(x, y + .02, z + .02, .30, .36, .24, .04)), g.them("bac", *hop_bo(x, y - .06, z + .26, .20, .20, .10, .03))
    g.them("ghe-xanh", *hop_bo(x + .02, y + .10, z + .26, .24, .18, .14, .05))
    P, T, N = tien([(0, 0), (.13, 0), (.14, .03), (.12, .06), (0, .06)], 18, "x", (x + .15, y, z + .15))
    g.them("nhua", P, T, N)
    g.them("gi", *ong([(x - .15, y, z + .22), (x - .24, y + .02, z + .24), (x - .24, y + .03, z + .46)], .025, 7))
    g.them("sat", *ong([(x, y + .2, z + .12), (x, y + 1.75, z - .78)], .022, 7))
    for i in range(3):
        a = i * 2.094
        them_xoay(g, "dong", ong([(0, 0, 0), (.10 * np.cos(a), .02, .10 * np.sin(a))], [.02, .035], 5, det=(1, .3)), 0, dich=(x, y + 1.76, z - .785))
    g.them("sat", *ong([(x, y - .18, z + .18), (x, y - .85, z + .42)], .016, 7)), g.them("nhua", *ong([(x, y - .72, z + .373), (x, y - .90, z + .438)], .022, 7))


# ===== ghe hàng chợ nổi =====
def ghe_hang(vl):
    """Ghe hàng chợ nổi Cái Răng: vỏ gỗ sơn xanh, mũi đỏ có mắt, mui lá dừa nước, cây bẹo treo hàng mẫu, trái cây vun đống."""
    g = Gom()
    v = Vo([(-4.0, .30, .42, 1.32, 2.5), (-3.3, .74, .10, 1.06, 2.7), (-2.4, 1.05, -.12, .90, 3.0), (0, 1.30, -.27, .78, 3.3), (2.2, 1.12, -.16, .84, 3.1), (3.3, .80, .10, .98, 2.8), (3.9, .48, .34, 1.14, 2.6)], .45, (.18, .08))
    v.ve(g, lambda j, K: "ghe-do" if j == 0 else "ghe-xanh-la", 10, 44, VAN[:3], .055)
    v.bit(g, "ghe-do", v.y0), v.bit(g, "ghe-do", v.y1)
    nhuom(g, [lambda x, y, z, *_: z - .06], "ghe-day", ("ghe-xanh-la",))
    nhuom(g, [lambda x, y, z, *_: y + 3.05 - .25 * z], "ghe-do", ("ghe-xanh-la",))
    v.be(g, "van-4", .0, .045, (1, 1), 40), v.be(g, "ghe-vang", -.16, .018)
    v.suon(g, np.arange(-3.4, 3.5, .52), "van-2", .03)
    # sống mũi
    g.them("van-4", *ong([(0, -3.99, .40), (0, -4.10, .85), (0, -4.20, 1.40)], .055, 8, det=(1.3, 1)))
    # sàn: mũi, khoang giữa, sàn lái
    v.san(g, lambda y: .92 + .10 * np.clip((-3.1 - y), 0, 1), -3.85, -3.0, .17)
    v.san(g, .42, -3.0, 2.45, .2), v.san(g, .40, 2.45, 3.75, .18)
    for y in (-3.0, 2.45):
        w = v.rong(y, .7) - .04
        g.them("van-2", *hop_bo(0, y, .40, 2 * w, .05, .46 if y < 0 else .22, .01))
    # mui: khung tre uốn, ba lớp lá chằm
    a = np.linspace(0, np.pi, 19)
    vom = lambda y, k=0.0: np.c_[-np.cos(a) * (1.17 + k), np.full(19, y), .74 + np.sin(a) ** .82 * (1.32 + k)]
    lop = [(-.10, 1.02), (.78, 1.86), (1.62, 2.62)]
    for i, (y0, y1) in enumerate(lop):
        n = 10
        k0 = .045 - .012 * i
        P = np.array([vom(y0 + (y1 - y0) * j / n, k0 + (.014 if j % 2 else 0)) for j in range(n + 1)])
        mat_luoi(g, ("la-dua", "la-dua-sam", "la-dua")[i], P, .022, vl2="la-dua-sam", lat=False)
        for j in range(4):  # nẹp tre ép lá
            g.them("tre", *ong(vom(y0 + (y1 - y0) * (j + .5) / 4, k0 + .024), .011, 5, len_=(0, 1, 0)))
    for y in (-.10, .55, 1.25, 1.95, 2.62):
        g.them("tre-sam", *ong(vom(y, .005), .022, 6, len_=(0, 1, 0)))
    for i in range(1, 18, 2):  # thanh dọc trong mui
        q = vom(0)[i]
        g.them("tre", *ong([(q[0] * .985, -.12, q[2] - .012), (q[0] * .985, 2.64, q[2] - .012)], .012, 5))
    # hàng: đống khóm, dưa hấu, bí, rổ cam, xoài, cà chua, cải
    for x, y, R, loai, r, so in ((-.52, -2.45, .36, "bi-do", .16, 9), (.42, -2.42, .42, "dua-hau", .15, 12), (-.55, -1.55, .46, "khom", .085, 26), (.52, -1.52, .48, "dua-hau", .155, 14)):
        dong_qua(g, x, y, .42, R, loai, r, so)
    for x, y, loai, r, so in ((-.72, -.72, "cam", .055, 30), (0, -.68, "xoai", .055, 30), (.70, -.72, "ca-chua", .048, 34), (.02, -2.02, "cai", .10, 9)):
        ro_tre(g, x, y, .42, .32, .26)
        g.them("van-2", *tien([(0, .60), (.27, .60)][::-1], 14, "z", (x, y, 0)))
        dong_qua(g, x, y, .60, .27, loai, r, so)
    # cây bẹo: sào tre treo hàng mẫu
    s = np.array([(0, -3.35, .5), (.02, -3.38, 2.0), (.05, -3.44, 3.4), (.12, -3.55, 4.95)])
    g.them("tre", *ong(s, [.045, .040, .032, .018], 9))
    for z in np.arange(.9, 4.8, .42):
        t = np.interp(z, s[:, 2], [.045, .040, .032, .018])
        c = [np.interp(z, s[:, 2], s[:, i]) for i in (0, 1)]
        g.them("tre-sam", *tien([(t, z - .012), (t * 1.18, z), (t, z + .012)], 9, "z", (*c, 0)))
    for z, loai in ((4.62, "khom"), (4.12, "bi-do"), (3.60, "cai"), (3.12, "dua-hau"), (2.62, "chuoi"), (2.12, "cam")):
        c = np.array([np.interp(z, s[:, 2], s[:, 0]) + .17, np.interp(z, s[:, 2], s[:, 1]) - .04, z - .16])
        day_ong(g, "day", (c[0] - .17, c[1] + .04, z + .04), c + [0, 0, .08], r=.006)
        if loai == "khom":
            for i in range(3):
                khom(g, c + [.07 * np.cos(i * 2.1), .07 * np.sin(i * 2.1), -.05 * i], .075, (165 + 10 * i, 120 * i))
        elif loai == "bi-do":
            them_qua(g, "bi-do", c, .16, .75, 12, 6)
        elif loai == "dua-hau":
            them_qua(g, "dua-hau", c - [0, 0, .06], .135, 1.25, 12, 6, "dua-hau-2")
        elif loai == "chuoi":
            for i in range(14):
                b, h = i * .9, -.05 * (i // 5)
                e = np.array([np.cos(b), np.sin(b), 0])
                g.them("chuoi", *ong([c + [0, 0, h], c + e * .08 + [0, 0, h - .03], c + e * .12 + [0, 0, h + .05]], [.014, .022, .008], 5))
        else:
            for i in range(5 if loai == "cam" else 1):
                them_qua(g, loai, c + ([.06 * np.cos(i * 1.4), .06 * np.sin(i * 1.4), -.05 * i] if loai == "cam" else [0, 0, 0]), .058 if loai == "cam" else .14, .9, 9, 6)
    # sinh hoạt trên ghe: lu nước, bếp đất, võng, đèn dầu, dây phơi, chậu bông
    lu_nuoc(g, -.62, 2.15, .42, .22, .46), lu_nuoc(g, -.60, 1.68, .42, .19, .38)
    g.them("dat-nung", *tien([(.15, .42), (.17, .60), (.13, .60), (.11, .50), (0, .50)], 14, "z", (.62, 2.1, 0)))
    g.them("nhom", *tien([(0, .61), (.11, .61), (.14, .64), (.14, .76), (.15, .765), (.13, .765), (.12, .72), (0, .72)], 16, "z", (.62, 2.1, 0)))
    for y0, y1 in ((.15, 1.45),):
        t = np.linspace(0, 1, 13)
        P = np.array([np.c_[.45 + np.linspace(-1, 1, 7) * .30 * np.sin(np.pi * q) ** .5, np.full(7, y0 + (y1 - y0) * q), 1.75 - .75 * np.sin(np.pi * q) + .22 * np.linspace(-1, 1, 7) ** 2 * np.sin(np.pi * q)] for q in t])
        mat_luoi(g, "vai-xanh", P, .006)
        day_ong(g, "day", (.45, y0 + .01, 1.75), (.45, -.08, 1.98)), day_ong(g, "day", (.45, y1 - .01, 1.75), (.45, 1.96, 1.98))
    g.them("nhom", *tien([(0, 1.62), (.05, 1.62), (.055, 1.66), (.02, 1.68)], 10, "z", (-.35, -.05, 0))), g.them("den-am", *tien([(.02, 1.68), (.045, 1.72), (.035, 1.80), (.02, 1.83), (0, 1.83)], 10, "z", (-.35, -.05, 0))), day_ong(g, "sat", (-.35, -.05, 1.83), (-.35, -.05, 2.03), r=.004)
    for x, c in ((-.38, "son-hong"), (.38, "ghe-vang")):
        g.them("dat-nung", *tien([(0, .90), (.07, .90), (.10, 1.06), (.085, 1.06), (.08, 1.03), (0, 1.03)], 12, "z", (x, -3.18, 0)))
        for i in range(10):
            e = np.array([np.cos(i * 2.4), np.sin(i * 2.4)]) * (.03 + .012 * i)
            p = np.array([x + e[0], -3.18 + e[1], 1.16 + .10 * np.cos(i)])
            g.them("la", *ong([(x, -3.18, 1.03), p], .006, 4)), them_qua(g, c if i % 2 else "la", p, .035, .8, 6, 4)
    cuon_day(g, -.05, -3.62, .95, .15)
    for y in (-2.0, .2, 1.8):  # lốp đệm hông
        for s in (-1, 1):
            z = .36
            lop_xe(g, s * (v.rong(y, z) + .08), y, z, s)
            day_ong(g, "day", (s * (v.rong(y, z) + .10), y, z + .2), (s * (v.rong(y, .7) + .06), y, v.mep(y) + .03), r=.010)
    may_duoi_tom(g, .42, 3.62, 1.22)
    cheo(g, (-.95, -1.2, .92), (-.82, 2.9, .98))
    d = Dan(g)
    mat_ghe(d, -3.30, .72, .15, "chu-trang", nghieng_=.12)
    for p in ("trai", "phai"):
        d.chu("chu-trang", "CẦN THƠ 26-113", (2.60, .50), .10, p, 1.1)
    return [g.ra("ghe-hang", vl)]


# ===== thuyền thúng =====
def thung(g, R=1.02, z0=-.17, z1=.42, cot=60, hang=13, tam=(0, 0, 0), lat=False, gian=False):
    """Vỏ thúng đan nan tre trét dầu rái. lat: úp ngược. gian: bản thưa cho thúng để trên tàu."""
    q = Gom()
    t = np.linspace(.0, 1, 60)
    r_, z_ = R * np.sin(t * np.pi / 2) ** .62, z0 + (z1 - z0) * (1 - np.cos(t * np.pi / 2) ** .75)
    c = np.r_[0, np.cumsum(np.hypot(np.diff(r_), np.diff(z_)))] / 1
    c /= c[-1]
    rz = lambda k: (np.interp(k, c, r_), np.interp(k, c, z_))
    e = 1e-3
    nr = lambda k: chuan(np.stack([np.interp(k + e, c, z_) - np.interp(k - e, c, z_), -(np.interp(k + e, c, r_) - np.interp(k - e, c, r_)), 0 * np.asarray(k, float)], -1))
    ph = np.arange(cot + 1) * 2 * np.pi / cot

    def diem(k, a, d):
        r, z = rz(k)
        n = nr(np.atleast_1d(k))[0]
        return np.stack([(r + n[0] * d) * np.cos(a), (r + n[0] * d) * np.sin(a), np.full(np.shape(a), z + n[1] * d)], -1)
    K = np.linspace(.20, .985, hang + 1)
    for j in range(hang):  # nan ngang, luồn trên dưới nan đứng
        d = .009 * np.where((np.arange(cot + 1) + j) % 2, 1, -1)
        w = (K[j + 1] - K[j]) * .45
        m = (K[j] + K[j + 1]) / 2
        P = np.stack([diem(m + s * w, ph, d) for s in (1, -1)], 1)
        mat_luoi(q, ("tre", "tre-sam", "tre-sang")[(j * 2) % 3], P, .005, vl2="tre")
    if not gian:
        for i in range(cot):  # nan đứng
            k = np.r_[.12, (K[:-1] + K[1:]) / 2, .99]
            d = np.r_[0, .009 * np.where((i + np.arange(hang)) % 2, -1, 1), 0]
            b = np.pi / cot * .72
            P = np.array([[diem(x, np.array(ph[i] + s * b), y) for s in (-1, 1)] for x, y in zip(k, d)])
            mat_luoi(q, ("tre", "tre-sang", "tre-sam", "tre")[i % 4], P, .005)
    k = np.linspace(0, .98, 10)
    P = np.array([diem(x, ph, 0.0) if x else np.tile([0, 0, z0], (cot + 1, 1)) for x in k])
    mat_luoi(q, "dau-rai", P[:, :], .004, lat=True)
    for z, r, rr in ((z1, R + .004, .026), (z1 - .055, R + .018, .017), (z1 - .055, R - .035, .017)):  # cạp thúng
        a = ph[:-1]
        q.them("tre-sang", *ong(np.c_[r * np.cos(a), r * np.sin(a), np.full(cot, z)], rr, 7, kin=True))
    for i in range(0, cot, 3 if not gian else 6):  # dây cước buộc cạp
        a = ph[i] + .02
        u = np.array([np.cos(a), np.sin(a), 0])
        q.them("ghe-xanh", *ong([u * (R + .045) + [0, 0, z1 - .07], u * (R + .035) + [0, 0, z1 + .02], u * R + [0, 0, z1 + .032], u * (R - .04) + [0, 0, z1 + .01], u * (R - .058) + [0, 0, z1 - .07]], .006, 4))
    if lat:
        q.P, q.N = zip(*[nghieng(P, N, 180, "x") for P, N in zip(q.P, q.N)])
    g.them_gom(q, 0, tam)
    return rz


def thuyen_thung(vl):
    """Thuyền thúng miền Trung: nan tre đan thật, cạp tre buộc cước, mái chèo, lưới, rổ cá, đèn, phao."""
    g = Gom()
    rz = thung(g, 1.02)
    trong = lambda x, y: float(np.interp(np.hypot(x, y), [0, .55, .8, .95], [-.15, -.12, -.03, .14]))
    # đà tre chịu lực trong lòng, ván ngồi
    for a in np.radians([0, 45, 90, 135]):
        t = np.linspace(.04, .98, 15)
        k = np.r_[-t[::-1], t]
        r, z = rz(np.abs(k))
        P = np.c_[np.sign(k) * (r - .03) * np.cos(a), np.sign(k) * (r - .03) * np.sin(a), z + .028]
        g.them("tre-sang", *ong(P, .020, 6, det=(1.3, .7)))
    for i, y in enumerate((.16, .32)):
        w = np.sqrt(.985 ** 2 - (y + .08) ** 2)
        g.them(("van-3", "van-1")[i], *hop_bo(0, y, .235, 2 * w, .15, .035, .008))
    for s in (-1, 1):
        g.them("van-2", *hop_bo(s * .55, .24, -.10, .06, .22, .34, .01))
    cheo(g, (.30, -.95, .86), (-.52, .72, .30), "van-3", .16, .55)
    # lưới chất đống có phao, rổ cá, can nhựa, đèn pin
    f = lambda P: cau(P, (-.32, -.30, -.02), (.40, .34, .20)) + .018 * np.sin(P[:, 0] * 31 + P[:, 2] * 17) * np.sin(P[:, 1] * 29 + P[:, 2] * 23)
    day = lambda P: np.interp(np.hypot(P[:, 0], P[:, 1]), [0, .55, .8, .95], [-.12, -.09, 0, .17]) - P[:, 2]
    g.mem("luoi-ca", lambda P: np.maximum(f(P), day(P)), (-.8, -.75, -.3), (.2, .15, .3), .022, 1800)
    t = np.linspace(0, 5 * np.pi, 50)
    D = np.c_[-.32 + (.34 - .012 * t) * np.cos(t), -.30 + (.29 - .010 * t) * np.sin(t), .06 + .010 * t + .018 * np.sin(5 * t)]
    g.them("ghe-lam", *ong(D, .008, 5))
    for i in range(2, 48, 4):
        P, T, N = tien([(0, -.045), (.024, -.04), (.032, 0), (.024, .04), (0, .045)], 9, "x")
        g.them("phao-cam", *(lambda q: (q[0] + D[i], T, q[1]))(nghieng(P, N, np.degrees(t[i]) + 90, "z")))
    ro_tre(g, .40, -.45, trong(.40, -.45) + .05, .25, .20)
    for i in range(16):
        a, k = i * 2.4, .17 * np.sqrt((i + .5) / 16)
        c, u = np.array([.40 + k * np.cos(a), -.45 + k * np.sin(a), .17 + .02 * (i % 3) - .15 * k]), np.array([np.cos(i * 1.7), np.sin(i * 1.7), .1 * np.sin(i)])
        g.them("ca-bac", *ong([c - u * .11, c - u * .05, c + u * .02, c + u * .07, c + u * .085, c + u * .115], [.003, .022, .026, .008, .010, .024], 6, det=(.45, 1)))
    g.them("ghe-xanh", *hop_bo(.62, .02, .02, .16, .22, .26, .03)), g.them("ghe-trang", *tien([(.025, .28), (.025, .315), (0, .315)], 10, "z", (.62, -.04, 0))), g.them("ghe-xanh", *ong([(.62, .0, .27), (.62, .02, .32), (.62, .07, .32), (.62, .09, .27)], .012, 6))
    cuon_day(g, .10, .62, -.06, .14, .013, 5, "ghe-lam")
    # phao bơm phía mũi, cờ nhỏ
    them_qua(g, "phao-cam", (-.70, .38, .14), .13, 1, 14, 9)
    g.them("nhua", *ong([(-.70, .38, .26), (-.70, .38, .31)], .018, 7))
    g.them("tre", *ong([(-.12, .86, .22), (-.12, .96, .9), (-.12, 1.03, 1.45)], [.014, .012, .008], 6))
    co_vn(g, (-.12, 1.03, 1.43), .36, .24, .025)
    return [g.ra("thuyen-thung", vl)]


# ===== tàu cá =====
def tuong_nha(g, vl, x, y0, y1, z0, z1, t=.05, noc=None):
    """Bốn vách ca-bin."""
    g.them(vl, *hop_bo(0, (y0 + y1) / 2, z0, 2 * x, y1 - y0, z1 - z0, .02))


def tau_ca(vl):
    """Tàu câu mực miền Trung: mũi cao vểnh, vỏ gỗ sơn xanh be đỏ, dàn đèn mực, ca-bin lái, thúng úp trên nóc."""
    g = Gom()
    v = Vo([(-8.0, .25, .30, 3.05, 2.0), (-6.9, 1.05, -.45, 2.62, 2.1), (-5.2, 1.85, -.95, 2.10, 2.4), (-2.5, 2.25, -1.15, 1.66, 2.9), (1.5, 2.32, -1.15, 1.52, 3.2), (5.0, 2.16, -.95, 1.66, 3.2), (7.4, 1.80, -.40, 2.0, 3.0)], .7, (1.15, .30))
    v.ve(g, lambda j, K: "ghe-do" if j < 2 else "ghe-xanh", 13, 50, "ghe-lam", .10, chia=2)
    v.bit(g, "ghe-xanh", v.y1, .10)
    nhuom(g, [lambda x, y, z, *_: z - .10 - .012 * (y / 4) ** 2], "ghe-day", ("ghe-xanh",))
    nhuom(g, dai(lambda y: .10 + .012 * (y / 4) ** 2, lambda y: .20 + .012 * (y / 4) ** 2), "ghe-trang", ("ghe-xanh",))
    v.be(g, "ghe-vang", 0, .075, (1.2, .9), 44), v.be(g, "ghe-trang", -.42, .05, n=44), v.be(g, "van-4", -.95, .06, n=44, y0=-6)
    mui = np.array([(0, -8.02, .22), (0, -8.5, 1.2), (0, -9.0, 2.3), (0, -9.32, 3.35)])
    g.them("ghe-do", *ong(mui, [.12, .12, .12, .10], 9, det=(.9, 1.3)))
    # boong
    zb = lambda y: .86 + .012 * (y - 1) ** 2 * (y < 1)
    v.san(g, zb, -6.6, 7.3, .24, ("van-1", "van-3", "van-cu"), .04, .008, .10)
    v.suon(g, np.arange(-6.2, 7.2, .8), "ghe-xanh", .045, day=.10)
    v.san(g, lambda y: v.mep(y) - .12, -7.75, -6.4, .2, ("van-1", "van-3"), .04, .006, .08)
    w = v.rong(-6.4, 1.9) - .08
    g.them("ghe-lam", *hop_bo(0, -6.38, 1.3, 2 * w, .06, 1.05, .01))
    # ca-bin hai tầng phía sau
    y0, y1, x = 1.9, 6.0, 1.52
    z0, z1, z2 = .88, 2.95, 4.75
    g.them("ghe-trang", *hop_bo(0, (y0 + y1) / 2, z0, 2 * x, y1 - y0, z1 - z0, .04))
    g.them("ghe-lam", *hop_bo(0, (y0 + y1) / 2, z0, 2 * x + .02, y1 - y0 + .02, .62, .03))
    g.them("ghe-do", *hop_bo(0, (y0 + y1) / 2 + .1, z1, 2 * x + .50, y1 - y0 + .6, .09, .03))
    xa, ya, yb = 1.22, 2.2, 4.6
    g.them("ghe-trang", *hop_bo(0, (ya + yb) / 2, z1 + .08, 2 * xa, yb - ya, z2 - z1 - .08, .04)), g.them("ghe-lam", *hop_bo(0, (ya + yb) / 2, z1 + .08, 2 * xa + .02, yb - ya + .02, .55, .03))
    g.them("ghe-do", *hop_bo(0, (ya + yb) / 2 - .1, z2, 2 * xa + .5, yb - ya + .7, .10, .03))
    for i in range(3):
        cua_so(g, -.76 + i * .76, ya - .012, 4.05, .60, .62, "truoc", "van-4")
    for i in range(2):
        cua_so(g, -.72 + i * 1.44, y0 - .012, 2.25, .62, .60, "truoc", "van-4")
    g.them("van-2", *hop_bo(0, y0 - .02, .92, .74, .05, 1.78, .012)), cua_so(g, 0, y0 - .045, 2.25, .40, .46, "truoc", "van-4", day=.02), g.them("bac", *ong([(.27, y0 - .05, 1.70), (.27, y0 - .09, 1.70), (.27, y0 - .09, 1.86), (.27, y0 - .05, 1.86)], .012, 6))
    for s, p in ((1, "trai"), (-1, "phai")):
        for y in (2.65, 3.75, 4.85):
            cua_so(g, s * (x + .012), y, 2.25, .66, .58, p, "van-4", song=1)
        for y in (2.75, 3.65):
            cua_so(g, s * (xa + .012), y, 4.08, .62, .56, p, "van-4")
        phao_tron(g, s * (x + .07), 5.60, 2.15, p, .32, .065)
    lan_can(g, "ghe-trang", [(xa + .42, ya - .3 + 2.4, z1 + .08), (1.70, 6.25, z1 + .08), (-1.70, 6.25, z1 + .08), (-xa - .42, ya - .3 + 2.4, z1 + .08)], .8, .85, r=.022)
    for i in range(7):  # thang lên nóc
        g.them("bac", *ong([(-.22, 6.10, 1.15 + i * .28), (.22, 6.10, 1.15 + i * .28)], .016, 6))
    for s in (-1, 1):
        g.them("bac", *ong([(s * .22, 6.10, .9), (s * .22, 6.10, 3.6)], .02, 6))
    # thúng úp chồng trên nóc sau
    thung(g, 1.0, -.17, .40, 48, 9, (0, 5.45, z1 + .52), True, True), thung(g, .96, -.17, .40, 48, 9, (.03, 5.47, z1 + .72), True, True)
    # cột trước, cần cẩu, cột ăng ten
    g.them("van-3", *ong([(0, -3.0, .8), (0, -3.05, 6.6)], [.11, .06], 10)), g.them("van-2", *ong([(0, -3.0, 1.7), (0, -.2, 4.1)], [.07, .045], 8))
    g.them("ghe-trang", *ong([(0, 3.4, z2 + .1), (0, 3.4, 7.4)], [.055, .03], 8)), g.them("ghe-trang", *ong([(-.7, 3.4, 6.3), (.7, 3.4, 6.3)], .025, 6))
    for a, b in (((0, -3.05, 6.5), (0, -9.15, 3.2)), ((0, -3.05, 6.5), (0, 3.4, 7.2)), ((0, -3.05, 6.4), (0, -.2, 4.1)), ((0, -3.05, 6.3), (2.2, -2.2, 1.7)), ((0, -3.05, 6.3), (-2.2, -2.2, 1.7)), ((0, 3.4, 7.2), (1.6, 6.2, 3.1)), ((0, 3.4, 7.2), (-1.6, 6.2, 3.1))):
        day_ong(g, "sat", a, b, r=.012)
    g.them("nhom", *tien([(0, 5.15), (.32, 5.15), (.34, 5.2), (.32, 5.36), (0, 5.38)], 20, "z", (.75, 3.3, 0))), g.them("sat", *ong([(.75, 3.3, 4.8), (.75, 3.3, 5.16)], .03, 6))  # ra đa
    for q, c in ((.7, "den-do"), (-.7, "den-luc")):
        g.them(c, *hop_bo(q, 3.4, 6.32, .10, .10, .14, .03))
    # dàn đèn câu mực hai bên: khung ống, chóa đèn treo
    for s in (-1, 1):
        X, Z = 2.42, 3.55
        for y in (-5.0, -2.6, -.2, 2.0, 4.8):
            m = v.mep(y)
            g.them("bac", *ong([(s * (v.rong(y, m - .1) - .02), y, m - .2), (s * X, y, Z)], .032, 7))
        g.them("bac", *ong([(s * X, -5.1, Z), (s * X, 5.0, Z)], .035, 7)), g.them("bac", *ong([(s * X, -5.1, Z - .5), (s * X, 5.0, Z - .5)], .02, 6))
        for i in range(15):
            y = -4.85 + i * .69
            P, T, N = tien([(.022, .02), (.05, 0), (.055, -.06), (.13, -.13), (.125, -.135), (.05, -.07)], 12, "z", (s * X, y, Z - .03))
            g.them("nhom", P, T, N)
            g.them("den-trang", *tien([(0, -.25), (.045, -.235), (.075, -.18), (.055, -.11), (.03, -.07)], 12, "z", (s * X, y, Z - .03)))
    for y in (-5.0, -2.6, -.2):
        g.them("bac", *ong([(-2.42, y, 3.55), (0, y, 3.75), (2.42, y, 3.55)], .028, 7))
    # trên boong: hầm cá, lưới, thùng xốp, phao, can, neo, tời
    for y in (-4.6, -1.2):
        g.them("van-2", *hop_bo(0, y, zb(y), 1.5, 1.1, .26, .02))
        for i in range(5):
            g.them(VAN[i % 3], *hop_bo(-.6 + i * .3, y, zb(y) + .26, .285, 1.16, .045, .008))
    f = lambda P: cau(P, (-1.15, -2.7, 1.15), (.75, .95, .48)) + .03 * np.sin(P[:, 0] * 17 + P[:, 2] * 11) * np.sin(P[:, 1] * 15 + P[:, 2] * 13)
    g.mem("luoi-ca", f, (-2, -3.8, .6), (-.2, -1.6, 1.8), .045, 1800)
    for i in range(9):
        them_qua(g, "phao-cam" if i % 2 else "ghe-vang", (-1.15 + .5 * np.cos(i * 1.3), -2.7 + .65 * np.sin(i * 1.3), 1.52 + .03 * (i % 3)), .11, 1, 10, 6)
    for x, y, z in ((1.35, -2.0, 0), (1.35, -1.38, 0), (1.35, -2.0, .33), (1.38, -.72, 0), (1.35, -1.38, .33), (-1.4, .4, 0), (-1.4, .4, .33), (-1.4, 1.05, 0)):
        g.them("trang", *hop_bo(x, y, zb(y) + z, .78, .58, .26, .03)), g.them("ghe-lam" if z else "trang", *hop_bo(x, y, zb(y) + z + .262, .81, .61, .055, .02))
    for x, y, c in ((1.55, .3, "ghe-xanh"), (1.55, .72, "ghe-xanh"), (1.2, .5, "ghe-do")):
        g.them(c, *tien([(0, 0), (.20, 0), (.21, .04), (.20, .22), (.215, .24), (.20, .26), (.20, .5), (.215, .52), (.20, .54), (.21, .72), (.19, .76), (0, .76)], 18, "z", (x, y, zb(y))))
    cuon_day(g, .5, -5.6, zb(-5.6), .32, .03, 5), cuon_day(g, 1.1, 1.3, zb(1.3), .26, .025, 5, "ghe-lam")
    g.them("sat", *hop_bo(0, -6.0, zb(-6) + .05, .9, .4, .3, .04)), g.them("gi", *tien([(.24, -.35), (.24, -.31), (.11, -.30), (.11, .30), (.24, .31), (.24, .35)], 18, "x", (0, -6.0, zb(-6) + .52)))
    for s in (-1, 1):  # neo treo mũi
        c = np.array([s * .62, -7.9, 2.15])
        g.them("sat", *ong([c, c + [0, 0, -.75]], .035, 7)), g.them("sat", *ong([c + [0, -.32, -.48], c + [0, -.2, -.72], c + [0, 0, -.80], c + [0, .2, -.72], c + [0, .32, -.48]], [.012, .035, .045, .035, .012], 7)), g.them("sat", *ong([c + [-.22, 0, -.06], c + [.22, 0, -.06]], .022, 6))
        for y in (-3.0, -.8, 1.4, 4.2):
            z = .78
            lop_xe(g, s * (v.rong(y, z) + .11), y, z, s, .36, .11)
            day_ong(g, "day", (s * (v.rong(y, z) + .13), y, z + .3), (s * (v.rong(y, v.mep(y) - .1) + .10), y, v.mep(y) + .04), r=.016)
    # chân vịt, bánh lái
    g.them("sat", *ong([(0, 6.6, -.72), (0, 8.0, -.78)], .05, 8)), tam_day(g, "ghe-day", [(7.95, -1.25), (8.45, -1.2), (8.40, -.1), (8.0, .5), (7.85, .5)], -.035, .035)
    for i in range(4):
        a = i * np.pi / 2 + .4
        them_xoay(g, "dong", ong([(0, 0, 0), (.20 * np.cos(a), .03, .20 * np.sin(a)), (.36 * np.cos(a), .06, .36 * np.sin(a))], [.05, .11, .04], 7, det=(1, .2)), 0, dich=(0, 7.85, -.77))
    g.them("van-3", *ong([(0, 6.9, 1.5), (0, 7.25, 4.6)], [.04, .025], 7)), co_vn(g, (0, 7.24, 4.55), 1.05, .70, .07)
    co_vn(g, (0, 3.4, 7.38), .72, .48, .05)
    d = Dan(g)
    mat_ghe(d, -6.75, 1.62, .24, "chu-do", 1.7, .16)
    for p in ("trai", "phai"):
        d.chu("chu-trang", "LV 11326 TS", (-4.62, .86), .24, p, 1.9, day=.012)
    tam_chu(g, "chu-do", "LV 11326 TS", (0, ya - .02, 3.42), .20, "truoc", 1.9)
    return [g.ra("tau-ca", vl)]


GHE, LON = "tau-thuyen/ghe-thuyen/", "tau-thuyen/tau-lon/"
MAU_XE = {
    GHE + "ghe-hang": (ghe_hang, {"game": True, "dat": False, "bui": .5, "nhe": {"han": 6000}}),
    GHE + "thuyen-thung": (thuyen_thung, {"dat": False, "bui": .4, "goc": ((-30, 32), (150, 24)), "nhe": {"han": 4500}}),
    LON + "tau-ca": (tau_ca, {"dat": False, "bui": .5, "nhe": {"han": 6000}}),
}
