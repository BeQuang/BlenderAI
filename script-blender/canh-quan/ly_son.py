"""Đảo Lý Sơn: ruộng tỏi, Cổng Tò Vò, Chùa Hang, hải đăng, đình An Vĩnh, cảng cá và làng chài.

Chạy:  python3 script-blender/canh-quan/ly_son.py [--nhanh]
"""
from chung import *
import thu_vien  # sau chung vì chung mới thêm đường dẫn

R = np.random.default_rng(1910)
DEN = "#37332f"


# ----- đồ nghề riêng -----
def _nhieu1(p, hat=0):
    """Nhiễu mượt ba chiều 0..1 trên mảng điểm (n, 3)."""
    p = np.asarray(p, float)
    i = np.floor(p).astype("i8")
    f = p - i
    f = f * f * (3 - 2 * f)
    ra = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                h = np.sin((i[:, 0] + a) * 127.1 + (i[:, 1] + b) * 311.7 + (i[:, 2] + c) * 74.7 + hat * 19.19) * 43758.5453
                h = h - np.floor(h)
                ra = ra + h * np.abs(1 - a - f[:, 0]) * np.abs(1 - b - f[:, 1]) * np.abs(1 - c - f[:, 2])
    return ra


def nhieu(p, co=1.0, hat=0):
    p = np.asarray(p, float) / co
    return _nhieu1(p, hat) * .6 + _nhieu1(p * 2.1 + 5, hat) * .28 + _nhieu1(p * 4.3 + 9, hat) * .12


def tang_da(k, c, x, y, z, r, det=.7, lech=.18, muc=2):
    """Tảng đá sần: cầu ít mặt bị đẽo méo."""
    P, F = thu_vien._cau(muc)
    s = R.uniform(.75, 1.25, 3) * r
    q = np.sign(P) * np.abs(P) ** .72
    q = q * (.74 + .5 * nhieu(P * 1.3 + R.uniform(0, 90, 3)))[:, None] * s * (1, det, 1)
    q = (xoay(R.uniform(-.25, .25), R.uniform(0, TAU), R.uniform(-.25, .25)) @ q.T).T
    toi = np.clip(.72 + q[:, 1] / (r * det) * .3, .5, 1.1)[:, None]
    k.them(q + (x, y, z), F, mau(c) * toi, lech=lech)


def luoi(k, P, c, kin_u=False):
    """Mặt lưới từ mảng điểm (m, n, 3); c là một màu hoặc mảng (m, n, 3)."""
    m, n = P.shape[:2]
    C = c if isinstance(c, str) else np.asarray(c).reshape(-1, 3)
    F = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(m - 1) for j in range(n if kin_u else n - 1)]
    k.them(P.reshape(-1, 3), F, C)


def mai_cong(k, c, w, d, h, y, bo="#6d4a3a", up=.5, noc=None, o="goc.ngoi-ong", x=0, z=0, day=.14):
    """Mái bốn mặt võng nhẹ, góc vểnh, ít tam giác: vân ngói lo phần gờ."""
    noc = w * .5 if noc is None else noc
    ts, us = np.linspace(0, 1, 5), np.linspace(-1, 1, 9)
    with k.tai(x, y, z):
        for mat in range(4):
            W, D, N = (w / 2, d / 2, noc / 2) if mat % 2 == 0 else (d / 2, w / 2, 0)
            xa = 0 if mat % 2 == 0 else noc / 2
            P = np.array([[(u * (W * (1 - t) + N * t), h * t ** 1.3 + up * abs(u) ** 4 * (1 - t) ** 2, D * (1 - t) + xa * t) for u in us] for t in ts])
            P = (xoay(0, mat * math.pi / 2) @ P.reshape(-1, 3).T).T.reshape(P.shape)
            C = np.array([[mau(c) * (.8 + .3 * t) for _ in us] for t in ts])
            with k.o(o):
                luoi(k, P, C)
            with k.o("goc.go"):
                luoi(k, P[::-1] - (0, day, 0), "#3a2a20")
                luoi(k, np.stack([P[0] - (0, day, 0), P[0]]), mau(c) * .5)
        with k.o("goc.voi"):
            hop_nhe(k, bo, 0, h + .12, 0, noc + .5, .34, .3, day=True)
            for sx in (1, -1):
                for sz in (1, -1):
                    Q = [(sx * (w / 2 * (1 - t) + noc / 2 * t), h * t ** 1.3 + up * (1 - t) ** 2 + .08, sz * d / 2 * (1 - t)) for t in (0, .25, .5, .75, 1)]
                    a = np.array(Q[0]) - np.array(Q[1])
                    Q = [tuple(np.array(Q[0]) + a / np.linalg.norm(a) * .5 + (0, .35, 0))] + Q
                    k.ong(bo, Q, [.05, .12, .13, .13, .13, .13], 5)


def cua(k, x, y, z, w, h, ry=0, c="#5d6f63", canh=2):
    """Cửa ván hai cánh có khuôn."""
    with k.tai(x, y, z, ry=ry), k.o("goc.go"):
        hop_nhe(k, mau(c) * .7, 0, h / 2, 0, w + .16, h + .1, .1)
        for i in range(canh):
            u = (i + .5) * w / canh - w / 2
            hop_nhe(k, c, u, h / 2 - .02, .06, w / canh - .05, h - .08, .06, lech=.08)
            hop_nhe(k, mau(c) * .75, u, h * .72, .1, w / canh - .2, h * .3, .02)


def cua_so(k, x, y, z, w, h, ry=0, c="#5a7f8c"):
    with k.tai(x, y, z, ry=ry):
        with k.o("goc.go"):
            hop_nhe(k, c, 0, 0, 0, w + .18, h + .18, .08)
        with k.o("den.kinh"):
            tam(k, "#50636b", 0, 0, .05, w, h)
        with k.o("goc.go"):
            for u in (-w / 2 + .04, 0, w / 2 - .04):
                hop_nhe(k, c, u, 0, .06, .05, h, .04)
            hop_nhe(k, c, 0, 0, .06, w, .05, .04)


def co(k, x, y, z, w, h, ry=0, sao=True):
    """Cờ đỏ sao vàng bay về +x, hai mặt."""
    with k.tai(x, y, z, ry=ry):
        n = 9
        song = lambda u: .16 * w * u * math.sin(u * 6.5)
        with k.o("goc.vai"):
            P = np.array([[(u * w, v * h - u * u * .06 * w, song(u)) for u in np.linspace(0, 1, n)] for v in (-.5, 0, .5)])
            C = np.array([[mau("#c8201c") * (.86 + .22 * math.cos(u * 6.5)) for u in np.linspace(0, 1, n)] for _ in range(3)])
            luoi(k, P, C)
            if sao:
                a = [math.pi / 2 + i * math.pi / 5 for i in range(10)]
                S = [(.5 * w + math.cos(t) * h * (.3 if i % 2 == 0 else .115), math.sin(t) * h * (.3 if i % 2 == 0 else .115)) for i, t in enumerate(a)] + [(.5 * w, 0)]
                for m in (1, -1):
                    V = [(p, q - (p / w) ** 2 * .06 * w, song(p / w) + m * .035) for p, q in S]
                    F = [[10, i, (i + 1) % 10] for i in range(10)]
                    k.them(V, F if m > 0 else [f[::-1] for f in F], "#f2c81e")


# ----- ruộng tỏi -----
def bo_da():
    k = Khoi("bo-da-ls")
    with k.o("goc.bazan"):
        for tang in range(3):
            x, day = -2.6, .62 - tang * .1
            while x < 2.58:
                w = min(R.uniform(.38, .72), 2.62 - x)
                h = R.uniform(.22, .3)
                hop_nhe(k, ("#45413d", DEN, "#544c44")[R.integers(3)], x + w / 2, .1 + tang * .225, R.uniform(-.04, .04), w * .97, h, day * R.uniform(.88, 1.1),
                        ry=R.uniform(-.1, .1), rz=R.uniform(-.08, .08), rx=R.uniform(-.08, .08), tren=(R.uniform(.8, .97), R.uniform(.75, .95)), lech=.2)
                x += w
        for _ in range(3):
            tang_da(k, DEN, R.uniform(-2.4, 2.4), .08, R.choice([-.42, .42]), .14, muc=1)
    xong(k, ao=.6)


