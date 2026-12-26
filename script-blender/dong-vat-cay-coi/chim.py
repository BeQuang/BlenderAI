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

    def canh_xep(self, W, z0, hang, R, theo=None, lun=.02):
        """Cánh xếp áp sườn. W: (z, y tâm, nửa ngang, nửa cao) của mặt ngoài cánh, từ đuôi ra trước, có thể kéo quá thân.

        hang như con_vat.canh_gap: u (m) lui từ z0 về sau, v (m) leo từ sườn lên lưng. R: bán kính đổi v ra góc."""
        W = np.array(W, float)
        with self.k.chat("la-xanh"), self.k.theo(theo or hai_ben("canh")):
            for s in (1, -1):
                def m(u, v, ra):
                    yc, rx, ry = (np.interp(z0 - u, W[:, 0], W[:, i]) for i in (1, 2, 3))
                    g = min(1.46, v / R)
                    t = min(1, max(0, (g - .55) / .75))
                    ra = .003 + ra * (1 - .75 * t) - .7 * lun * t
                    ra -= 1.7 * lun * min(1, max(0, 4 * lun - u) / (5 * lun)) ** 1.5 + .4 * lun * min(1, max(0, .15 - g) / .8)
                    return s * (rx + ra) * cos(g), y_(yc, ry, ra, g), z0 - u
                y_ = lambda yc, ry, ra, g: yc + (ry + ra) * sin(g)
                cv.canh_gap(self.k, m, hang)

    def chan_tran(self, ten, P, r, ngon, c, c_vuot="#4a3a30", sau=.4, cao_sau=1.0, mang=False, toe=.5, tu=0, canh=8):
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
                    k.ong(c, D, e * np.array([.95, .82, .86, .68, .74, .58, .5])[:len(D)], max(6, canh - 1))
                    k.ong(c_vuot, [D[-1] - d * l * .02, D[-1] + d * l * .09 + (0, e * .1, 0), D[-1] + d * l * .19 - (0, e * .42, 0)], [e * .42, e * .3, e * .05], 5)
                if mang:
                    A = [np.array([s * x, y * .9, z])] + [np.array([s * (x + sin(a) * ngon * q), e * .55, z + cos(a) * ngon * q]) for a, q in ((-toe, .84), (-toe / 2, .74), (0, .97), (toe / 2, .74), (toe * .95, .84))]
                    k.them(A, [[0, i, i + 1][::-s] for i in range(1, 5)], cv.mau(c) * .9)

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

    def long_canh(self, tc, sc, phu, mau_, goc=1.25, vong=.05, vuot=.03, duoi_canh=None, x0=None, dot=6, day=.004):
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
                ve(q, huong(max(0, q)), np.interp(i / (n - 1), np.linspace(0, 1, len(tc["dai"])), tc["dai"]), .01, -.0006 * i, 0, tc["rong"], mau_[0], mau_[1], nhon=tc.get("nhon", .15), vong=.06, lech=.05)
            n = sc["n"]
            for i in range(n):
                a = i / (n - 1)
                q = 2.0 + 1.0 * a
                ve(q, huong(q), np.interp(a, np.linspace(0, 1, len(sc["dai"])), sc["dai"]), .006, -.0006 * (i + tc["n"]), vuot * a, sc["rong"] * (1 - .25 * a), mau_[2], mau_[3], True, nhon=sc.get("nhon", .5) * (.4 + .6 * a), vong=.06, lech=.05)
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


def dau_seu(y, z):
    """Khối đầu sếu từ gáy ra gốc mỏ; (y, z): khớp đầu."""
    return loft([(y - .012, z - .022, .016, .014, .018), (y + .004, z - .004, .0255, .025, .027), (y + .009, z + .024, .0285, .0275, .0275), (y + .004, z + .054, .0245, .0215, .0235), (y - .003, z + .080, .0165, .0155, .0175), (y - .006, z + .098, .0115, .0115, .0125)], 20)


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
        t.buoc(p, u, .17, .15, .012, dat=.62, gap=(1.0, 1.0), nga=.42, got=.7)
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
        t.vo(p, u, .52, .12, .42, .22)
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


BANG = {"seu-dau-do": seu_dau_do, "seu-bay": seu_bay}
if __name__ == "__main__":
    chay(BANG)
