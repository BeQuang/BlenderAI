"""Đồ nghề dựng nhà, quán, xe đẩy: tường có lỗ cửa, hộp bo cạnh, khung kính, cây, bàn ghế, đèn. Mặt tiền luôn nhìn về -y.

Màu viết bằng mã "#rrggbb", hoặc bằng tên màu của hãng: "nen", "chinh", "nhan", "tuong" (tường), "cua" (cửa, lan can).
"""
import sys
from contextlib import contextmanager
from pathlib import Path

import numpy as np
from khoi_mem import Gom, chuan, hop_bo, ong, tien

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lang-mau"))
from khoi import CHAT, mau  # noqa: E402

CO = {k: v[0] for k, v in CHAT.items()} | {"gach-bong": 1.0, "vua-min": 3.0}  # một lần lặp ảnh dài mấy mét

KEM = "#f7efdf"
GO, GO_TOI, GO_SANG = "#8a5a3a", "#5d3a26", "#d9a878"
SAT = "#2b2a28"
MAU_HANG = ("nen", "chinh", "nhan", "tuong", "cua")
MT = -4.30  # mặt tiền
T1, T2, T3 = .16, 4.02, 7.10  # sàn trệt, sàn lầu, sàn mái


class Quan(Gom):
    def __init__(self):
        super().__init__()
        self.R, self.t, self.g = np.eye(3), np.zeros(3), np.random.default_rng(7)
        self.den = []  # chỗ đặt đèn khi nướng ánh sáng: (vị trí, công suất W, bán kính)
        self.nho = self.phu = None  # xem lam.quan_dep

    @contextmanager
    def tai(self, x=0, y=0, z=0, rz=0, rx=0, ry=0):
        """Mọi thứ vẽ bên trong khối này được dời và xoay theo."""
        cu = self.R, self.t
        a, b, c = np.radians([rx, ry, rz])
        Rx = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
        Ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
        Rz = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
        self.t = self.t + self.R @ np.array([x, y, z], float)
        self.R = self.R @ Rz @ Ry @ Rx
        yield
        self.R, self.t = cu

    def dat(self, vl, P, T, N, c="#ffffff", uv=None, doc=None):
        """Đặt một mảnh. Không có uv thì tự trải theo mét thật; doc: trục (0, 1, 2) của thớ gỗ."""
        P, T, N = np.asarray(P, float), np.asarray(T, int), np.asarray(N, float)
        S = CO.get(vl.rsplit('-', 1)[0] if vl.endswith(tuple(f'-{k}' for k in MAU_HANG)) else vl, 0)
        if uv is None and S:
            q = P[T]
            n = np.abs(np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0])).argmax(1)
            if doc is None:
                doc = 2 if vl != "go" else int(np.ptp(P, axis=0).argmax())
            tr = {0: (1, 2), 1: (0, 2), 2: (0, 1)}
            uv = np.empty((len(T), 3, 2))
            for k in range(3):
                i, j = tr[k]
                if i == doc:
                    i, j = j, i
                m = n == k
                uv[m] = q[m][:, :, [i, j]] / S
            uv = uv.reshape(-1, 2)
            uv = uv + (np.floor(self.g.random(2) * 6) / 6 if vl == "go" else (self.R.T @ self.t)[:2] / S if vl != "gach-bong" else 0)
        if vl == "dong" and isinstance(c, str) and c == "#ffffff":
            c = "#d2a052"
        if isinstance(c, str) and c in MAU_HANG:
            vl, c = f"{vl}-{c}", "#ffffff"
        c = mau(c) if np.ndim(c) < 2 else c
        self.them(vl, P @ self.R.T + self.t, T, N @ self.R.T, uv, c)

    # ----- mảnh cơ bản -----
    def hop(self, vl, x, y, z, w, d, h, c="#ffffff", r=.006, doc=None):
        self.dat(vl, *hop_bo(x, y, z, w, d, h, r), c, doc=doc)

    def ho(self, vl, x, y, z, w, d, h, c="#ffffff", bo="", doc=None, trong=False):
        """Hộp không bo, bỏ được các mặt khuất: bo gồm các chữ -x +x -y +y -z +z. trong: nhìn từ bên trong hộp."""
        P, T, N, H = [], [], [], np.array([w, d, h]) / 2
        for k in range(3):
            for s in (-1, 1):
                if "-+"[s > 0] + "xyz"[k] in bo:
                    continue
                u, v = (k + 1) % 3, (k + 2) % 3
                n0 = len(P)
                for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    q = np.zeros(3)
                    q[k], q[u], q[v] = s, a, b
                    P.append(q * H + [x, y, z + h / 2])
                    N.append(np.eye(3)[k] * s)
                T += [[n0, n0 + 1, n0 + 2], [n0, n0 + 2, n0 + 3]] if s > 0 else [[n0 + 2, n0 + 1, n0], [n0 + 3, n0 + 2, n0]]
        if trong:
            N, T = [-n for n in N], [t[::-1] for t in T]
        self.dat(vl, P, T, N, c, doc=doc)

    def ong(self, vl, diem, r, c="#ffffff", n=7, **k):
        self.dat(vl, *ong(diem, r, n, **k), c)

    def tien(self, vl, ho_so, c="#ffffff", n=16, tam=(0, 0, 0), co=1.0, **k):
        P, T, N = tien(np.asarray(ho_so) * co, n, tam=tam, **k)
        self.dat(vl, P, T, N, c)

    def anh(self, vl, x, y, z, w, h, uv=(0, 0, 1, 1), c="#ffffff"):
        """Tấm ảnh phẳng nhìn về -y, (x, z) là tâm."""
        a, b, u0, v0, u1, v1 = w / 2, h / 2, *uv
        self.dat(vl, [(x - a, y, z - b), (x + a, y, z - b), (x + a, y, z + b), (x - a, y, z + b)], [[0, 1, 2], [0, 2, 3]], [(0, -1, 0)] * 4, c, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)])

    def tuong(self, vl, a, b, z0, z1, lo=(), c="#ffffff", day=0, ban=.42):
        """Mặt tường từ a tới b (x, y), nhìn từ bên phải hướng đi. lo: các lỗ (từ, tới, chân, đỉnh). day: bề dày thành lỗ."""
        a, b = np.asarray(a, float), np.asarray(b, float)
        L = np.linalg.norm(b - a)
        t = (b - a) / L
        n = np.array([t[1], -t[0], 0])
        us = sorted({0, L, *[v for q in lo for v in q[:2]], *np.linspace(0, L, max(2, int(L / .6) + 1))})
        vs = sorted({z0, z1, *[v for q in lo for v in q[2:]], *[v for v in (z0 + .15, z0 + .5, z1 - .3) if z0 < v < z1], *np.arange(z0 + 1.1, z1 - .4, .8)})
        P = np.array([[*(a + t * u), v] for u in us for v in vs])
        if c in MAU_HANG:
            vl, c = f"{vl}-{c}", "#ffffff"
        C = np.repeat(mau(c)[None], len(P), 0)
        h = P[:, 2] - z0
        bui = ban * (np.exp(-h / .22) * (.6 + .4 * self.g.random(len(P))) + .45 * np.exp(-(z1 - P[:, 2]) / .25) * self.g.random(len(P)))
        C *= 1 - np.clip(bui, 0, .8)[:, None] * [.75, .85, 1.0]
        k, T = len(vs), []
        for i in range(len(us) - 1):
            for j in range(k - 1):
                u, v = (us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2
                if not any(q[0] < u < q[1] and q[2] < v < q[3] for q in lo):
                    p = i * k + j
                    T += [[p, p + k, p + k + 1], [p, p + k + 1, p + 1]]
        self.dat(vl, P, T, np.tile(n, (len(P), 1)), C)
        for u0, u1, v0, v1 in lo if day else ():
            f = lambda u, v, s: [*(a + t * u - n[:2] * s), v]
            for q, m in (([f(u0, v0, day), f(u0, v0, 0), f(u0, v1, 0), f(u0, v1, day)], [*t, 0]), ([f(u1, v0, 0), f(u1, v0, day), f(u1, v1, day), f(u1, v1, 0)], [*-t, 0]),
                         ([f(u0, v1, 0), f(u1, v1, 0), f(u1, v1, day), f(u0, v1, day)], [0, 0, -1]), ([f(u0, v0, day), f(u1, v0, day), f(u1, v0, 0), f(u0, v0, 0)], [0, 0, 1])):
                self.dat(vl, q, [[0, 1, 2], [0, 2, 3]], [m] * 4, c)

    def san(self, vl, x0, y0, x1, y1, z, c="#ffffff", up=1):
        P = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
        self.dat(vl, P, np.array([[0, 1, 2], [0, 2, 3]])[:, ::up], [(0, 0, up)] * 4, c)

    def kinh(self, x, y, z, w, h):
        """Kính phẳng nhìn về -y, một mặt, vật liệu để hai mặt."""
        self.anh("kinh", x, y, z + h / 2, w, h)

    # ----- cây -----
    def tan(self, x, y, z, rx, ry, rz, n, co=.42, o=0, c="#ffffff"):
        """Tán lá: các tấm lá xoay ngẫu nhiên, pháp tuyến toả ra từ tâm cho bóng mềm. o: ô nào trong bảng lá."""
        e = .012
        u, v = (0, .5)[o % 2], (.5, 0)[o // 2]
        for _ in range(n):
            d = chuan(self.g.normal(size=(1, 3)))[0]
            r = self.g.random() ** .4
            p = np.array([x, y, z]) + d * [rx, ry, rz] * r
            a = chuan(np.cross(d + self.g.normal(size=3) * .6, self.g.normal(size=3))[None])[0]
            b = np.cross(a, chuan((d + self.g.normal(size=3) * .5)[None])[0])
            s = co * self.g.uniform(.7, 1.15) / 2
            sang = np.clip(.45 + .55 * r * (.75 + .35 * d[2]), .2, 1.1)
            Q = [p - a * s - b * s, p + a * s - b * s, p + a * s + b * s, p - a * s + b * s]
            N = chuan(np.array([(q - [x, y, z]) / [rx, ry, rz] + [0, 0, .5] for q in Q]))
            T = [[0, 1, 2], [0, 2, 3]]
            if np.cross(Q[1] - Q[0], Q[2] - Q[0]) @ N.sum(0) < 0:  # mặt phải quay ra ngoài cho khỏi tối
                T = [t[::-1] for t in T]
            self.dat("la", Q, T, N, np.tile(mau(c) * sang, (4, 1)), [(u + e, v + e), (u + .5 - e, v + e), (u + .5 - e, v + .5 - e), (u + e, v + .5 - e)])

    def chau(self, x, y, z, r, h, c="#b5623f"):
        self.tien("be-tong", [(r * .70, 0), (r * .92, h * .72), (r, h * .76), (r * 1.06, h * .80), (r * 1.06, h), (r * .92, h), (r * .88, h * .86), (0, h * .86)], c, 14, (x, y, z))

    # ----- đồ quán -----
    def ghe(self, x, y, rz, z=T1):
        """Ghế gỗ uốn."""
        with self.tai(x, y, z, rz):
            self.tien("go", [(0, .435), (.17, .435), (.195, .445), (.198, .455), (.19, .465), (.15, .458), (0, .455)], GO_SANG, 18)
            for sx in (-1, 1):
                self.ong("go", [(sx * .13, -.13, .44), (sx * .175, -.18, 0)], [.015, .011], GO_TOI, 6)
                self.ong("go", [(sx * .13, .13, .44), (sx * .17, .19, 0)], [.015, .011], GO_TOI, 6)
            a = np.linspace(0, np.pi, 11)
            self.ong("go", np.c_[-.165 * np.cos(a), .15 + .06 * np.sin(a) + .02, .45 + .42 * np.sin(a) ** .6], .0125, GO_TOI, 6)
            self.ong("go", np.c_[-.10 * np.cos(a), .15 + .04 * np.sin(a) + .02, .45 + .27 * np.sin(a) ** .6], .009, GO_TOI, 5)
            b = np.arange(14) * 2 * np.pi / 14
            self.ong("go", np.c_[.135 * np.cos(b), .135 * np.sin(b), np.full(14, .24)], .008, GO_TOI, 5, kin=True)

    def ghe_dau(self, x, y, rz=0, z=.12):
        """Ghế đẩu gỗ thấp."""
        with self.tai(x, y, z, rz):
            self.hop("go", 0, 0, .27, .30, .30, .03, GO_SANG, .008)
            for sx in (-1, 1):
                for sy in (-1, 1):
                    self.hop("go", sx * .12, sy * .12, 0, .035, .035, .27, GO_TOI, .004)
                self.hop("go", sx * .12, 0, .10, .02, .22, .03, GO_TOI, .003)

    def ban(self, x, y, z=T1, r=.31, h=.74, do=True):
        with self.tai(x, y, z, self.g.uniform(0, 90)):
            self.tien("go", [(0, h - .03), (r - .015, h - .03), (r, h - .022), (r, h - .006), (r - .008, h), (0, h)], GO, 24)
            self.tien("kim-loai", [(.21, 0), (.21, .012), (.05, .035), (.026, .07), (.024, h - .06), (.09, h - .03)], SAT, 14)
            if do:
                self.phin(-.08, .06, h)
                self.ly(.10, -.05, h)
                self.tien("nhua", [(0, 0), (.028, 0), (.03, .07), (.02, .08), (0, .08)], "#e6d9bd", 9, (.02, .17, h))

    def phin(self, x, y, z):
        """Phin nhôm trên ly thuỷ tinh."""
        self.tien("kinh-ly", [(.026, 0), (.032, .075)], n=12, tam=(x, y, z))
        self.tien("nhua", [(0, .004), (.0265, .004), (.028, .026), (0, .026)], "#2a130a", 12, (x, y, z))
        self.tien("thep", [(.045, .078), (.046, .081), (.030, .084), (.030, .130), (.033, .132), (.033, .137), (.008, .143), (.009, .150), (0, .153)], n=14, tam=(x, y, z))

    def ly(self, x, y, z, c="#f7efdf", n=9):
        self.tien("nhua", [(.052, .004), (.066, .012), (.066, .016), (.028, .010), (.030, .014), (.040, .062), (.037, .062), (.030, .050), (0, .050)], c, n, (x, y, z), gay=40)

    def den_tha(self, x, y, z, tran, r=.17):
        self.ong("nhua", [(x, y, tran), (x, y, z + .16)], .004, "#181512", 5)
        self.tien("dong", [(r, 0), (r * .92, .035), (r * .62, .10), (r * .25, .15), (.02, .19), (0, .195)], n=20, tam=(x, y, z))
        self.tien("trang-men", [(0, .14), (r * .25, .138), (r * .60, .09), (r * .90, .030), (r * .985, 0)], n=20, tam=(x, y, z))
        self.tien("den", [(0, .005), (.030, .018), (.037, .045), (.025, .075), (.012, .10), (0, .10)], "#ffcf8a", 10, (x, y, z))
        self.den.append(((x, y, z - .03), 16, .04))


# ----- phần hay dùng lại -----
def khung_kinh(q, x0, x1, z0, z1, y, cot, hang, c=GO, vien=.07, nan=.035, day=.07, vl="go"):
    """Khung có kính: cot, hang là danh sách vị trí nan đứng, nan ngang."""
    w, h = x1 - x0, z1 - z0
    for x in (x0 + vien / 2, x1 - vien / 2):
        q.hop(vl, x, y, z0, vien, day, h, c, .007)
    for z in (z0, z1 - vien):
        q.hop(vl, (x0 + x1) / 2, y, z, w - 2 * vien, day * .92, vien, c, .007)
    for x in cot:
        q.hop(vl, x, y, z0 + vien, nan, day * .7, h - 2 * vien, c, .005)
    for z in hang:
        q.hop(vl, (x0 + x1) / 2, y, z - nan / 2, w - 2 * vien, day * .62, nan, c, .005)
    q.kinh((x0 + x1) / 2, y + .004, z0 + vien, w - 2 * vien, h - 2 * vien)


def canh_cua(q, w, h, c):
    """Cánh cửa gỗ kính, bản lề ở x = 0, mở sang +x."""
    khung_kinh(q, 0, w, 0, h, 0, [w / 2], [.95, 1.35, 1.75], c, .085, .03, .045)
    q.hop("go", w / 2, 0, .085, w - .17, .030, .52, c, .01)
    q.hop("go", w / 2, 0, .16, w - .30, .045, .37, c, .012)
    q.hop("go", w / 2, 0, .60, w - .17, .042, .08, c, .006)
    for s in (-1, 1):
        q.ong("dong", [(w - .045, s * .024, .86), (w - .045, s * .065, .88), (w - .045, s * .065, 1.14), (w - .045, s * .024, 1.16)], .010, n=7)


def chop(q, x, y, z, w, h, s):
    """Cánh cửa chớp lá sách."""
    for a in (-1, 1):
        q.hop("go", x + a * (w / 2 - .03), y, z, .06, .035, h, "cua", .005)
    for zz in (0, h * .5 - .035, h - .07):
        q.hop("go", x, y, z + zz, w - .12, .033, .07, "cua", .005)
    for a, b in ((.07, h * .5 - .035), (h * .5 + .035, h - .07)):
        n = int((b - a) / .062)
        for i in range(n):
            with q.tai(x, y, z + a + (i + .5) * (b - a) / n, 0, -38):
                q.ho("go", 0, 0, -.004, w - .12, .048, .009, "cua", "-x +x")


def bong_gio(q, x0, x1, z0, z1, y):
    """Vách gạch thông gió: mỗi viên là khung vuông với bốn cánh hoa rỗng."""
    n, m = 4, 10
    a, b = (x1 - x0) / n, (z1 - z0) / m
    c = "#e8d2ae"
    for i in range(n + 1):
        q.ho("vua-min", x0 + i * a, y, z0, .028, .12, z1 - z0, c, "-z +z")
    for j in range(m + 1):
        q.ho("vua-min", (x0 + x1) / 2, y, z0 + j * b - .014, x1 - x0, .12, .028, c, "-x +x")
    g = np.radians(np.linspace(0, 90, 5))
    for i in range(n):
        for j in range(m):
            for sx, sz in ((0, 0), (1, 0), (1, 1), (0, 1)):  # cung ở bốn góc
                cx, cz = x0 + (i + sx) * a, z0 + (j + sz) * b
                C = np.c_[np.cos(g) * (1 - 2 * sx), np.sin(g) * (1 - 2 * sz)]
                r0, r1 = a * .42, a * .53
                P, T, N = [], [], []
                for r, yy in ((r0, -.045), (r1, -.045), (r1, .045), (r0, .045)):
                    P.append(np.c_[cx + C[:, 0] * r, np.full(5, y + yy), cz + C[:, 1] * r])
                R = np.c_[C[:, 0], np.zeros(5), C[:, 1]]
                D = np.tile([0., -1, 0], (5, 1))
                lat = (sx + sz) % 2
                for u, v, nn in ((0, 1, D), (1, 2, R), (3, 0, -R)):
                    k = sum(map(len, N))
                    N.append(np.vstack([nn, nn]))
                    T += [t for e in range(4) for t in ([k + e, k + 5 + e, k + 6 + e], [k + e, k + 6 + e, k + 1 + e])]
                P = np.vstack([np.vstack([P[u], P[v]]) for u, v in ((0, 1), (1, 2), (3, 0))])
                T = np.array(T)
                q.dat("vua-min", P, T if lat else T[:, ::-1], np.vstack(N), c)


def mai_hien(q):
    """Mái hiên vải sọc, có độ võng giữa các tay đỡ và diềm lượn sóng."""
    soc, x0, x1 = 15, -2.38, 2.38
    za, ya, zb, yb = 2.80, MT - .06, 2.32, -5.62
    k = 4
    xs = np.linspace(x0, x1, soc * 2 + 1)
    V = lambda x, t: np.array([x, ya + (yb - ya) * t, za + (zb - za) * t - .055 * np.sin(np.pi * t) - .022 * np.sin(np.pi * t) * np.cos(4 * np.pi * (x - x0) / (x1 - x0))])
    for i in range(soc):
        c = "nen" if i % 2 == 0 else "nhan"
        P = np.array([V(xs[i * 2 + a], t / k) for a in range(3) for t in range(k + 1)])
        T = [t for a in range(2) for b in range(k) for p in [a * (k + 1) + b] for t in ([p, p + k + 1, p + k + 2], [p, p + k + 2, p + 1])]
        T = np.array(T)
        N = np.tile(chuan(np.array([[0, zb - za, yb - ya]]) * [1, 1, -1])[0], (len(P), 1))
        uv = P[:, [0, 1]] / 1.2
        q.dat("vai", P, T[:, ::-1], N, c, uv)
        q.dat("vai", P - [0, 0, .004], T, -N, c, uv)
        g = np.linspace(0, np.pi, 7)  # diềm
        w = (x1 - x0) / soc
        X = np.linspace(x0 + i * w, x0 + (i + 1) * w, 7)
        tren = np.array([V(x, 1) for x in X])
        duoi = np.c_[X, np.full(7, yb - .012), zb - .13 - .055 * np.sin(g)]
        P = np.vstack([tren, duoi])
        T = np.array([t for a in range(6) for t in ([a, a + 7, a + 8], [a, a + 8, a + 1])])
        q.dat("vai", P, T, np.tile([0., -1, 0], (14, 1)), c, P[:, [0, 2]] / 1.2)
        q.dat("vai", P + [0, .004, 0], T[:, ::-1], np.tile([0., 1, 0], (14, 1)), c, P[:, [0, 2]] / 1.2)
    q.ong("kim-loai", [(x0, yb + .02, zb - .025), (x1, yb + .02, zb - .025)], .014, SAT, 6)
    for x in (x0 + .04, -.8, .8, x1 - .04):
        q.ong("kim-loai", [(x, ya + .02, za - .05), (x, yb + .02, zb - .035)], .012, SAT, 6)
    for x in (x0 + .04, x1 - .04):
        q.ong("kim-loai", [(x, ya + .02, 2.12), (x, yb + .30, zb + .06)], .012, SAT, 6)
