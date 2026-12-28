"""Bộ hàng quán vỉa hè: quầy phở, tô phở, bếp than tổ ong, bánh mì, cà phê phin, quán trà đá, gánh hàng rong, gánh tàu hũ, lò bánh tráng, sạp trái cây, bún đậu.

Chạy: python script-blender/do-vat-le-hoi/hang_quan.py [tên mẫu ...]
"""
from chung import *

NHOM, GANG, MAY = "#c3c5c3", "#3a3a3c", "#a5834a"
VO_BANH, VO_BANH2, RUOT = "#cf9446", "#a45e26", "#ecdcb4"
BO_CHIN, BO_TAI, HANH = "#8a5a46", "#b0605a", "#5c9136"
THAN, TRO = "#262526", "#a89c90"


# ===== ĐỒ NGHỀ =====
def o_luoi(m, n, dao=False, kin=False):
    """Mặt của lưới (m + 1) hàng, mỗi hàng n + 1 đỉnh (kin: n đỉnh, nối vòng). Pháp tuyến là chiều cột x chiều hàng."""
    b = n if kin else n + 1
    F = [[i * b + j, i * b + (j + 1) % b, (i + 1) * b + (j + 1) % b, (i + 1) * b + j] for i in range(m) for j in range(n)]
    return [f[::-1] for f in F] if dao else F


def tien_song(k, P, n, c, g=lambda a, t: 1):
    """Tiện tròn P = [(y, r)] từ dưới lên; c(a, t) -> màu, g(a, t) -> hệ số bán kính, t chạy 0..1 theo hàng."""
    m, a = len(P) - 1, np.arange(n) * TAU / n
    V = [(math.sin(q) * r * g(q, i / m), y, math.cos(q) * r * g(q, i / m)) for i, (y, r) in enumerate(P) for q in a]
    k.them(V, o_luoi(m, n, kin=True), np.array([mau(c(q, i / m)) for i in range(m + 1) for q in a]))


def kinh(k, x, y, z, w, h, ry=0.0, rx=0.0, c="#c4d2d2"):
    """Tấm kính phẳng hai mặt, tâm ở (x, y, z)."""
    V = [(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)]
    with k.tai(x, y, z, ry=ry, rx=rx), k.chat("kinh-trong"):
        k.them(V, [[0, 1, 2, 3]], c).them(V, [[3, 2, 1, 0]], c)


def tu_kinh(k, x, y, z, w, h, d, ke=(), c=NHOM, b=.016, mai=True):
    """Tủ kính khung nhôm, đáy ở y, lưng để hở. ke: độ cao các ngăn kính."""
    with k.tai(x, y, z):
        with k.chat("kim-loai"):
            for s in (-1, 1):
                for t in (-1, 1):
                    k.hop(c, s * (w - b) / 2, h / 2, t * (d - b) / 2, b, h, b, vat=.002)
                for v in (b / 2, h - b / 2):
                    k.hop(c, s * (w - b) / 2, v, 0, b, b, d - 2 * b, vat=.002).hop(c, 0, v, s * (d - b) / 2, w - 2 * b, b, b, vat=.002)
            k.hop(mau(c) * .85, 0, .004, 0, w - b, .008, d - b, vat=.001)
            if mai:
                k.hop(c, 0, h + .004, 0, w + .02, .008, d + .02, vat=.002)
        kinh(k, 0, h / 2, d / 2 - b / 2, w - b, h - b)
        for s in (-1, 1):
            kinh(k, s * (w - b) / 2, h / 2, 0, d - b, h - b, math.pi / 2)
        for q in ke:
            kinh(k, 0, q, 0, w - b, d - b, rx=math.pi / 2)


def bien_go(k, s, x, y, z, w, h, c, c2="#f0e6cc", ry=0.0, rx=0.0, cao=.55):
    """Biển sơn tay viền mảnh, chữ sơn; mặt chữ nhìn ra +z."""
    with k.tai(x, y, z, ry=ry, rx=rx), k.chat("son"):
        k.hop(mau(c2) * .8, 0, 0, 0, w, h, .018, vat=.004)
        k.hop(c, 0, 0, .004, w - .025 * h / .25, h - .025 * h / .25, .016, vat=.002)
        chu(k, s, 0, 0, .0128, h * cao, c2, w * .88, o="goc", chat="son")


def bat_soc(k, f, ds, n=6, day=.004):
    """Bạt sọc hai mặt: f(u, v) -> điểm, mỗi màu trong ds một sọc dọc theo v."""
    for i, c in enumerate(ds):
        tam_cong(k, lambda u, v: f((i + u) / len(ds), v), 1, n, c, "vai", day)


def o_che(k, x, z, H, R, cao, ds, n=8, diem_=.1):
    """Ô che lớn: chóp ở độ cao H, mép thấp hơn `cao`, có diềm; cán xuống tới đất."""
    y_ = lambda t: H - cao * (.35 * t + .65 * t * t)
    for i in range(n):
        V, C = [], []
        for t in (0, .4, .75, 1, 1.0001):
            for u in (0, .5, 1):
                a, r = (i + u) * TAU / n, R * t * (math.cos(math.pi / n) / math.cos((u - .5) * TAU / n)) ** 1.0
                V.append((x + math.sin(a) * r, y_(min(t, 1)) - (diem_ * (1 + .25 * math.sin(u * math.pi)) if t > 1 else 0) - .02 * t * math.sin(u * math.pi), z + math.cos(a) * r))
                C.append(mau(ds[i % len(ds)]) * (.92 if t > 1 else 1))
        F = o_luoi(4, 2, dao=True)
        with k.chat("vai"):
            k.them(V, [f[::-1] for f in F], np.array(C)).them(V, F, np.array(C) * .8)
        a = i * TAU / n
        with k.chat("thep"), k.chi("gan"):
            k.ong("#8d9092", [(x + math.sin(a) * R * t, y_(t) - .012, z + math.cos(a) * R * t) for t in (.03, .5, 1)], .005, 4)
            k.ong("#8d9092", [(x + math.sin(a) * R * .5, y_(.5) - .012, z + math.cos(a) * R * .5), (x + math.sin(a) * .03, H - cao * 1.25, z + math.cos(a) * .03)], .004, 4)
    with k.chat("thep"):
        k.ong("#a5a8a8", [(x, 0, z), (x, H + .05, z)], .018, 8)
        k.cau("#8d9092", x, H + .06, z, .025, muc=1)


def dan_tre(k, P, n=40, c=TRE_SANG, c2="#a48a4a", sau=.0022, ruot=True):
    """Vách đan nan của rổ, thúng, giỏ: P = [(y, r)] từ dưới lên, nan nhô so le."""
    m = len(P)
    a = np.arange(n) * TAU / n
    with k.chat("go-tron", co=.4):
        for s in ((1, -1) if ruot else (1,)):
            V = [(math.sin(q) * (r + s * sau * (1 if (i + j) % 2 else -.4) - (s < 0) * .004), y, math.cos(q) * (r + s * sau * (1 if (i + j) % 2 else -.4) - (s < 0) * .004)) for i, (y, r) in enumerate(P) for j, q in enumerate(a)]
            C = np.array([mau(c if (i + j) % 2 else c2) * (1 if s > 0 else .8) for i in range(m) for j in range(n)])
            k.them(V, o_luoi(m - 1, n, dao=s < 0, kin=True), C)


def thung_tre(k, r, h, day=.62, hang=8, n=40, c=TRE_SANG, phong=.12, cap=True):
    """Thúng tre đan: đáy ở y = 0, miệng tròn cạp hai vành buộc mây."""
    T = np.linspace(0, 1, hang)
    dan_tre(k, [(h * t, r * (day + (1 - day) * t + phong * math.sin(t * math.pi))) for t in T], n, c)
    with k.chat("go-tron", co=.4):
        tien_tho(k, mau("#a48a4a") * .7, [(.012, r * day), (.0121, 0)], 20)
        if cap:
            k.vanh(c, 0, h - .004, 0, r + .005, .0075, ngang=5)
            k.vanh("#a48a4a", 0, h - .016, 0, r + .001, .007, ngang=5)
    with k.chi("gan"):
        for i in range(12):
            a = i * TAU / 12
            buoc(k, (math.sin(a) * (r + .003), h - .009, math.cos(a) * (r + .003)), (math.cos(a), 0, -math.sin(a)), .0135, 1, .0022, MAY)


def chong_bat(k, x, y, z, n, r=.07, h=.055, c=SU, vien=LAM, buoc_=.35):
    """Chồng bát lồng nhau, chỉ dựng phần nhìn thấy."""
    P, C = [(0, r * .42), (h * .15, r * .45), (h * .5, r * .84)], [c, c, c]
    for i in range(n):
        y1 = h + i * h * buoc_
        P += [(y1 - h * .08, r * .985), (y1, r)] + ([(y1 + .0005, r * .93)] if i < n - 1 else [])
        C += [vien, vien] + [c] * (i < n - 1)
    y1 = h + (n - 1) * h * buoc_
    P += [(y1, r * .95), (y1 - h * .5, r * .8), (y1 - h * .85, 0)]
    with k.tai(x, y, z), k.chat("men"):
        tien_tho(k, C + [c, mau(c) * .9, mau(c) * .8], P, 22)


def muoi(k, x, y, z, L=.32, r=.045, ry=0.0, rz=0.0, sau=.7, c=INOX):
    """Muôi inox: lòng muôi ở gốc toạ độ, cán chếch lên."""
    with k.tai(x, y, z, ry=ry, rz=rz), k.chat("thep"):
        P = [(-r * sau * math.cos(a), r * math.sin(a)) for a in np.linspace(0, math.pi / 2, 5)]
        tien_tho(k, c, P + [(0, r * .94)] + [(p[0] * .93, p[1] * .94) for p in P[-2::-1]], 16)
        k.ong(c, [(r * .96, -.003, 0), (r * 1.15, .02, 0), (r * 1.2 + L * .06, L * .5, 0), (r * 1.2 + L * .1, L * .93, 0), (r * 1.1 + L * .06, L, 0), (r + L * .03, L * .96, 0)], [.006, .005, .005, .006, .006, .004], 6, det=.6)


def thia(k, x, y, z, ry=0.0, L=.13, c=INOX, chat="thep"):
    """Thìa nằm ngửa dọc trục z, mũi ở phía +z."""
    with k.tai(x, y, z, ry=ry), k.chat(chat):
        n, V = 12, [(0, .002, L * .36)]
        for q, h in ((.55, .003), (1, .009), (1.02, .0075), (.5, .0)):
            V += [(math.sin(a) * .0175 * q, h, L * .36 + math.cos(a) * .026 * q) for a in np.arange(n) * TAU / n]
        k.them(V, [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)] + [[1 + i, 1 + n + i, 1 + n + (i + 1) % n, 1 + (i + 1) % n] for i in range(n)]
               + [[1 + 2 * n + i, 1 + 3 * n + i, 1 + 3 * n + (i + 1) % n, 1 + 2 * n + (i + 1) % n] for i in range(n)], c)
        k.ong(c, [(0, .008, L * .17), (0, .013, L * .02), (0, .006, -L * .45), (0, .005, -L * .55)], [.0055, .0045, .007, .005], 6, det=.35)


# ===== THỨC ĂN =====
def o_banh_mi(k, L=.2, r=.036, m=10):
    """Ổ bánh mì đặc ruột nằm dọc trục x, đáy ở y = 0; rạch dọc sống lưng."""
    A = np.array([0, .07, .2, .75, 1.25, 1.95, 2.7, 3.58, 4.33, 5.03, 5.53, 5.93, 6.08])
    V, C, sac = [], [], rng.uniform(-.2, .35)
    for i in range(m + 1):
        t = i / m
        q = r * max(.12, 1 - abs(2 * t - 1) ** 2.8) ** .75
        rach = .1 < t < .9
        for j, a in enumerate(A):
            g = (1, .93, 1.07)[j] if j < 3 and rach else 1
            V.append(((t - .5) * L, max(q * g * math.cos(a) * .92, -.62 * q) + .62 * r, q * g * math.sin(a)))
            C.append(mau("#d8b472") if rach and j < 2 else mau(VO_BANH2) * .8 if rach and j == 2 else tron(VO_BANH, VO_BANH2, .35 + sac + .4 * math.cos(a) + .25 * math.sin(i * 2.1 + a * 2)))
    n = len(A)
    with k.chat("dat-nung", co=.5):
        k.them(V, o_luoi(m, n, kin=True) + [list(range(n))[::-1], [m * n + j for j in range(n)]], np.array(C))


def nua_banh(k, L, r, tren=True, m=14):
    """Nửa ổ bánh mì đã xẻ: mặt cắt ở y = 0 quay xuống, vỏ khum lên trên."""
    A, V, C = np.linspace(-math.pi / 2, math.pi / 2, 11), [], []
    R = [r * max(.1, 1 - abs(2 * i / m - 1) ** 2.8) ** .75 for i in range(m + 1)]
    for i, q in enumerate(R):
        for a in A:
            rach = tren and abs(a) < .4 and 1 < i < m - 1
            g = 1.05 if rach and a > .2 else .95 if rach else 1
            V.append(((i / m - .5) * L, q * g * math.cos(a) * (.95 if tren else .7), q * g * math.sin(a)))
            C.append(mau(RUOT) if rach and abs(a) < .2 else tron(VO_BANH, VO_BANH2, .3 + .45 * math.cos(a) + .3 * math.sin(i * 1.7 + a * 3)))
    with k.chat("dat-nung", co=.5):
        k.them(V, o_luoi(m, 10), np.array(C))
        V = [((i / m - .5) * L, (.004 + .003 * math.sin(i * 3 + b * 5)) * (abs(b) < .9), q * b) for i, q in enumerate(R) for b in (-1, -.88, -.4, .1, .5, .88, 1)]
        k.them(V, o_luoi(m, 6, dao=True), np.array([mau(VO_BANH2 if abs(b) == 1 else RUOT) * rng.uniform(.92, 1.05) for _ in R for b in (-1, -.88, -.4, .1, .5, .88, 1)]))


