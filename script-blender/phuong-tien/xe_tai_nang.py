"""Xe tải hạng nặng ngoài phố và công trường: xe ben, xe bồn, đầu kéo container, xe ép rác, xe trộn bê tông, xe cẩu. Tên hãng là tên bịa. Mũi xe nhìn về -y."""
import numpy as np
import van_tai as vt
from khoi_mem import *
from khung_xe import *
from nen import Dan, dai, mat_luoi, nhuom, tam_chu, tam_day, them_xoay

R = .50
TAU = 2 * np.pi


def duoi_khung(g, y, z=.60, bien="bien-trang"):
    """Cản sau, cụm đèn, biển số ở cuối khung gầm."""
    g.them("sat", *hop_bo(0, y - .06, z - .08, 2.3, .10, .13, .02))
    cum_den_sau(g, .92, y, z - .07, .42, .12)
    g.them("nhua", *hop_bo(0, y, z - .075, .52, .02, .14, .006)), vt.tam_phang(g, bien, (0, y + .0225, z - .005), .47, .11, "sau")
    for x in (-.93, .93):
        g.them("cao-su", *hop_bo(x, y - .12, .16, .56, .015, .34, .004))


def can_hong(g, y0, y1, z=.52):
    """Lan can chống cuốn hai bên hông."""
    for h in (0, .22):
        g.hai_ben("nhom", *hop_bo(1.10, (y0 + y1) / 2, z + h, .04, y1 - y0, .09, .01))
    for y in np.linspace(y0 + .15, y1 - .15, 3):
        g.hai_ben("sat", *hop_bo(1.06, y, z, .04, .05, .40, .006))


def dau_xe(g, son, y0=-3.70, dai_=1.72, cao=2.62, ten=None, vl="chu-trang", **k):
    h = DauXe(g, y0, dai_, cao, son, R)
    h.mat(**k), h.xong()
    if ten:
        Dan(g).chu(vl, ten, (0, 1.445), .068, "truoc", 1.2)
    return h


def banh_doi(truoc, sau, x=.94):
    return [(.98, truoc, R, 1.45, "thep")] + [(x, y, R, 2.4, "thep") for y in sau]


def ong_bo(g, y, z0, z1, x=.98, vl="chrome"):
    """Ống xả đứng sau cabin."""
    g.them(vl, *ong([(x, y, z0), (x, y, z1 - .1), (x, y + .10, z1)], [.055, .055, .05], 12)), g.them("sat", *tien([(.09, z0 + .2), (.09, z1 - .5)], 14, "z", (x, y, 0)))


