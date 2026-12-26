"""Đua ghe ngo: ghe dài 22 m mũi cong, tay chèo hai bên, bè khán giả, phao làn, cổng đích, trống.

Chạy: python3 ghe_ngo.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", be="go-tron", do="son")
DEN, VANG, DO, KEM, GO, XANH, DA, TOC, SAT = "#24201e", "#c99a3e", "#9e2f2a", "#e2d8bf", "#7d5c40", "#386a80", "#a8754f", "#1c1714", "#686f73"

def chu(k, s, x, y, z, cao, c, rong=None, ry=0, o="goc", chat="son", day=.01):
    """Chữ thật căn giữa tại (x, y, z), cao là chiều cao chữ hoa, rong là bề rộng tối đa. Bản xa thay bằng một vạch màu."""
    cv = bpy.data.curves.new("chu", "FONT")
    cv.body, cv.resolution_u, cv.align_x, cv.extrude = s, 2, "CENTER", day / 2
    ob = bpy.data.objects.new("chu", cv)
    me = ob.to_mesh()
    V, F = np.array([v.co for v in me.vertices]), [list(p.vertices) for p in me.polygons]
    ob.to_mesh_clear(); bpy.data.objects.remove(ob); bpy.data.curves.remove(cv)
    t = cao / .73
    ngang = min(1, rong / (np.ptp(V[:, 0]) * t)) if rong else 1
    V = np.c_[(V[:, 0] - (V[:, 0].max() + V[:, 0].min()) / 2) * t * ngang, V[:, 1] * t - cao / 2, V[:, 2] + day / 2]
    with k.tai(x, y, z, ry=ry), k.o(o), k.chat(chat):
        with k.chi("gan"):
            k.them(V, F, c)
        with k.chi("xa"):
            tam(k, c, 0, 0, .01, np.ptp(V[:, 0]) * .94, cao * .5)


def vai2(k, f, n, m, c, day=0.0):
    """Tấm vải hai mặt: f(u, v) -> điểm, u v chạy 0..1; c là màu hoặc hàm (i, j) -> màu từng ô."""
    for mat in (0, 1):
        nhom = {}
        for i in range(n):
            for j in range(m):
                nhom.setdefault(c(i, j) if callable(c) else c, []).append((i, j))
        for mau_o, O in nhom.items():
            V, F, so = [], [], {}
            for i, j in O:
                q = []
                for p in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)):
                    if p not in so:
                        so[p] = len(V); V.append(f(p[0] / n, p[1] / m))
                    q.append(so[p])
                F.append(q[::-1] if mat else q)
            k.them(V, F, mau_o)


def nguoi_ngoi(k, ao, gio=0, quan="#2f3640", da="#a8754f", toc="#1c1714", ky=False, chan=True, mu=None, tay=None, o_ao="goc"):
    """Người ngồi, hông ở gốc, nhìn về +z: vai thon, cổ, đầu có hàm và mũi. gio: 0 tay để đùi, 1 giơ hai tay. ky: bản kỹ cho mẫu nhìn gần."""
    if not ky and k.noi_ve == "ca-hai":  # bản xa: thân, đầu, chân gọn vài chục tam giác
        with k.chi("gan"):
            nguoi_ngoi(k, ao, gio, quan, da, toc, ky, chan, mu, tay, o_ao)
        with k.chi("xa"):
            k.tien(ao, [(-.09, .15, .11), (.42, .19, .1), (.5, .06, .06)], 5).tien(da, [(.52, .05), (.6, .07), (.7, .075)], 5).tien(toc, [(.7, .085), (.79, .04)], 5)
            k.hop(quan, 0, 0, .24, .32, .13, .46)
        return
    n = 12 if ky else 6
    with k.chat("vai"), k.o(o_ao):
        k.tien(ao, [(-.09, .13, .1), (.0, .165, .115), (.14, .15, .105, 0, .01), (.3, .175, .115, 0, .015), (.42, .19, .1, 0, .0), (.475, .13, .075, 0, -.01), (.5, .062, .058, 0, -.008)], n)
    with k.chat("da-nguoi"):
        k.tien(da, [(.48, .05), (.57, .047, .05, 0, .008)], 6 if not ky else 10)
        D = [(.545, .02, .02, 0, .055), (.555, .042, .04, 0, .04), (.585, .058, .068, 0, .022), (.63, .07, .085, 0, .01), (.68, .075, .092, 0, .004), (.73, .072, .09, 0, 0), (.765, .05, .065, 0, -.004), (.78, .01, .01, 0, -.005)]
        k.tien(da, D, n)
        k.them([(-.013, .625, .088), (.013, .625, .088), (0, .628, .115), (0, .672, .093)], [[0, 1, 2], [1, 3, 2], [0, 2, 3]], da)
        if ky:
            for s in (-1, 1):
                k.cau(da, s * .075, .655, .0, .012, .03, .02, 1)
            with k.chi("gan"):
                for s in (-1, 1):
                    k.cau("#1a1412", s * .03, .668, .089, .011, .006, .006, 1)
                    k.ong("#1c1714", [(s * .014, .69, .094), (s * .045, .69, .085)], .004, 4)
                k.ong("#8a4f42", [(-.02, .598, .087), (0, .596, .093), (.02, .598, .087)], .004, 4)
    with k.chat("vai"):
        k.tien(toc, [(.655, .076, .06, 0, -.035), (.70, .081, .08, 0, -.02), (.735, .08, .094, 0, -.008), (.775, .058, .072, 0, -.006), (.795, .01, .01, 0, -.006)], n)
        if mu:  # khăn buộc đầu
            k.vanh(mu, 0, .715, -.006, .087, .013, rx=-.12, canh=n, ngang=4)
    for s in (-1, 1):
        V, K, T = (s * .185, .43, 0), (s * .235, .2, .06), (s * .12, .09, .27)
        if gio:
            K, T = (s * .27, .62, .03), (s * (.2 + .05 * gio), .88, .08)
        if tay:
            K, T = tay[s]
        giua = tuple((np.array(V) + K) / 2)
        with k.chat("vai"), k.o(o_ao):
            k.ong(ao, [(s * .15, .45, 0), V, giua], [.05, .062, .054], 7 if ky else 4)
        with k.chat("da-nguoi"):
            k.ong(da, [giua, K, T], [.042, .038, .026], 7 if ky else 4)
            if ky:
                k.cau(da, *T, .036, .036, .045, 1)
        if chan:
            with k.chat("vai"):
                k.ong(quan, [(s * .08, -.02, 0), (s * .1, .0, .4), (s * .1, -.36, .43)], [.085, .066, .045], 7 if ky else 4)
            with k.chat("da-nguoi"):
                k.hop(da, s * .1, -.4, .48, .07, .045, .2, vat=.015)


def than_ghe(ten, dai, ban, dau):
    """Thân ghe dài 2 * dai theo trục z, mũi hướng +z, mặt nước ở y = 0; `ban` tấm ván ngồi, tấm đầu ở z = `dau`."""
    k, M = Khoi(ten), 28
    Z = np.linspace(-dai, dai, M + 1)

    def mat(z):
        a = abs(z) / dai
        return .62 * max(.05, 1 - a ** 3.2), .12 + 1.75 * a ** 4.2 * (1.25 if z > 0 else 1.0), -.32 + 1.5 * a ** 4.5

    # vỏ cong 9 điểm mỗi bên, sơn mài đen đỏ như ghe ngo Sóc Trăng; lòng ghe thấy ván và khung sườn
    G = np.linspace(-math.pi / 2, math.pi / 2, 11)
    def vong(z, co=1.0, ha=0.0):
        r, t, d = mat(z)
        t += .3 - ha
        return [(math.sin(g) * r * co * (1 if abs(g) < 1.5 else 1.0), d + ha * .6 + (t - d - ha * .6) * (1 - math.cos(g)) ** .85, z) for g in G]
    n = len(G)
    V = [p for z in Z for p in vong(z)]
    F = [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j] for i in range(M) for j in range(n - 1)]
    with k.o("mau"), k.chat("men"):
        k.them(V, F, "#ffffff")
    with k.chat("go-tron", huong="z"):
        W = [p for z in Z for p in vong(z, .93, .0)]
        W = [(x, y + .035 * (abs(x) < .5), z) for x, y, z in W]
        k.them(W, [f[::-1] for f in F], GO)
    with k.chat("go-tron"):
        for s in (-1, 1):  # be ghe: thanh nẹp mép
            k.ong("#5f4430", [(s * mat(z)[0] * .97, mat(z)[1] + .31, z) for z in Z], .035, 6)
        with k.chi("gan"):
            for i in range(3, M - 2):  # sườn
                q = [(x, y + .03, z) for x, y, z in vong(Z[i], .92)]
                k.ong("#6b4b33", q[1:-1], .022, 4)
    P = lambda z, f, ra: (lambda r, t, d: (r * math.sin(f * math.pi / 2) + ra, d + (t + .3 - d) * (1 - math.cos(f * math.pi / 2)) ** .85, z))(*mat(z))
    with k.chat("son"):  # hoa văn Khmer vẽ hông: hai chỉ vàng, dãy ngọn lửa, vảy
        for s in (-1, 1):
            for f in (.76, .96):
                k.ong(VANG, [(lambda p: (s * p[0], p[1], p[2]))(P(z, f, .008)) for z in Z[1:-1]], .012, 4)
            so = int(dai * 5)
            for i in range(so):
                z = -dai * .9 + i * dai * 1.8 / (so - 1); w = dai * .72 / so
                q = [P(z - w, .78, .008), P(z + w, .78, .008), P(z + w * 1.7, .94, .01), P(z, .87, .01)]
                q = [(s * x, y, zz) for x, y, zz in q]
                k.them(q, [[0, 1, 2, 3][::-s]], (VANG, KEM, "#3f7a52")[i % 3])
            z = dai * .8  # mắt ghe
            for r_, c, ra in ((.17, KEM, .014), (.12, "#9e2f2a", .02), (.075, DEN, .026)):
                q = [P(z + math.cos(a) * r_ * 1.5, .84 + math.sin(a) * r_ * .75, ra) for a in np.arange(16) * TAU / 16]
                q = [(s * x, y, zz) for x, y, zz in q]
                k.them(q, [list(range(16))[::-s]], c)
    def cong_(Q, m=14):  # đường cong mềm qua các điểm
        t = np.linspace(0, len(Q) - 1, m); Q = np.array(Q, float); o = []
        for u in t:
            i = min(len(Q) - 2, int(u)); f = u - i; a, b, c, d = Q[max(0, i - 1)], Q[i], Q[i + 1], Q[min(len(Q) - 1, i + 2)]
            o.append(.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - 3 * c + d - a) * f ** 3))
        return o
    with k.chat("men"):  # mũi và lái chạm rồng cong vút
        mui = cong_([(0, 1.75, dai - .55), (0, 2.25, dai - .02), (0, 2.9, dai + .15), (0, 3.45, dai - .05), (0, 3.68, dai - .42)])
        k.ong(DO, mui, [.17 - .010 * i for i in range(14)], 10, det=.6)
        lai = cong_([(0, 1.45, .35 - dai), (0, 2.1, -dai - .2), (0, 2.75, -dai - .38), (0, 3.3, -dai + .05)])
        k.ong(DO, lai, [.15 - .0105 * i for i in range(14)], 10, det=.6)
    with k.chat("vang"):  # mào lửa dọc sống, đầu rồng
        for ds, h in ((mui, .26), (lai, .22)):
            for i in range(1, 13):
                a, b = np.array(ds[i]), np.array(ds[i + 1]) if i < 12 else np.array(ds[i]) * 2 - ds[i - 1]
                d = b - a; d /= np.linalg.norm(d); g = np.array((0, -d[2], d[1])) * (1 if ds is mui else -1)
                g = g if ds is mui else g
                c = a + g * .08
                q = [c - d * .1, c + d * .1, c + g * h * (1 - i / 22) + d * .18]
                k.them([tuple(p + (x, 0, 0)) for x in (.018, -.018) for p in q], [[0, 1, 2], [5, 4, 3], [1, 0, 3, 4], [2, 1, 4, 5], [0, 2, 5, 3]] if np.cross(q[1] - q[0], q[2] - q[0])[0] > 0 else [[2, 1, 0], [3, 4, 5], [4, 3, 0, 1], [5, 4, 1, 2], [3, 5, 2, 0]], "#c79a45")
    with k.chat("men"):
        x, y, z = mui[-1]
        k.ong(DO, [(0, y - .02, z + .06), (0, y + .03, z - .08), (0, y - .0, z - .2), (0, y - .05, z - .34)], [.08, .115, .09, .05], 9)
        k.ong("#c79a45", [(0, y - .09, z - .08), (0, y - .13, z - .18), (0, y - .15, z - .28)], [.05, .045, .02], 7)
        for s in (-1, 1):
            k.cau(KEM, s * .08, y + .06, z - .14, .025, muc=1)
            k.ong("#c79a45", [(s * .05, y + .1, z - .05), (s * .09, y + .24, z + .08), (s * .08, y + .3, z + .2)], [.025, .018, .004], 6)
    with k.chat("go-tron"):  # ván ngồi
        for i in range(ban):
            z = dau + i * 1.6; r, t, d = mat(z)
            k.hop("#8a6748", 0, .3, z, r * 1.86, .04, .28, vat=.006, lech=.08)
            k.hop("#5f4430", 0, .26, z, r * 1.8, .04, .05)
        if ban > 5:  # cây đòn dằn dọc lòng ghe
            k.ong("#6b4b33", [(0, .24, -dai * .72), (0, .24, dai * .72)], .05, 7)
    k.mau_san = {"mau": "#2b2320"}
    k.xong(dam=.3, tia=2, xa=2600)

than_ghe("gn-ghe", 11.5, 10, -7.2)
than_ghe("gn-ghe-nho", 6.6, 5, -2.4)

for ten, s in (("gn-cheo-t", -1), ("gn-cheo-p", 1)):
    k = Khoi(ten)  # tay chèo ngồi, gốc ở hông; mái chèo chìa sang một bên
    k.S = 1.08  # cho bằng cỡ cũ
    A, B = np.array((s * .1, .70, .40)), np.array((s * .55, -.02, .41))  # tay trên, tay dưới nắm cán dầm
    with k.tai(rx=.1):
        nguoi_ngoi(k, "#ffffff", ky=True, chan=False, mu="#b8893a", o_ao="mau", tay={s: ((s * .36, .24, .16), tuple(A + (B - A) * .72)), -s: ((-s * .22, .42, .24), tuple(A))})
    with k.chat("vai"):
        for q in (-1, 1):
            k.ong("#24272c", [(q * .08, -.0, 0), (q * .12, .09, .33), (q * .12, -.13, .46)], [.088, .066, .045], 8)
    with k.chat("da-nguoi"):
        for q in (-1, 1):
            k.ong("#a8754f", [(q * .12, -.13, .46), (q * .12, -.17, .50)], [.036, .04], 7)
    with k.chat("go-tron"):  # dầm gỗ: cán tròn, bản dẹt thon
        d = (B - A) / np.linalg.norm(B - A)
        k.ong("#7d5a3a", [tuple(A - d * .06), tuple(A - d * .04), tuple(A), tuple(B), tuple(B + d * .1)], [.02, .026, .017, .017, .02], 8)
        k.ong("#7d5a3a", [tuple(B + d * t) for t in (.06, .14, .3, .44, .5)], [.02, .07, .085, .075, .03], 10, det=.18)
    k.mau_san = {"mau": "#a5352f"}
    k.xong(dam=.35, tia=1)

k = Khoi("gn-trong")  # trống nhỏ đặt trên giá
with k.o("mau"), k.chat("go-tron", huong="y"):  # tang trống ghép dăm gỗ, phình giữa
    k.tien("#ffffff", [(.45, .30), (.52, .335), (.62, .362), (.7, .37), (.78, .362), (.88, .335), (.95, .30)], 24, nep=.004, so_nep=24)
with k.chat("da"):
    for y, d in ((.955, 1), (.445, -1)):
        k.tien("#d3c09a", sorted([(y - d * .05, .315), (y - d * .01, .312), (y, .30), (y + d * .002, 0)]), 24)
with k.chat("dong"), k.chi("gan"):  # đinh tán, khoen
    for y in (.915, .485):
        for i in range(24):
            a = i * TAU / 24; k.cau("#a88745", math.sin(a) * .318, y, math.cos(a) * .318, .011, muc=1)
    for i in range(3):
        a = i * TAU / 3 + .5; k.vanh("#a88745", math.sin(a) * .385, .7, math.cos(a) * .385, .035, .007, rx=math.pi / 2, ry=a + math.pi / 2, canh=12, ngang=4)
with k.chat("go-tron"):  # giá ba chân, vòng đỡ
    k.vanh("#5a3a26", 0, .47, 0, .33, .022, canh=20, ngang=5); k.vanh("#5a3a26", 0, .16, 0, .3, .014, canh=18, ngang=4)
    for i in range(3):
        a = i * TAU / 3
        k.ong("#5a3a26", [(math.sin(a) * .34, .56, math.cos(a) * .34), (math.sin(a) * .33, .42, math.cos(a) * .33), (math.sin(a) * .29, .2, math.cos(a) * .29), (math.sin(a) * .36, 0, math.cos(a) * .36)], [.018, .028, .024, .026], 7)
    for s in (-1, 1):  # dùi gác trên mặt trống
        k.ong("#94704a", [(s * .05, .972, -.2), (s * .12, .975, .2)], .011, 6); k.cau("#94704a", s * .12, .977, .2, .02, muc=1)
k.mau_san = {"mau": "#8f2f28"}
k.xong(dam=.3, tia=2)

k = Khoi("gn-be")  # bè khán giả dài 14 m dọc trục z, khán giả nhìn về +x
with k.chat("go-tron"):
    for i in range(16):
        k.hop(("#7d6146", "#6d5139", "#8a6c4e")[i * 5 % 3], -2.06 + i * .275, .43, 0, .268, .04, 14, vat=.004, lech=.08, chia=3.5)
    for z in np.arange(-6.6, 6.7, 1.2):
        k.hop("#5a422e", 0, .36, z, 4.3, .1, .1)
    for j in range(3):  # ghế dài ba bậc
        x, y = -.6 - j * .75, .67 + j * .42
        for dx in (-.09, .09):
            k.hop("#8a6c4e", x + dx, y - .03, 0, .17, .04, 13, vat=.005, lech=.06, chia=3.5)
        for z in np.linspace(-6.2, 6.2, 6):
            k.hop("#5f4632", x, (y + .4) / 2, z, .28, y - .47, .06)
    for z in (-6.8, 0, 6.8):
        for x in (-2.05, 2.05):
            k.hop("#6d5139", x, 2.15, z, .08, 3.42, .08)
        k.hop("#6d5139", 0, 3.86, z, 4.2, .08, .06)
with k.chat("nhua"):  # phao thùng phuy nằm ngang
    for z in np.arange(-6.2, 6.5, 1.55):
        for x in (-1.6, 0, 1.6):
            with k.tai(x, .03, z, rx=math.pi / 2):
                k.tien("#34647a", [(-.44, .26), (-.43, .285), (-.15, .28), (-.13, .295), (-.11, .28), (.11, .28), (.13, .295), (.15, .28), (.43, .285), (.44, .26)], 10)
with k.chat("kim-loai"):  # tay vịn
    for x in (2.05,):
        for y in (.95, 1.35):
            k.ong("#8b9296", [(x, y, -6.8), (x, y, 6.8)], .02, 6)
    for z in np.linspace(-6.8, 6.8, 8):
        k.ong("#8b9296", [(2.05, .45, z), (2.05, 1.35, z)], .02, 6)
AO = ("#a5403a", "#d0b26a", "#3b6684", "#4f7a55", "#b57f8b", "#ddd8ca", "#5b5570", "#2f3a48")
for j in range(3):
    for i in range(10):
        if (i * 7 + j * 5) % 11 == 0:
            continue
        with k.tai(-.6 - j * .75, .76 + j * .42, -5.8 + i * 1.28 + .3 * (j % 2), ry=math.pi / 2 + .25 * math.sin(i * 3 + j)):
            nguoi_ngoi(k, AO[(i * 3 + j) % 8], gio=((i + j) % 3 == 0) * (1 + i % 2), quan=("#2f3640", "#5a5348", "#3a4a5c")[(i + j) % 3], da=("#a8754f", "#b98a64", "#94633f")[(i * 2 + j) % 3])
with k.chat("vai"):  # mái bạt sọc võng giữa các xà
    vai2(k, lambda u, v: (-2.1 + 4.2 * u, 3.92 + .22 * math.sin(math.pi * u) - .1 * abs(math.sin(v * 2 * math.pi)) * (.4 + math.sin(math.pi * u)), 7.1 - 14.2 * v), 8, 16, lambda i, j: (DO, KEM)[i // 2 % 2])
    for s in (-1, 1):
        vai2(k, lambda u, v: (s * 2.1, 3.92 - .1 * abs(math.sin(u * 2 * math.pi)) * .4 - v * (.12 + .08 * abs(math.sin(u * 20 * math.pi))), -7.1 + 14.2 * u), 80, 1, DO)
k.xong(dam=.3, tia=2, xa=3000)

k = Khoi("gn-phao")  # phao tiêu nhựa có đai, cờ đuôi nheo
with k.chat("nhua"):
    k.tien("#b04a2c", [(-.15, .0), (-.14, .2), (-.08, .3), (.02, .335), (.05, .345), (.08, .335), (.18, .29), (.28, .16), (.33, .07), (.36, .06), (.37, 0)], 20)
    k.tien("#d8d5c8", [(.09, .334), (.175, .296)], 20, dau=False)
    k.tien("#d5d3c8", [(.35, .022), (1.1, .018), (1.11, .0)], 8)
    with k.chi("gan"):
        for s in (-1, 1):
            k.ong("#2b2d30", [(s * .2, .25, .05), (s * .24, .33, .03), (s * .24, .33, -.03), (s * .2, .25, -.05)], .012, 5)
with k.o("mau"), k.chat("vai"):
    vai2(k, lambda u, v: (.01 + .41 * u, 1.08 - .27 * v * (1 - u * .8) - .1 * u, .04 * u * math.sin(u * 7 + v)), 7, 2, "#ffffff")
k.mau_san = {"mau": "#a5352f"}
k.xong(dam=.2, tia=1)

k = Khoi("gn-dich")  # cổng đích rộng 28 m, đứng trên hai bè
for s in (-1, 1):
    with k.chat("go-tron"):
        for i in range(11):
            k.hop(("#7d6146", "#6d5139")[i % 2], s * 14.5, .4, -1.36 + i * .272, 3, .04, .264, vat=.004, lech=.08)
        for x in (-1.1, 0, 1.1):
            k.hop("#5a422e", s * 14.5 + x, .33, 0, .1, .1, 2.9)
    with k.chat("nhua"):
        for x in (-1, 0, 1):
            with k.tai(s * 14.5 + x, .03, 0, rx=math.pi / 2):
                k.tien("#34647a", [(-1.3, .26), (-1.28, .29), (-.45, .285), (-.42, .3), (-.39, .285), (.39, .285), (.42, .3), (.45, .285), (1.28, .29), (1.3, .26)], 10)
    with k.chat("kim-loai"):
        k.tien("#8d3431", [(.42, .3), (.46, .3), (.48, .17), (3.5, .14), (6.9, .1)], 12, tam=(s * 14, 0))
        for i in range(4):
            k.tien("#c9c6ba", [(1.4 + i * 1.5, .172 - i * .012), (1.9 + i * 1.5, .168 - i * .012)], 12, tam=(s * 14, 0), dau=False)
        for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            k.ong("#686f73", [(s * 14, 5.2, 0), (s * 14.5 + a * 1.35, .42, b * 1.3)], .012, 4)
    with k.chat("vang"):
        k.tien("#c79a45", [(6.9, .16), (6.95, .3), (7.05, .36), (7.15, .3), (7.22, .15), (7.35, .1), (7.5, .0)], 14, tam=(s * 14, 0))
vong = lambda x: 6.7 - .9 * math.cos(x / 14 * math.pi / 2)
with k.chat("vai"):
    k.ong("#3a3d42", [(x, vong(x), 0) for x in np.linspace(-14, 14, 29)], .025, 5)
    for i in range(1, 47):  # cờ đuôi nheo ngũ sắc, mỗi lá bay một kiểu
        x = -14 + i * 28 / 47
        if abs(x) < 3.1:
            continue
        a = .25 + .2 * math.sin(i * 2.3)
        vai2(k, lambda u, v: (x + (u - .5) * .5 * (1 - v * .96), vong(x) - .02 - .85 * v * math.cos(a * v), .85 * v * math.sin(a * v) * .5 + .03 * math.sin(u * 6 + i)), 2, 3, (DO, VANG, XANH, "#4f7a55", "#ddd8ca")[i % 5])
    vai2(k, lambda u, v: (-3 + 6 * u, vong(-3 + 6 * u) - .98 * (1 - v) - .03, .05 * math.sin(u * 13) * (1 - v)), 24, 3, DO)
for ry in (0, math.pi):
    with k.tai(0, 5.32, 0, ry=ry):
        chu(k, "ĐÍCH ĐUA GHE NGO", 0, 0, .06, .4, "#e6d49a", 5.2, day=.004)
k.xong(dam=.2, tia=2)

xuat("ghe-ngo", 12)
