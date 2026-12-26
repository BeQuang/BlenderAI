"""Đảo Thể Thao: sân pickleball, vợt, bóng lỗ, sân và cột bóng rổ, máng trượt ván, ván trượt, bậc trượt,
nhà câu lạc bộ, đài đuốc, cổng ba quả bóng, xe nước mía.

Chạy: python3 dao_the_thao.py  rồi  python3 dong_goi.py
"""
from nhe import *
from giam_tai import giam
from kien_truc import tuong, cua_so, cua_di, may_lanh

don_canh()
mac_dinh(nau="go-tron", be="hat", xam="be-tong", xanh_la="vua-min", xanh="vua-min")
TRANG, DEN, CAM, XANH, LUC, DO, VANG, THEP = "#e4e2da", "#26282b", "#c9713a", "#33618f", "#3c7a5a", "#a83a3a", "#cfa544", "#8f9699"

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


def vach(k, x, z, w, d, y=.061):
    with k.chat("son"):
        hop_nhe(k, TRANG, x, y, z, w, .012, d)


def cau_deu(k, c, R):
    """Quả cầu giữ được độ tròn ở bản xa, để đường chỉ và lỗ không bay khỏi mặt bóng."""
    from thu_vien import _cau
    with k.chi("gan"):
        n = 8  # lập phương phồng tròn: 768 tam giác mà chu vi vẫn 32 cạnh
        t = np.tan(np.linspace(-1, 1, n + 1) * math.pi / 4)
        V, F = [], []
        for a in range(3):
            for s in (1, -1):
                o = len(V)
                for i in t:
                    for j in t:
                        p = [0, 0, 0]
                        p[a], p[(a + 1) % 3], p[(a + 2) % 3] = s, i, j
                        V.append(p)
                F += [[o + i * (n + 1) + j, o + (i + 1) * (n + 1) + j, o + (i + 1) * (n + 1) + j + 1, o + i * (n + 1) + j + 1][::s] for i in range(n) for j in range(n)]
        V = np.array(V, float)
        V /= np.linalg.norm(V, axis=1, keepdims=True)
        k.them(V * R, F, c, V)
    with k.chi("xa"):
        P, F = _cau(2)
        k.them(np.array(P) * R, F, c)


def cot_ong(k, x, z, h):
    """Cột lưới sơn tĩnh điện, đế bắt bu lông, tay quay căng lưới."""
    with k.chat("kim-loai"):
        k.tien("#3a3f42", [(.06, .13), (.075, .13), (.08, .05), (h, .045), (h + .03, .02)], 10, tam=(x, z))
        with k.chi("gan"):
            k.ong("#7d8385", [(x, h - .16, z + .05), (x, h - .16, z + .1), (x, h - .26, z + .1)], .009, 5)


k = Khoi("pk-san")  # sân pickleball 6,1 x 13,4 m, nền 10 x 18, lưới dọc trục x
with k.chat("vua-min"):  # nền sơn acrylic trên nhựa đường
    k.hop("#3c6480", 0, .024, 0, 10, .048, 18, vat=.01, chia=1.5); hop_nhe(k, "#4c7d66", 0, .055, 0, 6.1, .012, 13.4); hop_nhe(k, "#96714a", 0, .057, 0, 6.1, .012, 4.27)
for s in (1, -1):
    vach(k, s * 3.05, 0, .06, 13.46); vach(k, 0, s * 6.7, 6.1, .06); vach(k, 0, s * 2.135, 6.1, .06); vach(k, 0, s * 4.42, .06, 4.56)
    cot_ong(k, s * 3.4, 0, 1.0)
def luoi_y(x, t):  # lưới võng giữa: .91 ở cột, .86 ở giữa
    return .08 + t * (.78 - .05 * (1 - (x / 3.4) ** 2))
with k.chat("vai"):
    with k.chi("gan"):
        for i in range(1, 60):
            x = -3.35 + i * .1117
            k.ong("#1f2326", [(x, .08, 0), (x, luoi_y(x, 1), 0)], .0035, 3)
        for j in range(1, 9):
            k.ong("#1f2326", [(x, luoi_y(x, j / 9), 0) for x in (-3.35, 0, 3.35)], .0035, 3)
    with k.chi("xa"):
        for i in range(12):
            k.ong("#1f2326", [(-3.3 + i * .6, .08, 0), (-3.3 + i * .6, .84, 0)], .008, 3)
        for j in range(4):
            k.ong("#1f2326", [(-3.35, .1 + j * .2, 0), (3.35, .1 + j * .2, 0)], .008, 3)
    k.ong(TRANG, [(x, luoi_y(x, 1) + .03, 0) for x in np.linspace(-3.36, 3.36, 7)], .034, 6, det=.35)
    k.ong(TRANG, [(-3.36, .08, 0), (3.36, .08, 0)], .014, 4)
    for x in (-3.34, 3.34):
        k.ong(TRANG, [(x, .08, 0), (x, .87, 0)], .02, 4)
