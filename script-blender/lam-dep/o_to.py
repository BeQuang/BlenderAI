"""Ô tô gia đình kiểu mới: thân cong thật, khe cửa thật, đèn có lòng, mâm nan, nội thất. Kiểu dáng tự nghĩ, không theo xe có thật."""
import bpy
import numpy as np
from khoi_mem import (Gom, cat, cau, chuan, cong, da_giac, doi_xung, ep, giam, giao, gon, hop, hop_bo, hop_lai, huong, luoi, me_vien, nghieng, ong, que, tien, tru, vien)

BANH = {"truoc": -1.33, "sau": 1.32}  # vị trí trục bánh theo chiều dài
R_BANH, X_BANH, HOC = .335, .775, .385
KHE = .0055

# ----- các đường dáng xe: y từ mũi (-) ra đuôi (+) -----
VAI = cong([(-2.2, .70), (-2.0, .795), (-1.7, .85), (-1.0, .885), (0, .895), (1.0, .895), (1.6, .87), (2.0, .815), (2.2, .75)], .12)
LEN = cong([(-2.2, -.05), (-1.0, -.015), (0, .0), (1.2, .035), (2.2, .055)], .2)  # đường gân vai cao dần về sau
HONG = cong([(.1, -.085), (.22, -.045), (.34, -.014), (.46, -.022), (.60, -.020), (.70, -.004), (.745, .0), (.80, -.012), (.92, -.036), (1.05, -.075)], .013)
CAPO = cong([(-2.2, .70), (-2.05, .765), (-1.8, .85), (-1.4, .925), (-.95, .985), (-.5, 1.01), (.5, 1.015), (1.6, 1.045), (2.2, 1.05)], .10)
MUI = cong([(.1, -1.93), (.22, -2.03), (.36, -2.105), (.52, -2.125), (.66, -2.115), (.78, -2.06), (.9, -1.95)], .03)
DUOI = cong([(.1, 1.93), (.22, 2.02), (.36, 2.10), (.54, 2.12), (.60, 2.095), (.80, 2.09), (.95, 2.05), (1.08, 2.0)], .025)
KINH_T = cong([(.85, -1.13), (.98, -.93), (1.2, -.60), (1.4, -.27), (1.5, -.08), (1.6, .13)], .05)
KINH_S = cong([(.85, 2.06), (1.0, 2.01), (1.2, 1.90), (1.4, 1.73), (1.5, 1.62), (1.6, 1.48)], .05)
NOC = cong([(-.6, 1.44), (-.2, 1.515), (.2, 1.555), (.7, 1.56), (1.2, 1.535), (1.7, 1.475), (2.1, 1.40)], .12)
SUON = cong([(.85, .845), (1.0, .80), (1.2, .742), (1.4, .672), (1.6, .59)], .05)
THUON = cong([(-1.0, -.03), (-.3, 0), (.6, 0), (1.2, -.02), (1.9, -.075)], .15)
GAM = cong([(-2.2, .25), (-1.8, .19), (0, .175), (1.7, .2), (2.2, .29)], .1)


def than(P, vo=0.0):
    """Thân xe. vo > 0: vỏ trong, lùi vào từng ấy mét."""
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
    rt = np.hypot(y - BANH["truoc"], z - R_BANH)
    rs = np.hypot(y - BANH["sau"], z - R_BANH)
    r = np.minimum(rt, rs)
    # vè bánh hơi phồng
    phong = .020 * np.exp(-((r - .43) / .075) ** 2) * np.clip((z - .12) / .2, 0, 1)
    hong = x - (VAI(y) + HONG(z - LEN(y)) + phong)
    tren = (z - (CAPO(y) - .10 * x * x)) * .98
    # hai gân nổi trên nắp ca-pô
    gan = .009 * np.exp(-((x - (.40 - .10 * (y + 2))) / .035) ** 2) * np.clip((-1.0 - y) / .25, 0, 1) * np.clip((y + 1.98) / .25, 0, 1)
    tren = tren - gan
    mui = (MUI(z) + .20 * x * x + .22 * x ** 6 - y) * .97
    duoi = (y - (DUOI(z) - .13 * x * x - .16 * x ** 6)) * .97
    gam = GAM(y) - z
    duoi_than = giao(giao(giao(hong, tren, .05), giao(mui, duoi, .02), .16), gam, .05)
    ca = giao(x - (SUON(z) + THUON(y)), (z - (NOC(y) - .075 * x * x)) * .98, .13)
    ca = giao(ca, (KINH_T(z) + .22 * x * x - y) * .57, .055)
    ca = giao(ca, (y - (KINH_S(z) - .16 * x * x)) * .88, .10)
    ca = giao(ca, .8 - z, .02)
    f = hop_lai(duoi_than, ca, .035) + vo
    # hốc bánh
    hoc = giao(r - HOC - (.003 if vo else 0), .52 - x, .02)
    return tru(f, hoc, .014)


