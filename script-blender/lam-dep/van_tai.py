"""Xe buýt, xe tải nhẹ, và mào taxi. Kiểu dáng tự nghĩ. Mũi xe nhìn về -y."""
import bpy
import numpy as np
from khoi_mem import Gom, cat, chuan, cong, da_giac, doi_xung, ep, giam, giao, hop, hop_bo, huong, luoi, me_vien, ong, tien, tru
from o_to import banh

KHE = .008


class Vo:
    """Vỏ xe từ một hàm khối, tách dần từng tấm (kính, cửa, cản) như thợ gò."""

    def __init__(self, g, f, lo, hi, o):
        self.g, self.f = g, f
        P, T = luoi(f, lo, hi, o)
        P, T = cat(P, T, -P[:, 0])
        P[np.abs(P[:, 0]) < 1e-6, 0] = 0
        self.P, self.T = ep(f, P, 2, True), T

    def tam(self, vl, P, T, con, mep=.014, bo=.002):
        if len(T):
            P, T = giam(*doi_xung(P, T), con)
            P = ep(self.f, P, 2)
            N = chuan(huong(self.f, P))
            self.g.them(vl, *(me_vien(P, T, N, mep, bo) if mep else (P, T, N)))

    def tach(self, vl, ham, con, mep=.014, khe=KHE):
        """Vùng ham < 0 thành tấm riêng. vl None: bỏ đi, để hở."""
        s = ham(*self.P.T)
        q = cat(self.P, self.T, s + khe / 2)
        self.P, self.T = cat(self.P, self.T, khe / 2 - s)
        if vl:
            self.tam(vl, *q, con, mep)
        return q

    def cham(self, A, huong_, day=0.0, xa=1.2):
        """Từ các điểm A đi theo hướng huong_ tới khi chạm vỏ."""
        A, h = np.asarray(A, float), np.asarray(huong_, float)
        t = np.linspace(0, xa, int(xa / .006))
        F = np.stack([self.f(A + h * q) for q in t])
        i = np.argmax(F < 0, 0)
        lo, hi = t[np.maximum(i - 1, 0)], t[i]
        for _ in range(14):
            m = (lo + hi) / 2
            am = self.f(A + h * m[:, None]) < 0
            lo, hi = np.where(am, lo, m), np.where(am, m, hi)
        trung = F.min(0) < 0
        if trung.any():
            hi = np.where(trung, hi, np.median(hi[trung]))
        P = A + h * hi[:, None]
        return P + chuan(huong(self.f, P)) * day

    def tem(self, vl, tam, rong, cao, phia, day=.003, n=12):
        """Dán ảnh lên vỏ. phia: "truoc", "sau", "trai" (+x), "phai" (-x). tam: hai toạ độ còn lại."""
        u, w = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, 5), indexing="ij")
        q = np.c_[u.ravel(), w.ravel()]
        a, z = (q[:, 0] - .5) * rong, tam[1] + (q[:, 1] - .5) * cao
        k = np.ones(len(q))
        A, h = {"truoc": (np.c_[tam[0] + a, -9 * k, z], (0, 1, 0)), "sau": (np.c_[tam[0] - a, 9 * k, z], (0, -1, 0)),
                "trai": (np.c_[3 * k, tam[0] + a, z], (-1, 0, 0)), "phai": (np.c_[-3 * k, tam[0] - a, z], (1, 0, 0))}[phia]
        P = self.cham(A, h, day, 9)
        T = np.array([t for i in range(n) for j in range(4) for b in [i * 5 + j] for t in ([b, b + 5, b + 6], [b, b + 6, b + 1])])
        self.g.them(vl, P, T, chuan(huong(self.f, P)), q)


