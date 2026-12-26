"""Băng Vịt Vàng: tượng vịt khổng lồ, mũ vịt, phao vịt, bao cát, cờ, và chiếc Xe Vịt lái được.

Chạy: python3 vit_vang.py  rồi  python3 dong_goi.py
"""
from nhe import *
import con_vat

don_canh()
mac_dinh(nau="go-tron", be="tranh", xam="kim-loai", vang="nhua")
VANG, VANG2, CAM, DEN, TRANG, GO_, CAT, CAT2 = "#dcae2c", "#cf9f25", "#c9682a", "#18181b", "#dcdad0", "#76553a", "#a89a74", "#978a66"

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


def nan_da(k, khoi, luoi, chat="nhua", giu=.3, muot=8, o="goc"):
    """Nặn một khối liền rồi vẽ bằng một chất liệu."""
    with k.chat(chat), k.o(o):
        k.nan(khoi, luoi=luoi, giu=giu, muot=muot)


def mieng_vat(k, V, c, c2, day):
    """Tấm cong có bề dày từ lưới điểm hàng x cột."""
    h, m = len(V), len(V[0]); P = [p for r in V for p in r]
    F = [[i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1] for i in range(h - 1) for j in range(m - 1)]
    k.them(P, F, c); k.them([(x, y - day, z) for x, y, z in P], [f[::-1] for f in F], c2)
    vien = [j for j in range(m)] + [i * m + m - 1 for i in range(1, h)] + [(h - 1) * m + j for j in range(m - 2, -1, -1)] + [i * m for i in range(h - 2, 0, -1)]
    n = len(vien); Q = [P[i] for i in vien] + [(P[i][0], P[i][1] - day, P[i][2]) for i in vien]
    k.them(Q, [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)], c)


def dau_vit(k, x, y, z, r, mau=VANG, o="goc", than=()):
    """Đầu vịt cao su đúc: má phồng, trán dốc, mỏ hai mảnh hơi hếch, mắt sơn nhỏ hai bên. than: các khối nặn liền với đầu."""
    K = [((x, y, z), (r * .97, r * .93, r), 0, mau), ((x, y - r * .22, z + r * .25), (r * .9, r * .66, r * .78), 0, mau),
         ((x, y + r * .82, z - r * .32), (r * .16, r * .3, r * .3), 0, mau)] + list(than)
    nan_da(k, K, r * .085, giu=.3, muot=6, o=o)
    with k.chat("nhua"):
        def mo(dai, rong, y0, hech, day, c, c2):
            H = []
            for t in np.linspace(0, 1, 7):
                w = rong * (1 - .25 * t) * math.sqrt(max(.02, 1 - max(0, (t - .45) / .55) ** 2))
                H.append([(x + r * w * u, y + r * (y0 + hech * t ** 2 + .13 * (1 - t) * (1 - u * u)), z + r * (.72 + dai * t - .16 * u * u * (1 - t))) for u in np.linspace(-1, 1, 7)])
            mieng_vat(k, H, c, c2, day * r)
        mo(.78, .52, -.10, .12, .07, CAM, "#a34e1e")
        mo(.62, .44, -.25, -.02, .07, "#b85c24", "#a34e1e")
    for s in (-1, 1):
        n = np.array((s * .56, .24, .72)); n /= np.linalg.norm(n)
        with k.tai(x + n[0] * r * .94, y + n[1] * r * .9, z + n[2] * r * .97, ry=math.atan2(n[0], n[2])), k.tai(rx=-.2):
            with k.chat("men"):
                k.cau(TRANG, 0, 0, 0, r * .15, r * .18, r * .05, 2).cau(DEN, 0, 0, r * .025, r * .10, r * .13, r * .042, 2)
                with k.chi("gan"):
                    k.cau(TRANG, r * .03, r * .05, r * .062, r * .025, r * .03, r * .012, 1)

