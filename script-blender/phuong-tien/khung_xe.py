"""Khung dùng lại cho xe lớn: thân van, đầu xe tải cao, khung gầm, buồng lái. Các script khác gọi vào đây rồi thêm phần riêng."""
import numpy as np
import van_tai as vt
from khoi_mem import *
from nen import bpy, tam_day, them_xoay
from van_tai import Vo

MAU_XE = {}  # script này không tự dựng mẫu nào
W = lambda dk, s: np.where(dk, s, 1.0)


def vien_dg(dg, k=5):
    dg = np.asarray(dg, float)
    return np.array([p for a, b in zip(dg, np.roll(dg, -1, 0)) for p in np.linspace(a, b, k)[:-1]])


def cat_banh(v, B, son, con, ho=.0015):
    """Phần vỏ còn lại: lòng vòm bánh thành nhựa đen, ngoài là sơn. B: [(y, z, bán kính hốc)]."""
    P, T = v.P, v.T
    r = np.min([np.hypot(P[:, 1] - y, P[:, 2] - z) - R for y, z, R in B], 0)
    v.tam("nhua", *cat(P, T, r - ho), 500, 0)
    v.tam(son, *cat(P, T, ho - r), con)


def vong_ong(g, vl, P, r=.012, n=6, len_=(0, 1, 0), **k):
    g.them(vl, *ong(P, r, n, kin=True, len_=len_, **k))


def ghe_lai(g, x, y, z, vl="ghe-xam", rong=.48):
    g.them(vl, *hop_bo(x, y, z, rong, .48, .15, .05))
    them_xoay(g, vl, hop_bo(x, y + .25, z + .10, rong, .13, .62, .05), -10, "x", (x, y + .25, z + .1))
    them_xoay(g, vl, hop_bo(x, y + .25, z + .74, rong * .55, .10, .17, .04), -10, "x", (x, y + .25, z + .1))
    g.them("nhua", *hop_bo(x, y, z - .22, rong * .7, .36, .22, .02))


def tay_lai(g, x, y, z, r=.20, do=35):
    a = np.arange(24) * np.pi / 12
    c, s = np.cos(np.radians(do)), np.sin(np.radians(do))
    g.them("trong", *ong(np.c_[x + r * np.cos(a), y + r * np.sin(a) * c, z + r * np.sin(a) * s], .015, 7, kin=True, len_=(0, -s, c)))
    for q in (0, 2.4, 3.9):
        g.them("trong", *ong([(x, y, z), (x + r * np.cos(q), y + r * np.sin(q) * c, z + r * np.sin(q) * s)], .013, 6))
    g.them("trong", *ong([(x, y, z), (x, y - .16 * 1.0, z - .30)], .03, 8))


def guong_dai(g, a, b, c, w=.10, h=.17):
    """Gương tay dài: chân a, khuỷu b, gương treo ở c; mặt kính vừa khít vỏ gương."""
    g.hai_ben("nhua", *ong([a, b, c], .014 * min(1, w / .08), 7))
    g.hai_ben("nhua", *hop_bo(c[0], c[1], c[2] - h * 1.5, w * 1.6, .07 * min(1, w / .08), h * 1.7, min(.03, w * .3)))
    u, z, y = w * .68, h * .72, .035 * min(1, w / .08) + .002
    g.hai_ben("guong", np.array([(-u, 0, -z), (u, 0, -z), (u, 0, z), (-u, 0, z)]) + [c[0], c[1] + y, c[2] - h * .65], [[2, 1, 0], [3, 2, 0]], np.tile([0., 1, 0], (4, 1)))


def cum_den(g, v, dg, phia, vl_kinh, con=260):
    """Đèn cắt trên vỏ, có lòng đèn tối phía sau."""
    s = -1 if phia == "truoc" else 1
    q = v.tach(vl_kinh, lambda x, y, z: W(y * s > .8, da_giac(x, z, dg, .02)), con, .02)
    P, T = giam(*q, 160)
    N = chuan(huong(v.f, P))
    E = vien(T)
    n = len(P)
    g.hai_ben("long-den", np.vstack([P - N * .004, P - N * .05]), np.vstack([T + n, np.c_[E[:, 0], E[:, 0] + n, E[:, 1] + n], np.c_[E[:, 0], E[:, 1] + n, E[:, 1]]]), np.vstack([N, N]))


