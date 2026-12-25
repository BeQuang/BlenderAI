"""Đồ ngoài phố, chợ, đồ Tết, xe, thuyền, con vật, mây. Xuất do-vat.glb."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thu_vien import *

don_canh()
mac_dinh(nau="go-tron", be="tranh", xam="da", xanh_la="la-xanh")
GO, GO_SAM, GO_SANG, DEN = "#8b5e38", "#5a3620", "#a8713d", "#22252b"


def ro(k, x, y, z, r, h, c="#c9a05a"):
    """Rổ tre đan."""
    k.tien(c, [(y, r * .72), (y + h * .5, r * .9), (y + h, r)], 16, tam=(x, z))
    k.vanh("#a87f3e", x, y + h, z, r, .022, canh=16, ngang=5)
    k.vanh("#a87f3e", x, y + h * .45, z, r * .9, .014, canh=16, ngang=4)


def hoan_tat(k, ao=.7, dam=.7, **kw):
    k.xong(ao=ao, dam=dam, tia=16, **kw)


# ===== PHỐ =====
k = Khoi("den-duong")
k.tien("#2f3a40", [(0, .17), (.12, .17), (.2, .1), (.35, .085), (.4, .11), (.46, .07), (3.2, .045), (3.3, .08), (3.4, .05), (3.6, .02)], 10)
for s in (1, -1):
    k.ong("#2f3a40", [(0, 3.2, 0), (.12 * s, 3.42, 0), (.27 * s, 3.52, 0), (.27 * s, 3.42, 0)], [.03, .028, .025, .02], 6)
    k.tien("#2f3a40", [(3.36, .19), (3.42, .15), (3.5, .05), (3.54, .01)], 10, tam=(.27 * s, 0))
hoan_tat(k)
k = Khoi("den-bong")
with k.o("sang"):
    for s in (1, -1):
        k.cau("#fff1c4", .27 * s, 3.27, 0, .13, .14, .13)
k.xong(dam=0)

k = Khoi("ghe-da")
k.hop("#c3bbab", 0, .45, 0, 1.7, .12, .52, vat=.04, chia=.4).hop("#c3bbab", 0, .84, -.24, 1.7, .5, .1, rx=-.12, vat=.04, chia=.4)
for x in (-.6, .6):
    k.hop("#968d7e", x, .2, 0, .2, .42, .42, vat=.04)
hoan_tat(k)

k = Khoi("chau-quat")
k.tien("#2f6f9e", [(0, .2), (.1, .26), (.38, .33), (.46, .34), (.5, .3)], 16)
for i in range(10):
    a = i * TAU / 10
    k.cau("#f4f1ea", math.sin(a) * .31, .27, math.cos(a) * .31, .04, .06, .03, 1)
k.tien("#5a4030", [(.44, .3), (.46, .1)], 12).ong("#6b4a32", [(0, .4, 0), (0, .9, 0)], .035, 5)
k.cau("#2a6a30", 0, 1.03, 0, .31, .45, .31)
for i in range(230):
    y = 1 - 2 * (i + .5) / 230
    a, r = i * 2.39996, math.sqrt(1 - y * y)
    d = np.array([math.cos(a) * r, y, math.sin(a) * r])
    p = d * (.36, .52, .36) + (0, 1.05, 0)
    k.la("#2f7f34", p, d + rng.normal(0, .5, 3), .15, .075, "#8fce52", .1, dot=2, phap=d + (0, .3, 0))
    if i % 6 == 0:
        k.cau("#ff9a1f", *(d * (.39, .55, .39) + (0, 1.03, 0)), .055, muc=1, lech=.08)
hoan_tat(k, dam=.4)

k = Khoi("khung-thanh")
for x in (-1.6, 1.6):
    k.ong("#ffffff", [(x, 0, 0), (x, 1.8, 0)], .06, 8).ong("#dfe6e8", [(x, 1.8, 0), (x, 1.2, 1), (x, 0, 1.1)], .03, 6)
k.ong("#ffffff", [(-1.66, 1.8, 0), (1.66, 1.8, 0)], .06, 8)
f = lambda t: (1.8 - 1.8 * t ** 1.4, 1.1 * min(1, t * 1.5))
for i in range(14):
    x = -1.6 + i * 3.2 / 13
    k.ong("#e8eef0", [(x, *f(t)) for t in np.linspace(0, 1, 6)], .009, 3)
for t in np.linspace(.1, 1, 9):
    k.ong("#e8eef0", [(-1.6, *f(t)), (1.6, *f(t))], .009, 3)
k.xong(dam=0)

k = Khoi("bu-nhin")
k.ong(GO, [(0, 0, 0), (0, 1.8, 0)], .045, 6).ong(GO, [(-.75, 1.38, 0), (.75, 1.33, 0)], .035, 6)
k.tien("#3f6d94", [(.8, .34, .24), (1.1, .27, .17), (1.42, .2, .13), (1.48, .08, .08)], 12, nep=.12, so_nep=6)
for s in (1, -1):
    k.ong("#3f6d94", [(s * .14, 1.38, 0), (s * .45, 1.36, 0), (s * .66, 1.3, 0)], [.09, .1, .13], 8)
    for i in range(8):
        k.la("#e0b850", (s * .66, 1.3, 0), (s, rng.uniform(-.7, .4), rng.uniform(-.5, .5)), .24, .035, "#ffe28a", .2, dot=2)
k.hop("#c9543a", -.1, 1.15, .175, .16, .16, .02, rz=.2)
k.cau("#ecd49a", 0, 1.74, 0, .2, .21, .19, 3)
for s in (1, -1):
    k.cau("#2a1712", s * .07, 1.76, .18, .024)
k.ong("#a8412a", [(-.07, 1.66, .175), (0, 1.635, .19), (.07, 1.66, .175)], .011, 5)
k.tien("#ecd293", [(1.82, .47), (1.84, .46), (2.0, .24), (2.17, .01)], 20)
hoan_tat(k, .5)

k = Khoi("xe-banh-mi")
k.hop("#f0b92e", 0, .75, 0, 1.8, .7, .9, vat=.07, chia=.4).hop("#d92b3a", 0, .48, 0, 1.84, .12, .94, vat=.03).hop("#f7f2e6", 0, 1.12, 0, 1.9, .07, 1)
k.hop("#cfe6ee", 0, 1.38, .32, 1.6, .46, .02).hop("#f7f2e6", 0, 1.62, .1, 1.7, .05, .6)
for s in (1, -1):
    k.hop("#cfe6ee", .8 * s, 1.38, .08, .02, .46, .5)
    k.ong("#8f9aa3", [(.82 * s, 1.1, -.38), (.82 * s, 2.35, -.38)], .025, 6).ong("#8f9aa3", [(.82 * s, 1.1, .38), (.82 * s, 2.2, .38)], .025, 6)
    k.vanh(DEN, .6 * s, .3, .47, .25, .045, rx=math.pi / 2).tru("#c9d2d8", .6 * s, .3, .44, .06, .06, .1, 8)
    for j in range(5):
        a = j * TAU / 5
        k.ong("#c9d2d8", [(.6 * s, .3, .47), (.6 * s + math.sin(a) * .24, .3 + math.cos(a) * .24, .47)], .012, 4)
for i in range(9):
    with k.tai(-.62 + i % 5 * .3 + (i > 4) * .15, 1.23 + (i > 4) * .1, .08, ry=.15 * (i % 3 - 1)):
        k.cau("#dd9a45", 0, 0, 0, .085, .07, .24)
        for j in range(3):
            k.cau("#f4cf8a", 0, .06, -.11 + j * .11, .05, .02, .025, 1)
for i in range(8):
    x = -.98 + i * .28
    V = [(x + dx, 2.45 - .32 * t ** 1.4, -.55 + t * 1.35) for t in np.linspace(0, 1, 5) for dx in (-.14, .14)]
    V += [(x + .14 * u, 2.08 - .1 * math.sqrt(max(0, 1 - u * u)), .81) for u in (-1, -.5, 0, .5, 1)]
    k.them(V, [[2 * j + 1, 2 * j, 2 * j + 2, 2 * j + 3] for j in range(4)] + [[8, 10, 11, 12, 13, 14, 9]], ("#d92b3a", "#f8f2e2")[i % 2])
for i, c in enumerate(("#c92a2a", "#e8a02e", "#4f9a3c")):
    k.tien(c, [(1.15, .045), (1.3, .045), (1.36, .02), (1.4, .012)], 8, tam=(-.75 + i * .13, -.3))
hoan_tat(k)

# ===== CHỢ =====
k = Khoi("sap-cho")
for x in (-1.35, 1.35):
    for z in (-.65, .65):
        k.ong("#8b5e38", [(x, 0, z), (x, 2.12 + (z < 0) * .24, z)], .045, 7)
k.hop(GO_SANG, 0, .78, 0, 2.9, .07, 1.5, vat=.02, chia=.5)
for i in range(7):
    k.hop(GO, -1.23 + i * .41, .4, .62, .39, .62, .05, lech=.1)
    k.hop(GO, -1.23 + i * .41, .4, -.62, .39, .62, .05, lech=.1)
for i in range(8):
    x = -1.4 + i * .4
    z0, z1 = -.95, 1.15
    V = [(x + dx, 2.52 - .34 * t - .07 * math.sin(math.pi * t), z0 + t * (z1 - z0)) for t in np.linspace(0, 1, 6) for dx in (-.2, .2)]
    V += [(x + .2 * u, 2.13 - .13 * math.sqrt(max(0, 1 - u * u)), z1 + .02) for u in (-1, -.5, 0, .5, 1)]
    with k.o("goc" if i % 2 else "mau"):
        k.them(V, [[2 * j + 1, 2 * j, 2 * j + 2, 2 * j + 3] for j in range(5)] + [[10, 12, 13, 14, 15, 16, 11]], "#f8f2e2" if i % 2 else "#ffffff")
hoan_tat(k, .9)


def o_hang(i):
    return -1.05 + (i % 4) * .7, -.33 if i < 4 else .34


k = Khoi("hang-ca")
for i in range(8):
    x, z = o_hang(i)
    ro(k, x, .82, z, .3, .1, "#d8c49a")
    k.tru("#e6f2f6", x, .89, z, .27, .27, .05, 12)
    for j in range(3):
        with k.tai(x + (j - 1) * .15, .96, z, ry=(j - 1) * .15 + .1):
            c = ("#7fa4ba", "#d98f86", "#6d8799")[i % 3]
            k.cau(c, 0, 0, 0, .06, .045, .2, 1).cau("#e6eef0", 0, -.012, .02, .055, .04, .17, 1)
            k.them([(0, 0, -.17), (-.07, .02, -.29), (0, .02, -.24), (.07, .02, -.29)], [[0, 1, 2, 3]], c)
            for s in (1, -1):
                k.cau("#1a1212", .042 * s, .018, .13, .013, muc=1)
for x in (-1.9, 1.9):
    k.tien("#3f8fb0", [(0, .34), (.42, .42), (.46, .44), (.46, .39), (.4, .38)], 16, tam=(x, .3)).tru("#9fd3e6", x, .39, .3, .38, .38, .03, 16)
hoan_tat(k, .5)
k = Khoi("hang-rau")
for i in range(8):
    x, z = o_hang(i)
    ro(k, x, .82, z, .3, .16)
    if i % 4 == 0:
        for j in range(5):
            a = j * TAU / 5
            for m in range(7):
                b = m * 2.4
                k.la("#4f9a3c", (x + math.cos(a) * .14, .92, z + math.sin(a) * .14), (math.cos(b) * .7, 1, math.sin(b) * .7), .24, .13, "#bfe676", .4, dot=3)
    else:
        c = ("", "#e8442e", "#7a4f9e", "#f08a24")[i % 4]
        for j in range(8):
            a = j * 2.39996
            R = .085 * math.sqrt(j)
            y = 1.03 - R * .3
            if i % 4 == 3:
                k.ong(c, [(x + math.cos(a) * R, y - .05, z + math.sin(a) * R - .1), (x + math.cos(a) * R, y, z + math.sin(a) * R + .12)], [.05, .015], 7, c2="#f7a94e")
            else:
                k.cau(c, x + math.cos(a) * R, y, z + math.sin(a) * R, .085, .075 if i % 4 == 1 else .11, .085, 1, lech=.1)
                k.cau("#4f9a3c", x + math.cos(a) * R, y + (.07 if i % 4 == 1 else .1), z + math.sin(a) * R, .04, .015, .04, 1)
hoan_tat(k, .5)
k = Khoi("hang-qua")
for i in range(8):
    x, z = o_hang(i)
    ro(k, x, .82, z, .3, .14)
    c = ("#ffb02e", "#e8442e", "#8cc152", "#ff7f3a")[(i + i // 4) % 4]
    for y, n, R in ((.99, 7, .18), (1.1, 4, .1), (1.2, 1, 0)):
        for j in range(n):
            a = j * TAU / n
            k.cau(c, x + math.cos(a) * R, y, z + math.sin(a) * R, .078, .074, .078, 1, lech=.1)
            k.cau("#5d8a35", x + math.cos(a) * R, y + .073, z + math.sin(a) * R, .02, .012, .02, 1)
for i in range(2):  # dưa hấu
    k.cau("#2f7a34", -.35 + i * .7, .98, .0, .15, .14, .15, 3)
hoan_tat(k, .5)
k = Khoi("hang-hoa")
for i in range(8):
    x, z = o_hang(i)
    k.tien("#7d8f99", [(.82, .11), (1.06, .15), (1.08, .16)], 12, tam=(x, z))
    c = ("#ff8ad4", "#ffd23f", "#e8302a", "#ffffff")[(i + i // 4) % 4]
    for j in range(11):
        a = j * 2.39996
        R = .055 * math.sqrt(j)
        p = np.array([x + math.cos(a) * R * 1.5, 1.42 - R * .6, z + math.sin(a) * R * 1.5])
        k.ong("#4f8f38", [(x + math.cos(a) * R * .4, 1.0, z + math.sin(a) * R * .4), p], .008, 3)
        for m in range(8):
            b = m * TAU / 8
            k.la(c, p, (math.cos(b), .5, math.sin(b)), .085, .05, dot=2, cong=0, phap=(math.cos(b) * .3, 1, math.sin(b) * .3))
        k.cau("#f2a92e", *(p + (0, .015, 0)), .022, muc=1)
        k.la("#4f9a3c", (x, 1.05, z), (math.cos(a), 1.2, math.sin(a)), .3, .08, "#a5d85a", .3, dot=2)
hoan_tat(k, .4, .45)

# ===== TẾT =====
k = Khoi("bep-nau")
for i in range(3):
    a = i * TAU / 3 + .5
    k.hop("#9a5a3c", math.sin(a) * .62, .24, math.cos(a) * .62, .44, .5, .36, ry=a, vat=.09)
k.tien("#46444a", [(.48, .6), (.55, .7), (.9, .78), (1.38, .8), (1.42, .87), (1.46, .87), (1.46, .78), (1.36, .76)], 24)
k.tru("#5d8f9a", 0, 1.37, 0, .76, .76, .03, 24)
for i in range(4):
    a = i * 1.7
    k.hop("#3b7d3a", math.sin(a) * .36, 1.38, math.cos(a) * .36, .34, .14, .34, ry=a, vat=.04)
for s in (1, -1):
    k.vanh("#55525a", .86 * s, 1.16, 0, .13, .035, rz=math.pi / 2, canh=12)
for i in range(6):
    a = i * TAU / 6
    k.ong("#7b5030", [(math.sin(a) * .15, .16, math.cos(a) * .15), (math.sin(a) * 1.0, .1, math.cos(a) * 1.0)], [.07, .08], 7, c2="#a87848")
hoan_tat(k)

k = Khoi("ban-goi")
for i in range(4):
    k.hop(GO_SANG, 0, .87, -.44 + i * .293, 2.35, .08, .285, lech=.07, chia=.5)
for x in (-1, 1):
    for z in (-.45, .45):
        k.hop(GO, x, .42, z, .11, .84, .11)
    k.hop(GO, x, .3, 0, .07, .07, .85)
k.hop(GO, 0, .3, 0, 2, .07, .07)
for x, c in ((-.85, "#fbf6e6"), (.85, "#f0c94e")):
    ro(k, x, .91, .3, .25, .13)
    k.cau(c, x, 1.0, .3, .22, .08, .22)
for i in range(5):
    k.la("#2f7f3c", (.4, .93 + i * .012, -.32), (1, .02, .1 * (i - 2)), .8, .3, "#58ab4a", 0)
for i in range(8):
    k.ong("#e0c98a", [(-.3 + i * .02, .925, -.45), (-.28 + i * .025, .93, -.1)], .007, 3)
hoan_tat(k)

k = Khoi("banh-chung")
k.hop("#357a36", 0, 0, 0, .42, .2, .42, vat=.035, chia=.1)
for s in (-.09, .09):
    k.hop("#e3cb8c", s, 0, 0, .022, .212, .432, vat=.006).hop("#e3cb8c", 0, 0, s, .432, .212, .022, vat=.006)
k.vanh("#e3cb8c", 0, .12, .03, .035, .008, rx=.9, canh=10, ngang=4)
hoan_tat(k, .2, dat=False)

k = Khoi("dong-cui")
for r in range(4):
    for i in range(5 - r):
        x, y = (i - (4 - r) / 2) * .31, .15 + r * .27
        q = rng.uniform(-.08, .08)
        k.ong(("#6b4a30", "#7d5a3a", "#5f4028")[(r + i) % 3], [(x + q, y, -.75), (x, y + .01, 0), (x - q, y, .75)], [.145, .15, .14], 9)
        for z in (-.752, .752):
            k.cau("#dcb27a", x + (q if z < 0 else -q), y, z, .118, .118, .012).cau("#b98a52", x + (q if z < 0 else -q), y, z * 1.008, .05, .05, .01, 1)
hoan_tat(k)

k = Khoi("chum-nuoc")
k.tien("#8f4f2c", [(0, .38), (.15, .52), (.45, .64), (.75, .6), (.95, .46), (1.02, .47), (1.08, .51), (1.12, .5), (1.12, .43), (1.0, .4)], 26)
for y, r in ((.6, .645), (.68, .63)):
    k.vanh("#d9a05a", 0, y, 0, r, .018, canh=26, ngang=5)
k.tru("#5fb3c4", 0, 1.05, 0, .42, .42, .02, 22)
k.tien("#b08a52", [(1.1, .1), (1.2, .13), (1.24, .14)], 12, tam=(.35, 0)).ong(GO, [(.45, 1.2, 0), (1.0, 1.36, 0)], .02, 6)
hoan_tat(k)

k = Khoi("sap-vai")
for x in (-1.2, 1.2):
    for z in (-.6, .6):
        k.ong("#b3b04e", [(x, 0, z), (x, 2.24 + (z < 0) * .19, z)], .045, 7)
k.hop(GO_SANG, 0, .8, 0, 2.5, .07, 1.0, chia=.5)
for i in range(6):
    x = -1.25 + i * .5
    V = [(x + dx, 2.6 - .28 * t - .06 * math.sin(math.pi * t), -.95 + t * 1.9) for t in np.linspace(0, 1, 6) for dx in (-.25, .25)]
    V += [(x + .25 * u, 2.27 - .14 * math.sqrt(max(0, 1 - u * u)), .97) for u in (-1, -.5, 0, .5, 1)]
    k.them(V, [[2 * j + 1, 2 * j, 2 * j + 2, 2 * j + 3] for j in range(5)] + [[10, 12, 13, 14, 15, 16, 11]], ("#2f6f73", "#f8f2e2")[i % 2])
VAI = ("#d92b3a", "#1f4e8c", "#6b4a8c", "#e5b02e", "#2fa36b", "#c75b7a")
for i, c in enumerate(VAI):
    k.ong(c, [(-.95 + i * .38, .96, -.42), (-.95 + i * .38, .96, .42)], .125, 12)
    for z in (.425, -.425):
        k.cau("#f4e6c4", -.95 + i * .38, .96, z, .035, .035, .012, 1)
for i, c in enumerate(VAI[:4]):  # vải treo mềm
    x = -.9 + i * .6
    V = [(x + u * .2, 2.3 - t * .95, -.6 + .045 * math.sin(u * 9 + i) * (t + .2)) for t in np.linspace(0, 1, 5) for u in np.linspace(-1, 1, 9)]
    k.them(V, [[a * 9 + j, (a + 1) * 9 + j, (a + 1) * 9 + j + 1, a * 9 + j + 1] for a in range(4) for j in range(8)], c)
k.ong(GO, [(-1.2, 2.32, -.6), (1.2, 2.32, -.6)], .025, 5)
hoan_tat(k)

k = Khoi("cay-neu")
t = np.linspace(0, 1, 30)
P = np.stack([.9 * t ** 5, t * 9.1 - .35 * t ** 7, 0 * t], 1)
k.ong("#7f9f37", P, .09 * (1 - .7 * t) + .012 * (np.arange(30) % 3 == 0), 8, c2="#c3cf62")
for i in range(16):
    p = P[-1 - i // 3]
    a = i * 2.4
    k.la("#4f9a35", p, (math.cos(a), .2, math.sin(a)), .75, .13, "#b2da5a", .6, dot=3)
k.vanh("#d9b46a", 0, 7, 0, .5, .03, canh=24)
for i in range(3):
    a = i * TAU / 3
    k.ong("#d9b46a", [(math.sin(a) * .5, 7, math.cos(a) * .5), (0, 7.5, 0)], .012, 4)
for i, c in enumerate(("#e8302a", "#ffd23f", "#2f9e44", "#2f9ad6", "#ff8ad4") * 2):
    a = i * TAU / 10
    p, n = np.array([math.sin(a) * .5, 7, math.cos(a) * .5]), np.array([math.cos(a), 0, -math.sin(a)])
    V = [p + n * u * .055 + (.05 * math.sin(s * 5 + i) * math.sin(a), -s * 1.05, .05 * math.sin(s * 5 + i) * math.cos(a)) for s in np.linspace(0, 1, 6) for u in (-1, 1)]
    k.them(V, [[2 * j + 1, 2 * j, 2 * j + 2, 2 * j + 3] for j in range(5)], c)
k.ong("#9aa552", [(0, 6.1, 0), (1.2, 6.02, 0)], .025, 5)
k.tien("#b9b1a2", [(0, .5), (.12, .48), (.25, .34), (.28, .1)], 12)
k.xong(ao=.4, dam=.4, tia=10)

k = Khoi("long-den")
with k.o("sang"):
    n = 20
    k.tien("#ffffff", [(-.47, .12), (-.42, .2), (-.33, .27), (-.25, .285), (-.17, .27), (-.08, .2), (-.03, .12)], n, nep=0)
    k.C[-1] = mau("#ee3228") * (.82 + .18 * (np.arange(len(k.C[-1])) % 2))[:, None]  # nan đèn sáng tối xen kẽ
for y in (-.03, -.485):
    k.tien("#e8b02c", [(y - .025, .125), (y + .025, .125)], 14)
k.ong("#e8b02c", [(0, .0, 0), (0, .08, 0)], .015, 4)
for i in range(7):
    a = i * TAU / 7
    k.ong("#ffd23f", [(math.cos(a) * .02, -.5, math.sin(a) * .02), (math.cos(a) * .035, -.8, math.sin(a) * .035)], .012, 3)
k.cau("#e8302a", 0, -.53, 0, .04, muc=1)
k.xong(dam=0)

# ===== XE, THUYỀN =====
k = Khoi("xe-dap")
for z in (-.55, .55):
    k.vanh("#22252b", 0, .36, z, .33, .03, rz=math.pi / 2, canh=22, ngang=6).vanh("#c9d2d8", 0, .36, z, .295, .012, rz=math.pi / 2, canh=22, ngang=4)
    for i in range(10):
        a = i * TAU / 10
        k.ong("#c9d2d8", [(0, .36, z), (0, .36 + math.sin(a) * .29, z + math.cos(a) * .29)], .005, 3)
    k.tru("#c9d2d8", 0, .36, z, .035, .035, .1, 8)
    with k.o("mau"):
        a = np.linspace(.3, 2.9, 9)
        k.ong("#ffffff", [(0, .36 + math.sin(q) * .39, z + math.cos(q) * .39) for q in a], .03, 5, det=.4)
with k.o("mau"):
    for a, b, r in (((.36, -.55), (.36, -.05), .018), ((.36, -.05), (.84, -.22), .024), ((.36, -.55), (.76, -.2), .016), ((.72, -.18), (.82, .38), .026), ((.36, -.05), (.74, .4), .028), ((.36, .55), (.72, .42), .022), ((.72, .42), (1.0, .34), .024)):
        k.ong("#ffffff", [(0, *a), (0, *b)], r, 7)
k.cau("#22252b", 0, .89, -.26, .1, .035, .15).ong("#c9d2d8", [(-.27, 1.02, .22), (-.24, 1.06, .32), (0, 1.0, .34), (.24, 1.06, .32), (.27, 1.02, .22)], .016, 6)
for s in (1, -1):
    k.ong("#22252b", [(.27 * s, 1.02, .24), (.275 * s, 1.0, .12)], .024, 6)
    k.hop("#22252b", .1 * s, .36 + .1 * s, -.05, .1, .025, .07)
ro(k, 0, .76, .6, .17, .2)
k.vanh("#8f9aa3", .02, .36, -.05, .09, .012, rz=math.pi / 2, canh=14, ngang=4).tru("#8f9aa3", 0, .36, -.05, .03, .03, .12, 6)
hoan_tat(k, .4, .5)

k = Khoi("xe-may")
for z in (-.62, .62):
    k.vanh("#22252b", 0, .33, z, .25, .075, rz=math.pi / 2, canh=22, ngang=8)
    for i in range(6):
        a = i * TAU / 6
        k.ong("#c9d2d8", [(0, .33, z), (0, .33 + math.sin(a) * .22, z + math.cos(a) * .22)], .018, 4)
    with k.tai(0, .33, z, rz=math.pi / 2):
        k.tru("#8f9aa3", 0, 0, 0, .08, .08, .12, 10)
with k.o("mau"):
    k.nan([((0, .62, -.45), (.17, .15, .42), 0, "#ffffff"), ((0, .60, -.12), (.15, .12, .25), 0, "#ffffff"), ((0, .42, .1), (.17, .07, .34), 0, "#ffffff")], .03, 5, .4)
    k.nan([((0, .72, .44), (.21, .30, .07), 0, "#ffffff"), ((0, .98, .4), (.14, .13, .1), 0, "#ffffff"), ((0, .5, .42), (.17, .15, .08), 0, "#ffffff")], .03, 5, .4)
    a = np.linspace(.5, 2.6, 8)
    k.ong("#ffffff", [(0, .33 + math.sin(q) * .36, .62 + math.cos(q) * .36) for q in a], .075, 7, det=.35)
k.nan([((0, .82, -.45), (.15, .06, .3), 0, "#2b2b33"), ((0, .8, -.15), (.13, .055, .2), 0, "#2b2b33")], .025, 5, .5)
k.ong("#22252b", [(-.33, 1.1, .26), (-.2, 1.13, .36), (.2, 1.13, .36), (.33, 1.1, .26)], .025, 7)
for s in (1, -1):
    k.ong("#2b2b33", [(.28 * s, 1.12, .34), (.33 * s, 1.3, .36)], .01, 4).cau("#c9d2d8", .35 * s, 1.34, .36, .07, .045, .02)
    k.ong("#8f9aa3", [(.1 * s, .7, .5), (.1 * s, .33, .62)], .028, 6)
k.cau("#fff6d8", 0, .99, .47, .085, .075, .05).hop("#e8302a", 0, .72, -.86, .18, .08, .04)
k.ong("#c9d2d8", [(.17, .34, .05), (.19, .33, -.4), (.2, .4, -.8)], [.035, .05, .055], 9)
hoan_tat(k, .5, .55)

k = Khoi("thuyen")
S = np.linspace(-1, 1, 17)
rong = lambda s: .85 * (1 - np.abs(s) ** 3.2) ** .7 + .001
V, C = [], []
for s in S:
    w, len_ = rong(s), .5 + .75 * max(0, s) ** 3 + .35 * max(0, -s) ** 3
    for u, (r, y, c) in enumerate(((1, len_, "#c92a2a"), (1.02, len_ - .1, "#2f8f86"), (.94, len_ * .45, "#2f8f86"), (.55, -.12, "#1f6f68"), (0, -.2, "#1f6f68"), (-.55, -.12, "#1f6f68"), (-.94, len_ * .45, "#2f8f86"), (-1.02, len_ - .1, "#2f8f86"), (-1, len_, "#c92a2a"))):
        V.append((w * r, y, s * 3.0))
        C.append(mau(c))
k.them(V, [[i * 9 + j, i * 9 + j + 1, (i + 1) * 9 + j + 1, (i + 1) * 9 + j] for i in range(16) for j in range(8)], np.array(C))
for sd in (1, -1):
    k.ong("#e0442e", [(sd * rong(s), .53 + .75 * max(0, s) ** 3 + .35 * max(0, -s) ** 3, s * 3) for s in S], .05, 6)
    k.cau("#ffffff", .47 * sd, .62, 2.42, .05, .11, .17).cau("#17131a", .5 * sd, .62, 2.46, .035, .07, .09)
for i in range(12):
    s = -.78 + i * .13
    k.hop("#a8855a", 0, .3, s * 3, 2 * rong(s) - .12, .05, .37, lech=.1)
k.hop("#f4f1ea", 0, .82, -.9, 1.1, 1.0, 1.35, vat=.06, chia=.4).hop("#c92a2a", 0, 1.4, -.9, 1.45, .1, 1.7, vat=.04)
for s in (1, -1):
    k.hop("#3b5a66", .56 * s, .98, -.9, .03, .42, .8)
k.hop("#3b5a66", 0, .98, -.21, .7, .42, .03)
k.ong(GO, [(0, .3, .9), (0, 2.9, .9)], [.055, .035], 7).ong("#d9d2bd", [(0, 2.85, .9), (0, 1.2, 2.85)], .01, 3).ong("#d9d2bd", [(0, 2.85, .9), (0, 1.45, -.9)], .01, 3)
V = [(.03 * math.sin(a * 4), 2.82 - .02 * a - b * .42, .9 - a * .62) for a in np.linspace(0, 1, 7) for b in (0, 1)]
k.them(V, [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(6)], "#e8302a")
for x in (.036, -.036):
    k.them([(x, 2.6 + .11 * math.cos(i * TAU / 10) * (1 if i % 2 == 0 else .42), .59 + .11 * math.sin(i * TAU / 10) * (1 if i % 2 == 0 else .42)) for i in range(10)] + [(x, 2.6, .59)], [[i, (i + 1) % 10, 10] for i in range(10)], "#ffd23f")
for i in range(3):
    k.vanh("#e8b02c", .3, .38 + i * .06, 1.55, .2, .035, canh=14, ngang=5)
hoan_tat(k, .8, .6, dat=False)

k = Khoi("thung-chai")
k.tien("#a88650", [(-.1, .3), (.0, .6), (.2, .82), (.36, .87), (.42, .86), (.42, .78), (.3, .76), (.1, .55), (.08, .1)], 24)
k.vanh("#7d6535", 0, .4, 0, .84, .045, canh=26)
for y, r in ((.12, .755), (.24, .85)):
    k.vanh("#8f7040", 0, y, 0, r, .015, canh=26, ngang=4)
k.hop(GO, 0, .32, .1, 1.5, .04, .24).ong(GO_SANG, [(.5, .5, -.9), (.1, .42, .3), (-.1, .4, .8)], .022, 5).hop(GO_SANG, .56, .52, -1.05, .16, .03, .34, ry=-.35)
hoan_tat(k, .5, .6, dat=False)

# ===== CON VẬT: mặt nhìn về +z =====
MAT = "#1a1212"


def mat_thu(k, x, y, z, r):
    for s in (1, -1):
        k.cau(MAT, x * s, y, z, r, r * 1.15, r * .7).cau("#ffffff", x * s + r * .3, y + r * .4, z + r * .55, r * .3, muc=1)


k = Khoi("trau")
with k.o("long"):
    k.nan([((0, 1.06, -.35), (.5, .5, .72), 0, "#ffffff"), ((0, 1.1, .35), (.5, .54, .6), 0, "#ffffff"), ((0, 1.38, .4), (.26, .25, .4), 0, "#ffffff"), ((0, 1.22, .95), (.26, .27, .4), 0, "#ffffff"), ((0, 1.24, 1.22), (.23, .22, .28), 0, "#ffffff")], .05, 8, .3)
    for s in (1, -1):
        k.cau("#ffffff", .37 * s, 1.36, 1.08, .19, .055, .1, xoay_=(0, 0, -.25 * s))
    k.ong("#ffffff", [(0, 1.3, -1.02), (0, 1.1, -1.2), (.03, .6, -1.24)], [.05, .035, .025], 6)
k.cau("#2a2522", .03, .52, -1.24, .055, .14, .055)
k.cau("#8d8078", 0, 1.13, 1.45, .19, .15, .13, 3)
for s in (1, -1):
    k.cau("#2a2522", .07 * s, 1.17, 1.57, .03, .025, .015, 1)
    k.ong("#cfc3aa", [(.15 * s, 1.44, 1.05), (.42 * s, 1.52, .98), (.66 * s, 1.62, .82), (.72 * s, 1.82, .62), (.6 * s, 1.95, .5)], [.085, .08, .065, .04, .01], 8, c2="#5a5048")
mat_thu(k, .2, 1.32, 1.35, .042)
hoan_tat(k, .8, .55)
k = Khoi("trau-chan")
with k.o("long"):
    k.tien("#ffffff", [(-.68, .1), (-.5, .085), (-.35, .11), (-.1, .17), (.1, .2)], 10)
k.tien("#2a2522", [(-.75, .125), (-.7, .125), (-.64, .1)], 10)
hoan_tat(k, .4, .3, dat=False)

k = Khoi("cho")
with k.o("long"):
    k.nan([((0, .42, -.12), (.145, .15, .24), 0, "#ffffff"), ((0, .44, .15), (.15, .17, .19), 0, "#ffffff"), ((0, .55, .27), (.1, .13, .1), 0, "#ffffff"), ((0, .68, .36), (.16, .15, .15), 0, "#ffffff")], .022, 7, .3)
    for s in (1, -1):
        k.ong("#ffffff", [(.09 * s, .78, .33), (.13 * s, .88, .31), (.14 * s, .95, .32)], [.06, .045, .01], 6, det=.55)
    k.ong("#ffffff", [(0, .52, -.33), (0, .66, -.44), (.02, .8, -.4), (.03, .82, -.3)], [.045, .055, .05, .02], 7)
k.cau("#fff4e2", 0, .63, .49, .08, .065, .09).cau("#fff4e2", 0, .4, .27, .1, .12, .08).cau(MAT, 0, .665, .575, .03, .022, .02)
k.cau("#ff7d8a", 0, .575, .52, .03, .012, .045)
mat_thu(k, .068, .72, .485, .027)
k.vanh("#d92b3a", 0, .56, .27, .115, .02, rx=.5, canh=14, ngang=5)
hoan_tat(k, .4, .5)
k = Khoi("cho-chan")
with k.o("long"):
    k.tien("#ffffff", [(-.32, .04), (-.15, .042), (.05, .06)], 8)
k.cau("#fff4e2", 0, -.31, .015, .048, .032, .06)
hoan_tat(k, .3, .3, dat=False)

k = Khoi("meo")
with k.o("long"):
    k.nan([((0, .25, -.05), (.1, .11, .19), 0, "#ffffff"), ((0, .27, .12), (.09, .1, .1), 0, "#ffffff"), ((0, .43, .22), (.125, .11, .11), 0, "#ffffff")], .018, 7, .32)
    for s in (1, -1):
        k.tien("#ffffff", [(.5, .045), (.56, .03), (.6, .003)], 6, tam=(.075 * s, .21))
        k.ong("#ffffff", [(.06 * s, .22, .15), (.06 * s, .04, .16)], .032, 6).ong("#ffffff", [(.07 * s, .22, -.14), (.07 * s, .04, -.13)], .034, 6)
    k.ong("#ffffff", [(0, .28, -.22), (0, .34, -.36), (.03, .52, -.4), (.07, .62, -.34)], [.03, .032, .03, .018], 7)
for s in (1, -1):
    for z in (.17, -.12):
        k.cau("#fff8ea", .063 * s, .025, z, .036, .025, .045)
k.cau("#fff8ea", 0, .395, .315, .05, .036, .03).cau("#ff8a9a", 0, .42, .342, .014, .01, .01, 1).cau("#fff8ea", 0, .26, .19, .06, .08, .04)
mat_thu(k, .055, .455, .31, .025)
hoan_tat(k, .3, .5)

for ten, vit in (("ga", False), ("vit", True)):
    k = Khoi(ten)
    y = .08 if vit else .27
    with k.o("long"):
        k.nan([((0, y, -.02), (.14, .125, .2), 0, "#ffffff"), ((0, y + .06, -.18), (.07, .08, .1), 0, "#ffffff"), ((0, y + .12, .12), (.075, .13, .075), 0, "#ffffff"), ((0, y + .3, .16), (.075, .075, .08), 0, "#ffffff")], .018, 6, .3)
        for s in (1, -1):
            k.cau("#ffffff", .125 * s, y + .02, -.03, .035, .085, .15)
        for i in range(3):
            k.la("#ffffff", (0, y + .08, -.2), ((i - 1) * .5, 1.1, -1), .2, .08, cong=.1, dot=3)
    if vit:
        k.cau("#2f7f4a", 0, y + .31, .165, .079, .078, .084).vanh("#ffffff", 0, y + .2, .13, .07, .014, canh=12, ngang=5)
        k.cau("#f2a832", 0, y + .29, .27, .042, .016, .07)
    else:
        k.cau("#f2b632", 0, y + .29, .255, .02, .02, .045)
        for i in range(3):
            k.cau("#e0202a", 0, y + .385 - abs(i - 1) * .015, .12 + i * .04, .013, .035, .025, 1)
        k.cau("#e0202a", 0, y + .235, .235, .014, .03, .016, 1)
        for s in (1, -1):
            k.ong("#f2b632", [(.055 * s, y - .1, 0), (.055 * s, .02, .01)], .011, 5)
            for j in (-.5, 0, .5):
                k.ong("#f2b632", [(.055 * s, .015, 0), (.055 * s + math.sin(j) * .07, .008, math.cos(j) * .07)], .009, 4)
    mat_thu(k, .062, y + .325, .205, .014)
    hoan_tat(k, .3, .45)

k = Khoi("ga-trong")
k.nan([((0, .42, -.03), (.18, .19, .25), 0, "#c4502a"), ((0, .56, -.2), (.1, .12, .12), 0, "#8f3a20"), ((0, .58, .16), (.12, .18, .11), 0, "#f0a032"), ((0, .79, .24), (.09, .09, .095), 0, "#f0a032")], .02, 6, .35)
for i in range(46):  # lông cổ
    a = i * 2.39996
    y = .74 - (i / 46) * .2
    d = np.array([math.sin(a), 0, math.cos(a)])
    k.la("#ffc23f", np.array([0, y, .2 - (.74 - y) * .15]) + d * .085, d * .45 + (0, -1, 0), .15, .045, "#e0702a", -.05, dot=2, phap=d + (0, .2, 0), len_=d)
for i in range(9):  # đuôi cong
    s = (i - 4) / 4
    P = [(s * .05, .6, -.26), (s * .12, .92 + .04 * (i % 3), -.42), (s * .17, .95 + .05 * (i % 3), -.62), (s * .2, .74, -.78 + abs(s) * .06)]
    k.ong(("#1f5f4a", "#17405a", "#2c7d5a")[i % 3], P, [.02, .05, .045, .008], 6, det=.35)
for s in (1, -1):
    k.cau("#8f3a20", .17 * s, .44, -.03, .045, .12, .19).cau("#1f5f4a", .19 * s, .4, -.1, .035, .07, .13)
for i in range(5):
    k.cau("#e8202c", 0, .9 + .025 * math.sin(i * .8), .14 + i * .045, .018, .055, .03, 1)
k.cau("#e8202c", 0, .69, .315, .02, .05, .025)
k.cau("#f2b632", 0, .785, .355, .024, .024, .055)
mat_thu(k, .075, .82, .29, .019)
hoan_tat(k, .4, .5)
k = Khoi("ga-chan")
k.ong("#f2b632", [(0, .02, 0), (0, -.24, .01)], .02, 6)
for j in (-.55, 0, .55, math.pi):
    k.ong("#f2b632", [(0, -.245, 0), (math.sin(j) * .11, -.258, math.cos(j) * .11)], [.018, .008], 5)
k.xong(dam=0)

k = Khoi("co")
k.nan([((0, 0, 0), (.12, .1, .34), 0, "#ffffff"), ((0, .05, .32), (.05, .05, .15), 0, "#ffffff"), ((0, .1, .46), (.055, .05, .08), 0, "#ffffff")], .025, 6, .3)
k.ong("#f2a832", [(0, .1, .5), (0, .08, .75)], [.025, .005], 5)
for s in (1, -1):
    k.ong("#3a3a3a", [(.04 * s, -.02, -.3), (.04 * s, -.02, -.75)], .012, 4).la("#ffffff", (0, .02, -.25), (s * .25, 0, -1), .35, .14, cong=0)
k.xong(dam=0)
for ten, s in (("co-canh-p", -1), ("co-canh-t", 1)):
    k = Khoi(ten)
    for i in range(9):
        t = i / 8
        k.la("#ffffff", (s * t * .75, .03 * math.sin(t * 3), .12 - t * .1), (s * (.25 + t), 0, -1 + t * .8), .34 + t * .22, .16, "#ffffff" if i < 6 else "#4a4a4a", 0, dot=3)
    k.ong("#ffffff", [(0, .02, .1), (s * .4, .05, .14), (s * .85, .02, .02)], [.05, .04, .015], 6, det=.5)
    k.xong(dam=0)

# ===== MÂY =====
for i in range(2):
    k = Khoi(f"may-{i + 1}")
    ds = []
    for j in range(9):
        a = j * 2.39996
        R = .95 * math.sqrt(j)
        h = 1.35 - R * .28
        ds.append(((math.cos(a) * R * (1.5, 1.2)[i], h * .45, math.sin(a) * R * .8), (h * 1.25, h * .85, h), 0, "#ffffff"))
    k.nan(ds, .16, 5, .2)
    k.xong(dam=0)
xuat("do-vat", 1.15)
