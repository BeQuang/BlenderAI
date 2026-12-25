"""Kinh Thành: tường thành, Ngọ Môn, điện Thái Hoà, Kỳ Đài, đỉnh đồng, nhà bát giác, ngựa, bia và cung tên.

Chạy: python3 kinh_thanh.py  rồi  python3 dong_goi.py
"""
from con_vat import *

don_canh()
mac_dinh(nau="go-tron", be="dat-nung", xam="da", vang="vang", do="go-tron")
GACH, GACH2, DA, DA2, SON, SON2, VANG, NGOI, NGOI_X, DONG, GO, GO2, TRANG = "#a8553c", "#8c4431", "#cfc6b4", "#aba291", "#b3261e", "#7c1a16", "#f0b429", "#e8a21c", "#2f7f5f", "#6f7f5c", "#9a6a3e", "#5f3b22", "#f6f0e2"


def hai_mat(k, V, c):
    """Một miếng mỏng nhìn được cả hai mặt."""
    f = list(range(len(V)))
    k.them(V, [f], c).them(V, [f[::-1]], c)


def cong_min(P, n=5):
    """Đường cong trơn đi qua các điểm (Catmull-Rom), n đoạn giữa hai điểm."""
    P = np.asarray(P, float)
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    ra = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        for t in np.linspace(0, 1, n, endpoint=False):
            ra.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(ra + [P[-1]])


def buoc_day(k, c, diem, r, vong, day=.008, canh=9):
    """Dây quấn nhiều vòng sát nhau; diem: (đầu, cuối) của đoạn quấn."""
    a, b = (np.asarray(p, float) for p in diem)
    d = (b - a) / np.linalg.norm(b - a)
    u = np.cross(d, (1, 0, 0) if abs(d[0]) < .8 else (0, 0, 1)); u /= np.linalg.norm(u)
    w = np.cross(d, u)
    t = np.linspace(0, 1, vong * canh + 1)
    k.ong(c, [a + (b - a) * q + (u * math.cos(q * vong * TAU) + w * math.sin(q * vong * TAU)) * r for q in t], day, 5)


k = Khoi("tuong-thanh")  # một đoạn tường dài 8 m theo x, cao 4 m, dày 1,8 m
hop_nhe(k, DA2, 0, .3, 0, 8, .6, 2.2)
hop_nhe(k, GACH, 0, 1.9, 0, 8, 2.8, 1.8)
for i in range(3):  # đường mạch gạch
    for s in (-1, 1):
        hop_nhe(k, GACH2, 0, 1.0 + i * .8, s * .91, 8, .07, .03)
hop_nhe(k, DA, 0, 3.36, 0, 8, .16, 2)
for i in range(4):
    for s in (-1, 1):
        hop_nhe(k, GACH, -3 + i * 2, 3.74, s * .75, 1.2, .6, .3)
nhe_xong(k, dam=.45, tia=6)

k = Khoi("vong-canh")  # chòi góc thành 5,4 m
hop_nhe(k, DA2, 0, .3, 0, 5.8, .6, 5.8)
hop_nhe(k, GACH, 0, 2.2, 0, 5.2, 3.4, 5.2, tren=(.94, .94))
hop_nhe(k, DA, 0, 3.98, 0, 5.3, .2, 5.3)
for x in (-1.5, 1.5):
    for z in (-1.5, 1.5):
        k.tru(SON, x, 5.1, z, .13, .14, 2.1, 7)
hop_nhe(k, SON2, 0, 6.1, 0, 3.5, .22, 3.5, day=True)
mai_ngoi(k, 5, 5, 1.7, .4, 6.2, up=.6, cot=.6, hang=3, c1=NGOI, o="goc", dau_dao=.6, bo=NGOI_X)
k.cau(VANG, 0, 8.15, 0, .2, .3, .2, 1)
nhe_xong(k, dam=.5, tia=8)

k = Khoi("ngo-mon")  # cổng chính rộng 34 m, lối giữa rộng 7,6 m cao 5 m; mặt tiền hướng +z
for s in (-1, 1):
    hop_nhe(k, DA2, s * 10.4, .3, 0, 13.4, .6, 9.4)
    hop_nhe(k, GACH, s * 10.4, 3.1, 0, 13.2, 5.6, 9)
    for z in (-4.52, 4.52):
        for i in range(5):
            hop_nhe(k, GACH2, s * 10.4, 1.1 + i * .95, z, 13.2, .07, .04)
        # cửa bên giả, vòm đá
        hop_nhe(k, "#2c1a16", s * 8.2, 1.7, z, 2.6, 3.4, .1)
        k.vanh(DA, s * 8.2, 3.4, z, 1.4, .18, rx=math.pi / 2, canh=12, ngang=4)
        with k.tai(s * 8.2, 3.4, z + (.05 if z > 0 else -.05), rx=math.pi / 2):
            k.tien("#2c1a16", [(-.05, 0), (-.05, 1.3), (.05, 1.3), (.05, 0)], 14)
        hop_nhe(k, DA, s * 4.05, 2.5, z, .5, 5, .3)
hop_nhe(k, GACH, 0, 5.5, 0, 7.8, .9, 9, day=True)
hop_nhe(k, SON2, 0, 5.4, 4.6, 5.4, .8, .12)
hop_nhe(k, VANG, 0, 5.4, 4.68, 4.8, .5, .04)
hop_nhe(k, DA, 0, 6.06, 0, 34.2, .3, 9.4)
for s in (-1, 1):  # lan can
    for i in range(18):
        hop_nhe(k, NGOI_X if i % 2 else VANG, -16.2 + i * 1.906, 6.6, s * 4.5, 1.3, .7, .12)
        hop_nhe(k, DA, -17.1 + i * 1.906, 6.7, s * 4.5, .26, 1, .26)
# Lầu Ngũ Phụng
for x in np.linspace(-13.5, 13.5, 10):
    for z in (-2.7, 2.7):
        k.tru(SON, x, 8, z, .18, .2, 3.6, 7)
