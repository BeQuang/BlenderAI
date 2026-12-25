"""Đồ cho các trò câu cá và trò chơi dân gian: cá, mực, tôm, cua, cần câu, quả còn, cột còn, niêu đất, giá treo niêu...

Chạy: python3 tro_choi.py  (hoặc blender -b -P tro_choi.py)
Cá dài khoảng 1 mét, đầu quay về phía trước, ô `mau` là phần được nhuộm màu trong game.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import con_vat
from con_vat import *

don_canh()
mac_dinh(nau="go-tron", be="tranh", xam="vay", do="son", trang="dat-nung")
DEN, TRE, TRE2, DO, VANG = "#1b1b22", "#b99a58", "#8d7238", "#a8323a", "#cfa544"
# truc=None: vân chiếu theo từng mặt, cho khối không có trục sống
_uv_goc = con_vat.uv_truc
con_vat.uv_truc = lambda V, truc: (None, 0) if truc is None else _uv_goc(V, truc)


def em(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def vay_tia(k, goc, ngon, c="#8f8f8f", c2="#d8d8d8", tia=9, day=.0025, ho=0.0, lom=0.0):
    """Vây có tia xương: màng mỏng giữa đường gốc và đường ngọn, mép răng cưa nhẹ. goc, ngon: danh sách điểm; lom: khuyết giữa."""
    n = tia * 2 + 1
    noi = lambda P: np.array([[np.interp(t, np.linspace(0, 1, len(P)), np.array(P, float)[:, i]) for i in range(3)] for t in np.linspace(0, 1, n)])
    A, B = noi(goc), noi(ngon)
    t = np.linspace(0, 1, n)
    B = B + (A - B) * (lom * np.sin(math.pi * t) + .05 * (np.arange(n) % 2))[:, None]
    hv = np.array([0, .35, .7, 1])
    V = np.concatenate([A + (B - A) * h for h in hv])
    N = np.cross(B[n // 2] - A[n // 2], A[-1] - A[0])
    N /= np.linalg.norm(N)
    go = np.where(np.arange(n) % 2 == 0, 1, .3)
    D = np.concatenate([np.outer(go * (1 - .8 * h) * day, N) for h in hv])
    C = tron(c, c2, np.repeat(hv, n)) * np.tile(np.where(np.arange(n) % 2 == 0, 1, .8), 4)[:, None]
    F = [[i * n + j, i * n + j + 1, i * n + n + j + 1, i * n + n + j] for i in range(3) for j in range(n - 1)]
    a = np.cross(V[F[0][1]] - V[F[0][0]], V[F[0][3]] - V[F[0][0]]) @ N > 0
    k.them(V + D, F if a else [f[::-1] for f in F], C)
    k.them(V - D, [f[::-1] for f in F] if a else F, C * .95)


def ca(ten, cao, day, mom=.06, duoi=.2, vi=.16, rau=False, soc=0, san="#8c9a94", loai="ro"):
    """Cá thật: thân thuôn dẹp bên, lưng sẫm bụng bạc, nắp mang, miệng, vây có tia. Tô bằng xám để game nhuộm."""
    k = Khoi(ten)
    H = {"ro": [.27, .3, .62, .93, 1, .86, .6, .34, .1], "ngu": [.12, .16, .55, .92, 1, .9, .66, .38, .08], "tre": [.42, .5, .72, .92, 1, .98, .86, .62, .25]}[loai]
    W = {"ro": [.18, .22, .5, .85, 1, .95, .75, .45, .15], "ngu": [.14, .18, .52, .9, 1, .92, .7, .4, .1], "tre": [.16, .22, .42, .7, .9, 1.05, 1.12, .95, .4]}[loai]
    Z = [-.45, -.38, -.22, -.04, .12, .25, .36, .45, .51]
    than = loft([(cao * (.02 if z < .4 else -.08), z, day * w, cao * h, cao * h) for z, h, w in zip(Z, H, W)], 18)
    r_ = np.random.default_rng(len(ten))

    def to(V):
        x, y, z = np.abs(V[:, 0]), V[:, 1] / cao, V[:, 2]
        s = np.clip(.62 + .42 * em(.55, -.35, y + .06 * np.sin(z * 40)), 0, 1.02) - .22 * em(.55, .9, y)
        if soc:  # sọc dưa chạy dọc nửa dưới, lưng xanh đậm
            s = np.where(y > .15, .34 + .2 * em(.35, .1, y), s) - .3 * em(.55, .95, np.sin(y * 19)) * (y < 0) * (z < .25)
        if loai == "tre":
            s = .42 + .5 * em(-.35, -.8, y) + .08 * np.sin(z * 60 + y * 9) * (y > -.3)
        elif ten == "ca-tron":
            s = s - .16 * em(.3, .9, np.sin(z * 34 + np.sin(y * 3))) * (y > -.4) * (z < .3)
        s = s - .22 * np.exp(-((z - .3 + .25 * (y * cao) ** 2 * 40 * .1) / .008) ** 2) * (np.abs(y) < .7)
        return mau("#ffffff") * np.clip(s, .1, 1)[:, None] * loang(V, .12, .08, .04)[:, None]
    with k.o("mau"), k.chat("da-thu" if loai == "tre" else "vay", co=.12 if loai == "ro" else .07):
        hoa(k, [than], .0125, 2000, [(0, -.45), (0, 0), (0, .51)], to=to, muot=2,
            tao=[((day * .75, 0, .285), (.04, cao * .6, .014), -.007), ((day * .8, 0, .33), (.05, cao * .6, .04), .006), ((day * .4, -cao * .16, .46), (.04, .006, .05), -.009), ((day * .3, cao * .12, .475), .01, -.005)])
    with k.o("mau"), k.chat("da-nguoi"):
        e = cao * H[0]
        zd = -.44 - duoi * .62
        if loai == "tre":
            vay_tia(k, [(0, e, -.43), (0, -e, -.43)], [(0, e * 1.3, -.5), (0, e * 1.2, zd), (0, -e * 1.2, zd), (0, -e * 1.3, -.5)], tia=9)
            vay_tia(k, [(0, cao * .55, -.4), (0, cao * .95, .16)], [(0, cao * 1.05, -.46), (0, cao * 1.5, .1)], tia=14)
            vay_tia(k, [(0, -cao * .5, -.4), (0, -cao * .8, -.04)], [(0, -cao * 1.0, -.45), (0, -cao * 1.2, -.1)], tia=10)
        else:
            h = duoi * .82
            vay_tia(k, [(0, e, -.43), (0, -e, -.43)], [(0, h, zd), (0, -h, zd)], tia=11, lom=.62 if loai == "ngu" else .35)
            if loai == "ngu":
                vay_tia(k, [(0, cao * .97, .02), (0, cao * .97, .2)], [(0, cao * 1.05, -.04), (0, cao * 1.45, .1)], tia=7)
                vay_tia(k, [(0, cao * .8, -.12), (0, cao * .95, -.02)], [(0, cao * 1.55, -.22), (0, cao * 1.4, -.16)], tia=4)
                vay_tia(k, [(0, -cao * .8, -.12), (0, -cao * .9, -.02)], [(0, -cao * 1.45, -.22), (0, -cao * 1.3, -.16)], tia=4)
                for i in range(5):
                    for s in (1, -1):
                        z = -.2 - i * .045
                        hh = cao * float(np.interp(z, Z, H))
                        vay_tia(k, [(0, s * hh * .9, z), (0, s * hh * .9, z + .025)], [(0, s * (hh + .022), z - .02), (0, s * (hh + .02), z - .01)], tia=1)
            else:
                vay_tia(k, [(0, cao * .6, -.26), (0, cao * .97, .02), (0, cao * .93, .2)], [(0, cao * .95, -.36), (0, cao * 1.34, -.08), (0, cao * 1.3, .13)], tia=13)
                vay_tia(k, [(0, -cao * .6, -.24), (0, -cao * .88, -.06)], [(0, -cao * .95, -.34), (0, -cao * 1.3, -.16)], tia=7)
        for s in (1, -1):
            vay_tia(k, [(s * day * .92, -cao * .12, .235), (s * day * .85, -cao * .38, .22)], [(s * (day + vi * .55), -cao * .1, .24 - vi * .8), (s * (day + vi * .5), -cao * .55, .24 - vi * .75)], tia=6)
            vay_tia(k, [(s * day * .4, -cao * .88, .12), (s * day * .3, -cao * .9, .06)], [(s * (day * .5 + vi * .3), -cao * 1.05 - vi * .2, .02), (s * (day * .4 + vi * .1), -cao * 1.0 - vi * .15, -.04)], tia=4)
    x = day * float(np.interp(.385, Z, W)) * .84
    con_vat.mat(k, x, cao * .2, .385, .013 if loai == "tre" else .0155, huong=(1, .1, .2), con="#c2a24a", mi="#4a4a48", mi_day=.16, dai=1.15)
    if rau:
        with k.chat("cao-su"):
            for s in (1, -1):
                for y, l in ((-.02, .15), (-.045, .1), (.015, .12)):
                    k.ong("#3a3632", [(s * .035, y, .485), (s * (.05 + l * .6), y - .02, .49 + l * .4), (s * (.05 + l), y - .06, .47 + l * .3)], [.0055, .004, .001], 5)
    gian(k, 1.1, 1, {"ca-dai": (-.2, .19), "ca-thon": (-.23, .23)}.get(ten))
    k.mau_san = {"mau": san}
    k.xong(dam=0)


ca("ca-thon", .15, .085, san="#a9ada0")
ca("ca-tron", .27, .1, duoi=.22, vi=.2, san="#a8956a")
ca("ca-dai", .1, .08, duoi=.17, rau=True, san="#7d6f5a", loai="tre")
ca("ca-ngu", .2, .15, duoi=.3, vi=.2, soc=3, san="#8fa2b4", loai="ngu")

k = Khoi("muc")
r_ = np.random.default_rng(4)
dom = lambda V: mau("#ffffff") * (np.where(r_.random(len(V)) > .7, .6, .95) * loang(V, .15, .12))[:, None]
with k.o("mau"), k.chat("da-nguoi"):
    V, F = loft([(0, -.5, 0, .008, .008, .008), (0, -.42, 0, .045, .042, .042), (0, -.25, 0, .098, .09, .09), (0, -.02, 0, .125, .115, .115), (0, .12, 0, .125, .115, .115), (0, .165, 0, .118, .108, .108), (0, .168, 0, .08, .075, .075), (0, .2, 0, .078, .07, .07), (0, .26, 0, .098, .078, .078), (0, .32, 0, .075, .065, .065), (0, .36, 0, .03, .03, .03)], 22)
    k.them(V, F, dom(V))
    for s in (1, -1):
        P = [(0, -.49), (.13, -.44), (.27, -.3), (.24, -.19), (.09, -.08)]
        vay_tia(k, [(s * .01, -.49, -.02), (s * .07, -.3, -.04), (s * .1, -.09, -.04)], [(s * .06, -.5, -.02), (s * .3, -.3, -.02), (s * .13, -.05, -.04)], "#e8e8e8", "#bdbdbd", 10, .004)
    for i in range(8):  # tám tay có giác hút
        a = (i + .5) * TAU / 8
        P = noi_suy([(math.cos(a) * .045, .3, math.sin(a) * .045), (math.cos(a) * .085, .42, math.sin(a) * .085), (math.cos(a + .2) * .11, .54, math.sin(a + .2) * .11), (math.cos(a + .5) * .08, .62 + .04 * (i % 2), math.sin(a + .5) * .08)], 3)
        k.ong("#e2e2e2", P, np.linspace(.026, .003, len(P)), 7, c2="#bcbcbc")
        with k.chi("gan"):
            for j in range(1, 8):
                k.cau("#ffffff", *(P[j] * (.8, 1, .8)), .0075, muc=0)
    for s in (1, -1):  # hai xúc tu dài, đầu bè
        k.ong("#d6d6d6", [(s * .03, .3, .03), (s * .1, .45, .06), (s * .06, .57, .09), (s * .1, .64, .08), (s * .12, .68, .06)], [.011, .009, .009, .02, .004], 6)
con_vat.mat(k, .086, .258, .02, .024, huong=(1, .05, .3), con="#c7c0a4", mi="#5a5350", mi_day=.16, dai=1.1)
k.mau_san = {"mau": "#c08a7c"}
k.xong(dam=0)

k = Khoi("tom")
with k.o("mau"), k.chat("da-nguoi"):
    V, F = loft([(.035, .06, .03, .03, .04), (.03, .12, .062, .062, .066), (.02, .2, .076, .078, .08), (.012, .3, .068, .072, .07), (.0, .38, .04, .05, .045), (-.01, .42, .015, .02, .02)], 16)
    k.them(V, F, mau("#ffffff") * (.72 + .28 * em(.09, -.05, V[:, 1]))[:, None])
    k.ong("#cfcfcf", [(0, .075, .3), (0, .1, .42), (0, .125, .56)], [.016, .011, .001], 5, det=.6)
    for i in range(5):
        k.ong("#9a9a9a", [(0, .1 + i * .008, .32 + i * .042), (0, .122 + i * .006, .345 + i * .042)], [.006, .001], 4)
    for i in range(6):  # đốt bụng cong, vỏ sau lồng vỏ trước
        a, b = i * .3, (i + 1) * .3 + .1
        q = lambda t: (.0 + math.sin(t) * .115 - .0 * t, .1 - t * .24 + .012 * t * t)
        r = .072 - i * .0075
        (y0, z0), (y1, z1) = q(a), q(b)
        V, F = loft([(y0, z0 + .012, r * .9, r, r * .95), (y0 + (y1 - y0) * .4, z0 + (z1 - z0) * .4, r * 1.0, r * 1.08, r), (y1, z1, r * .98, r * 1.04, r * .95)], 14, 2)
        k.them(V, F, mau("#ffffff") * np.linspace(.95, .62, len(V))[:, None])
        for s in (1, -1):  # chân bơi
            k.la("#dcdcdc", (s * .035, (y0 + y1) / 2 - r * .8, (z0 + z1) / 2), (s * .25, -1, -.2), .075, .028, dot=1, cong=.1)
    for t in (-.75, -.35, 0, .35, .75):  # quạt đuôi
        k.la("#b9b9b9", (0, .112, -.36), (math.sin(t), .12, -math.cos(t)), .17, .06, "#e8e8e8", .1, dot=2)
    for s in (1, -1):
        k.ong("#c4c4c4", [(s * .05, -.03, .3), (s * .15, -.05, .38), (s * .19, .0, .47), (s * .165, .015, .56)], [.013, .012, .014, .018], 6)  # càng
        k.ong("#c4c4c4", [(s * .175, .02, .55), (s * .185, .03, .62), (s * .165, .035, .7)], [.017, .014, .002], 5); k.ong("#b0b0b0", [(s * .155, .015, .55), (s * .14, .015, .62), (s * .15, .02, .69)], [.012, .01, .002], 5)
        for i in range(4):
            z = .29 - i * .055
            k.ong("#d2d2d2", [(s * .045, -.045, z), (s * .13, -.05, z + .02), (s * .155, -.12, z), (s * .165, -.185, z + .02)], [.011, .009, .007, .002], 5)
with k.o("mau"), k.chat("cao-su"):
    for s in (1, -1):
        k.ong("#b98a7a", noi_suy([(s * .03, .04, .39), (s * .1, .2, .44), (s * .19, .33, .25), (s * .24, .35, -.05), (s * .26, .3, -.25)], 3), np.linspace(.0055, .0012, 13), 4)
with k.chat("men"):
    for s in (1, -1):
        k.ong("#5a4a40", [(s * .03, .055, .36), (s * .062, .075, .375)], [.009, .009], 5).cau("#0f0c0b", s * .068, .08, .378, .017, muc=2)
k.mau_san = {"mau": "#a8826a"}
k.xong(dam=0)

k = Khoi("cua")
A = np.linspace(0, TAU, 48, endpoint=False)
with k.o("mau"), k.chat("dat-nung", co=.25):
    rong = lambda a: (.335 * math.sin(a) * (1 + .03 * (math.sin(a * 17) > .3) * (math.cos(a) > .1)), .235 * math.cos(a) * (.88 if math.cos(a) < 0 else 1) + .015 * math.cos(3 * a) + .012 * (abs(math.sin(a * 9)) > .6) * (math.cos(a) > .25))
    V = []
    for t, y in ((0, .125), (.3, .12), (.6, .1), (.85, .06), (1, .012), (.96, -.02), (.75, -.07), (.4, -.1), (0, -.105)):
        for a in A:
            x, z = rong(a)
            V.append((x * t, y + .012 * (math.sin(x * 34) * math.cos(z * 30)) * (0 < t < .9) * (y > 0), z * t))
    V = np.array(V)
    F = [[i * 48 + j, i * 48 + 48 + j, i * 48 + 48 + (j + 1) % 48, i * 48 + (j + 1) % 48] for i in range(8) for j in range(48)]
    k.them(V, F, np.where((V[:, 1] > .005)[:, None], tron("#7d7d7d", "#c2c2c2", em(.2, 1, np.hypot(V[:, 0] / .33, V[:, 2] / .23))), mau("#f4f4f4")) * loang(V, .1, .16, .05)[:, None])
    for s in (1, -1):  # càng: ba đốt rồi bàn kìm
        k.ong("#a8a8a8", [(s * .22, -.02, .15), (s * .36, .0, .2), (s * .45, .03, .28), (s * .44, .05, .36)], [.04, .05, .055, .045], 8)
        V, F = hoa(k, [loft([(s * .43, .055, .34, .04, .035, .035), (s * .38, .075, .42, .075, .06, .06), (s * .32, .085, .51, .065, .055, .05), (s * .25, .08, .59, .034, .03, .03), (s * .16, .075, .665, .008, .01, .01)], 14)], .012, 420, None, to="#b5b5b5", muot=1)
        k.ong("#8f8f8f", [(s * .38, .1, .49), (s * .345, .115, .59), (s * .28, .11, .66), (s * .19, .09, .7)], [.034, .03, .02, .003], 7, c2="#4a4a4a")
        for i in range(4):
            z = .08 - i * .075
            f = 1 + .0 * i
            k.ong("#adadad", [(s * .26, -.03, z), (s * .4, .06, z * 1.3), (s * .47, .07, z * 1.5), (s * .55, -.03, z * 1.75), (s * .57, -.045, z * 1.78), (s * .625, -.15, z * 1.95)], [.026, .03, .02, .02, .013, .002], 6, det=.7, c2="#6f6f6f")
with k.chat("men"):
    for s in (1, -1):
        k.ong("#4e4238", [(s * .08, .05, .225), (s * .095, .1, .25)], [.012, .013], 6).cau("#0f0c0b", s * .096, .112, .252, .019, .022, .019, 2)
gian(k, 1, 1.09, (-.16, .2))
k.mau_san = {"mau": "#7a7a58"}
k.xong(dam=0)

k = Khoi("ca-duoi-bien")  # cá đuối
nu, nv = 25, 21
with k.o("mau"), k.chat("da-nguoi"):
    def dia(u, v, m):  # u: -1..1 sải cánh, v: 0 mép trước .. 1 mép sau
        w = abs(u)
        truoc, sau = .36 - .43 * w ** 1.25, -.3 + .2 * w ** 1.6
        z = truoc + (sau - truoc) * v
        d = (1 - w) ** .6 * np.sqrt(max(0, v * (1 - v))) * 2 * (.035 + .075 * math.exp(-(u / .22) ** 2))
        return (u * .62, .03 + .035 * w ** 2 * math.sin(v * 3 + .3) + (d if m else -d * .55), z)
    U, W = np.linspace(-1, 1, nu), np.linspace(0, 1, nv)
    for m in (1, 0):
        V = np.array([dia(u, v, m) for u in U for v in W])
        F = [[i * nv + j, i * nv + j + 1, i * nv + nv + j + 1, i * nv + nv + j] for i in range(nu - 1) for j in range(nv - 1)]
        if (np.cross(V[F[250][1]] - V[F[250][0]], V[F[250][3]] - V[F[250][0]])[1] > 0) != bool(m):
            F = [f[::-1] for f in F]
        r_ = np.random.default_rng(9)
        kc = np.linalg.norm(V[:, None, [0, 2]] - r_.uniform((-.55, -.28), (.55, .3), (70, 2))[None], axis=2).min(1)
        k.them(V, F, (tron("#5a5a5a", "#d8d8d8", em(.03, .008, kc) * .8) * loang(V, .2, .16)[:, None]) if m else "#ffffff")
    k.ong("#6a6a6a", [(0, .05, -.24), (0, .035, -.42), (.01, .03, -.65), (0, .06, -.95)], [.034, .022, .013, .003], 8)
    for s in (1, -1):
        vay_tia(k, [(s * .03, .035, -.25), (s * .1, .03, -.24)], [(s * .06, .03, -.38), (s * .15, .025, -.33)], "#6f6f6f", "#9a9a9a", 4)
        k.cau("#5f5f5f", s * .095, .098, .185, .034, .026, .045, 2)
with k.chat("dat-nung"):
    k.ong("#d8cfb8", [(0, .04, -.45), (0, .06, -.52), (0, .055, -.62)], [.007, .006, .001], 5)
con_vat.mat(k, .118, .108, .2, .013, huong=(1, .35, .3), con="#b9993f", mi="#3a3835", mi_day=.2)
k.mau_san = {"mau": "#8f7b5c"}
k.xong(dam=0)

k = Khoi("dep-to-ong")  # dép tổ ong nhựa: đế có ô lục giác, quai liền đục lỗ
Z = np.linspace(-.47, .47, 27)
be = lambda z: .165 * (max(0, 1 - abs((z - .02) / .455) ** 4.5)) ** .5 * (.86 + .14 * math.cos((z - .22) * 6.2))
with k.o("mau"), k.chat("nhua"):
    V, F, lop = [], [], [(-.06, .93), (-.055, .97), (.0, 1.0), (.022, 1.0), (.028, .97), (.02, .93), (.018, 0)]
    vien = [(be(z) + .004, z) for z in Z] + [(-be(z) - .004, z) for z in Z[::-1]]
    n = len(vien)
    for y, t in lop:
        V += [(x * t, y + .012 * (z < -.1) + .01 * em(.25, .45, z), z * (.985 if t < 1 else 1) * (t if t else 1)) for x, z in vien]
    F = [[i * n + j, i * n + n + j, i * n + n + (j + 1) % n, i * n + (j + 1) % n] for i in range(len(lop) - 1) for j in range(n)] + [list(range(n))]
    if np.cross(V[F[n * 2][1]] - np.array(V[F[n * 2][0]]), V[F[n * 2][3]] - np.array(V[F[n * 2][0]]))[0] < 0:
        F = [f[::-1] for f in F]
    k.them(V, F, "#f2f2f2")
    quai = lambda a, z, ra: (math.cos(a) * (.168 + ra), -.01 + math.sin(a) * (.225 + ra + .1 * (z - .12)), z)  # quai vòm
    na, nz = 17, 7
    A, ZZ = np.linspace(0, math.pi, na), np.linspace(-.02, .27, nz)
    G = [quai(a, z + .02 * math.sin(a), r) for r in (.012, 0) for z in ZZ for a in A]
    F = [[i * na + j, i * na + na + j, i * na + na + j + 1, i * na + j + 1] for i in range(nz - 1) for j in range(na - 1)]
    o = na * nz
    F = [f[::-1] for f in F] + [[o + e for e in f] for f in F] + [f for j in range(na - 1) for f in ([j, j + 1, o + j + 1, o + j], [o - na + j, o + o - na + j, o + o - na + j + 1, o - na + j + 1])]
    k.them(G, F, "#ffffff")
    with k.chi("gan"):
        for i in range(5):  # lỗ tổ ong trên quai, chìm màu tối
            for j in range(9):
                a, z = .5 + (j + .5 * (i % 2)) * .245, .025 + i * .05
                if a < math.pi - .45:
                    c = np.array(quai(a, z + .02 * math.sin(a), .0135))
                    t = np.array((-math.sin(a), math.cos(a) * 1.3, 0))
                    t /= np.linalg.norm(t)
                    P = [c + (t * math.cos(q) + np.array((0, 0, 1)) * math.sin(q)) * .0185 for q in np.arange(6) * TAU / 6 + .52]
                    P = P if np.cross(P[1] - P[0], P[2] - P[0]) @ np.array((math.cos(a), math.sin(a), 0)) > 0 else P[::-1]
                    k.them(P, [list(range(6))], "#3a3a3a")
gian(k, 1.18)
k.mau_san = {"mau": "#c9c2ae"}
k.xong(dam=0)


def tre(k, P, r, dot=.3, c=TRE, canh=8, sau=TRE2):
    """Thân tre: đốt gồ, có ngấn phấn trắng dưới mắt. P: điểm, r: (gốc, ngọn), dot: khoảng cách hai mắt."""
    P = np.array(P, float)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    q = lambda s: np.array([np.interp(s, L, P[:, i]) for i in range(3)])
    n = max(1, round(L[-1] / dot))
    S, R = [0.0], [r[0]]
    for i in range(1, n):
        s = L[-1] * i / n
        rr = r[0] + (r[1] - r[0]) * i / n
        S += [s - rr * .3, s, s + rr * .3]
        R += [rr * .98, rr * 1.13, rr * .98]
    with k.chat("go-tron", co=.5):
        k.ong(c, [q(s) for s in S + [L[-1]]], R + [r[1]], canh, c2=tron(c, sau, np.array([.25]))[0])
        with k.chi("gan"):
            for i in range(1, n):
                s, rr = L[-1] * i / n, r[0] + (r[1] - r[0]) * i / n
                k.ong(sau, [q(s - rr * .14), q(s + rr * .1)], [rr * 1.15, rr * 1.15], canh)


k = Khoi("can-cau")  # cần câu trúc, tay cầm ở gốc, ngọn chúi về trước
tre(k, noi_suy([(0, -.12, -.18), (0, .5, .75), (0, 1.0, 1.5), (0, 1.45, 2.2), (0, 1.75, 2.9)], 4), (.026, .005), .26, "#a5803f", 7, "#6b4d22")
with k.chat("vai", co=.12):  # quấn dây cước ở tay cầm
    k.ong("#33291f", [(0, -.13, -.195), (0, -.02, -.03), (0, .1, .15)], [.034, .036, .032], 9)
with k.chat("kim-loai"):
    k.ong("#4d4f52", [(0, .1, .16), (.0, .13, .2)], .034, 8)
    k.vanh("#3a3c40", .05, .16, .2, .06, .02, rz=math.pi / 2, canh=16, ngang=6)
    k.ong("#8b8d90", [(.05, .16, .2), (.11, .16, .2), (.11, .2, .24)], .007, 5)
with k.chat("thep"):
    for t, y, z in ((0, .5, .75), (1, 1.0, 1.5), (2, 1.45, 2.2), (3, 1.75, 2.9)):  # khoen dẫn dây
        k.vanh("#a9adb0", 0, y - .028 + t * .004, z + .012, .014 - t * .002, .0025, rx=.6 + math.pi / 2 * 0 + 1.0, canh=8, ngang=4)
k.xong(dam=0)

k = Khoi("phao")
with k.chat("nhua"):
    P = [(math.sin(a) * .1, -math.cos(a) * .1) for a in np.linspace(0, math.pi, 15)]
    with k.chi("gan"):
        k.tien("#e9e4d6", [(y, max(r, .0)) for r, y in P[:8]], 18, dau=False)
        k.tien("#a83232", [(0.0, .1), (.002, .103), *[(y * 1.02, r * 1.02) for r, y in P[8:-1]], (.104, .016), (.112, .014), (.115, 0)], 18, dau=False)
    with k.chi("xa"):  # tiện hở nắp bị rút hỏng ở bản xa
        con_vat.tien_tho(k, "#e9e4d6", [(-.1, 0), (-.092, .038), (-.071, .071), (-.038, .092), (0, .1)], 18)
        con_vat.tien_tho(k, "#a83232", [(0, .103), (.039, .094), (.072, .072), (.094, .039), (.104, .016), (.115, 0)], 18)
        for y0, y1, c in ((.1, .17, "#a83232"), (.17, .2, "#e9e4d6"), (.2, .24, "#a83232")):
            con_vat.tien_tho(k, c, [(y0, .0125), (y1, .0115)] + ([(y1, 0)] if y1 > .23 else []), 6)
    with k.chi("gan"):
        k.ong("#a83232", [(0, .1, 0), (0, .24, 0)], [.011, .008], 7); k.ong("#e9e4d6", [(0, .17, 0), (0, .2, 0)], .0112, 7)
with k.chat("thep"):
    k.vanh("#9a9da0", 0, -.106, 0, .01, .0025, rx=math.pi / 2, canh=10, ngang=4)
k.xong(dam=0, xa=460)

# ----- Trò dân gian -----
k = Khoi("qua-con")  # quả còn vải múi màu, đuôi tua
MUI = [DO, VANG, "#3f7d5a", "#35628f", "#b86a86", "#c0713a"]
with k.chat("vai", co=.15):
    for i in range(6):
        V, F, na, nb = [], [], 5, 9
        for j in range(nb):
            b = -math.pi / 2 + j * math.pi / (nb - 1)
            for t in np.linspace(0, 1, na):
                a = (i + t) * TAU / 6
                r = .13 * math.cos(b) * (1 + .07 * math.sin(math.pi * t) ** .6)
                V.append((math.cos(a) * r, .13 * math.sin(b), math.sin(a) * r))
        F = [[j * na + t, j * na + na + t, j * na + na + t + 1, j * na + t + 1] for j in range(nb - 1) for t in range(na - 1)]
        k.them(V, F, MUI[i], lech=.05)
        a = i * TAU / 6
        with k.chi("gan"):  # đường khâu nổi giữa các múi
            k.ong("#d9c9a0", [(math.cos(a) * .131 * math.cos(b), .131 * math.sin(b), math.sin(a) * .131 * math.cos(b)) for b in np.linspace(-1.5, 1.5, 9)], .0032, 4)
    for i in range(10):
        a = i * 2.4
        k.la(MUI[i % 6], (math.cos(a) * .012, -.12, math.sin(a) * .012), (math.cos(a) * .22, -1, math.sin(a) * .22), .38 + .02 * (i % 3) - .02, .026, None, .06, dot=3)
    k.ong("#d9c9a0", [(0, .12, 0), (.01, .15, 0), (0, .165, 0), (-.01, .15, 0), (0, .12, 0)], .004, 4)
    k.cau(DO, 0, -.13, 0, .022, .018, .022, 1)
gian(k, 1, 1, (-.5, .14))
k.xong(dam=0)

k = Khoi("cot-con")  # cây còn: thân tre cao, vòng tròn dán giấy hồng tâm
tre(k, [(0, 0, 0), (0, 4, .02), (.04, 8.45, 0)], (.13, .065), .5, canh=10)
vg = lambda R, n=40: [(math.cos(a) * R, 9.35 + math.sin(a) * R, .0) for a in np.linspace(0, TAU, n + 1)]
with k.chat("go-tron", co=.5):
    k.ong("#a8894a", vg(.95), .05, 7)
with k.chat("vai", co=.25):  # vải đỏ vàng quấn quanh vành
    for i in range(24):
        a = i * TAU / 24
        k.ong(DO if i % 2 else VANG, [(math.cos(a + t) * .95, 9.35 + math.sin(a + t) * .95, 0) for t in (0, .13, .262)], .075, 7)
    k.ong(DO, [(0, 8.35, 0), (0.04, 8.48, 0)], .1, 8)
    for i in range(9):  # lá phướn rủ xuống
        y, x = 8.0 - i * .34, .32 + math.sin(i * .8) * .06
        V = [(x + u * .2, y + v * .15, .035 * math.sin((u + i) * 2.2 + v)) for v in (-1, 1) for u in np.linspace(-1, 1, 5)]
        F = [[j, j + 1, j + 6, j + 5] for j in range(4)]
        k.them(V, F, MUI[i % 6]); k.them(V, [f[::-1] for f in F], MUI[i % 6])
    k.ong("#a8925f", [(.02, 8.25, 0), (.14, 8.2, 0), (.2, 5.1, 0)], .008, 4)
    for i in range(3):
        a = i * TAU / 3
        k.ong("#a8925f", [(0, 5.6, 0), (math.cos(a) * 1.7, 2.75, math.sin(a) * 1.7), (math.cos(a) * 3.4, .12, math.sin(a) * 3.4)], .014, 5)
        for j in range(3):
            k.vanh("#a8925f", 0, 5.55 + j * .035, 0, .1, .016, canh=10, ngang=4) if i == 0 else None
with k.chat("go-tron", co=.4):
    for i in range(3):
        a = i * TAU / 3
        k.ong("#6b4f33", [(math.cos(a) * 3.36, -.05, math.sin(a) * 3.36), (math.cos(a) * 3.43, .32, math.sin(a) * 3.43)], [.03, .045], 7)
with k.chat("dat", co=.5):  # ụ đất nêm chân cột
    k.tien("#7a5f42", [(0, .42), (.05, .38), (.13, .24), (.17, .14)], 14, nep=.06, so_nep=5)
with k.chat("da", co=.5):
    for i in range(6):
        a = i * TAU / 6 + .3
        k.nan([((math.cos(a) * .25, .1, math.sin(a) * .25), (.09, .07, .08), a, "#857d6f")], .04, 2, .3)
k.xong(dam=.3, tia=6)

k = Khoi("nieu-dat")  # niêu đất nung buộc dây, treo ở miệng
with k.chat("dat-nung", co=.5):
    P = noi_suy([(-.34, .02), (-.335, .1), (-.28, .22), (-.16, .305), (0, .29), (.09, .21), (.12, .185), (.15, .2), (.18, .245), (.19, .24), (.18, .225), (.13, .165), (.05, .19), (-.1, .26), (-.26, .18), (-.3, 0)], 2)
    m = 28
    V = np.array([(math.cos(a) * r, y, math.sin(a) * r) for y, r in P for a in np.arange(m) * TAU / m])
    F = [[i * m + j, i * m + m + j, i * m + m + (j + 1) % m, i * m + (j + 1) % m] for i in range(len(P) - 1) for j in range(m)]
    F.append(list(range(m)))
    khoi = em(-.05, -.3, V[:, 1] + .05 * np.sin(np.arctan2(V[:, 0], V[:, 2]) * 3)) * .7  # đít niêu ám khói
    k.them(V, F, tron("#a5613f", "#3f2c24", khoi) * loang(V, .25, .16, .04)[:, None])
    for y, r in ((.035, .262), (.055, .245)):
        k.vanh("#8a4e33", 0, y, 0, r, .006, canh=24, ngang=4)
with k.chat("vai", co=.3):
    V = [(x, -.1 + y, math.sqrt(.31 ** 2 - x * x - (y * .55) ** 2) + .004) for y in np.linspace(-.11, .11, 5) for x in np.linspace(-.11, .11, 5)]
    k.them(V, [[i * 5 + j, i * 5 + j + 1, i * 5 + 6 + j, i * 5 + 5 + j] for i in range(4) for j in range(4)], "#a32f30")
    k.vanh("#b09a68", 0, .118, 0, .192, .012, canh=20, ngang=5)
    for a in (0, 1.57, 3.14, 4.71):
        k.ong("#b09a68", [(math.cos(a) * .2, .12, math.sin(a) * .2), (math.cos(a) * .1, .36, math.sin(a) * .1), (0, .58, 0)], .009, 5)
    k.cau("#b09a68", 0, .585, 0, .022, .026, .022, 1).ong("#b09a68", [(0, .59, 0), (0, .635, 0)], .012, 5)
k.xong(dam=.2, tia=6)

k = Khoi("manh-nieu")  # mảnh vỡ cong, mặt gãy đỏ tươi hơn
with k.chat("dat-nung", co=.3):
    vien = [(-.12, -.08), (-.02, -.1), (.13, -.05), (.1, .03), (.06, .12), (-.03, .08), (-.1, .08), (-.135, 0)]
    cong = lambda x, z, h: (x, .05 - (x * x + z * z) * 2.2 + h, z)
    n = len(vien)
    V = [cong(x * t, z * t, h) for h in (.011, -.011) for t in (1, .5) for x, z in vien] + [cong(0, 0, .011), cong(0, 0, -.011)]
    tren = [[j, n + j, n + (j + 1) % n, (j + 1) % n] for j in range(n)] + [[n + j, 4 * n, n + (j + 1) % n] for j in range(n)]
    k.them(V, [f[::-1] for f in tren] if np.cross(np.subtract(V[tren[0][1]], V[tren[0][0]]), np.subtract(V[tren[0][2]], V[tren[0][0]]))[1] < 0 else tren, "#a5613f", lech=.05)
    d = [[2 * n + j, 2 * n + (j + 1) % n, 3 * n + (j + 1) % n, 3 * n + j] for j in range(n)] + [[3 * n + j, 3 * n + (j + 1) % n, 4 * n + 1] for j in range(n)]
    g = [[j, (j + 1) % n, 2 * n + (j + 1) % n, 2 * n + j] for j in range(n)]
    dung = np.cross(np.subtract(V[d[0][1]], V[d[0][0]]), np.subtract(V[d[0][2]], V[d[0][0]]))[1] < 0
    k.them(V, d if dung else [f[::-1] for f in d], "#6b4030")
    dung = np.cross(np.subtract(V[g[0][1]], V[g[0][0]]), np.subtract(V[g[0][2]], V[g[0][0]])) @ np.array(V[0]) > 0
    k.them(V, g if dung else [f[::-1] for f in g], "#b8714a")
k.xong(dam=0)

k = Khoi("gia-nieu")  # giá tre treo niêu, rộng 9 m
for s in (1, -1):
    for d in (.5, -.5):
        tre(k, [(s * 4.7, 0, d * 1.5), (s * 4.5, 3.52, -d * .12)], (.075, .06), .55, canh=6)
    tre(k, [(s * 4.64, 1.2, .62), (s * 4.64, 1.2, -.62)], (.045, .04), .45, canh=5)
tre(k, [(-5, 3.3, 0), (0, 3.27, 0), (5, 3.3, 0)], (.085, .07), .62, canh=7)
with k.chat("vai", co=.3):
    for s in (1, -1):  # lạt buộc
        for j in range(3):
            k.vanh("#8f7a4c", s * (4.45 + j * .035), 3.32, 0, .1, .014, rz=math.pi / 2 + .25 * (-1) ** j, canh=10, ngang=4)
        for d in (.5, -.5):
            k.vanh("#8f7a4c", s * 4.63, 1.2, d * .98 * 1.0, .085, .02, rx=.2, canh=9, ngang=4)
    k.ong("#b8a878", [(-4.7, 3.24, .08), (0, 3.19, .08), (4.7, 3.24, .08)], .009, 4)
    for i in range(21):
        x, g = -4.6 + i * .46, .05 * math.sin(i * 1.7)
        V = [(x, 3.22, .08), (x + .17, 3.215, .09), (x + .34, 3.22, .08), (x + .1, 3.04, .08 + g), (x + .25, 3.04, .085 + g), (x + .17, 2.86, .08 + g * 2)]
        F = [[0, 3, 1], [1, 3, 4], [1, 4, 2], [3, 5, 4]]
        k.them(V, F, MUI[i % 6]); k.them(V, [f[::-1] for f in F], mau(MUI[i % 6]) * .9)
k.xong(dam=.2, tia=6)

k = Khoi("gay-tre")
tre(k, [(0, 0, 0), (0, .004, .8), (0, 0, 1.5)], (.031, .026), .27, canh=9)
with k.chat("vai", co=.15):
    k.ong("#96302f", [(0, 0, -.02), (0, 0, .28)], .034, 10)
    for i in range(7):
        k.vanh("#7a2526", 0, 0, .0 + i * .043, .034, .0028, rx=math.pi / 2 + .18, canh=12, ngang=4)
k.xong(dam=0)

k = Khoi("sung-nuoc")  # súng nước nhựa, bình trong suốt trên lưng, nòng quay về phía trước
with k.o("mau"), k.chat("nhua"):
    V, F = loft([(.1, -.215, .03, .04, .04), (.1, -.205, .044, .056, .062), (.095, -.1, .05, .064, .078), (.09, .06, .05, .062, .078), (.095, .15, .046, .058, .06), (.1, .3, .042, .046, .046), (.1, .335, .04, .044, .044), (.1, .342, .03, .034, .034)], 20, 2, 3.2)
    k.them(V, F, "#ffffff")
    for s in (1, -1):
        for i in range(5):  # gân tản nhiệt giả
            k.hop("#e2e2e2", s * .046, .1, .17 + i * .026, .006, .055, .011, vat=.002, rx=.35)
        k.hop("#ececec", s * .05, .075, -.04, .006, .055, .17, vat=.002)
    for y in (-.02,):
        k.hop("#f4f4f4", 0, .015, -.02, .05, .05, .3, vat=.01)
with k.chat("nhua"):
    k.ong("#c8692f", [(0, .1, z) for z in (.338, .342, .37, .376, .47, .476, .5, .506, .545, .55)], [.044, .047, .047, .036, .031, .037, .037, .03, .027, .022], 16)
    k.ong("#c9a233", [(0, .1, .545), (0, .1, .59), (0, .1, .6)], [.038, .036, .03], 14).ong("#2a2420", [(0, .1, .598), (0, .1, .603)], .012, 10)
    k.hop("#33333a", 0, -.045, -.125, .046, .175, .068, rx=.25, vat=.012)
    for i in range(4):
        k.hop("#26262b", 0, -.1 + i * .028, -.125 + .034 - (i - 2) * .008, .049, .007, .012, rx=.25, vat=.002)
    k.hop("#c8692f", 0, .0, .2, .056, .075, .14, vat=.014)
    for i in range(5):
        k.hop("#a85425", 0, .0, .15 + i * .025, .06, .055, .007, vat=.002)
    k.ong("#33333a", [(0, .02, -.07), (0, -.05, -.05), (0, -.06, -.01), (0, -.045, .035), (0, .01, .05)], .007, 6)
    k.ong("#c8692f", [(0, .015, -.03), (0, -.02, -.022), (0, -.035, -.008)], [.008, .008, .006], 6)
    k.ong("#c9a233", [(0, .325, .03), (0, .333, .035), (0, .36, .05), (0, .366, .053)], [.031, .034, .034, .028], 14)
    k.ong("#c8692f", [(0, .15, -.04), (0, .175, -.04)], [.04, .036], 12)
with k.chat("kinh"):
    V, F = loft([(.24, -.205, .02, .02, .02), (.24, -.19, .06, .062, .06), (.24, -.13, .09, .092, .08), (.24, .03, .09, .092, .08), (.245, .09, .062, .066, .056), (.25, .115, .02, .02, .02)], 18, 3, 2.4)
    k.them(V, F, "#6fa9bf")
k.mau_san = {"mau": "#3f7f6a"}
k.xong(dam=0)
xuat("tro-choi", 1.6)
