"""Bốn vỏ nhà còn lại: nhà ống ba tầng, nhà mái ngói, nhà trệt, nhà lớn hai gian. Kiểu dáng tự nghĩ. Bên trong đặt ruột quán của ruot.py."""
import numpy as np
from do_quan import GO, GO_SANG, GO_TOI, KEM, MT, SAT, T1, T2, T3, Quan, chop, khung_kinh, mai_hien
from khoi_mem import chuan, tien
from nha_lau import bien_hieu
from ruot import phong_gia

B = "vua-min"
T4 = 10.18


# ----- mảnh dùng chung -----
def vo_nha(q, w, sau, cao, tang, c="tuong"):
    """Hai tường bên và tường sau có cửa sổ ở các tầng. tang: cao độ sàn các tầng trên."""
    dai = sau - MT
    ys = [y for y in (-2.3, .4, 2.6) if y + .8 < sau - .3]
    lo = [(y - MT, y + .75 - MT, z + .95, z + 2.15) for z in tang for y in ys]
    q.tuong(B, (w, MT), (w, sau), 0, cao, lo, c, .12)
    q.tuong(B, (-w, sau), (-w, MT), 0, cao, [(dai - b, dai - a, z0, z1) for a, b, z0, z1 in lo], c, .12)
    los = [(w - .5, w + .5, z + .95, z + 2.15) for z in tang] + [(.7, 1.6, .16, 2.3)]
    q.tuong(B, (w, sau), (-w, sau), 0, cao, los, c, .12)
    for s in (-1, 1):
        for a, b, z0, z1 in lo:
            with q.tai(s * (w - .06), (a + b) / 2 + MT, 0, 90 * s):
                cua_so(q, -(b - a) / 2, (b - a) / 2, z0, z1, 0)
        q.hop("da", s * (w + .015), (MT + sau) / 2, 0, .07, dai, .42, "#b9ab98", .012)
        q.ong("nhua", [(s * (w + .06), sau - .5, cao - .2), (s * (w + .06), sau - .5, .1)], .045, "#c9c4b8", 8)
    with q.tai(0, sau - .06, 0, 180):
        for z in tang:
            cua_so(q, -.5, .5, z + .95, z + 2.15, 0)
        q.hop("go", -w + 1.15, .02, .16, .9, .05, 2.14, GO_TOI)
    q.ho("be-tong", 0, (MT + sau) / 2, 0, 2 * w - .02, dai - .02, T1, "#a59a8a", "-z")


def cua_so(q, x0, x1, z0, z1, y, cot=1, c="cua", bau=True):
    """Cửa sổ kính khung gỗ, nền tối phía sau, bệ và ô văng."""
    khung_kinh(q, x0, x1, z0, z1, y, [x0 + (x1 - x0) * i / (cot + 1) for i in range(1, cot + 1)], [z0 + (z1 - z0) * .68], c, .05, .028, .05)
    q.anh("nhua", (x0 + x1) / 2, y + .10, (z0 + z1) / 2, x1 - x0, z1 - z0, c="#4b443a")
    if bau:
        q.hop(B, (x0 + x1) / 2, y - .10, z0 - .07, x1 - x0 + .16, .18, .07, KEM, .012), q.hop(B, (x0 + x1) / 2, y - .12, z1 + .03, x1 - x0 + .22, .24, .06, KEM, .012)


def via_he(q, w, y1=-5.85):
    q.ho("gach-via", 0, (MT + y1) / 2 - .04, 0, 2 * w, MT - y1 - .08, .12, "#d8d2c6", "-z")
    q.hop("da", 0, MT - .10, 0, 2 * w - .3, .36, T1, "#a59a8a", .015)


def tru(q, xs, h=3.66, w=.36, c=KEM):
    for x in xs:
        q.hop(B, x, MT + .06, 0, w, .36, h, c, .012), q.hop("da", x, MT + .05, 0, w + .06, .42, .5, "#8f8375", .015)


def mat_kinh(q, x0, x1, a, b, vl="kim-loai", c=SAT, z1=2.62, chan=.12):
    """Mặt tiền kính khung mảnh từ x0 tới x1, cửa kính ở giữa a..b (một cánh mở)."""
    y = MT + .10
    for p0, p1 in ((x0, a), (b, x1)):
        if p1 - p0 > .2:
            n = max(1, round((p1 - p0) / .85))
            khung_kinh(q, p0, p1, T1 + chan, z1, y, [p0 + (p1 - p0) * i / n for i in range(1, n)], [2.12], c, .055, .04, .06, vl)
            q.hop("da", (p0 + p1) / 2, y, T1, p1 - p0, .14, chan, "#6f675c", .01)
    khung_kinh(q, a, b, 2.16, z1, y, [], [], c, .055, .04, .06, vl)
    for x in (a, b):
        q.hop(vl, x, y, T1, .06, .09, z1 - T1, c, .006)
    w = (b - a - .06) / 2
    for s, goc in ((1, 0), (-1, 180 - 80)):
        with q.tai((a + .03) if s > 0 else (b - .03), y, T1 + .01, goc):
            khung_kinh(q, 0, w, 0, 1.97, 0, [], [], c, .06, .03, .04, vl)
            for t in (-1, 1):
                q.ong("thep", [(w - .06, t * .02, .75), (w - .06, t * .06, .78), (w - .06, t * .06, 1.35), (w - .06, t * .02, 1.38)], .011, n=7)


