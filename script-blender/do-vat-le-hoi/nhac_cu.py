"""Bộ nhạc cụ dân tộc: đàn bầu, tranh, nguyệt, tỳ bà, nhị, sáo tiêu, khèn H'Mông, T'rưng, cồng chiêng, trống cơm, trống chầu, chiêng, phách sênh, guitar phím lõm.

Chạy: python script-blender/do-vat-le-hoi/nhac_cu.py [tên mẫu ...]
"""
from chung import *

TRAC, TRAC_SANG, MUN = "#4a2418", "#6f3a24", "#241814"
NGO_DONG, NGO_DONG2 = "#c9a672", "#b48d58"
KHAM, NGA, DAY_THEP = "#cfd6cc", "#ddd2b8", "#c9cbca"
THEP_VANG, SON_THAM = "#c8962f", "#7a1a16"
DONG_THAU, DONG_SAM = "#c09048", "#7a5a30"


# ===== ĐỒ NGHỀ =====
def luoi(m, n, kin=False):
    """Mặt của lưới m x n ô xếp theo hàng; pháp tuyến là chiều cột x chiều hàng."""
    b = n if kin else n + 1
    return [[i * b + j, i * b + (j + 1) % b, (i + 1) * b + (j + 1) % b, (i + 1) * b + j] for i in range(m) for j in range(n)]


def day_dan(k, P, r=.0006, c=DAY_THEP):
    """Dây đàn căng qua các điểm P."""
    with k.chat("thep"), k.chi("gan"):
        k.ong(c, P, r, 4)


def khoi_vien(k, P, lop, c, chat="go-tron", yc=None, sau=None, co=1.0, c_truoc=None, chat_truoc=None):
    """Khối dẹt theo đường viền P (ngược chiều kim đồng hồ nhìn từ trước), xếp lớp dọc z.

    lop: [(z, tỉ lệ co)] từ lưng ra mặt. sau: hàm y -> hệ số nhân bề dày. c_truoc: màu mặt trước."""
    from mathutils.geometry import tessellate_polygon
    P = np.asarray(P, float)
    if np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]) < 0:
        P = P[::-1]
    yc = (P[:, 1].min() + P[:, 1].max()) / 2 if yc is None else yc
    n, D = len(P), np.array([sau(y) if sau else 1 for y in P[:, 1]])
    V = np.concatenate([np.c_[P[:, 0] * s, yc + (P[:, 1] - yc) * s, z * D] for z, s in lop])
    cv = float(np.linalg.norm(np.diff(np.r_[P, P[:1]], axis=0), axis=1).sum())
    u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    with k.chat(chat, co=co):
        k.them(V, luoi(len(lop) - 1, n, True), c, uv=np.stack([np.tile(u, len(lop)), np.repeat([z for z, _ in lop], n)], 1), vong=cv)
    T = [list(t) for t in tessellate_polygon([[Vector((*p, 0)) for p in P]])]
    T = [t if np.cross(np.append(P[t[1]] - P[t[0]], 0), np.append(P[t[2]] - P[t[0]], 0))[2] > 0 else t[::-1] for t in T]
    with k.chat(chat, co=co):
        k.them(V[:n], [t[::-1] for t in T], c)
    with k.chat(chat_truoc or chat, co=co, huong="y"):
        k.them(V[-n:], T, c_truoc or c)


def doi_xung(H, dot=3):
    """Đường viền đối xứng qua x = 0 từ các cặp (y, nửa bề ngang) đi từ dưới lên."""
    H = noi_suy(H, dot)
    H[:, 1] = np.maximum(H[:, 1], 0)
    phai = [(w, y) for y, w in H]
    return phai + [(-x, y) for x, y in phai[::-1] if x > 1e-4]


def day_hoa(k, L, h, c, n=5, f=lambda x, y: (x, y, 0), chat="son", nu=None, day=.05):
    """Dải hoa dây dẹt dài L, cao h, căn giữa tại gốc: thân lượn, hoa năm cánh xen lá. f(x, y) đặt lên mặt cong. Dùng cho khảm trai và thếp vàng."""
    V, F, M = [], [], []

    def hinh(P, cc):  # đa giác lồi quạt từ đỉnh đầu
        o = len(V)
        V.extend(f(*p) for p in P)
        F.extend([o, o + i, o + i + 1] for i in range(1, len(P) - 1))
        M.extend([mau(cc)] * len(P))
    b = L / n
    y_ = lambda x: h * .2 * math.sin((x / b) * math.pi)
    X = np.linspace(-L / 2 + b * .15, L / 2 - b * .15, n * 6 + 1)
    for a, q in zip(X, X[1:]):
        w = h * day / 2
        hinh([(a, y_(a) - w), (q, y_(q) - w), (q, y_(q) + w), (a, y_(a) + w)], c)

    def la_(x, y, g, d, w):
        e, r = (math.cos(g), math.sin(g)), (-math.sin(g), math.cos(g))
        hinh([(x + e[0] * d * t + r[0] * w * s, y + e[1] * d * t + r[1] * w * s) for t, s in ((0, 0), (.35, -.5), (.75, -.35), (1, 0), (.75, .35), (.35, .5))], c)
    for i in range(n):
        x = -L / 2 + b * (i + .5)
        s = math.copysign(1, y_(x) or 1)
        r = h * .3
        cy = y_(x) + s * h * .06
        for j in range(5):
            la_(x, cy, j * TAU / 5 + math.pi / 2, r, r * .72)
        hinh([(x + r * .24 * math.cos(q), cy + r * .24 * math.sin(q)) for q in np.arange(6) * TAU / 6], nu or mau(c) * .5)
        for t, g in ((-.36, 2.2 * s), (.36, .95 * s), (-.3, -2.5 * s), (.3, -.65 * s)):
            la_(x + b * t, y_(x + b * t), g, h * .3, h * .15)
    with k.chat(chat), k.chi("gan"):
        k.them(V, F, np.array(M))


def cuon(k, c, x, y, z, r, s=1, day=.01, vong=1.4, a0=0.0, det=1.0):
    """Vân mây cuộn xoắn ốc trong mặt xy; đuôi ở góc a0, s: chiều cuộn."""
    a = np.linspace(0, vong * TAU, int(vong * 11) + 1)
    k.ong(c, [(x + r * (1 - .72 * q / a[-1]) * math.cos(a0 + s * q), y + r * (1 - .72 * q / a[-1]) * math.sin(a0 + s * q), z) for q in a], np.linspace(day, day * .55, len(a)), 5, det=det)


def gia_dung(k, ngh, yb, a, hp, d, hn, dn, c=GO_SAM, wn=.03):
    """Giá gỗ ba chân cho đàn cần dài dựng nghiêng `ngh`: hai chấu đỡ thùng ở (±a, hp), chạc giữ cần ở cao hn. d, dn: bề dày thùng và cần. yb: đáy đàn cách đất."""
    R = xoay(-ngh)
    W = lambda x, y, z: R @ np.array([x, y, z]) + (0, yb, 0)
    with k.chat("go-tron"):
        for s in (-1, 1):
            tren, duoi = W(s * (wn + .012), hn, -dn - .014), W(s * a, hp, -d / 2 - .02)
            goc = duoi + (duoi - tren) * duoi[1] / (tren[1] - duoi[1]) * .985
            k.ong(c, [goc, duoi, tren], [.014, .013, .011], 8)
            k.ong(c, [W(s * a, hp, -d / 2 - .02), W(s * a, hp, d / 2 + .012), W(s * a, hp + .03, d / 2 + .024)], [.011, .011, .008], 8)
            k.ong(c, [tren - R @ (0, .01, 0), W(s * (wn + .012), hn + .004, dn * .6 + .006)], [.009, .007], 7)
        sau_ = W(0, hn * .93, -dn - .02)
        k.ong(c, [sau_, (0, .012, sau_[2] - hn * .42)], [.011, .014], 8)
        k.ong(c, [W(-wn - .02, hn - .01, -dn - .014), W(wn + .02, hn - .01, -dn - .014)], .009, 7)
        q = W(0, hp * .55 + .005, -d / 2 - .024)
        k.ong(c, [q - (a * 1.03, 0, 0), q + (a * 1.03, 0, 0)], .009, 7)
    with k.chat("vai"):  # nỉ lót chấu
        for s in (-1, 1):
            k.ong("#5a2a2a", [W(s * a, hp, -d / 2 + .004), W(s * a, hp, d / 2 - .004)], .0125, 8)


def chan_cheo(k, x, cao, rong, c=GO_SAM):
    """Một chân ghế xếp hình chữ X trong mặt yz, thanh đỡ ngang lót nỉ, mặt đỡ ở độ cao `cao`."""
    with k.tai(x):
        L = math.hypot(cao - .02, rong * .92)
        g = math.atan2(rong * .92, cao - .02)
        with k.chat("go-tron"):
            for s in (-1, 1):
                k.hop(c, s * .011, cao / 2 - .008, 0, .02, L, .034, rx=s * g, vat=.004)
                k.hop(c, 0, cao - .02, s * rong * .46, .05, .03, .034, vat=.005)
            k.ong("#a8823c", [(-.024, cao / 2 - .008, 0), (.024, cao / 2 - .008, 0)], .007, 8)
        with k.chat("vai"):
            k.hop("#6a2a28", 0, cao - .004, 0, .036, .008, rong, vat=.002)


def ke_dan(k, x0, x1, cao, rong, c=GO_SAM):
    """Kê đàn nằm: hai chân chữ X nối bằng thanh giằng."""
    chan_cheo(k, x0, cao, rong, c), chan_cheo(k, x1, cao, rong, c)
    with k.chat("go-tron"):
        k.ong(c, [(x0, cao / 2 - .008, 0), (x1, cao / 2 - .008, 0)], .0095, 8)