def luong_toi():
    """Bảy hàng tỏi cách nhau 7/9 m, khớp với vân luống trên mặt đất."""
    k = Khoi("luong-toi-ls")
    for i in range(7):
        x = (i - 3) * 7 / 9
        for j in range(15):
            z = -3.3 + (j + .5) * .44 + R.uniform(-.06, .06)
            xx, cao, V, F, C = x + R.uniform(-.05, .05), R.uniform(.34, .5), [], [], []
            t0 = R.uniform(0, TAU)
            c = tron("#4f7d3a", "#86a552", np.array(R.uniform(0, 1)))
            for b in range(5):
                a = t0 + b * TAU / 5 + R.uniform(-.3, .3)
                dx, dz, nga = math.cos(a), math.sin(a), R.uniform(.12, .26)
                p = len(V)
                V += [(xx - dz * .026, 0, z + dx * .026), (xx + dz * .026, 0, z - dx * .026),
                      (xx + dx * nga * .55 + dz * .022, cao * .7, z + dz * nga * .55 - dx * .022), (xx + dx * nga * .55 - dz * .022, cao * .7, z + dz * nga * .55 + dx * .022),
                      (xx + dx * nga * 1.5, cao * R.uniform(.75, 1.05), z + dz * nga * 1.5)]
                F += [[p, p + 1, p + 2, p + 3], [p + 3, p + 2, p + 4]]
                C += [c * .62, c * .62, c, c, tron("#86a552", "#c2bd6c", np.array(.6))]
            k.them(V, F, np.array(C), phap=np.tile([0, 1.0, 0], (len(V), 1)))
    k.xong(ao=.5, dam=.35, tia=6, dat=True)
    k = Khoi("luong-toi-ls-xa")
    for i in range(7):
        x = (i - 3) * 7 / 9
        V = [(x - .1, 0, -3.3), (x + .1, 0, -3.3), (x, .2, -3.3), (x - .1, 0, 3.3), (x + .1, 0, 3.3), (x, .2, 3.3)]
        k.them(V, [[0, 3, 5, 2], [4, 1, 2, 5]], "#6d9150", phap=np.tile([0, 1.0, 0], (6, 1)))
    k.xong(dam=0, dat=False)


def chum(k, x, z, r=.42, h=.95, c="#7a4a33"):
    with k.o("goc.dat"):
        k.tien(c, [(0, r * .6), (h * .3, r * .95), (h * .62, r), (h * .88, r * .72), (h, r * .78), (h, r * .62), (h * .84, r * .6)], 12, dau=False, tam=(x, z), lech=.12)
    k.tien("#48616a", [(h * .84, r * .62), (h * .85, .01)], 12, dau=False, tam=(x, z))


def lan_toi():
    k = Khoi("lan-toi-ls")
    with k.o("goc.go"):
        for x in (-1.9, 0, 1.9):
            for z, h in ((-1.3, 2.1), (1.3, 2.5)):
                k.tru("#6d5743", x, h / 2, z, .055, .07, h, 6, lech=.1)
        for z, h in ((-1.3, 2.1), (1.3, 2.5)):
            hop_nhe(k, "#5e4936", 0, h, z, 4.4, .09, .09, day=True)
        for i in range(3):
            hop_nhe(k, "#7a6248", -.9, .5, -.9 + i * .3, 1.9, .05, .26, day=True, lech=.12)
        for x in (-1.75, -.05):
            hop_nhe(k, "#5e4936", x, .24, -.6, .08, .48, .8)
    with k.o("goc.ton"):
        a = math.atan2(.4, 2.6)
        hop_nhe(k, "#8d8a83", 0, 2.36, 0, 4.7, .05, 3.5, rx=-a, day=True)
        hop_nhe(k, "#9a5a42", 1.2, 2.41, .1, 1.5, .05, 3.3, rx=-a, day=True)
    with k.o("goc.tranh"):  # vách phên phía bắc
        hop_nhe(k, "#a08a5e", 0, 1.05, -1.33, 3.9, 1.8, .05, lech=.1)
        hop_nhe(k, "#94804f", -1.93, 1.05, -.5, .05, 1.8, 1.6, lech=.1)
    for i in range(7):  # tỏi bó treo đòn
        x = -1.5 + i * .5
        for q in range(4):
            k.cau("#e9e2d2", x + R.uniform(-.08, .08), 1.82 + R.uniform(-.1, .08), 1.22 + R.uniform(-.07, .07), .075, muc=1, lech=.08)
        hop_nhe(k, "#9aa468", x, 2.15, 1.22, .1, .5, .08)
    chum(k, 1.35, .75)
    chum(k, 2.35, 1.1, .36, .8, "#6a4232")
    chum(k, 2.45, .2, .46, 1.02, "#83523a")
    with k.o("goc.tranh"):
        for x, z in ((.4, .3), (.55, -.55)):
            k.tien("#b08d54", [(0, .22), (.26, .36), (.26, .32), (.2, .3)], 10, dau=False, tam=(x, z))
            for q in range(9):
                a = q * 2.4
                k.cau("#ece6d8", x + math.cos(a) * .19 * (q / 9) ** .5, .25 + .05 * (q % 2), z + math.sin(a) * .19 * (q / 9) ** .5, .08, muc=1)
    xong(k, ao=1.2)


def voi_tuoi():
    k = Khoi("voi-tuoi-ls")
    k.ong("#33424a", [(-2.6, .04, 0), (0, .05, .05), (2.6, .04, 0)], .035, 5)
    k.ong("#8b9aa0", [(0, .04, 0), (0, .95, 0)], .025, 5)
    k.ong("#b98b3e", [(-.12, .98, 0), (0, .95, 0), (.12, 1.02, .02)], .03, 5)
    for s in (1, -1):  # tia nước mảnh
        for q in range(4):
            a = s * (.4 + q * .7)
            P = [(math.cos(a) * d, .98 + d * .62 - d * d * .27, math.sin(a) * d) for d in (.12, .9, 1.7, 2.5)]
            k.ong("#dfeaf0", P, [.008, .012, .016, .01], 3)
    k.xong(dam=0, dat=False)


# ----- đá bazan, Cổng Tò Vò -----
def cong_to_vo():
    k = Khoi("cong-to-vo")
    m, n = 46, 22
    P, C = np.zeros((m, n, 3)), np.zeros((m, n, 3))
    for i in range(m):
        t = i / (m - 1)
        a = math.pi * (1.04 - 1.08 * t)
        tx, ty = 6.1 * math.cos(a), 6.0 * math.sin(a) - .3
        ra = np.array([math.cos(a) / 6.1, math.sin(a) / 6.0, 0])
        ra /= np.linalg.norm(ra)
        chan = abs(math.cos(a)) ** 3
        for j in range(n):
            b = TAU * j / n
            rong, day = 1.25 + 1.5 * chan + .75 * max(0, 1 - abs(t - .3) / .22), 1.8 + 1.7 * chan
            cb, sb = math.cos(b), math.sin(b)
            cb, sb = np.sign(cb) * abs(cb) ** .7, np.sign(sb) * abs(sb) ** .7
            P[i, j] = np.array([tx, ty, 0]) + ra * cb * rong * (1.15 if cb > 0 else .8) + np.array([0, 0, 1]) * sb * day
    Q = P.reshape(-1, 3)
    tam_ = np.repeat(np.array([[6.1 * math.cos(math.pi * (1.04 - 1.08 * i / (m - 1))), 6 * math.sin(math.pi * (1.04 - 1.08 * i / (m - 1))) - .3, 0] for i in range(m)]), n, 0)
    h = Q - tam_
    L = np.linalg.norm(h, axis=1, keepdims=True)
    f = nhieu(Q, 2.1, 3)
    # Khối nứt: làm tròn nhiễu theo bậc cho ra mặt đá vuông vức.
    bac = np.round(nhieu(Q * (1, 1.5, 1), 1.3, 8) * 6) / 6
    Q2 = Q + h / L * ((f - .5) * 1.7 + (bac - .5) * 1.5)[:, None]
    mau_ = tron("#3a3638", "#6f6258", np.clip((nhieu(Q, 1.7, 5) - .3) * 2, 0, 1)) * (.62 + .75 * bac)[:, None]
    mau_ = np.where((Q2[:, 1:2] > 7.2) & (nhieu(Q, 1.2, 11)[:, None] > .5), mau("#6b7048") * .8, mau_)
    with k.o("goc.da"):
        luoi(k, Q2.reshape(P.shape), mau_.reshape(P.shape), kin_u=True)
        for _ in range(34):  # đá lở quanh hai chân
            s = R.choice([-1, 1])
            r = R.uniform(.5, 1.5)
            x, z = s * R.uniform(5.6, 12), R.uniform(-5, 5)
            if abs(x) < 6.4 and abs(z) > 2.5:
                x = s * 8
            tang_da(k, (DEN, "#4a433d", "#2c2a2c")[R.integers(3)], x, r * .15, z, r, .75)
    xong(k, ao=2.5, goc_nhon=30)
    k = Khoi("cong-to-vo-xa")
    with k.o("goc.da"):
        i, j = np.arange(0, m, 3), np.arange(0, n, 3)
        luoi(k, Q2.reshape(P.shape)[np.ix_(i, j)], mau_.reshape(P.shape)[np.ix_(i, j)], kin_u=True)
        for x, z, r in ((-8.5, 1.5, 1.6), (8.4, -1.4, 1.6), (-9.6, -2.8, 1.2), (10, 2, 1.2)):
            tang_da(k, DEN, x, .2, z, r, .75)
    xong(k)


