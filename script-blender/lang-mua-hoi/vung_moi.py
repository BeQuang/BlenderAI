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
from do_vung import *

don_canh()
mac_dinh(nau="go", be="voi", trang="kim-loai", xam="be-tong", xanh_la="la-xanh")
MAU = ("#e23b3b", "#ffb52e", "#4fae4a", "#2f7fd6", "#8a5fd0", "#ef7fa6")
GO, GO2, TRANH, TUYET = "#8a5a36", "#6b4028", "#c9a45c", "#f3f8fc"

from xe_that import den_tron, bien_so_xe
from mat_sau import cua_sau, ong_sau, so_sau


def chan_bun(k, x0, x1, y, z, r, a0, a1, rz=None, mep=.045, o="mau", c="#ffffff"):
    """Chắn bùn nhựa ôm trên bánh, hai bên đối xứng: từ x0 (sát thân) ra x1, mép ngoài gập xuống."""
    rz = rz or r
    for s in (1, -1):
        def f(u, v):
            a = a0 + (a1 - a0) * v
            q = max(0, (u - .8) / .2)
            rr = 1 - mep / r * q ** 2 * .9
            return s * (x0 + (x1 - x0) * min(1, u / .97)), y + r * rr * math.cos(a), z + rz * rr * math.sin(a)
        with k.o(o), k.chat("son"):
            luoi(k, c, f, 7, 12, hai=True)


