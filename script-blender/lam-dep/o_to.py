"""Ô tô gia đình kiểu mới: thân cong thật, khe cửa thật, đèn có lòng, mâm nan, nội thất. Kiểu dáng tự nghĩ, không theo xe có thật."""
import bpy
import numpy as np
from khoi_mem import (Gom, cat, cau, chuan, da_giac, doi_xung, ep, giam, giao, hop, hop_bo, hop_lai, huong, luoi, me_vien, nghieng, ong, tien, tru, vien)

KHE = .0055
D = None  # dáng xe đang dựng, xem dang_xe.py


def than(P, vo=0.0):
    """Thân xe. vo > 0: vỏ trong, lùi vào từng ấy mét."""
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
    rt = np.hypot(y - D.BANH["truoc"], z - D.R_BANH)
    rs = np.hypot(y - D.BANH["sau"], z - D.R_BANH)
    r = np.minimum(rt, rs)
    # vè bánh hơi phồng
    phong = D.phong * np.exp(-((r - D.HOC - .045) / .075) ** 2) * np.clip((z - .12) / .2, 0, 1)
    hong = x - (D.VAI(y) + D.HONG(z - D.LEN(y)) + phong)
    tren = (z - (D.CAPO(y) - .10 * x * x)) * .98
    # hai gân nổi trên nắp ca-pô
    y0, y1 = D.gan
    tren = tren - .009 * np.exp(-((x - (.40 - .10 * (y - y0))) / .035) ** 2) * np.clip((y1 - y) / .25, 0, 1) * np.clip((y - y0) / .25, 0, 1)
    mui = (D.MUI(z) + D.cong_mui * x * x + .22 * x ** 6 - y) * .97
    duoi = (y - (D.DUOI(z) - .13 * x * x - .16 * x ** 6)) * .97
    gam = D.GAM(y) - z
    duoi_than = giao(giao(giao(hong, tren, D.bo_vai), giao(mui, duoi, .02), .16), gam, .05)
    ca = giao(x - (D.SUON(z) + D.THUON(y)), (z - (D.NOC(y) - .075 * x * x)) * .98, .13)
    ca = giao(ca, (D.KINH_T(z) + .22 * x * x - y) * .57, .055)
    ca = giao(ca, (y - (D.KINH_S(z) - .16 * x * x)) * .88, .10)
    ca = giao(ca, .8 - z, .02)
    f = (hop_lai(duoi_than, ca, .035) if D.co_mui else duoi_than)
    f = D.them(P, x, y, z, f) + vo
    # hốc bánh
    hoc = giao(r - D.HOC - (.003 if vo else 0), D.X_BANH - .255 - x, .02)
    return tru(f, hoc, .014)


# ----- đường cắt tấm, nhìn ngang (y, z), nhìn trước hoặc sau (x, z), nhìn trên (x, y) -----
def hang_kinh(y, z, lui=0.0):
    return da_giac(y, z, D.kinh_ben(), D.bo_kinh) + lui


