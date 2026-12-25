"""Nhà Truyền Thống: bốn dãy mái ngói quanh giếng trời, cửa mở hướng +z, tường trong để trưng bày.

Chạy: python3 bao_tang.py  rồi  python3 dong_goi.py
"""
from nhe import *
from kien_truc import tuong
from giam_tai import giam

don_canh()
mac_dinh(nau="go-tron", xam="be-tong", trang="voi", be="be-tong")
VOI, GO, GO2, DA, DA2, VANG = "#d6c59c", "#6d4229", "#4b2c1c", "#a8a092", "#8e8779", "#b98f3c"
W, D, CAO = 15.0, 10.0, 6.4  # nửa rộng, nửa sâu, chiều cao tường
SAN = .5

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


k = Khoi("bao-tang")
giam(k, sai=.009, be=.12, chia=2.5, khuat=0)
# Nền đá sâu xuống đất, sân gạch và bậc thềm
with k.chat("be-tong"):
    k.hop(DA2, 0, SAN / 2 - 1.03, 0, 2 * W + 1.5, SAN + 1.94, 2 * D + 1.5, vat=.03)
    for x, z, w, d in ((0, D + .62, 2 * W + 1.6, .5), (0, -D - .62, 2 * W + 1.6, .5), (W + .62, 0, .5, 2 * D + .8), (-W - .62, 0, .5, 2 * D + .8)):
        k.hop(DA, x, SAN - .06, z, w, .14, d, vat=.02)
    for i in range(3):
        k.hop(DA, 0, SAN - .16 * (i + 1) - .5, D + .8 + .4 * i + .2, 8, 1, .45 + .4 * i, vat=.02)
    for s in (1, -1):  # thành bậc
        k.hop(DA2, s * 4.2, .12, D + 1.5, .4, .7, 1.5, vat=.04)
def tam_san(c, x, z, w, d, y):
    n, m = max(1, round(w / 1.6)), max(1, round(d / 1.6))
    V = [(x - w / 2 + w * i / n, y, z - d / 2 + d * j / m) for i in range(n + 1) for j in range(m + 1)]
    k.them(V, [[i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j] for i in range(n) for j in range(m)], c)
with k.chat("gach-san"):
    tam_san("#a8694c", 0, .2, 2 * W, 2 * D + .4, SAN + .012)
with k.chat("gach-bong"):
    tam_san("#c9bfa8", 0, 0, 8.6, 6.2, SAN + .03)
with k.chat("be-tong"):  # viền đá quanh giếng trời
    for x, z, w, d in ((0, 3.2, 9.0, .24), (0, -3.2, 9.0, .24), (4.4, 0, .24, 6.2), (-4.4, 0, .24, 6.2)):
        k.hop(DA, x, SAN + .02, z, w, .06, d, vat=.012)

def tru(c, x, y, z, r, h, tren):
    """Trụ đứng hơi phình giữa, y là chân trụ."""
    k.tien(c, [(y, r), (y + h * .35, r * 1.03), (y + h, tren)], 14, tam=(x, z))

for a, b, lo in (((-W, D), (W, D), [(W - 3.6, W + 3.6, 0, 4.8)]), ((W, D), (W, -D), []), ((W, -D), (-W, -D), []), ((-W, -D), (-W, D), [])):
    dat, ry = tuong(k, a, b, CAO, .4, SAN, lo=lo, c=VOI, oc=1.0)
    L = math.dist(a, b)
    for u0, u1 in (((0, W - 3.8), (W + 3.8, L)) if lo else ((0, L),)):  # chân tường đá, phào gỗ, hai mặt
        x, y, z = dat((u0 + u1) / 2, 0)
        with k.tai(x, SAN, z, ry=ry):
            with k.chat("be-tong"):
                k.hop("#8a8274", 0, .32, 0, u1 - u0 + (.46 if not lo else .2), .64, .48, vat=.02)
                k.hop("#a39b8b", 0, .67, 0, u1 - u0 + (.5 if not lo else .22), .07, .53, vat=.015)
            with k.chat("go-tron"):
                k.hop(GO, 0, CAO - .18, 0, u1 - u0 + .1, .32, .5, vat=.02)
