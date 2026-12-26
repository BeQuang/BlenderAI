"""Tranh Quà Noel: xe tuần lộc bay rải quà, hộp quà thả dù, quà vàng, cục than, kẹo gậy.

Chạy: python3 noel.py  rồi  python3 dong_goi.py
"""
from con_vat import *

don_canh()
mac_dinh(nau="long", do="vai", trang="vai", xanh_la="vai")
DO, DO2, KEM, VANG, NAU, NAU2, THAN = "#d92b3a", "#a81c2a", "#fff6e4", "#f2b92e", "#8a5a34", "#6b4226", "#2a2a32"


def dai(k, c, P, w, chat="son", ngang=(0, 0, 1)):
    """Dải ruy băng hai mặt theo đường P, bề rộng w (số hoặc danh sách) theo hướng ngang."""
    P, n = np.array(P, float), np.array(ngang, float)
    W_ = np.broadcast_to(np.asarray(w, float), len(P))
    V = [p + n * s * q / 2 for p, q in zip(P, W_) for s in (-1, 1)]
    F = [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(len(P) - 1)]
    with k.chat(chat):
        k.them(V, F, c).them(V, [f[::-1] for f in F], c)


def hop_qua(k, c, no, o, nap=None):
    """Hộp bìa bọc giấy: nắp rời úp ngoài, ruy băng lụa ôm sát, nơ nhiều vòng."""
    with k.o(o), k.chat("son"):
        k.hop(c, 0, .37, 0, .84, .74, .84, vat=.008)
        k.hop(nap or c, 0, .82, 0, .92, .16, .92, vat=.008)
        with k.chi("gan"):  # mép giấy gấp chéo hai đầu hộp
            for s in (1, -1):
                with k.tai(0, 0, 0, ry=0 if s > 0 else math.pi):
                    k.them([(-.418, .01, .4212), (.418, .01, .4212), (0, .34, .4225)], [[0, 1, 2]], mau(c) * .9)
    with k.chat("son"):  # lụa bóng
        for ry in (0, TAU / 4):
            with k.tai(ry=ry):
                k.hop(no, 0, .37, 0, .12, .75, .852, vat=.003).hop(no, 0, .82, 0, .12, .172, .934, vat=.003)
        k.cau(no, 0, .945, 0, .05, .04, .05, 2)


def no_ruy_bang(k, c, r=.3, cao=.92):
    for i in range(6):  # sáu vòng nơ, hai tầng
        a = i * TAU / 6 + .26
        e = (.62, .95)[i % 2]
        with k.tai(0, cao, 0, ry=a):
            T = np.linspace(0, 1, 11)
            # vòng nơ hình giọt nước, tầng trên dựng cao hơn tầng dưới
            P = [(r * e * math.sin(t * math.pi), .015 + r * (.5 if i % 2 == 0 else .3) * math.sin(t * math.pi) - r * .36 * math.sin(2 * t * math.pi) * (t < 1), 0) for t in T]
            dai(k, c, P, [.035 + .1 * math.sin(t * math.pi) for t in T])
    for a in (.9, 2.6):  # hai đuôi ruy băng rủ
        with k.tai(0, cao, 0, ry=a):
            dai(k, c, [(0, .02, 0), (.12, .04, 0), (.25, .0, .02), (.36, .0, .0), (.44, .012, -.02)], [.03, .07, .08, .08, .08])


k = Khoi("qua-noel")
k.mau_san = {"mau": "#8f2a2c"}
hop_qua(k, "#ffffff", "#d8cba6", "mau")
no_ruy_bang(k, "#d8cba6")
k.xong(ao=.25, dam=.45, tia=8, dat=False, xa=230)

k = Khoi("qua-vang")  # quà vàng có ngôi sao
hop_qua(k, "#d9a93a", "#8f2420", "sang")
no_ruy_bang(k, "#8f2420", .26)
with k.o("sang"):  # sao vát khối hai mặt
    R = [(math.sin(i * TAU / 10) * (.27 if i % 2 == 0 else .11), math.cos(i * TAU / 10) * (.27 if i % 2 == 0 else .11)) for i in range(10)]
    for s in (1, -1):
        for i in range(10):
            a, b = R[i], R[(i + 1) % 10]
            k.them([(0, 1.28, s * .06), (a[0], 1.28 + a[1], 0), (b[0], 1.28 + b[1], 0)], [[0, 2, 1][::s]], ("#f0cc62", "#c99a35")[i % 2])