def bong(g, v, x, z, r=.05, phia="truoc", vl="den-trang", sau=.03):
    h = 1 if phia == "truoc" else -1
    c = v.cham([(x, -9 * h, z)], (0, h, 0), -sau, 9)[0]
    P, T, N = tien([(0, .012), (r * .6, .011), (r * .92, .006), (r, -.01)], 18, "y")
    g.hai_ben(vl, P * [1, -h, 1] + c, T[:, ::h], N * [1, -h, 1])
    P, T, N = tien([(r * 1.0, -.02), (r * 1.18, .004), (r * 1.12, .010), (r * 1.0, .004)], 18, "y")
    g.hai_ben("bac", P * [1, -h, 1] + c, T[:, ::-h], N * [1, -h, 1])


def nep(g, v, vl, X, Z, phia, day=.004, r=.01, det=(1, 1), kin=False):
    """Ống mảnh nằm trên mặt trước hoặc mặt sau của vỏ."""
    h = 1 if phia == "truoc" else -1
    X, Z = np.broadcast_arrays(np.asarray(X, float), np.asarray(Z, float))
    P = v.cham(np.c_[X, np.full(len(X), -9. * h), Z], (0, h, 0), day, 9)
    g.them(vl, *ong(P, r, 7, det=det, kin=kin, len_=(0, 1, 0) if kin else (0, 0, 1)))


def nep_hong(g, v, vl, Y, Z, day=.004, r=.01, det=(1, 1), hai=True, kin=False, s=1):
    Y, Z = np.broadcast_arrays(np.asarray(Y, float), np.asarray(Z, float))
    P = v.cham(np.c_[np.full(len(Y), 5.), Y, Z], (-1, 0, 0), day, 6)
    (g.hai_ben if hai else g.them)(vl, *ong(P * [s, 1, 1], r, 7, det=det, kin=kin, len_=(1, 0, 0) if kin else (0, 0, 1)))


def tay_nam(g, v, y, z, dai=.17, vl="nhua", hai=True, s=1, dung=False):
    k = np.linspace(-.5, .5, 7) * dai
    o = np.zeros(7)
    P = v.cham(np.c_[o + 5, y + (o if dung else k), z + (k if dung else o)], (-1, 0, 0), .028, 6)
    P[[0, -1], 0] -= .028
    (g.hai_ben if hai else g.them)(vl, *ong(P * [s, 1, 1], .013, 7))


def bien_so(g, v, z, phia, vl="bien-trang", rong=.47, cao=.11):
    h = 1 if phia == "truoc" else -1
    c = v.cham([(0, -9 * h, z)], (0, h, 0), .010, 9)[0]
    g.them("nhua", *hop_bo(0, c[1], z - cao / 2 - .008, rong + .02, .014, cao + .016, .004))
    vt.tam_phang(g, vl, (0, c[1] - h * .0085, z), rong, cao, phia)


