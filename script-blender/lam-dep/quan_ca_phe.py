"""Quán cà phê nhà phố hai tầng: cửa gỗ kính, mái hiên vải, quầy pha, kệ hàng, ban công, gạch thông gió, giàn hoa. Kiểu dáng tự nghĩ.

Mặt tiền nhìn về -y. Đứng trên cùng chỗ và cùng cỡ với nhà phố cũ (pho-d) nên thay được ngay.
"""
import sys
from contextlib import contextmanager
from pathlib import Path

import numpy as np
from khoi_mem import Gom, chuan, hop_bo, ong, tien

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lang-mau"))
from khoi import CHAT, mau  # noqa: E402

CO = {k: v[0] for k, v in CHAT.items()} | {"gach-bong": 1.0, "vua-min": 3.0}  # một lần lặp ảnh dài mấy mét

TUONG, CHAN, KEM = "#ecd9b4", "#7a4a33", "#f7efdf"
GO, GO_TOI, GO_SANG = "#8a5a3a", "#5d3a26", "#d9a878"
SAT, XANH = "#2b2a28", "#48665a"
MT = -4.30  # mặt tiền
T1, T2, T3 = .16, 4.02, 7.10  # sàn trệt, sàn lầu, sàn mái


class Quan(Gom):
    def __init__(self, hang):
        super().__init__()
        self.R, self.t, self.g = np.eye(3), np.zeros(3), np.random.default_rng(7)
        self.den = []  # chỗ đặt đèn khi nướng ánh sáng: (vị trí, công suất W, bán kính)
        self.nen, self.chinh, self.nhan = (hang["mau"][k] for k in ("nen", "chinh", "nhan"))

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
        S = CO.get(vl, 0)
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
        c = mau(c) if np.ndim(c) < 2 else c
        self.them(vl, P @ self.R.T + self.t, T, N @ self.R.T, uv, c)

    # ----- mảnh cơ bản -----
    def hop(self, vl, x, y, z, w, d, h, c="#ffffff", r=.006, doc=None):
        self.dat(vl, *hop_bo(x, y, z, w, d, h, r), c, doc=doc)

    def ho(self, vl, x, y, z, w, d, h, c="#ffffff", bo="", doc=None):
        """Hộp không bo, bỏ được các mặt khuất: bo gồm các chữ -x +x -y +y -z +z."""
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
        self.dat(vl, P, T, N, c, doc=doc)

    def ong(self, vl, diem, r, c="#ffffff", n=7, **k):
        self.dat(vl, *ong(diem, r, n, **k), c)

    def tien(self, vl, ho_so, c="#ffffff", n=16, tam=(0, 0, 0), **k):
        P, T, N = tien(ho_so, n, tam=tam, **k)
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


# ----- từng phần của quán -----
def khung_kinh(q, x0, x1, z0, z1, y, cot, hang, c=GO, vien=.07, nan=.035, day=.07):
    """Khung gỗ có kính: cot, hang là danh sách vị trí nan đứng, nan ngang."""
    w, h = x1 - x0, z1 - z0
    for x in (x0 + vien / 2, x1 - vien / 2):
        q.hop("go", x, y, z0, vien, day, h, c, .007)
    for z in (z0, z1 - vien):
        q.hop("go", (x0 + x1) / 2, y, z, w - 2 * vien, day * .92, vien, c, .007)
    for x in cot:
        q.hop("go", x, y, z0 + vien, nan, day * .7, h - 2 * vien, c, .005)
    for z in hang:
        q.hop("go", (x0 + x1) / 2, y, z - nan / 2, w - 2 * vien, day * .62, nan, c, .005)
    q.kinh((x0 + x1) / 2, y + .004, z0 + vien, w - 2 * vien, h - 2 * vien)


def canh_cua(q, w, h, c):
    """Cánh cửa gỗ kính, bản lề ở x = 0, mở sang +x."""
    khung_kinh(q, 0, w, 0, h, 0, [w / 2], [.95, 1.35, 1.75], c, .085, .03, .045)
    q.hop("go", w / 2, 0, .085, w - .17, .030, .52, c, .01)
    q.hop("go", w / 2, 0, .16, w - .30, .045, .37, c, .012)
    q.hop("go", w / 2, 0, .60, w - .17, .042, .08, c, .006)
    for s in (-1, 1):
        q.ong("dong", [(w - .045, s * .024, .86), (w - .045, s * .065, .88), (w - .045, s * .065, 1.14), (w - .045, s * .024, 1.16)], .010, n=7)


