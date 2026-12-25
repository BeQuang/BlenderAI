"""Đồ nghề mùa nước nổi: xuồng cứu hộ, bè cứu hộ, thùng mì, khúc gỗ trôi.

Chạy: python3 cuu_lut.py  rồi  python3 dong_goi.py
"""
from xe_co_khuon import *
from con_vat import loang

don_canh()
mac_dinh(nau="go", be="vai", xam="kim-loai")
CAM, VANG, GO, GO2, TRANG, DO = "#f2701d", "#ffcf3f", "#a8713d", "#6f4526", "#f7f4ea", "#d9382e"

k = Khoi("xuong-cuu-ho")  # xuồng hơi có máy, mũi hướng +z, dài 5 m, mặt sàn cao 0,35 m
k.mau_san = {"mau": "#b8502a"}
for s in (1, -1):  # hai phao hông chụm ở mũi, đuôi phao côn
    with k.o("mau"), k.chat("son"):
        k.ong("#ffffff", [(s * .92, .38, -2.68), (s * .92, .38, -2.5), (s * .93, .38, -2.3), (s * .95, .38, -.6), (s * .92, .4, 1), (s * .8, .45, 1.6), (s * .6, .53, 2.08), (s * .3, .62, 2.42), (0, .66, 2.54)], [.1, .24, .3, .325, .325, .315, .3, .27, .255], 14)
    with k.chat("cao-su"):
        k.ong("#26282a", [(s * 1.245, .36, -2.2), (s * 1.27, .36, -.6), (s * 1.24, .38, 1), (s * 1.07, .43, 1.68), (s * .78, .52, 2.28)], .03, 6)  # gờ chống va
        for z in (-1.75, -.55, .65):  # đường dán khoang phao
            with k.tai(s * .945, .385, z, rx=math.pi / 2):
                k.tien("#8f8c84", [(-.03, .329), (.03, .329)], 18, dau=False)
        for z in (-2.1, -1.4, -.7, 0, .7, 1.35):
            k.hop("#26282a", s * (1.13 if z < 1 else 1.02), .62, z, .12, .02, .14, rz=-s * .75, vat=.006)
    with k.chat("vai"):  # dây bám võng qua các quai
        P = []
        for i, z in enumerate(np.linspace(-2.1, 1.35, 21)):
            P.append((s * (1.16 - .1 * max(0, z - .8)), .645 - .07 * abs(math.sin(i * math.pi / 4)), z))
        k.ong("#cfc9b4", P, .012, 6)
with k.chat("son"):
    vo(k, "#4a4f53", [(-2.3, .7, .05, .32), (0, .8, .0, .32), (1.4, .66, .05, .34), (2.2, .2, .3, .5)], 3, 14)
    k.hop("#5d6163", 0, .62, -2.36, 1.3, .62, .06, vat=.02)  # vách đuôi gắn máy
with k.chat("kim-loai"):
    k.hop("#8a8f90", 0, .345, -.3, 1.32, .03, 3.9, vat=.006)
    with k.chi("gan"):
        for i in range(18):
            k.hop("#777c7d", 0, .363, -2.1 + i * .21, 1.2, .008, .03, vat=.002)
for z in (-1.25, -.1, .95):  # băng ghế ván trên chân nhôm
    with k.chat("go-tron"):
        for q in (-1, 1):
            k.hop("#8a6442", 0, .63, z + q * .088, 1.34, .035, .165, vat=.006, lech=.06)
    with k.chat("kim-loai"):
        for x in (-.45, .45):
            k.hop("#8a8f90", x, .485, z, .04, .27, .26, vat=.006)
with k.chat("son"):  # máy đẩy: nắp, thân dưới, chân vịt
    vo(k, "#25282b", [(-2.86, .13, .74, 1.0), (-2.8, .18, .68, 1.08), (-2.55, .2, .66, 1.12), (-2.4, .17, .7, 1.05)], 3.5, 18)
    vo(k, "#c9c6ba", [(-2.84, .172, .86, .92), (-2.55, .204, .86, .92), (-2.42, .176, .86, .92)], 4, 14)
    k.hop("#33373a", 0, .3, -2.6, .1, .8, .2, vat=.03).hop("#33373a", 0, .06, -2.62, .24, .02, .34, vat=.006)
    k.hop("#33373a", 0, .68, -2.4, .3, .2, .14, vat=.02)