# ----- xe van -----
class Van:
    """Thân van một khoang: mũi vuốt, kính trước lớn. Dùng cho cứu thương, xe khách nhỏ, xe thư."""
    truoc, sau, R, hoc = -1.80, 1.58, .345, .425
    mui = staticmethod(cong([(.20, -2.60), (.35, -2.72), (.55, -2.76), (.76, -2.74), (.92, -2.65), (1.05, -2.42), (1.16, -2.08), (1.30, -1.93), (1.70, -1.62), (2.05, -1.33), (2.4, -1.0)], .035))
    hong = staticmethod(cong([(.2, .90), (.35, .955), (.6, .985), (.9, .985), (1.10, .975), (1.4, .945), (1.9, .885), (2.4, .80)], .05))
    noc, duoi, dai = 2.26, 2.62, (-2.95, 2.85)

    def __init__(self, g, son="son-trang"):
        self.g, self.son = g, son
        hoc = lambda y, z: np.minimum(np.hypot(y - self.truoc, z - self.R), np.hypot(y - self.sau, z - self.R)) - self.hoc

        def f(P):
            x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
            d = giao(x - self.hong(z), (z - (self.noc - .07 * x * x - .012 * (y - .6) ** 2)) * .98, .16)
            m = (self.mui(z) + .13 * x * x + .16 * x ** 6 - y) * .62
            d = giao(d, giao(m, (y - (self.duoi - .06 * (z - .9) * (z > .9) - .05 * x * x)) * .98, .02), .11)
            d = giao(d, .26 - z, .05)
            ve = .014 * np.exp(-((hoc(y, z) - .05) / .05) ** 2) * np.clip((z - .3) / .2, 0, 1)
            return tru(d - ve, giao(hoc(y, z), .60 - x, .02), .015)
        self.v = Vo(g, f, (-.03, self.dai[0], .15), (1.10, self.dai[1], self.noc + .1), .0165)

    def mat_truoc(self):
        g, v = self.g, self.v
        v.tach("kinh", lambda x, y, z: W((y < -.8) & (z > 1.1), da_giac(x, z, [(-.8, 1.235), (.80, 1.235), (.83, 1.30), (.70, 1.98), (.62, 2.05), (-.8, 2.05)], .04)), 700, .010)
        v.tach("nhua", lambda x, y, z: W((y < -1.6) & (z > 1.0), np.maximum(np.maximum(1.150 + .02 * x * x - z, z - 1.232), x - .80)), 300, .008)
        cum_den(g, v, [(.50, .80), (.86, .86), (.90, 1.02), (.74, .985), (.50, .88)], "truoc", "kinh-den")
        for x, z, r in ((.61, .865, .036), (.72, .90, .036)):
            bong(g, v, x, z, r)
        v.tach("nhua", lambda x, y, z: W(y < -2.2, da_giac(x, z, [(-.4, .72), (.42, .72), (.46, .84), (-.4, .84)], .02)), 200, .03)
        v.tach("nhua", lambda x, y, z: W(y < -2.2, da_giac(x, z, [(-.6, .34), (.60, .34), (.66, .42), (.56, .52), (-.6, .52)], .02)), 240, .03)
        for z in (.752, .782, .812):
            nep(g, v, "chrome", np.linspace(-.42, .42, 11), z, "truoc", -.004, .008)
        for z in (.40, .45):
            nep(g, v, "den-bong", np.linspace(-.58, .58, 13), z, "truoc", -.012, .012)
        v.tach(self.son, lambda x, y, z: W(y < -1.9, np.maximum(np.maximum(.93 - z, z - 1.145), x - .80 + .1 * np.clip(-2.2 - y, 0, 1))), 700)
        for x0, x1 in ((-.62, -.02), (.10, .68)):
            nep(g, v, "nhua", np.linspace(x0, x1, 8), np.linspace(1.245, 1.33, 8), "truoc", .014, .008)

    def kinh_cua(self):
        """Kính tam giác và cửa buồng lái."""
        v = self.v
        dg = [(-1.66, 1.30), (-.62, 1.30), (-.62, 1.92), (-1.18, 1.92)]
        v.tach("kinh", lambda x, y, z: W((x > .5) & (z > 1.1), da_giac(y, z, dg, .05)), 260, .008)
        v.tach(self.son, lambda x, y, z: W(x > .5, da_giac(y, z, [(-.52, .42), (-.52, 2.02), (-1.20, 2.02), (-1.86, 1.24), (-1.86, .95), (-1.42, .80), (-1.33, .42)], .06)), 1500)
        tay_nam(self.g, v, -.68, 1.12)

    def duoi_xe(self, kinh=True):
        g, v = self.g, self.v
        if kinh:
            v.tach("kinh", lambda x, y, z: W(y > 2, da_giac(x, z, [(.06, 1.32), (.70, 1.32), (.66, 1.90), (.06, 1.90)], .05)), 200, .008)
        v.tach("den-do", lambda x, y, z: W(y > 2.2, da_giac(x, z, [(.835, .82), (.95, .82), (.95, 1.30), (.835, 1.30)], .02)), 160, .012)
        v.tach(self.son, lambda x, y, z: W(y > 2, da_giac(x, z, [(.004, .50), (.80, .50), (.80, 1.30), (.755, 2.02), (.004, 2.02)], .03)), 900)
        for z in (.95, 1.05):
            nep(g, v, "den-hau", np.linspace(.86, .90, 3), z, "sau", .004, .02), nep(g, v, "den-hau", -np.linspace(.86, .90, 3), z, "sau", .004, .02)
        X = np.linspace(-.90, .90, 15)
        nep(g, v, "nhua", X, .38, "sau", .03, .075, (.6, 1))
        for z in (.85, 1.6):  # bản lề
            for s in (-1, 1):
                c = v.cham([(s * .80, 9, z)], (0, -1, 0), .0, 9)[0]
                g.them("nhua", *hop_bo(c[0], c[1], z - .04, .07, .05, .08, .012))
        nep(g, v, "nhua", [.05] * 6, np.linspace(1.0, 1.2, 6), "sau", .03, .012)
        bien_so(g, v, .66, "sau"), bien_so(g, v, .60, "truoc")
        P = v.cham(np.c_[np.full(2, 5.), [-.70, 1.12], [.33, .33]], (-1, 0, 0), .0, 6)
        g.hai_ben("nhua", *hop_bo(P[0, 0] - .02, (.95 - 1.12) / 2, .30, .09, 2.35, .05, .015))

    def xong(self, con=6500):
        g, v = self.g, self.v
        cat_banh(v, [(self.truoc, self.R, self.hoc), (self.sau, self.R, self.hoc)], self.son, con)
        guong_dai(g, (.90, -1.62, 1.34), (1.06, -1.76, 1.42), (1.10, -1.78, 1.46), .08, .15)
        # sàn, tấm lót, buồng lái
        g.them("nhua", *hop_bo(0, .1, .34, 1.72, 4.6, .05, .01))
        g.them("trong", *hop_bo(0, -1.78, .80, 1.62, .55, .38, .08))
        for x in (-.42, .42):
            ghe_lai(g, x, -.98, .68)
        tay_lai(g, .42, -1.44, 1.18)

    def lap(self, ten, vl, kieu="thep"):
        return vt.lap(ten, self.g, [(.86, self.truoc, self.R, 1.02, kieu), (.86, self.sau, self.R, 1.02, kieu)], vl)


