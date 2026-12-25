"""Nhân vật: đầu, tóc, khăn nón, áo quần, tay chân; tất cả dùng chung một bộ xương.

Xuất nhan-vat.glb. Game ghép các mảnh theo từng người rồi tự diễn hoạt (đi, chạy, ngồi, vẫy, chớp mắt).
Tên mảnh: dau, mat-*, toc-*, mu-*, ao-*, tay-*, ta-*, quan-*, vay-*, phu-*.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thu_vien import *
from contextlib import contextmanager

PI = math.pi
don_canh()
VAI = .228
# tên: (gốc xương, xương cha). Số 0 là bên -x, 1 là bên +x.
XUONG = {
    "goc": ((0, 0, 0), None), "hong": ((0, .86, 0), "goc"), "lung": ((0, .98, 0), "hong"), "nguc": ((0, 1.16, 0), "lung"),
    "dau": ((0, 1.42, 0), "nguc"), "mat": ((0, 1.622, .2), "dau"), "toc": ((0, 1.5, -.2), "dau"),
    "ta_truoc": ((0, .97, 0), "hong"), "ta_truoc2": ((0, .6, .24), "ta_truoc"), "ta_sau": ((0, .97, 0), "hong"), "ta_sau2": ((0, .6, -.24), "ta_sau"),
}
for i, s in ((0, -1), (1, 1)):
    XUONG |= {f"vai_{i}": ((s * VAI, 1.285, 0), "nguc"), f"khuyu_{i}": ((s * VAI, 1.045, 0), f"vai_{i}"), f"tay_{i}": ((s * VAI, .81, 0), f"khuyu_{i}"),
              f"dui_{i}": ((s * .1, .82, 0), "hong"), f"goi_{i}": ((s * .1, .45, 0), f"dui_{i}"), f"chan_{i}": ((s * .1, .1, 0), f"goi_{i}")}


def chuyen(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def w_than(V):
    y = V[:, 1]
    a, b = chuyen(y, .88, 1.04), chuyen(y, 1.06, 1.22)
    return {"hong": 1 - a, "lung": a * (1 - b), "nguc": a * b}


def w_ao(V):
    """Áo dài quá hông: phần gấu theo hai đùi y như quần, để ngồi hay bước thì đùi không chọc qua áo."""
    w, h, p = w_than(V), chuyen(V[:, 1], .76, .90), chuyen(V[:, 0], -.10, .10)
    return {"hong": w["hong"] * h, "lung": w["lung"], "nguc": w["nguc"], "dui_0": w["hong"] * (1 - h) * (1 - p), "dui_1": w["hong"] * (1 - h) * p}


def w_chan(i):
    def f(V):
        y = V[:, 1]
        h, g, c = chuyen(y, .76, .90), 1 - chuyen(y, .37, .53), 1 - chuyen(y, .06, .13)
        return {"hong": h, f"dui_{i}": (1 - h) * (1 - g), f"goi_{i}": g * (1 - c), f"chan_{i}": g * c}
    return f


def w_tay(i):
    def f(V):
        y = V[:, 1]
        k, t = 1 - chuyen(y, .97, 1.12), 1 - chuyen(y, .78, .84)
        return {f"vai_{i}": 1 - k, f"khuyu_{i}": k * (1 - t), f"tay_{i}": k * t}
    return f


def w_vay(V):
    """Váy: trên theo hông, dưới chia mềm cho hai đùi."""
    y, x = V[:, 1], V[:, 0]
    h = chuyen(y, .55, .93)
    p = chuyen(x, -.16, .16)
    g = (1 - chuyen(y, .3, .56)) * .9
    return {"hong": h, "dui_0": (1 - h) * (1 - p) * (1 - g), "dui_1": (1 - h) * p * (1 - g), "goi_0": (1 - h) * (1 - p) * g, "goi_1": (1 - h) * p * g}


def w_ta(t):
    def f(V):
        k = chuyen(V[:, 1], .72, .5)
        return {f"ta_{t}": 1 - k, f"ta_{t}2": k}
    return f


def w_toc(V):
    k = 1 - chuyen(V[:, 1], 1.28, 1.55)
    return {"dau": 1 - k, "toc": k}


def xong(k, ao=.16, dam=.65, **kw):
    k.xong(ao=ao, dam=dam, dat=False, tia=20, sang=.08, **kw)


TRANG, DEN = "#ffffff", "#201418"
# Vải, tóc nhuộm màu trong game: chỉ lấy vân nổi và độ nhám của ảnh, màu đỉnh giữ nguyên (nhân thêm ảnh màu thì áo trắng thành xám).
for q in ("vai", "long"):
    bang_chat.CO_TRON[f"{q}-nhuom"] = (.92, 0)


@contextmanager
def mang(k, o, chat_="vai-nhuom", co=.42):
    """Ô màu nhuộm kèm chất liệu."""
    with k.o(o), k.chat(chat_, co):
        yield k


def da(k):
    return mang(k, "da", "da-nguoi", 1)


def toc(k):
    return mang(k, "toc", "long-nhuom", .22)


def muot(T, n):
    """Nội suy cong (Catmull-Rom) bảng số T thành n hàng."""
    T = np.asarray(T, float)
    P = np.vstack([2 * T[0] - T[1], T, 2 * T[-1] - T[-2]])
    u = np.linspace(0, len(T) - 1, n)
    i = np.minimum(u.astype(int), len(T) - 2)
    t = (u - i)[:, None]
    a, b, c, d = P[i], P[i + 1], P[i + 2], P[i + 3]
    return .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)


def ong_vai(k, vong, canh=16, ny=None, nhan=None, tam=(0, 0), gau=0.0, c=TRANG, cung=None, dau=False, day_=.005):
    """Ống người, ống vải: vong [(y, rộng, dày trước, dày sau, dx, dz)] từ dưới lên, uốn mềm thành ny hàng.
    nhan(góc, y) -> mét phồng ra: nếp vải. gau: mép dưới gập vào trong, có đường may."""
    v = np.array([(q[0], q[1], q[-1], q[-1], 0, 0) if len(q) < 4 else (*q, 0, 0)[:6] for q in vong], float)
    if ny:
        v = muot(v, ny)
    a = np.linspace(0, TAU, canh, endpoint=False) if cung is None else np.linspace(*cung, canh)
    m = len(a)
    X, sang_ = [], []
    for y, rx, rt, rs, dx, dz in v:
        d = nhan(a, y) if nhan else np.zeros(m)
        rz = np.where(np.cos(a) > 0, rt, rs)
        X.append(np.stack([np.sin(a) * (rx + d) + dx + tam[0], np.full(m, y), np.cos(a) * (rz + d) + dz + tam[1]], 1))
        sang_.append(1 + np.clip(d / .006, -1, 1) * .10)
    if gau:  # mép gập, đường may
        g0 = np.array([v[0][4] + tam[0], 0, v[0][5] + tam[1]])
        thu = lambda q, w, y: (q - g0) * (1 - w / v[0][1], 1, 1 - w / v[0][1]) + g0 + (0, y, 0)
        q = X[0]
        X[:1] = [thu(q, day_, gau), thu(q, day_, .001), q, thu(q, -.0006, gau), thu(q, .0012, gau + .003)]
        sang_[:1] = [np.full(m, .6), np.full(m, .7), np.ones(m), np.ones(m), np.full(m, .72)]
        # các hàng nằm dưới đường may bị nuốt thì bỏ
        giu = [i for i in range(len(X)) if i < 5 or X[i][0, 1] > X[4][0, 1] + .004]
        X, sang_ = [X[i] for i in giu], [sang_[i] for i in giu]
    n = len(X)
    F = [[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j] for i in range(n - 1) for j in range(m if cung is None else m - 1)]
    if dau:
        F += [list(range(m))[::-1], list(range((n - 1) * m, n * m))]
    X = np.concatenate(X)
    ban = v[:, 1].max()
    uv = np.stack([np.tile(a * ban, n), X[:, 1]], 1)
    return k.them(X, F, np.outer(np.concatenate(sang_), mau(c)), uv=uv, vong=TAU * ban if cung is None else 0)


# ===== ĐẦU =====
# Mắt nằm ngang xương "mat" (y 1.622), cằm 1.47, đỉnh 1.771. Mặt cắt ngang là bầu dục hơi vuông (mũ N).
N, GIUA_DAU = 2.25, np.array([0, 1.655, -.012])
#    y      nửa rộng  z trước  z giữa  z sau
SO_DAU = np.array([
    (1.470, .016, .066, .050, .030), (1.478, .036, .087, .044, .002), (1.495, .055, .095, .028, -.045), (1.515, .070, .094, .010, -.075),
    (1.540, .082, .094, .000, -.098), (1.570, .091, .096, -.005, -.112), (1.600, .097, .098, -.008, -.120), (1.622, .100, .098, -.010, -.125), (1.660, .104, .104, -.012, -.128)])
_ty = np.linspace(1.47, 1.66, 200)
_bang = np.stack([np.interp(_ty, SO_DAU[:, 0], SO_DAU[:, j]) for j in range(1, 5)], 1)
for _ in range(60):
    _bang[1:-1] = (_bang[:-2] + 2 * _bang[1:-1] + _bang[2:]) / 4


def cat_dau(y):
    """Nửa rộng, z trước, z giữa, z sau của đầu ở độ cao y."""
    y = np.asarray(y, float)
    a, zt, zg, zs = [np.interp(y, _ty, _bang[:, j]) for j in range(4)]
    f = np.clip(1 - np.clip((y - 1.66) / .111, 0, 1) ** 2.4, 0, 1) ** (1 / 2.4)
    return a * f, zg + (zt - zg) * f, zg, zg + (zs - zg) * f


def net_mat(x, y):
    """Nét mặt: độ nhô (mét) theo z, cộng lên mặt trước của đầu."""
    g = lambda x0, y0, sx, sy: np.exp(-((np.abs(x) - x0) / sx) ** 2 - ((y - y0) / sy) ** 2)
    song = np.interp(y, [1.557, 1.5615, 1.566, 1.572, 1.578, 1.590, 1.608, 1.625, 1.642, 1.66], [0, .010, .0195, .0232, .0236, .0180, .0110, .0060, .003, 0])
    be = np.interp(y, [1.56, 1.575, 1.60, 1.63, 1.66], [.0145, .0160, .0130, .0115, .015])
    d = song * np.exp(-(np.abs(x) / be) ** 2.6) + .0125 * g(.0195, 1.5715, .0072, .0075)
    d += -.0135 * g(.036, 1.626, .021, .0145) + .0085 * g(.040, 1.621, .0165, .0105)  # hốc mắt, mi mắt
    d += .0045 * g(.040, 1.652, .024, .0075) + .004 * g(.062, 1.588, .020, .017)  # xương mày, gò má
    d += .006 * g(0, 1.538, .034, .019) + .0058 * g(.006, 1.5425, .0165, .0046) + .0066 * g(0, 1.5285, .0175, .0052)  # môi
    d += -.0062 * np.exp(-(np.abs(x) / .026) ** 4 - ((y - 1.5355 - .05 * np.abs(x)) / .0022) ** 2) - .003 * g(.030, 1.537, .005, .006)  # khe miệng, khoé
    d += -.0034 * g(0, 1.5145, .02, .0055) + .0070 * g(0, 1.491, .021, .013) * np.clip((y - 1.470) / .016, 0, 1) - .0022 * g(0, 1.552, .0035, .005) - .002 * g(.035, 1.558, .006, .012)
    return d


def z_mat(x, y, them_=0.0):
    a, zt, zg, _ = cat_dau(y)
    s = np.clip(np.abs(x) / a, 0, 1)
    return zg + (zt - zg) * (1 - s ** N) ** (1 / N) + net_mat(x, y) + them_


k = Khoi("dau")
with k.theo("dau"), da(k):
    S = np.array([0, .045, .09, .14, .19, .25, .32, .40, .48, .57, .67, .78, .90])
    cot = [(q, 1) for q in S] + [(1, 0), (.93, -1), (.72, -1), (.40, -1), (0, -1)] + [(-q, -1) for q in (.40, .72, .93)] + [(-1, 0)] + [(-q, 1) for q in S[:0:-1]]
    Y = [1.4705, 1.478, 1.487, 1.497, 1.507, 1.515, 1.5215, 1.5265, 1.531, 1.5345, 1.5375, 1.5415, 1.546, 1.551, 1.557, 1.561, 1.565, 1.570, 1.576, 1.583, 1.591, 1.599, 1.607,
         1.613, 1.618, 1.623, 1.628, 1.633, 1.639, 1.646, 1.654, 1.663, 1.68, 1.70, 1.72, 1.74, 1.756, 1.767, 1.7705]
    V, C = [], []
    for y in Y:
        a, zt, zg, zs = cat_dau(y)
        for q, p in cot:
            c = (1 - abs(q) ** N) ** (1 / N)
            V.append((a * q, y, zg + (zt - zg) * c + float(net_mat(a * q, y)) * min(1, c * 2.5) if p >= 0 else zg - (zg - zs) * c))
    V = np.array(V)
    x, y = np.abs(V[:, 0]), V[:, 1]
    tr = V[:, 2] > .05
    g = lambda x0, y0, sx, sy: (np.exp(-((x - x0) / sx) ** 2 - ((y - y0) / sy) ** 2) * tr)[:, None]
    C = np.ones((len(V), 3))
    moi = (np.clip(1.6 - 1.6 * ((x / .0265) ** 2 + ((y - 1.5355) / np.where(y > 1.5355, .0125, .0135)) ** 2), 0, 1) * tr)[:, None]
    for w, c in ((g(.058, 1.578, .024, .02) * .5, (1, .86, .82)), (g(.0, 1.571, .02, .009) * .5, (1, .86, .82)), (moi, (.86, .50, .47)), (g(0, 1.5358, .023, .0018), (.36, .17, .16)),
                 (g(.0085, 1.5605, .0048, .0028), (.30, .17, .14)), (g(.038, 1.6365, .019, .0028) * .55, (.62, .45, .40)), (g(.036, 1.609, .018, .005) * .35, (.80, .66, .62))):
        C = C * (1 - w) + C * w * np.array(c)
    m = len(cot)
    k.them(V, [[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j] for i in range(len(Y) - 1) for j in range(m)] + [list(range(m))[::-1], list(range((len(Y) - 1) * m, len(Y) * m))], C)
    for s in (1, -1):  # tai: vành, rãnh, hõm và dái tai
        n, V, C = 11, [], []
        for r, nh, sg in ((.78, -.012, .85), (1.0, .004, 1), (.98, .009, 1.02), (.80, .009, .98), (.66, .002, .72), (.50, .006, .9), (.25, -.002, .5)):
            for i in range(n):
                b = i * TAU / n
                rong = .0215 * (1 + .22 * math.sin(b)) * r
                p = np.array([nh, math.sin(b) * .037 * r - (.001 if r < .6 else 0), -math.cos(b) * rong])
                q = xoay(0, s * .5, 0) @ (p * (s, 1, 1))
                V.append(q + (s * (.1035 + .004 * math.sin(b)), 1.619, -.030))
                C.append(mau(TRANG) * (sg, sg * .93, sg * .91))
        F = [[i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n] for i in range(6) for j in range(n)] + [list(range(6 * n, 7 * n))]
        k.them(V, [f[::-1] if s > 0 else f for f in F], np.array(C))
with k.theo(lambda V: {"dau": chuyen(V[:, 1], 1.36, 1.46), "nguc": 1 - chuyen(V[:, 1], 1.36, 1.46)}), da(k):
    ong_vai(k, [(1.28, .115, .085, .09), (1.33, .092, .068, .08, 0, -.006), (1.375, .060, .055, .062, 0, -.012), (1.42, .051, .049, .055, 0, -.013), (1.47, .052, .050, .054, 0, -.014), (1.53, .058, .05, .06, 0, -.02)], 16, 8,
            lambda a, y: .005 * np.exp(-((np.abs(np.where(a > PI, a - TAU, a)) - .42 - (y - 1.33) * 4) / .16) ** 2) * (y < 1.46))  # cơ cổ
xong(k, dam=.5, ao=.05)


def mat(ten, may=1.0, mi=False, hip=False):
    """Mắt hình hạnh nhân đặt ngay trên mi mắt của đầu: game bóp dẹt xương "mat" là thành nhắm. mi: mi cong; hip: mắt nheo của người già."""
    k = Khoi(ten)
    cao = (.0050, .0040) if hip else (.0088, .0064) if mi else (.0076, .0058)
    r_ = .0202
    tren = lambda u: 1.6225 + cao[0] * (1 - np.abs(u) ** 2.4) + .0012 * u
    duoi = lambda u: 1.6215 - cao[1] * (1 - np.abs(u) ** 2.0) + .0012 * u
    for s in (1, -1):
        x0 = .0395
        P = lambda u, y, d: np.stack([s * (x0 + r_ * u), y, z_mat(x0 + r_ * np.asarray(u), y, d)], -1)
        with k.theo("mat"):
            with k.chat("nhua"):
                u = np.linspace(-1, 1, 11)
                H = np.linspace(0, 1, 5)
                V = np.concatenate([P(u, duoi(u) + (tren(u) - duoi(u)) * h, .0016 + .0016 * math.sin(h * PI) * (1 - u * u)) for h in H])
                F = [[j * 11 + i, j * 11 + i + 1, (j + 1) * 11 + i + 1, (j + 1) * 11 + i] for j in range(4) for i in range(10)]
                F = [f for f in F if len({tuple(np.round(V[i], 6)) for i in f}) == 4 or True]
                sg = np.repeat([.95, 1, 1, .86, .5], 11)[:, None] * np.where(np.abs(np.tile(u, 5)) > .85, .8, 1)[:, None]
                k.them(V, F if s > 0 else [f[::-1] for f in F], mau("#ddd2c8") * sg)
                for r, c, d in ((.0084, "#2a1710", .0036), (.0066, "#4a2a18", .0040), (.0034, "#0a0606", .0044)):
                    b = np.linspace(0, TAU, 14, endpoint=False)
                    uu = np.r_[0, np.sin(b) * r / r_] - .02
                    yy = np.clip(np.r_[0, np.cos(b) * r] + 1.6222, duoi(uu) + .0002, tren(uu) - .0002)
                    F = [[0, i + 1, (i + 1) % 14 + 1] for i in range(14)]
                    k.them(P(uu, yy, d), F[::1] if s < 0 else [f[::-1] for f in F], c)
                k.cau("#ffffff", s * x0 + .0028, 1.6250, float(z_mat(x0, 1.625, .0047)), .0014, .0014, .0006, 1)
            with k.chat("phang"):
                u = np.linspace(-1.02, 1.06, 9)
                k.ong(DEN, P(u, tren(np.clip(u, -1, 1)), .0030), np.array([.0006, .0011, .0014, .0015, .0016, .0017, .0018, .0016, .0006]) * (1.25 if mi else 1), 5)
                k.ong("#6b4638", P(u, duoi(np.clip(u, -1, 1)), .0020), [.0003] + [.0007] * 7 + [.0003], 4)
                if mi:
                    for j in range(4):
                        u0 = .35 + j * .22
                        p = P(np.array([u0]), np.array([tren(min(u0, 1))]), .003)[0]
                        k.ong(DEN, [p, p + (s * .0022, .002, .004), p + (s * .005, .0062 - j * .0008, .0048)], [.0009, .0007, .0002], 3)
        with k.theo("dau"), k.o("toc"), k.chat("phang"):  # lông mày: dải dẹt thon về đuôi
            u = np.linspace(-1, 1, 8)
            yb = 1.6515 + .0042 * (1 - (u - .25) ** 2) - (.0025 * (u + 1) if hip else 0)
            w = np.array([.0022, .0040, .0046, .0045, .0040, .0032, .0022, .0006]) * may
            xb = x0 + .0265 * u
            V = np.concatenate([np.stack([s * xb, yb + w * q, z_mat(xb, yb + w * q, d)], 1) for q, d in ((-1, -.0005), (0, .0020), (1, -.0005))])
            F = [[j * 8 + i, j * 8 + i + 1, (j + 1) * 8 + i + 1, (j + 1) * 8 + i] for j in range(2) for i in range(7)]
            k.them(V, F if s > 0 else [f[::-1] for f in F], np.outer(np.tile([.8, 1, .9, 1, .85, 1, .9, 1], 3), [1, .95, .9]))
    k.xong(dam=0, dat=False, ao=.004)


mat("mat-nam", 1.0)
mat("mat-nu", .62, mi=True)
mat("mat-gia", 1.2, hip=True)


# ===== TÓC =====
def cach_dau(D):
    """Khoảng cách từ giữa đầu tới da đầu theo hướng D."""
    lo, hi = np.full(len(D), .02), np.full(len(D), .30)
    for _ in range(22):
        r = (lo + hi) / 2
        p = GIUA_DAU + D * r[:, None]
        a, zt, zg, zs = cat_dau(np.maximum(p[:, 1], 1.50))
        ben = np.where(p[:, 2] > zg, zt - zg, zg - zs)
        trong = (np.abs(p[:, 0]) / np.maximum(a, 1e-5)) ** N + (np.abs(p[:, 2] - zg) / np.maximum(ben, 1e-5)) ** N < 1
        trong &= p[:, 1] < 1.771
        lo, hi = np.where(trong, r, lo), np.where(trong, hi, r)
    return lo


def ep(P, cao):
    """Đặt các điểm P nằm trên da đầu, cách da một khoảng cao."""
    D = np.asarray(P, float) - GIUA_DAU
    D /= np.linalg.norm(D, axis=1, keepdims=True)
    return GIUA_DAU + D * (cach_dau(D) + np.asarray(cao))[:, None]


def cong_(diem, n):
    return muot(np.array(diem, float), n)


def lon(k, P, rong, day=.35, r=(.55, 1, .95, .12), c=None, ra=None):
    """Lọn tóc dẹt ôm theo đầu, sống giữa gồ lên, thon ở ngọn. rong: nửa bề ngang."""
    P = np.asarray(P, float)
    n = len(P)
    t = np.gradient(P, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9
    m = P - GIUA_DAU if ra is None else np.broadcast_to(np.array(ra, float), P.shape)
    m = m - t * (m * t).sum(1, keepdims=True)
    m = m / (np.linalg.norm(m, axis=1, keepdims=True) + 1e-9)
    b = np.cross(m, t)
    w = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(r)), r) * rong
    dang = ((1, -.15), (.55, .75), (0, 1), (-.55, .75), (-1, -.15), (0, -.6))
    V = np.stack([P + b * (w * u)[:, None] + m * (w * v * day)[:, None] for u, v in dang], 1).reshape(-1, 3)
    F = [[i * 6 + j, i * 6 + (j + 1) % 6, i * 6 + 6 + (j + 1) % 6, i * 6 + 6 + j] for i in range(n - 1) for j in range(6)] + [list(range(6))[::-1], list(range(n * 6 - 6, n * 6))]
    c = rng.uniform(.72, 1) if c is None else c
    if np.ndim(c):  # màu cụ thể (quai dép) thay cho độ sáng của tóc
        mau_goc = c
    else:
        sg = np.tile([.62, .95, 1.0, .86, .6, .5], n) * c
    k.them(V, F, np.outer(sg, (1, .97, .94)) if np.ndim(c) == 0 else np.tile(np.array([.8, .95, 1, .95, .8, .6]), n)[:, None] * mau_goc, uv=np.stack([np.tile([0, .3, .5, .7, 1, .5], n) * rong * 2, np.repeat(np.linspace(0, .12, n), 6)], 1))


# mép tóc: độ cao chân tóc theo góc quanh đầu (độ), trán, thái dương, tóc mai, trên tai, gáy
CHAN_TOC = ([0, 24, 40, 53, 66, 78, 90, 108, 122, 140, 180], [1.720, 1.718, 1.703, 1.668, 1.630, 1.628, 1.664, 1.660, 1.600, 1.545, 1.535])


def mu_toc(k, day=.010, ram=.0022, cot=40, sang_=1.0, hang=10):
    """Lớp tóc ôm da đầu từ xoáy xuống chân tóc, chẻ sợi theo cột."""
    ph = np.linspace(0, TAU, cot, endpoint=False)
    do = np.abs(np.degrees(np.where(ph > PI, ph - TAU, ph)))
    ye = np.interp(do, *CHAN_TOC) + rng.uniform(-.003, .003, cot)
    qe = np.where(ye > 1.66, np.arccos(np.clip((ye - 1.66) / .111, 0, 1)), PI / 2 + (1.66 - ye) / .111)
    lech = rng.uniform(-1, 1, cot) * ram
    V, C = [], []
    for i, t in enumerate(np.r_[np.linspace(.06, 1, hang), 1.0]):
        q = qe * t
        y = np.where(q < PI / 2, 1.66 + .111 * np.maximum(np.cos(q), 0), 1.66 - (q - PI / 2) * .111)
        r = np.where(q < PI / 2, np.sin(q), 1)
        D = np.stack([np.sin(ph) * r * .104, y - 1.655, np.cos(ph) * r * .116], 1)
        d = day * min(1, (1.03 - t) * 5) + lech * min(1, t * 3) if i < hang else np.full(cot, -.006)
        V.append(ep(D + GIUA_DAU, d))
        C.append(np.outer((.86 + lech / max(ram, 1e-6) * .13) * (.8 if i >= hang - 1 else 1) * sang_, (1, .97, .94)))
    m = len(V)
    F = [[(i + 1) * cot + j, (i + 1) * cot + (j + 1) % cot, i * cot + (j + 1) % cot, i * cot + j] for i in range(m - 1) for j in range(cot)] + [list(range(cot))]
    uv = np.stack([np.tile(ph * .11, m), np.repeat(np.linspace(0, .2, m), cot)], 1)
    k.them(np.concatenate(V), F, np.concatenate(C), uv=uv, vong=TAU * .11)


k = Khoi("toc-nam")  # rẽ ngôi lệch, mái chải ngang, hai bên cắt ngắn
with k.theo("dau"), toc(k):
    mu_toc(k, .008)
    for i in range(11):  # từ đường ngôi hất qua bên kia
        z = .088 - i * .017
        xe, ze = -.062 - .042 * min(1, i / 3), .098 - i * .021
        P = cong_([(.050, 1.75, z), (.010, 1.785, z + .012), (-.045, 1.76, (z + ze) / 2 + .012), (xe, 1.712 - .010 * min(i, 3), ze)], 7)
        lon(k, ep(P, [.006, .019, .023, .022, .018, .012, .006]), .0165)
    for i in range(6):  # bên ngắn của ngôi
        z = .080 - i * .024
        lon(k, ep(cong_([(.054, 1.75, z), (.085, 1.725, z - .004), (.104, 1.680, z - .014)], 5), [.006, .013, .012, .009, .004]), .015)
    for i in range(5):  # xoáy và gáy
        a = PI + (i - 2) * .42
        lon(k, ep(cong_([(0, 1.77, -.06), (math.sin(a) * .08, 1.72, math.cos(a) * .11), (math.sin(a) * .09, 1.64, math.cos(a) * .12)], 5), [.012, .016, .014, .010, .004]), .021)
xong(k, ao=.03)


def nu(k, mai=True, buoc=False):
    """Tóc nữ rẽ ngôi giữa, vuốt qua thái dương ra sau tai. buoc: vuốt cả về chỗ buộc sau gáy."""
    mu_toc(k, .008)
    for s in (1, -1):
        for i in range(7):
            z = .092 - i * .024
            sau = min(1, i / 4)
            if i == 0:
                D = [(s * .003, 1.725, .10), (s * .045, 1.722, .092), (s * .086, 1.678, .052), (s * .104, 1.660, -.005), (s * .098, 1.625, -.075)]
            else:
                D = [(s * .003, 1.775, z), (s * .055, 1.76, z - .004), (s * .098, 1.70 - .01 * sau, z * .7 - .015), (s * .102, 1.66, -.045 - .03 * sau), (s * (.085 - .05 * sau), 1.615, -.10 - .03 * sau)]
            lon(k, ep(cong_(D, 7), [.005, .011, .013, .013, .013, .012, .008]), .0175, r=(.6, 1, 1, .5))
        if mai:  # vài sợi tơ trước tai
            lon(k, cong_([(s * .099, 1.672, .035), (s * .106, 1.62, .030), (s * .098, 1.565, .034)], 5), .005, r=(.6, 1, .6, .1))


def buoc_no(k, c, x, y, z, r=.02, ry=0):
    with k.tai(x, y, z, ry=ry), k.chat("vai"):
        for q in (1, -1):
            k.la(c, (0, 0, 0), (q, .25, .1), r * 2.2, r * 1.5, tron(c, "#ffffff", .15), .25, len_=(0, .3, 1), dot=3).la(c, (0, 0, 0), (q * .5, -1, .1), r * 2, r * .7, None, .1, len_=(0, .2, 1), dot=2)
        k.cau(c, 0, 0, .002, r * .35, r * .4, r * .3, 1)


k = Khoi("toc-dai")
with k.theo(w_toc), toc(k):
    nu(k)
    # suối tóc sau lưng: tấm cong hai lớp, mép ôm vào gáy
    m, n = 17, 11
    B, V, C = np.linspace(-1, 1, m), [], []
    chi_ = rng.uniform(-1, 1, m)
    for lop in (0, 1):
        for h in np.linspace(0, 1, n):
            y = 1.70 - .66 * h
            r = np.interp(h, [0, .15, .35, .6, 1], [.108, .118, .112, .112, .088])
            zs = np.interp(h, [0, .15, .35, .6, 1], [.128, .146, .140, .152, .150])
            for u, q in zip(B, chi_):
                d = 1 - .10 * abs(u) ** 6 - lop * .16
                V.append((math.sin(u * 1.45) * r * d, y - (.03 * (1 - q) * h ** 4), -math.cos(u * 1.45) * (zs - .035) * d - .035 + q * .0035 * (1 - lop) + .004 * math.sin(h * 9 + u * 3)))
                C.append(np.array((1, .97, .94)) * (.84 + .15 * q) * (1 - .5 * lop))
    F = []
    for lop in (0, 1):
        for i in range(n - 1):
            for j in range(m - 1):
                f = [a_ + lop * n * m for a_ in (i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j)]
                F.append(f if not lop else f[::-1])
    F += [[(n - 1) * m + j, (n - 1) * m + j + 1, 2 * n * m - m + j + 1, 2 * n * m - m + j] for j in range(m - 1)]
    k.them(V, F, np.array(C), uv=np.stack([np.tile(B * .15, 2 * n), np.array(V)[:, 1]], 1))
    for i in range(7):  # ngọn tóc so le
        x = -.075 + i * .025
        lon(k, cong_([(x, 1.40, -.128), (x, 1.22, -.172 + abs(x) * .35), (x, 1.02 - .015 * (i % 3), -.182 + abs(x) * .4)], 6), .016, r=(.05, .9, .95, .12), ra=(0, 0, -1))
xong(k, ao=.04)
k = Khoi("toc-mai")  # chỉ mái và tóc ôm đầu, để đội khăn
with k.theo("dau"), toc(k):
    nu(k)
xong(k, ao=.03)
k = Khoi("toc-bui")
with k.theo("dau"), toc(k):
    nu(k)
    k.cau("#a89c94", 0, 1.632, -.158, .040, .040, .026, 2)
    for v, R in ((0, .036), (1, .020)):  # búi cuốn xoắn ốc
        for i in range(7 - 2 * v):
            a = i * TAU / (7 - 2 * v)
            lon(k, [(math.sin(a + t * 1.5) * R * (1.12 - .25 * t), 1.632 + math.cos(a + t * 1.5) * R * (1.12 - .25 * t), -.160 - .016 * v - .016 * math.sin(t * 2.4)) for t in np.linspace(0, 1, 5)], .0125, .6, (.4, 1, 1, .4), ra=(0, 0, -1))
with k.theo("dau"), k.chat("vang"):
    k.ong("#e8b02c", [(-.075, 1.668, -.178), (.070, 1.602, -.178)], [.0028, .0014], 5)
    with k.chat("ngoc"):
        k.cau("#b8322c", -.078, 1.670, -.178, .0085, muc=2)
xong(k, ao=.03)
k = Khoi("toc-be")  # bé gái: hai chỏm buộc nơ
with k.theo("dau"), toc(k):
    nu(k)
    for s in (1, -1):
        for j in range(5):
            a = j * TAU / 5
            q = np.array([math.cos(a) * .013, 0, math.sin(a) * .013])
            lon(k, cong_([(s * .098, 1.715, -.05), np.array((s * .148, 1.722, -.055)) + q, np.array((s * .172, 1.65, -.055)) + q * 1.5, np.array((s * .160, 1.565 + .01 * (j % 2), -.045)) + q * .7], 7), .014, .7, (.5, 1.1, 1, .1), ra=q + (s * .004, 0, 0))
with k.theo("dau"):
    for s in (1, -1):
        buoc_no(k, "#e2557a", s * .112, 1.728, -.036, .02, s * .7)
xong(k, ao=.03)
k = Khoi("rau")
with k.theo("dau"), toc(k):
    for i in range(11):  # râu cằm dài, thưa dần
        s = (i - 5) / 5
        lon(k, cong_([(s * .040, 1.505 - .012 * (1 - abs(s)), .100 - abs(s) * .022), (s * .036, 1.44, .116 - abs(s) * .014), (s * .014, 1.335 + abs(s) * .05, .118)], 6), .0085, .6, (.5, 1, .8, .05), ra=(s * .5, 0, 1))
    for s in (1, -1):  # ria
        for j in range(3):
            xj = .004 + j * .007
            lon(k, [(s * x, y, float(z_mat(np.array(min(x, .05)), y, .003))) for x, y in cong_([(xj, 1.5525), (xj + .017, 1.547 - j * .001), (.040 + j * .002, 1.523 - j * .005)], 5)], .0042, .5, (.6, 1, .7, .05), ra=(s * .3, 0, 1))
xong(k, ao=.03)

# ===== MŨ, KHĂN =====
def vua_dau(k):
    """Thu các mũ vẽ theo đầu búp bê cũ về đúng cỡ đầu người kèm tóc."""
    return k.tai(0, .8366, .0052, s=.49)


def vom(k, c, mep, day=.02, cot=36, hang=9, nhan=None, mep_day=.006):
    """Vỏ mũ, khăn trùm ôm đầu. mep: (độ quanh đầu, độ cao mép); day: cách da đầu; nhan(góc, t) -> mét."""
    ph = np.linspace(0, TAU, cot, endpoint=False)
    do = np.abs(np.degrees(np.where(ph > PI, ph - TAU, ph)))
    ye = np.interp(do, *mep)
    qe = np.where(ye > 1.66, np.arccos(np.clip((ye - 1.66) / .111, 0, 1)), PI / 2 + (1.66 - ye) / .111)
    V, C = [], []
    for i, t in enumerate(np.r_[np.linspace(.07, 1, hang), 1.0]):
        q = qe * t
        y = np.where(q < PI / 2, 1.66 + .111 * np.maximum(np.cos(q), 0), 1.66 - (q - PI / 2) * .111)
        r = np.where(q < PI / 2, np.sin(q), 1)
        d = nhan(np.where(ph > PI, ph - TAU, ph), t) if nhan else np.zeros(cot)
        V.append(ep(np.stack([np.sin(ph) * r * .104, y, np.cos(ph) * r * .116 - .012], 1), day + d - (mep_day if i == hang else 0)))
        C.append(np.outer((1 + np.clip(d / .006, -1, 1) * .12) * (.55 if i == hang else 1), mau(c)))
    m = len(V)
    F = [[(i + 1) * cot + j, (i + 1) * cot + (j + 1) % cot, i * cot + (j + 1) % cot, i * cot + j] for i in range(m - 1) for j in range(cot)] + [list(range(cot))]
    k.them(np.concatenate(V), F, np.concatenate(C), uv=np.stack([np.tile(ph * .13, m), np.repeat(np.linspace(0, .22, m), cot)], 1), vong=TAU * .13)


k = Khoi("mu-non")  # nón lá: lá xếp nan quạt trên 16 vành tre, chằm chỉ cước, vành cái ở mép
with k.theo("dau"), k.tai(0, 1.69, -.005, rx=-.07):
    R, H, n, so = .262, .215, 40, 15
    ban = lambda t: R * (1 - t) ** .97 + .003
    V, C, a = [], [], np.arange(n) * TAU / n
    for i, t in enumerate(np.linspace(0, 1, so)):
        go = .0012 * (np.arange(n) % 2)  # mép lá chồng nhau
        V.append(np.stack([np.sin(a) * (ban(t) + go), np.full(n, H * t), np.cos(a) * (ban(t) + go)], 1))
        la_ = np.array([.90, 1.0, .95, 1.04])[np.arange(n) % 4] * (1 if i % 2 else .86)
        C.append(np.outer(la_, mau("#e6d5a0")))
    luoi_ = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(so - 1) for j in range(n)]
    with k.chat("phang"):
        k.them(np.concatenate(V), luoi_, np.concatenate(C))
        T = np.concatenate(V) * (.985, 1, .985) - (0, .004, 0)  # lòng nón, thấy vành tre
        k.them(T, [f[::-1] for f in luoi_], np.concatenate([np.outer(np.full(n, 1 if i % 2 else .6), mau("#cdb277")) for i in range(so)]))
        with k.chi("gan"):
            for i in range(2, 14, 4):  # mũi chằm
                t = (i + .5) / 14
                k.vanh("#c9b67c", 0, H * t, 0, ban(t) + .0008, .0007, canh=20, ngang=3)
    with k.chat("go-tron"):
        k.vanh("#b98f4a", 0, 0, 0, R, .0045, canh=24, ngang=5)
        k.tien("#a98444", [(H - .012, .012), (H + .003, .007), (H + .009, .002)], 8)
    k.vanh("#cdb277", 0, .062, 0, .112, .005, canh=16, ngang=4)  # vòng rế ôm đầu
xong(k, dam=.4, ao=.05)
k = Khoi("phu-quai-non")
with k.theo("dau"), mang(k, "phu"):
    for s in (1, -1):
        lon(k, cong_([(s * .158, 1.775, .0), (s * .118, 1.66, .018), (s * .096, 1.54, .030), (s * .050, 1.478, .052), (0, 1.462, .062)], 9), .009, .12, (1, 1, 1, 1), 1)
k.xong(dam=0, dat=False)

k = Khoi("mu-khan-dong")  # khăn đóng: nhiều lớp quấn, trước trán xếp chữ nhân
with k.theo("dau"), mang(k, "mu"):
    def lop(a, y):
        a = np.where(a > PI, a - TAU, a)
        return .0065 * np.abs(np.sin((y - 1.70 + .030 * np.exp(-(a / .55) ** 2) * (1 - np.abs(a) / 2)) / .0145 * PI)) ** .6
    ong_vai(k, [(1.692, .117, .124, .126, 0, -.012), (1.72, .121, .128, .130, 0, -.012), (1.76, .121, .127, .130, 0, -.014), (1.788, .114, .119, .122, 0, -.016)], 36, 19, lop, gau=.012)
    ong_vai(k, [(1.770, .098, .100, .104, 0, -.016), (1.788, .116, .121, .124, 0, -.016)], 30, 2, c="#d8d8d8")
    k.tien("#8c8c8c", [(1.76, .1, .102, 0, -.016), (1.772, .1, .102, 0, -.016)], 14)
xong(k, ao=.04)


def khan_van(k, R, r, y, z, rx, xoan=9, n=40, m=10):
    """Vành khăn vấn: ống vải xoắn quấn quanh đầu, phía sau thon."""
    a, b = np.meshgrid(np.arange(n) * TAU / n, np.arange(m) * TAU / m, indexing="ij")
    song = np.cos(a * xoan + b * 1.0)
    r2 = r * (.80 + .20 * np.cos(a)) + .0028 * np.abs(song) ** .5 * np.sign(song)
    V = np.stack([(R + r2 * np.cos(b)) * np.sin(a), r2 * np.sin(b) * 1.15, (R * 1.07 + r2 * np.cos(b)) * np.cos(a)], -1).reshape(-1, 3) @ xoay(rx).T + (0, y, z)
    k.them(V, [[i * m + j, (i + 1) % n * m + j, (i + 1) % n * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(n) for j in range(m)], np.outer(.93 + .09 * song.ravel(), mau(TRANG)), uv=np.stack([a.ravel() * R, b.ravel() * r], 1))


k = Khoi("mu-man")
with k.theo("dau"):
    with mang(k, "mu"):
        khan_van(k, .112, .024, 1.728, -.018, -.42)
        khan_van(k, .118, .017, 1.763, -.024, -.42, 7)
    with k.chat("ngoc"):
        for i in range(9):
            a = (i - 4) * .30
            k.cau("#f6ecd0", math.sin(a) * .131, 1.7755 + .052 * math.cos(a), math.cos(a) * .117 - .012, .0062, muc=1)
xong(k, ao=.04)
k = Khoi("mu-mo-qua")  # khăn vuông gấp chéo, mỏ nhọn trước trán, hai đuôi thắt sau gáy
with k.theo("dau"), mang(k, "mu"):
    vom(k, TRANG, ([0, 14, 30, 50, 70, 95, 120, 150, 180], [1.752, 1.738, 1.712, 1.672, 1.622, 1.578, 1.552, 1.535, 1.528]), .020, 40, 11,
        lambda a, t: .0035 * np.sin(np.abs(a) * 5 + t * 9) * t + .020 * np.exp(-(a / .20) ** 2) * np.clip(t * 1.6 - .6, 0, 1))
    k.la(TRANG, (0, 1.782, .085), (0, -.28, 1), .062, .05, "#cfcfcf", .15, len_=(0, 1, .2), dot=4)
    for s in (1, -1):
        lon(k, cong_([(s * .004, 1.545, -.142), (s * .032, 1.50, -.165), (s * (.046 + .008 * s), 1.41 - .02 * s, -.168)], 5), .017, .22, (.4, .9, 1.1, .5), 1, ra=(0, 0, -1))
    k.cau(TRANG, 0, 1.547, -.146, .017, .013, .011)
xong(k, ao=.04)
k = Khoi("mu-pieu")  # khăn piêu Thái: gập phẳng trên đỉnh, hai cánh rủ, đầu khăn thêu, cút piêu
SOC = ("#b8325c", "#d9a02c", "#2f7d44", "#c2402c", "#efe8d6")
with k.theo("dau"):
    with mang(k, "mu"):
        vom(k, TRANG, ([0, 40, 70, 95, 130, 180], [1.726, 1.712, 1.662, 1.600, 1.560, 1.545]), .019, 36, 9, lambda a, t: .0025 * np.sin(a * 4 + t * 7) * t)
        for s in (1, -1):
            ong_vai(k, [(1.50, .008, .058, .062, s * .134, -.02), (1.58, .010, .060, .064, s * .136, -.02), (1.68, .012, .064, .068, s * .130, -.02), (1.76, .012, .062, .066, s * .105, -.02), (1.80, .010, .052, .056, s * .072, -.02)], 12, 8, dau=True)
        k.hop(TRANG, 0, 1.798, .012, .165, .009, .135, rx=.10, vat=.005)
    with k.chat("vai"):
        for i in range(9):
            k.hop(SOC[i % 5], -.068 + i * .017, 1.794, .0815, .0145, .021, .006, rx=.10, vat=.002)
        for s in (1, -1):
            for i, c in enumerate(SOC):
                k.hop(c, s * .1425, 1.566 - i * .012, -.021, .006, .0085, .121, vat=.002)
            for i in range(6):
                z = -.072 + i * .021
                k.cau(SOC[i % 5], s * .134, 1.496, z, .0075, muc=1).ong(SOC[i % 5], [(s * .134, 1.495, z), (s * .134, 1.462, z)], [.0035, .005], 4)
xong(k, ao=.04)
k = Khoi("mu-bao-hiem")  # mũ nửa đầu: vỏ sơn bóng, viền cao su, lưỡi, quai và khoá
with k.theo("dau"):
    MEP = ([0, 45, 75, 105, 140, 180], [1.706, 1.698, 1.672, 1.664, 1.640, 1.630])
    with mang(k, "mu", "nhua", 1):
        vom(k, TRANG, MEP, .036, 36, 10, mep_day=.012)
        ong_vai(k, [(1.699, .100, .150, .1, 0, .030), (1.7035, .105, .155, .1, 0, .030), (1.712, .096, .140, .1, 0, .026)], 15, None, cung=(-1.15, 1.15))
    with k.chat("cao-su"):
        ph = np.linspace(0, TAU, 25)
        do = np.abs(np.degrees(np.where(ph > PI, ph - TAU, ph)))
        P = ep(np.stack([np.sin(ph) * .104, np.interp(do, *MEP), np.cos(ph) * .116 - .012], 1), .034)
        k.ong("#17181b", P, .0052, 5)
        for s in (1, -1):
            lon(k, cong_([(s * .134, 1.68, .012), (s * .108, 1.57, .022), (s * .055, 1.478, .050), (0, 1.458, .060)], 7), .008, .18, (1, 1, 1, 1), mau("#1b1c1f"))
        for i in (-1, 0, 1):  # khe thoáng gió
            k.hop("#17181b", i * .035, 1.795 - abs(i) * .004, .062, .008, .006, .035, rx=.45, rz=-i * .3, vat=.002)
    k.hop("#2a2c30", .03, 1.462, .066, .026, .013, .007, rz=.35, vat=.002)
xong(k, ao=.05)
k = Khoi("mu-canh-chuon")  # mũ ông Táo
with k.theo("dau"), vua_dau(k):
    k.tien("#1c1820", [(1.755, .272, .262, 0, -.02), (1.86, .27, .26, 0, -.02), (1.94, .24, .22, 0, -.03), (1.97, .15, .14, 0, -.05)], 20)
    k.tien("#1c1820", [(1.9, .17, .1, 0, -.12), (2.1, .16, .09, 0, -.13), (2.17, .1, .06, 0, -.13)], 16)
    for s in (1, -1):
        k.la("#1c1820", (s * .24, 1.83, -.12), (s, .1, 0), .52, .15, "#3a3340", 0, len_=(0, 0, 1), dot=6)
        k.cau("#ffc933", s * .74, 1.885, -.12, .035).ong("#ffc933", [(s * .24, 1.83, -.115), (s * .72, 1.88, -.115)], .008, 4)
    k.cau("#ffc933", 0, 1.86, .245, .05, .05, .02).cau("#e8302a", 0, 1.86, .262, .022, muc=2)
    k.vanh("#ffc933", 0, 1.775, -.02, .272, .013, canh=24, ngang=5)
xong(k)

# ===== THÂN ÁO =====
_than = [None]


def than(k, eo=.150, hong_=(.198, .145), day=.82, nep=1.0, ng=0.0, cung=None, tren=1.40, them_=0.0, ny=18):
    """Thân áo từ gấu tới cổ: ngực, eo, vai xuôi; nếp kéo ở nách, nếp dồn ở eo, gấu rủ. ng: độ nhô của ngực nữ."""
    v = [(day, hong_[0], hong_[1] * .97, hong_[1]), (.9, .186, .134, .136), (1.0, eo, eo * .84, eo * .80), (1.1, eo + (.186 - eo) * .62, .130, .126), (1.19, .188, .138, .130), (1.255, .200, .126, .124),
         (1.303, .194, .102, .112), (1.338, .150, .084, .098, 0, -.006), (1.375, .086, .068, .080, 0, -.012), (1.400, .062, .059, .067, 0, -.012)]
    v = [q for q in [(y, a + .006 + them_, b + .006 + them_, c + .006 + them_, *(d or (0, 0))) for y, a, b, c, *d in v] if q[0] <= tren]

    def nhan(a, y):
        a = np.where(a > PI, a - TAU, a)
        d = .0042 * np.exp(-((y - .985) / .075) ** 2) * np.sin(y * 105 + 3 * np.abs(a)) * np.abs(np.sin(a)) ** .7
        d += .0060 * np.clip((1.0 - y) / .16, 0, 1) * np.cos(6 * a + 1.4 * np.sin(2 * a))
        d += .0036 * np.exp(-((y - 1.19) / .065) ** 2) * np.sin(y * 85 - 7 * np.abs(np.sin(a)))
        d = d * nep + (.007 + ng) * np.exp(-((np.abs(a) - .55) / .36) ** 2 - ((y - 1.165) / .055) ** 2)
        return d
    _than[0] = muot([(*q[:4], q[5]) for q in v], 80), nhan
    return ong_vai(k, v, 32 if cung is None else 27, ny, nhan, gau=.018, cung=cung)


def tren_than(a, y, d=.002):
    """Điểm trên mặt áo ở góc a (0 là chính giữa ngực), nhô ra d."""
    T, nhan = _than[0]
    rx, rt, rs, dz = [float(np.interp(y, T[:, 0], T[:, j])) for j in (1, 2, 3, 4)]
    e = float(nhan(np.array([a]), y)[0]) + d
    return np.array([math.sin(a) * (rx + e), y, math.cos(a) * ((rt if math.cos(a) > 0 else rs) + e) + dz])


def z_than(y, x=0):
    rx = float(np.interp(y, _than[0][0][:, 0], _than[0][0][:, 1]))
    return float(tren_than(math.asin(max(-1, min(1, x / rx))), y, .001)[2])


def dai_vai(k, c, D, rong, day=.0022):
    """Dải vải (nẹp, viền, dây) nằm sát trên áo, đi qua các điểm D, bám cả theo nếp."""
    D = np.asarray(D, float)
    dz = np.interp(D[:, 1], _than[0][0][:, 0], _than[0][0][:, 4])
    t = np.gradient(D, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9
    m = np.stack([D[:, 0], 0 * dz, D[:, 2] - dz], 1)
    b = np.cross(m / np.linalg.norm(m, axis=1, keepdims=True), t)
    V = []
    for p, q, z0 in zip(D, b, dz):
        for u, d in ((-1, .0005), (-.88, day), (0, day), (.88, day), (1, .0005)):
            e = p + q * u * rong
            a = math.atan2(e[0] / float(np.interp(e[1], _than[0][0][:, 0], _than[0][0][:, 1])), (e[2] - z0) / float(np.interp(e[1], _than[0][0][:, 0], _than[0][0][:, 2])))
            V.append(tren_than(a, min(e[1], 1.399), d + .0015))
    F = [[j * 5 + i, j * 5 + i + 1, j * 5 + 6 + i, j * 5 + 5 + i] for j in range(len(D) - 1) for i in range(4)]
    return k.them(V, F, c)


def nut(k, c, x, y, r=.0075):
    z = z_than(y, x)
    k.cau(c, x, y, z + .003, r, r, r * .45, 1)


def co_dung(k, c=TRANG, r=0.0, cung=(.10, TAU - .10)):
    ong_vai(k, [(1.380, .080 + r, .070 + r, .080 + r, 0, -.012), (1.402, .067 + r, .064 + r, .069 + r, 0, -.012), (1.434, .0635 + r, .063 + r, .066 + r, 0, -.012)], 24, 4, c=c, cung=cung)
    ong_vai(k, [(1.402, .064 + r, .062 + r, .066 + r, 0, -.012), (1.434, .0625 + r, .062 + r, .065 + r, 0, -.012)], 24, 2, c="#9a9a9a", cung=cung)


def co_be(k, c=TRANG):
    """Cổ bẻ áo sơ mi: chân cổ và lá cổ gập xuống, hở ở trước."""
    ong_vai(k, [(1.376, .098, .094, .092, 0, -.010), (1.398, .080, .078, .081, 0, -.012), (1.424, .065, .063, .068, 0, -.012)], 24, 4, lambda a, y: .010 * np.exp(-((np.minimum(a, TAU - a) - .30) / .22) ** 2) * (y < 1.394), c=c, cung=(.20, TAU - .20))
    ong_vai(k, [(1.384, .067, .063, .069, 0, -.012), (1.423, .063, .061, .066, 0, -.012)], 20, 2, c="#8c8c8c", cung=(.24, TAU - .24))


def hoa_theu(k, x, y, z, s=.03, c=TRANG):
    """Bông thêu nổi mỏng: năm cánh và hai lá."""
    for i in range(5):
        a = i * TAU / 5 + x * 40
        k.cau(c, x + math.cos(a) * s * .5, y + math.sin(a) * s * .5, z, s * .36, s * .24, .0016, 1, xoay_=(0, 0, a))
    k.cau("#a8a8a8", x, y, z + .001, s * .17, s * .17, .002, 1)
    for q in (1, -1):
        k.cau("#cccccc", x + q * s * 1.05, y - s * .55, z, s * .42, s * .13, .0014, 1, xoay_=(0, 0, q * .6))


def tui(k, x, y, w, h, c="#ececec", nap=True):
    """Túi may ngoài ôm theo thân."""
    U, H = np.linspace(-1, 1, 5), np.linspace(-1, 1, 4)
    V = [(x + u * w / 2, y + q * h / 2, z_than(y + q * h / 2, x + u * w / 2) + (.0045 if abs(u) < 1 and abs(q) < 1 else .001)) for q in H for u in U]
    k.them(V, [[j * 5 + i, j * 5 + i + 1, j * 5 + i + 6, j * 5 + i + 5] for j in range(3) for i in range(4)], c)
    if nap:
        dai_vai(k, "#d2d2d2", [(x + u * w / 2, y + h * .42, z_than(y + h * .42, x + u * w / 2) + .004) for u in U], h * .10)


giua = lambda y0, y1, n=9, d=.0025, a=0.0: [tren_than(a, y, d) for y in np.linspace(y0, y1, n)]

k = Khoi("ao-thun")  # áo cộc, áo sơ mi hiện đại
with k.theo(w_ao):
    with mang(k, "ao"):
        than(k, .168, (.200, .148), .78)
        co_be(k)
        dai_vai(k, "#efefef", giua(1.365, .79, 12), .014)
        tui(k, .085, 1.175, .078, .088)
    with k.chat("nhua"):
        for y in (1.33, 1.24, 1.15, 1.06, .97, .88):
            nut(k, "#efe9da", 0, y, .0065)
xong(k)
k = Khoi("ao-ba-ba")
with k.theo(w_ao):
    with mang(k, "ao"):
        than(k, .160, (.224, .176), .66, ng=.006, them_=.004)
        for s in (1, -1):
            tui(k, s * .095, .79, .105, .115)
            dai_vai(k, "#e6e6e6", giua(1.35, .67, 12, .002, s * .05), .009)
    with mang(k, "phu"):
        ong_vai(k, [(1.380, .083, .071, .081, 0, -.012), (1.395, .071, .066, .073, 0, -.012), (1.405, .062, .060, .066, 0, -.012)], 24, 3)
        for i in range(6):
            nut(k, TRANG, .0, 1.33 - i * .105, .0075)
xong(k)
k = Khoi("ao-ngu-than")
with k.theo(w_than):
    with mang(k, "ao"):
        than(k, .172, (.205, .150), .88)
        co_dung(k)
        VAT = [(.0, 1.385), (-.22, 1.345), (-.55, 1.295), (-.95, 1.235), (-1.25, 1.15), (-1.35, 1.05), (-1.38, .96), (-1.40, .89)]  # đường vạt cài sang nách phải
        dai_vai(k, "#cfcfcf", [tren_than(a, y, .0025) for a, y in muot(VAT, 14)], .008)
    with k.chat("vai"):
        ong_vai(k, [(1.42, .0605, .059, .063, 0, -.012), (1.441, .060, .0585, .0625, 0, -.012)], 24, 2, cung=(.08, TAU - .08), c="#f1ece0")
    with k.o("phu"), k.chat("vang"):
        for a, y in ((-.04, 1.405), (-.42, 1.318), (-1.05, 1.21), (-1.34, 1.07), (-1.39, .93)):
            p = tren_than(a, min(y, 1.39), .006)
            k.cau(TRANG, *p, .0085, muc=1)
    with mang(k, "phu"):
        for a, y in ((.42, 1.15), (-.42, 1.10), (.35, .97), (-.40, .93)):  # hoa văn chữ thọ tròn dệt chìm
            p = tren_than(a, y, .003)
            k.vanh(TRANG, *p, .030, .0014, rx=PI / 2, ry=a * .9, canh=14, ngang=3)
            k.cau(TRANG, *p, .009, .009, .0016, 1, xoay_=(0, a * .9, 0))
xong(k)
k = Khoi("ao-dai")
with k.theo(w_than):
    with mang(k, "ao"):
        than(k, .136, (.186, .136), .86, .55, ng=.016)
        co_dung(k)
        dai_vai(k, "#dcdcdc", [tren_than(a, y, .002) for a, y in muot([(-.05, 1.38), (-.5, 1.30), (-1.0, 1.23), (-1.35, 1.12), (-1.42, 1.0), (-1.45, .88)], 12)], .003)
    with mang(k, "phu"):
        ong_vai(k, [(1.430, .0645, .064, .067, 0, -.012), (1.436, .0645, .064, .067, 0, -.012)], 24, 2, cung=(.10, TAU - .10))
        for x, y, s in ((-.06, 1.25, .022), (.05, 1.215, .019), (-.02, 1.16, .018), (.07, 1.12, .015), (.02, 1.07, .015)):
            hoa_theu(k, x, y, z_than(y, x) + .001, s)
xong(k)
k = Khoi("ao-tu-than")
with k.theo(w_than):
    with mang(k, "phu"):  # yếm cổ xây
        than(k, .140, (.186, .136), .88, .5, ng=.014, cung=(-1.25, 1.25), tren=1.35, them_=-.006, ny=13)
        ong_vai(k, [(1.33, .11, .086, .09, 0, -.006), (1.375, .068, .064, .072, 0, -.012), (1.386, .062, .060, .066, 0, -.012)], 20, 4)
    with mang(k, "ao"):  # áo mở phía trước
        than(k, .150, (.196, .146), .88, .8, ng=.012, cung=(.50, TAU - .50), tren=1.38)
        for s in (1, -1):
            dai_vai(k, "#d2d2d2", [tren_than(s * (.50 + .05 * (y > 1.33)), y, .002) for y in np.linspace(1.37, .89, 11)], .010)
    with da(k):
        ong_vai(k, [(1.24, .182, .112, .11), (1.30, .165, .098, .105), (1.345, .116, .080, .09, 0, -.006), (1.385, .062, .058, .064, 0, -.012)], 18, 5)
    with mang(k, "dai"):  # thắt lưng lụa quấn, nút buộc
        ong_vai(k, [(.945, .172, .138, .130), (.98, .166, .134, .126), (1.02, .162, .130, .122), (1.05, .163, .130, .122)], 32, 10, lambda a, y: .0035 * np.sin(y * 210 + 1.2 * np.sin(a * 2)), gau=.006)
        k.cau(TRANG, .03, .995, .146, .020, .017, .013, 2)
        for s in (1, -1):
            lon(k, [(.03 + s * .008, .998, .150), (.03 + s * .034, 1.012, .158), (.03 + s * .046, .990, .154), (.03 + s * .012, .990, .150)], .011, .3, (.6, 1, 1, .6), 1, ra=(0, 0, 1))
xong(k)
k = Khoi("phu-dai-lung")  # hai dải lụa buông trước váy
with k.theo(w_ta("truoc")), mang(k, "dai"):
    for s, L in ((1, .56), (-1, .46)):
        for lop in (0, 1):  # hai mặt sát nhau, có nếp dọc
            t, m = np.linspace(0, 1, 11), 5
            V = [(.03 + s * (.012 + .05 * q) + u * (.018 + .014 * q), .985 - L * q, .155 + .135 * q + .010 * math.sin(q * 9 + s) + .004 * math.cos(u * 4 + s) - .003 * lop) for q in t for u in np.linspace(-1, 1, m)]
            F = [[j * m + i + 1, j * m + i, j * m + m + i, j * m + m + i + 1] for j in range(10) for i in range(m - 1)]
            k.them(V, [f if lop else f[::-1] for f in F], np.outer(np.tile([.86, 1, .92, 1, .86], 11), np.ones(3)))
k.xong(dam=0, dat=False)
k = Khoi("ao-thai")  # áo cóm: ngắn, bó, hai hàng cúc bướm bạc
with k.theo(w_than):
    with mang(k, "ao"):
        than(k, .140, (.176, .132), .93, .5, ng=.015)
        co_dung(k)
    with mang(k, "dai"):
        ong_vai(k, [(.895, .186, .140, .140), (.93, .180, .138, .136), (.965, .166, .134, .126), (1.0, .156, .128, .120)], 32, 9, lambda a, y: .003 * np.sin(y * 230 + np.sin(a * 2)), gau=.006)
    with k.chat("thep"):
        for i in range(7):
            y = 1.345 - i * .050
            z = z_than(y) + .003
            for s in (1, -1):
                k.cau("#e2e6ea", s * .015, y + .005, z, .013, .007, .0025, 1, xoay_=(0, 0, s * .5)).cau("#cfd5da", s * .012, y - .006, z, .009, .005, .0025, 1)
            k.cau("#f4f6f8", 0, y, z + .002, .004, muc=1)
        q = np.linspace(-.5 * PI, .5 * PI, 15)
        k.ong("#dfe3e8", [(math.sin(a) * .082, 1.374 - .052 * math.cos(a), .038 + .062 * math.cos(a)) for a in q], .004, 6)
xong(k)


# ===== TAY =====
def ban_tay(k, i, s):
    """Bàn tay buông: lòng hướng vào đùi, ngón cái phía trước, bốn ngón hơi khum."""
    x = s * VAI
    with da(k):
        ong_vai(k, [(.712, .0095, .034, .033, -s * .003, .002), (.728, .0130, .0385, .036, -s * .001, .002), (.755, .0150, .0385, .036, 0, .002), (.785, .0150, .031, .030, 0, .001), (.812, .0165, .0245, .0245), (.835, .0190, .0245, .0245)], 12, 8, tam=(x, 0), dau=True)
        for j, (z, L, r) in enumerate(((.0275, .070, .0083), (.0095, .080, .0087), (-.0085, .074, .0083), (-.0255, .056, .0073))):
            t = np.array([0, .42, .74, .92, 1.0])
            P = [(x - s * (.003 + .022 * q * q * (1 + j * .12)), .722 - L * q, z + .003 * q * (1.5 - j)) for q in t]
            k.ong("#fff6f2", P, np.array([1.08, 1.03, .94, .76, .25]) * r, 5, c2="#ffdccf")
            k.la("#fff0ea", np.array(P[2]) + (s * r * .72, -.002, 0), (-s * .28, -1, 0), L * .20, r * 1.25, None, .0, len_=(s, 0, 0), dot=2)
        P = [(x - s * .002, .782, .022), (x - s * .006, .757, .043), (x - s * .012, .733, .053), (x - s * .017, .711, .056), (x - s * .019, .701, .056)]
        k.ong("#fff6f2", P, [.0125, .0125, .0100, .0088, .0035], 6, c2="#ffdccf")


def tay(ten, vong, so=4, manh=1.0, da_tu=.93):
    """vong: [(y, r)] từ bắp tay xuống cổ tay áo; phần dưới là da. Đầu trên là vòm vai tròn quanh khớp."""
    k = Khoi(ten)
    for i, s in ((0, -1), (1, 1)):
        x, r0 = s * VAI, vong[0][1]

        def nhan(a, y, i=i):
            d = .0042 * np.exp(-((y - 1.045) / .055) ** 2) * np.sin(y * 165 + 2.2 * np.cos(a - .4)) + .0022 * np.sin(a * 3 + y * 34 + i)
            return manh * (d + .006 * np.clip((1.0 - y) / .16, 0, 1) * np.cos(a * so + 1) * (so > 4)) * np.clip((1.325 - y) / .06, 0, 1)
        with k.theo(w_tay(i)):
            with mang(k, "ao"):
                g = [(y, r, r * 1.05, r * 1.05, -s * .010 * chuyen(y, .85, 1.2), 0) for y, r in vong[::-1]]
                g += [(1.255, r0 * .95, r0 * 1.04, r0 * 1.04, -s * .013, 0), (1.288, r0 * .82, r0 * .92, r0 * .96, -s * .019, -.002), (1.311, r0 * .56, r0 * .62, r0 * .68, -s * .030, -.005), (1.322, r0 * .12, r0 * .14, r0 * .14, -s * .044, -.008)]
                ong_vai(k, g, 14, 21 if vong[-1][0] < 1 else 12, nhan, tam=(x, 0), gau=.016, dau=True)
            with da(k):
                g = [(.80, .0185, .0235, .0235), (.84, .0195, .0245, .0245), (.90, .0265, .030, .030), (.97, .0345, .036, .037), (1.02, .0350, .035, .038), (1.05, .0340, .034, .039), (1.10, .0375, .040, .040), (1.17, .042, .046, .044)]
                ong_vai(k, [q for q in g if q[0] <= da_tu], 12, 11 if da_tu > 1 else 5, tam=(x, 0))
        with k.theo(f"tay_{i}"):
            ban_tay(k, i, s)
    xong(k)


tay("tay-cut", [(1.2, .061), (1.12, .063), (1.055, .067)], da_tu=1.2)
tay("tay-dai", [(1.2, .058), (1.08, .052), (1.0, .050), (.9, .043), (.835, .038)])
tay("tay-rong", [(1.2, .058), (1.06, .061), (.95, .070), (.87, .083), (.84, .089)], so=5)


# ===== CHÂN =====
def dep(k, i, s, c="#6b3f28", quai="#3b2a20"):
    """Bàn chân có ngón, đi dép quai kẹp."""
    x = s * .1
    with k.theo(f"chan_{i}"):
        with da(k):
            #    z     y tâm  rộng   cao  lệch
            B = [(-.066, .046, .012, .012, 0), (-.058, .050, .026, .024, 0), (-.030, .058, .032, .034, 0), (.005, .062, .032, .038, 0), (.045, .054, .034, .030, 0), (.085, .045, .041, .020, .003), (.112, .042, .043, .0155, .004), (.128, .040, .036, .011, .004)]
            m, V = 12, []
            for z, y, a, b, d in B:
                for j in range(m):
                    q = j * TAU / m
                    V.append((x - s * d + math.sin(q) * a, max(.029, y + math.cos(q) * b), z))
            n = len(B)
            k.them(V, [[j * m + p, j * m + (p + 1) % m, (j + 1) * m + (p + 1) % m, (j + 1) * m + p][::-1] for j in range(n - 1) for p in range(m)] + [list(range(m)), list(range(n * m - m, n * m))[::-1]], TRANG)
            for j, (q, L, r) in enumerate(((-.0305, .040, .0125), (-.010, .037, .0090), (.0065, .031, .0085), (.0215, .024, .0080), (.0345, .015, .0078))):
                z0 = .118 - .003 * j * j * .6
                k.ong(TRANG, [(x + s * q, .041, z0), (x + s * q, .040, z0 + L * .75), (x + s * q, .036, z0 + L)], [r, r * .97, r * .4], 5, c2="#ffdccf")
        with k.chat("cao-su"):
            H = [(math.sin(a) * (.050 + .008 * math.cos(a - .1)) - s * .004 * math.cos(a), math.cos(a) * .121 + .042) for a in np.arange(16) * TAU / 16]
            V = [(x + u * w, y, z * 1.0) for y, w in ((0, .96), (.004, 1), (.020, 1), (.026, .96)) for u, z in H]
            k.them(V, [[j * 16 + p, j * 16 + (p + 1) % 16, (j + 1) * 16 + (p + 1) % 16, (j + 1) * 16 + p] for j in range(3) for p in range(16)] + [list(range(16))[::-1], list(range(48, 64))], np.repeat([mau(c) * q for q in (.6, .7, 1, 1.15)], 16, 0))
            for q in (1, -1):
                lon(k, cong_([(x + q * .047, .028, .030), (x + q * .036, .080, .058), (x - s * .012 + q * .010, .066, .094), (x - s * .019, .044, .128)], 6), .0085, .32, (1, 1, .9, .5), mau(quai))


def nhan_ong(manh=1.0, rong=False):
    """Nếp ống quần: dồn ở gối và mắt cá, li dọc trước sau."""
    def f(a, y):
        d = .0045 * np.exp(-((y - .46) / .06) ** 2) * np.sin(y * 120 + 2 * np.cos(a)) + .0035 * np.exp(-((y - .15) / .07) ** 2) * np.sin(y * 130 + a) * (not rong)
        d += .0040 * np.maximum(np.abs(np.cos(a)) - .86, 0) / .14 + .0025 * np.sin(a * 2 + y * 22)
        return manh * d + (.010 * np.clip((.62 - y) / .5, 0, 1) * np.cos(a * 4 + .6) if rong else 0)
    return f


def quan(ten, ong_, rong=False):
    k = Khoi(ten)
    with mang(k, "quan"):
        with k.theo(w_than):
            ong_vai(k, [(.752, .085, .066, .080), (.785, .160, .104, .116), (.84, .181, .122, .134), (.90, .177, .122, .130), (.968, .150, .113, .113)], 22, 9, lambda a, y: .003 * np.sin(y * 70 + 3 * np.abs(np.sin(a))), dau=True)
        for i, s in ((0, -1), (1, 1)):
            with k.theo(w_chan(i)):
                ong_vai(k, [(y, r, r * 1.05, r * 1.08, 0, 0) for y, r in ong_], 16, 17 if ong_[0][0] < .3 else 11, nhan_ong(1, rong), tam=(s * .1, 0), gau=.02)
    for i, s in ((0, -1), (1, 1)):
        with k.theo(w_chan(i)), da(k):
            chan_tran(k, s, ong_[0][0] > .3)
        dep(k, i, s)
    xong(k)


def chan_tran(k, s, dai=True):
    """Cẳng chân: mắt cá, bắp chân phía sau, xương bánh chè."""
    g = [(.06, .030, .034, .036), (.10, .0305, .032, .036), (.15, .032, .034, .038), (.24, .042, .040, .052), (.33, .047, .044, .058), (.40, .045, .045, .050), (.45, .047, .051, .046), (.52, .052, .054, .052)]
    ong_vai(k, g if dai else g[:4], 12, 13 if dai else 5, tam=(s * .1, 0))


quan("quan-gon", [(.10, .055), (.2, .058), (.34, .065), (.45, .070), (.52, .074), (.65, .085), (.80, .094)])
quan("quan-rong", [(.075, .114), (.2, .106), (.34, .097), (.45, .090), (.52, .088), (.65, .088), (.80, .095)], True)
quan("quan-dui", [(.40, .087), (.45, .085), (.52, .085), (.65, .088), (.80, .095)])

for ten, thai in (("vay-dai", False), ("vay-thai", True)):
    k = Khoi(ten)
    with k.theo(w_vay):
        with mang(k, "quan"):
            g = [(.09, .225, .205), (.2, .215, .192), (.45, .204, .172), (.7, .200, .152), (.86, .184, .136), (.98, .152, .118)] if thai else [(.075, .315, .30), (.2, .285, .268), (.45, .24, .215), (.7, .205, .165), (.86, .184, .138), (.98, .152, .118)]
            m = 5 if thai else 11
            sau = .006 if thai else .022
            ong_vai(k, [(y, a, b, b, 0, 0) for y, a, b in g], 40 if thai else 44, 12, lambda a, y: sau * np.clip((.98 - y) / .8, 0, 1) ** .7 * np.cos(a * m + .8 * np.sin(a * 2) + (1 - y)) + .002 * np.sin(a * 23 + y * 9), gau=.022)
        if thai:  # chân váy dệt hoa văn
            with k.chat("vai"):
                nhan_ = lambda a, y: sau * np.clip((.98 - y) / .8, 0, 1) ** .7 * np.cos(a * m + .8 * np.sin(a * 2) + (1 - y)) + .002 * np.sin(a * 23 + y * 9) + .0022
                for y, h, c in ((.118, .010, "#c9952c"), (.140, .018, "#a8321f"), (.170, .012, "#d8cdb0"), (.194, .018, "#2f6b3a"), (.220, .008, "#c9952c")):
                    r = np.interp([y, y + h], [q[0] for q in g], [q[1] for q in g]), np.interp([y, y + h], [q[0] for q in g], [q[2] for q in g])
                    ong_vai(k, [(y, r[0][0], r[1][0], r[1][0], 0, 0), (y + h, r[0][1], r[1][1], r[1][1], 0, 0)], 40, None, nhan_, c=c)
    for i, s in ((0, -1), (1, 1)):
        with k.theo(w_chan(i)), da(k):
            chan_tran(k, s, False)
        dep(k, i, s, "#6e4630" if thai else "#6a2723", "#22181a" if thai else "#b3893a")
    xong(k)


# ===== TÀ ÁO =====
def ta(k, vong, cung, so=7, nep=.012, canh=19, theu=()):
    """Tà áo: tấm vải cong có nếp rủ sâu dần xuống gấu, viền may ở mép."""
    y0, y1 = vong[0][0], vong[-1][0]
    nhan = lambda a, y: nep * np.clip((y1 - y) / (y1 - y0), 0, 1) ** 1.2 * np.cos(a * so + .9 * np.sin(a * 1.7 + y * 2)) + .0015 * np.sin(a * 17 + y * 14)
    v = [(y, a, b, b, 0, 0) for y, a, b in vong]
    M = muot(v, 13)
    diem = lambda a, y, d=0: (math.sin(a) * (np.interp(y, M[:, 0], M[:, 1]) + float(nhan(np.array([a]), y)[0]) + d), y, math.cos(a) * (np.interp(y, M[:, 0], M[:, 2]) + float(nhan(np.array([a]), y)[0]) + d))
    with mang(k, "ao"):
        ong_vai(k, v, canh, 13, nhan, cung=cung)
        for a in cung:
            k.ong("#d4d4d4", [diem(a, y) for y in M[:, 0]], .0028, 4)
        k.ong("#d4d4d4", [diem(a, y0) for a in np.linspace(*cung, canh)], .0028, 4)
    if theu:
        with mang(k, "phu"):
            for a, y, s in theu:
                x, _, z = diem(a, y, .001)
                hoa_theu(k, x, y, z, s)


def ta_mot(ten, vong, cung, theo, **kw):
    k = Khoi(ten)
    with k.theo(w_ta(theo)):
        ta(k, vong, cung, **kw)
    xong(k, dam=.4)


dai = [(.17, .272, .250), (.35, .250, .226), (.55, .229, .198), (.75, .213, .166), (.88, .200, .150), (.97, .160, .131)]
ta_mot("ta-dai-truoc", dai, (-1.18, 1.18), "truoc", theu=((-.42, .62, .026), (.30, .52, .030), (-.2, .42, .032), (.48, .35, .027), (-.55, .30, .027), (.08, .265, .022)))
ta_mot("ta-dai-sau", dai, (PI - 1.18, PI + 1.18), "sau")
ngu = [(.34, .286, .258), (.5, .264, .230), (.7, .240, .194), (.86, .218, .163), (.95, .185, .144)]
ta_mot("ta-ngu-truoc", ngu, (-1.42, 1.42), "truoc", so=6)
ta_mot("ta-ngu-sau", ngu, (PI - 1.42, PI + 1.42), "sau", so=6)
tu = [(.23, .37, .35), (.4, .334, .308), (.6, .288, .253), (.8, .238, .193), (.95, .176, .142)]
k = Khoi("ta-tu-truoc")
with k.theo(w_ta("truoc")):
    for c in ((.42, 1.32), (-1.32, -.42)):
        ta(k, tu, c, so=9, nep=.018, canh=10)
xong(k, dam=.4)
ta_mot("ta-tu-sau", tu, (PI - 1.62, PI + 1.62), "sau", so=9, nep=.018, canh=27)

# ===== PHỤ KIỆN =====
k = Khoi("phu-khan-ran")
with k.theo("nguc"), k.chat("vai"):
    n, m = 28, 4
    R = lambda b: .092 + .032 * math.cos(b)
    for i in range(n):
        for j in range(8):
            V = [((R(b) + .012 * math.sin(a * 3)) * math.sin(a), 1.378 + .030 * math.sin(b) - .030 * math.cos(a), (R(b)) * math.cos(a) * .95 - .006) for a in (i * TAU / n, (i + 1) * TAU / n) for b in (j * TAU / 8, (j + 1) * TAU / 8)]
            k.them(V, [[0, 2, 3, 1]], "#23262c" if (i // 2 + j) % 2 else "#f4f1ea")
    for s, L in ((1, 9), (-1, 7)):
        for a in range(L):
            for b in range(3):
                V = [(s * (.055 + .012 * (a + q) * .3) + (b - 1.5 + p) * .030, 1.315 - (a + q) * .044, .150 + .008 * math.sin((a + q) * .9) - max(0, a - 3) * .004 + .006 * math.cos((b + p) * 2)) for q in (0, 1) for p in (0, 1)]
                k.them(V, [[1, 0, 2, 3]], "#23262c" if (a + b) % 2 else "#f4f1ea")
xong(k, dam=.4)
k = Khoi("phu-quai-thao")
with k.theo("tay_1"):
    with k.tai(VAI + .045, .60, .02, rz=-math.pi / 2 + .08):
        k.tien("#d2b984", [(-.03, .37), (-.028, .395), (.03, .40), (.036, .39), (.036, .36), (.012, .35), (.012, .13), (.04, .12), (.075, .11), (.08, .01)], 30)
        for r in (.18, .24, .30):
            k.vanh("#b98a45", 0, .014, 0, r, .007, canh=30, ngang=4)
        for i in range(12):
            a = i * TAU / 12
            k.ong("#c99a55", [(math.sin(a) * .13, .016, math.cos(a) * .13), (math.sin(a) * .35, .016, math.cos(a) * .35)], .005, 3)
    for s in (1, -1):
        k.ong("#f2b632", [(VAI + .07, .62, s * .33), (VAI + .10, .42, s * .30), (VAI + .10, .36, s * .27)], .012, 5)
        for i in range(6):
            a = i * TAU / 6
            k.ong("#f2b632", [(VAI + .10 + math.cos(a) * .01, .37, s * .27 + math.sin(a) * .01), (VAI + .10 + math.cos(a) * .025, .17, s * .27 + math.sin(a) * .025)], .009, 4)
xong(k, dam=.4)

# ===== ĐỒ CỦA TIỆM ÁO CÔ MAI =====
k = Khoi("mu-luoi-trai")
with k.theo("dau"), mang(k, "mu"):
    MEP = ([0, 60, 110, 180], [1.703, 1.695, 1.680, 1.668])
    vom(k, TRANG, MEP, .020, 36, 9, lambda a, t: -.0022 * (np.abs(np.sin(a * 3)) < .12) + .004 * np.exp(-((t - .5) / .4) ** 2))
    n, V, C = 13, [], []
    for lop in (0, 1):  # lưỡi trai cong hai lớp
        for h in (0, .5, .9, 1):
            for u in np.linspace(-1, 1, n):
                a = u * .92
                r = .112 + (.082 * h) * math.cos(u * 1.25) ** .7
                V.append((math.sin(a) * (.122 + .012 * h), 1.710 - .016 * h - .030 * u * u * (.4 + .6 * h) - .004 * lop, math.cos(a) * r + (.004 + .010 * h)))
                C.append(mau(TRANG) * ((.88 if h != .9 else .7) if not lop else .5))
    F = []
    for lop in (0, 1):
        for j in range(3):
            for i in range(n - 1):
                f = [q + lop * 4 * n for q in (j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1)]
                F.append(f if not lop else f[::-1])
    F += [[3 * n + i, 7 * n + i, 7 * n + i + 1, 3 * n + i + 1] for i in range(n - 1)]
    k.them(V, F, np.array(C))
    k.cau("#d8d8d8", 0, 1.797, -.020, .009, .005, .009, 1)
xong(k, dam=.4, ao=.05)
k = Khoi("mu-phot")
with k.theo("dau"), vua_dau(k):
    with mang(k, "mu"):
        k.tien(TRANG, [(1.79, .46, .44, 0, -.02), (1.805, .46, .44, 0, -.02), (1.815, .315, .31, 0, -.01), (1.93, .3, .29, 0, -.015), (2.06, .25, .22, 0, -.02), (2.075, .19, .16, 0, -.02), (2.03, .06, .05, 0, -.02)], 24)
    k.tien("#241c1a", [(1.812, .322, .317, 0, -.01), (1.875, .312, .305, 0, -.012)], 24, dau=False)
xong(k, dam=.4)
k = Khoi("mu-len")
with k.theo("dau"), vua_dau(k), mang(k, "mu"):
    k.tien(TRANG, [(1.79, .27, .275, 0, -.02), (1.9, .305, .3, 0, -.025), (2.0, .25, .245, 0, -.035), (2.09, .12, .12, 0, -.05), (2.11, 0, 0, 0, -.05)], 24, nep=.03, so_nep=16)
    k.vanh("#dcdcdc", 0, 1.79, -.018, .31, .042, canh=24, ngang=8)
    k.cau(TRANG, 0, 2.16, -.05, .078, muc=2)
xong(k, dam=.4)
k = Khoi("mu-tai-tho")
with k.theo("dau"), vua_dau(k), mang(k, "mu"):
    k.ong("#e6e6e6", [(math.sin(a) * .275, 1.70 + math.cos(a) * .255, -.02) for a in np.linspace(-1.5, 1.5, 13)], .02, 6)
    for s in (1, -1):
        k.cau(TRANG, s * .13, 2.12, -.03, .062, .21, .035, 2, xoay_=(-.12, 0, -s * .2))
with k.theo("dau"), vua_dau(k):
    for s in (1, -1):
        k.cau("#ffb3c4", s * .132, 2.11, -.004, .036, .16, .02, 2, xoay_=(-.12, 0, -s * .2))
xong(k, dam=.3)
k = Khoi("mu-an-ten")  # hai cọng râu bắt sóng của Tí Sao
with k.theo("dau"), vua_dau(k):
    for s in (1, -1):
        k.ong("#6fbf8f", [(s * .1, 1.94, 0), (s * .15, 2.2, -.03), (s * .24, 2.36, .02)], [.024, .02, .016], 6)
        k.cau("#ffd23f", s * .25, 2.41, .03, .07, .07, .07, 2)
xong(k, dam=.2)
k = Khoi("mu-vuong-mien")
with k.theo("dau"), vua_dau(k):
    k.tien("#ffc933", [(1.86, .2, .19, 0, -.02), (1.93, .212, .2, 0, -.02)], 20, dau=False).tien("#d99a1a", [(1.93, .2, .188, 0, -.02), (1.86, .188, .178, 0, -.02)], 20, dau=False)
    for i in range(8):
        a = i * TAU / 8
        k.tien("#ffc933", [(1.92, .05, .02, math.sin(a) * .2, math.cos(a) * .19 - .02), (2.05, .004, .004, math.sin(a) * .225, math.cos(a) * .215 - .02)], 6)
        k.cau(("#ff4f6a", "#4fd0ff")[i % 2], math.sin(a) * .226, 2.055, math.cos(a) * .216 - .02, .02, muc=1)
        k.cau(("#4fd08a", "#ff4f6a")[i % 2], math.sin(a) * .21, 1.895, math.cos(a) * .2 - .02, .018, muc=1)
xong(k, dam=.2)
k = Khoi("mu-hoa")
with k.theo("dau"), vua_dau(k):
    q = np.linspace(0, TAU, 25)
    k.ong("#4f8f3a", [(math.sin(a) * .272, 1.815 + .02 * math.cos(a), math.cos(a) * .262 - .025) for a in q], .018, 5)
    for i in range(11):
        a = i * TAU / 11
        x, y, z, c = math.sin(a) * .285, 1.825 + .02 * math.cos(a), math.cos(a) * .275 - .025, ("#ff8fb0", "#ffffff", "#ffd23f", "#ff6f61")[i % 4]
        for j in range(5):
            b = j * TAU / 5
            k.cau(c, x + math.cos(b) * .032 * math.cos(a), y + math.sin(b) * .032, z - math.cos(b) * .032 * math.sin(a), .024, muc=1)
        k.cau("#f2b632", x + math.sin(a) * .018, y, z + math.cos(a) * .018, .017, muc=1)
xong(k, dam=.2)
k = Khoi("mu-tai-nghe")
with k.theo("dau"), vua_dau(k):
    k.ong("#22252b", [(math.sin(a) * .3, 1.66 + math.cos(a) * .325, -.02) for a in np.linspace(-1.5, 1.5, 15)], .02, 6)
    with k.o("mu"):
        for s in (1, -1):
            k.cau(TRANG, s * .29, 1.65, -.015, .05, .095, .09, 2).cau("#c9c9c9", s * .335, 1.65, -.015, .012, .055, .052, 2)
xong(k, dam=.3)
k = Khoi("mu-dau-bep")
with k.theo("dau"), vua_dau(k), mang(k, "mu"):
    k.tien(TRANG, [(1.79, .305, .3, 0, -.015), (1.97, .3, .295, 0, -.015)], 24, dau=False)
    k.nan([((math.sin(a) * .17, 2.06, math.cos(a) * .17 - .02), (.19, .13, .19), 0, TRANG) for a in np.linspace(0, TAU, 7)[:-1]] + [((0, 2.1, -.02), (.18, .14, .18), 0, TRANG)], .025, 3, .25)
xong(k, dam=.4)

for ten in ("ram", "tron", "sao"):
    k = Khoi(f"phu-kinh-{ten}")
    with k.theo("dau"), k.tai(0, .9254, .0136, s=.43), k.chat("nhua"):
        gong = {"ram": "#17181d", "tron": "#8a5a1e", "sao": "#ff4fa0"}[ten]
        for s in (1, -1):
            x, z = s * .094, .252
            if ten == "ram":
                k.hop("#14161c", x, 1.62, z, .14, .098, .016, ry=s * .22, vat=.02).hop("#4f6f9f", x - .02, 1.638, z + .009, .06, .02, .004, ry=s * .22, rz=.4, vat=.002)
                k.hop(gong, x, 1.668, z + .002, .155, .018, .022, ry=s * .22, vat=.005)
            elif ten == "tron":
                k.vanh(gong, x, 1.62, z, .068, .009, rx=TAU / 4, rz=-s * .22, canh=20, ngang=5)
            else:
                P = [(math.sin(i * TAU / 10) * (.088 if i % 2 == 0 else .044), math.cos(i * TAU / 10) * (.088 if i % 2 == 0 else .044)) for i in range(10)]
                V = [(x + p * math.cos(s * .22), 1.62 + q, z - p * math.sin(s * .22) + d) for d in (.012, -.004) for p, q in P] + [(x, 1.62, z + .014)]
                k.them(V, [[20, (i + 1) % 10, i] for i in range(10)] + [[i, (i + 1) % 10, 10 + (i + 1) % 10, 10 + i] for i in range(10)], gong)
            k.ong(gong, [(s * .16, 1.655, .235), (s * .255, 1.65, .12), (s * .27, 1.64, -.03)], .008, 5)
        k.ong(gong, [(-.03, 1.635, .26), (0, 1.645, .266), (.03, 1.635, .26)], .008, 5)
    k.xong(dam=0)

k = Khoi("phu-ba-lo")
with k.theo("nguc"):
    with mang(k, "lung"):
        k.hop(TRANG, 0, 1.11, -.235, .3, .38, .17, vat=.05).hop("#dcdcdc", 0, 1.04, -.335, .22, .17, .06, vat=.025).cau("#efefef", 0, 1.29, -.235, .14, .05, .08, 2)
        for s in (1, -1):
            k.ong("#d0d0d0", [(s * .11, 1.28, -.145), (s * .118, 1.350, -.02), (s * .122, 1.30, .108), (s * .128, 1.19, .132), (s * .165, 1.06, .085), (s * .175, 1.0, -.02), (s * .13, .97, -.14)], .015, 6, det=.6)
    k.cau("#ffd23f", 0, 1.1, -.372, .016, muc=1)
xong(k, dam=.4)
k = Khoi("phu-canh-buom")
with k.theo("nguc"):
    for s in (1, -1):
        with k.o("lung"):
            for (hx, hy), dai, rong in (((.8, .62), .68, .34), ((.78, -.42), .5, .27)):
                k.la(TRANG, (s * .05, 1.17, -.17), (s * hx, hy, -.28), dai, rong, "#e9d9ff", .04, len_=(0, 0, 1), dot=6)
        for (hx, hy), dai in (((.8, .62), .68), ((.78, -.42), .5)):
            d = math.hypot(hx, hy, .28)
            for t, r in ((.55, .045), (.75, .035)):
                k.cau("#fff6c9", s * (.05 + hx / d * dai * t), 1.17 + hy / d * dai * t, -.17 - .28 / d * dai * t, r, r, .02, 2)
        k.ong("#3a2a20", [(s * .02, 1.27, -.17), (s * .02, 1.05, -.18)], .02, 5)
xong(k, dam=.1)
k = Khoi("phu-ao-choang")


def w_choang(V):
    y = V[:, 1]
    a, b = chuyen(y, 1.12, 1.3), chuyen(y, .55, .8)
    return {"nguc": a, "ta_sau": (1 - a) * b, "ta_sau2": (1 - a) * (1 - b)}


with k.theo(w_choang), mang(k, "lung"):
    U, H = np.linspace(-1, 1, 15), np.linspace(0, 1, 10)
    V, F = [], []
    for m in (0, 1):
        for h in H:
            for u in U:
                r = .19 + .17 * h
                V.append((math.sin(u * 1.35) * r, 1.34 - h * .95, -math.cos(u * 1.35) * (r * .75) - .02 - .07 * h - m * .012 + .012 * math.sin(u * 14) * h))
    n = len(U)
    for m in (0, 1):
        for j in range(len(H) - 1):
            for i in range(n - 1):
                a = m * n * len(H) + j * n + i
                f = [a, a + 1, a + n + 1, a + n]
                F.append(f if m == 1 else f[::-1])
    k.them(V, F, "#f2f2f2")
    k.vanh("#d8d8d8", 0, 1.372, -.008, .092, .016, canh=18, ngang=6)
with k.theo("nguc"):
    k.cau("#ffc933", 0, 1.33, .12, .028, .028, .014, 2)
xong(k, dam=.3)
k = Khoi("phu-dan")  # đàn ghi ta đeo chéo sau lưng
with k.theo("nguc"):
    with k.tai(0, 1.08, -.23, rz=.6):
        with k.o("lung"):
            k.cau(TRANG, 0, -.16, 0, .17, .16, .05, 2).cau(TRANG, 0, .06, 0, .13, .13, .045, 2)
        k.cau("#2b1c14", 0, -.03, -.045, .05, .05, .012, 2).hop("#5a3a24", 0, .36, -.03, .045, .5, .03, vat=.008).hop("#2b1c14", 0, .64, -.03, .075, .12, .03, vat=.01)
        for x in (-.012, 0, .012):
            k.ong("#e8e8e8", [(x, -.2, -.062), (x, .6, -.052)], .002, 3)
    k.ong("#3a2a20", [(-.17, 1.3, -.14), (-.1, 1.345, .03), (.06, 1.16, .165), (.2, .98, .08), (.2, .96, -.12)], .015, 5)
xong(k, dam=.3)

# ===== TÓC MỚI =====
k = Khoi("toc-dung")  # tóc vuốt dựng
with k.theo("dau"), toc(k):
    mu_toc(k, .008)
    for i in range(30):
        a, r = i * 2.39996, math.sqrt((i + .5) / 30) * .088
        p = ep([(math.sin(a) * r, 1.80 if r < .06 else 1.75, math.cos(a) * r - .010)], [.004])[0]
        n = (p - GIUA_DAU) / np.linalg.norm(p - GIUA_DAU)
        d = n * .5 + (0, .75, .30)
        q = p + d * rng.uniform(.040, .055)
        lon(k, cong_([p - n * .004, p + n * .018 + (0, .008, 0), q], 5), .0125, .6, (.9, 1, .7, .05), ra=(math.sin(a), .3, math.cos(a)))
xong(k, ao=.03)
k = Khoi("toc-xoan")  # tóc xoăn: từng lọn cuộn chữ C
with k.theo("dau"), toc(k):
    mu_toc(k, .013, .004)
    for i in range(64):
        y = 1 - (i + .5) / 64 * 1.42
        r, a = math.sqrt(max(0, 1 - y * y)), i * 2.39996
        if y < .50 and math.cos(a) > .35 or y < .02 and abs(math.cos(a)) < .35:
            continue
        p = ep([GIUA_DAU + np.array((math.sin(a) * r, y, math.cos(a) * r)) * .1], [.008])[0]
        n = (p - GIUA_DAU) / np.linalg.norm(p - GIUA_DAU)
        u = np.cross(n, (math.sin(i), .4, math.cos(i)))
        u /= np.linalg.norm(u)
        v = np.cross(n, u)
        lon(k, [p + u * math.cos(b) * .016 + v * math.sin(b) * .016 + n * (.002 + .002 * b) for b in np.linspace(0, 4.6, 6)], .0110, .8, (.4, 1, 1, .3), ra=n)
xong(k, ao=.03)
k = Khoi("toc-duoi-ngua")
with k.theo("dau"), toc(k):
    mu_toc(k, .008)
    for i in range(16):  # chải hết về chỗ buộc cao sau đầu
        a = (i - 7.5) / 7.5 * 2.55
        y0 = float(np.interp(abs(math.degrees(a)), *CHAN_TOC)) + .004
        P = ep(cong_([(math.sin(a) * .104, y0, math.cos(a) * .116 - .012), (math.sin(a) * .085, 1.735 if abs(a) < 1.6 else 1.68, math.cos(a) * .07 - .045), (math.sin(a) * .014, 1.735, -.115)], 7), [.004, .011, .013, .014, .014, .014, .013])
        lon(k, P, .017, r=(.75, 1.1, 1, .5))
with k.theo(w_toc), toc(k):
    for i in range(8):
        a = i * TAU / 8
        x, z = math.cos(a) * .014, math.sin(a) * .012
        lon(k, cong_([(x * .5, 1.745, -.128), (x * 1.5, 1.765, -.185 + z), (x * 2.2, 1.62, -.215 + z), (x * 2.2, 1.45, -.200 + z), (x * .9, 1.30 + .02 * (i % 3), -.188)], 10), .0165, .7, (.4, 1, 1.1, .9, .05), ra=(math.cos(a), 0, math.sin(a) - .3))
with k.theo("dau"), k.chat("vai"):
    k.vanh("#c23a5c", 0, 1.746, -.137, .015, .007, rx=1.35, canh=10, ngang=5)
xong(k, ao=.03)
k = Khoi("toc-mohican")
with k.theo("dau"), toc(k):
    mu_toc(k, .0035, .0006, sang_=.72)
    for i in range(24):
        a = -1.02 + i * .108
        for x in ((-.010, .010) if i % 2 else (0,)):
            p = ep([(x, 1.655 + math.cos(a) * .1, -.012 - math.sin(a) * .1)], [.002])[0]
            n = (p - GIUA_DAU) / np.linalg.norm(p - GIUA_DAU)
            lon(k, cong_([p, p + n * .035, p + n * (.075 - .02 * abs(a) / 1.5) + (x * .4, 0, -.018)], 4), .012, .55, (1, 1, .8, .06), ra=(1, 0, 0))
xong(k, ao=.03)

# ===== ÁO MỚI =====
k = Khoi("ao-hoodie")
with k.theo(w_ao):
    with mang(k, "ao"):
        than(k, .182, (.198, .150), .76, 1.3, them_=.008)
        ong_vai(k, [(.755, .188, .140, .144), (.79, .196, .146, .150), (.815, .204, .152, .156)], 40, 4, lambda a, y: .0022 * np.cos(a * 20), gau=.008, c="#dcdcdc")  # bo gấu len
        tui(k, 0, .925, .20, .13, "#e4e4e4", False)
        k.nan([((0, 1.372, -.085), (.112, .050, .060), 0, TRANG), ((.078, 1.375, -.015), (.034, .038, .075), 0, TRANG), ((-.078, 1.375, -.015), (.034, .038, .075), 0, TRANG), ((0, 1.325, -.120), (.075, .060, .030), 0, TRANG)], .013, 4, .35)
    with mang(k, "phu"):
        for s in (1, -1):
            k.ong(TRANG, [(s * .032, 1.352, .080)] + [(s * .035, y, z_than(y, .035) + .006) for y in (1.30, 1.24, 1.17)], .0035, 5)
        dai_vai(k, TRANG, [tren_than(a, 1.06, .002) for a in np.linspace(-.55, .55, 7)], .018)
xong(k)
k = Khoi("ao-vest")
with k.theo(w_ao):
    with k.chat("vai", .42):  # ngực áo sơ mi trắng lộ trong ve áo
        than(k, .170, (.196, .146), .97, .6, cung=(-.66, .66), them_=-.012, ny=11)
        co_be(k, "#f4f1ea")
    with mang(k, "ao"):
        T, F = np.linspace(0, 1, 19), []
        than(k, .170, (.202, .150), .74, .6, cung=(.10, TAU - .10), them_=.006, tren=1.38)
        S = k.V[-1]  # hai vạt trước khép ở bụng, mở chữ V lên cổ
        a = np.arctan2(S[:, 0], S[:, 2])
        mo = np.interp(S[:, 1], [.74, .86, .99, 1.10, 1.36], [.20, .02, .0, .13, .62])
        moi = np.where(np.abs(a) < 1.2, np.sign(a) * (mo + (np.abs(a) - .10) / 1.10 * (1.2 - mo)), a)
        ban = np.hypot(S[:, 0], S[:, 2])
        for j in np.nonzero(np.abs(a) < 1.2)[0]:
            p = tren_than(float(moi[j]), float(S[j, 1]), 0)
            S[j, 0], S[j, 2] = p[0], p[2]
        for s in (1, -1):  # ve áo
            Y = np.linspace(1.365, 1.0, 8)
            m_ = np.interp(Y, [.99, 1.10, 1.36], [.0, .13, .62])
            w = np.array([.10, .20, .34, .40, .33, .24, .14, .03])
            V = [tren_than(s * (a_ + w_ * u), y, .003 + .004 * (u > 0)) for y, a_, w_ in zip(Y, m_, w) for u in (0, .5, 1)]
            Q = [[j * 3 + i, j * 3 + 3 + i, j * 3 + 4 + i, j * 3 + 1 + i] for j in range(7) for i in range(2)]
            k.them(V, Q if s > 0 else [f[::-1] for f in Q], "#e2e2e2")
            dai_vai(k, "#d2d2d2", [tren_than(s * q, .885, .004) for q in np.linspace(.50, 1.0, 5)], .011)
    with mang(k, "phu"):  # cà vạt
        k.cau(TRANG, 0, 1.352, .083, .015, .013, .009, 1)
        lon(k, [(0, y, z_than(y) + .001) for y in np.linspace(1.345, 1.02, 7)], .022, .16, (.45, .7, 1, 1), 1, ra=(0, 0, 1))
    with k.chat("nhua"):
        for y in (.985, .91):
            p = tren_than(.06, y, .003)
            k.cau("#22201f", *p, .008, .008, .004, 1)
xong(k)

# ===== BỘ XƯƠNG =====
arm = bpy.data.armatures.new("Xuong")
rig = bpy.data.objects.new("Bo-xuong", arm)
bpy.context.scene.collection.objects.link(rig)
bpy.context.view_layer.objects.active = rig
rig.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")
for ten, ((x, y, z), cha) in XUONG.items():
    e = arm.edit_bones.new(ten)
    e.head, e.tail = (x, -z, y), (x, -z, y + .08)
    if cha:
        e.parent = arm.edit_bones[cha]
bpy.ops.object.mode_set(mode="OBJECT")
for o in [o for o in bpy.context.scene.objects if o.type == "MESH"]:
    o.parent = rig
    o.modifiers.new("Xuong", "ARMATURE").object = rig
xuat("nhan-vat")
