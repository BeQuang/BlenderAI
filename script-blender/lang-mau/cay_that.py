"""Cây cối Làng mẫu bản chân thực: cành tự phân nhánh theo khoảng sáng trong tán, cành lá lấy từ la-that-mau.png, vỏ cây là ảnh chụp Poly Haven (CC0).
Mỗi cây ra một file riêng thêm đuôi -that, bản cũ trong do.py vẫn còn.

    python script-blender/lang-mau/cay_that.py [thư mục ảnh Poly Haven]     xuất .glb; có thư mục ảnh thì làm lại vỏ cây
    kéo file này thả vào chay-script.bat                                    xuất cả .blend
"""
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import khoi  # noqa: E402
import numpy as np  # noqa: E402
from khoi import Khoi, dv, mau  # noqa: E402
from la_that import O  # noqa: E402

khoi.CHAT |= {"la-that": (0, 1, 0), "that-vo": (1.1, 1, 0), "that-dua": (.9, 1, 0)}
VO = {"that-vo": ("japanese_camphor_bark", "#8b7a66"), "that-dua": ("palm_tree_bark", "#a39a8a")}
rng = np.random.default_rng(1)
TREN = np.array([0, 1., 0])


def o_uv(ten):
    c, h, w = O[ten]
    e = .003
    return c / 4 + e, h / 4 + e, (c + w) / 4 - e, (h + 1) / 4 - e


def the_la(k, ten, p, d, ra, co, n, sang, c="#ffffff", vong=.18, ti=1.0, lat=False):
    """Một cành lá: gốc ở p, vươn theo d, mặt quay về phía ra, ngọn hơi cụp xuống. n: pháp tuyến chung của tán."""
    d = dv(d)
    u = dv(np.cross(d, ra))
    m = np.cross(u, d)
    x0, y0, x1, y1 = o_uv(ten)
    if lat:
        x0, x1 = x1, x0
    P, U, N = [], [], []
    for t in (0, .55, 1):
        q = p + d * co * t - m * co * vong * t * t
        for b in (-.5, .5):
            P.append(q + u * co * ti * b)
            U.append((x0 + (x1 - x0) * (b + .5), y1 + (y0 - y1) * t))
            N.append(dv(n + u * b * .5 + d * (t - .4) * .5))
    C = np.outer([.72, .72, .95, .95, 1.08, 1.08], mau(c)) * sang
    k.luoi("la-that", P, [[0, 1, 3, 2], [2, 3, 5, 4]], np.clip(C, 0, 1), N, U)


def moc_canh(goc, cao_than, dich, buoc, hut, het, xuyen=.0):
    """Mọc cành: mỗi điểm sáng `dich` kéo đầu cành gần nhất, tới gần thì tắt. Trả về (điểm, cha)."""
    P, cha = [np.array(goc, float)], [-1]
    h = TREN + rng.normal(0, .05, 3)
    while P[-1][1] < cao_than:
        h = dv(h + rng.normal(0, .07, 3) * [1, .2, 1] + [0, .08, 0])
        P.append(P[-1] + h * buoc)
        cha.append(len(P) - 2)
    dich = np.array(dich)
    for _ in range(160):
        if not len(dich):
            break
        A = np.array(P)
        D = np.linalg.norm(dich[:, None] - A[None], axis=2)
        gan, kc = D.argmin(1), D.min(1)
        them = []
        for i in np.unique(gan[kc < hut]):
            v = dich[(gan == i) & (kc < hut)] - A[i]
            v = dv((v / np.linalg.norm(v, axis=1, keepdims=True)).sum(0) + rng.normal(0, .12, 3) + [0, xuyen, 0])
            q = A[i] + v * buoc
            if np.linalg.norm(A - q, axis=1).min() > buoc * .35:
                them.append((q, i))
        if not them:
            break
        for q, i in them:
            P.append(q), cha.append(int(i))
        moi = np.array([q for q, _ in them])
        dich = dich[np.linalg.norm(dich[:, None] - moi[None], axis=2).min(1) > het]
    return np.array(P), np.array(cha)


