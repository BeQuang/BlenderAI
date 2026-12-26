"""Bãi Hội Xuân: cây đu tre, bàn đu, cột treo giải, sới vật, cặp cà kheo, cờ hội đuôi nheo.

Chạy: python3 hoi_xuan.py  rồi  python3 dong_goi.py
"""
from con_vat import *
import cay_that as ct

don_canh()
mac_dinh(nau="go-tron", be="go-tron", vang="vai", do="vai", xanh_la="la-xanh")
TRE, TRE2, DAY, DO, VANG, KEM, GO = "#a89a52", "#c0b06c", "#a08a5c", "#a82c22", "#cf9a2e", "#ded3ba", "#8a6240"
MAU5 = (DO, VANG, "#3a7a4a", "#2f6a96", KEM)
r_ = np.random.default_rng(7)


def cay_tre(k, a, b, r=.085, dot=7, cung=0.0):
    """Cây tre già: đốt dài dần lên ngọn, mỗi đốt có gờ và ngấn sẫm, thân hơi cong."""
    a, b = np.array(a, float), np.array(b, float)
    t = (np.arange(dot + 1) / dot) ** .92
    T = np.unique(np.concatenate([[0, 1], *[(q - .006, q, q + .006) for q in t[1:-1]]]))
    P = a + (b - a) * T[:, None] + np.outer(np.sin(T * math.pi) * cung, np.cross(b - a, (.3, .1, 1.0)) / np.linalg.norm(b - a))
    la_dot = np.isin(T, t[1:-1])
    n = 9 if r > .045 else 7
    R = r * (1 - .22 * T) * np.where(la_dot, 1.13, 1)
    with k.chat("go-tron", co=1.3):
        P, C = np.asarray(P), np.stack([mau(TRE) * (.55 if d else 1) if d else tron(TRE, TRE2, .5 + .5 * math.sin(i * 2.3)) for i, d in enumerate(la_dot)])
        d = (b - a) / np.linalg.norm(b - a)
        e = np.cross(d, (0, 1.0, 0) if abs(d[1]) < .9 else (1.0, 0, 0)); e /= np.linalg.norm(e)
        f = np.cross(d, e)
        q = np.linspace(0, TAU, n, endpoint=False)
        V = np.concatenate([p + rr * (np.outer(np.cos(q), e) + np.outer(np.sin(q), f)) for p, rr in zip(P, R)])
        m = len(P)
        F = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(m - 1) for j in range(n)] + [list(range(n))[::-1], list(range((m - 1) * n, m * n))]
        L = np.repeat(T * np.linalg.norm(b - a), n)
        k.them(V, F, np.repeat(C, n, 0), uv=np.stack([np.tile(q / TAU * TAU * r, m), L], 1), vong=TAU * r)


def buoc(k, tam_, huong, r, vong=5, day=.016):
    """Mối buộc dây thừng quấn nhiều vòng quanh cây, huong là trục cây."""
    h = np.array(huong, float); h /= np.linalg.norm(h)
    e = np.cross(h, (0, 1.0, 0) if abs(h[1]) < .9 else (1.0, 0, 0)); e /= np.linalg.norm(e)
    f = np.cross(h, e)
    q = np.linspace(0, vong * TAU, vong * 9 + 1)
    with k.chat("tranh", co=.5):
        k.ong(DAY, np.array(tam_, float) + np.outer(np.cos(q), e) * r + np.outer(np.sin(q), f) * r + np.outer(np.linspace(-.5, .5, len(q)), h) * day * 2 * vong, day, 4)


def co_duoi_nheo(k, goc, ngang, xuong, dai, cao, c, vien=None):
    """Cờ hội tam giác bằng vải lượn sóng, hai mặt. ngang: hướng bay, xuong: dọc cán."""
    g, u, v = (np.array(q, float) for q in (goc, ngang, xuong))
    n = np.cross(u, v)
    V, C = [], []
    for i in range(8):
        t = i / 7
        for s in (0, .18, .82, 1):
            V.append(g + u * dai * t + v * cao * (t * .5 + s * (1 - t)) + n * math.sin(t * 7 + s) * .05 * dai * t ** .5)
            C.append(mau(vien or c) if s in (0, 1) else mau(c))
    F = [[i * 4 + j, i * 4 + j + 1, (i + 1) * 4 + j + 1, (i + 1) * 4 + j] for i in range(7) for j in range(3)]
    with k.chat("vai"):
        k.them(V, F, np.array(C)); k.them(V, [f[::-1] for f in F], np.array(C) * .92)


