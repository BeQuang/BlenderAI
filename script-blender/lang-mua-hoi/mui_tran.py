"""Xe mui trần Phố Biển: đuôi cá, viền mạ sáng, hai hàng ghế da. Bốn bánh gắn riêng trong game.

Chạy: python3 mui_tran.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
BAC, DEN, DA, DA2, KEM = "#d9dde2", "#23222a", "#fbeedd", "#e3cdb4", "#fff8ea"

k = Khoi("xe-mui-tran")
with k.o("mau"):
    # nắp máy và cốp sau, vuốt tròn
    vo(k, "#ffffff", [(.78, .93, .34, .98), (1.3, .95, .34, .96), (1.8, .93, .36, .9), (2.12, .86, .42, .8), (2.24, .74, .5, .7)], 5, 20)
    vo(k, "#ffffff", [(-.86, .93, .34, .98), (-1.4, .95, .34, .97), (-1.95, .91, .38, .9), (-2.25, .82, .46, .8)], 5, 20)
    for s in (-1, 1):
        hop_nhe(k, "#ffffff", s * .87, .66, -.04, .13, .6, 1.72, day=True)  # cửa
        # đuôi cá
        V = [(s * .72, .9, -1.1), (s * .92, .9, -1.1), (s * .92, .86, -2.3), (s * .74, .86, -2.3), (s * .82, .96, -1.2), (s * .84, 1.2, -2.38)]
        F = [(0, 1, 4), (1, 2, 5, 4), (2, 3, 5), (3, 0, 4, 5)]
        k.them(V, F if s < 0 else F, "#ffffff"); k.them(V, [f[::-1] for f in F], "#ffffff")
hop_nhe(k, DEN, 0, .4, -.04, 1.64, .12, 1.7, day=True)
for s in (-1, 1):
    hop_nhe(k, BAC, s * .945, .62, 0, .03, .05, 4.0); hop_nhe(k, BAC, s * .945, .5, -.04, .025, .03, 1.7)
    hop_nhe(k, BAC, s * .955, .8, -.35, .03, .04, .2)
    with k.o("den"):
        k.cau("#fff3c8", s * .62, .7, 2.14, .14, .14, .1, 1)
    with k.o("sang"):
        k.cau("#ff3b30", s * .8, .92, -2.33, .07, .1, .06, 1)
    k.vanh(BAC, s * .62, .7, 2.17, .15, .02, rx=math.pi / 2, canh=14, ngang=4)
for y, w in ((.42, 1.86), (.36, 1.7)):
    hop_nhe(k, BAC, 0, y, 2.24, w * .92, .07, .12, day=True); hop_nhe(k, BAC, 0, y, -2.28, w * .92, .07, .12, day=True)
hop_nhe(k, DEN, 0, .58, 2.235, .8, .16, .03)
for i in range(7):
    hop_nhe(k, BAC, -.33 + i * .11, .58, 2.25, .02, .16, .03)
hop_nhe(k, KEM, 0, .52, -2.33, .5, .13, .02)
# ghế da trước hai chiếc, băng ghế sau
for s in (-1, 1):
    hop_nhe(k, DA, s * .38, .55, .02, .58, .18, .6, day=True); hop_nhe(k, DA2, s * .38, .85, -.3, .56, .55, .14, day=True, rx=-.18)
hop_nhe(k, DA, 0, .54, -.66, 1.4, .16, .3, day=True); hop_nhe(k, DA2, 0, .82, -.84, 1.4, .42, .12, day=True, rx=-.15)
# bảng đồng hồ, vô lăng, kính chắn gió
hop_nhe(k, DA2, 0, .84, .7, 1.62, .24, .26, day=True); hop_nhe(k, DEN, .4, .9, .565, .4, .12, .02, ry=math.pi)
k.vanh(DEN, .38, .92, .44, .17, .018, rx=-1.15, canh=16, ngang=4); k.ong(DEN, [(.38, .92, .44), (.38, .82, .64)], .02, 5)
for s in (-1, 1):
    k.ong(BAC, [(s * .8, .95, .82), (s * .7, 1.36, .5)], .025, 6)
    k.ong(BAC, [(s * .9, .98, .6), (s * 1.02, 1.04, .6)], .015, 5); k.cau(BAC, s * 1.04, 1.06, .6, .07, .055, .03, 1)
k.ong(BAC, [(-.7, 1.36, .5), (.7, 1.36, .5)], .022, 6)
V = [(-.79, .96, .815), (.79, .96, .815), (.69, 1.35, .51), (-.69, 1.35, .51)]
k.them(V, [(0, 1, 2, 3)], "#b9dfea"); k.them(V, [(3, 2, 1, 0)], "#a9d3e0")
k.xong(dam=.3, tia=3)
xuat("mui-tran", 1)
