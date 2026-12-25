"""Góc vui trong phố: bàn cờ tướng bằng đá, quán karaoke Sao Đêm, xe phở gánh.

Chạy: python3 pho_vui.py  (hoặc blender -b -P pho_vui.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from pho_that import *

don_canh()
mac_dinh(nau="go-tron", be="voi", trang="voi", xam="be-tong", tim="voi")
DA, DA2, GO, GO2, DO, TOI, TRANG, VANG, INOX, NGOI = "#b8b4aa", "#9c988e", "#b9834f", "#8a5a34", "#d9303a", "#2b2f3a", "#f6f0e2", "#ffcf3a", "#c5ccd2", "#c25a3a"

# ===== BÀN CỜ TƯỚNG BẰNG ĐÁ: cao 0,78 m, hai ghế đôn đối nhau theo trục z =====
k = Khoi("ban-co")
with k.chat("be-tong"):  # đá mài đúc khuôn
    k.tien("#b7b1a3", [(0, .4), (.03, .42), (.09, .42), (.12, .36), (.2, .25), (.36, .2), (.52, .22), (.6, .3), (.64, .44)], 12)
    k.tien("#c3bdae", [(.63, .7), (.65, .735), (.71, .745), (.725, .735), (.73, .7), (.73, 0)], 16)
    for s in (-1, 1):
        k.tien("#b7b1a3", [(0, .2), (.02, .22), (.05, .225), (.1, .235), (.22, .25), (.32, .235), (.36, .225), (.4, .225), (.425, .21), (.43, .16), (.43, 0)], 12, tam=(0, s * 1.02))
        k.tien("#8d8778", [(.085, .236), (.1, .242), (.115, .24)], 12, dau=False, tam=(0, s * 1.02)).tien("#8d8778", [(.335, .234), (.345, .238), (.355, .231)], 12, dau=False, tam=(0, s * 1.02))
with k.chat("go-tron"):
    k.hop("#b08b5a", 0, .765, 0, .8, .07, .88, vat=.008, chia=.2).hop("#c9a873", 0, .8015, 0, .74, .006, .82, vat=.002, chia=.2)
    M = "#3f2a1c"
    y = .806
    for i in range(9):
        for s in (-1, 1):
            if i in (0, 8):
                thanh(k, M, -.32 + i * .08, y, 0, .0035, .0015, .72) if s > 0 else None
            else:
                thanh(k, M, -.32 + i * .08, y, s * .2, .0035, .0015, .32)
    for i in range(10):
        thanh(k, M, 0, y, -.36 + i * .08, .64, .0015, .0035)
    for s in (-1, 1):
        for e in (-1, 1):
            thanh(k, M, 0, y, s * .28, .003, .0015, .226, ry=e * math.pi / 4)
    QUAN = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (8, 0), (1, 2), (7, 2), (0, 3), (2, 3), (4, 3), (6, 3), (8, 3)]
    for x, z in QUAN:
        for s, c in ((1, "#a52f2a"), (-1, "#23382f")):
            with k.tai(-.32 + x * .08 + rng.uniform(-.004, .004), y, s * (.36 - z * .08), ry=rng.uniform(-.5, .5)):
                k.tien("#dcc08c", [(0, .027), (.005, .0315), (.014, .0315), (.018, .028), (.018, 0)], 7)
                with k.chi("gan"):  # vòng và nét chữ khắc sơn
                    a = np.linspace(0, TAU, 12, endpoint=False)
                    k.them(np.concatenate([np.c_[np.cos(a) * r, np.full(12, .0186), np.sin(a) * r] for r in (.0245, .022)]), [[i, i + 12, (i + 1) % 12 + 12, (i + 1) % 12][::-1] for i in range(12)], c)
                    for px, pz, w, h in ((0, -.009, .022, .003), (0, .001, .026, .003), (0, 0, .003, .03), (-.007, .009, .003, .012), (.007, .009, .003, .012))[: 3 + x % 3]:
                        k.them([(px - w / 2, .0187, pz + h / 2), (px + w / 2, .0187, pz + h / 2), (px + w / 2, .0187, pz - h / 2), (px - w / 2, .0187, pz - h / 2)], [[0, 1, 2, 3]], c)
with k.chat("men"):  # ấm chén trà
    k.tien("#d8d6cb", [(.73, .024), (.735, .026), (.76, .036), (.785, .039), (.785, .035), (.772, .032)], 8, dau=False, tam=(.52, .16))
    k.tru("#7a4a20", .52, .774, .16, .033, .033, .003, 10)
    k.tien("#6b3a28", [(.73, .045), (.74, .065), (.78, .082), (.82, .072), (.84, .045), (.845, .04), (.855, .03), (.862, .008), (.875, .012), (.885, 0)], 9, tam=(.54, -.16))
    k.ong("#6b3a28", [(.6, .775, -.16), (.65, .8, -.14), (.665, .84, -.13)], [.018, .013, .009], 5)
    k.ong("#6b3a28", [(.48, .82, -.18), (.435, .82, -.19), (.44, .765, -.185), (.475, .76, -.175)], .008, 4)
nhe_xong(k, dam=.8, tia=20)

# ===== KARAOKE SAO ĐÊM: rộng 9, sâu 6, mặt tiền +z =====
k = Nha("karaoke")
k.doi = Nha.doi | {"voi": "vua-min", "vua-min": "vua-min", "go-tron": "son"}
z = 3.0
for a, b, L in (((4.5, 3), (4.5, -3), 6), ((4.5, -3), (-4.5, -3), 9), ((-4.5, -3), (-4.5, 3), 6)):
    lo = [(u, u + 1.1, 3.5, 4.4) for u in np.arange(1.2, L - 1.2, 2.5)]
    dat, ry = vach(k, a, b, 5.35, lo=lo, c="#7d7a86", o="goc", ban=.6)
    for u0, u1, v0, v1 in lo:
        o_cua(k, *dat((u0 + u1) / 2, (v0 + v1) / 2), 1.1, .9, ry, 2, song=L == 6)
    if L == 9:
        cuc_nong(k, *dat(4.9, 2.4), ry), cuc_nong(k, *dat(1.6, 2.4), ry)
noc_nha(k, 9, 6, 5.0, .4, "#8a8791")
with k.chat("son"):
    # mặt tiền ốp nhôm tấm, khe ron
    k.hop("#17161c", 0, 2.7, z + .04, 9, 5.4, .06, vat=.005, chia=2)
    for i in range(6):
        for j in range(2):
            x = -3.75 + i * 1.5
            if abs(x) > 1.0 or j:
                k.hop(("#2b2836", "#322e3f", "#282632")[(i + j * 2) % 3], x, (3.86, 5.06)[j] if j else .3, z + .09, 1.485, (.4, .66)[j], .05, vat=.006)
    for s in (-1, 1):
        k.hop("#35313f", s * 4.3, 1.75, z + .1, .4, 2.5, .08, vat=.008).hop("#35313f", s * 1.42, 1.45, z + .1, .5, 2.9, .08, vat=.008)
        k.hop("#35313f", s * 2.9, 2.75, z + .1, 2.5, .3, .08, vat=.008)
        # tủ kính dán poster
        for e in (-1, 1):
            thanh(k, "#a9864a", s * 2.9 + e * 1.2, 1.55, z + .12, .06, 2.16, .1)
            thanh(k, "#a9864a", s * 2.9, 1.55 + e * 1.05, z + .12, 2.4, .06, .1)
    for s in (-1, 1):  # cửa kính hai cánh khung đồng, tay nắm dài
        for e in (.05, 1.1):
            thanh(k, "#a9864a", s * e, 1.3, z + .13, .07, 2.5, .06)
        for y in (.12, 2.5):
            thanh(k, "#a9864a", s * .575, y, z + .13, 1.05, .1, .06)
        k.ong("#cdb070", [(s * .17, .85, z + .17), (s * .17, .9, z + .23), (s * .17, 1.7, z + .23), (s * .17, 1.75, z + .17)], .02, 5)
    k.hop("#7a2429", 0, .035, 4.3, 2.0, .03, 2.6, vat=.01)
    k.hop("#211f29", 0, 2.99, 3.62, 9.2, .2, 1.36, vat=.02).hop("#8d7544", 0, 3.02, 4.31, 9.22, .06, .03, vat=.008)
    for x in (-3.4, -1.7, 0, 1.7, 3.4):
        with k.o("sang"):
            k.tru("#ffe6bf", x, 2.885, 3.75, .1, .1, .02, 10)
    # hộp biển và bóng đèn chạy viền
    k.hop("#1c1a24", 0, 4.25, 3.28, 7.2, 1.72, .26, vat=.02)
    for y in (3.4, 5.1):
        k.hop("#8d7544", 0, y, 3.32, 7.3, .06, .34, vat=.01)
    for s in (-1, 1):
        k.hop("#8d7544", s * 3.62, 4.25, 3.32, .06, 1.76, .34, vat=.01)
    with k.o("sang"):
        for i in range(46):
            t = i / 46 * 16.6
            x, y = (-3.45 + t, 4.98) if t < 6.9 else (3.45, 4.98 - t + 6.9) if t < 8.3 else (3.45 - t + 8.3, 3.53) if t < 15.2 else (-3.45, 3.53 + t - 15.2)
            k.cau(("#ffd98a", "#f0a9c4")[i % 2], x, y, 3.42, .035, .035, .03, 1)
        for s in (-1, 1):  # đèn ống chạy dọc hông và viền cửa
            for y, c in ((2.75, "#e0669c"), (3.2, "#55b9c9")):
                k.ong(c, [(s * 4.54, y, -2.9), (s * 4.54, y, 3.0)], .025, 5)
            k.ong("#e0669c", [(s * 1.72, .2, z + .16), (s * 1.72, 2.8, z + .16)], .025, 5)
        # ngôi sao và trăng khuyết
        for r, c, zz in ((.44, "#ffcf6a", 3.425), (.27, "#fff0c4", 3.435)):
            P = [(-2.75 + math.sin(i * TAU / 10) * r * (1 if i % 2 == 0 else .42), 4.27 + math.cos(i * TAU / 10) * r * (1 if i % 2 == 0 else .42), zz) for i in range(10)]
            k.them(P + [(-2.75, 4.27, zz + .05)], [[10, (i + 1) % 10, i] for i in range(10)], c)
chu(k, "KARAOKE", .55, 4.52, 3.42, .62, "#f27fb0", 5.0, o="sang", chat="son", day=.06)
chu(k, "SAO ĐÊM", .55, 3.8, 3.42, .32, "#7fd3de", 3.4, o="sang", chat="son", day=.05)
with k.chat("kinh"):
    with k.o("den"):
        for s in (-1, 1):
            c0, c1 = (mau("#5b2a4a"), mau("#c9749b")) if s < 0 else (mau("#1f3f55"), mau("#5fa3b5"))
            tam(k, np.array([c0, c0, c1, c1]), s * 2.9, 1.55, z + .1, 2.34, 2.04)
        tam(k, np.array([mau("#4d2f2a"), mau("#4d2f2a"), mau("#a9764a"), mau("#a9764a")]), 0, 1.3, z + .12, 2.2, 2.5)
for s, a, b in ((-1, "PHÒNG LẠNH", "ÂM THANH HAY"), (1, "HÁT CÙNG", "BẠN BÈ")):
    chu(k, a, s * 2.9, 1.95, z + .115, .24, "#f6ead0", 1.9, o="sang", chat="son"), chu(k, b, s * 2.9, 1.5, z + .115, .17, "#f6ead0", 1.9, o="sang", chat="son")
with k.chat("son"):
    for s in (-1, 1):  # dây chắn lối vào
        for zz in (3.5, 5.2):
            k.tien("#a9864a", [(0, .14), (.03, .13), (.05, .03), (.9, .025), (.93, .045), (.97, .03), (.98, 0)], 8, tam=(s * 1.15, zz))
        k.ong("#7a2429", [(s * 1.15, .86 - .8 * t * (1 - t), 3.5 + 1.7 * t) for t in np.linspace(0, 1, 7)], .025, 5)
with k.tai(-2.4, 5.05, -1.0, s=.52):
    may_mai(k, 0, 0, 0)
nhe_xong(k, dam=.85, tia=18)

k = Khoi("xe-pho")  # xe phở: tủ kính, nồi nước lèo, mái bạt; người bán đứng ở -z, khách ngồi ở +z
hop_nhe(k, GO, 0, .56, 0, 3.4, .8, .9)
hop_nhe(k, INOX, 0, 1, 0, 3.6, .08, 1.1)
for x in (-1.3, 1.3):
    for s in (-1, 1):
        k.vanh(TOI, x, .26, s * .5, .24, .05, canh=14, ngang=5)
k.tien(INOX, [(1.04, .4), (1.62, .42), (1.64, .46), (1.68, .46), (1.68, .38), (1.6, .37)], 18, tam=(1.05, 0))
k.tru("#c98a3a", 1.05, 1.58, 0, .37, .37, .02, 18)
for a in range(5):  # hành nổi trên nồi nước lèo
    k.cau("#5fae4a", 1.05 + math.cos(a * 1.3) * .2, 1.61, math.sin(a * 1.3) * .2, .05, .015, .03, 1)
for x in (-1.6, .3):  # khung tủ kính
    for z in (-.36, .36):
        k.hop(DO, x, 1.42, z, .06, .8, .06)
k.hop(DO, -.65, 1.83, 0, 2, .06, .84)
k.hop("#e9f6fa", -.65, 1.28, 0, 1.8, .03, .7)
for i in range(4):  # thịt treo, bánh phở
    k.hop("#a8483a", -1.35 + i * .28, 1.62, .05, .18, .3, .06)
for i in range(3):
    k.tien(TRANG, [(1.3, .1), (1.38, .2), (1.4, .2), (1.36, .1)], 12, tam=(-.25 - i * .45, .12))
for x in (-1.7, 1.7):  # cọc mái
    k.tru(GO2, x, 1, -.45, .035, .035, 1.7, 6).tru(GO2, x, 1, .45, .035, .035, 1.5, 6)
n = 9
for i in range(n):  # mái bạt sọc
    x0 = -2 + 4 * i / n
    c = DO if i % 2 == 0 else TRANG
    k.them([(x0, 2.75, -.9), (x0 + 4 / n, 2.75, -.9), (x0 + 4 / n, 2.45, 1.5), (x0, 2.45, 1.5), (x0, 2.25, 1.52), (x0 + 4 / n, 2.25, 1.52), (x0, 2.71, -.9), (x0 + 4 / n, 2.71, -.9), (x0 + 4 / n, 2.41, 1.48), (x0, 2.41, 1.48)], [[0, 3, 2, 1], [3, 4, 5, 2], [6, 7, 8, 9]], c)
with k.o("den"):
    k.cau("#ffe0a0", 0, 2.3, .3, .1, .12, .1, 2)
    k.hop("#fff0c0", 0, 2.62, 1.56, 1.5, .4, .05)
k.hop(DO, 0, 2.62, 1.53, 1.7, .5, .04)
for x in (-1.2, 0, 1.2):  # ghế nhựa
    k.tien("#2f7fd6", [(0, .2), (.4, .16), (.43, .17), (.44, 0)], 10, tam=(x, 1.25))
nhe_xong(k, dam=.8, tia=18)

xuat("pho-vui", cach=8)
