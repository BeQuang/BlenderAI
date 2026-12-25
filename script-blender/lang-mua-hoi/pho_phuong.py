"""Đồ phố phường: tiệm áo Cô Mai. Chạy: python3 pho_phuong.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *

don_canh()
mac_dinh(nau="go-tron", be="voi", trang="voi", xam="be-tong")
GO, GO2, KEM, HONG, HONG2 = "#8a5a34", "#6b4226", "#fff4e2", "#e0457b", "#ffffff"
VAI_AO = ("#d92b3a", "#2f7fd6", "#ffcf3a", "#3f9f5a", "#8e5bd0", "#ff8a3d", "#2fb8a6", "#f4f2ec")


def ao_treo(k, x, y, z, c, day):
    """Một chiếc áo treo móc, quay mặt về +z."""
    k.ong("#c9d2d8", [(x, y + .1, z), (x, y, z), (x - .19, y - .07, z)], .012, 4).ong("#c9d2d8", [(x, y, z), (x + .19, y - .07, z)], .012, 4)
    V = [(x - .2, y - .06, z), (x + .2, y - .06, z), (x + .34, y - .3, z), (x + .24, y - .36, z), (x + .18, y - .24, z), (x + .2, y - day, z), (x - .2, y - day, z), (x - .18, y - .24, z), (x - .24, y - .36, z), (x - .34, y - .3, z)]
    F = [[0, 7, 6, 5], [0, 5, 4, 1], [1, 4, 3, 2], [0, 9, 8, 7]]
    k.them([(a, b, d + .03) for a, b, d in V] + [(a, b, d - .03) for a, b, d in V], F + [[i + 10 for i in f[::-1]] for f in F], c)


k = Khoi("tiem-ao")  # sạp áo 6 x 4 m, mặt tiền +z
hop_nhe(k, KEM, 0, .1, 0, 6, .2, 4)
hop_nhe(k, "#f2d9c0", 0, 1.7, -1.9, 6, 3, .16)
for s in (1, -1):
    hop_nhe(k, "#f2d9c0", s * 2.92, 1.7, -.75, .16, 3, 2.2)
    for z in (-1.8, 1.85):
        hop_nhe(k, GO, s * 2.9, 1.65, z, .16, 3.1, .16)
for i in range(12):  # mái hiên sọc
    hop_nhe(k, HONG if i % 2 else HONG2, -2.89 + i * .525, 3.32, .15, .525, .08, 4.7, rx=.12)
    hop_nhe(k, HONG if i % 2 else HONG2, -2.89 + i * .525, 2.9, 2.5, .525, .34, .06)
hop_nhe(k, HONG, 0, 3.85, 1.9, 3.6, .8, .14)
hop_nhe(k, KEM, 0, 3.85, 1.98, 3.3, .56, .04)
for i, c in enumerate(VAI_AO[:5]):  # bảng hiệu hình áo
    ao_treo(k, -1.25 + i * .62, 4.02, 2.03, c, .36)
for s in (1, -1):  # hai thanh treo
    k.ong("#c9d2d8", [(s * 2.8, 2.35, -1.45), (s * .35, 2.35, -1.45)], .025, 5)
    for i in range(4):
        ao_treo(k, s * (.72 + i * .58), 2.22, -1.45, VAI_AO[(i + (4 if s > 0 else 0)) % 8], .82 + .16 * (i % 2))
hop_nhe(k, GO, -2.1, .65, .6, 1.3, .9, .7).hop(KEM, -2.1, 1.13, .6, 1.4, .06, .8)
for i, c in enumerate(("#2f7fd6", "#d92b3a", "#ffcf3a")):  # mũ bày trên quầy
    k.tien(c, [(1.17, .19), (1.19, .19), (1.2, .12), (1.32, .1), (1.34, 0)], 12, tam=(-2.5 + i * .4, .6))
k.tru(GO2, 2.1, .3, .9, .3, .34, .24, 12).tru("#c9b49a", 2.1, .75, .9, .035, .035, .8, 6)  # ma nơ canh
k.tien(HONG, [(1.05, .24), (1.3, .15), (1.6, .2), (1.75, .1)], 12, tam=(2.1, .9)).cau("#e8cdb4", 2.1, 1.95, .9, .12, .15, .13, 2)
hop_nhe(k, "#b9e4f2", .0, 1.35, -1.76, 1, 2, .06)
hop_nhe(k, GO2, .0, 1.35, -1.8, 1.14, 2.14, .06)
with k.o("sang"):
    for x in (-1.8, 0, 1.8):
        k.cau("#ffe9b0", x, 2.9, .9, .1, muc=1)
nhe_xong(k, dam=.4, tia=8)
xuat("pho-phuong", cach=26)
