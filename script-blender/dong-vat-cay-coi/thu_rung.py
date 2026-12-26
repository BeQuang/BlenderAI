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


def _han_dinh(W, G, M):
    """Gộp đỉnh trùng chỗ và trùng màu, trả về (V, F, màu)."""
    _, d, v = np.unique(np.c_[W, M].round(5), axis=0, return_index=True, return_inverse=True)
    v = v.ravel()
    return W[d], [[int(v[i]) for i in f] for f in G], M[d]


BANG = {"ho-dong-duong": ho_dong_duong}
if __name__ == "__main__":
    chay(BANG)
