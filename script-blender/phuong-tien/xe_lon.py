"""Xe lớn chạy đường dài và xe công trình: xe khách, xe ben, xe bồn, đầu kéo container, xe rác, xe trộn bê tông, xe cẩu. Tên hãng là tên bịa. Mũi xe nhìn về -y."""
import numpy as np
import van_tai as vt
from khoi_mem import *
from khung_xe import *
from nen import Dan, bpy, dai, mat_luoi, nhuom, tam_chu, tam_day, them_xoay

DV = "xe-co/xe-dich-vu/"


# ----- xe khách, xe buýt thân liền -----
class ThanKhach:
    """Vỏ xe khách một khối. B: trục bánh (y); cao: nóc xe; mui, duoi: đường mặt trước, mặt sau theo z."""

    def __init__(self, g, B, cao, mui, duoi, son, R=.50, rong=1.25, gam=.34, bo=.20, o=.030):
        self.g, self.B, self.R, self.cao, self.son, self.rong = g, B, R, cao, son, rong
        self.y0, self.y1 = float(mui(1.0)), float(duoi(1.0))
        hong = cong([(.2, rong - .07), (.6, rong - .01), (1.4, rong), (cao - .8, rong - .02), (cao - .2, rong - .09), (cao, rong - .13)], .08)

        def f(P):
            x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
            d = giao(x - hong(z), z - (cao - .05 * x * x), bo)
            d = giao(d, giao((mui(z) + .10 * x * x + .05 * x ** 6 - y) * .97, y - (duoi(z) - .05 * x * x - .02 * x ** 6), .03), .20)
            d = giao(d, gam - z, .06)
            for b in B:
                d = tru(d, giao(np.hypot(y - b, z - R) - R - .09, .72 - x, .02), .015)
            return d
        self.v = Vo(g, f, (-.04, self.y0 - .15, gam - .1), (rong + .1, self.y1 + .15, cao + .1), o)

    def kinh_hong(self, cot, z0, z1, bo=.07):
        """Dải kính liền, chia ô tại các vị trí `cot`."""
        v = self.v
        dg = [(cot[0], z0), (cot[-1], z0), (cot[-1], z1), (cot[0], z1)]
        for a, b in zip(cot, cot[1:]):
            v.tach("kinh", lambda x, y, z: W((x > .7) & (z > z0 - .2), np.maximum(da_giac(y, z, dg, bo) + .025, np.maximum(a + .025 - y, y - b + .025))), 160, .012, .004)
        v.tach("den-bong", lambda x, y, z: W((x > .7) & (z > z0 - .2), da_giac(y, z, dg, bo)), 1800, .008, .003)

    def cua(self, y0, y1, z0, z1, canh=2):
        """Cửa lên xuống bên phải (-x): khung gioăng, khe giữa hai cánh, tay vịn."""
        g, v = self.g, self.v
        K = vien_dg([(y0, z0), (y1, z0), (y1, z1), (y0, z1)], 7)
        g.them("nhua", *ong(v.cham(np.c_[np.full(len(K), -5.), K], (1, 0, 0), .006, 6), .020, 6, kin=True, len_=(1, 0, 0)))
        for i in range(canh):  # kính từng cánh
            a, b = y0 + (y1 - y0) * i / canh + .06, y0 + (y1 - y0) * (i + 1) / canh - .06
            Y, Z = np.meshgrid(np.linspace(a, b, 4), np.linspace(z0 + .16, z1 - .08, 16), indexing="ij")
            mat_luoi(g, "den-bong", v.cham(np.c_[np.full(64, -5.), Y.ravel(), Z.ravel()], (1, 0, 0), .009, 6).reshape(4, 16, 3))
        for i in range(1, canh):
            y = y0 + (y1 - y0) * i / canh
            g.them("nhua", *ong(v.cham(np.c_[np.full(6, -5.), np.full(6, y), np.linspace(z0, z1, 6)], (1, 0, 0), .006, 6), .014, 6))
        q = v.cham([(-5, y1 - .10, z0 + .55), (-5, y1 - .10, z0 + 1.05)], (1, 0, 0), .05, 6)
        g.them("chrome", *ong(q, .013, 6))

    def nap_hong(self, o, z0, z1):
        for a, b in o:
            self.v.tach(self.son, lambda x, y, z: W(x > .9, da_giac(y, z, [(a, z0), (b, z0), (b, z1), (a, z1)], .03)), 160, .008, .008)
            tay_nam(self.g, self.v, (a + b) / 2, z0 + .12, .14)

    def xong(self, con=7500):
        cat_banh(self.v, [(b, self.R, self.R + .09) for b in self.B], self.son, con)

    def can(self, z=.50):
        X = np.linspace(-self.rong + .08, self.rong - .08, 21)
        for p in ("truoc", "sau"):
            nep(self.g, self.v, "nhua", X, z, p, .03, .09, (.5, 1))


