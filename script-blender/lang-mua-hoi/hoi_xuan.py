"""Bãi Hội Xuân: cây đu tre, bàn đu, cột treo giải, sới vật, cặp cà kheo, cờ hội đuôi nheo.

Chạy: python3 hoi_xuan.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", be="go-tron", vang="vai", do="vai", xanh_la="la-xanh")
TRE, TRE2, DAY, DO, VANG, KEM = "#b9b04e", "#8f9a3f", "#e6cf9a", "#d8322c", "#ffc93a", "#fff3d9"
MAU5 = ("#d8322c", "#ffc93a", "#3f9f5a", "#2f8fd6", "#fff3d9")


def cay_tre(k, a, b, r=.085, dot=7):
    """Cây tre có đốt nối từ a tới b."""
    a, b = np.array(a, float), np.array(b, float)
    k.ong(TRE, [tuple(a), tuple(b)], [r, r * .8], 8)
    for i in range(1, dot):
        p, q = a + (b - a) * (i / dot - .004), a + (b - a) * (i / dot + .004)
        k.ong(TRE2, [tuple(p), tuple(q)], r * 1.18, 8)


k = Khoi("du-tien")  # trục đu dọc x ở y = 6,4
for s in (-1, 1):
    cay_tre(k, (s * 1.9, 0, -2.1), (s * 1.35, 6.9, .25)); cay_tre(k, (s * 1.9, 0, 2.1), (s * 1.35, 6.9, -.25)); cay_tre(k, (s * 3.3, 0, 0), (s * 1.3, 6.7, 0), .07)
    k.vanh(DAY, s * 1.42, 6.45, 0, .16, .05, rx=.3, canh=12, ngang=5).vanh(DAY, s * 1.42, 6.32, 0, .16, .05, rx=-.3, canh=12, ngang=5)
    cay_tre(k, (s * 1.72, 2.0, -1.45), (s * 1.72, 2.0, 1.45), .055, 4)
    # lá ngọn tre và dải lụa
    for i in range(6):
        a = i * TAU / 6
        V = [(s * 1.32, 6.9, 0), (s * 1.32 + math.cos(a) * .5, 7.5, math.sin(a) * .5), (s * 1.32 + math.cos(a + .3) * .7, 7.25, math.sin(a + .3) * .7)]
        k.them(V, [(0, 1, 2)], "#5f9f3f"); k.them(V, [(2, 1, 0)], "#5f9f3f")
cay_tre(k, (-1.75, 6.4, 0), (1.75, 6.4, 0), .1, 5)
for i in range(9):
    x = -1.2 + i * .3
    V = [(x - .13, 6.32, .02), (x + .13, 6.32, .02), (x, 5.95, .02)]
    k.them(V, [(0, 2, 1)], MAU5[i % 5]); k.them(V, [(0, 1, 2)], MAU5[i % 5])
k.xong(dam=.2, tia=2)

k = Khoi("du-ban")  # gốc ở trục đu, bàn đứng ở y = -5,4
for s in (-1, 1):
    cay_tre(k, (s * .5, .1, 0), (s * .5, -5.45, 0), .055, 7)
    k.vanh(DAY, s * .5, 0, 0, .13, .035, rx=math.pi / 2, canh=10, ngang=4)
hop_nhe(k, "#c98f4e", 0, -5.42, 0, 1.35, .09, .4, day=True)
cay_tre(k, (-.62, -5.5, 0), (.62, -5.5, 0), .05, 3)
k.xong(dam=0, tia=2, dat=False)

k = Khoi("cot-giai")  # cột treo giải, tay treo chìa về -z
cay_tre(k, (0, 0, 0), (0, 8.6, 0), .1, 9)
for y, l in ((3.6, 1.5), (5.2, 1.0), (7.0, .8)):
    cay_tre(k, (0, y + .2, 0), (0, y + .35, -l), .04, 3)
k.cau(DO, 0, 8.7, 0, .18)
k.xong(dam=.2, tia=2)

k = Khoi("tui-giai")  # túi giải lụa đỏ, treo ở gốc
k.ong(DAY, [(0, 0, 0), (0, -.25, 0)], .015, 4); k.cau(DO, 0, -.45, 0, .2, .24, .2, 2).vanh(VANG, 0, -.27, 0, .09, .03, canh=10, ngang=4)
for s in (-1, 1):
    V = [(s * .02, -.68, 0), (s * .14, -1.1, 0), (s * .02, -1.1, 0)]
    k.them(V, [(0, 1, 2)], VANG); k.them(V, [(2, 1, 0)], VANG)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("soi-vat")  # sới đất nện tròn bán kính 4,4
k.tru("#c9965a", 0, .06, 0, 4.3, 4.6, .12, 36); k.vanh(KEM, 0, .125, 0, 3.7, .05, canh=40, ngang=4)
k.tru("#b9854a", 0, .122, 0, 1.0, 1.0, .01, 20)
for i in range(10):
    a = (i + .5) * TAU / 10; x, z = math.cos(a) * 5.1, math.sin(a) * 5.1
    if x < -4 or (abs(z) > 4.5 and z > 0):  # chừa lối vào và phía máy quay
        continue
    k.ong(DO, [(x, 0, z), (x, 2.4, z)], .04, 5)
    V = [(x, 2.35, z), (x + math.cos(a + 1.5) * .8, 2.05, z + math.sin(a + 1.5) * .8), (x, 1.75, z)]
    k.them(V, [(0, 1, 2)], MAU5[i % 5]); k.them(V, [(2, 1, 0)], MAU5[i % 5])
k.xong(dam=.15, tia=2)

k = Khoi("trong-hoi")  # trống cái trên giá
with k.tai(0, 1.15, 0, rx=math.pi / 2 - .35):
    k.tru(DO, 0, 0, 0, .55, .55, .5, 20).tru(DO, 0, .35, 0, .5, .56, .2, 20).tru(DO, 0, -.35, 0, .56, .5, .2, 20)
    for s in (-1, 1):
        k.tru(KEM, 0, s * .46, 0, .5, .5, .03, 20).vanh(VANG, 0, s * .44, 0, .51, .03, canh=22, ngang=4)
for s in (-1, 1):
    k.ong("#7a3f22", [(s * .7, 0, .45), (s * .62, 1.2, 0), (s * .7, 0, -.45)], .06, 6)
k.xong(dam=.25, tia=2)

k = Khoi("ca-kheo")  # một cây cà kheo, bậc đứng ở y = 1,1
cay_tre(k, (0, 0, 0), (0, 2.5, 0), .04, 6); hop_nhe(k, "#c98f4e", 0, 1.06, .1, .11, .08, .26, day=True); k.ong(DAY, [(0, .98, 0), (0, 1.14, 0)], .06, 6)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("cong-dua")  # cổng tre xuất phát và đích, rộng 7,4 m
for s in (-1, 1):
    cay_tre(k, (s * 3.7, 0, 0), (s * 3.7, 4.2, 0), .09, 6)
cay_tre(k, (-3.9, 3.9, 0), (3.9, 3.9, 0), .07, 6)
for i in range(12):
    x = -3.4 + i * .62
    V = [(x - .24, 3.85, 0), (x + .24, 3.85, 0), (x, 3.2, 0)]
    k.them(V, [(0, 2, 1)], MAU5[i % 5]); k.them(V, [(0, 1, 2)], MAU5[i % 5])
k.xong(dam=.2, tia=2)
xuat("hoi-xuan", 12)