def khung_nha(q):
    b = "vua-min"
    # hai tường bên và tường sau
    cua_ben = [(2.0, 2.7, 5.1, 6.3), (4.6, 5.3, 5.1, 6.3), (4.6, 5.2, 1.7, 2.5)]
    q.tuong(b, (2.5, MT), (2.5, 4.5), .0, T3 + .72, cua_ben, TUONG, .12)
    q.tuong(b, (-2.5, 4.5), (-2.5, MT), .0, T3 + .72, [(8.8 - v1, 8.8 - v0, a, c) for v0, v1, a, c in cua_ben], TUONG, .12)
    q.tuong(b, (2.5, 4.5), (-2.5, 4.5), .0, T3 + .72, [(.7, 1.5, .16, 2.3), (2.9, 4.1, 1.2, 2.3), (.8, 2.0, 5.0, 6.3), (3.0, 4.2, 5.0, 6.3)], TUONG, .12)
    for s in (-1, 1):
        for y0, y1, z0, z1 in ((-2.3, -1.6, 5.1, 6.3), (.3, 1.0, 5.1, 6.3), (.3, .9, 1.7, 2.5)):
            with q.tai(s * 2.44, (y0 + y1) / 2, 0, 90 * s):
                w = y1 - y0
                khung_kinh(q, -w / 2, w / 2, z0, z1, 0, [0], [z0 + (z1 - z0) * .66], XANH, .05, .025, .05)
                q.anh("nhua", 0, .10, (z0 + z1) / 2, w, z1 - z0, c="#4b443a")
                q.hop("be-tong", 0, -.10, z0 - .06, w + .16, .16, .06, "#d8cdb8", .01)
                q.hop("vua-min", 0, -.14, z1 + .05, w + .24, .24, .06, "#e6d6b6", .01)
    with q.tai(0, 4.44, 0, 180):
        for x0, x1, z0, z1 in ((-1.8, -1.0, .16, 2.3), (.4, 1.6, 1.2, 2.3), (-1.7, -.5, 5.0, 6.3), (.5, 1.7, 5.0, 6.3)):
            if z0 < 1:
                q.hop("go", (x0 + x1) / 2, .02, z0, x1 - x0, .05, z1 - z0, GO_TOI)
            else:
                khung_kinh(q, x0, x1, z0, z1, 0, [(x0 + x1) / 2], [], XANH, .05, .03, .05)
                q.anh("nhua", (x0 + x1) / 2, .10, (z0 + z1) / 2, x1 - x0, z1 - z0, c="#4b443a")
    # chân tường ốp đá hai bên
    for s in (-1, 1):
        q.hop("da", s * 2.515, .1, 0, .07, 8.8, .42, "#b9ab98", .012)
    # nền, bậc thềm, vỉa hè
    q.ho("gach-via", 0, -5.12, 0, 5.4, 1.46, .12, "#d8d2c6", "-z")
    q.hop("da", 0, MT - .10, 0, 5.0, .36, T1, "#a59a8a", .015)
    q.san("gach-bong", -2.4, MT + .06, 2.4, .6, T1 + .002)
    # trụ hai bên mặt tiền
    for s in (-1, 1):
        q.hop(b, s * 2.34, MT + .06, 0, .36, .36, 3.66, "#f3e6c8", .012)
        q.hop("da", s * 2.34, MT + .05, 0, .42, .42, .55, "#8f8375", .015)
        q.hop(b, s * 2.34, MT + .04, 2.70, .42, .42, .06, KEM, .012)
    # sàn lầu, ban công, sàn mái
    q.ho("be-tong", 0, .1, 3.62, 4.98, 8.78, .40, "#d9cfbd", "-z")
    q.san(b, -2.4, MT + .1, 2.4, .6, 3.40, "#e9dfca", -1)
    q.hop("be-tong", 0, -4.83, 3.84, 5.1, .94, .16, "#d5cab6", .015)
    q.hop(b, 0, -5.30, 3.80, 5.16, .07, .24, KEM, .015)
    q.san("gach-san", -2.5, -5.28, 2.5, MT, T2 - .017, "#e0cdbb")
    for x in (-2.32, 2.32):  # đỡ ban công
        q.hop(b, x, -4.62, 3.62, .12, .56, .22, KEM, .02)


