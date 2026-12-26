"""Hội An và Nam Trung Bộ: Chùa Cầu, nhà phố cổ, hội quán Phúc Kiến, Mỹ Sơn, Nha Trang, Mũi Né, cửa hang Sơn Đoòng, tượng Phật.

Mỗi mô hình là một hàm chạy hai lần: lần đầu đủ nét, lần sau (XA bật) tự rút gọn thành bản nhìn xa.
"""
from chung import *

don_canh()
XA = False
SON2, GO, GO2, GO3 = "#5d3a2a", "#86593f", "#624232", "#a67452"
DA, DA2, DA3 = "#8e9390", "#aaa79b", "#6d716f"
VOI, REU = "#e2dac6", "#4f5638"
NGOI, NGOI2 = "#77675b", "#8a5a45"  # ngói âm dương nâu xám, ngói mới
GACH, GACH2 = "#ad7c62", "#936a53"  # gạch Chăm
O_NGOI, O_GACH, O_DA, O_VOI, O_GO = "goc.ngoi-ong", "goc.gach", "goc.da", "goc.voi", "goc.go"
DEN = ("#d0402e", "#e39a34", "#c84f7a", "#3f8fa8", "#dfc25a", "#5f9a58")


# ---------- đồ nghề ----------
def hop(k, c, x, y0, z, w, h, d, o=None, ry=0, tren=None, lech=.04, day=False):
    """Hộp đặt theo chân: y0 là mặt dưới."""
    with k.o(o or k.o_mau):
        hop_nhe(k, c, x, y0 + h / 2, z, w, h, d, ry=ry, tren=tren, lech=0 if XA else lech, day=day)


def chi(k, *a, **kw):
    """Chi tiết nhỏ, bản xa bỏ qua."""
    if not XA:
        hop(k, *a, **kw)


def hai_mat(k, V, c):
    """Miếng mỏng nhìn được cả hai mặt."""
    n = len(V)
    k.them(list(V) * 2, [list(range(n)), list(range(2 * n - 1, n - 1, -1))], c)


def cot(k, c, x, y0, z, h, r, tang=True, o="goc"):
    n = 4 if XA else 8
    with k.o(o):
        k.tien(c, [(y0, r * 1.06), (y0 + h, r)], n, dau=False, tam=(x, z))
        if tang and not XA:
            k.tien(DA2, [(y0 - .02, r * 1.75), (y0 + .16, r * 1.7), (y0 + .24, r * 1.1)], 8, dau=False, tam=(x, z))


def vach_cong(k, c, x, y0, z, W, H, w, h, D, ry=0, vuong=False, o=O_GACH, vien=None, long="#a08c80", tran=True):
    """Khối tường dày D có lối đi xuyên qua: vòm tròn (hoặc vuông), `vien`: màu viền đá quanh vòm."""
    n = 1 if vuong else 6 if XA else 10
    if vuong:
        P = [(-w / 2, 0), (-w / 2, h), (w / 2, h), (w / 2, 0)]
    else:
        hs = max(.1, h - w / 2)
        a = np.linspace(math.pi, 0, n + 1)
        P = [(-w / 2, 0)] + [(math.cos(t) * w / 2, hs + math.sin(t) * (h - hs)) for t in a] + [(w / 2, 0)]
    with k.tai(x, y0, z, ry=ry), k.o(o):
        for s in (1, -1):
            f = (lambda u, y: (u, y, D / 2)) if s > 0 else (lambda u, y: (-u, y, -D / 2))
            q = [[(-W / 2, 0), (-w / 2, 0), (-w / 2, H), (-W / 2, H)], [(w / 2, 0), (W / 2, 0), (W / 2, H), (w / 2, H)]]
            q += [[P[i], P[i + 1], (P[i + 1][0], H), (P[i][0], H)] for i in range(1, len(P) - 2)]
            for r in q:
                k.them([f(*p) for p in r], [[0, 1, 2, 3]], c, lech=0)
            if vien and not XA:
                e = .28
                R = [(p[0] * (1 + 2 * e / w), p[1] + (e if 0 < i < len(P) - 1 else 0) * (p[1] / h)) for i, p in enumerate(P)]
                g = (lambda u, y: (u, y, D / 2 + .07)) if s > 0 else (lambda u, y: (-u, y, -D / 2 - .07))
                with k.o(O_DA):
                    for i in range(len(P) - 1):
                        k.them([g(*P[i]), g(*P[i + 1]), g(*R[i + 1]), g(*R[i])], [[0, 1, 2, 3]], vien, lech=.08)
        for i in range(len(P) - 1):
            (u0, v0), (u1, v1) = P[i], P[i + 1]
            k.them([(u0, v0, -D / 2), (u1, v1, -D / 2), (u1, v1, D / 2), (u0, v0, D / 2)], [[0, 1, 2, 3]], long)
        for s in (1, -1):
            k.them([(s * W / 2, 0, s * D / 2), (s * W / 2, 0, -s * D / 2), (s * W / 2, H, -s * D / 2), (s * W / 2, H, s * D / 2)], [[0, 1, 2, 3]], c)
        if tran:
            k.them([(-W / 2, H, D / 2), (W / 2, H, D / 2), (W / 2, H, -D / 2), (-W / 2, H, -D / 2)], [[0, 1, 2, 3]], c)


def mai(k, c, x, y, z, w, d, wi, di, h, up=.5, bo=None, cuon=.7, song=0, vong=1.35, duoi=SON2, nt=4, diem=None):
    """Mái bốn dốc võng, mép w x d ở độ cao y, thu về wi x di ở y+h. `song`: khoảng cách gờ ngói ống dựng thật."""
    nu, nt = (2, 1) if XA else (8, nt)
    X, Z, Xi, Zi = w / 2, d / 2, wi / 2, di / 2
    bo = bo or mau(c) * 1.15
    c0 = mau(c)

    def diem_(mat, u, t):
        cao = h * t ** vong + up * np.abs(u) ** 4 * (1 - t) ** 2
        toe = up * .4 * np.abs(u) ** 6 * (1 - t) ** 2
        a, ai, b, bi = (X, Xi, Z, Zi) if mat % 2 == 0 else (Z, Zi, X, Xi)
        p, q = u * (a * (1 - t) + ai * t) + np.sign(u) * toe, b * (1 - t) + bi * t + toe
        return [np.stack([p, cao, q], -1), np.stack([q, cao, -p], -1), np.stack([-p, cao, -q], -1), np.stack([-q, cao, p], -1)][mat]
    with k.tai(x, y, z):
        us, ts = np.linspace(-1, 1, nu + 1), np.linspace(0, 1, nt + 1)
        L = nu + 1
        for m in range(4):
            U, T = np.meshgrid(us, ts)
            V = diem_(m, U.ravel(), T.ravel())
            C = np.outer((.80 + .24 * T.ravel()) * (1 if XA else rng.uniform(.9, 1.08, U.size)), c0)
            with k.o(O_NGOI):
                k.them(V, [[j * L + i, j * L + i + 1, (j + 1) * L + i + 1, (j + 1) * L + i] for j in range(nt) for i in range(nu)], C)
            P = diem_(m, us, np.zeros(L))
            if not XA:
                k.them(np.concatenate([P - (0, .17, 0), P + (0, .02, 0)]), [[i, i + 1, L + i + 1, L + i] for i in range(nu)], diem or c0 * 1.25)
            # gầm mái
            u2 = us[::2] if not XA else us
            A, B = diem_(m, u2, np.zeros(len(u2))) - (0, .17, 0), diem_(m, u2, np.full(len(u2), .6)) - (0, .22, 0)
            q = len(u2)
            with k.o("goc" if XA else O_GO):
                k.them(np.concatenate([A, B]), [[q + i, q + i + 1, i + 1, i] for i in range(q - 1)], duoi)
            if song and not XA:
                a = X if m % 2 == 0 else Z
                n = max(2, int(2 * a / song))
                for uu in (np.arange(n) + .5) / n * 2 - 1:
                    tt = np.linspace(0, 1, 4)
                    M = diem_(m, np.full(4, uu), tt)
                    e = np.array([(1, 0, 0), (0, 0, -1), (-1, 0, 0), (0, 0, 1)][m]) * .085
                    V = np.concatenate([M - e, M + (0, .1, 0), M + e])
                    with k.o(O_NGOI):
                        k.them(V, [q for i in range(3) for q in ([i, 4 + i, 4 + i + 1, i + 1], [4 + i, 8 + i, 8 + i + 1, 4 + i + 1])], c0 * rng.uniform(.95, 1.2))
        # bờ dải và đầu đao
        for m, u in ((0, 1), (1, 1), (2, 1), (3, 1)):
            tt = np.array([0, 1.]) if XA else np.array([0, .12, .35, .65, 1])
            P = diem_(m, np.full(len(tt), float(u)), tt) + (0, .1, 0)
            r = np.full(len(P), .15)
            if cuon and not XA:
                n = P[0] - P[1]
                n /= np.linalg.norm(n)
                q = np.array([n * .45 + (0, .22, 0), n * .75 + (0, .62, 0), n * .55 + (0, 1.0, 0)]) * cuon + P[0]
                P, r = np.concatenate([q[::-1], P]), np.concatenate([[.03, .09, .13], r])
            k.ong(bo, P, r, 3 if XA else 5)
    return y + h


def bac(k, x, y1, z, w, n, ry=0, sau=.36, c=DA2):
    """Bậc thềm từ y1 xuống 0, đi ra phía +z từ z."""
    with k.tai(x, 0, z, ry=ry):
        if XA:
            hop(k, c, 0, 0, n * sau / 2, w, y1 * .6, n * sau, o=O_DA)
            return
        for i in range(n):
            hop(k, c, 0, 0, (i + .5) * sau, w, y1 * (n - i) / n, sau, o=O_DA, lech=.07)


def ra(ten, f, tia=10, ao=2.4, dam=.6, xa=True):
    """Dựng bản đủ nét rồi bản nhìn xa bằng cùng một hàm."""
    global XA
    k = Khoi(ten)
    f(k)
    xong(k, ao=ao, dam=dam, tia=tia)
    if xa:
        XA = True
        k = Khoi(ten + "-xa")
        f(k)
        xong(k, ao=ao, dam=dam * .8, tia=6)
        XA = False


def vo(k, c, p, q, y0, y1, n=5, m=4, o=O_VOI, reu=.6, o_den=.45, dinh=None):
    """Mảng tường phẳng từ (x, z) p tới q (nhìn từ ngoài: trái sang phải), chân bám rêu, đỉnh ố nước mưa. `dinh`: thêm chóp tam giác cao từng ấy."""
    p, q = np.array(p, float), np.array(q, float)
    if XA:
        n, m = 1, 1
    U, T = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, m + 1))
    U, T = U.ravel(), T.ravel()
    V = np.stack([p[0] + (q[0] - p[0]) * U, y0 + (y1 - y0) * T, p[1] + (q[1] - p[1]) * U], 1)
    v1, v2 = rng.uniform(0, 1, len(U)), rng.uniform(.35, 1, len(U))
    C = tron(c, REU, np.clip(.42 - T, 0, 1) * 1.7 * v1 * reu) * (1 - o_den * np.clip(T * 2.4 - 1.4, 0, 1) * v1)[:, None] * (.86 + .2 * v2)[:, None]
    with k.o(o):
        k.them(V, [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in range(m) for i in range(n)], C)
        if dinh:
            k.them([(p[0], y1, p[1]), (q[0], y1, q[1]), ((p[0] + q[0]) / 2, y1 + dinh, (p[1] + q[1]) / 2)], [[0, 1, 2]], [mau(c) * .82, mau(c) * .9, mau(c) * .62])


def mai_hai(k, c, x, y, z, w, d, h, song=.55, vong=1.18, bo="#c9c2b2", ngang=True, dau_noc=.35, day=.13, truoc=None, nt=2, noc=True):
    """Mái hai dốc hơi võng, nóc theo trục x. `truoc`: độ sâu dốc trước tính từ nóc nếu hai dốc lệch nhau."""
    a = truoc or d / 2
    c0 = mau(c)
    if XA:
        nt = 1
    with k.tai(x, y, z, ry=0 if ngang else math.pi / 2):
        for s, sau in ((1, a), (-1, d - a)):
            n = 1 if XA else 6
            U, T = np.meshgrid(np.linspace(-w / 2, w / 2, n + 1) * s, np.linspace(0, 1, nt + 1))
            U, T = U.ravel(), T.ravel()
            V = np.stack([U, h * T ** vong, s * sau * (1 - T)], 1)
            F = [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in range(nt) for i in range(n)]
            C = np.outer((.8 + .2 * T) * (1 if XA else rng.uniform(.8, 1.12, len(U))), c0)
            with k.o(O_NGOI):
                k.them(V, F, C)
                k.them([(s * -w / 2, -day, s * sau), (s * w / 2, -day, s * sau), (s * w / 2, 0, s * sau), (s * -w / 2, 0, s * sau)], [[0, 1, 2, 3]], c0 * .55)
            with k.o("goc" if XA else O_GO):
                k.them([(s * -w / 2, -day, s * sau), (s * w / 2, -day, s * sau), (s * w / 2, h - day * 1.6, 0), (s * -w / 2, h - day * 1.6, 0)], [[3, 2, 1, 0]], SON2)
            if XA:
                continue
            q = max(2, round(w / song))
            with k.o(O_NGOI):  # hàng ngói dương
                for i in range(q):
                    u = -w / 2 + (i + .5) * w / q
                    tt = np.linspace(0, 1, nt + 1)
                    M = np.stack([np.full(nt + 1, u), h * tt ** vong, s * sau * (1 - tt) + (tt == 0) * s * .04], 1)
                    V = np.concatenate([M - (s * .1, -.005, 0), M + (0, .11, 0), M + (s * .1, .005, 0)])
                    k.them(V, [f for i2 in range(nt) for f in ([i2, nt + 1 + i2, nt + 2 + i2, i2 + 1], [nt + 1 + i2, 2 * nt + 2 + i2, 2 * nt + 3 + i2, nt + 2 + i2])], c0 * rng.uniform(.85, 1.25))
            for e in (1, -1):  # bờ chảy đắp vôi
                P = [(e * (w / 2 - .09), h * t ** vong + .07, s * sau * (1 - t)) for t in np.linspace(0, 1, nt + 1)]
                with k.o(O_VOI):
                    k.ong(mau(bo) * .8, P, .13, 4)
        if noc:
            hop(k, bo, 0, h - .06, 0, w, .32, .26, o=O_VOI)
            if not XA and dau_noc:
                for e in (1, -1):
                    hop(k, bo, e * (w / 2 - .1), h, 0, .5, .3 + dau_noc, .3, o=O_VOI, tren=(.45, .8))
    return y + h


def den_long(k, x, y, z, c, r=.24, day=.25):
    """Đèn lồng lụa Hội An, treo từ y xuống."""
    if XA:
        return
    with k.o("sang"):
        k.tien(c, [(y - day - r * 2, r * .4), (y - day - r * 1.35, r), (y - day - r * .7, r * .95), (y - day, r * .35)], 6, dau=False, tam=(x, z))
    k.tien("#c49a45", [(y - day - r * 3, .02), (y - day - r * 2, r * .3)], 4, dau=False, tam=(x, z))
    k.tien("#3b2a20", [(y - day, .015), (y, .015)], 3, dau=False, tam=(x, z))