with k.chat("cao-su"):
    k.ong("#17181a", [(0, .86, -2.42), (.05, .92, -2.1), (.08, .95, -1.85)], [.03, .024, .028], 8)
with k.chat("thep"):
    k.tru("#8a8f90", 0, -.12, -2.62, .045, .03, .1, 8)
for zz in (0,):  # phao tròn cứu sinh
    with k.chat("son"), k.tai(0, .72, 1.75, rx=math.pi / 2 - .35):
        k.vanh("#c8552a", 0, 0, 0, .27, .07, canh=24, ngang=9)
        for a in range(4):
            with k.tai(ry=a * math.pi / 2 + .4):
                k.ong("#d9d5c8", [(-.05, 0, .266), (0, 0, .271), (.05, 0, .266)], .073, 10)
with k.chat("kim-loai"):
    k.tru("#8a8f90", -.6, .98, -2.2, .014, .016, 1.3, 7)
with k.o("den"), k.chat("kinh"):
    k.tien("#d9942e", [(1.62, .055), (1.7, .06), (1.75, .04), (1.77, .001)], 10, tam=(-.6, -2.2))
    k.cau("#e8e2cc", 0, .93, 2.44, .06, .05, .04, 2)
with k.chat("nhua"):
    k.hop("#25282b", 0, .915, 2.4, .16, .1, .06, vat=.015)
    k.hop("#a8382a", .4, .48, -1.85, .34, .26, .24, vat=.03).tru("#25282b", .32, .63, -1.85, .035, .04, .05, 8)  # bình xăng
hoan(k, dat=False)

k = Khoi("be-cuu-ho")  # bè nổi 11 x 9 m, mặt bè cao 0,55 m so với mặt nước: phuy sắt buộc dưới khung gỗ, lán bạt, đồ tiếp tế
rb = np.random.default_rng(6)
def tron_xoay(c, vong, n, x, z):
    """Tiện tròn ít mặt, không nắp: phuy nằm khuất dưới sàn, nút dây nhỏ."""
    V = [(x + math.sin(i * TAU / n) * r, y, z + math.cos(i * TAU / n) * r) for y, r in vong for i in range(n)]
    k.them(V, [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(len(vong) - 1) for i in range(n)], c)
with k.chat("kim-loai", co=1.1):  # phuy sắt cũ có hai gân
    for x in (-4.4, -1.5, 1.5, 4.4):
        for z in (-3.4, 0, 3.4):
            tron_xoay(("#3f5f7a", "#4a6a5c", "#7a4a36")[int(abs(x * 3 + z)) % 3], [(-.45, .02), (-.45, .47), (-.43, .485), (-.16, .48), (-.14, .5), (-.12, .48), (.36, .48)], 18, x, z)
with k.chat("go-tron", co=1.2):
    for z in (-4.3, -3.4, -1.7, 0, 1.7, 3.4, 4.3):  # đà ngang đỡ ván
        hop_nhe(k, "#66503a", 0, .43, z, 10.9, .16, .14, lech=.08)
    for x in (-5.44, 5.44):
        hop_nhe(k, "#66503a", x, .46, 0, .12, .18, 9)
with k.chat("go", co=1.3, huong="z"):  # ván sàn hở khe, hai đoạn nối so le
    for i in range(37):
        x, noi = -5.35 + i * .2972, (-1.7, 1.7, 0)[i % 3]
        for a, b in ((-4.5, noi - .008), (noi + .008, 4.5)):
            y, e = .5575 + rb.uniform(-.004, .004), rb.uniform(0, .02)
            V = [(x + u * w, y - h, (a + e if v < 0 else b - e) + v * (0 if h else -.004)) for h, w in ((.05, .139), (.004, .139), (0, .133)) for u, v in ((-1, 1), (1, 1), (1, -1), (-1, -1))]  # ván vát mép trên, bỏ mặt dưới
            k.them(V, [[4 * q + i_, 4 * q + (i_ + 1) % 4, 4 * q + 4 + (i_ + 1) % 4, 4 * q + 4 + i_] for q in (0, 1) for i_ in range(4)] + [[8, 9, 10, 11]], mau(("#8c7050", "#79603f", "#9a8264", "#857258")[rb.integers(4)]) * rb.uniform(.9, 1.1))
