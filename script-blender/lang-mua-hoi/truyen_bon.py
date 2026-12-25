"""Đồ của cốt truyện phần bốn: mảnh sao rơi, chậu đa con, cây đa phát sáng của Chú Cuội trên Mặt Trăng.

Chạy: python3 truyen_bon.py  (hoặc blender -b -P truyen_bon.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *
import cay_that
from cay_that import *

don_canh()
mac_dinh(nau="vo-cay", xam="da", trang="la-xanh", xanh_la="la-xanh")
VANG, SANG, DAT, GOM = "#ffcf3a", "#fff2a8", "#4a3a2c", "#a86a4a"


def ngoi_sao(k, mau, y, r, day, canh=5):
    """Ngôi sao dày hai mặt vát, đứng thẳng, tâm ở độ cao y."""
    V, F = [(0, y, day), (0, y, -day)], []
    for i in range(canh * 2):
        a, q = i * TAU / (canh * 2), r if i % 2 == 0 else r * .46
        V.append((math.sin(a) * q, y + math.cos(a) * q, 0))
    n = canh * 2
    for i in range(n):
        F += [[0, 2 + (i + 1) % n, 2 + i], [1, 2 + i, 2 + (i + 1) % n]]
    k.them(V, F, mau)


k = Khoi("manh-sao")  # mảnh sao rơi cao 1,1 m, sáng cả ngày lẫn đêm
with k.o("sang"):
    ngoi_sao(k, VANG, .55, .55, .2)
    ngoi_sao(k, SANG, .55, .34, .25)
nhe_xong(k, dam=.8, tia=16)

k = bat_dau("chau-da")  # chậu đa con kiểu cây cảnh
with k.chat("dat-nung"):
    k.tien(GOM, [(0, .01), (.001, .19), (.02, .2), (.05, .205), (.27, .285), (.28, .31), (.30, .325), (.35, .325), (.36, .315), (.355, .285), (.31, .275)], 20, dau=False)
with k.chat("dat"):
    k.tien(DAT, [(.33, .30), (.342, .18), (.345, .01)], 14)
    with k.chi("xa"):
        k.tien(DAT, [(.335, .31), (.342, .01)], 10)
for i in range(6):  # sỏi và rêu mặt chậu
    a = i * 2.4
    qua(k, (math.cos(a) * .2, .342, math.sin(a) * .2), (.035, .018, .028), ("#8f8a7c", "#6d7a48")[i % 2], "da")
# thân đa vặn, rễ phụ chống xuống đất, tán xoè thành tầng
DANG = [((.02, .84, 0), (.20, .135, .19)), ((.17, .69, .07), (.16, .09, .15)), ((-.17, .72, -.05), (.16, .09, .16)), ((.0, .67, -.17), (.15, .08, .14)), ((-.04, .66, .18), (.14, .08, .13))]
cay(k, [(0, .30, 0), (.045, .40, .015), (-.02, .50, .01), (.01, .58, 0)], [.05, .042, .036, .03], DANG, NHO, 1400, .13, VO_XAM, re=5, xoe=.9, ho=.55, nhanh=4, chum=6, muc=2)
for i in range(8):
    a = i * 2.39996
    d = np.array([math.cos(a), 0, math.sin(a)])
    ong(k, VO_XAM, [d * .02 + UP * .46, d * .06 + UP * .38, d * .10 + UP * .325], [.012, .009, .014], 5, 3, xa=False)
xong(k, ao=.25, xa=460)

k = bat_dau("cay-da-trang")  # cây đa Mặt Trăng cao chừng 11 m, lá phát sáng, rễ phụ thả xuống
g_ = cay_that.g
DANG = [((0, 8.8, 0), (2.6, 1.4, 2.5))]
for i in range(7):
    a, l = i * TAU / 7 + .2, 3.5 + .5 * (i % 2)
    DANG.append(((math.cos(a) * l, 7.0 + .55 * (i % 3), math.sin(a) * l), (1.95, 1.05, 1.95)))
LA_TRANG = ("la-2", 3, "#4f9a6c")  # bảng lá nhỏ, bản xa màu ngọc
P = ong(k, "#7c7468", [(0, -.6, 0), (.15, 1.2, 0), (-.12, 3.0, .1), (.05, 4.6, 0), (0, 7.8, 0)], [1.15, .92, .8, .6, .15], 16, 14, "#948c7e", song=goc_re(7, 1.0, .08, .08), nut=.05)
re_noi(k, .95, 2.2, 9, "#6e665a", 1.6)
for i, (t_, R) in enumerate(DANG):
    t_, R = np.array(t_), np.array(R)
    ngon = tan(k, t_, R, LA_TRANG, 100 if i else 150, 1.15, ("#a8e8d8", "#e0fff4"), (0, 6, 0), 8, -.4, 1.6, muc=3 if i == 0 else 2)
    with k.o("sang"):  # các chùm phát sáng lẫn trong tán lá thường
        tan(k, t_ + UP * .12, R * 1.03, LA_TRANG, 26, .8, ("#8ee8dc", "#e0fff4"), (0, 6, 0), 6, -.2, 1.6, xa=False)
        for e in ngon[::3]:
            mui(k, e + dv(e - t_) * .5, .42, "#4fd8a4", "#a8ffd8", 2)
    if i:
        q = P[7 + i % 3]
        Q = ong(k, "#7c7468", [q, q * .5 + t_ * .5 + UP * (.55 - .5 * (i % 2)), t_ - UP * .25], [.40, .27, .10], 8, 6, "#948c7e", nut=.06)
        for m, e in enumerate(ngon[:5]):
            ong(k, "#8a8274", [Q[3 + m % 3], (Q[3 + m % 3] + e) / 2 - UP * .1, e], [.10, .06, .02], 5, 3, xa=False)
        for j in range(4):  # rễ phụ: có rễ chạm đất đã thành trụ, có rễ còn lơ lửng
            q = Q[2 + j % 4]
            p, cham = q + np.array([g_.uniform(-.25, .25), 0, g_.uniform(-.25, .25)]), j < 2
            ong(k, "#80786a", [q, p * (1, .55, 1), (p[0] * 1.04, -.15 if cham else p[1] * .3, p[2] * 1.04)], [.05, .05, .11 if j == 0 else .05 if cham else .01], 6, 5, xa=j == 0)
with k.o("sang"):
    for i in range(20):  # đốm sáng treo trên cành, mỗi đốm một dây tơ
        a, r = g_.random() * TAU, 1.8 + g_.random() * 3
        p = np.array([math.cos(a) * r, 5.1 + g_.random() * 1.1, math.sin(a) * r])
        qua(k, p, .085, VANG, "nhua")
        ong(k, "#c8f0dc", [p, p + UP * (6.9 - p[1])], .008, 3, 1, chat="son", xa=False)
xong(k, ao=1.5, xa=1100)

xuat("truyen-bon", cach=5)
