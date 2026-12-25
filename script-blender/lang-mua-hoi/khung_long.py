"""Thung Lũng Khủng Long: bạo chúa, ba sừng, cổ dài, thằn lằn bay, khủng long con, trứng,
cổng công viên, nhà trưng bày, bộ xương, dương xỉ cổ, hàng rào, hố khai quật và hoá thạch.

Chạy: python3 khung_long.py  rồi  python3 dong_goi.py
Con nào cũng nhìn về +z. Chân, hàm, cổ, cánh tách riêng để game cử động.
"""
from nhe import *

don_canh()
mac_dinh(tat="da-thu", trang="dat-nung", toi="da-thu", xanh_la="da-thu")
DA, DA2, KEM, DEN = "#6f8a4a", "#8a5a3a", "#e9dcb4", "#1b1b22"
GO, GO2, XUONG, DAT = "#7a4f2c", "#5c3a20", "#efe6cd", "#b98a58"


def mat(k, x, y, z, r, mau_mat="#ffc93a"):
    for s in (1, -1):
        k.cau(mau_mat, s * x, y, z, r, muc=2).cau(DEN, s * (x + r * .62), y, z + r * .35, r * .52, muc=1)


def van(k, c, diem, r=.2):
    """Vằn sẫm trên lưng: những đốm dẹt áp vào da."""
    for x, y, z in diem:
        k.cau(c, x, y, z, r, r * .35, r * .7, 1)


# ===== BẠO CHÚA: gốc ở hông, cao 3,1 m so với đất =====
B, B2 = "#7a5a3c", "#54402e"
k = Khoi("kl-bc-than")
k.nan([((0, 0, 0), (.95, 1.05, 1.35), 0, B), ((0, .5, 1.25), (.88, .95, 1.1), 0, B), ((0, 1.15, 2.05), (.62, .75, .8), 0, B), ((0, -.35, .6), (.72, .7, 1.2), 0, KEM),
       ((0, .1, -1.5), (.66, .7, 1.2), 0, B), ((0, .22, -2.8), (.42, .42, 1.2), 0, B), ((0, .4, -4.1), (.24, .24, 1.1), 0, B),
       ((0, 1.85, 2.75), (.6, .55, .75), 0, B), ((0, 1.78, 3.55), (.46, .4, .85), 0, B)], .1, 6, .3)
k.ong(B, [(0, .45, -4.8), (0, .62, -5.6), (0, .6, -6.2)], [.16, .09, .02], 7)
mat(k, .47, 2.2, 3.05, .13)
for s in (1, -1):
    k.cau(B2, s * .42, 2.38, 3.05, .17, .1, .32, 1).cau(DEN, s * .2, 2.0, 4.33, .06, muc=1)
    for i in range(7):  # răng hàm trên
        k.ong("#fff8e6", [(s * (.4 - i * .022), 1.5, 2.95 + i * .2), (s * (.38 - i * .022), 1.24, 2.97 + i * .2)], [.065, .008], 5)
    # tay ngắn
    k.ong(B, [(s * .66, .25, 1.9), (s * .84, -.15, 2.2), (s * .74, -.2, 2.62)], [.2, .14, .1], 7)
    for j in (-1, 1):
        k.ong("#2f2a26", [(s * .74 + j * .06, -.2, 2.62), (s * .74 + j * .09, -.34, 2.78)], [.045, .006], 4)
for i in range(13):
    z = 2.2 - i * .55
    y = 1.72 - i * .02 if i < 1 else np.interp(z, [-5, -3, -1.5, 0, 1.2, 2.2], [.62, .62, .78, 1.02, 1.4, 1.86])
    k.cau(B2, 0, y, z, .34 - i * .015, .1, .16, 1)
k.xong(dam=0, tia=8, dat=False)

k = Khoi("kl-bc-ham")  # hàm dưới, gốc ở khớp hàm (0; 1,55; 2,75)
k.nan([((0, -.12, .35), (.4, .2, .5), 0, B), ((0, -.14, 1.0), (.32, .15, .62), 0, B)], .06, 5, .15)
k.cau("#d86a6a", 0, .05, .85, .22, .06, .6, 2)
for s in (1, -1):
    for i in range(6):
        k.ong("#fff8e6", [(s * (.33 - i * .02), 0, .42 + i * .2), (s * (.32 - i * .02), .2, .42 + i * .2)], [.055, .008], 5)
