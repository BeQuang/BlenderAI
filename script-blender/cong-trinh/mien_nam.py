"""Miền Nam: chợ Bến Thành, Bưu điện Trung tâm Sài Gòn, Landmark 81, Dinh Độc Lập, trụ sở UBND TP.HCM, Nhà hát Thành phố,
Bitexco, chợ Bình Tây, Toà Thánh Tây Ninh, Bến Nhà Rồng, chùa Khmer Nam Bộ, nhà cổ Bình Thuỷ."""
from bo_phan import *

don_canh()
mac_dinh()
REU = "#4a4a3e"


# ===== HÀM RIÊNG =====
_tuong_that, _vien_that, _ruot_that = tuong_vom, vien_vom, ruot_vom


def tuong_vom(k, a, b, cao, lo=(), day=.3, y=0.0, c=VOI_VANG, chat="voi", oc=2.6, n=6, trong=False, c_trong=None, hoi=None, xa="to", c_lo="#2c2722"):
    """Như tuong_vom của bo_phan, nhưng bản nhẹ là một tấm liền. xa: "to" lỗ cửa tô màu tối, "that" khoét thật (cổng đi xuyên qua), None không có bản nhẹ."""
    oc /= k.S
    with k.chi("gan"):
        r = _tuong_that(k, a, b, cao, lo, day, y, c, chat, oc, n, trong, c_trong, hoi)
    if xa == "that":
        with k.chi("xa"):
            _tuong_that(k, a, b, cao, lo, day, y, c, chat, 99, 4, trong, c_trong, hoi)
    elif xa:
        a_, L = np.asarray(a, float), math.dist(a, b)
        with k.chi("xa"), k.chat(chat), k.tai(a_[0], y, a_[1], ry=r[1]):
            P = [(0, 0), (L, 0), (L, cao)] + ([(L / 2, cao + hoi)] if hoi else []) + [(0, cao)]
            for z, d in ((day / 2, 1), (-day / 2, -1)):
                k.them([(u, v, z) for u, v in P], [list(range(len(P)))[::d]], c)
            k.them([(0, cao, day / 2), (L, cao, day / 2), (L, cao, -day / 2), (0, cao, -day / 2)], [[0, 1, 2, 3]], c)
            for q in lo:
                u, w, y0, h = q[:4]
                Q = [(u - w / 2, y0), (u + w / 2, y0)] + [(u + p, y0 + v) for p, v in _day_vom_xa(w, h, q[4] if len(q) > 4 else 1.0)]
                k.them([(p, v, day / 2 + .04) for p, v in Q], [list(range(len(Q)))], c_lo)
    return r


def _day_vom_xa(w, h, cao):
    return [(w / 2 * math.cos(a), h - w / 2 * cao * (1 - math.sin(a))) for a in np.linspace(0, PI, 5)] if cao else [(w / 2, h), (-w / 2, h)]


def vien_vom(k, *a, **kw):
    with k.chi("gan"):
        _vien_that(k, *a, **kw)


def ruot_vom(k, x, y0, z, w, h, cao=1.0, kieu="kinh", **kw):
    with k.chi("gan"):
        if kieu == "chop":
            chop_nhe(k, x, y0, z, w, h, cao, kw.get("chop") or "#3f5f4c")
        else:
            _ruot_that(k, x, y0, z, w, h, cao, kieu, **kw)


def chop_nhe(k, x, y0, z, w, h, cao=1.0, c="#3f5f4c", la=7):
    """Cửa chớp gỗ hai cánh khoảng 60 tam giác: nền, khung nổi và các lá chớp nghiêng gộp một mảnh."""
    c, r = mau(c), w / 2 * cao
    P = [(-w / 2, 0), (w / 2, 0)] + _day_vom_xa(w, h, cao)
    with k.chat("son"):
        k.them([(x + a, y0 + b, z) for a, b in P], [list(range(len(P)))], c * .7)
        for u, v, a, b in ((0, h / 2, .14, h), (-w / 2 + .05, (h - r) / 2, .1, h - r), (w / 2 - .05, (h - r) / 2, .1, h - r), (0, h - r, w, .12), (0, (h - r) * .42, w, .12)):
            op(k, c, x + u, y0 + v, z, a, b, .06)
        V, F = [], []
        for s in (-1, 1):
            for j in range(la):
                a, b, n = y0 + (j + .15) * (h - r) / la, y0 + (j + .85) * (h - r) / la, len(V)
                u, v = sorted((x + s * .07, x + s * (w / 2 - .1)))
                V += [(u, a, z + .05), (v, a, z + .05), (v, b, z + .01), (u, b, z + .01)]
                F.append([n, n + 1, n + 2, n + 3])
        k.them(V, F, c * .92)


def phong_hoa(k, manh=.35, chat=("voi", "be-tong", "da"), c=REU):
    """Vệt mưa rêu loang trên vữa cũ: tối dần ở phần trên từng mảng, theo từng dải đứng. Gọi ngay trước k.xong."""
    c = mau(c)
    for (_, _, f0, _, _, noi), V, C in zip(k.D, k.V, k.C):
        if k.H[f0] in chat:
            u, y = V[:, 0] * 1.0 + V[:, 2] * 1.31, V[:, 1]
            t = (y - y.min()) / max(np.ptp(y), .3)
            n = .5 + .3 * np.sin(u * 2.7 + 1) + .3 * np.sin(u * 6.1 + y * .7) + .2 * np.sin(u * 1.1 - y * 1.9)
            q = (np.clip(n * (.35 + .75 * t), 0, 1) * manh * (.35 if noi == "xa" else 1))[:, None]
            C[:] = C * (1 - q) + c * q


def mat_cua(k, a, b, cao, lo, y=0.0, c=VOI_VANG, vien="#efe6d0", day=.4, kieu="kinh", lui=.12, chat="voi", oc=2.6, n=6, trong=False, day_vien=.18, sau=.08, khoa=True, nguong=True, **kw):
    """Mảng tường có dãy cửa hoàn chỉnh. lo: [(u, w, y0, h, cao_vom[, kieu])]."""
    dat, ry = tuong_vom(k, a, b, cao, [q[:5] for q in lo], day, y, c, chat, oc, n, trong)
    for q in lo:
        u, w, y0, h, vm = q[:5]
        ki = q[5] if len(q) > 5 else kieu
        with k.tai(*dat(u, y0, day / 2), ry=ry):
            if ki:
                ruot_vom(k, 0, 0, -lui, w, h, vm, ki, n=n, **kw)
            if vien:
                with k.chat("voi" if chat == "voi" else "da"):
                    vien_vom(k, vien, 0, 0, 0, w, h, vm, day_vien, sau, n, khoa)
                    if nguong and y0 > .3:
                        op(k, vien, 0, -.09, 0, w + 2 * day_vien + .2, .18, sau * 2)
    return dat, ry


