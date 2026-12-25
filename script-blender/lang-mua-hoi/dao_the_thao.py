"""Đảo Thể Thao: sân pickleball, vợt, bóng lỗ, sân và cột bóng rổ, máng trượt ván, ván trượt, bậc trượt,
nhà câu lạc bộ, đài đuốc, cổng ba quả bóng, xe nước mía.

Chạy: python3 dao_the_thao.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", be="hat", xam="be-tong", xanh_la="vua-min", xanh="vua-min")
TRANG, DEN, CAM, XANH, LUC, DO, VANG, THEP = "#fbf7ee", "#22242c", "#ff8a2e", "#2f7fd6", "#2fa36b", "#e8425a", "#ffd23f", "#aab2bd"


def vach(k, x, z, w, d, y=.061):
    hop_nhe(k, TRANG, x, y, z, w, .012, d)


k = Khoi("pk-san")  # sân pickleball 6,1 x 13,4 m, nền 10 x 18, lưới dọc trục x
hop_nhe(k, "#2f6f9f", 0, .03, 0, 10, .06, 18); hop_nhe(k, "#3f9f7a", 0, .055, 0, 6.1, .012, 13.4); hop_nhe(k, "#e8a24a", 0, .057, 0, 6.1, .012, 4.27)
for s in (1, -1):
    vach(k, s * 3.05, 0, .06, 13.46); vach(k, 0, s * 6.7, 6.1, .06); vach(k, 0, s * 2.135, 6.1, .06); vach(k, 0, s * 4.42, .06, 4.56)
    k.tru(DEN, s * 3.4, .48, 0, .045, .06, .96, 8).cau(VANG, s * 3.4, 1.0, 0, .07, muc=1)
V = []
for i in range(18):  # mắt lưới
    x = -3.35 + i * .394
    k.ong("#2b3038", [(x, .08, 0), (x, .84, 0)], .008, 3)
for j in range(6):
    k.ong("#2b3038", [(-3.4, .1 + j * .145, 0), (3.4, .1 + j * .145, 0)], .008, 3)
hop_nhe(k, TRANG, 0, .87, 0, 6.8, .07, .03, day=True)
k.xong(dam=.15, tia=2)

k = Khoi("pk-vot")  # vợt, tay cầm ở gốc, mặt vợt hướng +z
with k.o("mau"):
    hop_nhe(k, "#ffffff", 0, .3, 0, .2, .26, .022, day=True); k.cau("#ffffff", 0, .42, 0, .1, .05, .012, 2)
k.ong(DEN, [(0, -.06, 0), (0, .17, 0)], .018, 6)
k.xong(dam=0, tia=1, dat=False)
k = Khoi("pk-bong")
k.cau("#e6ff3f", 0, 0, 0, .075, muc=2)
for i in range(12):
    a = i * 2.4; y = 1 - (i + .5) / 6; r = math.sqrt(max(0, 1 - y * y))
    k.cau("#6f8a1f", math.cos(a) * r * .068, y * .068, math.sin(a) * r * .068, .015, muc=1)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("br-san")  # nửa sân bóng rổ 15 x 13 m, bảng rổ ở phía -z (z = -5,6)
hop_nhe(k, "#c9683a", 0, .03, 0, 15.6, .06, 13.6); hop_nhe(k, "#3a5fb0", 0, .056, -4, 4.9, .012, 5.0)
for s in (1, -1):
    vach(k, s * 7.5, 0, .06, 13); vach(k, 0, s * 6.5, 15, .06); vach(k, s * 2.45, -4, .06, 5)
vach(k, 0, -1.5, 4.9, .06)


def cung(cx, cz, r, a0, a1, n=30):
    for i in range(n):
        a, b = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
        m = (a + b) / 2
        with k.tai(cx + math.sin(m) * r, 0, cz + math.cos(m) * r, ry=m):
            hop_nhe(k, TRANG, 0, .061, 0, r * abs(b - a) * 1.02, .012, .06)


cung(0, -4.9, 6.75, -1.36, 1.36); cung(0, -1.5, 1.8, -math.pi / 2, math.pi / 2, 18)
k.xong(dam=.1, tia=1)
k = Khoi("br-cot")  # gốc dưới chân cột, vành rổ ở (0; 3,05; 1,25)
k.tru(DEN, 0, 1.7, -.35, .1, .14, 3.4, 10).ong(DEN, [(0, 3.2, -.35), (0, 3.55, .1), (0, 3.55, .75)], .08, 8); hop_nhe(k, DO, 0, .5, -.35, .5, 1.0, .5)
hop_nhe(k, TRANG, 0, 3.5, .8, 1.8, 1.08, .05, day=True)
for x, y, w, h in ((0, 4.0, 1.8, .05), (0, 3.0, 1.8, .05), (-.88, 3.5, .05, 1.05), (.88, 3.5, .05, 1.05), (0, 3.62, .6, .045), (0, 3.2, .6, .045), (-.28, 3.41, .045, .45), (.28, 3.41, .045, .45)):
    hop_nhe(k, DO, x, y, .832, w, h, .012, day=True)
k.vanh(CAM, 0, 3.05, 1.25, .235, .02, canh=20, ngang=6); hop_nhe(k, CAM, 0, 3.05, .92, .16, .06, .2, day=True)
for i in range(12):  # lưới rổ
    a, b = i * TAU / 12, (i + 1) * TAU / 12
    for s in (0, 1):
        p, q = (a, b) if s else (b, a)
        k.ong(TRANG, [(math.sin(p) * .23, 3.03, 1.25 + math.cos(p) * .23), (math.sin(q) * .15, 2.62, 1.25 + math.cos(q) * .15)], .007, 3)
k.xong(dam=.2, tia=2)
k = Khoi("br-bong")
with k.o("mau"):
    k.cau("#ffffff", 0, 0, 0, .12, muc=3)
for rx, rz in ((0, 0), (math.pi / 2, 0), (0, math.pi / 2)):
    k.vanh(DEN, 0, 0, 0, .119, .004, rx=rx, rz=rz, canh=20, ngang=3)
k.xong(dam=0, tia=1, dat=False)
k = Khoi("br-gia")  # giá đựng bóng
for s in (1, -1):
    k.ong(THEP, [(s * .6, 0, .2), (s * .6, .85, 0), (s * .6, 0, -.2)], .025, 5)
for z in (-.09, .09):
    k.ong(THEP, [(-.62, .8, z), (.62, .8, z)], .02, 5)
k.xong(dam=.2, tia=1)

R, DAY, RONG = 3.2, 1.5, 9.0
k = Khoi("vt-mang")  # máng chữ U: trục x, đáy rộng 3 m, bán kính 3,2 m, sàn đứng hai bên
n = 14
P = [(-DAY - R * math.sin(a), R * (1 - math.cos(a))) for a in np.linspace(math.pi / 2, 0, n)] + [(DAY + R * math.sin(a), R * (1 - math.cos(a))) for a in np.linspace(0, math.pi / 2, n)]
V, F, C = [], [], []
for i, (z, y) in enumerate(P):
    for s in (-1, 1):
        V.append((s * RONG / 2, y + .02, z)); C.append(mau("#7fb8d9") * (1.0 if i % 2 else .94))
for i in range(len(P) - 1):
    F.append([2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1])
k.them(V, F, np.array(C))
k.them([(x, y - .05, z + (.05 if z > 0 else -.05)) for x, y, z in V], [f[::-1] for f in F], "#4a6f8a")
for s in (1, -1):
    k.ong(VANG, [(-RONG / 2, R + .04, s * (DAY + R)), (RONG / 2, R + .04, s * (DAY + R))], .055, 7)
    hop_nhe(k, "#b9854a", 0, R - .06, s * (DAY + R + 1.1), RONG, .14, 2.2, day=True)
    for i in range(5):
        x = -RONG / 2 + .1 + i * (RONG - .2) / 4
        k.ong("#7a4f2c", [(x, 0, s * (DAY + R + 2.1)), (x, R - .1, s * (DAY + R + 2.1))], .07, 6).ong("#7a4f2c", [(x, 0, s * (DAY + R + .15)), (x, R - .1, s * (DAY + R + .15))], .07, 6)
        k.ong(THEP, [(x, R, s * (DAY + R + 2.15)), (x, R + 1.0, s * (DAY + R + 2.15))], .03, 5)
    k.ong(THEP, [(-RONG / 2, R + 1.0, s * (DAY + R + 2.15)), (RONG / 2, R + 1.0, s * (DAY + R + 2.15))], .035, 5)
    # vách hông vẽ màu
    q = [(s * RONG / 2, y, z) for z, y in P] + [(s * RONG / 2, 0, DAY + R), (s * RONG / 2, 0, -DAY - R)]
    m = n - 1
    for a0, b0, zz in ((0, m, -DAY - R), (n, 2 * n - 1, DAY + R)):
        for i in range(a0, b0):
            t = [(s * RONG / 2, 0, P[i][0]), (s * RONG / 2, 0, P[i + 1][0]), (s * RONG / 2, P[i + 1][1], P[i + 1][0]), (s * RONG / 2, P[i][1], P[i][0])]
            c = (DO, VANG, "#8f6bff", LUC)[(i // 3) % 4]
            k.them(t, [[0, 1, 2, 3]], c); k.them(t, [[3, 2, 1, 0]], c)
k.xong(dam=.25, tia=3)
k = Khoi("vt-van")  # ván trượt dài .8 m dọc trục z, mặt ván ở y = .12
with k.o("mau"):
    hop_nhe(k, "#ffffff", 0, .11, 0, .2, .02, .6, day=True)
    for t in (1, -1):
        hop_nhe(k, "#ffffff", 0, .13, t * .355, .17, .02, .13, day=True, rx=-t * .32)
for z in (-.24, .24):
    k.ong(THEP, [(-.08, .055, z), (.08, .055, z)], .014, 5)
    for s in (1, -1):
        with k.tai(s * .085, .035, z, rz=math.pi / 2):
            k.tru(VANG, 0, 0, 0, .035, .035, .04, 10)
k.xong(dam=0, tia=1, dat=False)
k = Khoi("vt-doc")  # dốc nhảy tam giác 3 x 4 m có tay vịn
V = [(-1.5, 0, 2), (1.5, 0, 2), (1.5, 1.1, -1), (-1.5, 1.1, -1), (1.5, 1.1, -2), (-1.5, 1.1, -2), (1.5, 0, -2), (-1.5, 0, -2)]
k.them(V, [(0, 1, 2, 3), (3, 2, 4, 5), (5, 4, 6, 7)], "#8fa3b5"); k.them([V[1], V[6], V[4], V[2]], [(0, 1, 2, 3)], CAM); k.them([V[0], V[3], V[5], V[7]], [(0, 1, 2, 3)], CAM)
k.ong(VANG, [(1.9, .55, 2.4), (1.9, .95, -1), (1.9, .95, -2.6)], .045, 6)
for z, y in ((2.1, .55), (-1, .95), (-2.4, .95)):
    k.ong(THEP, [(1.9, 0, z), (1.9, y, z)], .035, 5)
k.xong(dam=.25, tia=2)

k = Khoi("tt-nha")  # câu lạc bộ 16 x 9 m, mái cong như cánh buồm, mặt trước +z
hop_nhe(k, "#d8d2c6", 0, .15, 0, 17, .3, 10)
with k.o("tuong"):
    hop_nhe(k, "#ffffff", 0, 2.2, -.4, 15, 3.8, 7.6)
for i in range(6):
    if i not in (2, 3):
        o_kinh(k, -6.2 + i * 2.48, 2.1, 3.43, 2.0, 2.6, sang=.8)
o_kinh(k, 0, 1.75, 3.45, 3.6, 2.9, sang=1)
xs = np.linspace(-8.8, 8.8, 17)
V = [(x, 4.2 + 2.4 * math.sin((x + 8.8) / 17.6 * math.pi) ** .8 * (1 if z > 0 else .55) + (.5 if z > 0 else 0), z) for z in (-5.4, 5.6) for x in xs]
F = [[i, i + 17, i + 18, i + 1] for i in range(16)]
k.them(V, F, np.array([mau(("#ffffff", "#e8425a")[(i // 2) % 2]) for _ in range(2) for i in range(17)])); k.them([(x, y - .06, z) for x, y, z in V], [f[::-1] for f in F], "#c9c4ba")
for s in (1, -1):
    k.ong(THEP, [(s * 7.6, .3, 5.0), (s * 7.6, 5.4, 5.2)], .1, 8); k.ong(THEP, [(s * 3.6, .3, 5.0), (s * 3.6, 6.7, 5.2)], .1, 8)
k.xong(dam=.3, tia=8)

k = Khoi("tt-duoc")  # đài đuốc cao 9 m
k.tien("#e8e2d6", [(0, 2.4), (.4, 2.4), (.42, 1.7), (.8, 1.7), (.82, .8), (4, .5), (6.6, .62), (7.4, 1.5), (7.6, 1.55), (7.6, 1.2), (7.2, 0)], 20)
for i in range(3):
    k.vanh((DO, VANG, CAM)[i], 0, 2.6 + i * 1.3, 0, .66 - i * .03, .07, canh=20, ngang=6)
with k.o("den"):
    for i in range(7):
        a = i * TAU / 7
        k.cau("#ff9a2e", math.cos(a) * .55, 8.0, math.sin(a) * .55, .32, .8, .32, 1)
    k.cau("#ffd23f", 0, 8.5, 0, .5, 1.3, .5, 2)
k.xong(dam=.3, tia=5)

k = Khoi("tt-cong")  # cổng chào: hai cây vợt khổng lồ, ba quả bóng ở giữa
for s in (1, -1):
    k.ong(DEN, [(s * 6.6, 0, 0), (s * 6.6, 2.6, 0)], .3, 10)
    k.cau((DO, XANH)[s > 0], s * 6.6, 4.4, 0, 1.5, 2.0, .22, 3).cau(TRANG, s * 6.6, 4.4, 0, 1.25, 1.75, .25, 3)
    k.ong(THEP, [(s * 5.2, 5.0, 0), (0, 7.0, 0)], .12, 7)
for i, (x, y) in enumerate(((-2.6, 6.3), (0, 7.2), (2.6, 6.3))):  # ba quả bóng: pickleball, bóng rổ, bóng chuyền
    with k.o("den"):
        k.cau(("#d8ef4a", CAM, "#58b8ff")[i], x, y, 0, .75 + .25 * (i == 1), muc=2)
k.xong(dam=.3, tia=4)
k = Khoi("tt-co")  # cờ phướn đứng
k.ong(THEP, [(0, 0, 0), (0, 4.6, 0)], .05, 6)
with k.o("mau"):
    V = [(.06, 4.5, 0), (.95, 4.3, .06), (.8, 2.8, -.05), (.95, 1.6, .05), (.06, 1.3, 0)]
    k.them(V, [(4, 3, 2, 1, 0)], "#ffffff"); k.them(V, [(0, 1, 2, 3, 4)], "#ffffff")
k.xong(dam=.2, tia=1)
xuat("dao-the-thao", 12)
