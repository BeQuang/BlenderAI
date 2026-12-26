"""Đồ cho cốt truyện và khu vui chơi: trống đồng, bia đá, rạp xiếc, vòng quay, đu quay, khinh khí cầu, xe cứu thương, cá heo...

Chạy: python3 vui_choi.py  (hoặc blender -b -P vui_choi.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *
from xe_co_khuon import hai_mat, hoan
from xe_that import *
from pho_that import chu
from giam_tai import giam

CROM = "#c9d2d8"

don_canh()
mac_dinh(nau="go-tron", xam="kim-loai", trang="kim-loai")
DONG, DONG2, GO = "#b8863a", "#7f6a33", "#8a4a26"

# ----- Cốt truyện -----
k = Khoi("trong-dong")  # trống đồng Đông Sơn trên giá gỗ
XANH_DONG, SANG = "#4f6552", "#c79a50"
with k.tai(0, 1.02, 0, rx=.5), k.chat("dong"):
    than_ = [(-.62, .52), (-.585, .525), (-.55, .50), (-.38, .44), (-.18, .405), (.02, .405), (.10, .43), (.16, .52), (.26, .605), (.38, .635), (.46, .625), (.495, .655), (.53, .66), (.54, .65)]
    k.tien(np.array([tron("#7d6636", XANH_DONG, .75 if i in (0, 2, 6, 7, 11) else .25) for i in range(len(than_))]), than_, 32, dau=False)
    k.tien("#8a6d38", [(.538, .652), (.541, .5), (.542, .25), (.542, .001)], 32, dau=False)
    k.tien("#3d3a28", [(-.60, .001), (-.60, .50)], 16, dau=False)
    for y, r in ((.44, .634), (.33, .632), (.20, .568), (-.10, .408), (-.30, .425), (-.50, .478)):
        k.vanh("#8f7440", 0, y, 0, r, .006, canh=32, ngang=3)
    for r in (.635, .60, .515, .50, .385, .37, .275, .262):  # các vòng gờ trên mặt
        k.vanh("#a07f42", 0, .543, 0, r, .0045, canh=36, ngang=3)

    def noi(P, c=SANG, y=.546):  # hoa văn nổi: đa giác (dọc vòng, ra ngoài)
        P = np.array(P)
        if ((P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]).sum()) < 0:
            P = P[::-1]
        k.them([(p[0], y, -p[1]) for p in P], [list(range(len(P)))], c)
    with k.chi("gan"):
        for i in range(14):  # ngôi sao 14 cánh, hoạ tiết lông công giữa các cánh
            a = i * TAU / 14
            with k.tai(ry=a):
                noi([(-.030, .06), (.030, .06), (0, .245)])
                noi([(-.004, .17), (.004, .17), (0, .10)], "#5a5a3c", .5475)
            with k.tai(ry=a + TAU / 28):
                for q in (.17, .20, .23):
                    noi([(-(q - .10) * .28, q + .012), (0, q - .012), ((q - .10) * .28, q + .012), (0, q)])
        noi([(math.cos(a) * .072, math.sin(a) * .072) for a in np.linspace(0, TAU, 20, endpoint=False)], SANG, .5465)
        for i in range(18):  # chim Lạc mỏ dài, đuôi xoè, bay ngược chiều kim đồng hồ
            with k.tai(ry=i * TAU / 18):
                noi([(-.090, .462), (-.045, .455), (-.030, .468), (-.040, .478), (-.052, .474)]), noi([(-.045, .455), (.03, .435), (.045, .443), (-.02, .468)])
                noi([(-.012, .458), (.030, .492), (.042, .488), (.015, .447)]), noi([(-.005, .448), (.020, .412), (.034, .412), (.018, .441)]), noi([(.03, .436), (.075, .420), (.078, .446), (.04, .444)])
        for i in range(12):  # người hoá trang lông chim cầm giáo, nhà sàn xen kẽ
            with k.tai(ry=i * TAU / 12 + .1):
                if i % 6 == 0:
                    noi([(-.05, .335), (0, .362), (.05, .335), (.035, .332), (0, .345), (-.035, .332)]), noi([(-.03, .29), (-.024, .29), (-.024, .335), (-.03, .335)]), noi([(.024, .29), (.03, .29), (.03, .335), (.024, .335)]), noi([(-.035, .305), (.035, .305), (.035, .311), (-.035, .311)])
                else:
                    noi([(-.012, .285), (-.004, .285), (.004, .318), (-.008, .345), (-.016, .32)]), noi([(.006, .285), (.014, .285), (.006, .32), (-.004, .318)]), noi([(-.016, .342), (.004, .338), (.022, .366), (-.004, .362)]), noi([(-.034, .29), (-.030, .29), (-.026, .362), (-.030, .362)]), noi([(-.014, .33), (-.032, .322), (-.030, .328), (-.012, .337)])
        for i in range(72):  # vành răng cưa
            with k.tai(ry=i * TAU / 72):
                noi([(-.022, .528), (.022, .528), (0, .548)]), noi([(-.024, .592), (0, .572), (.024, .592)])
    for q in range(4):  # quai kép bện thừng
        a = math.pi / 4 + q * math.pi / 2 + (.25 if q % 2 else -.25)
        for e in (-.05, .05):
            k.ong("#7d6636", [(math.cos(a + e) * r, y, math.sin(a + e) * r) for y, r in ((.17, .53), (.10, .57), (-.02, .53), (-.09, .41))], .014, 6)
with k.chat("go-tron", huong="y"):
    for s in (1, -1):
        k.hop("#6b3d26", s * .76, .60, 0, .09, 1.10, .12, vat=.012)
        with k.tai(s * .76, 1.17, 0, rz=math.pi / 2):
            k.tien("#6b3d26", [(-.05, .10), (.05, .10)], 12)
with k.chat("go-tron", huong="z"):
    for s in (1, -1):
        k.hop("#5f3621", s * .76, .06, 0, .13, .12, 1.0, vat=.02).hop("#5f3621", s * .76, .16, 0, .11, .08, .5, vat=.02)
with k.chat("go-tron", huong="x"):
    k.hop("#6b3d26", 0, .22, 0, 1.5, .08, .07, vat=.01)
    for s in (1, -1):
        k.ong("#6b3d26", [(s * .78, 1.0, 0), (s * .50, .98, 0)], .035, 8)
k.xong(dam=.5, tia=10)

k = Khoi("bia-da")  # trụ đá chạm hoa văn rêu phong, ô `den` phát sáng khi tối
with k.chat("da", co=.7):
    k.hop("#8d897c", 0, .10, 0, 1.5, .22, 1.1, vat=.03, chia=.3).hop("#97927f", 0, .28, 0, 1.24, .16, .84, vat=.03, chia=.3)
    k.hop("#a39e8e", 0, 1.36, 0, .92, 2.02, .50, vat=.035, chia=.25)
    k.hop("#8d897c", 0, 2.42, 0, 1.06, .12, .64, vat=.02).hop("#97927f", 0, 2.54, 0, 1.15, .13, .72, vat=.05).hop("#8d897c", 0, 2.63, 0, .8, .08, .46, vat=.035)
    for s in (1, -1):  # khung chạm nổi quanh lòng bia
        for y in (.45, 2.28):
            k.hop("#b0ab9a", 0, y, s * .258, .82, .055, .03, vat=.01)
        for x in (-.40, .40):
            k.hop("#b0ab9a", x, 1.36, s * .258, .055, 1.82, .03, vat=.01)
        for i in range(8):  # cánh sen bệ
            k.cau("#a09b8a", -.52 + i * .149, .36, s * .39, .07, .07, .035, 1)
for s in (1, -1):
    with k.o("den"), k.chat("ngoc"):
        for r, w in ((.27, .012), (.20, .008), (.085, .010)):
            k.vanh("#d9a94c", 0, 1.68, s * .254, r, w, rx=math.pi / 2, canh=28, ngang=4)
        for i in range(12):
            a = i * TAU / 12
            k.ong("#d9a94c", [(math.cos(a) * .10, 1.68 + math.sin(a) * .10, s * .254), (math.cos(a) * .185, 1.68 + math.sin(a) * .185, s * .254)], [.013, .003], 4)
        for i in range(5):  # hàng chữ khắc
            for j in range(4):
                x, y = -.24 + j * .16, 1.22 - i * .15
                k.hop("#d9a94c", x, y, s * .254, .010, .085, .010, vat=.002).hop("#d9a94c", x, y + .025, s * .254, .075, .010, .010, vat=.002).hop("#d9a94c", x + (.018 if (i + j) % 2 else -.018), y - .025, s * .254, .05, .010, .010, vat=.002)
with k.chat("long"):  # rêu bám
    k.nan([((.42, 2.61, .2), (.16, .04, .13), 0, "#5b6b38"), ((.30, 2.66, .1), (.13, .03, .10), 0, "#5b6b38"), ((-.55, .37, .34), (.16, .03, .10), 0, "#5b6b38"), ((-.66, .215, .42), (.12, .03, .13), 0, "#5b6b38")], .035, 2, .4)
k.xong(dam=.6, tia=10)

k = Khoi("binh-dau")  # can dầu bằng sắt dập
with k.chat("kim-loai"):
    k.hop("#a5332a", 0, .295, 0, .42, .56, .24, vat=.035)
    for s in (1, -1):  # gân dập chữ X
        for g in (.78, -.78):
            k.hop("#a5332a", 0, .30, s * .121, .50, .022, .012, rz=g, vat=.005)
    k.hop("#8f2a22", 0, .30, 0, .435, .02, .25, vat=.006)
    for z in (-.055, 0, .055):
        k.ong("#8f2a22", [(-.13, .57, z), (-.12, .655, z), (.06, .655, z), (.07, .57, z)], .011, 6)
    k.ong("#3a3d3f", [(.15, .56, 0), (.165, .62, 0)], .034, 9).ong("#b08a35", [(.165, .62, 0), (.20, .66, 0), (.27, .74, 0)], [.024, .020, .015], 8)
with k.chat("son"):
    for s in (1, -1):
        k.hop("#e6dcc0", 0, .30, s * .129, .15, .13, .006, vat=.002)
chu(k, "DẦU", 0, .30, .134, .06, "#3a2a20", o="goc", chat="son")
k.xong(dam=.4, tia=6)

k = Khoi("rap-xiec")  # rạp bạt sọc đỏ kem, đường kính 18 m, cửa vào phía +z
n, VC = 24, ("#a8322c", "#e8dcc2")
def P(q, r, y):
    return (math.cos(q) * r, y, math.sin(q) * r)
def bat(diem, i, dao=False):
    """Một múi bạt theo các mốc (bán kính, cao), chùng giữa hai dây."""
    a, m = i * TAU / n, 5
    V = [P(a + TAU / n * u / (m - 1), r - .10 * math.sin(math.pi * u / (m - 1)) * tr, y - .14 * math.sin(math.pi * u / (m - 1)) * tr) for r, y, tr in diem for u in range(m)]
    F = [[m * j + u, m * j + m + u, m * j + m + u + 1, m * j + u + 1] for j in range(len(diem) - 1) for u in range(m - 1)]
    k.them(V, F, VC[i % 2]).them([(x * .998, y - .015, z * .998) for x, y, z in V], [f[::-1] for f in F], mau(VC[i % 2]) * .5)
with k.chat("vai"):
    for i in range(n):
        if i not in (5, 6):
            bat([(9.0, 0, .0), (9.02, 1.8, .4), (9.1, 3.55, .2)], i)
        bat([(9.5, 3.5, 0), (8.2, 4.05, 1), (6.8, 4.75, 1), (5.4, 5.6, .3), (4.0, 6.75, 1), (2.4, 8.1, .8), (.95, 9.3, .4), (.45, 9.75, 0)], i)
        a = i * TAU / n
        V = [P(a + TAU / n * u / 6, 9.5 + .01, y) for u in range(7) for y in (3.52, 3.52 - .30 - .28 * math.sin(math.pi * u / 6))]  # diềm võng
        F = [[2 * u, 2 * u + 2, 2 * u + 3, 2 * u + 1] for u in range(6)]
        k.them(V, [f[::-1] for f in F], VC[1 - i % 2]).them(V, F, mau(VC[1 - i % 2]) * .6)
    for s in (1, -1):  # rèm cửa vén
        for j in range(4):
            k.ong("#7d2430", [(s * (.35 + j * .32), 3.5, 9.15), (s * (.9 + j * .17), 2.0, 9.15), (s * (1.75 + j * .05), 1.25, 9.15), (s * (1.75 + j * .06), .05, 9.15)], [.20, .13, .06, .13], 7, det=.6)
    V = [(0, 12.3 - t * .02 - s * .8 * (1 - t * .45), 0) if t == 0 else (t * 1.9, 11.88 + (0.42 if s == 0 else -.42) * (1 - t), .16 * math.sin(t * 6)) for t in np.linspace(0, 1, 7) for s in (0, 1)]
    F = [[2 * u, 2 * u + 1, 2 * u + 3, 2 * u + 2] for u in range(6)]
    k.them(V[:-1], F[:-1] + [[10, 11, 12]], "#c99a35").them(V[:-1], [f[::-1] for f in F[:-1]] + [[12, 11, 10]], "#c99a35")
with k.chat("go-tron"):
    k.ong("#7a5a3c", [(0, 0, 0), (0, 9.8, 0)], .14, 9)
    for i in range(n):  # cọc và dây chằng
        a = i * TAU / n
        if i not in (6,):
            k.ong("#7a5a3c", [P(a, 9.68, 0), P(a, 9.60, .42)], .035, 5)
with k.chat("kim-loai"):
    k.ong("#8b9194", [(0, 9.7, 0), (0, 12.38, 0)], [.07, .035], 8).cau("#c99a35", 0, 12.36, 0, .07, muc=1)
    k.tien("#a8322c", [(9.68, .52), (9.78, .50), (9.95, .16)], 12)
    for i in range(n):
        a = i * TAU / n
        if i != 6:
            k.ong("#c9bfa8", [P(a, 9.5, 3.5), P(a, 9.65, .36)], .012, 3)
        k.ong("#d8ceb6", [P(a, 9.5, 3.53), P(a, 5.4, 5.63), P(a, 2.4, 8.13), P(a, .5, 9.73)], .022, 4)
with k.chat("son"):  # cổng: hai trụ tiện, biển gỗ khung
    for s in (1, -1):
        k.tien("#c99a35", [(0, .24), (.18, .24), (.24, .15), (1.6, .13), (1.7, .17), (1.8, .13), (3.3, .13), (3.42, .20), (3.52, .20)], 11, tam=(s * 1.75, 9.5))
        k.cau("#a8322c", s * 1.75, 3.68, 9.5, .17, muc=2)
    k.hop("#6b2230", 0, 4.25, 9.72, 5.0, 1.10, .10, vat=.02)
    for y in (3.68, 4.82):
        k.hop("#c99a35", 0, y, 9.74, 5.2, .09, .18, vat=.02)
    for x in (-2.55, 2.55):
        k.hop("#c99a35", x, 4.25, 9.74, .09, 1.2, .18, vat=.02)
chu(k, "RẠP XIẾC", 0, 4.25, 9.775, .62, "#ffd98a", rong=4.3)
with k.o("den"), k.chat("kinh"):
    for i in range(17):
        k.cau("#ffdf9e", -2.4 + i * .3, 4.82, 9.85, .045, muc=1).cau("#ffdf9e", -2.4 + i * .3, 3.68, 9.85, .045, muc=1)
    for i in range(n * 2):
        k.cau("#ffdf9e", *P(i * TAU / n / 2, 9.56, 3.55 - (.05 if i % 2 else 0)), .055, muc=1)
k.xong(dam=.35, tia=8, dat=False)

# ----- Khu vui chơi bên biển -----
MAU = ("#b8362f", "#d9952e", "#4f8f4a", "#2f6aa8", "#74559c", "#cc6f8a")
R = 13.0
k = Khoi("vong-quay-chan")  # chân đỡ chữ A, trục ở độ cao 15 m
with k.chat("son"):
    for s in (1, -1):
        for q in (1, -1):
            k.ong("#dfe0da", [(q * 6.5, .3, s * 2.6), (0, 15, s * 1.62)], [.34, .26], 10)
            k.hop("#8b9194", q * 6.5, .42, s * 2.6, 1.3, .10, 1.3, vat=.02)
            for a in range(4):
                k.tru("#5b6063", q * 6.5 + math.cos(a * TAU / 4 + .78) * .72 * .7, .50, s * 2.6 + math.sin(a * TAU / 4 + .78) * .5, .05, .05, .10, 6)
        P0 = lambda t, q: (q * 6.5 * (1 - t), .3 + 14.7 * t, s * (2.6 - .98 * t))
        for t in (.22, .48, .72):
            k.ong("#dfe0da", [P0(t, -1), P0(t, 1)], .13, 8)
        for t0, t1 in ((.0, .22), (.22, .48), (.48, .72)):
            k.ong("#dfe0da", [P0(t0, -1), P0(t1, 1)], .07, 6).ong("#dfe0da", [P0(t0, 1), P0(t1, -1)], .07, 6)
        with k.tai(0, 15, s * 1.62, rx=math.pi / 2):  # gối trục
            k.tien("#2f6aa8", [(-.28, .5), (-.24, .62), (.24, .62), (.28, .5)], 16)
            for a in range(8):
                k.tru("#5b6063", math.cos(a * TAU / 8) * .5, 0, math.sin(a * TAU / 8) * .5, .05, .05, .62, 6)
    with k.tai(0, 15, 0, rx=math.pi / 2):
        k.tien("#8b9194", [(-2, .32), (2, .32)], 14)
with k.chat("be-tong"):
    k.hop("#b5ada0", 0, .18, 0, 16, .36, 7, vat=.03)
with k.chat("kim-loai"):  # sàn đón khách, bậc, lan can
    k.hop("#6d7274", 0, .95, 0, 4.4, .08, 3.0, vat=.01)
    for i in range(4):
        k.hop("#6d7274", -2.4 - i * .3, .82 - i * .15, 0, .30, .04, 1.6)
    for x in (-2, 2):
        for z in (-1.3, 1.3):
            k.hop("#5b6063", x, .64, z, .12, .56, .12)
    for z in (-3.2, 3.2):
        for y in (.86, 1.36):
            k.ong("#8b9194", [(-7.7, y, z), (4.8, y, z)], .03, 5)
        for i in range(9):
            k.ong("#8b9194", [(-7.7 + i * 12.5 / 8, .36, z), (-7.7 + i * 12.5 / 8, 1.36, z)], .035, 5)
with k.tai(6.4, .36, 2.1):  # chòi điều khiển
    with k.chat("son"):
        k.hop("#2f6aa8", 0, .55, 0, 2.1, 1.1, 1.7, vat=.02).hop("#e8dcc2", 0, 2.05, 0, 2.1, .16, 1.7, vat=.02)
        for x in (-1, 1):
            for z in (-.8, .8):
                k.hop("#e8dcc2", x, 1.55, z, .10, 1.0, .10, vat=.01)
        k.hop("#a8322c", 0, 2.22, 0, 2.6, .16, 2.2, vat=.05).hop("#a8322c", 0, 2.34, 0, 2.0, .10, 1.6, vat=.04)
    with k.chat("kinh"):
        k.hop("#4d646f", 0, 1.55, 0, 1.96, .9, 1.58)
chu(k, "VÉ", 6.4, 2.41, 2.98, .16, "#f4f1e6", o="goc", chat="son")
k.xong(dam=.4, tia=8)
k = Khoi("vong-quay-banh")  # quay quanh trục z, tâm ở gốc
giam(k, sai=.02)
with k.chat("son"):
    for s in (1, -1):
        for r, w, c in ((R, .11, "#dfe0da"), (R - 1.0, .07, "#dfe0da"), (R * .62, .06, "#b8362f")):
            k.vanh(c, 0, 0, s * 1.1, r, w, rx=math.pi / 2, canh=48, ngang=5)
        for i in range(48):  # giằng chữ chi trên vành
            a, b = i * TAU / 48, (i + 1) * TAU / 48
            r0, r1 = (R, R - 1.0) if i % 2 else (R - 1.0, R)
            k.ong("#dfe0da", [(math.cos(a) * r0, math.sin(a) * r0, s * 1.1), (math.cos(b) * r1, math.sin(b) * r1, s * 1.1)], .035, 3)
        with k.tai(0, 0, s * 1.1, rx=math.pi / 2):
            k.tien("#2f6aa8", [(-.12, 1.0), (.12, 1.0)], 18)
        for i in range(12):
            a = i * TAU / 12
            k.ong("#dfe0da", [(math.cos(a) * .9, math.sin(a) * .9, s * 1.1), (math.cos(a) * R, math.sin(a) * R, s * 1.1)], [.10, .065], 6)
            for e in (-.5, .5):  # cáp căng
                k.ong("#8b9194", [(math.cos(a + e * 1.5) * .9, math.sin(a + e * 1.5) * .9, s * .95), (math.cos(a + TAU / 24) * (R - 1), math.sin(a + TAU / 24) * (R - 1), s * 1.1)], .018, 3)
    with k.tai(rx=math.pi / 2):
        k.tien("#8b9194", [(-1.25, .52), (1.25, .52)], 16)
    for i in range(12):
        a = i * TAU / 12
        k.ong("#8b9194", [(math.cos(a) * R, math.sin(a) * R, -1.25), (math.cos(a) * R, math.sin(a) * R, 1.25)], .09, 7)
        for r in (R - 1.0, R * .62):
            k.ong("#dfe0da", [(math.cos(a) * r, math.sin(a) * r, -1.1), (math.cos(a) * r, math.sin(a) * r, 1.1)], .045, 4)
        k.ong("#dfe0da", [(math.cos(a) * (R - 1), math.sin(a) * (R - 1), -1.1), (math.cos(a + TAU / 12) * (R - 1), math.sin(a + TAU / 12) * (R - 1), 1.1)], .03, 3)
with k.o("den"), k.chat("kinh"):
    for s in (1, -1):
        for i in range(72):
            a = i * TAU / 72
            k.cau(MAU[(i // 3) % 6] if i % 3 else "#ffdf9e", math.cos(a) * R, math.sin(a) * R, s * 1.23, .075, muc=1)
        for i in range(36):
            a = i * TAU / 36
            k.cau("#ffdf9e", math.cos(a) * R * .62, math.sin(a) * R * .62, s * 1.18, .06, muc=1)
        for i in range(12):
            for r in (.3, .45, .78):
                k.cau("#ffdf9e", math.cos(i * TAU / 12) * R * r, math.sin(i * TAU / 12) * R * r, s * 1.21, .055, muc=1)
k.xong(dam=0, dat=False)
k = Khoi("vong-quay-buong")  # buồng treo, móc ở gốc
with k.o("mau"), k.chat("men"):
    k.tien("#ffffff", [(-2.5, .50), (-2.46, .66), (-2.32, .86), (-1.95, .955), (-1.58, .96), (-1.55, .93)], 14)
    k.tien("#ffffff", [(-.66, .93), (-.62, 1.02), (-.56, 1.0), (-.38, .70), (-.26, .30), (-.20, .10)], 14)
with k.chat("men"):
    k.tien("#e8dcc2", [(-1.86, .972), (-1.74, .974)], 14, dau=False)
with k.chat("go-tron"):
    k.vanh("#8a6444", 0, -1.92, 0, .66, .13, canh=16, ngang=5).tien("#7d6a55", [(-2.30, .84), (-2.28, .001)], 12, dau=False)
with k.chat("thep"):
    for i in range(8):
        a = (i + .5) * TAU / 8
        k.ong("#b5babc", [(math.cos(a) * .93, -1.56, math.sin(a) * .93), (math.cos(a) * .93, -.64, math.sin(a) * .93)], .022, 6)
    k.vanh("#b5babc", 0, -1.54, 0, .94, .024, canh=20, ngang=5).vanh("#b5babc", 0, -1.30, 0, .93, .012, canh=20, ngang=4)
    k.ong("#8b9194", [(0, -.24, 0), (0, -.05, 0)], .05, 8).vanh("#8b9194", 0, 0, 0, .11, .035, rx=math.pi / 2, canh=14, ngang=6)
k.mau_san = {"mau": "#c8452f"}
k.xong(dam=.3, tia=6, dat=False)


def ngua(k, c, yen, i):
    """Ngựa gỗ sơn kiểu đu quay cổ: thân thon, cổ cong, chân phi, bờm đuôi chạm lọn."""
    BOM = ("#5a3322", "#c99a35", "#3a2a22", "#e8dcc2")[i % 4]
    k.nan([((0, 0, .30), (.17, .21, .26), 0, c), ((0, .02, -.02), (.16, .18, .34), 0, c), ((0, .03, -.38), (.18, .20, .24), 0, c), ((0, .22, .50), (.10, .19, .14), 0, c), ((0, .42, .62), (.075, .17, .11), 0, c),
           ((0, .60, .70), (.075, .11, .11), 0, c), ((0, .57, .84), (.055, .065, .13), 0, c), ((0, .53, .94), (.05, .05, .06), 0, c)], .035, 3, .24)
    for s in (1, -1):
        k.ong(c, [(s * .10, -.06, .38), (s * .115, -.26, .60), (s * .115, -.45, .56), (s * .115, -.55, .46)], [.075, .05, .034, .032], 6).ong("#2b2622", [(s * .115, -.54, .47), (s * .115, -.62, .43)], [.036, .045], 6)
        k.ong(c, [(s * .11, -.04, -.44), (s * .12, -.28, -.56), (s * .12, -.48, -.80), (s * .12, -.58, -.90)], [.10, .058, .034, .032], 6).ong("#2b2622", [(s * .12, -.57, -.89), (s * .12, -.63, -.97)], [.036, .045], 6)
        k.ong(c, [(s * .045, .68, .68), (s * .055, .79, .67)], [.028, .004], 4).cau("#17120e", s * .068, .615, .76, .014, .018, .02, 1)
        k.ong(yen, [(s * .062, .53, .88), (s * .075, .63, .72), (s * .11, .36, .50), (s * .14, .20, .22)], .010, 4)
        k.ong("#c99a35", [(s * .17, .10, .0), (s * .185, -.16, .05)], .008, 3).vanh("#c99a35", s * .185, -.20, .05, .04, .010, rz=math.pi / 2, canh=10, ngang=4)
    for j in range(6):
        t = j / 5
        k.ong(BOM, [(0, .72 - t * .42, .62 - t * .22), (.05 * (-1) ** j, .68 - t * .42, .52 - t * .20), (.06 * (-1) ** j, .56 - t * .40, .48 - t * .20)], [.035, .045, .006], 5)
    k.ong(BOM, [(0, .14, -.58), (0, .10, -.74), (0, -.12, -.84), (0, -.32, -.80)], [.045, .065, .06, .006], 6)
    k.nan([((0, .20, -.04), (.17, .045, .20), 0, yen), ((0, .25, -.20), (.14, .055, .05), 0, "#c99a35"), ((0, .26, .13), (.05, .06, .04), 0, "#c99a35"), ((0, .10, -.04), (.185, .12, .17), 0, yen)], .035, 2, .25)


k = Khoi("du-quay-san")  # đu quay ngựa gỗ: sàn và mái quay cùng nhau
giam(k, sai=.01, be=.06)
KEM_, VANG_, n = "#e8dcc2", "#c99a35", 16
P = lambda q, r, y: (math.cos(q) * r, y, math.sin(q) * r)
with k.chat("go-tron", huong="x"):
    k.tien("#94704f", [(.445, 5.18), (.46, 5.15), (.46, .7)], 24, dau=False)
with k.chat("son"):
    k.tien("#8f2f2a", [(.08, 5.1), (.10, 5.22), (.36, 5.22), (.38, 5.30), (.45, 5.30), (.455, 5.15)], 24, dau=False)
    k.tien(KEM_, [(.45, .95), (.62, .95), (.70, .80), (1.10, .76), (1.18, .84), (1.26, .76), (3.05, .72), (3.15, .84), (3.4, .90), (3.95, 1.35)], 16)
    for y in (.66, 1.18, 3.10):
        k.vanh(VANG_, 0, y, 0, .86, .035, canh=20, ngang=5)
    k.tien(KEM_, [(3.98, 5.30), (4.0, 1.2)], 24, dau=False)  # trần
    for i in range(n):  # diềm mái: khung gỗ cong, mỗi khung một màu
        a, m = i * TAU / n, 6
        us = np.linspace(0, 1, m + 1)
        lo = [3.62 - .20 * math.sin(math.pi * u) for u in us]
        V = [P(a + u * TAU / n, 5.42, y) for u, l in zip(us, lo) for y in (4.14 + .10 * math.sin(math.pi * u), l)]
        F = [[2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1] for j in range(m)]
        k.them(V, F, MAU[(0, 3)[i % 2]]).them([(x * .99, y, z * .99) for x, y, z in V], [f[::-1] for f in F], KEM_)
        k.ong(VANG_, [P(a + u * TAU / n, 5.44, 4.15 + .10 * math.sin(math.pi * u)) for u in us], .035, 5).ong(VANG_, [P(a + u * TAU / n, 5.44, l) for u, l in zip(us, lo)], .025, 5)
        k.cau(VANG_, *P(a, 5.45, 3.62), .07, .13, .07, 1)
        k.ong(VANG_, [P(a, 5.42, 4.16), P(a, 2.6, 5.05), P(a, .22, 6.2)], .025, 4)
        k.ong("#94704f", [P(a, .8, 3.9), P(a, 5.35, 3.96)], .04, 5)
    k.tien(VANG_, [(6.12, .30), (6.22, .34), (6.30, .16), (6.36, .10), (6.44, .20), (6.56, .18), (6.70, .01)], 10)
with k.chat("vai"):
    for i in range(n):
        a = i * TAU / n
        V = [P(a + TAU / n * u / 4, r, y - .06 * math.sin(math.pi * u / 4) * tr) for r, y, tr in ((5.42, 4.14, 0), (4.0, 4.55, 1), (2.6, 5.03, 1), (1.3, 5.6, .7), (.2, 6.2, 0)) for u in range(5)]
        k.them(V, [[5 * j + u, 5 * j + 5 + u, 5 * j + 6 + u, 5 * j + 1 + u] for j in range(4) for u in range(4)], VC[i % 2])
with k.chat("thep"):
    for i in range(12):  # gương trên trụ giữa
        a = i * TAU / 12
        with k.tai(math.sin(a) * .765, 0, math.cos(a) * .765, ry=a):
            k.hop("#9fb0b8", 0, 2.2, 0, .24, 1.35, .012, vat=.003)
with k.o("den"), k.chat("kinh"):
    for i in range(48):
        a = i * TAU / 48
        k.cau("#ffdf9e", *P(a, 5.47, 4.18 + .10 * abs(math.sin(a * n / 2))), .045, muc=1)
    for i in range(24):
        k.cau("#ffdf9e", *P(i * TAU / 24, 5.31, .41), .035, muc=1)
for i in range(8):  # ngựa nhún quanh cột vàng xoắn
    a = i * TAU / 8 + .2
    x, z = math.cos(a) * 3.9, math.sin(a) * 3.9
    with k.chat("vang"):
        k.ong("#c9a24a", [(x, .45, z), (x, 3.96, z)], .032, 8)
        k.ong("#c9a24a", [(x + math.cos(j * 1.5) * .034, 1.9 + j * .1, z + math.sin(j * 1.5) * .034) for j in range(18)], .010, 3)
    with k.tai(x, 1.25 + (i % 2) * .3, z, ry=-a), k.chat("son"):
        ngua(k, ("#e9e2d2", "#8a5a3c", "#cfd3d1", "#3f322b")[i % 4], ("#8f2a26", "#2f5a86", "#3f6f4a", "#7a4a78")[i % 4], i)
k.xong(dam=.4, tia=8, dat=False)

k = Khoi("cong-vui")  # cổng khu vui chơi: hai tháp nón, vòm biển đèn
with k.chat("son"):
    for s in (1, -1):
        with k.tai(s * 5, 0, 0):
            k.tien("#e0d6be", [(.36, .74), (.46, .70), (4.85, .64), (4.95, .70), (5.05, .70), (5.1, .82), (5.55, .86)], 14)
            k.tien("#b98f3a", [(5.52, .90), (5.60, .92), (5.66, .88)], 14, dau=False)
            for i in range(10):  # răng bệ đỡ mái, cửa sổ hẹp
                a = i * TAU / 10
                k.hop("#c9bd9f", math.sin(a) * .79, 5.0, math.cos(a) * .79, .10, .18, .14, ry=a, vat=.012)
            for y in (1.9, 3.5):
                k.vanh("#2f6aa8", 0, y, 0, .685, .045, canh=20, ngang=5)
            for i in range(3):
                a = i * TAU / 3
                k.hop("#2f4a66", math.sin(a) * .655, 4.2, math.cos(a) * .655, .26, .62, .06, ry=a, vat=.02).hop("#b98f3a", math.sin(a) * .67, 3.86, math.cos(a) * .67, .36, .06, .10, ry=a, vat=.01)
            k.tien("#b98f3a", [(7.45, .05), (7.5, .09), (7.58, .05), (7.6, .01)], 8)
    # vòm biển
    X = np.linspace(-4.4, 4.4, 15)
    yv = lambda x: 6.45 - 1.35 * (x / 4.4) ** 2
    V = [(x, yv(x) + e, z) for x in X for e, z in ((.42, .12), (-.42, .12), (-.42, -.12), (.42, -.12))]
    F = [[4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j] for i in range(14) for j in range(4)]
    k.them([V[i] for f in F for i in f], [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(len(F))], "#a3312b")
    for e in (.44, -.44):
        k.ong("#b98f3a", [(x, yv(x) + e, 0) for x in X], .13, 6, det=.5)
with k.chat("da"):
    for s in (1, -1):
        k.tien("#a39c8e", [(0, 1.0), (.10, 1.0), (.14, .94), (.30, .92), (.38, .80)], 14, tam=(s * 5, 0))
with k.chat("ngoi"):
    for s in (1, -1):
        k.tien("#35618c", [(5.62, 1.12), (5.66, 1.10), (6.05, .72), (6.6, .42), (7.1, .19), (7.5, .05)], 14, tam=(s * 5, 0))
S_ = "KHU VUI CHƠI"
for i, c in enumerate(S_):
    if c != " ":
        x = -2.9 + i * 5.8 / (len(S_) - 1)
        for s in (1, -1):
            chu(k, c, s * x, yv(x), s * .13, .46, "#ffe2a0", ry=0 if s > 0 else math.pi)
with k.o("den"), k.chat("kinh"):
    for i in range(30):
        x = -4.2 + i * 8.4 / 29
        for e in (.44, -.44):
            k.cau("#ffdf9e", x, yv(x) + e, .15, .045, muc=1).cau("#ffdf9e", x, yv(x) + e, -.15, .045, muc=1)
k.xong(dam=.35, tia=6)

k = Khoi("bia-ban")  # bia rơm bện sơn vòng cho trò bắn ná
with k.chat("go-tron", huong="y"):
    k.hop(GO, 0, .75, -.07, .07, 1.5, .05, vat=.006).ong(GO, [(-.28, 0, -.05), (0, 1.2, -.08)], .022, 6).ong(GO, [(.28, 0, -.05), (0, 1.2, -.08)], .022, 6).ong(GO, [(0, .0, -.50), (0, 1.1, -.10)], .022, 6)
with k.tai(0, 1.55, 0, rx=math.pi / 2):
    with k.chat("tranh"):
        k.tien("#b8965a", [(-.05, .50), (-.03, .55), (.02, .55), (.035, .53)], 18)
    with k.chat("son"):
        rs = (.53, .43, .32, .21, .10, .001)
        for i, c in enumerate(("#e6dfcd", "#a8322c", "#e6dfcd", "#a8322c", "#c99a35")):
            k.tien(c, [(.036, rs[i]), (.036, rs[i + 1])], 18, dau=False)
        for i in range(9):  # vết đạn
            a, r = i * 2.4, .06 + .045 * i
            k.tien("#2a211a", [(.037, .011), (.0372, .001)], 6, tam=(math.cos(a) * r, math.sin(a) * r), dau=False)
k.xong(dam=0)

k = Khoi("hoa-dang")  # hoa đăng giấy hình sen thả nước
with k.chat("vai"):
    for h, (n_, r, len_h, d_, c, c2) in enumerate(((9, .13, .30, .85, "#b84a6a", "#e6a0b4"), (8, .10, .25, 1.6, "#cc6f8a", "#f0c4cf"), (6, .07, .20, 3.0, "#dd94a8", "#f6dfe4"))):
        for i in range(n_):
            a = i * TAU / n_ + h * .35
            k.la(c, (math.cos(a) * r, .035 + h * .008, math.sin(a) * r), (math.cos(a), d_, math.sin(a)), len_h, .15, c2, -.35, dot=3)
    k.tien("#4f6b3f", [(.0, .20), (.02, .21), (.035, .19), (.04, .001)], 10)
with k.chat("son"):
    k.tien("#e6d8bb", [(.04, .045), (.13, .043), (.135, .001)], 8)
with k.o("den"), k.chat("kinh"):
    k.tien("#ffc766", [(.15, .008), (.175, .020), (.205, .013), (.245, .001)], 7)
k.xong(dam=0)

k = Khoi("o-che")  # ô che mưa tám gọng, cán ở gốc tay
n = 8
with k.o("mau"), k.chat("vai"):
    ds = ((.02, 1.335), (.24, 1.30), (.46, 1.21), (.65, 1.09), (.78, .97))
    m = 5
    V, C = [], []
    for r, y in ds:
        for i in range(n * (m - 1)):
            u = (i % (m - 1)) / (m - 1)
            v_ = math.sin(math.pi * u) * (r / .78)
            a = i * TAU / (n * (m - 1))
            V.append((math.cos(a) * r * (1 - .075 * v_), y + .025 * v_, math.sin(a) * r * (1 - .075 * v_))), C.append(mau("#ffffff") * (1 if u else .82))
    L = n * (m - 1)
    F = [[L * j + i, L * j + L + i, L * j + L + (i + 1) % L, L * j + (i + 1) % L] for j in range(4) for i in range(L)]
    k.them(V, [f[::-1] for f in F], np.array(C)).them([(x, y - .004, z) for x, y, z in V], F, np.array(C) * .6)
with k.chat("thep"):
    k.ong("#9aa0a3", [(0, .10, 0), (0, 1.345, 0)], .008, 6).ong("#9aa0a3", [(0, 1.33, 0), (0, 1.40, 0)], [.010, .003], 6)
    for i in range(n):
        a = i * TAU / n
        k.ong("#6d7274", [(math.cos(a) * r, y - .010, math.sin(a) * r) for r, y in ds], .0035, 3).ong("#6d7274", [(0, .98, 0), (math.cos(a) * .42, 1.215, math.sin(a) * .42)], .003, 3)
        k.cau("#9aa0a3", math.cos(a) * .785, .966, math.sin(a) * .785, .008, muc=1)
    k.tru("#6d7274", 0, .98, 0, .018, .018, .05, 8)
with k.chat("go-tron", huong="y"):  # cán cong
    k.ong("#6b4028", [(0, .14, 0), (0, -.06, 0), (0, -.11, .025), (0, -.12, .06), (0, -.09, .09)], [.014, .014, .014, .013, .011], 8)
k.mau_san = {"mau": "#3f5f7a"}
k.xong(dam=0)

# ----- Muông thú ngoài khơi -----
k = Khoi("ca-heo")  # cá heo mũi chai: lưng xám đậm, bụng nhạt, mỏ rõ, vây đuôi nằm ngang
with k.chat("nhua"):
    T = cong(np.array([(-1.22, .030, .045, .02), (-1.05, .045, .085, .035), (-.75, .115, .17, .06), (-.35, .225, .27, .06), (.05, .29, .325, .04), (.40, .27, .30, .03), (.65, .215, .245, .03), (.83, .155, .185, .025), (.93, .095, .115, -.02), (1.0, .062, .060, -.055), (1.15, .050, .042, -.065), (1.27, .028, .024, -.060), (1.285, .004, .004, -.06)]), 2)
    m, V, C = 18, [], []
    for z, w, h, y in T:
        for i in range(m):
            a = i * TAU / m
            s_ = math.sin(a)
            V.append((math.cos(a) * w, y + s_ * h, z))
            t = 1 / (1 + math.exp(-(s_ + .28 - .25 * max(0, z)) * 5))
            C.append(mau("#d5d9d8") * (1 - t) + mau("#56656f") * t)
    F = [[m * j + i, m * j + (i + 1) % m, m * j + m + (i + 1) % m, m * j + m + i] for j in range(len(T) - 1) for i in range(m)]
    k.them(V, F + [list(range(m))[::-1]], np.array(C))
    def vay(tram, c="#4b5963"):
        """Vây mỏng: tram [(điểm mép trước, điểm mép sau, dày)] từ gốc ra đầu, hướng dày cho sẵn."""
        V, L = [], 8
        for p, q, d in tram:
            p, q, d = np.array(p, float), np.array(q, float), np.array(d, float)
            for u, e in ((0, 0), (.15, .7), (.45, 1), (.8, .4), (1, 0), (.8, -.4), (.45, -1), (.15, -.7)):
                V.append(p + (q - p) * u + d * e)
        F = [[L * j + i, L * j + (i + 1) % L, L * j + L + (i + 1) % L, L * j + L + i] for j in range(len(tram) - 1) for i in range(L)]
        F += [list(range(L))[::-1], [L * (len(tram) - 1) + i for i in range(L)]]
        V = np.array(V)
        X = V[F[0]]  # chiều mặt: mép trước phải quay ra ngoài
        g = np.cross(X[1] - X[0], X[2] - X[0]) @ (X.mean(0) - V[:L].mean(0))
        k.them(V, F if g > 0 else [f[::-1] for f in F], c)
    vay([((0, .28, .18), (0, .28, -.28), (.028, 0, 0)), ((0, .48, .02), (0, .47, -.30), (.020, 0, 0)), ((0, .66, -.17), (0, .64, -.34), (.012, 0, 0)), ((0, .76, -.33), (0, .75, -.38), (.004, 0, 0))])
    for s in (1, -1):
        vay([((s * .20, -.12, .46), (s * .20, -.14, .20), (0, .028, 0)), ((s * .40, -.28, .30), (s * .37, -.29, .08), (0, .02, 0)), ((s * .56, -.42, .06), (s * .52, -.42, -.06), (0, .008, 0))])
        vay([((0, .02, -1.02), (0, .02, -1.24), (0, .030, 0)), ((s * .20, .02, -1.12), (s * .18, .02, -1.33), (0, .020, 0)), ((s * .46, .02, -1.32), (s * .42, .02, -1.44), (0, .010, 0)), ((s * .64, .02, -1.50), (s * .62, .02, -1.52), (0, .003, 0))])
        k.cau("#101214", s * .158, .035, .80, .016, .018, .024, 1)
        k.ong("#39444c", [(s * .115, -.055, .90), (s * .056, -.066, 1.0), (s * .047, -.068, 1.15), (s * .018, -.062, 1.27)], .005, 3)
    k.cau("#2a3238", 0, .262, .62, .022, .006, .014, 1)
k.xong(dam=0, dat=False)

# ----- Xe công vụ -----
k = Xe("xe-cuu-thuong")  # xe van cứu thương
V, F = vo_xe([(.30, -2.40, 2.28, .92, 8), (.42, -2.47, 2.46, .985, 7), (.75, -2.48, 2.49, 1.0, 6), (.98, -2.48, 2.44, 1.0, 6), (lambda z: 1.10 + .08 * np.clip((2.1 - z) / 1.2, 0, 1), -2.48, 2.22, .985, 6), (1.24, -2.47, 1.86, .97, 7), (1.75, -2.46, 1.42, .945, 7), (2.08, -2.43, 1.10, .90, 7), (2.20, -2.38, .92, .82, 6), (2.24, -2.30, .80, .72, 5)], K=26, oc=.45, noc=.02)
v = Vo(V, F)
v.cat("z+", bo_goc([(-.86, 1.27), (.86, 1.27), (.78, 1.98), (-.78, 1.98)], .08), KINH_XE, chat="kinh", sau=.012, gioi=lambda T: T[:, 1] > 1.15)
v.cat("x", bo_goc([(1.68, 1.26), (1.38, 1.80), (.72, 1.84), (.72, 1.26)], .05), KINH_XE, chat="kinh", sau=.01)
v.cat("x", bo_goc([(.42, 1.34), (.42, 1.84), (-.58, 1.84), (-.58, 1.34)], .06), "#c9d0d0", chat="kinh", sau=.008)
for s in (1, -1):
    v.cat("z-", bo_goc(vong_guong([(.06, 1.32), (.74, 1.32), (.72, 1.84), (.06, 1.84)], s)[::s], .05), "#c9d0d0", chat="kinh", sau=.008)
    den_vuot(k, v, "z+", bo_goc(vong_guong([(.56, .74), (.93, .78), (.93, 1.00), (.62, .94)], s)[::s], .03))
    den_vuot(k, v, "z-", bo_goc(vong_guong([(.86, .80), (.96, .80), (.95, 1.25), (.85, 1.25)], s)[::s], .02), True)
hoc_banh(k, v, 1.0, .36, 1.60, .42), hoc_banh(k, v, 1.0, .36, -1.55, .42)
khe(v, "x", [(.60, .40), (.60, 1.95), (1.33, 1.92), (1.80, 1.22), (1.82, .84)], kin=False)
khe(v, "x", bo_goc([(.50, .46), (.50, 1.96), (-.66, 1.96), (-.66, .46)], .05))
khe(v, "z-", [(0, .46), (0, 1.98)], kin=False), khe(v, "z-", bo_goc([(-.80, .46), (.80, .46), (.78, 1.98), (-.78, 1.98)], .05))
v.cat("z+", bo_goc([(-.50, .76), (.50, .76), (.54, .92), (-.54, .92)], .03), "#16181a", chat="nhua", sau=.02), v.cat("z+", bo_goc([(-.72, .44), (.72, .44), (.66, .62), (-.66, .62)], .04), "#16181a", chat="nhua", sau=.02)
soc(v, [[(-2.44, .90), (2.0, .90), (1.92, 1.04), (-2.44, 1.04)]], "#b3261e")
v.cat("z-", [(-.80, .90), (.80, .90), (.80, 1.04), (-.80, 1.04)], "#b3261e", chat="men", tren=0)
v.ve(k)
with k.chat("nhua"):
    for s in (1, -1):
        for w, h in ((.36, .12), (.12, .36)):
            k.hop("#b3261e", s * .945, 1.62, -1.45, .012 if w > h else .0125, h, w, rz=s * .045, vat=0)
    k.hop("#26282a", 0, .44, -2.50, 1.80, .12, .10, vat=.02)
    for i in range(3):
        k.hop("#b5babc", 0, .79 + i * .05, 2.475, .96, .014, .012, vat=.003)
for s in (1, -1):
    chu(k, "CẤP CỨU 115", s * 1.006, .70, -.1, .16, "#b3261e", ry=s * math.pi / 2, o="goc", chat="nhua")
    guong(k, .96, 1.36, 1.52, s, w=.15, h=.24)
    tay_nam(k, 1.0, 1.12, .74, s), tay_nam(k, 1.0, 1.12, .38, s)
chu(k, "CẤP CỨU", 0, 2.115, 1.13, .10, "#b3261e", o="goc", chat="nhua")
den_uu_tien(k, 2.36, .62, 1.5), den_uu_tien(k, 2.33, -2.2, 1.1, .16, .09)
bien_so_xe(k, .69, 2.50), bien_so_xe(k, .66, -2.49, True)
gat_mua(k, [((.55, 1.25, 1.93), (.02, 1.32, 1.86)), ((-.10, 1.25, 1.93), (-.62, 1.32, 1.84))])
k.mau_san = {"mau": "#f0f0ec"}
hoan(k)

k = Xe("xe-cuu-hoa")  # xe chữa cháy: đầu lật, khoang cuốn, thang, vòi rồng
v = Vo(*vo_xe([(.46, 1.30, 3.38, 1.06, 9), (.56, 1.30, 3.48, 1.12, 8), (1.2, 1.30, 3.50, 1.13, 8), (1.42, 1.30, 3.46, 1.125, 8), (2.08, 1.32, 3.24, 1.09, 8), (2.30, 1.36, 3.08, 1.02, 7), (2.38, 1.44, 2.92, .90, 6)], K=26, oc=.5))
v.cat("z+", bo_goc([(-.98, 1.42), (.98, 1.42), (.93, 2.10), (-.93, 2.10)], .09), KINH_XE, chat="kinh", sau=.014)
v.cat("x", bo_goc([(3.18, 1.42), (3.02, 2.08), (2.52, 2.08), (2.52, 1.42)], .06), KINH_XE, chat="kinh", sau=.012), v.cat("x", bo_goc([(2.30, 1.42), (2.30, 2.08), (1.60, 2.08), (1.60, 1.42)], .06), KINH_XE, chat="kinh", sau=.012)
hoc_banh(k, v, 1.125, .46, 2.24, .56)
khe(v, "x", [(2.42, 1.0), (2.42, 2.16), (3.06, 2.16), (3.26, 1.42), (3.28, .60)], kin=False), khe(v, "x", [(1.50, .60), (1.50, 2.16), (2.40, 2.16)], kin=False)
v.cat("z+", bo_goc([(-.62, .98), (.62, .98), (.62, 1.24), (-.62, 1.24)], .04), "#16181a", chat="nhua", sau=.02)
v.cat("z+", bo_goc([(-1.02, .56), (1.02, .56), (1.02, .86), (-1.02, .86)], .05), "#dcdcd6", chat="men")
soc(v, [[(1.3, 1.02), (3.6, 1.02), (3.6, 1.16), (1.3, 1.16)]], "#e6e2d2")
v.ve(k)
v = Vo(*vo_xe([(.52, -3.42, 1.22, 1.10, 14), (.60, -3.46, 1.24, 1.13, 14), (1.3, -3.46, 1.24, 1.13, 14), (2.10, -3.46, 1.24, 1.13, 14), (2.17, -3.42, 1.20, 1.10, 14)], K=22, oc=.8, noc=.0))
hoc_banh(k, v, 1.13, .46, -2.17, .56)
for a_, b_ in ((1.08, .02), (-.10, -1.18)):  # cửa cuốn nhôm: nan ngang
    for i in range(11):
        y = .82 + i * .108
        v.cat("x", [(b_, y), (a_, y), (a_, y + .098), (b_, y + .098)], "#a9afb1", chat="thep", sau=.02)
for i in range(8):
    y = 1.14 + i * .108
    v.cat("x", [(-3.30, y), (-1.30, y), (-1.30, y + .098), (-3.30, y + .098)], "#a9afb1", chat="thep", sau=.02)
soc(v, [[(-3.5, 1.02), (1.3, 1.02), (1.3, 1.10), (-3.5, 1.10)]], "#e6e2d2")
v.cat("z-", bo_goc([(-.78, .82), (.78, .82), (.78, 2.02), (-.78, 2.02)], .04), "#7d8284", chat="thep", sau=.03)
v.ve(k)
with k.chat("nhua"):
    k.hop("#1c1e20", 0, .56, 0, 1.0, .26, 6.4).hop("#1c1e20", 0, 1.35, 1.27, 1.9, 1.5, .10)
    k.hop("#8f2a22", 0, .60, -3.50, 2.2, .14, .16, vat=.02)
    for i in range(3):
        k.hop("#b5babc", 0, 1.04 + i * .07, 3.49, 1.2, .016, .014, vat=.003)
    for i in range(6):  # bảng van bơm phía sau
        k.vanh("#a3312b", -.5 + (i % 3) * .5, 1.05 + (i // 3) * .42, -3.46, .08, .014, rx=math.pi / 2, canh=12, ngang=4).cau("#c99a35", -.5 + (i % 3) * .5, 1.05 + (i // 3) * .42, -3.45, .05, muc=1)
with k.chat("thep"):  # thang nhôm hai tầng trên giá, vòi rồng, cuộn vòi
    for y, w in ((2.34, .44), (2.46, .36)):
        for s in (1, -1):
            k.hop("#b5babc", s * w - .45, y, -1.15, .05, .09, 4.5, vat=.008)
        for i in range(13):
            k.ong("#b5babc", [(-w - .45, y, -3.25 + i * .35), (w - .45, y, -3.25 + i * .35)], .016, 5)
    for z in (-3.0, .6):
        k.hop("#7d8284", -.45, 2.24, z, 1.0, .12, .06)
    k.tru("#7d8284", .62, 2.28, -.3, .10, .14, .22, 9).ong("#a3312b", [(.62, 2.40, -.42), (.62, 2.44, -.1), (.62, 2.50, .55)], [.07, .06, .045], 8)
    for s in (1, -1):
        k.ong("#b5babc", [(s * .84, 2.2, -3.38), (s * .84, 2.34, -3.38), (s * .84, 2.34, -3.3)], .014, 4)
        k.ong("#b5babc", [(s * 1.15, 1.1, 2.36), (s * 1.18, 1.16, 2.36), (s * 1.18, 1.9, 2.36), (s * 1.12, 1.96, 2.36)], .014, 5)
with k.o("den"), k.chat("kinh"):
    for s in (1, -1):
        k.hop("#a81712", s * .98, .84, -3.47, .16, .30, .03, vat=.01).hop("#f0912a", s * .98, 1.10, -3.47, .16, .14, .03, vat=.01)
for s in (1, -1):
    den_tron(k, s * .80, .71, 3.48, .10), den_tron(k, s * .56, .71, 3.48, .075)
    guong(k, 1.10, 1.78, 3.02, s, w=.12, h=.34)
    chu(k, "CHỮA CHÁY 114", s * 1.136, .71, -.05, .15, "#e6e2d2", ry=s * math.pi / 2, o="goc", chat="nhua")
chu(k, "CHỮA CHÁY", 0, 1.32, 3.49, .10, "#e6e2d2", o="goc", chat="nhua")
den_uu_tien(k, 2.52, 2.45, 1.8, .30, .14)
bien_so_xe(k, .71, 3.50), bien_so_xe(k, .60, -3.585, True)
gat_mua(k, [((.70, 1.40, 3.50), (.12, 1.55, 3.45)), ((-.10, 1.40, 3.50), (-.68, 1.55, 3.45))])
k.mau_san = {"mau": "#b3261e"}
hoan(k)

k = Khoi("khinh-khi-cau")  # khinh khí cầu: giỏ mây ở gốc, bóng cao 13 m
n, m = 16, 5
S = cong(np.array([(2.6, .75), (3.6, 1.7), (5.2, 3.1), (7, 4.1), (9, 4.35), (10.8, 3.75), (12.2, 2.15), (12.75, .8), (12.85, .05)]), 2)
with k.chat("vai"):
    for i in range(n):  # múi vải phồng giữa hai dây
        a = i * TAU / n
        V = [(math.cos(a + TAU / n * u / 4) * r * (1 + .035 * math.sin(math.pi * u / 4)), y, math.sin(a + TAU / n * u / 4) * r * (1 + .035 * math.sin(math.pi * u / 4))) for y, r in S for u in range(m)]
        F = [[m * j + u, m * j + m + u, m * j + m + u + 1, m * j + u + 1] for j in range(len(S) - 1) for u in range(m - 1)]
        with k.o("mau" if i % 2 else "goc"):
            k.them(V, F, "#ffffff" if i % 2 else "#e6d8b8")
        k.them([(x * .99, y, z * .99) for x, y, z in V[:5 * m]], [f[::-1] for f in F[:4 * (m - 1)]], "#5a4a3a")
with k.chat("son"):
    for i in range(n):
        a = i * TAU / n
        k.ong("#6b5a44", [(math.cos(a) * r * 1.004, y, math.sin(a) * r * 1.004) for y, r in S[::2]], .014, 3)
    for i in range(8):
        a = (i + .5) * TAU / 8
        x, z = math.cos(a), math.sin(a)
        k.ong("#4a3a2a", [(max(-.8, min(.8, x * 1.1)), 1.05, max(-.8, min(.8, z * 1.1))), (x * .74, 2.62, z * .74)], .009, 3)
with k.chat("thep"):  # khung đầu đốt
    for s in (1, -1):
        for q in (1, -1):
            k.ong("#8b9194", [(s * .78, 1.0, q * .78), (s * .42, 2.05, q * .42)], .018, 5)
        k.ong("#8b9194", [(s * .42, 2.05, -.42), (s * .42, 2.05, .42)], .018, 5).ong("#8b9194", [(-.42, 2.05, s * .42), (.42, 2.05, s * .42)], .018, 5)
        k.tien("#8b9194", [(2.0, .05), (2.05, .10), (2.28, .11), (2.29, .09)], 9, tam=(s * .13, 0), dau=False).ong("#8b9194", [(s * .42, 2.05, 0), (s * .13, 2.05, 0)], .018, 5)
with k.o("den"), k.chat("kinh"):
    for s in (1, -1):
        k.tien("#ff9a3a", [(2.28, .05), (2.42, .075), (2.62, .04), (2.82, .001)], 7, tam=(s * .13, 0), dau=False)
with k.chat("tranh"):  # giỏ mây đan: lóng mốt
    k.hop("#7d5d38", 0, .08, 0, 1.62, .08, 1.62)
    for w, (sx, sz) in enumerate(((0, 1), (1, 0), (0, -1), (-1, 0))):
        with k.tai(ry=math.atan2(sx, sz)):
            V, C = [], []
            for j in range(10):
                for i in range(17):
                    V.append((-.82 + i * 1.64 / 16, .06 + j * .1, .82 + .014 * (-1) ** (i + j))), C.append(mau("#a37c4a") * (1.05 if (i + j) % 2 else .78))
            F = [[17 * j + i, 17 * j + i + 1, 17 * j + 18 + i, 17 * j + 17 + i] for j in range(9) for i in range(16)]
            k.them(V, F, np.array(C)).them([(x, y, z - .05) for x, y, z in V], [f[::-1] for f in F], np.array(C) * .7)
with k.chat("da"):
    q = [(-.82, -.82), (.82, -.82), (.82, .82), (-.82, .82)]
    P2 = bo_goc(q, .10)
    k.ong("#5b3524", [(x, .98, z) for x, z in list(P2) + [P2[0]]], .055, 7).ong("#5b3524", [(x, .06, z) for x, z in list(P2) + [P2[0]]], .04, 5)
    for x, z in q:
        k.ong("#5b3524", [(x, .06, z), (x, .98, z)], .035, 6)
k.mau_san = {"mau": "#b0402e"}
k.xong(dam=.3, tia=6)
xuat("vui-choi", 1.5)