def lat_thit(k, x, y, z, w, d, c, ry=0.0, rx=0.0, rz=0.0, nhan=.004, mo_="#c9a48c"):
    """Lát thịt thái mỏng, mép quăn, vân mỡ."""
    p = rng.uniform(0, 6)
    with k.tai(x, y, z, ry=ry, rx=rx, rz=rz):
        tam_cong(k, lambda u, v: ((u - .5) * w * (1 - .35 * abs(2 * v - 1) ** 2), nhan * math.sin(u * 5 + p + v * 3), (.5 - v) * d * (1 - .2 * abs(2 * u - 1) ** 2)),
                 4, 3, lambda u, v: tron(c, mo_, .5 + .5 * math.sin(u * 7 + p) * math.cos(v * 6 + p) if u % 1 else .55), "men", .0016)


def hanh_la(k, x, y, z, R, n, vong_=(.004, .0025)):
    """Hành lá thái nhỏ rắc trong vòng bán kính R."""
    with k.chat("men"), k.chi("gan"):
        for i in range(n):
            a, q = rng.uniform(0, TAU), R * math.sqrt(rng.uniform(0, 1))
            with k.tai(x + math.sin(a) * q, y + rng.uniform(0, .003), z + math.cos(a) * q, rx=rng.uniform(-.7, .7), rz=rng.uniform(-.7, .7)):
                k.tien(tron(HANH, "#a9c06a", rng.uniform(0, 1)), [(0, rng.uniform(*vong_[::-1])), (.004, vong_[1] * 1.1)], 6)


def soi(k, P, c="#e9e3d4", r=.0022, det=.45, canh=4):
    k.ong(c, P, r, canh, det=det)


def nam_soi(k, x, y, z, R, H, n, c="#e6e0d0", r=.0022, chat="son"):
    """Mớ bánh phở hoặc bún: ụ thấp phủ sợi cuộn."""
    with k.tai(x, y, z), k.chat(chat, co=.4):
        tien_tho(k, mau(c) * .82, [(0, R), (H * .45, R * .85), (H * .8, R * .5), (H * .92, 0)], 16)
        with k.chi("gan"):
            for i in range(n):
                a, q, e = i * 2.4, R * .75 * math.sqrt((i + .5) / n), rng.uniform(.6, 1.2)
                P = []
                for t in np.linspace(-1.5, 1.5, 7):
                    px, pz = math.sin(a) * q + R * .28 * math.sin(t * e + i), math.cos(a) * q + R * .28 * math.cos(t * e + i * 1.7)
                    s = min(1, math.hypot(px, pz) / R)
                    P.append((px, H * (1 - s ** 2.4) + .002 + .002 * math.sin(t * 4 + i), pz))
                soi(k, P, mau(c) * rng.uniform(.93, 1.08), r)


def ot(k, x, y, z, ry=0.0, L=.055, c="#b3211c"):
    """Quả ớt nằm, cuống xanh."""
    with k.tai(x, y, z, ry=ry), k.chat("men"):
        k.ong(c, [(0, .0045, 0), (0, .005, L * .1), (.002, .005, L * .5), (.007, .003, L)], [.003, .0052, .0045, .0008], 6)
        k.ong("#5a7a34", [(0, .005, .001), (0, .008, -L * .3)], [.003, .0012], 5)


def mui_chanh(k, x, y, z, r=.021, ry=0.0, rx=0.0, goc=1.1, c="#4f7f30"):
    """Miếng chanh bổ cau: vỏ xanh ở ngoài, hai mặt cắt thấy tép; cạnh vỏ nằm dưới."""
    with k.tai(x, y, z, ry=ry, rx=rx), k.chat("men"):
        A, B = np.linspace(0, math.pi, 9), np.linspace(-goc / 2, goc / 2, 4)
        d = lambda a, b, q=1.0: (math.cos(a) * r * 1.15 * q, -math.sin(a) * math.cos(b) * r * q, math.sin(a) * math.sin(b) * r * q)
        k.them([d(a, b) for a in A for b in B], o_luoi(8, 3), c)
        for s in (-1, 1):
            V = [(0, 0, 0)] + [d(a, s * goc / 2, q) for q in (.84, .85, 1) for a in A]
            C = [mau("#dbe0a8")] + [mau("#b5c668") * (1 + .2 * (i % 2)) for i in range(9)] + [mau("#dfe3b8")] * 9 + [mau("#7f9f4a")] * 9
            F = [[0, 1 + i, 2 + i] for i in range(8)] + [[1 + 9 * h + i, 10 + 9 * h + i, 11 + 9 * h + i, 2 + 9 * h + i] for h in (0, 1) for i in range(8)]
            k.them(V, F if s < 0 else [f[::-1] for f in F], np.array(C))


def nhanh_rau(k, p, h, L, n=5, c="#3f6d2c", c2="#7ba04a", rong=.62, dai=.42):
    """Một nhánh rau thơm: cuống mảnh, lá mọc đối, nhỏ dần về ngọn."""
    p, h = np.array(p, float), np.array(h, float)
    h /= np.linalg.norm(h)
    ng = np.cross(h, (0, 1, 0)); ng /= np.linalg.norm(ng) + 1e-9
    cuoi = p + h * L
    with k.chat("la-xanh"), k.chi("gan"):
        k.ong("#6a8a44", [p, (p + cuoi) / 2 + (0, L * .06, 0), cuoi], .0013, 4)
    for i in range(n):
        t = .3 + .7 * i / max(1, n - 1)
        for s in ((-1, 1) if i < n - 1 else (0,)):
            ct.la(k, p + h * L * t + (0, .003, 0), h * .6 + ng * s + np.array([0, rng.uniform(.1, .5), 0]), L * dai * (1.15 - .4 * t), L * dai * rong, c, c2, cong_=.25, dot=2, nhan=.06)


def xuong_ong(k, x, y, z, L=.13, r=.013, ry=0.0, rz=0.0):
    """Khúc xương ống bò."""
    with k.tai(x, y, z, ry=ry, rz=rz), k.chat("men"):
        k.ong("#d9c7a6", [(-L / 2, 0, 0), (-L * .36, 0, 0), (0, 0, 0), (L * .36, 0, 0), (L / 2, 0, 0)], [r * 1.6, r * 1.45, r, r * 1.45, r * 1.6], 8)
        for s in (-1, 1):
            for t in (-1, 1):
                k.cau("#cdb58e", s * L / 2, r * .2, t * r * .9, r * 1.05, muc=1)


def thit_treo(k, x, y, z, L, r, pha=0.0):
    """Tảng thịt bò chín treo móc, móc ở (x, y, z)."""
    with k.tai(x, y, z, ry=pha):
        with k.chat("thep"):
            k.ong("#8d9092", [(0, .01, .006), (0, .02, 0), (0, .01, -.006), (0, -.045, 0), (0, -.06, .012), (0, -.05, .022)], .0022, 5)
        with k.tai(0, -.04 - L, 0), k.chat("men"):
            P = [(L * t, r * w) for t, w in ((0, .05), (.03, .5), (.14, .92), (.32, 1.05), (.52, .95), (.72, .72), (.88, .5), (.97, .3), (1, .04))]
            tho = lambda a, t: .5 + .5 * math.sin(a * 5 + t * 6 + pha) * math.cos(t * 11 + a + pha)
            tien_song(k, P, 16, lambda a, t: tron(tron("#6f3428", "#94513c", tho(a, t)), "#d9bd94", 1.6 * (tho(a + 1, t * .4) - .62)),
                      lambda a, t: 1 + .13 * math.sin(a * 2 + pha) + .07 * math.sin(a * 5 + t * 7 + pha))


def ga_treo(k, x, y, z, s=1.0, ry=0.0, tg=900):
    """Gà luộc treo móc cổ, chân buông; móc ở (x, y, z), dài chừng 42 cm."""
    with k.tai(x, y, z, ry=ry, s=s):
        with k.chat("thep"):
            k.ong("#8d9092", [(0, .01, .006), (0, .02, 0), (0, .008, -.006), (0, -.035, -.004), (0, -.045, .008)], .0025, 5)
        ds = [bau((0, -.19, 0), (.058, .088, .062)), bau((0, -.24, -.004), (.05, .06, .052)), loft([(-.14, .012, .03, .03, .03), (-.09, .004, .02, .02, .02), (-.045, .0, .017, .017, .017), (-.02, .012, .017, .016, .016)], 12, 3), bau((0, -.028, .024), (.016, .017, .024)),
              *doi(bau((.04, -.265, .012), (.027, .05, .034), (.1, 0, .1))), *doi(bau((.036, -.315, .012), (.014, .04, .016))), *doi(bau((.057, -.175, .004), (.013, .055, .028), (.15, 0, .08))), *doi(bau((.058, -.225, .02), (.009, .03, .013), (-.3, 0, 0)))]
        with k.chat("men"):
            hoa(k, ds, .0065, tg, [(-.33, 0), (-.05, 0)], to=lambda V: to_mau(V, "#d6a744", [((0, -.2, .05), (.05, .06, .04), "#e4bf62", .6), ((.03, -.31, 0), (.03, .04, .05), "#c98f2c", .5)], .05, .07), muot=4)
            k.ong("#c49a48", [(0, -.03, .044), (0, -.038, .062)], [.006, .001], 5)
            for i in range(3):
                k.cau("#a5301f", 0, -.01 - .004 * i, .016 + .011 * i, .003, .01, .007, muc=1)
            for t in (-1, 1):
                k.ong("#cf9d3c", [(t * .036, -.34, .012), (t * .037, -.385, .01)], [.0085, .006], 6)
                for q in (-1, 0, 1):
                    k.ong("#cf9d3c", [(t * .037, -.385, .01), (t * .037 + q * .01, -.415, .018)], [.004, .0018], 4)


def nuoc_pho(k, x, y, z, R, xuong=2):
    """Mặt nước phở trong nồi: váng mỡ, xương, hoa hồi, hành nướng."""
    with k.tai(x, y, z):
        with k.chat("nuoc"):
            tien_tho(k, ["#9a6a30", "#b58642", "#b98c48"], [(-.001, R), (0, R * .8), (.0005, 0)], 28)
        for i in range(xuong):
            xuong_ong(k, R * (.32 - .7 * i), .004, R * (-.3 + .45 * i), R * .75, R * .062, ry=.6 + i * 1.3, rz=.25)
        with k.chat("men"), k.chi("gan"):
            for i in range(22):  # váng mỡ
                a, q = i * 2.4, R * .92 * math.sqrt((i + .5) / 22)
                k.tien("#d3a656", [(0, R * .035), (.0012, R * .03)], 9, tam=(math.sin(a) * q, math.cos(a) * q))
            for a, q in ((2.6, .6), (4.3, .72), (.4, .75)):  # hoa hồi
                with k.tai(math.sin(a) * R * q, .003, math.cos(a) * R * q, ry=a, rx=.1):
                    mieng_hoi(k, .016)
            for a in (1.4, 5.4):
                k.cau("#8a5a34", math.sin(a) * R * .66, .002, math.cos(a) * R * .66, R * .12, R * .08, R * .1, muc=1)


def mieng_hoi(k, r):
    """Một bông đại hồi tám cánh nằm ngang."""
    P = [(math.sin(i * math.pi / 8) * (r if i % 2 == 0 else r * .4), 0, math.cos(i * math.pi / 8) * (r if i % 2 == 0 else r * .4)) for i in range(16)]
    k.them([(0, .004, 0)] + P, [[0, 1 + i, 1 + (i + 1) % 16] for i in range(16)], "#4a2a18")


# ===== BẾP =====
def vien_than(k, x, y, z, r=.06, h=.085, c=THAN, lo="#0f0e0f", ry=0.0, o=None, canh_=None):
    """Viên than tổ ong mười chín lỗ, đáy ở y. o: "sang" thì mặt trên cháy đỏ."""
    from mathutils.geometry import tessellate_polygon
    tam_ = [(0, 0)] + [(math.sin(i * TAU / 6) * r * .38, math.cos(i * TAU / 6) * r * .38) for i in range(6)] + [(math.sin((i + .5) * TAU / 12) * r * .73, math.cos((i + .5) * TAU / 12) * r * .73) for i in range(12)]
    q = r * .1
    vong = [[(math.sin(a) * r * .96, math.cos(a) * r * .96) for a in np.arange(24) * TAU / 24]] + [[(u + math.sin(a) * q, v + math.cos(a) * q) for a in np.arange(7) * TAU / 7] for u, v in tam_]
    P = [p for w in vong for p in w]
    T = [t if (P[t[1]][0] - P[t[0]][0]) * (P[t[2]][1] - P[t[0]][1]) - (P[t[1]][1] - P[t[0]][1]) * (P[t[2]][0] - P[t[0]][0]) < 0 else t[::-1] for t in (list(w) for w in tessellate_polygon([[Vector((*p, 0)) for p in w] for w in vong]))]
    with k.tai(x, y, z, ry=ry):
        with k.o(o or "goc"), k.chat("nhua" if o else "da", co=.3):
            M = np.array([tron(c, canh_ or c, (math.hypot(*p) / r) ** 3) * rng.uniform(.9, 1.1) for p in P])
            k.them([(u, h, v) for u, v in P], T, M)
            for w in range(19):
                L = [(u, v) for u, v in vong[w + 1]]
                k.them([(u, h - e, v) for e in (0, r * .3) for u, v in L], [[j, (j + 1) % 7, 7 + (j + 1) % 7, 7 + j] for j in range(7)] + [list(range(7, 14))[::-1]], lo)
        with k.chat("da", co=.3):
            tien_tho(k, canh_ or c, [(0, r * .97), (h * .04, r), (h * .96, r), (h, r * .96)], 24)


