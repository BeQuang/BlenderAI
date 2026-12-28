"""Máy bay, trực thăng, thuỷ phi cơ. Kiểu dáng và hãng bay tự nghĩ. Mũi nhìn về -y, đất ở z = 0."""
import numpy as np
from khung_xe import W, ghe_lai
from nen import *
from van_tai import Vo


# ----- đồ nghề cho vật bay -----
def elip(P, Y, tram, n=2.4):
    """Thân tròn dọc trục y. tram: (hàm nửa rộng, hàm đáy, hàm nóc) theo y."""
    w, b, t = (np.maximum(f(P[:, 1]), .015) if i == 0 else f(P[:, 1]) for i, f in enumerate(tram))
    h = np.maximum((t - b) / 2, .015)
    d = ((np.abs(P[:, 0]) / w) ** n + (np.abs(P[:, 2] - (t + b) / 2) / h) ** n) ** (1 / n)
    return giao((d - 1) * np.minimum(w, h), np.maximum(Y[0] - P[:, 1], P[:, 1] - Y[1]), .02)


def ham_tram(T, muot=.12):
    """T: [(y, nửa rộng, đáy, nóc)] thành ba hàm mềm."""
    T = np.array(T, float)
    return [cong(T[:, [0, i]], muot) for i in (1, 2, 3)]


def loft(g, vl, R, nap=True):
    """Vỏ nối các vòng điểm R[n, m, 3] khép kín, tự quay mặt ra ngoài, bịt hai đầu."""
    R = np.asarray(R, float)
    a, b = np.gradient(R, axis=0), np.roll(R, -1, 1) - np.roll(R, 1, 1)
    ra = (np.cross(b, a) * (R - R.mean(1, keepdims=True))).sum()
    mat_luoi(g, vl, R, kin=True, lat=ra < 0)
    m = R.shape[1]
    for i, j in ((0, 1), (-1, -2)) if nap else ():
        n = R[i].mean(0) - R[j].mean(0)
        n = n / (np.linalg.norm(n) + 1e-9)
        T = np.array([[0, k, k + 1] for k in range(1, m - 1)])
        c = sum(np.cross(R[i][k] - R[i][0], R[i][k + 1] - R[i][0]) for k in range(1, m - 1))
        g.them(vl, R[i], T if c @ n > 0 else T[:, ::-1], np.tile(n, (m, 1)))


def mat_cat(c, d, m=12, cong_=.35):
    """Mặt cắt cánh: c bề sâu, d bề dày. Trả về (dọc, cao), 0 ở mép trước."""
    s = (1 - np.cos(np.linspace(0, np.pi, m))) / 2
    y = 2.6 * (.2969 * np.sqrt(s) - .126 * s - .3516 * s ** 2 + .2843 * s ** 3 - .1015 * s ** 4) / .5 * .385 * d
    y[-1] = max(.06 * d, .004)
    tren, duoi = y * (1 + cong_), -y * (1 - cong_)
    return np.r_[s[::-1], s[1:]] * c, np.r_[tren[::-1], duoi[1:]]


def canh(g, vl, tram, dung=False, m=12, cong_=.35):
    """Cánh máy bay nối các mặt cắt. tram: [(sải, y mép trước, cao, bề sâu, bề dày)] từ gốc ra đầu; sải theo x (hoặc theo z khi dung=True, lúc đó `cao` là x)."""
    R = []
    for s, y, h, c, d in tram:
        a, b = mat_cat(c, d, m, 0 if dung else cong_)
        R.append(np.c_[h + b, y + a, np.full(len(a), s)] if dung else np.c_[np.full(len(a), s), y + a, h + b])
    loft(g, vl, R)


def canh_doi(g, vl, tram, **k):
    for s in (1, -1):
        canh(g, vl, [(s * t[0], *t[1:]) for t in tram], **k)


