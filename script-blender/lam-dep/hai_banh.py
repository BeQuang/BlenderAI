"""Xe máy và xe đạp: tay ga, tay ga cổ, xe số, xe côn tay, mô tô thể thao, xe đạp. Kiểu dáng tự nghĩ. Mũi xe nhìn về -y."""
import bpy
import numpy as np
from khoi_mem import Gom, buoc, cau, chuan, cong, da_giac, giao, hop, hop_bo, hop_lai, nghieng, ong, que, tien, tru
from van_tai import Vo, tam_phang

VONG = np.arange(40) * np.pi / 20


def banh(R=.285, w=.050, kieu="duc", dia=True, nan=5):
    """Một bánh, trục x, tâm ở gốc. kieu: "duc" (mâm đúc), "cam" (nan căm), "dap" (bánh xe đạp)."""
    g = Gom()
    if kieu == "dap":
        g.them("lop", *tien([(R - .034, -.010), (R - .020, -.018), (R - .006, -.014), (R, 0), (R - .006, .014), (R - .020, .018), (R - .034, .010)], 48, "x"))
        g.them("chrome", *tien([(R - .046, .010), (R - .030, .013), (R - .030, -.013), (R - .046, -.010), (R - .046, .010)][::-1], 48, "x"))
        moay, so_cam, r0, day = .055, 28, R - .040, .0013
    else:
        a = w / .05
        g.them("lop", *tien([(R - .075, -.030 * a), (R - .060, -.046 * a), (R - .030, -.050 * a), (R - .010, -.034 * a), (R - .012, -.031 * a), (R - .012, -.027 * a), (R - .003, -.022 * a), (R, -.004), (R - .008, -.002), (R - .008, .002), (R, .004), (R - .003, .022 * a), (R - .012, .027 * a), (R - .012, .031 * a), (R - .010, .034 * a), (R - .030, .050 * a), (R - .060, .046 * a), (R - .075, .030 * a)], 40, "x", gay=35))
        vanh = "chrome" if kieu == "cam" else "mam"
        g.them(vanh, *tien([(R - .098, -.018 * a), (R - .092, -.032 * a), (R - .070, -.040 * a), (R - .070, .040 * a), (R - .092, .032 * a), (R - .098, .018 * a), (R - .098, -.018 * a)], 40, "x", gay=60))
        moay, so_cam, r0, day = .045 * a, 32, R - .095, .0021
    g.them("mam" if kieu == "duc" else "bac", *tien([(0, -moay), (.030, -moay), (.034, -moay * .6), (.022, -moay * .4), (.022, moay * .4), (.034, moay * .6), (.030, moay), (0, moay)], 18, "x"))
    if kieu == "duc":
        def f(P):
            r, t = np.hypot(P[:, 1], P[:, 2]), np.arctan2(P[:, 2], P[:, 1]) + .9 * np.clip(np.hypot(P[:, 1], P[:, 2]) - .04, 0, 1)
            b = np.abs((t + np.pi / nan) % (2 * np.pi / nan) - np.pi / nan)
            q = np.abs(r * np.sin(b) - .010) - (.0075 + .010 * np.exp(-((r - .04) / .02) ** 2) + .008 * np.exp(-((r - r0) / .02) ** 2))
            return giao(giao(q, r - r0 - .004, .006), np.abs(P[:, 0]) - .014 + .02 * r, .006)
        g.mem("mam", f, (-.03, -r0 - .02, -r0 - .02), (.03, r0 + .02, r0 + .02), .0055, 900)
    else:
        for i in range(so_cam):
            a, s = 2 * np.pi * i / so_cam, 1 if i % 2 else -1
            b = a + (.5 if (i // 2) % 2 else -.5)
            g.them("chrome", *ong([(s * moay * .8, .028 * np.cos(b), .028 * np.sin(b)), (0, r0 * np.cos(a), r0 * np.sin(a))], day, 4, len_=(1, 0, 0), nap=False))
    if dia:
        x = moay * .8 + .012
        g.them("bac", *tien([(.052, x - .003), (.112, x - .003), (.112, x + .003), (.052, x + .003), (.052, x - .003)], 32, "x", gay=60))
        for i in range(10):
            a = i * np.pi / 5
            g.them("den-bong", *tien([(.006, 0), (0, .001)], 6, "x", (x + .003, .082 * np.cos(a), .082 * np.sin(a))))
    return g


def lap(ten, g, bx, vat_lieu):
    """Thân và hai bánh rời để game cho lăn. bx: [(tên, y, bán kính, lưới bánh)]."""
    than, vat = g.ra(ten, vat_lieu), []
    for t, y, R, b in bx:
        o = b if isinstance(b, bpy.types.Object) else b.ra("banh", vat_lieu)
        if any(o is x for x in vat):
            o = o.copy()
            bpy.context.scene.collection.objects.link(o)
        o.name, o.location, o.parent = t, (0, y, R), than
        vat.append(o)
    return [than, *vat]


def hai_banh_giong(ten, g, y0, y1, R, b, vat_lieu):
    b = b.ra("banh", vat_lieu)
    return lap(ten, g, [("banh-truoc", y0, R, b), ("banh-sau", y1, R, b)], vat_lieu)


def chan_bun(g, vl, y, z, R, a0, a1, w, con=600, bung=2.6):
    """Chắn bùn ôm bánh từ góc a0 tới a1 (độ, 0 là phía sau, 90 là trên)."""
    a0, a1 = np.radians([a0, a1])

    def f(P):
        r, a = np.hypot(P[:, 1] - y, P[:, 2] - z), np.arctan2(P[:, 2] - z, P[:, 1] - y)
        a = np.where(a < -np.pi / 2, a + 2 * np.pi, a)
        d = np.abs(r - (R + .012 - bung * P[:, 0] ** 2)) - .0035
        return giao(giao(d, np.abs(P[:, 0]) - w, .004), np.maximum(a0 - a, a - a1) * R, .02)
    g.mem(vl, f, (-w - .01, y - R - .03, z - R - .03), (w + .01, y + R + .03, z + R + .03), .0065, con)


def den_pha(g, c, r=.075, nghieng_=0, vo="chrome", sau=.10):
    """Đèn pha tròn có vỏ, nhìn về -y."""
    c = np.asarray(c, float)
    for vl, H, n in ((vo, [(r * 1.05, 0), (r * 1.10, .012), (r * 1.02, .045), (r * .72, sau * .85), (0, sau)], 24), ("chrome", [(r * .96, .004), (r * 1.0, -.010), (r * 1.09, -.006), (r * 1.10, .012)], 24),
                     ("den-trang", [(0, -.016), (r * .5, -.013), (r * .97, 0)], 24)):
        P, T, N = tien(H, n, "y")
        P, N = nghieng(P, N, nghieng_, "x")
        g.them(vl, P + c, T, N)


def guong(g, c, x=.26, cao=.20, tron=True, vl="chrome"):
    """Hai gương chiếu hậu. c: gốc cần gương bên +x."""
    c = np.asarray(c, float)
    d = np.array([x, c[1] + .015, c[2] + cao])
    g.hai_ben(vl, *ong([c, [c[0] + .015, c[1] - .015, c[2] + cao * .55], d], .0045, 6))
    r = [.052, .058] if tron else [.070, .040]
    P, T, N = tien([(1.0, .0), (1.03, -.006), (.94, -.016), (.5, -.026), (0, -.028)][::-1], 20, "y")
    g.hai_ben(vl if tron else "nhua", P * [r[0], 1, r[1]] + d + [0, 0, r[1]], T, N)
    P, T, N = tien([(1.0, 0), (0, .001)], 20, "y")
    g.hai_ben("guong", P * [r[0], 1, r[1]] + d + [0, 0, r[1]], T, N)


def tay_lai(g, y, z, rong=.33, len_=.0, lui=.09, r=.011):
    """Ghi-đông, bao tay, tay phanh. y, z: chỗ kẹp ở giữa."""
    g.hai_ben("chrome", *ong([(0, y, z), (.07, y, z), (.15, y - .01, z + len_), (rong - .11, y + lui * .6, z + len_), (rong, y + lui, z + len_ - .01)], r, 8))
    a, b = np.array([rong - .115, y + lui * .62, z + len_]), np.array([rong + .005, y + lui * 1.02, z + len_ - .01])
    d = b - a
    g.hai_ben("nhua", *ong([a, a + d * .06, a + d * .1, a + d * .9, a + d * .96, b], [.021, .021, .0165, .0165, .020, .017], 10))
    g.hai_ben("nhua", *ong([a - d * .32, a - d * .05], .019, 8))
    g.hai_ben("bac", *ong([a - d * .1 + [0, -.02, 0], a + d * .25 + [0, -.052, -.004], a + d * .95 + [0, -.045, -.008]], [.006, .0055, .0045], 6, det=(1, .6)))


def dong_ho(g, c, r=.045, do=-35):
    """Mặt đồng hồ quay về người lái."""
    for vl, H in (("chrome", [(r * .7, -.035), (r, -.02), (r * 1.05, 0), (r * .98, .005), (r * .94, .001)]), ("den-bong", [(r * .95, .001), (0, .0015)])):
        P, T, N = tien(H, 20)
        P, N = nghieng(P, N, do, "x")
        g.them(vl, P + c, T, N)
    a = np.linspace(-2.2, .4, 7)
    for t in a:
        q = np.array([(r * k * np.sin(t + .9), r * k * np.cos(t + .9), .003) for k in (.68, .86)])
        q, _ = nghieng(q, q, do, "x")
        g.them("trang", *ong(q + c, .0014, 4))


def giam_xoc(g, a, b, r=.026, vong=9):
    """Giảm xóc lò xo hai bên từ a lên b."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = b - a
    g.hai_ben("chrome", *ong([a, a + d * .35], r * .75, 10)), g.hai_ben("bac", *ong([a, b], r * .32, 8))
    g.hai_ben("nhua", *ong([a + d * .85, b], r * 1.0, 10))
    t = np.linspace(0, 1, vong * 8)
    u, w = chuan(np.cross(d, [1., 0, 0])[None])[0], np.array([1., 0, 0])
    g.hai_ben("chrome", *ong(a + d * (.30 + .56 * t)[:, None] + r * .95 * (np.cos(t * vong * 2 * np.pi)[:, None] * u + np.sin(t * vong * 2 * np.pi)[:, None] * w), r * .20, 4, len_=(0, 1, .3)))


def phuoc(g, y0, z0, y1, z1, x=.075, r=.0165, vo="bac"):
    """Phuộc ống lồng từ trục bánh (y0, z0) lên cổ lái (y1, z1)."""
    a, b = np.array([x, y0, z0]), np.array([x, y1, z1])
    d = b - a
    g.hai_ben(vo, *ong([a - d * .04, a, a + d * .42, a + d * .44], [r * 1.0, r * 1.5, r * 1.5, r * 1.15], 12))
    g.hai_ben("chrome", *ong([a + d * .42, b], r, 12))
    for t in (.70, .96):
        c = a + d * t
        g.them("sat", *hop_bo(0, c[1], c[2] - .015, 2 * x + .07, .055, .032, .010))
    g.them("bac", *ong([[-x - .02, y0, z0], [x + .02, y0, z0]], .010, 8))


def bo_xa(g, diem, r, dai0, vl="chrome", x=-1):
    """Cổ pô theo các điểm rồi tới ống giảm thanh dài `dai0` điểm cuối."""
    D = np.asarray(diem, float)
    g.them(vl, *ong(D[:-dai0 + 1 or None], .017, 8))
    a, b = D[-dai0], D[-1]
    d = b - a
    g.them(vl, *ong([a, a + d * .06, a + d * .12, a + d * .9, a + d * .97, b], [.018, r * .8, r, r * 1.05, r * .95, r * .70], 14))
    g.them("den-bong", *ong([b - d * .02, b + d * .012], r * .45, 10))


def may_xang(g, y, z, canh=6, dung=True):
    """Cụm máy: các-te, nắp máy tròn, xi-lanh có cánh tản nhiệt."""
    f = lambda P: hop_lai(hop(P, (0, y + .05, z), (.105, .155, .085), .05), que(P, (-.09, y - .05, z - .01), (.09, y - .05, z - .01), .080), .03)
    g.mem("bac", f, (-.2, y - .22, z - .16), (.2, y + .26, z + .16), .011, 900)
    for s in (-1, 1):
        for yy, r in ((y - .04, .070), (y + .12, .052)):
            P, T, N = tien([(r, .0), (r, .020), (r * .88, .030), (r * .3, .034), (0, .034)], 20, "x")
            g.them("mam", P * [s, 1, 1] + [s * .100, yy, z], T[:, ::s], N * [s, 1, 1])
            for i in range(5):
                a = i * 2 * np.pi / 5
                P, T, N = tien([(.005, 0), (.005, .004), (0, .005)], 6, "x")
                g.them("chrome", P * [s, 1, 1] + [s * .122, yy + r * .86 * np.cos(a), z + r * .86 * np.sin(a)], T[:, ::s], N * [s, 1, 1])
    d, u = (np.array([0, -.20, .98]), np.array([0, .98, .20])) if dung else (np.array([0, -.99, .12]), np.array([0, .12, .99]))
    c = np.array([0, y - .02, z + .07]) if dung else np.array([0, y - .10, z + .01])
    q = Gom()
    q.them("bac", *hop_bo(0, 0, 0, .10, .10, .16, .02))
    for i in range(canh):
        q.them("mam", *hop_bo(0, 0, .02 + i * .024, .145, .145, .009, .004))
    q.them("bac", *hop_bo(0, 0, .02 + canh * .024, .125, .13, .05, .02))
    M = np.array([[1, 0, 0], u * (1 if dung else -1), d]).T
    if np.linalg.det(M) < 0:
        M[:, 1] *= -1
    q.P, q.N = [P @ M.T + c for P in q.P], [N @ M.T for N in q.N]
    g.them_gom(q)


def chan_chong(g, y, z):
    g.them("sat", *ong([(.09, y, z), (.16, y + .06, .05), (.19, y + .08, .012)], .008, 6)), g.them("sat", *ong([(.18, y + .05, .010), (.21, y + .11, .010)], .010, 6))
    g.hai_ben("sat", *ong([(.05, y - .02, z), (.20, y - .02, z - .005)], .009, 6)), g.hai_ben("nhua", *ong([(.14, y - .02, z), (.215, y - .02, z)], .016, 8))


def duoi_xe(g, y, z, bien=True, do=-18):
    """Đèn hậu, xi-nhan, biển số sau."""
    g.mem("den-do", lambda P: giao(cau(P, (0, y, z), (.060, .040, .032)), y - .012 - P[:, 1], .006), (-.08, y - .05, z - .05), (.08, y + .06, z + .05), .006, 200)
    for s in (-1, 1):
        g.them("sat", *ong([(s * .05, y - .02, z - .01), (s * .11, y - .02, z - .01)], .005, 5))
        g.mem("den-vang", lambda P: cau(P, (s * .125, y - .02, z - .01), (.022, .030, .020)), (s * .125 - .04, y - .06, z - .05), (s * .125 + .04, y + .03, z + .03), .006, 100)
    if bien:
        P, T, N = hop_bo(0, y + .02, z - .20, .165, .008, .115, .004)
        P, N = nghieng(P, N, do, "x", (0, y + .02, z - .09))
        g.them("nhua", P, T, N)
        q = Gom()
        tam_phang(q, "bien-so", (0, y + .0248, z - .143), .155, .06, "sau")
        q.P[0], q.N[0] = nghieng(q.P[0], np.asarray(q.N[0], float), do, "x", (0, y + .02, z - .09))
        g.them_gom(q)


# ----- tay ga -----
def tay_ga(vat_lieu):
    """Tay ga hiện đại: yếm nhọn, đèn đôi, thân sau vuốt, mâm đúc."""
    g, y0, y1, R = Gom(), -.665, .600, .262

    # đầu đèn và yếm
    def yem(P):
        x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
        truoc = -.565 + .62 * np.clip(z - .55, 0, 1) * .55 - .05 * np.clip(.55 - z, 0, 1) + 2.6 * x * x
        rong = np.interp(z, [.26, .40, .62, .80, .92], [.120, .165, .205, .190, .120])
        d = giao(giao(truoc - y, y - truoc - np.interp(z, [.3, .6, .9], [.045, .10, .13]), .03), giao(x - rong, giao(.27 - z, z - .93, .04), .05), .035)
        return tru(d, np.hypot(y - y0, z - R) - R - .040, .02)
    v = Vo(g, yem, (-.02, -.75, .2), (.26, -.05, 1.0), .0068)
    v.tach("den-bong", lambda x, y, z: np.where(y < -.2, da_giac(x, z, [(-.1, .655), (.045, .655), (.165, .745), (.150, .80), (.05, .73), (-.1, .73)], .008), 1.), 240, .010, .004)
    v.tach("son-chinh", lambda x, y, z: np.where(y < -.2, da_giac(x, z, [(-.1, .30), (.10, .32), (.140, .46), (.06, .58), (-.1, .58)], .01), 1.), 360, .006, .004)
    v.tam("son-nen", v.P, v.T, 1900, .006)
    for s in (-1, 1):
        X = np.linspace(.035, .145, 6) * s
        K = v.cham(np.c_[X, np.full(6, -2), .690 + .62 * (np.abs(X) - .03)], (0, 1, 0), .004, 2)
        g.them("den-trang", *ong(K, .012, 8, det=(.6, 1)))
    v.tem("huy-hieu", (0, .535), .105, .105, "truoc", .004)
    # cụm tay lái
    dau = lambda P: giao(cau(P, (0, -.262, .985), (.155, .105, .072)), -P[:, 2] + .925, .02)
    g.mem("son-nen", dau, (-.18, -.4, .88), (.18, -.12, 1.08), .009, 600)
    g.mem("den-bong", lambda P: giao(cau(P, (0, -.262, .985), (.160, .110, .076)), giao(da_giac(P[:, 0], P[:, 2], [(-.09, .955), (.09, .955), (.12, 1.0), (-.12, 1.0)], .01), P[:, 1] + .28, .005), .004), (-.18, -.4, .9), (.18, -.2, 1.05), .006, 260)
    dong_ho(g, (0, -.222, 1.052), .048, -30)
    tay_lai(g, -.245, .985, .325, .02, .05)
    guong(g, (.17, -.235, 1.0), .25, .17, False, "nhua")
    # sàn để chân, thân sau
    g.mem("nhua", lambda P: hop_lai(hop(P, (0, -.17, .285), (.125, .26, .045), .03), hop(P, (0, -.40, .45), (.13, .03, .20), .025), .05), (-.16, -.48, .2), (.16, .12, .68), .010, 700)
    for i in range(6):
        g.hai_ben("sat", *hop_bo(.035 + .035 * (i % 3), -.23 + .16 * (i // 3), .327, .018, .13, .006, .002))

    def than(P):
        x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
        tren = np.interp(y, [0, .1, .5, .8, 1.0], [.70, .725, .745, .80, .84])
        duoi = np.interp(y, [0, .08, .35, .6, .9], [.26, .30, .42, .56, .71])
        rong = np.interp(y, [0, .1, .35, .62, .9], [.120, .150, .172, .150, .065]) - .25 * np.clip(.62 - z, 0, 1) ** 2
        d = giao(giao(z - tren, duoi - z, .07), giao(x - rong, giao(.035 - y + .25 * (z - .3), y - .90, .05), .06), .07)
        return d - .006 * np.exp(-((z - .60 - .16 * (y - .3)) / .02) ** 2)
    v = Vo(g, than, (-.02, -.05, .2), (.22, 1.0, .95), .0075)
    v.tach("son-chinh", lambda x, y, z: np.where(x > .03, np.maximum(z - (.50 + .33 * (y - .1)), .05 - y), 1.), 700, .006, .005)
    v.tam("son-nen", v.P, v.T, 1800, .006)
    v.tem("ten-hang", (.46, .665), .30, .075, "trai", .003), v.tem("ten-hang", (.46, .665), .30, .075, "phai", .003)

    def yen(P):
        x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
        t = .785 + .055 * buoc(y, .36, .46) + .02 * np.clip(-(y - .1), 0, 1)
        return giao(giao(z - t + .9 * x * x, .715 + .06 * np.clip(y, 0, 1) - z, .03), giao(x - np.interp(y, [.02, .2, .5, .85], [.075, .125, .140, .085]), giao(.01 - y, y - .84, .04), .05), .045)
    g.mem("trong", yen, (-.2, -.05, .65), (.2, .95, .95), .010, 1100)
    g.them("bac", *ong([(-.10, .66, .80), (-.115, .84, .855), (-.05, .93, .875), (.05, .93, .875), (.115, .84, .855), (.10, .66, .80)], .012, 8))
    duoi_xe(g, .885, .745)
    # máy, giảm xóc, pô, chắn bùn
    g.mem("bac", lambda P: hop_lai(hop(P, (.115, .42, .29), (.032, .20, .060), .03), giao(np.hypot(P[:, 1] - y1, P[:, 2] - .275) - .085, np.abs(P[:, 0] - .115) - .03, .02), .05), (.06, .18, .16), (.17, .72, .4), .009, 600)
    giam_xoc(g, (.115, y1 + .01, .32), (.105, .54, .60), .024, 7)
    bo_xa(g, [(-.06, .22, .24), (-.12, .34, .20), (-.145, .45, .235), (-.155, .86, .335)], .048, 2, "den-bong")
    g.them("chrome", *hop_bo(-.198, .66, .265, .012, .28, .055, .006))
    chan_bun(g, "nhua", y1, R, R + .008, 20, 118, .055), chan_bun(g, "son-nen", y0, R, R + .012, 28, 168, .058)
    g.hai_ben("bac", *ong([(.070, y0, R), (.074, -.60, .36), (.055, -.52, .52)], [.018, .016, .013], 8))
    g.them("nhua", *ong([(0, .78, .62), (0, .90, .50), (0, .93, .42)], [.05, .035, .03], 6, det=(1.6, .3)))
    chan_chong(g, .10, .22)
    return hai_banh_giong("tay-ga", g, y0, y1, R, banh(R, .052, "duc", nan=5), vat_lieu)


def tay_ga_co(vat_lieu):
    """Tay ga cổ: đèn tròn trên ghi-đông, hông phồng, viền crôm, yên hai cục."""
    g, y0, y1, R = Gom(), -.625, .575, .235

    def yem(P):
        x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
        tam = -.405 + .20 * (z - .35) + .25 * np.clip(.36 - z, 0, 1) * 2 + .9 * x * x
        rong = np.interp(z, [.22, .32, .55, .75, .88], [.135, .205, .215, .185, .10])
        return giao(giao(np.abs(y - tam) - .011, x - rong, .01), giao(.235 - z, z - .90, .03), .03)
    v = Vo(g, yem, (-.02, -.55, .15), (.26, -.1, .95), .0065)
    v.tam("son-nen", v.P, v.T, 1500, 0)
    z = np.linspace(.27, .84, 14)
    K = np.c_[np.interp(z, [.22, .32, .55, .75, .88], [.135, .205, .215, .185, .10]), -.405 + .20 * (z - .35) + .5 * np.clip(.36 - z, 0, 1), z]
    K[:, 1] += .9 * K[:, 0] ** 2
    g.hai_ben("chrome", *ong(K, .011, 7))
    # sống mũi giữa yếm, mang phù hiệu
    f = lambda P: giao(cau(P * [1, 1, .36], (0, -.415, .60 * .36), (.062, .070, .105)), P[:, 1] + .36, .02)
    g.mem("son-nen", f, (-.08, -.52, .28), (.08, -.3, .92), .007, 500)
    P, T, N = tien([(.044, -.003), (.044, .005), (.040, .007), (0, .007)], 24, "y")
    g.them("chrome", P * [1, -1, 1] + [0, -.480, .70], T[:, ::-1], N * [1, -1, 1])
    tam_phang(g, "huy-hieu", (0, -.4885, .70), .080, .080, "truoc")
    # đầu đèn trên ghi-đông
    g.mem("son-nen", lambda P: hop_lai(cau(P, (0, -.335, .985), (.092, .120, .080)), giao(cau(P, (0, -.30, .975), (.20, .055, .045)), np.abs(P[:, 0]) - .19, .02), .05), (-.22, -.48, .87), (.22, -.2, 1.09), .009, 800)
    den_pha(g, (0, -.466, .985), .070, -4, "son-nen", .05)
    dong_ho(g, (0, -.285, 1.052), .046, -28)
    tay_lai(g, -.30, .975, .33, .015, .07)
    guong(g, (.18, -.285, .99), .27, .16)
    # sàn, thân giữa, hai hông phồng
    g.mem("son-nen", lambda P: hop_lai(hop(P, (0, -.13, .262), (.165, .26, .030), .028), giao(cau(P, (0, .30, .47), (.115, .40, .28)), giao(.02 - P[:, 1], .24 - P[:, 2], .03), .04), .06), (-.2, -.42, .2), (.2, .76, .78), .011, 1500)
    for i in range(3):
        g.hai_ben("nhua", *ong([(.04 + .045 * i, -.34, .295), (.04 + .045 * i, .02, .295)], .008, 5)), g.hai_ben("chrome", *ong([(.04 + .045 * i, -.35, .294), (.04 + .045 * i, -.335, .294)], .0095, 6))
    hong = lambda P: giao(cau(P * [1, 1, 1], (.105, .50, .43), (.110, .325, .195)), .06 - P[:, 0], .02)
    g.mem("son-nen", hong, (.04, .14, .2), (.24, .86, .66), .009, 800, True)
    a = np.linspace(.12, np.pi - .12, 18)
    g.hai_ben("chrome", *ong(np.c_[.150 + .055 * np.sin(a), .50 + .29 * np.cos(a), .43 + .030 - .03 * np.sin(a)], .007, 6, det=(1, .7)))
    for i in range(4):
        g.hai_ben("den-bong", *ong([(.196 - .004 * i, .60 + i * .035, .36), (.199 - .008 * i, .61 + i * .035, .40)], .006, 5))
    for s, p in ((1, "trai"), (-1, "phai")):
        tam_phang(g, "ten-hang", (s * .2165, .44, .535), .22, .055, p)
        g.P[-1][2:, 0] -= s * .024
    # yên hai cục, giá sau
    for y, w in ((.17, .125), (.50, .130)):
        g.mem("da", lambda P: giao(cau(P, (0, y, .765), (w, .165, .062)), .745 - P[:, 2], .02), (-.15, y - .19, .7), (.15, y + .19, .86), .009, 420)
        P, T, N = tien([(.98, .0), (1.02, .006), (.98, .012)], 24)
        g.them("chrome", P * [w, .165, 1] + [0, y, .742], T, N)
        for s in (-1, 1):
            g.them("chrome", *ong([(s * .06, y + .06, .66), (s * .06, y + .06, .745)], .014, 8))
    for x in (-.07, 0, .07):
        g.them("chrome", *ong([(x, .70, .72), (x, .94, .735)], .007, 6))
    g.them("chrome", *ong([(-.10, .70, .72), (-.10, .93, .735), (.10, .93, .735), (.10, .70, .72)], .008, 6))
    g.hai_ben("chrome", *ong([(.08, .75, .725), (.06, .72, .60)], .007, 6))
    g.mem("son-nen", lambda P: giao(np.abs(np.hypot(P[:, 1] - .54, P[:, 2] - .33) - .295 + 1.2 * P[:, 0] ** 2) - .006, giao(np.abs(P[:, 0]) - .085, giao(.40 - P[:, 1], .22 - P[:, 2], .02), .02), .01), (-.1, .38, .2), (.1, .86, .66), .008, 500)
    duoi_xe(g, .845, .50, do=-8)
    chan_bun(g, "son-nen", y0, R + .01, R + .030, 5, 172, .075, 900, 5.5)
    g.them("chrome", *ong([(0, y0 - .06, 2 * R + .035), (0, y0 - .16, 2 * R - .01), (0, y0 - .24, R + .14)], [.004, .010, .004], 6))
    g.them("bac", *ong([(.0, -.40, .55), (.085, -.50, .42), (.085, y0, R)], [.022, .02, .016], 8))
    bo_xa(g, [(-.05, .25, .20), (-.10, .36, .17), (-.13, .46, .175), (-.145, .80, .205)], .042, 2)
    chan_chong(g, .10, .22)
    return hai_banh_giong("tay-ga-co", g, y0, y1, R, banh(R, .050, "cam", dia=False), vat_lieu)


# ----- xe số -----
def xe_so(vat_lieu):
    """Xe số quốc dân: yếm nhựa hai bên, khung bụng cá, nan căm, giá đèo hàng."""
    g, y0, y1, R = Gom(), -.665, .600, .288
    # xương sống: thân dập liền từ cổ lái xuống rồi lên yên
    truc = np.array([(-.40, .80), (-.33, .66), (-.20, .52), (0, .47), (.18, .52), (.36, .60), (.62, .62), (.84, .60)])
    ban = [.040, .046, .058, .070, .090, .088, .070, .040]

    def khung(P):
        d = np.full(len(P), 9.)
        q = np.c_[P[:, 0] * .92, P[:, 1:]]
        for (a, ra), (b, rb) in zip(zip(truc, ban), list(zip(truc, ban))[1:]):
            a3, b3 = np.r_[0, a], np.r_[0, b]
            t = np.clip((q - a3) @ (b3 - a3) / ((b3 - a3) @ (b3 - a3)), 0, 1)
            d = hop_lai(d, np.linalg.norm(q - a3 - t[:, None] * (b3 - a3), axis=1) - ra - t * (rb - ra), .06)
        return tru(d, np.hypot(P[:, 1] - y1, P[:, 2] - R) - R - .035, .02)
    v = Vo(g, khung, (-.02, -.5, .38), (.13, .95, .88), .0075)
    v.tam("son-nen", v.P, v.T, 2200, 0)
    for p in ("trai", "phai"):
        v.tem("ten-hang", (.40, .605), .26, .065, p, .003)
    # yếm che chân
    def yem(P):
        x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
        tam = -.375 + .30 * (z - .5) + .24 * np.clip(.42 - z, 0, 1) + 1.1 * (x - .06) ** 2 * (x > .06)
        rong = np.interp(z, [.24, .34, .55, .74, .82], [.10, .175, .205, .165, .09])
        return giao(giao(np.abs(y - tam) - .007, giao(x - rong, .030 - x, .01), .006), giao(.245 - z, z - .82, .04), .04)
    g.mem("son-chinh", yem, (0, -.5, .2), (.23, -.18, .85), .0055, 900, True)
    # đầu xe: vỏ ghi-đông, đèn tròn
    g.mem("son-nen", lambda P: hop_lai(cau(P, (0, -.405, .925), (.088, .105, .085)), cau(P, (0, -.375, .965), (.19, .045, .034)), .05), (-.21, -.53, .82), (.21, -.27, 1.03), .009, 700)
    den_pha(g, (0, -.520, .920), .072, -5, "son-nen", .05)
    dong_ho(g, (0, -.375, 1.005), .044, -28)
    tay_lai(g, -.375, .965, .335, .02, .10)
    guong(g, (.17, -.36, .985), .28, .20)
    for s in (-1, 1):
        g.mem("den-vang", lambda P: cau(P, (s * .125, -.46, .865), (.030, .035, .026)), (s * .125 - .05, -.51, .82), (s * .125 + .05, -.41, .91), .006, 110)
    P, T, N = tien([(.040, 0), (.040, .006), (0, .008)], 24, "y")
    g.them("chrome", P * [1, -1, 1] + [0, -.415, .755], T[:, ::-1], N * [1, -1, 1])
    g.them("son-nen", *ong([(0, -.39, .76), (0, -.42, .755)], .036, 16))
    tam_phang(g, "huy-hieu", (0, -.4255, .755), .074, .074, "truoc")
    # phuộc đòn, chắn bùn
    g.hai_ben("son-nen", *ong([(.045, -.40, .80), (.082, -.485, .62), (.086, -.60, .345)], [.024, .023, .020], 10)), g.hai_ben("bac", *ong([(.086, -.565, .285), (.086, y0, R)], .018, 8))
    g.them("bac", *ong([(-.095, y0, R), (.095, y0, R)], .011, 8))
    chan_bun(g, "son-chinh", y0, R, R + .018, 0, 165, .062, 700, 4), chan_bun(g, "son-nen", y1, R, R + .018, -8, 125, .062, 700, 4)

    # yên và giá
    def yen(P):
        x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
        t = .755 + .030 * buoc(y, .38, .46)
        return giao(giao(z - t + .9 * x * x, .672 - z, .025), giao(x - np.interp(y, [.0, .2, .5, .75], [.070, .115, .122, .100]), giao(.02 - y, y - .70, .03), .05), .04)
    g.mem("trong", yen, (-.16, -.03, .64), (.16, .76, .83), .010, 900)
    g.hai_ben("chrome", *ong([(.115, .12, .690), (.128, .45, .692), (.108, .69, .690)], .006, 5))
    for x in (-.075, 0, .075):
        g.them("chrome", *ong([(x, .69, .70), (x, .93, .71)], .007, 6))
    g.them("chrome", *ong([(-.11, .69, .70), (-.11, .92, .71), (.11, .92, .71), (.11, .69, .70)], .0085, 6)), g.hai_ben("chrome", *ong([(.10, .86, .705), (.075, .72, .50)], .007, 6))
    duoi_xe(g, .875, .615)
    may_xang(g, .02, .33, 5, False)
    bo_xa(g, [(-.03, -.20, .30), (-.085, -.16, .215), (-.11, .10, .19), (-.13, .30, .205), (-.150, .86, .300)], .038, 2)
    giam_xoc(g, (.118, y1, R + .01), (.100, .50, .575), .023, 8)
    # hộp xích, gắp sau
    g.them("bac", *ong([(-.095, .16, .33), (-.095, y1, R)], [.018, .016], 8, det=(.6, 1.2)))
    g.mem("son-nen", lambda P: giao(que(P * [0, 1, 1], (0, .16, .33), (0, y1, R + .005), .056), np.abs(P[:, 0] - .088) - .013, .008), (.06, .08, .2), (.12, .68, .42), .007, 420)
    chan_chong(g, .06, .24)
    return hai_banh_giong("xe-so", g, y0, y1, R, banh(R, .040, "cam", dia=False), vat_lieu)


# ----- xe côn tay và mô tô -----
def _mo_to(ten, vat_lieu, the_thao):
    g, y0, y1, R = Gom(), -.700, .640, .295
    # khung ống
    for q in ([(.03, -.385, .82), (.095, -.10, .73), (.10, .22, .60), (.09, .26, .40)], [(.03, -.40, .74), (.075, -.30, .48), (.085, -.18, .27), (.085, .18, .25), (.09, .26, .40)], [(.10, .20, .60), (.085, .55, .68), (.07, .84, .74)]):
        g.hai_ben("sat", *ong(q, .017, 8))
    g.hai_ben("sat", *ong([(.100, .24, .36), (.100, y1, R)], [.026, .020], 8, det=(.6, 1.2)))
    phuoc(g, y0, R, -.40, .90, .082, .017, "den-bong" if the_thao else "bac")

    # bình xăng
    def binh(P):
        x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
        t = np.interp(y, [-.40, -.28, -.10, .05, .16], [.80, .895, .905, .84, .765] if the_thao else [.83, .885, .885, .835, .78])
        r = np.interp(y, [-.40, -.28, -.12, .05, .16], [.085, .150, .155, .105, .070])
        d = giao(giao(z - t + 1.5 * x * x, .690 - z, .05), giao(x - r, giao(-.385 - y, y - .165, .05), .06), .075)
        return tru(d, cau(np.c_[x, y, z], (.215, .02, .735), (.09, .15, .055)), .03)
    v = Vo(g, binh, (-.02, -.46, .62), (.2, .24, .95), .007)
    v.tach("son-chinh", lambda x, y, z: np.where(x > .02, np.abs(z - (.775 + .05 * np.sin(6 * y))) - .013, 1.), 500, .004, .003)
    v.tam("son-nen", v.P, v.T, 1700, 0)
    for p in ("trai", "phai"):
        v.tem("ten-hang", (-.18, .825), .20, .05, p, .003)
    P, T, N = tien([(.036, -.01), (.036, .008), (.030, .013), (0, .014)], 20, tam=v.cham([(0, -.19, 2)], (0, 0, -1), 0, 2)[0])
    g.them("chrome", P, T, N)

    # yên, đuôi
    def yen(P):
        x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
        t = (.765 + .095 * buoc(y, .46, .56)) if the_thao else (.775 + .015 * np.sin(y * 9))
        return giao(giao(z - t + .9 * x * x, t - .075 - z, .03), giao(x - np.interp(y, [.12, .3, .55, .85], [.075, .125, .115, .080]), giao(.125 - y, y - (.80 if the_thao else .82), .03), .05), .04)
    g.mem("trong" if the_thao else "ghe", yen, (-.17, .08, .64), (.17, .9, .93), .010, 900)
    duoi = lambda P: giao(giao(np.abs(P[:, 0]) - np.interp(P[:, 1], [.2, .5, .9], [.115, .110, .055]), giao(P[:, 2] - (.690 + np.interp(P[:, 1], [.2, .5, .9], [0, .01, .13 if the_thao else .06])), np.interp(P[:, 1], [.2, .5, .9], [.56, .60, .76 if the_thao else .67]) - P[:, 2], .03), .04), giao(.22 - P[:, 1], P[:, 1] - .92, .03), .04)
    v2 = Vo(g, duoi, (-.02, .15, .5), (.15, 1.0, .9), .007)
    v2.tach("son-chinh", lambda x, y, z: np.where(x > .02, z - np.interp(y, [.2, .5, .9], [.60, .64, .73]), 1.), 420, .004, .003)
    v2.tam("son-nen", v2.P, v2.T, 1000, 0)
    duoi_xe(g, .905, .795 if the_thao else .705)
    may_xang(g, .02, .36, 7)
    for x in (-.04, .04):  # cổ góp
        g.them("chrome", *ong([(x, -.12, .58), (x, -.21, .55), (x * 1.2, -.24, .42), (x - .03, -.18, .25), (-.075, 0, .19)], .017, 8))
    bo_xa(g, [(-.075, 0, .19), (-.10, .20, .195), (-.135, .34, .24), (-.150, .84, .43 if the_thao else .33)], .046, 2, "bac" if the_thao else "chrome")
    giam_xoc(g, (.115, y1 - .02, R + .03), (.092, .46, .64), .025, 9)
    # nhông sên
    a = np.linspace(0, 1, 40)
    g.them("bac", *tien([(.085, -.003), (.085, .003), (.045, .003), (.045, -.003), (.085, -.003)], 28, "x", (.082, y1, R)))
    for dz in (-.078, .078):
        g.them("sat", *ong(np.c_[np.full(40, .082), .16 + (y1 - .16) * a, .35 + dz * .45 + (R + dz - .35 - dz * .45) * a], .0065, 4))
    tay_lai(g, -.36, .945 if the_thao else .965, .335, -.03 if the_thao else .055, .06 if the_thao else .10, .012)
    dong_ho(g, (-.045 if not the_thao else 0, -.40, 1.0), .042, -40)
    if not the_thao:
        dong_ho(g, (.050, -.40, 1.0), .042, -40)
        den_pha(g, (0, -.520, .905), .088, -3)
        g.hai_ben("chrome", *ong([(.10, -.47, .91), (.082, -.43, .87)], .010, 6))
        chan_bun(g, "chrome", y0, R, R + .014, 20, 150, .058, 600, 4), chan_bun(g, "chrome", y1, R, R + .016, 5, 110, .066, 600, 4)
        guong(g, (.17, -.35, 1.015), .30, .17)
        for s in (-1, 1):
            g.mem("den-vang", lambda P: cau(P, (s * .155, -.475, .88), (.028, .036, .028)), (s * .155 - .05, -.53, .83), (s * .155 + .05, -.42, .93), .006, 110)
            g.them("chrome", *ong([(s * .09, -.45, .88), (s * .14, -.47, .88)], .006, 6))
        g.mem("den-bong", lambda P: hop(P, (0, .19, .535), (.112, .085, .070), .03), (-.13, .08, .44), (.13, .3, .63), .010, 260)
        for s, p in ((1, "trai"), (-1, "phai")):
            tam_phang(g, "huy-hieu", (s * .1135, .19, .535), .10, .10, p)
        b = banh(R, .050, "cam")
    else:
        # vỏ gió: mũi nhọn, hai má hở để thấy máy
        duong_mui = cong([(.26, -.28), (.40, -.34), (.58, -.44), (.70, -.62), (.78, -.665), (.86, -.60), (.96, -.47), (1.06, -.36)], .035)
        rong = cong([(.24, .07), (.34, .115), (.55, .158), (.72, .168), (.82, .150), (.94, .105), (1.06, .05)], .04)

        def vo(P):
            x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
            mui = duong_mui(z) + 4.2 * x * x
            r = rong(z) * np.clip(1 - .10 * np.clip(-.35 - y, 0, 1), 0, 1)
            ngoai = giao(giao(mui - y, x - r, .05), giao(.245 - z, z - 1.02, .04), .05)
            ngoai = giao(ngoai, y - np.interp(z, [.24, .40, .60, .75, .90, 1.05], [.26, .12, -.12, -.24, -.34, -.33]), .02)
            trong = giao(giao(mui + .02 - y, x - r + .014, .05), .20 - z, .05)
            trong = tru(ngoai, trong, .004)
            return tru(trong, np.hypot(y - y0, z - R) - R - .055, .02)
        w = Vo(g, vo, (-.02, -.76, .2), (.21, .32, 1.08), .0062)
        w.tach("kinh-den", lambda x, y, z: np.where(y < -.3, .865 + 1.1 * x - z, 1.), 360, .004, .004)
        w.tach("den-bong", lambda x, y, z: np.where(y < -.3, da_giac(x, z, [(.022, .735), (.125, .800), (.115, .840), (.022, .785)], .006), 1.), 160, .012, .004)
        w.tach("den-bong", lambda x, y, z: np.where(x > .08, da_giac(y, z, [(-.30, .50), (-.10, .44), (-.08, .50), (-.26, .60)], .012), 1.), 160, .010, .004)
        w.tach("son-chinh", lambda x, y, z: np.where(x > .02, np.maximum(z - .36 - .25 * (y + .2), -9.), 1.), 700, .005, .003)
        w.tach("son-nhan", lambda x, y, z: np.where(x > .06, np.abs(z - .665 - .5 * (y + .35)) - .012, 1.), 300, .004, .003)
        w.tam("son-nen", w.P, w.T, 2600, .004)
        for s in (-1, 1):
            X = np.linspace(.030, .115, 6) * s
            g.them("den-trang", *ong(w.cham(np.c_[X, np.full(6, -2), .748 + .62 * (np.abs(X) - .022)], (0, 1, 0), .002, 2), .009, 6, det=(.6, 1)))
        w.tem("huy-hieu", (0, .685), .075, .075, "truoc", .004)
        guong(g, (.13, -.42, .99), .24, .10, False, "nhua")
        chan_bun(g, "son-nen", y0, R, R + .014, 40, 170, .062, 600, 4), chan_bun(g, "nhua", y1, R, R + .016, 60, 130, .066, 400, 4)
        b = banh(R, .062, "duc", nan=6)
    chan_chong(g, .16, .27)
    return hai_banh_giong(ten, g, y0, y1, R, b, vat_lieu)


def con_tay(vat_lieu):
    """Xe côn tay kiểu cổ: đèn tròn, hai đồng hồ, chắn bùn crôm, nan căm."""
    return _mo_to("con-tay", vat_lieu, False)


def mo_to(vat_lieu):
    """Mô tô thể thao: vỏ gió mũi nhọn, kính chắn gió, mâm đúc, pô hất cao."""
    return _mo_to("mo-to", vat_lieu, True)


def thung_hang(vat_lieu):
    """Thùng giao hàng gắn lên giá sau xe số. Gốc ở giữa đáy thùng."""
    g = Gom()
    g.them("son-nen", *hop_bo(0, 0, 0, .42, .42, .36, .025)), g.them("son-chinh", *hop_bo(0, 0, .35, .44, .44, .055, .022))
    g.them("sat", *hop_bo(0, -.05, -.025, .22, .34, .03, .005))
    for s in (-1, 1):
        g.them("bac", *hop_bo(s * .14, .222, .30, .04, .012, .07, .004))
    for p, c in (("trai", (.2112, 0, .175)), ("phai", (-.2112, 0, .175)), ("sau", (0, .2112, .165))):
        tam_phang(g, "tem-vuong", c, .29, .29, p)
    return [g.ra("thung-hang", vat_lieu)]


# ----- xe đạp -----
def xe_dap(vat_lieu):
    """Xe đạp đường phố khung võng, giỏ mây, yên lò xo."""
    g, y0, y1, R = Gom(), -.600, .555, .335
    co, giua, yen_ = np.array([0, -.395, .80]), np.array([0, .075, .285]), np.array([0, .235, .74])
    s = np.linspace(0, 1, 10)[:, None]
    vong = lambda a, b, v: (a + (b - a) * s) + np.array([0, 0, v]) * np.sin(np.pi * s)
    g.them("son-nen", *ong(vong(co + [0, .012, -.05], giua + [0, .01, .02], -.10), .0175, 10)), g.them("son-nen", *ong(vong(co + [0, .004, .0], (giua * .62 + yen_ * .38), -.12), .0145, 10))
    g.them("son-nen", *ong([giua, yen_], .0160, 10)), g.them("son-nen", *ong([co + [0, .022, -.085], co + [0, -.018, .06]], .022, 12))
    g.hai_ben("son-nen", *ong([(.020, .10, .285), (.050, .22, .29), (.062, y1, R)], .0098, 8)), g.hai_ben("son-nen", *ong([(.012, .222, .69), (.050, .33, .57), (.062, y1, R)], .0085, 8))
    g.hai_ben("son-nen", *ong([(.022, -.425, .705), (.050, -.455, .665), (.055, -.55, .42), (.055, y0, R)], [.013, .0135, .012, .009], 8)), g.them("son-nen", *ong([(-.03, -.425, .71), (.03, -.425, .71)], .015, 8))
    for y in (y0, y1):
        g.them("chrome", *ong([(-.075, y, R), (.075, y, R)], .008, 8))
    # ghi-đông cong, tay phanh, chuông
    g.them("chrome", *ong([co + [0, -.018, .05], co + [0, -.035, .16]], .011, 10))
    z = .965
    K = [(0, -.43, z), (.06, -.445, z + .005), (.17, -.43, z + .055), (.27, -.33, z + .070), (.285, -.20, z + .055)]
    g.hai_ben("chrome", *ong(K, .0105, 8)), g.hai_ben("da", *ong([(.281, -.30, z + .067), (.286, -.185, z + .053)], .0165, 10))
    g.hai_ben("chrome", *ong([(.262, -.345, z + .062), (.275, -.30, z + .030), (.283, -.22, z + .022)], .0045, 5))
    g.hai_ben("nhua", *ong([(.26, -.35, z + .06), (.12, -.52, z + .02), (.03, -.47, .80), (.03, -.46, .70)], .0028, 4))
    P, T, N = tien([(.026, 0), (.027, .010), (.018, .024), (0, .029)], 16)
    g.them("chrome", P + [.10, -.445, z + .035], T, N)
    # yên da có lò xo
    f = lambda P: giao(cau(np.c_[P[:, 0] / np.interp(P[:, 1], [.10, .22, .32, .40], [.34, .55, 1.0, 1.0]), P[:, 1:]], (0, .285, .835), (.095, .155, .052)), .815 - P[:, 2], .015)
    g.mem("da", f, (-.11, .1, .79), (.11, .46, .9), .006, 600)
    for q in (-.05, .05):
        t = np.linspace(0, 5 * 2 * np.pi, 40)
        g.them("chrome", *ong(np.c_[q + .017 * np.cos(t), .37 + .017 * np.sin(t), .755 + .055 * t / t[-1]], .003, 4))
        g.them("chrome", *ong([(q, .37, .757), (0, .25, .765), (0, .14, .81)], .004, 5))
    g.them("chrome", *ong([yen_ - [0, .01, .06], (0, .250, .80)], .0125, 10))
    # chắn bùn, giá sau, giỏ mây
    chan_bun(g, "son-chinh", y0, R, R + .012, 10, 128, .024, 420, 9), chan_bun(g, "son-chinh", y1, R, R + .012, -12, 168, .026, 520, 9)
    for y, a in ((y0, .35), (y1, .1), (y1, .9)):
        g.hai_ben("chrome", *ong([(.045, y, R), (.022, y + (R + .012) * np.cos(a), R + (R + .012) * np.sin(a))], .0025, 4))
    for x in (-.06, -.02, .02, .06):
        g.them("sat", *ong([(x, .36, .735), (x, .84, .735)], .005, 6))
    for y in (.38, .60, .82):
        g.them("sat", *ong([(-.075, y, .730), (.075, y, .730)], .005, 6))
    g.hai_ben("sat", *ong([(.075, .36, .735), (.075, .84, .735)], .006, 6)), g.hai_ben("sat", *ong([(.070, .76, .735), (.066, y1 + .01, R)], .005, 6)), g.hai_ben("sat", *ong([(.05, .38, .735), (.02, .25, .70)], .005, 6))
    gx, gy, gz = 0, -.625, .735
    for i in range(9):  # các vòng nan ngang của giỏ
        t = i / 8
        w, d = .125 + .045 * t, .085 + .035 * t
        q = np.c_[np.sign(np.cos(VONG)) * np.abs(np.cos(VONG)) ** .6 * w + gx, np.sign(np.sin(VONG)) * np.abs(np.sin(VONG)) ** .6 * d + gy, gz + .20 * t + .002 * np.sin(VONG * 20 + i * np.pi)]
        g.them("may", *ong(q, .0075 if i < 8 else .012, 5, kin=True))
    for a in np.arange(26) * 2 * np.pi / 26:
        c, s_ = np.sign(np.cos(a)) * abs(np.cos(a)) ** .6, np.sign(np.sin(a)) * abs(np.sin(a)) ** .6
        g.them("may", *ong([(c * .125, gy + s_ * .085, gz), (c * .170, gy + s_ * .120, gz + .20)], .0055, 4))
    g.them("may", *hop_bo(gx, gy, gz - .006, .23, .15, .014, .005)), g.hai_ben("sat", *ong([(.05, -.60, .73), (.055, y0, R)], .005, 6))
    P, T, N = hop_bo(0, -.7445, .770, .215, .008, .130, .004)
    P, N = nghieng(P, N, -11, "x", (0, -.7445, .770))
    g.them("trang", P, T, N)
    q = Gom()
    tam_phang(q, "tem-vuong", (0, -.7488, .835), .125, .125, "truoc")
    q.P[0], q.N[0] = nghieng(q.P[0], np.asarray(q.N[0], float), -11, "x", (0, -.7445, .770))
    g.them_gom(q)
    for x, y, z, r, vl in ((-.06, -.63, .92, .050, "son-nhan"), (.05, -.60, .925, .046, "son-chinh"), (.02, -.67, .93, .040, "son-nhan")):  # mấy cuộn vải trong giỏ
        g.them(vl, *tien([(0, -.055), (r * .9, -.052), (r, -.040), (r, .040), (r * .9, .052), (0, .055)], 14, "z", (x, y, z)))
    # đèn, đĩa, bàn đạp, hộp xích
    den_pha(g, (0, -.475, .865), .030, 0, "chrome", .05)
    g.them("den-do", *tien([(.018, 0), (.016, .010), (0, .013)], 14, "y", (0, .905, .56)))
    g.mem("son-nen", lambda P: giao(que(P * [0, 1, 1], (0, .075, .285), (0, y1, R), .048), np.abs(P[:, 0] - .052) - .009, .006), (.03, 0, .2), (.08, .64, .42), .006, 420)
    g.them("chrome", *ong([(-.075, .075, .285), (.082, .075, .285)], .010, 8))
    for s_, dz in ((1, .165), (-1, -.165)):
        g.them("chrome", *ong([(s_ * .078, .075, .285), (s_ * .092, .075 + .04 * s_, .285 + dz * .97)], .008, 6)), g.them("nhua", *hop_bo(s_ * .140, .075 + .04 * s_, .285 + dz * .97 - .010, .085, .060, .020, .006))
    g.them("chrome", *ong([(.075, .53, R), (.16, .60, .02)], .006, 6))
    tam_phang(g, "ten-hang", (.0645, .315, .310), .20, .05, "trai")
    return hai_banh_giong("xe-dap", g, y0, y1, R, banh(R, kieu="dap", dia=False), vat_lieu)