def thung_nam(k, L, w, h, v, c_thanh=TRAC, c_mat=NGO_DONG, m=16, n=10):
    """Thùng đàn nằm dọc x: w(x) bề ngang, h(x) chiều cao thành, v: độ vồng mặt. Trả về hàm (x, t) -> điểm trên mặt đàn, t từ -1 (sau) tới 1 (trước)."""
    mat_ = lambda x, t: np.array([x, h(x) + v * (1 - t * t), t * w(x) / 2])
    X, T = np.linspace(-L / 2, L / 2, m + 1), np.linspace(-1, 1, n + 1)
    with k.chat("go-tron", huong="x"):
        for s in (-1, 1):  # thành trước, thành sau
            V = [p for x in X for p in ((x, 0, s * w(x) / 2 * .97), (x, h(x), s * w(x) / 2))]
            k.them(V, luoi(m, 1) if s < 0 else [f[::-1] for f in luoi(m, 1)], c_thanh)
            V = [mat_(s * L / 2, t) for t in T] + [(s * L / 2, 0, t * w(s * L / 2) / 2 * .97) for t in T]
            F = luoi(1, n)
            k.them(V, F if s > 0 else [f[::-1] for f in F], c_thanh)
            k.hop(mau(c_thanh) * .8, 0, .004, s * (w(0) / 2 * .97 - .006), L * .99, .012, .014, vat=.003)
        k.hop(mau(c_thanh) * .6, 0, .006, 0, L * .98, .006, min(w(-L / 2), w(L / 2)) * .8, vat=.001)
    with k.chat("go", co=.5, huong="x"):
        V = np.array([mat_(x, t) for x in X for t in T])
        k.them(V, luoi(m, n), c_mat)
        k.C[-1] = k.C[-1] * (1 + .06 * np.sin(V[:, 2:] * 260))
    with k.chat("go-tron"):  # nẹp viền mặt đàn
        for s in (-1, 1):
            k.ong(MUN, [mat_(x, s * .985) for x in X[::2]], .0035, 6)
            k.ong(MUN, [mat_(s * L / 2 * .997, t) for t in T], .0035, 6)
    return mat_


# ===== ĐÀN DÂY =====
@mau_vat("dan-bau", ao=.3)
def _(k):
    H, L = .5, 1.14
    ke_dan(k, -.36, .36, H, .17)
    with k.tai(0, H, 0):
        mat_ = thung_nam(k, L, lambda x: .108 + .018 * x, lambda x: .074 + .012 * x, .012, n=6)
        day_hoa(k, .74, .044, KHAM, 7, lambda x, y: (x, .04 + y, .0545 + .008 * x))
        for s in (-1, 1):  # khảm hai đầu mặt đàn
            day_hoa(k, .09, .06, KHAM, 1, lambda x, y: mat_(s * .5 + x, -y / .06) + (0, .0008, 0))
        # cần (vòi) sừng cong, bầu gỗ tiện lồng qua cần
        P = noi_suy([(.462, .07, 0), (.462, .16, 0), (.468, .27, 0), (.487, .38, 0), (.522, .475, 0), (.575, .54, 0), (.625, .555, 0), (.645, .535, 0)], 4)
        with k.chat("men"):
            k.ong(MUN, P, np.linspace(.0085, .0032, len(P)), 9)
        with k.chat("go-tron"):
            k.tien(TRAC, [(.083, .02), (.09, .021), (.1, .013), (.106, .011)], 14, tam=(.462, 0))
            tien_tho(k, [TRAC, TRAC_SANG, "#8a4c2c", "#9a5a34", "#8a4c2c", TRAC_SANG, TRAC, THEP_VANG, TRAC], [(.118, .031), (.121, .036), (.137, .043), (.157, .0425), (.177, .031), (.19, .02), (.2, .0155), (.203, .0165), (.212, .011)], 22, tam=(.4645, 0))
            tien_tho(k, MUN, [(.165, .0), (.119, .031)][::-1], 22, tam=(.4645, 0))
        # dây duy nhất: từ cần qua ngựa tới trục lên dây sau đầu đàn
        x1 = -.455
        y1 = float(mat_(x1, 0)[1])
        with k.chat("go-tron"):
            k.hop(MUN, x1, y1 + .004, 0, .012, .012, .05, vat=.003)
            k.ong(TRAC_SANG, [(-.52, .045, -.045), (-.52, .045, -.066), (-.52, .045, -.105)], [.007, .008, .0125], 9)
        with k.chat("men"):
            k.hop(NGA, x1, y1 + .012, 0, .004, .006, .035, vat=.001)
        day_dan(k, [(.463, .185, 0), (x1, y1 + .015, 0), (-.5, y1 - .002, 0)], .0009)
        with k.chat("go-tron"):  # que gảy
            k.ong("#b89a58", [(-.17, float(mat_(-.17, .55)[1]) + .003, .03), (-.05, float(mat_(-.05, .62)[1]) + .003, .036)], [.0024, .0036], 6)


@mau_vat("dan-tranh", ao=.3)
def _(k):
    H, L = .48, 1.08
    ke_dan(k, -.34, .34, H, .24)
    with k.tai(0, H, 0):
        w = lambda x: .19 - .055 * x / (L / 2) * .8
        mat_ = thung_nam(k, L, w, lambda x: .058, .026)
        day_hoa(k, .92, .038, KHAM, 9, lambda x, y: (x, .031 + y, w(x) / 2 + .0008))
        N = 16
        t_ = lambda i: -.84 + 1.68 * i / (N - 1)
        # cầu đàn: nẹp gỗ cong có bịt đồng, dây luồn qua lỗ
        xc = -.415
        with k.chat("go-tron"):
            for x, r, c in ((xc, .009, TRAC), (xc - .014, .006, MUN)):
                k.ong(c, [mat_(x, t) + (0, .003, 0) for t in np.linspace(-.97, .97, 13)], r, 8)
        with k.chat("dong"):
            k.ong(DONG_THAU, [mat_(xc, t) + (0, .012, 0) for t in np.linspace(-.95, .95, 13)], .0022, 5)
        for s in (-1, 1):  # khảm hai đầu
            day_hoa(k, w(s * .48) * .8, .05, KHAM, 2, lambda x, y: mat_(s * .49 + y * .9, -x / w(s * .48) * 2) + (0, .001, 0))
        for i in range(N):
            t = t_(i)
            xn, xt = -.13 + .4 * ((i + .5) / N) ** .9, .30 + .125 * (1 - i / (N - 1))
            a, b, c = mat_(xc, t) + (0, .0135, 0), mat_(xn, t), mat_(xt, t)
            with k.tai(*b), k.chat("go-tron"):  # con nhạn hình chữ A
                k.them([(-.0035, 0, -.011), (.0035, 0, -.011), (.0035, 0, .011), (-.0035, 0, .011), (-.0012, .026, -.002), (.0012, .026, -.002), (.0012, .026, .002), (-.0012, .026, .002)],
                       [[3, 2, 6, 7], [2, 1, 5, 6], [1, 0, 4, 5], [0, 3, 7, 4], [7, 6, 5, 4]], "#8a5030")
                with k.chat("men"), k.chi("gan"):
                    k.hop(NGA, 0, .027, 0, .003, .003, .005, vat=.0005)
            with k.chat("go-tron"):  # trục lên dây
                k.ong(TRAC_SANG, [c - (0, .004, 0), c + (0, .02, 0), c + (0, .034, 0), c + (.0, .05, 0)], [.0035, .0042, .0062, .0048], 7)
            day_dan(k, [a - (.014, .008, 0), a, b + (0, .0288, 0), c + (-.004, .009, 0)], .0006 + .0003 * (i > 9), DAY_THEP if i < 11 else "#c9a560")
        with k.chat("men"):  # móng gảy đồi mồi đặt cạnh cầu
            for i in range(3):
                q = mat_(-.27 + .028 * i, .3 + .1 * i)
                k.cau("#8a5a2c", *(q + (0, .002, 0)), .009, .002, .005, muc=1)


def truc_dan(k, y, z, s, L=.085, c=TRAC, x0=.0, r=.0062):
    """Trục lên dây cắm ngang hộc đầu đàn, tay xoay ở phía s, núm bịt ngà."""
    with k.chat("go-tron"):
        k.ong(c, [(x0 - s * .018, y, z), (x0 + s * .022, y, z), (x0 + s * .036, y, z), (x0 + s * (L * .8), y, z), (x0 + s * L, y, z)], [r * .6, r * .75, r * 1.0, r * 1.75, r * 1.3], 8, det=.8)
    with k.chat("men"):
        k.cau(NGA, x0 + s * (L + .002), y, z, .0045, muc=1)


