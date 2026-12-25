"""Xe đẩy, quầy vỉa hè và đồ bán trên xe. Mỗi khung xe có một mặt quầy ở cao MQ; mỗi món hàng là một bộ đồ bày riêng, ghép lên khung nào cũng vừa."""
import numpy as np
from do_quan import GO, GO_SANG, GO_TOI, KEM, SAT, Quan
from khoi_mem import chuan
from ruot import TRAI_CAY, bat, chai, dui_ga, ghe_dua, khoai, ly_nuoc, noi, ong_dua, qua, sot

MQ, YQ = .92, .35  # cao mặt quầy, tâm quầy theo chiều sâu
INOX = "#dfe2e3"


# ----- mảnh của khung xe -----
def banh(q, x, y, r=.30, nan=12, c=SAT):
    """Bánh xe nan hoa, trục ngang."""
    a = np.arange(28) * np.pi / 14
    V = np.c_[np.zeros(28), np.cos(a), np.sin(a)]
    q.ong("nhua", V * (r - .022) + [x, y, r], .022, "#1d1c1b", 7, kin=True, len_=(1, 0, 0)), q.ong("thep", V * (r - .046) + [x, y, r], .009, n=6, kin=True, len_=(1, 0, 0))
    for i in range(nan):
        b = i * 2 * np.pi / nan
        q.ong("thep", [(x + .025 * (-1) ** i, y + .02 * np.cos(b), r + .02 * np.sin(b)), (x, y + (r - .05) * np.cos(b + .2), r + (r - .05) * np.sin(b + .2))], .003, n=4)
    q.tien("kim-loai", [(0, -.05), (.026, -.045), (.030, 0), (.026, .045), (0, .05)], c, 12, (x, y, r), truc="x")


def day_den(q, D, c="#ffcf8a", w=1.2):
    """Dây bóng đèn tròn theo các điểm D."""
    D = np.asarray(D, float)
    q.ong("nhua", D, .005, "#181512", 5)
    for p in D[1:-1]:
        q.tien("nhua", [(.014, -.035), (.016, 0), (0, .004)], "#181512", 8, p), q.tien("den", [(0, -.095), (.020, -.088), (.028, -.065), (.016, -.035)], c, 10, p)
        q.den.append(((p[0], p[1], p[2] - .11), w, .03))


def than_go(q, w, d, z0=.34, z1=MQ, y=YQ, nan="nen"):
    """Thùng xe: khung gỗ, ván sơn màu hãng, mặt bếp inox, diềm vải."""
    h = z1 - z0
    q.hop("go", 0, y, z0, w - .04, d - .04, h - .03, GO_TOI, .01)
    n = round(w / .115)
    for i in range(n):
        x = -w / 2 + (i + .5) * w / n
        q.hop("son-bong", x, y - d / 2 + .012, z0 + .05, w / n - .006, .028, h - .10, nan, .006), q.hop("son-bong", x, y + d / 2 - .012, z0 + .05, w / n - .006, .028, h - .10, nan, .006)
    m = round(d / .115)
    for s in (-1, 1):
        for i in range(m):
            q.hop("son-bong", s * (w / 2 - .012), y - d / 2 + (i + .5) * d / m, z0 + .05, .028, d / m - .006, h - .10, nan, .006)
        for t in (-1, 1):
            q.hop("go", s * (w / 2 - .02), y + t * (d / 2 - .02), z0 - .02, .07, .07, h, GO, .010)
        q.hop("go", s * (w / 2 - .012), y, z0 - .01, .06, d - .1, .06, GO, .008)
    for t in (-1, 1):
        q.hop("go", 0, y + t * (d / 2 - .012), z0 - .01, w - .1, .06, .06, GO, .008)
    q.hop("thep", 0, y, z1 - .035, w + .10, d + .08, .035, r=.010)


def tay_day(q, x, y=YQ, s=1, z=.80):
    """Tay đẩy ở đầu xe."""
    for t in (-1, 1):
        q.ong("kim-loai", [(x, y + t * .26, z - .06), (x + s * .22, y + t * .26, z), (x + s * .26, y + t * .22, z + .01)], .016, SAT, 8)
    q.ong("go", [(x + s * .26, y - .23, z + .01), (x + s * .26, y + .23, z + .01)], .020, GO, 9)


def bien_truoc(q, w, z, y):
    q.hop("go", 0, y - .012, z - w / 8 - .035, w + .07, .035, w / 4 + .07, GO_TOI, .010), q.anh("bien-ngang", 0, y - .034, z, w, w / 4)


def o_lon(q, x, y, r=1.28, z=2.62, chan=.05):
    """Ô tròn tám múi, hai màu của hãng xen nhau, gọng sắt, diềm lượn."""
    q.tien("go", [(.024, chan), (.024, z + .02)], GO, 10, (x, y, 0)), q.tien("go", [(.030, z), (.034, z + .06), (.012, z + .11), (0, z + .13)], GO_TOI, 10, (x, y, 0))
    f = lambda t: np.array([r * t, z - .46 * t ** 1.55])
    ts = np.linspace(0, 1, 7)
    k = 6
    for i in range(8):
        a0, c = i * np.pi / 4 + np.pi / 8, ("nen", "nhan")[i % 2]
        P, N = [], []
        for t in ts:
            R, h = f(t)
            for u in np.linspace(0, 1, k):
                a = a0 + u * np.pi / 4
                vong = np.cos(np.pi / 8) / np.cos((u - .5) * np.pi / 4)  # mép thẳng giữa hai gọng
                P.append([x + R * vong * np.cos(a), y + R * vong * np.sin(a), h - .02 * np.sin(np.pi * u) * t])
                N.append([.46 * 1.4 * t * np.cos(a), .46 * 1.4 * t * np.sin(a), r])
        P, N = np.array(P), chuan(np.array(N))
        T = np.array([t for a in range(6) for b in range(k - 1) for p in [a * k + b] for t in ([p, p + k, p + k + 1], [p, p + k + 1, p + 1])])
        uv = P[:, :2] / 1.2
        q.dat("vai", P, T, N, c, uv), q.dat("vai", P - [0, 0, .006], T[:, ::-1], -N, c, uv)
        E = P[-k:]
        s = np.linspace(0, 1, 9)
        tr = np.array([[np.interp(v, np.linspace(0, 1, k), E[:, j]) for j in range(3)] for v in s])
        du = tr - np.c_[np.zeros((9, 2)), .10 + .045 * np.abs(np.sin(s * 3 * np.pi))]
        D = np.vstack([tr, du])
        T = np.array([t for a in range(8) for t in ([a, a + 9, a + 10], [a, a + 10, a + 1])])
        m = np.array([np.cos(a0 + np.pi / 8), np.sin(a0 + np.pi / 8), 0])
        uv = np.c_[np.r_[s, s], D[:, 2]]
        q.dat("vai", D, T, np.tile(m, (18, 1)), "chinh", uv), q.dat("vai", D - m * .004, T[:, ::-1], np.tile(-m, (18, 1)), "chinh", uv)
        g = [[x + f(t)[0] * np.cos(a0), y + f(t)[0] * np.sin(a0), f(t)[1] - .016] for t in ts]
        q.ong("kim-loai", g, .007, SAT, 5), q.ong("kim-loai", [(x + .03 * np.cos(a0), y + .03 * np.sin(a0), z - .58), g[3]], .006, SAT, 5)
    q.tien("nhua", [(.036, z - .62), (.036, z - .54), (.026, z - .53)], "#22201e", 10, (x, y, 0))


def mai_cong(q, w, d, y, z, soc=9, cao=.22):
    """Mái vải sọc cong hình vòm, diềm lượn hai bên trước sau."""
    k, W = 9, w / soc
    t = np.linspace(-1, 1, k)
    Y, Z = y + t * d / 2, z + cao * (1 - t ** 2)
    N0 = chuan(np.c_[np.zeros(k), t * 2 * cao, np.full(k, d / 2)])
    for i in range(soc):
        c = ("nen", "nhan")[i % 2]
        x0, x1 = -w / 2 + i * W, -w / 2 + (i + 1) * W
        P = np.vstack([np.c_[np.full(k, x0), Y, Z], np.c_[np.full(k, x1), Y, Z]])
        T = np.array([v for a in range(k - 1) for v in ([a, a + k, a + k + 1], [a, a + k + 1, a + 1])])
        N = np.vstack([N0, N0])
        uv = np.c_[P[:, 0], P[:, 1]] / 1.2
        q.dat("vai", P, T, N, c, uv), q.dat("vai", P - [0, 0, .006], T[:, ::-1], -N, c, uv)
        for s in (-1, 1):
            u = np.linspace(0, 1, 7)
            tr = np.c_[x0 + u * W, np.full(7, y + s * d / 2), np.full(7, z)]
            D = np.vstack([tr, tr - np.c_[np.zeros((7, 2)), .09 + .05 * np.sin(np.pi * u)]])
            T2 = np.array([v for a in range(6) for v in ([a, a + 7, a + 8], [a, a + 8, a + 1])])[:, ::-s]
            q.dat("vai", D, T2, np.tile([0., s, 0], (14, 1)), c, D[:, [0, 2]] / 1.2), q.dat("vai", D - [0, s * .004, 0], T2[:, ::-1], np.tile([0., -s, 0], (14, 1)), c, D[:, [0, 2]] / 1.2)
    for s in (-1, 1):  # đầu hồi
        P = np.vstack([np.c_[np.full(k, s * (w / 2 - .002)), Y, Z], [[s * (w / 2 - .002), y, z - .02]]])
        q.dat("vai", P, np.array([[k, a, a + 1] for a in range(k - 1)])[:, ::s], np.tile([s, 0., 0], (k + 1, 1)), "nen", P[:, 1:] / 1.2)
        q.ong("kim-loai", np.c_[np.full(k, s * (w / 2 - .015)), Y, Z - .015], .010, SAT, 6)


