"""Sân Gôn Cánh Cò: cờ lỗ gôn, ba cây gậy, túi gậy, bảng lỗ, nhà câu lạc bộ mái lá.

Chạy: python3 gon.py  rồi  python3 dong_goi.py
"""
from nhe import *
from kien_truc import tuong, cua_so, cua_di, may_lanh
from giam_tai import giam

don_canh()
mac_dinh(nau="go-tron", xam="thep", trang="voi", xanh_la="co", be="hat")
GO, GO2, LA, TRANG, DO, BAC, DEN, KEM, NGOI = "#80603f", "#573b28", "#b39a62", "#dedbd0", "#a5352f", "#a9aeb2", "#232427", "#d9cdb0", "#8d4a35"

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


k = Khoi("co-gon")  # cờ cao 2,6 m, gốc ở miệng lỗ; nhuộm màu lá cờ
with k.chat("nhua"):
    k.tien(TRANG, [(-.08, .012), (.02, .012), (2.6, .009)], 10)
    for y in (.5, 1.1, 1.7):
        k.tien(DO, [(y - .11, .0125), (y + .11, .0122)], 10)
    k.tien("#c79a45", [(2.58, .012), (2.6, .02), (2.64, .02), (2.67, 0)], 10)
with k.o("mau"), k.chat("vai"):
    vai2(k, lambda u, v: (.01 + .61 * u, 2.55 - .52 * v - .1 * u * u + .05 * u * v, .06 * u ** .8 * math.sin(u * 7 - v)), 12, 4, "#ffffff")
    k.ong("#ffffff", [(0, 2.02, 0), (0, 2.56, 0)], .015, 7)
with k.chat("nhua"):  # lỗ cờ: vành cốc trắng, lòng tối
    k.tien("#d8d8d0", [(.004, .108), (.006, .108), (.004, .1)], 24, dau=False)
with k.chat("co"):
    k.tru("#4a6a38", 0, .001, 0, .2, .2, .004, 20)
with k.chat("phang"):
    k.tru("#0c120c", 0, .004, 0, .1, .1, .003, 20)
k.mau_san = {"mau": "#a5352f"}
k.xong(dam=.05, tia=1, dat=False)

