"""Xe ba bánh: xích lô, xe lam, ba gác máy, xe lôi miền Tây. Kiểu dáng tự nghĩ. Mũi xe nhìn về -y."""
import hai_banh as hb
import numpy as np
import van_tai as vt
from khoi_mem import *
from khung_xe import W, bien_so, bong, cat_banh, ghe_lai, guong_dai, nep, nep_hong, tay_lai, vien_dg
from nen import Dan, bpy, dai, gop_than, mat_luoi, muon, nhuom, tam_chu, tam_day, them_xoay
from van_tai import Vo

TAU = 2 * np.pi


# ----- đồ dùng chung -----
def lap_banh(ten, g, bx, vl):
    """Thân và các bánh rời. bx: [(tên, x, y, bán kính, Gom bánh)]; cùng một Gom thì dùng chung lưới."""
    than, da, vat = g.ra(ten, vl), {}, []
    for t, x, y, R, b in bx:
        if id(b) in da:
            o = da[id(b)].copy()
            bpy.context.scene.collection.objects.link(o)
        else:
            o = da[id(b)] = b.ra("banh", vl)
        o.name, o.location, o.parent = t, (x, y, R), than
        o.rotation_euler = (0, 0, np.pi if x < 0 else 0)
        vat.append(o)
    return [than, *vat]


def khung(g, vl, *cac, r=.02, n=9):
    """Nhiều đoạn ống cùng cỡ."""
    for q in cac:
        g.them(vl, *ong(q, r, n))


def hai_khung(g, vl, *cac, r=.02, n=9):
    for q in cac:
        g.hai_ben(vl, *ong(q, r, n))


def muot(P, k=6):
    """Đường cong mềm đi qua các điểm (Catmull-Rom)."""
    P = np.asarray(P, float)
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    ra = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        t = np.arange(k)[:, None] / k
        ra.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack([*ra, P[-1:]])


def bo_goc(P, r=.03, k=4):
    """Bo tròn góc đa giác."""
    P, ra = np.asarray(P, float), []
    for i in range(len(P)):
        a, b, c = P[i - 1], P[i], P[(i + 1) % len(P)]
        u, v = a - b, c - b
        lu, lv = np.linalg.norm(u), np.linalg.norm(v)
        d = min(r, lu * .45, lv * .45)
        p, q = b + u / lu * d, b + v / lv * d
        ra += [(1 - t) ** 2 * p + 2 * t * (1 - t) * b + t * t * q for t in np.linspace(0, 1, k)]
    return np.array(ra)


def nem_mui(g, vl, tam, rong, dai_, day, mui=(4, 3), do=0, cuc="dong"):
    """Nệm da chần múi có cúc. tam: tâm mặt dưới; do: góc ngả quanh trục x (90 là dựng đứng). Mặt trên quay lên khi do=0."""
    nx, ny = mui
    f = lambda P: hop(P, (0, 0, day / 2), (rong / 2, dai_ / 2, day / 2), min(day * .48, .05)) - .010 * np.abs(np.sin(np.pi * (P[:, 0] / rong + .5) * nx)) ** .6 * np.abs(np.sin(np.pi * (P[:, 1] / dai_ + .5) * ny)) ** .6 * (P[:, 2] > day * .4)
    q = Gom()
    q.mem(vl, f, (-rong / 2 - .03, -dai_ / 2 - .03, -.03), (rong / 2 + .03, dai_ / 2 + .03, day + .04), .012, 1500)
    for i in range(1, nx):
        for j in range(1, ny):
            q.them(cuc, *tien([(.009, -.004), (.008, .003), (0, .006)], 8, "z", (rong * (i / nx - .5), dai_ * (j / ny - .5), day)))
    k = dau = 0
    for P, T, N in zip(q.P, q.T, q.N):
        P2, N2 = nghieng(P, N, do, "x")
        g.them(q.vl[q.M[dau]], P2 + np.asarray(tam), T - k, N2)
        k, dau = k + len(P), dau + len(T)


def xich(g, x, a, b, ra, rb, vl="thep"):
    """Dây xích quanh hai đĩa ở mặt phẳng x. a, b: tâm (y, z)."""
    a, b = np.array(a), np.array(b)
    d = (b - a) / np.linalg.norm(b - a)
    m = np.array([-d[1], d[0]])
    t0 = np.arctan2(m[1], m[0])
    A = [a + ra * np.array([np.cos(t0 + q), np.sin(t0 + q)]) for q in np.linspace(0, np.pi, 11)]
    B = [b + rb * np.array([np.cos(t0 + np.pi + q), np.sin(t0 + np.pi + q)]) for q in np.linspace(0, np.pi, 9)]
    K = np.array(A + B)
    g.them(vl, *ong(np.c_[np.full(len(K), x), K], .0065, 5, kin=True, len_=(1, 0, 0), det=(.8, 1)))


def dia_rang(g, x, y, z, r, vl="chrome", rang=28, tay=5):
    """Đĩa xích có răng và chấu."""
    a = np.arange(rang * 2) * np.pi / rang
    R = np.where(np.arange(rang * 2) % 2, r + .005, r - .004)
    K = np.c_[np.full(len(a), x), y + R * np.cos(a), z + R * np.sin(a)]
    g.them(vl, *ong(K, .005, 4, kin=True, len_=(1, 0, 0)))
    g.them(vl, *tien([(r - .018, x - .003), (r - .002, x - .003), (r - .002, x + .003), (r - .018, x + .003), (r - .018, x - .003)], 28, "x", (0, y, z)))
    for i in range(tay):
        q = i * TAU / tay
        g.them(vl, *ong([(x, y, z), (x, y + (r - .01) * np.cos(q), z + (r - .01) * np.sin(q))], .008, 5, det=(.5, 1)))


def ban_dap(g, y, z, dai_=.17, goc=-60, x=.075, vl="chrome"):
    """Giò đạp và bàn đạp hai bên."""
    g.them("bac", *ong([(-x - .02, y, z), (x + .02, y, z)], .016, 10))
    for s in (1, -1):
        a = np.radians(goc + (0 if s > 0 else 180))
        p = np.array([s * (x + .02), y + dai_ * np.cos(a), z + dai_ * np.sin(a)])
        g.them(vl, *ong([(s * (x + .012), y, z), p], [.012, .009], 7))
        g.them("sat", *ong([p, p + [s * .11, 0, 0]], .006, 6))
        for d in (-.032, .032):
            g.them("cao-su", *hop_bo(p[0] + s * .06, p[1] + d, p[2] - .012, .09, .026, .024, .006))