hop_nhe(k, SON2, 0, 7.7, -.4, 22, 3, 3.2)
for i in range(9):
    with k.o("den"):
        hop_nhe(k, "#e8b04a", -9.6 + i * 2.4, 7.5, 1.24, 1.4, 1.9, .06)
hop_nhe(k, SON, 0, 9.75, 0, 28.4, .35, 6.2, day=True)
for s in (-1, 1):
    with k.tai(s * 10.6, 0, 0):
        mai_ngoi(k, 8.8, 8.2, 2, 5, 9.9, up=.7, cot=.7, hang=3, c1=NGOI_X, o="goc", dau_dao=.8, bo=VANG)
mai_ngoi(k, 15, 8.8, 1.7, 10.6, 9.95, up=.6, cot=.7, hang=3, c1=NGOI, o="goc", dau_dao=.6, bo="#fff0c0")
for x in (-4.6, -1.6, 1.6, 4.6):
    k.tru(SON, x, 12.1, 1.7, .15, .16, 1.6, 6)
hop_nhe(k, SON2, 0, 12.1, 0, 10, 1.6, 2.8)
with k.o("den"):
    for x in (-3.1, 0, 3.1):
        hop_nhe(k, "#e8b04a", x, 12.1, 1.44, 1.6, 1, .05)
mai_ngoi(k, 12.6, 6.6, 2.2, 7.8, 12.9, up=.8, cot=.7, hang=4, c1=NGOI, o="goc", dau_dao=.9, bo="#fff0c0")
k.cau(VANG, 0, 15.6, 0, .4, .5, .4, 1)
for s in (-1, 1):
    k.ong(NGOI_X, [(s * 3.6, 15.2, 0), (s * 3, 15.6, 0), (s * 2.2, 15.3, 0), (s * 1.4, 15.7, 0), (s * .9, 16, 0)], [.06, .13, .15, .15, .2], 6)
for s in (-1, 1):
    with k.o("sang"):
        k.cau("#ff5a3a", s * 3.1, 4.3, 4.9, .32, .42, .32, 1)
nhe_xong(k, dam=.5, tia=8)

k = Khoi("dien-thai-hoa")  # điện 32 x 18 m trên nền 1,2 m, bậc thềm trước cao dần; mặt tiền +z
hop_nhe(k, DA, 0, .6, 0, 34, 1.2, 20)
hop_nhe(k, DA2, 0, 1.22, 0, 33.4, .06, 19.4)
for s in (-1, 1):  # rồng đá hai bên bậc
    k.ong(NGOI_X, [(s * 4.6, 1.5, 9.8), (s * 4.6, 1.75, 10.6), (s * 4.6, 1.15, 11.4), (s * 4.6, 1.0, 12.2), (s * 4.6, 1.25, 12.7)], [.12, .2, .24, .26, .32], 7)
for i in range(4):
    hop_nhe(k, DA, 0, .15 + i * .3, 11.7 - i * .55, 8.6, .3, .6 + .0)
    hop_nhe(k, DA, 0, .15 + i * .3 - .15, 10.6, 8.6, .02, 1)
for x in np.linspace(-14.4, 14.4, 9):
    for z in (-7.4, 4.4, 7.6):
        k.tru(SON, x, 3.6, z, .27, .3, 4.8, 9)
        k.tru(VANG, x, 1.5, z, .33, .36, .3, 9)
        if z > 7:  # rồng vàng quấn cột
            k.ong(VANG, [(x + math.cos(a) * .32, 1.9 + a * .42, z + math.sin(a) * .32) for a in np.linspace(0, 7.6, 14)], .07, 4)
hop_nhe(k, SON2, 0, 3.6, -7.6, 29, 4.8, .3)
for s in (-1, 1):
    hop_nhe(k, SON2, s * 14.6, 3.6, -1.6, .3, 4.8, 12)
for i in range(8):  # cửa bức bàn mở phía sau hàng cột
    if i in (3, 4):
        continue
    hop_nhe(k, SON, -12.6 + i * 3.6, 3.2, 4.4, 3, 4, .1)
    with k.o("den"):
        hop_nhe(k, "#e8b04a", -12.6 + i * 3.6, 3.9, 4.46, 2.5, 1.9, .05)
hop_nhe(k, SON, 0, 6, 0, 30, .5, 16.6, day=True)
hop_nhe(k, VANG, 0, 6, 8.32, 29.4, .2, .05)
# ngai vàng
hop_nhe(k, SON2, 0, 1.4, -4.4, 6, .4, 4).hop(VANG, 0, 1.75, -4.6, 3.6, .3, 2.6)
hop_nhe(k, VANG, 0, 2.3, -4.8, 1.5, .8, 1.1)
hop_nhe(k, SON, 0, 3.2, -5.3, 1.7, 1.6, .18).cau(VANG, 0, 4.15, -5.3, .3, muc=1)
for s in (-1, 1):
    hop_nhe(k, VANG, s * .78, 2.85, -4.8, .14, .34, 1.1)
    k.tru(VANG, s * 2.6, 3.7, -4.4, .1, .1, 4.4, 6)
hop_nhe(k, VANG, 0, 5.6, -4.4, 6, .5, 3.6, day=True)
y = mai_ngoi(k, 34, 20.4, 2.4, 25, 6.3, up=1, cot=.8, hang=4, c1=NGOI, o="goc", dau_dao=1.1, bo="#fff0c0")
hop_nhe(k, SON2, 0, 9, 0, 25.4, 1.4, 9.4)
for i in range(11):
    hop_nhe(k, VANG if i % 2 else NGOI_X, -11.5 + i * 2.3, 9.1, 4.74, 1.8, .8, .06)
mai_ngoi(k, 28, 12.4, 3.4, 20, 9.7, up=1, cot=.8, hang=4, c1=NGOI, o="goc", dau_dao=1.1, bo="#fff0c0")
with k.tai(0, 14, 0, rx=math.pi / 2):  # mặt nguyệt
    k.tien("#ff7a3a", [(-.12, 0), (-.12, .8), (.12, .8), (.12, 0)], 16)
