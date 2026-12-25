"""Trượt tuyết đổ dốc: cọc cờ hai bên cổng, ván tuyết, chòi xuất phát mái phủ tuyết, cổng đích.

Chạy: python3 truot_tuyet.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go", trang="hat", xam="kim-loai")
TUYET, GO, DO, VANG, XANH, DEN = "#dfe6ec", "#76553a", "#a5343a", "#c9a046", "#33618f", "#26282b"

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


def dong_tuyet(k, x, y, z, w, h, d, so=9):
    """Đống tuyết gió thổi: mô thoải mép tan vào nền, không phải quả cầu."""
    A = np.linspace(0, TAU, 20, endpoint=False)
    V = [(x, y + h, z)] + [(x + math.cos(a) * w * r * (1 + .12 * math.sin(3 * a + so)), y + h * (1 - r * r) ** 1.4 * (1 + .1 * math.sin(5 * a + so)), z + math.sin(a) * d * r * (1 + .1 * math.sin(2 * a + so))) for r in (.35, .65, .85, 1.0) for a in A]
    with k.chat("hat"):
        k.them(V, [[0, 1 + (i + 1) % 20, 1 + i] for i in range(20)] + [[1 + q * 20 + i, 1 + q * 20 + (i + 1) % 20, 21 + q * 20 + (i + 1) % 20, 21 + q * 20 + i] for q in range(3) for i in range(20)], TUYET)


k = Khoi("ts-coc")  # một cọc cờ cao 1,9 m, cờ hướng +x
with k.chat("nhua"):  # cọc nhựa dẻo có khớp gập, dải phản quang
    k.tien("#8f2f30", [(0, .017), (1.93, .0145), (1.95, .006)], 10)
    k.tien(DEN, [(.12, .024), (.14, .028), (.3, .028), (.32, .024)], 10)
    k.tien("#d5d3c8", [(1.02, .0175), (1.1, .0175)], 10)
with k.chat("vai"):  # tấm cờ cửa hồi, may luồn cọc, bị gió đẩy
    f = lambda v0, v1: lambda u, v: (.01 + .74 * u, 1.19 + .62 * (v0 + (v1 - v0) * v), .03 * u * math.sin(u * 5 + v * 1.5))
    with k.o("mau"):
        vai2(k, f(0, .4), 8, 2, "#ffffff"); vai2(k, f(.6, 1), 8, 2, "#ffffff")
    vai2(k, f(.4, .6), 8, 1, "#e2e2dc")
    k.ong("#e2e2dc", [(.0, 1.18, 0), (.0, 1.82, 0)], .022, 7)
dong_tuyet(k, 0, -.03, 0, .3, .14, .3)
k.mau_san = {"mau": "#a5343a"}
k.xong(dam=.1, tia=2)

k = Khoi("ts-van")  # ván tuyết dài 1,5 m dọc trục z, mặt ván ở y = .1
Z = [-.745, -.735, -.7, -.65, -.58, -.45, -.25, 0, .25, .45, .58, .65, .7, .735, .745]
def dang(z):  # eo thon giữa, hai đầu tròn vểnh
    a = abs(z)
    return (.125 + .022 * min(1, a / .55) ** 2) * (1 if a < .55 else math.sqrt(max(.004, 1 - ((a - .55) / .197) ** 2.3))), .072 + max(0, a - .53) ** 1.6 * 1.0
def lop_van(dy, nguoc):
    V = [(u * dang(z)[0], dang(z)[1] + dy, z) for z in Z for u in (-1, 0, 1)]
    F = [[i * 3 + j, (i + 1) * 3 + j, (i + 1) * 3 + j + 1, i * 3 + j + 1] for i in range(len(Z) - 1) for j in (0, 1)]
    return V, [f[::-1] for f in F] if nguoc else F
m = len(Z); A, B = lop_van(0, 0)[0], lop_van(.014, 0)[0]
with k.o("mau"), k.chat("men"):
    k.them(*lop_van(.014, False), "#ffffff"); k.them(*lop_van(0, True), "#ffffff")
with k.chat("thep"):  # cạnh thép
    for q, d in ((0, 1), (2, -1)):
        k.them([A[i * 3 + q] for i in range(m)] + [B[i * 3 + q] for i in range(m)], [[i, i + 1, m + i + 1, m + i][::d] for i in range(m - 1)], "#83888a")
with k.chat("nhua"):  # giày kẹp: đế, lưng tựa, hai quai có khoá răng
    for z, g in ((-.24, .16), (.24, -.16)):
        with k.tai(0, .087, z, ry=math.pi / 2 + g):
            k.hop(DEN, 0, .012, 0, .115, .022, .27, vat=.008)
            k.hop("#3b3e42", 0, .026, 0, .1, .01, .25, vat=.004)
            for s in (-1, 1):
                k.hop(DEN, s * .056, .035, -.02, .012, .05, .2, vat=.004)
            k.ong(DEN, [(-.06, .05, -.09), (-.05, .075, -.135), (0, .085, -.15), (.05, .075, -.135), (.06, .05, -.09)], .011, 6)
            for dz, h in ((.07, .055), (-.05, .075)):
                k.ong("#3b3e42", [(-.06, .035, dz), (-.045, h, dz), (0, h + .012, dz), (.045, h, dz), (.06, .035, dz)], .017, 6, det=.3)
                with k.chi("gan"):
                    k.hop("#8f9497", .045, h, dz, .02, .014, .03, rz=-.7, vat=.003)
k.mau_san = {"mau": "#2f5f80"}
k.xong(dam=0, tia=1, dat=False)

k = Khoi("ts-leu")  # chòi xuất phát 4 x 3 m, mặt trước +z
with k.chat("go-tron"):
    for i in range(13):  # sàn ván
        k.hop(("#7d5f44", "#6d5139")[i % 2], 0, .22, -1.56 + i * .26, 4.4, .04, .252, vat=.004, lech=.08)
    for z in (-1.5, 0, 1.5):
        k.hop("#5a412c", 0, .1, z, 4.3, .2, .14)
    for x in (-1.95, 1.95):
        for z in (-1.4, 1.4):
            k.tien("#6d4d33", [(.24, .09), (2.62, .08)], 10, tam=(x, z))
        k.ong("#6d4d33", [(x, 2.62, -1.8), (x, 2.62, 1.8)], .08, 8)
        for z in (1.4,):
            k.ong("#6d4d33", [(x, 2.0, z), (x * .72, 2.58, z)], .045, 7)
    k.ong("#6d4d33", [(-2.1, 2.55, 1.4), (2.1, 2.55, 1.4)], .075, 8)
    for z in (-1.4, 1.4):  # vì kèo
        k.ong("#6d4d33", [(0, 2.55, z), (0, 3.75, z)], .06, 7)
        for s in (-1, 1):
            k.ong("#6d4d33", [(s * 2.6, 2.55, z), (0, 3.82, z)], .06, 7)
    for i in range(13):  # vách gỗ tròn chồng
        y = .33 + i * .18
        k.ong(("#80603f", "#745537")[i % 2], [(-2.12, y, -1.4), (2.12, y, -1.4)], .095, 8, lech=.08)
        if i < 11:
            for s in (-1, 1):
                k.ong(("#80603f", "#745537")[i % 2], [(s * 1.95, y + .09, -1.6), (s * 1.95, y + .09, .62)], .095, 8, lech=.08)
with k.chat("go"):  # mái ván
    for s in (-1, 1):
        g = math.atan2(1.33, 2.7)
        k.hop("#5e432e", s * 1.36, 3.2, 0, 3.06, .06, 3.8, rz=-s * g, vat=.006)
with k.chat("hat"):  # lớp tuyết dày trên mái, mép tròn võng
    for s in (-1, 1):
        X = np.linspace(0, 1, 9); Zs = np.linspace(-1.95, 1.95, 13)
        def nong(u, z):
            e = min(1, (1.95 - abs(z)) / .22); f = min(1, (1 - u) / .09)
            return .26 * math.sqrt(max(0, 1 - (1 - e) ** 2)) * math.sqrt(max(0, 1 - (1 - f) ** 2)) * (1 + .12 * math.sin(z * 3 + u * 5))
        V = [(s * 2.78 * u, 3.9 - 1.38 * u + nong(u, z) - .01, z) for u in X for z in Zs]
        k.them(V, [[i * 13 + j, i * 13 + j + 1, (i + 1) * 13 + j + 1, (i + 1) * 13 + j][::s] for i in range(8) for j in range(12)], TUYET)
with k.chat("kinh"), k.chi("gan"):  # băng nhũ
    for i in range(26):
        s = 1 if i % 2 else -1
        k.tien("#c5d6de", [(2.52 - .08 - .16 * ((i * 7) % 5) / 5, .002), (2.54, .016)], 5, tam=(s * 2.7, -1.8 + i * .14))
with k.chat("men"):  # ván dựng vách
    for i, c in enumerate((DO, XANH, VANG, "#3c7a5a")):
        with k.tai(-1.2 + i * .8, 1.12, -1.17, rx=-.09):
            P = [(.14 * math.cos(a), .74 * math.sin(a) if abs(math.sin(a)) > .99 else (.6 * np.sign(math.sin(a)) + .15 * math.sin(a))) for a in np.linspace(0, TAU, 24, endpoint=False)]
            V = [(x, y, z) for z in (.012, -.012) for x, y in P]
            k.them(V, [list(range(24)), list(range(47, 23, -1))] + [[24 + j, 24 + (j + 1) % 24, (j + 1) % 24, j] for j in range(24)], c)
            k.hop(DEN, 0, .22, .03, .2, .1, .05).hop(DEN, 0, -.22, .03, .2, .1, .05)
with k.chat("go-tron"):
    k.hop("#5a412c", 0, 2.32, 1.5, 1.9, .34, .05, vat=.008)
chu(k, "XUẤT PHÁT", 0, 2.32, 1.53, .18, "#e0dccb", 1.7, day=.012)
for x, z, w in ((-2.2, 1.5, .55), (2.2, 1.45, .5), (2.3, -1.3, .55), (-2.3, -1.3, .5)):
    dong_tuyet(k, x, -.02, z, w, .34, w * .55, x)
k.xong(dam=.2, tia=5, xa=1800)

k = Khoi("ts-dich")  # cổng đích rộng 12 m bằng hai cây kẹo và băng rôn
for s in (1, -1):
    with k.chat("son"):  # trụ sọc xoắn đỏ trắng
        n, h = 24, 38
        V = [(s * 6 + math.cos(a * TAU / n) * .19, i * 4.5 / h, math.sin(a * TAU / n) * .19) for i in range(h + 1) for a in range(n)]
        for q, c in ((0, "#a5343a"), (1, "#dcdcd6")):
            k.them(V, [[i * n + a, (i + 1) * n + a, (i + 1) * n + (a + 1) % n, i * n + (a + 1) % n] for i in range(h) for a in range(n) if ((a + i * 2) % n // 4) % 2 == q], c)
        k.tien(VANG, [(4.44, .22), (4.52, .24), (4.56, .16), (4.62, .2), (4.75, .29), (4.9, .26), (5.05, .06), (5.07, 0)], 14, tam=(s * 6, 0))
    with k.chat("thep"):
        for z in (-1, 1):  # dây chằng
            k.ong("#7d8385", [(s * 6, 4.3, 0), (s * 6.6, .05, z * .72)], .008, 4)
    dong_tuyet(k, s * 6, -.03, 0, .85, .4, .8, s)
with k.chat("vai"):  # băng rôn căng dây, hơi võng, hai đầu ca rô
    vo_ = lambda u: -.1 * (1 - (2 * u - 1) ** 2)
    vai2(k, lambda u, v: (-5.6 + 11.2 * u, 3.35 + .92 * v + vo_(u), .05 * math.sin(u * 17) * (1 - .4 * v)), 72, 6, lambda i, j: (DO if 18 <= i < 54 else ("#dcdcd6", DEN)[(i // 2 + j) % 2]))
with k.chat("nhua"):
    for v in (0, 1):
        k.ong("#3a3d40", [(-5.95, 3.36 + .94 * v, 0)] + [(-5.6 + 11.2 * u, 3.35 + .92 * v + vo_(u), .05 * math.sin(u * 17) * (1 - .4 * v)) for u in np.linspace(0, 1, 25)] + [(5.95, 3.36 + .94 * v, 0)], .014, 4)
for ry in (0, math.pi):
    with k.tai(0, 3.72, 0, ry=ry):
        chu(k, "ĐÍCH", 0, 0, .06, .52, "#e4e0d2", 4, day=.004)
k.xong(dam=.1, tia=2)

xuat("truot-tuyet", 12)