# ----- đường cắt tấm, nhìn ngang (y, z), nhìn trước hoặc sau (x, z), nhìn trên (x, y) -----
def hang_kinh(y, z, lui=0.0):
    tren = [(t, NOC(t) - .105) for t in (1.62, 1.35, 1.0, .6, .2, -.05)]
    d = [(-.70, 1.022), (.2, 1.03), (1.0, 1.045), (1.60, 1.075), (1.74, 1.16)]
    return da_giac(y, z, d + tren + [(-.20, 1.375), (-.45, 1.225)], .022) + lui


def cung(tam, r, a0, a1, n=9):
    return [(tam + r * np.cos(t), R_BANH + r * np.sin(t)) for t in np.radians(np.linspace(a0, a1, n))]


CUA_T = [(-.80, .30), (.285, .30), (.285, 1.2), (-.66, 1.2), (-.80, .93)]
CUA_S = [(.285, .30), (.86, .30), *cung(BANH["sau"], .475, 178, 112, 8), (1.20, .90), (1.25, 1.2), (.285, 1.2)]
DEN_T = [(.415, .665), (.80, .705), (.80, .80), (.62, .795), (.40, .728)]
DEN_S = [(.40, .845), (.70, .80), (.90, .845), (.90, .985), (.80, .955), (.62, .905), (.40, .885)]
LUOI_T = [(-.60, .300), (.60, .300), (.67, .37), (.56, .485), (-.56, .485), (-.67, .37)]