for s in (-1, 1):
    k.ong(NGOI_X, [(s * 8.5, 13.3, 0), (s * 7.4, 13.9, 0), (s * 6, 13.4, 0), (s * 4.6, 14, 0), (s * 3.2, 13.6, 0), (s * 2.2, 14.1, 0)], [.1, .22, .27, .28, .28, .36], 7)
    k.ong(VANG, [(s * 2.2, 14.3, .1), (s * 2.6, 14.9, .2)], [.08, .02], 4).ong(VANG, [(s * 2.2, 14.3, -.1), (s * 2.6, 14.9, -.2)], [.08, .02], 4)
nhe_xong(k, dam=.55, tia=8)

k = Khoi("ky-dai")  # kỳ đài ba tầng 18 m, cột cờ ngũ sắc cao 24 m
for i, (w, h, y) in enumerate(((18, 2.4, 1.2), (12.4, 2.4, 3.6), (7.4, 2.4, 6))):
    hop_nhe(k, GACH, 0, y, 0, w, h, w, tren=(.95, .95))
    hop_nhe(k, DA, 0, y + h / 2 - .1, 0, w * .96, .22, w * .96)
    for a in range(4):
        for j in range(int(w / 1.7)):
            u = -w * .46 + (j + .5) * w * .92 / int(w / 1.7)
            hop_nhe(k, GACH, u * math.cos(a * TAU / 4) + w * .465 * math.sin(a * TAU / 4), y + h / 2 + .3, -u * math.sin(a * TAU / 4) + w * .465 * math.cos(a * TAU / 4), .9, .6, .22, ry=a * TAU / 4)
hop_nhe(k, "#2c1a16", 0, 1, 8.92, 1.8, 2, .1)
k.tru(TRANG, 0, 12.4, 0, .22, .34, 10.4, 9).tru(TRANG, 0, 20.6, 0, .12, .2, 6.4, 8).cau(VANG, 0, 24, 0, .3, muc=1)
nhe_xong(k, dam=.45, tia=8)

k = Khoi("co-ngu-sac")  # lá cờ hội năm màu 6 m, mép trái ở gốc; vải gợn gió, tua đuôi nheo quanh viền
song = lambda x, y: .13 * (x / 6) ** .8 * np.sin(x * 1.75 + y * .35) + .03 * np.sin(x * 3.6 - y * 1.1) * (x / 6)
MAU5 = ("#a92f26", "#c99a35", "#2f5f94", "#3f7a4c", "#d9d0bb")
gx = [0, .6, 1.2, 1.8, 2.4, 3, 3.6, 4.2, 4.8, 5.4, 6]
gy = [-2.2, -1.76, -1.32, -.88, -.44, 0, .44, .88, 1.32, 1.76, 2.2]


def vai_co(k, o_, c):
    """Các ô vải (đa giác trong mặt cờ) bám theo gợn gió, có hai mặt."""
    V, N, C = [], [], []
    for P, m in zip(o_, c):
        for x, y in P:
            e = .01
            n = np.array([-(song(x + e, y) - song(x - e, y)) / 2 / e, -(song(x, y + e) - song(x, y - e)) / 2 / e, 1])
            V.append((x, y, song(x, y))); N.append(n / np.linalg.norm(n)); C.append(m)
    V, N, C = map(np.array, (V, N, C))
    F = [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(len(o_))]
    k.them(V + N * .004, F, C, phap=N, uv=V[:, :2]).them(V - N * .004, [f[::-1] for f in F], C, phap=-N, uv=V[:, :2])


with k.chat("vai"):
    o_, c = [], []
    for i in range(10):
        for j in range(10):
            m = mau(MAU5[min(i, 9 - i, j, 9 - j)])
            for u in (0, .3):
                o_.append([(gx[i] + u, gy[j]), (gx[i] + u + .3, gy[j]), (gx[i] + u + .3, gy[j + 1]), (gx[i] + u, gy[j + 1])]); c.append(m)
    for i in range(12):  # tua: gốc rộng, ngọn uốn theo chiều gió
        x, m = .02 + i * .5, mau("#c99a35")
        for s in (-1, 1):
            q = [[(x, 2.2), (x + .48, 2.2), (x + .5, 2.42), (x + .2, 2.42)], [(x + .2, 2.42), (x + .5, 2.42), (x + .6, 2.62), (x + .57, 2.62)]]
            for P in q:
                o_.append([(a, s * b) for a, b in P][::s]); c.append(m * (.92 if s < 0 else 1))
    for i in range(9):
        y, m = -2.2 + i * .489, mau("#c99a35")
        for P in ([(6, y), (6.2, y - .02), (6.2, y + .3), (6, y + .47)], [(6.2, y - .02), (6.45, y - .02), (6.45, y + .02), (6.2, y + .3)]):
            o_.append(P); c.append(m)
    vai_co(k, o_, c)
    k.ong("#8f2a22", [(.02, y, 0) for y in np.linspace(-2.2, 2.2, 5)], .035, 7)  # ống vải luồn cán
k.xong(dam=.55, tia=16, dat=False)

k = Khoi("dinh-dong")  # đỉnh đồng cao 2,3 m
DONG_CU, DONG_X = "#5a5238", "#66705a"  # đồng đúc lâu năm: nâu đen, ten xanh ở chân, gờ
with k.chat("da"):
    k.hop("#8f897b", 0, .1, 0, 1.9, .2, 1.9, vat=.02).hop("#9a9484", 0, .26, 0, 1.66, .12, 1.66, vat=.02)