def giuong(g, x, y, z, vl="ghe-xanh"):
    """Giường nằm xe khách: khung, nệm, lưng nâng, chăn gấp."""
    g.them("trong-sang", *hop_bo(x, y, z, .60, 1.62, .07, .02))
    g.them(vl, *hop_bo(x, y - .22, z + .07, .54, 1.12, .10, .04))
    them_xoay(g, vl, hop_bo(x, y + .52, z + .09, .54, .62, .10, .04), 28, "x", (x, y + .26, z + .12))
    g.them("vai-kem", *hop_bo(x, y - .55, z + .17, .42, .36, .07, .03))


def xe_khach(vl):
    """Xe giường nằm chạy Bắc Nam: hai tầng giường, kính trước hai mảnh, bảng tuyến, nắp hầm hàng, máy lạnh nóc."""
    g, B, c = Gom(), (-3.55, 2.75), 3.62
    mui = cong([(.2, -5.86), (.5, -5.98), (.9, -6.02), (1.4, -5.99), (2.2, -5.86), (3.0, -5.66), (3.7, -5.40)], .12)
    duoi = cong([(.2, 5.80), (.5, 5.94), (1.2, 5.98), (2.4, 5.94), (3.2, 5.84), (3.7, 5.74)], .12)
    t = ThanKhach(g, B, c, mui, duoi, "son-trang")
    v, y0 = t.v, t.y0
    v.tach("kinh", lambda x, y, z: W(y < y0 + 1, da_giac(x, z, [(-.9, 1.42), (1.06, 1.42), (1.10, 1.54), (1.05, 2.62), (1.0, 2.70), (-.9, 2.70)], .05)), 700, .012)
    v.tach("den-bong", lambda x, y, z: W(y < y0 + 1.2, da_giac(x, z, [(-.9, 2.74), (1.0, 2.74), (.98, 3.16), (.90, 3.26), (-.9, 3.26)], .05)), 500, .012)
    v.tach("kinh", lambda x, y, z: W(y > 4.5, da_giac(x, z, [(-.9, 2.10), (.98, 2.10), (.92, 3.05), (-.9, 3.05)], .08)), 400, .012)
    t.kinh_hong([-4.95, -3.45, -1.95, -.45, 1.05, 2.55, 4.05, 5.45], 1.72, 3.08)
    cum_den(g, v, [(.66, .84), (1.10, .90), (1.12, 1.12), (.84, 1.06), (.66, .96)], "truoc", "kinh-den")
    for x, z in ((.77, .92), (.92, .97)):
        bong(g, v, x, z, .050)
    v.tach("nhua", lambda x, y, z: W(y < y0 + .8, da_giac(x, z, [(-.5, .66), (.56, .66), (.60, .84), (-.5, .84)], .03)), 220, .03)
    for z in (.70, .75, .80):
        nep(g, v, "chrome", np.linspace(-.55, .55, 11), z, "truoc", -.004, .011)
    v.tach("den-do", lambda x, y, z: W(y > 5, da_giac(x, z, [(.98, .92), (1.13, .92), (1.13, 1.72), (1.02, 1.72)], .03)), 200, .012)
    v.tach("son-trang", lambda x, y, z: W(y > 5, da_giac(x, z, [(-.6, .72), (.88, .72), (.88, 1.70), (-.6, 1.70)], .05)), 500)
    t.nap_hong(((-2.75, -1.35), (-1.30, .10), (.15, 1.55)), .56, 1.42)
    t.nap_hong(((3.55, 4.45), (4.50, 5.35)), .70, 1.42)
    t.xong()
    for z in (1.02, 1.22, 1.42):
        for s in (-1, 1):
            nep(g, v, "den-hau", s * np.linspace(1.03, 1.08, 3), z, "sau", .004, .025)
    for z in np.arange(.80, 1.12, .055):
        nep(g, v, "nhua", np.linspace(-.6, .6, 9), z, "sau", .002, .016, (.7, 1))
    t.cua(-5.05, -4.22, .46, 2.72, 1)
    # khoang trong
    g.them("trong", *hop_bo(0, .1, 1.30, 2.30, 11.0, .06, .01)), g.them("trong-sang", *hop_bo(0, .3, 3.34, 1.9, 10.4, .05, .02))
    for i in range(6):
        for x in (-.86, 0, .86):
            for z in (1.40, 2.38):
                giuong(g, x, -2.78 + i * 1.47, z)
    for i in range(7):
        for x in (-.43, .43):
            g.them("chrome", *ong([(x, -3.55 + i * 1.47, 1.36), (x, -3.55 + i * 1.47, 3.34)], .016, 6))
    ghe_lai(g, .62, -4.72, 1.42), tay_lai(g, .62, -5.18, 1.62, .23), g.them("trong", *hop_bo(0, -5.55, 1.0, 2.1, .46, .50, .08))
    # gương tai thỏ, gạt mưa, nóc
    guong_dai(g, (1.02, -5.45, 3.10), (1.30, -5.98, 3.12), (1.30, -6.16, 2.86), .12, .28)
    for x0, x1 in ((-.92, -.08), (.12, .96)):
        nep(g, v, "nhua", np.linspace(x0, x1, 8), np.linspace(1.44, 1.56, 8), "truoc", .02, .012)
    for y, d in ((.9, 2.6), (-2.6, .9), (4.1, .9)):
        g.mem("son-trang", lambda P: giao(hop(P, (0, y, 3.64), (.78, d / 2, .15), .10), 3.5 - P[:, 2], .01), (-.85, y - d / 2 - .1, 3.4), (.85, y + d / 2 + .1, 3.85), .04, 500)
    for i in range(6):
        g.them("nhua", *hop_bo(0, .05 + i * .34, 3.775, 1.1, .16, .02, .006))
    for x in (-.85, -.3, .3, .85):
        q = v.cham([(x, -5.2, 5)], (0, 0, -1), 0, 4)[0]
        g.them("den-cam", *hop_bo(q[0], q[1], q[2] - .01, .13, .07, .05, .02))
    t.can(.48), bien_so(g, v, .56, "truoc", "bien-vang"), bien_so(g, v, .62, "sau", "bien-vang")
    den_hong(g, 1.245, (-2.8, -.6, 1.6, 4.0, 5.4), 1.50)
    # sơn: cam đỏ hắt từ đuôi lên, viền vàng
    k = lambda y: 1.62 - 1.25 / (1 + np.exp((y - .9) * 1.1))
    nhuom(g, dai(0, k, -6.2, 6.2), "son-do")
    nhuom(g, dai(lambda y: k(y) + .05, lambda y: k(y) + .12, -3.4, 5.72), "son-cam")
    d = Dan(g)
    d.anh("bang-khach", (0, 2.985), 1.50, .225, "truoc", .010)
    for p in ("trai", "phai"):
        d.chu("chu-do", "MÂY NGÀN", (-1.35, 1.19), .27, p, 2.4)
        d.chu("chu-trang", "GIƯỜNG NẰM BẮC NAM", (4.42, 1.10), .095, p, 1.7)
        d.chu("chu-do", "MÂY NGÀN", (1.0, 3.255), .15, p, 1.7)
    d.chu("chu-do", "MÂY NGÀN", (0, 1.23), .13, "truoc", 1.2)
    d.chu("chu-do", "MÂY NGÀN", (0, 1.88), .17, "sau", 1.5), d.chu("chu-trang", "SÀI GÒN – ĐÀ LẠT", (0, 1.40), .10, "sau", 1.5)
    return vt.lap("xe-khach", g, [(1.05, B[0], .5, 1.45, "thep"), (1.0, B[1], .5, 2.4, "thep")], vl)