def co_xa(k, a, b, n, cao):
    """Dãy cờ tam giác phẳng cho bản nhẹ, vì cờ lượn sóng bị rút gọn mất."""
    with k.chi("xa"):
        for i in range(n):
            x0, x1 = (a[0] + (b[0] - a[0]) * (i + d) / n for d in (.08, .92))
            V = [(x0, a[1], a[2]), (x1, a[1], a[2]), ((x0 + x1) / 2, a[1] - cao, a[2])]
            for f in ([0, 2, 1], [0, 1, 2]):
                k.them(V, [f], MAU5[i % 5], nhe=(np.array(V), [f], [0, 1, 2]))


def day_co(k, a, b, n, cao, vong=.12):
    """Dây cờ đuôi nheo treo võng giữa hai điểm."""
    a, b = np.array(a, float), np.array(b, float)
    D = lambda t: a + (b - a) * t - np.array([0, vong * 4 * t * (1 - t), 0])
    with k.chat("tranh"), k.chi("gan"):
        k.ong(DAY, [D(t) for t in np.linspace(0, 1, 9)], .008, 4)
    for i in range(n):
        p, q = D((i + .08) / n), D((i + .92) / n)
        co_duoi_nheo(k, p, (0, -1, 0), (q - p) / np.linalg.norm(q - p), cao * r_.uniform(.92, 1.05), np.linalg.norm(q - p), MAU5[i % 5])


k = Khoi("du-tien")  # trục đu dọc x ở y = 6,4
for s in (-1, 1):
    cay_tre(k, (s * 1.9, -.03, -2.1), (s * 1.35, 6.9, .25), .085, 11, .06); cay_tre(k, (s * 1.9, -.03, 2.1), (s * 1.35, 6.9, -.25), .085, 11, -.05); cay_tre(k, (s * 3.3, -.03, 0), (s * 1.3, 6.7, 0), .07, 11, .05)
    buoc(k, (s * 1.4, 6.42, 0), (0, 1, 0), .19, 7, .022); buoc(k, (s * 1.62, 6.4, 0), (1, 0, 0), .12, 5, .02)
    cay_tre(k, (s * 1.76, 2.0, -1.62), (s * 1.76, 2.0, 1.62), .055, 4)
    for z in (-1.48, 1.48):
        buoc(k, (s * 1.74, 2.0, z), (0, .97, -.2 * np.sign(z)), .1, 4, .015)
    # ngọn tre còn lá
    for i in range(16):
        a = i * 2.4
        d = np.array([math.cos(a), r_.uniform(.1, .9), math.sin(a)])
        g = np.array([s * 1.32, 6.85 + .02 * i, 0]) + d * (.1, .02, .1)
        ct.la(k, g, d, r_.uniform(.35, .55), .06, "#6a7a34", "#a8a04c", cong_=.45, dot=3)
        ct.la(k, g, d + (.2, .1, .3), r_.uniform(.3, .45), .05, "#5a6e30", "#8a9440", cong_=.55, dot=3)
cay_tre(k, (-1.75, 6.4, 0), (1.75, 6.4, 0), .1, 6)
day_co(k, (-1.25, 6.28, .1), (1.25, 6.28, .1), 9, .36, .04)
co_xa(k, (-1.25, 6.26, .1), (1.25, 6.26, .1), 9, .36)
gian(k, 1, 1, (-.03, 7.5))
k.xong(dam=.55, tia=12)

k = Khoi("du-ban")  # gốc ở trục đu, bàn đứng ở y = -5,4
for s in (-1, 1):
    cay_tre(k, (s * .5, .15, 0), (s * .5, -5.45, 0), .045, 13)
    buoc(k, (s * .5, .0, 0), (1, 0, 0), .125, 5, .017)
    buoc(k, (s * .5, -5.33, 0), (0, 1, 0), .06, 5, .012)
with k.chat("go"):
    for z in (-.1, .1):
        k.hop(GO, 0, -5.42, z, 1.35, .045, .19, lech=.1, vat=.006)
    for x in (-.5, .5):
        k.hop(GO, x, -5.46, 0, .08, .05, .36, vat=.006)
cay_tre(k, (-.62, -5.51, 0), (.62, -5.51, 0), .045, 3)
k.xong(dam=.5, tia=12, dat=False)

k = Khoi("cot-giai")  # cột treo giải, tay treo chìa về -z
cay_tre(k, (0, 0, 0), (0, 8.6, 0), .1, 17, .05)
for y, l in ((3.6, 1.5), (5.2, 1.0), (7.0, .8)):
    cay_tre(k, (0, y + .17, .14), (0, y + .35, -l), .038, 5)
    with k.chat("tranh"):  # dây chằng tay treo
        k.ong(DAY, [(0, y + .85, -.06), (0, y + .36, -l * .8)], .009, 5)
    buoc(k, (0, y + .2, -.0), (0, 1, 0), .105, 6, .015)
with k.chat("dat"):
    k.tien("#7a6248", [(0, .17), (.05, .15), (.12, .1)], 12)