# ao rất ngắn: vạch nằm sát nền không được làm nền tối loang
k.xong(dam=.15, tia=2, ao=.0005)

k = Khoi("pk-vot")  # vợt, tay cầm ở gốc, mặt vợt hướng +z
B = [(.026, .150), (.05, .165), (.085, .19), (.1, .225), (.102, .36), (.096, .42), (.078, .447), (.045, .46), (0, .463)]
B = B + [(-x, y) for x, y in B[-2::-1]]
n = len(B)
with k.o("mau"), k.chat("son"):  # hai mặt sợi carbon
    for s in (1, -1):
        V = [(x * .95, .3 + (y - .3) * .96, s * .0085) for x, y in B] + [(0, .3, s * .0085)]
        k.them(V, [[i, (i + 1) % n, n] if s < 0 else [(i + 1) % n, i, n] for i in range(n)], "#ffffff")
with k.chat("cao-su"):  # viền nhựa bọc mép
    P = B
    V = [(x * f, .3 + (y - .3) * g, z) for f, g, z in ((.95, .96, .0087), (1, 1, .008), (1, 1, -.008), (.95, .96, -.0087)) for x, y in P]
    k.them(V, [[r * n + i, r * n + (i + 1) % n, (r + 1) * n + (i + 1) % n, (r + 1) * n + i] for r in range(3) for i in range(n - 1)], "#1d1f21")
    k.tien("#1d1f21", [(-.062, .012, .010), (-.06, .02, .016), (-.05, .0185, .0145), (.10, .0165, .013), (.15, .024, .010), (.168, .034, .0085)], 10)
    with k.chi("gan"):  # băng quấn cán xoắn
        k.ong("#3a3d40", [(.0185 * math.cos(a), -.048 + a * .0036, .0148 * math.sin(a)) for a in np.linspace(0, 41, 78)], .0012, 3)
with k.chi("gan"):
    chu(k, "PRO", 0, .3, .0088, .035, "#2a2d30", day=.0006)
k.mau_san = {"mau": "#335a80"}
k.xong(dam=0, tia=1, dat=False)
k = giam(Khoi("pk-bong"), sai=.0006, khuat=0)  # bóng nhựa cứng đục lỗ, có gờ hàn giữa
with k.chat("nhua"):
    cau_deu(k, "#c9d24a", .075)
    k.vanh("#b9c244", 0, 0, 0, .0747, .0008, canh=28, ngang=3)
    for i in range(26):
        a = i * 2.4; y = 1 - (i + .5) / 13; r = math.sqrt(max(0, 1 - y * y))
        n = np.array((math.cos(a) * r, y, math.sin(a) * r)); u = np.cross(n, (.2, 1, .1)); u /= np.linalg.norm(u); v = np.cross(n, u)
        for rr, h, c in ((.0105, .0757, "#a3ab3a"), (.0085, .0761, "#33360f")):
            k.them([n * h] + [n * h + (u * math.cos(q) + v * math.sin(q)) * rr for q in np.arange(6) * TAU / 6], [[0, j + 1, (j + 1) % 6 + 1] for j in range(6)], c)
k.xong(dam=0, tia=1, dat=False, xa=420)

k = Khoi("br-san")  # nửa sân bóng rổ 15 x 13 m, bảng rổ ở phía -z (z = -5,6)
with k.chat("vua-min"):
    k.hop("#8f5640", 0, .024, 0, 15.6, .048, 13.6, vat=.01, chia=1.3); hop_nhe(k, "#3a5476", 0, .056, -4, 4.9, .012, 5.0)
for s in (1, -1):
    vach(k, s * 7.5, 0, .06, 13); vach(k, 0, s * 6.5, 15, .06); vach(k, s * 2.45, -4, .06, 5)
    for z in (-4.75, -3.9, -3.05, -2.2):  # vạch chờ ném phạt
        vach(k, s * 2.55, z, .14, .06)
vach(k, 0, -1.5, 4.9, .06)


def cung(cx, cz, r, a0, a1, n=30):  # một dải liền, không chồng mối nối
    A = np.linspace(a0, a1, n + 1)
    V = [(cx + math.sin(a) * q, .0665, cz + math.cos(a) * q) for a in A for q in (r - .03, r + .03)]
    with k.chat("son"):
        k.them(V, [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(n)], TRANG)