with k.chat("go-tron"):
    k.hop(GO2, 0, SAN + 4.72, D, 7.7, .3, .72, vat=.02).hop(GO, 0, SAN + 4.98, D, 7.9, .1, .82, vat=.015)
    k.hop(GO, 0, SAN + CAO - .18, D, 7.8, .32, .5, vat=.02)
    k.hop("#2c1b14", 0, SAN + 5.55, D + .27, 3.6, .84, .08, rx=.06, vat=.015)
    for s in (1, -1):
        k.hop(VANG, 0, SAN + 5.55 + s * .44, D + .29, 3.76, .06, .1, vat=.01).hop(VANG, s * 1.85, SAN + 5.55, D + .29, .06, .9, .1, vat=.01)
        k.hop(GO2, s * 3.62, SAN + 2.35, D, .3, 4.7, .72, vat=.02)
with k.tai(0, SAN + 5.55, D + .315, rx=.06):
    chu(k, "NHÀ TRUYỀN THỐNG", 0, 0, 0, .34, VANG, rong=3.2, chat="son", day=.03)
with k.chat("go"):
    for s in (-1, 1):  # cánh cửa bức bàn mở dạt ra: khung, ván, song con tiện
        for q in (0, 1):
            x = s * (4.38 + q * 1.24)
            for e in (-.55, .55):
                k.hop(GO, x + e, SAN + 2.25, D + .31, .13, 4.3, .09, vat=.01)
            for y, h in ((.2, .2), (1.0, .12), (2.35, .14), (4.3, .2)):
                k.hop(GO, x, SAN + y, D + .31, 1.0, h, .08, vat=.01)
            k.hop(GO2, x, SAN + .6, D + .3, .98, .7, .04, vat=.01).hop(GO2, x, SAN + 1.68, D + .3, .98, 1.24, .04, vat=.01)
            k.hop("#7d4e32", x, SAN + 1.68, D + .33, .66, .9, .03, vat=.012)
            for j in range(7):
                k.hop("#7d4e32", x - .42 + j * .14, SAN + 3.3, D + .31, .035, 1.8, .035, vat=0, chia=9)
# cửa sổ tròn chữ thọ hai bên
for s in (-1, 1):
    with k.tai(s * 10.6, SAN + 3.3, D + .2, rx=TAU / 4), k.chat("son"):
        k.tien("#2a2320", [(.01, 1.05), (.012, 0)], 28)
    with k.tai(s * 10.6, SAN + 3.3, D + .22):
        with k.chat("be-tong"):
            k.vanh("#a39b8b", 0, 0, 0, 1.12, .1, rx=TAU / 4, canh=18, ngang=5)
        with k.chat("go-tron"):
            for x, y, w, h in ((0, 0, .08, 1.9), (0, .3, 1.5, .08), (0, -.3, 1.5, .08), (0, .62, 1.1, .08), (0, -.62, 1.1, .08), (0, 0, 1.9, .08)):
                k.hop("#7a3427", x, y, .04, w, h, .07, vat=.01)
            for e in (1, -1):
                for y in (.46, -.46):
                    k.hop("#7a3427", e * .5, y, .04, .08, .34, .07, vat=.01)
                k.hop("#7a3427", e * .74, 0, .04, .08, .6, .07, vat=.01).hop("#7a3427", e * .3, 0, .04, .08, .6, .07, vat=.01)
            k.vanh("#7a3427", 0, 0, .04, .98, .04, rx=TAU / 4, canh=18, ngang=5)

# Mái vành: diềm ngoài, nóc, diềm trong quanh giếng trời
def vong(a, b, y):
    return [(-a, y, b), (a, y, b), (a, y, -b), (-a, y, -b)]

NG, NO, TR = vong(W + 1.5, D + 1.5, SAN + CAO - .1), vong(9.4, 6.5, SAN + CAO + 3.1), vong(4.5, 3.3, SAN + CAO + .5)

