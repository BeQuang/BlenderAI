"""Hội Chợ Đêm: cổng, sân khấu lô tô, lồng cầu, cột Mai Hoa Thung, quầy ném vòng, chai, vòng, xe kẹo bông.

Chạy: python3 hoi_cho.py  rồi  python3 dong_goi.py
"""
from nhe import *
import con_vat
from xe_co_khuon import *

don_canh()
mac_dinh(nau="go-tron", be="go-tron", do="vai", trang="vai", xam="kim-loai")
DO, DO2, VANG, KEM, GO, GO2, SAT, XANH, HONG = "#a32a28", "#6f1a1e", "#c9983e", "#e6dbc2", "#76543a", "#94704c", "#5f666b", "#3b7389", "#c0788c"

DEN_XE = "#22242c"
DEN = ("#e0a040", "#c8403a", "#3f7fae", "#4b8f55", "#93559e")

from xe_that import Vo, vo_xe, bo_goc, khe, den_tron, bien_so_xe, gat_mua, hoc_banh, KINH_XE, NHUA_DEN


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


def day_den(k, P, mau_den, r=.05, o="sang", vong=0.0):
    """Dây bóng đèn: dây điện võng, đui nhựa đen, bóng thuỷ tinh."""
    with k.chat("nhua"), k.chi("gan"):
        k.ong("#1d1d1f", [q for a, b in zip(P, P[1:]) for q in (a, tuple((np.array(a) + b) / 2 - (0, vong, 0)))] + [P[-1]], .008, 3)
        for x, y, z in P:
            k.tru("#1d1d1f", x, y - r * .35, z, r * .42, r * .5, r * .7, 6)
    with k.o(o), k.chat("kinh"):
        for i, (x, y, z) in enumerate(P):
            k.cau(mau_den[i % len(mau_den)], x, y - r * 1.5, z, r, r * 1.15, r, 1)


def chai(k, x, y, z, c, c2=None):
    """Chai thuỷ tinh cổ thuôn, nắp thiếc."""
    k.tien(c, [(y, .03), (y + .01, .036), (y + .15, .036), (y + .2, .014), (y + .26, .013)], 6, tam=(x, z))


k = Khoi("cong-hoi-cho")  # cổng vòm sắt rộng 9 m: cột tròn sơn đỏ, vòm giàn thép, biển chữ nổi
for s in (-1, 1):
    with k.chat("be-tong"):
        k.hop("#99948a", s * 4.2, .12, 0, 1.12, .24, 1.12, vat=.02)
    with k.chat("kim-loai"):
        k.tien(DO, [(.24, .4), (.3, .4), (.34, .36), (5.1, .32), (5.14, .4), (5.3, .42), (5.36, .36), (5.4, .1)], 14, tam=(s * 4.2, 0))
        for i in range(6):
            k.vanh(VANG, s * 4.2, .9 + i * .75, 0, .36 - i * .007, .018, canh=16, ngang=4)
        with k.chi("gan"):
            for i in range(8):
                a = i * TAU / 8
                k.tru("#4d5255", s * 4.2 + math.sin(a) * .47, .26, math.cos(a) * .47, .025, .025, .05, 6)
    with k.o("sang"), k.chat("kinh"):
        k.cau("#f0d9a0", s * 4.2, 5.66, 0, .27, .29, .27, 2)
    with k.chat("thep"):
        k.vanh("#9c8a60", s * 4.2, 5.45, 0, .17, .03, canh=12, ngang=4)
def vom(r, y0, ry_, z, n=22):
    return [(r * math.cos(a), y0 + ry_ * math.sin(a), z) for a in np.linspace(0, math.pi, n)]
