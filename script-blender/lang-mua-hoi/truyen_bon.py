"""Đồ của cốt truyện phần bốn: mảnh sao rơi, chậu đa con, cây đa phát sáng của Chú Cuội trên Mặt Trăng.

Chạy: python3 truyen_bon.py  (hoặc blender -b -P truyen_bon.py)
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *

don_canh()
mac_dinh(nau="vo-cay", xam="da", trang="la-xanh", xanh_la="la-xanh")
VANG, SANG, VO, VO2, LA, LA2, DAT, GOM = "#ffcf3a", "#fff2a8", "#7a6a58", "#5c4e42", "#4fe0a8", "#a8ffd8", "#5a4030", "#c0633a"
rd = random.Random(4)


def ngoi_sao(k, mau, y, r, day, canh=5):
    """Ngôi sao dày hai mặt vát, đứng thẳng, tâm ở độ cao y."""
    V, F = [(0, y, day), (0, y, -day)], []
    for i in range(canh * 2):
        a, q = i * TAU / (canh * 2), r if i % 2 == 0 else r * .46
        V.append((math.sin(a) * q, y + math.cos(a) * q, 0))
    n = canh * 2
    for i in range(n):
        F += [[0, 2 + (i + 1) % n, 2 + i], [1, 2 + i, 2 + (i + 1) % n]]
    k.them(V, F, mau)


k = Khoi("manh-sao")  # mảnh sao rơi cao 1,1 m, sáng cả ngày lẫn đêm
with k.o("sang"):
    ngoi_sao(k, VANG, .55, .55, .2)
    ngoi_sao(k, SANG, .55, .34, .25)
nhe_xong(k, dam=.8, tia=16)

k = Khoi("chau-da")  # chậu đa con
k.tien(GOM, [(0, .2), (.05, .22), (.3, .32), (.36, .36), (.36, .3), (.31, .28)], 14)
k.tru(DAT, 0, .31, 0, .28, .28, .02, 14)
k.ong(VO, [(0, .32, 0), (.03, .55, .01), (-.02, .8, .02), (.02, .98, 0)], [.045, .035, .025, .01], 6)
for i in range(11):
    a, y = i * 2.4, .52 + i * .043
    k.cau("#4fae5a" if i % 3 else "#8fd86a", math.cos(a) * .19, y, math.sin(a) * .19, .13, .045, .08, 1)
nhe_xong(k, dam=.9, tia=16)

k = Khoi("cay-da-trang")  # cây đa Mặt Trăng cao chừng 11 m, lá phát sáng, rễ phụ thả xuống
k.ong(VO, [(0, -.6, 0), (.1, 1.4, 0), (-.1, 3.4, .1), (.1, 5.4, 0)], [1.5, .95, .85, .6], 12)
for i in range(9):  # rễ nổi
    a = i * TAU / 9 + rd.random() * .3
    c, s, l = math.cos(a), math.sin(a), 2.2 + rd.random() * 1.4
    k.ong(VO2 if i % 2 else VO, [(c * .7, 1.1, s * .7), (c * 1.4, .35, s * 1.4), (c * l, -.25, s * l)], [.34, .24, .08], 6)
canh = []
for i in range(7):
    a = i * TAU / 7 + .2
    c, s, l, h = math.cos(a), math.sin(a), 3 + rd.random() * 1.3, 6.6 + rd.random() * 1.6
    k.ong(VO, [(c * .2, 4.2 + rd.random(), s * .2), (c * l * .5, h - 1, s * l * .5), (c * l, h, s * l)], [.34, .24, .1], 6)
    canh.append((c * l, h, s * l))
    for j in range(2):  # rễ phụ
        x, z = c * l * (.55 + j * .3) + rd.random() * .3, s * l * (.55 + j * .3)
        k.ong(VO2, [(x, h - .6, z), (x + .08, h * .5, z), (x, -.2, z + .06)], [.05, .06, .09], 5)
with k.o("sang"):
    for i, (x, y, z) in enumerate(canh + [(0, 8.9, 0), (1.3, 8.2, -.8), (-1.2, 8.4, .9)]):
        k.cau(LA if i % 2 else "#35c99a", x, y + .3, z, 1.9 + rd.random() * .5, 1.05, 1.8 + rd.random() * .5, 2)
        k.cau(LA2, x * .9, y + .95, z * .9, 1.15, .6, 1.15, 2)
    for i in range(16):  # đốm sáng treo trên cành
        a, r = rd.random() * TAU, 1.5 + rd.random() * 3.2
        k.cau(VANG, math.cos(a) * r, 5.2 + rd.random() * 1.3, math.sin(a) * r, .11, .11, .11, 1)
nhe_xong(k, dam=.85, tia=24)

xuat("truyen-bon", cach=5)
