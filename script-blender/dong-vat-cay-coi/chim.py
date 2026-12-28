"""Chim và gia cầm nguyên con có động tác: sếu đầu đỏ, cò trắng, gà mái, gà con, ngỗng, công...

Chạy: python script-blender/dong-vat-cay-coi/chim.py [tên ...]
Con đang bay: gốc toạ độ nằm giữa hai vai, bụng thấp hơn y = 0.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thu import *
from thu import _bl

HOANG, QUE = "dong-vat/hoang-da", "dong-vat/lang-que"


def _hinh(v):
    """Từ trục Blender về trục hình."""
    return np.array([v[0], v[2], -v[1]])


class Chim(Thu):
    def __init__(self, ten, cho):
        super().__init__(ten, cho, bo="chim-moi")

    # ----- hình -----
    def long(self, P, n, rong, c, c2=None, nhon=.35, goc=.45, lech=.06, vong=.12, vien=None):
        """Một chiếc lông vũ rời dọc đường P (gốc ra chóp). n: hướng mặt phải; vong: sống lông gồ lên; vien: màu mép chóp."""
        P, n = np.array(P, float), np.array(n, float)
        m = len(P)
        t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        t /= t[-1]
        d = np.gradient(P, axis=0)
        g = np.cross(d, np.broadcast_to(n, P.shape))
        g /= np.linalg.norm(g, axis=1, keepdims=True) + 1e-9
        w = goc + (1 - goc) * np.minimum(1, t / .45) ** .8
        q = np.clip((t - .6) / .4, 0, 1)
        w = np.maximum(w * ((1 - q ** 2.2) ** .5 * (1 - nhon) + (1 - q ** 1.1) * nhon), .06 + .20 * (1 - nhon)) * rong / 2
        n = n / np.linalg.norm(n)
        V = np.stack([P - g * w[:, None], P + n * (vong * w)[:, None], P + g * w[:, None]], 1).reshape(-1, 3)
        F = [f for i in range(m - 1) for f in ([3 * i, 3 * i + 1, 3 * i + 4, 3 * i + 3], [3 * i + 1, 3 * i + 2, 3 * i + 5, 3 * i + 4])]
        if np.cross(V[1] - V[0], V[3] - V[0]) @ n < 0:
            F = [f[::-1] for f in F]
        u = np.stack([np.stack([.5 + s * .46 * w / (rong / 2), t], 1) for s in (-1, 0, 1)], 1).reshape(-1, 2)
        k = self.k
        C = cv.tron(c, c if c2 is None else c2, np.repeat(t, 3)) * (1 + cv.rng_uv.uniform(-lech, lech))
        if vien:
            q = (len_xuong(.72, 1, np.repeat(t, 3)) * .8)[:, None]
            C = C * (1 - q) + ma_mau(vien) * q
        C[1::3] *= .93
        k.them(V, F, C, uv=u * cv.bang_chat.CO_ANH["la-xanh"][0] * k.co_van)

    def canh_xep(self, W, z0, hang, R, theo=None, lun=.02, tl=1.0, lech=.08):
        """Cánh xếp áp sườn. W: (z, y tâm, nửa ngang, nửa cao) của mặt ngoài cánh, từ đuôi ra trước, có thể kéo quá thân.

        hang như con_vat.canh_gap: u (m) lui từ z0 về sau, v (m) leo từ sườn lên lưng. R: bán kính đổi v ra góc. tl: con nhỏ thì các lớp lông mỏng theo."""
        W = np.array(W, float)
        with self.k.chat("la-xanh"), self.k.theo(theo or hai_ben("canh")):
            for s in (1, -1):
                def m(u, v, ra):
                    yc, rx, ry = (np.interp(z0 - u, W[:, 0], W[:, i]) for i in (1, 2, 3))
                    g = min(1.46, v / R)
                    t = min(1, max(0, (g - .55) / .75))
                    ra = .003 * tl + ra * (1 - .75 * t) - .7 * lun * t
                    ra -= 1.7 * lun * min(1, max(0, 4 * lun - u) / (5 * lun)) ** 1.5 + .4 * lun * min(1, max(0, .15 - g) / .8)
                    return s * (rx + ra) * cos(g), y_(yc, ry, ra, g), z0 - u
                y_ = lambda yc, ry, ra, g: yc + (ry + ra) * sin(g)
                for q in hang:
                    q = dict(q)
                    n, a, b, d, l, lop = q.pop("n"), np.array(q.pop("tu")), np.array(q.pop("den")), np.array(q.pop("huong"), float), q.pop("dai"), q.pop("lop", 0)
                    for i in range(n):
                        e = i / max(1, n - 1)
                        cv.long_vu(self.k, m, a + (b - a) * e, d[0] + (d[1] - d[0]) * e, l[0] + (l[1] - l[0]) * e, lop=lop + .0012 * tl * i, lech=lech, **{"len_": .004 * tl, **q})

    def chan_tran(self, ten, P, r, ngon, c, c_vuot="#4a3a30", sau=.4, cao_sau=1.0, mang=False, toe=.5, canh=8, c_ban=None):
        """Cẳng chân trần và bàn chân. P: các điểm từ ống chân xuống khớp ngón (x, y, z); r: bán kính từng điểm; ngon: dài ngón giữa."""
        k = self.k
        with k.chat("son"), k.theo(self.quanh(f"{ten}_cang", f"{ten}_ong", f"{ten}_ban")):
            Q = noi_suy(np.c_[np.array(P, float), np.asarray(r, float)], 4)
            Q[:, 3] *= 1 + .05 * np.where(np.arange(len(Q)) % 2, 1, -1)  # khoanh vảy
            x, y, z = P[-1]
            e = r[-1]
            for s in (1, -1):
                k.ong(c, Q[:, :3] * (s, 1, 1), Q[:, 3], canh)
        with k.chat("son"), k.theo(hai_ben(f"{ten}_ban")):
            for s in (1, -1):
                L = [(-toe, ngon * .86), (0, ngon), (toe * .95, ngon * .88)] + ([(pi - .35, ngon * sau)] if sau else [])
                for i, (a, l) in enumerate(L):
                    d = np.array([s * sin(a), 0, cos(a)])
                    h = y + (cao_sau - 1) * e * 2 if i == 3 else y
                    q = np.array([(0, h), (.3, e * .95), (.58, e * .72), (.85, e * .5)])
                    D = np.array([d * l * a_ + (s * x, b_, z) for a_, b_ in noi_suy(q, 2)])
                    k.ong(c_ban or c, D, e * np.array([.95, .82, .86, .68, .74, .58, .5])[:len(D)], max(6, canh - 1))
                    k.ong(c_vuot, [D[-1] - d * l * .02, D[-1] + d * l * .09 + (0, e * .1, 0), D[-1] + d * l * .19 - (0, e * .42, 0)], [e * .42, e * .3, e * .05], 5)
                if mang:
                    A = [np.array([s * x, y * .9, z])] + [np.array([s * (x + sin(a) * ngon * q), e * .55, z + cos(a) * ngon * q]) for a, q in ((-toe, .84), (-toe / 2, .74), (0, .97), (toe / 2, .74), (toe * .95, .84))]
                    k.them(A, [[0, i, i + 1][::-s] for i in range(1, 5)], cv.mau(c_ban or c) * .9)

    def mo(self, y, z, dai, rong, cao, c, **kw):
        """Mỏ hai mảnh, mỏ dưới gắn xương `ham`."""
        dem = [0]

        def w(V):
            dem[0] += 1
            return {"ham" if dem[0] == 2 else "dau": np.ones(len(V))}
        with self.k.theo(w), self.k.chat("son"):
            cv.mo(self.k, y, z, dai, rong, cao, c, **kw)
        self.them_xuong("ham", (0, y - cao * .1, z - dai * .1), (0, y - cao * .3, z + dai * .8), "dau")
        self.chop = Vector(_bl((0, kw.get("y1") or y - cao * kw.get("cong", .25), z + dai)))

    # ----- cánh xoè -----
    def xuong_canh(self, J, dai_sc, r):
        """Xương cánh xoè, hai bên. J: [vai, khuỷu, cổ tay, đầu bàn tay] bên trái (x, y, z); r: bán kính cánh tay ở bốn khớp. Gọi trước da()."""
        self.J = J = np.array(J, float)
        h = J[3] - J[2]
        N = np.r_[J, [J[3] + h / np.linalg.norm(h) * dai_sc * .8]]
        for s, b in HAI_BEN:
            tr = "nguc" if "nguc" in self.X else "than"
            for i in range(4):
                tr = self.them_xuong(f"canh_{i + 1}_{b}", N[i] * (s, 1, 1), N[i + 1] * (s, 1, 1), tr, (r[i], r[i + 1]) if i < 3 else None)

    def tay_canh(self, r, det=.62, vao=.06, canh=12):
        """Khối cánh tay có lông phủ, để hoà vào thân. Trả về hai lưới."""
        P = noi_suy(np.c_[self.J, np.asarray(r, float)], 5)
        g = P[0].copy()
        P = np.r_[[g * (0, 1, 1, 1.0) + (max(0, g[0] - vao), 0, 0, 0)], P]
        a = np.linspace(0, tau, canh, endpoint=False)
        V = np.concatenate([p[:3] + np.stack([0 * a, p[3] * det * np.sin(a), p[3] * np.cos(a) - p[3] * .5], 1) for p in P] + [P[:1, :3], P[-1:, :3] + (P[-1, 3] * .4, 0, 0)])
        m, n = canh, len(P)
        F = [[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j] for i in range(n - 1) for j in range(m)]
        F += [[(j + 1) % m, j, n * m] for j in range(m)] + [[(n - 1) * m + j, (n - 1) * m + (j + 1) % m, n * m + 1] for j in range(m)]
        return doi((V, [f[::-1] for f in F]))

    def long_canh(self, tc, sc, phu, mau_, goc=1.25, vong=.05, vuot=.03, duoi_canh=None, x0=None, dot=6, day=.004, tl=1.0):
        """Lông cánh xoè. tc: lông thứ cấp dict(n, dai (trong, ngoài), rong); sc: lông sơ cấp dict(n, dai [các mốc trong ra ngoài], rong, nhon).

        phu: các hàng lông phủ [(n, tỉ lệ dài, lùi, rộng, màu, màu chóp)]. mau_: (thứ cấp, chóp, sơ cấp, chóp). goc: hướng lông sơ cấp ngoài cùng, 0 là ra sau."""
        J = self.J
        S = noi_suy(J, 8)
        ds = np.linspace(0, 3, len(S))
        song = lambda q: np.array([np.interp(q, ds, S[:, i]) for i in range(3)])
        x0 = J[0][0] * .55 if x0 is None else x0
        cung = max(np.max(tc["dai"]), 1e-3)

        def diem(q, h, dai, lui, ra, len_t, dot=dot):
            g = song(q) if q >= 0 else np.array([x0 + (J[0][0] - x0) * (1 + q), J[0][1], J[0][2]])
            t = np.array([0, .28, .60, .82, .94, 1.0]) if dot == 6 else np.array([0, .4, .78, 1.0])
            P = g + np.array([0, 0, -lui]) + np.outer(t * dai, [sin(h), 0, -cos(h)])
            sau = (t * dai * cos(h) + lui) / cung
            P[:, 1] += ra - vong * sau ** 2 + len_t * t ** 2
            return P

        def w(q, dai=None, g=None):  # cả chiếc lông đi theo chỗ nó mọc; lông sơ cấp uốn ở chóp
            def f(V, b="T"):
                a = [1.0, *(float(len_xuong(i - .16, i + .16, q)) for i in (1, 2))]
                b = "T" if V[:, 0].mean() > 0 else "P"
                o = np.ones(len(V))
                kq = {f"canh_1_{b}": o * (1 - a[1]), f"canh_2_{b}": o * a[1] * (1 - a[2]), f"canh_3_{b}": o * a[1] * a[2]}
                if dai:
                    m = len_xuong(.2, 1.0, np.linalg.norm(V - g * ((1 if b == "T" else -1), 1, 1), axis=1) / dai)
                    kq[f"canh_4_{b}"], kq[f"canh_3_{b}"] = kq[f"canh_3_{b}"] * m, kq[f"canh_3_{b}"] * (1 - m)
                return kq
            return f

        def ve(q, h, dai, lui, ra, len_t, rong, c, c2, so_cap=False, **kw):
            P = diem(q, h, dai, lui, ra, len_t, 4 if dai < .45 * cung else dot)
            with self.k.theo(w(q, dai if so_cap else None, P[0])):
                for s in (1, -1):
                    self.long(P * (s, 1, 1), (0, 1, 0), rong, c, c2, **kw)
        huong = lambda q: .06 + .12 * len_xuong(1, 2, q) if q < 2 else .18 + (goc - .18) * ((q - 2) / 1.0) ** .85
        with self.k.chat("la-xanh"):
            n = tc["n"]
            for i in range(n):
                q = -.9 + 2.85 * i / (n - 1)
                ve(q, huong(max(0, q)), np.interp(i / (n - 1), np.linspace(0, 1, len(tc["dai"])), tc["dai"]), .01 * tl, -.0006 * tl * i, 0, tc["rong"], mau_[0], mau_[1], nhon=tc.get("nhon", .15), vong=.06, lech=.05)
            n = sc["n"]
            for i in range(n):
                a = i / (n - 1)
                q = 2.0 + 1.0 * a
                ve(q, huong(q), np.interp(a, np.linspace(0, 1, len(sc["dai"])), sc["dai"]), .006 * tl, -.0006 * tl * (i + tc["n"]), vuot * a, sc["rong"] * (1 - .25 * a), mau_[2], mau_[3], True, nhon=sc.get("nhon", .5) * (.4 + .6 * a), vong=.06, lech=.05)
            for h_, (n, l, lui, rong, c, c2) in enumerate(phu):
                for i in range(n):
                    q = -.8 + 3.75 * i / (n - 1)
                    ld = np.interp(q, [-1, 2, 3], [tc["dai"][0], tc["dai"][-1], sc["dai"][0] * .9])
                    cc, cc2 = (c, c2) if isinstance(c, str) else (c[0], c2[0]) if q < 2.05 else (c[1], c2[1])
                    ve(q, huong(max(0, q)) * .92, l * ld, lui, day * (h_ + 1.2), 0, rong, cc, cc2, nhon=.05, vong=.06, lech=.05)
            for n, l, lui, rong, c, c2 in duoi_canh or []:
                for i in range(n):
                    q = -.6 + 3.5 * i / (n - 1)
                    ve(q, huong(max(0, q)) * .92, l * np.interp(q, [-1, 2, 3], [tc["dai"][0], tc["dai"][-1], sc["dai"][0] * .9]), lui, -day * 2.2, 0, rong, c, c2, nhon=.05, vong=-.06, lech=.04)

    def vo(self, p, u, bien=.5, nang=.10, gap=.45, uon=.24, xoan=.12):
        """Một nhịp vỗ: 0 tới .5 đập xuống, .5 tới 1 kéo lên, cánh gập lại lúc lên."""
        for s, b in HAI_BEN:
            x, len_ = sin(tau * u), max(0, -sin(tau * (u - .02))) ** 1.3
            p.xoay(f"canh_1_{b}", xoan * x, -s * (nang + bien * cos(tau * u)), s * .55 * gap * len_)
            p.xoay(f"canh_2_{b}", 0, -s * (.05 + uon * sin(tau * u - .25)), -s * .95 * gap * len_)
            p.xoay(f"canh_3_{b}", .05 * x, -s * (.9 * uon * sin(tau * u - .45)), s * 1.3 * gap * len_)
            p.xoay(f"canh_4_{b}", 0, -s * (1.3 * uon * sin(tau * u - .6)), s * .3 * gap * len_)

    # ----- động tác -----
    def buoc(self, p, t, sai, nhac, nhun=.015, dat=.62, nga=.40, got=.6, cup=.9, treo=.25, lech=0.0):
        """Bước chân chim. Khớp ống chân luôn chĩa ra SAU: lúc nhấc, ống chân treo gần thẳng đứng, ngón cụp lại. treo: ống ngả ra trước giữa nhịp nhấc; lech: bàn chân đặt vào sát đường giữa (m)."""
        p.doi("goc", z=p.d.get("goc", Vector()).z - nhun + nhun * .6 * cos(2 * tau * t))
        for c, l in zip(self.chan, (0, .5)):
            f, vao = (t + l) % 1, -c["s"] * lech
            if f < dat:
                u = f / dat
                self.dat_chan(p, c, vao, -sai + 2 * sai * u, 0, -nga + 2 * nga * u, got * muot(.72, 1, u))
            else:
                u = (f - dat) / (1 - dat)
                m, h = muot(0, 1, u), sin(pi * u) ** .9
                self.dat_chan(p, c, vao, sai - 2 * sai * m, nhac * h, nga - 2 * nga * m + treo * h, got * (1 - m) + cup * h * (1 - .3 * u))

    def co_toi(self, p, dich, gat=0.0, quay=0.0, nghieng=0.0, goi=0.0, ten="co", tip=False):
        """Đưa khớp đầu (hay chóp mỏ, nếu tip) tới `dich` (trục hình, m) bằng cách uốn chuỗi xương cổ; đầu gật `gat`, quay `quay` theo trục thế giới.

        goi: uốn mồi, dương thì cổ võng ra trước, âm thì võng ra sau."""
        so = sum(b.startswith(ten + "_") for b in self.X)
        cha = self.X[f"{ten}_1"][2]
        M = p.bien(cha)
        N = [Vector(_bl(self.X[f"{ten}_{i + 1}"][0])) for i in range(so)] + [Vector(_bl(self.X["dau"][0]))]
        L = [(N[i + 1] - N[i]).length for i in range(so)]
        Rd = Matrix.Rotation(quay, 3, "Z") @ Matrix.Rotation(nghieng, 3, "Y") @ Matrix.Rotation(gat, 3, "X")
        D = Vector(_bl(dich))
        if tip:
            D = D - Rd @ (self.chop - N[-1])
        Q = [M @ q for q in N]
        if goi:
            Q = [q + Vector((0, -goi * sin(pi * i / so), 0)) for i, q in enumerate(Q)]
        g = Q[0].copy()
        for _ in range(24):
            Q[-1] = D.copy()
            for i in range(so - 1, -1, -1):
                Q[i] = Q[i + 1] + (Q[i] - Q[i + 1]).normalized() * L[i]
            Q[0] = g.copy()
            for i in range(so):
                Q[i + 1] = Q[i] + (Q[i + 1] - Q[i]).normalized() * L[i]
        tr = M.to_quaternion().to_matrix()
        for i in range(so):
            R = (N[i + 1] - N[i]).rotation_difference(Q[i + 1] - Q[i]).to_matrix()
            p.q[f"{ten}_{i + 1}"] = tr.inverted() @ R
            tr = R
        p.q["dau"] = tr.inverted() @ Rd

    @property
    def dau0(self):
        return np.array(self.X["dau"][0])

    @property
    def chop0(self):
        return _hinh(self.chop)


def nhip(u, *moc):
    """Tuyến tính mềm qua các mốc (t, giá trị)."""
    v = moc[0][1]
    for (a, x), (b, y) in zip(moc, moc[1:]):
        v += (y - x) * muot(a, b, u)
    return v


def dam(u, *luc, rong=.05):
    """Nhịp chớp nhanh quanh từng thời điểm: 0 tới 1 rồi về 0."""
    return max(max(0, cos(pi / 2 * min(1, abs(u - x) / rong))) for x in luc)


def gat_dau(u, giu=.62):
    """Đầu gà, chim câu lúc đi: đứng yên so với đất (lùi dần so với thân) rồi thót ra trước; hai lần mỗi vòng. Trả về -1 tới 1."""
    f = (2 * u + .1) % 1
    return 1 - 2 * f / giu if f < giu else -1 + 2 * muot(giu, 1, f)


def mau_tren(C, w, c):
    """Phủ màu c lên C theo trọng số w (0 tới 1)."""
    return C * (1 - w[:, None]) + ma_mau(c) * w[:, None]


def bau_mau(V, tam, r, mem=.25):
    """Trọng số một mảng hình bầu (đối xứng hai bên)."""
    d = np.sqrt((((np.c_[np.abs(V[:, 0]), V[:, 1:]] - tam) / r) ** 2).sum(1))
    return np.clip((1 + mem - d) / (2 * mem), 0, 1)


def mao_la(k, y, z, dai, cao, rang, c, day=.004, sau=.35):
    """Mào lá răng cưa dọc đỉnh đầu, từ z - dai*sau tới trước. y: đỉnh đầu."""
    m = 2 * rang + 1
    a = np.linspace(-sau, 1 - sau, m) * dai + z
    q = np.linspace(0, 1, m)
    than_ = np.sin(pi * np.clip(q * .86 + .10, 0, 1)) ** .7
    tren = y + cao * than_ * np.where(np.arange(m) % 2, 1, .62)
    for s in (1, -1):
        V = [(s * day * .8, y - cao * .30, b) for b in a] + [(s * day * .55, y * .5 + h * .5, b) for b, h in zip(a, tren)] + [(0, h, b) for b, h in zip(a, tren)]
        F = [[r * m + i, r * m + i + 1, (r + 1) * m + i + 1, (r + 1) * m + i] for r in range(2) for i in range(m - 1)]
        k.them(V, [f[::-1] for f in F] if s > 0 else F, c)


def vanh_long(t, P, r, dai, rong, n, c, c2, so=5, ra=.25, nhon=.5, theo=("co", "nguc"), lech=.08, vien=None):
    """Lông mã cổ: các vòng lông rủ dọc đường cổ P [(y, z)] từ trên xuống, ôm bán kính r [(ngang, dọc)]. dai: (trên, dưới)."""
    P, r = np.array(P, float), np.array(r, float)
    e = np.linspace(0, len(P) - 1, so)
    lay = lambda A, x: np.array([np.interp(x, np.arange(len(A)), A[:, i]) for i in range(A.shape[1])])
    with t.k.chat("la-xanh"), t.k.theo(t.quanh(*theo)):
        for h, x in enumerate(e):
            y, z = lay(P, x)
            d = lay(P, min(len(P) - 1, x + .4)) - lay(P, max(0, x - .4))
            d /= np.linalg.norm(d)
            f, l = h / max(1, so - 1), dai[0] + (dai[1] - dai[0]) * h / max(1, so - 1)
            a, b = lay(r, x)
            a2, b2 = lay(r, min(len(P) - 1, x + l / (np.linalg.norm(P[-1] - P[0]) + 1e-9) * (len(P) - 1)))
            truoc = np.array([0, -d[1], d[0]]) * (1 if d[0] < 0 else -1)  # vuông góc trục cổ, phía trước
            for i in range(n):
                g = (i + .5 * (h % 2)) * tau / n + .001
                v = np.array([sin(g), 0, 0]) * 1.0
                N = v + truoc * -cos(g)
                g0 = np.array([0, y, z]) + v * a + truoc * -cos(g) * b
                g1 = np.array([0, y + d[0] * l, z + d[1] * l]) + v * (a2 + ra * l) + truoc * -cos(g) * (b2 + ra * l)
                t.long([g0, g0 * .5 + g1 * .5 + N * l * .05, g0 * .12 + g1 * .88, g1 - N * l * .02], N, rong * (.8 + .4 * f), c, c2, nhon=nhon, goc=.6, lech=lech, vien=vien)


def seu_mau(V, dau, truc_co):
    """Màu sếu đầu đỏ: thân xám tro, cổ trên và đầu đỏ trần, đỉnh đầu và mảng tai xám. truc_co: khoảng cách dọc cổ tính từ gáy (hàm V)."""
    C = to_mau(V, "#7f858b", [((0, .80, -.05), (.16, .10, .5), "#6f757b", .5)], co=.10, bien=.10)
    s = truc_co(V)
    q = len_xuong(.205, .150, s + .012 * np.sin(V[:, 0] * 160 + V[:, 1] * 90))[:, None]
    do = ma_mau("#94251c") * (1 + .10 * np.sin(s * 260)[:, None])
    C = C * (1 - q) + do * q
    v = len_xuong(.33, .22, s)[:, None] * (1 - q) * .45  # cổ nhạt dần sát chỗ đỏ
    C = C * (1 - v) + ma_mau("#aab0b3") * v
    Q = V - dau
    a = np.sqrt((Q[:, 0] / .021) ** 2 + ((Q[:, 1] - .030) / .0135) ** 2 + ((Q[:, 2] - .032) / .036) ** 2)
    b = np.sqrt(((np.abs(Q[:, 0]) - .03) / .014) ** 2 + ((Q[:, 1] - .003) / .0085) ** 2 + ((Q[:, 2] - .008) / .012) ** 2)
    for d, c in ((a, "#a3aaa0"), (b, "#858c8d")):
        q = len_xuong(1.15, .85, d)[:, None]
        C = C * (1 - q) + ma_mau(c) * q
    return C


def dau_seu(y, z, s=1.0):
    """Khối đầu sếu, cò từ gáy ra gốc mỏ; (y, z): khớp đầu."""
    return loft([(y + a * s, z + b * s, *(q * s for q in r)) for a, b, *r in [(-.012, -.022, .016, .014, .018), (.004, -.004, .0255, .025, .027), (.009, .024, .0285, .0275, .0275), (.004, .054, .0245, .0215, .0235), (-.003, .080, .0165, .0155, .0175), (-.006, .098, .0115, .0115, .0125)]], 20)


def seu_dau_do():
    """Sếu đầu đỏ phương Đông (Tràm Chim): cao 1,55 m, chân dài hồng đỏ, lông tam cấp rủ che đuôi."""
    t = Chim("seu-dau-do", HOANG)
    k = t.k
    DY, DZ = 1.500, .292
    CO = [(.955, .215), (1.06, .275), (1.18, .272), (1.30, .252), (1.41, .255), (DY, DZ)]
    P = [(.055, .80, .0), (.072, .70, .10), (.068, .345, -.035), (.068, .022, .0), (.068, .010, .095)]
    t.xuong_song([("than", (0, .82, 0), (0, .88, .20), "goc", None), ("hong", (0, .84, -.02), (0, .82, -.32), "than", (.14, .06)), ("nguc", (0, .87, -.02), (0, .92, .17), "than", (.15, .11)), ("duoi", (0, .84, -.33), (0, .78, -.52), "hong", None)])
    n = t.chuoi_xuong("co", [(0, *q) for q in CO], "nguc", (.075, .045, .034, .03, .028), 7)
    t.them_xuong("dau", (0, DY, DZ), (0, DY + .004, DZ + .09), f"co_{n}", (.03, .02))
    t.them_chan("chan", P, "than", (.055, .055, .014, .012, .012), truoc=False)
    for s, b in HAI_BEN:
        t.them_xuong(f"canh_{b}", (s * .10, .93, .12), (s * .11, .86, -.35), "nguc")
    than = loft([(.80, -.44, .012, .012, .012), (.815, -.38, .045, .035, .045), (.84, -.26, .095, .078, .095), (.862, -.12, .13, .105, .135), (.875, .02, .138, .112, .15), (.89, .13, .118, .105, .14), (.925, .205, .085, .085, .108), (.985, .252, .056, .056, .068), (1.06, .275, .042, .042, .047), (1.18, .272, .033, .033, .034), (1.30, .252, .028, .028, .029), (1.41, .255, .0255, .0255, .0265), (1.475, .277, .0245, .025, .0255), (DY, DZ + .012, .022, .022, .022)], 24)
    dau = dau_seu(DY, DZ)
    dui = ong_chan([(.055, .83, .05, .05, .06, .05), (.066, .74, .060, .054, .065, .062), (.070, .64, .045, .042, .047, .050), (.070, .56, .020, .025, .027, .029), (.069, .50, .004, .0150, .0155, .016), (.069, .47, -.004, .011, .011, .011)])
    co_ = noi_suy(np.array(CO), 8)
    dc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(co_, axis=0), axis=1))]

    def doc(V):  # đường dài dọc cổ tính từ gáy xuống
        i = np.argmin(((V[:, None, 1:] - co_) ** 2).sum(2), 1)
        return dc[-1] - dc[i]
    t.da([than, dau, *dui], .0055, 6400, [(.80, -.42), (.87, 0), (.95, .23), (1.2, .27), (1.44, .26), (DY, .32), (DY, .39)], co=.30, muot=4, chat="vay", to=lambda V: seu_mau(V, np.array([0, DY, DZ]), doc),
         tao=[((.0275, DY + .010, DZ + .038), .010, -.004), ((.025, DY + .021, DZ + .040), (.010, .005, .016), .002)])
    t.mat(.0245, DY + .0095, DZ + .039, .0062, huong=(1, .06, .28), con="#d8642a", mi="#6e1a14", dai=1.3)
    t.mo(DY - .004, DZ + .092, .165, .0098, .0165, "#87866c", c2="#767560", cong=.55)

    W = [(-.66, .70, .012, .03), (-.50, .775, .035, .05), (-.36, .822, .075, .075), (-.22, .85, .116, .096), (-.08, .866, .137, .110), (.02, .876, .137, .110), (.08, .884, .127, .104), (.13, .892, .110, .098), (.18, .905, .088, .086)]
    x, x2, den = "#8d9399", "#7b8187", "#2b2e33"
    t.canh_xep(W, .15, [
        dict(n=8, tu=(.36, -.035), den=(.34, .06), huong=((1, -.04), (1, -.10)), dai=(.36, .30), rong=.048, c="#4a4e54", c2=den, nhon=.6),
        dict(n=10, tu=(.18, -.075), den=(.24, .10), huong=((1, .02), (1, -.03)), dai=(.31, .30), rong=.056, c=x2, c2="#6a7077", lop=.004, nhon=.3),
        dict(n=10, tu=(.10, -.085), den=(.12, .125), huong=((1, .0), (1, .02)), dai=(.20, .20), rong=.052, c=x, c2=x2, lop=.010, nhon=.15),
        dict(n=9, tu=(.045, -.075), den=(.05, .125), huong=((1, -.05), (1, .04)), dai=(.135, .135), rong=.046, c="#92989d", c2=x, lop=.016, nhon=.05),
        dict(n=8, tu=(.0, -.055), den=(-.005, .11), huong=((1, -.08), (1, .05)), dai=(.095, .095), rong=.042, c="#949a9f", c2="#8b9197", lop=.021, nhon=0)], R=.118)
    with k.chat("la-xanh"), k.theo(hai_ben("canh")):  # lông tam cấp: mọc ở lưng, rủ cong che đuôi
        for s in (1, -1):
            for i in range(11):
                a = i / 10
                x0, y0, z0 = .100 - .087 * a, .938 + .048 * a, -.075 - .015 * a
                l = .53 - .10 * abs(a - .45)
                S = [(s * x0, y0, z0), (s * (x0 + .006), y0 - .012, z0 - l * .3), (s * (x0 * .92), y0 - .075 - .015 * a, z0 - l * .62), (s * x0 * .78, y0 - .20, z0 - l * .86), (s * x0 * .62, y0 - .33 + .03 * a, z0 - l * .97)]
                t.long(noi_suy(S, 2), (s * (1.1 - a), .55 + .5 * a, -.35), .058, "#959ba0", "#b3b8bb" if i % 3 else "#a0a6aa", nhon=.75, goc=.5, lech=.05)
    with k.chat("la-xanh"), k.theo("duoi"):
        for i in range(9):
            a = (i - 4) / 4
            t.long([(a * .03, .838 - .012 * abs(a), -.34), (a * .05, .80 - .015 * abs(a), -.46), (a * .062, .745 - .02 * abs(a), -.565)], (a * .4, 1, -.4), .05, "#80868c", "#5d6268", nhon=.2)
    t.chan_tran("chan", [(.069, .50, .004), (.069, .43, -.015), (.068, .372, -.032), (.068, .345, -.036), (.068, .315, -.032), (.068, .20, -.018), (.068, .07, -.004), (.068, .022, .0)], [.0125, .0105, .0135, .0165, .0135, .0095, .0098, .0125], .105, "#a94a4d", sau=.36, cao_sau=1.5)

    d0 = t.dau0

    def dung(p, u):
        h, q = sin(tau * u), nhip(u, (.10, 0), (.18, 1), (.42, 1), (.50, -1), (.80, -1), (.88, 0))
        p.gian("nguc", 1 + .012 * sin(2 * tau * u), 1)
        t.dung_yen(p)
        t.co_toi(p, d0 + (.018 * q, -.012 + .010 * h, -.012 * abs(q)), .05 * h + .06 * abs(q), .62 * q)
        p.xoay("duoi", 0, 0, .10 * dam(u, .55, .60, rong=.03))
        chop_mat(p, u, (.16, .46, .84))

    def di(p, u):
        p.xoay("than", .02 * sin(2 * tau * u), .025 * sin(tau * u), .03 * sin(tau * u))
        t.buoc(p, u, .17, .15, .012, nga=.42, got=.7, cup=.8)
        g = sin(2 * tau * u - .5)
        t.co_toi(p, d0 + (0, -.015 - .008 * cos(2 * tau * u), .015 + .034 * g), .05 + .03 * g)
        chop_mat(p, u, (.4,))

    def mo_an(p, u):
        c = nhip(u, (.0, 0), (.20, 1), (.78, 1), (1, 0))
        g = dam(u, .26, .40, .47, .66, rong=.045)
        ngang = .10 * nhip(u, (.28, 0), (.36, 1), (.50, 1), (.62, -1), (.72, -1), (.86, 0))
        p.doi("goc", y=.035 * c, z=.004 * c)
        p.xoay("than", .58 * c, 0, ngang * .8)
        t.dung_yen(p)
        dich = t.chop0 * (1 - c) + np.array([ngang * 1.6, .055, .50]) * c
        dich += (0, .02 * sin(pi * c), .24 * sin(pi * c))
        dich[1] -= .050 * g
        t.co_toi(p, dich, 1.15 * c + .06 * g, ngang * 1.2, goi=.10 * c, tip=True)
        p.xoay("ham", .16 * dam(u, .29, .43, .50, .69, rong=.02) + .10 * dam(u, .33, .55, rong=.02))
        chop_mat(p, u, (.12, .56, .9))

    def keu(p, u):
        c = nhip(u, (.04, 0), (.20, 1), (.80, 1), (.97, 0))
        keu_ = [(.26 + .085 * i) for i in range(6)]
        g = dam(u, *keu_, rong=.040) * c
        p.xoay("than", -.16 * c - .02 * g)
        p.gian("nguc", 1 + .05 * g, 1 + .02 * g)
        t.dung_yen(p)
        t.co_toi(p, d0 + (0, .035 * c + .006 * g, -.10 * c - .012 * g), -.88 * c - .06 * g)
        p.xoay("ham", .30 * g + .03 * c)
        for s, b in HAI_BEN:
            p.xoay(f"canh_{b}", .10 * c + .05 * g, -s * (.05 * c + .06 * g))
        p.xoay("duoi", -.1 * g)
        chop_mat(p, u, (.12, .9))

    t.dien("Dung tho", dung, 120, 2)
    t.dien("Di", di, 36)
    t.dien("Mo an", mo_an, 120)
    t.dien("Keu", keu, 96)
    t.xong()


def seu_bay():
    """Sếu đầu đỏ đang bay: cổ và chân duỗi thẳng, sải cánh 2,4 m, lông sơ cấp sẫm xoè như ngón tay."""
    t = Chim("seu-bay", HOANG)
    k = t.k
    DY, DZ = .010, .745
    CO = [(-.005, .20), (-.022, .34), (-.025, .50), (-.012, .64), (DY, DZ)]
    t.xuong_song([("than", (0, 0, 0), (0, .02, .18), "goc", None), ("nguc", (0, 0, 0), (0, .0, .18), "than", (.14, .10)), ("hong", (0, 0, -.03), (0, .0, -.36), "than", (.14, .05)), ("duoi", (0, .0, -.36), (0, .0, -.56), "hong", None)])
    n = t.chuoi_xuong("co", [(0, *q) for q in CO], "nguc", (.06, .04, .032, .028), 6)
    t.them_xuong("dau", (0, DY, DZ), (0, DY + .004, DZ + .09), f"co_{n}", (.03, .02))
    for s, b in HAI_BEN:
        t.them_xuong(f"chan_{b}", (s * .05, -.06, -.22), (s * .034, -.045, -.60), "hong", (.045, .012))
        t.them_xuong(f"cang_{b}", (s * .034, -.045, -.60), (s * .030, -.035, -.90), f"chan_{b}", .010)
        t.them_xuong(f"ban_{b}", (s * .030, -.035, -.90), (s * .030, -.045, -1.0), f"cang_{b}", .012)
    r = [.066, .040, .026, .014]
    t.xuong_canh([(.085, .045, .115), (.36, .062, .045), (.68, .055, .125), (.85, .045, .085)], .42, (.05, .035, .028, .02))
    than = loft([(.0, -.47, .012, .010, .010), (.0, -.41, .045, .030, .035), (.0, -.28, .092, .062, .080), (.0, -.12, .125, .086, .118), (.0, .03, .128, .092, .125), (-.002, .14, .100, .082, .105), (-.008, .23, .062, .058, .072), (-.018, .32, .042, .040, .046), (-.026, .46, .031, .030, .032), (-.018, .60, .026, .0255, .0265), (DY - .008, .70, .0245, .0245, .025), (DY, DZ + .012, .022, .022, .022)], 24)
    dui = doi(loft([(.045, -.055, -.17, .042, .05, .055), (.046, -.062, -.28, .040, .040, .045), (.042, -.058, -.38, .026, .026, .028), (.038, -.052, -.45, .014, .014, .015), (.036, -.050, -.49, .010, .010, .010)], 12, 3))
    co_ = noi_suy(np.array(CO), 8)
    dc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(co_, axis=0), axis=1))]

    def to(V):
        i = np.argmin(((V[:, None, 1:] - co_) ** 2).sum(2), 1)
        return seu_mau(V, np.array([0, DY, DZ]), lambda V: np.where(np.abs(V[:, 0]) > .1, 9, dc[-1] - dc[i]))
    t.da([than, dau_seu(DY, DZ), *dui, *t.tay_canh(r)], .0058, 6000, [(.0, -.45), (.0, 0), (-.02, .4), (DY, .74), (DY, .84)], co=.30, muot=4, chat="vay", to=to,
         tao=[((.0275, DY + .010, DZ + .038), .010, -.004), ((.025, DY + .021, DZ + .040), (.010, .005, .016), .002)])
    t.mat(.0245, DY + .0095, DZ + .039, .0062, huong=(1, .06, .28), con="#d8642a", mi="#6e1a14", dai=1.3)
    t.mo(DY - .004, DZ + .092, .165, .0098, .0165, "#87866c", c2="#767560", cong=.55)
    x, x2, den = "#8d9399", "#7b8187", "#2b2e33"
    t.long_canh(dict(n=17, dai=(.31, .35, .36, .36), rong=.098), dict(n=10, dai=(.38, .43, .47, .47, .42), rong=.076, nhon=.6), [
        (18, .60, .012, .090, (x, "#4a4e54"), (x2, "#3a3d43")), (18, .38, .006, .082, ("#92989d", "#5a5f65"), (x, "#4a4e54")), (18, .22, -.004, .075, "#949a9f", "#8b9197")],
        ("#9aa0a4", "#858b91", "#3a3d43", den), goc=1.22, vong=.045, vuot=.05, duoi_canh=[(15, .52, .01, .098, "#9aa0a5", "#8d9398")])
    with k.chat("la-xanh"), k.theo("duoi"):
        for h, (m, l) in enumerate(((11, .24), (9, .15))):
            for i in range(m):
                a = (i - (m - 1) / 2) / ((m - 1) / 2)
                t.long([(a * .03, .012 + .006 * h - .010 * a * a, -.34), (a * .055, .010 + .006 * h - .014 * a * a, -.34 - l * .5), (a * .085, .002 + .006 * h - .02 * a * a, -.34 - l * (1 - .08 * a * a))], (a * .4, 1, 0), .055, "#80868c", "#5d6268", nhon=.15)
    with k.chat("son"), k.theo(t.quanh("chan", "cang", "ban")):
        c = "#a94a4d"
        for s in (1, -1):
            P = noi_suy([(.036, -.050, -.47, .0115), (.035, -.047, -.55, .011), (.034, -.045, -.60, .0155), (.033, -.044, -.64, .011), (.031, -.040, -.78, .0092), (.030, -.036, -.89, .0115)], 3)
            k.ong(c, P[:, :3] * (s, 1, 1), P[:, 3], 8)
            for a, l in ((-.13, .10), (.02, .115), (.16, .10)):
                Q = noi_suy([(.030, -.036, -.885, .0085), (.030 + a * l * .5, -.046, -.885 - l * .5, .0070), (.030 + a * l, -.062, -.885 - l, .0045), (.030 + a * l * 1.1, -.070, -.885 - l * 1.13, .0008)], 2)
                k.ong(c, Q[:, :3] * (s, 1, 1), Q[:, 3], 6)

    d0 = t.dau0

    def chan(p, x):
        for s, b in HAI_BEN:
            p.xoay(f"chan_{b}", x)
            p.xoay(f"cang_{b}", .8 * x)

    def bay(p, u):
        n_ = -cos(tau * u - .5)
        p.doi("goc", z=.035 * n_)
        p.xoay("than", -.035 * sin(tau * u - .3))
        t.vo(p, u, .56, .10, .42, .15)
        t.co_toi(p, d0 + (0, .010 * n_, 0), .02 * n_)
        p.xoay("duoi", .10 * sin(tau * u - .8))
        chan(p, -.03 * sin(tau * u - 1.0))

    def luon(p, u):
        h = sin(tau * u)
        p.doi("goc", z=.02 * sin(2 * tau * u), x=.03 * h)
        p.xoay("than", .015 * cos(tau * u), .10 * h, 0)
        for s, b in HAI_BEN:
            g = .02 * sin(2 * tau * u + s)
            p.xoay(f"canh_1_{b}", 0, -s * (.10 + g), 0)
            p.xoay(f"canh_2_{b}", 0, s * .05, 0)
            p.xoay(f"canh_3_{b}", 0, -s * .05, s * .06)
            p.xoay(f"canh_4_{b}", 0, -s * (.16 + g + .012 * sin(9 * tau * u + s)), 0)
        t.co_toi(p, d0 + (.03 * h, .0, 0), .04, .10 * sin(tau * u + .6))
        p.xoay("duoi", .03 * h, .10 * h)
        chan(p, .01 * h)
        chop_mat(p, u, (.4, .8))

    t.dien("Bay vo canh", bay, 28)
    t.dien("Luon", luon, 120, 2)
    t.xong()


def co_trang():
    """Cò trắng nhỏ: cao chừng 0,55 m, cổ chữ S, mỏ đen, chân đen ngón vàng, lông cườm rủ sau gáy và lưng."""
    t = Chim("co-trang", HOANG)
    k = t.k
    DY, DZ = .522, .104
    CO = [(.330, .078), (.350, .114), (.388, .127), (.425, .106), (.462, .085), (.498, .085), (DY, DZ)]
    P = [(.020, .292, -.010), (.027, .252, .030), (.025, .138, -.014), (.025, .0075, .0), (.025, .004, .050)]
    t.xuong_song([("than", (0, .295, -.02), (0, .315, .06), "goc", None), ("hong", (0, .295, -.02), (0, .275, -.12), "than", (.055, .024)), ("nguc", (0, .305, -.01), (0, .325, .065), "than", (.056, .042)), ("duoi", (0, .272, -.12), (0, .252, -.20), "hong", None)])
    n = t.chuoi_xuong("co", [(0, *q) for q in CO], "nguc", (.030, .018, .014, .013, .012), 8)
    t.them_xuong("dau", (0, DY, DZ), (0, DY + .002, DZ + .035), f"co_{n}", (.013, .010))
    t.them_chan("chan", P, "than", (.021, .020, .0055, .005, .005), truoc=False)
    for s, b in HAI_BEN:
        t.them_xuong(f"canh_{b}", (s * .038, .332, .045), (s * .04, .30, -.13), "nguc")
    than = loft([(.258, -.160, .005, .005, .005), (.264, -.135, .020, .014, .017), (.279, -.085, .037, .031, .036), (.291, -.035, .049, .042, .052), (.302, .015, .051, .045, .056), (.314, .055, .042, .041, .049), (.328, .084, .029, .030, .036), (.350, .112, .0200, .021, .024), (.388, .127, .0150, .0155, .0165), (.425, .106, .0128, .013, .0135), (.462, .085, .0115, .012, .012), (.498, .085, .0108, .0112, .0112), (DY - .002, DZ + .004, .010, .010, .010)], 22, 4)
    dui = ong_chan([(.020, .300, -.005, .018, .024, .020), (.024, .268, .016, .020, .023, .022), (.027, .238, .022, .0145, .016, .017), (.027, .208, .010, .0075, .009, .010), (.026, .188, .003, .0050, .0055, .0058), (.026, .175, .0, .0040, .0040, .0040)])
    trang, trang2 = "#dedcd4", "#cbc9c2"
    t.da([than, dau_seu(DY, DZ, .43), *dui], .0021, 5200, [(.262, -.15), (.29, 0), (.33, .08), (.39, .125), (.46, .085), (DY, .11), (DY, .15)], co=.20, muot=4, chat="vay",
         to=lambda V: to_mau(V, trang, [((0, .245, 0), (.06, .025, .15), trang2, .6), ((.011, DY - .0002, DZ + .036), (.007, .0035, .010), "#a9a77e", .4)], co=.06, bien=.035),
         tao=[((.0118, DY + .0043, DZ + .0165), .0043, -.0017), ((.0107, DY + .009, DZ + .017), (.0045, .0022, .007), .0009)])
    t.mat(.0104, DY + .0041, DZ + .0168, .0029, huong=(1, .06, .28), con="#d9b93c", mi="#6e6a4a", dai=1.3)
    t.mo(DY - .0017, DZ + .040, .086, .0042, .0076, "#26262a", c2="#2c2b2e", cong=.55)
    W = [(-.285, .216, .005, .012), (-.21, .248, .016, .022), (-.150, .268, .030, .031), (-.090, .284, .043, .038), (-.035, .296, .0535, .045), (.015, .306, .0545, .047), (.045, .313, .048, .045), (.070, .322, .038, .038), (.09, .332, .030, .031)]
    a, b, c = "#e2e0d9", "#d3d1ca", "#c6c4be"
    t.canh_xep(W, .062, [
        dict(n=8, tu=(.140, -.018), den=(.130, .024), huong=((1, -.02), (1, -.08)), dai=(.145, .120), rong=.020, c=b, c2=c, nhon=.5),
        dict(n=9, tu=(.070, -.030), den=(.095, .040), huong=((1, .04), (1, -.03)), dai=(.128, .120), rong=.023, c=a, c2=c, lop=.0016, nhon=.3),
        dict(n=9, tu=(.040, -.034), den=(.048, .050), huong=((1, .02), (1, .02)), dai=(.082, .082), rong=.021, c=a, c2=b, lop=.004, nhon=.15),
        dict(n=8, tu=(.018, -.030), den=(.020, .050), huong=((1, -.05), (1, .04)), dai=(.055, .055), rong=.019, c=a, c2=b, lop=.0062, nhon=.05),
        dict(n=7, tu=(.0, -.021), den=(-.002, .044), huong=((1, -.08), (1, .05)), dai=(.038, .038), rong=.017, c=a, c2=b, lop=.008, nhon=0)], R=.047, lun=.008, tl=.42, lech=.03)
    with k.chat("la-xanh"), k.theo("duoi"):
        for i in range(9):
            a_ = (i - 4) / 4
            t.long([(a_ * .012, .276 - .004 * abs(a_), -.125), (a_ * .021, .259 - .006 * abs(a_), -.175), (a_ * .028, .240 - .008 * abs(a_), -.222)], (a_ * .4, 1, -.4), .021, a, b, nhon=.15, lech=.03)
    with k.chat("la-xanh"), k.theo("nguc"):  # lông cườm trên lưng, mảnh như tơ, rủ quá đuôi
        for i in range(16):
            a_ = (i - 7.5) / 7.5
            l = .215 - .05 * abs(a_) + .012 * (i % 3)
            x0, y0 = .026 * a_, .3445 - .006 * a_ * a_
            t.long(noi_suy([(x0, y0, .012), (x0 * 1.15, y0 - .004, .012 - l * .35), (x0 * 1.25, y0 - .036, .012 - l * .72), (x0 * 1.3 + .004 * (i % 3 - 1), y0 - .070 + .012 * (i % 2), .012 - l)], 2), (a_ * .5, 1, -.35), .0092, a, "#eceae3", nhon=.9, goc=.6, lech=.03)
    with k.chat("la-xanh"), k.theo("co_1"):  # tua lông trước ngực
        for i in range(11):
            a_ = (i - 5) / 5
            g, l = a_ * .9, .070 - .018 * abs(a_)
            t.long([(sin(g) * .016, .366 - .006 * abs(a_), .116 + cos(g) * .015), (sin(g) * .023, .338, .112 + cos(g) * .020), (sin(g) * .023, .366 - l, .100 + cos(g) * .019)], (sin(g), .1, cos(g)), .0085, a, "#eceae3", nhon=.85, goc=.7, lech=.03)
    with k.chat("la-xanh"), k.theo("dau"):  # hai sợi mào dài sau gáy
        for s in (1, -1):
            t.long(noi_suy([(s * .0025, DY + .009, DZ - .002), (s * .005, DY + .003, DZ - .026), (s * .009, DY - .024, DZ - .052), (s * .012, DY - .060, DZ - .062)], 2), (s * .7, .6, -.5), .0042, a, "#eceae3", nhon=.8, goc=.8, lech=.0)
    t.chan_tran("chan", [(.026, .190, .003), (.0255, .165, -.005), (.025, .147, -.0125), (.025, .138, -.0145), (.025, .127, -.0125), (.025, .070, -.006), (.025, .022, -.001), (.025, .0075, .0)], [.0042, .0038, .0048, .0058, .0048, .0036, .0038, .0046], .050, "#2a2a2c", c_ban="#c9a53a", c_vuot="#2c2a26", sau=.62, toe=.48)

    d0 = t.dau0

    def dung(p, u):
        h, q = sin(tau * u), nhip(u, (.12, 0), (.17, 1), (.44, 1), (.50, -1), (.80, -1), (.86, 0))
        p.gian("nguc", 1 + .012 * sin(2 * tau * u), 1)
        t.dung_yen(p)
        t.co_toi(p, d0 + (.008 * q, -.004 + .004 * h, -.006 * abs(q)), .04 * h, .60 * q)
        p.xoay("duoi", 0, 0, .12 * dam(u, .55, .60, rong=.03))
        chop_mat(p, u, (.15, .47, .83))

    def di(p, u):  # rón rén: thân hạ, bước dài chậm, nhấc chân cao, đầu nhô rồi giữ yên
        p.xoay("than", .06 + .015 * sin(2 * tau * u), .02 * sin(tau * u), .03 * sin(tau * u))
        t.buoc(p, u, .062, .030, .008, dat=.66, nga=.42, got=.65, cup=.75)
        g = sin(2 * tau * u - .5)
        t.co_toi(p, d0 + (0, -.022 - .003 * cos(2 * tau * u), .030 + .016 * g), .10 + .03 * g)
        chop_mat(p, u, (.4,))

    def mo_ca(p, u):  # rình, phóng mỏ xuống nước, hất đầu nuốt
        ranh, phong = nhip(u, (.03, 0), (.22, 1), (.80, 1), (.98, 0)), nhip(u, (.40, 0), (.455, 1), (.50, 1), (.60, 0))
        nuot = nhip(u, (.58, 0), (.66, 1), (.76, 1), (.86, 0))
        g = dam(u, .69, .74, rong=.025)
        p.doi("goc", z=-.012 * ranh * (1 - nuot))
        p.xoay("than", .30 * ranh * (1 - .8 * nuot) + .22 * phong, 0, 0)
        t.dung_yen(p)
        a_ = t.chop0 * (1 - ranh) + np.array([0, .275, .305]) * ranh
        a_ = a_ * (1 - nuot) + (t.chop0 + (0, .070, -.030)) * nuot
        dich = a_ * (1 - phong) + np.array([0, .012, .235]) * phong
        dich += (0, .010 * g, 0)
        t.co_toi(p, dich, (.42 * ranh) * (1 - nuot) + .75 * phong - .75 * nuot - .08 * g, goi=.012 * ranh, tip=True)
        p.xoay("ham", .22 * dam(u, .445, rong=.035) + .20 * dam(u, .63, .69, .74, rong=.022))
        p.xoay("duoi", -.12 * phong)
        chop_mat(p, u, (.10, .49, .90))

    t.dien("Dung tho", dung, 120, 2)
    t.dien("Di", di, 56)
    t.dien("Mo ca", mo_ca, 120)
    t.xong()


def co_bay():
    """Cò trắng nhỏ đang bay: cổ gập chữ S, đầu rụt sát vai, chân đen duỗi quá đuôi, sải cánh 0,95 m, cánh rộng tròn."""
    t = Chim("co-bay", HOANG)
    k = t.k
    DY, DZ = .034, .148
    CO = [(-.006, .085), (-.030, .122), (-.034, .146), (-.012, .152), (.018, .128), (.034, .124), (DY, DZ)]
    t.xuong_song([("than", (0, 0, 0), (0, .008, .07), "goc", None), ("nguc", (0, 0, 0), (0, .0, .075), "than", (.056, .040)), ("hong", (0, 0, -.012), (0, .0, -.13), "than", (.055, .020)), ("duoi", (0, .0, -.13), (0, .0, -.21), "hong", None)])
    t.them_xuong("co_1", (0, -.010, .085), (0, -.020, .140), "nguc", (.032, .022))
    t.them_xuong("dau", (0, DY - .006, DZ - .016), (0, DY + .002, DZ + .035), "co_1", (.016, .011))
    for s, b in HAI_BEN:
        t.them_xuong(f"chan_{b}", (s * .018, -.024, -.085), (s * .013, -.018, -.205), "hong", (.018, .006))
        t.them_xuong(f"ban_{b}", (s * .013, -.018, -.205), (s * .011, -.016, -.330), f"chan_{b}", .005)
    r = [.027, .017, .0115, .006]
    t.xuong_canh([(.034, .020, .045), (.140, .028, .012), (.265, .025, .048), (.335, .020, .030)], .165, (.021, .015, .012, .008))
    than = loft([(.0, -.165, .005, .004, .004), (.0, -.145, .017, .011, .013), (.0, -.10, .034, .023, .030), (.0, -.04, .049, .034, .044), (.0, .015, .050, .036, .048), (-.002, .055, .040, .032, .041), (-.006, .088, .026, .024, .029), (-.026, .121, .0185, .018, .021), (-.034, .147, .015, .015, .016), (-.012, .154, .0135, .0135, .0135), (.016, .130, .0125, .0125, .0125), (.032, .124, .0115, .0115, .0115), (DY, DZ + .003, .010, .010, .010)], 22, 5)
    dui = doi(loft([(.017, -.022, -.065, .015, .018, .020), (.017, -.024, -.105, .014, .014, .016), (.0155, -.022, -.140, .0085, .0085, .009), (.014, -.020, -.165, .0048, .0048, .005), (.0137, -.0195, -.178, .0038, .0038, .0038)], 12, 3))
    trang, trang2 = "#dedcd4", "#cbc9c2"
    t.da([than, dau_seu(DY, DZ, .43), *dui, *t.tay_canh(r, vao=.024)], .0021, 5000, [(.0, -.16), (.0, 0), (-.01, .09), (-.01, .13), (DY, .15), (DY, .19)], co=.20, muot=4, chat="vay",
         to=lambda V: to_mau(V, trang, [((0, -.045, 0), (.05, .022, .14), trang2, .6), ((.011, DY - .0002, DZ + .036), (.007, .0035, .010), "#a9a77e", .4)], co=.06, bien=.035),
         tao=[((.0118, DY + .0043, DZ + .0165), .0043, -.0017), ((.0107, DY + .009, DZ + .017), (.0045, .0022, .007), .0009)])
    t.mat(.0104, DY + .0041, DZ + .0168, .0029, huong=(1, .06, .28), con="#d9b93c", mi="#6e6a4a", dai=1.3)
    t.mo(DY - .0017, DZ + .040, .086, .0042, .0076, "#26262a", c2="#2c2b2e", cong=.55)
    a, b, c = "#e2e0d9", "#d3d1ca", "#c6c4be"
    t.long_canh(dict(n=15, dai=(.130, .150, .152, .150), rong=.046, nhon=.05), dict(n=10, dai=(.152, .168, .178, .172, .150), rong=.034, nhon=.35), [
        (16, .60, .005, .040, a, b), (16, .38, .002, .036, a, b), (16, .22, -.002, .032, a, a)],
        (a, b, a, c), goc=1.18, vong=.020, vuot=.014, duoi_canh=[(14, .52, .004, .042, a, b)], tl=.42, day=.0017)
    with k.chat("la-xanh"), k.theo("duoi"):
        for h, (m, l) in enumerate(((11, .085), (9, .055))):
            for i in range(m):
                e = (i - (m - 1) / 2) / ((m - 1) / 2)
                t.long([(e * .012, .004 + .002 * h - .004 * e * e, -.125), (e * .024, .003 + .002 * h - .005 * e * e, -.125 - l * .5), (e * .036, .0 + .002 * h - .008 * e * e, -.125 - l * (1 - .10 * e * e))], (e * .4, 1, 0), .021, a, b, nhon=.08, lech=.03)
    with k.chat("son"), k.theo(t.quanh("chan", "ban")):
        for s in (1, -1):
            P = noi_suy([(.0138, -.0197, -.170, .0041), (.0133, -.0186, -.192, .0038), (.013, -.018, -.205, .0055), (.0127, -.0177, -.219, .0038), (.012, -.0165, -.270, .0033), (.011, -.016, -.326, .0042)], 3)
            k.ong("#2a2a2c", P[:, :3] * (s, 1, 1), P[:, 3], 8)
            for g, l in ((-.12, .042), (.02, .048), (.15, .042)):
                Q = noi_suy([(.011, -.016, -.324, .0034), (.011 + g * l * .5, -.019, -.324 - l * .5, .0028), (.011 + g * l, -.024, -.324 - l, .0018), (.011 + g * l * 1.1, -.027, -.324 - l * 1.13, .0005)], 2)
                k.ong("#c9a53a", Q[:, :3] * (s, 1, 1), Q[:, 3], 6)

    def bay(p, u):
        n_ = -cos(tau * u - .5)
        p.doi("goc", z=.016 * n_)
        p.xoay("than", -.05 * sin(tau * u - .3))
        t.vo(p, u, .66, .08, .50, .17)
        p.xoay("co_1", .05 * sin(tau * u - .3))
        p.xoay("duoi", .12 * sin(tau * u - .8))
        for s, b_ in HAI_BEN:
            p.xoay(f"chan_{b_}", -.04 * sin(tau * u - 1.0))

    def luon(p, u):
        h = sin(tau * u)
        p.doi("goc", z=.008 * sin(2 * tau * u), x=.012 * h)
        p.xoay("than", .015 * cos(tau * u), .12 * h, 0)
        for s, b_ in HAI_BEN:
            g = .02 * sin(2 * tau * u + s)
            for i, v in enumerate((-.02 + g, .10, .10, .06 + g + .012 * sin(9 * tau * u + s))):
                p.xoay(f"canh_{i + 1}_{b_}", 0, s * v, 0)
        p.xoay("dau", .02 * h, 0, .14 * sin(tau * u + .6))
        p.xoay("duoi", .03 * h, .12 * h)
        chop_mat(p, u, (.4, .8))

    t.dien("Bay vo canh", bay, 22)
    t.dien("Luon", luon, 120, 2)
    t.xong()


def dau_ga(y, z, s=1.0):
    """Khối đầu gà tròn ngắn từ gáy ra gốc mỏ."""
    return loft([(y + a * s, z + b * s, *(q * s for q in r)) for a, b, *r in [(-.010, -.016, .013, .012, .015), (.003, -.003, .0185, .018, .020), (.006, .013, .0195, .0180, .0205), (.003, .027, .0165, .0150, .0175), (-.001, .037, .0110, .0100, .0125), (-.003, .044, .007, .007, .008)]], 18)


def ga_mai():
    """Gà ta mái vàng nâu: cao chừng 0,38 m, mình tròn, ức sâu, mông xù, đuôi chụm dựng, mào nhỏ, chân vàng."""
    t = Chim("ga-mai", QUE)
    k = t.k
    DY, DZ = .355, .122
    CO = [(.245, .098), (.285, .118), (.322, .120), (DY, DZ)]
    P = [(.038, .180, .0), (.050, .135, .046), (.044, .084, -.016), (.044, .010, .004), (.044, .006, .050)]
    t.xuong_song([("than", (0, .205, -.01), (0, .215, .06), "goc", None), ("hong", (0, .205, -.01), (0, .235, -.12), "than", (.085, .045)), ("nguc", (0, .205, .0), (0, .235, .085), "than", (.085, .060)), ("duoi", (0, .255, -.125), (0, .335, -.20), "hong", None)])
    n = t.chuoi_xuong("co", [(0, *q) for q in CO], "nguc", (.050, .034, .024, .020), 4)
    t.them_xuong("dau", (0, DY, DZ), (0, DY + .002, DZ + .03), f"co_{n}", (.021, .015))
    t.them_chan("chan", P, "than", (.027, .024, .009, .009, .009), truoc=False)
    for s, b in HAI_BEN:
        t.them_xuong(f"canh_{b}", (s * .070, .245, .055), (s * .075, .235, -.09), "nguc")
    than = loft([(.282, -.168, .010, .010, .010), (.266, -.140, .038, .030, .042), (.236, -.092, .070, .056, .080), (.212, -.030, .084, .068, .092), (.207, .030, .083, .074, .092), (.218, .078, .068, .068, .080), (.250, .108, .047, .050, .062), (.290, .119, .033, .036, .043), (.325, .120, .0235, .026, .029), (DY - .002, DZ + .002, .018, .019, .020)], 24, 4)
    dui = ong_chan([(.040, .205, -.012, .034, .046, .044), (.047, .165, .012, .031, .037, .037), (.048, .130, .010, .0215, .025, .025), (.046, .105, -.004, .0125, .014, .015), (.045, .092, -.011, .0075, .008, .009), (.044, .084, -.014, .006, .006, .006)])
    nen, sam, nhat, den = "#8b6538", "#664626", "#a78557", "#33271d"

    def to(V):
        C = to_mau(V, nen, [((0, .12, .03), (.10, .07, .16), nhat, .6), ((0, .30, -.05), (.07, .06, .13), sam, .6), ((0, .23, -.17), (.08, .06, .07), "#9b7a4e", .5)], co=.05, bien=.10)
        lom = np.sin(V[:, 0] * 410 + V[:, 1] * 230) * np.sin(V[:, 1] * 390 - V[:, 2] * 310) * np.sin(V[:, 2] * 270 + V[:, 0] * 130)
        C = mau_tren(C, .30 * len_xuong(.25, .6, lom) * len_xuong(.16, .24, V[:, 1]), den)
        return mau_tren(C, .92 * bau_mau(V, (.012, DY - .001, DZ + .024), (.016, .0165, .0215), .3), "#96342a")
    t.da([than, dau_ga(DY, DZ), *dui], .0031, 4200, [(.27, -.16), (.21, 0), (.24, .09), (.32, .12), (DY, .13), (DY, .17)], co=.26, muot=4, chat="vay", to=to,
         tao=[((.0185, DY + .0075, DZ + .0175), .0065, -.0025), ((.0165, DY + .0145, DZ + .018), (.008, .0035, .011), .0011)])
    t.mat(.0162, DY + .0070, DZ + .0180, .0044, huong=(1, .06, .22), con="#b9702a", mi="#7c2d24", dai=1.3)
    t.mo(DY - .0015, DZ + .037, .020, .0064, .0092, "#a98a50", c2="#8f7440", cong=.62)
    with k.chat("da-nguoi"), k.theo("dau"):
        mao_la(k, DY + .0195, DZ + .011, .038, .0135, 5, "#a52c24", day=.0036, sau=.50)
        for s in (1, -1):
            k.cau("#a52c24", s * .0075, DY - .0215, DZ + .031, .0034, .0095, .0068, 2, xoay_=(.15, 0, s * .15))
            k.cau("#c59a86", s * .0185, DY - .0055, DZ + .003, .0022, .0052, .0042, 1)
    W = [(-.20, .268, .020, .025), (-.16, .262, .040, .038), (-.11, .246, .066, .058), (-.05, .220, .0865, .072), (.0, .212, .0905, .078), (.04, .212, .087, .080), (.075, .222, .073, .074), (.10, .245, .056, .06)]
    a, b, c = "#8f683a", "#74512b", "#46311e"
    t.canh_xep(W, .066, [
        dict(n=8, tu=(.092, -.012), den=(.085, .050), huong=((1, .10), (1, .02)), dai=(.110, .092), rong=.026, c=b, c2=c, nhon=.35, lop=.001),
        dict(n=9, tu=(.050, -.036), den=(.060, .072), huong=((1, .14), (1, .0)), dai=(.098, .088), rong=.029, c=a, c2=c, lop=.003, nhon=.15),
        dict(n=9, tu=(.026, -.042), den=(.030, .082), huong=((1, .08), (1, .0)), dai=(.062, .062), rong=.027, c=a, c2=b, lop=.0065, nhon=.05),
        dict(n=8, tu=(.008, -.036), den=(.010, .080), huong=((1, .0), (1, .03)), dai=(.044, .044), rong=.024, c="#98713f", c2=b, lop=.009, nhon=0),
        dict(n=7, tu=(-.006, -.026), den=(-.008, .070), huong=((1, -.06), (1, .04)), dai=(.034, .034), rong=.022, c="#98713f", c2=a, lop=.011, nhon=0)], R=.078, lun=.012, tl=.6)
    vanh_long(t, [(.338, .118), (.305, .114), (.268, .098), (.240, .075)], [(.021, .023), (.030, .036), (.048, .056), (.068, .072)], (.036, .060), .021, 15, "#99713a", "#b28e54", so=6, ra=.0, nhon=.35, vien="#5a4024")
    with k.chat("la-xanh"), k.theo(lambda V: (lambda q: {"hong": 1 - q, "duoi": q})(len_xuong(-.13, -.19, V[:, 2]))):  # lông mã lưng phủ gốc đuôi
        for h in range(-3, 4):
            for i in range(9):
                e = (i + .5 * (h % 2) - 4) / 4.4
                g, z = e * 1.25, -.062 - .026 * h
                yc, rx, ry = (np.interp(z, [-.168, -.140, -.092, -.030, .030], q) for q in ((.282, .266, .236, .212, .207), (.012, .040, .072, .085, .085), (.012, .032, .058, .071, .076)))
                N = np.array([sin(g), cos(g), -.1])
                g0 = np.array([sin(g) * (rx + .001), yc + cos(g) * (ry + .001), z])
                d = np.array([-.10 * sin(g), .20 + .08 * h, -1.0])
                t.long([g0, g0 + d * .026 + N * .004, g0 + d * .054 + N * .003], N, .026, a, b, nhon=.15, lech=.07, vien="#573617")
    with k.chat("la-xanh"), k.theo("duoi"):
        for h, (m, l, cc, cc2) in enumerate(((7, .128, "#4a3018", den), (6, .092, "#6b4320", "#3d2817"), (5, .062, a, b))):
            for i in range(m):
                q = i / (m - 1)
                g = 1.02 - .62 * q  # góc hếch: lông giữa dựng cao, lông ngoài thấp
                for s in (1, -1):
                    d = np.array([s * (.06 + .24 * q), sin(g), -cos(g)])
                    g0 = np.array([s * (.004 + .017 * q + .002 * h), .276 - .024 * q + .003 * h, -.128 - .004 * h])
                    cung = np.array([0, -.10, -.06]) * l
                    t.long([g0, g0 + d * l * .5, g0 + d * l * .85 + cung * .5, g0 + d * l + cung], (s * 1.0, .30, .30 * (1 - q)), .037 - .004 * h, cc, cc2, nhon=.10, lech=.06)
    t.chan_tran("chan", [(.0445, .096, -.008), (.0442, .088, -.013), (.044, .082, -.0165), (.044, .073, -.0155), (.044, .045, -.007), (.044, .020, .001), (.044, .0095, .004)], [.0062, .0068, .0078, .0066, .0056, .0058, .0070], .052, "#b08a3c", c_vuot="#6b5636", sau=.42, cao_sau=1.3, toe=.55)

    d0, c0 = t.dau0, t.chop0

    def dung(p, u):
        q = nhip(u, (.08, 0), (.11, 1), (.30, 1), (.33, -.6), (.52, -.6), (.55, .7), (.74, .7), (.78, 0))
        ng = nhip(u, (.30, 0), (.34, 1), (.52, 1), (.56, 0))
        p.gian("nguc", 1 + .014 * sin(3 * tau * u), 1)
        t.dung_yen(p)
        t.co_toi(p, d0 + (.012 * q, .004 * sin(tau * u) + .014 * ng, -.006 * abs(q) - .004 * ng), -.06 * ng, .75 * q, .22 * ng)
        p.xoay("duoi", 0, 0, .14 * dam(u, .62, .66, rong=.03))
        chop_mat(p, u, (.10, .32, .54, .90))

    def di(p, u):
        g = gat_dau(u)
        p.xoay("than", .02 * sin(2 * tau * u), .05 * sin(tau * u), .05 * sin(tau * u))
        t.buoc(p, u, .058, .034, .006, dat=.60, nga=.50, got=.8, cup=1.0, lech=.012)
        t.co_toi(p, d0 + (0, -.002 - .006 * abs(g), .004 + .024 * g), .06 * g)
        p.xoay("duoi", .05 * sin(2 * tau * u + 1), 0, .05 * sin(tau * u))
        chop_mat(p, u, (.45,))

    def mo_dat(p, u, c, m, ngang=0.0, xa=0.0, giu=.050):
        """Cúi mổ: c mức cúi 0 tới 1, m nhịp chạm đất 0 tới 1."""
        p.doi("goc", z=.006 * c)
        p.xoay("than", .66 * c + .05 * m, 0, .5 * ngang)
        t.dung_yen(p)
        dich = c0 * (1 - c) + np.array([ngang * .20, .006 + giu * (1 - m), .185 + xa]) * c
        dich = dich + (0, 0, .05 * sin(pi * c))
        t.co_toi(p, dich, 1.05 * c + .12 * m, 1.1 * ngang, tip=True)
        p.xoay("duoi", -.10 * c)

    def mo_thoc(p, u):
        c = nhip(u, (.0, 0), (.09, 1), (.42, 1), (.50, 0), (.60, 0), (.68, 1), (.90, 1), (1, 0))
        m = dam(u, .14, .21, .27, .36, .73, .80, .86, rong=.032)
        ng = nhip(u, (.23, 0), (.26, .55), (.42, .55), (.50, 0), (.60, 0), (.68, -.4), (.90, -.4), (1, 0))
        if c < .999:
            m = m * c
        mo_dat(p, u, c, m, ng, .012 * sin(5 * u))
        p.xoay("ham", .30 * dam(u, .115, .185, .25, .335, .705, .775, .84, rong=.016) + .22 * dam(u, .50, .54, rong=.02))
        chop_mat(p, u, (.21, .55, .80))

    def boi(p, u):
        """Bới hai chân thay nhau rồi lùi lại nhìn, mổ một nhát."""
        c = nhip(u, (0, 0), (.08, .55), (.60, .55), (.68, 1), (.90, 1), (1, 0))
        m = dam(u, .74, .82, rong=.035)
        nhip_ = {"T": (.10, .20), "P": (.34, .44)}
        lac = nhip(u, (.04, 0), (.10, -1), (.29, -1), (.35, 1), (.54, 1), (.62, 0))
        p.doi("goc", x=.020 * lac, z=.006 * c)
        p.xoay("than", .66 * c, .08 * lac, -.10 * lac)
        for ch in t.chan:
            dy = dz = g3 = g4 = 0
            for a_ in nhip_[ch["ben"]]:
                e = (u - a_) / .10
                if 0 <= e < 1:
                    truoc = nhip(e, (0, 0), (.38, 1), (.45, 1), (.78, -1.25), (1, 0))
                    dy, dz = -.045 * truoc, .040 * sin(pi * min(1, e / .42)) + .004 * (e > .42) * sin(pi * min(1, max(0, (e - .42) / .30))) + .034 * sin(pi * min(1, max(0, (e - .66) / .34)))
                    g3, g4 = -.45 * truoc, .55 * sin(pi * min(1, e / .42)) + .9 * sin(pi * min(1, max(0, (e - .55) / .45)))
            t.dat_chan(p, ch, 0, dy, dz, g3, g4)
        dich = c0 * (1 - c) + np.array([.010 * lac, .008 + .052 * (1 - m) + .10 * (1 - c), .185]) * c + (0, 0, .05 * sin(pi * c))
        t.co_toi(p, dich, 1.05 * c + .1 * m, .25 * lac, tip=True)
        p.xoay("ham", .28 * dam(u, .71, .79, rong=.018))
        p.xoay("duoi", -.08 * c, 0, .10 * lac)
        chop_mat(p, u, (.30, .82))

    t.dien("Dung tho", dung, 120, 2)
    t.dien("Di", di, 24)
    t.dien("Mo thoc", mo_thoc, 96)
    t.dien("Boi dat", boi, 96)
    t.xong()


def ga_con():
    """Gà con mới nở vài ngày: cao 10 cm, đầu to, mình tròn lông tơ vàng, cánh bé xíu, chân cam nhạt."""
    t = Chim("ga-con", QUE)
    k = t.k
    DY, DZ = .0815, .0225
    CO = [(.062, .017), (.072, .021), (DY, DZ)]
    P = [(.0115, .042, .0), (.016, .032, .012), (.0135, .0215, -.0045), (.0135, .0028, .002), (.0135, .002, .016)]
    t.xuong_song([("than", (0, .050, -.004), (0, .053, .012), "goc", None), ("nguc", (0, .050, -.018), (0, .054, .012), "than", .026)])
    n = t.chuoi_xuong("co", [(0, *q) for q in CO], "nguc", (.020, .017, .015), 2)
    t.them_xuong("dau", (0, DY, DZ), (0, DY + .001, DZ + .008), f"co_{n}", (.0165, .014))
    t.them_chan("chan", P, "than", (.0085, .008, .0025, .0025, .0025), truoc=False)
    for s, b in HAI_BEN:
        t.them_xuong(f"canh_{b}", (s * .0225, .058, .010), (s * .026, .050, -.014), "nguc")
    than = loft([(.0560, -.0420, .003, .003, .003), (.0545, -.0360, .0130, .011, .014), (.0515, -.0220, .0225, .0205, .0235), (.0500, -.0040, .0262, .0235, .0255), (.0520, .0110, .0240, .0225, .0245), (.0600, .0200, .0190, .0185, .0200), (.0700, .0220, .0158, .0155, .0165), (DY - .001, DZ, .0145, .014, .014)], 20, 4)
    dau = loft([(DY - .004, DZ - .0135, .009, .009, .010), (DY + .0010, DZ - .0070, .0145, .0140, .0145), (DY + .0028, DZ + .0025, .0162, .0152, .0158), (DY + .0014, DZ + .0110, .0135, .0125, .0135), (DY - .0010, DZ + .0165, .0085, .0080, .0090), (DY - .002, DZ + .0195, .0045, .0042, .0048)], 18, 4)
    dui = ong_chan([(.0125, .048, -.002, .010, .012, .012), (.0150, .039, .004, .0085, .0095, .0095), (.0145, .031, .001, .0055, .006, .0065), (.0138, .0255, -.002, .0030, .0032, .0034), (.0135, .0225, -.0038, .0018, .0018, .0018)])
    nen, nhat, sam = "#c4a658", "#cfba84", "#ae8f4c"
    to = lambda V: to_mau(V, nen, [((0, .036, .008), (.028, .016, .034), nhat, .7), ((0, .078, -.012), (.018, .018, .034), sam, .8), ((0, DY - .006, DZ + .015), (.012, .009, .010), nhat, .6)], co=.02, bien=.06)
    t.da([than, dau, *dui], .00095, 3000, [(.054, -.04), (.050, 0), (.062, .018), (DY, DZ), (DY, .042)], co=.10, muot=4, to=to,
         tao=[((.0140, DY + .0030, DZ + .0075), .0040, -.0008)])
    t.mat(.0132, DY + .0030, DZ + .0078, .0026, huong=(1, .08, .30), mi="#6e5526", dai=1.2, mi_day=.16)
    t.mo(DY - .0012, DZ + .0170, .0088, .0034, .0048, "#c99a5c", c2="#b58646", cong=.45)
    with k.chat("long", co=.10), k.theo(hai_ben("canh")):  # cánh non áp sườn
        V, F = loft([(.0245, .0565, .0130, .0018, .004, .004), (.0268, .0560, .0060, .0036, .0085, .0080), (.0278, .0535, -.0040, .0034, .0078, .0075), (.0268, .0505, -.0130, .0024, .0052, .0050), (.0245, .0480, -.0190, .001, .0015, .0015)], 10, 3)
        for s in (1, -1):
            k.them(V * (s, 1, 1), F if s > 0 else [f[::-1] for f in F], to_mau(V, sam, [((.03, .062, .008), (.01, .008, .012), nen, .6)], co=.02), uv=cv.uv_truc(V, [(.050, -.03), (.056, .012)])[0])
    # lông tơ tua tủa ngoài viền, cho bóng con gà mềm
    r_ = np.random.default_rng(7)
    V, F = loft([(.0560, -.0420, .003, .003, .003), (.0515, -.0220, .0222, .0202, .0232), (.0500, -.0040, .0258, .0232, .0252), (.0520, .0110, .0236, .0222, .0242), (.0600, .0200, .0186, .0182, .0196)], 16, 5)
    Vd, _ = dau
    B, G = [], []
    for A, tam in ((V, np.array([0, .051, -.004])), (Vd, np.array([0, DY + .001, DZ + .001]))):
        for q in A[r_.permutation(len(A))[:170]]:
            N = (q - tam) * (1, 1, .7)
            N /= np.linalg.norm(N)
            if q[2] > DZ + .006 and q[1] > .06:
                continue
            xuoi = np.array([0, -.35, -1.0]) if q[1] < .064 else np.array([0, -.45, -.8])
            B.append((q, N, xuoi))
    with k.chat("long", co=.10), k.theo(t.quanh("nguc", "co", "dau")):
        for q, N, d in B:
            d = d - N * (d @ N) * .8
            d /= np.linalg.norm(d) + 1e-6
            l = r_.uniform(.0050, .0085)
            t.long([q - N * .0008, q + d * l * .55 + N * .0014, q + d * l + N * .0021], N, .0021, to(q[None])[0] * .94, to(q[None])[0] * 1.08, nhon=1.0, goc=.9, lech=.05)
    t.chan_tran("chan", [(.0136, .0245, -.0028), (.0135, .0215, -.0045), (.0135, .017, -.0032), (.0135, .008, .0005), (.0135, .0030, .002)], [.0017, .0021, .0017, .0015, .0021], .0165, "#c98f55", c_vuot="#8a6a48", sau=.42, cao_sau=1.2, toe=.55, canh=7)

    d0, c0 = t.dau0, t.chop0

    def dung(p, u):
        q = nhip(u, (.06, 0), (.09, 1), (.26, 1), (.29, -.8), (.50, -.8), (.53, .4), (.80, .4), (.84, 0))
        kieu = dam(u, .60, .66, .72, rong=.025)
        p.gian("nguc", 1 + .02 * sin(4 * tau * u), 1 + .01 * sin(4 * tau * u))
        t.dung_yen(p)
        t.co_toi(p, d0 + (.003 * q, .001 * sin(2 * tau * u) + .003 * kieu, -.001 * abs(q)), -.20 * kieu, .7 * q, .15 * q)
        p.xoay("ham", .40 * kieu)
        for s, b in HAI_BEN:
            p.xoay(f"canh_{b}", 0, -s * .25 * dam(u, .40, .44, rong=.03), 0)
        chop_mat(p, u, (.08, .28, .52, .88))

    def di(p, u):
        g = gat_dau(u)
        p.xoay("than", .03 * sin(2 * tau * u), .09 * sin(tau * u), .08 * sin(tau * u))
        t.buoc(p, u, .013, .007, .0015, dat=.60, nga=.45, got=.7, cup=.9, lech=.003)
        t.co_toi(p, d0 + (0, -.001 * abs(g), .001 + .0045 * g), .06 * g)
        chop_mat(p, u, (.45,))

    def chay_(p, u):
        p.doi("goc", z=.004 * abs(sin(tau * u + .6)))
        p.xoay("than", .16 + .05 * sin(2 * tau * u), .12 * sin(tau * u), .12 * sin(tau * u))
        t.buoc(p, u, .021, .011, .002, dat=.42, nga=.65, got=1.0, cup=1.1, lech=.004)
        t.co_toi(p, d0 + (0, -.002 + .001 * sin(2 * tau * u), .009 + .002 * sin(2 * tau * u + 1)), .04)
        for s, b in HAI_BEN:
            p.xoay(f"canh_{b}", .15, -s * (.85 + .35 * sin(4 * tau * u)), s * .35)

    def mo_(p, u):
        c = nhip(u, (.0, 0), (.10, 1), (.44, 1), (.52, 0), (.62, 0), (.70, 1), (.90, 1), (1, 0))
        m = dam(u, .15, .24, .33, .40, .76, .84, rong=.035) * c
        ng = nhip(u, (.26, 0), (.30, .7), (.44, .7), (.52, 0), (.62, 0), (.70, -.6), (.90, -.6), (1, 0))
        p.doi("goc", z=.002 * c)
        p.xoay("than", .62 * c + .10 * m, 0, .5 * ng)
        t.dung_yen(p)
        dich = c0 * (1 - c) + np.array([ng * .024, .0015 + .017 * (1 - m), .050]) * c + (0, 0, .010 * sin(pi * c))
        t.co_toi(p, dich, .95 * c + .15 * m, 1.0 * ng, tip=True)
        p.xoay("ham", .35 * dam(u, .12, .21, .30, .37, .73, .81, rong=.02))
        chop_mat(p, u, (.24, .57, .84))

    t.dien("Dung tho", dung, 96, 2)
    t.dien("Di", di, 18)
    t.dien("Chay", chay_, 12)
    t.dien("Mo", mo_, 72)
    t.xong()


def ngong():
    """Ngỗng sư tử nâu xám: cao 0,78 m, bụng xệ, cổ thẳng có vệt nâu sau gáy, mỏ đen có bướu, chân cam."""
    t = Chim("ngong", QUE)
    k = t.k
    DY, DZ = .705, .165
    CO = [(.370, .135), (.44, .165), (.53, .160), (.62, .150), (DY, DZ)]
    P = [(.062, .245, -.02), (.080, .185, .055), (.072, .105, -.028), (.072, .015, .0), (.072, .008, .085)]
    t.xuong_song([("than", (0, .28, -.03), (0, .30, .08), "goc", None), ("hong", (0, .28, -.03), (0, .32, -.24), "than", (.14, .07)), ("nguc", (0, .28, -.02), (0, .33, .12), "than", (.14, .095)), ("duoi", (0, .325, -.25), (0, .36, -.36), "hong", None)])
    n = t.chuoi_xuong("co", [(0, *q) for q in CO], "nguc", (.070, .045, .035, .032), 6)
    t.them_xuong("dau", (0, DY, DZ), (0, DY, DZ + .06), f"co_{n}", (.035, .026))
    t.them_chan("chan", P, "than", (.045, .040, .012, .012, .012), truoc=False)
    for s, b in HAI_BEN:
        t.them_xuong(f"canh_{b}", (s * .115, .345, .09), (s * .115, .335, -.20), "nguc")
    than = loft([(.350, -.310, .015, .012, .012), (.340, -.265, .055, .040, .055), (.310, -.180, .105, .078, .125), (.290, -.070, .135, .104, .160), (.294, .030, .132, .110, .152), (.325, .110, .102, .100, .122), (.385, .152, .064, .070, .080), (.455, .166, .0425, .045, .049), (.535, .160, .0345, .036, .037), (.62, .150, .0310, .032, .0325), (DY - .012, DZ - .006, .029, .030, .030), (DY, DZ + .012, .026, .026, .026)], 26, 4)
    dau = loft([(DY - .014, DZ - .030, .021, .020, .024), (DY + .003, DZ - .008, .0320, .0290, .0340), (DY + .008, DZ + .022, .0350, .0315, .0350), (DY + .004, DZ + .052, .0300, .0270, .0290), (DY - .005, DZ + .076, .0220, .0225, .0215), (DY - .010, DZ + .092, .0165, .0175, .0165)], 20)
    dui = ong_chan([(.066, .275, -.040, .050, .060, .060), (.074, .215, .0, .046, .052, .054), (.076, .165, .0, .032, .036, .040), (.073, .130, -.014, .0165, .019, .021), (.072, .112, -.024, .0105, .011, .012), (.072, .104, -.027, .009, .009, .009)])
    nen, sam, nhat, trang = "#80705e", "#54463a", "#ab9e8c", "#d2cdc2"
    truc = noi_suy(np.array(CO), 8)

    def to(V):
        C = to_mau(V, nen, [((0, .34, .0), (.16, .10, .30), "#76665a", .5), ((0, .24, .12), (.13, .12, .11), nhat, .7), ((0, .20, -.20), (.14, .11, .19), trang, .35)], co=.06, bien=.08)
        i = np.argmin(((V[:, None, 1:] - truc) ** 2).sum(2), 1)
        co_ = len_xuong(.36, .46, V[:, 1])
        sau = V[:, 2] - truc[i, 1]  # trước hay sau trục cổ
        C = mau_tren(C, co_ * .9, "#c6bba8")
        gay = len_xuong(.010, -.006, sau) * co_ * (V[:, 1] < DY + .005) + (V[:, 1] >= DY + .005) * len_xuong(DY + .008, DY + .020, V[:, 1])
        return mau_tren(C, np.clip(gay, 0, 1) * .92, sam)
    t.da([than, dau, *dui], .0052, 5200, [(.34, -.30), (.29, -.05), (.33, .11), (.45, .165), (.62, .15), (DY, DZ + .02), (DY, DZ + .10)], co=.36, muot=4, chat="vay", to=to,
         tao=[((.0335, DY + .010, DZ + .030), .0105, -.0035), ((.030, DY + .021, DZ + .031), (.012, .006, .018), .002)])
    t.mat(.0298, DY + .0095, DZ + .0310, .0068, huong=(1, .08, .25), con="#7a4a22", mi="#2f2620", dai=1.3)
    y, z = DY - .009, DZ + .084
    with k.chat("son"):
        den = "#26231f"
        with k.theo("dau"):
            k.them(*loft([(y + .002, z - .010, .0185, .0195, .008), (y, z + .012, .0190, .0165, .007), (y - .007, z + .036, .0170, .0105, .006), (y - .014, z + .056, .0148, .0075, .0055), (y - .019, z + .070, .0100, .0052, .005), (y - .021, z + .076, .0040, .002, .003)], 14, 3), den)
            k.them(*bau((0, y + .0165, z - .001), (.0145, .0185, .0215), (.15, 0, 0)), "#2b2722")
            k.them(*loft([(y - .0145, z + .064, .006, .003, .003), (y - .0185, z + .0735, .0062, .003, .004), (y - .024, z + .079, .003, .0015, .003)], 8, 2), "#5a5044")
            for s in (1, -1):
                k.cau("#0f0d0c", s * .0120, y + .0065, z + .028, .0024, .0022, .0055, 1)
        with k.theo("ham"):
            k.them(*loft([(y - .006, z - .010, .0165, .003, .0095), (y - .010, z + .022, .0155, .002, .0085), (y - .0175, z + .050, .0130, .002, .0055), (y - .022, z + .068, .0070, .0015, .0035)], 12, 3), "#1e1b18")
            k.them(*loft([(y - .006, z - .004, .0100, .0035, .001), (y - .012, z + .030, .0090, .0030, .001), (y - .0175, z + .058, .0050, .0018, .001)], 8, 2), "#a8605a")
    t.them_xuong("ham", (0, y - .006, z - .012), (0, y - .02, z + .06), "dau")
    t.chop = Vector(_bl((0, y - .02, z + .075)))
    W = [(-.40, .345, .020, .025), (-.31, .345, .045, .045), (-.24, .335, .085, .065), (-.16, .315, .120, .084), (-.06, .298, .1405, .106), (.03, .300, .1370, .112), (.10, .325, .112, .104), (.15, .37, .08, .085)]
    a, b, c = "#7d6c5a", "#5f5145", "#43392f"
    q = "#b9ac98"
    t.canh_xep(W, .125, [
        dict(n=7, tu=(.27, -.02), den=(.26, .06), huong=((1, .04), (1, -.05)), dai=(.25, .20), rong=.042, c=c, c2="#322b25", nhon=.5),
        dict(n=9, tu=(.15, -.050), den=(.17, .11), huong=((1, .06), (1, -.01)), dai=(.22, .22), rong=.050, c=b, c2=c, lop=.003, nhon=.2),
        dict(n=9, tu=(.09, -.062), den=(.10, .135), huong=((1, .04), (1, .0)), dai=(.145, .145), rong=.050, c=a, c2=b, lop=.009, nhon=.05),
        dict(n=9, tu=(.040, -.056), den=(.045, .14), huong=((1, .0), (1, .02)), dai=(.10, .10), rong=.046, c=a, c2=b, lop=.0145, nhon=0),
        dict(n=8, tu=(.0, -.045), den=(.0, .13), huong=((1, -.06), (1, .04)), dai=(.075, .075), rong=.042, c="#8a7968", c2=a, lop=.019, nhon=0)], R=.120, lun=.020, tl=.95)
    # viền nhạt mép lông: thêm hàng vảy sáng trên lưng và sườn
    with k.chat("la-xanh"), k.theo(t.quanh("nguc", "hong")):
        for h in range(7):
            for i in range(9):
                e = (i + .5 * (h % 2) - 4) / 4.4
                g, z_ = e * 1.15, .085 - .052 * h
                yc, rx, ry = (np.interp(z_, [-.31, -.265, -.18, -.07, .03, .11], w) for w in ((.35, .34, .31, .29, .294, .325), (.017, .057, .107, .137, .134, .104), (.014, .042, .080, .106, .112, .102)))
                N = np.array([sin(g), cos(g), .0])
                g0 = np.array([sin(g) * (rx + .001), yc + cos(g) * (ry + .001), z_])
                d = np.array([-.08 * sin(g), .12, -1.0])
                t.long([g0, g0 + d * .042 + N * .007, g0 + d * .084 + N * .006], N, .050, a, b if h < 6 else nhat, nhon=.05, lech=.06, vien=q)
    with k.chat("la-xanh"), k.theo("duoi"):
        for h, (m, l, c1, c2) in enumerate(((9, .125, b, trang), (7, .080, trang, "#dedad0"))):
            for i in range(m):
                e = (i - (m - 1) / 2) / ((m - 1) / 2)
                t.long([(e * .030, .358 + .006 * h - .012 * e * e, -.262), (e * .052, .372 + .006 * h - .018 * e * e, -.262 - l * .5), (e * .072, .392 + .006 * h - .024 * e * e, -.262 - l * (1 - .1 * e * e))], (e * .5, 1, .3), .046, c1, c2, nhon=.1, lech=.04)
    t.chan_tran("chan", [(.072, .122, -.019), (.072, .108, -.026), (.072, .098, -.027), (.072, .060, -.014), (.072, .028, -.003), (.072, .0125, .0)], [.0105, .0125, .0120, .0098, .0100, .0118], .088, "#b8682c", c_vuot="#4a3a2c", sau=.26, cao_sau=1.3, mang=True, toe=.50)

    d0 = t.dau0

    def dung(p, u):
        h, q_ = sin(tau * u), nhip(u, (.10, 0), (.16, 1), (.40, 1), (.47, -1), (.76, -1), (.84, 0))
        p.gian("nguc", 1 + .010 * sin(2 * tau * u), 1)
        t.dung_yen(p)
        t.co_toi(p, d0 + (.010 * q_, -.008 + .008 * h, -.010 * abs(q_)), .04 * h, .65 * q_)
        p.xoay("duoi", 0, 0, .22 * sin(14 * tau * u) * dam(u, .60, rong=.08))
        chop_mat(p, u, (.13, .43, .80))

    def di(p, u):
        lac = sin(tau * u + .35)
        p.doi("goc", x=-.018 * lac)
        p.xoay("than", .02 * sin(2 * tau * u), -.085 * lac, .09 * sin(tau * u))
        t.buoc(p, u, .072, .040, .008, dat=.62, nga=.45, got=.55, cup=.8, lech=.022)
        g = sin(2 * tau * u - .5)
        t.co_toi(p, d0 + (0, -.010, .012 + .014 * g), .04 + .02 * g)
        p.xoay("duoi", 0, 0, -.12 * lac)
        chop_mat(p, u, (.4,))

    def doa(p, u):
        """Vươn cổ sát đất, há mỏ xì xì, cánh hé, giậm chân."""
        c = nhip(u, (.02, 0), (.18, 1), (.82, 1), (.98, 0))
        r = nhip(u, (.24, 0), (.32, 1), (.42, .3), (.52, 1), (.62, .3), (.70, 1), (.80, 0)) * c
        ng = sin(tau * 2 * (u - .2)) * c
        p.doi("goc", z=.012 * c, y=-.035 * r)
        p.xoay("than", .20 * c + .05 * r, 0, .10 * ng)
        for ch, l in zip(t.chan, (0, .5)):
            f = (u * 6 + l) % 1
            t.dat_chan(p, ch, dz=.022 * c * max(0, sin(tau * f)) if .16 < u < .84 else 0)
        dich = d0 * (1 - c) + np.array([.10 * ng, .285 + .03 * sin(tau * 3 * u), .470 + .075 * r]) * c + (0, .02 * sin(pi * c), .11 * sin(pi * c))
        t.co_toi(p, dich, .34 * c - .06 * r, .45 * ng, .10 * ng, goi=-.05 * sin(pi * min(1, c)) if c < 1 else 0)
        p.xoay("ham", .34 * c * (.7 + .3 * r))
        for s, b in HAI_BEN:
            p.xoay(f"canh_{b}", .05 * c, -s * (.22 * c + .10 * r + .03 * c * sin(9 * tau * u)), s * .16 * c)
        p.xoay("duoi", -.12 * c, 0, .10 * sin(8 * tau * u) * c)
        chop_mat(p, u, (.08, .92))

    t.dien("Dung tho", dung, 120, 2)
    t.dien("Di", di, 32)
    t.dien("Vuon co doa", doa, 96)
    t.xong()


BANG = {"seu-dau-do": seu_dau_do, "seu-bay": seu_bay, "co-trang": co_trang, "co-bay": co_bay, "ga-mai": ga_mai, "ga-con": ga_con, "ngong": ngong}
if __name__ == "__main__":
    chay(BANG)
