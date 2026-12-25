"""Sân Bóng Xe: mặt sân, vách kính, khung thành, khán đài, bảng tỉ số, trái bóng khổng lồ.

Chạy: python3 bong_xe.py  rồi  python3 dong_goi.py
"""
from nhe import *
from giam_tai import giam

don_canh()
mac_dinh(xam="kim-loai", trang="kim-loai", xanh_la="co")
CO, CO2, TRANG, XAM, DEN, CAM, XANH, VANG = "#5b7a42", "#4f6d3a", "#dfddd2", "#7f878c", "#2a2d31", "#b5602f", "#33648f", "#c79d42"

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


def bong_mui(k, R, mau_mieng, khe=.035, chia=2, lun=.03):
    """Quả bóng khâu 32 miếng (12 năm cạnh, 20 sáu cạnh), miếng phồng, đường may lõm. mau_mieng(so_canh, i) -> màu."""
    G = (1 + 5 ** .5) / 2
    A = np.array([p for a in (1, -1) for b in (G, -G) for p in ((0, a, b), (a, b, 0), (b, 0, a))], float)
    dv = lambda q: q / np.linalg.norm(q)
    ke = [[j for j in range(12) if abs(np.linalg.norm(A[i] - A[j]) - 2) < .01] for i in range(12)]
    mieng = [(5, dv(A[i]), [A[i] + (A[j] - A[i]) / 3 for j in ke[i]]) for i in range(12)]
    for a in range(12):
        for b in ke[a]:
            for c in ke[a]:
                if a < b < c and c in ke[b]:
                    T = [A[a], A[b], A[c]]
                    mieng.append((6, dv(sum(T)), [T[i] + (T[j] - T[i]) / 3 for i in range(3) for j in range(3) if i != j]))
    with k.chi("gan"):
        k.cau("#2b2a28", 0, 0, 0, R * (1 - lun), muc=2)
    for so, (n, t, P) in enumerate(mieng):
        u = dv(np.cross(t, (.3, 1, .2))); v = np.cross(t, u)
        P = sorted(P, key=lambda q: math.atan2(q @ v, q @ u))
        E = [P[i] + (P[(i + 1) % n] - P[i]) * q / chia for i in range(n) for q in range(chia)]
        m, g = len(E), sum(P) / n
        V = [t * R]
        for s, r in ((.55, 1.0), (1 - khe * 2, .997), (1 - khe * .6, 1 - lun)):
            V += [dv(g + (e - g) * s) * R * r for e in E]
        F = [[0, 1 + i, 1 + (i + 1) % m] for i in range(m)] + [[1 + q * m + i, 1 + (q + 1) * m + i, 1 + (q + 1) * m + (i + 1) % m, 1 + q * m + (i + 1) % m] for q in (0, 1) for i in range(m)]
        k.them(V, F, mau_mieng(n, so), nhe=([t * R] + [dv(e) * R for e in P], [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)], [0] * (n + 1)))


k = Khoi("mat-san-xe")  # sân 80 x 48 m, vạch trắng
with k.chat("co"):  # cỏ cắt sọc: nền chia ô nhỏ để màu loang
    for i in range(10):
        hop_nhe(k, CO if i % 2 else CO2, -36 + i * 8, .03, 0, 8, .06, 48)
with k.chat("son"):  # vạch vôi phẳng, một mặt
    def vet(c, x, z, w, d, y=.074):
        k.them([(x - w / 2, y, z + d / 2), (x + w / 2, y, z + d / 2), (x + w / 2, y, z - d / 2), (x - w / 2, y, z - d / 2)], [[0, 1, 2, 3]], c)
    for s in (-1, 1):
        c = CAM if s < 0 else XANH
        vet(c, s * 37, 0, .35, 20); vet(c, s * 38.6, 0, 2.8, 12)
        for z in (-10, 10):
            vet(TRANG, s * 35.5, z, 9, .3, .078)
        vet(TRANG, s * 31, 0, .3, 20.3, .078)
    for i in range(24):
        vet(TRANG, 0, -23 + i * 2, .35, 2, .078)
    A = np.linspace(0, TAU, 65)
    k.them([(math.cos(a) * r, .078, math.sin(a) * r) for a in A for r in (6.85, 7.15)], [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1][::1] for i in range(64)], TRANG)
    k.them([(0, .082, 0)] + [(math.cos(a) * .6, .082, math.sin(a) * .6) for a in A[:-1:2]], [[0, 1 + (i + 1) % 32, 1 + i] for i in range(32)], TRANG)
