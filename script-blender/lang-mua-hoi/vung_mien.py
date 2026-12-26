"""Các vùng quê: bản mây, đồi chè, rừng tháp, miền Tây, bãi biển, vịnh, sân bay; cây ít mặt để trồng nhiều. Xuất vung-mien.glb."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nhe import *
import cay_that
import con_vat
from cay_that import *
from do_vung import *
from mat_sau import cua_sau, ong_sau, so_sau

don_canh()
mac_dinh(nau="go", be="voi", trang="voi", xam="be-tong", do="dat-nung", vang="tranh", xanh_la="la-xanh")
GO, GO_SAM, TRANH, TRANH2 = "#8b5e38", "#5a3620", "#b8964f", "#8f7238"
TR = "#f7f2e6"


def mai_tranh(k, x, y, z, w, d, h, noc=.5, nho=.7, dai=4):
    """Mái lá bốn dốc, xoè nhiều tầng."""
    with k.tai(x, y, z):
        for t in range(dai):
            a, b = t / dai, (t + 1) / dai
            r = [(( w / 2 + nho) * (1 - u) + w / 2 * noc * u, (d / 2 + nho) * (1 - u) + .06 * u, -.25 + (h + .25) * u ** .9) for u in (a, min(1, b + .04))]
            V = []
            for (X, Z, Y), q in zip(r, (.0, .0)):
                V += [(-X, Y, Z), (X, Y, Z), (X, Y, -Z), (-X, Y, -Z)]
            C = np.array([mau(TRANH2) * .75] * 4 + [mau(TRANH)] * 4)
            k.them(V, [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], C, lech=.06)
        k.ong("#7d6635", [(-w / 2 * noc - .1, h, 0), (w / 2 * noc + .1, h, 0)], .16, 6)


def cau_thang(k, x, z, h, w=1.4, n=5, c=GO):
    for i in range(n):
        hop_nhe(k, c, x, h * (i + .5) / n, z + (n - i) * .28, w, .1, .3, day=True)


# ===== BẢN MÂY =====
k = Khoi("nha-trinh-tuong")  # nhà trình tường Hà Giang: tường đất nện dày, ngói âm dương, móng đá xếp
DAT_, GN = "#b98a52", "#4b382a"
with k.chat("da"):
    k.hop("#8d877a", 0, .2, 0, 9.7, .4, 7.4, vat=.03, chia=1.2, lech=.05)
    for i in range(46):  # đá hộc kè móng
        t = i / 46 * 4
        m, u = int(t), (t % 1 - .5) * 2
        x, z = [(u * 4.75, 3.7), (4.85, -u * 3.6), (-u * 4.75, -3.7), (-4.85, u * 3.6)][m]
        k.hop("#857f72", x, .16 + .06 * (i % 2), z, gz.uniform(.35, .7), gz.uniform(.24, .38), gz.uniform(.3, .55), ry=gz.uniform(-.3, .3) + m * math.pi / 2, vat=.06, lech=.25)
    for i in range(2):
        k.hop("#97917f", 0, .1 + i * .13, 4.0 - i * .2, 1.9, .16, .34, vat=.03)
LO = [(1.35, 2.15, 1.45, 2.15), (3.55, 4.95, 0, 2.25), (6.35, 7.15, 1.45, 2.15)]
X, Z = 4.25, 2.65
dat, _ = tuong(k, (-X, Z), (X, Z), 3.3, .46, .4, LO, DAT_, "dat", oc=.6)
tuong(k, (X, Z), (X, -Z), 3.3, .46, .4, [(2.2, 2.8, 1.6, 2.1)], DAT_, "dat", oc=.6)
tuong(k, (X, -Z), (-X, -Z), 3.3, .46, .4, (), DAT_, "dat", oc=.8)
tuong(k, (-X, -Z), (-X, Z), 3.3, .46, .4, [(2.5, 3.1, 1.6, 2.1)], DAT_, "dat", oc=.6)
que(k, TOI, 0, 1.9, 0, 7.9, 2.9, 4.6)
with k.chat("dat"):
    hoi(k, X + .22, 3.68, 5.7, 2.35, c=DAT_, chat="dat")
    with k.chi("gan"):  # vết mí khuôn nện từng lớp
        for j in range(1, 7):
            for s in (1, -1):
                k.hop("#8a6238", 0, .4 + j * .47, -Z - .232, 8.9, .022, .012, vat=.002)
                k.hop("#8a6238", s * (X + .232), .4 + j * .47, 0, .012, .022, 5.6, vat=.002) if j != 4 else None
            for a, b in ((-X - .2, -.75), (.75, X + .2)) if j < 3 or j == 5 or j == 6 else ():
                k.hop("#8a6238", (a + b) / 2, .4 + j * .47, Z + .232, b - a, .022, .012, vat=.002)
with k.chat("go-tron"):
    for u0, u1, v0, v1 in LO[::2]:
        x, y, z = dat((u0 + u1) / 2, (v0 + v1) / 2, .1)
        for s in (1, -1):
            k.hop(GN, x + s * .42, y, z, .09, .82, .16, vat=.01).hop(GN, x, y + s * .37, z, .92, .09, .18, vat=.01)
        for i in range(5):
            que(k, "#6b523a", x - .28 + i * .14, y, z, .035, .66, .035)
    k.hop(GN, 0, 2.7, 2.72, 1.75, .16, .4, vat=.015)
cua_di(k, 0, .42, 2.62, 1.4, 2.2, c="#5d4631", khung=GN)
with k.chat("vai"), k.chi("gan"):  # giấy đỏ dán cửa ngày Tết
    for s in (1, -1):
        tam(k, "#a32a22", s * .33, 1.75, 2.68, .2, .3)
for x in (-4.6, -1.7, 1.7, 4.6):  # cột hiên gỗ kê đá
    with k.chat("da"):
        k.tien("#8d877b", [(.38, .2), (.5, .2), (.56, .14)], 7, tam=(x, 3.55))
    with k.chat("go-tron"):
        k.ong("#5b4634", [(x, .55, 3.55), (x, 3.62, 3.55)], .1, 6)
with k.chat("go-tron"):
    k.hop("#5b4634", 0, 3.6, 3.55, 10.1, .16, .14, vat=.015)
    ong_tre(k, (-4.6, 3.28, 3.6), (4.6, 3.28, 3.6), .035)
    for x in (-4.6, -1.7, 1.7, 4.6):
        k.hop("#5b4634", x, 3.75, 3.1, .1, .12, 1.4, vat=.01)
mai_hai_doc(k, 10.4, 8.2, 2.95, 3.55, "#67645e", hang=13)
with k.chat("dat-nung"):  # ngô treo hiên thành chùm
    for i in range(16):
        x = -4.2 + i * .53
        if abs(x) > .9:
            for q in range(4):
                a = q * 1.6
                k.ong("#d19a2c", [(x + math.sin(a) * .03, 3.24, 3.6 + math.cos(a) * .03), (x + math.sin(a) * .06, 3.08, 3.6 + math.cos(a) * .06), (x + math.sin(a) * .05, 2.94 - .03 * q, 3.6 + math.cos(a) * .05)], [.012, .032, .014], 4, lech=.25)
    k.tien("#6d4a35", [(.4, .24), (.65, .36), (1.0, .36), (1.22, .24), (1.26, .28)], 10, tam=(3.4, 3.2))
k.bam_bui = .5
# lưng nhà
for x in (-2.5, 2.5):
    so_sau(k, x, 2.35, -2.88, .65, .6, "song", c="#4b382a", nguong="#4b382a")
cua_sau(k, 0, .4, -2.88, .95, 1.9, c="#4b382a", canh="#5d4532", bac=None)
nhe_xong(k)

k = Khoi("nha-san-nhe")  # nhà sàn dựng nhẹ để đặt nhiều căn
k.mau_san = {"tuong": "#a8967c"}
COT_, VAN_ = "#5b4634", "#80674c"
for x in (-3.5, 0, 3.5):
    for z in (-2.6, 2.6):
        with k.chat("da"):
            k.tien("#8d877b", [(-.05, .27), (.08, .28), (.15, .18)], 6, tam=(x, z))
        with k.chat("go-tron"):
            k.ong(COT_, [(x, .1, z), (x + .03, 1, z), (x, 2.0, z)], [.17, .15, .16], 6, lech=.1)
with k.chat("go-tron"):
    for z in (-2.6, 2.6):
        k.hop(COT_, 0, 1.86, z, 8.3, .18, .16, vat=.015)
    for i in range(16):
        que(k, VAN_, -3.94 + i * .525, 2.06, gz.uniform(-.04, .04), .505, .1, 6.6, lech=.2)
LO = [(.85, 1.85, 1.0, 1.9), (3.05, 4.35, 0, 2.05), (5.55, 6.55, 1.0, 1.9)]
for a, b, lo in (((-3.7, 1.8), (3.7, 1.8), LO), ((3.7, 1.8), (3.7, -3), ()), ((3.7, -3), (-3.7, -3), ()), ((-3.7, -3), (-3.7, 1.8), ())):
    dat, ry = tuong(k, a, b, 2.55, .08, 2.1, lo, "#ffffff", "go", "tuong", oc=1.2)
que(k, TOI, 0, 3.3, -.65, 7.1, 2.3, 4.6)
with k.chat("go-tron"):
    for x in (-3.7, -1.5, 1.5, 3.7):  # nẹp vách
        k.hop(COT_, x, 3.3, 1.86, .12, 2.5, .08, vat=.01)
    for s in (1, -1):
        k.hop(COT_, 3.76 * s, 4.2, -.6, .05, .1, 4.8, vat=.01).hop(COT_, 3.76 * s, 2.6, -.6, .05, .1, 4.8, vat=.01)
        x = s * 2.35
        for q in (1, -1):
            k.hop(COT_, x + q * .5, 3.55, 1.84, .08, 1.0, .12, vat=.01).hop(COT_, x, 3.55 + q * .46, 1.84, .94, .08, .12, vat=.01)
        for i in range(5):
            que(k, "#6f573f", x - .32 + i * .16, 3.55, 1.82, .035, .86, .035)
        with k.tai(s * .62, 2.12, 1.9, ry=s * .4):
            k.hop("#6f573f", -s * .29, 1.0, 0, .56, 1.95, .04, vat=.006)
    for x in (-4.0, 4.0):
        k.ong(COT_, [(x, 2.1, 3.15), (x, 4.3, 3.15)], .08, 5)
    k.ong(COT_, [(-4.1, 4.25, 3.15), (4.1, 4.25, 3.15)], .065, 5)
    for x0, x1 in ((-4.0, 1.85), (3.35, 4.0)):  # lan can hở chỗ cầu thang
        for y in (2.45, 2.8):
            k.ong("#8d7a58", [(x0, y, 3.2), (x1, y, 3.2)], .032, 5, lech=.1)
        for i in range(max(2, int((x1 - x0) / .33)) + 1):
            que(k, "#8d7a58", x0 + i * (x1 - x0) / max(2, int((x1 - x0) / .33)), 2.45, 3.2, .035, .7, .035, lech=.15)
    for i in range(6):
        k.hop(VAN_, 2.6, .22 + i * .3, 4.42 - i * .21, 1.3, .055, .26, vat=.008, lech=.15)
    for s in (1, -1):
        k.hop(COT_, 2.6 + s * .68, 1.03, 3.86, .07, .15, 2.35, rx=.96, vat=.01)
mai_la(k, 10, 8.2, 3.05, 4.2, 4.32, 5, buoc=.33)
# lưng nhà
for x in (-1.9, 1.9):
    so_sau(k, x, 3.45, -3.04, .95, .8, "van", c=COT_, canh="#6d5640", nguong=COT_)
nhe_xong(k)

k = Khoi("nha-rong")  # nhà rông cao vút
for x in (-4, -1.4, 1.4, 4):
    for z in (-2.6, 2.6):
        k.tru(GO_SAM, x, 1.2, z, .2, .24, 2.5, 6)
hop_nhe(k, "#9a6a40", 0, 2.5, 0, 10.6, .24, 7, day=True)
hop_nhe(k, "#a8713d", 0, 3.7, 0, 9.4, 2.2, 5.4)
hop_nhe(k, "#4a2a1c", 0, 3.6, 2.74, 1.5, 2, .06)
for i in range(10):
    hop_nhe(k, ("#c9543a", "#f4e3b8", "#22252b")[i % 3], -4.3 + i * .95, 4.6, 2.74, .5, .24, .05, day=True)
for t in range(8):
    a, b = t / 8, (t + 1.1) / 8
    f = lambda u: (5.8 * (1 - u) + 5.2 * u - 1.6 * math.sin(u * 3.1), 3.9 * (1 - u) ** .8 + .1, 4.6 + 9.4 * u)
    V = [v for u in (a, min(1, b)) for (X, Z, Y) in (f(u),) for v in ((-X, Y, Z), (X, Y, Z), (X, Y, -Z), (-X, Y, -Z))]
    k.them(V, [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], np.array([mau(TRANH2) * .8] * 4 + [mau(TRANH)] * 4))
for i in range(15):
    hop_nhe(k, ("#c9543a", "#22252b")[i % 2], -4.9 + i * .7, 14.4, 0, .16, .9, .08)
cau_thang(k, 0, 3.4, 2.5, 1.8, 6)
nhe_xong(k, ao=1.8)

k = Khoi("coi-nuoc")  # cọn nước tre, phần quay
for s in (-.32, .32):
    with k.chat("go-tron"):
        k.vanh("#9a8450", 0, 0, s, 2.58, .035, rx=math.pi / 2, canh=20, ngang=4).vanh("#8a7446", 0, 0, s, 2.05, .025, rx=math.pi / 2, canh=16, ngang=4)
    for i in range(18):  # nan hoa đan chéo từ trục ra vành
        a = i * TAU / 18
        b = a + (.16 if i % 2 else -.16)
        ong_tre(k, (math.cos(a) * .12, math.sin(a) * .12, s * .55), (math.cos(b) * 2.62, math.sin(b) * 2.62, s), .026, "#a08a52", dot=3)
with k.chat("go-tron"):
    k.ong("#5b4634", [(0, 0, -.45), (0, 0, .45)], .13, 8)
    for z in (-.2, .2):
        k.vanh("#4a3a2c", 0, 0, z, .14, .025, rx=math.pi / 2, canh=10, ngang=4)
for i in range(18):
    a = i * TAU / 18
    with k.tai(math.cos(a) * 2.42, math.sin(a) * 2.42, 0, rz=a):
        with k.chat("tranh"):  # phên tre hứng nước
            k.hop("#a8925e", 0, 0, 0, .46, .025, .6, vat=.004, lech=.2)
        with k.chat("go-tron"):
            que(k, "#8a7446", -.2, .02, 0, .03, .03, .76)
            que(k, "#8a7446", .2, .02, 0, .03, .03, .76)
    with k.tai(math.cos(a + .17) * 2.52, math.sin(a + .17) * 2.52, .1, rz=a + .17, ry=0):  # ống bương múc nước, miệng nghiêng
        with k.chat("go-tron"):
            k.ong("#7f8a48", [(0, -.24, -.22), (0, .0, 0), (0, .24, .22)], .05, 6, lech=.2)
nhe_xong(k, tia=8, dat=False)

k = Khoi("cot-co")  # cột cờ Lũng Cú: bệ đá bậc, thân tám cạnh, mặt trống đồng quanh chân
with k.chat("da"):
    for y, h, r in ((0, .34, 6), (.34, .33, 5.55), (.67, .33, 5.1), (1.0, .5, 4.7), (1.5, .5, 4.2)):
        da_giac(k, "#a39d90", [(y, r + .1), (y + h - .06, r + .1), (y + h, r + .06)], lech=.03)
    da_giac(k, "#b3ada0", [(2, 3.85), (2.5, 3.85), (2.55, 3.7), (2.8, 3.1)], lech=.03)
with k.chat("vua-min"):
    da_giac(k, "#cfc5ae", [(2.8, 2.7), (3.1, 2.7), (3.2, 2.55), (6.9, 2.36), (7.0, 2.5), (7.25, 2.5), (7.35, 2.32), (11.6, 2.04), (11.75, 2.3), (12.0, 2.36), (12.1, 2.62), (12.25, 2.62), (12.25, 2.45)], lech=.02)
    for i in range(8):  # lan can đỉnh tháp
        a, b = (i - .5) * TAU / 8, (i + .5) * TAU / 8
        P = [(math.sin(q) * 2.45, 0, math.cos(q) * 2.45) for q in (a, b)]
        k.tru("#c4b9a2", P[0][0], 12.6, P[0][2], .1, .12, .75, 6)
        k.ong("#d5ccb8", [(P[0][0], 12.92, P[0][2]), (P[1][0], 12.92, P[1][2])], .06, 4)
        k.ong("#d5ccb8", [(P[0][0], 12.6, P[0][2]), (P[1][0], 12.6, P[1][2])], .04, 4)
with k.chat("dong"):  # mặt trống đồng Đông Sơn
    for i in range(8):
        a = i * TAU / 8
        with k.tai(math.sin(a) * 2.36, 4.95, math.cos(a) * 2.36, ry=a):
            with k.tai(0, 0, 0, rx=math.pi / 2 - .05):
                k.tien("#86663a", [(-.12, .84), (.03, .86), (.07, .83), (.07, .74), (.04, .72), (.04, .5), (.065, .48), (.065, .42), (.04, .4), (.04, 0)], 12)
                with k.chi("gan"):
                    V = [(math.sin(q * TAU / 24) * (.34, .12)[q % 2], .06, math.cos(q * TAU / 24) * (.34, .12)[q % 2]) for q in range(24)]
                    k.them(V, [list(range(24))], "#b08c50")  # ngôi sao mười hai cánh
                    for q in range(18):
                        b = q * TAU / 18
                        with k.tai(math.sin(b) * .61, .05, math.cos(b) * .61, ry=b):
                            que(k, "#a58148", 0, 0, 0, .1, .03, .05)
with k.chat("be-tong"):  # bậc lên bệ
    for i in range(8):
        k.hop("#aaa497", 0, .125 + i * .25, 5.95 - i * .3, 2.2, .25, .34, vat=.015)
with k.chat("thep"):
    k.ong("#c9ced0", [(0, 12.2, 0), (0, 18, 0), (0, 24.8, 0)], [.13, .1, .065], 8).cau("#d6b45a", 0, 24.88, 0, .12, muc=1)
    k.tien("#b5babc", [(12.2, .3), (12.35, .3), (12.4, .16)], 8)
    with k.chi("gan"):
        k.ong("#8c9194", [(.16, 13.2, .05), (.12, 24.6, .03)], .012, 4)
nhe_xong(k)

k = Khoi("co-to")  # cờ đỏ sao vàng, vải gợn nhẹ, mép trái giữ phẳng để buộc cột
SONG = lambda x: .13 * (x / 7.5) * math.sin(x * 1.5 + .4)
with k.chat("vai"):
    luoi(k, lambda u, v: mau("#b81d1e") * (1 - .16 * math.cos(u * 11.2 + .4) * u), lambda u, v: (u * 7.5, (v - .5) * 5 - .05 * math.sin(u * 3), SONG(u * 7.5) + .03 * u * math.sin(v * 5)), 20, 5, hai=True, uv=(7.5, 5))
    for f in (.02, -.02):  # sao chia nhỏ từ tâm để ôm theo nếp vải
        V, F = [], []
        for i in range(10):
            a, b = [(q * TAU / 10, (1.5, .573)[q % 2]) for q in (i, i + 1)]
            T = [(3.75, 0)] + [(3.75 + math.sin(q) * r * t, math.cos(q) * r * t) for t in (.5, 1) for q, r in (a, b)]
            n0 = len(V)
            V += [(x, y - .05 * math.sin(x / 7.5 * 3), SONG(x) + .03 * x / 7.5 * math.sin((y / 5 + .5) * 5) + f) for x, y in T]
            Q = [[0, 2, 1], [1, 2, 4, 3]]
            F += [[n0 + q for q in (w if f > 0 else w[::-1])] for w in Q]
        k.them(V, F, "#e8bd2c")
    k.hop("#e6e0d2", .05, 0, 0, .1, 4.98, .03, vat=.004)
k.xong(dam=0, dat=False)

k = Khoi("cap-treo")  # cabin cáp treo kiểu mới: vỏ bo góc, kính vòng quanh, cửa trượt, tay treo
k.mau_san = {"mau": "#b03a2e"}
with k.o("mau"), k.chat("son"):
    vo_dung(k, "#ffffff", [(-3.2, .8, .6), (-3.12, .98, .74), (-2.9, 1.08, .83), (-2.3, 1.13, .88), (-2.26, 1.1, .85)], 5, 28)
    vo_dung(k, "#ffffff", [(-1.14, 1.1, .85), (-1.1, 1.13, .88), (-.98, 1.08, .82), (-.9, .9, .66), (-.87, .5, .4)], 5, 28)
with k.chat("kinh"):
    vo_dung(k, "#5f7f8a", [(-2.27, 1.085, .835), (-1.7, 1.1, .85), (-1.13, 1.06, .81)], 5, 28, dau=False)
with k.chat("cao-su"):
    for y in (-2.255, -1.15):
        vo_dung(k, "#1c1e20", [(y - .02, 1.1, .85), (y - .01, 1.125, .872), (y + .02, 1.125, .872), (y + .03, 1.09, .84)], 5, 28, dau=False)
    for x in (-.02, .02):  # khe cửa trượt
        for z in (.862, -.862):
            que(k, "#1c1e20", x, -1.7, z, .012, 1.1, .02)
    for y in (-2.75,):  # nẹp cao su chống va
        vo_dung(k, "#25282a", [(y - .05, 1.12, .855), (y - .03, 1.148, .89), (y + .03, 1.148, .895), (y + .05, 1.12, .87)], 5, 28, dau=False)
with k.chat("thep"):
    for x in (-.62, .62):
        for z in (.858, -.858):
            que(k, "#aab0b3", x, -1.7, z, .05, 1.12, .02)
    for z in (.4, -.4):
        for x in (1.1, -1.1):
            que(k, "#aab0b3", x, -1.7, z, .02, 1.12, .05)
    k.hop("#8d9497", 0, -.88, 0, .7, .06, .4, vat=.01)
    for s in (1, -1):
        k.hop("#8d9497", s * .22, -.78, 0, .06, .2, .16, vat=.01)
    k.ong("#c2c7c9", [(0, -.76, 0), (.02, -.66, 0), (.26, -.5, 0), (.3, -.3, 0), (.24, -.1, 0), (.1, -.03, 0)], [.06, .055, .055, .055, .05, .05], 8)
    k.ong("#9aa1a4", [(-.26, -.76, 0), (.26, -.76, 0)], .05, 8)
    k.hop("#6f777b", 0, -.02, 0, .34, .1, .14, vat=.015)
    for s in (1, -1):
        k.tru("#565d61", s * .1, .0, 0, .045, .045, .08, 8)
    with k.chi("gan"):
        for x in (-.45, .45):
            k.ong("#aab0b3", [(x, -2.6, .9), (x, -2.6, .92), (x, -2.35, .9)], .012, 4)
with k.chat("nhua"):  # ghế ngồi thấy qua kính
    for s in (1, -1):
        k.hop("#3a4044", s * .75, -2.22, 0, .4, .1, 1.3, vat=.03).hop("#3a4044", s * .95, -1.95, 0, .08, .45, 1.3, vat=.03)
nhe_xong(k, tia=8, dat=False)

k = Khoi("tru-cap")  # trụ thép ống cao 14 m, xà ngang và dàn puli
with k.chat("be-tong"):
    k.hop("#a5a196", 0, .2, 0, 1.6, .4, 1.6, vat=.04)
with k.chat("son"):
    k.tien("#a9b2b4", [(.4, .7), (.46, .7), (.48, .5), (5, .44), (5.03, .5), (5.15, .5), (5.18, .43), (9.6, .36), (9.63, .42), (9.75, .42), (9.78, .35), (13.7, .29), (13.72, .4), (13.8, .4)], 10)
    k.hop("#8b979b", 0, 13.95, 0, 4.9, .34, .4, vat=.03)
    for s in (1, -1):
        k.ong("#8b979b", [(s * .2, 12.9, 0), (s * 1.7, 13.8, 0)], .09, 6)
        k.hop("#5d686c", s * 2.3, 13.7, 0, .14, .24, 1.6, vat=.02)
        k.ong("#8b979b", [(s * 2.3, 14.1, -.6), (s * 2.3, 14.2, 0), (s * 2.3, 14.1, .6)], .03, 5)
with k.chat("cao-su"):
    for s in (1, -1):
        for i in range(4):
            with k.tai(s * 2.42, 13.62, -.6 + i * .4, rz=math.pi / 2):
                k.tien("#2a2d2f", [(-.05, .17), (-.03, .18), (-.02, .14), (.02, .14), (.03, .18), (.05, .17)], 9)
with k.chat("thep"):
    for i in range(8):
        a = i * TAU / 8
        k.tru("#6f7679", math.sin(a) * .6, .5, math.cos(a) * .6, .03, .03, .1, 5)
    with k.chi("gan"):  # thang leo
        for s in (1, -1):
            k.ong("#8f9699", [(s * .2, .6, .72), (s * .2, 13.5, .5)], .02, 4)
        for i in range(32):
            y = .8 + i * .4
            que(k, "#8f9699", 0, y, .72 - (y - .6) / 12.9 * .22, .4, .025, .025)
        for y in (3, 7, 11):
            que(k, "#8f9699", 0, y, .52, .06, .05, .35)
nhe_xong(k, tia=8)

k = Khoi("ga-cap")  # nhà ga cáp treo: mái ngói, bánh đà lớn, cabin trực, lan can
with k.chat("da"):
    k.hop("#9b9588", 0, .3, 0, 12.9, .6, 9.9, vat=.03, chia=1.5)
with k.chat("gach-san"):
    k.hop("#9a5f45", 0, .69, 0, 13, .2, 10, vat=.02, chia=1.6)
with k.chat("be-tong"):
    for i in range(3):
        k.hop("#aaa497", 0, .1 + i * .2, 5.36 - i * .16, 3.2, .2, .5, vat=.015)
for x in (-5.6, 5.6):
    for z in (-4, 0, 4):
        with k.chat("da"):
            k.tien("#a9a396", [(.79, .46), (.95, .46), (1.02, .36), (1.12, .34)], 10, tam=(x, z))
        with k.chat("go-tron"):
            k.ong("#7a2e22", [(x, 1.1, z), (x, 3.4, z), (x, 5.6, z)], [.27, .27, .24], 8)
with k.chat("go-tron"):
    for z in (-4, 4):
        k.hop("#6a2a20", 0, 5.3, z, 12, .34, .2, vat=.02)
    for x in (-5.6, 5.6):
        k.hop("#6a2a20", x, 5.3, 0, .2, .34, 8.8, vat=.02)
    for x in (-2.8, 0, 2.8):
        k.hop("#5a2820", x, 5.45, 0, .16, .24, 8.6, vat=.015)
dat, _ = tuong(k, (-5.5, -3.9), (5.5, -3.9), 4.4, .3, .79, [(1.2, 3.0, 1.1, 2.7), (4.6, 6.4, 1.1, 2.7), (8.0, 9.8, 1.1, 2.7)], "#d8c7a0", "voi", oc=.9)
for u in (2.1, 5.5, 8.9):
    cua_so(k, *dat(u, 1.9), 1.8, 1.6, 0, c="#5a2820", chat="go-tron", sang=.6)
with k.chat("son"):  # máy kéo cáp
    k.vanh("#3f6a7a", 0, 4.4, 0, 1.6, .14, canh=20, ngang=6)
    for i in range(6):
        a = i * TAU / 6
        k.ong("#3f6a7a", [(math.sin(a) * .2, 4.4, math.cos(a) * .2), (math.sin(a) * 1.55, 4.4, math.cos(a) * 1.55)], .07, 5)
    k.hop("#c2a43a", 0, 5.0, 0, .9, .7, 1.4, vat=.05)
    for x in (-1.75, 1.75):
        k.hop("#6b777b", x, 4.95, 0, .22, .3, 8, vat=.02)
with k.chat("thep"):
    k.tru("#8a9194", 0, 4.6, 0, .22, .22, .6, 8)
    for s in (1, -1):
        k.ong("#4b5256", [(s * 1.62, 4.4, 0), (s * 1.62, 4.4, 5.6)], .03, 5)
with k.chat("son"):  # buồng điều khiển
    k.hop("#d9d6cb", -4.1, 1.35, -2.4, 2, 1.1, 1.9, vat=.02).hop("#6b777b", -4.1, 3.12, -2.4, 2.2, .12, 2.1, vat=.02)
    for sx in (1, -1):
        for sz in (1, -1):
            que(k, "#d9d6cb", -4.1 + sx * .96, 2.45, -2.4 + sz * .91, .08, 1.25, .08)
with k.chat("kinh"):
    que(k, "#5f7f8a", -4.1, 2.45, -2.4, 1.86, 1.2, 1.76)
for a, b in (((-5.3, 4.5), (-1.7, 4.5)), ((1.7, 4.5), (5.3, 4.5))):
    lan_can(k, a, b, 1.0, .79, "sat")
with k.chat("dat-nung"):
    mai_ngoi(k, 14.4, 11.4, 2.4, 8, 5.4, up=.9, cot=.52, hang=7, c1="#7d5341", o="goc", dau_dao=.7, bo="#a39a88")
nhe_xong(k)

# ===== CHÙA NÚI =====
k = Khoi("thap-chua")  # bảo tháp 7 tầng
for i in range(7):
    r, y = 4 - i * .42, i * 3.1
    k.tien("#e3bf92", [(y, r), (y + 2.5, r * .97)], 8, dau=False)
    for j in range(8):
        a = (j + .5) * TAU / 8
        if j % 2 == 0:
            with k.o("den"):
                tam(k, "#7a2a1c", math.sin(a) * r * .93, y + 1.2, math.cos(a) * r * .93, r * .34, 1.5, ry=a)
    k.tien("#a8412a", [(y + 2.4, r + .2), (y + 2.45, r + .9), (y + 3.1, r * .9)], 8, dau=False)
    for j in range(8):
        a = j * TAU / 8
        k.ong("#d9c39a", [(math.sin(a) * (r + .6), y + 2.55, math.cos(a) * (r + .6)), (math.sin(a) * (r + 1.3), y + 2.9, math.cos(a) * (r + 1.3))], [.09, .03], 4)
k.tien("#e0ae2c", [(21.7, 1.2), (22.6, .8), (23, .4), (24.5, .2), (25.5, .02)], 10)
nhe_xong(k)
k = Khoi("chua")
hop_nhe(k, "#b9b1a2", 0, .5, 0, 18, 1, 13)
for i in range(4):
    hop_nhe(k, "#b9b1a2", 0, .125 + i * .25, 7.8 - i * .4, 6, .25, .5)
hop_nhe(k, "#9a3a28", 0, 2.9, -1, 14, 3.8, 8)
for x in (-6, -2.2, 2.2, 6):
    k.tien("#7a2018", [(1, .28), (4.9, .24)], 8, tam=(x, 5))
for x in (-4.4, 0, 4.4):
    hop_nhe(k, "#5a2e16", x, 2.6, 3.06, 3, 3, .1)
    o_kinh(k, x, 2.8, 3.13, 2.2, 2, sang=1)
mai_ngoi(k, 19.5, 14.5, 2.4, 13, 5, up=1.2, cot=.8, hang=4, c1="#a8492e", o="goc", dau_dao=1, bo="#d9c39a")
hop_nhe(k, "#9a3a28", 0, 7.5, 0, 10, 1.2, 5)
mai_ngoi(k, 13, 8, 2.2, 8, 8, up=1, cot=.8, hang=3, c1="#a8492e", o="goc", dau_dao=.9, bo="#d9c39a")
# lưng nhà
for x in (-4.4, 0, 4.4):
    so_sau(k, x, 2.9, -5, 1.9, 1.5, "song", c="#5a2e16", chat="go", nguong="#b9b1a2")
hop_nhe(k, "#b9b1a2", 0, 1.25, -5.03, 14.1, .5, .1)
nhe_xong(k, ao=1.8)
k = Khoi("tuong-phat")
k.tien("#c9b8a0", [(0, 5.5), (1.2, 5.2), (1.3, 4.4), (2, 4.2)], 16)
for i in range(16):
    a = i * TAU / 16
    k.la("#f0c9c4", (math.sin(a) * 3.6, 2, math.cos(a) * 3.6), (math.sin(a), 1.2, math.cos(a)), 1.7, 1.5, "#ffffff", .2, len_=(math.sin(a), 0, math.cos(a)))
W_ = "#f4f1ea"
k.nan([((0, 3.4, .5), (3.4, 1.0, 2.4), 0, W_), ((0, 5.6, 0), (1.9, 2.4, 1.5), 0, W_), ((-1.7, 5, .5), (.6, 1.7, .8), .2, W_), ((1.7, 5, .5), (.6, 1.7, .8), -.2, W_), ((0, 4.3, 1.7), (1, .4, .6), 0, W_), ((0, 8.6, .1), (1.05, 1.3, 1.1), 0, W_), ((0, 9.9, 0), (.45, .5, .45), 0, W_)], .16, 6, .4)
nhe_xong(k, ao=2)

# ===== ĐỒI CHÈ =====
def hang_cay(k, L, cao, day, loai, n, co_, sac, tron_=.5, go=.05, m=13, muc_xa=1.0, buoc=0):
    """Hàng cây cắt tỉa: lõi tối gợn sóng, ngoài phủ thẻ lá; bản xa chỉ còn lõi. buoc: khoảng cách giữa các gốc, tán nhô lên theo từng gốc."""
    g = cay_that.g
    t, a = np.linspace(-L / 2, L / 2, m), np.linspace(-.16, math.pi + .16, 8)
    f = lambda x, b: np.stack([x, cao * (.24 + .72 * np.sign(np.sin(b)) * np.abs(np.sin(b)) ** tron_), day * np.sign(np.cos(b)) * np.abs(np.cos(b)) ** tron_], -1) * (np.stack([1 + 0 * x, 1 + (.16 * np.cos(x * TAU / buoc) - .1 if buoc else 0 * x), 1 + (.16 * np.cos(x * TAU / buoc) - .1 if buoc else 0 * x)], -1))
    X, B = np.meshgrid(t, a, indexing="ij")
    V = f(X, B) + g.normal(0, go, (*X.shape, 3)) * (0, 1, 1)
    F = [[i * 8 + j, i * 8 + 8 + j, i * 8 + 9 + j, i * 8 + j + 1] for i in range(m - 1) for j in range(7)]
    F += [list(range(8)), list(range(8 * m - 8, 8 * m))[::-1]]
    tb = mau(loai[2])
    C = tron(tb * .35, tb * 1.1, np.clip(V[..., 1] / cao, 0, 1).ravel() ** 1.5) * g.uniform(.8, 1.2, (8 * m, 1))
    with k.chat("phang"):
        with k.chi("gan"):
            k.them(V.reshape(-1, 3) * (1, .88, .85), F, C * .55)
        with k.chi("xa"):
            k.them(V.reshape(-1, 3) * (1, 1.02, 1.05), F, C * 1.2)
    x, b = g.uniform(-L / 2 + co_ * .2, L / 2 - co_ * .2, n), g.uniform(-.1, math.pi + .1, n)
    P = f(x, b)
    N = P - np.stack([x, 0 * x + cao * .35, 0 * x], 1)
    the(k, P, dv(N) + g.normal(0, .35, (n, 3)) + UP * .2, co_ * g.uniform(.8, 1.2, n), loai, nhuom(sac, n) * (1.35 * (.55 + .5 * np.clip(P[:, 1:2] / cao, 0, 1)) * g.uniform(.85, 1.12, (n, 1))), np.stack([x, 0 * x, 0 * x], 1))
    return f


k = bat_dau("luong-che")  # một luống chè dài 6 m, mặt trên hái phẳng, búp non sáng màu
hang_cay(k, 6, .74, .42, NHO, 260, .34, ("#c8d8a4", "#fbffcc"), .45)
for x in np.arange(-2.7, 2.8, .6):
    ong(k, "#6a5442", [(x, -.04, 0), (x + .04, .4, .03)], [.035, .02], 5, 2, xa=False)
xong(k, ao=.35, xa=260)
rng.uniform(size=108)  # giữ nguyên dãy ngẫu nhiên của các mẫu sau
k = Khoi("coi-xay")  # cối xay gió: chân đá, thân vữa bong lộ gạch, chóp lợp ván
with k.chat("da"):
    k.tien("#8d877a", [(0, 2.6), (.15, 2.6), (1.25, 2.42), (1.35, 2.46), (1.45, 2.4)], 14, lech=.05)
with k.chat("voi"):
    k.tien("#d6cbb2", [(1.45, 2.3), (3, 2.16), (4.6, 2.0), (6.2, 1.83), (7.6, 1.68)], 16, dau=False)
with k.chat("go-tron"):
    k.tien("#5b4634", [(7.6, 1.72), (7.7, 1.86), (7.85, 1.86), (7.95, 1.7)], 14)
    for i in range(14):
        a = i * TAU / 14
        with k.tai(math.sin(a) * 1.74, 7.5, math.cos(a) * 1.74, ry=a):
            k.hop("#4e3c2d", 0, 0, 0, .12, .22, .3, vat=.01)
    for r in range(8):  # chóp ván lợp so le
        r0, r1, y0, y1 = 1.95 - r * .235, 1.95 - (r + 1.25) * .235, 7.95 + r * .25, 7.95 + (r + 1.25) * .25
        n = max(7, 22 - r * 2)
        for i in range(n):
            a, b = (i + r * .5) * TAU / n, (i + r * .5 + .97) * TAU / n
            r1_ = max(.02, r1)
            k.them([(math.sin(a) * r0, y0 + .04, math.cos(a) * r0), (math.sin(b) * r0, y0 + .04, math.cos(b) * r0), (math.sin(b) * r1_, y1, math.cos(b) * r1_), (math.sin(a) * r1_, y1, math.cos(a) * r1_)], [[0, 1, 2, 3]], mau("#7a5a42") * gz.uniform(.7, 1.15))
    k.ong("#5b4634", [(0, 9.75, 0), (0, 10, 0)], [.09, .03], 6)
    k.tien("#3f3025", [(7.95, 1.8), (9.9, .05)], 14, dau=False)
def cua_thap(y, w, h, c):  # lỗ cửa có khung gỗ nhô khỏi thân tròn
    z = 2.42 - y * .108
    que(k, TOI, 0, y, z - .1, w, h, .24)
    with k.chat("go-tron"):
        for s in (1, -1):
            k.hop("#5b4634", s * (w / 2 + .05), y, z, .12, h + .2, .3, vat=.012).hop("#5b4634", 0, y + s * (h / 2 + .05), z, w, .12, .3, vat=.012)
for y in (4, 6.2):
    cua_thap(y, .7, .95, 0)
    z = 2.42 - y * .108
    with k.o("den"), k.chat("kinh"):
        tam(k, KINH[2], 0, y, z + .04, .7, .95)
    with k.chat("go-tron"):
        que(k, "#5b4634", 0, y, z + .06, .04, .95, .03), que(k, "#5b4634", 0, y, z + .06, .7, .04, .03)
cua_thap(1.25, 1.15, 2.2, 0)
with k.chat("go-tron"):
    for i in range(5):
        k.hop("#6b4a32", -.46 + i * .23, 1.25, 2.34, .222, 2.18, .06, vat=.008, lech=.2)
    for y in (.6, 1.9):
        k.hop("#3f3a36", -.1, y, 2.39, .9, .07, .03, vat=.005)
with k.chat("da"):
    k.hop("#99938a", 0, .1, 2.45, 1.6, .2, .3, vat=.03)
nhe_xong(k)

k = Khoi("coi-canh")  # bốn cánh cối: xương gỗ mắt cáo, căng vải buồm
with k.chat("go-tron"):
    k.ong("#4e3c2d", [(0, 0, -.28), (0, 0, .2)], [.24, .2], 8).cau("#4a4744", 0, 0, .2, .13, .13, .08, 1)
for i in range(4):
    with k.tai(0, 0, 0, rz=i * math.pi / 2):
        with k.chat("go-tron"):
            k.ong("#5b4634", [(0, 0, 0), (0, 3, 0), (0, 5.6, 0)], [.13, .1, .06], 5)
            for x in (.55, 1.08):
                que(k, "#7a604a", x, 3.35, .05, .045, 4.2, .045)
            for j in range(12):
                que(k, "#7a604a", .45, 1.3 + j * .373, .05, 1.3, .04, .04, lech=.15)
        with k.chat("vai"):  # vải phồng nhẹ giữa các nan
            luoi(k, "#ddd2ba", lambda u, v: (.06 + u * 1.0, 1.35 + v * 3.95, .1 + .05 * math.sin(u * math.pi) * (.6 + .4 * abs(math.sin(v * math.pi * 6)))), 3, 12, hai=True, uv=(1, 4))
k.xong(dam=0, dat=False)

# ===== RỪNG THÁP CỔ =====
def thap_cham(k, w, h, tang, do=1.0):
    G, G2 = "#a85a3a", "#8f4a30"
    y = 0
    hop_nhe(k, G2, 0, .5, 0, w * 1.25, 1, w * 1.25)
    y, r, cao = 1, w, h * .5
    for t in range(tang):
        hop_nhe(k, G, 0, y + cao / 2, 0, r, cao, r, tren=(.97, .97))
        for m in range(4):
            with k.tai(0, 0, 0, ry=m * math.pi / 2):
                for u in (-.36, -.18, .18, .36):
                    hop_nhe(k, G2, u * r, y + cao / 2, r / 2 + .02, r * .07, cao, .24)
                hop_nhe(k, "#5a2e20" if m == 0 and t == 0 else G2, 0, y + cao * .4, r / 2 + .1, r * .26, cao * .72, .3)
                k.tien(G, [(y + cao * .74, r * .2, .3), (y + cao * .95, r * .08, .3), (y + cao * 1.08, .02, .2)], 8, tam=(0, r / 2 + .1))
        hop_nhe(k, G2, 0, y + cao + .15, 0, r * 1.12, .3, r * 1.12)
        for sx in (1, -1):
            for sz in (1, -1):
                k.tien(G, [(y + cao + .3, r * .09), (y + cao + r * .22, r * .06), (y + cao + r * .36, .01)], 6, tam=(sx * r * .46, sz * r * .46))
        y += cao + .3
        r *= .74
        cao *= .62
    k.tien("#c98a5c", [(y, r * .5), (y + r * .5, r * .42), (y + r * 1.1, .02)], 8)
    for i in range(16):  # cỏ mọc trên tháp
        a = rng.uniform(0, TAU)
        k.la("#4f9a3c", (math.cos(a) * w * .5, rng.uniform(1, h), math.sin(a) * w * .5), (math.cos(a), .8, math.sin(a)), .8, .3, "#8fce52", .4, dot=2)


for ten, w, h, t in (("thap-cham-1", 7, 13, 4), ("thap-cham-2", 4.6, 8, 3)):
    k = Khoi(ten)
    thap_cham(k, w, h, t)
    nhe_xong(k)
k = Khoi("tuong-do")  # tường gạch đổ
gv = np.random.default_rng(14)
with k.chat("gach"):  # tường xây gạch, đầu tường sứt từng bậc
    H = np.interp(np.arange(18) / 2, range(9), (2.4, 2.9, 2.6, 1.8, 1.2, 1.5, .8, .5, .3)) + gv.uniform(-.16, .16, 18)
    H[3] = 2.9
    for i, h in enumerate(H):
        hop_nhe(k, "#96604a", -3.825 + i * .45, h / 2, 0, .45, h, .42, lech=.08)
with k.chat("voi"):  # mảng vữa trát còn sót
    for x, y, w, h in ((-3.3, .75, 1.35, 1.5), (-2.3, .5, .8, 1.0), (-3.55, 1.75, .8, .6), (-.7, .4, 1.3, .8)):
        for q in (1, -1):
            hop_nhe(k, "#b9ae98", x, y, q * .215, w, h, .03, rz=gv.uniform(-.05, .05))
with k.chat("dat-nung"):  # gạch rời trên đầu tường và dưới đất
    for i in range(1, 17, 2):
        k.hop("#96543c", -3.825 + i * .45 + gv.uniform(-.1, .1), H[i] + .032, gv.uniform(-.08, .08), .21, .065, .1, ry=gv.uniform(-.5, .5), vat=.005, lech=.15)
    for i in range(26):
        k.hop("#8c5039", gv.uniform(-3, 4), .05, .3 + abs(gv.normal(0, .55)), .21, .065, .1, rx=gv.uniform(-.5, .5), ry=gv.uniform(0, 3), rz=gv.uniform(-.4, .4), vat=.005, lech=.2)
with k.chat("gach"):  # tảng tường vỡ
    for i in range(3):
        hop_nhe(k, "#8c5a45", gv.uniform(-2, 3.4), .16, gv.uniform(.9, 1.7), .6, .36, .42, ry=gv.uniform(0, 3), rx=.15, lech=.1)
[rng.uniform(0, 1) for _ in range(21)]  # giữ nhịp số ngẫu nhiên cho các mẫu sau
nhe_xong(k, tia=8)
k = Khoi("tuong-da")  # tượng voi đá canh lối
D = "#9a9484"
hop_nhe(k, "#857f70", 0, .3, 0, 2, .6, 2.8)
k.nan([((0, 1.6, -.2), (.7, .7, 1.05), 0, D), ((0, 2.0, 1), (.5, .55, .5), 0, D), ((.45, 1.9, .9), (.1, .45, .35), 0, D), ((-.45, 1.9, .9), (.1, .45, .35), 0, D)] + [((x, .95, z), (.24, .5, .24), 0, D) for x in (-.4, .4) for z in (-.8, .5)], .09, 4, .5)
k.ong(D, [(0, 1.9, 1.4), (0, 1.4, 1.7), (0, .9, 1.7), (0, .8, 1.95)], [.2, .16, .12, .08], 7)
nhe_xong(k, tia=8)
k = Khoi("cua-hang")  # cửa hang đá
gv, ds = np.random.default_rng(8), []
for i in range(11):
    a = math.pi * i / 10
    ds.append(((-math.cos(a) * 3.6, math.sin(a) * 4.0, rng.uniform(-.4, .4)), (rng.uniform(1.2, 1.8), rng.uniform(1.1, 1.6), 1.7), gv.uniform(-.8, .8), "#8f8a80"))
for x, y, z, r in ((-4.3, .6, .5, 1.25), (4.2, .5, .6, 1.3), (-3.1, 3.0, .1, 1.4), (2.6, 3.7, -.2, 1.5), (4.0, 1.9, -.3, 1.35), (.4, 4.6, -.2, 1.35)):  # tảng đá lệch cỡ phá đều
    ds.append(((x, y, z), (r * gv.uniform(.9, 1.15), r * gv.uniform(.8, 1.1), r), gv.uniform(-1, 1), "#8f8a80"))
P, F = [], []
for t, r, q, _ in ds:
    v, f = con_vat.bau(t, r, (0, 0, q))
    F += [[b + sum(map(len, P)) for b in m] for m in f]; P.append(v)
V, F = con_vat._tam(np.concatenate(P), F, ("REMESH", {"mode": "VOXEL", "voxel_size": .16}), ("SMOOTH", {"factor": .5, "iterations": 2}))
for i in range(5):  # nứt thớ, lồi lõm
    d_, f_ = gv.normal(0, 1, 3), (1.1, 1.7, 2.6, 3.8, 5)[i]
    V = V + (V - (0, 1.6, 0)) / np.maximum(np.linalg.norm(V - (0, 1.6, 0), axis=1), .1)[:, None] * (np.abs(np.sin(V @ d_ * f_ / np.linalg.norm(d_) + i)) - .6)[:, None] * .3 / f_ ** .7
V, F = con_vat._tam(V, F, ("DECIMATE", {"ratio": min(1, 1700 / (len(F) * 2))}))
n_ = np.sin(V @ (1.3, .7, 2.1)) + np.sin(V @ (-.9, 2.3, .6) + 2)
reu = np.clip((V[:, 1] - 2.6 + n_ * 1.1) / 3, 0, .55)[:, None]
with k.chat("da", co=2.2):
    k.them(V, F, tron("#77736a", "#9c968a", np.clip(.5 + n_ * .3, 0, 1)) * (1 - reu) + mau("#55633a") * reu)
V = [(-math.cos(a) * 3, math.sin(a) * 3.4, -.5) for a in np.linspace(0, math.pi, 12)]
k.them(V, [list(range(12))[::-1]], "#0d0c12")
nhe_xong(k, tia=8, xa=620)

# ===== MIỀN TÂY =====
k = Khoi("nha-la")  # nhà lá Nam Bộ ven kênh: vách lá dừa nước, nửa đất nửa sàn
for x in (-3.9, -1.3, 1.3, 3.9):  # cọc tràm
    for z in (2.0, 4.5):
        with k.chat("vo-cay"):
            k.ong("#6d5a45", [(x, -1.6, z), (x + gz.uniform(-.05, .05), -.4, z), (x, .62, z)], [.11, .1, .1], 6, lech=.15)
with k.chat("go-tron"):
    for z in (-2.5, 2.0, 4.5):
        k.hop("#5f4a37", 0, .58, z, 8.4, .12, .12, vat=.012)
    for i in range(21):
        que(k, "#8a735a", -4.0 + i * .4, .69, 1 + gz.uniform(-.05, .05), .375, .06, 7.3, lech=.25)
    for x in (-3.9, 3.9):
        for z in (-2.5, 0):
            k.ong("#6d5a45", [(x, -.35, z), (x, .6, z)], .11, 6)
LO = [(.9, 2.3, 1.0, 1.95), (3.8, 5.0, 0, 2.1), (5.6, 6.6, 1.0, 1.95)]
dat, _ = vach_la(k, (-3.5, 2.0), (3.5, 2.0), 2.75, .72, LO)
vach_la(k, (3.5, 2.0), (3.5, -2.6), 2.75, .72, [(1.6, 2.7, 1.0, 1.85)])
vach_la(k, (3.5, -2.6), (-3.5, -2.6), 2.75, .72)
vach_la(k, (-3.5, -2.6), (-3.5, 2.0), 2.75, .72)
que(k, TOI, 0, 2.0, -.35, 6.7, 2.5, 4.4)
for u0, u1, v0, v1 in (LO[0], LO[2]):  # cửa chống: tấm lá đẩy ra, đỡ bằng que tre
    x, y, z = dat((u0 + u1) / 2, v1, .06)
    b = u1 - u0
    with k.tai(x, y, z, rx=-.95):
        with k.chat("tranh"):
            k.hop("#9a8354", 0, -.46, 0, b + .1, .92, .05, vat=.01, chia=.5)
        with k.chat("go-tron"):
            for q in (-.05, -.46, -.88):
                k.ong("#7d6a40", [(-b / 2, q, .04), (b / 2, q, .04)], .018, 4)
    ong_tre(k, (x + b * .3, y - .92, z), (x + b * .3, y - .52, z + .72), .016, dot=2)
    with k.chat("go-tron"):
        for i in range(5):
            que(k, "#7d6a40", x - b / 2 + (i + .5) * b / 5, y - .47, z - .07, .03, .95, .03)
        k.hop("#5f4a37", x, y - .97, z - .02, b + .14, .06, .14, vat=.01)
with k.chat("go-tron"):
    x0, _, _ = dat(4.4, 0)
    for s in (1, -1):
        k.hop("#5f4a37", x0 + s * .63, 1.78, 2.03, .08, 2.15, .12, vat=.01)
    k.hop("#5f4a37", x0, 2.86, 2.03, 1.34, .08, .12, vat=.01)
    with k.tai(x0 - .58, .75, 2.08, ry=-1.15):
        for i in range(4):
            que(k, "#8a7355", .14 + i * .28, 1.0, 0, .27, 1.98, .03, lech=.2)
        for y in (.4, 1.6):
            que(k, "#5f4a37", .56, y, .03, 1.1, .08, .03)
    for x in (-3.9, -1.3, 1.3, 3.9):
        k.ong("#6d5a45", [(x, .7, 3.55), (x, 2.92, 3.55)], .065, 5, lech=.15)
    k.ong("#6d5a45", [(-4.2, 2.9, 3.55), (4.2, 2.9, 3.55)], .055, 5)
    for i in range(5):  # cầu ván xuống bến
        k.hop("#7d674e", -2.6, .5 - i * .27, 4.62 + .01 * i, .9, .05, .14, vat=.006, lech=.2)
mai_la(k, 9, 7.4, 2.75, 5, 2.95, 6, "#83704e", buoc=.3)
for x, z, s in ((3.3, 3.0, 1.0), (2.45, 3.15, .8)):  # lu nước
    with k.chat("dat-nung"), k.tai(x, .72, z, s=s):
        k.tien("#7a4a33", [(0, .24), (.2, .4), (.5, .47), (.8, .38), (.92, .27), (.96, .31), (1.0, .31)], 10)
        k.tien("#8a8578", [(1.0, .33), (1.05, .33), (1.07, .3)], 10)
with k.chat("tranh"), k.chi("gan"):  # nón lá treo vách
    with k.tai(-.55, 2.3, 2.07, rx=math.pi / 2):
        k.tien("#cdb98a", [(0, .24), (.08, .15), (.17, .01)], 10)
# lưng nhà
so_sau(k, -1.7, 1.9, -2.66, 1.1, .85, "van", c="#5f4a37", canh="#8a735a", nguong="#5f4a37")
cua_sau(k, 1.6, .72, -2.66, .85, 1.75, c="#5f4a37", canh="#7a644c", bac=None)
nhe_xong(k)

k = Khoi("cau-khi")  # cầu khỉ dài 14 m: thân tre ghép, cọc chéo buộc dây
F_ = lambda x: 1.4 + .9 * math.cos(x / 7 * 1.5)
for s, r in ((-.07, .075), (.07, .07)):
    with k.chat("go-tron"):
        P, R = [], []
        for i in range(57):
            x = -7 + i * .25
            P.append((x, F_(x) + .015 * math.sin(i * 1.7 + s * 30), s + .02 * math.sin(i * .5))), R.append(r * (1.14 if i % 3 == 0 else 1))
        k.ong("#97834e", P, R, 5, lech=.1)
for a, b in ((-7, 0), (-.4, 7)):
    with k.chat("go-tron"):
        k.ong("#a8935a", [(x, F_(x) + 1.05 + .04 * math.sin(x * 2), .34 + .02 * math.sin(x * 3)) for x in np.linspace(a, b, 9)], [.045 + .006 * (i % 2) for i in range(9)], 5, lech=.1)
for x in (-6.3, -4.2, -2.1, 0, 2.1, 4.2, 6.3):
    y, l = F_(x), gz.uniform(-.1, .1)
    ong_tre(k, (x + l, -2.4 if abs(x) < 6 else -.8, -.72), (x, y + 1.3, .4), .05, "#857344", dot=1.3)
    ong_tre(k, (x - l, -2.4 if abs(x) < 6 else -.8, .85), (x + .05, y + .28, -.16), .05, "#857344", dot=1.3)
    with k.chat("vai"):  # dây buộc
        k.vanh("#4d4436", x, y + .02, 0, .13, .025, rz=math.pi / 2, canh=8, ngang=3)
        with k.chi("gan"):
            k.vanh("#4d4436", x, y + 1.05, .34, .065, .015, rz=math.pi / 2, canh=6, ngang=3)
nhe_xong(k, tia=6)

k = Khoi("lo-gach")  # lò gạch Mang Thít: thân gạch xây tròn, vòm thắt cao, cửa cuốn, rêu cỏ bám
def r_lo(y):
    return float(np.interp(y, [0, .9, 1.0, 2.6, 3.6, 4.6, 5.6, 6.6, 7.4, 8], [3.6, 3.62, 3.5, 3.35, 3.05, 2.6, 2.05, 1.45, 1.1, 1.0]))
with k.chat("gach"):
    n, Y = 48, [*np.arange(0, 7.95, .42), 8.0]
    A = np.arange(n + 1) * TAU / n
    V, C, U = [], [], []
    for y in Y:
        for a in A:
            r = r_lo(y) + .025 * math.sin(a * 5 + y * 2) + .02 * math.sin(a * 11 - y)
            reu = max(0, math.sin(a * 3 + 1) * .5 + math.sin(a * 7 + y) * .3 + y / 14 - .25)
            V.append((math.sin(a) * r, y, math.cos(a) * r)), U.append((a * 3.2, y * 1.05))
            C.append(mau("#9c5a40") * gz.uniform(.86, 1.08) * (1 - .55 * min(1, max(0, (y - 5.5) / 2.6))) * (1 - .5 * reu) + mau("#4f5a34") * .45 * reu)
    m = n + 1
    lo_ = lambda i, j: (i < 2 or i >= n - 2) and Y[j] < 2.0  # chừa miệng cửa ở +z
    k.them(V, [[j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i] for j in range(len(Y) - 1) for i in range(n) if not lo_(i, j)], np.array(C), uv=U)
    k.tien("#3a2a24", [(7.2, .5), (8.0, .82), (8.02, 1.0)][::-1], 18, dau=False)
    for y, r in ((.95, .1), (3.0, .07), (7.5, .08)):  # gờ gạch
        k.tien("#8c4f39", [(y - .1, r_lo(y) + .02), (y - .08, r_lo(y) + r), (y + .06, r_lo(y) + r), (y + .1, r_lo(y))], 24, dau=False)
    # khung cửa cuốn xây nhô
    for s in (1, -1):
        k.hop("#8c4f39", s * .95, .8, 3.45, .42, 1.6, .6, vat=.02, chia=.5)
    for i in range(13):
        a = math.pi * (i + .5) / 13
        with k.tai(math.cos(a) * .95, 1.6 + math.sin(a) * .95, 3.42, rz=a):
            k.hop("#8c4f39", 0, 0, 0, .44, .235, .62, vat=.015, lech=.2)
with k.chat("dat"):
    V = [(-.76, 0, 3.0), (.76, 0, 3.0), (.76, 1.6, 3.0)] + [(math.cos(a) * .76, 1.6 + math.sin(a) * .76, 3.0) for a in np.linspace(0, math.pi, 9)[1:]]
    k.them(V, [list(range(len(V)))], "#17100d")
    for s in (1, -1):
        k.them([(s * .76, 0, 3.0), (s * .76, 0, 3.4), (s * .76, 1.8, 3.4), (s * .76, 1.8, 3.0)], [[0, 1, 2, 3][::-s]], "#3a261e")
    k.tien("#5a463a", [(.0, .7), (.12, .5), (.22, .1)], 9, tam=(0, 3.35))  # tro
with k.chat("gach"):
    for q, (x, z) in enumerate(((5.25, .7), (5.2, -.65), (5.3, -2.0))):  # gạch mộc xếp kiêu
        for j in range((9, 11, 6)[q]):
            for i in range(4):
                xx, zz = (x - .42 + i * .28, z) if j % 2 else (x, z - .42 + i * .28)
                k.hop("#a8593c", xx + gz.uniform(-.02, .02), .1 + j * .2, zz, .22 if j % 2 else 1.1, .18, 1.1 if j % 2 else .22, vat=.012, chia=9, lech=.3)
with k.chat("la-xanh"):  # cỏ dại mọc trên khe gạch
    for i in range(70):
        a, y = gz.uniform(0, TAU), gz.choice([1.0, 3.05, 5.5, 7.95, 7.9])
        r = r_lo(y) + .03
        for _ in range(2):
            k.la("#4a5a2c", (math.sin(a) * r, y, math.cos(a) * r), (math.sin(a) + gz.uniform(-.5, .5), 1.4, math.cos(a) + gz.uniform(-.5, .5)), gz.uniform(.25, .5), .05, "#8a9450", .6)
nhe_xong(k)

k = bat_dau("cay-ban")  # bụi dừa nước ven sông: tàu lá mọc thẳng từ gốc dưới bùn
for i in range(12):
    a, r = i * 2.39996, .12 + .1 * (i % 3)
    tau(k, np.array([math.cos(a) * r, -.3, math.sin(a) * r]), a, 3.9 - .5 * (i % 3), 1.36 - .10 * (i % 3), 1.25 + .2 * (i % 3), 26, .72, .075, "#486a2c", "#93a04e", 2, .05, vat=.35)
for i in range(3):  # buồng quả nâu
    a = i * 2.1 + .8
    p = np.array([math.cos(a) * .35, .55 + .15 * i, math.sin(a) * .35])
    ong(k, "#8a6a3a", [(p[0] * .4, -.2, p[2] * .4), p], [.03, .022], 5, 2, chat="son")
    for d in huong_cau(9):
        qua(k, p + d * .11, (.05, .06, .05), "#5c3a22", "son")
xong(k, ao=.6, xa=420)

# ===== BÃI BIỂN, VỊNH =====
k = Khoi("hai-dang")
k.tien("#b9b1a2", [(0, 4.6), (1.2, 4.4)], 12)
for i in range(6):
    y0, y1 = 1.2 + i * 3, 1.2 + (i + 1) * 3
    r = lambda y: 2.7 - (y - 1.2) * .065
    k.tien(("#f7f2e6", "#d92b3a")[i % 2], [(y0, r(y0)), (y1, r(y1))], 14, dau=False)
hop_nhe(k, "#5a3620", 0, 2.3, 2.62, 1.1, 2.2, .2)
k.tien("#3d444c", [(19.2, 2.4), (19.5, 2.4)], 14).vanh("#3d444c", 0, 20.4, 0, 2.3, .06, canh=16, ngang=4)
with k.o("den"):
    k.tien("#fff1c4", [(19.5, 1.2), (21.6, 1.2)], 12)
k.tien("#d92b3a", [(21.6, 1.7), (21.8, 1.7), (23.4, .15), (24, .1)], 14)
nhe_xong(k)
k = Khoi("o-bien")  # ô và hai ghế nằm
k.mau_san = {"mau": "#c7503f"}
o_du(k, .05, 0, 1.6, 2.2, 2.72, 8, "#e0ddd4")
for s, c in ((1, "#e2dccb"), (-1, "#c9d4d2")):
    ghe_nam(k, s * 1.2, .22, 1.95, .72, .3, .62, "#9c7a54")
    with k.chat("vai"):  # khăn trải
        luoi(k, lambda u, v: mau(c) * (1 if int(u * 8.01) % 2 else .8), lambda u, v: (s * 1.2 + (u - .5) * .6, .365 + .01 * math.sin(v * 9), 1.1 - v * 1.1), 8, 5, hai=True)
with k.chat("nhua"):
    k.tien("#3d7a8a", [(0, .16), (.02, .2), (.26, .23), (.28, .21), (.26, .2)], 9, tam=(-.45, .5))
nhe_xong(k, dam=.3, tia=6)

k = Khoi("choi-bien")  # chòi lá bán dừa
for x in (-1.8, 1.8):
    for z in (-1.4, 1.4):
        with k.chat("vo-cay"):
            k.ong("#7c6650", [(x, 0, z), (x * 1.02, 1.3, z), (x, 2.75, z)], [.1, .085, .08], 6, lech=.1)
with k.chat("go-tron"):
    for z in (-1.4, 1.4):
        k.ong("#7c6650", [(-2.1, 2.6, z), (2.1, 2.6, z)], .06, 5)
    for s in (1, -1):
        k.ong("#7c6650", [(s * 1.8, 2.66, -1.7), (s * 1.8, 2.66, 1.7)], .055, 5)
    k.hop("#8f7250", 0, 1.08, 1.45, 3.95, .06, .62, vat=.012)
    k.hop("#7c6242", 0, .55, 1.22, 3.5, .04, .3, vat=.008)
for i in range(27):  # mặt quầy ốp tre
    ong_tre(k, (-1.86 + i * .143, .04, 1.64), (-1.86 + i * .143, 1.05, 1.64), .066, "#b09a5e", dot=.5, lech=.2)
for y in (.25, .85):
    ong_tre(k, (-1.95, y, 1.72), (1.95, y, 1.72), .03, "#8d7a48")
mai_la(k, 5.4, 4.6, 1.75, .9, 2.42, 5, "#97815a", buoc=.24, day=.12)
with k.chat("men"):  # dừa xiêm: gọt đầu trắng, xếp chồng
    for i, (x, y, z) in enumerate([(-1.5 + (q % 4) * .27, 1.24, 1.35 + (q // 4) * .24) for q in range(8)] + [(-1.36 + q * .27, 1.44, 1.46) for q in range(3)]):
        with k.tai(x, y, z, ry=i * 1.3, rz=gz.uniform(-.2, .2)):
            k.tien("#5b7d35", [(-.14, .05), (-.1, .1), (0, .135), (.08, .115), (.12, .075)], 7, lech=.2)
            k.tien("#e6ddc4", [(.12, .075), (.155, .035)], 7)
with k.chat("nhua"):
    k.hop("#c4483a", .55, 1.32, 1.45, .62, .4, .42, vat=.03).hop("#e9e6de", .55, 1.55, 1.45, .65, .07, .45, vat=.02)  # thùng đá
    for i in range(4):
        k.tien(("#b8862c", "#8a2f26")[i % 2], [(1.11, .035), (1.27, .035), (1.32, .014), (1.38, .014)], 7, tam=(1.2 + i * .12, 1.4))
with k.chat("go"):
    k.hop("#d8c79c", 0, 2.3, 1.62, 1.7, .36, .04, vat=.008)
with k.chat("son"), k.chi("gan"):
    CHU = {"D": ["110", "101", "101", "101", "110"], "U": ["101", "101", "101", "101", "111"], "A": ["010", "101", "111", "101", "101"]}
    for i, ch in enumerate("DUA"):  # chữ DỪA
        for r, h in enumerate(CHU[ch]):
            for q, v in enumerate(h):
                if v == "1":
                    que(k, "#2f5f3a", -.42 + i * .3 + q * .065, 2.41 - r * .05, 1.645, .06, .05, .012)
    que(k, "#2f5f3a", .02, 2.45, 1.645, .06, .03, .012, rz=-.5)
nhe_xong(k, tia=8)

k = Khoi("du-thuyen")  # thuyền buồm Hạ Long: vỏ gỗ, hai tầng phòng có ban công, ba buồm cánh dơi
with k.chat("go"):
    vo(k, "#6a4a34", [(-9, 1.7, .5, 2.75), (-8.2, 2.2, -.1, 2.5), (-6, 2.75, -.7, 2.15), (-2, 3, -.9, 1.95), (3, 2.9, -.9, 1.95), (6, 2.3, -.7, 2.25), (8, 1.35, -.1, 2.7), (9.5, .2, 1.3, 3.2)], 2.8, 20)
with k.chat("go-tron"):
    for y, q in ((1.75, .02), (1.05, .04)):  # nẹp mạn
        for s in (1, -1):
            k.ong("#8f6a48", [(s * w, y + dy, z) for z, w, dy in ((-8.6, 1.97, .5), (-6, 2.7, .12), (-2, 2.97, 0), (3, 2.88, 0), (6, 2.27, .2), (8, 1.33, .5), (9.3, .26, .95))], .06, 5)
    k.hop("#8d6a4a", 0, 1.98, -.8, 4.7, .14, 13.4, vat=.01, chia=1.5)
    k.hop("#8d6a4a", 0, 2.35, 7.1, 2.3, .1, 2.6, vat=.01)
B2, NAU = "#e4dccb", "#5a3c2a"
for y, z0, z1, W_ in ((2.05, -6.6, 3.4, 4.0), (4.45, -5.2, 1.8, 3.7)):
    n = int((z1 - z0) / 1.65)
    b = (z1 - z0) / n
    LO = [((i + .5) * b - .5, (i + .5) * b + .5, .55, 1.65) for i in range(n)]
    for a_, b_, lo in (((W_ / 2, z1), (W_ / 2, z0), LO), ((-W_ / 2, z0), (-W_ / 2, z1), LO), ((-W_ / 2, z1), (W_ / 2, z1), [(W_ / 2 - .75, W_ / 2 + .75, 0, 1.9)]), ((W_ / 2, z0), (-W_ / 2, z0), ())):
        dat, ry = tuong(k, a_, b_, 2.1, .1, y, lo, B2, "go-tron", oc=1.2)
        for u0, u1, v0, v1 in lo:
            with k.o("den"), k.chat("kinh"):
                tam(k, "#ffe3b0", *dat((u0 + u1) / 2, (v0 + v1) / 2, -.03), u1 - u0, v1 - v0, ry)
            with k.chat("go-tron"):
                for q in (-1, 0, 1):
                    que(k, NAU, *dat((u0 + u1) / 2 + q * (u1 - u0) / 2, (v0 + v1) / 2, .03), .07 if q else .04, v1 - v0 + .1, .08, ry=ry)
                for v in (v0, v1):
                    que(k, NAU, *dat((u0 + u1) / 2, v, .03), u1 - u0 + .12, .07, .09, ry=ry)
    with k.chat("go-tron"):
        k.hop(NAU, 0, y + 2.17, (z0 + z1) / 2, W_ + 1.1, .13, z1 - z0 + 1.6, vat=.02)
        k.hop("#a58560", 0, y + 2.25, (z0 + z1) / 2, W_ + .96, .04, z1 - z0 + 1.46, vat=.008)
        for s in (1, -1):  # cột hiên và lan can
            for i in range(n + 1):
                k.ong(NAU, [(s * (W_ / 2 + .42), y - .05, z0 + i * b), (s * (W_ / 2 + .42), y + 2.15, z0 + i * b)], .04, 5)
            for v in (.45, .85):
                que(k, NAU, s * (W_ / 2 + .42), y + v, (z0 + z1) / 2, .05, .05, z1 - z0)
            for i in range(n * 3):
                que(k, NAU, s * (W_ / 2 + .42), y + .42, z0 + (i + .5) * b / 3, .03, .85, .03)
with k.chat("go-tron"):
    for x0, z0, x1, z1 in ((2.3, -5.9, 2.3, 2.5), (-2.3, -5.9, -2.3, 2.5), (-2.3, 2.5, 2.3, 2.5), (-2.3, -5.9, 2.3, -5.9)):  # lan can sân thượng
        L_ = math.hypot(x1 - x0, z1 - z0)
        for v in (.4, .8):
            que(k, NAU, (x0 + x1) / 2, 6.72 + v, (z0 + z1) / 2, L_ if x0 != x1 else .05, .05, L_ if x0 == x1 else .05)
        for i in range(int(L_ / .7) + 1):
            t = i / int(L_ / .7)
            que(k, NAU, x0 + (x1 - x0) * t, 7.1, z0 + (z1 - z0) * t, .04, .84, .04)
for q, (z, h, y0, w_) in enumerate(((5.4, 13, 3.6, 3.0), (-1.4, 16, 7.3, 3.2), (-7.2, 11, 3.9, 2.6))):
    with k.chat("go-tron"):
        k.ong("#6a4a34", [(0, 1.6, z), (0, 2 + h * .5, z), (0, 2 + h, z)], [.17, .14, .07], 7)
    y1 = 1.3 + h
    X = lambda t: (-1.05 + .35 * t, w_ * (.92 + .22 * math.sin(t * 2.4) - .62 * t ** 2.2))  # mép trước, mép sau
    n = 7
    def f(u, v, z=z, y0=y0, y1=y1, X=X):
        a_, b_ = X(v)
        phong = math.sin(u * math.pi) * (.42 + .08 * math.sin(v * math.pi * n) ** 2)
        return a_ + (b_ - a_) * u, y0 + (y1 - y0) * v + u * (.55 * v - .1) * (y1 - y0) / 9, z + .22 + phong
    with k.chat("vai"):
        luoi(k, lambda u, v: mau("#8f4a30") * (.9 + .16 * math.sin(v * math.pi * n) ** 2) * gz.uniform(.95, 1.05), f, 6, n * 2, hai=True, uv=(3, 9))
    with k.chat("go-tron"):
        for i in range(n + 1):  # nẹp buồm
            k.ong("#b08a5a", [np.array(f(u, i / n)) + (0, 0, .03) for u in (0, .25, .5, .75, 1)], .035, 4)
with k.chat("vai"), k.chi("gan"):  # dây chằng
    for s in (1, -1):
        for z, h in ((5.4, 13), (-1.4, 16)):
            k.ong("#4a4238", [(0, 1.7 + h, z), (s * 2.6, 2.0, z - 1.2)], .015, 3)
    k.ong("#4a4238", [(0, 14.6, 5.4), (0, 3.2, 9.3)], .015, 3)
    k.ong("#4a4238", [(0, 17.6, -1.4), (0, 14.8, 5.4)], .015, 3)
nhe_xong(k, tia=9)

k = Khoi("nha-noi")  # nhà bè Châu Đốc: sàn gỗ trên phuy, vách ván sơn, mái tôn, lồng cá trước nhà
with k.chat("kim-loai"):
    for z in (-3.6, 0, 3.6):
        for i in range(5):
            with k.tai(-3.6 + i * 1.8, -.06, z, rz=math.pi / 2):
                k.tien(("#2f5f86", "#7a4a34", "#386a4e")[(i + int(z)) % 3], [(-.44, .3), (-.42, .34), (-.15, .33), (-.14, .345), (.14, .345), (.15, .33), (.42, .34), (.44, .3)], 8, lech=.15)
with k.chat("go-tron"):
    for x in (-4.4, -1.5, 1.5, 4.4):
        k.hop("#5f5140", x, .22, 0, .14, .16, 9, vat=.015)
    for i in range(30):  # ván sàn chạy ngang, chừa miệng lồng cá ở góc phải trước
        z = -4.35 + i * .3
        mo = 1.3 < z < 3.9
        for a, b in (((-4.5, .6), (3.9, 4.5)) if mo else ((-4.5, 4.5),)):
            que(k, "#8c7a63", (a + b) / 2, .37, z, b - a, .06, .275, lech=.25)
    for a, b in (((.55, 1.2), (.55, 4.0)), ((3.95, 1.2), (3.95, 4.0)), ((.55, 1.2), (3.95, 1.2)), ((.55, 4.0), (3.95, 4.0))):
        k.hop("#5f5140", (a[0] + b[0]) / 2, .43, (a[1] + b[1]) / 2, abs(b[0] - a[0]) + .12, .12, abs(b[1] - a[1]) + .12, vat=.012)
with k.chat("nuoc"):
    k.them([(.6, .05, 4), (3.9, .05, 4), (3.9, .05, 1.2), (.6, .05, 1.2)], [[0, 1, 2, 3]], "#3f4f38")
with k.chat("vai"), k.chi("gan"):  # lưới lồng cá
    for i in range(9):
        que(k, "#4d6b57", .75 + i * .38, .4, 2.6, .012, .012, 2.7)
        que(k, "#4d6b57", 2.25, .4, 1.35 + i * .31, 3.3, .012, .012)
LO = [(.5, 1.5, .95, 1.85), (2.0, 2.95, 0, 2.05), (3.5, 4.5, .95, 1.85)]
LB = [(1.4, 2.6, .95, 1.85)]
SON = "#5d95a0"
for a, b, lo in (((-3.5, .4), (1.5, .4), LO), ((1.5, .4), (1.5, -3.6), LB), ((1.5, -3.6), (-3.5, -3.6), ()), ((-3.5, -3.6), (-3.5, .4), LB)):
    dat, ry = tuong(k, a, b, 2.6, .08, .4, lo, SON, "go-tron", oc=.8)
    with k.chat("go-tron"), k.chi("gan"):  # khe ván
        L_ = abs(a[0] - b[0]) + abs(a[1] - b[1])
        for j in range(1, 11):
            y = j * .235
            moc = [0, *[q for l in lo if l[2] - .05 < y < l[3] + .05 for q in l[:2]], L_]
            for u0, u1 in zip(moc[::2], moc[1::2]):
                que(k, "#33565c", *dat((u0 + u1) / 2, y, .04), u1 - u0, .014, .008, ry=ry)
    for u0, u1, v0, v1 in lo:
        if v0:
            cua_so(k, *dat((u0 + u1) / 2, (v0 + v1) / 2), u1 - u0, v1 - v0, ry, c="#d8d2c0", chat="son", nguong=False, song=True, sau=.0, sang=1)
            with k.chat("go"):
                for s in (1, -1):
                    with k.tai(*dat((u0 + u1) / 2 + s * (u1 - u0) / 2, (v0 + v1) / 2, .07), ry=ry + s * .25):
                        k.hop("#c2a63c", s * .25, 0, 0, .48, .9, .035, vat=.006)
que(k, TOI, -1, 1.7, -1.7, 4.5, 2.4, 3.6)
with k.chat("go"):
    with k.tai(-1.5, .42, .45, ry=-1.2):
        k.hop("#c2a63c", .46, 1.0, 0, .9, 2.0, .04, vat=.006)
with k.chat("son"):
    for x in (-3.5, -1.52, -.53, 1.5):
        k.hop("#d8d2c0", x, 1.72, .46, .09, 2.65, .05, vat=.008)
    k.hop("#d8d2c0", -1, 2.5, .47, 5.05, .09, .05, vat=.008)
mai_hai_doc(k, 6, 5.9, 1.25, 2.92, "#8f7f72", "ton", x0=-1, z0=-1.2, bo="#8c8f8c")
with k.chat("go-tron"):
    for s, x in ((1, 1.52), (-1, -3.52)):
        k.them([(x, 2.95, .4), (x, 2.95, -3.6), (x, 3.2, -3.6), (x, 4.05, -1.2), (x, 3.35, .4)], [[0, 1, 2, 3, 4][::s]], SON)
with k.chat("go-tron"):
    for x in (-3.8, -1.0, 1.8):
        k.ong("#6d5a45", [(x, .4, 1.55), (x, 3.0, 1.55)], .05, 5)
    for x0, x1, z0, z1 in ((-4.4, .3, 4.35, 4.35), (-4.4, -4.4, 4.35, 1.0)):  # lan can
        for y in (.75, 1.15):
            k.ong("#8f8468", [(x0, y, z0), (x1, y, z1)], .03, 5)
        for i in range(7):
            t = i / 6
            k.ong("#8f8468", [(x0 + (x1 - x0) * t, .38, z0 + (z1 - z0) * t), (x0 + (x1 - x0) * t, 1.17, z0 + (z1 - z0) * t)], .028, 5)
with k.chat("nhua"):  # can nước, thau, phuy
    k.tien("#2f6ea0", [(.4, .27), (.42, .3), (.8, .29), (1.2, .3), (1.24, .26)], 10, tam=(3.0, -3.4))
    k.tien("#2f6ea0", [(.4, .27), (.42, .3), (.8, .29), (1.2, .3), (1.24, .26)], 10, tam=(3.75, -3.3))
    k.tien("#a8433a", [(.4, .2), (.62, .3), (.64, .32), (.6, .27), (.45, .2)], 10, tam=(-3.0, 2.4))
with k.chat("cao-su"):
    for z in (-2.5, 0, 2.5):
        k.vanh("#1f1f20", 4.42, .1, z, .3, .1, rz=math.pi / 2, canh=10, ngang=6)
with k.chat("dat-nung"):
    for i in range(4):
        k.tien("#8d5238", [(.4, .1), (.62, .15), (.64, .16)], 8, tam=(-3.9 + i * .5, 4.0))
with k.chat("la-xanh"):
    for i in range(4):
        for q in range(12):
            a = q * 2.4
            k.la("#3c5f2c", (-3.9 + i * .5, .62, 4.0), (math.cos(a), 1.5 - q * .06, math.sin(a)), .32, .08, "#7c9a48", .4)
# lưng nhà
so_sau(k, -2.4, 1.85, -3.64, 1.0, .85, "van", c="#d8d3c2", canh="#c9c3b0", nguong="#8c7a63")
cua_sau(k, -.1, .4, -3.64, .85, 1.85, c="#d8d3c2", canh="#8a7258", bac=None)
nhe_xong(k, tia=10)

# ===== SÂN BAY =====
def chu(k, s, x, y, z, cao, c, rong=None, ry=0, o="goc", chat="son", day=.01, nang=None):
    """Chữ thật căn giữa tại (x, y, z), cao là chiều cao chữ hoa. nang(u): cộng thêm độ cao theo chiều ngang, cho chữ đứng trên mép cong. Bản xa thay bằng một vạch màu."""
    cv = bpy.data.curves.new("chu", "FONT")
    cv.body, cv.resolution_u, cv.align_x, cv.extrude = s, 2, "CENTER", day / 2
    ob = bpy.data.objects.new("chu", cv)
    me = ob.to_mesh()
    V, F = np.array([v.co for v in me.vertices]), [list(p.vertices) for p in me.polygons]
    ob.to_mesh_clear(); bpy.data.objects.remove(ob); bpy.data.curves.remove(cv)
    V[:, 0] -= (V[:, 0].min() + V[:, 0].max()) / 2
    V[:, :2] *= cao / .73
    V[:, 1] -= cao / 2
    V[:, 0] *= min(1, (rong or 99) / np.ptp(V[:, 0]))
    w = np.ptp(V[:, 0])
    if nang:
        V[:, 1] += [nang(u) for u in V[:, 0]]
        nen = nang(0)
    else:
        nen = 0
    with k.o(o), k.chat(chat), k.tai(x, y, z, ry=ry):
        with k.chi("gan"):
            k.them(V, F, c)
        with k.chi("xa"):
            tam(k, tron(c, "#1f4f86", .35), 0, nen, day, w, cao * .55)


gk = np.random.default_rng(31)  # riêng cho nhà ga, không làm xê dịch các mẫu sau


def kinh_o(k, cot, y0, y1, c0="#3d5560", c1="#86a3ae", ho=.03, le=.05, tat=0.0):
    """Kính theo cột (u0, u1) trên mặt +z: dưới sẫm vì thấy lòng nhà, trên sáng vì soi trời. y1: số hoặc hàm(u). tat: phần ô không sáng đèn."""
    f = y1 if callable(y1) else (lambda u: y1)
    sang_, dam_ = gk.random(len(cot)) >= tat, gk.uniform(.9, 1.08, len(cot))
    for den in (True, False):
        V, C = [], []
        for (a, b), l, m in zip(cot, sang_, dam_):
            if l != den:
                continue
            V += [(a + le, y0, ho), (b - le, y0, ho), (b - le, f(b), ho), (a + le, f(a), ho)]
            C += [mau(c0) * m] * 2 + [mau(c1) * m] * 2
        if V:
            with k.o("den" if den else "goc"), k.chat("kinh"):
                k.them(V, [[i, i + 1, i + 2, i + 3] for i in range(0, len(V), 4)], np.array(C))


def lang_tru(k, c, n, vong, a0=0.0, dinh=False, le=0.0):
    """Khối lăng trụ n mặt phẳng, mỗi mặt đỉnh riêng nên cạnh sắc. vong: [(y, r)]; c: màu, hoặc hàm(y, i).

    le: chèn thêm hàng đỉnh cách góc một đoạn (tỉ lệ bề rộng) khi góc bị gân che, để bóng khe không loang ra cả mặt."""
    if le:
        for i in range(n):
            g0, g1 = a0 + i * TAU / n, a0 + (i + 1) * TAU / n
            V = np.array([[np.array((math.sin(g0) * r, y, math.cos(g0) * r)) * (1 - t) + np.array((math.sin(g1) * r, y, math.cos(g1) * r)) * t for t in (0, le, 1 - le, 1)] for y, r in vong]).reshape(-1, 3)
            k.them(V, [[4 * j + q, 4 * j + q + 1, 4 * j + q + 5, 4 * j + q + 4] for j in range(len(vong) - 1) for q in range(3)], np.array([c(y, i) for y, _ in vong for _ in range(4)]))
        return
    m, V, C, F = len(vong), [], [], []
    for i in range(n):
        for y, r in vong:
            for a in (a0 + i * TAU / n, a0 + (i + 1) * TAU / n):
                V.append((math.sin(a) * r, y, math.cos(a) * r))
                C.append(c(y, i) if callable(c) else mau(c))
        F += [[(i * m + j) * 2, (i * m + j) * 2 + 1, (i * m + j) * 2 + 3, (i * m + j) * 2 + 2] for j in range(m - 1)]
    k.them(V, F, np.array(C))
    if dinh:
        y, r = vong[-1]
        k.them([(math.sin(a0 + i * TAU / n) * r, y, math.cos(a0 + i * TAU / n) * r) for i in range(n)], [list(range(n))], C[-1])


k = Khoi("nha-ga")  # nhà ga theo dáng Tân Sơn Nhất: mái bạc lượn sóng, tầng đi có cầu cạn chạy vòng, mặt sân đỗ kính ngả ra; mặt phố +z, sân đỗ -z
NHOM, TRAN, BAC, XI = "#c9ced0", "#d3d7d6", "#b4bcc0", "#a9a89f"
song = np.poly1d(np.polyfit([8.5, 6, 3, 0, -3, -5.5, -7], [6.95, 7.3, 7.82, 8.1, 7.98, 7.6, 7.42], 4))  # sống mái cắt ngang nhà
moc = lambda x, z: song(z) - .42 * (x / 19) ** 2  # mặt trên mái
SAN = 3.5  # mặt cầu cạn, tầng đi
ZT = 4.6  # mặt kính tầng đi lùi vào, chừa chỗ xe đỗ
with k.chat("be-tong"):
    k.hop("#cfcfc9", 0, 1.65, 0, 33.9, 3.3, 11.9, vat=.03, chia=1.4)
    k.hop("#59666a", 0, 4.9, -.65, 33.7, 3.0, 10.3)
    k.hop("#8f8d86", 0, .16, 0, 34, .32, 12, vat=.02)
    k.hop("#a5a299", 0, .06, 7.15, 34, .12, 2.5, vat=.02)  # vỉa hè đón khách
    # cầu cạn: dải bê tông bo tròn hai đầu, ôm vòng ra hông nhà như ngoài thật
    R_ = 2.6
    goc_ = [(math.sin(a), math.cos(a)) for a in np.linspace(math.pi / 2, 0, 9)]
    def vien(r):  # viền ngoài thụt vào r, đi từ hông phải vòng ra trước tới hông trái
        P = [(18.95 - r, -3.0)] + [(16.35 + (R_ - r) * s, 5.9 + (R_ - r) * c) for s, c in goc_]
        P += [(x, 8.5 - r) for x in np.linspace(12, -12, 7)]
        return P + [(-x, z) for x, z in P[:10][::-1]]
    LOP_ = [(.42, 3.0, "#7e7d76"), (.05, 3.16, "#a3a29a"), (0, 3.3, "#bdbcb4"), (0, 3.62, "#cccbc4"), (.03, 4.2, "#dad9d2"), (.17, 4.24, "#e2e1da"), (.19, SAN, "#a3a29a")]
    vs = [vien(r) for r, _, _ in LOP_]
    n_ = len(vs[0])
    for (P, (_, y0, c0)), (Q, (_, y1, c1)) in zip(zip(vs, LOP_), zip(vs[1:], LOP_[1:])):
        V = [(x, y0, z) for x, z in P] + [(x, y1, z) for x, z in Q]
        k.them(V, [[i + 1, i, n_ + i, n_ + i + 1] for i in range(n_ - 1)], np.array([mau(c0) * (1 + .05 * math.sin(i * 2.3)) for i in range(n_)] + [mau(c1)] * n_))
    trong_ = [(min(16.9, max(-16.9, x)), min(ZT - .1, z)) for x, z in vs[0]]
    V = [(x, 3.0, z) for x, z in vs[0]] + [(x, 3.0, z) for x, z in trong_]
    k.them(V, [[i, i + 1, n_ + i + 1, n_ + i] for i in range(n_ - 1)], "#85847d")  # đáy cầu
    for s in (1, -1):  # bịt hai đầu cầu ở hông nhà
        k.hop(XI, s * 17.95, 3.6, -3.0, 1.98, 1.24, .16, vat=.02)
    for x in (-15.2, -4.5, 4.5, 15.2):  # trụ cầu đầu loe, đúng chỗ cột cũ
        k.tien("#b5b3aa", [(.1, .34), (2.3, .3), (3.02, .62)], 10, dau=False, tam=(x, 7.55))
with k.chat("nhua-duong"):
    V = [(x, SAN, z) for x, z in vs[-1]] + [(x, SAN, z) for x, z in trong_]
    k.them(V, [[i + 1, i, n_ + i, n_ + i + 1] for i in range(n_ - 1)], "#77787a")
with k.chat("be-tong"):
    k.hop("#b9b7ae", 0, SAN + .07, 5.2, 33, .14, 1.2, vat=.02)  # lề tầng đi
X_, Z_ = np.linspace(-19, 19, 27), np.array([8.5, 7.6, 6, 4, 2, 0, -2, -4, -5.6, -7])
nz = len(Z_)
def tam_mai(X, f, c, len_tren=True):  # tấm mái cong theo f(x, z)
    V = [(x, f(x, z), z) for x in X for z in Z_]
    F = [[nz * i + j, nz * (i + 1) + j, nz * (i + 1) + j + 1, nz * i + j + 1] for i in range(len(X) - 1) for j in range(nz - 1)]
    C = np.array([mau(c) * (1 + .05 * math.sin(x * 1.7 + z) - .05 * abs(math.sin(z * .9 + x * .31))) for x in X for z in Z_])
    k.them(V, F if len_tren else [f_[::-1] for f_ in F], C if len_tren else c, uv=[(z, x) for x in X for z in Z_])
with k.chat("son"):  # mái nhôm sạch, gân đứng riêng chứ không dùng ảnh tôn cũ
    tam_mai(X_, moc, BAC)
VOM = [(0, 6.6, .82), (-11.6, 4.4, .62), (11.6, 4.4, .62)]  # ba vòm nhô lấy sáng: giữa cao, hai bên thấp
ZV = (2.6, -4.2)
with k.chat("son"):
    for x0, w, A in VOM:
        U = np.linspace(-1, 1, 15)
        f = lambda u, z: min(moc(x0 + u * w, z) + .1 + A * (1 - u * u), 9.04)
        Zv = np.linspace(ZV[0] + .5, ZV[1] - .5, 6)
        V = [(x0 + u * (w + .3), f(u, z), z) for u in U for z in Zv]
        k.them(V, [[6 * i + j, 6 * i + 6 + j, 6 * i + 7 + j, 6 * i + 1 + j] for i in range(14) for j in range(5)], "#c3cacd", uv=[(v[2], v[0]) for v in V])
        with k.chat("son"):
            for z, d in ((Zv[0], 1), (Zv[-1], -1)):  # mép mái vòm dày
                W = [(x0 + u * (w + .3), f(u, z) + q, z) for u in U for q in (-.16, .0)]
                k.them(W, [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1][::d] for i in range(14)], "#dfe3e4")
        with k.chat("kinh"):
            for z, d in ((ZV[0], 1), (ZV[1], -1)):  # kính dưới vòm
                W = [(x0 + u * w, y, z) for u in U for y in (moc(x0 + u * w, z) - .05, f(u, z) - .02)]
                k.them(W, [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1][::d] for i in range(14)], "#2f5a60")
        with k.chat("son"), k.chi("gan"):
            for u in U[1:-1]:
                for z in ZV:
                    y0 = moc(x0 + u * w, z)
                    que(k, NHOM, x0 + u * w, (y0 + f(u, z)) / 2, z, .06, f(u, z) - y0, .1)
with k.chat("son"):
    tam_mai(X_, lambda x, z: moc(x, z) - .34, TRAN, False)
    for z, d in ((8.5, 1), (-7, -1)):  # diềm mái mỏng ốp nhôm
        W = [(x, moc(x, z) - q, z) for x in X_ for q in (.34, -.04)]
        k.them(W, [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1][::d] for i in range(26)], "#dde1e2")
    for s in (1, -1):
        W = [(s * 19, moc(19, z) - q, z) for z in Z_ for q in (.34, -.04)]
        k.them(W, [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1][::s] for i in range(nz - 1)], "#dde1e2")
    with k.chi("gan"):
        for x in [X_[i] + q * (X_[1] - X_[0]) for i in range(26) for q in (.25, .75)]:  # gân mái, tránh cột đỉnh để bóng khe không làm lem mái
            k.ong("#8b959a", [(x, moc(x, z) + .012, z) for z in Z_[::3]], .028, 3)
        for x0, w, A in VOM:
            for u in [(i + q) / 7 - 1 for i in range(14) for q in ((.25, .75) if x0 == 0 else (.5,))]:
                y = lambda z: min(moc(x0 + u * w, z) + .1 + A * (1 - u * u), 9.03) + .008
                k.ong("#98a2a7", [(x0 + u * (w + .3), y(z), z) for z in (3.08, 1, -1.5, -4.68)], .024, 3)
        for x in (X_[1:] + X_[:-1]) / 2:  # khe trần
            k.ong("#8e9493", [(x, moc(x, z) - .345, z) for z in (8.4, 6.5, 4.6)], .02, 3)
# kính xanh ngả ve: đố ngang dày và sáng, đố đứng mảnh
XANH = [("#1d4a44", "#3f8478"), ("#2f6f66", "#6bab9c"), ("#41877b", "#a3d0c0")]
def vach(k, cot, hang, dinh, tat=.12):
    """Vách kính nhiều hàng; dinh(u): mép trên hàng cuối."""
    for j in range(len(hang)):
        kinh_o(k, cot, hang[j], hang[j + 1] if j + 1 < len(hang) else dinh, *XANH[min(j, 2)], tat=tat, le=.025)
    a, b = cot[0][0], cot[-1][1]
    with k.chat("son"):
        for y in hang:
            que(k, "#d5dadb", (a + b) / 2, y, .08, b - a, .08, .16)
        for u in [c[0] for c in cot] + [b]:
            que(k, "#aab4b6", u, (hang[0] + dinh(u)) / 2, .07, .055, dinh(u) - hang[0], .12)
COT = [(-17 + i * 2, -15 + i * 2) for i in range(17)]
with k.tai(0, 0, 5.95):  # tầng đến, dưới cầu
    vach(k, COT, (.4, 1.7), lambda u: 2.95)
with k.tai(0, 0, ZT):  # tầng đi, dưới mái chìa
    vach(k, COT, (SAN + .1, 4.6, 5.7), lambda u: moc(u, ZT) - .33)
for s in (1, -1):  # hai hông: kính theo đường lượn của mái
    with k.tai(s * 16.97, 0, 0, ry=s * math.pi / 2):
        e = np.linspace(-ZT, 5.9, 7) if s > 0 else np.linspace(-5.9, ZT, 7)
        vach(k, list(zip(e[:-1], e[1:])), (3.42, 4.6, 5.7), lambda u: moc(17, -s * u) - .33)
    k.them([(s * 16.98, 3.3, -5.9), (s * 16.98, moc(17, -5.9) - .3, -5.9), (s * 16.98, moc(17, -6.7) - .3, -6.72)], [[0, 1, 2][::s]], "#d5dadb")
with k.chat("son"):
    for x in (-9, 0, 9):  # ba cửa ra vào tầng dưới
        for s in (1, -1):
            k.hop("#e4e7e5", x + s * 1.9, 1.3, 6.3, .16, 2.36, .7, vat=.015)
        k.hop("#1d4a8c", x, 2.68, 6.4, 4.1, .46, .86, vat=.015)
        for u in (-1.75, -.9, 0, .9, 1.75):
            que(k, "#6f797e", x + u, 1.27, 6.52, .06, 2.3, .07)
        que(k, "#6f797e", x, 2.12, 6.52, 3.6, .07, .07)
        with k.chi("gan"):
            for u in (-.12, .12):
                que(k, "#e8ecec", x + u, 1.15, 6.58, .035, .7, .04)
        with k.tai(x, 0, 6.49):
            kinh_o(k, [(-1.75, -.9), (-.9, 0), (0, .9), (.9, 1.75)], .13, 2.42, "#1d3f42", "#5f9491", ho=.01, le=.02)
    for x in (-12, -4, 4, 12):  # cửa tầng đi, chỉ thấy từ xa nên gọn
        k.hop("#e4e7e5", x, 4.72, ZT + .2, 2.4, .16, .5, vat=.01)
        with k.chi("gan"):
            for u in (-1.15, 0, 1.15):
                que(k, "#e4e7e5", x + u, 4.1, ZT + .2, .09, 1.1, .1)
for x, s in ((-9, "GA ĐI"), (0, "SẢNH CHÍNH"), (9, "GA ĐẾN")):
    chu(k, s, x, 2.68, 6.84, .27, "#f4f4ee", 3.2, o="den", chat="kinh", day=0)
# chữ xanh đứng trên mép mái, cả mặt phố lẫn mặt sân đỗ
for z, ry, s in ((8.3, 0, 1), (-6.85, math.pi, -1)):
    for x, t in ((-8.9, "CẢNG HÀNG KHÔNG QUỐC TẾ TÂN SƠN NHẤT"), (8.9, "TAN SON NHAT INTERNATIONAL TERMINAL")):
        chu(k, t, s * x, .47, z, .6, "#1c4796", 16.4, ry=ry, o="den", chat="kinh", day=0, nang=lambda u, x=x: moc(x + u, z))
    with k.chat("son"), k.chi("gan"):
        k.ong("#6f7a80", [(x, moc(x, z) + .12, z - s * .04) for x in np.linspace(-17.4, 17.4, 15)], .025, 3)
with k.chat("son"):  # cột cây thép đỡ mái chìa, mỗi gốc toả bốn cành
    for x in (-15.2, -9.1, -3.05, 3.05, 9.1, 15.2):
        k.tien("#c2c8ca", [(SAN, .17), (4.9, .13)], 8, dau=False, tam=(x, 7.3))
        for dx in (-1.6, 1.6):
            for z in (6.0, 8.1):
                k.ong("#c2c8ca", [(x, 4.75, 7.3), (x + dx, moc(x + dx, z) - .36, z)], [.085, .055], 5)
    for z in (6.0, 8.1):
        k.ong("#aab1b4", [(x, moc(x, z) - .4, z) for x in np.linspace(-18.4, 18.4, 13)], .07, 5)
    P = vien(.1)  # tay vịn trên lan can cầu
    k.ong("#dfe3e3", [(x, 4.46, z) for x, z in P], .035, 4)
    with k.chi("gan"):
        for (x0, z0), (x1, z1) in zip(P, P[1:]):
            que(k, "#dfe3e3", (x0 + x1) / 2, 4.34, (z0 + z1) / 2, .04, .26, .04)
        for x in (-12.5, -10.5, -7.5, -2.4, 2.4, 7.5, 10.5, 12.5):  # cọc chắn xe
            k.tien("#b9bfc0", [(.12, .07), (.95, .07), (1.0, .04)], 5, tam=(x, 8.2))
        for x in (-6.7, 6.7):  # ghế chờ
            for i in range(4):
                que(k, "#7f898d", x - .9 + i * .6, .55, 6.62, .52, .05, .45), que(k, "#7f898d", x - .9 + i * .6, .84, 6.4, .52, .5, .05)
            que(k, "#5d666a", x, .46, 6.62, 2.4, .06, .08), que(k, "#5d666a", x - 1, .28, 6.62, .07, .34, .4), que(k, "#5d666a", x + 1, .28, 6.62, .07, .34, .4)
# lưng, phía sân đỗ: vách kính ngả ra ngoài kẻ ngang, tầng dưới tối cho xe hành lý
with k.tai(0, 0, -5.95, ry=math.pi):
    NG = math.atan(.2)
    with k.tai(0, 3.3, 0, rx=NG):
        vach(k, COT, (.0, .75, 1.5, 2.25, 3.0), lambda u: (moc(u, -6.72) - .3 - 3.3) / math.cos(NG), tat=.15)
    with k.chat("be-tong"):
        k.hop("#d9dbd8", 0, 3.18, .12, 34, .3, .3, vat=.02)
        k.hop("#a09d94", 0, .1, .5, 2.6, .2, .95, vat=.02)
        for x in np.linspace(-15, 15, 11):
            que(k, "#bdbcb4", x, 1.65, .1, .42, 3.0, .24)
    with k.chat("son"):
        for x in (-13.5, -10.5, -7.5, -4.5, 4.5, 7.5, 10.5, 13.5):  # khoang hành lý: cửa cuốn sâu
            que(k, "#30393c", x, 1.6, .0, 2.5, 2.75, .06)
            for i in range(5):
                que(k, "#8d979a", x, 1.62 + i * .29, .05, 2.4, .25, .05, rx=.12)
        k.hop("#596367", 0, 1.35, .03, 1.9, 2.3, .1, vat=.01)
        for s in (1, -1):
            que(k, "#8d979b", s * .45, 1.33, .1, .84, 2.15, .05)
        for s in (-1, 1):  # đầu ống lồng tôn xám, vòng cao su đón cửa máy bay
            for i in range(4):
                que(k, "#aeb6b9" if i % 2 else "#99a2a6", s * 9, 4.3, .2 + i * .19, 2.62 - .06 * (i % 2), 2.5, .19)
            que(k, "#d9dcdb", s * 9, 5.62, .5, 2.8, .12, 1.0)
            k.hop("#2d3335", s * 9, 4.3, .94, 2.5, 2.5, .12, vat=.03)
            que(k, "#46555b", s * 9, 4.2, 1.01, 1.2, 2.0, .02)
            que(k, "#c98f2e", s * 9, 3.0, .92, 2.7, .12, .16)
            k.tru("#a9b1b4", s * 9, 1.5, .72, .2, .24, 2.9, 8)
            with k.chi("gan"):
                for x in (-1.3, -.65, 0, .65, 1.3):
                    que(k, "#e3e7e7", s * 9 + x, 5.92, .95, .04, .5, .04)
                que(k, "#e3e7e7", s * 9, 6.17, .95, 2.7, .04, .04)
nhe_xong(k, ao=1.8, xa=2400)

k = Khoi("dai-khong-luu")  # đài cao 22 m theo dáng Tân Sơn Nhất: thân vuông thon trắng có rãnh sẫm giữa mỗi mặt, chồng tầng tối ở đỉnh
BT, TOI = "#e6e8e6", "#39444b"
rong = lambda y: 1.98 - .43 * (y / 15.6)  # nửa bề ngang thân
def thep_lang(k, P, c, vong):
    """Khối đứng theo viền P (đơn vị), mỗi mặt đỉnh riêng cho cạnh sắc. c: hàm(y, mặt). vong: [(y, tỉ lệ)]."""
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]
        V = [(p[0] * r, y, p[1] * r) for y, r in vong for p in (a, b)]
        k.them(V, [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(len(vong) - 1)], np.array([c(y, i) for y, _ in vong for _ in range(2)]))
MAT = [(-.84, 1), (-.27, 1), (-.27, .84), (.27, .84), (.27, 1), (.84, 1)]
VIEN = [(x * math.cos(a) + z * math.sin(a), z * math.cos(a) - x * math.sin(a)) for a in np.arange(4) * math.pi / 2 for x, z in MAT]
def vua_o(y, i):  # chân và dưới cổ sẫm nước mưa; lòng rãnh tối
    c = tron(BT, "#83857f", min(1, .5 * math.exp(-(y - .3) / .9) + .2 * math.exp(-(15.6 - y) / 1.0) + .1 * math.sin(y * 2.3 + i * 2.1) ** 2))
    return mau(c) * (.3 if i % 6 == 2 else .6 if i % 6 in (1, 3) else 1)
P8 = math.pi / 8
with k.chat("vua-min"):
    k.hop("#97938a", 0, .18, 0, 4.7, .36, 4.7, vat=.04)
    thep_lang(k, VIEN, vua_o, [(y, rong(y)) for y in (.3, 1.2, 2.6, 5, 8, 11, 13.6, 14.8, 15.7)])
    for s, z, d in ((1, 1.95, .8), (-1, -1.72, .5)):  # khối sảnh cửa trước, cửa sau
        k.hop("#cfd0cb", 0, 1.5, z, 1.9 if s > 0 else 1.5, 2.5, d, vat=.03)
    k.hop("#dedbd1", 0, 2.8, 2.05, 2.2, .14, 1.0, vat=.02)
    lang_tru(k, lambda y, i: tron("#7c8386", BT, (y - 15.4) / .8), 16, [(15.4, 1.5), (15.75, 1.9), (16.1, 2.55)])
with k.chat("son"):
    for i in range(4):
        with k.tai(ry=i * TAU / 4):
            for j in range(9):  # sàn ngang trong rãnh, giữa các ô kính cầu thang
                y = 3.4 + j * 1.45
                que(k, "#8c979c", 0, y, rong(y) * .84 + .03, .53 * rong(y), .16, .1)
            with k.chi("gan"):
                for s in (1, -1):  # chỉ lõm chạy suốt hai mảng trắng
                    k.ong("#9ba09f", [(s * .56 * rong(y), y, rong(y) + .004) for y in (3.0, 15.3)], .03, 3)
    # chồng tầng ở đỉnh: vành rộng, hành lang, buồng kính, mũ
    lang_tru(k, TOI, 16, [(16.1, 2.55), (16.14, 2.85), (16.42, 2.9)])
    lang_tru(k, "#2c363c", 16, [(16.42, 2.8), (17.1, 2.8)])
    lang_tru(k, TOI, 16, [(17.1, 2.9), (17.14, 3.1), (17.34, 3.1)], dinh=True)
    lang_tru(k, "#4a565d", 16, [(17.34, 2.3), (17.9, 2.34)], dinh=True)
    for i in range(16):
        with k.tai(ry=i * TAU / 16):
            k.ong("#5c686e", [(0, 17.86, 2.33), (0, 19.22, 2.66)], .05, 4)
            with k.chi("gan"):
                que(k, "#8a969b", 0, 16.76, 2.8, .07, .68, .07)
    for y, r in ((17.92, 2.36), (19.2, 2.66)):
        lang_tru(k, "#6d797f", 16, [(y - .05, r - .03), (y - .04, r + .05), (y + .04, r + .06), (y + .05, r - .03)])
    lang_tru(k, "#59646a", 16, [(19.2, 2.5), (19.24, 2.86), (19.3, 2.95)])
    lang_tru(k, TOI, 16, [(19.3, 2.95), (19.56, 2.93), (19.6, 2.8)], dinh=True)
    lang_tru(k, "#46525a", 16, [(19.6, 2.0), (20.08, 1.96)])
    lang_tru(k, "#56626a", 16, [(20.08, 2.12), (20.2, 2.12), (20.24, 2.0)], dinh=True)
    vong16 = lambda r, y: [(math.sin(i * TAU / 16) * r, y, math.cos(i * TAU / 16) * r) for i in range(17)]
    for y in (17.62, 17.95, 18.28):  # lan can hành lang
        k.ong("#aeb8bc", vong16(3.02, y), .03 if y > 18.2 else .018, 4)
    k.ong("#aeb8bc", vong16(2.72, 19.98), .02, 3)
    with k.chi("gan"):
        for i in range(32):
            with k.tai(ry=i * TAU / 32):
                que(k, "#aeb8bc", 0, 17.8, 3.02 if i % 2 == 0 else 2.96, .035, .96, .035)
                if i % 2 == 0:
                    que(k, "#aeb8bc", 0, 19.78, 2.72, .025, .4, .025)
    # ra đa xoay dạng thanh, cột thu lôi, ăng ten roi
    k.tien("#8f9a9f", [(20.2, .34), (20.62, .28), (20.66, .16), (20.95, .13)], 10, tam=(-.3, 0))
    with k.tai(-.3, 21.05, 0, ry=.35):
        k.hop("#e3e6e5", 0, 0, 0, 2.7, .24, .3, vat=.05)
        que(k, "#5b666c", 0, -.02, -.24, 1.0, .12, .2)
    k.ong("#cfd5d6", [(1.2, 20.2, -.6), (1.2, 21.9, -.6)], [.05, .02], 5)
    for i in range(4):
        a = P8 + i * TAU / 4
        k.ong("#cfd5d6", [(math.sin(a) * 2.6, 19.55, math.cos(a) * 2.6), (math.sin(a) * 2.6, 20.95 - .4 * (i % 2), math.cos(a) * 2.6)], [.03, .012], 4)
    with k.chi("gan"):
        k.hop("#b9c0c1", .5, 20.42, .9, .7, .4, .5, vat=.02)
    for s in (1, -1):  # khung cửa chính
        que(k, "#8a9295", s * .62, 1.42, 2.36, .1, 2.2, .1), que(k, "#8a9295", s * .03, 1.42, 2.35, .04, 2.1, .06)
    que(k, "#8a9295", 0, 2.5, 2.36, 1.34, .1, .1)
with k.o("den"), k.chat("kinh"):
    V, C = [], []
    for i in range(16):  # buồng kính: chân sẫm vì bàn điều khiển, trên soi trời
        for y, r, c in ((17.9, 2.33, "#141f25"), (18.4, 2.45, "#22363f"), (19.22, 2.64, "#5b7c88")):
            for a in (i, i + 1):
                V.append((math.sin(a * TAU / 16) * r, y, math.cos(a * TAU / 16) * r)); C.append(mau(c) * (1 + .09 * math.sin(i * 2.6)))
    k.them(V, [[6 * i + 2 * j, 6 * i + 2 * j + 1, 6 * i + 2 * j + 3, 6 * i + 2 * j + 2] for i in range(16) for j in (0, 1)], np.array(C))
    for i in range(4):
        with k.tai(ry=i * TAU / 4):
            for j in range(8):  # ô kính cầu thang chạy dọc rãnh
                y = 4.12 + j * 1.45
                tam(k, "#3a545e", 0, y, rong(y) * .84 + .03, .4 * rong(y), 1.2, rx=-math.atan(.43 * .84 / 15.6))
    for i in range(16):  # băng kính tầng kỹ thuật
        with k.tai(ry=(i + .5) * TAU / 16):
            tam(k, "#30454e", 0, 16.76, 2.8 * math.cos(math.pi / 16) + .012, .9, .5)
    tam(k, "#3a4d55", 0, 1.42, 2.36, 1.2, 2.12)
    with k.chat("men"):  # men để ảnh màu kính không bị kéo sang đỏ
        for x, y, z in ((1.2, 21.93, -.6), (2.9, 19.66, 0), (-2.9, 19.66, 0), (0, 19.66, 2.9), (0, 19.66, -2.9)):  # đèn báo độ cao
            k.cau("#c8261c", x, y, z, .07 if y > 20 else .1, .07 if y > 20 else .14, .07 if y > 20 else .1, 1)
cua_sau(k, 0, .36, -1.97, .95, 2.05, c="#8a9295", chat="son", canh="#5d696d", bac=None)
nhe_xong(k, ao=1.2, xa=2400)
k = Khoi("nha-chua-may-bay")  # vòm tôn sóng 18 x 14 m: sườn cong, tường hồi sau có cửa
def vom(r, u):  # điểm trên cung, r: tỉ lệ bán kính
    a = u * math.pi
    return -math.cos(a) * 9 * r, math.sin(a) * 7.4 * r


CUNG = np.linspace(0, 1, 25)
with k.o("tuong"), k.chat("ton"):
    k.them([(*vom(1, u), z) for u in CUNG for z in (7, -7)], [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(24)], "#ffffff", uv=[(z, u * 25.8) for u in CUNG for z in (7, -7)])
with k.chat("ton"):
    k.them([(*vom(.985, u), z) for u in CUNG for z in (7, -7)], [[2 * i + 1, 2 * i + 3, 2 * i + 2, 2 * i] for i in range(24)], "#7d878c", uv=[(z, u * 25.8) for u in CUNG for z in (7, -7)])
    for z, d in ((-6.9, 1), (-7.0, -1)):  # tường hồi, hai mặt
        k.them([(*vom(.99, u), z) for u in CUNG], [list(range(25))[::-d]], "#8f9aa3")
with k.chat("son"):
    k.them([(*vom(r, u), 7) for u in CUNG for r in (.985, 1)], [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1][::-1] for i in range(24)], "#5b6770")  # mép vòm
    for z in (-7.0, -3.5, 0, 3.5, 6.9):  # sườn thép trong, đai ngoài
        k.ong("#5b6770", [(*vom(.965, u), z) for u in CUNG[::2]], .09, 4)
    for x in (-3, 0, 3):
        k.hop("#6d777c", x, 3.3, -7.06, .14, 6.6 if x == 0 else 6.4, .1, vat=.01)
    k.hop("#6d777c", 0, 3.4, -7.05, 15.4, .14, .08, vat=.01)
so_sau(k, -4.6, 2.2, -7, 1.7, 1.1, "kinh", c="#5b6770", chat="son"), so_sau(k, 4.6, 2.2, -7, 1.7, 1.1, "kinh", c="#5b6770", chat="son")
cua_sau(k, 1.5, 0, -7, 1.1, 2.15, c="#5b6770", chat="son", canh="#7a3b30", bac=None)
nhe_xong(k)

# ===== CÂY ÍT MẶT =====
k = bat_dau("cay-nhe-1")
cay(k, [(0, -.1, 0), (.08, .8, .04), (-.03, 1.7, 0)], [.24, .18, .15], [((0, 3.6, 0), (1.5, 1.2, 1.45)), ((.95, 2.75, .5), (1, .8, .95)), ((-.95, 2.85, -.4), (1.05, .85, 1.05))], TAN, 100, .95, VO_XAM, ho=.5, canh=8, nhanh=3, sac=("#ccd4b8", "#fff6d0"))
xong(k, xa=300)
k = bat_dau("cay-nhe-2")
cay(k, [(0, -.1, 0), (-.06, 1.2, .04), (.05, 2.5, 0)], [.2, .15, .12], [((0, 5.1, 0), (1.15, 1.35, 1.15)), ((.35, 3.6, .25), (1.05, .8, 1.05)), ((-.4, 4.1, -.3), (.95, .85, 1.0))], LA_KEP, 105, .9, VO, ho=.5, canh=8, nhanh=3, sac=("#ccd8b4", "#fbffd0"))
xong(k, xa=300)
k = bat_dau("phuong-nhe")  # phượng đỏ: tán dù rộng, dẹt, cành uốn ngang
cay(k, [(0, -.1, 0), (.1, .7, .05), (-.02, 1.6, 0)], [.23, .17, .15], [((0, 3.7, 0), (1.35, .62, 1.35)), ((1.2, 3.25, .5), (1.05, .5, 1.05)), ((-1.1, 3.35, .6), (1.1, .5, 1.05)), ((-.1, 3.2, -1.15), (1.15, .5, 1.05))], PHUONG, 130, .66, "#847a6c", ho=.62, canh=8, nhanh=3, sac=("#ffd8d0", "#fff0e0"))
for t_ in ((.6, 3.05, 1.0), (-.9, 2.95, -.4), (.8, 2.95, -.7)):  # lá xanh lộ ra dưới tán hoa
    tan(k, t_, (.95, .3, .9), LA_KEP, 22, .8, ("#c8d4a8", "#eef0c0"), (0, 2, 0), 5, xa=False)
xong(k, xa=340)
k = bat_dau("dua-nhe")
dua(k, [(0, -.03, 0), (.1, 1.2, 0), (.34, 3.2, 0), (.5, 5.35, 0)], [.2, .14, .12, .1], 13, 2.95, 24, .7, 1, 5, 7, 8, .085)
xong(k, xa=300)
k = bat_dau("thong")
thong(k, 7, 1.75, .95, 18, moi=(9, 6))
xong(k, xa=320)
k = bat_dau("tre-nhe")
tre(k, 11, .75, 6.3, 2.9, 15, 1.05, 4, 6, .05, 0)
xong(k, xa=340)
k = bat_dau("co-thu")  # cây cổ thụ rễ khổng lồ, bạnh vè cao, rễ phụ buông
P = cay(k, [(0, -.35, 0), (.15, 1.5, .1), (.1, 3.4, -.05), (-.2, 5.6, .15)], [1.15, .95, .85, .62], [((0, 10.2, 0), (3.6, 2.0, 3.5)), ((3.1, 8.9, 1.1), (2.4, 1.5, 2.3)), ((-3.0, 9.0, -1), (2.5, 1.6, 2.4)), ((.5, 8.7, -3.1), (2.4, 1.4, 2.3)), ((-.9, 8.5, 2.3), (2.2, 1.3, 2.0))],
        NHO, 58, 1.35, "#75695a", "#8a7f6e", re=7, xoe=1.0, ho=.6, canh=14, nhanh=6, sac=("#bccab0", "#f4f4d4"), chum=8)
re_noi(k, .95, 2.4, 9, "#6c604f", 2.3)
for i in range(16):
    a, R = i * 2.39996, 1.3 + 1.9 * cay_that.g.random()
    x, z, h = math.cos(a) * R, math.sin(a) * R, 7.7 + cay_that.g.random()
    b = cay_that.g.uniform(0, 1)
    ong(k, "#7d705c", [(x * .9, h, z * .9), (x + .1, h * .55, z), (x * 1.02, -.1 if i % 3 else h * .3, z)], [.035, .04 + .03 * b, .06 + .06 * b if i % 3 else .008], 5, 4, xa=i % 3 == 1)
xong(k, ao=1.6, xa=760)
k = bat_dau("lua-khom")  # khóm lúa bậc thang, 1 m
g_ = cay_that.g
a = np.arange(9) * 2.39996
for x, z in np.stack([np.cos(a), np.sin(a)], 1) * (.40 * np.sqrt(np.arange(9) / 8))[:, None]:
    n = 11
    b = g_.uniform(0, TAU, n)
    co(k, np.stack([x + np.cos(b) * .03, 0 * b, z + np.sin(b) * .03], 1), b, .66 * g_.uniform(.7, 1.05, n), g_.uniform(.05, .3, n), .02, "#6b7f34", "#cdb85c", 3, g_.uniform(.15, .6, n))
xong(k, ao=.3, xa=300)

# Vật nhặt: chim Lạc vàng, dưa hấu, dừa... dùng cho nhiệm vụ
k = Khoi("chim-lac")  # chim Lạc trống đồng: mỏ dài, mào, cánh xoè, đúc vàng trong vành khắc răng cưa
def phang(P, c, d):  # tấm đúc dày 2d viền vát
    n = len(P)
    P = np.array(P)
    m_ = P.mean(0)
    T = m_ + (P - m_) * .9
    for s in (1, -1):
        V = [(x, y, s * d * .55) for x, y in P] + [(x, y, s * d) for x, y in T]
        F = [[i, (i + 1) % n, n + (i + 1) % n, n + i][::s] for i in range(n)] + [list(range(n, 2 * n))[::s]]
        k.them(V, F, c)
    k.them([(x, y, s * d * .55) for s in (1, -1) for x, y in P], [[(i + 1) % n, i, n + i, n + (i + 1) % n] for i in range(n)], c)
with k.chat("vang"):
    G = "#c9993a"
    phang([(.9, .1), (.42, .17), (.3, .2), (.24, .13), (.26, .04), (.4, .05)], G, .045)  # mỏ và đầu
    phang([(.3, .19), (.2, .34), (-.02, .46), (.06, .3), (.2, .16)], G, .035)  # mào
    phang([(.28, .15), (.26, .02), (.12, -.1), (-.12, -.16), (-.3, -.1), (-.32, .0), (-.1, .06), (.1, .1), (.2, .14)], G, .055)  # thân
    for i in range(4):  # lông cánh
        phang([(.04 - i * .1, .02), (-.12 - i * .1, .44 - i * .07), (-.26 - i * .1, .56 - i * .1), (-.24 - i * .1, .3 - i * .06), (-.1 - i * .09, -.02)], mau(G) * (1 - i * .06), .04 - i * .005)
    for i in range(3):  # đuôi
        phang([(-.26, -.02 - i * .03), (-.8 + i * .04, .02 - i * .14), (-.86 + i * .04, -.07 - i * .14), (-.24, -.09 - i * .02)], mau(G) * (.95 - i * .06), .035 - i * .005)
    for q in (0, 1):  # chân duỗi sau
        k.ong(G, [(-.08 - q * .08, -.13, 0), (-.32 - q * .06, -.32, 0), (-.5 - q * .06, -.34, 0)], .014, 4)
    for s in (1, -1):
        k.cau("#5a3f14", .33, .12, s * .043, .022, .022, .012, 1)
    k.vanh(G, 0, 0, 0, 1, .06, rx=math.pi / 2, canh=22, ngang=5).vanh(mau(G) * .8, 0, 0, 0, .885, .018, rx=math.pi / 2, canh=20, ngang=4)
    for i in range(36):  # răng cưa giữa hai vành
        a, b, c_ = [(i + q) * TAU / 36 for q in (0, 1, .5)]
        for s in (1, -1):
            k.them([(math.cos(a) * .96, math.sin(a) * .96, s * .015), (math.cos(b) * .96, math.sin(b) * .96, s * .015), (math.cos(c_) * .89, math.sin(c_) * .89, s * .015)], [[0, 1, 2][::s]], mau(G) * .85)
k.xong(dam=0, dat=False)

k = Khoi("thung-hang")  # thùng gỗ thưa đóng đinh
with k.chat("go-tron"):
    que(k, "#3a2c20", 0, .42, 0, .8, .74, .8)
    for i in range(5):
        y = .1 + i * .155
        for s in (1, -1):
            k.hop("#a38358", 0, y, s * .425, .9, .142, .025, vat=.004, lech=.25)
            k.hop("#a38358", s * .425, y, 0, .025, .142, .84, vat=.004, lech=.25)
    for i in range(6):
        k.hop("#a38358", -.375 + i * .15, .795, 0, .14, .025, .9, vat=.004, lech=.25)
    for s in (1, -1):
        for q in (1, -1):
            que(k, "#8a6c46", s * .39, .4, q * .458, .1, .8, .04)
            que(k, "#8a6c46", q * .435, .4, s * .39, .04, .8, .1)
        que(k, "#8a6c46", s * .38, .82, 0, .1, .025, .92)
        que(k, "#8a6c46", 0, .4, s * .452, .09, .92, .025, rz=.76)
nhe_xong(k, tia=6)

k = Khoi("ruong-bau")  # rương báu: ván sồi, nắp vòm ghép thanh, đai sắt tán đinh, khoá đồng
with k.chat("go-tron"):
    que(k, "#3f2a1c", 0, .43, 0, 1.3, .7, .8)
    for i in range(4):
        y = .13 + i * .186
        for s in (1, -1):
            k.hop("#6d452b", 0, y, s * .42, 1.36, .18, .05, vat=.007, lech=.2).hop("#6d452b", s * .665, y, 0, .05, .18, .82, vat=.007, lech=.2)
    for i in range(9):  # nắp vòm
        a = math.pi * (i + .5) / 9
        with k.tai(0, .83 + math.sin(a) * .395, math.cos(a) * .435, rx=-a + math.pi / 2):
            k.hop("#744a2e", 0, 0, 0, 1.36, .05, .163, vat=.007, lech=.2)
    for s in (1, -1):
        V = [(s * .665, .83 + math.sin(a) * .39, math.cos(a) * .43) for a in np.linspace(0, math.pi, 10)]
        k.them(V, [list(range(10))[::-s]], "#5a3823")
with k.chat("kim-loai"):
    for x in (-.62, -.2, .2, .62):
        P = [(x, .83 + math.sin(a) * .43, math.cos(a) * .47) for a in np.linspace(0, math.pi, 13)]
        for p, q in zip(P, P[1:]):
            m_ = (np.array(p) + q) / 2
            a = math.atan2(m_[1] - .83, m_[2])
            k.hop("#4b4844", *m_, .085, .02, .13, rx=-a + math.pi / 2, vat=.004)
        for s in (1, -1):
            k.hop("#4b4844", x, .42, s * .452, .085, .78, .016, vat=.004)
    for y in (.06, .77, .86):
        for s in (1, -1):
            k.hop("#4b4844", 0, y, s * .456, 1.4, .06, .016, vat=.004).hop("#4b4844", s * .694, y, 0, .016, .06, .92, vat=.004)
    for s in (1, -1):  # quai xách
        k.ong("#3a3835", [(s * .69, .56, .13), (s * .698, .42, .11), (s * .698, .4, 0), (s * .698, .42, -.11), (s * .69, .56, -.13)], .014, 5)
with k.chat("dong"), k.chi("gan"):  # đinh tán
    for x in (-.62, -.2, .2, .62):
        for a in np.linspace(.25, math.pi / 2, 4):
            k.cau("#a8843f", x, .83 + math.sin(a) * .445, math.cos(a) * .485, .014, muc=1)
        for y in (.18, .34, .5, .66):
            k.cau("#a8843f", x, y, .464, .014, muc=1)
with k.chat("vang"):
    k.hop("#c79a3e", 0, .78, .475, .24, .3, .04, vat=.015).tru("#c79a3e", 0, .78, .5, .001, .001, .001, 5)
    k.hop("#b88a34", 0, .93, .485, .1, .16, .03, vat=.01)
    que(k, "#1a1410", 0, .74, .5, .025, .08, .01)
    k.cau("#1a1410", 0, .79, .497, .025, .025, .01, 1)
nhe_xong(k, tia=8)

xuat("vung-mien", 1.2)