def dung(tc=1.0):
    """Trả về (thân, bánh) đã gom theo vật liệu. tc: tỉ lệ số tam giác."""
    g = Gom()
    P, T = luoi(than, (-.02, -2.26, .1), (1.0, 2.26, 1.62), .011)
    P, T = cat(P, T, -P[:, 0])
    P[np.abs(P[:, 0]) < 1e-6, 0] = 0
    P = ep(than, P, 2, True)
    # bỏ mặt bên trong hốc bánh, phần đó dựng riêng bằng nhựa đen
    X, Y, Z = P.T
    r = np.minimum(np.hypot(Y - BANH["truoc"], Z - R_BANH), np.hypot(Y - BANH["sau"], Z - R_BANH))

    def tam(vl, P, T, con, mep=.012, bo=.0018):
        """Đưa một tấm vỏ vào mô hình: giảm lưới, ép lại lên mặt cong, đối xứng, gập mép."""
        P, T = doi_xung(P, T)
        P, T = giam(P, T, int(con * tc))
        P = ep(than, P, 2)
        N = chuan(huong(than, P))
        if mep:
            P, T, N = me_vien(P, T, N, mep, bo)
        g.them(vl, P, T, N)
        return P, T, N

    con_lai = [P, T]

    def tach(ham, khe=KHE):
        """Tách vùng ham < 0 khỏi thân, chừa khe hở."""
        s = ham(*con_lai[0].T)
        trong = cat(*con_lai, s + khe / 2)
        con_lai[0], con_lai[1] = cat(*con_lai, khe / 2 - s)
        return trong

    v = lambda dk, s: np.where(dk, s, 1.0)  # chỉ cắt ở phía dk
    # kính
    kinh_lai = lambda x, y, z: np.maximum(v(y < .3, da_giac(x, z, [(-.60, 1.015), (.60, 1.015), (.672, 1.04), (.638, 1.2), (.575, 1.36), (.50, 1.478), (-.5, 1.478)], .03)), -1.0)
    kinh_hau = lambda x, y, z: v(y > 1.35, da_giac(x, z, [(-.5, 1.115), (.58, 1.115), (.60, 1.16), (.525, 1.385), (.49, 1.41), (-.5, 1.41)], .035))
    tam("kinh", *tach(kinh_lai), 500, .004)
    tam("kinh", *tach(kinh_hau), 400, .004)
    ben = lambda x, y, z: (x > .4) & (z > .95)
    cua_kinh = [(-.9, .245), (.325, 1.075), (1.115, 1.8)]
    for a, b in cua_kinh:
        tam("kinh", *tach(lambda x, y, z: v(ben(x, y, z), np.maximum(hang_kinh(y, z, .020), np.maximum(a - y, y - b)))), 300, .004)
    tam("den-bong", *tach(lambda x, y, z: v(ben(x, y, z), hang_kinh(y, z)), .002), 1300, .006)
    # đèn, lưới gió
    den_t = tach(lambda x, y, z: v(y < -1.45, da_giac(x, z, DEN_T, .022)))
    den_s = tach(lambda x, y, z: v(y > 1.55, giao(da_giac(x, z, DEN_S, .02), (1.79 + .55 * (z - .9) - y) * .85, .02)))
    luoi_t = tach(lambda x, y, z: v(y < -1.6, da_giac(x, z, LUOI_T, .03)), .003)
    tam("kinh-den", *den_t, 700, .02)
    tam("den-do", *den_s, 700, .012)
    thanh = tach(lambda x, y, z: v(y < -1.6, da_giac(x, z, [(-.4, .688), (.385, .688), (.375, .728), (-.4, .728)], .01)), .003)
    tam("den-bong", *thanh, 260, .008)
    tach(lambda x, y, z: v(y < -1.45, da_giac(x, z, [(.735, .36), (.80, .38), (.775, .60), (.735, .585)], .012)), .003)
    tam("nhua", *tach(lambda x, y, z: v((y > -1.05) & (y < -.6) & (z > .9), np.maximum(np.maximum(-.945 + .24 * x * x - y, z - 1.013 ), x - .66)), .004), 260, .006)
    # tấm nhựa đen chạy quanh gầm
    nhua = tach(lambda x, y, z: z - (.245 + .055 * np.clip((np.abs(y) - 1.75) / .3, 0, 1) ** 2), .003)
    # nắp, cửa, cản
    mui_capo = lambda x: -1.955 + .30 * x * x + .5 * x ** 6
    tam("mau", *tach(lambda x, y, z: v((z > .70) & (y < -.5), np.maximum(np.maximum(np.maximum(mui_capo(x) - y, x - (.715 + .02 * (y + 1.2))), y + .945 - .24 * x * x), -1.0))), 1700)
    can_t = lambda x, y, z: v(y < -1.45, np.maximum(z - .672, y + 1.70))
    can_s = lambda x, y, z: v(y > 1.5, np.maximum(z - .565, 1.73 - y))
    tam("mau", *tach(lambda x, y, z: v(y > 1.3, da_giac(x, z, [(-.5, .565 + KHE), (.60, .565 + KHE), (.655, .66), (.655, .97), (.665, 1.09), (.56, 1.41), (.47, 1.466), (-.5, 1.466)], .03))), 1500)
    tam("mau", *tach(can_t), 1700)
    tam("mau", *tach(can_s), 1300)
    tam("mau", *tach(lambda x, y, z: v((x > .5), da_giac(y, z, CUA_T, .035))), 1500)
    tam("mau", *tach(lambda x, y, z: v((x > .5), da_giac(y, z, CUA_S, .035))), 1300)
    # phần thân còn lại, bỏ mặt trong hốc bánh
    P, T = con_lai
    r = np.minimum(np.hypot(P[:, 1] - BANH["truoc"], P[:, 2] - R_BANH), np.hypot(P[:, 1] - BANH["sau"], P[:, 2] - R_BANH))
    tam("mau", *cat(P, T, HOC + .0012 - r), 5600)
    tam("nhua", *nhua, 1300, 0)
    vo_trong(g, tc)
    long_den(g, den_t, den_s)
    chi_tiet(g)
    noi_that(g)
    kep_phanh(g)
    return g