def yen_dap(g, y, z, vl="da"):
    """Yên xe đạp da, lò xo hai bên."""
    f = lambda P: giao(hop_lai(cau(P, (0, y + .07, z), (.112, .10, .040)), que(P, (0, y + .05, z + .004), (0, y - .15, z), .026), .06), z - .022 - P[:, 2], .015)
    g.mem(vl, f, (-.14, y - .2, z - .06), (.14, y + .2, z + .07), .009, 700)
    for s in (-1, 1):
        t = np.linspace(0, 4 * TAU, 34)
        g.them("chrome", *ong(np.c_[s * .06 + .018 * np.cos(t), y + .09 + .018 * np.sin(t), z - .075 + .055 * t / t[-1]], .0035, 5))
    g.them("chrome", *ong([(-.06, y + .09, z - .078), (0, y - .02, z - .070), (.06, y + .09, z - .078)], .007, 6))


def den_lap(g, x, y, z, r=.05):
    """Đèn pha tròn nhỏ có chân."""
    for vl, H in (("chrome", [(r * 1.02, 0), (r * 1.08, .01), (r * .9, .05), (r * .4, .085), (0, .09)]), ("den-trang", [(0, -.012), (r * .5, -.010), (r * .98, 0)])):
        P, T, N = tien(H, 20, "y")
        g.them(vl, P + [x, y, z], T, N)


# ----- xích lô -----
def xich_lo(vl):
    """Xích lô Sài Gòn: thùng khách phía trước, nệm da đỏ chần múi, mui bạt xếp có tua rua, người đạp ngồi sau."""
    g, yt, ys, R = Gom(), -.75, 1.0, .395
    son = "son-xanh-la"
    # khung ống
    g.them("bac", *ong([(-.60, yt, R), (.60, yt, R)], .016, 10))
    hai_khung(g, son, muot([(.42, -1.26, .33), (.42, -1.05, .47), (.42, yt, .52), (.41, -.15, .52), (.22, .12, .52), (.02, .24, .50)]), r=.019)
    hai_khung(g, son, [(.42, yt, .51), (.42, yt, R)], r=.024)
    khung(g, son, [(-.42, yt, .52), (.42, yt, .52)], [(-.41, -.18, .52), (.41, -.18, .52)], [(0, -.18, .52), (0, .24, .50)], r=.017)
    khung(g, son, muot([(0, .20, .51), (0, .40, .44), (0, .52, .35)]), [(0, .52, .35), (0, .60, .62), (0, .70, .98)], r=.022)
    khung(g, son, [(0, .20, .51), (0, .10, .80), (0, .04, 1.02)], muot([(0, .11, .78), (0, .35, .79), (0, .645, .78)]), r=.020)
    hai_khung(g, son, [(.02, .54, .36), (.055, .74, .37), (.062, ys, R)], muot([(.014, .655, .82), (.052, .78, .70), (.062, ys, R)]), r=.012)
    g.them("bac", *ong([(-.085, ys, R), (.085, ys, R)], .009, 8))
    # thùng ghế: hai hông lượn, sàn, lưng
    hong = bo_goc([(-1.00, .56), (-.98, .70), (-.80, .90), (-.40, .94), (-.20, 1.05), (-.06, 1.36), (.06, 1.36), (.02, .56)], .07, 5)
    for s in (1, -1):
        tam_day(g, son, hong, s * .435, s * .462)
        K = np.c_[np.full(len(hong), s * .449), hong]
        g.them("chrome", *ong(K, .0135, 7, kin=True, len_=(1, 0, 0)))
        o = (hong - hong.mean(0)) * [.80, .72] + hong.mean(0) + [0, -.012]  # chỉ kẻ vàng chạy trong hông
        g.them("son-vang", *ong(np.c_[np.full(len(o), s * .4635), o], .0045, 5, kin=True, len_=(1, 0, 0)))
        # tay vịn
        g.them("chrome", *ong(muot([(s * .47, -.98, .74), (s * .485, -.90, .95), (s * .485, -.62, 1.02), (s * .485, -.30, 1.04), (s * .47, -.16, 1.12)]), .012, 8))
        for q in ((-.80, .90, .985), (-.42, .94, 1.035)):
            g.them("chrome", *ong([(s * .449, q[0], q[1]), (s * .485, q[0], q[2])], .009, 6))
    g.them(son, *hop_bo(0, -.49, .535, .87, 1.02, .03, .008))
    tam_day(g, son, bo_goc([(-.44, .56), (.44, .56), (.44, 1.30), (.30, 1.40), (-.30, 1.40), (-.44, 1.30)], .08), .015, .045, "y")
    g.them("chrome", *ong(muot([(-.44, .03, 1.28), (-.30, .03, 1.405), (0, .03, 1.42), (.30, .03, 1.405), (.44, .03, 1.28)]), .014, 8))
    # nệm
    nem_mui(g, "da-do", (0, -.50, .575), .84, .92, .13, (5, 4))
    nem_mui(g, "da-do", (0, -.045, 1.00), .84, .60, .10, (5, 3), 82)
    for s in (1, -1):  # gối tay
        g.mem("da-do", lambda P: hop(P, (s * .405, -.50, .80), (.028, .34, .09), .026), (s * .405 - .05, -.88, .68), (s * .405 + .05, -.12, .92), .012, 260)
    # bậc để chân lát gỗ, viền sắt
    khung(g, son, [(-.42, -1.05, .47), (.42, -1.05, .47)], [(-.42, -1.26, .33), (.42, -1.26, .33)], r=.014)
    for i in range(6):
        t = (i + .5) / 6
        them_xoay(g, "go", hop_bo(0, 0, 0, .82, .040, .018, .004), 34, "x", dich=(0, -1.03 - .25 * t, .495 - .165 * t))
    g.them("chrome", *ong(muot([(-.41, -1.27, .345), (-.40, -1.36, .33), (0, -1.40, .32), (.40, -1.36, .33), (.41, -1.27, .345)]), .013, 8))  # cản trước
    # chắn bùn, đèn hông
    q = Gom()
    hb.chan_bun(q, son, yt, R, R + .010, 12, 168, .036, 480, 6)
    k = dau = 0
    for P, T, N in zip(q.P, q.T, q.N):
        for s in (1, -1):
            g.them(q.vl[q.M[dau]], P + [s * .55, 0, 0], T - k, N)
        k, dau = k + len(P), dau + len(T)
    hai_khung(g, "sat", [(.47, yt - .02, .54), (.55, yt - .30, .72)], [(.47, yt + .05, .54), (.55, yt + .30, .72)], r=.007, n=6)
    hb.chan_bun(g, son, ys, R, R + .012, -5, 172, .032, 480, 7)
    hai_khung(g, "chrome", [(.062, ys, R), (.030, ys + .28, .70)], r=.004, n=5)
    for s in (1, -1):
        den_lap(g, s * .52, -1.02, .985, .048)
        g.them("chrome", *ong([(s * .484, -.905, .95), (s * .52, -.975, .955)], .008, 6))
    # đạp: đĩa, xích, bàn đạp, yên, tay cầm
    ban_dap(g, .52, .35)
    dia_rang(g, .055, .52, .35, .092), dia_rang(g, .055, ys, R, .040, "sat", 14, 3)
    xich(g, .055, (.52, .35), (ys, R), .094, .042)
    khung(g, "chrome", [(0, .69, .95), (0, .715, 1.055)], r=.014)
    yen_dap(g, .74, 1.10)
    tay = muot([(.44, .06, 1.20), (.40, .14, 1.17), (.32, .20, 1.165), (.15, .10, 1.16), (0, .06, 1.16)])
    hai_khung(g, "chrome", tay, r=.012)
    khung(g, "chrome", [(0, .04, 1.0), (0, .06, 1.17)], r=.016)
    g.hai_ben("cao-su", *ong([(.36, .175, 1.168), (.44, .06, 1.20)], .019, 9))
    # chuông, cần thắng tay ở cạnh yên
    P, T, N = tien([(.036, 0), (.036, .010), (.026, .026), (.006, .034), (0, .034)], 20, "z", (.20, .14, 1.178))
    g.them("chrome", P, T, N), g.them("dong", *tien([(.010, 0), (.006, .010), (0, .011)], 10, "z", (.20, .14, 1.211)))
    khung(g, "sat", [(-.05, .60, .60), (-.10, .58, .86)], r=.009), khung(g, "cao-su", [(-.095, .582, .84), (-.105, .577, .94)], r=.016)
    khung(g, "sat", [(-.05, .60, .60), (-.05, .80, .47), (-.03, ys - .05, .42)], r=.004, n=5)
    # mui bạt: năm gọng quay quanh chốt hông, vải võng giữa hai gọng
    goc = np.radians(np.linspace(-22, 62, 5))
    A = np.linspace(goc[0], goc[-1], 25)
    U = np.linspace(-1, 1, 21)
    def diem(a, u, lui=0.0):
        """u chạy từ hông này qua nóc sang hông kia."""
        v = 1 - np.abs(u) ** 3.2 * .30
        k = np.abs(np.sin((a - goc[0]) / (goc[1] - goc[0]) * np.pi))
        r = (.86 - .035 * k * (1 - .3 * np.abs(u))) * v - lui
        x = np.sign(u) * .485 * np.minimum(1, np.abs(u) * 1.25) ** .8
        return np.stack([x, -.30 - np.sin(a) * r * .92, .96 + np.cos(a) * r], -1)
    a, u = np.meshgrid(A, U, indexing="ij")
    mat_luoi(g, "vai-kem", diem(a, u), .006, vl2="vai-kem")
    for s in (1, -1):  # vạt hông
        V = np.stack([np.concatenate([diem(A, np.full(25, s * 1.0)) * (1 - t) + np.array([s * .478, -.30, .99]) * t for t in [q]]) for q in np.linspace(0, .80, 6)], 1)
        mat_luoi(g, "vai-kem", V, .005)
    for a0 in goc:
        K = np.vstack([[(-.478, -.30, .96)], diem(np.full(21, a0), U, .012), [(.478, -.30, .96)]])
        g.them("chrome", *ong(K, .008, 6, len_=(0, 1, 0)))
    for s in (1, -1):
        g.them("chrome", *tien([(.030, .455), (.030, .490), (.018, .498), (0, .498)], 18, "x", (0, -.30, .96)) if s > 0 else tien([(0, -.498), (.018, -.498), (.030, -.490), (.030, -.455)], 18, "x", (0, -.30, .96)))
    # diềm răng cưa và tua rua mép trước mui
    t = np.linspace(-.99, .99, 58)
    d0 = diem(np.full(58, goc[-1]), t)
    d1 = d0 + np.array([0, -.004, 0]) - np.array([0, 0, 1]) * (.055 + .025 * np.abs(np.sin(np.linspace(0, 11 * np.pi, 58))))[:, None]
    chon = np.abs(t) < .80
    mat_luoi(g, "vai-do", np.stack([d0[chon] + [0, -.012, .006], d1[chon] + [0, -.012, 0]], 1), .003)
    for p in d1[chon][::2]:
        g.them("son-vang", *ong([p + [0, -.014, .004], p + [0, -.014, -.028]], [.004, .007], 5))
    # biển tên sau lưng thùng
    g.them("son-vang", *hop_bo(0, .050, .87, .50, .012, .15, .004)), g.them(son, *hop_bo(0, .054, .883, .474, .012, .124, .004))
    tam_chu(g, "chu-vang", "XÍCH LÔ 26", (0, .0615, .945), .060, "sau", .42)
    b = hb.banh(R, kieu="dap", dia=False)
    return lap_banh("xich-lo", g, [("banh-truoc-trai", .55, yt, R, b), ("banh-truoc-phai", -.55, yt, R, b), ("banh-sau", 0, ys, R, b)], vl)


