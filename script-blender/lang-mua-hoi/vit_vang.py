"""Băng Vịt Vàng: tượng vịt khổng lồ, mũ vịt, phao vịt, bao cát, cờ, và chiếc Xe Vịt lái được.

Chạy: python3 vit_vang.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", be="tranh", xam="kim-loai", vang="nhua")
VANG, VANG2, CAM, DEN, TRANG, GO_, CAT, CAT2 = "#ffd21f", "#f2b60c", "#ff7a1f", "#1b1b22", "#ffffff", "#8a5a34", "#cdb27e", "#b89a62"


def dau_vit(k, x, y, z, r, mau=VANG):
    """Đầu vịt cao su: mỏ cam, mắt tròn, chỏm lông."""
    k.cau(mau, x, y, z, r, r * .96, r, 3)
    k.cau(CAM, x, y - r * .12, z + r * .98, r * .5, r * .13, r * .42, 2).cau("#e8621a", x, y - r * .27, z + r * .9, r * .4, r * .1, r * .32, 1)
    for s in (-1, 1):
        k.cau(TRANG, x + s * r * .42, y + r * .3, z + r * .8, r * .19, r * .23, r * .12, 2).cau(DEN, x + s * r * .43, y + r * .3, z + r * .9, r * .11, r * .14, r * .07, 1)
        k.ong(DEN, [(x + s * r * .62, y + r * .62, z + r * .72), (x + s * r * .22, y + r * .5, z + r * .92)], r * .05, 4)
    for a in (-.5, 0, .5):
        k.la(mau, (x, y + r * .88, z), (math.sin(a), 1, -.5), r * .5, r * .16, VANG2, .6, dot=2)


k = Khoi("vit-khong-lo")  # tượng vịt cao su cao 5,4 m ngồi trên bệ thùng gỗ
for i in range(3):
    for j in range(3):
        hop_nhe(k, GO_ if (i + j) % 2 else "#9c6a40", -1.4 + i * 1.4, .45, -1.4 + j * 1.4, 1.36, .9, 1.36)
k.cau(VANG, 0, 2.1, -.1, 1.75, 1.35, 2.05, 3)
for s in (-1, 1):
    k.cau(VANG2, s * 1.55, 2.3, -.35, .42, .8, 1.15, 2)
k.la(VANG, (0, 2.6, -1.8), (0, .9, -1), 1.2, .9, VANG2, .2, dot=3)
dau_vit(k, 0, 4.1, .75, 1.12)
k.ong("#e0302a", [(-.9, 3.2, .75), (0, 3.02, 1.5), (.9, 3.2, .75), (0, 3.3, -.1), (-.9, 3.2, .75)], .13, 6)
k.cau("#ffe27a", 0, 2.86, 1.72, .22, .24, .2, 2)
nhe_xong(k, dam=.4, tia=6)

k = Khoi("mu-vit")  # mũ trùm đầu vịt, gốc ở giữa đầu người
k.cau(VANG, 0, .06, -.03, .24, .235, .25, 2)
k.cau(CAM, 0, .02, .27, .13, .035, .12, 2)
for s in (-1, 1):
    k.cau(TRANG, s * .1, .16, .19, .055, .065, .04, 1).cau(DEN, s * .1, .16, .222, .03, .038, .02, 1)
for a in (-.6, 0, .6):
    k.la(VANG, (0, .27, -.02), (math.sin(a), 1, -.4), .13, .05, VANG2, .5, dot=2)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("phao-vit")  # phao bơi hình vịt đeo ngang bụng, gốc ở tâm phao
k.vanh(VANG, 0, 0, 0, .33, .12, canh=20, ngang=8)
k.ong(VANG, [(0, .04, .36), (0, .2, .46), (0, .3, .48)], [.1, .085, .08], 8)
k.cau(VANG, 0, .36, .49, .125, .12, .125, 2).cau(CAM, 0, .34, .62, .06, .022, .06, 1)
for s in (-1, 1):
    k.cau(DEN, s * .06, .4, .59, .02, .024, .015, 1)
k.la(VANG2, (0, .06, -.42), (0, .8, -1), .22, .16, VANG, .2, dot=2)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("bao-cat")  # ụ bao cát dài 3 m cao 1 m để núp
for h, n in ((0, 5), (1, 4), (2, 3)):
    for i in range(n):
        x = (i - (n - 1) / 2) * .62
        k.cau(CAT if (i + h) % 2 else CAT2, x, .17 + h * .3, rng.uniform(-.04, .04), .34, .19, .26, 1)
nhe_xong(k, dam=.4, tia=4)

k = Khoi("co-vit")  # cờ phe: vải tô màu được
k.ong("#d9d2c2", [(0, 0, 0), (0, 5.2, 0)], .07, 6).cau(VANG, 0, 5.3, 0, .16, .16, .16, 1)
with k.o("mau"):
    for s in (0, 1):
        P = [(i * .5, 5 - j * 1.5, math.sin(i * 1.3) * .16) for j in range(2) for i in range(5)]
        k.them(np.array(P) + (0, 0, .012 * (1 - 2 * s)), [[i, i + 5, i + 6, i + 1] if s else [i, i + 1, i + 6, i + 5] for i in range(4)], "#ffffff")
nhe_xong(k, dam=.2, tia=2)

k = Khoi("xe-vit")  # Xe Vịt: thân vịt cao su, ghế hở, người lái ngồi sau đầu vịt
with k.o("mau"):
    k.tien("#ffffff", [(.42, .55, 1.3), (.62, .82, 1.75), (.95, .88, 1.85), (1.12, .8, 1.7), (1.16, .66, 1.45)], 22, tam=(0, -.15))
    k.cau("#ffffff", 0, 1.62, 1.12, .56, .55, .56, 3); k.ong("#ffffff", [(0, .95, .95), (0, 1.3, 1.08)], [.52, .46], 12)
    for s in (-1, 1):
        k.cau("#ffffff", s * .92, .98, -.35, .2, .36, .8, 2)
    k.la("#ffffff", (0, 1.05, -1.7), (0, .9, -1), .7, .6, None, .2, dot=3); k.la("#ffffff", (0, 1.03, -1.7), (0, .9, -1), .7, .6, None, .2, (0, -1, 0), dot=3)
k.cau(CAM, 0, 1.54, 1.72, .32, .08, .27, 2).cau("#e8621a", 0, 1.45, 1.67, .26, .06, .2, 1)
for s in (-1, 1):
    k.cau(TRANG, s * .24, 1.8, 1.55, .11, .13, .08, 2).cau(DEN, s * .245, 1.8, 1.61, .06, .08, .05, 1)
    with k.o("sang"):
        k.cau("#fff3c0", s * .4, .84, 1.5, .13, .11, .07, 1).cau("#ff4a3a", s * .5, .82, -1.92, .1, .08, .05, 1)
hop_nhe(k, "#33241a", 0, 1.14, -.35, 1.05, .1, 1.5); hop_nhe(k, "#e0302a", 0, 1.22, -.5, .95, .14, .8); hop_nhe(k, "#e0302a", 0, 1.55, -.95, .95, .62, .14, rx=-.15)
k.vanh(DEN, 0, 1.62, .22, .2, .026, rx=1.0, canh=14, ngang=4)
hop_nhe(k, "#4a4f58", 0, .4, -.1, 1.3, .16, 2.7)
nhe_xong(k, dam=.25, tia=4)
k = Khoi("xo-nuoc")
k.tien("#3f9fd8", [(-.16, .13), (.14, .19), (.17, .2), (.17, .18)], 12, dau=False).tru("#3f9fd8", 0, -.15, 0, .13, .13, .02, 12).tru("#9fe2ff", 0, .1, 0, .17, .17, .02, 12)
k.ong("#c9d2d8", [(-.19, .15, 0), (0, .36, 0), (.19, .15, 0)], .015, 5)
k.xong(dam=.2, tia=1, dat=False)

k = Khoi("bong-nuoc")
with k.o("mau"):
    k.cau("#ffffff", 0, 0, 0, 1, 1.05, 1, 2).tru("#ffffff", 0, 1.08, 0, .1, .2, .2, 8)
k.xong(dam=0, tia=1, dat=False)
k = Khoi("thuyen-vit")  # Thuyền đạp vịt: vịt trắng to, khoang hở hai ghế, mái che sọc
with k.o("mau"):
    k.tien("#ffffff", [(-.35, 1.0), (-.05, 1.42), (.3, 1.6), (.52, 1.58), (.6, 1.5)], 24, tam=(0, -.1))
    k.ong("#ffffff", [(0, .45, 1.35), (0, 1.1, 1.75), (0, 1.8, 1.55)], [.42, .34, .3], 12)
    k.cau("#ffffff", 0, 2.05, 1.62, .46, .44, .5, 3)
    for s in (-1, 1):
        k.cau("#ffffff", s * 1.42, .62, -.35, .2, .36, .95, 2)
    k.la("#ffffff", (0, .55, -1.75), (0, .9, -1), .9, .8, None, .2, dot=3); k.la("#ffffff", (0, .53, -1.75), (0, .9, -1), .9, .8, None, .2, (0, -1, 0), dot=3)
k.cau(CAM, 0, 1.98, 2.14, .27, .07, .24, 2).cau("#e8621a", 0, 1.9, 2.1, .22, .05, .18, 1)
for s in (-1, 1):
    k.cau(TRANG, s * .2, 2.18, 1.98, .1, .12, .07, 2).cau(DEN, s * .205, 2.18, 2.04, .055, .075, .045, 1)
    hop_nhe(k, "#e0302a", s * .5, .82, -.55, .8, .14, .7); hop_nhe(k, "#e0302a", s * .5, 1.16, -.92, .8, .6, .12, rx=-.12)
    for z in (-1.05, .75):
        k.ong("#c9d2d8", [(s * 1.12, .55, z), (s * 1.12, 2.55, z)], .035, 6)
k.cau("#e0302a", 0, 1.62, 1.98, .3, .1, .12, 1)
hop_nhe(k, "#d9c7a0", 0, .62, -.1, 2.1, .1, 2.0)
for i in range(6):
    hop_nhe(k, "#fff6dc" if i % 2 else "#ffb52e", -1.05 + i * .42, 2.6, -.15, .42, .07, 2.3, day=True)
k.vanh(DEN, 0, 1.2, .5, .2, .026, rx=1.0, canh=14, ngang=4)
nhe_xong(k, dam=.25, tia=4)
k = Khoi("long-vit")  # cọng lông vịt vàng dựng nghiêng
for dz, q in ((0, 1), (-.02, -1)):
    k.la(VANG, (0, .05, dz), (.25, 1, 0), .8, .26, None, .12, (0, 0, q), dot=5)
k.ong("#fff3c0", [(-.03, -.02, -.01), (.06, .4, -.01), (.2, .82, -.01)], .016, 5)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("dong-cat")  # đụn cát lòi góc ván sơn vàng
k.cau("#e6cf98", 0, .02, 0, .85, .34, .75, 2).cau("#dcc288", .5, 0, .25, .45, .22, .4, 2)
hop_nhe(k, VANG, .05, .42, -.05, .7, .55, .07, rx=-.35, rz=.3); hop_nhe(k, "#c98a1e", .05, .42, -.1, .72, .57, .03, rx=-.35, rz=.3)
nhe_xong(k, dam=.2, tia=4)

k = Khoi("cong-vit")  # cổng công viên: hai cột sọc, vòm vàng, đầu vịt giữa vòm, dây đèn
for s in (-1, 1):
    for i in range(5):
        k.tru("#e0302a" if i % 2 else "#fff6dc", s * 2.6, .35 + i * .7, 0, .26, .28, .7, 14)
    k.cau(VANG, s * 2.6, 3.68, 0, .36, .36, .36, 2)
P = [(2.6 * math.cos(a), 3.3 + 1.7 * math.sin(a), 0) for a in np.linspace(0, math.pi, 15)]
k.ong(VANG, P, .2, 8)
k.cau(VANG, 0, 5.45, .05, .72, .7, .66, 3).cau(CAM, 0, 5.3, .78, .34, .09, .3, 2).cau("#e8621a", 0, 5.2, .74, .28, .06, .24, 1)
for s in (-1, 1):
    k.cau(TRANG, s * .28, 5.6, .6, .15, .18, .1, 2).cau(DEN, s * .285, 5.6, .69, .08, .11, .06, 1)
with k.o("sang"):
    for x, y, z in P[1:-1:1]:
        k.cau("#ffe9a0", x * 1.02, y + .02, .24, .085, .085, .085, 1)
nhe_xong(k, dam=.25, tia=4)
xuat("vit-vang", 1.4)
