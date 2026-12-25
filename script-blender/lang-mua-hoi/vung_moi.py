"""Năm vùng đất mới: Cảng Rồng, Đồi Cát Bay, Cao Nguyên Cồng Chiêng, Đỉnh Tuyết, Đảo Ngọc.

Chạy: python3 vung_moi.py  (hoặc blender -b -P vung_moi.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from con_vat import *
from xe_co_khuon import *
import cay_that
from cay_that import *
from cay_that import _cau

don_canh()
mac_dinh(nau="go", be="voi", trang="kim-loai", xam="be-tong", xanh_la="la-xanh")
MAU = ("#e23b3b", "#ffb52e", "#4fae4a", "#2f7fd6", "#8a5fd0", "#ef7fa6")
GO, GO2, TRANH, TUYET = "#8a5a36", "#6b4028", "#c9a45c", "#f3f8fc"

# ===== CẢNG RỒNG =====
k = Khoi("can-cau-cang")  # cẩu giàn cao 24 m, tay vươn ra biển (+z)
with k.o("mau"):
    for x in (-6, 6):
        for z in (-5, 5):
            hop_nhe(k, "#ffffff", x, 9, z, .9, 18, .9)
        hop_nhe(k, "#ffffff", x, 9, 0, .6, .6, 10, day=True)
        hop_nhe(k, "#ffffff", x, 17.6, 3, .9, .9, 34, day=True)
        k.ong("#ffffff", [(x * .5, 25, -1), (x, 18, 18)], .14, 4).ong("#ffffff", [(x * .5, 25, -1), (x, 18, -13)], .14, 4)
        k.ong("#ffffff", [(x, 18, 0), (x * .5, 25, -1)], .35, 5)
        for i in range(5):
            k.ong("#ffffff", [(x, 1 + i * 3.4, -5 if i % 2 else 5), (x, 4.4 + i * 3.4, 5 if i % 2 else -5)], .16, 4)
    for z in (-12, -5, 5, 19):
        hop_nhe(k, "#ffffff", 0, 17.6, z, 12, .6, .6, day=True)
    hop_nhe(k, "#ffffff", 0, 25, -1, 6.6, .5, .5, day=True)
hop_nhe(k, "#e8edf0", 0, 19.2, -11, 6, 2.6, 4, day=True)
hop_nhe(k, "#3a3d46", 3.5, 16.1, 10, 2, 1.9, 2, day=True)
for s in (1, -1):
    for x in (-6, 6):
        hop_nhe(k, "#3a3d46", x, .4, s * 5, 1.6, .8, 2.4)
    k.ong("#3a3d46", [(s * 1.6, 17, 13), (s * 1.6, 9, 13)], .04, 3)
hop_nhe(k, "#ffd23f", 0, 8.8, 13, 5, .4, 2, day=True)
with k.o("den"):
    k.cau("#ff4a3a", 0, 25.5, -1, .3, muc=1)
    for x in (-6, 6):
        k.cau("#fff6d6", x, 16.9, 5.6, .3, muc=1)
k.xong(dam=.2, tia=5)

k = Khoi("container")  # thùng 6 x 2,6 x 2,4 m
with k.o("mau"):
    hop_nhe(k, "#ffffff", 0, 1.3, 0, 6, 2.5, 2.4, day=True)
    for i in range(15):
        for s in (1, -1):
            hop_nhe(k, "#e4e4e4", -2.8 + i * .4, 1.3, s * 1.21, .16, 2.3, .05, day=True)
for s in (1, -1):
    k.ong("#c9d2d8", [(3.03, .2, s * .4), (3.03, 2.4, s * .4)], .035, 4)
for x in (-2.96, 2.96):
    for z in (-1.17, 1.17):
        hop_nhe(k, "#5a5f68", x, 1.3, z, .14, 2.6, .14)
k.xong(dam=.35, tia=6)

k = Khoi("tau-hang")  # tàu container dài 62 m, mớn nước ở y=0
with k.o("mau"):
    vo(k, "#ffffff", [(-30, 5.2, .6, 5), (-28, 6, -1.5, 5), (18, 6, -1.6, 5), (26, 4, -1.4, 5.6), (31, .5, .8, 6.4)], 5, 16)
vo(k, "#8a2f26", [(-29.6, 4.6, -1.7, .5), (-27, 6.06, -1.7, .55), (18, 6.06, -1.7, .55), (25.6, 3.9, -1.6, .55), (28.6, .8, -1.2, .5)], 5, 12)
hop_nhe(k, "#6a6d76", 0, 5.02, -2, 11, .1, 50, day=True)
hop_nhe(k, "#f4f4f0", 0, 9.4, -23, 10, 8.8, 7)
hop_nhe(k, "#f4f4f0", 0, 14.4, -22, 13, 1.6, 4.4, day=True)
for m in (0,):
    for i in range(9):
        with k.o("den"):
            tam(k, KINH[1], -5.2 + i * 1.3, 14.5, -19.78, 1, .9)
    for j in range(3):
        for i in range(6):
            o_kinh(k, -4 + i * 1.6, 7.2 + j * 2.3, -19.47, .7, .8, 0, .6)
k.ong("#e23b3b", [(0, 15, -25), (0, 19, -25.4)], .9, 10).ong("#23232b", [(0, 18, -25.3), (0, 19.4, -25.5)], .92, 10)
for r in range(7):
    for c in range(4):
        for h in range(2 + (r * 3 + c * 5) % 3):
            hop_nhe(k, MAU[(r * 5 + c * 3 + h * 7) % 6], -3.9 + c * 2.6, 6.35 + h * 2.55, -15 + r * 6.3, 2.45, 2.5, 6)
k.ong("#f4f4f0", [(0, 5.8, 27), (0, 11, 27)], .15, 5)
k.xong(dam=.3, tia=5)

k = Khoi("nha-kho")  # kho 20 x 12 m, cửa cuốn ở +z
with k.o("tuong"):
    hop_nhe(k, "#ffffff", 0, 3, 0, 20, 6, 12)
mai_doc(k, "#7f8f9c", 0, 6, 0, 20, 12, 2.2, ngang=True, nho=.4, song=14, hoi="tuong")
for x in (-6.2, 0, 6.2):
    hop_nhe(k, "#5a6470", x, 2.1, 6.02, 4.4, 4.2, .08, day=True)
    for j in range(6):
        hop_nhe(k, "#74808c", x, .5 + j * .68, 6.08, 4.2, .1, .05, day=True)
    with k.o("den"):
        k.cau("#fff6d6", x, 4.7, 6.3, .2, muc=1)
k.xong(dam=.4, tia=6)

k = Khoi("bon-dau")  # bồn chứa
k.tien("#eef1f2", [(0, 5), (7, 5), (7.5, 4.6), (8.1, 0)], 24)
k.vanh("#c9d2d8", 0, 7, 0, 5.05, .09, canh=24, ngang=4).vanh("#e23b3b", 0, 5.2, 0, 5.02, .16, canh=24, ngang=4)
for i in range(14):
    a = i * .16
    hop_nhe(k, "#8f979c", math.cos(a) * 5.3, .3 + i * .5, math.sin(a) * 5.3, .7, .08, .5, ry=-a, day=True)
k.xong(dam=.3, tia=6)

k = Khoi("ong-khoi")  # ống khói sọc đỏ trắng 30 m
for i in range(8):
    k.tien("#e23b3b" if i % 2 else "#f4f1e8", [(i * 3.75, 1.9 - i * .11), ((i + 1) * 3.75, 1.79 - i * .11)], 16, dau=False)
k.vanh("#3a3d46", 0, 30, 0, 1.02, .14, canh=16, ngang=4)
with k.o("den"):
    k.cau("#ff4a3a", 1.1, 29.4, 0, .22, muc=1)
hop_nhe(k, "#a8735a", 0, 1.4, 3.4, 6, 2.8, 4)
k.xong(dam=.2, tia=5)

k = Khoi("ben-cang")  # đoạn cầu cảng bê tông 20 x 16 m, mặt ở y = 0
hop_nhe(k, "#c4c0b4", 0, -.4, 0, 20, .8, 16, day=True)
hop_nhe(k, "#ffd23f", 0, .01, 7.7, 20, .03, .3)
for x in (-7.5, 0, 7.5):
    for z in (-6, 0, 6):
        hop_nhe(k, "#8f8b80", x, -3.4, z, 1.1, 6, 1.1)
    k.vanh("#23232b", x, -.7, 8.1, .5, .2, rx=math.pi / 2, canh=12, ngang=5)
    k.tru("#3a3d46", x + 3, .25, 7, .3, .22, .5, 8)
k.xong(dam=.3, tia=6)

# ===== ĐỒI CÁT BAY =====
k = Khoi("tua-bin")  # trụ điện gió, trục quay ở (0, 24, 1.1)
k.tien("#f4f6f7", [(-.5, 1.1), (23.6, .55)], 14)
vo(k, "#f4f6f7", [(-1.6, .55, 23.4, 24.6), (.9, .62, 23.35, 24.65)], 3.4, 12)
with k.o("den"):
    k.cau("#ff4a3a", 0, 24.9, -1, .16, muc=1)
k.xong(dam=.1, tia=4)
k = Khoi("tua-bin-canh")
k.cau("#e8edf0", 0, 0, .1, .6, .6, .75, 2)
for i in range(3):
    with k.tai(0, 0, 0, rz=i * TAU / 3):
        V = [(-.35, .4, .05), (.35, .4, -.05), (.75, 2.6, .0), (-.35, 2.6, .12), (.3, 10.6, .02), (-.05, 11.2, .02)]
        for s in (1, -1):
            k.them([(x, y, z + s * .06) for x, y, z in V], [f if s > 0 else f[::-1] for f in ([0, 1, 2, 3], [3, 2, 4, 5])], "#f7f9fa")
        hop_nhe(k, "#e23b3b", .16, 9.6, .02, .7, .5, .16, day=True)
k.xong(dam=0, dat=False)

k = bat_dau("thanh-long")  # trụ thanh long
tru_thanh_long(k, 1.6, .08, 15, .68, .85, 6, .075)
xong(k, ao=.5, xa=360)


def than_gai(k, P, r, mui_, m):
    """Thân xương rồng nhiều múi, đỉnh tròn, gai chùm trên sống múi."""
    g = cay_that.g
    song = lambda a, t: (1 + .13 * np.cos(a * mui_)) * math.sqrt(max(.02, 1 - max(0, t - .84) ** 2 * 38)) * (.86 + .14 * min(1, t * 6))
    Q = ong(k, "#4c6b45", P, r, mui_ * 2, m, "#6d8a55", chat="la-xanh", song=song)
    V = []
    for i in range(1, m):
        t = Q[min(m, i + 1)] - Q[i - 1]
        e = dv(np.cross(dv(t), (0, 0, 1.0)))
        f = np.cross(dv(t), e)
        for j in range(mui_):
            d = e * math.cos(j * TAU / mui_) + f * math.sin(j * TAU / mui_)
            p = Q[i] + d * r * song(0, i / m)
            for _ in range(3):
                h = dv(d + g.normal(0, .55, 3)) * .075
                w = dv(np.cross(h, UP)) * .004
                V += [p - w, p + w, p + h]
    with k.chat("la-xanh"), ban_gan(k):
        k.them(V, np.arange(len(V)).reshape(-1, 3), "#d8cba0")


k = bat_dau("xuong-rong")
than_gai(k, [(0, -.1, 0), (.02, 1.2, 0), (0, 2.72, 0)], .215, 11, 14)
than_gai(k, [(.12, 1.0, 0), (.46, 1.05, .02), (.61, 1.3, .02), (.62, 1.95, 0)], .115, 8, 10)
than_gai(k, [(-.12, 1.35, 0), (-.46, 1.40, -.02), (-.61, 1.65, -.02), (-.62, 2.3, 0)], .115, 8, 10)
for p, r in (((.03, 2.68, .03), .13), ((-.09, 2.62, .09), .09), ((.62, 1.92, 0), .09)):
    bong(k, np.array(p), (p[0] * .3 if p[0] < .5 else 0, 1, .3), r, 11, "#b8386a", "#e88aa8", .4, .8, nhi="#d8b03c", lop=2)
xong(k, ao=.5, xa=360)

k = Khoi("leu-cat")  # lều vải nghỉ chân
with k.o("mau"):
    for a in range(8):
        p, q = a * TAU / 8, (a + 1) * TAU / 8
        k.them([(math.cos(p) * 2.6, 2.1, math.sin(p) * 2.6), (math.cos(q) * 2.6, 2.1, math.sin(q) * 2.6), (0, 3.5, 0)] * 2, [[1, 0, 2], [3, 4, 5]], np.array([mau("#ffffff") * (.8 if a % 2 else 1)] * 6))
for a in range(8):
    p = a * TAU / 8
    k.ong(GO, [(math.cos(p) * 2.6, 0, math.sin(p) * 2.6), (math.cos(p) * 2.6, 2.1, math.sin(p) * 2.6)], .05, 4)
hop_nhe(k, "#c9543a", 0, .06, 0, 3.4, .1, 3.4, day=True)
for i in range(4):
    a = i * TAU / 4 + .5
    k.cau(MAU[i], math.cos(a) * 1.2, .25, math.sin(a) * 1.2, .32, .16, .32, 1)
hop_nhe(k, GO, 0, .35, 0, .9, .4, .9)
k.xong(dam=.3, tia=6)

k = Khoi("lau-dai-cat")  # lâu đài cát khổng lồ
CAT, CAT2 = "#e2c07a", "#cfa75e"
for x, z in ((-4, -4), (4, -4), (4, 4), (-4, 4)):
    k.tien(CAT, [(-.2, 1.5), (4.4, 1.25), (4.5, 1.5), (5.2, 1.5), (5.2, 1.2)], 12, tam=(x, z))
    k.tien(CAT2, [(5.0, 1.3), (7.4, .05)], 12, tam=(x, z))
    for i in range(8):
        a = i * TAU / 8
        hop_nhe(k, CAT, x + math.cos(a) * 1.35, 5.4, z + math.sin(a) * 1.35, .4, .5, .4, ry=-a)
for i in range(4):
    with k.tai(0, 0, 0, ry=i * math.pi / 2):
        if i:
            hop_nhe(k, CAT, 0, 1.6, 4, 6, 3.4, .9)
        else:
            for s in (1, -1):
                hop_nhe(k, CAT, s * 2.2, 1.6, 4, 1.8, 3.4, .9)
            hop_nhe(k, CAT, 0, 2.9, 4, 3, .9, .9, day=True)
        for j in range(6):
            hop_nhe(k, CAT2, -2.5 + j, 3.5, 4, .5, .5, .9)
k.tien(CAT, [(-.2, 2.2), (6.4, 1.9), (6.5, 2.2), (7.4, 2.2), (7.4, 1.9)], 16)
k.tien(CAT2, [(7.2, 2.0), (10.6, .05)], 16)
k.ong(GO, [(0, 10.4, 0), (0, 12.2, 0)], .04, 4)
hai_mat(k, [(0, 12.1, 0), (0, 11.4, 0), (1.3, 11.75, .1)], "#e23b3b")
k.xong(dam=.5, tia=8)

# ===== CAO NGUYÊN CỒNG CHIÊNG =====
k = Khoi("nha-dai")  # nhà dài 18 m trên cột, cầu thang ở đầu +x
for x in np.linspace(-8.4, 8.4, 7):
    for z in (-1.9, 1.9):
        k.tru(GO2, x, .8, z, .15, .18, 1.7, 6)
hop_nhe(k, "#a8713d", 0, 1.65, 0, 18.6, .2, 5, day=True)
hop_nhe(k, "#c08a4e", 0, 2.7, 0, 17, 1.9, 4.2)
for i in range(9):
    with k.o("den" if i % 2 else "goc"):
        for s in (1, -1):
            tam(k, "#4a2a1c", -7.2 + i * 1.8, 2.75, s * 2.12, .8, .8, 0 if s > 0 else math.pi)
mai_doc(k, TRANH, 0, 3.7, 0, 18.6, 5.4, 2.6, ngang=True, nho=.5, song=22, hoi="goc")
for i in range(8):
    hop_nhe(k, GO, 9.4 + .3 * (8 - i) - .4, .18 + i * .2, 0, .34, .1, 1.1, day=True)
hop_nhe(k, "#4a2a1c", 8.53, 2.6, 0, .06, 1.7, 1.1, day=True)
for s in (1, -1):
    k.ong(GO2, [(9.3, 5.6, s * 2.9), (9.8, 6.9, 0)], .07, 4)
k.xong(dam=.55, tia=8)

k = bat_dau("ca-phe")  # luống cà phê dài 6 m, sáu gốc, cành ngang trĩu quả
for i in range(6):
    x, z = -2.5 + i, (i % 2) * .1 - .05
    ong(k, "#6e5b48", [(x, .2, z), (x + .03, .6, z), (x, 1.2, z)], [.035, .025, .01], 5, 3)
    tan(k, (x, .78, z), (.56, .55, .56), NHO, 62, .42, ("#a8c49c", "#e4f0c4"), (x, .4, z), 7, -.7, muc=2)
    for j in range(9):  # cành quả: chùm sát cành, quả chín đỏ lẫn quả xanh
        a, y = j * 2.39996 + i, .48 + j * .07
        d, goc = np.array([math.cos(a), .12, math.sin(a)]), np.array([x, y, z])
        A, B = goc + d * .30, goc + d * .62
        ong(k, "#7a6a4c", [goc, A, B], [.008, .006, .003], 3, 2, xa=False)
        with ban_gan(k), k.chat("men"):
            for q in range(4):
                p = A + (B - A) * (.2 + q * .23) + np.array([math.cos(q * 2.4), .3, math.sin(q * 2.4)]) * .02
                k.them(_cau(1)[0] * .022 + p, _cau(1)[1], ("#a3202a", "#b83228", "#8f1c26", "#7f8f3a")[(q + j) % 4], _cau(1)[0])
        if j % 3 == 0:
            with k.chi("xa"), k.chat("phang"):
                k.them(np.array([(1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0)]) * .05 + A + d * .22, [[4, 2, 0], [4, 1, 2], [4, 3, 1], [4, 0, 3], [5, 0, 2], [5, 2, 1], [5, 1, 3], [5, 3, 0]], "#a8242a")
xong(k, ao=.4, xa=620)

k = Khoi("voi")
voi_chau_a(k, banh=True, tg=3000)
k.xong(dam=.4, tia=8)
k = Khoi("voi-con")  # voi hoang, vẽ nhỏ lại thành voi con
voi_chau_a(k)
k.xong(dam=.4, tia=8)

k = Khoi("gian-chieng")  # giàn cồng chiêng
for s in (1, -1):
    k.tru(GO2, s * 2.6, 1.3, 0, .11, .14, 2.6, 7)
k.ong(GO2, [(-3, 2.5, 0), (3, 2.5, 0)], .1, 6)
for i, r in enumerate((.62, .54, .46, .4, .34)):
    x = -2.0 + i * 1.02
    k.ong("#d9c7a0", [(x - r * .5, 2.5, 0), (x - r * .5, 2.3 - r, 0)], .02, 3).ong("#d9c7a0", [(x + r * .5, 2.5, 0), (x + r * .5, 2.3 - r, 0)], .02, 3)
    with k.tai(x, 1.75 - r * .3, 0, rx=math.pi / 2):
        k.tien("#b8863a", [(-.07, r), (.05, r), (.08, r * .9), (.07, r * .34), (.14, r * .26), (.16, 0)], 20)
        k.tien("#7f6a33", [(-.07, 0), (-.069, r)], 20, dau=False)
k.xong(dam=.35, tia=8)

k = Khoi("tuong-go")  # tượng gỗ ngồi chống cằm
k.tru(GO, 0, .35, 0, .3, .34, .7, 8).tru("#9a6a40", 0, 1.05, 0, .24, .28, .75, 8)
k.cau("#9a6a40", 0, 1.7, .02, .24, .3, .24, 2)
for s in (1, -1):
    k.ong("#9a6a40", [(s * .2, .75, .05), (s * .24, .95, .42), (s * .2, .35, .45)], [.11, .1, .1], 6)
    k.ong("#9a6a40", [(s * .26, 1.32, 0), (s * .28, 1.0, .35), (s * .12, 1.5, .24)], [.08, .07, .06], 6)
    hop_nhe(k, "#3a241a", s * .09, 1.74, .235, .08, .04, .04, day=True)
hop_nhe(k, "#3a241a", 0, 1.58, .22, .13, .03, .05, day=True)
k.xong(dam=.6, tia=8)

# ===== ĐỈNH TUYẾT =====
k = bat_dau("thong-tuyet")
thong(k, 7, 1.75, .95, 14, moi=(8, 5), tuyet=True, sac=("#a8bcb4", "#d4e0d4"))
xong(k, xa=200)

k = Khoi("nha-go-tuyet")  # nhà gỗ mái phủ tuyết 8 x 6 m
hop_nhe(k, "#8d8a7c", 0, .25, 0, 8.4, .5, 6.4)
for j in range(7):
    k.ong(("#a8713d", "#9a6436")[j % 2], [(-4.1, .7 + j * .38, 3), (4.1, .7 + j * .38, 3)], .21, 6).ong(("#9a6436", "#a8713d")[j % 2], [(-4.1, .7 + j * .38, -3), (4.1, .7 + j * .38, -3)], .21, 6)
    for s in (1, -1):
        k.ong(("#9a6436", "#a8713d")[j % 2], [(s * 4, .7 + j * .38, -3.2), (s * 4, .7 + j * .38, 3.2)], .21, 6)
mai_doc(k, TUYET, 0, 3.4, 0, 8, 6, 2.7, ngang=True, nho=.6, day=.28, c2="#ffffff", hoi="goc")
for s in (1, -1):
    k.them([(s * 3.98, 3.3, 3), (s * 3.98, 3.3, -3), (s * 3.98, 5.9, 0)], [[0, 1, 2]] if s > 0 else [[2, 1, 0]], "#9a6436")
hop_nhe(k, "#6b4028", 0, 1.5, 3.24, 1.2, 2.1, .1, day=True)
with k.o("den"):
    for x in (-2.5, 2.5):
        hop_nhe(k, "#ffd98a", x, 1.8, 3.24, 1.2, 1, .06, day=True)
    for i in range(15):
        k.cau(MAU[i % 6], -4.2 + i * .6, 2.92 + (i % 2) * .08, 3.62, .09, muc=1)
hop_nhe(k, "#8d8a7c", 2.4, 5.6, -.9, .9, 2.4, .9)
hop_nhe(k, TUYET, 2.4, 6.86, -.9, 1.1, .2, 1.1, day=True)
k.vanh("#2f7d3a", 0, 1.9, 3.34, .3, .08, rx=math.pi / 2, canh=14, ngang=5).cau("#e23b3b", 0, 1.62, 3.4, .09, muc=1)
k.xong(dam=.5, tia=8)

k = Khoi("nguoi-tuyet")
k.cau(TUYET, 0, .5, 0, .58, .54, .58).cau(TUYET, 0, 1.3, 0, .42).cau(TUYET, 0, 1.92, 0, .3)
k.ong("#ff8a2e", [(0, 1.92, .27), (0, 1.9, .62)], [.06, .01], 6)
for s in (1, -1):
    k.cau("#1b1b22", s * .11, 2.0, .26, .04, muc=1)
    k.ong(GO2, [(s * .38, 1.4, 0), (s * .8, 1.65, .05), (s * .95, 1.9, .05)], [.03, .025, .015], 4)
for y in (1.15, 1.32, 1.48):
    k.cau("#1b1b22", 0, y, .42 - abs(y - 1.3) * .2, .035, muc=1)
k.vanh("#e23b3b", 0, 1.64, 0, .27, .075, canh=16, ngang=5).ong("#e23b3b", [(.15, 1.62, .24), (.2, 1.3, .42)], .06, 5)
k.tru("#23232b", 0, 2.17, 0, .33, .33, .05, 14).tru("#23232b", 0, 2.36, 0, .2, .22, .36, 14).tru("#e23b3b", 0, 2.23, 0, .225, .225, .07, 14)
k.xong(dam=.3, tia=8)

k = bat_dau("cay-noel")  # cây thông Noel 14 m, đèn màu và ngôi sao
Q = thong(k, 13.6, 4.35, 1.5, 15, 1.6, .36, moi=(10, 5), tru=.1)
for i, (p, h, ng, l) in enumerate(Q):  # quả châu treo dưới đầu cành, bóng đèn bám lưng cành
    e = p + h * l * .86
    if i % 3 == 0:
        c, r = ("#a81e24", "#c79a3a", "#b8bcc0", "#24563a", "#8a1c3a")[(i // 3) % 5], .17 - .05 * e[1] / 14
        qua(k, e - UP * (r + .1), r, c, "vang" if c == "#c79a3a" else "men")
    elif i % 3 == 1:
        with k.o("den"):
            with k.chat("nhua"):
                k.them(_cau(1)[0] * .10 + e + UP * .06, _cau(1)[1], MAU[i % 6], _cau(1)[0])


def xoan(s):  # dây đèn quấn xoắn ốc từ chân lên ngọn
    a, r = s * TAU * 5.5, (4.35 * (1 - s) ** .85 + .25) * .78
    return np.array([math.cos(a) * r, 1.7 + 11.3 * s ** .95, math.sin(a) * r])


ong(k, "#1f2a20", [xoan(v) - UP * .06 * math.sin(v * 420) for v in np.linspace(0, 1, 120)], .018, 3, 119, chat="son", xa=False)
with k.o("den"), k.chat("nhua"), ban_gan(k):
    for i in range(110):
        k.them(_cau(1)[0] * (.05, .075, .05) + xoan((i + .5) / 110) - UP * .07, _cau(1)[1], ("#ffd98a", "#ffd98a", MAU[i % 6])[i % 3], _cau(1)[0])
with k.o("den"), k.chat("vang"):  # sao năm cánh vát hai mặt
    a, r = np.arange(10) * TAU / 10, np.where(np.arange(10) % 2, .5, 1.22)
    V = np.vstack([np.stack([np.sin(a) * r, 13.63 + np.cos(a) * r, 0 * a], 1), [[0, 13.63, .24], [0, 13.63, -.24]]])
    k.them(V, [[10, (i + 1) % 10, i] for i in range(10)] + [[11, i, (i + 1) % 10] for i in range(10)], "#f2c84a")
for i in range(9):  # hộp quà gói giấy, ruy băng và nơ
    a, w, h = i * TAU / 9, (.95, .7, 1.1)[i % 3], (.75, 1.0, .55)[i % 3]
    c, b = (("#9c2630", "#e0c98a"), ("#2c5a40", "#d8d4c8"), ("#d9d0bc", "#a3262e"), ("#2f4a70", "#d9b25a"))[i % 4]
    with k.tai(math.cos(a) * 3.1, 0, math.sin(a) * 3.1, ry=a * 1.7):
        with k.chat("vai"):
            k.hop(c, 0, h / 2, 0, w, h, w * .85, vat=.01)
            k.hop(c, 0, h - .06, 0, w + .05, .14, w * .85 + .05, vat=.01)
        with k.chat("son"):
            k.hop(b, 0, h / 2 + .005, 0, w * .13, h + .02, w * .85 + .06, vat=.004)
            k.hop(b, 0, h / 2 + .005, 0, w + .06, h + .018, w * .11, vat=.004)
            for q in (1, -1):
                k.ong(b, [(0, h, 0), (q * .17, h + .15, .04), (q * .26, h + .06, 0), (0, h + .01, 0)], [.02, .055, .05, .02], 4, det=.35)
xong(k, ao=1.2, xa=1100)

k = Khoi("co-trai")  # cọc cờ đỏ và cờ xanh đánh dấu đường trượt
k.ong("#e8edf0", [(0, 0, 0), (0, 1.9, 0)], .035, 5)
with k.o("mau"):
    hai_mat(k, [(0, 1.88, 0), (0, 1.2, 0), (.8, 1.54, .04)], "#ffffff")
k.xong(dam=0)

def moto(k, mau1, bong):
    """Khung chung của xe trượt tuyết: thân, yên, tay lái."""
    with k.o("mau"):
        vo(k, "#ffffff", [(-.95, .24, .42, .72), (-.4, .28, .4, .8), (.35, .34, .38, .94), (.85, .3, .4, .8), (1.15, .16, .46, .62)], 3, 14)
    hop_nhe(k, mau1, 0, .84, -.4, .4, .14, 1.05, day=True)
    k.ong(DEN, [(-.4, 1.14, .22), (-.18, 1.18, .36), (.18, 1.18, .36), (.4, 1.14, .22)], .03, 5).ong(DEN, [(0, .85, .5), (0, 1.17, .36)], .04, 5)
    with k.o("den"):
        for s in (1, -1):
            k.cau("#fff6d8", s * .16, .7, 1.02, .07, .06, .06, 1)
        k.cau("#ff4a3a", 0, .66, -.98, .12, .05, .04, 1)

k = Khoi("xe-truot-tuyet")
moto(k, "#2b2b38", 0)
hop_nhe(k, DEN, 0, .2, -.42, .44, .34, 1.3, day=True)
for s in (1, -1):
    k.ong("#c9d2d8", [(s * .42, .1, .1), (s * .42, .1, 1.1), (s * .42, .34, 1.42)], .05, 5).ong(CROM, [(s * .42, .12, .7), (s * .18, .5, .65)], .035, 4)
hoan(k)

k = Khoi("xe-dia-hinh")  # xe bốn bánh chạy cát
moto(k, "#2b2b38", 0)
for s in (1, -1):
    for z in (-.66, .72):
        with k.o("mau"):
            hop_nhe(k, "#ffffff", s * .5, .76, z, .42, .06, .74, day=True)
    k.ong(CROM, [(s * .3, .46, -.66), (s * .56, .32, -.66)], .04, 4).ong(CROM, [(s * .3, .46, .72), (s * .56, .32, .72)], .04, 4)
k.ong(DEN, [(-.3, .6, 1.25), (0, .64, 1.34), (.3, .6, 1.25)], .04, 5)
hoan(k)

# ===== ĐẢO NGỌC =====
k = Khoi("biet-thu")  # biệt thự hiện đại 14 x 9 m, mặt tiền +z
hop_nhe(k, "#d9d2c0", 0, .2, 1, 17, .4, 14)
with k.o("tuong"):
    hop_nhe(k, "#ffffff", -2, 2, 0, 10, 3.3, 8)
    hop_nhe(k, "#ffffff", 2, 5.3, -.6, 10, 3.2, 7, day=True)
hop_nhe(k, "#a8713d", 5, 2, -1.4, 4, 3.3, 5)
hop_nhe(k, "#f4f1e8", 2, 7.05, -.4, 11, .3, 8.4, day=True).hop("#f4f1e8", -3.4, 3.78, .3, 8.4, .26, 9)
with k.o("den"):
    tam(k, KINH[1], -2.2, 2.1, 4.03, 7.4, 2.5)
    tam(k, KINH[0], 2, 5.3, 2.93, 8.2, 2.3)
    tam(k, KINH[2], 7.03, 5.3, -.6, 4.6, 2, math.pi / 2)
for x in np.linspace(-5.9, 1.5, 6):
    hop_nhe(k, "#3a3d46", x, 2.1, 4.06, .09, 2.6, .06, day=True)
for x in np.linspace(-2.1, 6.1, 6):
    hop_nhe(k, "#3a3d46", x, 5.3, 2.96, .09, 2.4, .06, day=True)
hop_nhe(k, "#6b4028", 4.6, 1.7, 1.14, 1.3, 2.5, .08, day=True)
for x in np.linspace(-7, .4, 9):  # lan can sân thượng
    k.ong("#c9d2d8", [(x, 3.9, 4.6), (x, 4.8, 4.6)], .03, 4)
k.ong("#c9d2d8", [(-7.4, 4.8, 4.6), (.7, 4.8, 4.6)], .04, 4)
k.xong(dam=.45, tia=8)

k = Khoi("be-boi")  # bể bơi 9 x 4,6 m
hop_nhe(k, "#efe6d2", 0, .12, 0, 11, .24, 6.6)
with k.o("den"):
    hop_nhe(k, "#4fd0e0", 0, .2, 0, 9, .12, 4.6)
for i in range(9):
    hop_nhe(k, "#8fe6ee", -4 + i, .27, math.sin(i * 1.7) * 1.4, .7, .01, .08, ry=i * .4)
for s in (1, -1):
    k.ong(CROM, [(4.3, .24, s * .3 + 1.4), (4.3, .95, s * .3 + 1.4), (4.75, .24, s * .3 + 1.4)], .035, 5)
k.xong(dam=.2, tia=5)

k = Khoi("ghe-tam-nang")  # hai ghế nằm và ô
for s in (1, -1):
    hop_nhe(k, "#c98f4e", s * .95, .3, 0, .75, .08, 1.9, day=True)
    hop_nhe(k, "#fff7ea", s * .95, .39, .2, .68, .1, 1.4, day=True).hop("#fff7ea", s * .95, .62, -.78, .68, .1, .8, rx=.75)
    for z in (-.8, .8):
        hop_nhe(k, GO2, s * .95, .14, z, .7, .28, .07)
k.ong("#f4f1e8", [(0, 0, -.5), (0, 2.6, -.5)], .04, 5)
with k.o("mau"):
    for i in range(10):
        a, b = i * TAU / 10, (i + 1) * TAU / 10
        V = [(math.cos(a) * 1.7, 2.15, math.sin(a) * 1.7 - .5), (math.cos(b) * 1.7, 2.15, math.sin(b) * 1.7 - .5), (0, 2.75, -.5)]
        k.them(V * 2, [[1, 0, 2], [3, 4, 5]], np.array([mau("#ffffff") * (.78 if i % 2 else 1)] * 6))
k.xong(dam=.2, tia=6)

k = Khoi("nha-lang-nuoc")  # bungalow trên cọc, mái lá
for x in (-2.6, 2.6):
    for z in (-2.6, 2.6):
        k.tru(GO2, x, -.6, z, .16, .18, 4.2, 6)
hop_nhe(k, "#b9824a", 0, 1.5, .4, 7.4, .2, 7.6, day=True)
hop_nhe(k, "#e2c79a", 0, 2.8, -.4, 5, 2.4, 4.8)
hop_nhe(k, "#6b4028", 0, 2.6, 2.03, 1.3, 2, .06, day=True)
with k.o("den"):
    for x in (-1.7, 1.7):
        tam(k, KINH[1], x, 2.8, 2.02, 1, 1.1)
k.tien(TRANH, [(3.8, 4.7), (3.95, 4.7), (5.2, 2.6), (6.7, .25), (6.9, .05)], 14, tam=(0, -.2))
k.tien("#8a6a3a", [(3.6, 3.0), (3.8, 4.7)], 14, tam=(0, -.2), dau=False)
for s in (1, -1):
    k.ong(GO, [(s * 3.6, 1.6, 4.1), (s * 3.6, 2.5, 4.1), (s * 3.6, 2.5, -3)], .05, 4)
k.xong(dam=.5, tia=8)

k = Khoi("cong-chao")  # cổng chào Đảo Ngọc: hai vỏ sò và viên ngọc
for s in (1, -1):
    k.tien("#f4ecd8", [(0, 1.3), (.5, 1.3), (.6, .9), (7, .7), (7.2, 1), (7.5, 1)], 14, tam=(s * 6.5, 0))
    for i in range(9):
        a = math.pi * (i + .5) / 9
        k.ong("#ffc9b0" if i % 2 else "#ffe4d4", [(s * 6.5, 7.6, 0), (s * 6.5 + math.cos(a) * 1.7, 7.6 + math.sin(a) * 1.7, .2)], [.1, .32], 5)
k.ong("#2fb8d6", [(-6.5, 7, 0), (-3, 8.6, 0), (0, 9.1, 0), (3, 8.6, 0), (6.5, 7, 0)], .34, 8)
with k.o("den"):
    k.cau("#fff7fb", 0, 10.4, 0, 1.15, muc=2)
k.ong("#ffc9b0", [(-1.3, 9.4, 0), (0, 9.1, .2), (1.3, 9.4, 0)], .3, 6)
k.xong(dam=.3, tia=6)

k = Khoi("xe-dien")  # xe điện chở khách, mui bạt
with k.o("mau"):
    vo(k, "#ffffff", [(-1.6, .7, .36, .74), (-1.2, .76, .34, .82), (.9, .76, .34, .78), (1.35, .72, .36, 1.05), (1.62, .6, .42, .95)], 4, 16)
    hop_nhe(k, "#ffffff", 0, 2.0, -.1, 1.7, .1, 3.0, day=True)
for x in (-.72, .72):
    for z in (-1.45, 1.05):
        k.ong(CROM, [(x, .8, z), (x, 1.98, z * .92)], .03, 5)
for z in (-1.0, .1):
    hop_nhe(k, "#f4ecd8", 0, .92, z, 1.3, .16, .56, day=True).hop("#f4ecd8", 0, 1.25, z - .3, 1.3, .55, .1, rx=-.12)
k.vanh(DEN, -.36, 1.2, .82, .17, .025, rx=1.0, canh=14, ngang=4)
tam(k, "#cfe6ee", 0, 1.42, 1.24, 1.36, .7, 0, -.18)
with k.o("den"):
    for s in (1, -1):
        k.cau("#fff6d8", s * .5, .74, 1.6, .1, .09, .05, 1).cau("#ff4a3a", s * .5, .62, -1.6, .08, .07, .05, 1)
hoan(k)
xuat("vung-moi", 2)
