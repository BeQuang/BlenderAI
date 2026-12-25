"""Phim Trường Sao Khuya: trường quay, cảnh dựng, máy quay, đồ đóng thế. Chạy: python3 phim_truong.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from nhe import *
from kien_truc import tuong, cua_so, cua_di, may_lanh, ong_nuoc, mang_dien
from giam_tai import giam

don_canh()
mac_dinh(nau="go-tron", xam="be-tong", be="go-tron", trang="voi")
TRANG, DO, VANG, DEN, XAM, GO, GO2 = "#dcd8cc", "#a3312c", "#d3a437", "#1f2022", "#868b8e", "#8d6a45", "#553924"


def sao(k, c, x, y, z, r, ry=0.0, day=.12):
    P = [(math.sin(i * TAU / 10) * (r if i % 2 == 0 else r * .42), math.cos(i * TAU / 10) * (r if i % 2 == 0 else r * .42)) for i in range(10)]
    with k.tai(x, y, z, ry=ry):
        k.them([(p, q, 0) for p, q in P] + [(0, 0, day * r)], [[10, (i + 1) % 10, i] for i in range(10)], c)


def chu(k, s, x, y, z, cao, c, rong=None, ry=0, o="goc", chat="son", day=.01, min_=2):
    """Chữ thật căn giữa tại (x, y, z), cao là chiều cao chữ hoa, rong là bề rộng tối đa. Bản xa thay bằng một vạch màu."""
    cv = bpy.data.curves.new("chu", "FONT")
    cv.body, cv.resolution_u, cv.align_x, cv.extrude = s, min_, "CENTER", day / 2
    ob = bpy.data.objects.new("chu", cv)
    me = ob.to_mesh()
    V, F = np.array([v.co for v in me.vertices]), [list(p.vertices) for p in me.polygons]
    ob.to_mesh_clear(); bpy.data.objects.remove(ob); bpy.data.curves.remove(cv)
    t = cao / .73
    ngang = min(1, rong / (np.ptp(V[:, 0]) * t)) if rong else 1
    V = np.c_[(V[:, 0] - (V[:, 0].max() + V[:, 0].min()) / 2) * t * ngang, V[:, 1] * t - cao / 2, V[:, 2] + day / 2]
    with k.tai(x, y, z, ry=ry), k.o(o), k.chat(chat):
        with k.chi("gan"):
            k.them(V, F, c)
        with k.chi("xa"):
            tam(k, c, 0, 0, .01, np.ptp(V[:, 0]) * .94, cao * .5)


def vai2(k, c, f, n, m):
    """Tấm vải hai mặt: f(u, v) -> điểm, u, v chạy 0..1."""
    V = [f(i / n, j / m) for i in range(n + 1) for j in range(m + 1)]
    F = [[i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1] for i in range(n) for j in range(m)]
    k.them(V, F, c).them(V, [g[::-1] for g in F], c)


def vach_ton(k, c, L, H, buoc=.4, go=.035, lech=.05):
    """Vách tôn sóng vuông hướng +z, giữa mép dưới ở gốc. Mỗi tấm rộng chừng 1 m hơi lệch màu."""
    n = max(1, round(L / buoc))
    b, C = L / n, mau(c)
    X = [(-L / 2 + (i + q) * b, z) for i in range(n) for q, z in ((0, 0), (.6, 0), (.68, go), (.92, go))] + [(L / 2, 0)]
    mc = np.repeat(1 + rng.uniform(-lech, lech, n // 4 + 2), 16)[:len(X)]
    V, M = [], []
    for y, t in ((0, .72), (.5, .95), (H, 1)):
        V += [(x, y, z) for x, z in X]
        M += [C * a * t for a in mc]
    q = len(X)
    k.them(V, [[r * q + i, r * q + i + 1, (r + 1) * q + i + 1, (r + 1) * q + i] for r in range(2) for i in range(q - 1)], np.array(M),
           nhe=([(-L / 2, 0, 0), (L / 2, 0, 0), (L / 2, H, 0), (-L / 2, H, 0)], [[0, 1, 2, 3]], [q + q // 2] * 4))


# ===== TRƯỜNG QUAY =====
k = Khoi("truong-quay")  # nhà trường quay 26 x 18 x 11 m, mặt tiền +z: chân tường xây, vách và mái tôn, cửa trượt lớn
giam(k)
k.mau_san = {"tuong": "#c4bda9"}
MAI = "#7f8a8e"
for (x, z, L, ry, lo) in ((0, 9, 26, 0, 1), (13, 0, 18, TAU / 4, 0), (0, -9, 26, TAU / 2, 0), (-13, 0, 18, -TAU / 4, 0)):
    with k.tai(x, 0, z, ry=ry):
        with k.chat("be-tong"):
            if lo:
                for a, b in ((-13, -4.5), (4.5, 8.9), (10.3, 13)):
                    k.hop("#8f8c82", (a + b) / 2, .6, -.1, b - a, 1.2, .3, vat=.02)
            else:
                k.hop("#8f8c82", 0, .6, -.1, L, 1.2, .3, vat=.02)
        with k.o("tuong"), k.chat("kim-loai"):
            if lo:
                for a, b, y0 in ((-13, -4.5, 1.2), (-4.5, 4.5, 5.6), (4.5, 8.9, 1.2), (8.9, 10.3, 2.4), (10.3, 13, 1.2)):
                    with k.tai((a + b) / 2, y0, 0):
                        vach_ton(k, "#ffffff", b - a, 8 - y0)
            else:
                with k.tai(0, 1.2, 0):
                    vach_ton(k, "#ffffff", L, 6.8)
        with k.chat("kim-loai"):
            k.hop("#646b6d", 0, 1.23, .04, L, .06, .09, vat=.01) if not lo else None
            for s in (1, -1):
                k.hop("#646b6d", s * (L / 2), 4.6, 0, .14, 6.8, .14, vat=.01)
n = 88  # mái vòm tôn chạy sóng theo chiều nước chảy
T = np.linspace(-TAU / 4, TAU / 4, 11)
X = [(-13.4 + (i + q) * 26.8 / n, h) for i in range(n) for q, h in ((0, 0), (.6, 0), (.7, .05), (.9, .05))] + [(13.4, 0)]
V = [(x, 8 + (2.94 + h) * math.cos(t), (9.35 + h) * math.sin(t)) for t in T for x, h in X]
loang = np.repeat(1 + rng.uniform(-.09, .06, n // 4 + 1), 16)[:len(X)]
q = len(X)
F = [[r * q + i, (r + 1) * q + i, (r + 1) * q + i + 1, r * q + i + 1] for r in range(10) for i in range(q - 1)]
M = np.array([mau(MAI) * loang[i] * (.8 + .25 * math.cos(t)) for t in T for i in range(q)])
with k.chat("kim-loai"):
    k.them(V, F, M, nhe=([(x, 8 + 3 * math.cos(t), 9.4 * math.sin(t)) for t in T for x in (-13.4, 13.4)], [[2 * r, 2 * r + 2, 2 * r + 3, 2 * r + 1] for r in range(10)], [r * q + q // 2 for r in range(11) for _ in (0, 1)]))
    k.them([(-13.4, 7.98, -9.3), (13.4, 7.98, -9.3), (13.4, 7.98, 9.3), (-13.4, 7.98, 9.3)], [[0, 1, 2, 3]], "#4b5052")
    for s in (1, -1):  # diềm hồi và máng xối
        k.ong("#5f676a", [(s * 13.4, 8 + 2.96 * math.cos(t), 9.36 * math.sin(t)) for t in T], .07, 6)
        k.hop("#6d7476", 0, 7.95, s * 9.3, 26.7, .2, .2, vat=.03)
        for x in (-12.6, 12.6):
            k.ong("#6d7476", [(x, 7.9, s * 9.28), (x, 7.6, s * 9.12), (x, .2, s * 9.12)], .07, 7)
for s in (1, -1):
    with k.o("tuong"), k.chat("kim-loai"), k.tai(s * 13, 0, 0, ry=s * TAU / 4):
        P = [(9.3 * math.sin(t), 8 + 2.93 * math.cos(t), 0) for t in T]
        k.them(P + [(0, 8, 0)], [[11, i + 1, i] for i in range(10)], "#e8e8e8")
        with k.chi("gan"):
            for i in range(-14, 15):
                h = 2.9 * math.sqrt(max(0, 1 - (i * .6 / 9.3) ** 2))
                k.hop("#ececec", i * .6, 8 + h / 2, .015, .08, h, .03, vat=.008)
    with k.chat("kim-loai"), k.tai(s * 13.03, 9.3, 0, ry=s * TAU / 4):  # ô thoáng lá sách
        k.hop("#4e5558", 0, 0, 0, 2.2, 1.1, .06, vat=.01)
        for i in range(8):
            k.hop("#7d8587", 0, -.45 + i * .128, .05, 2.05, .02, .12, rx=.6, vat=.004)
with k.chat("thep"):  # cầu thông gió xoay trên nóc
    for x in (-8, -2.6, 2.6, 8):
        k.tien("#a4a9aa", [(10.6, .3), (10.72, .3), (10.78, .4), (10.88, .42), (10.96, .28), (10.99, 0)], 14, tam=(x, 1.2), nep=.05, so_nep=12)
with k.chat("kim-loai"):  # hai cánh cửa trượt treo ray
    k.hop("#33373a", 0, 2.8, 8.92, 9, 5.6, .06)
    for s in (1, -1):
        with k.tai(s * 2.2, .08, 9.1):
            vach_ton(k, "#56636b", 4.36, 5.4, .22, .03, .03)
            for x in (-2.15, 0, 2.15):
                k.hop("#46525a", x, 2.7, .04, .12, 5.4, .07, vat=.008)
            for y in (.08, 1.9, 3.7, 5.34):
                k.hop("#46525a", 0, y, .045, 4.4, .12, .07, vat=.008)
            k.hop("#c9c4b4", -s * 1.95, 1.25, .1, .05, .5, .05, vat=.01)
        for x in (.9, 3.5):
            k.hop("#2c3032", s * x, 5.62, 9.16, .14, .3, .1, vat=.01)
    k.hop("#4a5154", 0, 5.78, 9.14, 13.2, .12, .2, vat=.01)
    for s in (1, -1):  # cọc chống va
        k.tru(VANG, s * 4.95, .5, 9.45 - .15, .08, .08, 1, 10).tru(DEN, s * 4.95, .72, 9.3, .083, .083, .16, 10)
with k.chat("be-tong"):
    k.hop("#99958a", 0, .04, 9.2, 9.4, .08, .4, vat=.01)
cua_di(k, 9.6, 0, 9.0, 1.4, 2.4, canh=1, c="#6f3a30", chat="kim-loai")
with k.chat("kim-loai"):
    k.hop("#5d6466", 9.6, 2.62, 9.22, 1.8, .06, .36, rx=.12, vat=.01)
    k.hop("#2b2d2e", 9.6, 2.9, 9.1, .5, .22, .1, vat=.02)
with k.o("sang"):  # đèn "đang quay"
    k.hop("#e2483a", 9.6, 2.9, 9.16, .42, .15, .03, vat=.006)
with k.chat("kim-loai"):  # biển hiệu khung thép
    k.hop("#7c2a26", 0, 6.8, 9.2, 14, 1.35, .1, vat=.01)
    for y in (6.1, 7.5):
        k.hop("#b9b2a0", 0, y, 9.22, 14.1, .08, .16, vat=.01)
    for s in (1, -1):
        k.hop("#b9b2a0", s * 7.02, 6.8, 9.22, .08, 1.48, .16, vat=.01)
chu(k, "TRƯỜNG QUAY SAO KHUYA", 0, 6.75, 9.255, .62, "#e4d9b8", rong=11, day=.05)
with k.chat("son"):
    for s in (1, -1):
        sao(k, VANG, s * 6.2, 6.8, 9.26, .42)
    chu(k, "SỐ 1", -9, 3.6, 9.05, 1.1, "#4c5458", rong=3, day=.01)
with k.chat("kim-loai"):
    for x in (-10.5, -3.5, 3.5, 10.5):  # đèn hắt biển
        k.ong("#33373a", [(x * .62, 7.55, 9.2), (x * .62, 7.8, 9.35), (x * .62, 7.72, 9.42)], .02, 5)
mang_dien(k, 11.6, 1.75, 9.1, .6, .9)
may_lanh(k, 12, 4.2, 9.25)
k.xong(ao=1.5, dam=.7, tia=10)

# ===== PHỐ DỰNG CẢNH =====
k = Khoi("phong-nen-pho")  # phố xưa: chỉ có mặt tiền, sau lưng là khung gỗ chống; 16 m
giam(k)
CUA = ("#3f5b4c", "#5c3b27", "#4b6470", "#6b4a30")
for i, (c, h, bien) in enumerate((("#c7a862", 6.4, "TIỆM MAY"), ("#a9614a", 7.4, "HIỆU ẢNH"), ("#93a898", 6.0, "TRÀ QUÁN"), ("#c3a196", 7.0, "NHÀ SÁCH"))):
    x = -6 + i * 4
    dat, ry = tuong(k, (x - 1.97, 0), (x + 1.97, 0), h, .22, lo=[(.75, 3.19, 0, 2.6), (.5, 1.52, h - 2.75, h - 1.05), (2.42, 3.44, h - 2.75, h - 1.05)], c=c, noi=False)
    cua_di(k, x, 0, 0, 2.44, 2.6, canh=4, c=CUA[i], kinh=.42)
    for u in (1.01, 2.93):
        cua_so(k, *dat(u, h - 1.9), 1.02, 1.7, c=CUA[i], chat="go", chop=CUA[i] if i == 1 else None)
    with k.chat("voi"):  # gờ phào, trụ giả, bệ
        V = "#d8d0ba"
        for y, w, d, t in ((h - .72, 3.94, .32, .1), (h - .62, 3.98, .4, .1), (h + .04, 4.0, .4, .12), (h + .16, 4.08, .5, .1), (3.12, 3.94, .32, .12)):
            k.hop(V, x, y, .02, w, t, d, vat=.015)
        for s in (1, -1):
            k.hop(V, x + s * 1.84, h / 2 - .4, .1, .24, h - .9, .1, vat=.012).hop("#8d877a", x + s * 1.84, .3, .12, .3, .6, .14, vat=.015)
        if i % 2:  # tấm trán giữa mái
            k.hop(V, x, h - .28, .13, 1.5, .46, .08, vat=.02)
        else:
            for u in np.linspace(-1.5, 1.5, 9):
                k.hop(V, x + u, h - .3, .13, .12, .42, .06, vat=.01)
    with k.chat("vai"):  # mái bạt sọc
        CB = ("#d6ccb4", ("#3f6a5e", "#8f3a30", "#4a5f78", "#8a5a34")[i])
        for j in range(10):
            a, b = x - 1.7 + j * .34, x - 1.36 + j * .34
            vai2(k, CB[j % 2], lambda u, v, a=a, b=b: (a + (b - a) * u, 3.02 - .34 * v + (-.05 * math.sin(v * math.pi)), .14 + .84 * v), 1, 3)
            vai2(k, CB[j % 2], lambda u, v, a=a, b=b: (a + (b - a) * u, 2.68 - v * (.12 + .06 * math.sin(u * math.pi)), .98), 3, 1)
    with k.chat("go"):  # khung chống sau lưng để trơ gỗ
        for s in (-1.3, 1.3):
            k.hop(GO, x + s, h / 2, -.16, .09, h, .09, vat=.006)
            L = math.hypot(h - .6, 2.4)
            k.hop(GO, x + s, (h - .6) / 2, -1.38, .08, L, .08, rx=math.atan2(2.4, h - .6), vat=.006)
            k.hop(GO, x + s, .06, -1.38, .09, .09, 2.5, vat=.006)
            k.hop(GO, x + s, h * .28, -.85, .06, .08, 1.35, vat=.006)
        for y in (.06, 2.85, h - .3):
            k.hop(GO, x, y, -.22, 3.9, .09, .05, vat=.006)
        k.hop("#4a3222", x, 3.42, .17, 2.3, .4, .05, vat=.01)
    chu(k, bien, x, 3.42, .198, .24, "#d9bd72", rong=2.0, day=.012)
    with k.chat("vai"):  # bao cát dằn chân chống
        for s in (-1.3, 1.3):
            k.cau("#9a8a68", x + s, .17, -2.35, .22, .1, .15, 2)
    with k.chi("gan"), k.chat("son"):
        k.ong("#26282a", [(x + 1.6, 3.9, .12), (x + 1.6, 3.95, .5), (x + 1.6, 3.8, .52)], .014, 5)
    with k.o("sang"):  # đèn lồng vải
        k.tien("#d8563c", [(3.4, .09), (3.46, .17), (3.58, .21), (3.7, .17), (3.76, .09)], 10, tam=(x + 1.6, .52), nep=.04, so_nep=8)
k.xong(ao=1.2, dam=.75, tia=8)

# ===== CỔNG CUNG DỰNG CẢNH =====
k = Khoi("phong-nen-cung")  # cổng cung đình dựng cảnh 16 m
giam(k)
SON, SON2 = "#8e3426", "#5c2219"
tuong(k, (-8, 0), (8, 0), 5.2, .5, lo=[(3 + a - 1.35, 3 + a + 1.35, 0, 3.5) for a in (0, 5, 10)], c="#a34a38", noi=False)
with k.chat("be-tong"):
    for a, b in ((-8, -6.35), (-3.65, -1.35), (1.35, 3.65), (6.35, 8)):
        k.hop("#8b877c", (a + b) / 2, .35, 0, b - a, .7, .62, vat=.03).hop("#9a968a", (a + b) / 2, .73, 0, b - a, .08, .68, vat=.02)
for x in (-5, 0, 5):
    with k.chat("go"):
        for s in (1, -1):
            k.hop(SON2, x + s * .64, 1.72, .02, 1.26, 3.4, .1, vat=.008)
            k.hop("#4a1a13", x + s * 1.3, 1.75, .06, .12, 3.5, .3, vat=.01)
        k.hop("#4a1a13", x, 3.44, .06, 2.7, .14, .34, vat=.01).hop("#4a1a13", x, .07, .06, 2.7, .14, .34, vat=.01)
    with k.chat("dong"):
        for i in range(8):
            for j in range(7):
                with k.chi("gan"):
                    k.them([(x - 1.12 + i * .32 + .045 * math.cos(a), .45 + j * .44 + .045 * math.sin(a), .072) for a in np.linspace(0, TAU, 6, endpoint=False)] + [(x - 1.12 + i * .32, .45 + j * .44, .115)], [[q, (q + 1) % 6, 6] for q in range(6)], "#b98d3c")
        for s in (1, -1):
            k.vanh("#b98d3c", x + s * .16, 1.55, .1, .09, .014, rx=TAU / 4, canh=10, ngang=5)
with k.chat("go-tron"):
    for x in (-7.4, -2.5, 2.5, 7.4):
        k.tien(SON, [(.4, .27), (2.6, .28), (5.1, .25)], 14, tam=(x, .55))
    for y, w, zz in ((5.02, 16.4, .55), (7.62, 9.2, .42)):  # đà sơn lam lục, đấu củng
        k.hop("#2f5a55", 0, y - .16, zz, w, .3, .2, vat=.012)
        k.hop("#39517a", 0, y - .16, zz + .105, w * .97, .14, .012, vat=.003)
        k.hop(SON, 0, y + .06, zz, w, .1, .3, vat=.01)
        m = round(w / .8)
        for i in range(m):
            u = -w / 2 + (i + .5) * w / m
            k.hop(("#39517a", "#2f5a55")[i % 2], u, y + .18, zz, .14, .14, .5, vat=.01).hop("#b08a3c", u, y + .29, zz + .1, .4, .09, .14, vat=.01)
with k.chat("be-tong"):
    for x in (-7.4, -2.5, 2.5, 7.4):
        k.tien("#a19c8f", [(0, .36), (.16, .36), (.22, .32), (.36, .36), (.42, .3)], 14, tam=(x, .55))
tuong(k, (-4, 0), (4, 0), 1.3, .4, y=6.75, c="#a34a38", noi=False)
with k.chat("go"):
    for u in np.linspace(-3.2, 3.2, 5):  # ô cửa song tầng trên
        k.hop(SON2, float(u), 7.12, .2, 1.1, .62, .06, vat=.01)
        for j in range(7):
            k.hop("#a8763a", float(u) - .42 + j * .14, 7.12, .24, .03, .54, .03, vat=.004)
mai_ngoi(k, 17.2, 3.3, 1.45, 14.6, 5.36, up=.35, cot=.36, hang=5, c1="#c08a35", o="goc", bo="#9c6c28")
y = mai_ngoi(k, 10.4, 3.0, 1.2, 8.0, 7.95, up=.3, cot=.36, hang=5, c1="#c08a35", o="goc", bo="#9c6c28")
with k.chat("go"):
    k.hop("#2c1c16", 0, 5.9, 1.2, 2.6, .8, .08, rx=.12, vat=.01).hop("#b08a3c", 0, 5.9, 1.17, 2.76, .94, .06, rx=.12, vat=.01)
    for x in (-6, -2.5, 2.5, 6):
        k.hop(GO, x, 2.45, -1.6, .12, 5.6, .12, rx=.5, vat=.008).hop(GO, x, .06, -1.6, .12, .12, 2.9, vat=.008)
    for y in (1.2, 4.2):
        k.hop(GO, 0, y, -.3, 15.6, .12, .08, vat=.008)
with k.tai(0, 5.9, 1.245, rx=.12):
    chu(k, "SAO KHUYA", 0, 0, 0, .42, "#d2a84a", rong=2.2, day=.02)
k.xong(ao=1.4, dam=.75, tia=8)

# ===== MÁY QUAY PHIM NHỰA =====
k = Khoi("may-quay")  # máy quay phim trên chân ba càng cao 1,8 m, ống kính +z
SON_DEN = "#2a2c2e"
for i in range(3):  # chân gỗ hai thanh, đầu bịt thép
    a = i * TAU / 3
    s, c = math.sin(a), math.cos(a)
    P = lambda t, e: (s * .5 * t + c * e, 1.3 * (1 - t), c * .5 * t - s * e)
    with k.chat("go-tron"):
        for e in (-.035, .035):
            k.ong("#8a6238", [P(.07, e), P(.6, e * .9)], .014, 6)
        k.ong("#7a5530", [P(.5, 0), P(.95, 0)], .016, 6)
    with k.chat("kim-loai"):
        k.ong(SON_DEN, [P(.02, -.05), P(.02, .05)], .022, 6).ong(SON_DEN, [P(.6, -.045), P(.6, .045)], .02, 6)
        k.ong("#6d7072", [P(.93, 0), P(1, 0)], [.02, .006], 6)
        k.ong(SON_DEN, [P(.62, 0), (0, .5, 0)], .007, 5)
    with k.chi("xa"), k.chat("go-tron"):
        k.ong("#7a5530", [P(.03, 0), P(1, 0)], .032, 4)
with k.chat("son"):
    k.tien(SON_DEN, [(1.24, .06), (1.28, .085), (1.32, .085), (1.335, .06), (1.36, .06), (1.375, .1), (1.39, .1)], 16)
    k.ong(SON_DEN, [(-.08, 1.35, -.05), (-.2, 1.25, -.36)], .011, 6).ong("#17181a", [(-.17, 1.275, -.29), (-.205, 1.247, -.37)], .017, 8)
    k.hop("#383b3d", 0, 1.55, -.02, .22, .32, .5, vat=.012)
    k.hop("#2c2e30", .118, 1.55, -.04, .02, .26, .4, vat=.006)
    k.hop("#2c2e30", 0, 1.725, -.02, .12, .03, .46, vat=.006)
    for z in (-.16, .16):  # hộp phim hai tang tròn
        with k.tai(0, 1.92, z, rz=TAU / 4):
            k.tien("#303335", [(-.06, .17), (-.055, .188), (.055, .188), (.06, .17)], 22)
            for s in (1, -1):
                k.tien("#4b4f51", [(.058, .12), (.068, .115), (.068, .05), (.078, .045), (.078, 0)] if s > 0 else [(-.078, 0), (-.078, .045), (-.068, .05), (-.068, .115), (-.058, .12)], 16, dau=False)
    k.hop("#303335", 0, 1.86, 0, .11, .22, .2, vat=.01)
    with k.tai(0, 1.57, .24, rx=TAU / 4):  # ống kính
        k.tien("#1c1d1f", [(0, .07), (.03, .075), (.03, .062), (.1, .062), (.1, .07), (.15, .07), (.15, .06), (.2, .066), (.26, .068), (.26, .056), (.22, .05)], 20, dau=False)
        for y in (.045, .125):
            k.tien("#3d4042", [(y - .012, .072), (y - .012, .076), (y + .012, .076), (y + .012, .072)], 20, dau=False)
    for s in (1, -1):
        k.ong("#4b4f51", [(s * .06, 1.42, .1), (s * .06, 1.42, .5)], .008, 6)
    for x, y, w, h in ((0, 1.69, .3, .02), (0, 1.45, .3, .02), (-.14, 1.57, .02, .26), (.14, 1.57, .02, .26)):  # hộp che nắng
        k.hop("#232527", x, y, .53, w, h, .1, vat=.004)
    k.hop("#232527", 0, 1.775, .56, .3, .012, .17, rx=-.35, vat=.003)
    k.ong("#232527", [(.13, 1.62, .1), (.18, 1.64, .02), (.18, 1.64, -.3)], .026, 10).ong("#141516", [(.18, 1.64, -.3), (.18, 1.64, -.36)], [.028, .038], 10)
    k.ong(SON_DEN, [(0, 1.7, .22), (0, 1.79, .2)], .01, 5)
with k.chat("kinh"), k.tai(0, 1.57, .46, rx=TAU / 4):
    k.tien("#3a4a63", [(0, .054), (.012, .035), (.018, 0)], 16)
with k.chat("thep"), k.chi("gan"):
    for y, z in ((1.44, .13), (1.66, .13), (1.44, -.21), (1.66, -.21)):
        k.cau("#9b9fa1", .128, y, z, .007, muc=1)
    k.ong("#9b9fa1", [(.128, 1.5, -.15), (.16, 1.5, -.15), (.16, 1.56, -.15)], .006, 5)
    k.hop("#a8842f", .13, 1.6, -.02, .004, .035, .12, vat=.001)
with k.o("sang"):
    k.cau("#ff3a2a", .08, 1.73, .235, .012, muc=1)
k.xong(ao=.4, dam=.6, tia=8, xa=700)

# ===== ĐÈN PHIM TRƯỜNG =====
k = Khoi("den-phim")  # đèn cao 3 m, chiếu +z
with k.chat("thep"):
    for i in range(3):
        a = i * TAU / 3
        s, c = math.sin(a), math.cos(a)
        k.ong("#8f9496", [(s * .04, 1.0, c * .04), (s * .6, .02, c * .6)], .015, 7).ong("#8f9496", [(s * .03, .42, c * .03), (s * .32, .5, c * .32)], .01, 6)
    k.ong("#8f9496", [(0, .35, 0), (0, 1.5, 0)], .024, 9).ong("#a4a8aa", [(0, 1.5, 0), (0, 2.2, 0)], .019, 9).ong("#b2b6b7", [(0, 2.2, 0), (0, 2.6, 0)], .014, 8)
with k.chat("son"):
    for i in range(3):
        a = i * TAU / 3
        k.ong("#17181a", [(math.sin(a) * .57, .045, math.cos(a) * .57), (math.sin(a) * .61, .012, math.cos(a) * .61)], .024, 7)
    for y, r in ((1.0, .05), (.42, .04), (1.5, .034), (2.2, .029)):
        k.tru("#1d1e20", 0, y, 0, r, r, .08, 12).ong("#1d1e20", [(0, y, 0), (.085, y, 0)], .008, 5).hop("#1d1e20", .09, y, 0, .012, .05, .02, vat=.003)
    # càng chữ U
    k.ong("#1d1e20", [(-.4, 2.95, 0), (-.4, 2.66, 0), (-.36, 2.6, 0), (.36, 2.6, 0), (.4, 2.66, 0), (.4, 2.95, 0)], .016, 6)
    for s in (1, -1):
        k.ong("#101112", [(s * .34, 2.95, 0), (s * .43, 2.95, 0)], .035, 9)
with k.tai(0, 2.95, 0, rx=.35):
    with k.chat("kim-loai"):
        B = "#7d3128"
        k.hop(B, 0, 0, -.02, .66, .66, .36, vat=.03).hop("#2a2c2e", 0, 0, -.23, .5, .5, .08, vat=.02)
        with k.chi("gan"):  # khe toả nhiệt
            for i in range(7):
                k.hop("#1b1c1e", 0, .335, -.15 + i * .045, .5, .02, .012, vat=.002)
                for s in (1, -1):
                    k.hop("#1b1c1e", s * .334, .1, -.15 + i * .045, .014, .3, .012, vat=.002)
        with k.tai(0, 0, .16, rx=TAU / 4):
            k.tien("#232527", [(0, .315), (.05, .315), (.05, .275), (.02, .27)], 26, dau=False)
        k.hop("#232527", 0, 0, .165, .66, .66, .02, vat=.004)
        # bốn lá chắn sáng hai mặt
        for s in (1, -1):
            k.hop("#1f2123", s * .47, 0, .33, .36, .62, .012, ry=s * -.8, vat=.003)
        k.hop("#1f2123", 0, .39, .32, .6, .26, .012, rx=-.95, vat=.003).hop("#1f2123", 0, -.39, .32, .6, .26, .012, rx=.95, vat=.003)
    with k.o("sang"), k.tai(0, 0, .185, rx=TAU / 4):  # thấu kính Fresnel: vòng đồng tâm
        k.tien("#fff0c4", [(0, .272), (.012, .25), (.004, .22), (.018, .2), (.008, .16), (.024, .14), (.014, .09), (.03, .06), (.034, 0)], 24)
with k.chat("cao-su"):
    k.ong("#141516", [(0, 2.8, -.25), (.05, 2.2, -.16), (.03, 1.2, -.07), (.1, .3, -.12), (.25, .012, -.3), (.1, .012, -.45), (-.25, .012, -.38)], .009, 6)
k.xong(ao=.4, dam=.6, tia=8, xa=500)

# ===== GHẾ ĐẠO DIỄN =====
k = Khoi("ghe-dao-dien")
VAI_GHE = "#26313f"
with k.chat("go-tron"):
    for s in (1, -1):
        for a in (1, -1):  # khung chữ X trước sau
            z = a * .2
            L = math.hypot(.56, .44)
            k.hop(GO, 0, .27, z + s * .012, .042, L, .022, rz=s * math.atan2(.56, .44), vat=.004)
        k.hop(GO, s * .3, .045, 0, .045, .035, .52, vat=.005).hop(GO, s * .29, .49, 0, .035, .04, .46, vat=.005)
        k.hop(GO, s * .31, .73, 0, .07, .025, .5, vat=.006)
        k.hop(GO, s * .31, .6, .2, .03, .26, .045, vat=.004).hop(GO, s * .31, .77, -.23, .03, .58, .045, vat=.004)
with k.chat("vai"):
    for d in (0, .006):
        vai2(k, VAI_GHE, lambda u, v, d=d: ((u - .5) * .6, .515 + d - .045 * math.sin(u * math.pi), (v - .5) * .42), 8, 2)
    vai2(k, VAI_GHE, lambda u, v: ((u - .5) * .62, .86 + v * .18, -.262 - .025 * math.sin(u * math.pi)), 8, 2)
    vai2(k, VAI_GHE, lambda u, v: ((u - .5) * .62, .86 + v * .18, -.2 - .025 * math.sin(u * math.pi)), 8, 2)
    for s in (1, -1):
        k.hop(VAI_GHE, s * .31, .95, -.23, .04, .18, .066, vat=.008)
chu(k, "ĐẠO DIỄN", 0, .95, -.284, .055, "#d8d2c0", rong=.42, ry=math.pi, day=.004)
with k.chat("thep"), k.chi("gan"):
    for z in (.225, -.225):
        k.cau("#a9a596", 0, .27, z, .012, muc=1)
    for s in (1, -1):
        k.cau("#a9a596", s * .328, .68, .2, .008, muc=1).cau("#a9a596", s * .328, .6, -.23, .008, muc=1)
k.xong(ao=.3, dam=.6, tia=8, xa=260)

# ===== BẢNG GÕ PHIM =====
k = Khoi("bang-keo")
with k.chat("go-tron"):
    k.hop("#2b2c2d", 0, .275, 0, .8, .53, .022, vat=.004)
with k.chat("son"):
    for j, rz in ((0, 0), (1, .32)):  # hai thanh gõ sơn sọc chéo
        with k.tai(-.4, .585 + j * .055, 0, rz=rz):
            for i in range(8):
                a, b, h = .8 * i / 8, .8 * (i + 1) / 8, .045
                e = .035 * (-1 if j else 1)
                xs = [max(0, a - e) if i else 0, (b - e) if i < 7 else .8, (b + e) if i < 7 else .8, (a + e) if i else 0]
                V = [(xs[0], -h, .02), (xs[1], -h, .02), (xs[2], h, .02), (xs[3], h, .02)]
                V += [(x, y, -.02) for x, y, _ in V]
                k.them(V, [[0, 1, 2, 3], [7, 6, 5, 4], [3, 2, 6, 7], [4, 5, 1, 0]] + ([[4, 0, 3, 7]] if i == 0 else []) + ([[1, 5, 6, 2]] if i == 7 else []), "#dedacd" if i % 2 else "#232425")
    for y in (.44, .33, .22):
        k.hop("#cfcabc", 0, y, .012, .74, .005, .003, vat=.0005)
    for x, y0, y1 in ((-.13, .33, .44), (.12, .33, .44), (0, .06, .22)):
        k.hop("#cfcabc", x, (y0 + y1) / 2, .012, .005, y1 - y0, .003, vat=.0005)
with k.chat("thep"):
    for x, y in ((-.36, .585), (-.36, .652)):
        with k.tai(x, y, .02, rx=TAU / 4):
            k.tien("#b0aea6", [(0, .016), (.006, .014), (.008, 0)], 10)
    k.hop("#a5a39b", -.36, .56, .014, .06, .11, .004, vat=.001)
for s, x, y, h, w in (("SAO KHUYA", 0, .485, .05, .5), ("CẢNH 12", -.25, .385, .034, .2), ("QUAY 3", 0, .385, .034, .2), ("CUỘN 7", .25, .385, .034, .2),
                      ("ĐẠO DIỄN", -.24, .29, .026, .22), ("QUAY PHIM", -.24, .17, .026, .24), ("NGÀY", .1, .17, .026, .2), ("ĐÊM  NGOẠI", .22, .1, .026, .24)):
    chu(k, s, x, y, .0112, h, "#d8d4c6", rong=w, day=.001, min_=1)
k.xong(ao=.15, dam=.4, tia=8, xa=160)

# ===== ĐỆM HƠI =====
k = Khoi("dem-hoi")  # đệm hơi đóng thế đường kính 14,8 m, cao 1,6 m, bạt nhựa may múi
N = 96
def dai(c, vong, day_=0.0):
    """Dải bạt: vong [(r, y, độ phồng ra, độ phồng lên)], phồng giữa các đường may (24 múi)."""
    V = []
    for r, y, fr, fy in vong:
        for i in range(N):
            a = i * TAU / N
            p = abs(math.sin(a * 12)) ** .6
            nhan = .012 * math.sin(a * 31 + y * 9) * (fr > 0)
            V.append((math.cos(a) * (r + fr * p + nhan), y + fy * p, math.sin(a) * (r + fr * p + nhan)))
    k.them(V, [[j * N + i, (j + 1) * N + i, (j + 1) * N + (i + 1) % N, j * N + (i + 1) % N] for j in range(len(vong) - 1) for i in range(N)], c)
with k.chat("son"):
    dai("#35557e", [(6.95, 0, .1, 0), (7.12, .25, .22, 0), (7.14, .5, .24, 0), (7.02, .76, .06, 0)])
    dai("#2c4a70", [(7.02, .76, .06, 0), (7.04, .84, .06, 0)])
    dai("#35557e", [(7.04, .84, .06, 0), (7.1, 1.08, .24, 0), (6.98, 1.34, .2, 0), (6.75, 1.52, .08, 0), (6.5, 1.56, 0, 0)])
    R = [(6.5, "#cfcabb"), (4.6, "#9c3731"), (2.8, "#cfcabb"), (1.2, "#9c3731"), (.02, None)]
    for (a, c), (b, _) in zip(R, R[1:]):
        dai(c, [(a + (b - a) * t, 1.56, 0, (0 if t in (0, 1) else .07) * min(1, (a + (b - a) * t) / 3)) for t in (0, .2, .5, .8, 1)])
with k.chat("vai"), k.chi("gan"):  # quai xách và dây neo
    for i in range(12):
        a = (i + .5) * TAU / 12
        with k.tai(math.cos(a) * 7.16, .82, math.sin(a) * 7.16, ry=-a + TAU / 4):
            k.ong("#c2b98f", [(-.22, .02, 0), (-.14, -.06, .08), (.14, -.06, .08), (.22, .02, 0)], .03, 6, det=.35)
with k.chat("cao-su"):  # hai ống bơm hơi
    for s in (1, -1):
        k.ong("#1c1d1f", [(s * .5, .3, 7.1), (s * .5, .28, 7.38)], .17, 14)
k.xong(ao=.8, dam=.6, tia=8)

# ===== ĐƯỜNG CHẠY ĐÀ =====
k = Khoi("duong-dien")  # đường nhựa chạy đà 156 x 9 m theo trục z
nx, nz = 10, 78
V, M = [], []
for j in range(nz + 1):
    for i in range(nx + 1):
        x = -4.5 + 9 * i / nx
        V.append((x, .06, -78 + 156 * j / nz))
        vet = .13 * math.exp(-((abs(abs(x) - 2.2) - .75) / .4) ** 2)  # hai vệt bánh xe sẫm bóng
        M.append(mau("#74736f") * (1 - vet + .06 * math.sin(j * .7 + i) * math.sin(j * .23) + float(rng.uniform(-.04, .04))))
with k.chat("nhua-duong"):
    k.them(V, [[j * (nx + 1) + i, (j + 1) * (nx + 1) + i, (j + 1) * (nx + 1) + i + 1, j * (nx + 1) + i + 1] for j in range(nz) for i in range(nx)], np.array(M))
    for s in (1, -1):
        k.them([(-4.5, 0, s * 78), (4.5, 0, s * 78), (4.5, .06, s * 78), (-4.5, .06, s * 78)], [[0, 1, 2, 3][::s]], "#5c5b58")
    for x, z, w, d in ((-2.4, -51, 2.2, 3.4), (1.8, -12, 3.1, 1.6), (-1.1, 33, 1.4, 5), (2.9, 58, 1.8, 2.6)):  # vá mặt đường
        tam(k, "#4f4e4b", x, .063, z, w, d, rx=-TAU / 4)
    for x, z0, z1, e in ((-1.4, -40, -26, .5), (-2.9, -40, -26, .5), (1.2, 10, 22, -.7), (2.7, 10, 22, -.7), (1.0, 60, 71, .2), (2.5, 60, 71, .2)):  # vết phanh cháy lốp
        q = [(x + e * t * t, z0 + (z1 - z0) * t) for t in np.linspace(0, 1, 6)]
        k.them([(a + b, .066, z) for a, z in q for b in (-.11, .11)], [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(5)], "#2c2b2a")
with k.chat("voi"):
    for i in range(20):  # vạch sơn mòn, đứt mép
        z = -74 + i * 7.8
        L = 3.6
        P = [(s * (.12 - float(rng.uniform(0, .03))), .068, z + (u - .5) * L) for u in np.linspace(0, 1, 7) for s in (-1, 1)]
        k.them(P, [[2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1] for j in range(6)], "#cfcabc")
    for s in (1, -1):
        for i in range(13):
            tam(k, "#c9c4b5", s * 4.2, .067, -72 + i * 12, .12, 11.96, rx=-TAU / 4)
with k.chat("be-tong"):
    for s in (1, -1):
        for i in range(52):
            c = tron(mau("#9a3d35" if i % 2 else "#cdc8bb"), mau("#8a857a"), float(rng.uniform(.05, .35)))
            hop_nhe(k, c, s * 4.6, .085, -76.5 + i * 3, .4, .17, 2.97, tren=(.8, .995))
nhe_xong(k, dam=0)

# ===== VÒNG LỬA =====
k = Khoi("vong-lua")  # vòng thép để bốc lửa, tâm cao 5,6 m, bán kính 3 m
THEP, CHAY = "#4a4c4d", "#2a2725"
with k.chat("kim-loai"):
    for z in (-.1, .1):
        k.vanh(CHAY, 0, 5.6, z, 3.07, .035, rx=TAU / 4, canh=30, ngang=6)
    k.vanh(CHAY, 0, 5.6, 0, 2.93, .04, rx=TAU / 4, canh=30, ngang=6)
    for i in range(36):  # thanh giằng và béc phun gas
        a = i * TAU / 36
        c, s = math.cos(a), math.sin(a)
        for z in (-.1, .1):
            k.ong(CHAY, [(c * 2.93, 5.6 + s * 2.93, 0), (math.cos(a + .087) * 3.07, 5.6 + math.sin(a + .087) * 3.07, z)], .013, 5)
        k.ong("#7a5c34", [(c * 2.9, 5.6 + s * 2.9, 0), (c * 2.83, 5.6 + s * 2.83, 0)], [.016, .024], 6)
    for s in (1, -1):
        for z in (-.12, .12):
            k.ong(THEP, [(s * 3.05, 5.3, z), (s * 3.4, .06, z * 1.6)], .045, 8)
        for i in range(9):
            t, u = i / 9, (i + 1) / 9
            e = 1 if i % 2 else -1
            P = lambda t, e: (s * (3.07 + .33 * t), 5.0 - 4.7 * t, e * (.12 + .07 * t))
            k.ong(THEP, [P(t, e), P(u, -e)], .018, 5)
        k.hop(THEP, s * 3.06, 5.3, 0, .2, .26, .34, vat=.01)
        for z in (-1, 1):  # chân đế và chống xiên
            k.ong(THEP, [(s * 3.23, 2.6, z * .12), (s * 3.4, .08, z * .93)], .035, 7)
            k.hop(THEP, s * 3.4, .02, z * .93, .24, .04, .2, vat=.005)
        k.hop(THEP, s * 3.4, .06, 0, .1, .08, 1.98, vat=.008)
    k.ong("#8a6a3a", [(3.0, 5.0, .03), (3.2, 3, .06), (3.36, .5, .1), (3.3, .14, .4)], .018, 6)
with k.chat("vai"):
    for s in (1, -1):
        for z in (-.62, .62):
            k.cau("#8d7f60", s * 3.38, .2, z, .16, .1, .24, 2)
k.xong(ao=.6, dam=.4, tia=6)

# ===== KHỐI NHÀ CHẠY MÁI =====
k = Khoi("nha-dung")  # 1 x 1 x 1 m, đáy ở 0, kéo giãn theo cảnh nên chi tiết chỉ nổi rất mỏng
k.mau_san = {"tuong": "#c9b490"}
with k.o("tuong"), k.chat("voi"):
    k.hop("#ffffff", 0, .48, 0, .96, .96, .96, vat=.004, chia=.2)
with k.chat("dat-nung"):
    k.hop("#8a857a", 0, .035, 0, .972, .07, .972, vat=.004)
    k.hop("#a39d90", 0, .485, 0, .976, .02, .976, vat=.004)
    k.hop("#a39d90", 0, .935, 0, .98, .02, .98, vat=.004)
    k.hop("#8f8a7e", 0, .97, 0, 1, .06, 1, vat=.006, chia=.25)
for ry in range(4):
    with k.tai(0, 0, 0, ry=ry * TAU / 4):
        for y, h in ((.24, .26), (.7, .27)):
            for x in (-.3, 0, .3):
                cua = y < .5 and x == 0 and ry == 0
                yy, hh = (.17, .3) if cua else (y, h)
                with k.chat("go"):
                    k.hop("#5a4330", x, yy, .481, .17, hh, .012, vat=.002)
                with k.chat("go" if cua else "kinh"), k.o("goc" if cua else "den"):
                    for s in (1, -1):
                        tam(k, "#6b4c33" if cua else "#4f6470", x + s * .038, yy, .4878, .066, hh - .03)
                if not cua:
                    with k.chat("dat-nung"):
                        k.hop("#a39d90", x, yy - hh / 2 - .008, .487, .19, .014, .022, vat=.002)
        with k.chat("nhua"):
            k.ong("#9c988c", [(.455, .93, .487), (.455, .05, .487)], .007, 6)
k.xong(ao=.2, dam=.5, tia=8, xa=440)

# ===== CỔNG PHIM TRƯỜNG =====
k = Khoi("cong-phim")  # 14 m
for s in (1, -1):
    x = s * 6.5
    with k.chat("gach"):
        k.hop("#a5614a", x, 3.3, 0, 1.2, 5.9, 1.2, vat=.015)
    with k.chat("be-tong"):
        k.hop("#8b877c", x, .3, 0, 1.42, .6, 1.42, vat=.03).hop("#a19c90", x, .64, 0, 1.34, .08, 1.34, vat=.02)
        for y, w, h in ((6.22, 1.34, .1), (6.34, 1.46, .14), (6.52, 1.6, .22)):
            k.hop("#a8a294", x, y, 0, w, h, w, vat=.02)
        k.tien("#a8a294", [(6.62, .3), (6.68, .3), (6.72, .16)], 14, tam=(x, 0))
    with k.chat("son"):
        k.tien("#26282a", [(6.7, .13), (6.76, .2), (6.8, .2)], 14, tam=(x, 0))
        for z in (1, -1):  # khung áp phích gắn trụ
            k.hop("#2a2c2e", x, 2.6, z * .61, .84, 1.3, .05, vat=.008).hop("#c9b98e", x, 2.6, z * .63, .74, 1.2, .02, vat=.003)
            k.hop("#7c2f2a", x, 2.42, z * .642, .6, .7, .01, vat=.002)
            sao(k, "#d9c48a", x, 2.5, z * .648, .2, 0 if z > 0 else math.pi, .03)
    with k.o("sang"):
        k.tien("#ffe9b8", [(6.78, .18), (6.86, .32), (7.05, .42), (7.23, .42), (7.42, .32), (7.55, .16), (7.6, 0)], 16, tam=(x, 0))
with k.chat("kim-loai"):  # hộp biển hình cuộn phim, khung thép
    k.hop("#242628", 0, 6.2, 0, 11.8, 1.5, .3, vat=.01)
    for y in (5.43, 6.97):
        k.hop("#6a6e70", 0, y, 0, 11.8, .07, .4, vat=.01)
    for i in range(6):
        k.hop("#5d6163", -5.5 + i * 2.2, 5.28, 0, .06, .26, .3, vat=.008)
    k.hop("#5d6163", 0, 5.16, 0, 11.8, .08, .1, vat=.008)
with k.chat("son"):
    for i in range(24):
        for y in (5.6, 6.8):
            for z in (1, -1):
                with k.tai(0, 0, 0, ry=0 if z > 0 else math.pi):
                    tam(k, "#cdc8b8", -5.52 + i * .48, y, .154, .24, .15)
for ry in (0, math.pi):
    with k.tai(0, 0, 0, ry=ry):
        chu(k, "PHIM TRƯỜNG SAO KHUYA", 0, 6.18, .15, .56, "#d2ad58", rong=8.6, chat="vang", day=.05)
        with k.chat("son"):
            for s in (1, -1):
                sao(k, "#c79a3a", s * 5.1, 6.2, .152, .4)
k.xong(ao=1.2, dam=.7, tia=8)

xuat("phim-truong", cach=30)