def than_vit(x, y, z, s, mau):
    """Các khối nặn thân vịt cao su: bụng, ngực, cổ, cánh cụp, đuôi vểnh; s là cỡ."""
    return [((x, y, z), (s * .98, s * .76, s * 1.12), 0, mau), ((x, y + s * .12, z + s * .5), (s * .82, s * .7, s * .66), 0, mau), ((x, y + s * .55, z + s * .55), (s * .55, s * .55, s * .5), 0, mau),
            ((x, y + s * .3, z - s * .92), (s * .42, s * .26, s * .42), 0, mau), ((x, y + s * .5, z - s * 1.16), (s * .24, s * .2, s * .26), 0, mau)] + [
            ((x + q * s * .86, y + s * .15, z - s * .1), (s * .2, s * .42, s * .66), q * .15, mau) for q in (-1, 1)] + [((x + q * s * .88, y + s * .34, z - s * .62), (s * .12, s * .18, s * .3), 0, mau) for q in (-1, 1)]


k = Khoi("vit-khong-lo")  # tượng vịt cao su cao 5,4 m ngồi trên bệ thùng gỗ
for i in range(3):  # thùng gỗ ván ghép, nẹp chéo, đinh
    for j in range(3):
        x, z = -1.4 + i * 1.4, -1.4 + j * 1.4
        with k.chat("go-tron"):
            k.hop("#54402e", x, .45, z, 1.28, .86, 1.28)
            for q in range(5):
                c = (GO_, "#6b4c33", "#80603f")[(q + i + j) % 3]
                k.hop(c, x - .54 + q * .27, .885, z, .262, .03, 1.36, vat=.004, lech=.08)
                for s in (-1, 1):
                    if (s > 0 and j == 2) or (s < 0 and j == 0):
                        k.hop(c, x, .1 + q * .175, z + s * .66, 1.36, .168, .03, vat=.004, lech=.08)
                    if (s > 0 and i == 2) or (s < 0 and i == 0):
                        k.hop(c, x + s * .66, .1 + q * .175, z, .03, .168, 1.36, vat=.004, lech=.08)
            for s in (-1, 1):
                for a in (-.6, .6):
                    if (s > 0 and j == 2) or (s < 0 and j == 0):
                        k.hop("#5f4430", x + a, .45, z + s * .685, .12, .88, .025, vat=.004)
                    if (s > 0 and i == 2) or (s < 0 and i == 0):
                        k.hop("#5f4430", x + s * .685, .45, z + a, .025, .88, .12, vat=.004)
dau_vit(k, 0, 4.13, .75, 1.12, than=than_vit(0, 2.12, -.1, 1.72, VANG))
with k.chat("nhua"), k.chi("gan"):  # đường hàn ghép hai nửa, van hơi
    k.tru("#b88c20", 1.0, 1.35, -1.35, .09, .09, .1, 12)
with k.chat("vai"):  # khăn đỏ buộc cổ
    A = np.linspace(0, TAU, 41)
    k.ong("#a5302c", [(1.0 * math.sin(a), 3.24 - .16 * math.cos(a) + .02 * math.sin(a * 9), .78 + 1.0 * math.cos(a)) for a in A], .15, 9, det=.8)
    for s in (-1, 1):
        vai2(k, lambda u, v: (s * (.05 + v * .34) + (u - .5) * (.16 + .3 * v), 3.05 - .62 * v, 1.86 + .06 * math.sin(u * 7 + v * 3) + .03 * v), 5, 4, "#a5302c")
    k.cau("#8f2826", 0, 3.07, 1.86, .15, .13, .11, 2)
with k.chat("dong"):
    k.tien("#b08d45", [(2.68, .22), (2.7, .225), (2.78, .19), (2.92, .16), (3.0, .09), (3.03, 0)], 16, tam=(0, 1.93))
nhe_xong(k, dam=.4, tia=6)

k = Khoi("mu-vit")  # mũ trùm đầu vịt, gốc ở giữa đầu người
with k.chat("long"):
    k.tien(VANG, [(-.175, .2, .205, 0, -.03), (-.16, .222, .228, 0, -.03), (-.1, .232, .243, 0, -.03), (0, .238, .25, 0, -.03), (.12, .222, .232, 0, -.03), (.21, .165, .175, 0, -.03), (.265, .09, .1, 0, -.035), (.29, .02, .02, 0, -.04)], 18)
    for a in (-.5, 0, .5):
        k.ong(VANG2, [(a * .05, .27, -.04), (a * .12, .35, -.06), (a * .22, .39, -.1)], [.03, .024, .004], 6)