def mat_truoc(q):
    y = MT + .10
    # dầm trên cửa
    q.hop("vua-min", 0, MT + .08, 2.78, 4.36, .30, .86, "#f3e6c8", .01)
    # cửa sổ trái và phải, bệ ốp gỗ nan
    for x0, x1, cot in ((-2.16, -.62, [-1.65, -1.13]), (.82, 2.16, [1.49])):
        q.hop("be-tong", (x0 + x1) / 2, y, T1, x1 - x0, .20, .46, "#8b7f70", .01)
        n = int((x1 - x0) / .118)
        for i in range(n):
            q.hop("go", x0 + (i + .5) * (x1 - x0) / n, y - .11, T1 + .02, .096, .03, .42, GO, .006)
        q.hop("go", (x0 + x1) / 2, y - .06, T1 + .46, x1 - x0 + .02, .34, .05, GO_TOI, .012)
        khung_kinh(q, x0, x1, T1 + .51, 2.18, y, cot, [], GO_TOI)
    # ô thoáng chạy suốt bên trên
    for x0, x1, k in ((-2.16, -.62, 4), (-.62, .82, 4), (.82, 2.16, 4)):
        khung_kinh(q, x0, x1, 2.18, 2.78, y, [x0 + (x1 - x0) * i / k for i in range(1, k)], [2.48], GO_TOI, .06, .028)
    # cửa giữa: khung, một cánh khép, một cánh mở
    for x in (-.58, .78):
        q.hop("go", x, y, T1, .08, .12, 2.02, GO_TOI, .008)
    with q.tai(-.54, y, T1 + .012, 0):
        canh_cua(q, .635, 1.99, GO)
    with q.tai(.74, y, T1 + .012, 180 - 98):
        canh_cua(q, .635, 1.99, GO)
    q.hop("vai", .1, MT - .42, .121, 1.05, .55, .014, "#6d5a45", .006)


def bien_hieu(q):
    w, h, z, y = 3.40, .85, 3.27, MT - .13
    q.hop("go", 0, y + .035, z - h / 2 - .05, w + .10, .07, h + .10, GO_TOI, .012)
    q.anh("bien-ngang", 0, y - .008, z, w, h)
    for s in (-1, 1):
        q.hop("dong", s * (w / 2 + .012), y - .005, z - h / 2 - .012, .024, .035, h + .024, r=.004)
        q.hop("dong", 0, y - .005, z + s * (h / 2 + .012) - .012, w, .035, .024, r=.004)
    for x in (-1.15, 0, 1.15):  # đèn rọi biển, gắn dưới ban công
        q.ong("kim-loai", [(x, -5.02, 3.84), (x, -5.02, 3.74)], .010, SAT, 6)
        with q.tai(x, -5.02, 3.70, 0, 52):
            q.tien("kim-loai", [(.034, -.07), (.034, .06), (.028, .07), (0, .07)], SAT, 12)
            q.tien("den", [(0, -.058), (.031, -.055)], "#ffd9a0", 12)
        q.den.append(((x, -4.98, 3.62), 5, .02))
    # biển vẫy
    with q.tai(2.42, -4.86, 4.62, 90):
        for s in (-1, 1):
            with q.tai(rz=0 if s < 0 else 180):
                q.anh("bien-vuong", 0, -.032, .36, .66, .66)
        q.hop("kim-loai", 0, 0, 0, .72, .055, .72, SAT, .012)
    q.ong("kim-loai", [(2.42, -4.42, 5.40), (2.42, -5.24, 5.40)], .014, SAT, 6)
    for y1 in (-4.66, -5.06):
        q.ong("kim-loai", [(2.42, y1, 5.40), (2.42, y1, 5.32)], .008, SAT, 5)


def mai_hien(q):
    """Mái hiên vải sọc, có độ võng giữa các tay đỡ và diềm lượn sóng."""
    soc, x0, x1 = 15, -2.38, 2.38
    za, ya, zb, yb = 2.80, MT - .06, 2.32, -5.62
    k = 4
    xs = np.linspace(x0, x1, soc * 2 + 1)
    V = lambda x, t: np.array([x, ya + (yb - ya) * t, za + (zb - za) * t - .055 * np.sin(np.pi * t) - .022 * np.sin(np.pi * t) * np.cos(4 * np.pi * (x - x0) / (x1 - x0))])
    for i in range(soc):
        c = q.nen if i % 2 == 0 else q.nhan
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


