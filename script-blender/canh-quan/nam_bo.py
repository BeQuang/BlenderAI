"""Buôn Ma Thuột, Cần Thơ, Phú Quốc, Vũng Tàu, Hoà Lạc và đảo thể thao.

Chạy:  python3 script-blender/canh-quan/nam_bo.py [--nhanh]
Mỗi hàm nhận `xa`: True thì dựng bản nhìn xa, chỉ giữ khối lớn.
"""
from chung import *
import thu_vien

R = np.random.default_rng(3010)
PI = math.pi
TRANH, TRANH2, GO, GO2, GO3 = "#9c8456", "#7a6540", "#6e4f35", "#4f3826", "#93704a"
VOI, TRANG, NGOI, XI = "#efe6d2", "#f3f0e8", "#a4573a", "#a8a398"


# ----- đồ nghề -----
def khoi(ten, xa):
    return Khoi(ten + "-xa" * xa)


def het(k, xa, ao=1.8, tia=8, dam=.6):
    k.xong(ao=ao, dam=dam * (.8 if xa else 1), tia=6 if xa else tia)


def luoi(k, P, c, kin=False, lech=0):
    m, n = P.shape[:2]
    C = c if isinstance(c, str) else np.asarray(c).reshape(-1, 3)
    k.them(P.reshape(-1, 3), [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(m - 1) for j in range(n if kin else n - 1)], C, lech=lech)


def thap(k, c, ds, x=0, z=0, day=False, nap=True):
    """Khối tiết diện chữ nhật đổi dần. ds: [(y, nửa rộng, nửa sâu)] từ dưới lên; c một màu hoặc danh sách màu từng tầng."""
    V = [v for y, a, b in ds for v in ((x - a, y, z + b), (x + a, y, z + b), (x + a, y, z - b), (x - a, y, z - b))]
    C = c if isinstance(c, str) else np.repeat([mau(q) for q in c], 4, 0)
    F = [[4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j] for i in range(len(ds) - 1) for j in range(4)]
    n = len(V)
    k.them(V, F + ([[n - 4, n - 3, n - 2, n - 1]] if nap else []) + ([[3, 2, 1, 0]] if day else []), C)


def mai_la(k, w, d, h, y, noc, nho=.6, x=0, z=0, lop=4, c=TRANH, c2=TRANH2, vong=.12):
    """Mái tranh bốn dốc nhiều lớp chồng, mép xơ."""
    A, B = w / 2 + nho, d / 2 + nho
    f = lambda u: (A * (1 - u) + noc / 2 * u, B * (1 - u) + .05 * u, y - .3 + (h + .3) * (u + vong * math.sin(u * PI)))
    with k.o("goc.tranh"):
        for t in range(lop):
            a, b = f(t / lop), f(min(1, (t + 1.08) / lop))
            thap(k, [mau(c2) * .8, mau(c) * R.uniform(.92, 1.08)], [(a[2], a[0] + .06, a[1] + .06), (b[2], b[0], b[1])], x, z, nap=False)
        thap(k, "#3a2f20", [(y - .12, noc / 2, .1), (y - .3, A, B)], x, z, nap=False)
        k.ong(c2, [(x - noc / 2 - .15, y + h, z), (x + noc / 2 + .15, y + h, z)], .17, 6)


def tang_da(k, c, x, y, z, r, det=.7, lech=.18, muc=1):
    P, F = thu_vien._cau(muc)
    q = np.sign(P) * np.abs(P) ** .72 * R.uniform(.8, 1.2, (len(P), 1)) * R.uniform(.75, 1.25, 3) * r * (1, det, 1)
    q = (xoay(R.uniform(-.25, .25), R.uniform(0, TAU), 0) @ q.T).T
    k.them(q + (x, y, z), F, mau(c) * np.clip(.75 + q[:, 1] / (r * det) * .28, .5, 1.1)[:, None], lech=lech)


def kinh(k, x, y, z, w, h, ry=0, sang=.45, c=None):
    with k.o("den.kinh" if R.random() < sang else "goc.kinh"):
        tam(k, c or ("#4f6a78", "#5c7a88", "#43606e")[R.integers(3)], x, y, z, w, h, ry)


def vom(k, x, y, z, w, h, ry=0, c="#33434a", vien=TRANG, o="goc.kinh", day=.16, n=8):
    """Ô cửa vòm: gốc ở giữa chân, có gờ viền nổi. n: số đoạn cung."""
    r = w / 2
    with k.tai(x, y, z, ry=ry):
        D = [(r, 0)] + [(r * math.cos(a), h - r + r * math.sin(a)) for a in np.linspace(0, PI, n + 1)] + [(-r, 0)]
        with k.o(o):
            k.them([(a, b, .02) for a, b in D], [list(range(len(D)))], c)
        if vien:
            q = 1 + day / r
            N = [(a * q, (b if i in (0, len(D) - 1) else (h - r) + (b - h + r) * q)) for i, (a, b) in enumerate(D)]
            L = len(D)
            V = [(a, b, .02) for a, b in D] + [(a, b, .1) for a, b in D] + [(a, b, .1) for a, b in N] + [(a, b, 0) for a, b in N]
            with k.o("goc.voi"):
                k.them(V, [[t * L + i, t * L + i + 1, t * L + L + i + 1, t * L + L + i][::-1] for t in range(3) for i in range(L - 1)], vien)


def cua(k, x, y, z, w, h, ry=0, c="#5d4633"):
    with k.tai(x, y, z, ry=ry), k.o("goc.go"):
        hop_nhe(k, mau(c) * .65, 0, h / 2, 0, w + .18, h + .1, .1)
        for s in (-1, 1):
            hop_nhe(k, c, s * w / 4, h / 2 - .02, .05, w / 2 - .06, h - .08, .06, lech=.08)


def cua_so(k, x, y, z, w, h, ry=0, c="#6b5540", song=True):
    with k.tai(x, y, z, ry=ry):
        with k.o("goc.go"):
            hop_nhe(k, c, 0, 0, 0, w + .18, h + .18, .07)
        kinh(k, 0, 0, .045, w, h, 0, .7)
        if song:
            with k.o("goc.go"):
                hop_nhe(k, c, 0, 0, .05, .06, h, .03)


def mai4(k, c, x, y, z, w, d, h, noc=None, nho=.6, o="goc.ngoi", bo="#7d4a36", up=0.0, xa=False):
    """Mái bốn dốc phẳng, bờ nóc và bờ dải nổi."""
    noc = max(.2, abs(w - d)) if noc is None else noc
    A, B, n = w / 2 + nho, d / 2 + nho, noc / 2
    with k.tai(x, y, z):
        E = [(-A, up, B), (A, up, B), (A, up, -B), (-A, up, -B)]
        N = [(-n, h, 0), (n, h, 0)] if w >= d else [(0, h, n), (0, h, -n)]
        M = [(0, 0, B), (A, 0, 0), (0, 0, -B), (-A, 0, 0)]
        with k.o(o):
            for i in range(4):
                a, b = E[i], E[(i + 1) % 4]
                if w >= d:
                    t = [N[1], N[0]] if i == 0 else [N[0], N[1]] if i == 2 else [N[1 if i == 1 else 0]]
                else:
                    t = [N[1], N[0]] if i == 1 else [N[0], N[1]] if i == 3 else [N[0 if i == 0 else 1]]
                V = [a, M[i], b, *t]
                k.them(V, [list(range(len(V)))] if not up else ([[0, 1, len(V) - 1], [1, 2, 3]] + ([[1, 3, 4]] if len(V) == 5 else [])), np.array([mau(c) * .85] * 3 + [mau(c) * 1.08] * len(t)), lech=.04)
            thap(k, "#4a3a30", [(-.02, max(.1, A - .8), max(.1, B - .8)), (-.16, A, B), (up * .4, A, B)], nap=False)
        if not xa:
            with k.o("goc.voi"):
                hop_nhe(k, bo, 0, h + .08, 0, noc + .3 if w >= d else .26, .26, .26 if w >= d else noc + .3)
                for i, e in enumerate(E):
                    q = N[0 if e[0] < 0 else 1] if w >= d else N[0 if e[2] > 0 else 1]
                    k.ong(bo, [(e[0], e[1] + .06, e[2]), (q[0], q[1] + .06, q[2])], .12, 4)


def lan_can(k, P, h=.95, c="#d9d2c2", o="goc.voi", buoc=1.2, r=.05):
    """Lan can theo đường gấp khúc P[(x, y, z)]."""
    with k.o(o):
        for a, b in zip(P[:-1], P[1:]):
            a, b = np.array(a, float), np.array(b, float)
            for t in (h, h * .5):
                k.ong(c, [a + (0, t, 0), b + (0, t, 0)], r, 4)
            for i in range(max(1, round(np.linalg.norm(b - a) / buoc))):
                p = a + (b - a) * i / max(1, round(np.linalg.norm(b - a) / buoc))
                hop_nhe(k, c, p[0], p[1] + h / 2, p[2], r * 2, h, r * 2)


def bac(k, c, x, y, z, w, n, cao=.17, sau=.32, ry=0, o="goc.da"):
    """Bậc thềm đi xuống theo +z, bậc trên cùng ở z=0, cao độ y."""
    with k.tai(x, y, z, ry=ry), k.o(o):
        for i in range(n):
            t = cao * (n - i)
            hop_nhe(k, c, 0, -cao * n + t / 2, (i + .5) * sau, w, t, sau, lech=.04)


def nguoi_tuong(k, c, x, y, z, s=1.0, o="goc.da"):
    with k.tai(x, y, z, s=s), k.o(o):
        k.tien(c, [(0, .34, .28), (.5, .27, .22), (.95, .2, .15), (1.3, .25, .16), (1.48, .1, .1), (1.55, .08, .08)], 9)
        k.cau(c, 0, 1.68, 0, .13, .16, .14, 1)


# ===== BUÔN MA THUỘT =====
HOA = ("#8e3326", "#e0d3b0", "#2e2a27")


def nha_rong(xa):
    k = khoi("bmt-nha-rong", xa)
    if not xa:
        with k.o("goc.go"):
            for x in (-4.4, -2.2, 0, 2.2, 4.4):
                for z in (-2.7, 2.7):
                    k.tru(GO2, x, 1.2, z, .2, .24, 2.4, 7, lech=.1)
        with k.o("goc.go"):
            hop_nhe(k, GO3, 0, 2.45, .5, 10.6, .22, 7.4, day=True)
            for x in np.linspace(-4.9, 4.9, 8):
                hop_nhe(k, GO2, x, 2.28, .5, .14, .16, 7.6, day=True)
    else:
        thap(k, GO2, [(0, 4.6, 2.8), (2.3, 4.6, 2.8)], nap=False)
        with k.o("goc.go"):
            hop_nhe(k, GO3, 0, 2.45, .5, 10.6, .22, 7.4, day=True)
    with k.o("goc.tranh"):  # vách phên hơi ngả ra ngoài
        thap(k, "#a78a5a", [(2.55, 4.5, 2.5), (5.0, 4.8, 2.75)], nap=False)
    with k.o("goc.go"):
        hop_nhe(k, "#241a14", 0, 3.6, 2.68, 1.7, 2.1, .12, rx=.1)
        for x in (-3.1, 3.1):
            hop_nhe(k, "#241a14", x, 3.8, 2.7, 1.2, .9, .1, rx=.1)
        if not xa:
            for x in np.linspace(-4.55, 4.55, 9):
                hop_nhe(k, GO2, x, 3.8, 2.68, .12, 2.5, .12, rx=.1)
            for i in range(24):
                hop_nhe(k, HOA[i % 3], -4.6 + i * .4, 4.72, 2.83, .3, .26, .05)
    # mái lưỡi rìu: hai mặt lớn phồng nhẹ, hai đầu thắt giữa rồi xoè lên nóc
    f = lambda u: (4.55 + 10 * u, 5.75 - 1.15 * math.sin(PI * min(1, u * .8)) ** .9 - .2 * u, 4.15 * (1 - u) ** .72 + .07)
    n = 5 if xa else 12
    with k.o("goc.tranh"):
        for t in range(n):
            a, b = f(t / n), f(min(1, (t + 1.1) / n))
            s = R.uniform(.93, 1.07)
            thap(k, [mau(TRANH2) * .82 * s, mau(TRANH) * s], [(a[0], a[1] + .05, a[2] + .07), b], nap=False)
        thap(k, "#33281b", [(4.95, 4.0, 2.0), (4.5, 5.8, 4.2)], nap=False)
    with k.o("goc.tranh"):  # dải hoa văn đan trên hai mặt mái
        for s in ((1,) if xa else (1, -1)):
            for u in (.2, .82):
                y, X, Z = f(u)
                y2, _, Z2 = f(u + .06)
                if xa:
                    k.them([(-X * .9, y, Z + .12), (X * .9, y, Z + .12), (X * .9, y2, Z2 + .12), (-X * .9, y2, Z2 + .12)], [[0, 1, 2, 3]], HOA[0])
                    continue
                m = 14
                for i in range(m):
                    a, b = -X * .92 + 2 * X * .92 * i / m, -X * .92 + 2 * X * .92 * (i + 1) / m
                    c0 = (a + b) / 2
                    V = [(s * a, y, s * (Z + .1)), (s * b, y, s * (Z + .1)), (s * c0, y2, s * (Z2 + .1))]
                    k.them(V, [[0, 1, 2]], HOA[i % 2])
                    k.them([(s * a, y2, s * (Z2 + .1)), (s * c0 - s * .0, y2, s * (Z2 + .1)), (s * a, y, s * (Z + .1))], [[2, 1, 0]], HOA[1])
    with k.o("goc.go"):  # nóc: gờ chạm lỗ, hai đầu vút
        y, X, _ = f(1)
        k.ong(GO2, [(-X - .25, y, 0), (X + .25, y, 0)], .13, 5)
        if xa:
            hop_nhe(k, "#6a4a34", 0, y + .45, 0, 2 * X, .5, .06)
        else:
            hop_nhe(k, GO, 0, y + .75, 0, 2 * X - .1, .09, .08, day=True)
            for i in range(21):
                x = -X + .1 + i * (2 * X - .2) / 20
                hop_nhe(k, HOA[i % 3] if i % 2 else GO, x, y + .42, 0, .1, .7, .06, rz=.5 * (-1) ** i, day=True)
            for i in range(11):
                x = -X + .1 + i * (2 * X - .2) / 10
                k.them([(x - .16, y + .8, .03), (x + .16, y + .8, .03), (x, y + 1.3 + .25 * abs(i - 5) / 5, 0), (x + .16, y + .8, -.03), (x - .16, y + .8, -.03)], [[0, 1, 2], [3, 4, 2]], HOA[0] if i % 2 else GO3)
        for s in (1, -1):
            k.ong(GO2, [(s * X, y - .1, 0), (s * (X + .5), y + .7, 0), (s * (X + .55), y + 1.7, 0)], [.12, .09, .03], 5)
    # sàn trước và cầu thang đẽo từ thân cây
    with k.o("goc.go"):
        hop_nhe(k, GO3, 0, 2.2, 4.6, 4.2, .16, 1.6, day=True)
        if not xa:
            for x in (-1.9, 1.9):
                k.tru(GO2, x, 1.05, 5.2, .12, .14, 2.1, 6)
            for x in (-1.0, 1.0):
                with k.tai(x, 0, 5.4):
                    k.ong(GO, [(0, 0, 1.75), (0, 2.65, 0)], .19, 6)
                    for i in range(7):
                        t = (i + .6) / 7.6
                        hop_nhe(k, GO3, 0, 2.45 * t + .1, 1.75 * (1 - t) + .13, .4, .07, .22, day=True)
                    k.cau(GO, 0, 2.75, -.05, .2, .2, .2, 1)
            lan_can(k, [(-5.2, 2.55, 4.1), (-2.1, 2.55, 4.1)], .8, GO, "goc.go", 1)
            lan_can(k, [(2.1, 2.55, 4.1), (5.2, 2.55, 4.1)], .8, GO, "goc.go", 1)
        else:
            hop_nhe(k, GO, 0, 1.2, 6.2, 2.4, .2, 3.2, rx=.95)
    het(k, xa)


