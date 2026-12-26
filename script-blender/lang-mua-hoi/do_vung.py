"""Bộ phận dùng chung cho vung_mien.py và vung_moi.py: mái lá, mái ngói âm dương, tre, vải căng, ô dù, ghế nằm.

Hàm nhận `k` (Khoi) trước tiên. Dãy ngẫu nhiên riêng `gz`, để không đổi dáng các mẫu khác.
"""
from kien_truc import *

gz = np.random.default_rng(23)
TOI = "#1a1512"  # lòng nhà tối nhìn qua cửa


def que(k, c, x, y, z, w, h, d, **kw):
    """Thanh hộp không vát, 12 tam giác."""
    return hop_nhe(k, c, x, y, z, w, h, d, tren=(1, 1), day=True, **kw)


def luoi(k, c, f, nu, nv, hai=False, uv=None, nhe=None):
    """Mặt cong f(u, v), u, v trong 0..1; nhìn thấy từ phía u sang phải, v lên trên. hai: thấy cả hai phía. c: màu hoặc hàm(u, v)."""
    Q = [(i / nu, j / nv) for i in range(nu + 1) for j in range(nv + 1)]
    V, m = [f(u, v) for u, v in Q], nv + 1
    C = np.array([mau(c(u, v)) for u, v in Q]) if callable(c) else c
    F = [[i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1] for i in range(nu) for j in range(nv)]
    U = None if uv is None else [(u * uv[0], v * uv[1]) for u, v in Q]
    k.them(V, F, C, uv=U)
    if hai:
        k.them(V, [q[::-1] for q in F], C if isinstance(C, str) else C * .8, uv=U)
    return k


def vo_dung(k, c, tram, n=4.0, canh=24, dau=True):
    """Khối đứng mặt cắt bo góc. tram: [(y, nửa x, nửa z[, dx, dz])] từ dưới lên."""
    a = np.arange(canh) * TAU / canh + TAU / canh / 2
    sx, cz = [np.sign(q) * np.abs(q) ** (2 / n) for q in (np.sin(a), np.cos(a))]
    V = np.concatenate([np.stack([sx * t[1] + (t[3] if len(t) > 3 else 0), np.full(canh, t[0]), cz * t[2] + (t[4] if len(t) > 3 else 0)], 1) for t in tram])
    F = [[i * canh + j, i * canh + (j + 1) % canh, (i + 1) * canh + (j + 1) % canh, (i + 1) * canh + j] for i in range(len(tram) - 1) for j in range(canh)]
    if dau:
        F += [list(range(canh))[::-1], list(range((len(tram) - 1) * canh, len(tram) * canh))]
    return k.them(V, F, c)


def da_giac(k, c, vong, n=8, lech=.05):
    """Tháp n cạnh phẳng (k.tien tự tăng cạnh nên thành tròn). vong: [(y, r)]."""
    for i in range(n):
        a, b = (i - .5) * TAU / n, (i + .5) * TAU / n
        s = 1 + gz.uniform(-lech, lech)
        for (y0, r0), (y1, r1) in zip(vong, vong[1:]):
            k.them([(math.sin(a) * r0, y0, math.cos(a) * r0), (math.sin(b) * r0, y0, math.cos(b) * r0), (math.sin(b) * r1, y1, math.cos(b) * r1), (math.sin(a) * r1, y1, math.cos(a) * r1)], [[0, 1, 2, 3]], mau(c) * s)
    y, r = vong[-1]
    k.them([(math.sin((i - .5) * TAU / n) * r, y, math.cos((i - .5) * TAU / n) * r) for i in range(n)], [list(range(n))], c)