def la_quat(g, R, w, n, vl="nhua", dau="son-vang", xoan=.6, goc=.10, truc="y", tam=(0, 0, 0), day=.12):
    """Cánh quạt n lá xoắn, đầu lá sơn vàng. truc: trục quay ("y" chong chóng, "z" cánh nâng, "x" quạt đuôi)."""
    q = Gom()
    t = np.array([goc, .2, .35, .5, .65, .8, .92, .921, .98, 1.0])
    for i in range(n):
        V = []
        for u in t:
            b = w * np.interp(u, [0, .15, .4, .8, .96, 1], [.55, .8, 1, .85, .7, .35])
            g_ = xoan * (1.2 - u)
            a, h = mat_cat(b, b * day, 7, .3)
            a = a - b * .35
            V.append(np.c_[a * np.cos(g_) - h * np.sin(g_), np.full(len(a), u * R), a * np.sin(g_) + h * np.cos(g_)])
        k = Gom()
        loft(k, vl, V[:7]), loft(k, dau, V[7:])
        for j in range(len(k.P)):
            k.P[j], k.N[j] = nghieng(k.P[j], k.N[j], 360 * i / n, "z")
        q.them_gom(k)
    for j in range(len(q.P)):
        if truc != "z":
            q.P[j], q.N[j] = nghieng(q.P[j], q.N[j], 90, "x" if truc == "y" else "y")
        q.P[j] = q.P[j] + tam
    g.them_gom(q)


def lop_nho(g, x, y, z, r, w, hai=False, mam="mam"):
    """Bánh xe máy bay, trục theo x."""
    for vl, H in (("cao-su", [(r * .55, -w * .5), (r * .8, -w * .52), (r * .96, -w * .36), (r, 0), (r * .96, w * .36), (r * .8, w * .52), (r * .55, w * .5)]), (mam, [(0, -w * .42), (r * .2, -w * .45), (r * .3, -w * .3), (r * .5, -w * .32), (r * .57, -w * .5)]), (mam, [(r * .57, w * .5), (r * .5, w * .32), (r * .3, w * .3), (r * .2, w * .45), (0, w * .42)])):
        P, T, N = tien(H, 24, "x", (x, y, z))
        (g.hai_ben if hai else g.them)(vl, P, T, N)


def bat(v, dk, dg, r=.05):
    return lambda x, y, z: W(dk(x, y, z), da_giac(y, z, dg, r))


def cua_so(g, v, Y, z, rong, cao, vien="nhom", kinh="den-bong"):
    """Hàng cửa sổ bầu dục nằm trên vỏ: viền kim loại và mặt kính, hai bên."""
    a = np.arange(16) * np.pi / 8
    u = np.c_[np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .75 * rong / 2, np.sign(np.sin(a)) * np.abs(np.sin(a)) ** .75 * cao / 2]
    for y in Y:
        P = [v.cham(np.c_[np.full(16, 9.), y + u[:, 0] * k, z + u[:, 1] * k], (-1, 0, 0), d, 9) for k, d in ((1.22, .002), (1.0, .010), (.96, .006))]
        N = chuan(huong(v.f, P[1]))
        for vl, A, B in ((vien, P[0], P[1]),):
            Q = np.vstack([A, B])
            T = np.array([t for i in range(16) for j in [(i + 1) % 16] for t in ([i, j, 16 + j], [i, 16 + j, 16 + i])])
            g.hai_ben(vl, Q, T, np.vstack([N, N]))
        g.hai_ben(kinh, P[2], np.array([[0, i, i + 1] for i in range(1, 15)]), N)


def den_nho(g, vl, x, y, z, r=.05, dai=1.6):
    g.mem(vl, lambda P: cau(P, (x, y, z), (r, r * dai, r)), (x - r * 1.5, y - r * dai - .03, z - r * 1.5), (x + r * 1.5, y + r * dai + .03, z + r * 1.5), r / 2.5, 90)


def vat_con(g, ten, vl, cho, cha=None):
    o = g.ra(ten, vl)
    o.location, o.parent = cho, cha
    return o