cung(0, -4.9, 6.75, -1.36, 1.36, 40); cung(0, -1.5, 1.8, -math.pi / 2, math.pi / 2, 24)
# ao rất ngắn: vạch nằm sát nền không được làm nền tối loang
k.xong(dam=.1, tia=1, ao=.0005)
k = Khoi("br-cot")  # gốc dưới chân cột, vành rổ ở (0; 3,05; 1,25)
with k.chat("kim-loai"):
    k.hop("#33383b", 0, .02, -.35, .5, .04, .5, vat=.008)
    k.hop("#3a4043", 0, 1.8, -.35, .17, 3.6, .17, vat=.02)
    for y0, y1 in ((3.5, 3.72), (3.05, 3.28)):  # tay đòn đôi vươn ra bảng
        for s in (-1, 1):
            k.ong("#3a4043", [(s * .1, y0, -.33), (s * .1, y1, .72)], .03, 7)
    k.ong("#3a4043", [(0, 2.5, -.3), (0, 3.25, .5)], .035, 7)
    k.hop("#3a4043", 0, 3.5, .74, .5, .62, .03)
    with k.chi("gan"):
        for x in (-.19, .19):
            for z in (-.19, .19):
                k.tru("#777d80", x, .055, z - .35, .02, .02, .03, 6)
with k.chat("vai"):  # đệm bọc chân cột, đai khoá
    k.hop("#8f3032", 0, 1.0, -.35, .42, 1.85, .42, vat=.05)
    for y in (.45, 1.0, 1.55):
        k.hop("#26282a", 0, y, -.35, .428, .05, .428, vat=.045)
with k.chat("nhua"):  # bảng, khung nhôm
    k.hop("#dcdeda", 0, 3.5, .8, 1.78, 1.05, .03, vat=.004)
with k.chat("kim-loai"):
    for x, y, w, h in ((0, 4.02, 1.8, .045), (0, 2.98, 1.8, .045), (-.88, 3.5, .045, 1.0), (.88, 3.5, .045, 1.0)):
        k.hop("#a3a8a8", x, y, .8, w, h, .06, vat=.006)
    for x, y, w, h in ((0, 3.62, .6, .045), (0, 3.2, .6, .045), (-.28, 3.41, .045, .375), (.28, 3.41, .045, .375)):
        k.hop(DO, x, y, .8165, w, h, .003, vat=.001)
    k.hop("#b5552c", 0, 3.03, .85, .2, .16, .07, vat=.008)
    k.vanh("#b5552c", 0, 3.05, 1.25, .235, .01, canh=28, ngang=6)
    for s in (-1, 1):
        k.ong("#b5552c", [(s * .08, 3.03, .87), (s * .1, 3.04, 1.04)], .01, 5)
        k.ong("#b5552c", [(s * .08, 2.96, .87), (s * .15, 3.035, 1.08)], .008, 5)
with k.chat("vai"):  # lưới dây dù thắt mắt thoi
    H = [(3.04, .232), (2.95, .2), (2.86, .172), (2.77, .152), (2.68, .142), (2.6, .15)]
    for i in range(12):
        for s in (-1, 1):
            k.ong(TRANG, [(math.sin((i + s * j / 2) * TAU / 12) * r, y, 1.25 + math.cos((i + s * j / 2) * TAU / 12) * r) for j, (y, r) in enumerate(H)], .005, 3)
k.xong(dam=.2, tia=2)
k = Khoi("br-bong")  # rãnh cong đúng kiểu bóng rổ, da sần
with k.o("mau"), k.chat("nhua"):
    cau_deu(k, "#ffffff", .12)
with k.chat("cao-su"):
    A = np.linspace(0, TAU, 29)
    for f in (lambda a: (math.cos(a), math.sin(a), 0), lambda a: (0, math.cos(a), math.sin(a)), lambda a: (.62 + .16 * math.cos(2 * a), math.cos(a), math.sin(a)), lambda a: (-.62 - .16 * math.cos(2 * a), math.cos(a), math.sin(a))):
        P = np.array([f(a) for a in A], float)
        for p in P:
            if p[0] and abs(p[0]) > .3 and f(0)[1] == 1 and f(0)[0]:
                p[1:] *= math.sqrt(1 - p[0] ** 2)
        for noi, buoc, r in (("gan", 1, .0027), ("xa", 2, .0035)):
            with k.chi(noi):
                k.ong("#1d1b1a", (P[::buoc] / np.linalg.norm(P[::buoc], axis=1)[:, None] * .1185).tolist(), r, 3)
k.mau_san = {"mau": "#b5622e"}
k.xong(dam=0, tia=1, dat=False, xa=640)
k = Khoi("br-gia")  # giá đựng bóng
with k.chat("kim-loai"):
    for s in (1, -1):
        k.ong("#6d7477", [(s * .6, .03, .2), (s * .6, .83, .1), (s * .6, .86, 0), (s * .6, .83, -.1), (s * .6, .03, -.2)], .016, 7)
        k.ong("#6d7477", [(s * .6, .3, .165), (s * .6, .3, -.165)], .012, 6)
    for y, q in ((.8, .09), (.36, .09)):
        for z in (-q, q):
            k.ong("#6d7477", [(-.62, y, z), (.62, y, z)], .012, 6)
with k.chat("cao-su"):
    for s in (1, -1):
        for z in (-.2, .2):
            k.tru("#1f2022", s * .6, .017, z, .022, .024, .034, 8)
k.xong(dam=.2, tia=1)