def nha_dai(xa):
    k = khoi("bmt-nha-dai", xa)
    with k.o("goc.go"):
        if xa:
            hop_nhe(k, GO2, 0, .7, 0, 16.4, 1.4, 3.4)
        else:
            for x in np.linspace(-8.2, 8.2, 8):
                for z in (-1.75, 1.75):
                    k.tru(GO2, x, .8, z, .13, .16, 1.6, 6, lech=.1)
        hop_nhe(k, GO3, .6, 1.6, 0, 19.2, .16, 4.6, day=True)
    with k.o("goc.go"):  # vách ván ngả ra ngoài
        thap(k, "#86643f", [(1.68, 8.2, 1.85), (3.6, 8.2, 2.2)], nap=False)
    for s in (1, -1):
        for i in range(5):
            x = -6.6 + i * 3.3
            if xa:
                kinh(k, x, 2.75, s * 2.1, 1, .8, 0 if s > 0 else PI)
            else:
                with k.tai(x, 2.75, s * 2.06, ry=0 if s > 0 else PI, rx=0):
                    cua_so(k, 0, 0, .03, .9, .75, c=GO2)
        if not xa:
            with k.o("goc.go"):
                for x in np.linspace(-8.2, 8.2, 11):
                    hop_nhe(k, GO2, x, 2.64, s * 2.06, .1, 1.96, .1, rx=s * .18)
                hop_nhe(k, GO2, 0, 2.15, s * 1.98, 16.5, .1, .1)
    # mái tranh hai dốc, đầu hồi nhô ra hình thang ngược như mũi thuyền
    n = 2 if xa else 5
    with k.o("goc.tranh"):
        for s in (1, -1):
            for t in range(n):
                a, b = t / n, min(1, (t + 1.12) / n)
                V = [((9.0 + 1.0 * u) * q, 3.25 + 2.9 * (u + .06 * math.sin(u * PI)) + (.07 if u == a else 0), s * (2.95 * (1 - u) + .03)) for u in (a, b) for q in ((-s, s))]
                k.them(V, [[0, 1, 3, 2]], np.array([mau(TRANH2) * .85] * 2 + [mau(TRANH)] * 2), lech=.07)
            V = [(9.0 * q, 3.15, s * 2.95) for q in (-s, s)] + [(10 * q, 6.0, 0) for q in (-s, s)]
            k.them(V, [[2, 3, 1, 0]], "#3a2f20")
            k.them([(-9 * s, 3.12, s * 2.95), (9 * s, 3.12, s * 2.95), (9 * s, 3.32, s * 2.96), (-9 * s, 3.32, s * 2.96)], [[0, 1, 2, 3]], TRANH2)
        k.ong(TRANH2, [(-10.05, 6.18, 0), (10.05, 6.18, 0)], .15, 5)
        for s in (1, -1):
            k.them([(s * 8.22, 3.5, s * 2.2), (s * 8.22, 3.5, -s * 2.2), (s * 8.3, 5.9, 0)], [[0, 1, 2]], "#8a7046")
    if not xa:
        with k.o("goc.go"):
            for s in (1, -1):
                for q in (1, -1):
                    k.ong(GO2, [(s * 9.0, 3.2, q * 2.95), (s * 10.05, 6.2, 0), (s * 10.25, 6.8, -q * .4)], .07, 5)
                cua(k, s * 8.24, 1.7, 0, 1.0, 1.7, s * PI / 2, GO)
            for z in (-1, 1):  # cầu thang đực và cái, đẽo từ thân gỗ
                w = .34 if z > 0 else .5
                k.ong(GO, [(11.35, 0, z), (10.1, 2.25, z)], [.2, .24], 6)
                for i in range(6):
                    t = (i + .7) / 7
                    hop_nhe(k, GO3, 11.35 - 1.2 * t + .13, 2.0 * t + .06, z, .2, .07, w + .1, day=True)
                k.cau(GO, 10.05, 2.35, z, .26, .16, .2, 1)
            for x in (9.0, 9.9):  # ché rượu trên sàn trước
                k.tien("#5a3a2a", [(1.7, .14), (1.95, .24), (2.2, .2), (2.35, .11)], 8, tam=(x, -1.9))
    else:
        with k.o("goc.go"):
            hop_nhe(k, GO, 10.7, 1.1, 0, .3, 2.6, 2.4, rz=.5)
    het(k, xa, 1.4)


def nha_mo(xa):
    k = khoi("bmt-nha-mo", xa)
    with k.o("goc.dat"):
        hop_nhe(k, "#8a5a3c", 0, .12, 0, 3.6, .24, 2.8)
    with k.o("goc.go"):
        for x in (-1.6, 1.6):
            for z in (-1.1, 1.1):
                k.tru(GO2, x, 1, z, .1, .12, 2, 6)
    n = 2 if xa else 5
    with k.o("goc.tranh"):
        for t in range(n):
            a, b = t / n, min(1, (t + 1.1) / n)
            thap(k, [mau(TRANH2) * .85, mau(TRANH)], [(1.7 + 3 * a, 2.15 - .5 * a, 1.6 * (1 - a) + .1), (1.7 + 3 * b, 2.15 - .5 * b, 1.6 * (1 - b) + .05)], nap=False)
    with k.o("goc.go"):
        if not xa:
            for i in range(9):  # hoa văn trên nóc
                hop_nhe(k, HOA[i % 3], -1.5 + i * .375, 4.95, 0, .18, .55, .07, day=True)
            for s in (1, -1):
                for i in range(9):
                    hop_nhe(k, HOA[i % 3], -1.7 + i * .42, 2.2, s * 1.52, .3, .28, .04, rx=-s * .5, day=True)
        # hàng rào cọc đẽo
        for i in range(8 if xa else 22):
            m = 8 if xa else 22
            t = i / m * 4
            a, b = [(-1, 1), (1, 1), (1, -1), (-1, -1)][int(t)], [(1, 1), (1, -1), (-1, -1), (-1, 1)][int(t)]
            q = t % 1
            hop_nhe(k, GO, (a[0] + (b[0] - a[0]) * q) * 3, .55, (a[1] + (b[1] - a[1]) * q) * 2.5, .14, 1.1, .14, lech=.12)
    for j, (x, z, ry) in enumerate(((-3.1, 2.6, -.5), (3.1, 2.6, .5), (-3.1, -2.6, -2.6), (3.1, -2.6, 2.6), (0, 3, 0), (-3.4, 0, -1.6), (3.4, 0, 1.6))):
        c = ("#7d6248", "#6a5340", "#8b7052")[j % 3]
        with k.tai(x, 0, z, ry=ry, s=R.uniform(.95, 1.2)), k.o("goc.go"):  # tượng ngồi ôm mặt
            if xa:
                k.tien(c, [(0, .26), (.9, .24), (1.5, .2), (1.9, .1)], 5)
                continue
            k.tien(c, [(0, .27), (.62, .25), (.66, .3), (.74, .3)], 8)
            k.tien(c, [(.74, .2, .16), (1.2, .23, .17), (1.36, .1, .1)], 8)
            k.cau(c, 0, 1.55, .04, .17, .23, .18, 1)
            hop_nhe(k, mau(c) * .5, 0, 1.6, .2, .22, .05, .05)
            hop_nhe(k, c, 0, 1.52, .22, .05, .14, .06)
            for s in (1, -1):
                k.ong(c, [(s * .14, .78, .1), (s * .2, 1.12, .38), (s * .18, .7, .42)], [.09, .08, .07], 5)
                k.ong(c, [(s * .24, 1.24, 0), (s * .24, 1.1, .36), (s * .12, 1.44, .2)], [.07, .06, .05], 5)
    het(k, xa, 1.2)


def gian_chieng():
    k = Khoi("bmt-gian-chieng")
    with k.o("goc.go"):
        for s in (1, -1):
            k.ong(GO2, [(s * 2.9, 0, .5), (s * 2.55, 2.75, 0)], .09, 6).ong(GO2, [(s * 2.9, 0, -.5), (s * 2.55, 2.75, 0)], .09, 6)
        k.ong(GO, [(-3.1, 2.62, 0), (3.1, 2.62, 0)], .11, 7)
    for i, r in enumerate((.62, .53, .46, .4, .34)):
        x = -1.95 + i * 1.0
        with k.o("goc.go"):
            for s in (1, -1):
                k.ong("#a08c66", [(x + s * r * .5, 2.62, 0), (x + s * r * .5, 2.2 - r * .2, 0)], .018, 3)
        with k.tai(x, 1.95 - r * .75, 0, rx=PI / 2), k.o("goc.kim-loai"):
            k.tien("#a07a3c", [(-.08, r), (.05, r), (.08, r * .88), (.06, r * .36), (.15, r * .26), (.17, .01)], 16, dau=False)
            k.tien("#6b5530", [(-.06, .01), (-.055, r * .98)], 16, dau=False)
    with k.o("goc.dat"):
        for i, (x, z) in enumerate(((-1.4, -.9), (-.7, -1), (0, -.92), (.7, -1.02), (1.4, -.9))):  # ché rượu cần
            k.tien(("#5b3b2b", "#6d4a32", "#4a3a34")[i % 3], [(0, .17), (.3, .31), (.55, .27), (.72, .14), (.8, .17)], 9, tam=(x, z))
            k.ong("#b79a5c", [(x, .75, z), (x + .15, 1.25, z + .15), (x + .4, 1.4, z + .3)], .014, 3)
    k.xong(ao=.9, dam=.5, tia=8)


def ca_phe():
    """Luống cà phê 6,2 m: bốn bụi xum xuê, quả chín đỏ; lặp hàng nghìn lần nên dưới 160 tam giác."""
    k = Khoi("bmt-ca-phe")
    for i in range(4):
        x, z, n = -2.33 + i * 1.55, R.uniform(-.08, .08), 5
        V, C = [], []
        for y, r, c in ((.05, .6, "#2a4224"), (.6, .98, "#3b6530"), (1.12, .62, "#547f3c")):
            for j in range(n):
                a = j * TAU / n + i + y
                q = r * R.uniform(.72, 1.2)
                V.append((x + math.sin(a) * q, y + R.uniform(-.17, .17), z + math.cos(a) * q * .85))
                C.append(mau(c) * R.uniform(.85, 1.15))
        V.append((x + R.uniform(-.2, .2), R.uniform(1.42, 1.85), z)); C.append(mau("#7a9c50"))
        F = [[t * n + j, t * n + (j + 1) % n, t * n + n + (j + 1) % n, t * n + n + j] for t in range(2) for j in range(n)] + [[2 * n + j, 2 * n + (j + 1) % n, 3 * n] for j in range(n)]
        N = np.array(V) - (x, .3, z)
        with k.o("goc.vo-cay"):
            k.them(V, F, np.array(C), phap=N / np.linalg.norm(N, axis=1, keepdims=True))
        for j in range(14):
            a, y = j * 2.4 + i, .42 + (j % 5) * .17
            r = .9 if y < .8 else .78
            p, t, s = np.array([x + math.sin(a) * r, y, z + math.cos(a) * r * .9]), np.array([math.cos(a), 0, -math.sin(a)]), .085
            k.them([p - t * s, p + t * s, p + (0, s * 1.8, 0)], [[0, 1, 2]], ("#b3261e", "#c8402a", "#8f1d1a")[j % 3], phap=np.tile([math.sin(a), .5, math.cos(a)], (3, 1)))
    k.xong(dam=0, dat=False)


def bao_tang_cf(xa):
    """Bảo tàng cà phê: năm khối dài mái cong đất nung, dáng nhà dài vuốt hai đầu, so le quanh sân."""
    k = khoi("bmt-bao-tang-cf", xa)
    with k.o("goc.da"):
        hop_nhe(k, "#8d8378", 0, -.6, 0, 31, 1.8, 21)
        if not xa:
            bac(k, "#9d9388", 0, .3, 10.5, 9, 3, .17, .4)
    n, m = (5, 7) if xa else (9, 13)
    for x, z, L, B, H in ((-11.6, -1.2, 17, 5.4, 7.6), (-5.9, .2, 18.5, 5.0, 9.4), (0, -2.4, 15, 5.6, 7), (5.9, .2, 18.5, 5.0, 10.4), (11.6, -1.2, 17, 5.4, 8)):
        us, a = np.linspace(-1, 1, n), np.linspace(0, PI, m)
        # tiết diện vòm nhọn; nóc võng giữa, hai đầu vút lên và chồm ra
        P = np.array([[(x + math.cos(t) * B / 2 * (1 - .12 * abs(u) ** 3) * (1 if math.sin(t) < .45 else 1 - .1 * math.sin(t)),
                        .3 + (H * (.8 + .2 * u * u)) * math.sin(t) ** .72, z + u * L / 2 + (u * 1.7 * math.sin(t) ** 2)) for t in a] for u in us])
        C = np.array([[mau("#a65c3a") * (.72 + .36 * math.sin(t)) * (.94 + .12 * ((i + j) % 2)) for j, t in enumerate(a)] for i, _ in enumerate(us)])
        with k.o("goc.gach"):
            luoi(k, P[:, ::-1], C[:, ::-1])
        for s, i in ((1, -1), (-1, 0)):  # đầu hồi kính lùi vào trong, vành dày
            Q = P[i].copy()
            Q[:, 2] -= s * .9
            tam_ = np.array([x, .3, Q[0, 2]])
            V = np.concatenate([[tam_], Q])
            with k.o("den.kinh"):
                k.them(V, [[0, j + 1, j + 2] if s > 0 else [0, j + 2, j + 1] for j in range(m - 1)], "#4d5f63")
            T = P[i].copy()
            T[:, 0] = x + (T[:, 0] - x) * .86
            T[:, 1] = .3 + (T[:, 1] - .3) * .93
            with k.o("goc.be-tong"):
                g = np.stack([P[i], T, T - (0, 0, s * .95)])
                luoi(k, g if s < 0 else g[:, ::-1], "#7e4a33")
            if not xa:
                with k.o("goc.kim-loai"):
                    for q in (-.32, 0, .32):
                        hop_nhe(k, "#3a322c", x + q * B, .3 + H * .36, Q[0, 2] + s * .3 + (s * .5), .1, H * .72, .1)
                    hop_nhe(k, "#3a322c", x, 3.1, Q[0, 2] + s * .8, B * .82, .14, .12)
        if not xa:  # khe lấy sáng dọc sườn và gân mái
            for s in (1, -1):
                for j in range(5):
                    kinh(k, x + s * (B / 2 + .03), 1.3, z - L * .32 + j * L * .16, 1.1, .7, s * PI / 2, 1)
    with k.o("goc.dat"):
        for x in (-8.8, 8.8) if xa else (-8.8, -2.9, 2.9, 8.8):
            k.tien("#7b4a34", [(.3, .5), (.8, .8), (1.3, .72), (1.6, .5)], 9, tam=(x, 9.4))
    with k.o("goc.vo-cay"):
        for x in (-8.8, 8.8) if xa else (-8.8, -2.9, 2.9, 8.8):
            tang_da(k, "#4c7a3a", x, 2.0, 9.4, .75, .85)
    if not xa:
        with k.o("goc.kim-loai"):  # hạt cà phê lớn đặt giữa sân
            k.cau("#4a2c1e", 0, 1.5, 7.6, 1.25, .85, .8, 2, xoay_=(0, .5, .5))
            k.ong("#2a1810", [(-1.0, 1.35, 8.05), (-.4, 1.75, 8.38), (.3, 1.65, 8.42), (1.0, 2.05, 7.95)], .07, 5)
    het(k, xa, 2.6)


