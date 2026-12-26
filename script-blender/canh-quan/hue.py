"""Kinh thành Huế: Ngọ Môn, điện Thái Hoà, sân chầu, hồ Thái Dịch, Hiển Lâm Các, Cửu Đỉnh, Kỳ Đài, tường thành, cầu Trường Tiền, chùa Thiên Mụ.

Mỗi mô hình lớn là một hàm chạy hai lần: lần đầu đủ nét, lần sau (XA bật) các đồ nghề bên dưới tự rút gọn thành bản nhìn xa.
"""
from chung import *

don_canh()
XA = False
VANG, XANH, NAU = "#c4862e", "#5d7466", "#8a5236"  # hoàng lưu ly, thanh lưu ly, ngói đất nung cũ
VANG2, XANH2 = "#e0b04a", "#7f9c7a"
SON, SON2, GO = "#8f2a1e", "#5e1d17", "#5a3524"
GACH, GACH2, DA, DA2, DA3 = "#94786a", "#7a6055", "#8e9390", "#aaa79b", "#6d716f"
VOI, REU, DONG, THEP = "#cfc6b2", "#4b5236", "#5c5a3c", "#b4bcc0"
LAM, HONG, NGA = "#3f7f9a", "#b5574a", "#e4d8b8"
PHAP_LAM = (LAM, "#d9b45a", "#4f8a72", "#c9695a", "#dfd2ae")
O_NGOI, O_GACH, O_DA, O_VOI, O_GO, O_THEP = "goc.ngoi-ong", "goc.gach", "goc.da", "goc.voi", "goc.go", "goc.kim-loai"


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


def tuong(k, c, x, y0, z, w, h, d, ry=0, o=O_GACH, bat=0.0, cot_=2.0, hang=3, reu=.7, mat=(1, -1)):
    """Tường gạch cũ: hai mặt chia ô, chân bám rêu, đỉnh ố đen. `bat`: thu vào ở đỉnh."""
    if XA:
        cot_, hang = 9e9, 1
    with k.tai(x, y0, z, ry=ry), k.o(o):
        n = max(1, round(w / cot_))
        for s in mat:
            U, T = np.meshgrid(np.linspace(-w / 2, w / 2, n + 1), np.linspace(0, 1, hang + 1))
            U, T = U.ravel(), T.ravel()
            V = np.stack([U * s, T * h, s * (d / 2 - bat * T)], 1)
            vet = rng.uniform(0, 1, len(U))
            C = tron(c, REU, np.clip((.5 - T) * 1.5, 0, 1) * vet * reu * 1.15)
            C = C * (1 - .5 * np.clip(T * 2 - .9, 0, 1) * rng.uniform(.1, 1, len(U)))[:, None] * rng.uniform(.8, 1.12, (len(U), 1))
            k.them(V, [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in range(hang) for i in range(n)], C)
        a, b = d / 2, d / 2 - bat
        k.them([(-w / 2, h, b), (w / 2, h, b), (w / 2, h, -b), (-w / 2, h, -b)], [[0, 1, 2, 3]], c)
        for s in (1, -1):
            k.them([(s * w / 2, 0, s * a), (s * w / 2, 0, -s * a), (s * w / 2, h, -s * b), (s * w / 2, h, s * b)], [[0, 1, 2, 3]], mau(c) * .9)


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


def rong(k, x, y, z, L, s, c=XANH2, c2=VANG2, to=1.0, ry=0):
    """Rồng uốn dọc bờ nóc: đầu ở x, đuôi về phía -s; s = +1 nhìn sang phải."""
    if XA:
        return
    with k.tai(x, y, z, ry=ry):
        t = np.linspace(0, 1, 11)
        P = np.stack([-s * t * L, .28 * to + .24 * to * np.sin(t * 11 + 1.2) * (1 - t * .3), 0 * t], 1)
        k.ong(c, P, np.interp(t, [0, .15, .6, 1], [.15, .17, .14, .03]) * to, 5, c2=c2)
        for i in range(1, 9):  # vây lưng
            a, b = P[i], P[i + 1]
            m = (a + b) / 2 + (0, .42 * to, 0)
            hai_mat(k, [a, b, m], c2)
        h = P[0] + (s * .12 * to, .16 * to, 0)
        k.cau(c, *h, .24 * to, .19 * to, .17 * to, muc=1)
        hop_nhe(k, c2, h[0] + s * .26 * to, h[1] - .02, 0, .26 * to, .1 * to, .2 * to, rz=s * .3, day=True)
        hop_nhe(k, HONG, h[0] + s * .22 * to, h[1] - .14 * to, 0, .22 * to, .06 * to, .16 * to, rz=-s * .3, day=True)
        for q in (1, -1):
            k.ong(c2, [h + (0, .12 * to, q * .08 * to), h + (-s * .2 * to, .36 * to, q * .13 * to), h + (-s * .44 * to, .42 * to, q * .16 * to)], [.045 * to, .035 * to, .01], 4)
            hop_nhe(k, c, -s * L * .25, .06 * to, q * .16 * to, .12, .3 * to, .1)
        for i in range(4):  # bờm lửa
            a = 1.3 + i * .55
            hai_mat(k, [h, h + (-s * math.sin(a) * .2 * to, math.cos(a) * .2 * to, .1 * to), h + (-s * math.sin(a + .3) * .5 * to, math.cos(a + .3) * .5 * to, 0)], c2)


def bo_noc(k, x, y, z, L, h=.42, c=NGA, ngang=True, chau=True, to=1.0, giua="nhat", o_mau=True):
    """Bờ nóc đắp nổi có ô pháp lam, hai rồng chầu mặt nhật (hoặc bầu rượu) ở giữa."""
    with k.tai(x, y, z, ry=0 if ngang else math.pi / 2):
        hop(k, c, 0, -.12, 0, L, h + .12, .34, o=O_VOI)
        chi(k, mau(c) * .7, 0, h, 0, L + .15, .1, .46)
        if XA:
            return
        n = max(2, int(L / 1.5))
        if o_mau:
            for i in range(n):
                for s in (1, -1):
                    tam(k, PHAP_LAM[(i * 2 + 1) % 5], -L / 2 + (i + .5) * L / n, h * .5, s * .176, L / n * .74, h * .55, ry=0 if s > 0 else math.pi)
        for s in (1, -1):  # đầu nóc cuốn
            k.ong(XANH2, [(s * (L / 2 - .3), h, 0), (s * (L / 2 + .1), h + .15, 0), (s * (L / 2 + .3), h + .6 * to, 0), (s * (L / 2 + .02), h + .95 * to, 0)], [.2, .19, .13, .03], 5)
        if chau:
            l = min(L * .3, 4.2 * to)
            for s in (1, -1):
                rong(k, s * .95 * to, h + .05, 0, l, -s, to=to)
        if giua == "nhat":
            with k.tai(0, h + .62 * to, 0, rx=math.pi / 2):
                k.tien("#c8442c", [(-.07, .36 * to), (.07, .36 * to)], 12)
                for i in range(8):
                    a = i * TAU / 8
                    hai_mat(k, [(math.sin(a - .2) * .34 * to, 0, math.cos(a - .2) * .34 * to), (math.sin(a + .2) * .34 * to, 0, math.cos(a + .2) * .34 * to), (math.sin(a) * .66 * to, 0, math.cos(a) * .66 * to)], VANG2)
        elif giua == "bau":
            k.tien(VANG2, [(h, .12), (h + .1, .3 * to), (h + .4 * to, .34 * to), (h + .62 * to, .12), (h + .85 * to, .22 * to), (h + 1.05 * to, .16 * to), (h + 1.4 * to, .02)], 8, dau=False)


def lan_can(k, p, q, y, h=.9, buoc=2.6, c=DA2, xanh=True):
    """Lan can gạch hoa tráng men giữa hai điểm (x, z)."""
    p, q = np.array(p, float), np.array(q, float)
    L = np.linalg.norm(q - p)
    ry = -math.atan2(q[1] - p[1], q[0] - p[0])
    with k.tai((p[0] + q[0]) / 2, y, (p[1] + q[1]) / 2, ry=ry):
        if XA:
            hop(k, tron(c, XANH, .35), 0, 0, 0, L, h * .9, .16)
            return
        n = max(1, round(L / buoc))
        hop(k, c, 0, h - .13, 0, L, .13, .26, o=O_VOI)
        hop(k, c, 0, 0, 0, L, .16, .24, o=O_VOI)
        for i in range(n):
            u = -L / 2 + (i + .5) * L / n
            for s in (1, -1):
                tam(k, ("#5f8a68" if i % 2 else "#c39a44") if xanh else "#b07048", u, h * .5, s * .06, L / n, h * .62, ry=0 if s > 0 else math.pi)
        for i in range(n + 1):
            hop(k, c, -L / 2 + i * L / n, 0, 0, .24, h + .1, .3, o=O_VOI)