# ----- tìm điểm trên vỏ xe -----
def _do(tao, a, b):
    """Đi từ a tới b, trả về chỗ chạm vỏ đầu tiên của từng tia."""
    t = np.linspace(a, b, 260)
    F = np.stack([than(tao(np.full(len(tao(a)), q))) for q in t])
    i = np.argmax(F < 0, axis=0)
    lo, hi = t[np.maximum(i - 1, 0)], t[i]
    for _ in range(18):
        m = (lo + hi) / 2
        am = than(tao(m)) < 0
        lo, hi = np.where(am, lo, m), np.where(am, m, hi)
    return tao(hi)


def cham_y(X, Z, phia=-1, day=0.0, toi=.9):
    """Điểm trên mũi xe (phia = -1) hoặc đuôi xe (1) tại (x, z), nhô ra `day`."""
    X, Z = np.broadcast_arrays(np.asarray(X, float), np.asarray(Z, float))
    P = _do(lambda t: np.c_[X, np.broadcast_to(t, X.shape), Z], 2.4 * phia, toi * phia)
    return P + chuan(huong(than, P)) * day


def cham_x(Y, Z, day=0.0):
    Y, Z = np.broadcast_arrays(np.asarray(Y, float), np.asarray(Z, float))
    P = _do(lambda t: np.c_[np.broadcast_to(t, Y.shape), Y, Z], 1.1, .3)
    return P + chuan(huong(than, P)) * day


def cham_z(X, Y, day=0.0):
    X, Y = np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float))
    P = _do(lambda t: np.c_[X, Y, np.broadcast_to(t, X.shape)], 1.75, .6)
    return P + chuan(huong(than, P)) * day


def tem(g, vl, cham, x0, x1, z0, z1, nx=8, nz=4, day=.0015, tron=False, lat=False):
    """Dán ảnh ôm theo vỏ xe. tron: cắt hình tròn."""
    if tron:
        k = 24
        a = np.arange(k) * 2 * np.pi / k
        q = np.vstack([[[0, 0]], np.c_[np.cos(a), np.sin(a)] * .55, np.c_[np.cos(a), np.sin(a)]])
        T = [[0, 1 + i, 1 + (i + 1) % k] for i in range(k)]
        for i in range(k):
            j = (i + 1) % k
            T += [[1 + i, 1 + k + i, 1 + k + j], [1 + i, 1 + k + j, 1 + j]]
        q = q / 2 + .5
    else:
        u, w = np.meshgrid(np.linspace(0, 1, nx + 1), np.linspace(0, 1, nz + 1), indexing="ij")
        q = np.c_[u.ravel(), w.ravel()]
        T = [t for i in range(nx) for j in range(nz) for a in [i * (nz + 1) + j] for t in ([a, a + nz + 1, a + nz + 2], [a, a + nz + 2, a + 1])]
    P = cham(x0 + (x1 - x0) * q[:, 0], z0 + (z1 - z0) * q[:, 1], day=day)
    T = np.array(T)
    N = chuan(huong(than, P))
    if (np.cross(P[T[0, 1]] - P[T[0, 0]], P[T[0, 2]] - P[T[0, 0]]) @ N[T[0, 0]]) < 0:
        T = T[:, ::-1]
    g.them(vl, P, T, N, np.c_[1 - q[:, 0], q[:, 1]] if lat else q)


# ----- bên trong vỏ -----
def vo_trong(g, tc):
    f = lambda P: than(P, .017)
    P, T = luoi(f, (-.03, -2.2, .1), (1.0, 2.2, 1.62), .024)
    P, T = cat(P, T, -P[:, 0])
    P[np.abs(P[:, 0]) < 1e-6, 0] = 0
    for lo in (lambda x, y, z: np.where((y < .3) & (z > .97), da_giac(x, z, [(-.60, 1.0), (.62, 1.0), (.685, 1.03), (.58, 1.36), (.50, 1.485), (-.5, 1.485)]), 1.0),
               lambda x, y, z: np.where((y > 1.3) & (z > .97), da_giac(x, z, [(-.5, 1.10), (.60, 1.10), (.54, 1.385), (.49, 1.42), (-.5, 1.42)]), 1.0),
               lambda x, y, z: np.where((x > .4) & (z > .97), np.maximum(hang_kinh(y, z, .012), .05 - np.minimum(np.abs(y - .285), np.abs(y - 1.095)) - .012), 1.0)):
        P, T = cat(P, T, -lo(*P.T))
    P, T = giam(*doi_xung(P, T), int(3200 * tc))
    P = ep(f, P)
    g.them("trong", P, T, chuan(huong(f, P)))