def ong_tre(k, a, b, r, c="#a08a50", dot=.6, lech=.15, cong=0.0):
    """Cây tre thẳng có mắt. cong: độ võng xuống ở giữa."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    n = max(1, round(np.linalg.norm(b - a) / dot))
    P, R = [], []
    for i in range(n + 1):
        for d, q in ((-.018, 1), (0, 1.16), (.018, 1)):
            t = min(1, max(0, i / n + d * 3 / n))
            if P and t <= P[-1]:
                continue
            P.append(t), R.append(r * q * (1 - .18 * t))
    with k.chat("go-tron"):
        k.ong(c, [a + (b - a) * t - np.array((0, cong * 4 * t * (1 - t), 0)) for t in P], R, 5, lech=lech)


def mai_la(k, W, D, H, R, y, lop=6, c="#8a7550", buoc=.27, day=.15, noc=True):
    """Mái lá bốn dốc: lớp trên phủ lớp dưới, mép xơ. W, D: mép mái; R: bề dài nóc; y: mép dưới."""
    def f(mat, u, t):
        X, Z = W / 2 * (1 - t) + R / 2 * t, D / 2 * (1 - t)
        p, q = [(u * X, Z), (X, -u * Z), (-u * X, -Z), (-X, u * Z)][mat]
        return np.array((p, y + H * t ** 1.08, q))
    with k.chat("tranh"):
        for i in range(lop):
            t0, t1 = i / lop, min(1, (i + 1.2) / lop)
            for mat in range(4):
                dai = (W, D, W, D)[mat] * (1 - t0) + (R, 0, R, 0)[mat] * t0
                n = max(4, int(dai / buoc))
                us = np.linspace(-1, 1, n + 1)
                xo = gz.uniform(-.03, .012, n + 1) * (1 - np.abs(us) ** 8)
                V, C, U = [], [], []
                for r, (t, dy, sg) in enumerate(((t0, -day * .6, .35), (t0, .02, .8), (t0 + .3 / lop, day, 1.0), (t1, .04, .74))):
                    for u, x in zip(us, xo):
                        V.append(f(mat, u, max(0, t + (x if r < 2 else 0))) + (0, dy + (x * 1.4 if r < 2 else 0), 0))
                        C.append(mau(c) * sg * gz.uniform(.78, 1.16))
                        U.append((u * dai / 2, (t + (0 if r else -.02)) * math.hypot(D / 2, H)))
                L = n + 1
                m = max(1, n // 6)
                nh = [min(n, q * 6) if q < m else n for q in range(m + 1)]
                i1 = [r * L + q for r in (1, 3) for q in nh]
                k.them(V, [[r * L + j, r * L + j + 1, (r + 1) * L + j + 1, (r + 1) * L + j] for r in range(3) for j in range(n)], np.array(C), uv=U,
                       nhe=(np.array(V)[i1], [[j, j + 1, m + 2 + j, m + 1 + j] for j in range(m)], [2 * L + q for _ in (1, 3) for q in nh]))
        k.them([f(m, u, 0) + (0, -.07, 0) for m in (0, 2) for u in (-1, 1)] + [f(m, u, .6) + (0, -.12, 0) for m in (0, 2) for u in (-1, 1)],
               [[4, 5, 1, 0], [6, 7, 3, 2], [5, 6, 2, 1], [7, 4, 0, 3], [7, 6, 5, 4]], mau(c) * .3)
        if noc:
            k.ong(mau(c) * .85, [(-R / 2 - .1, y + H - .02, 0), (0, y + H + .05, 0), (R / 2 + .1, y + H - .02, 0)], day + .03, 6)
            for s in (1, -1):
                for mat in (0, 2):
                    k.ong(mau(c) * .92, [f(mat, s, t) + (0, day * .5, 0) for t in np.linspace(0, 1, 5)], day * .7, 5)
    if noc:
        with k.chi("gan"):
            for i in range(max(2, int(R / .8)) + 1):
                x = -R / 2 + i * R / max(2, int(R / .8))
                ong_tre(k, (x, y + H + day + .06, -.12), (x + .12, y + H - .32, .1 + .34 * D / 2 / H), .022, dot=9)


def mai_la_tron(k, vong, tam=(0, 0), c="#8a7550", n=44, day=.14):
    """Mái lá tròn, các lớp chồng. vong: [(y, r)] mép từng lớp từ dưới lên, vòng cuối là đỉnh."""
    a = np.arange(n) * TAU / n
    with k.chat("tranh"):
        for (y0, r0), (y1, r1) in zip(vong, vong[1:]):
            xo = gz.uniform(-.06, .02, n)
            V, C, U = [], [], []
            for r, y, sg, x in ((r0 - .08, y0 - day, .35, 1), (r0, y0 + .02, .8, 1), (r0 * .8 + r1 * .2, y0 * .8 + y1 * .2 + day * .7, 1, 0), (r1 * .97, y1 + .03, .75, 0)):
                V += [(tam[0] + math.sin(q) * (r - e * x), y + e * x, tam[1] + math.cos(q) * (r - e * x)) for q, e in zip(a, xo)]
                C += [mau(c) * sg * gz.uniform(.78, 1.16) for _ in a]
                U += [(q * r0, y * 1.3) for q in a]
            k.them(V, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(3) for j in range(n)], np.array(C))
        y0, r0 = vong[0]
        k.tien(mau(c) * .3, [(y0 - day * .9, r0 - .1), (y0 + (vong[-1][0] - y0) * .6, r0 * .3)][::-1], 24, tam=tam, dau=False)


def mai_hai_doc(k, W, D, H, y, c="#6b6a66", kieu="ngoi", hang=11, cot=.27, day=.1, bo=None, x0=0.0, z0=0.0):
    """Mái hai dốc, nóc theo x, mép ngoài W x D, mép dưới ở y. kieu "ngoi": ngói âm dương từng viên; "ton": tôn sóng."""
    chat = {"ngoi": "dat-nung", "ton": "ton"}[kieu]
    L = math.hypot(D / 2, H)
    with k.tai(x0, y, z0):
        for s in (1, -1):
            P = lambda u, t, e=0.0: (s * u, H * t + e, s * D / 2 * (1 - t))
            with k.chat(chat):
                with k.chi("xa"):
                    luoi(k, lambda u, v: mau(c) * gz.uniform(.93, 1.03), lambda u, v: P((u - .5) * W, v, .04), 5, 3)
                with k.chi("gan"):
                    if kieu == "ton":
                        n = int(W / .2)
                        luoi(k, lambda u, v: mau(c) * gz.uniform(.9, 1.06), lambda u, v: P((u - .5) * W, v, .0 if round(u * n * 2) % 2 else .045), n * 2, 2, uv=(W, L))
                    else:
                        n = int(W / cot)
                        for r in range(hang):
                            V, C, F = [], [], []
                            for q in range(n):
                                sg = gz.uniform(.72, 1.16)
                                for t, e in ((r / hang, .035), (min(1, (r + 1.08) / hang), .004)):
                                    for du, de in ((0, -.02), (.22, .055), (.55, .055), (.77, -.02), (1, -.02)):
                                        V.append(P((q + du) / n * W - W / 2, t, e + de)), C.append(mau(c) * sg * (1 if de > 0 else .62))
                                o = q * 10
                                F += [[o + j, o + j + 1, o + 6 + j, o + 5 + j] for j in range(4)]
                            k.them(V, F, np.array(C))
            with k.chat("go-tron"):
                k.them([P(-W / 2, 0, -day), P(W / 2, 0, -day), P(W / 2, 1, -day), P(-W / 2, 1, -day)], [[3, 2, 1, 0]], "#4a3a2c")
                k.them([P(-W / 2, 0, -day), P(W / 2, 0, -day), P(W / 2, 0, .01), P(-W / 2, 0, .01)], [[0, 1, 2, 3]], "#4e3f31")
                for q in (1, -1):  # diềm hồi
                    V = [P(q * W / 2, 0, -day), P(q * W / 2, 1, -day), P(q * W / 2, 1, .05), P(q * W / 2, 0, .05)]
                    k.them(V, [[0, 1, 2, 3][::q]], "#5a4836")
        with k.chat("dat-nung" if kieu == "ngoi" else "kim-loai"):
            k.ong(bo or mau(c) * .85, [(-W / 2 - .03, H + .03, 0), (0, H + .03, 0), (W / 2 + .03, H + .03, 0)], .12 if kieu == "ngoi" else .07, 6)


def hoi(k, x, y, D, H, day=.0, c="#ffffff", chat="voi", o="goc"):
    """Tường hồi tam giác ở +-x."""
    with k.chat(chat), k.o(o):
        for s in (1, -1):
            k.them([(s * x, y, D / 2), (s * x, y, -D / 2), (s * x, y + H, 0)], [[0, 1, 2][::s]], c)


def vach_la(k, a, b, cao, y, lo=(), c="#a48c5c", nep="#7d6a40"):
    """Vách lá dừa nước kẹp nẹp tre. Trả về dat, ry như tuong()."""
    dat, ry = tuong(k, a, b, cao, .08, y, lo, c, "tranh", oc=.9)
    L = float(np.hypot(*(np.asarray(b, float) - a)))
    for v in (.06, cao * .36, cao * .7, cao - .06):
        moc = [0, *[q for l in lo if l[2] - .02 < v < l[3] + .02 for q in l[:2]], L]
        for u0, u1 in zip(moc[::2], moc[1::2]):
            k_ = [dat(u, v, .055) for u in (u0, u1)]
            with k.chat("go-tron"):
                k.ong(nep, k_, .022, 4, lech=.2)
    return dat, ry


def o_du(k, x, z, R, y0, y1, n=8, coc="#8a6a48", nghieng=0.0, rem=.14, soc=True):
    """Ô che nắng: vải căng giữa các gọng, có diềm; ô màu "mau"."""
    with k.chat("go-tron"):
        k.ong(coc, [(x, 0, z), (x, y1 + .02, z)], .028, 7)
        k.cau(coc, x, y1 + .02, z, .04, .05, .04, 1)
        with k.chi("gan"):
            for i in range(n):
                a = i * TAU / n
                k.ong(coc, [(x, y1 - .5, z), (x + math.sin(a) * R * .55, y1 - .06 - (y1 - y0) * .42, z + math.cos(a) * R * .55)], .01, 4)
    with k.o("mau"), k.chat("vai"):
        m = 3
        for i in range(n):
            def f(u, v):
                a, r = (i + u) * TAU / n, R * (1 - v) + .02
                cang = 1 - .055 * 4 * u * (1 - u) * (1 - v)  # vải võng vào giữa hai gọng
                return x + math.sin(a) * r * cang, y0 + (y1 - y0) * (1 - (1 - v) ** 1.25) - .05 * u * (1 - u) * (1 - v), z + math.cos(a) * r * cang
            c = ("#ffffff", "#efeadf")[i % 2] if soc else "#ffffff"
            luoi(k, c, f, m, 3, hai=True)
            luoi(k, mau(c) * .92, lambda u, v: np.array(f(u, 0)) - (0, rem * (1 - v) * (1 - .25 * abs(math.sin(u * math.pi * 3))), 0), m * 2, 1, hai=True)


def ghe_nam(k, x, z, dai, rong, cao, lung, go="#9a7348", nem=None):
    """Ghế nằm bãi biển, đầu về -z: khung gỗ, nan, lưng ngả. lung: góc ngả lưng."""
    ZL = z - dai * .16
    with k.chat("go-tron"):
        for s in (1, -1):
            k.hop(go, x + s * (rong / 2 - .025), cao, z, .05, .08, dai, vat=.008)
            for q in (-.42, .42):
                k.hop(go, x + s * (rong / 2 - .035), cao / 2, z + q * dai, .06, cao, .07, vat=.008)
        for i in range(9):
            que(k, go, x, cao + .03, ZL + .05 + i * (z + dai / 2 - ZL - .08) / 8, rong - .1, .02, .075, lech=.2)
        with k.tai(x, cao + .04, ZL, rx=lung):
            for s in (1, -1):
                k.hop(go, s * (rong / 2 - .07), 0, -dai * .2, .045, .05, dai * .4, vat=.006)
            for i in range(6):
                que(k, go, 0, .03, -.05 - i * dai * .4 / 6, rong - .14, .02, .075, lech=.2)
    if nem:
        with k.chat("vai"):
            k.hop(nem, x, cao + .085, (ZL + z + dai / 2) / 2, rong - .12, .09, z + dai / 2 - ZL - .04, vat=.035)
            with k.tai(x, cao + .04, ZL, rx=lung):
                k.hop(nem, 0, .085, -dai * .2, rong - .12, .09, dai * .4, vat=.035)
                k.hop("#c9b48a", 0, .16, -dai * .33, rong - .26, .09, .24, vat=.04)