k.chat_lieu = "dong"
for i in range(3):  # chân uốn, đùi nở có ngấn, bàn chân loe
    a = i * TAU / 3
    k.ong(DONG_CU, [(math.sin(a) * r, y, math.cos(a) * r) for r, y in ((.64, .32), (.6, .38), (.53, .55), (.53, .72), (.62, .88), (.55, 1.02))], [.14, .11, .085, .1, .15, .1], 10, c2=DONG_CU)
    for y, r, R in ((.36, .615, .135), (.76, .545, .125)):
        k.vanh(DONG_X, math.sin(a) * r, y, math.cos(a) * r, R, .018, canh=12, ngang=4)
k.tien(DONG_CU, [(.85, 0), (.87, .32), (.94, .54), (1.05, .69), (1.18, .765), (1.36, .795), (1.55, .79), (1.67, .74), (1.75, .69), (1.86, .7), (1.92, .8), (1.98, .8), (1.98, .66), (1.7, .6), (1.6, 0)], 26)
for y, R, r in ((1.1, .735, .016), (1.36, .795, .022), (1.62, .765, .016)):  # ba đường chỉ chia băng hoạ tiết
    with k.chi("gan"):
        k.vanh(DONG_X, 0, y, 0, R, r, canh=26, ngang=4)
with k.chi("gan"):  # hình đúc nổi quanh thân: hoa, núi, sóng nước
    for y, R, n in ((1.23, .785, 9), (1.49, .8, 9)):
        for i in range(n):
            a = (i + .5 * (y > 1.4)) * TAU / n
            k.cau(DONG_X, math.sin(a) * R, y, math.cos(a) * R, .05, .06, .018, 1, xoay_=(0, a, 0))
for s in (-1, 1):
    k.ong(DONG_CU, [(s * .74, 1.9, z) for z in (-.17,)] + [(s * .76, 2.1, -.16), (s * .79, 2.3, -.12), (s * .79, 2.32, .12), (s * .76, 2.1, .16), (s * .74, 1.9, .17)], .05, 8)  # quai đứng trên miệng
k.chat_lieu = None
nhe_xong(k, dam=.5, tia=10)

k = Khoi("tuong-quan")  # tượng quan đá chầu, 2,1 m: mũ cánh chuồn, tay áo thụng chắp trước ngực cầm hốt
DAT, DAT2 = "#8b877c", "#78746a"
with k.chat("dat-nung", co=1.6):
    k.hop(DAT2, 0, .06, 0, 1.0, .12, 1.0, vat=.014).hop(DAT, 0, .2, 0, .86, .16, .84, vat=.02)
    k.tien(DAT, [(.28, .36, .3), (.33, .372, .312), (.5, .345, .285), (.8, .315, .25), (1.1, .3, .225), (1.35, .3, .21), (1.5, .27, .185), (1.58, .19, .14), (1.64, .1, .1), (1.7, .085, .09)], 14, nep=.085, so_nep=13)
    for s in (-1, 1):  # mũi hia, cánh tay, ống tay áo thụng xuống
        k.cau(DAT2, s * .14, .32, .32, .085, .06, .13, 2)
        k.ong(DAT, cong_min([(s * .23, 1.5, 0), (s * .345, 1.32, .02), (s * .325, 1.17, .14), (s * .07, 1.25, .33)], 4), [.07, .078, .084, .088, .09, .09, .09, .092, .094, .096, .092, .085, .06], 10)
        V = np.array([(s * .36, 1.2, .1), (s * .06, 1.24, .37), (s * .07, .72, .33), (s * .2, .66, .27), (s * .37, .8, .12)])
        dx = np.array([.03 * s, 0, .035])
        n = len(V)
        F = [list(range(n)), [n + i for i in range(n)][::-1]] + [[i, n + i, n + (i + 1) % n, (i + 1) % n] for i in range(n)]
        F = F if s > 0 else [f[::-1] for f in F]
        k.them(np.concatenate([V + dx, V - dx])[np.concatenate(F)], [list(range(sum(map(len, F[:i])), sum(map(len, F[:i + 1])))) for i in range(len(F))], DAT)
        with k.chi("gan"):  # nếp tay áo
            for t in (.3, .6):
                k.ong(DAT2, [tuple(V[0] * (1 - t) + V[1] * t + dx * 1.05), tuple(V[4] * (1 - t) + V[2] * t + dx * 1.05)], .009, 5)
    k.nan([((s * .035, 1.25 + j * .03, .375), (.05, .03, .045), 0, DAT) for s in (-1, 1) for j in range(3)], luoi=.011, giu=.3)
    k.hop(DAT, 0, 1.53, .43, .075, .52, .02, rx=-.08, vat=.006)
    k.tien(DAT2, [(1.02, .315, .24), (1.03, .33, .255), (1.09, .33, .255), (1.1, .315, .24)], 14)  # đai áo
    DAU = "#8f8b80"
    k.nan([((0, 1.83, 0), (.118, .15, .125), 0, DAU), ((0, 1.76, .03), (.092, .095, .1), 0, DAU), ((0, 1.835, .122), (.019, .045, .024), 0, DAU), ((0, 1.805, .137), (.026, .016, .016), 0, DAU),
           ((0, 1.876, .108), (.075, .014, .02), 0, DAU), ((0, 1.765, .118), (.033, .012, .014), 0, DAU), ((0, 1.7, .1), (.042, .028, .03), 0, DAU), ((0, 1.62, .115), (.03, .075, .018), 0, DAT2),
           *[((s * .05, 1.8, .092), (.03, .026, .028), 0, DAU) for s in (-1, 1)], *[((s * .043, 1.848, .108), (.018, .008, .012), 0, DAU) for s in (-1, 1)],
           *[((s * .125, 1.82, -.005), (.016, .045, .026), 0, DAU) for s in (-1, 1)]], luoi=.0075, muot=3, giu=.35)
    # mũ cánh chuồn: vành ôm trán, chỏm trước thấp, chỏm sau cao, hai cánh ngang
    k.tien(DAT2, [(1.915, .128, .137), (1.925, .137, .146), (1.96, .137, .146), (1.97, .13, .139), (2.05, .124, .13), (2.075, .1, .105), (2.08, .02, .02)], 12)
    k.nan([((0, 2.09, -.06), (.095, .13, .062), 0, DAT2), ((0, 2.03, -.05), (.115, .1, .08), 0, DAT2)], luoi=.014, giu=.35)
    for s in (-1, 1):
        k.ong(DAT2, [(s * .1, 1.985, -.09), (s * .2, 2.0, -.09), (s * .36, 2.0, -.085), (s * .49, 1.99, -.075)], [.018, .04, .045, .022], 8, det=.35)