def long_den(g, den_t, den_s):
    for (P, T), sau, con, vl in ((den_t, .045, 260, "long-den"), (den_s, .030, 220, "long-den")):
        P, T = giam(P, T, con)
        N = chuan(huong(than, P))
        E = vien(T)
        Q = P - N * sau
        n = len(P)
        g.hai_ben(vl, np.vstack([P - N * .004, Q]), np.vstack([T + n, np.c_[E[:, 0], E[:, 0] + n, E[:, 1] + n], np.c_[E[:, 0], E[:, 1] + n, E[:, 1]]]), np.vstack([N, N]))
    # dải đèn ngày: chạy dọc mép dưới rồi hất lên như đuôi diều
    X = np.array([.425, .47, .54, .62, .70, .765, .782])
    Z = np.array([.692, .686, .690, .698, .708, .722, .760])
    g.hai_ben("den-trang", *ong(cham_y(X, Z, day=-.012), .0075, 6))
    for x, z in ((.56, .748), (.655, .757)):
        c = cham_y([x], [z], day=-.026)[0]
        n = chuan(huong(than, c[None]))[0] * .35 + np.array([0, -1, 0]) * .65
        P, T, N = tien([(.0275, -.02), (.0275, .004), (.024, .007), (.023, .004)], 18, "y")
        g.hai_ben("bac", P * [1, -1, 1] + c, T[:, ::-1], N * [1, -1, 1])
        P, T, N = tien([(0, .013), (.008, .0125), (.016, .0095), (.0225, .003)], 18, "y")
        g.hai_ben("den-trang", P * [1, -1, 1] + c, T, N * [1, -1, 1])
    X = np.array([.42, .52, .62, .72, .80])
    for dz, r in ((.0, .007), (.045, .005)):
        Z = np.interp(X, [.42, .62, .70, .80], [.857, .835, .832, .868]) + dz * np.interp(X, [.42, .8], [.45, 1.5])
        g.hai_ben("den-hau", *ong(cham_y(X, Z, 1, -.012), r, 6))