def da_bazan():
    k = Khoi("da-bazan-ls")
    with k.o("goc.da"):
        for i in range(11):
            r = (1.35, 1.0, .9, .7, .6, .55, .5, .42, .36, .32, .3)[i]
            a, d = i * 2.4, .9 * i ** .62
            tang_da(k, ("#2f2c2e", DEN, "#4d443c")[i % 3], math.cos(a) * d * 1.25, r * .12, math.sin(a) * d * .9, r, .7)
    xong(k, ao=1.2)


# ----- Chùa Hang -----
def chua_hang():
    k = Khoi("chua-hang-ls")
    W, H = 27.0, 15.5
    xs, ys = np.linspace(-W, W, 73), np.linspace(-.6, H, 41)
    dai = R.uniform(.35, 1.0, 40)
    moc = np.cumsum(dai) - 1
    mau_dai = [("#cdb085", "#b08c5e", "#5a5048", "#dcc394", "#97774f", "#c09a63", "#4a433e", "#cbab74")[i % 8] for i in range(40)]
    lui = R.uniform(-.55, .55, 40)
    lui[[2, 6, 14, 22, 30]] -= .5
    P, C = np.zeros((len(ys) + 5, len(xs), 3)), np.zeros((len(ys) + 5, len(xs), 3))
    X, Y = np.meshgrid(xs, ys)
    pts = np.stack([X, Y, 0 * X], -1).reshape(-1, 3)
    n1, n2, n3 = nhieu(pts * (1, .5, 1), 6, 2).reshape(X.shape), nhieu(pts, 1.6, 4).reshape(X.shape), nhieu(pts * (.25, 2, 1), 1.2, 7).reshape(X.shape)
    for i, y in enumerate(ys):
        for j, x in enumerate(xs):
            bien = np.clip((abs(x) - 15) / 12, 0, 1)
            cao = 1 - .42 * bien ** 1.5 + (n1[0, j] - .5) * .16
            yy = y * cao
            b = int(np.searchsorted(moc, y + .5 * math.sin(x * .13) + n2[i, j] * .5))
            t = y / H
            z = -t * 2.6 - bien ** 2 * 5 + (n1[i, j] - .5) * 3.4 + lui[b] + (n2[i, j] - .5) * 1.1 + 1.1 * t ** 6
            # Hàm ếch ngang chân vách và miệng hang vòm dẹt.
            z -= 1.1 * math.exp(-((y - 1.2) / 1.1) ** 2)
            q = ((x - 1) / 8.6) ** 2 + (max(0, y) / 5.6) ** 2
            trong_ = np.clip((1.12 - q) / .22, 0, 1)
            z -= trong_ * 7.2
            c = mau(mau_dai[b]) * (.95 + .6 * n3[i, j]) * (1 - .62 * trong_)
            if n2[i, j] > .62 and y > 9:
                c = c * .5 + mau("#5f6f3c") * .5
            P[i, j], C[i, j] = (x, yy, z), c
    m = len(ys)
    for r in range(5):  # nóc vách lui dần vào sườn núi
        P[m + r] = P[m - 1] + np.stack([0 * xs, (0, .1, -.4, -1.6, -4)[r] + (n1[r * 3] - .5) * .8, 0 * xs - (r + 1) * 2.6], -1)
        C[m + r] = tron("#66743f", "#8a7a4c", n2[r * 4])
    with k.o("goc.vach-da"):
        luoi(k, P, C)
        for i in range(16):  # đá rơi chân vách
            x = R.choice([-1, 1]) * R.uniform(11, 25)
            tang_da(k, ("#8a6b4a", "#4a4038", "#a88a5e")[i % 3], x, .1, R.uniform(.2, 3.2) - max(0, abs(x) - 15) * .25, R.uniform(.4, 1.2), .7)
    # Mặt tiền chùa trong miệng hang: tường vôi vàng, ba cửa, mái ngói thấp.
    with k.tai(1, 0, -3.6):
        with k.o("goc.da"):
            hop_nhe(k, "#8d8272", 0, .22, .6, 13.4, .44, 4.6)
            for i in range(3):
                hop_nhe(k, "#a09482", 0, .36 - i * .14, 3.1 + i * .38, 4.6 + i * .5, .16, .42)
        with k.o("goc.voi"):
            hop_nhe(k, "#d8b468", 0, 1.9, -.4, 11.4, 3.0, .5)
            for x in (-5.8, -2.1, 2.1, 5.8):
                hop_nhe(k, "#e8dcc2", x, 1.9, -.1, .5, 3.0, .5)
                hop_nhe(k, "#a33a28", x, 2.1, .17, .3, 2.1, .04)
            hop_nhe(k, "#e8dcc2", 0, 3.35, -.05, 12.2, .24, .8, day=True)
            hop_nhe(k, "#9a3426", 0, 3.0, -.1, 3.2, .5, .2)
            hop_nhe(k, "#e6c25a", 0, 3.0, .01, 2.6, .26, .04)
        cua(k, 0, .44, -.12, 2.6, 2.3, c="#7c3323", canh=4)
        for s in (1, -1):
            cua(k, s * 3.95, .44, -.12, 1.7, 2.0, c="#7c3323")
        with k.o("goc.ngoi-ong"):
            for a, (y0, z0, y1, z1) in enumerate(((3.35, 1.0, 4.25, -.5),)):
                luoi(k, np.array([[(x, y0 + .25 * abs(x / 6.6) ** 4, z0) for x in np.linspace(-6.6, 6.6, 9)], [(x, (y0 + y1) / 2 - .06, (z0 + z1) / 2) for x in np.linspace(-6.3, 6.3, 9)], [(x, y1, z1) for x in np.linspace(-6, 6, 9)]]), "#93573f")
        with k.o("goc.voi"):
            hop_nhe(k, "#d9ccb2", 0, 4.32, -.5, 12.2, .3, .3)
            k.vanh("#e0b84e", 0, 4.85, -.5, .32, .06, rx=math.pi / 2, canh=14, ngang=5)
            for s in (1, -1):
                k.ong("#d9ccb2", [(s * 5.6, 4.4, -.5), (s * 6.2, 4.7, -.5), (s * 6.5, 5.2, -.5)], [.16, .12, .04], 5)
        for s in (1, -1):  # đèn lồng, sư tử đá, lư hương
            with k.o("sang"):
                k.cau("#d8482c", s * 1.95, 2.55, .75, .24, .28, muc=2)
            with k.o("goc.da"):
                hop_nhe(k, "#8b8478", s * 2.9, .75, 2.1, .7, .62, .9)
                k.cau("#a39b8c", s * 2.9, 1.3, 2.05, .3, .36, .42, muc=2)
                k.cau("#a39b8c", s * 2.9, 1.72, 2.32, .27, muc=2)
        with k.o("goc.da"):
            k.tien("#7a7266", [(.44, .42), (.62, .3), (.95, .34), (1.2, .52), (1.32, .5), (1.26, .4)], 12, tam=(0, 2.0))
            for i in range(5):
                k.ong("#b8472f", [(-.16 + i * .08, 1.2, 2), (-.2 + i * .1, 1.75, 2)], .012, 3)
    # Bậc đá từ bãi biển lên sân.
    with k.o("goc.da"):
        for i in range(5):
            hop_nhe(k, "#958a78", 1 + R.uniform(-.1, .1), -.05 + i * .02, 2.4 + i * 1.5, 5.2, .22, 1.35, ry=R.uniform(-.04, .04), lech=.12)
        # Tượng Quan Âm trắng bên phải sân.
        hop_nhe(k, "#9a917f", 12.5, .5, 3.4, 2.0, 1.0, 2.0, tren=(.8, .8))
    with k.o("goc.voi"):
        k.tien("#ebe8de", [(1.0, .5), (1.2, .55), (2.2, .42), (3.1, .36), (3.5, .2), (3.6, .13)], 12, tam=(12.5, 3.4), nep=.06, so_nep=6)
        k.cau("#ebe8de", 12.5, 3.86, 3.4, .22, .28, .23, muc=3)
        k.ong("#ebe8de", [(12.5, 4.2, 3.32), (12.5, 3.9, 3.14), (12.5, 3.1, 3.02), (12.5, 2.2, 2.94)], [.1, .24, .33, .4], 8)
        k.ong("#ebe8de", [(12.16, 3.3, 3.45), (12.2, 2.85, 3.75), (12.45, 2.95, 3.84)], [.13, .11, .08], 6)
    xong(k, ao=3.2, dam=.62, tia=9, goc_nhon=32)
    k = Khoi("chua-hang-ls-xa")
    with k.o("goc.vach-da"):
        i, j = np.r_[np.arange(0, m, 5), m + 1, m + 4], np.arange(0, len(xs), 4)
        luoi(k, P[np.ix_(i, j)], C[np.ix_(i, j)])
    with k.tai(1, 0, -3.6):
        with k.o("goc.voi"):
            hop_nhe(k, "#d8b468", 0, 1.9, -.4, 11.8, 3.0, .5)
            for x in (-3.95, 0, 3.95):
                tam(k, "#6a2c1f", x, 1.6, -.1, 2, 2.2)
        with k.o("goc.ngoi-ong"):
            hop_nhe(k, "#93573f", 0, 3.8, .2, 12.8, .1, 1.9, rx=.5)
        with k.o("goc.da"):
            hop_nhe(k, "#8d8272", 0, .22, .6, 13.4, .44, 4.6)
    with k.o("goc.voi"):
        k.tien("#ebe8de", [(0, .9), (1, .7), (1.1, .5), (3.2, .36), (4.1, .12)], 6, tam=(12.5, 3.4))
    xong(k)


