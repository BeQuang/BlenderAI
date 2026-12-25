"""Thế giới dưới nước: san hô, rong, xác tàu, Long Cung, trai ngọc, rùa biển, cá voi, sứa.

Chạy: python3 duoi_nuoc.py  (hoặc blender -b -P duoi_nuoc.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *
from thu_vien import _cau as bau

don_canh()
mac_dinh(nau="da", be="hat", xam="da", trang="hat", do="dat-nung", tim="dat-nung", vang="dat-nung", xanh_la="la-xanh")
VANG, NGOC, SON, DA = "#e8b83a", "#2fae9a", "#c9304b", "#8fa3a8"


def thon(a, b, n):
    return [a + (b - a) * i / (n - 1) for i in range(n)]


def canh(k, x, y, z, a, dai, r, tang):
    """Nhánh san hô chẻ đôi dần."""
    nx, ny, nz = x + math.cos(a) * dai * .55, y + dai, z + math.sin(a) * dai * .55
    k.ong("#ffffff", [(x, y, z), ((x + nx) / 2, y + dai * .55, (z + nz) / 2), (nx, ny, nz)], thon(r, r * .72, 3), 5)
    if tang:
        canh(k, nx, ny, nz, a + .9, dai * .74, r * .72, tang - 1)
        canh(k, nx, ny, nz, a - 1.1, dai * .66, r * .7, tang - 1)
    else:
        k.cau("#fff6ea", nx, ny, nz, r * 1.05, muc=1)


k = Khoi("san-ho-1")  # san hô cành, cao 1,8 m
with k.o("mau"):
    for i in range(5):
        canh(k, math.cos(i * 1.26) * .12, -.1, math.sin(i * 1.26) * .12, i * 1.26, .62, .1, 2)
nhe_xong(k, dam=.35, tia=6)

k = Khoi("san-ho-2")  # san hô não và san hô bàn
with k.o("mau"):
    for x, z, r in ((0, 0, .7), (.75, .3, .42), (-.6, .5, .36)):
        P, F = bau(3)
        go = 1 + .05 * np.sin(P[:, 0] * 22 + 3 * np.sin(P[:, 2] * 9)) * np.sin(P[:, 1] * 14)
        k.them(P * go[:, None] * (r, r * .8, r) + (x, r * .3, z), F, np.array([mau("#ffffff") * (.78 + .5 * max(0, g - .97) * 6) for g in go]))
    k.tien("#ffffff", [(0, .12), (.5, .1), (.72, .5), (.8, .95), (.84, .92)], 14, tam=(-.3, -.8))
nhe_xong(k, dam=.4, tia=6)

k = Khoi("san-ho-3")  # san hô ống và quạt biển
with k.o("mau"):
    for i in range(7):
        a, r, h = i * 2.4, .12 + .1 * (i % 3), .7 + .22 * (i % 4)
        x, z = math.cos(a) * r * 2.4, math.sin(a) * r * 2.4
        k.tien("#ffffff", [(-.05, .1), (h * .6, .13), (h, .19), (h - .02, .13), (h * .5, .08)], 8, dau=False, tam=(x, z))
    for i in range(9):
        t = -1 + i * .25
        k.ong("#ffffff", [(.75, 0, 0), (.75 + t * .45, .7, .06), (.75 + t * .8, 1.45 - abs(t) * .35, 0)], thon(.04, .015, 3), 4)
nhe_xong(k, dam=.35, tia=6)

k = Khoi("rong-bien")  # cụm rong cao 3,4 m
for i in range(8):
    a, h = i * 2.4, 2 + .5 * (i % 4)
    x, z = math.cos(a) * .4, math.sin(a) * .4
    P = [(x + .16 * math.sin(j * 1.3 + i), j * h / 6, z + .16 * math.cos(j * 1.1 + i)) for j in range(7)]
    k.ong("#2f7a4a", P, thon(.035, .012, 7), 4, c2="#7fc45a")
    for j in range(1, 7):
        for s in (1, -1):
            k.la("#3f9a55", P[j], (s * math.cos(a), .7, s * math.sin(a)), .55, .15, c2="#9bd15a", cong=.15, dot=2)
nhe_xong(k, dam=.4, tia=6)

k = Khoi("da-bien")  # tảng đá ngầm bám hà
for x, z, r in ((0, 0, 1.4), (1.3, .5, .9), (-1, .8, .8), (.2, -1.2, .7)):
    P, F = bau(2)
    go = 1 + .16 * np.sin(P[:, 0] * 4 + x) * np.cos(P[:, 2] * 5 + z)
    k.them(P * go[:, None] * (r, r * .75, r) + (x, r * .25, z), F, np.array([tron(mau("#3f5560"), mau("#7f9a94"), float(t)) for t in (P[:, 1] + 1) / 2]))
for i in range(12):
    a = i * 2.4
    k.tien(("#ff8a5a", "#ffd23f", "#e6478f")[i % 3], [(-.05, .12), (.1, .08)], 6, tam=(math.cos(a) * 1.1, math.sin(a) * 1.1)) if i < 3 else k.cau("#d9d2bf", math.cos(a) * .9, .8 + .1 * (i % 3), math.sin(a) * .8, .07, muc=1)
nhe_xong(k, dam=.5, tia=6)

k = Khoi("sao-bien")
with k.o("mau"):
    for i in range(5):
        a = i * TAU / 5
        k.ong("#ffffff", [(0, .06, 0), (math.cos(a) * .22, .06, math.sin(a) * .22), (math.cos(a) * .42, .03, math.sin(a) * .42)], [.11, .08, .03], 6)
nhe_xong(k, dam=.2, tia=4)

k = Khoi("tau-dam")  # xác tàu gỗ dài 22 m, nghiêng và gãy đôi, mũi quay về +z
GO, GO2 = "#5a4636", "#7a6248"
for nua, (dz, ry, rz) in enumerate(((-5.6, 0, .24), (5.4, .22, -.1))):
    with k.tai(0, 1.5, dz, ry=ry, rz=rz):
        zs = np.linspace(-5, 5, 9)
        for i, z in enumerate(zs):
            t = (z + 5) / 10
            w = (2.9 if nua == 0 else 2.9 * (1 - t ** 2.2) + .15) * (.86 + .14 * (min(t * 3, 1) if nua == 0 else 1))
            P = [(-w, 2.2, z), (-w * .96, .6, z), (-w * .55, -.9, z), (0, -1.3, z), (w * .55, -.9, z), (w * .96, .6, z), (w, 2.2, z)]
            k.ong(GO, P, .13, 5)
            if i < 8:
                t2 = (zs[i + 1] + 5) / 10
                w2 = (2.9 if nua == 0 else 2.9 * (1 - t2 ** 2.2) + .15)
                for (fx, y) in ((1, 1.9), (.98, 1.2), (.95, .4), (.7, -.5)):
                    for s in (1, -1):
                        if rng.random() < .8:
                            z2 = zs[i + 1]
                            k.them([(s * w * fx, y, z), (s * w2 * fx, y, z2), (s * w2 * fx * .97, y - .62, z2), (s * w * fx * .97, y - .62, z)], [[0, 1, 2, 3]], GO2 if rng.random() < .6 else GO)
                            k.them([(s * (w * fx - .05), y, z), (s * (w2 * fx - .05), y, z2), (s * (w2 * fx * .97 - .05), y - .62, z2), (s * (w * fx * .97 - .05), y - .62, z)], [[3, 2, 1, 0]], "#3f3128")
        for x in np.linspace(-2.2, 2.2, 6):
            if rng.random() < .85:
                hop_nhe(k, GO2, float(x) * (1 if nua == 0 else .55), 1.5, -1 if nua else 0, .7, .1, 7 if nua else 9.4, day=True)
        k.ong(GO, [(0, 1.4, 1 if nua == 0 else -2), (.4 if nua else 0, 7.5 if nua == 0 else 4.4, 1.4 if nua == 0 else -2.6)], [.22, .14], 7)
        if nua == 0:
            k.ong(GO, [(-3, 5.8, 1.3), (3, 6.1, 1.3)], .1, 5)
            k.them([(-2.8, 5.8, 1.35), (2.7, 6, 1.35), (1.7, 2.8, 1.9), (.2, 3.9, 1.7), (-2, 2.5, 1.9)], [[0, 4, 3, 2, 1]], "#b9ae92")
            k.them([(-2.8, 5.8, 1.3), (2.7, 6, 1.3), (1.7, 2.8, 1.85), (.2, 3.9, 1.65), (-2, 2.5, 1.85)], [[0, 1, 2, 3, 4]], "#8f8670")
            hop_nhe(k, GO, 0, 2.6, -3.6, 4.6, 2.2, 2.4)
            with k.o("den"):
                for x in (-1.3, 0, 1.3):
                    tam(k, "#ffcf6a", x, 2.9, -4.82, .7, .7, math.pi)
for i in range(14):
    k.cau(("#4f9a6a", "#ff8a5a", "#7fc4b0")[i % 3], rng.uniform(-2.6, 2.6), rng.uniform(.5, 3), rng.uniform(-9, 9), .22, muc=1)
nhe_xong(k, dam=.5, tia=8)

k = Khoi("long-cung")  # Long Cung 24 x 14 m trên bệ đá, mặt tiền +z
for i in range(3):
    hop_nhe(k, "#9fc4c0", 0, .3 + i * .5, 0, 27 - i * 1.6, .6, 17 - i * 1.6)
hop_nhe(k, "#b9ddd6", 0, .6, 8.6, 6, 1.1, 2.4, tren=(1, .3))
for x in np.linspace(-10, 10, 6):
    for z in (-5, 5):
        k.tru(SON, float(x), 4.4, z, .42, .48, 5.8, 10).tru(VANG, float(x), 1.75, z, .62, .7, .5, 10)
        if z > 0:  # rồng quấn cột
            Q = [(x + math.cos(t * 1.1) * .62, 2.2 + t * .42, z + math.sin(t * 1.1) * .62) for t in range(12)]
            k.ong(VANG, Q, thon(.08, .2, 12), 5)
            k.cau(VANG, *Q[-1], .3, .26, .36, 1)
with k.o("tuong"):
    hop_nhe(k, "#d9fff4", 0, 4.4, -.5, 18, 5.6, 7.6)
with k.o("den"):
    for x in (-6.4, -3.6, 3.6, 6.4):
        tam(k, "#8ff0e0", x, 4.2, 3.33, 1.7, 3.6)
    a = np.linspace(0, TAU, 20, endpoint=False)
    k.them([(math.cos(q) * 1.6, 3.6 + math.sin(q) * 1.9, 3.36) for q in a], [list(range(20))], "#ffe9a0")
mai_doc(k, NGOC, 0, 7.5, 0, 23, 13, 2.6, nho=1.1, song=22)
hop_nhe(k, "#d9fff4", 0, 10.2, 0, 11, 2, 5.4)
mai_doc(k, NGOC, 0, 11.2, 0, 12.4, 7.4, 2.3, nho=1, song=12)
for x, y, z in ((11.9, 8, 6.9), (6.7, 11.6, 4)):  # đầu đao cong vút
    for s in (1, -1):
        for t in (1, -1):
            k.ong(VANG, [(s * (x - 1), y - .7, t * (z - .6)), (s * (x + .5), y - .3, t * (z + .4)), (s * (x + 1.1), y + 1, t * (z + .8))], [.2, .16, .04], 5)
for s in (1, -1):  # hai rồng chầu ngọc trên nóc
    Q = [(s * (5.4 - t * .52), 14 + .5 * math.sin(t * 1.3), 0) for t in range(9)]
    k.ong(VANG, Q, thon(.1, .32, 9), 6)
    k.cau(VANG, s * .95, 14.4, 0, .5, .4, .36, 2)
with k.o("sang"):
    k.cau("#fff6c0", 0, 14.9, 0, .55, muc=2)
nhe_xong(k, dam=.45)

k = Khoi("cot-rong")  # trụ đá có rồng cuốn, ngọc sáng trên đỉnh, cao 6 m
k.tru(DA, 0, .25, 0, .9, 1.1, .5, 8).tru("#a9c0c0", 0, 2.6, 0, .4, .5, 4.4, 10)
Q = [(math.cos(t * .9) * .62, .6 + t * .27, math.sin(t * .9) * .62) for t in range(16)]
k.ong(NGOC, Q, thon(.07, .2, 16), 6).cau(NGOC, *Q[-1], .3, .26, .4, 1)
with k.o("sang"):
    k.cau("#bff8ff", 0, 5.4, 0, .5, muc=2)
nhe_xong(k, dam=.4, tia=8)

k = Khoi("trai-ngoc")  # trai khổng lồ rộng 1,4 m hé miệng
for s, rx in ((1, -.12), (-1, -1.05)):
    a = np.linspace(-1.35, 1.35, 13)
    with k.tai(0, .22, -.5, rx=rx):
        V = [(0, 0, 0)] + [(math.sin(q) * .78 * (1 + .06 * (i % 2)), s * -.12 * (1 if i % 2 else .6), math.cos(q) * 1.12 * (1 + .06 * (i % 2))) for i, q in enumerate(a)] + [(0, s * -.3, .5)]
        F = [[0, i + 1, i + 2] for i in range(12)]
        k.them(V[:14], F, "#f7d9e6")
        G = [[14, i + 2, i + 1] for i in range(12)] + [[14, 1, 0], [14, 0, 13]]
        k.them([(x, y - s * .02, z) for x, y, z in V], G if s > 0 else [g[::-1] for g in G], "#8a6f9a")
k.cau("#ff9fb8", 0, .2, .05, .5, .1, .4, 1)
nhe_xong(k, dam=.3, tia=6)

k = Khoi("rua-bien")  # rùa biển dài 1,8 m, đầu về +z
k.cau("#5f7a3a", 0, .1, 0, .62, .32, .8, 3).cau("#e8dca8", 0, -.02, 0, .56, .24, .74, 2)
for i in range(9):
    a = i * TAU / 8
    x, z = (0, 0) if i == 8 else (math.cos(a) * .34, math.sin(a) * .46)
    k.cau("#8aa04a", x, .34 - .16 * (i < 8), z, .15, .1, .17, 1)
k.cau("#8fae5a", 0, .12, .98, .17, .16, .24, 2)
for s in (1, -1):
    k.cau("#16161c", s * .14, .18, 1.08, .035, muc=1)
    k.la("#7f9f4f", (s * .45, .05, .5), (s * 1, -.1, -.25), 1.1, .42, c2="#a9c46a", cong=.1)
    k.la("#7f9f4f", (s * .35, .02, -.6), (s * .7, -.1, -.8), .55, .3, c2="#a9c46a", cong=.1)
nhe_xong(k, dam=.4, tia=8)

k = Khoi("ca-voi")  # cá voi lưng gù dài 15 m, đầu về +z
Z = [(-7.4, .12, .14), (-6, .42, .5), (-4, 1, 1.05), (-1.5, 1.6, 1.6), (1.5, 1.9, 1.75), (4, 1.75, 1.6), (6, 1.2, 1.1), (7.2, .5, .45)]
n = 16
a = np.linspace(0, TAU, n, endpoint=False)
V = [(math.cos(q) * w, math.sin(q) * h * (.9 if math.sin(q) < 0 else 1), z) for z, w, h in Z for q in a]
C = np.array([mau("#e9eef0") if math.sin(q) < -.35 else mau("#33506b") for z, w, h in Z for q in a])
k.them(V, [[i * n + j, (i) * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j][::1] for i in range(len(Z) - 1) for j in range(n)] + [list(range(n))[::-1], [(len(Z) - 1) * n + j for j in range(n)]], C)
for i in range(7):
    k.ong("#c9d6dc", [((i - 3) * .36, -1.35 + .1 * abs(i - 3), 5.4), ((i - 3) * .46, -1.62 + .08 * abs(i - 3), 2), ((i - 3) * .3, -1.4, -.6)], .05, 4)
for s in (1, -1):
    k.la("#2f4a64", (s * 1.5, -.6, 2.6), (s * 1, -.35, -.7), 4.6, 1.5, c2="#e9eef0", cong=.12)
    k.la("#33506b", (0, .1, -7), (s * 1, .05, -.55), 3, 1.5, cong=0)
    k.cau("#ffffff", s * 1.62, -.1, 4.7, .15, muc=1).cau("#10131a", s * 1.72, -.1, 4.74, .1, muc=1)
k.la("#33506b", (0, 1.4, -2.4), (0, .7, -1), 1.4, .9, cong=0, phap=(1, 0, 0))
nhe_xong(k, dam=.4, tia=8)

k = Khoi("sua")  # sứa phát sáng cao 1,6 m
with k.o("sang"):
    k.tien("#ffc6ef", [(0, .5), (.06, .56), (.24, .5), (.42, .32), (.5, .08)], 14)
    for i in range(10):
        a = i * TAU / 10
        k.ong("#e6a8ff", [(math.cos(a) * .42, .02, math.sin(a) * .42), (math.cos(a + .3) * .36, -.5, math.sin(a + .3) * .36), (math.cos(a) * .4, -1.1 - .2 * (i % 2), math.sin(a) * .4)], [.022, .016, .006], 4)
nhe_xong(k, dam=0, tia=4)

xuat("duoi-nuoc", cach=24)