k.xong(ao=.6, dam=.7, tia=20)

k = Khoi("nha-bat-giac")  # nhà bát giác 8 m trên hồ sen
k.tru(DA, 0, .4, 0, 4.4, 4.6, .8, 8)
for i in range(8):
    a = (i + .5) * TAU / 8
    k.tru(SON, math.sin(a) * 3.4, 2.4, math.cos(a) * 3.4, .15, .16, 3.2, 7)
    b = i * TAU / 8
    if i:
        with k.tai(math.sin(b) * 3.15, 1.3, math.cos(b) * 3.15, ry=b):
            hop_nhe(k, SON, 0, .15, 0, 2.5, .1, .12, day=True).hop(NGOI_X, 0, -.2, 0, 2.4, .5, .05)
    with k.o("sang"):
        k.cau("#ffb04a", math.sin(b) * 3.7, 3.4, math.cos(b) * 3.7, .2, .28, .2, 1)
for y, R, r, h in ((3.9, 4.9, 2.4, 1.3), (5.7, 3.1, .15, 1.7)):
    for i in range(8):
        a, b = (i - .5) * TAU / 8, (i + .5) * TAU / 8
        P = [(math.sin(a) * R, y + .25, math.cos(a) * R), (math.sin((a + b) / 2) * R * .95, y, math.cos((a + b) / 2) * R * .95), (math.sin(b) * R, y + .25, math.cos(b) * R), (math.sin(b) * r, y + h, math.cos(b) * r), (math.sin(a) * r, y + h, math.cos(a) * r)]
        Fm, cm = [[1, 2, 3], [1, 3, 4], [1, 4, 0]], NGOI if i % 2 else "#dc951a"  # chia sẵn tam giác: miếng mái không phẳng, để tự chia thì hai mặt cắt nhau loang lổ
        k.them(P, Fm, cm).them([(p[0], p[1] - .07, p[2]) for p in P], [f[::-1] for f in Fm], "#8f5a1e")
        k.ong(NGOI_X, [P[2], P[3]], .09, 4)
k.tru(SON2, 0, 5.35, 0, 2.2, 2.2, .8, 8).cau(VANG, 0, 7.6, 0, .24, .4, .24, 1)
nhe_xong(k, dam=.5, tia=8)

k = Khoi("binh-phong")  # bình phong đá 7 m chạm chữ thọ
hop_nhe(k, DA2, 0, .3, 0, 7.4, .6, 1.2)
hop_nhe(k, TRANG, 0, 1.9, 0, 6.6, 2.8, .5)
hop_nhe(k, NGOI, 0, 3.4, 0, 7.2, .3, .9, tren=(.96, .3))
for s in (-1, 1):
    with k.tai(0, 1.9, s * .28, ry=0 if s > 0 else math.pi):
        k.vanh(SON, 0, 0, 0, 1, .09, rx=math.pi / 2, canh=20, ngang=4)
        for i in range(4):
            hop_nhe(k, SON, 0, -.6 + i * .4, 0, 1.1 - abs(i - 1.5) * .25, .12, .06)
        hop_nhe(k, SON, 0, 0, 0, .12, 1.5, .06)
        for q in (-1, 1):
            hop_nhe(k, NGOI_X, q * 2.3, 0, 0, 1.3, 1.7, .04)
nhe_xong(k, dam=.4, tia=8)


# Ngựa: số liệu giải phẫu trong con_vat.py. Chân tách đùi và cẳng để phi nước đại.
for ten, m, bom, mom, chan_ in (("ngua", "#7b4a2d", "#241a17", "#3a2620", "#2a1f1b"), ("ngua-trang", "#ddd7cc", "#b9b0a3", "#8a7d76", "#a79d92")):
    k = Khoi(ten)
    ngua_ta(k, m, bom, mom=mom)
    k.xong(dam=.4, tia=8, dat=False)
    k = Khoi(ten + "-dui")  # khớp háng ở gốc
    dui_ngua(k, m)
    k.xong(dam=.2, tia=6, dat=False)
    k = Khoi(ten + "-cang")  # khớp gối ở gốc
    cang_ngua(k, m, chan_)
    k.xong(dam=.2, tia=6, dat=False)

k = Khoi("bia-cung")  # bia rơm bện cuộn, đường kính 1,5 m, tâm cao 1,5 m, mặt +z; giấy in vòng dán lên
with k.tai(0, 1.5, 0, rx=math.pi / 2):
    with k.chat("tranh"):
        vong = []
        for i in range(5):  # năm lọn rơm chồng nhau quanh vành
            vong += [(-.16 + i * .035, .745), (-.148 + i * .035, .775), (-.132 + i * .035, .775)]
        k.tien("#c9a867", [(-.165, .001), (-.168, .5), (-.166, .7)] + vong + [(.016, .752), (.018, .5), (.018, .001)], 22, dau=False)
        with k.chi("gan"):
            for r in (.2, .36, .52, .68):  # vòng rơm nổi ở mặt sau
                k.vanh("#b9975a", 0, -.17, 0, r, .022, canh=26, ngang=5)
    with k.chat("vai"):
        ds = ((.705, "#d8d0bc"), (.53, "#3d6288"), (.355, "#a83a30"), (.18, "#cfa63f"))
        for i, (r, c) in enumerate(ds):
            r1 = ds[i + 1][0] if i < 3 else .001
            k.tien(c, [(.0225, r), (.0225 + .003 * (i == 3), r1)], 22, dau=False)
            if i:
                with k.chi("gan"):
                    k.tien("#2c2a28", [(.024, r + .004), (.024, r - .004)], 22, dau=False)
    with k.chat("kim-loai"), k.chi("gan"):  # ghim giữ giấy, vài lỗ tên cũ
        for i in range(8):
            k.cau("#4a4a48", .69 * math.cos(i * TAU / 8 + .2), .024, .69 * math.sin(i * TAU / 8 + .2), .009, .006, .009, 1)
        for x, z in ((.05, .1), (-.12, -.04), (.21, -.16), (-.3, .2), (.1, -.33), (.02, -.05)):
            k.cau("#1c1712", x, .024, z, .009, .003, .009, 1)