def cay_bang():
    k = Khoi("cay-bang-ls")
    with k.o("goc.vo-cay"):
        k.ong("#6f6254", [(0, -.3, 0), (.12, 1.2, .05), (.05, 3, -.08), (.2, 5, 0), (.15, 6.6, .05)], [.42, .3, .25, .18, .06], 8)
        tan = []
        for t, (y, r, n) in enumerate(((3.5, 3.3, 6), (4.5, 3.0, 6), (5.5, 2.4, 5), (6.5, 1.3, 4))):
            for i in range(n):
                a = i * TAU / n + t * .7 + R.uniform(-.2, .2)
                q = (math.cos(a) * r, y + .35, math.sin(a) * r)
                k.ong("#6f6254", [(.12, y - .25, 0), (q[0] * .5, y + .05, q[2] * .5), q], [.1, .07, .03], 5)
                tan += [(np.array(q), r * .36), (np.array(q) * (.55, 1, .55) + (0, .06, 0), r * .33)]
    with k.o("goc"):
        for q, r in tan:
            for _ in range(26):  # lá bàng to, xoè ngang từng tầng
                a, d = R.uniform(0, TAU), r * 1.35 * R.uniform(.05, 1) ** .6
                p = q + (math.cos(a) * d, R.uniform(-.45, .75) * (1.2 - d / r / 1.6), math.sin(a) * d)
                c = tron("#4c7a34", "#8fae4a", np.array(R.uniform(0, 1))) if R.random() > .07 else mau("#a8452a")
                L, w, b = R.uniform(.7, 1.05), R.uniform(.34, .48), R.uniform(0, TAU)
                u, v = np.array([math.cos(b), R.uniform(-.25, .15), math.sin(b)]), np.array([-math.sin(b), 0, math.cos(b)])
                k.them([p, p + u * L * .55 + v * w, p + u * L, p + u * L * .55 - v * w], [[0, 3, 2, 1]], np.array([c * .75, c, c * 1.1, c]), phap=np.tile([.2 * u[0], 1, .2 * u[2]], (4, 1)))
    k.xong(ao=1.4, dam=.55, tia=8)


# ----- Hải đăng, cột cờ, tượng đài -----
def hai_dang():
    def than(k, canh, xa=False):
        with k.o("goc.voi"):
            k.tien("#efece2", [(0, 3.5), (.5, 3.5), (.5, 3.1), (1.0, 3.0), (10, 2.35), (20, 1.85), (20.4, 2.3), (20.7, 2.75), (21, 2.75)], canh)
            for y, r in ((7.2, 2.6), (13.6, 2.24)):
                k.tien("#c9c4b6", [(y, r), (y + .1, r + .1), (y + .32, r + .08), (y + .42, r - .02)], canh, dau=False)
        k.tien("#b52a22", [(21, 1.55), (21.9, 1.55)], canh)
        with k.o("den.kinh"):
            k.tien("#cfe0df", [(21.9, 1.4), (24, 1.4)], canh, dau=False)
        k.tien("#b52a22", [(24, 1.75), (24.15, 1.75), (24.9, 1.15), (25.5, .3), (25.8, .12), (26.6, .03)], canh)
    k = Khoi("hai-dang-ls")
    than(k, 20)
    for i in range(8):
        a = i * TAU / 8 + .2
        k.ong("#8f1f1a", [(math.cos(a) * 1.44, 21.9, math.sin(a) * 1.44), (math.cos(a) * 1.44, 24, math.sin(a) * 1.44)], .045, 4)
    with k.o("sang"):
        k.tien("#fff0b8", [(22.2, .3), (22.6, .6), (23.3, .6), (23.7, .3)], 10)
    for y in (21.45, 21.95):  # lan can
        k.vanh("#a5281f", 0, y, 0, 2.62, .035, canh=24, ngang=4)
    for i in range(20):
        a = i * TAU / 20
        k.ong("#a5281f", [(math.cos(a) * 2.62, 21, math.sin(a) * 2.62), (math.cos(a) * 2.62, 21.95, math.sin(a) * 2.62)], .025, 3)
    for i, y in enumerate((4.4, 8.9, 12, 15.4, 18.2)):  # cửa sổ xoắn theo cầu thang
        a = i * 1.35
        r = 3.0 - (y - 1) * .072 + .02
        cua_so(k, math.sin(a) * r, y, math.cos(a) * r, .6, 1.0, a, "#7d3b30")
    cua(k, 0, .5, 3.02, 1.2, 2.2, c="#7d3b30")
    with k.o("goc.da"):
        hop_nhe(k, "#a59c8b", 0, .22, 3.9, 2.4, .44, 1.0)
        k.tien("#a39a8a", [(-3.2, 5.3), (.08, 5.0)], 24)
    # Nhà trực một tầng phía tây.
    with k.tai(-8.6, 0, .6):
        with k.o("goc.da"):
            hop_nhe(k, "#9b9282", 0, -.6, .6, 9.4, 1.8, 7.2)
        with k.o("goc.voi"):
            hop_nhe(k, "#e9dfbf", 0, 1.9, 0, 8.4, 3.2, 5)
            hop_nhe(k, "#c4b78f", 0, .5, 0, 8.5, .4, 5.1)
            hop_nhe(k, "#efe9d6", 0, 3.42, 1.2, 8.8, .16, 7.6, day=True)
            for x in (-4, -1.35, 1.35, 4):
                hop_nhe(k, "#efe9d6", x, 1.8, 3.6, .26, 3.1, .26)
        mai_doc(k, "#9c4c37", 0, 3.5, 0, 8.6, 5.2, 1.5, nho=.4, o="goc.ngoi", hoi="goc.voi")
        cua(k, 0, .3, 2.52, 1.4, 2.2, c="#3f6a72")
        for x in (-2.7, 2.7):
            cua_so(k, x, 1.75, 2.52, 1.2, 1.2, c="#3f6a72")
        for s in (1, -1):
            cua_so(k, s * 4.22, 1.75, 0, 1.2, 1.2, s * math.pi / 2, c="#3f6a72")
    xong(k, ao=2)
    k = Khoi("hai-dang-ls-xa")
    than(k, 9)
    with k.o("goc.voi"):
        hop_nhe(k, "#e9dfbf", -8.6, 1.8, .6, 8.6, 3.5, 5)
        hop_nhe(k, "#efe9d6", -8.6, 3.42, 1.8, 8.8, .16, 7.6, day=True)
        tam(k, "#3f5a60", -8.6, 1.7, 3.14, 7, 1.4)
    with k.o("goc.ngoi"):
        hop_nhe(k, "#9c4c37", -8.6, 4.2, .6, 9.4, 1.5, 6, tren=(1, .05))
    xong(k)


def cot_co():
    k = Khoi("cot-co-ls")
    with k.o("goc.da"):
        for i, (r, h) in enumerate(((4.6, .4), (3.7, .8), (2.8, 1.2))):
            k.tien("#a89e8c", [(-1.2 if i == 0 else 0, r), (h, r), (h, r - .08)], 8, lech=.05)
        k.tien("#b8372a", [(1.2, 1.5), (3.6, 1.05), (3.6, 1.2), (3.9, 1.2)], 8)
        k.tien("#d6c9a8", [(3.9, .9), (4.4, .5)], 8)
    with k.o("goc.voi"):
        for i in range(4):
            a = i * math.pi / 2 + math.pi / 8
            with k.tai(ry=a):
                hop_nhe(k, "#e6dcc4", 0, 2.3, 1.29, .8, 1.2, .06, rx=-.18)
    with k.o("goc.kim-loai"):
        k.tien("#d9dcdb", [(4.4, .17), (12, .13), (20.4, .07)], 10)
        k.cau("#e2b43c", 0, 20.5, 0, .16, muc=2)
        k.ong("#8d9291", [(.2, 5, 0), (.12, 20.2, 0)], .012, 3)
    co(k, .1, 18.6, 0, 4.8, 3.2, ry=.35)
    with k.o("goc.da"):
        for i in range(8):
            a = i * math.pi / 4 + math.pi / 8
            k.tru("#cfc6b2", math.cos(a) * 4.25, .85, math.sin(a) * 4.25, .09, .11, .9, 6)
            b = a + math.pi / 4
            if i != 1:
                k.ong("#8b2b22", [(math.cos(a) * 4.25, 1.2, math.sin(a) * 4.25), (math.cos((a + b) / 2) * 3.95, 1.02, math.sin((a + b) / 2) * 3.95), (math.cos(b) * 4.25, 1.2, math.sin(b) * 4.25)], .04, 4)
    xong(k, ao=1.5)