def ben_trong(q):
    """Tầng trệt: tường, quầy, máy pha, kệ, bàn ghế, đèn."""
    z = T1
    q.tuong("vua-min", (-2.38, MT + .2), (-2.38, .6), z, 3.4, c="#d9c39a", ban=.25)
    q.tuong("vua-min", (2.38, .6), (2.38, MT + .2), z, 3.4, c="#d9c39a", ban=.25)
    q.tuong("gach", (-2.4, .58), (2.4, .58), z, 3.4, c="#e6c9ae", ban=.25)
    for s in (-1, 1):  # lam gỗ ốp chân tường
        n = 26
        for i in range(n):
            q.ho("go", s * 2.36, MT + .42 + i * .172, z, .03, .15, 1.05, GO, "-z")
        q.hop("go", s * 2.35, -1.87, z + 1.05, .06, 4.5, .045, GO_TOI)
    for y in (-3.5, -2.4, -1.3, -.2):
        q.ho("go", 0, y, 3.20, 4.76, .11, .20, GO_TOI, "+z -x +x")
    # quầy
    q.hop("go", .95, -.98, z, 2.80, .62, 1.02, GO_TOI, .01)
    for i in range(27):
        q.hop("go", -.42 + i * .1035, -1.31, z + .10, .062, .03, .86, GO_SANG, .006)
    q.hop("go", .95, -1.30, z, 2.80, .02, .09, "#2f2018")
    q.hop("da-mai", .95, -.99, z + 1.02, 2.92, .74, .05, "#efe7d8", .012)
    # máy pha cà phê hai họng
    with q.tai(1.42, -.90, z + 1.07):
        q.hop("thep", 0, .04, .05, .78, .46, .10, r=.02)
        q.hop("son-bong", 0, .10, .15, .78, .34, .20, q.nen, .025)
        q.hop("thep", 0, .02, .35, .80, .50, .08, r=.02)
        q.hop("thep", 0, -.07, .40, .74, .28, .012, r=.004)
        for x in (-.20, .20):
            q.tien("thep", [(.045, .25), (.045, .30), (.036, .34)], n=14, tam=(x, -.15, 0))
            q.ong("nhua", [(x, -.19, .262), (x, -.34, .250)], [.014, .017], "#1c1512", 7)
            q.ly(x, -.15, .152)
        for x in (-.35, .35):
            q.ong("thep", [(x, -.14, .34), (x, -.20, .31), (x, -.21, .19)], .007, n=6)
        for i in range(5):
            for j in range(2):
                q.ly(-.30 + i * .15, .10 - j * .13, .43)
        for x in (-.33, .33):
            for y in (-.12, .20):
                q.tien("nhua", [(.02, 0), (.025, .05)], "#1c1512", 8, (x, y, 0))
        q.tien("dong", [(.036, 0), (.036, .006), (0, .006)], n=16, tam=(0, -.075, .25), truc="z")
    with q.tai(.80, -.86, z + 1.07):  # máy xay
        q.hop("son-bong", 0, 0, 0, .17, .26, .34, "#26211d", .02)
        q.tien("kinh-ly", [(.05, .34), (.088, .47), (.09, .53)], n=14)
        q.tien("nhua", [(0, .345), (.05, .345), (.078, .44), (0, .455)], "#3a1f12", 14)
        q.tien("nhua", [(.094, .53), (.094, .55), (0, .56)], "#1c1512", 14)
    with q.tai(.10, -1.0, z + 1.07):  # tủ bánh
        q.hop("go", 0, 0, 0, .74, .46, .05, GO)
        q.hop("go", 0, 0, .40, .74, .46, .03, GO)
        for x in (-.355, .355):
            for y in (-.215, .215):
                q.hop("dong", x, y, .05, .016, .016, .35, r=.003)
        q.anh("kinh", 0, -.22, .225, .70, .35)
        q.ho("kinh-ly", 0, 0, .215, .69, .42, .008)
        for j, h in enumerate((.052, .225)):
            for i in range(5):
                x, y = -.27 + i * .135, -.05 + .02 * (i % 2)
                c = ("#c98a3e", "#8a4a24", "#e0b56a", "#b5642c", "#efe0c0")[(i + j * 2) % 5]
                q.tien("nhua", [(0, 0), (.044, 0), (.052, .018), (.040, .045), (0, .055)], c, 10, (x, y, h))
    with q.tai(-.18, -1.18, z + 1.07, 12):  # lọ ống hút và thực đơn nhỏ
        q.tien("nhua", [(0, 0), (.04, 0), (.045, .11), (.040, .11), (.036, .02), (0, .02)], q.chinh, 12, gay=40)
    # kệ sau quầy
    for k, zk in enumerate((1.62, 2.02)):
        q.hop("go", 1.0, .43, z + zk - .30, 2.5, .27, .04, GO, .008)
        for x in (-.1, .55, 1.45, 2.1):
            q.hop("kim-loai", x, .46, z + zk - .40, .02, .20, .10, SAT, .003)
        x = -.12
        while x < 2.15:
            kieu = q.g.integers(0, 5)
            zz = z + zk - .26
            if kieu == 0:
                q.hop("giay", x + .06, .42, zz, .11, .07, .20, ("#e9d9b8", q.nen, q.chinh)[q.g.integers(3)], .01)
                q.hop("giay", x + .06, .383, zz + .06, .07, .003, .07, KEM, .001)
            elif kieu == 1:
                m = ("#4a2413", "#7a4322", "#d8b066", "#5d6b3e")[q.g.integers(4)]
                q.tien("nhua", [(0, .004), (.043, .004), (.043, .11), (0, .118)], m, 12, (x + .06, .42, zz))
                q.tien("kinh-ly", [(.048, 0), (.048, .14)], n=12, tam=(x + .06, .42, zz))
                q.tien("go", [(.046, .14), (.046, .165), (0, .165)], GO_SANG, 12, (x + .06, .42, zz))
            elif kieu == 2:
                for i in range(3):
                    q.ly(x + .06, .42, zz + i * .045)
            elif kieu == 3:
                q.tien("nhua", [(0, 0), (.03, 0), (.034, .15), (.013, .20), (.013, .26), (0, .26)], ("#6b3a1c", "#2f4a34", "#a8461f")[q.g.integers(3)], 10, (x + .05, .42, zz))
            else:
                q.chau(x + .07, .42, zz, .05, .09, KEM)
                q.tan(x + .07, .42, zz + .15, .08, .07, .08, 7, .13, 3)
            x += .155
    # bảng menu, tranh
    q.hop("go", 1.0, .545, z + 2.12, 2.12, .035, 1.06, GO_TOI, .01)
    q.anh("menu", 1.0, .525, z + 2.65, 2.0, .98)
    for i, y in enumerate((-3.3, -2.35, -1.4)):
        with q.tai(-2.35, y, z + 1.95, -90 + 180):
            q.hop("go", 0, -.01, -.36, .55, .03, .72, GO_TOI, .006)
            q.anh("tranh", 0, -.027, 0, .49, .66, (i / 3 + .002, 0, (i + 1) / 3 - .002, 1))
    # băng ghế dài bên trái có nệm và gối
    q.hop("go", -2.10, -2.0, z, .46, 3.3, .36, GO, .01)
    for i in range(4):
        q.hop("vai", -2.09, -3.24 + i * .82, z + .36, .46, .79, .09, "#7d8f84", .03)
        q.hop("vai", -2.27, -3.24 + i * .82, z + .48, .12, .74, .34, "#7d8f84", .04)
    for i, y in enumerate((-3.35, -2.0, -.75)):
        with q.tai(-2.14, y, z + .47, 90, -14, 0):
            q.hop("vai", 0, 0, 0, .36, .12, .34, (q.chinh, q.nen, "#c8623a")[i], .05)
    for y in (-3.05, -1.62):
        q.ban(-1.42, y)
        q.ghe(-.88, y + .05, -82)
    q.ban(1.45, -3.10)
    q.ghe(.93, -3.05, 95), q.ghe(1.98, -3.12, -88)
    # đèn thả
    for x, y, zz in ((-1.42, -3.05, 2.18), (-1.42, -1.62, 2.18), (1.45, -3.10, 2.18), (.25, -1.05, 2.25), (.95, -1.05, 2.25), (1.65, -1.05, 2.25)):
        q.den_tha(x, y, zz, 3.4)
    # cây trong góc
    q.chau(2.05, -2.05, z, .19, .38, "#e9dfca")
    q.ong("vo-cay", [(2.05, -2.05, z + .3), (2.02, -2.03, z + .9), (2.07, -2.08, z + 1.4)], [.02, .016, .01], n=6)
    q.tan(2.02, -2.08, z + 1.45, .30, .34, .42, 34, .36, 0)