with k.chat("thep"):
    k.ong("#a88a45", [(0, .94, 0), (0, 1.2, 0)], .008, 6)
k.xong(ao=.25, dam=.3, tia=8, dat=False, xa=260)

k = Khoi("cuc-than")  # đống than đá vỡ góc cạnh, có mặt bóng
rr = np.random.default_rng(3)
from thu_vien import _cau as bau_
def than(x, y, z, r):
    P, F = bau_(3)
    P = np.array(P)
    d, mat_ = np.full(len(P), 1.25), np.zeros(len(P), int)
    sac = rr.uniform(.8, 1.35, 16)
    for m_ in range(15):  # chặt phẳng theo thớ vỡ
        n = rr.normal(size=3); n /= np.linalg.norm(n)
        t = P @ n
        q = np.where(t > .05, float(rr.uniform(.72, 1.0)) / np.maximum(t, .05), 9)
        mat_, d = np.where(q < d, m_ + 1, mat_), np.minimum(d, q)
    P = P * d[:, None] * (r, r * .84, r) + (x, y, z)
    G = np.concatenate([P[f] for f in F])
    k.them(G, [[3 * i, 3 * i + 1, 3 * i + 2] for i in range(len(F))], np.repeat([mau("#1b1b1d") * sac[mat_[f[0]]] for f in F], 3, 0))  # mỗi mặt vỡ một sắc, không lốm đốm từng tam giác
with k.chat("da", co=.35):
    for x, y, z, r in ((0, .31, 0, .32), (.31, .19, .1, .2), (-.28, .18, .14, .19), (.03, .19, -.27, .2)):
        with k.chi("gan"):
            than(x, y, z, r)
        with k.chi("xa"):
            k.cau("#1f1f21", x, y, z, r * .92, r * .78, r * .92, 1)
    for i in range(9):
        a = i * 2.4
        k.cau("#222224", math.cos(a) * .4, .03, math.sin(a) * .34, .05, .035, .045, 1, lech=.2)
k.xong(ao=.25, dam=.6, tia=8, dat=False, xa=300)

k = Khoi("du-qua")  # dù nhỏ sọc, gốc ở mặt hộp quà
with k.chat("vai"):
    for noi, m, s_ in (("gan", 7, 4), ("xa", 3, 1)):
      for i in range(12):
        V, c = [], "#a02a2a" if i % 2 else "#ddd6c4"
        for j in range(m + 1):
            t = j / m  # 0 mép dưới, 1 đỉnh
            g = (1 - t) * 1.45
            for q in range(s_ + 1):
                u = q / s_
                a = (i + u) * TAU / 12
                p = math.sin(u * math.pi)
                r = .955 * math.sin(g) / math.sin(1.45) * (1 + .045 * p * (1 - t * .6)) * (.96 if j == 0 else 1)
                V.append((r * math.cos(a), 1.66 + .72 * math.cos(g) - (.087 * .72) + .045 * p * (j == 0), r * math.sin(a)))
        b_ = s_ + 1
        F = [[j * b_ + q, j * b_ + q + b_, j * b_ + q + b_ + 1, j * b_ + q + 1] for j in range(m) for q in range(s_)]
        F = [f if f[1] < m * b_ else [f[0], f[2], f[3]] for f in F]  # chóp dù khép thành tam giác
        with k.chi(noi):
            k.them(V, F, c).them([(x * .994, y - .006, z * .994) for x, y, z in V], [f[::-1] for f in F], mau(c) * .7)
    k.tien("#8a8578", [(2.32, .06), (2.325, .06), (2.325, .035)], 12, dau=False)
    for i in range(12):
        a = i * TAU / 12
        k.ong("#c9c2ae", [(.93 * math.cos(a), 1.67, .93 * math.sin(a)), (.03 * math.cos(a), 1.02, .03 * math.sin(a))], .005, 3)
    k.ong("#8f7a4e", [(0, .88, 0), (0, 1.04, 0)], .018, 6)
    with k.chi("xa"):
        for i in range(4):
            a = i * TAU / 4
            k.ong("#c9c2ae", [(.93 * math.cos(a), 1.67, .93 * math.sin(a)), (0, .9, 0)], .014, 3)