with k.chat("go-tron"):
    for s in (-1, 1):
        k.ong(GO, [(s * .16, 2.26, -.225), (s * .62, .02, .1)], [.032, .042], 8)
        k.tru("#8a5b38", s * .47, .78, .055, .02, .02, .22, 7)
    k.ong(GO, [(0, 2.26, -.29), (0, .02, -.82)], [.032, .042], 8)
    k.ong(GO, [(-.55, .72, .0), (.55, .72, .0)], .027, 7)
    k.hop(GO2, 0, .765, -.02, .7, .05, .3, vat=.006)
with k.chat("vai"), k.chi("gan"):
    buoc_day(k, "#a98d5c", ((-.2, 2.17, -.24), (.2, 2.17, -.24)), .055, 9, .008)
k.xong(dam=.3, tia=16)

k = Khoi("cung")  # cây cung cầm tay cao 1,3 m, thân cung ở gốc, dây phía -z
P = cong_min([(0, .665, -.275), (0, .625, -.27), (0, .56, -.15), (0, .4, -.025), (0, .16, .018), (0, 0, .006), (0, -.16, .018), (0, -.4, -.025), (0, -.56, -.15), (0, -.625, -.27), (0, -.665, -.275)], 4)
with k.chat("go-tron"):
    u = np.abs(np.linspace(-1, 1, len(P)))
    k.ong("#5a3520", P, .024 - .015 * u ** 1.6, 10, det=.7)
with k.chat("vai"):  # chuôi quấn da, hai đầu quấn chỉ
    k.ong("#6d2a22", [(0, y, z) for y, z in ((.095, .017), (.05, .012), (0, .008), (-.05, .012), (-.095, .017))], [.027, .029, .031, .029, .027], 10)
    with k.chi("gan"):
        buoc_day(k, "#4a1d18", ((0, -.09, .015), (0, .09, .015)), .0285, 9, .003)
        for s in (-1, 1):
            buoc_day(k, "#b59a62", ((0, s * .3, .004), (0, s * .345, -.004)), .021, 6, .0035)
            buoc_day(k, "#b59a62", ((0, s * .555, -.15), (0, s * .58, -.185)), .014, 5, .003)
    k.ong("#cfc4a8", [(0, .65, -.285), (0, .3, -.29), (0, 0, -.291), (0, -.3, -.29), (0, -.65, -.285)], .0035, 5)
    with k.chi("gan"):
        buoc_day(k, "#8f2f28", ((0, -.05, -.291), (0, .05, -.291)), .005, 10, .0025, 6)
k.xong(ao=.2, dam=.1, tia=16, dat=False, xa=200)

k = Khoi("mui-ten")  # mũi tên dài 0,9 m hướng +z, gốc ở giữa
with k.chat("go-tron"):
    k.ong("#a5855a", [(0, 0, -.42), (0, 0, .4)], .0085, 8)
with k.chat("kim-loai"):  # đầu sắt rèn hình lá, có sống
    k.ong("#6a6c6c", [(0, 0, .36), (0, 0, .4)], .0125, 8)
    V = [(0, 0, .5), (.034, 0, .415), (0, .011, .43), (-.034, 0, .415), (0, -.011, .43), (0, 0, .385)]
    F = [(0, 2, 1), (0, 3, 2), (0, 4, 3), (0, 1, 4), (5, 1, 2), (5, 2, 3), (5, 3, 4), (5, 4, 1)]
    k.them(np.array(V)[np.concatenate(F)], [[3 * i, 3 * i + 1, 3 * i + 2] for i in range(8)], "#7c8082")
with k.chat("vai"):
    for i in range(3):
        a = i * TAU / 3
        d = np.array([math.sin(a), math.cos(a), 0])
        z = [-.41, -.4, -.36, -.3, -.24, -.2]
        r = [.05, .066, .066, .052, .03, .008]
        V = np.array([d * .006 + (0, 0, q) for q in z] + [d * e + (0, 0, q - .012) for e, q in zip(r, z)])
        c = np.array([mau("#7d251e")] * 6 + [mau("#b5443a")] * 6)
        n = np.cross(d, (0, 0, 1)) * .0012
        F = [[j, j + 1, j + 7, j + 6] for j in range(5)]
        k.them(V - n, F, c).them(V + n, [f[::-1] for f in F], c)
    with k.chi("gan"):
        for z in (-.412, -.195, .352):
            buoc_day(k, "#c9b88c", ((0, 0, z), (0, 0, z + .014)), .009, 4, .002, 6)
k.xong(ao=.15, dam=0, tia=16, dat=False, xa=60)

k = Khoi("ban-thi")  # chiếu thi: bàn thấp, giấy, bút, nghiên
with k.chat("vai"):  # chiếu cói có viền đỏ, sợi nổi
    k.hop("#c4ad74", 0, .008, 0, 1.6, .016, 1.8, vat=.005)
    for s in (-1, 1):
        k.hop("#8f3a30", s * .74, .0172, 0, .06, .002, 1.76, vat=.0005).hop("#8f3a30", 0, .0172, s * .82, 1.36, .002, .05, vat=.0005)
        with k.chi("gan"):
            k.hop("#7d8a4f", s * .68, .0172, 0, .018, .002, 1.76, vat=.0005)
