"""Xe cộ, thuyền, máy bay lái được. Mũi xe hướng +z, bánh xe là mô hình riêng để game quay. Xuất xe-co.glb.

Ô `mau` là màu sơn, `den` là đèn pha và kính sáng ban đêm.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nhe import *
from xe_co_khuon import *
from xe_that import *
from pho_that import chu

CROM = "#c9d2d8"

don_canh()
mac_dinh(nau="go-tron", xam="kim-loai", be="go-tron")

# than: (z, nửa rộng, đáy, mặt trên). kinh: khoang kính.


k = Khoi("bien-taxi")  # mào taxi: hộp mica vàng trên đế nhựa
with k.chat("nhua"):
    k.hop("#1d1f22", 0, 1.582, -.2, .60, .03, .20, vat=.008)
with k.o("den"), k.chat("kinh"):
    k.them(*vo_doc([(-.31, .24, 1.60, 1.76, 4), (-.27, .30, 1.595, 1.785, 5), (-.13, .30, 1.595, 1.785, 5), (-.09, .24, 1.60, 1.76, 4)], 16, 2), "#f2b521")
for q in (0, 1):
    chu(k, "TAXI", 0, 1.69, -.085 if q == 0 else -.315, .095, "#1b1c1e", rong=.40, ry=q * math.pi, o="goc", chat="nhua")
k.xong(dam=0)


# ===== XE HAI, BA BÁNH =====


def vanh_xe_dap(k, x, y, z, r, nan=18):
    """Bánh xe đạp: lốp mảnh, niềng thép, căm đan chéo, đùm."""
    with k.chat("cao-su"):
        k.vanh(CAO_SU, x, y, z, r, .021, rz=math.pi / 2, canh=28, ngang=5)
    with k.chat("thep"):
        k.vanh(CROM, x, y, z, r - .026, .013, rz=math.pi / 2, canh=28, ngang=4)
        k.ong("#9aa0a3", [(x - .05, y, z), (x + .05, y, z)], .022, 8)
        with k.chi("gan"):
            for i in range(nan):
                a = i * TAU / nan
                b = a + (.35 if i % 2 else -.35)
                k.ong("#aeb4b7", [(x + (.035 if i % 4 < 2 else -.035), y + math.sin(b) * .022, z + math.cos(b) * .022), (x, y + math.sin(a) * (r - .03), z + math.cos(a) * (r - .03))], .0028, 3)


def chan_bun(k, x, y, z, r, a0, a1, w=.075, c="#ffffff", o="mau"):
    a = np.linspace(a0, a1, 12)
    V = [(x + e * w / 2, y + math.sin(q) * (r + d), z + math.cos(q) * (r + d)) for q in a for e, d in ((-1, -.012), (-.6, .012), (.6, .012), (1, -.012))]
    F = [[4 * i + j, 4 * i + j + 1, 4 * i + j + 5, 4 * i + j + 4] for i in range(11) for j in range(3)]
    with k.o(o), k.chat("men"):
        k.them(V, [f[::-1] for f in F], c).them(V, F, "#8a8a88")


# ===== BÁNH XE =====
k = Khoi("banh-xe")
lop(k, .36, .2, .66, 5)
k.xong(ao=.3, dam=.4, tia=8, dat=False)
k = Khoi("banh-to")
lop(k, .48, .3, .60, thep=True)
k.xong(ao=.3, dam=.4, tia=8, dat=False)


# ===== THUYỀN =====
def long_thuyen(k, tram, day=.05, ngoai="#ffffff", trong="#a07a50", o="mau", chat="men", chat2="go-tron", K=9, vien="#7a5638", son_day=None, muc=0.0):
    """Lòng thuyền hở: vỏ ngoài, vỏ trong, be gỗ. tram: (z, nửa rộng, y đáy, y mép, độ vuông). son_day: màu sơn dưới mức nước."""
    T = cong(np.array(tram, float), 3)
    a = np.linspace(0, math.pi, K * 2 - 1)

    def mat(lui):
        V = []
        for z, w, y0, y1, n in T:
            w1, y2 = max(.012, w - lui), min(y1 - .02, y0 + lui) if lui else y0
            x = -np.sign(np.cos(a)) * np.abs(np.cos(a)) ** (2 / n) * w1
            y = y1 - np.abs(np.sin(a)) ** (2 / n) * (y1 - y2)
            V.append(np.stack([x, y, np.full(len(a), z)], 1))
        return np.concatenate(V)
    L = len(a)
    F = [[i * L + j, i * L + j + 1, (i + 1) * L + j + 1, (i + 1) * L + j] for i in range(len(T) - 1) for j in range(L - 1)]
    A, B = mat(0), mat(day)
    C = np.array([mau(son_day if son_day and p[1] < muc else ngoai) for p in A])
    with k.o(o), k.chat(chat, huong="z" if chat.startswith("go") else None):
        k.them(A, [f[::-1] for f in F] if T[0, 0] > T[-1, 0] else F, C)
    with k.chat(chat2, huong="z"):
        k.them(B, F if T[0, 0] > T[-1, 0] else [f[::-1] for f in F], trong)
        for s in (0, L - 1):
            P = (A.reshape(-1, L, 3)[:, s] + B.reshape(-1, L, 3)[:, s]) / 2
            k.ong(vien, [tuple(p + (0, .008, 0)) for p in P[::2]] + ([tuple(P[-1])] if len(P) % 2 == 0 else []), day * .75, 6)
    for g, sau_ in ((0, False), (len(T) - 1, True)):  # bịt hai đầu
        P = A.reshape(-1, L, 3)[g]
        f = list(range(L))
        with k.o(o), k.chat(chat, huong="x" if chat.startswith("go") else None):
            k.them(P, [f if sau_ == (T[0, 0] < T[-1, 0]) else f[::-1]], C[g * L:g * L + L])
        with k.chat(chat2, huong="x"):
            k.them(P * (1, 1, .996), [f[::-1] if sau_ == (T[0, 0] < T[-1, 0]) else f], trong)
    q = T
    return lambda z: (float(np.interp(z, q[:, 0], q[:, 1])), float(np.interp(z, q[:, 0], q[:, 2])), float(np.interp(z, q[:, 0], q[:, 3])))


k = Xe("ca-no")  # ca nô vỏ composite, buồng lái hở, máy ngoài
B = long_thuyen(k, [(-2.6, .96, -.24, .66, 3.2), (-1, 1.05, -.36, .70, 2.7), (.8, 1.0, -.37, .80, 2.3), (2.1, .66, -.16, .96, 2.0), (2.8, .27, .22, 1.07, 1.9), (3.1, .03, .72, 1.12, 1.8)], .13, trong="#e6e4dc", chat2="men", vien="#dfe1df")
with k.chat("men"):
    k.hop("#e9e7df", 0, .22, -1.0, 1.72, .06, 3.1)
    k.hop("#e9e7df", 0, .45, -2.55, 1.84, .56, .10, vat=.03)
    # boong mũi vồng
    zs = np.linspace(.75, 3.02, 8)
    V = [(x * (B(z)[0] - .03), B(z)[2] + .06 * (1 - x * x) + .0, z) for z in zs for x in np.linspace(-1, 1, 7)]
    k.them(V, [[7 * i + j, 7 * i + 7 + j, 7 * i + 8 + j, 7 * i + 1 + j] for i in range(7) for j in range(6)], "#eceae3")
    k.hop("#dcd9cf", 0, .56, .72, 1.76, .60, .08, vat=.02)
    k.hop("#3a4348", -.42, .90, .62, .62, .20, .22, rx=-.4, vat=.03)
with k.chat("go-tron", huong="z"):
    for i in range(8):
        k.hop("#96704a", -.63 + i * .18, .255, -.95, .165, .018, 2.9, vat=.003)
with k.chat("nhua"):  # hai ghế lái, băng sau
    for x in (-.42, .42):
        k.hop("#efe6d2", x, .66, -.35, .52, .16, .50, vat=.05).hop("#efe6d2", x, .98, -.62, .52, .54, .13, rx=-.16, vat=.05).hop("#8a4b33", x, .98, -.565, .30, .44, .06, rx=-.16, vat=.025)
    k.hop("#efe6d2", 0, .55, -2.0, 1.56, .16, .55, vat=.05).hop("#efe6d2", 0, .82, -2.34, 1.56, .42, .13, rx=-.12, vat=.05)
with k.chat("men"):
    for x in (-.42, .42):
        k.tru("#c9c9c4", x, .42, -.35, .10, .16, .36, 10)
    k.hop("#dcd9cf", 0, .36, -2.0, 1.5, .24, .50)
with k.chat("kinh"):  # kính chắn gió ba mảnh
    V = [(-.88, .88, .55), (-.62, .96, 1.18), (.62, .96, 1.18), (.88, .88, .55), (-.76, 1.27, .30), (-.52, 1.36, .84), (.52, 1.36, .84), (.76, 1.27, .30)]
    F = [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6]]
    k.them(V, F, "#5f7884").them(V, [f[::-1] for f in F], "#4d646f")
with k.chat("thep"):
    k.ong(CROM, [V[4], V[5], V[6], V[7]], .014, 5)
    for i in (1, 2):
        k.ong(CROM, [V[i], V[i + 4]], .012, 5)
    k.vanh("#26292b", -.42, 1.0, .44, .16, .016, rx=1.1, canh=18, ngang=5)
    for s in (1, -1):  # lan can mũi
        P = [(s * (B(z)[0] - .06), B(z)[2] + .22, z) for z in (1.2, 1.7, 2.2, 2.65)] + [(0, 1.32, 2.95)]
        k.ong(CROM, [(P[0][0], P[0][1] - .22, 1.1)] + P, .013, 6)
        for p in P[1:4]:
            k.ong(CROM, [(p[0], p[1] - .2, p[2]), p], .010, 5)
        k.ong(CROM, [(s * .82, .72, -2.45), (s * .82, .80, -2.38), (s * .82, .72, -2.28)], .012, 5)
with k.o("mau"), k.chat("men"):  # nắp máy đuôi
    k.nan([((0, 1.02, -2.80), (.21, .20, .22), 0, "#ffffff"), ((0, .90, -2.84), (.19, .18, .20), 0, "#ffffff")], .04, 4, .35)
with k.chat("nhua"):
    k.hop("#202326", 0, .46, -2.82, .17, .62, .26, vat=.04).hop("#202326", 0, .02, -2.84, .10, .40, .20, vat=.03).hop("#202326", 0, .10, -2.90, .24, .025, .34)
    k.cau("#202326", 0, -.13, -2.86, .07, .07, .19, 2)
with k.o("den"), k.chat("kinh"):
    k.cau("#c22a20", -.10, 1.13, 2.72, .035, muc=1).cau("#2a9a4a", .10, 1.13, 2.72, .035, muc=1)
k.mau_san = {"mau": "#b03a2e"}
hoan(k, dat=False)

k = Khoi("ghe-ba-la")  # ghe tam bản gỗ
B = long_thuyen(k, [(-3, .20, .42, .76, 2.6), (-2.2, .60, .02, .60, 2.8), (0, .92, -.20, .48, 3.0), (2.1, .62, 0, .61, 2.8), (3.1, .16, .48, .86, 2.6)], .045, "#7d5a3c", "#93704c", "goc", "go", vien="#5a3f2a", son_day="#463426", muc=.0)
with k.chat("go-tron"):
    for z in (-1.9, -1.1, -.3, .5, 1.3, 2.0):  # cong ghe
        w, y0, y1 = B(z)
        k.ong("#6a4a30", [(-w + .05, y1 - .03, z), (-w * .86, y0 + .22, z), (-w * .5, y0 + .07, z), (w * .5, y0 + .07, z), (w * .86, y0 + .22, z), (w - .05, y1 - .03, z)], .028, 4)
with k.chat("go-tron", huong="z"):  # sạp giữa ghép ván, sàn mũi lái
    for i in range(6):
        k.hop("#a5835c", -.50 + i * .2, .02, 0, .185, .025, 2.9, vat=.004, lech=.08)
with k.chat("go-tron", huong="x"):
    for z, n in ((-2.75, 1), (2.75, 1)):
        for i in range(5):
            zz = z - n * z / abs(z) * i * .16
            w, _, y1 = B(zz)
            k.hop("#8f6c47", 0, y1 - .02, zz, w * 1.9, .03, .15, vat=.004, lech=.08)
    for z in (-1.4, 0, 1.3):
        w, _, y1 = B(z)
        k.hop("#9a764f", 0, y1 - .05, z, w * 1.92, .035, .24, vat=.006)
with k.chat("son"):  # mắt ghe vẽ hai bên mũi
    for s in (1, -1):
        w = B(2.55)[0]
        with k.tai(s * (w + .025), .56, 2.5, ry=s * (math.pi / 2 - .44), rz=0):
            for r, c, z in ((1, "#e8e2d2", .0), (.58, "#17181a", .008), (.2, "#e8e2d2", .014)):
                k.them([(math.cos(a) * .15 * r, math.sin(a) * .085 * (r if r == 1 else r * 1.35), z) for a in np.linspace(0, TAU, 16, endpoint=False)], [list(range(16))], c)
with k.chat("go-tron", huong="z"):  # cặp chèo gác dọc
    k.ong("#8a6642", [(.36, .53, -2.0), (.44, .55, 1.3)], .020, 6).hop("#8a6642", .345, .545, -2.35, .13, .02, .75, vat=.006)
hoan(k, dat=False)

k = Khoi("thuyen-rong")  # thuyền rồng đua: thân dài, đầu rồng chạm gỗ thếp vàng
SON, THEP = "#96231d", "#b98a34"
B = long_thuyen(k, [(-6, .24, .56, 1.0, 2.4), (-4.8, .54, .08, .66, 2.8), (0, .80, -.15, .50, 3.0), (4.8, .54, .08, .66, 2.8), (6, .22, .60, 1.05, 2.4)], .045, SON, "#8c6a48", "goc", "son", vien=THEP, son_day="#2f3a3a", muc=.08)
with k.chat("go-tron", huong="x"):
    for i in range(12):
        z = -4.2 + i * .74
        w, _, y1 = B(z)
        k.hop("#9a764f", 0, y1 - .07, z, w * 1.9, .035, .22, vat=.006)
with k.chat("son"):  # vảy vẽ dọc mạn
    for s in (1, -1):
        for i in range(26):
            z = -4.6 + i * .36
            w, y0, y1 = B(z)
            V = [(s * (B(z + d)[0] + .012 - .05 * (h < -.15)), y1 - .07 + h, z + d) for d, h in ((-.17, 0), (-.13, -.12), (0, -.19), (.13, -.12), (.17, 0))]
            k.them(V, [[4, 3, 2, 1, 0]] if s > 0 else [[0, 1, 2, 3, 4]], (THEP, "#2e6a5c")[i % 2])


rong(k, [(.72, 5.55, .22), (1.05, 6.0, .26), (1.5, 6.32, .25), (1.95, 6.42, .22), (2.35, 6.62, .20)], SON, "#a93a2a", THEP)
dau_rong(k, 0, 2.50, 6.86, 1.12, SON, THEP)
P = cong(np.array([(.82, -5.6, .20), (1.35, -6.05, .16), (1.95, -6.12, .11), (2.45, -5.95, .05), (2.7, -5.75, .01)]), 3)
with k.chat("son"):
    k.ong(SON, [(0, y, z) for y, z, r in P], list(P[:, 2]), 9)
    for i in range(7):
        y, z, r = P[2 + i]
        k.ong((THEP, "#2e6a5c")[i % 2], [(0, y, z), (0, y + .10, z - .22), (0, y + .38, z - .32)], [.07, .06, .004], 5, det=.5)
hoan(k, dat=False)

# ===== MÁY BAY, DIỀU LƯỢN, TRỰC THĂNG =====

def canh_quat(k, R, w, c, dau_c, n, y0=.0, xoan=.5, goc=.10):
    """Lá cánh quạt xoắn, đầu lá sơn vàng; nằm trong mặt xy, trục z."""
    t = np.linspace(goc, 1, 7)
    for i in range(n):
        with k.tai(rz=i * TAU / n):
            V, C = [], []
            for u in t:
                b = w * (.55 + 1.1 * u - 1.05 * u * u) * (1 if u < .99 else .6)
                g = xoan * (1.25 - u)
                for e, d in ((-1, 0), (-.3, .11), (.5, .10), (1, 0), (.5, -.05), (-.3, -.05)):
                    V.append((e * b / 2 * math.cos(g) - d * b * math.sin(g), u * R, e * b / 2 * math.sin(g) + d * b * math.cos(g)))
                    C.append(mau(dau_c if u > .9 else c))
            F = [[6 * a + j, 6 * a + (j + 1) % 6, 6 * a + 6 + (j + 1) % 6, 6 * a + 6 + j] for a in range(6) for j in range(6)] + [[5, 4, 3, 2, 1, 0], [36 + j for j in range(6)]]
            k.them(V, F, np.array(C))


k = Khoi("canh-quat")
with k.chat("nhua"):
    canh_quat(k, 1.05, .20, "#2b2d2f", "#c9a23a", 2)
with k.chat("men"), k.tai(0, 0, -.09, rx=math.pi / 2):
    k.tien("#d9dbd8", [(0, .175), (.06, .175), (.20, .14), (.32, .07), (.38, .002)], 12)
k.xong(dam=0)

k = Khoi("dieu-luon")  # diều lượn tam giác: buồm căng gọng, nẹp buồm, khung chữ A, đai nằm
n, m = 9, 5
for s in (1, -1):
    V, C = [], []
    for u in np.linspace(0, 1, n):
        for j, q in enumerate(np.linspace(0, 1, m)):
            zt, zs = 1.4 - u * 2.0, -1.0 - u * .75 + .10 * math.sin(u * math.pi * 7) ** 2
            phong = .30 * math.sin(math.pi * min(1, q * 1.25) ** .7) * (1 - u) ** .6 * (.75 + .25 * abs(math.sin(u * math.pi * 3.5)))
            V.append((s * u * 4.6, 2.6 - .20 * u + phong * .8, zt + (zs - zt) * q))
            C.append(mau("#ffffff") * (.62 if j == 0 else (1 if q < .7 else .9)))
    F = [[m * i + j, m * i + j + 1, m * i + m + j + 1, m * i + m + j] for i in range(n - 1) for j in range(m - 1)]
    F = F if s < 0 else [f[::-1] for f in F]
    with k.o("mau"), k.chat("vai"):
        k.them(V, [f[::-1] for f in F], np.array(C) * .72).them([(a, b + .008, c) for a, b, c in V], F, np.array(C))
    with k.chat("nhua"), k.chi("gan"):
        for i in (1, 2, 3, 4, 5, 6, 7):
            k.ong("#3a3d40", [np.array(V[m * i + j]) + (0, .014, 0) for j in range(m)], .008, 3)
    with k.chat("thep"):
        k.ong(CROM, [(0, 2.6, 1.4), (s * 2.3, 2.5, .4), (s * 4.6, 2.4, -.6)], .026, 6).ong(CROM, [(0, 2.52, .15), (s * 2.6, 2.46, .02)], .022, 5)
        k.ong(CROM, [(0, 2.56, .15), (s * .62, 1.05, .35)], .018, 6)
        for a, b in (((s * .62, 1.05, .35), (0, 2.6, 1.38)), ((s * .62, 1.05, .35), (0, 2.6, -1.35)), ((s * .62, 1.05, .35), (s * 2.6, 2.46, .02)), ((0, 2.92, .15), (s * 2.6, 2.48, .02))):
            k.ong("#9aa0a3", [a, b], .004, 3)
with k.chat("thep"):
    k.ong(CROM, [(0, 2.6, 1.4), (0, 2.58, -1.4)], .026, 6).ong(CROM, [(0, 2.6, .15), (0, 2.94, .15)], .016, 5)
    k.ong("#9aa0a3", [(0, 2.92, .15), (0, 2.6, 1.38)], .004, 3).ong("#9aa0a3", [(0, 2.92, .15), (0, 2.6, -1.35)], .004, 3)
with k.chat("cao-su"):
    k.ong("#1d1f22", [(-.62, 1.05, .35), (.62, 1.05, .35)], .019, 7)
    for s in (1, -1):
        k.vanh("#1d1f22", s * .62, 1.03, .35, .05, .018, rz=math.pi / 2, canh=12, ngang=5)
with k.chat("vai"):
    for s in (1, -1):
        k.ong("#2f3a46", [(0, 2.56, .0), (s * .16, 1.75, -.05)], .012, 4)
k.mau_san = {"mau": "#c8642e"}
k.xong(dam=0, dat=False)

k = Khoi("canh-quat-to")  # cánh nâng bốn lá, quay quanh trục y
with k.tai(rx=-math.pi / 2), k.chat("nhua"):
    canh_quat(k, 4.7, .26, "#2f3133", "#c9a23a", 4, xoan=.12, goc=.07)
with k.chat("thep"):
    k.tien("#6d7274", [(-.12, .10), (-.05, .19), (.03, .19), (.10, .09), (.12, .001)], 12)
    for i in range(4):
        with k.tai(ry=i * TAU / 4):
            k.hop("#5b6063", .28, 0, 0, .34, .06, .13, vat=.012)
k.xong(dam=0)

k = Xe("moto-nuoc")  # mô tô nước
v = Vo(*vo_xe([(-.21, -1.05, .75, .26, 2.6), (-.10, -1.36, 1.20, .44, 3), (.10, -1.40, 1.45, .53, 3), (.20, -1.40, 1.52, .545, 3), (lambda z: .30 + .10 * np.maximum(0, z) ** 1.5, -1.38, 1.52, .53, 3), (lambda z: .36 + .13 * np.maximum(0, z) ** 1.4, -1.34, 1.38, .46, 3)], K=22, oc=.3, noc=.02))
soc(v, [[(-1.5, .16), (1.7, .16), (1.7, .235), (-1.5, .235)]], "#1d1f22")
v.cat("y+", dg_hop(-.40, -1.28, -.23, .42, .05), "#26292b", chat="cao-su", gioi=lambda T: T[:, 1] > .3)
v.cat("y+", dg_hop(.23, -1.28, .40, .42, .05), "#26292b", chat="cao-su", gioi=lambda T: T[:, 1] > .3)
v.ve(k)
with k.o("mau"), k.chat("men"):
    k.them(*vo_doc([(-1.15, .10, .34, .50, 2.6), (-.7, .20, .32, .56, 3), (.0, .22, .32, .62, 3), (.35, .26, .34, .86, 2.6), (.75, .30, .36, .80, 2.6), (1.15, .20, .42, .64, 2.4), (1.38, .05, .48, .56, 2)], 16, 2), "#ffffff")
with k.chat("da"):
    k.nan([((0, .58, -.92), (.16, .07, .24), 0, "#26282b"), ((0, .63, -.62), (.17, .10, .24), 0, "#26282b"), ((0, .60, -.18), (.15, .09, .34), 0, "#26282b")], .045, 4, .4)
with k.chat("nhua"):
    k.ong(NHUA_DEN, [(0, .80, .42), (0, .94, .30)], [.07, .05], 7).hop("#26282b", 0, .95, .30, .20, .07, .14, rx=.4, vat=.02)
    k.ong(NHUA_DEN, [(-.38, 1.0, .22), (-.18, 1.0, .30), (.18, 1.0, .30), (.38, 1.0, .22)], .018, 6)
    for s in (1, -1):
        k.ong(CAO_SU, [(s * .37, 1.0, .223), (s * .25, 1.0, .27)], .024, 7)
        k.cau(NHUA_DEN, s * .32, .86, .66, .07, .05, .05, 1)
        k.ong(NHUA_DEN, [(s * .24, .76, .74), (s * .31, .85, .68)], .018, 5)
    k.ong(NHUA_DEN, [(0, -.02, -1.34), (0, -.02, -1.44)], .09, 10)
    V = [(-.24, .84, .72), (.24, .84, .72), (.17, 1.02, .52), (-.17, 1.02, .52)]
    k.them(V, [[0, 1, 2, 3]], "#2b3338").them(V, [[3, 2, 1, 0]], "#2b3338")
with k.chat("thep"):
    k.ong(CROM, [(-.13, .50, -1.16), (-.12, .62, -1.24), (.12, .62, -1.24), (.13, .50, -1.16)], .014, 6)
k.mau_san = {"mau": "#d0452f"}
hoan(k, dat=False)
xuat("xe-co", 1.3)