# ----- xe lam -----
def long_trong(g, f, vl, lo_, hi, cac_lo, day=.020, o=.028, con=1600):
    """Mặt trong của vỏ, nhìn thấy qua cửa và kính. cac_lo: các hàm (x, y, z), âm là chỗ trống."""
    P, T = luoi(lambda P: f(P) + day, lo_, hi, o)
    for h in cac_lo:
        P, T = cat(P, T, -h(*(np.c_[np.abs(P[:, 0]), P[:, 1:]].T)))
    P, T = giam(P, T, con)
    g.them(vl, P, T[:, ::-1], -chuan(huong(f, P)))


def mui_vom(g, vl, y0, y1, rong, z, cao, day=.012, ru=.12, song=0.0, n=21, so=2):
    """Mui bạt vòm chạy dọc xe, hai mép rủ xuống."""
    u = np.linspace(-1, 1, n)
    x = np.sign(u) * rong * np.minimum(1, np.abs(u) * 1.18)
    h = z + cao * (1 - np.minimum(1, np.abs(u) * 1.18) ** 2.6) - ru * np.clip((np.abs(u) - 1 / 1.18) / (1 - 1 / 1.18), 0, 1)
    Y = np.linspace(y0, y1, so * 6 + 1)
    v = song * np.abs(np.sin(np.linspace(0, so * np.pi, len(Y))))
    P = np.stack([np.stack([x, np.full(n, y), h - q], 1) for y, q in zip(Y, v)])
    mat_luoi(g, vl, P, day)
    return x, h