def bep_to_ong(k, x, y, z, s=1.0, ry=0.0):
    """Bếp than tổ ong vỏ tôn lót đất nung, cửa gió dưới, ba mấu kê nồi. Mặt mấu cao .3 * s."""
    with k.tai(x, y, z, s=s, ry=ry):
        with k.chat("kim-loai"):
            tien_song(k, [(0, .128), (.012, .134), (.013, .13), (.06, .134), (.15, .142), (.235, .147), (.236, .152), (.25, .153), (.255, .148)], 28,
                      lambda a, t: tron(tron("#6d7274", "#7c4a2c", .75 * (1 - t) ** 1.5 + .25 * math.sin(a * 3 + t * 9)), "#2c2624", .5 * (t > .8)))
            for i, (u, v, w, h) in enumerate(((-.052, .055, .01, .07), (.052, .055, .01, .07), (0, .087, .114, .01), (0, .022, .114, .01))):  # khung cửa gió
                k.hop("#5a4a42", u, v, .137, w, h, .035, vat=.002)
            k.hop("#6d7274", .085, .055, .14, .055, .055, .004, ry=.62, vat=.001)
        with k.o("sang"), k.chat("nhua"):
            k.hop("#c8481a", 0, .055, .133, .094, .056, .004, vat=.001)
        with k.chat("dat-nung"):
            tien_tho(k, ["#8a6a54", "#93705a", "#a5684a", "#b04e26"], [(.254, .148), (.262, .138), (.258, .098), (.2, .086)], 28)
            for i in range(3):
                a = i * TAU / 3 + math.pi
                k.hop("#8a6a54", math.sin(a) * .115, .276, math.cos(a) * .115, .034, .05, .05, ry=a, vat=.008)
        vien_than(k, 0, .125, 0, .083, .09, "#e2622a", "#ffc25a", o="sang", canh_="#a8482a")
        with k.chat("thep"):  # quai xách
            k.ong("#77797a", [(math.cos(a) * .158, .2 - .05 * math.sin(a), -.02 - math.sin(a) * .16) for a in np.linspace(0, math.pi, 11)], .0035, 5)


def am_nhom(k, x, y, z, s=1.0, ry=0.0, c=NHOM):
    """Ấm nhôm đun nước cũ, đáy ám khói, quai cong bọc nhựa."""
    C = mau(c)
    with k.tai(x, y, z, s=s, ry=ry):
        with k.chat("thep"):
            tien_tho(k, [C * .18, C * .16, C * .25, C * .6, C, C, C * .9, C * .8, C], [(0, .0), (0, .09), (.008, .1), (.045, .107), (.09, .103), (.12, .085), (.137, .062), (.14, .058), (.146, .058)], 28)
            tien_tho(k, [C, C * .9, C, C, C], [(.144, .061), (.149, .061), (.158, .042), (.164, .015), (.165, 0)], 24)
            k.ong(C, [(.085, .06, 0), (.125, .085, 0), (.148, .125, 0), (.17, .15, 0)], [.022, .016, .012, .0095], 9)
            for t in (-1, 1):
                k.hop(C * .8, t * .072, .14, 0, .012, .03, .016, vat=.002)
            k.ong(C * .85, [(-.072, .145, 0), (-.085, .19, 0), (-.05, .24, 0), (0, .252, 0), (.05, .24, 0), (.085, .19, 0), (.072, .145, 0)], .0045, 7)
        with k.chat("nhua"):
            k.ong("#2c2a2a", [(-.045, .2425, 0), (0, .252, 0), (.045, .2425, 0)], .0085, 8)
            k.tien("#2c2a2a", [(.164, .008), (.17, .007), (.176, .014), (.184, .012)], 9)


# ===== GÁNH =====
def non_la(k, x, y, z, r=.205, h=.17, rx=0.0, ry=0.0, rz=0.0):
    """Nón lá trắng ngà, mười sáu vành, quai lụa; vành nón ở y = 0."""
    with k.tai(x, y, z, rx=rx, ry=ry, rz=rz):
        n, m, sac = 36, 13, lambda i, j: mau("#e2d6ae") * ((.93, 1.03)[i % 2] * (1 + .05 * math.sin(j * 5.3)))
        P = [(h * i / (m - 1), r * (1 - i / (m - 1))) for i in range(m)]
        with k.chat("tranh", co=.15):
            for s in (1, -1):
                V = [(math.sin(a) * (q + .0012 * (i % 2)) * (1 if s > 0 else .985), y - (s < 0) * .003, math.cos(a) * (q + .0012 * (i % 2)) * (1 if s > 0 else .985)) for i, (y, q) in enumerate(P) for a in np.arange(n) * TAU / n]
                k.them(V, o_luoi(m - 1, n, dao=s < 0, kin=True), np.array([sac(i, j) * (1 if s > 0 else .72) for i in range(m) for j in range(n)]))
            k.vanh("#cdb674", 0, 0, 0, r, .003, canh=26, ngang=5)
        with k.chat("vai"):
            k.ong("#a85a6a", [(r * .8, .025, 0), (r * .5, -.05, .03), (0, -.095, .05), (-r * .5, -.05, .03), (-r * .8, .025, 0)], .007, 4, det=.15)


def quang(k, x, z, r, H, cao):
    """Quang mây bốn tao ôm thúng miệng r cao `cao`, chụm lại ở móc cao H."""
    with k.tai(x, 0, z), k.chat("go-tron", co=.4):
        k.vanh(MAY, 0, .008, 0, r * .56, .008, ngang=5)
        for i in range(4):
            a = i * TAU / 4 + math.pi / 4
            s, c = math.sin(a), math.cos(a)
            P = noi_suy([(s * r * .1, .006, c * r * .1), (s * r * .6, .006, c * r * .6), (s * r * .93, cao * .5, c * r * .93), (s * (r + .02), cao, c * (r + .02)), (s * r * .62, cao + (H - cao) * .5, c * r * .62), (s * .012, H - .03, c * .012)], 3)
            for d in (-1, 1):
                k.ong(MAY if d > 0 else "#8f6c38", P + d * .005 * np.array([c, 0, -s]), .0052, 5)
        buoc(k, (0, H - .045, 0), (0, 1, 0), .017, 4, .0045, MAY)
        k.vanh(MAY, 0, H, 0, .03, .006, rx=math.pi / 2, rz=0, canh=12, ngang=5)


def don_ganh(k, H, L=1.55):
    """Đòn gánh tre bản dẹt, hai đầu vểnh có mấu giữ quang."""
    P = [(L * (t - .5), H + .022 + .05 * math.cos((t - .5) * math.pi) + .10 * abs(2 * t - 1) ** 8, 0) for t in np.linspace(0, 1, 17)]
    with k.chat("go-tron", co=1.1):
        k.ong("#a8803e", P, [.017 + .012 * math.sin(math.pi * t) for t in np.linspace(0, 1, 17)], 9, det=.5)
        k.C[-1] = k.C[-1] * loang(k.V[-1], .06, .2)[:, None]
        for s in (-1, 1):
            k.ong("#6f4e26", [(s * (L / 2 - .075), H + .02, 0), (s * (L / 2 - .08), H + .13, 0)], [.008, .006], 6)


# ===== TRÁI CÂY =====
def trai(k, p, P, c, n=10, chat="son", rx=0.0, ry=0.0, rz=0.0, lech=.08):
    """Quả tròn xoay từ P = [(y, r)]; c: màu từng vòng."""
    with k.tai(*p, rx=rx, ry=ry, rz=rz), k.chat(chat):
        tien_tho(k, c, P, n)
        k.C[-1] = k.C[-1] * rng.uniform(1 - lech, 1 + lech)


def tron_qua(r, cao=1.0, m=6, nhon=1.0):
    """Đường sinh quả tròn tâm ở gốc."""
    return [(-r * cao * math.cos(a), r * math.sin(a) ** nhon) for a in np.linspace(0, math.pi, m + 1)]


def xoai(k, x, y, z, ry=0.0, s=1.0, **kw):
    """Quả xoài cát vàng nằm nghiêng, má ửng."""
    q = rng.uniform(0, 1)
    P = [(-.062, 0), (-.055, .02), (-.032, .036), (0, .041), (.03, .035), (.05, .022), (.058, .008), (.06, 0)]
    C = [tron(a, b, q) for a, b in zip(("#c7a03a", "#d2a53a", "#dcae40", "#dba63c", "#cf963a", "#a8923c", "#6f6a34", "#4a3a20"), ("#a9a040", "#b2a645", "#c4ac44", "#c9a640", "#a8983c", "#7f8a3a", "#5f6a30", "#4a3a20"))]
    with k.tai(x, y, z, ry=ry, s=s, rz=math.pi / 2 + rng.uniform(-.25, .25)):
        trai(k, (0, 0, 0), P, C, **kw)


def thanh_long(k, x, y, z, ry=0.0, s=1.0, rx=0.0, rz=1.3):
    """Quả thanh long đỏ, tai xanh uốn."""
    with k.tai(x, y, z, ry=ry, rx=rx, rz=rz, s=s):
        trai(k, (0, 0, 0), [(-.062, .0), (-.058, .022), (-.035, .042), (0, .048), (.035, .041), (.056, .024), (.06, .012), (.055, 0)], ["#7a2a3a", "#a22a50", "#b52e58", "#b83058", "#b52e58", "#9a3048", "#6a4a30", "#5a4028"], 11)
        for i in range(13):
            b, h = i * 2.4, -.045 + i * .008
            q = .048 * math.sqrt(max(.1, 1 - (h / .064) ** 2))
            L = .034 + .02 * i / 13
            ct.la(k, (math.sin(b) * q * .92, h, math.cos(b) * q * .92), (math.sin(b) * .75, 1, math.cos(b) * .75), L, .02, "#b23a58", "#7f9a48", dot=2, chat="la-xanh", cong_=-.15)


def mang_cut(k, x, y, z, ry=0.0, rx=0.0):
    """Quả măng cụt tím sẫm, tai xanh úp cuống."""
    with k.tai(x, y, z, ry=ry, rx=rx):
        trai(k, (0, 0, 0), tron_qua(.031, .9, 5), ["#3a1c28", "#43202e", "#4e2636", "#4e2636", "#43202e", "#3a1c28"], 9, lech=.15)
        with k.chat("son"):
            for i in range(4):
                a = i * TAU / 4
                k.cau("#7a8444", math.sin(a) * .014, .0265, math.cos(a) * .014, .0125, .0035, .0125, muc=0)
            k.ong("#5a5a30", [(0, .025, 0), (0, .04, 0)], .003, 4)


def chom_chom(k, x, y, z, ry=0.0):
    """Quả chôm chôm đỏ, râu đỏ ngả xanh."""
    q, r = rng.uniform(0, 1), .0225
    c = tron("#a02a22", "#b8542a", q)
    trai(k, (x, y, z), tron_qua(r, 1.1, 5), c, 8, ry=ry)
    with k.chat("la-xanh"), k.chi("gan"):
        V, F, M = [], [], []
        for i in range(20):
            h = 1 - 2 * (i + .5) / 20
            a, w = i * 2.4 + ry, math.sqrt(1 - h * h)
            d = np.array([math.sin(a) * w, h, math.cos(a) * w])
            t = np.cross(d, (.3, .9, .2)); t /= np.linalg.norm(t)
            p = np.array([x, y, z]) + d * r * .97
            V += [p - t * .0022, p + t * .0022, p + d * .014 + t * .006 * math.sin(i) + (0, -.003, 0)]
            F.append([3 * i, 3 * i + 1, 3 * i + 2])
            M += [mau(c), mau(c), tron("#b03a2a", "#a3a048", .3 + .5 * q)]
        k.them(V, F, np.array(M))


def sau_rieng(k, x, y, z, ry=0.0, rx=0.0, rz=0.0, s=1.0):
    """Quả sầu riêng: thân bầu dục năm múi, gai nhọn, cuống to."""
    R, H = .085, .125
    with k.tai(x, y, z, ry=ry, rx=rx, rz=rz, s=s), k.chat("son"):
        be = lambda a: 1 + .06 * math.cos(a * 5)
        tien_song(k, tron_qua(R, H / R, 8), 15, lambda a, t: "#6a6a34", lambda a, t: be(a))
        V, F, M, n = [], [], [], 130
        for i in range(n):
            h = 1 - 2 * (i + .5) / n
            a, w = (i * 2.39996) % TAU, math.sqrt(1 - h * h)
            p = np.array([math.sin(a) * w * R * be(a), h * H, math.cos(a) * w * R * be(a)])
            d = np.array([p[0] / R ** 2, p[1] / H ** 2, p[2] / R ** 2]); d /= np.linalg.norm(d)
            e = np.cross(d, (.2, .3, 1)); e /= np.linalg.norm(e)
            f = np.cross(d, e)
            V += [p + .015 * (math.cos(q) * e + math.sin(q) * f) - d * .002 for q in (0, TAU / 4, TAU / 2, TAU * .75)] + [p + d * .0155]
            F += [[5 * i + j, 5 * i + (j + 1) % 4, 5 * i + 4] for j in range(4)]
            M += [mau("#5f6430")] * 4 + [tron("#a39a50", "#8f7a3c", rng.uniform(0, 1))]
        k.them(V, F, np.array(M))
        k.ong("#7a6a3c", [(0, H * .93, 0), (.003, H * 1.18, 0), (.008, H * 1.4, 0)], [.014, .011, .015], 7)


def dua_hau(k, x, y, z, r=.115, ry=0.0, rz=1.4):
    """Quả dưa hấu sọc xanh sẫm nằm nghiêng."""
    with k.tai(x, y, z, ry=ry, rz=rz), k.chat("son"):
        tien_song(k, tron_qua(r, 1.18, 9), 33, lambda a, t: tron("#2c4a24", "#7f9a56", (round(a / TAU * 33) % 3 == 0) * (.6 + .4 * math.sin(t * 40 + a * 3)) * math.sin(math.pi * min(1, t * 1.02)) ** .5))
        k.ong("#7a7a44", [(0, r * 1.17, 0), (.006, r * 1.3, .004)], [.005, .004], 5)


def nua_dua_hau(k, x, y, z, r=.11, rx=1.2, ry=0.0):
    """Nửa quả dưa bổ đôi, ruột đỏ, hạt đen; mặt cắt quay lên +y rồi ngả theo rx."""
    with k.tai(x, y, z, rx=rx, ry=ry), k.chat("son"):
        tien_song(k, [(-r * math.cos(a), r * math.sin(a)) for a in np.linspace(0, math.pi / 2, 6)], 30, lambda a, t: "#2c4a24" if round(a / TAU * 30) % 3 else "#7f9a56")
        with k.chat("men"):
            tien_tho(k, ["#3f6a30", "#d3d9ae", "#cf7a62", "#b8322c", "#b02a28", "#a82826"], [(0, r), (.0004, r * .955), (.0006, r * .9), (.0008, r * .86), (.001, r * .45), (.001, 0)], 30)
            with k.chi("gan"):
                for i in range(26):
                    a, q = i * 2.4, r * (.42 + .3 * (i % 4) / 3)
                    with k.tai(math.sin(a) * q, .002, math.cos(a) * q, ry=a):
                        k.cau("#1d1512", 0, 0, 0, .0022, .0012, .0042, muc=0)