R, DAY, RONG = 3.2, 1.5, 9.0
k = Khoi("vt-mang")  # máng chữ U: trục x, đáy rộng 3 m, bán kính 3,2 m, sàn đứng hai bên
n = 14
P = [(-DAY - R * math.sin(a), R * (1 - math.cos(a))) for a in np.linspace(math.pi / 2, 0, n)] + [(DAY + R * math.sin(a), R * (1 - math.cos(a))) for a in np.linspace(0, math.pi / 2, n)]

with k.chat("go-tron"):  # mặt ván ép phủ phíp, ghép tấm 1,5 m, mối nối và vít
    for i in range(6):
        x0, x1 = -RONG / 2 + i * 1.5 + .004, -RONG / 2 + (i + 1) * 1.5 - .004
        V = [(x, y + .02, z) for z, y in P for x in (x0, x1)]
        F = [[2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1] for j in range(len(P) - 1)]
        k.them(V, F, ("#a98d68", "#9d8260", "#b39670")[i * 2 % 3], lech=.04)
    k.them([(x, y - .05, z + (.05 if z > 0 else -.05)) for z, y in P for x in (-RONG / 2, RONG / 2)], [f[::-1] for f in F], "#6b5238")
with k.chat("son"), k.chi("gan"):  # vít theo đường mối nối
    for i in range(1, 6):
        for j in range(1, len(P) - 1):
            for s in (-1, 1):
                k.cau("#6f6a60", -RONG / 2 + i * 1.5 + s * .04, P[j][1] + .021, P[j][0], .009, .004, .009, 1)
for s in (1, -1):
    with k.chat("thep"):
        k.ong("#8f9699", [(-RONG / 2, R + .035, s * (DAY + R)), (RONG / 2, R + .035, s * (DAY + R))], .03, 8)
    with k.chat("go-tron"):
        for j in range(8):
            k.hop("#8a6b49", 0, R - .02, s * (DAY + R + .16 + j * .275), RONG, .04, .268, vat=.004, lech=.08)
        k.hop("#6f5236", 0, R - .1, s * (DAY + R + .12), RONG, .12, .05).hop("#6f5236", 0, R - .1, s * (DAY + R + 2.12), RONG, .12, .05)
        for i in range(7):
            x = -RONG / 2 + .05 + i * (RONG - .1) / 6
            for z in (.1, 2.12):
                k.hop("#74563a", x, (R - .1) / 2, s * (DAY + R + z), .09, R - .1, .09, vat=.006)
            k.hop("#6f5236", x, 1.6, s * (DAY + R + 1.11), .04, .1, 2.0)
        for i in range(0, 6, 2):  # giằng chéo mặt sau
            x = -RONG / 2 + .05 + (i + .5) * (RONG - .1) / 6
            k.hop("#7d5e40", x, 1.55, s * (DAY + R + 2.18), .1, 3.3, .03, rz=math.atan2(1.48, 3.0))
        # sườn cong hông: ván ép cắt theo dáng máng, thấy đà bên trong
        for sx in (-1, 1):
            a0 = 0 if s < 0 else n
            for i in range(a0, a0 + n - 1):
                (z0, y0), (z1, y1) = P[i], P[i + 1]
                t = [(sx * RONG / 2, max(0, y0 - .34), z0), (sx * RONG / 2, max(0, y1 - .34), z1), (sx * RONG / 2, y1 + .015, z1), (sx * RONG / 2, y0 + .015, z0)]
                k.them(t, [[0, 1, 2, 3]], "#8d6d4a"); k.them(t, [[3, 2, 1, 0]], "#8d6d4a")
        for a in np.linspace(.35, 1.45, 5):  # đà đỡ dưới mặt cong
            z, y = s * (DAY + R * math.sin(a)), R * (1 - math.cos(a)) - .1
            k.hop("#6f5236", 0, y, z, RONG - .02, .09, .05, rx=-s * a)
            if y > .5:
                for sx in (-1, 0, 1):
                    k.hop("#74563a", sx * (RONG / 2 - .06), y / 2, z, .08, y, .08)
    with k.chat("thep"):
        for i in range(7):
            x = -RONG / 2 + .05 + i * (RONG - .1) / 6
            k.ong("#8f9699", [(x, R, s * (DAY + R + 2.12)), (x, R + 1.0, s * (DAY + R + 2.12))], .022, 6)
        for h in (.5, 1.0):
            k.ong("#8f9699", [(-RONG / 2, R + h, s * (DAY + R + 2.12)), (RONG / 2, R + h, s * (DAY + R + 2.12))], .022, 6)
        for x in (-RONG / 2 + .05, RONG / 2 - .05):
            k.ong("#8f9699", [(x, R + 1.0, s * (DAY + R + .5)), (x, R + 1.0, s * (DAY + R + 2.12))], .022, 6)
            k.ong("#8f9699", [(x, R, s * (DAY + R + .5)), (x, R + 1.0, s * (DAY + R + .5))], .022, 6)