def ro_tre(g, x, y, z, r=.24, cao=.26, vl="tre", dau=None):
    """Rổ tre đan, miệng loe. dau: (vật liệu, bán kính) trái cây đầy rổ."""
    g.them(vl, *tien([(0, z), (r * .72, z), (r, z + cao), (r * 1.05, z + cao + .012), (r * .97, z + cao + .012), (r * .70, z + .02), (0, z + .02)], 22, "z", (x, y, 0)))
    for i in range(4):
        k = (i + .5) / 4
        a = np.arange(22) * TAU / 22
        q = r * (.72 + .28 * k) + .004
        g.them("go-sang", *ong(np.c_[x + q * np.cos(a), y + q * np.sin(a), np.full(22, z + cao * k)], .007, 4, kin=True))
    if dau:
        m, b = dau
        h = np.random.default_rng(int(abs(x * 97 + y * 31) * 10))
        n = int(2.2 * (r / b) ** 2 * .5)
        for i in range(n):
            q, w = r * .86 * np.sqrt((i + .5) / n), i * 2.39996
            c = np.array([x + q * np.cos(w), y + q * np.sin(w), z + cao + .10 * (1 - (q / r) ** 2) + h.uniform(-.01, .01)])
            P, T, N = tien([(0, -b), (b * .7, -b * .7), (b, 0), (b * .7, b * .7), (0, b)], 8, "z", c, gay=80)
            g.them(m, P, T, N)


def bao_tai(g, x, y, z, w=.42, d=.62, h=.20, vl="vai-kem", do=0):
    """Bao tải đầy, hai tai buộc ở hai đầu."""
    q = Gom()
    q.mem(vl, lambda P: hop(P, (0, 0, h / 2), (w / 2, d / 2, h / 2), min(h, w) * .45) + .008 * np.sin(P[:, 0] * 31) * np.sin(P[:, 1] * 23), (-w / 2 - .04, -d / 2 - .04, -.03), (w / 2 + .04, d / 2 + .04, h + .04), .022, 420)
    P, N = nghieng(q.P[0], q.N[0], do, "z")
    g.them(vl, P + [x, y, z], q.T[0], N)


