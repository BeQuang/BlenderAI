"""Đường sắt trên cao: đầu tàu, toa khách, sân ga, tháp thang máy, cửa ga dưới đất.

Chạy: python3 duong_sat.py  (hoặc blender -b -P duong_sat.py)
Trục z là chiều tàu chạy, y = 0 là mặt ray; sân ga nằm phía +x.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *
from xe_that import Xe, Vo, vo_xe, bo_goc, dg_hop, khe, den_tron, gat_mua, KINH_XE, NHUA_DEN
from pho_that import chu
from giam_tai import giam

don_canh()
mac_dinh(nau="go-tron", xam="kim-loai", be="voi", trang="voi", do="kim-loai", xanh_la="kim-loai", toi="kim-loai")
KEM, DO, VANG, XAM, TOI, GO, NGOI = "#e4dcc8", "#a8322a", "#c99a35", "#8b9296", "#2f3336", "#8a6444", "#a8573f"
RONG, DAI = 1.38, 5.6  # nửa bề ngang, nửa chiều dài toa


def gam(k):
    """Xà gầm, hai giá chuyển hướng có lò xo và hộp trục, bình hơi, móc nối."""
    with k.chat("kim-loai"):
        k.hop(TOI, 0, .80, 0, 2.3, .16, DAI * 2 - .1)
        for s in (-1, 1):
            k.hop(TOI, s * 1.28, .80, 0, .08, .22, DAI * 2 - .1, vat=.01)
        for z in (-3.7, 3.7):
            for s in (-1, 1):
                k.hop("#3b3d3e", s * 1.0, .46, z, .10, .15, 2.3, vat=.015).hop("#3b3d3e", s * 1.0, .58, z, .12, .14, .5, vat=.015)
                for dz in (-.8, .8):
                    k.hop("#4a4c4c", s * 1.06, .36, z + dz, .13, .20, .24, vat=.02)
                    for e in (-.17, .17):
                        k.tien("#55585a", [(.49 + i * .035, .055 if i % 2 else .042) for i in range(7)], 6, tam=(s * 1.0, z + dz + e), dau=False)
            k.hop("#3b3d3e", 0, .50, z, 1.9, .14, .34, vat=.015)
        k.hop("#45484a", -.75, .56, -.6, .7, .36, 1.5, vat=.03).hop("#45484a", .85, .58, .9, .5, .32, 1.1, vat=.03)
        for z in (-.6, .5):
            with k.tai(.6, .58, z - .8, rx=math.pi / 2):
                k.tien("#54585a", [(-.45, .06), (-.40, .14), (.40, .14), (.45, .06)], 9)
        for s in (-1, 1):
            k.hop(TOI, 0, .80, s * (DAI + .14), .16, .16, .42, vat=.02).hop("#4a4c4c", 0, .80, s * (DAI + .32), .24, .24, .10, vat=.03)
    with k.chat("thep"):
        for z in (-3.7, 3.7):
            for dz in (-.8, .8):
                for s in (-1, 1):
                    with k.tai(s * .80, .335, z + dz, rz=-math.pi / 2 * s):
                        k.tien("#7b7e7f", [(-.09, .365), (-.06, .365), (-.05, .335), (.06, .325), (.06, .28), (.03, .26), (.03, .12), (.09, .10), (.09, .001)], 11, dau=False)


def tam_long(k, s, x, ds, day=.05):
    """Tấm vách dọc hông có lỗ cửa bo góc. ds: [(z0, z1, y0, y1)] là phần đặc; mặt ngoài và trong."""
    for z0, z1, y0, y1 in ds:
        k.hop(KEM, s * x, (y0 + y1) / 2, (z0 + z1) / 2, day, y1 - y0, z1 - z0, vat=.004)


def than(k, z0, z1, cua=True):
    """Thân toa sơn hai màu, cửa sổ trống để thấy người ngồi trong; gân dập, cửa lên xuống, mái vòm có quả thông gió."""
    z, d = (z0 + z1) / 2, z1 - z0
    with k.chat("go-tron", huong="z"):
        k.hop("#7d6a55", 0, .95, z, 2.62, .10, d)
    cu = .85 if cua else 0.0  # cửa ở đầu phía đuôi
    n = max(2, round((d - cu) / 1.55))
    a0 = z0 + cu + .10
    b = (z1 - .08 - a0) / n
    for s in (-1, 1):
        with k.o("mau"), k.chat("men"):
            k.hop("#ffffff", s * RONG, 1.33, (z0 + cu + z1) / 2, .06, .78, d - cu, vat=.006)
            for y in (1.06, 1.14, 1.22, 1.30):  # gân dập chạy dọc
                k.hop("#ffffff", s * (RONG + .034), y, (z0 + cu + z1) / 2, .02, .028, d - cu, vat=.006)
            k.hop("#ffffff", s * RONG, 3.0, z, .06, .16, d, vat=.006)
        with k.chat("men"):
            k.hop("#e9e4d6", s * RONG, 1.79, (z0 + cu + z1) / 2, .058, .15, d - cu, vat=.004).hop("#e9e4d6", s * RONG, 2.86, z, .058, .14, d, vat=.004)
            for i in range(n + 1):
                k.hop("#e9e4d6", s * RONG, 2.33, a0 + i * b, .058, .96, .17, vat=.004)
            if cua:
                k.hop("#e9e4d6", s * RONG, 1.90, z0 + .05, .06, 2.0, .10, vat=.004)
        with k.chat("nhua"):  # gioăng cửa sổ bo góc
            for i in range(n):
                P = bo_goc([(a0 + i * b + .085, 1.865), (a0 + (i + 1) * b - .085, 1.865), (a0 + (i + 1) * b - .085, 2.79), (a0 + i * b + .085, 2.79)], .07)
                k.ong(NHUA_DEN, [(s * (RONG + .02), y, q) for q, y in list(P) + [P[0]]], .017, 4)
        with k.chat("thep"):  # thanh kính hạ nửa, giá hành lý, tay vịn cửa
            for i in range(n):
                k.ong("#b5babc", [(s * RONG, 2.36, a0 + i * b + .09), (s * RONG, 2.36, a0 + (i + 1) * b - .09)], .014, 5)
            for e in (0, .12, .24):
                k.ong("#b5babc", [(s * (RONG - .12 - e), 2.72, z0 + cu + .1), (s * (RONG - .12 - e), 2.72, z1 - .1)], .009, 4)
            if cua:
                for e in (.13, cu - .04):
                    k.ong("#b5babc", [(s * (RONG + .035), 1.25, z0 + e), (s * (RONG + .06), 1.32, z0 + e), (s * (RONG + .06), 2.1, z0 + e), (s * (RONG + .035), 2.17, z0 + e)], .014, 5)
        if cua:
            with k.chat("kim-loai"):
                for y in (.66, .44):
                    k.hop("#4a4c4c", s * (RONG - .02), y, z0 + cu / 2, .24, .03, .62, vat=.004)
                for e in (.12, cu - .12):
                    k.hop("#4a4c4c", s * (RONG - .02), .65, z0 + e, .05, .44, .02, vat=.003)
        with k.chat("da"):  # ghế nệm
            for i in range(n):
                k.hop("#2f5a78", s * (RONG - .36), 1.35, a0 + (i + .5) * b, .50, .12, b - .30, vat=.035)
                k.hop("#2f5a78", s * (RONG - .11), 1.62, a0 + (i + .5) * b, .09, .46, b - .30, vat=.03)
        with k.chat("nhua"):
            k.hop("#8d9294", s * (RONG - .34), 1.14, (z0 + cu + z1) / 2, .36, .28, d - cu - .3, vat=.01)
    # vách đầu toa: cửa thông toa
    dau = [z0] + ([z1] if cua else [])
    for zz in dau:
        with k.chat("men"):
            for s in (-1, 1):
                k.hop("#e9e4d6", s * .87, 1.98, zz, .96, 2.06, .06, vat=.006)
            k.hop("#e9e4d6", 0, 2.94, zz, 2.7, .20, .06, vat=.006)
        with k.chat("nhua"):
            P = [(-.42, 1.0), (-.42, 2.84), (.42, 2.84), (.42, 1.0)]
            g = zz + (.07 if zz > z else -.07)
            for e in range(3):
                k.ong("#1d1f21", [(x * (1 - e * .04), y, zz + (g - zz) * (e + .4)) for x, y in P], .035, 4)
    # mái vòm: mép máng nước, gân ngang, quả thông gió
    V, F, m = [], [], 13
    zs = np.linspace(z0 - .06, z1 + .06, 2 * round(d / 1.1) + 1)
    for j, zz in enumerate(zs):
        for i in range(m):
            a = math.pi * i / (m - 1)
            V.append((math.copysign(abs(math.cos(a)) ** .7, math.cos(a)) * 1.47, 3.08 + math.sin(a) ** .8 * .42 + (0 if j % 2 else .006), zz))
    F = [[m * j + i, m * j + m + i, m * j + m + i + 1, m * j + i + 1] for j in range(len(zs) - 1) for i in range(m - 1)]
    L = len(V) - m
    with k.chat("kim-loai"):
        k.them(V, [q[::-1] for q in F] + [list(range(m))[::-1], [L + i for i in range(m)]], "#8f9698")
        for zz in zs[::2]:
            k.ong("#858c8e", [(math.copysign(abs(math.cos(a)) ** .7, math.cos(a)) * 1.475, 3.085 + math.sin(a) ** .8 * .42, zz) for a in np.linspace(.0, math.pi, 9)], .016, 4)
        for s in (-1, 1):
            k.hop("#7a8183", s * 1.45, 3.09, z, .07, .05, d + .12, vat=.008)
        for i in range(max(2, round(d / 2.6))):
            q = z0 + d * (i + .5) / max(2, round(d / 2.6))
            k.tien("#9aa1a3", [(3.44, .15), (3.52, .13), (3.53, .24), (3.60, .25), (3.68, .16), (3.705, .01)], 9, tam=(0, q), dau=False)
    with k.chat("nhua"):
        k.hop("#d6d2c6", 0, 3.07, z, 2.7, .03, d - .04)  # trần
        for i in range(3):  # quạt trần xoay
            q = z0 + d * (.2 + .3 * i)
            k.tru("#5b6063", .55, 3.0, q, .02, .02, .12, 6).vanh("#5b6063", .55, 2.90, q, .16, .010, canh=14, ngang=4)
    with k.o("den"), k.chat("kinh"):
        for i in range(3):
            k.hop("#f3e8c4", 0, 3.035, z0 + d * (.2 + .3 * i), .16, .04, 1.1, vat=.01)


k = Xe("tau-toa")  # toa khách dài 11,2 m
gam(k)
than(k, -DAI, DAI)
for s in (1, -1):
    chu(k, "ĐƯỜNG SẮT VIỆT NAM", s * (RONG + .034), 1.52, .4, .17, "#f2ead2", ry=s * math.pi / 2, o="goc", chat="nhua")
k.mau_san = {"mau": "#1f5a8c"}
nhe_xong(k, dam=.85, tia=20)

k = Xe("tau-dau")  # đầu máy diesel liền khoang khách, quay về +z
gam(k)
than(k, -DAI, 3.1)
v = Vo(*vo_xe([(.86, 2.2, 5.52, 1.34, 7), (1.0, 2.2, 5.62, 1.40, 6), (1.55, 2.2, 5.66, 1.41, 5.5), (1.85, 2.2, 5.56, 1.405, 5.5), (2.75, 2.2, 5.02, 1.37, 6), (3.08, 2.2, 4.80, 1.30, 6), (3.34, 2.2, 4.62, 1.05, 5), (3.50, 2.25, 4.40, .62, 4)], K=26, oc=.6))
v.cat("z-", [(-3, 0), (3, 0), (3, 5), (-3, 5)], None)
for s in (1, -1):  # kính lái hai mảnh
    v.cat("z+", bo_goc([(s * x, y) for x, y in ((.045, 1.98), (1.12, 1.98), (1.02, 2.78), (.045, 2.80))][::s], .06), KINH_XE, chat="kinh", sau=.02)
    v.cat("z+", bo_goc([(s * x, y) for x, y in ((.62, 1.08), (1.12, 1.08), (1.12, 1.36), (.62, 1.36))][::s], .06), "#2a2d2f", chat="nhua", sau=.03)
v.cat("x", bo_goc([(4.72, 2.02), (4.42, 2.74), (3.95, 2.74), (3.95, 2.02)], .06), KINH_XE, chat="kinh", sau=.02)
khe(v, "x", bo_goc([(3.74, .98), (3.74, 2.82), (3.20, 2.82), (3.20, .98)], .05), w=.014)
v.cat("x", bo_goc([(3.62, 2.05), (3.62, 2.70), (3.32, 2.70), (3.32, 2.05)], .04), KINH_XE, chat="kinh", sau=.012)
for tr in ("x", "z+"):  # dải kem và vạch vàng ôm quanh mũi
    v.cat(tr, [(-3 if tr != "x" else 2, 1.44), (6, 1.44), (6, 1.74), (-3 if tr != "x" else 2, 1.74)], "#e9e4d6", chat="men", tren=0)
    v.cat(tr, [(-3 if tr != "x" else 2, 1.40), (6, 1.40), (6, 1.44), (-3 if tr != "x" else 2, 1.44)], VANG, chat="men", tren=0)
v.ve(k)
for s in (-1, 1):
    den_tron(k, s * .76, 1.22, 5.60, .095), den_tron(k, s * .98, 1.22, 5.55, .095, c="#fff4d6")
    with k.chat("thep"):
        k.ong("#b5babc", [(s * 1.40, 1.1, 3.80), (s * 1.45, 1.2, 3.80), (s * 1.45, 2.2, 3.80), (s * 1.40, 2.3, 3.80)], .015, 5)
den_tron(k, 0, 3.02, 4.86, .11)
gat_mua(k, [((.2, 1.95, 5.55), (.75, 2.45, 5.24)), ((-.2, 1.95, 5.55), (-.75, 2.45, 5.24))])
chu(k, "D19E - 912", 0, 1.59, 5.665, .15, "#8f2a22", o="goc", chat="nhua")
with k.chat("kim-loai"):  # cản, lưới gạt đá, ống hơi, còi
    k.hop("#c4a02f", 0, .84, 5.50, 2.4, .10, .16, vat=.015)
    for i in range(9):
        x = -1.0 + i * .25
        k.ong(TOI, [(x, .80, 5.48), (x * .92, .22, 5.62 - abs(x) * .18)], .024, 4)
    k.ong(TOI, [(-.95, .24, 5.46), (0, .22, 5.64), (.95, .24, 5.46)], .032, 5)
    for x in (.3, -.3):
        k.ong("#1d1f21", [(x, .80, 5.58), (x * 1.1, .58, 5.70), (x * .8, .50, 5.66)], .025, 5)
    k.hop("#7a8183", 0, 3.50, 3.6, 1.2, .16, .9, vat=.03)
    for x in (-.09, .09):
        k.ong("#b5babc", [(x, 3.53, 4.25), (x, 3.55, 4.48)], [.02, .045], 7)
k.mau_san = {"mau": "#a8322a"}
nhe_xong(k, dam=.85, tia=20)



def cot_go(k, x, z, y0, y1, r=.12):
    with k.chat("go-tron", huong="y"):
        k.tien("#7a4b33", [(y0 + .12, r * .95), (y0 + (y1 - y0) * .35, r * 1.08), (y1, r * .86)], 9, tam=(x, z))
    with k.chat("da"):
        k.tien("#a39c8e", [(y0, r * 1.7), (y0 + .06, r * 1.7), (y0 + .13, r * 1.2)], 9, tam=(x, z))


k = Khoi("san-ga")  # sân ga dài 34 m, mặt sân cao 1 m so với ray, mép sân cách tim ray 1,55 m
giam(k)
with k.chat("be-tong"):
    k.hop("#b5ada0", 4.1, .78, 0, 4.94, .40, 34, vat=.02).hop("#9c9488", 4.1, .4, 0, 4.4, .38, 33)
    for i in range(12):
        k.hop("#a39b8e", 4.1, .44, -16 + i * 32 / 11, 4.7, .28, .30, vat=.02)
with k.chat("gach-san"):
    k.hop("#b08a70", 4.25, .985, 0, 4.66, .03, 33.9, vat=.004)
with k.chat("da"):  # mép đá bậc sân
    for i in range(17):
        k.hop("#b9b3a6", 1.75, .98, -16 + i * 2, .40, .05, 1.985, vat=.008, lech=.06)
with k.chat("son"):
    k.hop(VANG, 2.12, 1.002, 0, .30, .022, 34, vat=.004)
    with k.chi("gan"):
        for i in range(85):
            k.hop("#b5872b", 2.12, 1.016, -16.8 + i * .4, .22, .012, .05, vat=0)
for i in range(7):  # hai hàng cột: cột sau và xà công xon đỡ mái
    z = -15 + i * 5
    cot_go(k, 5.7, z, 1, 3.95)
    with k.chat("go-tron", huong="x"):
        k.hop("#7a4b33", 4.3, 3.84, z, 4.5, .18, .14, vat=.012)
        k.ong("#7a4b33", [(5.62, 2.95, z), (4.9, 3.35, z), (4.2, 3.76, z)], [.07, .06, .05], 6)
        k.hop("#7a4b33", 4.3, 4.35, z, .14, .9, .12, vat=.01)
with k.chat("go-tron", huong="z"):
    for x in (2.15, 4.3, 6.45):
        k.hop("#6d432e", x, 3.96, 0, .12, .10, 34.4, vat=.01)
with k.tai(4.3, 0, 0, ry=math.pi / 2):  # nóc chạy dọc sân
    mai_ngoi(k, 35.0, 5.0, 1.1, 32.4, 3.98, up=.32, cot=.52, hang=5, c1=NGOI, o="goc", bo="#8f8778")
for i in range(4):  # ghế chờ nan gỗ chân gang
    z = -12 + i * 6 + (3 if i > 1 else 0)
    with k.chat("go-tron", huong="z"):
        for j in range(4):
            k.hop(GO, 5.04 + j * .115, 1.46, z, .095, .028, 2, vat=.005)
        for j in range(3):
            k.hop(GO, 5.47 + j * .03, 1.60 + j * .13, z, .025, .10, 2, rz=-.2, vat=.005)
    with k.chat("kim-loai"):
        for q in (-.85, 0, .85):
            k.ong("#2f3336", [(5.02, 1.01, z + q), (5.06, 1.42, z + q), (5.42, 1.42, z + q), (5.56, 1.92, z + q)], .02, 5).ong("#2f3336", [(5.46, 1.01, z + q), (5.42, 1.42, z + q)], .02, 5)
with k.chat("kim-loai"):
    for z0, z1 in ((-17, -2.4), (2.4, 17)):  # lan can sau lưng, chừa cửa thang máy
        for y, r in ((2.04, .034), (1.12, .02), (1.88, .018)):
            k.ong("#3d5a50", [(6.52, y, z0), (6.52, y, z1)], r, 6)
        m = 9
        for i in range(m + 1):
            k.ong("#3d5a50", [(6.52, 1.0, z0 + (z1 - z0) * i / m), (6.52, 2.04, z0 + (z1 - z0) * i / m)], .028, 6)
        with k.chi("gan"):
            for i in range(m * 7):
                if i % 7:
                    hop_nhe(k, "#3d5a50", 6.52, 1.5, z0 + (z1 - z0) * i / m / 7, .016, .76, .016, tren=(1, 1))
    for s in (-1, 1):
        for y, r in ((2.04, .034), (1.12, .02), (1.88, .018)):
            k.ong("#3d5a50", [(1.9, y, s * 16.95), (6.52, y, s * 16.95)], r, 6)
        for i in range(24):
            if i % 6 == 0:
                k.ong("#3d5a50", [(1.9 + i * .2, 1, s * 16.95), (1.9 + i * .2, 2.04, s * 16.95)], .028, 6)
            else:
                hop_nhe(k, "#3d5a50", 1.9 + i * .2, 1.5, s * 16.95, .016, .76, .016, tren=(1, 1))
for i in range(6):  # đèn chao treo
    z = -12.5 + i * 5
    with k.chat("son"):
        k.ong("#22302c", [(3.2, 3.95, z), (3.2, 3.62, z)], .012, 4).tien("#2f5148", [(3.44, .26), (3.46, .25), (3.56, .10), (3.64, .05)], 10, tam=(3.2, z), dau=False)
    with k.o("den"), k.chat("kinh"):
        k.cau("#ffdf9e", 3.2, 3.45, z, .085, muc=1)
for z in (9, -9):  # bảng tên ga hai mặt
    with k.chat("son"):
        k.hop("#1f4a78", 4.2, 3.12, z, .06, .56, 3.2, vat=.01).hop("#e9e6dc", 4.2, 3.42, z, .08, .04, 3.26, vat=.005).hop("#e9e6dc", 4.2, 2.83, z, .08, .04, 3.26, vat=.005)
        for q in (-1.3, 1.3):
            k.ong("#22302c", [(4.2, 3.9, z + q), (4.2, 3.42, z + q)], .015, 4)
    for s in (1, -1):
        chu(k, "GA LÀNG MƯA HỘI", 4.2 + s * .035, 3.13, z, .24, "#f4f1e6", rong=2.8, ry=s * math.pi / 2, o="goc", chat="son")
nhe_xong(k, dam=.85, tia=18)

k = Khoi("ga-thap")  # tháp thang máy cao 1 m, kéo giãn theo chiều cao cần thiết: chỉ dùng hình chạy thẳng đứng
with k.chat("son"):
    for sx in (-1, 1):
        for sz in (-1, 1):
            k.hop("#4a5254", sx * 1.7, .5, sz * 1.7, .22, 1, .22, vat=.012)
    for q in (-.56, .56):
        k.hop("#5b6466", 1.72, .5, q, .07, 1, .05, vat=.006).hop("#5b6466", -1.72, .5, q, .07, 1, .05, vat=.006)
        for s in (1, -1):
            k.hop("#5b6466", q, .5, s * 1.72, .05, 1, .07, vat=.006)
with k.chat("kinh"):
    for s in (1, -1):
        k.hop("#54707c", s * 1.72, .5, 0, .025, 1, 3.2, vat=0).hop("#5a7683", 0, .5, s * 1.72, 3.2, 1, .025, vat=0)
nhe_xong(k, dam=.95, tia=10)

k = Khoi("ga-cua")  # cửa ga dưới đất: bậc thềm, mái ngói nhỏ, bảng tên; cửa quay về +x
with k.chat("be-tong"):
    k.hop("#b5ada0", .6, .05, 0, 6.4, .28, 5.6, vat=.02)
with k.chat("gach-san"):
    k.hop("#b08a70", .6, .195, 0, 6.1, .03, 5.3, vat=.004)
with k.chat("da"):
    k.hop("#aaa396", 3.72, .12, 0, .22, .16, 5.6, vat=.02)
for z in (-1.9, 1.9):
    cot_go(k, 3.1, z, .2, 2.85, .11)
    with k.chat("go-tron", huong="x"):
        k.hop("#7a4b33", 2.4, 2.72, z, 1.7, .14, .11, vat=.01).ong("#7a4b33", [(3.05, 2.1, z), (2.6, 2.45, z), (2.2, 2.68, z)], [.05, .045, .035], 6)
with k.chat("go-tron", huong="z"):
    k.hop("#6d432e", 3.1, 2.80, 0, .13, .13, 4.7, vat=.01).hop("#6d432e", 1.75, 2.80, 0, .13, .13, 4.7, vat=.01)
with k.tai(2.8, 0, 0, ry=math.pi / 2):
    mai_ngoi(k, 5.4, 2.5, .85, 4.4, 2.86, up=.22, cot=.26, hang=6, c1=NGOI, o="goc", bo="#8f8778")
with k.chat("son"):
    k.hop("#1f4a78", 3.24, 2.44, 0, .06, .42, 3.4, vat=.008)
    k.hop("#5b6466", 1.72, 1.32, 0, .10, 2.26, 1.9, vat=.01)
with k.chat("thep"):  # hai cánh cửa thang máy
    for s in (1, -1):
        k.hop("#a9afb1", 1.775, 1.26, s * .405, .03, 2.06, .80, vat=.004)
    k.hop("#a9afb1", 1.78, 1.35, 1.12, .02, .26, .12, vat=.004)
with k.o("den"), k.chat("kinh"):
    k.hop("#7fd08c", 1.78, 2.42, 0, .02, .12, .34, vat=.003).cau("#ffb84a", 1.795, 1.38, 1.12, .012, .025, .025, 1)
chu(k, "GA ĐƯỜNG SẮT", 3.275, 2.44, 0, .22, "#fff0c4", rong=3.0, ry=math.pi / 2)
nhe_xong(k, dam=.85, tia=18)

xuat("duong-sat", cach=6)