# ao rất ngắn: vạch nằm sát nền không được làm nền tối loang
nhe_xong(k, dam=0, tia=2, ao=.0005)

k = Khoi("vach-san")  # vách 8 m theo x: chân đệm, kính trong phía trên chỉ có khung
with k.chat("be-tong"):
    k.hop("#8d8a82", 0, .1, 0, 8, .2, .5, vat=.02)
with k.chat("vai"):  # đệm bọc bạt may từng tấm
    for i, c in enumerate((CAM, TRANG, XANH, VANG)):
        k.hop(c, -3 + i * 2, .78, 0, 1.985, 1.14, .5, vat=.06, lech=.05)
        with k.chi("gan"):
            for y in (.24, 1.32):
                for x in (-.8, 0, .8):
                    k.hop(DEN, -3 + i * 2 + x, y, 0, .06, .05, .515, vat=.004)
with k.chat("kim-loai"):
    k.hop(XAM, 0, 1.39, 0, 8, .06, .36, vat=.01)
    for x in (-3.94, -2, 0, 2, 3.94):
        k.hop(XAM, x, 3.05, 0, .1, 3.3, .14, vat=.01)
        with k.chi("gan"):
            k.hop("#6a7175", x, 1.44, 0, .26, .04, .3, vat=.005)
            for s in (-1, 1):
                k.tru("#4d5357", x + s * .09, 1.47, 0, .018, .018, .03, 6)
    for y in (1.5, 3.1, 4.7):
        k.hop(XAM, 0, y, 0, 8, .08 if y == 3.1 else .11, .16, vat=.01)
    with k.chi("gan"):  # lưới thép B40 mắt cáo
        for i in range(-10, 26):
            for s in (-1, 1):
                x0, x1 = -4 + i * .32, -4 + i * .32 + 3.2
                a, b = max(-3.95, x0), min(3.95, x1)
                if b > a:
                    k.ong("#8f979b", [(s * a, 1.5 + (a - x0), 0), (s * b, 1.5 + (b - x0), 0)], .008, 3)
nhe_xong(k, dam=.2, tia=4)

k = Khoi("khung-thanh-xe")  # khung thành rộng 12 m cao 5,2 m sâu 4 m, mở hướng +z
with k.o("mau"), k.chat("son"):
    for s in (-1, 1):
        k.tien("#ffffff", [(0, .32), (.06, .32), (.07, .27), (5.2, .27)], 16, tam=(s * 6, 0))
        k.cau("#ffffff", s * 6, 5.2, 0, .27, muc=2)
        k.ong("#ffffff", [(s * 6, 5.2, 0), (s * 6, 4.25, -3.8), (s * 6, 4.1, -4), (s * 6, 3.8, -4.02), (s * 6, .02, -4)], .11, 8)
        k.ong("#ffffff", [(s * 6, .1, -4), (s * 6, .1, 0)], .07, 7)
    k.ong("#ffffff", [(-6, 5.2, 0), (6, 5.2, 0)], .27, 12)
    k.ong("#ffffff", [(-6, 4.2, -4), (6, 4.2, -4)], .11, 8).ong("#ffffff", [(-6, .1, -4), (6, .1, -4)], .07, 7)
with k.chat("kim-loai"), k.chi("gan"):  # đai xiết và bản mã
    for s in (-1, 1):
        for y in (.9, 4.3):
            k.tien("#6a7175", [(y, .285), (y + .1, .285)], 16, tam=(s * 6, 0))
        k.hop("#6a7175", s * 6, .02, -4, .5, .04, .5)