def xe_lam(vl):
    """Xe lam ba bánh: buồng lái mũi tròn một đèn, thùng khách hai băng ghế dọc, mui bạt, giá nóc chở hàng."""
    g, yt, ys, R = Gom(), -1.25, 1.0, .28
    son = "son-xanh-nhat"
    mui = cong([(.36, -1.31), (.52, -1.43), (.85, -1.485), (1.08, -1.44), (1.45, -1.25), (1.74, -1.09), (1.90, -.98)], .05)
    hong = cong([(.36, .55), (.55, .61), (.85, .635), (1.1, .63), (1.45, .60), (1.75, .56), (1.9, .52)], .05)

    def f(P):
        x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
        d = giao(x - hong(z), z - (1.86 - .10 * x * x - .05 * (y + .7) ** 2), .16)
        d = giao(d, giao((mui(z) + .30 * x * x + .5 * x ** 6 - y) * .9, y + .34, .03), .15)
        d = giao(d, .40 - z, .05)
        return tru(d, giao(np.hypot(y - yt, z - .30) - .36, x - .17, .03), .02)
    v = Vo(g, f, (-.03, -1.6, .3), (.75, -.25, 1.95), .0125)
    cua = lambda x, y, z: W(x > .36, da_giac(y, z, [(-1.10, .56), (-.46, .56), (-.44, 1.68), (-.86, 1.70), (-1.09, 1.22)], .07))
    gio = lambda x, y, z: W((y < -.6) & (z > 1.1), da_giac(x, z, [(.022, 1.18), (.47, 1.18), (.44, 1.60), (.40, 1.66), (.022, 1.68)], .035))
    hau = lambda x, y, z: W(y > -.45, da_giac(x, z, [(-.3, 1.22), (.36, 1.22), (.34, 1.60), (-.3, 1.60)], .05))
    v.tach("kinh-trong", gio, 260, .008)
    v.tach(None, cua, 0), v.tach("kinh-trong", hau, 120, .008)
    v.tach("den-bong", lambda x, y, z: W(y < -1.2, da_giac(x, z, [(-.1, .60), (.20, .60), (.20, .71), (-.1, .71)], .02)), 80, .02)
    P, T = v.P, v.T
    r = giao(np.hypot(P[:, 1] - yt, P[:, 2] - .30) - .362, np.abs(P[:, 0]) - .172, .03)
    v.tam("nhua", *cat(P, T, r), 300, 0), v.tam(son, *cat(P, T, -r), 4200)
    long_trong(g, f, "son-nga", (-.75, -1.6, .3), (.75, -.25, 1.95), [cua, gio, hau, lambda x, y, z: .43 - z])
    g.them("son-nga", *hop_bo(0, -.72, .43, 1.12, .74, .03, .008))
    for z in (.625, .655, .685):
        nep(g, v, "chrome", np.linspace(-.185, .185, 7), z, "truoc", -.006, .006)
    # sọc kem quanh thân, chữ
    nhuom(g, dai(.80, .92), "son-nga", (son,))
    X = np.linspace(-.5, .5, 13)
    den_lap(g, 0, float(v.cham([(0, -9, .985)], (0, 1, 0), .0, 9)[0][1]) - .035, .985, .098)
    bong(g, v, .44, .74, .040, "truoc", "den-vang", -.004)
    nep(g, v, "chrome", np.linspace(-.56, .56, 17), .505, "truoc", .035, .022)
    guong_dai(g, (.57, -.98, 1.30), (.70, -1.06, 1.38), (.735, -1.07, 1.40), .055, .10)
    for x0, x1 in ((.40, .10), (-.05, -.38)):
        nep(g, v, "nhua", np.linspace(x0, x1, 7), np.linspace(1.20, 1.30, 7), "truoc", .012, .006)
    # trong buồng lái: ghế băng, ghi-đông kiểu xe máy, hộp công tơ
    g.them("da-do", *hop_bo(0, -.56, .74, 1.02, .38, .11, .045)), g.them("nhua", *hop_bo(0, -.56, .46, .92, .32, .28, .02)), g.them("da-do", *hop_bo(0, -.385, .88, 1.02, .07, .30, .03))
    g.them("sat", *ong([(0, -1.18, .46), (0, -1.06, .92), (0, -1.02, 1.07)], .026, 10))
    khung(g, "chrome", muot([(-.30, -.90, 1.09), (-.16, -1.01, 1.10), (0, -1.03, 1.08), (.16, -1.01, 1.10), (.30, -.90, 1.09)]), r=.013)
    g.hai_ben("cao-su", *ong([(.21, -.975, 1.10), (.30, -.90, 1.09)], .020, 9))
    g.them("chrome", *tien([(.055, -.02), (.055, .012), (.048, .018), (0, .018)], 20, "z", (0, -1.05, 1.11)))
    # chắn bùn trước, càng
    hb.chan_bun(g, son, yt, R, R + .022, 22, 160, .095, 500, 3)
    khung(g, "sat", [(-.10, yt, R), (.10, yt, R)], r=.014), hai_khung(g, "bac", [(.095, yt, R), (.095, yt + .14, .46), (.03, yt + .15, .58)], r=.020)
    # gầm, cầu sau, máy
    for s in (-1, 1):
        g.them("sat", *hop_bo(s * .32, .55, .42, .07, 2.4, .10, .012))
    khung(g, "sat", [(-.60, ys, R), (.60, ys, R)], r=.036)
    g.mem("sat", lambda P: cau(P, (0, ys, R), (.12, .13, .12)), (-.15, ys - .16, R - .15), (.15, ys + .16, R + .15), .025, 160)
    g.them("bac", *hop_bo(0, -.10, .24, .36, .44, .24, .04)), khung(g, "gi", [(.12, .1, .30), (.22, .5, .24), (.22, 1.68, .24)], r=.024)
    hai_khung(g, "sat", [(.42, .62, .40), (.42, 1.0, .33), (.42, 1.38, .40)], r=.018)
    # thùng khách: sàn, thành tôn dập gân, bậc sau
    y0, y1 = -.30, 1.72
    g.them(son, *hop_bo(0, (y0 + y1) / 2, .52, 1.40, y1 - y0, .05, .01))
    for s in (1, -1):
        g.them(son, *hop_bo(s * .70, (y0 + y1) / 2, .56, .030, y1 - y0, .52, .010))
        g.them("son-nga", *hop_bo(s * .712, (y0 + y1) / 2, .80, .014, y1 - y0 - .01, .12, .004))
        for y in np.linspace(y0 + .10, y1 - .10, 8):
            g.them(son, *hop_bo(s * .716, y, .60, .018, .045, .17, .006))
        g.them("chrome", *ong([(s * .70, y0, 1.085), (s * .70, y1, 1.085)], .014, 8))
        # chắn bùn bánh sau
        a = np.radians(np.linspace(-4, 184, 17))
        K = np.stack([np.stack([np.full(17, s * x), ys + (R + .07) * np.cos(a), R + (R + .07) * np.sin(a)], 1) for x in (.53, .80)], 1)
        mat_luoi(g, son, K, .012, vl2="nhua")
        for z in (.20, ):
            g.them("cao-su", *hop_bo(s * .665, ys + R + .085, .14, .25, .012, .24, .003))
    g.them(son, *hop_bo(0, y0 + .015, .56, 1.38, .03, .56, .008))
    g.them("sat", *hop_bo(0, y1 + .11, .33, .80, .20, .025, .006)), hai_khung(g, "sat", [(.34, y1 - .05, .47), (.34, y1 + .10, .35)], r=.014)
    # băng ghế dọc
    for s in (1, -1):
        g.them("da-do", *hop_bo(s * .49, .73, .94, .36, 1.94, .085, .03)), g.them("go", *hop_bo(s * .49, .73, .915, .35, 1.94, .028, .006))
        g.them("da-do", *hop_bo(s * .665, .73, 1.12, .045, 1.94, .24, .02))
        for y in (-.1, .7, 1.5):
            g.them("sat", *hop_bo(s * .36, y, .56, .03, .03, .36, .004))
    # cọc, mui, tay vịn
    for s in (1, -1):
        for y in (y0 + .02, .70, y1 - .03):
            g.them("chrome", *ong([(s * .70, y, 1.05), (s * .70, y, 1.80)], .015, 9))
        g.them("chrome", *ong([(s * .70, y0, 1.42), (s * .70, y1, 1.42)], .011, 7)), g.them("chrome", *ong([(s * .30, y0 + .05, 1.76), (s * .30, y1 - .05, 1.76)], .012, 7))
        # bạt hông cuốn gọn
        g.them("vai-xanh", *ong([(s * .735, y0 + .04, 1.70), (s * .74, .7, 1.695), (s * .735, y1 - .05, 1.70)], .035, 9))
        for y in (.15, 1.2):
            q = np.arange(12) * TAU / 12
            g.them("day", *ong(np.c_[s * .737 + .038 * np.cos(q), np.full(12, y), 1.697 + .038 * np.sin(q)], .006, 5, kin=True, len_=(0, 1, 0)))
    x_, h_ = mui_vom(g, "vai-kem", y0 - .03, y1 + .10, .76, 1.80, .14, .010, .10, .008, so=3)
    for y in (y0 + .02, .36, 1.05, y1 - .02):
        g.them("sat", *ong(np.c_[x_[2:-2], np.full(len(x_) - 4, y), h_[2:-2] - .022], .012, 6, len_=(0, 1, 0)))
    # giá nóc và hàng
    z = 2.0
    for s in (1, -1):
        khung(g, "sat", [(s * .56, .02, z), (s * .56, 1.55, z)], [(s * .56, .02, z + .10), (s * .56, 1.55, z + .10)], r=.010, n=7)
        for y in (.02, .53, 1.04, 1.55):
            khung(g, "sat", [(s * .56, y, 1.87), (s * .56, y, z + .10)], r=.010, n=7)
    for y in np.linspace(.02, 1.55, 8):
        khung(g, "sat", [(-.56, y, z), (.56, y, z)], r=.009, n=6)
    for y in (.02, 1.55):
        khung(g, "sat", [(-.56, y, z + .10), (.56, y, z + .10)], r=.010, n=7)
    ro_tre(g, -.27, .34, z + .01, .25, .22, dau=("qua-cam", .045)), ro_tre(g, .28, .40, z + .01, .23, .20, dau=("la", .05))
    bao_tai(g, -.24, 1.12, z + .01, .44, .64, .20), bao_tai(g, .27, 1.14, z + .01, .42, .60, .18, "bia", 8)
    # đuôi: đèn, biển số, chữ
    for s in (1, -1):
        g.them("den-hau", *hop_bo(s * .60, y1 + .018, .74, .10, .03, .07, .015)), g.them("den-vang", *hop_bo(s * .60, y1 + .018, .65, .10, .03, .06, .015))
        g.them("nhua", *hop_bo(s * .60, y1 + .004, .63, .13, .02, .20, .01))
    g.them("nhua", *hop_bo(0, y1 + .012, .505, .36, .012, .10, .004)), vt.tam_phang(g, "bien-vang", (0, y1 + .0195, .555), .34, .082, "sau")
    d = Dan(g)
    for p, s in (("trai", 1), ("phai", -1)):
        tam_chu(g, "chu-do", "CHỢ LÀNG – BẾN XE", (s * .7205, .75, .86), .058, p, 1.3)
    g.them("son-nga", *hop_bo(0, y1 + .115, 1.765, .62, .014, .12, .005)), tam_chu(g, "chu-do", "XE LAM", (0, y1 + .1235, 1.825), .062, "sau", .5)
    b = hb.banh(R, .062, "duc", dia=False, nan=6)
    return lap_banh("xe-lam", g, [("banh-truoc", 0, yt, R, b), ("banh-sau-trai", .665, ys, R, b), ("banh-sau-phai", -.665, ys, R, b)], vl)


