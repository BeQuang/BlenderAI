"""Công viên Té Nước: cổng hơi, tường hơi, trụ hơi, dưa hấu, chồng phao, tháp xô nước, cờ, đế cờ, rào phao.

Chạy: python3 cuop_co.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", be="vai", trang="vai", xam="kim-loai")
TRANG, XANH, XANH2, VANG, HONG, CAM, SAT, LA, LA2, DO = "#dfe2e0", "#3b8fa8", "#2a5f80", "#d0a23e", "#c57590", "#c7743a", "#6b7276", "#4d7a3c", "#274d2a", "#b03c34"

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


def ong_hoi(k, P, r, mau_, canh=14, eo=.04, khuc=.5, xoay_=.0):
    """Ống bơm hơi bằng bạt PVC: phồng giữa hai đường hàn, thắt nhẹ ở mỗi đường. mau_(i) -> màu khúc thứ i."""
    P = np.array(P, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    n = max(2, round(L[-1] / khuc))
    diem = lambda s: tuple(np.interp(s, L, P[:, j]) for j in range(3))
    for i in range(n):
        T = np.array((0, .06, .2, .5, .8, .94, 1))
        k.ong(mau_(i), [diem(L[-1] * (i + t) / n) for t in T], [r * (1 - eo * (abs(2 * t - 1) ** 4)) for t in T], canh)
    return n


def neo_day(k, *cap):
    """Dây neo và cọc sắt: [(điểm buộc, chân cọc)]."""
    with k.chat("vai"), k.chi("gan"):
        for a, b in cap:
            k.ong("#3a3d42", [a, b], .012, 4); k.ong("#55595c", [(b[0], .12, b[2]), (b[0], 0, b[2])], .015, 5)


k = Khoi("cong-te-nuoc")  # cổng hơi rộng 7 m, sọc trắng xanh, giọt nước trên đỉnh
A = [(3.4 * math.cos(a), .2 + 4.4 * math.sin(a) ** .8, 0) for a in np.linspace(.02, math.pi - .02, 41)]
with k.chat("nhua"):
    ong_hoi(k, A, .54, lambda i: (XANH, TRANG)[i % 2], 14, .07, .62)
    k.tien(XANH, [(6.75, .0), (6.62, .03), (6.3, .16), (5.75, .42), (5.4, .5), (5.05, .36), (4.92, .12), (4.9, 0)][::-1], 18)
    for s in (-1, 1):  # đế bơm nước dằn, van, quạt thổi
        k.tien(XANH2, [(0, .72), (.06, .8), (.2, .8), (.27, .7), (.27, .3)], 18, tam=(s * 3.4, 0))
        with k.chi("gan"):
            k.tru("#26282b", s * 3.4 + .3, .45, .5, .05, .06, .06, 8)
    k.hop("#33373b", 4.25, .22, -.35, .4, .42, .32, vat=.04)
    k.ong("#8a8d8a", [(4.1, .22, -.35), (3.75, .25, -.2)], .11, 8)
with k.chat("vai"):  # băng rôn buộc dây vào vòm
    vai2(k, lambda u, v: (-2.1 + 4.2 * u, 3.08 + .94 * v - .05 * (1 - (2 * u - 1) ** 2), .32 + .03 * math.sin(u * 11)), 18, 2, "#a5352f")
    for s in (-1, 1):
        for y in (3.1, 4.0):
            k.ong("#d5d3c8", [(s * 2.08, y, .32), (s * (2.95 if y < 3.5 else 2.35), y + .05, .3)], .012, 4)
chu(k, "TÉ NƯỚC", 0, 3.53, .36, .5, "#e8e2cc", 3.7, day=.004)
neo_day(k, *(((s * 3.5, 2.6, z * .4), (s * 3.95, 0, z * .75)) for s in (-1, 1) for z in (-1, 1)))
k.xong(dam=.35, tia=2)

k = Khoi("cc-tuong")  # tường hơi dài 4 m theo trục x, cao 1,5 m
for i in range(3):
    with k.o("mau") if i != 1 else k.o("tuong"), k.chat("nhua"):
        r = .34 - i * .03; y = .33 + i * .45
        k.ong(TRANG, [(-1.99, y, 0), (-1.95, y, 0), (-1.84, y, 0), (-1.3, y, 0), (-1.2, y, 0), (-1.1, y, 0), (-.1, y, 0), (0, y, 0), (.1, y, 0), (1.1, y, 0), (1.2, y, 0), (1.3, y, 0), (1.84, y, 0), (1.95, y, 0), (1.99, y, 0)], [r * q for q in (.5, .82, 1, 1, .95, 1, 1, .95, 1, 1, .95, 1, 1, .82, .5)], 14)
with k.chat("vai"):  # đai bạt ôm quanh ba ống, tay cầm
    P = [(-.37, .1), (-.375, .33), (-.33, .56), (-.345, .78), (-.29, 1.0), (-.295, 1.23), (-.2, 1.46), (0, 1.53)]
    P += [(-z, y) for z, y in P[-2::-1]]
    for x in (-1.2, 0, 1.2):
        for a, b in zip(P, P[1:]):
            k.them([(x - .055, a[1], a[0]), (x - .055, b[1], b[0]), (x + .055, b[1], b[0]), (x + .055, a[1], a[0])], [[0, 1, 2, 3]], "#b8923e")
        with k.chi("gan"):
            for s in (-1, 1):
                k.ong("#2a2c2f", [(x - .05, 1.0, s * .29), (x - .05, .97, s * .36), (x + .05, .97, s * .36), (x + .05, 1.0, s * .29)], .01, 4)
with k.chat("nhua"), k.chi("gan"):
    k.tru("#26282b", 1.6, .33, .34, .03, .035, .03, 8)
k.xong(dam=.4, tia=2)

k = Khoi("cc-tru")  # trụ hơi cao 2,1 m
with k.o("mau"), k.chat("nhua"):
    V = [(0, .74)]
    for i in range(4):
        y = .04 + i * .5; r = .885 - i * .03
        V += [(y, r * .95), (y + .06, r * .985), (y + .25, r), (y + .44, r * .985)]
    V += [(2.04, .76), (2.12, .64), (2.17, .45), (2.2, .12), (2.2, 0)]
    k.tien(TRANG, V, 24)
with k.chat("nhua"):
    for i in range(1, 4):
        k.vanh("#c9cccb", 0, .04 + i * .5, 0, .885 - i * .03 - .035, .028, canh=26, ngang=5)
    with k.chi("gan"):
        k.tru("#26282b", 0, .26, .885, .03, .035, .03, 8)
        for i in range(4):
            a = i * TAU / 4 + .4
            with k.tai(ry=a):
                k.ong("#2a2c2f", [(-.09, 1.3, .83), (-.08, 1.27, .9), (.08, 1.27, .9), (.09, 1.3, .83)], .012, 4)
k.xong(dam=.4, tia=2)

k = Khoi("cc-dua")  # quả dưa hấu khổng lồ cắt một miếng
R3 = (1.57, 1.36, 1.47)
n, m = 60, 26
def vo_dua(a, t, r=1.0):
    return (R3[0] * r * math.sin(t) * math.cos(a), 1.36 + R3[1] * r * math.cos(t) - .06 * math.exp(-(t / .16) ** 2), R3[2] * r * math.sin(t) * math.sin(a))
A0, A1 = .62, 1.75  # múi khoét, hướng ra trước
def trong_khoet(i, j):
    a = (i + .5) / n * TAU; return A0 < a < A1 and .15 < (j + .5) / m < .66
V = [vo_dua(i / n * TAU, j / m * math.pi) for j in range(m + 1) for i in range(n)]
C = []
for j in range(m + 1):  # vằn răng cưa chạy theo múi
    for i in range(n):
        a, t = i / n * TAU, j / m * math.pi
        w = math.cos(10 * a + .7 * math.sin(t * 9 + 1) + .5 * math.sin(t * 21 + 3 * a)) + .25 * math.sin(t * 34 + i)
        C.append(tron(LA2, "#86a656", (w + .35) * 1.4) * (1 + .06 * math.sin(i * 7.7 + j)))
F = [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(m) for i in range(n) if not trong_khoet(i, j)]
with k.chat("nhua"):
    k.them(V, F, np.array(C))
I = [i for i in range(n) if A0 < (i + .5) / n * TAU < A1]; J = [j for j in range(m) if .15 < (j + .5) / m < .66]
i0, i1, j0, j1 = I[0], I[-1] + 1, J[0], J[-1] + 1
g = lambda i, j, r: vo_dua(i / n * TAU, j / m * math.pi, r)
with k.chat("nhua"):  # lòng đỏ: cùi trắng ở mép rồi ruột đỏ thụt vào
    B = [(i, j0) for i in range(i0, i1)] + [(i1, j) for j in range(j0, j1)] + [(i, j1) for i in range(i1, i0, -1)] + [(i0, j) for j in range(j1, j0, -1)]
    q = len(B)
    for r0, r1, c in ((1, .985, LA), (.985, .93, "#dfe3c0"), (.93, .72, "#b5383c")):
        k.them([g(*p, r) for r in (r0, r1) for p in B], [[i, q + i, q + (i + 1) % q, (i + 1) % q][::-1] for i in range(q)], c)
    ii, jj = i1 - i0 + 1, j1 - j0 + 1
    k.them([g(i, j, .72 + .008 * math.sin(i * 2.1 + j * 1.7)) for j in range(j0, j1 + 1) for i in range(i0, i1 + 1)], [[a * ii + b, a * ii + b + 1, (a + 1) * ii + b + 1, (a + 1) * ii + b] for a in range(jj - 1) for b in range(ii - 1)], "#ad3238")
    with k.chi("gan"):
        for i in range(16):
            a, t = A0 + .1 + (A1 - A0 - .2) * ((i * .618) % 1), (.2 + .4 * ((i * .7549) % 1)) * math.pi
            k.cau("#1d1512", *vo_dua(a, t, .725), .035, .055, .035, 1)
with k.chat("vo-cay"):
    k.ong("#6d7a45", [(0, 2.62, 0), (.03, 2.78, .03), (.13, 2.93, .09), (.3, 3.0, .1), (.38, 2.94, .1)], [.1, .06, .05, .05, .055], 7)
k.xong(dam=.35, tia=2)

k = Khoi("cc-phao")  # chồng phao bơi
for i, (c, r) in enumerate(((HONG, 1.05), (VANG, .98), (XANH, 1.02), (CAM, .9))):
    x, y, z, R0 = .05 * (i % 2), .25 + i * .52, .04 * (i % 3), r * .7
    with k.chat("nhua"):
        a = np.linspace(0, TAU, 40, endpoint=False); b = np.linspace(0, TAU, 14, endpoint=False)
        def phao(u, v, rr=.28, no=0):  # phồng giữa hai đường hàn, nhăn ở mép trong
            q = rr * (1 + .012 * math.cos(v * 2)) + no - .012 * max(0, -math.cos(v)) * math.sin(u * 30) ** 2
            return (x + (R0 + q * math.cos(v)) * math.cos(u), y + q * math.sin(v) * .94, z + (R0 + q * math.cos(v)) * math.sin(u))
        V = [phao(u, v) for u in a for v in b]
        for q, cc in ((0, c), (1, TRANG)):
            k.them(V, [[p * 14 + t, p * 14 + (t + 1) % 14, ((p + 1) % 40) * 14 + (t + 1) % 14, ((p + 1) % 40) * 14 + t] for p in range(40) for t in range(14) if ((p + i * 3) % 10 < 3) == q], cc)
        with k.chi("gan"):
            k.vanh(c, x, y, z, R0 + .272, .007, canh=40, ngang=3)
            u = i * 1.7 + .5; k.ong("#d5d8d5", [phao(u, .9, .27), phao(u, .9, .31)], .022, 6)
k.xong(dam=.35, tia=2)

k = Khoi("cc-thap")  # tháp xô nước giữa sân: bốn chân, sàn, xô lớn
def chan(y):
    return 1.15 - .3 * y / 4.3
with k.chat("kim-loai"):
    for sx in (-1, 1):
        for sz in (-1, 1):
            k.ong("#4f7284", [(sx * 1.15, .02, sz * 1.15), (sx * .85, 4.3, sz * .85)], .065, 9)
            k.hop("#5a6165", sx * 1.15, .015, sz * 1.15, .3, .03, .3)
            with k.chi("gan"):
                for a, b in ((-1, -1), (1, 1), (-1, 1), (1, -1)):
                    k.tru("#33373a", sx * 1.15 + a * .11, .04, sz * 1.15 + b * .11, .016, .016, .03, 6)
    for i in range(4):
        with k.tai(ry=i * TAU / 4):
            for y in (1.2, 2.8, 4.3):
                k.ong("#4f7284", [(-chan(y), y, chan(y)), (chan(y), y, chan(y))], .042, 7)
            for y0, y1 in ((1.2, 2.8), (2.8, 4.3)):  # giằng chữ X
                for s in (-1, 1):
                    k.ong("#7d8f97", [(-s * chan(y0), y0, chan(y0)), (s * chan(y1), y1, chan(y1))], .016, 5)
    for i in range(12):  # thang leo
        k.ong("#8d9295", [(chan(.3 + i * .33) + .05, .3 + i * .33, -.2), (chan(.3 + i * .33) + .05, .3 + i * .33, .2)], .014, 5)
    for z in (-.2, .2):
        k.ong("#8d9295", [(1.2, 0, z), (.92, 4.3, z)], .018, 5)
    k.ong("#6d8794", [(0, .8, 0), (0, 4.2, 0)], .05, 8)
    k.ong("#6d8794", [(0, 4.2, 0), (.0, 4.28, .5), (0, 4.28, .85)], .04, 7)
with k.chat("nhua"):  # bồn chứa dưới chân, đai, nước
    k.tien("#2a5f80", [(0, .98), (.04, 1.0), (.4, .98), (.44, 1.0), (.5, .975), (.84, .96), (.9, 1.02), (.93, 1.0), (.92, .93), (.8, .92)], 24)
with k.chat("nuoc"):
    k.tru("#5d97a6", 0, .8, 0, .925, .925, .02, 24)
with k.chat("vai"):  # mái bạt nghiêng quanh đỉnh
    for i in range(8):
        a, b = (i - .5) * TAU / 8, (i + .5) * TAU / 8
        vai2(k, lambda u, v: ((lambda t, r: (math.sin(t) * r, 4.98 - .44 * v - .03 * math.sin(math.pi * u) * v, math.cos(t) * r))(a + (b - a) * u, .95 + .42 * v)), 3, 2, ("#a5352f", "#d0b878")[i % 2])
with k.chat("kim-loai"):
    for i in range(8):
        a = (i + .5) * TAU / 8
        k.ong("#5a6165", [(math.sin(a) * .95, 4.965, math.cos(a) * .95), (math.sin(a) * 1.36, 4.53, math.cos(a) * 1.36)], .014, 5)
    k.vanh("#5a6165", 0, 4.97, 0, .95, .02, canh=24, ngang=5)
    for i in range(4):
        a = (i + .5) * TAU / 4; k.ong("#4f7284", [(math.sin(a) * 1.2, 4.3, math.cos(a) * 1.2), (math.sin(a) * .95, 4.97, math.cos(a) * .95)], .03, 6)
k.xong(dam=.3, tia=2)

k = Khoi("cc-xo")  # xô lật, tâm quay ở gốc toạ độ
with k.chat("nhua"):
    k.tien("#c49a3c", [(-.75, 0), (-.75, .56), (-.72, .59), (-.7, .6), (-.3, .7), (-.27, .725), (-.2, .725), (-.17, .73), (.5, .895), (.6, .92), (.64, .98), (.74, .985), (.75, .96), (.72, .92), (.6, .88), (.45, .85)], 26)
with k.chat("nuoc"):
    k.tru("#5d97a6", 0, .48, 0, .86, .85, .03, 26)
with k.chat("kim-loai"):
    k.vanh("#6b7276", 0, 0, 0, .785, .028, canh=28, ngang=6)
    k.vanh("#6b7276", 0, -.5, 0, .655, .02, canh=28, ngang=5)
    for s in (-1, 1):
        k.ong("#6b7276", [(s * .78, 0, 0), (s * 1.25, 0, 0)], .042, 9); k.hop("#6b7276", s * .81, 0, 0, .04, .26, .26, vat=.02)
        k.ong("#54595c", [(s * 1.02, 0, 0), (s * 1.12, 0, 0)], .07, 9)
        k.hop("#6b7276", s * .74, -.25, 0, .02, .5, .08, rz=s * -.24)
k.xong(dam=.3, tia=2)

k = Khoi("cc-co")  # cây cờ cao 2,8 m, lá cờ mang màu đội
with k.chat("kim-loai"):
    k.tien("#a9aeae", [(0, .038), (1.4, .034), (1.41, .028), (2.8, .025)], 10)
with k.chat("dong"):
    k.tien("#b08d45", [(2.8, .035), (2.83, .04), (2.86, .025), (2.88, .06), (2.92, .055), (2.95, .0)], 12)
la = lambda u, v: (.03 + 1.32 * u, 1.86 + .84 * v - .1 * u * u - .02 * math.sin(u * 6), .11 * u ** .7 * math.sin(u * 7.5 - v * .9))
with k.o("mau"), k.chat("vai"):
    vai2(k, la, 18, 6, TRANG)
with k.chat("vai"):
    k.ong("#cfcfc6", [(.0, 1.85, 0), (.0, 2.71, 0)], .032, 7)
    for s in (-1, 1):  # giọt nước vàng may trên cờ
        P = [(.0, .2)] + [(.13 * math.cos(a), -.05 + .13 * math.sin(a)) for a in np.linspace(.35, -math.pi - .35, 13)]
        V = [la((.62 + x) / 1.32, .5 + y / .84) for x, y in [(0, 0)] + P]
        k.them([(x, y, z + s * .006) for x, y, z in V], [[0, i + 1, (i + 1) % 14 + 1][::-s] for i in range(14)], "#c49a3c")
k.mau_san = {"mau": "#a5352f"}
k.xong(dam=.2, tia=2)

k = Khoi("cc-de")  # đế cờ tròn, bán kính 2,2 m, thấp để bước lên được
with k.o("mau"), k.chat("nhua"):
    for i in range(12):  # vòng phao từng khúc có đường hàn
        A = [(i + t) * TAU / 12 for t in (0, .04, .3, .7, .96, 1)]
        k.ong(TRANG, [(2.0 * math.cos(a), .115, 2.0 * math.sin(a)) for a in A], [.128, .145, .15, .15, .145, .128], 10)
with k.chat("cao-su"):
    k.tru("#4d5256", 0, .03, 0, 1.95, 1.95, .06, 32)
with k.chat("nhua"):
    for i in range(6):  # nan sơn quạt trên thảm
        with k.o("mau"):
            a = i * TAU / 6
            V = [(math.sin(a + d) * r, .066, math.cos(a + d) * r) for r, d in ((.45, -.16), (.45, .16), (1.72, .16), (1.72, -.16))]
            k.them(V, [[3, 2, 1, 0]] if np.cross(np.subtract(V[2], V[3]), np.subtract(V[1], V[3]))[1] > 0 else [[0, 1, 2, 3]], TRANG)
with k.chat("kim-loai"):
    k.tien("#6b7276", [(.05, .32), (.08, .32), (.1, .14), (.24, .08), (.25, .045)], 16)
    with k.chi("gan"):
        for i in range(6):
            k.tru("#33373a", math.sin(i * TAU / 6) * .25, .09, math.cos(i * TAU / 6) * .25, .022, .022, .025, 6)
k.xong(dam=.2, tia=1)

k = Khoi("cc-rao")  # rào phao dài 4,5 m theo trục x
for s in (-2.1, 2.1):
    with k.chat("nhua"):
        k.tien("#d5d8d5", [(.0, .15), (.05, .15), (.08, .1), (.12, .05), (1.0, .045), (1.02, .05)], 12, tam=(s, 0))
        k.tien(VANG, [(1.0, .05), (1.02, .085), (1.1, .1), (1.17, .06), (1.18, 0)], 12, tam=(s, 0))
        k.tien("#a5352f", [(.6, .049), (.72, .0485)], 12, tam=(s, 0), dau=False)
for y in (.42, .82):
    P = [(x, y - .08 * (1 - (x / 2.1) ** 2), 0) for x in np.linspace(-2.1, 2.1, 9)]
    with k.chat("vai"):
        k.ong("#3a5f7a", P, .012, 5)
    with k.chat("nhua"), k.chi("xa"):
        for i in range(9):
            x = -1.76 + i * .44
            k.hop(("#a5352f", "#d8dad4", XANH, "#d8dad4")[(i + int(y * 5)) % 4], x, y - .08 * (1 - (x / 2.1) ** 2), 0, .3, .19, .19)
    with k.chat("nhua"), k.chi("gan"):  # phao quả nhót xâu dây, có gờ đúc
        for i in range(9):
            x = -1.76 + i * .44
            with k.tai(x, y - .08 * (1 - (x / 2.1) ** 2), 0, rz=math.pi / 2):
                k.tien(("#a5352f", "#d8dad4", XANH, "#d8dad4")[(i + int(y * 5)) % 4], [(-.17, .02), (-.165, .045), (-.12, .09), (-.05, .115), (.05, .115), (.12, .09), (.165, .045), (.17, .02)], 8)
k.xong(dam=.2, tia=1, xa=500)

xuat("cuop-co", 12)