def dua_qua(k, x, y, z, rx=0.0, ry=0.0, rz=0.0, s=1.0):
    """Quả dứa: mắt nổi hình quả trám, chỏm lá."""
    n, m, R, H = 14, 11, .052, .15
    with k.tai(x, y, z, rx=rx, ry=ry, rz=rz, s=s):
        V, C = [], []
        for i in range(m):
            t = i / (m - 1)
            q = R * math.sin(math.pi * (.13 + .74 * t)) ** .55
            for j in range(n):
                a = (j + .5 * (i % 2)) * TAU / n
                g = 1.06 if (i + j) % 2 == 0 else .97
                V.append((math.sin(a) * q * g, H * t, math.cos(a) * q * g))
                C.append(tron("#c08a34", "#6f6a30", .25 + .5 * t + .2 * math.sin(j * 2 + i)) * (1.12 if g > 1 else .62))
        with k.chat("son"):
            k.them(V, o_luoi(m - 1, n, kin=True) + [list(range(n))[::-1], [(m - 1) * n + j for j in range(n)]], np.array(C))
        for i in range(17):
            a, t = i * 2.4, i / 17
            ct.la(k, (math.sin(a) * .016 * (1 - t), H + .01 * t, math.cos(a) * .016 * (1 - t)), (math.sin(a) * (1.1 - t), .9 + t, math.cos(a) * (1.1 - t)), .07 + .035 * t, .019, "#4a6a3c", "#8aa068", cong_=.25 * (1 - t), dot=2, dang="dai")


def nai_chuoi(k, x, y, z, s=1.0, ry=0.0, n=8, chin=1.0, rx=0.0):
    """Nải chuối chín úp, hai tầng quả cong."""
    c, c2 = tron("#6d8a34", "#cfa23a", chin), tron("#a8ac48", "#d8b44c", chin)
    with k.tai(x, y, z, ry=ry, s=s, rx=rx), k.chat("son"):
        for t in (0, 1):
            m = n - t
            for i in range(m):
                a = (i - (m - 1) / 2) * 1.5 / m
                P = [(math.sin(a) * d, h - .03 * t, math.cos(a) * d - .02 * t) for d, h in ((.0, .085), (.03, .088), (.075, .078), (.12, .052), (.148, .02), (.155, .006))]
                k.ong(tron(c, c2, rng.uniform(0, 1)), P, [.006, .0105, .0175, .0175, .01, .0045], 5)
                k.C[-1][-9:] = mau("#4a3a24")
        k.ong("#7a7434", [(0, .055, .012), (0, .085, -.004), (0, .115, -.02)], [.018, .022, .014], 7)


def qua_oi(k, x, y, z, ry=0.0):
    trai(k, (x, y, z), [(-.036, 0), (-.034, .014), (-.018, .032), (.004, .036), (.024, .027), (.036, .014), (.038, 0)], ["#6a6a3a", "#7f9a48", "#8aa650", "#93ac58", "#8aa650", "#6f8a40", "#4a4a28"], 10, ry=ry, rx=rng.uniform(-1, 1), rz=rng.uniform(-1, 1))


def xep(k, ham, W, D, nx, nz, tang, cach, y0=0.0, xo=.12):
    """Xếp quả thành đống: tầng trên thưa hơn, lệch nửa ô. ham(k, x, y, z, ry)."""
    for t in range(tang):
        for i in range(nx - t):
            for j in range(max(1, nz - t)):
                if t < tang - 1 and 0 < i < nx - t - 1 and 0 < j < nz - t - 1:  # quả bị tầng trên che kín
                    continue
                dx, dz = W / nx, D / nz
                ham(k, (i - (nx - t - 1) / 2) * dx + rng.uniform(-xo, xo) * dx, y0 + t * cach, (j - (max(1, nz - t) - 1) / 2) * dz + rng.uniform(-xo, xo) * dz, rng.uniform(0, TAU))


# ===== MÔ HÌNH =====
@mau_vat("to-pho", ao=.1, dat=False)
def _(k):
    R, H = .105, .078
    with k.tai(-.075, 0, 0):
        bat_su(k, 0, 0, 0, R, H, nuoc="#b98f4c", day_=.82)
        y, r = H * .82, R * .9
        with k.chat("son", co=.3):  # bánh phở nổi thành nếp
            tien_tho(k, "#d9d0b8", [(y - .004, r * .8), (y + .004, r * .62), (y + .009, r * .3), (y + .01, 0)], 20, tam=(-.004, .004))
            for i in range(34):
                a, q = i * 2.4, r * .62 * math.sqrt((i + .5) / 34)
                P = [(math.sin(a) * q + .034 * math.sin(t + i), 0, math.cos(a) * q + .034 * math.cos(t * .8 + i * 1.3)) for t in np.linspace(-1.2, 1.2, 7)]
                soi(k, [(px, y + .0115 * max(0, 1 - (math.hypot(px, pz) / r) ** 2) + .0015 * math.sin(j * 1.8 + i), pz) for j, (px, _, pz) in enumerate(P)], mau("#ebe5d5") * rng.uniform(.94, 1.05), .0031, .3)
        for i in range(9):  # thịt bò tái chín xếp xoè
            a = -1.25 + i * .33
            lat_thit(k, math.sin(a) * .034 + .004, y + .015 + .0011 * i, math.cos(a) * .03 - .004, .036, .062, BO_TAI if i % 3 == 1 else BO_CHIN, ry=a, rx=-.12, rz=.1)
        with k.chat("men"):  # hành chần đầu trắng
            for i in range(4):
                k.ong("#dfe3cc", [(-.05 + .008 * i, y + .015, -.052 + .006 * i), (-.028 + .008 * i, y + .02, -.03 + .003 * i), (-.004 + .008 * i, y + .016, -.036 + .008 * i)], [.0045, .004, .003], 6, c2="#6f9a42")
        hanh_la(k, .0, y + .016, -.002, .05, 46)
        with k.chat("men"), k.chi("gan"):
            for i in range(5):
                k.tien("#b3281e", [(y + .02, .004), (y + .0222, .004)], 7, tam=(.03 + .012 * math.sin(i * 2.4), -.03 + .012 * math.cos(i * 2.4)))
            for i in range(14):  # váng mỡ quanh mép
                a = i * 1.3
                k.tien("#d3a95c", [(y, .0035), (y + .0008, .003)], 8, tam=(math.sin(a) * r * .88, math.cos(a) * r * .88))
    with k.tai(.135, 0, -.045):  # đĩa rau thơm, chanh, ớt
        dia_su(k, 0, 0, 0, .082, .016)
        for i in range(9):
            a = i * 2.4
            nhanh_rau(k, (math.sin(a) * .016 - .008, .012 + .002 * i, math.cos(a) * .016 - .01), (math.sin(a), .22, math.cos(a)), .055, 4, *(("#3f6d2c", "#7ba04a") if i % 3 else ("#5a7a38", "#92ac58")))
        for i in range(3):
            mui_chanh(k, .034 + .012 * i, .028, .036 - .03 * i, .019, ry=1.2 + .5 * i, rx=.5)
        ot(k, -.035, .013, .042, 1.2), ot(k, -.02, .013, .053, 1.6, c="#a82a1c")
    with k.tai(.115, 0, .115, ry=1.35):  # đũa gác, thìa
        doi_dua(k, 0, .006, 0)
        with k.chat("men"):
            k.hop(SU, 0, .003, .07, .034, .007, .013, vat=.003)
    thia(k, .1, 0, .158, 1.42, .15)


def doi_dua(k, x, y, z, ry=0.0, L=.235, c="#7a4a2a"):
    with k.tai(x, y, z, ry=ry), k.chat("go-tron"):
        for s in (-1, 1):
            k.ong(c, [(s * .004, .0035, -L / 2), (s * .0075, .0035, L / 2)], [.0024, .0038], 6)


@mau_vat("bep-than-to-ong", ao=.25)
def _(k):
    bep_to_ong(k, 0, 0, 0)
    am_nhom(k, 0, .301, 0, 1.12, ry=.35)
    vien_than(k, .27, 0, .02, ry=.2)
    vien_than(k, .28, .086, .015, ry=.5)
    vien_than(k, .235, 0, .17, ry=.8)
    vien_than(k, -.25, 0, .09, c="#a59488", lo="#5a4a42", canh_="#b5a392")  # than đã tàn
    with k.chat("kim-loai"):  # kẹp than hai càng, chốt giữa
        for s in (-1, 1):
            k.ong("#4a4644", [(s * .012, .006, .33), (s * .02, .006, .29), (0, .006 + .004 * s, .22), (-s * .028, .006, .1 + .1), (-s * .04, .006, .05 + .1)][::-1] if False else [(-.12 + s * .02, .006, .3), (-.06 + s * .028, .006, .285), (.0, .006 + .003 * s, .262), (.12 - s * .02, .006, .24), (.2 - s * .032, .006, .225), (.225 - s * .022, .006, .22)], .0048, 6)
            k.vanh("#4a4644", -.138 + s * 0, .006, .304 + s * .024, .019, .0042, canh=10, ngang=5)
        k.tru("#77797a", 0, .009, .262, .007, .007, .012, 8)


@mau_vat("noi-nuoc-pho", ao=.3)
def _(k):
    with k.chat("kim-loai"):  # bếp lò gò bằng thùng phuy
        tien_song(k, [(0, .29), (.01, .3), (.1, .3), (.115, .308), (.13, .3), (.28, .3), (.295, .308), (.31, .3), (.4, .3), (.412, .308), (.42, .3)], 36, lambda a, t: tron("#5d4a40", "#8a5230", .45 + .4 * math.sin(a * 4 + t * 5) * math.cos(t * 13 + a)))
        tien_tho(k, ["#3a302c", "#2a2422", "#1d1a1a"], [(.42, .3), (.415, .24), (.34, .2)], 36)
        for u, v, w, h in ((-.095, .2, .018, .17), (.095, .2, .018, .17), (0, .292, .208, .018), (0, .108, .208, .018)):  # cửa lò
            k.hop("#4a3c36", u, v, .285, w, h, .07, vat=.003)
        k.hop("#5d4a40", .16, .2, .318, .16, .15, .008, ry=.75, vat=.002)
        for i in range(3):
            a = i * TAU / 3 + math.pi
            k.hop("#3f3632", math.sin(a) * .255, .43, math.cos(a) * .255, .05, .04, .09, ry=a, vat=.005)
    with k.o("sang"), k.chat("nhua"):
        k.hop("#a83c18", 0, .2, .272, .175, .168, .004, vat=.001)
        for i in range(7):  # lưỡi lửa
            k.tien(np.array([mau("#d8521a"), mau("#f0932a"), mau("#ffd070")]), [(.12, .017), (.16 + .02 * (i % 3), .012), (.21 + .025 * ((i * 2) % 3), .001)], 6, tam=(-.066 + .022 * i, .282))
    with k.chat("go-tron"):  # củi gộc thò ra cửa lò
        for i, (x0, ry) in enumerate(((-.045, -.12), (.01, .06), (.05, .22))):
            with k.tai(x0, .128 + .012 * i, .3, ry=ry):
                k.ong("#6a4a34", [(0, 0, -.05), (0, .004, .12), (0, -.002, .25)], [.018, .02, .019], 7, c2="#8a6a4a")
    noi_nhom(k, 0, .45, 0, .255, .42, day_nuoc=None)
    nuoc_pho(k, 0, .45 + .42 * .87, 0, .243, 3)
    muoi(k, .08, .84, .1, .4, .055, ry=-.75, rz=.15)
    with k.tai(-.4, .262, .06, rz=-.16, ry=.35):  # vung dựng tựa thân lò
        with k.tai(rz=math.pi / 2), k.chat("thep"):
            C = mau(INOX)
            tien_tho(k, [C * .7, C, C, C * .95, C], [(-.004, .268), (.004, .268), (.006, .255), (.028, .15), (.034, 0)], 36)
            tien_tho(k, C * .6, [(.03, 0), (.002, .255), (-.004, .268)][::1], 36)
            k.ong(C * .8, [(-.04, .03, 0), (-.035, .062, 0), (.035, .062, 0), (.04, .03, 0)], .008, 6)
    with k.tai(.44, 0, .16):  # rổ xương, gừng hành nướng để thêm
        thung_tre(k, .13, .075, .75, 5, 28)
        for i in range(6):
            xuong_ong(k, .045 * math.sin(i * 2.2), .045 + .014 * i, .045 * math.cos(i * 2.2), .15, .013, ry=i * 1.1, rz=.15)