def dien_nuoc(q, w, sau, z, tran=True):
    """Bồn nước, cục nóng máy lạnh, ống trên mái phẳng."""
    with q.tai(w - 1.25, sau - 2.2, z):
        for x in (-.5, .5):
            for y in (-.33, .33):
                q.hop("kim-loai", x, y, 0, .05, .05, .42, "#7c7a74", .004)
        for y in (-.33, .33):
            q.hop("kim-loai", 0, y, .40, 1.2, .05, .05, "#7c7a74", .004)
        q.dat("thep", *tien([(0, -.75), (.30, -.73), (.42, -.66), (.44, -.56), (.44, -.30), (.452, -.28), (.44, -.26), (.44, .26), (.452, .28), (.44, .30), (.44, .56), (.42, .66), (.30, .73), (0, .75)], 26, "x", (0, 0, .88)))
    for x in (-w + .8, -w + 1.8) if tran else ():
        cuc_nong(q, x, sau - 1.4, z)


def cuc_nong(q, x, y, z, rz=0):
    with q.tai(x, y, z, rz):
        q.hop("son-bong", 0, 0, .06, .80, .28, .56, "#e4e2da", .02)
        a = np.arange(16) * np.pi / 8
        for r in (.20, .14, .08):
            q.ong("nhua", np.c_[-.12 + r * np.cos(a), np.full(16, -.152), .34 + r * np.sin(a)], .005, "#55544f", 4, kin=True, len_=(0, 1, 0))
        for i in (-.28, .28):
            q.hop("kim-loai", i, 0, 0, .035, .30, .06, "#8a8880", .003)


def lan_can_kinh(q, x0, x1, y, z, h=1.0):
    q.anh("kinh", (x0 + x1) / 2, y, z + h / 2, x1 - x0, h - .06)
    q.ong("thep", [(x0, y, z + h), (x1, y, z + h)], .022, n=8), q.hop("kim-loai", (x0 + x1) / 2, y, z, x1 - x0, .05, .06, SAT, .006)
    for i in range(6):
        q.hop("kim-loai", x0 + (x1 - x0) * i / 5, y, z, .035, .035, h, SAT, .005)


def lan_can_go(q, x0, x1, y, z, h=.92, c="cua"):
    """Lan can gỗ con tiện."""
    q.hop("go", (x0 + x1) / 2, y, z + h, x1 - x0 + .08, .09, .06, c, .014), q.hop("go", (x0 + x1) / 2, y, z + .08, x1 - x0, .06, .05, c, .008)
    n = int((x1 - x0) / .19)
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        if i % 6 == 0:
            q.hop("go", x, y, z, .08, .08, h + .02, c, .01)
        else:
            q.tien("go", [(.018, .12), (.026, .18), (.014, .26), (.030, .46), (.014, .66), (.024, .76), (.018, .92)], c, 7, (x, y, z))


def phong_toi(q, w, z, h=2.7, y=MT, c="#b79f78", den=True):
    """Khoảng phòng tối sau cửa tầng trên, có rèm và một ngọn đèn."""
    q.ho(B, 0, y + 1.0, z, 2 * w - .3, 1.6, h, c, "-y", trong=True), q.san("go", -w + .1, y + .2, w - .1, y + 1.74, z + .01, GO)
    if den:
        q.tien("den", [(0, 0), (.07, .02), (.10, .09), (.07, .17), (0, .19)], "#ffcf8a", 14, (0, y + 1.0, z + 2.0)), q.den.append(((0, y + .9, z + 1.9), 18, .08))


def rem(q, x0, x1, y, z0, z1, c="#efe3cb"):
    g = np.linspace(0, 1, 13)
    X, Y = x0 + (x1 - x0) * g, y + .030 * np.sin(g * 24)
    P = np.vstack([np.c_[X, Y, np.full(13, z0)], np.c_[X, Y, np.full(13, z1)]])
    T = np.array([t for i in range(12) for t in ([i, i + 1, i + 14], [i, i + 14, i + 13])])[:, ::1 if x1 > x0 else -1]
    n = chuan(np.c_[-.6 * np.cos(g * 24), np.full(13, -1), np.zeros(13)])
    q.dat("vai", P, T, np.vstack([n, n]), c)


def gian_day(q, x0, x1, y, z, n=5, hoa="#ff9ad0"):
    """Dây leo rủ từ mép tường."""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n
        r = (x1 - x0) / n * .62
        q.tan(x, y, z, r, .22, .26, 20, .34, 0), q.tan(x, y - .08, z - .35 - .2 * (i % 2), r * .7, .12, .34, 12, .28, 3)
        q.tan(x, y - .10, z + .04, r, .22, .28, 12, .22, 1, hoa)