# ----- mượn xe số làm đầu kéo -----
def xoa(o, ham):
    """Xoá các mặt của vật có tâm nằm trong vùng ham(x, y, z) < 0."""
    import bmesh
    b = bmesh.new()
    b.from_mesh(o.data)
    C = np.array([f.calc_center_median() for f in b.faces])
    s = ham(*C.T)
    b.faces.ensure_lookup_table()
    bmesh.ops.delete(b, geom=[f for f, q in zip(b.faces, s) if q < 0], context="FACES")
    b.to_mesh(o.data)
    b.free()


def dau_may(vl, son, yem, ten):
    """Xe số bỏ bánh và đuôi sau, để gắn thùng. Trả về (thân, bánh trước)."""
    vat = muon(hb.xe_so, vl, son_nen=son, son_chinh=yem)
    than, truoc, sau = vat[0], *[next(o for o in vat if o.name.startswith(k)) for k in ("banh-truoc", "banh-sau")]
    bpy.data.objects.remove(sau)
    xoa(than, lambda x, y, z: np.where((y > .40) & (z < .665) & ~((y < .52) & (np.abs(x) < .06)), -1., 1.))
    xoa(than, lambda x, y, z: np.where(y > .70, -1., 1.))
    return than, truoc


def ghep_dau(ten, than, truoc, g, bx, vl):
    """Gộp thùng g vào đầu máy, thêm bánh."""
    vat = gop_than(than, g, vl)
    vat[0].name = vat[0].data.name = ten
    da = {}
    for t, x, y, R, b in bx:
        o = da[id(b)].copy() if id(b) in da else b.ra("banh", vl)
        if id(b) in da:
            bpy.context.scene.collection.objects.link(o)
        da.setdefault(id(b), o)
        o.name, o.location, o.parent = t, (x, y, R), vat[0]
        o.rotation_euler = (0, 0, np.pi if x < 0 else 0)
        vat.append(o)
    return vat


def thung_ho(g, son, y0, y1, w, z, cao, cot=4, nep_="son-trang"):
    """Thùng hở ba bên: sàn ván, khung sắt hộp, bửng tôn có gân. w: nửa rộng."""
    for i in range(int(2 * w / .13)):
        n = int(2 * w / .13)
        g.them("go", *hop_bo(-w + (i + .5) * 2 * w / n, (y0 + y1) / 2, z - .028, 2 * w / n - .006, y1 - y0, .028, .004))
    for s in (-1, 1):
        g.them(son, *hop_bo(s * w, (y0 + y1) / 2, z - .06, .045, y1 - y0 + .04, .06, .008))
        g.them(son, *hop_bo(s * w, (y0 + y1) / 2, z + .02, .016, y1 - y0 - .05, cao - .05, .005))
        for y in np.linspace(y0, y1, cot):
            g.them(son, *hop_bo(s * w, y, z - .01, .040, .040, cao + .01, .006))
        for k in (.33, .66):
            g.them(nep_, *hop_bo(s * (w + .010), (y0 + y1) / 2, z + cao * k - .02, .012, y1 - y0 - .06, .035, .004))
        g.them(son, *hop_bo(s * w, (y0 + y1) / 2, z + cao - .01, .045, y1 - y0 + .04, .035, .008))
    for y, s in ((y0, -1), (y1, 1)):
        g.them(son, *hop_bo(0, y, z - .06, 2 * w, .045, .06, .008)), g.them(son, *hop_bo(0, y, z + .02, 2 * w - .05, .016, cao - .05, .005)), g.them(son, *hop_bo(0, y, z + cao - .01, 2 * w, .045, .035, .008))
        for k in (.33, .66):
            g.them(nep_, *hop_bo(0, y + s * .010, z + cao * k - .02, 2 * w - .06, .012, .035, .004))


