"""Khuôn dựng xe hơi dùng chung cho xe_co.py và vui_choi.py."""
from nhe import *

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


def hai_mat(k, V, c):
    """Tam giác nhìn thấy từ cả hai phía: cờ, vây."""
    return k.them(list(V) * 2, [[0, 1, 2], [5, 4, 3]], c)