def dung(dang, tc=1.0):
    """Trả về (thân, bánh) đã gom theo vật liệu. tc: tỉ lệ số tam giác."""
    global D
    D = dang
    g = Gom()
    P, T = luoi(than, (-.02, D.dai[0], .1), (1.06, D.dai[1], D.cao), D.o_luoi)
    P, T = cat(P, T, -P[:, 0])
    P[np.abs(P[:, 0]) < 1e-6, 0] = 0
    P = ep(than, P, 2, True)
    # bỏ mặt bên trong hốc bánh, phần đó dựng riêng bằng nhựa đen
    X, Y, Z = P.T
    r = np.minimum(np.hypot(Y - D.BANH["truoc"], Z - D.R_BANH), np.hypot(Y - D.BANH["sau"], Z - D.R_BANH))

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
    if D.co_mui:
        tam("kinh", *tach(lambda x, y, z: v(y < D.y_giua, da_giac(x, z, D.kinh_lai, .03))), 500, .004)
        tam("kinh", *tach(lambda x, y, z: v(y > D.y_kinh_hau, da_giac(x, z, D.kinh_hau, .035))), 400, .004)
        ben = lambda x, y, z: (x > .4) & (z > D.z_kinh)
        for a, b in D.o_kinh:
            tam("kinh", *tach(lambda x, y, z: v(ben(x, y, z), np.maximum(hang_kinh(y, z, .020), np.maximum(a - y, y - b)))), 300, .004)
        tam("den-bong", *tach(lambda x, y, z: v(ben(x, y, z), hang_kinh(y, z)), .002), 1300, .006)
    # đèn, lưới gió
    yt, ys = D.y_mui, D.y_duoi
    den_t = tach(lambda x, y, z: v(y < yt, da_giac(x, z, D.DEN_T, D.bo_den)))
    den_s = tach(lambda x, y, z: v(y > ys, giao(da_giac(x, z, D.DEN_S, .02), (D.den_s_cat(z) - y) * .85, .02)))
    for k in D.LUOI_T:
        tach(lambda x, y, z: v(y < yt, da_giac(x, z, k, .02)), .003)
    tam("kinh-den", *den_t, 700, .02)
    tam("den-do", *den_s, 700, .012)
    for k in D.op_den:  # ốp đen bóng nối hai đèn
        tam("den-bong", *tach(lambda x, y, z: v(y < yt, da_giac(x, z, k, .01)), .003), 260, .008)
    for k in D.op_nhua:
        tam("nhua", *tach(lambda x, y, z: v(y < yt, da_giac(x, z, k, .012)), .003), 260, .008)
    yc = D.y_capo  # mép sau nắp ca-pô
    if D.co_mui:
        tam("nhua", *tach(lambda x, y, z: v((y > yc - .105) & (y < yc + .345) & (z > D.z_capo - .1), np.maximum(np.maximum(yc + .24 * x * x - y, z - D.z_capo - .013), x - .66)), .004), 260, .006)
    # tấm nhựa đen chạy quanh gầm
    nhua = tach(lambda x, y, z: np.minimum(z - D.vien_gam(y), D.op_ve(x, y, z)), .003)
    # nắp, cửa, cản
    tam("son-nen", *tach(lambda x, y, z: v((z > D.z_can_t) & (y < yc + .6), np.maximum(np.maximum(D.capo_truoc(x) - y, x - (.715 + .02 * (y + 1.2))), y - yc - .24 * x * x))), 1700)
    if D.cop:
        tam("son-nen", *tach(lambda x, y, z: v(y > D.y_cop, da_giac(x, z, D.cop, .03))), 1500)
    tam("son-nen", *tach(lambda x, y, z: v(y < yt, np.maximum(z - D.z_can_t, y + D.y_can))), 1700)
    tam("son-nen", *tach(lambda x, y, z: v(y > ys, np.maximum(z - D.z_can_s, D.y_can - y))), 1300)
    for k in D.cua:
        tam("son-nen", *tach(lambda x, y, z: v((x > .5), da_giac(y, z, k, .035))), 1500)
    if D.vai_tu:  # mui bạt: phần trên vai xe là vải
        tam("vai-chinh", *tach(lambda x, y, z: v(y > D.vai_tu[0], D.vai_tu[1] - z)), 2600)
    # phần thân còn lại, bỏ mặt trong hốc bánh
    P, T = con_lai
    r = np.minimum(np.hypot(P[:, 1] - D.BANH["truoc"], P[:, 2] - D.R_BANH), np.hypot(P[:, 1] - D.BANH["sau"], P[:, 2] - D.R_BANH))
    tam("son-nen", *cat(P, T, D.HOC + .0012 - r), 5600)
    tam("nhua", *nhua, 1800, 0)
    vo_trong(g, tc)
    long_den(g, den_t, den_s)
    chi_tiet(g)
    D.rieng(g)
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
    P = _do(lambda t: np.c_[X, np.broadcast_to(t, X.shape), Z], 2.8 * phia, toi * phia)
    return P + chuan(huong(than, P)) * day


def cham_x(Y, Z, day=0.0):
    Y, Z = np.broadcast_arrays(np.asarray(Y, float), np.asarray(Z, float))
    P = _do(lambda t: np.c_[np.broadcast_to(t, Y.shape), Y, Z], 1.2, .3)
    return P + chuan(huong(than, P)) * day