# ----- xe ben -----
def xe_ben(vl):
    """Xe ben chở cát: thùng tôn dập gân, tấm che cabin, ben thuỷ lực, đống cát thật; thùng xoay quanh chốt đuôi được."""
    g, son = Gom(), "son-xanh-la"
    h = dau_xe(g, son, ten="ĐẠI LỢI")
    T, S = h.truc, (.95, 2.12)
    khung_gam(g, -2.6, 2.95, .92, (T, *S))
    for y in S:
        chan_bun(g, y, R, .93, .58, a0=20, a1=160)
    binh_dau(g, .92, -1.02, .72, .95, .27, hai=False)
    g.them("sat", *hop_bo(-.92, -1.05, .48, .50, .80, .46, .03)), can_hong(g, -.45, .28)
    duoi_khung(g, 3.02, .66)
    g.them("sat", *tien([(.13, .82), (.13, 1.10), (.10, 1.12), (0, 1.12)], 16, "z", (0, -1.55, 0)))
    than = vt.lap("xe-ben", g, banh_doi(T, S), vl)
    # thùng ben: vật con, gốc đặt ở chốt xoay
    q = Gom()
    y0, y1, w, z0, z1 = -1.72, 3.05, 1.18, 1.02, 2.36
    q.them(son, *hop_bo(0, (y0 + y1) / 2, z0, 2 * w - .04, y1 - y0, .07, .01))
    for s in (-1, 1):
        q.them("sat", *hop_bo(s * .42, (y0 + y1) / 2 + .1, z0 - .10, .10, y1 - y0 - .3, .11, .01))
        tam_day(q, son, [(y0, z0 + .02), (y1 - .06, z0 + .02), (y1 - .06, z1), (y0, z1)], s * (w - .035), s * w)
        for y in np.linspace(y0 + .32, y1 - .40, 8):
            q.them(son, *hop_bo(s * (w + .028), y, z0 + .03, .06, .11, z1 - z0 - .05, .015))
        for z, c in ((z1 - .07, .11), (z0 - .02, .10)):
            q.them(son, *hop_bo(s * (w + .022), (y0 + y1) / 2, z, .10, y1 - y0, c, .02))
    # vách trước và mái che cabin
    q.them(son, *hop_bo(0, y0, z0, 2 * w, .05, 2.84 - z0, .01))
    tam_day(q, son, [(y0 + .02, 2.80), (y0 + .02, 2.86), (-3.05, 2.91), (-3.12, 2.87), (-3.05, 2.86)], -w, w)
    for x in (-.8, -.27, .27, .8):
        q.them(son, *hop_bo(x, y0 - .035, z0 + .05, .09, .05, 1.72, .012))
        q.them(son, *hop_bo(x, -2.38, 2.875, .07, 1.25, .035, .01))
    for s in (-1, 1):
        tam_day(q, son, [(y0, z1 - .02), (y0, 2.84), (y0 + .62, z1 - .02)], s * (w - .035), s * w)
    # bửng sau treo bản lề trên, móc khoá dưới
    q.them(son, *hop_bo(0, y1 - .03, z0 + .02, 2 * w - .02, .05, z1 - z0 + .04, .012))
    for x in (-.78, 0, .78):
        q.them(son, *hop_bo(x, y1 + .02, z0 + .06, .10, .06, z1 - z0 - .10, .014))
    for z in (z0 + .10, (z0 + z1) / 2, z1 - .10):
        q.them(son, *hop_bo(0, y1 + .015, z, 2 * w - .10, .05, .09, .014))
    for s in (-1, 1):
        q.them("sat", *tien([(0, -.12), (.05, -.12), (.05, .12), (0, .12)], 12, "x", (s * (w - .12), y1 + .03, z1 + .06))), q.them("sat", *hop_bo(s * (w - .10), y1 + .04, z0 - .06, .05, .06, .20, .01))
        q.them("den-hau", *hop_bo(s * (w - .02), y1 + .02, z1 - .16, .06, .04, .09, .01))
    # cát vun ngọn, sóng nhỏ
    f = lambda P: giao(P[:, 2] - (z1 - .14 + .52 * np.exp(-((P[:, 0] / .80) ** 2 + ((P[:, 1] - .75) / 1.35) ** 2)) + .02 * np.sin(P[:, 0] * 9 + 2 * np.sin(P[:, 1] * 5)) + .016 * np.sin(P[:, 1] * 13 + P[:, 0] * 4)), hop(P, (0, (y0 + y1) / 2, z1 - .1), (w - .03, (y1 - y0) / 2 - .05, .7), .01), .01)
    q.mem("cat", f, (-w - .05, y0 - .05, z1 - .9), (w + .05, y1 + .05, z1 + .7), .05, 1500)
    d = Dan(q)
    for p, s in (("trai", 1), ("phai", -1)):
        tam_day(q, "son-trang", [(-.42, 1.45), (1.82, 1.45), (1.82, 1.88), (-.42, 1.88)], s * (w + .056), s * (w + .066))
        tam_chu(q, "chu-xanh-la", "VẬT LIỆU XÂY DỰNG", (s * (w + .0675), .70, 1.755), .13, p, 2.05), tam_chu(q, "chu-do", "CÁT · ĐÁ · GẠCH", (s * (w + .0675), .70, 1.56), .095, p, 1.6)
    tam_day(q, "son-vang", [(-.62, 1.60), (.62, 1.60), (.62, 1.86), (-.62, 1.86)], y1 + .048, y1 + .054, "y")
    tam_chu(q, "chu-den", "GIỮ KHOẢNG CÁCH", (0, y1 + .0555, 1.73), .10, "sau", 1.1)
    chot = np.array([0, 2.80, 1.0])
    q.P = [P - chot for P in q.P]
    o = q.ra("thung-ben", vl)
    o.location, o.parent = chot, than[0]
    return [than[0], o, *than[1:]]


