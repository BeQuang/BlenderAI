"""Tàu lượn Rồng Lửa: đầu tàu hình rồng, toa, nhà ga, cột đỡ, cổng, vòng sao.

Chạy: python3 tau_luon.py  rồi  python3 dong_goi.py
"""
from con_vat import *
from giam_tai import giam

don_canh()
mac_dinh(nau="go-tron", xam="kim-loai", trang="kim-loai", be="voi")
DO, DO2, VANG, CAM, KEM, SAT, DEN, GO = "#a8231d", "#6e1a18", "#c8932c", "#c8602a", "#ddd3bd", "#5c646a", "#232428", "#8a6444"


def vay_quat(k, R, T, c, c2, gon=.05, hang=4, rach=.06, hat_=2):
    """Vây xoè: màng mỏng gợn theo tia, từ đường gốc R ra mép T, mép rách nhẹ."""
    r_ = np.random.default_rng(hat_)
    n = 2 * len(R) + 5
    u, t = np.linspace(0, 1, n), np.linspace(0, 1, len(R))
    R, T = (np.stack([np.interp(u, np.linspace(0, 1, len(q)), q[:, i]) for i in range(3)], 1) for q in (noi_suy(np.array(R, float), 5), noi_suy(np.array(T, float), 5)))
    d = T - R
    nn = np.cross(d[n // 2], T[-1] - T[0])
    nn /= np.linalg.norm(nn)
    L = np.linalg.norm(d, axis=1).mean()
    s = np.where(np.arange(n) % 2, 1, -1)[:, None]
    V = np.concatenate([R + d * (j / hang) * (1 + (j == hang) * r_.uniform(-rach, rach * .3, (n, 1)) + (j == hang) * s * rach * .4) + nn * s * L * gon * (.4 + .6 * j / hang) * .5 for j in range(hang + 1)])
    F = [[j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i] for j in range(hang) for i in range(n - 1)]
    tt = np.repeat(np.linspace(0, 1, hang + 1), n)
    C = tron(c, c2, tt) * np.where(np.tile(np.arange(n) % 2, hang + 1), 1.06, .8)[:, None]
    k.them(V, F, C)
    k.them(V, [f[::-1] for f in F], C)  # mặt bên kia


def banh(k, x, z, s):
    """Cụm bánh ôm ray: má thép, bánh chạy trên, bánh ép hông."""
    with k.chat("kim-loai"):
        k.hop(SAT, x + s * .06, .14, z, .03, .2, .46, vat=.006).hop(SAT, x, .22, z, .16, .04, .3, vat=.006)
    for dz in (-.13, .13):
        with k.tai(x, .075, z + dz, rz=math.pi / 2):
            with k.chat("nhua"):
                k.tien("#8a5a30", [(-.035, .04), (-.035, .072), (-.025, .078), (.025, .078), (.035, .072), (.035, .04)], 16)
            with k.chat("thep"):
                k.tien("#8d9094", [(-.045, .018), (-.045, .036), (.045, .036), (.045, .018)], 10)


def ghe(k, x, z):
    """Ghế đúc composite ôm người, đệm da, tựa đầu cao."""
    with k.chat("nhua"):
        k.hop("#2b2c30", x, .5, z, .52, .1, .54, vat=.03)
        for s in (-1, 1):
            k.hop("#2b2c30", x + s * .245, .6, z + .02, .045, .17, .46, vat=.02)
        with k.tai(x, .5, z - .27, rx=-.14):
            k.hop("#2b2c30", 0, .37, -.03, .52, .74, .06, vat=.03)
    with k.chat("da-thu", co=.22):
        k.hop("#3a2a26", x, .565, z + .02, .42, .07, .44, vat=.03)
        with k.tai(x, .5, z - .27, rx=-.14):
            k.hop("#3a2a26", 0, .3, .03, .36, .42, .07, vat=.03)
            for s in (-1, 1):
                k.hop("#3a2a26", s * .2, .32, .055, .07, .4, .09, vat=.03)
            k.hop("#3a2a26", 0, .67, .03, .3, .17, .08, vat=.03)
    with k.chat("vai"), k.chi("gan"):  # dây đai
        k.hop("#7d6a2a", x, .607, z + .05, .045, .008, .34)


def than(k, dai=2.5):
    """Thân toa: vỏ composite sơn đỏ, sàn tôn, khung gầm, hai hàng ghế, thanh chắn; mũi hướng +z."""
    L = dai / 2
    with k.chat("kim-loai"):
        k.hop(DEN, 0, .27, 0, 1.0, .08, dai - .1, vat=.01).hop(SAT, 0, .33, 0, 1.24, .03, dai - .16, vat=.005)
        for z in (-.8, .8):
            k.hop(SAT, 0, .2, z, 1.1, .06, .08, vat=.008)
        k.hop(DEN, 0, .24, -L + .06, .1, .08, .14, vat=.01).hop(DEN, 0, .24, L - .06, .1, .08, .14, vat=.01)
    for s in (-1, 1):
        with k.chat("son"):  # hông vỏ: mặt cắt cong phình, mép trên cuộn vào
            Z = np.linspace(-L, L, 15)
            mep = 1 - .55 * np.clip((np.abs(Z) - L + .3) / .3, 0, 1) ** 2
            H = np.array([(.62, .24), (.78, .27), (.875, .4), (.9, .55), (.86, .7), (.8, .78), (.74, .79), (.7, .74), (.68, .55), (.64, .34)])
            V = np.array([[(s * (.62 + (x - .62) * m), .24 + (y - .24) * (.72 + .28 * m), z) for x, y in H] for z, m in zip(Z, mep)]).reshape(-1, 3)
            n = len(H)
            F = [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j][::s] for i in range(14) for j in range(n - 1)]
            F += [list(range(n))[::-s], list(range(14 * n, 15 * n))[::s]]
            C = np.tile(mau(DO), (len(V), 1)) * loang(V, .8, .07)[:, None]
            C[V[:, 1] < .32] = mau(DO2)
            k.them(V, F, C)
            for i in range(5):  # hoạ tiết lửa sơn trên hông
                z = L - .35 - i * .42
                k.them([(s * .908, .42, z), (s * .912, .5, z - .16), (s * .9, .62, z - .44), (s * .912, .56, z - .2), (s * .905, .58, z)], [[0, 1, 2, 3, 4][::s]], VANG if i % 2 else CAM)
        with k.chat("thep"):  # tay vịn ống
            k.ong("#a9a294", [(s * .72, .76, -L + .2), (s * .77, .86, -L + .32), (s * .78, .87, 0), (s * .77, .86, L - .32), (s * .72, .76, L - .2)], .02, 7)
            with k.chi("gan"):
                for i in range(6):
                    k.cau("#8d9094", s * .875, .33, -L + .25 + i * .4, .014, muc=1)
        for z in (-.8, .8):
            banh(k, s * .5, z, s)
    for z in (-.72, .42):
        for s in (-1, 1):
            ghe(k, s * .33, z)
        with k.chat("thep"):  # thanh chắn chữ U gập xuống đùi
            k.ong("#a9a294", [(-.6, .5, z + .5), (-.59, .78, z + .42), (-.52, .83, z + .4), (.52, .83, z + .4), (.59, .78, z + .42), (.6, .5, z + .5)], .02, 7)
        with k.chat("cao-su"):
            for s in (-1, 1):
                k.ong(DEN, [(s * .12, .83, z + .4), (s * .5, .83, z + .4)], .036, 8)


k = Khoi("tl-toa")
than(k)
k.xong(dam=.55, tia=12, ao=.6)

k = Khoi("tl-dau")  # toa đầu có đầu rồng bằng composite nhô ra phía trước
than(k)
with k.chat("son"):
    co_ = loft([(.52, .95, .62, .26, .26), (.6, 1.3, .52, .3, .3), (.82, 1.68, .4, .33, .32), (1.08, 1.98, .34, .32, .3), (1.28, 2.25, .33, .3, .28)], 24)
    dau = loft([(1.35, 2.05, .3, .28, .26), (1.38, 2.3, .4, .32, .28), (1.38, 2.6, .37, .28, .2), (1.33, 2.85, .28, .17, .12), (1.31, 3.1, .26, .14, .1), (1.3, 3.3, .21, .12, .09), (1.28, 3.4, .1, .06, .05)], 24)
    hoa(k, [co_, dau, *doi(bau((.13, 1.4, 3.27), (.09, .08, .1))), *doi(bau((.24, 1.56, 2.68), (.13, .1, .2))), *doi(bau((.3, 1.2, 2.4), (.13, .16, .2)))], .026, 3600, [(.5, .95), (1.1, 2), (1.35, 2.5), (1.3, 3.4)], muot=4,
        to=lambda V: to_mau(V, DO, [((0, .55, 1.5), (.3, .4, .55), "#c79a4a", .25), ((0, 1.0, 2.1), (.22, .22, .4), "#c79a4a", .3), ((.25, 1.56, 2.72), (.12, .09, .16), DO2, .4)], co=.4, bien=.07),
        tao=[((.26, 1.5, 2.78), (.07, .06, .08), -.035), ((.14, 1.42, 3.37), .032, -.03), ((.0, 1.48, 3.0), (.04, .05, .25), .02)])
    with k.tai(0, 1.18, 2.4, rx=.22):  # hàm dưới
        V, F = loft([(-.02, 0, .27, .05, .1), (-.03, .3, .24, .04, .09), (-.03, .6, .2, .04, .08), (-.02, .85, .14, .04, .06), (-.02, .93, .06, .02, .03)], 18, 3, vuong=2.5)
        k.them(V, F, to_mau(V, DO, [((0, -.1, .4), (.2, .05, .6), "#c79a4a", .4)], co=.4, bien=.07))
        V, F = loft([(.03, .1, .12, .03, .02), (.05, .5, .12, .03, .02), (.09, .78, .05, .015, .015)], 12)
        k.them(V, F, "#7d2a2c")
with k.chat("men"):
    for s in (-1, 1):
        for i in range(6):
            k.ong(KEM, [(s * (.235 - .012 * i), 1.24, 2.82 + i * .09), (s * (.225 - .012 * i), 1.15 - (.05 if i == 4 else 0), 2.81 + i * .09)], [.024, .003], 6)
            with k.tai(0, 1.18, 2.4, rx=.22):
                k.ong(KEM, [(s * (.215 - .011 * i), -.01, .3 + i * .1), (s * (.2 - .011 * i), .1, .29 + i * .1)], [.022, .003], 6)
mat(k, .275, 1.52, 2.76, .058, huong=(1, .1, .7), con="#d09a2c", mi="#3a1512", mi_day=.22)
with k.chat("son"):
    for s in (-1, 1):
        for Q, rr in (([(s * .18, 1.62, 2.4), (s * .27, 1.92, 2.22), (s * .3, 2.14, 2.05), (s * .27, 2.31, 1.88)], [.062, .052, .036, .006]), ([(s * .28, 1.92, 2.22), (s * .4, 2.03, 2.24), (s * .5, 2.16, 2.2)], [.036, .026, .005])):
            k.ong("#b08a4a", Q, rr, 9, c2="#e0cfa0")
        P = [(s * .23, 1.26, 3.28), (s * .45, 1.12, 3.22), (s * .68, 1.12, 3.02), (s * .82, 1.28, 2.72), (s * .9, 1.26, 2.45), (s * .94, 1.12, 2.28)]
        Q = noi_suy(P, 3)
        k.ong(VANG, Q, np.linspace(.03, .006, len(Q)), 7)
        for i in range(6):  # bờm lửa đúc nổi dọc gáy
            a = .25 + i * .32
            g = np.array([s * math.sin(a) * .3, 1.36 + math.cos(a) * .24, 2.25 - i * .02])
            k.ong((CAM, VANG)[i % 2], [g, g + (s * .1 * math.sin(a), .1 * math.cos(a), -.2), g + (s * .2 * math.sin(a), .1 * math.cos(a) + .03, -.42), g + (s * .24 * math.sin(a), .2 * math.cos(a) + .06, -.56)], [.07, .08, .045, .004], 8, det=.5)
with k.chat("nhua"):
    vay_quat(k, [(0, 1.6, 2.2), (0, 1.36, 1.9), (0, 1.1, 1.62), (0, .84, 1.3)], [(0, 1.86, 1.92), (0, 1.62, 1.62), (0, 1.36, 1.32), (0, 1.02, 1.05)], CAM, VANG, hang=2, gon=.1)
k.xong(dam=.55, tia=12, ao=.7, xa=1600)

k = Khoi("tl-ga")  # nhà ga 7 x 20 m dọc trục z; tàu chạy giữa, hai bên là sân đứng cao 3,3 m
giam(k)
for s in (-1, 1):
    with k.chat("go"):
        for i in range(40):
            k.hop(GO, s * 2.77, 3.25, -9.75 + i * .5, 3.06, .06, .485, lech=.1, vat=.004)
    with k.chat("kim-loai"):
        for x in (1.3, 2.75, 4.2):  # dầm I dọc sân
            k.hop(DO2, s * x, 3.18, 0, .16, .03, 20.2).hop(DO2, s * x, 2.94, 0, .16, .03, 20.2).hop(DO2, s * x, 3.06, 0, .03, .24, 20.2)
        k.hop("#c9a22c", s * 1.26, 3.285, 0, .1, .012, 20)
        for z in (-9, -3, 3, 9):
            k.hop(DO, s * 4.05, 4.5, z, .2, 7.0, .03, vat=.003).hop(DO, s * 3.96, 4.5, z, .02, 7.0, .2, vat=.003).hop(DO, s * 4.14, 4.5, z, .02, 7.0, .2, vat=.003)
            k.tru(KEM, s * 1.6, 1.5, z, .12, .12, 3.0, 12)
            k.hop(DO2, s * 2.75, 2.86, z, 2.9, .14, .1, vat=.005)
            k.ong(DO2, [(s * 1.6, 1.2, z), (s * 4.0, 2.85, z)], .035, 6)
            k.ong(DO, [(s * 3.95, 6.4, z), (s * 3.0, 7.75, z)], .05, 7)  # chống xiên đỡ vòm
            for x in (1.6, 4.05):
                k.hop(SAT, s * x, .3, z, .42, .03, .42, vat=.004)
        for y in (3.75, 4.25):
            k.ong(SAT, [(s * 4.22, y, -9.9), (s * 4.22, y, 9.9)], .03 if y > 4 else .018, 6)
        for i in range(11):
            if s > 0 or abs(-9.9 + i * 1.98) > 1.6:
                k.tru(SAT, s * 4.22, 3.77, -9.9 + i * 1.98, .024, .024, .97, 7)
        with k.chi("gan"):
            for i in range(66):
                z = -9.75 + i * .3
                if s > 0 or abs(z) > 1.5:
                    hop_nhe(k, SAT, s * 4.22, 3.8, z, .014, .9, .014)
    with k.chat("be-tong"):
        for z in (-9, -3, 3, 9):
            for x in (1.6, 4.05):
                k.hop("#8f8b82", s * x, .0, z, .6, .55, .6, vat=.02)
with k.chat("kim-loai"):  # rào chắn cửa lên tàu
    for s in (-1, 1):
        for i in range(8):
            if i % 2 == 0:
                z = -8.4 + i * 2.4
                k.ong("#a9a294", [(s * 1.45, 3.3, z - .7), (s * 1.45, 4.2, z - .7), (s * 1.45, 4.25, z - .65), (s * 1.45, 4.25, z + .65), (s * 1.45, 4.2, z + .7), (s * 1.45, 3.3, z + .7)], .024, 6).ong("#a9a294", [(s * 1.45, 3.8, z - .7), (s * 1.45, 3.8, z + .7)], .016, 5)
n = 24
with k.chat("ton"):  # vòm tôn sóng hai màu, có bề dày
    a = np.linspace(math.pi * .08, math.pi * .92, n + 1)
    zz = np.linspace(-10.6, 10.6, 5)
    for lop, rr in ((1, 0), (-1, -.05)):
        V = np.array([[(4.9 * math.cos(q) * (1 + rr / 5), 6.9 + (1.9 + rr) * math.sin(q), z) for q in a] for z in zz]).reshape(-1, 3)
        uv = np.array([[(i * .36, z) for i in range(n + 1)] for z in zz]).reshape(-1, 2)
        for t in range(2):
            f = [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i][::lop] for j in range(4) for i in range(n) if i // 4 % 2 == t]
            k.them(V, f, (DO, KEM)[t] if lop > 0 else ("#7a4640", "#a8a294")[t], uv=uv)
with k.chat("kim-loai"):
    for z in (-10.6, -9, -3, 3, 9, 10.6):  # sườn vòm
        bien = abs(z) > 10
        k.ong(VANG if bien else DO2, [(4.9 * math.cos(q), (6.86 if bien else 6.78) + 1.9 * math.sin(q), z) for q in np.linspace(math.pi * .08, math.pi * .92, 17)], .09 if bien else .06, 7)
    for q in (.2, .5, .8):
        k.ong(DO2, [(4.85 * math.cos(math.pi * q), 6.76 + 1.9 * math.sin(math.pi * q), z) for z in (-10.5, 10.5)], .04, 6)
    for x in (-4, 4):
        k.ong(DO2, [(x, 7.98, -10.4), (x, 7.98, 10.4)], .06, 6)
for z in (-10.6, 10.6):
    with k.o("sang"), k.chat("kinh"):
        for q in np.linspace(math.pi * .12, math.pi * .88, 11):
            k.cau("#e8c878", 4.9 * math.cos(q), 6.64 + 1.9 * math.sin(q), z, .075, .09, .075, 1)
    with k.chat("son"), k.chi("gan"):
        for q in np.linspace(math.pi * .12, math.pi * .88, 11):
            k.tru("#3a3632", 4.9 * math.cos(q), 6.75 + 1.9 * math.sin(q), z, .04, .04, .07, 8)
# cầu thang bên phía tây (x âm) đi xuống theo trục x
with k.chat("go"):
    for i in range(11):
        k.hop(GO, -4.6 - i * .5, 3.06 - i * .3, 0, .4, .05, 2.96, lech=.1, vat=.004)
with k.chat("kim-loai"):
    for s in (-1.5, 1.5):
        k.hop(DO2, -7.0, 1.42, s, 6.5, .26, .05, rz=math.atan2(3.2, 5.5), vat=.004)
        k.ong(SAT, [(-4.25, 4.25, s), (-4.6, 4.1, s), (-9.72, 1.0, s), (-9.76, .85, s), (-9.76, .1, s)], .028, 7)
        k.ong(SAT, [(-4.4, 3.65, s), (-9.74, .5, s)], .016, 6)
        for i in range(6):
            k.tru(SAT, -4.7 - i * 1.0, 3.5 - i * .605, s, .02, .02, .98, 6)
with k.chat("be-tong"):
    k.hop("#8f8b82", -9.4, -.12, 0, .9, .3, 3.3, vat=.02)
k.xong(dam=.55, tia=12, xa=3000)

k = Khoi("tl-cot")  # cột đỡ cao 1 m để kéo giãn theo chiều cao, nên không để chi tiết ngang nào
with k.chat("kim-loai"):
    k.tru("#c9c2b2", 0, .5, 0, .185, .195, 1, 20)
    for i in range(3):  # sống tăng cứng chạy dọc
        with k.tai(ry=i * TAU / 3):
            hop_nhe(k, "#c9c2b2", 0, .5, .188, .012, 1, .024)
k.xong(dam=.55, tia=12)

k = Khoi("tl-cong")  # cổng vào: hai trụ đuốc, bảng tên, rồng cuộn
for s in (-1, 1):
    with k.chat("da"):
        k.hop("#8d877c", s * 3, .14, 0, 1.18, .28, 1.18, vat=.02).hop("#a09a8c", s * 3, .36, 0, .98, .18, .98, vat=.02)
    with k.chat("son"):
        k.tien(DO, [(.45, .4), (.52, .42), (.58, .36), (3.9, .3), (3.96, .36), (4.05, .36), (4.1, .3)], 24, tam=(s * 3, 0))
        for y in (.95, 3.6):
            k.tien(VANG, [(y - .05, .355), (y - .04, .385), (y + .04, .385), (y + .05, .35)], 24, tam=(s * 3, 0), dau=False)
        Q = np.linspace(0, 1, 40)  # mây vàng quấn trụ
        k.ong(VANG, np.stack([s * 3 + np.sin(Q * 13) * (.375 - .05 * Q), 1.05 + 2.45 * Q, np.cos(Q * 13) * (.375 - .05 * Q)], 1), .03, 6)
    with k.chat("dong"):
        k.tien("#8a6a34", [(4.08, .16), (4.14, .2), (4.24, .38), (4.34, .43), (4.36, .4), (4.26, .3), (4.24, .001)], 20, tam=(s * 3, 0), dau=False)
    with k.o("sang"), k.chat("nhua"):  # ngọn lửa bằng mica: nhiều lưỡi xoắn
        for i in range(9):
            b, rr = i * 2.4, .06 + .024 * i
            x, z, h = s * 3 + math.cos(b) * rr, math.sin(b) * rr, 1.25 - i * .1
            k.ong(CAM, [(x, 4.25, z), (x + .07 * math.cos(b + 1), 4.25 + h * .35, z + .07 * math.sin(b + 1)), (x - .03 * math.cos(b), 4.25 + h * .7, z), (x + .03, 4.25 + h * 1.02, z + .02)], [.09, .12, .06, .004], 7, c2="#f0c24a", det=.6)
with k.chat("go"):
    k.hop(DO2, 0, 3.5, 0, 5.5, 1.16, .1, vat=.01)
with k.chat("son"):
    for y in (2.84, 4.16):
        k.hop(VANG, 0, y, 0, 5.6, .1, .2, vat=.02)
    for x in (-2.72, 2.72):
        k.hop(VANG, x, 3.5, 0, .1, 1.3, .2, vat=.02)
    for z in (.06, -.06):
        for y in (3.0, 4.0):
            k.hop(VANG, 0, y, z, 5.2, .025, .02, vat=.004)
with k.chat("son"):  # chữ nổi "RỒNG LỬA" ghép từ nét chữ, hai mặt
    NET = {"R": [((0, 0), (0, 1)), ((0, 1), (.5, .9)), ((.5, .9), (.5, .6)), ((.5, .6), (0, .5)), ((.12, .5), (.55, 0))], "O": [((0, .15), (0, .85)), ((0, .85), (.28, 1)), ((.28, 1), (.55, .85)), ((.55, .85), (.55, .15)), ((.55, .15), (.28, 0)), ((.28, 0), (0, .15)), ((.08, 1.1), (.28, 1.24)), ((.28, 1.24), (.48, 1.1)), ((.55, 1.36), (.38, 1.24))],
           "N": [((0, 0), (0, 1)), ((0, 1), (.55, 0)), ((.55, 0), (.55, 1))], "G": [((.55, .85), (.28, 1)), ((.28, 1), (0, .85)), ((0, .85), (0, .15)), ((0, .15), (.28, 0)), ((.28, 0), (.55, .15)), ((.55, .15), (.55, .48)), ((.55, .48), (.3, .48))],
           "L": [((0, 1), (0, 0)), ((0, 0), (.5, 0))], "U": [((0, 1), (0, .15)), ((0, .15), (.28, 0)), ((.28, 0), (.55, .15)), ((.55, .15), (.55, 1)), ((.55, 1), (.7, 1.12)), ((.2, 1.32), (.36, 1.36)), ((.36, 1.36), (.3, 1.12))], "A": [((0, 0), (.28, 1)), ((.28, 1), (.56, 0)), ((.1, .36), (.46, .36))]}
    for mat_ in (0, math.pi):
        with k.tai(0, 3.18, 0, ry=mat_):
            x = -2.08
            for ch in "RONG LUA":
                if ch == " ":
                    x += .28; continue
                for (x0, y0), (x1, y1) in NET[ch]:
                    d = math.hypot(x1 - x0, y1 - y0) * .5
                    k.hop("#e0c078", x + (x0 + x1) * .25, (y0 + y1) * .25, .075, .06, d + .05, .05, rz=-math.atan2(x1 - x0, y1 - y0), vat=.008)
                x += .53
T = np.linspace(0, 1, 46)  # rồng uốn trên nóc bảng
P = np.stack([-2.6 + 5.1 * T, 4.45 + .17 * np.sin(T * 19), .05 + .05 * np.cos(T * 19)], 1)
R_ = .04 + .11 * np.sin(math.pi * np.clip(T * .93 + .05, 0, 1)) ** .7
with k.chat("vay", co=.5):
    k.ong("#a8401f", P, R_, 12, c2=DO)
with k.chat("nhua"):
    vay_quat(k, P[2::4] + np.c_[0 * T[2::4], R_[2::4] * .85, 0 * T[2::4]], P[2::4] + np.c_[0 * T[2::4] - .05, R_[2::4] + .12, 0 * T[2::4]], CAM, VANG, hang=1, gon=.02)
with k.tai(2.62, 4.55, .1, ry=math.pi / 2 - .5, s=.62):
    with k.chat("son"):
        V, F = hoa(k, [loft([(0, -.3, .2, .2, .2), (.04, -.05, .28, .26, .22), (.02, .2, .22, .17, .15), (0, .42, .18, .12, .12), (0, .6, .15, .1, .09)], 18), *doi(bau((.1, .1, .56), (.06, .055, .07)))], .03, 900, [(0, -.3), (0, .6)], to=DO, tao=[((.17, .16, .16), .06, -.03)])
        for s in (1, -1):
            k.ong("#b08a4a", [(s * .1, .24, -.05), (s * .2, .42, -.25), (s * .22, .52, -.5)], [.045, .035, .004], 7, c2="#e0cfa0")
            k.ong(VANG, [(s * .14, 0, .6), (s * .34, -.05, .5), (s * .42, .06, .22)], [.02, .015, .004], 5)
            for i in range(4):
                k.ong(CAM, [(s * .2, .15 - i * .1, -.15), (s * .36, .2 - i * .12, -.38), (s * .4, .24 - i * .14, -.58)], [.06, .045, .003], 6, det=.5)
        V, F = loft([(-.16, -.05, .17, .03, .07), (-.22, .25, .14, .03, .06), (-.26, .48, .08, .02, .03)], 12)
        k.them(V, F, "#c79a4a")
    mat(k, .185, .15, .2, .04, huong=(1, .1, .7), con="#d09a2c", mi="#3a1512")
gian(k, 1, 1, (0, 5.55))
k.xong(dam=.55, tia=12, xa=1500)

k = Khoi("tl-sao")  # vòng sao để giơ tay đúng lúc, tâm ở gốc, mặt vòng nhìn theo z
with k.o("sang"), k.chat("nhua"):
    with k.o("mau"):
        k.vanh("#f0d9a0", 0, 0, 0, 2.3, .06, rx=math.pi / 2, canh=40, ngang=8)
    for i in range(5):
        a = i * TAU / 5
        with k.tai(math.sin(a) * 2.26, math.cos(a) * 2.26, 0, rz=-a):  # sao năm cánh vát cạnh như hộp đèn
            P = [(math.sin(q * TAU / 10) * (.25 if q % 2 == 0 else .11), math.cos(q * TAU / 10) * (.25 if q % 2 == 0 else .11)) for q in range(10)]
            V = [(x, y, z) for z in (.07, -.07) for x, y in P] + [(0, 0, .14), (0, 0, -.14)]
            k.them(V, [[(q + 1) % 10, q, 20] for q in range(10)] + [[10 + q, 10 + (q + 1) % 10, 21] for q in range(10)] + [[q, (q + 1) % 10, 10 + (q + 1) % 10, 10 + q] for q in range(10)], "#e8bf58")
with k.chat("kim-loai"):
    for s in (1, -1):
        k.vanh(SAT, 0, 0, s * .045, 2.3, .035, rx=math.pi / 2, canh=40, ngang=5)
k.mau_san = {"mau": "#e0a83a"}
k.xong(dam=.3, tia=12, dat=False)
xuat("tau-luon", 12)