def cham_z(X, Y, day=0.0):
    X, Y = np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float))
    P = _do(lambda t: np.c_[X, Y, np.broadcast_to(t, X.shape)], 2.1, .5)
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
    P, T = luoi(f, (-.03, D.dai[0], .1), (1.06, D.dai[1], D.cao), .024)
    P, T = cat(P, T, -P[:, 0])
    P[np.abs(P[:, 0]) < 1e-6, 0] = 0
    no = lambda k: np.asarray(k) + np.sign(np.asarray(k) - np.mean(k, 0)) * .012
    cot = lambda y: np.min([np.abs(y - (a[1] + b[0]) / 2) for a, b in zip(D.o_kinh, D.o_kinh[1:])] or [np.full(len(y), 9.)], 0)
    for lo in (lambda x, y, z: np.where((y < D.y_giua) & (z > D.z_kinh), da_giac(x, z, no(D.kinh_lai)), 1.0),
               lambda x, y, z: np.where((y > D.y_kinh_hau) & (z > D.z_kinh), da_giac(x, z, no(D.kinh_hau)), 1.0),
               lambda x, y, z: np.where((x > .4) & (z > D.z_kinh), np.maximum(hang_kinh(y, z, .012), .038 - cot(y)), 1.0)) if D.co_mui else ():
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
    if D.den_ngay:
        X, Z = np.array(D.den_ngay, float).T
        g.hai_ben("den-trang", *ong(cham_y(X, Z, day=-.012), .0075, 6))
    for x, z, k in D.bong:
        c = cham_y([x], [z], day=-.026)[0]
        n = chuan(huong(than, c[None]))[0] * .35 + np.array([0, -1, 0]) * .65
        P, T, N = tien([(.0275, -.02), (.0275, .004), (.024, .007), (.023, .004)], 18, "y")
        g.hai_ben("bac", P * [k, -k, k] + c, T[:, ::-1], N * [1, -1, 1])
        P, T, N = tien([(0, .013), (.008, .0125), (.016, .0095), (.0225, .003)], 18, "y")
        g.hai_ben("den-trang", P * [k, -k, k] + c, T, N * [1, -1, 1])
    for k in D.den_hau:
        X, Z = np.array(k, float).T
        g.hai_ben("den-hau", *ong(cham_y(X, Z, 1, -.012), .0065, 6))