# ----- xe bồn -----
def xe_bon(vl):
    """Xe bồn chở xăng dầu: téc bầu dục nhiều ngăn, lối đi và nắp nạp trên nóc, thang sau, tủ van, ống mềm."""
    g, son = Gom(), "son-xanh"
    h = dau_xe(g, son, ten="NAM PHONG")
    T, S = h.truc, (1.05, 2.22)
    y0, y1, a, b, zc = -1.62, 3.10, 1.17, .86, 1.98
    khung_gam(g, -2.6, 3.0, .92, (T, *S))
    P, T_, N = tien([(0, y0 - .14), (.55, y0 - .115), (.88, y0 - .055), (.97, y0 - .015), (1, y0 + .03), (1, y1 - .03), (.97, y1 + .015), (.88, y1 + .055), (.55, y1 + .115), (0, y1 + .14)], 48, "y", gay=80)
    g.them("son-trang", P * [a, 1, b] + [0, 0, zc], T_, chuan(N / [a, 1, b]))
    q = np.arange(48) * TAU / 48
    for y in np.linspace(y0 + .04, y1 - .04, 6):  # đai téc
        g.them("son-trang", *ong(np.c_[(a + .004) * np.cos(q), np.full(48, y), zc + (b + .004) * np.sin(q)], .020, 5, kin=True, len_=(0, 1, 0), det=(.5, 1.4)))
    for s in (-1, 1):  # yên đỡ
        for y in np.linspace(y0 + .4, y1 - .4, 5):
            tam_day(g, "sat", [(s * .30, .90), (s * .56, .90), (s * .98, 1.60), (s * .82, 1.40), (s * .55, 1.22), (s * .30, 1.14)], y - .03, y + .03, "y")
    # lối đi, lan can, nắp nạp
    zt = zc + b
    for x in (-.36, .36):
        g.them("nhom", *hop_bo(x, (y0 + y1) / 2, zt - .05, .05, y1 - y0 - .3, .15, .01))
    for i in range(26):
        g.them("nhom", *hop_bo(0, y0 + .28 + i * (y1 - y0 - .56) / 25, zt + .055, .68, .045, .018, .004))
    for y in np.linspace(y0 + .75, y1 - .75, 4):
        g.them("nhom", *tien([(.24, zt - .02), (.24, zt + .13), (.27, zt + .13), (.27, zt + .16), (.18, zt + .19), (0, zt + .195)], 24, "z", (0, y, 0)))
        g.them("sat", *ong([(-.15, y, zt + .19), (-.13, y, zt + .24), (.13, y, zt + .24), (.15, y, zt + .19)], .012, 6))
        g.them("dong", *tien([(.035, zt + .06), (.035, zt + .17), (0, zt + .18)], 12, "z", (.30, y + .28, 0)))
    x = .50
    for z in (.18, .34):
        g.them("chrome", *ong([(x, y0 + .3, zt + z), (x, y1 - .22, zt + z)], .014, 7))
    for y in np.linspace(y0 + .3, y1 - .22, 7):
        g.them("chrome", *ong([(x, y, zt - .10), (x, y, zt + .34)], .014, 7))
    # thang sau
    for s in (-1, 1):
        g.them("chrome", *ong([(-.45 + s * .20, y1 + .30, .70), (-.45 + s * .20, y1 + .30, zc + .35), (-.45 + s * .20, y1 + .12, zt + .02), (-.45 + s * .20, y1 - .1, zt + .16)], .018, 8))
    for i in range(6):
        g.them("chrome", *ong([(-.65, y1 + .30, .85 + i * .28), (-.25, y1 + .30, .85 + i * .28)], .014, 7))
    # tủ van hông trái, ống mềm trong máng hông phải
    g.them("nhom", *hop_bo(.98, -.55, .52, .42, 1.15, .52, .02))
    for i in range(4):
        y = -.94 + i * .26
        g.them("dong", *tien([(.055, 0), (.055, .06), (.075, .065), (.075, .11), (0, .12)], 16, "x", (1.18, y, .72)))
        g.them("son-do" if i % 2 else "son-vang", *ong([(1.23, y - .05, .90), (1.23, y + .05, .90)], .014, 6)), g.them("sat", *ong([(1.19, y, .90), (1.23, y, .90)], .010, 6))
    for i in range(2):
        g.them("cao-su", *ong(np.c_[np.full(30, -1.02), np.linspace(-1.30, .20, 30), .62 + i * .16 + .004 * np.sin(np.arange(30) * 3)], .062, 10))
    g.them("nhom", *hop_bo(-1.02, -.55, .52, .20, 1.6, .025, .006))
    for y in (-1.25, -.55, .15):
        g.them("nhom", *hop_bo(-1.135, y, .52, .02, .05, .36, .005))
    for y in S:
        chan_bun(g, y, R, .93, .58, a0=20, a1=160)
    duoi_khung(g, 3.40, .66), g.them("sat", *hop_bo(0, 3.2, .74, 1.0, .5, .10, .01))
    for s in (-1, 1):  # bình chữa cháy sau cabin
        g.them("son-do", *tien([(0, 1.02), (.075, 1.02), (.08, 1.05), (.08, 1.42), (.03, 1.50), (.03, 1.55), (0, 1.55)], 16, "z", (s * 1.02, y0 - .22, 0)))
    nhuom(g, dai(zc - .16, zc + .10, y0 + .05, y1 - .05), "son-xanh", ("son-trang",)), nhuom(g, dai(zc - .235, zc - .20, y0 + .05, y1 - .05), "son-cam", ("son-trang",))
    d = Dan(g)
    for p in ("trai", "phai"):
        d.chu("chu-trang", "NAM PHONG PETRO", (.74, zc - .03), .145, p, 3.0, .012)
        d.chu("chu-do", "CẤM LỬA", (-.75, zc + .36), .15, p, 1.2, .012), d.chu("chu-do", "XĂNG DẦU", (2.2, zc + .36), .15, p, 1.3, .012)
    d.chu("chu-do", "CẤM LỬA", (.32, zc + .28), .15, "sau", 1.0, .02), d.chu("chu-xanh", "18 000 LÍT", (.32, zc - .36), .10, "sau", .9, .02)
    return vt.lap("xe-bon", g, banh_doi(T, S), vl)