def dai(k, x, y0, z, w, d, h, n=None):
    """Dải cổ diêm: ô hộc pháp lam quanh hộp w x d."""
    hop(k, SON2, x, y0, z, w, h, d)
    if XA:
        return
    for m in range(4):
        L, xa = (w, d / 2) if m % 2 == 0 else (d, w / 2)
        q, ry = max(2, round(L / 1.7)), m * math.pi / 2
        for i in range(q):
            u = -L / 2 + (i + .5) * L / q
            tam(k, PHAP_LAM[(i * 3 + m) % 5], x + u * math.cos(ry) + (xa + .03) * math.sin(ry), y0 + h * .52, z - u * math.sin(ry) + (xa + .03) * math.cos(ry), L / q * .8, h * .58, ry=ry)


def cua_van(k, x, y0, z, w, d, h, o_=1.7, den=.45, mat=(0, 1, 2, 3)):
    """Vách ván sơn: khung đứng, cửa lá sách, vài ô sáng đèn về đêm."""
    hop(k, "#7d2f22", x, y0, z, w, h, d, o=O_GO)
    if XA:
        return
    for m in mat:
        L, xa = (w, d / 2) if m % 2 == 0 else (d, w / 2)
        q, ry = max(1, round(L / o_)), m * math.pi / 2
        for i in range(q):
            u = -L / 2 + (i + .5) * L / q

            def tai(yy, ho, ww, hh, c, o):
                with k.o(o):
                    tam(k, c, x + u * math.cos(ry) + (xa + ho) * math.sin(ry), yy, z - u * math.sin(ry) + (xa + ho) * math.cos(ry), ww, hh, ry=ry)
            tai(y0 + h * .3, .03, L / q * .84, h * .48, "#7a3323", O_GO)
            if rng.random() < den:
                tai(y0 + h * .74, .03, L / q * .8, h * .3, "#c99a55", "sang")
            else:
                tai(y0 + h * .74, .03, L / q * .8, h * .3, "#3f5f50", O_GO)


def bac(k, x, y1, z, w, n, ry=0, sau=.36, c=DA2):
    """Bậc thềm từ y1 xuống 0, đi ra phía +z từ z."""
    with k.tai(x, 0, z, ry=ry):
        if XA:
            hop(k, c, 0, 0, n * sau / 2, w, y1 * .6, n * sau, o=O_DA)
            return
        for i in range(n):
            hop(k, c, 0, 0, (i + .5) * sau, w, y1 * (n - i) / n, sau, o=O_DA, lech=.07)


def rong_bac(k, x, y1, z, L, to=1.0):
    """Rồng đá nằm dọc bậc thềm, đầu ở chân bậc (+z)."""
    if XA:
        hop(k, DA3, x, 0, z + L / 2, .4, y1 * .7, L)
        return
    t = np.linspace(0, 1, 9)
    P = np.stack([0 * t + x, y1 * (1 - t) + .25 + .16 * np.sin(t * 12), z + t * L], 1)
    k.ong(DA2, P, np.interp(t, [0, .3, 1], [.08, .2, .24]) * to, 6)
    k.cau(DA2, x, .42, z + L + .15, .26 * to, .26 * to, .34 * to, muc=1)
    for q in (1, -1):
        k.ong(DA2, [(x + q * .12, .6, z + L + .1), (x + q * .2, .85, z + L - .2)], [.06, .02], 4)
    hop(k, DA3, x, 0, z + L * .5, .46, .12, L, o=O_DA)


def chau(k, x, y, z, s=1.0, cao=1.2):
    """Chậu sành trên đôn, cây thế."""
    if XA:
        return
    with k.tai(x, y, z, s=s):
        k.tien(DA, [(0, .3), (.42, .24), (.45, .34)], 6)
        k.tien("#3f6e86", [(.45, .24), (.75, .44), (.86, .46), (.8, .36)], 8)
        k.ong(GO, [(0, .8, 0), (.12, .8 + cao * .35, .05), (-.08, .8 + cao * .7, 0)], [.07, .05, .03], 5)
        for a, b, c, r in ((.1, .45, .1, .3), (-.2, .75, -.05, .34), (.12, 1.0, 0, .26)):
            with k.o("goc.co"):
                k.cau("#48662f", a, .8 + cao * b, c, r, r * .6, r, muc=1, lech=.15)


def den_da(k, x, y, z):
    if XA:
        return
    hop(k, DA2, x, y, z, .5, .2, .5, o=O_DA)
    hop(k, DA2, x, y + .2, z, .2, .9, .2, o=O_DA)
    with k.o("sang"):
        hop_nhe(k, "#e8b464", x, y + 1.3, z, .36, .4, .36)
    k.tien(DA, [(y + 1.5, .42), (y + 1.62, .3), (y + 1.85, .05)], 4, tam=(x, z))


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


# ---------- Ngọ Môn: nền chữ U rộng 44,6 m, gốc ở giữa thân, cánh vươn ra +z ----------
def ngo_mon(k):
    H = 5.6
    # chân kè đá cắm xuống hào
    for x, w, z, d in ((0, 45, .3, 11), (-18, 9.4, 9.2, 7.8), (18, 9.4, 9.2, 7.8), (-9, 10, 8.9, 7.8), (9, 10, 8.9, 7.8)):
        hop(k, DA3, x, -6, z, w, 6.12 if z > 1 else 5.9, d, o="goc.vach-da")
    # thân giữa đá xanh, ba lối vuông
    da = dict(o=O_DA, cot_=1.6, hang=4, reu=.35)
    for s in (1, -1):
        tuong(k, DA, s * 4.9, 0, 0, 3.2, H, 10, **da)
        tuong(k, DA, s * 11.4, 0, 0, 4.2, H, 10, **da)
        hop(k, DA, s * 7.9, 3.8, 0, 2.8, H - 3.8, 10, o=O_DA, day=True)
        chi(k, DA2, s * 7.9, 3.8, 5.03, 3.3, .3, .12, o=O_DA)
        chi(k, DA2, s * 7.9, 3.8, -5.03, 3.3, .3, .12, o=O_DA)
        for z in (3.6, -3.6):  # cánh cửa mở áp tường
            for q in (1, -1):
                chi(k, SON, s * 7.9 + q * 1.34, .1, z, .1, 3.6, 1.3, o=O_GO)
        for q in (1, -1):
            chi(k, SON, s * 3.24, .1, q * 3, .1, 4.4, 2.9, o=O_GO)
    hop(k, DA, 0, 4.7, 0, 6.6, H - 4.7, 10, o=O_DA, day=True)
    for q in (1, -1):
        chi(k, DA2, 0, 4.7, q * 5.03, 7.4, .34, .14, o=O_DA)
        chi(k, VANG2, 0, 4.98, q * 5.08, 3.4, .5, .1)
        chi(k, "#2f5f7a", 0, 5.05, q * 5.12, 3.0, .36, .1)
    # hai cánh gạch, mỗi cánh một lối vòm gấp khúc
    ga = dict(cot_=1.5, hang=4, reu=.8)
    for s in (1, -1):
        tuong(k, GACH, s * 20.55, 0, 3.85, 17.7, H, 3.5, ry=math.pi / 2, **ga)
        tuong(k, GACH, s * 14.85, 0, .3, 10.6, H, 2.7, ry=math.pi / 2, **ga)
        tuong(k, GACH, s * 17.9, 0, 10.45, 8.8, H, 4.5, **ga)
        hop(k, GACH, s * 17.5, 3.5, 1.9, 2.8, H - 3.5, 12.7, o=O_GACH, day=True)
        hop(k, GACH, s * 16.1, 3.5, 6.9, 5.2, H - 3.5, 2.6, o=O_GACH, day=True)
        hop(k, DA3, s * 17.9, -.02, 3.85, 8.7, .1, 17.6, o="goc.san-da")
        vach_cong(k, GACH, s * 17.5, 0, -4.8, 2.7, 4.0, 2.4, 3.5, .5, vien=DA2)
        vach_cong(k, GACH, s * 13.8, 0, 6.9, 2.7, 4.0, 2.4, 3.5, .5, ry=math.pi / 2, vien=DA2)
        if not XA:  # huy hiệu tròn trên mặt cánh
            for x, z, ry in ((s * 17.9, 12.72, 0), (s * 22.32, 4, s * math.pi / 2)):
                with k.tai(x, 2.9, z, ry=ry):
                    with k.tai(rx=math.pi / 2):
                        k.tien(DA2, [(0, .62), (.07, .6)], 14)
                        k.tien("#5f8a68", [(.07, .42), (.1, .4)], 12)
        lan_can(k, (s * 6.8, 12.5), (s * 13.4, 12.5), .12)
        hop(k, DA3, s * 7.9, -.04, 0, 2.8, .12, 10.4, o="goc.san-da")
        hop(k, DA3, s * 17.5, -.04, -3, 2.6, .12, 5, o="goc.san-da")
    # gờ chân, gờ đỉnh
    vien = [(0, 5.03, 27, 0), (0, -5.03, 44.8, 0), (-22.33, 3.85, 17.8, 1), (22.33, 3.85, 17.8, 1), (-13.47, 9, 7.6, 1), (13.47, 9, 7.6, 1), (-17.9, 12.73, 9, 0), (17.9, 12.73, 9, 0)]
    for x, z, L, dung in vien:
        w, d = (.22, L) if dung else (L, .22)
        hop(k, DA2, x, H - .42, z, w + .1, .42, d + .1, o=O_VOI)
        chi(k, "#a87a3a", x, H - .62, z, w, .16, d)
    hop(k, "#a9765c", 0, H - .02, 0, 44.6, .14, 10, o="goc.gach-san")
    for s in (1, -1):
        hop(k, "#a9765c", s * 17.9, H - .02, 8.8, 8.8, .14, 7.8, o="goc.gach-san")
    y = H + .1
    for s in (1, -1):
        lan_can(k, (s * 13.6, 4.85), (0, 4.85), y)
        lan_can(k, (s * 13.65, 4.85), (s * 13.65, 12.5), y)
        lan_can(k, (s * 13.65, 12.5), (s * 22.15, 12.5), y)
        lan_can(k, (s * 22.15, 12.5), (s * 22.15, -4.85), y)
        lan_can(k, (0, -4.85), (s * 22.15, -4.85), y)
    # Lầu Ngũ Phụng: tầng dưới
    for x in np.linspace(-20.8, 20.8, 15):
        cot(k, SON, x, y, -3.5, 3.3, .17)
    for x in np.linspace(-11.9, 11.9, 9):
        cot(k, SON, x, y, 3.5, 3.3, .17)
    for s in (1, -1):
        for z in (3.5, 6.1, 8.7, 11.3):
            cot(k, SON, s * 14.8, y, z, 3.3, .17)
        for z in (-.6, 2.4, 5.4, 8.4, 11.3):
            cot(k, SON, s * 20.8, y, z, 3.3, .17)
        cot(k, SON, s * 17.8, y, 11.3, 3.3, .17)
        cua_van(k, s * 17.8, y, 4, 3.6, 11.6, 3.4)
    cua_van(k, 0, y, 0, 33, 3.8, 3.4)
    mai(k, VANG, 0, 8.9, 0, 30, 9.6, 26, 4.6, 1.5, up=0, cuon=0, bo=NGA, nt=2, song=.68)
    for s in (1, -1):
        mai(k, XANH, s * 17.8, 8.86, 3.9, 8.8, 17.6, 4.6, 13.4, 1.6, up=.55, bo=NGA, nt=3, song=.68)
    # tầng trên: chín bộ mái
    dai(k, 0, 10.2, 0, 26, 4.4, .5)
    cua_van(k, 0, 10.6, 0, 12.6, 4.2, 2.6)
    for x in np.linspace(-6.4, 6.4, 6):
        cot(k, SON, x, 10.4, 2.4, 2.6, .13, tang=False)
    y2 = mai(k, VANG, 0, 13.0, 0, 15.2, 6.8, 10.6, .3, 2.1, up=.55, bo=NGA, song=.6)
    bo_noc(k, 0, y2, 0, 10.8, to=1.05)
    for s in (1, -1):
        cua_van(k, s * 9.6, 10.6, 0, 6.4, 3.8, 1.5)
        t = mai(k, XANH, s * 9.7, 12.0, 0, 8.4, 6.2, 5.2, .3, 1.7, up=.4, bo=NGA, song=.68)
        bo_noc(k, s * 9.7, t, 0, 5.3, to=.7, giua="")
        cua_van(k, s * 17.8, 10.4, -.3, 4.4, 4.4, 1.7)
        t = mai(k, XANH, s * 17.8, 11.95, -.3, 7, 6.6, .3, 3, 1.8, up=.5, bo=NGA, song=.68)
        bo_noc(k, s * 17.8, t, -.3, 3.1, ngang=False, to=.7, giua="bau", chau=False)
        cua_van(k, s * 17.8, 10.4, 4.3, 3.8, 4.4, 1.3)
        t = mai(k, XANH, s * 17.8, 11.6, 4.2, 6, 5.2, .3, 3.4, 1.5, up=.2, bo=NGA, cuon=.4, song=.68)
        bo_noc(k, s * 17.8, t, 4.2, 3.4, ngang=False, to=.5, giua="", chau=False)
        cua_van(k, s * 17.8, 10.4, 9, 4.6, 4.6, 2.6)
        for x in (-2.7, 2.7):
            for z in (6.4, 11.6):
                cot(k, SON, s * 17.8 + x, 10.2, z, 2.7, .12, tang=False)
        t = mai(k, XANH, s * 17.8, 12.9, 9, 7.4, 7.4, 3.2, .3, 2.1, up=.75, bo=NGA, song=.6)
        bo_noc(k, s * 17.8, t, 9, 3.4, to=.8, giua="bau")
        if not XA:
            with k.o("sang"):
                for x in (15.2, 20.4):
                    k.cau("#c8402c", s * x, 8.0, 11.9, .26, .34, .26, 1)
                for x in (3.4, 8):
                    k.cau("#c8402c", s * x, 8.0, 4.2, .26, .34, .26, 1)


