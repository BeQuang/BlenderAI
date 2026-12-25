"""Thú cưng đi theo người chơi: chó Vàng, mèo Mun, vịt Bầu, nghé con, khủng long con Rột. Mỗi con gồm thân, một chân và cái đuôi rời để game cử động.

Chạy: python3 thu_cung.py  (hoặc blender -b -P thu_cung.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *

don_canh()
mac_dinh(tat="long", toi="son")
DEN, HONG = "#17171d", "#ff9fb0"


def mat(k, x, y, z, r=.035):
    for s in (1, -1):
        k.cau(DEN, s * x, y, z, r, muc=1).cau("#ffffff", s * x + r * .3, y + r * .4, z + r * .75, r * .32, muc=1)


# ----- Chó Vàng: cao 0,75 m, ngực trắng, tai cụp, vòng cổ đỏ -----
V, V2, KEM = "#d9983f", "#b87428", "#fff1d6"
k = Khoi("thu-cho-than")
k.cau(V, 0, .44, -.06, .17, .17, .33, 2).cau(KEM, 0, .39, .12, .13, .15, .2, 2).cau(V, 0, .56, .2, .12, .17, .14, 2, xoay_=(.5, 0, 0))
k.cau(V, 0, .74, .3, .155, .145, .155, 3).cau(KEM, 0, .69, .43, .08, .068, .11, 2).cau(DEN, 0, .72, .54, .032, .026, .024, 1)
k.cau(HONG, 0, .645, .47, .034, .014, .07, 1)
for s in (1, -1):
    k.cau(V2, s * .135, .77, .26, .035, .11, .07, 2, xoay_=(.1, 0, s * .35)).cau(KEM, s * .065, .8, .42, .03, .016, .02, 1)
mat(k, .068, .765, .425, .026)
k.ong("#d92b3a", [(math.cos(a) * .125, .615 + math.sin(a) * .05, .235 - math.sin(a) * .105) for a in np.linspace(0, TAU, 13)], .02, 5)
k.cau("#ffd23f", 0, .555, .35, .03, muc=1)
nhe_xong(k, dam=.3, tia=8)
k = Khoi("thu-cho-chan")
k.ong(V, [(0, .03, 0), (0, -.16, .012), (0, -.3, 0)], [.07, .05, .042], 7).cau(KEM, 0, -.32, .025, .052, .04, .07, 1)
nhe_xong(k, dam=.2, tia=4)
k = Khoi("thu-cho-duoi")
k.ong(V, [(0, 0, 0), (0, .12, -.1), (0, .26, -.09), (0, .32, .01)], [.045, .055, .05, .02], 7).cau(KEM, 0, .325, .02, .032, muc=1)
nhe_xong(k, dam=0)

# ----- Mèo Mun: đen tuyền, mắt vàng, chân trắng -----
M, M2 = "#2a2a35", "#3d3d4c"
k = Khoi("thu-meo-than")
k.cau(M, 0, .32, -.05, .125, .13, .27, 2).cau("#f4f1ea", 0, .32, .16, .08, .1, .09, 2).cau(M, 0, .5, .25, .135, .118, .12, 3)
k.cau(M2, 0, .46, .355, .058, .04, .04, 1).cau(HONG, 0, .478, .39, .015, muc=1)
for s in (1, -1):
    k.them([(s * .035, .59, .25), (s * .125, .56, .22), (s * .1, .72, .23), (s * .08, .58, .19)], [[0, 1, 2], [1, 3, 2], [3, 0, 2]] if s > 0 else [[0, 2, 1], [1, 2, 3], [3, 2, 0]], M)
    k.them([(s * .05, .59, .262), (s * .108, .572, .24), (s * .094, .675, .24)], [[0, 1, 2]] if s > 0 else [[0, 2, 1]], HONG)
    k.cau("#ffd23f", s * .055, .515, .355, .031, .034, .016, 2).cau(DEN, s * .055, .515, .37, .009, .028, .006, 1)
    for j in range(3):
        k.ong("#e8e4da", [(s * .04, .458 + j * .008, .385), (s * .19, .43 + j * .035, .36)], .003, 3)
k.ong("#2fa36b", [(math.cos(a) * .09, .415 + math.sin(a) * .02, .2 - math.sin(a) * .08) for a in np.linspace(0, TAU, 11)], .015, 4)
k.cau("#ffd23f", 0, .39, .285, .024, muc=1)
nhe_xong(k, dam=.25, tia=8)
k = Khoi("thu-meo-chan")
k.ong(M, [(0, .02, 0), (0, -.13, .01), (0, -.22, 0)], [.05, .035, .03], 6).cau("#f4f1ea", 0, -.235, .015, .037, .03, .05, 1)
nhe_xong(k, dam=0)
k = Khoi("thu-meo-duoi")
k.ong(M, [(0, 0, 0), (0, .08, -.14), (0, .24, -.2), (0, .38, -.14), (0, .42, -.05)], [.03, .034, .034, .03, .016], 6)
nhe_xong(k, dam=0)

# ----- Vịt Bầu: trắng vàng, đeo nơ -----
k = Khoi("thu-vit-than")
k.cau("#fff8e6", 0, .3, -.02, .18, .16, .26, 3).cau("#fff8e6", 0, .5, .16, .075, .16, .08, 2).cau("#fff8e6", 0, .66, .2, .11, .105, .11, 3)
k.cau("#ff9a2e", 0, .635, .33, .06, .022, .09, 1).cau("#e07f1a", 0, .615, .32, .05, .014, .07, 1)
for s in (1, -1):
    k.cau("#f0e2bd", s * .17, .33, -.05, .04, .1, .19, 2, xoay_=(-.15, 0, s * .15)).cau("#4fc3ff", s * .055, .545, .235, .045, .035, .02, 1, xoay_=(0, 0, s * .5))
k.cau("#2f8fd6", 0, .545, .245, .02, muc=1)
mat(k, .062, .69, .285, .02)
nhe_xong(k, dam=.25, tia=8)
k = Khoi("thu-vit-chan")
k.ong("#ff9a2e", [(0, .02, 0), (0, -.14, 0)], .018, 5).them([(0, -.125, -.03), (.07, -.15, .1), (0, -.15, .13), (-.07, -.15, .1)], [[0, 3, 2], [0, 2, 1]], "#ff9a2e").them([(0, -.13, -.03), (.07, -.156, .1), (0, -.156, .13), (-.07, -.156, .1)], [[0, 2, 3], [0, 1, 2]], "#e07f1a")
nhe_xong(k, dam=0)
k = Khoi("thu-vit-duoi")
for s in (-1, 0, 1):
    k.cau("#fff8e6", s * .04, .05, -.05, .035, .025, .09, 1, xoay_=(.7, -s * .4, 0))
nhe_xong(k, dam=0)

# ----- Nghé con: xám khói, sừng mới nhú, vòng hoa -----
N1, N2 = "#7d7683", "#5f5966"
k = Khoi("thu-nghe-than")
k.cau(N1, 0, .7, -.08, .27, .27, .5, 3).cau(N1, 0, .85, .36, .17, .2, .22, 2, xoay_=(-.4, 0, 0))
k.cau(N1, 0, 1.02, .55, .19, .18, .22, 3).cau("#a89fae", 0, .92, .73, .135, .11, .11, 2)
for s in (1, -1):
    k.cau(N2, s * .05, .95, .83, .02, muc=1).cau(N1, s * .27, 1.05, .46, .13, .05, .075, 1, xoay_=(0, s * .3, s * -.25)).cau(HONG, s * .28, 1.05, .485, .09, .03, .05, 1, xoay_=(0, s * .3, s * -.25))
    k.ong("#d9d0bd", [(s * .11, 1.16, .48), (s * .19, 1.24, .45), (s * .2, 1.33, .42)], [.045, .035, .012], 6)
mat(k, .13, 1.06, .69, .035)
for i in range(11):
    a = i * TAU / 11
    k.cau(("#ff6f8f", "#ffd23f", "#ffffff")[i % 3], math.cos(a) * .24, .82 + math.sin(a) * .2, .3 + math.sin(a) * .1, .055, muc=1)
nhe_xong(k, dam=.3, tia=8)
k = Khoi("thu-nghe-chan")
k.ong(N1, [(0, .05, 0), (0, -.2, .01), (0, -.4, 0)], [.1, .07, .062], 7).tru("#3a353f", 0, -.44, .01, .068, .08, .09, 7)
nhe_xong(k, dam=.2, tia=4)
k = Khoi("thu-nghe-duoi")
k.ong(N1, [(0, 0, 0), (0, -.08, -.08), (0, -.36, -.11)], [.03, .022, .016], 5).cau("#2f2a33", 0, -.4, -.11, .035, .07, .035, 1)
nhe_xong(k, dam=0)

# ----- Khủng long con Rột: xanh mạ, bụng kem, gai cam, khăn đỏ -----
L, L2, BUNG = "#7fc27a", "#4f9a5a", "#fbf0c8"
k = Khoi("thu-long-than")
k.nan([((0, .44, -.06), (.2, .19, .26), 0, L), ((0, .58, .08), (.15, .18, .16), 0, L), ((0, .8, .14), (.2, .18, .2), 0, L), ((0, .74, .31), (.14, .1, .13), 0, L)], .03, 5, .09)
k.cau(BUNG, 0, .43, .09, .14, .16, .13, 2).cau(BUNG, 0, .69, .33, .1, .05, .1, 2)
for s in (1, -1):
    k.ong(L, [(s * .13, .56, .16), (s * .19, .48, .26), (s * .15, .47, .32)], [.045, .035, .025], 6)
    k.cau("#ffffff", s * .14, .86, .24, .062, muc=2).cau(DEN, s * .16, .865, .285, .036, muc=1).cau("#ffffff", s * .165, .885, .312, .012, muc=1)
    k.cau(DEN, s * .04, .775, .435, .012, muc=1).cau("#ff9fa8", s * .165, .755, .27, .03, .018, .03, 1)
for i in range(6):
    k.ong("#ff9a3c", [(0, .95 - i * .1, .1 - i * .062), (0, 1.07 - i * .105, .03 - i * .075)], [.045, .005], 4)
for x, y, z in ((.13, .6, -.05), (.15, .48, -.16), (.12, .92, .05)):
    for s in (1, -1):
        k.cau(L2, s * x, y, z, .035, muc=1)
k.ong("#d92b3a", [(math.cos(a) * .165, .665, .1 - math.sin(a) * .15) for a in np.linspace(0, TAU, 13)], .028, 5)
k.them([(-.09, .66, .24), (.09, .66, .24), (0, .5, .27)], [[0, 2, 1]], "#d92b3a")
nhe_xong(k, dam=.3, tia=8)
k = Khoi("thu-long-chan")
k.nan([((0, 0, 0), (.09, .13, .12), 0, L), ((0, -.2, .02), (.075, .1, .08), 0, L)], .025, 4, .05)
k.cau(L2, 0, -.265, .05, .08, .035, .11, 1)
for j in (-1, 0, 1):
    k.cau(BUNG, j * .045, -.27, .15, .02, muc=1)
nhe_xong(k, dam=.2, tia=3)
k = Khoi("thu-long-duoi")
k.ong(L, [(0, 0, .06), (0, -.06, -.14), (0, -.05, -.32), (0, .06, -.48)], [.13, .1, .06, .01], 8)
for i in range(3):
    k.ong("#ff9a3c", [(0, .04 - i * .015, -.12 - i * .11), (0, .15 - i * .02, -.18 - i * .12)], [.035, .005], 4)
nhe_xong(k, dam=0, tia=3)

xuat("thu-cung", cach=3)