# ----- đầu kéo container -----
def thung_container(son="son-do", ten="LÀNG VUI LINES", L=6.06, W_=2.44, H=2.59):
    """Thùng container 20 feet: tôn lượn sóng, tám góc gù, cửa sau bốn thanh khoá. Gốc ở tâm đáy."""
    q = Gom()
    a, b, h = W_ / 2, L / 2, H
    n = int((L - .32) / .278)

    def song(u0, u1, k):
        """Biên dạng tôn hình thang: (dọc, sâu)."""
        p = (u1 - u0) / k
        U, D = [], []
        for i in range(k):
            for t, s in ((0, 0), (.25, 0), (.36, 1), (.64, 1), (.75, 0)):
                U.append(u0 + (i + t) * p), D.append(s * .036)
        return np.array(U + [u1]), np.array(D + [0])

    def tam(P0, dv, dd, U, D, Z):
        """Từng khía phẳng riêng để cạnh tôn sắc."""
        for i in range(len(U) - 1):
            K = np.array([[P0 + dv * U[j] + dd * D[j] + np.array([0, 0, z]) for z in Z] for j in (i, i + 1)])
            mat_luoi(q, son, K, lat=bool(np.cross(dv, [0, 0, 1]) @ dd > 0))
    U, D = song(-b + .16, b - .16, n)
    for s in (-1, 1):
        tam(np.array([s * (a - .012), 0, 0]), np.array([0, 1., 0]), np.array([-s * 1., 0, 0]), U, D, (.15, h - .08))
    U, D = song(-a + .14, a - .14, 8)
    tam(np.array([0, -b + .012, 0]), np.array([1., 0, 0]), np.array([0, 1., 0]), U, D, (.15, h - .09))
    q.them(son, *hop_bo(0, 0, h - .06, W_ - .06, L - .1, .035, .006)), q.them("sat", *hop_bo(0, 0, .10, W_ - .06, L - .1, .04, .006))
    for s in (-1, 1):
        q.them(son, *hop_bo(s * (a - .035), 0, 0, .07, L - .2, .16, .012)), q.them(son, *hop_bo(s * (a - .03), 0, h - .09, .06, L - .2, .085, .012))
        for t in (-1, 1):
            q.them(son, *hop_bo(s * (a - .07), t * (b - .08), .05, .14, .16, h - .1, .015))
            for z in (0, h - .118):
                q.them("sat", *hop_bo(s * (a - .085), t * (b - .085), z, .178, .178, .122, .02))
                q.them("trong", *hop_bo(s * (a + .0035), t * (b - .085), z + .035, .006, .075, .052, .003))
        q.them(son, *hop_bo(0, s * (b - .05), 0, W_ - .2, .10, .16, .012)), q.them(son, *hop_bo(0, s * (b - .05), h - .11, W_ - .2, .10, .11, .012))
    # cửa sau
    for s in (-1, 1):
        q.them(son, *hop_bo(s * .565, b - .035, .16, 1.10, .04, h - .28, .012))
        for z in (.42, .92, 1.42, 1.92):
            q.them(son, *hop_bo(s * .565, b - .012, z, .96, .02, .24, .010))
        for x in (.24, .80):
            q.them("bac", *ong([(s * x, b + .028, .10), (s * x, b + .028, h - .06)], .017, 8))
            for z in (.13, .75, 1.75, h - .13):
                q.them("sat", *hop_bo(s * x, b + .01, z, .09, .045, .05, .008))
            q.them("bac", *ong([(s * x, b + .04, 1.15), (s * (x + .02), b + .055, 1.12), (s * (x + .24), b + .055, 1.10)], .013, 7))
        for z in (.35, .95, 1.6, 2.2):
            q.them("sat", *hop_bo(s * (a - .10), b + .002, z, .12, .03, .10, .008))
    for p, s in (("trai", 1), ("phai", -1)):
        q.them("son-trang", *hop_bo(s * (a + .001), -.05, 1.32, .006, 3.7, .56, .002)), tam_chu(q, "chu-do" if son == "son-do" else "chu-xanh", ten, (s * (a + .0055), -.05, 1.60), .27, p, 3.4)
        tam_chu(q, "chu-trang", "LVUU 260326 5", (s * (a + .0065), 2.0, 2.28), .10, p, 1.1)
    for i, t in enumerate(("LVUU 260326 5", "22G1", "MAX 30 480 KG")):
        tam_chu(q, "chu-trang", t, (-.52, b + .0105, 2.26 - i * .135), .072 if i < 2 else .05, "sau", .5)
    return q


