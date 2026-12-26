"""Hầm bí mật của nhóm phi vụ: thùng hàng mở vách trước, bảng ghim kế hoạch, bàn bản đồ.

Chạy: python3 phi_vu.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", xam="be-tong", vang="vang")
XANH, DEN, GO, GO2, DO, GIAY = "#3c5f66", "#232527", "#8a6440", "#553924", "#a5302a", "#d8d0b8"


def chu(k, s, x, y, z, cao, c, rong=None, ry=0, o="goc", chat="son", day=.01, min_=2):
    """Chữ thật căn giữa tại (x, y, z), cao là chiều cao chữ hoa, rong là bề rộng tối đa. Bản xa thay bằng một vạch màu."""
    cv = bpy.data.curves.new("chu", "FONT")
    cv.body, cv.resolution_u, cv.align_x, cv.extrude = s, min_, "CENTER", day / 2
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


def vai2(k, c, f, n, m):
    """Tấm vải hai mặt: f(u, v) -> điểm, u, v chạy 0..1."""
    V = [f(i / n, j / m) for i in range(n + 1) for j in range(m + 1)]
    F = [[i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1] for i in range(n) for j in range(m)]
    k.them(V, F, c).them(V, [g[::-1] for g in F], c)


def vach_ton(k, c, L, H, buoc=.4, go=.035, lech=.05):
    """Vách tôn sóng vuông hướng +z, giữa mép dưới ở gốc. Mỗi tấm rộng chừng 1 m hơi lệch màu."""
    n = max(1, round(L / buoc))
    b, C = L / n, mau(c)
    X = [(-L / 2 + (i + q) * b, z) for i in range(n) for q, z in ((0, 0), (.6, 0), (.68, go), (.92, go))] + [(L / 2, 0)]
    mc = np.repeat(1 + rng.uniform(-lech, lech, n // 4 + 2), 16)[:len(X)]
    V, M = [], []
    for y, t in ((0, .72), (.5, .95), (H, 1)):
        V += [(x, y, z) for x, z in X]
        M += [C * a * t for a in mc]
    q = len(X)
    k.them(V, [[r * q + i, r * q + i + 1, (r + 1) * q + i + 1, (r + 1) * q + i] for r in range(2) for i in range(q - 1)], np.array(M),
           nhe=([(-L / 2, 0, 0), (L / 2, 0, 0), (L / 2, H, 0), (-L / 2, H, 0)], [[0, 1, 2, 3]], [q + q // 2] * 4))


k = Khoi("ham-phi-vu")  # thùng công-ten-nơ cũ dài 7 m theo x, sâu 2,8 m, mặt mở hướng +z
with k.chat("kim-loai"):
    for x, z, ry, L in ((0, -1.36, 0, 6.9), (-3.42, 0, TAU / 4, 2.7), (3.42, 0, -TAU / 4, 2.7)):  # vách tôn dập sóng, thấy cả hai mặt
        with k.tai(x, .16, z, ry=ry):
            vach_ton(k, "#54747a", L, 2.72, .28, .045)
        with k.tai(x, .16, z, ry=ry + math.pi):
            vach_ton(k, XANH, L, 2.72, .28, .045)
    with k.tai(0, 2.9, -1.38, rx=TAU / 4):  # nóc
        k.them([(-3.45, 0, 0), (3.45, 0, 0), (3.45, 2.78, 0), (-3.45, 2.78, 0)], [[0, 1, 2, 3]], "#4c6a70")
    with k.tai(0, 2.96, 1.4, rx=-TAU / 4):
        vach_ton(k, XANH, 6.9, 2.78, .3, .02)
    for y in (.08, 2.92):  # khung chịu lực
        for z in (-1.38, 1.38):
            k.hop("#2f4d54", 0, y, z, 7, .16, .12, vat=.012)
        for s in (1, -1):
            k.hop("#2f4d54", s * 3.46, y, 0, .12, .16, 2.8, vat=.012)
    for s in (1, -1):
        for z in (-1.38, 1.38):
            k.hop("#2f4d54", s * 3.45, 1.5, z, .16, 2.9, .16, vat=.012)
            for y in (.09, 2.93):
                k.hop("#43494b", s * 3.44, y, z, .2, .17, .2, vat=.012)
        with k.tai(s * 4.12, 1.5, 1.72, ry=s * -.55):  # cánh cửa có thanh khoá, bản lề
            with k.tai(0, -1.3, .02):
                vach_ton(k, "#48696f", 1.34, 2.6, .27, .03)
            with k.tai(0, -1.3, -.02, ry=math.pi):
                vach_ton(k, "#48696f", 1.34, 2.6, .27, .03)
            for e in (1, -1):
                k.hop("#2f4d54", e * .7, 0, 0, .07, 2.72, .09, vat=.01).hop("#2f4d54", 0, e * 1.33, 0, 1.46, .07, .09, vat=.01)
                k.ong("#8b9091", [(e * .3, -1.3, .1), (e * .3, 1.3, .1)], .018, 7)
                k.hop("#8b9091", e * .3 + .1, -.2, .115, .26, .035, .012, vat=.003)
                for y in (-1.1, -.4, .5, 1.15):
                    k.hop("#5c6264", e * .3, y, .1, .08, .05, .05, vat=.005)
with k.chat("go"):  # sàn gỗ dán
    for i in range(7):
        k.hop("#7d6246", -2.94 + i * .98, .15, 0, .97, .03, 2.66, vat=.003, lech=.08)
    for x, y, w, h in ((0, 2.68, 4.3, .08), (0, .8, 4.3, .08), (-2.11, 1.74, .08, 1.8), (2.11, 1.74, .08, 1.8)):
        k.hop(GO2, x, y, -1.24, w, h, .06, vat=.008)
with k.chat("dat-nung"):
    k.hop("#a07a4e", 0, 1.74, -1.27, 4.16, 1.82, .03, vat=.003)
ghim = []
r2 = np.random.default_rng(7)
with k.chat("son"):  # giấy ghim hơi lệch, có chữ, ảnh đen trắng, dây đỏ nối
    for i, (x, y, w, h, c) in enumerate([(-1.6, 2.2, .5, .38, GIAY), (-1.0, 1.55, .42, .52, "#c9cdc8"), (-1.65, 1.35, .46, .34, "#cdb873"), (-.2, 2.15, .8, .56, "#a9bcab"), (.75, 2.25, .4, .5, GIAY), (1.55, 2.1, .56, .42, "#cbb3a0"), (.35, 1.3, .52, .38, "#cdb873"), (1.15, 1.45, .5, .5, "#c9cdc8"), (1.75, 1.3, .3, .4, GIAY)]):
        with k.tai(x, y, -1.247 + i % 2 * .004, rz=float(r2.uniform(-.07, .07))):
            k.hop(c, 0, 0, 0, w, h, .004, vat=.0005)
            with k.chi("gan"):
                if i in (1, 4, 7):  # ảnh chân dung nghi phạm
                    k.hop("#55534e", 0, h * .12, .003, w * .8, h * .62, .002, vat=.0003).cau("#aaa69c", 0, h * .2, .005, .055, .07, .004, 2).cau("#8b877e", 0, h * -.08, .005, .11, .07, .004, 2)
                    k.hop("#3a3834", 0, -h * .34, .003, w * .6, .012, .002, vat=.0003)
                elif i == 3:  # sơ đồ mặt bằng
                    for a, b, u, v in ((0, .2, .66, .01), (0, -.2, .66, .01), (-.33, 0, .01, .4), (.33, 0, .01, .4), (-.05, .05, .01, .3), (.14, -.02, .37, .01)):
                        k.hop("#2f4a5a", a, b, .003, u, v, .002, vat=.0003)
                    k.ong(DO, [(-.28, -.14, .005), (-.12, -.12, .005), (-.1, .12, .005), (.2, .1, .005)], .005, 4)
                else:
                    for j in range(5):
                        k.hop("#5a5348", -w * .04 * (j % 3), h * .3 - j * h * .15, .003, w * (.78 - .1 * (j % 3)), .01, .002, vat=.0003)
        k.cau(DO, x, y + h / 2 - .03, -1.225, .016, .016, .014, 1)
        ghim.append((x, y + h / 2 - .03, -1.222))
    for a, b in ((0, 3), (3, 4), (3, 1), (1, 6), (6, 7), (4, 5), (5, 7), (2, 1), (7, 8)):
        k.ong(DO, [ghim[a], ghim[b]], .005, 4)
# Bàn bản đồ, có mô hình nhà và cờ
with k.chat("go"):
    for i in range(5):
        k.hop(GO, 0, .855, -.11 + i * .23, 2.5, .05, .225, vat=.005, lech=.1)
    for s in (1, -1):
        for z in (-.1, .8):
            k.hop(GO2, s * 1.1, .5, z, .08, .68, .08, vat=.006)
        k.hop(GO2, s * 1.1, .3, .35, .05, .07, .84, vat=.005).hop(GO2, 0, .78, .35 + s * .47, 2.2, .1, .04, vat=.005)
with k.chat("son"):
    k.hop("#c4bd9c", 0, .8835, .35, 2.0, .005, .86, vat=.001)
    with k.chi("gan"):  # bản đồ phố: ô nhà, đường, sông, nếp gấp
        for i in range(7):
            for j in range(3):
                if (i, j) not in ((2, 1), (5, 0)):
                    k.hop(("#a9a184", "#b5a98a", "#9aa588")[(i + j) % 3], -.84 + i * .28, .887, .08 + j * .27, .22, .002, .2, vat=.0004)
        k.ong("#6f94a0", [(-.98, .889, .55), (-.4, .889, .5), (0, .889, .24), (.5, .889, .22), (.98, .889, .06)], .03, 5, det=.1)
        k.ong(DO, [(-.7, .892, .6), (-.42, .892, .35), (.14, .892, .35), (.3, .892, .6), (.85, .892, .6)], .006, 4)
    for x, z, h, c in ((.3, .15, .2, "#a58a68"), (.55, .2, .3, "#9a9c98"), (.75, .1, .16, "#8d5a48"), (-.1, .68, .12, "#b09a62")):
        k.hop(c, x, .886 + h / 2, z, .14, h, .14, vat=.003).hop("#6b6256", x, .89 + h, z, .15, .01, .15, vat=.002)
        with k.chi("gan"):
            for j in range(int(h / .06)):
                k.hop("#3a3f42", x, .92 + j * .06, z + .07, .1, .025, .003, vat=.0005)
    for x, z, c in ((-.7, .6, DO), (.85, .6, "#35587d")):
        k.tru(DEN, x, .99, z, .004, .004, .21, 5).hop(c, x + .055, 1.06, z, .1, .06, .004, vat=.001)
    k.tien("#c9c4b6", [(.885, .035), (.96, .042), (.96, .036), (.9, .03)], 14, tam=(-1.05, .1), dau=False)  # ca trà
    k.tien("#4a2c1a", [(.945, .036), (.945, 0)], 12, tam=(-1.05, .1))
# Tủ đồ nghề nhiều ngăn, ti vi cũ trên thùng gỗ
with k.chat("kim-loai"):
    k.hop("#7a332a", -2.7, .8, -.95, 1.1, 1.16, .56, vat=.015)
    for i in range(5):
        k.hop("#863a30", -2.7, .34 + i * .22, -.665, 1.02, .2, .03, vat=.006).hop("#a7a9a8", -2.7, .39 + i * .22, -.64, .7, .018, .03, vat=.004)
    for s in (1, -1):
        for z in (-1.15, -.75):
            k.tru(DEN, -2.7 + s * .45, .19, z, .05, .05, .08, 8)
    k.hop("#5c3a24", -2.85, 1.44, -.95, .42, .12, .24, vat=.02).ong("#8b9091", [(-3.0, 1.5, -.95), (-3.0, 1.58, -.95), (-2.7, 1.58, -.95), (-2.7, 1.5, -.95)], .012, 6)
    k.ong("#9a9d9d", [(-2.45, 1.39, -.95), (-2.25, 1.39, -.75)], .014, 6)
with k.chat("go"):
    for y in (.27, .5, .73):
        k.hop(GO, 2.75, y, -.95, 1, .2, .6, vat=.008, lech=.08)
    for s in (1, -1):
        k.hop(GO2, 2.75 + s * .42, .5, -.64, .09, .72, .03, vat=.005)
    k.hop("#5c3f2a", 2.75, 1.17, -.98, .84, .62, .5, vat=.025)
    for i, (x, z) in enumerate(((-1.8, .9), (1.85, .8), (.2, 1.5))):  # thùng gỗ làm ghế
        with k.tai(x, .165, z, ry=x):
            for j in range(3):
                k.hop("#94714a", 0, .065 + j * .13, 0, .42, .12, .42, vat=.006, lech=.1)
            for a in (1, -1):
                for b in (1, -1):
                    k.hop(GO2, a * .19, .195, b * .215, .05, .39, .015, vat=.003)
with k.chat("son"):
    k.hop("#1b1c1e", 2.69, 1.2, -.725, .66, .5, .02, vat=.01).hop("#a59b84", 3.08, 1.2, -.725, .12, .5, .02, vat=.005)
    for y in (1.36, 1.25):
        with k.tai(3.08, y, -.715, rx=TAU / 4):
            k.tien("#2b2c2e", [(0, .032), (.025, .028), (.025, 0)], 12)
    for s in (1, -1):
        k.ong("#9a9d9d", [(2.75, 1.48, -1), (2.75 + s * .25, 1.92, -1.05)], .006, 5)
    # chao đèn sắt treo trần
    k.tien("#2f4a42", [(2.36, .3), (2.44, .24), (2.52, .1), (2.6, .05), (2.64, .02)], 20, dau=False, tam=(0, .3)).tien("#cfcab8", [(2.63, .02), (2.51, .09), (2.43, .23), (2.355, .292)], 20, dau=False, tam=(0, .3))
    k.tru(DEN, 0, 2.77, .3, .007, .007, .28, 5)
    k.ong(DEN, [(0, 2.88, .3), (1.5, 2.86, -.4), (3.3, 2.86, -1.2), (3.3, .3, -1.28)], .01, 5)
with k.o("den"):
    k.hop("#8fb4bd", 2.69, 1.2, -.714, .56, .4, .016, vat=.007)
    k.cau("#ffe0a0", 0, 2.42, .3, .05, .065, .05, 2)
    k.cau(DO, 3.3, 3.04, 1.3, .06, .08, .06, 2)
chu(k, "HÀNG DỄ VỠ", 0, 2.92, 1.442, .1, "#c9c4b2", rong=1.6, day=.004)
k.xong(ao=.8, dam=.75, tia=8)
xuat("phi-vu", cach=9)