with k.chat("go-tron"):
    k.hop(GO, 0, .435, .3, 1.3, .035, .6, vat=.008)
    for s in (-1, 1):
        k.hop(GO2, s * .6, .456, .3, .035, .025, .6, vat=.006)  # hai đầu bàn vểnh gờ
        k.hop(GO2, 0, .385, .3 + s * .25, 1.16, .06, .022, vat=.005)
        k.hop(GO2, s * .57, .385, .3, .022, .06, .48, vat=.005)
        k.hop(GO2, s * .57, .06, .3, .03, .03, .44, vat=.004)
        for z in (.05, .55):  # chân quỳ
            k.ong(GO2, cong_min([(s * .57, .41, z), (s * .578, .3, z), (s * .56, .12, z), (s * .59, .02, z)], 3), [.034, .034, .032, .03, .027, .024, .022, .022, .026, .03], 8)
with k.chat("vai"):  # giấy dó cong mép, vài hàng chữ
    n = 8
    X = np.linspace(-.28, .28, n + 1)
    Y = .4545 + .05 * np.clip((np.abs(X) - .19) / .09, 0, 1) ** 2 * (X > 0)
    V = np.array([(x - .1, y, .3 + z) for z in (.2, -.2) for x, y in zip(X, Y)])
    F = [[i, i + 1, n + 2 + i, n + 1 + i] for i in range(n)]
    k.them(V, F, "#d9cfb2").them(V - (0, .0008, 0), [f[::-1] for f in F], "#c9bd9c")
with k.chat("son"), k.chi("gan"):
    for i in range(4):
        for j in range(6 - i % 2 * 2):
            k.hop("#2a2622", .03 - i * .07, .456, .15 + j * .05, .026, .001, .03, ry=(j * 7 + i * 3) % 5 * .08, vat=.0002)
with k.chat("da"):
    k.hop("#3a3a3c", .42, .474, .2, .15, .04, .2, vat=.01).tien("#17171a", [(.495, .055), (.4955, .001)], 10, tam=(.42, .215), dau=False)
with k.chat("men"):
    k.tien("#6d8f98", [(.453, .035), (.47, .045), (.5, .042), (.53, .028), (.532, .024), (.51, .001)], 9, tam=(.48, .43), dau=False)
with k.chat("go-tron"):
    k.ong("#7a5a3a", [(.5, .53, .1), (.31, .463, .4)], .0065, 7).ong("#2a2420", [(.31, .463, .4), (.29, .457, .435)], [.008, .001], 7)
k.xong(ao=.6, dam=.2, tia=16)

k = Khoi("san-chau")  # sân đại triều lát đá 15 x 36 m, lối giữa sẫm hơn
hop_nhe(k, "#9d9584", 0, .02, 0, 15, .1, 36)
for i in range(6):
    for j in range(15):
        hop_nhe(k, ("#d8cfbc", "#cfc5b0", "#c6bca6")[(i * 7 + j * 5) % 3] if i not in (2, 3) else ("#c9a98a", "#c09e7e")[(i + j) % 2], -6.2 + i * 2.48, .075, -16.8 + j * 2.4, 2.36, .02, 2.28)
nhe_xong(k, dam=.1, tia=4)

k = Khoi("boc-vai")  # cái bọc vải thắt nút, thò ra cuộn giấy và cái bay thợ hồ
n, m = 72, 15
V = []
for i in range(m):  # túi vải trĩu, nếp gấp dồn về nút thắt
    t = i / (m - 1)
    y = np.interp(t, [0, .08, .2, .35, .5, .65, .8, .92, 1], [.004, .006, .045, .13, .21, .275, .33, .375, .4])
    r = np.interp(t, [0, .08, .2, .35, .5, .65, .8, .92, 1], [.17, .225, .272, .285, .26, .205, .135, .075, .05])
    for j in range(n):
        a = j * TAU / n
        q = .3 * max(0, t - .35) ** 1.3 * (abs(math.sin(a * 5.5 + 1.2 * math.sin(a * 2))) - .5 + .35 * math.sin(a * 17 + 1)) + .05 * math.sin(a * 2 + .7) + .035 * math.sin(a * 3 + t * 3) * (1 - t)
        V.append((math.sin(a) * r * (1 + q), y + .012 * q, math.cos(a) * r * .87 * (1 + q)))
F = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(m - 1) for j in range(n)] + [list(range(n))[::-1], list(range((m - 1) * n, m * n))]
with k.chat("vai", co=.45):
    k.them(V, F, "#4a4038")
    k.nan([((0, .4, 0), (.055, .04, .05), 0, "#54483e"), ((.03, .415, .015), (.035, .035, .045), .5, "#54483e"), ((-.03, .41, -.01), (.035, .035, .045), -.5, "#54483e")], luoi=.011, giu=.4)
    for s in (-1, 1):  # hai tai vải buộc, xoè ra và rũ xuống
        for dz, dai in ((.03, 1), (-.04, .8)):
            k.ong("#54483e", cong_min([(s * .02, .41, dz * .4), (s * .09, .47, dz), (s * .17 * dai, .475, dz * 1.8), (s * .235 * dai, .42, dz * 2.4)], 3), [.022, .026, .032, .038, .044, .046, .042, .034, .02, .004], 9, det=.3)
    k.ong("#cfc2a0", [(-.31, .27, .13), (.31, .43, -.09)], .036, 9)
    with k.chi("gan"):
        for s, p in ((-1, (-.311, .27, .13)), (1, (.311, .4303, -.09))):
            k.ong("#8f8262", [p, (p[0] + s * .002, p[1] + s * .0006, p[2])], .022, 9)
        buoc_day(k, "#8f2f28", ((-.23, .291, .102), (-.21, .296, .094)), .037, 3, .004)
with k.chat("go-tron"):
    k.ong(GO, [(.04, .31, .19), (.075, .37, .225), (.12, .44, .265)], [.014, .02, .015], 8)