with k.chat("vai", co=.25):
    k.tien(VANG2, [(-.185, .205, .21, 0, -.03), (-.15, .23, .235, 0, -.03)], 18, dau=False)
    for y0, d, rong, c in ((.035, .17, .13, CAM), (.0, .13, .11, "#a34e1e")):  # mỏ vải nhồi
        H = [[(rong * u * (1 - .2 * t) * math.sqrt(max(.02, 1 - max(0, (t - .4) / .6) ** 2)), y0 + .03 * (1 - t) * (1 - u * u) + .02 * t * t, .185 + d * t + .03 * (1 - u * u) * (1 - t)) for u in np.linspace(-1, 1, 7)] for t in np.linspace(0, 1, 6)]
        mieng_vat(k, H, c, "#a34e1e", .024)
with k.chat("nhua"):
    for s in (-1, 1):
        k.cau(TRANG, s * .1, .13, .186, .04, .047, .02, 2).cau(DEN, s * .1, .13, .197, .026, .032, .015, 1)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("phao-vit")  # phao bơi hình vịt đeo ngang bụng, gốc ở tâm phao
with k.chat("nhua"):
    A = np.linspace(0, TAU, 40, endpoint=False); B = np.linspace(0, TAU, 12, endpoint=False)
    f = lambda a, b, r=.12: ((.33 + (r - .005 * max(0, -math.cos(b)) * math.sin(a * 24) ** 2) * math.cos(b)) * math.sin(a), r * .95 * math.sin(b), (.33 + r * math.cos(b)) * math.cos(a))
    k.them([f(a, b) for a in A for b in B], [[i * 12 + j, ((i + 1) % 40) * 12 + j, ((i + 1) % 40) * 12 + (j + 1) % 12, i * 12 + (j + 1) % 12] for i in range(40) for j in range(12)], VANG)
    k.vanh(VANG2, 0, 0, 0, .451, .004, canh=36, ngang=3)
    H = [[(.09 * u * (1 - .85 * t), .06 + .13 * t + .02 * (1 - u * u), -.38 - .23 * t) for u in (-1, -.5, 0, .5, 1)] for t in (0, .35, .7, 1)]
    mieng_vat(k, [r[::-1] for r in H], VANG, VANG2, .03)
    with k.chi("gan"):
        k.ong(TRANG, [f(2.2, .9), f(2.2, .9, .145)], .011, 7)