# ----- nhà ống ba tầng -----
def nha_ong():
    """Nhà ống mới xây: kính khung thép, ban công lan can kính, lam đứng che nắng, sân thượng cây xanh."""
    q, w = Quan(), 2.5
    vo_nha(q, w, 4.5, T4 + .75, (T2, T3))
    via_he(q, 2.7), tru(q, (-2.34, 2.34), c="#e9e4da")
    q.hop(B, 0, MT + .08, 2.62, 4.36, .30, 1.06, "#d9d4ca", .01)
    mat_kinh(q, -2.16, 2.16, -.62, .82)
    q.ho("be-tong", 0, .1, 3.62, 4.98, 8.78, .40, "#d9cfbd", "-z")
    q.hop("be-tong", 0, -4.85, 3.84, 5.1, 1.0, .16, "#cfcac0", .012), q.san("go", -2.5, -5.30, 2.5, MT, T2 - .017, "#c69a70")
    bien_hieu(q)
    # tầng hai: cửa lùa lớn, lan can kính, bồn cây
    q.tuong(B, (-w, MT), (w, MT), 3.6, T3 - .02, [(.62, 4.38, T2, 6.45)], "tuong", .20)
    phong_toi(q, w, T2)
    khung_kinh(q, -1.88, 1.88, T2, 6.45, MT + .10, [-.94, 0, .94], [], SAT, .06, .05, .07, "kim-loai")
    rem(q, -1.84, -.9, MT + .32, T2 + .05, 6.4), rem(q, 1.84, 1.1, MT + .32, T2 + .05, 6.4)
    lan_can_kinh(q, -2.46, 2.46, -5.28, T2)
    for s in (-1, 1):
        with q.tai(s * 2.46, -4.80, 0, 90 * s):
            lan_can_kinh(q, -.48, .48, 0, T2)
    for x, o in ((-2.05, 0), (2.05, 2)):
        q.hop("be-tong", x, -4.75, T2, .42, .55, .42, "#e4ded2", .02), q.tan(x, -4.78, T2 + .78, .32, .34, .46, 38, .36, o)
    # tầng ba: khối hộp nhô ra, lam gỗ đứng
    q.hop(B, 0, MT - .30, T3 - .06, 5.12, .74, .16, "chinh", .012), q.hop(B, 0, MT - .30, T4 - .12, 5.12, .74, .16, "chinh", .012)
    for s in (-1, 1):
        q.hop(B, s * 2.50, MT - .30, T3 + .08, .12, .74, T4 - T3 - .18, "chinh", .012)
    q.tuong(B, (-w, MT), (w, MT), T3, T4 + .02, [(.30, 4.70, T3 + .12, T4 - .2)], "tuong", .20)
    phong_toi(q, w, T3 + .1, 2.6, den=False)
    khung_kinh(q, -2.2, 2.2, T3 + .12, T4 - .2, MT + .10, [-1.1, 0, 1.1], [T3 + 1.0], SAT, .06, .045, .07, "kim-loai")
    q.hop("den", 0, MT + .55, T4 - .45, 3.2, .05, .04, "#ffdba8", .004), q.den.append(((0, MT + .5, T4 - .6), 22, .2))
    for i in range(23):
        x = -2.34 + i * .2127
        if not 9 < i < 14:
            q.hop("go", x, MT - .52, T3 + .10, .045, .16, T4 - T3 - .22, GO_SANG, .006)
    # sân thượng
    q.hop(B, 0, MT + .02, T4, 5.06, .24, .75, "tuong", .012), q.hop("be-tong", 0, MT + .02, T4 + .75, 5.16, .32, .07, "#d9cdb8", .012)
    for s in (-1, 1):
        q.hop("be-tong", s * 2.44, .1, T4 + .73, .24, 8.8, .06, "#d9cdb8", .015), q.tuong(B, *(((-2.38, MT + .1), (-2.38, 4.4)) if s < 0 else ((2.38, 4.4), (2.38, MT + .1))), T4, T4 + .75, (), "#d8c7a6")
    q.hop("be-tong", 0, 4.44, T4 + .73, 5.0, .24, .06, "#d9cdb8", .015), q.san("gach-san", -2.42, MT, 2.42, 4.42, T4 + .02, "#d9b9a4")
    gian_day(q, -2.4, 1.2, MT - .06, T4 + .95, 6, "#fff0c0")
    dien_nuoc(q, w, 4.5, T4 + .02)
    for i in range(6):  # pin mặt trời
        with q.tai(-1.45 + (i % 2) * 1.05, -2.2 + (i // 2) * 1.35, T4 + .30, 0, -14):
            q.hop("kim-loai", 0, 0, 0, 1.0, 1.1, .035, "#c9ccce", .004), q.hop("son-bong", 0, 0, .034, .95, 1.05, .006, "#14233f", .002)
            for k in range(1, 4):
                q.hop("thep", 0, -.52 + k * .26, .040, .95, .008, .002, r=.0009)
    q.nho = lambda c, n: (abs(c.x) > 2.485 and c.y > -4.2 and abs(n.x) > .9) or c.y > 4.35 or (c.z > T4 and c.y > -4.1) or (3.45 < c.z < T4 and c.y > -3.0)
    phong_gia(q)
    return q


# ----- mái ngói -----
def mai_ngoi(q, w, y0, z0, y1, z1, day=.10, c="#ffffff", buoc=.215):
    """Một dốc mái từ diềm (y0, z0) lên nóc (y1, z1), rộng 2w: hàng ngói ống, diềm, gờ hai đầu."""
    d = np.array([0, y1 - y0, z1 - z0])
    L = np.linalg.norm(d)
    d /= L
    n = np.array([0, -d[2], d[1]]) * (1 if d[1] > 0 else -1)
    a, b = np.array([0, y0, z0]), np.array([0, y1, z1])
    P = np.array([a - [w, 0, 0], a + [w, 0, 0], b + [w, 0, 0], b - [w, 0, 0]])
    T = np.array([[0, 1, 2], [0, 2, 3]])
    if np.cross(P[1] - P[0], P[2] - P[0]) @ n < 0:
        T = T[:, ::-1]
    uv = np.array([(-w, 0), (w, 0), (w, L), (-w, L)]) / 1.7
    q.dat("ngoi", P, T, np.tile(n, (4, 1)), c, uv), q.dat("go", P - n * day, T[:, ::-1], np.tile(-n, (4, 1)), GO_TOI)
    k = int(2 * w / buoc)
    for i in range(k + 1):
        x = -w + .04 + i * (2 * w - .08) / k
        t = np.linspace(0, 1, 5)[:, None]
        q.ong("ngoi", a + [x, 0, 0] + (b - a) * t + n * .012, .052, c, 6, len_=(1, 0, 0))
        q.tien("ngoi", [(.058, -.012), (.058, .012), (0, .016)], c, 10, (x, y0 - .008 * np.sign(d[1]), z0 + .012), truc="y") if d[1] > 0 else None
    q.hop("go", 0, y0 + .03 * np.sign(d[1]), z0 - day - .06, 2 * w, .04, .13, GO, .008)
    for s in (-1, 1):
        q.ong("vua-min", [a + [s * w, 0, 0] + n * .03, b + [s * w, 0, 0] + n * .03], .075, KEM, 8, len_=(1, 0, 0)), q.ong("go", [a + [s * (w - .02), 0, 0] - n * day * .6, b + [s * (w - .02), 0, 0] - n * day * .6], .07, GO, 6, len_=(1, 0, 0))


def den_long(q, x, y, z, c="nhan", r=.15, w=6):
    """Đèn lồng vải có khung tre."""
    q.ong("nhua", [(x, y, z + .42), (x, y, z + .24)], .004, "#181512", 5)
    H = [(.055, -.16), (r * .82, -.10), (r, 0), (r * .82, .10), (.055, .16)]
    q.tien("vai", H, c, 16, (x, y, z)), q.tien("go", [(.056, .15), (.060, .19), (0, .20)], GO_TOI, 12, (x, y, z)), q.tien("go", [(0, -.20), (.060, -.19), (.056, -.15)], GO_TOI, 12, (x, y, z))
    for i in range(8):
        a = i * np.pi / 4
        q.ong("go", [(x + np.cos(a) * (R + .003), y + np.sin(a) * (R + .003), z + h) for R, h in H], .004, GO_TOI, 4)
    q.ong("vai", [(x, y, z - .19), (x, y, z - .34)], [.010, .022], "chinh", 6), q.den.append(((x, y - r - .06, z), w, .08))


def nha_ngoi():
    """Nhà phố cổ ba tầng mái ngói: cửa ván gỗ, hiên ngói, ban công gỗ, cửa chớp, đèn lồng."""
    q, w, mai = Quan(), 2.5, 9.55
    vo_nha(q, w, 4.5, mai, (T2, T3))
    via_he(q, 2.7), tru(q, (-2.34, 2.34), 2.95, c="tuong")
    y = MT + .10
    q.hop("go", 0, MT + .08, 2.70, 4.40, .26, .22, GO_TOI, .012), q.tuong(B, (-w, MT), (w, MT), 2.90, T2 + .1, [], "tuong")
    # cửa ván gấp về hai bên, ngưỡng gỗ, ô kính trên
    q.hop("go", 0, y, T1, 4.32, .18, .09, GO_TOI, .012)
    for s in (-1, 1):
        for i in range(4):
            with q.tai(s * (2.12 - i * .115), y - .02, T1 + .09, s * (78 - 6 * i)):
                van_cua(q, -.27, .27, 2.02)
        khung_kinh(q, *sorted((s * 1.66, s * .72)), T1 + .55, 2.20, y, [s * 1.19], [1.75], GO, .06, .03, .06)
        q.hop("go", s * 1.19, y, T1 + .09, .94, .06, .46, GO, .008), q.hop("go", s * 1.19, y - .03, T1 + .17, .74, .03, .30, GO_SANG, .012)
        q.hop("go", s * .70, y, T1, .07, .12, 2.10, GO_TOI, .008)
    for i in range(6):
        khung_kinh(q, -2.16 + i * .72, -1.44 + i * .72, 2.20, 2.72, y, [-2.16 + (i + .5) * .72], [2.46], GO_TOI, .05, .025, .06)
    # hiên ngói đỡ bằng cột gỗ
    mai_ngoi(q, 2.72, -5.72, 2.62, MT - .02, 3.42)
    for x in (-2.45, 2.45):
        q.hop("da", x, -5.45, .12, .26, .26, .14, "#8f8375", .02), q.tien("go", [(.075, .24), (.082, 1.0), (.070, 2.54)], GO, 14, (x, -5.45, 0))
        q.hop("go", x, -4.92, 2.56, .09, 1.2, .14, GO, .012)
    q.hop("go", 0, -5.45, 2.50, 5.1, .11, .15, GO, .012)
    for x in (-1.75, 1.75):
        den_long(q, x, -5.45, 2.06)
    # biển gỗ
    bien_go(q, 3.0, T2 + .68, MT - .92)
    # tầng hai, tầng ba: cửa chớp, ban công gỗ
    for k, (z, dy) in enumerate(((T2 + .28, .86), (T3 + .20, 0))):
        q.tuong(B, (-w, MT), (w, MT), z - .20, (T3 + .02) if k == 0 else mai + .02, [(1.62, 3.38, z, z + 2.15), (.38, 1.02, z + .85, z + 2.15), (3.98, 4.62, z + .85, z + 2.15)], "tuong", .20)
        phong_toi(q, w, z, 2.5, den=k == 0)
        for s in (-1, 1):
            with q.tai(-.43 * s, y + .06, z + .01):
                khung_kinh(q, -.42, .42, 0, 2.10, 0, [0], [.60, 1.10, 1.60], "cua", .07, .028, .045)
            chop(q, s * 1.13, MT - .035, z + .01, .46, 2.12, s)
            cua_so(q, *sorted((s * 2.12, s * 1.48)), z + .85, z + 2.15, y)
        q.hop(B, 0, MT - .06, z + 2.18, 2.3, .16, .09, KEM, .02)
        if k == 0:
            q.hop("go", 0, MT - .42, z - .16, 4.9, .90, .10, GO_TOI, .012)
            for x in (-2.2, -1.1, 0, 1.1, 2.2):
                q.hop("go", x, MT - .40, z - .28, .10, .84, .13, GO, .012)
            lan_can_go(q, -2.40, 2.40, MT - .84, z - .06)
            for s in (-1, 1):
                with q.tai(s * 2.40, MT - .42, 0, 90 * s):
                    lan_can_go(q, -.40, .40, 0, z - .06)
            for x in (-2.0, 2.0):
                q.hop("be-tong", x, MT - .98, z + .62, .74, .20, .19, "#b5623f", .02), q.tan(x, MT - 1.0, z + .90, .42, .17, .16, 24, .28, 0), q.tan(x, MT - 1.05, z + .92, .38, .14, .12, 10, .19, 1, "#ffd9a0" if x < 0 else "#ff9ad0")
        else:
            lan_can_go(q, -.98, .98, MT - .10, z - .02, .80)
    q.hop(B, 0, MT - .04, T3 - .12, 5.08, .12, .14, KEM, .02)
    # mái lớn hai dốc, hồi tường
    noc, giua = 11.35, .10
    for s in (-1, 1):
        P = np.array([(s * w, MT, mai - .02), (s * w, 4.5, mai - .02), (s * w, giua, noc - .10)])
        T = np.array([[0, 1, 2]]) if s > 0 else np.array([[0, 2, 1]])
        q.dat(B, P, T, np.tile([s, 0., 0], (3, 1)), "tuong"), q.tien(B, [(.26, 0), (.26, .05), (.20, .06), (.20, .02), (0, .02)], KEM, 20, (s * w, giua, 10.35), truc="x") if s > 0 else None
    mai_ngoi(q, 2.95, MT - .62, mai - .18, giua, noc), mai_ngoi(q, 2.95, 5.12, mai - .18, giua, noc)
    q.ong(B, [(-2.98, giua, noc + .06), (2.98, giua, noc + .06)], .13, KEM, 10)
    for s in (-1, 1):  # đầu nóc cong
        q.ong(B, [(s * 2.7, giua, noc + .08), (s * 2.98, giua, noc + .16), (s * 3.12, giua, noc + .36)], [.12, .10, .045], KEM, 10)
    # chậu cây trước cửa
    for x, o in ((-2.12, 3), (2.12, 0)):
        q.chau(x, -4.86, .12, .22, .42, "#7d8f84"), q.tan(x, -4.88, .95, .28, .28, .42, 34, .36, o)
    q.nho = lambda c, n: (abs(c.x) > 2.485 and c.y > -4.2 and abs(n.x) > .9) or c.y > 1 or (c.z > 9.5 and c.y > -2) or (3.45 < c.z < 9.5 and c.y > -3.0)
    phong_gia(q)
    return q


def van_cua(q, x0, x1, h):
    """Một tấm ván cửa có pa-nô, nhìn được hai mặt."""
    m = (x0 + x1) / 2
    q.hop("go", m, 0, 0, x1 - x0, .035, h, "cua", .006)
    for t in (-1, 1):
        for z, k in ((.10, .55), (.75, .16), (1.00, h - 1.12)):
            q.hop("go", m, t * .021, z, x1 - x0 - .12, .012, k, "cua", .010)


def bien_go(q, w, z, y):
    """Biển ngang khung gỗ dày, hai đèn cổ ngỗng rọi xuống."""
    h = w / 4
    q.hop("go", 0, y + .035, z - h / 2 - .05, w + .12, .08, h + .10, GO_TOI, .016), q.anh("bien-ngang", 0, y - .010, z, w, h)
    for x in (-w * .3, w * .3):
        q.ong("kim-loai", [(x, y + .05, z + h / 2 + .06), (x, y - .10, z + h / 2 + .26), (x, y - .32, z + h / 2 + .22), (x, y - .36, z + h / 2 + .12)], .011, SAT, 7)
        q.tien("kim-loai", [(.085, 0), (.06, .05), (.02, .08), (0, .085)], SAT, 14, (x, y - .36, z + h / 2 + .05)), q.tien("den", [(0, .005), (.055, .012)], "#ffd9a0", 12, (x, y - .36, z + h / 2 + .05)), q.den.append(((x, y - .36, z + h / 2), 6, .03))


# ----- nhà trệt -----
def nha_tret():
    """Nhà trệt một gian: tường gạch quét vôi, cửa gỗ kính xếp, biển trên trán tường, mái tôn, giàn hoa giấy."""
    q, w, sau, cao = Quan(), 2.5, 2.55, 3.72
    vo_nha(q, w, sau, cao, ())
    for s in (-1, 1):  # cửa sổ hông
        with q.tai(s * 2.56, 1.1, 0, 90 * s):
            cua_so(q, -.45, .45, 1.15, 2.25, 0)
    via_he(q, 2.6), tru(q, (-2.32, 2.32), 2.80, .40, "tuong")
    y = MT + .10
    q.hop("go", 0, MT + .06, 2.66, 4.36, .30, .18, GO_TOI, .012)
    # trán tường giật cấp, biển lớn
    q.hop(B, 0, MT + .06, 2.82, 5.08, .34, 1.40, "tuong", .014), q.hop(B, 0, MT + .06, 4.22, 3.70, .34, .30, "tuong", .014)
    q.hop(B, 0, MT + .02, 4.50, 3.86, .46, .08, KEM, .02)
    for s in (-1, 1):
        q.hop(B, s * 2.22, MT + .02, 4.20, .74, .46, .08, KEM, .02), q.tien(B, [(.10, 0), (.13, .04), (.06, .09), (.12, .18), (.10, .28), (.03, .33), (0, .34)], KEM, 16, (s * 2.30, MT + .04, 4.28))
    bien_go(q, 3.7, 3.62, MT - .16)
    # cửa xếp gỗ kính, mở rộng ở giữa
    for s in (-1, 1):
        for i in range(2):
            x = s * (1.86 - i * .56)
            khung_kinh(q, x - .27, x + .27, T1 + .02, 2.64, y, [x], [.95, 1.50, 2.05], "cua", .065, .026, .055), q.hop("go", x, y, T1 + .08, .42, .040, .60, "cua", .012)
        with q.tai(s * .98, y - .02, T1 + .02, 106 if s > 0 else 74):
            khung_kinh(q, -.27, .27, 0, 2.46, 0, [0], [.93, 1.48, 2.03], "cua", .065, .026, .05), q.hop("go", 0, 0, .06, .42, .040, .60, "cua", .012)
    mai_hien(q)
    # mái tôn dốc về sau, máng xối
    d = np.array([[-2.62, MT + .22, 4.35], [2.62, MT + .22, 4.35], [2.62, sau + .35, 3.78], [-2.62, sau + .35, 3.78]])
    n = chuan(np.cross(d[1] - d[0], d[3] - d[0])[None])[0]
    L = np.linalg.norm(d[3] - d[0])
    q.dat("ton", d, [[0, 1, 2], [0, 2, 3]], np.tile(n, (4, 1)), "#b9c0bf", np.array([(-2.62, 0), (2.62, 0), (2.62, L), (-2.62, L)]) / 2.4), q.dat("ton", d - n * .02, [[0, 2, 1], [0, 3, 2]], np.tile(-n, (4, 1)), "#8d9290", np.array([(-2.62, 0), (2.62, 0), (2.62, L), (-2.62, L)]) / 2.4)
    for s in (-1, 1):
        P = np.array([(s * 2.5, MT + .2, 3.70), (s * 2.5, sau, 3.70), (s * 2.5, sau, 3.80), (s * 2.5, MT + .2, 4.33)])
        q.dat(B, P, [[0, 1, 2], [0, 2, 3]] if s > 0 else [[0, 2, 1], [0, 3, 2]], np.tile([s, 0., 0], (4, 1)), "tuong")
    q.ong("ton", [(-2.6, sau + .37, 3.74), (2.6, sau + .37, 3.74)], .06, "#a9b0af", 8)
    # hoa giấy phủ góc phải, cây, đèn
    q.ong("vo-cay", [(2.45, -4.55, .12), (2.40, -4.60, 1.2), (2.50, -4.55, 2.4), (2.30, -4.60, 3.6), (1.8, -4.50, 4.5)], [.05, .045, .038, .03, .018], n=7)
    for x, z, r, m in ((2.35, 3.1, .42, 26), (2.25, 3.9, .55, 34), (1.75, 4.55, .55, 32), (2.60, 4.55, .45, 26), (1.05, 4.68, .38, 18)):
        q.tan(x, -4.48, z, r, r * .55, r * .62, m, .38, 0), q.tan(x, -4.58, z + .05, r * 1.04, r * .6, r * .66, int(m * .85), .26, 1, "#ff9ad0")
    q.chau(-2.12, -4.86, .12, .22, .40), q.tan(-2.12, -4.88, .92, .28, .28, .40, 34, .36, 2)
    for s in (-1, 1):
        q.tien("kim-loai", [(.075, .09), (.06, .115), (.02, .14), (0, .14)], SAT, 12, (s * 2.32, MT - .26, 2.0)), q.tien("den", [(0, -.055), (.032, -.045), (.045, 0), (.045, .05), (.03, .09)], "#ffcf8a", 12, (s * 2.32, MT - .26, 2.0)), q.ong("kim-loai", [(s * 2.32, MT - .12, 2.18), (s * 2.32, MT - .26, 2.20), (s * 2.32, MT - .26, 2.13)], .009, SAT, 6)
        q.den.append(((s * 2.32, MT - .46, 1.94), 3.5, .05))
    cuc_nong(q, -2.70, .2, 2.45, -90)
    q.nho = lambda c, n: (abs(c.x) > 2.485 and c.y > -4.0 and abs(n.x) > .9) or c.y > 2.4 or (c.z > 3.6 and c.y > -3.9)
    phong_gia(q)
    return q


# ----- nhà lớn hai gian -----
def duong_bo(x, y0, y1, r, n=8):
    """Đường chạy từ hông trái qua mặt trước (y0) sang hông phải, hai góc bo tròn."""
    a = np.radians(np.linspace(180, 270, n))
    b = np.radians(np.linspace(270, 360, n))
    return np.array([(-x, y1), *[(-x + r + r * np.cos(t), y0 + r + r * np.sin(t)) for t in a], *[(x - r + r * np.cos(t), y0 + r + r * np.sin(t)) for t in b], (x, y1)])


def dai(q, vl, D, z0, z1, c="#ffffff", lui=0.0):
    """Dải tường đứng chạy theo đường D (nhìn từ ngoài), lùi vào `lui`."""
    t = chuan(np.gradient(D, axis=0))
    N2 = np.c_[t[:, 1], -t[:, 0]]
    D = D - N2 * lui
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(D, axis=0), axis=1))]
    m = len(D)
    P = np.vstack([np.c_[D, np.full(m, z0)], np.c_[D, np.full(m, z1)]])
    N = np.c_[np.vstack([N2, N2]), np.zeros(2 * m)]
    T = np.array([k for i in range(m - 1) for k in ([i, i + 1, i + m + 1], [i, i + m + 1, i + m])])
    uv = np.r_[np.c_[s, np.full(m, z0)], np.c_[s, np.full(m, z1)]]
    q.dat(vl, P, T, N, c, uv / {"vua-min": 3., "be-tong": 3., "da": 1.6}.get(vl, 1.))
    return D, N2