def tang_lau(q):
    b = "vua-min"
    y = MT
    lo = [(1.62, 3.38, T2, 6.42), (.42, 1.22, 4.32, 6.42), (3.78, 4.58, 4.92, 6.42)]
    q.tuong(b, (-2.5, y), (2.5, y), 3.60, T3 + .10, lo, TUONG, .20)
    # cửa đi giữa mở vào trong, cánh chớp mở ra ngoài
    for x in (-.88, .88):
        q.hop("go", x - np.sign(x) * .035, y + .10, T2, .07, .12, 2.40, XANH)
    khung_kinh(q, -.85, .85, 6.02, 6.40, y + .10, [-.425, 0, .425], [], XANH, .05, .028)
    for s in (-1, 1):
        with q.tai(-.415 * s, y + .12, T2 + .01):
            khung_kinh(q, -.41, .41, 0, 1.99, 0, [0], [.55, 1.03, 1.51], XANH, .07, .028, .045)
        chop(q, s * 1.12, y - .035, T2 + .01, .46, 2.36, s)
    q.hop(b, 0, y - .06, 6.44, 2.10, .14, .10, KEM, .02)
    q.hop(b, 0, y - .10, 6.54, 2.26, .22, .05, KEM, .015)
    # rèm và nền tối phía sau
    q.ho(b, 0, y + 1.0, T2, 4.6, 1.5, 2.9, "#b79f78", "-y")
    q.san("go", -2.3, y + .2, 2.3, y + 1.74, T2 + .01, GO)
    P, T, N = [], [], []
    for s in (-1, 1):
        g = np.linspace(0, 1, 15)
        X = s * (.84 - .42 * g)
        Y = y + .30 + .035 * np.sin(g * 26)
        P = np.vstack([np.c_[X, Y, np.full(15, T2 + .05)], np.c_[X, Y, np.full(15, 6.36)]])
        T = np.array([t for i in range(14) for t in ([i, i + 1, i + 16], [i, i + 16, i + 15])])[:, ::-s]
        n = chuan(np.c_[-.035 * 26 * np.cos(g * 26) / .42 * -s * .5, np.full(15, -1), np.zeros(15)])
        q.dat("vai", P, T, np.vstack([n, n]), "#efe3cb")
    q.tien("den", [(0, 0), (.07, .02), (.10, .09), (.07, .17), (0, .19)], "#ffcf8a", 14, (0, y + 1.0, 6.0))
    q.den.append(((0, y + .9, 5.9), 18, .08))
    # gạch thông gió bên trái
    bong_gio(q, -2.08, -1.28, 4.32, 6.42, y + .10)
    # cửa sổ bên phải với bồn hoa
    khung_kinh(q, 1.28, 2.08, 4.92, 6.42, y + .10, [1.68], [5.92], XANH, .05, .028)
    q.hop(b, 1.68, y - .05, 4.84, .98, .16, .07, KEM, .015)
    q.hop(b, 1.68, y - .05, 6.44, .98, .14, .07, KEM, .015)
    q.anh("vai", 1.68, y + .28, 5.67, .8, 1.5, (0, 0, .6, 1.2), "#efe3cb")
    # lan can sắt: song đứng, vòng tròn trang trí
    yl = -5.24
    q.hop("go", 0, yl, 4.98, 5.0, .075, .05, GO, .012)
    q.hop("kim-loai", 0, yl, 4.12, 4.96, .03, .03, SAT, .003), q.hop("kim-loai", 0, yl, 4.76, 4.96, .025, .02, SAT, .003)
    for i in range(37):
        x = -2.45 + i * 4.9 / 36
        q.ong("kim-loai", [(x, yl, 4.0 if i % 6 == 0 else 4.13), (x, yl, 4.985)], .013 if i % 6 == 0 else .007, SAT, 6 if i % 6 == 0 else 5, nap=False)
    a = np.arange(14) * 2 * np.pi / 14
    for i in range(36):
        x = -2.45 + (i + .5) * 4.9 / 36
        q.ong("kim-loai", np.c_[x + .056 * np.cos(a), np.full(14, yl), 4.875 + .056 * np.sin(a)], .006, SAT, 4, kin=True, len_=(0, 1, 0))
    for s in (-1, 1):
        q.hop("go", s * 2.46, -4.77, 4.98, .075, .90, .05, GO, .012)
        for zz in (4.12, 4.76):
            q.hop("kim-loai", s * 2.46, -4.77, zz, .025, .90, .02, SAT, .003)
        for i in range(1, 7):
            q.ong("kim-loai", [(s * 2.46, yl + i * .135, 4.13), (s * 2.46, yl + i * .135, 4.985)], .007, SAT, 5, nap=False)
    # chậu cây treo lan can và trên ban công
    for x in (-1.85, -.62, .62, 1.85):
        q.hop("be-tong", x, -5.40, 4.70, .72, .20, .20, "#b5623f", .02)
        q.tan(x, -5.42, 4.98, .40, .16, .15, 22, .28, 0)
        q.tan(x, -5.48, 4.80, .36, .10, .22, 10, .26, 3)
        q.tan(x + .05, -5.45, 5.02, .32, .13, .10, 6, .17, 1, "#ffd9e6")
    q.chau(-1.30, -4.62, T2, .17, .30), q.tan(-1.30, -4.62, T2 + .72, .26, .26, .42, 26, .36, 3)
    q.chau(2.12, -4.60, T2, .15, .26, KEM), q.tan(2.12, -4.62, T2 + .55, .20, .20, .30, 18, .30, 2)


