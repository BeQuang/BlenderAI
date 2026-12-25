"""Hội Chợ Đêm: cổng, sân khấu lô tô, lồng cầu, cột Mai Hoa Thung, quầy ném vòng, chai, vòng, xe kẹo bông.

Chạy: python3 hoi_cho.py  rồi  python3 dong_goi.py
"""
from nhe import *
from xe_co_khuon import *

don_canh()
mac_dinh(nau="go-tron", be="go-tron", do="vai", trang="vai", xam="kim-loai")
DO, DO2, VANG, KEM, GO, GO2, SAT, XANH, HONG = "#c8262c", "#8f1a20", "#ffc93a", "#fff3d9", "#8a5a34", "#b07a48", "#5b6474", "#2f8fb8", "#ef7fa6"
DEN_XE = "#22242c"
DEN = ("#e8a01f", "#d8362f", "#2f8fd0", "#3f9f4a", "#b04fc0")

k = Khoi("cong-hoi-cho")  # cổng vòm rộng 9 m, đầu lân ở giữa
for s in (-1, 1):
    k.tru(DO, s * 4.2, 2.6, 0, .34, .4, 5.2, 14)
    k.tru(VANG, s * 4.2, .3, 0, .52, .56, .6, 14).tru(VANG, s * 4.2, 5.25, 0, .46, .4, .22, 14)
    for i in range(6):
        k.vanh(VANG, s * 4.2, .9 + i * .75, 0, .385 - i * .008, .03, canh=14, ngang=4)
    with k.o("sang"):
        k.cau(DEN[0], s * 4.2, 5.65, 0, .34, .34, .34, 2)
A = [(4.2 * math.cos(a), 4.7 + 1.7 * math.sin(a), 0) for a in np.linspace(0, math.pi, 17)]
k.ong(DO2, A, .26, 8)
k.ong(VANG, [(x, y + .3, z) for x, y, z in A], .07, 6)
k.hop(DO, 0, 5.0, .02, 5.6, 1.15, .22); k.hop(VANG, 0, 5.0, 0, 5.9, 1.42, .14)
for i in range(7):  # dòng chữ cách điệu
    k.hop(KEM, -2.1 + i * .7, 5.05, .15, .42, .5 if i % 2 else .62, .04); k.hop(DO, -2.1 + i * .7, 5.05, .175, .16, .26, .03)
with k.o("sang"):
    for i, (x, y, z) in enumerate(A):
        k.cau(DEN[i % 5], x, y + .02, .3, .1, .1, .1, 1)
k.xong(dam=.3, tia=2)

k = Khoi("san-khau-lo-to")  # sân khấu 10 x 5 m, sàn cao .7 m, mặt trước +z
k.hop(GO, 0, .35, 0, 10, .7, 5); k.hop(GO2, 0, .72, 0, 9.8, .06, 4.8)
for i in range(10):
    k.hop((DO, KEM)[i % 2], -4.5 + i, .34, 2.52, 1.0, .62, .04)
k.hop("#5a1a4a", 0, 3.1, -2.35, 9.6, 4.8, .12)
for i in range(13):  # rèm nhung hai bên
    x = 4.7 - i * .16
    for s in (-1, 1):
        k.tru(DO if i % 2 else DO2, s * x, 3.0, -1.9 + .1 * (i % 2), .11, .14, 4.5, 6)
k.hop(DO, 0, 5.5, -.2, 10.2, .9, .3); k.hop(VANG, 0, 5.5, -.25, 10.5, 1.12, .2)
for i in range(9):
    k.cau(KEM, -3.6 + i * .9, 5.5, -.02, .3, .3, .06, 2); k.hop(DO2, -3.6 + i * .9, 5.5, .05, .12, .3, .03)
