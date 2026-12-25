"""Đồ ngoài phố, chợ, đồ Tết, xe, thuyền, con vật, mây. Xuất do-vat.glb."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from con_vat import *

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
k = Khoi("den-bong")  # chao thuỷ tinh mờ úp dưới nón đèn
with k.o("sang"), k.chat("nhua"):
    for s in (1, -1):
        k.tien("#fff1c4", [(3.13, .015), (3.14, .06), (3.18, .105), (3.25, .13), (3.32, .118), (3.37, .085), (3.41, .07)], 14, tam=(.27 * s, 0))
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

k = Khoi("chum-nuoc")  # chum sành: vai có hai đường chỉ, đáy cháy sẫm, nước lưng miệng, gáo dừa gác ngang
with k.chat("dat-nung", co=1.4):
    P = [(0, .375), (.012, .39), (.15, .5), (.32, .6), (.48, .638), (.58, .641), (.592, .65), (.604, .641), (.655, .632), (.667, .64), (.679, .627), (.8, .578), (.9, .5), (.96, .462), (1.0, .455), (1.04, .478), (1.075, .508), (1.105, .512), (1.122, .497), (1.122, .468), (1.1, .44), (1.0, .418), (.93, .45)]
    k.tien("#8a5239", P, 28, dau=False)
    y = k.V[-1][:, 1]
    k.C[-1] = k.C[-1] * (loang(k.V[-1], .35, .16) * np.interp(y, [0, .25, .7, 1.12], [.62, .92, 1.08, .95]))[:, None]  # da chum cháy không đều trong lò
    k.tien("#5d3a2b", [(0, 0), (.001, .376)], 28, dau=False)
with k.chat("nuoc"):
    k.tru("#3f5a56", 0, 1.03, 0, .43, .43, .006, 24)
with k.chat("go-tron", co=.5):
    with k.tai(.44, 1.165, 0, rz=.17):  # gáo dừa: gáo nửa sọ, cán tre xuyên qua
        k.tien("#4b3021", [(-.085, .02), (-.075, .06), (-.03, .105), (.03, .12), (.034, .112), (-.02, .097), (-.062, .055), (-.07, .01)], 18, dau=False)
        k.ong("#a88a55", [(-.14, .012, 0), (.2, .008, 0), (.56, .02, 0)], [.013, .014, .012], 8)
        with k.chi("gan"):
            for x in (.2, .4):
                k.ong("#8f7343", [(x - .005, .009, 0), (x + .005, .009, 0)], .0165, 8)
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

k = Khoi("long-den")  # đèn lồng Hội An: lụa căng trên nan tre, đai gỗ, tua chỉ
R_LONG = [(-.465, .125), (-.44, .175), (-.39, .23), (-.33, .267), (-.25, .284), (-.17, .267), (-.11, .23), (-.06, .175), (-.035, .125)]
with k.o("sang"), k.chat("vai", co=.4):
    n = 16
    V, C = [], []
    for y, r in R_LONG:
        for i in range(2 * n):  # lụa hơi thắt giữa hai nan
            a = i * TAU / (2 * n)
            V.append((math.sin(a) * r * (1 if i % 2 == 0 else .965), y, math.cos(a) * r * (1 if i % 2 == 0 else .965)))
            C.append(mau("#d23a2c") * (.84 if i % 2 == 0 else 1.06) * (1.1 - 1.2 * abs(y + .25)))
    k.them(V, [[j * 2 * n + i, j * 2 * n + (i + 1) % (2 * n), (j + 1) * 2 * n + (i + 1) % (2 * n), (j + 1) * 2 * n + i] for j in range(8) for i in range(2 * n)], np.array(C))
with k.chat("go-tron", co=.4):
    for y, h in ((-.03, 1), (-.475, -1)):
        k.tien("#6b3d22", [(y - .02, .118), (y - .017, .13), (y + .017, .13), (y + .02, .118)], 20)
    k.ong("#6b3d22", [(0, -.02, 0), (0, .035, 0)], .012, 6)
    k.vanh("#8c6a3a", 0, .058, 0, .022, .005, rz=math.pi / 2, canh=12, ngang=4)
with k.chi("gan"), k.chat("go-tron", co=.4):
    for i in range(n):  # nan tre hằn dưới lụa
        a = i * TAU / n
        k.ong("#8e2a20", [(math.sin(a) * (r + .001), y, math.cos(a) * (r + .001)) for y, r in R_LONG], .003, 3)
with k.chat("vai", co=.3):
    k.cau("#b8322a", 0, -.525, 0, .03, .032, .03, 2).tien("#c79a3c", [(-.575, .022), (-.57, .026), (-.555, .026), (-.55, .018)], 12)
    for i in range(14):
        a, r = i * 2.4, .007 + .0045 * math.sqrt(i)
        k.ong("#b8322a", [(math.cos(a) * r, -.565, math.sin(a) * r), (math.cos(a) * r * 1.35, -.7, math.sin(a) * r * 1.35), (math.cos(a) * r * 1.5, -.8 + .012 * (i % 3), math.sin(a) * r * 1.5)], .0045, 3)
k.xong(dam=0)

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

k = Khoi("thuyen")  # ghe câu gỗ dài 6 m: vỏ ván sơn xanh bạc, be đỏ, mắt ghe, ca bin, lưới và phao
S = np.linspace(-1, 1, 25)
rong = lambda s: .85 * (1 - np.abs(s) ** 3.2) ** .7 + .012
be = lambda s: .5 + .75 * np.maximum(0, s) ** 3 + .35 * np.maximum(0, -s) ** 3
XANH, DO_BE, GO_GHE = "#3f7a78", "#94382c", "#7d6248"
MC = [(1, 1, DO_BE), (1.02, .86, DO_BE), (1.0, .855, XANH), (1.0, .62, XANH), (.985, .615, XANH), (.93, .36, XANH), (.915, .355, XANH), (.72, .08, "#54372c"), (.4, -.16, "#54372c"), (0, -.2, "#54372c")]
MC = [(r, q if q < 0 else q, c) for r, q, c in MC]
ngang = MC + [(-r, q, c) for r, q, c in MC[-2::-1]]
m = len(ngang)
V = [(rong(s) * r, q if q < 0 else be(s) * q, s * 3.0) for s in S for r, q, c in ngang]
C = np.array([mau(c) for s in S for r, q, c in ngang])
C *= loang(np.array(V), .8, .13)[:, None]
with k.chat("kim-loai", co=1.2):  # sơn cũ bong loang
    k.them(V, [[i * m + j + 1, i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1] for i in range(len(S) - 1) for j in range(m - 1)], C)
with k.chat("go", co=1.2, huong="z"):
    # lòng ghe
    T = [(.93, 1), (.92, .5), (.8, .3)]
    T += [(-r, q) for r, q in T[::-1]]
    V = [(rong(s) * r, be(s) * q, s * 2.93) for s in S for r, q in T]
    k.them(V, [[i * 6 + j, i * 6 + j + 1, (i + 1) * 6 + j + 1, (i + 1) * 6 + j] for i in range(len(S) - 1) for j in range(5) if j != 2], GO_GHE)
    for i in range(16):  # ván sàn
        s = -.8 + i * .108
        k.hop("#94795a", 0, .3, s * 3, 2 * rong(min(1, abs(s) + .05)) * .84, .03, .305, vat=.004, lech=.1)
with k.chat("go-tron"):
    for sd in (1, -1):
        k.ong(DO_BE, [(sd * rong(s) * .985, be(s) + .015, s * 2.98) for s in S], .042, 7)
        k.ong(GO_GHE, [(sd * (rong(s) * 1.0 + .012), be(s) * .62, s * 3.0) for s in S[2:-2]], .02, 5)
        for s in np.linspace(-.7, .74, 9):  # đà ngang chống be
            k.hop(GO_GHE, sd * rong(s) * .9, be(s) * .62, s * 2.95, .05, be(s) * .66, .06, vat=.006)
    k.ong(GO_GHE, [(0, -.12, 2.72), (0, .5, 2.96), (0, 1.3, 3.02)], [.05, .055, .05], 8)
with k.chat("son"):  # mắt ghe vẽ hai bên mũi
    for sd in (1, -1):
        s0, y0 = .835, .72
        n = np.array([sd * 1.0, -.1, .62]); n /= np.linalg.norm(n)
        u = np.array([-n[2] * sd, 0, n[0] * sd]); w = np.array([0, 1, 0])
        for r1, r2, c, ra in ((.17, .085, "#e8e2d2", .022), (.075, .07, "#1c1a1a", .028)):
            q = []
            for a in np.linspace(0, TAU, 16, endpoint=False):
                z = 3 * s0 + math.cos(a) * r1
                y = y0 + math.sin(a) * r2 + .02 * math.cos(a)
                hs = np.interp(y / be(z / 3), [.355, .62, 1], [.915, 1, 1.0])
                q.append((sd * (rong(z / 3) * hs + ra), y, z))
            f = list(range(16))
            k.them(q, [f[::-1] if sd > 0 else f], c)
with k.chat("go", co=.8, huong="y"):  # ca bin ván
    k.hop("#d3cbb8", 0, .80, -.9, 1.08, 1.0, 1.32, vat=.008, chia=.4)
with k.chat("go-tron"):
    k.hop(DO_BE, 0, 1.33, -.9, 1.3, .035, 1.58, vat=.01).hop("#8d9793", 0, 1.375, -.9, 1.42, .05, 1.68, vat=.012)
    for s in (1, -1):
        for x in (.545,):
            for z in (-1.22, -.62):
                k.hop("#5f7f7c", x * s, 1.0, z, .03, .4, .46, vat=.005)
    for x in (-.27, .27):
        k.hop("#5f7f7c", x, 1.02, -.235, .44, .36, .03, vat=.005)
with k.chat("kinh"):
    for s in (1, -1):
        for z in (-1.22, -.62):
            k.hop("#26343a", .555 * s, 1.0, z, .02, .32, .38, vat=.002)
    for x in (-.27, .27):
        k.hop("#26343a", x, 1.02, -.225, .36, .28, .02, vat=.002)
with k.chat("go-tron"):
    k.ong(GO, [(0, .3, .9), (0, 1.6, .9), (0, 2.9, .9)], [.05, .042, .03], 9).ong(GO, [(0, 1.3, .92), (0, 1.75, 2.0), (0, 2.0, 2.5)], [.03, .028, .02], 7)
with k.chat("vai", co=.3):
    k.ong("#a89c80", [(0, 2.85, .9), (0, 1.25, 2.95)], .008, 4).ong("#a89c80", [(0, 2.85, .9), (0, 1.42, -.9)], .008, 4).ong("#a89c80", [(0, 2.85, .9), (0, 2.0, 2.5)], .007, 4)
    # cờ Tổ quốc bay nhẹ
    for sd in (1, -1):
        V = [(.035 * math.sin(a * 5) * (a + .2) + sd * .001, 2.82 - .03 * a - b * .42, .87 - a * .62) for a in np.linspace(0, 1, 9) for b in (0, 1)]
        k.them(V, [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2][::sd] for j in range(8)], "#a81f1a")
        x = lambda z: .035 * math.sin((.87 - z) / .62 * 5) * ((.87 - z) / .62 + .2) + sd * .006
        q = [(2.595 + .11 * math.cos(i * TAU / 10) * (1 if i % 2 == 0 else .42), .56 + .11 * math.sin(i * TAU / 10) * (1 if i % 2 == 0 else .42)) for i in range(10)] + [(2.595, .56)]
        k.them([(x(z), y, z) for y, z in q], [[i, (i + 1) % 10, 10][::sd] for i in range(10)], "#e8c23a")
    # đống lưới và cuộn dây
    k.nan([((-.25, .38, 1.75), (.3, .13, .36), 0, "#4f6f62"), ((-.1, .44, 1.62), (.22, .12, .22), 0, "#4f6f62"), ((-.38, .42, 1.95), (.16, .1, .18), 0, "#5c7a68")], .05, 3, .35)
    for i in range(4):
        k.vanh("#b59a62", .36, .335 + i * .036, 1.4, .17 - .008 * i, .02, canh=18, ngang=6)
with k.chat("nhua"):
    for i, (x, z) in enumerate(((-.4, 1.58), (-.08, 1.9), (-.3, 2.05), (0, 1.55))):
        k.cau(("#c4642c", "#d9d2c0")[i % 2], x, .52, z, .065, .06, .065, 2)
hoan_tat(k, .8, .6, dat=False)

k = Khoi("thung-chai")
k.tien("#a88650", [(-.1, .3), (.0, .6), (.2, .82), (.36, .87), (.42, .86), (.42, .78), (.3, .76), (.1, .55), (.08, .1)], 24)
k.vanh("#7d6535", 0, .4, 0, .84, .045, canh=26)
for y, r in ((.12, .755), (.24, .85)):
    k.vanh("#8f7040", 0, y, 0, r, .015, canh=26, ngang=4)
k.hop(GO, 0, .32, .1, 1.5, .04, .24).ong(GO_SANG, [(.5, .5, -.9), (.1, .42, .3), (-.1, .4, .8)], .022, 5).hop(GO_SANG, .56, .52, -1.05, .16, .03, .34, ry=-.35)
hoan_tat(k, .5, .6, dat=False)

# ===== CON VẬT: mặt nhìn về +z. Số liệu giải phẫu nằm trong con_vat.py =====
# Ô "long" để game nhuộm: phần nền gần trắng, vằn và mõm chỉ là sắc đậm nhạt nhân với màu lông.
k = Khoi("trau")
k.mau_san = {"long": "#6b625c"}
trau_nuoc(k)
hoan_tat(k, .8, .5, dat=False)
k = Khoi("trau-chan")
k.mau_san = {"long": "#6b625c"}
chan_trau(k)
hoan_tat(k, .4, .3, dat=False)

k = Khoi("cho")
k.mau_san = {"long": "#c8975c"}
cho_ta(k)
gian(k, 1.12, y=(.28, .925))
hoan_tat(k, .4, .45, dat=False)
k = Khoi("cho-chan")
k.mau_san = {"long": "#c8975c"}
chan_cho(k)
gian(k, 1.18, 1.1)
hoan_tat(k, .3, .3, dat=False)

k = Khoi("meo")
k.mau_san = {"long": "#b39a7c"}
meo_muop(k)
gian(k, 1.08, 1.04)
hoan_tat(k, .3, .45)

k = Khoi("ga")
k.mau_san = {"long": "#b9854c"}
gia_cam(k, "ga")
with k.chat("son"):
    for s in (1, -1):
        chan_chim(k, .055 * s, .0, .16, .0095, .055, c="#c79a3e")
hoan_tat(k, .3, .4)

k = Khoi("vit")  # nổi trên mặt nước: đáy thân ở dưới y = 0
k.mau_san = {"long": "#b0926a"}
gia_cam(k, "vit", y=.07)
gian(k, y=(-.042, .448))
hoan_tat(k, .3, .4, dat=False)

k = Khoi("ga-trong")  # chân rời, khớp ở (+-.07, .27)
with k.tai(0, 0, 0, s=1.36):
    gia_cam(k, "trong", o="goc", y=.305, nen="#8a3a1c", c_canh=("#94401d", "#1d3a34"), c_co=("#c9702a", "#e0a648"), mo_mau="#b08a4a")
gian(k, 1.05, .98, (.235, 1.04))
hoan_tat(k, .4, .45, dat=False)
k = Khoi("ga-chan")
with k.chat("son"):
    chan_chim(k, 0, .0, .285, .0165, .108, c="#c79a3e", y0=-.268)
    with k.chi("gan"):  # cựa
        k.ong("#8a7350", [(0, -.19, -.012), (0, -.187, -.035), (0, -.175, -.052)], [.009, .006, .001], 6)
k.xong(dam=0, dat=False)

k = Khoi("co")
co_bay(k)
k.xong(dam=0, dat=False)
for ten, s in (("co-canh-p", -1), ("co-canh-t", 1)):
    k = Khoi(ten)
    canh_co(k, s)
    k.xong(dam=0, dat=False)

# ===== MÂY =====
for i in range(2):  # mây tích: đáy phẳng xám nhẹ, đỉnh nhiều búi nhỏ chồng lên búi lớn
    k = Khoi(f"may-{i + 1}")
    ds, r_ = [], np.random.default_rng(20 + i)
    for j in range(9):
        a = j * 2.39996
        R = .95 * math.sqrt(j)
        h = 1.35 - R * .28
        p = np.array((math.cos(a) * R * (1.5, 1.2)[i], h * .45, math.sin(a) * R * .8))
        ds.append((tuple(p), (h * 1.15, h * (.76, .84)[i], h * .95), 0, "#ffffff"))
        for q in range(6):  # búi con trên mặt búi lớn
            b, e = r_.uniform(0, TAU), r_.uniform(.1, 1.3)
            d = np.array((math.cos(b) * math.cos(e) * h * 1.0, math.sin(e) * h * .68, math.sin(b) * math.cos(e) * h * .8))
            g = h * r_.uniform(.24, .4)
            ds.append((tuple(p + d), (g, g * .85, g), 0, "#ffffff"))
    with k.chat("phang"):
        k.nan(ds, .13, 3, .28)
    V = k.V[-1]
    V[:, 1] = np.where(V[:, 1] < .05, .05 + (V[:, 1] - .05) * (.55, .8)[i], V[:, 1])
    k.C[-1] = mau("#b9c2cf") + (mau("#ffffff") - mau("#b9c2cf")) * np.clip((V[:, 1:2] + .1) / 1.0, 0, 1)
    k.xong(dam=0)
xuat("do-vat", 1.15)