# ---------- Điện Thái Hoà: nền 38 x 25 m, mặt tiền +z ----------
def thai_hoa(k):
    N = 1.3
    hop(k, DA2, 0, 0, 0, 38, N - .1, 25, o=O_DA)
    hop(k, "#a8674a", 0, N - .1, 0, 38.3, .1, 25.3, o="goc.gach-san")
    chi(k, DA3, 0, .0, 0, 38.4, .22, 25.4, o=O_DA)
    bac(k, 0, N, 12.6, 10.4, 7)
    for x in (-5.2, -1.9, 1.9, 5.2):
        rong_bac(k, x, N, 12.6, 2.6)
    for s in (1, -1):
        lan_can(k, (s * 5.5, 12.4), (s * 18.8, 12.4), N, h=.8)
        lan_can(k, (s * 18.8, 12.4), (s * 18.8, -12.4), N, h=.8)
        lan_can(k, (0, -12.4), (s * 18.8, -12.4), N, h=.8)
        bac(k, s * 19.1, N, 0, 3, 5, ry=s * math.pi / 2)
    X = [-16.4, -13.2, -9.8, -6.3, -2.6, 2.6, 6.3, 9.8, 13.2, 16.4]
    for x in X:
        for z in (10.2, 6.4, 1.6, -2.6, -6.6, -10.2):
            if XA and z != 10.2:
                continue
            c = "#a3271c" if z < 9 else SON
            cot(k, c, x, N, z, 4.9 if z > 7 or z < -9 else 7.0, .25)
            if (z == 10.2 or abs(x) < 3 and z != 6.4 and z > -7) and not XA:  # rồng thếp vàng quấn cột
                k.ong(VANG2, [(x + math.cos(a) * .27, N + 1 + a * .34, z + math.sin(a) * .27) for a in np.linspace(0, 9.4, 22)], [.03] + [.075] * 19 + [.11, .05], 4)
    # vách sau, vách hồi, cửa bức bàn
    hop(k, "#7a231a", 0, N, -10.2, 33, 4.9, .3, o=O_GO)
    for s in (1, -1):
        hop(k, "#7a231a", s * 16.5, N, -1.9, .3, 4.9, 16.6, o=O_GO)
        for i in range(3):
            x = s * (8.05 + i * 3.45)
            hop(k, SON, x, N, 6.4, 3.0, 4.6, .12, o=O_GO)
            for q in range(4 if not XA else 0):
                for z, r in ((.08, 0), (-.08, math.pi)):
                    u = x - 1.14 + q * .76
                    tam(k, "#a8742c", u, N + .75, 6.4 + z, .56, .8, ry=r)
                    with k.o("sang"):
                        tam(k, "#d8aa62", u, N + 2.6, 6.4 + z, .56, 2.4, ry=r)
    for z in (10.2, 6.4, -10.2):  # xà và ô thơ
        hop(k, SON, 0, N + 4.3, z, 33.4, .5, .3, day=True)
        for i in range(0 if XA else 9):
            for q in (1, -1):
                tam(k, PHAP_LAM[i % 5], (X[i] + X[i + 1]) / 2, N + 4.55, z + q * .17, (X[i + 1] - X[i]) * .7, .3, ry=0 if q > 0 else math.pi)
    hop(k, SON2, 0, 6.1, 0, 33.6, .16, 20.8, day=True, o=O_GO)
    # ngai vàng, bửu tán
    if not XA:
        for i, (w, d) in enumerate(((5.0, 4.2), (4.2, 3.4), (3.4, 2.6))):
            hop(k, "#9a5a24" if i % 2 else "#8a2a1c", 0, N + i * .25, -4.7, w, .25, d)
        hop(k, VANG2, 0, N + .75, -4.9, 1.6, .75, 1.1)
        hop(k, "#b5402c", 0, N + 1.5, -4.8, 1.3, .1, .9)
        hop(k, VANG2, 0, N + 1.5, -5.4, 1.7, 1.5, .16)
        k.cau(VANG2, 0, N + 3.1, -5.4, .3, muc=1)
        for s in (1, -1):
            hop(k, VANG2, s * .78, N + 1.5, -4.85, .14, .4, 1.0)
            for z in (-3.3, -6.2):
                k.tien(VANG2, [(N, .1), (N + 4.4, .09)], 6, dau=False, tam=(s * 2, z))
            rong(k, s * .5, N + 4.65, -3.2, 1.6, -s, c=VANG2, to=.7)
        hop(k, VANG2, 0, N + 4.3, -4.75, 4.6, .35, 3.4, day=True)
        hop(k, "#a3271c", 0, N + 4.0, -4.75, 4.4, .3, 3.2, day=True)
    # mái dưới, cổ diêm, hai nếp mái trên nối nhau
    y = mai(k, VANG, 0, 6.0, 0, 37.4, 24.6, 30.4, 16.4, 2.2, up=.8, bo=NGA, cuon=1.0, song=.5, diem="#d8a03c")
    dai(k, 0, y - .15, 0, 30.2, 16.2, 1.25)
    y1 = mai(k, VANG, 0, y + 1.0, 4.4, 33, 9.8, 26, .3, 2.7, up=.8, bo=NGA, cuon=1.0, song=.5, diem="#d8a03c")
    y2 = mai(k, VANG, 0, y + 1.0, -4.2, 33, 11, 26, .3, 3.5, up=.8, bo=NGA, cuon=1.0, song=.5, diem="#d8a03c")
    bo_noc(k, 0, y1, 4.4, 26.2, h=.6, to=1.25)
    bo_noc(k, 0, y2, -4.2, 26.2, h=.6, to=1.25, giua="bau")
    for s in (1, -1):  # rồng nằm trên bờ quyết
        for z, q in ((8.0, 1), (-8.0, -1)):
            rong(k, s * 15.6, y - .55, z + q * 1.2, 2.4, s, to=.8, ry=-s * q * .75)