for s in (-1, 1):
    k.tru(VANG, s * 4.8, 3.1, -.2, .13, .15, 5.0, 10); k.hop("#23252e", s * 4.3, 1.5, 1.6, .9, 1.5, .7)
    for y in (1.15, 1.8):
        k.cau("#3c4150", s * 4.3, y, 1.95, .28, .28, .06, 2)
with k.o("sang"):
    for i in range(22):
        k.cau(DEN[i % 5], -4.95 + i * .4714, 4.98, .02, .08, .08, .08, 1)
    for i in range(18):
        a = i * TAU / 18
        k.cau(DEN[0], 1.9 * math.cos(a), 3.2 + 1.35 * math.sin(a), -2.25, .08, .08, .06, 1)
k.cau(HONG, 0, 3.2, -2.3, 1.65, 1.15, .05, 3); k.cau(KEM, 0, 3.2, -2.27, 1.3, .85, .05, 3)
for i, x in enumerate((-.75, -.25, .25, .75)):
    k.hop((DO, XANH, "#3f9f4a", VANG)[i], x, 3.2 + .08 * (-1) ** i, -2.2, .34, .62, .05)
k.xong(dam=.3, tia=2)

k = Khoi("long-cau")  # lồng quay số, tâm quay ở y = 0
for i in range(8):
    a = i * TAU / 8
    k.ong(VANG, [(-.55, .12 * math.cos(a), .12 * math.sin(a)), (-.3, .42 * math.cos(a), .42 * math.sin(a)), (.3, .42 * math.cos(a), .42 * math.sin(a)), (.55, .12 * math.cos(a), .12 * math.sin(a))], .022, 5)
for x in (-.3, 0, .3):
    k.vanh(VANG, x, 0, 0, .43 if x else .44, .022, rz=math.pi / 2, canh=20, ngang=4)
for i in range(16):
    a, r = i * 2.4, .08 * math.sqrt(i)
    k.cau(DEN[i % 5], (i % 5 - 2) * .13, r * math.cos(a) - .06, r * math.sin(a), .085, .085, .085, 2)
k.ong(SAT, [(-.85, 0, 0), (.95, 0, 0)], .03, 6); k.ong(SAT, [(.95, 0, 0), (.95, .3, 0), (1.12, .3, 0)], .028, 6)
k.xong(dam=.1, tia=1, dat=False)
k = Khoi("gia-long")  # bàn và giá đỡ lồng, trục ở y = 1.55
k.hop(DO, 0, .5, 0, 2.2, 1.0, .9); k.hop(VANG, 0, 1.02, 0, 2.35, .08, 1.02)
for s in (-1, 1):
    k.ong(SAT, [(s * .75, 1.05, .25), (s * .75, 1.58, 0), (s * .75, 1.05, -.25)], .035, 6)
k.xong(dam=.2, tia=2, dat=False)

k = Khoi("cot-thung")  # cột thép cao 1 m, đỉnh ở y = 0, kéo dài được
k.tru(SAT, 0, -.5, 0, .09, .11, 1.0, 12)
k.xong(dam=.15, tia=1, dat=False)
k = Khoi("dia-thung")  # mặt đứng của cột: hai đĩa đỏ cho hai người múa
for z in (-.52, .52):
    k.tru(DO, 0, -.04, z, .3, .3, .08, 18).tru(VANG, 0, .005, z, .22, .22, .02, 16)
k.ong(SAT, [(0, -.12, -.6), (0, -.12, .6)], .06, 6)
k.xong(dam=.1, tia=1, dat=False)
k = Khoi("loc-do")  # cây nêu treo lộc cuối hàng cột
k.ong("#5f8a3a", [(0, 0, 0), (0, 3.4, 0), (.5, 4.9, 0), (1.3, 5.4, 0)], [.07, .06, .04, .02], 7)
for i in range(6):
    k.la("#6fa54a", (.3 + i * .16, 4.6 + i * .13, 0), (math.cos(i * 2), -.3, math.sin(i * 2)), .6, .12, None, .2, dot=2)