@mau_vat("gio-banh-mi", ao=.25, dat=False)
def _(k):
    r, h = .3, .24
    thung_tre(k, r, h, .72, 9, 48)
    with k.chat("go-tron", co=.4):  # hai quai mây
        for s in (-1, 1):
            k.ong(MAY, [(s * (r + .004), h - .03, -.07), (s * (r + .02), h + .035, -.05), (s * (r + .024), h + .055, 0), (s * (r + .02), h + .035, .05), (s * (r + .004), h - .03, .07)], .009, 7)

    def vai(u, v):  # khăn lót vắt qua miệng giỏ phía trước
        a, t = (u - .5) * 2.3, v
        q = r + .016 - .10 * max(0, (t - .62) / .38) if t > .55 else r + .018 + .008 * math.sin(u * 19) * (1 - t)
        y = h + .012 if .55 < t <= .72 else h + .012 - .06 * (t - .72) / .28 if t > .72 else h + .012 - .15 * (1 - t / .55) * (1 + .18 * math.sin(u * 5 + 1))
        return math.sin(a) * q, y, math.cos(a) * q
    ke = lambda u, v: "#5f7f98" if (v < .09 and v > .03) or .16 < v < .2 else "#ded8c8"
    tam_cong(k, vai, 26, 16, ke, "vai", .003, .5)
    with k.chat("vai"):
        tien_tho(k, ["#cfc8b6", "#bdb6a4"], [(h - .05, r * .97), (h - .03, 0)], 28)
    # lớp dưới xếp nằm, vài ổ dựng nghiêng bên trên
    for t, (n, R, y) in enumerate(((11, .2, h - .03), (8, .13, h + .025), (4, .06, h + .075))):
        for i in range(n):
            a = i * TAU / n + t * .5
            with k.tai(math.sin(a) * R, y + rng.uniform(0, .012), math.cos(a) * R, ry=a + rng.uniform(-.25, .25), rx=rng.uniform(-.2, .2), rz=rng.uniform(-.3, -.05)):
                o_banh_mi(k, rng.uniform(.2, .225), .038, 9)
    for i in range(3):  # lấp lòng giỏ
        with k.tai((i - 1) * .055, h - .005 + .01 * (i % 2), 0, ry=math.pi / 2 + .1 * (i - 1)):
            o_banh_mi(k, .2, .036, 8)


@mau_vat("dia-banh-mi", ao=.08, dat=False)
def _(k):
    dia_su(k, 0, 0, 0, .15, .018)
    tam_cong(k, lambda u, v: ((u - .5) * .25, .011 + .014 * (abs(2 * u - 1) ** 4 + abs(2 * v - 1) ** 5 * .5) + .0015 * math.sin(u * 17 + v * 9), (.5 - v) * .18), 12, 8, "#d8c9a4", "vai", .001, .3)
    L, r = .225, .04
    with k.tai(0, .041, -.01, ry=.12):
        with k.tai(0, .0, 0, rx=math.pi + .12):
            nua_banh(k, L, r, False)
        with k.tai(0, .013, -r * .92, rx=-.62), k.tai(0, 0, r * .92):
            nua_banh(k, L, r)
        with k.chat("dat-nung", co=.2):  # pate phết
            k.ong("#8a5a3e", [(-.085, .003, .006), (-.04, .005, .01), (.02, .004, .008), (.085, .003, .006)], [.012, .022, .022, .012], 8, det=.25)
        for i in range(7):  # xà lách lót
            ct.la(k, (-.08 + i * .027, .006, -.006), (.1 * math.sin(i * 3), .22, 1), .054, .046, "#6f9a40", "#a9c268", cong_=.25, dot=4, nhan=.14)
        for i in range(6):  # chả lụa, thịt nguội viền đỏ
            with k.tai(-.075 + i * .03, .0125 + .0012 * i, .014 + .003 * (i % 2), rx=.12, ry=.1 * i, rz=.16):
                a_, b_ = (("#dcc0aa", "#c9a78c"), ("#c98a80", "#a83a2c"))[i % 2]
                with k.chat("men"):
                    tien_tho(k, [mau(b_), mau(b_), mau(a_), mau(a_)], [(0, .024), (.0032, .024), (.0034, .0215), (.0036, 0)], 18)
        with k.chat("men"):
            for i in range(5):  # dưa leo thái dọc
                with k.tai(-.06 + i * .03, .018, .008, ry=1.45 + .06 * i, rx=.1):
                    k.hop("#c3d09a", 0, 0, 0, .008, .008, .075, vat=.002).hop("#4f7a34", .003, .0035, 0, .006, .003, .075, vat=.001)
            for i in range(44):  # đồ chua: cà rốt, củ cải
                x0 = -.09 + .18 * i / 43 + rng.uniform(-.006, .006)
                a, z0, y0 = rng.uniform(-1.2, 1.2), rng.uniform(.012, .036), .021 + rng.uniform(0, .01)
                k.ong("#c96f28" if i % 2 else "#e2ddca", [(x0 - .018 * math.cos(a), y0, z0 - .012 * math.sin(a)), (x0, y0 + rng.uniform(.002, .007), z0), (x0 + .018 * math.cos(a), y0 - .003, z0 + .012 * math.sin(a))], .0019, 4)
        for i in range(7):  # rau mùi
            nhanh_rau(k, (-.085 + i * .028, .024, .012), (.5 * math.sin(i * 2), .5, 1), .04, 4, "#3f7430", "#74a048", .95, .4)
        for i in range(8):  # ớt lát
            with k.tai(-.08 + i * .023, .033, .034 + .005 * math.sin(i * 2), rx=.5, rz=.3 * math.sin(i)), k.chat("men"):
                k.tien("#b3281e", [(0, .005), (.002, .005)], 9).tien("#dca06a", [(.0021, .0028), (.0024, .0026)], 7)


