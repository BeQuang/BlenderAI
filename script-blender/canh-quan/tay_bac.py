"""Miền Bắc: Hạ Long, Sa Pa và Fansipan, Mộc Châu, Mẫu Sơn, Tuyên Quang, Cổ Loa, Đường Lâm, Cúc Phương.

Mỗi mô hình lớn là một hàm chạy hai lần: đủ nét, rồi bản nhìn xa (XA bật, các đồ nghề tự rút gọn).
Chạy:  python3 script-blender/canh-quan/tay_bac.py [--nhanh]
"""
from chung import *

don_canh()
XA = False
R = np.random.default_rng(3143)
PI, H = math.pi, math.pi / 2
O_DA, O_GO, O_VOI, O_GACH, O_NGOI, O_ONG, O_TRANH, O_KL, O_SAN, O_KHOI = "goc.da", "goc.go", "goc.voi", "goc.gach", "goc.ngoi", "goc.ngoi-ong", "goc.tranh", "goc.kim-loai", "goc.san-da", "goc.da-khoi"
GO, GO2, GO3 = "#6b4a30", "#4a3222", "#8a6540"
XAM, XAM2, REU = "#8e8b82", "#a8a496", "#525a38"


# ---------- đồ nghề ----------
def _n1(p, hat=0):
    """Nhiễu mượt ba chiều 0..1."""
    i = np.floor(p).astype("i8")
    f = p - i
    f = f * f * (3 - 2 * f)
    ra_ = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                h = np.sin((i[:, 0] + a) * 127.1 + (i[:, 1] + b) * 311.7 + (i[:, 2] + c) * 74.7 + hat * 19.19) * 43758.5453
                ra_ = ra_ + (h - np.floor(h)) * np.abs(1 - a - f[:, 0]) * np.abs(1 - b - f[:, 1]) * np.abs(1 - c - f[:, 2])
    return ra_


def nhieu(p, co=1.0, hat=0):
    p = np.asarray(p, float) / co
    return _n1(p, hat) * .6 + _n1(p * 2.1 + 5, hat) * .28 + _n1(p * 4.3 + 9, hat) * .12


def hop(k, c, x, y0, z, w, h, d, o=None, ry=0, tren=None, lech=.05, day=False, rx=0, rz=0):
    """Hộp đặt theo chân: y0 là mặt dưới."""
    with k.o(o or k.o_mau):
        hop_nhe(k, c, x, y0 + h / 2, z, w, h, d, ry=ry, tren=tren, lech=0 if XA else lech, day=day, rx=rx, rz=rz)


def chi(k, *a, **kw):
    """Chi tiết nhỏ, bản xa bỏ qua."""
    if not XA:
        hop(k, *a, **kw)


def ong(k, c, P, r, canh=6, o=None):
    with k.o(o or k.o_mau):
        k.ong(c, P if not XA else [P[0], P[-1]], r if not XA or np.ndim(r) == 0 else [r[0], r[-1]], 3 if XA else canh)


def cot(k, c, x, y0, z, h, r, o=O_GO, da=True, n=7):
    with k.o(o):
        k.tien(c, [(y0, r * 1.05), (y0 + h, r)], 4 if XA else n, dau=False, tam=(x, z))
    if da and not XA:
        with k.o(O_DA):
            k.tien(XAM, [(y0 - .02, r * 1.8), (y0 + .14, r * 1.6), (y0 + .15, r)], 6, dau=False, tam=(x, z))


def luoi(k, P, C, kin=False):
    m, n = P.shape[:2]
    F = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(m - 1) for j in range(n if kin else n - 1)]
    k.them(P.reshape(-1, 3), F, C if isinstance(C, str) or np.ndim(C) == 1 else np.asarray(C).reshape(-1, 3))


def tuong(k, c, x, y0, z, w, h, d, ry=0, o=O_DA, reu=.5, o_=1.6, bat=0.0, tren=True, c2=REU):
    """Tường loang: bốn mặt chia ô, chân rêu, đỉnh ố. `bat`: thu vào ở đỉnh."""
    with k.tai(x, y0, z, ry=ry), k.o(o):
        for m in range(4):
            L, D = (w, d) if m % 2 == 0 else (d, w)
            nu, nv = (1, 1) if XA else (max(1, round(L / o_)), max(1, round(h / o_)))
            U, T = np.meshgrid(np.linspace(-.5, .5, nu + 1), np.linspace(0, 1, nv + 1))
            U, T = U.ravel(), T.ravel()
            P = np.stack([U * (L - 2 * bat * T), T * h, D / 2 - bat * T], 1)
            P = (xoay(0, m * H) @ P.T).T
            s = nhieu(P + (x * 3, y0, z * 3), 2.3, 4)
            C = tron(c, c2, np.clip((.42 - T) * 1.7, 0, 1) * s * 1.7 * reu) * (.76 + .42 * s - .16 * T)[:, None]
            k.them(P, [[j * (nu + 1) + i, j * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i] for j in range(nv) for i in range(nu)], C)
        if tren:
            a, b = w / 2 - bat, d / 2 - bat
            k.them([(-a, h, b), (a, h, b), (a, h, -b), (-a, h, -b)], [[0, 1, 2, 3]], c)


def mai(k, o, c, y, w, d, wi, di, h, up=.4, bo=None, x=0, z=0, vong=1.25, nt=4, nu=8, day=.16, r=.13, cuon=.5, gam=GO2, loang=.12):
    """Mái bốn dốc võng, mép w x d ở độ cao y thu về wi x di ở y+h; góc vểnh `up`."""
    if XA:
        nt, nu = 1, 2
    c0 = mau(c)
    us, ts = np.linspace(-1, 1, nu + 1), np.linspace(0, 1, nt + 1)
    L = nu + 1

    def diem(m, u, t):
        a, ai, b, bi = (w / 2, wi / 2, d / 2, di / 2) if m % 2 == 0 else (d / 2, di / 2, w / 2, wi / 2)
        e = up * np.abs(u) ** 4 * (1 - t) ** 2
        P = np.stack([u * (a * (1 - t) + ai * t), h * t ** vong + e, b * (1 - t) + bi * t + e * .3], -1)
        return (xoay(0, m * H) @ P.T).T
    with k.tai(x, y, z):
        for m in range(4):
            U, T = np.meshgrid(us, ts)
            V = diem(m, U.ravel(), T.ravel())
            s = nhieu(V + (y * 7, 0, 3), 1.7, 6)
            F = [[j * L + i, j * L + i + 1, (j + 1) * L + i + 1, (j + 1) * L + i] for j in range(nt) for i in range(nu)]
            with k.o(o):
                k.them(V, F, np.outer((.84 + .18 * T.ravel()) * (1 - loang + 2 * loang * s), c0))
                P = diem(m, us, np.zeros(L))
                k.them(np.concatenate([P - (0, day, 0), P]), [[i, i + 1, L + i + 1, L + i] for i in range(nu)], c0 * .62)
            with k.o("goc" if XA else O_GO):
                A, B = diem(m, us, np.zeros(L)) - (0, day, 0), diem(m, us, np.full(L, .7)) - (0, day + .05, 0)
                k.them(np.concatenate([A, B]), [[L + i, L + i + 1, i + 1, i] for i in range(nu)], gam)
        if bo is None:
            return y + h
        with k.o("goc" if XA else O_VOI):
            for m in range(4):
                P = diem(m, np.ones(4), np.array([0, .3, .65, 1])) + (0, .07, 0)
                rr = [r] * 4
                if cuon and not XA:
                    n = P[0] - P[1]
                    n = n / np.linalg.norm(n)
                    P = np.concatenate([[P[0] + (n * .8 + (0, .75, 0)) * cuon, P[0] + (n * .5 + (0, .18, 0)) * cuon], P])
                    rr = [r * .25, r * .8] + rr
                k.ong(bo, P if not XA else P[[0, -1]], rr if not XA else [r, r], 3 if XA else 5)
            if di < .3:
                hop_nhe(k, bo, 0, h + .1, 0, wi + .4, .34, .3)
    return y + h


def mai2(k, o, c, y, w, d, h, x=0, z=0, nho=.5, day=.18, bo=None, hoi=None, c_hoi="#ffffff", doc=False, nt=3, vong=1.12, tuyet=None):
    """Mái hai dốc nóc theo x (`doc`: nóc theo z), võng nhẹ. `hoi`: ô màu tường hồi."""
    if XA:
        nt = 1
    c0 = mau(c)
    with k.tai(x, y, z, ry=H if doc else 0):
        if doc:
            w, d = d, w
        X, Z = w / 2 + nho, d / 2 + nho
        y0 = -nho * h / (d / 2) * .8
        nu = 1 if XA else max(2, round(w / 1.5))
        us, ts = np.linspace(-X, X, nu + 1), np.linspace(0, 1, nt + 1)
        for s in (0, PI):
            P = np.array([[(u, y0 + (h - y0) * t ** vong, Z * (1 - t)) for u in us] for t in ts])
            S = nhieu(P.reshape(-1, 3) + (s * 9, 0, y), 1.6, 3).reshape(P.shape[:2])
            C = np.array([[c0 * ((.84 + .2 * t) * (.86 + .28 * S[i, j])) for j in range(nu + 1)] for i, t in enumerate(ts)])
            Q = (xoay(0, s) @ P.reshape(-1, 3).T).T.reshape(P.shape)
            with k.o(o):
                luoi(k, Q, C)
                E = Q[0]
                k.them(np.concatenate([E - (0, day, 0), E]), [[i, i + 1, nu + 2 + i, nu + 1 + i] for i in range(nu)], c0 * .62)
                for j, dao in ((0, 1), (nu, 0)):
                    V = np.concatenate([Q[:, j] - (0, day, 0), Q[:, j]])
                    f = [[i, i + 1, nt + 2 + i, nt + 1 + i] for i in range(nt)]
                    k.them(V, [q[::-1] for q in f] if dao else f, c0 * .6)
            with k.o("goc" if XA else O_GO):
                luoi(k, Q[::-1] - (0, day, 0), GO2)
        if bo is not None:
            hop(k, bo, 0, h - .06, 0, 2 * X + .1, .26, .3, o=O_VOI if not XA else "goc")
        if hoi:
            with k.o(hoi):
                for s in (1, -1):
                    V = [(s * w / 2, -.03, s * d / 2), (s * w / 2, -.03, -s * d / 2), (s * w / 2, h - day * .8, 0)]
                    k.them(V, [[0, 1, 2]], c_hoi)


def o_vom(k, c, x, y0, z, w, h, ry=0, o="goc", nhon=1.0):
    """Tấm phẳng hình vòm (cửa sổ, cửa đi). `nhon` > 1 là vòm nhọn."""
    n = 3 if XA else 8
    a = np.linspace(0, PI, n + 1)
    V = [(-w / 2, 0, 0), (w / 2, 0, 0)] + [(math.cos(t) * w / 2, h - w / 2 * nhon + math.sin(t) * w / 2 * nhon, 0) for t in a]
    with k.o(o):
        k.them((xoay(0, ry) @ np.array(V).T).T + (x, y0, z), [list(range(len(V)))], c)


def cua(k, x, y0, z, w, h, ry=0, c="#5d4029", canh=2, khuon=True):
    if XA:
        with k.o("goc"):
            tam(k, c, x, y0 + h / 2, z, w, h, ry)
        return
    with k.tai(x, y0, z, ry=ry), k.o(O_GO):
        if khuon:
            hop_nhe(k, mau(c) * .65, 0, h / 2, 0, w + .2, h + .14, .1)
        for i in range(canh):
            u = (i + .5) * w / canh - w / 2
            hop_nhe(k, c, u, h / 2, .07, w / canh - .05, h - .06, .06, lech=.08)


def cua_so(k, x, y, z, w, h, ry=0, c="#5a4030", canh=True, sang=.6):
    """Cửa sổ kính, cánh gỗ mở hai bên. Kính sáng về đêm."""
    with k.tai(x, y, z, ry=ry):
        if XA:
            with k.o("den.kinh"):
                tam(k, "#50636b", 0, 0, .03, w, h)
            return
        with k.o(O_GO):
            hop_nhe(k, c, 0, 0, 0, w + .18, h + .18, .08)
        with k.o("sang" if R.random() < sang else "den.kinh"):
            tam(k, "#e8b765" if sang > .9 else "#8c7a58", 0, 0, .05, w, h)
        with k.o(O_GO):
            hop_nhe(k, c, 0, 0, .06, .05, h, .03)
            hop_nhe(k, c, 0, 0, .06, w, .05, .03)
            if canh:
                for s in (1, -1):
                    hop_nhe(k, mau(c) * 1.25, s * (w * .75 + .1), 0, .08, w * .5, h, .05, ry=s * -.25, lech=.1)


def vom(k, c, x, y0, z, W, h_, w, h, D, ry=0, o=O_GACH, long=None, co=.0):
    """Khối tường rộng W cao h_ dày D, khoét cửa vòm bán nguyệt rộng w cao h đi xuyên qua."""
    n = 4 if XA else 10
    a = np.linspace(PI, 0, n + 1)
    ax, ay = np.cos(a) * w / 2, h - w / 2 + np.sin(a) * w / 2
    long = long or mau(c) * .55
    with k.tai(x, y0, z, ry=ry), k.o(o):
        for s in (1, -1):
            with k.tai(0, 0, 0, ry=0 if s > 0 else PI):
                for b, e in ((-W / 2, -w / 2), (w / 2, W / 2)):
                    nu, nv = (1, 1) if XA else (max(1, round((e - b) / 1.4)), max(2, round(h_ / 1.4)))
                    P = np.array([[(b + (e - b) * i / nu, h_ * j / nv, D / 2 - co * j / nv) for i in range(nu + 1)] for j in range(nv + 1)])
                    S = nhieu(P.reshape(-1, 3) + (s * 5, 0, x), 2.1, 8)
                    T = P[..., 1].ravel() / h_
                    luoi(k, P, tron(c, REU, np.clip(.4 - T, 0, 1) * S * 2.0) * (.72 + .5 * S - .14 * T)[:, None])
                V = np.concatenate([np.stack([ax, ay, 0 * ax + D / 2 - co * ay / h_], 1), np.stack([ax, 0 * ax + h_, 0 * ax + D / 2 - co], 1)])
                S = nhieu(V, 2.1, 8)
                k.them(V, [[i, i + 1, n + 2 + i, n + 1 + i] for i in range(n)], mau(c) * (.7 + .45 * S)[:, None])
                if not XA:  # viền gạch quanh vòm
                    b = np.linspace(PI, 0, n + 1)
                    q = [np.stack([np.cos(b) * (w / 2 + e), h - w / 2 + np.sin(b) * (w / 2 + e), 0 * b + D / 2 + f - co * .4], 1) for e, f in ((0, .06), (.42, .06), (.42, 0))]
                    luoi(k, np.stack([q[0], q[1]]), mau(c) * 1.22)
                    luoi(k, np.stack([q[1], q[2]]), mau(c) * .8)
        X = np.concatenate([[-w / 2], ax, [w / 2]])
        Y = np.concatenate([[0], ay, [0]])
        P = np.stack([np.stack([X, Y, 0 * X + D / 2], 1), np.stack([X, Y, 0 * X - D / 2], 1)])
        luoi(k, P[::-1], long)
        for s in (1, -1):
            k.them([(s * W / 2, 0, s * D / 2), (s * W / 2, 0, -s * D / 2), (s * W / 2, h_, -s * (D / 2 - co)), (s * W / 2, h_, s * (D / 2 - co))], [[0, 1, 2, 3]], c)
        k.them([(-W / 2, h_, D / 2 - co), (W / 2, h_, D / 2 - co), (W / 2, h_, co - D / 2), (-W / 2, h_, co - D / 2)], [[0, 1, 2, 3]], c)


def bui(k, x, y, z, r, c=None, det=.75, muc=2):
    """Bụi cây, tán lá tròn sần."""
    from thu_vien import _cau
    P, F = _cau(1 if XA else muc)
    n = nhieu(P * 1.6 + R.uniform(0, 90, 3), .8)
    V = P * (.7 + .62 * n)[:, None] * (r, r * det, r)
    c = mau(c or ("#3f6a30", "#4d7a36", "#35592c", "#5c8440")[R.integers(4)])
    k.them(V + (x, y, z), F, c * np.clip(.72 + .5 * n + P[:, 1] * .28, .3, 1.5)[:, None])