with k.chat("vai"):  # băng rôn vẽ sơn xịt treo lan can
    for s in (1, -1):
        with k.tai(0, R + .5, s * (DAY + R + 2.08), ry=math.pi if s > 0 else 0):
            vai2(k, lambda u, v: ((u - .5) * 4, (v - .5) * .8, .02 * math.sin(u * 14)), 10, 1, "#2f4456")
            chu(k, "SKATE PARK", 0, 0, .03, .42, "#cfa544", 3.6, chat="vai")
k.xong(dam=.25, tia=3)
k = Khoi("vt-van")  # ván trượt dài .8 m dọc trục z, mặt ván ở y = .12
def dang(zz):  # nửa rộng, cao độ: hai đầu tròn vểnh lên
    a = abs(zz)
    return .1 * (1 if a < .28 else math.sqrt(max(.0, 1 - ((a - .28) / .131) ** 2.4))) , .112 + max(0, a - .26) ** 1.5 * .85
Z = [-.41, -.405, -.39, -.36, -.32, -.27, -.2, 0, .2, .27, .32, .36, .39, .405, .41]
def lop_van(dy, co, nguoc, lom=.007):
    V = [(u * dang(z)[0] * co, dang(z)[1] + dy + lom * u * u, z * co) for z in Z for u in (-1, -.5, 0, .5, 1)]
    F = [[i * 5 + j, (i + 1) * 5 + j, (i + 1) * 5 + j + 1, i * 5 + j + 1] for i in range(len(Z) - 1) for j in range(4)]
    return V, [f[::-1] for f in F] if nguoc else F
with k.o("mau"), k.chat("son"):  # mặt dưới in màu
    k.them(*lop_van(-.006, 1, True), "#ffffff")
with k.chat("go-tron"):  # mép bảy lớp gỗ phong
    A, B = lop_van(-.006, 1, 0)[0], lop_van(.005, 1, 0)[0]
    m = len(Z)
    V = [A[i * 5 + q] for q in (0, 4) for i in range(m)] + [B[i * 5 + q] for q in (0, 4) for i in range(m)]
    k.them(V, [[2 * m + i, i, i + 1, 2 * m + i + 1][::-1] for i in range(m - 1)] + [[3 * m + i, m + i, m + i + 1, 3 * m + i + 1] for i in range(m - 1)], "#b08a5a")
with k.chat("nhua-duong"):  # giấy nhám
    k.them(*lop_van(.0052, 1, False), "#2b2b2d")
for z in (-.24, .24):
    q = 1 if z > 0 else -1
    with k.chat("thep"):
        k.hop("#9a9f9f", 0, .099, z, .055, .012, .09, vat=.003)
        k.ong("#9a9f9f", [(-.075, .035, z), (.075, .035, z)], .009, 7)
        k.hop("#9a9f9f", 0, .045, z, .1, .026, .026, vat=.006)
        k.ong("#9a9f9f", [(0, .094, z - q * .02), (0, .05, z)], [.02, .014], 8)
        with k.chi("gan"):
            for x in (-.02, .02):
                for dz in (-.03, .03):
                    k.tru("#c0c2c0", x, .119, z + dz, .004, .004, .003, 6)
    for s in (1, -1):
        with k.tai(s * .085, .035, z, rz=math.pi / 2), k.chat("cao-su"):
            k.tien("#d8d0b8", [(-.019, .012), (-.019, .026), (-.012, .035), (.012, .035), (.019, .026), (.019, .012)], 12)
            k.tien("#3a3c3e", [(-.0195, .001), (-.0195, .012)], 10, dau=False).tien("#3a3c3e", [(.0195, .012), (.0195, .001)], 10, dau=False)
k.mau_san = {"mau": "#8a3a34"}
k.xong(dam=0, tia=1, dat=False)

k = Khoi("vt-doc")  # dốc nhảy tam giác 3 x 4 m có tay vịn
V = [(-1.5, 0, 2), (1.5, 0, 2), (1.5, 1.1, -1), (-1.5, 1.1, -1), (1.5, 1.1, -2), (-1.5, 1.1, -2), (1.5, 0, -2), (-1.5, 0, -2)]
with k.chat("be-tong"):  # khối bê tông mài, mép viền thép góc
    for q in range(2):
        x0, x1 = -1.5 + q * 1.5 + .004 * q, -1.5 + (q + 1) * 1.5 - .004 * (1 - q)
        for i in range(3):
            a, b = i / 3, (i + 1) / 3
            k.them([(x0, 1.1 * a, 2 - 3 * a), (x1, 1.1 * a, 2 - 3 * a), (x1, 1.1 * b, 2 - 3 * b), (x0, 1.1 * b, 2 - 3 * b)], [(0, 1, 2, 3)], "#a3a097", lech=.03)
        k.them([(x0, 1.1, -1), (x1, 1.1, -1), (x1, 1.1, -2), (x0, 1.1, -2)], [(0, 1, 2, 3)], "#a8a59c")
    k.them([V[5], V[4], V[6], V[7]], [(0, 1, 2, 3)], "#8b887f")
    k.them([V[1], V[6], V[4], V[2]], [(0, 1, 2, 3)], "#908d84"); k.them([V[0], V[3], V[5], V[7]], [(0, 1, 2, 3)], "#908d84")