def cot(q, xs, ys, z0, z1, vl="thep", c="#b4b8ba", r=.016):
    for x in xs:
        for y in ys:
            q.ong(vl, [(x, y, z0), (x, y, z1)], r, c, 8)


def den_chup(q, x, y, z, tren, c="nhan", w=6):
    """Đèn chụp nhỏ thả từ mái."""
    q.ong("nhua", [(x, y, tren), (x, y, z + .09)], .004, "#181512", 5), q.tien("son-bong", [(.10, 0), (.095, .02), (.05, .07), (.018, .10), (0, .10)], c, 16, (x, y, z)), q.tien("trang-men", [(0, .06), (.05, .058), (.096, .004)], KEM, 16, (x, y, z)), q.tien("den", [(0, -.005), (.024, .005), (.028, .03), (0, .055)], "#ffcf8a", 10, (x, y, z))
    q.den.append(((x, y, z - .03), w, .04))


# ----- năm khung xe -----
def xe_o():
    """Xe gỗ có ô tròn lớn, hai bánh nan hoa."""
    q = Quan()
    w, d = 1.70, .78
    than_go(q, w, d), bien_truoc(q, 1.36, .625, YQ - d / 2 - .012)
    for s in (-1, 1):
        banh(q, s * (w / 2 + .055), YQ + .10, .33), q.hop("go", s * (w / 2 - .06), YQ - d / 2 + .07, 0, .06, .06, .34, GO_TOI, .008)
    q.ong("kim-loai", [(-w / 2 - .06, YQ + .10, .33), (w / 2 + .06, YQ + .10, .33)], .016, SAT, 8), tay_day(q, w / 2)
    o_lon(q, .0, YQ + .30, 1.30, 2.66, .30)
    # kệ sau: hai cột, một ván
    for x in (-.78, .78):
        q.hop("go", x, YQ + .33, MQ, .05, .05, .62, GO, .008)
    q.hop("go", 0, YQ + .31, MQ + .58, 1.66, .20, .03, GO, .008)
    for i in range(12):
        if i not in (5, 6):
            chai(q, -.72 + i * .131, YQ + .31, MQ + .61, ("#7a2f1c", "#c7892f", "#2f4a34", "#d9b25a", "#c8362b")[i * 7 % 5], i % 2)
    day_den(q, [(-.95 + i * .19, YQ - .62 - .08 * np.sin(i * np.pi / 10), 2.06 - .16 * np.sin(i * np.pi / 10)) for i in range(11)], w=1.6)
    q.nho = lambda c, n: c.y > YQ + .36 and n.y > .5
    return q


def xe_mai():
    """Xe bếp khung inox có mái vải cong, biển hộp đèn trên mái, kính chắn."""
    q = Quan()
    w, d = 1.80, .80
    than_go(q, w, d, .30, nan="chinh")
    q.hop("thep", 0, YQ - d / 2 - .012, .74, w + .02, .02, .13, r=.004), bien_truoc(q, 1.30, .53, YQ - d / 2 - .010)
    for s in (-1, 1):
        for t in (-1, 1):  # bánh nhỏ
            q.ong("kim-loai", [(s * .74, YQ + t * .28, .30), (s * .74, YQ + t * .28, .17)], .022, SAT, 8), q.tien("nhua", [(0, -.022), (.09, -.020), (.10, 0), (.09, .020), (0, .022)], "#1d1c1b", 18, (s * .74, YQ + t * .28, .10), truc="x"), q.tien("thep", [(0, -.026), (.04, -.024), (.04, .024), (0, .026)], n=12, tam=(s * .74, YQ + t * .28, .10), truc="x")
    cot(q, (-.86, .86), (YQ - .36, YQ + .36), MQ, 2.16), tay_day(q, w / 2)
    mai_cong(q, 2.16, 1.36, YQ - .06, 2.14, 11)
    q.hop("kim-loai", 0, YQ - .74, 2.12, 1.86, .06, .46, SAT, .012), q.anh("bien-ngang", 0, YQ - .774, 2.35, 1.78, .445), q.ong("kim-loai", [(-.6, YQ - .72, 2.2), (-.6, YQ - .3, 2.30)], .010, SAT, 6), q.ong("kim-loai", [(.6, YQ - .72, 2.2), (.6, YQ - .3, 2.30)], .010, SAT, 6)
    for x in (-.45, .45):
        den_chup(q, x, YQ - .06, 1.80, 2.32, w=9)
    q.anh("kinh", 0, YQ - .37, MQ + .14, 1.70, .26), q.ong("thep", [(-.86, YQ - .37, MQ + .28), (.86, YQ - .37, MQ + .28)], .010, n=7)
    for s in (-1, 1):
        with q.tai(s * .86, YQ, 0, 90 * s):
            q.anh("kinh", 0, 0, MQ + .20, .70, .38)
    q.ong("thep", [(-.86, YQ + .36, 1.72), (.86, YQ + .36, 1.72)], .010, n=7)
    for i, x in enumerate((-.62, -.44, -.26, .30, .48, .66)):  # vá, xẻng, kẹp treo sau
        q.ong("thep", [(x, YQ + .35, 1.72), (x, YQ + .34, 1.42)], .006, n=5), q.tien("thep", [(0, -.012), (.045, -.004), (.05, .010)], n=12, tam=(x, YQ + .34, 1.39)) if i % 2 else q.hop("thep", x, YQ + .34, 1.33, .075, .006, .10, r=.002)
    q.tien("son-bong", [(.13, 0), (.15, .03), (.15, .42), (.10, .48), (.05, .50), (.05, .54), (0, .54)], "#9aa7ae", 22, (.98, YQ + .52, .02))  # bình ga
    q.ong("nhua", [(.98, YQ + .52, .56), (.95, YQ + .42, .66), (.80, YQ + .40, .70)], .010, "#c86a2a", 6)
    q.nho = lambda c, n: (c.y > YQ + .36 and n.y > .5) or c.z > 2.34
    return q


def xe_kinh():
    """Xe tủ kính hai tầng, ba bánh, biển trên nóc."""
    q = Quan()
    w, d, y = 1.44, .66, YQ - .35
    than_go(q, w, d, .32, y=y), bien_truoc(q, 1.16, .61, y - d / 2 - .012)
    for s in (-1, 1):
        banh(q, s * (w / 2 + .05), y + .12, .30), q.hop("go", s * (w / 2 - .06), y - .25, 0, .06, .06, .34, GO_TOI, .008)
    q.ong("kim-loai", [(-w / 2 - .05, y + .12, .30), (w / 2 + .05, y + .12, .30)], .015, SAT, 8), tay_day(q, w / 2, y)
    # tủ kính bên trái, bên phải để bếp và thớt
    a, b, z1 = -.70, .22, 1.62
    for x in (a, b):
        for yy in (y - .27, y + .27):
            q.hop("kim-loai", x, yy, MQ, .028, .028, z1 - MQ, "nhan", .005)
    for z in (MQ, z1 - .028):
        for yy in (y - .27, y + .27):
            q.hop("kim-loai", (a + b) / 2, yy, z, b - a, .028, .028, "nhan", .005)
        for x in (a, b):
            q.hop("kim-loai", x, y, z, .028, .54, .028, "nhan", .005)
    q.anh("kinh", (a + b) / 2, y - .272, (MQ + z1) / 2, b - a - .03, z1 - MQ - .05)
    for x, g in ((a, -90), (b, 90)):
        with q.tai(x, y, 0, g):
            q.anh("kinh", 0, 0, (MQ + z1) / 2, .51, z1 - MQ - .05)
    q.hop("thep", (a + b) / 2, y, MQ + .34, b - a - .04, .50, .010, r=.003), q.hop("thep", (a + b) / 2, y, z1, b - a + .04, .60, .02, r=.005)
    q.hop("den", (a + b) / 2, y - .22, z1 - .035, b - a - .10, .025, .014, "#ffe0b0", .003), q.den.append((((a + b) / 2, y - .12, z1 - .06), 2.2, .16))
    # mái nhỏ và biển nóc
    cot(q, (-.70, .70), (y - .29, y + .29), MQ, 2.02)
    mai_cong(q, 1.74, 1.02, y - .04, 2.0, 9, .16)
    q.hop("kim-loai", 0, y - .57, 1.985, 1.58, .05, .42, SAT, .012), q.anh("bien-ngang", 0, y - .599, 2.195, 1.52, .38)
    den_chup(q, .48, y - .05, 1.70, 2.14, w=7)
    q.nho = lambda c, n: (c.y > y + .30 and n.y > .5) or c.z > 2.16
    return q


