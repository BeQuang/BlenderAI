"""Đồ ngoài phố, chợ, đồ Tết, xe, thuyền, con vật, mây. Xuất do-vat.glb."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import con_vat
from con_vat import *

don_canh()
mac_dinh(nau="go-tron", be="tranh", xam="da", xanh_la="la-xanh")
GO, GO_SAM, GO_SANG, DEN = "#8b5e38", "#5a3620", "#a8713d", "#22252b"


def long_thua(viec):
    """Dựng gà với lông cánh hai đốt thay vì bốn, lông đuôi một lượt mặt (chất lá vốn hiện hai mặt): nhẹ hẳn mà nhìn thường không khác."""
    cu, duoi, truoc = con_vat.long_vu, con_vat.duoi_ga_trong, [None]

    def duoi_mong(k, *a):
        def them(V, *b, **t):
            if V is truoc[0]:
                return k
            truoc[0] = V
            return Khoi.them(k, V, *b, **t)
        k.them = them
        duoi(k, *a)
        del k.them
    con_vat.long_vu, con_vat.duoi_ga_trong = lambda *a, **t: cu(*a, **{**t, "dot": 2}), duoi_mong
    try:
        viec()
    finally:
        con_vat.long_vu, con_vat.duoi_ga_trong = cu, duoi


def hoan_tat(k, ao=.7, dam=.7, **kw):
    k.xong(ao=ao, dam=dam, tia=16, **kw)


def luoi_tron(k, c, vong, n=20, tam=(0, 0), gon=None, mem=False):
    """Lưới tròn xoay tự do: vong = [(y, r)], màu c hoặc hàm c(j, i) theo ô đan. gon(j, a) nhân bán kính.
    mem: pháp tuyến toả từ tâm, cho quả tròn ít mặt mà vẫn mịn."""
    m = len(vong)
    V = [(tam[0] + math.sin(i * TAU / n) * r * (gon(j, i * TAU / n) if gon else 1), y, tam[1] + math.cos(i * TAU / n) * r * (gon(j, i * TAU / n) if gon else 1)) for j, (y, r) in enumerate(vong) for i in range(n)]
    C = np.array([mau(c(j, i)) if callable(c) else mau(c) for j in range(m) for i in range(n)])
    k.them(V, [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(m - 1) for i in range(n)], C, phap=np.array(V) - (tam[0], (max(v[0] for v in vong) * .55 + min(v[0] for v in vong) * .45), tam[1]) if mem else None)


def ro(k, x, y, z, r, h, c="#b08d55"):
    """Rổ tre đan: nan dọc nan ngang lồi lõm so le, cạp nẹp hai vòng, buộc lạt."""
    nan_ = lambda j, i: ("#c2a066", "#8f6f40")[(i + j) % 2]
    with k.chat("go-tron", co=.4):
        R = [(y, .70), (y + h * .22, .80), (y + h * .45, .87), (y + h * .7, .94), (y + h * .95, .99)]
        luoi_tron(k, nan_, [(a, b * r) for a, b in R], 24, (x, z), lambda j, a: 1 + .014 * (-1) ** (j + round(a * 24 / TAU)))
        luoi_tron(k, "#9a7a48", [(y + h * .95, .965 * r), (y + h * .45, .84 * r), (y + h * .16, .7 * r), (y + h * .14, .01)], 14, (x, z))
        luoi_tron(k, "#80602f", [(y + h * .84, r * 1.0), (y + h * .84, r * 1.045), (y + h * 1.02, r * 1.05), (y + h * 1.03, r * .98), (y + h * .9, r * .955)], 20, (x, z))
        with k.chi("gan"):
            for i in range(8):
                a = i * TAU / 8 + .2
                with k.tai(x + math.sin(a) * r * 1.0, y + h * .93, z + math.cos(a) * r * 1.0, ry=a):
                    k.them([(-.008, -.022, .055 * r / .3 * .3 + .005), (.012, -.022, .02), (.004, .018, .02), (-.014, .018, .02)], [[0, 1, 2, 3]], "#cdb27a")


def dong_xa(k, c, x, y, z, r, h):
    """Đống hàng thấp mặt thay cho hàng thật ở bản xa."""
    with k.chi("xa"), k.chat("son"):
        luoi_tron(k, lambda j, i: mau(c) * (.8 + .25 * ((i + j) % 2)), [(y, r), (y + h * .6, r * .62), (y + h, .01)], 8, (x, z))


def bat(k, c, x0, x1, cao, z0, z1, m, n, chat="vai", o=None, rua=.13, xa=0):
    """Một khổ bạt che: võng giữa hai xà, gợn theo gió, diềm lượn sóng thõng mép trước. cao(x, t) -> y."""
    X, T = np.linspace(x0, x1, m + 1), np.linspace(0, 1, n + 1)
    V = [(x, cao(x, t), z0 + t * (z1 - z0)) for t in T for x in X]
    V += [(x, cao(x, 1) - rua * (.42 + .58 * math.sqrt(max(0, 1 - (2 * i / m - 1) ** 2))), z1 + .012 + .012 * math.sin(x * 9)) for i, x in enumerate(X)]
    F = [[j * (m + 1) + i, (j + 1) * (m + 1) + i, (j + 1) * (m + 1) + i + 1, j * (m + 1) + i + 1] for j in range(n + 1) for i in range(m)]
    V = np.array(V)
    C = mau(c) * (loang(V, .5, .09) * np.r_[np.full((n + 1) * (m + 1), 1.0), np.full(m + 1, .86)])[:, None]
    with k.chat(chat):
        k.them(V, F, C).them(V - (0, .006, 0), [f[::-1] for f in F], C * .72)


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

k = Khoi("chau-quat")  # quất Tết: tán tròn dày lá nhỏ, quả chín vàng cam lẫn quả xanh, chậu sứ men lam
with k.chat("men"):
    P = [(0, .2), (.03, .215), (.06, .205), (.14, .27), (.26, .32), (.36, .333), (.42, .322), (.44, .325), (.455, .345), (.485, .345), (.5, .33), (.49, .3), (.42, .295)]
    k.tien("#d3d3c8", P, 32, dau=False)
    v = k.V[-1]
    y = v[:, 1]
    lam = (((y > .43) & (y < .47)) | (y < .06)) * .9
    k.C[-1] = k.C[-1] * (1 - lam[:, None]) + mau("#28406e") * lam[:, None]
    with k.chi("gan"):  # cành trúc vẽ lam quanh bụng chậu
        for i in range(18):
            a, h_ = i * TAU / 18, .235 + .035 * math.sin(i * 2.1)
            r_ = lambda y: np.interp(y, [.14, .26, .36], [.27, .32, .333]) + .0025
            q = .05 * (-1) ** i
            P = [(a, h_ - .05), (a + .05 + q, h_ + .0), (a + q * 1.6, h_ + .06), (a - .05 + q, h_)]
            k.them([(math.sin(u) * r_(y), y, math.cos(u) * r_(y)) for u, y in P], [[0, 1, 2, 3]], "#34508a")
with k.chat("dat"):
    luoi_tron(k, "#4a3a2c", [(.45, .3), (.468, .18), (.475, .001)], 14)
with k.chat("vo-cay", co=.5):
    k.ong("#5d4c3a", [(0, .4, 0), (.025, .6, .01), (-.01, .8, 0), (.01, 1.2, 0)], [.036, .03, .026, .01], 7)
    for i in range(7):
        a = i * 2.4
        k.ong("#5d4c3a", [(0, .62 + i * .07, 0), (math.cos(a) * .15, .72 + i * .09, math.sin(a) * .15), (math.cos(a) * .24, .82 + i * .1, math.sin(a) * .24)], [.014, .01, .004], 4)
rg = np.random.default_rng(4)
def tan_quat(d):  # tán hình trứng, bóp từng cụm
    p = d * (.36, .5, .36) * (1 + .09 * math.sin(d[0] * 7 + d[1] * 5) * math.sin(d[2] * 6 + 1))
    return p + (0, 1.06, 0)
with k.chi("xa"), k.chat("la-xanh"):  # bản xa: tán một khối, quả là chóp nhỏ
    P, F = bau((0, 0, 0), (1, 1, 1), muc=2)
    P = np.array(P); P /= np.linalg.norm(P, axis=1, keepdims=True)
    k.them([tan_quat(q) * (1.0, 1, 1.0) for q in P], F, np.array([mau("#3f5a2a") * rg.uniform(.5, 1.3) for _ in P]))
with k.chi("gan"), k.chat("la-xanh", co=.5):
    k.cau("#1a2c14", 0, 1.05, 0, .24, .37, .24, 1)
    for i in range(560):
        y = 1 - 2 * (i + .5) / 560
        a, r = i * 2.39996, math.sqrt(1 - y * y)
        d = np.array([math.cos(a) * r, y, math.sin(a) * r])
        k.la(mau(("#2f5226", "#3a6029", "#456b2e")[i % 3]) * rg.uniform(.8, 1.15), tan_quat(d) * (1, 1, 1) - d * rg.uniform(.02, .09), d + rg.normal(0, .55, 3) + (0, .25, 0), rg.uniform(.11, .15), .062, "#7c9648", .25, dot=2, phap=d + (0, .3, 0), len_=d + (0, .2, 0))
with k.chi("gan"), k.chat("son"):
    for i in range(56):
        y = .92 - 1.8 * (i + .5) / 56
        a, r = i * 2.39996 + 1, math.sqrt(1 - y * y)
        d = np.array([math.cos(a) * r, y, math.sin(a) * r])
        c = "#7f8a35" if i % 9 == 4 else ("#cf7a1c", "#d98a24", "#c56a18")[i % 3]
        p = tan_quat(d) + d * .012 - (0, .015, 0)
        luoi_tron(k, lambda j, m: mau(c) * (.86 + .07 * j), [(p[1] - .036, .006), (p[1] - .02, .029), (p[1] + .008, .034), (p[1] + .03, .018), (p[1] + .034, .001)], 7, (p[0], p[2]), mem=True)
with k.chi("xa"), k.chat("son"):
    for i in range(30):
        y = .92 - 1.8 * (i + .5) / 30
        a, r = i * 2.39996 + 1, math.sqrt(1 - y * y)
        e = np.array([math.cos(a) * r, y, math.sin(a) * r]); u = np.array([-math.sin(a), 0, math.cos(a)]) * .036; w = np.cross(e, u)
        p = tan_quat(e) * (1.05, 1, 1.05)
        k.them([p + u, p + w, p - u, p - w, p + e * .045], [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]], "#cf7a1c")
gian(k, 1.08, 1.1, (0, 1.69))
hoan_tat(k, .4, xa=900)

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

k = Khoi("bu-nhin")  # bù nhìn rơm: cọc tre buộc chéo, áo nâu bạc cũ rách gấu, đầu bao tải, nón lá sờn
with k.chat("go-tron", co=.6):
    k.ong("#8a7448", [(0, 0, 0), (.012, .9, 0), (0, 1.8, 0)], [.036, .034, .03], 8).ong("#8a7448", [(-.75, 1.37, 0), (0, 1.36, .01), (.75, 1.33, 0)], [.022, .026, .022], 7)
    with k.chi("gan"):
        for y in (.32, .66):
            k.vanh("#6f5b36", .005, y, 0, .035, .006, canh=10, ngang=4)
n = 30
with k.chat("vai", co=.7):
    A = [(.74, .29, .2), (.86, .275, .19), (1.05, .235, .16), (1.25, .205, .135), (1.38, .19, .115), (1.44, .11, .08), (1.47, .07, .065)]
    V, C = [], []
    for j, (y, rx, rz) in enumerate(A):
        for i in range(n):
            a = i * TAU / n
            q = 1 + (.09 * max(0, 1.25 - y)) * math.sin(a * 7 + y * 3) + .03 * math.sin(a * 3 + y * 9)
            V.append((math.sin(a) * rx * q, y - (.05 * abs(math.sin(i * 2.7)) if j == 0 else 0) - .02 * abs(math.sin(a)) * (y > 1.3), math.cos(a) * rz * q))
            C.append(tron("#5d5a4a", "#6f7a80", .5 + .5 * math.sin(y * 7 + a * 2)) * (.72 if j == 0 else .92 + .1 * math.sin(a * 7 + y * 3)))
    F = [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(len(A) - 1) for i in range(n)]
    k.them(V, F, np.array(C)).them(np.array(V) * (.985, 1, .985), [f[::-1] for f in F[:n * 2]], "#3f3d34")
    for s in (1, -1):  # tay áo rộng xẹp, thõng dưới xà
        T = np.linspace(0, 1, 6)
        V = [(s * (.13 + .5 * t), 1.36 - .035 * t + (.06 + .02 * t) * math.cos(b) * (1 if math.cos(b) > 0 else 1.5 + .5 * t + .15 * math.sin(t * 14)), (.07 + .012 * math.sin(t * 11 + b * 2)) * math.sin(b)) for t in T for b in np.arange(12) * TAU / 12]
        F = [[j * 12 + i, j * 12 + 12 + i, j * 12 + 12 + (i + 1) % 12, j * 12 + (i + 1) % 12][::s] for j in range(5) for i in range(12)]
        c = np.array([tron("#5d5a4a", "#6f7a80", .5 + .5 * math.sin(t * 6 + b)) for t in T for b in range(12)])
        k.them(V, F, c).them(V, [f[::-1] for f in F[-12:]], "#3f3d34")
    with k.chi("gan"):  # miếng vá, dây thắt lưng, khuy
        for x, y, w, c, q in ((-.09, 1.17, .13, "#7a4a38", .15), (.1, .93, .11, "#8a7d5c", -.2)):
            P = [(x + u * w / 2 + v * q * .05, y + v * w / 2, .172 + .055 * (1.17 - y) - abs(x + u * w / 2) * .18 + .02) for v in (-1, 0, 1) for u in (-1, 0, 1)]
            k.them(P, [[a, a + 1, a + 4, a + 3] for a in (0, 1, 3, 4)], c)
    k.vanh("#a58a55", 0, 1.04, 0, .2, .014, canh=20, ngang=5)
    # đầu bao tải nhồi rơm, túm dây ở cổ
    k.nan([((0, 1.74, 0), (.16, .185, .155), 0, "#a08a62"), ((.03, 1.68, .03), (.15, .13, .14), 0, "#93794f"), ((0, 1.56, 0), (.07, .09, .07), 0, "#93794f")], .03, 4, .4)
    k.vanh("#6b5a38", 0, 1.56, 0, .066, .012, canh=12, ngang=5)
    for s in (1, -1):  # mắt khâu chỉ chữ thập
        for q in (1, -1):
            k.ong("#241c16", [(s * .06 - .02, 1.755 - q * .02, .152), (s * .06, 1.755, .16), (s * .06 + .02, 1.755 + q * .02, .152)], .0045, 4)
    k.ong("#241c16", [(-.06, 1.665, .163), (-.02, 1.65, .172), (.03, 1.652, .173), (.07, 1.672, .163)], .0045, 4)
with k.chat("tranh", co=.5):
    for s in (1, -1):
        for i in range(16):
            k.la("#a8873f", (s * .6, 1.325, 0), (s, rng_uv.uniform(-.75, .25), rng_uv.uniform(-.5, .5)), rng_uv.uniform(.17, .27), .016, "#cbb06a", .25, dot=2)
    for i in range(22):  # rơm lòi cổ và gấu áo
        a = i * 2.4
        if i < 8:
            k.la("#a8873f", (math.sin(a) * .05, 1.5, math.cos(a) * .05), (math.sin(a), -.2, math.cos(a)), .15, .014, "#cbb06a", .3, dot=2)
        else:
            k.la("#a8873f", (math.sin(a) * .12, .8, math.cos(a) * .09), (math.sin(a) * .5, -1, math.cos(a) * .4), .24, .016, "#cbb06a", .1, dot=2)
    V_ = [(1.8, .47), (1.815, .475), (1.9, .36), (2.02, .2), (2.13, .055), (2.17, .004)]
    luoi_tron(k, lambda j, i: ("#b59a63", "#c8b07a", "#a88c56")[(i + j) % 3], V_, 30, gon=lambda j, a: 1 + .02 * math.sin(a * 5) * (j < 2))
    luoi_tron(k, "#8a7040", [(2.12, .01), (1.99, .2), (1.815, .465)], 20)
    with k.chi("gan"):
        for y, r in ((1.86, .415), (1.95, .295), (2.05, .165)):
            k.vanh("#8a7040", 0, y + .003, 0, r, .005, canh=26, ngang=3)
hoan_tat(k, .5)


# ===== CHỢ =====
k = Khoi("sap-cho")  # sạp chợ quê: cột gỗ đẽo, mặt ván ghép hở khe, bạt sọc cũ võng giữa các xà
with k.chat("go-tron", co=.9):
    for x in (-1.35, 1.35):
        for z in (-.65, .65):
            y = 2.12 + (z < 0) * .24
            k.hop("#6f5338", x, y / 2, z, .075, y, .07, vat=.008, rz=.006 * (1 if x * z > 0 else -1), lech=.08)
            k.hop("#8d8578", x, .04, z, .15, .08, .15, vat=.012)
        k.hop("#7d6042", x, 2.23, 0, .05, .055, 1.75, rx=.165, vat=.006).hop("#7d6042", x, .3, 0, .045, .07, 1.25, vat=.006)
        k.ong("#6b5036", [(x, 1.62, -.62), (x, 2.2, -.12)], .018, 6)
    for y, z in ((2.36, -.68), (2.1, .69)):
        k.hop("#7d6042", 0, y, z, 2.95, .06, .05, vat=.006)
    k.hop("#7d6042", 0, .7, .6, 2.72, .09, .05, vat=.006).hop("#7d6042", 0, .7, -.6, 2.72, .09, .05, vat=.006).ong("#7a5f40", [(0, 2.41, -.9), (0, 2.23, .1), (0, 2.11, .85)], .022, 6)
with k.chat("go", co=1.1, huong="x"):
    for i in range(7):  # mặt sạp
        k.hop(("#8a6a48", "#94754f", "#7d6040")[i % 3], .004 * (i % 2), .797, -.642 + i * .214, 2.9 + .02 * (i % 3), .035, .203, vat=.005, lech=.08, chia=.75)
    for i in range(4):  # kệ dưới để hàng
        k.hop("#6b5138", 0, .335, -.42 + i * .28, 2.7, .022, .25, vat=.004, lech=.08)
with k.chat("go", co=1, huong="y"):
    for i in range(14):  # quây ván dựng phía trước, tấm cao tấm thấp
        q = (i * 7 % 5) * .006
        k.hop(("#77593c", "#85664a", "#6c5037")[i * 5 % 3], -1.285 + i * .1977, .385 + q, .635, .188, .6, .018, vat=.004, lech=.1, rz=(i * 3 % 5 - 2) * .003)
with k.chat("thep"), k.chi("gan"):
    for i in range(14):
        k.cau("#5a5650", -1.285 + i * .1977, .66, .646, .007, .007, .004, 1)
cao_ = lambda x, t: 2.52 - .34 * t - .055 * math.sin(math.pi * t) - .045 * math.sin(math.pi * abs(x) / 1.36) ** 2 * (.5 + .5 * math.sin(math.pi * t)) + .008 * math.sin(x * 5 + t * 9)
for i in range(8):
    with k.o("goc" if i % 2 else "mau"):
        bat(k, "#d8cfba" if i % 2 else "#ffffff", -1.6 + i * .4, -1.2 + i * .4, cao_, -.95, 1.15, 4, 7)
k.mau_san = {"mau": "#9c4335"}
with k.chat("vai", co=.3), k.chi("gan"):  # dây chằng góc bạt, lạt buộc xà
    for x in (-1, 1):
        k.ong("#b8a988", [(x * 1.58, cao_(1.58, 1), 1.13), (x * 1.38, 1.72, .68)], .006, 4).ong("#b8a988", [(x * 1.58, 2.5, -.93), (x * 1.38, 1.9, -.66)], .006, 4)
        for z, y in ((.66, 2.09), (-.66, 2.34)):
            for q in (-.02, 0, .02):
                k.vanh("#a08a5c", x * 1.35, y + q, z, .058, .008, canh=8, ngang=4)
hoan_tat(k, .9)


def o_hang(i):
    return -1.05 + (i % 4) * .7, -.33 if i < 4 else .34


k = Khoi("hang-ca")  # mẹt cá ướp đá vụn, hai chậu nhôm cá sống
def con_ca(k, L, c, bung, lung):
    """Con cá: thân dẹt loft tám cạnh, lưng sẫm bụng bạc, mang, vây, đuôi chẻ."""
    Z = [(.5, .012, .016), (.42, .05, .07), (.27, .085, .125), (.05, .095, .15), (-.2, .06, .1), (-.36, .025, .045)]
    V, C = [], []
    for z, rx, ry in Z:
        for i in range(8):
            a = i * TAU / 8
            V.append((math.sin(a) * rx * L, math.cos(a) * ry * L, z * L))
            C.append(tron(tron(c, lung, max(0, math.cos(a))), bung, max(0, -math.cos(a)) ** .6) * (.82 if z == .27 else 1))
    k.them(V, [[j * 8 + i, j * 8 + (i + 1) % 8, j * 8 + 8 + (i + 1) % 8, j * 8 + 8 + i] for j in range(5) for i in range(8)] + [list(range(8))[::-1]], np.array(C))
    vay = [(0, .04, -.34), (0, .17, -.52), (0, .02, -.45), (0, -.15, -.52), (0, -.04, -.34), (0, .14, .12), (0, .21, .0), (0, .1, -.2), (0, -.12, .02), (0, -.17, -.1), (0, -.09, -.16)]
    k.them(np.array(vay) * L, [[0, 1, 2], [2, 3, 4], [0, 2, 4], [5, 6, 7], [8, 10, 9]], lung).them(np.array(vay) * L + (.0008, 0, 0), [[1, 0, 2], [3, 2, 4], [2, 0, 4], [6, 5, 7], [10, 8, 9]], lung)
    with k.chi("gan"):
        for s in (1, -1):
            for r, e, m in ((.02, .058, "#cfc8b4"), (.012, .061, "#14110f")):
                k.them([(s * e * L, (.022 + r * math.cos(b)) * L, (.385 + r * math.sin(b)) * L) for b in np.arange(6) * TAU / 6], [list(range(6))[::s]], m)
CA = (("#a3b0b3", "#dfe1da", "#5c6d73"), ("#b0695c", "#dcc8b8", "#8a4038"), ("#8c9484", "#d6cfb2", "#50594c"), ("#aeb8be", "#e3e4e0", "#6a7f90"))
for i in range(8):
    x, z = o_hang(i)
    ro(k, x, .82, z, .3, .1)
    with k.chat("nuoc"):  # đá vụn lổn nhổn
        luoi_tron(k, lambda j, q: ("#c9d6da", "#b3c3c9", "#dde5e6")[(q * 3 + j * 5) % 3], [(.885, .272), (.915, .22), (.905, .16), (.922, .09), (.915, .001)], 14, (x, z), lambda j, a: 1 + .05 * math.sin(a * 9 + j * 4))
    with k.chi("gan"):
        with k.chat("son"):
            c = CA[(i * 3 + i // 4) % 4]
            for j in range(3 + i % 2):
                with k.tai(x + (j - 1 - .5 * (i % 2)) * .125, .942 + .008 * (j % 2), z + .015 * (j % 2), ry=(j - 1) * .1 + .12 * (-1) ** i, rz=1.28 if j % 2 else 1.4):
                    con_ca(k, .44 + .03 * ((i + j) % 3), *c)
    dong_xa(k, tron(c[0], c[1], .3), x, .92, z, .24, .06)
for x in (-1.9, 1.9):
    with k.chat("kim-loai", co=.5):
        k.tien("#a9aeb0", [(0, .33), (.02, .35), (.4, .415), (.445, .43), (.455, .445), (.445, .45), (.435, .435), (.4, .4), (.03, .335)], 24, tam=(x, .3), dau=False)
    with k.chat("nuoc"):
        k.tru("#4d6263", x, .375, .3, .398, .398, .012, 20)
    with k.chat("son"):
        for j in range(4):
            a = j * 1.7 + x
            with k.tai(x + math.cos(a) * .2, .368, .3 + math.sin(a) * .2, ry=-a + .4):
                con_ca(k, .34, "#5a5f50", "#8f8a70", "#2c3028")
hoan_tat(k, .5, xa=900)
k = Khoi("hang-rau")  # rổ rau củ: cải bó, cà chua, cà tím, cà rốt
def khoi_qua(k, c, x, y, z, r, cao=1.0, mui=0, n=9, cuong="#5f7a38", goc=None, lom=.0):
    """Một quả thấp cạnh: thân tròn hơi có múi, núm lõm có cuống."""
    A = [(-.75, .66), (-.1, 1.0), (.5, .86), (.9, .42), (.86 - lom, .06)]  # đáy khuất trong rổ, để hở
    s = rng_uv.uniform(.86, 1.1)
    with k.tai(x, y, z, ry=rng_uv.uniform(0, 6), rx=rng_uv.uniform(-.3, .3), rz=rng_uv.uniform(-.3, .3)):
        luoi_tron(k, lambda j, i: mau(cuong) if j == 4 else mau(c) * s * (.86 + .05 * j), [(a * r * cao, b * r) for a, b in A], n, gon=lambda j, a: 1 + mui * math.cos(a * 5), mem=True)
def xep(n, R, lop):
    """Chỗ đặt các quả trong rổ: vòng ngoài dưới, chồng dần lên giữa."""
    P = []
    for y, m, q in lop:
        P += [(math.cos(j * TAU / m + y * 9) * q * R, y, math.sin(j * TAU / m + y * 9) * q * R) for j in range(m)]
    return P[:n]
for i in range(8):
    x, z = o_hang(i)
    ro(k, x, .82, z, .3, .16)
    lo = (i + i // 4 * 2) % 4
    dong_xa(k, ("#6f8c42", "#a83224", "#4f3358", "#b85f24")[lo], x, .95, z, .25, (.12, .24, .17, .1)[lo])
    with k.chi("gan"):
        if lo == 0:  # cải xanh buộc bó nằm nghiêng
            with k.chat("la-xanh", co=.6):
                for j in range(4):
                    g0 = np.array((x - .15 + j * .1, .97 + .012 * (j % 2), z + .13))
                    for m in range(8):
                        b = m * 2.4
                        d = np.array((math.cos(b) * .32, .38 + .3 * math.sin(b), -1))
                        k.ong("#c9cf9e", [g0 + (math.cos(b) * .02, math.sin(b) * .02, .06), g0 + (math.cos(b) * .03, .015 + math.sin(b) * .025, -.05)], [.011, .008], 4, c2="#9fb468")
                        k.la(mau("#42682c") * rng_uv.uniform(.85, 1.15), g0 + (math.cos(b) * .025, .012 + math.sin(b) * .02, -.04), d, .25, .12, "#7f9c48", .35, dot=3)
            with k.chat("go-tron"):
                for j in range(4):
                    k.vanh("#b59a5c", x - .15 + j * .1, .982, z + .125, .036, .006, rx=math.pi / 2, canh=10, ngang=4)
        elif lo == 3:  # cà rốt còn cuống
            with k.chat("son"):
                for j in range(13):
                    a = (j % 7 - 3) * .068
                    y = .955 + (j // 7) * .05
                    q = rng_uv.uniform(-.03, .03)
                    k.ong(mau("#b85f24") * rng_uv.uniform(.85, 1.1), [(x + a, y, z + .13), (x + a, y + .008, z + .1), (x + a + q, y, z - .03), (x + a + q * 2, y - .01, z - .17)], [.012, .03, .023, .003], 5)
                    k.ong("#6b8440", [(x + a, y, z + .125), (x + a - q, y + .035, z + .2)], [.008, .004], 4)
        else:
            with k.chat("son"):
                for p in xep(12, 1, ((.985, 8, .19), (1.06, 4, .095), (1.115, 1, 0))):
                    if lo == 1:
                        khoi_qua(k, "#a83224", x + p[0], p[1], z + p[2], .072, .82, .03, 9, lom=.12)
                    else:  # cà tím dài nằm
                        with k.tai(x + p[0] * .8, p[1] - .02, z + p[2] * .8, ry=p[0] * 7 + .8):
                            k.ong(mau("#3f2745") * rng_uv.uniform(.8, 1.2), [(-.12, .008, 0), (-.08, 0, 0), (.02, .0, .008), (.09, .01, .01), (.105, .012, .01)], [.012, .04, .034, .024, .012], 8)
                            k.ong("#66763c", [(.085, .01, .01), (.108, .013, .01), (.14, .03, .01)], [.028, .012, .007], 6)
hoan_tat(k, .5, xa=900)
k = Khoi("hang-qua")  # rổ trái cây: cam sành, táo, ổi, quýt; dưa hấu vằn ở giữa
QUA = (("#c2752a", 1.0 * .93, 0, "#56672e"), ("#9c3428", .92, .03, "#5a4228"), ("#93a152", 1.05, .03, "#5a5a30"), ("#cc6a26", .78, .02, "#56672e"))
for i in range(8):
    x, z = o_hang(i)
    ro(k, x, .82, z, .3, .14)
    c, cao, mui, cu = QUA[(i + i // 4) % 4]
    with k.chi("gan"):
        with k.chat("son"):
            for p in xep(14, 1, ((.985, 8, .195), (1.075, 4, .1), (1.15, 1, 0))):
                khoi_qua(k, c, x + p[0], p[1], z + p[2], .076, cao, mui, 8, cu, lom=.08)
    dong_xa(k, c, x, .94, z, .27, .3)
    with k.chat("la-xanh"), k.chi("gan"):
        for j in range(3):
            a = j * 2.2 + i
            k.la("#3f5f2a", (x + math.cos(a) * .1, 1.12, z + math.sin(a) * .1), (math.cos(a), .25, math.sin(a)), .1, .045, "#6f8a44", .5, dot=2)
with k.chat("son"):
    for i in range(2):  # dưa hấu: sọc xanh đậm răng cưa
        soc = lambda j, q: ("#2c4a24", "#7a9250", "#35552a")[(0 if (q // 2) % 2 else 1)]
        A = [(math.sin(t) * .14, max(.004, math.cos(t) * .15)) for t in np.linspace(-1.55, 1.55, 11)]
        with k.tai(-.35 + i * .7, .985, 0, rz=.5, ry=i):
            luoi_tron(k, soc, A, 28, gon=lambda j, a: 1 + .004 * math.sin(j * 3 + a * 9))
            k.ong("#7a7040", [(0, .135, 0), (.02, .175, .01)], [.009, .005], 5)
hoan_tat(k, .5, xa=900)
k = Khoi("hang-hoa")  # xô tôn cắm hoa: hồng, cúc vàng, cúc trắng, lay ơn đỏ; hoa đơm bằng lớp cánh
def bong_hoa(k, p, truc, c, c2, r, n, lop, nhi):
    """Bông nhiều lớp cánh khum quay theo trục cuống; nhị là chóp thấp năm cạnh."""
    t = truc / np.linalg.norm(truc)
    e1 = np.cross(t, (0, 0, 1.0)); e1 /= np.linalg.norm(e1); e2 = np.cross(t, e1)
    for l in range(lop):
        q, e = 1 - l * .27, .12 + .3 * l
        for m in range(n):
            b = (m + .5 * l) * TAU / n
            u = e1 * math.cos(b) + e2 * math.sin(b); w = np.cross(t, u) * r * q * 3.1 / n
            P = [p + u * r * .05, p + (u * .72 + t * e * .8) * r * q - w, p + (u + t * (e - .05)) * r * q, p + (u * .72 + t * e * .8) * r * q + w]
            k.them(P, [[0, 1, 2, 3]], np.array([mau(c), tron(c, c2, .7), mau(c2), tron(c, c2, .7)]) * (1 - .1 * (m % 2)), [t + u * .4] * 4)
    k.them([p + t * r * .3] + [p + (e1 * math.cos(b) + e2 * math.sin(b)) * r * .26 + t * r * .12 for b in np.arange(5) * TAU / 5], [[0, a + 1, (a + 1) % 5 + 1] for a in range(5)], nhi, [t] * 6)
HOA_CHO = (("#8f3450", "#c77a92", .066, 6, 4, "#8f3450"), ("#a87414", "#d9ab38", .07, 11, 3, "#7a4f1a"), ("#7d1f1c", "#b23a2c", .066, 6, 4, "#6b1a18"), ("#c9c6b4", "#ece8dc", .07, 11, 2, "#b58a28"))
for i in range(8):
    x, z = o_hang(i)
    with k.chat("kim-loai", co=.5):
        k.tien("#8f979a", [(.82, .11), (.825, .116), (.92, .13), (.93, .136), (.94, .132), (1.06, .152), (1.07, .162), (1.08, .16), (1.075, .15), (1.0, .14)], 16, tam=(x, z), dau=False)
        k.tru("#2f3a30", x, 1.02, z, .143, .143, .004, 12)
    h_ = HOA_CHO[(i + i // 4) % 4]
    with k.chi("gan"):
        with k.chat("la-xanh", co=.6):
            for j in range(13):
                a, R = j * 2.39996, .055 * math.sqrt(j)
                p = np.array([x + math.cos(a) * R * 1.45, 1.43 - R * .75 + .03 * math.sin(j * 5), z + math.sin(a) * R * 1.45])
                k.ong("#4a6430", [(x + math.cos(a) * R * .4, 1.0, z + math.sin(a) * R * .4), p], [.006, .004], 3)
                bong_hoa(k, p, np.array((math.cos(a) * R * 5, 1, math.sin(a) * R * 5 + .25)), *h_)
                for q in (.35, .62):  # lá trên cuống
                    g0 = np.array((x + math.cos(a) * R * (.4 + 1.05 * q), 1.0 + (p[1] - 1.0) * q, z + math.sin(a) * R * (.4 + 1.05 * q)))
                    k.la(mau("#3d5c2a") * rng_uv.uniform(.8, 1.15), g0, (math.cos(a + q * 5), .8, math.sin(a + q * 5)), .17, .065, "#71894a", .4, dot=2)
    dong_xa(k, "#4a6430", x, 1.05, z, .16, .22)
    with k.chi("xa"), k.chat("son"):
        for j in range(9):
            a, R = j * 2.39996, .09 * math.sqrt(j)
            p = np.array((x + math.cos(a) * R, 1.45 - R * .5, z + math.sin(a) * R))
            k.them([p + (.085, 0, 0), p + (0, 0, -.085), p - (.085, 0, 0), p + (0, 0, .085), p + (0, .05, 0)], [[a_, (a_ + 1) % 4, 4] for a_ in range(4)], h_[1])
hoan_tat(k, .4, .45, xa=1300)

# ===== TẾT =====
k = Khoi("bep-nau")  # nồi bánh chưng: nồi tôn ám khói kê gạch, củi cháy dở, bánh nổi trong nước sôi
rg = np.random.default_rng(5)
with k.chat("dat-nung", co=.8):
    for i in range(3):
        a = i * TAU / 3 + .5
        with k.tai(math.sin(a) * .62, 0, math.cos(a) * .62, ry=a):
            for r in range(5):
                for s in ((-1, 1) if r % 2 == 0 else (0,)):
                    w = (.215, .095, .36) if s else (.42, .095, .2)
                    for zz in ((0,) if s else (-.095, .095)):
                        k.hop(tron("#8f4f38", "#4a3630", .15 + .12 * r + rg.uniform(0, .2)), s * .112 + rg.uniform(-.008, .008), .048 + r * .097, zz + rg.uniform(-.01, .01), w[0], w[1], w[2] if s else .18, ry=rg.uniform(-.04, .04), vat=.007)
with k.chat("kim-loai", co=.9):
    P = [(.48, .02), (.482, .56), (.5, .64), (.55, .71), (.62, .745), (.9, .775), (1.33, .795), (1.35, .81), (1.37, .8), (1.42, .81), (1.445, .85), (1.46, .87), (1.47, .862), (1.455, .83), (1.41, .782), (1.3, .775)]
    k.tien("#6f6d6a", P, 34, dau=False)
    v = k.V[-1]
    k.C[-1] = k.C[-1] * (loang(v, .3, .22) * np.interp(v[:, 1], [.48, .75, 1.15, 1.45], [.05, .07, .4, .9]))[:, None]  # muội than bám dày ở đáy
    for s in (1, -1):
        k.ong("#5a5856", [(s * .79, 1.27, -.14), (s * .87, 1.24, -.13), (s * .9, 1.13, -.09), (s * .9, 1.11, 0), (s * .9, 1.13, .09), (s * .87, 1.24, .13), (s * .79, 1.27, .14)], .017, 7)
        for q in (-.14, .14):
            k.hop("#5a5856", s * .787, 1.27, q, .02, .1, .07, vat=.004)
with k.chat("nuoc"):
    luoi_tron(k, lambda j, i: ("#4f5a34", "#5c6640")[(i + j) % 2], [(1.375, .782), (1.38, .55), (1.375, .3), (1.382, .001)], 26)
with k.chat("la-xanh", co=.5):
    for i in range(5):
        a, R = i * 1.35, .46 if i else .05
        with k.tai(math.sin(a) * R, 1.375 + .012 * (i % 2), math.cos(a) * R, ry=a * 1.7, rx=.07 * (i % 3 - 1), rz=.06 * (i % 2)):
            k.hop("#4a5a2a", 0, 0, 0, .36, .13, .36, vat=.018, lech=.12)
            with k.chat("go-tron"):
                for q in (-.075, .075):
                    k.hop("#a8955c", q, 0, 0, .014, .138, .366, vat=.003).hop("#a8955c", 0, 0, q, .366, .138, .014, vat=.003)
with k.chat("vo-cay", co=.6):
    for i in range(7):  # củi chụm, đầu trong cháy than
        a = i * TAU / 7 + .2
        d, y1 = rg.uniform(.92, 1.03), rg.uniform(.09, .16)
        P = np.array([(math.sin(a) * q, .17 + (y1 - .17) * q, math.cos(a) * q) for q in (.12, .34, .42, .7, d)])
        P[2:4] += rg.normal(0, .015, (2, 3))
        r = rg.uniform(.05, .072)
        k.ong("#6b5440", P, [r * .7, r * .92, r, r * 1.02, r * .95], 9, c2="#8a7258")
        v = k.V[-1]; q = np.clip((np.hypot(v[:, 0], v[:, 2]) - .3) / .2, 0, 1)[:, None]
        k.C[-1] = mau("#1d1a18") * (1 - q) + k.C[-1] * q
        with k.chat("go-tron"):
            k.ong("#a88a60", [P[-1] - (0, 0, 0), P[-1] + (P[-1] - P[-2]) * .01], r * .85, 9)
with k.chat("hat"):  # tro và than hồng
    luoi_tron(k, lambda j, i: "#8f8a82" if j else "#a59c8e", [(.002, .72), (.035, .5), (.06, .25), (.065, .001)], 18, gon=lambda j, a: 1 + .1 * math.sin(a * 4 + 1) + .05 * math.sin(a * 9))
with k.chat("son"):
    for i in range(12):
        a, R = i * 2.4, .1 * math.sqrt(i)
        k.cau(("#d2571a", "#2a211d", "#a83a14")[i % 3], math.cos(a) * R, .075, math.sin(a) * R, .05, .032, .042, 1)
hoan_tat(k)

k = Khoi("ban-goi")  # bàn gói bánh chưng: ván mộc, rổ gạo nếp, đậu xanh, lá dong, lạt giang, bánh đang gói
with k.chat("go", co=1.1, huong="x"):
    for i in range(5):
        k.hop(("#8f6f4c", "#9c7b55", "#866746")[i * 2 % 3], .003 * (i % 2), .885, -.468 + i * .234, 2.35 - .012 * (i % 2), .05, .23, lech=.06, chia=.5, vat=.006)
with k.chat("go-tron", co=.8):
    for x in (-1, 1):
        for z in (-.45, .45):
            k.hop("#75583b", x, .43, z, .085, .86, .085, vat=.008)
        k.hop("#75583b", x, .81, 0, .05, .1, .85, vat=.006).hop("#75583b", x, .25, 0, .05, .06, .85, vat=.006)
    for z in (-.45, .45):
        k.hop("#75583b", 0, .81, z, 1.95, .1, .035, vat=.006)
    k.hop("#75583b", 0, .25, 0, 1.98, .06, .045, vat=.006)
for x, c, c2 in ((-.85, "#d9d3c0", "#c8c0aa"), (.85, "#c4a044", "#ae8a36")):
    ro(k, x, .91, .3, .25, .13)
    with k.chat("hat", co=.3):  # gạo, đậu vun ngọn
        luoi_tron(k, lambda j, i: (c, c2)[(i + j) % 2], [(1.01, .232), (1.035, .2), (1.065, .13), (1.082, .06), (1.086, .001)], 20, (x, .3), lambda j, a: 1 + .03 * math.sin(a * 5 + j))
with k.chat("la-xanh", co=.6):
    for i in range(9):  # xếp lá dong
        k.la(mau("#33522a") * rng_uv.uniform(.85, 1.15), (.42 + .02 * (i % 3), .917 + i * .006, -.33 + .012 * (i % 4)), (1, .01, .035 * (i % 5 - 2)), .68, .26, "#5d7a42", .02, dot=5)
    # bánh gói dở: lá trải chéo, nhân gạo đậu, khuôn gỗ
    for a in range(4):
        k.la("#3b5c2e", (-.08, .915 + a * .003, .12), (math.cos(a * TAU / 4 + .3), .06, math.sin(a * TAU / 4 + .3)), .34, .2, "#6a8648", -.05, dot=4)
    k.hop("#40602e", -.62, .985, -.3, .25, .12, .25, vat=.014, ry=.2).hop("#4a6834", -.33, .985, -.32, .25, .12, .25, vat=.014, ry=-.1)
with k.chat("go-tron", co=.4):
    for s in (1, -1):
        k.hop("#a5875a", -.08 + s * .11, .955, .12, .014, .07, .234, vat=.002).hop("#a5875a", -.08, .955, .12 + s * .11, .234, .07, .014, vat=.002)
    for x, z, ry in ((-.62, -.3, .2), (-.33, -.32, -.1)):
        with k.tai(x, .985, z, ry=ry):
            for q in (-.05, .05):
                k.hop("#bda873", q, 0, 0, .009, .126, .256, vat=.002).hop("#bda873", 0, 0, q, .256, .126, .009, vat=.002)
    for i in range(14):  # bó lạt
        q = i * .009
        k.ong("#bda873", [(.06 + q, .915 + .003 * (i % 3), -.48), (.07 + q + .01 * math.sin(i * 3), .92 + .006 * (i % 2), -.25), (.05 + q * 1.3 + .02 * math.sin(i * 2), .914, .0)], .003, 3)
with k.chat("hat", co=.3):
    k.hop("#d3cdb8", -.08, .945, .12, .2, .05, .2, vat=.01).cau("#bd9a42", -.08, .972, .12, .06, .018, .06, 1)
hoan_tat(k)

k = Khoi("banh-chung")  # bánh chưng luộc rồi: lá dong xanh úa, mép lá gấp chồng, lạt giang mỏng xoắn mối
def goi(u, v, w):  # khối vuông hơi phồng giữa mặt, thắt chỗ lạt
    return np.array((u, v, w))
with k.chat("la-xanh", co=.55):
    M = 9
    G = np.linspace(-1, 1, M)
    q_ = lambda a: 1 - .035 * (abs(abs(a) - .43) < .1)
    for ten_, f in (("tren", lambda a, b: (a * .2, .092 * (1 - .05 * (a * a + b * b)) * q_(a) * q_(b) + .006, -b * .2)), ("duoi", lambda a, b: (a * .2, -.094, b * .2)),
                    ("truoc", lambda a, b: (a * .2, b * .094, .206 * q_(a) - .008 * b * b)), ("sau", lambda a, b: (-a * .2, b * .094, -.206 * q_(a) + .008 * b * b)),
                    ("phai", lambda a, b: (.206 * q_(a) - .008 * b * b, b * .094, -a * .2)), ("trai", lambda a, b: (-.206 * q_(a) + .008 * b * b, b * .094, a * .2))):
        V = np.array([f(a, b) for b in G for a in G])
        C = np.array([tron("#4c5c2a", "#6f7636", .5 + .5 * math.sin(a * 9 + b * 5 + len(ten_))) * (.85 + .15 * (abs(a) < .9)) for b in G for a in G]) * loang(V, .07, .14)[:, None]
        k.them(V, [[j * M + i, j * M + i + 1, j * M + M + i + 1, j * M + M + i] for j in range(M - 1) for i in range(M - 1)], C)
    # hai mép lá gấp chồng trên mặt, tai lá gấp ở hông
    for s, c in ((1, "#5a6a30"), (-1, "#46562a")):
        P = [(-.196, .0955, s * .19), (.196, .0955, s * .19), (.19, .1045, -s * .02), (.02, .106, -s * .035), (-.19, .1045, -s * .015)]
        k.them(P, [[0, 1, 2, 3, 4][::s]], c)
with k.chat("go-tron", co=.3):
    for s in (-.087, .087):
        k.hop("#b3a066", s, .002, 0, .011, .207, .416, vat=.002).hop("#a8945a", 0, .003, s, .416, .209, .011, vat=.002)
    for x, z in ((-.087, .087), (.087, -.087)):  # mối xoắn giắt
        k.ong("#b3a066", [(x, .108, z), (x + .015, .118, z + .012), (x + .045, .114, z + .02), (x + .085, .11, z + .015)], [.006, .006, .004, .003], 5)
    k.ong("#b3a066", [(-.05, .106, .03), (-.045, .135, .03), (0, .156, .03), (.045, .135, .03), (.05, .106, .03)], .0045, 5)
hoan_tat(k, .2, dat=False)

k = Khoi("dong-cui")  # đống gỗ khúc: vỏ sần, đầu cưa có vòng năm và vết nứt toả
rg = np.random.default_rng(8)
for r in range(4):
    for i in range(5 - r):
        x, y = (i - (4 - r) / 2) * .31, .15 + r * .262
        n, R, L, pha = 13, rg.uniform(.138, .153), rg.uniform(.71, .75), rg.uniform(0, 6)
        q = rg.uniform(-.02, .02, (4, 2)); q[1:3] *= .6
        c = tron("#5d4a39", "#82705a", rg.uniform(0, 1))
        V, C = [], []
        for j, t in enumerate((-1, -.35, .4, 1)):
            for m in range(n):
                a = m * TAU / n + pha
                b = R * (1 + .045 * math.sin(a * 2 + pha + t) + .05 * math.sin(m * 2.3 + j * 1.7))
                V.append((x + q[j, 0] + math.cos(a) * b, y + q[j, 1] * .5 + math.sin(a) * b, t * L))
                C.append(c * rg.uniform(.78, 1.15) * (.8 + .25 * max(0, math.sin(a))))
        with k.chat("vo-cay", co=.7):
            k.them(V, [[j * n + m, j * n + (m + 1) % n, j * n + n + (m + 1) % n, j * n + n + m] for j in range(3) for m in range(n)], np.array(C))
            if (r * 3 + i) % 4 == 1:  # mấu cành
                z0 = rg.uniform(-.4, .4)
                k.ong("#6b5846", [(x, y + R * .7, z0), (x + .03, y + R * 1.12, z0 + .02)], [.04, .03], 6)
        with k.chat("dat-nung", co=.5):
            V = np.array(V)
            for s, o in ((-1, 0), (1, 3 * n)):
                P = V[o:o + n]; g0 = P.mean(0)
                W, D = [], []
                for e, mv in ((1, "#4a3828"), (.9, "#c2a478"), (.64, "#a07c50"), (.56, "#bd9c6c"), (.3, "#94703f")):
                    for m in range(n):
                        W.append(g0 + (P[m] - g0) * e + (0, 0, s * .004 * (e < 1)))
                        D.append(mau(mv) * (.78 if m == (r + i) * 3 % n and e < .95 else 1) * rg.uniform(.93, 1.05))
                W.append(g0 + (0, 0, s * .005)); D.append(mau("#7d5f3c"))
                f = [[j * n + m, j * n + (m + 1) % n, j * n + n + (m + 1) % n, j * n + n + m][::s] for j in range(4) for m in range(n)] + [[4 * n + m, 4 * n + (m + 1) % n, 5 * n][::s] for m in range(n)]
                with k.chi("gan"):
                    k.them(W, f, np.array(D))
                with k.chi("xa"):
                    k.them(P + (0, 0, s * .012), [list(range(n))[::s]], "#b0905f")
hoan_tat(k, xa=750)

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

k = Khoi("sap-vai")  # sạp vải: khung tre, súc vải cuộn lõi giấy, vải treo có nếp, chồng vải gấp
with k.chat("go-tron", co=.8):
    for x in (-1.2, 1.2):
        for z in (-.6, .6):
            y = 2.24 + (z < 0) * .19
            k.ong("#a3965c", [(x, 0, z), (x + .008, y / 2, z), (x, y, z)], [.044, .042, .038], 9)
            with k.chi("gan"):
                for q in np.arange(.28, y, .37):
                    k.vanh("#7f7444", x + .004, q, z, .043, .006, canh=10, ngang=4)
        k.ong("#968a55", [(x, 2.46, -.9), (x, 2.24, .92)], .026, 7).ong("#968a55", [(x, .74, -.62), (x, .74, .62)], .03, 7)
    for y, z in ((2.41, -.6), (2.28, .6), (.74, .52), (.74, -.52)):
        k.ong("#968a55", [(-1.32, y, z), (1.32, y, z)], .028, 7)
    k.ong("#7d6a42", [(-1.2, 2.32, -.6), (1.2, 2.32, -.6)], .016, 6)
with k.chat("go", co=1, huong="x"):
    for i in range(5):
        k.hop(("#8a6a48", "#94754f", "#7d6040")[i % 3], 0, .797, -.4 + i * .2, 2.5, .03, .19, vat=.005, chia=.6, lech=.07)
cao_ = lambda x, t: 2.62 - .28 * t - .05 * math.sin(math.pi * t) - .04 * math.sin(math.pi * (x + 1.25) / 1.25) ** 2 * math.sin(math.pi * t) + .008 * math.sin(x * 6 + t * 8)
for i in range(6):
    bat(k, ("#3f6462", "#cfc6b0")[i % 2], -1.5 + i * .5, -1.0 + i * .5, cao_, -.95, .95, 5, 7, rua=.14)
VAI = ("#8f2c33", "#2c4a72", "#5a4468", "#b58f3c", "#3f7a5c", "#a0586a")
with k.chat("vai", co=.5):
    for i, c in enumerate(VAI):  # súc vải: cuộn xoắn ốc, mép vải thò ra trước
        x, y, R = -.95 + i * .38, .935, .118
        T = np.linspace(0, TAU * 1.12, 20)
        V = [(x + math.cos(-t + .9) * R * (1 + .014 * t), y + math.sin(-t + .9) * R * (1 + .014 * t), z) for t in T for z in (-.42, .42)]
        F = [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(19)]
        hv = np.array([mau(c) * (.92 + .1 * math.sin(t * 3)) for t in T for _ in (0, 1)])
        k.them(V, F, hv)
        for s in (1, -1):
            for r0, r1, m in ((1, .72, .8), (.72, .46, 1.0), (.46, .28, .75)):
                P = [(x + math.cos(a) * R * r, y + math.sin(a) * R * r, s * (.42 - .012 * (1 - r))) for r in (r0, r1) for a in np.arange(16) * TAU / 16]
                k.them(P, [[j, (j + 1) % 16, 16 + (j + 1) % 16, 16 + j][::s] for j in range(16)], mau(c) * m)
    for i, c in enumerate(("#8f2c33", "#c9b98f", "#5a4468", "#2c4a72")):  # vải treo gấp nếp sâu
        x = -.9 + i * .6
        U, T = np.linspace(-1, 1, 22), np.linspace(0, 1, 6)
        V = np.array([(x + u * (.2 + .012 * math.sin(t * 5 + i)), 2.335 - t * (.93 + .02 * math.sin(u * 4)), -.6 + .018 + (.012 + .026 * t) * math.sin(u * 13 + i + t * .8)) for t in T for u in U])
        C = np.array([mau(c) * (1 + .16 * math.sin(u * 13 + i + t * .8)) * (.7 if .86 < t < .99 else 1) for t in T for u in U])
        F = [[a * 22 + j, a * 22 + 22 + j, a * 22 + 23 + j, a * 22 + j + 1] for a in range(5) for j in range(21)]
        k.them(V, F, C).them(V - (0, 0, .004), [f[::-1] for f in F], C * .85)
        k.ong(mau(c) * .95, [(x - .2, 2.325, -.6), (x + .2, 2.325, -.6)], .024, 7)
with k.chat("go-tron"):
    for i in range(6):
        for s in (1, -1):
            k.ong("#a8916a", [(-.95 + i * .38, .935, s * .40), (-.95 + i * .38, .935, s * .435)], .033, 10)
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
meo_muop(k, tg=1650)
gian(k, 1.08, 1.04)
hoan_tat(k, .3, .45)

k = Khoi("ga")
k.mau_san = {"long": "#b9854c"}
long_thua(lambda: gia_cam(k, "ga", tg=1050))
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
    long_thua(lambda: gia_cam(k, "trong", o="goc", y=.305, nen="#8a3a1c", c_canh=("#94401d", "#1d3a34"), c_co=("#c9702a", "#e0a648"), mo_mau="#b08a4a", tg=730))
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
for i in range(2):  # mây tích: nhiều cụm bông nhỏ dần chồng lên nhau, chân mây mỏng ngả xanh, đỉnh sáng
    k = Khoi(f"may-{i + 1}")
    ds, r_ = [], np.random.default_rng(20 + i)
    for j in range(9):
        a = j * 2.39996
        R = .95 * math.sqrt(j)
        h = 1.35 - R * .28
        p = np.array((math.cos(a) * R * (1.5, 1.2)[i], h * .42, math.sin(a) * R * .8))
        ds.append((tuple(p), (h * .95, h * (.62, .7)[i], h * .8), 0, "#ffffff"))
        for q in range(15):  # búi vừa phủ lưng, mỗi búi đội vài búi con
            b, e = q * 2.4 + j, -.05 + 1.4 * (q + .5) / 15
            d = np.array((math.cos(b) * math.cos(e) * h * .92, math.sin(e) * h * .66, math.sin(b) * math.cos(e) * h * .76))
            g = h * r_.uniform(.24, .4)
            ds.append((tuple(p + d), (g, g * .85, g), 0, "#ffffff"))
            for _ in range(2):
                n = d / np.linalg.norm(d) + r_.normal(0, .55, 3)
                n = n / np.linalg.norm(n) * g * .75
                ds.append((tuple(p + d + (n[0], abs(n[1]) * .9, n[2])), (g * .55, g * .5, g * .55), 0, "#ffffff"))
    with k.chat("phang"):
        k.nan(ds, .085, 2, .23)
    V, bat0 = k.V[-1], sum(len(v) for v in k.V[:-1])
    V[:, 1] = np.where(V[:, 1] < .05, .05 + (V[:, 1] - .05) * (.55, .8)[i], V[:, 1])
    F = [[q - bat0 for q in f] for f in k.F]
    A = np.array([(f[a], f[(a + 1) % len(f)]) for f in F for a in range(len(f))])
    so = np.maximum(np.bincount(A[:, 0], minlength=len(V)), 1)[:, None]
    for _ in range(2):  # là phẳng gai do rút lưới, cho búi mây tròn mềm
        T = np.zeros_like(V); np.add.at(T, A[:, 0], V[A[:, 1]]); V += (T / so - V) * .6
    N = phap_tuyen(V, F)
    # nắng xiên từ trên: mặt ngửa trắng ấm, mặt úp và chân mây xanh nhạt; khoảng chuyển rộng cho mềm
    sang = np.clip(.5 + .42 * N[:, 1] + .16 * N[:, 0] + .1 * N[:, 2], 0, 1) * .6 + np.clip((V[:, 1] + .15) / 1.5, 0, 1) * .4
    sang = (sang * sang * (3 - 2 * sang))[:, None]
    k.C[-1] = mau("#7c9fcb") * (1 - sang) + mau("#f3f5f7") * sang
    k.xong(ao=.35, dam=0, dat=False)
xuat("do-vat", 1.15)