k.xong(dam=0, tia=4, dat=False)

k = Khoi("kl-bc-chan")  # một chân, gốc ở hông, bàn chân ở y = -3,1
k.nan([((0, -.35, .05), (.42, .95, .62), 0, B), ((0, -1.25, .3), (.3, .6, .38), 0, B), ((0, -1.95, -.05), (.2, .62, .24), 0, B), ((0, -2.65, -.1), (.17, .5, .2), 0, B), ((0, -2.96, .16), (.34, .16, .42), 0, B2)], .07, 5, .2)
for j in (-1, 0, 1):
    k.ong(B2, [(j * .16, -2.96, .3), (j * .3, -3.0, .72)], [.12, .08], 6).ong("#efe6cd", [(j * .3, -2.99, .72), (j * .34, -3.08, .92)], [.07, .01], 5)
k.xong(dam=0, tia=5, dat=False)

# ===== BA SỪNG: thân ở độ cao thật, bốn chân tách riêng, khớp hông ở y = 1,25 =====
S, S2, SK = "#7f9a5a", "#5a7040", "#d9824a"
k = Khoi("kl-ba-sung")
k.nan([((0, 1.55, -.3), (.86, .78, 1.35), 0, S), ((0, 1.62, .75), (.76, .7, .8), 0, S), ((0, 1.3, -.1), (.7, .6, 1.2), 0, KEM), ((0, 1.5, -1.75), (.42, .42, .85), 0, S), ((0, 1.6, 1.75), (.52, .5, .62), 0, S), ((0, 1.4, 2.35), (.36, .34, .5), 0, S)], .08, 6, .28)
k.ong(S, [(0, 1.45, -2.35), (0, 1.15, -3.0), (0, 1.05, -3.5)], [.27, .14, .02], 8)
with k.tai(0, 1.95, 1.42, rx=-.42):  # diềm cổ
    k.cau(SK, 0, .3, 0, 1.12, .95, .13, 3).cau(KEM, 0, .24, .07, .82, .66, .1, 2)
    for i in range(11):
        a = -1.9 + i * .38
        k.ong(KEM, [(math.sin(a) * 1.05, .3 + math.cos(a) * .88, 0), (math.sin(a) * 1.3, .3 + math.cos(a) * 1.1, 0)], [.1, .015], 5)
for s in (1, -1):
    k.ong(XUONG, [(s * .27, 1.95, 1.95), (s * .4, 2.4, 2.4), (s * .42, 2.62, 3.05)], [.13, .09, .012], 8)
k.ong(XUONG, [(0, 1.7, 2.55), (0, 2.05, 2.86)], [.12, .015], 7).ong("#3a3430", [(0, 1.36, 2.65), (0, 1.22, 2.98)], [.2, .05], 7)
mat(k, .44, 1.72, 2.05, .09)
van(k, S2, [(s * x, y, z) for s in (1, -1) for x, y, z in ((.3, 2.27, -.8), (.36, 2.27, -.1), (.3, 2.3, .55), (.62, 1.98, -.45), (.62, 1.98, .3))], .2)
hop_nhe(k, "#c9304b", 0, 2.36, -.15, .95, .07, .95, day=True)
for s in (1, -1):
    hop_nhe(k, "#c9304b", s * .72, 2.06, -.15, .06, .62, .95, day=True, rz=s * .75).ong("#ffc93a", [(s * .92, 1.86, -.6), (s * .92, 1.86, .3)], .04, 4)
k.ong(GO, [(-.32, 2.42, .35), (-.2, 2.68, .4), (.2, 2.68, .4), (.32, 2.42, .35)], .05, 6)
k.xong(dam=.35, tia=8)
k = Khoi("kl-ba-sung-dui")
k.nan([((0, -.1, 0), (.34, .5, .4), 0, S), ((0, -.5, 0), (.25, .3, .28), 0, S)], .07, 4, .15)
k.xong(dam=0, tia=3, dat=False)
k = Khoi("kl-ba-sung-cang")
k.tien(S, [(-.75, .27), (-.6, .28), (-.3, .22), (.08, .24), (.12, 0)], 10)
for j in (-1, 0, 1):
    k.cau(KEM, j * .14, -.67, .23, .075, .08, .06, 1)