with k.chat("son"):
    k.tien(DO, [(8.54, .05), (8.58, .09), (8.64, .06), (8.7, .15), (8.77, .13), (8.84, .05), (8.88, .005)], 16)
for i in range(3):
    co_duoi_nheo(k, (0, 8.45 - i * .02, 0), (math.cos(i * 2.1), -.8, math.sin(i * 2.1)), (0, -1, 0), .16, .1, MAU5[i])
gian(k, 1, 1, (0, 8.88))
k.xong(dam=.5, tia=12)

k = Khoi("tui-giai")  # túi giải lụa đỏ thắt miệng, treo ở gốc
with k.chat("tranh"):
    k.ong(DAY, [(0, 0, 0), (.004, -.12, 0), (0, -.27, 0)], .009, 6)
with k.chat("vai", co=.22):
    k.tien(DO, noi_suy([(-.69, .02), (-.68, .09), (-.62, .165), (-.52, .195), (-.42, .175), (-.34, .11), (-.295, .05), (-.27, .045), (-.24, .085), (-.2, .115), (-.195, .1), (-.25, .04)], 2), 28, nep=.011, so_nep=9)
    k.vanh(VANG, 0, -.283, 0, .052, .013, canh=16, ngang=6).vanh(VANG, 0, -.262, 0, .05, .011, canh=16, ngang=6)
    for i in range(4):  # hoa thêu đồng tiền
        a = i * TAU / 4 + .4
        with k.tai(math.sin(a) * .193, -.51, math.cos(a) * .193, ry=a):
            k.vanh(VANG, 0, 0, 0, .048, .006, rx=math.pi / 2, canh=14, ngang=4)
            k.hop(VANG, 0, 0, 0, .03, .03, .008, vat=.002)
    for s in (-1, 1):  # tua chỉ vàng
        k.ong(VANG, [(s * .04, -.28, .05), (s * .08, -.42, .18), (s * .07, -.68, .18), (s * .07, -.84, .12)], .006, 5)
        k.tien(VANG, [(-1.1, .035), (-.9, .026), (-.87, .03), (-.84, .012)], 12, tam=(s * .07, .12), nep=.004, so_nep=6)
k.xong(dam=.45, tia=12, dat=False)

k = Khoi("soi-vat")  # sới đất nện tròn bán kính 4,4
with k.chat("dat", co=1):
    P = [(0, 4.6), (.05, 4.52), (.11, 4.34), (.12, 4.2), (.12, 3), (.12, 1.6), (.12, .02)]
    k.tien("#b08a60", P, 40)
with k.chat("hat"):  # vòng vôi trắng rắc tay, loang mép
    for R_, w, c in ((3.7, .055, "#d8d0be"), (1.0, .04, "#cbbfa8")):
        a = np.linspace(0, TAU, 73)[:-1]
        q = r_.normal(0, .012, (2, 72))
        V = np.concatenate([np.stack([np.cos(a) * (R_ + d * w + q[i]), 0 * a + .126, np.sin(a) * (R_ + d * w + q[i])], 1) for i, d in enumerate((-1, 1))])
        k.them(V, [[j, (j + 1) % 72, 72 + (j + 1) % 72, 72 + j] for j in range(72)], c)
with k.chat("tranh"):  # bện rơm quây mép sới
    a = np.linspace(0, TAU, 49)
    k.ong("#a8925c", np.stack([np.cos(a) * 4.42, 0 * a + .1, np.sin(a) * 4.42], 1), .075, 6)
for i in range(10):
    a = (i + .5) * TAU / 10; x, z = math.cos(a) * 5.1, math.sin(a) * 5.1
    if x < -4 or (abs(z) > 4.5 and z > 0):  # chừa lối vào và phía máy quay
        continue
    cay_tre(k, (x, 0, z), (x, 2.4, z), .03, 6)
    co_duoi_nheo(k, (x, 2.36, z), (math.cos(a + 1.5), -.1, math.sin(a + 1.5)), (0, -1, 0), .82, .62, MAU5[i % 5], MAU5[(i + 1) % 5])
k.xong(dam=.5, tia=12)