k.xong(ao=.2, dam=.1, tia=6, dat=False, xa=360)

k = Khoi("tuan-loc")  # tuần lộc đang phi, mặt hướng +z, chân rời sàn
tuan_loc_bay(k)
k.xong(dam=.2, tia=4, dat=False)

k = Khoi("xe-qua")  # xe trượt gỗ sơn đỏ chở bao quà, thành cong hai bên, càng thép uốn
SON, NEP = "#7c211f", "#b08a45"
def thanh(z):  # mép trên thành xe: thấp giữa, vểnh hai đầu
    t = (z + 1.3) / 2.7
    return .86 + .42 * max(0, 1 - t * 2.3) ** 1.6 + .3 * max(0, (t - .62) / .38) ** 1.7
def nua(z, v):  # bề ngang phình theo chiều cao, thon về mũi
    t = max(0, (z - .5) / .95)
    return (.71 + .14 * math.sin(v * 1.9)) * (1 - .22 * t * t)
Z, U = np.linspace(-1.3, 1.4, 15), np.linspace(0, 1, 6)
day = lambda z: .4 + .34 * max(0, (z - .75) / .65) ** 2
with k.chat("go-tron"):
    for s in (1, -1):
        for d, c in ((0, SON), (.045, "#5a2a1e")):  # vỏ ngoài và lòng trong
            V = [(s * (nua(z, v) - d), day(z) + (thanh(z) - day(z)) * v, z) for z in Z for v in U]
            F = [[i * 6 + j, i * 6 + j + 1, i * 6 + j + 7, i * 6 + j + 6] for i in range(14) for j in range(5)]
            k.them(V, [f[::(-1 if (s > 0) == (d > 0) else 1)] for f in F], c)
        k.ong(NEP, [(s * (nua(z, 1) - .02), thanh(z) + .005, z) for z in Z], .026, 7)
    V = [(e * (nua(z, 0)), day(z), z) for z in Z for e in (-1, 1)]
    F = [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(14)]
    k.them(V, F, "#4a2419").them([(x, y + .04, z) for x, y, z in V], [f[::-1] for f in F], "#6d4a32")
    for z, d in ((-1.3, 1), (1.4, -1)):  # vách sau, vách mũi
        V = [(e * nua(z, v), day(z) + (thanh(z) - day(z)) * v, z) for v in U for e in (-1, 1)]
        F = [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(5)]
        k.them(V, F, SON).them(V, [f[::-1] for f in F], SON)
        k.ong(NEP, [(-nua(z, 1), thanh(z), z), (0, thanh(z) + .05, z), (nua(z, 1), thanh(z), z)], .026, 7)
    # ghế nệm người lái
    k.hop("#5a2a1e", 0, .62, .12, 1.42, .3, .4, vat=.01)
with k.chat("vai"):
    k.hop("#6b1f1e", 0, .81, .12, 1.4, .1, .42, vat=.04).hop("#6b1f1e", 0, 1.02, -.1, 1.4, .4, .09, rx=-.12, vat=.035)
with k.chat("dong"):
    for s in (1, -1):  # càng trượt cuộn mũi, trụ uốn
        k.ong(NEP, [(s * .84, .1, -1.45), (s * .84, .05, -1.2), (s * .84, .04, .6), (s * .84, .08, 1.1), (s * .84, .24, 1.5), (s * .84, .5, 1.7), (s * .84, .76, 1.66), (s * .84, .82, 1.48), (s * .84, .7, 1.4), (s * .84, .62, 1.48)], [.03] * 8 + [.026, .02], 8)
        for z in (-.95, -.1, .75):
            k.ong(NEP, [(s * .84, .05, z - .2), (s * .82, .22, z - .07), (s * .68, .44, z)], .02, 6).ong(NEP, [(s * .84, .05, z + .2), (s * .82, .22, z + .07), (s * .68, .44, z)], .02, 6)
        with k.chi("gan"):  # hoa văn cuộn trên thành
            for z0, r in ((-.75, .13), (.0, .1), (.7, .1)):
                P = [(s * (nua(z0, .55) + .012), .66 + math.sin(t) * r * (1 - t / 9), z0 + math.cos(t) * r * (1 - t / 9)) for t in np.linspace(0, 7.5, 18)]
                k.ong("#c39a50", P, .01, 5)
    for z in (-.95, .75):
        k.ong(NEP, [(-.7, .36, z), (.7, .36, z)], .02, 6)