# ---------- Sân Đại Triều: gốc ở mép thềm trước điện, trải về +z 25 m ----------
def san(k):
    hop(k, DA, 0, 0, 4.2, 38, .28, 8.4, o="goc.san-da", lech=0)
    hop(k, "#a27a62", 0, 0, 16.9, 38, .05, 17, o="goc.gach-san", lech=0)
    hop(k, DA, 0, 0, 12.8, 5.6, .32 - .25, 25.2, o="goc.san-da", lech=0)
    hop(k, DA2, 0, 0, 8.5, 38.2, .3, .34, o=O_DA)
    chi(k, DA2, 0, 0, 8.85, 38.2, .15, .4, o=O_DA)
    for s in (1, -1):
        hop(k, DA2, s * 19, 0, 12.7, .3, .12, 25.4, o=O_DA)
        for i in range(18):  # bia phẩm sơn hai hàng, cửu phẩm chánh tòng
            z = .8 + i * 1.32
            if 7.6 < z < 9.2:
                continue
            y = .28 if z < 8.4 else .05
            x = s * (6.2 if i % 2 else 8.0)
            hop(k, DA3, x, y, z, .62, .14, .4, o=O_DA)
            hop(k, DA2, x, y + .14, z, .46, .95, .16, o=O_DA, tren=(.86, 1))
            if not XA:
                with k.tai(x, y + 1.08, z, rx=math.pi / 2):
                    k.tien(DA2, [(-.08, .2), (.08, .2)], 8)
        with k.tai(s * 13.4, .28, 4.6):  # vạc đồng trên đôn đá
            hop(k, DA3, 0, 0, 0, 2.4, .5, 2.4, o=O_DA)
            with k.o(O_THEP):
                k.tien(DONG, [(.5, .5), (.62, .85), (1.1, 1.12), (1.75, 1.14), (1.95, 1.05), (2.0, 1.25), (2.1, 1.25), (2.1, 1.05), (1.7, .98)], 6 if XA else 16, dau=False)
                if not XA:
                    k.tien("#2a2c22", [(1.72, 1.0), (1.73, 0)], 16, dau=False)
                    for a in range(4):
                        t = a * TAU / 4 + .78
                        k.vanh(DONG, math.sin(t) * 1.12, 2.3, math.cos(t) * 1.12, .24, .05, rx=math.pi / 2, ry=t, canh=10, ngang=4)
                    k.vanh("#77724a", 0, 1.4, 0, 1.15, .05, canh=16, ngang=4)
        for z in (1.2, 11.6, 15.8, 20.2, 24.4):
            chau(k, s * 17.7, .28 if z < 8 else .05, z, s=1.15)
        for z in (7.2, 13.7, 18, 22.4):
            den_da(k, s * 17.7, .28 if z < 8 else .05, z)
        if not XA:  # kỳ lân chầu hai bên sân
            with k.tai(s * 11, .05, 22.6):
                hop(k, DA3, 0, 0, 0, 1.3, .7, 1.9, o=O_DA)
                with k.o(O_THEP):
                    D1, D2 = "#8f7a3c", "#b79a50"
                    k.cau(D1, 0, 1.3, -.3, .38, .48, .62, muc=2, xoay_=(-.35, 0, 0))
                    k.cau(D1, 0, 2.0, .42, .33, .32, .34, muc=2)
                    hop(k, D1, 0, 1.78, .8, .4, .3, .36, tren=(.8, .7))
                    hop(k, "#5a2a1c", 0, 1.74, .84, .34, .07, .34)
                    k.cau(D2, 0, 2.12, .92, .1, .08, .08, muc=1)
                    k.ong(D2, [(0, 2.3, .4), (0, 2.55, .25), (0, 2.7, 0)], [.1, .07, .02], 5)
                    k.ong(D1, [(0, 1.2, -.85), (0, 1.8, -1.15), (0, 2.35, -.85)], [.1, .17, .03], 6)
                    for q in (1, -1):
                        k.ong(D1, [(q * .24, 1.6, .25), (q * .27, 1.1, .5), (q * .27, .78, .52)], [.16, .11, .13], 6)
                        k.cau(D1, q * .34, .98, -.45, .17, .3, .36, muc=1)
                        k.cau("#2a2418", q * .17, 2.1, .7, .06, muc=1)
                        hai_mat(k, [(q * .26, 2.2, .3), (q * .5, 2.45, .15), (q * .32, 2.0, .12)], D2)
                        for m in range(4):  # bờm xoắn
                            k.cau(D2, q * (.22 + .06 * (m % 2)), 2.2 - m * .24, .08 - m * .06, .13, .15, .13, muc=1)


# ---------- Hồ Thái Dịch, cầu Trung Đạo, hai nghi môn đồng ----------
def ho(k):
    for s in (1, -1):
        x = s * 20.9
        with k.o("goc.kinh"):
            k.them([(x - 15.2, .34, 3.3), (x + 15.2, .34, 3.3), (x + 15.2, .34, -3.3), (x - 15.2, .34, -3.3)], [[0, 1, 2, 3]], "#24382c")
        for z in (3.5, -3.5):
            hop(k, DA2, x, 0, z, 31, .62, .5, o=O_DA)
        for q in (1, -1):
            hop(k, DA2, x + q * 15.4, 0, 0, .5, .62, 7, o=O_DA)
        if not XA:  # sen súng
            for i in range(46):
                r = rng.uniform(.28, .55)
                u, v = x + rng.uniform(-14.6, 14.6), rng.uniform(-2.8, 2.8)
                a = np.linspace(0, TAU, 8)[:-1]
                k.them([(u, .38, v)] + [(u + math.sin(t) * r, .4, v + math.cos(t) * r) for t in a], [[0, j + 1, (j + 1) % 7 + 1] for j in range(7)], ("#4f7a3c", "#5f8a44", "#6a7f3a")[i % 3])
                if i % 5 == 0:
                    k.tien("#d98aa0", [(.45, .06), (.62, .2), (.8, .12), (.86, .02)], 6, tam=(u, v), dau=False)
    hop(k, DA, 0, 0, 0, 10.4, .26, 9.4, o="goc.san-da", lech=0)
    for s in (1, -1):
        lan_can(k, (s * 5.0, -3.8), (s * 5.0, 3.8), .26, h=.85, buoc=1.9, xanh=False)
        for z in (4.5, -4.5):  # nghi môn
            pass
    for z in (4.3, -4.3):
        for x, h in ((-4.7, 4.4), (-3.3, 5.6), (3.3, 5.6), (4.7, 4.4)):
            hop(k, DA2, x, .2, z, .62, .4, .62, o=O_DA)
            with k.o(O_THEP):
                k.tien(DONG, [(.6, .2), (h, .17)], 4 if XA else 9, dau=False, tam=(x, z))
                if not XA:
                    k.ong("#8b7f4a", [(x + math.cos(a) * .2, .8 + a * (h - 1.4) / 19, z + math.sin(a) * .2) for a in np.linspace(0, 19, 27)], .05, 4)
            if not XA:  # búp sen đỉnh cột
                k.tien(HONG, [(h, .1), (h + .18, .26), (h + .4, .2), (h + .62, .02)], 8, dau=False, tam=(x, z))
        for x, w, y, h in ((0, 6.6, 4.5, .85), (4.0, 1.4, 3.5, .7), (-4.0, 1.4, 3.5, .7)):
            for yy in (y, y + h):
                hop(k, "#7d7448", x, yy, z, w, .13, .16, o=O_THEP, day=True)
            hop(k, "#2f5f86", x, y + .13, z, w, h - .13, .06)
            n = max(1, round(w / 1.1))
            for i in range(0 if XA else n):
                for q in (1, -1):
                    tam(k, PHAP_LAM[(1, 4, 3, 1, 4, 1)[i % 6]], x - w / 2 + (i + .5) * w / n, y + h * .56, z + q * .04, w / n * .72, h * .5, ry=0 if q > 0 else math.pi)
        if not XA:
            with k.tai(0, 5.95, z, rx=math.pi / 2):
                k.tien("#c8442c", [(-.05, .3), (.05, .3)], 12)
                for i in range(9):
                    a = i * TAU / 9
                    hai_mat(k, [(math.sin(a - .2) * .3, 0, math.cos(a - .2) * .3), (math.sin(a + .2) * .3, 0, math.cos(a + .2) * .3), (math.sin(a) * .62, 0, math.cos(a) * .62)], VANG2)