def xe_ba_gac(vl):
    """Ba gác máy: đầu xe máy, thùng sắt lát ván, chở gạo, chuối, thùng giấy và chiếc quạt."""
    than, truoc = dau_may(vl, "son-do", "son-trang", "xe-ba-gac")
    g, ys, R = Gom(), 1.62, .30
    y0, y1, w, z, cao = .78, 2.52, .58, .70, .30
    # khung nối, nhíp, cầu, xích truyền
    hai_khung(g, "son-xanh", muot([(.07, .10, .36), (.13, .42, .42), (.30, .80, .58), (.34, 1.2, .60), (.34, 2.46, .60)]), r=.024, n=9)
    hai_khung(g, "son-xanh", [(.09, .40, .62), (.30, .82, .62)], [(.13, .42, .42), (.12, .50, .64)], r=.018)
    khung(g, "son-xanh", [(-.30, .82, .60), (.30, .82, .60)], [(-.34, 1.2, .60), (.34, 1.2, .60)], [(-.34, 2.1, .60), (.34, 2.1, .60)], r=.018)
    khung(g, "sat", [(-.60, ys, R), (.60, ys, R)], r=.030)
    g.mem("sat", lambda P: cau(P, (0, ys, R), (.10, .12, .12)), (-.13, ys - .15, R - .15), (.13, ys + .15, R + .15), .022, 160)
    for i in range(3):
        k = .36 - i * .08
        hai_khung(g, "sat", [(.34, ys - k, .55 - i * .02), (.34, ys - k * .5, .46 - i * .022), (.34, ys, .435 - i * .022), (.34, ys + k * .5, .46 - i * .022), (.34, ys + k, .55 - i * .02)], r=.012, n=6)
    g.hai_ben("sat", *hop_bo(.34, ys, .30, .06, .07, .11, .01))
    xich(g, .09, (.16, .33), (ys, R), .045, .075), dia_rang(g, .09, ys, R, .072, "sat", 26, 4)
    thung_ho(g, "son-xanh", y0, y1, w, z, cao, 4)
    for s in (1, -1):  # chắn bùn, đèn, tấm chắn
        a = np.radians(np.linspace(10, 170, 13))
        mat_luoi(g, "nhua", np.stack([np.stack([np.full(13, s * x), ys + (R + .05) * np.cos(a), R + (R + .05) * np.sin(a)], 1) for x in (.565, .73)], 1), .008)
        g.them("nhua", *hop_bo(s * .50, y1 + .035, z - .05, .16, .03, .08, .01)), g.them("den-hau", *hop_bo(s * .535, y1 + .052, z - .04, .07, .014, .06, .01)), g.them("den-vang", *hop_bo(s * .46, y1 + .052, z - .04, .06, .014, .06, .01))
        g.them("cao-su", *hop_bo(s * .65, y1 - .52, .10, .15, .008, .30, .002))
    g.them("nhua", *hop_bo(0, y1 + .032, z - .055, .36, .012, .10, .004)), vt.tam_phang(g, "bien-trang", (0, y1 + .0395, z - .005), .34, .082, "sau")
    # hàng hoá
    for x, y, zz, b, d, h, do in ((-.30, 1.05, 0, .46, .40, .36, 0), (.26, 1.02, 0, .50, .36, .30, 3), (-.28, 1.03, .36, .38, .34, .28, 6), (.24, 1.03, .30, .40, .32, .26, -5)):
        P, T, N = hop_bo(0, 0, 0, b, d, h, .008)
        P, N = nghieng(P, N, do, "z")
        g.them("bia", P + [x, y, z + zz], T, N)
        P, T, N = hop_bo(0, 0, -.001, .05, d + .004, h + .004, .002)
        P, N = nghieng(P, N, do, "z")
        g.them("son-nga", P + [x, y, z + zz], T, N)
    for i, (x, y, zz, do) in enumerate(((-.27, 1.62, 0, 4), (.27, 1.60, 0, -5), (-.26, 2.18, 0, -3), (-.26, 1.70, .19, 8), (.25, 1.66, .19, 0), (-.05, 1.72, .37, 84))):
        bao_tai(g, x, y, z + zz, .44, .58, .20, ("vai-kem", "son-nga")[i % 2] if i != 2 else "vai-kem", do)
    buong_chuoi(g, .26, 2.18, z + .02)
    ro_tre(g, -.27, 2.20, z + .20, .21, .18, dau=("qua-cam", .040))
    d = Dan(g)
    for y in (1.40, 1.86):  # dây chằng căng sát hàng
        X = np.linspace(-w, w, 25)
        H = np.fmax(3 - d.cham(np.c_[X, np.full(25, y), np.full(25, 3.)], (0, 0, -1)), z + cao)
        k = [0]
        while k[-1] < 24:  # bao lồi phía trên
            k.append(max(range(k[-1] + 1, 25), key=lambda q: (H[q] - H[k[-1]]) / (X[q] - X[k[-1]])))
        g.them("day", *ong(np.c_[X, np.full(25, y), np.interp(X, X[k], H[k]) + .006], .008, 5))
    d = Dan(g)
    for p in ("trai", "phai"):
        d.chu("chu-vang", "BA GÁC MÁY", (1.65, z + .15), .060, p, 1.2, .012)
    b = hb.banh(R, .062, "duc", dia=False, nan=6)
    return ghep_dau("xe-ba-gac", than, truoc, g, [("banh-sau-trai", .645, ys, R, b), ("banh-sau-phai", -.645, ys, R, b)], vl)


def buong_chuoi(g, x, y, z, nai=5):
    """Buồng chuối xanh nằm dựng, mấy nải xếp quanh cuống."""
    g.them("la", *ong([(x, y, z), (x, y, z + .12 * nai + .10)], [.030, .022], 8))
    for i in range(nai):
        for j in range(9):
            a = j * TAU / 9 + i * .35
            r = .15 - .012 * i
            c, s = np.cos(a), np.sin(a)
            h = z + .06 + i * .115
            K = [(x + c * .025, y + s * .025, h), (x + c * r * .75, y + s * r * .75, h - .005), (x + c * r, y + s * r, h + .055), (x + c * r * .98, y + s * r * .98, h + .13)]
            g.them("qua-chuoi", *ong(K, [.010, .021, .021, .007], 6))