def bao(y0):  # bao vải bố nhăn, căng tròn dưới, túm cổ
    Y = [(0, .3), (.05, .5), (.25, .62), (.55, .63), (.8, .52), (.98, .34), (1.08, .2), (1.14, .16), (1.2, .2), (1.32, .33), (1.36, .3)]
    n = 36
    V = [(math.cos(i * TAU / n) * r * (1 + .05 * math.sin(i * TAU / n * 5 + y * 3) * (y < 1) + (.09 if y > .7 else .025) * math.sin(i * TAU / n * 12)), y0 + y * .92, -.72 + math.sin(i * TAU / n) * r * .82 * (1 + .04 * math.cos(i * TAU / n * 4 + y * 4))) for y, r in Y for i in range(n)]
    F = [[j * n + i, j * n + n + i, j * n + n + (i + 1) % n, j * n + (i + 1) % n] for j in range(len(Y) - 1) for i in range(n)]
    k.them(V, F, "#7a5a3a").them(V[-3 * n:], [f[::-1] for f in F[:2 * n]], "#5a4029")
with k.chat("vai"):
    bao(.5)
    k.vanh("#a98c56", 0, 1.55, -.72, .175, .022, canh=18, ngang=6)
for x, y, z, w, h, c, n_, q in ((-.13, 1.93, -.68, .24, .3, "#35593f", "#c9b27a", .3), (.15, 1.91, -.8, .22, .26, "#34506d", "#d0c8b4", -.4), (.04, 2.07, -.6, .2, .34, "#8a2826", "#c9b27a", .9), (-.4, .72, .72, .42, .36, "#8a2826", "#d0c8b4", .2), (.28, .68, .82, .34, .3, "#35593f", "#c9b27a", -.15)):
    with k.tai(x, y, z, ry=q, rx=.1 if y > 1 else 0):
        with k.chat("son"):
            k.hop(c, 0, 0, 0, w, h, w, vat=.005)
        with k.chat("vai"):
            k.hop(n_, 0, 0, 0, w * .16, h + .008, w + .008, vat=.002).hop(n_, 0, 0, 0, w + .008, h + .008, w * .16, vat=.002)
            for e in (1, -1):
                k.ong(n_, [(0, h / 2, 0), (e * .07, h / 2 + .06, .01), (e * .1, h / 2 + .02, .02), (0, h / 2, 0)], .014, 5, det=.5)
k.xong(ao=.6, dam=.65, tia=8, dat=False)

k = Khoi("keo-gay")  # kẹo gậy cao 2,6 m, sọc xoắn liền thân
T = np.linspace(0, 1, 46)
def tim(t):
    s = t * 3.27
    if s < 1.9:
        return np.array((0, s, 0)), np.array((0, 1, 0))
    a = min((s - 1.9) / .42, 3.3)
    return np.array((.42 - .42 * math.cos(a), 1.9 + .42 * math.sin(a), 0)), np.array((math.sin(a), math.cos(a), 0))
n, V, M = 24, [], []
VO = [(t, 1) for t in T] + [(1, .8), (1, .4), (1, 0)]
VO = [(0, 0), (0, .8)] + VO
for t, e in VO:
    p, h = tim(t)
    u, w = np.array((h[1], -h[0], 0)), np.array((0, 0, 1))
    p = p + h * (.03 * (1 - e) if t == 1 else 0)
    for i in range(n):
        a = i * TAU / n + t * 26  # lưới xoắn theo sọc nên mép sọc sắc
        V.append(p + (u * math.cos(a) + w * math.sin(a)) * .13 * e)
for loai, c in ((0, "#dcd5c6"), (1, "#a32626")):
    F = []
    for j in range(len(VO) - 1):
        for i in range(n):
            do = (i % 12) < 5 or (i % 12) == 8
            if do == bool(loai):
                F.append([j * n + i, j * n + n + i, j * n + n + (i + 1) % n, j * n + (i + 1) % n])
    with k.chat("men"):
        k.them(V, F, c)
k.xong(ao=.4, dam=.3, tia=6, xa=700)
xuat("noel", 1.4)