def doc_mai(A, B, o_ngoi, vong_, vut):
    """Một vành mái: mặt dưới ván gỗ, trên là từng hàng ngói ống, dốc võng, góc hơi vểnh."""
    for i in range(4):
        a0, a1, b0, b1 = (np.array(p, float) for p in (A[i], A[(i + 1) % 4], B[i], B[(i + 1) % 4]))
        L, doc = np.linalg.norm(a1 - a0), np.linalg.norm((b0 + b1 - a0 - a1) / 2)
        diem = lambda u, t, len_=0: (a0 + (a1 - a0) * u) * (1 - t) + (b0 + (b1 - b0) * u) * t + (0, len_ - vong_ * math.sin(t * math.pi) + vut * abs(2 * u - 1) ** 7 * (1 - t) ** 2, 0)
        n, m = max(2, round(L / o_ngoi)), 2
        song = [(0, 0), (.46, 0), (.58, .1), (.86, .1)]  # lòng máng rồi viên ống
        U = [((j + q) / n, h) for j in range(n) for q, h in song] + [(1, 0)]
        q, V, M = len(U), [], []
        lech = np.repeat(rng.uniform(.84, 1.1, n + 1), 4)[:q]
        # mỗi hàng ngói gối lên hàng dưới một nấc nhỏ
        H = [v for r in range(m) for v in ((r / m, .035), ((r + 1) / m, 0))]
        for r, (t, g) in enumerate(H):
            for c, (u, h) in enumerate(U):
                V.append(diem(u, t, h + g * (h > 0)))
                M.append(mau("#a4573a") * lech[c] * (1 if h else .72) * (.86 + .14 * ((r // 2 * 7 + c // 4 * 3) % 5) / 4))
        F = [[r * q + c, r * q + c + 1, (r + 1) * q + c + 1, (r + 1) * q + c] for r in range(0, len(H), 2) for c in range(q - 1)]
        F += [[r * q + c + 1, r * q + min(c + 4, q - 1), r * q + c + 3, r * q + c + 2] for r in range(2, len(H), 2) for c in range(0, q - 1, 4)]  # bịt đầu viên ống, máng thì liền
        P = [diem(u, t, .06) for t in (0, .5, 1) for u in np.linspace(0, 1, 9)]
        nhe = (P, [[r * 9 + c, r * 9 + c + 1, r * 9 + c + 10, r * 9 + c + 9] for r in range(2) for c in range(8)], [min(len(H) - 1, r + r // 2) * q + min(q - 3, round(c / 8 * n) * 4 + 2) for r in range(3) for c in range(9)])
        with k.chat("dat-nung"):
            k.them(V, F, np.array(M), nhe=nhe)
        with k.chat("go"):
            P = [diem(u, t, -.1) for t in (0, .5, 1) for u in np.linspace(0, 1, 13)]
            k.them(P, [[r * 13 + c, r * 13 + c + 13, r * 13 + c + 14, r * 13 + c + 1] for r in range(2) for c in range(12)], "#6b4a33")
            P = [diem(u, 0, h) for h in (-.24, .02) for u in np.linspace(0, 1, 13)]
            k.them(P, [[c, c + 1, c + 14, c + 13] for c in range(12)], GO2).them(P, [[c + 13, c + 14, c + 1, c] for c in range(12)], GO2)
            with k.chi("gan"):  # rui dưới mái
                for j in range(1, int(L / .9)):
                    u = j / int(L / .9)
                    k.ong("#5a3b28", [diem(u, .02, -.16), diem(u, .98, -.16)], .05, 4)

doc_mai(NG, NO, .55, .28, .38)
doc_mai(TR[::-1], NO[::-1], .55, .1, 0)
BO = "#8d7c68"
with k.chat("dat-nung"):
    for i in range(4):
        a, b = np.array(NO[i]), np.array(NO[(i + 1) % 4])
        L = np.linalg.norm(b - a)
        with k.tai(*((a + b) / 2 + (0, .16, 0)), ry=i * TAU / 4):  # bờ nóc xây gạch trát vữa
            k.hop(BO, 0, 0, 0, L + .3, .42, .34, vat=.03).hop("#9c8b76", 0, .24, 0, L + .4, .09, .46, vat=.03)
        x, y, z = NG[i]
        P = [np.array(NG[i]) * (1 - t) + np.array(NO[i]) * t + (0, .16 - .28 * math.sin(t * math.pi) + .38 * (1 - t) ** 2, 0) for t in np.linspace(1, 0, 7)]
        sx, sz = np.sign(x), np.sign(z)
        P += [np.array((x + sx * .4, y + .82, z + sz * .4)), np.array((x + sx * .62, y + 1.2, z + sz * .62)), np.array((x + sx * .55, y + 1.42, z + sz * .55))]
        k.ong(BO, P, [.2] * 6 + [.19, .13, .07, .03], 8)
        k.ong("#9c5a40", [np.array(TR[i]) + (0, .1, 0), (np.array(TR[i]) + NO[i]) / 2 + (0, .04, 0), np.array(NO[i]) + (0, .1, 0)], .13, 7)  # máng xối góc trong
with k.chat("men"), k.tai(0, SAN + CAO + 3.3, 6.5):  # mặt trời khảm sành giữa nóc
    k.vanh("#4f7f86", 0, .8, 0, .5, .09, rx=TAU / 4, canh=24, ngang=6)
    with k.tai(0, .8, 0, rx=TAU / 4):
        k.tien("#c9a04a", [(-.09, 0), (-.06, .32), (0, .42), (.06, .32), (.09, 0)], 22)
    for a in range(12):  # lưỡi lửa cong
        q = a * TAU / 12
        P = lambda r, e: (math.cos(q + e) * r, .8 + math.sin(q + e) * r, 0)
        k.ong("#c98a3a" if a % 2 else "#a8553a", [P(.55, 0), P(.75, .1), P(1.02 if a % 2 else .88, -.04)], [.08, .06, .012], 6)
    k.hop("#8d7c68", 0, .12, 0, 1.5, .28, .32, vat=.04)
# Cột gỗ quanh giếng trời và cột hiên, đế đá tiện
def cot_go(x, z, r, y0, y1):
    with k.chat("be-tong"):
        k.hop(DA2, x, y0 + .07, z, r * 3.4, .14, r * 3.4, vat=.02)
        k.tien(DA, [(y0 + .14, r * 1.45), (y0 + .2, r * 1.6), (y0 + .28, r * 1.45), (y0 + .34, r * 1.15)], 16, tam=(x, z))
    with k.chat("go-tron"):
        tru(GO, x, y0 + .3, z, r, y1 - y0 - .3, r * .88)
for sx in (-1, 1):
    for sz in (-1, 1):
        cot_go(sx * 4.6, sz * 3.4, .22, SAN, SAN + CAO + .4)
        with k.chat("go-tron"):  # xà nối vào tường
            k.hop(GO2, sx * 9.8, SAN + CAO - .3, sz * 3.4, 10.2, .3, .2, vat=.02).hop(GO2, sx * 4.6, SAN + CAO - .3, sz * 6.7, .2, .3, 6.4, vat=.02)
with k.chat("go-tron"):
    for s in (1, -1):
        k.hop(GO2, 0, SAN + CAO + .12, s * 3.4, 9.6, .3, .22, vat=.02).hop(GO2, s * 4.6, SAN + CAO + .12, 0, .22, .3, 7.2, vat=.02)
for s in (-1, 1):
    for x in (4.4, 13.8):
        cot_go(s * x, D + 1.05, .18, SAN - (.5 if x < 5 else 0), SAN + CAO - .2)
    with k.chat("go-tron"):
        k.hop(GO2, s * 9.1, SAN + CAO - .3, D + 1.05, 9.4, .24, .16, vat=.02)
    for x, y, z in ((2.6, 4.0, D + 1.1), (8.6, 5.4, -6.8), (8.6, 5.4, 6.8)):  # đèn lồng
        with k.o("den"), k.chat("vai"):
            k.tien("#c9853c", [(SAN + y - .36, .16), (SAN + y - .26, .27), (SAN + y, .34), (SAN + y + .26, .27), (SAN + y + .36, .16)], 16, tam=(s * x, z), nep=.03, so_nep=12)
        with k.chat("go-tron"):
            for e in (-.38, .38):
                k.tru(GO2, s * x, SAN + y + e, z, .17, .17, .06, 12)
            k.ong(GO2, [(s * x, SAN + y + .4, z), (s * x, SAN + (6.5 if y < 5 else 7.4), z)], .012, 4)
        with k.chat("vai"):
            k.ong("#8f2f28", [(s * x, SAN + y - .4, z), (s * x, SAN + y - .8, z)], [.02, .045], 6)
k.xong(ao=1.4, dam=.75, tia=8)

k = Khoi("be-trung-bay")  # bệ gỗ sơn then viền vàng, mặt đá trắng, trên cao 1 m
with k.chat("be-tong"):
    k.hop(DA2, 0, .05, 0, 1.5, .1, 1.5, vat=.01).hop(DA, 0, .14, 0, 1.36, .08, 1.36, vat=.015)
with k.chat("go-tron"):
    k.hop("#4a1f1a", 0, .53, 0, 1.08, .72, 1.08, vat=.01)
    k.hop("#5c2a21", 0, .215, 0, 1.2, .08, 1.2, vat=.015).hop("#5c2a21", 0, .875, 0, 1.2, .07, 1.2, vat=.015)
    for ry in range(4):
        with k.tai(ry=ry * TAU / 4):
            for s in (1, -1):
                k.hop("#5c2a21", s * .52, .54, .54, .1, .62, .05, vat=.006)
            k.hop("#5c2a21", 0, .8, .54, .96, .08, .05, vat=.006).hop("#5c2a21", 0, .29, .54, .96, .08, .05, vat=.006)
with k.chat("dong"):
    k.hop(VANG, 0, .918, 0, 1.225, .02, 1.225, vat=.004)
    for ry in range(4):
        with k.tai(ry=ry * TAU / 4), k.chi("gan"):
            for s in (1, -1):
                k.hop(VANG, s * .455, .545, .545, .012, .43, .012, vat=.002).hop(VANG, 0, .545 + s * .21, .545, .91, .012, .012, vat=.002)
    k.hop("#a8823a", 0, .545, .556, .56, .24, .016, vat=.004)
    for x in (-.25, .25):
        for y in (.45, .64):
            k.cau("#7d5f2a", x, y, .566, .009, muc=1)
with k.chat("son"), k.chi("gan"):
    for y, w in ((.6, .36), (.545, .44), (.5, .4)):
        k.hop("#4b3a1d", 0, y, .565, w, .016, .002, vat=.0004)
with k.chat("men"):
    k.hop("#cfc9bb", 0, .964, 0, 1.26, .072, 1.26, vat=.012)
k.xong(ao=.4, dam=.6, tia=8, dat=False)

k = Khoi("be-tuong")  # bệ đá tròn giữa giếng trời, thân chạm cánh sen
with k.chat("be-tong"):
    k.tien(DA2, [(0, 1.9), (.13, 1.9), (.15, 1.88), (.15, 1.74), (.27, 1.74), (.29, 1.72), (.29, 1.5)], 40)
    k.tien("#9a9284", [(.28, 1.5), (.34, 1.5), (.38, 1.4), (.44, 1.32), (.64, 1.3), (.7, 1.36), (.78, 1.46)], 40, dau=False)
    k.tien("#b5ad9d", [(.78, 1.42), (.79, 1.47), (.86, 1.48), (.88, 1.46), (.88, 1.38), (.96, 1.37), (.98, 1.35), (.98, 0)], 40)
    for i in range(24):  # cánh sen ngửa
        a = i * TAU / 24
        with k.tai(math.cos(a) * 1.33, .43, math.sin(a) * 1.33, ry=-a + TAU / 4):
            V = [(-.15, 0, 0), (.15, 0, 0), (.165, .16, .03), (.09, .28, .08), (0, .33, .11), (-.09, .28, .08), (-.165, .16, .03), (0, .12, .075)]
            k.them(V, [[7, j, (j + 1) % 7] for j in range(7)], "#aba393")
k.xong(ao=.5, dam=.7, tia=8, dat=False, xa=1100)
xuat("bao-tang", 0)
