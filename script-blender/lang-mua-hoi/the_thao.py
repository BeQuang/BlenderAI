"""Đồ thể thao và sân khấu: khung thành lớn, khán đài, dốc nhảy xe, sân khấu ngoài trời, quả bóng, cột đèn sân bóng.

Chạy: python3 the_thao.py  (hoặc blender -b -P the_thao.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *
from xe_co_khuon import hai_mat, hoan
from giam_tai import giam

don_canh()
mac_dinh(nau="go-tron", xam="be-tong", trang="son", be="go-tron")
MAU = ("#a83a32", "#c98f35", "#3f7a45", "#2f5f94", "#6d5490", "#b56a80")
NHOM, SAT = "#b9bec0", "#7f868a"


def gian(k, a, b, w=.3, c=NHOM, buoc=None, r=.024):
    """Giàn nhôm hộp: bốn ống dọc và thanh chéo dích dắc trên bốn mặt."""
    a, b = np.array(a, float), np.array(b, float)
    d = b - a; L = np.linalg.norm(d); d /= L
    u = np.cross(d, (0, 0, 1) if abs(d[2]) < .9 else (0, 1, 0)); u /= np.linalg.norm(u); v = np.cross(d, u)
    G = [(u * i + v * j) * w / 2 for i, j in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
    n = max(2, round(L / (buoc or w * 1.5)))
    with k.chat("thep"):
        for g in G:
            k.ong(c, [a + g, b + g], r, 6)
        with k.chi("gan"):
            for m in range(4):
                P = [a + d * L * i / n + G[(m + i % 2) % 4] for i in range(n + 1)]
                k.ong(c, P, r * .5, 4)
    with k.chi("xa"):
        k.hop(c, *((a + b) / 2), *(np.abs(b - a) + w * .5))


def ghe_nhua(k, c, x, y, z, w=.44, h=.36, d=.42):
    """Ghế nhựa đúc sân vận động: lòng ghế lõm, lưng cong, mép gập; (x, y, z) giữa mặt ngồi, nhìn về +z."""
    P = [(d * .52, -.05), (d * .5, .0), (d * .1, -.015), (-d * .38, .0), (-d * .5, .07), (-d * .58, h * .75), (-d * .62, h), (-d * .68, h - .02)]
    V = [(x + u * w / 2 * (1 - .12 * (i > 5)), y + q + .028 * u * u * (0 < i < 6), z + p + .03 * u * u * (i > 4)) for i, (p, q) in enumerate(P) for u in (-1, 0, 1)]
    F = [[i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3] for i in range(len(P) - 1) for j in (0, 1)]
    with k.chat("nhua"):
        k.them(V, F, c, lech=.1)
        with k.chi("gan"):
            k.them(np.array(V) - (0, .008, .008), [f[::-1] for f in F], c)
    with k.chi("xa"):
        k.hop(c, x, y, z, w, .06, d).hop(c, x, y + h / 2, z - d * .56, w, h, .06)


def bong_mui(k, R, mau_mieng, khe=.035, chia=2, lun=.03):
    """Quả bóng khâu 32 miếng (12 năm cạnh, 20 sáu cạnh), miếng phồng, đường may lõm. mau_mieng(so_canh, i) -> màu."""
    G = (1 + 5 ** .5) / 2
    A = np.array([p for a in (1, -1) for b in (G, -G) for p in ((0, a, b), (a, b, 0), (b, 0, a))], float)
    dv = lambda q: q / np.linalg.norm(q)
    ke = [[j for j in range(12) if abs(np.linalg.norm(A[i] - A[j]) - 2) < .01] for i in range(12)]
    mieng = [(5, dv(A[i]), [A[i] + (A[j] - A[i]) / 3 for j in ke[i]]) for i in range(12)]
    for a in range(12):
        for b in ke[a]:
            for c in ke[a]:
                if a < b < c and c in ke[b]:
                    T = [A[a], A[b], A[c]]
                    mieng.append((6, dv(sum(T)), [T[i] + (T[j] - T[i]) / 3 for i in range(3) for j in range(3) if i != j]))
    with k.chi("gan"):
        k.cau("#2b2a28", 0, 0, 0, R * (1 - lun), muc=2)
    for so, (n, t, P) in enumerate(mieng):
        u = dv(np.cross(t, (.3, 1, .2))); v = np.cross(t, u)
        P = sorted(P, key=lambda q: math.atan2(q @ v, q @ u))
        E = [P[i] + (P[(i + 1) % n] - P[i]) * q / chia for i in range(n) for q in range(chia)]
        m, g = len(E), sum(P) / n
        V = [t * R]
        for s, r in ((.55, 1.0), (1 - khe * 2, .997), (1 - khe * .6, 1 - lun)):
            V += [dv(g + (e - g) * s) * R * r for e in E]
        F = [[0, 1 + i, 1 + (i + 1) % m] for i in range(m)] + [[1 + q * m + i, 1 + (q + 1) * m + i, 1 + (q + 1) * m + (i + 1) % m, 1 + q * m + (i + 1) % m] for q in (0, 1) for i in range(m)]
        k.them(V, F, mau_mieng(n, so), nhe=([t * R] + [dv(e) * R for e in P], [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)], [0] * (n + 1)))


k = Khoi("cau-mon")  # khung thành 7,3 x 2,4 m, lưới mắt cáo; mặt trước hướng +z
for s in (1, -1):
    k.ong("#e4e4de", [(s * 3.66, 0, 0), (s * 3.66, 2.42, 0)], .062, 10)
    with k.chat("kim-loai"):  # khung đỡ lưới bằng ống kẽm, hàn vào cột
        k.ong("#a9aeae", [(s * 3.66, 2.40, 0), (s * 3.66, 2.3, -.9), (s * 3.66, 0.03, -2.0), (s * 3.66, 0.03, 0)], .024, 6)
        k.ong("#a9aeae", [(s * 3.66, 1.2, 0), (s * 3.66, 1.42, -1.33)], .017, 5)
        k.hop("#8d9291", s * 3.66, .008, 0, .24, .016, .24)
        with k.chi("gan"):
            for a in (-.09, .09):
                for b in (-.09, .09):
                    k.tru("#6e7272", s * 3.66 + a, .024, b, .012, .012, .018, 6)
            k.hop("#8d9291", s * 3.66, 2.33, .0, .15, .02, .15)
            for z in (-.7, -1.5):
                k.ong("#6e7272", [(s * 3.72, .09, z), (s * 3.66, .06, z), (s * 3.62, .0, z)], .009, 5)
k.ong("#e4e4de", [(-3.72, 2.44, 0), (3.72, 2.44, 0)], .062, 10)
with k.chat("kim-loai"):
    k.ong("#a9aeae", [(-3.66, .03, -2.0), (3.66, .03, -2.0)], .024, 6)
    k.ong("#a9aeae", [(-3.66, 2.3, -.9), (3.66, 2.3, -.9)], .017, 5)
SAU = [(2.4, -.05), (2.3, -.9), (1.53, -1.27), (.77, -1.63), (.03, -2.0)]
def luoi(u, t):  # điểm trên lưới: u ngang 0..1, t dọc 0..4; lưới chùng giữa các chỗ móc
    i = min(3, int(t)); f = t - i
    y, z = SAU[i][0] * (1 - f) + SAU[i + 1][0] * f, SAU[i][1] * (1 - f) + SAU[i + 1][1] * f
    v = math.sin(math.pi * u) ** .5 * math.sin(math.pi * min(1, t / 4))
    return (-3.66 + 7.32 * u, y - .07 * v, z + .10 * v + .015 * math.sin(u * 40))
with k.chat("vai"), k.chi("gan"):
    for i in range(1, 44):
        k.ong("#d5d8d3", [luoi(i / 44, t) for t in (0, 1, 2, 3, 4)], .0045, 3)
    for j in range(1, 18):
        k.ong("#d5d8d3", [luoi(u, j / 18 * 4) for u in np.linspace(0, 1, 9)], .0045, 3)
    for s in (-1, 1):  # lưới hông
        for i in range(1, 13):
            z = -2.0 * i / 13; y1 = 2.4 - .1 * (-z / .9) if z > -.9 else 2.3 * (2 + z) / 1.1
            k.ong("#d5d8d3", [(s * 3.66, .03, z), (s * 3.63, max(.05, y1), z)], .0045, 3)
        for j in range(1, 15):
            y = j * .16; z1 = -2 + y * 1.1 / 2.3 if y < 2.3 else -.8
            k.ong("#d5d8d3", [(s * 3.66, y, 0), (s * 3.64, y - .02, z1)], .0045, 3)
with k.chi("xa"):
    for i in range(1, 13):
        k.ong("#d5d8d3", [luoi(i / 13, t) for t in (0, 1, 4)], .008, 3)
    for j in range(1, 6):
        k.ong("#d5d8d3", [luoi(0, j * .66), luoi(1, j * .66)], .008, 3)
k.xong(dam=0, dat=False)

k = Khoi("khan-dai")  # khán đài 5 bậc, dài 14 m, mặt ngồi hướng +z
for i in range(5):
    y, z = .5 + i * .44, 1.6 - i * .85
    with k.chat("be-tong"):
        k.hop("#a9a59a", 0, y / 2, z, 14, y, .85, vat=.015, lech=.05)
        k.hop("#8f8b80", 0, y - .03, z + .43, 14, .06, .02, vat=.005)
        for x in (-2.35, 2.35):  # bậc lên xuống ở hai lối đi
            k.hop("#98948a", x, y - .33 if i else .13, z + .57, .8, .2 if i else .26, .3, vat=.01)
    for x0, n in ((-6.65, 8), (-1.72, 8), (2.98, 8)):
        with k.chat("kim-loai"):
            k.hop("#5b6166", x0 + 1.76, y + .2, z - .14, 3.85, .05, .06)
            for j in (0, .5, 1):
                k.hop("#5b6166", x0 + .1 + j * 3.3, y + .1, z - .14, .05, .2, .06)
        for j in range(n):
            ghe_nhua(k, MAU[3] if (i + j) % 9 else "#b9b6aa", x0 + j * .503, y + .24, z - .08)
with k.chat("kim-loai"):
    for x in (-6.8, -2.35, 2.35, 6.8):  # khung thép đỡ mái
        k.hop("#69747a", x, 2.65, -2.4, .16, 5.3, .16)
        k.hop("#69747a", x, .02, -2.4, .36, .04, .36)
        k.ong("#69747a", [(x, 5.2, -2.4), (x, 5.62, -.4), (x, 5.5, 2.0)], .06, 6)
        k.ong("#69747a", [(x, 3.9, -2.4), (x, 5.55, -.7)], .045, 6)
        k.ong("#69747a", [(x, 5.05, -2.35), (x, 5.35, 1.9)], .03, 5)
        for z in (-1.4, .1, 1.1):
            k.ong("#69747a", [(x, 5.2 + (z + 2) * .05, z - .3), (x, 5.55, z)], .02, 4)
    for z in (-2.3, -1.2, -.1, 1.0, 1.9):
        k.hop("#5e686d", 0, 5.6 - .03 * abs(z), z, 14, .08, .06)
    for x0, x1 in ((-6.95, -2.8), (-1.9, 1.9), (2.8, 6.95)):  # lan can trước
        for y in (.72, 1.1):
            k.ong("#8b9296", [(x0, y, 2.0), (x1, y, 2.0)], .022, 6)
        for x in np.linspace(x0, x1, 4):
            k.ong("#8b9296", [(x, .5, 2.0), (x, 1.1, 2.0)], .022, 6)
    for x in (-6.95, 6.95):
        k.ong("#8b9296", [(x, 1.5, 2.0), (x, 3.2, -2.1)], .022, 6)
        for i in range(5):
            k.ong("#8b9296", [(x, .5 + i * .44, 1.6 - i * .85), (x, 1.62 + i * .42, 1.65 - i * .85)], .018, 5)
with k.chat("ton", huong="z"):
    for i in range(14):
        k.hop("#7d99ab" if i % 5 else "#c4c8c2", -6.5 + i, 5.69 + .003 * (i % 2), -.25, 1.02, .03, 4.7, rx=-.012, vat=.004, lech=.05)
k.xong(dam=.45, tia=8, xa=2600)

k = Khoi("den-san")  # cột đèn sân bóng
with k.chat("kim-loai"):
    k.tien("#9aa3a6", [(0, .17), (5.5, .135), (11.0, .09), (11.3, .085)], 12)
    k.tien("#858d90", [(0, .3), (.035, .3), (.04, .2)], 12)
    with k.chi("gan"):
        for i in range(8):
            a = i * TAU / 8; k.tru("#5c6265", math.sin(a) * .25, .06, math.cos(a) * .25, .02, .02, .05, 6)
        for i in range(24):  # thang leo
            k.ong("#7d8588", [(-.12, 1.8 + i * .36, -.2), (.12, 1.8 + i * .36, -.2)], .01, 4)
        for x in (-.12, .12):
            k.ong("#7d8588", [(x, 1.6, -.2), (x, 10.5, -.18)], .012, 4)
        k.hop("#6f787c", 0, 1.1, .17, .22, .4, .1)  # hộp đấu dây
    for y in (10.72, 11.3):  # xà ngang mang đèn
        k.hop("#7b8488", 0, y, 0, 2.3, .08, .08)
    for x in (-.75, .75):
        k.hop("#7b8488", x, 11.0, -.02, .06, .62, .06)
for i in range(4):
    for j in range(2):
        with k.tai(-.86 + i * .575, 10.86 + j * .6, .05, rx=.32):
            with k.chat("son"):
                k.hop("#3c4144", 0, 0, 0, .46, .38, .1, vat=.02)
                with k.chi("gan"):  # cánh tản nhiệt và càng đỡ
                    for q in range(6):
                        k.hop("#34393c", -.18 + q * .072, 0, -.08, .012, .32, .07)
                    for s in (-1, 1):
                        k.hop("#7b8488", s * .242, -.05, -.03, .012, .26, .04)
            with k.o("den"), k.chat("kinh"):
                k.hop("#f3ecd2", 0, 0, .052, .41, .33, .012, vat=.004)
k.xong(dam=.2, tia=6)

k = Khoi("bong-da")  # quả bóng 22 cm, phóng to một chút cho dễ thấy
with k.chat("nhua"):
    bong_mui(k, .152, lambda n, i: "#26272a" if n == 5 else "#e6e3da")
k.xong(dam=0, dat=False)

k = Khoi("doc-nhay")  # dốc nhảy xe dài 9, rộng 4,4, cao 2,3 m; đầu cao ở +z
D, W, H = 4.5, 2.2, 2.3
def cao(t):
    return H * max(0, t) ** 1.35
N = 40  # tấm ván ngang ghép khít, đinh hai đầu
for i in range(N):
    t = (i + .5) / N; g = math.atan2(cao(t + .5 / N) - cao(t - .5 / N), 2 * D / N)
    with k.chat("go-tron", huong="x"):
        k.hop(("#9a7a56", "#8c6c4a", "#a5865f")[i * 7 % 3], 0, max(.022, cao(t) - .02), -D + t * 2 * D, 2 * W, .042, 2 * D / N / math.cos(g) - .012, rx=-g, vat=.004, lech=.1)
with k.chat("go-tron"):
    for x in (-2.08, -.7, .7, 2.08):  # đà dọc uốn theo mặt dốc, cột và giằng chéo
        P = [(x, cao(t) - .12, -D + t * 2 * D) for t in np.linspace(.17, .99, 9)]
        for a, b in zip(P, P[1:]):
            k.hop("#75553a", x, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, .08, .15, math.dist(a, b) + .02, rx=-math.atan2(b[1] - a[1], b[2] - a[2]), vat=.005)
        k.hop("#6b4d34", x, .05, .4, .1, .1, 8.1, vat=.006)
        for t in (.38, .55, .7, .85, .985):
            k.hop("#75553a", x, cao(t) / 2 - .06, -D + t * 2 * D, .1, cao(t) - .15, .1, vat=.006)
        if abs(x) > 1:
            for a, b in ((.55, .7), (.7, .85), (.85, .985)):
                z0, z1, y1 = -D + a * 2 * D, -D + b * 2 * D, cao(b) - .2
                k.hop("#80603f", x * 1.02, y1 / 2 + .05, (z0 + z1) / 2, .04, math.hypot(z1 - z0, y1 - .1), .1, rx=math.atan2(z1 - z0, y1 - .1), vat=.005)
    for t in (.55, .7, .85, .985):
        k.hop("#6b4d34", 0, cao(t) * .5, -D + t * 2 * D, 4.2, .12, .05, vat=.005)
    for s in (-1, 1):
        L = math.hypot(4.1, cao(.985) - .5)
        k.hop("#80603f", 0, cao(.985) / 2, D - .18, .1, L, .04, rz=s * math.atan2(4.1, cao(.985) - .4), vat=.005)
with k.chat("kim-loai"):  # nẹp tôn mép trên chống xe cày gỗ
    k.hop("#8d8f8c", 0, H - .008, D - .1, 4.38, .012, .3, rx=-.33)
with k.chat("nhua-duong"):  # mũi tên sơn đã mòn, nằm sát ván
    for i in range(3):
        for s in (1, -1):
            for q in range(4):  # chia ngắn để bám mặt cong
                u0, u1 = q / 4, (q + 1) / 4
                def d(u, z):
                    z = -D + (.3 + i * .2) * 2 * D + (1 - u) * .9 + z; return (s * u * 1.3, cao((z + D) / (2 * D)) + .012, z)
                V = [d(u0, 0), d(u0, -.38), d(u1, -.38), d(u1, 0)]
                k.them(V, [[0, 1, 2, 3] if s < 0 else [3, 2, 1, 0]], "#d8b04a")
for s in (1, -1):
    for i in range(5):
        t = .1 + i * .22; z = -D + t * 2 * D
        with k.chat("cao-su"):
            k.hop("#2c2c2c", s * (W - .06), cao(t) + .015, z, .13, .03, .13, rx=-.3)
        with k.o("den"), k.chat("kinh"):
            k.cau("#d84a30", s * (W - .06), cao(t) + .035, z, .045, .035, .045, muc=1)
k.xong(dam=.35, tia=6)

k = Khoi("san-khau")  # sân khấu ngoài trời: mặt sàn cao 0,6, mặt trước +z
giam(k)
with k.chat("go-tron"):
    for i in range(5):
        for j in range(3):
            k.hop("#3b3835", -4 + i * 2, .57, -2 + j * 2, 1.985, .05, 1.985, vat=.004, lech=.12)
with k.chat("vai"):  # váy sân khấu xếp nếp
    for a, b, ry, L in ((0, 2.96, 0, 10), (4.96, 0, math.pi / 2, 6), (-4.96, 0, -math.pi / 2, 6), (0, -2.96, math.pi, 10)):
        n = int(L * 12)
        with k.tai(a, 0, b, ry=ry):
            X = np.linspace(-L / 2, L / 2, n + 1)
            V = [(x, y, .025 * (i % 2) * (1.3 - y)) for y in (.0, .55) for i, x in enumerate(X)]
            k.them(V, [[i, i + 1, i + n + 2, i + n + 1] for i in range(n)], "#24222a")
for i in range(10):  # tấm led sàn
    for j in range(6):
        with k.o("den" if (i * 3 + j * 5) % 7 < 2 else "goc"), k.chat("kinh"):
            k.hop(MAU[(i + j * 2) % 6] if (i * 3 + j * 5) % 7 < 2 else "#23252b", -4.5 + i, .61, -2.5 + j, .97, .03, .97, vat=.006)
for s in (1, -1):
    for z in (-2.9, 2.6):
        gian(k, (s * 4.9, 0.05, z), (s * 4.9, 6.2, z), .28)
        with k.chat("kim-loai"):
            k.hop("#6c7174", s * 4.9, .025, z, .62, .05, .62)
    gian(k, (s * 4.9, 6.2, -2.76), (s * 4.9, 6.2, 2.46), .28)
    for j in range(3):  # chồng loa thùng: lưới sắt, tay xách, chân cao su
        with k.tai(s * 4.05, 1.06 + j * .92, 1.9, ry=-s * .06 * j):
            k.hop("#26262a", 0, 0, 0, 1.05, .9, .8, vat=.015)
            with k.chat("kim-loai"):
                k.hop("#3a3b3e", 0, 0, .405, .97, .82, .012, vat=.004)
            with k.chi("gan"):
                with k.chat("cao-su"):
                    with k.tai(0, -.02, .412, rx=math.pi / 2):
                        k.tien("#17171a", [(0, .36), (.022, .345), (.018, .3), (.004, .12), (.022, .09), (.03, 0)], 18)
                with k.chat("thep"):
                    for a in range(8):
                        k.cau("#8a8d90", math.sin(a * TAU / 8) * .345, -.02 + math.cos(a * TAU / 8) * .345, .435, .012, muc=1)
                    for x in (-.5, .5):
                        for y in (-.42, .42):
                            k.hop("#8a8d90", x, y, .38, .07, .07, .06)
                k.hop("#111214", s * .528, .1, 0, .01, .1, .24)
for z in (-2.9, 2.6):
    gian(k, (-4.76, 6.2, z), (4.76, 6.2, z), .28)
with k.chat("vai"):  # phông nhung xếp nếp
    n = 150
    X = np.linspace(-4.72, 4.72, n + 1)
    V = [(x, y, -2.8 + .055 * math.sin(i * 1.26) * q + .03 * math.sin(i * .37)) for y, q in ((.62, 1.25), (2.4, 1), (6.02, .6)) for i, x in enumerate(X)]
    F = [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in (0, 1) for i in range(n)]
    xa = [(-4.7, .62, -2.8), (4.7, .62, -2.8), (4.7, 6.02, -2.8), (-4.7, 6.02, -2.8)]
    k.them(V, F, "#6e1c26", nhe=(xa, [[0, 1, 2, 3]], [0, n, 3 * n + 2, 2 * n + 2]))
    k.them([(x, y, z - .1) for x, y, z in xa], [[3, 2, 1, 0]], "#1f1c22")
with k.chat("son"):  # màn hình led giữa phông, ghép từ các tấm
    k.hop("#17181b", 0, 3.75, -2.62, 5.1, 2.96, .12)
with k.o("den"), k.chat("kinh"):
    for i in range(5):
        for j in range(3):
            k.hop(("#1d3350", "#2b3f63", "#574561")[j], -2 + i, 2.8 + j * .95, -2.555, .985, .935, .02, vat=.003)
for z, n in ((2.6, 8), (-2.35, 8)):  # đèn par treo trên giàn
    for i in range(n):
        x = -4.2 + i * 1.2
        with k.tai(x, 5.86, z, rx=.75 if z > 0 else -.55, ry=math.pi if z > 0 else 0):
            k.tien("#1d1e21", [(-.17, .1), (-.16, .115), (.06, .105), (.13, .06), (.14, 0)], 9, dau=True)
            with k.o("den"), k.chat("kinh"):
                k.tru(MAU[(i + (z < 0) * 3) % 6], 0, -.172, 0, .098, .098, .012, 9)
        with k.chi("gan"):
            k.ong("#1d1e21", [(x - .13, 5.86, z), (x - .13, 6.02, z), (x + .13, 6.02, z), (x + .13, 5.86, z)], .012, 4)
k.xong(dam=.4, tia=8)

xuat("the-thao", 1.5)