def tuong_dai():
    k = Khoi("tuong-dai-ls")
    da, sang_ = "#b3aa98", "#c4bcab"
    with k.o("goc.san-da"):
        hop_nhe(k, "#a79d8c", 0, -.33, 0, 15, 1.4, 13)
        hop_nhe(k, "#958b7b", 0, .5, -1.2, 9.6, .5, 7)
        hop_nhe(k, "#a79d8c", 0, .42, 2.9, 5, .3, 1.2)
    with k.o("goc.da-khoi"):
        hop_nhe(k, "#8f8a80", 0, 2.0, -1.2, 7.2, 2.6, 4.2, tren=(.93, .9))
        hop_nhe(k, sang_, 0, 3.4, -1.2, 7.1, .3, 4.1, day=True)
    with k.o("goc.voi"):
        hop_nhe(k, "#6a2a22", 0, 2.1, .96, 4.6, 1.3, .06, rx=-.06)
        for i in range(3):
            hop_nhe(k, "#dcb95e", 0, 2.45 - i * .34, 1.03 - i * -.02, 3.6 - i * .7, .12, .04, rx=-.06)

    def nguoi(x, z, s, ry, dang):
        """Dáng khối đá khái quát: áo dài ngang gối, khăn vấn hay nón, một tay chỉ hay cầm đồ."""
        with k.tai(x, 3.55, z, ry=ry, s=s), k.o("goc.be-tong"):
            for q in (1, -1):
                k.ong(da, [(q * .22, 0, .05 * q), (q * .2, .55, 0), (q * .15, 1.0, 0)], [.17, .15, .2], 7)
                hop_nhe(k, da, q * .22, .06, .1 + .05 * q, .2, .14, .42)
            k.tien(da, [(.62, .46, .36), (.9, .4, .3), (1.25, .31, .23), (1.6, .4, .26), (1.92, .42, .25), (2.05, .2, .16), (2.16, .12, .12)], 12, nep=.09, so_nep=7)
            k.vanh(sang_, 0, 1.24, 0, .3, .05, canh=12, ngang=4)
            k.cau(sang_, 0, 2.36, .02, .17, .22, .19, muc=3)
            k.cau(da, 0, 2.3, .2, .04, .05, .05, muc=2)
            if dang == "chi":
                k.tien(da, [(2.42, .2), (2.5, .22), (2.6, .13), (2.62, .02)], 10)
                k.ong(da, [(.36, 1.9, 0), (.72, 1.98, .3), (1.05, 2.16, .72)], [.14, .11, .07], 7)
                k.ong(da, [(-.36, 1.9, 0), (-.56, 1.5, .12), (-.3, 1.22, .3)], [.14, .11, .08], 7)
                k.ong(da, [(-.3, 1.15, .36), (-.62, .5, -.42)], [.04, .03], 5)
            else:
                k.tien(da, [(2.42, .5), (2.46, .48), (2.72, .04)], 14)
                q = 1 if dang == "cheo" else -1
                k.ong(da, [(q * .36, 1.9, 0), (q * .62, 1.55, .15), (q * .52, 1.5, .42)], [.14, .11, .08], 7)
                k.ong(da, [(-q * .36, 1.9, 0), (-q * .5, 1.45, .1), (-q * .16, 1.2, .3)], [.14, .11, .08], 7)
                k.ong(da, [(q * .52, .02, .46), (q * .52, 2.9, .42)], .045, 6)
                if dang == "cheo":
                    hop_nhe(k, da, q * .52, 2.75, .42, .3, .95, .06, tren=(.6, 1))
                else:
                    k.cau(da, 0, 1.55, -.32, .3, .34, .18, muc=2)
            for q in (1, -1):  # vạt áo bay
                luoi(k, np.array([[(q * .3 * a, .95 - t * .55, -.26 - t * .28 - .06 * math.sin(a * 5)) for a in np.linspace(0, 1, 4)] for t in (0, .5, 1)]), da)
    nguoi(.1, -.8, 1.75, .1, "chi")
    nguoi(-1.9, -1.4, 1.55, .35, "cheo")
    nguoi(1.95, -1.6, 1.55, -.3, "giao")
    with k.o("goc.be-tong"):  # cánh buồm đá phía sau
        us = np.linspace(-1, 1, 9)
        P = np.array([[(u * 2.9 * (1 - .55 * t ** 1.6) + .5 * t, 3.5 + t * 6.2, -2.75 + .55 * (u * u - 1) * -1 * math.sin(t * 2.6 + .3) * -1) for u in us] for t in np.linspace(0, 1, 8)])
        C = np.array([[mau("#a89f90") * (.82 + .3 * ((i % 2) * .5 + .5)) for _ in us] for i in range(8)])
        luoi(k, P, C)
        luoi(k, P[::-1] - (0, 0, .45), C)
        for e in (P[:, 0], P[:, -1]):
            luoi(k, np.stack([e, e - (0, 0, .45)]), sang_)
        luoi(k, np.stack([P[-1], P[-1] - (0, 0, .45)]), sang_)
    with k.o("goc.da"):
        for s in (1, -1):
            hop_nhe(k, "#8d8577", s * 6.2, .7, 5.2, 1.6, .7, 1.6)
            k.tien("#7a7266", [(1.05, .5), (1.3, .62), (1.7, .7), (1.74, .55)], 10, tam=(s * 6.2, 5.2))
        for i in range(9):
            for s in (1, -1):
                k.tru("#c9c0ae", s * 7.2, .8, -6 + i * 1.5, .08, .1, .9, 6)
        for s in (1, -1):
            hop_nhe(k, "#c9c0ae", s * 7.2, 1.28, 0, .2, .12, 12.4, day=True)
        hop_nhe(k, "#c9c0ae", 0, .85, -6.2, 14.4, .9, .16)
    for s in (1, -1):
        for _ in range(26):
            a, r = R.uniform(0, TAU), .5 * R.uniform(0, 1) ** .5
            k.cau(("#4f7a3a", "#5f8c42", "#c8443a")[R.integers(3)], s * 6.2 + math.cos(a) * r, 1.85 + R.uniform(0, .35), 5.2 + math.sin(a) * r, .13, muc=1)
    xong(k, ao=2)
    k = Khoi("tuong-dai-ls-xa")
    with k.o("goc.da"):
        hop_nhe(k, "#a79d8c", 0, .12, 0, 15, .5, 13)
        hop_nhe(k, da, 0, 1.9, -1.2, 7.4, 3.4, 4.4, tren=(.93, .9))
        for x, z, s in ((.1, -.8, 1.75), (-1.9, -1.4, 1.55), (1.95, -1.6, 1.55)):
            k.tien(da, [(3.55, .3 * s), (3.55 + .7 * s, .42 * s), (3.55 + 1.9 * s, .38 * s), (3.55 + 2.15 * s, .13 * s), (3.55 + 2.4 * s, .22 * s), (3.55 + 2.65 * s, .06 * s)], 6, tam=(x, z))
        hop_nhe(k, "#a89f90", .2, 6.6, -2.9, 5, 6.2, .4, tren=(.45, 1))
    xong(k)


