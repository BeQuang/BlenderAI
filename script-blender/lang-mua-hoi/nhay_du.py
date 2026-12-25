"""Nhảy dù: chòi đăng ký có ống gió, cánh dù bảy múi kèm dây, ba lô dù, bia đáp vẽ trên đất.

Chạy: python3 nhay_du.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", do="vai", vang="vai", xanh="vai", trang="vai")
TRANG, DEN, CAM, XANH, VANG, GO = "#dedbd0", "#26282b", "#c0692f", "#33618f", "#c99f42", "#80603f"

def ba_lo_du(k, c, o="goc", s=1.0):
    """Ba lô dù: khoang chính và khoang dù phụ có nắp gập, dây đùi, tay giật; lưng áp mặt z = 0."""
    with k.chat("vai", co=.3), k.o(o):
        k.nan([((0, -.03, -.095), (.165, .17, .085), 0, c), ((0, .13, -.085), (.15, .1, .07), 0, c), ((0, -.14, -.09), (.15, .09, .08), 0, c), ((0, .2, -.06), (.12, .06, .05), 0, c)], luoi=.02, muot=5, giu=.45)
        k.hop(c, 0, .055, -.175, .25, .13, .02, rx=.08, vat=.008).hop(c, 0, -.1, -.182, .25, .16, .02, rx=-.06, vat=.008)  # nắp gập
    with k.chat("vai", co=.3):
        for q in (-1, 1):
            k.ong(DEN, [(q * .1, .235, -.05), (q * .125, .22, -.012), (q * .13, .05, -.012), (q * .12, -.15, -.016), (q * .1, -.2, -.05)], .02, 7, det=.25)
            k.hop(DEN, q * .06, -.02, -.187, .02, .36, .008, vat=.002)
        k.hop(DEN, 0, -.022, -.188, .24, .016, .012, vat=.003)
    with k.chat("thep"), k.chi("gan"):
        for q in (-1, 1):
            k.vanh("#9a9f9f", q * .128, .1, -.004, .017, .0035, rx=math.pi / 2, canh=10, ngang=4)
        k.ong("#9a9f9f", [(.03, .06, -.187), (.03, .045, -.2), (-.03, .045, -.2), (-.03, .06, -.187)], .003, 4)
    with k.chat("nhua"):
        k.cau(CAM, .135, -.13, -.165, .025, .02, .022, 1)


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


k = Khoi("nd-quay")  # chòi 5 x 4 m, mặt trước +z, cánh dù cũ làm mái
with k.chat("be-tong"):
    k.hop("#a5a198", 0, .1, 0, 5.4, .2, 4.4, vat=.015)
with k.chat("go-tron"):
    for x in (-2.3, 2.3):
        for z in (-1.8, 1.8):
            k.tien("#76553a", [(.2, .075), (2.95, .062)], 10, tam=(x, z))
            k.ong("#76553a", [(x, 2.25, z), (x * .78, 2.82, z)], .035, 6)
        k.ong("#76553a", [(x, 2.88, -2.3), (x, 2.88, 2.3)], .055, 7)
    for z in (-1.8, 1.8):
        k.ong("#76553a", [(-2.6, 2.86, z), (2.6, 2.86, z)], .055, 7)
        k.ong("#76553a", [(0, 2.86, z), (0, 3.6, z)], .045, 6)
    for i in range(18):  # vách ván sơn xanh bạc
        k.hop(("#6d8894", "#7b949d", "#648090")[i * 5 % 3], -2.17 + i * .2555, 1.5, -1.75, .248, 2.55, .03, vat=.004, lech=.06)
    for y in (.6, 2.4):
        k.hop("#6d5139", 0, y, -1.71, 4.6, .08, .05)
    for i in range(16):  # quầy ván đứng
        k.hop((GO, "#76583a", "#8a6947")[i * 7 % 3], -1.97 + i * .2625, .74, 1.49, .255, 1.06, .025, vat=.004, lech=.08)
    for s in (-1, 1):
        k.hop(GO, s * 2.08, .74, 1.2, .025, 1.06, .56)
    k.hop("#6d5139", 0, 1.32, 1.2, 4.5, .05, .82, vat=.012)
    k.hop("#6d5139", 0, 2.05, -1.62, 4.2, .06, .08)
with k.chat("vai"):  # cánh dù căng làm mái, võng giữa các múi, mép rủ
    vai2(k, lambda u, v: (-3 + 6 * u, 2.92 + .8 * math.sin(u * math.pi) ** .9 - .05 * abs(math.sin(u * 7 * math.pi)) + .1 * (1 - v) - .06 * math.sin(v * math.pi), 2.5 - 5 * v), 42, 8, lambda i, j: (CAM, TRANG)[i // 6 % 2])
    vai2(k, lambda u, v: (-3 + 6 * u, 3.02 + .8 * math.sin(u * math.pi) ** .9 - .05 * abs(math.sin(u * 7 * math.pi)) - v * (.1 + .08 * abs(math.sin(u * 14 * math.pi))), 2.5), 84, 1, lambda i, j: (CAM, TRANG)[i // 12 % 2])
for i, c in enumerate(("#93383a", XANH, "#3c7a5a")):  # ba lô treo trên vách
    with k.tai(-1.5 + i * 1.5, 1.7, -1.56, s=1.45, ry=math.pi):
        ba_lo_du(k, c)
with k.chat("son"):
    k.hop("#2f4f63", 0, .82, 1.515, 2.6, .5, .03, vat=.008)
chu(k, "NHẢY DÙ", 0, .82, 1.532, .28, "#e2d9bd", 2.3, day=.008)
with k.chat("kim-loai"):  # cột ống gió
    k.tien("#8f9699", [(0, .06), (5.6, .035), (5.65, .0)], 9, tam=(3.3, -1.6))
    k.hop("#6b7276", 3.3, .015, -1.6, .3, .03, .3)
    with k.tai(3.36, 5.35, -1.6, rz=math.pi / 2):
        k.vanh("#6b7276", 0, 0, 0, .33, .012, canh=20, ngang=4)
with k.chat("vai"):
    m = 16
    for mat_ in (1, -1):
        for i in range(5):
            V = []
            for q in range(4):
                t = (i + q / 3) / 5; r = .33 - .2 * t; x, y = 3.37 + 2.08 * t, 5.35 - .55 * t * t
                V += [(x, y + math.cos(a) * r * (1 - .1 * t) , -1.6 + math.sin(a) * r + .05 * math.sin(t * 6)) for a in np.arange(m) * TAU / m]
            F = [[q * m + j, q * m + (j + 1) % m, (q + 1) * m + (j + 1) % m, (q + 1) * m + j] for q in range(3) for j in range(m)]
            k.them(V, F if mat_ > 0 else [f[::-1] for f in F], (CAM, TRANG)[i % 2])
k.xong(dam=.25, tia=6)

k = Khoi("nd-du")  # cánh dù 7,4 m, gốc là hai vai người nhảy, mặt trước +z
m, n = 9, 8  # chín khoang gió, mỗi khoang phồng giữa hai đường may
def diem(u, t, day):  # u: 0..m theo sải, t: 0 mép trước .. 1 mép sau
    a = (u / m - .5) * 1.55; f = u - math.floor(u) if u < m else 0
    day_ = .42 * (2.6 * math.sqrt(max(0, t)) * (1 - t) * .62 + .05 * (1 - t))
    phong = math.sin(math.pi * f)
    r = 5.2 + (day_ + .075 * phong * (1 - .5 * t) if not day else -.05 - .03 * phong)
    if day:
        r += .05 * t
    return (math.sin(a) * r * .98, math.cos(a) * r + .5, 1.15 - t * 2.5 + (.0 if day else -.14 * (1 - t) ** 4))
Ts = [0, .03, .1, .22, .38, .55, .72, .88, 1]
with k.chat("vai"):
    for i in range(m):
        with k.o("mau" if i % 2 == 0 else "goc"):
            c = "#ffffff" if i % 2 == 0 else TRANG
            for day in (0, 1):
                V = [diem(i + d / 4, t, day) if d < 4 else diem(i + .99999, t, day) for t in Ts for d in range(5)]
                F = [[j * 5 + d, (j + 1) * 5 + d, (j + 1) * 5 + d + 1, j * 5 + d + 1] for j in range(8) for d in range(4)]
                F = F if not day else [f[::-1] for f in F]
                k.them(V, F, c); k.them(np.array(V), [f[::-1] for f in F], "#c9c5b8" if i % 2 else c)
    for i in range(m + 1):  # sườn vải giữa khoang, hai mặt; hai bên có tấm ổn định
        P = [diem(min(i, m), t, 0) for t in Ts] + [diem(min(i, m), t, 1) for t in Ts[::-1]]
        k.them(P, [list(range(len(P)))], "#b9b6aa"); k.them(P, [list(range(len(P)))[::-1]], "#b9b6aa")
with k.chat("vai"):  # dây dù bốn hàng, gom về hai chùm trên vai
    for i in range(0, m + 1):
        q = 1 if i > m / 2 else -1
        for t, s in ((.05, .1), (.32, .05), (.6, -.03), (.9, -.09)):
            p = np.array(diem(i, t, 1)); g = np.array((.26 * q, .55, s))
            k.ong("#3a3d42", [tuple(p), tuple(g)], .0055, 3)
    for q in (-1, 1):
        for s in (.1, .05, -.03, -.09):
            k.ong("#26282b", [(.26 * q, .56, s), (.26 * q, .1, s * .4)], .013, 5, det=.4)
        k.ong("#d8d5c8", [diem(4.5 + q * 4.2, 1, 1), (.4 * q, .75, -.2)], .005, 3)
        k.vanh("#c9a042", .4 * q, .68, -.2, .06, .012, rx=math.pi / 2, canh=12, ngang=4)
k.mau_san = {"mau": "#b5542e"}
k.xong(dam=0, tia=2, dat=False)

k = Khoi("nd-balo")  # đeo sau lưng, gốc ở giữa lưng, lưng áp vào mặt +z
ba_lo_du(k, "#ffffff", o="mau")
k.mau_san = {"mau": "#93383a"}
k.xong(dam=0, tia=1, dat=False)

k = Khoi("nd-dich")  # bia đáp bán kính 9 m, sát mặt đất
N = 72
def vanh_dat(R0, y, c, so):  # tấm bạt trải: mép hơi lượn, nhàu nhẹ
    for r0, r1 in zip(R0, R0[1:]):
        V = [(math.sin(i * TAU / N) * r, y + .012 * math.sin(i * 1.3 + r * 2 + so) * (r > 1), math.cos(i * TAU / N) * r) for r in (r0, r1) for i in range(N)]
        k.them(V, [[i, N + i, N + (i + 1) % N, (i + 1) % N] for i in range(N)], c, lech=.03)
with k.chat("vai", co=3.0):
    for R0, y, c in (((6, 7, 8, 9), .05, "#a03a3a"), ((3, 4, 5, 6), .05, TRANG), ((1, 2, 3), .05, "#a03a3a"), ((.02, 1), .058, VANG)):
        vanh_dat(R0, y, c, 1)
with k.chat("kim-loai"), k.chi("gan"):  # cọc ghim quanh mép
    for i in range(24):
        a = i * TAU / 24; k.tru("#6b7276", math.sin(a) * 8.85, .06, math.cos(a) * 8.85, .05, .05, .03, 6)
k.xong(dam=0, tia=1)

xuat("nhay-du", 12)