k.xong(dam=0, tia=2, dat=False)

# ===== CỔ DÀI: thân 9 m, khớp cổ ở (0; 4,3; 2,2) =====
C, C2 = "#5f8f9a", "#456f7a"
k = Khoi("kl-cd-than")
k.nan([((0, 3.5, 0), (1.5, 1.45, 2.2), 0, C), ((0, 3.9, 1.6), (1.1, 1.1, 1.1), 0, C), ((0, 3.1, .1), (1.25, 1.1, 1.9), 0, "#d8e0cf"), ((0, 3.5, -2.3), (.85, .85, 1.3), 0, C), ((0, 3.2, -3.7), (.5, .5, 1.3), 0, C),
       *[((s * .85, 2.0, z), (.52, 1.6, .58), 0, C) for s in (1, -1) for z in (-1.25, 1.35)], *[((s * .85, .55, z), (.44, .62, .48), 0, C) for s in (1, -1) for z in (-1.25, 1.35)]], .14, 6, .35)
k.ong(C, [(0, 3.1, -4.6), (0, 2.5, -6.0), (0, 2.1, -7.4), (0, 2.2, -8.6)], [.4, .24, .12, .02], 8)
for s in (1, -1):
    for z in (-1.25, 1.35):
        for j in (-1, 0, 1):
            k.cau(KEM, s * .85 + j * .22, .12, z + .42, .11, .12, .09, 1)
van(k, C2, [(s * x, y, z) for s in (1, -1) for x, y, z in ((.5, 4.86, -.9), (.55, 4.9, .1), (.5, 4.88, 1.0), (1.05, 4.45, -.4), (1.05, 4.5, .6), (.4, 4.25, -2.2))], .34)
k.xong(dam=.3, tia=9)
k = Khoi("kl-cd-co")
k.ong(C, [(0, -.3, -.5), (0, .6, .5), (0, 2.0, 1.35), (0, 3.6, 1.8), (0, 4.9, 2.1), (0, 5.5, 2.5)], [.92, .72, .5, .38, .33, .3], 12)
k.nan([((0, 5.62, 2.75), (.38, .36, .5), 0, C), ((0, 5.5, 3.3), (.3, .25, .42), 0, C)], .06, 5, .15)
mat(k, .33, 5.76, 2.9, .09, "#ffffff")
for s in (1, -1):
    k.cau(DEN, s * .12, 5.62, 3.66, .04, muc=1)
van(k, C2, [(0, 1.5, .55), (0, 2.6, 1.08), (0, 3.7, 1.42), (0, 4.6, 1.68)], .22)
k.xong(dam=0, tia=6, dat=False)

# ===== THẰN LẰN BAY: sải cánh 5 m =====
k = Khoi("kl-bay-than")
k.nan([((0, 0, 0), (.24, .24, .6), 0, "#b5603f"), ((0, .1, .65), (.15, .16, .35), 0, "#b5603f"), ((0, .22, 1.0), (.17, .17, .26), 0, "#b5603f")], .05, 5, .12)
k.ong(XUONG, [(0, .2, 1.2), (0, .12, 1.65), (0, .06, 2.05)], [.12, .06, .01], 6).ong("#ffb02e", [(0, .3, .95), (0, .52, .55), (0, .62, .2)], [.1, .07, .01], 6)
mat(k, .15, .28, 1.08, .05)
for s in (1, -1):
    k.ong("#8a4530", [(s * .12, -.1, -.5), (s * .16, -.14, -1.0)], [.07, .03], 5)
