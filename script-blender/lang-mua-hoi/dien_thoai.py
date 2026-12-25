"""Điện thoại bàn quay số, hiện vật của mục Bạn chí cốt.

Chạy: python3 dien_thoai.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", vang="dong")
DO, DO2, KEM, DEN, VANG = "#c8362f", "#9c2622", "#f6ead0", "#2a2530", "#f2b53a"

k = Khoi("dien-thoai-ban")
k.hop(DO2, 0, .06, 0, 1.3, .12, 1.0)
for i in range(6):
    k.hop(DO, 0, .16 + i * .085, -.03 * i, 1.24 - i * .1, .09, .94 - i * .09)
# mặt số nghiêng về phía trước
for i in range(10):
    a = i * .55 - .6
    k.cau(DEN, math.sin(a) * .22, .44 + math.cos(a) * .15, .46 - math.cos(a) * .1, .042)
k.cau(KEM, 0, .43, .36, .26)
k.cau(VANG, 0, .5, .56, .075)
for s in (-1, 1):
    k.hop(DEN, s * .3, .7, -.18, .1, .16, .34)
    k.cau(DEN, s * .56, .8, -.18, .2)
k.ong(DEN, [(-.56, .86, -.18), (-.3, .97, -.18), (.3, .97, -.18), (.56, .86, -.18)], .085, 10)
k.ong(DEN, [(-.62, .7, -.18), (-.86, .4, -.1), (-.8, .1, .1), (-.95, .05, .4), (-.6, .06, .5)], .03, 6)
k.xong(tia=1)
xuat("dien-thoai-ban", 12)
