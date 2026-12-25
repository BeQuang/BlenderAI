"""Cây cối, hoa, cỏ, đá. Xuất cay-coi.glb. Game tự cho lá đung đưa theo gió."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thu_vien import *

don_canh()
mac_dinh(nau="vo-cay", be="tranh", vang="tranh", xam="da", xanh_la="la-xanh")


def huong_cau(n):
    i = np.arange(n) + .5
    y = 1 - 2 * i / n
    a = i * 2.39996
    r = np.sqrt(1 - y * y)
    return np.stack([np.cos(a) * r, y, np.sin(a) * r], 1)


def tan_la(k, tam, r, n, co, c, c2, tron_=.35):
    """Vòm lá: lõi tối bên trong, bên ngoài phủ n chiếc lá; pháp tuyến theo hình cầu nên bóng mềm."""
    tam, r = np.array(tam, float), np.array(r, float)
    P, F = _cau_nhan(2)
    k.them(P * r * .80 + tam, F, tron(mau(c) * .5, mau(c) * .85, (P[:, 1] + 1) / 2), P)
    for d in huong_cau(n):
        d = d + rng.normal(0, .12, 3)
        d /= np.linalg.norm(d)
        p = tam + d * r * rng.uniform(.80, 1.04)
        t = rng.normal(0, 1, 3)
        t = t - d * (t @ d)
        h = t / np.linalg.norm(t) + d * rng.uniform(.0, .7)
        s = co * rng.uniform(.75, 1.25)
        sang = np.clip((d[1] + 1) / 2 * .8 + rng.uniform(-.1, .25), 0, 1)
        m = mau(c) * (1 - sang) + mau(c2) * sang
        q = np.cross(h, d)
        q /= np.linalg.norm(q)
        h /= np.linalg.norm(h)
        V = [p - h * s * .5, p + q * s * tron_ + d * s * .06, p + h * s * .55, p - q * s * tron_ + d * s * .06]
        k.them(V, [[0, 1, 2, 3]], m, np.tile(d * .8 + (0, .25, 0), (4, 1)))


def _cau_nhan(m):
    from thu_vien import _cau
    return _cau(m)


VO, VO2 = "#6b4a32", "#9a7752"

# ===== CÂY LỚN (đa, nhãn): 3 dáng =====
DANG = [
    [((0, 3.35, 0), (1.35, 1.1, 1.3)), ((1.0, 2.65, .5), (.95, .75, .9)), ((-1.0, 2.8, -.35), (1.0, .8, .95)), ((.1, 2.6, -1.05), (.85, .7, .8)), ((-.3, 2.55, 1.0), (.85, .65, .8))],
    [((.2, 3.6, 0), (1.1, 1.0, 1.1)), ((.95, 2.8, -.3), (.95, .8, .9)), ((-.8, 2.95, .5), (1.0, .85, .95)), ((-.35, 2.35, -.9), (.8, .6, .75))],
    [((-.1, 3.2, .1), (1.5, .95, 1.45)), ((1.15, 2.7, .3), (.8, .65, .8)), ((-1.2, 2.75, .2), (.85, .7, .85)), ((.2, 2.5, 1.15), (.8, .6, .75)), ((0, 2.6, -1.15), (.85, .65, .8))],
]
MAU_LA = [("#2f7a34", "#9bd154"), ("#3b8a3a", "#b4dc5c"), ("#2b7040", "#7fc45a")]
for i, (dang, (c, c2)) in enumerate(zip(DANG, MAU_LA)):
    k = Khoi(f"cay-{i + 1}")
    k.ong(VO, [(0, -.1, 0), (.05, .5, .02), (-.04, 1.2, 0), (0, 2.2, 0), (0, 2.9, 0)], [.42, .27, .22, .19, .1], 10, c2=VO2)
    for a in np.arange(5) * TAU / 5 + i:  # rễ nổi
        k.ong(VO, [(math.cos(a) * .12, .45, math.sin(a) * .12), (math.cos(a) * .36, .12, math.sin(a) * .36), (math.cos(a) * .72, -.08, math.sin(a) * .72)], [.13, .11, .04], 6)
    for t, r in dang:
        k.ong(VO, [(0, 1.5, 0), (t[0] * .45, 1.5 + (t[1] - 1.5) * .6, t[2] * .45), (t[0] * .8, t[1], t[2] * .8)], [.14, .1, .05], 6, c2=VO2)
        tan_la(k, t, r, int(330 * r[0] * r[1]) + 60, .30, c, c2, .27)
    k.xong(ao=1.0, dam=.45, tia=12)

# ===== DỪA =====
k = Khoi("dua")
H = 5.5
t = np.linspace(0, 1, 23)
P = np.stack([np.sin(t * 1.25) * .5, t * H, 0 * t], 1)
r = (.17 + .12 * np.exp(-t * 9)) * (1 - .25 * t) + .018 * (np.arange(23) % 2)
k.ong("#8a6d48", P, r, 9, c2="#b59a70")
top = P[-1]
for i in range(15):
    a, lop = i * 2.39996, i / 15
    nang = 1.15 - lop * 1.35
    d = np.array([math.cos(a), 0, math.sin(a)])
    L = 2.7 - .5 * abs(lop - .4)
    song = [top + d * L * s * math.cos(nang * (1 - s * .4)) + np.array([0, 1, 0]) * (L * s * math.sin(nang) - 1.75 * s ** 2.1 * (.8 + lop * .5)) for s in np.linspace(0, 1, 13)]
    k.ong("#8fae4a", song, np.linspace(.045, .01, 13), 4)
    ngang = np.cross(d, (0, 1, 0))
    for j in range(1, 13):
        g = np.array(song[j])
        ti = np.array(song[j]) - np.array(song[j - 1])
        ti /= np.linalg.norm(ti)
        s = j / 12
        dai = .78 * math.sin(math.pi * min(1, .22 + s * .74)) + .1
        for q in (1, -1):
            for lech_ in (0, .5):
                k.la("#2f7d3a", g - ti * lech_ * L / 12, ngang * q + ti * .75 - np.array([0, .35, 0]), dai, .12, "#a6d256", .35, dot=2, phap=(d[0] * .3, 1, d[2] * .3))
for i in range(6):
    a = i * TAU / 6
    k.cau(("#7f9a3a", "#96ad45", "#8a6a35")[i % 3], top[0] + math.cos(a) * .27, top[1] - .28 - i % 2 * .1, math.sin(a) * .27, .17, .2, .17)
k.cau("#7a6238", *top, .2, .25, .2)
k.xong(ao=.8, dam=.45, tia=12)

# ===== TRE =====
k = Khoi("tre")
for i in range(11):
    a, R = i * 2.39996, .3 * math.sqrt(i)
    x0, z0, h = math.cos(a) * R, math.sin(a) * R, 6 + (i * 7 % 5) * .55
    nga = .10 + .09 * R
    f = lambda s: np.array([x0 + math.cos(a) * nga * h * s ** 2.2, h * s - .5 * s ** 5, z0 + math.sin(a) * nga * h * s ** 2.2])
    n = 11
    d1, r1 = [], []
    for j in range(n):
        for e in (0, .06, .94):
            d1.append(f((j + e) / n))
            r1.append((.082 + (.014 if e == 0 else 0)) * (1 - .65 * j / n))
    k.ong(("#7d9a33", "#96ad3e", "#6d8c30")[i % 3], d1, r1, 7, c2="#c3cf62")
    for j in range(4, n):
        for q in range(2):
            g, b = f((j + .02) / n), a + j * 2.4 + q * 2.9
            d = np.array([math.cos(b), .55, math.sin(b)])
            L = 1.0 - .04 * j
            e = [g + d * L * s - np.array([0, .55, 0]) * s * s * L for s in (0, .5, 1)]
            k.ong("#8fa83c", e, [.016, .012, .005], 3)
            for m in range(9):
                s = .25 + m * .09
                g2 = g + d * L * s - np.array([0, .55, 0]) * s * s * L
                b2 = b + (1 if m % 2 else -1) * .9
                k.la("#3f8a35", g2, (math.cos(b2), -.2, math.sin(b2)), .5, .085, "#b2da5a", .5, dot=2, phap=(math.cos(b) * .4, .9, math.sin(b) * .4))
for i in range(3):  # măng
    k.tien("#8a6a3a", [(0, .11), (.2, .1), (.5, .01)], 7, tam=(math.cos(i * 2.1) * 1.15, math.sin(i * 2.1) * 1.15))
k.xong(ao=.8, dam=.4, tia=12)

# ===== CHUỐI =====
k = Khoi("chuoi")
for x, z, s in ((0, 0, 1), (.65, .35, .72), (-.5, .5, .5)):
    with k.tai(x, 0, z, ry=x * 5, s=s):
        k.ong("#8c9a4a", [(0, 0, 0), (0, .9, 0), (.03, 2, 0)], [.19, .16, .11], 9, c2="#b8c868")
        for i in range(8):
            a = i * 2.39996
            d = np.array([math.cos(a), .95 + .12 * i, math.sin(a)])
            k.la("#3f9440", (.03, 1.95, 0), d, 1.75, .62, "#a8dc58", .62, dot=7)
        if s == 1:
            k.ong("#6d8c30", [(0, 1.95, 0), (.3, 2.15, .15), (.52, 1.8, .26), (.55, 1.35, .28)], [.05, .05, .04, .03], 6)
            for r in range(3):
                for i in range(8):
                    a = i * TAU / 8
                    k.ong("#c9c83e", [(.54 + math.cos(a) * .06, 1.72 - r * .15, .27 + math.sin(a) * .06), (.54 + math.cos(a) * .17, 1.72 - r * .15, .27 + math.sin(a) * .17), (.54 + math.cos(a) * .19, 1.83 - r * .15, .27 + math.sin(a) * .19)], [.03, .036, .015], 5)
            k.tien("#8a2f52", [(1.0, .01), (1.12, .08), (1.25, .09), (1.36, .03)], 8, tam=(.55, .28))
k.xong(ao=.7, dam=.5, tia=14)

# ===== ĐÀO, MAI =====
for ten, (c, c2, tim) in {"dao": ("#e8658f", "#ffd3df", "#d6336c"), "mai": ("#f0ab12", "#ffe873", "#c9641a")}.items():
    k = Khoi(ten)
    k.ong("#54362a", [(0, -.05, 0), (.08, .35, .04), (-.07, .8, 0), (.05, 1.3, -.03), (.02, 1.75, 0)], [.2, .14, .12, .1, .07], 8, c2="#7d5640")
    ngon = []
    for i in range(11):
        a, y = i * 2.39996, .85 + i * .1
        L = 1.12 - i * .045
        d = np.array([math.cos(a), 0, math.sin(a)])
        e = np.array([[0, y, 0], [d[0] * L * .4, y + .28, d[2] * L * .4], [d[0] * L * .75, y + .55, d[2] * L * .75], [d[0] * L, y + 1.0, d[2] * L]])
        k.ong("#54362a", e, [.06, .045, .03, .01], 5, c2="#7d5640")
        ngon += [(e[1] * (1 - s) + e[2] * s) for s in (.2, .6)] + [(e[2] * (1 - s) + e[3] * s) for s in np.linspace(0, 1, 6)]
        for j in (1, -1):
            b = a + j * .8
            q = e[2] + np.array([math.cos(b) * .42, .3, math.sin(b) * .42])
            k.ong("#6b4736", [e[2], (e[2] + q) / 2 + (0, .02, 0), q], [.022, .016, .006], 4)
            ngon += [e[2] * (1 - s) + q * s for s in (.4, .7, 1)]
    for g in ngon:
        for _ in range(4):
            p = g + rng.normal(0, .085, 3)
            n = p - np.array([0, 1.5, 0])
            n = n / np.linalg.norm(n) + rng.normal(0, .25, 3) + (0, .35, 0)
            n /= np.linalg.norm(n)
            u = np.cross(n, (.3, .1, 1))
            u /= np.linalg.norm(u)
            v = np.cross(n, u)
            s = rng.uniform(.075, .12)
            V, F = [p + n * .012], []
            for m in range(5):
                th = m * TAU / 5
                for dt, rr in ((-.5, .85), (0, 1.15), (.5, .85)):
                    V.append(p + s * rr * (math.cos(th + dt) * u + math.sin(th + dt) * v) + n * .03)
                F.append([0, 1 + m * 3, 2 + m * 3, 3 + m * 3])
            t = rng.uniform(0, 1)
            C = np.array([mau(c)] + [mau(c) * (1 - t) + mau(c2) * t] * 15)
            k.them(V, F, C, np.tile(n, (16, 1)))
            k.them([p + n * .035 + s * .28 * (math.cos(q) * u + math.sin(q) * v) for q in (0, 2.1, 4.2)], [[0, 1, 2]], tim, np.tile(n, (3, 1)))
        if rng.random() < .35:
            k.la("#5d9e3a", g, rng.normal(0, 1, 3) + (0, .8, 0), .2, .07, "#a9d65c", .2, dot=2)
    for i in range(26):  # cánh hoa rụng
        a, R = i * 2.39996, .25 * math.sqrt(i) + .2
        x, z = math.cos(a) * R, math.sin(a) * R
        k.them([(x, .125, z), (x + .07, .13, z + .02), (x + .09, .125, z + .08), (x + .02, .13, z + .07)], [[3, 2, 1, 0]], (c, c2)[i % 2], [(0, 1, 0)] * 4)
    k.xong(ao=.5, dam=.35, tia=10)

# ===== BỤI, LÁ DONG, LÚA, CỎ, HOA =====
for i, (c, c2) in enumerate((("#2f7a34", "#9bd154"), ("#3a8240", "#8fcc5a"))):
    k = Khoi(f"bui-{i + 1}")
    tan_la(k, (0, .42, 0), (.62, .5, .58), 170, .2, c, c2, .27)
    tan_la(k, (.5, .28, .2), (.4, .34, .4), 90, .18, c, c2, .27)
    if i:
        for d in huong_cau(26):
            if d[1] > -.1:
                k.cau("#ff6f9c", d[0] * .62, .42 + d[1] * .52, d[2] * .6, .06, muc=1)
    k.xong(ao=.5, dam=.5, tia=12)

k = Khoi("la-dong")
for i in range(11):
    a = i * 2.39996
    h = .35 + i % 4 * .13
    d = np.array([math.cos(a), 0, math.sin(a)])
    k.ong("#4f8a3a", [(0, 0, 0), d * .12 + (0, h, 0)], [.016, .01], 4)
    k.la("#1f7a3a", d * .12 + (0, h, 0), d + (0, .8, 0), .78, .34, "#62bd52", .55, dot=5)
k.xong(ao=.5, dam=.5, tia=12)

for ten, c, c2, hat in (("lua-xanh", "#3f9436", "#b5e05a", None), ("lua-chin", "#b08a26", "#f2d45a", "#ffcf3f")):
    k = Khoi(ten)
    for i in range(9):
        a = i * 2.39996
        d = np.array([math.cos(a) * .34, 1, math.sin(a) * .34])
        k.la(c, (math.cos(a) * .05, 0, math.sin(a) * .05), d, .72 + i % 3 * .1, .05, c2, .22, dot=3, phap=(d[0] * .5, 1, d[2] * .5), len_=(math.cos(a), 0, math.sin(a)))
        if hat and i % 2 == 0:
            q = np.array([math.cos(a), 0, math.sin(a)])
            for m in range(5):
                k.la(hat, q * (.2 + m * .045) + (0, .82 - m * m * .018, 0), (q[0], -.9, q[2]), .1, .05, cong=0, dot=2, phap=(q[0], 1, q[2]))
    k.xong(ao=.4, dam=.4, tia=8)

for i in range(3):
    k = Khoi(f"co-{i + 1}")
    for j in range(7 + i * 2):
        a = j * 2.39996 + i
        R = .05 * math.sqrt(j)
        k.la("#4f8f2e", (math.cos(a) * R, -.02, math.sin(a) * R), (math.cos(a) * .4, 1, math.sin(a) * .4), .2 + (j * 5 % 4) * .06 + i * .04, .05, "#a4d052", .3, dot=2, phap=(0, 1, 0), len_=(math.cos(a), 0, math.sin(a)))
    k.xong(dam=0)

for i, (c, c2) in enumerate((("#ffffff", "#ffd23f"), ("#ffcf3f", "#e07a1f"), ("#e88bd0", "#ffe27a"), ("#ff6a4d", "#ffd23f"))):
    k = Khoi(f"hoa-{i + 1}")
    for j in range(4):
        a = j * 2.39996
        x, z, h = math.cos(a) * .1 * math.sqrt(j), math.sin(a) * .1 * math.sqrt(j), .2 + j % 3 * .07
        k.ong("#4f8f38", [(x * .5, 0, z * .5), (x, h, z)], [.009, .007], 3)
        k.la("#5a9636", (x * .5, 0, z * .5), (math.cos(a + 1), 1, math.sin(a + 1)), .17, .045, "#a9d65c", .3, dot=2, phap=(0, 1, 0))
        for m in range(6):
            b = m * TAU / 6
            k.la(c, (x, h, z), (math.cos(b), .35, math.sin(b)), .075, .05, dot=2, cong=0, phap=(0, 1, 0))
        k.cau(c2, x, h + .012, z, .02, .014, .02, 1)
    k.xong(dam=0)

# ===== SEN =====
k = Khoi("la-sen")
for x, z, r in ((0, 0, .55), (.95, .35, .42), (.25, .95, .36), (-.75, .55, .46)):
    n = 18
    a = np.linspace(.18, TAU - .18, n) + x
    V = [(x, -.015, z)] + [(x + math.cos(b) * r * .6, .0, z + math.sin(b) * r * .6) for b in a] + [(x + math.cos(b) * r, .03 + .03 * math.sin(b * 5), z + math.sin(b) * r) for b in a]
    F = [[0, i + 2, i + 1] for i in range(n - 1)] + [[i + 1, i + 2, i + 2 + n, i + 1 + n] for i in range(n - 1)]
    k.them(V, F, tron("#2f8a4a", "#8fd06a", np.array([.7] + [.2 + .3 * (i % 2) for i in range(n)] + [.75] * n)), [(0, 1, 0)] * len(V))
k.xong(dam=0)
k = Khoi("hoa-sen")
k.ong("#4f8a3a", [(0, -.6, 0), (.03, 0, 0), (0, .42, 0)], [.02, .018, .015], 5)
for lop, (n, ng, L) in enumerate(((8, .95, .3), (8, .55, .3), (6, .22, .26))):
    for i in range(n):
        a = i * TAU / n + lop * .4
        d = np.array([math.cos(a) * math.sin(ng), math.cos(ng), math.sin(a) * math.sin(ng)])
        k.la("#fff0f4", (0, .42, 0), d, L, .17, "#f0609a", -.12, len_=(math.cos(a), .2, math.sin(a)), dot=4, phap=(math.cos(a) * .5, 1, math.sin(a) * .5))
k.tien("#e8c23a", [(.42, .03), (.5, .06), (.52, .055)], 9)
k.xong(ao=.3, dam=.3, tia=10, dat=False)

# ===== ĐÁ, ĐỐNG RƠM =====
for i in range(3):
    k = Khoi(f"da-{i + 1}")
    P, F = _cau_nhan(3)
    h = huong_cau(7) + rng.normal(0, .2, (7, 3))
    s = np.ones(len(P))
    for q in h:
        q /= np.linalg.norm(q)
        s = np.minimum(s, rng.uniform(.72, .9) / np.maximum(P @ q, .05))
    V = P * s[:, None] * ((.6, .42, .5), (.45, .55, .42), (.8, .36, .6))[i] + (0, .18, 0)
    k.them(V, F, tron("#8b8578", "#c4bda9", (P[:, 1] + 1) / 2))
    k.cau("#7fa552", .1, .18 + (.36, .48, .3)[i] * .72, .05, .3, .07, .24)
    k.xong(ao=.6, dam=.6, goc_nhon=28, tia=16)

k = Khoi("dong-rom")
k.tien("#c99b3a", [(0, 1.25), (.5, 1.42), (1.2, 1.3), (1.9, .85), (2.4, .3), (2.55, .08)], 22, nep=.04, so_nep=7)
k.tru("#7b5030", 0, 2.6, 0, .05, .06, .9, 7)
for i in range(420):
    y = rng.uniform(0, 1) ** 1.1 * 2.35
    R = np.interp(y, [0, .5, 1.2, 1.9, 2.4], [1.27, 1.44, 1.32, .87, .32])
    a = rng.uniform(0, TAU)
    d = np.array([math.cos(a), 0, math.sin(a)])
    k.la("#d9ad45", d * R + (0, y, 0), d * rng.uniform(.2, .7) + (rng.normal(0, .4), -1, rng.normal(0, .4)), .42, .04, "#ffe28a", -.1, dot=2, phap=d + (0, .5, 0), len_=d)
k.xong(ao=.6, dam=.4, tia=12)
# ===== NÚI ĐÁ VÔI ngoài khơi =====
for i, ds in enumerate(([(0, 0, 9, 30), (9, 3, 7, 20), (-9, -2, 6, 15)], [(0, 0, 12, 20), (13, 2, 7, 27), (-10, 3, 8, 12), (22, 0, 5, 10)], [(0, 0, 8, 36), (-8, 2, 7, 18)])):
    k = Khoi(f"nui-{i + 1}")
    P, F = _cau_nhan(4)
    for x, z, r, h in ds:
        n = sum(np.sin(P @ rng.normal(0, 1, 3) * f + rng.uniform(0, 6)) / f for f in (2.5, 4, 6, 9, 14, 20))
        soc = np.sin(np.arctan2(P[:, 0], P[:, 2]) * 9 + n * 4) * .05 * (1 - np.abs(P[:, 1]))
        V = P * (1 + .16 * n + soc)[:, None] * (r, h, r * .8) + (x, 0, z)
        V[:, 1] = np.maximum(V[:, 1], -2)
        doc = np.clip(P[:, 1] * 1.3 + n * .5 + rng.uniform(-.12, .12, len(P)), 0, 1)
        A = tron("#9a988c", "#cfc8b4", np.clip(.5 + n, 0, 1))
        k.them(V, F, A * (1 - doc[:, None]) + mau("#4f8a45") * doc[:, None])
    k.xong(ao=8, dam=.6, tia=12, dat=False, goc_nhon=60)
xuat("cay-coi", 1.15)