def cay_leo(k, x, y, z, rong_, sau, cao, n, c=("#b23a6c", "#c24f80", "#527034", "#65823a")):
    """Giàn hoa giấy: cụm lá hoa thưa."""
    for i in range(max(2, n // 4) if XA else n):
        r = rng.uniform(.24, .44) * (1.6 if XA else 1)
        with k.o("goc.co"):
            k.cau(c[i % len(c)], x + rng.uniform(-.5, .5) * rong_, y + rng.uniform(-.5, .5) * cao, z + rng.uniform(-.5, .5) * sau, r, r * .7, r, muc=1, xoay_=(i, i * 2, 0), lech=.2)


def cua_so(k, x, y, z, w, h, ry=0, chop="#5e7a68", sang=.5):
    """Cửa sổ hai cánh chớp gỗ, giữa hé kính sáng đèn."""
    with k.tai(x, y, z, ry=ry):
        if XA:
            tam(k, "#4a4438", 0, 0, .04, w, h)
            return
        hop(k, GO2, 0, -h / 2 - .08, .03, w + .24, h + .16, .1, o=O_GO)
        o_kinh(k, 0, 0, .1, w * .5, h * .94, sang=sang)
        with k.o(O_GO):
            for s in (1, -1):
                hop_nhe(k, chop, s * w * .37, 0, .13, w * .27, h, .06, ry=s * .3)


def cua_tiem(k, W, h, z, mo=2.2, c=GO):
    """Mặt tiền ván gỗ nhà phố cổ: bậu cửa, ván dọc, gian giữa mở sáng đèn thấy hàng hoá."""
    hop(k, c, 0, .18, z - .1, W, h - .18, .14, o=O_GO)
    hop(k, DA2, 0, 0, z, W, .18, .5, o=O_DA)
    if XA:
        with k.o("sang"):
            tam(k, "#a87a4a", 0, 1.35, z, mo, 2.0)
        return
    with k.o("sang"):
        tam(k, "#b98a56", 0, .2 + 1.15, z - .015, mo, 2.2)
    for y in (1.15, 1.75):  # kệ vải lụa trong tiệm
        hop(k, GO2, 0, y - .06, z, mo * .84, .06, .16, o=O_GO)
        for i in range(6):
            hop(k, ("#a8584a", "#c9b27a", "#5f7f86", "#b98a9a", "#8a7a4a", "#6f8a68")[(i * 5 + (y > 1.5) * 2) % 6], mo * (-.36 + i * .144), y, z, mo * .11, .34 - .08 * (i % 3), .12, o="goc.vai", lech=.1)
    hop(k, GO2, 0, .2, z + .1, mo * .82, .5, .3, o=O_GO)
    ben = (W - mo) / 2
    n = max(2, round(ben / .42))
    for s in (1, -1):
        for i in range(n):
            with k.o(O_GO):
                tam(k, mau(GO3 if i % 2 else c) * rng.uniform(.8, 1.1), s * (mo / 2 + (i + .5) * ben / n), .18 + h * .4, z + .02, ben / n * .86, h * .74)
        hop(k, GO2, s * mo / 2, .18, z + .02, .14, h - .3, .16, o=O_GO)
    hop(k, GO2, 0, 2.5, z + .02, W, .14, .16, o=O_GO)


def than_nha(k, W, D, h, dinh, c="#ffffff", truoc=None):
    """Vỏ nhà phố cổ quét vôi, để màu cho game nhuộm. `truoc`: tường mặt tiền thụt vào tới z này."""
    a, b = W / 2, D / 2
    f = b if truoc is None else truoc
    o = "tuong.voi"
    vo(k, c, (a, f), (a, -b), 0, h, 4, 3, o, dinh=dinh)
    vo(k, c, (-a, -b), (-a, f), 0, h, 4, 3, o, dinh=dinh)
    vo(k, c, (a, -b), (-a, -b), 0, h, 4, 3, o)
    for s in (1, -1):  # chân tường ốp đá, ống máng
        chi(k, DA, s * a, 0, (f - b) / 2, .12, .5, f + b, o=O_DA)
    chi(k, "#8d8a80", a - .3, 0, -b - .06, .12, h, .12)
    # mặt sau: cửa gỗ, cửa sổ
    hop(k, GO, -W * .16, 0, -b - .03, 1.1, 2.2, .08, o=O_GO)
    cua_so(k, W * .22, 1.6, -b, 1.0, 1.1, ry=math.pi)
    cua_so(k, a, min(h - .9, h * .72), -b * .25, .8, 1.0, ry=math.pi / 2)
    cua_so(k, -a, min(h - .9, h * .72), -b * .25, .8, 1.0, ry=-math.pi / 2)


def hien(k, W, y, z0, sau, song=.55, c=NGOI, cot_=4, ha=.75):
    """Mái hiên ngói một dốc trước nhà, cột gỗ kê đá."""
    n = 1 if XA else 5
    us = np.linspace(-W / 2, W / 2, n + 1)
    c0 = mau(c)
    A, B = [(u, y - ha, z0 + sau) for u in us], [(u, y, z0) for u in us]
    with k.o(O_NGOI):
        k.them(A + B, [[i, i + 1, n + 2 + i, n + 1 + i] for i in range(n)], np.outer(rng.uniform(.8, 1.1, 2 * n + 2), c0))
        k.them([(-W / 2, y - ha - .12, z0 + sau), (W / 2, y - ha - .12, z0 + sau), (W / 2, y - ha, z0 + sau), (-W / 2, y - ha, z0 + sau)], [[0, 1, 2, 3]], c0 * .5)
        for i in range(0 if XA else round(W / song)):
            u = -W / 2 + (i + .5) * W / round(W / song)
            k.them([(u - .1, y - ha, z0 + sau), (u, y - ha + .1, z0 + sau + .03), (u + .1, y - ha, z0 + sau), (u - .1, y, z0), (u, y + .1, z0), (u + .1, y, z0)], [[0, 1, 4, 3], [1, 2, 5, 4]], c0 * rng.uniform(.85, 1.2))
    k.them([(-W / 2, y - ha - .12, z0 + sau), (W / 2, y - ha - .12, z0 + sau), (W / 2, y - .15, z0), (-W / 2, y - .15, z0)], [[3, 2, 1, 0]], SON2)
    zc = z0 + sau - .3
    hop(k, GO2, 0, y - ha - .2, zc, W - .1, .18, .16, o=O_GO)
    if XA:
        return
    for x in np.linspace(-W / 2 + .2, W / 2 - .2, cot_):
        hop(k, DA2, x, 0, zc, .34, .3, .34, o=O_DA)
        hop(k, GO, x, .3, zc, .18, y - ha - .4, .18, o=O_GO)


def lan_can_go(k, W, y, z, h=.85, n=13, c=GO):
    if XA:
        return hop(k, c, 0, y, z, W, h, .06, o=O_GO)
    hop(k, c, 0, y + h - .1, z, W, .1, .12, o=O_GO)
    hop(k, c, 0, y + .06, z, W, .08, .08, o=O_GO)
    for i in range(n + 1):
        with k.o(O_GO):
            tam(k, c, -W / 2 + i * W / n, y + h / 2, z, .07, h)


def bang_go(k, x, y, z, w=2.2):
    hop(k, "#3a2018", x, y, z, w, .55, .1, o=O_GO)
    if not XA:
        for i in range(4):
            hop(k, "#c9a04a", x - w * .3 + i * w * .2, y + .14, z + .06, .24, .27, .04)


# ---------- Hội An ----------
def nha_a(k):  # nhà một tầng, hiên sâu, giàn hoa giấy
    W, H = 7.0, 3.3
    than_nha(k, W, 9, H, 1.75, truoc=3.0)
    cua_tiem(k, W - .3, H, 3.0, 2.4)
    mai_hai(k, NGOI, 0, H - .02, -.75, W + .3, 8.1, 1.78, truoc=3.9)
    hien(k, W + .1, H - .05, 3.0, 1.75, ha=.55)
    bang_go(k, 0, 2.55, 3.12)
    for i, x in enumerate((-2.4, -.9, .9, 2.4)):
        den_long(k, x, 2.7, 4.35, DEN[i % 6])
    cay_leo(k, 2.5, 3.2, 4.2, 2.4, 1.0, .8, 12)
    chi(k, GO2, 3.3, 0, 4.7, .1, 3.0, .1, o=O_GO)


def nha_b(k):  # nhà hai tầng, ban công gỗ
    W, H = 7.0, 6.1
    than_nha(k, W, 9, H, 1.8, truoc=3.2)
    cua_tiem(k, W - .3, 3.2, 3.2, 2.2)
    hop(k, GO2, 0, 3.2, 3.75, W, .2, 1.4, o=O_GO, day=True)
    # tầng trên: tường vôi, ba cửa chớp
    vo(k, "#ffffff", (-W / 2, 3.2), (W / 2, 3.2), 3.3, H, 4, 2, "tuong.voi", reu=.2)
    for x in (-2.2, 0, 2.2):
        cua_so(k, x, 4.65, 3.2, 1.25, 1.95, chop="#6d4a34" if x else "#5a3a2a")
    lan_can_go(k, W - .1, 3.4, 4.4, n=15)
    if not XA:
        for s in (1, -1):
            for x in (3.35, 1.15):
                hop(k, GO, s * x, 0, 4.35, .16, 3.2, .16, o=O_GO)
            hop(k, GO, s * 3.38, 3.4, 4.38, .13, 2.55, .13, o=O_GO)
            hop(k, GO, s * 3.38, 3.5, 3.8, .08, .8, 1.1, o=O_GO)
    mai_hai(k, NGOI, 0, H - .05, 0, W + .3, 9.7, 1.95)
    bang_go(k, 0, 2.62, 3.32)
    for i, x in enumerate((-2.7, -.95, .95, 2.7)):
        den_long(k, x, 3.2, 4.3, DEN[(i * 2 + 1) % 6])
    for x in (-1.1, 1.1):
        den_long(k, x, 6.0, 4.4, DEN[0], r=.2)
    cay_leo(k, -2.5, 3.9, 4.6, 2.2, .5, 1.2, 12)


def nha_c(k):  # nhà kiểu Pháp hai tầng, hành lang vòm
    W, H = 9.0, 6.4
    than_nha(k, W, 9, H, 1.5, truoc=3.0)
    trang = "#e6dfcd"
    for t, (y, h) in enumerate(((0, 3.3), (3.3, 3.1))):
        for x in (-3, 0, 3):
            vach_cong(k, "#ffffff", x, y, 4.3, 3.0, h, 2.1, h - .5, .4, o="tuong.voi", long="#f2ead8", tran=False)
            if t:
                cua_so(k, x, y + 1.35, 3.0, 1.2, 2.1, chop="#4f7a68")
            else:
                hop(k, "#4f6f5f", x, .1, 3.0, 1.5, 2.5, .1, o=O_GO)
                with k.o("sang"):
                    tam(k, "#c79a62", x, 1.4, 3.07, .9, 2.0)
        for x in (-4.35, -1.5, 1.5, 4.35):
            chi(k, trang, x, y, 4.5, .4, h - .25, .16, o=O_VOI)
        hop(k, trang, 0, y + h - .22, 4.42, W + .2, .22, .5, o=O_VOI)
        for s in (1, -1):
            vo(k, "#ffffff", *(((4.5, 4.3), (4.5, 3.0)) if s > 0 else ((-4.5, 3.0), (-4.5, 4.3))), y, y + h, 1, 2, "tuong.voi")
    hop(k, "#a8644a", 0, 3.18, 3.7, W - .1, .14, 1.4, o="goc.gach-san", day=True)
    hop(k, "#a8644a", 0, .0, 3.8, W, .12, 1.7, o="goc.gach-san")
    for x in (-3, 0, 3):
        with k.tai(x):
            lan_can_go(k, 2.1, 3.35, 4.3, n=8, c="#4f7a68")
    mai_hai(k, NGOI2, 0, H - .02, -.1, W + .3, 9.8, 1.6, song=.6)
    # trán nhà đắp nổi
    hop(k, trang, 0, H, 4.45, 3.4, .75, .3, o=O_VOI, tren=(.8, 1))
    chi(k, "#d8b45a", 0, H + .2, 4.62, 1.5, .32, .04)
    for i, x in enumerate((-3, 0, 3)):
        den_long(k, x, 2.95, 4.3, DEN[(i * 2) % 6], r=.27)
    cay_leo(k, 3.7, 3.6, 4.7, 1.4, .4, 1.6, 10)


def bay_ngang(x):
    """Mặt sàn Chùa Cầu, trùng các tấm sàn đặt trong game."""
    return .3 + 1.1 * math.sin(math.pi * min(1, max(0, (x + 9) / 18)))


def chua_cau(k):  # dài 18 m theo x, miếu nhô về phía -z
    HONG, SON_ = "#c79a86", "#7a2f22"
    X = np.linspace(-9, 9, 7 if XA else 19)
    vom = [(-4.2, 1.45), (0, 1.75), (4.2, 1.45)]  # tâm, nửa rộng

    def day(x):
        """Mép dưới thành cầu, cong theo ba vòm đá."""
        for a, r in vom:
            if abs(x - a) < r:
                return -2.1 + math.sqrt(1 - ((x - a) / r) ** 2) * (1.75 if a else 2.35)
        return -4.6
    xs = np.array(sorted({*np.round(np.linspace(-9.6, 9.6, 9), 2), *[round(a + r * t, 3) for a, r in vom for t in ((-1, -.999, -.6, 0, .6, .999, 1) if XA else (-1, -.999, -.92, -.75, -.5, -.2, .2, .5, .75, .92, .999, 1))]}))
    for s in (1, -1):
        V = [(x, day(x), s * 2.5) for x in xs] + [(x, bay_ngang(x) + .02, s * 2.5) for x in xs]
        n = len(xs)
        F = [[i, i + 1, n + i + 1, n + i][::s] for i in range(n - 1)]
        C = np.concatenate([np.tile(mau("#6f6a58"), (n, 1)) * rng.uniform(.7, 1.1, (n, 1)), np.tile(mau(HONG), (n, 1)) * rng.uniform(.75, 1.05, (n, 1))])
        with k.o(O_DA):
            k.them(V, F, C)
        for i in range(n - 1):  # lòng vòm
            a, b = xs[i], xs[i + 1]
            if s > 0 and (day(a) > -2.2 or day(b) > -2.2):
                k.them([(a, day(a), -2.5), (b, day(b), -2.5), (b, day(b), 2.5), (a, day(a), 2.5)], [[0, 1, 2, 3]], "#4f4a40")
        if not XA:  # vành vòm đá, mố rẽ nước
            for a, r in vom:
                t = np.linspace(0, math.pi, 9)
                with k.o(O_DA):
                    k.ong(DA2, [(a - r * math.cos(q), -2.1 + math.sin(q) * (1.75 if a else 2.35), s * 2.53) for q in t], .16, 4)
            for x in (-6.1, -2.25, 2.25, 6.1):
                hop(k, "#77715f", x, -4.6, s * 2.9, .8, 3.2, .9, o=O_DA, tren=(.8, .3))
    # mặt cầu ván
    V = [(x, bay_ngang(x), s * 2.5) for x in X for s in (1, -1)]
    with k.o(O_GO):
        k.them(V, [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(len(X) - 1)], np.outer(np.repeat(rng.uniform(.8, 1.15, len(X)), 2), mau("#8a6248")))
    for s in (1, -1):
        for i, (dy, z) in enumerate(((-.0, .32), (-.35, .7))):
            hop(k, DA2, s * (9.2 + i * .55), -1.5, 0, .6, 1.8 + dy, 4.9 + i * .3, o=O_DA)
    # khung gỗ: tám vì cột, ghế dài, lan can
    cx = np.linspace(-7.6, 7.6, 9)
    ym = lambda x: 4.75 if abs(x) < 5 else 4.0  # noqa: E731
    for x in cx:
        for s in (1, -1):
            y = bay_ngang(x)
            hop(k, SON_, x, y, s * 2.25, .24, ym(x) - y, .24, o=O_GO)
            chi(k, DA2, x, y - .02, s * 2.25, .36, .2, .36, o=O_DA)
            chi(k, SON_, x, y, s * 1.35, .18, ym(x) + .5 - y, .18, o=O_GO)
        chi(k, "#5d251c", x, ym(x) - .3, 0, .16, .26, 4.6, o=O_GO)
        chi(k, "#5d251c", x, ym(x) + .4, 0, .14, .2, 2.8, o=O_GO)
    for i in range(8):
        a, b = cx[i], cx[i + 1]
        m, g = (a + b) / 2, math.atan2(bay_ngang(b) - bay_ngang(a), b - a)
        for s in (1, -1):
            if s < 0 and abs(m) < 1.9:
                continue
            for h, dd in ((.95, .12), (.5, .08)):
                with k.o(O_GO):
                    hop_nhe(k, SON_, m, bay_ngang(m) + h, s * 2.3, b - a, .1, dd, rz=g, day=True)
            if not XA:
                with k.o(O_GO):
                    hop_nhe(k, GO3, m, bay_ngang(m) + .42, s * 1.95, b - a, .08, .5, rz=g, day=True)
                    for q in (-.6, -.2, .2, .6):
                        tam(k, SON_, m + q, bay_ngang(m) + .5, s * 2.31, .09, .9)
        den_long(k, m, ym(m) - .15, 1.2, DEN[i % 6], r=.26, day=.1)
        den_long(k, m, ym(m) - .15, -1.2, DEN[(i + 3) % 6], r=.26, day=.1)
    for s in (1, -1):
        for x0, x1 in ((-5.2, 5.2), (-9, -5), (5, 9)):
            hop(k, "#5d251c", (x0 + x1) / 2, ym((x0 + x1) / 2) - .12, s * 2.3, x1 - x0, .22, .18, o=O_GO)
    # hai cổng vôi hồng đầu cầu
    for s in (1, -1):
        vach_cong(k, HONG, s * 8.6, .25, 0, 5.1, 3.9, 3.1, 3.0, .45, ry=s * math.pi / 2, o=O_VOI, vien="#e6dccb", long="#b98f80")
        with k.tai(s * 8.86, 3.62, 0, ry=s * math.pi / 2):
            hop(k, "#3a4a5e", 0, 0, 0, 2.0, .5, .08)
            for i in range(0 if XA else 3):
                hop(k, "#d8c07a", (i - 1) * .55, .1, .05, .32, .3, .04)
        if not XA:  # khỉ, chó đá ngồi canh
            for z in (1.95, -1.95):
                hop(k, "#7a3a2c", s * 7.95, .4, z, .7, .55, .5)
                k.cau("#a8a294", s * 7.95, 1.2, z, .2, .32, .2, muc=1)
                k.cau("#a8a294", s * 8.02, 1.58, z, .16, muc=1)
    # mái: gian giữa cao, hai đầu thấp, nóc cong võng
    y0 = 4.62
    mai_hai(k, NGOI, 0, y0, 0, 11.2, 6.3, 1.75, song=.5, dau_noc=.7, nt=3)
    for s in (1, -1):
        mai_hai(k, NGOI, s * 7.35, 3.9, 0, 4.3, 5.9, 1.45, song=.5, dau_noc=.55, nt=3)
        vo(k, "#6a3a2a", *(((5.45, 2.6), (5.45, -2.6)) if s > 0 else ((-5.45, -2.6), (-5.45, 2.6))), y0, y0 + .02, 1, 1, O_GO, dinh=1.45)
        vo(k, HONG, *(((9.3, 2.5), (9.3, -2.5)) if s > 0 else ((-9.3, -2.5), (-9.3, 2.5))), 3.92, 3.95, 1, 1, O_VOI, dinh=1.2)
        if not XA:
            for x, y, L in ((0, y0 + 1.95, 5.2),):  # bờ nóc cong lên, đĩa sứ xanh trắng
                t = np.linspace(0, 1, 6)
                with k.o(O_VOI):
                    k.ong("#cfc8b8", np.stack([s * L * (.15 + .9 * t), y - .02 + .5 * t ** 5, 0 * t], 1), [.14, .14, .14, .13, .11, .04], 5)
            for x in (1.4, 3.1):
                with k.tai(s * x, y0 + 1.86, .16, rx=math.pi / 2):
                    k.tien("#e8eef0", [(0, .17), (.04, .15)], 8)
                    k.tien("#3f6f9a", [(.04, .09), (.055, .08)], 8)
    # miếu thờ phía bắc
    ye = bay_ngang(0)
    for x in (-2.0, 2.0):
        for z in (-3.0, -5.3):
            hop(k, "#77715f", x, -4.6, z, .7, 4.6 + ye - .2, .7, o=O_DA)
    hop(k, "#6b5a4a", 0, ye - .35, -4.0, 5.2, .35, 3.2, o=O_DA, day=True)
    hop(k, "#a5543e", 0, ye, -4.1, 4.6, 2.75, 2.7, o=O_VOI)
    if not XA:
        with k.o("sang"):
            tam(k, "#d9a45c", 0, ye + 1.2, -2.7, 1.5, 2.2)
        for s in (1, -1):
            with k.o(O_GO):
                tam(k, "#6d2a1e", s * 1.4, ye + 1.2, -2.7, 1.1, 2.3)
            with k.tai(s * 2.33, ye + 1.5, -4.1, ry=s * math.pi / 2, rx=0):
                with k.tai(rx=math.pi / 2):
                    k.tien("#d9cdb4", [(0, .62), (.06, .6)], 12)
                    k.tien("#5a2a20", [(.06, .45), (.07, .44)], 12)
        for x in (-1.2, 1.2):
            cua_so(k, x, ye + 1.4, -5.46, .8, 1.0, ry=math.pi)
    y = mai(k, NGOI, 0, ye + 2.75, -4.1, 6.0, 4.1, 3.6, .3, 1.45, up=.45, bo="#cfc8b8", song=.5, nt=3)
    hop(k, "#cfc8b8", 0, y - .1, -4.1, 3.8, .35, .26, o=O_VOI)


def hoi_quan(k):  # khu 18 x 23 m: cổng tam quan ở z=+10, sân, chính điện phía sau
    CAM, CAM2, LUC, KEM = "#d58c70", "#b8604a", "#4a8068", "#e8dcc0"
    hop(k, "#a8806a", 0, -.6, .3, 18, .68, 23.4, o="goc.gach-san", lech=0)
    with k.tai(0, -.95):
        bac(k, 0, 1.0, 12, 13, 6, sau=.32)
    z = 9.6
    for x, w, W, h, H in ((0, 2.9, 4.8, 3.5, 5.0), (-4.6, 2.0, 4.4, 2.8, 4.0), (4.6, 2.0, 4.4, 2.8, 4.0)):
        vach_cong(k, CAM, x, .05, z, W, H, w, h, 2.2, o=O_VOI, vien=KEM, long="#d9b49a")
        for q in (1, -1):
            chi(k, "#4b7fa0", x, H - 1.15 if x == 0 else H - .95, z + q * 1.13, W * .62, .5, .05)
            chi(k, "#e6c873", x, H - 1.05 if x == 0 else H - .85, z + q * 1.16, W * .5, .28, .04)
            for s in (1, -1):
                chi(k, CAM2, x + s * (W / 2 - .28), .05, z + q * 1.15, .34, H - .1, .2, o=O_VOI)
                chi(k, KEM, x + s * (W / 2 - .28), .05, z + q * 1.2, .44, .5, .3, o=O_DA)
        hop(k, KEM, x, H, z, W + .3, .22, 2.6, o=O_VOI)
    for s in (1, -1):  # cánh gà hai bên, cửa sổ tròn gạch hoa
        hop(k, CAM, s * 7.9, .05, z, 2.3, 3.2, .6, o=O_VOI)
        mai_hai(k, LUC, s * 7.9, 3.25, z, 2.5, 1.3, .45, song=.4, dau_noc=.2, nt=1)
        if not XA:
            for q in (1, -1):
                with k.tai(s * 7.95, 1.9, z + q * .31, ry=0 if q > 0 else math.pi):
                    with k.tai(rx=math.pi / 2):
                        k.tien(KEM, [(0, .72), (.07, .7)], 14)
                        k.tien("#3f8f8a", [(.07, .54), (.1, .52)], 12)
    for x, y, w, d, wi, h, to in ((0, 5.2, 6.4, 3.9, 3.6, 1.0, 1.0), (-4.75, 4.2, 5.4, 3.6, 3.0, .9, .85), (4.75, 4.2, 5.4, 3.6, 3.0, .9, .85)):
        y1 = mai(k, LUC, x, y, z, w, d, wi, 1.6, h, up=.55 * to, bo=KEM, song=.45, nt=2, cuon=.45)
        hop(k, CAM, x, y1 - .1, z, wi - .5, 1.0 * to, 1.3, o=O_VOI)
        for q in (1, -1):
            chi(k, "#4b7fa0", x, y1 + .1, z + q * .68, wi * .6, .5, .05)
        y2 = mai(k, LUC, x, y1 + .95 * to, z, wi + 1.2, 2.8, wi - .4, .25, 1.0 * to, up=.6 * to, bo=KEM, song=.42, nt=3, cuon=.5)
        hop(k, KEM, x, y2 - .1, z, wi - .3, .32, .26, o=O_VOI)
        if not XA:  # rồng chầu, đỉnh ngọc
            k.cau("#d9583a", x, y2 + .55, z, .26, muc=1)
            for s in (1, -1):
                t = np.linspace(0, 1, 9)
                L = wi / 2 - .1
                k.ong("#4f9a7c", np.stack([x + s * (.4 + t * L), y2 + .4 + .16 * np.sin(t * 9) + .5 * t ** 3, z + 0 * t], 1), np.interp(t, [0, .2, 1], [.13, .13, .03]), 5, c2="#d9b45a")
    # tường bao, mái ngói xanh nhỏ
    for s in (1, -1):
        for q, x in ((1, s * 8.95), (-1, s * 8.65)):
            p, r = (x, 9.6), (x, -4)
            vo(k, "#d8a083", *((p, r) if s * q > 0 else (r, p)), 0, 2.7, 7, 3)
        mai_hai(k, LUC, s * 8.8, 2.7, 2.8, 13.8, .9, .35, song=.7, ngang=False, dau_noc=0, nt=1)
        if not XA:
            for u in (-1.5, 2.6, 6.4):
                hop(k, "#8a5a45", s * 7.7, .08, u, 1.3, .45, 2.4, o=O_GACH)
                cay_leo(k, s * 7.7, .9, u, .9, 2.0, .6, 6, ("#5a7a38", "#6d8a42", "#c25a7a", "#4c6a30"))
    # bể cá chép hoá rồng giữa sân
    k.tien(DA2, [(.05, 1.9), (.65, 1.9), (.65, 1.6), (.4, 1.55)], 8 if XA else 18, dau=False, tam=(0, 3.2))
    k.tien("#4f8f92", [(.45, 1.6), (.46, .01)], 8 if XA else 16, dau=False, tam=(0, 3.2))
    if not XA:
        k.cau(DA, 0, .75, 3.2, .7, .5, .6, muc=2, lech=.1)
        t = np.linspace(0, 1, 9)
        k.ong("#c9744a", np.stack([.55 * np.sin(t * 5), .9 + 1.7 * t, 3.2 + .4 * np.cos(t * 5)], 1), np.interp(t, [0, .5, .85, 1], [.12, .26, .2, .1]), 7, c2="#dcae52")
        k.cau("#d98f4a", -.5, 2.7, 3.35, .26, .22, .3, muc=1)
        for s in (1, -1):
            hai_mat(k, [(.0, 1.1, 3.6), (s * .5, .9, 3.7), (s * .15, 1.5, 3.6)], "#dcae52")
    # chính điện
    hop(k, DA2, 0, .05, -6.6, 15.6, .55, 8.6, o=O_DA)
    bac(k, 0, .6, -2.3, 6, 3)
    vo(k, CAM, (7, -4.6), (7, -10.4), .6, 4.6, 4, 3, dinh=None)
    vo(k, CAM, (-7, -10.4), (-7, -4.6), .6, 4.6, 4, 3)
    vo(k, CAM, (7, -10.4), (-7, -10.4), .6, 4.6, 7, 3)
    hop(k, "#8a2f22", 0, .6, -4.7, 14, 4.0, .16, o=O_GO)
    if not XA:
        with k.o("sang"):
            tam(k, "#cf9648", 0, 2.1, -4.6, 3.6, 2.8)
        hop(k, "#b83a28", 0, .6, -4.55, 2.6, 1.0, .3)
        for i in range(5):  # vòng hương treo
            k.cau("#c04a30", (i - 2) * .7, 2.6, -4.5, .2, .3, .1, muc=1)
        for s in (1, -1):
            for i in range(5):
                with k.o(O_GO):
                    tam(k, "#a8452e" if i % 2 else "#93372a", s * (2.4 + i * .95), 2.1, -4.6, .82, 2.9)
        hop(k, "#2f5f7a", 0, 3.75, -4.55, 4.2, .6, .08)
        for i in range(4):
            hop(k, "#e0c06a", (i - 1.5) * .9, 3.86, -4.5, .5, .36, .05)
    for x in (-6.6, -3.9, -1.5, 1.5, 3.9, 6.6):
        cot(k, "#a33a28", x, .6, -2.9, 3.9, .19)
    hop(k, "#7a2f22", 0, 4.2, -2.9, 14.2, .35, .22, o=O_GO)
    for i, x in enumerate((-5.2, -2.7, 0, 2.7, 5.2)):
        den_long(k, x, 4.2, -2.9, DEN[0] if i % 2 else DEN[1], r=.36)
    y = mai(k, LUC, 0, 4.5, -6.6, 17, 10, 12.4, 5.6, 1.4, up=.7, bo=KEM, song=.6, nt=2, cuon=.6)
    hop(k, CAM, 0, y - .1, -6.6, 12, .9, 5.2, o=O_VOI)
    y = mai(k, LUC, 0, y + .75, -6.6, 14, 7.4, 10, .3, 1.9, up=.75, bo=KEM, song=.6, nt=3, cuon=.6)
    hop(k, KEM, 0, y - .12, -6.6, 10.2, .42, .32, o=O_VOI)
    if not XA:
        k.cau("#d9583a", 0, y + .85, -6.6, .4, muc=1)
        for s in (1, -1):
            t = np.linspace(0, 1, 11)
            k.ong("#4f9a7c", np.stack([s * (.7 + t * 4), y + .6 + .26 * np.sin(t * 11) + .7 * t ** 4, -6.6 + 0 * t], 1), np.interp(t, [0, .15, .6, 1], [.2, .22, .18, .04]), 6, c2="#d9b45a")


def than_ghe(k, L, B, H, c, c2=None, vay=.9, n=8, long="#5a3f2c"):
    """Vỏ ghe gỗ: mũi lái cong vểnh dọc trục z, lòng rỗng."""
    m = 4 if XA else n
    z = np.linspace(-1, 1, m + 1)
    w = B / 2 * np.clip(1 - np.abs(z) ** 2.6, .06, 1)
    y = H + vay * np.abs(z) ** 2.6
    P = [np.stack([s * w * q, y0, z * L / 2 * (1 if q > .7 else .93)], 1) for s in (1, -1) for q, y0 in ((1, y), (.8, y * .45), (.05, 0 * z + vay * .55 * np.abs(z) ** 3))]
    a = m + 1
    for s in (0, 3):
        F = [[(s + j) * a + i, (s + j + 1) * a + i, (s + j + 1) * a + i + 1, (s + j) * a + i + 1][::1 if s else -1] for j in range(2) for i in range(m)]
        C = np.concatenate([np.tile(mau(v), (a, 1)) for v in (c, c, c2 or c)] * 2)
        with k.o(O_GO):
            k.them(np.concatenate(P), F, C)
    T = np.concatenate([P[0] * (.86, 1, .97) - (0, H * .45, 0), P[3] * (.86, 1, .97) - (0, H * .45, 0)])
    R = np.concatenate([P[0], P[0] * (.86, 1, .97) - (0, H * .45, 0)]), np.concatenate([P[3], P[3] * (.86, 1, .97) - (0, H * .45, 0)])
    with k.o(O_GO):
        k.them(T, [[i, i + 1, a + i + 1, a + i][::-1] for i in range(m)], long)
        for V, d in ((R[0], 1), (R[1], -1)):
            k.them(V, [[i, i + 1, a + i + 1, a + i][::-d] for i in range(m)], long)
    if not XA:
        for q in (0, 3):
            with k.o(O_GO):
                k.ong(mau(c) * .7, P[q], .05, 4)
    return z, w, y


def ghe_den(k):  # cụm hai ghe chèo chở khách treo đèn lồng, mặt nước y=0
    for x, z, ry, d in ((-1.0, 0, .1, 0), (1.5, 1.6, -.16, 3)):
        with k.tai(x, -.12, z, ry=ry):
            than_ghe(k, 6.4, 1.35, .5, "#7a5236", "#3f2c20", .75)
            for q in (-1.5, 0, 1.4):
                hop(k, GO3, 0, .42, q, 1.05, .07, .4, o=O_GO)
            if XA:
                hop(k, GO2, 0, 1.75, 0, .1, .1, 4.4)
                continue
            for q in (-2.1, 2.1):
                hop(k, GO, 0, .3, q, .08, 1.65, .08, o=O_GO)
            hop(k, GO, 0, 1.92, 0, .06, .06, 4.4, o=O_GO)
            for i in range(5):
                den_long(k, 0, 1.92, -1.7 + i * .85, DEN[(i + d) % 6], r=.2, day=.06)
            k.ong(GO3, [(.6, .75, -2.2), (1.5, .1, -3.0)], [.04, .07], 4)
            with k.o("sang"):  # hoa đăng
                hop_nhe(k, "#e8a050", .1, .6, 1.4, .22, .16, .22)


def ben_go(k):  # bến gỗ nhìn ra sông phía +z, mặt sàn y=1,15 so với mặt nước
    y = 1.15
    n = 1 if XA else 12
    for i in range(n):
        hop(k, mau(GO3) * (1 if XA else rng.uniform(.75, 1.1)), -4 + (i + .5) * 8 / n, y - .1, 0, 8 / n * (1 if XA else .94), .1, 4.4, o=O_GO)
    for x in (-3.8, 0, 3.8):
        for z in (-1.9, 1.9):
            hop(k, GO2, x, -2.6, z, .22, 2.6 + y - .1, .22, o=O_GO)
        hop(k, GO, x, y, 2.0, .16, 2.9, .16, o=O_GO)
    hop(k, GO, 0, y + 2.75, 2.0, 7.9, .1, .1, o=O_GO)
    if XA:
        return
    for i in range(9):
        den_long(k, -3.4 + i * .85, y + 2.75, 2.0, DEN[i % 6], r=.24, day=.08 + .12 * (i % 2))
    for i in range(3):  # bậc xuống nước
        hop(k, GO3, 2.2, y - .4 - i * .35, 2.45 + i * .4, 1.8, .08, .42, o=O_GO, day=True)
    for x in (-3.8, 0):
        k.vanh("#b8a070", x, y + .5, 2.0, .14, .05, canh=8, ngang=4)
    for x, c in ((-3.0, "#8a6a4a"), (-2.3, "#a8804f")):
        k.tien(c, [(y, .3), (y + .25, .42), (y + .4, .4)], 8, tam=(x, -1.2))
    hop(k, GO2, -2.6, y, 1.6, 1.6, .42, .4, o=O_GO)
    cay_leo(k, 3.4, y + .5, -1.6, .9, .5, .5, 6)


# ---------- tháp Chăm ----------
def lop_gach(k, W, y0, h, n=6, m=5, x=0, z=0, W1=None, reu=1.0, c=GACH):
    """Khối gạch vuông W, bốn mặt chia ô loang rêu."""
    a, b = W / 2, (W1 or W) / 2
    if XA:
        return hop(k, tron(c, REU, .16), x, y0, z, W, h, W, o=O_GACH, tren=(b / a, b / a))
    for r in range(4):
        U, T = np.meshgrid(np.linspace(-1, 1, n + 1), np.linspace(0, 1, m + 1))
        U, T = U.ravel(), T.ravel()
        q = a + (b - a) * T
        V = (xoay(0, r * math.pi / 2) @ np.stack([U * q, y0 + T * h, q]).reshape(3, -1)).T + (x, 0, z)
        v = rng.uniform(0, 1, len(U))
        C = tron(c, REU, (np.clip(.45 - T, 0, 1) * 1.6 + .3 * (v > .6)) * v * reu) * (rng.uniform(.68, 1.14, len(U)) * (1 - .3 * T * v))[:, None]
        with k.o(O_GACH):
            k.them(V, [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in range(m) for i in range(n)], C)
    with k.o(O_GACH):
        k.them([(x + sx * b, y0 + h, z + sz * b) for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [[0, 1, 2, 3]], mau(c) * .7)


LUA = [(.42, 0), (.42, .42), (.56, .46), (.5, .56), (.4, .66), (.29, .76), (.17, .85), (.07, .93), (0, 1.0)]


def vom_lua(k, c, y, z, w, h, day, trong=None, o=O_GACH, c2=None):
    """Vòm cửa hình ngọn lửa hai lớp, mặt hướng +z. `trong`: màu lòng cửa."""
    P = [(-a, b) for a, b in (LUA[::3] if XA else LUA)] + [(a, b) for a, b in (LUA[::3] if XA else LUA)[-2::-1]]
    n = len(P)
    V = [(a * w, y + b * h, z) for a, b in P] + [(a * w, y + b * h, z - day) for a, b in P]
    F = [list(range(n))[::-1]] + [[i, i + 1, n + i + 1, n + i] for i in range(n - 1)]
    with k.o(o):
        k.them(V, F, c, lech=.12)
    if trong:
        k.them([(a * w * .56, y + b * h * .72, z + .04) for a, b in P], [list(range(n))[::-1]], trong)
    if c2 and not XA:  # riềm vòm đá chạm
        with k.o(O_DA):
            k.ong(c2, [(a * w * .72, y + b * h * .84, z + .05) for a, b in P[1:-1]], .07 * min(2, h / 3), 4)


def nguoi(k, c, y, z, h, x=0, mua=True):
    """Apsara khái quát đắp nổi: thân uốn ba khúc, mũ chóp, tay múa."""
    if XA:
        return
    s = h / 1.7
    with k.tai(x, y, z, s=s), k.o(O_DA):
        k.ong(c, [(.1, 0, 0), (.16, .4, .03), (.02, .8, .04), (-.08, 1.02, .04), (.02, 1.25, .04), (0, 1.38, .02)], [.06, .1, .16, .1, .15, .05], 6, det=.6)
        k.ong(c, [(-.12, .0, 0), (-.2, .38, .06), (.0, .78, .03)], [.05, .08, .11], 5, det=.6)
        k.cau(c, .02, 1.48, .04, .1, .12, .09, muc=1)
        k.ong(c, [(.02, 1.55, .03), (.02, 1.82, .02)], [.09, .01], 5)
        for q in (1, -1):
            k.ong(c, [(q * .14, 1.28, .04), (q * .36, 1.08 if q > 0 or not mua else 1.4, .06), (q * .26, 1.42 if q > 0 or not mua else 1.7, .08)], [.05, .04, .03], 4)


def goc_thap(k, x, y, z, s, c=GACH):
    """Tháp góc nhỏ trên mái."""
    hop(k, c, x, y, z, s, s * 1.0, s, o=O_GACH, lech=.12)
    if XA:
        return hop(k, c, x, y + s, z, s * .9, s * 1.1, s * .9, o=O_GACH, tren=(.1, .1))
    hop(k, mau(c) * 1.12, x, y + s, z, s * 1.25, s * .18, s * 1.25, o=O_GACH)
    hop(k, c, x, y + s * 1.18, z, s * .8, s * .55, s * .8, o=O_GACH, tren=(.8, .8), lech=.12)
    hop(k, c, x, y + s * 1.73, z, s * .62, s * .7, s * .62, o=O_GACH, tren=(.05, .05), lech=.12)


def co_dai(k, x, y, z, n, r, s=1.0):
    """Cỏ dại và bụi cây mọc trên gạch."""
    if XA:
        return
    for i in range(n):
        a, q = rng.uniform(0, TAU), r * math.sqrt(rng.uniform(0, 1))
        u, v = x + math.sin(a) * q, z + math.cos(a) * q
        with k.o("goc.co"):
            if i % 4 == 0:
                w = rng.uniform(.25, .5) * s
                k.cau(("#566b34", "#6b7a3c")[i % 8 // 4], u, y + w * .5, v, w, w * .8, w, muc=1, xoay_=(i, i, 0), lech=.2)
            else:
                h, t = rng.uniform(.4, .9) * s, rng.uniform(-.35, .35)
                hai_mat(k, [(u - .07 * s, y, v), (u + .07 * s, y, v), (u + t * s, y + h, v + rng.uniform(-.3, .3) * s)], ("#7a8a44", "#8f8a4e", "#5f7a38")[i % 3])


def cum_thap(k, W, y0, Hb, tang=3, x=0, z=0, vuon=1.6, ry=0, thu=.74, cot_=5):
    """Tháp kalan: thân vuông W cao Hb, cột ốp, ba cửa giả, tiền sảnh ở +z, các tầng thu nhỏ có tháp góc. Trả về độ cao đỉnh."""
    with k.tai(x, 0, z, ry=ry):
        hop(k, DA, 0, y0, 0, W * 1.22, W * .045, W * 1.22, o=O_DA)
        hop(k, GACH2, 0, y0 + W * .045, 0, W * 1.16, W * .06, W * 1.16, o=O_GACH)
        hop(k, GACH, 0, y0 + W * .105, 0, W * 1.09, W * .045, W * 1.09, o=O_GACH)
        yb = y0 + W * .15
        lop_gach(k, W, yb, Hb, 6, 5)
        a, r = W / 2, W * .035
        for m in range(4):
            with k.tai(ry=m * math.pi / 2):
                for i in range(cot_ + 1):  # cột ốp hai lớp, chừa giữa cho cửa
                    u = -a + r + i * (W - 2 * r) / cot_
                    if XA and 0 < i < cot_ or abs(u) < W * .16:
                        continue
                    hop(k, mau(GACH) * rng.uniform(.95, 1.15), u, yb, a, W * .105, Hb, W * .07, o=O_GACH)
                    chi(k, GACH2, u, yb, a + W * .038, W * .04, Hb * .94, W * .03, o=O_GACH)
                # cửa giả hoặc tiền sảnh
                sau = W * (.3 if m == 0 else .13)
                w = W * .46
                hop(k, GACH, 0, yb, a + sau / 2, w, Hb * .6, sau, o=O_GACH)
                for s in (1, -1):
                    chi(k, mau(GACH) * 1.1, s * w * .42, yb, a + sau, w * .15, Hb * .6, W * .05, o=O_GACH)
                hop(k, mau(GACH) * 1.12, 0, yb + Hb * .6, a + sau / 2, w * 1.14, Hb * .045, sau + W * .07, o=O_GACH)
                vom_lua(k, mau(GACH) * .95, yb + Hb * .62, a + sau, w * 1.05, Hb * .42, sau, c2="#a89a80" if m == 0 else None)
                if m == 0:
                    tam(k, "#14100d", 0, yb + Hb * .24, a + sau + .02, w * .46, Hb * .48)
                    for s in (1, -1):
                        hop(k, DA2, s * w * .27, yb, a + sau + .05, w * .09, Hb * .5, W * .05, o=O_DA)
                    hop(k, DA2, 0, yb + Hb * .5, a + sau + .05, w * .72, Hb * .05, W * .06, o=O_DA)
                    nguoi(k, "#a39781", yb + Hb * .66, a + sau + .06, Hb * .2)
                else:
                    vom_lua(k, GACH2, yb, a + sau + W * .02, w * .62, Hb * .54, W * .04, trong="#5a3024")
                    nguoi(k, "#a5735a", yb + Hb * .06, a + sau + W * .05, Hb * .3, mua=False)
        # đường gờ chân mái
        y = yb + Hb
        for i, (e, h) in enumerate(((1.03, .03), (1.08, .035), (1.13, .035), (1.05, .03))):
            if XA and i != 2:
                continue
            hop(k, mau(GACH) * (1.05 + .06 * (i % 2)), 0, y, 0, W * e, W * h * (3 if XA else 1), W * e, o=O_GACH, day=True)
            y += W * h * (3 if XA else 1)
        co_dai(k, 0, y, 0, 14, W * .5, W / 8)
        w, h = W * thu, Hb * .42
        for t in range(tang):
            lop_gach(k, w, y, h, 4, 3, W1=w * .95)
            b = w / 2
            for m in range(4):
                with k.tai(ry=m * math.pi / 2):
                    goc_thap(k, b * 1.12, y, b * 1.12, w * .17)
                    for u in (() if XA else (-.44, -.22, .22, .44)):
                        hop(k, mau(GACH) * 1.08, u * w, y, b, w * .08, h, w * .06, o=O_GACH)
                    vom_lua(k, mau(GACH) * 1.04, y, b + w * .08, w * .36, h * 1.05, w * .1, trong="#4a281f")
            y += h
            for e, q in ((1.08, .035), (1.16, .045)) if not XA else ((1.14, .08),):
                hop(k, mau(GACH) * 1.12, 0, y, 0, w * e, w * q, w * e, o=O_GACH, day=True)
                y += w * q
            co_dai(k, 0, y, 0, 7, w * .5, W / 9)
            w, h = w * thu, h * .8
        k.tien(GACH, [(y, w * .55), (y + w * .3, w * .62), (y + w * .6, w * .42)], 4 if XA else 8, dau=False)
        with k.o(O_DA):
            k.tien(DA2, [(y + w * .6, w * .4), (y + w * .85, w * .46), (y + w * 1.2, w * .28), (y + w * 1.7, .01)], 4 if XA else 8, dau=False)
        y += w * 1.7
    return y


def gach_vun(k, x, z, r, n, y=0, s=1.0):
    if XA:
        return
    for i in range(n):
        a, q = rng.uniform(0, TAU), r * math.sqrt(rng.uniform(0, 1))
        w = rng.uniform(.25, .75) * s
        with k.o(O_GACH if i % 5 else O_DA):
            hop_nhe(k, tron(GACH if i % 5 else DA, REU, rng.uniform(0, .5)), x + math.sin(a) * q, y + w * .2, z + math.cos(a) * q, w, w * .55, w * .7, ry=a * 3, rx=rng.uniform(-.4, .4), rz=rng.uniform(-.4, .4), lech=.15)


def thap_a(k):
    cum_thap(k, 7.0, 0, 7.4)
    gach_vun(k, 5.4, 2.6, 1.2, 9)


def thap_b(k):
    cum_thap(k, 4.6, 0, 4.7, thu=.72)
    gach_vun(k, -3.2, 1.4, .8, 6, s=.7)


def thap_do(k):  # tháp đổ nửa: bốn vách lở dần về một góc
    W, a = 6.4, 3.2
    hop(k, DA, 0, 0, 0, W * 1.2, .35, W * 1.2, o=O_DA)
    hop(k, GACH2, 0, .35, 0, W * 1.1, .4, W * 1.1, o=O_GACH)
    n = 3 if XA else 8
    for m in range(4):
        with k.tai(0, .75, 0, ry=m * math.pi / 2):
            for i in range(n):
                u = -a + (i + .5) * W / n
                p = xoay(0, m * math.pi / 2) @ np.array([u, 0, a])
                cao = np.clip(6.6 - 1.05 * (p[0] + p[2] * .9 + 1.4), .7, 7.4) * (1 if XA else rng.uniform(.82, 1.1))
                if m == 0 and abs(u) < .9:
                    if cao < 3.2:
                        continue
                    hop(k, GACH, u, 2.6, a - .45, W / n, cao - 2.6, .9, o=O_GACH, day=True)
                    continue
                t = 3 if cao > 3 and not XA else 1
                for j in range(t):
                    hop(k, tron(GACH, REU, .45 * rng.uniform(0, 1) if j == 0 else rng.uniform(0, .2)), u, cao * j / t, a - .45, W / n, cao / t, .9 - (j == t - 1) * .12, o=O_GACH, lech=.14)
                if i % 2 == 0:
                    chi(k, mau(GACH) * 1.1, u, 0, a + .1, .5, cao * .86, .3, o=O_GACH, lech=.08)
                if i % 3 == 1:
                    co_dai(k, u, cao, a - .45, 4, .4, .8)
            if m in (2, 3):
                hop(k, GACH, 0, 0, a + .35, 2.6, 3.4, .7, o=O_GACH)
                vom_lua(k, GACH, 3.4, a + .7, 2.7, 2.0, .7)
                vom_lua(k, GACH2, .1, a + .78, 1.7, 3.0, .1, trong="#4a281f")
                nguoi(k, "#a5735a", .4, a + .85, 1.6)
    if not XA:
        k.tien(tron(GACH, REU, .4), [(.7, 2.4), (1.5, 1.5), (2.0, .4)], 8, tam=(.6, .5))
    else:
        hop(k, GACH2, .5, .7, .5, 4, 1.1, 4, tren=(.3, .3))
    gach_vun(k, .6, .6, 2.2, 22, 1.2)
    gach_vun(k, 4.0, 4.0, 2.0, 24)
    co_dai(k, .5, 1.6, .5, 12, 1.8)
    co_dai(k, 3.8, 0, 3.6, 8, 1.6)


def kho_thuyen(k):  # nhà kho mái hình thuyền
    W, D, H = 9.0, 4.6, 4.4
    hop(k, DA, 0, 0, 0, W + 1, .3, D + 1, o=O_DA)
    hop(k, GACH2, 0, .3, 0, W + .5, .4, D + .5, o=O_GACH)
    for m in range(4):
        L, xa = ((W, D / 2), (D, W / 2))[m % 2]
        with k.tai(0, .7, 0, ry=m * math.pi / 2):
            vo(k, GACH, (-L / 2, xa), (L / 2, xa), 0, H, round(L / 1.1), 4, O_GACH)
            q = 6 if m % 2 == 0 else 3
            for i in range(q + 1):
                if XA and 0 < i < q:
                    continue
                hop(k, mau(GACH) * rng.uniform(1, 1.15), -L / 2 + .2 + i * (L - .4) / q, 0, xa + .04, .42, H, .3, o=O_GACH)
                chi(k, GACH2, -L / 2 + .2 + i * (L - .4) / q, 0, xa + .2, .18, H * .92, .1, o=O_GACH)
            for u in ((-W / 3, 0, W / 3) if m % 2 == 0 else (0,)):
                with k.tai(u):
                    vom_lua(k, GACH, .1, xa + .28, 1.35, 3.0, .25, trong="#1a120e" if m == 0 and u == 0 else "#4a281f")
                    if u or m:
                        nguoi(k, "#a5735a", .5, xa + .34, 1.35)
    y = .7 + H
    for e in (.3, .7, 1.0):
        hop(k, mau(GACH) * 1.1, 0, y, 0, W + e, .16, D + e, o=O_GACH, day=True)
        y += .16
    # hai tầng: tầng thấp rồi mái cong yên ngựa
    lop = [(W * .82, D * .78, 1.1)]
    for w, d, h in lop:
        hop(k, GACH, 0, y, 0, w, h, d, o=O_GACH)
        for i in range(0 if XA else 7):
            for s in (1, -1):
                hop(k, mau(GACH) * 1.1, -w / 2 + .2 + i * (w - .4) / 6, y, s * d / 2, .3, h, .2, o=O_GACH)
        y += h
        hop(k, mau(GACH) * 1.12, 0, y, 0, w + .5, .18, d + .5, o=O_GACH, day=True)
        y += .18
        for sx in (1, -1):
            for sz in (1, -1):
                goc_thap(k, sx * (W / 2 - .25), y - h - .2, sz * (D / 2 - .25), .55)
    nx, na = (2, 3) if XA else (10, 7)
    us, th = np.linspace(-1, 1, nx + 1), np.linspace(0, math.pi, na)
    V = np.array([(u * W * .4 * (1 + .06 * math.sin(t)), y + math.sin(t) ** .8 * (1.7 + .9 * abs(u) ** 2.4), math.cos(t) * D * .36) for u in us for t in th])
    C = tron(GACH, REU, rng.uniform(0, .55, len(V))) * rng.uniform(.75, 1.1, (len(V), 1))
    with k.o(O_GACH):
        k.them(V, [[i * na + j, i * na + j + 1, (i + 1) * na + j + 1, (i + 1) * na + j][::-1] for i in range(nx) for j in range(na - 1)], C)
        k.them(V[:na], [list(range(na))], mau(GACH) * .85)
        k.them(V[-na:], [list(range(na))[::-1]], mau(GACH) * .85)
    co_dai(k, 0, y + 1.6, 0, 22, 2.2)
    co_dai(k, 2.6, y + 1.8, 0, 8, .7)


def tuong_ms(k):  # đoạn tường đổ 8 m
    n = 4 if XA else 14
    h = .8 + 1.5 * np.abs(np.sin(np.linspace(.4, 3.4, n))) * rng.uniform(.7, 1.1, n)
    hop(k, GACH2, 0, -.6, 0, 8.4, .85, 1.3, o=O_GACH)
    for i in range(n):
        x = -4 + (i + .5) * 8 / n
        for j in range(1 if XA else 2):
            q = h[i] / (1 if XA else 2)
            hop(k, tron(GACH, REU, rng.uniform(0, .6 if j == 0 else .25)), x, .2 + j * q, 0, 8 / n, q, .85 - .1 * j, o=O_GACH, lech=.12)
        if i % 3 == 0:
            chi(k, mau(GACH) * 1.1, x, .2, .45, .4, h[i] * .8, .2, o=O_GACH)
            co_dai(k, x, h[i] + .2, 0, 4, .3, .7)
    gach_vun(k, 2.4, 1.3, 1.2, 12, s=.8)
    gach_vun(k, -2.6, -1.2, 1.0, 7, s=.8)
    co_dai(k, 0, 0, .9, 10, 1.6, .8)


def linga(k):  # bệ Linga - Yoni
    with k.o(O_DA):
        n = 5 if XA else 14
        hop(k, GACH2, 0, -.4, 0, 4.4, .65, 4.4, o=O_GACH)
        hop(k, DA3, 0, .25, 0, 3.2, .3, 3.2, o=O_DA)
        hop(k, DA, 0, .55, 0, 2.5, .22, 2.5, o=O_DA)
        hop(k, DA3, 0, .77, 0, 2.0, .4, 2.0, o=O_DA)
        for i in range(0 if XA else 20):  # hàng cánh sen, bầu ngực quanh bệ
            m, u = i // 5, (i % 5 - 2) * .42
            p = xoay(0, m * math.pi / 2) @ np.array([u, .97, 1.02])
            k.cau(DA2, *p, .17, .17, .1, muc=1)
        k.tien(DA, [(1.17, 1.15), (1.27, 1.3), (1.45, 1.3), (1.45, 1.05), (1.38, 1.0), (1.38, .1)], n, dau=False)
        hop(k, DA, 0, 1.24, 1.55, .5, .2, 1.0, tren=(.7, 1))
        k.tien(DA3, [(1.35, .42), (2.1, .42), (2.32, .4), (2.52, .28), (2.6, .04)], n, dau=False)
        chi(k, tron(DA, REU, .7), 0, 0, 2.6, 1.4, .25, .8)


def nan_da(k, khoi, luoi, giu, c, xa_giu=.12, **kw):
    """Tượng nặn mượt; bản xa giữ rất ít mặt. Màu loang theo khe do bóng khe lo."""
    with k.o(kw.get("o", O_DA)):
        k.nan([(np.array(a, float), r, g, c) for a, r, g in khoi], luoi=luoi * (2.2 if XA else 1), muot=kw.get("muot", 5), giu=giu * xa_giu if XA else giu)


def shiva(k):  # thần Shiva đá đứng trên bệ, sau lưng là vòm lá đề
    hop(k, GACH2, 0, -.4, 0, 2.4, .8, 2.4, o=O_GACH)
    hop(k, DA3, 0, .4, 0, 1.7, .5, 1.6, o=O_DA)
    hop(k, DA, 0, .9, 0, 1.4, .18, 1.3, o=O_DA)
    b = 1.08
    nan_da(k, [((s * .2, b + .1, .12), (.16, .1, .26), 0) for s in (1, -1)] + [((s * .19, b + .5, 0), (.16, .5, .18), 0) for s in (1, -1)]
           + [((0, b + 1.05, 0), (.36, .3, .25), 0), ((0, b + 1.4, .02), (.27, .32, .2), 0), ((0, b + 1.72, .02), (.4, .24, .23), 0), ((0, b + 2.02, .02), (.13, .16, .13), 0),
              ((0, b + 2.26, .05), (.19, .23, .2), 0), ((0, b + 2.55, 0), (.18, .2, .18), 0), ((0, b + 2.8, -.02), (.1, .2, .1), 0), ((0, b + .75, .2), (.12, .42, .08), 0)]
           + [((s * .46, b + 1.55, .02), (.12, .3, .13), s * .25) for s in (1, -1)] + [((s * .5, b + 1.2, .2), (.1, .12, .3), 0) for s in (1, -1)]
           + [((s * .25, b + 2.2, .02), (.05, .15, .07), 0) for s in (1, -1)], .045, .45, "#a19c8c")
    if not XA:
        k.vanh(DA2, 0, b + 1.08, 0, .36, .05, canh=14, ngang=4)
        k.vanh(DA2, 0, b + 2.42, .02, .2, .04, canh=12, ngang=4)
        with k.o(O_DA):
            k.ong(DA2, [(.52, b, .5), (.52, b + 1.9, .48)], .04, 5)  # đinh ba
            for q in (-.14, 0, .14):
                k.ong(DA2, [(.52, b + 1.85, .48), (.52 + q, b + 2.05, .48), (.52 + q, b + 2.4, .48)], [.035, .035, .01], 4)
    with k.tai(0, 0, -.3):
        vom_lua(k, "#8a8576", .9, -.12, 2.1, 3.5, .2, o=O_DA, c2=DA2)
    co_dai(k, 0, 0, 1.4, 6, .8, .7)


def apsara(k):  # tấm phù điêu ba vũ nữ
    hop(k, GACH2, 0, -.4, 0, 4.6, .7, 1.4, o=O_GACH)
    hop(k, DA, 0, .3, 0, 4.2, .4, 1.0, o=O_DA)
    hop(k, "#8a8270", 0, .7, 0, 3.8, 2.3, .36, o=O_DA)
    hop(k, DA2, 0, 3.0, 0, 4.1, .24, .56, o=O_DA)
    if XA:
        return
    for i in range(10):
        hop(k, DA2, -1.8 + i * .4, 2.78, .2, .26, .2, .1, o=O_DA, tren=(.4, .5))
        hop(k, DA2, -1.8 + i * .4, .72, .2, .3, .22, .12, o=O_DA, tren=(.5, .5))
    for x, s in ((-1.2, 1), (0, 1), (1.2, 1)):
        nguoi(k, "#b0a68e", .95, .2, 1.65 * s, x=x)
        nguoi(k, "#9c927c", .95, -.2, .01, x=x)
    co_dai(k, 1.6, 3.2, 0, 5, .4, .6)
    gach_vun(k, -2.4, .9, .6, 6, s=.6)


# ---------- Nha Trang ----------
def tram_huong(k):
    DAT, DAT2, HG = "#ecb79f", "#d99c84", "#e6bdb4"
    n = 10 if XA else 32
    with k.o("goc.san-da"):
        k.tien("#b9ab98", [(-2.2, 12.6), (0, 12.6)], n)
        k.tien("#c8b9a4", [(0, 10.6), (.45, 10.6)], n)
        k.tien("#b98a78", [(.45, 8.4), (.9, 8.3)], n)
    # lõi kính xanh sáu tầng
    ys = np.linspace(.9, 19, 2 if XA else 10)
    for i in range(len(ys) - 1):
        r0, r1 = (4.6 * (1 - max(0, (y - 8) / 11.5) ** 1.8 * .82) for y in ys[i:i + 2])
        with k.o("den" if i % 3 == 1 else "goc.kinh"):
            k.tien("#3f7f98" if i % 2 else "#4a8fa6", [(ys[i], r0), (ys[i + 1], r1)], 6 if XA else 16, dau=False)
        if not XA:
            k.tien("#d8d0c4", [(ys[i] - .1, r0 + .1), (ys[i] + .12, r0 + .1)], 16, dau=False)

    def canh(a0, R, y0, H, nua, c, bung=1.0, mo=0.0):
        """Cánh sen: mặt cong ôm lõi, đầu nhọn."""
        nu, nt = (2, 7) if XA else (6, 11)
        for lop, dr in ((1, 0), (-1, -.34)):
            V, C = [], []
            for t in np.linspace(0, 1, nt + 1):
                r = R * (.9 + .24 * bung * math.sin(math.pi * min(1, t * 1.15))) - R * .8 * t ** 2.6 + mo * t + dr * (1 - t * .8)
                w = nua * (1 - t ** 2.6) ** .75 * (.82 + .3 * math.sin(math.pi * min(1, t * 1.25)))
                for u in np.linspace(-1, 1, nu + 1):
                    a = a0 + u * w
                    V.append((math.sin(a) * r, y0 + H * t - .3 * abs(u) * t, math.cos(a) * r))
                    C.append(mau(c) * (.8 + .24 * t - .12 * abs(u)) * (1 if XA else rng.uniform(.94, 1.05)))
            F = [[j * (nu + 1) + i, j * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i][::lop] for j in range(nt) for i in range(nu)]
            with k.o(O_VOI):
                k.them(V, F, np.array(C) * (1 if lop > 0 else .7))
            if lop > 0 and not XA:
                for e in (0, nu):
                    k.ong(DAT2, [np.array(V[j * (nu + 1) + e]) * (.985, 1, .985) for j in range(nt + 1)], .17, 4)
    for i in range(6):
        canh(i * TAU / 6, 6.9, .9, 14.6, .37, DAT, .4)
    for i in range(6):
        canh((i + .5) * TAU / 6, 5.5, 6.6, 16.2, .36, "#f0c4ae", .3)
    k.tien("#d59a7c", [(19, 1.5), (21, 1.35), (23.4, .6), (25.2, .05)], 5 if XA else 10, dau=False)
    # nụ sen hồng dưới chân, bồn hoa, lan can
    for i in range(6):
        a = (i + .5) * TAU / 6
        with k.tai(math.sin(a) * 9.1, .45, math.cos(a) * 9.1, ry=a):
            if XA:
                k.tien(HG, [(0, .7), (1, 1.3), (2.3, .2)], 5)
                continue
            k.tien("#cdbfae", [(0, 1.25), (.4, 1.2)], 12)
            for j in range(10):
                b = j * TAU / 10
                hai_mat(k, [(math.sin(b - .3) * .6, .4, math.cos(b - .3) * .6), (math.sin(b + .3) * .6, .4, math.cos(b + .3) * .6), (math.sin(b + .18) * 1.25, 1.0, math.cos(b + .18) * 1.25), (math.sin(b) * 1.35, 1.5, math.cos(b) * 1.35), (math.sin(b - .18) * 1.25, 1.0, math.cos(b - .18) * 1.25)], HG)
            k.cau("#dfb0a6", 0, 1.5, 0, .75, .85, .75, muc=2)
            k.cau("#dfb0a6", 0, 2.55, 0, .45, .5, .45, muc=2)
    for i in range(0 if XA else 24):
        a = (i + .5) * TAU / 24
        if abs(math.sin(a / 2)) > .22:
            hop(k, "#d8cdb9", math.sin(a) * 12.2, 0, math.cos(a) * 12.2, .3, .95, .3, ry=a, o=O_VOI)
            with k.o(O_VOI):
                hop_nhe(k, "#d8cdb9", math.sin(a) * 12.2, .85, math.cos(a) * 12.2, 3.2, .14, .2, ry=a)
        if i % 4 == 0:
            cay_leo(k, math.sin(a) * 11.4, .4, math.cos(a) * 11.4, 1.5, 1.5, .5, 8, ("#5f8038", "#c0506a", "#d8a03c", "#6f8f42"))


def ponagar(k):  # nền 24 x 22 cao 2,4 m, thang ở +z
    G = GACH2
    for m in range(4):
        L, xa = ((24, 11), (22, 12))[m % 2]
        with k.tai(ry=m * math.pi / 2):
            vo(k, "#8a6450", (-L / 2, xa), (L / 2, xa), -3.2, 2.4, round(L / 2), 4, O_GACH, reu=.9)
            hop(k, "#a27c64", 0, 2.4, xa - .25, L, .55, .5, o=O_GACH) if m else [hop(k, "#a27c64", s * 7.5, 2.4, xa - .25, 9, .55, .5, o=O_GACH) for s in (1, -1)]
    with k.o("goc.gach-san"):
        k.them([(-12, 2.4, 11), (12, 2.4, 11), (12, 2.4, -11), (-12, 2.4, -11)], [[0, 1, 2, 3]], "#a08468")
    with k.tai(0, -1.0):  # bậc thang gạch
        bac(k, 0, 3.4, 11, 5.6, 10, sau=.46, c="#9a6a52")
        for s in (1, -1):
            hop(k, G, s * 3.1, -1, 13.4, .6, 2.8, 4.8, o=O_GACH)
            hop(k, G, s * 3.1, 1.8, 12.2, .6, 1.6, 2.4, o=O_GACH)
    for i in range(5):  # mười cột bát giác Mandapa
        for z in (8.2, 5.2):
            x = -6 + i * 3
            h = 3.1 if z > 6 else 2.6
            with k.o(O_GACH):
                k.tien(mau(GACH) * rng.uniform(.85, 1.1), [(2.4, .72), (2.65, .72), (2.65, .52), (2.4 + h - .3, .5), (2.4 + h - .2, .62), (2.4 + h, .6)], 4 if XA else 8, tam=(x, z))
            co_dai(k, x, 2.4 + h, z, 3, .3, .5)
    cum_thap(k, 6.6, 2.4, 6.6, 3, -2.2, -4.2)
    cum_thap(k, 4.4, 2.4, 4.3, 2, 6.9, -4.6, thu=.7)
    cum_thap(k, 3.2, 2.4, 3.2, 2, -8.9, -5.4, thu=.68)
    if not XA:
        with k.o(O_DA):  # lư hương
            k.tien(DA2, [(2.4, .5), (2.7, .3), (3.0, .35), (3.3, .62), (3.5, .6)], 10, tam=(-2.2, 1.6))
        with k.o("sang"):
            hop_nhe(k, "#d8743c", -2.2, 3.6, 1.6, .3, .2, .3)
        co_dai(k, 10, 2.4, 6, 8, 1.2)


def khach_san(k):  # khách sạn biển cong nhẹ, 26 x 14 m, cao 50 m, mặt biển +z
    TR, CAT, LAM = "#e6e1d6", "#c9b698", "#4c8496"
    tang, y0, dh = 13, 7.6, 3.05
    hop(k, CAT, 0, 0, 0, 28, 7, 15, o="goc.gach-via")
    hop(k, TR, 0, 7, 0, 29, .6, 16, o=O_VOI)
    luoi_kinh(k, 28, 15, .5, 6.6, 3 if XA else 9, 1 if XA else 2, 2 if XA else 5, w=.86, h=.86, sang=.7)
    hop(k, TR, 0, 3.4, 9, 9, .35, 4.5, o=O_VOI, day=True)
    for s in (1, -1):
        hop(k, TR, s * 4, 0, 10.8, .45, 3.4, .45, o=O_VOI)
    nx = 3 if XA else 8
    X = np.linspace(-11, 11, nx + 1)
    cong = lambda x: 1.7 * (1 - (x / 11) ** 2)  # noqa: E731

    def bang(y, h, z0, c, o, lat=1):
        V = [(x, y, lat * z0 + cong(x)) for x in X] + [(x, y + h, lat * z0 + cong(x)) for x in X]
        with k.o(o):
            k.them(V, [[i, i + 1, nx + 2 + i, nx + 1 + i][::lat] for i in range(nx)], c)
    H = tang * dh
    for s in (1, -1):
        hop(k, TR, s * 11.35, y0, .2, .8, H + 2.2, 10.6, o=O_VOI)
        hop(k, LAM, s * 11.8, y0 + 1, .2, .15, H - 1, 1.4, o="goc.kinh")
    for t in range(tang):
        y = y0 + t * dh
        if XA:
            if t % 2 == 0:
                for s in (1, -1):
                    bang(y, dh * 2, 4.4, LAM, "goc.kinh", s)
                    bang(y, .7, 4.5, TR, O_VOI, s)
            continue
        for s in (1, -1):
            for i in range(nx):
                a, b = X[i], X[i + 1]
                with k.o("den" if rng.random() < .4 else "goc.kinh"):
                    k.them([(a, y, s * 4 + cong(a)), (b, y, s * 4 + cong(b)), (b, y + dh, s * 4 + cong(b)), (a, y + dh, s * 4 + cong(a))], [[0, 1, 2, 3][::s]], KINH[rng.integers(3)])
            V = [(x, yy, s * z + cong(x)) for yy, z in ((y - .18, 4), (y - .18, 5.3), (y + .1, 5.3), (y + .1, 4)) for x in X]
            q = nx + 1
            with k.o(O_VOI):
                k.them(V, [[j * q + i, j * q + i + 1, (j + 1) * q + i + 1, (j + 1) * q + i][::s] for j in range(3) for i in range(nx)], TR)
            bang(y + .1, .85, 5.27, "#9ab8c0", "goc.kinh", s)
    for i in range(1, 0 if XA else nx):  # vách ngăn ban công
        for s in (1, -1):
            with k.o(O_VOI):
                hop_nhe(k, "#d8d2c5", X[i], y0 + H / 2, s * 4.6 + cong(X[i]), .16, H, 1.2)
    y = y0 + H
    hop(k, TR, 0, y, .8, 23.4, .5, 12.6, o=O_VOI)
    for i, (w, h) in enumerate(((16, 3.2), (9, 2.6))):  # tầng thượng, chóp cánh buồm
        hop(k, LAM, 0, y + .5, 0, w, h, 6 - i, o="goc.kinh")
        y += h + .5
        hop(k, TR, 0, y - .1, 0, w + 1.4, .4, 7.2 - i, o=O_VOI)
    P = [(-4, 0), (4, 0), (4, 1.2), (1.5, 5.0), (0, 6.2), (-2.4, 3.2)]
    n = len(P)
    V = [(a, y + b, .4) for a, b in P] + [(a, y + b, -.4) for a, b in P]
    k.them(V, [list(range(n)), list(range(2 * n - 1, n - 1, -1))] + [[i, n + i, n + (i + 1) % n, (i + 1) % n] for i in range(n)], "#cfd8d8")
    if not XA:  # hồ bơi trên khối đế, cây
        for s in (1, -1):
            hop(k, "#4fa3b4", s * 12.9, 7.6, 0, 1.6, .06, 9, o="goc.kinh")
            cay_leo(k, s * 9, .5, 8.3, 7, .8, .7, 14, ("#4f7034", "#62803a", "#5a7a36", "#c25a7a"))
        with k.o("sang"):
            hop_nhe(k, "#e0b878", 0, 3.25, 9.4, 7, .12, 3)


def hai_dang(k):  # ngọn hải đăng quét vôi trắng, hành lang vòm quanh chân, tâm đèn cao 21 m
    TR, XAM = "#e4dfd2", "#a9a497"
    n = 8 if XA else 20
    with k.o(O_DA):
        k.tien("#8f897b", [(-3.4, 4.7), (.3, 4.4)], n)
    with k.o("goc.san-da"):
        k.tien("#b3a996", [(.3, 4.4), (.36, 4.35)], n)
    if XA:
        with k.o(O_VOI):
            k.tien("#b9b1a0", [(.3, 3.9), (3.5, 3.9)], 8)
    else:
        for i in range(8):  # tám gian vòm
            a = i * TAU / 8
            with k.tai(0, .35, 0, ry=a):
                vach_cong(k, TR, 0, 0, 3.55, 3.1, 3.0, 1.75, 2.5, .4, o=O_VOI, long="#cfc8b8", tran=False)
                hop(k, XAM, 0, 0, 3.62, .01, .01, .01)
            with k.tai(0, .35, 0, ry=a + TAU / 16):
                hop(k, TR, 0, 0, 3.95, .5, 3.1, .5, o=O_VOI)
                hop(k, XAM, 0, 0, 4.0, .62, .35, .6, o=O_DA)
    with k.o(O_VOI):
        k.tien(XAM, [(3.35, 4.25), (3.6, 4.3), (3.65, 4.2)], n, dau=False)
        k.tien("#c9c1b0", [(3.64, 4.25), (4.0, 2.2)], n, dau=False)
        ys = np.linspace(.4, 17.6, 3 if XA else 9)
        rs = np.interp(ys, [0, 4, 17.6], [2.35, 2.1, 1.55])
        C = np.array([mau(TR) * (1 if XA else rng.uniform(.84, 1.02)) * (.72 if y < 1 or 16 < y else 1) for y in ys])
        k.tien(C, list(zip(ys, rs)), n, dau=False)
        for y, r in ((8.2, 1.95), (12.6, 1.78)):
            if not XA:
                k.tien(XAM, [(y, r), (y + .1, r + .12), (y + .28, r + .12), (y + .36, r - .03)], n, dau=False)
        k.tien(TR, [(17.3, 1.6), (18.0, 2.5), (18.35, 2.55), (18.35, 1.2)], n, dau=False)
    if not XA:
        for i, y in enumerate((5.4, 7.2, 10.0, 11.6, 14.4, 16.0)):
            r = np.interp(y, [0, 4, 17.6], [2.35, 2.1, 1.55])
            with k.tai(ry=i * 1.9):
                hop(k, XAM, 0, y - .1, r, .75, 1.1, .16, o=O_VOI)
                with k.o("den"):
                    tam(k, KINH[0], 0, y + .45, r + .09, .45, .8)
        with k.tai(ry=0):
            hop(k, "#3f5a4e", 0, .4, 2.3, 1.1, 2.2, .16, o=O_GO)
        for r, y in ((2.45, 19.35), (2.45, 18.85)):
            k.vanh("#5a5d58", 0, y, 0, r, .04, canh=20, ngang=4)
        for i in range(14):
            a = i * TAU / 14
            k.tien("#5a5d58", [(18.35, .035), (19.35, .035)], 3, dau=False, tam=(math.sin(a) * 2.45, math.cos(a) * 2.45))
    with k.o(O_VOI):
        k.tien(TR, [(18.35, 1.35), (19.6, 1.35), (19.7, 1.5), (19.8, 1.3)], n, dau=False)
    with k.o("goc.kinh"):
        k.tien("#8fb0b4", [(19.8, 1.22), (22.0, 1.22)], n // 2, dau=False)
    with k.o("sang"):
        k.tien("#ffe6a8", [(20.2, .3), (20.6, .62), (21.4, .62), (21.8, .3)], 6 if XA else 10)
    if not XA:
        for i in range(8):
            a = i * TAU / 8
            k.tien("#40463f", [(19.8, .05), (22, .05)], 3, dau=False, tam=(math.sin(a) * 1.24, math.cos(a) * 1.24))
    with k.o("goc.kim-loai"):
        k.tien("#3f5f52", [(21.95, 1.65), (22.15, 1.65), (22.9, 1.15), (23.4, .4), (23.7, .2), (24.0, .22), (24.3, .03), (25.6, .02)], n // 2 if XA else 14, dau=False)


# ---------- Mũi Né ----------
CATS = ("#d9b377", "#c99f63", "#e2c18a")


def lau_dai_cat(k):  # tượng cát: bốn tháp góc ở (±4, ±4), tháp giữa, cổng ở +z
    C1, C2, C3 = CATS
    O = "goc.cat"
    n = 7 if XA else 18

    def thap(x, z, r, h, chop, tang=1):
        with k.o(O):
            V = [(-.6, r * 1.45), (.25, r * 1.2), (.7, r * 1.05), (h * .55, r * .95), (h - .5, r * .92), (h - .3, r * 1.18), (h, r * 1.2), (h, r * .8)]
            k.tien(np.array([mau(C1) * rng.uniform(.88, 1.08) for _ in V]), V, n, tam=(x, z), dau=False)
            if not XA:
                for i in range(9):  # răng cưa
                    a = i * TAU / 9
                    hop_nhe(k, C3, x + math.sin(a) * r * 1.08, h + .18, z + math.cos(a) * r * 1.08, r * .36, .42, r * .26, ry=a, lech=.05)
                for i in range(6):  # ô cửa khoét
                    a, y = i * TAU / 6 + .3, h * (.35 + .3 * (i % 2))
                    with k.tai(x, y, z, ry=a):
                        k.them([(-.17, 0, r + .03), (.17, 0, r + .03), (.17, .45, r + .02), (0, .68, r + .02), (-.17, .45, r + .02)], [[0, 1, 2, 3, 4]], "#6b4d2c")
                for j in range(3):  # đường khắc quanh thân
                    k.tien(C2, [(h * (.2 + j * .27), r * 1.0), (h * (.2 + j * .27) + .1, r * 1.03), (h * (.2 + j * .27) + .2, r * .98)], n, dau=False, tam=(x, z))
            q = 9
            t = np.linspace(0, 1, 3 if XA else q)
            k.tien(np.array([mau(C3 if i % 2 else C2) for i in range(len(t))]), [(h - .05 + chop * v, r * .86 * (1 - v) ** .85 * (1 + (.09 if i % 2 and not XA else 0)) + .02) for i, v in enumerate(t)], n, tam=(x, z), dau=False)
    with k.o(O):
        k.tien(C2, [(-1.4, 8.2), (.0, 7.2), (.22, 6.4)], 9 if XA else 22)
    for i, (x, z) in enumerate(((-4, 4), (4, 4), (4, -4), (-4, -4))):
        thap(x, z, 1.35, 5.4 + (i % 2) * .5, 2.6)
    thap(0, 0, 1.9, 8.0, 3.8)
    if not XA:  # đường xoắn ốc quanh tháp giữa
        t = np.linspace(0, 1, 34)
        with k.o(O):
            k.ong(C3, np.stack([np.sin(t * 13) * (2.3 - .25 * t), .7 + 6.4 * t, np.cos(t * 13) * (2.3 - .25 * t)], 1), .26, 5, det=.6)
    for m in range(4):  # tường thành
        with k.tai(ry=m * math.pi / 2), k.o(O):
            if m == 0:
                for s in (1, -1):
                    hop(k, C1, s * 2.15, 0, 4, 2.1, 3.0, .9, o=O)
                vach_cong(k, C1, 0, 0, 4.1, 2.6, 3.9, 1.6, 2.7, 1.3, o=O, long="#8a6a42")
                if not XA:
                    for s in (1, -1):
                        k.tien(C1, [(3.8, .4), (4.5, .38), (5.4, .02)], 8, tam=(s * 1.0, 4.1))
            else:
                hop(k, C1, 0, 0, 4, 6, 2.9, .9, o=O)
            for i in range(0 if XA else 7):
                if m or abs(i - 3) > 1:
                    hop(k, C3, -2.55 + i * .85, 2.9, 4.1, .45, .45, .6, o=O)
            if m and not XA:  # mảng chạm sóng và cá
                for i in range(5):
                    k.ong(C3, [(-2.4 + i, 1.0, 4.47), (-2.1 + i, 1.45, 4.5), (-1.7 + i, 1.2, 4.5), (-1.85 + i, 1.0, 4.48)], .07, 4)
    if XA:
        return
    for x, z, y, c in ((0, 0, 11.75, "#c8402f"), (-4, 4, 8.0, "#e0a03a"), (4, 4, 8.5, "#3f86a8")):  # cờ
        k.tien("#7a5a3a", [(y - .5, .04), (y + 1.2, .03)], 4, tam=(x, z))
        with k.o("goc.vai"):
            hai_mat(k, [(x, y + .5, z), (x + .95, y + .8, z + .15), (x, y + 1.15, z)], c)
    for i in range(16):  # vỏ sò, đống cát, xô xẻng của nghệ nhân
        a = i * TAU / 16
        k.cau(("#e8dcc8", "#d9a08a", "#c9b0a0")[i % 3], math.sin(a) * 6.2, .28, math.cos(a) * 6.2, .16, .1, .13, muc=1)
    with k.o(O):
        k.tien(C2, [(-.8, 1.6), (.3, 1.1), (.9, .1)], 9, tam=(6.8, 2.4))
    k.tien("#3f7fa0", [(0, .3), (.65, .42), (.65, .36), (.5, .34)], 10, tam=(6.4, 4.3))
    k.ong("#8a6a4a", [(6.7, .7, 2.2), (6.2, 2.0, 1.9)], .05, 5)


def tua_bin(k):  # trụ gió cao 42 m, trục quay ở z=+2,6
    TR = "#dcdfe0"
    n = 6 if XA else 14
    k.tien("#a5a298", [(-.8, 2.6), (.25, 2.4), (.35, 2.0)], n)
    with k.o("goc.kim-loai"):
        k.tien(np.array([mau(TR) * q for q in ((.86, .97, 1.0, 1.0) if not XA else (.9, 1))]), [(.3, 1.35), (14, 1.2), (28, 1.02), (41, .82)] if not XA else [(.3, 1.35), (41, .82)], n, dau=False)
        if XA:
            hop(k, TR, 0, 41, -.6, 1.9, 2.0, 5.4)
        else:
            k.tien("#b9bdbd", [(13.9, 1.24), (14.1, 1.24)], n, dau=False)
            k.tien("#b9bdbd", [(27.9, 1.06), (28.1, 1.06)], n, dau=False)
            with k.tai(0, 42, 0, rx=math.pi / 2):
                k.tien(TR, [(-3.4, .7, .8), (-3.0, .98, 1.05), (1.0, 1.0, 1.1), (1.9, .75, .8)], 12)
            hop(k, "#c4c8c8", 0, 43, -1.8, 1.0, .4, 1.4)
            k.tien("#7a8080", [(43.4, .03), (44.4, .03)], 4, tam=(.3, -2.6))
            hop(k, "#5a6a70", 0, .3, 1.36, .9, 2.1, .1)
            hop(k, "#a8a69c", 0, 0, 2.2, 1.4, .3, 1.4)
            hop(k, "#8a9894", 3.6, 0, .8, 1.8, 1.7, 1.4)
    with k.o("sang"):
        hop_nhe(k, "#c8322a", 0, 43.55 if not XA else 43.2, -2.4, .26, .3, .26)


def tua_bin_canh(k):  # ba cánh dài 18,5 m, quay quanh trục z, gốc ở tâm
    with k.o("goc.kim-loai"):
        with k.tai(rx=math.pi / 2):
            k.tien("#dfe2e2", [(-.7, .85), (.1, .9), (.7, .62), (1.1, .1)], 10)
        for i in range(3):
            with k.tai(rz=i * TAU / 3):
                t = np.linspace(0, 1, 8)
                r = np.interp(t, [0, .06, .2, .6, 1], [.42, .42, .95, .55, .1])
                g = np.interp(t, [0, .06, .2, 1], [1.2, 1.1, .5, .06])
                V = []
                for a, b, c in zip(t, r, g):
                    d = max(.05, .42 * (1 - a * .85)) if a > .1 else .4
                    P = np.array([(-b * .35, 0, 0), (0, 0, d * .5), (b * .65 + .02, 0, 0), (0, 0, -d * .5)])
                    V.append((xoay(0, g[0] * 0 + c) @ P.T).T + (0, .5 + a * 18, .1 + a * a * .5))
                F = [[j * 4 + i2, j * 4 + (i2 + 1) % 4, (j + 1) * 4 + (i2 + 1) % 4, (j + 1) * 4 + i2] for j in range(7) for i2 in range(4)]
                C = np.repeat([mau("#e4e6e6") if a < .84 else mau("#c0524a") for a in t], 4, 0)
                k.them(np.concatenate(V), F, C)


def thung(k, x, y, z, r=.95, nghieng=0, c="#8a6a48", ry=0):
    """Thuyền thúng tre trét dầu rái."""
    with k.tai(x, y, z, rx=nghieng, ry=ry):
        n = 7 if XA else 16
        with k.o(O_GO):
            k.tien(c, [(0, r * .55), (.12, r * .82), (.42, r), (.5, r)], n)
            k.tien(mau(c) * .6, [(.5, r * .92), (.2, r * .8), (.16, .01)], n, dau=False)
        if not XA:
            k.vanh("#b08a58", 0, .5, 0, r * .97, .05, canh=16, ngang=4)
            hop(k, GO3, 0, .36, 0, r * 1.7, .06, .22, o=O_GO)


def cum_thung(k):  # sáu thúng trên bãi, lưới và phao
    for i, (x, z, g, ry) in enumerate(((0, 0, 0, .3), (2.2, .6, 0, 1), (.9, 2.3, 0, 2), (-2.0, 1.0, 1.25, .4), (-1.6, -1.7, 2.9, 0), (2.4, -1.7, 0, 2.4))):
        thung(k, x, .85 if g == 1.25 else .55 if g > 2 else 0, z, .92 + .08 * (i % 2), g, ("#8a6a48", "#a07a4e", "#6f5a44", "#3f6f86")[i % 4], ry)
    if XA:
        return
    for i in range(14):
        a = i * 2.4
        with k.o("goc.vai"):
            k.cau(("#4f7a70", "#5f8a7c", "#3f6a64")[i % 3], .3 + math.sin(a) * .5, .12 + .05 * (i % 3), -3 + math.cos(a) * .5, .42, .16, .36, muc=1, xoay_=(0, a, 0))
    for i in range(8):
        k.cau("#d98a3a" if i % 2 else "#e2ddd0", .3 + math.sin(i * 2.1) * .8, .3, -3 + math.cos(i * 2.1) * .7, .12, muc=1)
    for x, ry in ((3.4, .3), (3.7, .5)):
        k.ong(GO3, [(x, .1, 1.2), (x + ry * .4, .16, 3.0)], [.04, .04], 4)
        hop(k, GO3, x + ry * .4, .1, 3.2, .24, .06, .6, o=O_GO)


def ghe_ca(k):  # ghe đánh cá 12 m, mũi +z, mặt nước y=0
    with k.tai(0, -.55):
        than_ghe(k, 12, 3.5, 1.5, "#2f6f94", "#a13f32", 1.6, n=12, long="#7a5f46")
        if not XA:
            for s in (1, -1):  # dải sơn trắng, mắt ghe
                t = np.linspace(-.9, .9, 13)
                w = 1.75 * np.clip(1 - np.abs(t) ** 2.6, .06, 1)
                k.ong("#e0dccb", np.stack([s * (w * .97 + .02), 1.18 + 1.35 * np.abs(t) ** 2.6, t * 5.95], 1), .09, 4)
                with k.tai(s * 1.0, 1.95, 4.45, ry=s * (math.pi / 2 - .62)):
                    with k.tai(rx=math.pi / 2):
                        k.tien("#eeeade", [(0, .3), (.06, .28)], 10)
                        k.tien("#1c1c1c", [(.06, .14), (.09, .12)], 8)
        # cabin sau
        hop(k, "#3f86a4", 0, .9, -2.9, 2.2, 2.1, 2.8, o=O_GO)
        hop(k, "#c2493a", 0, 3.0, -2.9, 2.7, .18, 3.4, o=O_GO)
        if not XA:
            for s in (1, -1):
                for z in (-3.6, -2.4):
                    o_kinh(k, s * 1.12, 2.3, z, .7, .7, ry=s * math.pi / 2)
                o_kinh(k, s * .55, 2.3, -1.48, .7, .7)
            for z, h in ((1.2, 5.2), (-4.6, 4.0)):
                k.tien(GO3, [(.8, .09), (h + 1, .05)], 5, tam=(0, z))
            k.ong(GO3, [(0, 2.0, 1.2), (0, 4.4, 4.2)], .05, 4)
            for a, b in (((0, 6.1, 1.2), (0, 3.0, 5.6)), ((0, 6.1, 1.2), (0, 5.0, -4.6)), ((0, 5.0, -4.6), (0, 3.0, -5.7))):
                k.ong("#3a3a38", [a, b], .015, 3)
            for i in range(5):  # cờ dây
                with k.o("goc.vai"):
                    hai_mat(k, [(0, 5.95 - i * .2, .6 - i * 1.0), (0, 5.93 - i * .2, .2 - i * 1.0), (0, 5.5 - i * .2, .4 - i * 1.0)], DEN[i])
            with k.o("goc.vai"):
                hai_mat(k, [(0, 5.0, -4.6), (0, 5.0, -5.7), (0, 4.3, -5.7), (0, 4.3, -4.6)], "#c62f26")
            for i in range(8):
                with k.o("goc.vai"):
                    k.cau(("#4f7a70", "#2f6f7a")[i % 2], rng.uniform(-.7, .7), 1.15, rng.uniform(-.6, 2.6), .5, .22, .45, muc=1)
            thung(k, 0, 1.3, 3.2, .8)
            for s in (1, -1):
                for i in range(6):
                    with k.o("den"):
                        k.cau("#e8e4d0", s * .9, 3.35, -4.2 + i * .5, .1, muc=1)


def nha_chai(k):  # nhà làng chài 8 x 7 m, sân phơi cá phía +z
    hop(k, "#a59c88", 0, -.8, 0, 8.2, 1.0, 7.2, o="goc.be-tong")
    c = "#ffffff"
    for p, q in (((-3.8, 1.2), (3.8, 1.2)), ((3.8, 1.2), (3.8, -3.4)), ((3.8, -3.4), (-3.8, -3.4)), ((-3.8, -3.4), (-3.8, 1.2))):
        doc = abs(p[0] - q[0]) < .1
        vo(k, c, p, q, .2, 3.1, 4, 3, "tuong.voi", dinh=1.05 if doc else None)
    n = 1 if XA else 11
    for s, sau in ((1, 2.75), (-1, 2.75)):  # mái tôn lượn, vài tấm gỉ
        for i in range(n):
            a, b = -4.15 + i * 8.3 / n, -4.15 + (i + 1) * 8.3 / n
            with k.o("goc.ton"):
                k.them([(a, 2.98, -1.1 + s * sau), (b, 2.98, -1.1 + s * sau), (b, 4.25, -1.1), (a, 4.25, -1.1)], [[0, 1, 2, 3][::s]], ("#8a9294", "#9a6a4c", "#7f8a8c", "#95999a")[(i * 5 + (s > 0)) % 4])
    hop(k, "#6a7274", 0, 4.2, -1.1, 8.3, .1, .4)
    with k.o("goc.co"):  # mái hiên lá dừa
        k.them([(-3.9, 2.35, 3.9), (3.9, 2.35, 3.9), (3.9, 2.95, 1.2), (-3.9, 2.95, 1.2)], [[0, 1, 2, 3]], "#a08a58")
        k.them([(-3.9, 2.3, 3.9), (3.9, 2.3, 3.9), (3.9, 2.85, 1.2), (-3.9, 2.85, 1.2)], [[3, 2, 1, 0]], "#5a4a30")
        for i in range(0 if XA else 20):
            u = -3.8 + i * .4
            hai_mat(k, [(u, 2.36, 3.88), (u + .36, 2.36, 3.88), (u + .15, 2.02, 4.02)], ("#8f7a4a", "#a8925c")[i % 2])
    for x in (-3.7, -1.2, 1.2, 3.7):
        chi(k, GO3, x, .2, 3.7, .13, 2.2, .13, o=O_GO)
    hop(k, "#4f7f8f", -.9, .2, 1.24, 1.1, 2.1, .08, o=O_GO)
    if XA:
        return
    cua_so(k, 1.9, 1.75, 1.2, 1.1, 1.1, chop="#4f7f8f")
    cua_so(k, -2.6, 1.75, 1.2, .9, 1.1, chop="#4f7f8f")
    for s in (1, -1):
        cua_so(k, s * 3.8, 1.8, -1.2, 1.0, 1.0, ry=s * math.pi / 2, chop="#4f7f8f")
    # lưới vắt hiên, giàn phơi cá, chum mắm
    with k.o("goc.vai"):
        for i in range(6):
            hai_mat(k, [(1.3 + i * .4, 2.3, 3.72), (1.7 + i * .4, 2.3, 3.72), (1.75 + i * .4, 1.1 + .2 * (i % 2), 3.85), (1.3 + i * .4, 1.2, 3.8)], "#4f7a70")
    for x in (-2.6, .2):
        for s in (1, -1):
            hop(k, GO3, x + s * 1.1, .2, 2.7, .08, .7, .08, o=O_GO)
        hop(k, "#b9a070", x, .9, 2.7, 2.6, .06, 1.2, o=O_GO)
        for i in range(12):
            hop(k, ("#c9c4b4", "#b0a898")[i % 2], x - 1.1 + (i % 6) * .44, .96, 2.45 + (i // 6) * .5, .12, .05, .36, ry=.3)
    for x in (-3.4, -2.7, 3.3):
        k.tien("#7a4a34", [(.2, .22), (.5, .36), (.85, .3), (.95, .24)], 8, tam=(x, 1.65))


def leu(k):  # chòi bạt nghỉ mát trên cát, bạt để game nhuộm
    for sx in (1, -1):
        for sz in (1, -1):
            k.ong(GO3, [(sx * 2.0, -.3, sz * 1.7), (sx * 1.9, 2.35 + .35 * (sz < 0), sz * 1.6)], .07, 5)
    P = [(-2.3, 2.3, 2.0), (2.3, 2.3, 2.0), (2.3, 2.65, -2.0), (-2.3, 2.65, -2.0)]
    m = 1 if XA else 5
    V = []
    for j in range(m + 1):
        for i in range(m + 1):
            u, v = i / m, j / m
            V.append(np.array(P[0]) * (1 - u) * (1 - v) + np.array(P[1]) * u * (1 - v) + np.array(P[2]) * u * v + np.array(P[3]) * (1 - u) * v - np.array([0, .32 * math.sin(math.pi * u) * math.sin(math.pi * v), 0]))
    F = [[j * (m + 1) + i, j * (m + 1) + i + 1, (j + 1) * (m + 1) + i + 1, (j + 1) * (m + 1) + i] for j in range(m) for i in range(m)]
    with k.o("mau.vai"):
        k.them(V, F, np.array([mau("#ffffff") * (.95 if i % 2 else .72) for i in range(len(V))]))
        for i in range(0 if XA else 8):
            hai_mat(k, [(-2.3 + i * .575, 2.3, 2.0), (-1.73 + i * .575, 2.3, 2.0), (-2.0 + i * .575, 2.0, 2.03)], "#ffffff" if i % 2 else "#c9c9c9")
    if XA:
        return
    with k.o("goc.vai"):
        hop_nhe(k, "#b8925c", 0, .04, 0, 3.2, .08, 2.6)
        for x, c in ((-.9, "#b5523f"), (.1, "#3f7f8c")):
            hop_nhe(k, c, x, .18, -.6, .6, .2, .5, ry=x)
    hop(k, GO3, .9, .08, .3, .9, .4, .6, o=O_GO)
    for i in range(3):  # dừa tươi
        k.cau("#6f8f3a", .65 + i * .25, .6, .3 + .1 * (i % 2), .14, .16, .14, muc=1)
    hop(k, "#c8d4d4", -1.6, 0, -1.2, .7, .5, .45)
    hop(k, "#3f7fa0", -1.6, .5, -1.2, .74, .12, .49)
    with k.tai(3.4, .0, .6, ry=.6, rx=.0):  # ván trượt cát
        with k.o("mau"):
            hop_nhe(k, "#ffffff", 0, .75, 0, .5, 1.6, .05, rx=-.25, day=True)


def sen(k):  # khóm sen bán kính 5 m trên mặt nước y=0
    m = 16 if XA else 58
    for i in range(m):
        a, q = i * 2.39996, 5 * math.sqrt((i + .5) / m)
        x, z = math.sin(a) * q + (0 if XA else rng.uniform(-.3, .3)), math.cos(a) * q
        r, y = rng.uniform(.38, .72) * (1.6 if XA else 1), (.04 if i % 3 else rng.uniform(.3, .8))
        c = ("#5f8246", "#4f7440", "#74934f")[i % 3]
        with k.o("goc.co"):
            t = np.linspace(.25, TAU - .1, 4 if XA else 8)
            V = [(x, y - .03, z)] + [(x + math.sin(b + a) * r, y + .05 * (i % 2), z + math.cos(b + a) * r) for b in t]
            k.them(V, [[0, j, j + 1] for j in range(1, len(V) - 1)], c)
        if y > .2 and not XA:
            k.tien("#6b7f45", [(-.6, .025), (y - .03, .02)], 3, dau=False, tam=(x, z))
        if i % 4 == 1 and not XA:
            h = rng.uniform(.75, 1.2)
            k.tien("#6b7f45", [(-.6, .025), (h, .02)], 3, dau=False, tam=(x + .4, z))
            for j in range(7):
                b = j * TAU / 7
                o1 = np.array([math.sin(b), 0, math.cos(b)])
                e = np.array([math.cos(b), 0, -math.sin(b)]) * .1
                p = np.array([x + .4, h, z])
                hai_mat(k, [p, p + o1 * .2 + e + (0, .12, 0), p + o1 * .3 + (0, .32, 0), p + o1 * .2 - e + (0, .12, 0)], "#dc9ab0" if i % 8 == 1 else "#e8dcdc")
            k.cau("#d8b84a", x + .4, h + .12, z, .09, muc=1)


# ---------- Sơn Đoòng ----------
def rung_(p, f=1.0, s=0.0):
    x, y, z = p
    return (math.sin(x * 1.3 * f + y * .7 * f + s) + math.sin(y * 1.9 * f - z * 1.1 * f + s * 2) + math.sin(z * 1.7 * f + x * .9 * f + s * 3) + .7 * math.sin((x + y * 1.4) * 3.1 * f + s)) / 3.7


def cua_da(k, vong, gx, gh, n, nhu, day_leo, hat=0.0, chan=-1.5):
    """Vách đá vôi có miệng hang: `vong` là các vòng (nửa rộng, cao, z, độ gồ ghề, màu) từ lòng hang ra ngoài rồi lên đỉnh, về sau lưng."""
    n = 9 if XA else n
    t = np.linspace(0, math.pi, n + 1)
    V, C = [], []
    for j, (w, h, z, g, c) in enumerate(vong):
        for i, a in enumerate(t):
            p = np.array([-math.cos(a) * w, chan if i in (0, n) else math.sin(a) ** .8 * h, z])
            if g:
                e = rung_(p, .55, hat) * 1.0 + (0 if XA else rung_(p, 1.6, hat + 2) * .45)
                p = p + np.array([-math.cos(a), .75 * math.sin(a), .6]) * e * g
                if i in (0, n):
                    p[1] = chan
            V.append(p)
            q = mau(c) * (1 + .22 * rung_(p * (2.2, .35, 1), 1.0, hat))  # vệt nước chảy dọc
            if g and p[1] > 1:
                q = tron(q, "#54693a", np.clip((rung_(p, .9, hat + 5) - .1) * 1.4 + (.55 if vong[j][3] and j >= len(vong) - 4 else 0), 0, .85))
            C.append(q)
    m = n + 1
    F = [[j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i][::-1] for j in range(len(vong) - 1) for i in range(n)]
    toi = [f for f in F if f[0] // m < 2]
    V, C = np.array(V), np.array(C)
    k.them(V, toi, C)
    k.them(V[:m], [list(range(m))[::-1]], "#050606")
    with k.o("goc.vach-da"):
        k.them(V, [f for f in F if f[0] // m >= 2], C)
    # thạch nhũ quanh vòm
    for i in range(nhu // 3 if XA else nhu):
        a = math.pi * (.12 + .76 * (i + .5) / nhu * (3 if XA else 1))
        a += rng.uniform(-.09, .09)
        w, h, z = gx * rng.uniform(.6, 1.02), gh * rng.uniform(.82, 1.04), rng.uniform(-2.6, .9)
        x, y = -math.cos(a) * w, math.sin(a) ** .8 * h
        L = (.08 + .5 * rng.uniform(0, 1) ** 2.6) * gh * (.55 + .45 * math.sin(a))
        if abs(x) < gx * .55:
            L = min(L, max(.3, y - gh * .62))
        with k.o(O_DA):
            k.tien(("#b5ab94", "#a29a86", "#c2b69c")[i % 3], [(y - L, .02), (y - L * .55, .1 + L * .05), (y + .25, .2 + L * .13)], 4 if XA else 6, dau=False, tam=(x, vong[3][2] + z))
    for s in (1, -1):  # măng đá, cột nhũ hai bên lối
        for i in range(1 if XA else 4):
            x, h = s * gx * (.86 + .1 * i), rng.uniform(.8, 2.0)
            with k.o(O_DA):
                k.tien("#a89e88", [(chan, .55), (.2, .42), (h * .6, .24), (h, .04)], 6, dau=False, tam=(x, vong[3][2] + .6 - i * .5))
    if XA:
        return
    # tảng đá chân vách, dương xỉ, dây leo
    for i in range(12):
        s, r = 1 if i % 2 else -1, rng.uniform(.5, 1.2)
        with k.o("goc.vach-da"):
            k.cau("#8c897c", s * gx * rng.uniform(1.15, 2.1), r * .1, vong[4][2] + rng.uniform(.6, 1.8), r, r * .75, r * .9, muc=2 if r > .9 else 1, xoay_=(i, i * 2, 0), lech=.12)
    for i in range(day_leo):
        a = math.pi * (.1 + .8 * i / max(1, day_leo - 1)) + rng.uniform(-.05, .05)
        x, y = -math.cos(a) * gx * 1.12, math.sin(a) ** .8 * gh * 1.16
        L = rng.uniform(.25, .7) * y * (.45 if abs(x) < gx * .6 else 1)
        z = vong[4][2] + .5
        P = [(x + .12 * math.sin(q * 5 + i), y - L * q, z + .15 * math.sin(q * 3)) for q in np.linspace(0, 1, 4)]
        k.ong("#4d5f30", P, .045, 3)
        for q in range(5):
            b = P[min(3, q * 3 // 4)]
            hai_mat(k, [(b[0] - .22, b[1] - .1 * q, b[2] + .06), (b[0], b[1] - .34 - .1 * q, b[2] + .14), (b[0] + .24, b[1] - .06 * q, b[2] + .06), (b[0], b[1] + .12, b[2] + .04)], ("#5f7a38", "#728c42", "#4c6630")[(q + i) % 3])
    for i in range(16):
        s = 1 if i % 2 else -1
        x, z = s * gx * rng.uniform(1.05, 2.0), vong[4][2] + rng.uniform(.6, 2.0)
        for j in range(6):
            with k.o("goc.co"):
                b = j * TAU / 6 + i
                k.la(("#5a7c38", "#6b8a40")[i % 2], (x, .1, z), (math.sin(b), .9, math.cos(b)), rng.uniform(.7, 1.3), .22, cong=.55, dot=2)


def mieng_hang(k):  # vách rộng 22 m, cao 12 m, miệng hang rộng 8 cao 6 ở z=+2
    X, T = "#8f8c80", "#12120f"
    cua_da(k, [(2.4, 2.6, -5.5, 0, "#050606"), (3.2, 4.2, -3.0, 0, T), (3.9, 5.2, .2, .1, "#4a473e"), (4.4, 5.9, 1.9, .25, "#8a8576"), (5.6, 7.0, 2.7, .55, X), (7.4, 8.3, 2.2, .8, "#9a978a"),
               (9.2, 9.8, .6, .9, X), (10.4, 11.0, -2.0, .9, "#85836f"), (10.4, 11.3, -5.4, .9, "#7c7f62"), (9.0, 9.6, -9.0, .8, "#757a58"), (6.5, 5.5, -12.0, .5, "#6c7450")], 4.2, 5.7, 26, 24, 13)


def cua_hang(k):  # miệng hang nhỏ trên sườn dốc, rộng 12 cao 8
    cua_da(k, [(1.4, 1.6, -3.4, 0, "#050606"), (2.0, 2.6, -1.6, 0, "#12120f"), (2.4, 3.3, .4, .1, "#4a473e"), (2.8, 3.8, 1.6, .2, "#8a8576"), (3.7, 4.7, 2.1, .4, "#96938a"), (4.9, 5.7, 1.5, .55, "#8f8c80"),
               (5.8, 6.6, -.2, .6, "#85836f"), (6.0, 6.8, -3.0, .6, "#7c7f62"), (5.0, 5.4, -6.4, .5, "#6c7450")], 2.7, 3.7, 22, 16, 10, hat=3.0, chan=-3.5)


# ---------- tượng Phật ----------
def tuong_phat(k):  # Thích Ca ngồi thiền trên đài sen, cao 14 m
    TR, TR2 = "#e2e0d8", "#c9c6bb"
    n = 8 if XA else 28
    with k.o(O_DA):
        k.tien("#9a968a", [(-2.5, 5.6), (.5, 5.4)], n)
        k.tien("#aaa698", [(.5, 4.7), (1.0, 4.6)], n)
        k.tien(TR2, [(1.0, 3.7), (1.3, 3.9), (1.5, 3.4), (2.5, 3.2), (2.7, 3.7), (2.95, 3.6)], n)
    if not XA:
        for i in range(8):
            a = i * TAU / 8
            with k.tai(0, 1.5, 0, ry=a):
                hop(k, "#b9ae94", 0, .1, 3.2, 1.7, .75, .2, o=O_DA)
                hop(k, "#c2a45a", 0, .25, 3.32, 1.2, .42, .05)
    for r, y, h, q, le in ((3.5, 2.9, 1.25, 12, 0), (3.3, 3.15, 1.35, 12, .5)):  # cánh sen
        for i in range(q // 2 if XA else q):
            a = (i + le) * TAU / (q // 2 if XA else q)
            w = math.pi / (q // 2 if XA else q) * 1.12
            V = [(math.sin(a + u * w * f) * (r + d), y + v * h, math.cos(a + u * w * f) * (r + d)) for v, f, d in ((0, .55, -.5), (.35, 1, .35), (.7, .82, .5)) for u in (-1, 0, 1)] + [(math.sin(a) * (r + .42), y + h, math.cos(a) * (r + .42))]
            F = [[j * 3 + p, j * 3 + p + 1, j * 3 + p + 4, j * 3 + p + 3] for j in range(2) for p in range(2)] + [[6, 7, 9], [7, 8, 9]]
            with k.o(O_VOI):
                k.them(V, F, TR2 if le else TR)
                if not XA:
                    k.them(np.array(V) * (.97, 1, .97), [f[::-1] for f in F], mau(TR2) * .8)
    k.tien(TR2, [(3.6, 3.3), (4.05, 3.25), (4.1, 2.9)], n)
    b = 4.0
    khoi = [((0, b + .75, -.1), (2.0, .8, 1.5), 0), ((0, b + 1.7, -.35), (1.35, 1.2, .95), 0), ((0, b + 3.0, -.35), (1.45, 1.35, .9), 0), ((0, b + 3.95, -.38), (1.75, .7, .75), 0), ((0, b + 4.65, -.3), (.55, .6, .5), 0),
            ((0, b + 5.75, -.18), (.92, 1.15, .95), 0), ((0, b + 5.2, .12), (.62, .55, .6), 0), ((0, b + 5.85, .72), (.13, .32, .16), 0), ((0, b + 6.75, -.3), (.55, .42, .52), 0),
            ((0, b + .55, 1.1), (1.5, .42, .7), 0), ((0, b + 1.12, 1.15), (.75, .24, .45), 0)]
    for s in (1, -1):
        khoi += [((s * 1.9, b + .6, .55), (1.05, .52, .95), 0), ((s * 1.1, b + .5, 1.2), (1.1, .42, .55), s * .1), ((s * 1.62, b + 3.35, -.3), (.48, .95, .55), s * .22), ((s * 1.75, b + 2.3, -.05), (.44, .85, .5), s * -.05),
                 ((s * 1.3, b + 1.45, .6), (.65, .34, .65), 0), ((s * .95, b + 5.6, -.2), (.14, .62, .25), 0), ((s * 2.1, b + 1.35, -.1), (.45, .7, .7), 0)]
    nan_da(k, khoi, .11, .34, TR, xa_giu=.2, o=O_VOI, muot=4)
    if XA:
        return
    with k.o(O_VOI):
        for i in range(8):  # nếp áo
            q = i / 7
            k.ong(TR2, [(-1.15 + q * .5, b + 4.15 - q * .5, .28 + .1 * q), (-.2 + q * .35, b + 3.1 - q * 1.0, .58), (.95 - q * .1, b + 2.4 - q * .8, .5)], .045, 4)
        for r in range(6):  # tóc xoắn
            for i in range(20 - r * 3):
                a = (i + r % 2 * .5) * TAU / (20 - r * 3)
                e = .4 + r * .2
                p = (math.sin(a) * .9 * math.cos(e), b + 5.95 + 1.0 * math.sin(e), -.2 + math.cos(a) * .92 * math.cos(e))
                k.cau("#a9a69c", *p, .19, muc=1)
        for s in (1, -1):  # mắt khép, chân mày
            k.ong("#8f8a7c", [(s * .18, b + 5.72, .77), (s * .38, b + 5.66, .72), (s * .58, b + 5.72, .57)], [.02, .04, .02], 4)
            k.ong(TR2, [(s * .12, b + 5.98, .8), (s * .38, b + 6.08, .73), (s * .64, b + 5.98, .55)], [.03, .05, .02], 4)
        k.ong("#b59a90", [(-.24, b + 5.2, .66), (0, b + 5.17, .75), (.24, b + 5.2, .66)], [.03, .07, .03], 5)
    k.cau("#c9a24a", 0, b + 6.12, .82, .08, muc=1)
    for s in (1, -1):  # lư hương, chậu hoa
        cay_leo(k, s * 3.9, .9, 3.4, .8, .8, .4, 6, ("#5f8038", "#d8a03c", "#c0506a"))


BO = [("ha-nha-a", nha_a, .5), ("ha-nha-b", nha_b, .5), ("ha-nha-c", nha_c, .45), ("ha-chua-cau", chua_cau, .4), ("ha-hoi-quan", hoi_quan, .4), ("ha-ghe-den", ghe_den, .3), ("ha-ben-go", ben_go, .3),
      ("ms-thap-lon", thap_a, .5), ("ms-thap-nho", thap_b, .5), ("ms-thap-do", thap_do, .5), ("ms-kho-thuyen", kho_thuyen, .5), ("ms-tuong", tuong_ms, .4), ("ms-linga", linga, .45), ("ms-shiva", shiva, .5), ("ms-apsara", apsara, .45),
      ("nt-tram-huong", tram_huong, .45), ("nt-ponagar", ponagar, .5), ("nt-khach-san", khach_san, .4), ("nt-hai-dang", hai_dang, .45),
      ("mn-lau-dai-cat", lau_dai_cat, .5), ("mn-tua-bin", tua_bin, .2), ("mn-thung", cum_thung, .4), ("mn-ghe-ca", ghe_ca, .35), ("mn-nha-chai", nha_chai, .45), ("mn-leu", leu, .3), ("mn-sen", sen, .2),
      ("sd-mieng-hang", mieng_hang, .4), ("sd-cua-hang", cua_hang, .4), ("dx-tuong-phat", tuong_phat, .55)]
for ten, f, dam in BO:
    ra(ten, f, dam=dam)
ra("mn-tua-bin-canh", tua_bin_canh, xa=False, dam=0)
xuat_nhom("hoi-an-nam-trung", {"ha-ghe-den": "dia-danh"})