def ve_canh(k, P, cha, goc, dau=.012, mu=2.3, chat="that-vo", c="#ffffff", loe=1.7):
    """Bề dày theo số ngọn phía trên, mỗi nhánh là một ống liền. Trả về bán kính từng điểm."""
    n = len(P)
    con = [[] for _ in range(n)]
    for i in range(1, n):
        con[cha[i]].append(i)
    R = np.zeros(n)
    for i in range(n - 1, -1, -1):
        R[i] = (sum(R[j] ** mu for j in con[i]) ** (1 / mu) if con[i] else dau) + .0008
    R = dau + (R - dau) * (goc - dau) / max(R[0] - dau, 1e-6)
    cho = [(0, None)]
    while cho:
        i, tu = cho.pop()
        q = [] if tu is None else [tu]
        while True:
            q.append(i)
            c_ = sorted(con[i], key=lambda j: -R[j])
            cho += [(j, i) for j in c_[1:]]
            if not c_:
                break
            i = c_[0]
        r = R[q].copy()
        if tu is not None:
            r[0] = min(r[0], r[1] * 1.25)
        D = P[q]
        if r.max() < .02:  # nhánh con nằm khuất trong lá, chỉ cần thưa điểm
            D, r = D[[0, -1]] if len(D) < 5 else D[[0, len(D) // 2, -1]], r[[0, -1]] if len(r) < 5 else r[[0, len(r) // 2, -1]]
        if tu is None:
            D = np.vstack([D[0] - [0, .15, 0], D[0] + [0, .1, 0], D[0] + (D[1] - D[0]) * .8 + [0, .1, 0], D[2:]])
            r = np.r_[goc * loe * 1.25, goc * loe, goc * 1.12, r[2:]]
        k.duong(chat, D, r, n=11 if r.max() > .12 else 7 if r.max() > .05 else 4 if r.max() > .02 else 3, nap=False, c=c)
    return R


def cay_go(ten, cao, r, la, so_la, goc, co_la, dang="tron", dich=260, buoc=.32, phu=None, c="#ffffff", vo="#ffffff", than=.3):
    """dang: tron (xoài), tang (bàng), du (phượng), da (cây đa)."""
    k = Khoi(ten)
    tam = np.array([0, cao * (.66 if dang != "du" else .74), 0])
    ban = np.array([r, cao - tam[1], r])
    D = []
    while len(D) < dich:
        d = dv(rng.normal(0, 1, 3))
        q = d * rng.random() ** .28
        if dang == "du":
            q = np.array([q[0], abs(q[1]) * .75 + .12 * rng.normal() - .5 * (q[0] ** 2 + q[2] ** 2) + .15, q[2]])
        elif q[1] < -.62:
            continue
        # mép tán lồi lõm chứ không tròn đều
        g = np.arctan2(q[2], q[0])
        q = q * (1 + .16 * np.sin(g * 3 + 1.3) + .1 * np.sin(g * 5 + q[1] * 4))
        if dang == "tang":
            t = np.round((q[1] + 1) * 2.4) / 2.4 - 1
            q = np.array([q[0], t + rng.normal(0, .05), q[2]]) * [1 - .28 * max(0, t), 1, 1 - .28 * max(0, t)]
        D.append(tam + q * ban)
    P, cha = moc_canh((0, 0, 0), cao * than, D, buoc, r * 1.5, buoc * 1.5, .1)
    R = ve_canh(k, P, cha, goc, c=vo)
    huong = np.array([dv(P[i] - P[cha[i]]) if i else TREN for i in range(len(P))])
    nhanh = np.where((R < .022) & (P[:, 1] > cao * than * 1.1))[0]
    ngon = np.setdiff1d(np.arange(len(P)), cha)
    w = np.where(np.isin(nhanh, ngon), 3.0, 1.0)
    q = (P[nhanh] - tam) / ban
    w *= .35 + np.linalg.norm(q, axis=1) ** 2  # lá dồn ra mặt ngoài tán
    for i in rng.choice(nhanh, so_la, p=w / w.sum()):
        ra = dv((P[i] - tam) / ban * [1, 1, 1] + [0, .12, 0])
        s = float(np.linalg.norm((P[i] - tam) / ban))
        d = huong[i] * .5 + ra * .45 + rng.normal(0, .55, 3) + [0, .12 if dang != "tang" else 0, 0]
        mat = ra + rng.normal(0, .45, 3) + [0, .5 if dang in ("tang", "du") else .15, 0]
        ten_la = la
        if phu and rng.random() < phu[1] * (1.6 if ra[1] > .1 else .3):
            ten_la = phu[0]
        sang = np.clip(.42 + .5 * s, .4, 1) * (.8 + .2 * (ra[1] + 1) / 2) * rng.uniform(.86, 1.12)
        co = co_la * rng.uniform(.75, 1.2)
        the_la(k, ten_la, P[i] - dv(d) * co * .22, d, mat, co, dv(ra + [0, .25, 0]), sang, mau(c) * (1 + rng.normal(0, .05, 3)), vong=rng.uniform(.05, .3), lat=rng.random() < .5)
    if dang == "da":
        for _ in range(34):  # rễ phụ thả từ cành ngang
            i = rng.choice(np.where((R > .03) & (np.hypot(P[:, 0], P[:, 2]) > goc * 1.5))[0])
            p, day = P[i], rng.random() < .42
            y = 0 if day else rng.uniform(.35, .7) * p[1]
            f = rng.normal(0, .12, 2)
            b = rng.uniform(.025, .07) if day else .012
            k.duong("that-vo", [p, (p[0] + f[0], (p[1] + y) / 2, p[2] + f[1]), (p[0] + f[0] * 1.4, y - (.05 if day else 0), p[2] + f[1] * 1.4)], [b * .7, b, b * (1.5 if day else .5)], n=5 if day else 3, nap=False, c="#c4b8a6")
    if goc > .2:
        for i in range(9 if dang == "da" else 5):  # rễ nổi quanh gốc
            g = i * 6.283 / (9 if dang == "da" else 5) + rng.normal(0, .25)
            h = np.array([np.cos(g), 0, np.sin(g)])
            z = np.array([-h[2], 0, h[0]]) * rng.normal(0, .5)
            L = goc * rng.uniform(3, 4.6)
            k.duong("that-vo", [h * goc * .5 + [0, goc * 2.1, 0], h * goc * 1.1 + [0, goc * .85, 0], h * L * .55 + z * goc + [0, .04, 0], h * L + z * goc * 2 + [0, -.1, 0]], [goc * .42, goc * .42, goc * .26, goc * .1], n=7, nap=False, c=vo)
    k.va_hop(0, 0, goc * 2.2, goc * 2.2, 0, 3)
    return k


def tau(k, ten, f, rong, cup, sang, c="#ffffff", n=8, ngang=.55):
    """Tàu lá hai bên sống: f(t) là đường sống lá, cup: độ cụp của lá chét (0 phẳng, 1 rủ hẳn). Mỗi bên gập một lần."""
    x0, y0, x1, y1 = o_uv(ten)
    T = np.linspace(0, 1, n)
    for b in (-1, 1):
        P, N, U, C = [], [], [], []
        for t in T:
            p, h = f(t), dv(f(min(1, t + .03)) - f(max(0, t - .03)))
            u = dv(np.cross(h, TREN)) * b
            m = np.cross(u, h) * b
            m = m if m[1] > 0 else -m
            for v in (0, ngang, 1):
                g = np.radians(-22 + (cup * 105 + 22) * v) if ten != "chuoi" else np.radians(-28 + (cup * 95 + 20) * v)
                w = rong * v
                P.append(p + u * w * np.cos(g) - m * w * np.sin(g) - [0, .10 * rong * cup * v * v, 0])
                N.append(dv(m * np.cos(g) + u * np.sin(g) * .8 + [0, .35, 0]))
                U.append((x0 + (x1 - x0) * t, y1 + (y0 - y1) * v))
                C.append(mau(c) * sang * (.78 + .22 * v) * (.7 + .3 * min(1, t * 3)))
        F = [[i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3] for i in range(n - 1) for j in (0, 1)]
        k.luoi("la-that", P, F, np.clip(np.array(C), 0, 1), N, U)


def cong(goc, a, dai, nang, ru):
    """Đường sống lá: đi ra theo hướng a, ngẩng `nang`, ngọn rủ `ru`."""
    h = np.array([np.cos(a), 0, np.sin(a)])
    z = np.array([-h[2], 0, h[0]]) * rng.normal(0, .08)
    return lambda t: np.asarray(goc) + (h * np.cos(nang) + TREN * np.sin(nang)) * dai * t + h * dai * -.12 * ru * t ** 3 + z * dai * t * t - TREN * dai * ru * t ** 2.2


def cay_dua():
    k = Khoi("dua-que-that")
    Y = np.linspace(-.1, 7.6, 14)
    q = np.c_[1.35 * (np.clip(Y, 0, 9) / 7.6) ** 1.5, Y, .22 * np.sin(Y * .4)]
    k.duong("that-dua", q, np.interp(Y, [-.1, .25, 1, 4, 7.6], [.34, .25, .165, .135, .12]), n=11, nap=False)
    g = q[-1]
    k.duong("that-dua", [g - [0, .1, 0], g + [0, .35, 0], g + [0, .7, 0]], [.125, .2, .06], n=8, nap=False, c="#8c7a50")
    for i in range(22):
        t = i / 21
        a, nang = i * 2.39996, np.radians(74 - 88 * t)
        f = cong(g + [0, .5 - .3 * t, 0], a, rng.uniform(3.3, 4.1), nang, .28 + .3 * t + rng.uniform(0, .1))
        k.duong("nhua", [f(v) for v in np.linspace(0, .22, 3)], [.045, .032, .022], n=4, c="#8f8f48", nap=False)
        tau(k, "dua", lambda v: f(.1 + .9 * v), rng.uniform(.72, .85), .42 + .4 * t, rng.uniform(.84, 1.05) * (1.06 - .2 * t), "#ffffff" if t < .9 else "#ffdf9a")
    for i in range(3):  # tàu khô rủ sát thân
        f = cong(g + [0, .1, 0], i * 2.1 + .8, 2.7, np.radians(-48), .35)
        tau(k, "dua", f, .45, .95, .8, "#c08a52", 6)
    for i in range(11):
        a, h = i * 2.4, rng.uniform(-.42, -.1)
        x, y, z = g + [np.cos(a) * .27, h + .2, np.sin(a) * .27]
        k.cau("nhua", x, y, z, .125, .155, .125, 9, ["#7f9440", "#8f9c48", "#a08c48"][i % 3])
        k.duong("nhua", [g + [0, .25, 0], (x, y + .14, z)], [.014, .01], n=3, c="#a39a55", nap=False)
    k.va_hop(0, 0, .4, .4, 0, 3)
    return k


def cay_cau():
    k = Khoi("cau-que-that")
    Y = np.linspace(0, 6.2, 9)
    k.duong("that-dua", np.c_[.05 * np.sin(Y * .7), Y, .04 * np.sin(Y * .5)], np.interp(Y, [0, .2, 1, 6.2], [.135, .1, .078, .068]), n=9, nap=False, c="#d4d6c6")
    g = np.array([.05 * np.sin(4.34), 6.2, .04 * np.sin(3.1)])
    k.duong("nhua", [g, g + [0, .12, 0], g + [0, .55, 0], g + [0, .95, 0]], [.07, .098, .08, .035], n=9, c="#6f9447", c2="#9ab864", nap=False)
    for i in range(10):
        t = i / 9
        f = cong(g + [0, .88 - .2 * t, 0], i * 2.39996, rng.uniform(1.75, 2.1), np.radians(78 - 66 * t), .42 + .25 * t)
        tau(k, "cau", f, .5, .3 + .3 * t, rng.uniform(.85, 1.05), "#ffffff", 7)
    for b in range(2):
        a = b * 2.7 + .5
        h = np.array([np.cos(a), 0, np.sin(a)])
        for i in range(24):
            e = g + h * rng.uniform(.1, .42) + [0, -rng.uniform(.06, .55), 0] + rng.normal(0, .06, 3)
            k.cau("nhua", *e, .026, .034, .026, 5, ["#d08a2c", "#7f9a3c", "#c07a28"][i % 3])
            if i % 3 == 0:
                k.duong("nhua", [g + [0, .02, 0], e], [.006, .004], n=3, c="#a8a860", nap=False)
    k.va_hop(0, 0, .24, .24, 0, 3)
    return k


def cay_chuoi():
    k = Khoi("bui-chuoi-that")
    for j, (x, z, s) in enumerate(((0, 0, 1), (.85, .4, .78), (-.55, .75, .62), (.2, -.85, .9), (-.7, -.4, .38))):
        with k.tai(x, 0, z, s=s, ry=float(rng.uniform(0, 360)), rx=float(rng.uniform(-5, 5)), rz=float(rng.uniform(-5, 5))):
            k.duong("that-dua", [(0, -.1, 0), (0, .3, 0), (.02, 1.1, 0), (.03, 2.0, 0), (.03, 2.45, 0)], [.18, .155, .125, .09, .045], n=10, c="#a9b070", c2="#b9cf80", nap=False)
            for i in range(9):
                t = i / 8
                f = cong((.03, 2.35 - .25 * t, 0), i * 2.39996 + rng.normal(0, .2), rng.uniform(2.3, 3), np.radians(80 - 46 * t + rng.normal(0, 6)), .42 + .4 * t + rng.uniform(0, .12))
                k.duong("nhua", [f(0), f(.1), f(.2)], [.032, .024, .018], n=5, c="#a8b868", nap=False)
                tau(k, "chuoi", lambda v: f(.14 + .86 * v), rng.uniform(.33, .42), .12 + .5 * t + rng.uniform(0, .15), rng.uniform(.8, 1.05), "#dfead0" if t < .8 else "#e8d490", 10)
            for i in range(3 if s > .6 else 1):  # lá khô rủ quanh thân
                f = cong((.03, 1.9, 0), i * 2.2 + 1, 1.25, np.radians(-8), .95)
                tau(k, "chuoi", f, .14, 1, .7, "#c99a68", 7)
            if j in (0, 3):  # buồng chuối và bắp chuối
                g = np.array([.03, 2.35, 0])
                D = [g, g + [.3, .22, .1], g + [.55, -.05, .18], g + [.6, -.55, .2], g + [.6, -1.0, .2]]
                k.duong("nhua", D, [.035, .032, .028, .022, .014], n=6, c="#7f8f48", nap=False)
                for h in range(5):
                    y0 = -.2 - h * .11
                    for i in range(9):
                        a = i * .7 + h * .35
                        o = np.array([np.cos(a), 0, np.sin(a)])
                        b = g + [.6, y0, .2]
                        k.duong("nhua", [b + o * .03, b + o * .1 + [0, .015, 0], b + o * .145 + [0, .09, 0]], [.014, .02, .008], n=5, c="#8aa242", nap=False)
                k.tien("nhua", [(.005, -.12), (.05, -.05), (.06, .02), (.035, .09), (.005, .12)], n=9, c="#6a2436", x=g[0] + .6, y=g[1] - 1.1, z=.2)
    k.va_hop(.1, 0, .6, .6, 0, 2)
    return k


def bui_tre():
    k = Khoi("bui-tre-que-that")
    for i in range(30):
        g, q = rng.uniform(0, 6.28), 1.15 * np.sqrt(rng.random())
        x, z, H = np.cos(g) * q, np.sin(g) * q, rng.uniform(5.8, 9)
        ng = np.array([np.cos(g), 0, np.sin(g)]) * rng.uniform(.7, 2.5)
        f = lambda t: np.array([x, 0, z]) + ng * t ** 2.4 + np.array([0, H * (t - .16 * t ** 4), 0])
        c = mau(["#7d9440", "#8fa04a", "#a89a50", "#6d8638"][rng.choice(4, p=[.35, .3, .15, .2])]) * rng.uniform(.8, 1.15)
        b, dot = rng.uniform(.032, .046), 13
        T, R, C = [], [], []
        for d in range(dot):  # từng đốt tre có gờ và phấn trắng
            t0 = d / dot
            T += [t0, t0 + .008]
            R += [b * (1 - .78 * t0) * 1.16, b * (1 - .78 * t0)]
        T, R = np.r_[T, 1], np.r_[R, .006]
        k.duong("nhua", [f(t) for t in T], R, n=5, c=c, nap=False)
        for t in np.linspace(.2, 1, 17):
            p = f(t)
            a = rng.uniform(0, 6.28)
            d = np.array([np.cos(a), rng.uniform(.0, .55), np.sin(a)]) + ng * .15
            co = rng.uniform(.85, 1.35) * (1 - .25 * t)
            the_la(k, "tre", p, d, dv(np.array([0, 1, 0]) + rng.normal(0, .8, 3)), co, dv(ng * .25 + np.array([x, 0, z]) * .35 + [0, .8, 0] + rng.normal(0, .15, 3)), (.55 + .45 * t) * rng.uniform(.85, 1.12), vong=rng.uniform(.2, .5), lat=rng.random() < .5)
    for i in range(26):  # lá khô và chồi thấp dưới gốc
        a, q = rng.uniform(0, 6.28), rng.uniform(.6, 1.5)
        p = np.array([np.cos(a) * q, .02, np.sin(a) * q])
        the_la(k, "tre", p, [np.cos(a), .7, np.sin(a)], TREN + rng.normal(0, .5, 3), rng.uniform(.5, .8), TREN, .6, "#e6c88a" if i % 2 else "#ffffff")
    k.va_hop(0, 0, 2, 2, 0, 3)
    return k


def bui(ten, khoi_, la, so, co, phu=None):
    """Bụi thấp hoặc hàng rào cây: khoi_ là các bầu (x, z, bán kính ngang x, cao, bán kính ngang z)."""
    k = Khoi(ten)
    tong = sum(a * b * h for _, _, a, h, b in khoi_)
    for x, z, a, h, b in khoi_:
        for _ in range(max(6, int(so * a * b * h / tong))):
            d = dv(rng.normal(0, 1, 3) * [1, .8, 1] + [0, .35, 0])
            q = rng.uniform(.45, .95)
            p = np.array([x, h * .45, z]) + d * [a, h * .5, b] * q
            p[1] = max(.02, p[1])
            the_la(k, phu[0] if phu and rng.random() < phu[1] else la, p - d * co * .4, d + rng.normal(0, .5, 3) + [0, .35, 0], d + rng.normal(0, .4, 3), co * rng.uniform(.75, 1.2), dv(d + [0, .5, 0]), (.45 + .5 * q) * (.7 + .3 * min(1, p[1] / h)) * rng.uniform(.88, 1.1), lat=rng.random() < .5)
        for i in range(4):
            g = rng.uniform(0, 6.28)
            k.duong("that-vo", [(x, -.05, z), (x + np.cos(g) * a * .5, h * .55, z + np.sin(g) * b * .5)], [.022, .01], n=4, nap=False)
    return k


def rao_dam_but():
    k = bui("rao-dam-but-that", [(x, rng.normal(0, .04), .34, rng.uniform(1.15, 1.4), .34) for x in np.arange(-1.3, 1.4, .433)], "bui", 210, .5, ("dam-but", .5))
    k.va((-1.5, 0), (1.5, 0), .5, 0, 1.3)
    return k


TAT_CA = {
    "cay-coi/cay-lon": {
        "cay-xoai-que": lambda: cay_go("cay-xoai-que-that", 6.4, 3.2, "xoai", 1150, .23, 1.05, phu=("xoai-2", .16), c="#f4f8e8"),
        "cay-phuong-que": lambda: cay_go("cay-phuong-que-that", 6.8, 4.6, "phuong", 1150, .25, 1.25, "du", 300, phu=("hoa-phuong", .4), than=.32, vo="#d8d0c4"),
        "cay-bang-que": lambda: cay_go("cay-bang-que-that", 7, 3.4, "bang", 1000, .21, 1.1, "tang", 280, vo="#cfc6b8"),
        "cay-da-que": lambda: cay_go("cay-da-que-that", 11, 7.6, "da", 2900, .8, 1.6, "da", 460, .5, than=.24, vo="#d9d2c4"),
    },
    "cay-coi/tre-dua-chuoi": {"dua-que": cay_dua, "cau-que": cay_cau, "bui-chuoi": cay_chuoi, "bui-tre-que": bui_tre},
    "cay-coi/bui-co": {"bui-ram-que": lambda: bui("bui-ram-que-that", [(0, 0, .75, 1.15, .75), (.75, .3, .5, .8, .5), (-.5, .45, .45, .7, .5)], "bui", 190, .62, ("dam-but", .12))},
    "do-vat/cong-trinh-do": {"rao-dam-but": rao_dam_but},
}


def lam_anh(nguon):
    from PIL import Image
    for ten, (f, tong) in VO.items():
        for duoi, ra in (("Diffuse", "mau"), ("nor_gl", "noi"), ("arm", "nham")):
            a = np.asarray(Image.open(Path(nguon) / f"{f}_{duoi}.jpg").convert("RGB"), float) / 255
            if ra == "mau":
                a = np.clip(a ** 2.2 * mau(tong) / (a ** 2.2).mean((0, 1)), 0, 1) ** (1 / 2.2)
            Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype("u1")).save(khoi.kho.GOC / "chat-lieu" / f"{ten}-{ra}.jpg", quality=84, optimize=True)


if __name__ == "__main__":
    try:
        import bpy  # noqa: F401
        blend = True
    except ImportError:
        blend = False
    loc = [a for a in sys.argv[1:] if not Path(a).is_dir()]
    if not blend:
        for a in sys.argv[1:]:
            if Path(a).is_dir():
                lam_anh(a)
    if not loc:
        d = khoi.kho.doc_danh_muc()
        cay = [f"{muc}/{ten}-that" for muc, ds in TAT_CA.items() for ten in ds]
        bo = d["bo"].setdefault("lang-mau-that", [])
        bo += [p for p in cay if p not in bo]
        khoi.kho.ghi_danh_muc(d)
    for muc, ds in TAT_CA.items():
        for ten, lam in ds.items():
            if not blend and loc and ten not in loc:
                continue
            rng = np.random.default_rng(zlib.crc32(ten.encode()))
            k = lam()
            if blend:
                k.blend(khoi.kho.GOC / "file-blender" / muc / f"{ten}-that.blend")
            f = khoi.kho.GOC / "mo-hinh" / muc / f"{ten}-that.glb"
            f.write_bytes(k.glb())
            print(f"{ten}-that: {k.tam_giac()} tam giác, {f.stat().st_size // 1024} KB", flush=True)
