"""Nhà Truyền Thống: bốn dãy mái ngói quanh giếng trời, cửa mở hướng +z, tường trong để trưng bày.

Chạy: python3 bao_tang.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", xam="be-tong", trang="voi", be="gach-bong", vang="vang")
VOI, NGOI, NGOI2, GO, GO2, DA, DA2, VANG = "#f3e2b8", "#b8502e", "#9c4126", "#7a4526", "#5c3119", "#cfc4ae", "#b7aa91", "#e8b93a"
W, D, CAO = 15.0, 10.0, 6.4  # nửa rộng, nửa sâu, chiều cao tường
SAN = .5

k = Khoi("bao-tang")
# Nền đá sâu xuống đất, sân gạch và bậc thềm
hop_nhe(k, DA2, 0, SAN / 2 - 1, 0, 2 * W + 1.6, SAN + 2, 2 * D + 1.6)
for i in range(3):
    hop_nhe(k, DA, 0, SAN - .16 * (i + 1) - .5, D + .8 + .4 * i + .2, 8, 1, .45 + .4 * i)
for i in range(10):  # gạch bát tràng lát ô
    for j in range(7):
        if (i + j) % 2:
            k.hop("#c98a5e", -13.05 + i * 2.9, SAN + .012, -8.4 + j * 2.8, 2.9, .02, 2.8)
k.hop("#d9cfb8", 0, SAN + .03, 0, 8.6, .03, 6.2)

def tru(c, x, y, z, r, h, tren):
    """Trụ đứng, y là chân trụ."""
    k.tru(c, x, y + h / 2, z, tren, r, h, 14)

def tuong(x, z, w, d):
    hop_nhe(k, VOI, x, SAN + CAO / 2, z, w, CAO, d)
    hop_nhe(k, "#8a3a22", x, SAN + .35, z, w + .06, .7, d + .06)
    hop_nhe(k, GO, x, SAN + CAO - .15, z, w + .1, .3, d + .1)

tuong(0, -D, 2 * W, .4)
for s in (-1, 1):
    tuong(s * W, 0, .4, 2 * D)
    tuong(s * 9.2, D, 2 * W - 18.4 + .2, .4)
hop_nhe(k, VOI, 0, SAN + 5.6, D, 7.2, 1.7, .4)
hop_nhe(k, GO2, 0, SAN + 4.68, D, 7.6, .28, .7)
for s in (-1, 1):  # khung cửa, cánh cửa mở dạt ra
    hop_nhe(k, GO2, s * 3.6, SAN + 2.35, D, .34, 4.7, .7)
    hop_nhe(k, GO, s * 5.0, SAN + 2.2, D + .3, 2.5, 4.3, .12)
    for i in range(4):
        k.hop(GO2, s * 5.0, SAN + .7 + i * 1.05, D + .37, 2.2, .08, .05)
    # cửa sổ chữ thọ hai bên
    k.ong("#8a3a22", [(s * 10.6 + 1.05 * math.cos(a * TAU / 16), SAN + 3.3 + 1.05 * math.sin(a * TAU / 16), D + .24) for a in range(17)], .11, 5)
    for a in range(4):
        c, t = math.cos(a * math.pi / 4), math.sin(a * math.pi / 4)
        k.ong(GO2, [(s * 10.6 - c, SAN + 3.3 - t, D + .23), (s * 10.6 + c, SAN + 3.3 + t, D + .23)], .05, 4)

# Mái vành: diềm ngoài, nóc, diềm trong quanh giếng trời
def vong(a, b, y):
    return [(-a, y, b), (a, y, b), (a, y, -b), (-a, y, -b)]

def dai(c, A, B, nguoc=False):
    for i in range(4):
        j = (i + 1) % 4
        V = [A[i], A[j], B[j], B[i]]
        k.them(V, [[3, 2, 1, 0] if nguoc else [0, 1, 2, 3]], c)

NG, NO, TR = vong(W + 1.5, D + 1.5, SAN + CAO - .1), vong(9.4, 6.5, SAN + CAO + 3.1), vong(4.5, 3.3, SAN + CAO + .5)
dai(NGOI, NG, NO)
dai(NGOI2, NO, TR)
ha = lambda R, d=.14: [(x, y - d, z) for x, y, z in R]
dai(GO, ha(NG), ha(NO), True)
dai(GO, ha(NO), ha(TR), True)
dai(GO2, ha(NG, .3), NG)
dai(GO2, TR, ha(TR, .34))
for A, B, n, r in ((NG, NO, 26, .075), (NO, TR, 12, .06)):  # gờ ngói
    for i in range(4):
        j, m = (i + 1) % 4, n if i % 2 == 0 else int(n * .7)
        for q in range(1, m):
            t = q / m
            p = [A[i][c] + (A[j][c] - A[i][c]) * t for c in range(3)]
            o = [B[i][c] + (B[j][c] - B[i][c]) * t for c in range(3)]
            k.ong("#cf6a42", [(p[0], p[1] + .03, p[2]), (o[0], o[1] + .03, o[2])], r, 3)
for i in range(4):
    k.ong(DA, [NO[i], NO[(i + 1) % 4]], .22, 5)
    x, y, z = NG[i]
    a, b, c = NO[i]
    sx, sz = np.sign(x), np.sign(z)
    k.ong(DA, [(a, b, c), ((a + x) / 2, (b + y) / 2 + .1, (c + z) / 2), (x, y + .12, z), (x + sx * .6, y + .55, z + sz * .6), (x + sx * .75, y + 1.15, z + sz * .75)], .17, 5)
with k.tai(0, SAN + CAO + 3.2, 6.5):  # mặt trời giữa nóc
    k.ong(VANG, [(.62 * math.cos(a * TAU / 14), .75 + .62 * math.sin(a * TAU / 14), 0) for a in range(15)], .12, 5)
    for a in range(10):
        c, t = math.cos(a * TAU / 10), math.sin(a * TAU / 10)
        k.ong(VANG, [(.72 * c, .75 + .72 * t, 0), (1.08 * c, .75 + 1.08 * t, 0)], .06, 4)
# Cột gỗ quanh giếng trời và cột hiên
for x, z in [(sx * 4.6, sz * 3.4) for sx in (-1, 1) for sz in (-1, 1)]:
    tru(DA, x, SAN, z, .42, .3, .36)
    tru(GO, x, SAN + .3, z, .24, CAO + .1, .21)
for s in (-1, 1):
    for x in (4.4, 13.8):
        tru(DA, s * x, SAN - .5, D + 1.05, .36, .8, .3)
        tru(GO, s * x, SAN + .3, D + 1.05, .2, CAO - .5, .18)
    with k.o("den"):  # đèn lồng hiên và trong nhà
        k.cau("#ffb54a", s * 2.6, SAN + 4.0, D + 1.1, .34, .42, .34, 1)
        for z in (-6.8, 6.8):
            k.cau("#ffd98a", s * 8.6, SAN + 5.4, z, .34, .42, .34, 1)
nhe_xong(k, dam=.5, tia=8)

k = Khoi("be-trung-bay")  # bệ đá đỏ viền vàng, mặt trên cao 1 m
hop_nhe(k, DA2, 0, .09, 0, 1.5, .18, 1.5)
hop_nhe(k, "#7c1f23", 0, .52, 0, 1.14, .72, 1.14)
hop_nhe(k, VANG, 0, .9, 0, 1.26, .07, 1.26)
hop_nhe(k, "#f3ead6", 0, .965, 0, 1.2, .07, 1.2)
k.hop(VANG, 0, .52, .58, .7, .3, .03)
k.xong(dam=.5, tia=8, dat=False)
k = Khoi("be-tuong")  # bệ tròn giữa giếng trời
tru(DA, 0, 0, 0, 1.9, .28, 1.75)
tru("#7c1f23", 0, .28, 0, 1.4, .5, 1.3)
tru(VANG, 0, .78, 0, 1.46, .1, 1.46)
tru("#f3ead6", 0, .88, 0, 1.36, .1, 1.3)
k.xong(dam=.5, tia=8, dat=False)
xuat("bao-tang", 0)