# ---------- Hiển Lâm Các ----------
def hien_lam(k):
    N = 1.0
    hop(k, DA2, 0, 0, 0, 18, N, 10.8, o=O_DA)
    hop(k, "#a8674a", 0, N - .02, 0, 18.2, .08, 11, o="goc.gach-san")
    for x in (-5.4, 0, 5.4):
        bac(k, x, N, 5.45, 3.4, 5, sau=.3)
    for s in (1, -1):
        lan_can(k, (s * 7.4, 5.2), (s * 8.8, 5.2), N, h=.7, buoc=1.4)
        lan_can(k, (s * 1.9, 5.2), (s * 3.5, 5.2), N, h=.7, buoc=1.6)
        lan_can(k, (s * 8.8, 5.2), (s * 8.8, -5.2), N, h=.7)
    tang = ((14.6, 7.4, 4.3, 1.9, 0), (11.4, 5.2, 3.4, 1.6, 1), (5.2, 3.8, 3.0, 2.0, 2))
    y = N
    for w, d, h, hm, i in tang:
        n = (6, 6, 4)[i]
        cua_van(k, 0, y, -.3, w - 2.6, d - 2.4, h + .3, o_=1.6)
        for x in np.linspace(-w / 2, w / 2, n):
            for z in (d / 2, -d / 2):
                cot(k, "#6b3a22", x, y, z, h, .17, tang=i == 0)
        if i:
            hop(k, GO, 0, y - .1, 0, w + .7, .16, d + .7, o=O_GO)
            for z in (d / 2 + .15, -d / 2 - .15):
                hop(k, SON, 0, y + .65, z, w + .4, .1, .1)
                for q in range(0 if XA else int(w / .55)):
                    hop(k, SON, -w / 2 + (q + .5) * w / int(w / .55), y + .05, z, .07, .62, .07)
        hop(k, "#7a4526", 0, y + h - .45, 0, w + .2, .42, d + .2, day=True, o=O_GO)
        if i < 2:
            nw, nd = tang[i + 1][0], tang[i + 1][1]
            y = mai(k, VANG, 0, y + h, 0, w + 3.0, d + 3.0, nw + .6, nd + .6, hm, up=.55, bo=NGA, cuon=.7, song=.5, nt=3) + .05
        else:
            t = mai(k, VANG, 0, y + h, 0, w + 3, d + 3.2, 3.4, .3, hm, up=.6, bo=NGA, cuon=.8, song=.45)
            bo_noc(k, 0, t, 0, 3.8, to=.8, giua="bau")


def cuu_dinh(k):  # chín đỉnh dàn hàng theo x, mặt trước +z, đỉnh giữa nhô ra
    hop(k, DA, 0, 0, 0, 36.5, .1, 3.2, o="goc.san-da", lech=0)
    for i in range(9):
        x, z, s = (i - 4) * 4.1, .95 if i == 4 else -.35, 1.12 if i == 4 else .94 + .03 * ((i * 5) % 3)
        with k.tai(x, .1, z, s=s):
            hop(k, DA2, 0, 0, 0, 1.9, .3, 1.9, o=O_DA)
            with k.o(O_THEP):
                if XA:
                    k.tien(DONG, [(.7, .6), (1.7, .8), (1.9, .85)], 6)
                    continue
                k.tien(DONG, [(.82, .1), (.86, .45), (1.05, .7), (1.45, .8), (1.75, .72), (1.86, .66), (1.9, .84), (2.0, .84), (2.0, .7), (1.75, .62)], 14, dau=False)
                k.tien("#2a2a20", [(1.8, .64), (1.8, 0)], 14, dau=False)
                k.vanh("#86794a", 0, 1.45, 0, .8, .04, canh=14, ngang=4)
                k.vanh("#86794a", 0, 1.12, 0, .73, .03, canh=14, ngang=4)
                for a in range(3):
                    t = a * TAU / 3
                    k.ong(DONG, [(math.sin(t) * .5, 1.0, math.cos(t) * .5), (math.sin(t) * .62, .7, math.cos(t) * .62), (math.sin(t) * .55, .3, math.cos(t) * .55)], [.19, .13, .16], 6)
                for q in (1, -1):
                    hop(k, DONG, q * .77, 1.98, .24, .12, .5, .1)
                    hop(k, DONG, q * .77, 1.98, -.24, .12, .5, .1)
                    hop(k, DONG, q * .77, 2.4, 0, .13, .14, .58, day=True)


# ---------- Kỳ Đài: ba tầng, cột cờ 37 m ----------
def ky_dai(k):
    y = -1
    for w, d, h in ((28, 23, 5.0), (20, 16, 4.0), (12.5, 10, 4.0)):
        tuong(k, GACH, 0, y, 0, w, h, d, bat=.35, cot_=2.2, hang=4, reu=.9)
        for s in (1, -1):  # hồi tường chia ô cho có vết cũ
            tuong(k, GACH, s * (w / 2 - .01), y, 0, d, h, .1, ry=s * math.pi / 2, bat=0, cot_=2.2, hang=4, reu=.9, mat=(1,))
        y += h
        hop(k, DA2, 0, y - .3, 0, w + .2, .3, d + .2, o=O_VOI)
        hop(k, "#9a7a62", 0, y - .02, 0, w - .6, .06, d - .6, o="goc.gach-san")
        for m in range(4):
            L, xa = (w, d / 2) if m % 2 == 0 else (d, w / 2)
            ry = m * math.pi / 2
            with k.tai(0, y, 0, ry=ry):
                hop(k, GACH, 0, 0, xa - .2, L, .55, .36, o=O_GACH)
                n = int(L / 1.6)
                for i in range(0 if XA else n):
                    hop(k, GACH, -L / 2 + (i + .5) * L / n, .55, xa - .2, L / n * .66, .38, .36, o=O_GACH, lech=.1)
        # bậc lên ở mặt sau
        chi(k, DA3, 0, y - h, -d / 2 - .5, 3, h * .66, 1.4, o=O_DA)
        chi(k, DA3, 0, y - h, -d / 2 - 1.5, 3, h * .33, 1.4, o=O_DA)
    with k.tai(0, 0, 11.4):
        chi(k, "#2a1a14", 0, 0, .12, 2, 2.6, .1)
        chi(k, DA2, 0, 2.6, .16, 2.8, .3, .2, o=O_VOI)
    for s in (1, -1):  # hai chòi canh nhỏ
        with k.tai(s * 7.6, 8, 5.2):
            cua_van(k, 0, 0, 0, 1.9, 1.9, 2.1)
            mai(k, NAU, 0, 2.1, 0, 3, 3, .2, .2, 1.1, up=.25, cuon=.35, nt=2)
        if not XA:
            for z in (-4, 0, 4):  # súng thần công
                with k.tai(s * 11.6, 4.15, z, ry=s * math.pi / 2):
                    hop(k, GO, 0, 0, 0, .8, .5, 1.3, o=O_GO)
                    with k.o(O_THEP):
                        k.ong("#3c4038", [(0, .7, -.8), (0, .75, .2), (0, .85, 1.4)], [.24, .2, .14], 8)
    # cột cờ bê tông hai chặng có đai và dây néo
    cot(k, DA2, 0, y, 0, 1.0, 1.3, tang=False, o=O_DA)
    n = 5 if XA else 10
    with k.o(O_VOI):
        k.tien("#d8d3c6", [(y + 1, .62), (y + 11, .44)], n, dau=False)
        k.tien("#d8d3c6", [(y + 11, .3), (y + 19.4, .2)], n, dau=False)
        k.tien("#d8d3c6", [(y + 19.4, .13), (y + 25, .08)], n, dau=False)
    if not XA:
        for q, r in ((11, 1.1), (19.4, .7)):
            k.tien(DA2, [(y + q - .35, .3), (y + q, r), (y + q + .12, r)], 10)
            k.vanh("#8a8d88", 0, y + q + .8, 0, r, .03, canh=12, ngang=3)
        k.cau("#c23a28", 0, y + 25.1, 0, .22, muc=1)
        for a in range(4):
            t = a * TAU / 4 + .78
            k.ong("#7c7f7c", [(math.sin(t) * 5.6, y + .5, math.cos(t) * 4.6), (0, y + 18.6, 0)], .025, 3)