# ----- Đình An Vĩnh -----
def dinh():
    k = Khoi("dinh-an-vinh")
    with k.o("goc.gach-san"):
        hop_nhe(k, "#9a5b45", 0, .03, 9.6, 17, .3, 11)
    with k.o("goc.da"):
        hop_nhe(k, "#8a8070", 0, .3, 0, 16, 1.0, 10.6)
        for i in range(2):
            hop_nhe(k, "#9b907e", 0, .5 - i * .27, 5.5 + i * .34, 5 + i * .5, .28, .36)
    y0 = .8
    with k.o("goc.go"):
        for i, x in enumerate((-6.6, -4.2, -1.7, 1.7, 4.2, 6.6)):
            for z in (4.3, 2.2):
                k.tru("#5d3527", x, y0 + 1.6, z, .14, .16, 3.2, 8, lech=.08)
                k.tru("#8d8474", x, y0 + .1, z, .22, .26, .2, 8)
        for z in (4.3, 2.2):
            hop_nhe(k, "#4d2c20", 0, y0 + 3.05, z, 13.8, .24, .16, day=True)
        for x in (-6.6, -4.2, -1.7, 1.7, 4.2, 6.6):
            hop_nhe(k, "#4d2c20", x, y0 + 2.9, 3.2, .12, .2, 2.3, day=True)
            hop_nhe(k, "#6a4030", x, y0 + 2.6, 4.75, .1, .35, .7, rx=.5, day=True)
        for a, b in ((-6.6, -4.2), (-4.2, -1.7), (-1.7, 1.7), (1.7, 4.2), (4.2, 6.6)):  # cửa bàn khoa
            n = 4 if b - a > 3 else 3
            for i in range(n):
                u = a + .2 + (i + .5) * (b - a - .4) / n
                hop_nhe(k, "#6d3b2a", u, y0 + 1.35, 1.95, (b - a - .4) / n - .05, 2.6, .07, lech=.12)
                hop_nhe(k, "#3c2019", u, y0 + 1.9, 2.0, (b - a - .4) / n - .22, 1.1, .02)
                for q in range(3):
                    hop_nhe(k, "#7d4a35", u, y0 + 1.5 + q * .36, 2.02, (b - a - .4) / n - .22, .05, .03)
    with k.o("goc.voi"):
        for s in (1, -1):
            hop_nhe(k, "#d9c89c", s * 7.0, y0 + 1.6, -1.2, .4, 3.2, 6.6)
            hop_nhe(k, "#8f6a50", s * 7.0, y0 + .2, -1.2, .5, .4, 6.7)
        hop_nhe(k, "#d9c89c", 0, y0 + 1.6, -4.4, 14.2, 3.2, .4)
        hop_nhe(k, "#3a2a22", 0, y0 + 1.5, -1.0, 13.4, 3, 5.4)
        hop_nhe(k, "#7d2a20", 0, y0 + 2.62, 4.42, 2.4, .62, .08)
        hop_nhe(k, "#d8b04a", 0, y0 + 2.62, 4.47, 1.9, .3, .03)
    mai_cong(k, "#84503c", 17.4, 12.6, 3.5, y0 + 3.1, "#b9a98a", .7, 9.4)
    with k.o("goc.voi"):  # rồng chầu nóc
        y = y0 + 6.85
        k.cau("#d8a63c", 0, y + .5, 0, .28, muc=2)
        for s in (1, -1):
            k.ong("#5f8c7e", [(s * 4.7, y, 0), (s * 4.2, y + .7, 0), (s * 3.4, y + .25, 0), (s * 2.6, y + .62, 0), (s * 1.8, y + .3, 0), (s * 1.2, y + .7, 0)], [.05, .13, .17, .18, .16, .13], 6)
            k.cau("#6c9a88", s * 1.05, y + .75, 0, .24, .2, .18, muc=2)
            for q in range(4):
                k.ong("#c8a04a", [(s * (1.4 + q * .8), y + .5, 0), (s * (1.55 + q * .8), y + .95, 0)], [.06, .01], 4)
        # Bình phong, hai trụ biểu, tường thấp quanh sân.
        hop_nhe(k, "#a89a7e", 0, .35, 14.1, 5.4, .6, 1.0)
        hop_nhe(k, "#d5c496", 0, 1.65, 14.1, 4.6, 2.2, .45)
        hop_nhe(k, "#b9a47a", 0, 2.86, 14.1, 5.0, .22, .7, day=True)
        for s in (1, -1):
            hop_nhe(k, "#c7b487", s * 2.55, 1.35, 14.1, .6, 1.5, .6)
            k.ong("#b9a47a", [(s * 2.3, 2.95, 14.1), (s * 2.7, 3.1, 14.1), (s * 2.9, 3.5, 14.1)], [.14, .1, .04], 5)
            hop_nhe(k, "#d5c496", s * 7.4, 2.0, 14.4, .75, 3.9, .75)
            hop_nhe(k, "#b9a47a", s * 7.4, 3.6, 14.4, 1.05, .2, 1.05, day=True)
            hop_nhe(k, "#b9a47a", s * 7.4, 4.0, 14.4, .9, .16, .9, day=True)
            k.tien("#a85a40", [(4.08, .3), (4.4, .38), (4.7, .16), (5.05, .02)], 8, tam=(s * 7.4, 14.4))
            hop_nhe(k, "#8d2f24", s * 7.4, 1.9, 14.79, .4, 2.6, .03)
            hop_nhe(k, "#c9b98f", s * 8.3, .65, 9.8, .3, 1.2, 9.2)
            hop_nhe(k, "#a85a40", s * 8.3, 1.3, 9.8, .5, .14, 9.3, day=True)
        for m in (1, -1):  # long mã khảm sành
            with k.tai(0, 1.6, 14.1, ry=0 if m > 0 else math.pi):
                k.cau("#4f7f8a", 0, 0, .24, .85, .38, .1, muc=2)
                k.cau("#5f97a0", .85, .42, .24, .3, .26, .1, muc=2)
                for x in (-.6, -.25, .3, .62):
                    k.ong("#4f7f8a", [(x, -.2, .25), (x + .08, -.7, .26)], .07, 4)
                k.ong("#c8a04a", [(-.8, .1, .25), (-1.2, .5, .26), (-1.0, .75, .26)], [.1, .07, .02], 5)
                k.vanh("#c8a04a", -.2, .72, .24, .2, .05, rx=math.pi / 2, canh=10, ngang=4)
    with k.o("goc.da"):
        k.tien("#7d7567", [(.2, .5), (.4, .32), (.8, .4), (1.05, .62), (1.2, .6), (1.12, .45)], 12, tam=(0, 9.5))
    xong(k, ao=2)
    k = Khoi("dinh-an-vinh-xa")
    with k.o("goc.gach-san"):
        hop_nhe(k, "#9a5b45", 0, .03, 9.6, 17, .3, 11)
    with k.o("goc.da"):
        hop_nhe(k, "#8a8070", 0, .3, 0, 16, 1.0, 10.6)
    with k.o("goc.voi"):
        hop_nhe(k, "#d9c89c", 0, y0 + 1.6, -1.3, 14.4, 3.2, 6.6)
        hop_nhe(k, "#d5c496", 0, 1.5, 14.1, 5.2, 2.9, .6)
        for s in (1, -1):
            hop_nhe(k, "#d5c496", s * 7.4, 2.4, 14.4, .8, 4.8, .8)
            hop_nhe(k, "#c9b98f", s * 8.3, .7, 9.8, .4, 1.3, 9.2)
    with k.o("goc.go"):
        tam(k, "#4a281d", 0, y0 + 1.5, 2.05, 13.2, 3)
        for x in (-6.6, -4.2, -1.7, 1.7, 4.2, 6.6):
            hop_nhe(k, "#5d3527", x, y0 + 1.6, 4.3, .28, 3.2, .28)
    with k.o("goc.ngoi-ong"):
        hop_nhe(k, "#84503c", 0, y0 + 4.8, 0, 17.4, 3.4, 12.6, tren=(.54, .02), day=True)
    with k.o("goc.voi"):
        hop_nhe(k, "#b9a98a", 0, y0 + 6.7, 0, 9.8, .5, .3)
    xong(k)


# ----- Cảng cá -----
def cau_cang():
    k = Khoi("cau-cang-ls")
    with k.o("goc.be-tong"):
        hop_nhe(k, "#a9a599", 0, -.25, 0, 7, .5, 10, day=True)
        for s in (1, -1):
            hop_nhe(k, "#8c887d", s * 3.4, -.55, 0, .3, 1.0, 10, day=True)
            hop_nhe(k, "#b8b4a6", s * 3.35, .1, 0, .3, .2, 10)
        for z in (-3.4, 0, 3.4):
            hop_nhe(k, "#7f7b71", 0, -.8, z, 6.6, .6, .7, day=True)
            for x in (-2.8, 2.8):
                k.tien(tron("#4d5148", "#8f8b80", np.array([0, 0, .35, 1.0])), [(-8, .32), (-2.1, .32), (-1.5, .32), (-.9, .32)], 8, tam=(x, z), dau=False)
    with k.o("goc.kim-loai"):
        for s in (1, -1):
            for z in (-2.5, 2.5):
                k.tien("#3b3d3f", [(0, .16), (.1, .12), (.32, .11), (.36, .2), (.44, .18)], 8, tam=(s * 3.0, z))
    for s in (1, -1):  # lốp xe chống va
        for z in (-4, -1.4, 1.4, 4):
            k.vanh("#26262a", s * 3.64, -.75, z, .3, .12, rz=math.pi / 2, canh=10, ngang=5)
    xong(k, ao=1)


def tetrapod(k, x, y, z, s):
    A = xoay(R.uniform(0, TAU), R.uniform(0, TAU), R.uniform(0, TAU))
    c = mau(("#a19d92", "#8f8b80", "#aca89c")[R.integers(3)])
    for d in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
        d = A @ (np.array(d) / math.sqrt(3))
        e = np.cross(d, (0, 1, 0) if abs(d[1]) < .9 else (1, 0, 0))
        e /= np.linalg.norm(e)
        f = np.cross(d, e)
        a = np.arange(5) * TAU / 5
        v = [np.array([x, y, z]) + d * t * s + (math.cos(q) * e + math.sin(q) * f) * r * s for t, r in ((.05, .42), (1.05, .27)) for q in a]
        h = np.clip(np.array(v)[:, 1:2] * .22 + .85, .5, 1.05)
        k.them(v, [[i, i + 5, (i + 1) % 5 + 5, (i + 1) % 5] for i in range(5)] + [[5, 6, 7, 8, 9][::-1]], c * h)