k.xong(dam=0, tia=4, dat=False)
k = Khoi("kl-bay-canh")  # cánh phải (+x), gốc ở vai
k.ong("#8a4530", [(0, 0, .3), (.8, .08, .5), (1.5, .04, .42), (2.6, 0, -.35)], [.08, .06, .045, .01], 6)
V = [(0, 0, .3), (.8, .07, .5), (1.5, .03, .42), (2.6, 0, -.35), (1.6, 0, -.28), (.8, 0, -.42), (0, 0, -.5)]
k.them(V, [(0, 1, 5, 6), (1, 2, 4, 5), (2, 3, 4)], "#e08a5a"); k.them(V, [(6, 5, 1, 0), (5, 4, 2, 1), (4, 3, 2)], "#c9744a")
k.xong(dam=0, tia=1, dat=False)

# ===== KHỦNG LONG CON và TRỨNG =====
k = Khoi("kl-con")
with k.o("mau"):
    k.nan([((0, .42, -.05), (.24, .24, .3), 0, "#ffffff"), ((0, .78, .16), (.26, .24, .27), 0, "#ffffff"), ((0, .7, .38), (.18, .13, .16), 0, "#ffffff"), ((0, .36, -.4), (.12, .12, .26), 0, "#ffffff"), *[((s * .15, .15, 0), (.1, .16, .13), 0, "#ffffff") for s in (1, -1)]], .035, 5, .1)
    k.ong("#ffffff", [(0, .33, -.6), (0, .42, -.85)], [.07, .01], 6)
    for s in (1, -1):
        k.ong("#ffffff", [(s * .2, .5, .16), (s * .27, .42, .3)], [.05, .03], 5)
k.cau(KEM, 0, .4, .12, .16, .19, .17, 2)
mat(k, .19, .86, .3, .075, "#ffffff")
for i in range(6):
    k.ong("#ffb02e", [(0, .98 - i * .115, .1 - i * .13), (0, 1.12 - i * .125, .03 - i * .14)], [.05, .006], 4)
k.xong(dam=.3, tia=4)
k = Khoi("kl-trung")
with k.o("mau"):
    k.tien("#ffffff", [(0, 0), (.04, .2), (.2, .32), (.42, .33), (.66, .23), (.8, .1), (.84, 0)], 14)
for i in range(11):
    a = i * 2.4; y = .15 + (i % 5) * .13; r = float(np.interp(y, [.04, .2, .42, .66, .8], [.2, .32, .33, .23, .1]))
    k.cau("#fff3d9", math.cos(a) * r, y, math.sin(a) * r, .055, .055, .055, 1)
k.xong(dam=.3, tia=3)
k = Khoi("kl-o")  # ổ rơm
k.vanh("#c9a14a", 0, .14, 0, .95, .2, canh=20, ngang=7).tru("#b08a3a", 0, .06, 0, .9, .95, .12, 18)
for i in range(26):
    a = i * 2.4; r = .75 + (i % 4) * .1
    k.ong("#e6c76a", [(math.cos(a) * r, .12, math.sin(a) * r), (math.cos(a + .5) * (r + .25), .3 + (i % 3) * .06, math.sin(a + .5) * (r + .25))], [.025, .012], 3)
k.xong(dam=.3, tia=2)

# ===== CÔNG VIÊN =====
k = Khoi("kl-cong")  # cổng rộng 12 m, bảng chữ ở y = 8,2 mặt +z
for s in (1, -1):
    x = s * 6.9
    for j in range(9):  # trụ xếp đá tảng
        t = 1 - j * .035
        k.hop(("#8d8578", "#978f80", "#7f7769")[j % 3], x + (rng.random() - .5) * .12, .38 + j * .74, (rng.random() - .5) * .12, 2.3 * t, .8, 2.1 * t, ry=(rng.random() - .5) * .3)
    for j in range(5):
        k.cau("#6f9a45", x + (rng.random() - .5) * 2, .5 + j * 1.3, 1.02, .42, .22, .12, 1)
    k.tru(GO, x, 7.6, 0, .32, .36, 3.4, 9)
    k.ong(XUONG, [(x - s * .6, 6.4, .7), (x - s * 1.7, 7.9, 1.5), (x - s * 1.5, 9.6, 1.3)], [.24, .17, .02], 8)
    k.tien("#4a3426", [(6.6, .1), (7.1, .34), (7.2, .3)], 9, tam=(x + s * .2, 1.25))
    with k.o("den"):
        k.cau("#ff9a2e", x + s * .2, 7.45, 1.25, .26, .44, .26, 2)
    for i in range(7):
        a = i * TAU / 7
        k.la("#4f8a3a", (x, 7.1, 0), (math.cos(a), .35, math.sin(a)), 1.7, .5, "#7fb04a", .5)
