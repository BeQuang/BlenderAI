"""Bộ Đồ nhà nông: cối xay, cối giã gạo, thúng mủng, cày, bừa, quạt hòm, xe cút kít, cuốc liềm, bếp ông đầu rau, gốm Bát Tràng, nơm đó, gàu, chuồng gà.

Chạy: python script-blender/do-vat-le-hoi/do_lang.py [tên mẫu ...]
"""
from chung import *

NAN, NAN2, NEP = "#b8965a", "#94713e", "#86632f"
GO_CU, GO_CU2, SAT, DA, DAT = "#83623f", "#6b4c30", "#5a5652", "#8d8b82", "#8a6a48"
THOC, GAO, MEN_NAU = "#bd9445", "#ddd6c2", "#5e3a20"


# ===== ĐAN LÁT: mọi mặt cong là hàm f(u, v) -> điểm, u v chạy 0..1, mặt ngoài là f_u x f_v =====
def xoay_tron(prof, vuong=0.0):
    """Mặt tròn xoay quanh trục y theo prof = [(y, r)] từ dưới lên. vuong: đáy vuông dần thành miệng tròn."""
    P = noi_suy([(y, r) for y, r in prof], 4)
    t = np.linspace(0, 1, len(P))

    def f(u, v):
        y, r, a = np.interp(v, t, P[:, 0]), np.interp(v, t, P[:, 1]), u * TAU
        p = 2 + vuong * (1 - v) ** 1.5
        r = r / (abs(math.sin(a)) ** p + abs(math.cos(a)) ** p) ** (1 / p)
        return math.sin(a) * r, y, math.cos(a) * r
    return f


def long_bat(prof):
    """Lòng thúng, nia: phên vuông ép thành lòng tròn, đáy vuông miệng tròn. prof = [(bán kính, y)] từ tâm ra vành. Mặt trước là lòng trong."""
    P = np.array(prof, float)
    t = np.linspace(0, 1, len(P))

    def f(u, v):
        x, z = 2 * u - 1, 1 - 2 * v
        q = max(abs(x), abs(z), 1e-6)
        dx, dz, r = x * math.sqrt(1 - z * z / 2), z * math.sqrt(1 - x * x / 2), np.interp(q, t, P[:, 0])
        d = math.hypot(dx, dz) + 1e-9
        r *= 1 + (d / q - 1) * (1 - (r / P[-1, 0]) ** 2)  # góc vuông chỉ lộ ở đáy, tan dần trước khi tới cạp
        return dx / d * r, np.interp(q, t, P[:, 1]), dz / d * r
    return f


def _luoi_f(f, m, n):
    """Lưới điểm và pháp tuyến của f."""
    P = np.array([[f(i / m, j / n) for i in range(m + 1)] for j in range(n + 1)], float)
    N = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0))
    if np.allclose(P[:, 0], P[:, -1], atol=1e-6):
        N[:, 0] = N[:, -1] = N[:, 0] + N[:, -1]
    return P, N / (np.linalg.norm(N, axis=2, keepdims=True) + 1e-12)


def tam_tron(k, P, N, c, day, nguoc):
    n, m = P.shape[0] - 1, P.shape[1] - 1
    F = [[j * (m + 1) + i, j * (m + 1) + i + 1, (j + 1) * (m + 1) + i + 1, (j + 1) * (m + 1) + i] for j in range(n) for i in range(m)]
    k.them((P + N * day).reshape(-1, 3), [q[::-1] for q in F] if nguoc else F, c)