def ke():
    k = Khoi("ke-tetrapod-ls")
    with k.o("goc.be-tong"):
        hop_nhe(k, "#a5a195", 0, .3, 0, 10.05, 3.2, 3.2, tren=(1, .9))
        hop_nhe(k, "#b3afa2", 0, 2.4, 1.1, 10.05, 1.2, .7)
        for hang, (z, y, n) in enumerate(((2.6, 1.0, 6), (4.0, -.1, 6), (5.4, -1.3, 6), (3.4, -1.6, 5), (-2.4, .1, 6), (-3.6, -1.2, 6))):
            for i in range(n):
                tetrapod(k, -5 + (i + .5) * 10 / n + R.uniform(-.2, .2), y + R.uniform(-.25, .25), z + R.uniform(-.25, .25), R.uniform(1.15, 1.35))
    xong(k, ao=1.6, tia=8)
    k = Khoi("ke-tetrapod-ls-xa")
    with k.o("goc.be-tong"):
        hop_nhe(k, "#a5a195", 0, .3, 0, 10.05, 3.2, 3.2, tren=(1, .9))
        hop_nhe(k, "#b3afa2", 0, 2.4, 1.1, 10.05, 1.2, .7)
        for z, y in ((3, .6), (4.8, -.8), (-2.9, -.2)):
            for i in range(5):
                tang_da(k, "#8f8b80", -4 + i * 2, y, z, 1.25, .9, muc=1)
    xong(k)


def bo_ke():
    k = Khoi("bo-ke-ls")
    L = 12.05
    with k.o("goc.be-tong"):
        hop_nhe(k, "#b0aca0", 0, -.1, -.4, L, .5, 1.6, day=True)
        hop_nhe(k, "#bdb9ab", -1.45, .4, .2, 9.1, .55, .32)
        hop_nhe(k, "#bdb9ab", 5.68, .4, .2, .75, .55, .32)
        hop_nhe(k, "#8d897d", 0, -4.4, 5.3, L, .7, .8)
    with k.o("goc.da"):  # mái kè lát đá, có khung bê tông
        us, ts = np.linspace(-L / 2, L / 2, 17), np.linspace(0, 1, 9)
        P = np.array([[(u, -.3 - t * 4.1, .3 + t * 4.9 + R.uniform(-.06, .06)) for u in us] for t in ts])
        P[:, [0, -1], 2] = np.array([[.3 + t * 4.9] * 2 for t in ts])
        C = np.array([[mau("#77716a") * R.uniform(.65, 1.2) * (1 if t < .42 else .62) for _ in us] for t in ts])
        luoi(k, P, C)
    with k.o("goc.be-tong"):
        a = math.atan2(4.1, 4.9)
        for x in (-6, -2, 2):
            hop_nhe(k, "#a5a195", x + .02, -2.3, 2.8, .35, .2, 6.4, rx=a)
        for i in range(14):  # bậc xuống bến
            hop_nhe(k, "#b0aca0", 4.2, -.4 - i * .3, .55 + i * .36, 2.2, .3, .5)
    xong(k, ao=1)


def vo_thuyen(k, L, B, xa=False):
    """Vỏ tàu gỗ miền Trung: mũi cong vút, đuôi bằng. Mớn nước ở y=0, mũi hướng +z."""
    T = np.linspace(-1, 1, 7 if xa else 17)
    S = np.linspace(0, 1, 4 if xa else 8)

    def d(t, s):
        w = B / 2 * (1 - .22 * max(0, -t) ** 3) * (1 - max(0, (t + .1) / 1.1) ** 2.6) + .04
        day = -.85 + 1.5 * max(0, t) ** 4
        tren = 1.15 + 1.35 * max(0, t) ** 2.3 + .35 * max(0, -t) ** 2
        g = s * math.pi / 2
        return np.array([w * math.sin(g) ** .62 * (.86 + .14 * s), day + (tren - day) * (1 - math.cos(g)) ** .85, t * L / 2 + max(0, t) ** 3 * s * .7 * L / 14])
    P = np.array([[d(t, s) for s in S] for t in T])
    n = len(S)
    cat = n // 2
    for m in (1, -1):
        Q = P * (m, 1, 1)
        if m < 0:
            Q = Q[::-1]
        with k.o("goc.go"):
            luoi(k, Q[:, :cat + 1], "#7c3226")
        with k.o("mau.go"):
            luoi(k, Q[:, cat:], "#ffffff")
        if not xa:
            vien = P[:, -1] * (m, 1, 1)
            with k.o("goc.go"):
                k.ong("#d9b24a", vien, .075, 5)
                k.ong("#e8e2d2", P[:, -2] * (m, 1, 1) + (m * .03, 0, 0), .05, 4)
    with k.o("mau.go"):  # vách đuôi
        q = P[0]
        k.them(np.concatenate([q * (-1, 1, 1), q[::-1]]), [list(range(2 * n))], "#e6e6e6")
    # sàn tàu
    y = .72
    ds = []
    for t in np.linspace(-1, .9, 6 if xa else 12):
        s = .85
        w = d(t, s)[0]
        ds.append((w, max(y, y + 1.1 * max(0, t - .3) ** 1.7), d(t, s)[2]))
    with k.o("goc.go"):
        luoi(k, np.array([[(-w * .97, yy, z), (w * .97, yy, z)] for w, yy, z in ds])[:, ::-1], "#8f7355")
    return d


def tau_ca(ten, L, B, lon, xa=False):
    k = Khoi(ten)
    d = vo_thuyen(k, L, B, xa)
    zc = -L * .2
    w, h, dai = B * .62, 2.1, L * (.3 if lon else .22)
    with k.o("goc.go"):  # buồng lái
        hop_nhe(k, "#d8d3c0", 0, .72 + h / 2, zc, w, h, dai)
        hop_nhe(k, "#3f7f9c", 0, 1.0, zc, w + .04, .5, dai + .04)
        hop_nhe(k, "#b5382c", 0, .72 + h + .06, zc + .15, w + .7, .12, dai + 1.0, day=True)
        if lon:
            hop_nhe(k, "#d8d3c0", 0, 3.75, zc + .5, w * .72, 1.5, dai * .5)
            hop_nhe(k, "#3f7f9c", 0, 4.56, zc + .55, w * .72 + .6, .12, dai * .5 + .7, day=True)
    yk, zk, wk = (3.95, zc + .5 + dai * .25, w * .6) if lon else (2.1, zc + dai / 2, w * .8)
    with k.o("den.kinh"):
        tam(k, "#4c5f68", 0, yk, zk + .03, wk, .62)
        for s in (1, -1):
            tam(k, "#4c5f68", s * (w / 2 + .03), 2.1, zc, dai * .6, .6, s * math.pi / 2)
    if xa:
        with k.o("goc.go"):
            hop_nhe(k, "#c9a25a", 0, 3.4, L * .16, .12, 5.2, .12)
        with k.o("goc.vai"):
            tam(k, "#c8201c", .5, 6.1 if lon else 4.6, zc, 1.0, .7)
        xong(k)
        return
    with k.o("goc.go"):
        k.ong("#c9a25a", [(0, .7, L * .16), (0, 6.2 if lon else 4.8, L * .14)], [.09, .05], 6)
        k.ong("#c9a25a", [(0, 1.6, L * .16), (0, 4.4, L * .42)], [.06, .04], 5)
        for s in (1, -1):  # cần câu mực chìa hai bên
            k.ong("#b98f4e", [(s * .3, 1.4, L * .1), (s * B * .95, 3.0, L * .12)], [.05, .03], 5)
        for q in (.7, .42):
            hop_nhe(k, "#6d553d", 0, 1.0, L * .3 * q + .3, B * .5, .35, 1.0)
        hop_nhe(k, "#e4dfcf", 0, d(1, 1)[1] + .1, L / 2 + .3, .16, .7, .3)
    for s in (1, -1):  # mắt thuyền
        p = d(.62, .8)
        with k.tai(s * (p[0] + .05), p[1], p[2], ry=s * (math.pi / 2 - .42)):
            k.cau("#f1ede0", 0, 0, 0, .34, .2, .06, muc=2)
            k.cau("#1d1d20", .05, 0, .05, .13, .13, .04, muc=2)
        for q in range(4 if lon else 2):  # đèn dụ cá
            with k.o("sang"):
                k.cau("#f3e6b4", s * (w / 2 + .28), 2.62, zc - dai * .3 + q * dai * .28, .12, .16, .12, muc=2)
        k.vanh("#e2622c", s * (w / 2 + .06), 1.75, zc - dai * .36, .26, .07, rz=math.pi / 2, canh=10, ngang=5)
    k.ong("#6a6a66", [(-.4, 2.8, zc - dai / 2 - .3), (-.4, 4.0, zc - dai / 2 - .3), (-.4, 4.2, zc - dai / 2 - .55)], .07, 6)
    # lưới, phao, thùng cá trên boong
    with k.o("goc.vai"):
        for i in range(5):
            k.cau(("#3f6f6a", "#2f5f7a", "#5a7f5a")[i % 3], R.uniform(-.7, .7) * B * .3, .95, -L * .42 + i * .22, .55, .32, .45, muc=2, lech=.15)
    for i in range(6):
        k.cau("#e07a2c", R.uniform(-.8, .8) * B * .3, 1.25, -L * .42 + i * .18, .11, muc=1)
    for i in range(3):
        hop_nhe(k, ("#c9503a", "#3f77a8", "#4f8f6a")[i], -.7 + i * .7, .95, L * .02, .6, .42, .8, lech=.1)
    k.ong("#c9a25a", [(0, 2.9, zc - .2), (0, 6.6 if lon else 5.0, zc - .2)], .035, 5)
    co(k, .02, 6.1 if lon else 4.6, zc - .2, 1.25, .84, ry=-1.3)
    for i in range(5 if lon else 3):  # cờ đuôi nheo dọc dây
        z = L * .15 + i * L * .055
        y = 6 - (z - L * .14) * .8 if lon else 4.6 - (z - L * .14) * .8
        k.them([(0, y, z), (0, y - .42, z + .16), (0, y - .06, z + .34)], [[0, 1, 2]], ("#c8201c", "#e2b93a", "#2f7fb0")[i % 3])
    xong(k, ao=1.4, tia=8)