with k.chat("thep"):
    k.ong("#8f9699", [(-1.5, 1.09, -1.99), (1.5, 1.09, -1.99)], .022, 7)
    for s in (-1, 1):
        k.ong("#8f9699", [(s * 1.49, .01, 1.98), (s * 1.49, 1.09, -1), (s * 1.49, 1.09, -1.99)], .016, 6)
    k.hop("#8f9699", 0, .008, 1.97, 3, .012, .2, rx=.2, vat=.003)
with k.chat("kim-loai"):  # ray trượt sơn vàng mòn, chân bản mã
    k.ong("#b8923e", [(1.9, .55, 2.4), (1.9, .95, -1), (1.9, .95, -2.6)], .035, 8)
    for z, y in ((2.1, .57), (-1, .93), (-2.4, .93)):
        k.ong("#8c7340", [(1.9, 0, z), (1.9, y, z)], .028, 7); k.hop("#6d7477", 1.9, .008, z, .18, .016, .18, vat=.004)
with k.chat("son"):  # chữ xịt sơn bên hông
    chu(k, "RIDE", 1.504, .52, -1.15, .42, "#8a3f3a", 1.5, ry=math.pi / 2, day=.002)
    chu(k, "SK8", -1.504, .52, -1.2, .42, "#3a5f80", 1.4, ry=-math.pi / 2, day=.002)
k.xong(dam=.25, tia=2)

k = Khoi("tt-nha")  # câu lạc bộ 16 x 9 m, mái cong như cánh buồm, mặt trước +z
with k.chat("be-tong"):
    k.hop("#a5a198", 0, .15, 0, 17, .3, 10, vat=.02)
with k.chat("gach-san"):
    k.hop("#b5aa98", 0, .305, 4.15, 16.6, .02, 1.6, vat=.004)
LO = [(-7.2 + i * 2.48 + .3, -7.2 + i * 2.48 + 1.7) for i in (0, 1, 4, 5)]
tuong(k, (-7.5, 3.4), (7.5, 3.4), 3.8, .24, .3, lo=[(a + 7.5, b + 7.5, .55, 3.05) for a, b in LO] + [(5.6, 9.4, 0, 3.05)], o="tuong")
for a, b in (((7.5, 3.4), (7.5, -4.2)), ((7.5, -4.2), (-7.5, -4.2)), ((-7.5, -4.2), (-7.5, 3.4))):
    L = math.dist(a, b); lo = [(L * f - .7, L * f + .7, 1.6, 3.05) for f in (.2, .5, .8)]
    dat, ry = tuong(k, a, b, 3.8, .24, .3, lo=lo, o="tuong")
    for u0, u1, v0, v1 in lo:
        cua_so(k, *dat((u0 + u1) / 2, (v0 + v1) / 2), u1 - u0, v1 - v0, ry=ry, c="#4a5053", hang=1)
for a, b in LO:
    cua_so(k, (a + b) / 2, 2.1, 3.4, b - a, 2.5, c="#4a5053", hang=2, sang=.8)
cua_di(k, 0, .3, 3.4, 3.8, 3.05, canh=4, c="#4a5053", chat="son", kinh=.8)
xs = np.linspace(-8.8, 8.8, 33)
def mai_y(x, z):  # mặt trước vồng cao, sau thấp
    t = (z + 5.4) / 11
    return 4.2 + 2.4 * math.sin((x + 8.8) / 17.6 * math.pi) ** .8 * (.55 + .45 * t) + .5 * t
with k.chat("voi"), k.o("tuong"):  # tường bít từ đầu tường tới mái cong
    X = np.linspace(-7.5, 7.5, 17)
    for z, d in ((3.4, 1), (-4.2, -1)):
        V = [(x, 4.1 if j == 0 else mai_y(x, z) - .1, z) for j in (0, 1) for x in X]
        k.them(V, [[i, i + 1, i + 18, i + 17][::d] for i in range(16)], "#ffffff")
    for s in (-1, 1):
        k.them([(s * 7.5, 4.1, 3.4), (s * 7.5, 4.1, -4.2), (s * 7.5, mai_y(7.5, -4.2) - .1, -4.2), (s * 7.5, mai_y(7.5, 3.4) - .1, 3.4)], [[0, 1, 2, 3][::s]], "#ffffff")