A = [vom(4.32, 4.75, 1.92, z) for z in (-.2, .2)] + [vom(3.98, 4.6, 1.62, z) for z in (-.2, .2)]
with k.chat("kim-loai"):
    for q in A:
        k.ong(DO2, q, .04, 6)
    with k.chi("gan"):
        for a, b in ((0, 1), (1, 3), (3, 2), (2, 0)):
            k.ong("#80262a", [A[(a, b)[i % 2]][i] for i in range(22)], .016, 4)
    k.hop("#54262a", 0, 5.0, -.02, 5.9, 1.42, .14, vat=.01)  # hộp biển, khung và giá bắt vào cột
    for y in (4.32, 5.68):
        k.hop(VANG, 0, y, .03, 5.9, .06, .2, vat=.008)
    for x in (-2.92, 2.92):
        k.hop(VANG, x, 5.0, .03, .06, 1.42, .2, vat=.008)
    for s in (-1, 1):
        for y in (4.6, 5.3):
            k.ong("#5b2023", [(s * 2.95, y, -.02), (s * 4.0, y, -.02)], .03, 6)
with k.chat("son"):
    tam(k, np.array([mau("#7d1f22")] * 2 + [mau("#a5322c")] * 2), 0, 5.0, .055, 5.8, 1.3)
chu(k, "HỘI CHỢ ĐÊM", 0, 5.1, .06, .56, "#ecd49a", 5.2, day=.05)
chu(k, "Vui chơi - Ẩm thực - Lô tô", 0, 4.55, .06, .17, "#e6dbc2", 4.6)
day_den(k, [(x, y - .03, z + .06) for x, y, z in A[1][1:-1]], DEN, .055)
day_den(k, [(x, 5.74, .16) for x in np.linspace(-2.8, 2.8, 15)], ("#f0c878",), .035)
k.xong(dam=.3, tia=2)

k = Khoi("san-khau-lo-to")  # sân khấu 10 x 5 m, sàn cao .7 m, mặt trước +z
with k.chat("go-tron"):
    for i in range(17):  # ván sàn trên khung sắt
        k.hop(("#7d5c40", "#6d4f37", "#8a6848")[i * 5 % 3], 0, .72, -2.3 + i * .2875, 9.9, .05, .28, vat=.004, lech=.08)
with k.chat("kim-loai"):
    for z in (-2.3, 0, 2.3):
        k.hop(SAT, 0, .65, z, 9.8, .08, .06)
        for x in np.linspace(-4.8, 4.8, 6):
            k.ong(SAT, [(x, 0, z), (x, .64, z)], .03, 5)