for ten, dau in (("gay-phat", 0), ("gay-sat", 1), ("gay-gat", 2)):  # tay nắm ở gốc, cán chúc xuống -y dài 1,05 m
    k = Khoi(ten)
    with k.chat("cao-su"):
        k.tien(DEN, [(-.24, .0098), (-.2, .0115), (.04, .0145), (.055, .0155), (.06, .012), (.061, 0)], 10)
        with k.chi("gan"):
            for i in range(14):
                k.vanh("#3b3d40", 0, -.21 + i * .017, 0, .0112 + i * .00017, .0008, canh=10, ngang=3)
    with k.chat("thep"):
        k.tien("#33363a" if dau == 0 else BAC, [(-.98, .0055), (-.24, .0078)], 9, dau=False)
        for i in range(0 if dau == 0 else 5):
            k.tien("#8d9295", [(-.9 + i * .13, .0068 + i * .0003), (-.898 + i * .13, .0068 + i * .0003)], 9)
    with k.chat("nhua"):
        k.tien("#17181a", [(-.985, .0095), (-.955, .008), (-.95, .006)], 9, dau=False)
    if dau == 0:  # đầu gỗ phát titan: bầu lớn, mặt phẳng có rãnh, đế thép
        V, F = [], []
        A = np.linspace(0, TAU, 22, endpoint=False)
        H = [(-1.095, .55, .55), (-1.093, .8, .82), (-1.075, .97, .97), (-1.055, 1, 1), (-1.035, .95, .95), (-1.012, .72, .72), (-1.0, .36, .36)]
        for y, a, b in H:
            V += [(math.cos(t) * .062 * a, y, .066 + math.sin(t) * .098 * b) for t in A]
        F = [[r * 22 + i, (r + 1) * 22 + i, (r + 1) * 22 + (i + 1) % 22, r * 22 + (i + 1) % 22] for r in range(6) for i in range(22)] + [list(range(22)), list(range(6 * 22, 7 * 22))[::-1]]
        with k.chat("men"):
            k.them(V, F, "#1d2f55")
        with k.chat("thep"):
            k.tien("#8d9295", [(-1.02, .012), (-.98, .0095)], 10, tam=(0, .0))
            k.hop("#8d9295", .058, -1.052, .066, .008, .05, .11, rz=-.12, vat=.003)
            for i in range(5):
                k.hop("#33363a", .0628, -1.068 + i * .008, .066, .001, .0012, .08, vat=.0003)
    elif dau == 1:  # gậy sắt: lưỡi vát, sống dày, rãnh mặt
        with k.chat("thep"):
            P = [(-.010, -1.055), (.055, -1.068), (.105, -1.062), (.122, -1.03), (.118, -.985), (.10, -.975), (.03, -1.015), (.0, -1.0)]
            V = [(x + (y + 1.06) * .5, y, z) for x in (.004, -.007) for z, y in P]
            k.them(V, [list(range(8)), list(range(15, 7, -1))] + [[8 + i, 8 + (i + 1) % 8, (i + 1) % 8, i] for i in range(8)], BAC)
            k.them([(x + (.0045 if x > 0 else -.0045), y, z) for x, y, z in [V[i] for i in (0, 1, 2, 3, 4, 5, 6, 7)]], [list(range(8))], "#8f9599")
            k.hop("#8d9295", -.006, -1.056, .055, .013, .016, .11, vat=.004)
            k.tien(BAC, [(-1.03, .008), (-1.0, .0085), (-.965, .0085)], 10)
            with k.chi("gan"):
                for i in range(7):
                    y = -1.052 + i * .008
                    k.hop("#4d5255", .0095 + (y + 1.06) * .5, y, .062, .001, .0014, .05, vat=.0003)
    else:  # gậy gạt lưỡi thép phay, vạch ngắm
        with k.chat("thep"):
            k.hop(BAC, .008, -1.052, .03, .016, .036, .19, vat=.004)
            k.hop("#8d9295", -.018, -1.062, .03, .04, .016, .13, vat=.006)
            k.tien(BAC, [(-1.036, .009), (-1.0, .008), (-.965, .008)], 10)
        with k.chat("son"):
            k.hop(DO, -.018, -1.0535, .03, .034, .001, .004, vat=.0003)
            k.hop("#2b2d30", .0165, -1.052, .03, .001, .024, .09, vat=.0003)
    k.xong(dam=.1, tia=1, dat=False)

k = Khoi("tui-gay")  # túi da pha vải bạt có ngăn, quai, chân chống
with k.chat("vai"):
    k.tien("#33513f", [(.03, .148), (.1, .152), (.45, .15), (.8, .16)], 20, nep=.012, so_nep=5)
    k.hop("#2b4636", 0, .3, .155, .2, .32, .09, vat=.03).hop("#2b4636", 0, .62, .158, .17, .2, .06, vat=.025)
    k.hop("#2b4636", .15, .45, .0, .06, .5, .16, vat=.025)
with k.chat("nhua"):
    k.tien("#4d3626", [(0, .155), (.01, .162), (.07, .162), (.08, .154)], 20)
    k.tien("#4d3626", [(.79, .163), (.8, .172), (.88, .175), (.895, .168), (.89, .15), (.8, .145), (.79, 0)], 20)
    k.ong("#4d3626", [(-.05, .82, -.16), (-.06, .74, -.19), (-.05, .55, -.2), (-.04, .36, -.18), (-.04, .28, -.15)], .022, 7, det=.35)
    k.ong("#4d3626", [(-.15, .6, 0), (-.2, .58, 0), (-.2, .46, 0), (-.15, .44, 0)], .014, 6)
with k.chat("thep"), k.chi("gan"):
    for y, z, w in ((.44, .2, .17), (.705, .188, .14)):  # khoá kéo
        k.hop("#8d9295", 0, y, z, w, .006, .008, vat=.002); k.hop("#8d9295", w / 2, y - .015, z + .004, .008, .03, .004, vat=.001)
    for s in (-1, 1):
        k.ong("#8d9295", [(s * .07, .72, -.15), (s * .1, .08, -.17)], .007, 6)