def chi_tiet(g):
    # lưới gió: nan ngang lùi sau miệng gió
    for z in (.325, .362, .399, .436):
        X = np.linspace(-.63, .63, 15)
        g.them("den-bong", *ong(cham_y(X, np.full(15, z), day=-.020), .0085, 6, det=(1, .75)))
    X = np.linspace(-.56, .56, 15)
    g.them("chrome", *ong(cham_y(X, np.full(15, .4895), day=.001), .0045, 6))
    # nẹp dưới kính
    Y = np.linspace(-.665, 1.66, 26)
    Z = np.interp(Y, [-.70, .2, 1.0, 1.60, 1.74], [1.022, 1.03, 1.045, 1.075, 1.16]) - .004
    g.hai_ben("chrome", *ong(cham_x(Y, Z, .001), .0055, 6))
    # tay nắm cửa: hốc tối và thanh nổi
    for y in (.165, 1.02):
        z = .845 + LEN(y) - .01
        Y = np.linspace(y - .095, y + .095, 9)
        P = cham_x(Y, np.full(9, z), .017)
        P[[0, -1]] = cham_x(Y[[0, -1]], np.full(2, z), .002)
        P[[1, -2]] = cham_x(Y[[1, -2]], np.full(2, z), .013)
        g.hai_ben("mau", *ong(P, .0125, 8, det=(.62, 1)))
        a = np.linspace(0, 2 * np.pi, 15)[:-1]
        V = np.vstack([cham_x([y], [z - .004], .0012), cham_x(y + .058 * np.cos(a), z - .006 + .021 * np.sin(a), .0012)])
        T = np.array([[0, 1 + i, 1 + (i + 1) % 14] for i in range(14)])
        g.hai_ben("nhua", V, T, np.tile([1., 0, 0], (15, 1)))
    # gương chiếu hậu
    tam_g = np.array([.985, -.60, 1.075])

    def guong(P):
        Q = P - tam_g
        a = np.radians(12)
        q = np.c_[Q[:, 0] * np.cos(a) + Q[:, 1] * np.sin(a), -Q[:, 0] * np.sin(a) + Q[:, 1] * np.cos(a), Q[:, 2]]
        return giao(((np.abs(q - [0, .035, 0]) / [.112, .098, .074]) ** 2.9).sum(1) ** (1 / 2.9) * .08 - .08, q[:, 1] - .035, .012)
    g.mem("mau", guong, tam_g - .16, tam_g + .16, .007, 420, True)
    P, T, N = tien([(0, 0), (.5, 0), (.93, 0), (1, -.02)], 20, "y")
    P, N = nghieng(P * [.1, .1, .064] + [0, .0375, 0], N, 12, "z")
    g.hai_ben("guong", P + tam_g, T, N)
    g.hai_ben("den-bong", *ong([(.80, -.60, 1.015), (.86, -.605, 1.02), (.93, -.60, 1.03)], [.028, .022, .024], 8, det=(1.2, .7)))
    # gạt mưa
    for a, b in (((-.52, -.80), (.02, -.64)), ((.10, -.90), (.60, -.70))):
        X = np.linspace(a[0], b[0], 7)
        z = np.linspace(1.026, 1.085, 7)
        g.them("nhua", *ong(cham_y(X, z, day=.010, toi=0), .0065, 5, det=(1, 1.3)))
        p = cham_y([a[0] + .02], [1.018], day=.006, toi=0)[0]
        g.them("nhua", *ong([p, cham_y([X[3]], [z[3]], day=.020, toi=0)[0]], [.010, .006], 6))
    # vây ăng ten
    vay = lambda P: giao(cau(P, (0, 1.38, 1.505), (.030, .115, .068)), (P[:, 1] - 1.45), .01)
    g.mem("mau", vay, (-.05, 1.24, 1.49), (.05, 1.5, 1.6), .006, 160)
    # biển số, ốp biển
    for phia, z, y in ((-1, .575, None), (1, .70, None)):
        c = cham_y([0], [z], phia)[0]
        w, h = .235, .055
        P, T, N = hop_bo(0, 0, 0, 2 * w + .02, .012, 2 * h + .016, .004)
        g.them("nhua", P + [0, c[1] + phia * .008, z - h - .008], T, N)
        q = np.array([(-w, 0, -h), (w, 0, -h), (w, 0, h), (-w, 0, h)]) + [0, c[1] + phia * .0148, z]
        uv = np.array([(0, 0), (1, 0), (1, 1), (0, 1)], float)
        if phia > 0:
            uv[:, 0] = 1 - uv[:, 0]
        g.them("bien-so", q, [[0, 1, 2], [0, 2, 3]] if phia < 0 else [[2, 1, 0], [3, 2, 0]], np.tile([0., phia, 0], (4, 1)), uv)
    # phản quang và khe thoát gió ở cản sau
    X = np.linspace(.50, .76, 6)
    g.hai_ben("den-do", *ong(cham_y(X, np.full(6, .40), 1, .001), .011, 6, det=(.6, 1)))
    X = np.linspace(-.52, .52, 11)
    g.them("nhua", *ong(cham_y(X, np.full(11, .33), 1, -.004), .035, 8, det=(.3, 1)))
    g.them("den-do", *ong(cham_y(np.linspace(-.16, .16, 5), np.full(5, 1.445), 1, .001), .008, 6, det=(.6, 1)))
    # huy hiệu
    sau = lambda X, Z, day: cham_y(X, Z, 1, day)
    c = cham_y([0], [.712])[0]
    n = chuan(huong(than, c[None]))[0]
    do = np.degrees(np.arctan2(n[2], -n[1])) * -1
    c = c + n * .004
    P, T, N = tien([(.062, -.03), (.062, .006), (.058, .010), (.054, .010)], 28, "y")
    P, N = nghieng(P * [1, -1, 1], N * [1, -1, 1], do, "x")
    g.them("chrome", P + c, T[:, ::-1], N)
    a = np.arange(28) * 2 * np.pi / 28
    V = np.vstack([[[0, -.0125, 0]], np.c_[.0545 * np.cos(a), np.full(28, -.010), .0545 * np.sin(a)]])
    V, M = nghieng(V, np.tile([0., -1, 0], (29, 1)), do, "x")
    V = V + c
    g.them("huy-hieu", V, [[0, 1 + i, 1 + (i + 1) % 28] for i in range(28)], M, np.vstack([[[.5, .5]], np.c_[np.cos(a), np.sin(a)] * .49 + .5]))
    tem(g, "huy-hieu", sau, .052, -.052, .888, .992, tron=True, day=.004)
    tem(g, "ten-hang", sau, -.27, -.61, .655, .74, day=.002)