@mau_vat("ca-phe-phin", ao=.08, dat=False)
def _(k):
    def phin(x, y, z):
        """Phin nhôm: đĩa đỡ, thân, nắp có núm."""
        C = mau("#c6c8c6")
        with k.tai(x, y, z), k.chat("thep"):
            tien_tho(k, [C * .8, C * .8, C, C, C], [(0, 0), (0, .03), (.002, .043), (.006, .046), (.005, .044)], 32)
            tien_tho(k, [C, C * .8], [(.005, .044), (.003, .03)], 32)
            tien_tho(k, [C * .8, C, C * .75, C, C, C, C], [(.003, .031), (.008, .031), (.0095, .0305), (.011, .031), (.05, .032), (.052, .034), (.054, .034)], 32)
            tien_tho(k, [C * .8, C, C, C * .9, C], [(.053, .0355), (.057, .036), (.0585, .034), (.062, .018), (.063, 0)], 32)
            k.tien(C, [(.0625, .004), (.066, .0035), (.069, .007), (.073, .006)], 10)

    dia_su(k, -.06, 0, .0, .068, .012, vien="#8a5a34")
    with k.tai(-.06, .005, 0):  # ly nhỏ: sữa đặc dưới đáy, cà phê đang nhỏ giọt
        ly_kinh(k, 0, 0, 0, .034, .088)
        with k.chat("nuoc"):
            tien_tho(k, ["#d8c39a", "#d8c39a", "#3a1f12", "#2a150c", "#2f190e"], [(.006, .0265), (.024, .0285), (.0245, .0286), (.05, .0309), (.0505, 0)], 24)
            for y, q in ((.081, .0016), (.068, .002), (.055, .0018)):
                k.tien("#2a150c", [(y - q, q * .4), (y - q * .4, q), (y + q * .6, q * .7), (y + q * 2.4, q * .1)], 7)
        phin(0, .088, 0)
    with k.tai(.06, 0, -.035):  # ly đá
        ly_kinh(k, 0, 0, 0, .037, .125)
        with k.chat("nuoc"):
            tien_tho(k, ["#6a4226", "#7a4e2e", "#8a5c38", "#7a4e2e"], [(.008, .029), (.05, .0315), (.09, .0345), (.0905, 0)], 24)
        with k.chat("kinh"):
            for i in range(7):
                a = i * 2.4
                k.hop("#cbd6d8", math.sin(a) * .017 * (i < 5), .091 + .012 * (i // 3), math.cos(a) * .017 * (i < 5), .019, .018, .02, rx=i * .9, ry=i * 1.7, rz=.3, vat=.003)
        with k.chat("thep"):  # thìa cán dài dựng trong ly
            k.ong(INOX, [(-.012, .04, 0), (.026, .125, .004), (.045, .175, .006)], [.002, .002, .0035], 6, det=.6)
    with k.tai(.03, 0, .068):  # lon sữa đặc mở nắp, nhãn chữ chung
        with k.chat("thep"):
            C = mau(INOX)
            tien_tho(k, [C * .7, C, C * .8, C * .8, C, C, C * .8], [(0, .035), (.002, .037), (.004, .0365), (.074, .0365), (.076, .037), (.078, .037), (.078, .0355)], 28)
            tien_tho(k, C * .55, [(.078, .0355), (.066, .035)], 28)
            with k.tai(0, .078, -.036, rx=-1.1), k.tai(0, 0, .036):
                tien_tho(k, C, [(0, .0345), (.001, .034), (.0012, 0)], 24)
                tien_tho(k, C * .8, [(.0, 0), (.0, .0345)][::-1], 24)
        with k.chat("nuoc"):
            tien_tho(k, "#ddc795", [(.066, .035), (.0665, 0)], 24)
        with k.chat("son"):
            tien_tho(k, ["#e3dcc8", "#e3dcc8", "#8a2c26", "#8a2c26", "#e3dcc8", "#e3dcc8"], [(.007, .0369), (.02, .0369), (.0201, .037), (.05, .037), (.0501, .0369), (.071, .0369)], 28)
            for i, w in enumerate("SỮA ĐẶC"):
                a = (i - 3) * .27 + .1
                if w != " ":
                    chu(k, w, math.sin(a) * .0372, .035, math.cos(a) * .0372, .013, "#ecdcae", ry=a, o="goc", chat="son")
    thia(k, -.025, 0, .1, 1.3, .125)


@mau_vat("mam-bun-dau", ao=.08, dat=False)
def _(k):
    R = .22
    with k.chat("go-tron", co=.4):  # mẹt tre
        tien_tho(k, ["#8f7a44", TRE, TRE_SANG], [(0, R * .9), (.004, R * .97), (.022, R)], 40)
        n, V, C = 40, [(0, .007, 0)], [mau(TRE)]
        for j in range(1, 12):
            V += [(math.sin(a) * R * .97 * j / 11, .007, math.cos(a) * R * .97 * j / 11) for a in np.arange(n) * TAU / n]
            C += [mau(TRE_SANG if (i // 2 + j) % 2 else "#a48a4a") for i in range(n)]
        k.them(V, [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)] + [[1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n] for j in range(10) for i in range(n)], np.array(C))
        k.vanh(TRE_SANG, 0, .02, 0, R, .007, canh=24, ngang=5).vanh("#a48a4a", 0, .009, 0, R * .985, .006, canh=24, ngang=5)
    with k.chi("gan"):
        for i in range(14):
            a = i * TAU / 14
            buoc(k, (math.sin(a) * R, .016, math.cos(a) * R), (math.cos(a), 0, -math.sin(a)), .013, 1, .002, MAY)
    with k.chat("la-xanh", co=1.6):  # hai mảnh lá chuối cắt tròn
        for s in (-1, 1):
            V, C = [], []
            for i in range(17):
                t = i / 16 * 2 - 1
                w = math.sqrt(max(0, 1 - t * t)) * R * .95
                for j in range(6):
                    V.append((t * R * .95, .0105 + .0015 * math.sin(i * 1.7 + j) + (j == 5) * .004 + (s > 0) * .001, s * (w * (j / 5) * (1 + .02 * math.sin(i * 5)) - .01)))
                    C.append(tron("#4f7430", "#6f8c3e", .5 + .5 * math.sin(i * 2.3)) * (1.25 if j == 0 else 1))
            k.them(V, o_luoi(16, 5, dao=s < 0), np.array(C))
    # bát mắm tôm đánh sủi, ớt, quất
    with k.tai(0, .012, .005):
        bat_su(k, 0, 0, 0, .046, .032, nuoc="#7a5262", day_=.78)
        with k.chat("men"):
            for i in range(26):
                a, q = i * 2.4, .036 * math.sqrt((i + .5) / 26)
                k.cau(tron("#a58490", "#c4aab0", rng.uniform(0, 1)), math.sin(a) * q, .0255, math.cos(a) * q, rng.uniform(.002, .0042), muc=0)
            for i in range(5):
                k.tien("#b3281e", [(.028, .0042), (.0302, .0042)], 7, tam=(.012 * math.sin(i * 2.4) + .01, .012 * math.cos(i * 2.4)))

    def cum(a, r):
        return k.tai(math.sin(a) * r, .013, math.cos(a) * r, ry=a)

    with cum(-1.75, .125):  # bún lá ép miếng
        for t, (nx, nz) in enumerate(((3, 3), (2, 2))):
            for i in range(nx):
                for j in range(nz):
                    with k.tai((i - (nx - 1) / 2) * .041, .009 + t * .018, (j - (nz - 1) / 2) * .034, ry=rng.uniform(-.12, .12)), k.chat("son"):
                        k.hop("#dcd6c6", 0, 0, 0, .038, .016, .03, vat=.005)
                        with k.chi("gan"):
                            for q in range(7):
                                z0 = -.013 + q * .0043
                                k.ong("#eeeadd", [(-.019, -.002, z0), (-.013, .0085, z0 + .001), (.0, .0092, z0 - .001 * (-1) ** q), (.013, .0085, z0), (.019, -.002, z0 + .001)], .0017, 4)
    with cum(-.62, .135):  # đậu rán vàng, vài miếng ngửa mặt cắt trắng
        for t, (nx, nz) in enumerate(((4, 3), (3, 2), (1, 1))):
            for i in range(nx):
                for j in range(nz):
                    with k.tai((i - (nx - 1) / 2) * .029, .0105 + t * .0205, (j - (nz - 1) / 2) * .029, ry=rng.uniform(-.2, .2)), k.chat("dat-nung", co=.15):
                        k.hop("#cf9a40", 0, 0, 0, .026, .02, .026, vat=.0035)
                        k.C[-1] = k.C[-1] * loang(k.V[-1], .008, .3)[:, None]
                        if (i + j + t) % 2:
                            k.hop("#e8dfc4", 0, 0, .0125, .021, .0155, .002, vat=.0005)
    with cum(.55, .135):  # chả cốm
        for i in range(8):
            with k.tai((i % 4 - 1.5) * .03, .008 + .012 * (i // 4), (.5 - i // 4) * .03, rx=.5, ry=.2 * math.sin(i)), k.chat("dat-nung", co=.15):
                tien_tho(k, ["#8a5a24", "#b07c30", "#b98a3a", "#a99848", "#b39a4a"], [(-.006, .015), (-.004, .019), (.004, .019), (.006, .016), (.0065, 0)], 14)
                k.C[-1] = k.C[-1] * loang(k.V[-1], .006, .35)[:, None]
                with k.chi("gan"):
                    for q in range(6):
                        k.cau("#8a9a48", .011 * math.sin(q * 2.4), .0065, .011 * math.cos(q * 2.4), .0022, .0008, .0014, muc=0)
    with cum(1.72, .13):  # thịt chân giò luộc thái lát
        dai_ = ("#d9b26a", "#e3d3bc", "#e3d3bc", "#b98a78", "#a87464", "#dccab2", "#b08070", "#b08070")
        for i in range(11):
            with k.tai((i - 5) * .0125, .016, .004 * math.sin(i * 2), rx=.0, rz=-.95):
                tam_cong(k, lambda u, v: ((v - .5) * .05, .001 * math.sin(u * 4 + i), (.5 - u) * .062 * (1 - .2 * abs(2 * v - 1) ** 3)), 5, 7, lambda u, v: dai_[int(round(v * 7))], "men", .0028)
    with cum(math.pi, .135):  # kinh giới, tía tô, dưa leo
        for i in range(16):
            a = i * 2.4
            nhanh_rau(k, (.045 * math.sin(a) * math.sqrt(i / 16) * 1.3, .004 + .0016 * i, .03 * math.cos(a) * math.sqrt(i / 16)), (math.sin(a), .35, math.cos(a)), .055, 4, *(("#4a7432", "#86a650") if i % 3 else ("#5a3040", "#6f5a48")))
        with k.chat("men"):
            for i in range(6):
                with k.tai(.055 - .013 * i, .013, -.062 + .002 * i, rx=-.6, ry=.15):
                    tien_tho(k, ["#4f7a34", "#4f7a34", "#cdd9a4", "#dfe3bc", "#cfd8a0"], [(-.0015, .0145), (.0015, .0145), (.0016, .0125), (.0017, .006), (.0017, 0)], 16)
    for i in range(3):
        mui_chanh(k, .062 * math.sin(2.55 + .35 * i), .031, .062 * math.cos(2.55 + .35 * i), .015, ry=1 + i, rx=.4, c="#9a8a34" if i == 1 else "#4f7f30")
    ot(k, .066, .014, .03, 2.4)


@mau_vat("quay-pho", ao=.5)
def _(k):
    W, D, H, xq = 1.6, .66, .76, -.1
    with k.chat("go"):  # quầy gỗ ốp ván
        k.hop(GO_SAM, xq, H - .02, 0, W, .04, D, vat=.006)
        for i in range(8):
            k.hop(tron("#7a5538", "#8f6844", rng.uniform(0, 1)), xq - W / 2 + .1 + i * (W - .0) / 8, H / 2 + .02, D / 2 - .035, W / 8 - .006, H - .1, .02, vat=.003)
        for s in (-1, 1):
            k.hop("#7a5538", xq + s * (W / 2 - .03), H / 2 + .02, 0, .02, H - .1, D - .08, vat=.003)
            for t in (-1, 1):
                k.hop(GO_SAM, xq + s * (W / 2 - .035), H / 2 - .02, t * (D / 2 - .04), .055, H - .04, .055, vat=.005)
    # tủ kính treo bò, gà
    xt, yt, ht = -.42, H, .56
    tu_kinh(k, xt, yt, .06, .9, ht, .4)
    with k.chat("thep"):
        k.ong(INOX, [(xt - .43, yt + ht - .05, .06), (xt + .43, yt + ht - .05, .06)], .007, 7)
    ym = yt + ht - .065
    for i, (L, r) in enumerate(((.3, .052), (.25, .06), (.33, .046))):
        thit_treo(k, xt - .37 + i * .125, ym, .06, L, r, i * 1.9)
    for i in range(3):
        ga_treo(k, xt + .06 + i * .145, ym, .06, 1.0, ry=(-.3, .15, .4)[i], tg=700)
    with k.tai(xt - .22, yt + .008, .13):  # khay lòng, thịt thái dưới đáy tủ
        with k.chat("thep"):
            k.hop(INOX, 0, .006, 0, .3, .012, .16, vat=.004)
        for i in range(8):
            lat_thit(k, -.11 + i * .031, .02, 0, .05, .11, BO_CHIN, rz=.45)
    # thớt gỗ nghiến, dao phay, thịt đang thái
    with k.tai(.27, H, .1):
        with k.chat("go-tron"):
            tien_tho(k, ["#5a3a24", "#6f4a2e", "#6f4a2e", "#a87e50", "#b48a5a", "#a87848"], [(0, .165), (.01, .172), (.075, .172), (.082, .165), (.08, .09), (.079, 0)], 30)
            k.vanh("#4a4644", 0, .04, 0, .1725, .003, canh=22, ngang=4)
        with k.tai(.06, .087, .03, ry=.9):
            with k.chat("thep"):
                mieng(k, [(-.1, -.045), (.1, -.045), (.105, .04), (.09, .048), (-.1, .045)], -.0015, .003, "#b5b8b8", "thep") if False else k.hop("#b5b8b8", 0, 0, 0, .2, .004, .088, vat=.001)
            with k.chat("go-tron"):
                k.ong("#4a2a1c", [(.1, .002, -.022), (.16, .004, -.024), (.215, .002, -.022)], [.011, .013, .014], 8)
        for i in range(9):
            lat_thit(k, -.09 + .012 * i, .088 + .0022 * i, -.02 + .004 * (i % 3), .055, .08, BO_CHIN if i % 4 else BO_TAI, ry=.3, rz=.16)
        with k.tai(-.07, .11, .08, ry=.4), k.chat("men"):
            k.cau("#7f4634", 0, 0, 0, .062, .034, .042, muc=1)
            k.C[-1] = k.C[-1] * loang(k.V[-1], .02, .35)[:, None]
    # rổ bánh phở, rổ hành, chồng bát ở nửa phải và phía sau
    with k.tai(.56, H, .17):
        thung_tre(k, .125, .055, .78, 5, 30)
        nam_soi(k, 0, .028, 0, .108, .062, 34)
    with k.tai(.56, H, -.13):
        thung_tre(k, .12, .055, .78, 5, 30)
        with k.chat("son"):
            for i in range(26):
                a, y0, z0 = rng.uniform(-.25, .25), .05 + .0022 * i, rng.uniform(-.055, .055)
                x0 = .085 * math.cos(a)
                k.ong("#e4e2d0", [(-x0 * 1.0, y0, z0 - .06 * a), (-x0 * .55, y0 + .008, z0), (x0 * .3, y0 + .008, z0), (x0 * 1.45, y0 - .01, z0 + .2 * a)], [.0055, .0045, .0045, .0015], 5, c2="#47782e")
    for i, n in enumerate((8, 7, 9)):
        chong_bat(k, .14 + i * .155, H, -.225, n, .072, .058)
    with k.tai(.4, H, .27):  # đĩa chanh ớt
        dia_su(k, 0, 0, 0, .055, .012)
        for i in range(4):
            mui_chanh(k, .022 * math.sin(i * 1.6), .021, .022 * math.cos(i * 1.6), .017, ry=i * 1.6, rx=.3)
        ot(k, .0, .018, -.03, 1.0)
    # nồi nước phở lớn trên bếp bên phải
    with k.tai(1.02, 0, .02):
        bep_to_ong(k, 0, 0, 0, 1.45, .5)
        noi_nhom(k, 0, .435, 0, .21, .36, toi=.4)
        nuoc_pho(k, 0, .435 + .36 * .86, 0, .2, 2)
        muoi(k, .05, .76, .07, .36, .05, ry=-.9, rz=.12)
    # bạt che bốn cọc, biển treo trước
    x0, x1, z0, z1, h0, h1 = -1.02, 1.32, -.45, 1.2, 2.32, 2.02
    with k.chat("thep"):
        for x in (x0, x1):
            k.ong("#8d9092", [(x, 0, z0), (x, h0 - .01, z0)], .016, 8).ong("#8d9092", [(x, 0, z1), (x, h1 - .01, z1)], .016, 8)
            k.ong("#8d9092", [(x, h1 - .01, z1), (x, h0 - .01, z0)], .012, 6)
        for z, h in ((z0, h0), (z1, h1)):
            k.ong("#8d9092", [(x0, h - .01, z), (x1, h - .01, z)], .012, 6)
    vong = lambda u, v: (x0 - .06 + (x1 - x0 + .12) * u, h1 + (h0 - h1) * v + .012 - .06 * math.sin(math.pi * v) * (.6 + .4 * math.sin(math.pi * u)), z1 + .08 + (z0 - z1 - .14) * v)
    soc = ("#33608a", "#d3cfc2", "#a8463a", "#d3cfc2")
    bat_soc(k, vong, [soc[i % 4] for i in range(17)], 6)
    bat_soc(k, lambda u, v: (x0 - .06 + (x1 - x0 + .12) * u, h1 + .01 - .12 + .12 * v, z1 + .08 + .012 * math.sin(u * 40)), [soc[i % 4] for i in range(17)], 1)
    bien_go(k, "PHỞ BÒ · PHỞ GÀ", .15, h1 - .27, z1 + .03, 1.7, .27, "#8a241c", "#ecd9a0")
    with k.chat("thep"):
        for s in (-.6, .6):
            k.ong("#6a6c6e", [(.15 + s, h1 - .02, z1), (.15 + s, h1 - .14, z1 + .03)], .003, 4)
    with k.tai(xt + .1, h1 + .02, .3):  # bóng đèn tròn
        k.ong("#2c2a2a", [(0, .15, 0), (0, -.12, 0)], .004, 4)
        with k.o("sang"), k.chat("nhua"):
            k.cau("#ffe2a0", 0, -.16, 0, .032, muc=1)
    # bàn thấp, hai ghế nhựa
    with k.tai(-.3, 0, .84):
        ban_nhua(k, 0, 0, 0, "#2f5f8e", .6, .5, .46)
        ghe_dau_nhua(k, -.5, 0, .03, ry=.1), ghe_dau_nhua(k, .5, 0, .08, ry=-.2)
        with k.tai(-.13, .462, .05):
            bat_su(k, 0, 0, 0, .085, .062, nuoc="#b98f4c", day_=.82)
            nam_soi(k, 0, .048, 0, .055, .012, 9)
            for i in range(4):
                lat_thit(k, -.02 + .014 * i, .064, .005, .03, .045, BO_CHIN, ry=.3 * i, rz=.1)
            hanh_la(k, 0, .066, 0, .04, 14)
        doi_dua(k, -.01, .462, .06, .15)
        with k.tai(.13, .462, -.1):  # ống đũa, lọ tương ớt, dấm tỏi
            with k.chat("nhua"):
                k.tien("#3a7a5a", [(0, .034), (.11, .038)], 14)
            with k.chat("go-tron"):
                for i in range(12):
                    a = i * 2.4
                    k.ong("#a8713d", [(.018 * math.sin(a), .06, .018 * math.cos(a)), (.032 * math.sin(a), .215 + .008 * (i % 3), .032 * math.cos(a))], .0035, 5)
            with k.chat("nhua"):
                for i, (c, n) in enumerate((("#a8301f", "#c8482a"), ("#d6cda8", "#3a6a4a"))):
                    k.tien(np.array([mau(q) for q in (c, c, c, n, n)]), [(0, .024), (.085, .024), (.1, .013), (.101, .015), (.12, .012)], 12, tam=(-.02 + .07 * i, .09))


@mau_vat("quan-tra-da-via-he", ao=.4)
def _(k):
    H = .46
    with k.chat("go"):  # bàn gỗ thấp
        k.hop("#8a6240", 0, H - .015, 0, .95, .03, .5, vat=.005)
        k.hop("#6f4c30", 0, H - .06, 0, .86, .06, .42, vat=.004)
        for s in (-1, 1):
            for t in (-1, 1):
                k.hop("#6f4c30", s * .42, (H - .05) / 2, t * .2, .045, H - .05, .045, vat=.004)
        k.hop("#7a5538", 0, .13, 0, .84, .018, .4, vat=.003)
    # tủ kính bánh kẹo
    tu_kinh(k, -.24, H, -.05, .4, .34, .24, (.165,))
    for t in range(2):
        for i in range(4):
            with k.tai(-.24 - .135 + i * .09, H + .01 + t * .16, -.05):
                c = ("#a8463a", "#cf9a3e", "#4a7a5a", "#3f6a94", "#b8782e", "#8a4a6a", "#d3c08a", "#7a3a2a")[i + 4 * t]
                if (i + t) % 2:
                    for q in range(3):
                        with k.chat("son"):
                            k.hop(mau(c) * (1 - .1 * q), 0, .014 + .026 * q, .0, .072, .024, .15, vat=.004)
                            k.hop("#e3dcc8", 0, .014 + .026 * q, .0755, .05, .012, .002, vat=.0004)
                else:
                    with k.chat("kinh-trong"):
                        tien_tho(k, "#c4d2d2", [(0, .034), (.075, .034), (.085, .026)], 14)
                    with k.chat("son"):
                        for q in range(16):
                            a = q * 2.4
                            k.cau(mau(c) * rng.uniform(.8, 1.2), .02 * math.sin(a) * math.sqrt((q % 5) / 4), .012 + .004 * q, .02 * math.cos(a) * math.sqrt((q % 5) / 4), .009, .007, .009, muc=0)
                        k.tien(c, [(.084, .029), (.1, .029)], 14)
    with k.tai(-.24, H + .352, -.05):  # trên nóc: chồng gói hướng dương, bánh
        for i in range(5):
            with k.chat("nhua"):
                k.hop(("#b8782e", "#a8463a", "#cf9a3e")[i % 3], -.09 + .045 * i, .008 + .003 * (i % 2), .0, .042, .016, .13, ry=.1 * math.sin(i), rz=.12, vat=.006)
    # ấm tích trong giỏ ấp
    with k.tai(.1, H, -.08):
        dan_tre(k, [(0, .088), (.03, .1), (.06, .106), (.09, .108), (.12, .106), (.15, .1), (.17, .096)], 30, "#b8904e", "#8a6a38", .002, False)
        with k.chat("vai"):
            tien_tho(k, ["#8a3a34", "#9a463c", "#7a302c"], [(.17, .1), (.18, .09), (.172, .05)], 24)
        with k.chat("men"):
            tien_tho(k, [SU, SU, LAM, SU, SU, SU], [(.165, .06), (.195, .052), (.198, .05), (.21, .036), (.222, .02), (.224, 0)], 22)
            k.cau(LAM, 0, .232, 0, .0105, muc=1)
            k.ong(SU, [(.07, .12, .03), (.115, .15, .05), (.135, .19, .058)], [.017, .012, .0085], 8)
        with k.chat("go-tron"):
            k.ong(MAY, [(-.1, .15, 0), (-.095, .26, 0), (0, .315, 0), (.095, .26, 0), (.1, .15, 0)], .0055, 6)
    # khay ly, bình trà đá
    with k.tai(.06, H, .14):
        with k.chat("thep"):
            C = mau(INOX)
            tien_tho(k, [C * .7, C, C, C * .8, C * .8], [(0, .125), (.012, .138), (.013, .133), (.003, .12), (.003, 0)], 30)
        for i in range(7):
            a = i * TAU / 6
            q = 0 if i == 6 else .085
            with k.tai(math.sin(a) * q, .004, math.cos(a) * q):
                if i in (0, 5):
                    ly_kinh(k, 0, 0, 0, .031, .092, nuoc="#b98a3e", day_=.78)
                    with k.chat("kinh"):
                        for w in range(2):
                            k.hop("#d5dee0", -.008 + .015 * w, .073, .004, .015, .014, .015, rx=.5, ry=w, vat=.002)
                else:
                    with k.chat("kinh-trong"):  # ly úp
                        tien_tho(k, "#c4d2d2", [(0, .031), (.088, .025), (.092, .024), (.092, 0)], 14)
    with k.tai(.34, H, -.07):  # bình ủ trà đá có vòi
        with k.chat("nhua"):
            tien_tho(k, ["#a8452c", "#b04e30", "#b04e30", "#d9d3c4", "#d9d3c4", "#b04e30", "#b04e30", "#d9d3c4", "#d9d3c4", "#cfc9ba", "#d9d3c4"],
                     [(0, .1), (.01, .108), (.07, .112), (.071, .1135), (.1, .1135), (.101, .112), (.25, .112), (.251, .118), (.285, .118), (.295, .108), (.3, 0)], 30)
            k.ong("#d9d3c4", [(-.05, .295, 0), (-.045, .33, 0), (.045, .33, 0), (.05, .295, 0)], .009, 6)
            k.ong("#d9d3c4", [(0, .045, .1), (0, .045, .14)], .013, 7).ong("#a8452c", [(0, .05, .135), (0, .015, .138)], .008, 6)
            k.hop("#a8452c", 0, .066, .135, .012, .025, .02, vat=.003)
        chu(k, "TRÀ ĐÁ", 0, .18, .1135, .034, "#ecdcae", o="goc", chat="son")
    for i, c in enumerate(("#a8301f", "#3f6a94", "#a8301f")):  # lọ kẹo lạc, kẹo dồi, hạt dưa
        with k.tai(-.36 + i * .115, H, .165):
            with k.chat("kinh-trong"):
                tien_tho(k, "#c4d2d2", [(0, .043), (.01, .046), (.1, .046), (.115, .036)], 18)
            with k.chat("son"):
                for q in range(18 if i != 2 else 30):
                    a = q * 2.4
                    r_, y_ = .026 * math.sqrt((q % 6) / 5), .014 + .0045 * q * (18 / (18 if i != 2 else 30))
                    with k.tai(r_ * math.sin(a), y_, r_ * math.cos(a), ry=a, rx=.6 * math.sin(q)):
                        if i == 0:
                            k.hop(tron("#c08a48", "#a86a30", rng.uniform(0, 1)), 0, 0, 0, .034, .007, .017, vat=.001)
                        elif i == 1:
                            k.ong("#dccba6", [(-.017, 0, 0), (.017, 0, 0)], .0055, 6)
                        else:
                            k.cau("#3a2620", 0, 0, 0, .006, .0025, .01, muc=0)
            with k.chat("nhua"):
                k.tien(c, [(.113, .039), (.135, .039), (.138, .035)], 18)
    bien_go(k, "TRÀ ĐÁ", 0, H - .13, .228, .42, .15, "#2f5a44", "#ecdfb4", rx=-.06)
    with k.chat("nhua"):  # xô ngâm ly và thùng đá trên giá dưới
        k.tien(np.array([mau(q) for q in ("#33608a", "#33608a", "#3f709c", "#3f709c")]), [(.14, .1), (.27, .125), (.272, .135), (.285, .135)], 20, tam=(-.2, 0))
    o_che(k, -.02, -.42, 2.3, 1.2, .42, ("#a8463a", "#d8cfb8"))
    with k.chat("be-tong", co=.3):  # đế ô
        k.tien("#8f8a80", [(0, .2), (.07, .19), (.08, .17)], 18, tam=(-.02, -.42))
    for x, z, ry in ((-.62, .42, .2), (.02, .68, -.15), (.6, .5, .5)):
        ghe_dau_nhua(k, x, 0, z, ("#2f5f8e", "#a8382c", "#a8382c")[int(x > -.5) + int(x > .5)], ry=ry)
    ghe_dau_nhua(k, .36, 0, -.52, "#2f5f8e", ry=.3)


@mau_vat("ganh-hang-rong", ao=.4)
def _(k):
    H, r, h = .84, .235, .2
    for s in (-1, 1):
        quang(k, s * .5, 0, r, H, h)
        with k.tai(s * .5, .014, 0):
            thung_tre(k, r, h, .66, 8, 44)
            with k.chat("la-xanh"):
                tien_tho(k, "#4a6a30", [(h - .07, r * .97), (h - .05, 0)], 20)
            if s < 0:  # xoài, chôm chôm, chuối
                xep(k, lambda k, x, y, z, a: xoai(k, x, y, z, a), .33, .3, 4, 4, 1, 0, h - .025)
                xep(k, lambda k, x, y, z, a: xoai(k, x, y, z, a), .2, .2, 3, 3, 1, 0, h + .035)
                nai_chuoi(k, .0, h + .035, -.05, 1.0, .35, 7)
            else:  # thanh long, ổi, măng cụt
                for i in range(6):
                    a = i * TAU / 6
                    thanh_long(k, math.sin(a) * .135, h - .01, math.cos(a) * .135, ry=a + 1.2, rz=1.35)
                for i in range(7):
                    a = i * TAU / 6
                    qua_oi(k, math.sin(a) * .07 * (i < 6), h + .04 + .035 * (i == 6), math.cos(a) * .07 * (i < 6))
                for i in range(6):
                    a = i * TAU / 6 + .5
                    mang_cut(k, math.sin(a) * .165, h + .045, math.cos(a) * .165, a, .3)
    don_ganh(k, H)
    non_la(k, -.12, .145, .24, rx=1.12, ry=.25)
    with k.tai(.16, 0, .22, ry=-.3):  # bó túi giấy và cân đĩa nhỏ
        can_dong_ho(k, 0, 0, 0, .8)


def can_dong_ho(k, x, y, z, s=1.0, ry=0.0):
    """Cân đồng hồ lò xo: thân sơn xanh, mặt số trắng, đĩa cân."""
    with k.tai(x, y, z, s=s, ry=ry):
        with k.chat("son"):
            V = [(sx * w, h_, sz * d) for h_, w, d in ((0, .1, .085), (.02, .1, .085), (.19, .075, .055), (.205, .06, .045)) for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
            k.them(V, [[4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j] for i in range(3) for j in range(4)] + [[12, 13, 14, 15]], "#3f6a80")
            with k.tai(0, .108, .073, rx=-.175):
                with k.tai(rx=math.pi / 2):
                    tien_tho(k, ["#b9bcbc", "#b9bcbc", "#e6e1d2", "#e6e1d2"], [(-.004, .066), (.005, .066), (.0052, .06), (.0052, 0)], 28)
                with k.chi("gan"):
                    for i in range(20):
                        a = i * TAU / 20
                        k.hop("#2c2a2a", math.sin(a) * .052, math.cos(a) * .052, .006, .0014, .009 if i % 5 == 0 else .005, .0006, rz=-a, vat=.0001)
                k.hop("#a8301f", .008, .014, .0068, .003, .055, .001, rz=-.5, vat=.0002)
                k.cau("#2c2a2a", 0, 0, .007, .005, .005, .003, muc=1)
            k.tien("#8d9092", [(.2, .014), (.235, .014)], 10)
        with k.chat("thep"):
            C = mau(INOX)
            tien_tho(k, [C * .6, C * .8, C, C, C * .85, C * .8], [(.232, .0), (.234, .08), (.255, .135), (.257, .132), (.238, .078), (.236, 0)], 30)


@mau_vat("ganh-tau-hu", ao=.4)
def _(k):
    H, r = .92, .215
    for s in (-1, 1):
        quang(k, s * .52, 0, r + .005, H, .3)
    with k.tai(-.52, .014, 0):  # thùng gỗ ghép ủ nồi tàu hũ
        n, h = 18, .3
        with k.chat("go"):
            for i in range(n):
                a = i * TAU / n
                with k.tai(math.sin(a) * r * .93, h / 2, math.cos(a) * r * .93, ry=a, rx=.05):
                    k.hop(tron("#8a6240", "#a87a4a", rng.uniform(0, 1)), 0, 0, 0, TAU * r * .97 / n, h, .018, vat=.002)
            tien_tho(k, "#6f4c30", [(h - .03, r * .96), (h - .025, .15)], 24)
        with k.chat("thep"):
            for y, q in ((.06, .945), (.24, .985)):
                k.vanh("#6f665c", 0, y, 0, r * q, .005, canh=22, ngang=5)
        noi_nhom(k, 0, .1, 0, .165, .24, quai=0, toi=0)
        with k.chat("men"):  # mặt tàu hũ non, đã hớt một góc
            tien_tho(k, "#ece6d6", [(.31, .158), (.314, .12), (.315, 0)], 30)
            for i in range(5):
                with k.tai(.05 + .012 * i, .316 + .003 * i, .05 - .012 * i, rx=.25, ry=.7):
                    k.cau("#f0ebde", 0, 0, 0, .045, .006, .032, muc=1)
        muoi(k, .06, .335, .03, .2, .045, ry=-.6, rz=.35, sau=.22)
        with k.tai(-.06, .3485, -.09, rx=-.5, ry=.3):  # nắp gỗ hé phía sau
            with k.chat("go"):
                tien_tho(k, ["#8a6240", "#9a6e44", "#a87a4a", "#a87a4a"], [(0, .16), (.018, .16), (.02, .157), (.02, 0)], 30)
                tien_tho(k, "#6f4c30", [(0, .16), (0, 0)], 30)
                k.hop("#6f4c30", 0, .034, 0, .16, .025, .022, vat=.004)
    with k.tai(.52, .014, 0):  # tủ gỗ nhỏ: chén bát ở ngăn, ấm nước đường gừng ở trên
        w, d, h = .32, .3, .3
        with k.chat("go"):
            for y in (.01, .15, h):
                k.hop("#8a6240", 0, y, 0, w, .018, d, vat=.003)
            for s in (-1, 1):
                k.hop("#9a6e44", s * (w / 2 - .008), h / 2, 0, .016, h, d - .01, vat=.003)
            k.hop("#7a5538", 0, h / 2, -d / 2 + .012, w - .02, h, .012, vat=.002)
            for s in (-1, 1):  # thành chắn trên mặt tủ
                k.hop("#8a6240", 0, h + .03, s * (d / 2 - .006), w, .045, .012, vat=.003).hop("#8a6240", s * (w / 2 - .006), h + .03, 0, .012, .045, d - .024, vat=.003)
        for i in range(2):
            chong_bat(k, -.07 + .14 * i, .02, .06, 5 + i, .058, .045, buoc_=.32)
            chong_bat(k, -.07 + .14 * i, .16, .06, 6 - i, .058, .045, buoc_=.32)
        am_nhom(k, -.03, h + .01, -.03, .82, ry=.5, c="#b08c52")
        with k.tai(.105, h + .01, .075):  # ống thìa
            with k.chat("nhua"):
                k.tien("#8a3a34", [(0, .03), (.08, .033)], 14)
            with k.chat("thep"):
                for i in range(7):
                    a = i * 2.4
                    k.ong(INOX, [(.012 * math.sin(a), .04, .012 * math.cos(a)), (.024 * math.sin(a), .12 + .006 * (i % 3), .024 * math.cos(a)), (.027 * math.sin(a), .14 + .006 * (i % 3), .027 * math.cos(a))], [.0025, .003, .006], 5, det=.4)
        with k.chat("dat-nung", co=.2):  # củ gừng
            for i, (x, z, q) in enumerate(((-.115, .1, .02), (-.09, .115, .016), (-.07, .1, .017), (-.1, .085, .013))):
                k.cau("#b08a54", x, h + .025, z, q * 1.2, q * .8, q, muc=1)
    don_ganh(k, H, 1.62)
    with k.tai(.02, 0, .26):  # ghế nhựa thấp bày hai chén đã múc
        ghe_dau_nhua(k, 0, 0, 0, "#33608a", .24, .3)
        for i in range(2):
            with k.tai(-.062 + .124 * i, .253, .02 * (-1) ** i):
                bat_su(k, 0, 0, 0, .056, .042, nuoc="#a86a28", day_=.75)
                with k.chat("men"):
                    for q in range(4):
                        a = q * 1.7
                        k.cau("#ece6d6", .018 * math.sin(a), .034, .018 * math.cos(a), .021, .0055, .015, muc=1, xoay_=(0, a, 0))
                    with k.chi("gan"):
                        for q in range(5):
                            k.hop("#c9a04e", .025 * math.sin(q * 2.4), .0395, .02 * math.cos(q * 2.4), .012, .0015, .002, ry=q, vat=.0003)
    non_la(k, .22, .15, .3, rx=1.15, ry=.5)


@mau_vat("lo-banh-trang", ao=.5)
def _(k):
    W, D, H, xl = 1.15, .85, .62, -.75
    with k.tai(xl, 0, 0):
        with k.chat("vua-min"):  # lò xây tô đất
            for u, w in ((-W / 2 + .19, .38), (W / 2 - .19, .38)):
                k.hop("#a5876a", u, H / 2, 0, w, H, D, vat=.025, chia=.15)
                k.C[-1] = k.C[-1] * loang(k.V[-1], .2, .14)[:, None]
            k.hop("#a5876a", 0, H - .1, 0, W - .7, .2, D, vat=.01, chia=.15)
            k.hop("#a5876a", 0, .2, -D / 4, W - .7, .4, D / 2, vat=.01)
            k.hop("#97795c", 0, H + .015, 0, W + .04, .05, D + .04, vat=.018, chia=.15)
        with k.chat("gach", co=.7):  # vòm cửa lò xếp gạch
            for i in range(9):
                a = math.pi * i / 8
                k.hop(tron("#9a4a30", "#7a3a28", rng.uniform(0, 1)), -math.cos(a) * .215, .27 + math.sin(a) * .175, D / 2 + .004, .055, .1, .05, rz=math.pi / 2 - a, vat=.005)
            for s in (-1, 1):
                for i in range(4):
                    k.hop(tron("#9a4a30", "#7a3a28", rng.uniform(0, 1)), s * .215, .035 + i * .066, D / 2 + .004, .1, .06, .05, vat=.005)
        with k.chat("son"):
            k.hop("#1c1614", 0, .2, .02, .42, .4, .02, vat=.002)
        with k.o("sang"), k.chat("nhua"):
            for i in range(9):
                k.tien(np.array([mau("#c8481a"), mau("#ee8a2a"), mau("#ffd070")]), [(.05, .035), (.12 + .03 * (i % 3), .024), (.2 + .05 * ((i * 2) % 3), .002)], 7, tam=(-.13 + .033 * i, .1 + .05 * (i % 2)))
        # đống trấu và máng đổ trấu
        with k.chat("hat", co=.3):
            V = [(0, .1, .3)] + [(math.sin(a) * q * (1 + .1 * math.sin(a * 3)), h_, .3 + math.cos(a) * q * 1.15) for q, h_ in ((.08, .085), (.15, .035), (.2, .0)) for a in np.arange(16) * TAU / 16]
            V = [(x, y, z + .05) for x, y, z in V]
            k.them(V, [[0, 1 + i, 1 + (i + 1) % 16] for i in range(16)] + [[1 + 16 * j + i, 17 + 16 * j + i, 17 + 16 * j + (i + 1) % 16, 1 + 16 * j + (i + 1) % 16] for j in range(2) for i in range(16)], "#b89454")
            k.C[-1] = k.C[-1] * loang(k.V[-1], .05, .25)[:, None]
        # nồi hơi căng vải
        y = H + .04
        with k.tai(-.2, y, .02):
            with k.chat("thep"):
                C = mau(NHOM)
                tien_tho(k, [C * .5, C * .8, C, C], [(-.01, .27), (.03, .28), (.1, .283), (.105, .28)], 36)
            with k.chat("vai", co=.3):
                tien_tho(k, ["#cfc7b2", "#d8d1be", "#ddd7c6", "#ddd7c6"], [(.07, .287), (.108, .285), (.112, .272), (.114, 0)], 36)
                k.vanh("#8a7a5a", 0, .082, 0, .288, .005, canh=24, ngang=5)
            with k.chat("men"):  # lớp bột vừa tráng
                tien_tho(k, ["#e9e5da", "#efece3", "#efece3"], [(.1145, .2), (.1165, .19), (.117, 0)], 32)
        with k.tai(.33, y, -.12):  # thau bột gạo và gáo tráng
            with k.chat("thep"):
                C = mau(INOX)
                tien_tho(k, [C * .7, C, C, C * .8], [(0, .11), (.12, .165), (.124, .168), (.123, .16)], 28)
            with k.chat("nuoc"):
                tien_tho(k, "#e6e1d2", [(.095, .152), (.0955, 0)], 28)
            with k.chat("go-tron"):  # gáo dừa
                tien_tho(k, ["#4a3222", "#5a3e2a", "#6a4a32", "#5a3e2a", "#4a3222"], [(.092, 0), (.098, .035), (.135, .05), (.134, .046), (.105, .0)], 16, tam=(-.02, .03))
                k.ong("#8a6240", [(.02, .125, .03), (.13, .17, .05), (.22, .195, .06)], .008, 7)
        with k.tai(.32, y, .27):  # ống tre cuốn vớt bánh, đang vắt một chiếc
            with k.chat("go-tron"):
                k.ong(TRE_SANG, [(-.2, .03, 0), (.2, .03, 0)], .022, 10)
            tam_cong(k, lambda u, v: ((u - .5) * .22 * (1 - .15 * (2 * v - 1) ** 2), .054 - .05 * max(0, abs(2 * v - 1) - .28) ** 1 * 1.4 + .0, (.5 - v) * .16 * (.6 + .4 * abs(2 * v - 1))), 8, 8, "#e6e1d2", "men", .0015)
        with k.tai(-.5, y + .19, -.36, rx=-1.2, ry=.0), k.chat("go-tron", co=.4):  # nắp nón tre dựng sau nồi
            dan_tre(k, [(0, .28), (.03, .24), (.06, .19), (.09, .13), (.11, .07), (.125, .02)], 32, sau=.002)
            k.vanh(TRE, 0, 0, 0, .282, .008, canh=24, ngang=5)

    def phen(x, y, z, ry, rx, w=.72, L=1.7):
        """Phên tre phơi bánh, tâm ở (x, y, z), mặt phơi hướng lên."""
        with k.tai(x, y, z, ry=ry, rx=rx):
            with k.chat("go-tron", co=.6):
                for i in range(17):
                    k.ong(tron(TRE, TRE_SANG, rng.uniform(0, 1)), [(-L / 2 + .02 + i * (L - .04) / 16, .004, -w / 2), (-L / 2 + .02 + i * (L - .04) / 16, .004, w / 2)], .005, 4)
                for i in range(6):
                    k.ong(TRE_SANG, [(-L / 2, -.004, (i / 5 - .5) * w), (L / 2, -.004, (i / 5 - .5) * w)], .0085 if i in (0, 5) else .006, 5)
                with k.chi("gan"):  # nan chéo
                    for i in range(11):
                        x0 = -L / 2 + i * (L - w) / 10
                        for s in (-1, 1):
                            k.ong(TRE, [(x0, .009, -s * w / 2), (x0 + w, .009, s * w / 2)], .003, 3)
            for i in range(6):
                for j in range(2):
                    banh(-L / 2 + .15 + i * .28 + rng.uniform(-.01, .01), .013, (j - .5) * .33 + rng.uniform(-.012, .012))

    def banh(x, y, z, r=.13):
        n, pha = 22, rng.uniform(0, 6)
        V = [(x, y + .004, z)] + [(x + math.sin(a) * r * q, y + (.002 + .004 * math.sin(a * 3 + pha) + .003 * math.sin(a * 5 + pha)) * q ** 2 + .003, z + math.cos(a) * r * q) for q in (.5, .92, 1) for a in np.arange(n) * TAU / n]
        F = [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)] + [[1 + n * j + i, 1 + n * (j + 1) + i, 1 + n * (j + 1) + (i + 1) % n, 1 + n * j + (i + 1) % n] for j in range(2) for i in range(n)]
        C = np.array([mau("#ddd5c0")] + [mau("#e2dbc8")] * n + [mau("#e8e2d2")] * n + [mau("#d8ceb4")] * n) * rng.uniform(.94, 1.04)
        with k.chat("men"):
            k.them(V, F, C).them(np.array(V) - (0, .0015, 0), [f[::-1] for f in F], C * .85)

    phen(1.0, .74, -.22, -.12, .42)
    phen(1.08, .74, .52, -.12, .42)
    with k.chat("go-tron"):  # giá đỡ hai phên
        with k.tai(1.04, 0, .15, ry=-.12):
            for s in (-1, 1):
                for z0 in (-.37, .37):
                    k.ong(TRE, [(s * .62, 0, z0 - .27), (s * .62, .9, z0 - .27)], .018, 7).ong(TRE, [(s * .62, 0, z0 + .27), (s * .62, .62, z0 + .27)], .018, 7)
                    k.ong(TRE, [(s * .62, .87, z0 - .31), (s * .62, .59, z0 + .31)], .014, 7)
                k.ong(TRE, [(s * .62, .2, -.64), (s * .62, .2, .64)], .012, 6)
    with k.tai(-.02, 0, .58):  # chồng bánh khô trong rổ
        thung_tre(k, .17, .09, .78, 5, 32)
        with k.chat("men"):
            P = []
            for i in range(9):
                P += [(.07 + i * .008, .135 + .004 * (i % 2)), (.075 + i * .008, .138 + .004 * (i % 2))]
            tien_tho(k, ["#c9bfa6" if i % 2 == 0 else "#e6dfcc" for i in range(18)] + ["#e6dfcc"], P + [(P[-1][0], 0)], 26)
            for i in range(4):
                k.hop("#e0d8c2", 0, .09, 0, .001, .001, .001) if False else None


@mau_vat("quay-trai-cay", ao=.4)
def _(k):
    W = 1.95
    Z, Y = (.42, .02, -.38), (.34, .62, .9)
    with k.chat("go"):  # giàn gỗ ba bậc
        for z, y in zip(Z, Y):
            for s in (-1, 0, 1):
                k.hop("#7a5538", s * (W / 2 - .03), y / 2, z + .17, .045, y - .02, .04, vat=.003).hop("#7a5538", s * (W / 2 - .03), (y + .05) / 2, z - .19, .045, y + .05, .04, vat=.003)
        for s in (-1, 1):
            k.hop("#6f4c30", s * (W / 2 - .03), .1, 0, .03, .05, 1.1, vat=.003)
    ngan = [((0, .62), (1, .62), (2, .62)), ((3, 1.0), (4, .88)), ((5, .7), (6, .62), (7, .54))]
    ten = ("CHÔM CHÔM", "MĂNG CỤT", "XOÀI CÁT", "THANH LONG", "SẦU RIÊNG", "CHUỐI", "DƯA HẤU", "DỨA")
    lot = ("#4a6a30", "#4a6a30", "#c9b88a", "#c9b88a", "#8f7a4a", "#c9b88a", "#8f7a4a", "#8f7a4a")

    def bay(i, w):
        """Trái cây trong ngăn rộng w, sâu .34, đáy ở y = 0."""
        if i == 0:
            xep(k, chom_chom, w - .06, .3, 10, 5, 2, .034, .028, .1)
        elif i == 1:
            xep(k, lambda k, x, y, z, a: mang_cut(k, x, y, z, a, rng.uniform(-.2, .7)), w - .06, .31, 8, 5, 2, .046, .034, .08)
        elif i == 2:
            xep(k, lambda k, x, y, z, a: xoai(k, x, y, z, a * .1 + 1.2, n=9), w - .08, .29, 6, 3, 2, .055, .045, .08)
        elif i == 3:
            xep(k, lambda k, x, y, z, a: thanh_long(k, x, y, z, ry=-1.4 + .1 * a, rz=1.45), w - .1, .28, 7, 2, 2, .07, .05, .06)
        elif i == 4:
            for x, y, z, a in ((-.27, .09, .0, .4), (-.05, .09, .03, 1.7), (.2, .09, .0, 2.6), (-.14, .235, -.03, .9)):
                sau_rieng(k, x, y, z, a, rx=1.25, s=1.0)
            with k.tai(.32, .1, .07, rx=.9, ry=.3):  # nửa quả khui thấy múi vàng
                with k.chat("men"):
                    k.cau("#ddd0a6", 0, 0, 0, .062, .028, .085, muc=1)
                    for t in (-1, 1):
                        k.cau("#d3a93e", t * .023, .018, .0, .021, .02, .05, muc=1)
        elif i == 5:
            for x, z, a in ((-.21, -.05, .15), (.0, -.05, -.1), (.21, -.05, .1), (-.1, .06, 0), (.12, .06, .1)):
                nai_chuoi(k, x, .02 + .05 * (z > 0), z - .06, 1.12, a, 7, .95)
        elif i == 6:
            for x, y, z in ((-.17, .11, -.04), (.08, .11, -.05), (-.04, .285, -.06)):
                dua_hau(k, x, y, z, .112, ry=x * 5 + .4, rz=1.3)
            nua_dua_hau(k, .2, .11, .08, .105, 1.0, .25)
        else:
            for j in range(9):
                dua_qua(k, -.2 + .1 * (j % 5) + .05 * (j // 5), .055 + .09 * (j // 5), .12 - .04 * (j // 5), rx=-1.25, rz=.06 * math.sin(j * 2), s=1.0)
    for (z, y, hang) in zip(Z, Y, ngan):
        x = -W / 2
        with k.tai(0, y, z, rx=.24):
            with k.chat("go"):
                k.hop("#8a6240", 0, -.01, 0, W, .02, .4, vat=.003)
                k.hop("#a07448", 0, .025, .2, W, .075, .018, vat=.003).hop("#8a6240", 0, .04, -.2, W, .11, .018, vat=.003)
                k.hop("#8a6240", -W / 2, .03, 0, .018, .085, .4, vat=.003)
            for i, w in hang:
                with k.chat("go"):
                    k.hop("#8a6240", x + w * 1.0, .03, 0, .016, .085, .4, vat=.003)
                with k.tai(x + w / 2, 0, 0):
                    with k.chat("vai"):
                        k.hop(lot[i], 0, .006, 0, w - .03, .012, .36, vat=.002)
                    bay(i, w)
                    with k.tai(.0, .035, .213):  # bảng tên bìa cứng
                        with k.chat("vai"):
                            k.hop("#ddd5bc", 0, 0, 0, .3, .08, .004, vat=.001)
                        chu(k, ten[i], 0, 0, .0024, .034, "#8a241c", .27, o="goc", chat="son")
                x += w
    with k.tai(1.22, 0, .3):  # cân đồng hồ đặt trên ghế nhựa
        ghe_dau_nhua(k, 0, 0, 0, "#33608a", .3, .29, ry=.1)
        can_dong_ho(k, 0, .3, 0, 1.0, -.1)
        for i in range(4):
            xoai(k, -.045 + .03 * i, .57, .03 * (-1) ** i, 1.2 + i)


chay("dl-hang-quan", goc_nhon=55)