# ----- trực thăng -----
def truc_thang(vl):
    """Trực thăng du lịch một động cơ: buồng kính lớn, càng trượt, cánh quạt bốn lá rời để game quay."""
    g = Gom()
    T = ham_tram([(-2.36, .08, .85, 1.00), (-2.28, .26, .74, 1.12), (-2.05, .47, .62, 1.30), (-1.6, .73, .52, 1.64), (-.95, .93, .46, 2.03), (-.2, .97, .46, 2.15), (.7, .86, .62, 2.13), (1.5, .48, 1.05, 2.03), (2.2, .26, 1.34, 1.88), (4.0, .145, 1.50, 1.80), (6.0, .08, 1.63, 1.80)], .09)
    f = lambda P: elip(P, (-2.36, 6.02), T, 2.5)
    v = Vo(g, f, (-.03, -2.5, .3), (1.1, 6.15, 2.3), .019)
    tr = lambda x, y, z: (y < 1.4) & (x > .25)
    v.tach("kinh", lambda x, y, z: W((y < -.95) & (z > 1.05), np.maximum(da_giac(x, z, [(.025, 1.13), (.66, 1.16), (.80, 1.45), (.70, 1.86), (.025, 1.99)], .05), y + .97)), 420, .008)
    v.tach("kinh", lambda x, y, z: W((y < -1.4) & (z < 1.0), da_giac(x, z, [(.07, .66), (.36, .68), (.42, .90), (.07, .93)], .04)), 160, .008)
    cua1, cua2 = [(-1.46, 1.13), (-1.10, 1.78), (-.88, 1.92), (-.36, 1.98), (-.36, 1.13)], [(-.24, 1.13), (-.24, 1.98), (.58, 1.95), (.62, 1.13)]
    for dg in (cua1, cua2):
        v.tach("kinh", lambda x, y, z: W((x > .3) & (y > -1.6), da_giac(y, z, dg, .07)), 260, .008)
    for dg in ([(-1.62, 1.08), (-1.42, .70), (-1.2, .60), (-.31, .60), (-.31, 2.03), (-.90, 1.98), (-1.18, 1.82)], [(-.29, .60), (.55, .70), (.70, 1.06), (.68, 2.00), (-.29, 2.03)]):
        v.tach("son-cam", lambda x, y, z: W((x > .3) & (y > -1.9), da_giac(y, z, dg, .07)), 900, .010, .006)
    v.tam("son-cam", v.P, v.T, 5200, .008)
    # nắp máy trên lưng
    N_ = ham_tram([(-.85, .06, 1.98, 2.10), (-.70, .20, 1.94, 2.28), (-.3, .35, 1.90, 2.45), (.4, .38, 1.90, 2.47), (1.0, .32, 1.86, 2.38), (1.7, .16, 1.80, 2.10), (1.95, .06, 1.80, 1.95)], .08)
    m = Vo(g, lambda P: elip(P, (-.85, 1.95), N_, 2.8), (-.02, -.95, 1.75), (.5, 2.05, 2.55), .014)
    m.tach("den-bong", lambda x, y, z: W(y < -.55, da_giac(x, z, [(.05, 2.10), (.17, 2.10), (.17, 2.24), (.05, 2.24)], .03)), 80, .04)
    m.tach("nhua", lambda x, y, z: W(x > .2, da_giac(y, z, [(.1, 2.12), (.62, 2.12), (.62, 2.30), (.1, 2.30)], .03)), 120, .02)
    m.tam("son-cam", m.P, m.T, 1700, .006)
    for i in range(5):
        P = m.cham(np.c_[np.full(5, 2.), np.linspace(.12, .60, 5), np.full(5, 2.14 + i * .036)], (-1, 0, 0), .0, 2)
        g.hai_ben("den-bong", *ong(P, .008, 5))
    g.hai_ben("thep", *ong([(.16, 1.30, 2.12), (.21, 1.62, 2.18), (.27, 1.86, 2.25)], [.09, .09, .10], 14)), g.hai_ben("den-bong", *ong([(.262, 1.83, 2.242), (.271, 1.864, 2.252)], .085, 14))
    # trục, đầu cánh quạt đứng yên
    g.them("thep", *tien([(.17, 2.42), (.16, 2.50), (.085, 2.54), (.065, 2.60), (.055, 2.98), (0, 2.98)], 20, "z"))
    g.them("nhua", *tien([(.05, 2.66), (.20, 2.66), (.21, 2.69), (.20, 2.72), (.05, 2.72)], 24, "z"))
    for i in range(3):
        a = i * 2 * np.pi / 3
        g.them("chrome", *ong([(np.cos(a) * .15, np.sin(a) * .15, 2.48), (np.cos(a) * .15, np.sin(a) * .15, 2.68)], .013, 6))
    # đuôi: cánh đứng, cánh ngang có tấm đầu cánh, trục và quạt đuôi
    canh(g, "son-trang", [(1.02, 5.72, 0, .52, .06), (1.10, 5.62, 0, .62, .07), (1.70, 5.30, 0, .92, .10), (2.10, 5.45, 0, .84, .09), (2.78, 5.95, 0, .58, .06), (2.86, 6.02, 0, .46, .02)], True, 10)
    canh_doi(g, "son-trang", [(0, 4.02, 1.66, .50, .06), (.90, 4.08, 1.66, .44, .05), (.94, 4.10, 1.66, .40, .02)], m=9)
    for s in (1, -1):
        canh(g, "son-xanh-dam", [(1.40, 4.12, s * .94, .42, .02), (1.44, 4.06, s * .94, .52, .035), (1.92, 4.14, s * .94, .52, .035), (1.97, 4.22, s * .94, .42, .02)], True, 7)
    g.them("thep", *ong([(.02, 5.88, 1.76), (.30, 5.88, 1.76)], [.06, .035], 10))
    la_quat(g, .56, .11, 2, "nhua", "son-do", .25, .08, "x", (.26, 5.88, 1.76))
    g.them("nhua", *ong([(0, 5.65, 1.12), (0, 5.95, .98), (0, 6.35, 1.0)], .014, 6))
    # càng trượt
    for y in (-.85, .85):
        g.them("nhom", *ong([(-.96, y, .075), (-.90, y, .20), (-.62, y, .42), (-.2, y, .52), (.2, y, .52), (.62, y, .42), (.90, y, .20), (.96, y, .075)], .034, 10))
        g.hai_ben("nhua", *ong([(.945, y, .115), (.965, y, .055)], .052, 10))
    g.hai_ben("nhom", *ong([(.96, 1.72, .052), (.96, -1.35, .045), (.96, -1.62, .075), (.96, -1.80, .16), (.96, -1.90, .27)], .038, 10))
    g.hai_ben("nhua", *hop_bo(1.0, -.45, .30, .20, .42, .025, .01)), g.hai_ben("nhom", *ong([(.90, -.62, .30), (.72, -.70, .37)], .014, 6)), g.hai_ben("nhom", *ong([(.90, -.28, .30), (.72, -.22, .37)], .014, 6))
    # buồng lái
    g.them("trong", *hop_bo(0, -.15, .60, 1.42, 1.7, .05, .02))
    for x in (-.40, .40):
        ghe_lai(g, x, -.72, .86, "da", .44), ghe_lai(g, x, .22, .86, "da", .44)
        g.them("nhua", *ong([(x, -1.02, .66), (x, -1.10, .95), (x - .02, -1.05, 1.10)], .014, 6)), g.them("den-bong", *ong([(x - .02, -1.05, 1.08), (x - .02, -1.04, 1.18)], .02, 8))
    g.mem("trong", lambda P: giao(hop(P, (0, -1.50, .98), (.44, .16, .22), .05), f(P) + .03, .01), (-.5, -1.75, .7), (.5, -1.3, 1.25), .022, 320)
    for x in (-.28, -.10, .10, .28):
        for z in (.98, 1.12):
            g.them("chrome", *tien([(.062, -1.345), (.062, -1.325), (.052, -1.322)], 14, "y", (x, 0, z))), g.them("trang", *tien([(.05, -1.330), (0, -1.330)], 14, "y", (x, 0, z)))
    # sọc và chữ
    s0 = lambda y: np.interp(y, [-2.4, -.2, 1.2, 6.0], [.80, .84, 1.12, 1.62])
    s1 = lambda y: np.interp(y, [-2.4, -.2, 1.2, 6.0], [1.0, 1.02, 1.42, 1.73])
    nhuom(g, dai(s0, s1), "son-trang", ("son-cam",)), nhuom(g, dai(-9, lambda y: s0(y) - .03), "son-xanh-dam", ("son-cam",))
    d = Dan(g)
    for p in ("trai", "phai"):
        d.chu("chu-xanh", "LÀNG VUI", (.98, 1.225), .13, p, .75), d.chu("chu-trang", "VN-2612", (3.3, 1.71), .085, p)
    for s, u in ((1, "den-quay-do"), (-1, "den-luc")):
        den_nho(g, u, s * .955, 4.10, 1.95, .03)
    den_nho(g, "den-quay-do", 0, 6.22, 2.90, .045, 1), den_nho(g, "den-quay-do", 0, .1, .45, .055, 1), den_nho(g, "den-trang", 0, -1.86, .545, .07, 1.1)
    for x in (-.36, .36):
        P = v.cham(np.c_[np.linspace(x * .3, x * 1.3, 6), np.full(6, -9.), np.linspace(1.16, 1.50, 6)], (0, 1, 0), .012, 9)
        g.them("nhua", *ong(P, .007, 5))
    than = g.ra("truc-thang", vl)
    q = Gom()
    la_quat(q, 4.7, .30, 4, "nhua", "son-vang", .10, .10, "z", day=.13)
    q.them("thep", *tien([(0, -.10), (.13, -.10), (.15, -.05), (.15, .05), (.10, .10), (0, .11)], 20, "z"))
    for i in range(4):
        P, t, N = ong([(0, .08, 0), (0, .60, 0)], [.05, .035], 8)
        P, N = nghieng(P, N, 90 * i, "z")
        q.them("sat", P, t, N)
    return [than, vat_con(q, "canh-quat-chinh", vl, (0, 0, 3.05), than)]