def xe_keo():
    """Xe kéo ba bánh có ô nhỏ, thùng bo tròn, tay kéo dài."""
    q = Quan()
    w, d, y = 1.12, .72, 0.0
    # thùng cong: ván dọc xếp theo hình bầu dục
    n = 44
    for i in range(n):
        t = 2 * np.pi * i / n
        e = (np.abs(np.cos(t)) ** 5 + np.abs(np.sin(t)) ** 5) ** (-1 / 5)
        p = np.array([np.cos(t) * e * w / 2, np.sin(t) * e * d / 2])
        g = np.degrees(np.arctan2(np.sign(np.sin(t)) * abs(np.sin(t) * e) ** 4 * w, np.sign(np.cos(t)) * abs(np.cos(t) * e) ** 4 * d))
        with q.tai(*p, 0, g + 90):
            q.hop("son-bong", 0, 0, .36, .092, .03, .52, "nen" if i % 2 else "chinh", .006)
    t = np.linspace(0, 2 * np.pi, 40, endpoint=False)
    e = (np.abs(np.cos(t)) ** 5 + np.abs(np.sin(t)) ** 5) ** (-1 / 5)
    for z, r, m in ((.38, .020, "#e8dcc0"), (.86, .022, "nhan")):
        q.ong("son-bong", np.c_[np.cos(t) * e * (w / 2 + .012), np.sin(t) * e * (d / 2 + .012), np.full(40, z)], r, m, 7, kin=True, len_=(0, 0, 1))
    q.hop("thep", 0, y, MQ - .035, w + .06, d + .06, .035, r=.012), q.hop("go", 0, y, .34, w - .12, d - .12, .05, GO_TOI, .01)
    for s in (-1, 1):
        banh(q, s * (w / 2 + .06), y + .08, .32, 14)
    q.ong("kim-loai", [(-w / 2 - .06, y + .08, .32), (w / 2 + .06, y + .08, .32)], .016, SAT, 8)
    q.ong("kim-loai", [(-.2, y - .24, .36), (-.2, y - .24, .16)], .018, SAT, 7), q.tien("nhua", [(0, -.02), (.075, -.018), (.085, 0), (.075, .018), (0, .02)], "#1d1c1b", 16, (-.2, y - .24, .085), truc="x")
    q.hop("go", 0, y - d / 2 - .018, .455, .94, .03, .29, GO_TOI, .010), q.anh("bien-ngang", 0, y - d / 2 - .036, .60, .88, .22)
    for s in (-1, 1):
        q.ong("go", [(s * .36, y + .30, .70), (s * .36, y + .72, .80), (s * .34, y + .92, .86)], .020, GO, 8)
    q.ong("go", [(-.36, y + .90, .855), (.36, y + .90, .855)], .020, GO, 8)
    o_lon(q, .0, y + .27, 1.04, 2.78, .36)
    # biển tròn gắn cột, chuông, đèn
    q.hop("go", 0, y + .235, 1.50, .52, .025, .52, GO_TOI, .012), q.anh("bien-vuong", 0, y + .219, 1.76, .47, .47)
    day_den(q, [(-.80 + i * .20, y - .50 - .06 * np.sin(i * np.pi / 8), 2.16 - .14 * np.sin(i * np.pi / 8)) for i in range(9)], w=1.4)
    q.tien("dong", [(.055, 0), (.045, .02), (.036, .05), (.012, .066), (0, .068)], "#d99a4a", n=16, tam=(-.48, y - .30, MQ + .05)), q.tien("go", [(.014, 0), (.012, .055)], GO_TOI, 8, (-.48, y - .30, MQ))
    q.nho = lambda c, n: c.y > .34 and n.y > .6
    return q


def xe_pho():
    """Xe phở dài: hai nồi lớn, tủ kính bày thịt và bánh, mái ngói gỗ, tranh kính, bàn ghế thấp hai bên."""
    from nha_pho import den_long, mai_ngoi
    q = Quan()
    w, d, y = 2.30, .82, .16
    than_go(q, w, d, .30, y=y), bien_truoc(q, 1.60, .58, y - d / 2 - .012)
    for s in (-1, 1):
        banh(q, s * (w / 2 + .055), y + .14, .33), q.hop("go", s * (w / 2 - .06), y - .32, 0, .07, .07, .34, GO_TOI, .008)
    q.ong("kim-loai", [(-w / 2 - .06, y + .14, .33), (w / 2 + .06, y + .14, .33)], .017, SAT, 8), tay_day(q, w / 2, y)
    cot(q, (-1.10, 1.10), (y - .36, y + .36), MQ, 2.24, "go", GO, .028)
    for s in (-1, 1):
        q.hop("go", 0, y + s * .36, 2.16, 2.26, .06, .10, GO, .008), q.hop("go", s * 1.10, y, 2.16, .06, .78, .10, GO, .008)
    with q.tai(0, y):
        mai_ngoi(q, 1.34, -.70, 2.26, 0, 2.70, .05), mai_ngoi(q, 1.34, .70, 2.26, 0, 2.70, .05)
        q.ong("vua-min", [(-1.36, 0, 2.73), (1.36, 0, 2.73)], .06, KEM, 8)
        for s in (-1, 1):
            q.dat("go", [(s * 1.12, -.52, 2.26), (s * 1.12, .52, 2.26), (s * 1.12, 0, 2.62)], [[0, 1, 2]] if s > 0 else [[0, 2, 1]], np.tile([s, 0., 0], (3, 1)), GO)
    q.hop("go", 0, y - .80, 2.07, 1.92, .04, .43, GO_TOI, .010), q.anh("bien-ngang", 0, y - .824, 2.285, 1.56, .39)
    for s in (-1, 1):
        q.anh("bien-vuong", s * .865, y - .824, 2.285, .15, .15)
    # nồi trên bếp
    for x, r, h in ((-.78, .23, .46), (-.24, .20, .38)):
        q.tien("kim-loai", [(r + .03, 0), (r + .03, .07), (r - .02, .08)], SAT, 20, (x, y + .02, MQ)), noi(q, x, y + .02, MQ + .07, r, h)
    # tủ kính
    a, b, z1 = .08, 1.04, 1.58
    for x in (a, b):
        for yy in (y - .30, y + .24):
            q.hop("go", x, yy, MQ, .032, .032, z1 - MQ, GO, .005)
    for z in (MQ, 1.27, z1 - .03):
        for yy in (y - .30, y + .24):
            q.hop("go", (a + b) / 2, yy, z, b - a, .030, .030, GO, .005)
    q.hop("go", (a + b) / 2, y - .03, z1, b - a + .06, .62, .025, GO, .008), q.anh("kinh", (a + b) / 2, y - .30, (MQ + z1) / 2, b - a - .03, z1 - MQ - .05)
    q.hop("thep", (a + b) / 2, y - .03, 1.27, b - a - .03, .50, .010, r=.003)
    for i in range(4):
        x = a + .14 + i * .225
        q.tien("trang-men", [(.03, 0), (.085, .012), (.09, .018), (0, .010)], KEM, 16, (x, y - .06, 1.28))
        for j in range(5):
            q.tien("do-an", [(0, 0), (.040, .003), (.036, .014), (0, .016)], ("#9c4a36", "#b9705a", "#c98a4e", "#8c3626")[i], 9, (x + .022 * np.cos(j * 1.3), y - .06 + .03 * np.sin(j * 1.3), 1.294 + j * .009))
        sot(q, x, y - .06, MQ + .01, .20, .40, .07, "may")
        if i < 2:
            for j in range(26):
                p = q.g.uniform(-.06, .06, 2)
                q.ong("do-an", [(x + p[0], y - .20, MQ + .05), (x + p[0] * .6, y - .06 + p[1] * .5, MQ + .10), (x + p[1], y + .08, MQ + .05)], .005, "#f1ead8", 4)
        else:
            q.tan(x, y - .06, MQ + .12, .08, .15, .05, 16, .14, 3, "#d5f0b0" if i == 2 else "#ffffff")
    q.den.append((((a + b) / 2, y - .15, z1 - .05), 5, .08))
    for i in range(5):  # chồng tô trên nóc tủ
        for j in range(5):
            q.tien("trang-men", [(.036, 0), (.062, .020), (.085, .062), (.080, .062)], (KEM, "#dfe8ea")[i % 2], 12, (a + .12 + i * .19, y - .02, z1 + .025 + j * .022))
    for x in (-1.0, 1.0):
        den_long(q, x, y - .62, 1.70, "nhan", .10, 4)
    den_chup(q, -.52, y - .02, 1.86, 2.55, "chinh", 9)
    # bàn thấp, ghế nhựa trước xe
    for s in (-1, 1):
        x = s * 1.16
        q.hop("nhua", x, -1.02, .43, .56, .56, .03, "chinh", .012)
        for sx in (-1, 1):
            for sy in (-1, 1):
                q.hop("nhua", x + sx * .23, -1.02 + sy * .23, 0, .045, .045, .43, "chinh", .008)
            ghe_dua(q, x + sx * .47, -1.06, 0, "nhan", .32)
        bat(q, x - .11, -1.10, .46, trong="#c98a3e"), bat(q, x + .13, -.95, .46, trong="#a8431f"), ong_dua(q, x + .02, -.84, .46)
    q.nho = lambda c, n: (c.y > .55 and n.y > .5) or c.z > 2.3
    return q