def chop(q, x, y, z, w, h, s):
    """Cánh cửa chớp lá sách."""
    for a in (-1, 1):
        q.hop("go", x + a * (w / 2 - .03), y, z, .06, .035, h, XANH, .005)
    for zz in (0, h * .5 - .035, h - .07):
        q.hop("go", x, y, z + zz, w - .12, .033, .07, XANH, .005)
    for a, b in ((.07, h * .5 - .035), (h * .5 + .035, h - .07)):
        n = int((b - a) / .062)
        for i in range(n):
            with q.tai(x, y, z + a + (i + .5) * (b - a) / n, 0, -38):
                q.ho("go", 0, 0, -.004, w - .12, .048, .009, XANH, "-x +x")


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


def mai_nha(q):
    b = "vua-min"
    # gờ mái nhiều lớp
    for dy, z, h in ((.10, T3 - .10, .10), (.16, T3, .06), (.24, T3 + .06, .12), (.18, T3 + .18, .05)):
        q.hop(b, 0, MT - dy / 2, z, 5.0 + dy, dy + .02, h, KEM, .015)
    q.tuong(b, (-2.5, MT), (2.5, MT), T3 + .2, T3 + .80, (), TUONG)
    q.hop("be-tong", 0, MT + .06, T3 + .75, 5.12, .26, .10, "#d9cdb8", .015)
    for s in (-1, 1):
        q.hop("be-tong", s * 2.44, .1, T3 + .70, .24, 8.8, .06, "#d9cdb8", .015)
        q.tuong(b, *(((-2.38, MT + .1), (-2.38, 4.4)) if s < 0 else ((2.38, 4.4), (2.38, MT + .1))), T3, T3 + .72, (), "#d8c7a6")
    q.hop("be-tong", 0, 4.44, T3 + .70, 5.0, .24, .06, "#d9cdb8", .015)
    q.tuong(b, (2.4, MT + .16), (-2.4, MT + .16), T3, T3 + .8, (), "#d8c7a6")
    q.san("gach-san", -2.42, MT, 2.42, 4.42, T3 + .02, "#d9b9a4")
    # giàn gỗ và hoa giấy phủ góc mái
    for x in (-2.2, -.3):
        for y in (-3.9, -2.0):
            q.hop("go", x, y, T3, .10, .10, 1.28, GO, .01)
    for y in (-3.9, -2.0):
        q.hop("go", -1.25, y, T3 + 1.28, 2.5, .07, .13, GO, .01)
    for i in range(8):
        q.hop("go", -2.35 + i * .315, -2.95, T3 + 1.40, .05, 2.5, .08, GO, .008)
    q.ong("vo-cay", [(-2.25, -3.7, T3), (-2.18, -3.85, T3 + .7), (-2.28, -3.98, T3 + 1.35), (-1.8, -4.1, T3 + 1.5)], [.045, .038, .03, .02], n=7)
    for x, y, z, r, n in ((-2.0, -3.9, T3 + 1.45, .55, 30), (-1.35, -3.95, T3 + 1.45, .5, 26), (-2.15, -4.35, T3 + 1.05, .45, 26), (-1.6, -4.42, T3 + .85, .42, 24), (-2.3, -4.45, T3 + .45, .32, 16), (-1.0, -4.38, T3 + .92, .30, 12), (-.6, -3.5, T3 + 1.5, .45, 16)):
        q.tan(x, y, z, r, r * .55, r * .62, n, .40, 0)
        q.tan(x, y - .08, z + .06, r * 1.05, r * .6, r * .66, int(n * .8), .27, 1, "#ff9ad0")
    # bồn nước inox nằm trên chân sắt
    with q.tai(1.25, 1.2, T3):
        for x in (-.55, .55):
            for y in (-.33, .33):
                q.hop("kim-loai", x, y, 0, .05, .05, .5, "#7c7a74", .004)
        for y in (-.33, .33):
            q.hop("kim-loai", 0, y, .46, 1.3, .05, .05, "#7c7a74", .004)
        P, T, N = tien([(0, -.80), (.30, -.78), (.44, -.70), (.465, -.6), (.465, -.32), (.478, -.30), (.465, -.28), (.465, .28), (.478, .30), (.465, .32), (.465, .6), (.44, .70), (.30, .78), (0, .80)], 28, "x", (0, 0, .97))
        q.dat("thep", P, T, N)
        q.tien("thep", [(.16, 1.40), (.16, 1.47), (.13, 1.50), (0, 1.51)], n=18)
    q.ong("nhua", [(1.9, .9, T3 + .6), (2.2, .9, T3 + .6), (2.2, .9, T3 + .1)], .025, "#cfd4d6", 7)
    # buồng thang
    q.tuong(b, (-1.9, 1.6), (-.1, 1.6), T3, T3 + 1.45, (), TUONG)
    q.tuong(b, (-.1, 1.6), (-.1, 4.3), T3, T3 + 1.45, (), TUONG), q.tuong(b, (-1.9, 4.3), (-1.9, 1.6), T3, T3 + 1.45, (), TUONG), q.tuong(b, (-.1, 4.3), (-1.9, 4.3), T3, T3 + 1.45, (), TUONG)
    q.hop("be-tong", -1.0, 2.95, T3 + 1.42, 2.05, 2.95, .08, "#cfc4b0", .015)
    # cục nóng, ống nước và dây ở hông nhà
    for s, y, z in ((1, -.9, 4.4), (-1, 1.6, 4.5)):
        with q.tai(s * 2.5, y, z, 90 * s):
            q.hop("son-bong", 0, -.24, .06, .80, .28, .56, "#e4e2da", .02)
            for r in (.20, .15, .10, .05):
                a = np.arange(16) * 2 * np.pi / 16
                q.ong("nhua", np.c_[-.12 + r * np.cos(a), np.full(16, -.392), .34 + r * np.sin(a)], .005, "#55544f", 4, kin=True, len_=(0, 1, 0))
            for x in (-.28, .28):
                q.hop("kim-loai", x, -.21, 0, .035, .42, .035, "#8a8880", .003)
        q.ong("nhua", [(s * 2.53, y + .3, z + .2), (s * 2.53, y + .46, z + .1), (s * 2.53, y + .46, 3.2)], .018, "#e2ddd0", 6)
    for s in (-1, 1):
        q.ong("nhua", [(s * 2.56, 3.9, T3 + .1), (s * 2.56, 3.9, .1)], .045, "#c9c4b8", 8)
        for z in (1.2, 3.0, 4.8, 6.4):
            q.hop("kim-loai", s * 2.54, 3.9, z, .10, .13, .03, "#8a8880", .003)


