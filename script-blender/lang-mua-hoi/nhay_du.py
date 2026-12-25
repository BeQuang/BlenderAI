"""Nhảy dù: chòi đăng ký có ống gió, cánh dù bảy múi kèm dây, ba lô dù, bia đáp vẽ trên đất.

Chạy: python3 nhay_du.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", do="vai", vang="vai", xanh="vai", trang="vai")
TRANG, DEN, CAM, XANH, VANG, GO = "#fbf7ee", "#22242c", "#ff8a2e", "#2f7fd6", "#ffd23f", "#b9854a"

k = Khoi("nd-quay")  # chòi 5 x 4 m, mặt trước +z, cánh dù cũ làm mái
hop_nhe(k, "#d8d2c6", 0, .1, 0, 5.4, .2, 4.4)
for x in (-2.3, 2.3):
    for z in (-1.8, 1.8):
        k.ong(GO, [(x, .2, z), (x, 2.9, z)], .08, 7)
hop_nhe(k, "#7fb8d9", 0, 1.5, -1.75, 4.6, 2.6, .12); hop_nhe(k, GO, 0, .75, 1.2, 4.2, 1.1, .6, day=True); hop_nhe(k, TRANG, 0, 1.34, 1.2, 4.5, .08, .85, day=True)
n = 14
V = [(-3 + 6 * i / n, 2.9 + .75 * math.sin(i / n * math.pi) + (.1 if j else 0), -2.5 + 5 * j) for j in (0, 1) for i in range(n + 1)]
F = [[i, i + n + 1, i + n + 2, i + 1] for i in range(n)]
C = np.array([mau((CAM, TRANG)[(i // 2) % 2]) for _ in (0, 1) for i in range(n + 1)])
k.them(V, F, C); k.them([(x, y - .06, z) for x, y, z in V], [f[::-1] for f in F], "#c98a5a")
for i, c in enumerate(("#e8425a", XANH, "#2fa36b")):  # ba lô treo trên vách
    hop_nhe(k, c, -1.5 + i * 1.5, 1.75, -1.55, .5, .7, .3); hop_nhe(k, DEN, -1.5 + i * 1.5, 1.5, -1.38, .4, .06, .06, day=True)
k.ong("#aab2bd", [(3.3, 0, -1.6), (3.3, 5.6, -1.6)], .05, 7)  # ống gió
for i in range(5):
    r = .34 - i * .045
    k.ong((CAM, TRANG)[i % 2], [(3.35 + i * .42, 5.35 - i * i * .02, -1.6), (3.35 + (i + 1) * .42, 5.35 - (i + 1) ** 2 * .02, -1.6)], r, 12)
k.xong(dam=.25, tia=6)

k = Khoi("nd-du")  # cánh dù 7,4 m, gốc là hai vai người nhảy, mặt trước +z
m, n = 7, 6
def diem(i, j, day):
    a = (i / m - .5) * 1.55; t = j / n; day_ = .42 * math.sin(math.pi * min(1, t * 1.25 + .12)) * (.35 if day else 1)
    r = 5.2 + (day_ if not day else -.05)
    return (math.sin(a) * r * .98, math.cos(a) * r + .5, 1.15 - t * 2.5)
for day in (0, 1):
    for i in range(m):
        V = [diem(i + di, j, day) for j in range(n + 1) for di in (0, .5, 1)]
        V = [(x, y + (.09 if q % 3 == 1 and not day else 0), z) for q, (x, y, z) in enumerate(V)]
        F = [f for j in range(n) for d in (0, 1) for f in [[j * 3 + d, (j + 1) * 3 + d, (j + 1) * 3 + d + 1, j * 3 + d + 1]]]
        if i % 2 == 0:
            with k.o("mau"):
                k.them(V, F if not day else [f[::-1] for f in F], "#ffffff")
        else:
            k.them(V, F if not day else [f[::-1] for f in F], TRANG)
for i in range(m + 1):
    for j, s in ((1, .1), (5, -.1)):
        x, y, z = diem(i, j, 1)
        k.ong("#3a3f4a", [(x, y, z), (.26 * (1 if i > m / 2 else -1), .1, s)], .011, 3)
k.xong(dam=0, tia=2, dat=False)

k = Khoi("nd-balo")  # đeo sau lưng, gốc ở giữa lưng, lưng áp vào mặt +z
with k.o("mau"):
    k.cau("#ffffff", 0, 0, -.12, .18, .23, .1, 3).cau("#ffffff", 0, .17, -.1, .14, .1, .08, 2)
hop_nhe(k, DEN, 0, .02, -.225, .2, .04, .02, day=True)
k.cau(CAM, .12, -.12, -.2, .035, muc=1)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("nd-dich")  # bia đáp bán kính 9 m, sát mặt đất
for r0, r1, c, y in ((6, 9, "#e8425a", .05), (3, 6, TRANG, .055), (1, 3, "#e8425a", .06), (.02, 1, VANG, .07)):
    N = 40
    V = [(math.sin(i * TAU / N) * r, y, math.cos(i * TAU / N) * r) for r in (r0, r1) for i in range(N)]
    k.them(V, [[i, N + i, N + (i + 1) % N, (i + 1) % N] for i in range(N)], c)
k.xong(dam=0, tia=1)

xuat("nhay-du", 12)