def xe_khach_16(vl):
    """Xe khách 16 chỗ chạy huyện: van kính suốt hai bên, bốn hàng ghế, giá đồ nóc."""
    g = Gom()
    x = Van(g, "son-nga")
    v = x.v
    x.mat_truoc(), x.kinh_cua()
    for dg in ([(-.36, 1.30), (.60, 1.30), (.60, 1.92), (-.36, 1.92)], [(.76, 1.30), (1.62, 1.30), (1.62, 1.92), (.76, 1.92)], [(1.72, 1.30), (2.36, 1.30), (2.32, 1.92), (1.72, 1.92)]):
        v.tach("kinh", lambda x_, y, z: W((x_ > .5) & (z > 1.1), da_giac(y, z, dg, .05)), 200, .008)
    v.tach("son-nga", lambda x_, y, z: W(x_ > .5, da_giac(y, z, [(-.44, .44), (.68, .44), (.68, 2.02), (-.44, 2.02)], .05)), 1300)
    tay_nam(g, v, -.30, 1.12), nep_hong(g, v, "nhua", np.linspace(.74, 2.35, 9), 1.20, .002, .010)
    x.duoi_xe(), x.xong()
    for i, y in enumerate((-.05, .72, 1.42, 2.10)):
        for a in (-.55, -.05, .55) if i < 3 else (-.6, -.2, .2, .6):
            vt.ghe_khach(g, a, y, .34, .42 if i < 3 else .38, "ghe-xanh")
    # giá đồ trên nóc, bao hàng chằng dây
    for s in (-1, 1):
        g.them("sat", *ong([(s * .62, -.75, 2.36), (s * .62, 2.2, 2.36)], .016, 7))
        for y in (-.6, .3, 1.2, 2.05):
            g.them("sat", *ong([(s * .62, y, 2.36), (s * .66, y, 2.19)], .014, 6))
    for y in np.linspace(-.75, 2.2, 9):
        g.them("sat", *ong([(-.62, y, 2.36), (.62, y, 2.36)], .011, 6))
    for q, m in (((-.2, 1.55, 2.375, .75, .60, .32), "bia"), ((.33, .85, 2.375, .5, .7, .26), "vai-xanh"), ((-.28, .80, 2.375, .55, .55, .30), "da")):
        g.them(m, *hop_bo(*q, .05))
        for e in (-.15, .15):
            g.them("day", *hop_bo(q[0], q[1] + e, q[2] - .002, q[3] + .012, .025, q[5] + .008, .006))
    nhuom(g, dai(.30, lambda y: .82 + .05 * np.sin(y * 1.1), -2.62, 2.7), "son-xanh-ngoc", ("son-nga",))
    nhuom(g, dai(lambda y: .87 + .05 * np.sin(y * 1.1), lambda y: .92 + .05 * np.sin(y * 1.1), -2.62, 2.7), "son-cam", ("son-nga",))
    d = Dan(g)
    for p in ("trai", "phai"):
        d.chu("chu-xanh-la", "HAI LÚA", (1.55, 1.07), .13, p, 1.3)
        d.chu("chu-trang", "16 CHỖ", (.12, .62), .10, p, .8)
    d.chu("chu-xanh-la", "BẾN TRE – SÀI GÒN", (0, 2.095), .075, "sau", 1.2)
    d.chu("chu-xanh-la", "HAI LÚA", (0, -2.33), .11, "tren", .9)
    return x.lap("xe-khach-16", vl)