def chi_tiet(g):
    # lưới gió: nan lùi sau miệng gió
    for z, w in D.nan:
        X = np.linspace(-w, w, 15)
        g.them("den-bong", *ong(cham_y(X, np.full(15, z), day=-.020), .0085, 6, det=(1, .75)))
    for z, w, r in D.nep_crom:
        X = np.linspace(-w, w, 15)
        g.them("chrome", *ong(cham_y(X, np.full(15, z), day=.001), r, 6))
    # nẹp dưới kính
    if D.nep_kinh:
        yz = np.array(D.nep_kinh)
        Y = np.linspace(yz[0, 0], yz[-1, 0], 26)
        g.hai_ben("chrome", *ong(cham_x(Y, np.interp(Y, *yz.T) - .004, .001), .0055, 6))
    # tay nắm cửa: hốc tối và thanh nổi
    for y, z in D.tay_nam:
        Y = np.linspace(y - .095, y + .095, 9)
        P = cham_x(Y, np.full(9, z), .017)
        P[[0, -1]] = cham_x(Y[[0, -1]], np.full(2, z), .002)
        P[[1, -2]] = cham_x(Y[[1, -2]], np.full(2, z), .013)
        g.hai_ben("son-nen", *ong(P, .0125, 8, det=(.62, 1)))
        a = np.linspace(0, 2 * np.pi, 15)[:-1]
        V = np.vstack([cham_x([y], [z - .004], .0012), cham_x(y + .058 * np.cos(a), z - .006 + .021 * np.sin(a), .0012)])
        T = np.array([[0, 1 + i, 1 + (i + 1) % 14] for i in range(14)])
        g.hai_ben("nhua", V, T, np.tile([1., 0, 0], (15, 1)))
    # gương chiếu hậu
    tam_g = np.array(D.guong)

    def guong(P):
        Q = P - tam_g
        a = np.radians(12)
        q = np.c_[Q[:, 0] * np.cos(a) + Q[:, 1] * np.sin(a), -Q[:, 0] * np.sin(a) + Q[:, 1] * np.cos(a), Q[:, 2]]
        return giao(((np.abs(q - [0, .035, 0]) / [.112, .098, .074]) ** 2.9).sum(1) ** (1 / 2.9) * .08 - .08, q[:, 1] - .035, .012)
    g.mem("son-nen", guong, tam_g - .16, tam_g + .16, .007, 420, True)
    P, T, N = tien([(0, 0), (.5, 0), (.93, 0), (1, -.02)], 20, "y")
    P, N = nghieng(P * [.1, .1, .064] + [0, .0375, 0], N, 12, "z")
    g.hai_ben("guong", P + tam_g, T, N)
    g.hai_ben("den-bong", *ong(tam_g + [(-.185, 0, -.06), (-.125, -.005, -.055), (-.055, 0, -.045)], [.028, .022, .024], 8, det=(1.2, .7)))
    # gạt mưa
    for x0, x1 in ((-.52, .02), (.10, .60)) if D.co_mui else ():
        X = np.linspace(x0, x1, 7)
        z = np.linspace(D.z_capo + .024, D.z_capo + .083, 7)
        g.them("nhua", *ong(cham_y(X, z, day=.010, toi=0), .0065, 5, det=(1, 1.3)))
        p = cham_y([x0 + .02], [D.z_capo + .016], day=.006, toi=0)[0]
        g.them("nhua", *ong([p, cham_y([X[3]], [z[3]], day=.020, toi=0)[0]], [.010, .006], 6))
    if D.vay:  # vây ăng ten
        vy, vz = D.vay
        vay = lambda P: giao(cau(P, (0, vy, vz), (.030, .115, .068)), (P[:, 1] - vy - .07), .01)
        g.mem("son-nen", vay, (-.05, vy - .14, vz - .015), (.05, vy + .12, vz + .095), .006, 160)
    # biển số, ốp biển
    for phia, z, y in ((-1, D.bien_so[0], None), (1, D.bien_so[1], None)):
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
    z = D.phan_quang
    if z:
        X = np.linspace(.50, .76, 6)
        g.hai_ben("den-do", *ong(cham_y(X, np.full(6, z), 1, .001), .011, 6, det=(.6, 1)))
        X = np.linspace(-.52, .52, 11)
        g.them("nhua", *ong(cham_y(X, np.full(11, z - .07), 1, -.004), .035, 8, det=(.3, 1)))
    if D.den_ba:
        g.them("den-do", *ong(cham_y(np.linspace(-.16, .16, 5), np.full(5, D.den_ba), 1, .001), .008, 6, det=(.6, 1)))
    # huy hiệu
    sau = lambda X, Z, day: cham_y(X, Z, 1, day)
    c = cham_y([0], [D.logo[0]])[0]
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
    tem(g, "huy-hieu", sau, .052, -.052, D.logo[1] - .052, D.logo[1] + .052, tron=True, day=.004)
    x, z = D.logo[2:]
    tem(g, "ten-hang", sau, x + .17, x - .17, z - .0425, z + .0425, day=.002)


class Doi:
    """Gom giả: dời mọi mảnh đi `d` rồi mới thêm vào g."""

    def __init__(self, g, d):
        self.g, self.d = g, np.asarray(d, float)

    def them(self, vl, P, *a):
        self.g.them(vl, np.asarray(P) + self.d, *a)

    def mem(self, vl, f, lo, hi, o, con):
        self.g.mem(vl, lambda P: f(P - self.d), lo + self.d, hi + self.d, o, con)