def xe_container(vl):
    """Đầu kéo và rơ moóc xương 20 feet chở container; thùng là vật rời, nhấc ra được."""
    g, son = Gom(), "son-xanh"
    h = dau_xe(g, son, -5.55, 2.15, 2.98, ten="ĐƯỜNG XA")
    T, S, M = h.truc, (-1.85, -.70), (3.05, 4.25)
    # tấm hướng gió nóc cabin
    c = h.cao
    g.mem(son, lambda P: giao(giao(P[:, 2] - (c + .60 - .9 * np.maximum(0, -4.02 - P[:, 1]) ** 1.3 * .75), c - .07 - P[:, 2], .02), giao(np.abs(P[:, 0]) - (.98 - .10 * (P[:, 2] - c)), giao(P[:, 1] + 3.42, -5.0 - P[:, 1], .02), .10), .06), (-1.1, -5.1, c - .15), (1.1, -3.3, c + .7), .035, 900)
    khung_gam(g, -4.5, -.05, .92, (T, *S))
    for y in S:
        chan_bun(g, y, R, .93, .58, a0=20, a1=160)
    binh_dau(g, .90, -2.98, .72, 1.0, .28, hai=True), g.them("nhom", *hop_bo(0, -2.95, .93, 1.5, .75, .03, .008))
    ong_bo(g, -3.22, .95, 3.05), ong_bo(g, -3.22, .95, 3.05, -.98)
    for i, m in enumerate(("den-do", "den-xanh", "cao-su")):  # dây hơi xoắn
        t = np.linspace(0, 1, 90)
        z = 1.75 - .55 * np.sin(np.pi * t) * .8 - .45 * t
        g.them(("son-do", "son-xanh-nhat", "cao-su")[i], *ong(np.c_[-.16 + i * .16 + .045 * np.cos(t * 75), -3.36 + 1.05 * t, z + .045 * np.sin(t * 75)], .011, 4))
    g.them("sat", *tien([(.0, .93), (.46, .93), (.46, .99), (0, .99)], 24, "z", (0, -1.25, 0)))
    # rơ moóc xương
    zs, y0, y1 = 1.24, -1.95, 4.95
    for s in (-1, 1):
        tam_day(g, "son-day", [(y0, zs), (y1, zs), (y1, zs - .20), (3.9, zs - .30), (.7, zs - .30), (.35, zs - .16), (y0, zs - .14)], s * .42 - .06, s * .42 + .06)
        g.them("sat", *hop_bo(s * .62, .95, .30, .12, .14, .80, .01)), g.them("sat", *hop_bo(s * .62, .95, .24, .26, .30, .06, .01))  # chân chống
    for y in np.arange(y0 + .25, y1, .85):
        g.them("son-day", *hop_bo(0, y, zs - .13, .84, .10, .11, .01))
    for y in (-1.62, 4.28):  # xà ngang có chốt gù
        g.them("son-day", *hop_bo(0, y, zs - .14, 2.42, .18, .15, .02))
        for s in (-1, 1):
            g.them("sat", *hop_bo(s * 1.135, y, zs, .14, .13, .045, .02))
    for y in M:
        g.them("sat", *ong([(-.95, y, R), (.95, y, R)], .075, 10)), chan_bun(g, y, R, .93, .58, a0=20, a1=160)
        for s in (-1, 1):
            for i in range(3):
                Y = np.linspace(-.5, .5, 7)
                g.them("sat", *ong(np.c_[np.full(7, s * .52), y + Y * (1 - i * .2), .86 - .15 * (1 - (Y / .5) ** 2) - i * .024], .02, 5, det=(1.8, .5)))
    for s in (-1, 1):
        for z in (.58, .82):
            g.them("nhom", *hop_bo(s * 1.10, 1.35, z, .04, 1.95, .09, .01))
        for y in (.5, 2.2):
            g.them("sat", *hop_bo(s * 1.06, y, .56, .04, .05, .62, .006)), g.them("sat", *hop_bo(s * .78, y, 1.10, .60, .05, .06, .006))
    duoi_khung(g, 5.02, .74)
    for x in (-.6, .6):
        g.them("sat", *hop_bo(x, 4.93, .72, .08, .08, .40, .008))
    den_hong(g, 1.12, (.45, 2.25), 1.12)
    than = vt.lap("xe-container", g, banh_doi(T, S) + [(.94, y, R, 2.4, "thep") for y in M], vl)
    o = thung_container().ra("thung-container", vl)
    o.location, o.parent = (0, 1.33, zs + .045), than[0]
    return [than[0], o, *than[1:]]