hop_nhe(k, GO2, 0, 9.35, 0, 15.6, .5, .6, day=True); hop_nhe(k, GO2, 0, 6.95, 0, 13.4, .4, .5, day=True)
hop_nhe(k, GO, 0, 8.15, 0, 9.2, 2.0, .35, day=True)
for i in range(5):
    k.cau("#d9b15a", -4.3 + i * 2.15, 9.05, .2, .09, muc=1).cau("#d9b15a", -4.3 + i * 2.15, 7.25, .2, .09, muc=1)
k.xong(dam=.3, tia=9)

k = Khoi("kl-nha")  # nhà trưng bày 15 x 11 m, mái vòm lá, mặt trước +z
hop_nhe(k, "#a89c86", 0, .25, 0, 15.6, .5, 11.6)
with k.o("tuong"):
    hop_nhe(k, "#ffffff", 0, 2.4, -.3, 14, 4.2, 9.6)
for i in range(6):
    x = -6.9 + i * 2.76
    k.tru(GO, x, 2.6, 5.0, .2, .24, 4.6, 9)
for s in (-1, 1):
    for i in range(3):
        o_kinh(k, s * (2.7 + i * 1.95), 2.5, 4.56, 1.6, 2.5, sang=.8)
hop_nhe(k, "#3a2a20", 0, 1.9, 4.55, 2.6, 3.0, .1); o_kinh(k, 0, 1.9, 4.62, 2.2, 2.7, sang=1)
for s in (-1, 1):
    for i in range(3):
        o_kinh(k, s * 7.03, 2.5, -3.2 + i * 2.9, 1.8, 2.3, ry=s * math.pi / 2, sang=.7)
a = np.linspace(0, math.pi, 13)
VV, FF, n = [], [], 13
for zi, z in enumerate((-6.2, -3, 0, 3, 6.4)):
    for q in a:
        VV.append((math.cos(q) * 8.3, 4.4 + math.sin(q) * 3.6, z))
for i in range(4):
    for j in range(n - 1):
        FF.append([i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1])
k.them(VV, FF, np.array([mau("#b98f4a") * (.85 + .3 * (t % 2)) for _ in range(5) for t in range(n)]))
k.them(VV, [f[::-1] for f in FF], "#6f5226")
for z, d in ((-5.1, -1), (4.5, 1)):  # hồi nhà
    V = [(math.cos(q) * 8.0, 4.4 + math.sin(q) * 3.35, z) for q in a]
    k.them(V, [list(range(13)) if d > 0 else list(range(13))[::-1]], "#d8c79a")
for z in (-6.2, 6.4):
    k.ong(GO2, [(math.cos(q) * 8.3, 4.4 + math.sin(q) * 3.6, z) for q in a], .16, 6)
k.xong(dam=.35, tia=10)

k = Khoi("kl-xuong")  # bộ xương bạo chúa trên bệ, dài 8 m
k.tru("#8d8578", 0, .3, 0, 2.6, 2.8, .6, 24)
song = [(0, 3.2, -4.2), (0, 3.0, -3), (0, 3.1, -1.6), (0, 3.4, 0), (0, 3.9, 1.3), (0, 4.8, 2.1), (0, 5.2, 2.5)]
k.ong(XUONG, song, [.05, .1, .15, .19, .17, .14, .12], 7)
P = np.array(song)
for t in np.linspace(0, 1, 22):
    p = [float(np.interp(t, np.linspace(0, 1, 7), P[:, i])) for i in range(3)]
    k.ong(XUONG, [tuple(p), (0, p[1] + .34, p[2] - .1)], [.09, .03], 5)
for i in range(7):
    z, y, r = -.5 + i * .33, 3.35 + i * .1, .62 + math.sin(i / 6 * math.pi) * .3
    for s in (1, -1):
        k.ong(XUONG, [(0, y, z), (s * r, y - .3, z + .05), (s * r * .9, y - 1.0, z + .15), (s * .15, y - 1.4, z + .3)], [.07, .06, .05, .03], 5)