def noi_that(g):
    truoc, sau = D.cho_ngoi
    g, g1, g2 = Doi(g, truoc), g, sau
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
    if g2 is not None:
        h = Doi(g1, g2)
        h.mem("ghe", ghe(0, .86, .60), (-.64, .55, .34), (.64, 1.5, 1.2), .022, 700)
        for x in (-.38, .38):
            h.them("ghe", *hop_bo(x, 1.325, 1.06, .24, .08, .13, .03))
    tap_lo = lambda P: giao(giao(hop(P, (0, -.80, .82), (.74, .24, .16), .05), P[:, 2] - (.985 - .25 * (P[:, 1] + .62)), .03), than(P + g.d, .02), .01)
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
def banh(R=.3345, rong=1.0, n=5, doi=True, kieu="nan"):
    """Một bánh bán kính R, trục theo x, mặt ngoài ở phía +x, tâm ở gốc. kieu: "nan" (mâm nan), "op" (ốp crôm tròn, lốp viền trắng), "thep" (mâm thép khoét lỗ)."""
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
        b = np.abs((a + np.pi / n) % (2 * np.pi / n) - np.pi / n)
        u, v = r * np.cos(b), r * np.sin(b)
        d = np.array([.150, .040 if doi else 0])
        q = np.clip(((u - .055) * d[0] + (v - .010) * d[1]) / (d @ d), 0, 1)
        can = np.hypot(u - .055 - q * d[0], v - (.010 if doi else 0) - q * d[1]) - ((.0165 - .005 * q) if doi else (.024 - .007 * q))
        s = hop_lai(hop_lai(can, r - .052, .025), np.abs(r - .211) - .008, .016)
        mat = .060 + .018 * np.clip(r / .2, 0, 1) ** 2 - .012 * np.exp(-(r / .035) ** 2)
        return giao(s, np.abs(t - mat + .011) - .011, .010)
    if kieu == "nan":
        g.mem("mam", nan, (.02, -.23, -.23), (.10, .23, .23), .0045, 1500)
        g.them("chrome", *tien([(.028, .058), (.024, .063), (0, .064)], 20, "x"))
        for i in range(5):
            a = 2 * np.pi * (i + .5) / 5
            g.them("chrome", *tien([(.0075, .045), (.0065, .059), (0, .060)], 7, "x", (0, .040 * np.cos(a), .040 * np.sin(a))))
    elif kieu == "op":
        g.them("chrome", *tien([(.212, .070), (.205, .086), (.185, .088), (.16, .078), (.10, .084), (.055, .086), (.045, .098), (.03, .106), (0, .108)], 36, "x", gay=75))
        g.them("son-nen", *tien([(.150, .0785), (.140, .084), (.082, .089), (.075, .0855)], 36, "x", gay=75))
        g.them("trang", *tien([(.288, .1004), (.283, .1040), (.246, .1040), (.241, .1004)], 40, "x"))
    else:
        def dia(P):
            r, a = np.hypot(P[:, 1], P[:, 2]), np.arctan2(P[:, 2], P[:, 1])
            b = np.abs((a + np.pi / 8) % (np.pi / 4) - np.pi / 8)
            mat = .055 + .022 * np.exp(-((r - .10) / .035) ** 2) + .012 * np.clip((r - .17) / .04, 0, 1)
            return tru(giao(np.abs(P[:, 0] - mat) - .006, r - .214, .006), np.hypot(r * np.cos(b) - .152, r * np.sin(b)) - .023, .008)
        g.mem("mam", dia, (.02, -.23, -.23), (.12, .23, .23), .005, 1500)
        g.them("nhua", *tien([(.042, .07), (.040, .100), (.03, .110), (0, .112)], 20, "x"))
    g.them("bac", *tien([(.05, .035), (.075, .030), (.078, .022), (.158, .022), (.160, .018), (.160, .006), (.158, .002), (.05, .002)], 32, "x", gay=60))
    g.P = [p * [rong, R / .3345, R / .3345] for p in g.P]
    return g


def lap(g_than, vat_lieu):
    """Ghép thành các vật trong Blender: thân và bốn bánh rời để game cho lăn được."""
    than_ = g_than.ra("than", vat_lieu)
    mau_ = D.lam_banh().ra("banh", vat_lieu)
    vat = [than_]
    for ten, x, y in (("banh-truoc-trai", 1, "truoc"), ("banh-truoc-phai", -1, "truoc"), ("banh-sau-trai", 1, "sau"), ("banh-sau-phai", -1, "sau")):
        o = mau_ if not len(vat) > 1 else mau_.copy()
        if o is not mau_:
            bpy.context.scene.collection.objects.link(o)
        o.name = ten
        o.location = (D.X_BANH * x, D.BANH[y], D.R_BANH)
        o.rotation_euler = (0, 0, 0 if x > 0 else np.pi)
        o.parent = than_
        vat.append(o)
    return vat


def kep(P):
    """Kẹp phanh, đứng yên khi bánh lăn nên gắn vào thân."""
    vong = giao(np.abs(np.hypot(P[:, 1], P[:, 2]) - .150) - .030, np.abs(np.arctan2(P[:, 2], P[:, 1]) - .35) * .14 - .062, .012)
    return giao(hop(P, (.012, 0, 0), (.036, .2, .2), .008), vong, .008)


def kep_phanh(g):
    for ten in D.BANH:
        g.mem("son-nhan", lambda P, y=D.BANH[ten]: kep(np.c_[P[:, 0] - D.X_BANH, P[:, 1] - y, P[:, 2] - D.R_BANH]), (D.X_BANH - .04, D.BANH[ten] - .2, D.R_BANH - .2), (D.X_BANH + .06, D.BANH[ten] + .2, D.R_BANH + .2), .006, 160, True)