# ----- xe ép rác -----
def xe_rac(vl):
    """Xe ép rác đô thị: thùng bo tròn, cửa ép sau có máng nạp, tay nâng thùng rác, bậc đứng, thùng rác xanh đang treo."""
    g, son = Gom(), "son-xanh-la"
    h = dau_xe(g, "son-trang", ten="ĐÔ THỊ XANH", vl="chu-xanh-la")
    T, S = h.truc, (1.45,)
    khung_gam(g, -2.6, 2.6, .92, (T, *S))
    y0, y1 = -1.68, 2.35
    v = Vo(g, lambda P: giao(hop(P, (0, (y0 + y1) / 2, 1.86), (1.17, (y1 - y0) / 2, .86), .10), np.abs(P[:, 0]) - 1.19 + .07 * np.maximum(0, np.abs(P[:, 2] - 1.8) - .2) ** 2, .06), (-.03, y0 - .1, .9), (1.3, y1 + .1, 2.85), .026)
    v.tach(son, lambda x, y, z: W(x > .9, da_giac(y, z, [(y0 + .18, 1.12), (y1 - .16, 1.12), (y1 - .16, 2.58), (y0 + .18, 2.58)], .06)), 700, .02)
    v.tam(son, v.P, v.T, 2200, .02)
    for y in np.linspace(y0 + .06, y1 - .06, 2):
        for s in (-1, 1):
            g.them(son, *hop_bo(s * 1.175, y, 1.08, .05, .10, 1.55, .015))
    # khối ép sau
    dg = [(y1, 1.02), (y1 + .10, .74), (y1 + .95, .66), (y1 + 1.12, .80), (y1 + 1.12, 1.18), (y1 + .72, 1.30), (y1 + .98, 2.05), (y1 + .72, 2.62), (y1 + .30, 2.82), (y1, 2.76)]
    f = lambda P: tru(giao(np.abs(P[:, 0]) - 1.17, da_giac(P[:, 1], P[:, 2], dg, .05), .04), giao(np.abs(P[:, 0]) - 1.06, da_giac(P[:, 1], P[:, 2], [(y1 + .30, .92), (y1 + .92, .82), (y1 + 1.06, .95), (y1 + 1.4, 1.2), (y1 + 1.4, 1.9), (y1 + .86, 1.98), (y1 + .42, 1.70)], .06), .02), .02)
    e = Vo(g, f, (-.03, y1 - .05, .6), (1.3, y1 + 1.25, 2.95), .024)
    e.tam(son, e.P, e.T, 3200, .02)
    g.them("sat", *hop_bo(0, y1 + .50, .98, 2.08, .05, .70, .01)), them_xoay(g, "nhom", hop_bo(0, 0, 0, 2.06, .05, .72, .012), -34, "x", dich=(0, y1 + .60, 1.28))
    for s in (-1, 1):  # xi lanh nâng, tay đứng, bậc
        g.them("sat", *ong([(s * 1.22, y1 - .55, 1.30), (s * 1.22, y1 + .18, 2.10)], .055, 12)), g.them("chrome", *ong([(s * 1.22, y1 + .18, 2.10), (s * 1.22, y1 + .52, 2.47)], .032, 10))
        for q in ((y1 - .55, 1.30), (y1 + .52, 2.47)):
            g.them("sat", *tien([(0, -.06), (.07, -.06), (.07, .06), (0, .06)], 14, "x", (s * 1.21, *q)))
        g.them("nhom", *hop_bo(s * .92, y1 + 1.24, .46, .46, .34, .04, .01)), g.them("sat", *hop_bo(s * .92, y1 + 1.12, .48, .06, .06, .30, .006))
        g.them("son-vang", *ong([(s * 1.20, y1 + 1.08, 1.20), (s * 1.26, y1 + 1.15, 1.30), (s * 1.26, y1 + 1.10, 1.95), (s * 1.18, y1 + .99, 2.05)], .018, 8))
        for i in range(5):
            them_xoay(g, ("son-do", "son-trang")[i % 2], hop_bo(s * 1.176, y1 + .16 + i * .16, .84, .008, .16, .10, .002), 0)
        g.them("sat", *ong([(s * .42, y1 + 1.10, 1.02), (s * .42, y1 + 1.24, 1.12)], .03, 8))
    g.them("sat", *ong([(-.62, y1 + 1.24, 1.12), (.62, y1 + 1.24, 1.12)], .035, 10))
    # rác thò ra máng, thùng rác hai bánh treo sau
    rng = np.random.default_rng(3)
    for i in range(9):
        x, m = -.88 + i * .22, ("nhua", "vai-xanh", "son-trang")[i % 3]
        r = rng.uniform(.13, .18)
        g.mem(m, lambda P: cau(P, (x, y1 + .72, 1.02), (r, r * .95, r * .85)) + .012 * np.sin(P[:, 0] * 40 + P[:, 2] * 22) * np.sin(P[:, 1] * 33), (x - .22, y1 + .5, .8), (x + .22, y1 + .95, 1.25), .025, 170)
    thung_rac(g, 0, y1 + 1.46, .34)
    for x in (-.55, 0, .55):
        g.them("nhua", *hop_bo(x, y1 + .78, 2.60, .10, .06, .05, .01))
    g.them("den-cam", *tien([(.07, 2.78), (.07, 2.86), (.05, 2.90), (0, 2.91)], 16, "z", (0, y1 + .30, 0)))
    for s in (-1, 1):
        g.them("den-hau", *hop_bo(s * .98, y1 + .70, 2.45, .20, .10, .08, .02)), g.them("den-vang", *hop_bo(s * .72, y1 + .70, 2.45, .20, .10, .08, .02))
    chan_bun(g, S[0], R, .93, .58, a0=10, a1=170), can_hong(g, -.35, .75), binh_dau(g, .92, -.98, .72, .85, .25, hai=False), g.them("sat", *hop_bo(-.92, -.98, .5, .48, .7, .42, .03))
    vt.tam_phang(g, "bien-xanh", (0, y1 + 1.128, .76), .40, .09, "sau"), den_hong(g, 1.19, (-1.4, .2, 1.8), 1.06)
    nhuom(g, dai(1.0, lambda y: 1.36 + .10 * np.sin(y * 1.6), y0 - .1, y1 + .02), "son-trang", (son,)), nhuom(g, dai(lambda y: 1.40 + .10 * np.sin(y * 1.6), lambda y: 1.45 + .10 * np.sin(y * 1.6), y0 - .1, y1 + .02), "son-vang", (son,))
    d = Dan(g)
    for p in ("trai", "phai"):
        d.chu("chu-trang", "VỆ SINH MÔI TRƯỜNG", (.32, 2.20), .19, p, 3.3, .008), d.chu("chu-trang", "GIỮ PHỐ XANH – SẠCH – ĐẸP", (.32, 1.86), .115, p, 2.7, .008)
    return vt.lap("xe-rac", g, banh_doi(T, S), vl)