def lo_xo(k, a, b, r=.032, vong=7, c="#b8912f"):
    """Giảm xóc: ty thép và lò xo quấn ngoài."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    with k.chat("thep"):
        k.ong("#8f979a", [a, b], .014, 6)
    d = (b - a) / np.linalg.norm(b - a)
    u = np.cross(d, (0, 0, 1)); u /= np.linalg.norm(u)
    w = np.cross(d, u)
    with k.chat("son"), k.chi("gan"):
        k.ong(c, [a + (b - a) * (.15 + .7 * t) + (u * math.cos(t * vong * TAU) + w * math.sin(t * vong * TAU)) * r for t in np.linspace(0, 1, vong * 8 + 1)], .007, 5)


# ===== CẢNG RỒNG =====
k = Khoi("can-cau-cang")  # cẩu giàn cao 24 m, tay vươn ra biển (+z)
k.mau_san = {"mau": "#b5452f"}
with k.o("mau"), k.chat("son"):
    for x in (-6, 6):
        for z in (-5, 5):
            k.hop("#ffffff", x, 9.2, z, .9, 16.4, .9, vat=.03, chia=3)
        for y, h in ((2.2, .9), (9, .6), (16.6, .7)):
            k.hop("#ffffff", x, y, 0, .55, h, 9.4, vat=.02, chia=3)
        k.ong("#ffffff", [(x, 9.2, -4.6), (x, 16.4, 4.6)], .2, 6).ong("#ffffff", [(x, 2.6, 4.6), (x, 8.8, -4.6)], .2, 6)
    for z in (-5, 5):
        k.hop("#ffffff", 0, 16.6, z, 11.4, .8, .7, vat=.02, chia=3)
    k.hop("#ffffff", 0, 2.2, -5, 11.4, .6, .5, vat=.02, chia=3)
    for s in (1, -1):  # hai dầm hộp của tay với và giằng
        k.hop("#ffffff", s * 1.7, 17.6, 3, .55, 1.0, 34, vat=.03, chia=3)
        k.ong("#ffffff", [(s * 6, 17, 5), (s * 1.6, 25, 1)], [.36, .28], 7).ong("#ffffff", [(s * 6, 17, -5), (s * 1.6, 25, 1)], .22, 6)
        for z in (19, 11):
            k.ong("#ffffff", [(s * 1.6, 24.9, 1), (s * 1.7, 18.1, z)], .1, 5)
        k.ong("#ffffff", [(s * 1.6, 24.9, 1), (s * 1.7, 18.1, -12)], .13, 5)
    for i in range(12):
        z = -13.6 + i * 3.02
        que(k, "#ffffff", 0, 17.25, z, 3.0, .25, .25)
        if i < 11:
            with k.chi("gan"):
                k.ong("#ffffff", [(-1.5, 17.25, z), (1.5, 17.25, z + 3.02)], .06, 4)
    k.hop("#ffffff", 0, 25, 1, 4.2, .5, .5, vat=.03).hop("#ffffff", 0, 21.4, 2.8, 6.3, .3, .3, vat=.02)
with k.chat("son"):
    k.hop("#c9cdca", 0, 19.5, -10, 5.2, 2.6, 5, vat=.03, chia=1.6).hop("#8d9596", 0, 20.86, -10, 5.5, .14, 5.3, vat=.02)  # nhà máy
    with k.chi("gan"):
        for i in range(5):
            for q in range(4):
                que(k, "#5f686a", -2.62, 19.2 + q * .2, -11.8 + i * .9, .02, .06, .6), que(k, "#5f686a", 2.62, 19.2 + q * .2, -11.8 + i * .9, .02, .06, .6)
    k.hop("#c2a43a", 0, 16.95, 12, 3.2, .35, 2.2, vat=.03)  # xe con
    k.hop("#d6d8d4", 2.7, 15.6, 12.2, 1.7, .5, 2, vat=.04).hop("#d6d8d4", 2.7, 16.95, 12.2, 1.8, .18, 2.1, vat=.03)
    k.hop("#c2a43a", 0, 9.1, 12, 5.8, .3, .5, vat=.03).hop("#c2a43a", 0, 9.45, 12, 1.8, .5, 1.6, vat=.04)
    for s in (1, -1):  # ngáng cẩu thùng
        k.hop("#c2a43a", s * 2.85, 9.05, 12, .3, .3, 2.4, vat=.03)
        for q in (1, -1):
            que(k, "#8f7a2e", s * 2.9, 8.8, 12 + q * 1.1, .2, .4, .2)
with k.chat("kinh"):
    k.hop("#54707a", 2.7, 16.35, 12.2, 1.6, 1.05, 1.9, vat=.04)
with k.chat("kim-loai"):
    for s in (1, -1):
        for z in (11.4, 12.6):
            k.ong("#33373a", [(s * 1.2, 16.8, z), (s * .7, 9.7, z)], .035, 4)
    for x in (-6, 6):  # cụm bánh xe chạy ray
        for z in (-5, 5):
            k.hop("#3f4648", x, 1.0, z, .7, .5, 3.4, vat=.03)
            for q in (-1.05, -.45, .45, 1.05):
                with k.tai(x, .32, z + q, rz=math.pi / 2):
                    k.tien("#2c2f31", [(-.18, .22), (-.17, .32), (.17, .32), (.18, .22)], 7)
                que(k, "#3f4648", x, .62, z + q, .3, .4, .3)
with k.chat("kim-loai"), k.chi("gan"):  # lối đi, thang
    for s in (1, -1):
        que(k, "#6f787a", s * 2.35, 17.7, 3, .7, .05, 33.6)
        for y in (18.2, 18.7):
            que(k, "#b8a23c", s * 2.68, y, 3, .05, .05, 33.6)
        for i in range(17):
            que(k, "#b8a23c", s * 2.68, 18.2, -13.6 + i * 2.08, .05, 1.0, .05)
    for i in range(6):  # thang zíc zắc chân sau
        a, b = (-3.2, -1.0) if i % 2 else (-1.0, -3.2)
        y = 2.6 + i * 2.35
        for x in (-6.55, -7.0):
            k.ong("#b8a23c", [(x, y, a), (x, y + 2.35, b)], .04, 4)
        for q in range(8):
            que(k, "#6f787a", -6.78, y + (q + .5) * .29, a + (b - a) * (q + .5) / 8, .45, .03, .24)
with k.o("den"), k.chat("nhua"):
    k.cau("#ff4a3a", 0, 25.5, 1, .25, muc=1)
    for x in (-6, 6):
        k.hop("#fff6d6", x, 16.1, 5.6, .8, .3, .2, vat=.04)
k.xong(dam=.2, tia=5)

k = Khoi("container")  # thùng 6 x 2,6 x 2,4 m, vách dập sóng thật
k.mau_san = {"mau": "#8c3a2c"}
with k.o("mau"), k.chat("son"):
    def song_(L, n, y0, y1, dat_):  # vách sóng hình thang; dat_(u, y, sâu) trả về điểm, u từ trái sang phải
        us = [(i + q) / n for i in range(n) for q in (0, .3, .5, .8)] + [1]
        ds = [q for i in range(n) for q in (0, 0, .045, .045)] + [0]
        V = [dat_(-L / 2 + u * L, y, d) for u, d in zip(us, ds) for y in (y0, y1)]
        C = np.array([mau("#ffffff") * (.86 if d else 1) for d in ds for _ in (0, 1)])
        k.them(V, [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(len(us) - 1)], C, nhe=([V[0], V[-2], V[-1], V[1]], [[0, 1, 2, 3]], [0, len(V) - 2, len(V) - 1, 1]))
    for s in (1, -1):
        song_(5.8, 18, .2, 2.46, lambda u, y, d: (s * u, y, s * (1.2 - d)))
    song_(2.2, 7, .2, 2.46, lambda u, y, d: (-2.98 + d, y, u))
    song_(5.8, 14, -1.12, 1.12, lambda u, y, d: (u, 2.555 - d * .5, -y))
    for z in (-1.16, 1.16):
        que(k, "#e8e8e8", 0, 2.52, z, 5.8, .12, .1), que(k, "#d8d8d8", 0, .13, z, 5.8, .16, .1)
        for x in (-2.95, 2.95):
            que(k, "#e8e8e8", x, 1.3, z, .12, 2.4, .12)
    for x in (-2.96, 2.96):
        que(k, "#e8e8e8", x, 2.5, 0, .1, .14, 2.3), que(k, "#d8d8d8", x, .13, 0, .1, .16, 2.3)
    for s in (1, -1):
        k.hop("#ffffff", 2.94, 1.31, s * .555, .05, 2.24, 1.09, vat=.01)
        with k.chi("gan"):
            for y in (.75, 1.31, 1.87):
                que(k, "#dcdcdc", 2.968, y, s * .555, .012, .34, .92)
que(k, "#4a3a2c", 0, .22, 0, 5.8, .04, 2.3)
with k.chat("kim-loai"):
    for x in (-2.96, 2.96):  # góc đúc
        for z in (-1.15, 1.15):
            for y in (.07, 2.53):
                que(k, "#6a6d6c", x, y, z, .18, .14, .18)
    for z in (-.86, -.3, .3, .86):  # thanh khoá
        k.ong("#b3b7b6", [(3.0, .2, z), (3.0, 2.42, z)], .02, 4)
        with k.chi("gan"):
            que(k, "#8f9392", 3.02, 1.05, z + (.1 if z < 0 else -.1), .02, .035, .26)
            for y in (.3, 2.3):
                que(k, "#8f9392", 2.99, y, z, .05, .07, .1)
with k.chat("son"), k.chi("gan"):  # bảng số hiệu
    que(k, "#d9d9d4", 2.985, 2.12, .62, .006, .09, .5), que(k, "#d9d9d4", 2.985, 1.98, .62, .006, .05, .36)
k.xong(dam=.35, tia=6)

k = Khoi("tau-hang")  # tàu container dài 62 m, mớn nước ở y=0
k.mau_san = {"mau": "#2f4a5e"}
TR_ = [(-30, 5.0, .9, 5), (-29, 5.7, -.2, 5), (-26, 6, -1.5, 5), (0, 6, -1.6, 5), (15, 6, -1.6, 5), (21, 5.2, -1.6, 5.2), (26, 3.2, -1.5, 5.7), (29, 1.3, -.9, 6.2), (31, .25, 1.6, 6.5)]
with k.o("mau"), k.chat("son"):
    vo(k, "#ffffff", TR_, 6, 20)
with k.chat("son"):  # sơn chống hà dưới mớn nước, mạn tàu
    vo(k, "#7a2f26", [(z, w * (1.012 if z < 24 else .9), y0 - .06, .5) for z, w, y0, _ in TR_[1:-1]], 6, 16)
    for s in (1, -1):
        k.ong("#d6d5cd", [(s * w * .995 + s * .03, .6, z) for z, w in ((-28.4, 5.75), (-26, 6), (0, 6), (15, 6), (20, 5.3))], .05, 4)
        for (z0, w0, _, y0), (z1, w1, _, y1) in zip(TR_[4:], TR_[5:]):  # be sóng mũi
            V = [(s * w0 * .97, y0 - .1, z0), (s * w1 * .97, y1 - .1, z1), (s * w1 * .97, y1 + .9 * min(1, (z1 - 15) / 6), z1), (s * w0 * .97, y0 + .9 * min(1, (z0 - 15) / 6), z0)]
            k.them(V + V, [[0, 1, 2, 3], [7, 6, 5, 4]], "#d6d5cd")
    k.hop("#7a4a3c", 0, 5.03, -4, 11.2, .1, 42, vat=.02)
    k.them([(-3, 5.62, 25.9), (3, 5.62, 25.9), (.6, 6.15, 29.6), (-.6, 6.15, 29.6)], [[0, 1, 2, 3]], "#7a4a3c")
    for i in range(8):  # nắp hầm và khung giằng
        z = -17.6 + i * 5.05
        que(k, "#5f6c66", 0, 5.5, z, 10.6, .9, .35)
        for x in (-5.3, 5.3):
            que(k, "#5f6c66", x, 7.2, z, .25, 4.2, .3)
    # thượng tầng
    k.hop("#dcdbd3", 0, 9.4, -23.4, 10, 8.8, 5.6, vat=.05, chia=2.4)
    k.hop("#dcdbd3", 0, 14.45, -22.6, 12.8, 1.5, 3.6, vat=.05, chia=2.4).hop("#8d9596", 0, 15.27, -22.6, 13, .14, 4, vat=.03)
    for j in range(4):
        k.hop("#c4c3bb", 0, 5.9 + j * 2.2, -23.4, 10.7, .12, 6.4, vat=.02)
    k.hop("#dcdbd3", 0, 11.5, -28.1, 4.2, 12, 2.6, vat=.06, chia=2.4)
    k.hop("#a8402f", 0, 17.6, -28.1, 4.3, 1.4, 2.7, vat=.05).hop("#25282a", 0, 18.6, -28.1, 3.6, .6, 2, vat=.05)
    for x in (-.9, 0, .9):
        k.ong("#25282a", [(x, 18.8, -28), (x, 19.4, -28.3)], .22, 6)
    k.ong("#d6d5cd", [(0, 15.3, -22.4), (0, 19.5, -22.4)], [.16, .07], 5)
    que(k, "#d6d5cd", 0, 17.6, -22.4, 2.6, .1, .1), que(k, "#f0efe8", 0, 18.1, -22.1, 1.9, .16, .16)
    k.ong("#d6d5cd", [(0, 5.8, 27), (0, 11, 27)], [.16, .08], 5)
    que(k, "#d6d5cd", 0, 9.6, 27, 1.6, .08, .08)
    for s in (1, -1):  # xuồng cứu sinh
        with k.tai(s * 5.75, 8.3, -24.3, rx=math.pi / 2):
            k.tien("#c4642c", [(-1.5, .15), (-1.1, .6), (.9, .62), (1.5, .2)], 7)
with k.chat("kinh"):
    with k.o("den"):
        que(k, KINH[1], 0, 14.65, -20.79, 12.2, .8, .04)
    for j in range(4):
        for i in range(6):
            with k.o("den" if (i + j * 3) % 4 == 0 else "goc"):
                tam(k, "#4a606a", -4 + i * 1.6, 7 + j * 2.1, -20.585, .6, .75)
with k.chat("son"), k.chi("gan"):
    for i in range(12):
        que(k, "#dcdbd3", -5.6 + i * 1.02, 14.65, -20.75, .1, .84, .06)
    for j in range(4):  # lan can các tầng
        for v in (.5, .95):
            que(k, "#e4e3dc", 0, 5.96 + j * 2.2 + v, -20.25, 10.6, .04, .04)
        for s in (1, -1):
            que(k, "#e4e3dc", s * 5.3, 6.91 + j * 2.2, -23.4, .04, .04, 6.3)
CONT = ("#8a3527", "#2f5876", "#5c7a55", "#b8752c", "#7d8488", "#a8a396", "#4a3a44", "#28566a")
with k.chat("ton"):  # vân tôn sóng thay cho gờ thật, mỗi thùng 12 tam giác
    for r in range(7):
        for c in range(4):
            for h in range(2 + (r * 3 + c * 5) % 3):
                x, y, z = -3.9 + c * 2.6, 6.98 + h * 2.55, -15.07 + r * 5.05
                C = mau(CONT[int(gz.integers(8))]) * gz.uniform(.8, 1.1)
                que(k, C, x, y, z, 2.44, 2.5, 4.72)
with k.chat("son"), k.chi("gan"):
    for r in range(7):
        for c in range(4):
            h = 1 + (r * 3 + c * 5) % 3
            for q in (-.55, .55):  # thanh khoá cửa thùng tầng trên cùng
                que(k, "#b0b3b0", -3.9 + c * 2.6 + q, 6.98 + h * 2.55, -15.07 + r * 5.05 + 2.38, .06, 2.3, .04)
with k.chat("kim-loai"):  # neo
    for s in (1, -1):
        k.ong("#33373a", [(s * 1.95, 4.3, 27.9), (s * 2.05, 3.2, 27.7)], .12, 5).ong("#33373a", [(s * 2.2, 3.5, 27.2), (s * 2.1, 3.1, 27.7), (s * 1.9, 3.5, 28.2)], .1, 5)
k.xong(dam=.3, tia=5, xa=3000)

k = Khoi("nha-kho")  # kho 20 x 12 m: tường xây lửng, vách tôn, cửa cuốn ở +z
k.mau_san = {"tuong": "#c9c6b8"}
LO = [(1.6, 6.0, 0, 4.2), (7.8, 12.2, 0, 4.2), (14.0, 18.4, 0, 4.2)]
for a, b, lo in (((-10, 6), (10, 6), LO), ((10, 6), (10, -6), [(5.0, 6.2, 0, 2.2)]), ((10, -6), (-10, -6), ()), ((-10, -6), (-10, 6), ())):
    dat, ry = tuong(k, a, b, 6, .2, 0, lo, "#ffffff", "voi", "tuong", oc=1.5)
    L_ = 20 if lo is LO or a[1] == b[1] else 12
    with k.chat("ton"), k.o("tuong"):  # nửa trên bọc tôn sóng
        n = int(L_ / .25)
        def f(u, v):
            return dat(u * L_, 4.45 + v * 1.55, .11 + (.04 if round(u * n * 2) % 2 else 0))
        with k.chi("gan"):
            luoi(k, "#d8d8d8", f, n * 2, 1, uv=(L_, 1.6))
        with k.chi("xa"):
            luoi(k, "#d8d8d8", lambda u, v: dat(u * L_, 4.45 + v * 1.55, .13), 2, 1)
with k.chat("be-tong"):
    for x in (-10, -3.4, 3.4, 10):  # trụ và giằng
        for z in (-6, 6):
            k.hop("#a8a499", x, 3, z, .42, 6, .42, vat=.02, chia=1.5)
    for z in (6.09, -6.09):
        k.hop("#a8a499", 0, 4.4, z, 20, .16, .14, vat=.015)
    k.hop("#98948a", 0, .06, 6.9, 19.6, .12, 1.7, vat=.02, chia=2.5)
for x in (-6.2, 0, 6.2):
    cua_cuon(k, x, 0, 5.98, 4.4, 4.2, c=("#5f7480", "#7a8184", "#5f7480")[int(x > 0) + int(x >= 0)], mo=.0)
    with k.chat("ton"):  # mái hắt
        k.hop("#6d7a80", x, 4.62, 6.4, 4.9, .05, .62, rx=.25, vat=.008)
    with k.chat("kim-loai"):
        for s in (1, -1):
            k.ong("#4b5256", [(x + s * 2.2, 4.25, 6.12), (x + s * 2.2, 4.55, 6.6)], .025, 4)
            k.ong("#c2a43a", [(x + s * 2.45, .1, 6.5), (x + s * 2.45, 1.0, 6.5)], .07, 6)  # cọc chống va
    with k.o("den"), k.chat("nhua"):
        k.hop("#fff6d6", x, 5.05, 6.32, .5, .14, .24, vat=.03)
cua_di(k, 9.98, 0, .4, 1.2, 2.2, math.pi / 2, canh=1, c="#56666c", chat="son")
mai_hai_doc(k, 20.9, 12.9, 2.2, 5.92, "#8b9496", "ton")
hoi(k, 10.05, 5.98, 12, 2.0, chat="ton", o="tuong")
with k.chat("nhua"):  # tấm lấy sáng
    for i in range(5):
        for s in (1, -1):
            with k.tai(-8 + i * 4, 7.12, s * 3.1, rx=s * .329):
                k.hop("#a9bcb8", 0, .02, 0, 1.0, .05, 4.2, vat=.008)
with k.chat("thep"):
    for x in (-6, 0, 6):  # cầu thông gió
        k.tien("#a9b0b1", [(8.02, .2), (8.1, .2), (8.13, .3), (8.24, .34), (8.33, .22), (8.35, .05)], 9, tam=(x, 0))
    with k.chi("gan"):
        for x in (-9.7, 9.7):
            ong_nuoc(k, x, 6.28, .1, 5.9)
# lưng nhà
for x in (-6.7, 0, 6.7):
    so_sau(k, x, 3.2, -6.1, 2.6, .9, "kinh", c="#5f6a6c", chat="ton", kinh="nhua")
cua_sau(k, 1.9, 0, -6.1, 1.1, 2.15, c="#5f6a6c", chat="ton", canh="#55706e")
for x in (-9.6, 9.6):
    ong_sau(k, x, -6.12, .1, 5.7, chat="ton")
k.xong(dam=.4, tia=6)

k = Khoi("bon-dau")  # bồn chứa dầu: tôn hàn từng vòng, thang xoắn, lan can nóc
with k.chat("be-tong"):
    k.tien("#a5a196", [(0, 5.3), (.18, 5.3), (.22, 5.2)], 24)
with k.chat("son"):
    A = np.arange(41) * TAU / 40
    for i in range(5):
        y0, y1 = .2 + i * 1.36, .2 + (i + 1) * 1.36
        V = [(math.sin(a) * r, y, math.cos(a) * r) for y, r in ((y0, 5.0), (y1 - .03, 5.0), (y1 - .015, 5.025), (y1, 5.0)) for a in A]
        C = np.array([mau("#d2d3cc") * (.97 + .05 * (i % 2)) * (1 - .1 * max(0, math.sin(a * 9 + i)) ** 6 * (y < y1 - .1)) for y in (y0, y1 - .03, y1 - .015, y1) for a in A])
        k.them(V, [[j * 41 + q, j * 41 + q + 1, (j + 1) * 41 + q + 1, (j + 1) * 41 + q] for j in range(3) for q in range(40)], C)
    k.tien("#c4c6c0", [(6.98, 5.1), (7.04, 5.1), (7.08, 4.95), (7.5, 2.8), (7.75, .5), (7.78, .3)], 24)
    k.tien("#a84232", [(5.1, 5.015), (5.55, 5.015)], 24, dau=False)
    k.vanh("#b8bab4", 0, 7.0, 0, 5.06, .07, canh=24, ngang=4)
    k.tien("#b8bab4", [(7.7, .4), (7.95, .4), (8.05, .3), (8.1, .1)], 9)
    k.tru("#b8bab4", 2.2, 7.65, 1.6, .22, .22, .5, 7)
with k.chat("kim-loai"):
    P = lambda t, r, dy=0: (math.cos(-.5 + t * 2.4) * r, .35 + t * 6.75 + dy, math.sin(-.5 + t * 2.4) * r)
    for r in (5.06, 5.4):
        k.ong("#6f7779", [P(t, r, -.05) for t in np.linspace(0, 1, 13)], .045, 4)
    k.ong("#c2a43a", [P(t, 5.4, .95) for t in np.linspace(0, 1, 13)], .03, 4)
    for i in range(27):
        t = (i + .5) / 27
        x, y, z = P(t, 5.23)
        que(k, "#8a9192", x, y, z, .36, .035, .3, ry=.5 - t * 2.4)
        if i % 3 == 0:
            with k.chi("gan"):
                k.ong("#c2a43a", [P(t, 5.4, 0), P(t, 5.4, .95)], .02, 3)
    with k.chi("gan"):
        for dy in (.5, .98):
            k.vanh("#c2a43a", 0, 7.05 + dy, 0, 4.95, .022, canh=24, ngang=3)
        for i in range(20):
            a = i * TAU / 20
            k.ong("#c2a43a", [(math.sin(a) * 4.95, 7.05, math.cos(a) * 4.95), (math.sin(a) * 4.95, 8.03, math.cos(a) * 4.95)], .022, 3)
    with k.tai(0, 1.0, 5.03, rx=math.pi / 2):  # cửa người chui
        k.tien("#9aa0a0", [(-.05, .42), (.05, .42), (.06, .36), (.1, .36), (.12, .3)], 9)
    k.ong("#7d8587", [(-2, .5, 4.6), (-2, .5, 5.25)], .16, 7).vanh("#a84232", -2, .85, 5.12, .16, .025, canh=8, ngang=4).ong("#7d8587", [(-2, .5, 5.12), (-2, .85, 5.12)], .04, 5)
k.xong(dam=.3, tia=6)

k = Khoi("ong-khoi")  # ống khói bê tông sọc đỏ trắng 30 m, nhà lò gạch dưới chân
R_ = lambda y: 1.9 - y * .0293
with k.chat("son"):
    for i in range(8):
        y0, y1 = i * 3.75, (i + 1) * 3.75
        k.tien("#a8402f" if i % 2 else "#d8d4c8", [(y0, R_(y0)), (y0 + 1.25, R_(y0 + 1.25)), (y0 + 2.5, R_(y0 + 2.5)), (y1, R_(y1))], 14, dau=False)
    k.tien("#6b635a", [(28.9, R_(28.9) + .01), (30, R_(30) + .01)], 14, dau=False)
    k.tien("#1f1c1a", [(28.5, .8), (30.05, .85), (30.06, 1.05)][::-1], 14, dau=False)
    k.tien("#4b4844", [(29.9, 1.03), (29.95, 1.12), (30.08, 1.12), (30.12, 1.0)], 14, dau=False)
with k.chat("kim-loai"):
    for y in (10.5, 19, 27.6):  # sàn công tác
        r = R_(y)
        k.tien("#5f686a", [(y - .05, r), (y - .04, r + .62), (y + .02, r + .62), (y + .03, r)], 14, dau=False)
        k.vanh("#5f686a", 0, y + 1, 0, r + .58, .03, canh=14, ngang=3)
        with k.chi("gan"):
            k.vanh("#5f686a", 0, y + .5, 0, r + .58, .02, canh=14, ngang=3)
            for i in range(10):
                a = i * TAU / 10
                que(k, "#5f686a", math.sin(a) * (r + .58), y + .5, math.cos(a) * (r + .58), .04, 1, .04)
    with k.chi("gan"):  # thang leo có lồng
        for s in (1, -1):
            k.ong("#5f686a", [(R_(0) + .16, 0, s * .22), (R_(30) + .16, 29.6, s * .22)], .03, 3)
        for i in range(48):
            y = .4 + i * .61
            que(k, "#5f686a", R_(y) + .16, y, 0, .03, .03, .44)
with k.chat("gach"):  # nhà lò
    k.hop("#96543c", 0, 1.3, 3.4, 5.6, 2.6, 3.6, vat=.02, chia=.8)
with k.chat("be-tong"):
    k.hop("#a5a196", 0, .15, 3.4, 5.9, .3, 3.9, vat=.03).hop("#98948a", 0, 2.7, 3.4, 6, .2, 4, vat=.03)
    k.tien("#a5a196", [(0, 2.15), (.5, 2.15), (.6, 1.92)], 14)
    k.hop("#a5a196", 0, 2.12, 5.26, 1.9, .16, .16, vat=.015)
with k.chat("kim-loai"):
    k.hop("#4d5a5c", 0, 1.15, 5.22, 1.6, 1.8, .08, vat=.01)
    que(k, "#2c3233", 0, 1.15, 5.265, .02, 1.75, .01)
    for x in (-1.9, 1.9):
        que(k, "#2c3233", x, 1.7, 5.205, .9, .7, .03)
        for i in range(5):
            que(k, "#7d8587", x, 1.45 + i * .125, 5.23, .86, .05, .03, rx=.5)
with k.o("den"), k.chat("nhua"):
    for s in (1, -1):
        k.cau("#ff4a3a", s * 1.15, 29.5, 0, .16, muc=1)
k.xong(dam=.2, tia=5)

k = Khoi("ben-cang")  # đoạn cầu cảng bê tông 20 x 16 m, mặt ở y = 0
with k.chat("be-tong"):
    k.hop("#a7a396", 0, -.32, 0, 20, .62, 16, vat=.02, chia=1.6)
    k.hop("#97938a", 0, -.8, 7.6, 20, .7, .7, vat=.03, chia=2)
    for z in (-6, 0, 6):
        k.hop("#97938a", 0, -.85, z, 20, .5, .9, vat=.03, chia=2)
    for x in (-7.5, 0, 7.5):  # cọc ống
        for z in (-6, 0, 6):
            k.tien("#8f8b7f", [(-6.4, .45), (-3.4, .45), (-3.2, .47), (-1.1, .47)], 9, tam=(x, z))
            k.tien("#4d5540", [(-6.42, .47), (-3.9, .475), (-3.6, .455)], 9, tam=(x, z), dau=False)  # rong rêu, hà bám
    que(k, "#8a867b", 0, -.005, -2, 20, .012, .03), que(k, "#8a867b", 0, -.005, 2.6, 20, .012, .03)
with k.chat("kim-loai"):  # ray cẩu
    for z in (-5.2, 5.2):
        que(k, "#5a534c", 0, .015, z, 20, .05, .3), que(k, "#7d746a", 0, .055, z, 20, .06, .08)
with k.chat("son"):
    for i in range(20):  # gờ chắn vàng đen
        k.hop(("#c9a227", "#2b2b2a")[i % 2], -9.5 + i, .1, 7.75, .99, .2, .28, vat=.02)
with k.chat("kim-loai"):
    for x in (-5, 1.4, 7.9):  # cọc bích
        k.tien("#33383a", [(0, .34), (.05, .34), (.07, .2), (.3, .17), (.38, .3), (.46, .3), (.5, .2)], 9, tam=(x, 7.05))
    with k.chi("gan"):
        for x in (-7.5, 0, 7.5):
            for s in (1, -1):
                k.ong("#33383a", [(x + s * .3, -.1, 8.02), (x + s * .3, -.65, 8.12)], .02, 4)
with k.chat("cao-su"):  # lốp chống va
    for x in (-7.5, -3.75, 0, 3.75, 7.5):
        k.vanh("#232323", x, -.72, 8.0, .42, .17, rx=math.pi / 2, canh=10, ngang=6)
k.xong(dam=.3, tia=6)

# ===== ĐỒI CÁT BAY =====
k = Khoi("tua-bin")  # trụ điện gió, trục quay ở (0, 24, 1.1)
with k.chat("son"):
    k.tien("#e2e5e4", [(-.5, 1.1), (7.5, .93), (7.53, .95), (7.6, .95), (7.63, .925), (15.5, .745), (15.53, .765), (15.6, .765), (15.63, .74), (23.35, .56), (23.5, .62)], 14)
    vo(k, "#dfe3e2", [(-1.62, .35, 23.6, 24.45), (-1.5, .52, 23.45, 24.58), (-.6, .6, 23.36, 24.66), (.5, .58, 23.36, 24.62), (.85, .5, 23.45, 24.5)], 5, 14)
    k.hop("#b9bfbe", 0, 24.72, -1.1, .5, .12, .6, vat=.02)
    with k.tai(0, .95, 1.03):
        k.hop("#8d9697", 0, 0, 0, .75, 1.9, .16, vat=.03)
    with k.chi("gan"):
        k.ong("#8d9697", [(.2, 24.7, -1.4), (.2, 25.2, -1.4)], .015, 3).ong("#8d9697", [(.05, 25.2, -1.4), (.35, 25.2, -1.4)], .015, 3)
        for i in range(4):
            k.hop("#b9bfbe", 0, .04 - i * .13, 1.35 + i * .17, 1.0, .05, .2, vat=.01)
with k.chat("kim-loai"):
    with k.tai(0, 24, .84, rx=math.pi / 2):
        k.tien("#7d8587", [(0, .44), (.12, .44)], 12)
with k.o("den"), k.chat("nhua"):
    k.cau("#ff4a3a", 0, 24.9, -1, .13, muc=1)
k.xong(dam=.1, tia=4, dat=False)

k = Khoi("tua-bin-canh")  # ba cánh khí động: gốc tròn, bụng rộng, xoắn dần ra mũi
with k.chat("son"):
    with k.tai(0, 0, -.1, rx=math.pi / 2):
        k.tien("#dfe3e2", [(-.35, .58), (.05, .6), (.35, .5), (.62, .3), (.78, .08), (.8, .01)], 12)
    for i in range(3):
        with k.tai(0, 0, 0, rz=i * TAU / 3):
            T = [(.4, .26, .26, 0), (1.0, .26, .25, 0), (2.4, .56, .16, .35), (3.6, .55, .13, .28), (6, .42, .085, .16), (8.6, .3, .055, .08), (9.15, .27, .05, .07), (9.75, .235, .045, .06), (10.7, .16, .03, .04), (11.2, .03, .01, .03)]
            m = 12
            V, C = [], []
            for y, w, d, g in T:
                for q in range(m):
                    a = q * TAU / m
                    px = math.cos(a) * w + (w - .26) * .55
                    pz = math.sin(a) * d * (1 if w < .27 and y < 2 else (.55 + .45 * math.cos(a - math.pi) if math.cos(a) > 0 else 1))
                    V.append((px * math.cos(g) + pz * math.sin(g), y, -px * math.sin(g) + pz * math.cos(g)))
            F = [[r * m + (q + 1) % m, r * m + q, (r + 1) * m + q, (r + 1) * m + (q + 1) % m] for r in range(len(T) - 1) for q in range(m)]
            for r in range(len(T) - 1):
                k.them([V[r * m + q] for q in range(m)] + [V[(r + 1) * m + q] for q in range(m)], [[(q + 1) % m, q, m + q, m + (q + 1) % m] for q in range(m)], "#a8402f" if r == 6 else "#e2e5e4")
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

k = Khoi("leu-cat")  # lều vải nghỉ chân: vải võng giữa các cột, diềm, dây chằng, thảm và gối
k.mau_san = {"mau": "#b98a4e"}
with k.o("mau"), k.chat("vai"):
    for i in range(8):
        a0 = i * TAU / 8
        def f(u, v):
            a, t = a0 + u * TAU / 8, 1 - v
            r = 2.62 * t * (1 - .1 * 4 * u * (1 - u) * t) / (math.cos((u - .5) * TAU / 8) / math.cos(TAU / 16)) * 1.0 + .03
            return math.cos(-a) * r, 2.12 + 1.38 * (1 - t ** .72) - .16 * 4 * u * (1 - u) * t, math.sin(-a) * r
        luoi(k, lambda u, v: mau("#ffffff" if i % 2 else "#d9d2c4") * (.94 + .06 * v), f, 6, 6, hai=True, uv=(2, 2.8))
        luoi(k, "#e8e2d4", lambda u, v: np.array(f(u, 0)) - (0, .26 * (1 - v) * (.55 + .45 * abs(math.cos(u * math.pi * 3))), 0), 9, 1, hai=True)
with k.chat("go-tron"):
    k.ong("#6d5540", [(0, 0, 0), (0, 3.5, 0)], .055, 6)
    for i in range(8):
        p = i * TAU / 8
        c_, s_ = math.cos(p), math.sin(p)
        k.ong("#7d644a", [(c_ * 2.58, 0, s_ * 2.58), (c_ * 2.6, 2.16, s_ * 2.6)], .045, 5, lech=.15)
    k.tien("#6d4a32", [(.22, .5), (.26, .52), (.3, .52)], 14, tam=(0, .75))
    for q in range(3):
        k.ong("#6d4a32", [(math.sin(q * 2.1) * .35, .08, .75 + math.cos(q * 2.1) * .35), (math.sin(q * 2.1) * .3, .24, .75 + math.cos(q * 2.1) * .3)], .03, 4)
with k.chat("vai"):  # thảm hoa văn
    for w, y, c in ((3.5, .02, "#6d2a22"), (3.2, .032, "#c2a26a"), (3.08, .044, "#7d3227"), (1.9, .056, "#c2a26a"), (1.78, .068, "#2f4a56")):
        que(k, c, 0, y, 0, w, .02, w)
    with k.chi("gan"):
        for i in range(8):
            for s in (1, -1):
                for t in (0, 1):
                    q = (-1.23 + i * .35, s * 1.25)
                    que(k, "#c2a26a", q[t], .058, q[1 - t], .15, .014, .15, ry=math.pi / 4)
    for i in range(7):  # gối tựa
        a = i * .62 + 2.75
        k.hop(("#8a3a2c", "#b98a3c", "#3f5f5a", "#c9b894")[i % 4], math.cos(a) * 1.45, .27, -math.sin(a) * 1.45, .5, .4, .17, ry=math.atan2(-math.cos(a), math.sin(a)), rx=-.25, vat=.075)
with k.chat("dong"):  # ấm trà
    k.tien("#a8823f", [(.3, .1), (.36, .13), (.46, .1), (.52, .04), (.56, .015)], 9, tam=(0, .75))
    k.ong("#a8823f", [(.11, .38, .75), (.2, .45, .75), (.22, .5, .75)], [.025, .018, .012], 5)
k.xong(dam=.3, tia=8)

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

k = Khoi("gian-chieng")  # giàn cồng chiêng: cột gỗ đẽo khấc, chiêng núm và chiêng bằng treo dây thừng
with k.chat("go-tron"):
    for s in (1, -1):
        k.tien("#5b4030", [(0, .17), (.08, .17), (.5, .13), (.62, .16), (.74, .11), (.86, .16), (1.0, .125), (2.0, .115), (2.1, .15), (2.2, .1), (2.3, .15), (2.42, .12), (2.6, .13)], 9, tam=(s * 2.6, 0))
    k.ong("#6b4c38", [(-3, 2.47, 0), (-1.5, 2.5, 0), (0, 2.49, 0), (1.5, 2.5, 0), (3, 2.48, 0)], [.075, .09, .085, .09, .07], 8)
with k.chat("vai"):
    for s in (1, -1):
        for y in (2.44, 2.5, 2.56):
            k.vanh("#8a744e", s * 2.6, y - .02, 0, .14, .016, canh=9, ngang=3)
for i, r in enumerate((.62, .54, .46, .4, .34)):
    x = -2.0 + i * 1.02 - (.06 if i == 0 else 0)
    yc = 1.75 - r * .3
    with k.chat("vai"):
        for s in (1, -1):
            k.ong("#9a855c", [(x + s * r * .45, 2.58, 0), (x + s * r * .45, yc + r * .86, .02)], .014, 4)
    with k.tai(x, yc, 0, rx=math.pi / 2), k.chat("dong"):
        G_ = "#94703a"
        k.tien(G_, [(-.09, r * .93), (-.085, r * .97), (.02, r), (.05, r * .97), (.062, r * .9), (.058, r * .84), (.045, r * .8), (.05, r * .5), (.05, r * .33), (.075, r * .28)], 14, dau=False, lech=.06)
        k.tien("#b08a4c" if i % 2 == 0 else G_, [(.075, r * .28), (.12, r * .22), (.145, r * .12), (.15, .005)] if i % 2 == 0 else [(.05, r * .33), (.055, r * .15), (.055, .005)], 12, dau=False)
        k.tien("#4d3a22", [(-.088, r * .93), (.035, r * .9), (.035, .005)][::-1], 14, dau=False)
        with k.chi("gan"):
            k.vanh("#6d5229", 0, .052, 0, r * .66, .008, canh=16, ngang=3)
k.xong(dam=.35, tia=8)

k = Khoi("tuong-go")  # tượng nhà mồ Tây Nguyên: đẽo từ một khúc gỗ, người ngồi ôm má
XAM, XAM2 = "#7d6a55", "#5f4f40"
with k.chat("go-tron"):
    k.tien(XAM2, [(0, .33), (.06, .34), (.36, .32), (.4, .28), (.44, .3), (.68, .3), (.7, .27)], 9, lech=.08)
    BP = [((0, .84, -.03), (.25, .2, .22), 0, XAM), ((0, 1.08, -.05), (.21, .26, .17), 0, XAM), ((0, 1.3, -.02), (.25, .12, .15), 0, XAM), ((0, 1.45, .02), (.09, .1, .09), 0, XAM),
          ((0, 1.7, .04), (.165, .24, .17), 0, XAM), ((0, 1.62, .14), (.12, .15, .09), 0, XAM), ((0, 1.86, .03), (.17, .13, .175), 0, XAM),
          ((0, 1.68, .235), (.028, .085, .04), 0, XAM), ((0, 1.785, .175), (.125, .028, .05), 0, XAM)]
    for s in (1, -1):
        BP += [((s * .14, .82, .16), (.105, .1, .24), 0, XAM), ((s * .16, .8, .34), (.1, .11, .1), 0, XAM),  # đùi, gối
               ((s * .16, .62, .36), (.075, .2, .08), 0, XAM), ((s * .155, .42, .37), (.065, .16, .07), 0, XAM), ((s * .15, .29, .43), (.07, .05, .13), 0, XAM),
               ((s * .27, 1.2, .02), (.07, .15, .08), s * .15, XAM), ((s * .26, 1.02, .14), (.06, .1, .13), 0, XAM), ((s * .22, .97, .28), (.06, .075, .075), 0, XAM),  # tay chống gối
               ((s * .19, 1.17, .29), (.05, .17, .055), s * .12, XAM), ((s * .15, 1.4, .25), (.05, .13, .055), s * .16, XAM), ((s * .135, 1.54, .2), (.05, .085, .06), 0, XAM),
               ((s * .175, 1.69, .03), (.025, .07, .045), 0, XAM)]
    k.nan(BP, luoi=.02, muot=3, giu=.42, canh_mau=.02)
    for s in (1, -1):  # mắt, miệng khoét
        k.cau("#231b15", s * .066, 1.728, .197, .036, .014, .02, 1)
    k.cau("#231b15", 0, 1.565, .222, .05, .011, .02, 1)
    k.tien(XAM2, [(1.9, .182), (1.93, .186), (1.96, .15), (2.0, .06)], 9, tam=(0, .025))
    with k.chi("gan"):  # vết nứt dọc thớ
        for a, y0, y1 in ((.5, .05, .34), (2.2, .1, .6), (3.6, .04, .33), (4.8, .2, .62), (5.6, .45, .66)):
            r = .325
            que(k, "#2c231b", math.sin(a) * (r - .008), (y0 + y1) / 2, math.cos(a) * (r - .008), .012, y1 - y0, .02, ry=a)
k.xong(dam=.6, tia=12)

# ===== ĐỈNH TUYẾT =====
k = bat_dau("thong-tuyet")
thong(k, 7, 1.75, .95, 16, moi=(8, 6), tuyet=True, sac=("#a8bcb4", "#d4e0d4"))
xong(k, xa=320)

k = Khoi("nha-go-tuyet")  # nhà gỗ tròn mái phủ tuyết 8 x 6 m
with k.chat("da"):
    k.hop("#857f74", 0, .22, 0, 8.5, .44, 6.5, vat=.04, chia=1)
    for i in range(34):
        t = i / 34 * 4
        m, u = int(t), (t % 1 - .5) * 2
        x, z = [(u * 4.2, 3.24), (4.24, -u * 3.2), (-u * 4.2, -3.24), (-4.24, u * 3.2)][m]
        k.hop("#7d776c", x, .2, z, gz.uniform(.4, .7), gz.uniform(.28, .42), .16, ry=m * math.pi / 2, vat=.05, lech=.25)
G1 = "#7d5a40"
with k.chat("go-tron"):
    for j in range(9):
        y = .58 + j * .325
        for s in (1, -1):
            for a, b in (((-4.35, -3.1), (-1.9, -.65), (.65, 1.9), (3.1, 4.35)) if s > 0 and 2 <= j <= 4 else ((-4.35, -.65), (.65, 4.35)) if s > 0 and j < 6 else ((-4.35, 4.35),)):
                k.ong(G1, [(a, y, s * 3), (b, y, s * 3)], .175, 6, lech=.16)
            k.ong(G1, [(s * 4, y + .16, -3.35), (s * 4, y + .16, 3.35)], .175, 6, lech=.16)
    for s in (1, -1):  # hồi nhà gỗ ngang ngắn dần
        for j in range(7):
            w = 3.0 * (1 - (j + .5) / 7.4)
            k.ong(G1, [(s * 4, 3.62 + j * .325, -w), (s * 4, 3.62 + j * .325, w)], .17, 6, lech=.16)
    for z in (-2, 0, 2):  # đòn tay thò ra
        k.ong("#5f4430", [(-4.6, 5.9 - abs(z) * .9 - .12, z), (4.6, 5.9 - abs(z) * .9 - .12, z)], .12, 6)
que(k, TOI, 0, 1.9, 0, 7.6, 2.9, 5.6)
KH = "#4e3827"
for s in (1, -1):
    x = s * 2.5
    with k.o("den"), k.chat("kinh"):
        tam(k, "#ffd99a", x, 1.62, 3.0, 1.15, 1.02)
    with k.chat("go-tron"):
        for q in (1, -1):
            k.hop(KH, x + q * .62, 1.62, 3.08, .13, 1.24, .3, vat=.012).hop(KH, x, 1.62 + q * .57, 3.08, 1.2, .13, .3, vat=.012)
        que(k, KH, x, 1.62, 3.05, .05, 1.02, .05), que(k, KH, x, 1.62, 3.05, 1.12, .05, .05)
        for q in (1, -1):
            k.hop("#6d2f26", x + q * .93, 1.62, 3.22, .46, 1.14, .05, vat=.008)
    with k.chat("hat"):
        k.hop("#eef1f3", x, 1.13 + .02, 3.3, 1.3, .09, .16, vat=.04)
cua_di(k, 0, .44, 3.05, 1.2, 2.05, canh=1, c="#5d3f2c", khung=KH)
with k.chat("go-tron"):
    for s in (1, -1):
        k.hop(KH, s * .64, 1.48, 3.08, .12, 2.12, .36, vat=.012)
    k.hop(KH, 0, 2.55, 3.08, 1.42, .14, .36, vat=.012)
def tuyet_(u, v, s, e):  # mặt tuyết phồng nhẹ, gợn, mép dày
    X_, t = (u - .5) * 9.2, v
    return s * X_, 2.92 + 3.4 * t * .94 + e * (.75 + .25 * math.sin(u * 17 + s) * math.sin(v * 9 + u * 5)) * (min(1, (1 - abs(2 * u - 1)) * 14 + .35)), s * (3.62 * (1 - t))
for s in (1, -1):
    with k.chat("hat"):
        luoi(k, lambda u, v: mau("#e9edf0") * (.95 + .05 * math.sin(u * 23 + v * 7)), lambda u, v: tuyet_(u, v, s, .3), 22, 7)
        luoi(k, "#d3dce3", lambda u, v: np.array(tuyet_(u, 0, s, .3 * v)) - (0, .1 * (1 - v) * (1 + .6 * math.sin(u * 40)), 0) + (0, 0, s * .05 * math.sin(v * 3.1)), 22, 2)
        for q in (1, -1):
            luoi(k, "#d3dce3", lambda u, v: tuyet_(1 if q > 0 else 0, u if q > 0 else 1 - u, s, .3 * v), 6, 1)
    with k.chat("go-tron"):
        P = lambda x, t, e: (s * x, 2.92 + 3.2 * t + e, s * 3.6 * (1 - t))
        k.them([P(-4.58, 0, -.08), P(4.58, 0, -.08), P(4.58, 1, -.08), P(-4.58, 1, -.08)], [[3, 2, 1, 0]], "#54402f")
        k.them([P(-4.58, 0, -.08), P(4.58, 0, -.08), P(4.58, 0, .02), P(-4.58, 0, .02)], [[0, 1, 2, 3]], "#54402f")
        for q in (1, -1):
            k.ong("#54402f", [P(q * 4.55, 0, -.05), P(q * 4.55, 1, -.05)], .09, 4)
with k.chat("hat"):
    k.ong("#e9edf0", [(x, 6.38 + .02 * math.sin(x * 3), 0) for x in np.linspace(-4.55, 4.55, 9)], .19, 6)
with k.chat("men"), k.chi("gan"):  # băng nhũ
    for i in range(30):
        x = -4.4 + i * .303
        k.ong("#c5d5dc", [(x, 2.86, 3.66), (x, 2.86 - gz.uniform(.12, .4), 3.66)], [.026, .004], 4)
with k.chat("da"):  # ống khói đá
    k.hop("#857f74", 2.4, 5.6, -.9, .86, 2.3, .86, vat=.03, chia=.5)
    for j in range(5):
        for q in range(4):
            a = q * math.pi / 2
            k.hop("#857f74", 2.4 + math.sin(a) * .42, 5.35 + j * .29, -.9 + math.cos(a) * .42, gz.uniform(.5, .8), .25, .1, ry=a, vat=.04, lech=.3)
    k.hop("#6d675d", 2.4, 6.76, -.9, 1.06, .1, 1.06, vat=.02)
with k.chat("hat"):
    k.hop("#e9edf0", 2.4, 6.86, -.9, 1.0, .16, 1.0, vat=.07)
with k.o("den"), k.chat("nhua"):
    for i in range(16):
        k.cau(("#d8402f", "#ffb52e", "#4fae4a", "#3f7fd6")[i % 4], -4.3 + i * .573, 2.74 - .07 * (i % 2), 3.7, .045, .06, .045, 1)
with k.chat("la-xanh"):  # vòng lá thông
    for i in range(44):
        a = i * TAU / 44
        k.la("#2c4a2c", (math.cos(a) * .24, 1.95 + math.sin(a) * .24, 3.2), (math.cos(a + 1.1), math.sin(a + 1.1), .35 * (1 if i % 2 else -.1) + .2), .17, .05, "#4f6f42", .3)
with k.chat("vai"):
    k.cau("#9c2f26", 0, 1.72, 3.24, .06, muc=1)
# lưng nhà
for x in (-1.8, 1.8):
    so_sau(k, x, 1.95, -3.17, 1.15, .95, "kinh", c="#5f4430", nguong="#5f4430")
k.xong(dam=.5, tia=8)

k = Khoi("nguoi-tuyet")
def tuyet_cau(y, r, ry_):
    n, m = 20, 11
    def f(u, v):
        a, b = u * TAU, (v - .5) * math.pi
        e = 1 + .022 * math.sin(a * 3 + y * 5) * math.cos(b) + .014 * math.sin(a * 7 + b * 5 + y) * math.cos(b)
        return math.sin(a) * math.cos(b) * r * e, max(0, y + math.sin(b) * ry_ * e), math.cos(a) * math.cos(b) * r * e
    luoi(k, lambda u, v: mau("#e6eaee") * (.93 + .07 * math.sin(u * 37) * math.sin(v * 23)), f, n, m, uv=(r * 6.3, ry_ * 3.1))
with k.chat("hat"):
    tuyet_cau(.52, .6, .56), tuyet_cau(1.3, .43, .4), tuyet_cau(1.92, .3, .3)
    k.tien("#dfe5ea", [(0, .6), (.05, .56), (.12, .4)], 14, dau=False)
with k.chat("dat-nung"):  # củ cà rốt
    k.ong("#c9692a", [(0, 1.92, .26), (.004, 1.918, .36), (0, 1.905, .48), (.005, 1.9, .62)], [.05, .043, .026, .006], 7)
with k.chat("da"):  # than
    for s in (1, -1):
        k.hop("#1f1e1f", s * .105, 2.0, .275, .055, .05, .04, rx=.3, rz=s * .5, vat=.015)
    for i in range(5):
        a = (i - 2) * .27
        k.hop("#1f1e1f", math.sin(a) * .22, 1.8 - math.cos(a) * .04 + .02, .27 - abs(a) * .06, .03, .028, .025, rz=a, vat=.009)
    for y, z in ((1.12, .4), (1.3, .44), (1.48, .39)):
        k.hop("#1f1e1f", 0, y, z, .06, .055, .04, rz=y * 9, vat=.016)
with k.chat("vo-cay"):
    for s in (1, -1):
        k.ong("#54412f", [(s * .36, 1.4, 0), (s * .6, 1.5, .03), (s * .78, 1.68, .02), (s * .95, 1.9, .06)], [.03, .025, .02, .008], 5)
        k.ong("#54412f", [(s * .76, 1.66, .02), (s * .9, 1.7, .12), (s * .96, 1.76, .16)], [.016, .012, .005], 4).ong("#54412f", [(s * .82, 1.73, .03), (s * .83, 1.88, -.03)], [.013, .005], 4)
with k.chat("vai"):  # khăn len
    k.vanh("#8f2a26", 0, 1.66, 0, .27, .07, canh=16, ngang=5).vanh("#a33a30", 0, 1.7, 0, .25, .045, canh=16, ngang=5)
    with k.tai(.17, 1.63, .27, rx=-.18, rz=.12):
        for i in range(5):
            k.hop(("#8f2a26", "#d8cdb8")[i % 2], 0, -.05 - i * .085, .02 + .02 * math.sin(i), .15, .087, .035, vat=.012)
        with k.chi("gan"):
            for i in range(7):
                k.ong("#d8cdb8", [(-.06 + i * .02, -.42, .02), (-.065 + i * .021, -.5, .025)], .006, 3)
    k.tien("#26262a", [(2.15, .31), (2.155, .345), (2.175, .35), (2.19, .33), (2.195, .215), (2.36, .2), (2.52, .215), (2.555, .2), (2.56, .02)], 14)
    k.tien("#8f2a26", [(2.195, .22), (2.2, .225), (2.265, .217), (2.27, .208)], 14, dau=False)
k.xong(dam=.3, tia=8)

k = bat_dau("cay-noel")  # cây thông Noel 14 m, đèn màu và ngôi sao
Q = thong(k, 13.6, 4.35, 1.5, 15, 1.6, .36, moi=(10, 7), tru=.1)


def len_tan_xa(e):  # dời một điểm vào mặt các tầng nón của bản xa (cùng công thức với thong())
    lon, e = .05, np.array([e[0], max(e[1], 1.0), e[2]])
    for i in range(9):
        t = i / 9
        y, r = 1.5 + (13.6 * .93 - 1.5) * t ** .92, 4.35 * (1 - t) ** .82 + .435
        dinh, mep = min(13.6, y + 12.1 / 9 * 1.7), y - r * (.40 - .22 * t) * .78
        if mep <= e[1] <= dinh:
            lon = max(lon, r * .73 * (dinh - e[1]) / (dinh - mep))
    q = e.copy()
    q[[0, 2]] *= min(1, lon / max(1e-6, math.hypot(e[0], e[2])))
    return q


for i, (p, h, ng, l) in enumerate(Q):  # quả châu treo dưới đầu cành, bóng đèn bám lưng cành
    e = p + h * l * .86
    if i % 3 == 0:
        c, r = ("#a81e24", "#c79a3a", "#b8bcc0", "#24563a", "#8a1c3a")[(i // 3) % 5], .17 - .05 * e[1] / 14
        qua(k, e - UP * (r + .1), r, c, "vang" if c == "#c79a3a" else "men", tam_xa=len_tan_xa(e - UP * (r + .1)))
    elif i % 3 == 1:
        with k.o("den"):
            with k.chat("nhua"):
                for noi, q in (("gan", e + UP * .06), ("xa", len_tan_xa(e))):
                    with k.chi(noi):
                        k.them(_cau(1)[0] * .10 + q, _cau(1)[1], MAU[i % 6], _cau(1)[0])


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
xong(k, ao=1.2, xa=1700)

k = Khoi("co-trai")  # cọc cờ đánh dấu đường trượt
k.mau_san = {"mau": "#b8322a"}
with k.chat("nhua"):
    k.ong("#d9dcdb", [(0, 0, 0), (0, 1.86, 0)], .022, 6).cau("#d9dcdb", 0, 1.875, 0, .028, muc=1)
    for y in (.45, .5):
        k.tien("#b8322a", [(y, .024), (y + .025, .024)], 7, dau=False)
with k.o("mau"), k.chat("vai"):
    luoi(k, lambda u, v: mau("#ffffff") * (.92 + .08 * math.cos(u * 8)), lambda u, v: (.02 + u * .78, 1.54 + (v - .5) * .68 * (1 - u) + .01 * u, .035 * math.sin(u * 7) * u), 8, 2, hai=True)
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

k = Khoi("xe-truot-tuyet")  # xe trượt tuyết: vỏ khí động, kính chắn gió, băng xích, ván trước có giảm xóc
k.mau_san = {"mau": "#b0382c"}
with k.o("mau"), k.chat("son"):
    vo(k, "#ffffff", [(-.2, .2, .4, .72), (.05, .27, .34, .84), (.4, .33, .3, .92), (.75, .31, .3, .82), (1.0, .25, .34, .66), (1.14, .14, .4, .54)], 3, 18)
    vo(k, "#f2f2f2", [(-1.02, .12, .5, .6), (-.85, .2, .42, .68), (-.2, .23, .4, .72)], 4, 12)
with k.chat("nhua"):
    k.hop("#1f2123", 0, .27, -.36, .62, .05, 1.3, vat=.015)  # bậc để chân
    for s in (1, -1):
        k.hop("#26292b", s * .3, .55, .55, .06, .2, .42, vat=.02)
        with k.chi("gan"):
            for i in range(4):
                que(k, "#0f1011", s * .333, .49 + i * .04, .55, .01, .016, .32)
    k.hop("#1f2123", 0, .38, 1.17, .34, .07, .1, vat=.02)
with k.chat("da-thu"):  # yên
    k.nan([((0, .76, -.05), (.13, .08, .2), 0, "#1d1d1f"), ((0, .78, -.4), (.16, .09, .28), 0, "#1d1d1f"), ((0, .84, -.72), (.17, .1, .22), 0, "#1d1d1f")], luoi=.022, muot=4, giu=.5)
with k.chat("kinh"):
    luoi(k, "#5c6a70", lambda u, v: (math.sin((u - .5) * 2.2) * (.27 - .07 * v), .86 + v * .3 - .04 * abs(u - .5), .42 + math.cos((u - .5) * 2.2) * .2 - v * .22), 8, 3, hai=True)
with k.chat("cao-su"):  # băng xích
    pr = [(-1.0, .24), (-.93, .1), (-.75, .05), (.0, .05), (.2, .12), (.24, .24), (.1, .34), (-.85, .36)]
    P = []
    for (z0, y0), (z1, y1) in zip(pr, pr[1:] + pr[:1]):
        m = max(1, round(math.hypot(z1 - z0, y1 - y0) / .075))
        P += [((z0 + (z1 - z0) * i / m), (y0 + (y1 - y0) * i / m), math.atan2(y1 - y0, z1 - z0)) for i in range(m)]
    for i, (z, y, a) in enumerate(P):
        que(k, "#232425", 0, y, z, .38, .03, .08, rx=-a)
        with k.chi("gan"):
            if i % 2:
                que(k, "#1a1b1c", 0, y - .02 * math.cos(a), z + .02 * math.sin(a), .36, .03, .015, rx=-a)
with k.chat("kim-loai"):
    for s in (1, -1):
        for z in (-.82, -.4, .05):
            with k.tai(s * .12, .2, z, rz=math.pi / 2):
                k.tru("#6f7678", 0, 0, 0, .09, .09, .03, 8)
        que(k, "#6f7678", s * .14, .12, -.4, .03, .05, .9)
with k.chat("thep"):
    for s in (1, -1):
        k.ong("#8f979a", [(s * .24, .48, .72), (s * .42, .17, .72)], .02, 5).ong("#8f979a", [(s * .24, .36, .55), (s * .42, .17, .72)], .018, 5)
        with k.chi("gan"):
            for i in range(6):
                t = .15 + i * .09
                k.vanh("#c2a43a", s * (.24 + .18 * t), .48 - .31 * t, .72, .034, .007, rz=s * -.53, canh=6, ngang=3)
    k.ong("#33373a", [(0, .8, .3), (0, 1.1, .2)], .022, 5).ong("#33373a", [(-.36, 1.12, .1), (-.16, 1.13, .2), (.16, 1.13, .2), (.36, 1.12, .1)], .015, 5)
    k.ong("#33373a", [(-.13, .62, -.98), (-.14, .8, -1.02), (.14, .8, -1.02), (.13, .62, -.98)], .015, 5)
with k.chat("nhua"):
    for s in (1, -1):  # ván trượt, tay nắm
        luoi(k, "#26292b", lambda u, v: (s * .42 + (u - .5) * .15, .02 + .33 * max(0, (v - .72) / .28) ** 2, .02 + v * 1.42), 1, 10, hai=False)
        luoi(k, "#1a1b1c", lambda u, v: (s * .42 - (u - .5) * .15, .0 + .33 * max(0, (v - .72) / .28) ** 2, .02 + v * 1.42), 1, 10)
        for q in (1, -1):
            k.ong("#c2a43a", [(s * .42 + q * .075, .025 + .33 * max(0, (v - .72) / .28) ** 2, .02 + v * 1.42) for v in np.linspace(0, 1, 9)], .014, 4)
        k.hop("#33373a", s * .42, .09, .72, .06, .14, .2, vat=.012)
        k.ong("#17181a", [(s * .24, 1.128, .155), (s * .38, 1.12, .085)], .023, 6)
with k.o("den"), k.chat("kinh"):
    for s in (1, -1):
        k.cau("#fff6d8", s * .13, .6, 1.03, .075, .04, .05, 2)
    k.hop("#d8382c", 0, .6, -1.02, .2, .05, .02, vat=.006)
hoan(k)

k = Khoi("xe-dia-hinh")  # xe bốn bánh chạy cát (ATV): khung ống, chắn bùn nhựa, giảm xóc, giá chở đồ; bánh lắp ở (±.56, .32, -.66 và .72)
k.mau_san = {"mau": "#a5352a"}
DN, KH = "#1c1e20", "#2b2e30"
with k.chat("son"):  # khung ống thép
    for s in (1, -1):
        k.ong(KH, [(s * .15, .36, -.8), (s * .17, .34, -.3), (s * .17, .34, .5), (s * .13, .42, .95), (s * .12, .66, 1.02)], .02, 7)
        k.ong(KH, [(s * .13, .66, -.92), (s * .14, .7, -.4), (s * .1, .8, .25), (s * .1, .72, .8)], .018, 7)
        k.ong(KH, [(s * .15, .36, -.8), (s * .13, .66, -.92)], .018, 7)
        for z in (-.66, .72):  # càng chữ A
            for dz in (-.13, .13):
                k.ong(KH, [(s * .15, .37, z + dz), (s * .5, .31, z)], .016, 6)
                k.ong(KH, [(s * .14, .5, z + dz * .8), (s * .48, .4, z)], .013, 6)
    for z in (-.66, .72):
        for s in (1, -1):
            lo_xo(k, (s * .17, .7, z), (s * .4, .36, z + .03))
            k.hop("#54585a", s * .5, .345, z, .05, .15, .08, vat=.012)
with k.chat("kim-loai"):
    for z in (-.66, .72):  # trục láp có chụp cao su
        k.ong("#6f7476", [(-.56, .32, z), (.56, .32, z)], .02, 7)
        for s in (1, -1):
            with k.tai(s * .54, .32, z, rz=-s * math.pi / 2):
                k.tru("#5f6466", 0, 0, 0, .06, .06, .03, 10)
    k.hop("#5d6163", 0, .47, -.02, .26, .26, .36, vat=.03).hop("#6b6f70", 0, .64, .08, .17, .14, .18, vat=.015)  # máy
    k.hop("#4a4d4f", 0, .345, .1, .3, .03, .9, vat=.01)  # tấm che gầm
    with k.chi("gan"):
        for i in range(5):
            k.hop("#7d8182", 0, .59 + i * .024, .08, .2, .008, .21, vat=.002)
        for s in (1, -1):
            with k.tai(s * .135, .46, .02, rz=-s * math.pi / 2):
                k.tien("#777b7c", [(0, .09), (.02, .085), (.028, .05), (.034, .045)], 10)
with k.chat("thep"):  # ống xả
    k.ong("#8a8f90", [(.09, .62, .18), (.15, .6, .28), (.19, .5, .1), (.19, .5, -.35), (.17, .54, -.55)], .017, 7)
    k.ong("#7b8081", [(.17, .55, -.52), (.17, .58, -.9)], [.048, .05], 10).ong("#33373a", [(.17, .58, -.89), (.17, .585, -.96)], .02, 8)
chan_bun(k, .15, .71, .42, .72, .4, -1.25, 1.3, .44)
chan_bun(k, .15, .71, .42, -.66, .4, -1.3, 1.2, .43)
with k.chat("nhua"):
    for s in (1, -1):  # sàn để chân có gân
        k.hop(DN, s * .38, .335, .03, .36, .03, .62, vat=.01)
        k.hop(DN, s * .25, .46, .02, .03, .24, .5, vat=.01)
        with k.chi("gan"):
            for i in range(7):
                que(k, "#2f3234", s * .38, .356, -.2 + i * .075, .3, .012, .02)
    k.hop(DN, 0, .66, .98, .34, .2, .1, vat=.03)  # mặt nạ
    k.hop(DN, 0, .6, -.98, .3, .1, .06, vat=.02)
with k.o("mau"), k.chat("son"):  # thân nhựa giữa và mũi
    vo(k, "#ffffff", [(-.05, .13, .66, .84), (.12, .17, .62, .95), (.36, .19, .62, .99), (.6, .2, .66, .93), (.85, .19, .68, .84), (1.03, .13, .7, .78)], 3.2, 20)
    for s in (1, -1):
        luoi(k, "#e8e4e0", lambda u, v: (s * (.185 + .05 * math.sin(v * math.pi)), .62 + .22 * v, .55 - .55 * u + .1 * v), 6, 4, hai=True)
    vo(k, "#ffffff", [(-1.02, .12, .68, .76), (-.85, .17, .66, .8), (-.6, .17, .66, .8)], 4, 14)
with k.chat("cao-su"):  # yên liền, eo thắt ở trước
    k.nan([((0, .9, .0), (.1, .065, .18), 0, "#1f1f21"), ((0, .885, -.22), (.135, .075, .24), 0, "#1f1f21"), ((0, .9, -.5), (.155, .085, .25), 0, "#1f1f21"), ((0, .93, -.7), (.14, .07, .12), 0, "#1f1f21")], luoi=.02, muot=5, giu=.5)
with k.chat("son"):  # giá chở đồ trước, sau và cản
    for z0, z1, y in ((.5, 1.12, .9), (-1.0, -.72, .87)):
        k.ong(KH, [(-.3, y, z0), (-.36, y, z0 + .05), (-.36, y, z1 - .05), (-.3, y, z1), (.3, y, z1), (.36, y, z1 - .05), (.36, y, z0 + .05), (.3, y, z0)], .013, 7)
        for x in (-.24, -.12, 0, .12, .24):
            if z0 < 0 or abs(x) > .2:
                k.ong(KH, [(x, y, z0), (x, y, z1)], .009, 6)
        for s in (1, -1):
            k.ong(KH, [(s * .3, y, (z0 + z1) / 2), (s * .14, .7, (z0 + z1) / 2)], .012, 6)
    k.ong(KH, [(-.36, .9, .92), (.36, .9, .92)], .009, 6)
    k.ong(KH, [(-.13, .4, .98), (-.2, .45, 1.18), (-.22, .68, 1.2), (-.16, .78, 1.1)], .016, 7).ong(KH, [(.13, .4, .98), (.2, .45, 1.18), (.22, .68, 1.2), (.16, .78, 1.1)], .016, 7)
    k.ong(KH, [(-.3, .56, 1.3), (-.22, .56, 1.35), (.22, .56, 1.35), (.3, .56, 1.3)], .02, 8).ong(KH, [(-.21, .57, 1.2), (-.21, .56, 1.35)], .013, 6).ong(KH, [(.21, .57, 1.2), (.21, .56, 1.35)], .013, 6)
    # ghi đông
    k.ong(KH, [(0, .9, .44), (0, 1.07, .37)], .02, 7).ong(KH, [(-.4, 1.13, .2), (-.24, 1.155, .3), (-.1, 1.09, .36), (.1, 1.09, .36), (.24, 1.155, .3), (.4, 1.13, .2)], .0125, 8)
    k.ong(KH, [(-.2, 1.14, .315), (.2, 1.14, .315)], .008, 6)
with k.chat("cao-su"):
    for s in (1, -1):
        k.ong(DN, [(s * .285, 1.149, .27), (s * .405, 1.13, .197)], .02, 8)
with k.chat("nhua"):
    k.hop(DN, 0, 1.115, .37, .15, .05, .09, rx=.5, vat=.015)
    for s in (1, -1):
        k.hop(DN, s * .25, 1.153, .292, .05, .045, .05, vat=.01)
with k.chat("thep"), k.chi("gan"):
    for s in (1, -1):
        k.ong("#9aa0a2", [(s * .26, 1.15, .31), (s * .32, 1.14, .315), (s * .4, 1.125, .262)], .006, 5)
with k.o("den"), k.chat("kinh"):
    k.hop("#cfd6d8", 0, 1.122, .345, .1, .012, .05, rx=.5, vat=.003)
for s in (1, -1):
    den_tron(k, s * .1, .69, 1.03, .05)
with k.o("den"), k.chat("kinh"):
    k.hop("#c8362a", 0, .72, -1.03, .16, .045, .02, vat=.006)
k.xong(ao=.6, dam=.6, tia=16)

# ===== ĐẢO NGỌC =====
k = Khoi("biet-thu")  # biệt thự hiện đại 14 x 9 m, mặt tiền +z
k.mau_san = {"tuong": "#e4dfd2"}
DEN_, BT = "#2f3334", "#dcd8cc"
with k.chat("gach-via"):
    k.hop("#b5afa2", 0, .16, 1, 17, .32, 14, vat=.02, chia=2)
with k.chat("be-tong"):
    k.hop("#a5a196", -2, .36, .2, 10.6, .12, 9, vat=.015, chia=2)
def o_lon(dat, ry, u0, u1, v0, v1, n, mo=None):  # vách kính khung nhôm đen
    with k.o("den"), k.chat("kinh"):
        tam(k, "#8fa3a3" if mo else "#d8cba8", *dat((u0 + u1) / 2, (v0 + v1) / 2, -.04), u1 - u0, v1 - v0, ry)
    with k.chat("son"):
        for i in range(n + 1):
            que(k, DEN_, *dat(u0 + .035 + (u1 - u0 - .07) * i / n, (v0 + v1) / 2, 0), .07, v1 - v0, .1, ry=ry)
        for v in (v0 + .035, v1 - .035):
            que(k, DEN_, *dat((u0 + u1) / 2, v, 0), u1 - u0, .07, .1, ry=ry)
W1 = [((-7, 4), (3, 4), [(.7, 6.2, .02, 2.75), (7.2, 9.2, .9, 2.75)]), ((3, 4), (3, -4), ()), ((3, -4), (-7, -4), [(1, 2.6, 1, 2.5), (6, 8, 1, 2.5)]), ((-7, -4), (-7, 4), [(1.5, 3.3, .9, 2.7), (5, 7, .9, 2.7)])]
W2 = [((-3, 2.9), (7, 2.9), [(.6, 5.4, .1, 2.6), (6.5, 9.2, .8, 2.6)]), ((7, 2.9), (7, -4.1), [(1.0, 5.6, .8, 2.6)]), ((7, -4.1), (-3, -4.1), [(1, 3, 1, 2.5), (6, 8, 1, 2.5)]), ((-3, -4.1), (-3, 2.9), [(4.6, 6.2, .1, 2.5)])]
for y, W_, cao in ((.4, W1, 3.3), (3.9, W2, 3.0)):
    for a, b, lo in W_:
        dat, ry = tuong(k, a, b, cao, .24, y, lo, "#ffffff", "vua-min", "tuong", oc=1.1)
        for u0, u1, v0, v1 in lo:
            o_lon(dat, ry, u0, u1, v0, v1, max(2, round((u1 - u0) / 1.15)), v0 > .5)
with k.chat("vua-min"):  # sàn mái đua
    k.hop(BT, -3.0, 3.83, .35, 8.6, .26, 9.0, vat=.02, chia=1.6).hop(BT, 2, 3.8, -.4, 10.5, .2, 7.6, vat=.02, chia=1.6)
    k.hop(BT, 2, 7.03, -.3, 11, .3, 8.4, vat=.02, chia=1.6)
with k.chat("gach-san"):
    k.hop("#a8907a", -5.1, 3.98, .3, 4.1, .04, 8.6, vat=.005)
with k.chat("go-tron"):  # khối gara và sảnh ốp nan gỗ đứng
    k.hop("#6d4e38", 5, 2, -1.4, 3.8, 3.3, 4.9, vat=.01, chia=1.2)
    for i in range(24):
        x = 3.12 + i * .163
        if not 4.0 < x < 5.3:
            que(k, "#8f6a4c", x, 2.05, 1.09, .1, 3.3, .07, lech=.15)
    for i in range(30):
        que(k, "#8f6a4c", 6.94, 2.05, -3.8 + i * .165, .07, 3.3, .1, lech=.15)
    k.hop("#5a3d2a", 4.65, 1.62, 1.06, 1.1, 2.4, .08, vat=.01)
    for i in range(6):
        que(k, "#6d4b34", 4.65, .68 + i * .38, 1.11, 1.02, .33, .02, lech=.12)
    for i in range(20):  # trần gỗ dưới mái đua
        que(k, "#8f6a4c", -3.1 + i * .54, 6.865, 3.35, .5, .03, .9, lech=.12)
with k.chat("son"):
    que(k, DEN_, 4.65, 1.62, 1.1, 1.24, 2.5, .02)
    que(k, "#c9ccca", 5.05, 1.6, 1.16, .03, .9, .04)
    k.hop(DEN_, 5, 3.1, 1.7, 2.6, .1, 1.3, vat=.01)  # mái che sảnh
    for x in (3.8, 6.2):
        k.hop(DEN_, x, 1.75, 2.25, .1, 2.7, .1, vat=.01)
    for x in (-6.9, 1.1):
        k.hop(BT, x, 2.05, 4.65, .22, 3.3, .22, vat=.02)
    k.hop("#b9bdb9", 4.6, 7.32, -2.6, 1.1, .5, .8, vat=.03).hop("#b9bdb9", 3.0, 7.32, -2.6, 1.1, .5, .8, vat=.03)
lan_can(k, (-7.15, 4.7), (.6, 4.7), 1.0, 3.96, "kinh")
lan_can(k, (-7.15, -3.9), (-7.15, 4.7), 1.0, 3.96, "kinh")
with k.chat("be-tong"):
    for i in range(3):
        k.hop("#a39d90", 4.65, .37 - .0 * i, 2.5 + i * 1.3, 1.7, .1, 1.0, vat=.015)
    for x, z, w, d in ((-4.4, 6.6, 5, 1.1), (1.9, 6.6, 3.2, 1.1)):  # bồn cây
        k.hop("#8f8b80", x, .52, z, w, .44, d, vat=.02, chia=1)
with k.chat("dat"):
    k.hop("#5a4636", -4.4, .72, 6.6, 4.8, .08, .9, vat=.01).hop("#5a4636", 1.9, .72, 6.6, 3.0, .08, .9, vat=.01)
with k.chat("la-xanh"):
    for x, w in ((-4.4, 4.6), (1.9, 2.8)):
        for i in range(int(w * 26)):
            p = (x + gz.uniform(-.5, .5) * w, .72, 6.6 + gz.uniform(-.38, .38))
            a = gz.uniform(0, TAU)
            k.la("#38552a", p, (math.cos(a), gz.uniform(1, 2.6), math.sin(a)), gz.uniform(.35, .75), .11, "#7c9a4c", .5)
with k.chi("xa"):
    k.hop("#4d6b36", -4.4, .92, 6.6, 4.8, .5, .95).hop("#4d6b36", 1.9, .92, 6.6, 3, .5, .95)
with k.o("den"), k.chat("nhua"):
    for x in (-2, 1, 4, 6.4):
        k.tru("#fff0cc", x, 6.84, 3.4, .1, .1, .03, 7)
    k.hop("#fff0cc", 3.75, 2.3, 1.18, .12, .34, .1, vat=.02)
k.xong(dam=.45, tia=8)

k = Khoi("be-boi")  # bể bơi 9 x 4,6 m: viền đá, thành ốp mosaic, thang inox, bậc xuống
with k.chat("gach-via"):
    for x, z, w, d in ((0, 2.8, 11, 1.0), (0, -2.8, 11, 1.0), (-4.9, 0, 1.2, 4.6), (4.9, 0, 1.2, 4.6)):
        k.hop("#b5ad9c", x, .1, z, w, .2, d, vat=.01, chia=1.2)
with k.chat("da"):  # đá viền từng viên, mép tròn
    for i in range(16):
        for s in (1, -1):
            k.hop("#cfc8b8", -4.5 + (i + .5) * .5625, .215, s * 2.42, .55, .05, .38, vat=.018, lech=.12)
    for i in range(8):
        for s in (1, -1):
            k.hop("#cfc8b8", s * 4.62, .215, -2.25 + (i + .5) * .5625, .38, .05, .55, vat=.018, lech=.12)
with k.chat("gach-bong"):
    for s in (1, -1):
        luoi(k, "#5f9aa8", lambda u, v: (s * (u - .5) * 9, v * .2, -s * 2.26), 6, 1)
        luoi(k, "#5f9aa8", lambda u, v: (-s * 4.46, v * .2, -s * (u - .5) * 4.6), 4, 1)
with k.o("den"), k.chat("nuoc"):  # mặt nước gợn, nông về phía bậc
    luoi(k, lambda u, v: mau(tron("#6fb3b8", "#3f8fa0", min(1, u * 1.5))) * (.95 + .07 * math.sin(u * 31 + math.sin(v * 9) * 2) * math.sin(v * 17 + u * 6)),
         lambda u, v: (-4.47 + u * 8.94, .12 + .008 * math.sin(u * 26 + v * 5) * math.sin(v * 14), 2.27 - v * 4.54), 26, 14)
with k.chat("thep"):
    for s in (1, -1):
        k.ong("#c9ced0", [(4.98, .2, 1.4 + s * .27), (4.98, .75, 1.4 + s * .27), (4.88, .95, 1.4 + s * .27), (4.6, .97, 1.4 + s * .27), (4.36, .82, 1.4 + s * .27), (4.33, .1, 1.4 + s * .27)], .022, 7)
        k.tien("#c9ced0", [(.2, .06), (.22, .05), (.225, .025)], 9, tam=(4.98, 1.4 + s * .27))
    k.hop("#c9ced0", 4.33, .15, 1.4, .08, .025, .5, vat=.006)
    k.hop("#8f979a", 0, .205, 3.05, .26, .012, .26, vat=.003)
with k.chat("vai"):
    k.hop("#dcd6c8", -5.0, .24, -2.95, .55, .07, .35, vat=.02).hop("#7fa3a8", -5.0, .31, -2.95, .5, .06, .32, vat=.02)  # khăn gấp
with k.chat("nhua"):
    k.vanh("#c4583a", 2.2, .16, -.9, .34, .09, canh=14, ngang=6)
    for i in range(6):
        a = i * TAU / 6
        with k.chi("gan"):
            k.vanh("#e6e0d2", 2.2 + math.sin(a) * .34, .16, -.9 + math.cos(a) * .34, .088, .008, rz=math.pi / 2, ry=a, canh=8, ngang=3)
k.xong(dam=.2, tia=8)

k = Khoi("ghe-tam-nang")  # hai ghế nằm có nệm và ô
k.mau_san = {"mau": "#c7a25a"}
for s in (1, -1):
    ghe_nam(k, s * .95, 0, 1.95, .75, .3, .72, "#8a6547", "#e6dfd0")
o_du(k, 0, -.5, 1.7, 2.15, 2.7, 8, "#8a6547")
with k.chat("be-tong"):
    k.tien("#98948a", [(0, .27), (.07, .27), (.09, .24), (.1, .05)], 12, tam=(0, -.5))
with k.chat("go-tron"):  # bàn con
    k.tru("#8a6547", 0, .42, .15, .24, .24, .035, 10)
    for i in range(3):
        a = i * TAU / 3
        k.ong("#8a6547", [(math.sin(a) * .2, 0, .15 + math.cos(a) * .2), (math.sin(a) * .1, .41, .15 + math.cos(a) * .1)], .015, 5)
with k.chat("men"):
    k.tien("#5b7d35", [(.44, .05), (.5, .085), (.57, .08), (.6, .05)], 8, tam=(.05, .15))
    k.ong("#c4583a", [(.05, .58, .15), (.09, .72, .17)], .006, 4)
k.xong(dam=.2, tia=6)

k = Khoi("nha-lang-nuoc")  # bungalow trên cọc, mái lá tròn, hiên gỗ, thang xuống nước
for x in (-3.2, 0, 3.2):
    for z in (-2.9, .5, 3.9):
        with k.chat("go-tron"):
            k.ong("#6d5a48", [(x, -2.7, z), (x, -.6, z), (x, 1.4, z)], [.19, .17, .16], 7, lech=.1)
            k.tien("#3d4234", [(-2.71, .2), (-1.5, .195), (-1.2, .17)], 9, tam=(x, z), dau=False)
with k.chat("go-tron"):
    for z in (-2.9, .5, 3.9):
        k.hop("#5f4c3b", 0, 1.33, z, 7.3, .2, .18, vat=.015)
    for i in range(26):
        que(k, "#94765a", 0, 1.53, -3.27 + i * .293, 7.4, .1, .275, lech=.2)
    LO = [(.5, 1.7, .75, 1.95), (2.0, 3.4, 0, 2.15), (3.7, 4.9, .75, 1.95)]
W_ = [((-2.7, 1.95), (2.7, 1.95), LO), ((2.7, 1.95), (2.7, -2.8), [(1.6, 3.1, .75, 1.95)]), ((2.7, -2.8), (-2.7, -2.8), ()), ((-2.7, -2.8), (-2.7, 1.95), [(1.6, 3.1, .75, 1.95)])]
for a, b, lo in W_:
    lo = [q if q[1] < 5.3 else (q[0], 5.2, *q[2:]) for q in lo]
    dat, ry = tuong(k, a, b, 2.5, .1, 1.58, lo, "#c9ad80", "tranh", oc=1)
    L_ = abs(a[0] - b[0]) + abs(a[1] - b[1])
    with k.chat("go-tron"):
        for u in np.linspace(0, L_, 5 if not lo else 2):
            que(k, "#6b4c36", *dat(u, 1.25, .03), .13, 2.5, .13, ry=ry)
        for v in (.06, 2.42):
            for u0, u1 in (((0, 2.0), (3.4, L_)) if lo is not LO and lo and v < 1 and lo[0][2] == .75 and len(lo) == 3 else ((0, L_),)):
                que(k, "#6b4c36", *dat((u0 + u1) / 2, v, .03), u1 - u0, .12, .1, ry=ry)
        for u0, u1, v0, v1 in lo:
            for u in (u0, u1):
                que(k, "#6b4c36", *dat(u, (v0 + v1) / 2, .03), .09, v1 - v0 + .1, .16, ry=ry)
            for v in ((v0, v1) if v0 else (v1,)):
                que(k, "#6b4c36", *dat((u0 + u1) / 2, v, .03), u1 - u0 + .1, .09, .16, ry=ry)
            if v0:
                que(k, "#6b4c36", *dat((u0 + u1) / 2, (v0 + v1) / 2, .0), .045, v1 - v0, .05, ry=ry)
    for u0, u1, v0, v1 in lo:
        with k.o("den"), k.chat("kinh"):
            tam(k, "#e6cf9c", *dat((u0 + u1) / 2, (v0 + v1) / 2, -.03), u1 - u0, v1 - v0, ry)
with k.chat("go-tron"):
    for s in (-1, 1):  # hai cánh cửa lùa có nan chớp
        for q in (1, -1):
            que(k, "#7a583e", s * .35 + q * .3, 2.65, 1.97, .07, 2.12, .06)
        for j in range(9):
            que(k, "#7a583e", s * .35, 1.72 + j * .235, 1.97, .54, .1 if j in (0, 8) else .035, .04)
    for s in (1, -1):  # lan can
        for y in (2.0, 2.5):
            k.ong("#7d644a", [(s * 3.6, y, 4.1), (s * 3.6, y, -3.1)], .04, 5)
        k.ong("#7d644a", [(s * 3.6, 2.5, 4.1), (s * 1.0, 2.5, 4.1)], .04, 5).ong("#7d644a", [(s * 3.6, 2.0, 4.1), (s * 1.0, 2.0, 4.1)], .03, 5)
        for x, z in [(s * 3.6, 4.1 - i * 1.44) for i in range(6)] + [(s * 2.3, 4.1), (s * 1.0, 4.1)]:
            k.hop("#6b4c36", x, 2.06, z, .09, 1.0, .09, vat=.01)
        k.ong("#6d5a48", [(s * 3.2, 1.5, 3.9), (s * 3.2, 4.4, 3.2)], .085, 6)
        k.hop("#6b4c36", s * .5, .4, 4.2, .07, 2.5, .12, rx=-.06, vat=.01)
    for i in range(8):
        que(k, "#94765a", 0, 1.35 - i * .3, 4.2 + i * .018, .95, .05, .16, lech=.2)
mai_la_tron(k, [(3.68, 4.62), (4.18, 3.85), (4.68, 3.1), (5.18, 2.4), (5.68, 1.72), (6.18, 1.06), (6.62, .42), (6.78, .06)], (0, -.2))
with k.chat("tranh"):
    k.tien("#7a6748", [(6.5, .5), (6.62, .46), (6.7, .3), (6.86, .22), (6.9, .06)], 12, tam=(0, -.2))
with k.o("den"), k.chat("nhua"):
    for s in (1, -1):
        k.tien("#ffe0a0", [(3.0, .08), (3.06, .12), (3.26, .12), (3.32, .07)], 8, tam=(s * 1.1, 2.3))
k.xong(dam=.5, tia=8)

k = Khoi("cong-chao")  # cổng chào Đảo Ngọc: hai trụ đá, vỏ sò điệp, dải sóng và viên ngọc
with k.chat("da"):
    for s in (1, -1):
        for y, h, w in ((0, .3, 2.55), (.3, .22, 2.2)):
            k.hop("#a39d90", s * 6.5, y + h / 2, 0, w, h, w, vat=.03, chia=.8)
with k.chat("vua-min"):
    for s in (1, -1):
        k.tien("#ddd2bd", [(.5, 1.0), (.62, 1.02), (.75, .84), (.9, .8), (3.6, .77), (6.5, .68), (6.6, .78), (6.72, .78), (6.8, .7), (6.95, .92), (7.15, 1.0), (7.3, 1.0), (7.34, .9)], 12, tam=(s * 6.5, 0))
        for i in range(14):  # rãnh gờ thân trụ
            a = i * TAU / 14
            k.ong("#d4c8b0", [(s * 6.5 + math.sin(a) * .79, .95, math.cos(a) * .79), (s * 6.5 + math.sin(a) * .69, 6.45, math.cos(a) * .69)], .055, 4)
def vo_so(x, y, z, R, ngua, c1, c2):  # vỏ điệp: gờ toả từ bản lề, vân tăng trưởng, mép lượn
    n, m, g = 44, 9, 11
    def f(u, v, e=0.0):
        a = -1.32 + u * 2.64
        go = .5 + .5 * math.cos((u * g) * TAU)
        r = R * (.05 + .95 * v) * (1 - .16 * (a / 1.32) ** 2) * (1 + .035 * go * v)
        s_ = math.sin(v * math.pi * .55) * R * .34 * (1 - .45 * (a / 1.32) ** 2) + .045 * R * go * v
        return x + math.sin(a) * r, y + math.cos(a) * r - .02, z + s_ + ngua * v + e
    c = lambda u, v: mau(tron(c1, c2, .5 + .5 * math.sin(v * 13))) * (.78 + .22 * (.5 + .5 * math.cos(u * g * TAU)))
    luoi(k, c, f, n, m)
    luoi(k, lambda u, v: mau("#e6d2c4") * (.75 + .25 * v), lambda u, v: f(1 - u, v, -.07), n, m)
    for s in (1, -1):
        k.hop(c1, x + s * R * .13, y + .02, z + .02, R * .26, R * .16, .1, rz=s * -.2, vat=.03)
with k.chat("men"):
    for s in (1, -1):
        vo_so(s * 6.5, 7.35, -.15, 1.85, -.1, "#d9a68c", "#eccdb8")
        with k.tai(0, 0, 0, ry=math.pi):
            vo_so(s * 6.5, 7.35, -.15, 1.8, -.1, "#d9a68c", "#eccdb8")
    # dải sóng: ba ống xoắn nhẹ
    for q, (c, r) in enumerate((("#2f7f8c", .2), ("#4fa0a6", .15), ("#8fc4c0", .11))):
        k.ong(c, [(x, 7.2 + 1.75 * math.cos(x / 5.9 * math.pi / 2) ** .8 + .22 * math.sin(x * 1.5 + q * 2.1) if abs(x) < 5.9 else 7.2, .24 * math.cos(x * 1.5 + q * 2.1)) for x in np.linspace(-5.9, 5.9, 27)], r, 7)
    vo_so(0, 8.75, -.65, 1.75, -.15, "#d9a68c", "#f0d8c6")
    with k.tai(0, 0, 0, ry=math.pi):
        vo_so(0, 8.75, .35, 1.75, .1, "#d9a68c", "#f0d8c6")
with k.o("den"), k.chat("men"):
    k.cau("#f4ece4", 0, 10.35 - .35, .55 - .35, .98, muc=3)
with k.chat("kim-loai"):
    for s in (1, -1):
        k.ong("#5f686a", [(s * 1.3, 8.4, -.3), (s * .5, 8.95, -.3)], .07, 5)
k.xong(dam=.3, tia=6)

k = Khoi("xe-dien")  # xe điện chở khách hai hàng ghế, mui bạt; chừa hốc bánh trước sau (|x| > .5, y < .76)
k.mau_san = {"mau": "#3b6e5c"}
DN, KH, NHOM = "#1c1e20", "#2b2e30", "#b4b8b8"
with k.chat("son"):  # sắt xi
    for s in (1, -1):
        k.hop(KH, s * .34, .41, -.05, .07, .1, 3.0, vat=.008)
    for z in (-1.4, -.6, .55, 1.35):
        k.hop(KH, 0, .41, z, .66, .07, .07, vat=.006)
with k.chat("kim-loai"):
    for z in (-1.0, 1.0):
        k.ong("#5f6466", [(-.6, .37, z), (.6, .37, z)], .03, 8)
    k.hop("#54585a", 0, .4, -1.0, .24, .2, .26, vat=.04)
with k.chat("cao-su"):  # sàn trải cao su có gân
    k.hop(DN, 0, .475, .1, 1.42, .03, 1.18, vat=.006)
    with k.chi("gan"):
        for i in range(16):
            que(k, "#2c2f31", 0, .493, -.42 + i * .068, 1.3, .008, .02)
with k.o("mau"), k.chat("son"):
    for s in (1, -1):  # bậc cửa bo tròn
        k.hop("#ffffff", s * .73, .42, .05, .07, .15, 1.16, vat=.025)
    vo(k, "#ffffff", [(.66, .47, .42, .84), (1.0, .47, .4, .84), (1.4, .47, .4, .8), (1.58, .43, .44, .72)], 5, 20)
    # mũi xe: ca pô dốc, vồng, gáy ôm bảng táp lô
    vo(k, "#ffffff", [(.86, .72, .8, 1.0), (.92, .74, .77, 1.04), (1.1, .74, .75, 1.02), (1.32, .72, .68, .95), (1.5, .66, .56, .85), (1.6, .56, .52, .74), (1.63, .44, .54, .68)], 4.5, 28)
    # hông và thùng máy dưới ghế sau, bục ghế trước
    k.hop("#ffffff", 0, .81, -1.09, 1.5, .1, .94, vat=.03)
    k.hop("#ffffff", 0, .62, -1.1, .96, .34, .86, vat=.02).hop("#ffffff", 0, .8, -1.56, 1.4, .14, .06, vat=.02)
    k.hop("#ffffff", 0, .66, .09, 1.34, .34, .52, vat=.03)
chan_bun(k, .46, .765, .37, -1.0, .43, -1.45, 1.45)
chan_bun(k, .46, .765, .37, 1.0, .43, -1.4, 1.25)
with k.chat("nhua"):
    for s in (1, -1):  # lòng hốc bánh
        for z in (-1.0, 1.0):
            k.hop(DN, s * .475, .58, z, .02, .36, .74, vat=.005)
    k.hop(DN, 0, .47, 1.59, 1.1, .1, .1, vat=.035).hop(DN, 0, .47, -1.58, 1.3, .1, .09, vat=.03)
    k.hop(DN, 0, 1.03, .88, 1.36, .07, .2, vat=.025)  # táp lô
    k.hop("#33373a", -.36, 1.09, .87, .2, .06, .1, rx=.5, vat=.015)
    with k.chi("gan"):
        for i in range(4):
            que(k, DN, 0, .56 + i * .028, 1.62 - abs(i - 1) * .004, .46, .012, .03)
        k.hop(DN, 0, .66, .356, 1.0, .2, .012, vat=.004)
with k.chat("son"):  # ghế nệm bọc da may múi
    for z in (-1.0, .1):
        for i in range(4):
            x = -.4875 + i * .325
            k.hop("#c9b896", x, .925, z + .01, .322, .15, .56, vat=.035).hop("#c9b896", x, 1.25, z - .3, .322, .5, .1, rx=-.12, vat=.035)
        k.hop("#5a4a3a", 0, .855, z, 1.3, .03, .56, vat=.01).hop("#5a4a3a", 0, 1.25, z - .345, 1.28, .5, .03, rx=-.12, vat=.01)
with k.chat("thep"):
    for z in (-1.0, .1):  # khung và tay vịn ghế
        for s in (1, -1):
            k.ong(NHOM, [(s * .67, .86, z + .24), (s * .68, 1.07, z + .22), (s * .68, 1.11, z + .16), (s * .67, 1.12, z - .3)], .013, 7)
        k.ong(NHOM, [(-.6, 1.47, z - .35), (-.56, 1.53, z - .365), (.56, 1.53, z - .365), (.6, 1.47, z - .35)], .013, 7)
    for s in (1, -1):  # cột mui
        k.ong(NHOM, [(s * .69, .98, 1.02), (s * .72, 1.94, .82)], .017, 8)
        k.ong(NHOM, [(s * .7, .5, -.36), (s * .72, .9, -.36), (s * .73, 1.94, -.34)], .017, 8)
        k.ong(NHOM, [(s * .69, .84, -1.45), (s * .72, 1.94, -1.36)], .017, 8)
        k.ong(NHOM, [(s * .76, 1.95, 1.28), (s * .76, 1.95, -1.48)], .016, 8)
    for z in (1.28, .82, .1, -.34, -.9, -1.48):
        k.ong(NHOM, [(-.76, 1.95, z), (-.4, 1.985, z), (.4, 1.985, z), (.76, 1.95, z)], .012, 7)
with k.o("mau"), k.chat("vai"):  # mui bạt căng qua khung, trùng nhẹ giữa các thanh, diềm rủ
    cao_mui = lambda x, z: 2.045 - .06 * (abs(x) / .85) ** 3 - .012 * abs(math.sin((z + 1.6) * math.pi / .55))
    luoi(k, "#ffffff", lambda u, v: ((u - .5) * 1.68, cao_mui((u - .5) * 1.68, 1.4 - v * 3.0), 1.4 - v * 3.0), 10, 22, hai=True)
    for q, (ax, az, bx, bz) in enumerate(((-.84, 1.4, .84, 1.4), (.84, 1.4, .84, -1.6), (.84, -1.6, -.84, -1.6), (-.84, -1.6, -.84, 1.4))):
        n = 8 if q % 2 == 0 else 14
        def diem(u, v):
            x, z = ax + (bx - ax) * u, az + (bz - az) * u
            return x * 1.006, cao_mui(x, z) - (1 - v) * (.075 + .03 * abs(math.sin(u * n * math.pi))), z
        luoi(k, "#e9e6e0", diem, n * 4, 1, hai=True)
with k.chat("kinh"):
    luoi(k, "#5f7075", lambda u, v: ((u - .5) * 1.33, 1.1 + v * .78, 1.0 - v * .165 + .03 * math.sin(u * math.pi)), 6, 1, hai=True)
with k.chat("cao-su"):
    k.ong(DN, [(-.68, 1.08, 1.0), (.68, 1.08, 1.0)], .014, 6).ong(DN, [(-.7, 1.89, .835), (.7, 1.89, .835)], .012, 6)
    with k.tai(-.36, 1.2, .74, rx=.95):
        k.vanh(DN, 0, 0, 0, .175, .014, canh=20, ngang=7)
with k.chat("nhua"):
    with k.tai(-.36, 1.2, .74, rx=.95):
        k.tru(KH, 0, -.02, 0, .045, .05, .04, 10)
        for a in (0, 2.1, -2.1):
            k.hop(KH, .09 * math.sin(a), -.01, .09 * math.cos(a), .03, .014, .17, ry=a, vat=.004)
        k.ong(KH, [(0, 0, 0), (0, -.32, 0)], .022, 7)
    for x in (-.42, -.27):
        k.hop(KH, x, .55, .7, .07, .1, .02, rx=-.6, vat=.004)
    for s in (1, -1):
        k.ong(KH, [(s * .7, 1.3, .955), (s * .76, 1.34, .97)], .01, 6)
        k.hop(KH, s * .775, 1.4, .965, .12, .17, .035, vat=.015)
with k.chat("thep"):
    for s in (1, -1):
        k.hop("#aab2b5", s * .775, 1.4, .945, .1, .148, .006, vat=.002)
for s in (1, -1):
    den_tron(k, s * .42, .745, 1.585, .075, ry=s * .12)
with k.o("den"), k.chat("kinh"):
    for s in (1, -1):
        k.hop("#c8362a", s * .58, .8, -1.592, .14, .06, .014, vat=.005)
        k.hop("#d98a2a", s * .47, .8, -1.592, .06, .06, .014, vat=.005)
bien_so_xe(k, .58, -1.545, sau=True, w=.36, h=.1)
k.xong(ao=.7, dam=.6, tia=16)
xuat("vung-moi", 2)