def noi_that(g):
    def ghe(cx, cy, w):
        def h(P):
            q = P - [cx, cy, 0]
            dem = hop(q, (0, 0, .47), (w, .25, .085), .06)
            ta = np.radians(17)
            y, z = q[:, 1] - .23, q[:, 2] - .47
            r = np.c_[q[:, 0], y * np.cos(ta) - z * np.sin(ta), y * np.sin(ta) + z * np.cos(ta)]
            lung = hop(r, (0, 0, .28), (w * .96, .060, .33), .055)
            ranh = .012 * np.exp(-((np.abs(q[:, 0]) - w * .55) / .018) ** 2)
            return hop_lai(dem, lung, .05) + ranh
        return h
    for x in (-.37, .37):
        g.mem("ghe", ghe(x, -.12, .235), (x - .28, -.45, .34), (x + .28, .5, 1.2), .016, 620)
        P, T, N = hop_bo(x, .355, 1.075, .25, .09, .17, .035)
        g.them("ghe", P, T, N)
        g.them("chrome", *ong([(x - .05, .325, 1.0), (x - .05, .35, 1.09)], .006, 5)), g.them("chrome", *ong([(x + .05, .325, 1.0), (x + .05, .35, 1.09)], .006, 5))
    g.mem("ghe", ghe(0, .86, .60), (-.64, .55, .34), (.64, 1.5, 1.2), .022, 700)
    for x in (-.38, .38):
        g.them("ghe", *hop_bo(x, 1.325, 1.06, .24, .08, .13, .03))
    tap_lo = lambda P: giao(giao(hop(P, (0, -.80, .82), (.74, .24, .16), .05), P[:, 2] - (.985 - .25 * (P[:, 1] + .62)), .03), than(P, .02), .01)
    g.mem("trong", tap_lo, (-.8, -1.08, .62), (.8, -.5, 1.05), .02, 700)
    g.them("trong", *hop_bo(0, -.18, .30, .20, .95, .27, .03))
    g.them("den-bong", *nghieng_hop(hop_bo(0, -.565, .93, .27, .018, .15, .008), -14, (0, -.565, .93)))
    c, a = np.array([-.37, -.42, .90]), np.linspace(0, 2 * np.pi, 21)[:-1]
    V = np.c_[.185 * np.cos(a), .185 * np.sin(a) * np.sin(np.radians(24)), .185 * np.sin(a) * np.cos(np.radians(24))] + c
    g.them("trong", *ong(V, .0145, 7, kin=True, len_=(0, 1, 0)))
    P, T, N = hop_bo(-.37, -.425, .865, .13, .045, .08, .02)
    g.them("trong", P, T, N)
    for s in (-1, 1):
        g.them("trong", *ong([(-.37 + .05 * s, -.425, .90), (-.37 + .18 * s, -.42, .90)], .013, 6))
    g.them("trong", *ong([(-.37, -.43, .90), (-.37, -.62, .86)], .03, 8))


def nghieng_hop(q, do, tam):
    P, T, N = q
    P, N = nghieng(P, N, do, "x", tam)
    return P, T, N