def thung_rac(g, x, y, z, vl="son-xanh-la", nap=True):
    """Thùng rác nhựa 240 lít có bánh, nắp."""
    g.mem(vl, lambda P: giao(giao(np.abs(P[:, 0] - x) - (.21 + .075 * (P[:, 2] - z)), np.abs(P[:, 1] - y) - (.23 + .085 * (P[:, 2] - z)), .05), np.abs(P[:, 2] - z - .50) - .48, .03), (x - .35, y - .4, z - .05), (x + .35, y + .4, z + 1.05), .03, 420)
    g.them(vl, *hop_bo(x, y, z + .93, .62, .70, .045, .02)), g.them(vl, *hop_bo(x, y + .01, z + .985, .60, .70, .05, .025))
    for s in (-1, 1):
        g.them("cao-su", *tien([(0, -.03), (.09, -.03), (.10, -.02), (.10, .02), (.09, .03), (0, .03)], 16, "x", (x + s * .24, y + .20, z + .06)))
    g.them(vl, *ong([(x - .24, y + .36, z + .97), (x + .24, y + .36, z + .97)], .018, 8))


# ----- xe trộn bê tông -----
def xe_tron(vl):
    """Xe trộn bê tông: bồn quay nghiêng có gân xoắn sọc trắng xanh, phễu nạp, máng đổ xoay, thùng nước. Bồn là vật rời để game quay."""
    g, son = Gom(), "son-trang"
    h = dau_xe(g, son, ten="BÊ TÔNG LÀNG VUI", vl="chu-xanh")
    T, S = h.truc, (.92, 2.08)
    khung_gam(g, -2.6, 2.95, .92, (T, *S))
    for y in S:
        chan_bun(g, y, R, .93, .58, a0=20, a1=160)
    do, tam = 13, np.array([0, .45, 2.02])
    # giá đỡ trước (hộp số), giá sau có con lăn
    g.them("son-xanh", *hop_bo(0, -1.42, .92, 1.1, .34, .62, .03)), g.them("sat", *hop_bo(0, -1.42, 1.5, .5, .34, .20, .03))
    for s in (-1, 1):
        tam_day(g, "son-xanh", [(1.95, .92), (2.75, .92), (2.55, 1.92), (2.30, 1.92)], s * .72 - .04, s * .72 + .04)
        g.them("sat", *tien([(0, -.07), (.13, -.07), (.13, .07), (0, .07)], 16, "y", (s * .56, 2.30, 1.90)))
        g.them("son-xanh", *hop_bo(s * .45, 2.70, .92, .08, .08, 2.05, .01))
        g.them("son-xanh", *hop_bo(s * .45, 2.98, .92, .06, .06, 1.35, .01))
    g.them("son-xanh", *hop_bo(0, 2.42, 1.62, 1.5, .16, .14, .02))
    # phễu nạp, máng đổ
    P, T_, N = tien([(.20, 0), (.24, .10), (.50, .52), (.53, .52), (.53, .55), (.47, .55), (.21, .12), (.17, 0)], 28, "z", gay=30)
    g.them("son-xanh", P * [1.0, .72, 1] + [0, 2.88, 2.92], T_, N)
    a = np.radians(np.linspace(190, 350, 13))
    t = np.linspace(0, 1, 9)
    A, B = np.array([0, 2.98, 2.22]), np.array([.34, 3.92, 1.30])
    K = np.array([[A * (1 - k) + B * k + np.array([.20 * np.cos(q) * .94, -.20 * np.cos(q) * .34, .20 * np.sin(q)]) for q in a] for k in t])
    mat_luoi(g, "son-xanh", K, .014)
    P, T_, N = tien([(.30, 0), (.18, -.42), (.15, -.42), (.27, 0)], 20, "z", gay=30)
    g.them("son-xanh", P + [0, 2.95, 2.62], T_, N)
    g.them("chrome", *ong([(.20, 2.95, 1.30), (.24, 3.32, 1.74)], .032, 9)), g.them("sat", *tien([(.09, .95), (.09, 1.42), (0, 1.44)], 14, "z", (.0, 3.02, 0)))
    # thang, sàn thao tác bên trái, thùng nước bên phải
    for s in (0, .36):
        g.them("chrome", *ong([(.62 + s, 3.06, .75), (.62 + s, 3.06, 2.55), (.62 + s, 2.95, 2.95)], .017, 8))
    for i in range(7):
        g.them("chrome", *ong([(.62, 3.06, .9 + i * .27), (.98, 3.06, .9 + i * .27)], .014, 7))
    g.them("nhom", *hop_bo(.80, 2.80, 2.30, .56, .46, .03, .006)), g.them("chrome", *ong([(1.06, 3.04, 2.33), (1.06, 3.04, 3.1), (1.06, 2.58, 3.1), (1.06, 2.58, 2.33)], .016, 8))
    binh_dau(g, .94, -.55, 1.22, 1.15, .25, "son-xanh"), binh_dau(g, .92, -.95, .70, .9, .26), g.them("sat", *hop_bo(-.94, -.75, .48, .46, 1.1, .44, .03))
    g.them("cao-su", *ong(np.c_[-1.02 + .0 * np.arange(60), 2.55 + .17 * np.cos(np.arange(60) * .42), 1.34 + .17 * np.sin(np.arange(60) * .42)] + np.c_[np.linspace(0, -.10, 60), np.zeros((60, 2))], .017, 5))
    duoi_khung(g, 3.12, .66), den_hong(g, 1.10, (-1.3, .2), 1.02)
    than = vt.lap("xe-tron-be-tong", g, banh_doi(T, S), vl)
    # bồn: trục nghiêng, gốc ở tâm
    q = Gom()
    hs = [(0, -1.78), (.30, -1.76), (.42, -1.70), (1.10, -.78), (1.17, -.60), (1.19, -.40), (1.19, .30), (1.17, .48), (.58, 1.86), (.52, 1.96), (.60, 2.00), (.60, 2.06), (.50, 2.06), (.42, 1.90), (0, 1.80)]
    q.them("son-trang", *tien(hs, 48, "y"))
    ho = np.array(hs[2:10])
    y = np.linspace(-1.5, 1.72, 150)
    r = np.interp(y, ho[:, 1], ho[:, 0])
    for k in range(2):  # gân xoắn
        f = y * 2.6 + k * np.pi
        q.them("son-xanh", *ong(np.c_[(r + .004) * np.cos(f), y, (r + .004) * np.sin(f)], .036, 6, len_=(0, 1, 0), det=(.9, 1)))
        for w in (.09,):
            G = np.stack([np.c_[np.interp(y + e, ho[:, 1], ho[:, 0]) * np.cos(f) * 1.004, y + e, np.interp(y + e, ho[:, 1], ho[:, 0]) * np.sin(f) * 1.004] for e in np.linspace(.0, .52, 5)], 1)
            mat_luoi(q, "son-xanh", G, 0, lat=False)
    q.them("sat", *tien([(1.0, 1.02), (1.07, 1.02), (1.07, 1.18), (.92, 1.18)], 48, "y"))
    for i in range(3):
        a = i * TAU / 3
        q.them("sat", *hop_bo(1.0 * np.cos(a), -.95, 1.0 * np.sin(a) - .1, .02, .02, .02, .004))
    o = q.ra("bon-tron", vl)
    o.location, o.rotation_euler, o.parent = tam, (np.radians(do), 0, 0), than[0]
    return [than[0], o, *than[1:]]


DV = "xe-co/xe-cong-trinh/"
MAU_XE = {
    DV + "xe-ben": (xe_ben, {"nhe": {"han": 5500, "o_mau": "son-xanh-la"}}),
    "xe-co/xe-dich-vu/xe-bon": (xe_bon, {"nhe": {"han": 5500, "o_mau": "son-xanh"}}),
    "xe-co/xe-dich-vu/xe-container": (xe_container, {"nhe": {"han": 6500, "o_mau": "son-xanh"}}),
    "xe-co/xe-dich-vu/xe-rac": (xe_rac, {"nhe": {"han": 5500, "o_mau": "son-trang"}}),
    DV + "xe-tron-be-tong": (xe_tron, {"nhe": {"han": 6000, "o_mau": "son-trang"}}),
}