dau_vit(k, 0, .36, .47, .118, than=[((0, .02, .36), (.1, .1, .09), 0, VANG), *[((0, .08 + i * .04, .385 + i * .015), (.085 - i * .002, .07, .08 - i * .002), 0, VANG) for i in range(6)]])
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("bao-cat")  # ụ bao cát dài 3 m cao 1 m để núp
def mot_bao(x, y, z, w, h, d, c, lac):
    """Bao đay xẹp, hai đầu khâu dẹt có tai, mặt nhàu."""
    n, m = 9, 12; V = []
    for i in range(n):
        u = -1 + 2 * i / (n - 1); e = max(.0, 1 - abs(u) ** 3.2)
        for j in range(m):
            a = j * TAU / m; cs, sn = math.cos(a), math.sin(a)
            r = 1 + .035 * math.sin(5 * u + 3 * a + lac * 9)
            V.append((x + u * w * .5, y + h * .5 * np.sign(sn) * abs(sn) ** .75 * (.10 + .9 * e ** .6) * r - .02 * abs(u) ** 3, z + d * .5 * np.sign(cs) * abs(cs) ** .8 * (.82 + .18 * e) * r + lac * .02 * u))
    k.them(V, [[i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(n - 1) for j in range(m)] + [list(range(m)), list(range((n - 1) * m, n * m))[::-1]], c, lech=.07)
with k.chat("vai", co=.9):
    for h, n in ((0, 5), (1, 5), (2, 4), (3, 3)):
        for i in range(n):
            x = (i - (n - 1) / 2) * (.57 if h == 1 else .615)
            mot_bao(x, .125 + h * .235, rng.uniform(-.03, .03), .66, .27, .5 - .02 * h, (CAT, CAT2, "#a19270")[(i * 2 + h) % 3], rng.uniform(-1, 1))
nhe_xong(k, dam=.4, tia=4)

k = Khoi("co-vit")  # cờ phe: vải tô màu được
with k.chat("go-tron", huong="y"):
    k.tien("#8d7a5c", [(0, .068), (.1, .062), (5.2, .042)], 10)
with k.chat("kim-loai"):
    k.tien("#6b7276", [(0, .1), (.02, .1), (.05, .08), (.3, .075), (.32, .066)], 12)
nan_da(k, [((0, 5.28, 0), (.1, .08, .13), 0, VANG), ((0, 5.4, .08), (.075, .07, .075), 0, VANG), ((0, 5.33, -.13), (.05, .04, .06), 0, VANG), ((0, 5.39, .165), (.04, .015, .04), 0, CAM)], .018, giu=.4)
la = lambda u, v: (.05 + 1.96 * u, 5.0 - 1.5 * v - .12 * u * u + .05 * u * math.sin(v * 5), .2 * u ** .7 * math.sin(u * 7 - v * 1.2))
with k.o("mau"), k.chat("vai"):
    vai2(k, la, 18, 8, "#ffffff")
with k.chat("vai"), k.chi("gan"):  # dây buộc mép cờ
    for v in (.02, .34, .66, .98):
        k.vanh("#d8d5c8", .01, 5 - 1.5 * v, 0, .06, .009, canh=12, ngang=4)
with k.chat("vai"):  # hình vịt may trên cờ
    P = [(-.42, .02), (-.3, .1), (-.12, .06), (.02, .1), (.04, .26), (.14, .36), (.27, .34), (.33, .25), (.46, .2), (.33, .16), (.28, .1), (.34, -.04), (.28, -.2), (.1, -.28), (-.15, -.27), (-.32, -.16)]
    for s in (-1, 1):
        V = [la((1.0 + x) / 1.96, .5 - y / 1.5) for x, y in [(.05, -.06)] + P]
        n = len(P); k.them([(x, y, z + s * .008) for x, y, z in V], [[0, i + 1, (i + 1) % n + 1][::-s] for i in range(n)], VANG)
k.mau_san = {"mau": "#33618f"}
nhe_xong(k, dam=.2, tia=2)

k = Khoi("xe-vit")  # Xe Vịt: thân vịt cao su, ghế hở, người lái ngồi sau đầu vịt
with k.o("mau"), k.chat("men"):
    # vỏ thân ghép dọc: đáy thuyền bo, miệng khoang lái hở có gờ
    n = 36; A = np.linspace(0, TAU, n, endpoint=False)
    def vanh_than(y, rx, rz, z0=-.15, vu=2.5):
        return [(np.sign(math.sin(a)) * abs(math.sin(a)) ** (2 / vu) * rx, y + .16 * max(0, -math.cos(a)) ** 4 * (y > .9), z0 + np.sign(math.cos(a)) * abs(math.cos(a)) ** (2 / vu) * rz) for a in A]
    H = [(.42, .5, 1.25), (.46, .62, 1.45), (.6, .8, 1.7), (.8, .88, 1.82), (.98, .88, 1.84), (1.1, .82, 1.76), (1.16, .74, 1.62), (1.17, .66, 1.45), (1.13, .62, 1.3)]
    V = [p for y, a, b in H for p in vanh_than(y, a, b)]
    k.them(V, [[r * n + i, r * n + (i + 1) % n, (r + 1) * n + (i + 1) % n, (r + 1) * n + i] for r in range(len(H) - 1) for i in range(n)] + [list(range(n))[::-1]], "#ffffff")
with k.chat("nhua"):
    k.them(vanh_than(.9, .63, 1.32), [list(range(n))], "#2b2723")
dau_vit(k, 0, 1.62, 1.12, .56, "#ffffff", o="mau", than=[((0, 1.12, 1.06), (.5, .36, .46), 0, "#ffffff"), ((0, 1.02, 1.0), (.66, .22, .62), 0, "#ffffff")])
for s in (-1, 1):  # cánh đúc nổi ba lớp lông, vểnh sau
    nan_da(k, [((s * .92, .98, -.25), (.13, .3, .62), 0, "#ffffff"), ((s * .97, 1.04, -.72), (.1, .22, .42), 0, "#ffffff"), ((s * 1.0, 1.14, -1.05), (.08, .13, .28), 0, "#ffffff"), ((s * .99, .84, -.8), (.08, .12, .32), 0, "#ffffff")], .055, "men", .35, o="mau")
nan_da(k, [((0, 1.08, -1.75), (.42, .16, .34), 0, "#ffffff"), ((0, 1.24, -2.0), (.27, .12, .26), 0, "#ffffff"), ((0, 1.4, -2.16), (.13, .1, .15), 0, "#ffffff")], .05, "men", .35, o="mau")
with k.chat("thep"):  # viền đèn, ốp gầm, tay vịn
    for s in (-1, 1):
        with k.tai(s * .5, .82, 1.55, ry=s * .35, rx=math.pi / 2):
            k.vanh("#a9aeb0", 0, .01, 0, .115, .016, canh=18, ngang=5)
    k.ong("#a9aeb0", [(-.62, .6, 1.38), (-.35, .6, 1.62), (.35, .6, 1.62), (.62, .6, 1.38)], .035, 8)
    k.ong("#a9aeb0", [(-.62, .6, -1.68), (-.35, .6, -1.9), (.35, .6, -1.9), (.62, .6, -1.68)], .035, 8)
with k.o("sang"), k.chat("kinh"):
    for s in (-1, 1):
        k.cau("#e8dcae", s * .5, .82, 1.56, .105, .105, .05, 2).cau("#b03428", s * .5, .82, -1.87, .09, .06, .04, 1)
with k.chat("nhua"):  # ghế băng may múi
    for i in range(5):
        k.hop("#7d2c28", -.4 + i * .2, 1.06, -.5, .197, .18, .8, vat=.04)
        k.hop("#7d2c28", -.4 + i * .2, 1.44, -.98, .197, .74, .15, rx=-.15, vat=.04)
with k.chat("nhua"):
    with k.tai(0, 1.55, .22, rx=1.0):
        k.vanh(DEN, 0, 0, 0, .19, .017, canh=24, ngang=6)
        for a in range(3):
            k.hop("#54595c", math.sin(a * TAU / 3) * .09, 0, math.cos(a * TAU / 3) * .09, .03, .012, .18, ry=a * TAU / 3, vat=.004)
        k.tru(DEN, 0, 0, 0, .045, .05, .03, 12)
    k.ong(DEN, [(0, 1.55, .22), (0, 1.2, .5)], .025, 7)
    k.hop("#2b2723", 0, 1.08, .55, 1.0, .2, .3, rx=.3, vat=.03)
    k.hop("#33373a", 0, .4, -.1, 1.2, .14, 2.7, vat=.03)
k.mau_san = {"mau": "#dcae2c"}
nhe_xong(k, dam=.25, tia=4)
k = Khoi("xo-nuoc")
with k.chat("nhua"), k.chi("gan"):
    k.tien("#35708f", [(-.16, 0), (-.16, .122), (-.15, .13), (-.145, .131), (.05, .172), (.055, .177), (.075, .179), (.08, .176), (.14, .188), (.145, .2), (.168, .203), (.175, .197), (.165, .187), (.1, .175)], 22)
    for s in (-1, 1):
        k.hop("#35708f", s * .198, .145, 0, .03, .06, .05, vat=.008)
with k.chat("nuoc"), k.chi("gan"):
    k.tru("#6d9aa8", 0, .1, 0, .176, .176, .006, 22)
with k.chat("thep"):
    k.ong("#8d9295", [(.205 * math.cos(a), .15 + .205 * math.sin(a), 0) for a in np.linspace(0, math.pi, 13)], .0045, 5)
with k.chat("nhua"):
    k.ong("#d8d5c8", [(-.045, .35, 0), (0, .356, 0), (.045, .35, 0)], .014, 7)
with k.chi("xa"), k.chat("nhua"):
    con_vat.tien_tho(k, "#35708f", [(-.16, 0), (-.16, .126), (.05, .172), (.075, .181), (.14, .19), (.165, .203), (.172, .198), (.166, .187), (.1, .175)], 20)
    con_vat.tien_tho(k, "#6d9aa8", [(.103, .176), (.103, 0)], 20)
k.xong(dam=.2, tia=1, dat=False, xa=560)

k = Khoi("bong-nuoc")
with k.o("mau"), k.chat("nhua"), k.chi("gan"):  # bóng cao su đựng nước: đáy trĩu, cổ thắt, miệng loe
    k.tien("#ffffff", [(-1.05, 0), (-1.03, .22), (-.95, .48), (-.75, .77), (-.45, .96), (-.12, 1.0), (.25, .93), (.55, .75), (.8, .48), (.95, .24), (1.02, .11), (1.06, .085), (1.1, .1), (1.17, .19), (1.18, .17)], 22)
    k.vanh("#ffffff", 0, 1.05, 0, .09, .035, canh=14, ngang=5)
with k.o("mau"), k.chat("nhua"), k.chi("xa"):
    con_vat.tien_tho(k, "#ffffff", [(-1.05, 0), (-.95, .48), (-.75, .77), (-.45, .96), (-.12, 1.0), (.25, .93), (.55, .75), (.8, .48), (1.02, .115), (1.17, .19), (1.12, 0)], 22)
k.mau_san = {"mau": "#33739a"}
k.xong(dam=0, tia=1, dat=False, xa=460)
k = Khoi("thuyen-vit")  # Thuyền đạp vịt: vịt trắng to, khoang hở hai ghế, mái che sọc
def vanh_than(y, rx, rz, vu=2.4, n=40):
    return [(np.sign(math.sin(a)) * abs(math.sin(a)) ** (2 / vu) * rx, y, -.1 + np.sign(math.cos(a)) * abs(math.cos(a)) ** (2 / vu) * rz) for a in np.linspace(0, TAU, n, endpoint=False)]
H = [(-.35, .8, .8), (-.32, .95, .98), (-.1, 1.36, 1.38), (.12, 1.52, 1.54), (.38, 1.6, 1.6), (.54, 1.57, 1.57), (.6, 1.48, 1.48), (.58, 1.36, 1.36), (.3, 1.33, 1.33)]
with k.o("mau"), k.chat("men"):
    V = [p for y, a, b in H for p in vanh_than(y, a, b)]
    k.them(V, [[r * 40 + i, r * 40 + (i + 1) % 40, (r + 1) * 40 + (i + 1) % 40, (r + 1) * 40 + i] for r in range(8) for i in range(40)] + [list(range(40))[::-1]], "#ffffff")
with k.chat("nhua"):  # đệm va quanh mạn, sàn gai
    k.ong("#2d4a5e", vanh_than(.3, 1.6, 1.6) + vanh_than(.3, 1.6, 1.6)[:1], .045, 6)
    k.them(vanh_than(.34, 1.35, 1.35), [list(range(40))], "#8d8a80")
dau_vit(k, 0, 2.05, 1.58, .46, "#ffffff", o="mau", than=[((0, .55, 1.12), (.62, .3, .4), 0, "#ffffff"), ((0, .75, 1.25), (.42, .34, .34), 0, "#ffffff")] + [((0, .95 + i * .13, 1.36 + .15 * math.sin(i * .22)), (.34 - i * .008, .24, .3 - i * .003), 0, "#ffffff") for i in range(8)])
for s in (-1, 1):
    with k.chat("men"), k.o("mau"):
        k.nan([((s * 1.44, .64, -.3), (.15, .3, .8), 0, "#ffffff"), ((s * 1.5, .74, -.85), (.11, .22, .5), 0, "#ffffff"), ((s * 1.52, .86, -1.22), (.08, .13, .3), 0, "#ffffff")], luoi=.07, giu=.35)
with k.chat("men"), k.o("mau"):
    k.nan([((0, .6, -1.6), (.55, .16, .3), 0, "#ffffff"), ((0, .78, -1.85), (.36, .13, .25), 0, "#ffffff"), ((0, 1.0, -2.14), (.2, .13, .26), 0, "#ffffff")], luoi=.06, giu=.35)
with k.chat("nhua"):
    for s in (-1, 1):  # ghế đúc, bàn đạp
        k.hop("#8f3a32", s * .5, .72, -.55, .78, .1, .72, vat=.04).hop("#8f3a32", s * .5, 1.12, -.95, .78, .72, .09, rx=-.14, vat=.04)
        k.hop("#6f6c64", s * .5, .5, -.6, .5, .36, .5, vat=.02)
        k.ong("#54595c", [(s * .5 - .25, .62, .55), (s * .5 + .25, .62, .55)], .018, 6)
        for q in (-1, 1):
            k.hop("#232426", s * .5 + q * .17, .62 + q * .08, .55 + q * .06, .12, .025, .09, vat=.006)
    k.ong(DEN, [(0, .36, .62), (0, 1.18, .5)], .03, 7)
    with k.tai(0, 1.2, .5, rx=1.0):
        k.vanh(DEN, 0, 0, 0, .19, .016, canh=22, ngang=6)
        k.hop("#54595c", 0, 0, 0, .36, .014, .03, vat=.004)
with k.chat("thep"):
    for s in (-1, 1):
        for z in (-1.15, .8):
            k.ong("#a9aeb0", [(s * 1.12, .5, z), (s * 1.12, 2.45, z), (s * 1.05, 2.52, z), (0, 2.6, z)], .022, 7)
        k.ong("#a9aeb0", [(s * 1.12, 2.45, -1.28), (s * 1.12, 2.45, .98)], .02, 6)
with k.chat("vai"):
    vai2(k, lambda u, v: (-1.26 + 2.52 * u, 2.63 - .15 * (2 * u - 1) ** 2 - .02 * math.sin(math.pi * v * 2) ** 2, 1.0 - 2.3 * v), 12, 6, lambda i, j: ("#c9862e", "#ddd3b8")[i // 2 % 2])
    for z in (1.0, -1.3):
        vai2(k, lambda u, v: (-1.26 + 2.52 * u, 2.63 - .15 * (2 * u - 1) ** 2 - v * (.07 + .06 * abs(math.sin(u * 6 * math.pi))), z), 48, 1, lambda i, j: ("#c9862e", "#ddd3b8")[i // 8 % 2])
k.mau_san = {"mau": "#dddbd2"}
nhe_xong(k, dam=.25, tia=4)
k = Khoi("long-vit")  # cọng lông vịt vàng dựng nghiêng
with k.chat("vai"):  # phiến lông hai bên sống, mép xẻ tơ
    T = np.linspace(0, 1, 34)
    song = lambda t: np.array((.05 + .2 * t + .05 * t * t, .06 + .76 * t, -.01 - .05 * t * t))
    for s in (-1, 1):
        V = []
        for i, t in enumerate(T):
            w = .125 * math.sin(math.pi * min(1, t * .93 + .07)) ** .55 * (1 - .15 * (i % 4 == 0)) * (1 if t < .97 else .4)
            g = song(t); V += [g, g + (s * w * .55, w * .5, .02), g + (s * w, w * 1.05, .008)]
        F = [[i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3] for i in range(33) for j in (0, 1)]
        C = np.array([mau((VANG2, VANG, "#ecd07a")[j]) for _ in T for j in range(3)])
        k.them(V, F if s > 0 else [f[::-1] for f in F], C); k.them(V, [f[::-1] for f in F] if s > 0 else F, C)
    for i in range(9):  # tơ mềm ở gốc
        a = i * 2.4; k.la("#ecdca8", song(.02 + .012 * i), (math.cos(a), .5, math.sin(a) * .6), .12, .012, None, .5, dot=2)
with k.chat("nhua"):
    k.ong("#e2d3a4", [(-.03, -.02, -.01)] + [tuple(song(t)) for t in (0, .3, .6, .85, 1)], [.012, .012, .009, .006, .004, .002], 7)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("dong-cat")  # đụn cát lòi góc ván sơn vàng
n, m = 36, 12; V, C = [(.05, .46, 0)], [mau("#cdb585")]
for r in range(1, m + 1):
    for i in range(n):
        a, t = i * TAU / n, r / m
        R1 = .86 * (1 + .1 * math.sin(2 * a + .6) + .06 * math.sin(5 * a)); x, z = .1 * (1 - t) + math.cos(a) * R1 * t * 1.02, math.sin(a) * R1 * t * .88
        y = .46 * (.5 + .5 * math.cos(math.pi * t)) ** .85 + .012 * math.sin(x * 38 + 5 * math.sin(z * 5)) * (1 - t) + .012 * math.sin(a * 11 + r)* (1 - t)
        V.append((x, y - .02 * t, z)); C.append(mau("#cdb585") * (.92 + .1 * math.sin(x * 9 + z * 7)))
with k.chat("hat"):
    k.them(V, [[0, 1 + (i + 1) % n, 1 + i] for i in range(n)] + [[1 + (r - 1) * n + i, 1 + (r - 1) * n + (i + 1) % n, 1 + r * n + (i + 1) % n, 1 + r * n + i] for r in range(1, m) for i in range(n)], np.array(C))
with k.chat("go-tron"), k.tai(.05, .5, -.05, rx=-.35, rz=.3):  # hai mảnh ván sơn vàng bong tróc, gãy đầu
    k.hop("#c79a35", -.17, 0, 0, .32, .56, .045, vat=.006, lech=.05).hop("#b88c30", .17, -.03, 0, .32, .5, .045, vat=.006, lech=.05)
    k.hop("#8a6a30", 0, .1, -.04, .66, .09, .035, vat=.005)
    with k.chi("gan"), k.chat("kim-loai"):
        for x in (-.24, -.08, .1, .25):
            k.cau("#5b5f60", x, .1, .024, .012, .012, .006, 1)
for x, z, r in ((.62, .35, .07), (-.55, .42, .05), (.4, .52, .04)):
    with k.chat("da"):
        k.nan([((x, .03, z), (r, r * .6, r * .8), .3, "#8f8878"), ((x + r * .4, .02, z), (r * .7, r * .5, r * .7), 0, "#8f8878")], luoi=r * .2, giu=.25)
nhe_xong(k, dam=.2, tia=4)

k = Khoi("cong-vit")  # cổng công viên: hai cột sọc, vòm vàng, đầu vịt giữa vòm, dây đèn
for s in (-1, 1):
    with k.chat("be-tong"):
        k.hop("#99958b", s * 2.6, .14, 0, .74, .28, .74, vat=.02)
    with k.chat("son"):
        k.tien("#c9b98e", [(.28, .33), (.36, .33), (.4, .27), (3.4, .25), (3.44, .3), (3.52, .32), (3.58, .28), (3.6, .1)], 20, tam=(s * 2.6, 0))
        for i in range(4):
            k.tien("#a5352f", [(.62 + i * .72, .2715 - i * .004), (.98 + i * .72, .2695 - i * .004)], 20, tam=(s * 2.6, 0), dau=False)
    with k.o("sang"), k.chat("kinh"):
        k.cau("#ecd9a0", s * 2.6, 3.8, 0, .24, .24, .24, 2)
    with k.chat("dong"):
        k.vanh("#9a7a42", s * 2.6, 3.62, 0, .15, .03, canh=16, ngang=5)
with k.chat("kim-loai"):  # vòm giàn ống hai tầng
    vom = lambda r, h, z: [(r * math.cos(a), 3.35 + h * math.sin(a), z) for a in np.linspace(.0, math.pi, 21)]
    A = [vom(2.75, 1.82, z) for z in (-.14, .14)] + [vom(2.45, 1.5, z) for z in (-.14, .14)]
    for q in A:
        k.ong("#c79a35", q, .035, 7)
    for a, b in ((0, 1), (1, 3), (3, 2), (2, 0)):
        k.ong("#a8822e", [A[(a, b)[i % 2]][i] for i in range(21)], .014, 4)
with k.chat("son"):  # bảng tên cong theo vòm, treo dưới giàn
    k.hop("#2f4f63", 0, 4.3, .02, 3.3, .56, .08, vat=.015)
    k.hop("#c79a35", 0, 4.3, .0, 3.4, .66, .06, vat=.015)
    for x in (-1.2, 1.2):
        k.ong("#54595c", [(x, 4.6, 0), (x, 4.86, 0)], .015, 5)
chu(k, "CÔNG VIÊN VỊT", 0, 4.3, .065, .27, "#e6dfc6", 3.0, day=.03)
dau_vit(k, 0, 5.48, .03, .66, than=[((0, 5.1, -.02), (.5, .3, .42), 0, VANG)])
with k.chat("nhua"), k.chi("gan"):
    k.ong("#1d1d1f", [(x * 1.02, y + .05, .2) for x, y, z in A[1][1:-1]], .009, 3)
with k.o("sang"), k.chat("kinh"):
    for x, y, z in A[1][1:-1]:
        k.cau("#f0dca0", x * 1.02, y + .0, .22, .05, .06, .05, 1)
nhe_xong(k, dam=.25, tia=4)

xuat("vit-vang", 1.4)
