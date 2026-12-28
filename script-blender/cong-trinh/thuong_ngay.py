"""Công trình gặp hằng ngày ở Việt Nam, dáng tổng hợp, không phải một địa chỉ thật.

Trường tiểu học, trường mầm non, ga tỉnh, khu tập thể, chung cư, trạm cứu hoả, bến xe, sân vận động,
nhà văn hoá thôn, ga metro, bệnh viện, trạm thu phí, cầu ngói, cổng làng, nhà trọ.
"""
from bo_phan import *
from thu_vien import _cau

don_canh()
mac_dinh()
KEM, VANG, TRANG = "#e3d3a6", "#d8b05c", "#e4e0d5"
XANH_CUA, LA_CUA = "#3d6f8e", "#3f6d58"


# ===== HÀM RIÊNG CỦA NHÓM =====
def hop(k, c, x, y, z, w, h, d, vat=0, **kw):
    """Hộp đặt theo đáy, mặc định cạnh sắc: ở cỡ nhà cửa mép vát không thấy mà tốn gấp ba tam giác."""
    return k.hop(c, x, y + h / 2, z, w, h, d, vat=vat, **kw)


def lap(k, kieu, u, y0, z, w, h, cv=0, c=XANH_CUA, sang=.45, n=6):
    """Lắp cửa vào lỗ, z là mặt phẳng cửa. kinh, song (kính có song sắt), chop, go, cuon, toi, trong (để hở)."""
    if kieu == "trong":
        return
    if kieu in ("chop", "go") and not cv:
        return canh_cua(k, u, y0, z, w, h, c, kieu)
    if kieu in ("chop", "go", "toi"):
        return ruot_vom(k, u, y0, z, w, h, cv, kieu, n=n, c_go=c, chop=c)
    if kieu == "cuon":
        with k.chat("son"):
            m = max(4, round(h / .24))
            V = [(u + s * w / 2, y0 + (i + t) * h / m, z + r) for i in range(m) for t, r in ((0, 0), (.3, .035), (.95, .035)) for s in (-1, 1)]
            V += [(u - w / 2, y0 + h, z), (u + w / 2, y0 + h, z)]
            k.them(V, [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(len(V) // 2 - 1)], c)
        return
    P = [(-w / 2, 0), (w / 2, 0)] + _vom(w, h, n, cv)[::-1]
    with k.chat("kinh"), k.o("den" if rng.random() < sang else "goc"):
        k.them([(u + a, y0 + b, z) for a, b in P], [list(range(len(P)))], KINH[rng.integers(3)])
    r = w / 2 * cv
    with k.chat("son"):
        for s in (-1, 1):
            op(k, c, u + s * (w / 2 - .04), y0 + (h - r) / 2, z, .08, h - r, .05)
        for v in (.04, h - r - .04):
            op(k, c, u, y0 + v, z, w, .08, .05)
        m = max(1, round(w / .75))
        for i in range(1, m):
            op(k, c, u - w / 2 + i * w / m, y0 + h / 2 - r * .2, z, .07, h - r * .4, .05)
        with k.chi("gan"):
            if h > 1.7:
                op(k, c, u, y0 + (h - r) * .7, z, w, .05, .04)
            if kieu == "song":
                for i in range(1, round(w / .2)):
                    op(k, "#5c6361", u - w / 2 + i * w / round(w / .2), y0 + h / 2, z + .1, .025, h, .02)


def canh_cua(k, u, y0, z, w, h, c, kieu="chop", canh=None):
    """Cửa pa nô hoặc cửa chớp: mỗi cánh một khung nổi, lòng là nan chớp gấp khúc hoặc ván thụt."""
    canh = canh or (1 if w < .75 else 2 if w < 1.9 else 4)
    b, m = w / canh, mau(c)
    with k.chat("son"):
        for i in range(canh):
            x0, x1, o = u - w / 2 + i * b + .02, u - w / 2 + (i + 1) * b - .02, .09
            A, B = [(x0, y0 + .02), (x1, y0 + .02), (x1, y0 + h - .02), (x0, y0 + h - .02)], [(x0 + o, y0 + .02 + o), (x1 - o, y0 + .02 + o), (x1 - o, y0 + h - .02 - o), (x0 + o, y0 + h - .02 - o)]
            k.them([(*p, z + .05) for p in A + B] + [(*p, z) for p in B], [[j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j] for j in range(4)] + [[4 + j, 4 + (j + 1) % 4, 8 + (j + 1) % 4, 8 + j] for j in range(4)], m)
            (a, d), (e, _), (_, f) = B[0], B[1], B[2]
            giua = [(d, f)] if h < 1.9 else [(d, d + (f - d) * .38), (d + (f - d) * .38 + .09, f)]
            if len(giua) == 2:
                op(k, m, (a + e) / 2, giua[0][1] + .045, z, e - a, .09, .05)
            for v0, v1 in giua:
                q = max(3, round((v1 - v0) / .2)) if kieu == "chop" else 1
                V = [(x, v0 + (v1 - v0) * (j + t) / q, z + r) for j in range(q) for t, r in ((0, .035), (1, .0)) for x in (a, e)]
                k.them(V, [[4 * j, 4 * j + 1, 4 * j + 3, 4 * j + 2] for j in range(q)], np.array([m * (.95 if j % 4 < 2 else .5) for j in range(len(V))]) if kieu == "chop" else m * .8)


def _vom(w, h, n, cv):
    r = w / 2
    return [(-r, h), (r, h)] if not cv else [(-r * math.cos(a), h - r * cv + r * cv * math.sin(a)) for a in np.linspace(0, PI, n + 1)]


def mat(k, W, z, cao, lo=(), y=0.0, c=KEM, chat="voi", day=.24, trong=False, oc=2.4, cc=XANH_CUA, hoi=None, sang=.45):
    """Một mặt tường rộng W quay +z ở mặt phẳng z. lo: [(u, w, y0, h, kieu, cv)], u tính từ giữa."""
    tuong_vom(k, (-W / 2, z - day / 2), (W / 2, z - day / 2), cao, [(q[0] + W / 2, q[1], q[2], q[3], q[5] if len(q) > 5 else 0) for q in lo], day, y, c, chat, oc, 6, trong, hoi=hoi)
    for q in lo:
        lap(k, q[4], q[0], y + q[2], z - day * .8, q[1], q[3], q[5] if len(q) > 5 else 0, q[6] if len(q) > 6 else cc, sang)


def nha(k, x, z, W, D, cao, lo=((), (), (), ()), y=0.0, c=KEM, chat="voi", day=.24, nap=None, **kw):
    """Khối nhà bốn mặt: lo là lỗ cửa của mặt trước, phải, sau, trái. nap: màu mái bằng."""
    with k.tai(x, 0, z):
        for q in range(4):
            with k.tai(ry=q * V2):
                mat(k, W if q % 2 == 0 else D - 2 * day, (D if q % 2 == 0 else W) / 2, cao, lo[q], y, c, chat, day, **kw)
        if nap:
            with k.chat("be-tong"):
                hop(k, nap, 0, y + cao - .25, 0, W - .3, .2, D - .3)


def mat_doc(k, c, P, chat="ngoi", day=.1, oc=2.2, duoi=None, lech=.05):
    """Mặt mái phẳng qua 4 điểm: mép dưới trái, dưới phải, trên phải, trên trái (3 điểm thì trên là chóp). Vân chạy theo dốc."""
    P = [np.array(p, float) for p in P]
    if len(P) == 3:
        P.append(P[2])
    if np.cross(P[1] - P[0], P[2] - P[0])[1] < 0:
        P = [P[1], P[0], P[3], P[2]]
    e = (P[1] - P[0]) / np.linalg.norm(P[1] - P[0])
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


def bien(k, loi, x, y, z, w, h, nen="#1f4f8a", c="#f0ead8", co=None, ry=0.0, day=.1, vien=None, chan=None):
    """Biển chữ quay +z, (x, y) là tâm; chữ tự co cho vừa biển. loi có thể nhiều dòng [(chữ, tỉ lệ cao, màu)]."""
    ds = [(loi, 1, c)] if isinstance(loi, str) else loi
    with k.tai(x, y, z, ry=ry):
        with k.chat("son"):
            if vien:
                hop(k, vien, 0, -h / 2 - .06, day * .4, w + .12, h + .12, day * .8)
            hop(k, nen, 0, -h / 2, day / 2, w, h, day)
        tong, v = sum(q[1] for q in ds), h / 2
        for t, p, cc in ds:
            cao = h * p / tong
            v -= cao
            chu_phang(k, cc, t, 0, v + cao * .5, day, min(cao * .74, w * .9 / (.72 * len(t))) if not co else co)


def chu_phang(k, c, loi, x, y, z, co):
    """Chữ sơn phẳng, y là GIỮA chữ, nổi 2 cm khỏi mặt biển."""
    chu(k, c, loi, x, y - co * .36, z + .02, co, 0)


def bang_ron(k, loi, x, y, z, w, h=.7, ry=0.0):
    """Băng rôn vải đỏ chữ vàng."""
    with k.tai(x, y, z, ry=ry):
        with k.chat("vai"):
            n = 8
            for s in (1, -1):
                k.them([((i / n - .5) * w, (j - .5) * h - .05 * h * math.sin(i / n * PI), s * .012) for i in range(n + 1) for j in (0, 1)], [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1][::s] for i in range(n)], "#b3211d")
        chu_phang(k, "#ecc83a", loi, 0, -.03 * h, .01, min(h * .62, w * .92 / (.72 * len(loi))))


def cuc_nong(k, x, y, z, ry=0.0):
    """Cục nóng máy lạnh, bản nhẹ; (x, y, z) là đáy, lưng áp tường."""
    with k.tai(x, y, z, ry=ry), k.chat("son"):
        hop(k, "#dbdad2", 0, 0, .22, .84, .58, .32)
        a = np.linspace(0, TAU, 12, endpoint=False)
        with k.chi("gan"):
            k.them([(-.12 + math.cos(t) * .21, .29 + math.sin(t) * .21, .39) for t in a], [list(range(12))], "#33383a")
            op(k, "#b9bab4", -.12, .29, .39, .42, .03, .012), op(k, "#b9bab4", -.12, .29, .39, .03, .42, .012)
            for s in (1, -1):
                hop(k, "#6d6f6b", s * .3, -.05, .2, .04, .05, .42)


def cay(k, x, z, cao=5.0, r=1.8, c="#55753a", y=0.0, than="#6a5847", n=8, hoa=None, chat_than="be-tong"):
    """Cây bóng mát: thân có cành, tán là mấy cụm lá. hoa: màu hoa rắc trên tán (phượng đỏ)."""
    P, F = _cau(1)
    with k.chat(chat_than):
        k.ong(than, [(x, y, z), (x + .08 * r, y + cao * .35, z), (x, y + cao * .7, z)], [r * .11, r * .085, r * .05], 5)
        for i in range(3):
            a = i * 2.1 + x
            k.ong(than, [(x + .05 * r, y + cao * .4, z), (x + math.cos(a) * r * .55, y + cao * .68, z + math.sin(a) * r * .55)], [r * .06, r * .025], 4)
    with k.chat("la-xanh"):
        for i in range(n):
            a, q = i * 2.4 + x * 1.3, (0 if i == 0 else .62 if i % 2 else .42) * r
            s = r * (.7 if i == 0 else rng.uniform(.4, .52))
            N = P * (1, 1.25, 1)
            V = P * rng.uniform(.8, 1.16, (len(P), 1)) * (s, s * .72, s) + (x + math.cos(a) * q, y + cao * .82 + (r * .3 if i == 0 else (i % 3 - 1) * r * .2), z + math.sin(a) * q)
            C = mau(c) * (.62 + .5 * (P[:, 1:2] * .5 + .5)) * rng.uniform(.75, 1.15, (len(P), 1))
            if hoa:
                m = (rng.random(len(P)) < .5) & (P[:, 1] > -.3)
                C[m] = mau(hoa) * rng.uniform(.75, 1.1, (m.sum(), 1))
            k.them(V, F, C, N)


def hang_rao(k, a, b, cao=1.7, y=0.0, tru="#d9b767", c="#48606b", buoc=3.0, chan=.5, song=.22):
    """Hàng rào: trụ xây, chân tường thấp, song sắt; a, b là (x, z)."""
    a, b = np.array(a, float), np.array(b, float)
    L = float(np.linalg.norm(b - a))
    n = max(1, round(L / buoc))
    with k.tai(a[0], y, a[1], ry=math.atan2(-(b - a)[1], (b - a)[0])):
        with k.chat("voi"):
            hop(k, tru, L / 2, 0, 0, L, chan, .2)
            for i in range(n + 1):
                hop(k, tru, i * L / n, 0, 0, .36, cao, .36), hop(k, mau(tru) * 1.1, i * L / n, cao, 0, .48, .1, .48)
        with k.chat("son"):
            for v in (chan + .12, cao - .18):
                k.hop(c, L / 2, v, 0, L, .05, .04)
            with k.chi("gan"):
                for i in range(1, round(L / song)):
                    u = i * L / round(L / song)
                    if abs(u / (L / n) - round(u / (L / n))) * L / n > .2:
                        thanh(k, c, (u, chan, 0), (u, cao - .05, 0), .025)


def san(k, W, D, c="#9c9788", chat="gach-via", cao=.14, x=0, z=0, y=0.0, bo="#aaa595"):
    """Nền sân có bó vỉa."""
    with k.chat(chat):
        hop(k, c, x, y, z, W, cao, D, vat=.02)
    if bo:
        with k.chat("be-tong"):
            for s in (1, -1):
                hop(k, bo, x + s * W / 2, y, z, .22, cao + .05, D + .22), hop(k, bo, x, y, z + s * D / 2, W + .22, cao + .05, .22)
    return y + cao


def bon(k, x, z, w, d, y=0.0, c="#4f7038", tuong="#c9bfa6", hoa="#c8503f"):
    """Bồn cây xén."""
    with k.chat("be-tong"):
        hop(k, tuong, x, y, z, w, .32, d, vat=.02)
    with k.chat("la-xanh"):
        hop(k, c, x, y + .3, z, w - .25, .38, d - .25, vat=.08, lech=.1)
        P, F = _cau(0)
        with k.chi("gan"):
            for i in range(int(w * d * 2.2)):
                k.them(P * .1 + (x + rng.uniform(-.45, .45) * (w - .4), y + .7, z + rng.uniform(-.45, .45) * (d - .4)), F, hoa, lech=.15)


# ===== TRƯỜNG TIỂU HỌC =====
def truong_tieu_hoc():
    """Trường tiểu học hai tầng hình chữ U, 41 x 34 m, tầng cao 3,5 m: tường vàng mái ngói, hành lang trước lớp, cột cờ, cổng và hàng rào."""
    k = mo("truong-tieu-hoc", sai=.012)
    H = 3.5
    N = san(k, 42, 35, "#a39c8b", "gach-via")
    T, G = "#dcb863", "#efe6cd"

    def day_lop(n, b, giua=None):
        """Dãy lớp n gian rộng b, phòng sâu 6, hành lang 2 ở phía +z; giua: gian giữa là cầu thang."""
        W = n * b
        tr, sau = [], []
        for t in range(2):
            for i in range(n):
                u, v = (i + .5) * b - W / 2, t * H + .0
                if i == giua:
                    tr.append((u, 1.8, v + .02, 2.6, "toi")), sau.append((u, 1.3, v + 1.1, 1.5, "song"))
                    continue
                m = 1 if i % 2 else -1
                tr += [(u + m * b * .3, 1.0, v + .02, 2.5, "chop"), (u - m * b * .16, 1.7, v + .95, 1.55, "song")]
                sau += [(u - b * .24, 1.35, v + 1.0, 1.55, "chop"), (u + b * .24, 1.35, v + 1.0, 1.55, "chop")]
        with k.chat("gach-via"):
            hop(k, "#b0a996", 0, N, 0, W + .3, .4, 8.3, vat=.02)
        y = N + .4
        nha(k, 0, -1, W, 6, 2 * H, [tr, (), sau, ()], y, T, cc="#3f7391")
        for t in range(1, 3):
            with k.chat("voi"):
                hop(k, G, 0, y + t * H - .3, 3.05, W, .3, 2.1), hop(k, G, 0, y + t * H - .55, 3.9, W, .3, .26)
        with k.chat("voi"):
            for i in range(n + 1):
                hop(k, G, i * b - W / 2 + (.16 if i == 0 else -.16 if i == n else 0), y, 3.85, .32, 2 * H, .32)
            for t in range(2):
                for s in (1, -1):  # ô văng cửa sổ sau
                    hop(k, G, 0, y + t * H + 2.62, -4.22, W, .1, .5) if s > 0 else None
        for i in range(n):  # lan can hành lang tầng hai
            u = (i + .5) * b - W / 2
            with k.chat("voi"):
                hop(k, T, u, y + H, 3.85, b - .3, .55, .14), hop(k, G, u, y + H + .95, 3.85, b - .3, .1, .22)
            with k.chat("son"), k.chi("gan"):
                for j in range(1, 9):
                    hop(k, G, u - b / 2 + .1 + j * (b - .2) / 9, y + H + .55, 3.85, .09, .4, .09)
        for s in (1, -1):  # đầu hồi hành lang
            with k.chat("voi"):
                hop(k, T, s * (W / 2 - .07), y + H, 2.9, .14, 1.0, 1.7)
        mai(k, 0, 0, W, 8, y + 2 * H, 2.0, .45, c="#b4573a")
        for i in range(n):
            if i % 2 == 0 and i != giua:
                cuc_nong(k, (i + .5) * b - W / 2 + b * .24 + .95, y + H + .3, -4.0, PI)
        with k.chat("son"):
            for s in (1, -1):
                k.ong("#c5c2b6", [(s * (W / 2 - .5), N + .4, -4.1), (s * (W / 2 - .5), y + 2 * H, -4.1)], .06, 5)
        return y

    with k.tai(0, 0, -12):
        y = day_lop(7, 3.7, 3)
        # gian giữa nhô ra: sảnh, tường trán có đồng hồ, cờ
        with k.chat("voi"):
            for s in (1, -1):
                hop(k, G, s * 2.0, N, 5.6, .45, 2 * H + .4, .45)
            hop(k, G, 0, y + H - .3, 4.85, 4.5, .3, 1.95), hop(k, G, 0, y + 2 * H - .3, 4.85, 4.5, .3, 1.95)
            hop(k, T, 0, y + 2 * H, 5.6, 4.7, 1.3, .3)
            da_giac(k, T, [(-2.35, 0), (2.35, 0), (0, 1.15)], 5.75, .3, 0, y + 2 * H + 1.3)
            thanh(k, G, (-2.55, y + 2 * H + 1.25, 5.62), (0, y + 2 * H + 2.55, 5.62), .5, .14), thanh(k, G, (0, y + 2 * H + 2.55, 5.62), (2.55, y + 2 * H + 1.25, 5.62), .5, .14)
            for s in (1, -1):
                hop(k, T, s * 2.2, y + 2 * H, 4.7, .3, 1.3, 1.6)
            hop(k, T, 0, y + H, 5.6, 3.6, .9, .14), hop(k, G, 0, y + H + .9, 5.6, 3.7, .1, .24)
        with k.chat("son"):
            a = np.linspace(0, TAU, 20, endpoint=False)
            k.them([(math.cos(t) * .48, y + 2 * H + 1.5 + math.sin(t) * .48, 5.77) for t in a], [list(range(20))], "#f2efe4")
            k.vanh("#8c2b20", 0, y + 2 * H + 1.5, 5.77, .5, .05, rx=V2, canh=20, ngang=5)
            thanh(k, "#22201d", (0, y + 2 * H + 1.5, 5.79), (0, y + 2 * H + 1.86, 5.79), .04), thanh(k, "#22201d", (0, y + 2 * H + 1.5, 5.79), (.24, y + 2 * H + 1.6, 5.79), .05)
        bien(k, "TRƯỜNG TIỂU HỌC", 0, y + 2 * H + .5, 5.75, 4.3, .62, "#b3271f", "#f3d466", day=.04)
        bac(k, "#b0a996", 0, N, 6.9, 5.2, .4, 3, .32, "gach-via")
        bang_ron(k, "THI ĐUA DẠY TỐT, HỌC TỐT", 0, y + H + .5, 5.72, 3.5, .5)
        for s, t in ((-1, "TIÊN HỌC LỄ"), (1, "HẬU HỌC VĂN")):
            chu_phang(k, "#b3271f", t, s * 7.4, y + 2 * H - .42, 4.04, .42)
    for s in (1, -1):
        with k.tai(s * 16.6, 0, 1.2, ry=-s * V2):
            day_lop(4, 3.9)
    # sân cờ
    with k.chat("gach-san"):
        hop(k, "#a7583f", 0, N, -2.6, 6.4, .3, 3.6, vat=.02), hop(k, "#a7583f", 0, N + .3, -2.9, 5.4, .3, 2.6, vat=.02)
    co_to_quoc(k, 0, N + .6, -2.9, 10.6, 2.1, .06)
    with k.chat("son"):
        k.tien("#a8322a", [(N + 1.1, .28), (N + 1.35, .36), (N + 1.6, .28)], 12, tam=(-1.8, -2.9))
        for s in (1, -1):
            hop(k, "#6b4a32", -1.8 + s * .32, N + .6, -2.9, .06, .9, .3)
    for x, z, h in ((-8, -2.5, 5.6), (8, -2.5, 5.2), (-7, 6.5, 6.0), (7.4, 7, 5.6)):
        with k.chat("be-tong"):
            k.tien("#c9bfa6", [(N, 1.0), (N + .42, 1.0)], 10, tam=(x, z))
        cay(k, x, z, h, 2.3, "#567a38", N + .3, hoa="#c23a24" if x * z > 0 else None)
    for s in (1, -1):
        bon(k, s * 3.7, 12.2, .9, 5.6, N)
        for i in range(3):  # ghế đá
            with k.chat("be-tong"):
                hop(k, "#c4beb0", s * 10.6, N + .4, -4 + i * 5, .45, .09, 1.5)
                for e in (.5, -.5):
                    hop(k, "#aaa595", s * 10.6, N, -4 + i * 5 + e, .36, .4, .16)
    # cổng và hàng rào
    zc = 17.1
    with k.chat("voi"):
        for s in (1, -1):
            hop(k, T, s * 3.0, N, zc, .8, 4.0, .8, vat=.02), hop(k, G, s * 3.0, N, zc, .95, .5, .95), hop(k, G, s * 3.0, N + 4.0, zc, 1.0, .16, 1.0)
            hop(k, T, s * 5.0, N, zc, .6, 2.7, .6), hop(k, G, s * 5.0, N + 2.7, zc, .76, .14, .76), hop(k, G, s * 4.0, N + 2.45, zc, 1.6, .18, .5)
    bien(k, [("PHÒNG GIÁO DỤC VÀ ĐÀO TẠO", .5, "#f0ead8"), ("TRƯỜNG TIỂU HỌC", 1, "#f3d466")], 0, N + 3.65, zc + .12, 6.6, 1.15, "#1f4f8a", vien="#d9d2c0", day=.14)
    with k.chat("son"):
        hop(k, "#1f4f8a", 0, N + 3.0, zc, 6.6, 1.3, .22)
        for i in range(7):  # cờ đuôi nheo
            u = -2.7 + i * .9
            thanh(k, "#c9c8c0", (u, N + 4.2, zc), (u, N + 5.2, zc), .035)
            for e in (1, -1):
                k.them([(u, N + 5.2, zc + e * .01), (u, N + 4.75, zc + e * .01), (u + .55, N + 4.95, zc + .05)], [[0, 1, 2][::e]], ("#c1221c", "#e2b93b", "#2d6ea3", "#3f8a4f")[i % 4])
        for x0, w in ((-1.3, 2.5), (1.3, 2.5), (-4.0, 1.35), (4.0, 1.35)):  # cánh cổng sắt
            for v in (.2, 1.1, 2.1):
                hop(k, "#2f6a92", x0, N + v, zc, w, .07, .06)
            hop(k, "#2f6a92", x0, N + .2, zc, w, .5, .025)
            for i in range(round(w / .21) + 1):
                thanh(k, "#2f6a92", (x0 - w / 2 + i * w / round(w / .21), N + .15, zc), (x0 - w / 2 + i * w / round(w / .21), N + 2.3, zc), .035)
    for s in (1, -1):
        hang_rao(k, (s * 5.3, zc), (s * 20.8, zc), 1.9, N, T, "#2f6a92")
        hang_rao(k, (s * 20.8, zc), (s * 20.8, 10), 1.9, N, T, "#2f6a92")
    k.xong(ao=1.8, dam=.7)


DS = {"truong-tieu-hoc": truong_tieu_hoc}
for ten, f in DS.items():
    if can(ten):
        f()
xuat_bo("vn-thuong-ngay")