for s in (1, -1):
    k.ong(XUONG, [(s * .2, 3.3, -.5), (s * .6, 2.3, .1), (s * .55, 1.3, -.5), (s * .6, .7, -.2), (s * .65, .65, .5)], [.17, .13, .12, .1, .05], 7)
    k.ong(XUONG, [(s * .5, 3.4, 1.4), (s * .65, 2.9, 1.8), (s * .5, 2.8, 2.2)], [.07, .05, .02], 5)
k.nan([((0, 5.35, 2.75), (.42, .38, .5), 0, XUONG), ((0, 5.25, 3.4), (.3, .25, .62), 0, XUONG)], .06, 5, .15)
k.nan([((0, 4.72, 3.1), (.27, .1, .75), 0, XUONG)], .06, 4, .1)
for s in (1, -1):
    k.cau(DEN, s * .36, 5.45, 2.95, .13, .15, .17, 1)
    for i in range(6):
        k.ong("#fff8e6", [(s * .24, 5.05, 3.0 + i * .16), (s * .23, 4.85, 3.0 + i * .16)], [.045, .005], 4)
k.ong("#4a4a4f", [(0, .5, -.1), (0, 3.3, -.1)], .06, 6)
k.xong(dam=.3, tia=6)

k = Khoi("kl-duong-xi")  # dương xỉ thân gỗ
k.ong("#5a4030", [(0, 0, 0), (.1, 1.5, .05), (.05, 3.4, 0)], [.26, .2, .17], 8)
for i in range(9):
    k.vanh("#6f5040", .07, .4 + i * .34, .03, .2, .035, canh=8, ngang=3)
for i in range(13):
    a = i * 2.4; l = 1.0 if i < 8 else .7
    h = np.array((math.cos(a), .55 if i < 8 else 1.1, math.sin(a)))
    k.la("#3f7f3a", (.05, 3.35, 0), tuple(h), 2.7 * l, .62, "#7fb04a", .55, dot=4)
k.xong(dam=.3, tia=2)
k = Khoi("kl-bui")  # bụi dương xỉ thấp
for i in range(9):
    a = i * 2.4
    k.la("#47873c", (0, .05, 0), (math.cos(a), .9, math.sin(a)), 1.25, .34, "#8fbf55", .5, dot=3)
k.xong(dam=.2, tia=1)
k = Khoi("kl-rao")  # rào khổng lồ, dài 6 m, cao 3,4 m
k.tru(GO2, -3, 1.9, 0, .2, .26, 3.8, 8); k.cau("#d9483b", -3, 3.9, 0, .14, muc=1)
for i in range(5):
    k.ong("#8f959c", [(-3, .5 + i * .7, 0), (0, .46 + i * .7, 0), (3, .5 + i * .7, 0)], .035, 4)
k.xong(dam=.2, tia=1)
k = Khoi("kl-leu")  # lều bạt của đội khai quật
for x in (-2, 2):
    for z in (-1.5, 1.5):
        k.tru(GO, x, 1.25, z, .06, .07, 2.5, 6)
with k.o("mau"):
    V = [(-2.4, 2.4, -1.9), (2.4, 2.4, -1.9), (2.4, 2.4, 1.9), (-2.4, 2.4, 1.9), (-1.6, 3.3, 0), (1.6, 3.3, 0)]
    F = [(3, 2, 5, 4), (1, 0, 4, 5), (0, 3, 4), (2, 1, 5)]
    k.them(V, F, "#ffffff"); k.them(V, [f[::-1] for f in F], "#c9c0b0")
hop_nhe(k, GO, 0, .8, 0, 2.4, .1, 1.1, day=True)
for x in (-1, 1):
    hop_nhe(k, GO2, x, .38, 0, .12, .76, .9)
k.cau(XUONG, -.5, .98, .1, .2, .16, .3, 2).ong(XUONG, [(.3, .92, -.2), (.9, .92, .2)], .06, 6)
k.xong(dam=.3, tia=3)

