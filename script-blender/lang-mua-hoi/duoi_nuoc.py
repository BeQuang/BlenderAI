"""Thế giới dưới nước: san hô, rong, xác tàu, Long Cung, trai ngọc, rùa biển, cá voi, sứa.

Chạy: python3 duoi_nuoc.py  (hoặc blender -b -P duoi_nuoc.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import con_vat
from con_vat import *
from thu_vien import _cau
from giam_tai import giam
from mat_sau import cua_sau, ong_sau, so_sau

don_canh()
mac_dinh(nau="da", be="hat", xam="da", trang="hat", do="dat-nung", tim="dat-nung", vang="dat-nung", xanh_la="la-xanh")
VANG, NGOC, SON, DA = "#b98a3a", "#2f7f72", "#8e2f2c", "#8a979a"

# truc=None: vân chiếu theo từng mặt, cho khối không có trục sống
_uv_goc = con_vat.uv_truc
con_vat.uv_truc = lambda V, truc: (None, 0) if truc is None else _uv_goc(V, truc)



def em(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def vay_boi(tram, m=5):
    """Vây dày thon kín nước. tram: [(x, y, z mép trước, bề ngang về phía sau, dày)] từ gốc ra chóp."""
    T = noi_suy(tram, 3)
    q = np.linspace(0, 1, m + 1)
    d = np.sqrt(q) * (1 - q) * 2.6
    P = [(a, b) for a, b in zip(q, d * .5)] + [(a, -b) for a, b in zip(q[-2:0:-1], d[-2:0:-1] * .5)]
    n = len(P)
    V = [(x, y + b * day, z - a * c) for x, y, z, c, day in T for a, b in P]
    F = [[i * n + j, i * n + (j + 1) % n, i * n + n + (j + 1) % n, i * n + n + j] for i in range(len(T) - 1) for j in range(n)] + [list(range(n))[::-1], list(range(len(V) - n, len(V)))]
    V = np.array(V)
    if sum(np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]]) @ (V[f[0]] - V[(f[0] // n) * n:(f[0] // n) * n + n].mean(0)) for f in F[:-2]) < 0:
        F = [f[::-1] for f in F]
    return V, F


def nhanh(k, p, d, dai, r, tang, r_, c="#d2d2d2", c2="#ffffff", toe=.55):
    """San hô cành: chẻ nhánh dần, chóp nhạt màu và tròn."""
    d = d / np.linalg.norm(d)
    q = p + d * dai * .5 + r_.normal(0, dai * .06, 3)
    e = p + d * dai
    if tang:
        k.ong(c, [p, q, e], [r, r * .88, r * .78], 6)
        for s in (1, -1):
            g = np.cross(d, r_.normal(0, 1, 3))
            nhanh(k, e - d * r * .3, d + s * g / np.linalg.norm(g) * toe + (0, .22, 0), dai * r_.uniform(.62, .85), r * .76, tang - 1, r_, c, c2, toe)
    else:
        k.ong(c, [p, q, e, e + d * r * .55], [r, r * .9, r * .72, r * .2], 6, c2=c2)


k = Khoi("san-ho-1")  # san hô cành, cao 1,8 m
r_ = np.random.default_rng(2)
with k.o("mau"), k.chat("dat-nung", co=.3):
    for i in range(6):
        a = i * TAU / 6
        nhanh(k, np.array((math.cos(a) * .14, -.08, math.sin(a) * .14)), np.array((math.cos(a) * .4, 1, math.sin(a) * .42)), .55, .085, 3, r_)
    k.nan([((0, .02, 0), (.34, .14, .32), 0, "#b5b5b5")], .06, 3, .3)
gian(k, .97, 1.08)
k.mau_san = {"mau": "#c98a6a"}
nhe_xong(k, dam=.35, tia=16)

def cau_min(m):
    """Nửa cầu lưới đều, đủ mịn cho rãnh ngoằn ngoèo (_cau tự rút bớt mặt)."""
    n = m // 3
    P = np.array([(math.cos(a) * math.sin(b), math.cos(b), math.sin(a) * math.sin(b)) for b in np.linspace(.02, 2.0, n) for a in np.arange(m) * TAU / m])
    return P, [[i * m + j, i * m + (j + 1) % m, i * m + m + (j + 1) % m, i * m + m + j] for i in range(n - 1) for j in range(m)]


k = Khoi("san-ho-2")  # san hô não và san hô bàn
with k.o("mau"), k.chat("dat-nung", co=.4):
    for x, z, r, muc in ((0, 0, .7, 4), (.75, .3, .42, 3), (-.6, .5, .36, 3)):
        P, F = cau_min(66 if muc > 3 else 44)
        g = np.sin(P[:, 0] * 13 + 2.6 * np.sin(P[:, 2] * 7 + r * 9) + 1.8 * np.sin(P[:, 1] * 9)) * np.cos(P[:, 2] * 5 + 2.2 * np.sin(P[:, 0] * 6))
        g = em(-.25, .3, np.abs(g) * 1.6 - .45)  # rãnh ngoằn ngoèo giữa các gờ
        k.them(P * (.93 + .085 * g)[:, None] * (r, r * .8, r) + (x, r * .3, z), F, mau("#ffffff") * (.16 + .8 * g)[:, None])
    for y, R, tx, tz in ((.62, .62, -.3, -.8), (.95, .85, -.3, -.8), (.4, .42, -.72, -.55)):  # bàn san hô: cuống loe thành phễu, mặt gân toả, mép tua nhợt
        m = 44
        vg = [(-.05 if y < .5 else .0, .17, .35), (y * .6, .13, .45), (y - .16, R * .3, .5), (y - .08, R * .66, .55), (y - .035, R * .95, .7), (y - .012, R, 1.05), (y + .02, R * .97, 1.0), (y + .012, R * .74, .72), (y - .01, R * .4, .55), (y - .03, 0, .45)]
        V, C = [], []
        for yy, r, sg in vg:
            for j in range(m):
                a = j * TAU / m
                e = (r / R) ** 2 if r > .2 else 0
                w = 1 + (.07 * math.sin(a * 3 + y * 9) + .035 * math.sin(a * 7 + 1) + .05 * (j % 2)) * e
                V.append((tx + math.cos(a) * r * w, yy + (.045 * math.sin(a * 2 + y * 5) + .012 * (j % 2)) * e, tz + math.sin(a) * r * w))
                C.append(mau("#ffffff") * sg * (1 if j % 2 else .8))
        F = [[i * m + j, i * m + m + j, i * m + m + (j + 1) % m, i * m + (j + 1) % m] for i in range(len(vg) - 1) for j in range(m)]
        k.them(V, F, np.array(C))
k.mau_san = {"mau": "#a88f5c"}
nhe_xong(k, dam=.6, ao=.3, tia=16, goc_nhon=85)

k = Khoi("san-ho-3")  # san hô ống và quạt biển
r_ = np.random.default_rng(6)
with k.o("mau"), k.chat("dat-nung", co=.35):
    for i in range(8):
        a, r, h = i * 2.4, .1 + .1 * (i % 3), .68 + .22 * (i % 4)
        x, z = math.cos(a) * r * 2.4, math.sin(a) * r * 2.4
        k.tien("#dcdcdc", [(-.05, .1), (h * .3, .115, .115, x * .1, 0), (h * .7, .13, .13, x * .3, z * .2), (h * .95, .165, .165, x * .5, z * .3), (h, .16, .16, x * .5, z * .3), (h - .02, .125, .125, x * .5, z * .3), (h * .6, .08, .08, x * .3, z * .2), (h * .55, 0, 0, x * .3, z * .2)], 10, dau=False, tam=(x, z), nep=.05, so_nep=5)

    def quat(p, goc, dai, r, tang):  # quạt biển: nhánh toả trong một mặt phẳng
        e = p + dai * np.array((math.sin(goc), math.cos(goc), .05 * math.sin(goc * 5)))
        k.ong("#bdbdbd", [p, e], [r, r * .75], 4, c2="#ffffff" if tang == 0 else None)
        if tang:
            for g in ((-.42, .3) if tang > 1 else (-.35, .0, .35)):
                quat(e, goc + g + r_.normal(0, .06), dai * .8, r * .72, tang - 1)
    for g in (-.75, -.25, .25, .75):
        quat(np.array((.75, 0, 0.0)), g, .4, .035, 4)
gian(k, .85, .92)
k.mau_san = {"mau": "#8f5f86"}
nhe_xong(k, dam=.35, tia=16, xa=1700)

k = Khoi("rong-bien")  # cụm rong cao 3,4 m
r_ = np.random.default_rng(9)
for i in range(8):
    a, h = i * 2.4, 2 + .5 * (i % 4)
    x, z = math.cos(a) * .4, math.sin(a) * .4
    P = [(x + .16 * math.sin(j * 1.1 + i), j * h / 6, z + .16 * math.cos(j * .9 + i)) for j in range(7)]
    with k.chat("cao-su"):
        k.ong("#5a5a2c", P, np.linspace(.024, .009, 7), 5, c2="#7d8040")
    with k.chat("la-xanh"):
        for j in range(1, 7):
            for s in (1, -1):
                k.la(("#4f6a2e", "#5f6f2c", "#466332")[(i + j) % 3], P[j], (s * math.cos(a + j), .75, s * math.sin(a + j)), .62 * r_.uniform(.8, 1.1), .11, "#93a04a", r_.uniform(-.1, .4), dot=2)
nhe_xong(k, dam=.4, tia=16)


def nut_(V, tam_, r_, n=17, sac=.9):  # gọt thành mặt phẳng nghiêng cho ra đá vỡ
    for _ in range(n):
        h = r_.normal(0, 1, 3)
        h /= np.linalg.norm(h)
        d = (V - tam_) @ h
        V = V - np.outer(np.maximum(d - np.quantile(d, .94), 0) * sac, h)
    return V


def ha_bien(k, p, n, r):
    """Con hà: nón cụt có miệng lõm."""
    n = np.array(n, float) / np.linalg.norm(n)
    p = np.array(p, float)
    k.ong("#b9b09a", [p - n * r * .3, p + n * r * .7, p + n * r * .72, p + n * r * .4], [r, r * .5, r * .34, r * .2], 6, c2="#4a443a")


k = Khoi("da-bien")  # tảng đá ngầm bám hà
r_ = np.random.default_rng(12)
with k.chat("da", co=1.2):
    V, F = hoa(k, [bau((x, r * .25, z), (r * 1.08, r * .85, r * 1.08)) for x, z, r in ((0, 0, 1.4), (1.3, .5, .9), (-1, .8, .8), (.2, -1.2, .7))], .09, 1500, None, muot=1, sau=lambda V: nut_(V, (0, .3, 0), r_, 22),
               to=lambda V: tron(tron("#4d5a5a", "#83897c", em(-.4, 1.3, V[:, 1])), "#66733f", em(.75, 1.15, V[:, 1] + .2 * np.sin(V[:, 0] * 4) * np.cos(V[:, 2] * 5)) * .7) * loang(V, .7, .22, .06)[:, None])
N = phap_tuyen(V, F)
with k.chat("dat-nung", co=.3):
    for i in r_.choice(np.where((V[:, 1] > .15) & (N[:, 1] < .85))[0], 26, replace=False):
        ha_bien(k, V[i], N[i], r_.uniform(.035, .07))
    for q, c in (((.9, .8, 1.0), "#b06a4c"), ((-.9, .7, .9), "#a9893f"), ((.2, .5, -1.6), "#8f5a78")):
        i = int(np.argmin(((V - q) ** 2).sum(1)))
        for j in range(4):
            nhanh(k, V[i] - N[i] * .03, N[i] + (0, .5, 0) + r_.normal(0, .35, 3), .13, .028, 1, r_, c, "#dcc7a8")
gian(k, 1.14)
nhe_xong(k, dam=.5, tia=16)

k = Khoi("sao-bien")
with k.o("mau"), k.chat("dat-nung", co=.2):
    ds = [bau((0, .055, 0), (.15, .06, .15))]
    for i in range(5):
        with_a = i * TAU / 5
        R = xoay(0, with_a, 0)
        V, F = loft([(.055, .02, .1, .06, .05), (.052, .14, .088, .052, .045), (.045, .28, .062, .04, .036), (.034, .38, .038, .027, .026), (.03, .44, .012, .012, .015)], 12)
        ds.append(((R @ V.T).T, F))
    V, F = hoa(k, ds, .012, 1300, [(0, -1), (0, 1)], muot=3, to=lambda V: mau("#ffffff") * (.62 + .38 * em(.03, .1, V[:, 1]))[:, None] * loang(V, .08, .1, .06)[:, None])
    with k.chi("gan"):
        for i in range(5):  # hàng gai nhỏ dọc sống tay
            a = i * TAU / 5
            for j in range(1, 8):
                for s in (0, 1, -1):
                    t, w = j * .055, s * (.055 - j * .005)
                    p = V[np.argmin((V[:, 0] - math.sin(a) * t - math.cos(a) * w) ** 2 + (V[:, 2] - math.cos(a) * t + math.sin(a) * w) ** 2 - V[:, 1] * .003)]
                    k.ong("#e8e0d0", [p - (0, .004, 0), p + (0, .012, 0)], [.0085, .003], 4)
gian(k, .95, 1, (0, .18))
k.mau_san = {"mau": "#b8593a"}
nhe_xong(k, dam=.2, tia=16)

k = Khoi("tau-dam")  # xác tàu gỗ dài 22 m, nghiêng và gãy đôi, mũi quay về +z
GO, GO2 = "#54463a", "#6f5f4b"
r_ = np.random.default_rng(31)
GOS = ("#6f5f4b", "#5f5142", "#7a6b55", "#57503f", "#66684f")


def tam_van(k, A, B, day, c):
    """Tấm ván dày nối cạnh A (2 điểm) tới cạnh B, dày vào phía trong theo véc tơ day."""
    P = np.array([A[0], A[1], B[1], B[0]], float)
    V = np.r_[P, P + np.array(day, float)]
    F = [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]]
    if np.cross(P[1] - P[0], P[2] - P[0]) @ np.array(day, float) > 0:
        F = [f[::-1] for f in F]
    d = np.linalg.norm(P[3] - P[0])
    uv = np.tile([(0, 0), (.28, 0), (.28, d), (0, d)], (2, 1)) + r_.uniform(0, 1, 2)
    k.them(V, F, mau(c) * r_.uniform(.82, 1.12), uv=uv)


for nua, (dz, ry, rz) in enumerate(((-5.6, 0, .24), (5.4, .22, -.1))):
    def vo_tau(z, q):  # q: 0 sống đáy .. 1 mạn trên
        t = (z + 5) / 10
        w = 2.9 * (.8 + .2 * min(t * 3, 1)) if nua == 0 else 2.9 * (1 - t ** 2.4) + .16
        a = q * math.pi / 2
        x = w * math.sin(a) ** .62 * (1 + .05 * max(0, q - .8) * 5)
        y = -1.3 + 3.5 * (1 - math.cos(a)) ** .85 + (.9 * t ** 3 * q if nua else .7 * (1 - t) ** 3 * q)
        return np.array((x, y, z + (.45 * t ** 4 * q if nua else 0)))
    with k.tai(0, 1.5, dz, ry=ry, rz=rz):
        zs, hq = np.linspace(-5, 5, 9), np.linspace(.04, 1, 11)
        with k.chat("go-tron", co=1.2):
            for i, z in enumerate(zs):  # sườn tàu
                for s in (1, -1):
                    k.ong(GO, [vo_tau(z, q) * (s * .955, 1, 1) + (0, .06, 0) for q in np.linspace(0, 1.05 if r_.random() < .7 else .8, 7)], .11, 5)
            k.ong(GO, [(0, -1.35, -5), (0, -1.35, 0), (0, -1.33, 4.4 if nua else 5), *([(0, -.6, 5.05), (0, 1.2, 5.3), (0, 2.9, 5.55)] if nua else [])], .17, 6)
        gay = lambda z: (z > 2.5) if nua == 0 else (z < -2.5)
        with k.chat("go-tron", co=1.0):
            for r in range(10):  # ván vỏ so le, thủng nhiều ở chỗ gãy
                for s in (1, -1):
                    for i in range(8):
                        if r_.random() < (.58 if gay(zs[i]) else .92):
                            z0, z1 = zs[i] + .01, zs[i + 1] - .01 - (r_.uniform(0, .7) if r_.random() < .2 else 0)
                            f = np.array((s, 1, 1))
                            tam_van(k, [vo_tau(z0, hq[r]) * f, vo_tau(z0, hq[r + 1] - .008) * f], [vo_tau(z1, hq[r]) * f, vo_tau(z1, hq[r + 1] - .008) * f], (-s * .07, .02, 0), GOS[r_.integers(5)])
            for j, x in enumerate(np.linspace(-.92, .92, 11)):  # ván sàn
                for a, b in ((0, 3), (3, 6), (6, 8)):
                    if r_.random() < (.45 if gay((zs[a] + zs[b]) / 2) else .88):
                        P = [np.array((x * vo_tau(z, .82)[0], 1.42, z)) for z in (zs[a] + .02, zs[b] - .02)]
                        d = [np.array((.08 * vo_tau(z, .82)[0], 0, 0)) for z in (zs[a], zs[b])]
                        tam_van(k, [P[0] - d[0], P[0] + d[0]], [P[1] - d[1], P[1] + d[1]], (0, -.07, 0), GOS[r_.integers(5)])
        with k.chat("go-tron", co=1.2):
            for s in (1, -1):  # be gỗ mạn trên
                k.ong(GO, [vo_tau(z, 1.02) * (s, 1, 1) for z in (zs[:7] if nua == 0 else zs[2:])], .12, 6, det=.7)
            k.ong(GO, [(0, 1.3, 1 if nua == 0 else -2), (.4 if nua else 0, 7.5 if nua == 0 else 4.4, 1.4 if nua == 0 else -2.6)], [.21, .13], 10)
            if nua:
                k.ong(GO, [(0, 2.2, 4.4), (.05, 2.9, 5.7)], [.16, .07], 8)
        if nua == 0:
            with k.chat("go-tron", co=1):
                k.ong(GO, [(-3, 5.8, 1.3), (3, 6.1, 1.3)], [.07, .09], 7)
            with k.chat("vai", co=.5):
                for s in (1, -1):  # dây chằng cột
                    k.ong("#6d6650", [(s * 2.8, 2.1, .6), (s * 1.3, 4.4, 1.0), (0, 7.2, 1.38)], .025, 4)
                k.ong("#6d6650", [(2.9, 6.05, 1.3), (2.95, 4.2, 1.2), (3.05, 3.0, 1.4)], .02, 4)
            with k.chat("vai", co=1.4):  # buồm rách tả tơi
                nu, nv = 15, 7
                U = np.linspace(0, 1, nu)
                L = 2.9 * (.55 + .45 * np.abs(np.sin(U * 7.3 + .6))) * (.7 + .3 * r_.random(nu))
                V = np.array([(-2.8 + 5.5 * u, 5.8 + .27 * u - l * v, 1.38 + .45 * math.sin(v * 2.2) * math.sin(u * 3.1 + .3) + .06 * math.sin(u * 30)) for u, l in zip(U, L) for v in np.linspace(0, 1, nv)])
                F = [[i * nv + j, i * nv + j + 1, i * nv + nv + j + 1, i * nv + nv + j] for i in range(nu - 1) for j in range(nv - 1) if (i, j) not in ((4, 3), (5, 3), (9, 2), (10, 4))]
                C = mau("#8f8768") * loang(V, 1, .22, .06)[:, None]
                k.them(V, F, C); k.them(V, [f[::-1] for f in F], C * .8)
            with k.chat("go", co=1.3, huong="x"):  # buồng lái
                k.hop("#65584a", 0, 2.55, -3.6, 4.6, 2.1, 2.4, vat=.03)
            with k.chat("go-tron", co=1):
                k.hop(GO, 0, 3.66, -3.6, 5.0, .13, 2.8, vat=.03)
                for x in (-2.3, 2.3):
                    for z in (-4.78, -2.42):
                        k.hop(GO, x, 2.55, z, .2, 2.2, .2, vat=.02)
                for x in (-1.3, 0, 1.3):
                    for a, b, w, h in ((0, .4, .92, .1), (0, -.4, .92, .1), (.41, 0, .1, .8), (-.41, 0, .1, .8), (0, 0, .05, .75), (0, 0, .75, .05)):
                        k.hop(GO, x + a, 2.9 + b, -4.86, w, h, .1, vat=.01)
            with k.o("den"):
                for x in (-1.3, 0, 1.3):
                    tam(k, "#ffcf6a", x, 2.9, -4.83, .72, .72, math.pi)
        with k.chat("dat-nung", co=.3), k.chi("gan"):  # hà bám dọc mạn
            for i in range(26):
                z, q, s = r_.uniform(-4.6, 4), r_.uniform(.35, .95), r_.choice([-1, 1])
                ha_bien(k, vo_tau(z, q) * (s, 1, 1), (s, .1, 0), r_.uniform(.06, .12))
        with k.chat("la-xanh"):  # rong rủ từ mạn
            for i in range(46):
                z, s = r_.uniform(-4.8, 4.8), r_.choice([-1, 1])
                k.la(("#4f6a3a", "#5f7040", "#3f5a3a")[i % 3], vo_tau(z, r_.uniform(.6, 1.02)) * (s, 1, 1), (s * .5, -.7, r_.normal(0, .5)), r_.uniform(.5, 1.0), .14, "#7f8a4a", .3, dot=2)
nhe_xong(k, dam=.5, tia=16)


def rong_cuon(k, Q, r, c, c2, gai, tg=500, canh_=10, gon=False):
    """Rồng Việt cuộn theo đường Q (đuôi tới cổ): thân có vảy, vây lưng, bốn chân nhỏ, đầu có bờm, sừng, râu. gai: hàm (điểm) -> hướng lưng."""
    P = noi_suy(Q, 2 if gon else 3)
    n = len(P)
    t = np.linspace(0, 1, n)
    R = r * np.minimum(1, .18 + 1.5 * t) * (1 - .22 * em(.85, 1, t))
    with k.chat("vay", co=.5):
        k.ong(c, P, R, canh_)
    with k.chat("dat-nung", co=.3):
        for i in range(2, n - 1, 2):
            h, g = P[i + 1] - P[i - 1], np.array(gai(P[i]), float)
            h /= np.linalg.norm(h)
            k.ong(c2, [P[i] + g * R[i] * .7, P[i] + g * R[i] * 1.75 - h * R[i] * .7], [R[i] * .5, R[i] * .05], 4, det=.4)
        h = P[-1] - P[-2]
        h[1] *= .3
        h /= np.linalg.norm(h)
        ng = np.cross(h, (0, 1, 0))
        ng /= np.linalg.norm(ng)
        M = np.stack([-ng, np.array((0, 1, 0)), h], 1)  # hệ trục đầu: x ngang, y lên, z ra mõm
        M[:, 1] = np.cross(M[:, 2], M[:, 0])
        q = lambda x, y, z: P[-1] + M @ (np.array((x, y, z)) * r)
        ds = [loft([(0, -.6, .75, .75, .75), (.25, .3, 1.0, .9, .8), (.3, 1.1, .85, .75, .5), (.25, 1.9, .55, .4, .25), (.35, 2.5, .6, .45, .22), (.3, 2.8, .3, .25, .1)], 12), loft([(-.35, .2, .6, .3, .3), (-.55, 1.2, .45, .16, .22), (-.6, 2.1, .35, .13, .16), (-.55, 2.4, .15, .08, .08)], 10), *doi(bau((.62, .85, 1.0), (.3, .22, .4), muc=2))]
        V, F = hoa(k_ := Khoi_tam(), ds, .13, tg, None, muot=1)
        k.them(P[-1] + (V * r) @ M.T, F, tron(c, c2, em(.2, 1.2, V[:, 1])))
        for s in (1, -1):
            k.ong(c2, [q(s * .4, .9, .5), q(s * .7, 1.6, -.3), q(s * .75, 1.9, -1.3), q(s * .9, 2.5, -1.7)], [r * .2, r * .16, r * .1, r * .02], 5)
            k.ong(c2, [q(s * .5, .35, 2.5), q(s * 1.3, .5, 2.9), q(s * 1.7, -.2, 2.4), q(s * 2.1, -.1, 1.8)], [r * .1, r * .08, r * .06, r * .02], 4)
            for j in range(1 if gon else 5):  # bờm
                k.ong(c2, [q(s * .75, .6 - j * .28, 0), q(s * 1.35, .7 - j * .4, -.8), q(s * 1.45, .9 - j * .45, -1.7)], [r * .22, r * .16, r * .02], 4, det=.5)
        for f in () if gon else (.42, .74):  # chân quắp vào cột
            i = int(f * n)
            g = np.array(gai(P[i]), float)
            h = P[i + 1] - P[i - 1]
            h /= np.linalg.norm(h)
            for s in (1, -1):
                b = np.cross(g, h) * s
                g0 = P[i] + b * R[i] * .7
                k.ong(c, [g0, g0 + b * r * .8 + g * r * .3, g0 + b * r * 1.3 + h * r * .7 - g * r * .2], [r * .4, r * .28, r * .2], 5)
                for j in (-1, 0, 1):
                    k.ong(c2, [g0 + b * r * 1.3 + h * r * .7 - g * r * .2, g0 + b * r * (1.6 + .1 * j) + h * r * (.9 + j * .45) - g * r * .5], [r * .11, r * .02], 4)
    with k.chat("men"):
        for s in (1, -1):
            k.cau("#1b1512", *q(s * .72, .72, 1.2), r * .16, muc=1)


class Khoi_tam:  # để mượn hoa() lấy lưới mà chưa ghi vào mô hình
    def them(self, *a, **b):
        pass


k = Khoi("long-cung")  # Long Cung 24 x 14 m trên bệ đá, mặt tiền +z
giam(k, sai=.009, be=.12, chia=2.5)
with k.chat("da", co=1.5):
    for i in range(3):
        w, d = 27 - i * 1.6, 17 - i * 1.6
        hop_nhe(k, "#7f9590", 0, .25 + i * .5, 0, w, .5, d)
        hop_nhe(k, "#93a6a0", 0, .53 + i * .5, 0, w + .16, .12, d + .16)
    for i in range(8):  # bậc thềm
        k.hop("#9aaaa3", 0, .1 + i * .19, 9.55 - i * .27, 5.4, .2 + .0, .5, vat=.02)
        hop_nhe(k, "#7f9590", 0, .05 + i * .095, 9.3 - i * .27, 5.2, .1 + i * .19, .5)
    for s in (1, -1):
        k.hop("#8a9d97", s * 2.95, .72, 8.75, .45, 1.44, 2.2, vat=.05)
        for x in np.linspace(3.4, 10.9, 6):  # lan can đá
            hop_nhe(k, "#a3b1aa", s * x, 2.02, 6.5, .2, 1.0, .2); k.tien("#a3b1aa", [(2.5, .1), (2.62, .13), (2.78, .02)], 8, tam=(s * x, 6.5))
        hop_nhe(k, "#a3b1aa", s * 7.15, 2.36, 6.5, 7.5, .12, .14); hop_nhe(k, "#94a59e", s * 7.15, 1.92, 6.5, 7.5, .5, .07)
for x in np.linspace(-10, 10, 6):
    for z in (-5, 5):
        with k.chat("go-tron", co=1.5):
            k.tien(SON, [(1.7, .43), (7.35, .38)], 12, tam=(float(x), z))
        with k.chat("da"):
            k.tien("#8a9d97", [(1.5, .68), (1.68, .68), (1.76, .58), (1.96, .42)], 10, tam=(float(x), z))
        if z > 0:  # rồng quấn cột
            g = float(x)
            Q = [(g + math.cos(t * 1.1 + .4) * (.5 + .1 * (t > 9)), 2.3 + t * .4, z + math.sin(t * 1.1 + .4) * (.5 + .1 * (t > 9))) for t in range(12)]
            with k.chi("gan"):
                rong_cuon(k, Q, .16, VANG, "#d8bd73", lambda p, g=g, z=z: ((p[0] - g) * 1.8, 0, (p[2] - z) * 1.8), 120, 5, True)
            with k.chi("xa"):
                k.ong(VANG, Q, np.linspace(.08, .2, 12), 4)
with k.o("tuong"), k.chat("voi", co=1.2):
    hop_nhe(k, "#e4f2ea", 0, 4.4, -.5, 18, 5.6, 7.6)
with k.o("den"):
    for x in (-6.4, -3.6, 3.6, 6.4):
        tam(k, "#8ff0e0", x, 4.2, 3.33, 1.7, 3.6)
    a = np.linspace(0, TAU, 28, endpoint=False)
    k.them([(math.cos(q) * 1.6, 3.6 + math.sin(q) * 1.9, 3.36) for q in a], [list(range(28))], "#ffe9a0")
with k.chat("go-tron", co=1):
    for x in (-6.4, -3.6, 3.6, 6.4):  # song cửa kiểu chữ thọ
        for s in (1, -1):
            hop_nhe(k, SON, x + s * .92, 4.2, 3.4, .16, 3.95, .16); hop_nhe(k, SON, x, 4.2 + s * 1.87, 3.4, 1.9, .16, .16)
            hop_nhe(k, "#a5534a", x + s * .28, 4.2, 3.38, .05, 3.6, .06); hop_nhe(k, "#a5534a", x, 4.2 + s * .6, 3.38, 1.7, .05, .06); hop_nhe(k, "#a5534a", x, 4.2 + s * 1.2, 3.38, 1.7, .05, .06)
    k.ong(SON, [(math.cos(q) * 1.68, 3.6 + math.sin(q) * 1.98, 3.42) for q in np.linspace(0, TAU, 29)], .14, 7)
    for x in (-.8, -.27, .27, .8):
        l = 1.9 * math.sqrt(1 - (x / 1.6) ** 2)
        hop_nhe(k, "#a5534a", x, 3.6, 3.39, .06, 2 * l, .06)
    for y in (2.8, 3.6, 4.4):
        l = 1.6 * math.sqrt(1 - ((y - 3.6) / 1.9) ** 2)
        hop_nhe(k, "#a5534a", 0, y, 3.39, 2 * l, .06, .06)
    for z in (-5, 5):  # xà và đấu củng
        hop_nhe(k, SON, 0, 7.1, z, 21.4, .42, .3)
        hop_nhe(k, "#2f6a62", 0, 6.7, z, 21.0, .2, .22)
        for x in np.linspace(-10, 10, 11):
            hop_nhe(k, "#a4823f", float(x), 7.42, z, .5, .2, .7, day=True); hop_nhe(k, SON, float(x), 7.6, z, .3, .18, 1.1, day=True)
    for s in (1, -1):
        hop_nhe(k, SON, s * 10, 7.1, 0, .3, .42, 10.4)
hop_nhe(k, "#4a3a30", 0, 7.6, 0, 20.4, .1, 10.4, day=True)
with k.chat("men"):
    k.hop("#234f49", 0, 6.05, 3.5, 3.4, .75, .14, vat=.02); k.hop("#b98a3a", 0, 6.05, 3.45, 3.62, .95, .1, vat=.02)  # hoành phi để trống
mai_ngoi(k, 23.4, 13.4, 2.6, 11, 7.6, up=.9, cot=1.1, hang=5, c1=NGOC, o="goc", bo="#c9b98a")
with k.o("tuong"), k.chat("voi"):
    hop_nhe(k, "#e4f2ea", 0, 10.4, 0, 10.6, 1.9, 5.0)
with k.chat("go-tron"):
    for x in np.linspace(-5.2, 5.2, 9):
        for s in (1, -1):
            hop_nhe(k, SON, float(x), 10.6, s * 2.52, .16, 1.6, .1)
mai_ngoi(k, 12.8, 7.8, 2.4, 5.6, 11.3, up=.8, cot=1.1, hang=4, c1=NGOC, o="goc", bo="#c9b98a")
for s in (1, -1):  # hai rồng chầu ngọc trên nóc
    Q = [(s * (4.9 - t * .45), 13.95 + .32 * math.sin(t * 1.3) + .02 * t, 0) for t in range(9)]
    rong_cuon(k, Q, .24, "#3f8a76", "#c9a24e", lambda p: (0, 1, 0), 300, 6)
with k.o("sang"), k.chat("ngoc"):
    k.cau("#fff6c0", 0, 14.9, 0, .5, muc=2)
with k.chat("dat-nung"):
    for i in range(5):  # lửa ôm ngọc
        a = (i - 2) * .5
        k.ong("#c9a24e", [(math.sin(a) * .5, 14.9 + math.cos(a) * .5, 0), (math.sin(a) * .75 + .08, 14.9 + math.cos(a) * .72, 0), (math.sin(a) * .8, 14.9 + math.cos(a) * .95, 0)], [.13, .09, .01], 5)
    k.tien("#c9b98a", [(13.9, .4), (14.3, .3), (14.45, .42), (14.5, .3)], 10)
# lưng nhà
for x in (-8, -4, 4, 8):
    so_sau(k, x, 3.9, -4.3, 1.9, 1.9, "song", c=SON, nguong="#8a9d97")
cua_sau(k, 0, 1.75, -4.3, 2.2, 3.1, c=SON, canh="#6d2018", so_canh=2, bac=None)
nhe_xong(k, dam=.45, tia=16)

k = Khoi("cot-rong")  # trụ đá có rồng cuốn, ngọc sáng trên đỉnh, cao 6 m
with k.chat("da", co=.9):
    k.tien("#7f8c8a", [(0, 1.08), (.2, 1.06), (.24, .96), (.36, .94), (.42, .8), (.5, .84), (.56, .6), (.6, .48)], 8)
    k.tien("#939f9a", [(.55, .47), (1.5, .44), (3.2, .42), (4.6, .4)], 16)
    k.tien("#7f8c8a", [(4.55, .42), (4.65, .6), (4.75, .62), (4.85, .5), (4.95, .3), (5.02, .28)], 16)
Q = [(math.cos(t * .9) * (.56 + .1 * (t > 13)), .75 + t * .255, math.sin(t * .9) * (.56 + .1 * (t > 13))) for t in range(16)]
rong_cuon(k, Q, .17, "#4b7f72", "#a9a878", lambda p: (p[0] * 1.6, 0, p[2] * 1.6), 900, 10)
with k.chat("dat-nung", co=.3):
    for i in range(12):
        a = i * 2.4
        ha_bien(k, (math.cos(a) * .98, .1 + .03 * (i % 4), math.sin(a) * .98), (math.cos(a), .3, math.sin(a)), .05)
with k.o("sang"), k.chat("ngoc"):
    k.cau("#bff8ff", 0, 5.4, 0, .5, muc=3)
nhe_xong(k, dam=.4, tia=16)

k = Khoi("trai-ngoc")  # trai khổng lồ rộng 1,4 m hé miệng
m, nb = 49, 9
A = np.linspace(-1.4, 1.4, m)
for s, rx in ((1, -.12), (-1, -1.05)):
    with k.tai(0, .22, -.5, rx=rx):
        V, D = [], []
        for t in np.linspace(.04, 1, nb):
            for q in A:
                nep = math.cos(q * 11.2)  # năm nếp quạt lượn sóng
                r = t * (1 + .055 * nep * t)
                V.append((math.sin(q) * .8 * r, s * (-.34 * math.sin(math.pi * min(1, t * .62 + .12)) * (1 - .25 * abs(q) / 1.4) + .26 - .07 * nep * t ** 1.3), math.cos(q) * 1.12 * r))
                D.append(t)
        V, D = np.array(V) - (0, s * .16, 0), np.array(D)
        F = [[i * m + j, i * m + j + 1, i * m + m + j + 1, i * m + m + j] for i in range(nb - 1) for j in range(m - 1)]
        V2 = V - (0, s * .06, 0) - np.c_[0 * D, 0 * D, .02 * D]
        vong_ = np.sin(D * 40) * .08
        with k.chat("men"):
            k.them(V, [f[::-1] for f in F] if s > 0 else F, (tron("#cbb09c", "#e6dccb", np.clip(D * 1.5, 0, 1)) * (1 - .22 * np.exp(-((D - .5) / .13) ** 2 - (V[:, 0] / .2) ** 2))[:, None]) * loang(V, .3, .08)[:, None])
        with k.chat("da", co=.5):
            k.them(V2, F if s > 0 else [f[::-1] for f in F], tron("#8b7f6a", "#a89b80", D) * ((1 + vong_) * loang(V, .25, .22, .05))[:, None])
            e = [(nb - 1) * m + j for j in range(m)]
            W = np.r_[V[e], V2[e]]
            F = [[j, j + 1, m + j + 1, m + j] for j in range(m - 1)]
            k.them(W, F if s < 0 else [f[::-1] for f in F], "#cfc3ab")
with k.chat("da-nguoi"):  # áo trai: một tấm thịt liền phủ lòng vỏ, viền gợn sóng, đốm lam trên nền nâu tím
    B, T = np.linspace(-1.36, 1.36, 61), np.linspace(0, 1, 8)
    V, C = [], []
    for t in T:
        r = .42 + .5 * t
        for q in B:
            nep = math.cos(q * 11.2)
            song_ = .055 * t * nep + .022 * t * t * math.sin(q * 31) + .05 * math.sin(math.pi * t)
            V.append((math.sin(q) * .8 * r * (1 + .05 * nep * t), .15 + .07 * t + song_, -.5 + math.cos(q) * 1.12 * r * (1 + .05 * nep * t)))
            dom = max(0, math.sin(q * 23 + t * 9) * math.sin(t * 17 + q * 5)) * (t > .2)
            C.append(tron(tron("#8a6670", "#4f5560", t), "#4f8f96", min(1, dom * 1.1)) * (1.25 if t > .95 else 1))
    m2 = len(B)
    F = [[a * m2 + b, a * m2 + m2 + b, a * m2 + m2 + b + 1, a * m2 + b + 1] for a in range(7) for b in range(m2 - 1)]
    V = np.array(V)
    k.them(V, F, np.array(C)).them(V - (0, .012, 0), [f[::-1] for f in F], np.array(C) * .6)
    k.nan([((0, .1, .0), (.4, .13, .36), 0, "#a07f82"), ((0, .13, -.22), (.27, .13, .24), 0, "#b0949a"), ((.2, .15, .1), (.14, .1, .2), .3, "#94757c"), ((-.2, .15, .1), (.14, .1, .2), -.3, "#94757c")], .045, 3, .3)
for V in k.V:  # vỏ dày hơn trước: co nhẹ về đúng cỡ bao cũ
    V[:, 1:] *= (.96, .91)
nhe_xong(k, dam=.6, ao=.35, tia=16, goc_nhon=80)

k = Khoi("rua-bien")  # rùa biển dài 1,8 m, đầu về +z
r_ = np.random.default_rng(17)
TAM = np.array([(0, z) for z in (.52, .28, .0, -.28, -.52)] + [(s * x, z) for s in (1, -1) for x, z in ((.3, .4), (.36, .13), (.34, -.16), (.24, -.42))] + [(s * .62 * math.sin(a), .8 * math.cos(a)) for s in (1, -1) for a in np.linspace(.15, 2.95, 11)])
m, nb = 60, 13
V = []
for t in np.linspace(0, 1, nb):
    for a in np.arange(m) * TAU / m:
        x, z = math.sin(a) * .6 * (1 + .05 * math.cos(a)), math.cos(a) * (.76 if math.cos(a) > 0 else .84)
        V.append((x * t, .05 + .35 * (1 - t ** 2.3) ** .8 + .012 * math.sin(a * 24) * (t > .95), z * t))
V = np.array(V)
kc = np.sort(np.linalg.norm(V[:, None, [0, 2]] - TAM[None] * (.97, .98), axis=2), axis=1)
khe = em(.01, .085, kc[:, 1] - kc[:, 0])  # khe giữa các tấm mai
V[:, 1] -= .012 * (1 - khe)
soc = .5 + .5 * np.sin(np.arctan2(V[:, 0], V[:, 2]) * 26 + kc[:, 0] * 40)
C = (tron("#4a3420", "#8a6a3a", soc * em(.02, .16, kc[:, 0])) * (khe * .75 + .25)[:, None] + mau("#b5a57a") * ((1 - khe) * .35)[:, None]) * loang(V, .2, .12)[:, None]
with k.chat("dat-nung", co=.35):
    F = [[i * m + j, i * m + m + j, i * m + m + (j + 1) % m, i * m + (j + 1) % m] for i in range(nb - 1) for j in range(m)]
    k.them(V, F, C)
    d = (nb - 1) * m  # yếm dưới
    W = np.concatenate([V[d:] * (t, 0, t) + (0, y, 0) for t, y in ((1, .05), (.97, .0), (.8, -.1), (.4, -.16), (.0, -.17))])
    k.them(W, [[i * m + j, i * m + m + j, i * m + m + (j + 1) % m, i * m + (j + 1) % m] for i in range(4) for j in range(m)], "#cfc08f")
dau = loft([(.04, .5, .13, .13, .12), (.08, .72, .1, .1, .1), (.12, .86, .12, .12, .11), (.13, 1.0, .125, .125, .11), (.115, 1.12, .085, .09, .08), (.09, 1.2, .035, .045, .05)], 16)
truoc = vay_boi([(.36, .02, .66, .24, .1), (.6, .0, .72, .3, .085), (.88, -.02, .62, .27, .06), (1.16, -.05, .36, .2, .04), (1.4, -.08, .04, .1, .025), (1.46, -.09, -.08, .04, .02)])
sau_ = vay_boi([(.26, .0, -.46, .2, .09), (.42, -.02, -.55, .24, .07), (.6, -.05, -.74, .2, .045), (.7, -.07, -.92, .08, .025)])
duoi = loft([(.0, -1.0, .01, .01, .01), (.01, -.9, .035, .03, .03), (.02, -.7, .06, .05, .05)], 8)


def to_rua(V):
    x, z = np.abs(V[:, 0]), V[:, 2]
    g = r_.random((160, 3)) * (1.5, .4, 2.3) + (0, -.15, -1.05)
    kc = np.sort(np.linalg.norm(np.c_[x, V[:, 1:]][:, None] - g[None], axis=2), axis=1)
    v = em(.0, .035, kc[:, 1] - kc[:, 0])[:, None]
    C = mau("#c3b487") * (1 - v) + mau("#5b5138") * v
    b = em(.02, -.07, V[:, 1] + .03 * (x > .5))[:, None] * .8
    return (C * (1 - b) + mau("#cdbf92") * b) * loang(V, .2, .12)[:, None]


with k.chat("da-thu", co=.35):
    hoa(k, [dau, *doi(truoc), *doi(sau_), duoi], .021, 3600, None, to=to_rua, muot=2, tao=[((.105, .165, 1.03), .035, -.018), ((.07, .075, 1.1), (.06, .008, .1), -.008), ((.03, .13, 1.18), .012, -.008)])
mat(k, .108, .165, 1.03, .021, huong=(1, .15, .4), c="#17120e", mi="#4f4632", mi_day=.3)
nhe_xong(k, dam=.4, tia=16)

k = Khoi("ca-voi")  # cá voi lưng gù dài 15 m, đầu về +z
CV = [(.12, -7.5, .12, .22, .22), (.1, -6.6, .3, .42, .42), (.05, -5.2, .6, .72, .75), (0, -3.4, 1.12, 1.12, 1.15), (0, -1.2, 1.62, 1.55, 1.5), (0, 1.2, 1.86, 1.72, 1.66), (-.05, 3.2, 1.82, 1.6, 1.62), (-.12, 4.9, 1.5, 1.22, 1.42), (-.2, 6.2, 1.02, .8, 1.05), (-.25, 6.95, .6, .42, .65), (-.28, 7.2, .22, .15, .25)]
ngang = vay_boi([(1.4, -.75, 3.3, 1.25, .5), (2.2, -1.0, 3.1, 1.3, .36), (3.2, -1.25, 2.5, 1.15, .26), (4.2, -1.45, 1.75, .95, .2), (5.1, -1.58, .85, .7, .15), (5.6, -1.62, .2, .3, .1)])
duoi = vay_boi([(.0, .12, -6.7, 1.25, .34), (.7, .14, -6.95, 1.3, .24), (1.5, .18, -7.45, 1.05, .16), (2.2, .24, -8.0, .62, .11), (2.7, .3, -8.5, .16, .07)])
lung = loft([(0, 1.15, -1.5, .1, .7, .7), (0, 1.55, -1.8, .11, .5, .55), (0, 1.9, -2.2, .07, .22, .28), (0, 2.02, -2.45, .03, .08, .1)][::-1], 10)


def to_voi(V):
    x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]
    n = .14 * np.sin(z * 1.9 + 1) + .1 * np.sin(z * 4.3 + x * 3)
    than = em(-.45, -.85, y + n) * (x < 2.0) * em(-6, -2, z)
    vay_ = em(1.9, 2.3, x) * (z > -3) * (.35 + .65 * em(-.05, -.6, y + 1.35 + n + .1))
    dam_ = em(.86, 1, r_.random(len(V))) * .28 * (z > -4)
    b = np.clip(np.maximum(np.maximum(than, vay_ * .85), dam_), 0, 1)[:, None]
    return (tron("#262f38", "#3a4650", em(-.5, 1.6, y)) * (1 - b) + mau("#c3c8c4") * b) * loang(V, 1.8, .16, .05)[:, None]


bu = [((x, y, z), .13, .06) for x, y, z in [(.25, .62, 6.4), (.6, .5, 6.1), (.3, .85, 5.7), (.75, .75, 5.4), (.35, 1.05, 5.0), (.9, .3, 6.0), (1.2, .3, 5.4), (.5, -.9, 6.4), (.9, -.95, 5.9)]]
gu = [((2.3 + i * .55, -1.05 - .1 * i, 3.05 - i * .42), .16, .07) for i in range(6)]
with k.chat("dat-nung", co=3):
    hoa(k, [loft(CV, 26), *doi(ngang), *doi(duoi), lung], .085, 7600, [(.12, -7.5), (0, -1), (-.28, 7.2)], to=to_voi, muot=2,
        tao=bu + gu + [((1.35, -.3, 5.2), (.4, .05, 1.6), -.09), ((1.62, -.42, 4.1), .22, .05), ((.13, 1.18, 4.35), (.08, .06, .22), -.07), ((0, 1.2, 4.6), (.12, .2, .5), .06)])
    CZ = [q[1] for q in CV]
    for i in range(-9, 10):  # rãnh họng chạy dọc bụng, theo đúng mặt da
        P = []
        for z in np.linspace(6.3 - .04 * i * i, -.4 + .02 * i * i, 11):
            yy, w, d = (float(np.interp(z, CZ, [q[j] for q in CV])) for j in (0, 2, 4))
            a = i * .118
            P.append((math.sin(a) * (w * .975), yy - math.cos(a) * (d * .982), z))
        k.ong("#5c666b", P, [.0] + [.045] * 9 + [.0], 4)
    for i in range(26):  # hà bám cằm và chóp vây
        z, a, s = r_.uniform(4.8, 6.6), r_.uniform(.3, 1.2), r_.choice([-1, 1])
        yy, w, d = (float(np.interp(z, CZ, [q[j] for q in CV])) for j in (0, 2, 4))
        with k.chi("gan"):
            ha_bien(k, (s * math.sin(a) * w, yy - math.cos(a) * d, z), (s * math.sin(a), -math.cos(a), .3), .05)
mat(k, 1.66, -.4, 4.12, .075, huong=(1, -.05, .25), c="#14100e", mi="#1d242a", mi_day=.35)
nhe_xong(k, dam=.4, tia=16)

k = Khoi("sua")  # sứa phát sáng cao 1,6 m
with k.o("sang"), k.chat("ngoc"):
    m = 32
    vg = [(.565, .0), (.55, .12), (.49, .26), (.38, .39), (.24, .475), (.1, .505), (.05, .485), (.1, .45), (.24, .4), (.37, .3), (.44, .15), (.46, 0)]
    V = np.array([(math.cos(a) * r * w, y - (.028 * (1 + math.cos(a * 16)) if .02 < y < .2 and r > .44 else 0), math.sin(a) * r * w) for y, r in vg for a in np.arange(m) * TAU / m for w in [1 - .02 * (1 + math.cos(a * 16)) * (r > .3)]])
    F = [[i * m + j, i * m + (j + 1) % m, i * m + m + (j + 1) % m, i * m + m + j][::-1] for i in range(len(vg) - 1) for j in range(m)]
    if np.cross(V[F[m][1]] - V[F[m][0]], V[F[m][2]] - V[F[m][0]]) @ (V[F[m][0]] - (0, .1, 0)) < 0:
        F = [f[::-1] for f in F]
    tia_ = np.tile(.82 + .18 * np.cos(np.arange(m) * TAU / m * 16), len(vg))
    with k.chi("xa"):
        V1 = [(math.cos(a) * r, y, math.sin(a) * r) for y, r in ((.05, .5), (.26, .48), (.42, .36), (.52, .2), (.56, .01)) for a in np.arange(12) * TAU / 12]
        F1 = [[i * 12 + j, i * 12 + 12 + j, i * 12 + 12 + (j + 1) % 12, i * 12 + (j + 1) % 12] for i in range(4) for j in range(12)]
        k.them(V1, F1, "#eac6e2"); k.them(V1, [f[::-1] for f in F1], "#c98fbf")
    with k.chi("gan"):
        k.them(V, F, tron("#c98fbf", "#f3d3ea", np.repeat(np.linspace(0, 1, 6).tolist() + [.8, .6, .5, .4, .3, .2], m)) * tia_[:, None])
    for i in range(4):  # tuyến sinh dục hình móng ngựa trong chuông
        a = i * TAU / 4 + .4
        k.vanh("#e79bc4", math.cos(a) * .17, .46, math.sin(a) * .17, .085, .022, canh=12, ngang=5)
    r_ = np.random.default_rng(3)
    for i in range(24):  # tua mảnh quanh mép
        a, l = i * TAU / 24, r_.uniform(.75, 1.3)
        k.ong("#d9a0dc", [(math.cos(a + .12 * math.sin(t * 5 + i)) * .47 * (1 - .22 * t), .06 - l * t, math.sin(a + .12 * math.sin(t * 5 + i)) * .47 * (1 - .22 * t)) for t in (0, .25, .5, .75, 1)], [.009, .008, .007, .005, .002], 3)
    for i in range(4):  # tay miệng xếp nếp như ren
        a = i * TAU / 4
        T = np.linspace(0, 1, 25)
        V = []
        for j, t in enumerate(T):
            c_ = np.array((math.cos(a + t * .7) * (.09 + .1 * t), .4 - 1.45 * t, math.sin(a + t * .7) * (.09 + .1 * t)))
            ng = np.array((-math.sin(a + t * 1.6), 0, math.cos(a + t * 1.6)))
            ra = np.array((ng[2], 0, -ng[0]))
            w, g_ = .085 * math.sin(math.pi * (t * .85 + .12)), .03 * math.sin(j * 1.4)
            V += [c_ - ng * w + ra * g_, c_, c_ + ng * w - ra * g_]
        F = [[j * 3 + e, j * 3 + e + 1, j * 3 + 4 + e, j * 3 + 3 + e] for j in range(24) for e in (0, 1)]
        for f in (F, [q[::-1] for q in F]):
            k.them(V, f, tron("#f2cfe6", "#b983cf", np.repeat(T, 3)))
nhe_xong(k, dam=0, tia=16, goc_nhon=100, xa=1400)

xuat("duoi-nuoc", cach=24)