@mau_vat("dan-nguyet", ao=.3)
def _(k):
    ngh, yb, R, d = .17, .15, .178, .06
    a = .1
    gia_dung(k, ngh, yb, a, R - math.sqrt(R * R - a * a) - .012, d, .5, .022)
    with k.tai(0, yb, 0, rx=-ngh):
        P = tron_phang(R, 44, 0, R)
        khoi_vien(k, P, [(-.03, .955), (-.027, .985), (-.02, 1), (.02, 1), (.026, .992), (.028, .98)], TRAC_SANG, c_truoc=NGO_DONG, chat_truoc="go", co=.8)
        with k.tai(0, R, 0, rx=math.pi / 2), k.chat("go-tron"):
            k.vanh(MUN, 0, .0275, 0, R * .976, .0028, canh=26, ngang=5)
        # khảm hoa văn quanh thành
        day_hoa(k, TAU * R * .8, .032, KHAM, 11, lambda x, y: ((R + .0012) * math.sin(x / R), R - (R + .0012) * math.cos(x / R), -y), nu=KHAM)
        # cần đàn, hộc trục, đầu lá đề ngả sau
        with k.chat("go-tron"):
            k.hop(TRAC, 0, .575, .012, .028, .5, .026, vat=.006)
            k.hop(MUN, 0, .54, .0265, .029, .43, .005, vat=.0015)
        with k.tai(0, .815, .012, rx=-.22):
            with k.chat("go-tron"):
                for s in (-1, 1):
                    k.hop(TRAC, s * .0125, .075, 0, .009, .16, .028, vat=.003)
                k.hop(MUN, 0, .075, -.008, .018, .15, .01, vat=.001).hop(TRAC, 0, .002, .0, .03, .02, .029, vat=.004)
                H_ = [(0, .014), (.02, .02), (.045, .034), (.075, .036), (.1, .022), (.122, .004), (.126, 0)]
                with k.tai(0, .148, 0):
                    khoi_vien(k, doi_xung(H_, 3), [(-.012, .92), (-.006, 1), (.006, 1), (.011, .92)], TRAC)
                    with k.tai(0, .062, .0118):
                        day_hoa(k, .05, .05, KHAM, 1)
            for i in range(4):
                truc_dan(k, .03 + i * .032, .001, (-1, 1)[i % 2], .082, x0=.004 * (-1, 1)[i % 2])
        with k.chat("men"):
            k.hop(NGA, 0, .81, .031, .026, .005, .012, vat=.0015)
        # tám phím tre cao, thấp dần về phía thùng
        for i, y in enumerate((.755, .708, .662, .622, .55, .49, .436, .392, .318, .285)):
            cao, z0 = .0255 - .0008 * i, .0285
            with k.chat("go-tron"):
                k.hop("#c4a468", 0, y, z0 + cao / 2, .027 + .001 * i, .0075, cao, vat=.0015)
                k.hop("#8a6a38", 0, y, z0 + .0015, .03 + .001 * i, .011, .004, vat=.001)
        # ngựa mắc dây trên mặt đàn
        with k.chat("go-tron"):
            k.hop(TRAC, 0, .078, .036, .075, .014, .016, vat=.004)
            for s in (-1, 1):
                with k.tai(s * .046, .078, .0285):
                    cuon(k, TRAC, 0, 0, .003, .011, -s, .004, 1.2, a0=math.pi / 2 * (1 + s))
        for s in (-1, 1):
            day_dan(k, [(s * .0085, .081, .045), (s * .0085, .3, .0512), (s * .007, .81, .0385), (s * .004, .85, .012)], .00095, "#d9d3c0")


@mau_vat("dan-ty-ba", ao=.3)
def _(k):
    ngh, yb = .17, .15
    a, hv = .095, [(0, 0), (.006, .06), (.025, .105), (.07, .142), (.13, .154), (.2, .145), (.29, .117), (.38, .083), (.47, .054), (.55, .036), (.63, .028), (.7, .024)]
    H_ = noi_suy(hv, 4)
    gia_dung(k, ngh, yb, a, float(np.interp(a, H_[:14, 1], H_[:14, 0])) - .012, .058, .55, .034, wn=.034)
    with k.tai(0, yb, 0, rx=-ngh):
        P = doi_xung(hv, 4)
        khoi_vien(k, P, [(-.05, .55), (-.046, .74), (-.034, .9), (-.016, .98), (0, 1), (.014, 1), (.0175, .985)], TRAC, yc=.16, sau=lambda y: 1 - .35 * float(np.clip((y - .3) / .35, 0, 1)) if y > .3 else 1.0, c_truoc=TRAC)
        # mặt đàn gỗ ngô đồng ghép lên phần bầu
        Q = [(x * .965, .16 + (y - .16) * .975) for x, y in doi_xung([q for q in hv if q[0] < .5], 4)]
        zf = lambda y: .0175 * (1 - .35 * float(np.clip((y - .3) / .35, 0, 1)))
        khoi_vien(k, Q, [(.0, .99), (.0185, 1), (.0195, .995)], NGO_DONG, chat="go", yc=.16, co=.6, sau=lambda y: zf(y) / .0175)
        for s in (-1, 1):  # hai lỗ âm hình trăng khuyết
            mieng(k, [(s * (.07 + .016 * math.cos(b)), .27 + .026 * math.sin(b)) for b in np.linspace(-1.3, 1.3, 8)] + [(s * (.066 + .013 * math.cos(b)), .27 + .026 * math.sin(b)) for b in np.linspace(1.3, -1.3, 8)], .0196, .0006, "#1c1210")
        with k.tai(0, .62, 0):  # đầu đàn bẻ ngược, bốn trục, ngọn hình cuốn thư
            with k.tai(0, .08, .004, rx=-.3):
                with k.chat("go-tron"):
                    for s in (-1, 1):
                        k.hop(TRAC, s * .016, .07, -.004, .01, .16, .03, vat=.003)
                    k.hop(MUN, 0, .07, -.014, .024, .15, .008, vat=.001)
                    khoi_vien(k, [(x, y + .14) for x, y in doi_xung([(0, .02), (.02, .024), (.045, .04), (.07, .046), (.095, .034), (.118, .01), (.122, 0)], 3)], [(-.016, .9), (-.01, 1), (.006, 1), (.012, .92)], TRAC)
                    with k.tai(0, .205, .0128):
                        day_hoa(k, .06, .06, KHAM, 1)
                    for i in range(4):
                        truc_dan(k, .03 + i * .032, -.003, (-1, 1)[i % 2], .095, x0=.004 * (-1, 1)[i % 2], r=.007)
        with k.chat("men"):
            k.hop(NGA, 0, .7, .021, .044, .007, .016, vat=.002)
            for i, y in enumerate((.655, .61, .568, .53)):  # bốn tượng trên cần
                w = .026 + .005 * i
                V = [(sx * w * (1 if t else .8), y + sy * (.017 if not t else .006), zf(y) - .002 + t * .017) for t in (0, 1) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
                k.them(V, [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 6, 7]], NGA)
            for i in range(10):  # phím trên mặt đàn
                y = .495 - .245 * (1 - (1 - i / 9) ** 1.25)
                k.hop("#cdb98c", 0, y, zf(y) + .008, .066 + .0045 * i if i < 8 else .06, .005, .016 - .0006 * i, vat=.0015)
        with k.chat("go-tron"):
            k.hop(TRAC, 0, .072, .028, .098, .018, .018, vat=.005)
            k.hop(NGA, 0, .083, .034, .09, .003, .006, vat=.001)
        for i in range(4):
            s = i - 1.5
            day_dan(k, [(s * .021, .08, .035), (s * .0135, .5, .0325), (s * .01, .7, .031), (s * .006, .74, .008)], .0008, "#d9d3c0")
        day_hoa(k, .2, .03, KHAM, 2, lambda x, y: (x * .55, .035 + y * .7 + x * x * 1.1, .0202))


@mau_vat("dan-nhi", ao=.25)
def _(k):
    with k.chat("go-tron"):  # đế tiện và cọc đỡ sau
        tien_tho(k, [GO_SAM, GO, GO, GO_SAM, GO, GO, GO], [(0, .115), (.008, .12), (.02, .118), (.026, .105), (.034, .1), (.038, .094), (.038, 0)], 32, tam=(0, -.02))
        k.ong(GO_SAM, [(0, .03, -.085), (0, .5, -.052)], [.0085, .0065], 8)
        k.ong(GO_SAM, [(-.026, .5, -.018), (-.024, .5, -.04), (0, .5, -.052), (.024, .5, -.04), (.026, .5, -.018)], .005, 7)
        for s in (-1, 1):
            k.ong(GO_SAM, [(s * .03, .034, .02), (s * .032, .07, .02)], [.007, .006], 7)
    y0 = .095
    with k.tai(0, 0, 0, rx=-.05):
        with k.tai(0, y0, 0, rx=math.pi / 2):  # bát nhị hình hoa muống, bịt da trăn ở mặt trước
            with k.chat("go-tron"):
                tien_tho(k, [TRAC, TRAC, TRAC_SANG, TRAC, TRAC, TRAC, TRAC, MUN, TRAC], [(-.075, .035), (-.072, .039), (-.05, .032), (-.02, .027), (.01, .029), (.04, .034), (.05, .0355), (.052, .037), (.058, .037)], 24)
                tien_tho(k, MUN, [(-.02, .02), (-.06, .028), (-.075, .035)][::-1], 24)
                tien_tho(k, MUN, [(-.02, .02), (-.0199, 0)], 24)
            with k.chat("vay", co=.35):
                tien_tho(k, ["#6a5a3a", "#a39468", "#c2b48a"], [(.05, .0372), (.0595, .0355), (.06, 0)], 24)
        with k.chat("go-tron"):  # cán, đầu cong ngả sau
            P = noi_suy([(0, .055, 0), (0, .2, 0), (0, .5, 0), (0, .72, 0), (0, .8, .002), (0, .85, -.012), (0, .875, -.04), (0, .872, -.07), (0, .855, -.082)], 3)
            k.ong(TRAC, P, np.interp(P[:, 1], [.05, .2, .7, .9], [.0085, .0088, .0095, .0085]), 10)
            k.cau(TRAC_SANG, 0, .848, -.082, .0135, muc=1)
            for i, y in enumerate((.735, .675)):  # hai trục cắm cùng phía
                k.ong(TRAC_SANG, [(-.022, y, 0), (.02, y, 0), (.03, y, 0), (.1, y, 0), (.115, y, 0)], [.004, .005, .0065, .011, .008], 9)
                with k.chat("men"):
                    k.cau(NGA, .117, y, 0, .005, muc=1)
        with k.chat("men"):
            for y in (.77, .62, .15):
                k.vanh(NGA, 0, y, 0, .0092, .002, canh=10, ngang=5)
        zc = .063
        with k.chat("go-tron"):
            k.hop("#b89a58", 0, y0 + .008, zc + .004, .016, .006, .008, vat=.0015)  # ngựa đàn
        for s, yt in ((-1, .735), (1, .675)):
            day_dan(k, [(s * .003, .06, .01), (s * .004, y0 - .03, zc - .001), (s * .004, y0 + .009, zc + .009), (s * .003, .55, .019), (s * .003, yt, .009)], .0008, "#d9d3c0")
        with k.chat("vai"):  # khuyết nhị: dây thắt giữ hai dây vào cán
            for q in range(4):
                k.vanh("#8a2a24", 0, .547 + .003 * q, .0075, .0125, .0016, canh=10, ngang=5)
        # cung vĩ: cần trúc cong, lông đuôi ngựa luồn giữa hai dây
        with k.tai(.03, y0 + .055, .034, rz=.1):
            with k.chat("go-tron"):
                Q = noi_suy([(-.34, .0, 0), (-.3, .035, 0), (-.15, .058, 0), (.05, .062, 0), (.25, .05, 0), (.36, .012, 0), (.43, .0, 0)], 3)
                k.ong("#a8803e", Q, np.linspace(.003, .0048, len(Q)), 7)
                k.ong(TRAC, [(.36, .012, 0), (.38, .008, 0), (.43, 0, 0), (.45, -.003, 0)], [.005, .0075, .0075, .004], 8)
            with k.chat("vai"):
                k.ong("#e2dccb", [(-.34, .0, 0), (.0, -.003, 0), (.365, -.002, 0)], .0035, 6, det=.3)
                k.ong("#8a2a24", [(.45, -.003, 0), (.468, -.012, 0), (.47, -.03, 0)], .0016, 5)
            tua(k, .47, -.03, 0, .09, "#a8302a", .008)