k = Khoi("trong-hoi")  # trống cái trên giá
with k.tai(0, 1.15, 0, rx=math.pi / 2 - .35):
    with k.chat("son"):
        m = 20  # tang trống ghép từ các mảnh gỗ mít, khe ghép mờ
        for i in range(m):
            q = np.linspace(i, i + 1, 3) / m * TAU
            Y = np.linspace(-.45, .45, 7)
            V = np.array([[(math.sin(b) * R_, y, math.cos(b) * R_) for b in q] for y in Y for R_ in (.5 + .062 * (1 - (y / .45) ** 2),)]).reshape(-1, 3)
            C = np.tile(mau(DO), (len(V), 1)) * r_.uniform(.86, 1.05); C[::3] *= .7
            k.them(V, [[j * 3 + t, j * 3 + t + 1, (j + 1) * 3 + t + 1, (j + 1) * 3 + t] for j in range(6) for t in range(2)], C)
    for s in (-1, 1):
        with k.chat("da-nguoi"):  # mặt da trâu, giữa sạm vì dùi
            q = np.linspace(0, TAU, 32, endpoint=False)
            V = np.concatenate([np.stack([np.sin(q) * R_, 0 * q + s * y, np.cos(q) * R_], 1) for R_, y in ((.545, .36), (.512, .452), (.49, .474), (.25, .477), (.12, .478))])
            C = np.repeat(np.stack([mau(c) for c in ("#a8926a", "#b8a47c", "#c9b88f", "#b8a274", "#8f7a52")]), 32, 0) * loang(V, .3, .1)[:, None]
            F = [[j * 32 + i, j * 32 + (i + 1) % 32, (j + 1) * 32 + (i + 1) % 32, (j + 1) * 32 + i][::s] for j in range(4) for i in range(32)] + [list(range(128, 160))[::s]]
            k.them(V, F, C)
        with k.chat("dong"), k.chi("gan"):  # đinh tre đóng căng da
            for i in range(30):
                q = i * TAU / 30
                k.cau("#8a6a34", math.sin(q) * .545, s * .385, math.cos(q) * .545, .014, muc=1)
        with k.chat("go-tron"):
            k.vanh("#5a2a1c", 0, s * .345, 0, .538, .018, canh=32, ngang=5)
with k.chat("go-tron"):
    for s in (-1, 1):
        for z in (-1, 1):
            k.ong("#5e3522", [(s * .7, -.01, z * .5), (s * .665, .62, z * .26), (s * .64, 1.24, -z * .06), (s * .635, 1.34, -z * .1)], [.052, .046, .042, .034], 8)
        k.ong("#5e3522", [(s * .67, .38, -.36), (s * .67, .38, .36)], .032, 7)
        k.ong("#5e3522", [(s * .7, 1.16, 0), (s * .53, 1.15, 0)], .035, 8)
    for z in (-.42, .42):
        k.ong("#5e3522", [(-.7, .24, z), (.7, .24, z)], .032, 7)
    for z in (-.05, .05):  # đôi dùi gác trên giá
        k.ong("#9a7448", [(-.3, .285, .36 + z), (.24, .285, .4 + z)], .015, 7)
with k.chat("vai"):
    for z in (-.05, .05):
        k.cau(DO, .27, .29, .402 + z, .045, .036, .036, 1)
k.xong(dam=.55, tia=12)

k = Khoi("ca-kheo")  # một cây cà kheo, bậc đứng ở y = 1,1
cay_tre(k, (0, 0, 0), (0, 2.5, 0), .038, 9)
with k.chat("go"):
    k.hop(GO, 0, 1.075, .115, .09, .045, .22, vat=.006)
    k.hop(GO, 0, .97, .075, .06, .2, .05, rx=-.5, vat=.006)
buoc(k, (0, 1.13, 0), (0, 1, 0), .045, 4, .009); buoc(k, (0, .93, 0), (0, 1, 0), .045, 5, .009)
with k.chat("cao-su"):
    k.tru("#2c2a28", 0, .03, 0, .046, .048, .06, 12)
k.xong(dam=.4, tia=12, dat=False)

k = Khoi("cong-dua")  # cổng tre xuất phát và đích, rộng 7,4 m
for s in (-1, 1):
    cay_tre(k, (s * 3.7, 0, 0), (s * 3.7, 4.2, 0), .088, 8)
    buoc(k, (s * 3.7, 3.88, 0), (0, 1, 0), .1, 6, .016); buoc(k, (s * 3.7, 3.55, 0), (0, 1, 0), .095, 4, .014)
    with k.chat("vai"):  # vải đỏ vàng quấn chéo cột
        q = np.linspace(0, 1, 40)
        for lech, c in ((0, DO), (math.pi, VANG)):
            k.ong(c, np.stack([s * 3.7 + np.cos(q * 19 + lech) * .088, .9 + 2.4 * q, np.sin(q * 19 + lech) * .088], 1), .03, 5, det=.4)
    with k.chat("dat"):
        k.tien("#7a6248", [(0, .19), (.05, .17), (.12, .1)], 12, tam=(s * 3.7, 0))
cay_tre(k, (-3.9, 3.9, 0), (3.9, 3.9, 0), .066, 13); cay_tre(k, (-3.8, 3.56, 0), (3.8, 3.56, 0), .04, 12)
day_co(k, (-3.55, 3.82, .075), (3.55, 3.82, .075), 13, .6, .05)
co_xa(k, (-3.55, 3.78, .075), (3.55, 3.78, .075), 13, .6)
k.xong(dam=.5, tia=12)
xuat("hoi-xuan", 12)