def xe_buyt_dien(vl):
    """Xe buýt điện sàn thấp: đầu phẳng, kính lớn, dải đèn mảnh, hai cửa đôi, hộp pin trên nóc."""
    g, B, c = Gom(), (-2.70, 3.00), 3.02
    mui = cong([(.2, -5.10), (.6, -5.18), (1.2, -5.20), (2.4, -5.12), (3.1, -5.02)], .10)
    duoi = cong([(.2, 5.10), (.6, 5.18), (2.4, 5.16), (3.1, 5.08)], .10)
    t = ThanKhach(g, B, c, mui, duoi, "son-trang", R=.46, gam=.28, bo=.16)
    v, y0 = t.v, t.y0
    v.tach("den-bong", lambda x, y, z: W(y < y0 + .8, da_giac(x, z, [(-.9, 2.52), (1.08, 2.52), (1.04, 2.86), (-.9, 2.86)], .06)), 400, .010)
    v.tach("kinh", lambda x, y, z: W(y < y0 + .8, da_giac(x, z, [(-.9, 1.05), (1.08, 1.05), (1.12, 1.18), (1.09, 2.48), (-.9, 2.48)], .06)), 700, .012)
    v.tach("den-bong", lambda x, y, z: W(y < y0 + .8, da_giac(x, z, [(-.9, .66), (1.0, .72), (1.10, .86), (1.08, .94), (-.9, .90)], .03)), 400, .012)
    v.tach("kinh", lambda x, y, z: W(y > 4.4, da_giac(x, z, [(-.9, 1.62), (1.0, 1.62), (.98, 2.44), (-.9, 2.44)], .08)), 400, .012)
    t.kinh_hong([-4.72, -3.30, -1.95, -.60, .75, 2.10, 3.45, 4.75], 1.08, 2.46)
    v.tach("den-do", lambda x, y, z: W(y > 4.6, np.maximum(da_giac(x, z, [(-.9, 1.18), (1.12, 1.18), (1.12, 1.27), (-.9, 1.27)], .02), .2 - x)), 200, .012)
    v.tach("son-trang", lambda x, y, z: W(y > 4.4, da_giac(x, z, [(-.6, .55), (.92, .55), (.92, 1.08), (-.6, 1.08)], .04)), 400)
    t.xong(6500)
    for s in (-1, 1):
        nep(g, v, "den-trang", s * np.linspace(.45, 1.04, 8), .775 + .10 * np.linspace(0, 1, 8) ** 2, "truoc", .002, .018)
        nep(g, v, "den-hau", s * np.linspace(.3, 1.06, 8), 1.225, "sau", -.004, .018)
    for x in (.70, .86):
        bong(g, v, x, .60, .055)
    t.cua(-4.60, -3.45, .36, 2.50), t.cua(-.55, .72, .36, 2.50)
    # sàn, ghế, tay vịn, dây nắm
    g.them("trong-sang", *hop_bo(0, 0, .40, 2.2, 9.6, .05, .01))
    for i in range(9):
        for x in (-.80, -.36, .36, .80):
            y = -1.85 + i * .78
            if not (x < 0 and -.7 < y < .9):
                vt.ghe_khach(g, x, y, .46, .40, "ghe-xanh")
    ghe_lai(g, .62, -4.10, .72), tay_lai(g, .62, -4.58, 1.12, .23), g.them("trong", *hop_bo(0, -4.86, .55, 2.0, .36, .46, .08))
    for s in (-1, 1):
        g.them("den-vang", *ong([(s * .34, -3.2, 2.42), (s * .34, 4.4, 2.42)], .016, 6))
        for y in (-3.2, -1.5, .9, 2.6, 4.2):
            g.them("chrome", *ong([(s * .34, y, .45), (s * .34, y, 2.75)], .016, 6))
        g.them("den-am", *hop_bo(s * .16, .4, 2.72, .10, 7.8, .02, .006))
    guong_dai(g, (1.06, -4.82, 2.50), (1.32, -5.22, 2.52), (1.34, -5.36, 2.30), .11, .26)
    nep(g, v, "nhua", np.linspace(-.95, .10, 8), np.linspace(1.08, 1.20, 8), "truoc", .02, .012), nep(g, v, "nhua", np.linspace(.18, 1.0, 8), np.linspace(1.08, 1.2, 8), "truoc", .02, .012)
    # nóc: ốp hộp pin và máy lạnh
    for y, d_ in ((-1.7, 3.4), (2.6, 2.7)):
        g.mem("son-trang", lambda P: giao(hop(P, (0, y, 3.05), (.95, d_ / 2, .20), .12), 2.92 - P[:, 2], .01), (-1.05, y - d_ / 2 - .1, 2.8), (1.05, y + d_ / 2 + .1, 3.35), .045, 600)
    for x in (-.45, .45):
        g.them("nhua", *tien([(.24, 3.235), (.24, 3.262), (.20, 3.27), (0, 3.262)], 20, "z", (x, 2.6, 0)))
    t.can(.40), bien_so(g, v, .50, "truoc", "bien-vang"), bien_so(g, v, .72, "sau", "bien-vang")
    # sơn hai màu xanh lượn sóng, lá ở hông
    k = lambda y: .98 + .30 * np.tanh((y - 1.2) * .7)
    nhuom(g, dai(0, k, -4.95, 6), "son-xanh-ngoc"), nhuom(g, dai(2.55, 9, 2.0, 6), "son-xanh-ngoc")
    d = Dan(g)
    d.anh("bang-buyt", (0, 2.685), 1.72, .215, "truoc", .008)
    for p in ("trai", "phai"):
        d.chu("chu-trang", "XE BUÝT ĐIỆN", (1.55, .82), .145, p, 1.7)
        d.chu("chu-xanh-la", "26  BẾN CHỢ – LÀNG VUI", (-1.0, 2.66), .115, p, 2.6)
        for i in range(3):
            a = np.linspace(0, np.pi, 9)
            la = np.r_[np.c_[np.cos(a), .45 * np.sin(a)], np.c_[-np.cos(a)[1:-1], -.45 * np.sin(a)[1:-1]]] * .17
            r = np.radians(35 + 40 * i)
            d.da_giac("chu-xanh-la", la @ np.array([[np.cos(r), np.sin(r)], [-np.sin(r), np.cos(r)]]) + [0, 0], (4.22 + .17 * np.cos(r), 2.70 + .12 * np.sin(r) - .05), p, .004 + .001 * i)
    d.chu("chu-trang", "XE BUÝT ĐIỆN", (0, .95), .11, "sau", 1.2)
    return vt.lap("xe-buyt-dien", g, [(1.05, B[0], .46, 1.35, "thep"), (1.0, B[1], .46, 2.2, "thep")], vl)


MAU_XE = {
    DV + "xe-khach": (xe_khach, {"nhe": {"han": 5500, "o_mau": "son-trang"}}),
    DV + "xe-khach-16": (xe_khach_16, {"nhe": {"han": 5500, "o_mau": "son-nga"}}),
    DV + "xe-buyt-dien": (xe_buyt_dien, {"nhe": {"han": 5500, "o_mau": "son-trang"}}),
}