def co_do(k):  # cờ đỏ sao vàng 7,2 x 4,8 m, mép trái ở gốc
    U, Y = np.linspace(0, 7.2, 17), np.linspace(-2.4, 2.4, 5)
    song = lambda x, y: .3 * np.sin(x * 1.25 + y * .3) * np.minimum(1, x / 2.2)
    a = np.linspace(0, TAU, 10, endpoint=False)
    r = np.where(np.arange(10) % 2 == 0, 1.44, .55)
    S = np.concatenate([[(3.6, 0)], np.stack([3.6 + np.sin(a) * r, np.cos(a) * r], 1)])
    for s in (1, -1):
        X, YY = np.meshgrid(U, Y)
        X, YY = X.ravel(), YY.ravel()
        F = [[j * 17 + i, j * 17 + i + 1, (j + 1) * 17 + i + 1, (j + 1) * 17 + i] for j in range(4) for i in range(16)]
        G = [[0, (i + 1) % 10 + 1, i + 1] for i in range(10)]
        if s < 0:
            F, G = [f[::-1] for f in F], [f[::-1] for f in G]
        with k.o("goc.vai"):
            k.them(np.stack([X, YY, song(X, YY) + s * .012], 1), F, "#b81e1a")
        k.them(np.stack([S[:, 0], S[:, 1], song(S[:, 0], S[:, 1]) + s * .09], 1), G, "#e8c02e")


# ---------- Tường thành ----------
def tuong_cung(k):  # hoàng thành: một đoạn 8 m theo x, cao 4,3 m, mặt ngoài +z
    hop(k, DA3, 0, -1.2, 0, 8, 1.7, 1.9, o=O_DA, lech=0)
    tuong(k, GACH, 0, .5, 0, 8, 3.0, 1.4, cot_=1.35, hang=4, reu=.95)
    hop(k, GACH2, 0, 3.5, 0, 8, .16, 1.62, o=O_GACH, lech=0)
    hop(k, GACH, 0, 3.66, 0, 8, .4, 1.2, o=O_GACH, tren=(1, .55), lech=0)
    hop(k, "#5b4a3c", 0, 4.06, 0, 8, .24, .7, o=O_GACH, tren=(1, .3), lech=0)
    for s in (1, -1):
        for x in (-2, 2):
            hop(k, GACH2, x, .5, s * .72, .5, 3.0, .16, o=O_GACH)
            chi(k, VOI, x, 3.42, s * .74, .62, .12, .22, o=O_VOI)


def vong_lau(k):  # vọng lâu góc hoàng thành, 6 m vuông, hai tầng mái
    hop(k, DA3, 0, -1.2, 0, 7, 1.8, 7, o=O_DA)
    tuong(k, GACH, 0, .6, 0, 6.6, 3.9, 6.6, cot_=1.6, hang=4, bat=.12)
    for s in (1, -1):
        tuong(k, GACH, s * 3.29, .6, 0, 6.6, 3.9, .06, ry=s * math.pi / 2, cot_=1.6, hang=4, mat=(1,))
    hop(k, DA2, 0, 4.4, 0, 7, .25, 7, o=O_VOI)
    for m in range(4):
        with k.tai(0, 0, 0, ry=m * math.pi / 2):
            lan_can(k, (-3.2, 3.2), (3.2, 3.2), 4.65, h=.75, buoc=1.6)
    cua_van(k, 0, 4.65, 0, 3.4, 3.4, 2.6, o_=1.1)
    for x in (-2.3, 2.3):
        for z in (-2.3, 2.3):
            cot(k, SON, x, 4.65, z, 2.5, .15)
    y = mai(k, XANH, 0, 7.1, 0, 7, 7, 3.4, 3.4, 1.3, up=.5, bo=NGA, song=.5, nt=3)
    dai(k, 0, y - .1, 0, 3.2, 3.2, .9)
    y = mai(k, XANH, 0, y + .7, 0, 5.2, 5.2, 1.0, .3, 1.7, up=.55, bo=NGA, song=.45)
    bo_noc(k, 0, y, 0, 1.4, h=.3, to=.6, giua="bau", chau=False)


def cua_cung(k):  # cửa Hiển Nhơn: tam quan đắp sành sứ, rộng 13 m, mặt ngoài +z
    hop(k, DA3, 0, -1.2, 0, 13.4, 1.6, 5, o=O_DA)
    for x, w, W, h, H in ((0, 3.0, 5.2, 3.6, 5.4), (-4.6, 1.9, 4.0, 2.7, 4.3), (4.6, 1.9, 4.0, 2.7, 4.3)):
        vach_cong(k, "#cfa56a", x, .4, 0, W, H, w, h, 3.4, o=O_VOI, vien=NGA)
        for z in (1, -1):
            hop(k, SON2, x, .4, 0, w, h, .16, o=O_GO)
            if XA:
                continue
            for q in (1, -1):  # cột trụ và ô khảm
                hop(k, "#c9a05a", x + q * (W / 2 - .28), .4, z * 1.75, .5, H, .3, o=O_VOI)
                tam(k, PHAP_LAM[2], x + q * (W / 2 - .28), .4 + H * .45, z * 1.91, .3, H * .6, ry=0 if z > 0 else math.pi)
            for i in range(5):
                tam(k, PHAP_LAM[i], x - W * .36 + i * W * .18, H - .1, z * 1.72, W * .15, .5, ry=0 if z > 0 else math.pi)
    for s in (1, -1):
        y = mai(k, XANH, s * 4.7, 4.75, 0, 5, 5, 2.4, .3, 1.6, up=.4, bo=NGA, song=.5, nt=3)
        bo_noc(k, s * 4.7, y, 0, 2.6, h=.3, to=.6, giua="", chau=False)
    y = mai(k, VANG, 0, 5.8, 0, 7, 5.6, 4.6, 3, 1.0, up=.45, bo=NGA, song=.5, nt=3)
    dai(k, 0, y - .1, 0, 4.4, 2.8, 1.2)
    y = mai(k, VANG, 0, y + 1.0, 0, 6.2, 4.8, 3.4, .3, 1.7, up=.5, bo=NGA, song=.45)
    bo_noc(k, 0, y, 0, 3.6, h=.35, to=.75)


def luy(k):  # luỹ Vauban: đoạn 12 m theo x, mặt ngoài +z, sườn đất cỏ phía trong
    hop(k, DA3, 0, -2, .3, 12, 2.6, 4.2, o=O_DA, lech=0)
    tuong(k, GACH, 0, .6, 0, 12, 4.2, 4, bat=.5, cot_=1.7, hang=4, reu=1, mat=(1,))
    hop(k, VOI, 0, 4.72, 1.35, 12, .2, .5, o=O_VOI, lech=0)
    hop(k, GACH, 0, 4.8, 1.15, 12, .75, .7, o=O_GACH, lech=0)
    for i in range(0 if XA else 4):
        hop(k, GACH, -4.5 + i * 3, 5.55, 1.15, 2.2, .5, .7, o=O_GACH, lech=.08)
    X = np.linspace(-6, 6, 2 if XA else 6)
    Z, Y = (.8, -2.2, -4.2, -6.2), (4.84, 4.7, 2.6, -.3)
    n = len(X)
    V = [(x, y + (0 if XA or j in (0, 3) or i in (0, n - 1) else rng.uniform(-.12, .12)), z) for j, (y, z) in enumerate(zip(Y, Z)) for i, x in enumerate(X)]
    with k.o("goc.co"):
        k.them(V, [[j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i] for j in range(3) for i in range(n - 1)], [mau(("#7a6a4a", "#66733c", "#5f7038", "#59693a")[j]) for j in range(4) for _ in X])


def phao_dai(k):  # pháo đài góc hình mũi tên, gốc trên đường tường, mũi chĩa +z
    P = np.array([(-13, -5), (-13, 2), (-9.5, 6.5), (0, 15), (9.5, 6.5), (13, 2), (13, -5)], float)
    for i in range(6):
        a, b = P[i], P[i + 1]
        L = np.linalg.norm(b - a)
        g = (a + b) / 2
        d = b - a
        ry = math.atan2(-d[1], d[0])
        n = np.array([-d[1], d[0]]) / L
        with k.tai(g[0] - n[0] * .5, 0, g[1] - n[1] * .5, ry=ry):
            hop(k, DA3, 0, -3, 0, L + .3, 3.6, 1.3, o=O_DA, lech=0)
            tuong(k, GACH, 0, .6, 0, L, 4.2, 1, bat=0, cot_=1.8, hang=4, reu=1, mat=(1,))
            hop(k, VOI, 0, 4.72, .15, L + .2, .2, 1.1, o=O_VOI, lech=0)
            hop(k, GACH, 0, 4.9, 0, L, .65, .8, o=O_GACH, lech=0)
            m = int(L / 2.4)
            for j in range(0 if XA else m):
                hop(k, GACH, -L / 2 + (j + .5) * L / m, 5.55, 0, L / m * .72, .5, .8, o=O_GACH, lech=.08)
    with k.o("goc.co"):
        Q = np.concatenate([P * .97, [(9, -9.5), (-9, -9.5)]])
        k.them([(x, 4.8 if z > -8 else -.2, z) for x, z in Q[::-1]], [[2, 3, 4, 5, 6, 7, 8]], "#66733c")
        k.them([(x, 4.8 if z > -8 else -.2, z) for x, z in ((-12.6, -4.85), (12.6, -4.85), (9, -10), (-9, -10))], [[0, 1, 2, 3]], "#5f7038")
        for s in (1, -1):
            k.them([(s * 12.6, 4.8, -4.85), (s * 12.6, -.2, -4.85), (s * 9, -.2, -10)][:: s], [[0, 1, 2]], "#5a6b36")
    if not XA:
        for s in (1, -1):
            with k.tai(s * 3.6, 4.85, 9.6, ry=s * .6):
                hop(k, GO, 0, 0, 0, .9, .5, 1.3, o=O_GO)
                with k.o(O_THEP):
                    k.ong("#3c4038", [(0, .7, -.9), (0, .8, .2), (0, .95, 1.6)], [.26, .22, .15], 8)
        with k.tai(0, 4.8, 11.6):  # chòi gác mũi thành
            hop(k, VOI, 0, 0, 0, 1.5, 2.1, 1.5, o=O_VOI)
            mai(k, NAU, 0, 2.1, 0, 2.3, 2.3, .15, .15, 1.0, up=.2, cuon=.3, nt=2)