k.ong(VANG, [(1.3, 5.4, 0), (1.3, 4.7, 0)], .015, 4)
with k.o("sang"):
    k.cau("#d8362f", 1.3, 4.4, 0, .34, .4, .34, 2)
k.tru(VANG, 1.3, 4.78, 0, .16, .16, .06, 10).tru(VANG, 1.3, 4.0, 0, .14, .14, .06, 10)
k.xong(dam=.1, tia=1)

k = Khoi("quay-nem")  # quầy ném vòng: người đứng ở x = 0 nhìn về +x, chai đặt trên bậc từ x = 3
k.hop(XANH, .75, .48, 0, .5, .96, 4.6); k.hop(KEM, .75, .99, 0, .7, .07, 4.8)
for i in range(6):
    k.hop((DO, KEM)[i % 2], .49, .48, -1.92 + i * .766, .03, .9, .7)
for i, (x, y) in enumerate(((3.4, .5), (4.5, .75), (5.6, 1.0))):
    k.hop((GO2, "#a06c3e", GO)[i], x, y / 2, 0, 1.1, y, 4.6)
for x in (.6, 6.5):
    for z in (-2.5, 2.5):
        k.tru(DO, x, 1.75, z, .08, .09, 3.5, 8)
for i in range(8):  # mái vải sọc
    z = -2.62 + i * .75
    c = (DO, KEM)[i % 2]
    for F, y in (((0, 1, 2, 3), 0), ((3, 2, 1, 0), -.01)):
        k.them([(.2, 3.35 + y, z), (.2, 3.35 + y, z + .75), (3.5, 4.3 + y, z + .75), (3.5, 4.3 + y, z)], [F], c); k.them([(3.5, 4.3 + y, z), (3.5, 4.3 + y, z + .75), (6.9, 3.35 + y, z + .75), (6.9, 3.35 + y, z)], [F], c)
k.hop(XANH, 6.55, 1.75, 0, .1, 3.4, 5)
for i in range(7):  # thú bông treo vách
    z, y = -1.95 + i * .65, 2.35 + .35 * (i % 2)
    k.cau(DEN[i % 5], 6.38, y, z, .16, .2, .2, 2); k.cau(DEN[i % 5], 6.36, y + .25, z, .14, .14, .14, 2)
    for s in (-1, 1):
        k.cau(DEN[i % 5], 6.36, y + .37, z + s * .1, .05, .05, .05, 1)
with k.o("sang"):
    for i in range(11):
        k.cau(DEN[i % 5], .2, 3.27, -2.5 + i * .5, .07, .07, .07, 1)
k.xong(dam=.25, tia=2)
k = Khoi("chai-nem")
with k.o("mau"):
    k.tien("#ffffff", [(0, .11), (.02, .13), (.3, .13), (.42, .055), (.6, .045), (.62, .06), (.66, .06), (.67, .02)], 14)
k.xong(dam=.15, tia=1, dat=False)
k = Khoi("vong-nem")
k.vanh("#ffd23f", 0, 0, 0, .2, .025, canh=20, ngang=6)
k.xong(dam=0, tia=1, dat=False)

k = Khoi("xe-keo-bong")  # xe kẹo bông gòn
k.hop(HONG, 0, .85, 0, 1.6, .8, .9); k.hop(KEM, 0, 1.28, 0, 1.75, .07, 1.02); k.tru("#c9ccd2", -.3, 1.42, 0, .42, .36, .22, 18)
for s in (-1, 1):
    k.vanh("#3a404c", s * .5, .38, .5, .34, .04, rx=math.pi / 2, canh=18, ngang=5).vanh("#3a404c", s * .5, .38, -.5, .34, .04, rx=math.pi / 2, canh=18, ngang=5)
    k.ong(KEM, [(s * .75, 1.3, 0), (s * .75, 2.5, 0)], .035, 6)