# ----- đồ bày: gốc ở giữa mặt quầy, rộng 1,6 sâu 0,7 -----
def bay(ham, khung=xe_o, y=YQ):
    """Bộ đồ bày trên khung xe; khung chỉ dùng để che và hắt sáng khi nướng."""
    def f():
        q = Quan()
        with q.tai(0, y, MQ):
            ham(q)
        q.phu = khung()
        q.den = list(q.phu.den) + q.den
        return q
    f.__doc__ = ham.__doc__
    return f


def dia(q, x, y, z=0, r=.10, c=KEM):
    q.tien("trang-men", [(r * .5, 0), (r * .92, .012), (r, .018), (r * .9, .014), (0, .010)], c, 18, (x, y, z))


def lo_than(q, x, y, w, d):
    """Lò than dài: máng sắt, than hồng, vỉ."""
    q.hop("kim-loai", x, y, .05, w, d, .02, "#3a3835", .004)
    for s in (-1, 1):
        q.hop("kim-loai", x + s * w / 2, y, .05, .02, d + .02, .15, "#4a4743", .004), q.hop("kim-loai", x, y + s * d / 2, .05, w, .02, .15, "#4a4743", .004)
        for t in (-1, 1):
            q.hop("kim-loai", x + s * (w / 2 - .05), y + t * (d / 2 - .04), 0, .03, .03, .06, SAT, .003)
    for i in range(int(w * d * 520)):
        a, b = q.g.uniform(-.5, .5, 2)
        r = q.g.uniform(.018, .032)
        do = q.g.random() < .6
        q.tien("den" if do else "do-an", [(0, -.6 * r), (r, -.2 * r), (.8 * r, .5 * r), (0, .7 * r)], ("#ff5a1c" if q.g.random() < .5 else "#d9380f") if do else "#26211f", 6, (x + a * (w - .06), y + b * (d - .06), .095 + q.g.uniform(0, .02)))
    n = int(w / .035)
    for i in range(1, n):
        q.ong("thep", [(x - w / 2 + i * w / n, y - d / 2, .20), (x - w / 2 + i * w / n, y + d / 2, .20)], .0028, n=4)
    q.den.append(((x, y, .16), 3, .15))


def ga(q, x, y, z, rz=0, c="#b8642a"):
    """Gà nướng nguyên con nằm ngửa."""
    with q.tai(x, y, z, rz):
        q.tien("do-an", [(0, -.115), (.045, -.105), (.075, -.06), (.082, 0), (.070, .055), (.042, .095), (0, .108)], c, 16, truc="x")
        for s in (-1, 1):
            q.ong("do-an", [(-.03, s * .055, .03), (.05, s * .068, .055), (.11, s * .045, .05)], [.036, .030, .013], c, 8), q.ong("do-an", [(.11, s * .045, .05), (.155, s * .038, .058)], .009, "#f0e0c4", 6)
            q.ong("do-an", [(-.07, s * .06, .03), (-.02, s * .088, .0), (.03, s * .075, .0)], [.020, .016, .010], "#a85522", 7)


def hop_mang(q, x, y, n=4, w=.16, d=.12):
    """Chồng hộp mang về màu hãng."""
    for i in range(n):
        q.hop("giay", x + q.g.uniform(-.004, .004), y, i * .062, w, d, .058, "nen" if i % 2 else "nhan", .006)


def lo_gia_vi(q, x, y, C=("#c8301f", "#3a1c10", "#e0a02a")):
    for i, c in enumerate(C):
        q.tien("nhua", [(.022, 0), (.024, .09), (.010, .11), (.008, .15), (0, .152)], c, 10, (x + i * .055, y, 0))


def ga_nuong(q):
    """Gà nướng rơm: lò than, gà xiên trục quay, mâm gà, rơm vàng."""
    lo_than(q, -.36, .02, .86, .40)
    for s in (-1, 1):
        q.hop("kim-loai", -.36 + s * .45, .02, .15, .02, .04, .24, SAT, .004)
    q.ong("thep", [(-.86, .02, .35), (.14, .02, .35)], .007, n=6), q.ong("thep", [(-.86, .02, .35), (-.90, .02, .35), (-.90, .02, .28), (-.95, .02, .28)], .007, n=6)
    for i in range(3):
        ga(q, -.66 + i * .29, .02, .35, 0, ("#b8642a", "#a9541f", "#c37434")[i])
    q.hop("go", .50, .10, 0, .46, .34, .035, GO_SANG, .010), ga(q, .44, .12, .115, 25), ga(q, .60, .06, .115, 200, "#a9541f")
    for i in range(3):
        dui_ga(q, .34 + i * .06, -.05, .065, 80 + i * 14)
    hop_mang(q, .40, -.23, 4), lo_gia_vi(q, .58, -.24)
    for i in range(70):
        a = q.g.uniform(-.05, .05, 4)
        q.ong("do-an", [(-.72 + a[0], -.27 + a[1] * .7, .01 + abs(a[2])), (-.30 + a[3], -.27 + a[0] * .7, .015 + abs(a[1]))], .0028, ("#d9b45a", "#c79a3e", "#e8cd80")[i % 3], 4)
    q.ong("do-an", [(-.51, -.31, .03), (-.51, -.27, .075), (-.51, -.23, .03)], .010, "#a9743a", 6)


