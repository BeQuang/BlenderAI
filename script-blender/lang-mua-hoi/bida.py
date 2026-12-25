"""Quán Bida Cô Ba: bàn bida (mặt nỉ ở y = 0,8), cây cơ, nhà mái tôn trống bốn phía có đèn treo, kệ cơ.

Chạy: python3 bida.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", xanh_la="vai", trang="voi", xam="be-tong", be="voi")
GO, GO2, NI, NI2, DEN, KEM, TON = "#7a3f22", "#5a2c18", "#2fae74", "#23905d", "#101014", "#f3e6c8", "#3f7f9a"
D, R = 1.27, .635

k = Khoi("ban-bida")
k.hop(NI, 0, .775, 0, D * 2 + .1, .05, R * 2 + .1)
# Băng nỉ và khung gỗ chừa sáu lỗ.
for s in (-1, 1):
    for q in (-1, 1):
        k.hop(NI2, q * (D / 2), .82, s * (R + .035), D - .17, .05, .07)
        hop_nhe(k, GO, q * (D / 2), .8, s * (R + .125), D - .05, .11, .115, day=True)
    k.hop(NI2, s * (D + .035), .82, 0, .07, .05, R * 2 - .17)
    hop_nhe(k, GO, s * (D + .125), .8, 0, .115, .11, R * 2 - .02, day=True)
for x, z in ((-D - .015, -R - .015), (D + .015, -R - .015), (-D - .015, R + .015), (D + .015, R + .015), (0, -R - .04), (0, R + .04)):
    k.tru(DEN, x, .797, z, .072, .072, .012, 14).vanh("#c9a24a", x, .853, z, .082, .014, canh=14, ngang=4)
    k.tru(GO2, x, .72, z, .09, .07, .14, 10)
for q in (-1, 1):  # chấm trên băng
    for i in range(1, 4):
        for s in (-1, 1):
            k.tru(KEM, q * D * i / 4, .857, s * (R + .125), .012, .012, .006, 6)
hop_nhe(k, GO, 0, .62, 0, D * 2 + .1, .26, R * 2 + .1, day=True)
for sx in (-1, 1):
    for sz in (-1, 1):
        k.tru(GO2, sx * 1.02, .28, sz * .45, .09, .12, .5, 10).cau("#c9a24a", sx * 1.02, .06, sz * .45, .12, .06, .12, 1)
k.xong(dam=.2, tia=2, dat=False)

k = Khoi("co-bida")  # đầu cơ ở gốc, thân dài về -z
k.ong("#e8c98a", [(0, 0, 0), (0, 0, -.75)], [.0065, .010], 7).ong(GO, [(0, 0, -.75), (0, 0, -1.45)], [.0105, .016], 7)
k.ong(DEN, [(0, 0, -1.0), (0, 0, -1.2)], .0165, 7).cau("#3fa0e0", 0, 0, .002, .0075, .0075, .006, 1)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("quan-bida")  # nhà trống 9 x 8 m, sàn cao 0,15 m
hop_nhe(k, "#c9b48e", 0, .06, 0, 9.4, .18, 8.4, day=True)
for i in range(-4, 5):
    k.hop("#b39c74", i * 1.0, .152, 0, .03, .008, 8.2)
for sx in (-1, 1):
    for sz in (-1, 1):
        k.tru("#8a4a26", sx * 4.3, 1.65, sz * 3.8, .11, .13, 3.1, 8)
k.hop("#e6d3a8", 0, 1.6, -3.9, 8.4, 2.9, .14).hop("#d9483b", 0, .55, -3.8, 8.4, .8, .1)
for s in (-1, 1):
    k.hop("#6e4626", 0, 3.2, s * 3.8, 9.2, .18, .18); k.hop("#6e4626", s * 4.3, 3.2, 0, .18, .18, 7.8)
    k.them([(-4.9, 3.15, s * 4.6), (4.9, 3.15, s * 4.6), (4.9, 4.5, 0), (-4.9, 4.5, 0)], [(0, 1, 2, 3)] if s > 0 else [(3, 2, 1, 0)], TON)
    k.them([(-4.9, 3.13, s * 4.6), (4.9, 3.13, s * 4.6), (4.9, 4.48, 0), (-4.9, 4.48, 0)], [(3, 2, 1, 0)] if s > 0 else [(0, 1, 2, 3)], "#7fa9b8")
    for i in range(-6, 7):
        k.ong("#356d86", [(i * .78, 3.19, s * 4.6), (i * .78, 4.53, 0)], .035, 4)
with k.o("mau"):
    hop_nhe(k, "#ffffff", 0, 3.35, 4.68, 5, .8, .12, day=True)
k.ong("#2a2a30", [(0, 4.4, 0), (0, 2.75, 0)], .015, 4).hop("#1f5f3a", 0, 2.72, 0, 1.9, .06, .5)
for x in (-.6, 0, .6):
    k.tien("#1f5f3a", [(2.42, .24), (2.6, .12), (2.72, .05)], 12) if x == 0 else k.tru("#1f5f3a", x, 2.55, 0, .07, .24, .26, 12)
    with k.o("sang"):
        k.cau("#ffe2a0", x, 2.42, 0, .13, .08, .13, 1)
hop_nhe(k, "#6e4626", 2.9, 1.6, -3.76, 1.5, 1.7, .08, day=True)  # kệ cơ
for i in range(6):
    k.ong("#e8c98a" if i % 2 else "#d9a35a", [(2.35 + i * .22, .85, -3.66), (2.35 + i * .22, 2.35, -3.7)], [.018, .009], 6)
hop_nhe(k, "#8a4a26", -3, .65, -3.2, 2.0, 1.0, .6, day=True)  # quầy nước
for i, c in enumerate(("#d9483b", "#ffb52e", "#3f9f6a", "#d9483b")):
    k.tru(c, -3.6 + i * .32, 1.27, -3.2, .045, .055, .24, 8)
for i, x in enumerate((-3.6, 3.7)):  # ghế đợi
    for z in (.4, 1.6):
        k.tru(("#d9483b", "#2f7fd6")[i], x, .47, z, .2, .17, .06, 10).ong("#8a8f96", [(x, .15, z), (x, .46, z)], .04, 6)
k.xong(dam=.25, tia=2, dat=False)
xuat("bida", 1.0)