with k.chat("vai"):  # diềm chân sân khấu sọc đỏ kem, xếp nếp
    vai2(k, lambda u, v: (-5 + 10 * u, .66 * v + .02, 2.5 + .02 * math.cos(u * 60 * math.pi) * (1.4 - v)), 120, 1, lambda i, j: (DO, KEM)[i // 12 % 2])
    vai2(k, lambda u, v: (-4.8 + 9.6 * u, .75 + 4.75 * v, -2.38 + .035 * math.sin(u * 150)), 96, 1, "#43213f")
    for s in (-1, 1):  # màn nhung vén hai bên, buộc dây
        vai2(k, lambda u, v: (s * (4.8 - u * (2.0 if v > .9 else .55 + 1.45 * abs(v - .35) ** 1.3)), .78 + 4.5 * v, -1.9 + .09 * math.sin(u * 44)), 36, 7, DO2)
        k.ong(VANG, [(s * 4.8, 2.36, -1.78), (s * 4.5, 2.33, -1.72), (s * 4.2, 2.38, -1.8)], .04, 6)
    # diềm trên võng từng khoang
    vai2(k, lambda u, v: (-5.0 + 10 * u, 5.0 - (.12 + .32 * abs(math.sin(u * 8 * math.pi)) ** .7) * (1 - v), .02 + .02 * math.sin(u * 200)), 96, 1, DO)
with k.chat("kim-loai"):
    for s in (-1, 1):
        for z in (-2.3, -.2):
            k.ong(SAT, [(s * 4.9, 0, z), (s * 4.9, 5.4, z)], .05, 7)
        k.ong(SAT, [(s * 4.9, 5.2, -2.3), (s * 4.9, 5.2, -.2)], .035, 5)
    k.ong(SAT, [(-4.9, 5.4, -2.3), (4.9, 5.4, -2.3)], .04, 5)
    k.hop("#5a2326", 0, 5.5, -.22, 10.3, 1.08, .16, vat=.01)
    for y in (4.97, 6.03):
        k.hop(VANG, 0, y, -.17, 10.4, .05, .22, vat=.006)
with k.chat("son"):
    tam(k, np.array([mau("#7a1e24")] * 2 + [mau("#a4332c")] * 2), 0, 5.5, -.135, 10.2, 1.0)
chu(k, "GÁNH HÁT LÔ TÔ", 0, 5.52, -.13, .5, "#ecd49a", 8.4, day=.05)
for s in (-1, 1):  # loa thùng kéo, đứng trên chân sắt
    with k.tai(s * 4.3, 1.5, 1.6, ry=-s * .2):
        k.hop("#242427", 0, 0, 0, .86, 1.46, .68, vat=.02)
        with k.chat("kim-loai"):
            k.hop("#38393c", 0, 0, .342, .78, 1.38, .012, vat=.004)
        with k.chat("cao-su"), k.chi("gan"):
            for y, r in ((-.3, .32), (.42, .2)):
                with k.tai(0, y, .35, rx=math.pi / 2):
                    k.tien("#151517", [(0, r), (.02, r * .95), (.016, r * .82), (.0, r * .35), (.02, r * .28), (.028, 0)], 16)
day_den(k, [(-4.95 + i * .43, 4.98, .0) for i in range(24)], DEN, .055)
with k.chat("son"):  # bảng quay số treo giữa phông: ô số lô tô
    k.hop("#6d4a2c", 0, 3.2, -2.24, 3.7, 2.3, .08, vat=.01)
    k.hop("#e3d8bc", 0, 3.2, -2.2, 3.5, 2.1, .04, vat=.004)
    with k.chi("gan"):
        for i in range(10):
            k.hop("#8a3230", -1.75 + i * .389, 2.98, -2.178, .012, 1.6, .006, vat=.001)
        for j in range(5):
            k.hop("#8a3230", 0, 2.18 + j * .4, -2.178, 3.5, .012, .006, vat=.001)
chu(k, "LÔ TÔ", 0, 4.0, -2.175, .3, DO, 3)
for i in range(9):
    for j in range(4):
        if (i * 5 + j * 7) % 9 < 5:
            chu(k, str(i * 10 + (j * 4 + i) % 10 or 7), -1.556 + i * .389, 2.38 + j * .4, -2.175, .19, "#2b2a2c", .32)
with k.o("sang"), k.chat("kinh"):
    for i in range(24):
        t = i / 24 * 12
        x, y = (-1.85 + t, 4.35) if t < 3.7 else (1.85, 4.35 - t + 3.7) if t < 6 else (1.85 - t + 6, 2.05) if t < 9.7 else (-1.85, 2.05 + t - 9.7)
        k.cau(DEN[0], x, y, -2.18, .045, muc=1)
with k.chi("xa"), k.o("sang"):
    k.hop("#e0a040", 0, 4.92, .03, 9.9, .07, .04)
k.xong(dam=.3, tia=2, xa=2400)

k = Khoi("long-cau")  # lồng quay số, tâm quay ở y = 0
with k.chat("dong"):
    for i in range(16):
        a = i * TAU / 16
        k.ong("#b98f45", [(x, r * math.cos(a), r * math.sin(a)) for x, r in ((-.5, .1), (-.42, .27), (-.25, .41), (0, .45), (.25, .41), (.42, .27), (.5, .1))], .008, 4)
    for x, r in ((-.42, .27), (-.25, .412), (0, .452), (.25, .412), (.42, .27)):
        k.vanh("#a87f3a", x, 0, 0, r, .012, rz=math.pi / 2, canh=22, ngang=4)
    for s in (-1, 1):
        k.ong("#a87f3a", [(s * .48, 0, 0), (s * .55, 0, 0)], [.13, .11], 10)
with k.chat("son"):
    for i in range(22):  # bóng số dồn dưới đáy lồng
        a, r = i * 2.4, .062 * math.sqrt(i % 11)
        k.cau(("#d9d0b4", "#b8433a", "#d0a040")[i % 3], (i % 5 - 2) * .1 + .02 * (i % 3), -.31 + .1 * (i // 11) + abs(r) * .25, r * math.sin(a) * 1.1, .055, muc=1)
with k.chat("thep"):
    k.ong("#8d9295", [(-.85, 0, 0), (.95, 0, 0)], .018, 8)
    k.ong("#8d9295", [(.95, 0, 0), (.95, .3, 0)], .014, 6)
with k.chat("go-tron"):
    with k.tai(1.04, .3, 0, rz=math.pi / 2):
        k.tien("#6d3f28", [(-.08, .016), (-.05, .026), (.04, .028), (.09, .018), (.1, .003)], 8)
k.xong(dam=.1, tia=1, dat=False)
k = Khoi("gia-long")  # bàn và giá đỡ lồng, trục ở y = 1.55
with k.chat("vai"):  # khăn trải bàn rủ nếp
    for a, b, ry, L in ((0, .47, 0, 2.24), (1.12, 0, math.pi / 2, .94), (-1.12, 0, -math.pi / 2, .94), (0, -.47, math.pi, 2.24)):
        with k.tai(a, 0, b, ry=ry):
            vai2(k, lambda u, v: ((u - .5) * L, .04 + .98 * v, .035 * math.sin(u * L * 26) * (1 - v) ** .7), int(L * 14), 3, lambda i, j: "#a7803a" if j == 0 else "#8a2628")
    k.hop("#8a2628", 0, 1.03, 0, 2.3, .035, 1.0, vat=.015)
with k.chat("go-tron"):
    k.hop(GO, 0, 1.0, 0, 2.2, .03, .9)
    for s in (-1, 1):
        k.hop(GO, s * .75, 1.065, 0, .12, .04, .62, vat=.008)
with k.chat("thep"):
    for s in (-1, 1):
        k.ong("#8d9295", [(s * .75, 1.07, .26), (s * .75, 1.53, 0), (s * .75, 1.07, -.26)], .018, 6)
        k.vanh("#7b8083", s * .75, 1.55, 0, .035, .013, rz=math.pi / 2, canh=12, ngang=5)
with k.chat("son"), k.chi("gan"):  # vài bóng số đã gọi nằm trong khay
    k.hop("#54402e", 0, 1.06, .34, .7, .025, .14)
    for i in range(5):
        k.cau(("#d9d0b4", "#b8433a", "#d0a040")[i % 3], -.26 + i * .13, 1.11, .34, .05, muc=2)
k.xong(dam=.2, tia=2, dat=False)

k = Khoi("cot-thung")  # cột thép cao 1 m, đỉnh ở y = 0, kéo dài được
with k.chat("kim-loai"):
    k.tru("#6f767a", 0, -.5, 0, .095, .105, 1.0, 14)
k.xong(dam=.15, tia=1, dat=False)
k = Khoi("dia-thung")  # mặt đứng của cột: hai đĩa đỏ cho hai người múa
for z in (-.52, .52):
    with k.chat("kim-loai"), k.chi("gan"):
        k.tien("#7d2a28", [(-.085, .0), (-.08, .27), (-.06, .295), (-.012, .3), (-.0, .29)], 18, tam=(0, z), dau=False)
        k.vanh(VANG, 0, -.03, z, .298, .01, canh=18, ngang=4)
        k.ong(SAT, [(0, -.1, z), (0, -.2, z * .85), (0, -.24, 0)], .025, 6)
    with k.chat("cao-su"), k.chi("gan"):  # mặt cao su chống trượt có vành
        k.tien("#7b2a26", [(-.01, .292), (.012, .28), (.012, .2), (.016, .19), (.016, .1), (.012, .09), (.012, 0)], 18, tam=(0, z), dau=False)
    with k.chi("xa"), k.chat("kim-loai"):
        con_vat.tien_tho(k, ["#7d2a28"] * 3 + [VANG] * 2 + ["#7b2a26"] * 3, [(-.085, 0), (-.08, .27), (-.041, .297), (-.04, .306), (-.022, .306), (-.021, .297), (.012, .283), (.014, 0)], 20, (0, z))
        hop_nhe(k, SAT, 0, -.17, z * .8, .05, .16, .05)
with k.chat("kim-loai"):
    k.ong(SAT, [(0, -.13, -.62), (0, -.13, .62)], .045, 8)
    k.tru("#5a6165", 0, -.11, 0, .12, .12, .16, 12)
k.xong(dam=.1, tia=1, dat=False, xa=700)
k = Khoi("loc-do")  # cây nêu treo lộc cuối hàng cột
with k.chat("go-tron", huong="y"):  # thân tre có mắt
    P = [(0, 0, 0), (0, 1.7, 0), (.02, 3.4, 0), (.2, 4.35, 0), (.62, 5.0, 0), (1.3, 5.4, 0)]
    k.ong("#8b8a52", P, [.065, .058, .046, .034, .024, .01], 9)
    for i in range(10):
        k.vanh("#6f6d3e", .0, .3 + i * .33, 0, .064 - i * .0018, .007, canh=12, ngang=4)
with k.chat("la-xanh"):
    for i in range(44):
        t = i / 44; x, y = .1 + t * 1.2, 4.05 + 1.35 * math.sin(t * 1.5)
        k.la("#4b6b32", (x, y, 0), (math.cos(i * 2.4), .15 - .5 * (i % 3), math.sin(i * 2.4)), .42, .045, "#7d9450", .3, dot=2)
with k.chat("vai"):
    k.ong("#8e2a28", [(1.3, 5.4, 0), (1.3, 4.7, 0)], .01, 4)
    for i in range(12):  # tua
        a = i * TAU / 12; k.ong("#a8322c", [(1.3 + math.sin(a) * .06, 3.99, math.cos(a) * .06), (1.3 + math.sin(a) * .085, 3.68, math.cos(a) * .085)], .008, 3)
with k.o("sang"), k.chat("vai"):  # đèn lồng vải có nan
    k.tien("#b5352e", [(4.4 + .36 * math.cos(a), max(.13, .33 * math.sin(a) ** .8)) for a in np.linspace(math.pi - .25, .25, 9)], 20, tam=(1.3, 0), nep=.02, so_nep=12)
with k.chat("go-tron"):
    k.tru(VANG, 1.3, 4.77, 0, .14, .14, .05, 12).tru(VANG, 1.3, 4.03, 0, .14, .14, .05, 12)
k.xong(dam=.1, tia=1)

k = Khoi("quay-nem")  # quầy ném vòng: người đứng ở x = 0 nhìn về +x, chai đặt trên bậc từ x = 3
with k.chat("go"):
    k.hop("#5b7f86", .75, .48, 0, .46, .94, 4.6, vat=.01)
with k.chat("go-tron"):
    k.hop("#8d6c4b", .75, .99, 0, .72, .05, 4.8, vat=.01)
    for i, (x, y) in enumerate(((3.4, .5), (4.5, .75), (5.6, 1.0))):  # ba bậc bày chai: ván mặt, thành ván ngang
        for j in range(4):
            k.hop(("#94744f", "#866641")[j % 2], x - .41 + j * .275, y - .02, 0, .268, .04, 4.6, vat=.004, lech=.08)
        for j in range(3):
            k.hop("#6f5236", x - .54, y * (.17 + j * .3), 0, .025, y * .28, 4.56, vat=.004, lech=.1)
        for z in (-2.28, 2.28):
            k.hop("#6a4d33", x, y / 2 - .03, z, 1.05, y - .06, .03, vat=.004)
    for x in (.6, 6.5):
        for z in (-2.5, 2.5):
            k.hop("#7b5c40", x, 1.7, z, .09, 3.4, .09, vat=.008)
    for z in (-2.5, 2.5):
        for a, b in (((.6, 3.4), (3.55, 4.24)), ((3.55, 4.24), (6.5, 3.4))):
            k.hop("#7b5c40", (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z, math.dist(a, b), .08, .05, rz=math.atan2(b[1] - a[1], b[0] - a[0]))
        k.hop("#7b5c40", 3.55, 3.36, z, 5.9, .08, .05)
    for x, y in ((.6, 3.38), (3.55, 4.22), (6.5, 3.38)):
        k.hop("#7b5c40", x, y, 0, .07, .08, 5.0)
with k.chat("vai"):  # mái bạt sọc, diềm rủ hình răng, bạt trước quầy
    vai2(k, lambda u, v: (.2 + 6.7 * v, 3.38 + .93 * (1 - abs(2 * v - 1)) - .05 * math.sin(math.pi * u * 2) ** 2 * math.sin(math.pi * 2 * v) ** 2, -2.62 + 6.0 * u - .0), 16, 8, lambda i, j: (DO, KEM)[i // 2 % 2])
    for x in (.2, 6.9):
        vai2(k, lambda u, v: (x, 3.38 - v * (.16 + .1 * abs(math.sin(u * 8 * math.pi))), -2.62 + 6.0 * u), 48, 1, lambda i, j: (DO, KEM)[i // 6 % 2])
    vai2(k, lambda u, v: (.5 + .015 * math.sin(u * 120), .04 + .92 * v, -2.3 + 4.6 * u), 72, 1, lambda i, j: (DO, KEM)[i // 6 % 2])
    vai2(k, lambda u, v: (6.52 + .02 * math.sin(u * 50), .02 + 3.38 * v, -2.5 + 5 * u), 40, 1, "#47636e")
with k.chat("long"):  # gấu bông treo vách
    for i in range(7):
        z, y, c = -1.95 + i * .65, 2.2 + .35 * (i % 2), ("#a9764e", "#c98a94", "#7d93a8", "#cbb68f", "#8b6a4c")[i % 5]
        k.nan([((6.36, y, z), (.1, .14, .12), 0, c), ((6.34, y + .22, z), (.1, .105, .115), 0, c), ((6.26, y + .19, z), (.05, .04, .05), 0, KEM)]
              + [((6.36, y + .31, z + s * .09), (.025, .042, .042), 0, c) for s in (-1, 1)] + [((6.32, y + .04, z + s * .14), (.045, .09, .05), 0, c) for s in (-1, 1)] + [((6.3, y - .14, z + s * .08), (.09, .055, .055), 0, c) for s in (-1, 1)], luoi=.022, giu=.35)
        with k.chi("gan"), k.chat("nhua"):
            for s in (-1, 1):
                k.cau("#161414", 6.243, y + .25, z + s * .04, .012, muc=1)
            k.cau("#161414", 6.213, y + .205, z, .015, muc=1)
            k.ong("#c9c2b0", [(6.36, y + .3, z), (6.44, 3.2, z)], .004, 3)
day_den(k, [(.14, 3.36, -2.5 + i * .5) for i in range(12)], DEN, .05)
k.xong(dam=.25, tia=2, xa=2200)
k = Khoi("chai-nem")
with k.o("mau"), k.chat("men"):
    k.tien("#ffffff", [(0, .11), (.012, .126), (.03, .13), (.27, .13), (.33, .118), (.42, .062), (.5, .046), (.6, .043)], 16)
    k.tien("#ffffff", [(.595, .043), (.602, .056), (.628, .058), (.638, .05)], 16)
with k.chat("son"):  # nhãn giấy, nắp thiếc
    k.tien("#d8ccaa", [(.09, .1315), (.24, .1315)], 16, dau=False)
    k.tien("#8c8f8c", [(.636, .055), (.662, .05), (.67, .02)], 16)
k.mau_san = {"mau": "#4f7f5c"}
k.xong(dam=.15, tia=1, dat=False)

k = Khoi("vong-nem")  # vòng mây quấn hai sợi, buộc vải đỏ chỗ nối
with k.chat("go-tron"):
    for p in (0, math.pi):
        k.ong("#a88750", [((.2 + .011 * math.cos(a * 9 + p)) * math.cos(a), .011 * math.sin(a * 9 + p), (.2 + .011 * math.cos(a * 9 + p)) * math.sin(a)) for a in np.linspace(0, TAU, 49)], .0125, 4)
with k.chat("vai"):
    k.ong("#a3302b", [(.2 * math.cos(a), 0, .2 * math.sin(a)) for a in np.linspace(-.22, .22, 5)], .027, 8)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("xe-loa")  # xe loa dạo phố: xe tải chở sân khấu nhỏ, loa phóng thanh và dây đèn
v = Vo(*vo_xe([(.46, 1.2, 2.95, .98, 9), (.58, 1.2, 3.04, 1.03, 8), (1.3, 1.2, 3.05, 1.05, 8), (1.5, 1.2, 2.99, 1.045, 8), (2.08, 1.22, 2.72, 1.0, 8), (2.28, 1.26, 2.54, .94, 7), (2.36, 1.34, 2.4, .8, 6)], K=24, oc=.5))
v.cat("z+", bo_goc([(-.92, 1.5), (.92, 1.5), (.86, 2.1), (-.86, 2.1)], .08), KINH_XE, chat="kinh", sau=.014)
v.cat("x", bo_goc([(2.78, 1.5), (2.56, 2.06), (1.5, 2.06), (1.5, 1.5)], .06), KINH_XE, chat="kinh", sau=.012)
khe(v, "x", [(1.42, .62), (1.42, 2.14), (2.6, 2.14), (2.84, 1.5), (2.84, .62)], kin=False)
v.cat("z+", bo_goc([(-.5, .86), (.5, .86), (.5, 1.1), (-.5, 1.1)], .04), "#16181a", chat="nhua", sau=.02)
v.cat("z+", bo_goc([(-.96, .5), (.96, .5), (.96, .74), (-.96, .74)], .04), "#c9c8c0", chat="men")
v.ve(k)
for s in (1, -1):
    den_tron(k, s * .74, .96, 3.03, .12)
    k.hop("#8f221c", s * .95, .66, -3.89, .16, .1, .03, vat=.008)
    with k.chat("nhua"):
        k.ong(NHUA_DEN, [(s * 1.0, 1.6, 2.7), (s * 1.17, 1.72, 2.78), (s * 1.17, 1.95, 2.78)], .014, 5)
        k.hop(NHUA_DEN, s * 1.18, 1.84, 2.76, .05, .3, .17, vat=.02)
gat_mua(k, [((.5, 1.47, 3.0), (.02, 1.56, 2.97)), ((-.1, 1.47, 3.0), (-.6, 1.56, 2.97))])
bien_so_xe(k, .6, 3.06), bien_so_xe(k, .56, -3.9, True)
with k.chat("kim-loai"):
    for s in (-1, 1):  # sắt xi, đà ngang, cột mái
        k.hop("#33363a", s * .42, .55, -.9, .1, .2, 5.98)
        for z in (-3.05, -1.0, 1.0):
            k.ong("#8b8f90", [(s * 1.08, 1.05, z), (s * 1.08, 3.1, z)], .028, 7)
        k.ong("#8b8f90", [(s * 1.08, 3.1, -3.1), (s * 1.08, 3.1, 1.1)], .025, 6)
        k.ong("#8b8f90", [(s * 1.12, 1.55, -3.05), (s * 1.12, 1.55, .3)], .018, 5)
    for i in range(6):
        k.hop("#33363a", 0, .68, -3.0 + i * .8, 2.1, .08, .07)
with k.o("mau"), k.chat("men"):  # thùng lửng có bản lề, gờ
    for s in (-1, 1):
        k.hop("#ffffff", s * 1.13, .87, -1.0, .045, .36, 4.3, vat=.008)
        with k.chi("gan"):
            for i in range(8):
                k.hop("#ffffff", s * 1.16, .87, -2.95 + i * .55, .02, .34, .05, vat=.005)
    k.hop("#ffffff", 0, .87, -3.13, 2.3, .36, .045, vat=.008).hop("#ffffff", 0, .87, 1.13, 2.3, .36, .045, vat=.008)
    k.hop("#33363a", 0, .66, -3.52, 2.1, .04, .72, vat=.006).hop("#33363a", 0, .62, -3.87, 2.1, .16, .04, vat=.006)
with k.chat("son"):  # máy phát điện sau thùng
    k.hop("#a3382c", -.3, .98, -3.5, .62, .38, .4, vat=.03).hop("#26282a", -.3, .74, -3.5, .72, .1, .5, vat=.01)
    with k.chi("gan"):
        for i in range(6):
            k.hop("#26282a", -.3, .86 + i * .045, -3.705, .4, .018, .01, vat=.003)
        k.tru("#c9b04a", .3, .92, -3.5, .12, .12, .46, 10)
with k.chat("go-tron", huong="z"):
    for i in range(8):
        k.hop("#7d6146", -.98 + i * .28, .74, -1.0, .272, .04, 4.24, vat=.004, lech=.08)
for s in (-1, 1):  # loa thùng quay ra sau
    with k.tai(s * .72, 1.3, .72, ry=math.pi):
        k.hop("#242427", 0, 0, 0, .62, 1.05, .5, vat=.015)
        k.hop("#3a3b3e", 0, 0, .252, .56, .98, .01, vat=.003)
        with k.chi("gan"):
            for y, r in ((-.2, .24), (.28, .16)):
                with k.tai(0, y, .258, rx=math.pi / 2):
                    k.tien("#151517", [(0, r), (.02, r * .95), (.016, r * .8), (.0, r * .35), (.02, r * .28), (.026, 0)], 14)
    with k.tai(s * .52, 2.72, 2.35, rx=math.pi / 2), k.chat("son"):  # loa phóng thanh nhôm: miệng loe, củ loa sau lưng
        k.tien("#b9bab4", [(-.28, 0), (-.27, .09), (-.12, .095), (-.1, .06), (.08, .1), (.2, .17), (.32, .29), (.39, .42), (.4, .425), (.385, .41), (.3, .27), (.18, .155), (.05, .08), (.05, 0)], 18)
        k.tien("#8d8f8c", [(.0, .0), (.02, .075), (.2, .055), (.22, 0)], 10)
    with k.chat("kim-loai"):
        k.ong("#5f666b", [(s * .52, 2.3, 2.1), (s * .52, 2.66, 2.2)], .025, 6)
with k.chat("kim-loai"):
    k.ong("#5f666b", [(-.8, 2.42, 2.1), (.8, 2.42, 2.1)], .022, 6)
with k.chat("vai"):  # mái bạt sọc căng trên vì cong, diềm rủ, băng vải hông
    vai2(k, lambda u, v: (1.25 * math.cos(v * math.pi), 3.1 + .55 * math.sin(v * math.pi) - .025 * math.sin(u * 4 * math.pi) ** 2, 1.25 - 4.4 * u), 16, 10, lambda i, j: (DO, KEM)[i // 2 % 2])
    for s in (-1, 1):
        vai2(k, lambda u, v: (s * 1.255, 3.1 - v * (.12 + .08 * abs(math.sin(u * 8 * math.pi))), 1.25 - 4.4 * u), 48, 1, lambda i, j: (DO, KEM)[i // 6 % 2])
        vai2(k, lambda u, v: (s * (1.15 + .012 * math.sin(u * 60)), 1.08 + .46 * v, -3.05 + 3.35 * u), 24, 1, "#8c2a2a")
        chu(k, "HỘI CHỢ ĐÊM", s * 1.17, 1.31, -1.38, .22, "#e8d29a", 2.9, ry=s * math.pi / 2, day=.004)
for s in (-1, 1):
    day_den(k, [(s * 1.28, 3.1, -3.05 + i * .47) for i in range(10)], DEN, .045)
k.mau_san = {"mau": "#d8d2c0"}
hoan(k)
xuat("hoi-cho", 1.0)