def con_tien(k, c, a, b, y, cao=.9, buoc=.32, tru=0, day=.26, canh=4):
    """Lan can con tiện nhẹ từ a tới b (x, z); tru: số nhịp có trụ vuông."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    L = float(np.linalg.norm(b - a))
    with k.tai(a[0], y, a[1], ry=math.atan2(-(b - a)[1], (b - a)[0])):
        for v, h in ((0, .14), (cao - .14, .14)):
            hop(k, c, L / 2, v, 0, L, h, day, vat=0)
        with k.chi("xa"):
            hop(k, mau(c) * .72, L / 2, .14, 0, L, cao - .28, .08, vat=0)
        for i in range(tru + 1 if tru else 0):
            hop(k, c, i * L / tru, 0, 0, day * 1.4, cao + .08, day * 1.4, vat=0)
        n = max(2, round(L / buoc))
        with k.chi("gan"):
            for i in range(n):
                lang_tru(k, c, [(.14, .045), (.14 + (cao - .28) * .35, .09), (cao - .14, .04)], canh, x=(i + .5) * L / n, dau=False)


def khoi_nha(k, x0, x1, z0, z1, y, h, tang, buoc=4.0, c=VOI_VANG, vien="#efe6d0", mat=(0, 1, 2, 3), le=0.0, chat="voi", **kw):
    """Khối nhà chữ nhật nhiều tầng cửa giống nhau. tang: [(y0, w, h, cao_vom[, kieu])], cùng w; mat: 0 trước, 1 phải, 2 sau, 3 trái."""
    P = {0: ((x0, z1), (x1, z1)), 1: ((x1, z1), (x1, z0)), 2: ((x1, z0), (x0, z0)), 3: ((x0, z0), (x0, z1))}
    for q in mat:
        a, b = P[q]
        L = math.dist(a, b)
        n = max(1, int((L - 2 * le) // buoc))
        us = [L / 2 + (i - (n - 1) / 2) * (L - 2 * le) / n for i in range(n)]
        mat_cua(k, a, b, h, [(u, t[1], t[0], t[2], t[3], *t[4:]) for u in us for t in tang], y, c, vien, chat=chat, **{"oc": 9, "n": 4, "khoa": False} | kw)


def oval(k, c, c2, x, y, z, w, h):
    """Cửa tròn mắt bò có viền trên mặt +z."""
    P = [(math.cos(a) * w / 2, math.sin(a) * h / 2) for a in np.linspace(0, TAU, 16, endpoint=False)]
    with k.chat("voi"):
        k.them([(x + a * m, y + b * m, z + d) for m, d in ((1.32, 0), (1.32, .12), (1, .12), (1, .02)) for a, b in P], [[j * 16 + i, j * 16 + (i + 1) % 16, j * 16 + 16 + (i + 1) % 16, j * 16 + 16 + i] for j in range(3) for i in range(16)], c)
    with k.chat("kinh"):
        k.them([(x + a, y + b, z + .02) for a, b in P], [list(range(16))], c2)


def mai_doc(k, c, x, z, X, Z, Xt, Zt, h, y, hang=6):
    """Mái bốn dốc phẳng lợp đá: mép dưới nửa cỡ X, Z; mép trên nửa cỡ Xt, Zt. Có gờ nóc và viền chì ở góc."""
    P = lambda t: [(x + sx * (X + (Xt - X) * t), y + h * t, z + sz * (Z + (Zt - Z) * t)) for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
    c = mau(c)
    with k.chat("dat-nung"):
        for i in range(hang):
            a, b = P(i / hang), P((i + 1) / hang)
            for q in range(4):
                A, B, C, D = (np.array(v) for v in (a[q], a[(q + 1) % 4], b[(q + 1) % 4], b[q]))
                n = max(2, round(np.linalg.norm(B - A) / 5))
                V = [A + (B - A) * j / n for j in range(n + 1)] + [D + (C - D) * j / n for j in range(n + 1)]
                k.them(V, [[j, j + 1, n + 2 + j, n + 1 + j] for j in range(n)], c * rng_uv.uniform(.86, 1.12, len(V))[:, None])
        k.them(P(1), [[0, 1, 2, 3]], c * .9)
        a, b = P(0), P(1)
        for q in range(4):
            k.ong(c * .75, [a[q], b[q]], .14, 5), k.ong(c * .75, [b[q], b[(q + 1) % 4]], .14, 5)
    return y + h


def hop(k, c, x, y, z, w, h, d, vat=0, **kw):
    """Hộp đặt theo đáy, mặc định cạnh sắc: ở cỡ nhà cửa mép vát không thấy mà tốn gấp ba tam giác."""
    kw.setdefault("chia", max(3.2 / k.S, max(w, h, d) / 5))
    return k.hop(c, x, y + h / 2, z, w, h, d, vat=vat, **kw)


def mat_doc(k, c, P, chat="ngoi", day=.1, oc=2.2, duoi=None, lech=.05):
    """Mặt mái phẳng qua 4 điểm: mép dưới trái, dưới phải, trên phải, trên trái (3 điểm thì trên là chóp). Vân chạy theo dốc."""
    P = [np.array(p, float) for p in P]
    if len(P) == 3:
        P.append(P[2])
    if np.cross(P[1] - P[0], P[2] - P[0])[1] < 0:
        P = [P[1], P[0], P[3], P[2]]
    e = (P[1] - P[0]) / np.linalg.norm(P[1] - P[0])
    oc /= k.S
    n, m = max(1, math.ceil(np.linalg.norm(P[1] - P[0]) / oc)), max(1, math.ceil(np.linalg.norm((P[2] + P[3] - P[0] - P[1]) / 2) / oc))
    V = np.array([(P[0] * (1 - s) + P[1] * s) * (1 - t) + (P[3] * (1 - s) + P[2] * s) * t for t in np.linspace(0, 1, m + 1) for s in np.linspace(0, 1, n + 1)])
    d = V - P[0]
    u = d @ e
    v = np.linalg.norm(d - u[:, None] * e, axis=1)
    F = [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in range(m) for i in range(n)]
    g = np.array([0, day, 0])
    with k.chat(chat):
        k.them(V + g, F, mau(c) * rng_uv.uniform(1 - lech, 1 + lech, len(V))[:, None], uv=np.c_[u, v])
        for a, b in ((P[0], P[1]), (P[1], P[2]), (P[2], P[3]), (P[3], P[0])):
            if np.linalg.norm(a - b) > .01:
                k.them([a, b, b + g, a + g], [[0, 1, 2, 3]], mau(c) * .8)
    if duoi:
        with k.chat(chat):
            k.them(V, [f[::-1] for f in F], mau(duoi), uv=np.c_[u, v])


def mai(k, x, z, W, D, y, h, dua=.6, kieu="ho", chat="ngoi", c=NGOI_DO, bo="#b06a50", ngang=True, tuong=None, chat_tuong="voi", seno="#d9d2c0", duoi=None, noc=.22):
    """Mái cho khối W x D (W dọc nóc): "ho" bốn dốc, "hoi" hai dốc có tường hồi. seno: tấm bê tông dưới mái."""
    a, b = W / 2 + dua, D / 2 + dua
    with k.tai(x, 0, z, ry=0 if ngang else V2):
        if seno:
            with k.chat("be-tong"):
                hop(k, seno, 0, y, 0, 2 * a + .1, .16, 2 * b + .1, vat=.01)
            y += .16
        r = max(a - b, 0) if kieu == "ho" else a
        T = y + h
        for s in (1, -1):
            mat_doc(k, c, [(-s * a, y, s * b), (s * a, y, s * b), (s * r, T, 0), (-s * r, T, 0)], chat, duoi=duoi)
            if kieu == "ho":
                mat_doc(k, c, [(s * a, y, s * b), (s * a, y, -s * b), (s * r, T, 0)], chat, duoi=duoi)
            elif tuong:
                with k.chat(chat_tuong):
                    yy = h * (1 - D / 2 / b)
                    k.them([(s * W / 2, y, s * D / 2), (s * W / 2, y, -s * D / 2), (s * W / 2, y + yy, -s * D / 2), (s * W / 2, T, 0), (s * W / 2, y + yy, s * D / 2)], [[0, 1, 2, 3, 4]], tuong)
        with k.chat(chat if chat != "ngoi" else "dat-nung" if noc > .3 else chat):
            if r > .05:
                thanh(k, bo, (-r - .05, T + .1, 0), (r + .05, T + .1, 0), noc, noc * .8)
            if kieu == "ho":
                for sx in (1, -1):
                    for sz in (1, -1):
                        thanh(k, bo, (sx * a, y + .12, sz * b), (sx * r, T + .1, 0), noc * .85, noc * .7)
    return T


def dun(k, c, P, z0, z1, sau=True, c_vien=None):
    """Đùn hình phẳng P (ngược chiều kim đồng hồ, nhìn từ +z) từ z0 tới z1. sau=False: bỏ mặt lưng."""
    n = len(P)
    V, F = [(a, b, z1) for a, b in P], [list(range(n))]
    if sau:
        V += [(a, b, z0) for a, b in P]
        F.append(list(range(n, 2 * n))[::-1])
    k.them(V, F, c)
    V, F = [], []
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        F.append([len(V) + j for j in range(4)])
        V += [(a[0], a[1], z1), (a[0], a[1], z0), (b[0], b[1], z0), (b[0], b[1], z1)]
    k.them(V, F, c if c_vien is None else c_vien)


def luoi_mat(k, f, us, ts, c, lat=False, lech=0.0):
    """Mặt cong f(u, t) -> (x, y, z); mặt nhìn thấy là phía u x t."""
    V = [f(u, t) for u in us for t in ts]
    m = len(ts)
    F = [[i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1] for i in range(len(us) - 1) for j in range(m - 1)]
    C = mau(c) * (1 + rng_uv.uniform(-lech, lech, len(V)))[:, None] if lech else c
    k.them(V, [q[::-1] for q in F] if lat else F, C)


def ngon_lua(w, h, n=5):
    """Hình vòm mũi giáo (vòm ngọn lửa) rộng w cao h, chân ở (0, 0)."""
    t = np.linspace(0, 1, n + 1)
    phai = [(w / 2 * (1 + .12 * math.sin(PI * a) - a ** 2.2), h * a) for a in t]
    return phai + [(-x, y) for x, y in phai[-2::-1]]


def dong_ho(k, x, y, z, r, nen="#eeeadc", vien="#2f6f9c", so=12):
    """Mặt đồng hồ tròn trên mặt +z, chỉ 10 giờ 10."""
    P = [(math.cos(a), math.sin(a)) for a in np.linspace(0, TAU, 24, endpoint=False)]
    with k.chat("son"):
        for c, q, d in ((vien, r * 1.18, .06), (nen, r, .1)):
            da_giac(k, c, [(a * q, b * q) for a, b in P], z + d, d, x, y)
        with k.chi("gan"):
            for i in range(so):
                a = i * TAU / so
                op(k, vien, x + math.sin(a) * r * .82, y + math.cos(a) * r * .82, z + .1, r * .07, r * .24, .02, rz=-a)
        for a, d, w in ((-TAU * 50 / 360, .5, .1), (TAU * 60 / 360, .74, .07)):
            op(k, "#23282b", x + math.sin(a) * r * d / 2, y + math.cos(a) * r * d / 2, z + .1, r * w, r * d, .05, rz=-a)


def day(n, L):
    """n vị trí cách đều trên đoạn dài L, tính từ đầu đoạn."""
    return [(i + .5) * L / n for i in range(n)]


def cuon_vom(k, ds, yc, y0=0.0, n=16, cc="#f2ebe0", x=0.0, z=0.0, lech=0.0):
    """Kéo mặt cắt ds = [(r, z[, màu dải sau nó])] theo đường: chân phải, vòm bán nguyệt tâm (x, yc), chân trái. Đi từ mép trong ra mép ngoài thì mặt hướng ra +z."""
    A = np.linspace(0, PI, n + 1)
    duong = [(1, 0, y0 - yc)] + [(math.cos(a), math.sin(a), 0) for a in A] + [(-1, 0, y0 - yc)]
    for p, q in zip(ds, ds[1:]):
        V = [(x + r * a, yc + r * b + d, z + zz) for r, zz in (p[:2], q[:2]) for a, b, d in duong]
        m = len(duong)
        k.them(V, [[i, m + i, m + i + 1, i + 1] for i in range(m - 1)], p[2] if len(p) > 2 else cc, lech=lech)


def tuong_nguoi(k, c, x, y, z, h, tay="tren", canh=0):
    """Tượng người đắp nổi gợi hình, cao h: áo dài, thân, đầu; tay "tren" giơ đỡ, "xuoi" buông; canh: sải cánh thiên thần."""
    with k.tai(x, y, z, s=h / 2):
        k.tien(c, [(0, .3, .24), (.5, .24, .2), (1.0, .23, .19), (1.25, .17, .14), (1.55, .25, .17), (1.66, .1, .1), (1.72, .08, .08)], 8)
        k.cau(c, 0, 1.86, .02, .13, .17, .14, muc=1)
        for s in (1, -1):
            P = [(s * .23, 1.55, 0), (s * .42, 1.75, .02), (s * .2, 2.08, 0)] if tay == "tren" else [(s * .24, 1.55, 0), (s * .33, 1.2, .05), (s * .2, .95, .2)]
            k.ong(c, P, [.07, .06, .05], 5)
            if canh:
                P = [(0, 0), (.25, -.75), (.55, -.55), (.8, -.2), (1.0, .35), (.95, .75), (.6, .5), (.25, .35)]
                dun(k, c, [(s * a * canh, 1.35 + b * canh) for a, b in (P if s > 0 else P[::-1])], -.2, -.1)


# ===== CHỢ BẾN THÀNH =====
def sap_hang(k, x, y, z, w, h, sau=1.6):
    """Gian hàng nhìn từ ngoài vào: nền tối, kệ và hàng nhiều màu, biển hiệu."""
    with k.chi("gan"):
        with k.chat("son"):
            k.them([(x - w / 2 - .4, y, z - sau), (x + w / 2 + .4, y, z - sau), (x + w / 2 + .4, y + h, z - sau), (x - w / 2 - .4, y + h, z - sau)], [[0, 1, 2, 3]], "#37312c")
            op(k, ("#a8322a", "#2c5f86", "#3f7350", "#c98a2e")[rng.integers(4)], x, y + h * .74, z - sau + .1, w * .95, .55, .08)
        with k.chat("vai"):
            for i in range(3):
                for t in (0, 1):
                    m = w / 3
                    hop(k, ("#c0563f", "#d6a445", "#5d8a6a", "#4f78a0", "#cfc4ac", "#8d4a6a", "#dd8f3f")[rng.integers(7)], x - w / 2 + (i + .5) * m, y + (.0 if t == 0 else 1.0), z - sau + .7 - t * .3, m * .82, rng.uniform(.75, .98), .6)


def cho_ben_thanh():
    """Chợ Bến Thành (1914), thật khoảng 100 x 110 m; mẫu tỉ lệ 1:2 (50 x 57 m). Cửa Nam có tháp đồng hồ bốn mặt mái ngói,
    hàng hiên cửa vòm chạy quanh, hai nhà lồng giao chữ thập, mái ngói hai cấp."""
    k = mo("cho-ben-thanh", sai=.012)
    k.bam_bui = .25
    T, K, K2, NG, D = "#efd6b8", "#f6ead6", "#dcc4a4", "#a4573f", 110
    XANH = "#3f7f93"

    def cong(R, H, vom, ten, thap=False):
        """Một cửa chợ quay +z ở mặt phẳng z = 0: khối cổng nửa rộng R, cao H, vòm lớn ở giữa."""
        w, h = vom
        for s in (1, -1):  # hai cánh thấp
            a, b = sorted((s * w * 1.12, s * R))
            u = (b - a) / 2
            mat_cua(k, (a, 0), (b, 0), H, [(u, (b - a) * .56, .2, H * .4, 0, "chop")], .2, T, K, .5, lui=.35, chop=XANH, day_vien=.25)
            with k.chat("voi"):
                x = (a + b) / 2
                op(k, K, x, H * .42 + .9, 0.25, (b - a) * .62, .3, .5)
                op(k, K2, x, H * .72, .25, 1.5, 1.7, .1), op(k, "#8a5a44", x, H * .72, .33, .95, 1.15, .06)
                with k.chi("gan"):
                    for i in range(6):
                        op(k, K2, x + (i - 2.5) * (b - a) * .1, H * .53, .25, .22, 1.0, .1)
                for q in (a + .35, b - .35):
                    op(k, K, q, .2 + H / 2, .25, .7, H, .22)
                hop(k, T, s * (R - .2), .2, -4, .5, H, 8), hop(k, K, s * (R - .1), H - .1, -4, 1.0, .4, 8.8)
        tuong_vom(k, (-w * 1.12, .1), (w * 1.12, .1), H + 1.1, [(w * 1.12, w, 0, h, 1)], .9, .2, T, xa="to")
        vien_vom(k, K, 0, .2, .55, w, h, 1, .45, .22, 10)
        with k.chat("voi"):
            hop(k, K, 0, H, -3.8, 2 * R + .6, .3, 9.2), hop(k, K, 0, H + .3, -3.8, 2 * R + 1.2, .3, 9.8)
            for s in (1, -1):
                for d in (.35, 1.5):
                    op(k, K, s * (w * 1.12 - d + .1), .2 + H * .55, .55, .6, H * 1.05, .25)
            hop(k, K, 0, H + .9, -.2, w * 2.4, .45, 1.9)
            for s in (1, -1):  # vai bậc
                hop(k, T, s * (w * 1.12 + (R - w * 1.12) * .3), H + .4, -.3, (R - w * 1.12) * .6, .9, .7), hop(k, K, s * (w * 1.12 + (R - w * 1.12) * .3), H + 1.3, -.3, (R - w * 1.12) * .64, .22, .95)
            hop(k, "#b9ab95", 0, H + .3, -4, 2 * R - .5, .12, 7.6)
        with k.chat("son"):  # lòng cổng: trần tối, đèn, hàng hoá hai bên
            k.them([(-w * .8, .2, -5), (w * .8, .2, -5), (w * .8, h, -5), (-w * .8, h, -5)], [[0, 1, 2, 3]], "#2c2824")
            with k.chi("gan"):
                op(k, "#a8322a", 0, h * .52, -4.8, w * .96, 1.1, .1)
                for i in range(5):
                    op(k, "#efe3bd", (i - 2) * w * .18, h * .52 - 1.1, -4.8, w * .13, .35, .08)
        for s in (1, -1):
            sap_hang(k, s * w * .28, .2, -2.6, w * .36, h * .45)
        chu(k, "#6a3324", ten, 0, H + (1.4 if thap else .32), .7 if thap else .62, 1.95 if thap else .85, .3)
        with k.chi("xa"), k.chat("son"):
            if thap:
                op(k, "#8a5a48", 0, H + 2.3, .55, 13, .9, .1)

    with k.tai(0, 0, 27.5, s=.5):
        with k.chat("gach-via"):
            hop(k, "#a59d8e", 0, 0, -D / 2, 104, .2, D + 7)
        with k.tai(0, 0, 3.5):
            cong(17, 9.2, (6.2, 7.8), "CHỢ BẾN THÀNH", True)
        # --- tháp đồng hồ
        y0, y1, R = 9.4, 23.6, 6.3
        with k.tai(0, 0, -3.6):
            with k.chat("voi"):
                hop(k, T, 0, y0, 0, 2 * R, y1 - y0, 2 * R, chia=2.6)
                hop(k, K, 0, y0 + 2.9, 0, 2 * R + .9, .4, 2 * R + .9)
                for q in bon_mat(k):
                    for s in (1, -1):  # trụ góc loe chân
                        da_giac(k, T, [(-1.25, 0), (1.25, 0), (.95, 11.2), (-.95, 11.2)], R + .45, .6, s * (R - .85), y0 + .2)
                        op(k, K, s * (R - .85), y0 + 11.6, R, 2.4, .5, .7)
                        with k.chi("gan"):
                            for d in (-.4, .4):
                                op(k, K2, s * (R - .85) + d, y0 + 7.4, R + .45, .18, 6.0, .06)
                    op(k, K, 0, y0 + 3.55, R, 7.6, .35, .35), op(k, K, 0, y0 + 11.5, R, 8, .4, .3)
                    da_giac(k, K2, [(math.cos(a) * 2.9, math.sin(a) * 2.9) for a in np.linspace(0, TAU, 24, endpoint=False)], R + .1, 0, 0, y0 + 7.7)
                    for i in range(5):  # ô thoáng dưới diềm
                        op(k, "#57463a", (i - 2) * 1.55, y1 - 1.25, R, 1.1, 1.2, .03)
                    with k.chi("gan"):
                        for i in range(6):
                            op(k, K, (i - 2.5) * 1.55, y1 - 1.25, R, .28, 1.5, .22)
                        for s in (1, -1):  # hoa văn góc mặt đồng hồ
                            for v in (5.2, 10.2):
                                op(k, K2, s * 2.9, y0 + v, R, .9, .55, .1)
                [hop(k, K, 0, y1 - .4 + i * .3, 0, 2 * R + .7 * (i + 1), .3, 2 * R + .7 * (i + 1)) for i in range(3)]
            for q in bon_mat(k):
                dong_ho(k, 0, y0 + 7.7, R + .1, 2.15, vien=XANH)
                with k.chat("go-tron"), k.chi("gan"):  # kèo đỡ mái
                    for i in range(8):
                        thanh(k, "#6b4a38", ((i - 3.5) * 1.75, y1 + .25, R - .2), ((i - 3.5) * 1.9, y1 + .5, R + 2.3), .22, .3)
        T1 = mai(k, 0, -3.6, 2 * R, 2 * R, y1 + .45, 2.7, 2.5, "ho", c=NG, seno="#e6d6bd", duoi=None, noc=.4)
        with k.chat("ngoi"):
            hop(k, NG, 0, T1 - .7, -3.6, 1.6, .5, 1.6)
        with k.chat("be-tong"):
            k.tien("#8a5a48", [(T1 - .2, .5), (T1 + .3, .34), (T1 + .6, .42), (T1 + 1.1, .16), (T1 + 2.4, .05)], 8, tam=(0, -3.6))
        with k.chi("xa"):
            with k.chat("voi"):
                hop(k, T, 0, y0, -3.6, 2 * R, y1 - y0, 2 * R)
            with k.tai(0, y0 + 7.7, -3.6):
                for q in bon_mat(k):
                    with k.chat("son"):
                        for c, u, d in ((XANH, 2.5, .5), ("#eeeadc", 2.1, .56)):
                            k.them([(math.cos(a) * u, math.sin(a) * u, R + d) for a in np.linspace(0, TAU, 8, endpoint=False)], [list(range(8))], c)
        # --- ba cửa kia
        for x, z, ry, t in ((0, -D - 2.5, PI, "CỬA BẮC"), (51.5, -55, V2, "CỬA ĐÔNG"), (-51.5, -55, -V2, "CỬA TÂY")):
            with k.tai(x, 0, z, ry=ry):
                cong(13, 7.6, (5.2, 6.4), t)
        # --- hàng hiên vòm quanh chợ
        doan = [((-49, 0), (-17, 0)), ((17, 0), (49, 0)), ((49, 0), (49, -42)), ((49, -68), (49, -D)), ((49, -D), (13, -D)), ((-13, -D), (-49, -D)), ((-49, -D), (-49, -68)), ((-49, -42), (-49, 0))]
        for a, b in doan:
            L = math.dist(a, b)
            n = round(L / 6.2)
            dat, ry = tuong_vom(k, a, b, 5.7, [(u, 4.7, 0, 4.3, .75) for u in day(n, L)], .5, .2, T)
            with k.tai(a[0], 0, a[1], ry=ry):
                for i, u in enumerate(day(n, L)):
                    with k.chat("voi"):
                        vien_vom(k, K, u, .2, .25, 4.7, 4.3, .75, .25, .12, 6)
                    if i % 3 == 1:
                        ruot_vom(k, u, .2, -1.2, 4.9, 4.4, .7, "chop", chop=XANH)
                    else:
                        sap_hang(k, u, .2, -.6, 4.6, 4.3)
                with k.chat("voi"):
                    for i in range(n + 1):
                        op(k, K, min(max(i * L / n, .5), L - .5), 3.05, .25, .85, 5.7, .22)
                    hop(k, K, L / 2, 5.55, 0, L + .8, .3, 1.3), hop(k, K, L / 2, 5.85, 0, L + .3, .5, .7)
                with k.chat("vai"), k.chi("gan"):  # mái bạt trước vài gian
                    for i, u in enumerate(day(n, L)):
                        if i % 3 == 0:
                            c = ("#b5493a", "#4b7d8c", "#c99a45")[(i // 3) % 3]
                            k.hop(c, u, 3.75, 1.35, 4.6, .06, 2.3, rx=.3, vat=0), op(k, mau(c) * .8, u, 3.25, 2.4, 4.6, .35, .04)
        # --- mái ngói: bốn góc, mỗi góc hai nhà nóc dọc, và nhà lồng chữ thập cao hơn có cửa thoáng
        for sx in (1, -1):
            for z in (-25.2, -84.8):
                for x in (18.7, 38.7):
                    LZ = 49
                    mai(k, sx * x, z, LZ, 20, 5.9, 4.2, .1, "ho", c=NG, ngang=False, seno=None, noc=.4)
                    with k.tai(sx * x, 0, z, ry=V2):  # cửa trời trên nóc
                        with k.chat("voi"):
                            hop(k, "#c7b295", 0, 9.0, 0, 25, 1.5, 3.4)
                        for s in (1, -1):
                            mat_doc(k, NG, [(-s * 13.2, 10.4, s * 2.6), (s * 13.2, 10.4, s * 2.6), (s * 13.2, 11.6, 0), (-s * 13.2, 11.6, 0)])
                        with k.chat("son"), k.chi("gan"):
                            for s in (1, -1):
                                with k.tai(ry=0 if s > 0 else PI):
                                    for i in range(8):
                                        op(k, "#4b423a", (i - 3.5) * 3.05, 9.95, 1.7, 2.5, .6, .03)
        for ngang, L, x, z in ((False, 104, 0, -58), (True, 97, 0, -55)):
            W = 17
            with k.tai(x, 0, z, ry=0 if ngang else V2):
                with k.chat("voi"):
                    hop(k, T, 0, 5.8, 0, L - 1, 4.6, W)
                    for s in (1, -1):
                        op(k, K, 0, 10.2, W / 2 * 1, L - 1, .3, .2) if s > 0 else None
                with k.chat("son"):
                    for s in (0, PI):
                        with k.tai(ry=s):
                            n = 22
                            for i in range(n):
                                u = (i - (n - 1) / 2) * (L - 4) / n
                                if abs(u) > W / 2 + 1:
                                    op(k, "#4b423a", u, 9.2, W / 2, 3.1, 1.3, .03)
                                    with k.chi("gan"):
                                        for d in (-.55, .55):
                                            op(k, K, u + d, 9.2, W / 2 + .03, .14, 1.3, .06)
            mai(k, x, z, L - 1, W, 10.4, 3.9, .9, "hoi", c=NG, ngang=ngang, seno=None, tuong=T, noc=.45)
    phong_hoa(k, .08)
    k.xong(ao=.9, dam=.55)


# ===== BƯU ĐIỆN TRUNG TÂM SÀI GÒN =====
def buu_dien():
    """Bưu điện Trung tâm Sài Gòn (1891): mặt tiền thật khoảng 66 m, mẫu tỉ lệ 0,8 (53 x 50 m). Khối giữa ba tầng có cổng vòm lớn và đồng hồ,
    hai cánh hai tầng cửa vòm chớp xanh, hai đầu hồi nhô, sau là gian đại sảnh mái vòm."""
    k = mo("buu-dien-sai-gon", sai=.012)
    k.bam_bui = .2
    T, K, K2, NG, CH = "#eab95c", "#f5ecd8", "#dccda9", "#ab5b42", "#2f6b52"
    Y0, Y1, Y2, Y3 = .9, 6.3, 11.6, 16.6

    def canh_cua(us, w1=1.45, w2=1.75):
        return [(u, w1, .9, 2.9, .25, "chop") for u in us], [(u, w2, .75, 3.5, 1, "chop") for u in us]

    def mang(a, b, us, w1=1.45, w2=1.75):
        """Mảng tường hai tầng từ a tới b."""
        d, t = canh_cua(us, w1, w2)
        L = math.dist(a, b)
        dat, ry = mat_cua(k, a, b, Y1 - Y0, d, Y0, T, K, .4, chop=CH, lui=.18)
        mat_cua(k, a, b, Y2 - Y1, t, Y1, T, K, .4, chop=CH, lui=.18)
        with k.tai(a[0], 0, a[1], ry=ry), k.chat("voi"):
            op(k, K2, L / 2, Y0 + .3, .2, L, .6, .15), op(k, K, L / 2, Y1, .2, L + .3, .45, .3), op(k, "#7fa08c", L / 2, Y2 - .55, .2, L, .22, .05), op(k, K, L / 2, Y1 + .55, .2, L, .1, .1)
            with k.chi("gan"):
                moc = [0] + [(p + q) / 2 for p, q in zip(us, us[1:])] + [L]
                for i, u in enumerate(moc):
                    u = min(max(u, .4), L - .4)
                    op(k, K, u, (Y1 + Y2) / 2 - .1, .2, .5, Y2 - Y1 - 1.0, .16), op(k, K2, u, Y2 - 1.0, .2, .72, .4, .22), op(k, K2, u, (Y0 + Y1) / 2 + .1, .2, .62, Y1 - Y0 - 1.1, .1)
                    op(k, "#c98f3f", u, (Y1 + Y2) / 2 + .8, .36, .26, 1.0, .05)

    def diem(x0, x1, z0, z1, y, h=.9, ra=.5):
        """Gờ mái chạy quanh khối."""
        x, z, w, d = (x0 + x1) / 2, (z0 + z1) / 2, x1 - x0, z1 - z0
        with k.chat("voi"):
            hop(k, K, x, y, z, w + ra, h * .35, d + ra), hop(k, K, x, y + h * .35, z, w + ra * 2, h * .3, d + ra * 2), hop(k, K2, x, y + h * .65, z, w + ra, h * .35, d + ra)

    with k.tai(0, 0, 20, s=.8):
        with k.chat("da"):
            hop(k, "#aaa496", 0, 0, -31, 72, .25, 70), hop(k, "#b6afa0", 0, .25, -8, 67.6, Y0 - .25, 16.8), hop(k, "#b6afa0", 0, .25, -38, 37.4, Y0 - .25, 48)
        # --- hai cánh và hai đầu nhô
        for s in (1, -1):
            a, b = sorted((s * 9.6, s * 27.4))
            mang((a, 0), (b, 0), day(6, 17.8))
            a, b = sorted((s * 27.4, s * 33.4))
            mang((a, .7), (b, .7), [3.0], 1.6, 2.0)
            mang(*(((33.4, .7), (33.4, -15)) if s > 0 else ((-33.4, -15), (-33.4, .7))), day(4, 15.7))
            a, b = sorted((s * 18.4, s * 33.4))
            mang((b, -15), (a, -15), day(4, 15))
            with k.chat("voi"):
                hop(k, T, s * 27.5, Y0, .3, .3, Y2 - Y0, .8)
            diem(*sorted((s * 9.6, s * 27.4)), -15, .2, Y2), diem(*sorted((s * 27.4, s * 33.4)), -15, .9, Y2)
            with k.chat("voi"):
                op(k, K, s * 30.4, Y2 + 1.3, .3, 3.6, .9, .3), da_giac(k, K, [(-2.1, 0), (2.1, 0), (0, .9)], .75, .5, s * 30.4, Y2 + 1.7)
                hop(k, T, s * 21.4, Y2 - .3, -7.2, 24, .4, 14.8)
            mai(k, s * 21.4, -7.2, 24, 14.6, Y2 + .8, 3.6, .25, "ho", c=NG, seno=None, noc=.45)
        # --- khối giữa: vòm lớn
        R = 3.7
        with k.chat("voi"):
            for s in (1, -1):
                a, b = sorted((s * 5.6, s * 9.6))
                mang((a, 1.6), (b, 1.6), [2.0], 1.15, 1.15)
                hop(k, T, s * 9.5, Y0, .2, .3, Y3 - Y0, 2.9)
        yc = 6.4
        with k.chat("voi"):
            # tường quanh vòm: hình chữ nhật khoét cung
            n = 14
            A = np.linspace(0, PI, n + 1)
            V = [(math.cos(a) * 4.5, yc + math.sin(a) * 4.5, 1.8) for a in A] + [(min(max(math.cos(a) * 9, -5.7), 5.7), min(yc + math.sin(a) * 9, Y2), 1.8) for a in A]
            V[n + 1 + 0] = (5.7, yc, 1.8)
            k.them(V, [[i, n + 1 + i, n + 2 + i, i + 1] for i in range(n)], T)
            for s in (1, -1):
                op(k, T, s * 5.1, (Y0 + yc) / 2, 1.7, 1.25, yc - Y0, .1)
                op(k, K, s * 5.2, (Y0 + yc) / 2 - .2, 1.8, .75, yc - Y0 - .6, .25), op(k, K, s * 5.15, yc, 1.8, 1.4, .4, .35)
                with k.chi("gan"):  # hoa văn hai góc vòm
                    for u, v, q in ((4.9, 10.9, .5), (4.1, 11.0, .35), (5.1, 10.1, .4), (4.7, 9.5, .22), (3.2, 11.15, .22)):
                        k.vanh(K, s * u, v, 1.85, q * .7, q * .3, rx=V2, canh=8, ngang=4)
            cuon_vom(k, [(R, -2.4, "#d9c79c"), (R, 1.8), (R, 2.0), (R + .35, 2.1), (R + .4, 1.95, K2), (R + .75, 1.95), (R + .8, 2.15), (R + 1.05, 2.1), (R + 1.1, 1.8)], yc, Y0, 18, K)
            k.tien(K, [(yc + 4.0, .3), (yc + 4.4, .55), (yc + 5.0, .6), (yc + 5.4, .3)], 8, tam=(0, 2.0))
        with k.chat("kinh"), k.o("den"):
            k.them([(R, Y0, -1.6), *[(math.cos(a) * R, yc + math.sin(a) * R, -1.6) for a in np.linspace(0, PI, 15)], (-R, Y0, -1.6)], [list(range(17))], KINH[2])
        with k.chat("son"):
            for i in range(-8, 9):  # nan sắt trong vòm
                u = i * .43
                h = math.sqrt(max(R * R - u * u, 0))
                op(k, "#dcd3bd", u, yc + h / 2, -1.55, .07, h, .06)
            op(k, "#dcd3bd", 0, yc - .15, -1.6, 2 * R, .5, .15)
            with k.chi("gan"):
                for i in range(9):
                    k.cau("#c9972f", (i - 4) * .72, yc - .15, -1.42, .13, muc=0)
            for i in range(3):  # ba cửa lớn
                op(k, "#4a3324", (i - 1) * 2.45, Y0 + 2.1, -1.6, 2.2, 4.2, .12)
                with k.chi("gan"):
                    for s in (1, -1):
                        op(k, "#d9e0da", (i - 1) * 2.45 + s * .5, Y0 + 2.7, -1.48, .75, 2.2, .03), op(k, "#6a4a34", (i - 1) * 2.45 + s * .5, Y0 + .85, -1.48, .75, 1.0, .04)
        dong_ho(k, 0, yc + 1.55, -1.2, 1.15, vien="#39423f")
        loi = "BƯU ĐIỆN"
        for i, t in enumerate(loi):  # chữ uốn theo vòm
            a = (i - (len(loi) - 1) / 2) * .235
            if t != " ":
                with k.tai(math.sin(a) * 2.85, yc + .05 + math.cos(a) * 2.85, 0, rz=-a):
                    chu(k, "#2b3a34", t, 0, 0, -.9, .72, .12)
        with k.chat("son"):  # mái kính che cửa
            k.hop("#59645c", 0, 5.2, 3.3, 8.6, .12, 3.4, rx=.08, vat=0), op(k, "#8f3a2c", 0, 5.0, 4.95, 8.6, .42, .08)
            for s in (1, -1):
                k.ong("#3c4742", [(s * 4.0, Y0, 4.7), (s * 4.0, 5.1, 4.7)], .1, 6), k.ong("#3c4742", [(s * 4.0, 7.2, 1.9), (s * 4.0, 5.3, 4.6)], .05, 4)
        bac(k, "#bab3a4", 0, 0, 7.3, 13, Y0, 5, .5, mat=3)
        # tầng ba
        U = [1.6, 5.9, 8.1, 11.1, 13.3, 17.6]
        mat_cua(k, (-9.6, 1.6), (9.6, 1.6), Y3 - Y2, [(u, 1.3 if 0 < i < 5 else 1.15, 1.35, 2.5, 0, "chop") for i, u in enumerate(U)], Y2, T, K, .4, chop=CH, lui=.18)
        for a, b in (((9.6, 1.6), (9.6, -12)), ((9.6, -12), (-9.6, -12)), ((-9.6, -12), (-9.6, 1.6))):
            mat_cua(k, a, b, Y3 - Y2, [(u, 1.3, 1.35, 2.5, 0, "chop") for u in day(4, math.dist(a, b))], Y2, T, K, .4, chop=CH, lui=.18)
        diem(-9.6, 9.6, -12, 1.8, Y2 - .1, .8, .6)
        with k.chat("voi"):
            for u in (.5, 2.75, 4.4, 9.6, 14.8, 16.45, 18.7):
                op(k, K, u - 9.6, (Y2 + Y3) / 2 + .3, 1.8, .55, Y3 - Y2 - .9, .2)
            hop(k, K, 0, Y3 - .3, -5.2, 20.2, .45, 14.8), hop(k, K, 0, Y3 + .15, -5.2, 21.6, .35, 16.2), hop(k, K2, 0, Y3 + .5, -5.2, 20.6, .35, 15.2)
            with k.chi("gan"):
                for i in range(24):  # con sơn dưới diềm
                    op(k, K2, (i - 11.5) * .84, Y3 - .12, 2.2, .26, .4, .55)
            for sx in (1, -1):  # đầu hồi chạm góc mái
                for z in (2.4, -12.7):
                    k.tien(K, [(Y3 + .8, .45), (Y3 + 1.2, .6), (Y3 + 1.7, .28), (Y3 + 2.2, .05)], 8, tam=(sx * 10, z))
            op(k, K, 0, Y3 + 1.3, 2.0, 2.4, 1.0, .3), da_giac(k, K, [(-1.5, 0), (1.5, 0), (0, .8)], 2.35, .5, 0, Y3 + 1.8)
        T3 = mai(k, 0, -5.2, 20, 14.4, Y3 + .8, 2.9, .1, "ho", c=NG, seno=None, noc=.45)
        with k.chat("son"):  # cột ăng ten đỏ trắng
            r = .75
            for i in range(9):
                y, q, q1 = T3 - .4 + i * 1.7, r * (1 - i * .085), r * (1 - (i + 1) * .085)
                c = "#c0392b" if i % 2 == 0 else "#ece8de"
                for sx, sz in ((1, 1), (1, -1), (-1, -1), (-1, 1)):
                    thanh(k, c, (sx * q, y, -5.2 + sz * q), (sx * q1, y + 1.7, -5.2 + sz * q1), .11)
                    with k.chi("gan"):
                        thanh(k, c, (sx * q, y, -5.2 + sz * q), (sz * q1, y + 1.7, -5.2 - sx * q1), .06)
            k.ong("#ece8de", [(0, T3 + 14.5, -5.2), (0, T3 + 18, -5.2)], [.07, .03], 5)
        with k.chi("xa"), k.chat("son"):  # bản nhẹ: cột ăng ten gộp thành ba đốt trơn
            for i in range(3):
                a, b = T3 - .4 + i * 5.1, T3 + 4.7 + i * 5.1
                lang_tru(k, "#c0392b" if i % 2 == 0 else "#ece8de", [(a, .75 - i * .19), (b, .56 - i * .19)], 4, 0, -5.2)
        co_to_quoc(k, 0, T3 - .3, 0, 5.5, 3.0, .07)
        # --- đại sảnh mái vòm phía sau và hai dãy thấp
        H, W, z0, z1 = 9.0, 9.2, -62, -12
        for s in (1, -1):
            mat_cua(k, *(((18.4, -15), (18.4, z0)) if s > 0 else ((-18.4, z0), (-18.4, -15))), 6.6, [(u, 1.7, 1.2, 3.9, 1, "chop") for u in day(10, 47)], Y0, T, K, .4, chop=CH, lui=.18)
            mat_doc(k, NG, [(s * 19.2, Y0 + 6.6, -15), (s * 19.2, Y0 + 6.6, z0 - .5), (s * W, H + .9, z0 - .5), (s * W, H + .9, -15)])
            with k.chat("voi"):
                hop(k, K, s * 18.5, Y0 + 6.2, -38.5, .9, .4, 48), hop(k, T, s * W, 7, (z0 + z1) / 2, .4, 4.0, 50)
            with k.tai(s * (W + .2), 0, -38.5, ry=s * V2), k.chat("son"), k.chi("gan"):
                for u in day(11, 46):
                    op(k, "#56635f", u - 23, 10.35, 0, 2.8, .8, .05)
        mat_cua(k, (18.4, z0), (-18.4, z0), 6.6, [(u, 1.7, 1.2, 3.9, 1, "chop") for u in day(8, 36.8)], Y0, T, K, .4, chop=CH, lui=.18)
        A = np.linspace(0, PI, 13)
        P = [(math.cos(a) * W, math.sin(a) * 5.0) for a in A]
        with k.chat("ton"):
            for d, lt in ((.0, False),):
                luoi_mat(k, lambda u, t: (math.cos(u) * (W + .5), 11 + math.sin(u) * 5.2, t), A, np.linspace(z0 - .4, z1, 7), "#b0a894")
            for z in np.linspace(z0 + 4, z1 - 6, 6):
                hop(k, "#8d8878", 0, 15.9, z, 1.8, .8, 1.4), hop(k, "#a49c88", 0, 16.7, z, 2.4, .16, 2.0)
        with k.chat("voi"):
            for z, d in ((z0, -1),):
                k.them([(a, 11 + b, z) for a, b in P] + [(-W, 7, z), (W, 7, z)], [list(range(15))[::d]], T)
                for i in range(12):
                    thanh(k, K, (P[i][0], 11 + P[i][1], z - .15), (P[i + 1][0], 11 + P[i + 1][1], z - .15), .5)
        with k.tai(0, 0, z0, ry=PI):
            with k.chat("kinh"):
                k.them([(math.cos(a) * 5, 9.6 + math.sin(a) * 5, .06) for a in np.linspace(0, PI, 11)], [list(range(11))], KINH[2])
            with k.chat("voi"):
                for i in range(1, 6):
                    a = i * PI / 6
                    thanh(k, K, (0, 9.6, .1), (math.cos(a) * 5, 9.6 + math.sin(a) * 5, .1), .2)
                op(k, K, 0, 9.5, 0, 10.6, .35, .2)
    k.xong(ao=1.0, dam=.55)


# ===== NHÀ HÁT THÀNH PHỐ =====
def nha_hat():
    """Nhà hát Thành phố Hồ Chí Minh (1900): 28 x 58 m, cao khoảng 21 m tới đỉnh tượng, tỉ lệ thật. Vòm lớn giữa mặt tiền có hai tượng nữ đỡ ban công,
    hai thiên thần trên đỉnh, mái đá xám có cửa sổ mái."""
    k = mo("nha-hat-thanh-pho", sai=.012)
    k.bam_bui = .2
    T, K, K2, DO, NG = "#dcc0a6", "#f3ece0", "#e0d3c0", "#9b6650", "#565d66"
    Y0, Y2, R, yc = 1.6, 12.6, 4.6, 9.6
    with k.tai(0, 0, 25):
        with k.chat("da"):
            hop(k, "#aca596", 0, 0, -27, 33, .2, 68)
        with k.chat("voi"):
            hop(k, DO, 0, .2, -4.5, 28.4, Y0 - .1, 9.4), hop(k, DO, 0, .2, .8, 15.4, Y0 - .1, 3.4), hop(k, DO, 0, .2, -33, 26.4, Y0 - .1, 49)
        bac(k, "#b7b0a2", 0, .2, 8.2, 9.2, Y0 - .2, 8, .72, mat=3)
        # --- hai cánh mặt tiền
        for s in (1, -1):
            a, b = sorted((s * 7.2, s * 14))
            mat_cua(k, (a, 0), (b, 0), Y2 - Y0, [(3.4, 1.9, 1.9, 4.9, 1)], Y0, T, K, .4, day_vien=.3, lui=.22)
            mat_cua(k, *(((14, 0), (14, -9)) if s > 0 else ((-14, -9), (-14, 0))), Y2 - Y0, [(4.5, 1.9, 1.9, 4.9, 1)], Y0, T, K, .4, day_vien=.3, lui=.22)
            a, b = sorted((s * 12.8, s * 14))
            tuong_vom(k, (b, -9), (a, -9), Y2 - Y0, (), .3, Y0, T)
            with k.chat("voi"):
                for u in (7.9, 13.55):
                    op(k, K, s * u, (Y0 + Y2) / 2, .2, .8, Y2 - Y0, .22)
                for x, z, ry in ((s * 14, -.45, s * V2), (s * 14, -8.55, s * V2)):
                    with k.tai(x, 0, z, ry=ry):
                        op(k, K, 0, (Y0 + Y2) / 2, .2, .8, Y2 - Y0, .22)
                op(k, K, s * 10.6, 10.2, .2, 3.0, .35, .35), op(k, K2, s * 10.6, 11.2, .2, 2.4, .8, .1)
                with k.chi("gan"):
                    k.vanh(K, s * 10.6, 11.2, .3, .3, .1, rx=V2, canh=8, ngang=4)
                    for i in range(9):
                        op(k, K, s * 10.6 + (i - 4) * .72, Y2 - .35, .2, .3, .3, .35)
        with k.chat("voi"):
            for y, h, q in ((Y0 + .1, .5, .35), (Y2 - .2, .3, .6), (Y2 + .1, .35, 1.2), (Y2 + .45, .3, .8)):
                hop(k, K, 0, y, -4.5, 28.4 + q, h, 9.4 + q)
        for s in (1, -1):
            con_tien(k, K, (s * 7.4, .2), (s * 14, .2), Y2 + .75, 1.1, .5, 1, .32) if s > 0 else con_tien(k, K, (-14, .2), (-7.4, .2), Y2 + .75, 1.1, .5, 1, .32)
            con_tien(k, K, (s * 14, .2), (s * 14, -9), Y2 + .75, 1.1, .5, 2, .32)
        # --- vòm lớn: khung nhô, hốc sâu
        with k.chat("voi"):
            cuon_vom(k, [(R, -4.6, "#e6d8c4"), (R, 2.2), (R, 2.5), (R + .45, 2.6), (R + .5, 2.35, "#e9dcc8"), (R + 1.35, 2.35), (R + 1.4, 2.65), (R + 1.8, 2.7), (R + 2.25, 2.9), (R + 2.4, 2.6), (R + 2.4, -6.0)], yc, Y0, 22, K)
            with k.chi("gan"):  # hoa văn trên vành vòm
                for i in range(17):
                    a = (i + .5) * PI / 17
                    if i != 8:
                        k.cau(K, math.cos(a) * (R + .92), yc + math.sin(a) * (R + .92), 2.35, .24, .24, .14, muc=0)
                for i in range(5):  # gân ô trong lòng vòm
                    a = (i + 1) * PI / 6
                    thanh(k, K, (math.cos(a) * (R - .06), yc + math.sin(a) * (R - .06), -4.5), (math.cos(a) * (R - .06), yc + math.sin(a) * (R - .06), 2.2), .22, .1)
            for s in (1, -1):  # trụ hai bên có phù điêu
                op(k, T, s * 6.0, 6.1, 2.55, 1.9, 6.6, .12)
                op(k, K, s * 5.0, 5.8, 2.4, .5, 8.2, .3), op(k, K, s * 6.95, 5.8, 2.4, .5, 8.2, .4)
                op(k, K, s * 5.95, yc + .15, 2.4, 2.7, .5, .65), op(k, DO, s * 5.85, .9, 2.4, 2.75, 1.5, .5)
                with k.chi("gan"):
                    for i, v in enumerate((3.7, 4.7, 5.8, 6.9, 7.9)):
                        q = (.34, .42, .56, .42, .34)[i]
                        k.vanh(K, s * 6.0, v, 2.7, q * .7, q * .28, rx=V2, canh=9, ngang=4), k.cau(K, s * 6.0, v, 2.7, q * .4, q * .4, .12, muc=0)
        z = -4.4
        with k.chat("voi"):  # tường trong hốc
            k.them([(R, Y0, z), *[(math.cos(a) * R, yc + math.sin(a) * R, z) for a in np.linspace(0, PI, 17)], (-R, Y0, z)], [list(range(19))], "#d8c3aa")
            hop(k, K, 0, 6.2, -1.6, 2 * R, .5, 5.4), hop(k, K, 0, 6.7, -.1, 2 * R, .15, 2.6)
            for i in range(4):
                cot(k, K, (i - 1.5) * 2.7, 6.85, -2.6, 3.6, .25, "tay", K2)
            hop(k, K, 0, 10.4, -2.9, 2 * R - .3, .45, 1.4)
            for q, w in ((3.6, .5), (2.3, .3)):  # quạt trên cửa
                for i in range(12):
                    a, b = i * PI / 12, (i + 1) * PI / 12
                    thanh(k, K, (math.cos(a) * q, 10.6 + math.sin(a) * q * .92, z + .15), (math.cos(b) * q, 10.6 + math.sin(b) * q * .92, z + .15), w, .25)
            with k.chi("gan"):
                for i in range(1, 8):
                    a = i * PI / 8
                    thanh(k, K, (math.cos(a) * .7, 10.7 + math.sin(a) * .7, z + .1), (math.cos(a) * 2.2, 10.7 + math.sin(a) * 2, z + .1), .22)
        with k.chat("son"):  # cửa tầng trệt và cửa ban công
            for i in range(3):
                op(k, "#3e3630", (i - 1) * 2.7, 3.55, z, 2.0, 3.9, .1), op(k, "#2f3438", (i - 1) * 2.7, 8.5, z, 1.7, 3.2, .1)
                with k.chi("gan"):
                    for s in (1, -1):
                        op(k, "#7b8f93", (i - 1) * 2.7 + s * .48, 3.6, z + .1, .75, 3.3, .03), op(k, "#6f8488", (i - 1) * 2.7 + s * .4, 8.5, z + .1, .62, 2.8, .03)
            with k.chi("gan"):  # lan can sắt
                for i in range(27):
                    op(k, "#2f312f", (i - 13) * .34, 7.3, 1.1, .06, .9, .06)
            op(k, "#2f312f", 0, 7.75, 1.08, 2 * R, .1, .1)
        with k.chi("xa"), k.chat("son"):
            op(k, "#3a3a38", 0, 7.25, 1.05, 2 * R, .8, .05)
        with k.chat("voi"):
            for s in (1, -1):  # hai tượng nữ đỡ ban công
                hop(k, K2, s * 1.75, Y0, 1.0, .95, 1.1, .95), hop(k, K2, s * 1.75, 6.0, 1.0, .9, .25, .9)
                tuong_nguoi(k, K, s * 1.75, Y0 + 1.1, 1.0, 3.2)
            # đỉnh vòm: khiên và hai thiên thần
            yt = yc + R + 2.3
            hop(k, K, 0, yt - .1, 2.0, 4.4, .45, 1.2)
            k.cau(K, 0, yt + 1.1, 2.2, .75, .95, .35, muc=1), k.vanh(K, 0, yt + 1.1, 2.4, .8, .16, rx=V2, canh=12, ngang=4)
            k.tien(K, [(yt + 1.9, .3), (yt + 2.3, .42), (yt + 2.6, .2), (yt + 3.0, .04)], 6, tam=(0, 2.1))
            for s in (1, -1):
                tuong_nguoi(k, K, s * 1.45, yt + .2, 2.0, 2.5, canh=.95)
                for i in range(3):
                    k.cau(K, s * (2.4 + i * .8), yt + .1 - i * .33, 2.3, .45 - i * .08, .35, .3, muc=0)
        # --- mái đá xám khối trước
        for s in (1, -1):
            mai_doc(k, NG, s * 10.4, -4.6, 3.4, 4.4, 2.4, 3.2, 3.4, Y2 + .8, 4)
            with k.chat("dat-nung"):
                hop(k, NG, s * 10.4, Y2 + 4.1, -4.6, 5.2, .3, 6.8)
        with k.chat("dat-nung"):
            hop(k, NG, 0, Y2 + .5, -7.4, 14, 3.4, 3.2)
        # --- thân khán phòng, ba hàng cửa
        tang = lambda us: [(u, 1.3, *v) for u in us for v in ((.9, 1.7, 0, "chop"), (3.8, 2.8, 1), (7.9, 1.5, 1))]
        Z0, Z1, X = -57.5, -9, 12.8
        for a, b, n in (((X, Z1), (X, Z0), 13), ((X, Z0), (-X, Z0), 7), ((-X, Z0), (-X, Z1), 13)):
            L = math.dist(a, b)
            dat, ry = mat_cua(k, a, b, Y2 - Y0 - .6, tang(day(n, L)), Y0, T, K, .4, chop="#7d6a58", lui=.2, khoa=False)
            with k.tai(a[0], 0, a[1], ry=ry), k.chat("voi"):
                op(k, K, L / 2, Y0 + 3.1, .2, L, .3, .22), op(k, K, L / 2, Y0 + 7.3, .2, L, .25, .18), op(k, K, L / 2, Y0 + .25, .2, L, .5, .2)
                for i in range(n + 1):
                    op(k, K, min(max(i * L / n, .4), L - .4), Y0 + 6.7, .2, .55, 7.0, .16)
        with k.chat("voi"):
            for y, h, q in ((Y2 - .8, .35, .6), (Y2 - .45, .35, 1.3), (Y2 - .1, .3, .8)):
                hop(k, K, 0, y, (Z0 + Z1) / 2, 2 * X + q, h, Z1 - Z0 + q)
        T2 = mai_doc(k, NG, 0, (Z0 + Z1) / 2, X + .1, (Z1 - Z0) / 2 + .1, X - 2.2, (Z1 - Z0) / 2 - 2.2, 3.5, Y2 + .2, 4)
        mai_doc(k, NG, 0, (Z0 + Z1) / 2, X - 2.2, (Z1 - Z0) / 2 - 2.2, .4, 14, 2.6, T2, 5)
        for s in (1, -1):  # cửa sổ mái
            with k.tai(0, 0, (Z0 + Z1) / 2, ry=s * V2):
                for u in day(9, 45):
                    with k.chat("voi"):
                        hop(k, K, u - 22.5, Y2 + .9, X - 1.3, 1.5, 1.7, 1.6), hop(k, K, u - 22.5, Y2 + 2.6, X - 1.3, 1.9, .22, 2.0)
                    with k.chat("dat-nung"):
                        lang_tru(k, NG, [(Y2 + 2.8, .9), (Y2 + 3.3, .15)], 4, u - 22.5, X - 1.3)
                    with k.chat("kinh"):
                        tam(k, KINH[2], u - 22.5, Y2 + 1.75, X - .48, .9, 1.2)
    k.xong(ao=1.0, dam=.55)


BANG = {"cho-ben-thanh": cho_ben_thanh, "buu-dien-sai-gon": buu_dien, "nha-hat-thanh-pho": nha_hat}
for ten, f in BANG.items():
    if can(ten):
        f()
xuat_bo("vn-mien-nam")