with k.chat("ton", huong="z"):  # tôn sóng, hai dải đỏ
    for i in range(32):
        q = [(x, mai_y(x, z), z) for x, z in ((xs[i], -5.4), (xs[i], 5.6), (xs[i + 1], 5.6), (xs[i + 1], -5.4))]
        k.them(q, [[0, 1, 2, 3]], "#8d3431" if i in (3, 4, 5, 26, 27, 28) else "#c3c5c1", lech=.03)
with k.chat("son"):
    k.them([(x, mai_y(x, z) - .16, z) for z in (-5.4, 5.6) for x in xs], [[i, i + 1, i + 34, i + 33] for i in range(32)], "#a9a59a")
    for z in (-5.4, 5.6):  # diềm mái
        for i in range(32):
            a, b = xs[i], xs[i + 1]; ya, yb = mai_y(a, z), mai_y(b, z)
            k.them([(a, ya - .17, z), (b, yb - .17, z), (b, yb + .01, z), (a, ya + .01, z)], [[0, 1, 2, 3][::1 if z > 0 else -1]], "#5b6163")
    for s in (-1, 1):
        k.them([(s * 8.8, 4.03, -5.4), (s * 8.8, 4.53, 5.6), (s * 8.8, 4.71, 5.6), (s * 8.8, 4.21, -5.4)], [[0, 1, 2, 3][::-s]], "#5b6163")
with k.chat("kim-loai"):
    for x in (-7.6, -3.6, 3.6, 7.6):
        y = mai_y(x, 5.1) - .16
        k.ong("#7b8285", [(x, .3, 4.75), (x, y, 5.1)], .085, 10); k.hop("#5f666b", x, .32, 4.75, .34, .04, .34)
        k.ong("#7b8285", [(x, y - .7, 5.05), (x, mai_y(x, 3.6) - .2, 3.6)], .05, 7)
chu(k, "CÂU LẠC BỘ THỂ THAO", 0, 4.75, 3.42, .48, "#8d3431", 8.4, day=.08)
for x in (-6.2, 5.9):  # cục nóng, ống thoát ở lưng nhà
    may_lanh(k, x, 1.3, -4.55, ry=math.pi)
k.mau_san = {"tuong": "#d9d0bc"}
k.xong(dam=.3, tia=8)

k = Khoi("tt-duoc")  # đài đuốc cao 9 m
with k.chat("da"):
    k.tien("#a39d90", [(0, 2.4), (.18, 2.4), (.2, 2.36), (.2, 2.0), (.4, 2.0), (.42, 1.96), (.42, 1.7), (.78, 1.7), (.82, 1.66), (.82, .84)], 24)
with k.chat("be-tong"):  # thân bê tông có khía đứng
    k.tien("#b9b3a5", [(.8, .84), (.95, .8), (1.05, .72), (4, .5), (6.3, .56), (6.5, .62)], 24, nep=.05, so_nep=12)
with k.chat("dong"):  # chậu đuốc đồng
    k.tien("#8a6a3e", [(6.45, .6), (6.55, .72), (6.65, .66), (6.8, .8), (7.2, 1.3), (7.42, 1.5), (7.5, 1.55), (7.6, 1.55), (7.62, 1.46), (7.45, 1.35), (7.15, .9), (7.05, 0)], 28)
    for i in range(3):
        k.vanh("#8a6a3e", 0, 1.3 + i * 2.2, 0, (.72, .57, .55)[i], .045, canh=24, ngang=6)
    k.tien("#5f4a30", [(7.1, .3), (7.45, .28), (7.5, .2), (7.5, 0)], 12)
with k.o("den"), k.chat("phang"):  # ngọn lửa: các lưỡi xoắn chồng nhau, chân sáng ngọn đỏ
    for i in range(11):
        a, r = i * 2.4, .1 + .11 * (i % 4)
        h = 1.2 + 1.15 * ((i * 5) % 7) / 7 if i else 2.35
        P = [(math.sin(a + t * 1.6) * r * (1 - t * .5) * 1.3, 7.45 + h * t, math.cos(a + t * 1.6) * r * (1 - t * .5) * 1.3) for t in (0, .15, .35, .6, .82, 1)]
        k.ong("#ffc766", P, [.1, .26, .28, .17, .07, .005], 7, c2="#d8481c")
k.xong(dam=.3, tia=5)