def xien_nuong(q):
    """Xiên nướng: lò than dài đầy xiên thịt, khay xiên sống, rau."""
    lo_than(q, -.22, -.04, 1.10, .34)

    def xien(x, y, z, rx, k):
        with q.tai(x, y, z, 0, rx):
            q.ong("go", [(0, -.17, 0), (0, .15, 0)], .0028, "#d8b680", 4)
            for j in range(5):
                q.tien("do-an", [(0, -.020), (.017, -.016), (.021, 0), (.017, .016), (0, .020)], (("#9c4a26", "#b8602e", "#7f3a1e"), ("#a8512c", "#5f8f3c", "#c8402a"), ("#d99a4a", "#c98434", "#e2ab60"))[k][j % 3], 8, (0, -.055 + j * .042, 0), truc="y")
    for i in range(17):
        xien(-.72 + i * .063, -.10, .222, 0, i // 6)
    for t, (x, k) in enumerate(((.46, 1), (.66, 0))):
        q.hop("thep", x, .06, 0, .18, .42, .02, r=.006)
        for i in range(6):
            xien(x - .065 + i * .026, .06, .040 + .02 * (i % 2), 0, k)
    lo_gia_vi(q, .44, -.27), q.tien("trang-men", [(.04, 0), (.075, .05), (.070, .05), (0, .035)], KEM, 16, (.68, -.27, 0)), q.tien("do-an", [(.068, .042), (0, .044)], "#8f2a16", 14, (.68, -.27, 0))
    q.ong("go", [(.55, -.27, .01), (.60, -.27, .10)], .006, GO, 5)
    sot(q, -.52, .27, 0, .44, .14, .08), q.tan(-.52, .27, .11, .18, .06, .05, 16, .13, 3, "#d5f0b0")


def khoai_lac(q):
    """Khoai lắc: bếp chiên hai ngăn, giỏ khoai vàng, ống giấy đầy khoai, lọ bột."""
    q.hop("thep", -.46, .06, 0, .60, .46, .22, r=.012)
    for s in (-1, 1):
        x = -.46 + s * .145
        q.ho("do-an", x, .06, .205, .25, .36, .017, "#8a5a1c", "-z"), q.hop("thep", x, -.12, .10, .24, .02, .05, r=.004)
        q.tien("nhua", [(.022, 0), (.020, .02), (0, .022)], "#1c1c1c", 12, (x, -.175, .10), truc="y")
        with q.tai(x, .06, .23):
            for t in (-1, 1):
                q.ong("thep", [(t * .10, -.15, .09), (t * .10, .15, .09), (t * .09, .13, 0), (t * .09, -.13, 0), (t * .10, -.15, .09)], .004, n=4), q.ong("thep", [(-.10, t * .15, .09), (.10, t * .15, .09)], .004, n=4)
            q.ong("nhua", [(0, -.15, .09), (0, -.24, .12), (0, -.34, .13)], .011, "#1c1c1c", 6)
            for i in range(110):
                p, a = q.g.uniform(-1, 1, 2) * [.075, .115], q.g.uniform(0, 180)
                with q.tai(*p, .015 + .075 * q.g.random(), a, q.g.uniform(-25, 25)):
                    q.ho("do-an", 0, 0, 0, .010, .066, .010, ("#e9b23e", "#d99a2c", "#f2c65c")[i % 3], "-z")
    q.hop("thep", .30, .02, 0, .72, .52, .03, r=.008)
    for i in range(6):
        for j in range(3):
            with q.tai(.02 + i * .112, -.14 + j * .15, .03):
                q.tien("giay", [(.030, 0), (.044, .11), (.042, .11), (.028, .02)], ("nen", "nhan", "chinh")[(i + j) % 3], 12)
                for k in range(11):
                    a = q.g.uniform(0, 6.28)
                    r = .028 * q.g.random() ** .5
                    q.ong("do-an", [(r * .6 * np.cos(a), r * .6 * np.sin(a), .07), (r * 1.3 * np.cos(a), r * 1.3 * np.sin(a), .15 + .03 * q.g.random())], .0052, ("#e9b23e", "#f2c65c")[k % 2], 4)
    for i, c in enumerate(("#e07a1c", "#8fae2c", "#c8301f", "#f0d9a0")):
        q.tien("kinh-ly", [(.030, 0), (.032, .09)], n=12, tam=(-.74 + i * .075, -.27, 0)), q.tien("do-an", [(.028, .004), (.028, .06), (0, .062)], c, 12, (-.74 + i * .075, -.27, 0)), q.tien("nhua", [(.034, .088), (.032, .115), (0, .117)], "#2a2826", 12, (-.74 + i * .075, -.27, 0))
    hop_mang(q, .74, -.02, 5, .10, .16)


def ban_coc(q, do=None, C=("nhan", "chinh")):
    """Hai bàn nhựa thấp và ghế cóc trước xe."""
    for i, x in enumerate((-.62, .66)):
        with q.tai(x, -YQ - .92 + .06 * i, -MQ, 6 - 14 * i):
            q.tien("nhua", [(.20, .40), (.22, .405), (.225, .425), (.215, .435), (0, .435)], C[1], 22)
            for a in np.radians([45, 135, 225, 315]):
                q.ong("nhua", [(.14 * np.cos(a), .14 * np.sin(a), .41), (.18 * np.cos(a), .18 * np.sin(a), 0)], [.022, .017], C[1], 6)
            for a in ((-155, -20, 95) if i else (-160, -35, 80)):
                b = np.radians(a)
                ghe_dua(q, .40 * np.cos(b), .33 * np.sin(b), 0, C[0], .27)
            with q.tai(0, 0, .435):
                do and do(q, i)


def ca_phe(q):
    """Cà phê vỉa hè: hàng phin đang nhỏ giọt, ấm đồng, vợt vải, hũ cà phê, thùng đá, bàn ghế cóc."""
    for i in range(5):
        for j in range(2):
            q.phin(-.72 + i * .115, -.24 + j * .13, .012)
    q.hop("thep", -.49, -.175, 0, .62, .28, .012, r=.004)
    # bếp nhỏ và ấm
    q.hop("kim-loai", -.52, .16, 0, .36, .26, .09, SAT, .010), q.tien("kim-loai", [(.07, .09), (.075, .105), (.05, .10)], "#4a4743", 14, (-.52, .16, 0))
    q.tien("dong", [(.075, .11), (.10, .13), (.112, .19), (.085, .26), (.045, .285), (.045, .295), (.02, .31), (.016, .33), (0, .335)], "#d99a4a", n=22, tam=(-.52, .16, 0)), q.ong("dong", [(-.42, .16, .18), (-.36, .16, .23), (-.33, .16, .29)], [.022, .014, .010], "#d99a4a", 8), q.ong("go", [(-.60, .16, .28), (-.58, .16, .38), (-.46, .16, .38), (-.44, .16, .28)], .010, GO_TOI, 7)
    # siêu và vợt vải
    q.tien("thep", [(.085, 0), (.09, .01), (.09, .20), (.094, .205), (.086, .20), (.086, .15)], n=22, tam=(-.16, .14, 0)), q.tien("do-an", [(.086, .15), (0, .152)], "#24110a", 18, (-.16, .14, 0))
    a = np.arange(16) * np.pi / 8
    q.ong("thep", np.c_[-.16 + .072 * np.cos(a), .14 + .072 * np.sin(a), np.full(16, .27)], .004, n=5, kin=True, len_=(0, 0, 1)), q.tien("vai", [(0, .10), (.030, .13), (.060, .21), (.072, .27), (.066, .27), (.05, .20), (0, .15)], "#a8764a", 14, (-.16, .14, 0)), q.ong("go", [(-.09, .14, .27), (.12, .10, .30)], .007, GO, 6)
    # hũ cà phê, lon sữa
    for i, c in enumerate(("#2b150c", "#3d2113", "#d9c39a")):
        x = .10 + i * .13
        q.tien("do-an", [(.045, .004), (.047, .10), (0, .102)], c, 14, (x, .20, 0)), q.tien("kinh-ly", [(.050, 0), (.053, .13), (.044, .145)], n=16, tam=(x, .20, 0)), q.tien("dong", [(.048, .145), (.048, .17), (0, .175)], "#d99a4a", n=14, tam=(x, .20, 0))
    for i in range(6):
        q.tien("giay", [(.034, 0), (.034, .075), (0, .076)], "nhan" if i % 2 else KEM, 14, (.03 + (i % 3) * .072, .02, .076 * (i // 3)))
    # thùng đá, ly úp
    q.hop("son-bong", .60, .10, 0, .34, .34, .24, "chinh", .02), q.hop("son-bong", .60, .10, .24, .36, .36, .03, "nhan", .012)
    for i in range(6):
        for j in range(3):
            q.tien("kinh-ly", [(.034, 0), (.027, .09), (0, .091)], n=10, tam=(.02 + i * .078, -.27 + j * .075, .012))
    q.hop("thep", .215, -.195, 0, .50, .26, .012, r=.004)
    for i in range(3):
        ly_nuoc(q, .56 + i * .09, -.22, 0, "#5a2c14", "#c08a52", chau_=False)

    def do(q, i):
        q.phin(-.07, .03, 0), ly_nuoc(q, .08, -.05, 0, "#4a2310", "#b98350", chau_=False)
    ban_coc(q, do)


def che(q):
    """Chè và sữa đậu: hũ thuỷ tinh nhiều màu, ly chè ba tầng, bát chè, nải lá dứa."""
    M = ("#b5432f", "#f0d9a8", "#5f8f3c", "#3a1a14", "#e8a73a", "#f3efe6", "#7b3f78")
    for i, c in enumerate(M):
        x = -.72 + i * .152
        q.tien("do-an", [(.056, .006), (.060, .15), (0, .153)], c, 16, (x, .18, 0)), q.tien("kinh-ly", [(.060, 0), (.066, .01), (.066, .19), (.050, .21)], n=18, tam=(x, .18, 0)), q.tien("nhua", [(.054, .205), (.054, .23), (.015, .235), (.018, .255), (0, .26)], "nhan", 14, (x, .18, 0))
        for k in range(14):
            a = q.g.uniform(0, 6.28)
            q.tien("do-an", [(0, -.012), (.013, 0), (0, .012)], c, 6, (x + .050 * np.cos(a), .18 + .050 * np.sin(a), .02 + .13 * q.g.random()))
    T = (("#b5432f", "#f3efe6", "#5f8f3c"), ("#e8a73a", "#f3efe6", "#7b3f78"), ("#3a1a14", "#f0d9a8", "#5f8f3c"))
    q.hop("thep", -.28, -.17, 0, 1.0, .30, .012, r=.004)
    for i in range(9):
        for j in range(2):
            x, y, m = -.70 + i * .105, -.235 + j * .125, T[(i + j) % 3]
            for k in range(3):
                q.tien("do-an", [(.026 + .0035 * k, .016 + .034 * k), (.0295 + .0035 * k, .050 + .034 * k), (0, .051 + .034 * k)], m[k], 12, (x, y, 0))
            q.tien("kinh-ly", [(.029, .012), (.041, .145)], n=12, tam=(x, y, 0)), q.tien("do-an", [(.034, .118), (.028, .140), (0, .152)], "#fbfaf5", 10, (x, y, 0)), q.ong("nhua", [(x, y, .10), (x + .014, y, .21)], .0045, "nen", 5)
    # máy xay đá, chồng bát, lá dứa
    q.hop("son-bong", .56, .12, 0, .22, .22, .06, "nhan", .02), q.tien("son-bong", [(.04, .06), (.036, .30)], "nhan", 14, (.56, .19, 0)), q.tien("son-bong", [(.09, .26), (.10, .30), (.10, .36), (.05, .40), (0, .40)], "nhan", 20, (.56, .11, 0)), q.tien("thep", [(.07, .06), (.085, .11), (.08, .11), (.05, .07)], n=18, tam=(.56, .10, 0)), q.tien("do-an", [(.075, .10), (.04, .15), (0, .17)], "#eef6fa", 14, (.56, .10, 0))
    q.ong("thep", [(.66, .11, .33), (.72, .11, .33), (.74, .11, .40), (.78, .11, .40)], .008, n=6)
    for i in range(4):
        for j in range(3):
            q.tien("trang-men", [(.026, 0), (.045, .015), (.060, .045), (.056, .045)], KEM, 12, (.34 + i * .135, -.05, j * .018))
        bat(q, .34 + i * .135, -.22, 0, trong=M[(i * 2) % 7], r=.055, rau=False)
    for i in range(16):
        a = (i - 8) * .035
        q.ong("do-an", [(-.02 + a * .2, .32, .0), (-.02 + a * .7, .31, .20), (-.02 + a * 1.9, .30, .38 + .05 * (i % 3))], [.012, .010, .002], ("#4f8a34", "#5e9a34", "#3f7a2c")[i % 3], 4, det=(.25, 1))

    def do(q, i):
        bat(q, -.07, .02, 0, trong=M[i * 2], r=.058, rau=False), bat(q, .08, -.05, 0, trong=M[4 - i], r=.058, rau=False)
    ban_coc(q, do)


def da_bao(q):
    """Đá bào si rô: núi đá nhiều màu, chai si rô, máy bào tay."""
    M = ("#e23a4a", "#f2a22c", "#4fb04a", "#3a86d8", "#c04fb0", "#f2d23c")
    q.hop("thep", -.30, -.12, 0, .98, .40, .012, r=.004)
    for i in range(6):
        for j in range(2):
            x, y, c = -.70 + i * .16, -.23 + j * .20, M[(i + j * 2) % 6]
            q.tien("kinh-ly", [(.030, .012), (.034, .02), (.066, .075), (.069, .08)], n=16, tam=(x, y, 0))
            q.tien("do-an", [(.056, .062), (.064, .078), (.060, .105), (.044, .140), (.022, .168), (0, .178)], "#f2f8fb", 14, (x, y, 0)), q.tien("do-an", [(.050, .134), (.047, .144), (.024, .172), (0, .183)], c, 12, (x + .003, y, 0))
            for k in range(3):
                a = k * 2.1 + i
                q.ong("do-an", [(x + .03 * np.cos(a), y + .03 * np.sin(a), .162), (x + .064 * np.cos(a), y + .064 * np.sin(a), .10)], [.014, .007], c, 6)
    for i in range(9):
        c = M[i % 6]
        q.tien("do-an", [(.030, .004), (.032, .15), (.014, .20)], c, 12, (-.74 + i * .088, .20, 0)), q.tien("kinh-ly", [(.033, 0), (.035, .155), (.015, .21), (.015, .245)], n=12, tam=(-.74 + i * .088, .20, 0)), q.tien("thep", [(.012, .245), (.008, .27), (.004, .31), (0, .31)], n=8, tam=(-.74 + i * .088, .20, 0))
    # máy bào quay tay
    with q.tai(.48, .10):
        q.hop("son-bong", 0, 0, 0, .34, .28, .04, "nen", .014)
        for s in (-1, 1):
            q.ong("son-bong", [(s * .13, .08, .04), (s * .13, .08, .44)], .016, "nen", 9)
        q.hop("son-bong", 0, .06, .42, .34, .12, .05, "nen", .014), q.ong("thep", [(0, .04, .24), (0, .04, .54)], .012, n=8), q.hop("do-an", 0, .03, .22, .15, .15, .13, "#e6f3f8", .014), q.tien("thep", [(.10, .19), (.10, .215), (0, .216)], n=20, tam=(0, .03, 0))
        a = np.arange(20) * np.pi / 10
        q.ong("thep", np.c_[.215 + 0 * a, .06 + .12 * np.cos(a), .445 + .12 * np.sin(a)], .010, n=6, kin=True, len_=(1, 0, 0)), q.ong("thep", [(.16, .06, .445), (.215, .06, .445)], .012, n=6), q.ong("go", [(.215, .18, .445), (.30, .18, .445)], .012, GO, 7)
        q.tien("do-an", [(.075, .04), (.05, .09), (.02, .13), (0, .14)], "#f2f8fb", 14, (0, .02, 0))
    for i in range(4):
        ly_nuoc(q, .32 + i * .11, -.23, 0, M[i], "#f6fbfd", chau_=False)

    def do(q, i):
        q.tien("kinh-ly", [(.030, 0), (.034, .008), (.066, .063), (.069, .068)], n=16), q.tien("do-an", [(.056, .05), (.064, .066), (.044, .128), (0, .166)], "#f2f8fb", 14), q.tien("do-an", [(.050, .118), (.024, .160), (0, .172)], M[i * 3], 12)
    ban_coc(q, do)


def trai_cay(q):
    """Trái cây: ba bậc sọt nghiêng trên quầy, thúng tre đầy quả dưới đất, cân treo."""
    k = 0
    for j in range(2):
        for i in range(4):
            x, y, z = -.60 + i * .40, -.17 + j * .30, .02 + j * .15
            c, r = TRAI_CAY[k % 8]
            k += 1
            with q.tai(x, y, z, 0, 12):
                sot(q, 0, 0, 0, .385, .28, .10, "may", GO_SANG), qua(q, 0, 0, .02, .34, .24, c, r)
            with q.tai(x, y - .155, z + .07, 0, -10):
                q.hop("giay", 0, 0, 0, .12, .004, .075, KEM, .001)
    q.hop("go", 0, .13, 0, 1.6, .26, .13, GO, .006)
    for t, (x, y, r, m) in enumerate(((-.72, -1.18, .30, 0), (0, -1.28, .33, 3), (.74, -1.16, .30, 7))):  # thúng tre
        with q.tai(x, y, -MQ):
            q.tien("may", [(r * .62, 0), (r * .70, .02), (r * .96, .20), (r * 1.03, .23), (r * 1.03, .255), (r * .97, .25), (r * .90, .16), (0, .14)], "#c79a5b", 26)
            for zz in (.06, .11, .16):
                a = np.arange(26) * np.pi / 13
                R = r * (.72 + .24 * zz / .20)
                q.ong("may", np.c_[R * np.cos(a), R * np.sin(a), zz + .006 * (-1.) ** np.arange(26)], .008, "#a97c40", 4, kin=True, len_=(0, 0, 1))
            for i in range(34):
                c, k = TRAI_CAY[(m + (i % 3 == 0)) % 8]
                a, s = i * 2.4, (i / 34) ** .5
                q.tien("do-an", [(0, -.94), (.62, -.72), (.97, -.1), (.86, .5), (.4, .87), (.06, .80), (0, .78)], c, 8, (r * .80 * s * np.cos(a), r * .80 * s * np.sin(a), .25 + .11 * (1 - s ** 2)), co=k * q.g.uniform(.9, 1.08))
            q.tan(0, 0, .27, r * .95, r * .95, .03, 7, .14, 3)
    # cân treo và chuối
    q.ong("thep", [(.62, -.10, 1.10), (.62, -.10, .93)], .005, n=5), q.tien("son-bong", [(0, -.03), (.085, -.028), (.09, 0), (.085, .028), (0, .03)], "nhan", 20, (.62, -.10, .84), truc="y"), q.tien("trang-men", [(.075, -.030), (0, -.032)], KEM, 18, (.62, -.10, .84), truc="y")
    q.ong("thep", [(.62, -.134, .84), (.65, -.134, .88)], .004, "#c8301f", 4)
    for a in (0, 2.1, 4.2):
        q.ong("thep", [(.62, -.10, .75), (.62 + .11 * np.cos(a), -.10 + .11 * np.sin(a), .58)], .0025, n=4)
    q.tien("thep", [(0, .545), (.09, .555), (.125, .585), (.120, .587), (0, .56)], n=22, tam=(.62, -.10, 0)), qua(q, .62, -.10, .56, .16, .16, "#e2622a", .038, 1)
    q.ong("thep", [(-.62, -.08, 1.08), (-.62, -.08, .92)], .004, n=5)
    for i in range(16):
        a, zz = i * 1.1, .90 - .035 * (i // 4)
        R = .05 + .012 * (i // 4)
        q.ong("do-an", [(-.62 + .02 * np.cos(a), -.08 + .02 * np.sin(a), zz), (-.62 + R * 1.5 * np.cos(a), -.08 + R * 1.5 * np.sin(a), zz - .05), (-.62 + R * 1.7 * np.cos(a), -.08 + R * 1.7 * np.sin(a), zz + .01)], [.010, .017, .006], ("#f0c832", "#e6bb2a")[i % 2], 6)


def banh_cuon(q):
    """Bánh cuốn: hai nồi hấp căng vải, bánh cuốn trên lá chuối, chả, bát nước chấm."""
    for x in (-.56, -.12):
        q.tien("thep", [(.19, 0), (.20, .012), (.20, .20), (.206, .21)], n=28, tam=(x, .08, 0)), q.tien("vai", [(.206, .16), (.210, .205), (.200, .222), (.02, .226), (0, .226)], "#f6f1e4", 28, (x, .08, 0))
        for s in (-1, 1):
            q.ong("thep", [(x + s * .20, .02, .12), (x + s * .24, .03, .13), (x + s * .24, .13, .13), (x + s * .20, .14, .12)], .008, n=6)
    q.tien("do-an", [(.155, .226), (.150, .231), (0, .232)], "#fbf8ee", 24, (-.56, .08, 0))
    q.tien("may", [(.215, .235), (.17, .29), (.05, .345), (.012, .35), (.016, .38), (0, .385)], "#c79a5b", 24, (-.12, .08, 0)), q.tien("may", [(.215, .225), (.222, .235), (.215, .245)], "#a97c40", 24, (-.12, .08, 0))
    q.ong("may", [(-.38, -.10, .24), (-.72, .20, .245)], .006, "#d8b680", 5)
    # khay lá chuối bày bánh
    for k, (x, y) in enumerate(((.42, .16), (.42, -.12), (-.34, -.23))):
        q.hop("may", x, y, 0, .52, .22, .02, "#a97c40", .006), q.hop("do-an", x, y, .02, .48, .20, .004, "#4f8a34", .001)
        for i in range(9):
            with q.tai(x - .20 + i * .05, y, .042):
                q.tien("do-an", [(0, -.078), (.016, -.076), (.020, -.06), (.021, 0), (.020, .06), (.016, .076), (0, .078)], "#f7f1e2", 10, truc="y"), q.tien("do-an", [(.008, .004), (0, .006)], "#5a3a22", 6, (0, -.02, .018)), q.tien("do-an", [(.007, .004), (0, .006)], "#c98434", 6, (.002, .03, .018)), q.tien("do-an", [(.006, .004), (0, .006)], "#5f8f3c", 6, (-.003, .005, .018))
    q.hop("go", -.70, -.24, 0, .17, .20, .022, GO_SANG, .006)
    for i in range(6):
        q.tien("do-an", [(0, -.006), (.034, -.005), (.034, .005), (0, .006)], ("#d99a7a", "#c9805e")[i % 2], 14, (-.70, -.29 + i * .020, .055), truc="y")
    for i in range(4):
        q.tien("trang-men", [(.022, 0), (.044, .028), (.041, .028), (0, .02)], KEM, 12, (.10, -.27 + i * .10, 0)), q.tien("do-an", [(.038, .024), (0, .025)], "#b5651f", 10, (.10, -.27 + i * .10, 0)), q.tien("do-an", [(.008, .025), (0, .028)], "#c8301f", 6, (.11, -.27 + i * .10, 0))
    lo_gia_vi(q, .02, .30), hop_mang(q, .74, .02, 4, .11, .14)


def banh_xeo(q):
    """Bánh xèo: ba chảo gang trên bếp lửa, bánh gập nửa, rổ rau, bát bột vàng."""
    for i in range(3):
        x, y = -.58 + i * .40, .08 - .04 * (i % 2)
        q.hop("kim-loai", x, y, 0, .30, .30, .06, SAT, .010)
        for a in np.arange(8) * np.pi / 4:
            q.tien("den", [(.012, .06), (.008, .085), (0, .10)], "#4a8cff", 6, (x + .06 * np.cos(a), y + .06 * np.sin(a), 0))
        q.tien("kim-loai", [(.12, .10), (.17, .135), (.182, .155), (.175, .157), (.12, .115), (0, .112)], "#2a2928", 28, (x, y, 0)), q.ong("go", [(x + .05, y - .16, .15), (x + .08, y - .27, .18), (x + .10, y - .36, .185)], [.014, .016, .014], GO_TOI, 8)
        nua = i != 1
        t = np.linspace(0, np.pi if nua else 2 * np.pi, 19)
        R = .152 * (1 + .03 * np.sin(t * 9))
        for z, s in ((.125, 1), (.150, .97)) if nua else ((.120, .97),):
            P = np.vstack([[[x, y - .02 * nua, z + .012]], np.c_[x + R * s * np.cos(t), y - .02 * nua + R * s * np.sin(t), np.full(19, z)]])
            q.dat("do-an", P, [[0, k + 1, k + 2] for k in range(18)], np.tile([0., 0, 1], (20, 1)), "#eab32c"), q.ong("do-an", P[1:], .006, "#c9801e", 5, len_=(0, 0, 1))
        for k in range(12):
            a, r = q.g.uniform(.2, np.pi - .2), q.g.uniform(.02, .12)
            q.tien("do-an", [(0, -.012), (.011, -.004), (.012, .004), (0, .012)], ("#e2703a", "#f6efe0", "#5f8f3c")[k % 3], 6, (x + r * np.cos(a), y + r * np.sin(a) - .01, .14 + .02 * nua))
    q.den.append(((-.18, -.1, .3), 2, .1))
    q.tien("may", [(.15, 0), (.20, .09), (.205, .10), (.19, .10), (.14, .02), (0, .015)], "#c79a5b", 22, (.60, .13, 0)), q.tan(.60, .13, .12, .16, .16, .07, 30, .15, 3, "#d5f0b0"), q.tan(.60, .13, .16, .10, .10, .05, 12, .13, 0)
    q.tien("trang-men", [(.05, 0), (.10, .07), (.095, .07), (.05, .03)], KEM, 18, (.36, -.23, 0)), q.tien("do-an", [(.088, .058), (0, .060)], "#efc648", 16, (.36, -.23, 0)), q.ong("thep", [(.36, -.23, .06), (.46, -.19, .16)], .006, n=5)
    dia(q, .60, -.22, 0, .13)
    t = np.linspace(0, np.pi, 13)
    P = np.vstack([[[.60, -.25, .05]], np.c_[.60 + .11 * np.cos(t), -.25 + .11 * np.sin(t), np.full(13, .032)]])
    q.dat("do-an", P, [[0, k + 1, k + 2] for k in range(12)], np.tile([0., 0, 1], (14, 1)), "#eab32c"), q.ong("do-an", P[1:], .007, "#c9801e", 5, len_=(0, 0, 1)), lo_gia_vi(q, -.76, .28)


def banh_mi_o(q, x, y, z, rz=0, co=1.0, kep=False):
    """Ổ bánh mì hai đầu nhọn, có đường rạch hoặc đã kẹp nhân."""
    with q.tai(x, y, z, rz):
        H = [(0, -.125), (.014, -.115), (.030, -.08), (.038, -.03), (.038, .03), (.030, .08), (.014, .115), (0, .125)]
        q.tien("do-an", H, ("#c98434", "#d2934a", "#bf7728")[int(q.g.integers(3))], 12, truc="x", co=co)
        if kep:
            q.hop("do-an", 0, -.012 * co, .022 * co, .19 * co, .05 * co, .012 * co, "#6fa83c", .004), q.hop("do-an", 0, -.016 * co, .030 * co, .17 * co, .036 * co, .010 * co, "#b9705a", .004), q.hop("do-an", 0, -.020 * co, .038 * co, .15 * co, .014 * co, .010 * co, "#e07a1c", .003)
        else:
            for i in (-1, 0, 1):
                q.ong("do-an", [((i * .055 - .018) * co, -.012 * co, .034 * co), ((i * .055 + .018) * co, .012 * co, .034 * co)], .006 * co, "#f0cf90", 5)


def banh_mi(q):
    """Bánh mì: tủ kính đầy ổ vàng, khay nhân, chảo trứng, thớt và ổ đã kẹp."""
    for j in range(2):
        for k in range(3):
            for i in range(3):
                banh_mi_o(q, -.24 - .27 * (1 - i), -.14 + .13 * k, .045 + .35 * j, 0)
                if k < 2:
                    banh_mi_o(q, -.24 - .27 * (1 - i) + .02, -.075 + .13 * k, .105 + .35 * j, 4)
    q.hop("go", .46, -.16, 0, .40, .24, .03, GO_SANG, .008), banh_mi_o(q, .40, -.12, .06, 12, 1, True), banh_mi_o(q, .50, -.21, .06, -8, 1, True)
    q.hop("kim-loai", .34, .15, 0, .18, .22, .05, SAT, .008), q.tien("kim-loai", [(.07, .055), (.088, .085), (.083, .086), (0, .062)], "#2a2928", 22, (.34, .15, 0)), q.ong("nhua", [(.34, .06, .08), (.34, -.03, .11)], .010, "#1c1c1c", 6)
    q.tien("do-an", [(.055, .068), (.050, .073), (0, .074)], "#fbf8ee", 14, (.34, .16, 0)), q.tien("do-an", [(.020, .074), (.012, .084), (0, .087)], "#f0a81e", 10, (.345, .165, 0))
    for i, c in enumerate(("#8f3a24", "#b9705a", "#e07a1c")):
        q.hop("thep", .50 + i * .085, .16, 0, .078, .22, .05, r=.004), q.hop("do-an", .50 + i * .085, .16, .042, .066, .20, .014, c, .005)
    q.tan(.655, -.01, .05, .05, .05, .04, 10, .10, 3), lo_gia_vi(q, .52, -.01)


def ga_ran(q):
    """Gà rán cay: tủ kính hai tầng gà vàng giòn, xô giấy, bếp chiên."""
    for j in range(2):
        for i in range(3):
            x, z = -.52 + i * .28, .35 * j + .02
            q.hop("thep", x, 0, z, .25, .44, .02, r=.004)
            for k in range(13):
                p = q.g.uniform(-1, 1, 2) * [.085, .17]
                dui_ga(q, x + p[0], p[1], z + .045 + .035 * (k > 8), q.g.uniform(0, 360))
    q.hop("thep", .46, .12, 0, .38, .30, .16, r=.010), q.ho("do-an", .46, .12, .145, .32, .24, .017, "#8a5a1c", "-z")
    for i in range(7):
        dui_ga(q, .34 + (i % 4) * .075, .07 + .10 * (i // 4), .172, i * 50)
    for x in (.34, .52):
        q.tien("giay", [(.050, 0), (.070, .13), (.067, .13), (.050, .06)], "nen", 18, (x, -.17, 0)), q.tien("giay", [(.0585, .05), (.0655, .10)], "nhan", 18, (x, -.17, 0))
        for i in range(6):
            dui_ga(q, x + .034 * np.cos(i), -.17 + .034 * np.sin(i), .135 + .012 * (i % 2), i * 60)
    lo_gia_vi(q, .62, -.10, ("#c8301f", "#e07a1c")), khoai(q, .64, -.23, 0)


def xuc_xich(q):
    """Xúc xích kẹp: máy lăn xúc xích, tủ kính bày bánh đã kẹp, chai tương."""
    def kep(x, y, z, rz=0):
        with q.tai(x, y, z, rz):
            for s in (-1, 1):
                q.tien("do-an", [(0, -.085), (.016, -.078), (.021, -.05), (.021, .05), (.016, .078), (0, .085)], "#dba357", 10, (0, s * .018, .018), truc="x")
            q.tien("do-an", [(0, -.102), (.010, -.098), (.015, -.085), (.015, .085), (.010, .098), (0, .102)], "#a83c22", 10, (0, 0, .036), truc="x")
            t = np.linspace(-.075, .075, 15)
            q.ong("do-an", np.c_[t, .008 * np.sin(t * 160), np.full(15, .053)], .0035, "#f2c230", 5)
    for j in range(2):
        for i in range(3):
            for k in range(4):
                q.hop("giay", -.52 + i * .28, -.18 + k * .115, .35 * j + .012, .23, .09, .006, "nhan" if (i + k) % 2 else "chinh", .001), kep(-.52 + i * .28, -.18 + k * .115, .35 * j + .02)
    q.hop("thep", .46, .06, 0, .42, .34, .10, r=.012)
    for k in range(6):
        q.ong("thep", [(.27, -.07 + k * .052, .115), (.65, -.07 + k * .052, .115)], .013, n=9)
    for k in range(5):
        for s in (0, 1):
            q.tien("do-an", [(0, -.080), (.010, -.076), (.016, -.062), (.016, .062), (.010, .076), (0, .080)], "#a83c22", 10, (.365 + s * .19, -.044 + k * .052, .137), truc="x")
    kep(.38, -.22, .008, 6), kep(.58, -.21, .008, -8)
    for i, c in enumerate(("#c8301f", "#f2c230", "#f7efdf")):
        q.tien("nhua", [(.024, 0), (.026, .11), (.010, .13), (.004, .17), (0, .17)], c, 12, (.29 + i * .06, .285, 0))


def ca_vien(q):
    """Cá viên chiên: chảo dầu lớn, xiên cá viên dựng quanh, hũ tương."""
    q.hop("kim-loai", -.22, .02, 0, .42, .42, .07, SAT, .012), q.tien("thep", [(.14, .075), (.215, .13), (.225, .15), (.218, .15), (.19, .125)], n=30, tam=(-.22, .02, 0)), q.tien("do-an", [(.20, .128), (0, .130)], "#b9761c", 26, (-.22, .02, 0))

    def vien(x, y, z, c, r=.019):
        q.tien("do-an", [(0, -1), (.7, -.7), (1, 0), (.7, .7), (0, 1)], c, 9, (x, y, z), co=r)
    C = ("#d99a3c", "#c9822c", "#e6b25c", "#b8642a")
    for i in range(34):
        a, r = i * 2.4, .18 * (i / 34) ** .5
        vien(-.22 + r * np.cos(a), .02 + r * np.sin(a), .137, C[i % 4])
    # khay dựng xiên
    for x0, m in ((.18, 0), (.42, 1)):
        q.hop("thep", x0, .10, 0, .22, .30, .07, r=.006)
        for i in range(4):
            for j in range(4):
                x, y = x0 - .075 + i * .05, .0 + j * .065
                q.ong("go", [(x, y, .06), (x, y - .02, .30)], .0025, "#d8b680", 4)
                for k in range(3):
                    vien(x, y - .02 * (.10 + .04 * k) / .24, .15 + .037 * k, (C, ("#e2703a", "#f3e6cd", "#5f8f3c", "#d99a3c"))[m][(i + k) % 4], .0185)
    for i, c in enumerate(("#c8301f", "#8f2a16", "#e0a02a")):
        q.tien("trang-men", [(.03, 0), (.045, .06), (.041, .06), (.030, .04)], KEM, 14, (.14 + i * .115, -.22, 0)), q.tien("do-an", [(.040, .048), (0, .050)], c, 12, (.14 + i * .115, -.22, 0))
    for i in range(3):
        q.tien("giay", [(.026, 0), (.042, .075), (.040, .075), (.025, .02)], "nen", 14, (-.42 + i * .11, -.27, 0))
        for k in range(4):
            vien(-.42 + i * .11 + .018 * np.cos(k * 1.6), -.27 + .018 * np.sin(k * 1.6), .078, C[k])


def kem(q):
    """Kem ốc quế: tủ kem tám ngăn màu, giá cắm ốc quế, ly kem."""
    M = ("#f4b6c2", "#6b3f2a", "#f7f0dc", "#9ed0a0", "#f2c65c", "#b89ad8", "#f08a7a", "#8fd0e0")
    q.hop("son-bong", -.12, .02, 0, .78, .46, .10, "chinh", .02)
    for i in range(8):
        x, y = -.405 + (i % 4) * .19, -.075 + (i // 4) * .20
        q.hop("thep", x, y, .085, .175, .18, .022, r=.006), q.hop("do-an", x, y, .095, .155, .16, .020, M[i], .010)
        for k in range(5):
            p = q.g.uniform(-1, 1, 2) * [.045, .05]
            q.tien("do-an", [(.034, 0), (.036, .012), (.022, .034), (0, .040)], M[i], 10, (x + p[0], y + p[1], .108))
    q.anh("kinh", -.12, -.21, .20, .78, .20), q.ong("thep", [(-.51, -.21, .30), (.27, -.21, .30)], .007, n=6)
    for x in (-.51, .27):
        q.ong("thep", [(x, -.21, .09), (x, -.21, .30)], .007, n=6)

    def oc(x, y, z, c, d=None):
        q.tien("do-an", [(0, 0), (.006, .002), (.030, .10), (.031, .108), (.027, .108)], "#d9a25a", 12, (x, y, z))
        for k in range(4):
            q.ong("do-an", [(x + .006 * np.cos(k * 1.57), y + .006 * np.sin(k * 1.57), z + .01), (x + .0305 * np.cos(k * 1.57 + 1), y + .0305 * np.sin(k * 1.57 + 1), z + .10)], .0022, "#b97c38", 4)
        q.tien("do-an", [(.028, .102), (.038, .112), (.036, .138), (.022, .156), (0, .162)], c, 14, (x, y, z))
        if d:
            q.tien("do-an", [(.026, .150), (.031, .162), (.027, .182), (.014, .196), (0, .199)], d, 12, (x, y, z)), q.tien("do-an", [(0, .195), (.010, .204), (0, .214)], "#c8202c", 8, (x, y, z))
    q.hop("go", .42, .06, .10, .22, .36, .015, GO_SANG, .004)
    for s in (-1, 1):
        q.hop("go", .42, .06 + s * .17, 0, .20, .015, .10, GO_SANG, .004)
    for i in range(3):
        for j in range(4):
            oc(.35 + i * .07, -.075 + j * .09, .055, M[(i * 3 + j) % 8], M[(i + j * 2 + 3) % 8] if (i + j) % 2 else None)
    for i in range(4):  # ốc rỗng xếp chồng
        for k in range(5):
            q.tien("do-an", [(0, 0), (.006, .002), (.030, .10), (.027, .108)], "#d9a25a", 10, (-.42 + i * .075, .295, .02 + k * .022))
    for i in range(3):
        x = .06 + i * .10
        q.tien("giay", [(.026, 0), (.036, .05), (.034, .05), (.024, .02)], "nen", 14, (x, -.285, 0)), q.tien("do-an", [(.034, .048), (.032, .070), (.015, .088), (0, .092)], M[i * 2 + 4 - 4 * (i > 1)], 12, (x, -.285, 0))