# ----- đầu xe tải cao (cabin lật) -----
class DauXe:
    """Đầu xe tải hạng nặng. y0: mặt trước, dai: chiều dài cabin, doi: cabin kép."""

    def __init__(self, g, y0=-3.7, dai=1.75, cao=2.62, son="son-do", R=.50, truc=None, gam=.52, rong=1.19):
        self.g, self.son, self.y0, self.y1, self.cao, self.R = g, son, y0, y0 + dai, cao, R
        self.truc = y0 + 1.32 if truc is None else truc
        self.gam, self.rong = gam, rong
        mui = cong([(.4, .10), (.7, .02), (1.1, .0), (1.45, .02), (cao - .55, .20), (cao - .2, .32), (cao + .1, .50)], .06)
        hong = cong([(.4, rong - .04), (.8, rong), (1.4, rong), (cao - .5, rong - .07), (cao, rong - .13)], .06)
        self.mui = mui

        def f(P):
            x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
            d = giao(x - hong(z), z - (cao - .06 * x * x), .14)
            d = giao(d, giao((y0 + mui(z) + .08 * x * x + .05 * x ** 6 - y) * .97, y - self.y1, .03), .13)
            d = giao(d, gam - z, .05)
            return tru(d, giao(np.hypot(y - self.truc, z - R) - R - .10, .62 - x, .02), .015)
        self.v = Vo(g, f, (-.03, y0 - .1, gam - .1), (rong + .1, self.y1 + .1, cao + .1), .0165)

    def mat(self, luoi="den-bong", nan=5, doi=False, den=True):
        g, v, c, y0 = self.g, self.v, self.cao, self.y0
        z0, z1 = 1.50, c - .32
        r = self.rong
        v.tach("kinh", lambda x, y, z: W(y < y0 + .8, da_giac(x, z, [(-.9, z0), (r - .13, z0), (r - .11, z0 + .08), (r - .19, z1 - .05), (r - .25, z1), (-.9, z1)], .05)), 600, .010)
        a = y0 + .24
        v.tach("kinh", lambda x, y, z: W((x > .7) & (z > 1.3), da_giac(y, z, [(a, 1.52), (a + .82, 1.52), (a + .82, z1 - .02), (a + .20, z1 - .02)], .05)), 260, .008)
        if doi:
            v.tach("kinh", lambda x, y, z: W((x > .7) & (z > 1.3), da_giac(y, z, [(a + 1.0, 1.52), (self.y1 - .2, 1.52), (self.y1 - .2, z1 - .02), (a + 1.0, z1 - .02)], .05)), 260, .008)
            v.tach(self.son, lambda x, y, z: W(x > .7, da_giac(y, z, [(a + .92, self.gam + .08), (self.y1 - .1, self.gam + .08), (self.y1 - .1, z1 + .06), (a + .92, z1 + .06)], .05)), 900)
        v.tach("nhua", lambda x, y, z: W(y < y0 + .6, da_giac(x, z, [(-.7, 1.02), (.74, 1.02), (.80, 1.40), (-.7, 1.40)], .04)), 300, .03)
        for z in np.linspace(1.07, 1.35, nan):
            nep(g, v, luoi, np.linspace(-.72, .72, 11), z, "truoc", -.004, .020, (1, .6))
        if den:
            cum_den(g, v, [(.62, .70), (r - .10, .72), (r - .08, .90), (.62, .88)], "truoc", "kinh-den")
            for x in (.72, .86):
                bong(g, v, x, .795, .052)
            nep(g, v, "den-vang", np.linspace(r - .22, r - .14, 3), .80, "truoc", -.012, .03), nep(g, v, "den-vang", -np.linspace(r - .22, r - .14, 3), .80, "truoc", -.012, .03)
        v.tach("nhua", lambda x, y, z: W(y < y0 + .5, da_giac(x, z, [(-.5, .66), (.52, .66), (.56, .82), (-.5, .82)], .03)), 200, .03)
        v.tach(self.son, lambda x, y, z: W(y < y0 + .5, z - .965), 700)
        # cửa: bao quanh kính, chừa vòm bánh
        R, t = self.R, self.truc
        cua = lambda x, y, z: np.maximum(da_giac(y, z, [(a - .10, .98), (a + .88, .98), (a + .88, z1 + .06), (a + .14, z1 + .06), (a - .10, 1.46)], .05), -(np.hypot(y - t, z - R) - R - .15))
        v.tach(self.son, lambda x, y, z: W(x > .7, cua(x, y, z)), 900)
        tay_nam(g, v, a + .72, 1.34, .16)
        for x0, x1 in ((-.80, -.12), (.05, .74)):
            nep(g, v, "nhua", np.linspace(x0, x1, 8), np.linspace(z0 + .02, z0 + .12, 8), "truoc", .016, .010)

    def xong(self, con=4200, guong=True):
        g, v, y0 = self.g, self.v, self.y0
        cat_banh(v, [(self.truc, self.R, self.R + .10)], self.son, con)
        if guong:
            zt = self.cao - .42
            guong_dai(g, (self.rong - .17, y0 + .46, zt - .02), (self.rong + .14, y0 + .10, zt + .04), (self.rong + .20, y0 + .06, zt - .02), .11, .24)
        g.them("trong", *hop_bo(0, y0 + .42, 1.10, 2 * self.rong - .30, .42, .42, .08))
        g.them("trong", *hop_bo(0, (y0 + self.y1) / 2 + .1, .96, 2 * self.rong - .22, self.y1 - y0 - .35, .06, .01))
        for x in (-.55, .55):
            ghe_lai(g, x, y0 + 1.02, 1.18, rong=.52)
        tay_lai(g, .55, y0 + .66, 1.55, .22)
        for i in range(2):  # bậc lên
            g.hai_ben("nhua", *hop_bo(self.rong - .10, y0 + .46, .46 + i * .27 - .02, .22, .36, .04, .012))
        X = np.linspace(-self.rong + .05, self.rong - .05, 15)
        nep(g, v, "nhua", X, self.gam + .05, "truoc", .03, .085, (.5, 1))
        for x in (-.8, -.3, .3, .8):  # đèn nóc
            c = v.cham([(x, y0 + .52, 5)], (0, 0, -1), 0, 4)[0]
            g.them("den-cam", *hop_bo(c[0], c[1], c[2] - .008, .12, .06, .045, .018))
        bien_so(g, v, .60, "truoc")