k = Khoi("tt-cong")  # cổng chào: hai cây vợt khổng lồ, ba quả bóng ở giữa
for s in (1, -1):
    with k.chat("be-tong"):
        k.hop("#a09c92", s * 6.6, .2, 0, 1.2, .4, 1.0, vat=.03)
    with k.chat("kim-loai"):
        k.ong("#33383b", [(s * 6.6, .3, 0), (s * 6.6, 2.5, 0)], [.24, .2], 12, det=.75)
        k.ong("#33383b", [(s * 6.6, 2.3, 0), (s * 6.6, 2.75, 0)], [.2, .42], 12, det=.4)
        E = lambda a, r: (s * 6.6 + math.sin(a) * 1.5 * r, 4.4 + math.cos(a) * 2.0 * r, 0)
        k.ong((DO, XANH)[s > 0], [E(a, .95) for a in np.linspace(0, TAU, 33)], .1, 8)
        with k.chi("gan"):  # dây vợt căng trong vành
            for i in range(-10, 11):
                x = i * .125; h = 1.87 * math.sqrt(max(0, 1 - (x / 1.4) ** 2))
                k.ong("#d5d3c8", [(s * 6.6 + x, 4.4 - h, 0), (s * 6.6 + x, 4.4 + h, 0)], .012, 3)
            for i in range(-14, 15):
                y = i * .125; w = 1.4 * math.sqrt(max(0, 1 - (y / 1.87) ** 2))
                k.ong("#d5d3c8", [(s * 6.6 - w, 4.4 + y, 0), (s * 6.6 + w, 4.4 + y, 0)], .012, 3)
        with k.chi("xa"):
            for i in range(-3, 4):
                h = 1.87 * math.sqrt(1 - (i * .4 / 1.4) ** 2); k.ong("#d5d3c8", [(s * 6.6 + i * .4, 4.4 - h, 0), (s * 6.6 + i * .4, 4.4 + h, 0)], .02, 3)
                w = 1.4 * math.sqrt(1 - (i * .5 / 1.87) ** 2); k.ong("#d5d3c8", [(s * 6.6 - w, 4.4 + i * .5, 0), (s * 6.6 + w, 4.4 + i * .5, 0)], .02, 3)
with k.chat("kim-loai"):  # giàn ống uốn nối hai vợt, thanh chéo
    A = [(5.3 * u, 5.15 + 1.35 * (1 - u * u), 0) for u in np.linspace(-1, 1, 15)]
    B = [(5.35 * u, 4.6 + 1.35 * (1 - u * u), 0) for u in np.linspace(-1, 1, 15)]
    k.ong("#6d7477", A, .06, 8).ong("#6d7477", B, .05, 8)
    k.ong("#6d7477", [(A, B)[i % 2][i] for i in range(15)], .028, 5)
    k.hop("#2f4a60", 0, 5.1, .02, 6.2, .95, .1, vat=.01)
    for y in (4.62, 5.58):
        k.hop("#a3a8a8", 0, y, .03, 6.25, .04, .14)
chu(k, "ĐẢO THỂ THAO", 0, 5.1, .075, .5, "#e0dccb", 5.6, day=.05)
for i, (x, y) in enumerate(((-2.6, 6.55), (0, 7.2), (2.6, 6.55))):  # ba quả bóng: pickleball, bóng rổ, bóng chuyền
    r = .75 + .25 * (i == 1)
    with k.o("den"), k.chat("nhua"):
        k.cau(("#b9c24a", "#b5642e", "#c9ccc4")[i], x, y, 0, r, muc=3)
        with k.chat("cao-su"), k.o("goc"):
            if i == 0:
                for q in range(26):
                    a = q * 2.4; h = 1 - (q + .5) / 13; e = math.sqrt(1 - h * h)
                    N = np.array((math.cos(a) * e, h, math.sin(a) * e)); u = np.cross(N, (.2, 1, .1)); u /= np.linalg.norm(u); v = np.cross(N, u)
                    k.them([N * r * 1.004 + (x, y, 0)] + [(N + (u * math.cos(t) + v * math.sin(t)) * .11) * r + (x, y, 0) for t in np.arange(10) * TAU / 10], [[0, j + 1, (j + 1) % 10 + 1] for j in range(10)], "#3a3f16")
            else:
                for rx, rz in ((0, 0), (math.pi / 2, 0), (0, math.pi / 2)):
                    k.vanh("#1d1b1a" if i == 1 else "#33618f", x, y, 0, r * .995, r * (.018 if i == 1 else .03), rx=rx, rz=rz, canh=32, ngang=4)
k.xong(dam=.3, tia=4)
k = Khoi("tt-co")  # cờ phướn đứng
with k.chat("kim-loai"):
    k.tien("#8f9699", [(0, .045), (4.55, .022), (4.6, .012)], 9)
    k.tien("#4a5053", [(0, .055), (.3, .05), (.32, .04)], 12)
    k.ong("#8f9699", [(0, 4.48, 0), (.5, 4.44, .03), (.94, 4.3, .05)], .012, 5)
with k.chat("nhua"), k.chi("gan"):
    for y in (1.4, 2.4, 3.4, 4.35):
        k.vanh("#2b2d2f", .02, y, 0, .035, .007, canh=10, ngang=4)
with k.o("mau"), k.chat("vai"):
    vai2(k, lambda u, v: (.06 + u * (.87 - .12 * math.sin(math.pi * v)), 1.3 + 3.15 * v + u * (.3 * (1 - v) - .17 * v), .07 * u * math.sin(v * 7 + u * 2.5)), 5, 12, "#ffffff")
k.mau_san = {"mau": "#a33b35"}
k.xong(dam=.2, tia=1)

xuat("dao-the-thao", 12)