# ----- bánh xe -----
def banh():
    """Một bánh, trục theo x, mặt ngoài ở phía +x. Tâm ở gốc."""
    g = Gom()
    w = .1025
    lop = [(.222, -w * .80), (.236, -w * .97), (.275, -w), (.312, -w * .93), (.329, -w * .74)]
    for a in (-.45, 0, .45):
        t = a * w
        lop += [(.3345, t - .006), (.3275, t - .004), (.3275, t + .004), (.3345, t + .006)]
    lop += [(.329, w * .74), (.312, w * .93), (.290, w * .985), (.287, w * .97), (.275, w), (.236, w * .97), (.222, w * .80)]
    g.them("lop", *tien(lop, 40, "x", gay=35))
    g.them("mam", *tien([(.228, w * .80), (.231, w * .86), (.224, w * .90), (.214, w * .80), (.207, w * .45), (.200, -.03), (.206, -w * .8), (.228, -w * .84)], 36, "x", gay=60))

    def nan(P):
        t, r, a = P[:, 0], np.hypot(P[:, 1], P[:, 2]), np.arctan2(P[:, 2], P[:, 1])
        b = np.abs((a + np.pi / 5) % (2 * np.pi / 5) - np.pi / 5)
        u, v = r * np.cos(b), r * np.sin(b)
        d = np.array([.150, .040])
        q = np.clip(((u - .055) * d[0] + (v - .010) * d[1]) / (d @ d), 0, 1)
        can = np.hypot(u - .055 - q * d[0], v - .010 - q * d[1]) - (.0165 - .005 * q)
        s = hop_lai(hop_lai(can, r - .052, .025), np.abs(r - .211) - .008, .016)
        mat = .060 + .018 * np.clip(r / .2, 0, 1) ** 2 - .012 * np.exp(-(r / .035) ** 2)
        return giao(s, np.abs(t - mat + .011) - .011, .010)
    g.mem("mam", nan, (.02, -.23, -.23), (.10, .23, .23), .0045, 1500)
    g.them("chrome", *tien([(.0, .064), (.024, .063), (.028, .058)], 20, "x"))
    for i in range(5):
        a = 2 * np.pi * (i + .5) / 5
        g.them("chrome", *tien([(0, .060), (.0065, .059), (.0075, .045)], 7, "x", (0, .040 * np.cos(a), .040 * np.sin(a))))
    g.them("bac", *tien([(.05, .035), (.075, .030), (.078, .022), (.158, .022), (.160, .018), (.160, .006), (.158, .002), (.05, .002)], 32, "x", gay=60))
    return g


def lap(g_than, vat_lieu):
    """Ghép thành các vật trong Blender: thân và bốn bánh rời để game cho lăn được."""
    than_ = g_than.ra("than", vat_lieu)
    mau_ = banh().ra("banh", vat_lieu)
    vat = [than_]
    for ten, x, y in (("banh-truoc-trai", 1, "truoc"), ("banh-truoc-phai", -1, "truoc"), ("banh-sau-trai", 1, "sau"), ("banh-sau-phai", -1, "sau")):
        o = mau_ if not len(vat) > 1 else mau_.copy()
        if o is not mau_:
            bpy.context.scene.collection.objects.link(o)
        o.name = ten
        o.location = (X_BANH * x, BANH[y], R_BANH)
        o.rotation_euler = (0, 0, 0 if x > 0 else np.pi)
        o.parent = than_
        vat.append(o)
    return vat


def kep(P):
    """Kẹp phanh, đứng yên khi bánh lăn nên gắn vào thân."""
    vong = giao(np.abs(np.hypot(P[:, 1], P[:, 2]) - .150) - .030, np.abs(np.arctan2(P[:, 2], P[:, 1]) - .35) * .14 - .062, .012)
    return giao(hop(P, (.012, 0, 0), (.036, .2, .2), .008), vong, .008)


def kep_phanh(g):
    for ten in BANH:
        g.mem("nhan", lambda P, y=BANH[ten]: kep(np.c_[P[:, 0] - X_BANH, P[:, 1] - y, P[:, 2] - R_BANH]), (X_BANH - .04, BANH[ten] - .2, R_BANH - .2), (X_BANH + .06, BANH[ten] + .2, R_BANH + .2), .006, 160, True)