def dai_xe_tang(xa):
    """Đài chiến thắng ở ngã sáu: cột bê tông vòm, xe tăng khái quát trên bệ dốc."""
    k = khoi("bmt-dai-xe-tang", xa)
    with k.o("goc.da"):
        for r, y, c in ((4.4, .28, "#a79f92"), (3.8, .56, "#b4ac9e")):
            k.tien(c, [(-.8, r), (y, r)], 8 if xa else 20)
        hop_nhe(k, "#8f867a", 0, 1.5, .4, 3.4, 1.9, 5, tren=(.86, .8))
    with k.o("goc.be-tong"):  # hai cánh cột vút, chụm ở đỉnh
        for s in (1, -1):
            P = [(s * 2.5, .5, -1.9), (s * 2.35, 4, -1.9), (s * 1.9, 8, -1.9), (s * 1.0, 11, -1.9), (s * .35, 12.6, -1.9)]
            for a, b in zip(P[:-1], P[1:]):
                w, v = 1.5 - a[1] * .06, 1.5 - b[1] * .06
                V = [(q[0] + e * t / 2, q[1], q[2] + g * .4) for q, t in ((a, w), (b, v)) for e, g in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
                k.them(V, [[j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j] for j in range(4)] + [[4, 5, 6, 7]], "#d6cfc0")
        hop_nhe(k, "#c9c1b0", 0, 9.6, -1.9, 2.4, .5, .5, day=True)
    a = [PI / 2 + i * PI / 5 for i in range(10)]
    with k.o("goc.vai"):
        for m in (1, -1):
            V = [(m * math.cos(t) * (1.0 if i % 2 == 0 else .4), 11.6 + math.sin(t) * (1.0 if i % 2 == 0 else .4), -1.9 + m * .2) for i, t in enumerate(a)] + [(0, 11.6, -1.9 + m * .42)]
            k.them(V, [[10, i, (i + 1) % 10] for i in range(10)], "#d8ab30")
    with k.tai(0, 2.45, .5, rx=-.13), k.o("goc.kim-loai"):
        X = "#566047"
        hop_nhe(k, X, 0, .72, 0, 1.7, .5, 4.2, tren=(.95, .86), day=True)
        for s in (1, -1):
            if xa:
                hop_nhe(k, "#3c4036", s * 1.05, .42, 0, .5, .8, 4.3)
            else:
                D = [(-2.2, .45), (-1.75, .06), (1.75, .06), (2.2, .45), (1.95, .82), (-1.95, .82)]
                V = [(s * 1.05 + e * .26, y, z) for e in (1, -1) for z, y in D]
                k.them(V, [[5, 4, 3, 2, 1, 0], [6, 7, 8, 9, 10, 11]] + [[i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i] for i in range(6)], "#3c4036")
                for i in range(5):
                    with k.tai(s * 1.33, .36, -1.45 + i * .72, rz=PI / 2):
                        k.tien("#4e5742", [(-.04, .3), (.04, .3)], 9)
                hop_nhe(k, X, s * 1.05, .9, 0, .62, .06, 4.2, day=True)
        k.tien(X, [(.95, 1.0, 1.1), (1.5, .82, .9), (1.62, .5, .55)], 6 if xa else 12)
        k.ong("#4a5340", [(0, 1.25, .8), (0, 1.35, 3.6)], .09, 5 if xa else 7)
        if not xa:
            k.tien("#4a5340", [(1.55, .26), (1.75, .26)], 8, tam=(.3, -.2))
    if not xa:
        for i in range(8):
            t = i * TAU / 8 + .2
            with k.o("goc.vo-cay"):
                tang_da(k, ("#5d8a3e", "#b4553a", "#c99a3a")[i % 3], math.cos(t) * 3.3, .72, math.sin(t) * 3.3, .42)
    het(k, xa, 1.6)


def bazan_cot():
    k = Khoi("da-bazan-cot")
    with k.o("goc.bazan"):
        for i in range(15):
            a, d = i * 2.4, .66 * i ** .55
            x, z, r, h = math.cos(a) * d, math.sin(a) * d, R.uniform(.5, .66), R.uniform(1.5, 2.7) * (1 - d * .3) + .35
            nx, nz = R.uniform(-.14, .14, 2)
            V = [(x + math.sin(j * TAU / 6) * r + nx * y * .3, y + (math.sin(j * TAU / 6 + i) * .13 if y > 0 else 0), z + math.cos(j * TAU / 6) * r + nz * y * .3) for y in (-1.2, h) for j in range(6)]
            c = ("#625d57", "#56514c", "#6f6960")[i % 3]
            k.them([V[q] for j in range(6) for q in (j, (j + 1) % 6, 6 + (j + 1) % 6, 6 + j)], [[4 * j, 4 * j + 1, 4 * j + 2, 4 * j + 3] for j in range(6)], c, lech=.1)
            k.them(V[6:], [list(range(6))], "#6d7050" if i % 3 == 0 else "#6a645c", lech=.1)
        for i in range(4):
            a = i * 1.7 + .5
            tang_da(k, "#645f58", math.cos(a) * 2.4, .1, math.sin(a) * 2.4, R.uniform(.55, .95))
    k.xong(ao=1, dam=.6, tia=6)


def cau_treo(xa):
    """Cầu treo gỗ tre 39 m theo trục x: mặt cầu võng, cáp trên hai trụ gỗ."""
    k = khoi("bmt-cau-treo", xa)
    L, y = 39, lambda x: -1.15 * math.cos(x / L * PI)
    cap = lambda x: 1.1 + 3.9 * (x / (L / 2)) ** 2 if abs(x) < L / 2 else 5
    for s in (1, -1):
        with k.o("goc.go"):
            for z in (-1.15, 1.15):
                k.tru(GO2, s * L / 2, 2, z, .17, .24, 6.6, 6)
            for h in (2.6, 4.9):
                k.ong(GO, [(s * L / 2, h, -1.5), (s * L / 2, h, 1.5)], .12, 5)
        with k.o("goc.be-tong"):
            hop_nhe(k, "#8f897d", s * (L / 2 + .5), -.75, 0, 2.6, 1.7, 3)
        with k.o("goc.kim-loai"):
            for z in (-1.15, 1.15):
                k.ong("#4b4741", [(x, y(x) + cap(x), z) for x in np.linspace(0, s * L / 2, 5 if xa else 10)] + [(s * (L / 2 + 4), .1, z * 1.3)], .045, 3 if xa else 4)
    xs = np.linspace(-L / 2, L / 2, 14 if xa else 66)
    for i, (a, b) in enumerate(zip(xs[:-1], xs[1:])):
        with k.o("goc.go"):
            c = (a + b) / 2
            hop_nhe(k, GO3, c, y(c), 0, (b - a) * (1.02 if xa else .86), .07, 2.0, rz=math.atan2(y(b) - y(a), b - a), day=not xa, lech=.14)
    if not xa:
        for z in (-1.02, 1.02):
            with k.o("goc.go"):
                for h in (1.0,):
                    k.ong("#a08a5a", [(x, y(x) + h, z * 1.05) for x in np.linspace(-L / 2, L / 2, 16)], .045, 4)
            with k.o("goc.kim-loai"):
                for x in np.linspace(-L / 2 + 1, L / 2 - 1, 26):
                    k.ong("#6d675c", [(x, y(x), z), (x, y(x) + cap(x), z * 1.12)], .02, 3)
    het(k, xa, 1)


# ===== CẦN THƠ =====
def dua_nuoc(k, x, z, h=2.6, n=6):
    for i in range(n):
        a = i * TAU / n + R.uniform(-.3, .3)
        d = np.array([math.cos(a) * .55, 1.0, math.sin(a) * .55])
        k.la("#4d7434", (x, -.2, z), d, h * R.uniform(.8, 1.1), .55, "#7f9a4c", .3, dot=3, len_=(-d[0], .3, -d[2]))


def nha_la(xa):
    k = khoi("ct-nha-la", xa)
    with k.o("goc.go"):
        if not xa:
            for x in (-3.4, 0, 3.4):
                for z in (3.9, 1.4, -1.9):
                    k.tru(GO2, x, -.6, z, .09, .11, 2.6, 5, lech=.12)
        hop_nhe(k, GO3, 0, .7, 1, 8.4, .14, 7.4, day=True)
    with k.o("goc.tranh"):  # vách lá chằm nẹp tre
        hop_nhe(k, "#a08d5e", 0, 2.0, -.3, 7, 2.5, 4.6)
    mai_la(k, 7.2, 5.2, 2.35, 3.25, 3.6, .75, z=-.2, lop=2 if xa else 5, c="#94815a", c2="#6f5f40")
    if xa:
        with k.o("goc.tranh"):
            hop_nhe(k, "#8a7850", 0, 2.75, 3.3, 7.8, .1, 2.6, rx=.2, day=True)
        k.them([(-.6, .8, 2.04), (.6, .8, 2.04), (.6, 2.7, 2.04), (-.6, 2.7, 2.04)], [[0, 1, 2, 3]], "#33271d")
        return het(k, xa)
    with k.o("goc.go"):
        for x in (-3.45, -1.15, 1.15, 3.45):
            hop_nhe(k, "#b39a63", x, 2.0, 2.03, .09, 2.5, .06)
        for y in (1.35, 2.3):
            for s in (1, -1):
                hop_nhe(k, "#b39a63", 0, y, -.3 + s * 2.33, 7.05, .07, .05)
                hop_nhe(k, "#b39a63", s * 3.53, y, -.3, .05, .07, 4.6)
    cua(k, .1, .78, 2.06, 1.3, 2.0, c="#5a4632")
    cua_so(k, -2.3, 2.05, 2.05, 1.1, .9, c=GO)
    cua_so(k, 2.4, 2.05, 2.05, 1.1, .9, c=GO)
    cua_so(k, 0, 2.05, -2.64, 1.1, .9, PI, c=GO)
    with k.o("goc.tranh"):  # mái hiên và nắp cửa sổ chống lên
        hop_nhe(k, "#8a7850", 0, 2.72, 3.35, 7.9, .1, 2.5, rx=.2, day=True, lech=.05)
        for x in (-2.3, 2.4):
            hop_nhe(k, "#93805a", x, 2.55, 2.4, 1.25, .05, .85, rx=.5, day=True)
    with k.o("goc.go"):
        for x in (-3.7, -1.3, 1.3, 3.7):
            k.tru(GO, x, 1.6, 4.4, .06, .07, 1.75, 5)
    lan_can(k, [(-4.1, .78, .5), (-4.1, .78, 4.55), (-1.3, .78, 4.55)], .75, "#a08a5a", "goc.go", 1.1, .035)
    lan_can(k, [(1.3, .78, 4.55), (4.1, .78, 4.55)], .75, "#a08a5a", "goc.go", 1.1, .035)
    with k.o("goc.go"):  # bến nước: thang xuống
        for s in (1, -1):
            k.ong(GO, [(s * .7, .75, 4.6), (s * .7, -1.6, 6.3)], .06, 4)
        for i in range(6):
            hop_nhe(k, GO3, 0, .55 - i * .38, 4.76 + i * .275, 1.4, .06, .28, day=True)
    with k.o("goc.dat"):
        for x, z, r in ((3.6, 2.6, .4), (3.55, 3.45, .34), (-3.7, 2.6, .42)):
            k.tien("#7a4c35", [(.77, r * .6), (1.1, r), (1.5, r * .95), (1.72, r * .7), (1.72, r * .55), (1.6, r * .5)], 9, dau=False, tam=(x, z), lech=.12)
            k.tien("#3f5358", [(1.6, r * .55), (1.61, .01)], 9, dau=False, tam=(x, z))
    with k.o("goc.vai"):  # đồ phơi
        k.ong("#a9a08c", [(-3.7, 2.35, 4.4), (-1.3, 2.35, 4.4)], .015, 3)
        for i, c in enumerate(("#8f5a5f", "#d8d0be", "#54707e")):
            hop_nhe(k, c, -3.2 + i * .65, 1.95, 4.42, .5, .75, .03, day=True)
    het(k, xa, 1.3)


def lo_gach(xa):
    """Lò gạch Sa Đéc: thân tròn hình trứng nhọn, gạch rêu, cửa lò vòm, gạch mộc phơi bên cạnh."""
    k = khoi("ct-lo-gach", xa)
    ds = [(0, 3.45), (.8, 3.6), (1.9, 3.55), (3.2, 3.2), (4.5, 2.65), (5.7, 1.95), (6.7, 1.3), (7.4, .85), (8.0, .75)]
    ds = ds[::2] if xa else ds
    n = 10 if xa else 24
    a = np.linspace(0, TAU, n, endpoint=False)
    P = np.array([[(math.sin(t) * r, y, math.cos(t) * r) for t in a] for y, r in ds])
    C = np.array([[mau("#9c5a40") * R.uniform(.8, 1.12) * (.8 if y < .5 else 1) if R.random() > (.22 if y < 3 else .1) else mau("#6f6a48") for t in a] for y, r in ds])
    with k.o("goc.gach"):
        luoi(k, P, C, kin=True)
        if not xa:
            for y, r in ((.45, 3.6), (4.45, 2.72), (7.95, .84)):
                k.vanh("#8a4f39", 0, y, 0, r, .1, canh=20, ngang=4)
    k.tien("#1c1613", [(7.7, .7), (7.71, .01)], 8 if xa else 14, dau=False)
    for ry in (0, PI):
        with k.tai(0, 0, 0, ry=ry):
            with k.o("goc.gach"):
                hop_nhe(k, "#96543b", 0, 1.35, 3.3, 2.5, 2.7, 1.1, tren=(.8, .8))
            vom(k, 0, 0, 3.86, 1.25, 2.1, c="#1b1411", vien=None if xa else "#a9684c", o="goc")
    with k.o("goc.gach"):  # gạch xếp hàng phơi
        for i in range(1 if xa else 4):
            for j in range(1 if xa else 4 - i):
                hop_nhe(k, "#b06a4a", 5.0 + (.6 if xa else i * .22), .5 + (0 if xa else i * .55 - .22), (0 if xa else -1.2 + j * .8 + i * .4), 1.4 - i * .3, 1.0 if xa else .52, 2.6 if xa else .72, lech=.16)
    if not xa:
        with k.o("goc.go"):
            for i in range(7):
                k.ong(GO, [(-4.9 + (i % 4) * .28, .16 + (i // 4) * .27, -1.1), (-4.9 + (i % 4) * .28, .16 + (i // 4) * .27, 1.1)], .13, 5, lech=.2)
    het(k, xa, 1.6)


def cau_khi():
    """Cầu khỉ 14 m: thân tre cong, tay vịn, chân chữ X. Mặt cầu: y = 1.4 + .9 cos(x / 14 * 3)."""
    k = Khoi("ct-cau-khi")
    y = lambda x: 1.4 + .9 * math.cos(x / 14 * 3)
    with k.o("goc.go"):
        for z, r in ((0, .11), (.14, .075), (-.14, .075)):
            k.ong("#a08a56", [(x, y(x) + (0 if z == 0 else -.02), z) for x in np.linspace(-7.3, 7.3, 12)], r, 6, lech=.1)
        for z, h in ((.42, 1.1),):
            k.ong("#b09a62", [(x, y(x) + h + .05 * math.sin(x * 2), z) for x in np.linspace(-7, 7, 10)], .045, 5)
        for x in (-5.4, -2.7, 0, 2.7, 5.4):
            k.ong("#7d6a42", [(x, y(x) + 1.25, .48), (x + .08, y(x) - .1, .1), (x + .15, -2.6, -.85)], .06, 5, lech=.15)
            k.ong("#7d6a42", [(x + .1, y(x) + .15, -.3), (x, -2.6, .95)], .06, 5, lech=.15)
            k.vanh("#c4b486", x + .06, y(x) + .02, 0, .2, .025, rz=PI / 2, canh=7, ngang=3)
    k.xong(ao=.8, dam=.45, tia=6)


def ben_ninh_kieu(xa):
    """Bến 38 x 13 m, mặt nước ở +z: kè đá, bậc xuống bến, lan can, tượng cô lái đò, bảng cổng."""
    k = khoi("ct-ninh-kieu", xa)
    W, D = 38, 13
    with k.o("goc.gach-san"):
        for a, b in ((-W / 2, -4), (4, W / 2)):
            hop_nhe(k, "#c2b6a4", (a + b) / 2, -1.3, 0, b - a, 3, D)
        hop_nhe(k, "#c2b6a4", 0, -1.3, -1.4, 8, 3, D - 2.8)
    with k.o("goc.da"):
        for s in (1, -1):
            hop_nhe(k, "#8c8579", s * (W / 4 + 2), -1.4, D / 2 + .5, W / 2 - 4, 2.7, 1.3, tren=(1, .3), lech=.05)
        for i in range(4 if xa else 9):
            m = 4 if xa else 9
            hop_nhe(k, "#a89f91", 0, .2 - (i + 1) * 2.9 / m - .6, 3.7 + (i + .5) * 3.4 / m, 8, 1.2, 3.4 / m)
    if not xa:
        with k.o("goc.gach-san"):
            for i in range(7):  # hoa văn sen lát nền
                a = i * TAU / 7
                k.them([(math.cos(a) * .5, .215, -1.6 + math.sin(a) * .5), (math.cos(a - .3) * 2.6, .215, -1.6 + math.sin(a - .3) * 2.6), (math.cos(a) * 3.8, .215, -1.6 + math.sin(a) * 3.8), (math.cos(a + .3) * 2.6, .215, -1.6 + math.sin(a + .3) * 2.6)], [[3, 2, 1, 0]], "#a8705c")
        for s in (1, -1):
            lan_can(k, [(s * 13.2, .2, D / 2 - .15), (s * (W / 2 - .15), .2, D / 2 - .15), (s * (W / 2 - .15), .2, -D / 2 + 1)], .95, "#d8d2c4", "goc.be-tong", 1.7, .06)
            lan_can(k, [(s * 4.1, .2, 3.8), (s * 4.1, .2, D / 2 - .15), (s * 8.4, .2, D / 2 - .15)], .95, "#d8d2c4", "goc.be-tong", 1.7, .06)
    with k.o("goc.da"):  # bệ và tượng cô lái đò
        thap(k, "#8b7f75", [(.2, 2.1, 1.7), (.6, 2.1, 1.7)], z=-1.6)
        thap(k, "#a39688", [(.6, 1.5, 1.15), (2.8, 1.3, .95), (3.0, 1.5, 1.15)], z=-1.6)
    B = "#6d6250"
    with k.tai(0, 3.0, -1.6), k.o("goc.kim-loai"):
        V = np.array([[(x, .1 + .55 * abs(x / 2.3) ** 3 + h, z * (1 - abs(x / 2.3) ** 2.4)) for z, h in ((-.5, .45), (-.3, .02), (.3, .02), (.5, .45))] for x in np.linspace(-2.3, 2.3, 5 if xa else 9)])
        luoi(k, V, B); luoi(k, V[::-1] + (0, .03, 0), "#4f473a")
        with k.tai(.7, .18, 0, ry=.35, s=1.55):
            m = 6 if xa else 11
            k.tien(B, [(0, .24, .2), (.5, .2, .17), (.92, .17, .13), (1.02, .2, .14), (1.3, .23, .14), (1.42, .08, .08), (1.5, .07, .07)], m)
            if not xa:
                k.cau(B, 0, 1.62, 0, .12, .15, .13, 1)
            k.tien(B, [(1.66, .36), (1.68, .36), (1.95, .02)], m)
            for s in (1, -1):
                k.ong(B, [(s * .2, 1.3, 0), (s * .3, 1.05, .16), (s * .1, 1.0 + s * .12, .38)], [.07, .06, .045], 4 if xa else 6)
            k.ong(B, [(-.35, 1.75, .36), (.1, 1.0, .4), (.75, -.25, .5)], .03, 5)
            hop_nhe(k, B, .85, -.42, .52, .16, .55, .04, rz=.5)
    for s in (1, -1):
        for x in (6.3, 16.2):  # đèn trụ búp sen và bồn cây
            with k.o("goc.kim-loai"):
                k.tien("#4b5a55", [(.2, .2), (.5, .1), (4.2, .07)], 5 if xa else 8, tam=(s * x, 4.6))
            with k.o("den"):
                k.tien("#f3e0c0", [(4.2, .1), (4.5, .3), (4.8, .24), (5.15, .02)], 6 if xa else 10, tam=(s * x, 4.6))
            with k.o("goc.be-tong"):
                x = 8 if x < 9 else 15
                hop_nhe(k, "#b7ab99", s * x, .45, -4, 3.6, .5, 1.5)
            with k.o("goc.vo-cay"):
                for q in ((0,) if xa else (-1.1, 0, 1.1)):
                    tang_da(k, ("#4f7b3c", "#6a8f45", "#b0574a")[int(q) % 3], s * x + q, .95, -4, .75 if xa else .55, .8)
        if not xa:
            with k.o("goc.da"):
                for x in (6.5, 11.5):
                    hop_nhe(k, "#b9b0a2", s * x, .62, 2.6, 1.8, .1, .5, day=True); hop_nhe(k, "#8d8579", s * x, .4, 2.6, 1.3, .4, .35)
    # cổng chào nhỏ phía đường
    with k.o("goc.be-tong"):
        for s in (1, -1):
            hop_nhe(k, "#d9cbb0", s * 4.6, 2.1, -5.8, .8, 4, .8)
            hop_nhe(k, "#9a5a42", s * 4.6, 4.2, -5.8, 1.1, .22, 1.1, day=True)
    with k.o("goc.ngoi"):
        mai4(k, NGOI, 0, 4.9, -5.8, 10.6, 1.4, .9, 9.6, .3, up=.25, xa=xa)
    with k.o("goc.go"):
        hop_nhe(k, "#7a3b2c", 0, 4.45, -5.8, 9.2, .8, .3, day=True)
    if not xa:
        for m in (0, PI):
            for i, w in enumerate((.42, .3, .42, .36, 0, .3, .42, .36, .42)):  # nét chữ cách điệu
                if w:
                    with k.tai(0, 0, -5.8, ry=m), k.o("den"):
                        hop_nhe(k, "#e8cf8e", -2.4 + i * .6, 4.45, .17, w, .42 if i % 2 else .3, .04)
    het(k, xa, 1.6)


def cau_sen(xa):
    """Cầu đi bộ dây văng 39 m theo trục x, hai trụ đài sen. Mặt cầu: y = 2 cos(pi x / 39) so với hai đầu."""
    k = khoi("ct-cau-sen", xa)
    L, y = 39, lambda x: 2 * math.cos(PI * x / 39)
    xs = np.linspace(-L / 2, L / 2, 9 if xa else 21)
    P = np.array([[(x, y(x) + h, z) for z, h in ((-1.75, 0), (1.75, 0), (1.75, -.35), (-1.75, -.35))] for x in xs])
    with k.o("goc.be-tong"):
        luoi(k, P[:, [1, 0]][:, ::1], "#b9aa98")
        for j in (1, 2, 3):
            luoi(k, P[:, [(j + 1) % 4, j]], "#d9d3c6" if j != 2 else "#8a8376")
    for s in (1, -1):
        x0 = s * 11
        dinh = np.array([x0 + s * .8, y(x0) + 10, 0])
        with k.o("goc.be-tong"):
            for z in (-1, 1):
                k.ong("#e4dfd3", [(x0, -4.4, z * 2.4), (x0, y(x0), z * 2.2), (x0 + s * .4, y(x0) + 5, z * 1.3), tuple(dinh)], [.42, .36, .28, .2], 5 if xa else 8)
            k.ong("#cfc8ba", [(x0, y(x0) - .5, -2.2), (x0, y(x0) - .5, 2.2)], .28, 5)
        # búp sen trên đỉnh và đài sen quanh chân
        n = 5 if xa else 8
        with k.tai(*dinh), k.o("den"):
            k.tien("#e8b9b4", [(-.2, .15), (.35, .55), (.95, .5), (1.8, .02)], 6 if xa else 10)
        for t in range(1 if xa else 2):
            for i in range(n):
                a = (i + t * .5) * TAU / n
                d = np.array([math.cos(a), 0, math.sin(a)])
                g = np.cross(d, (0, 1, 0))
                r, h = (.95, 1.35) if t == 0 else (.7, 1.7)
                V = [dinh + d * .2 + (0, -.3, 0), dinh + d * r * .8 + g * .34 + (0, h * .35, 0), dinh + d * r * 1.15 + (0, h, 0), dinh + d * r * .8 - g * .34 + (0, h * .35, 0)]
                C = np.array([mau("#f6ebdc"), mau("#f0c4c6"), mau("#e392a2"), mau("#f0c4c6")])
                k.them(V, [[0, 1, 2, 3]], C); k.them(V, [[3, 2, 1, 0]], C)
        with k.o("goc.kim-loai"):
            for z in (-1, 1):
                for q in ((-9, 7) if xa else (-10, -7.5, -5, -2.5, 2.2, 4.4, 6.6)):
                    x = x0 + s * q
                    k.ong("#c9ced0", [dinh, (x, y(x), z * 1.7)], .04, 3)
        with k.o("goc.da"):
            hop_nhe(k, "#9d9588", s * (L / 2 + .3), -.9, 0, 2.6, 1.8, 4.2)
    if not xa:
        for z in (-1, 1):
            lan_can(k, [(x, y(x), z * 1.65) for x in xs[::2]], 1, "#c9c4b6", "goc.kim-loai", 1.0, .03)
            for x in xs[1::3]:
                with k.o("den"):
                    hop_nhe(k, "#f0dcae", x, y(x) + .15, z * 1.82, .5, .12, .08, day=True)
    het(k, xa, 1.4)


def nha_co_binh_thuy(xa):
    """Nhà cổ Bình Thuỷ 20 x 13 m: nền cao, mặt tiền Pháp vòm và phù điêu, nhà rường mái ngói đôi phía sau."""
    k = khoi("ct-nha-co", xa)
    W = 20
    with k.o("goc.da"):
        hop_nhe(k, "#9d9384", 0, .3, 0, W + .6, 1.6, 13)
    with k.o("goc.voi"):
        hop_nhe(k, "#e7d6a8", 0, 3.2, 0, W, 4.2, 11.4)
        z = 5.72
        hop_nhe(k, "#efe3c2", 0, 5.55, z - .1, W + .5, .5, .8, day=True)
        hop_nhe(k, "#f3ead2", 0, 5.9, z - .1, W + .9, .2, 1.1, day=True)
        hop_nhe(k, "#e7d6a8", 0, 6.35, z - .2, W, .8, .5)
        hop_nhe(k, "#f3ead2", 0, 6.8, z - .2, W + .3, .16, .7, day=True)
        for i in range(6):  # trụ bổ, đầu trụ, bình đỉnh trụ
            x = -10 + .35 + i * (W - .7) / 5
            hop_nhe(k, "#f3ead2", x, 3.25, z + .1, .7, 4.3, .4)
            if not xa:
                hop_nhe(k, "#f8f2e0", x, 5.15, z + .14, .95, .3, .55, day=True)
                hop_nhe(k, "#d8c79c", x, 1.4, z + .14, .9, .5, .52)
                k.tien("#efe3c2", [(6.85, .2), (7.1, .3), (7.35, .22), (7.7, .04)], 8, tam=(x, z - .2))
        # tán giữa cong có phù điêu
        D = [(math.cos(a) * 2.3, 6.85 + math.sin(a) * 1.35) for a in np.linspace(0, PI, 7 if xa else 13)]
        for s in (1, -1):
            V = [(x * s, y, z - .2 + s * .22) for x, y in D]
            k.them(V, [list(range(len(V)))], "#f0e4c4")
        luoi(k, np.array([[(x, y, z - .2 + q) for x, y in D] for q in (-.22, .22)]), "#d8c79c")
    for i in range(5):
        x = -10 + .35 + (i + .5) * (W - .7) / 5
        w = 2.1
        vom(k, x, 1.1, z, w, 3.6, c="#5b8288" if i != 2 else "#4f757b", vien=None if xa else "#f8f2e0", o="goc.go", day=.22, n=5 if xa else 9)
        if xa:
            continue
        with k.o("goc.go"):  # cửa lá sách xanh, ô kính trên vòm
            for s in (1, -1):
                hop_nhe(k, "#6a939a", x + s * w * .245, 2.3, z + .05, w * .46, 2.35, .05)
                for q in range(5):
                    hop_nhe(k, "#4e747b", x + s * w * .245, 1.45 + q * .43, z + .09, w * .36, .1, .03)
            hop_nhe(k, "#e9dfc6", x, 3.54, z + .06, w, .1, .06)
        for a in (.6, PI / 2, PI - .6):
            kinh(k, x + math.cos(a) * .62, 3.72 + math.sin(a) * .5, z + .035, .5, .42, 0, 1, "#a98a55")
        with k.o("goc.voi"):  # phù điêu hoa lá trên vòm
            for q in range(-3, 4):
                k.cau("#f8f2e0", x + q * .3, 4.98 - abs(q) * .07, z + .06, .16, .1, .08, 1)
    if not xa:
        with k.o("goc.voi"):
            for i in range(9):
                a = PI * (i + .5) / 9
                k.cau("#d9b98a", math.cos(a) * 1.5, 6.95 + math.sin(a) * .85, z + .04, .2, .15, .09, 1)
            k.cau("#c98f6a", 0, 7.2, z + .06, .45, .35, .12, 2)
        for i in range(18):  # diềm hoa dọc tường chắn mái
            x = -9.3 + i * 1.1
            if abs(x) > 2.4:
                with k.o("goc.voi"):
                    k.them([(x - .35, 6.2, z + .07), (x, 6.05, z + .07), (x + .35, 6.2, z + .07), (x, 6.6, z + .07)], [[0, 1, 2, 3]], "#c9a877")
    # hai nếp mái ngói nhà rường
    for zz, d, h in ((2.0, 6.6, 2.5), (-3.2, 5.6, 2.2)):
        mai4(k, "#8d5540", 0, 5.4, zz, W - .4, d, h, W - 5, .35, up=0, xa=xa)
    # thềm bậc cánh cung hai bên và giữa
    with k.o("goc.da"):
        for i in range(3 if xa else 6):
            n = 3 if xa else 6
            hop_nhe(k, "#aba191", 0, 1.1 - (i + .5) * 1.1 / n - .4, 6.45 + (i + .5) * 1.9 / n, 4.2 + i * 2.4 / n, .8 + 1.1 / n, 1.9 / n, lech=.03)
    if not xa:
        for s in (1, -1):
            with k.o("goc.voi"):
                k.ong("#efe3c2", [(s * 2.3, 1.9, 6.5), (s * 2.5, 1.5, 7.3), (s * 3.3, .6, 8.4), (s * 3.7, .5, 8.5)], [.16, .15, .15, .2], 6)
            for x in (5.2, 8.4):
                with k.o("goc.dat"):
                    k.tien("#6f8a86", [(1.1, .2), (1.4, .34), (1.75, .36), (1.8, .3)], 9, tam=(s * x, 6.2))
                with k.o("goc.vo-cay"):
                    tang_da(k, "#4e7a3a", s * x, 2.15, 6.2, .42)
        for s in (1, -1):
            for zz in (-3.4, .2, 3.6):
                cua_so(k, s * (W / 2 + .02), 3, zz, 1.2, 2, s * PI / 2, c="#5b8288")
        for x in (-7, -3.5, 0, 3.5, 7):
            cua(k, x, 1.1, -5.72, 1.6, 2.6, PI, "#5a4030")
        for x in (-8.7, -5.2, -1.75, 1.75, 5.2, 8.7):
            cua_so(k, x, 2.9, -5.72, 1.1, 1.7, PI, "#5b8288")
        with k.o("goc.voi"):
            for x in np.linspace(-9.7, 9.7, 6):
                hop_nhe(k, "#f3ead2", x, 3.2, -5.75, .5, 4.2, .3)
    else:
        for s in (1, -1):
            kinh(k, s * (W / 2 + .03), 3, 0, 7, 1.6, s * PI / 2)
        for x in np.linspace(-7, 7, 5):
            k.them([(x + .8, 1.1, -5.73), (x - .8, 1.1, -5.73), (x - .8, 3.7, -5.73), (x + .8, 3.7, -5.73)], [[0, 1, 2, 3]], "#5a4030")
    het(k, xa, 1.8)


def chua_khmer(xa):
    """Chánh điện Khmer 15 x 23 m: nền ba cấp, hàng cột, mái ba tầng chồng, đầu hồi vàng, ngọn tháp nóc."""
    k = khoi("ct-chua-khmer", xa)
    VANG, DO = "#c99a3c", "#a8452e"
    with k.o("goc.da"):
        for i, (w, d) in enumerate(((15, 23), (13.6, 21.4))):
            hop_nhe(k, ("#a59a88", "#b5a994")[i], 0, .2 + i * .6, 0, w, 1.0 if i else .8, d)
        for s in (1, -1):
            for i in range(3 if xa else 7):
                n = 3 if xa else 7
                hop_nhe(k, "#b0a48f", 0, 1.3 - (i + .5) * 1.3 / n - .3, s * (10.7 + (i + .5) * 2.0 / n), 3.6, .6 + 1.3 / n, 2.0 / n)
    y0 = 1.3
    with k.o("goc.voi"):
        hop_nhe(k, "#d8b365", 0, y0 + 2.4, 0, 7.6, 4.8, 15)
        hop_nhe(k, "#9c5a38", 0, y0 + .35, 0, 7.75, .7, 15.15)
    cot = [(s * 5.4, z) for s in (1, -1) for z in np.linspace(-9.2, 9.2, 4 if xa else 7)] + [(x, s * 9.2) for x in (-2.2, 2.2) for s in (1, -1)]
    for x, z in cot:
        with k.o("goc.voi"):
            k.tien("#dcc07c", [(y0, .34), (y0 + .5, .26), (y0 + 3.7, .22), (y0 + 4.2, .38), (y0 + 4.35, .38)], 5 if xa else 9, tam=(x, z))
        if not xa:
            k.vanh(DO, x, y0 + .55, z, .28, .05, canh=8, ngang=3)
            with k.o("goc.voi"):  # thần chim đỡ mái, khái quát
                d = 1 if x > 0 else -1
                k.them([(x + d * .2, y0 + 3.1, z), (x + d * 1.15, y0 + 4.3, z - .32), (x + d * 1.15, y0 + 4.3, z + .32)], [[0, 1, 2]], VANG)
                k.them([(x + d * .2, y0 + 3.1, z), (x + d * 1.15, y0 + 4.3, z + .32), (x + d * 1.15, y0 + 4.3, z - .32)], [[0, 1, 2]], VANG)
    if not xa:
        for s in (1, -1):
            for z in (-5.6, -2.8, 0, 2.8, 5.6):
                vom(k, s * 3.82, y0 + 1.1, z, 1.2, 2.5, s * PI / 2, c="#6b3a28", vien=VANG, o="goc.go", n=6)
            for x in (0,):
                vom(k, x, y0, s * 7.52, 1.9, 3.4, 0 if s > 0 else PI, c="#6b3a28", vien=VANG, o="goc.go")
    else:
        for s in (1, -1):
            vom(k, 0, y0, s * 7.52, 1.9, 3.4, 0 if s > 0 else PI, c="#6b3a28", vien=None, n=4)
    # mái: ba lớp, lớp trên hẹp và dốc hơn; mỗi lớp chia đoạn giữa cao hai đầu thấp
    y = y0 + 4.35
    lop = [(13.4, 20.8, 2.6, 0), (9.4, 17.4, 3.2, 1.9), (6.2, 13.6, 4.3, 4.1)]
    for i, (w, d, h, dy) in enumerate(lop):
        for j, (dd, up) in enumerate(((d, 0), (d * .62, .55))):
            mai_doc(k, ("#b0582f", "#b8642f", "#bd6c33")[i], 0, y + dy + up, 0, w - j * .5, dd, h, ngang=False, nho=.22, o="goc.ngoi", c2=VANG)
            for s in (1, -1):
                with k.tai(0, y + dy + up, 0, ry=0 if s > 0 else PI), k.o("goc.voi"):
                    k.them([(-w / 2 + j * .25, -.1, dd / 2 + .03), (w / 2 - j * .25, -.1, dd / 2 + .03), (0, h - .12, dd / 2 + .03)], [[0, 1, 2]], VANG)
                    if not xa:
                        k.them([(-w * .33, .2, dd / 2 + .08), (w * .33, .2, dd / 2 + .08), (0, h * .74, dd / 2 + .08)], [[0, 1, 2]], DO)
                        k.cau(VANG, 0, h * .3, dd / 2 + .1, .32, .42, .08, 1)
                        for q in (1, -1):  # viền hồi lượn và đuôi rồng ở góc
                            k.ong("#dcb254", [(q * (w / 2 - j * .25 + .25), -.2, dd / 2 + .2), (q * w * .22, h * .52, dd / 2 + .2), (0, h, dd / 2 + .2)], .1, 4)
                            k.ong("#dcb254", [(q * (w / 2 - j * .25 + .1), -.15, dd / 2 + .2), (q * (w / 2 + .75), .15, dd / 2 + .3), (q * (w / 2 + .95), 1.0, dd / 2 + .35)], [.12, .09, .02], 4)
                    k.ong("#dcb254", [(0, h, dd / 2 + .15), (0, h + .7, dd / 2 + .5), (0, h + 1.7, dd / 2 + .3)], [.13, .09, .02], 3 if xa else 5)
    n = 6 if xa else 10
    yy = y + 4.1 + 4.3
    with k.o("goc.voi"):  # tháp nóc
        thap(k, VANG, [(yy, .95, .95), (yy + 1.0, .85, .85), (yy + 1.1, 1.05, 1.05), (yy + 1.25, .8, .8)])
        k.tien(VANG, [(yy + 1.2, .75), (yy + 1.6, .8), (yy + 2.1, .5), (yy + 2.3, .58), (yy + 2.8, .32), (yy + 3.0, .38), (yy + 3.6, .16), (yy + 5.6, .02)][:: 2 if xa else 1], n)
        for sx in (1, -1):  # bốn tháp nhỏ ở góc sân
            for sz in (1, -1):
                k.tien("#cfb06a", [(1.2, .5), (1.8, .5), (2.0, .62), (2.3, .34), (2.7, .38), (3.2, .16), (4.4, .02)][:: 2 if xa else 1], 5 if xa else 8, tam=(sx * 6.4, sz * 10.2))
    if not xa:
        for s in (1, -1):
            for q in (1, -1):
                lan_can(k, [(s * 6.6, y0, q * 9.6), (s * 6.6, y0, 0)], .7, "#d9c38a", "goc.voi", 1.6, .07)
                with k.o("goc.da"):  # rắn thần ở đầu bậc
                    k.ong("#8d8a72", [(s * 2.1, 1.7, q * 10.6), (s * 2.1, .7, q * 12.4), (s * 2.1, .9, q * 13.0), (s * 2.1, 1.9, q * 12.9)], [.16, .18, .2, .12], 6)
                    for e in (-1, 0, 1):
                        k.ong("#8d8a72", [(s * 2.1, 1.5, q * 12.95), (s * 2.1 + e * .35, 2.3 - abs(e) * .2, q * 13.05)], [.13, .05], 4)
    het(k, xa, 2)


def ghe_beo(xa, ten="ct-ghe-beo", hang=0):
    """Ghe chợ nổi 10 m dọc trục z, mũi ở +z, mớn nước y=0. Cây bẹo treo thứ đang bán."""
    k = khoi(ten, xa)
    n = 7 if xa else 13
    zs = np.linspace(-5, 5, n)
    rong = lambda z: 1.45 * (1 - abs(z / 5.15) ** (3.4 if z < 0 else 2.6)) + .1
    mep = lambda z: .75 + .75 * abs(z / 5) ** 2.6 + (.25 * (z / 5) ** 4 if z > 0 else 0)
    P = np.array([[(-rong(z), mep(z), z), (-rong(z) * .8, .05, z), (0, -.45 + .7 * abs(z / 5) ** 4, z), (rong(z) * .8, .05, z), (rong(z), mep(z), z)] for z in zs])
    with k.o("mau.go"):
        luoi(k, P, "#ffffff")
    with k.o("goc.go"):
        luoi(k, P[::-1, :, :] * (.94, 1, .985) + (0, .03, 0), "#5b4632")
        luoi(k, np.array([[(-rong(z) * .93, .5, z), (rong(z) * .93, .5, z)] for z in zs[1:-1]])[:, ::-1][::-1], GO3)
        if not xa:
            for s in (1, -1):
                k.ong("#8c2f26", [(s * rong(z), mep(z) + .02, z) for z in zs], .07, 4)
    with k.o("goc.vai"):  # mắt ghe
        for s in (1, -1):
            for r, c, e in ((.3, "#e8e0cc", .02), (.14, "#1e1c1c", .05)):
                k.them([(s * (rong(3.9) + e) + s * .0, .85 + math.sin(a) * r * .8, 3.85 + math.cos(a) * r * s * -1) for a in np.linspace(0, TAU, 5 if xa else 9)[:-1]], [list(range(4 if xa else 8))], c)
    # mui vòm phía sau
    a = np.linspace(-.15, PI + .15, 5 if xa else 9)
    Q = np.array([[(math.cos(t) * 1.28, .85 + max(-.2, math.sin(t)) * 1.35, z) for t in a] for z in (-3.6, -2.2, -.7)])
    with k.o("goc.tranh"):
        luoi(k, Q[:, ::-1], "#93805a"); luoi(k, Q[:, ::-1][::-1] * (.97, .985, 1), "#54472f")
    # hàng nông sản
    N = [[("#7d9a3c", .3), ("#c9762e", .26), ("#b9a24a", .24)], [("#8a5a3c", .2), ("#c3b06a", .28), ("#5f8a3a", .26)]][hang]
    with k.o("goc.vo-cay"):
        for i in range(5 if xa else 26):
            c, r = N[i % 3 if xa else (i // 9) % 3]
            z, x = (-.2 + i * .75, 0) if xa else (.0 + (i // 9) * 1.15 + (i % 3) * .36, -.55 + (i % 9 // 3) * .5)
            k.cau(c, x * rong(z) * .8, .68 + (0 if xa else R.uniform(0, .22)), z, r * (2 if xa else 1), r, r * (1.2 if xa else 1), 1, lech=.15)
    # cây bẹo
    with k.o("goc.go"):
        k.ong("#b09a5e", [(.35, .4, 3.4), (.4, 3.2, 3.45), (.55, 5.6, 3.7)], [.06, .05, .03], 4)
        if not xa:
            k.ong("#b09a5e", [(-.5, 4.6, 3.5), (1.45, 4.9, 3.6)], .025, 3)
    if not xa:
        with k.o("goc.vo-cay"):
            for i in range(5):
                x, y = -.45 + i * .45, 4.62 + i * .06
                k.ong("#7d6a42", [(x, y, 3.52), (x, y - .4, 3.52)], .012, 3)
                c, r = N[i % 3]
                k.cau(c, x, y - .55, 3.52, r * .62, r * .75, r * .62, 1)
        nguoi = ("#6b4a63", "#3f5f6b")[hang]
        with k.o("goc.vai"):
            k.tien(nguoi, [(.5, .22, .2), (1.0, .2, .16), (1.32, .23, .15), (1.46, .08, .08)], 8, tam=(-.2, -4.0))
            k.cau("#c99b78", -.2, 1.6, -4.0, .12, .15, .13, 1)
        with k.o("goc.tranh"):
            k.tien("#cdbb86", [(1.66, .34), (1.67, .34), (1.92, .02)], 10, tam=(-.2, -4.0))
        with k.o("goc.go"):
            k.ong(GO, [(-.5, 1.5, -3.6), (-1.7, -.3, -5.0)], .035, 4)
    het(k, xa, 1)


def cau_can_tho(xa):
    """Hai trụ tháp chữ Y ngược và mặt phẳng cáp hai bên cầu đường bộ; trục cầu theo x, mặt đường ở y=0."""
    k = khoi("ct-cau-day-vang", xa)
    H, X0, zc = 31, 28, 6.0
    n = 4 if xa else 8
    for s in (1, -1):
        x = s * X0
        with k.o("goc.be-tong"):
            for z in (1, -1):
                for a, b, r, q in (((x, -9, z * 6.3), (x, -1.0, z * 7.6), 1.25, 1.15), ((x, -1.0, z * 7.6), (x, 17, z * .8), 1.15, .9)):
                    V = [(p[0] + e * w, p[1], p[2] + g * w * .8) for p, w in ((a, r), (b, q)) for e, g in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
                    k.them(V, [[j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j] for j in range(4)], "#c9c4b8")
            thap(k, "#d3cec2", [(16.2, .95, 1.6), (H, .75, .85), (H + 1.2, .3, .3)], x)
            hop_nhe(k, "#bcb6a9", x, -1.9, 0, 2, 1.2, 15.6, day=True)
            hop_nhe(k, "#a8a295", x, -5, 0, 4.6, 1.8, 17, day=True)
        with k.o("den"):
            hop_nhe(k, "#d8584a", x, H + 1.4, 0, .4, .4, .4)
        with k.o("goc.kim-loai"):
            for i in range(n):
                t = (i + 1) / n
                yy = 18.5 + 11.5 * t
                for z in (1, -1):
                    for q in (1, -1):
                        k.ong("#d9b457", [(x, yy, z * .7), (x + q * (3 + 20 * t), -.1, z * zc)], .07 if xa else .055, 3)
    with k.o("goc.be-tong"):  # dầm neo cáp chạy ngoài lan can
        for z in (1, -1):
            hop_nhe(k, "#b3ada0", 0, -.35, z * zc, 106, .5, .7, day=True)
        if not xa:
            for x in np.linspace(-50, 50, 15):
                hop_nhe(k, "#9d978b", x, -.8, 0, .5, .5, 12.6, day=True)
    het(k, xa, 1.5)


# ===== PHÚ QUỐC =====
def ban_cong(k, x, y, z, w, xa, ry=0, h=3.1, c="#e9e2d4"):
    """Một phòng khách sạn: kính lùi, sàn ban công, lan can kính."""
    with k.tai(x, y, z, ry=ry):
        kinh(k, 0, h * .46, .04, w * .82, h * .74)
        if xa:
            return
        with k.o("goc.voi"):
            hop_nhe(k, c, 0, .06, .65, w, .16, 1.3, day=True)
            hop_nhe(k, c, -w / 2, h / 2, .65, .14, h, 1.3)
        with k.o("goc.kinh"):
            tam(k, "#a9bcc0", 0, .6, 1.27, w - .16, .85)
        with k.o("goc.go"):
            hop_nhe(k, "#8a6544", 0, 1.06, 1.27, w - .1, .07, .07, day=True)


def nghi_duong(xa):
    """Khu nghỉ dưỡng 66 x 20 m: khối giữa năm tầng, hai cánh ba bốn tầng, mái ngói dốc, hồ bơi phía trước."""
    k = khoi("pq-nghi-duong", xa)
    with k.o("goc.gach-san"):
        hop_nhe(k, "#c9bda6", 0, -.3, .8, 66, 1, 19.6)
    T = 3.15
    for x, w, n, z, c in ((0, 17, 5, -3.4, "#f1e8d6"), (-16.2, 14.6, 4, -4, "#eadfc8"), (16.2, 14.6, 4, -4, "#eadfc8"), (-27.6, 8.6, 3, -2.6, "#f1e8d6"), (27.6, 8.6, 3, -2.6, "#f1e8d6")):
        d, h = 9.4 if n > 3 else 11, n * T + .3
        with k.o("goc.voi"):
            hop_nhe(k, c, x, .2 + h / 2, z, w, h, d)
            hop_nhe(k, "#d9ccb2", x, .2 + h, z, w + .3, .3, d + .3, day=True)
        with k.o("goc.da"):
            hop_nhe(k, "#9a8c78", x, .75, z, w + .1, 1.1, d + .1)
        m = round(w / 3.6)
        for j in range(n):
            if j == 0 and n == 5:
                continue
            for i in range(m):
                ban_cong(k, x - w / 2 + (i + .5) * w / m, .25 + j * T, z + d / 2, w / m, xa)
                kinh(k, x - w / 2 + (i + .5) * w / m, 1.9 + j * T, z - d / 2 - .04, 1.5, 1.4, PI)
        for s in (1, -1):
            for j in range(n):
                if abs(x + s * w / 2) > 31 or j >= {5: 4, 4: 3}.get(n, 9):
                    kinh(k, x + s * (w / 2 + .04), 1.9 + j * T, z, 2.4, 1.6, s * PI / 2)
        mai4(k, "#a2654a", x, .2 + h + .15, z, w, d, 2.6 if n < 5 else 3, None, .9, xa=xa, bo="#8a5a44")
    # sảnh đón: cột gỗ, mái lá dốc
    with k.o("goc.go"):
        for x in (-6, -2.2, 2.2, 6):
            hop_nhe(k, GO, x, 2.2, 4.4, .34, 4, .34)
        hop_nhe(k, GO, 0, 4.2, 4.4, 13, .3, .3, day=True)
    kinh(k, 0, 1.95, 1.34, 14, 3, sang=1)
    mai_la(k, 13, 5.6, 2.6, 4.4, 8, .6, z=3.2, lop=2 if xa else 4)
    # hồ bơi uốn, cầu gỗ, ghế
    with k.o("goc.voi"):
        for x, r in ((-18, 1), (18, 1)):
            hop_nhe(k, "#e6dcc8", x, .26, 6.2, 21, .16, 6.4)
    with k.o("den.kinh"):
        for x in (-18, 18):
            a = np.linspace(0, TAU, 9 if xa else 21)[:-1]
            k.them([(x + math.cos(t) * 9.6 * (1 - .12 * math.cos(2 * t)), .37, 6.2 - math.sin(t) * (2.3 + .5 * math.sin(3 * t))) for t in a], [list(range(len(a)))], "#4f9aa6")
    if not xa:
        for s in (1, -1):
            for i in range(6):
                x = s * (10.5 + i * 3)
                with k.o("goc.go"):
                    hop_nhe(k, "#9a7450", x, .5, 9.9, .65, .1, 1.7, day=True)
                    hop_nhe(k, "#efe8d8", x, .72, 9.35, .62, .08, .7, rx=.6, day=True)
                if i % 2 == 0:
                    with k.o("goc.tranh"):
                        k.tien("#9c8860", [(2.3, 1.25), (2.35, 1.25), (3.0, .05)], 9, tam=(x + 1.4, 9.7))
                        k.tien("#5a4a30", [(2.32, .05), (2.3, 1.25)], 9, dau=False, tam=(x + 1.4, 9.7))
                    k.ong(GO, [(x + 1.4, .2, 9.7), (x + 1.4, 2.5, 9.7)], .05, 4)
            with k.o("goc.vo-cay"):
                for x in (8.6, 29.6, 23, 13):
                    tang_da(k, ("#4f7d3c", "#7b9a4a")[int(x) % 2], s * x, .75, 2.9, .65, .8)
    het(k, xa, 2.2)


def biet_thu(xa):
    """Biệt thự biển 14 x 8,4 m: hai tầng lệch, mái ngói dốc thấp, tường đá, chớp gỗ. Ô `tuong` nhận màu."""
    k = khoi("pq-biet-thu", xa)
    with k.o("goc.gach-san"):
        hop_nhe(k, "#c9bfac", 0, .1, 1, 17, .6, 14)
    with k.o("tuong.voi"):
        hop_nhe(k, "#ffffff", -2, 2.05, 0, 10, 3.4, 8)
        hop_nhe(k, "#ffffff", 1.8, 5.25, -.6, 9.6, 3.0, 6.8, day=True)
    with k.o("goc.da"):
        hop_nhe(k, "#9b8d7b", 5, 2.05, -1.4, 4, 3.4, 5)
        hop_nhe(k, "#8d8070", -6.3, 2.35, 4.1, .5, 4.1, 1.6)
    with k.o("goc.voi"):
        hop_nhe(k, "#e8e0d0", -2.4, 3.82, .5, 9.6, .22, 9.4, day=True)
    mai4(k, "#8c5f4c", 1.8, 6.75, -.6, 9.6, 6.8, 1.6, None, .95, xa=xa, bo="#75503f")
    kinh(k, -2.2, 2.0, 4.04, 7.2, 2.7, sang=1)
    kinh(k, .7, 5.2, 2.84, 6.4, 2.2, sang=1)
    kinh(k, 6.64, 5.2, -.6, 3.6, 1.6, PI / 2)
    kinh(k, -2, 2.1, -4.04, 6, 1.4, PI)
    if xa:
        return het(k, xa)
    with k.o("goc.kim-loai"):
        for x in np.linspace(-5.8, 1.4, 7):
            hop_nhe(k, "#43403c", x, 2.0, 4.07, .08, 2.8, .06)
        hop_nhe(k, "#43403c", -2.2, 2.7, 4.07, 7.2, .07, .05)
        for x in np.linspace(-2.5, 3.9, 5):
            hop_nhe(k, "#43403c", x, 5.2, 2.87, .07, 2.3, .05)
    with k.o("goc.go"):
        for i in range(9):  # chớp gỗ che nắng tầng trên
            hop_nhe(k, "#8a6647", 4.25 + i * .25, 5.2, 2.9, .1, 2.5, .12)
        cua(k, 4.6, .4, 1.14, 1.3, 2.4, c="#6b4a33")
        hop_nhe(k, "#8a6647", 4.7, 3.55, 2.2, 4, .14, 2.2, day=True)
        for x in (3.0, 6.4):
            hop_nhe(k, GO, x, 1.95, 3.1, .16, 3.1, .16)
        for i in range(5):  # giàn gỗ trên sân thượng
            hop_nhe(k, "#8a6647", -6.4 + i * .8, 6.2, 2.0, .1, .14, 4, day=True)
        for x in (-6.4, -3.2):
            hop_nhe(k, "#8a6647", x, 5.05, 3.8, .13, 2.3, .13)
        hop_nhe(k, "#8a6647", -4.8, 6.08, 3.8, 3.6, .14, .14, day=True)
    with k.o("goc.kinh"):
        tam(k, "#aebfc2", -2.4, 4.4, 5.1, 9.3, .95); tam(k, "#8ea0a4", -2.4, 4.4, 5.08, 9.3, .95, PI)
    with k.o("goc.go"):
        hop_nhe(k, "#8a6647", -2.4, 4.92, 5.1, 9.5, .07, .1, day=True)
    for x in (-3.7, -.4, 3.4):
        kinh(k, x, 5.3, -4.04, 1.3, 1.2, PI)
    with k.o("goc.vo-cay"):
        for x, z in ((-7.6, 6.2), (-7.4, 3), (6.9, 4.6), (7.5, 2.2), (7.6, -3)):
            tang_da(k, ("#4c7a3a", "#6f8f42")[int(z * 10) % 2], x, .75, z, .6, .8)
    het(k, xa, 1.6)


def cong_chao(xa):
    """Cổng Phú Quốc: hai trụ đá ốp cách 13 m, cánh buồm vỏ ốc và viên ngọc."""
    k = khoi("pq-cong-chao", xa)
    n = 6 if xa else 14
    for s in (1, -1):
        with k.o("goc.da"):
            thap(k, "#9a8f80", [(-.6, 1.3, 1.3), (1.2, 1.2, 1.2), (1.3, .95, .95), (6.6, .7, .7)], s * 6.5)
        with k.o("goc.voi"):
            hop_nhe(k, "#e8dfcc", s * 6.5, 6.8, 0, 1.9, .4, 1.9, day=True)
        with k.tai(s * 6.5, 7, 0), k.o("goc.voi"):  # vỏ sò quạt
            for q in (1, -1):
                m = 5 if xa else 11
                A = np.linspace(.12, PI - .12, m)
                D = [(math.cos(a) * 1.75 * (1 + .04 * (-1) ** i), .1 + math.sin(a) * 2.1 * (1 + .04 * (-1) ** i), q * (.38 if i % 2 else .2)) for i, a in enumerate(A)]
                k.them([(0, 0, q * .3)] + D, [[0, i + 1, i + 2] if q > 0 else [0, i + 2, i + 1] for i in range(m - 1)], np.array([mau("#d9a78c")] + [mau("#efe0cc" if i % 2 else "#d8b49c") for i in range(m)]))
    for z in (-.5, .5):
        with k.o("goc.kim-loai"):  # vòm thép đôi
            k.ong("#dcd8cc", [(x, 6.9 + 2.6 * math.cos(x / 6.5 * PI / 2), z) for x in np.linspace(-6.5, 6.5, 7 if xa else 15)], .2, 4 if xa else 8)
            k.ong("#4f8f9a", [(x, 6.9 + 1.5 * math.cos(x / 6.5 * PI / 2), z) for x in np.linspace(-6.5, 6.5, 7 if xa else 15)], .14, 4 if xa else 7)
            if not xa:
                for x in np.linspace(-5.2, 5.2, 9):
                    c = math.cos(x / 6.5 * PI / 2)
                    k.ong("#dcd8cc", [(x, 6.9 + 1.5 * c, z), (x, 6.9 + 2.6 * c, z)], .05, 4)
    with k.o("den"):
        k.cau("#f1ece2", 0, 10.6, 0, .95, muc=1 if xa else 3)
    with k.o("goc.voi"):
        for i in range(5 if xa else 8):
            a = i * TAU / (5 if xa else 8)
            k.la("#e6cdb4", (0, 9.4, 0), (math.cos(a) * .9, .75, math.sin(a) * .9), 1.7, 1.0, "#e2b49e", -.15, dot=3, len_=(-math.cos(a), .4, -math.sin(a)))
            k.la("#e6cdb4", (0, 9.38, 0), (math.cos(a) * .92, .74, math.sin(a) * .92), 1.72, 1.0, "#e2b49e", -.15, dot=3, len_=(math.cos(a), -.4, math.sin(a)))
    het(k, xa, 1.4)


def pho_hoang_hon(xa):
    """Phố Địa Trung Hải 42 x 9 m quay ra biển (+z), tháp đồng hồ ở đầu -x."""
    k = khoi("pq-pho-hoang-hon", xa)
    with k.o("goc.da"):
        hop_nhe(k, "#b8a88e", 0, -1.2, .6, 43, 3, 11.6)
    MAU = ("#edc795", "#f5e8cd", "#e9ac90", "#f6dcae", "#efd3c2", "#f7eedc", "#e8bd8c")
    x = -13.4
    for i, (w, n) in enumerate(((5.2, 3), (4.8, 4), (5.4, 3), (4.6, 4), (5.0, 3), (4.8, 4), (4.6, 3))):
        cx, h, d = x + w / 2, n * 3.0 + .5, 8.2 - (i % 2) * .7
        with k.o("goc.voi"):
            hop_nhe(k, MAU[i], cx, .3 + h / 2, 0, w, h, d)
            hop_nhe(k, "#ece0c8", cx, .3 + h, 0, w + .25, .22, d + .4, day=True)
        mai_doc(k, "#c98a68", cx, .3 + h + .1, 0, w, d, 1.3, ngang=True, nho=.12, o="goc.ngoi", hoi="goc.voi")
        for q, m in ((1, 0), (-1, PI)):
            z = q * d / 2
            vom(k, cx, .3, z, w * .62, 2.7, m, c="#3a3a38", vien=None if xa else "#ece0c8", o="den.kinh", n=4 if xa else 8)
            for j in range(1, n):
                for e in ((0,) if xa else (-1, 1)):
                    if xa:
                        kinh(k, cx, 1.9 + j * 3, z + q * .03, w * .7, 1.5, m)
                    else:
                        vom(k, cx + e * w * .24, 1.0 + j * 3, z, .95, 1.85, m, c="#4b5f66", vien="#ece0c8", o="den.kinh" if R.random() < .5 else "goc.kinh", day=.1, n=4)
                        with k.o("goc.go"):
                            for g in (1, -1):
                                hop_nhe(k, ("#4f7466", "#7b5a3f", "#52708a")[i % 3], cx + e * w * .24 + g * .72, 1.85 + j * 3, z + q * .05, .4, 1.55, .06)
                if not xa and (i + j) % 2 == 0:
                    with k.o("goc.voi"):
                        hop_nhe(k, "#e6d8bd", cx, .85 + j * 3, z + q * .45, w * .86, .16, .9, day=True)
                    lan_can(k, [(cx - w * .43, .93 + j * 3, z + q * .86), (cx + w * .43, .93 + j * 3, z + q * .86)], .85, "#3f3a36", "goc.kim-loai", .42, .025)
            if not xa and i % 2 == 0:
                with k.o("goc.vai"):  # mái hiên vải
                    hop_nhe(k, ("#a8523f", "#d8c49a", "#5d7f80")[i // 2 % 3], cx, 3.25, z + q * .85, w * .8, .06, 1.6, rx=q * .3, day=True)
        x += w
    # tháp đồng hồ
    with k.tai(-17.6, 0, 0):
        with k.o("goc.gach"):
            thap(k, "#d99a78", [(.3, 2.6, 2.6), (19, 2.3, 2.3)])
        with k.o("goc.voi"):
            thap(k, "#e6d8bd", [(.3, 2.8, 2.8), (3.4, 2.75, 2.75), (3.7, 2.95, 2.95), (3.9, 2.6, 2.6)])
            thap(k, "#e6d8bd", [(18.6, 2.6, 2.6), (19.0, 2.8, 2.8), (19.3, 2.5, 2.5), (23.4, 2.4, 2.4), (23.8, 2.8, 2.8), (24.2, 2.4, 2.4)], day=True)
            for i in range(4):
                a = i * PI / 2 + PI / 4
                if not xa:
                    k.tien("#e6d8bd", [(24.2, .3), (24.9, .22), (25.7, .02)], 6, tam=(math.sin(a) * 3.0, math.cos(a) * 3.0))
        with k.o("goc.ngoi"):
            thap(k, ["#9c5a42", "#b87452"], [(24.2, 2.3, 2.3), (30.0, .08, .08)])
        k.ong("#b8923e", [(0, 29.6, 0), (0, 31.4, 0)], .06, 4)
        for i in range(4):
            r = i * PI / 2
            sn, cs = math.sin(r), math.cos(r)
            for e in ((0,) if xa else (-1, 1)):
                vom(k, sn * 2.46 + cs * e * 1.05, 19.8, cs * 2.46 - sn * e * 1.05, 2.8 if xa else 1.4, 3, r, c="#2f2b28", vien=None if xa else "#f2e8d4", o="goc", n=4 if xa else 7, day=.12)
            with k.tai(sn * 2.36, 16.2, cs * 2.36, ry=r):
                m = 8 if xa else 20
                with k.o("goc.voi"):
                    k.them([(math.cos(a) * 1.65, math.sin(a) * 1.65, .06) for a in np.linspace(0, TAU, m + 1)[:-1]], [list(range(m))], "#8a6a3a")
                with k.o("den.kinh"):
                    k.them([(math.cos(a) * 1.4, math.sin(a) * 1.4, .1) for a in np.linspace(0, TAU, m + 1)[:-1]], [list(range(m))], "#efe6d0")
                for ang, l, w in ((.9, .8, .13), (-.75, 1.15, .09)):
                    hop_nhe(k, "#2a2624", math.sin(ang) * l / 2, math.cos(ang) * l / 2, .14, w, l, .03, rz=-ang)
                if not xa:
                    for q in range(12):
                        a = q * TAU / 12
                        hop_nhe(k, "#2a2624", math.sin(a) * 1.2, math.cos(a) * 1.2, .12, .07, .24, .02, rz=-a)
            if not xa:
                for y in (6, 9.5, 12.7):
                    vom(k, sn * 2.57, y - .5, cs * 2.57 , .8, 1.8, r, c="#3a4246", vien="#e6d8bd", o="den.kinh", day=.1, n=4)
        vom(k, 0, .3, 2.78, 2.2, 3, c="#33302c", vien=None if xa else "#f2e8d4", n=6)
    if not xa:
        for x in np.linspace(-12, 20, 5):  # đèn và chậu hoa trước phố
            with k.o("goc.kim-loai"):
                k.ong("#3f3a36", [(x, .3, 5.7), (x, 3.4, 5.7)], .05, 5)
            with k.o("den"):
                k.cau("#f3dfb0", x, 3.6, 5.7, .22, muc=1)
            with k.o("goc.dat"):
                k.tien("#a5644a", [(.3, .28), (.8, .4)], 8, tam=(x + 2.6, 5.6))
            with k.o("goc.vo-cay"):
                tang_da(k, ("#b0476a", "#4f7d3c")[int(x) % 2], x + 2.6, 1.1, 5.6, .45)
    het(k, xa, 1.8)


def dinh_cau(xa):
    """Dinh Cậu: mỏm đá xếp ngoài bãi, bậc đá lên miếu nhỏ mái ngói lưỡng long. Bậc ở +z; miếu nền y=5."""
    k = khoi("pq-dinh-cau", xa)
    with k.o("goc.da"):
        for i in range(12 if xa else 46):
            a = i * 2.4
            d = 9.2 * ((i + .5) / (12 if xa else 46)) ** .55
            x, z = math.cos(a) * d, math.sin(a) * d * .85 - 1.5
            if abs(x) < 2.6 and z > 3:
                x += 3.4 * (1 if x >= 0 else -1)
            h = 4.6 * max(0, 1 - (d / 10) ** 2.2)
            tang_da(k, ("#8d8273", "#7a7064", "#9c9080")[i % 3], x, h * .45 - .6, z, 2.5 if xa else R.uniform(1.4, 2.4), .9, muc=1 if xa else 2)
        for i in range(10 if xa else 34):
            a = (i + .5) * TAU / (10 if xa else 34)
            ex, ez = np.sign(math.cos(a)) * abs(math.cos(a)) ** .6, np.sign(math.sin(a)) * abs(math.sin(a)) ** .6
            if abs(ex * 5) < 2.9 and ez > 0:
                continue
            y = (1.2, 2.9, 3.9)[i % 3]
            q = 1.12 - y * .05
            tang_da(k, ("#958a7a", "#7f7568", "#a09484")[i % 3], ex * 5.3 * q, y, -1.5 + ez * 4.3 * q, 2 if xa else R.uniform(1.1, 1.75), .85, muc=1 if xa else 2)
        thap(k, "#8a7f70", [(-1.5, 5.8, 4.6), (2.4, 5.1, 4.0), (4.9, 4.7, 3.7)], z=-1.5)
        n = 5 if xa else 20
        for i in range(n):  # bậc 9 m từ y=.4 lên 5
            hop_nhe(k, "#a99f90", 0, .4 + 4.6 * (i + 1) / n - 1.6, 2.2 + 8.6 * (1 - (i + .5) / n), 2.8, 3.2, 8.6 / n + .02, lech=.05)
    with k.o("goc.gach-san"):
        hop_nhe(k, "#b0705a", 0, 4.9, -1.5, 9.6, .2, 7.6)
    if not xa:
        for s in (1, -1):
            lan_can(k, [(s * 1.5, .5, 10.8), (s * 1.5, 5.0, 2.2)], .9, "#c9bfae", "goc.be-tong", 1.5, .07)
            lan_can(k, [(s * 1.5, 5, 2.2), (s * 4.7, 5, 2.2), (s * 4.7, 5, -5.2)], .8, "#c9bfae", "goc.be-tong", 1.2, .07)
    with k.o("goc.voi"):
        hop_nhe(k, "#d3a458", 0, 6.5, -2.6, 5.4, 3, 3.8)
        for x in (-2.7, -1, 1, 2.7):
            k.tru("#9b3f2e", x, 6.5, .2, .15, .17, 3, 5 if xa else 9)
    cua(k, 0, 5, -.68, 1.5, 2.3, c="#7a2f24")
    if not xa:
        for s in (1, -1):
            cua_so(k, s * 1.75, 6.5, -.68, .8, 1.2, c="#7a2f24")
    mai4(k, "#a8593a", 0, 8.0, -1.8, 6, 5.2, 1.5, 4.2, .5, up=.35, xa=xa, bo="#7f8a5a")
    mai4(k, "#a8593a", 0, 9.4, -1.8, 3.8, 2.8, 1.1, 2.6, .4, up=.3, xa=xa, bo="#7f8a5a")
    if not xa:
        with k.o("goc.voi"):  # lưỡng long tranh châu trên nóc
            for s in (1, -1):
                k.ong("#5f8a78", [(s * 1.5, 10.75, -1.8), (s * 1.2, 11.1, -1.8), (s * .85, 10.85, -1.8), (s * .5, 11.25, -1.8)], [.04, .11, .12, .09], 6)
            k.cau("#d8a23c", 0, 11.1, -1.8, .2, muc=1)
        with k.o("goc.kim-loai"):
            k.tien("#8a7440", [(5, .3), (5.5, .42), (5.7, .35)], 10, tam=(0, 1.2))
    het(k, xa, 1.8)


def nha_nuoc(xa):
    """Bungalow trên nước: sàn y=1,6 rộng 7,2 x 7,4 m, mái lá dốc cao, hiên có thang xuống biển (+z)."""
    k = khoi("pq-nha-nuoc", xa)
    with k.o("goc.go"):
        for x in (-2.7, 2.7):
            for z in (-2.7, .4, 3.6):
                k.tru("#6a5744", x, -.7, z, .15, .18, 4.4, 4 if xa else 7)
        hop_nhe(k, "#a98a66", 0, 1.5, .4, 7.4, .18, 7.6, day=True)
        hop_nhe(k, "#8f6d4b", 0, 2.85, -.6, 5.2, 2.5, 4.6)
    for m in (-1.3, 1.3):
        kinh(k, m, 2.75, 1.73, 1.9, 2.1, sang=1)
    for s in (1, -1):
        kinh(k, s * 2.63, 2.9, -.6, 2, 1.3, s * PI / 2)
    mai_la(k, 6.2, 6.2, 3.3, 4.05, .5, .75, z=-.1, lop=2 if xa else 6, vong=-.09)
    if not xa:
        with k.o("goc.go"):
            for x in (-2.55, 0, 2.55):
                hop_nhe(k, GO, x, 2.85, 1.72, .14, 2.5, .12)
            for x in (-3.1, 3.1):
                k.tru(GO, x, 2.75, 3.1, .08, .09, 2.4, 6)
            for s in (1, -1):
                k.ong(GO, [(s * .4, 1.6, 4.25), (s * .4, -.9, 5.1)], .05, 4)
            for i in range(6):
                hop_nhe(k, GO3, 0, 1.3 - i * .4, 4.36 + i * .13, .8, .05, .16, day=True)
            for s in (1, -1):  # ghế dài
                hop_nhe(k, "#b89a74", s * 2.2, 1.9, 3.0, .7, .1, 1.6, day=True)
                hop_nhe(k, "#e9e1d0", s * 2.2, 2.0, 3.1, .62, .1, 1.4)
        lan_can(k, [(-.6, 1.6, 4.1), (-3.6, 1.6, 4.1), (-3.6, 1.6, -3.2)], .8, "#8f7552", "goc.go", 1.1, .04)
        lan_can(k, [(.6, 1.6, 4.1), (3.6, 1.6, 4.1), (3.6, 1.6, -3.2)], .8, "#8f7552", "goc.go", 1.1, .04)
    het(k, xa, 1.4)


# ===== VŨNG TÀU =====
def tuong_kito(xa):
    """Tượng Chúa dang tay, cao 26 m kể cả bệ; sân y=0 bán kính 8, thang 20 m dốc xuống phía +z."""
    k = khoi("vt-tuong-kito", xa)
    n = 8 if xa else 24
    with k.o("goc.da"):
        k.tien("#a29a8c", [(-9, 9), (0, 8.2)], n)
        m = 8 if xa else 40
        for i in range(m):
            t = (i + .5) / m
            hop_nhe(k, "#b3ab9c", 0, -12.2 * t - 1.5 - .15, 7.6 + 20 * t, 4.4, 3.0, 20 / m + .02, lech=.03)
            if i % max(1, m // 8) == 0:
                for s in (1, -1):
                    hop_nhe(k, "#d9d2c2", s * 2.35, -12.2 * t + .1, 7.6 + 20 * t, .4, 1.5, .4)
    with k.o("goc.voi"):
        for s in (1, -1):
            k.ong("#e6e0d2", [(s * 2.35, .9, 7.8), (s * 2.35, -11.3, 27.6)], .11, 4)
        if not xa:
            a = np.linspace(.33, TAU - .33, 25)
            lan_can(k, [(math.sin(t) * 7.9, 0, math.cos(t) * 7.9) for t in a], .95, "#e6e0d2", "goc.voi", 1.0, .06)
        # bệ hai bậc, cột vòm quanh chân
        thap(k, "#dcd5c6", [(0, 4.0, 4.0), (.7, 4.0, 4.0), (.7, 3.3, 3.3), (4.2, 3.0, 3.0), (4.4, 3.5, 3.5), (5.0, 3.5, 3.5), (5.0, 2.5, 2.5), (5.6, 2.3, 2.3)])
    for i in range(4):
        r = i * PI / 2
        vom(k, math.sin(r) * 3.27, .7, math.cos(r) * 3.27, 2.2, 3, r, c="#5a6468", vien=None if xa else "#f2ede2", n=5 if xa else 9, o="goc.kinh")
    T = "#e9e5da"
    with k.tai(0, 5.5, 0), k.o("goc"):
        m = 18 if xa else 40
        # áo choàng xếp nếp: đáy xoè, thắt nhẹ ở eo, vai rộng
        vs = [(0, 2.35, 1.9, 0, 0), (1.2, 2.15, 1.75, 0, 0), (4, 1.95, 1.55, 0, .05), (7, 1.85, 1.4, 0, .1), (9.6, 1.8, 1.3, 0, .1), (12, 2.05, 1.35, 0, .05), (13.6, 2.2, 1.25, 0, 0), (14.6, 1.7, 1.05, 0, 0), (15.2, .75, .7, 0, .05), (16.0, .6, .6, 0, .1)]
        k.tien(T, vs, m, nep=.05 if xa else .085, so_nep=10)
        # đầu, tóc, râu
        k.cau(T, 0, 17.0, .2, .82, 1.12, .92, 2)
        if not xa:
            k.cau("#e4e0d5", 0, 17.15, -.15, 1.0, 1.15, .95, 2)
            k.cau("#e4e0d5", 0, 15.95, .55, .45, .55, .42, 1)
            hop_nhe(k, T, 0, 16.95, 1.12, .2, .5, .22, tren=(.5, .4))
            for s in (1, -1):
                k.ong("#e4e0d5", [(s * .75, 17.4, -.1), (s * 1.0, 16.2, -.1), (s * .95, 15.0, .15)], [.35, .4, .22], 7)
                hop_nhe(k, "#c9c4b6", s * .32, 17.15, 1.02, .26, .08, .1)
        for s in (1, -1):  # tay dang, ống áo rủ
            L = 5 if xa else 9
            us = np.linspace(0, 1, L)
            V = []
            for u in us:
                xx, yy, rr, ru = s * (1.2 + 6.6 * u), 14.0 + .35 * u, .95 - .32 * u, .25 + 1.35 * u ** 1.6
                q = 8 if xa else 12
                V.append([(xx - (s * .0), yy + math.sin(a) * (rr if math.sin(a) > 0 else rr + ru), .1 + math.cos(a) * rr * .85) for a in np.linspace(0, TAU, q, endpoint=False)])
            V = np.array(V)
            luoi(k, V if s > 0 else V[::-1], np.array([[mau(T) * (1 - .12 * (j % 2) * (i > 0)) for j in range(V.shape[1])] for i in range(L)]), kin=True)
            k.them(V[-1], [list(range(V.shape[1]))[::1 if s < 0 else -1][::-1]], "#d9d5c9")
            k.ong(T, [(s * 7.6, 14.45, .1), (s * 8.5, 14.5, .15), (s * 9.35, 14.55, .25)], [.42, .4, .16], 5 if xa else 8, det=.6)
            if not xa:
                k.ong(T, [(s * 8.5, 14.6, .3), (s * 8.95, 14.95, .5)], [.15, .09], 5)
        if not xa:  # nếp khăn vắt chéo và dây lưng
            k.ong("#e2ded2", [(1.75, 14.2, .75), (.7, 12.2, 1.45), (-.9, 9.6, 1.5), (-1.9, 7.4, 1.0)], [.25, .3, .32, .2], 6, det=.5)
            k.ong("#e2ded2", [(-1.3, 9.7, 1.1), (0, 9.5, 1.5), (1.4, 9.7, 1.1)], .14, 5)
            for s in (1, -1):
                k.cau(T, s * .7, .1, 2.0, .42, .25, .7, 1)
    het(k, xa, 2.6)


def hai_dang(xa):
    """Hải đăng Vũng Tàu: tháp trắng tròn 18 m, nhà nền trắng có mái vòm, đèn trên đỉnh."""
    k = khoi("vt-hai-dang", xa)
    n = 9 if xa else 20
    with k.o("goc.da"):
        k.tien("#a39a8b", [(-3.5, 5.4), (.5, 5.2)], n)
    with k.o("goc.voi"):
        k.tien("#efebe1", [(.5, 3.9), (3.9, 3.9), (4.0, 4.15), (4.4, 4.15), (4.4, 3.7)], n)
        k.tien("#f3f0e8", [(4.3, 2.05), (5.2, 1.95), (15.4, 1.55), (15.6, 1.9), (15.8, 2.35), (16.1, 2.35)], n)
        k.tien("#e8e3d6", [(16.1, 1.25), (17.0, 1.25)], n)
    with k.o("den"):
        k.tien("#f3e2b4", [(17.0, 1.1), (18.9, 1.1)], 6 if xa else 12)
    with k.o("goc.kim-loai"):
        k.tien("#6c4137", [(18.9, 1.45), (19.05, 1.45), (19.9, .95), (20.5, .2), (21.6, .04)], n)
        if not xa:
            for i in range(8):
                a = i * PI / 4
                hop_nhe(k, "#4b4a46", math.sin(a) * 1.13, 17.95, math.cos(a) * 1.13, .08, 1.9, .08, ry=a)
            lan_can(k, [(math.sin(a) * 2.25, 16.1, math.cos(a) * 2.25) for a in np.linspace(0, TAU, 13)], .9, "#5a5852", "goc.kim-loai", 1.2, .03)
            lan_can(k, [(math.sin(a) * 4.0, 4.4, math.cos(a) * 4.0) for a in np.linspace(0, TAU, 15)], .8, "#e8e3d6", "goc.voi", .9, .05)
    for i in range(1 if xa else 8):
        a = i * PI / 4
        vom(k, math.sin(a) * 3.88, .5 if i == 0 else 1.3, math.cos(a) * 3.88, 1.3 if i == 0 else 1.0, 2.6 if i == 0 else 1.7, a, c="#4a5a5e", vien=None if xa else "#d5cfc0", n=6, o="den.kinh" if i else "goc.go")
    if not xa:
        for y, a in ((6.5, 0), (9.3, 2.1), (12.2, 4.2)):
            r = 1.93 - (y - 5.2) * .039
            vom(k, math.sin(a) * r, y, math.cos(a) * r, .6, 1.2, a, c="#4a5a5e", vien="#d5cfc0", n=5, day=.08)
    het(k, xa, 1.8)


def khach_san_bien(xa):
    """Dãy ba khách sạn ven biển 28 x 10 m, mặt có ban công ở +z (biển)."""
    k = khoi("vt-khach-san", xa)
    T = 3.1
    with k.o("goc.gach-san"):
        hop_nhe(k, "#b9ae9c", 0, .05, 0, 28.6, .5, 10.4)
    for i, (x, w, n, c, c2) in enumerate(((-9.4, 8.8, 7, "#e9e0cc", "#8fa9ab"), (0, 9.4, 9, "#dfe3df", "#b98a62"), (9.5, 8.6, 6, "#e6cdb0", "#7f8f82"))):
        h, d = n * T + .6, 7.4
        z = -.4
        with k.o("goc.voi"):
            hop_nhe(k, c, x, .3 + h / 2, z, w, h, d)
            hop_nhe(k, c, x, .3 + h + .45, z, w, .9, d)
            hop_nhe(k, c2, x - w / 2 + .5, .3 + h / 2 + .6, z + .3, 1.0, h + 1.2, d + .7)
            hop_nhe(k, "#d3cbbb", x + 1, .3 + h + 2.0, z - 1.4, 3, 2.4, 2.8)
        kinh(k, x + .5, 1.9, z + d / 2 + .05, w - 1.4, 2.8, sang=1)
        kinh(k, x + .4, 1.9, z - d / 2 - .05, w - 2, 2.6, PI, sang=1)
        with k.o("goc.be-tong"):
            hop_nhe(k, c2, x, 3.65, z + d / 2 + .8, w - .4, .28, 1.8, day=True)
            hop_nhe(k, c2, x, 3.65, z - d / 2 - .7, w - 2, .28, 1.6, day=True)
        m = 2 if xa else 3
        for j in range(1, n):
            for q in range(m):
                ban_cong(k, x + .5 - (w - 1.2) / 2 + (q + .5) * (w - 1.2) / m, .5 + j * T, z + d / 2, (w - 1.2) / m, xa, c="#ddd4c3")
                if not xa or q == 0:
                    kinh(k, x + (0 if xa else -w * .28 + q * w * .28), 2.2 + j * T, z - d / 2 - .04, w * .8 if xa else 1.6, 1.5, PI)
            if not xa and (i, j) != (1, j) or j >= 7:
                s = -1 if i == 0 else 1
                kinh(k, x + s * (w / 2 + .04), 2.2 + j * T, z, 1.8, 1.4, s * PI / 2)
        if not xa:
            with k.o("goc.kim-loai"):  # điều hoà, bồn nước trên mái
                k.tru("#a9adac", x - 1.6, .3 + h + 1.7, z - 1, .7, .7, 1.6, 9)
            with k.o("goc.vai"):
                hop_nhe(k, "#a8604a", x + .4, .3 + h + 2.2, z + 1.6, 3.4, .08, 2.6, rx=.1, day=True)
            for a in (-1, 1):
                hop_nhe(k, "#6d675c", x + .4 + a * 1.6, .3 + h + 1.5, z + 2.7, .08, 1.4, .08)
    het(k, xa, 2)


# ===== HOÀ LẠC, ĐẢO THỂ THAO =====
def cong_cong_nghe(xa):
    """Cổng khu công nghệ: hai trụ cách tim đường 7,6 m, dầm mái cánh cong bay qua đường."""
    k = khoi("hl-cong", xa)
    for s in (1, -1):
        with k.o("goc.da"):
            thap(k, "#7f8184", [(-2.5, 1.0, 1.3), (6.4, .7, 1.0)], s * 7.6)
        kinh(k, s * 7.6, 3.2, 1.2, .5, 5, sang=1, c="#7fb0c4")
        kinh(k, s * 7.6, 3.2, -1.2, .5, 5, PI, sang=1, c="#7fb0c4")
    n = 7 if xa else 21
    xs = np.linspace(-12, 12, n)
    y = lambda x: 6.3 + 1.7 * (x / 12) ** 2 + .9 * math.cos(x / 12 * PI / 2)
    P = np.array([[(x, y(x) + h, z * (1 - .25 * (x / 12) ** 2)) for z, h in ((-2.3, .25), (2.3, .25), (0, -.55))] for x in xs])
    with k.o("goc.kim-loai"):
        luoi(k, P[:, [1, 0]], "#d8dadb"); luoi(k, P[:, [2, 1]], "#aeb4b8"); luoi(k, P[:, [0, 2]], "#aeb4b8")
        for i in (0, -1):
            k.them(P[i], [[0, 1, 2] if i else [2, 1, 0]], "#c3c7ca")
    with k.o("den"):
        for s in (1, -1):
            luoi(k, np.array([[(x, y(x) + .02 + q, s * (2.36 * (1 - .25 * (x / 12) ** 2) + .0)) for q in (0, .16)] for x in (xs if s < 0 else xs[::-1])]), "#8fc4d8")
    if not xa:
        for m in (0, PI):  # biểu tượng mạch điện và nguyên tử trên dầm, không chữ
            with k.tai(0, 8.6, 0, ry=m), k.o("goc.kim-loai"):
                for a in (0, PI / 3, -PI / 3):
                    k.vanh("#b8c4ca", 0, 0, 0, 1.0, .05, rx=PI / 2, rz=0, ry=0, canh=16, ngang=4) if a == 0 else k.ong("#b8c4ca", [(math.cos(t) * 1.35 * math.cos(a) - math.sin(t) * .4 * math.sin(a), math.cos(t) * 1.35 * math.sin(a) + math.sin(t) * .4 * math.cos(a), 0) for t in np.linspace(0, TAU, 17)], .045, 4)
        with k.o("den"):
            k.cau("#e8d08a", 0, 8.6, 0, .28, muc=2)
        with k.o("goc.be-tong"):
            for s in (1, -1):
                hop_nhe(k, "#a9a69e", s * 10.4, .2, 0, 3.6, 1.2, 2.4)
        with k.o("goc.vo-cay"):
            for s in (1, -1):
                for q in (-1, 0, 1):
                    tang_da(k, "#5c8542", s * 10.4 + q * 1.1, 1.1, 0, .6, .7)
    het(k, xa, 1.5)


def toa_cong_nghe(xa):
    """Trung tâm nghiên cứu 30 x 10 m: mặt kính cong ba tầng, lam đứng, mái pin mặt trời."""
    k = khoi("hl-toa", xa)
    m = 9 if xa else 21
    us = np.linspace(-1, 1, m)
    zf = lambda u: 1.0 + 3.6 * (1 - u * u)
    with k.o("goc.be-tong"):
        hop_nhe(k, "#aaa69c", 0, -1.4, 0, 31, 3.4, 11.4)
    for j in range(3):
        y, s = .3 + j * 3.7, 1 - j * .05
        P = np.array([[(u * 14.5 * s, y + h, zf(u) * s) for u in us] for h in (.5, 3.4)])
        for i in range(m - 1):
            with k.o("den.kinh" if (i * 7 + j * 3) % 5 < 2 else "goc.kinh"):
                k.them([P[0, i], P[0, i + 1], P[1, i + 1], P[1, i]], [[0, 1, 2, 3]], ("#54717e", "#648492", "#4a6673")[(i + j) % 3])
        with k.o("goc.be-tong"):
            for h0, h1, r in ((-.1, .5, .35), (3.4, 3.6, .35)):  # gờ sàn
                Q = np.array([[(u * (14.5 * s + r), y + h, zf(u) * s + q) for u in us] for h, q in ((h0, 0), (h0, r), (h1, r), (h1, 0))])
                luoi(k, Q, "#f0efe9")
            hop_nhe(k, "#c9c7bf", 0, y + 1.8, -1.75 * s, 29 * s, 3.7, 5.6 * s)
        for i in range(4 if xa else 9):
            n = 4 if xa else 9
            kinh(k, -12.5 + 25 * i / (n - 1), y + 2, -1.75 * s - 2.8 * s - .04, 1.9, 1.8, PI)
        for s2 in (1, -1):
            kinh(k, s2 * (14.5 * s + .05), y + 2, -1.6, 3.4, 1.8, s2 * PI / 2)
    y = .3 + 11.1
    with k.o("goc.be-tong"):
        k.them([(u * 13.4, y + .1, zf(u) * .92 + .5) for u in us] + [(13.4, y + .1, -4.4), (-13.4, y + .1, -4.4)], [list(range(m)) + [m, m + 1]], "#b9b7af")
    with k.o("goc.kinh"):
        for i in range(3 if xa else 8):
            n = 3 if xa else 8
            hop_nhe(k, "#2c3a4e", -10.5 + 21 * i / (n - 1), y + .75, -1.2, 2.3 if not xa else 6, .08, 3.4, rx=.35, day=True)
    if not xa:
        with k.o("goc.kim-loai"):
            for i in range(1, m - 1):
                u = us[i]
                hop_nhe(k, "#eceeee", u * 14.6, 5.9, zf(u) + .45, .12, 11, .5)
            hop_nhe(k, "#8d9396", 0, 3.7, 6.1, 7, .2, 3, day=True)
            for x in (-3.2, 3.2):
                k.tru("#8d9396", x, 1.9, 7.3, .1, .1, 3.8, 7)
    het(k, xa, 1.8)


def khan_dai(xa):
    """Khán đài 22 x 8 m có mái che thép, ghế nhìn ra +z."""
    k = khoi("tt-khan-dai-mai", xa)
    n, W = 4 if xa else 8, 22
    for i in range(n):
        h = .7 + 3.6 * (n - 1 - i) / (n - 1)
        z = -3.2 + (i + .5) * 6.6 / n
        with k.o("goc.be-tong"):
            hop_nhe(k, "#a7a59c", 0, h / 2, z, W, h, 6.6 / n + .01)
        if xa:
            with k.o("goc.kim-loai"):
                hop_nhe(k, "#3f6f94", 0, h + .15, z, W - 1, .3, .5)
            continue
        with k.o("goc.kim-loai"):  # ghế nhựa từng dãy, hai màu
            for x in np.arange(-10.2, 10.3, .85):
                if abs(abs(x) - 3.6) < .5:
                    continue
                c = "#b5493a" if abs(x) < 3.2 else "#3f6f94"
                hop_nhe(k, c, x, h + .2, z - .12, .62, .1, .42, day=True, lech=.06)
                hop_nhe(k, c, x, h + .42, z - .32, .62, .42, .06, lech=.06)
    with k.o("goc.be-tong"):
        for s in (1, -1):
            hop_nhe(k, "#94928a", s * (W / 2 + .1), 1.6, -1.4, .25, 3.4, 4.4)
        hop_nhe(k, "#c6c3b8", 0, 2.7, -3.35, W, 5.4, .3)
    P = np.array([[(x, 7.6 + 1.0 * ((z + 1) / 4.6) ** 2 + .25 * math.cos(x / W * PI), z) for x in np.linspace(-W / 2 - .6, W / 2 + .6, 5 if xa else 11)] for z in np.linspace(4.4, -4.0, 3 if xa else 6)])
    with k.o("goc.ton"):
        luoi(k, P, "#d5d8d6"); luoi(k, P[::-1] - (0, .12, 0), "#a5aaa9")
        luoi(k, np.stack([P[0] - (0, .3, 0), P[0] + (0, .02, 0)]), "#3f6f94")
    with k.o("goc.kim-loai"):
        for x in np.linspace(-10.5, 10.5, 3 if xa else 5):
            k.ong("#7d8385", [(x, 0, -3.7), (x, 5.2, -3.7), (x, 7.6, -2.6), (x, 8.2, 3.8)], [.2, .18, .14, .07], 4 if xa else 6)
            if not xa:
                k.ong("#7d8385", [(x, 5.2, -3.7), (x, 7.7, .6)], .09, 5)
                with k.o("den"):
                    hop_nhe(k, "#eef0e6", x, 7.95, 3.6, 1.2, .1, .3, day=True)
    if not xa:
        lan_can(k, [(-W / 2, .3, 3.5), (W / 2, .3, 3.5)], .8, "#8d9396", "goc.kim-loai", 2, .035)
    het(k, xa, 1.6)


don_canh()
for f in (gian_chieng, ca_phe, bazan_cot, cau_khi):
    f()
for f in (nha_rong, nha_dai, nha_mo, bao_tang_cf, dai_xe_tang, cau_treo, nha_la, lo_gach, ben_ninh_kieu, cau_sen, nha_co_binh_thuy, chua_khmer, ghe_beo, cau_can_tho,
          nghi_duong, biet_thu, cong_chao, pho_hoang_hon, dinh_cau, nha_nuoc, tuong_kito, hai_dang, khach_san_bien, cong_cong_nghe, toa_cong_nghe, khan_dai):
    for xa in (False, True):
        f(xa)
xuat_nhom("nam-bo", {})
