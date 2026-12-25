"""Quán Bida Cô Ba: bàn bida (mặt nỉ ở y = 0,8), cây cơ, nhà mái tôn trống bốn phía có đèn treo, kệ cơ.

Chạy: python3 bida.py  rồi  python3 dong_goi.py
"""
from nhe import *
from mat_sau import cua_sau, ong_sau, so_sau

don_canh()
mac_dinh(nau="go-tron", xanh_la="vai", trang="voi", xam="be-tong", be="voi")
GO, GO2, NI, NI2, DEN, KEM, TON = "#6d3f28", "#4a2a1c", "#2f6b50", "#29604a", "#141416", "#ddd0ae", "#56788a"

D, R = 1.27, .635

k = Khoi("ban-bida")
with k.chat("vai"):
    k.hop(NI, 0, .775, 0, D * 2 + .1, .05, R * 2 + .1, vat=.004)
    # Băng nỉ và khung gỗ chừa sáu lỗ; mặt băng vát vào trong.
    def bang(x, z, L, ry):
        with k.tai(x, 0, z, ry=ry):
            h = L / 2
            V = [(-h, .8, .035), (h, .8, .035), (h, .853, .035), (-h, .853, .035), (-h + .05, .8, -.02), (h - .05, .8, -.02), (h - .045, .832, -.036), (-h + .045, .832, -.036), (h - .02, .852, -.01), (-h + .02, .852, -.01)]
            k.them(V, [[5, 4, 7, 6], [6, 7, 9, 8], [8, 9, 3, 2], [4, 0, 3, 9], [4, 9, 7], [1, 5, 8, 2], [5, 6, 8]], NI2)
    for q in (-1, 1):
        bang(q * D / 2, R + .035, D - .17, 0); bang(q * D / 2, -R - .035, D - .17, math.pi)
        bang(q * (D + .035), 0, R * 2 - .17, q * math.pi / 2)
with k.chat("go-tron"):
    for s in (-1, 1):
        for q in (-1, 1):
            k.hop(GO, q * (D / 2), .8, s * (R + .125), D - .15, .11, .115, vat=.014)
        k.hop(GO, s * (D + .125), .8, 0, .115, .11, R * 2 - .12, vat=.014)
    k.hop(GO, 0, .64, 0, D * 2 + .12, .2, R * 2 + .12, vat=.01)  # thân bàn, gờ chỉ
    for y, a in ((.735, .17), (.545, .15)):
        k.hop(GO2, 0, y, 0, D * 2 + a, .03, R * 2 + a, vat=.01)
    for sx in (-1, 1):
        for sz in (-1, 1):  # chân tiện
            k.hop(GO2, sx * 1.02, .47, sz * .45, .19, .14, .19, vat=.012)
            k.tien(GO2, [(.05, .05), (.07, .065), (.09, .05), (.11, .055), (.2, .075), (.31, .09), (.35, .075), (.36, .088), (.38, .088), (.4, .07), (.41, .07)], 16, tam=(sx * 1.02, sz * .45))
        k.hop(GO2, sx * 1.02, .44, 0, .06, .08, .8)
with k.chat("dong"):
    for sx in (-1, 1):
        for sz in (-1, 1):
            k.tien("#9a7a42", [(.01, .07), (.02, .078), (.045, .07), (.055, .05)], 14, tam=(sx * 1.02, sz * .45))
for x, z in ((-D - .015, -R - .015), (D + .015, -R - .015), (-D - .015, R + .015), (D + .015, R + .015), (0, -R - .04), (0, R + .04)):
    with k.chat("cao-su"):
        k.tru(DEN, x, .8, z, .062, .062, .008, 16)
    a0 = math.atan2(z, x) if x else math.copysign(math.pi / 2, z)
    with k.chat("dong"):  # ốp góc ôm miệng lỗ
        A = np.linspace(a0 - 1.75, a0 + 1.75, 15) if x else np.linspace(a0 - 1.45, a0 + 1.45, 13)
        V = [(x + math.cos(a) * r, y, z + math.sin(a) * r) for a in A for r, y in ((.064, .79), (.064, .856), (.07, .862), (.112, .862), (.118, .855), (.118, .76))]
        k.them(V, [[i * 6 + j, i * 6 + j + 1, i * 6 + j + 7, i * 6 + j + 6] for i in range(len(A) - 1) for j in range(5)], "#9a7a42")
    with k.chat("da"):  # túi da
        k.tien("#3d2a1e", [(.63, .03), (.65, .06), (.72, .075), (.79, .072)], 12, tam=(x * 1.02, z * 1.03))