def dan(k, f, m, n, c=(NAN, NAN2), e=.0014, day=.004, nen=None, ho=.05):
    """Phên đan nong mốt hai mặt: nan dọc nan ngang nhô thụt so le, dưới khe là nền sẫm."""
    P, N = _luoi_f(f, m, n)
    mc = [mau(q) for q in c]
    doc, ngang = rng.uniform(.86, 1.12, m), rng.uniform(.86, 1.12, n)
    rong, cao = np.linalg.norm(P[n // 2, 1:] - P[n // 2, :-1], axis=1).mean(), np.linalg.norm(P[1:, m // 2] - P[:-1, m // 2], axis=1).mean()
    with k.chat("go-tron", co=.3), k.chi("gan"):
        for s in (1, -1):
            V, F, C, U = [], [], [], []
            Q = P + N * (0 if s > 0 else -day)
            for j in range(n):
                for i in range(m):
                    le = (i + j) % 2
                    q = np.array([Q[j, i], Q[j, i + 1], Q[j + 1, i + 1], Q[j + 1, i]])
                    doi_ = q[[1, 0, 3, 2]] if le == 0 else q[[3, 2, 1, 0]]
                    q = q + (doi_ - q) * ho + N[j, i] * s * e * (1.5 if le == (s > 0) else .4)
                    o = len(V)
                    V.extend(q)
                    F.append([o, o + 1, o + 2, o + 3][::s])
                    C.extend([mc[le] * (ngang[j] if le else doc[i])] * 4)
                    g = np.array([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]) * (rong, cao)
                    U.extend(g[:, ::-1] if le else g)
            k.them(V, F, np.array(C), uv=U)
        a, b = nen or (m, max(2, n // 3))
        P1, N1 = _luoi_f(f, a, b)
        for s in (1, -1):
            tam_tron(k, P1, N1, (mc[0] + mc[1]) * .2, -day / 2 + s * .0004, s < 0)
    with k.chat("go-tron"), k.chi("xa"):
        P1, N1 = _luoi_f(f, min(m, 14), min(n, 14 if nen else 5))
        for s in (1, -1):
            tam_tron(k, P1, N1, (mc[0] + mc[1]) * .5, -day / 2 + s * .001, s < 0)


def cap(k, y, r, w=.012, h=.02, so=16, c=NEP, lat_="#c9b078"):
    """Cạp vành: hai nẹp tre ốp trong ngoài, buộc lạt từng quãng."""
    with k.chat("go-tron", co=.4):
        tien_tho(k, [mau(c) * t for t in (.7, .9, 1.1, 1.15, .7)], [(y - h / 2, r - w), (y - h / 2, r + w), (y + h / 2, r + w * .85), (y + h / 2, r - w * .85), (y - h / 2, r - w)], 36)
        with k.chi("gan"):
            tien_tho(k, mau(c) * .5, [(y + h / 2 + .0006, r + w * .16), (y + h / 2 + .0006, r - w * .16)], 36)
            V, F = [], []
            for i in range(so):
                o = len(V)
                a = i * TAU / so + .1
                for lech_, (dy, dr) in ((l, p) for p in ((-h * .75, w * 1.08), (h * .56, w * 1.0), (h * .58, -w * 1.0), (-h * .75, -w * 1.12)) for l in (-.004, .004)):
                    b = a + (lech_ + dy * .25) / r
                    V.append((math.sin(b) * (r + dr), y + dy, math.cos(b) * (r + dr)))
                F += [[o + 2 * q, o + 2 * q + 1, o + 2 * q + 3, o + 2 * q + 2] for q in range(3)]
            k.them(V, F, lat_)


def nan_doc(k, f, so, dot=5, w=.008, day=.003, c=(NAN, NAN2), xa=14):
    """Nan vót chạy dọc theo v, cách quãng nhìn xuyên qua được."""
    def ve(so, dot, w):
        V, F, C = [], [], []
        for i in range(so):
            u, m = (i + .5) / so, tron(c[0], c[1], rng.uniform(0, 1))
            for j in range(dot + 1):
                v = j / dot
                p, tu = np.array(f(u, v)), np.array(f(u + 1e-3, v)) - np.array(f(u - 1e-3, v))
                tv = np.array(f(u, min(1, v + 1e-3))) - np.array(f(u, max(0, v - 1e-3)))
                n = np.cross(tu, tv)
                n /= np.linalg.norm(n) + 1e-12
                tu = np.cross(tv, n)
                tu /= np.linalg.norm(tu) + 1e-12
                o = len(V)
                V += [p - tu * w / 2, p + n * day, p + tu * w / 2]
                C += [m * .9, m * 1.08, m * .9]
                if j:
                    F += [[o - 3 + a, o - 3 + b, o + b, o + a] for a, b in ((0, 1), (1, 2), (2, 0))]
        k.them(V, F, np.array(C))
    with k.chat("go-tron", co=.4):
        with k.chi("gan"):
            ve(so, dot, w)
        with k.chi("xa"):
            ve(min(so, xa), min(dot, 3), w * max(1, so / xa) * .9)


def vong_nan(k, f, v, r=.004, c=NEP, so=30, canh=4):
    """Vòng nẹp quấn quanh mặt f ở độ cao v."""
    P = np.array([f(u, v) for u in np.linspace(0, 1, so + 1)])
    tam_ = P[:-1].mean(0)
    P = P + (P - tam_) / np.linalg.norm(P - tam_, axis=1, keepdims=True) * r * .7
    with k.chat("go-tron", co=.4):
        k.ong(c, P, r, canh)


def que_loat(k, ds, r, c=(TRE, TRE_SANG), xa=1):
    """Loạt que thẳng bốn cạnh [(a, b)]; bản nhẹ giữ một phần `xa`."""
    def ve(ds, r):
        V, F, C = [], [], []
        for a, b in ds:
            a, b = np.array(a, float), np.array(b, float)
            d = (b - a) / np.linalg.norm(b - a)
            e = np.cross(d, (0, 0, 1.0) if abs(d[2]) < .9 else (1.0, 0, 0))
            e /= np.linalg.norm(e)
            g, o, m = np.cross(d, e), len(V), tron(c[0], c[1], rng.uniform(0, 1))
            V += [p + (e * x + g * y) * r for p in (a, b) for x, y in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
            C += [m] * 8
            F += [[o + i, o + (i + 1) % 4, o + 4 + (i + 1) % 4, o + 4 + i] for i in range(4)] + [[o + 3, o + 2, o + 1, o], [o + 4, o + 5, o + 6, o + 7]]
        k.them(V, F, np.array(C))
    with k.chat("go-tron", co=.5):
        with k.chi("gan"):
            ve(ds, r)
        with k.chi("xa"):
            ve(ds[::xa], r * (1 + .5 * (xa - 1)))


def thanh_uon(k, c, T, vuong=2.6, canh=10, dot=3, chat="go-tron"):
    """Khúc gỗ đẽo theo các mặt cắt (x, y, z, rộng, trên, dưới), màu loang theo thớ."""
    V, F = loft(T, canh, dot, vuong)
    with k.chat(chat, co=.8, huong="z"):
        k.them(V, F, mau(c) * loang(V, .07, .12)[:, None])


def dong_hat(k, R, h, c, so=120, mep=0.0):
    """Đống thóc, gạo khum giữa bán kính R, cao h, kèm hạt rời nổi lên."""
    n, m = 30, 6
    B = [(math.sin(i * TAU / n) * R * q, mep * q + h * math.cos(q * math.pi / 2) ** 1.2 * rng.uniform(.93, 1.05), math.cos(i * TAU / n) * R * q) for q in np.linspace(1, .12, m) for i in range(n)] + [(0, h, 0)]
    F = [[j * n + i, j * n + (i + 1) % n, j * n + n + (i + 1) % n, j * n + n + i] for j in range(m - 1) for i in range(n)] + [[(m - 1) * n + i, (m - 1) * n + (i + 1) % n, m * n] for i in range(n)]
    with k.chat("hat", co=.12):
        k.them(B, F, mau(c) * rng.uniform(.82, 1.1, len(B))[:, None])
        with k.chi("gan"):
            V, F, C = [], [], []
            for _ in range(so):
                q, a = math.sqrt(rng.uniform(0, .92)), rng.uniform(0, TAU)
                p = np.array([math.sin(a) * R * q, mep * q + h * math.cos(q * math.pi / 2) ** 1.2 + .001, math.cos(a) * R * q])
                b = rng.uniform(0, TAU)
                d, e = np.array([math.sin(b), rng.uniform(-.3, .3), math.cos(b)]) * .0055, np.array([math.cos(b), 0, -math.sin(b)]) * .0022
                o = len(V)
                V += [p + d, p + e + (0, .0018, 0), p - d, p - e + (0, .0018, 0), p + (0, .0032, 0)]
                F += [[o, o + 1, o + 4], [o + 1, o + 2, o + 4], [o + 2, o + 3, o + 4], [o + 3, o, o + 4]]
                C += [mau(c) * rng.uniform(.85, 1.3)] * 5
            k.them(V, F, np.array(C))


def thung(k, r=.25, h=.25, m=26, hat_=None, day_=.8, c=(NAN, NAN2)):
    """Thúng, mủng: phên đan nong mốt ép lòng tròn, cạp nẹp ở miệng. hat_: màu hạt đựng bên trong."""
    P = [(0, .005), (r * .3, .005), (r * .55, .007), (r * .74, h * .13), (r * .86, h * .38), (r * .94, h * .68), (r, h)]
    dan(k, long_bat(P), m, m, c, day=.006, nen=(m * 2 // 3, m * 2 // 3))
    cap(k, h, r, .011, .026, 18)
    if hat_:
        q = np.interp(day_, [q[1] / h for q in P], [q[0] for q in P])
        with k.tai(y=h * day_):
            dong_hat(k, q * .985, h * .34, hat_, 170)


def nia(k, r=.36, h=.045, m=30, c=(NAN, NAN2)):
    """Nia, mẹt, dần: lòng phẳng nông, cạp to."""
    dan(k, long_bat([(0, .006), (r * .5, .006), (r * .86, .008), (r * .97, h * .55), (r, h)]), m, m, c, day=.005, nen=(m // 2, m // 2))
    cap(k, h, r, .011, .024, 20)


def sang_thua(k, r=.27, h=.05, n=21, c=(NAN, "#c8ab70")):
    """Sàng: nan thưa để lọt gạo, thấy lỗ vuông thật."""
    V, F, C = [], [], []
    for chieu in (0, 1):
        for i in range(n):
            x = (2 * (i + .5) / n - 1) * r * .97
            L, m = math.sqrt(r * r - x * x), tron(c[0], c[1], rng.uniform(0, 1))
            for j in range(7):
                z = (j / 3 - 1) * L
                y = .008 + (h - .012) * max(0, (math.hypot(x, z) / r - .8) / .2) ** 1.5 + (.002 if chieu else 0)
                for s in (-1, 1):
                    q = (x + s * r * .55 / n, y, z)
                    V.append(q if chieu == 0 else (q[2], y, q[0]))
                    C.append(m)
                if j:
                    o = len(V)
                    q = [o - 4, o - 2, o - 1, o - 3]
                    F.append(q if chieu == 0 else q[::-1])
    V, a = np.array(V), len(V)
    with k.chat("go-tron", co=.3):
        k.them(np.r_[V, V - (0, .0012, 0)], F + [[i + a for i in q[::-1]] for q in F], np.r_[C, np.array(C) * .8])
    cap(k, h, r, .01, .022, 18)


def noi_dat(k, r=.13, h=.17, c="#9c5c3a", vung=True, den=.6):
    """Nồi đất nung tròn bụng, vung có núm, đáy ám khói."""
    P = noi_suy([(0, r * .35), (h * .06, r * .62), (h * .25, r * .93), (h * .45, r), (h * .7, r * .9), (h * .85, r * .76), (h * .93, r * .8), (h, r * .9)], 3)
    M = [tron(c, "#2a211b", den * float(np.interp(y / h, [0, .35, .7], [1, .7, 0]))) for y, _ in P]
    with k.chat("dat-nung", co=.5):
        tien_tho(k, [mau("#2a211b")] + M + [mau(c) * .8, mau(c) * .5], [(0, 0), *map(tuple, P), (h, r * .8), (h * .86, r * .68)], 28)
        if vung:
            tien_tho(k, [mau(c) * t for t in (.8, 1, 1.05, 1, 1, .9, 1.1, 1.1, 1)], [(h * .95, r * .84), (h * .99, r * .87), (h * 1.05, r * .72), (h * 1.14, r * .4), (h * 1.17, r * .2), (h * 1.21, r * .13), (h * 1.27, r * .2), (h * 1.32, r * .17), (h * 1.335, 0)], 24)


# ===== CỐI =====
@mau_vat("coi-da-xay", ao=.25)
def _(k):
    with k.chat("go"):  # ghế kê thấp
        for i in range(3):
            k.hop(tron(GO_CU, GO_CU2, i / 2), 0, .37, (i - 1) * .185, .74, .045, .18, vat=.006)
        for s in (-1, 1):
            k.hop(GO_CU2, s * .29, .325, 0, .06, .05, .5, vat=.005)
            for t in (-1, 1):
                k.ong(GO_CU, [(s * .28, .33, t * .19), (s * .33, 0, t * .23)], [.034, .028], 5)
            k.hop(GO_CU2, s * .305, .15, 0, .03, .045, .4, vat=.005)
        k.hop(GO_CU2, 0, .16, 0, .6, .04, .03, vat=.005)
    with k.tai(0, .392, -.02):
        g = .32  # nửa góc khuyết chỗ vòi
        with k.chat("da", co=.45):
            tien_tho(k, [mau(DA) * t for t in (.75, .85, 1)], [(0, .2), (.02, .225), (.1, .245)], 40)
            k.tien(np.array([mau(DA) * t for t in (1, 1.12, 1.1, .8, .7)]), [(.09, .243), (.105, .245), (.108, .222), (.075, .212), (.068, .2)], 40, dau=False, cung=(g, TAU - g))
            tien_tho(k, [mau(DA) * t for t in (.8, .8, .75)], [(.0681, .216), (.068, .16), (.115, .158)], 40)
            for s in (-1, 1):  # thành vòi rót
                k.hop(DA, s * .062, .075, .3, .028, .07, .2, vat=.008)
            k.hop(mau(DA) * .85, 0, .045, .3, .13, .035, .2, vat=.008)
        with k.chat("men"):  # bột nước chảy quanh máng ra vòi
            tien_tho(k, "#d9d4c4", [(.0745, .214), (.0745, .158)], 40)
            k.hop("#d9d4c4", 0, .064, .295, .096, .016, .2, vat=.005)
            k.ong("#dcd7c8", [(0, .068, .38), (0, .062, .402), (0, .02, .416), (0, -.18, .425), (0, -.31, .43)], [.014, .016, .011, .007, .006], 7, det=.7)
        with k.chat("da", co=.45):  # thớt trên lõm lòng phễu
            P = [(.112, .15), (.118, .163), (.15, .166), (.232, .163), (.244, .155), (.246, .135), (.236, .12), (.222, .05), (.22, 0)]
            tien_tho(k, [mau(DA) * t for t in (.6, .9, 1.05, 1.0, 1.15, 1.15, 1, .85, .8)], P, 40)
            with k.chi("gan"):  # vết đục quanh thân
                for i in range(44):
                    a = i * TAU / 44
                    k.them([(math.sin(a + d) * .1655, y, math.cos(a + d) * .1655) for d, y in ((-.012, .13), (.012, .13), (.03, .222), (.006, .222))], [[0, 1, 2, 3]], mau(DA) * .62)
        with k.chat("hat", co=.1):  # gạo ngâm quanh lỗ tra
            k.tien(GAO, [(.221, .1), (.231, .07), (.236, .03)], 18, tam=(-.01, 0))
        with k.chat("son"):
            k.tru("#2c2824", .055, .232, .03, .021, .021, .012, 14)
        with k.chat("thep"):
            tien_tho(k, [SAT] * 4, [(.165, .166), (.165, .1705), (.19, .1705), (.19, .165)], 40)
        with k.chat("go-tron"):  # tai cối và tay quay đứng
            k.ong(GO_CU2, [(.12, .178, .07), (.2, .178, .115), (.285, .18, .162)], [.024, .024, .019], 8)
            k.ong(GO, [(.262, .15, .15), (.262, .2, .15), (.262, .3, .15), (.262, .345, .15)], [.014, .015, .019, .012], 9)
        buoc(k, (.2, .178, .115), (.085, 0, .046), .026, 5, .003)
    with k.tai(.0, 0, .42):
        noi_nhom(k, 0, 0, 0, .2, .13, "#a9abaa", ("#d9d4c4", .55), 2, .1)


@mau_vat("coi-gia-gao", ao=.5)
def _(k):
    nen = lambda x, z: .05 * math.exp(-((x + 1.05) ** 2 + z * z) / .16)
    n, m = 28, 5
    V = [(0, 0, 0)] * 0
    for q in np.linspace(1, .47, m):  # ụ đất nện quanh cối
        V += [(-1.05 + math.sin(i * TAU / n) * .52 * q * (1 + .05 * math.sin(i * 2.1) * q), .001 + .085 * (1 - q) ** .6, math.cos(i * TAU / n) * .5 * q * (1 + .05 * math.cos(i * 1.7) * q)) for i in range(n)]
    with k.chat("dat", co=.5):
        k.them(V, [[j * n + i, j * n + (i + 1) % n, j * n + n + (i + 1) % n, j * n + n + i] for j in range(m - 1) for i in range(n)], DAT)
    with k.tai(-1.05, 0, 0):
        with k.chat("da", co=.5):
            tien_tho(k, [mau(DA) * t for t in (.8, .95, 1.1, 1.12, 1, .75, .6)], [(.02, .25), (.13, .262), (.15, .252), (.152, .215), (.13, .195), (.02, .12), (.0, .0)], 36)
        with k.tai(y=.075):
            dong_hat(k, .158, .012, "#d2c7a4", 90, .02)
    # cần đạp: gỗ to đầu chày, dẹt đầu đạp
    a = .1
    with k.tai(.05, .52, 0, ry=math.pi / 2, rx=a):
        thanh_uon(k, GO_CU, [(0, 0, -1.3, .06, .065, .06), (0, 0, -1.1, .078, .08, .078), (0, 0, -.4, .08, .08, .08), (0, 0, .35, .072, .065, .068), (0, -.01, .75, .085, .04, .04), (0, -.02, 1.22, .1, .028, .028)], 3.4, 12)
    dau = np.array([-1.05, .635, 0])
    with k.chat("go-tron"):  # chày xuyên qua đầu cần, bịt sắt
        k.ong(GO_CU2, [(-1.05, .14, 0), (-1.05, .3, 0), (-1.05, .62, 0), (-1.05, .86, 0), (-1.05, .885, 0)], [.05, .052, .043, .038, .03], 10)
        k.hop(GO, -1.05, .76, .0, .03, .035, .16, vat=.004)
    with k.chat("thep"):
        k.tien(SAT, [(.1, .044), (.105, .055), (.19, .056), (.192, .053)], 16, tam=(-1.05, 0))
    for s in (-1, 1):  # hai trụ đỡ trục
        with k.chat("go"):
            k.hop(GO_CU2, .05, .36, s * .16, .13, .72, .09, vat=.012, chia=.3)
            k.hop(GO_CU, .05, .045, s * .16, .2, .09, .15, vat=.012)
    with k.chat("go-tron"):
        k.ong(GO, [(.05, .52, -.27), (.05, .52, .27)], .026, 9)
    with k.chat("go"):
        k.hop(GO_CU2, .05, .04, 0, .1, .06, .3, vat=.01)
    for s in (-1, 1):  # tay vịn cho người đạp
        cay_tre(k, (1.1, 0, s * .34), (1.1, 1.08, s * .34), .026, 4)
        buoc(k, (1.1, .98, s * .34), (0, 0, 1), .034, 4)
    cay_tre(k, (1.13, .98, -.5), (1.13, .98, .5), .024, 4)
    with k.chat("dat", co=.5):  # hố đạp chân
        tien_tho(k, [mau(DAT) * t for t in (1, .95, .55, .5)], [(.001, .24), (.02, .19), (.012, .15), (.004, 0)], 22, tam=(1.2, 0))
    with k.tai(-1.1, 0, .72):
        thung(k, .2, .19, 20, THOC, .8)


@mau_vat("bo-thung-mung", ao=.25)
def _(k):
    with k.tai(-.27, 0, -.02):
        thung(k, .25, .26, 20, THOC, .85)
    with k.tai(.26, 0, .0, ry=.35):
        thung(k, .18, .19, 18, GAO, .7, ("#a88652", "#80602f"))
    with k.tai(.05, .372, -.36, rx=1.8):  # nia dựng tựa lưng thúng
        nia(k, .37, .05, 24)
    with k.tai(.03, 0, .42, ry=.2):
        nia(k, .24, .045, 16, ("#c0a064", "#a5834a"))
        with k.tai(.05, .055, .02, rz=.03, ry=.5):
            sang_thua(k, .24)
            with k.chat("hat", co=.1), k.chi("gan"):
                for i in range(45):
                    q, a = .17 * math.sqrt(rng.uniform(0, 1)), i * 2.4
                    with k.tai(math.sin(a) * q, .0125, math.cos(a) * q, ry=rng.uniform(0, 6)):
                        k.cau(mau(THOC if i % 3 else GAO) * rng.uniform(.85, 1.15), 0, 0, 0, .0022, .0015, .0055, muc=0)


# ===== CÀY BỪA =====
def vai_cay(k):
    """Vai cày (ách) cong đặt trên cổ trâu; ngửa lên y, rộng 60 cm theo x."""
    thanh = noi_suy([(-.3, .02, 0), (-.22, .1, 0), (-.1, .2, 0), (0, .235, 0), (.1, .2, 0), (.22, .1, 0), (.3, .02, 0)], 3)
    with k.chat("go-tron"):
        k.ong(GO, thanh, np.interp(np.linspace(0, 1, len(thanh)), [0, .1, .5, .9, 1], [.018, .026, .038, .026, .018]), 8)


@mau_vat("cai-cay", ao=.4)
def _(k):
    """Cày chìa vôi: thân cong một khúc, bắp cày dài, náng chống, lưỡi và diệp sắt."""
    with k.tai(-.45, 0, 0, ry=math.pi / 2):
        thanh_uon(k, GO_CU, [(0, .98, -.66, .02, .024, .024), (0, .9, -.6, .028, .032, .032), (0, .68, -.46, .031, .036, .036), (0, .42, -.29, .036, .046, .046), (0, .22, -.13, .042, .056, .056), (0, .105, .06, .045, .05, .055), (0, .06, .24, .03, .025, .03)], 3, 12)
        with k.chat("go-tron"):  # tay cầm ngang
            k.ong(GO, [(-.085, .925, -.615), (0, .93, -.615), (.085, .925, -.615)], [.015, .02, .015], 8)
        thanh_uon(k, GO, [(0, .31, -.31, .024, .03, .03), (0, .37, -.2, .032, .04, .04), (0, .5, .12, .036, .044, .044), (0, .565, .45, .034, .04, .04), (0, .54, .85, .03, .036, .036), (0, .455, 1.25, .026, .03, .03), (0, .4, 1.52, .024, .026, .026), (0, .43, 1.62, .018, .02, .02)], 3, 12)
        with k.chat("go"):  # náng chống và nêm
            k.hop(GO_CU2, 0, .33, .115, .03, .52, .05, rx=.12, vat=.006)
            k.hop(GO_SANG, 0, .585, .165, .075, .03, .035, vat=.005)
        with k.chat("thep"):  # lưỡi cày hình thìa nhọn ôm đầu đế
            def luoi(u, v):
                w = .105 * math.sin(min(1, (1 - v) * 1.25 + .02) * math.pi / 2)
                x = (u - .5) * 2
                return x * w, .125 - .118 * v - .035 * x * x * (1 - v * .7), .1 + .4 * v
            tam_cong(k, lambda u, v: luoi(1 - u, v), 8, 9, lambda u, v: mau("#6a655e") * (1.25 if v > .75 or abs(u - .5) > .42 else .85), "thep", .008)
            # diệp lật đất nghiêng một bên
            tam_cong(k, lambda u, v: ((u - .5) * (.17 + .05 * v) + .05 * v * v, .13 + .24 * v, .19 - .02 * v + .1 * (1 - v) ** 2 + .05 * v * v * v), 7, 6, lambda u, v: mau("#5a5049") * (1.2 if abs(u - .5) > .4 or v > .85 else .95), "thep", .007)
            k.ong(SAT, [(0, .4, .11), (0, .3, .165)], .008, 6)
        for s in (-1, 1):  # chạc tre đỡ đầu bắp cày
            cay_tre(k, (s * .2, 0, 1.33), (-s * .055, .52, 1.36), .017, 3)
        buoc(k, (0, .405, 1.35), (0, .1, 1), .05, 4, .005)
        with k.tai(.0, .0, 1.86, ry=.25, rx=-.28):
            vai_cay(k)
        for s in (-1, 1):  # thừng kéo từ đầu bắp cày sang vai cày
            with k.chat("tranh", co=.5):
                k.ong(DAY, noi_suy([(0, .42, 1.6), (s * .06, .2, 1.67), (s * .2, .03, 1.7), (s * .27, .04, 1.82), (s * .26, .07, 1.88)], 4), .008, 6)
        buoc(k, (0, .425, 1.59), (0, .05, .3), .028, 4, .007)


@mau_vat("cai-bua", ao=.4)
def _(k):
    with k.tai(0, 0, -.45):
        with k.chat("go"):
            k.hop(GO_CU, 0, .3, 0, 1.3, .095, .1, vat=.014, chia=.25)
            k.hop(GO_CU2, 0, .355, 0, 1.0, .02, .07, vat=.005)
        with k.chat("go-tron"):
            for i in range(11):
                x = (i - 5) * .115
                k.ong(tron("#6b4c30", "#7d5c3a", (i * 7 % 5) / 5), [(x, .38 + .012 * (i % 3), 0), (x, .25, .0), (x, .08, .012), (x, 0, .02)], [.014, .018, .015, .005], 7)
            for s in (-1, 1):  # gọng kéo chúi xuống đất
                P = noi_suy([(s * .36, .33, -.09), (s * .36, .34, .1), (s * .37, .3, .5), (s * .4, .17, .95), (s * .43, .025, 1.32)], 3)
                k.ong(GO, P, np.linspace(.031, .022, len(P)), 8)
                P = noi_suy([(s * .27, .32, 0), (s * .27, .55, -.06), (s * .28, .78, -.16), (s * .26, .93, -.2)], 3)
                k.ong(GO_CU, P, np.linspace(.026, .019, len(P)), 8)
            k.ong(GO_SANG, [(-.42, .9, -.19), (0, .915, -.195), (.42, .9, -.19)], [.019, .022, .019], 8)
            k.ong(GO, [(-.45, .24, .7), (.45, .24, .7)], .018, 7)
        for s in (-1, 1):
            buoc(k, (s * .36, .335, .0), (0, .05, 1), .036, 4, .005)
            buoc(k, (s * .265, .908, -.194), (1, 0, 0), .026, 4, .004)
            buoc(k, (s * .385, .24, .7), (1, 0, 0), .027, 4, .004)
        with k.chat("tranh", co=.5):  # thừng cuộn vắt trên thân bừa
            for i in range(5):
                k.vanh(DAY, .1 + .006 * i, .42 - .004 * i, .075, .085 + .004 * i, .006, rx=1.25 + .05 * i, rz=.08 * i, canh=16, ngang=5)


# ===== QUẠT HÒM, XE CÚT KÍT =====
@mau_vat("quat-hoa", ao=.5)
def _(k):
    C, R, W = (-.45, .84), .4, .23
    vien = [(C[0] + R * math.cos(a), C[1] + R * math.sin(a)) for a in np.linspace(math.pi / 2, 1.5 * math.pi, 19)] + [(-.12, .47), (.95, .64), (.95, 1.22)]
    lo = [(C[0] + .15 * math.cos(a), C[1] + .15 * math.sin(a)) for a in np.linspace(math.pi, 0, 13)]
    cat = lambda y: [p for p in vien if (p[1] - C[1]) * y > 1e-6]
    phai, trai = (.95, C[1]), (C[0] - R, C[1])
    tren = [phai, (.95, 1.22), *cat(1)[:-1], trai, *lo]
    duoi = [trai, *cat(-1), phai, *[(x, 2 * C[1] - y) for x, y in lo[::-1]]]
    for z in (W - .018, -W):  # hai vách, có lỗ hút gió
        mieng(k, tren, z, .018, GO_SANG, "go", GO_CU2)
        mieng(k, duoi, z, .018, "#9c6636", "go", GO_CU2)
    P = np.array(vien[:-1] + [vien[-1]])
    for d, s in ((0, 1), (.02, -1)):  # vỏ bao quanh, hở đầu ra trấu
        Q = [*vien[-1:], *vien[:-1]]
        tam_ = np.array(C)
        V = []
        for p in Q:
            r = np.array(p) - tam_
            e = r / np.linalg.norm(r) * d if p[0] < -.1 else np.array([0, d if p[1] > .9 else -d])
            V += [(p[0] - e[0], p[1] - e[1], -W + .006), (p[0] - e[0], p[1] - e[1], W - .006)]
        with k.chat("go", huong="z"):
            k.them(V, [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2][::s] for i in range(len(Q) - 1)], mau(GO_SANG) * (.95 if s > 0 else .55))
    with k.chat("go"):
        for z in (-W - .008, W + .008):  # nẹp khung, chân
            for x in (-.76, .72):
                k.hop(GO_CU2, x, .55, z + .02 * np.sign(z), .055, 1.1 if x < 0 else 1.16, .04, vat=.006)
            k.hop(GO_CU2, -.02, .2, z + .02 * np.sign(z), 1.5, .05, .035, vat=.006)
            k.hop(GO_CU, .3, 1.2, z + .006 * np.sign(z), 1.32, .045, .02, vat=.004)
            k.hop(GO_CU, .42, .575, z + .006 * np.sign(z), 1.07, .045, .02, rz=.157, vat=.004)
        for x in (-.76, .72):
            k.hop(GO_CU2, x, .26, 0, .045, .045, .5, vat=.006)
        # phễu đổ thóc
        for (x, z), ry, w in (((.24, 0), 0, 0),):
            a, b, y0, y1, c, d = .3, .27, 1.23, 1.56, .11, .17
            T, B = [(-a, y1, b), (a, y1, b), (a, y1, -b), (-a, y1, -b)], [(-c, y0, d), (c, y0, d), (c, y0, -d), (-c, y0, -d)]
            for i in range(4):
                j = (i + 1) % 4
                Q = np.array([B[i], B[j], T[j], T[i]]) + (x, 0, 0)
                k.them(Q, [[0, 1, 2, 3]], tron(GO_SANG, GO, i % 2)).them(Q * (1, 1, 1) + (np.array([0, 0, -.014 if i == 0 else .014 if i == 2 else 0]) + (-.014 if i == 1 else .014 if i == 3 else 0, 0, 0)), [[3, 2, 1, 0]], mau(GO) * .7)
            for s in (-1, 1):
                k.hop(GO_CU2, x, y1, s * b, 2 * a + .05, .035, .035, vat=.006).hop(GO_CU2, x + s * a, y1, 0, .035, .035, 2 * b, vat=.006)
                k.hop(GO_CU2, x + s * .12, 1.245, 0, .03, .05, 2 * W + .02, vat=.005)
    with k.tai(.24, 1.45, 0):  # thóc trong phễu
        with k.chat("hat", co=.12):
            k.them([(-.22, 0, .22), (.22, 0, .22), (.22, 0, -.22), (-.22, 0, -.22), (0, .06, 0)], [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]], THOC)
    with k.chat("go"):  # guồng quạt bốn cánh và trục
        for i in range(4):
            a = i * math.pi / 2 + .4
            k.hop(GO_SAM, C[0] + .17 * math.cos(a), C[1] + .17 * math.sin(a), 0, .3, .016, .36, rz=a, vat=.003)
    with k.chat("go-tron"):
        k.ong(GO_CU2, [(*C, -W - .03), (*C, W + .05)], .026, 9)
        k.ong(GO, [(C[0] + .16, C[1] - .16, W + .09), (C[0] + .16, C[1] - .16, W + .22)], [.017, .02], 8)
    with k.chat("go"):
        for z in (-1, 1):
            k.hop(GO_CU2, *C, z * (W + .012), .05, .34, .022, vat=.004)
    with k.chat("thep"):
        k.ong(SAT, [(*C, W + .02), (*C, W + .075), (C[0] + .02, C[1] - .02, W + .085), (C[0] + .16, C[1] - .16, W + .085), (C[0] + .16, C[1] - .16, W + .2)], .011, 7)
    with k.tai(.3, .55, .2, rx=.62):  # máng thóc chắc chảy ra trước
        with k.chat("go"):
            k.hop(GO_SANG, 0, 0, .14, .3, .016, .44, vat=.003)
            for s in (-1, 1):
                k.hop(GO_CU, s * .15, .035, .14, .016, .09, .44, vat=.003)
        with k.chat("hat", co=.12):
            k.hop(THOC, 0, .015, .15, .26, .02, .4, vat=.008)
    with k.tai(.3, 0, .58):
        nia(k, .27, .045, 22)
        with k.tai(y=.012):
            dong_hat(k, .2, .13, THOC, 200)


def banh_go(k, r=.27, w=.05, nan=8):
    """Bánh xe gỗ nan hoa đai sắt, trục theo x, tâm ở gốc."""
    with k.tai(rz=math.pi / 2):
        with k.chat("go-tron"):
            tien_tho(k, [mau(GO_CU) * t for t in (.9, .9, 1.05, 1.05, .9)], [(-w / 2, r * .76), (-w / 2, r * .97), (w / 2, r * .97), (w / 2, r * .76), (-w / 2, r * .76)], 32)
            k.tien(GO_CU2, [(-w * 1.1, .034), (-w * .6, .055), (w * .6, .055), (w * 1.1, .034)], 14)
            for i in range(nan):
                a = i * TAU / nan
                k.ong(GO, [(math.sin(a) * .045, 0, math.cos(a) * .045), (math.sin(a) * r * .8, 0, math.cos(a) * r * .8)], [.018, .014], 6)
        with k.chat("thep"):
            tien_tho(k, SAT, [(-w * .52, r * .96), (-w * .52, r), (w * .52, r), (w * .52, r * .96)], 32)


def bao_tai(k, L=.62, w=.17, h=.12, c="#a88e60"):
    """Bao tải đay đầy thóc nằm dọc z, miệng túm dây."""
    V, F = loft([(h * .95, -L / 2, w * .72, h * .55, h * .75), (h, -L * .42, w * .92, h * .85, h * .9), (h, -L * .1, w, h * 1.05, h * .97), (h, L * .22, w * .97, h, h * .95), (h, L * .4, w * .7, h * .62, h * .8), (h * 1.05, L * .47, .035, .03, .03), (h * 1.1, L * .52, .07, .035, .035), (h * 1.1, L * .56, .085, .03, .03)], 20, 3, 2.5)
    V = V * (1 + .025 * np.sin(V[:, :1] * 40 + V[:, 2:] * 23))
    with k.chat("vai", co=.35):
        k.them(V, F, mau(c) * loang(V, .09, .13)[:, None])
        k.C[-1][-22:] = mau(c) * .7
    buoc(k, (0, h * 1.05, L * .47), (0, .1, 1), .036, 3, .004)


@mau_vat("xe-cut-kit", ao=.4)
def _(k):
    y = lambda z: .335 - .19 * (z - .7)  # cao độ hai càng, dốc xuống phía bánh
    with k.tai(0, 0, 0, ry=-math.pi / 2):
        with k.tai(0, .27, .66):
            banh_go(k)
            with k.chat("thep"):
                k.ong(SAT, [(-.15, 0, 0), (.15, 0, 0)], .013, 8)
        for s in (-1, 1):
            thanh_uon(k, GO_CU, [(s * .115, y(.86), .86, .02, .024, .024), (s * .115, y(.66), .66, .026, .035, .035), (s * .16, y(.3), .3, .028, .036, .036), (s * .25, y(-.4), -.4, .027, .034, .034), (s * .29, y(-.75), -.75, .022, .026, .026), (s * .3, y(-1.0) - .01, -1.0, .019, .02, .02)], 3, 10)
            with k.chat("go"):
                k.hop(GO_CU2, s * .115, .3, .66, .035, .09, .09, vat=.008)
            with k.chat("go-tron"):  # chân chống
                k.ong(GO_CU2, [(s * .235, y(-.32) + .02, -.32), (s * .27, 0, -.38)], [.026, .022], 7)
                k.ong(GO, [(s * .19, y(.02), .02), (s * .255, .13, -.35)], .014, 6)
        with k.chat("go-tron"):
            k.ong(GO, [(-.255, .13, -.35), (.255, .13, -.35)], .015, 6)
        with k.chat("go"):  # sàn nan
            for i in range(8):
                z = .28 - i * .1
                k.hop(tron(GO, GO_SANG, (i * 3 % 5) / 5), 0, y(z) + .046, z, .4 + .025 * i, .022, .08, rx=.19, vat=.004)
        with k.chat("go-tron"):  # thành chắn trước
            for x in (-.15, -.05, .05, .15):
                k.ong(GO, [(x, y(.33) + .02, .33), (x * 1.1, y(.33) + .44, .43)], .013, 6)
            for h, w in ((.2, .2), (.42, .215)):
                k.ong(GO_CU2, [(-w, y(.33) + h, .33 + h * .24), (w, y(.33) + h, .33 + h * .24)], .017, 7)
        for x, dy, z, ry in ((-.13, .055, -.06, .05), (.14, .055, -.09, -.08), (0, .245, -.07, .12)):
            with k.tai(x, y(z) + dy, z, rx=.19, ry=math.pi + ry):
                bao_tai(k, .66, .135, .1)
        for z in (.1, -.24):  # thừng ràng hàng
            with k.chat("tranh", co=.5):
                k.ong(DAY, noi_suy([(-.23, y(z), z), (-.275, y(z) + .15, z), (-.13, y(z) + .37, z), (0, y(z) + .462, z), (.13, y(z) + .37, z), (.285, y(z) + .15, z), (.24, y(z), z)], 3), .007, 5)
        with k.chat("vai"):  # đai quàng vai
            k.ong("#6a5a44", noi_suy([(-.297, y(-.9), -.9), (-.27, .45, -.95), (-.12, .33, -1.0), (.1, .32, -1.0), (.26, .44, -.95), (.297, y(-.9), -.9)], 4), .016, 6, det=.25)


# ===== CUỐC LIỀM =====
def luoi_mieng(k, P, day, c="#77726a"):
    """Lưỡi sắt phẳng, mép mài sáng."""
    mieng(k, P, -day / 2, day, c, "thep", "#a5a29a")


@mau_vat("bo-cuoc-liem", ao=.35)
def _(k):
    for s in (-1, 1):  # giá tre hai chân chữ A
        for t in (-1, 1):
            cay_tre(k, (s * .72, 0, t * .27 - .05), (s * .68, 1.22, -t * .03 - .05), .024, 4)
        buoc(k, (s * .68, 1.13, -.05), (1, 0, 0), .038, 5, .005)
        cay_tre(k, (s * .71, .22, -.3), (s * .71, .22, .2), .017, 3)
    cay_tre(k, (-.84, 1.17, -.05), (.84, 1.17, -.05), .024, 6)
    cay_tre(k, (-.8, .24, -.245), (.8, .24, -.245), .02, 6)

    def can(x, L=1.36, r=.017, c=GO, z0=.33, nga=0.0):
        """Khung toạ độ dọc cán: gốc ở chân, y chạy lên theo cán, dựa vào xà trên."""
        return k.tai(x, 0, z0, rx=-math.atan2(z0 + .005, 1.17), rz=nga)

    with can(-.5, nga=-.05):  # cuốc
        with k.chat("go-tron"):
            k.ong(GO_SANG, noi_suy([(0, .05, 0), (.004, .5, 0), (-.004, 1.0, 0), (0, 1.4, 0)], 3), .0165, 8)
        with k.tai(0, .12, .0, rx=1.2), k.chat("thep"):
            k.tien(SAT, [(-.035, .027), (.035, .03)], 14)
        with k.tai(0, .115, .01, rx=.0):
            tam_cong(k, lambda u, v: ((u - .5) * (.11 + .06 * v), .03 - .1 * v - .03 * v * v, .02 + .2 * v), 4, 6, lambda u, v: mau("#6c6760") * (1.5 if v > .9 else 1), "thep", .007)
            tam_cong(k, lambda u, v: ((.5 - u) * (.11 + .06 * v), .022 - .1 * v - .03 * v * v, .02 + .2 * v), 4, 6, lambda u, v: mau("#6c6760") * (1.5 if v > .9 else .8), "thep", .001)
    with can(-.17, nga=.03):  # xẻng lá đề
        with k.chat("go-tron"):
            k.ong(GO, noi_suy([(0, .3, -.012), (0, .7, 0), (0, 1.32, 0)], 3), .0165, 8)
            k.ong(GO, [(-.055, 1.33, 0), (.055, 1.33, 0)], .016, 8)
        def xeng(u, v):
            w = .115 * (1 - max(0, (v - .55) / .45) ** 2.4) ** .5 * (1 if v > .06 else .86)
            x = (2 * u - 1)
            return x * w, .32 - .32 * v, .02 * math.sin(v * 2.6) + .024 * x * x
        tam_cong(k, lambda u, v: xeng(1 - u, v * .985), 8, 10, lambda u, v: mau("#716c65") * (1.5 if v > .93 else 1), "thep", .005)
        with k.chat("thep"):
            k.ong(SAT, [(0, .25, .003), (0, .31, -.008), (0, .46, -.008)], [.012, .021, .022], 9)
    with can(.17, nga=-.02):  # cào răng
        with k.chat("go-tron"):
            k.ong(TRE, noi_suy([(0, .1, 0), (.003, .7, 0), (0, 1.42, 0)], 3), .016, 8)
        with k.chat("go"):
            k.hop(GO_CU2, 0, .1, 0, .42, .045, .05, vat=.008)
        with k.chat("thep"):
            for i in range(9):
                x = (i - 4) * .048
                k.ong(SAT, [(x, .1, .02), (x, .092, .07), (x, .05, .105), (x, .0, .115)], [.006, .006, .005, .002], 5)
    with can(.47, nga=.05):  # mai đào đất lưỡi dài
        with k.chat("go-tron"):
            k.ong(GO_SANG, noi_suy([(0, .28, 0), (0, .8, .003), (0, 1.3, 0)], 3), .018, 8)
        luoi_mieng(k, [(-.055, .0), (.055, 0), (.066, .2), (.06, .3), (.022, .34), (-.022, .34), (-.06, .3), (-.066, .2)], .008)
        with k.chat("thep"):
            k.tien(SAT, [(.29, .02), (.4, .023)], 12)
    for x, ry in ((-.33, .25), (.03, -.2), (.32, .15)):  # liềm treo xà trên
        with k.tai(x, 1.19, -.012, ry=ry, rz=.12):
            with k.chat("go-tron"):
                k.ong(GO_SANG, [(.12, -.2, 0), (.105, -.17, 0), (.06, -.085, 0), (.045, -.055, 0)], [.009, .0145, .013, .01], 8)
            q = np.linspace(0, 1, 13)
            A = [(.046 - .015 * t + .115 * math.sin(t * 3.9) * (.5 + .5 * t) * -1, -.055 + .02 + .2 * (1 - math.cos(t * 2.5)) * .5, 0) for t in q]
            A = np.array(A)
            T = np.gradient(A, axis=0)
            T /= np.linalg.norm(T, axis=1, keepdims=True)
            N = np.stack([-T[:, 1], T[:, 0]], 1) * (.024 * np.sin(np.minimum(1, (1 - q) * 1.6 + .03) * math.pi / 2))[:, None]
            luoi_mieng(k, [*map(tuple, A[:, :2]), *map(tuple, (A[:, :2] - N)[::-1])], .003)


# ===== BẾP =====
@mau_vat("ong-dau-rau", ao=.2)
def _(k):
    n, m = 26, 4
    with k.chat("dat", co=.3):  # nền tro
        V = [(math.sin(i * TAU / n) * .33 * q * rng.uniform(.93, 1.05), .001 + .028 * (1 - q) ** .7, math.cos(i * TAU / n) * .31 * q * rng.uniform(.93, 1.05)) for q in (1, .72, .4) for i in range(n)] + [(0, .03, 0)]
        k.them(V, [[j * n + i, j * n + (i + 1) % n, j * n + n + (i + 1) % n, j * n + n + i] for j in range(2) for i in range(n)] + [[2 * n + i, 2 * n + (i + 1) % n, 3 * n] for i in range(n)], np.array([mau(c) * rng.uniform(.85, 1.1) for c in ["#8d8274"] * n + ["#7a746c"] * n + ["#4a4541"] * n + ["#3a3633"]]))
    for i in range(3):  # ba ông đầu rau chụm đầu
        with k.tai(ry=i * TAU / 3 + math.pi):
            V, F = loft([(0, .0, .2, .062, .055, .05), (0, .05, .197, .06, .052, .05), (0, .11, .178, .05, .046, .044), (0, .165, .148, .043, .043, .038), (0, .2, .122, .035, .03, .034), (0, .212, .11, .015, .012, .016)], 14, 3, 2.3)
            c = np.array([tron("#9a6a4a", "#2c2420", float(np.clip((.21 - v[2]) * 9, 0, .85))) for v in V])
            with k.chat("dat-nung", co=.5):
                k.them(V, F, c * loang(V, .04, .12)[:, None])
    with k.tai(0, .178, 0):
        noi_dat(k, .15, .185, den=.85)
    for i, (a, L) in enumerate(((.05, .5), (.35, .42), (-.3, .46), (.18, .4), (-.12, .36))):  # củi chụm, đầu cháy than
        y = .028 + .024 * (i // 3) * 1.6
        d = np.array([math.sin(a), 0, math.cos(a)])
        t = [0, .16, .24, .3, 1]
        P = [d * (.02 + L * q) + (0, y + .012 * math.sin(q * 5 + i), 0) + np.array([math.cos(a), 0, 0]) * .012 * math.sin(q * 4 + i * 2) for q in t]
        c = np.repeat([mau(q) for q in ("#c8481c", "#2a2320", "#352b24", "#6e5236", "#7a5c3c")], 12, 0)
        with k.chat("vo-cay", co=.4):
            k.ong("#6e5236", P, np.array([.7, 1, 1, 1, .95]) * (.017 + .003 * (i % 3)), 7)
            v = k.V[-1]
            k.C[-1] = np.repeat([mau(q) for q in ("#8a3a1c", "#2a2320", "#352b24", "#6e5236", "#7a5c3c")], len(v) // 5, 0)
    with k.o("sang"), k.chat("nhua"):  # than hồng và lửa
        for i in range(13):
            a, q = i * 2.4, .018 + .022 * (i % 3)
            k.cau("#d8501c", math.sin(a) * q, .036 + .006 * (i % 2), math.cos(a) * q + .01, .013, .009, .011, muc=1)
        for i in range(8):
            a, q = i * 2.4 + .6, .025 + .02 * (i % 3)
            x, z, h = math.sin(a) * q, math.cos(a) * q + .015, .07 + .03 * ((i * 5) % 3)
            for r, c, g in ((.019, "#e06a1e", 1), (.011, "#f0b040", .75)):
                k.ong(c, [(x, .035, z), (x + .003, .035 + h * .3 * g, z), (x - .006 * (-1) ** i, .035 + h * .7 * g, z + .004), (x + .004, .035 + h * g, z)], [r * .7, r, r * .55, .001], 6)
    with k.tai(.34, .018, .1, ry=.25):  # ống thổi lửa tre
        cay_tre(k, (0, 0, -.24), (0, 0, .26), .018, 3, c="#8a7340", c2="#a48a4c")
        with k.chat("son"):
            k.tru("#1d1712", 0, 0, .261, .011, .011, .002, 10)
            k.C[-1][:] = mau("#1d1712")
    with k.tai(-.35, .008, .1, ry=-.22), k.chat("go-tron"):  # đôi đũa cả
        for s in (-1, 1):
            k.ong("#a8804e", [(s * .017, .0, -.19), (s * .017, 0, .02), (s * .017, 0, .17), (s * .017, 0, .2)], [.009, .011, .017, .009], 6, det=.45)


# ===== GỐM BÁT TRÀNG =====
def gom(k, prof, c, vach=(), n=32, trong=None, sai=.004, dot=3):
    """Đồ gốm tiện tròn men bóng: prof = [(y, r)] ngoài từ dưới lên; vach = [(y, dày, màu)]; trong = [(y, r)] lòng, từ miệng xuống."""
    P = [tuple(q) for q in noi_suy(prof, dot)]
    M = [next((mau(q) for y0, d, q in vach if abs(y - y0) < d), mau(c)) * rng.uniform(1 - sai * 4, 1 + sai * 4) for y, _ in P]
    T = list(trong or [])
    with k.chat("men"):
        tien_tho(k, M + [mau(c) * (.85 if i == 0 else .5) for i in range(len(T))], P + T, n)


def hoa_lam(k, R, y0, h, so, c=LAM, c2="#5f7fb2"):
    """Cành cúc dây vẽ lam quanh thân gốm; R(y) là bán kính."""
    with k.chat("men"), k.chi("gan"):
        for i in range(so):
            a0, q = i * TAU / so, np.linspace(0, 1, 9)
            yy, aa = y0 + h * q, a0 + .3 * np.sin(q * 6)
            rr = np.array([R(y) for y in yy]) + .0005
            k.ong(c, np.stack([np.sin(aa) * rr, yy, np.cos(aa) * rr], 1), .0016, 4, det=.5)
            for t, d, s in ((.15, .2, .7), (.5, -.02, 1.15), (.85, .2, .7)):
                y, a = y0 + h * t, a0 + d
                nn = np.array([math.sin(a), .1, math.cos(a)])
                r = R(y) + .0006
                ct.bong(k, (math.sin(a) * r, y, math.cos(a) * r), nn, h * .17 * s, 7, c, c2, rong=.75, ngua=.02, dot=1)


def binh_lam(k, cao=.42):
    s = cao / .3
    P = [(0, .036), (.006, .038), (.03, .034), (.08, .046), (.14, .068), (.18, .073), (.21, .062), (.235, .038), (.26, .029), (.28, .034), (.295, .047), (.3, .047)]
    with k.tai(s=s):
        gom(k, P, SU, ((.004, .005, LAM), (.045, .003, LAM), (.2, .005, LAM), (.236, .004, "#5f7fb2"), (.297, .005, LAM)), trong=[(.298, .04), (.26, .022)])
        hoa_lam(k, lambda y: np.interp(y, [q[0] for q in P], [q[1] for q in P]) + .0012, .075, .105, 5)


@mau_vat("chong-bat-trang", ao=.2)
def _(k):
    with k.chat("go"):  # kệ gỗ thấp
        for i in range(4):
            k.hop(tron(GO_CU, GO, i % 3 / 2), 0, .085, (i - 1.5) * .152, 1.04, .024, .145, vat=.004)
        for x in (-.42, 0, .42):
            k.hop(GO_CU2, x, .037, 0, .06, .072, .58, vat=.005)
    with k.tai(0, .097, 0):
        with k.tai(-.36, 0, -.13):  # vại men nâu có nắp
            gom(k, [(0, .115), (.01, .12), (.08, .155), (.18, .178), (.28, .165), (.34, .13), (.352, .128), (.366, .143), (.375, .142)], MEN_NAU, ((.3, .008, "#8a5c30"), (.366, .008, "#7a4a26")), sai=.03)
            gom(k, [(.374, .152), (.384, .155), (.4, .12), (.414, .05), (.42, .022), (.43, .02), (.44, .034), (.452, .03), (.455, .0)], "#6e4526", dot=2, n=28)
            with k.chat("men"), k.chi("gan"):  # men chảy
                for i in range(15):
                    a, L = i * TAU / 15 + rng.uniform(-.1, .1), rng.uniform(.03, .11)
                    q = np.linspace(0, 1, 5)
                    y = .295 - L * q
                    r = np.interp(y, [.18, .28, .34], [.178, .165, .13]) + .0006
                    k.ong("#8f6234", np.stack([math.sin(a) * r, y, math.cos(a) * r], 1), [.008, .006, .005, .006, .003], 5, det=.3)
        with k.tai(.0, 0, -.16):
            binh_lam(k, .5)
        with k.tai(.34, .02, -.2, rx=-.22):  # đĩa lớn dựng trên giá
            with k.chat("go-tron"):
                for s in (-1, 1):
                    k.ong(GU, [(s * .08, -.018, .1), (s * .08, .0, .05), (s * .075, .01, .015), (s * .07, .2, -.03)], .008, 6)
                    k.ong(GU, [(s * .08, -.012, .055), (s * .08, .035, .058)], .007, 6)
                k.ong(GU, [(-.09, .0, .03), (.09, .0, .03)], .007, 6)
            with k.tai(0, .185, .03, rx=math.pi / 2), k.chat("men"):
                R = .18
                tien_tho(k, [SU, SU, LAM, SU, LAM, LAM, SU, SU, "#5f7fb2", SU, SU], [(0, R * .5), (.028, R * .97), (.03, R), (.027, R * .96), (.0245, R * .92), (.022, R * .86), (.0195, R * .82), (.008, R * .62), (.0072, R * .6), (.007, R * .57), (.0068, 0)], 40)
                with k.chi("gan"):
                    ct.bong(k, (0, .0075, 0), (0, 1, 0), .058, 9, LAM, "#7f9ac4", rong=.6, ngua=.03)
                    ct.bong(k, (0, .0095, 0), (0, 1, 0), .032, 7, "#24407a", "#5f7fb2", rong=.7, ngua=.1)
                    for i in range(8):
                        a = i * TAU / 8
                        ct.la(k, (math.sin(a) * .062, .0075, math.cos(a) * .062), (math.sin(a + .5), .05, math.cos(a + .5)), .045, .02, LAM, "#5f7fb2", cong_=0, dot=2)
                        ct.bong(k, (math.sin(a) * .133, .0165, math.cos(a) * .133), (-.35 * math.sin(a), 1, -.35 * math.cos(a)), .018, 5, LAM, "#7f9ac4", rong=.8, ngua=.02, dot=1)
        with k.tai(-.12, 0, .15):  # chồng bát
            for i in range(6):
                k_ = i * .0235
                with k.tai(.0015 * math.sin(i * 3), k_, .0015 * math.cos(i * 2)), k.chat("men"):
                    if i < 5:
                        tien_tho(k, [SU, SU, SU, LAM, "#5f7fb2", SU, LAM, SU, SU], [(0, .032), (.008, .033), (.022, .053), (.028, .057), (.034, .061), (.048, .069), (.056, .073), (.0575, .0735), (.057, .066)], 26)
                    else:
                        bat_su(k, 0, 0, 0, .0735, .0575)
        with k.tai(.12, 0, .16):  # chồng đĩa
            for i in range(9):
                with k.tai(.002 * math.sin(i * 2.3), i * .0105, .002 * math.cos(i * 1.7)), k.chat("men"):
                    if i < 8:
                        tien_tho(k, [SU, SU, "#5f7fb2", LAM, SU], [(0, .062), (.004, .066), (.0135, .1), (.0175, .111), (.017, .1)], 26)
                    else:
                        dia_su(k, 0, 0, 0, .111, .018)
                        with k.chi("gan"):
                            ct.bong(k, (0, .0072, 0), (0, 1, 0), .04, 7, LAM, "#7f9ac4", rong=.6, ngua=.02)
        with k.tai(.36, 0, .12, ry=.5):  # ấm tích men lam quai mây
            P = [(0, .06), (.006, .064), (.05, .09), (.1, .095), (.14, .078), (.158, .05), (.166, .048)]
            gom(k, P, SU, ((.004, .004, LAM), (.142, .006, LAM), (.166, .004, LAM)))
            gom(k, [(.164, .053), (.17, .054), (.184, .03), (.19, .01), (.198, .014), (.205, .01), (.207, 0)], SU, ((.17, .003, LAM), (.2, .006, LAM)), dot=2, n=20)
            hoa_lam(k, lambda y: np.interp(y, [q[0] for q in P], [q[1] for q in P]) + .0012, .03, .08, 5)
            with k.chat("men"):
                k.ong(SU, noi_suy([(.08, .06, 0), (.115, .075, 0), (.135, .115, 0), (.155, .148, 0)], 3), np.linspace(.019, .009, 10), 9)
                for s in (-1, 1):
                    k.vanh(SU, s * .06, .152, 0, .012, .004, rx=math.pi / 2, canh=10, ngang=5)
            with k.chat("go-tron"):
                k.ong("#6a4a2c", noi_suy([(-.06, .162, 0), (-.068, .22, 0), (0, .268, 0), (.068, .22, 0), (.06, .162, 0)], 4), .0055, 7)
        with k.tai(-.36, 0, .17):  # nậm rượu men nâu và chén
            gom(k, [(0, .036), (.006, .04), (.03, .056), (.055, .058), (.08, .042), (.1, .018), (.13, .013), (.15, .017), (.156, .021)], "#6b4424", ((.09, .004, "#a07038"), (.154, .004, "#a07038")), n=24, trong=[(.156, .016), (.14, .009)])
            for x, z in ((.085, .03), (.075, -.035)):
                bat_su(k, x, 0, z, .023, .026, "#7a5230", "#a07038")


# ===== ĐỒ BẮT CÁ =====
def ho_do(k, f, vong, so=36, dot=7, w=.007, r=.0045, c=(NAN, NAN2)):
    """Thân đó, lờ, nơm: nan vót chạy dọc, các vòng nẹp ở những độ cao trong `vong`."""
    nan_doc(k, f, so, dot, w, .003, c)
    for v in vong:
        vong_nan(k, f, v, r)


def hom(k, y, r, sau, so=22):
    """Hom: phễu nan chụm vào trong, cá vào mà không ra được. Miệng hom ở độ cao y, chúc xuống theo -y."""
    f = xoay_tron([(y - sau, r * .16), (y - sau * .6, r * .34), (y - sau * .2, r * .74), (y, r)])
    nan_doc(k, f, so, 3, .007, .002, ("#a5854c", "#7d5e33"), 9)
    f2 = lambda u, v: f(-u, v)
    nan_doc(k, f2, so, 3, .007, .001, ("#a5854c", "#7d5e33"), 9)


def gio_ca(k):
    """Giỏ cá bụng phình cổ thắt, đan kín, quai thừng và nắp hom."""
    P = [(0, .1), (.03, .125), (.1, .158), (.17, .155), (.235, .115), (.27, .083), (.3, .083), (.325, .1)]
    dan(k, xoay_tron(P, 2.4), 44, 16, e=.0014)
    with k.chat("go-tron"):
        tien_tho(k, mau(NAN2) * .5, [(.008, .1), (.0081, 0)], 16)
    cap(k, .322, .098, .008, .018, 10)
    vong_nan(k, xoay_tron(P), .82, .005)
    hom(k, .318, .09, .09, 18)
    with k.chat("tranh", co=.4):
        k.ong(DAY, noi_suy([(-.09, .29, .01), (-.15, .33, .05), (-.19, .2, .11), (-.2, .06, .15), (-.13, .008, .21), (.02, .008, .22), (.15, .02, .19), (.19, .16, .1), (.15, .3, .04), (.09, .29, .01)], 4), .006, 5)


@mau_vat("no-ca", ao=.3)
def _(k):
    with k.tai(-.24, 0, -.1):  # nơm úp cá
        f = xoay_tron([(0, .3), (.12, .283), (.28, .235), (.42, .155), (.52, .095), (.56, .09)])
        ho_do(k, f, (.1, .3, .5, .7, .86), 46, 7, .0075, .005)
        with k.chat("go-tron"):
            k.vanh(NEP, 0, .56, 0, .092, .013, canh=22, ngang=6)
        for i in range(8):
            a = i * TAU / 8
            buoc(k, (math.sin(a) * .092, .56, math.cos(a) * .092), (math.cos(a), 0, -math.sin(a)), .015, 2, .004, "#c9b078")
    with k.tai(.24, 0, .2, ry=.4):
        gio_ca(k)
    with k.tai(.36, 0, -.2, rx=-.1):  # đó đứng dựa
        f = xoay_tron([(0, .11), (.1, .118), (.35, .108), (.6, .07), (.74, .03), (.8, .042)])
        ho_do(k, f, (.03, .25, .47, .68, .9), 30, 7, .0085, .0045, ("#a88a50", "#84652f"))
        buoc(k, (0, .74, 0), (0, 1, 0), .036, 5, .004)
    with k.tai(-.2, .115, .36, rz=math.pi / 2, ry=.12):  # lờ nằm, miệng hom quay ra
        with k.tai(y=-.25):
            f = xoay_tron([(0, .102), (.1, .112), (.25, .114), (.4, .112), (.5, .104)])
            ho_do(k, f, (.02, .26, .5, .74, .98), 34, 4, .008, .0045)
            for y, chieu in ((.5, 1), (0, -1)):
                with k.tai(y=y, rx=0 if chieu > 0 else math.pi):
                    hom(k, 0, .1, .17)


@mau_vat("lo-dom", ao=.35)
def _(k):
    """Đó và đơm dài thuôn gác trên cọc bắt chéo."""
    for x in (-.42, .42):
        for s in (-1, 1):
            cay_tre(k, (x + .02 * s, 0, s * .16 - .05), (x - .02 * s, .56, -s * .13 - .05), .015, 3)
        buoc(k, (x, .3, -.05), (0, 1, .2), .026, 5, .005)
    with k.tai(-.72, .446, -.05, rz=-math.pi / 2 + .02):  # đó dài gác cọc, miệng bên trái, đuôi túm
        f = lambda u, v: xo(u, 1 - v)
        P = [(0, .132), (.08, .124), (.4, .118), (.85, .098), (1.2, .06), (1.36, .026), (1.44, .03), (1.5, .042)]
        g = xoay_tron(P)
        ho_do(k, g, (.01, .15, .3, .45, .6, .74, .87), 36, 9, .0085, .005)
        buoc(k, (0, 1.375, 0), (0, 1, 0), .03, 6, .005)
        with k.tai(rx=math.pi):
            hom(k, 0, .125, .26, 24)
    with k.tai(-.5, .125, .33, ry=-.12), k.tai(rz=-math.pi / 2 - .04):  # đơm ngắn, bụng tròn nằm dưới đất
        g = xoay_tron([(0, .09), (.05, .085), (.16, .115), (.42, .122), (.72, .1), (.92, .055), (1.0, .028), (1.07, .04)])
        ho_do(k, g, (.01, .14, .29, .43, .58, .72), 32, 8, .009, .005, ("#a88a50", "#84652f"))
        buoc(k, (0, 1.0, 0), (0, 1, 0), .03, 6, .005)
        with k.tai(rx=math.pi):
            hom(k, 0, .083, .2, 20)


# ===== GÀU TÁT NƯỚC =====
@mau_vat("cai-gau-dai", ao=.4)
def _(k):
    dinh = np.array([0, 2.05, -.1])
    for a in (math.pi, math.pi / 3 + .15, -math.pi / 3 - .15):
        d = np.array([math.sin(a), 0, math.cos(a)])
        cay_tre(k, d * .72 + (0, 0, -.1), dinh + d * -.09 + (0, .16, 0), .028, 6)
    buoc(k, dinh, (0, 1, 0), .068, 6, .007)
    # gàu sòng: lòng máng đan, cán dài, treo giữa giá
    with k.tai(0, .42, .0, ry=math.pi / 2 + .35, rx=-.1):
        def song(u, v):
            a, r = (u - .5) * math.pi * 1.04, np.interp(v, [0, .12, .5, 1], [.05, .1, .145, .165])
            return -math.sin(a) * r, .17 - math.cos(a) * r * 1.05, -.3 + .58 * v
        dan(k, lambda u, v: song(1 - u, v), 16, 20)
        with k.chat("go-tron"):
            for u in (0, 1):
                k.ong(NEP, [song(u, v) for v in np.linspace(0, 1, 7)], .009, 6)
            k.ong(NEP, [song(u, 1) for u in np.linspace(0, 1, 13)], .01, 6)
            k.ong(NEP, [song(u, .0) for u in np.linspace(0, 1, 9)], .012, 6)
            k.ong(NEP, [song(.5, v) - np.array([0, .008, 0]) for v in np.linspace(0, 1, 6)], .009, 6)
            k.ong(GO, [(-.15, .185, .14), (.15, .185, .14)], .012, 7)
        cay_tre(k, (0, .13, .27), (0, .52, -1.15), .02, 6)
        buoc(k, (0, .165, .14), (0, -.27, 1), .025, 4, .004)
        buoc(k, (0, .245, -.15), (0, -.27, 1), .024, 5, .005)
    with k.chat("tranh", co=.5):
        t1 = np.array([.02, .67, -.02])
        for s in (-1, 1):
            k.ong(DAY, [dinh - (0, .05, 0), (s * .02, 1.2, -.05), (.085 + .09 * s * .4, .62, .045 - .14 * s)], .006, 5)
    # gàu dai nằm dưới đất, bốn dây kéo
    with k.tai(.42, .15, .55, ry=-.5, rx=1.12):
        P = [(-.13, .035), (-.1, .085), (-.02, .125), (.08, .15), (.16, .165)]
        dan(k, xoay_tron(P, 1.5), 34, 11)
        cap(k, .16, .165, .01, .022, 12)
        with k.chat("go-tron"):
            k.tien(NEP, [(-.145, .03), (-.125, .045)], 14)
            k.ong(GO, [(-.18, .15, 0), (.18, .15, 0)], .012, 7)
            k.ong(GO, [(0, .15, -.17), (0, .15, .17)], .011, 7)
    with k.chat("tranh", co=.5):
        for s in (-1, 1):
            q = np.linspace(0, 1, 40)
            a = q * TAU * 2.2 + s
            C = np.stack([.0 + s * .16 + np.sin(a) * (.05 + .05 * q), .009 + .008 * (q * 2.2 // 1) + 0 * q, .72 + np.cos(a) * (.05 + .05 * q)], 1)
            noi = noi_suy([tuple(C[-1]), (.2 + s * .06, .02, .7), (.36 + .12 * s, .1, .72 + .03 * s), (.44 + s * .13, .15 + .05, .66 - .06 * s)], 4)
            k.ong(DAY, [*C[:-1], *noi], .0065, 5)
        for s in (-1, 1):
            k.ong(GO, [(s * .16 - .05, .035, .72), (s * .16 + .06, .035, .73)], .012, 7)


# ===== CHUỒNG GÀ =====
@mau_vat("chuong-ga", ao=.4)
def _(k):
    W, D, y0, y1 = .92, .6, .2, .74
    with k.tai(-.34, 0, -.1):
        for sx in (-1, 1):
            for sz in (-1, 1):
                cay_tre(k, (sx * W / 2, 0, sz * D / 2), (sx * W / 2, y1 + (.17 if sz > 0 else .02), sz * D / 2), .021, 4)
        for y in (y0, y1):
            for s in (-1, 1):
                cay_tre(k, (-W / 2 - .04, y, s * (D / 2 + .012)), (W / 2 + .04, y, s * (D / 2 + .012)), .016, 5)
                cay_tre(k, (s * (W / 2 + .012), y + .02, -D / 2 - .04), (s * (W / 2 + .012), y + .02, D / 2 + .04), .016, 4)
        ds = [((x, y0, -D / 2), (x, y1, -D / 2)) for x in np.linspace(-W / 2 + .045, W / 2 - .045, 19)]
        ds += [((s * W / 2, y0, z), (s * W / 2, y1 + .1 * (z / D + .5), z)) for s in (-1, 1) for z in np.linspace(-D / 2 + .045, D / 2 - .045, 12)]
        ds += [((x, y0, D / 2), (x, y1 + .1, D / 2)) for x in np.linspace(-W / 2 + .045, W / 2 - .045, 19) if not -.14 < x < .14]
        que_loat(k, ds, .008, xa=2)
        que_loat(k, [((-W / 2, y0 + .28, s * (D / 2 + .008)), (W / 2, y0 + .28, s * (D / 2 + .008))) for s in (-1,)] + [((s * (W / 2 + .008), y0 + .28, -D / 2), (s * (W / 2 + .008), y0 + .28, D / 2)) for s in (-1, 1)], .008)
        que_loat(k, [((x, y0 + .012, -D / 2), (x, y0 + .012, D / 2)) for x in np.linspace(-W / 2, W / 2, 26)], .011, ("#8f7f48", "#a5955a"), 2)
        for s in (-1, 1):  # khung cửa, cánh cửa kéo lên nửa chừng
            cay_tre(k, (s * .145, y0, D / 2 + .012), (s * .145, y1 + .1, D / 2 + .012), .013, 3)
        que_loat(k, [((x, y0 + .22, D / 2 + .03), (x, y1 + .06, D / 2 + .03)) for x in np.linspace(-.12, .12, 7)] + [((-.145, y, D / 2 + .042), (.145, y, D / 2 + .042)) for y in (y0 + .25, y0 + .48)], .0085, ("#b8a662", "#c9b878"))
        cay_tre(k, (-W / 2 - .04, y1 + .12, D / 2 + .012), (W / 2 + .04, y1 + .12, D / 2 + .012), .016, 5)
        for sx in (-1, 1):
            for sz in (-1, 1):
                buoc(k, (sx * W / 2, y0, sz * D / 2), (0, 1, 0), .03, 4, .004)
                buoc(k, (sx * W / 2, y1 + (.12 if sz > 0 else 0), sz * D / 2), (0, 1, 0), .03, 4, .004)
        mai = lambda u, t: np.array([(u - .5) * (W + .26), y1 + .19 - .21 * t, D / 2 + .15 - (D + .3) * t])
        for j in range(5):  # mái rạ lợp lớp
            t0, t1 = max(0, j / 5 - .04), (j + 1) / 5 + .06
            tam_cong(k, lambda u, v: mai(u, t0 + (t1 - t0) * v) + (0, .034 - .02 * v + .006 * j * 0 + .004 * math.sin(u * 23 + j * 2), 0), 16, 1, lambda u, v: tron("#8a7040", "#b0945a", .5 + .5 * math.sin(u * 37 + j * 5)), "tranh", .024, .5)
        with k.chat("tranh", co=.4), k.chi("gan"):  # tua rạ mép mái
            V, F, C = [], [], []
            for i in range(130):
                u, truoc = rng.uniform(0, 1), i % 2
                p = mai(u, 0 if truoc else 1) + (0, .02, 0)
                d = np.array([rng.uniform(-.02, .02), -rng.uniform(.03, .075), rng.uniform(.01, .05) * (1 if truoc else -1)])
                o = len(V)
                V += [p - (.006, 0, 0), p + (.006, 0, 0), p + d]
                F += [[o, o + 1, o + 2], [o + 3, o + 4, o + 5]]
                V += [p + (.006, -.001, 0), p - (.006, .001, 0), p + d]
                C += [mau("#a88c50") * rng.uniform(.75, 1.2)] * 6
            k.them(V, F, np.array(C))
        for t in (.25, .75):
            a, b = mai(-.0, t) + (-.02, .045, 0), mai(1, t) + (.02, .045, 0)
            cay_tre(k, a, b, .012, 5)
        with k.chat("go"):  # ván lên chuồng
            k.hop(GO_CU, 0, .105, D / 2 + .17, .17, .018, .38, rx=.56, vat=.004)
            for i in range(4):
                q = (i - 1.5) * .075
                k.hop(GO_SANG, 0, .117 - q * math.sin(.56) + .003, D / 2 + .175 + q * math.cos(.56), .17, .012, .014, rx=.56, vat=.002)
    with k.tai(.62, 0, .16):  # lồng úp gà đan mắt cáo
        f = xoay_tron([(0, .36), (.1, .365), (.26, .33), (.4, .245), (.48, .15), (.5, .095)])
        for s in (-1, 1):
            nan_doc(k, lambda u, v, s=s: f(u + s * .2 * v, v), 28, 9, .0085, .002 + .001 * s, (NAN, "#c8ab70"), 12)
        for v in (.02, .2, .4, .6, .8):
            vong_nan(k, f, v, .0045)
        with k.chat("go-tron"):
            k.vanh(NEP, 0, .012, 0, .362, .011, canh=26, ngang=5)
            k.vanh(NEP, 0, .5, 0, .097, .012, canh=20, ngang=5)
    with k.tai(.1, 0, .52), k.chat("dat-nung", co=.4):  # máng nước sành
        tien_tho(k, [mau("#6e4a34") * t for t in (.8, 1, 1.05, 1.05, .8, .6)], [(0, .07), (.01, .08), (.05, .1), (.053, .092), (.02, .075), (.019, 0)], 24)
        with k.chat("nuoc"):
            tien_tho(k, "#6d7a74", [(.04, .088), (.0401, 0)], 24)


chay("dl-do-lang")