def tam_phang(g, vl, tam, rong, cao, phia, uv=True):
    """Tấm ảnh phẳng."""
    x, y, z = tam
    a, b = rong / 2, cao / 2
    n, u = {"truoc": ((0, -1, 0), (1, 0, 0)), "sau": ((0, 1, 0), (-1, 0, 0)), "trai": ((1, 0, 0), (0, 1, 0)), "phai": ((-1, 0, 0), (0, -1, 0))}[phia]
    c, u = np.array([x, y, z], float), np.array(u, float)
    g.them(vl, [c - a * u - [0, 0, b], c + a * u - [0, 0, b], c + a * u + [0, 0, b], c - a * u + [0, 0, b]], [[0, 1, 2], [0, 2, 3]], [n] * 4, [(0, 0), (1, 0), (1, 1), (0, 1)])


def lap(ten, g, bx, vat_lieu):
    """Thân và các bánh rời. bx: [(x, y, bán kính, bề rộng so với bánh ô tô, số bánh kép)]."""
    than = g.ra(ten, vat_lieu)
    vat, mau = [than], {}
    for i, (x, y, R, rong, kieu) in enumerate(bx):
        for s in (1, -1):
            if (R, rong, kieu) not in mau:
                b = banh(R, rong, kieu=kieu)
                mau[R, rong, kieu] = o = b.ra("banh", vat_lieu)
            else:
                o = mau[R, rong, kieu].copy()
                bpy.context.scene.collection.objects.link(o)
            o.name = f"banh-{i + 1}-{'trai' if s > 0 else 'phai'}"
            o.location, o.rotation_euler, o.parent = (x * s, y, R), (0, 0, 0 if s > 0 else np.pi), than
            vat.append(o)
    return vat


def ghe_khach(g, x, y, z, rong=.44, vl="son-chinh"):
    g.them(vl, *hop_bo(x, y, z + .38, rong, .44, .10, .03))
    g.them(vl, *hop_bo(x, y + .22, z + .42, rong, .09, .66, .04))
    g.them("trang", *hop_bo(x, y + .215, z + .98, rong * .8, .10, .14, .03))
    g.them("sat", *hop_bo(x, y + .02, z, .06, .30, .38, .01))


def guong(g, a, b, c, w=.10, h=.17):
    """Gương tay dài: chân a, khuỷu b, gương treo ở c."""
    g.hai_ben("nhua", *ong([a, b, c], .014, 7))
    g.hai_ben("nhua", *hop_bo(c[0], c[1], c[2] - h * 1.5, w * 1.6, .07, h * 1.7, .03))
    g.hai_ben("guong", np.array([(-.07, 0, -.12), (.07, 0, -.12), (.07, 0, .12), (-.07, 0, .12)]) + [c[0], c[1] + .037, c[2] - h * .65], [[2, 1, 0], [3, 2, 0]], np.tile([0., 1, 0], (4, 1)))


def den_tron(g, v, x, z, r=.085, vl="den-trang", phia=-1):
    c = v.cham([(x, 9 * phia, z)], (0, -phia, 0), 0, 9)[0]
    m = [1, -phia, 1]
    P, T, N = tien([(r * 1.18, .03), (r * 1.18, -.012), (r * 1.0, -.016), (r * .96, .004)][::-1], 20, "y")
    g.hai_ben("chrome", P * m + c, T[:, ::-int(phia) * -1] if phia > 0 else T, N * m)
    P, T, N = tien([(0, -.010), (r * .6, -.008), (r * .97, .004)], 20, "y")
    g.hai_ben(vl, P * m + c, T[:, ::-1] if phia > 0 else T, N * m)