k.tien(HONG, [(2.45, 1.15), (2.55, 1.1), (3.0, .1)], 16)
for i in range(5):
    x = .25 + i * .13
    k.ong(KEM, [(x, 1.3, .3 - i * .15), (x, 1.75, .3 - i * .15)], .012, 4); k.cau(("#f7a8c8", "#a8d8f7", "#fbe3a0")[i % 3], x, 1.95, .3 - i * .15, .17, .2, .17, 2)
with k.o("sang"):
    for i in range(12):
        a = i * TAU / 12
        k.cau(DEN[i % 5], 1.1 * math.cos(a), 2.42, 1.1 * math.sin(a), .06, .06, .06, 1)
k.xong(dam=.2, tia=2)
k = Khoi("xe-loa")  # xe loa dạo phố: xe tải chở sân khấu nhỏ, loa phóng thanh và dây đèn
with k.o("mau"):
    vo(k, "#ffffff", [(1.2, 1.0, .5, 2.2), (1.5, 1.05, .45, 2.35), (2.5, 1.05, .45, 2.3), (2.95, .98, .5, 1.5), (3.05, .9, .5, 1.3)], 6, 24)
    hop_nhe(k, "#ffffff", 0, .78, -1.0, 2.3, .5, 4.3)
vo(k, KIN, [(1.75, 1.07, 1.45, 2.05), (2.45, 1.065, 1.45, 2.05)], 8, 12); vo(k, KIN, [(2.5, .92, 1.45, 2.12), (2.86, .9, 1.42, 1.72)], 6, 12)
hop_nhe(k, DEN_XE, 0, .5, -.9, 1.0, .24, 6, day=True); hop_nhe(k, GO2, 0, 1.06, -1.0, 2.24, .06, 4.24)
for i in range(9):  # diềm sọc quanh thùng
    for s in (-1, 1):
        k.hop((DO, KEM)[i % 2], s * 1.17, .8, -2.9 + i * .475, .03, .4, .46)
for s in (-1, 1):
    for z in (-3.0, 1.0):
        k.tru(VANG, s * 1.05, 2.1, z, .05, .06, 2.1, 8)
    k.hop("#23252e", s * .72, 1.62, .72, .62, 1.05, .5)
    for y in (1.36, 1.84):
        k.cau("#4a5062", s * .72, y, .46, .2, .2, .05, 2)
    # loa phóng thanh trên nóc cabin: miệng loe về phía trước
    for i, (z, r0, r1) in enumerate(((2.2, .09, .16), (2.45, .16, .27), (2.62, .27, .42))):
        k.ong(("#c9ccd2", "#d9dce2", VANG)[i], [(s * .52, 2.72, z - .14), (s * .52, 2.72, z + .12)], [r0, r1], 14)
    k.tru(SAT, s * .52, 2.48, 2.2, .04, .05, .3, 6)
for i in range(8):  # mái vải sọc cong
    z = -3.15 + i * .55
    A = [(1.25 * math.cos(a), 3.1 + .55 * math.sin(a)) for a in np.linspace(0, math.pi, 9)]
    for a, b in zip(A, A[1:]):
        q = [(a[0], a[1], z), (b[0], b[1], z), (b[0], b[1], z + .55), (a[0], a[1], z + .55)]
        k.them(q, [(0, 1, 2, 3)], (DO, KEM)[i % 2]); k.them([(x, y - .012, w) for x, y, w in q], [(3, 2, 1, 0)], (DO, KEM)[i % 2])
with k.o("sang"):
    for i in range(10):
        for s in (-1, 1):
            k.cau(DEN[i % 5], s * 1.27, 3.06, -3.05 + i * .47, .07, .07, .07, 1)
den_pha(k, .75, .8, 3.02); den_pha(k, .85, .7, -3.13, sau=True)
hop_nhe(k, "#c9ccd2", 0, .52, 3.05, 2, .16, .14, day=True); bien_so(k, .75, 3.1); hoan(k)
xuat("hoi-cho", 1.0)