def xe_loi(vl):
    """Xe lôi miền Tây: xe máy kéo thùng khách hai bánh có mui, ghế nệm, hông sơn hoa văn."""
    vat = muon(hb.xe_so, vl, son_nen="son-xanh-ngoc", son_chinh="son-trang")
    than = vat[0]
    xoa(than, lambda x, y, z: np.where((y > .86) & (z < .58), -1., 1.))
    banh = [o for o in vat[1:]]
    g, ys, R = Gom(), 1.98, .335
    son, w, y0, y1, z = "son-do", .56, 1.28, 2.72, .52
    # càng nối: ống uốn từ thùng lên chốt sau yên
    hai_khung(g, son, muot([(.40, 1.45, .47), (.34, 1.22, .50), (.16, 1.05, .74), (.03, .93, .80)]), r=.021)
    khung(g, "chrome", [(0, .90, .70), (0, .90, .86)], r=.022), khung(g, "sat", [(-.06, .84, .725), (.06, .84, .725)], [(0, .78, .715), (0, .93, .73)], r=.013)
    khung(g, son, [(-.34, 1.22, .50), (.34, 1.22, .50)], r=.016)
    # gầm, trục, nhíp
    for s in (-1, 1):
        g.them("sat", *hop_bo(s * .40, (y0 + y1) / 2, .445, .05, y1 - y0, .06, .008))
    khung(g, "sat", [(-.70, ys, R), (.70, ys, R)], r=.020)
    hai_khung(g, "sat", [(.40, ys - .34, .45), (.40, ys, .37), (.40, ys + .34, .45)], [(.40, ys - .22, .432), (.40, ys, .352), (.40, ys + .22, .432)], r=.012, n=6)
    # sàn, hai hông lượn, lưng, vách trước thấp
    for i in range(9):
        g.them("go", *hop_bo(-w + (i + .5) * 2 * w / 9, (y0 + y1) / 2, .50, 2 * w / 9 - .006, y1 - y0, .025, .004))
    hong = bo_goc([(y0, .50), (y0, .86), (y0 + .22, .98), (y0 + .52, .90), (y1 - .52, .92), (y1 - .22, 1.18), (y1, 1.20), (y1, .50)], .08, 5)
    for s in (1, -1):
        tam_day(g, son, hong, s * (w - .013), s * (w + .013))
        g.them("chrome", *ong(np.c_[np.full(len(hong), s * w), hong], .013, 7, kin=True, len_=(1, 0, 0)))
        o = (hong - hong.mean(0)) * [.88, .74] + hong.mean(0)
        g.them("son-vang", *ong(np.c_[np.full(len(o), s * (w + .014)), o], .005, 5, kin=True, len_=(1, 0, 0)))
        for y, r in ((ys, .105), (y0 + .22, .060), (y1 - .20, .060)):  # hoa sen vẽ hông
            for a in range(8):
                q = a * TAU / 8
                K = np.array([(0, .25), (.35, .55), (0, 1.0), (-.35, .55)]) * r
                c, n = np.cos(q), np.sin(q)
                K = np.c_[K[:, 0] * c - K[:, 1] * n, K[:, 0] * n + K[:, 1] * c]
                x = s * (w + .0145)
                P = np.c_[np.full(4, x), y + K[:, 0], .735 + K[:, 1]]
                T = np.array([[0, 1, 2], [0, 2, 3]])
                g.them("chu-vang" if a % 2 else "chu-trang", P, T if s > 0 else T[:, ::-1], np.tile([s * 1., 0, 0], (4, 1)))
    tam_day(g, son, bo_goc([(-w, .50), (w, .50), (w, 1.20), (w - .16, 1.30), (-w + .16, 1.30), (-w, 1.20)], .08), y1 - .013, y1 + .013, "y")
    g.them("chrome", *ong(muot([(-w, y1, 1.19), (-w + .16, y1, 1.305), (0, y1, 1.32), (w - .16, y1, 1.305), (w, y1, 1.19)]), .014, 8))
    # hai băng ghế quay mặt vào nhau
    g.them(son, *hop_bo(0, y1 - .24, .52, 2 * w - .04, .42, .24, .01)), nem_mui(g, "da-do", (0, y1 - .26, .76), 2 * w - .05, .46, .12, (6, 3)), nem_mui(g, "da-do", (0, y1 - .035, 1.05), 2 * w - .06, .40, .08, (6, 2), 82)
    g.them(son, *hop_bo(0, y0 + .15, .52, 2 * w - .04, .28, .20, .01)), nem_mui(g, "da-do", (0, y0 + .16, .72), 2 * w - .05, .32, .09, (6, 2))
    # cọc, mui, diềm
    for s in (1, -1):
        khung(g, "chrome", [(s * w, y0 + .05, .88), (s * w, y0 + .05, 1.86)], [(s * w, y1 - .04, 1.16), (s * w, y1 - .04, 1.86)], [(s * w, y0 + .05, 1.86), (s * w, y1 - .04, 1.86)], r=.014)
        khung(g, "chrome", [(s * w, y0 + .05, 1.16), (s * w, y0 + .60, 1.10), (s * w, y1 - .04, 1.24)], r=.011)
    ym0, ym1 = y0 - .18, y1 + .14
    x_, h_ = mui_vom(g, "vai-xanh", ym0, ym1, .64, 1.86, .15, .010, .03, .006, so=3)
    for y in (y0 + .05, (y0 + y1) / 2, y1 - .04):
        g.them("chrome", *ong(np.c_[x_[2:-2], np.full(len(x_) - 4, y), h_[2:-2] - .020], .011, 6, len_=(0, 1, 0)))
    # diềm vàng răng cưa bốn phía
    def diem_(A, B, ra):
        n = 6 * int(np.linalg.norm(np.subtract(B, A)) / .10) + 1
        t = np.linspace(0, 1, n)[:, None]
        P = np.asarray(A, float) * (1 - t) + np.asarray(B, float) * t + np.asarray(ra) * .004
        Q = P - np.array([0, 0, 1]) * (.07 + .030 * np.abs(np.sin(np.arange(n) * np.pi / 6)))[:, None]
        mat_luoi(g, "son-vang", np.stack([P, Q], 1), .004)
    for s in (1, -1):
        diem_((s * .644, ym0, 1.835), (s * .644, ym1, 1.835), (s, 0, 0))
    for y, s in ((ym0, -1), (ym1, 1)):
        n = 49
        x = np.linspace(-.64, .64, n)
        h = 1.86 + .15 * (1 - np.abs(x / .64) ** 2.6) + .004
        P = np.c_[x, np.full(n, y + s * .004), h]
        Q = P - np.array([0, 0, 1]) * (.075 + .030 * np.abs(np.sin(np.arange(n) * np.pi / 6)))[:, None]
        mat_luoi(g, "son-vang", np.stack([P, Q], 1), .004)
    # chắn bùn, đèn, biển
    q = Gom()
    hb.chan_bun(q, son, ys, R, R + .012, 6, 174, .045, 480, 5)
    k = dau = 0
    for P, T, N in zip(q.P, q.T, q.N):
        for s in (1, -1):
            g.them(q.vl[q.M[dau]], P + [s * .67, 0, 0], T - k, N)
        k, dau = k + len(P), dau + len(T)
    hai_khung(g, "sat", [(w, ys - .02, .74), (.66, ys, .70)], [(.67, ys + .33, .42), (w, ys + .40, .50)], [(.67, ys - .33, .42), (w, ys - .40, .50)], r=.008, n=6)
    for s in (1, -1):
        g.them("den-hau", *hop_bo(s * .44, y1 + .026, .60, .09, .03, .06, .012)), g.them("den-vang", *hop_bo(s * .33, y1 + .026, .60, .08, .03, .06, .012))
    g.them("nhua", *hop_bo(0, y1 + .020, .575, .36, .012, .10, .004)), vt.tam_phang(g, "bien-vang", (0, y1 + .0275, .625), .34, .082, "sau")
    tam_chu(g, "chu-vang", "XE LÔI CHÂU ĐỐC", (0, y1 + .0150, 1.02), .068, "sau", .92)
    tam_chu(g, "chu-trang", "KÍNH MỜI QUÝ KHÁCH", (0, y1 + .0150, .88), .042, "sau", .9)
    b = hb.banh(R, .040, "cam", dia=False)
    o = gop_than(than, g, vl)
    o[0].name = o[0].data.name = "xe-loi"
    m = b.ra("banh", vl)
    for i, s in enumerate((1, -1)):
        c = m if not i else m.copy()
        if i:
            bpy.context.scene.collection.objects.link(c)
        c.name, c.location, c.parent = f"banh-thung-{('trai', 'phai')[i]}", (s * .67, ys, R), o[0]
        o.append(c)
    return o


import nen  # noqa: E402
nen.MAU.update({"qua-cam": ("#e07a14", .45, 0), "qua-chuoi": ("#8fa83a", .55, 0)})

BA = "xe-co/xe-may-xe-dap/"
MAU_XE = {
    BA + "xich-lo": (xich_lo, {"game": True, "nhe": {"han": 6000, "o_mau": "son-xanh-la"}}),
    BA + "xe-lam": (xe_lam, {"game": True, "nhe": {"han": 6000, "o_mau": "son-xanh-nhat"}}),
    BA + "xe-ba-gac": (xe_ba_gac, {"nhe": {"han": 5000}}),
    BA + "xe-loi": (xe_loi, {"nhe": {"han": 6000}}),
}