# ----- xe buýt -----
def xe_buyt(vat_lieu):
    """Xe buýt đầu tròn, kính lớn liền dải, cửa gập bên phải, giá đồ và cục lạnh trên nóc."""
    g, B = Gom(), ((-2.85, .46), (2.55, .46))
    mui = cong([(.2, -4.36), (.5, -4.46), (.9, -4.48), (1.4, -4.44), (2.0, -4.32), (2.6, -4.14), (3.1, -3.95)], .12)
    duoi = cong([(.2, 4.30), (.5, 4.42), (1.0, 4.46), (2.0, 4.42), (2.8, 4.32), (3.1, 4.22)], .12)
    hong = cong([(.2, 1.135), (.45, 1.17), (.9, 1.19), (1.45, 1.185), (2.2, 1.155), (2.8, 1.09), (3.1, 1.03)], .06)

    def f(P):
        x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
        d = giao(giao(x - hong(z), (z - (3.02 - .07 * x * x)), .30), giao((mui(z) + .16 * x * x + .06 * x ** 6 - y) * .97, (y - (duoi(z) - .10 * x * x)) * .97, .03), .30)
        d = giao(d, .30 - z, .06)
        for y0, r in B:
            d = tru(d, giao(np.hypot(y - y0, z - .46) - .56, .78 - x, .02), .015)
        return d
    v = Vo(g, f, (-.04, -4.7, .2), (1.35, 4.7, 3.2), .026)
    W = lambda dk, s: np.where(dk, s, 1.0)
    v.tach("kinh", lambda x, y, z: W(y < -3, da_giac(x, z, [(-.9, 1.30), (.96, 1.30), (1.0, 1.42), (.93, 2.44), (.84, 2.54), (-.9, 2.54)], .05)), 700, .012)
    v.tach("den-bong", lambda x, y, z: W(y < -3, da_giac(x, z, [(-.9, 2.565), (.80, 2.565), (.72, 2.84), (-.9, 2.84)], .05)), 400, .012)
    v.tach("kinh", lambda x, y, z: W(y > 3.5, da_giac(x, z, [(-.8, 1.65), (.86, 1.65), (.80, 2.52), (-.8, 2.52)], .07)), 400, .012)
    dai = [(-3.55, 1.40), (3.95, 1.40), (3.88, 2.42), (-3.50, 2.42)]
    cs = [-3.55, -2.30, -1.05, .20, 1.45, 2.70, 3.95]
    for a, b in zip(cs, cs[1:]):
        v.tach("kinh", lambda x, y, z: W((x > .7) & (z > 1.2), np.maximum(da_giac(y, z, dai, .06) + .025, np.maximum(a + .03 - y, y - b + .03))), 200, .012, .004)
    v.tach("den-bong", lambda x, y, z: W((x > .7) & (z > 1.2), da_giac(y, z, dai, .06)), 2400, .008, .003)
    v.tach("den-bong", lambda x, y, z: W(y < -3, da_giac(x, z, [(-.5, .62), (.55, .62), (.60, .74), (-.5, .74)], .03)), 200, .02)
    v.tach("son-chinh", lambda x, y, z: W(np.abs(y) < 9, np.maximum(z - .62 - .10 * np.clip((y + 1) / 5, 0, 1), -9.)), 3000)
    v.tach("son-chinh", lambda x, y, z: np.abs(z - (1.20 + .10 * np.sin(y * .45 + .6))) - .045, 3000, .006, .004)
    # nắp khoang hành lý
    for a, b in ((-2.15, -1.0), (-.95, .25), (.30, 1.50)):
        v.tach("son-nen", lambda x, y, z: W(x > .9, da_giac(y, z, [(a, .76), (b, .76), (b, 1.07), (a, 1.07)], .03)), 160, .008, .006)
    P, T, r = v.P, v.T, np.min([np.hypot(v.P[:, 1] - y0, v.P[:, 2] - .46) for y0, _ in B], 0)
    v.tam("nhua", *cat(P, T, r - .5615), 600, 0)
    v.tam("son-nen", *cat(P, T, .5615 - r), 6500)
    # cửa lên xuống bên phải: khung, hai cánh kính gập
    P = v.cham([(-3, y, z) for y in (-3.98, -3.60) for z in (.52, 2.35)], (1, 0, 0), .012, 3)
    g.them("nhua", *ong(P[[0, 1, 3, 2]], .022, 6, kin=True, len_=(1, 0, 0)))
    m = v.cham([(-3, -3.79, .52), (-3, -3.79, 2.35)], (1, 0, 0), .014, 3)
    g.them("nhua", *ong(m, .016, 6))
    q = v.cham([(-3, -3.86, 1.1), (-3, -3.86, 1.6)], (1, 0, 0), .05, 3)
    g.them("chrome", *ong(q, .012, 6))
    # sàn, ghế, tay lái
    g.them("nhua", *hop_bo(0, .1, .62, 2.1, 8.2, .06, .01))
    for i in range(8):
        for x in (-.80, -.36, .36, .80):
            if not (i == 0 and x < 0):
                ghe_khach(g, x, -2.55 + i * .82, .68, .40)
    ghe_khach(g, .55, -3.35, .80, .50, "ghe")
    g.them("nhua", *hop_bo(0, -3.98, .68, 1.7, .42, .52, .08))
    a = np.arange(20) * np.pi / 10
    g.them("nhua", *ong(np.c_[.55 + .22 * np.cos(a), -3.75 + .19 * np.sin(a), 1.36 + .11 * np.sin(a)], .015, 7, kin=True, len_=(0, .5, -1)))
    for s in (-1, 1):
        g.them("chrome", *ong([(s * .30, -2.6, 2.42), (s * .30, 3.6, 2.42)], .014, 6))
        g.them("trang", *hop_bo(s * .72, .5, 2.52, .52, 6.4, .05, .02))
        g.them("den-trang", *hop_bo(s * .16, .4, 2.80, .10, 6.0, .02, .006))
    # đèn
    for x, z in ((.80, .82), (.56, .80)):
        den_tron(g, v, x, z, .095)
    for z, vl in ((1.18, "den-do"), (1.02, "den-vang"), (.86, "den-trang")):
        den_tron(g, v, .88, z, .060, vl, 1)
    for x in (-.7, 0, .7):
        c = v.cham([(x, -3.85, 5)], (0, 0, -1), 0, 4)[0]
        g.them("den-vang", *hop_bo(*(c - [0, 0, .01]), .13, .07, .05, .02))
    # cản, biển số, gạt mưa, gương
    X = np.linspace(-1.02, 1.02, 19)
    for y, h in ((-9, 1), (9, -1)):
        K = v.cham(np.c_[X, np.full(19, y), np.full(19, .43)], (0, h, 0), .035, 9)
        g.them("nhua", *ong(K, .085, 10, det=(.55, 1.05)))
    for y, h, z, phia in ((-9, 1, .57, "truoc"), (9, -1, .70, "sau")):
        c = v.cham([(0, y, z)], (0, h, 0), .012, 9)[0]
        tam_phang(g, "bien-so", c - [0, h * .012, 0], .50, .12, phia)
    for x0, x1 in ((-.85, -.12), (.12, .85)):
        Z = np.linspace(1.33, 1.42, 8)
        K = v.cham(np.c_[np.linspace(x0, x1, 8), np.full(8, -9), Z], (0, 1, 0), .02, 9)
        g.them("nhua", *ong(K, .012, 5))
        g.them("nhua", *ong([v.cham([((x0 + x1) / 2 - .1, -9, 1.26)], (0, 1, 0), .01, 9)[0], K[4] - [0, .012, 0]], .012, 5))
    guong(g, (1.02, -4.0, 2.30), (1.26, -4.30, 2.38), (1.30, -4.42, 2.22))
    # nóc: cục lạnh, giá đồ, cửa thoát hiểm
    g.mem("trang", lambda P: giao(hop(P, (0, 1.5, 3.06), (.72, 1.15, .14), .10), np.abs(P[:, 0]) - 1, .02) + .004 * np.sin(P[:, 1] * 40) * (P[:, 2] > 3.1), (-.8, .3, 2.9), (.8, 2.7, 3.25), .03, 700)
    g.them("trang", *hop_bo(0, -1.3, 2.98, .85, .85, .09, .04))
    # tem hãng: biển trước, hai hông, sau
    v.tem("ten-hang", (0, 2.70), 1.02, .255, "truoc", .004)
    v.tem("huy-hieu", (0, 1.02), .30, .30, "truoc", .004)
    for p in ("trai", "phai"):
        v.tem("ten-hang", (-.35, .915), 1.10, .275, p, .012)
        v.tem("huy-hieu", (3.45, .98), .46, .46, p, .006)
    v.tem("huy-hieu", (0, 1.28), .42, .42, "sau", .005)
    return lap("xe-buyt", g, [(1.02, -2.85, .46, 1.35, "thep"), (1.02, 2.55, .46, 1.35, "thep")], vat_lieu)