# ===== HƠI =====
def ong_truc(k, a, b, r, lo, c, c2, vong=(), chi_=SON_THAM):
    """Ống sáo dọc từ a tới b. lo: [(t, bán kính lỗ dọc, ngang)] ở mặt trên, vong: vị trí t có quấn chỉ."""
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    L = np.linalg.norm(d)
    T = np.linspace(0, 1, 15)
    with k.tai(*a, rz=math.atan2(d[1], d[0])):
        with k.chat("go-tron", co=1.2):
            k.ong(c, [(t * L, 0, 0) for t in T], r, 9, c2=c2)
            k.C[-1] = k.C[-1] * loang(k.V[-1], .05, .16)[:, None]
        with k.chat("son"):
            for x in (0, L):
                with k.tai(x, 0, 0, rz=math.pi / 2 * (-1 if x else 1)):
                    tien_tho(k, ["#d8c490", "#d8c490", "#2a1c12", "#2a1c12"], [(0, r), (.0006, r * .98), (.0008, r * .72), (.0008, 0)], 14)
            with k.chi("gan"):
                for t, u, v in lo:
                    with k.tai(t * L, 0, 0, rx=.75):
                        B = np.arange(12) * TAU / 12
                        f = lambda q: [(u * q * math.cos(g), math.sqrt(max(0, (r + .0006) ** 2 - (v * q * math.sin(g)) ** 2)), -v * q * math.sin(g)) for g in B]
                        k.them([(0, r + .0008, 0)] + f(1) + f(1.25), [[0, 1 + i, 1 + (i + 1) % 12] for i in range(12)] + [[1 + i, 13 + i, 13 + (i + 1) % 12, 1 + (i + 1) % 12] for i in range(12)], np.array([mau("#1c120c")] * 13 + [mau("#7a5a30")] * 12))
        with k.chat("vai", co=.3):
            for t in vong:
                k.ong(chi_, [(t * L - .006, 0, 0), (t * L - .005, 0, 0), (t * L + .005, 0, 0), (t * L + .006, 0, 0)], [r, r * 1.09, r * 1.09, r], 10)


@mau_vat("sao-truc", ao=.2)
def _(k):
    with k.chat("go-tron"):  # giá: đế, hai má uốn, ba nấc đỡ
        k.hop(GO_SAM, 0, .012, 0, .44, .024, .15, vat=.006)
        k.hop(GO, 0, .027, 0, .41, .008, .125, vat=.003)
        nac = [(.095, .038), (.16, .004), (.225, -.03)]  # (cao, z)
        for s in (-1, 1):
            with k.tai(s * .15, 0, 0, ry=math.pi / 2):  # mặt phẳng má giá là yz
                P = [(-.055, .03), (.055, .03), (.05, .06), (.03, .1), (.012, .16), (.004, .2), (.036, .235), (.04, .262), (.02, .268), (0, .25), (-.03, .2), (-.03, .12), (-.045, .06)]
                mieng(k, P, -.008, .016, GO, "go-tron")
            for y, z in nac:
                k.ong(GO, [(s * .15, y - .012, z - .02), (s * .15, y - .0165, z), (s * .15, y - .014, z + .018), (s * .15, y + .003, z + .025)], [.008, .008, .0075, .005], 7)
        k.ong(GO_SAM, [(-.15, .19, -.004), (.15, .19, -.004)], .006, 7)
    bam = [.39, .46, .53, .62, .69, .76]
    y, z = nac[0]
    with k.tai(0, y, z):  # sáo ngang sáu lỗ, tre già nâu
        ong_truc(k, (-.27, 0, 0), (.27, 0, 0), .0105, [(.14, .006, .0045)] + [(t, .0042, .0042) for t in bam], "#8a5a30", "#a87440", (.05, .2, .32, .84, .95))
    y, z = nac[1]
    with k.tai(0, y, z):  # sáo trúc vàng
        ong_truc(k, (-.245, 0, 0), (.245, 0, 0), .0095, [(.14, .0055, .004)] + [(t, .004, .004) for t in bam], "#c4a052", "#d2b46c", (.05, .22, .86, .95), "#2c3a2c")
    y, z = nac[2]
    with k.tai(0, y, z):  # tiêu to và dài hơn, có đốt
        ong_truc(k, (-.3, 0, 0), (.3, 0, 0), .0145, [(t, .0048, .0048) for t in (.36, .44, .52, .62, .7, .78)], "#a07838", "#bd9650", (.12, .9))
        with k.chat("go-tron"):
            for x in (-.17, -.02, .14):
                k.ong("#7a5a2c", [(x - .004, 0, 0), (x - .001, 0, 0), (x + .001, 0, 0), (x + .004, 0, 0)], [.0145, .0158, .0158, .0145], 9)
        day_vong(k, (.25, -.012, 0), (.25, -.05, .006), .0, .0012, "#a8302a", "vai", 2)
        with k.chat("vai"):
            k.vanh("#a8302a", .25, 0, 0, .0152, .0014, rz=math.pi / 2, canh=10, ngang=5)
        with k.chat("ngoc"):
            k.vanh("#7fa58a", .25, -.056, .006, .009, .0035, rx=math.pi / 2, canh=12, ngang=6)
        tua(k, .25, -.066, .006, .085, "#a8302a", .007)


@mau_vat("khen-mong", ao=.3)
def _(k):
    with k.chat("go-tron"):  # giá: đế gỗ và hai cọc chạc
        k.hop(GO_SAM, .1, .015, 0, .62, .03, .2, vat=.008)
        for x, y in ((-.115, .29), (.33, .338)):
            k.ong(GO_SAM, [(x, .03, 0), (x, y - .06, 0)], [.013, .011], 8)
            k.ong(GO_SAM, [(x, y + .025, -.056), (x, y - .022, -.05), (x, y - .055, 0), (x, y - .022, .05), (x, y + .025, .056)], [.007, .0095, .011, .0095, .007], 8)
    # sáu ống trúc xuyên bầu, uốn cong vút lên ở ngọn
    ong_ = [(.86, .0125, 1), (.76, .012, 1), (.66, .0115, 1), (.56, .0115, 1), (.46, .011, 1), (.3, .0175, .4)]
    for i, (L, r, cg) in enumerate(ong_):
        dy, dz = (.014 if i < 3 else -.014), (-.026, 0, .026)[i % 3]
        T = np.linspace(0, 1, 13)
        P = [(-.16 + L * t * (1 - .04 * t), .325 + dy + .14 * (L * t) ** 2.4 / .86 ** 2.4 * cg, dz * (1 - .25 * t * (i < 5))) for t in T]
        with k.chat("go-tron", co=1.1):
            k.ong(tron("#a8803e", "#c09a50", i / 5), P, [r] * 12 + [r * .92], 8, c2="#8a6230")
            k.C[-1] = k.C[-1] * loang(k.V[-1], .06, .2)[:, None]
            for t in (4, 8):
                k.ong("#7a5628", [P[t], np.array(P[t]) + (np.array(P[t + 1]) - P[t]) * .06], r * 1.12, 8)
        with k.chat("son"):
            e = np.array(P[-1]) - P[-2]
            k.ong("#20140c", [P[-1], np.array(P[-1]) + e * .008], r * .72, 8)
    # bầu gỗ thông: phình như bắp chuối, vuốt dài thành ống thổi
    G = noi_suy([(-.235, .0), (-.232, .02), (-.2, .037), (-.12, .052), (-.03, .054), (.06, .044), (.14, .029), (.24, .0185), (.38, .0135), (.5, .012), (.53, .0115)], 3)
    with k.tai(-.0, .325, 0, rz=.0):
        with k.tai(0, 0, 0, rz=.62), k.chat("go", co=.5, huong="y"):
            V, n = [], 20
            for y, r in G:
                V += [(math.sin(a) * r * .96, y, math.cos(a) * r * (1.12 if y < .1 else 1)) for a in np.arange(n) * TAU / n]
            k.them(V, luoi(len(G) - 1, n, True) + [[(len(G) - 1) * n + j for j in range(n)]], "#8a5a34")
            k.C[-1] = k.C[-1] * loang(k.V[-1], .09, .16)[:, None]
        with k.tai(0, 0, 0, rz=.62):
            for y in (-.185, -.105, .085, .13, .2, .3, .42):  # đai vỏ đào buộc bầu
                r = float(np.interp(y, G[:, 0], G[:, 1]))
                with k.chat("vo-cay" if y > 0 else "dong", co=.4):
                    V = [(math.sin(a) * (r * q + .0014) * .97, y + h_, math.cos(a) * (r * q + .0014) * (1.12 if y < .1 else 1)) for h_, q in ((-.008, float(np.interp(y - .008, G[:, 0], G[:, 1])) / r), (.008, float(np.interp(y + .008, G[:, 0], G[:, 1])) / r)) for a in np.arange(20) * TAU / 20]
                    k.them(V, luoi(1, 20, True), "#6a2f1c" if y > 0 else DONG_THAU)
            with k.chat("dong"):
                k.tien(DONG_THAU, [(.505, .0128), (.53, .0128), (.55, .0105)], 12)
    # dây thổ cẩm và tua
    with k.chat("vai"):
        q = .325 + .41 * math.cos(.62), -.41 * math.sin(.62)
        k.ong("#a8302a", [(q[1], q[0] - .012, .0), (q[1] - .02, q[0] - .1, .02), (q[1] + .02, q[0] - .2, .035), (q[1] + .1, .4, .06), (-.03, .36, .062)], .0035, 5)
    for i, c in enumerate(("#a8302a", "#cf9a2e", "#2f7a5a")):
        tua(k, q[1] - .012 + .012 * i, q[0] - .02, .012, .13 - .01 * i, c, .008)


