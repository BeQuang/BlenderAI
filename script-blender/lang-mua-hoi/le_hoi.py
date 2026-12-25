"""Lễ hội: con lân hai người múa, cá chép và rồng chở ông Táo. Mỗi khúc là một mô hình riêng để game tự cử động."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from thu_vien import *

DO, VANG, TRANG, DEN, LUC, LAM, HONG = "#e0262c", "#ffc332", "#fff6e2", "#17131a", "#23a05a", "#35b3dc", "#ff9db0"


def long_tua(k, c, goc, huong, dai, day=.045, cong=.25):
    """Một lọn lông: gốc mập, ngọn nhọn, hơi cong xuống."""
    g, h = np.array(goc, float), np.array(huong, float)
    h /= np.linalg.norm(h)
    k.ong(c, [g, g + h * dai * .5 + (0, -dai * cong * .3, 0), g + h * dai + (0, -dai * cong, 0)], [day, day * .8, .004], 5, det=.6)


don_canh()
mac_dinh(nau="go-tron", trang="long", do="vai", vang="vai", xanh="vai", xanh_la="vai")

# ===== CON LÂN: gốc của đầu ở cổ, mặt nhìn về +z =====
k = Khoi("lan-dau")
k.nan([
    ((0, .16, -.02), (.55, .48, .5), 0, DO), ((0, .46, .2), (.4, .24, .32), 0, VANG),
    ((.27, .2, .36), (.24, .24, .2), 0, DO), ((-.27, .2, .36), (.24, .24, .2), 0, DO),
    ((0, -.02, .56), (.42, .13, .24), 0, DO), ((.26, -.03, .62), (.17, .1, .15), 0, DO), ((-.26, -.03, .62), (.17, .1, .15), 0, DO),
], .03, 5, .35)
k.cau(LUC, 0, .1, .76, .13, .1, .1).cau(LUC, .12, .06, .75, .07, .06, .06).cau(LUC, -.12, .06, .75, .07, .06, .06)
k.ong(VANG, [(-.42, -.08, .6), (-.24, -.12, .76), (0, -.1, .82), (.24, -.12, .76), (.42, -.08, .6)], .035, 6)
for i in range(9):  # răng trên
    a = (i - 4) / 4
    k.cau(TRANG, a * .36, -.15, .78 - a * a * .16, .036, .05, .03, 1)
with k.tai(0, .5, .5, rx=1.05):  # gương trừ tà
    k.tru(VANG, 0, 0, 0, .135, .135, .05, 18).tru("#e4eef5", 0, .025, 0, .1, .1, .03, 18)
k.ong(LUC, [(0, .62, .14), (0, .84, .1), (0, 1.02, -.02), (0, 1.08, -.16)], [.12, .09, .055, .012], 9)  # sừng
for i in range(3):
    k.vanh(VANG, 0, .7 + i * .11, .12 - i * .03, .112 - i * .024, .018, rx=-.2, canh=12, ngang=5)
for s in (1, -1):
    # Mắt lồi có viền vàng, tròng đen, chấm sáng, mí đỏ.
    k.vanh(VANG, .28 * s, .21, .5, .19, .035, rx=1.45, ry=.18 * s, canh=20)
    k.cau(TRANG, .28 * s, .21, .5, .18).cau(DEN, .3 * s, .2, .635, .092, .1, .085, 3).cau(TRANG, .34 * s, .245, .7, .032)
    # Lông mày và lông viền trắng.
    for i in range(7):
        t = i / 6
        long_tua(k, TRANG if i % 2 else VANG, ((.1 + t * .36) * s, .4 + .05 * math.sin(t * 3), .56 - t * .1), (.45 * s, .75, .35), .2, .045, .1)
    # Tai lắc.
    k.ong(DO, [(.48 * s, .4, -.02), (.66 * s, .46, 0), (.8 * s, .36, .04)], [.07, .13, .02], 8, det=.45)
    k.ong(HONG, [(.52 * s, .4, .03), (.66 * s, .45, .06), (.76 * s, .37, .07)], [.03, .07, .01], 6, det=.4)
    for i in range(4):
        long_tua(k, TRANG, ((.54 + i * .07) * s, .5 - i * .015, 0), (.4 * s, 1, 0), .13, .03)
    # Râu hai bên và quả bông trên cần lò xo.
    k.ong("#ffb02e", [(.2 * s, .7, .05), (.26 * s, .88, .1), (.36 * s, 1.0, .1)], .014, 5).cau(LAM, .39 * s, 1.05, .1, .085).cau(TRANG, .39 * s, 1.09, .15, .03, muc=1)
    k.cau(VANG, .47 * s, .06, .38, .08).cau(LUC, .47 * s, .06, .44, .045)
    k.ong(VANG, [(.33 * s, .02, .7), (.5 * s, .08, .72), (.6 * s, .2, .66)], [.03, .03, .006], 5)
    # Hoa văn ngọn lửa trên má.
    k.ong(VANG, [(.52 * s, .3, .16), (.57 * s, .16, .1), (.55 * s, 0, .12), (.5 * s, -.06, .2)], [.008, .03, .03, .008], 5, det=.5)
for vong, (c, n, z, R, dai) in enumerate(((TRANG, 26, -.2, .5, .26), (VANG, 24, -.3, .5, .3), (TRANG, 22, -.38, .46, .34))):  # bờm quanh cổ
    for i in range(n):
        a = -2.5 + 5 * i / (n - 1) + (vong % 2) * .1
        d = (math.sin(a), math.cos(a) * .92, -.55 - vong * .15)
        long_tua(k, c, (math.sin(a) * R, .14 + math.cos(a) * R * .86, z), d, dai * (1 + .15 * math.sin(i * 2.7)), .05, .25)
k.xong(ao=.5, dam=.55, dat=False)

k = Khoi("lan-ham")  # hàm dưới, bản lề ở phía sau
k.nan([((0, 0, .2), (.36, .075, .28), 0, DO), ((0, 0, .36), (.3, .085, .15), 0, DO)], .025, 4, .5)
k.cau(HONG, 0, .07, .27, .2, .035, .25).ong(VANG, [(-.35, .06, .2), (-.24, .06, .42), (0, .06, .51), (.24, .06, .42), (.35, .06, .2)], .03, 6)
for i in range(8):
    a = (i - 3.5) / 3.5
    k.cau(TRANG, a * .28, .1, .46 - a * a * .14, .03, .045, .026, 1)
for r in range(2):
    for i in range(13):
        a = (i - 6) / 6
        long_tua(k, TRANG if (i + r) % 2 else "#ffe2a0", (a * .33, -.04, .46 - a * a * .2 - r * .08), (a * .25, -1, .12 - r * .2), .3 - abs(a) * .1 - r * .02, .042, 0)
k.xong(ao=.3, dam=.5, dat=False)

for so, (nen, van) in enumerate(((DO, VANG), (VANG, DO))):  # một khúc vải thân
    k = Khoi(f"lan-than-{so + 1}")
    r = .47
    with k.tai(rx=math.pi / 2):
        k.tien(nen, [(-.18, r + .015), (-.06, r + .035), (.08, r + .02), (.18, r), (.18, r - .03), (-.18, r - .02)], 26, dau=False, cung=(math.pi - 2.0, math.pi + 2.0))
    for i in range(9):  # vảy
        a = (i - 4) * .36
        for z, lech in ((.07, 0), (-.08, .18)):
            b = a + lech
            if abs(b) < 1.6:
                with k.tai(math.sin(b) * (r + .03), math.cos(b) * (r + .03), z, rz=-b):
                    k.cau(van, 0, 0, 0, .062, .018, .075, 1)
    k.cau(LUC, 0, r + .06, 0, .06, .07, .1)  # sống lưng
    for s in (1, -1):  # viền kim tuyến và lông tua
        goc = np.array((math.sin(2.0) * r * s, math.cos(2.0) * r, 0))
        k.ong(LUC, [goc + (0.01 * s, .03, -.17), goc + (0.01 * s, .03, .17)], .025, 5)
        for i in range(7):
            long_tua(k, TRANG if i % 2 else "#ffe2a0", goc + (0, 0, -.165 + i * .055), (.1 * s, -1, 0), .24, .04, 0)
    k.xong(ao=.35, dam=.4, dat=False)

k = Khoi("lan-duoi")
k.ong(DO, [(0, 0, 0), (0, .16, -.08), (0, .32, -.1)], [.09, .07, .05], 7)
for i in range(22):
    a = i * 2.39996
    t = i / 21
    long_tua(k, (TRANG, VANG, LUC, DO)[i % 4], (math.cos(a) * .05, .2 + t * .14, -.1 + math.sin(a) * .05), (math.cos(a) * (.9 - t * .5), .7 + t * .6, math.sin(a) * .7 - .3), .38, .045, .15)
k.xong(ao=.3, dam=.4, dat=False)

for so, (c, v) in enumerate(((VANG, DO), (DO, VANG))):  # chân người múa: quần tua, giày; gốc ở hông
    k = Khoi(f"lan-chan-{so + 1}")
    k.tien(c, [(-.72, .1), (-.62, .15), (-.4, .165), (-.15, .15), (.02, .13)], 14, nep=.012, so_nep=7)
    for y in (-.62, -.4, -.2):
        for i in range(12):
            a = i / 12 * TAU + y * 9
            long_tua(k, TRANG if i % 2 else v, (math.sin(a) * .15, y, math.cos(a) * .15), (math.sin(a) * .7, -1, math.cos(a) * .7), .13, .034, 0)
    k.cau(DEN, 0, -.79, .06, .1, .075, .18).cau(TRANG, 0, -.845, .06, .108, .025, .19).cau(DO, 0, -.72, .17, .04)
    k.xong(ao=.3, dam=.45, dat=False)

# ===== CÁ CHÉP ĐỎ: màu thân tô trong game (ô mau) =====
k = Khoi("ca-chep")
with k.o("mau"):
    k.nan([((0, 0, .1), (.15, .17, .26), 0, "#ffffff"), ((0, 0, -.12), (.1, .12, .26), 0, "#ffffff"), ((0, -.01, .32), (.1, .095, .1), 0, "#ffffff")], .018, 4, .45)
    for j in range(5):  # vảy
        for s in (1, -1):
            for i in range(4):
                z, b = .16 - j * .095, .35 + i * .42 + (j % 2) * .2
                w = .15 - max(0, .1 - z) * .16
                with k.tai(math.sin(b) * w * s, math.cos(b) * w * 1.13, z, rz=-b * s, rx=.18):
                    k.cau("#ffe0c8", 0, 0, 0, .045, .008, .05, 1)
VAY = "#ffa03c"
for i in range(7):
    t = i / 6
    k.la(VAY, (0, .15 - t * .03, .14 - t * .3), (0, .8, -.7), .2 - t * .08, .07, "#ffd9a0", .1, len_=(1, 0, 0), dot=2)
k.cau("#fff1dc", 0, -.075, .1, .11, .1, .25)
for s in (1, -1):
    k.cau(TRANG, .085 * s, .045, .33, .034).cau(DEN, .1 * s, .047, .345, .024).cau(TRANG, .114 * s, .058, .358, .008, muc=1)
    for i in range(4):
        k.la(VAY, (.12 * s, -.07, .16 - i * .02), (s, -.25, -.3 - i * .35), .24 - i * .02, .08, "#ffd9a0", .2, dot=3)
        k.la(VAY, (.06 * s, -.12, -.1 - i * .015), (.7 * s, -.4, -.5 - i * .3), .13, .06, "#ffd9a0", .1, dot=2)
    k.ong(VAY, [(.045 * s, -.04, .4), (.09 * s, -.08, .45), (.1 * s, -.12, .43)], [.01, .008, .003], 4)
k.vanh("#ffb09a", 0, -.02, .415, .03, .014, rx=1.5, canh=10, ngang=5)
k.xong(ao=.2, dam=.35, dat=False)
k = Khoi("ca-duoi")  # gốc ở cuống đuôi
for s in (1, -1):
    for i in range(6):
        t = i / 5
        k.la(VAY, (0, 0, .02), (.05 * math.sin(i * 2), s * (.15 + t * .85), -1 + t * .25), .3 + t * .12, .1, "#ffe0b0", .08, len_=(1, 0, 0), dot=3)
k.xong(ao=.2, dam=.1, dat=False)

# ===== RỒNG THỜI LÝ-NGUYỄN: đầu và ba kiểu khúc thân, nhìn về +z =====
RV, RC, KEM = "#ffc62e", "#ef9d18", "#fff0c2"
k = Khoi("rong-dau")
k.nan([
    ((0, .05, -.1), (.52, .46, .6), 0, RV), ((0, .02, .55), (.32, .2, .55), 0, RV), ((0, .1, 1.02), (.27, .17, .2), 0, RC),
    ((.26, .3, .28), (.18, .17, .22), 0, RC), ((-.26, .3, .28), (.18, .17, .22), 0, RC), ((.34, -.02, .1), (.2, .24, .3), 0, RV), ((-.34, -.02, .1), (.2, .24, .3), 0, RV),
], .045, 5, .35)
with k.tai(0, -.24, .1, rx=.32):
    k.nan([((0, 0, .4), (.25, .08, .48), 0, RC), ((0, 0, .8), (.2, .085, .16), 0, RC)], .04, 4, .5)
    k.cau(DO, 0, .08, .45, .14, .04, .5)
    for i in range(12):
        s, z = (1, -1)[i % 2], .2 + (i // 2) * .13
        k.ong(TRANG, [(.17 * s, .05, z), (.17 * s, .16, z)], [.03, .004], 5)
    for i in range(9):
        a = (i - 4) / 4
        long_tua(k, DO if i % 2 else "#ff7a2e", (a * .17, -.05, .82 - abs(a) * .2), (a * .4, -1, -.1), .42, .05, 0)
for i in range(12):
    s, z = (1, -1)[i % 2], .35 + (i // 2) * .13
    k.ong(TRANG, [(.22 * s, -.1, z), (.21 * s, -.22, z)], [.034, .004], 5)
for s in (1, -1):
    k.cau(TRANG, .3 * s, .33, .43, .15).cau("#ff8a1f", .325 * s, .335, .51, .105, muc=3).cau(DEN, .34 * s, .335, .575, .06, muc=3).cau(TRANG, .37 * s, .375, .615, .024)
    k.cau(RC, .15 * s, .22, 1.12, .1, .085, .1).cau(DEN, .16 * s, .22, 1.2, .04)
    for i in range(5):
        long_tua(k, DO if i % 2 else "#ff7a2e", ((.16 + i * .075) * s, .48 - i * .02, .4 - i * .05), (.35 * s, .8, -.5), .32, .055, .05)
    # Sừng nai.
    k.ong(KEM, [(.2 * s, .42, -.15), (.3 * s, .75, -.45), (.38 * s, 1.02, -.85), (.36 * s, 1.2, -1.2)], [.08, .065, .05, .012], 7)
    k.ong(KEM, [(.31 * s, .8, -.5), (.44 * s, 1.0, -.45), (.48 * s, 1.18, -.4)], [.05, .035, .008], 6)
    k.ong(KEM, [(.37 * s, 1.0, -.82), (.52 * s, 1.14, -.86), (.6 * s, 1.32, -.84)], [.045, .03, .008], 6)
    # Tai, râu dài uốn lượn.
    k.ong(RC, [(.46 * s, .25, -.25), (.7 * s, .38, -.4), (.86 * s, .36, -.6)], [.06, .11, .01], 7, det=.4)
    P = [((.24 + .75 * t) * s, .08 + .28 * math.sin(t * 5.5), 1.1 - 1.0 * t * t) for t in np.linspace(0, 1, 11)]
    k.ong(DO, P, np.linspace(.045, .006, 11), 6)
    for vong in range(3):  # bờm
        for i in range(8):
            a = .15 + i * .33
            long_tua(k, (DO, "#ff7a2e", "#e8451f")[(i + vong) % 3], (math.sin(a) * .44 * s, .05 + math.cos(a) * .4, -.3 - vong * .13), (math.sin(a) * .8 * s, math.cos(a) * .8, -.8), .62 + vong * .1, .085, .1)
k.cau(DO, 0, .5, .32, .09).cau(TRANG, .03, .54, .38, .025, muc=1)
k.xong(ao=.5, dam=.45, dat=False)

for so in range(2):  # khúc thân bán kính 1, dài 1, game thu nhỏ dần về đuôi; khúc 2 có chân
    k = Khoi(f"rong-than-{so + 1}")
    with k.tai(rx=math.pi / 2):
        k.tien(RV, [(-.62, .7), (-.35, .93), (0, 1), (.35, .97), (.62, .78)], 18, dau=False)
    for hang, z in enumerate((.32, 0, -.32)):
        for i in range(9):
            a = (i - 4) * .43 + (hang % 2) * .21
            with k.tai(math.sin(a) * .97, math.cos(a) * .97, z, rz=-a, rx=.12):
                k.cau(RC if (i + hang) % 2 else "#ffdc6a", 0, 0, 0, .22, .06, .25, 1)
    for z in (-.33, 0, .33):  # vảy bụng
        k.cau(KEM, 0, -.62, z, .66, .44, .2)
    for z, h in ((.2, .5), (-.25, .62)):
        k.ong(DO, [(0, .92, z), (0, 1.2, z - .1), (0, 1 + h, z - .35)], [.2, .14, .015], 6, det=.45)
    if so:
        for s in (1, -1):
            k.ong(RC, [(.75 * s, -.3, 0), (1.25 * s, -.75, .25), (1.2 * s, -1.35, -.05), (1.35 * s, -1.65, .35)], [.32, .26, .17, .13], 9)
            for i in range(4):
                a = (i - 1.5) * .5
                k.ong(KEM, [(1.35 * s, -1.65, .35), (1.35 * s + math.sin(a) * .3, -1.62, .68), (1.35 * s + math.sin(a) * .42, -1.9, .85)], [.1, .08, .01], 6)
            for i in range(4):
                long_tua(k, DO, (1.28 * s, -.7 - i * .12, .15 - i * .05), (.3 * s, .1, -1), .7, .11, 0)
    k.xong(ao=.8, dam=.35, dat=False)
k = Khoi("rong-duoi")
for i in range(9):
    a = (i - 4) / 4
    long_tua(k, (DO, "#ff7a2e")[i % 2], (0, 0, .1), (.12 * math.sin(i * 2.2), a * .8, -1), 1.1 - abs(a) * .3, .1, -.05)
k.xong(ao=.4, dam=.2, dat=False)

xuat("le-hoi", 1.2)