def thung_chai():
    k = Khoi("thung-chai-ls")
    with k.o("goc.tranh"):
        k.tien("#7d6238", [(-.12, .35), (.02, .78), (.3, 1.02), (.55, 1.08), (.62, 1.08), (.62, .98), (.3, .92), (.08, .7), (.03, .02)], 18, dau=False)
        k.vanh("#a88a52", 0, .6, 0, 1.04, .06, canh=18, ngang=5)
    with k.o("goc.go"):
        hop_nhe(k, "#8f7350", 0, .36, 0, 1.75, .06, .24, day=True)
        k.ong("#a5865a", [(-.7, .6, .5), (.9, .85, -.3)], .03, 5)
        hop_nhe(k, "#a5865a", 1.05, .88, -.42, .5, .04, .2, ry=.6, day=True)
    xong(k, ao=.7)


def luoi_ca():
    k = Khoi("luoi-ca-ls")
    with k.o("goc.vai"):
        for i in range(9):
            a = i * 2.4
            k.cau(("#3f6f6a", "#35617a", "#5f7f5c", "#7a6a48")[i % 4], math.cos(a) * .22 * i ** .6 * 1.3, .18, math.sin(a) * .2 * i ** .6, .55, .26, .42, muc=2, lech=.18)
        with k.tai(2.6, 0, 0):  # giàn phơi lưới
            us, vs = np.linspace(-1.5, 1.5, 8), np.linspace(0, 1, 4)
            P = np.array([[(u, 1.55 - v * 1.2 - .18 * math.cos(u * 2.1) * (1 - v), .3 * v * math.sin(u * 3) + .15 * v) for u in us] for v in vs])
            luoi(k, P, "#4b7a72")
    with k.o("goc.go"):
        for x in (1.05, 4.15):
            k.ong("#8f7350", [(x, 0, 0), (x, 1.7, 0)], .045, 5)
        k.ong("#8f7350", [(.95, 1.62, 0), (4.25, 1.62, 0)], .035, 5)
        hop_nhe(k, "#8a7454", -.2, .22, 1.25, .9, .42, .55, lech=.1)
    for i in range(14):
        a = i * 2.4
        k.cau(("#e07a2c", "#e9e4d6", "#e07a2c")[i % 3], math.cos(a) * .9, .32 + .1 * (i % 2), math.sin(a) * .62, .1, muc=1)
    xong(k, ao=.9)


# ----- Nhà chài cấp bốn -----
def nha(ten, w, d, h, kieu):
    k = Khoi(ten)
    with k.o("goc.be-tong"):
        hop_nhe(k, "#9a958a", 0, 0, .9, w + .3, .6, d + 2.2)
        hop_nhe(k, "#aaa598", 0, .08, d / 2 + 2.25, 2, .3, .5)
    y0 = .3
    with k.o("tuong.voi"):
        hop_nhe(k, "#ffffff", 0, y0 + h / 2, 0, w, h, d)
    with k.o("goc.voi"):
        hop_nhe(k, "#8d8577", 0, y0 + .3, 0, w + .05, .6, d + .05)
        for s in (1, -1):
            hop_nhe(k, "#ece7da", s * (w / 2 - .12), y0 + h / 2, d / 2 + .02, .3, h, .1)
    m = "#4f7a86" if kieu == "ton" else "#7b5236" if kieu == "ngoi" else "#4f7a5a"
    cua(k, 0, y0, d / 2 + .03, 1.5, 2.15, c=m)
    for s in (1, -1):
        cua_so(k, s * w * .32, y0 + 1.55, d / 2 + .03, 1.0, 1.1, c=m)
        cua_so(k, s * (w / 2 + .03), y0 + 1.55, 0, 1.0, 1.1, s * math.pi / 2, c=m)
    cua_so(k, 0, y0 + 1.6, -d / 2 - .03, 1.0, .9, math.pi, c=m)
    if kieu == "ngoi":
        mai_doc(k, "#a2573d", 0, y0 + h, 0, w, d, 1.75, nho=.45, o="goc.ngoi", hoi="tuong.voi", c2="#8a6a55")
        hien = ("goc.ngoi", "#97513a")
    elif kieu == "ton":
        mai_doc(k, "#5d86a0", 0, y0 + h, 0, w, d, 1.15, nho=.5, o="goc.ton", hoi="tuong.voi", c2="#4a6b80")
        hien = ("goc.ton", "#7f9aa8")
    else:
        mai_doc(k, "#9a4a38", 0, y0 + h, 0, w, d, 1.3, nho=.4, o="goc.ton", hoi="tuong.voi", c2="#7b3a2c")
        hien = ("goc.ton", "#8c8c84")
        with k.o("goc.voi"):  # tường chắn mái có gờ
            hop_nhe(k, "#e6decb", 0, y0 + h + .35, d / 2 + .2, w + .2, .8, .16)
            hop_nhe(k, "#c9bfa6", 0, y0 + h + .8, d / 2 + .2, w + .4, .12, .3, day=True)
    with k.o(hien[0]):
        hop_nhe(k, hien[1], 0, y0 + h - .32, d / 2 + 1.0, w + .3, .06, 2.1, rx=.17, day=True, lech=.08)
    with k.o("goc.go" if kieu != "ton" else "goc.kim-loai"):
        for x in (-w / 2 + .15, -w / 6, w / 6, w / 2 - .15):
            hop_nhe(k, "#7a6650" if kieu != "ton" else "#a9adad", x, y0 + (h - .5) / 2, d / 2 + 1.85, .1, h - .5, .1)
    # đồ trước hiên
    if kieu != "ton":
        chum(k, w / 2 + .1, d / 2 + .7, .36, .8)
    with k.o("goc.kim-loai"):
        k.tru("#b9bdbe", -w / 2 - .55, 1.3 if kieu == "ton" else .7, -d * .2, .48, .48, 1.3, 10)
        if kieu == "ton":
            hop_nhe(k, "#7d8080", -w / 2 - .55, .3, -d * .2, .8, .7, .8)
    k.ong("#c8b48a", [(-w / 2 + .2, 2.0, d / 2 + 1.8), (0, 1.86, d / 2 + 1.8), (w / 2 - .2, 2.0, d / 2 + 1.8)], .012, 3)
    with k.o("goc.vai"):
        for i, c in enumerate(("#c9675a", "#e3ddcf", "#5f86a8", "#d8b25a")[: 3 if kieu == "ton" else 2]):
            hop_nhe(k, c, w * (.22 + i * .09), 1.55, d / 2 + 1.8, .42, .68, .03, tren=(1.15, 1))
    xong(k, ao=1.4)


don_canh()
for f in (bo_da, luong_toi, lan_toi, voi_tuoi, cong_to_vo, da_bazan, chua_hang, cay_bang, hai_dang, cot_co, tuong_dai, dinh, cau_cang, ke, bo_ke, thung_chai, luoi_ca):
    f()
for xa in (False, True):
    tau_ca("tau-ca-ls" + "-xa" * xa, 15, 4.3, True, xa)
    tau_ca("ghe-ca-ls" + "-xa" * xa, 10, 3.1, False, xa)
nha("nha-ls-a", 7.2, 5.6, 2.9, "ngoi")
nha("nha-ls-b", 6.6, 5.4, 2.8, "ton")
nha("nha-ls-c", 7.8, 6.0, 3.0, "bang")
xuat_nhom("ly-son", {})