def khung_gam(g, y0, y1, z=.86, truc=(), rong=.42, R=.50):
    """Hai dầm dọc, dầm ngang, cầu xe và nhíp."""
    for s in (-1, 1):
        g.them("sat", *hop_bo(s * rong, (y0 + y1) / 2, z - .22, .09, y1 - y0, .22, .012))
    for y in np.arange(y0 + .3, y1, 1.0):
        g.them("sat", *hop_bo(0, y, z - .18, 2 * rong, .10, .12, .01))
    for y in truc:
        g.them("sat", *ong([(-.95, y, R), (.95, y, R)], .075, 10))
        g.mem("sat", lambda P: cau(P, (0, y, R), (.20, .20, .20)), (-.25, y - .25, R - .25), (.25, y + .25, R + .25), .04, 160)
        for s in (-1, 1):
            Y = np.linspace(-.55, .55, 7)
            for i in range(3):
                g.them("sat", *ong(np.c_[np.full(7, s * (rong + .10)), y + Y * (1 - i * .22), z - .20 - .14 * (1 - (Y / .55) ** 2) - i * .022], .02, 5, det=(1.8, .5)))


def chan_bun(g, y, R, x=.95, rong=.62, vl="nhua", a0=8, a1=172, z=None):
    """Chắn bùn cong trên bánh sau, hai bên."""
    a = np.radians(np.linspace(a0, a1, 13))
    r = R + .10
    z = R if z is None else z
    K = np.c_[y + r * np.cos(a), z + r * np.sin(a)]
    for x0, x1, s in ((x - rong / 2, x + rong / 2, 1), (-x - rong / 2, -x + rong / 2, 1)):
        n = len(K)
        P = np.vstack([np.c_[np.full(n, q), K + (0, 0) if d == 0 else np.c_[y + (r - .02) * np.cos(a), z + (r - .02) * np.sin(a)]] for q in (x0, x1) for d in (0, 1)])
        N = np.c_[np.zeros(n), np.cos(a), np.sin(a)]
        T = [t for i in range(n - 1) for t in ([i, 2 * n + i, 2 * n + i + 1], [i, 2 * n + i + 1, i + 1], [n + i, 3 * n + i + 1, 3 * n + i], [n + i, n + i + 1, 3 * n + i + 1])]
        T = np.array(T)
        NN = np.vstack([N, -N, N, -N])
        A, B, C = P[T[0]]
        if np.cross(B - A, C - A) @ NN[T[0][0]] < 0:
            T = T[:, ::-1]
        g.them(vl, P, T, NN)