def go_ngang(q, D, z, day, cao, c, vl=B):
    """Gờ chạy quanh nhà theo đường D, nhô ra `day`."""
    E, N2 = dai(q, vl, D, z, z + cao, c, -day)
    m = len(D)
    for zz, up in ((z + cao, 1), (z, -1)):
        P = np.vstack([np.c_[D - N2 * .3, np.full(m, zz)], np.c_[E, np.full(m, zz)]])
        T = np.array([k for i in range(m - 1) for k in ([i, i + m, i + m + 1], [i, i + m + 1, i + 1])])[:, ::up]
        q.dat(vl, P, T, np.tile([0., 0, up], (2 * m, 1)), c)


def nha_lon():
    """Nhà lớn góc bo tròn, hai gian hàng kính, dải cửa sổ chạy vòng, biển lớn giữa tầng hai, hai mái hiên."""
    q, w, sau, cao = Quan(), 5.45, 4.6, 7.05
    D = duong_bo(w, MT, sau, 1.25, 9)
    q.tuong(B, (w, sau), (-w, sau), 0, cao, [(1.2, 2.2, .16, 2.4), *[(x, x + 1.4, 5.0, 6.2) for x in (1.0, 3.4, 6.1, 8.5)]], "tuong", .12)
    with q.tai(0, sau - .06, 0, 180):
        q.hop("go", -w + 1.7, .02, .16, 1.0, .05, 2.24, GO_TOI)
        for x in (1.0, 3.4, 6.1, 8.5):
            cua_so(q, x - w, x + 1.4 - w, 5.0, 6.2, 0)
    # tầng trệt: hông kín, mặt trước hai gian kính
    for s in (-1, 1):
        q.tuong(B, *(((-w, sau), (-w, MT + .6)) if s < 0 else ((w, MT + .6), (w, sau))), 0, 3.7, (), "tuong"), q.hop("da", s * (w + .015), .45, 0, .07, 8.3, .42, "#b9ab98", .012)
        q.ho(B, s * (w - .12), MT + .36, 0, .30, .62, 3.6, "tuong", "-z")
        q.hop(B, s * 5.20, MT + .06, 0, .50, .40, 3.66, "tuong", .02), q.hop("da", s * 5.20, MT + .05, 0, .56, .46, .5, "#8f8375", .02)
        with q.tai(s * 2.62):
            q.hop(B, 0, MT + .08, 2.62, 4.70, .30, 1.06, KEM, .01), mat_kinh(q, -2.32, 2.32, -.72, .72)
            mai_hien(q)
            for x in (-1.5, 0, 1.5):
                q.tien("den", [(0, 3.60), (.05, 3.605)], "#ffe0b0", 12, (x, MT - .55, 0)), q.den.append(((x, MT - .55, 3.5), 7, .05))
    q.hop(B, 0, MT + .02, 0, .62, .50, 3.66, "chinh", .03), q.hop("da", 0, MT + .01, 0, .68, .56, .5, "#8f8375", .02)
    q.hop("kim-loai", 0, MT - .255, 1.62, .50, .03, .50, SAT, .006), q.anh("bien-vuong", 0, MT - .273, 1.87, .46, .46)
    q.ho("gach-via", 0, -5.12, 0, 10.9, 1.46, .12, "#d8d2c6", "-z"), q.hop("da", 0, MT - .10, 0, 10.4, .36, T1, "#a59a8a", .015), q.ho("be-tong", 0, .1, 0, 10.8, 8.4, T1, "#a59a8a", "-z")
    # tầng hai: gờ, bệ, dải kính chạy vòng, trán
    go_ngang(q, D, 3.62, .30, .24, KEM), dai(q, B, D, 3.86, 4.55, "tuong"), go_ngang(q, D, 4.50, .06, .08, KEM)
    dai(q, "nhua", D, 4.58, 6.05, "#3d3930", .55)
    K, NK = dai(q, "kinh", D, 4.58, 6.05, lui=.10)
    m = np.r_[0, np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1))]
    for u in np.arange(.4, m[-1], .92):
        p = np.array([np.interp(u, m, K[:, i]) for i in (0, 1)])
        if abs(p[0]) < 3.0 and p[1] < 0:
            continue
        g = np.degrees(np.arctan2(*[np.interp(u, m, NK[:, i]) for i in (0, 1)][::-1])) + 90
        with q.tai(*p, 0, g):
            q.hop("kim-loai", 0, 0, 4.58, .06, .09, 1.47, "cua", .008)
    for zz in (4.58, 5.62, 6.0):
        q.ong("kim-loai", np.c_[K, np.full(len(K), zz + .02)], .028, "cua", 5)
    for u in np.arange(1.2, m[-1], 1.9):  # đèn trong dải kính
        p = np.array([np.interp(u, m, K[:, i] - NK[:, i] * .28) for i in (0, 1)])
        q.den.append(((*p, 5.8), 7, .1))
    dai(q, B, D, 6.05, cao, "tuong"), go_ngang(q, D, 6.02, .07, .09, KEM), go_ngang(q, D, cao - .16, .14, .24, KEM)
    # biển lớn
    bw, z = 5.8, 5.30
    q.hop(B, 0, MT - .06, 3.90, 6.3, .26, 2.72, "nen", .03)
    q.hop("kim-loai", 0, MT - .22, z - bw / 8 - .06, bw + .12, .09, bw / 4 + .12, SAT, .014), q.anh("bien-ngang", 0, MT - .27, z, bw, bw / 4)
    for x in (-2.1, -.7, .7, 2.1):
        q.ong("kim-loai", [(x, MT - .15, 6.50), (x, MT - .66, 6.56), (x, MT - .72, 6.46)], .013, SAT, 7), q.tien("kim-loai", [(.09, 0), (.065, .06), (0, .09)], SAT, 14, (x, MT - .72, 6.38)), q.tien("den", [(0, .005), (.06, .014)], "#ffd9a0", 12, (x, MT - .72, 6.38)), q.den.append(((x, MT - .72, 6.32), 11, .04))
    # mái phẳng, lan can, máy lạnh, bồn nước, cây trên trán
    P = np.vstack([[[0, 0, cao - .25]], np.c_[D, np.full(len(D), cao - .25)]])
    q.dat("be-tong", P, [[0, i + 1, (i + 1) % len(D) + 1] for i in range(len(D))], np.tile([0., 0, 1], (len(P), 1)), "#b9b2a6")
    dai(q, B, D[::-1] * .985, cao - .25, cao + .05, "#d8c7a6"), dien_nuoc(q, w, sau, cao - .24)
    for x in (-3.4, -2.2):
        cuc_nong(q, x, .4, cao - .24)
    gian_day(q, 3.35, 5.0, MT + .12, cao + .16, 3)
    gian_day(q, -5.0, -3.35, MT + .12, cao + .16, 3)
    for x in (-5.05, 0, 5.05):
        q.hop("be-tong", x, -4.98, .12, .46, .46, .42, "#8d8577", .02), q.tan(x, -5.0, .92, .30, .30, .40, 34, .36, 0)
    q.nho = lambda c, n: (abs(c.x) > 5.4 and c.y > -2.8 and c.z < 7) or c.y > 4.0 or (c.z > 6.75 and c.y > -4.0)
    phong_gia(q, dx=(-2.62, 2.62))
    return q