for i, (c, kieu) in enumerate((("#1d2f55", 0), (BAC, 1), ("#5a2423", 0), (BAC, 1), (BAC, 1), (BAC, 2), (BAC, 1))):
    a = i * 2.4; x, z = .1 * math.sqrt((i + .5) / 7) * math.cos(a), .1 * math.sqrt((i + .5) / 7) * math.sin(a)
    h = 1.28 + .02 * ((i * 3) % 6)
    with k.chat("thep"):
        k.ong("#8d9295", [(x, .7, z), (x * 1.12, h, z * 1.12)], .006, 5)
        with k.tai(x * 1.12, h, z * 1.12, ry=a + 1):
            if kieu:
                k.hop(c, .035, .005, 0, .085 if kieu == 1 else .11, .045 if kieu == 1 else .025, .013, rz=.25 if kieu == 1 else 0, vat=.005)
    if not kieu:
        with k.chat("vai"):  # mũ len trùm đầu gậy
            k.nan([((x * 1.12 + .02, h + .02, z * 1.12), (.055, .042, .05), 0, c), ((x * 1.12, h - .04, z * 1.12), (.022, .05, .022), 0, c)], luoi=.012, giu=.35)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("bang-lo")  # bảng gỗ ở chỗ phát bóng, nhuộm màu mặt bảng
with k.chat("go-tron"):
    for s in (-1, 1):
        k.tien(GO2, [(0, .042), (1.0, .04), (1.04, .034), (1.05, .015)], 12, tam=(s * .34, 0))
    for j in range(3):  # ba tấm ván ghép, mép dưới trên bo
        k.hop((GO, "#76583a", "#8a6947")[j], 0, .555 + j * .166, .02, .9, .16, .05, vat=.01, lech=.05)
with k.o("mau"), k.chat("son"):
    k.hop("#ffffff", 0, .72, .049, .76, .36, .012, vat=.003)
with k.chat("son"):
    for x, y, w, h in ((0, .893, .74, .006), (0, .547, .74, .006), (-.367, .72, .006, .35), (.367, .72, .006, .35)):
        k.hop("#d8d2ba", x, y, .0555, w, h, .002, vat=.0005)
with k.chat("thep"), k.chi("gan"):
    for s in (-1, 1):
        for j in range(3):
            k.cau("#8d9295", s * .41, .555 + j * .166, .046, .011, .011, .006, 1)
with k.chat("nhua"):  # bóng gôn đắp nổi có lúm
    with k.tai(.25, .72, .055, rx=math.pi / 2):
        k.tien("#dedcd2", [(0, .065), (.018, .058), (.034, .036), (.04, 0)], 16)
    with k.chi("gan"):
        for i in range(24):
            r = .058 * math.sqrt((i + .5) / 24); a = i * 2.4
            k.cau("#b5b3aa", .25 + math.cos(a) * r, .72 + math.sin(a) * r, .055 + .04 * math.sqrt(max(0, 1 - (r / .066) ** 2)) - .001, .005, .005, .002, 1)
k.mau_san = {"mau": "#33513f"}
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("nha-gon")  # nhà câu lạc bộ 12 x 7 m, hiên trước hướng +z
giam(k)
with k.chat("be-tong"):
    k.hop("#928e85", 0, .19, 0, 13, .38, 9.4, vat=.015)
    for i in range(3):
        k.hop("#a19d93", 0, .3 - i * .115, 4.85 + i * .3, 3, .12 if i < 2 else .11, .34, vat=.01)
with k.chat("go-tron"):
    for i in range(12):
        k.hop("#8a6b4d", 0, .39, 1.6 + i * .27, 12.9, .025, .264, vat=.004, lech=.08)
tuong(k, (-5.5, 1.5), (5.5, 1.5), 3.0, .22, .4, lo=[(.7, 3.9, .35, 2.55), (4.6, 6.4, 0, 2.45), (7.1, 10.3, .35, 2.55)], o="tuong")
for a, b in (((5.5, 1.5), (5.5, -3.9)), ((5.5, -3.9), (-5.5, -3.9)), ((-5.5, -3.9), (-5.5, 1.5))):
    L = math.dist(a, b); lo = [(L * f - .6, L * f + .6, .9, 2.3) for f in ((.28, .72) if L < 8 else (.18, .5, .82))]
    dat, ry = tuong(k, a, b, 3.0, .22, .4, lo=lo, o="tuong")
    for u0, u1, v0, v1 in lo:
        cua_so(k, *dat((u0 + u1) / 2, (v0 + v1) / 2), 1.2, 1.4, ry=ry, c="#5b4230", chat="son", hang=1)