def den_hong(g, x, Y, z, vl="den-cam"):
    for y in Y:
        g.hai_ben(vl, *hop_bo(x, y, z, .02, .09, .035, .008))


def cum_den_sau(g, x, y, z, rong=.34, cao=.12):
    for s in (-1, 1):
        g.them("nhua", *hop_bo(s * x, y, z, rong, .05, cao, .01))
        for i, vl in enumerate(("den-hau", "den-vang", "den-trang")):
            g.them(vl, *hop_bo(s * (x + rong * (.32 - .32 * i)), y + .02, z + .015, rong * .28, .03, cao - .03, .01))


def binh_dau(g, x, y, z, dai=.9, r=.27, vl="nhom", hai=False):
    """Bình dầu trụ nằm dọc, có đai."""
    P, T, N = tien([(0, -dai / 2), (r * .9, -dai / 2), (r, -dai / 2 + .04), (r, dai / 2 - .04), (r * .9, dai / 2), (0, dai / 2)], 24, "y")
    (g.hai_ben if hai else g.them)(vl, P + [x, y, z], T, N)
    for q in (-.3, .3):
        a = np.arange(20) * np.pi / 10
        K = np.c_[x + (r + .004) * np.cos(a), np.full(20, y + q * dai), z + (r + .004) * np.sin(a)]
        (g.hai_ben if hai else g.them)("sat", *ong(K, .02, 4, kin=True, len_=(0, 1, 0), det=(.3, 1)))