def cua_thanh(k, rong_, W, h, H, D, lau):
    """Cửa kinh thành: khối gạch có vòm, trên là vọng lâu hai tầng. Mặt ngoài +z."""
    hop(k, DA3, -(W + rong_) / 4, -2, 0, (W - rong_) / 2 + .4, 2.7, D + .5, o=O_DA)
    hop(k, DA3, (W + rong_) / 4, -2, 0, (W - rong_) / 2 + .4, 2.7, D + .5, o=O_DA)
    vach_cong(k, GACH, 0, 0, 0, W, H, rong_, h, D, vien=DA2)
    b = (W - rong_) / 2
    for s in (1, -1):  # mặt tường cũ đè lên hai bên vòm
        for q in (1, -1):
            tuong(k, GACH, s * (rong_ / 2 + b * .56), 0, q * (D / 2 - .02), b * .84, H - .3, .2, ry=0 if q > 0 else math.pi, cot_=1.5, hang=4, reu=1, mat=(1,))
        tuong(k, GACH, s * (W / 2 - .02), 0, 0, D, H - .3, .1, ry=s * math.pi / 2, cot_=1.8, hang=4, reu=1, mat=(1,))
    hop(k, DA2, 0, H - .3, 0, W + .4, .34, D + .4, o=O_VOI)
    hop(k, "#a3826a", 0, H, 0, W - .4, .08, D - .4, o="goc.gach-san")
    for s in (1, -1):
        lan_can(k, (-W / 2 + .2, s * (D / 2 - .2)), (W / 2 - .2, s * (D / 2 - .2)), H + .04, h=.95)
        lan_can(k, (s * (W / 2 - .2), D / 2 - .2), (s * (W / 2 - .2), -D / 2 + .2), H + .04, h=.95)
        if not XA:
            with k.tai(0, h + (H - h) * .45, s * (D / 2 + .06), ry=0 if s > 0 else math.pi):
                hop(k, NGA, 0, -.45, 0, 3.6, .95, .12, o=O_VOI)
                hop(k, "#2f5f7a", 0, -.35, .04, 3.2, .75, .1)
                for i in range(3):
                    hop(k, VANG2, -1 + i, -.2, .08, .45, .45, .06)
    w, d = lau
    y = H + .06
    vach_cong(k, "#d8c4a0", 0, y, 0, w, 3.0, 1.5, 2.2, d, o=O_VOI, vien=NGA)
    if not XA:
        for s in (1, -1):
            for q in (1, -1):
                with k.tai(s * w * .32, y + 1.6, q * (d / 2 + .02), ry=0 if q > 0 else math.pi):
                    with k.o("sang"):
                        tam(k, "#8a6a44", 0, 0, 0, 1.0, 1.0)
                cot(k, "#b58c56", s * (w / 2 - .12), y, q * (d / 2 - .1), 3.0, .24, tang=False, o=O_VOI)
    y = mai(k, NAU, 0, y + 2.95, 0, w + 2.2, d + 2.2, w - 1.4, d - 1.4, 1.1, up=.4, bo=NGA, song=.5, nt=3)
    vach_cong(k, "#d8c4a0", 0, y - .1, 0, w - 1.6, 2.3, 1.2, 1.7, d - 1.6, o=O_VOI, vien=NGA)
    if not XA:
        for s in (1, -1):
            for q in (1, -1):
                with k.tai(s * w * .26, y + 1.2, q * (d / 2 - .78), ry=0 if q > 0 else math.pi), k.o("sang"):
                    tam(k, "#8a6a44", 0, 0, 0, .8, .8)
    y = mai(k, NAU, 0, y + 2.15, 0, w + .6, d + .6, w * .5, .3, 1.7, up=.45, bo=NGA, song=.45)
    bo_noc(k, 0, y, 0, w * .52, h=.35, to=.8, giua="bau")