# ----- xe tải nhẹ -----
def xe_tai(vat_lieu):
    """Xe tải nhỏ đầu tròn, thùng gỗ bửng sắt chở đồ có phủ bạt."""
    g, truoc, sau = Gom(), -2.42, 2.35
    mui = cong([(.3, -2.98), (.55, -3.08), (.9, -3.11), (1.2, -3.06), (1.5, -2.92), (1.9, -2.68), (2.3, -2.40)], .06)
    hong = cong([(.3, .90), (.55, .945), (.95, .965), (1.25, .955), (1.7, .90), (2.1, .82), (2.3, .76)], .05)

    def f(P):
        x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
        d = giao(giao(x - hong(z), z - (2.18 - .08 * x * x - .03 * (y + 2) ** 2), .20), giao((mui(z) + .16 * x * x + .10 * x ** 6 - y) * .95, y + 1.34, .04), .22)
        d = giao(d, .40 - z, .06)
        return tru(d, giao(np.hypot(y - truoc, z - .36) - .43, .55 - x, .02), .015)
    v = Vo(g, f, (-.03, -3.3, .3), (1.1, -1.2, 2.3), .013)
    W = lambda dk, s: np.where(dk, s, 1.0)
    v.tach("kinh", lambda x, y, z: W(y < -2.2, da_giac(x, z, [(-.7, 1.28), (.74, 1.28), (.78, 1.36), (.70, 1.93), (.62, 2.0), (-.7, 2.0)], .05)), 600, .008)
    v.tach("kinh", lambda x, y, z: W((x > .5) & (z > 1.1), da_giac(y, z, [(-2.50, 1.30), (-1.62, 1.30), (-1.62, 1.92), (-2.20, 1.92)], .04)), 260, .008)
    v.tach("kinh", lambda x, y, z: W(y > -1.4, da_giac(x, z, [(-.5, 1.42), (.56, 1.42), (.52, 1.88), (-.5, 1.88)], .05)), 160, .008)
    v.tach("den-bong", lambda x, y, z: W(y < -2.7, da_giac(x, z, [(-.4, .80), (.36, .80), (.42, .88), (.40, 1.0), (-.4, 1.0)], .04)), 260, .02)
    v.tach("son-chinh", lambda x, y, z: W(y < -1, z - .62), 1200)
    v.tach("son-nen", lambda x, y, z: W((x > .5), da_giac(y, z, [(-1.96, .66), (-1.50, .66), (-1.50, 1.98), (-2.28, 1.98), (-2.66, 1.24), (-2.66, .95), (-2.10, .95)], .05)), 900, .014, .006)
    P, T, r = v.P, v.T, np.hypot(v.P[:, 1] - truoc, v.P[:, 2] - .36)
    v.tam("nhua", *cat(P, T, r - .4315), 400, 0)
    v.tam("son-nen", *cat(P, T, .4315 - r), 4200)
    for z in (.85, .90, .95):
        X = np.linspace(-.36, .36, 9)
        g.them("chrome", *ong(v.cham(np.c_[X, np.full(9, -9), np.full(9, z)], (0, 1, 0), -.006, 9), .009, 6))
    den_tron(g, v, .66, .92, .105)
    den_tron(g, v, .80, .74, .045, "den-vang")
    X = np.linspace(-.90, .90, 17)
    g.them("chrome", *ong(v.cham(np.c_[X, np.full(17, -9), np.full(17, .50)], (0, 1, 0), .04, 9), .070, 10, det=(.55, 1)))
    tam_phang(g, "bien-so", v.cham([(0, -9, .66)], (0, 1, 0), .02, 9)[0], .46, .11, "truoc")
    guong(g, (.90, -2.52, 1.36), (1.08, -2.62, 1.74), (1.10, -2.64, 1.70), .085, .14)
    Y = np.linspace(-1.72, -1.56, 5)
    g.hai_ben("chrome", *ong(v.cham(np.c_[np.full(5, 3), Y, np.full(5, 1.14)], (-1, 0, 0), .02, 3), .012, 7))
    for x0, x1 in ((-.55, -.05), (.12, .62)):
        g.them("nhua", *ong(v.cham(np.c_[np.linspace(x0, x1, 7), np.full(7, -9), np.linspace(1.31, 1.37, 7)], (0, 1, 0), .012, 9), .009, 5))
    # trong cabin
    g.them("trong", *hop_bo(0, -2.55, .95, 1.55, .42, .30, .08))
    g.them("ghe", *hop_bo(0, -1.80, .82, 1.45, .50, .16, .05)), g.them("ghe", *hop_bo(0, -1.52, .92, 1.45, .13, .62, .05))
    g.them("trong", *hop_bo(0, -1.95, .55, 1.6, 1.1, .14, .02))
    a = np.arange(20) * np.pi / 10
    g.them("trong", *ong(np.c_[-.40 + .19 * np.cos(a), -2.24 + .13 * np.sin(a), 1.27 + .13 * np.sin(a)], .014, 7, kin=True, len_=(0, 1, -1)))
    # khung gầm
    for s in (-1, 1):
        g.them("sat", *hop_bo(s * .42, .9, .52, .10, 5.0, .16, .01))
    for y in (-1.0, .2, 1.4, 3.1):
        g.them("sat", *hop_bo(0, y, .54, .9, .10, .10, .01))
    g.hai_ben("sat", *hop_bo(.72, .15, .44, .40, .95, .34, .05))
    g.them("sat", *ong([(-.8, sau, .40), (.8, sau, .40)], .055, 10))
    g.hai_ben("nhua", *hop_bo(.80, 2.95, .20, .34, .02, .42, .005)), g.hai_ben("nhua", *hop_bo(.80, 3.05, .72, .4, .8, .02, .005))
    # thùng: sàn gỗ, bửng, cọc
    y0, y1, z0 = -1.18, 3.82, .74
    g.them("sat", *hop_bo(0, (y0 + y1) / 2, z0 - .06, 2.0, y1 - y0, .07, .01))
    for i in range(11):
        g.them("go", *hop_bo(-.92 + i * .184, (y0 + y1) / 2, z0, .172, y1 - y0 - .06, .035, .006))
    for s in (-1, 1):
        for i, (a, b) in enumerate(((y0 + .03, .48), (.52, 2.15), (2.19, y1 - .03))):
            g.them("son-nen", *hop_bo(s * 1.0, (a + b) / 2, z0 + .02, .05, b - a, .58, .012))
            for z in (.14, .29, .44):
                g.them("son-nen", *hop_bo(s * 1.027, (a + b) / 2, z0 + z, .03, b - a - .10, .06, .012))
            for y in (a + .16, b - .16):
                g.them("sat", *hop_bo(s * 1.03, y, z0 - .03, .04, .06, .12, .01))
        for y in (y0 + .02, .50, 2.17, y1 - .02):
            g.them("son-chinh", *hop_bo(s * 1.0, y, z0, .075, .07, .66, .01))
    g.them("son-nen", *hop_bo(0, y1, z0 + .02, 1.94, .05, .58, .012))
    for z in (.14, .29, .44):
        g.them("son-nen", *hop_bo(0, y1 + .027, z0 + z, 1.84, .03, .06, .012))
    g.them("son-nen", *hop_bo(0, y0, z0 + .02, 1.94, .05, .72, .012))
    for x in (-.94, -.32, .32, .94):  # khung chắn sau cabin
        g.them("sat", *ong([(x, y0, z0 + .7), (x, y0, z0 + 1.42)], .022, 8))
    for z in (1.0, 1.42):
        g.them("sat", *ong([(-.94, y0, z0 + z), (.94, y0, z0 + z)], .022, 8))
    # hàng trên thùng: thùng giấy, bao, bạt phủ có dây chằng
    r = np.random.default_rng(3)
    for x, y, z, w, d, h in ((-.52, -.70, 0, .80, .70, .62), (.38, -.72, 0, .86, .66, .50), (-.50, .10, 0, .74, .74, .54), (.36, .02, 0, .80, .72, .70), (-.40, -.66, .63, .66, .58, .42), (.42, -.70, .51, .58, .50, .40)):
        g.them("bia", *hop_bo(x, y, z0 + .04 + z, w, d, h, .014))
        g.them("trang", *hop_bo(x, y, z0 + .039 + z, .06, d + .004, h + .004, .004))
    bat = lambda P: giao(hop(P, (0, 2.18, 1.12), (.90, 1.52, .62), .16) + .030 * np.sin(P[:, 0] * 7 + P[:, 1] * 3) * (P[:, 2] - .7) + .018 * np.sin(P[:, 1] * 11 + P[:, 0] * 2), .76 - P[:, 2], .02)
    g.mem("vai-chinh", bat, (-1.0, .55, .7), (1.0, 3.82, 1.9), .04, 2200)
    for y in (1.0, 1.8, 2.6, 3.3):
        X = np.linspace(-.87, .87, 21)
        t = np.linspace(1.95, .7, 200)
        Z = [t[np.argmax(bat(np.c_[np.full(200, x), np.full(200, y), t]) < .004)] for x in X]
        g.them("trang", *ong(np.c_[X, np.full(21, y + .02), np.array(Z) + .008], .010, 5))
    # đèn sau, biển sau, tem
    for s in (-1, 1):
        for k, vl in ((0, "den-do"), (.15, "den-vang")):
            g.them(vl, *hop_bo(s * (.86 - k), y1 - .02, .55, .13, .05, .09, .015))
    g.them("sat", *hop_bo(0, y1 - .05, .50, 1.9, .06, .10, .01))
    tam_phang(g, "bien-so", (0, y1 + .005, .60), .46, .11, "sau")
    for p, s in (("trai", 1), ("phai", -1)):
        g.them("trang", *hop_bo(s * 1.045, 1.335, z0 + .06, .012, 1.50, .50, .004))
        tam_phang(g, "tem-ngang", (s * 1.0525, 1.335, z0 + .31), 1.48, .37, p)
        v.tem("huy-hieu", (-2.0, .96), .34, .34, p, .004)
    g.them("trang", *hop_bo(0, y1 + .046, z0 + .06, 1.40, .012, .48, .004))
    tam_phang(g, "tem-ngang", (0, y1 + .0535, z0 + .30), 1.36, .34, "sau")
    v.tem("huy-hieu", (0, 1.12), .20, .20, "truoc", .004)
    return lap("xe-tai", g, [(.84, truoc, .36, 1.1, "thep"), (.80, sau, .36, 1.9, "thep")], vat_lieu)


def mao_taxi(vat_lieu):
    """Hộp đèn trên nóc và dải ca-rô, đặt lên xe-con."""
    g = Gom()
    f = lambda P: giao(hop(P, (0, 0, .085), (.31, .085, .080), .03), (np.abs(P[:, 1]) - (.095 - .45 * (P[:, 2] - .04))) * .9, .01)
    g.mem("den-vang", f, (-.34, -.12, 0), (.34, .12, .2), .010, 360)
    g.them("nhua", *hop_bo(0, 0, -.012, .66, .17, .025, .008))
    for y, p in ((-.0705, "truoc"), (.0705, "sau")):
        P0 = len(g.P)
        tam_phang(g, "ten-hang", (0, y, .092), .56, .14, p)
        P = g.P[P0]
        P[:, 1] += np.sign(y) * -.45 * (P[:, 2] - .092)
    o = g.ra("mao-taxi", vat_lieu)
    return [o]