def tang_da(k, c, x, y, z, r, det=.7, muc=2):
    from thu_vien import _cau
    P, F = _cau(1 if XA else muc)
    q = np.sign(P) * np.abs(P) ** .72 * (.74 + .5 * nhieu(P * 1.3 + R.uniform(0, 90, 3)))[:, None] * R.uniform(.8, 1.2, 3) * r * (1, det, 1)
    k.them((xoay(0, R.uniform(0, TAU)) @ q.T).T + (x, y, z), F, mau(c) * np.clip(.8 + q[:, 1] / r * .4, .5, 1.2)[:, None], lech=.12)


def bac(k, x, y1, z, w, n, ry=0, sau=.36, c=XAM2, o=O_DA):
    """Bậc thềm từ y1 xuống 0, đi ra phía +z từ z."""
    with k.tai(x, 0, z, ry=ry):
        if XA:
            hop(k, c, 0, 0, n * sau / 2, w, y1 * .6, n * sau, o=o)
            return
        for i in range(n):
            hop(k, c, 0, 0, (i + .5) * sau, w, y1 * (n - i) / n, sau, o=o, lech=.07)


def lan_can(k, p, q, y, h=.9, buoc=1.6, c=XAM2, o=O_DA, thanh=2, r=.09):
    """Lan can trụ vuông và thanh ngang giữa hai điểm (x, z)."""
    p, q = np.array(p, float), np.array(q, float)
    L = np.linalg.norm(q - p)
    with k.tai((p[0] + q[0]) / 2, y, (p[1] + q[1]) / 2, ry=-math.atan2(q[1] - p[1], q[0] - p[0])):
        if XA:
            hop(k, c, 0, h * .8, 0, L, .14, r, o=o, day=True)
            return
        n = max(1, round(L / buoc))
        for i in range(n + 1):
            hop(k, c, -L / 2 + i * L / n, 0, 0, r * 1.7, h + .06, r * 1.7, o=o)
        for i in range(thanh):
            hop(k, c, 0, h * (1 - i * .45) - .08, 0, L, .09, r, o=o, day=True)


def den_long(k, x, y, z, r=.26, c="#c8452c"):
    if XA:
        return
    with k.o("sang"):
        k.cau(c, x, y, z, r, r * 1.15, muc=2)
    k.ong(GO2, [(x, y + r, z), (x, y + r + .3, z)], .015, 3)
    hop_nhe(k, "#d8a83c", x, y - r * 1.5, z, .05, r * .9, .05)


def ra(ten, f, tia=8, ao=2.2, dam=.6, xa=True, goc_nhon=38):
    """Dựng bản đủ nét rồi bản nhìn xa bằng cùng một hàm."""
    global XA
    k = Khoi(ten)
    f(k)
    xong(k, ao=ao, dam=dam, tia=tia, goc_nhon=goc_nhon)
    if xa:
        XA = True
        k = Khoi(ten + "-xa")
        f(k)
        xong(k, ao=ao, dam=dam * .7, tia=5, goc_nhon=goc_nhon)
        XA = False


# ---------- HẠ LONG ----------
def vach_mau(P, hat, xanh):
    """Màu vách đá vôi: xám trắng, vệt nước đen chảy dọc, mảng hoen vàng, chân ướt sẫm. `xanh`: 0..1 độ phủ cây."""
    y = P[:, 1]
    n = nhieu(P * (1, .55, 1), 3.2, hat)
    vet = nhieu(P * (1, .07, 1), 1.15, hat + 3)
    ho = nhieu(P * (1, .5, 1), 4.5, hat + 5)
    C = tron("#8b8d88", "#d6d2c4", np.clip((n - .28) * 2.1, 0, 1))
    C = C * (1 - .3 * np.clip((ho - .55) * 5, 0, 1))[:, None] + mau("#b08a5a") * (.3 * np.clip((ho - .55) * 5, 0, 1))[:, None]
    v = np.clip((vet - .53) * 7, 0, 1) * .75
    C = C * (1 - v)[:, None] + mau("#3b3f3e") * v[:, None]
    uot = np.clip((3.6 - y) / 1.6, 0, 1)
    C = C * (1 - .72 * uot)[:, None] + mau("#3a352b") * (.72 * uot)[:, None]
    return C * (1 - xanh)[:, None] + tron("#3d5230", "#728a50", np.clip((n - .3) * 2.4, 0, 1)) * xanh[:, None]


def cot_nui(k, cx, cz, rx, rz, h, hat, nghieng=(0, 0), vai=.62, nha=.0):
    """Một ngọn dựng đứng: vách gần thẳng tới `vai`, đỉnh tròn phủ cây, chân bị sóng khoét ngấn."""
    nu, nw, nd = (13, 4, 3) if XA else (46, 15, 7)
    a = np.linspace(0, TAU, nu, endpoint=False)
    hang = []
    ys = np.concatenate([[-5, .6, 2.6, 4.2], np.linspace(6.5, h * vai, nw - 3)[:]]) if not XA else np.array([-5, 2.4, 5, h * vai])
    for y in ys:
        t = max(0, y) / h
        co = 1 + .1 * math.exp(-y / 2 if y > 0 else 0) - .17 * math.exp(-((y - 2.5) / 1.0) ** 2) - .3 * t ** 1.25 + nha * math.sin(t * 5)
        hang.append((y, co))
    for i in range(1, nd + 1):
        g = i / nd * H
        hang.append((h * vai + (h * (1 - vai)) * math.sin(g) ** .9, (1 - .3 * vai ** 1.25 + nha * math.sin(vai * 5)) * max(.02, math.cos(g) ** .7)))
    P = np.zeros((len(hang), nu, 3))
    for i, (y, co) in enumerate(hang):
        q = np.stack([np.sin(a) * rx, 0 * a + y * .3, np.cos(a) * rz], 1)
        n = (nhieu(q, 4.6, hat) - .5) * 1.25 + (nhieu(q * (1, .15, 1), 1.5, hat + 1) - .5) * .4 + (np.round(nhieu(q * (1, 1.5, 1), 2.1, hat + 4) * 6) / 6 - .5) * .34
        khe = np.abs(np.sin(a * 2.5 + hat + (nhieu(q, 5, hat + 9) - .5) * 5)) ** .35  # khe nứt chạy dọc
        r = co * (1 + n) * (.8 + .2 * khe)
        t = max(0, y) / h
        P[i, :, 0] = np.sin(a) * rx * r + cx + nghieng[0] * t ** 1.6
        P[i, :, 2] = np.cos(a) * rz * r + cz + nghieng[1] * t ** 1.6
        P[i, :, 1] = y + (nhieu(q * 1.7 + 30, 3, hat) - .5) * (0 if i < 4 else min(3.4, h * .12)) * (.2 if i == len(hang) - 1 else 1)
    Q = P.reshape(-1, 3)
    m = len(ys)
    lv = np.repeat(np.arange(len(hang)), nu)
    s = nhieu(Q * (1, .8, 1), 2.6, hat + 12)
    phu = np.clip((lv - (m - 3)) * .4 + (s - .5) * 4, 0, 1)
    phu = np.maximum(phu, np.clip((s - .57) * 7, 0, 1) * np.clip((Q[:, 1] - 5) / 2, 0, 1) * .9)
    C = vach_mau(Q, hat, phu)
    F = [[i * nu + j, i * nu + (j + 1) % nu, (i + 1) * nu + (j + 1) % nu, (i + 1) * nu + j] for i in range(len(hang) - 1) for j in range(nu)] + [[(len(hang) - 1) * nu + j for j in range(nu)]]
    with k.o("goc.vach-da"):
        k.them(Q, F, C)
    # cây bám đỉnh, gờ và khe
    g = np.random.default_rng(hat)
    for q in range(6 if XA else 62):
        i = g.integers(m - 2, len(hang)) if q % 5 < 3 else g.integers(5 if not XA else 2, m - 1)
        cao = i >= m - 1
        ung = np.nonzero(phu[i * nu:(i + 1) * nu] > .45)[0]
        if not cao and not len(ung):
            continue
        p = P[i, g.choice(ung) if len(ung) else g.integers(nu)]
        t = g.uniform(.0, .35) if cao else .03
        x, z = p[0] * (1 - t) + (cx + nghieng[0]) * t, p[2] * (1 - t) + (cz + nghieng[1]) * t
        ro = g.uniform(.45, 1.15) * (1 if cao else .7) * (2.2 if XA else 1) * (min(rx, rz) / 5.5) ** .6
        bui(k, x, p[1] + ro * .2, z, ro, ("#405731", "#4d673a", "#5a7443", "#68804c")[q % 4], .95 if cao else .7, 1 if q % 3 else 2)


def nui1(k):  # trụ cao với hai vai
    cot_nui(k, .5, -.3, 6.9, 6.0, 36, 11, (1.2, 0))
    cot_nui(k, 7.6, 1.8, 5.0, 4.6, 22, 12, (1, .5))
    cot_nui(k, -6.6, 1.4, 4.9, 5.0, 15.5, 13, (-.6, .4))


def nui2(k):  # khối dài lưng gù như con rùa nằm
    cot_nui(k, 3.2, .3, 7.4, 6.2, 24, 21, (.6, 0), vai=.6)
    cot_nui(k, -5.8, -.4, 6.4, 5.6, 17.5, 22, (-1, 0), vai=.58)
    cot_nui(k, 11.2, .8, 3.0, 3.2, 10, 23, (.7, .3), vai=.6)


def nui3(k):  # hai ngọn song đôi nghiêng về một phía, khe hẹp ở giữa
    cot_nui(k, 3.4, -.4, 5.2, 5.5, 32, 31, (3.6, .4), vai=.68, nha=.05)
    cot_nui(k, -5.2, .5, 5.0, 5.2, 25, 32, (-.8, -.4), vai=.64, nha=.07)
    cot_nui(k, -.6, 4.6, 3.0, 2.8, 8.5, 33, (0, .5), vai=.6)


def trong_mai(k):
    """Hòn Trống Mái: hai tảng đá như đôi gà chụm đầu, thắt eo sát mặt nước."""
    for y, x, w, d, hat in (
        ([-5, .4, 2.0, 3.4, 5.2, 7.2, 9, 10.4, 11.6, 12.8, 13.9, 14.4], [-5.6, -5.5, -5.2, -5.3, -5.6, -5.4, -4.6, -3.5, -2.8, -3.0, -3.5, -3.7], [4.2, 3.6, 2.1, 2.3, 3.5, 4.0, 3.4, 2.8, 2.3, 1.6, .9, .15], [3.6, 3.1, 1.9, 2.1, 2.9, 3.1, 2.7, 2.1, 1.7, 1.3, .8, .15], 41),
        ([-5, .4, 2.0, 3.4, 4.8, 6.2, 7.6, 8.8, 9.8, 10.7, 11.2], [5.6, 5.5, 5.1, 5.2, 5.7, 5.8, 5.0, 3.9, 3.3, 3.5, 3.7], [4.4, 3.7, 2.3, 2.6, 3.9, 4.3, 3.6, 2.7, 1.9, 1.0, .15], [3.6, 3.1, 2.0, 2.3, 3.2, 3.3, 2.8, 2.1, 1.5, .8, .15], 42)):
        t = np.linspace(0, 1, 9 if XA else 26)
        s = np.linspace(0, 1, len(y))
        nu = 10 if XA else 36
        a = np.linspace(0, TAU, nu, endpoint=False)
        P = np.zeros((len(t), nu, 3))
        for i, q in enumerate(t):
            Y, X, W, D = (np.interp(q, s, v) for v in (y, x, w, d))
            B = np.stack([np.sin(a) * W + X, 0 * a + Y, np.cos(a) * D], 1)
            r = 1 + (nhieu(B, 2.6, hat) - .5) * .75 + (np.round(nhieu(B * (1, 2.2, 1), 1.5, hat + 2) * 5) / 5 - .5) * .32
            P[i] = np.stack([np.sin(a) * W * r + X, 0 * a + Y + (nhieu(B, 2, hat + 7) - .5) * .7, np.cos(a) * D * r], 1)
        Q = P.reshape(-1, 3)
        xanh = np.clip((nhieu(Q, 1.8, hat + 5) - .62) * 5, 0, 1) * (Q[:, 1] > 7) * (.4 + .6 * (np.abs(Q[:, 0]) > 4.6))
        with k.o("goc.vach-da"):
            C = vach_mau(Q, hat, xanh)
            k.them(Q, [[i * nu + j, i * nu + (j + 1) % nu, (i + 1) * nu + (j + 1) % nu, (i + 1) * nu + j] for i in range(len(t) - 1) for j in range(nu)] + [[(len(t) - 1) * nu + j for j in range(nu)]], C)
        sg = np.sign(x[0])
        for q, (u, v, w_, ro) in enumerate(((6.6, 9.3 if sg < 0 else 8.4, .3, 1.3), (7.6, 8.1 if sg < 0 else 7.4, -.6, 1.0), (5.3, 10.9 if sg < 0 else 9.4, -.2, 1.0), (4.2, 13.6 if sg < 0 else 10.6, .1, .7))):
            bui(k, sg * u, v, w_, ro)
    with k.o("goc.vach-da"):
        for x, z, r in ((-1.2, 1.6, 1.2), (1.6, -1.4, 1.4), (9.6, 1.8, 1.3), (-9.9, -1, 1.2)):
            tang_da(k, "#6d685c", x, 1.2, z, r, .8)


def buom(k, x, y, z, w, h, ry=0, c="#6d4526"):
    """Buồm cánh dơi nâu, có nan tre, hai mặt."""
    nt, nu = (2, 2) if XA else (6, 5)
    with k.tai(x, y, z, ry=ry):
        P = np.zeros((nt + 1, nu + 1, 3))
        for i in range(nt + 1):
            t = i / nt
            for j in range(nu + 1):
                u = j / nu
                r = w * (.72 + .5 * math.sin(t * 2.5 + .25))
                P[i, j] = (.18 * math.sin(u * PI) * w * .5, h * (t * .8 + u * (.02 + .24 * t)), -.25 * w + u * r)
        C = np.array([[mau(c) * (.82 + .3 * ((i + j) % 2) * .5 + .1 * j / nu) for j in range(nu + 1)] for i in range(nt + 1)])
        with k.o("goc.vai"):
            luoi(k, P[:, ::-1], C[:, ::-1])
            luoi(k, P - (.03, 0, 0), C)
        if not XA:
            for i in range(nt + 1):
                k.ong(GO2, P[i, [0, 2, 3, 5]] + (.02, 0, 0), .05, 4)
        ong(k, GO2, [(-.12, -3.2, 0), (-.12, h * 1.12, 0)], [.17, .08], 6, o=O_GO)


