"""Đồ nghề mùa nước nổi: xuồng cứu hộ, bè cứu hộ, thùng mì, khúc gỗ trôi.

Chạy: python3 cuu_lut.py  rồi  python3 dong_goi.py
"""
from xe_co_khuon import *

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

k = Khoi("be-cuu-ho")  # bè nổi 11 x 9 m, mặt bè cao 0,55 m so với mặt nước
for x in (-4.4, -1.5, 1.5, 4.4):
    for z in (-3.4, 0, 3.4):
        k.tien("#2f6fae", [(-.45, .42), (-.4, .5), (.33, .5), (.38, .42)], 14, tam=(x, z))
hop_nhe(k, GO, 0, .46, 0, 11, .18, 9)
for i in range(11):
    k.hop("#8f5c30" if i % 2 else "#b98249", -5 + i, .56, 0, .92, .03, 8.8)
for x in (-5.4, 5.4):  # lan can, chừa phía trước và sau cho xuồng cập
    for z in (-4.2, -1.4, 1.4, 4.2):
        k.tru(GO2, x, 1, z, .06, .06, .9, 8)
    k.ong(CAM, [(x, 1.42, -4.2), (x, 1.42, 4.2)], .05, 8)
    for z in (-2.8, 2.8):
        k.vanh(CAM, x * 1.012, 1.02, z, .3, .09, ry=math.pi / 2, canh=16, ngang=7)
for x in (-3.1, 3.1):  # cột lều
    for z in (-2.3, 2.3):
        k.tru(TRANG, x, 1.8, z, .06, .06, 2.5, 8)
for s in (1, -1):  # mái lều hai mái, sọc cam trắng
    for i in range(6):
        x0 = -3.4 + i * 6.8 / 6
        k.them([(x0, 4.1, 0), (x0 + 6.8 / 6, 4.1, 0), (x0 + 6.8 / 6, 2.95, s * 2.8), (x0, 2.95, s * 2.8), (x0, 4.06, 0), (x0 + 6.8 / 6, 4.06, 0), (x0 + 6.8 / 6, 2.91, s * 2.8), (x0, 2.91, s * 2.8)],
               [[0, 1, 2, 3] if s < 0 else [3, 2, 1, 0], [7, 6, 5, 4] if s < 0 else [4, 5, 6, 7]], CAM if i % 2 == 0 else TRANG)
hop_nhe(k, "#c98f4e", -1.6, 1.0, -1.4, 2.4, .08, .9)  # bàn, thùng thuốc, nồi cháo
for x in (-2.6, -.6):
    k.hop(GO2, x, .78, -1.4, .08, .44, .7)
hop_nhe(k, TRANG, -2.2, 1.2, -1.4, .5, .34, .36)
k.hop("#2f9f5a", -2.2, 1.2, -1.21, .22, .07, .02).hop("#2f9f5a", -2.2, 1.2, -1.21, .07, .22, .02)
k.tien("#c9d2d8", [(1.04, .24), (1.4, .26), (1.42, .28), (1.38, .24), (1.36, 0)], 14, tam=(-1.1, -1.4))
for i, (x, z) in enumerate([(1.4, -1.6), (2.1, -1.7), (1.75, -1.1), (2.5, -1.15)]):  # thùng mì
    hop_nhe(k, "#c79a5e", x, .78 + (.42 if i == 2 else 0), z if i != 2 else -1.6, .6, .42, .44, ry=i * .2)
    k.hop(DO, x, .78 + (.42 if i == 2 else 0), (z if i != 2 else -1.6), .3, .435, .2)
for i in range(3):  # chiếu và chăn
    hop_nhe(k, ("#e88aa8", "#6fb8c9", "#ffd98a")[i], 1.9, .62 + i * .02, .9 + i * .8, 1.6, .06, .6, ry=.05 * i)
k.tru(TRANG, 4.6, 3, -3.6, .07, .07, 5, 10)  # cột cờ báo
k.them([(4.66, 5.4, -3.6), (6.4, 5.25, -3.4), (6.4, 4.45, -3.4), (4.66, 4.5, -3.6)], [[0, 1, 2, 3]], CAM)
k.them([(4.66, 5.4, -3.61), (6.4, 5.25, -3.41), (6.4, 4.45, -3.41), (4.66, 4.5, -3.61)], [[3, 2, 1, 0]], CAM)
with k.o("den"):
    for x in (-3.1, 3.1):
        k.cau("#ffe0a0", x, 3.0, 2.5, .14, .18, .14, 2)
    k.cau("#ffb52e", 4.6, 5.62, -3.6, .16, .16, .16, 2)
nhe_xong(k, ao=.8, dam=.7, tia=14, dat=False)

k = Khoi("thung-mi")  # thùng mì tiếp tế: bìa các tông, băng keo, nhãn in
with k.chat("dat-nung"):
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