with k.chat("ngoc"), k.chi("gan"):  # chấm xà cừ hình thoi
    for q in (-1, 1):
        for i in range(1, 4):
            for s in (-1, 1):
                k.hop(KEM, q * D * i / 4, .8555, s * (R + .125), .02, .002, .02, ry=.785, vat=.0005)
        for i in (-1, 0, 1):
            k.hop(KEM, q * (D + .125), .8555, i * R / 2, .02, .002, .02, ry=.785, vat=.0005)
with k.chat("son"), k.chi("gan"):
    k.tru("#d8d5c8", D / 2, .8008, 0, .007, .007, .001, 8)
    k.hop("#c9c8ba", -D / 2, .8004, 0, .003, .0008, R * 2 - .02, vat=.0002)
k.xong(dam=.2, tia=2, dat=False)

k = Khoi("co-bida")  # đầu cơ ở gốc, thân dài về -z
def khuc(c, ds, chat, n=10):
    with k.chat(chat), k.tai(rx=math.pi / 2):
        k.tien(c, ds, n, dau=True)
khuc("#4a7a94", [(0, .0063), (.004, .0058), (.007, .003), (.0075, 0)], "son")
khuc("#d8d0b8", [(-.024, .0066), (0, .0064)], "son")
khuc("#c7a46c", [(-.75, .0103), (-.4, .0078), (-.024, .0066)], "go-tron")
khuc("#a5a9aa", [(-.756, .0107), (-.744, .0107)], "son")
khuc("#5a3222", [(-1.0, .0128), (-.756, .0106)], "go-tron")
khuc("#26262a", [(-1.27, .0149), (-1.0, .0129)], "son")
khuc("#5a3222", [(-1.435, .0160), (-1.27, .0149)], "go-tron")
khuc("#1b1b1d", [(-1.457, .012), (-1.45, .0155), (-1.435, .0161)], "son")
with k.chat("son"), k.chi("gan"):  # cánh khảm ở chuôi
    for i in range(4):
        a = i * TAU / 4; u = np.array((math.cos(a), math.sin(a), 0)); v = np.array((-math.sin(a), math.cos(a), 0))
        q = [u * .0136 + v * .004 + (0, 0, -.99), u * .0114 + (0, 0, -.8), u * .0136 - v * .004 + (0, 0, -.99)]
        k.them(q, [[0, 1, 2]] if np.cross(q[1] - q[0], q[2] - q[0]) @ u > 0 else [[2, 1, 0]], "#d6c69a")
k.xong(dam=0, tia=1, dat=False)

k = Khoi("quan-bida")  # nhà trống 9 x 8 m, sàn cao 0,15 m
with k.chat("gach-bong"):
    k.hop("#c9bfa8", 0, .06, 0, 9.4, .18, 8.4, vat=.01)
with k.chat("go-tron"):
    for sx in (-1, 1):
        for z in (-3.8, 0, 3.8):
            k.hop("#6d4a32", sx * 4.3, 1.68, z, .17, 3.05, .17, vat=.012)
            k.hop("#6d4a32", sx * 4.05, 2.9, z, .75, .08, .08, rz=sx * .8)
    for z in (-3.8, 0, 3.8):  # vì kèo
        k.hop("#6d4a32", 0, 3.2, z, 9.0, .16, .12)
        if z == 0:
            k.hop("#6d4a32", 0, 3.78, z, .12, 1.1, .1)
    for s in (-1, 1):
        k.hop("#6d4a32", s * 4.3, 3.2, 0, .14, .16, 7.8)
        for x in (-4.4, -1.5, 1.5, 4.4):
            k.hop("#76553a", x, 3.79, s * 2.3, .08, .12, 4.75, rx=s * math.atan2(1.35, 4.6))
        for t in (.12, .4, .68, .94):
            k.hop("#76553a", 0, 3.12 + 1.35 * t, s * 4.6 * (1 - t), 9.6, .05, .06, rx=s * .285)
with k.chat("voi"):  # vách sau vôi vàng, chân sơn ve
    k.hop("#d3bd8a", 0, 1.98, -3.9, 8.4, 2.5, .14, vat=.008)
    k.hop("#5f8a80", 0, .47, -3.9, 8.42, .72, .16, vat=.008)
    for s in (-1, 1):
        k.them([(s * 4.4, 3.2, 3.9 * d) for d in (-1, 1)] + [(s * 4.4, 4.3, 0)], [[1, 0, 2]] if s > 0 else [[0, 1, 2]], "#d3bd8a"); k.them([(s * 4.39, 3.2, 3.9 * d) for d in (-1, 1)] + [(s * 4.39, 4.3, 0)], [[0, 1, 2]] if s > 0 else [[1, 0, 2]], "#b5a276")