for x in (-5.4, 5.4):  # lan can cọc gỗ, dây chão võng; chừa trước sau cho xuồng cập
    Z = (-4.2, -2.1, 0, 2.1, 4.2)
    with k.chat("go-tron", co=.8):
        for z in Z:
            k.ong("#6f563c", [(x, .5, z), (x, 1.46, z)], [.062, .052], 8)
            k.hop("#6f563c", x * .985, .64, z, .09, .16, .2, vat=.01)
    with k.chat("vai", co=.3):
        for y in (.98, 1.36):
            for a, b in zip(Z, Z[1:]):
                k.ong("#b09a6c", [(x, y - .09 * (1 - (2 * t - 1) ** 2), a + (b - a) * t) for t in np.linspace(0, 1, 6)], .02, 4)
            with k.chi("gan"):
                for z in Z:
                    tron_xoay("#9c8558", [(y - .03, .06), (y - .02, .08), (y + .02, .08), (y + .03, .06)], 9, x, z)
    for z in (-3.15, 3.15):  # phao tròn treo dây
        with k.tai(x * 1.012, .98, z, rz=math.pi / 2), k.chat("son"):
            k.vanh("#b8542a", 0, 0, 0, .27, .075, canh=18, ngang=6)
            for a in range(4):
                with k.tai(ry=a * math.pi / 2 + .4):
                    k.ong("#d3cdbd", [(-.055, 0, .266), (0, 0, .271), (.055, 0, .266)], .079, 7)
with k.chat("go-tron", co=.9):  # khung lán: cột, xà, kèo
    for x in (-3.1, 0, 3.1):
        for z in (-2.3, 2.3):
            if x:
                k.ong("#7d6546", [(x, .55, z), (x, 3.1, z)], [.06, .05], 8)
                k.ong("#7d6546", [(x, 2.5, z), (x, 2.93, z * .72), (x, 3.35, z * .72)], .025, 6)
        k.ong("#7d6546", [(x, 2.92, -2.78), (x, 4.0, 0), (x, 2.92, 2.78)], .04, 7)
    k.ong("#7d6546", [(-3.4, 4.03, 0), (3.4, 4.03, 0)], .045, 7)
    for z in (-2.3, 2.3):
        k.ong("#7d6546", [(-3.4, 3.09, z), (3.4, 3.09, z)], .04, 7)