L = [(5.1, 0), (4.62, -2), (4.15, -3.95), (2.1, -4.12), (.1, -3.95)]
def diem(u, t):  # lưới chùng
    i = min(3, int(t * 4)); f = t * 4 - i; v = math.sin(math.pi * u) ** .5
    y, z = L[i][0] * (1 - f) + L[i + 1][0] * f, L[i][1] * (1 - f) + L[i + 1][1] * f
    return (-6 + 12 * u, y - .16 * v * math.sin(math.pi * min(1, t * 2)), z - .12 * v * (t > .5) * math.sin(math.pi * (t - .5) * 2))
for noi, m, n, r in (("gan", 40, 28, .009), ("xa", 12, 8, .025)):
    with k.chat("vai"), k.chi(noi):
        for i in range(1, m):
            k.ong(TRANG, [diem(i / m, t) for t in (0, .25, .5, .75, 1)], r, 3)
        for j in range(1, n):
            k.ong(TRANG, [diem(u, j / n) for u in np.linspace(0, 1, 9 if noi == "gan" else 3)], r, 3)
        for s in (-1, 1):
            for i in range(1, n // 2):
                z = -4 * i / (n // 2); k.ong(TRANG, [(s * 6, 5.1 + z * .24, z), (s * 6.0, .1, z)], r, 3)
            for i in range(1, n // 2 + 3):
                y = i * 5.1 / (n // 2 + 3); k.ong(TRANG, [(s * 6, y, 0), (s * 6, y * .82, -4)], r, 3)
k.mau_san = {"mau": "#b5602f"}
nhe_xong(k, dam=0, tia=4)

k = Khoi("khan-dai-xe")  # khán đài 16 m theo x, bốn bậc, mặt hướng +z, có khán giả vẫy tay
giam(k)
MAU = (CAM, XANH, VANG, "#93405a", TRANG, "#5d8a56", "#5b5570", "#2f3a48")
for i in range(4):
    y, z = .9 + i * 1.0, -i * 1.4
    with k.chat("be-tong"):
        k.hop("#99958b" if i % 2 else "#a19d93", 0, y / 2, z, 16, y, 1.4, vat=.015)
        for x in (-4.0, 4.0):  # bậc lên
            for q in (1, 2):
                k.hop("#8d897f", x, y - q * .33, z + .7 + q * .13, .9, .33, .27, vat=.008)
    with k.chat("nhua"):  # băng ghế nhựa dài
        for x0, x1 in ((-7.8, -4.6), (-3.4, 3.4), (4.6, 7.8)):
            k.hop("#365d7d", (x0 + x1) / 2, y + .4, z - .1, x1 - x0, .05, .36, vat=.015)
    with k.chat("kim-loai"):
        for x in (-7.6, -6.2, -4.8, -3.2, -1, 1, 3.2, 4.8, 6.2, 7.6):
            k.hop("#5b6166", x, y + .19, z - .1, .06, .38, .28)
    for j in range(18):
        x = -7.6 + j * .9 + rng.uniform(-.1, .1)
        if rng.random() < .22 or 3.4 < abs(x) < 4.6:
            continue
        with k.tai(x, y + .5, z - .12, ry=rng.uniform(-.25, .25), s=1.05):
            nguoi_ngoi(k, MAU[rng.integers(len(MAU))], gio=int(rng.random() < .35) * (1 + j % 2), quan=("#2f3640", "#5a5348", "#3a4a5c")[j % 3], da=("#a8754f", "#b98a64", "#94633f")[j * 2 % 3])
with k.chat("kim-loai"):
    for x in (-7.8, -2.6, 2.6, 7.8):
        k.hop("#69747a", x, 2.75, -5.4, .22, 5.5, .22)
        k.hop("#69747a", x, 5.5, -3.4, .12, .2, 5.9, rx=.12)
        k.ong("#69747a", [(x, 4.0, -5.35), (x, 5.45, -3.2)], .06, 7)
    for z in (-6.0, -4.4, -2.8, -1.2, -.55):
        k.hop("#5e686d", 0, 5.62 - (z + 3.4) * .12, z, 16.4, .07, .08)
    for y in (1.45, 1.9):
        for x0, x1 in ((-7.95, -4.6), (-3.4, 3.4), (4.6, 7.95)):
            k.ong("#8b9296", [(x0, y, .66), (x1, y, .66)], .025, 6)
    for x in (-7.95, -6.3, -4.6, -3.4, -1.1, 1.1, 3.4, 4.6, 6.3, 7.95):
        k.ong("#8b9296", [(x, .9, .66), (x, 1.9, .66)], .025, 6)
with k.chat("ton", huong="z"):
    for i in range(16):
        k.hop("#7d8b92" if i % 4 else "#b5b9b5", -7.78 + i * 1.0375, 5.7 + .004 * (i % 2), -3.4, 1.05, .03, 6, rx=.12, vat=.004, lech=.05)
nhe_xong(k, dam=.4, tia=6, xa=3500)

k = Khoi("bang-ti-so")  # khung bảng tỉ số 12 x 4,6 m trên hai cột, mặt +z để trống cho game vẽ chữ
with k.chat("kim-loai"):
    for s in (-1, 1):  # cột giàn thép góc
        for a in (-.21, .21):
            for b in (-.21, .21):
                k.hop("#687176", s * 5 + a, 4.9, -.55 + b + .35, .08, 9.8, .08, vat=.008)
        for i in range(11):
            y = .4 + i * .66
            for b in (-.21, .21):
                k.ong("#7b8488", [(s * 5 - .21, y, -.2 + b), (s * 5 + .21, y + .6, -.2 + b)], .022, 5)
            for a in (-.21, .21):
                k.ong("#7b8488", [(s * 5 + a, y, -.41), (s * 5 + a, y + .6, .01)], .022, 5)
    for z in (-.62,):  # lối đi bảo trì sau bảng
        k.hop("#5b6166", 0, 7.15, -.6, 12.2, .05, .6)
        for y in (7.6, 8.0):
            k.ong("#7b8488", [(-6.1, y, -.88), (6.1, y, -.88)], .02, 5)
        for x in np.linspace(-6.1, 6.1, 9):
            k.ong("#7b8488", [(x, 7.15, -.88), (x, 8.0, -.88)], .02, 5)
with k.chat("be-tong"):
    for s in (-1, 1):
        k.hop("#99958b", s * 5, .12, -.2, .95, .24, .95, vat=.02)
with k.chat("son"):
    k.hop("#202327", 0, 9.6, -.02, 12.6, 5.2, .5, vat=.02)
    for y, h in ((7.08, .16), (12.12, .16)):  # gờ viền khung
        k.hop("#3a3f44", 0, y, .25, 12.6, h, .1, vat=.01)
    for x in (-6.22, 6.22):
        k.hop("#3a3f44", x, 9.6, .25, .16, 5.2, .1, vat=.01)
    k.hop(CAM, -3.16, 12.48, 0, 6.28, .54, .6, vat=.02).hop(XANH, 3.16, 12.48, 0, 6.28, .54, .6, vat=.02)
    with k.chi("gan"):  # tấm ghép phía sau, khe gió
        for i in range(1, 6):
            k.hop("#15181b", -6.3 + i * 2.1, 9.6, -.272, .02, 5.0, .006, vat=.001)
        for i in range(6):
            for q in range(5):
                k.hop("#15181b", -5.25 + i * 2.1, 10.9 + q * .09, -.274, .9, .03, .01, vat=.002)
nhe_xong(k, dam=.2, tia=4)

k = Khoi("bong-lon")  # trái bóng bán kính 1 m, game phóng to; miếng năm cạnh cam xanh
with k.chat("nhua"):
    bong_mui(k, 1.02, lambda n, i: (CAM, XANH, DEN)[i % 3] if n == 5 else "#e2dfd5", khe=.025, chia=3, lun=.02)
k.xong(dam=0, tia=2, dat=False)

xuat("bong-xe", 1.5)
