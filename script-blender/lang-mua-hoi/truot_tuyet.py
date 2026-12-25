"""Trượt tuyết đổ dốc: cọc cờ hai bên cổng, ván tuyết, chòi xuất phát mái phủ tuyết, cổng đích.

Chạy: python3 truot_tuyet.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go", trang="hat", xam="kim-loai")
TUYET, GO, DO, VANG, XANH, DEN = "#f4f8fc", "#8a5a36", "#e8425a", "#ffd23f", "#2f7fd6", "#22242c"

k = Khoi("ts-coc")  # một cọc cờ cao 1,9 m, cờ hướng +x
k.ong(DEN, [(0, 0, 0), (0, 1.95, 0)], .035, 6)
with k.o("mau"):
    hop_nhe(k, "#ffffff", .38, 1.5, 0, .72, .62, .03, day=True)
hop_nhe(k, TUYET, .38, 1.5, 0, .74, .12, .036, day=True)
k.cau(TUYET, 0, .02, 0, .3, .12, .3, muc=2)
k.xong(dam=.1, tia=2)

k = Khoi("ts-van")  # ván tuyết dài 1,5 m dọc trục z, mặt ván ở y = .1
with k.o("mau"):
    hop_nhe(k, "#ffffff", 0, .08, 0, .29, .035, 1.1, day=True)
    for t in (1, -1):
        hop_nhe(k, "#ffffff", 0, .11, t * .63, .27, .035, .22, day=True, rx=-t * .35)
for z in (-.24, .24):
    hop_nhe(k, DEN, 0, .12, z, .26, .07, .14, day=True)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("ts-leu")  # chòi xuất phát 4 x 3 m, mặt trước +z
hop_nhe(k, GO, 0, .12, 0, 4.4, .24, 3.4)
for x in (-1.9, 1.9):
    k.ong(GO, [(x, .2, 1.4), (x, 2.7, 1.4)], .09, 7)
hop_nhe(k, "#b9784a", 0, 1.5, -1.4, 4.0, 2.6, .16)
for s in (1, -1):
    hop_nhe(k, "#b9784a", s * 1.95, 1.2, -.4, .14, 2.0, 2.0)
    V = [(0, 3.9, -1.9), (0, 3.9, 1.9), (s * 2.7, 2.55, 1.9), (s * 2.7, 2.55, -1.9)]
    f = [0, 1, 2, 3] if s > 0 else [3, 2, 1, 0]
    k.them(V, [f], "#6b4326"); k.them([(x, y + .28, z) for x, y, z in V], [f], TUYET); k.them([(x, y - .02, z) for x, y, z in V], [f[::-1]], "#5a3820")
    k.cau(TUYET, s * 2.6, 2.75, 0, .32, .2, 1.9, muc=2)
for i, c in enumerate((DO, XANH, VANG, "#2fa36b")):
    hop_nhe(k, c, -1.2 + i * .8, 1.35, -1.25, .3, 1.7, .06, day=True)
k.xong(dam=.2, tia=5)

k = Khoi("ts-dich")  # cổng đích rộng 12 m bằng hai cây kẹo và băng rôn
for s in (1, -1):
    for i in range(9):
        k.ong((DO, TUYET)[i % 2], [(s * 6, i * .5, 0), (s * 6, (i + 1) * .5, 0)], .2, 10)
    k.cau(TUYET, s * 6, .05, 0, .8, .35, .8, muc=2).cau(VANG, s * 6, 4.75, 0, .32, muc=2)
hop_nhe(k, DO, 0, 3.8, 0, 11.6, .95, .08, day=True)
for i in range(24):
    for j in range(2):
        if (i + j) % 2:
            hop_nhe(k, TUYET, -5.52 + i * .48, 3.6 + j * .4, 0, .44, .36, .1, day=True)
k.xong(dam=.1, tia=2)

xuat("truot-tuyet", 12)