with k.chat("vai", co=1.4):  # mái bạt cam xen trắng đã bạc, võng giữa kèo, diềm rủ
    m, n = 24, 7
    for s in (1, -1):
        for d in (0, 1):
            V, C = [], []
            for j in range(n + 1):
                t = min(1, j / (n - 1))
                for i in range(m + 1):
                    x = -3.4 + 6.8 * i / m
                    vong_ = .10 * math.sin(math.pi * abs(x) / 3.1) ** 2 * math.sin(math.pi * t) * (abs(x) < 3.1)
                    V.append((x, 4.1 - 1.15 * t - vong_ - d * .012 - (.17 + .035 * math.sin(i * 1.9)) * (j == n), s * (2.8 * t + .02 * (j == n))))
                    C.append(1.0 if j < n else .82)
            V = np.array(V)
            C = np.array(C) * loang(V, 1.1, .12) * (.62 if d else 1)
            F = [[j * (m + 1) + i, j * (m + 1) + i + 1, (j + 1) * (m + 1) + i + 1, (j + 1) * (m + 1) + i] for j in range(n) for i in range(m)]
            for q, c in ((0, "#b5622f"), (1, "#cbc4b2")):
                k.them(V, [f[::(1 if (s < 0) != bool(d) else -1)] for f in F if (f[0] % (m + 1)) // 4 % 2 == q], mau(c) * C[:, None])
with k.chat("vai", co=.3), k.chi("gan"):  # dây néo mái
    for x in (-3.4, 3.4):
        for s in (1, -1):
            k.ong("#b09a6c", [(x, 2.95, s * 2.8), (x * 1.3, .58, s * 3.9)], .01, 4)
with k.chat("go", co=1, huong="x"):  # bàn cấp phát
    for i in range(4):
        k.hop("#94754f", -1.6, 1.02, -1.74 + i * .225, 2.4, .04, .215, vat=.005, lech=.08)
with k.chat("go-tron"):
    for x in (-2.65, -.55):
        for z in (-1.75, -1.05):
            k.hop("#75583b", x, .775, z, .07, .45, .07, vat=.006)
        k.hop("#75583b", x, .95, -1.4, .05, .09, .72, vat=.005)
with k.chat("son"):  # hộp thuốc, bình nước, loa
    k.hop("#d5d1c4", -2.2, 1.2, -1.4, .5, .32, .36, vat=.02).hop("#b9b5a8", -2.2, 1.29, -1.4, .505, .012, .365, vat=.002)
    k.hop("#2f7a4c", -2.2, 1.18, -1.217, .17, .055, .006, vat=.001).hop("#2f7a4c", -2.2, 1.18, -1.217, .055, .17, .006, vat=.001)
    k.ong("#4a4a46", [(-2.29, 1.36, -1.4), (-2.27, 1.41, -1.4), (-2.13, 1.41, -1.4), (-2.11, 1.36, -1.4)], .012, 6)
with k.chat("thep"):  # nồi cháo nhôm
    k.tien("#a5a8a6", [(1.04, .22), (1.05, .235), (1.36, .24), (1.37, .255), (1.385, .25), (1.4, .16), (1.42, .04), (1.45, .035), (1.455, .001)], 20, tam=(-1.1, -1.4))
with k.chat("nhua"):
    for i in range(3):
        x, z = -3.0 + i * .34, .9 + .1 * (i % 2)
        k.tien("#8fa9b0", [(.56, .12), (.58, .14), (.68, .135), (.72, .142), (.84, .135), (.88, .142), (.95, .12), (1.0, .045), (1.045, .001)], 12, tam=(x, z))
        k.tru("#2f5f8a", x, 1.055, z, .05, .05, .035, 12)
for i, (x, y, z, q) in enumerate([(1.4, 0, -1.6, .05), (2.03, 0, -1.68, -.06), (1.75, .425, -1.62, .1), (2.5, 0, -1.05, .3), (1.55, 0, -1.02, -.12)]):  # thùng mì, bìa các tông
    with k.tai(x, .56 + y, z, ry=q):
        with k.chat("dat-nung"):
            k.hop("#a08258", 0, .21, 0, .59, .415, .43, vat=.004, lech=.08)
        with k.chat("son"):
            for s in (-1, 1):
                k.hop("#9c3a2c", 0, .24, s * .2155, .42, .2, .002, vat=.0005).hop("#d5cbab", -.08, .24, s * .217, .17, .14, .002, vat=.0005)
            k.hop("#bba26e", 0, .418, 0, .592, .002, .06, vat=.0005)
with k.chat("vai", co=.6):  # chăn gấp chồng, chiếu cuộn
    for i, c in enumerate(("#8a5a62", "#5c7f88", "#b39a62", "#6d7a5a")):
        k.hop(c, 1.5 + .02 * (i % 2), .605 + i * .095, .9, .82, .09, .58, ry=.05 * (i % 3 - 1), vat=.035)
        k.hop(mau(c) * .7, 1.5 + .02 * (i % 2), .605 + i * .095, 1.185, .78, .012, .02, ry=.05 * (i % 3 - 1), vat=.004)
with k.chat("tranh", co=.6):
    for i, z in enumerate((1.7, 1.93, 2.13)):
        k.ong("#b09a62", [(1.05, .66 + .0 * i, z), (2.45, .66, z + .06)], .1, 12)
        for x in (1.35, 2.15):
            k.ong("#7a4038", [(x - .012, .66, z + .015 + .02 * (x > 2)), (x + .012, .66, z + .015 + .02 * (x > 2))], .105, 12)
    k.hop("#b09a62", -1.6, .562, 1.3, 1.9, .012, 1.5, vat=.003)
with k.chat("kim-loai"):  # cột cờ báo
    k.ong("#a9a79e", [(4.6, .5, -3.6), (4.6, 5.5, -3.6)], [.06, .04], 10)
    k.hop("#6d6d68", 4.6, .575, -3.6, .3, .03, .3, vat=.004)
with k.chat("vai", co=.8):
    T = np.linspace(0, 1, 10)
    V = np.array([(4.64 + 1.76 * t, 5.4 - .15 * t - v * (.9 - .1 * t), -3.6 + .2 * t + .13 * math.sin(t * 8 + v) * t) for t in T for v in (0, .5, 1)])
    C = np.array([mau("#b5562a") * (1 + .18 * math.cos(t * 8 + v)) for t in T for v in (0, .5, 1)])
    F = [[3 * i + j, 3 * i + 3 + j, 3 * i + 4 + j, 3 * i + 1 + j] for i in range(9) for j in (0, 1)]
    k.them(V, F, C).them(V - (0, 0, .004), [f[::-1] for f in F], C)
with k.chat("thep"):
    for x in (-3.1, 3.1):
        k.tien("#5a5a55", [(3.17, .05), (3.2, .11), (3.22, .1), (3.27, .03)], 12, tam=(x, 2.5)).ong("#5a5a55", [(x, 3.26, 2.5), (x, 3.38, 2.42)], .012, 5)
        k.tru("#5a5a55", x, 2.83, 2.5, .1, .1, .04, 12)
with k.o("den"), k.chat("kinh"):
    for x in (-3.1, 3.1):
        k.tien("#ffe0a0", [(2.85, .075), (2.9, .1), (3.02, .115), (3.12, .1), (3.18, .07)], 14, tam=(x, 2.5))
    k.tien("#ffb52e", [(5.5, .1), (5.6, .12), (5.72, .09), (5.78, .001)], 14, tam=(4.6, -3.6))
with k.chi("xa"), k.chat("go-tron"):  # bản xa: cột, tay vịn gộp thành thanh vuông
    for s in (1, -1):
        for x in (-3.1, 3.1):
            hop_nhe(k, "#7d6546", x, 1.85, s * 2.3, .11, 2.6, .11)
        for z in (-4.2, 0, 4.2):
            hop_nhe(k, "#6f563c", s * 5.4, 1.0, z, .12, .9, .12)
        hop_nhe(k, "#b09a6c", s * 5.4, 1.3, 0, .04, .04, 8.4)
    hop_nhe(k, "#94754f", -1.6, 1.0, -1.4, 2.4, .06, .9)
    hop_nhe(k, "#a08258", 1.95, .8, -1.4, 1.5, .5, .9)
    hop_nhe(k, "#a9a79e", 4.6, 3, -3.6, .1, 5, .1)
nhe_xong(k, ao=.8, dam=.7, tia=14, dat=False)

k = Khoi("thung-mi")  # thùng mì tiếp tế: bìa các tông, băng keo, nhãn in
with k.chat("vua-min", co=.35):  # bìa phẳng, chỉ gợn nhẹ
    k.hop("#a5855a", 0, .215, 0, .59, .42, .43, vat=.004)
    for s in (-1, 1):  # hai nắp trên, khe giữa
        k.hop("#ac8c60", 0, .4275, s * .1085, .594, .005, .213, vat=.0015)
with k.chat("son"):
    for s in (-1, 1):
        k.hop("#a8382c", 0, .24, s * .2162, .44, .22, .002, vat=.0005)
        k.hop("#d9cfae", -.1, .24, s * .2175, .17, .17, .002, vat=.0005)
        k.hop("#a8382c", s * .2962, .24, 0, .002, .2, .3, vat=.0005)
        with k.chi("gan"):
            k.hop("#c98a34", -.1, .225, s * .219, .11, .07, .002, vat=.0005)  # hình tô mì
            for i, w in enumerate((.16, .12, .14)):
                k.hop("#d9cfae", .1, .305 - i * .05, s * .2178, w, (.035, .02, .015)[i], .002, vat=.0003)
            for i in range(9):
                k.hop("#2b2622", .1 + i * .012, .075, s * .2162, .004 + .003 * (i % 3), .045, .002, vat=.0003)
with k.chat("nhua"):
    k.hop("#b59a68", 0, .431, 0, .6, .002, .06, vat=.0005)
    for s in (-1, 1):
        k.hop("#b59a68", s * .2965, .38, 0, .002, .1, .06, vat=.0005)
with k.chat("nhua"), k.chi("gan"):  # dây đai nhựa
    for x in (-.24, .24):
        k.hop("#c9c4a8", x, .4325, 0, .014, .003, .436, vat=.0005)
        for s in (-1, 1):
            k.hop("#c9c4a8", x, .215, s * .2172, .014, .43, .002, vat=.0005)
nhe_xong(k, ao=.4, dam=.5, dat=False)

k = Khoi("go-troi")  # khúc gỗ trôi, dài 3,4 m theo trục x: vỏ nứt, cành gãy, rong rêu bám
n, m = 26, 22
V, C = [], []
for i in range(m):
    t = i / (m - 1)
    x = -1.7 + 3.4 * t
    R0 = np.interp(t, [0, .06, .35, .7, 1], [.25, .27, .285, .265, .2])
    for j in range(n):
        a = j * TAU / n
        q = 1 + .06 * math.sin(a * 3 + x * 1.3) + .045 * math.sin(a * 7 + x * .9) + .03 * math.sin(a * 5 - x * 4) + rng_uv.uniform(-.025, .025)
        V.append((x + .05 * math.sin(a * 2) * (i in (0, m - 1)), .09 + .04 * math.sin(x * 1.4) + R0 * q * math.cos(a), .04 * math.sin(x * 1.9) + R0 * q * math.sin(a)))
        reu = max(0, math.cos(a)) * (.5 + .5 * math.sin(x * 3 + a * 2))
        C.append(tron(tron("#5d4634", "#8a7862", .5 + .5 * math.sin(a * 7 + x)), "#56663a", .55 * reu))
with k.chat("vo-cay"):
    k.them(V, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(m - 1) for j in range(n)], np.array(C))
    k.ong("#5d4634", [(.5, .2, 0), (.68, .5, .16), (.8, .74, .3), (.76, 1.0, .42)], [.1, .07, .05, .028], 9)
    k.ong("#5d4634", [(.78, .7, .28), (.95, .84, .34), (1.02, 1.02, .3)], [.035, .024, .01], 7)
    k.ong("#5d4634", [(-.8, .2, 0), (-.95, .4, -.18), (-1.12, .56, -.32)], [.09, .06, .04], 8)
with k.chat("go-tron"):  # mặt cưa hai đầu có vòng năm
    for s in (-1, 1):
        o = (0 if s < 0 else (m - 1) * n)
        P = np.array(V[o:o + n]); c = P.mean(0) + (s * .004, 0, 0)
        for i, (r0, r1) in enumerate(((1, .8), (.8, .55), (.55, .3), (.3, .001))):
            Q = np.concatenate([c + (P - c) * r0, c + (P - c) * r1])
            k.them(Q, [[j, (j + 1) % n, n + (j + 1) % n, n + j][::-s] for j in range(n)], ("#8a7050", "#a58a64", "#947852", "#a58a64")[i])
with k.chat("la-xanh"), k.chi("gan"):  # chồi lá còn sót
    for p, sl in (((.76, 1.0, .42), 12), ((1.02, 1.02, .3), 9), ((-1.12, .56, -.32), 9)):
        for i in range(sl):
            a, e = i * 2.4, .5 + .9 * (i / sl)
            k.la(mau("#567038") * rng_uv.uniform(.75, 1.15), p, (math.cos(a) * math.sin(e), math.cos(e), math.sin(a) * math.sin(e)), rng_uv.uniform(.14, .22), .07, "#8a9a58", .4, dot=3)
with k.chi("xa"), k.chat("son"):
    for x, y, z in ((.78, 1.08, .42), (-1.13, .62, -.33)):
        k.cau("#5f7840", x, y, z, .17, .11, .15, 1)
nhe_xong(k, ao=.5, dam=.6, dat=False)

xuat("cuu-lut", cach=12)