def ngoai_hien(q):
    z = .12
    # hai chậu cây cao hai bên cửa
    for x, o in ((-2.12, 0), (2.18, 3)):
        q.hop("be-tong", x, -4.86, z, .40, .40, .46, "#d8cdb8" if x < 0 else "#8d8577", .02)
        q.ong("vo-cay", [(x, -4.86, z + .4), (x + .03, -4.88, z + .9), (x - .02, -4.85, z + 1.25)], [.028, .022, .014], n=7)
        q.tan(x, -4.90, z + 1.35, .28, .30, .42, 36, .36, o)
        q.tan(x, -4.86, z + .52, .20, .20, .08, 10, .22, 0)
    # bàn thấp, ghế đẩu
    for x in (-1.32, 1.42):
        with q.tai(x, -5.12, z, 5 if x < 0 else -8):
            q.hop("go", 0, 0, .42, .52, .52, .035, GO, .01)
            for a in (-1, 1):
                for b in (-1, 1):
                    q.hop("go", a * .21, b * .21, 0, .04, .04, .42, GO_TOI, .004)
                q.hop("go", a * .21, 0, .33, .025, .40, .06, GO_TOI, .003)
            q.phin(-.08, .05, .455), q.ly(.10, -.06, .455, "#e9b44c", 16)
        q.ghe_dau(x - .50, -5.10, 12), q.ghe_dau(x + .50, -5.18, -7)
    # bảng đứng
    with q.tai(.76, -5.35, z, -14):
        for s in (-1, 1):
            with q.tai(0, 0, 0, 0 if s < 0 else 180):
                with q.tai(0, -.20, 0, 0, -13):
                    q.hop("go", 0, 0, 0, .52, .028, .86, GO, .008)
                    q.anh("bang-dung", 0, -.0155, .45, .44, .60)
        q.hop("kim-loai", 0, 0, .30, .44, .22, .008, SAT, .002)
    # đèn áp trụ
    for s in (-1, 1):
        with q.tai(s * 2.34, MT - .12, 2.02):
            q.hop("kim-loai", 0, -.015, -.02, .09, .03, .22, SAT, .008)
            q.ong("kim-loai", [(0, -.03, .14), (0, -.10, .17), (0, -.13, .12)], .009, SAT, 6)
            q.tien("kim-loai", [(.075, .09), (.06, .115), (.02, .14), (0, .14)], SAT, 12, (0, -.13, 0))
            q.tien("den", [(0, -.055), (.032, -.045), (.045, 0), (.045, .05), (.03, .09)], "#ffcf8a", 12, (0, -.13, 0))
        q.den.append(((s * 2.34, MT - .36, 1.98), 3.5, .05))


def dung(hang):
    q = Quan(hang)
    for f in (khung_nha, mat_truoc, bien_hieu, mai_hien, ben_trong, tang_lau, mai_nha, ngoai_hien):
        n = q.tam_giac()
        f(q)
        print(f"  {f.__name__:12} {q.tam_giac() - n:6} tam giác")
    return q