# ----- máy bay cánh cao một động cơ -----
def may_bay(vl):
    """Máy bay bốn chỗ cánh cao, chong chóng rời để game quay."""
    g = Gom()
    T = ham_tram([(-3.0, .24, .78, 1.10), (-2.85, .37, .65, 1.20), (-2.3, .50, .54, 1.27), (-1.6, .56, .48, 1.32), (-1.30, .575, .47, 1.42), (-.85, .60, .46, 1.74), (-.3, .60, .47, 1.82), (.7, .58, .53, 1.75), (1.8, .42, .67, 1.48), (3.2, .20, .91, 1.33), (4.3, .06, 1.08, 1.24)], .07)
    v = Vo(g, lambda P: elip(P, (-3.0, 4.32), T, 3.2), (-.03, -3.1, .4), (.7, 4.45, 1.95), .015)
    v.tach("kinh", lambda x, y, z: W((y < -.7) & (z > 1.28), np.maximum(da_giac(x, z, [(.018, 1.36), (.50, 1.34), (.49, 1.60), (.40, 1.71), (.018, 1.74)], .03), y + .78)), 260, .007)
    for dg in ([(-1.22, 1.24), (-.95, 1.62), (-.32, 1.66), (-.32, 1.22)], [(-.24, 1.22), (-.24, 1.66), (.50, 1.62), (.50, 1.20)], [(.59, 1.20), (.59, 1.58), (1.24, 1.40), (1.24, 1.20)]):
        v.tach("kinh", lambda x, y, z: W((x > .25) & (z > 1.1), da_giac(y, z, dg, .05)), 200, .007)
    v.tach("den-bong", lambda x, y, z: W(y < -2.6, da_giac(x, z, [(.13, .88), (.30, .88), (.30, 1.03), (.13, 1.03)], .03)), 80, .06)
    v.tach("son-trang", lambda x, y, z: W((x > .3), da_giac(y, z, [(-1.30, 1.18), (-1.05, .62), (-.27, .62), (-.27, 1.71), (-1.0, 1.68)], .05)), 700, .008, .005)
    v.tach("son-trang", lambda x, y, z: W(y < -1.30, y + 1.50), 1500, .008, .006)
    v.tam("son-trang", v.P, v.T, 4000, 0)
    canh_doi(g, "son-trang", [(0, -1.02, 1.80, 1.60, .21), (2.6, -1.02, 1.85, 1.60, .20), (5.2, -.88, 1.90, 1.20, .14), (5.48, -.82, 1.91, 1.02, .10), (5.58, -.70, 1.92, .74, .03)], m=13)
    canh_doi(g, "son-trang", [(0, 3.32, 1.17, 1.02, .10), (1.55, 3.52, 1.18, .74, .07), (1.68, 3.64, 1.18, .54, .02)], m=9)
    canh(g, "son-trang", [(1.10, 2.95, 0, 1.50, .10), (1.38, 3.32, 0, 1.18, .10), (2.40, 4.00, 0, .56, .06), (2.50, 4.10, 0, .40, .02)], True, 10)
    for y, a, b in ((.18, .72, 2.60), (.12, 2.70, 5.10)):  # khe cánh tà, cánh liệng
        for h in (.088, -.040):
            c = .06 if a > 2 else 0
            g.hai_ben("den-bong", *ong([(a, y, 1.828 + h * (1 - c)), (b, y + (.0 if a < 2 else .03), 1.875 + h * (.95 if a < 2 else .72))], .006, 4))
    g.hai_ben("den-bong", *ong([(.05, 3.98, 1.202), (1.60, 4.00, 1.202)], .005, 4))
    for s in (1, -1):
        g.them("den-bong", *ong([(s * .028, 4.02, 1.30), (s * .018, 4.36, 2.42)], .005, 4))
    P, t, N = ong([(.54, -.40, .62), (2.70, -.46, 1.80)], .075, 12, det=(1, .38), len_=(1, 0, 1))
    g.hai_ben("son-trang", P, t, N)
    # càng đáp có chụp bánh
    g.hai_ben("nhom", *ong([(.42, -.28, .58), (.80, -.27, .42), (1.05, -.26, .26)], .045, 10, det=(1, .5)))
    for x, y, k in ((1.05, -.26, 1), (0, -2.26, .88)):
        op = lambda P: tru(cau(P, (x, y + .07, .27 * k), (.115 * k, .44 * k, .175 * k)), giao(np.hypot(P[:, 1] - y, P[:, 2] - .18 * k) - .205 * k, np.maximum(np.abs(P[:, 0] - x) - .068 * k, P[:, 2] - .24), .01), .01)
        g.mem("son-trang", op, (x - .15, y - .45, .05), (x + .15, y + .6, .5), .014, 420, x > 0)
        lop_nho(g, x, y, .175 * k, .175 * k, .12 * k, x > 0)
    g.them("chrome", *ong([(0, -2.26, .30), (0, -2.20, .62)], .035, 10))
    # khoang lái
    g.them("trong", *hop_bo(0, -.2, .60, .96, 2.0, .04, .01))
    for y in (-.45, .42):
        for x in (-.26, .26):
            ghe_lai(g, x, y, .80, "da", .40)
    g.them("trong", *hop_bo(0, -1.18, .98, 1.0, .16, .34, .04))
    for x in (-.36, -.22, -.08, .08, .22, .36):
        for z in (1.10, 1.23):
            g.them("chrome", *tien([(.055, -1.105), (.055, -1.092), (.047, -1.090)], 12, "y", (x, 0, z))), g.them("trang", *tien([(.046, -1.095), (0, -1.095)], 12, "y", (x, 0, z)))
    for x in (-.26, .26):
        g.them("nhua", *ong([(x, -1.10, 1.03), (x, -.93, 1.03)], .014, 6)), g.them("nhua", *ong([(x - .13, -.92, 1.10), (x - .12, -.92, 1.02), (x + .12, -.92, 1.02), (x + .13, -.92, 1.10)], .014, 6))
    s = lambda y, h: np.interp(y, [-3.0, -1.4, .8, 4.3], [.94, .90, .92, 1.16]) + h
    lim = lambda y: np.interp(y, [.7, 1.8, 3.2, 4.3], [.61, .46, .24, .10])  # chỉ sơn thân, chừa thanh chống và cánh đuôi
    than_ = [lambda x, y, z, *_: x - lim(y), lambda x, y, z, *_: -x - lim(y)]
    nhuom(g, dai(lambda y: s(y, -.09), lambda y: s(y, .04), -3.1, 4.4) + than_, "son-xanh-dam"), nhuom(g, dai(lambda y: s(y, .06), lambda y: s(y, .085), -3.1, 4.4) + than_, "son-vang")
    nhuom(g, [lambda x, y, z, *_: 1.95 - z + 0 * x, lambda x, y, z, *_: 3.4 - y, lambda x, y, z, *_: z - 2.25], "son-xanh-dam")
    d = Dan(g)
    for p in ("trai", "phai"):
        d.chu("chu-xanh", "VN-LV26", (1.62, 1.16), .13, p, .75, nghieng_=0)
        d.chu("chu-trang", "CÁNH CÒ", (-2.15, .885), .075, p)
    d.chu("chu-xanh", "VN-LV26", (3.6, -.28), .42, "tren", 2.0, nghieng_=180)
    for q, u in ((1, "den-quay-do"), (-1, "den-luc")):
        den_nho(g, u, q * 5.57, -.55, 1.92, .035)
    den_nho(g, "den-quay-do", 0, 4.22, 2.53, .04, 1)
    P, t, N = tien([(.075, -.96), (.075, -.93), (0, -.93)][::-1], 16, "y")
    for x in (1.9, 2.12):
        g.hai_ben("den-trang", *tien([(0, -1.030), (.045, -1.028), (.07, -1.0)], 14, "y", (x, 0, 1.835)))
    g.them("thep", *ong([(.24, -2.40, .56), (.26, -2.32, .42), (.26, -2.2, .38)], .03, 10)), g.them("nhom", *ong([(-1.7, -.95, 1.72), (-1.7, -1.0, 1.66), (-1.7, -1.25, 1.66)], .010, 6))
    g.them("nhua", *ong([(0, .75, 1.80), (0, .95, 2.05)], .006, 5))
    than = g.ra("may-bay", vl)
    q = Gom()
    la_quat(q, 1.05, .20, 2, "nhua", "son-vang", .55, .10, "y")
    q.them("chrome", *tien([(0, -.36), (.05, -.34), (.12, -.24), (.165, -.08), (.175, .07), (0, .07)], 24, "y"))
    return [than, vat_con(q, "canh-quat-mui", vl, (0, -2.98, 1.0 - .06), than)]


BAY = "may-bay/may-bay/"
MAU_XE = {
    BAY + "truc-thang": (truc_thang, {"game": True, "goc": ((-40, 10), (140, 18)), "xa": .72, "nhe": {"han": 6000, "o_mau": "son-cam", "bo_vat": ("canh-quat",)}}),
    BAY + "may-bay": (may_bay, {"game": True, "goc": ((-38, 14), (145, 22)), "xa": .75, "nhe": {"han": 6000, "o_mau": "son-trang", "bo_vat": ("canh-quat",)}}),
}