def du_thuyen(k):
    """Du thuyền gỗ hai tầng ba buồm nâu, dài 28 m, mũi +z, mớn nước y=0."""
    g1, g2, vang = "#6d3f22", "#8b5a32", "#c8964a"
    z = np.array([-13.5, -12, -8, -2, 4, 9, 12, 14.2])
    w = np.array([2.9, 3.4, 3.7, 3.8, 3.7, 3.0, 1.7, .15])
    m = np.array([2.9, 2.6, 2.2, 2.0, 2.05, 2.5, 3.1, 3.7])
    v = [(-1.2, .55), (0, .86), (1, .97), (None, 1.0)]
    if XA:
        z, w, m = z[[0, 2, 4, 6, 7]], w[[0, 2, 4, 6, 7]], m[[0, 2, 4, 6, 7]]
    with k.o(O_GO):
        for s in (1, -1):
            P = np.array([[(s * w[i] * f, m[i] if y is None else y, z[i]) for i in range(len(z))] for y, f in v])
            C = np.array([[mau(("#3a2417", g1, g1, g2)[j]) for _ in z] for j in range(4)])
            luoi(k, P[:, ::-1] if s > 0 else P, C)
        k.them([(-w[0] * .55, -1.2, z[0]), (w[0] * .55, -1.2, z[0]), (w[0], m[0], z[0]), (-w[0], m[0], z[0])], [[3, 2, 1, 0]], g1)
        L = len(z)
        k.them([(x * q, y - .25, zz) for q in (-1, 1) for x, y, zz in zip(w, m, z)], [[i + 1, i, L + i, L + i + 1][::-1] for i in range(L - 1)], "#a0713f")
    if not XA:
        for s in (1, -1):
            k.ong(vang, [(s * (a + .04), b, c_) for a, b, c_ in zip(w, m, z)], .09, 5)
            k.ong("#e2d5b8", [(s * (a * .97 + .05), .95, c_) for a, c_ in zip(w[:-1], z[:-1])], .05, 4)
    # tầng một: khoang ngủ
    hop(k, g2, 0, 1.7, -2.2, 6.2, 2.7, 18.4, o=O_GO)
    hop(k, vang, 0, 4.4, -2.0, 7.3, .16, 20.6, o=O_GO, day=True)
    # tầng hai: nhà hàng
    hop(k, g2, 0, 4.5, -3.2, 5.6, 2.4, 13.4, o=O_GO)
    hop(k, vang, 0, 6.9, -2.8, 6.8, .16, 17, o=O_GO, day=True)
    for y0, X, n, a, b in ((2.35, 3.13, 9, -10.6, 6.2), (5.1, 2.83, 7, -9.0, 2.6)):
        for s in (1, -1):
            if XA:
                with k.o("den.kinh"):
                    tam(k, "#5b5a48", s * X, y0 + .65, (a + b) / 2, b - a, 1.1, ry=s * H)
                continue
            for i in range(n):
                u = a + (b - a) * i / (n - 1)
                o_vom(k, "#4a2c1a", s * (X - .01), y0 - .12, u, 1.36, 1.56, ry=s * H, o=O_GO)
                o_vom(k, "#e0b468", s * (X + .02), y0, u, 1.12, 1.3, ry=s * H, o="sang" if (i * 7 + s) % 3 else "den.kinh")
                hop(k, "#4a2c1a", s * (X + .03), y0, u, .05, 1.3, .06, o=O_GO)
    for zz in (7.02, 3.52):  # cửa trước
        cua(k, 0, 2.0 if zz > 5 else 4.6, zz, 1.7, 2.1, c="#5a321c")
        for s in (1, -1):
            cua_so(k, s * 1.9, 3.3 if zz > 5 else 5.85, zz, 1.0, 1.1, canh=False)
    # lan can ba tầng
    for y0, X, a, b in ((4.56, 3.55, -12.1, 8.2), (7.06, 3.3, -11.1, 5.5)):
        for s in (1, -1):
            lan_can(k, (s * X, a), (s * X, b), y0, .9, 1.5, g2, O_GO, 3, .06)
        for q in (a, b):
            lan_can(k, (-X, q), (X, q), y0, .9, 1.5, g2, O_GO, 3, .06)
    for s in (1, -1):
        for zz in (-11.2, -6, 5, 8.0):
            chi(k, GO2, s * 3.4, 4.5 if zz < 4 or zz > 6 else 4.5, zz, .14, 2.4 if zz < 5.4 else .1, .14, o=O_GO)
    if not XA:  # ghế nằm, mái che boong nắng
        for i in range(6):
            x, zz = (-1.7, 1.7)[i % 2], 4.2 - (i // 2) * 1.5
            hop(k, "#d9c8a0", x, 7.3, zz, .8, .12, 1.2, o="goc.vai")
            hop(k, "#d9c8a0", x, 7.3, zz - .7, .8, .12, .7, o="goc.vai", rx=-.7)
        for i in range(5):
            den_long(k, 0, 6.35, -10.7 + i * .01 + i * 3.4 if i else 4.6, .2)
        k.ong("#c9b48a", [(0, 3.9, 12.6), (0, 6.6, 7.8)], .03, 3)
        for x in (-1.2, 1.2):  # neo và chậu cây mũi tàu
            bui(k, x, 2.9, 9.0, .5)
    mai(k, O_TRANH, "#a88a54", 9.4, 5.6, 6.4, 3.2, 3.6, 1.0, 0, z=-7.6, nt=2, nu=3, day=.1)
    for s in (1, -1):
        for zz in (-10.4, -4.8):
            cot(k, GO2, s * 2.4, 7.05, zz, 2.4, .08, da=False, n=5)
    buom(k, 0, 10.0, 7.4, 4.6, 9.6)
    buom(k, 0, 9.6, -.6, 5.6, 11.4, c="#744c2b")
    buom(k, 0, 10.8, -11.4, 3.6, 7.0, c="#623d22")
    for zz, y in ((7.4, 2.4), (-.6, 6.9), (-11.4, 4.5)):
        ong(k, GO2, [(-.12, y, zz), (-.12, 10.2, zz)], .19, 6, o=O_GO)
    ong(k, GO2, [(0, 3.3, 13.2), (0, 4.8, 17.2)], [.14, .06], 6, o=O_GO)


def nha_noi(k):
    """Bè cá làng chài: sàn gỗ trên phao, nhà ván mái tôn, bốn ô lồng lưới. 11 x 9 m."""
    sam, van = "#6d5a45", "#93795a"
    X = [-5.4, -2.6, .3, 5.4]
    if XA:
        hop(k, van, 0, .28, -2, 11, .2, 4.8, o=O_GO)
        for zz in (.4, 4.3):
            hop(k, van, 0, .28, zz, 11, .16, .6, o=O_GO)
        for x in (-5.3, -1.6, 2, 5.3):
            hop(k, van, x, .28, 2.4, .5, .16, 4.2, o=O_GO)
        for s in (-4.4, 4.4):
            hop(k, "#4f7f9a", 0, -.35, s, 10, .6, .7)
    else:
        for i in range(22):
            hop(k, (van, "#86694c", "#a08663")[i % 3], -5.25 + i * .5, .3, -2.05, .47, .1, 4.9, o=O_GO, day=True, lech=.1)
        for zz in (.35, 2.35, 4.35):
            hop(k, van, 0, .28, zz, 11.2, .1, .62, o=O_GO, day=True, lech=.1)
        for x in (-5.3, -1.75, 1.8, 5.3):
            hop(k, "#86694c", x, .3, 2.4, .56, .1, 4.4, o=O_GO, day=True, lech=.1)
        for x in (-5.3, -1.75, 1.8, 5.3):
            hop(k, sam, x, .14, 0, .16, .16, 9.2, o=O_GO)
        for i in range(8):  # phao xanh
            for zz in (-4.2, -2.1, .35, 4.35):
                with k.tai(-4.9 + i * 1.4, -.1, zz):
                    with k.o("goc"):
                        k.tien(("#3f6f9a", "#44789c", "#8f9a98")[(i * 3 + int(zz * 2)) % 3], [(-.36, .32), (-.3, .4), (.18, .4), (.24, .3)], 7, lech=.1)
        for cx in (-3.5, 0, 3.55):  # miệng lồng: lưới xanh sẫm chìm dưới nước, cọc lưới
            for zz in (1.35, 3.35):
                k.them([(cx - 1.4, .02, zz + .72), (cx + 1.4, .02, zz + .72), (cx + 1.4, .02, zz - .72), (cx - 1.4, .02, zz - .72)], [[0, 1, 2, 3]], "#1f3f3f")
                for s in (1, -1):
                    k.ong("#58736a", [(cx - 1.42, .42, zz + s * .72), (cx, .3, zz + s * .72), (cx + 1.42, .42, zz + s * .72)], .035, 3)
    # nhà ván
    with k.tai(.6, .4, -2.3):
        hop(k, "#6f8f86", 0, 0, 0, 5.6, 2.3, 3.4, o=O_GO)
        for i in range(0 if XA else 14):
            hop(k, "#5f7f78", -2.7 + i * .415, .02, 1.71, .05, 2.26, .04, o=O_GO)
        mai2(k, "goc.ton", "#7e8f96", 2.3, 5.6, 3.4, .95, nho=.45, day=.06, hoi=O_GO, c_hoi="#66857d", nt=1)
        cua(k, -.3, 0, 1.75, 1.0, 1.95, c="#7a4f35")
        cua_so(k, 1.6, 1.3, 1.74, .9, .8, c="#c9c2ae", canh=False)
        cua_so(k, -1.9, 1.3, 1.74, .8, .8, c="#c9c2ae", canh=False)
        cua_so(k, 2.83, 1.3, 0, .9, .8, H, c="#c9c2ae", canh=False)
        hop(k, "#8a4a3a", 0, 1.98, 2.35, 5.4, .05, 1.5, o="goc.ton", rx=.16, day=True)
        for x in (-2.5, 2.5):
            chi(k, sam, x, 0, 2.95, .09, 1.9, .09, o=O_GO)
    if not XA:
        with k.o("goc"):  # thùng nước, can, giỏ
            k.tien("#3f7fa0", [(.4, .42), (.95, .42), (1.0, .36)], 9, tam=(-4.3, -3.6))
            k.tien("#3f7fa0", [(.4, .42), (1.3, .42), (1.35, .36)], 9, tam=(-3.3, -3.8))
        with k.o(O_TRANH):
            k.tien("#a88650", [(.4, .3), (.75, .42), (.74, .34), (.5, .28)], 8, dau=False, tam=(-3.6, -1.2))
        ong(k, "#c8b48a", [(-5.2, 2.3, -4), (-3.6, 2.1, -2.4), (-2.3, 2.3, -1)], .015, 3)
        ong(k, sam, [(-5.2, .35, -4), (-5.2, 2.4, -4)], .05, 5)
        for i, c in enumerate(("#b5574a", "#dcd6c4", "#4f7395", "#c79a4c")):
            hop(k, c, -4.8 + i * .52, 1.55, -3.55 + i * .55, .42, .62, .03, o="goc.vai", ry=-.8)
        for i in range(3):  # lưới vắt
            k.ong("#3f6b5f", [(4.2, .5 + i * .08, -4.2 + i * .3), (4.7, .75 + i * .06, -3.6 + i * .3), (5.1, .5, -3.0 + i * .3)], .14, 5)
        # thuyền nan buộc cạnh bè
        with k.tai(6.9, -.05, .4, ry=.06):
            vo(k, "#5a4634", [(-2.3, .1, .25, .5), (-1.4, .52, -.1, .42), (0, .66, -.16, .38), (1.4, .52, -.1, .42), (2.3, .1, .25, .5)], n=2.6, canh=10)
            hop(k, "#2f241b", 0, .33, 0, .9, .06, 3)
            for zz in (-.9, .9):
                hop(k, van, 0, .38, zz, 1.1, .05, .3, o=O_GO)
    den_long(k, 2.9, 1.9, .3, .14, "#e8d9a8")


# ---------- SA PA, FANSIPAN ----------
def ngo(k, x, y, z, n=3):
    """Chùm ngô treo hiên."""
    if XA:
        return
    with k.o("goc"):
        for i in range(n):
            a = i * 2.2
            k.tien(("#d99f2e", "#e3b344", "#c98a26")[i % 3], [(y - .42, .02), (y - .3, .06), (y - .08, .06), (y, .02)], 5, dau=False, tam=(x + math.cos(a) * .07, z + math.sin(a) * .07))


def cui(k, x, z, L, h, ry=0):
    """Đống củi xếp."""
    if XA:
        return
    with k.tai(x, 0, z, ry=ry), k.o(O_GO):
        n = int(L / .22)
        for j in range(int(h / .2)):
            for i in range(n):
                hop_nhe(k, ("#8a6a48", "#a98a62", "#74583c")[(i * 2 + j) % 3], -L / 2 + (i + .5) * L / n, .12 + j * .2, 0, .19, .17, .8, lech=.12)


def nha_trinh_tuong(k):
    """Nhà trình tường của người Hà Nhì, Mông: tường đất nện, móng đá, mái ngói âm dương, ngô treo hiên."""
    tuong(k, XAM, 0, 0, 0, 9.0, .6, 6.8, o=O_DA, reu=.8)
    tuong(k, "#bd8f58", 0, .5, -.2, 8.4, 2.9, 5.8, o="goc.dat", reu=.25, bat=.12, c2="#6d5a3c")
    if not XA:  # ngấn khuôn đất nện
        for i in range(4):
            hop(k, "#9a7244", 0, 1.1 + i * .6, -.2, 8.32 - i * .05, .035, 5.74 - i * .05, o="goc.dat")
    mai2(k, O_NGOI, "#5f564c", 3.4, 8.4, 5.8, 2.35, z=-.2, nho=.85, bo="#8d877a", hoi="goc.dat", c_hoi="#ad8250")
    if not XA:
        for s in (1, -1):  # xà đòn tay thò ra hồi nhà
            for y, z in ((3.35, 2.6), (3.35, -3.0), (4.5, 1.3), (4.5, -1.7)):
                hop(k, GO2, s * 4.6, y, z, .9, .14, .14, o=O_GO)
    cua(k, 0, .55, 2.68, 1.3, 2.1, c="#6a4329")
    for x in (-2.6, 2.6):
        cua_so(k, x, 2.0, 2.66, .8, .75, c=GO, sang=1)
    cua_so(k, -4.12, 2.0, -.2, .7, .7, -H, c=GO)
    hop(k, XAM2, 0, 0, 3.5, 3.4, .3, .9, o=O_DA)
    for x in (-3.5, -1.3, 1.3, 3.5):
        cot(k, GO, x, .1, 3.35, 2.9, .09, da=False, n=5)
    chi(k, GO2, 0, 2.9, 3.35, 7.6, .12, .12, o=O_GO)
    for i in range(9):
        ngo(k, -3.2 + i * .8, 2.9, 3.35, 2 + i % 2)
    cui(k, -2.9, 3.05, 1.6, .8)
    if not XA:
        with k.o(O_TRANH):
            k.tien("#b0905a", [(.3, .3), (.75, .4), (.74, .33), (.5, .25)], 8, dau=False, tam=(1.9, 3.1))


def nha_san(k, w=8.0, d=5.6, san=2.0, tranh=True, khau=False, det=True):
    """Nhà sàn gỗ: cột kê đá, sàn ván, vách ván, hiên lan can, cầu thang."""
    for x in np.linspace(-w / 2 + .3, w / 2 - .3, 2 if XA else 4):
        for z in (-d / 2 + .2, d / 2 - .3) if XA else (-d / 2 + .2, 0, d / 2 - .3):
            cot(k, GO2, x, 0, z, san, .13, n=6)
    hop(k, "#7d5a3a", 0, san, 0, w + .3, .16, d + .3, o=O_GO, day=True)
    y = san + .16
    zt = d / 2 - 1.35  # mặt vách trước, chừa hiên
    dv = zt + d / 2 - .15
    hop(k, "#8a623c", 0, y, zt - dv / 2, w - .5, 2.2, dv, o=O_GO)
    if not XA:
        for i in range(int(w / .55)):
            u = -w / 2 + .5 + i * .55
            hop(k, "#5f4028", u, y, zt + .02, .05, 2.2, .05, o=O_GO)
        for s in (1, -1):
            for i in range(int(dv / .7)):
                hop(k, "#5f4028", s * (w / 2 - .24), y, zt - .35 - i * .7, .05, 2.2, .05, o=O_GO)
    cua(k, 0, y, zt + .06, 1.15, 1.95, c="#5a3a24")
    for x in (-w * .29, w * .29):
        cua_so(k, x, y + 1.2, zt + .06, .95, .85, c=GO2, sang=1)
    for s in (1, -1):
        cua_so(k, s * (w / 2 - .23), y + 1.2, -.6, .85, .8, s * H, c=GO2, canh=False)
    # hiên
    zr = d / 2 + .02
    xt = w / 2 - 1.5
    lan_can(k, (-w / 2, zr), (xt - .65, zr), y, .8, 1.1, GO, O_GO, 2, .055)
    lan_can(k, (xt + .65, zr), (w / 2, zr), y, .8, 1.1, GO, O_GO, 2, .055)
    for s in (1, -1):
        lan_can(k, (s * w / 2, zr), (s * w / 2, zt), y, .8, 1.1, GO, O_GO, 2, .055)
    if not XA:
        for x in np.linspace(-w / 2 + .15, w / 2 - .15, 4):
            hop(k, GO2, x, y, zr - .08, .13, 2.25, .13, o=O_GO)
        n = 7
        for i in range(n):  # thang
            hop(k, GO3, xt, y * (i + .6) / n, zr + (n - i) * .26, 1.15, .08, .27, o=O_GO, day=True, lech=.1)
        for s in (1, -1):
            k.ong(GO2, [(xt + s * .6, 0, zr + n * .27), (xt + s * .6, y, zr)], .07, 4)
            k.ong(GO, [(xt + s * .6, .9, zr + n * .27), (xt + s * .6, y + .85, zr)], .035, 4)
            k.ong(GO, [(xt + s * .6, 0, zr + n * .27), (xt + s * .6, .95, zr + n * .27)], .04, 4)
    else:
        hop(k, GO3, xt, 0, zr + .9, 1.2, y * .5, 1.8, o=O_GO)
    ym = y + 2.2
    if tranh:
        mai(k, O_TRANH, "#9a8258", ym, w + 1.5, d + 1.5, w * .55, .25, 2.7, 0, vong=1.05, nt=3, nu=6, day=.28, loang=.2)
        hop(k, "#77633e", 0, ym + 2.62, 0, w * .55 + .5, .24, .5, o=O_TRANH)
        if not XA:
            for i in range(5):
                x = (i / 4 - .5) * w * .5
                k.ong(GO2, [(x - .1, ym + 2.45, .5), (x, ym + 2.98, 0), (x + .1, ym + 3.05, -.1)], .035, 3)
                k.ong(GO2, [(x - .1, ym + 2.45, -.5), (x, ym + 2.98, 0), (x + .1, ym + 3.05, .1)], .035, 3)
    else:
        # mái ngói âm dương, có mái chái che hiên
        mai2(k, O_NGOI, "#5b534b", ym, w - .3, d, 2.3, nho=.75, bo="#8d877a", hoi=O_GO, c_hoi="#7c5736", nt=2)
    if khau and not XA:  # khau cút của người Thái: hai thanh gỗ bắt chéo đầu hồi
        for s in (1, -1):
            for q in (1, -1):
                k.ong(GO2, [(s * (w * .275 + .2), ym + 2.1, q * .55), (s * (w * .275 + .3), ym + 2.9, -q * .12), (s * (w * .275 + .3), ym + 3.5, -q * .5), (s * (w * .275 + .3), ym + 3.6, -q * .2)], [.07, .07, .05, .03], 4, )
    if det:
        cui(k, -w * .22, -.4, 2.0, 1.0)
        for i in range(6):
            ngo(k, -w / 2 + .5 + i * .62, ym - .05, zr + .05, 2)
        if not XA:  # khung vải, váy phơi thổ cẩm
            k.ong(GO, [(-w / 2 + .3, 1.6, d / 2 - .3), (-.6, 1.6, d / 2 - .3)], .035, 4)
            for i, c in enumerate(("#2a3354", "#7f2f3a", "#2a3354", "#355a4a")):
                hop(k, c, -w / 2 + .8 + i * .62, .85, d / 2 - .3, .52, .74, .03, o="goc.vai", tren=(.8, 1))
                hop(k, "#c98a3c", -w / 2 + .8 + i * .62, .95, d / 2 - .28, .52, .1, .03, o="goc.vai")


def nha_tho(k):
    """Nhà thờ đá Sa Pa: tháp chuông nhô trước mặt tiền, vòm cao hai khe chuông, tường đá đẽo, mái ngói đỏ nâu."""
    da, da2, ng = "#b9ad93", "#cdc3aa", "#7d4636"
    hop(k, "#8d877a", 0, -2, -3.4, 14.6, 2.5, 27.6, o=O_DA)
    # thân và hai cánh
    tuong(k, da, 0, .4, -4.6, 9.6, 5.8, 21.6, o=O_GACH, reu=.6, o_=2)
    mai2(k, O_NGOI, ng, 6.2, 9.6, 21.6, 4.4, z=-4.6, nho=.5, bo="#a39a86", hoi=O_GACH, c_hoi=da, doc=True, nt=2)
    tuong(k, da, 0, .4, -9.0, 14.2, 5.0, 6.4, o=O_GACH, reu=.6, o_=2)
    mai2(k, O_NGOI, ng, 5.4, 14.2, 6.4, 3.6, z=-9.0, nho=.4, bo="#a39a86", hoi=O_GACH, c_hoi=da, nt=2)
    # hậu cung bán nguyệt
    with k.o(O_GACH):
        k.tien(da, [(.4, 3.6), (5.0, 3.6)], 5 if XA else 9, dau=False, tam=(0, -15.2), cung=(H, 3 * H))
    with k.o(O_NGOI):
        k.tien(ng, [(4.9, 4.0), (7.6, .1)], 5 if XA else 9, dau=False, tam=(0, -15.2), cung=(H, 3 * H))
    # tháp chuông
    with k.tai(0, 0, 8.2):
        tuong(k, da2, 0, .4, 0, 5.4, 15.2, 5.0, o=O_GACH, reu=.45, o_=1.8)
        with k.o(O_GACH):  # chóp đầu hồi bốn mặt
            for m in range(4):
                a, b = (2.7, 2.5) if m % 2 == 0 else (2.5, 2.7)
                V = (xoay(0, m * H) @ np.array([(-a, 15.6, b), (a, 15.6, b), (0, 18.9, b)]).T).T
                k.them(V, [[0, 1, 2]], da2)
        with k.o(O_NGOI):
            q = [(-2.85, 15.45), (0, 19.05), (2.85, 15.45)]
            for m in range(4):
                b = 2.72 if m % 2 == 0 else 2.92
                for (x0, y0), (x1, y1) in zip(q[:-1], q[1:]):
                    f = 1 if m % 2 == 0 else 2.7 / 2.85
                    V = [(x0 * f, y0, b), (x1 * f, y1, b), (0, 19.05, 0)]
                    k.them((xoay(0, m * H) @ np.array(V).T).T, [[0, 1, 2]], ng)
        for s in (1, -1):  # trụ ốp góc tháp
            for q in (1, -1):
                tuong(k, da2, s * 2.55, .4, q * 2.35, .9, 13.6, .9, o=O_GACH, o_=2.4, bat=.12)
        for m in range(4):  # hốc vòm cao hai khe chuông
            b = 2.52 if m % 2 == 0 else 2.72
            with k.tai(0, 0, 0, ry=m * H):
                o_vom(k, mau(da) * .72, 0, 7.0 if m else 6.4, b, 3.0, 8.0 if m else 8.6, o=O_GACH)
                if XA:
                    with k.o("goc"):
                        tam(k, "#2f2b26", 0, 10.4, b + .03, 1.5, 5.4)
                    continue
                for s in (1, -1):
                    o_vom(k, "#2c2824", s * .62, 7.6, b + .03, .74, 6.2)
                    for i in range(8):
                        hop(k, "#74705f", s * .62, 7.7 + i * .68, b + .03, .74, .1, .16, o=O_DA, rx=.4)
                P = [(math.cos(a) * 1.56, 13.5 + math.sin(a) * 1.56, b + .05) for a in np.linspace(0, PI, 9)]
                k.ong(da2, [(1.56, 6.9, b + .05)] + P + [(-1.56, 6.9, b + .05)], .11, 4)
        with k.o(O_DA):
            hop_nhe(k, "#cfc8b4", 0, 19.4, 0, .5, .8, .5)
            hop_nhe(k, "#d9d4c4", 0, 20.5, 0, .16, 1.8, .16)
            hop_nhe(k, "#d9d4c4", 0, 20.75, 0, 1.0, .16, .16)
        # hiên cổng
        vom(k, da2, 0, .4, 3.7, 5.0, 3.9, 2.5, 3.4, 2.4, o=O_GACH)
        mai2(k, O_NGOI, ng, 4.2, 5.0, 2.4, 2.4, z=3.7, nho=.35, bo="#a39a86", hoi=O_GACH, c_hoi=da2, doc=True, nt=1)
        cua(k, 0, .45, 2.56, 2.0, 2.9, c="#5d3a24")
        bac(k, 0, .45, 4.95, 5.6, 3)
    # cửa sổ kính vòm, trụ ốp tường
    for s in (1, -1):
        for i, z in enumerate((3.6, .4, -2.8, -13.4)):
            o_vom(k, da2, s * 4.82, 1.9, z, 1.5, 3.1, ry=s * H, o=O_GACH)
            o_vom(k, ("#5f7fa0", "#a8703c", "#4f7f68")[i % 3], s * 4.85, 2.05, z, 1.1, 2.75, ry=s * H, o="den.kinh")
            if not XA:
                hop(k, da, s * 4.95, .4, z + 1.6, .5, 4.6, .7, o=O_GACH, tren=(.5, .9))
        o_vom(k, da2, s * 7.13, 1.6, -9, 2.0, 3.6, ry=s * H, o=O_GACH)
        o_vom(k, "#7a6f9a", s * 7.16, 1.8, -9, 1.5, 3.2, ry=s * H, o="den.kinh")
        for z in (5.4,):  # cửa sổ mặt tiền hai bên tháp
            o_vom(k, "#5f7fa0", s * 3.75, 2.0, 6.23, .9, 2.4, o="den.kinh")
        for x in (3.6, 6.4):
            if not XA:
                bui(k, s * x, .9, 8.8 + (x > 5) * -1.4, .75, "#3f6a34")


def dam_may_da(k, n, r0, r1, y=0):
    for i in range(n):
        a, d = R.uniform(0, TAU), R.uniform(r0, r1)
        tang_da(k, ("#7f7d74", "#6b6a62", "#949084")[i % 3], math.cos(a) * d, y + .1, math.sin(a) * d, R.uniform(.35, .9))


def cot_co(k):
    """Đỉnh Fansipan: bệ đá ba cấp, cột cờ 25 m, chóp inox tam giác trên mỏm đá."""
    for i, (r, y0, y1) in enumerate(((5.7, -1.0, 1), (4.7, 1, 2), (3.7, 2, 3))):
        with k.o(O_KHOI):
            k.tien(("#8f8c84", "#9b978d", "#a8a499")[i], [(y0, r * 1.02), (y1 - .16, r), (y1 - .16, r + .1), (y1, r + .1)], 8 if XA else 24, dau=True)
    # đế cột: đài vuông ốp đá, phù điêu mặt trống đồng khái quát
    hop(k, "#8a3a30", 0, 3, 0, 2.6, .5, 2.6, o=O_SAN)
    hop(k, "#b9b3a4", 0, 3.5, 0, 2.1, 2.0, 2.1, o=O_SAN, tren=(.88, .88))
    hop(k, "#8a3a30", 0, 5.5, 0, 2.2, .22, 2.2, o=O_SAN)
    for m in range(0 if XA else 4):
        with k.tai(0, 0, 0, ry=m * H), k.o(O_KL):
            for r in (.72, .5, .26):
                k.vanh("#b08a45", 0, 4.45, 1.0 - .02, r, .035, rx=H - .06, canh=16, ngang=4)
    with k.o(O_KL):
        k.tien("#dfe3e4", [(5.6, .26), (6.0, .2), (15, .15), (24.8, .09)], 5 if XA else 10)
        if not XA:
            k.cau("#d8ac3c", 0, 25, 0, .2, muc=2)
            k.ong("#8d9291", [(.22, 6, 0), (.14, 24.6, 0)], .012, 3)
    # bậc đá bốn phía
    for m in (0, 1, 3):
        with k.tai(0, 0, 0, ry=m * H):
            if XA:
                hop(k, XAM2, 0, 0, 5.4, 2.4, .7, 2.4, o=O_DA)
                continue
            for r, y in ((5.8, 0), (4.8, 1), (3.8, 2)):
                for i in range(4):
                    hop(k, XAM2, 0, y - .3, r + .02 + i * .27, 2.4, 1.05 - i * .25 + .02, .3, o=O_DA)
    if not XA:
        for i in range(24):
            a = i * TAU / 24 + TAU / 48
            if min(abs((a - q * H + PI) % TAU - PI) for q in (0, 1, 3)) < .3:
                continue
            with k.o(O_DA):
                k.tien("#b4afa2", [(1, .09), (1.85, .08), (1.95, .11)], 5, tam=(math.sin(a) * 5.55, math.cos(a) * 5.55))
        for i in range(3):
            pass
    # mỏm đá và chóp inox phía tây nam
    with k.tai(-6.4, 0, 6.2, ry=.5):
        with k.o("goc.vach-da"):
            for x, z, r in ((0, 0, 1.7), (1.6, -.9, 1.2), (-1.6, .6, 1.3), (.6, 1.6, .9), (-.9, -1.5, 1.0)):
                tang_da(k, "#858177", x, .1, z, r, .55, 3)
        hop(k, "#9d998c", 0, .3, 0, 1.9, 1.3, 1.9, o=O_KHOI)
        with k.o(O_KL):
            V = [(math.sin(a) * .85, 1.62, math.cos(a) * .85) for a in (0, TAU / 3, 2 * TAU / 3)] + [(0, 3.1, 0)]
            k.them([V[i] for f in ((0, 1, 3), (1, 2, 3), (2, 0, 3)) for i in f], [[0, 1, 2], [3, 4, 5], [6, 7, 8]], "#ffffff")
            if not XA:
                for i in range(3):
                    k.ong("#eef1f2", [V[i], V[3]], .03, 4)
                    k.ong("#eef1f2", [V[i], V[(i + 1) % 3]], .03, 4)
                for i in range(3):  # ngôi sao nhỏ mỗi mặt
                    p = (np.array(V[i]) + V[(i + 1) % 3] + V[3]) / 3
                    k.cau("#b5392c", *(p * (1.03, 1, 1.03)), .09, muc=1)
    if not XA:
        with k.o("goc.vach-da"):
            dam_may_da(k, 12, 7.4, 10.5, -.1)
        for i in range(8):  # trúc lùn, đỗ quyên
            a = R.uniform(0, TAU)
            bui(k, math.cos(a) * 9.2, .3, math.sin(a) * 9.2, R.uniform(.5, .9), ("#5f7a3c", "#6d8346", "#a8566a")[i % 3])


def chua(k):
    """Kim Sơn Bảo Thắng khái quát: nền đá xanh, cột lim, cửa bức bàn, hai tầng mái ngói đỏ nâu."""
    ng, bo = "#6d3a2c", "#8d7a66"
    tuong(k, "#86867c", 0, 0, 0, 18, 1, 13, o=O_DA, reu=.7)
    bac(k, 0, 1, 6.5, 6.4, 5, sau=.32)
    for s in (1, -1):
        chi(k, XAM2, s * 3.45, 0, 7.2, .4, 1.15, 1.8, o=O_DA, tren=(1, .5))
        lan_can(k, (s * 3.7, 6.2), (s * 8.8, 6.2), 1, .85, 1.7, "#9a978b", O_DA, 2, .13)
        lan_can(k, (s * 8.8, 6.2), (s * 8.8, -6.2), 1, .85, 2.0, "#9a978b", O_DA, 2, .13)
    tuong(k, "#8d8a80", 0, 1, -1.2, 13.6, 3.9, 7.6, o=O_DA, reu=.35)
    for x in (-6.9, -4.2, -1.5, 1.5, 4.2, 6.9):
        cot(k, "#5e3322", x, 1, 4.6, 4.2, .24, n=8)
    for x in (-5.5, -2.8, 0, 2.8, 5.5):
        cua(k, x, 1.05, 2.66, 2.4, 3.1, c="#6e3a24", canh=1 if XA else 4)
        if not XA:
            for i in range(4):
                with k.o("sang"):
                    tam(k, "#c08a4a", x - .9 + i * .6, 3.35, 2.8, .42, 1.1)
                for j in range(3):
                    hop(k, "#4a2718", x - .9 + i * .6, 2.95 + j * .35, 2.8, .46, .05, .03, o=O_GO)
    hop(k, "#5e3322", 0, 5.0, 4.6, 14.6, .34, .3, o=O_GO)
    hop(k, "#4a2c1c", 0, 4.5, 4.62, 14, .5, .1, o=O_GO)
    mai(k, O_ONG, ng, 5.1, 18.6, 14.2, 11, 6.2, 2.0, 1.2, bo, cuon=1.0, r=.17, nt=4, nu=10)
    hop(k, "#7a4a30", 0, 6.9, 0, 10.6, 1.4, 5.8, o=O_GO)
    for i in range(0 if XA else 9):
        with k.o("sang"):
            tam(k, "#b98848", -4.6 + i * 1.15, 7.65, 2.92, .7, .8)
    y = mai(k, O_ONG, ng, 8.2, 13.6, 8.6, 7.4, .2, 2.9, 1.1, bo, cuon=1.0, r=.17, nt=4, nu=10)
    if not XA:  # đầu nóc cuốn, bánh xe pháp
        for s in (1, -1):
            k.ong(bo, [(s * 3.6, y + .1, 0), (s * 4.2, y + .5, 0), (s * 4.3, y + 1.0, 0), (s * 3.95, y + 1.15, 0)], [.18, .15, .1, .04], 5)
        with k.o(O_KL):
            k.vanh("#c79a40", 0, y + .85, 0, .5, .07, rx=H, canh=16, ngang=5)
            for i in range(4):
                a = i * PI / 4
                k.ong("#c79a40", [(math.cos(a) * .5, y + .85 + math.sin(a) * .5, 0), (-math.cos(a) * .5, y + .85 - math.sin(a) * .5, 0)], .03, 3)
        hop(k, "#7a2f22", 0, 6.0, 7.05, 3.4, .9, .12, o=O_GO, rx=.16)
        for i in range(4):
            hop(k, "#d8b25a", -1.05 + i * .7, 6.2, 7.15, .4, .48, .05, rx=.16)
        for x in (-4.2, 4.2):
            den_long(k, x, 4.2, 5.4, .34)
        with k.o(O_DA):
            k.tien("#6f6c62", [(1.0, .5), (1.25, .34), (1.6, .42), (2.0, .72), (2.1, .66), (2.0, .55)], 12, tam=(0, 5.6))


def thap(k):
    """Bảo tháp đá 11 tầng, tám cạnh, 26 m."""
    da = "#99958a"
    with k.o(O_KHOI):
        k.tien("#86837a", [(0, 4.5), (.5, 4.4), (.5, 4.0), (1.0, 3.9)], 8)
    if not XA:
        with k.o(O_DA):
            for i in range(24):
                a = i * TAU / 24
                k.la("#a9a498", (math.sin(a) * 3.4, .95, math.cos(a) * 3.4), (math.sin(a), 1.1, math.cos(a)), .75, .8, "#b9b4a6", .1, len_=(math.sin(a), 0, math.cos(a)), dot=2)
    y, r = 1.0, 3.1
    for i in range(11):
        h = 2.35 - i * .1
        n = 8
        with k.o(O_KHOI):
            k.tien(da, [(y, r), (y + h * .72, r * .97)], n, dau=False, lech=.06)
            k.tien("#7f7c72", [(y + h * .7, r * .98), (y + h * .74, r * 1.26), (y + h * .82, r * 1.28), (y + h, r * .93)], n, dau=False)
        if not XA:
            for j in range(8):
                a = (j + .5) * TAU / 8
                rr = r * math.cos(PI / 8) + .015
                if j % 2 == i % 2 or i > 8:
                    o_vom(k, "#4a463e", math.sin(a) * rr, y + .15, math.cos(a) * rr, r * .3, h * .5, ry=a)
                else:
                    with k.o(O_KHOI):
                        k.cau("#b5b0a2", math.sin(a) * rr, y + h * .3, math.cos(a) * rr, r * .1, h * .17, r * .07, muc=1)
                        k.cau("#b5b0a2", math.sin(a) * rr, y + h * .5, math.cos(a) * rr, r * .055, muc=1)
                b = j * TAU / 8
                with k.o(O_KHOI):
                    k.ong("#a8a498", [(math.sin(b) * r * 1.02, y + h * .95, math.cos(b) * r * 1.02), (math.sin(b) * r * 1.3, y + h * .84, math.cos(b) * r * 1.3), (math.sin(b) * r * 1.44, y + h * 1.0, math.cos(b) * r * 1.44)], [.07, .08, .02], 4)
        y += h
        r *= .915
    with k.o(O_KHOI):
        k.tien("#a9a599", [(y, r * .9), (y + .35, r * 1.0), (y + .5, r * .5), (y + .9, r * .62), (y + 1.4, r * .4), (y + 1.7, r * .16), (y + 3.0, .04)], 5 if XA else 10)


def phat(k):
    """Đại tượng A Di Đà bằng đồng cao 16 m, ngồi kiết già trên đài sen đá."""
    d = "#7d6236"
    with k.o(O_KHOI):
        k.tien("#8b887f", [(0, 5.4), (.7, 5.3), (.7, 4.9), (1.4, 4.7), (1.4, 5.0), (1.7, 5.0)], 8 if XA else 24)
        k.tien("#9d998d", [(1.7, 4.3), (2.4, 3.9), (3.2, 4.4)], 8 if XA else 24)
    if not XA:
        with k.o(O_KL):
            for t, (y, r, n, L) in enumerate(((1.75, 4.1, 20, 1.5), (2.3, 3.9, 20, 1.5))):
                for i in range(n):
                    a = (i + t * .5) * TAU / n
                    k.la("#6d5630", (math.sin(a) * r, y, math.cos(a) * r), (math.sin(a) * .75, 1.1, math.cos(a) * .75), L, 1.35, "#96773f", -.12, len_=(math.sin(a), 0, math.cos(a)), dot=3)
    with k.o(O_KL):
        if XA:
            k.cau(d, 0, 4.4, .5, 4.5, 1.3, 2.9, muc=2)
            k.tien(d, [(4.6, 2.9, 2.1), (7.5, 2.4, 1.6), (9.6, 3.0, 1.5), (10.5, 1.4, 1.0), (11.1, .8, .8)], 8)
            k.cau(d, 0, 12.6, .1, 1.45, 1.8, 1.5, muc=2)
            k.cau("#4f4128", 0, 14.3, 0, .8, .8, .8, muc=1)
            return
        k.nan([((0, 4.25, .7), (4.5, 1.0, 2.7), 0, d), ((-2.7, 4.5, 1.2), (1.9, 1.0, 1.7), .12, d), ((2.7, 4.5, 1.2), (1.9, 1.0, 1.7), -.12, d),
               ((0, 6.8, -.4), (2.35, 2.7, 1.75), 0, d), ((0, 9.1, -.3), (2.75, 1.45, 1.5), 0, d), ((-2.85, 8.0, -.1), (.85, 2.0, 1.0), -.12, d), ((2.85, 8.0, -.1), (.85, 2.0, 1.0), .12, d),
               ((-2.2, 6.0, 1.2), (1.35, .62, 1.2), .3, d), ((2.2, 6.0, 1.2), (1.35, .62, 1.2), -.3, d), ((0, 5.55, 2.1), (1.25, .45, .8), 0, d),
               ((0, 10.8, -.05), (.85, .9, .85), 0, d), ((0, 12.55, .15), (1.4, 1.75, 1.45), 0, d), ((0, 12.0, .9), (.85, .8, .7), 0, d), ((0, 14.25, -.05), (.85, .75, .85), 0, d),
               ((-1.42, 12.2, .05), (.17, .95, .34), 0, d), ((1.42, 12.2, .05), (.17, .95, .34), 0, d)], .17, 5, .42)
        # nét mặt: lông mày, mắt khép, mũi, môi
        toi = "#4a3a20"
        for s in (1, -1):
            k.ong(d, [(s * .2, 12.98, 1.62), (s * .55, 13.1, 1.52), (s * .95, 12.92, 1.2)], [.05, .07, .03], 4)
            k.ong(toi, [(s * .22, 12.62, 1.62), (s * .52, 12.55, 1.56), (s * .86, 12.64, 1.3)], [.03, .055, .03], 4)
        k.ong(d, [(0, 12.95, 1.6), (0, 12.3, 1.82), (0, 12.12, 1.7)], [.09, .17, .1], 5)
        k.ong("#6a5029", [(-.34, 11.78, 1.52), (0, 11.72, 1.68), (.34, 11.78, 1.52)], [.04, .09, .04], 4)
        # tóc xoắn ốc
        for i in range(150):
            t = (i + .5) / 150
            y = 1 - t * 1.05
            r = math.sqrt(max(0, 1 - y * y))
            a = i * 2.39996
            x, z = math.sin(a) * r, math.cos(a) * r
            if z > .35 and y < .62 or z > -.2 and y < .3 or y < -.02:
                continue
            k.cau("#4f4128", x * 1.45, 12.6 + y * 1.78, z * 1.5 + .12, .2, muc=1)
        for i in range(22):
            y = 1 - (i + .5) / 22
            r, a = math.sqrt(1 - y * y), i * 2.39996
            k.cau("#4f4128", math.sin(a) * r * .87, 14.25 + y * .76, math.cos(a) * r * .87 - .05, .17, muc=1)
        # nếp áo vắt chéo, vạt trước đài sen
        for q in range(5):
            u = q * .34
            k.ong("#8f7140", [(1.7 - u, 10.15 - u * .35, .75), (.9 - u * .9, 8.9 - u * .7, 1.35), (-.5 - u * .5, 7.6 - u * .55, 1.45), (-1.9, 6.7 - u * .3, 1.0)], [.05, .085, .085, .03], 4)
        for s in (1, -1):
            for q in range(4):
                k.ong("#8f7140", [(s * 3.5, 9.0 - q * .75, .1), (s * 3.45, 8.5 - q * .8, .75), (s * 2.6, 7.7 - q * .55, 1.1)], [.03, .07, .03], 4)
                k.ong("#8f7140", [(s * (4.6 - q * .2), 4.3 + q * .1, 1.5), (s * (3.0 - q * .4), 4.75 + q * .16, 3.2 - q * .3), (s * .7, 4.6 + q * .1, 3.3 - q * .3)], [.04, .08, .04], 4)


def san_chua(k):
    """Sân đá nối chùa, tháp và tượng: 43 x 28 m, lan can ba phía, lư hương, đèn đá."""
    W, D = 43, 28
    hop(k, "#8f8c82", 0, -1.4, 0, W, 1.55, D, o=O_SAN)
    if not XA:
        for i in range(9):
            for j in range(5):
                hop(k, ("#a09c90", "#969286", "#a8a497")[(i * 2 + j) % 3], -W / 2 + 2.4 + i * 4.78, .13, -D / 2 + 2.8 + j * 5.6, 4.6, .035, 5.4, o=O_SAN, lech=.05)
    lan_can(k, (-W / 2 + .3, -D / 2 + .3), (-W / 2 + .3, D / 2 - .3), .15, .95, 2.4, "#a29e92", O_DA, 2, .15)
    lan_can(k, (-W / 2 + .3, D / 2 - .3), (3, D / 2 - .3), .15, .95, 2.4, "#a29e92", O_DA, 2, .15)
    lan_can(k, (16, D / 2 - .3), (W / 2 - .3, D / 2 - .3), .15, .95, 2.4, "#a29e92", O_DA, 2, .15)
    for x, z in ((-19, 11.5), (-6, 11.5), (2, 11.5), (17.5, 11.5), (-19, -11.5)):
        if XA:
            break
        hop(k, XAM2, x, .15, z, .6, .25, .6, o=O_DA)
        hop(k, XAM2, x, .4, z, .22, 1.0, .22, o=O_DA)
        with k.o("sang"):
            hop_nhe(k, "#e2b46a", x, 1.62, z, .42, .42, .42)
        with k.o(O_DA):
            k.tien("#85827a", [(1.83, .52), (1.95, .38), (2.25, .05)], 4, tam=(x, z))


def ga_cap(k):
    """Nhà ga cáp treo: nền đá, khung thép gỗ, mái ngói cao cho dây cáp chui qua; bánh đà ngang ở tâm y=6.4."""
    tuong(k, "#8d8a80", 0, 0, 0, 13, .8, 10, o=O_DA, reu=.5)
    bac(k, 0, .8, 5, 5, 4, sau=.3)
    for s in (1, -1):
        for z in (-4.2, 0, 4.2):
            hop(k, "#5b4231", s * 5.9, .8, z, .42, 6.6, .42, o=O_GO)
            chi(k, "#8d8a80", s * 5.9, .8, z, .8, 1.1, .8, o=O_DA, tren=(.8, .8))
            chi(k, "#5b4231", s * 5.0, 6.2, z, 2.0, .2, .2, o=O_GO, rz=s * .7)
        hop(k, "#4b5054", s * 5.9, 7.2, 0, .4, .4, 10.4, o=O_KL)
        tuong(k, "#c9b891", s * 5.9, .8, -2.1, .3, 3.0, 3.8, o=O_VOI, reu=.4)
        with k.o("den.kinh"):
            for q in (1, -1):
                tam(k, "#6f8b92", s * 5.9 + q * .17, 2.7, -2.1, 3.0, 1.5, ry=q * H)
    for z in (-4.2, 0, 4.2):
        hop(k, "#4b5054", 0, 7.45, z, 12, .3, .3, o=O_KL)
        chi(k, "#4b5054", 0, 7.7, z, .24, 2.4, .24, o=O_KL)
    mai2(k, O_NGOI, "#74493a", 7.6, 12.6, 10.4, 3.0, nho=.9, bo="#8f887a", doc=True, nt=3)
    # bánh đà và cụm máy
    with k.o(O_KL):
        k.vanh("#5f7a72", 0, 6.4, 0, 1.85, .13, canh=8 if XA else 26, ngang=3 if XA else 6)
        k.tien("#48555a", [(6.1, .5), (6.9, .5)], 6 if XA else 10)
        for i in range(0 if XA else 6):
            a = i * TAU / 6
            k.ong("#5f7a72", [(0, 6.4, 0), (math.sin(a) * 1.8, 6.4, math.cos(a) * 1.8)], .07, 4)
        hop_nhe(k, "#5b666b", 0, 7.05, 0, 3.4, .5, 1.3, day=True)
    if not XA:
        for x in (-1.9, 1.9):
            hop(k, "#4b5054", x, 6.75, -2.6, .3, .2, 4.4, o=O_KL)
        with k.tai(4.0, .8, 2.6):  # quầy vé
            hop(k, "#8a6540", 0, 0, 0, 2.2, 1.0, 1.0, o=O_GO)
            hop(k, "#e4dcc6", 0, 1.0, 0, 2.4, .08, 1.2, o=O_GO)
            hop(k, "#8a3a2c", 0, 2.2, 0, 2.4, .4, .1, o=O_GO)
            for q in (1, -1):
                hop(k, GO2, q * 1.1, 1, 0, .08, 1.4, .08, o=O_GO)
        for z in (.6, 3.2):  # hàng rào xếp hàng
            lan_can(k, (-5, z), (-2.2, z), .8, .95, 1.4, "#8f979a", O_KL, 2, .05)
        for z in (-3.2,):
            hop(k, GO3, -4.2, 1.2, z, 2.2, .1, .5, o=O_GO)
            hop(k, GO2, -4.2, .8, z, 1.8, .4, .1, o=O_GO)
        for s in (1, -1):
            den_long(k, s * 3.6, 6.4, 4.4, .3, "#e3b35a")


# ---------- MỘC CHÂU ----------
def luong_che():
    """Luống chè dài 6,2 m: lưng tròn, mặt trên cắt phẳng, hai đầu nối liền luống kế."""
    for xa in (False, True):
        k = Khoi("luong-che-mc" + "-xa" * xa)
        n = 3 if xa else 11
        m = np.array([(-.98, 0), (-1.0, .42), (-.62, .8), (0, .9), (.62, .8), (1.0, .42), (.98, 0)]) if not xa else np.array([(-.98, 0), (-.7, .74), (.7, .74), (.98, 0)])
        P, C, N = [], [], []
        for i, x in enumerate(np.linspace(-3.15, 3.15, n)):
            mep = i in (0, n - 1)
            for z, y in m:
                g = 0 if mep or xa else 1
                q = R.uniform(-1, 1, 3) * g
                P.append((x + q[0] * .16, y * (1 + q[1] * .13), z * (1 + q[2] * .1)))
                C.append(mau("#1c2f18") if y < .1 else tron("#2c4c22", "#5f8436", np.array(np.clip(y - .15 + q[1] * .28, 0, 1))))
                N.append((q[0] * .35, .35 + y, z * .8 + q[2] * .3))
        C = np.array(C)
        N = np.array(N)
        N /= np.linalg.norm(N, axis=1, keepdims=True)
        L = len(m)
        k.them(P, [[i * L + j, i * L + j + 1, (i + 1) * L + j + 1, (i + 1) * L + j] for i in range(n - 1) for j in range(L - 1)], C, phap=N)
        k.xong(dam=0, dat=False)


def coi_xay(k):
    """Cối xay gió thành homestay: chân đá, thân vôi trắng, ban công gỗ, chóp ngói đất. Trục cánh ở y 8.6, z 2.75."""
    n = 8 if XA else 18
    with k.o(O_DA):
        k.tien("#97907f", [(-.4, 3.0), (.2, 2.95), (2.2, 2.6)], n, dau=False)
    with k.o(O_VOI):
        k.tien("#ebe3cf", [(2.2, 2.52), (4.4, 2.25), (6.6, 2.0), (8.4, 1.85)], n, dau=False)
        k.tien("#a8855a", [(8.3, 1.9), (8.42, 2.1), (8.6, 2.1)], n, dau=False)
    with k.o(O_NGOI):
        k.tien("#93553c", [(8.55, 2.35), (8.62, 2.35), (9.5, 1.55), (10.4, .75), (11.0, .12)], n)
    cua(k, 0, .1, 2.86, 1.15, 2.15, c="#6f4a2e")
    o_vom(k, "#cfc4a8", 0, 0, 2.84, 1.7, 2.75, o=O_VOI)
    for a, y in ((0, 5.6), (1.2, 3.6), (-1.2, 3.6), (PI, 3.8), (2.2, 6.6), (-2.2, 6.4), (PI, 6.8)):
        r = np.interp(y, [2.2, 4.4, 6.6, 8.4], [2.52, 2.25, 2.0, 1.85]) - .02
        cua_so(k, math.sin(a) * r, y, math.cos(a) * r, .75, 1.0, a, c="#5f7f86", canh=a != 0, sang=1)
    # ban công gỗ vòng nửa trước
    if XA:
        hop(k, GO3, 0, 4.15, 2.5, 3.6, .9, 1.2, o=O_GO)
    else:
        b = np.linspace(-1.35, 1.35, 9)
        with k.o(O_GO):
            P = [np.stack([np.sin(b) * r, 0 * b + y, np.cos(b) * r], 1) for r, y in ((2.1, 4.3), (3.4, 4.3), (3.4, 4.16), (2.1, 4.16))]
            for i in range(3):
                luoi(k, np.stack([P[i + 1], P[i]]), GO3)
        for i, q in enumerate(b):
            hop(k, GO, math.sin(q) * 3.33, 4.3, math.cos(q) * 3.33, .08, .95, .08, o=O_GO)
            if i % 2 == 0:
                k.ong(GO2, [(math.sin(q) * 2.35, 3.3, math.cos(q) * 2.35), (math.sin(q) * 3.2, 4.2, math.cos(q) * 3.2)], .06, 4)
        for y in (4.75, 5.2):
            k.ong(GO, [(math.sin(q) * 3.33, y, math.cos(q) * 3.33) for q in b], .04, 4)
        for i in range(7):
            q = -1.25 + i * .42
            bui(k, math.sin(q) * 3.42, 4.55, math.cos(q) * 3.42, .24, ("#5f8a3c", "#c9566a", "#5f8a3c")[i % 3])
        with k.o(O_GO):  # trục cánh
            k.ong(GO2, [(0, 8.6, 1.0), (0, 8.6, 2.9)], .2, 7)
        # sân, bàn ghế, hoa
        for i in range(9):
            a = .55 + i * .55
            bui(k, math.sin(a) * 3.35, .25, math.cos(a) * 3.35, R.uniform(.35, .6), ("#4f7a36", "#c9566a", "#d8b04a")[i % 3])
        for i in range(4):
            hop(k, XAM2, R.uniform(-.1, .1), -.05, 3.5 + i * .75, 1.1, .12, .55, o=O_DA, ry=R.uniform(-.2, .2))


def coi_canh():
    """Cánh cối xay: khung nan gỗ, buồm vải."""
    k = Khoi("coi-canh-mc")
    for i in range(4):
        with k.tai(0, 0, 0, rz=i * H), k.o(O_GO):
            hop_nhe(k, GO2, 0, 2.7, 0, .15, 5.4, .12)
            for j in range(9):
                hop_nhe(k, GO3, .5, 1.3 + j * .5, .02, 1.05, .05, .05)
            hop_nhe(k, GO3, 1.0, 3.3, .02, .06, 4.1, .05)
            with k.o("goc.vai"):
                hop_nhe(k, "#e4d8bb", .52, 3.3, -.02, .92, 4.0, .02, day=True)
    with k.o(O_GO):
        k.cau(GO2, 0, 0, .12, .36, .36, .3, 2)
    k.xong(dam=0, dat=False)


# ---------- MẪU SƠN ----------
TU, TU2 = "#ffffff", "#e6edf3"


def mai_tuyet(k, y, w, d, h, x=0, z=0, nho=.6, day=.42, doc=False):
    """Mái ngói gỗ phủ tuyết dày, mép tuyết tròn và băng rủ."""
    mai2(k, O_GO, "#4f3c2d", y, w, d, h, x=x, z=z, nho=nho, day=.16, doc=doc, nt=1)
    with k.tai(x, y, z, ry=H if doc else 0):
        if doc:
            w, d = d, w
        X, Z = w / 2 + nho, d / 2 + nho
        y0 = -nho * h / (d / 2) * .8
        n = 2 if XA else max(4, round(w / 1.3))
        # mặt cắt lớp tuyết: mép tròn, đỉnh mềm
        M = [(Z + .1, y0 - .05), (Z + .12, y0 + day * .7), (Z - .2, y0 + day * 1.05), (Z * .55, y0 + (h - y0) * .45 + day), (Z * .2, h - .3 + day), (0, h + day * .8)]
        if XA:
            M = [(Z + .1, y0 - .05), (Z, y0 + day), (0, h + day)]
        M = M + [(-a, b) for a, b in M[-2::-1]]
        P = np.array([[(-X - .08 + (2 * X + .16) * i / n, b + (0 if j in (0, len(M) - 1) or XA else R.uniform(-.06, .08)), a) for j, (a, b) in enumerate(M)] for i in range(n + 1)])
        luoi(k, P, TU)
        L = len(M)
        for i, dao in ((0, False), (n, True)):
            V = np.concatenate([P[i], [(P[i, 0, 0], h - .1, 0)]])
            F = [[j + 1, j, L] for j in range(L - 1)]
            k.them(V, [f[::-1] for f in F] if dao else F, TU2)
        if not XA:
            for s in (1, -1):
                for i in range(int(w * 1.6)):
                    a, u = R.uniform(.15, .5), R.uniform(-X, X)
                    k.tien("#cfe2ee", [(y0 - a, .005), (y0 + .03, .05)], 4, dau=False, tam=(u, s * (Z + .05)))


def nha_go_tuyet(k):
    """Nhà gỗ chân đá, mái tuyết dày, ống khói đá, cửa sổ hắt đèn vàng. 8.4 x 6.4 m."""
    tuong(k, "#7d7a72", 0, 0, 0, 8.4, 1.1, 6.4, o=O_DA, reu=0)
    if XA:
        hop(k, "#74492c", 0, 1.1, 0, 8.0, 2.2, 6.0, o=O_GO)
    else:
        with k.o(O_GO):
            for j in range(7):  # khúc gỗ xếp, đầu thò ở góc
                y = 1.25 + j * .31
                c = ("#7a4d2e", "#6b4128", "#85563a")[j % 3]
                for s in (1, -1):
                    k.ong(c, [(-4.35, y, s * 2.95), (4.35, y, s * 2.95)], .17, 5)
                    k.ong(c, [(s * 3.95, y + .15, -3.3), (s * 3.95, y + .15, 3.3)], .17, 5)
            hop_nhe(k, "#4f3422", 0, 2.3, 0, 7.8, 2.4, 5.8)
    hop(k, "#5f3d27", 0, 3.3, 0, 8.0, .14, 6.0, o=O_GO)
    mai_tuyet(k, 3.4, 8.0, 6.0, 2.7, nho=.55)
    with k.o(O_GO):
        for s in (1, -1):  # tường hồi ván đứng
            k.them([(s * 4.0, 3.35, s * 3.0), (s * 4.0, 3.35, -s * 3.0), (s * 4.0, 6.0, 0)], [[0, 1, 2]], "#6b4128")
    for s in (1, -1):
        cua_so(k, s * 4.03, 4.3, 0, .9, .9, s * H, c="#c9bca0", canh=False, sang=1)
        cua_so(k, s * 2.5, 2.25, 3.12, 1.15, 1.05, c="#8a3a2c", sang=1)
        cua_so(k, s * 2.2, 2.25, -3.12, 1.1, 1.0, PI, c="#8a3a2c", canh=False, sang=1)
        chi(k, TU, s * 2.5, 1.62, 3.3, 1.5, .12, .3)
    cua(k, 0, .75, 3.13, 1.2, 2.15, c="#5a2f20")
    hop(k, "#8b887f", 0, 0, 3.6, 2.4, .7, 1.0, o=O_DA)
    hop(k, TU, 0, .68, 3.6, 2.5, .1, 1.1)
    if not XA:
        hop(k, "#8b887f", 0, 0, 4.25, 2.0, .35, .4, o=O_DA)
        hop(k, TU, 0, .35, 4.25, 2.0, .06, .42)
        for s in (1, -1):
            hop(k, "#5f3d27", s * 1.15, .7, 4.0, .16, 2.3, .16, o=O_GO)
        mai_tuyet(k, 3.0, 2.3, 1.5, .8, z=3.6, nho=.2, day=.24, doc=True)
        with k.o("goc"):  # vòng lá trên cửa
            k.vanh("#33542c", 0, 2.2, 3.26, .3, .075, rx=H, canh=14, ngang=5)
            k.cau("#a8322a", 0, 1.92, 3.33, .08, muc=1)
        den_long(k, 1.0, 2.35, 4.15, .14, "#f0c060")
        cui(k, -3.1, 3.55, 1.7, .8)
        hop(k, TU, -3.1, .92, 3.55, 1.8, .14, .95)
    # ống khói đá
    tuong(k, "#83807a", 2.4, 3.6, -1.2, 1.15, 3.7, 1.0, o=O_DA, reu=0, o_=1.2)
    hop(k, "#6c6963", 2.4, 7.2, -1.2, 1.35, .16, 1.2, o=O_DA)
    hop(k, TU, 2.4, 7.34, -1.2, 1.3, .2, 1.15, tren=(.8, .8))


def biet_thu_phap(k):
    """Phế tích biệt thự Pháp: tường đá hộc hai tầng đổ nham nhở, cửa vòm trống, tuyết đọng, dây leo khô."""
    da = "#a8a396"
    hop(k, "#96918a", 0, -1.4, 0, 16.6, 1.9, 11.6, o=O_DA)
    hop(k, TU, 0, .48, 0, 16.4, .08, 11.4)

    def mat(L, tang, n, cao, D=.75, cua_=None):
        """Một mặt tường dài L gồm n gian, mỗi gian một cửa; `cao`: tầm đổ của từng gian."""
        b = L / n
        for i in range(n):
            x = -L / 2 + (i + .5) * b
            for t in range(tang):
                hh = min(3.4, cao[i] - t * 3.4)
                if hh < .5:
                    break
                w, h = (1.5, 2.55) if cua_ == i and t == 0 else (1.15, 2.35)
                y0 = .5 + t * 3.4
                if hh > 2.9:
                    vom(k, da, x, y0, 0, b, hh, w, h, D, o=O_DA, long="#6b675d")
                    if not (cua_ == i and t == 0):
                        hop(k, da, x, y0, 0, w, .85, D * .8, o=O_DA)
                        hop(k, TU, x, y0 + .85, 0, w, .1, D * .8)
                    if min(3.4, cao[i] - (t + 1) * 3.4) < .5:
                        hop(k, TU, x, y0 + hh - .02, 0, b, .18, D + .06, tren=(.96, .8))
                else:  # gian đổ, còn hai mẩu trụ lởm chởm
                    for s in (1, -1):
                        a = hh * R.uniform(.55, 1)
                        hop(k, da, x + s * b * .36, y0, 0, b * .28, a, D, o=O_DA, tren=(.8, .95))
                        hop(k, TU, x + s * b * .36, y0 + a - .03, 0, b * .23, .14, D)
    with k.tai(0, 0, 4.6):
        mat(14, 2, 5, [6.8, 6.8, 5.6, 6.8, 2.6], cua_=2)
    with k.tai(0, 0, -4.6):
        mat(14, 2, 5, [2.2, 6.8, 6.8, 4.2, 6.8])
    with k.tai(-6.7, 0, 0, ry=H):
        mat(8.6, 2, 3, [6.8, 5.0, 6.8])
    with k.tai(6.7, 0, 0, ry=H):
        mat(8.6, 2, 3, [2.4, 4.0, 6.8])
    # hồi nhà nhọn còn sót, ống khói
    with k.o(O_DA):
        for z, dao in ((.36, False), (-.36, True)):
            V = (xoay(0, H) @ np.array([(-4.3, 7.3, z), (4.3, 7.3, z), (.6, 10.2, z), (-.6, 10.3, z)]).T).T + (-6.7, 0, 0)
            k.them(V, [[3, 2, 1, 0]] if dao else [[0, 1, 2, 3]], da)
        P = (xoay(0, H) @ np.array([(-4.3, 7.3, .36), (-4.3, 7.3, -.36), (-.6, 10.3, -.36), (-.6, 10.3, .36), (.6, 10.2, .36), (.6, 10.2, -.36), (4.3, 7.3, -.36), (4.3, 7.3, .36)]).T).T + (-6.7, .02, 0)
    k.them(P, [[0, 1, 2, 3][::-1], [3, 2, 5, 4][::-1], [4, 5, 6, 7][::-1]], TU)
    tuong(k, "#7b776d", -4.6, .5, -4.1, 1.5, 10.6, 1.2, o=O_DA, reu=.1)
    hop(k, TU, -4.6, 11.05, -4.1, 1.5, .2, 1.2, tren=(.8, .8))
    bac(k, 0, .5, 5.8, 3.4, 3)
    if XA:
        return
    with k.o(O_DA):
        for i in range(26):  # đá đổ
            tang_da(k, ("#89857a", "#75716a")[i % 2], R.uniform(-7.5, 7.5), .55, R.uniform(-5.2, 5.2) if i % 3 else 6.6, R.uniform(.2, .5), .7)
    for i in range(7):  # dầm mục
        hop(k, GO2, -4 + i * 1.3, 4.0 - (i % 3) * 1.2, -.5, .22, .22, 8.2 if i % 3 == 0 else 5, o=O_GO, rx=(0, .35, -.3)[i % 3])
    for x, z, ry, n in ((-5.6, 5.02, 0, 8), (4.2, 5.02, 0, 6), (-7.12, 2.5, -H, 7), (3, -5.02, PI, 7)):  # dây leo
        for i in range(n):
            u, h = (i - n / 2) * .32, R.uniform(2, 6)
            a = np.array([(u, .5, .04), (u + R.uniform(-.3, .3), .5 + h * .5, .05), (u + R.uniform(-.5, .5), .5 + h, .04)])
            k.ong("#4d4436", (xoay(0, ry) @ a.T).T + (x, 0, z), [.05, .035, .01], 3)
            for q in range(5):
                p = (xoay(0, ry) @ (a[1] * (1 - q / 5) + a[2] * q / 5)) + (x, 0, z)
                k.cau(("#4d6236", "#6d5a34")[q % 2], *p, .17, muc=1)


def cong_mau_son(k):
    """Cổng làng Mẫu Sơn: hai trụ đá hộc, xà gỗ tròn, mái nhỏ phủ tuyết. Lọt lòng 7 m."""
    for s in (1, -1):
        tuong(k, "#85817a", s * 4.3, 0, 0, 1.6, 3.4, 1.6, o=O_DA, reu=0, bat=.12, o_=1.2)
        hop(k, TU, s * 4.3, 3.38, 0, 1.6, .24, 1.6, tren=(.75, .75))
        for q in (1, -1):
            ong(k, GO, [(s * 4.3 + q * .3, 3.3, 0), (s * 4.3 + q * .3, 5.6, 0)], .19, 7, o=O_GO)
        with k.o("sang"):
            hop_nhe(k, "#f0c468", s * 3.3, 2.9, .5, .34, .46, .34)
        chi(k, GO2, s * 3.3, 3.13, .5, .5, .08, .5, o=O_GO)
        chi(k, GO2, s * 3.5, 3.25, .5, .7, .08, .08, o=O_GO)
    for y in (4.2, 5.4):
        ong(k, GO, [(-5.6, y, 0), (5.6, y, 0)], .21, 7, o=O_GO)
    hop(k, "#6b4128", 0, 4.36, 0, 6.6, .9, .16, o=O_GO)
    if not XA:
        for q in (1, -1):
            hop(k, "#8b5a38", 0, 4.44, q * .1, 6.2, .74, .05, o=O_GO)
            for i, w in enumerate((.9, .5, 1.2, .5, .9)):
                pass
        for i in range(13):  # tua băng dưới xà
            a = R.uniform(.12, .45)
            k.tien("#cfe2ee", [(4.0 - a, .005), (4.02, .045)], 4, dau=False, tam=(-3.2 + i * .53, 0))
    mai_tuyet(k, 5.6, 10.6, 1.4, .8, nho=.4, day=.3)


# ---------- TUYÊN QUANG ----------
def cong_mac(k):
    """Cổng thành nhà Mạc: khối gạch vồ mạch vữa dày, vòm cuốn, tường hai bên cụt dần, cây bụi và rễ si trên đỉnh."""
    g = "#b08063"
    vom(k, g, 0, 0, 0, 9.0, 6.4, 3.2, 4.2, 6.4, o=O_GACH, co=.25)
    hop(k, "#7f5440", 0, 6.4, 0, 8.9, .3, 6.2, o=O_GACH)
    for s in (1, -1):  # tường chắn mái còn sót
        for i in range(5):
            h = (1.0, .65, 1.1, .4, .9)[i if s > 0 else 4 - i]
            hop(k, g, -3.5 + i * 1.75, 6.7, s * 2.75, 1.3, h, .55, o=O_GACH, lech=.12)
        for t, (L, h) in enumerate(((3.4, 5.2), (3.2, 3.6), (3.0, 1.9))):
            x = s * (4.5 + sum((3.4, 3.2, 3.0)[:t]) + L / 2)
            tuong(k, g, x, 0, 0, L, h, 3.4 - t * .5, o=O_GACH, reu=1.0, bat=.15, o_=1.3)
            if not XA:
                for i in range(4):
                    hop(k, g, x + R.uniform(-L / 2, L / 2), h - .15, R.uniform(-1, 1), R.uniform(.5, 1), R.uniform(.25, .6), R.uniform(.5, 1), o=O_GACH, ry=R.uniform(-.3, .3), lech=.15)
                    bui(k, x + R.uniform(-L / 2, L / 2), h + .15, R.uniform(-1.2, 1.2), R.uniform(.4, .8), "#5a7038")
    if XA:
        bui(k, -2, 7.4, 0, 1.8)
        bui(k, 2.4, 7.6, -.6, 1.5)
        return
    for s in (1, -1):  # biển đá trên vòm (trơn, không chữ)
        hop(k, "#a59c88", 0, 4.75, s * 3.05, 2.2, .75, .12, o=O_DA)
        for i in range(3):
            hop(k, "#6d665a", -.6 + i * .6, 4.95, s * 3.12, .34, .36, .03, o=O_DA)
    for x, z, r in ((-3.0, .4, 1.1), (-1.6, -1, .9), (2.6, .6, 1.3), (3.4, -1.2, .9), (.4, 1.2, .6), (0, -1.8, .8)):
        bui(k, x, 7.0, z, r, "#56733a", .8)
    for s, x in ((1, 2.6), (1, -3.2), (-1, -2.4)):  # rễ si buông trên mặt gạch
        for i in range(6):
            u = x + (i - 2.5) * .26
            k.ong("#6f5f4a", [(x, 6.9, s * 2.4), (u, 6.0, s * 3.03), (u + R.uniform(-.3, .3), R.uniform(3.2, 4.6), s * 3.12), (u + R.uniform(-.5, .5), R.uniform(.3, 2.6), s * 3.2)], [.1, .08, .05, .015], 4)


def dinh_tan_trao(k):
    """Đình Tân Trào: ba gian hai chái, sàn gỗ cột kê, mái lá cọ xoè thấp."""
    hop(k, "#8f8770", 0, 0, 0, 13.4, .3, 8.8, o=O_DA)
    for x in (-5.4, -3.2, -1.1, 1.1, 3.2, 5.4):
        for z in (-3.2, 3.2):
            cot(k, "#6a4a30", x, .3, z, 2.9, .17, n=7)
    if not XA:
        for x in (-3.2, -1.1, 1.1, 3.2):
            for z in (-1.2, 1.2):
                cot(k, "#5a3d28", x, .3, z, 4.4, .2, n=7)
    for s in (1, -1):
        hop(k, "#7d5a3a", s * 3.3, 1.0, 0, 4.4, .12, 6.2, o=O_GO, day=True)
        lan_can(k, (s * 1.1, 3.15), (s * 5.4, 3.15), 1.1, .6, .7, GO, O_GO, 2, .06)
        lan_can(k, (s * 5.45, -3.1), (s * 5.45, 3.1), 1.1, .6, .7, GO, O_GO, 2, .06)
    hop(k, "#7d5a3a", 0, .8, -1.8, 2.2, .12, 2.6, o=O_GO, day=True)
    hop(k, "#6b482e", 0, 1.1, -3.1, 10.6, 2.0, .1, o=O_GO)
    if not XA:  # hương án gian giữa
        hop(k, "#8a2f22", 0, .92, -2.4, 1.6, 1.1, .7, o=O_GO)
        hop(k, "#c79a40", 0, 1.9, -2.0, 1.5, .1, .1)
        with k.o(O_KL):
            k.tien("#8a6a3a", [(2.02, .16), (2.15, .24), (2.3, .22)], 8, tam=(0, -2.4))
        for s in (1, -1):
            k.ong("#c79a40", [(s * .55, 2.02, -2.4), (s * .55, 2.6, -2.4)], [.07, .03], 5)
    mai(k, O_TRANH, "#8d7a56", 3.0, 14.6, 9.8, 7.4, .3, 3.8, .35, vong=1.1, nt=4, nu=8, day=.3, loang=.22)
    hop(k, "#6d5b3a", 0, 6.7, 0, 7.8, .3, .6, o=O_TRANH)
    for i in range(0 if XA else 8):
        x = -3.4 + i * .97
        for q in (1, -1):
            k.ong(GO2, [(x, 6.5, q * .65), (x + .05, 7.15, -q * .08)], .04, 3)


def cay_da(k):
    """Cây đa cổ thụ: gốc bạnh vè, rễ phụ thành cột, tán rộng 15 m. Cao 14 m."""
    go = "#75695a"
    with k.o("goc.vo-cay"):
        for i in range(5 if XA else 11):  # thân ghép nhiều múi
            a = i * TAU / (5 if XA else 11)
            r = .62
            ong(k, mau(go) * R.uniform(.85, 1.1), [(math.cos(a) * 1.9, -.3, math.sin(a) * 1.9), (math.cos(a) * 1.0, .9, math.sin(a) * 1.0), (math.cos(a + .3) * r, 2.6, math.sin(a + .3) * r), (math.cos(a + .6) * r * .9, 5.0, math.sin(a + .6) * r * .9)], [.34, .4, .42, .34], 6)
        tan = []
        for i in range(8):
            a = i * TAU / 8 + .2
            L, y = (6.0, 4.8, 5.6, 4.4)[i % 4], (6.8, 8.6, 7.4, 9.2)[i % 4]
            p = np.array([math.cos(a) * L, y, math.sin(a) * L])
            ong(k, go, [(math.cos(a) * .4, 4.4, math.sin(a) * .4), (p[0] * .45, y - 1.3, p[2] * .45), tuple(p)], [.4, .24, .09], 6)
            tan += [(p + (0, .5, 0), 2.1), (p * (.62, 1, .62) + (0, 1.3, 0), 2.0), (p * (.8, 1, .8) + (math.sin(a) * 1.6, .2, -math.cos(a) * 1.6), 1.7)]
            if not XA:  # rễ phụ
                for q in range(3):
                    t = R.uniform(.45, .9)
                    x, z = p[0] * t + R.uniform(-.3, .3), p[2] * t + R.uniform(-.3, .3)
                    day = 0 if q == 0 and i % 2 == 0 else R.uniform(2.6, 4.4)
                    k.ong("#867a69", [(x, y - .6, z), (x + R.uniform(-.1, .1), (y + day) / 2, z), (x, day - .1, z)], [.05, .05, .1 if day == 0 else .015], 4)
        tan += [(np.array([0, 11.2, 0]), 2.4), (np.array([1.8, 10.4, 1.6]), 2.0), (np.array([-1.8, 10.6, -1.4]), 2.1)]
    with k.o("goc"):
        for q, r in tan:
            if XA:
                bui(k, *q, r * 1.12, "#5d7a42", .7)
                continue
            bui(k, *q, r * .7, "#486638", .7)
            for _ in range(46):
                d = R.normal(0, 1, 3)
                d /= np.linalg.norm(d)
                d[1] = d[1] * .72 + .12
                p = q + d * r * R.uniform(.72, 1.05)
                L, w, b = R.uniform(.65, 1.0), R.uniform(.3, .42), R.uniform(0, TAU)
                u = np.array([math.cos(b), R.uniform(-.5, .1), math.sin(b)])
                v = np.array([-math.sin(b), R.uniform(-.2, .2), math.cos(b)])
                c = tron("#56783a", "#93ab5a", np.array(np.clip(.45 + d[1] * .5 + R.uniform(-.25, .25), 0, 1)))
                k.them([p, p + u * L * .5 + v * w, p + u * L, p + u * L * .5 - v * w], [[0, 3, 2, 1]], np.array([c * .8, c, c * 1.1, c]), phap=np.tile(d * .8 + (0, .6, 0), (4, 1)))


def den_long_to(k):
    """Đèn ông sao khổng lồ trên xe hoa rước Trung thu Tuyên Quang. Cao 9,5 m."""
    # xe hoa
    hop(k, "#7a2a22", 0, .5, 0, 5.4, 1.0, 3.4, o=O_GO)
    hop(k, "#c79a40", 0, 1.5, 0, 5.7, .16, 3.7)
    for s in (1, -1):
        for x in (-1.8, 1.8):
            with k.tai(x, .5, s * 1.72, rx=H), k.o("goc"):
                k.tien("#2e2b28", [(-.14, .5), (.14, .5)], 6 if XA else 14)
                k.tien("#a89a78", [(-.17, .22), (.17, .22)], 5 if XA else 8)
    if not XA:
        for i in range(12):  # cánh sen giấy quanh thành xe
            for s in (1, -1):
                k.la("#c9566a", (-2.6 + i * .47, .62, s * 1.74), (0, 1, s * .25), .8, .5, "#ecc0b8", .05, len_=(0, 0, s), dot=2)
        for s in (1, -1):
            for i in range(6):
                den_long(k, -2.4 + i * .96, 1.1, s * 2.0, .15, ("#e0a030", "#c8452c", "#4f9a6a")[i % 3])
    ong(k, "#c9a25a", [(0, 1.6, 0), (0, 3.6, 0)], .2, 7, o=O_GO)
    ong(k, "#c9a25a", [(-1.8, 1.6, 0), (0, 3.4, 0)], .1, 5, o=O_GO)
    ong(k, "#c9a25a", [(1.8, 1.6, 0), (0, 3.4, 0)], .1, 5, o=O_GO)
    y0, ro, ri = 6.0, 3.0, 1.18
    a = [H + i * TAU / 10 for i in range(10)]
    S = [(math.cos(t) * (ro if i % 2 == 0 else ri), y0 + math.sin(t) * (ro if i % 2 == 0 else ri)) for i, t in enumerate(a)]
    mc = ("#ee5a3e", "#f4b83e") * 5
    with k.o("sang"):
        for s in (1, -1):
            for i in range(10):
                (x0, u0), (x1, u1) = S[i], S[(i + 1) % 10]
                V = [(0, y0, s * .62), (x0, u0, 0), (x1, u1, 0)]
                k.them(V if s > 0 else V[::-1], [[0, 1, 2]], np.array([mau("#ffe9a8"), mau(mc[i]), mau(mc[i])][::s]))
    with k.o("goc"):
        k.vanh("#e2b448", 0, y0, 0, ro + .12, .12, rx=H, canh=12 if XA else 40, ngang=3 if XA else 6)
        if not XA:
            k.vanh("#c8452c", 0, y0, 0, ro + .42, .06, rx=H, canh=40, ngang=5)
            for i in range(40):  # tua giấy quanh vành
                t = i * TAU / 40
                p = np.array([math.cos(t), math.sin(t), 0])
                k.la(("#c8452c", "#e8a52e", "#3f9a68", "#d87a92")[i % 4], p * (ro + .42) + (0, y0, 0), p + (0, 0, .15 * (-1) ** i), .5, .3, None, 0, len_=(0, 0, 1), dot=2)
            for i in range(10):
                k.ong("#c9a25a", [(*S[i], 0), (0, y0, .63)], .025, 3)
                k.ong("#c9a25a", [(*S[i], 0), (0, y0, -.63)], .025, 3)
            for s in (1, -1):  # thỏ ngọc giấy hai bên
                with k.tai(s * 1.95, 1.65, .5, ry=-s * .3), k.o("sang"):
                    k.cau("#f0e6d2", 0, .5, 0, .5, .52, .62, muc=2)
                    k.cau("#f0e6d2", 0, 1.15, .25, .34, muc=2)
                    for q in (1, -1):
                        k.ong("#ecc6c0", [(q * .13, 1.35, .2), (q * .2, 1.8, .1), (q * .17, 2.1, 0)], [.09, .11, .03], 6)


# ---------- CỔ LOA ----------
def cong_co_loa(k):
    """Cổng thành Cổ Loa: vòm gạch, lầu một gian mái ngói mũi, luỹ đất cỏ mọc hai bên. Rộng 30 m, mặt +z."""
    g = "#a3785a"
    vom(k, g, 0, 0, 0, 9.4, 5.4, 4.0, 4.4, 5.4, o=O_GACH, co=.2)
    hop(k, "#b9a88c", 0, 5.4, 0, 9.7, .3, 5.7, o=O_VOI)
    for s in (1, -1):
        lan_can(k, (-4.6, s * 2.6), (4.6, s * 2.6), 5.7, .8, 1.5, "#b39a7c", O_GACH, 2, .22)
        lan_can(k, (s * 4.6, -2.6), (s * 4.6, 2.6), 5.7, .8, 1.5, "#b39a7c", O_GACH, 2, .22)
        for x in (-2.9, -1, 1, 2.9):
            cot(k, "#6a3324", x, 5.7, s * 1.5, 2.7, .15, n=7)
        cua(k, 0, 5.72, s * 1.02, 1.5, 2.1, 0 if s > 0 else PI, c="#7a3a26")
        if not XA:
            hop(k, "#8b3526", 0, 4.62, s * 2.6, 2.7, .6, .14, o=O_GO)
            hop(k, "#c79a40", 0, 4.7, s * 2.68, 2.4, .44, .03)
            for i in range(3):
                hop(k, "#7a2a20", -.7 + i * .7, 4.76, s * 2.71, .36, .32, .02)
    hop(k, "#8a5a3c", 0, 5.7, 0, 5.4, 2.6, 2.0, o=O_GO)
    y = mai(k, O_NGOI, "#7a4636", 8.2, 8.2, 5.4, 4.2, .2, 2.2, .85, "#a08e78", cuon=.9, nt=3, nu=8, r=.13)
    for s in (1, -1):  # luỹ đất
        x = np.linspace(4.5, 15, 3 if XA else 9)
        m = [(-4.6, 0), (-3.6, 1.6), (-2.2, 3.9), (-1.2, 4.3), (1.2, 4.3), (2.2, 3.9), (3.6, 1.6), (4.6, 0)]
        P = np.zeros((len(x), len(m), 3))
        for i, u in enumerate(x):
            t = max(0, (u - 11.5) / 3.5)
            for j, (z, h) in enumerate(m):
                n = 0 if XA else R.uniform(-.18, .18)
                P[i, j] = (s * (u + (n if 0 < i else 0)), -.1 + (h + n) * (1 - t ** 1.5) * (1 if j not in (0, 7) else 0), z * (1 - t * .35) + n)
        Q = P.reshape(-1, 3)
        S_ = nhieu(Q, 2.4, 6)
        C = tron("#8a6d44", "#6f8a42", np.clip((S_ - .33) * 3.2 + Q[:, 1] * .05, 0, 1))
        with k.o("goc.co"):
            luoi(k, P if s < 0 else P[::-1], C if s < 0 else C.reshape(P.shape)[::-1])
        if not XA:
            for i in range(9):
                bui(k, s * R.uniform(5.5, 13), R.uniform(2.6, 4.2), R.choice([-1, 1]) * R.uniform(.3, 2.2), R.uniform(.35, .8), "#5f7f3a")
            for i in range(4):  # cờ hội
                u = 5.8 + i * 2.0
                k.ong(GO, [(s * u, 3.4, 1.6), (s * u, 7.0, 1.6)], .045, 4)
                with k.o("goc.vai"):
                    for f, (e, c) in enumerate(((1.5, "#4f7f9a"), (1.1, "#c79a40"), (.65, "#a83a2c"))):
                        for q in (1, -1):
                            V = [(s * u + .05, 6.9 - (1.5 - e) / 2, 1.6 + q * (.02 + f * .015)), (s * u + .05, 6.9 - (1.5 - e) / 2 - e, 1.6 + q * (.02 + f * .015)), (s * u + .05 + e, 6.9 - (1.5 - e) / 2 - e, 1.6 + q * (.02 + f * .015)), (s * u + .05 + e, 6.9 - (1.5 - e) / 2, 1.6 + q * (.02 + f * .015))]
                            k.them(V if q > 0 else V[::-1], [[0, 1, 2, 3]], c)


def an_duong_vuong(k):
    """Tượng vua cầm nỏ khái quát bằng đồng trên bệ đá: vương miện lông chim, áo giáp, nỏ nâng ngang ngực. Cao 9 m."""
    d, s2 = "#8f7a4c", "#ad9458"
    hop(k, "#8d8a80", 0, 0, 0, 7.0, .4, 7.0, o=O_SAN)
    hop(k, "#9b978c", 0, .4, 0, 5.6, .4, 5.6, o=O_SAN)
    hop(k, "#7f7b70", 0, .8, 0, 3.6, 2.5, 3.4, o=O_KHOI, tren=(.88, .88))
    hop(k, "#a39f93", 0, 3.3, 0, 3.5, .3, 3.3, o=O_KHOI, day=True)
    if not XA:
        with k.o(O_KL):
            for m in range(4):  # mặt trống đồng trên bệ
                with k.tai(0, 0, 0, ry=m * H):
                    z = 1.62 if m % 2 == 0 else 1.7
                    for r in (.85, .62, .4):
                        k.vanh("#a8863f", 0, 2.1, z, r, .035, rx=H - .06, canh=20, ngang=4)
                    for i in range(10):
                        t = i * TAU / 10
                        k.ong("#a8863f", [(0, 2.1, z + .02), (math.cos(t) * .34, 2.1 + math.sin(t) * .34, z)], [.06, .01], 3)
        for m in range(4):
            bac(k, 0, .8, 2.6, 2.4, 3, ry=m * H, sau=.4)
    n = 6 if XA else 14
    with k.tai(0, 3.6, 0, s=1.95), k.o(O_KL):
        k.tien(d, [(0, .5, .42), (.5, .42, .36), (1.0, .34, .28), (1.35, .3, .22), (1.7, .41, .27), (2.0, .43, .25), (2.14, .2, .16), (2.24, .12, .12)], n, nep=0 if XA else .08, so_nep=6)
        k.cau(d, 0, 2.44, .02, .17, .23, .19, muc=1 if XA else 3)
        if XA:
            hop_nhe(k, d, .1, 1.85, .62, .12, .1, 1.1)
            hop_nhe(k, d, .1, 1.85, .95, 1.3, .08, .1)
            k.tien(s2, [(2.6, .2), (2.9, .3), (3.1, .1)], 6)
            return
        # áo choàng sau lưng
        us, ts = np.linspace(-1, 1, 7), np.linspace(0, 1, 6)
        P = np.array([[(u * (.4 + .32 * t), 2.02 - t * 1.95, -.2 - .32 * t - .1 * math.cos(u * 7) * t) for u in us] for t in ts])
        luoi(k, P, mau(d) * .9)
        luoi(k, P[::-1] - (0, 0, .03), mau(d) * .8)
        k.vanh(s2, 0, 1.32, 0, .31, .05, canh=14, ngang=5)
        hop_nhe(k, s2, 0, 1.32, .27, .2, .18, .06)
        for i in range(4):  # mảnh giáp ngực, tà trước
            hop_nhe(k, s2, 0, 1.52 + i * .12, .28 + .005 * i, .5 - abs(i - 2) * .05, .09, .05, rx=.1)
            hop_nhe(k, s2, 0, .95 - i * .2, .33 + i * .035, .26 + i * .03, .17, .04, rx=-.12)
        # vương miện lông chim
        k.vanh(s2, 0, 2.58, .01, .185, .045, canh=12, ngang=5)
        for i in range(9):
            a = (i - 4) * .33
            k.la(s2, (math.sin(a) * .15, 2.58, math.cos(a) * .1 - .02), (math.sin(a) * .5, 1, -.1), .5 - abs(i - 4) * .035, .13, "#a88d55", -.05, len_=(0, 0, 1), dot=3)
            k.la(s2, (math.sin(a) * .15, 2.58, math.cos(a) * .1 - .05), (math.sin(a) * .5, 1, -.1), .5 - abs(i - 4) * .035, .13, "#a88d55", -.05, len_=(0, 0, -1), dot=3)
        # râu, mặt
        k.ong(d, [(0, 2.3, .17), (0, 2.12, .22), (0, 1.98, .22)], [.09, .07, .02], 5)
        k.ong(d, [(0, 2.52, .19), (0, 2.42, .23), (0, 2.4, .2)], [.02, .035, .02], 4)
        for s in (1, -1):
            k.ong(mau(d) * .6, [(s * .03, 2.48, .2), (s * .11, 2.48, .175)], .014, 3)
            k.cau(s2, s * .42, 1.96, 0, .19, .12, .2, muc=2)
        # tay nâng nỏ: tay phải giữ cò, tay trái đỡ thân
        k.ong(d, [(-.42, 1.9, 0), (-.6, 1.55, .14), (-.18, 1.58, .42)], [.13, .1, .07], 7)
        k.ong(d, [(.42, 1.9, 0), (.56, 1.62, .34), (.16, 1.72, .72)], [.13, .1, .07], 7)
        with k.tai(0, 1.7, .55, ry=.0, rx=-.12):
            hop_nhe(k, s2, 0, .06, .1, .1, .11, 1.25)
            k.ong(s2, [(-.72, .1, .28), (-.42, .11, .56), (0, .12, .64), (.42, .11, .56), (.72, .1, .28)], [.025, .045, .055, .045, .025], 5)
            k.ong("#c9b98c", [(-.72, .1, .28), (0, .13, -.28), (.72, .1, .28)], .01, 3)
            for q in (-.05, 0, .05):
                k.ong("#c9b98c", [(q, .15, -.25), (q, .15, .82)], .012, 3)
            k.ong(s2, [(0, .0, -.35), (0, -.16, -.4)], .03, 4)
        # gươm bên hông
        k.ong(s2, [(.38, 1.35, .05), (.5, .75, -.25), (.58, .3, -.45)], [.045, .035, .02], 5)
        k.ong(s2, [(.38, 1.35, .05), (.33, 1.55, .15)], .03, 5)


# ---------- ĐƯỜNG LÂM ----------
def cong_mong_phu(k):
    """Cổng làng Mông Phụ: tường đá ong, khung cột trát vôi, thượng gia hạ môn mái ngói hai dốc. Trụ ở x ±3.1."""
    ong_, voi = "#a5683c", "#d9c79c"
    for s in (1, -1):
        # tường đá ong để mộc, xếp từng viên
        if XA:
            hop(k, ong_, s * 3.1, 0, 0, 1.3, 3.6, 2.2, o=O_GACH)
        else:
            for j in range(9):
                for i in range(2):
                    for q in range(3):
                        lx = s * 3.1 + (i - .5) * .64 + (.0 if j % 2 else .02)
                        hop(k, (ong_, "#96592f", "#b0764a", "#8c5a36")[R.integers(4)], lx, j * .4, (q - 1) * .72 + (j % 2) * .06, .63, .39, .71, o="goc.dat", lech=.1)
        hop(k, voi, s * 3.1, 3.6, 0, 1.5, .18, 2.5, o=O_VOI)
        for z in (1.0, -1.0):  # trụ trát vôi ố
            hop(k, voi, s * 2.42, 0, z, .3, 3.7, .34, o=O_VOI, lech=.08)
        # tường lửng nối ra hai bên
        tuong(k, ong_, s * 4.5, 0, 0, 1.6, 1.5, .5, o=O_GACH, reu=.8, o_=.8)
        hop(k, "#8a6a4a", s * 4.5, 1.5, 0, 1.7, .12, .62, o=O_VOI)
        # vì kèo gỗ
        for z in (1.0, -1.0):
            hop(k, GO2, s * 2.4, 3.7, z, .2, 1.4, .2, o=O_GO)
        hop(k, GO, s * 2.4, 3.85, 0, .22, .24, 3.0, o=O_GO)
        # tường hồi
        with k.o(O_VOI):
            for e in (0, 1):
                x = s * (3.72 if e else 2.9)
                f = s if e else -s
                k.them([(x, 3.78, f * 1.25), (x, 3.78, -f * 1.25), (x, 5.02, -f * 1.25), (x, 6.45, 0), (x, 5.02, f * 1.25)], [[0, 1, 2, 3, 4]], voi)
        if not XA:
            hop(k, GO3, s * 1.95, .02, .15, .75, 3.0, .08, o=O_GO, ry=s * -1.15)  # cánh cổng lim mở
    hop(k, GO, 0, 3.55, 0, 5.0, .26, .3, o=O_GO)
    for z in (1.0, -1.0):
        hop(k, GO2, 0, 4.95, z, 6.6, .2, .2, o=O_GO)
    hop(k, voi, 0, 3.8, 0, 4.7, 1.9, .16, o=O_VOI)
    for z in (1.02, -1.02):
        hop(k, '#5a2a1e', 0, 3.86, z, 4.3, .68, .1, o=O_GO)
    mai2(k, O_NGOI, "#7d4a38", 5.05, 7.5, 2.7, 1.55, nho=.55, bo="#b9a988", nt=2, day=.14)
    if not XA:
        for s in (1, -1):  # đấu nóc
            hop(k, "#c4b48e", s * 4.15, 6.5, 0, .42, .5, .42, o=O_VOI, tren=(.7, .7))
        for i in range(9):
            for q in (1, -1):
                hop(k, GO3, -3.4 + i * .85, 5.0, q * 1.2, .1, .09, 1.1, o=O_GO, rx=q * .85)
        hop(k, "#8f8a7c", 0, -.02, 0, 4.6, .07, 2.6, o=O_DA)  # ngưỡng đá mòn


def gieng(k):
    """Giếng cổ đá ong Đường Lâm: thành tròn, sân lát, cọc gỗ gàu múc."""
    with k.o("goc.gach-san"):
        k.tien("#9a6a4a", [(-.3, 2.3), (.06, 2.25)], 20)
    with k.o("goc.dat"):
        for j in range(3):
            for i in range(14):
                a = (i + (j % 2) * .5) * TAU / 14
                hop_nhe(k, ("#a5683c", "#96592f", "#b0764a", "#8c5a36")[R.integers(4)], math.sin(a) * .98, .2 + j * .29, math.cos(a) * .98, .44, .28, .3, ry=a, lech=.1)
    with k.o(O_DA):
        k.tien("#8f8676", [(.9, 1.2), (1.04, 1.18), (1.05, .78), (.8, .78)], 18, dau=False)
    with k.o("goc.kinh"):
        k.tien("#2c4a48", [(.45, .85), (.46, .01)], 14, dau=False)
    for s in (1, -1):
        ong(k, GO, [(s * 1.3, 0, -.2), (s * 1.2, 2.3, 0)], .08, 6, o=O_GO)
    ong(k, GO, [(-1.4, 2.25, 0), (1.4, 2.25, 0)], .07, 6, o=O_GO)
    k.ong("#c9b48a", [(.1, 2.25, 0), (.12, 1.5, .02), (.1, 1.3, 0)], .02, 4)
    with k.o(O_GO):
        k.tien("#8a6a48", [(1.02, .16), (1.3, .2), (1.3, .17), (1.08, .14)], 9, dau=False, tam=(.1, 0))
    with k.o("goc.dat"):  # chum nước
        k.tien("#6f4632", [(0, .2), (.3, .36), (.58, .34), (.72, .24), (.74, .2)], 10, dau=False, tam=(1.75, .9))
    for i in range(6):
        bui(k, math.sin(i * 1.1 + 2) * 2.2, .1, math.cos(i * 1.1 + 2) * 2.2, .2, "#5a7038", .5)


# ---------- CÚC PHƯƠNG ----------
def cay_cho(k):
    """Cây chò ngàn năm: bạnh vè cao quá đầu người, thân thẳng 24 m rồi mới toả cành. Cao 34 m."""
    go = "#8a8070"
    y = [-.4, .8, 2.4, 4.5, 8, 14, 20, 25]
    with k.o("goc.vo-cay"):
        nu = 10 if XA else 40
        a = np.linspace(0, TAU, nu, endpoint=False)
        P = np.zeros((len(y), nu, 3))
        for i, u in enumerate(y):
            r0 = np.interp(u, [0, 3, 8, 25], [1.45, 1.25, 1.05, .62])
            ve = np.abs(np.cos(a * 3 + .4 + .15 * np.sin(a * 2))) ** 6 * np.interp(u, [-.4, .8, 2.4, 4.5, 6], [3.0, 2.0, 1.0, .3, 0])
            r = r0 + ve
            P[i] = np.stack([np.sin(a) * r, 0 * a + u, np.cos(a) * r], 1)
        s = nhieu(P.reshape(-1, 3) * (1, .3, 1), 1.0, 5)
        C = tron(go, "#5a5a3c", np.clip(1 - P.reshape(-1, 3)[:, 1] / 7, 0, 1) * s * 1.3) * (.75 + .5 * s)[:, None]
        luoi(k, P, C, kin=True)
        tan = []
        for i in range(9):
            b, L, h = i * 2.4, (5.4, 4.0, 4.8)[i % 3], 25 + (i % 4) * 1.6
            p = (math.cos(b) * L, h + 2.2, math.sin(b) * L)
            ong(k, go, [(0, 21.5 + i * .35, 0), (p[0] * .5, h + .6, p[2] * .5), p], [.36, .24, .08], 5)
            tan += [(np.array(p) + (0, .6, 0), 2.3), (np.array(p) * (.6, 1, .6) + (0, 1.7, 0), 2.1)]
        tan.append((np.array([0, 31.4, 0]), 2.8))
        if not XA:
            for i in range(5):  # dây leo
                b = i * 1.35
                k.ong("#5c5a3a", [(math.sin(b) * 2.6, 0, math.cos(b) * 2.6), (math.sin(b + .4) * 1.35, 5, math.cos(b + .4) * 1.35), (math.sin(b + 1.3) * 1.05, 12, math.cos(b + 1.3) * 1.05), (math.sin(b + 2.2) * .85, 19, math.cos(b + 2.2) * .85)], [.09, .08, .06, .03], 4)
    with k.o("goc"):
        for q, r in tan:
            bui(k, *q, r * (1.15 if XA else .72), "#55733e", .65)
            for _ in range(0 if XA else 34):
                d = R.normal(0, 1, 3)
                d /= np.linalg.norm(d)
                d[1] = d[1] * .65 + .1
                p = q + d * r * R.uniform(.72, 1.08)
                L, w, b = R.uniform(.7, 1.1), R.uniform(.3, .44), R.uniform(0, TAU)
                u, v = np.array([math.cos(b), R.uniform(-.4, .1), math.sin(b)]), np.array([-math.sin(b), R.uniform(-.2, .2), math.cos(b)])
                c = tron("#587a3c", "#97ae5c", np.array(np.clip(.45 + d[1] * .5 + R.uniform(-.25, .25), 0, 1)))
                k.them([p, p + u * L * .5 + v * w, p + u * L, p + u * L * .5 - v * w], [[0, 3, 2, 1]], np.array([c * .8, c, c * 1.1, c]), phap=np.tile(d * .8 + (0, .6, 0), (4, 1)))


# ---------- xuất ----------
for ten, f in (("nui-hl-1", nui1), ("nui-hl-2", nui2), ("nui-hl-3", nui3)):
    ra(ten, f, ao=5, dam=.55, goc_nhon=55)
ra("hon-trong-mai", trong_mai, ao=3, dam=.55, goc_nhon=50)
ra("du-thuyen-hl", du_thuyen)
ra("nha-noi-hl", nha_noi, ao=1.4)
ra("nha-trinh-tuong-sp", nha_trinh_tuong, ao=1.6)
ra("nha-san-sp", nha_san, ao=1.6)
ra("nha-san-ta-van", lambda k: nha_san(k, tranh=False), ao=1.6)
ra("nha-san-thai", lambda k: nha_san(k, w=12.6, d=7.4, san=2.2, khau=True), ao=1.8)
ra("nha-tho-da-sp", nha_tho)
ra("cot-co-fan", cot_co)
ra("chua-fan", chua)
ra("thap-da-fan", thap)
ra("phat-a-di-da", phat, ao=3, goc_nhon=50)
ra("san-chua-fan", san_chua)
ra("ga-cap-sp", ga_cap)
luong_che()
ra("coi-xay-mc", coi_xay, ao=1.6)
coi_canh()
ra("nha-go-tuyet-ms", nha_go_tuyet, ao=1.6)
ra("biet-thu-phap-ms", biet_thu_phap)
ra("cong-mau-son", cong_mau_son)
ra("cong-thanh-mac", cong_mac)
ra("dinh-tan-trao", dinh_tan_trao)
ra("cay-da-lang", cay_da, dam=.45)
ra("den-long-to", den_long_to)
ra("cong-co-loa", cong_co_loa)
ra("tuong-an-duong-vuong", an_duong_vuong)
ra("cong-mong-phu", cong_mong_phu, ao=1.5, xa=False)
ra("gieng-da-ong", gieng, ao=1, xa=False)
ra("cay-cho-ngan-nam", cay_cho, dam=.45)
xuat_nhom("tay-bac", {})