for x in (-3.2, 3.2):
    cua_so(k, x, 1.85, 1.5, 3.2, 2.2, canh=3, c="#5b4230", chat="son", hang=2, sang=.8)
cua_di(k, 0, .4, 1.5, 1.8, 2.45, canh=2, c="#64432d", kinh=.55)
with k.chat("be-tong"):  # chân tường ốp đá, bệ cột
    for x in (-3.55, 3.55):
        k.hop("#857f73", x, .6, 1.62, 3.9, .4, .06, vat=.01)
    for x in (-5.8, -2.0, 2.0, 5.8):
        k.hop("#a19d93", x, .56, 4.2, .4, .34, .4, vat=.015)
with k.chat("go-tron"):
    for x in (-5.8, -2.0, 2.0, 5.8):
        k.hop(GO2, x, 1.95, 4.2, .2, 2.5, .2, vat=.015)
        for s in (-1, 1):
            k.hop(GO2, x + s * .32, 2.92, 4.2, .72, .09, .09, rz=s * .78)
        k.hop(GO2, x, 3.2, 2.9, .12, .16, 2.8)
    k.hop(GO2, 0, 3.24, 4.2, 12.4, .18, .18)
    for z, x0, x1 in ((4.2, -5.7, -2.1), (4.2, 2.1, 5.7)):  # lan can gỗ
        k.hop(GO2, (x0 + x1) / 2, 1.3, z, x1 - x0, .06, .09).hop(GO2, (x0 + x1) / 2, .55, z, x1 - x0, .05, .06)
        with k.chi("gan"):
            for x in np.arange(x0 + .12, x1, .16):
                k.hop(GO2, x, .92, z, .035, .7, .035)
    for i in range(27):  # trần hiên ván
        k.hop("#94744f", -6.5 + i * .5, 3.33, 0, .49, .03, 10, vat=.003, lech=.06, chia=5)
y1 = mai_ngoi(k, 14, 10.4, 1.95, 10.4, 3.36, up=.0, cot=.58, hang=8, c1=NGOI, o="goc", bo="#6f3c2c")
with k.chat("son"):  # chòi thông gió giữa nóc: khung gỗ sơn, chớp
    k.hop(TRANG, 0, 5.4, 0, 8, .95, 1.5, vat=.01)
    for s in (-1, 1):
        for i in range(8):
            k.hop("#5b4230", -3.5 + i, 5.6, s * .76, .84, .38, .03, vat=.004)
            with k.chi("gan"):
                for q in range(4):
                    k.hop("#80603f", -3.5 + i, 5.47 + q * .085, s * .785, .78, .05, .02, rx=s * .5, vat=.003)
mai_ngoi(k, 10, 3.4, 1.05, 7.6, 5.82, up=.0, cot=.5, hang=3, c1=NGOI, o="goc", bo="#6f3c2c")
with k.o("mau"), k.chat("go-tron"):
    k.hop("#ffffff", 0, 3.9, 4.75, 5.4, .9, .1, vat=.01)
with k.chat("go-tron"):
    for y in (3.47, 4.33):
        k.hop(GO2, 0, y, 4.78, 5.5, .06, .13)
    for x in (-2.5, 2.5):
        k.hop(GO2, x, 3.85, 4.55, .1, .9, .3)
with k.chat("son"):
    for x in (-3.9, 0, 3.9):  # đèn hiên chao sắt
        k.ong(DEN, [(x, 3.3, 3.6), (x, 3.12, 3.6)], .012, 5)
        k.tien(DEN, [(2.94, .17), (3.04, .1), (3.12, .035), (3.13, 0)], 12, tam=(x, 3.6), dau=False)
        with k.o("den"), k.chat("kinh"):
            k.cau("#f0d59a", x, 2.97, 3.6, .075, muc=1)
with k.chat("son"):
    k.hop("#a9aba5", 4.2, .75, -4.15, .8, .6, .32, vat=.02)
k.mau_san = {"tuong": "#d9cdb0", "mau": "#33513f"}
k.xong(dam=.25, tia=2, dat=False)

xuat("gon", 1.0)