with k.chat("ton", huong="z"):  # tôn sóng
    g = math.atan2(1.35, 4.6)
    for s in (-1, 1):
        for i in range(10):
            k.hop(TON, -4.41 + i * .98, 3.84 + .004 * (i % 2), s * 2.31, .99, .02, 4.82, rx=s * g, vat=.003, lech=.06)
    k.hop("#4a6675", 0, 4.52, .11, 9.8, .02, .26, rx=g, vat=.003).hop("#4a6675", 0, 4.52, -.11, 9.8, .02, .26, rx=-g, vat=.003)
with k.o("mau"), k.chat("son"):
    k.hop("#ffffff", 0, 3.35, 4.68, 5, .8, .12, vat=.01)
with k.chat("son"):
    for y in (2.95, 3.75):
        k.hop("#8d9295", 0, y, 4.69, 5.06, .04, .15, vat=.006)
    for x in (-1.8, 1.8):
        k.hop("#54595c", x, 3.3, 4.5, .05, .06, .3)
    # đèn thả trên bàn: thanh treo, ba chao
    for x in (-.8, .8):
        k.ong("#2a2a2d", [(x, 3.2, 0), (x, 2.74, 0)], .01, 4)
    k.ong("#2a2a2d", [(-.9, 2.74, 0), (.9, 2.74, 0)], .018, 6)
    for x in (-.6, 0, .6):
        k.tien("#2b4a3a", [(2.42, .235), (2.425, .24), (2.5, .2), (2.62, .1), (2.68, .04), (2.74, .03)], 16, tam=(x, 0), dau=False)
        k.tien("#d8d2ba", [(2.67, .02), (2.61, .09), (2.49, .19), (2.422, .23)], 16, tam=(x, 0), dau=False)
        with k.o("sang"), k.chat("kinh"):
            k.cau("#f0d59a", x, 2.5, 0, .06, muc=1)
with k.chat("go-tron"):  # kệ cơ, bảng ghi điểm có con tính
    k.hop("#573b28", 2.9, 1.6, -3.79, 1.5, 1.7, .05, vat=.008)
    k.hop("#6d4a32", 2.9, .86, -3.68, 1.5, .05, .22, vat=.006).hop("#6d4a32", 2.9, 2.2, -3.72, 1.5, .05, .12, vat=.006)
    for i in range(6):
        k.ong("#c7a46c" if i % 2 else "#a57c48", [(2.35 + i * .22, .89, -3.66), (2.35 + i * .22, 1.5, -3.68), (2.35 + i * .22, 2.33, -3.7)], [.016, .012, .007], 7)
    k.hop("#573b28", 0, 1.9, -3.8, 1.5, .5, .05, vat=.008)
    for y in (1.8, 2.0):
        k.ong("#a9aeb2", [(-.68, y, -3.75), (.68, y, -3.75)], .005, 4)
        with k.chi("gan"):
            for i in range(20):
                k.cau(("#c9b88a", "#8f2f28")[i // 5 % 2], -.62 + i * .05 + .25 * (i > 11), y, -3.75, .022, muc=1)
    # quầy nước ván ghép
    for i in range(8):
        k.hop(("#76553a", "#80603f")[i % 2], -3.875 + i * .25, .63, -2.92, .245, .95, .03, vat=.004, lech=.06)
    for s in (-1, 1):
        k.hop("#76553a", -3 + s * .99, .63, -3.2, .03, .95, .56)
    k.hop("#573b28", -3, 1.13, -3.2, 2.1, .05, .7, vat=.01)
with k.chat("men"):  # chai nước ngọt, bia
    for i, c in enumerate(("#6d2f22", "#3f6a45", "#b5702c", "#3f6a45", "#6d2f22", "#4a3018", "#3f6a45")):
        k.tien(c, [(1.155, .03), (1.165, .034), (1.29, .034), (1.34, .015), (1.41, .013), (1.415, .016), (1.425, .015), (1.426, 0)], 8, tam=(-3.75 + i * .14, -3.25 + .05 * (i % 2)))
with k.chat("nhua"):  # ghế đẩu nhựa thành từng bộ
    for i, x in enumerate((-3.6, 3.7)):
        for z in (.4, 1.6):
            c = ("#8f3a32", "#365d7d")[i]
            k.hop(c, x, .56, z, .3, .03, .3, vat=.012)
            for a in (-1, 1):
                for b in (-1, 1):
                    k.ong(c, [(x + a * .12, .55, z + b * .12), (x + a * .165, .15, z + b * .165)], [.026, .02], 4)
                k.hop(c, x + a * .145, .3, z, .015, .035, .29, vat=.004).hop(c, x, .3, z + a * .145, .29, .035, .015, vat=.004)
k.mau_san = {"mau": "#2b4a3a"}
# lưng nhà
for x in (-2.4, 2.4):
    so_sau(k, x, 2.0, -3.97, 1.2, .95, "van", c="#6d4a32")
k.xong(dam=.25, tia=2, dat=False)

xuat("bida", 1.0)