# ---------- Cầu Trường Tiền: một nhịp 12,5 m theo z, dàn hai bên lòng cầu ----------
def truong_tien(k):
    L, B, n, cao = 12.5, 5.75, 6, 5.0
    z = np.linspace(-L / 2, L / 2, n + 1)
    y = lambda q: .55 + cao * (1 - (2 * q / L) ** 2) ** .62

    def thanh(p, q, r, c=THEP):
        p, q = np.array(p, float), np.array(q, float)
        e = np.array([r[0], 0, 0])
        t = q - p
        f = np.cross(t, (1., 0, 0))
        f = f / np.linalg.norm(f) * r[1]
        V = [p - e - f, p + e - f, p + e + f, p - e + f, q - e - f, q + e - f, q + e + f, q - e + f]
        G = [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
        V = np.concatenate([[V[i] for i in g] for g in G])
        with k.o("goc"):
            k.them(V, [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(4)], c, lech=.05)
    zz = np.linspace(-L / 2, L / 2, 13)
    for s in (1, -1):
        x = s * B
        for i in range(12):
            thanh((x, y(zz[i]), zz[i]), (x, y(zz[i + 1]), zz[i + 1]), (.17, .16))
        thanh((x, .45, -L / 2), (x, .45, L / 2), (.17, .2))
        thanh((x, -.5, -L / 2), (x, -.5, L / 2), (.2, .3), "#8b9396")
        for i in range(1, n):
            thanh((x, .45, z[i]), (x, y(z[i]), z[i]), (.09, .1))
        for i in range(n):
            a, b = (i, i + 1) if i < n / 2 else (i + 1, i)
            if 0 < i < n - 1:
                thanh((x, y(z[a]), z[a]), (x, .5, z[b]), (.05, .06))
                thanh((x, .5, z[a]), (x, y(z[b]), z[b]), (.05, .06))
        # lối bộ hành ngoài dàn và lan can
        hop(k, "#8d9290", x + s * 1.0, -.12, 0, 1.75, .14, L, o="goc.be-tong", day=True)
        for q in (.45, .8, 1.1):
            thanh((x + s * 1.82, q, -L / 2), (x + s * 1.82, q, L / 2), (.03, .035))
        for q in np.linspace(-L / 2 + .6, L / 2 - .6, 8):
            hop(k, THEP, x + s * 1.82, 0, q, .08, 1.15, .08)
        for q in z[1:-1:2]:
            thanh((x, -.5, q), (x + s * 1.75, -.1, q), (.06, .06))
        if True:
            hop(k, "#8d8f88", x + s * .3, -8, L / 2, 2.6, 7.6, 1.7, o="goc.be-tong", tren=(.8, .8))
            with k.o("sang"):
                k.cau("#f0dca8", x + s * 1.82, 3.3, 0, .17, muc=1)
            hop(k, THEP, x + s * 1.82, 1.1, 0, .09, 2.1, .09)
    for q in (z[2], z[3], z[4]):  # giằng ngang trên đầu
        hop(k, THEP, 0, y(q) - .12, q, 2 * B, .2, .16, o="goc", day=True)
    for a, b in ((2, 3), (3, 4)):
        for s in (1, -1):
            thanh((-B * s, y(z[a]), z[a]), (B * s, y(z[b]), z[b]), (.06, .05))
    hop(k, "#8d8f88", 0, -1.6, L / 2, 13, .9, 1.5, o="goc.be-tong", day=True)


# ---------- Chùa Thiên Mụ ----------
def bat_giac(k, c, y0, r0, r1, h, o=O_VOI):
    with k.o(o):
        a = np.arange(8) * TAU / 8 + TAU / 16
        for i in range(8):
            t, u = a[i], a[(i + 1) % 8]
            k.them([(math.sin(t) * r0, y0, math.cos(t) * r0), (math.sin(u) * r0, y0, math.cos(u) * r0), (math.sin(u) * r1, y0 + h, math.cos(u) * r1), (math.sin(t) * r1, y0 + h, math.cos(t) * r1)], [[0, 1, 2, 3]], c, lech=.03)
        k.them([(math.sin(t) * r1, y0 + h, math.cos(t) * r1) for t in a], [list(range(8))], c)


def thap(k):  # tháp Phước Duyên
    H, C, C2 = "#e0c4ae", "#d3a994", "#e6dcc8"
    bat_giac(k, DA2, 0, 5.0, 5.0, .45, O_DA)
    bat_giac(k, DA, .45, 4.3, 4.3, .45, O_DA)
    y, r = .9, 3.45
    for i in range(7):
        h = 2.95 - i * .2
        bat_giac(k, H, y, r, r - .1, h - .55)
        ca = math.cos(TAU / 16)
        for m in range(8):
            t = m * TAU / 8
            w = 2 * r * math.sin(TAU / 16)
            if XA:
                if m % 2 == 0:
                    tam(k, "#4a3026", math.sin(t) * (r * ca + .02), y + h * .36, math.cos(t) * (r * ca + .02), w * .3, h * .45, ry=t)
                continue
            with k.tai(math.sin(t) * (r * ca - .02), y, math.cos(t) * (r * ca - .02), ry=t):
                for q in (1, -1):
                    hop(k, C2, q * w * .47, 0, 0, .16, h - .55, .14, o=O_VOI)
                if m % 2 == 0:  # khám thờ có tượng
                    n = np.linspace(math.pi, 0, 7)
                    P = [(-w * .19, .3)] + [(math.cos(a) * w * .19, h * .42 + math.sin(a) * w * .19) for a in n] + [(w * .19, .3)]
                    k.them([(0, h * .4, .05)] + [(a, b, .05) for a, b in P], [[0, j + 1, j + 2][::-1] for j in range(len(P) - 1)], "#4a3026")
                    k.ong(C2, [(a, b, .07) for a, b in P], .07, 4)
                    k.cau("#c49a4a", 0, .62, .1, .2, .3, .12, muc=1)
                    k.cau("#c49a4a", 0, 1.0, .1, .11, muc=1)
                else:
                    tam(k, C, 0, h * .4, .03, w * .5, h * .42)
                    tam(k, C2, 0, h * .4, .05, w * .32, h * .26)
                tam(k, PHAP_LAM[(m + i) % 5], 0, h - .75, .06, w * .6, .16)
        y += h - .55
        bat_giac(k, C2, y, r + .02, r + .3, .16)
        bat_giac(k, C, y + .16, r + .34, r + .36, .13)
        bat_giac(k, C2, y + .29, r + .36, r - .32, .26)
        y += .55
        r -= .33
    bat_giac(k, C2, y, r + .1, r - .2, .3)
    k.tien("#c8a24a", [(y + .3, r - .3), (y + .55, .34), (y + .8, .55), (y + 1.25, .62), (y + 1.6, .3), (y + 1.8, .2), (y + 2.0, .28), (y + 2.4, .03)], 5 if XA else 10, dau=False)


def thien_mu(k):
    # nền chùa có kè đá, bậc xuống bờ sông phía +z
    hop(k, DA3, 0, -9, -2, 24, 9.25, 28, o="goc.vach-da", lech=0)
    hop(k, "#a08a76", 0, .22, -2, 23.6, .06, 27.6, o="goc.gach-san", lech=0)
    for i in range(3 if XA else 12):
        n = 3 if XA else 12
        hop(k, DA2, 0, -6, 12 + (i + .5) * 5.4 / n, 6, 6.2 - (i + 1) * 4.2 / n, 5.4 / n, o=O_DA)
    for s in (1, -1):
        hop(k, DA3, s * 3.3, -6, 14.7, .6, 5.0, 5.6, o=O_DA)
        for x in (2.9, 6.2):  # bốn trụ biểu
            hop(k, DA2, s * x, .2, 11, 1.0, .7, 1.0, o=O_VOI)
            hop(k, "#c8b698", s * x, .9, 11, .66, 4.3 if x < 3 else 3.6, .66, o=O_VOI)
            t = 5.2 if x < 3 else 4.5
            hop(k, NGA, s * x, t, 11, .95, .22, .95, o=O_VOI)
            if not XA:
                k.tien(HONG, [(t + .22, .2), (t + .5, .42), (t + .85, .3), (t + 1.15, .03)], 8, dau=False, tam=(s * x, 11))
                for q in range(4):
                    a = q * TAU / 4
                    tam(k, "#4f7f86", s * x + math.sin(a) * .34, t - 2, 11 + math.cos(a) * .34, .4, 2.6, ry=a)
        lan_can(k, (s * 6.9, 11.6), (s * 11.6, 11.6), .28, h=.8)
        lan_can(k, (s * 11.6, 11.6), (s * 11.6, -8.6), .28, h=.8)
        # nhà lục giác che bia và chuông
        with k.tai(s * 8, .28, -3.4):
            k.tien(DA2, [(0, 2.5), (.4, 2.5)], 6, lech=.03)
            for i in range(6):
                a = i * TAU / 6
                cot(k, "#a9805a", math.sin(a) * 2, .4, math.cos(a) * 2, 2.7, .16, tang=False, o=O_VOI)
            if not XA:
                if s > 0:
                    with k.o(O_THEP):
                        k.tien(DONG, [(1.0, .72), (1.3, .6), (2.2, .52), (2.5, .2)], 12)
                else:
                    k.cau(DA, 0, .7, 0, .8, .4, 1.1, muc=1)
                    hop(k, DA2, 0, 1.0, 0, .9, 1.7, .22, o=O_DA)
            with k.o(O_NGOI):
                k.tien(VANG, [(3.0, 3.1), (3.5, 2.0), (4.3, .9), (4.8, .12)], 6, dau=False)
            k.tien(SON2, [(3.1, 1.6), (3.0, 3.1)], 6, dau=False)
            if not XA:
                for i in range(6):
                    a = i * TAU / 6
                    k.ong(NGA, [(math.sin(a) * q, w, math.cos(a) * q) for q, w in ((3.35, 3.35), (3.0, 3.1), (2.0, 3.6), (.9, 4.4), (.12, 4.9))], [.03, .11, .1, .09, .08], 4)
                k.tien(VANG2, [(4.8, .1), (5.0, .22), (5.25, .1), (5.5, .02)], 6, dau=False)
    with k.tai(0, .28, 3.6):
        thap(k)
    # cổng tam quan hai tầng tám mái và tường chùa
    with k.tai(0, .28, -11):
        for x, w, W, h, H in ((0, 2.4, 4.4, 3.2, 4.4), (-4.4, 1.9, 4.4, 2.8, 4.0), (4.4, 1.9, 4.4, 2.8, 4.0)):
            vach_cong(k, "#d6c0a2", x, 0, 0, W, H, w, h, 3.0, o=O_VOI, vien=NGA)
        for s in (1, -1):
            tuong(k, "#b89a7c", s * 9.1, 0, 0, 5, 2.5, .6, o=O_VOI, reu=.8, cot_=1.3)
            hop(k, NAU, s * 9.1, 2.5, 0, 5.1, .3, 1, o=O_NGOI, tren=(1, .2))
            y = mai(k, NAU, s * 4.4, 4.0, 0, 5.6, 4.6, 3.4, 1.8, .9, up=.35, bo=NGA, song=.5, nt=2)
            hop(k, "#d6c0a2", s * 4.4, y - .1, 0, 3.2, 1.3, 1.6, o=O_VOI)
            y = mai(k, NAU, s * 4.4, y + 1.1, 0, 4.4, 3.2, 2.2, .2, 1.1, up=.35, bo=NGA, song=.5, nt=3)
            bo_noc(k, s * 4.4, y, 0, 2.4, h=.25, to=.5, giua="", chau=False)
        y = mai(k, NAU, 0, 4.4, 0, 6, 4.8, 4, 2.2, 1.0, up=.4, bo=NGA, song=.5, nt=2)
        cua_van(k, 0, y - .1, 0, 3.8, 2.0, 1.7, o_=1.2)
        y = mai(k, NAU, 0, y + 1.5, 0, 5.4, 3.8, 3, .2, 1.4, up=.45, bo=NGA, song=.45, nt=3)
        bo_noc(k, 0, y, 0, 3.2, h=.3, to=.7)


BO = [("hue-ngo-mon", ngo_mon), ("hue-thai-hoa", thai_hoa), ("hue-san-chau", san), ("hue-ho-thai-dich", ho), ("hue-hien-lam-cac", hien_lam), ("hue-cuu-dinh", cuu_dinh),
      ("hue-ky-dai", ky_dai), ("hue-vong-lau", vong_lau), ("hue-cua-cung", cua_cung), ("hue-thien-mu", thien_mu),
      ("hue-cua-lon", lambda k: cua_thanh(k, 11, 27, 7.4, 9.0, 8, (9.6, 6))), ("hue-cua-thanh", lambda k: cua_thanh(k, 4.4, 15, 4.2, 6.0, 8, (7.4, 5.4))),
      ("hue-phao-dai", phao_dai)]
for ten, f in BO:
    ra(ten, f, dam=.34 if ten in ("hue-thien-mu", "hue-cua-lon", "hue-cua-thanh", "hue-cua-cung", "hue-thai-hoa") else .55)
for ten, f in (("hue-co-do", co_do), ("hue-tuong", tuong_cung), ("hue-luy", luy), ("hue-truong-tien", truong_tien)):
    ra(ten, f, xa=False, dam={"hue-co-do": 0, "hue-truong-tien": .25}.get(ten, .5))
xuat_nhom("hue", {"hue-tuong": "cung-dinh", "hue-luy": "cung-dinh"})
