"""Các vùng quê: bản mây, đồi chè, rừng tháp, miền Tây, bãi biển, vịnh, sân bay; cây ít mặt để trồng nhiều. Xuất vung-mien.glb."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nhe import *
import cay_that
from cay_that import *
from do_vung import *
from mat_sau import cua_sau, ong_sau, so_sau

don_canh()
mac_dinh(nau="go", be="voi", trang="voi", xam="be-tong", do="dat-nung", vang="tranh", xanh_la="la-xanh")
GO, GO_SAM, TRANH, TRANH2 = "#8b5e38", "#5a3620", "#b8964f", "#8f7238"
TR = "#f7f2e6"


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

# ===== CHÙA NÚI =====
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
# ===== ĐỒI CHÈ =====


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