k = Khoi("kl-o-dat")  # một ô đất của hố khai quật, 1 x 1 m, mặt ở y = 0
hop_nhe(k, DAT, 0, -.2, 0, .96, .4, .96, tren=(.96, .96))
for i in range(5):
    k.cau("#8f6a40", -.35 + rng.random() * .7, .0, -.35 + rng.random() * .7, .05, .025, .05, 1)
k.xong(dam=0, tia=1, dat=False)
k = Khoi("kl-manh-so")  # mảnh hoá thạch: sọ
k.nan([((0, .16, .02), (.3, .2, .26), 0, XUONG), ((0, .12, .28), (.2, .12, .2), 0, XUONG)], .05, 4, .1)
for s in (1, -1):
    k.cau(DEN, s * .17, .25, .12, .08, muc=1).ong(XUONG, [(s * .16, .28, -.05), (s * .24, .46, .12)], [.06, .01], 5)
k.xong(dam=0, tia=2, dat=False)
k = Khoi("kl-manh-xuong")
k.ong(XUONG, [(0, .1, -.3), (0, .12, .3)], .075, 7)
for s in (1, -1):
    for x in (1, -1):
        k.cau(XUONG, x * .08, .11, s * .33, .1, muc=1)
k.xong(dam=0, tia=1, dat=False)
k = Khoi("kl-manh-suon")
k.ong(XUONG, [(0, .1, -.42), (0, .1, .42)], .06, 6)
for i in range(4):
    z = -.3 + i * .2
    for s in (1, -1):
        k.ong(XUONG, [(0, .1, z), (s * .25, .2, z), (s * .4, .05, z + .05)], [.045, .04, .015], 5)
k.xong(dam=0, tia=2, dat=False)
k = Khoi("kl-manh-oc")
for i in range(26):
    a = i * .5; r = .38 * (1 - i / 28)
    k.cau("#d9b98a" if i % 2 else "#b98f5f", math.cos(a) * r, .1, math.sin(a) * r, .12 * (1 - i / 34), muc=1)
k.xong(dam=0, tia=2, dat=False)
k = Khoi("kl-khuc-go")  # khúc gỗ chắn đường, nằm ngang
k.ong("#6b4a30", [(-1.25, .38, 0), (0, .4, .05), (1.25, .36, 0)], [.36, .38, .34], 10)
for s in (1, -1):
    k.vanh("#d9b98a", s * 1.27, .37, 0, .16, .05, rz=math.pi / 2, canh=10, ngang=4)
k.ong("#6b4a30", [(.4, .6, .1), (.6, 1.05, .3)], [.11, .06], 6).cau("#6fa04a", -.5, .74, .05, .3, .08, .22, 1)
k.xong(dam=.3, tia=2)
k = Khoi("kl-tang-da")
k.nan([((0, .4, 0), (.85, .6, .7), 0, "#8d8578"), ((.5, .3, .3), (.5, .4, .45), 0, "#7d7568"), ((-.4, .65, -.1), (.45, .4, .4), 0, "#9a9284")], .12, 3, .15)
k.cau("#6fa04a", -.3, 1.0, -.1, .35, .09, .3, 1)
k.xong(dam=.3, tia=3)
k = Khoi("kl-thit")  # miếng thịt có xương
k.cau("#b5402f", 0, .75, 0, .36, .32, .46, 2).cau("#e9a08a", 0, .75, .3, .24, .22, .2, 2)
k.ong(XUONG, [(0, .75, .3), (0, .75, .85)], .07, 6)
for s in (1, -1):
    k.cau(XUONG, s * .08, .75, .9, .1, muc=1)
k.xong(dam=0, tia=1, dat=False)
k = Khoi("kl-tia-chop")  # vệt tăng tốc
with k.o("den"):
    V = [(-.1, 1.5, 0), (.5, 1.5, 0), (.15, .95, 0), (.45, .95, 0), (-.3, .05, 0), (0, .7, 0), (-.35, .7, 0)]
    for f in ([0, 5, 1], [1, 5, 2], [6, 5, 0], [5, 3, 2], [5, 4, 3]):
        k.them(V, [f], "#ffd23f"); k.them(V, [f[::-1]], "#ffd23f")
k.xong(dam=0, tia=1, dat=False)
xuat("khung-long", 12)