# ===== GÕ =====
@mau_vat("dan-trung", ao=.35)
def _(k):
    ngh = .42
    H, w0, w1, y0 = 1.25, .5, .98, .42
    R = xoay(-ngh)
    W = lambda x, y, z: R @ np.array([x, y, z]) + (0, y0, .27)
    # khung hình thang ngả sau, chân chống và giằng bằng tre
    nua = lambda y: (w0 + (w1 - w0) * y / .95) / 2 + .06
    dinh = {}
    for s in (-1, 1):
        a, b = W(s * nua(-.1), -.1, 0), W(s * nua(1.02), 1.02, 0)
        chan_ = a + (a - b) * (a[1] - .0) / (b[1] - a[1])
        cay_tre(k, chan_, b, .021, 8)
        c = W(s * nua(.86), .86, 0)
        cay_tre(k, (c[0] * 1.04, 0, c[2] - .42), c + (0, .04, .03), .018, 6)
        buoc(k, c + (0, .015, .01), b - a, .024, 4, .0035)
        dinh[s] = chan_, c
    for y in (-.075, .985):
        a, b = W(-nua(y) - .07, y, 0), W(nua(y) + .07, y, 0)
        cay_tre(k, a, b, .017, 5)
        for s in (-1, 1):
            buoc(k, W(s * nua(y), y, 0), W(0, 1, 0) - W(0, 0, 0), .024, 4, .0035)
    cay_tre(k, (-.52, .2, -.42), (.52, .2, -.42), .014, 6)
    # mười sáu ống treo trên hai dây, dài ở trên ngắn ở dưới, một đầu vát
    N = 16
    with k.chat("go-tron"):
        for s in (-1, 1):
            k.ong(DAY, [W(s * nua(-.075) * .62, -.075, .012)] + [W(s * (.30 + .68 * t) * .52 * .62, .02 + .9 * t, .0) for t in np.linspace(0, 1, 6)] + [W(s * nua(.985) * .6, .985, .012)], .0035, 5)
    for i in range(N):
        t = i / (N - 1)
        L, r, y = .34 + .64 * t, .0165 + .0085 * t, .015 + .92 * t ** .97
        c = tron("#c4a458", "#a8823e", rng.uniform(0, 1))
        with k.tai(*W(0, y, .012), rx=-ngh):
            n, X = 12, np.array([-.5, -.485, -.16, -.15, -.14, .5]) * L
            rr = np.array([.9, 1, 1, 1.07, 1, 1]) * r
            V, C = [], []
            for j, (x, q) in enumerate(zip(X, rr)):
                V += [(x - (.30 * L * max(0, math.sin(b) * .5 + .5) ** .7 if j == 5 else 0), q * math.sin(b), q * math.cos(b)) for b in np.arange(n) * TAU / n]
                C += [mau(c) * (.6 if j == 3 else 1 + .05 * math.sin(b * 3 + i))for b in np.arange(n) * TAU / n]
            V_, C_ = np.array(V), np.array(C)
            with k.chat("go-tron", co=1.2):
                k.them(V_, [f[::-1] for f in luoi(5, n, True)] + [[j for j in range(n)]], C_)
                T_ = V_[-n:] * (1, .84, .84)  # lòng ống nhìn thấy qua đầu vát
                S_ = np.c_[np.full(n, -.1 * L), T_[:, 1:]]
                k.them(np.r_[V_[-n:], T_], [f[::-1] for f in luoi(1, n, True)], mau("#e0cc94"))
                k.them(np.r_[T_, S_], [f[::-1] for f in luoi(1, n, True)], np.r_[np.tile(mau("#b89a5c"), (n, 1)), np.tile(mau("#4a3418"), (n, 1))])
                k.them(S_, [list(range(n))[::-1]], "#4a3418")
            with k.chat("tranh"), k.chi("gan"):
                for s in (-1, 1):
                    k.vanh(DAY, s * (.30 + .68 * t) * .52 * .62, 0, 0, r + .002, .0024, rz=math.pi / 2, canh=10, ngang=4)
    # dải thổ cẩm quấn xà trên và tua
    for x, c in ((-.33, "#8a231c"), (0, "#1f2630"), (.33, "#8a231c")):
        p = W(x, .985, 0)
        with k.chat("vai", co=.3):
            for j, c2 in enumerate((c, KEM, c, VANG, c)):
                k.ong(c2, [p + (-.03 + .012 * j, 0, 0), p + (-.018 + .012 * j, 0, 0)], .0215, 9)
    # đôi dùi gõ gác trên ống
    for s in (-1, 1):
        with k.tai(*W(s * .06, .3 + .05 * s, .042), rx=-ngh, rz=.5 * s):
            with k.chat("go-tron"):
                k.ong("#8a6240", [(-.17, 0, 0), (.13, 0, 0)], .0055, 7)
            with k.chat("vai", co=.3):
                k.ong("#8a231c", [(.125, 0, 0), (.13, 0, 0), (.165, 0, 0), (.17, 0, 0)], [.008, .0125, .0125, .008], 9)


def chieng(k, R, num=0.0, c=DONG_THAU, thanh=.16):
    """Chiêng đồng tâm ở gốc, mặt nhìn +z; num: chiều cao núm giữa (0 là chiêng bằng), thanh: bề sâu thành so với R."""
    c, s = mau(c), mau(DONG_SAM)
    P = [(-R * thanh, R * .93), (-R * thanh * .5, R * .975), (-R * .03, R), (0, R * .985), (R * .012, R * .95), (R * .016, R * .9), (R * .012, R * .84), (R * .014, R * .7), (R * .014, R * .52), (R * .02, R * .46), (R * .012, R * .42), (R * .012, R * .34)]
    M = [s, s, s * 1.1, c * .8, c * .75, s, s * 1.15, s * 1.25, s * 1.1, c * .85, c * .8, s * 1.3]
    P += [(R * .03, R * .27), (num * .35 + R * .02, R * .2), (num * .75, R * .16), (num * .96, R * .09), (num, 0)] if num else [(R * .013, R * .2), (R * .014, 0)]
    M += [c * .8, c * .9, c, c * 1.1, c * 1.15] if num else [c * .75, c * .9]
    with k.tai(rx=math.pi / 2), k.chat("dong"):
        tien_tho(k, M, P, 40)
        k.C[-1] = k.C[-1] * (loang(k.V[-1], R * .2, .3))[:, None]
        tien_tho(k, s * .7, [(P[-1][0] - .004, 0)] + [(y - .004, r * .97) for y, r in P[-2:2:-3]] + [(-R * thanh + .001, R * .92)], 40)


def dui_chieng(k, L=.34, r=.032, c="#8a231c"):
    """Dùi chiêng bọc vải, cán dọc +y từ gốc, đầu dùi ở trên."""
    with k.chat("go-tron"):
        k.ong(GO, [(0, 0, 0), (0, L * .8, 0)], [.011, .0095], 8)
    with k.chat("vai", co=.4):
        k.tien(c, [(L * .72, r * .45), (L * .78, r * .9), (L * .88, r), (L * .97, r * .8), (L, r * .3)], 14)
        k.vanh(KEM, 0, L * .74, 0, r * .5, .004, canh=10, ngang=5)


@mau_vat("gian-cong-chieng", ao=.5)
def _(k):
    W, H = 2.5, 1.72
    # hai cột gỗ đẽo khắc hoa văn, chân chữ thập, xà trên xà giữa
    for s in (-1, 1):
        with k.tai(s * W / 2):
            with k.chat("go", co=.6):
                k.hop(GO_SAM, 0, .045, 0, .13, .09, .7, vat=.02)
                k.hop("#6a4028", 0, H / 2 + .04, 0, .1, H, .1, vat=.014)
                for t in (-1, 1):
                    k.hop(GO_SAM, 0, .24, t * .16, .05, .42, .05, rx=-t * .65, vat=.01)
            with k.chat("go-tron"):  # đầu cột kiểu cột gưng: tán, bầu, chóp
                k.tien(GO_SAM, [(H + .06, .05), (H + .075, .075), (H + .1, .078), (H + .115, .045), (H + .14, .04), (H + .19, .062), (H + .24, .05), (H + .31, .006)], 14)
            with k.chat("son"):  # khắc răng cưa sơn đỏ, trắng, đen quanh cột
                for y in (.42, .78, 1.14, 1.5):
                    for f in (0, 1):
                        with k.tai(0, y, 0, ry=f * math.pi / 2 * -s):
                            with k.tai(0, 0, .0508):
                                k.them([(-.036, -.05, 0), (.036, -.05, 0), (.036, .05, 0), (-.036, .05, 0)], [[0, 1, 2, 3]], "#8a2a1e")
                                for q in (-1, 0, 1):
                                    k.them([(-.036, q * .034 - .012, .0006), (0, q * .034 + .012, .0006), (.036, q * .034 - .012, .0006), (0, q * .034 + .001, .0006)], [[0, 3, 1], [3, 2, 1]], "#e0d2b0" if q else "#1e1a1a")
    hang = ((H - .03, 4), (.99, 2))
    with k.chat("go", co=.6):
        for y, _n in hang:
            k.hop("#6a4028", 0, y, 0, W + (.34 if y > 1 else 0), .085, .075, vat=.012)
    with k.chat("son"):  # dải khắc trên xà
        for y, _n in hang:
            with k.tai(0, y, .0382):
                k.them([(-W / 2 + .07, -.026, 0), (W / 2 - .07, -.026, 0), (W / 2 - .07, .026, 0), (-W / 2 + .07, .026, 0)], [[0, 1, 2, 3]], "#8a2a1e")
                with k.chi("gan"):
                    n = 30
                    b = (W - .16) / n
                    for i in range(n):
                        x = -W / 2 + .08 + b * (i + .5)
                        k.them([(x - b * .46, 0, .0006), (x, -.02, .0006), (x + b * .46, 0, .0006), (x, .02, .0006)], [[0, 1, 2, 3]], ("#e0d2b0", "#1e1a1a", "#c8902c")[i % 3])
    for x, y, R, num in ((-.93, H - .07, .16, .0), (-.38, H - .07, .185, .04), (.21, H - .07, .21, .0), (.85, H - .07, .235, .05), (-.62, .95, .31, .075), (.52, .95, .36, .0)):
        yc = y - .055 - R
        ngh = .07
        with k.tai(x, yc, .0, rx=-ngh):
            chieng(k, R, num, "#b88a46" if num else "#ab7c3c", .2)
        for s in (-1, 1):  # dây thừng quàng qua xà
            a = np.array((x + s * R * .36, yc + R * .93, -.02))
            with k.chat("tranh"):
                k.ong(DAY, [a + (0, -.012, .012), a + (0, .03, 0), (a[0] - s * .01, y + .015, -.047), (a[0] - s * .01, y + .092 - .002, -.03), (a[0] - s * .01, y + .092 - .002, .03), (a[0] - s * .01, y + .015, .047), a + (0, .03, .004)], .006, 6)
    # dùi treo đầu cột, tua len
    for s in (-1, 1):
        with k.tai(s * (W / 2 + .1), H - .5, .06):
            dui_chieng(k, .36, .034)
            with k.chat("tranh"):
                k.ong(DAY, [(0, .355, 0), (0, .39, -.01), (0, .43, -.03)], .003, 4)
        for i, c in enumerate(("#8a231c", "#cf9a2e", "#1f2630")):
            tua(k, s * (W / 2 + .145), H - .07, .02 * (i - 1), .2 - .02 * i, c, .012)


