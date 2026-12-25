"""Đảo Trăng Rằm: cung trăng, cây đa chú Cuội, phố đèn Trung Thu, dinh thự và mê cung, con Lươn Máy của phần ba cốt truyện.

Chạy: python3 trang_ram.py  (hoặc blender -b -P trang_ram.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *
from thu_vien import _cau as bau

don_canh()
mac_dinh(nau="vo-cay", be="vai", do="vai", vang="vai", trang="long", xanh_la="la-xanh", xam="da")
DO, VANG, TIM, XANH, HONG, GO, GO2, KEM = "#e8302a", "#ffd23f", "#7a3f9a", "#39a0c4", "#e6478f", "#6b4028", "#8a5a34", "#fbf3e2"
SAC = (DO, VANG, "#7fc04a", XANH, HONG, "#ff8a3d")


def sao5(k, x, y, z, R, c, c2=VANG, day=.34, ry=0, vong=True):
    """Đèn ông sao: ngôi sao phồng hai mặt, vòng tròn bao ngoài."""
    with k.tai(x, y, z, ry=ry):
        P = [(math.sin(i * TAU / 10) * R * (1 if i % 2 == 0 else .42), math.cos(i * TAU / 10) * R * (1 if i % 2 == 0 else .42), 0) for i in range(10)]
        with k.o("den"):
            for s in (1, -1):
                k.them(P + [(0, 0, s * R * day)], [[(i + 1) % 10, i, 10] if s > 0 else [i, (i + 1) % 10, 10] for i in range(10)], np.array([mau(c) * 1.05 if i % 2 == 0 else mau(c2) for i in range(10)] + [mau(c2)]))
        if vong:
            k.vanh(c2, 0, 0, 0, R * 1.04, R * .035, rx=math.pi / 2, canh=20, ngang=4)
    return k


def ca_chep(k, x, y, z, s, c="#ff5a2a", ry=0):
    """Đèn cá chép: thân thuôn, vảy vàng, vây xoè."""
    with k.tai(x, y, z, ry=ry, s=s):
        with k.o("den"):
            for i, (zz, r) in enumerate(((.72, .24), (.42, .38), (.08, .44), (-.26, .38), (-.56, .26), (-.8, .14))):
                k.cau(c if i % 2 else VANG, 0, 0, zz, r * .72, r, .27, 2)
            for t in (1, -1):
                k.la(VANG, (0, 0, -.86), (0, t * .8, -.7), .75, .36, c2=c, cong=0, phap=(1, 0, 0))
                k.la(VANG, (t * .24, -.14, .24), (t * .9, -.6, -.5), .5, .26, c2=c, cong=0)
            k.la(VANG, (0, .36, .3), (0, .55, -.9), .8, .34, c2=c, cong=0, phap=(1, 0, 0))
        for t in (1, -1):
            k.cau("#ffffff", t * .15, .1, .8, .085, muc=1).cau("#16161c", t * .19, .11, .85, .045, muc=1)
            k.ong(VANG, [(t * .08, -.08, .94), (t * .26, -.12, 1.08), (t * .3, -.26, 1.12)], [.022, .016, .008], 4)
    return k


k = Khoi("cung-trang")  # trăng khuyết cao 20 m dựng trên mây, trong lòng trăng có thuỷ đình
R, n = 9.0, 40
with k.tai(0, 11.4, 0, rz=.5):
    ngoai = [(math.sin(a) * R, math.cos(a) * R) for a in np.linspace(-.42 * math.pi, 1.42 * math.pi, n)]
    trong = []
    for x, y in ngoai:  # vòng trong lệch lên trên, hai đầu nhọn
        d = np.array([x, y - 3.6]); d = d / np.linalg.norm(d) * 7.1
        trong.append((d[0], d[1] + 3.6) if np.linalg.norm((d[0], d[1] + 3.6)) < R * .995 else (x * .985, y * .985))
    V, F = [], []
    for (x, y), (u, v) in zip(ngoai, trong):
        m = ((x + u) / 2, (y + v) / 2); w = min(1.5, math.hypot(x - u, y - v) * .3)
        V += [(x, y, 0), (*m, w), (u, v, 0), (*m, -w)]
    for i in range(n - 1):
        for j in range(4):
            F.append([4 * i + j, 4 * (i + 1) + j, 4 * (i + 1) + (j + 1) % 4, 4 * i + (j + 1) % 4])
    with k.o("sang"):
        k.them(V, F, "#fff0b0")
        for i in range(9):  # vết lõm trên mặt trăng
            a = math.pi * (.1 + i * .1) + .2
            k.cau("#e8cf7a", math.sin(a) * 6.6, math.cos(a) * 6.6 - .8, .72, .28 + .2 * (i % 3), None, .12, 1)
for i in range(16):  # mây
    a = i * TAU / 16
    k.cau("#f4f0ff", math.cos(a) * 5.2, .5 + .3 * (i % 3), math.sin(a) * 3.4, 1.7 + .5 * (i % 2), 1.1, 1.5, 2)
k.cau("#ffffff", 0, .8, 0, 5.4, 1.3, 3.4, 2)
with k.tai(.2, 4.2, 0):  # thuỷ đình ngồi trong lòng trăng
    hop_nhe(k, "#e9dcf5", 0, .1, 0, 5.4, .5, 3.6, day=True)
    for x in (-2.1, -.7, .7, 2.1):
        for z in (-1.3, 1.3):
            k.tru(DO, x, 1.6, z, .13, .13, 2.6, 6)
    with k.o("den"):
        hop_nhe(k, "#ffcf6a", 0, 1.5, 0, 3.2, 2.2, 1.7)
    mai_doc(k, "#6a4fa8", 0, 2.9, 0, 5.4, 3.6, 1.2, nho=.6, song=9)
    mai_doc(k, "#6a4fa8", 0, 4.3, 0, 2.8, 2, .9, nho=.4, song=5)
    hop_nhe(k, "#f7e2b0", 0, 4, 0, 2.6, .7, 1.8)
nhe_xong(k, dam=.3)

k = Khoi("cay-da-cuoi")  # cây đa cao 22 m của chú Cuội, rễ phụ buông thành rèm
for i in range(9):
    a = i * TAU / 9
    k.ong("#7a6250", [(math.cos(a) * 4.6, -.3, math.sin(a) * 4.6), (math.cos(a) * 2.3, .9, math.sin(a) * 2.3), (math.cos(a) * 1.3, 4, math.sin(a) * 1.3), (math.cos(a) * 1.1, 8.5, math.sin(a) * 1.1)], [.25, .85, .95, .7], 7, c2="#8f7660")
CANH = []
for i in range(9):
    a, L, y = i * TAU / 9 + .3, 6.4 + 1.7 * (i % 3), 11.5 + 1.6 * (i % 4)
    q = (math.cos(a) * L, y, math.sin(a) * L)
    CANH.append(q)
    k.ong("#8f7660", [(0, 7, 0), (math.cos(a) * L * .5, y - 2, math.sin(a) * L * .5), q], [.8, .5, .25], 6)
    for j in range(3):  # rễ phụ
        u = (.62 + .17 * j)
        x, z = math.cos(a + .06 * j) * L * u, math.sin(a + .06 * j) * L * u
        k.ong("#9b8468", [(x, y - 1.4, z), (x * 1.02, y * .45, z * 1.02), (x, -.1 if (i + j) % 3 == 0 else 2.6 + j, z)], [.11, .08, .1 if (i + j) % 3 == 0 else .02], 5)
xanh = ("#3f7f3a", "#4f9444", "#5fa64c", "#38703a")
for i, (x, y, z) in enumerate(CANH + [(0, 16.5, 0), (3, 18, 2), (-3, 18.4, -1.5), (1, 19.5, -3.4)]):
    for j in range(4):
        a = j * 1.57 + i
        r = 2.6 + .7 * ((i + j) % 3)
        P, F = bau(2)
        go = 1 + .16 * np.sin(P[:, 0] * 5 + i) * np.cos(P[:, 2] * 6 + j)
        V = P * go[:, None] * (r, r * .68, r)
        k.them(V + (x + math.cos(a) * 1.9, y + .5 * (j % 2), z + math.sin(a) * 1.9), F, np.array([tron(mau(xanh[(i + j) % 4]) * .72, mau(xanh[(i + j) % 4]) * 1.18, float(t)) for t in (P[:, 1] + 1) / 2]))
k.xong(ao=3, dam=.7, tia=10)

k = Khoi("sap-den")  # sạp bán lồng đèn 4,4 x 2,6 m, mặt trước +z
hop_nhe(k, GO2, 0, .5, .7, 4.2, 1, .9)
hop_nhe(k, GO, 0, 1.03, .7, 4.4, .08, 1.1, day=True)
hop_nhe(k, "#a8332c", 0, 1.3, -1.1, 4.2, 2.6, .1)
for x in (-2.1, 2.1):
    for z in (-1.1, 1.2):
        k.ong(GO, [(x, 0, z), (x, 2.9, z)], .06, 5)
for i in range(8):
    x = -2.45 + i * .7
    k.them([(x, 3.25, -1.4), (x + .7, 3.25, -1.4), (x + .7, 2.75, 1.7), (x, 2.75, 1.7), (x, 2.45, 1.72), (x + .7, 2.45, 1.72)], [[0, 3, 2, 1], [3, 4, 5, 2]], DO if i % 2 else KEM)
    k.them([(x, 3.2, -1.4), (x + .7, 3.2, -1.4), (x + .7, 2.7, 1.7), (x, 2.7, 1.7)], [[0, 1, 2, 3]], "#8a3a30")
for i, x in enumerate((-1.7, -.85, 0, .85, 1.7)):
    k.ong(GO, [(x, 2.9, 1.1), (x, 2.45, 1.1)], .012, 3)
    if i % 2:
        ca_chep(k, x, 2.1, 1.1, .34, ("#ff5a2a", HONG)[i // 2 % 2], ry=1.57)
    else:
        sao5(k, x, 2.1, 1.1, .34, SAC[i], VANG if i else "#ffffff")
for i in range(6):
    with k.o("den"):
        k.tien(SAC[i], [(1.1, .06), (1.18, .15), (1.3, .17), (1.42, .14), (1.5, .06)], 8, tam=(-1.7 + i * .68, .7))
for i in range(4):
    sao5(k, -1.5 + i, 1.95, -1.02, .3, SAC[(i + 2) % 6])
nhe_xong(k, dam=.35, tia=8)

k = Khoi("den-sao")  # cột đèn ông sao cao 5 m
k.tru("#4a3a5a", 0, .2, 0, .22, .3, .4, 8).ong("#4a3a5a", [(0, .3, 0), (0, 3.9, 0)], [.09, .06], 6)
sao5(k, 0, 4.6, 0, .72, DO)
for t in (1, -1):
    k.ong("#e6478f", [(0, 3.85, 0), (t * .12, 3.5, 0), (t * .06, 3.1, 0)], [.05, .035, .01], 4)
nhe_xong(k, dam=.2, tia=6)

k = Khoi("den-ca")  # đèn cá chép khổng lồ dài 8 m trên giá tre
for x in (-1.3, 1.3):
    for z in (-1.8, 1.8):
        k.ong("#b98f3f", [(x * 1.4, 0, z), (x * .4, 3.2, z)], .1, 6)
k.ong("#b98f3f", [(0, 3.2, -2.4), (0, 3.2, 2.4)], .12, 6)
ca_chep(k, 0, 5, 0, 4)
nhe_xong(k, dam=.25, tia=8)

k = Khoi("hang-rao")  # một đoạn rào cây xén 5,6 x 0,9 m, cao 2,3 m
hop_nhe(k, "#6b5a48", 0, .08, 0, 5.7, .16, 1)
for i in range(4):
    x = -2.1 + i * 1.4
    hop_nhe(k, ("#3f8a45", "#479650", "#3b8040", "#4a9a4c")[i], x, 1.2, 0, 1.42, 2.2, .86 + .06 * (i % 2), tren=(1, .92))
for i in range(9):
    k.cau("#5cab58", -2.5 + i * .62, 2.25, .1 * (-1) ** i, .34, .2, .36, 1)
for i in range(5):
    k.cau(("#ffffff", HONG, VANG)[i % 3], -2.3 + i * 1.1, .9 + .5 * (i % 3), .46, .08, muc=1).cau(("#ffffff", HONG, VANG)[(i + 1) % 3], -1.9 + i * 1.1, 1.3 - .3 * (i % 3), -.46, .08, muc=1)
nhe_xong(k, dam=.35, tia=6)

k = Khoi("dinh-nguyet")  # dinh thự Bà Nguyệt 24 x 10 m, mặt tiền +z có cửa tròn như trăng
hop_nhe(k, "#d8d0e4", 0, .3, 0, 25, .6, 12)
for i in range(3):
    hop_nhe(k, "#c9bfd8", 0, .15 + i * .15, 6.6 - i * .35, 7, .3, 1.2)
with k.o("tuong"):
    hop_nhe(k, "#ffffff", 0, 3, 0, 22, 4.8, 9)
    hop_nhe(k, "#ffffff", 0, 7.4, -.6, 13, 3.6, 7)
for x in np.linspace(-10.4, 10.4, 8):
    if abs(x) > 2.5:
        k.tru("#5b3a7a", float(x), 2.9, 5.1, .24, .28, 4.8, 8)
hop_nhe(k, "#5b3a7a", 0, 5.3, 5, 23, .4, .6, day=True)
mai_doc(k, "#4a3a72", 0, 5.5, .3, 23, 11, 2.2, nho=.8, song=26)
mai_doc(k, "#4a3a72", 0, 9.2, -.6, 13, 7, 2, nho=.8, song=16, hoi="tuong")
with k.o("den"):
    a = np.linspace(0, TAU, 24, endpoint=False)
    k.them([(math.cos(q) * 1.75, 2.7 + math.sin(q) * 1.75, 4.53) for q in a], [list(range(24))], "#ffdf8a")
    for x in (-8.9, -5.9, 5.9, 8.9):
        tam(k, KINH[1], x, 3, 4.53, 1.7, 2.4)
    for x in (-4.4, -1.5, 1.5, 4.4):
        tam(k, KINH[2], x, 7.5, 2.93, 1.6, 2)
    for s in (1, -1):
        for z in (-2.6, .2, 3):
            tam(k, KINH[0], s * 11.03, 3, z, 1.6, 2.4, s * math.pi / 2)
k.vanh("#c9a227", 0, 2.7, 4.56, 1.85, .14, rx=math.pi / 2, canh=26, ngang=5)
hop_nhe(k, "#3a2450", 0, 1.9, 4.58, 1.5, 2.6, .08, day=True)
with k.o("sang"):  # vầng trăng trên nóc
    k.vanh("#fff0b0", 0, 13.1, -.6, 1.2, .2, rx=math.pi / 2, canh=22, ngang=6)
nhe_xong(k, dam=.5)

k = Khoi("mam-co")  # mâm cỗ trông trăng dài 5 m
hop_nhe(k, GO, 0, .72, 0, 5, .1, 1.7, day=True)
for x in (-2.2, 2.2):
    for z in (-.65, .65):
        hop_nhe(k, GO, x, .36, z, .14, .72, .14)
hop_nhe(k, DO, 0, .79, 0, 4.6, .03, 1.75, day=True)
for i in range(3):  # tháp bánh trung thu
    for j in range(3 - i):
        k.tien("#d9973f", [(.8 + i * .14, .17), (.86 + i * .14, .19), (.93 + i * .14, .17)], 10, tam=(-1.6 + j * .4 + i * .2, .2))
k.cau("#c9d977", 0, 1.08, 0, .3, .28, .3, 2).cau("#c9d977", .55, 1, .1, .2, muc=2).cau("#ff9a3d", .9, .95, -.2, .14, muc=1).cau(DO, 1.1, .95, .15, .13, muc=1).cau("#ff9a3d", 1.3, .95, -.05, .14, muc=1)
for i in range(6):
    k.ong("#f2d94a", [(-.55 + i * .05, .84, -.5), (-.5 + i * .06, .98, -.3), (-.46 + i * .07, 1, -.06)], [.03, .045, .02], 5)
k.cau("#ffffff", 1.8, 1.02, 0, .24, .2, .16, 2).cau("#ffffff", 1.62, 1.2, 0, .13, muc=2).cau("#16161c", 1.52, 1.22, .06, .02, muc=1).cau("#16161c", 1.52, 1.22, -.06, .02, muc=1)
for s in (1, -1):
    k.la("#ffffff", (1.66, 1.28, s * .07), (.2, .6, s * .6), .18, .1, cong=.2)
sao5(k, -2.1, 1.35, -.3, .3, DO)
nhe_xong(k, dam=.35, tia=8)

k = Khoi("tho-ngoc")  # thỏ ngọc cao 1 m, mặt nhìn +z
k.cau("#ffffff", 0, .34, -.08, .27, .3, .36, 2).cau("#ffffff", 0, .68, .2, .2, .19, .2, 2).cau("#ffffff", 0, .36, -.46, .1, muc=1)
for s in (1, -1):
    k.cau("#ffffff", s * .09, 1, .1, .055, .24, .045, 2, xoay_=(-.2, 0, -s * .16)).cau("#ffb7cf", s * .095, 1, .14, .03, .17, .02, 1, xoay_=(-.2, 0, -s * .16))
    k.cau("#ffffff", s * .15, .08, .2, .08, .07, .16, 1).cau("#ffffff", s * .2, .16, -.14, .1, .16, .2, 1)
    k.cau("#d9304a", s * .13, .72, .35, .035, muc=1)
k.cau("#ff8fb3", 0, .66, .4, .028, muc=1)
nhe_xong(k, dam=.3, tia=8)

k = Khoi("den-ong-sao")  # đèn ông sao cầm tay, cán ở gốc toạ độ
k.ong("#b98f3f", [(0, 0, 0), (0, .5, .5)], .014, 4)
sao5(k, 0, .52, .56, .24, DO, day=.3)
nhe_xong(k, dam=0)

k = Khoi("den-keo-quan")  # đèn kéo quân khổng lồ, quay quanh trục đứng
with k.o("den"):
    a = np.arange(8) * TAU / 8
    for i in range(8):
        q = a[i] + TAU / 16
        tam(k, "#ffcf6a" if i % 2 else "#ffb35c", math.sin(q) * 1.85, 2.1, math.cos(q) * 1.85, 1.5, 2.7, q)
for i in range(8):
    q = a[i] + TAU / 16
    k.ong(DO, [(math.sin(a[i]) * 2, .6, math.cos(a[i]) * 2), (math.sin(a[i]) * 2, 3.6, math.cos(a[i]) * 2)], .07, 5)
    with k.tai(math.sin(q) * 1.88, 1.2, math.cos(q) * 1.88, ry=q):  # bóng người, ngựa, voi cắt giấy
        hop_nhe(k, "#5a1f2a", 0, .72, 0, .5 if i % 2 else .8, .5, .02, day=True)
        k.cau("#5a1f2a", .22 if i % 2 == 0 else 0, 1.16, 0, .16, .18, .01, 1)
        for x in (-.2, .2):
            hop_nhe(k, "#5a1f2a", x if i % 2 == 0 else x * .6, .28, 0, .1, .5, .02, day=True)
k.tien("#a8332c", [(3.5, 2.2), (3.7, 2.35), (4.4, .9), (5, .12)], 8)
k.tien("#a8332c", [(.2, 1.3), (.55, 2.2), (.7, 2.15)], 8)
for i in range(8):
    k.ong(VANG, [(math.sin(a[i]) * 2.3, 3.65, math.cos(a[i]) * 2.3), (math.sin(a[i]) * 2.6, 3.85, math.cos(a[i]) * 2.6), (math.sin(a[i]) * 2.6, 3.1, math.cos(a[i]) * 2.6)], [.05, .04, .02], 4)
nhe_xong(k, dam=.3, tia=8)

THEP, THEP2 = "#5b6b86", "#7f8fa8"
k = Khoi("luon-dau")  # đầu Lươn Máy dài 6 m, há miệng về +z, gáy ở z = -2.6
k.cau(THEP, 0, 0, -1.2, 1.7, 1.55, 1.9, 3)
with k.tai(0, .3, 0, rx=-.12):
    k.cau(THEP2, 0, .35, 1.1, 1.5, .85, 2.3, 3)
with k.tai(0, -.35, 0, rx=.34):
    k.cau(THEP, 0, -.55, 1, 1.3, .5, 2, 3)
    for i in range(7):
        for s in (1, -1):
            k.tien("#f4efe0", [(-.2, .13), (.24, .01)], 5, tam=(s * (1.02 - .11 * i), .5 + i * .38))
k.cau("#c9304b", 0, -.2, .7, 1, .5, 1.5, 2)
with k.o("sang"):
    for s in (1, -1):
        k.cau("#ffe04a", s * 1.15, .95, 1, .42, muc=2)
for s in (1, -1):
    k.cau("#1b1b22", s * 1.42, 1, 1.26, .17, muc=1).vanh("#c9a227", s * 1.12, .95, .98, .46, .08, ry=s * .9, rx=math.pi / 2, canh=14, ngang=5)
    k.la("#e8a02a", (s * 1.4, -.1, -1), (s * .9, .1, -.7), 2.6, 1.4, c2="#c9304b", cong=.1)
    for i in range(6):
        k.cau("#c9a227", s * 1.5, .5 - i * .2, -1.6 + i * .28, .09, muc=1)
for i in range(4):
    k.la("#e8a02a", (0, 1.3, .8 - i * .9), (0, .9, -.7), 1.5 - i * .1, .8, c2="#c9304b", cong=0, phap=(1, 0, 0))
k.tru("#3a3d46", 0, 1.9, -.4, .3, .34, 1, 10)
nhe_xong(k, dam=.5)

k = Khoi("luon-dot")  # một đốt thân Lươn Máy, trục dọc theo z, dài 2 m
k.cau(THEP, 0, 0, 0, 1.45, 1.45, 1.25, 2)
k.vanh("#c9a227", 0, 0, .72, 1.28, .16, rx=math.pi / 2, canh=16, ngang=5)
k.la("#e8a02a", (0, 1.2, .5), (0, .8, -.8), 1.4, .9, c2="#c9304b", cong=0, phap=(1, 0, 0))
for i in range(6):
    a = i * TAU / 6 + .5
    k.cau("#c9a227", math.cos(a) * 1.4, math.sin(a) * 1.4, 0, .1, muc=1)
nhe_xong(k, dam=.4, tia=8)

xuat("trang-ram", cach=26)
