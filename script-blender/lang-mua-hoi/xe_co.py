"""Xe cộ, thuyền, máy bay lái được. Mũi xe hướng +z, bánh xe là mô hình riêng để game quay. Xuất xe-co.glb.

Ô `mau` là màu sơn, `den` là đèn pha và kính sáng ban đêm.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nhe import *

don_canh()
KIN, DEN, CROM = "#2f4552", "#22252b", "#c9d2d8"


def den_pha(k, x, y, z, r=.13, sau=False):
    for s in (1, -1):
        with k.o("den"):
            k.cau("#ff4a3a" if sau else "#fff6d8", s * x, y, z, r, r * .8, .05, 1)


def cabin(k, tram, mau_noc=None, n=3.4):
    """Kính quanh xe và nóc cùng màu sơn."""
    vo(k, KIN, tram, n, 16)
    dinh = max(t[3] for t in tram)
    noc = [t for t in tram if t[3] > dinh - .12]
    with k.o("mau" if mau_noc is None else "goc"):
        vo(k, mau_noc or "#ffffff", [(z, w * .93, y1 - .07, y1 + .035) for z, w, y0, y1 in noc], 3, 14)


def tru_kinh(k, x, y0, y1, z0, z1):
    for s in (1, -1):
        with k.o("mau"):
            k.ong("#ffffff", [(s * x, y0, z0), (s * x * .86, y1, z1)], .05, 5)


def bien_so(k, y, z):
    hop_nhe(k, "#f7f7f2", 0, y, z, .5, .16, .03, day=True)
    hop_nhe(k, "#22252b", 0, y, z + (.02 if z > 0 else -.02), .36, .06, .01, day=True)


def xe(ten, than, kinh, W, *, den=(.62, .72), z0=-2.1, z1=2.1, them=None, bong=.35):
    k = Khoi(ten)
    with k.o("mau"):
        vo(k, "#ffffff", than, 5, 24)
    vo(k, DEN, [(z0 * .97, W * .8, .24, .42), (z1 * .97, W * .8, .24, .42)], 6, 12)
    cabin(k, kinh)
    den_pha(k, *den, z1 - .02)
    den_pha(k, *den, z0 + .02, sau=True)
    hop_nhe(k, DEN, 0, .46, z1 - .02, W * .9, .13, .08, day=True)
    hop_nhe(k, CROM, 0, .38, z1 + .01, W * 1.5, .1, .1, day=True).hop(CROM, 0, .38, z0 - .01, W * 1.5, .1, .1)
    bien_so(k, .5, z1 + .05)
    bien_so(k, .55, z0 - .05)
    for s in (1, -1):  # gương, tay nắm, hốc bánh
        with k.o("mau"):
            k.cau("#ffffff", s * (W + .08), 1.02, kinh[-1][0] - .35, .1, .08, .06, 1)
        for z in (-.25, .55):
            hop_nhe(k, CROM, s * (W + .005), .85, z - .3, .03, .035, .18, day=True)
        for z in (z0 * .62, z1 * .64):
            k.vanh(DEN, s * (W - .02), .36, z, bong + .02, .06, rz=math.pi / 2, canh=16, ngang=5)
    if them:
        them(k)
    hoan(k)


def hoan(k, **kw):
    nhe_xong(k, ao=.7, dam=.5, tia=12, **kw)


# than: (z, nửa rộng, đáy, mặt trên). kinh: khoang kính.
xe("xe-con", [(-2.1, .72, .42, .86), (-1.9, .86, .34, .98), (-.9, .92, .3, 1.0), (.8, .92, .3, .98), (1.75, .86, .32, .84), (2.1, .7, .4, .7)],
   [(-1.75, .66, .9, 1.02), (-1.15, .76, .9, 1.46), (-.1, .79, .9, 1.55), (.45, .77, .9, 1.48), (1.15, .7, .88, 1.0)], .9)
xe("xe-the-thao", [(-2.15, .8, .42, .92), (-1.5, .98, .3, .96), (0, .97, .26, .86), (1.3, .96, .26, .78), (2.0, .82, .28, .6), (2.25, .5, .32, .48)],
   [(-1.7, .55, .84, .98), (-.7, .72, .82, 1.24), (.0, .74, .8, 1.28), (1.05, .62, .74, .84)], .95, den=(.66, .58), z0=-2.15, z1=2.2,
   them=lambda k: (hop_nhe(k, DEN, 0, 1.18, -1.98, 1.7, .06, .36, day=True), [hop_nhe(k, DEN, s * .6, 1.03, -1.95, .06, .3, .16) for s in (1, -1)], hop_nhe(k, "#ffffff", 0, .885, .9, .3, .01, 1.7, rx=.09)))


def jeep(k):
    k.vanh(DEN, 0, .95, -2.12, .32, .13, rx=math.pi / 2, canh=14, ngang=6)
    for x in (-.5, .5):
        hop_nhe(k, DEN, x, 1.93, -.4, .06, .06, 1.9, day=True)
    for z in (-1.2, .4):
        hop_nhe(k, DEN, 0, 1.97, z, 1.5, .06, .06, day=True)
    hop_nhe(k, "#c98f4e", 0, 2.1, -.5, 1.0, .24, 1.0, day=True)


xe("xe-jeep", [(-1.95, .86, .5, 1.16), (-1.5, .95, .46, 1.2), (.7, .95, .46, 1.18), (1.6, .9, .48, 1.1), (1.95, .82, .54, 1.0)],
   [(-1.8, .84, 1.1, 1.8), (-1.6, .86, 1.1, 1.86), (.3, .86, 1.1, 1.86), (.75, .8, 1.1, 1.2)], .93, den=(.64, .86), z0=-1.95, z1=1.95, them=jeep, bong=.42)


def sao_vang(k):
    for s in (1, -1):
        hop_nhe(k, "#1f5f3a", s * .925, .72, -.05, .02, .22, 3.3, day=True)
        hop_nhe(k, "#ffd23f", s * .935, .72, -.05, .02, .05, 3.3, day=True)
    hop_nhe(k, DEN, 0, 1.62, -.2, 1.1, .06, .26, day=True)
    for s in (1, -1):
        with k.o("den"):
            hop_nhe(k, ("#ff3b30", "#2f6fff")[s > 0], s * .3, 1.71, -.2, .46, .14, .22, day=True)


xe("xe-cong-an", [(-2.1, .72, .42, .86), (-1.9, .86, .34, .98), (-.9, .92, .3, 1.0), (.8, .92, .3, .98), (1.75, .86, .32, .84), (2.1, .7, .4, .7)],
   [(-1.75, .66, .9, 1.02), (-1.15, .76, .9, 1.46), (-.1, .79, .9, 1.55), (.45, .77, .9, 1.48), (1.15, .7, .88, 1.0)], .9, them=sao_vang)

k = Khoi("bien-taxi")
hop_nhe(k, "#ffcf3f", 0, 1.68, -.2, .62, .22, .24, day=True)
with k.o("den"):
    tam(k, "#ffffff", 0, 1.68, -.07, .5, .14).them([(-.25, 1.61, -.33), (.25, 1.61, -.33), (.25, 1.75, -.33), (-.25, 1.75, -.33)], [[3, 2, 1, 0]], "#ffffff")
k.xong(dam=0)

k = Khoi("xe-tai")
with k.o("mau"):
    vo(k, "#ffffff", [(1.2, 1.0, .5, 2.2), (1.5, 1.05, .45, 2.35), (2.5, 1.05, .45, 2.3), (2.95, .98, .5, 1.5), (3.05, .9, .5, 1.3)], 6, 24)
vo(k, KIN, [(1.75, 1.07, 1.45, 2.05), (2.45, 1.065, 1.45, 2.05)], 8, 12)
vo(k, KIN, [(2.5, .92, 1.45, 2.12), (2.86, .9, 1.42, 1.72)], 6, 12)
hop_nhe(k, DEN, 0, .55, -.9, 1.0, .24, 6, day=True)
hop_nhe(k, "#a8713d", 0, .84, -1.0, 2.2, .14, 4.3, day=True)
for s in (1, -1):
    for y in (1.12, 1.5):
        hop_nhe(k, "#2f7f79", s * 1.08, y, -1.0, .06, .28, 4.3, day=True)
    for z in (-3, -1.6, -.2, 1.0):
        hop_nhe(k, "#235f5a", s * 1.08, 1.25, z, .1, .9, .1)
for y in (1.12, 1.5):
    hop_nhe(k, "#2f7f79", 0, y, -3.12, 2.2, .28, .06, day=True)
for i in range(7):
    hop_nhe(k, ("#c98f4e", "#d9b04a", "#8fae4a")[i % 3], -.55 + (i % 2) * 1.05, 1.25 + (i // 4) * .7, -2.5 + (i % 4) * 1.0, .9, .7, .85, lech=.1)
den_pha(k, .75, .8, 3.02)
den_pha(k, .85, .7, -3.13, sau=True)
hop_nhe(k, CROM, 0, .52, 3.05, 2, .16, .14, day=True)
bien_so(k, .75, 3.1)
hoan(k)

k = Khoi("xe-buyt")
with k.o("mau"):
    vo(k, "#ffffff", [(-4.4, 1.12, .55, 2.75), (-4.2, 1.2, .42, 2.95), (4.0, 1.2, .42, 2.95), (4.4, 1.12, .5, 2.7)], 9, 24)
hop_nhe(k, "#f7f2e6", 0, 1.1, 0, 2.43, .24, 8.2, day=True)
for s in (1, -1):
    for i in range(7):
        with k.o("den"):
            tam(k, "#5f8296", s * 1.215, 1.95, -3.4 + i * 1.12, .98, .95, s * math.pi / 2)
    hop_nhe(k, DEN, s * 1.21, 1.45, 3.7, .02, 1.9, .7, day=True) if s > 0 else None
with k.o("den"):
    tam(k, "#5f8296", 0, 1.95, 4.42, 2, 1.1)
    tam(k, "#ffcf3f", 0, 2.68, 4.42, 1.6, .22)
tam(k, "#33454f", 0, 2, -4.42, 1.9, .9, math.pi)
den_pha(k, .85, .85, 4.4)
den_pha(k, .9, .95, -4.41, sau=True)
hop_nhe(k, DEN, 0, .5, 4.42, 2.2, .18, .1, day=True)
hop_nhe(k, "#dfe3e2", 0, 3.05, -1, 1.4, .25, 2.2)
hoan(k)

# ===== XE HAI, BA BÁNH =====
k = Khoi("xe-tay-ga")
with k.o("mau"):
    k.nan([((0, .62, -.5), (.18, .2, .42), 0, "#ffffff"), ((0, .72, -.75), (.13, .1, .25), 0, "#ffffff"), ((0, .7, .5), (.2, .34, .08), .0, "#ffffff"), ((0, 1.02, .44), (.15, .12, .11), 0, "#ffffff"), ((0, .36, .05), (.18, .06, .42), 0, "#ffffff"), ((0, .52, .7), (.1, .08, .22), 0, "#ffffff")], .04, 4, .4)
k.nan([((0, .84, -.52), (.16, .06, .34), 0, "#6b3a26"), ((0, .85, -.2), (.13, .05, .16), 0, "#6b3a26")], .035, 3, .5)
k.ong(DEN, [(-.34, 1.14, .28), (-.18, 1.16, .4), (.18, 1.16, .4), (.34, 1.14, .28)], .025, 5)
with k.o("den"):
    k.cau("#fff6d8", 0, 1.04, .54, .09, .08, .04, 1)
    k.cau("#ff4a3a", 0, .7, -.98, .09, .05, .03, 1)
for z in (-.62, .66):
    k.vanh(DEN, 0, .28, z, .21, .075, rz=math.pi / 2, canh=16, ngang=6)
    k.cau(CROM, 0, .28, z, .05, .14, .14, 1)
hoan(k)

k = Khoi("xich-lo")  # khách ngồi trước
for x in (-.55, .55):
    k.vanh(DEN, x, .42, .75, .38, .035, rz=math.pi / 2, canh=18, ngang=5)
k.vanh(DEN, 0, .42, -1.0, .38, .035, rz=math.pi / 2, canh=18, ngang=5)
for x, z in ((-.55, .75), (.55, .75), (0, -1)):
    for i in range(6):
        a = i * TAU / 6
        k.ong(CROM, [(x, .42, z), (x, .42 + math.sin(a) * .37, z + math.cos(a) * .37)], .01, 3)
with k.o("mau"):
    hop_nhe(k, "#ffffff", 0, .62, .6, .92, .16, .9, day=True)
    hop_nhe(k, "#ffffff", 0, .95, .15, .92, .8, .12, rx=-.15, day=True)
    for s in (1, -1):
        k.ong("#ffffff", [(s * .46, .7, 1.0), (s * .48, .95, .8), (s * .47, .95, .2)], .035, 5)
    k.ong("#ffffff", [(0, .55, .2), (0, .5, -.6), (0, .9, -.75)], .035, 6)
hop_nhe(k, "#fff2d8", 0, .75, .62, .8, .12, .7, day=True)
a = np.linspace(-.5, 1.5, 6)
V = [(s * .5, .95 + math.cos(q) * .95 - .1, .35 + math.sin(q) * .75) for q in a for s in (-1, 1)]
with k.o("mau"):
    k.them(V, [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2][::-1] for i in range(5)], "#ffffff").them(V, [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(5)], "#c9c9c9")
hop_nhe(k, DEN, 0, 1.0, -.85, .24, .08, .32, day=True)
k.ong(DEN, [(-.4, 1.12, .02), (.4, 1.12, .02)], .03, 5)
hop_nhe(k, "#5a3620", 0, .36, 1.25, .8, .06, .36, day=True)
hoan(k)

k = Khoi("xe-lam")  # xe lam ba bánh
with k.o("mau"):
    vo(k, "#ffffff", [(-1.7, .72, .5, 1.1), (-1.6, .78, .42, 1.15), (.5, .78, .42, 1.15), (.9, .6, .45, 1.5), (1.45, .34, .5, 1.2)], 5, 20)
vo(k, KIN, [(.75, .56, 1.1, 1.7), (1.15, .42, 1.05, 1.35)], 4, 12)
with k.o("mau"):
    vo(k, "#ffffff", [(-1.75, .78, 1.82, 1.94), (.9, .74, 1.82, 1.94), (1.15, .5, 1.78, 1.86)], 6, 16)
for s in (1, -1):
    for z in (-1.6, -.5, .6):
        k.ong(CROM, [(s * .72, 1.1, z), (s * .72, 1.85, z)], .03, 5)
    hop_nhe(k, "#7a4a2a", s * .5, 1.02, -.6, .3, .1, 1.8, day=True)
k.vanh(DEN, 0, .28, 1.25, .22, .08, rz=math.pi / 2, canh=14, ngang=6)
for s in (1, -1):
    k.vanh(DEN, s * .64, .28, -1.0, .22, .08, rz=math.pi / 2, canh=14, ngang=6)
with k.o("den"):
    k.cau("#fff6d8", 0, 1.0, 1.46, .1, .1, .05, 1)
hoan(k)

# ===== BÁNH XE =====
for ten, r, w in (("banh-xe", .36, .2), ("banh-to", .48, .3)):
    k = Khoi(ten)
    k.tien(DEN, [(-w / 2, r * .82), (-w * .36, r), (w * .36, r), (w / 2, r * .82)], 18)
    k.tien(CROM, [(-w * .54, r * .3), (-w * .5, r * .6), (w * .5, r * .6), (w * .54, r * .3)], 10)
    for i in range(5):
        a = i * TAU / 5
        for s in (1, -1):
            hop_nhe(k, "#5b6770", math.sin(a) * r * .42, s * w * .53, math.cos(a) * r * .42, .06, .03, .06, day=True)
    # xoay nằm: trục quay theo x
    k.V = [np.stack([v[:, 1], v[:, 0], -v[:, 2]], 1) for v in k.V]
    k.xong(ao=.3, dam=.4, tia=8, dat=False)

# ===== THUYỀN =====
k = Khoi("ca-no")
with k.o("mau"):
    vo(k, "#ffffff", [(-2.6, .95, -.25, .62), (-1, 1.08, -.38, .66), (1, 1.0, -.38, .78), (2.3, .6, -.1, .98), (3.1, .1, .5, 1.12)], 3, 20)
vo(k, "#f7f7f2", [(-2.5, .8, .5, .7), (0, .9, .5, .73), (1.5, .72, .6, .92), (2.6, .3, .8, 1.06)], 4, 14)
hop_nhe(k, "#c98f4e", 0, .72, -1.0, 1.4, .06, 2.2, day=True)
for x in (-.42, .42):
    hop_nhe(k, "#f4ead2", x, .95, -.5, .6, .18, .6, day=True)
    hop_nhe(k, "#f4ead2", x, 1.25, -.8, .6, .55, .14, rx=-.15, day=True)
hop_nhe(k, "#f4ead2", 0, .95, -2.0, 1.5, .2, .6, day=True)
V = [(-.8, .85, .7), (.8, .85, .7), (.62, 1.4, .25), (-.62, 1.4, .25)]
k.them(V, [[0, 1, 2, 3]], "#9ec4d1").them(V, [[3, 2, 1, 0]], "#7fa9bd")
hop_nhe(k, DEN, 0, .7, -2.85, .5, .8, .4, day=True)
with k.o("den"):
    k.cau("#ff4a3a", -.3, 1.0, 2.35, .06, muc=1).cau("#39d353", .3, 1.0, 2.35, .06, muc=1)
hoan(k, dat=False)

k = Khoi("ghe-ba-la")  # ghe tam bản
vo(k, "#7a4a2a", [(-3, .3, .35, .75), (-2, .7, -.05, .55), (0, .92, -.2, .48), (2, .7, -.05, .56), (3.1, .22, .4, .85)], 2.6, 16)
vo(k, "#a8713d", [(-2.4, .5, .42, .62), (0, .8, .36, .53), (2.4, .5, .44, .66)], 5, 12)
for z in (-1.4, 0, 1.3):
    hop_nhe(k, "#c98f4e", 0, .56, z, 1.5, .06, .4, day=True)
for s in (1, -1):
    k.cau("#ffffff", s * .34, .6, 2.62, .05, .1, .15, 1).cau(DEN, s * .37, .6, 2.66, .03, .06, .08, 1)
hoan(k, dat=False)
k = Khoi("ghe-hang")  # ghe bán trái cây, có cây bẹo
vo(k, "#5f7f4a", [(-4, .5, .3, 1.1), (-2.6, 1.1, -.1, .85), (0, 1.35, -.3, .75), (2.6, 1.0, -.1, .9), (4.2, .3, .6, 1.4)], 2.8, 18)
hop_nhe(k, "#a8713d", 0, .8, 0, 2.2, .06, 5.6, day=True)
a = np.linspace(0, math.pi, 7)
V = [(-math.cos(q) * 1.15, .8 + math.sin(q) * 1.25, z) for q in a for z in (-.4, -3)]
k.them(V, [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(6)], "#b8964f").them(V, [[2 * i + 1, 2 * i + 3, 2 * i + 2, 2 * i] for i in range(6)], "#8f7238")
for i in range(40):
    c = ("#ff9a1f", "#d9342f", "#8fce52", "#ffd23f")[i % 4]
    k.cau(c, rng.uniform(-.8, .8), .95 + rng.uniform(0, .35), .4 + (i % 4) * .65 + rng.uniform(-.2, .2), .16, muc=1)
k.ong("#a87a3e", [(0, .8, 3), (.1, 5, 3.2)], .05, 5)
for y, c in ((4.7, "#ff9a1f"), (4.2, "#8fce52"), (3.7, "#ffd23f")):
    k.cau(c, .18, y, 3.2, .17, muc=1)
hoan(k, dat=False)
k = Khoi("thuyen-rong")  # thuyền rồng đua
vo(k, "#c92a2a", [(-6, .3, .5, 1.0), (-4.6, .6, .05, .62), (0, .8, -.15, .5), (4.6, .6, .05, .62), (6, .28, .55, 1.05)], 2.8, 16)
hop_nhe(k, "#ffd23f", 0, .58, 0, 1.68, .06, 9, day=True)
for i in range(6):
    hop_nhe(k, "#a8713d", 0, .66, -3.6 + i * 1.3, 1.5, .07, .4, day=True)
k.ong("#c92a2a", [(0, .8, 5.6), (0, 1.5, 6.3), (0, 2.2, 6.4), (0, 2.5, 6.9)], [.3, .27, .25, .22], 8, c2="#e0ae2c")
k.cau("#e0ae2c", 0, 2.6, 7.1, .3, .26, .42, 2).cau("#e0ae2c", 0, 2.48, 7.5, .2, .14, .24, 1)
for s in (1, -1):
    k.cau("#ffffff", s * .2, 2.76, 7.25, .09, muc=1).cau(DEN, s * .24, 2.77, 7.3, .05, muc=1)
    k.ong("#fff2c8", [(s * .15, 2.8, 6.95), (s * .35, 3.15, 6.7), (s * .45, 3.4, 6.35)], [.07, .05, .02], 5)
for i in range(7):
    k.la("#2f8f7f", (0, 1.2 + i * .22, 6.0 + i * .07), (0, .5, -1), .45, .3, "#ffd23f", .1, len_=(1, 0, 0), dot=2)
k.ong("#c92a2a", [(0, .8, -5.7), (0, 1.6, -6.3), (0, 2.4, -6.2)], [.25, .17, .04], 7, c2="#ffd23f")
hoan(k, dat=False)

# ===== MÁY BAY, DIỀU LƯỢN, TRỰC THĂNG =====
k = Khoi("may-bay")
with k.o("mau"):
    vo(k, "#ffffff", [(-4.2, .1, 1.0, 1.25), (-2.5, .32, .75, 1.35), (-.5, .62, .5, 1.6), (1.4, .68, .45, 1.6), (2.6, .55, .55, 1.4), (3.0, .3, .75, 1.2)], 3, 18)
    vo(k, "#ffffff", [(-.45, 5.4, 1.78, 1.86), (.1, 5.6, 1.74, 1.94), (.85, 5.4, 1.78, 1.88)], 7, 20)
    vo(k, "#ffffff", [(-4.3, 1.6, 1.16, 1.22), (-3.9, 1.7, 1.14, 1.24), (-3.4, 1.5, 1.16, 1.22)], 7, 14)
    k.them([(s * .05, y, z) for s in (1, -1) for y, z in ((1.2, -3.3), (2.5, -4.1), (2.5, -4.6), (1.2, -4.4))], [[0, 1, 2, 3][::-1], [4, 5, 6, 7], [1, 0, 4, 5][::-1], [0, 3, 7, 4][::-1], [2, 1, 5, 6][::-1]], "#ffffff")
vo(k, KIN, [(-.4, .5, 1.3, 1.72), (.5, .56, 1.3, 1.82), (1.4, .42, 1.3, 1.62)], 3, 12)
for s in (1, -1):
    k.ong(CROM, [(s * .5, .6, .4), (s * 2.8, 1.76, .3)], .045, 5).ong(CROM, [(s * .4, .6, .6), (s * 1.0, .32, .6)], .05, 5)
    k.vanh(DEN, s * 1.05, .3, .6, .22, .09, rz=math.pi / 2, canh=12, ngang=5)
    hop_nhe(k, "#d92b3a", s * 4.9, 1.82, .2, .9, .22, 1.32, day=True)
    with k.o("den"):
        k.cau(("#39d353", "#ff3b30")[s < 0], s * 5.5, 1.82, .3, .09, muc=1)
k.ong(CROM, [(0, .55, 2.3), (0, .3, 2.3)], .04, 5).vanh(DEN, 0, .24, 2.3, .16, .08, rz=math.pi / 2, canh=12, ngang=5)
hoan(k)
k = Khoi("canh-quat")
hop_nhe(k, "#33302c", 0, 0, 0, .18, 2.1, .06, day=True)
k.cau("#d92b3a", 0, 0, .1, .17, .17, .22, 1)
k.xong(dam=0)
k = Khoi("dieu-luon")
with k.o("mau"):
    n = 6
    for s in (1, -1):
        V = [(s * u * 4.6, 2.6 - .25 * u + .2 * math.sin(u * 3), 1.4 - u * 2.0 if q == 0 else -1.0 - u * .75) for u in np.linspace(0, 1, n) for q in (0, 1)]
        F = [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(n - 1)]
        C = np.repeat(np.array([mau(c) for c in ("#ffffff", "#f1f1f1", "#ffffff", "#dcdcdc", "#ffffff", "#e6e6e6")]), 2, 0)
        k.them(V, F if s > 0 else [f[::-1] for f in F], C).them([(a, b - .02, c) for a, b, c in V], [f[::-1] for f in F] if s > 0 else F, C * .8)
for s in (1, -1):
    k.ong(CROM, [(0, 2.6, 1.4), (s * 4.6, 2.4, -.6)], .04, 4).ong(CROM, [(0, 2.6, 0), (s * .55, 1.05, .35)], .03, 4)
k.ong(CROM, [(0, 2.62, 1.4), (0, 2.6, -1.4)], .04, 4).ong(DEN, [(-.6, 1.05, .35), (.6, 1.05, .35)], .035, 5)
k.xong(dam=0)
k = Khoi("truc-thang")
with k.o("mau"):
    vo(k, "#ffffff", [(-1.6, .5, .9, 1.9), (-.8, .9, .55, 2.1), (.6, 1.0, .45, 2.1), (1.7, .7, .55, 1.6), (2.3, .3, .8, 1.2)], 3, 20)
    vo(k, "#ffffff", [(-6, .1, 1.62, 1.8), (-3.6, .18, 1.45, 1.82), (-1.3, .42, 1.2, 1.9)], 2.4, 12)
    k.them([(s * .05, y, z) for s in (1, -1) for y, z in ((1.7, -5.4), (2.9, -6.2), (2.9, -6.6), (1.6, -6.1))], [[0, 1, 2, 3][::-1], [4, 5, 6, 7], [1, 0, 4, 5][::-1], [2, 1, 5, 6][::-1]], "#ffffff")
vo(k, KIN, [(-.3, 1.01, 1.15, 1.95), (.7, 1.015, 1.1, 1.95), (1.65, .74, 1.0, 1.56), (2.12, .42, 1.02, 1.25)], 3, 16)
hop_nhe(k, "#5b6770", 0, 2.2, -.2, .7, .3, 1.4)
k.tru("#3d444c", 0, 2.5, -.1, .07, .1, .5, 8)
for s in (1, -1):
    k.ong("#3d444c", [(s * .95, .08, -1.6), (s * .95, .06, 1.5), (s * .95, .25, 1.9)], .06, 5)
    for z in (-.8, .8):
        k.ong("#3d444c", [(s * .5, .6, z), (s * .95, .08, z)], .045, 4)
with k.o("den"):
    k.cau("#ff3b30", 0, 2.95, -6.4, .08, muc=1)
hoan(k)
k = Khoi("canh-quat-to")
for i in range(4):
    with k.tai(0, 0, 0, ry=i * math.pi / 2):
        hop_nhe(k, "#33302c", 2.4, 0, 0, 4.6, .04, .24, day=True)
k.cau("#5b6770", 0, 0, 0, .2, .12, .2, 1)
k.xong(dam=0)
k = Khoi("moto-nuoc")
with k.o("mau"):
    vo(k, "#ffffff", [(-1.4, .5, -.15, .4), (0, .55, -.22, .5), (1.1, .35, -.05, .62), (1.55, .08, .3, .62)], 3, 14)
k.nan([((0, .62, -.6), (.2, .14, .6), 0, DEN)], .06, 3, .5)
with k.o("mau"):
    hop_nhe(k, "#ffffff", 0, .72, .45, .4, .4, .4, tren=(.6, .5))
k.ong(DEN, [(-.38, 1.0, .3), (.38, 1.0, .3)], .03, 5)
hoan(k, dat=False)
xuat("xe-co", 1.3)