def thung_trong(k, G, n, to, chat="go-tron", co=.8, khe=0):
    """Tang trống tiện dọc y theo G = [(y, r)]; to(a, t) -> màu; khe: số thanh ghép, có rãnh mờ."""
    a = np.arange(n) * TAU / n
    C = np.array([mau(to(q, i / (len(G) - 1))) * (.9 if khe and j % max(1, n // khe) == 0 else 1) for i in range(len(G)) for j, q in enumerate(a)])
    V = np.array([(math.sin(q) * r, y, math.cos(q) * r) for y, r in G for q in a])
    r_ = max(r for _, r in G)
    with k.chat(chat, co=co):
        k.them(V, luoi(len(G) - 1, n, True), C, uv=np.stack([np.tile(a * r_, len(G)), np.repeat([y for y, _ in G], n)], 1), vong=TAU * r_)


@mau_vat("trong-com", ao=.2)
def _(k):
    yc, L = .235, .56
    with k.chat("go-tron"):  # giá hai chạc
        for s in (-1, 1):
            with k.tai(s * .15, 0, 0, ry=math.pi / 2):
                P = [(-.12, 0), (-.07, 0), (-.055, .025), (.055, .025), (.07, 0), (.12, 0), (.115, .04), (.075, .07), (.07, .13), (.1, .19), (.095, .215), (.078, .205)] + \
                    [(.0835 * math.sin(q), yc - .0835 * math.cos(q)) for q in np.linspace(1.15, -1.15, 11)] + [(-.078, .205), (-.095, .215), (-.1, .19), (-.07, .13), (-.075, .07), (-.115, .04)]
                mieng(k, P, -.011, .022, GO_SAM, "go-tron")
        k.hop(GO_SAM, 0, .06, 0, .29, .035, .03, vat=.006)
    G = noi_suy([(-L / 2, .069), (-.2, .078), (-.1, .0825), (0, .082), (.1, .079), (.2, .073), (L / 2, .063)], 2)
    r_ = lambda y: float(np.interp(y, G[:, 0], G[:, 1]))
    with k.tai(0, yc, 0, rz=-math.pi / 2):
        thung_trong(k, G, 28, lambda a, t: tron("#8a241a", "#a8321f", .5 + .5 * math.sin(a * 2 + t * 5)), "men")
        for s in (-1, 1):  # mặt da, đai mây, miếng cơm định âm ở tâm
            R = r_(s * L / 2)
            with k.tai(0, s * L / 2, 0, rx=0 if s > 0 else math.pi), k.chat("vai", co=.3):
                tien_tho(k, ["#b59a6a", "#c9b388", "#d8c8a4", "#d8c8a4", "#cdb98e"], [(-.028, R + .004), (-.004, R + .005), (.003, R), (.0035, R * .6), (.0035, 0)], 28)
                k.vanh("#8a6a38", 0, -.02, 0, R + .006, .005, canh=24, ngang=5)
                with k.chat("hat", co=.2):
                    tien_tho(k, ["#8f7a58", "#a8926c", "#a8926c"], [(.003, R * .4), (.0075, R * .33), (.0085, 0)], 18)
        # dây mây căng chữ V giữa hai đai
        n = 14
        with k.chat("go-tron"), k.chi("gan"):
            for i in range(n):
                for d in (-1, 1):
                    P = []
                    for t in np.linspace(-1, 1, 9):
                        a, y = (i + .5 + d * t * .5 * .5) * TAU / n, t * (L / 2 - .022)
                        P.append((math.sin(a) * (r_(y) + .0035), y, math.cos(a) * (r_(y) + .0035)))
                    k.ong("#c9a860", P, .0022, 4)
        with k.chat("vai", co=.4):  # đai vải giữa thân
            for y, c in ((-.008, VANG), (.008, VANG)):
                k.vanh(c, 0, y, 0, r_(y) + .003, .0045, canh=26, ngang=5)
    # dây đeo lụa đỏ vắt phía trước
    q = lambda x: yc + r_(x)
    D = noi_suy([(-.21, q(-.21) + .006, 0), (-.215, yc + .045, .085), (-.19, yc - .02, .115), (-.11, .13, .15), (0, .06, .165), (.11, .125, .15), (.19, yc - .02, .112), (.215, yc + .04, .078), (.21, q(.21) + .006, 0)], 4)

    def dai_lua(u, v):
        i = v * (len(D) - 1)
        p = np.array([np.interp(i, range(len(D)), D[:, j]) for j in range(3)])
        return p + (u - .5) * .032 * np.array([0, 1, .15])
    tam_cong(k, lambda u, v: dai_lua(u, 1 - v), 2, 28, lambda u, v: VANG if u in (0, 1) else SON_DO, "vai", .002, .3)
    with k.chat("vai", co=.3):
        for x in (-.21, .21):
            with k.tai(x, yc, 0, rz=math.pi / 2):
                k.vanh(SON_DO, 0, 0, 0, r_(x) + .004, .0045, canh=26, ngang=5)


@mau_vat("trong-chau", ao=.4)
def _(k):
    yc, L, RM = .86, .92, .325
    G = noi_suy([(-L / 2, RM), (-.32, .368), (-.16, .395), (0, .402), (.16, .395), (.32, .368), (L / 2, RM)], 2)
    r_ = lambda y: float(np.interp(y, G[:, 0], G[:, 1]))
    with k.tai(0, yc, 0, rx=math.pi / 2):
        thung_trong(k, G, 48, lambda a, t: tron("#8a1e18", "#9c281e", .5 + .5 * math.sin(a * 7)), "son", khe=24)
        for s in (-1, 1):  # mặt da trâu, hai hàng đinh tre, vòng sơn
            with k.tai(0, s * L / 2, 0, rx=0 if s > 0 else math.pi):
                with k.chat("vai", co=.5):
                    tien_tho(k, ["#a88a58", "#bda06c", "#cdb486", "#d9c69e", "#d9c69e"], [(-.075, r_(L / 2 - .075) + .003), (-.012, RM + .006), (.002, RM - .004), (.004, RM * .8), (.004, RM * .72)], 48)
                    tien_tho(k, ["#8a1e18", "#8a1e18", "#d9c69e", "#d9c69e", "#c8a96c", "#c8a96c"], [(.0041, RM * .72), (.0043, RM * .67), (.0045, RM * .669), (.0046, RM * .3), (.0047, RM * .299), (.0048, 0)], 48)
                with k.chat("go-tron"), k.chi("gan"):
                    for h, m in ((-.028, 44), (-.058, 44)):
                        for i in range(m):
                            a = (i + (h < -.04) * .5) * TAU / m
                            r = r_(L / 2 + h) + .006
                            k.cau("#3a2214", math.sin(a) * r, h, math.cos(a) * r, .0085, .0085, .0085, muc=0)
        with k.chat("son"):  # hoa dây thếp vàng quanh tang trống
            for y in (-.33, -.2, .2, .33):
                k.vanh(THEP_VANG, 0, y, 0, r_(y) + .001, .0055, canh=36, ngang=5)
        f = lambda y0: lambda x, y: (math.sin(x / .4) * (r_(y0 + y) + .004), y0 + y, math.cos(x / .4) * (r_(y0 + y) + .004))
        day_hoa(k, TAU * .4 * .99, .3, THEP_VANG, 9, f(0), day=.045)
        for y in (-.265, .265):
            day_hoa(k, TAU * .4 * .99, .1, THEP_VANG, 21, f(y), day=.07)
        with k.chat("dong"):  # khuyên đồng hai bên hông
            for s in (-1, 1):
                k.vanh(DONG_THAU, s * (.402 + .012), 0, -.0, .05, .008, rz=math.pi / 2, canh=16, ngang=6)
    # giá chạm: hai má chân quỳ vân mây, giằng dọc
    rs = r_(.24) + .008
    for z in (-.24, .24):
        cung = [(rs * math.sin(q), yc - rs * math.cos(q)) for q in np.linspace(1.12, -1.12, 17)]
        vien = [(-.24, .07), (-.2, .19), (-.1, .27), (0, .3), (.1, .27), (.2, .19), (.24, .07), (.26, 0), (.5, 0), (.52, .05), (.46, .1), (.43, .2), (.455, .34), (.475, .5), (.46, .64), (.42, .72)] + cung + \
               [(-.42, .72), (-.46, .64), (-.475, .5), (-.455, .34), (-.43, .2), (-.46, .1), (-.52, .05), (-.5, 0), (-.26, 0)]
        mieng(k, vien, z - .035, .07, "#8a1e18", "son", THEP_VANG)
        with k.chat("son"):
            f_ = 1 if z > 0 else -1
            zz = z + f_ * .036
            for s in (-1, 1):
                cuon(k, THEP_VANG, s * .39, .09, zz, .06, s, .011, 1.5, a0=-math.pi / 2, det=.7)
                cuon(k, THEP_VANG, s * .35, .27, zz, .055, -s, .01, 1.4, a0=math.pi / 2, det=.7)
                cuon(k, THEP_VANG, s * .41, .6, zz, .035, s, .008, 1.3, a0=-math.pi / 2, det=.7)
                k.ong(THEP_VANG, noi_suy([(s * .39, .15, zz), (s * .33, .2, zz), (s * .405, .325, zz), (s * .4, .45, zz), (s * .41, .565, zz)], 3), .009, 5, det=.7)
        with k.tai(0, 0, 0, ry=0 if z > 0 else math.pi), k.tai(0, .372, .0362):
            day_hoa(k, .5, .1, THEP_VANG, 3, lambda x, y: (x, y + x * x * .3, 0), day=.06)
    with k.chat("son"):
        for s in (-1, 1):
            k.hop("#7a1a16", s * .39, .17, 0, .05, .075, .42, vat=.008)
            k.hop(THEP_VANG, s * .416, .17, 0, .004, .045, .36, vat=.001)
    # đôi dùi gác trên giằng trước
    with k.tai(.0, 0, .0):
        for s in (-1, 1):
            with k.tai(s * .13, .005, .44, rz=math.pi / 2 + s * .12, ry=0), k.chat("go-tron"):
                k.ong("#a8713d", [(.016, -.2, 0), (.016, .16, 0), (.016, .19, 0), (.016, .21, 0)], [.011, .014, .016, .01], 9)


@mau_vat("chieng-lon", ao=.45)
def _(k):
    H, W = 1.62, 1.16
    RED = "#8a1e18"
    for s in (-1, 1):
        with k.tai(s * W / 2):
            with k.chat("son"):
                k.hop(RED, 0, .05, 0, .12, .1, .62, vat=.02)
                k.hop(THEP_VANG, 0, .104, 0, .1, .012, .5, vat=.004)
                k.tru(RED, 0, H / 2 + .08, 0, .037, .04, H - .06, 16)
                for y, r in ((.13, .06), (.2, .05), (.95, .046), (H - .16, .046)):
                    k.tien(THEP_VANG, [(y - .014, r * .85), (y - .006, r), (y + .006, r), (y + .014, r * .85)], 14)
                k.tien(np.array([mau(q) for q in (THEP_VANG, THEP_VANG, RED, RED, THEP_VANG, THEP_VANG)]), [(H + .06, .04), (H + .08, .055), (H + .1, .05), (H + .15, .052), (H + .175, .03), (H + .22, .003)], 14)
            for t in (-1, 1):  # tai chống vân mây
                P = [(.03, .1), (.25, .1), (.265, .14), (.23, .165), (.17, .165), (.13, .2), (.12, .26), (.085, .31), (.06, .39), (.03, .44)]
                with k.tai(0, 0, 0, ry=-t * math.pi / 2):
                    mieng(k, P, -.016, .032, RED, "son", THEP_VANG)
                    for f in (-1, 1):
                        with k.chat("son"):
                            cuon(k, THEP_VANG, .19, .133, f * .017, .022, 1, .006, 1.2, a0=math.pi / 2)
                            cuon(k, THEP_VANG, .085, .2, f * .017, .035, -1, .007, 1.4, a0=math.pi / 2)
    with k.chat("son"):
        k.hop(RED, 0, .17, 0, W, .07, .045, vat=.01).hop(THEP_VANG, 0, .17, .0225, W - .12, .035, .003, vat=.001)
        k.hop(RED, 0, H - .02, 0, W + .22, .085, .065, vat=.014)
        for s in (-1, 1):  # đầu xà cuộn mây hồi long
            for f in (-1, 1):
                cuon(k, THEP_VANG, s * (W / 2 + .155), H + .005, f * .012, .062, s, .02, 1.3, a0=-math.pi / 2)
    for f in (0, 1):
        with k.tai(0, H - .02, 0, ry=f * math.pi), k.tai(0, 0, .0333):
            day_hoa(k, W - .1, .07, THEP_VANG, 9)
    # hoành phi mặt trời lửa giữa xà
    lua = [(0, .0), (.17, .0), (.2, .03), (.15, .055), (.165, .1), (.11, .1), (.105, .16), (.06, .14), (.035, .2), (0, .245)]
    with k.tai(0, H + .02, 0):
        P = lua[1:] + [(-x, y) for x, y in lua[-2:0:-1]]
        mieng(k, P, -.014, .028, RED, "son", THEP_VANG)
        with k.chat("son"):
            for f in (-1, 1):
                with k.tai(0, .078, f * .0142, rx=f * math.pi / 2):
                    tien_tho(k, [THEP_VANG, "#dba93c", "#dba93c"], [(0, .046), (.008, .04), (.012, 0)], 20)
                for s in (-1, 1):
                    cuon(k, THEP_VANG, s * .105, .04, f * .015, .027, -s, .006, 1.2, a0=math.pi / 2)
    R = .4
    yc = H - .19 - R
    with k.tai(0, yc, 0, rx=-.04):
        chieng(k, R, .1, "#bd8c44", .17)
    for s in (-1, 1):
        a = np.array((s * R * .4, yc + R * .915, -.03))
        with k.chat("vai", co=.3):
            k.ong("#a8302a", [a + (0, -.02, .018), a + (0, .03, 0), (a[0], H - .06, -.043), (a[0], H + .03, -.038), (a[0], H + .03, .038), (a[0], H - .06, .043), a + (0, .03, .006)], .0085, 7)
        tua(k, a[0], H - .06, .052, .15, VANG, .011)
    # dùi lớn treo ở cột phải
    with k.tai(W / 2 - .0, H - .62, .062, rz=0):
        dui_chieng(k, .42, .042)
        with k.chat("vai", co=.3):
            k.ong("#a8302a", [(0, .41, 0), (0, .46, -.005), (0, .5, -.02)], .004, 5)


@mau_vat("phach-sanh", ao=.12, dat=False)
def _(k):
    # khay gỗ gụ chân quỳ, lòng lót nhung
    W, D = .5, .34
    with k.chat("go-tron"):
        k.hop(TRAC, 0, .022, 0, W, .016, D, vat=.004)
        for s in (-1, 1):
            k.hop(TRAC, 0, .038, s * (D / 2 - .006), W, .032, .012, vat=.004).hop(TRAC, s * (W / 2 - .006), .038, 0, .012, .032, D - .02, vat=.004)
            for t in (-1, 1):
                k.hop(TRAC, s * (W / 2 - .03), .009, t * (D / 2 - .03), .05, .018, .045, vat=.006)
    with k.chat("vai", co=.4):
        k.hop("#6a221f", 0, .031, 0, W - .03, .004, D - .03, vat=.001)
    for f in (0, 1):
        with k.tai(0, .037, 0, ry=f * math.pi), k.tai(0, 0, D / 2 + .0008):
            day_hoa(k, W * .9, .024, KHAM, 9)
    y = .033
    # bộ phách: bàn phách tre và ba lá phách
    with k.tai(-.09, y, -.085, ry=.05):
        with k.chat("go-tron"):
            k.hop("#a5793c", 0, .024, 0, .27, .016, .042, vat=.004)
            k.hop("#c9a45c", 0, .0322, 0, .262, .002, .035, vat=.001)
            for s in (-1, 1):
                k.hop(TRAC, s * .1, .009, 0, .018, .018, .05, vat=.004)
        with k.chat("go-tron"):
            for z, g in ((-.006, .16), (.012, .05), (.0225, .05)):
                with k.tai(0, .038, z, ry=g):
                    k.ong(TRAC_SANG if z < 0 else "#8a5a30", [(-.13, 0, 0), (-.02, 0, 0), (.13, 0, 0)], [.0055, .0048, .0036] if z < 0 else [.0042, .0046, .005], 8, det=.75)
    # sênh tiền: hai lá có cọc xâu tiền, một lá răng cưa
    def xau_tien(x, z, n=4):
        with k.chat("dong"):
            k.ong(DONG_THAU, [(x, .008, z), (x, .034, z)], .0016, 5)
            k.cau(DONG_THAU, x, .0345, z, .0036, muc=1)
            for i in range(n):
                k.tien(("#b88c48", "#8a6a3a")[i % 2], [(.0105 + i * .0048, .012), (.0125 + i * .0048, .012)], 7, tam=(x + .0015 * math.sin(i * 2.3), z))
    la_ = [(-.13, -.013), (.09, -.017), (.118, -.014), (.13, 0), (.118, .014), (.09, .017), (-.13, .013), (-.138, 0)]
    with k.tai(-.1, y, .025, ry=-.12):
        for j, (h_, g) in enumerate(((0, 0), (.0, 0))):
            with k.tai(0, h_ + .0, .037 * j, ry=g):
                with k.tai(rx=-math.pi / 2):
                    mieng(k, la_, 0, .009, "#7a4a28", "go-tron")
                for x in (.045, .095) if j == 0 else (.095,):
                    xau_tien(x, 0, 4)
        with k.chat("vai"):  # bản lề da
            k.ong("#4a2a1c", [(-.118, .0095, .0), (-.123, .014, .018), (-.118, .0095, .037)], .004, 5, det=.4)
    with k.tai(-.09, y, .117, ry=.06):
        with k.tai(rx=-math.pi / 2):
            rang = [(-.1 + .19 * i / 24, .011 + .005 * (i % 2)) for i in range(25)]
            mieng(k, [(-.13, -.013), (.12, -.013), (.128, 0), (.115, .012)] + rang[::-1] + [(-.13, .012), (-.137, 0)], 0, .009, "#8a5830", "go-tron")
        xau_tien(.105, -.0, 3)
    # song loan: thân gỗ xẻ miệng, lá thép cong mang núm gõ
    with k.tai(.125, y, .1, ry=.5):
        with k.chat("go-tron"):
            tien_tho(k, [TRAC, TRAC_SANG, TRAC_SANG, MUN, MUN, TRAC_SANG, TRAC_SANG, TRAC, TRAC], [(0, .028), (.004, .034), (.012, .036), (.0135, .026), (.0165, .026), (.018, .036), (.026, .034), (.03, .027), (.0305, 0)], 26)
        with k.chat("thep"):
            k.ong("#9a9c9a", noi_suy([(-.03, .031, 0), (-.045, .04, 0), (-.045, .062, 0), (-.01, .073, 0), (.022, .066, 0)], 3), .006, 6, det=.18)
        with k.chat("go-tron"):
            k.tien(TRAC_SANG, [(.05, .006), (.055, .0115), (.066, .012), (.073, .005)], 12, tam=(.024, 0))
            k.cau(MUN, -.026, .032, 0, .005, .003, .005, muc=1)
    # mõ gỗ mít chạm, xẻ miệng, trên đệm
    with k.tai(.15, y, -.05, ry=.25):
        with k.chat("vai", co=.4):
            k.tien("#a87a2c", [(0, .05), (.006, .06), (.014, .058), (.018, .04)], 20)
        n, R = 32, .068
        Y = np.r_[np.linspace(-1, -.2, 6), -.09, -.055, -.02, .02, .055, .09, np.linspace(.2, 1, 7)]
        V, C = [], []
        for h_ in Y:
            for a in np.arange(n) * TAU / n:
                r = math.sqrt(max(0, 1 - abs(h_) ** 2.3))
                mieng_ = max(0, min(1, (math.cos(a) + .35) * 4))  # khe chạy vòng nửa trước
                q = r * (1 - .3 * mieng_ * (abs(h_) < .03)) * (1 + .05 * mieng_ * (.05 < abs(h_) < .1))
                V.append((math.sin(a) * R * q * 1.02, .016 + R * .84 + h_ * R * .84, math.cos(a) * R * q))
                C.append(mau("#1c100a") if mieng_ * (abs(h_) < .03) > .5 else mau("#9a5a2a") * (1 + .1 * math.sin(a * 2 + h_ * 5)))
        with k.chat("go-tron", co=.7):
            k.them(V, luoi(len(Y) - 1, n, True), np.array(C))
            for s in (-1, 1):  # tay cầm hình cá chầu ngọc
                k.ong("#7a4420", [(s * .032, .118, -.028), (s * .026, .138, -.032), (0, .146, -.034)], [.012, .009, .006], 8)
        with k.chat("son"), k.chi("gan"):
            for s in (-1, 1):
                cuon(k, "#5a2f16", s * .036, .092, .0545, .013, s, .0026, 1.4)
                cuon(k, "#5a2f16", s * .04, .05, .0545, .012, -s, .0026, 1.3)
    with k.tai(.03, y + .0085, .135, ry=.12):  # dùi mõ
        with k.chat("go-tron"):
            k.ong(TRAC_SANG, [(.0, 0, 0), (.15, 0, 0)], [.0045, .0055], 8)
            k.ong(GO_SANG, [(.145, 0, 0), (.15, 0, 0), (.175, 0, 0), (.182, 0, 0)], [.006, .0095, .0095, .005], 9)


@mau_vat("dan-ghi-ta", ao=.3)
def _(k):
    ngh, yb = .17, .16
    hv = [(0, 0), (.004, .07), (.018, .125), (.055, .172), (.115, .193), (.18, .185), (.235, .155), (.282, .13), (.32, .128), (.37, .141), (.41, .143), (.45, .125), (.478, .08), (.488, .03), (.49, 0)]
    H_, a = noi_suy(hv, 3), .12
    gia_dung(k, ngh, yb, a, float(np.interp(a, H_[:8, 1], H_[:8, 0])) - .012, .1, .6, .024, wn=.036)
    with k.tai(0, yb, 0, rx=-ngh):
        P = doi_xung(hv, 3)
        khoi_vien(k, P, [(-.05, .985), (-.048, 1), (.046, 1), (.0485, .988)], "#6f3a20", c_truoc="#c98f48", chat_truoc="go", co=.7, yc=.24)
        with k.chat("son"):  # chỉ viền ngà
            for z in (-.0475, .047):
                Q = np.array(P + P[:1])
                k.ong(NGA, np.c_[Q[:, 0] * .9985, .24 + (Q[:, 1] - .24) * .9985, np.full(len(Q), z)], .0022, 5)
        zt = .0486
        with k.tai(0, .345, zt, rx=math.pi / 2):  # lỗ thoát âm và vòng hoa
            with k.chat("son"):
                tien_tho(k, ["#160e0a", "#160e0a"], [(.0004, .048), (.0005, 0)], 32)
                tien_tho(k, [MUN, KHAM, KHAM, MUN, MUN, NGA, NGA, MUN], [(.0004, .066), (.0007, .0655), (.0007, .063), (.0008, .0625), (.0008, .0545), (.0009, .054), (.0009, .0515), (.0006, .048)], 32)
        # miếng chống xước
        mieng(k, [(.052, .3), (.075, .27), (.112, .262), (.13, .28), (.118, .32), (.09, .335), (.068, .36), (.069, .335)], zt + .0002, .0012, "#3a1a12", "men")
        # ngựa đàn và lược
        with k.chat("go-tron"):
            k.hop(MUN, 0, .165, zt + .005, .15, .028, .011, vat=.004)
        with k.chat("men"):
            k.hop(NGA, 0, .173, zt + .0115, .078, .0035, .008, vat=.001)
            k.hop(NGA, 0, .853, zt + .009, .044, .006, .008, vat=.0015)
        # cần đàn, mặt phím khoét lõm giữa hai phím
        with k.chat("go-tron"):
            k.ong("#7a4526", [(0, .455, zt - .012), (0, .5, zt - .007), (0, .855, zt - .007)], [.028, .0245, .0225], 10, det=.75)
            k.hop("#7a4526", 0, .47, -.002, .05, .035, .09, vat=.01)
        y_phim = [.85 - .677 * (1 - 2 ** (-i / 12)) for i in range(20)]
        rong = lambda y: .027 - .005 * (y - .39) / .46
        ys, zs = [], []
        for p, q in zip(y_phim, y_phim[1:]):
            for t in np.linspace(0, 1, 7)[:-1]:
                ys.append(p + (q - p) * t), zs.append(-.0062 * math.sin(t * math.pi) ** .75 * min(1, (p - q) / .02))
        ys, zs = np.array(ys + [y_phim[-1], .388]), np.array(zs + [0, 0]) + zt + .009
        n = len(ys)
        with k.chat("go-tron", co=.6):
            V = np.array([(s * rong(y), y, z) for y, z in zip(ys, zs) for s in (-1, 1)])
            k.them(V, [f[::-1] for f in luoi(n - 1, 1)], "#2e1a14")
            for s in (-1, 1):
                V = np.array([(s * rong(y), y, w) for y, z in zip(ys, zs) for w in (zt - .003, z)])
                k.them(V, [f[::s] for f in luoi(n - 1, 1)], "#3a2018")
            k.them([(-.0265, .388, zt - .001), (.0265, .388, zt - .001), (.0265, .388, zt + .009), (-.0265, .388, zt + .009)], [[0, 1, 2, 3]], "#2e1a14")
        with k.chat("thep"):
            for y in y_phim[1:]:
                k.ong("#b9bab4", [(-rong(y), y, zt + .0094), (rong(y), y, zt + .0094)], .0012, 5)
        with k.chat("son"), k.chi("gan"):  # chấm khảm
            for i in (3, 5, 7, 9, 12, 15):
                y = (y_phim[i] + y_phim[i - 1]) / 2
                for x in ((-.009, .009) if i == 12 else (0,)):
                    with k.tai(x, y, zt + .0037, rx=math.pi / 2):
                        tien_tho(k, KHAM, [(0, .0032), (.0002, 0)], 10)
        with k.tai(0, .855, zt - .004, rx=-.24):  # đầu đàn, khoá lên dây
            H2 = [(-.022, 0), (.022, 0), (.034, .03), (.036, .15), (.026, .172), (.01, .166), (0, .176), (-.01, .166), (-.026, .172), (-.036, .15), (-.034, .03)]
            mieng(k, H2, -.013, .016, "#6f3a20", "go-tron")
            with k.tai(0, .14, .0035):
                day_hoa(k, .036, .036, KHAM, 1)
            for s in (-1, 1):
                for i in range(3):
                    y = .035 + i * .04
                    with k.chat("thep"):
                        with k.tai(s * .02, y, .003, rx=math.pi / 2):
                            k.tien("#b0b2b0", [(0, .0062), (.003, .006), (.0035, .003), (.017, .0028)], 10)
                        k.hop("#8f9290", s * .024, y, -.016, .016, .026, .008, vat=.002)
                        k.ong("#b0b2b0", [(s * .03, y, -.016), (s * .046, y, -.016)], .0022, 6)
                    with k.chat("men"):
                        k.cau(NGA, s * .052, y, -.016, .0075, .0095, .0042, muc=1)
        truc = [(-.02, .035), (-.02, .075), (-.02, .115), (.02, .115), (.02, .075)]
        Rh = xoay(-.24)
        for i in range(5):
            s = i - 2
            e = Rh @ np.array([truc[i][0], truc[i][1], .015]) + (0, .855, zt - .004)
            day_dan(k, [(s * .0135, .16, zt + .008), (s * .0135, .173, zt + .0162), (s * .0082, .853, zt + .0136), e], .0009 - .00012 * i, "#c9a560" if i < 2 else DAY_THEP)
        with k.chat("son"):
            for i in range(5):
                k.cau(NGA, (i - 2) * .0135, .158, zt + .011, .0035, muc=1)


chay("dl-nhac-cu")
