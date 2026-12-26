"""Thú rừng Việt Nam, nguyên con có động tác: hổ Đông Dương, voọc chà vá, khỉ vàng, sao la, voi rừng, nai, tê tê, gấu ngựa.

Chạy: python script-blender/dong-vat-cay-coi/thu_rung.py [tên ...]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thu import *
from contextlib import contextmanager
from mathutils.bvhtree import BVHTree

CHO = "dong-vat/hoang-da"


# ===================================================================
#                 ĐỒ NGHỀ RIÊNG: da có vằn, mồm há liền da
# ===================================================================
def net(V, P, bam=True):
    """Nét vẽ trên da: P = [(x, y, z, nửa bề rộng), ...]. Trả về độ sâu trong nét (m), dương là trong nét. bam: dính đường vẽ vào mặt da gần nhất."""
    P = np.array(P, float)
    if bam:
        P = noi_suy(P, 4)
        P[:, :3] = [V[np.argmin(((V - p) ** 2).sum(1))] for p in P[:, :3]]
    ra = np.full(len(V), -1.0)
    for a, b in zip(P, P[1:]):
        h = b[:3] - a[:3]
        t = np.clip((V - a[:3]) @ h / (h @ h + 1e-12), 0, 1)
        ra = np.maximum(ra, a[3] + (b[3] - a[3]) * t - np.linalg.norm(V - a[:3] - t[:, None] * h, axis=1))
    return ra


def pha(C, c, w):
    """Pha màu c vào C theo trọng số w (0..1)."""
    w = np.clip(w, 0, 1)[:, None]
    return C * (1 - w) + ma_mau(c) * w


class Rung(Thu):
    """Thu có thêm: da_van (mép vằn sắc nét dù lưới thưa) và mồm há liền da."""
    mom = None

    def __init__(self, ten, **kw):
        super().__init__(ten, CHO, "thu-rung", **kw)
        self.goc_to = []

    def da_van(self, ds, luoi, tg, truc, to, tao=(), muot=4, chat="long", co=.8, sau=None, buoc=.012, can=True, nguong=.10):
        """Như da(), nhưng khi rút lưới thì cạnh tam giác bám theo mép mảng màu.

        Cách làm: đẩy tạm mặt da nhô lên theo độ sáng của màu (buoc mét) rồi mới rút lưới, nên mép vằn thành gờ và được giữ; xong trả về mặt cũ.
        Màu ghi theo từng góc tam giác, chỗ hai màu gặp nhau thì tách góc."""
        so = np.cumsum([0] + [len(v) for v, _ in ds])
        V, F = cv._tam(np.concatenate([v for v, _ in ds]), [[i + so[n] for i in f] for n, (_, f_) in enumerate(ds) for f in f_],
                       ("REMESH", {"mode": "VOXEL", "voxel_size": luoi}), ("SMOOTH", {"factor": .5, "iterations": muot}))
        if len(tao):
            V = cv.nan_mat(V, F, tao)
        if sau:
            V = sau(V)
        C = np.clip(to(V), 0, 1)
        S = C ** .45
        L = S @ (.5, .5, 0) + .5 * (S[:, 0] - S[:, 2])
        Vd = V + cv.phap_tuyen(V, F) * (L * buoc)[:, None]
        Q, G = cv._tam(Vd, F, ("DECIMATE", {"ratio": min(1, tg / (len(F) * 2)), "use_collapse_triangulate": True, **({"use_symmetry": True, "symmetry_axis": "X"} if can else {})}))
        G = [f for f in {tuple(sorted(f)): f for f in G}.values() if len(f) == 3]
        F3 = np.array([q for f in F for q in ((f[0], f[1], f[2]), (f[0], f[2], f[3]))[:len(f) - 2]])

        def tra(cay, X, P):  # giá trị P của mặt gốc tại điểm gần X nhất
            ra = np.empty((len(X), 3))
            for i, x in enumerate(X):
                p, _, j, _ = cay.find_nearest(Vector(x))
                a, b, c = X0[F3[j]]
                M = np.stack([b - a, c - a], 1)
                u = np.linalg.solve(M.T @ M + 1e-14 * np.eye(2), M.T @ (np.array(p) - a))
                ra[i] = P[F3[j]].T @ (1 - u.sum(), u[0], u[1])
            return ra
        X0 = Vd
        P = tra(BVHTree.FromPolygons(Vd.tolist(), F3.tolist()), Q, V)
        X0 = V
        G = np.array(G)
        cay = BVHTree.FromPolygons(V.tolist(), F3.tolist())
        giua = P[G].mean(1, keepdims=True)
        K = tra(cay, (P[G] * .62 + giua * .38).reshape(-1, 3), C)
        # góc quanh một đỉnh: gần màu nhau thì lấy chung, khác hẳn thì chia hai cụm
        chi, S = G.ravel(), (K ** .45)
        lum = S @ (.5, .5, 0) + .5 * (S[:, 0] - S[:, 2])
        lo, hi = np.full(len(P), 9.0), np.full(len(P), -9.0)
        np.minimum.at(lo, chi, lum), np.maximum.at(hi, chi, lum)
        cum = chi * 2 + ((hi - lo > nguong)[chi] & (lum > (lo + hi)[chi] / 2))
        tong, dem = np.zeros((2 * len(P), 3)), np.zeros(2 * len(P))
        np.add.at(tong, cum, K), np.add.at(dem, cum, 1)
        K = (tong / np.maximum(dem, 1)[:, None])[cum]
        uv, vg = cv.uv_truc(P, truc)
        k = self.k
        with k.chat(chat, co=co), k.theo(self.trong_so):
            self.goc_to.append((len(k.F), len(G), K))
            dinh = np.zeros((len(P), 3))
            dinh[chi] = K
            k.them(P, G.tolist(), dinh, uv=uv, vong=vg)
        return P, G

    def nhap(self, k, o={}, *a, **kw):
        super().nhap(k, o, *a, **kw)
        xa = np.zeros(len(k.F), bool)
        for _, _, f0, so_f, _, noi in k.D:
            xa[f0:f0 + so_f] = noi == "xa"
        so = np.array([0 if x else len(f) for x, f in zip(xa, k.F)])
        dau = np.r_[0, np.cumsum(so)]
        d = self.phan[-1].data.color_attributes["Mau"].data
        q = np.empty(len(d) * 4, "f4")
        d.foreach_get("color", q)
        q = q.reshape(-1, 4)
        for f0, n, K in self.goc_to:
            q[dau[f0]:dau[f0 + n], :3] = np.clip(K / tv.bang_chat.trung_binh(k.H[f0]), 0, 1)
        d.foreach_set("color", q.ravel())
        return self

    # ----- đầu viết theo số liệu riêng rồi phóng to, dời, rút ngắn mõm một lượt -----
    PD = None

    def co_dau(self, goc, s=1.0, doi_=(0, 0), z1=9.0, ngan=1.0, rong=1.0):
        """goc: (y, z) tâm phóng; s: tỉ lệ; doi_: dời (y, z); phần trước z1 (theo số liệu gốc) rút ngắn `ngan` lần, bề ngang nhân `rong`."""
        self.PD = (np.array(goc, float), s, np.array(doi_, float), z1, ngan, rong)

    def h(self, V):
        """Số liệu đầu -> chỗ thật. V: (x, y, z) một điểm hoặc cả mảng."""
        if self.PD is None:
            return np.asarray(V, float)
        g, s, d, z1, n, r = self.PD
        V = np.array(V, float)
        z = V[..., 2]
        z = np.where(z > z1, z1 + (z - z1) * n, z)
        return np.stack([V[..., 0] * s * r, (V[..., 1] - g[0]) * s + g[0] + d[0], (z - g[1]) * s + g[1] + d[1]], -1)

    def h_nguoc(self, V):
        if self.PD is None:
            return V
        g, s, d, z1, n, r = self.PD
        z = (V[:, 2] - d[1] - g[1]) / s + g[1]
        return np.stack([V[:, 0] / s / r, (V[:, 1] - d[0] - g[0]) / s + g[0], np.where(z > z1, z1 + (z - z1) / n, z)], 1)

    def hk(self, *ds):
        """Các khối (V, F) của đầu -> chỗ thật."""
        return [(self.h(v), f) for v, f in ds]

    def ht(self, tao):
        """Các vết nặn của đầu -> chỗ thật."""
        s = self.PD[1] if self.PD else 1
        return [(tuple(self.h(p)), tuple(np.array(q) * s) if not np.isscalar(q) else q * s, c * s) for p, q, c in tao]

    @contextmanager
    def dau(self):
        """Mọi hình thêm vào trong khối with này viết theo số liệu đầu; chỉ dùng với xương cố định (dau, ham, tai, mat)."""
        n, X = len(self.k.V), set(self.X)
        yield
        for V in self.k.V[n:]:
            V[:] = self.h(V)
        for b in set(self.X) - X:
            a, c, cha, r_ = self.X[b]
            self.X[b] = (tuple(self.h(a)), tuple(self.h(c)), cha, r_)

    def tai_(self, goc, ngon, rong, **kw):
        """Đôi tai tròn đầu, vẫy được."""
        with self.k.theo(hai_ben("tai")), self.k.chat("long", co=.6):
            tai_tron(self.k, goc, ngon, rong, **kw)
        for s, n in HAI_BEN:
            self.them_xuong(f"tai_{n}", (s * goc[0], *goc[1:]), (s * ngon[0], *ngon[1:]), "dau")

    # ----- mồm há liền da: dựng lúc há một góc, động tác khép lại -----
    def mom_ha(self, goc, truoc, mep, ha):
        """goc: (y, z) khớp hàm; truoc: (y, z) đầu môi lúc NGẬM; mep: z của khoé mồm; ha: góc đang há lúc dựng (rad)."""
        self.mom = (np.array(goc, float), math_goc(goc, truoc), mep - goc[1], ha)
        q = [self.h((0, *p)) for p in (goc, truoc, self.xoay_ham([(*truoc, 0)])[0][:2])]
        self.ha_that = math_goc(q[0][1:], q[1][1:]) - math_goc(q[0][1:], q[2][1:])
        self.them_xuong("ham", self.h((0, *goc)), self.h((0, *self.xoay_ham([(*truoc, 0)])[0][:2])), "dau")

    def xoay_ham(self, tram):
        """Quay các trạm loft (y, z, ...) của hàm dưới, viết ở thế ngậm, sang thế há."""
        g, _, _, ha = self.mom
        ra = []
        for y, z, *con in tram:
            dy, dz = y - g[0], z - g[1]
            ra.append((g[0] + dy * cos(ha) - dz * sin(ha), g[1] + dy * sin(ha) + dz * cos(ha), *con))
        return ra

    def goc_mom(self, V):
        """(góc so với đường mồm lúc ngậm, bán kính) của từng điểm quanh khớp hàm."""
        g, a0, _, _ = self.mom
        dy, dz = V[:, 1] - g[0], V[:, 2] - g[1]
        return (np.arctan2(dy, dz) - a0 + pi) % tau - pi, np.hypot(dy, dz)

    def trong_so(self, V, chi=None, bo=()):
        w = super().trong_so(V, chi, bo)
        if self.mom is not None and not chi and "dau" in w:
            a, r = self.goc_mom(self.h_nguoc(np.asarray(V, float)))
            _, _, m, ha = self.mom
            ngoai = len_xuong(.75 * m, 1.05 * m, r)  # trước khoé mồm thì tách gọn, sau khoé thì chuyển mềm
            rong = .62 * (1 - ngoai) + .16 * ha * ngoai
            giua = -ha * (.5 + .1 * ngoai)
            q = len_xuong(giua + rong, giua - rong, a) * len_xuong(.1 * m, .55 * m, r) * (a > -2.4) * w["dau"]
            w["ham"], w["dau"] = q, w["dau"] - q
        return w

    def ha_mom(self, p, a=0.0, lech=0.0):
        """a: góc há thật (0 là ngậm)."""
        p.xoay("ham", a - self.ha_that, 0, lech)


def math_goc(a, b):
    return float(np.arctan2(b[0] - a[0], b[1] - a[1]))


def tai_tron(k, goc, ngon, rong, huong=(0, 0, 1), c="#ffffff", c2="#e0b8a4", sau=.35, day=.006, dang=(.80, .98, 1.0, .92, .72, .42), cup=0.0, loe=0.0):
    """Đôi tai tròn đầu. dang: bề ngang (so với rong) từ chân lên chóp; loe: hai mép cong ngược ra sau."""
    goc, ngon, huong = (np.array(q, float) for q in (goc, ngon, huong))
    d = ngon - goc
    dai = np.linalg.norm(d)
    d /= dai
    n = huong - d * (huong @ d)
    n /= np.linalg.norm(n)
    g = np.cross(d, n)
    m, canh = len(dang) + 1, 9
    for s in (1, -1):
        V, T = [], []
        for i in range(m):
            q = sin(pi / 2 * i / (m - 1))
            w = rong / 2 * (dang[i] if i < m - 1 else .06)
            for j in range(canh):
                a = j / (canh - 1) * 2 - 1
                V.append(goc + d * dai * (q - .10 * (1 - q) * a * a) + g * a * w + n * (sau * rong * (a * a - .5) * (1 - .5 * q) - loe * rong * a ** 4 + cup * q * q))
                T.append((q, abs(a)))
        V, T = np.array(V), np.array(T)
        ngoai = V - n * day * (1 - .6 * T[:, :1]) * (1 - T[:, 1:] ** 4)
        F = [[i * canh + j, i * canh + j + 1, (i + 1) * canh + j + 1, (i + 1) * canh + j] for i in range(m - 1) for j in range(canh - 1)]
        L = len(V)
        mau_ = np.concatenate([tv.tron(c2, c, np.clip(np.maximum(T[:, 1] * 2.6 - 1.7, T[:, 0] * 4 - 3.1), 0, 1)), np.broadcast_to(ma_mau(c), V.shape)])
        W = np.concatenate([V, ngoai]) * (s, 1, 1)
        F = F + [[a + L for a in f[::-1]] for f in F]
        k.them(W, F if s > 0 else [f[::-1] for f in F], mau_, uv=np.tile(np.c_[T[:, 1] * rong, T[:, 0] * dai], (2, 1)))


def dem_thit(P, z=0):
    """Dời danh sách khối (V, F) sang bên trái theo x, z rồi soi gương."""
    x, z = P
    return lambda ds: [q for v, f in ds for q in doi((v + (x, 0, z), f))]


def vuot_doi(k, x, y, z, r, dai=1.35, c="#3a312b"):
    for s in (1, -1):
        with k.tai(s * x, 0, z):
            cv.vuot(k, y, 0, r, dai, 4, c)


# ===================================================================
#                              HỔ ĐÔNG DƯƠNG
# ===================================================================
def ho_dong_duong():
    """Hổ đực Đông Dương: vai cao 0,92 m, đầu và mình 1,75 m, đuôi 0,95 m; vằn đen mảnh, hay chập đôi."""
    t = Rung("ho-dong-duong")
    k, NEN = t.k, "#ac7039"
    CT = [(.12, .74, .37), (.128, .485, .30), (.118, .165, .345), (.118, .06, .37), (.118, .02, .49)]
    CS = [(.10, .76, -.49), (.135, .475, -.36), (.122, .235, -.60), (.122, .055, -.55), (.122, .02, -.43)]
    t.xuong_song([
        ("hong", (0, .78, -.36), (0, .78, -.62), "goc", (.20, .15)), ("lung", (0, .76, -.32), (0, .74, .10), "goc", .20), ("nguc", (0, .74, .12), (0, .78, .46), "lung", (.21, .19)),
        ("co_1", (0, .80, .48), (0, .86, .62), "nguc", (.16, .13)), ("co_2", (0, .86, .62), (0, .92, .73), "co_1", (.13, .11)), ("dau", (0, .925, .75), (0, .89, 1.03), "co_2", (.12, .08))])
    t.them_chan("truoc", CT, "nguc", (.13, .085, .055, .05, .055))
    t.them_chan("sau", CS, "hong", (.15, .10, .05, .045, .055), truoc=False)
    DUOI = [(0, .83, -.70), (0, .77, -.80), (0, .56, -.92), (0, .34, -1.02), (0, .23, -1.18), (0, .27, -1.36), (0, .36, -1.46)]
    n = t.chuoi_xuong("duoi", DUOI, "hong", .035, 6)
    t.co_dau((.88, .76), 1.36, (.005, -.03), .90, .72)
    t.mom_ha((.885, .81), (.850, 1.03), .925, .26)

    than = loft([(.80, -.74, .035, .04, .05), (.785, -.69, .09, .085, .11), (.745, -.55, .142, .145, .19), (.715, -.30, .152, .145, .245), (.70, -.02, .172, .155, .285), (.69, .20, .184, .18, .295), (.705, .39, .172, .20, .295),
                 (.755, .53, .146, .180, .235), (.825, .65, .134, .150, .185), (.885, .74, .122, .125, .145), (.91, .80, .10, .095, .11)], 28)
    dau = loft([(.93, .70, .05, .05, .05), (.935, .75, .102, .078, .09), (.93, .81, .118, .088, .09), (.918, .865, .108, .083, .07), (.90, .915, .086, .070, .042), (.892, .955, .077, .062, .032), (.888, .995, .072, .054, .028), (.884, 1.03, .060, .044, .024), (.88, 1.052, .034, .026, .016)], 24)
    ham = loft(t.xoay_ham([(.862, .79, .075, .02, .050), (.850, .85, .074, .015, .050), (.839, .91, .056, .012, .044), (.834, .96, .048, .011, .038), (.834, .995, .041, .011, .031), (.837, 1.014, .024, .008, .017)]), 20)
    ban = lambda y, z, r, d: dem_thit((.118 if z > 0 else .122, 0))(cv.ban_chan(0, z, r, d))
    ds = [than, *doi(bau((.09, .69, -.50), (.085, .20, .17), (.15, 0, 0))), *doi(bau((.105, .55, -.42), (.075, .15, .13), (.35, 0, 0))), *doi(bau((.10, .70, .36), (.075, .205, .14), (-.2, 0, 0))), *doi(bau((.115, .57, .33), (.07, .13, .11))),
          *t.hk(dau, ham, *doi(bau((.078, .895, .80), (.055, .07, .06))), *doi(bau((.074, .853, .775), (.046, .078, .052), (0, 0, .25))), *doi(bau((.036, .876, .998), (.041, .038, .048))), bau((0, .872, 1.012), (.022, .026, .032)), *doi(bau((.063, .878, .945), (.018, .022, .05)))),
          *ong_chan([(.115, .70, .37, .07, .11, .12), (.130, .56, .325, .086, .108, .112), (.132, .47, .305, .082, .092, .098), (.126, .37, .316, .074, .078, .078), (.121, .27, .333, .064, .066, .062), (.119, .18, .343, .058, .060, .058), (.118, .10, .358, .060, .062, .056), (.118, .05, .375, .060, .064, .058)], 16),
          *ong_chan([(.11, .68, -.47, .075, .12, .13), (.13, .52, -.41, .078, .11, .115), (.134, .42, -.435, .062, .078, .078), (.128, .33, -.52, .047, .053, .053), (.123, .25, -.585, .040, .042, .048), (.122, .17, -.582, .041, .042, .042), (.122, .10, -.565, .045, .046, .043), (.122, .05, -.545, .048, .053, .048)], 16),
          *ban(0, .405, .084, 1.08), *ban(0, -.51, .076, 1.10)]

    r_ = np.random.default_rng(11)
    VAN = []
    for s in (1, -1):  # vằn sườn: (bên, z ở sống lưng, độ xiên, góc hết, nửa bề rộng, tách đôi)
        z = -.40
        while z < .56:
            VAN.append((s, z + r_.uniform(-.012, .012), r_.uniform(-.045, .0), r_.uniform(1.9, 2.65) if .22 > z else r_.uniform(1.0, 1.5), r_.uniform(.0105, .0145), r_.random() < .45 and z < .22, r_.uniform(0, 6)))
            if r_.random() < .6 and z < .2:  # vằn phụ ngắn lửng dưới sườn
                VAN.append((s, z + .036, r_.uniform(-.04, 0), r_.uniform(1.8, 2.5), .009, None, r_.uniform(0, 6)))
            z += r_.uniform(.062, .08)
    ZT, YT = np.array([-.74, -.55, -.3, -.02, .2, .39, .53, .65, .74]), np.array([.80, .745, .715, .70, .69, .705, .755, .825, .885])

    def van(V):
        """Độ sâu trong vằn (m)."""
        ax, y, z, s = np.abs(V[:, 0]), V[:, 1], V[:, 2], np.sign(V[:, 0])
        song = .006 * np.sin(y * 31 + z * 9 + s) + .004 * np.sin(y * 67 + 2 * s)
        g = np.arctan2(ax, y - np.interp(z, ZT, YT))
        f = np.full(len(V), -1.0)
        thanh = (z > -.30 - .03 * np.sin(y * 20)) & (z < .66) & ((y > .46) | (ax < .07))
        for b, z0, xien, het, w, tach, ph in VAN:
            zc = z0 + xien * g + .010 * np.sin(g * 3.1 + ph)
            u = g / het
            if tach is None:
                be = w * np.clip(1 - np.abs(u - .78) / .30, 0, None) ** .6
                q = be - np.abs(z - zc)
            else:
                be = w * (.55 + .75 * np.clip(u * 3, 0, 1)) * np.clip((1 - u) * 1.6, 0, 1) ** .7
                no = .021 * np.sin(pi * np.clip((u - .25) / .65, 0, 1)) if tach else 0
                q = np.maximum(be * (.72 if tach else 1) - np.abs(z - zc - no), be * (.72 if tach else -9) - np.abs(z - zc + no))
            f = np.maximum(f, np.where(thanh & ((s == b) | (ax < .012)) & (u < 1.12), q, -1))
        # mông, đùi: vằn toả từ nếp háng
        dy, dz = y - .47, -(z + .27)
        a, r = np.arctan2(dz, dy), np.hypot(dy, dz)
        for i, a0 in enumerate(np.arange(.17, 2.1, .19)):
            be = (.0125 - .003 * (i % 2)) * np.clip((r - .13 - .035 * (i * 2 % 3)) / .10, 0, 1) ** .7
            f = np.maximum(f, np.where((z < -.29) & (y > .36), be - np.abs(a - a0 - .07 * np.sin(r * 17 + i * 2 + s)) * r, -1))
        # chân sau dưới gối: khoang ngang, hở ở mặt trong
        for y0, w in ((.40, .010), (.345, .009), (.29, .0085), (.235, .007), (.185, .005)):
            f = np.maximum(f, np.where((z < -.3) & (y < .43), w * np.clip((ax - .09) / .03, 0, 1) - np.abs(y - y0 - song - .25 * (z + .5)), -1))
        # chân trước: vài vạch mờ ở mặt trong và phía sau
        for y0, w in ((.50, .008), (.43, .007), (.36, .006)):
            f = np.maximum(f, np.where((z > .15) & (z < .5) & (y < .56), w * np.clip((.115 - ax) / .03, 0, 1) - np.abs(y - y0 - song), -1))
        # chân trước mặt ngoài: vạch ngắn vòng từ sau ra, thưa và nhạt dần xuống dưới
        for i, (y0, w, dai) in enumerate(((.60, .0085, .10), (.525, .009, .115), (.455, .0085, .10), (.385, .008, .10), (.315, .0065, .085), (.25, .005, .07))):
            q = z - (.315 + .05 * np.clip((.45 - y) / .3, 0, 1)) + .075  # 0 ở mép sau chân
            be = w * np.clip(1 - q / dai, 0, 1) ** .6
            f = np.maximum(f, np.where((z > .14) & (z < .50) & (y < .66) & (ax > .115), be - np.abs(y - y0 - song - .28 * q), -1))
        # đầu: trán, gò mày, má
        W = np.abs(t.h_nguoc(V))
        for P in ([(.0, 1.012, .80, .005), (.012, 1.005, .845, .006), (.022, .985, .888, .003)], [(.030, 1.012, .80, .006), (.042, 1.0, .845, .006), (.040, .988, .878, .002)], [(.0, .992, .888, .006), (.018, .994, .870, .005), (.030, .996, .855, .002)],
                  [(.0, .884, 1.05, .0022), (.0, .855, 1.05, .0022)], [(.0, .973, .915, .004), (.016, .978, .902, .004), (.027, .982, .89, .001)], [(.056, 1.01, .775, .006), (.074, .985, .81, .006), (.078, .965, .845, .002)],
                  [(.066, .945, .905, .004), (.088, .930, .875, .007), (.108, .905, .845, .007), (.112, .875, .82, .003)], [(.098, .965, .835, .003), (.116, .94, .81, .007), (.122, .90, .785, .007), (.112, .85, .775, .003)],
                  [(.085, 1.0, .75, .004), (.112, .95, .765, .008), (.118, .89, .745, .008), (.10, .83, .735, .003)], [(.09, .895, .895, .002), (.10, .875, .865, .005), (.10, .85, .84, .002)],
                  [(.0, .975, .70, .008), (.06, .965, .69, .009), (.10, .92, .675, .008), (.115, .85, .66, .003)], [(.0, .945, .64, .008), (.06, .93, .625, .009), (.105, .87, .61, .008), (.12, .80, .60, .003)]):
            f = np.maximum(f, net(W, P))
        return f

    def to(V):
        ax, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]
        TR = "#ded5c6"
        C = to_mau(V, NEN, [((0, .90, -.1), (.11, .10, .75), "#8f5626", .6), ((.15, .62, 0), (.07, .12, .5), "#b9834f", .7)], co=.3, bien=.10)
        yc = np.interp(z, ZT, YT)
        C = pha(C, TR, len_xuong(2.05, 2.55, np.arctan2(ax, y - yc)) * (z < .5) * (z > -.75) * len_xuong(.40, .47, y))
        C = pha(C, TR, len_xuong(.075, .045, ax) * len_xuong(.80, .68, y) * (z > .42))  # ức
        C = pha(C, TR, len_xuong(.112, .088, ax) * len_xuong(.56, .46, y) * (z > .1))  # mặt trong chân
        C = pha(C, TR, len_xuong(.10, .075, ax) * len_xuong(.60, .45, y) * (z < -.2))
        C = pha(C, "#cda67a", len_xuong(.16, .04, y) * .6)
        D = np.abs(t.h_nguoc(V))
        for q, r, c, m in (((.052, .982, .885), (.03, .016, .03), TR, .4), ((.105, .885, .845), (.045, .05, .055), TR, .35), ((.058, .866, .985), (.050, .034, .075), TR, .25), ((0, .845, 1.04), (.05, .022, .05), TR, .3), ((0, .82, .90), (.085, .045, .13), TR, .35), ((.09, .82, .77), (.05, .05, .05), TR, .5),
                           ((0, .93, .985), (.026, .02, .05), "#b87a42", .5), ((.05, .935, .925), (.022, .010, .02), TR, .5)):
            C = to_mau_them(C, D, q, r, c, m)
        C = pha(C, "#17110e", len_xuong(-.0012, .0012, van(V)) * .96)
        # viền mắt, môi, trong mồm
        W, ax, z = D, D[:, 0], D[:, 2]
        C = pha(C, "#17110e", len_xuong(-.002, .002, net(W, [(.030, .934, .945, .003), (.040, .947, .930, .006), (.060, .957, .908, .006), (.070, .958, .895, .003)])))
        a, r = t.goc_mom(D)
        ha, be = t.mom[3], np.interp(z, [.90, .95, 1.0, 1.04], [.072, .064, .058, .034])
        trong = (a < .012) & (a > -ha - .03) & (r > .098)
        C = pha(C, "#2a1a16", trong * len_xuong(be + .006, be - .002, ax))
        C = pha(C, "#8f4c46", trong * len_xuong(be - .006, be - .016, ax) * (a < -.02) * (a > -ha + .0))
        for i in range(4):  # hàng chân râu
            C = pha(C, "#3a2c24", .8 * len_xuong(-.001, .001, net(W, [(.030, .892 - i * .0065, 1.032 - .002 * i, .0012), (.062, .893 - i * .0075, .985, .0012)])))
        return C

    def to_mau_them(C, V, q, r, c, m):
        d = np.sqrt((((V - q) / r) ** 2).sum(1))
        w = np.clip((1 + m - d) / (2 * m), 0, 1)
        return pha(C, c, w * w * (3 - 2 * w))

    t.da_van(ds, .0072, 9000, [(.79, -.72), (.72, -.2), (.71, .35), (.90, .75), (.88, 1.05)], to, muot=4, can=False, co=.7, tao=t.ht([
        ((.051, .953, .918), (.019, .015, .02), -.012), ((.053, .974, .908), (.03, .010, .02), .010), ((.030, .925, .96), (.012, .02, .03), -.004), ((0, .93, .97), (.014, .02, .05), .003), ((0, 1.01, .86), (.012, .03, .05), -.004),
        ((.014, .893, 1.048), (.006, .005, .008), -.006), ((0, .868, 1.05), (.004, .02, .02), -.006)]) + [((.13, .70, .20), (.05, .16, .035), -.012), ((.13, .66, -.27), (.05, .12, .05), -.014), ((.0, .90, .38), (.03, .06, .10), -.010),
        ((.14, .52, .37), (.03, .10, .02), .006), ((.12, .28, -.575), (.03, .05, .014), -.006)])
    with t.dau():
        t.mat(.0495, .9525, .9165, .0145, huong=(.50, .10, 1), con="#b98a2e", c="#120c08", mi="#17100c", dai=1.32, mi_day=.24)
        with k.theo("dau"):
            with k.chat("nhua"):  # mũi
                V, F = loft([(.912, 1.026, .026, .009, .014), (.905, 1.050, .025, .010, .017), (.898, 1.062, .017, .008, .015), (.893, 1.067, .005, .003, .007)], 14, 3)
                k.them(V, F, "#a8655c")
            with k.chat("men"):  # răng trên
                for s in (1, -1):
                    k.ong("#e8dfc8", noi_suy([(s * .031, .872, 1.006), (s * .032, .848, 1.010), (s * .029, .826, 1.000)], 3), np.linspace(.0085, .0015, 7), 7)
                    for i in range(3):
                        k.cau("#e2d8c0", s * (.005 + i * .0085), .853, 1.026 - i * .004, .0042, .008, .004, 1)
                    k.ong("#e2d8c0", [(s * .052, .866, .965), (s * .053, .846, .955), (s * .052, .864, .94)], [.006, .005, .006], 5)
        with k.theo("ham"), k.chat("men"):
            for s in (1, -1):
                a, b, c = t.xoay_ham([(.84, .990), (.868, 1.001), (.893, .996)])
                k.ong("#e8dfc8", noi_suy([(s * .024, *a), (s * .025, *b), (s * .025, *c)], 3), np.linspace(.0075, .0014, 7), 7)
                for i in range(3):
                    k.cau("#e2d8c0", s * (.004 + i * .007), *t.xoay_ham([(.848, 1.006 - i * .003)])[0], .0035, .007, .0035, 1)
        with k.theo("ham"), k.chat("nhua"):
            q = t.xoay_ham([(.846, .87), (.852, .93), (.851, .975), (.847, .99)])
            V, F = loft([(y, z, r, .006, .006) for (y, z), r in zip(q, (.03, .03, .025, .012))], 12, 3)
            k.them(V, F, "#b5625c")
        t.tai_((.072, .994, .778), (.100, 1.044, .768), .064, huong=(.35, .0, 1), c="#241a15", c2="#cdbda6", day=.012, sau=.40)
        with k.theo(hai_ben("tai")), k.chat("long", co=.6):  # đốm trắng sau tai
            for s in (1, -1):
                k.cau("#ddd3c2", s * .088, 1.026, .752, .014, .011, .005, 1, xoay_=(0, s * .3, 0))
        with k.theo("dau"):
            cv.rau(k, .055, .882, 1.0, .13, 5, day=.0011)
    with k.chat("nhua"):
        for b, x, z, r in (("truoc_ban", .118, .405, .084), ("sau_ban", .122, -.51, .076)):
            with k.theo(hai_ben(b)):
                vuot_doi(k, x, 0, z, r, 1.09)
    with k.theo(t.quanh("duoi", "hong")), k.chat("long", co=.6):
        P = noi_suy(DUOI, 9)
        P = np.r_[[(0, .80, -.62)], P]
        u = np.linspace(0, 1, len(P))
        r = np.interp(u, [0, .06, .15, .5, .93, 1], [.055, .046, .036, .030, .025, .008])
        V, F = loft(np.c_[P, r, r, r], 12, 1)
        d = np.r_[np.repeat(u, 12), 0, 1]
        khoang = ((d * 13.5) % 1 > .56) & (d > .16) | (d > .93)
        tren = np.r_[np.tile(np.sin(np.linspace(0, tau, 12, endpoint=False)), len(P)), 0, 0]
        C = np.where((tren > .3)[:, None], ma_mau("#cdb593"), ma_mau(NEN))
        # mỗi khoang một màu đều: tách đỉnh theo mặt cho mép khoang gọn
        F3 = [f for f in F]
        W, G, M = [], [], []
        for f in F3:
            m = khoang[f].mean() > .5
            G.append(list(range(len(W), len(W) + len(f))))
            W += [V[i] for i in f]
            M += [ma_mau("#17110e") if m else C[i] for i in f]
        k.them(*_han_dinh(np.array(W), G, np.array(M)))

    NGAM = 0.0

    def dung(p, u):
        h = sin(tau * u)
        p.gian("lung", 1 + .014 * sin(2 * tau * u), 1)
        p.xoay("co_1", .02 * h, 0, .08 * h)
        p.xoay("dau", .03 * sin(tau * u - .6), .03 * h, .18 * h)
        t.ha_mom(p, -.035)
        t.dung_yen(p)
        t.duoi_vay(p, u, n, .16)
        t.tai_dong(p, u, .1, vay=.35)
        chop_mat(p, u, (.3, .72))

    def di(p, u):
        p.xoay("lung", 0, .025 * sin(tau * u), .035 * sin(tau * u))
        p.xoay("hong", 0, -.03 * sin(tau * u), -.05 * sin(tau * u))
        p.xoay("nguc", .02 * sin(2 * tau * u), 0, -.03 * sin(tau * u))
        t.buoc(p, u, .24, .085, .025, dat=.64, gap=(1.0, .5), nga=.30, got=.7)
        p.xoay("co_1", .10 + .03 * sin(2 * tau * u + .5), 0, .02 * sin(tau * u))
        p.xoay("dau", -.05 + .03 * sin(2 * tau * u - .8), 0, .03 * sin(tau * u))
        t.ha_mom(p, -.01)
        t.duoi_vay(p, u, n, .11)
        t.tai_dong(p, u, .05)

    def rinh(p, u):
        p.doi("goc", z=-.15)
        p.xoay("lung", .03, .02 * sin(tau * u), .03 * sin(tau * u))
        p.xoay("hong", -.03, -.02 * sin(tau * u), -.03 * sin(tau * u))
        t.buoc(p, u, .20, .06, .0, dat=.72, gap=(1.1, .6), nga=.32, got=.6)
        p.xoay("co_1", .42 + .02 * sin(2 * tau * u))
        p.xoay("co_2", .10)
        p.xoay("dau", -.42 - .02 * sin(2 * tau * u))
        t.ha_mom(p, .0)
        t.duoi_vay(p, 2 * u, n, .05, nang=.25)
        p.xoay(f"duoi_{n}", 0, .5 * sin(2 * tau * u), 0)
        for s, b in HAI_BEN:
            p.xoay(f"tai_{b}", .12, 0, s * .1)

    def gam(p, u):
        c = muot(.05, .28, u) - muot(.72, .95, u)
        rung = c * .02 * sin(tau * 14 * u)
        p.doi("goc", y=-.05 * c, z=-.04 * c)
        p.xoay("nguc", .06 * c)
        t.dung_yen(p)
        p.xoay("co_1", .16 * c, 0, .05 * c)
        p.xoay("co_2", .05 * c)
        p.xoay("dau", -.46 * c + rung, .05 * c, .10 * c)
        t.ha_mom(p, .05 * (1 - c) + .82 * c + rung)
        for s, b in HAI_BEN:
            p.xoay(f"tai_{b}", .5 * c, 0, s * .6 * c)
            p.gian(f"mat_{b}", 1, 1 - .45 * c)
        t.duoi_vay(p, 2 * u, n, .10 + .12 * c, nang=.3 * c)

    def nam(p, u):
        h = sin(tau * u)
        p.doi("goc", z=-.408)
        p.xoay("goc", -.05)
        p.gian("lung", 1 + .016 * sin(2 * tau * u), 1)
        p.xoay("nguc", -.04)
        for c in t.chan:
            if c["truoc"]:
                t.dat_chan(p, c, c["s"] * .02, -.30, .015, -1.30, .0)
            else:
                t.dat_chan(p, c, c["s"] * .06, -.12, .02, -1.32, .0)
        p.xoay("co_1", -.10 + .02 * h, 0, .15 * h)
        p.xoay("dau", .06 + .03 * sin(tau * u - .5), .03 * h, .25 * h)
        t.ha_mom(p, .10 + .05 * sin(4 * tau * u))
        for i in range(n):
            p.xoay(f"duoi_{i + 1}", (.20, .28, .20, .0, -.26, -.26)[i], .0, .12 * sin(tau * u - .6 * i) * (i > 2))
        t.tai_dong(p, u, .1, vay=.6)
        chop_mat(p, u, (.2, .55, .62))

    t.dien("Dung tho", dung, 96, 2)
    t.dien("Di", di, 32)
    t.dien("Rinh moi", rinh, 60, 2)
    t.dien("Gam", gam, 72, 2)
    t.dien("Nam nghi", nam, 96, 2)
    t.xong(xa=4200)


# ===================================================================
#                     KHỈ, VOỌC: khung ngồi và đồ nghề chung
# ===================================================================
def khoa(u, *moc):
    """Giá trị đi mềm qua các mốc (thời điểm, giá trị hay bộ giá trị)."""
    if u <= moc[0][0]:
        return np.array(moc[0][1], float)
    for (a, p), (b, q) in zip(moc, moc[1:]):
        if u <= b:
            return np.array(p, float) + (np.array(q, float) - np.array(p, float)) * muot(a, b, u)
    return np.array(moc[-1][1], float)


def tay_toi(t, p, ben, dich, khuyu, ong=(0, 0, 0), ban=None, s=None):
    """Đưa cổ tay bên `ben` ("T", "P") tới điểm dich (x, y, z của hình, viết cho tay trái rồi tự soi gương); khuyu: hướng cùi chỏ.

    ong, ban: góc của lòng bàn tay và ngón so với lúc nghỉ (trục Blender)."""
    s = 1 if ben == "T" else -1
    p.voi(f"truoc_dui_{ben}", f"truoc_cang_{ben}", _bl3((dich[0] * s, *dich[1:])), _bl3((khuyu[0] * s, *khuyu[1:])))
    p.huong(f"truoc_ong_{ben}", ong[0], ong[1] * s, ong[2] * s)
    b = ong if ban is None else ban
    p.huong(f"truoc_ban_{ben}", b[0], b[1] * s, b[2] * s)


def _bl3(q):
    return (q[0], -q[2], q[1])


def ngon_tay(co, dot_, ngon, r, xoe, so=4, cai=None):
    """Bàn tay, bàn chân khỉ bên trái: mu bàn từ co tới dot_, các ngón dài tới ngon, xoe theo x; cai: chóp ngón cái."""
    co, dot_, ngon = (np.array(q, float) for q in (co, dot_, ngon))
    ds = [loft([(*(co + (dot_ - co) * q), w * r, d * r, d * r) for q, w, d in ((-.15, 1.6, 1.4), (.3, 2.3, 1.35), (.75, 3.0, 1.3), (1.1, 2.6, 1.1))], 12, 2)]
    for i in range(so):
        a = (i - (so - 1) / 2) / (so - 1) * 2
        g = dot_ + (a * r * 2.1, 0, 0)
        n = ngon + (a * (r * 2.1 + xoe), abs(a) * r * .8, -abs(a) * r * .8)
        ds.append(loft([(*(g + (n - g) * q + (0, r * .8 * sin(pi * q), r * .8 * sin(pi * q))), w * r, w * r, w * r) for q, w in ((-.2, .9), (.3, .95), (.6, .85), (.92, .75), (1.0, .4))], 8, 2))
    if cai is not None:
        g = co + (dot_ - co) * .45 + (-r * 1.6, 0, 0)
        ds.append(loft([(*(g + (np.array(cai) - g) * q), w * r, w * r, w * r) for q, w in ((-.2, 1.0), (.5, .9), (.9, .8), (1, .4))], 8, 2))
    return ds


def cap(ds):
    return [q for d in ds for q in doi(d)]


def rau_xoa(k, P, H, dai, rong, c, c2, ru=.15, dot=2):
    """Sợi lông dẹt vót nhọn: P gốc, H hướng (đều là mảng n x 3), dai: mảng độ dài."""
    for p, h, d in zip(P, H, dai):
        h = h / np.linalg.norm(h)
        ng = np.cross(h, (0, .3, 1))
        k.la(c, p, h, d, rong, c2, ru, dot=dot, len_=np.cross(ng, h) + (0, .01, 0))


# ===================================================================
#                         VOỌC CHÀ VÁ CHÂN NÂU
# ===================================================================
def cay_ngoi(k, Y, rx=.075, z0=.035):
    """Thân cây có cành ngang để thú ngồi (mặt cành ở độ cao Y), chùm lá ở đầu cành và một nhánh lá trong tầm tay."""
    V, V2 = "#6f6254", "#8a7c69"
    r_ = np.random.default_rng(4)
    with k.theo("goc"):
        with k.chat("vo-cay", co=.55):
            x = -.42
            H = Y + .62
            k.ong(V, noi_suy([(x - .02, -.02, z0 - .03), (x + .015, Y * .32, z0), (x - .02, Y * .8, z0 - .01), (x - .03, Y + .17, z0 - .02), (x - .07, Y + .45, z0 - .05), (x - .12, H, z0 - .02)], 3), np.interp(np.linspace(0, 1, 16), [0, .06, .2, .6, .85, 1], [.135, .098, .080, .072, .045, .014]), 9, c2=V2)
            for a in (.4, 1.7, 2.9, 4.2, 5.4):  # rễ bạnh
                k.ong(V, [(x + .06 * cos(a), .12, z0 + .06 * sin(a)), (x + .13 * cos(a), .04, z0 + .13 * sin(a)), (x + .22 * cos(a), -.02, z0 + .22 * sin(a))], [.045, .034, .010], 5)
            k.ong(V, noi_suy([(x - .02, Y - .17, z0 - .01), (x + .15, Y - .092, z0), (x + .32, Y - rx, z0), (x + .56, Y - rx, z0), (x + .76, Y - .06, z0 + .01), (x + .93, Y + .0, z0 + .0), (x + 1.08, Y + .09, z0 - .03)], 3), np.interp(np.linspace(0, 1, 19), [0, .15, .4, .62, 1], [.082, .080, rx, .058, .012]), 9, c2=V2)
            canh = [[(x + .80, Y - .04, z0 + .01), (x + .83, Y + .13, z0 + .08), (x + .80, Y + .33, z0 + .15), (x + .76, Y + .46, z0 + .17)], [(x - .05, Y + .38, z0 - .03), (x + .03, Y + .55, z0 - .09), (x + .13, Y + .67, z0 - .15), (x + .26, Y + .75, z0 - .19)],
                    [(x - .07, Y + .46, z0 - .03), (x - .18, Y + .58, z0 + .06), (x - .32, Y + .63, z0 + .12)], [(x + .91, Y, z0), (x + 1.01, Y - .03, z0 + .12), (x + 1.10, Y - .02, z0 + .2)], [(x - .03, Y + .1, z0), (x - .15, Y + .20, z0 - .08), (x - .28, Y + .24, z0 - .12)]]
            for P in canh:
                k.ong(V2, noi_suy(P, 3), np.linspace(.017, .005, 3 * (len(P) - 1) + 1), 5)
        with k.chat("la-xanh"):
            goc = canh + [[(x + .96, Y + .02, z0), (x + 1.08, Y + .09, z0 - .03)], [(x - .07, Y + .45, z0 - .05), (x - .12, H, z0 - .02)]]
            for P in goc:
                P = noi_suy(np.array(P), 6)
                n = 15
                for i in range(n):
                    q = P[min(len(P) - 1, int(len(P) * (.35 + .65 * i / (n - 1))))]
                    a = 2.4 * i
                    h = np.array([cos(a), .25 + .3 * r_.random(), sin(a)]) + (P[-1] - P[0]) * 1.5
                    k.la(("#4e7033", "#5f8238", "#6d8f42", "#456530")[r_.integers(4)], q, h, r_.uniform(.12, .18), .062, "#7f9c4d" if r_.random() < .4 else None, .45, dot=3)


def vooc_cha_va():
    """Voọc chà vá chân nâu Sơn Trà: đầu và mình 0,60 m, đuôi 0,65 m, ngồi trên cành cao 0,80 m, đuôi trắng buông."""
    Y = .80
    t = Rung("vooc-cha-va")
    k = t.k
    y = lambda P: [(a, b + Y, c) for a, b, c in P]
    TAY = y([(.078, .405, .035), (.158, .262, .0), (.132, .268, .170), (.130, .254, .212), (.128, .208, .234)])
    CH = y([(.065, .085, -.015), (.137, .222, .162), (.105, .035, .058), (.11, .012, .110), (.11, -.040, .125)])
    t.xuong_song([
        ("hong", (0, Y + .06, -.04), (0, Y + .02, -.05), "goc", .10), ("lung", (0, Y + .08, -.04), (0, Y + .24, -.025), "goc", .085), ("nguc", (0, Y + .25, -.02), (0, Y + .40, .01), "lung", (.08, .07)),
        ("co_1", (0, Y + .425, .02), (0, Y + .49, .035), "nguc", (.05, .045)), ("dau", (0, Y + .50, .035), (0, Y + .60, .06), "co_1", .06)])
    t.them_chan("truoc", TAY, "nguc", (.036, .028, .017, .015, .012))
    t.them_chan("sau", CH, "hong", (.06, .036, .022, .018, .014), truoc=False)
    DUOI = [(0, Y + .035, -.10), (0, Y - .03, -.155), (0, Y - .20, -.165), (0, Y - .40, -.15), (0, Y - .585, -.155)]
    n = t.chuoi_xuong("duoi", DUOI, "hong", .02, 5)
    t.co_dau((0, 0), 1.0, (Y + .545, .055))
    XAM, DEN, NAU, TR = "#8f8e88", "#221f1f", "#6e2f1e", "#dcd6ca"

    # ----- mình và chân -----
    than = loft([(Y + b, *q) for b, *q in [(-.005, -.045, .05, .05, .05), (.03, -.045, .088, .07, .085), (.10, -.045, .098, .068, .098), (.18, -.036, .095, .062, .095), (.27, -.02, .086, .058, .078), (.35, -.002, .082, .056, .062), (.41, .012, .070, .050, .052), (.455, .024, .050, .044, .044), (.50, .034, .042, .040, .040)]], 24)
    dui = loft([(*a, *r) for a, r in zip(y([(.05, .075, -.04), (.075, .10, .01), (.105, .160, .085), (.132, .212, .150), (.138, .220, .172)]), [(.05, .055, .055), (.056, .062, .060), (.048, .050, .050), (.034, .036, .036), (.022, .022, .022)])], 16)
    cang = loft([(*a, *r) for a, r in zip(y([(.138, .222, .160), (.132, .185, .150), (.122, .125, .118), (.110, .065, .076), (.105, .030, .056)]), [(.022, .02, .022), (.032, .031, .034), (.029, .028, .034), (.021, .021, .023), (.018, .020, .020)])], 14)
    ds = [than, *doi(dui), *doi(cang), *doi(bau((.072, Y + .40, .022), (.045, .042, .042))), *cap(ngon_tay(CH[2], CH[3], CH[4], .0085, .004, cai=np.array(CH[3]) + (-.035, -.022, .01)))]

    def to(V):
        ax, h, z = np.abs(V[:, 0]), V[:, 1] - Y, V[:, 2]
        g = cv.loang(V, .05, .10, .22)
        C = np.broadcast_to(ma_mau(XAM), V.shape) * g[:, None]
        C = pha(C, "#a9a79f", len_xuong(.09, .04, ax) * len_xuong(.0, .05, z) * len_xuong(.36, .30, h) * .6)
        C = pha(C, TR, len_xuong(.055, .035, ax) * len_xuong(-.085, -.10, z) * len_xuong(.12, .08, h))  # khoang trắng mông
        vai = np.sqrt(((ax - .085) / .042) ** 2 + ((h - .405) / .055) ** 2 + ((z - .02) / .07) ** 2)
        C = pha(C, DEN, len_xuong(1.15, .8, vai))
        co = len_xuong(.405, .425, h - .25 * (z - .03)) * len_xuong(-.005, .02, z)
        C = pha(C, "#7a3b22", co * len_xuong(.075, .06, ax))
        C = pha(C, TR, len_xuong(.440, .452, h - .25 * (z - .03)) * len_xuong(.01, .03, z))
        # chân: đùi đen, cẳng nâu đỏ, bàn đen
        qd, qc = _gan_truc(np.c_[ax, V[:, 1:]], CH[0], CH[1]), _gan_truc(np.c_[ax, V[:, 1:]], CH[1], CH[2])
        chan_ = len_xuong(1.35, 1.1, qd[0] / np.interp(qd[1], [0, 1], [.062, .036])) * len_xuong(.02, .10, qd[1])
        C = pha(C, DEN, chan_)
        C = pha(C, NAU, (qc[0] < .042) * (qc[0] < qd[0] + .004) * len_xuong(.0, .12, qc[1]) * (z > .02))
        C = pha(C, DEN, len_xuong(.052, .040, h) * (z > .035) * (ax > .05))
        return C
    t.da_van(ds, .0052, 5000, [(Y, -.05), (Y + .2, -.03), (Y + .5, .04)], to, muot=3, co=.5, buoc=.004)

    # ----- tay rời để không dính vào gối -----
    vai, kh, co, dt, ng = (np.array(q) for q in TAY)
    tay = [loft([(*(vai + (kh - vai) * q), *r) for q, r in ((-.12, (.030, .034, .034)), (.1, (.038, .040, .040)), (.5, (.030, .032, .032)), (.9, (.024, .026, .026)), (1.08, (.016, .018, .018)))], 14),
           loft([(*(kh + (co - kh) * q), *r) for q, r in ((-.08, (.018, .018, .018)), (.1, (.026, .026, .026)), (.35, (.027, .027, .027)), (.8, (.018, .018, .018)), (1.04, (.013, .013, .013)))], 14), *ngon_tay(co, dt, ng, .0078, .003, cai=dt + (-.030, -.014, -.004))]

    def to_tay(V):
        W = np.c_[np.abs(V[:, 0]), V[:, 1:]]
        a, b = _gan_truc(W, vai, kh), _gan_truc(W, kh, co)
        C = np.broadcast_to(ma_mau(XAM), V.shape) * cv.loang(V, .05, .10, .22)[:, None]
        C = pha(C, DEN, len_xuong(.42, .22, a[1]))
        duoi_ = (b[0] < a[0] + .002) * 1.0
        C = pha(C, TR, duoi_ * len_xuong(.02, .10, b[1]))
        return pha(C, DEN, len_xuong(co[2] - .012, co[2] + .002, V[:, 2]))
    old = t.trong_so
    t.trong_so = lambda V: old(V, ("truoc", "nguc"))
    t.da_van(cap(tay), .0042, 2300, [(Y + .4, .03), (Y + .26, .0), (Y + .26, .23)], to_tay, muot=3, co=.4, buoc=.004)

    # ----- đầu -----
    so = [bau((0, .018, -.012), (.050, .050, .056)), bau((0, -.012, .010), (.046, .046, .046)), bau((0, -.004, .030), (.036, .042, .030)), bau((0, -.036, .036), (.026, .022, .032)), bau((0, -.029, .050), (.0235, .014, .020)), *doi(bau((.013, .021, .046), (.018, .008, .013))),
          *doi(bau((.024, -.012, .038), (.013, .012, .014))), bau((0, .002, .054), (.0065, .017, .010)), bau((0, -.008, .062), (.0085, .006, .007)), loft([(-.075, -.018, .038, .036, .036), (-.045, -.010, .042, .040, .038), (-.01, 0, .035, .035, .035)], 14)]

    def w_dau(V):
        q = t.h_nguoc(V)
        co = len_xuong(-.028, -.062, q[:, 1]) * len_xuong(.040, .015, q[:, 2])
        h = len_xuong(-.0335, -.0375, q[:, 1]) * len_xuong(.010, .034, q[:, 2]) * (1 - co)
        return {"co_1": co, "ham": h, "dau": 1 - co - h}
    t.trong_so = w_dau
    t.them_xuong("ham", t.h((0, -.02, .0)), t.h((0, -.045, .06)), "dau")

    def to_dau(V):
        q = t.h_nguoc(V)
        ax, h, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]
        C = np.broadcast_to(ma_mau("#77756f"), V.shape) * cv.loang(V, .03, .10, .25)[:, None]
        mat_ = np.sqrt((ax / .0385) ** 2 + ((h + .008) / .037) ** 2)  # ô mặt
        t_ = (z > .012)
        C = pha(C, "#1c1919", t_ * len_xuong(1.42, 1.25, np.sqrt((ax / .040) ** 2 + ((h - .002) / .040) ** 2)) * (h > -.012))  # trán, thái dương đen
        C = pha(C, "#e2dccf", len_xuong(-.006, -.018, h) * len_xuong(.022, .034, ax + .4 * np.clip(-.03 - h, 0, 1)) + len_xuong(-.046, -.052, h))
        C = pha(C, "#cf9254", t_ * len_xuong(1.03, .93, mat_))
        C = pha(C, "#e3c4a0", t_ * len_xuong(1.1, .7, np.sqrt((ax / .024) ** 2 + ((h + .031) / .015) ** 2)) * (z > .045))  # quanh mồm
        C = pha(C, "#dcb083", t_ * len_xuong(1.1, .6, np.sqrt(((ax - .018) / .013) ** 2 + ((h - .006) / .008) ** 2)))
        C = pha(C, "#4a2a20", (z > .05) * len_xuong(.0016, .0006, np.abs(h + .0345 - ax * .10)) * len_xuong(.021, .018, ax))
        C = pha(C, "#4a2a20", (z > .05) * len_xuong(1.2, .7, np.sqrt(((ax - .0042) / .0026) ** 2 + ((h + .0105) / .0022) ** 2)))
        return C
    t.da_van(t.hk(*so), .0026, 2600, [(Y + .46, .03), (Y + .56, .03), (Y + .62, .05)], to_dau, muot=3, co=.35, buoc=.002,
             tao=t.ht([((.0185, .0065, .052), (.011, .0075, .012), -.0055), ((.0045, -.0105, .068), (.003, .0025, .004), -.0025), ((0, -.0345, .068), (.022, .0018, .012), -.0025)]))
    t.trong_so = old
    with t.dau():
        t.mat(.0182, .0065, .0500, .0068, huong=(.28, .02, 1), con="#5a3418", c="#0d0908", mi="#3a2318", dai=1.55, mi_day=.22)
        r_ = np.random.default_rng(3)
        with k.theo("dau"), k.chat("long", co=.4):
            for s in (1, -1):
                for lop in range(3):  # râu trắng xoã quanh má, dài nhất ở hai bên hàm
                    a = np.linspace(1.45, 3.0, 20) + r_.uniform(-.03, .03, 20)
                    P = np.stack([s * np.sin(a) * .037, np.cos(a) * .040 - .008, .030 - .010 * lop + 0 * a], 1)
                    H = np.stack([s * np.sin(a) * 1.0, np.cos(a) * .85 - .12, -.10 - .28 * lop + r_.uniform(-.12, .12, 20)], 1)
                    rau_xoa(k, P, H, (.040 + .034 * np.sin((a - 1.35) / 1.7 * pi) ** 1.0) * r_.uniform(.8, 1.1, 20), .0085, "#d8d1c3", "#eee9dd")
                a = np.linspace(.05, 1.45, 17)  # lông trán đen vuốt ra sau, ôm theo sọ
                P = np.stack([s * np.sin(a) * .041, np.cos(a) * .042 + .008, .024 + 0 * a], 1)
                rau_xoa(k, P, np.stack([s * np.sin(a) * .42, np.cos(a) * .42, -1 + 0 * a], 1), r_.uniform(.022, .030, 17), .0075, "#1c1919", "#3a3836", ru=0)
    with k.theo("nguc"), k.chat("long", co=.4):  # yếm trắng dưới cằm
        a = np.linspace(-1.15, 1.15, 15)
        P = np.stack([np.sin(a) * .040, 0 * a + Y + .462, .026 + np.cos(a) * .038], 1)
        rau_xoa(k, P, np.stack([np.sin(a) * .5, 0 * a - 1, np.cos(a) * .5], 1), np.full(15, .040), .013, "#d8d1c3", "#ebe5d8", ru=0)
    with k.theo(t.quanh("duoi", "hong")), k.chat("long", co=.5):
        P = noi_suy([(0, Y + .055, -.07), *DUOI], 5)
        u = np.linspace(0, 1, len(P))
        k.ong("#d6cfc2", P, np.interp(u, [0, .12, .3, .85, 1], [.040, .024, .016, .012, .006]), 9)
        cv.tum_long(k, (0, Y - .50, -.153), (0, -1, 0), .16, .012, 26, "#d6cfc2", "#eee8dc", toe=.10, ru=0)
    cay_ngoi(k, Y)
    with k.theo("la_cam"):  # nhúm lá cầm ở tay trái khi ăn
        with k.chat("la-xanh"):
            q = dt + (-.012, -.022, .012)
            for i in range(6):
                k.la(("#6d8f42", "#7f9c4d", "#5f8238")[i % 3], q, (cos(i * 1.05) * .6, .9, sin(i * 1.05) * .6), .062, .026, "#93ad5c", .3, dot=3)
    t.them_xuong("la_cam", dt + (-.012, -.022, .012), dt + (-.012, .02, .012), "truoc_ong_T")

    NGHI = (.136, Y + .272, .160)

    def nen(p, u, tho=1):
        p.gian("lung", 1 + .018 * tho * sin(2 * tau * u), 1)
        p.gian("la_cam", .01, .01)
        for i in range(n):  # đuôi đung đưa
            p.xoay(f"duoi_{i + 1}", .02 * sin(tau * u - .5 * i), (.03 + .02 * i) * sin(tau * u - .7 * i), 0)

    def tay_nghi(p, ben):
        tay_toi(t, p, ben, NGHI, (.6, -.5, -.6))

    def dung(p, u):
        h = sin(tau * u)
        p.xoay("nguc", .02 * h, 0, .03 * h)
        p.xoay("co_1", .03 * h, 0, .08 * h)
        p.xoay("dau", .04 * sin(tau * u - .8), .05 * h, .16 * h)
        nen(p, u)
        tay_nghi(p, "T"), tay_nghi(p, "P")
        chop_mat(p, u, (.22, .6, .66))

    def nhin(p, u):
        q, g, ngh = khoa(u, (0, (0, 0, 0)), (.10, (.85, .05, .05)), (.30, (.95, -.12, .10)), (.42, (-.55, .10, -.12)), (.50, (-.95, .02, -.05)), (.70, (-.9, -.25, .10)), (.82, (0, .22, .16)), (.92, (0, .22, .16)), (1, (0, 0, 0)))
        p.xoay("lung", 0, 0, .12 * q)
        p.xoay("nguc", .10 * g, 0, .18 * q)
        p.xoay("co_1", .3 * g, 0, .30 * q)
        p.xoay("dau", .7 * g, ngh, .42 * q)
        nen(p, u)
        tay_nghi(p, "T"), tay_nghi(p, "P")
        chop_mat(p, u, (.08, .36, .76))

    MOM = (.040, Y + .478, .165)

    def an(p, u):
        d = khoa(u, (0, NGHI), (.16, (.27, Y + .40, .17)), (.24, (.285, Y + .41, .175)), (.42, MOM), (.86, MOM), (1, NGHI))
        nhai = max(0, sin(tau * 10 * u)) * (muot(.42, .46, u) - muot(.88, .93, u))
        g = khoa(u, (0, 0), (.18, 1), (.26, 1), (.42, 0), (1, 0))
        o = khoa(u, (0, (0, 0, 0)), (.16, (-.7, .2, -.2)), (.24, (-.7, .2, -.2)), (.42, (-1.15, 0, .55)), (.86, (-1.15, 0, .55)), (1, (0, 0, 0)))
        v = khoa(u, (0, 0), (.42, 0), (.5, .02), (.56, -.0), (.64, .02), (.70, 0), (.78, .02), (.86, 0), (1, 0))
        p.xoay("nguc", .05, 0, .12 * g)
        p.xoay("co_1", .05, 0, .15 * g)
        p.xoay("dau", .06 * (1 - g) + .04 * nhai, 0, .35 * g + .04 * sin(tau * 2 * u))
        nen(p, u)
        co_ = muot(.21, .24, u) - muot(.83, .86, u)
        p.gian("la_cam", max(.01, co_ * (1 - .45 * muot(.45, .82, u))), max(.01, co_ * (1 - .45 * muot(.45, .82, u))))
        tay_toi(t, p, "T", d + (0, -v, v), (.8, -.6, -.3), o, o + (.5 * co_, 0, 0))
        tay_nghi(p, "P")
        p.xoay("ham", .22 * nhai, 0, .05 * nhai)
        chop_mat(p, u, (.12, .55, .9))

    def gai(p, u):
        c = muot(.04, .18, u) - muot(.82, .97, u)
        s = sin(tau * 14 * u) * c
        d = khoa(u, (0, NGHI), (.18, (.150, Y + .175, .055)), (.82, (.150, Y + .175, .055)), (1, NGHI))
        o = khoa(u, (0, (0, 0, 0)), (.18, (.5, .2, 1.5)), (.82, (.5, .2, 1.5)), (1, (0, 0, 0)))
        p.xoay("lung", .02 * c, .10 * c, 0)
        p.xoay("nguc", .06 * c, .08 * c, -.10 * c)
        p.xoay("co_1", .18 * c, 0, -.18 * c)
        p.xoay("dau", .28 * c + .01 * s, .16 * c, -.34 * c)
        nen(p, u)
        tay_nghi(p, "T")
        tay_toi(t, p, "P", d + (0, .022 * s, .006 * s), (1, -.1, -.5), o, o + (.0, 0, .5 * c + .2 * s))
        chop_mat(p, u, (.35, .42, .7))

    t.dien("Dung tho", dung, 96, 2)
    t.dien("Nhin quanh", nhin, 144, 2)
    t.dien("An la", an, 144, 2)
    t.dien("Gai", gai, 84, 1)
    t.xong(xa=4200)


def _gan_truc(V, a, b):
    """(khoảng cách tới đoạn a-b, vị trí 0..1 dọc đoạn) của từng điểm."""
    a, b = np.array(a, float), np.array(b, float)
    q = np.clip((V - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1)
    return np.linalg.norm(V - a - q[:, None] * (b - a), axis=1), q


def _han_dinh(W, G, M):
    """Gộp đỉnh trùng chỗ và trùng màu, trả về (V, F, màu)."""
    _, d, v = np.unique(np.c_[W, M].round(5), axis=0, return_index=True, return_inverse=True)
    v = v.ravel()
    return W[d], [[int(v[i]) for i in f] for f in G], M[d]


BANG = {"vooc-cha-va": vooc_cha_va, "ho-dong-duong": ho_dong_duong}
if __name__ == "__main__":
    chay(BANG)