with k.chat("thep"):  # cổ bay và lá bay hình tim
    k.ong("#8f9496", [(.12, .44, .265), (.15, .485, .29), (.185, .5, .315)], .007, 6)
    B = np.array([(0, -.075), (.05, -.055), (.058, -.01), (.03, .08), (0, .125), (-.03, .08), (-.058, -.01), (-.05, -.055)])
    with k.tai(.235, .545, .35, ry=.75, rx=-.9):
        for s in (1, -1):
            f = [0, 1, 2, 3, 4, 5, 6, 7][::-s]
            k.them([(x, s * .0018, z) for x, z in B], [f], "#a9aeb0")
        k.them([(x, h, z) for h in (.0018, -.0018) for x, z in B], [[j, (j + 1) % 8, 8 + (j + 1) % 8, 8 + j] for j in range(8)], "#8f9496")
k.xong(ao=.5, dam=.3, tia=16)

k = Khoi("chong-ngoi")  # chồng ngói ống lưu ly trên kệ gỗ
with k.chi("gan"):
    with k.chat("go"):
        for x in (-.42, 0, .42):
            k.hop(GO2, x, .035, 0, .09, .07, .78, vat=.005, lech=.08)
        for j in range(6):
            k.hop("#8a6442", 0, .083, -.335 + j * .134, 1.0, .026, .1, vat=.004, lech=.12)
    s_ = 7
    for j in range(4):
        lop = (14, 12, 14, 13)[j]
        for i in range(lop):
            r, a = .112, np.linspace(-1.25, 1.25, s_)
            dx, dz, ry = rng_uv.uniform(-.006, .006), rng_uv.uniform(-.018, .018), rng_uv.uniform(-.02, .02)
            V = np.concatenate([np.c_[np.sin(a) * R_, np.cos(a) * R_ - .035, np.full(s_, z)] for R_ in (r, r - .016) for z in (.35, -.35)])
            f1 = [[q + s_, q, q + 1, q + 1 + s_] for q in range(s_ - 1)]
            f2 = [[2 * s_ + q, 3 * s_ + q, 3 * s_ + q + 1, 2 * s_ + q + 1] for q in range(s_ - 1)]
            hong = [[q, 2 * s_ + q, 2 * s_ + q + 1, q + 1] for q in range(s_ - 1)] + [[s_ + q + 1, 3 * s_ + q + 1, 3 * s_ + q, s_ + q] for q in range(s_ - 1)]
            hong += [[0, s_, 3 * s_, 2 * s_], [s_ - 1, 3 * s_ - 1, 4 * s_ - 1, 2 * s_ - 1]]
            c = mau(("#b9822a", "#a87021", "#c2933c")[(i * 5 + j) % 3]) * rng_uv.uniform(.8, 1.08)
            with k.tai(-.366 + j * .244 + dx, .098 + i * .0365, dz, ry=ry):
                with k.chat("men"):
                    k.them(V, f1, c)
                with k.chat("dat-nung"):  # cốt đất nung lộ ở cạnh và lòng ngói
                    W = np.concatenate([[V[q] for q in f] for f in hong] )
                    k.them(W, [[4 * q, 4 * q + 1, 4 * q + 2, 4 * q + 3] for q in range(len(hong))], "#a8664a")
                    if i == 0 or i == lop - 1:
                        k.them(V, f2, "#a8664a")
with k.chi("xa"), k.chat("dat-nung"):  # bản xa: bốn chồng đặc, mặt trên khum
    k.hop(GO2, 0, .05, 0, 1, .1, .78)
    for j, h in enumerate((14, 12, 14, 13)):
        x = -.366 + j * .244
        k.hop("#a5702c", x, .1 + h * .01825, 0, .214, h * .0365, .7)
        y = .1 + h * .0365
        V = np.array([(x - .107, y, .35), (x + .107, y, .35), (x, y + .075, .35), (x - .107, y, -.35), (x + .107, y, -.35), (x, y + .075, -.35)])
        for f in ((0, 1, 2), (4, 3, 5), (1, 4, 5, 2), (3, 0, 2, 5)):
            k.them(V[list(f)], [list(range(len(f)))], "#b9822a")
k.xong(ao=.5, dam=.3, tia=16)

k = Khoi("cot-chong")  # cây chống xiên 3,4 m tựa vào mái, chân kê đá
with k.chat("da"):
    k.hop("#8d897f", 0, .1, 0, .6, .2, .6, vat=.025)
with k.chat("go-tron"):
    k.hop(GO2, 0, .215, .02, .34, .035, .3, vat=.006)
    k.hop("#8a6442", .02, .25, .1, .1, .035, .16, rx=.25, vat=.004)
    k.ong(GO, [(0, .22, 0), (.008, 1.2, -.27), (-.006, 2.3, -.59), (0, 3.36, -.89)], [.105, .1, .094, .088], 10)
    k.hop(GO2, 0, 3.36, -.9, .4, .06, .22, vat=.008)
    for s in (-1, 1):
        k.ong(GO2, [(s * .5, .02, .12), (s * .27, .88, -.12), (s * .055, 1.84, -.35)], [.058, .054, .05], 8)
    k.ong("#8a6442", [(-.4, .5, .02), (.4, .52, .02)], .03, 7)
    with k.chi("gan"):  # mắt gỗ, vết đẽo
        for y, a in ((.8, .4), (1.4, -.7), (2.5, .9), (2.9, -.2)):
            k.cau("#4a2f1c", math.sin(a) * .09, y, -.02 - (y - .22) * .283 + math.cos(a) * .09, .024, .032, .02, 1)
with k.chat("vai"):
    buoc_day(k, "#a98d5c", ((0, 1.62, -.37), (0, 1.8, -.42)), .135, 6, .013, 14)
    with k.chi("gan"):
        for s in (-1, 1):
            buoc_day(k, "#a98d5c", ((s * .33, .515, .0), (s * .4, .515, .0)), .062, 4, .01)
k.xong(dam=.3, tia=16)
xuat("kinh-thanh", 1.2)
