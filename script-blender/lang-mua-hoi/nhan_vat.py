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


PHONG_DAU, MOC_MAT = 1.10, np.array([0, 1.622, -.012])  # phóng quanh cao độ mắt để xương "mat" vẫn nằm đúng giữa mắt khi chớp


def nghieng(V):
    """Vòng cổ thật trước thấp sau cao: kéo xiên phần trên vai."""
    V[:, 1] -= .30 * (V[:, 2] + .012) * chuyen(V[:, 1], 1.335, 1.395)


class Manh(Khoi):
    """Mảnh người: trước khi xuất thì đầu, tóc, mũ phóng cùng một tỉ lệ; cổ và cổ áo cùng nghiêng."""
    than_minh = ()  # số thứ tự các lưới thuộc thân dù nằm trong mảnh đầu

    def xong(self, **kw):
        dau_ = self.ten in ("dau", "rau", "phu-quai-non") or self.ten.startswith(("mat-", "toc-", "mu-", "phu-kinh"))
        for i, V in enumerate(self.V):
            if dau_ and i not in self.than_minh:
                V[:] = (V - MOC_MAT) * PHONG_DAU + MOC_MAT
            elif dau_ or self.ten.startswith("ao-") or self.ten == "phu-khan-ran":
                nghieng(V)
        return super().xong(**kw)


Khoi = Manh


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
def mang(k, o, chat_="vai-nhuom", co=.24):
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
        n, V, C = 9, [], []
        for r, nh, sg in ((.78, -.012, .85), (1.0, .004, 1), (.98, .009, 1.02), (.80, .009, .98), (.66, .002, .72), (.50, .006, .9), (.25, -.002, .5)):
            for i in range(n):
                b = i * TAU / n
                rong = .0165 * (1 + .24 * math.sin(b)) * r
                p = np.array([nh * .8, math.sin(b) * .0285 * r - (.001 if r < .6 else 0), -math.cos(b) * rong])
                q = xoay(-.20, s * .24, 0) @ (p * (s, 1, 1))  # ép sát, ngả ra sau
                V.append(q + (s * (.1000 + .002 * math.sin(b)), 1.612, -.022))
                C.append(mau(TRANG) * (sg, sg * .93, sg * .91))
        F = [[i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n] for i in range(6) for j in range(n)] + [list(range(6 * n, 7 * n))]
        k.them(V, [f[::-1] if s > 0 else f for f in F], np.array(C))
with k.theo(lambda V: {"dau": chuyen(V[:, 1], 1.36, 1.46), "nguc": 1 - chuyen(V[:, 1], 1.36, 1.46)}), da(k):
    k.than_minh = (len(k.V),)

    def co_co(a, y):  # hai cơ ức đòn chũm chạy từ sau tai xuống hõm cổ, yết hầu mờ
        a = np.abs(np.where(a > PI, a - TAU, a))
        return .0050 * np.exp(-((a - .30 - (y - 1.37) * 12) / .24) ** 2) * (y < 1.47) + .0025 * np.exp(-(a / .16) ** 2 - ((y - 1.425) / .012) ** 2) - .004 * np.exp(-(a / .2) ** 2 - ((y - 1.375) / .010) ** 2)
    ong_vai(k, [(1.30, .150, .070, .080, 0, -.006), (1.345, .125, .066, .080, 0, -.009), (1.372, .083, .058, .072, 0, -.012), (1.392, .064, .054, .066, 0, -.013), (1.415, .0565, .052, .061, 0, -.012), (1.445, .0550, .052, .058, 0, -.010), (1.48, .058, .054, .060, 0, -.010), (1.54, .064, .054, .066, 0, -.012)], 16, 11, co_co)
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
            lon(k, ep(cong_(D, 10), [.005, .009, .012, .013, .013, .013, .013, .013, .011, .008]), .0175, r=(.6, 1, 1, .5))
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
    # suối tóc sau lưng: một khối dẹt liền, rãnh sợi mềm theo cột, ngọn mỏng dần và so le
    #    y     rx    z tâm  rz    nửa cung
    S_ = muot([(1.72, .086, -.018, .098, 1.50), (1.63, .106, -.026, .112, 1.50), (1.55, .110, -.032, .113, 1.48), (1.47, .104, -.038, .101, 1.42), (1.40, .104, -.042, .098, 1.36), (1.32, .112, -.050, .104, 1.30),
               (1.22, .112, -.054, .106, 1.22), (1.13, .102, -.050, .104, 1.14), (1.05, .086, -.046, .100, 1.05)], 15)
    m, n = 27, len(S_)
    B = np.linspace(-1, 1, m)
    song = .55 * np.sin(B * 17 + 1) + .45 * np.sin(B * 31) + .25 * np.sin(B * 7 + 2)
    ngon = .014 * np.sin(B * 11 + .5) + .008 * np.sin(B * 23) - .050 * np.abs(B) ** 2

    def suoi(u, h, d=0.0):
        """Điểm trên mặt suối tóc: u ngang -1..1, h dọc 0..1."""
        y, rx, zc, rz, cu = [np.interp(h, np.linspace(0, 1, n), S_[:, j]) for j in range(5)]
        t = u * cu
        return np.stack([np.sin(t) * (rx + d) + .006 * np.sin(h * 6 + u * 2), y - np.interp(u, B, ngon) * h ** 3, zc - np.cos(t) * (rz + d)], -1)
    V, C = [], []
    for h in np.linspace(0, 1, n):
        g = song * .0042 * min(1, h * 5)
        V += [suoi(B, h, g), suoi(B, h, g - (.016 * (1 - h ** 3) + .001))[::-1]]
        C += [.86 + .13 * song, np.full(m, .45)]
    w = 2 * m
    k.them(np.concatenate(V), [[i * w + (j + 1) % w, i * w + j, (i + 1) * w + j, (i + 1) * w + (j + 1) % w][::-1] for i in range(n - 1) for j in range(w)] + [list(range(w - w, w)), list(range(n * w - w, n * w))[::-1]],
           np.outer(np.concatenate(C), (1, .97, .94)), uv=np.stack([np.tile(np.r_[B, B[::-1]] * .15, n), np.concatenate(V)[:, 1]], 1))
    for i in range(9):  # lọn lớp ngoài nằm sát mặt suối, vuốt nhẹ vào giữa
        u0 = -.88 + i * .22
        h = np.linspace(.20, .90 - .10 * ((i * 5) % 3), 9)
        P = np.array([suoi(u0 * (1 - .12 * q) + .05 * math.sin(q * 5 + i), q, .0015) for q in h])
        lon(k, P, .020, .22, (.3, 1, 1, .9, .1), ra=P * (1, 0, 1) - (0, 0, -.045))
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
k = Khoi("mu-canh-chuon")  # mũ ông Táo: vải đen cứng, hai cánh chuồn viền kim tuyến
with k.theo("dau"), vua_dau(k):
    with k.chat("vai-nhuom", .3):
        k.tien("#1c1820", [(1.755, .272, .262, 0, -.02), (1.80, .273, .263, 0, -.02), (1.88, .268, .258, 0, -.02), (1.93, .245, .228, 0, -.03), (1.955, .19, .175, 0, -.04), (1.96, .10, .09, 0, -.06)], 28)
        k.tien("#1c1820", [(1.88, .19, .10, 0, -.12), (2.0, .182, .098, 0, -.13), (2.10, .172, .092, 0, -.135), (2.15, .145, .075, 0, -.14), (2.165, .08, .04, 0, -.14)], 24)
        for s in (1, -1):
            T = np.linspace(0, 1, 13)
            R = np.interp(T, [0, .15, .45, .75, .93, 1], [.018, .045, .072, .066, .035, .006])
            g = np.stack([s * (.24 + .52 * T), 1.83 + .06 * T + .03 * np.sin(T * PI), -.12 - .05 * T * T], 1)
            V = np.concatenate([g + np.array((0, 1, 0)) * (R * u)[:, None] + np.array((0, 0, .012 * (1 - u * u))) for u in (-1, -.5, 0, .5, 1)])
            F = [[q * 13 + p, q * 13 + p + 1, q * 13 + p + 14, q * 13 + p + 13] for q in range(4) for p in range(12)]
            F = F if s > 0 else [f[::-1] for f in F]
            k.them(V, F, "#2a2430").them(V - (0, 0, .004), [f[::-1] for f in F], "#2a2430")
            with k.chat("vang"):
                k.ong("#d9a63a", np.concatenate([V[:13], V[52:][::-1]]), .0065, 5).ong("#d9a63a", V[26:39] + (0, 0, .002), .004, 4)
                k.cau("#e8b02c", *(g[-1] + (s * .012, 0, 0)), .024, muc=2)
    with k.chat("vang"):
        k.vanh("#d9a63a", 0, 1.768, -.02, .270, .012, canh=28, ngang=6).vanh("#d9a63a", 0, 1.905, -.024, .256, .005, canh=28, ngang=4)
        for i in range(10):  # cánh hoa vàng quanh ngọc
            b = i * TAU / 10
            k.cau("#e8b02c", math.sin(b) * .040, 1.842 + math.cos(b) * .040, .245, .017, .017, .010, 1)
    with k.chat("ngoc"):
        k.cau("#b8203a", 0, 1.842, .250, .026, .026, .016, muc=2)
xong(k, ao=.05)

# ===== THÂN ÁO =====
_than = [None]


def vong_than(eo=.150, hong_=(.198, .145), day=.82, tren=1.41, them_=0.0, nu_=False):
    """Bảng vòng thân người: hông, eo, lồng ngực, cầu vai dốc liền từ cổ ra mỏm vai (cơ thang), rồi chân cổ."""
    n = .007 if nu_ else 0
    v = [(day, hong_[0], hong_[1] * .95, hong_[1]), (.90, .186, .132, .137), (.97, eo + (.186 - eo) * .42, .121, .122), (1.04, eo, .062 + eo * .37, .040 + eo * .42), (1.11, eo + (.186 - eo) * .58, .121, .112), (1.18, .189 - n, .131, .122),
         (1.245, .204 - n, .126, .126), (1.290, .214, .112, .118), (1.318, .215, .097, .107), (1.338 - n * .6, .198, .084, .097, -.004), (1.358 - n * .8, .167, .076, .091, -.008), (1.377 - n * .5, .117, .068, .084, -.011), (1.391, .083, .062, .077, -.012), (1.402, .065, .059, .069, -.012)]
    v = [q for i, q in enumerate(v) if q[0] <= tren and (i == 0 or q[0] > day + .025)]
    d = lambda y: .006 + them_ * (1 if y < 1.27 or them_ < 0 else .45)
    return [(y, a + d(y), b + d(y), c + d(y), 0, *(z or [0])) for y, a, b, c, *z in v]


def than(k, eo=.150, hong_=(.198, .145), day=.82, nep=1.0, ng=0.0, cung=None, tren=1.41, them_=0.0, ny=19):
    """Thân áo từ gấu tới cổ, có cơ ngực, bả vai, rãnh lưng; nếp kéo ở nách, nếp dồn ở eo, gấu rủ. ng: độ nhô của ngực nữ."""
    v = vong_than(eo, hong_, day, tren, them_, ng > 0)

    def nhan(a, y):
        a = np.where(a > PI, a - TAU, a)
        b = np.abs(a)
        d = .0042 * np.exp(-((y - 1.02) / .07) ** 2) * np.sin(y * 105 + 3 * b) * np.abs(np.sin(a)) ** .7
        d += .0060 * np.clip((1.0 - y) / .16, 0, 1) * np.cos(6 * a + 1.4 * np.sin(2 * a))
        d += .0034 * np.exp(-((y - 1.19) / .065) ** 2) * np.sin(y * 85 - 7 * np.abs(np.sin(a)))
        d = d * nep
        if ng:  # bầu ngực, chân ngực thu vào
            d += (.006 + ng) * np.exp(-((b - .56) / .40) ** 2 - ((y - 1.172) / np.where(y > 1.172, .064, .050)) ** 2) - .003 * np.exp(-(a / .8) ** 2 - ((y - 1.105) / .03) ** 2)
        else:  # tấm ngực nam phẳng rộng
            d += .0085 * np.exp(-((b - .52) / .42) ** 2 - ((y - 1.205) / .050) ** 2)
        d += .0055 * np.exp(-((b - 2.45) / .34) ** 2 - ((y - 1.250) / .055) ** 2) - .0070 * np.exp(-((b - PI) / .20) ** 2 - ((y - 1.13) / .13) ** 2)
        return d
    _than[0] = muot([(*q[:4], q[5]) for q in v], 90), nhan
    return ong_vai(k, v, 28 if cung is None else 27, ny, nhan, gau=.018, cung=cung)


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
            V.append(tren_than(a, min(e[1], 1.401), d + .0015))
    F = [[j * 5 + i, j * 5 + i + 1, j * 5 + 6 + i, j * 5 + 5 + i] for j in range(len(D) - 1) for i in range(4)]
    return k.them(V, F, c)


def nut(k, c, x, y, r=.0075):
    z = z_than(y, x)
    k.cau(c, x, y, z + .003, r, r, r * .45, 1)


def co_dung(k, c=TRANG, r=0.0, cung=(.10, TAU - .10)):
    ong_vai(k, [(1.386, .092 + r, .071 + r, .085 + r, 0, -.012), (1.401, .071 + r, .066 + r, .074 + r, 0, -.012), (1.432, .0640 + r, .0625 + r, .0665 + r, 0, -.012)], 24, 4, c=c, cung=cung)
    ong_vai(k, [(1.402, .0645 + r, .062 + r, .068 + r, 0, -.012), (1.432, .063 + r, .0615 + r, .0655 + r, 0, -.012)], 24, 2, c="#9a9a9a", cung=cung)


def co_be(k, c=TRANG, d=.007):
    """Cổ bẻ áo sơ mi: lá cổ gập từ chân cổ xuống nằm trên cầu vai, hai mũi cổ chúi xuống ngực. d: cách mặt áo."""
    n = 23
    A = np.linspace(.13, TAU - .13, n)
    b = np.minimum(A, TAU - A)
    dinh_ = lambda r, y: np.stack([np.sin(A) * (.0645 + r), np.full(n, y), np.cos(A) * (np.where(np.cos(A) > 0, .0625, .0675) + r) - .012], 1)
    day_ = np.array([tren_than(a, y, d) for a, y in zip(A, 1.381 - .038 * np.exp(-((b - .28) / .42) ** 2))])
    tren_ = dinh_(.003, 1.424)
    giua_ = (day_ + tren_) / 2 + np.stack([np.sin(A), 0 * A + .5, np.cos(A)], 1) * .004
    V = [dinh_(-.002, 1.386), dinh_(-.001, 1.424), dinh_(.001, 1.428), tren_, giua_, day_, day_ - np.stack([np.sin(A), 0 * A, np.cos(A)], 1) * (d - .001)]
    k.them(np.concatenate(V), [[q * n + p + 1, q * n + p, q * n + n + p, q * n + n + p + 1] for q in range(6) for p in range(n - 1)], np.outer(np.repeat([.5, .7, 1, 1, 1, .96, .5], n), mau(c)))


def hoa_theu(k, x, y, z, s=.03, c=TRANG):
    """Bông thêu phẳng nằm trên mặt vải: năm cánh, nhuỵ và hai lá. Mỗi cánh một hình sáu cạnh cho nhẹ."""
    q = np.arange(6) * TAU / 6
    with k.tai(x, y, z, ry=math.atan2(x, z) * .85):
        def canh_(cx, cy, rx, ry, a, d, mau_):
            u, v = np.cos(q) * rx, np.sin(q) * ry
            k.them(np.stack([cx + u * math.cos(a) - v * math.sin(a), cy + u * math.sin(a) + v * math.cos(a), np.full(6, d)], 1), [list(range(6))], mau_)
        for i in range(5):
            a = i * TAU / 5 + x * 40
            canh_(math.cos(a) * s * .5, math.sin(a) * s * .5, s * .38, s * .25, a, .0022, c)
        canh_(0, 0, s * .17, s * .17, 0, .0032, "#a8a8a8")
        for w in (1, -1):
            canh_(w * s * 1.05, -s * .55, s * .42, s * .13, w * .6, .0022, "#cccccc")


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
        than(k, .160, (.200, .148), .78)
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
        than(k, .148, (.224, .176), .66, ng=.012, them_=.004)
        for s in (1, -1):
            tui(k, s * .095, .79, .105, .115)
            dai_vai(k, "#e6e6e6", giua(1.35, .67, 12, .002, s * .05), .009)
    with mang(k, "phu"):
        ong_vai(k, [(1.386, .096, .072, .088, 0, -.012), (1.398, .078, .068, .079, 0, -.012), (1.407, .064, .060, .069, 0, -.012)], 24, 3)
        for i in range(6):
            nut(k, TRANG, .0, 1.33 - i * .105, .0075)
xong(k)
k = Khoi("ao-ngu-than")
with k.theo(w_than):
    with mang(k, "ao"):
        than(k, .164, (.205, .150), .88)
        co_dung(k)
        VAT = [(.0, 1.385), (-.22, 1.345), (-.55, 1.295), (-.95, 1.235), (-1.25, 1.15), (-1.35, 1.05), (-1.38, .96), (-1.40, .89)]  # đường vạt cài sang nách phải
        dai_vai(k, "#cfcfcf", [tren_than(a, y, .0025) for a, y in muot(VAT, 14)], .008)
    with k.chat("vai"):
        ong_vai(k, [(1.42, .0615, .060, .064, 0, -.012), (1.438, .061, .0595, .0635, 0, -.012)], 24, 2, cung=(.08, TAU - .08), c="#f1ece0")
    with k.o("phu"), k.chat("vang"):
        for a, y in ((-.04, 1.405), (-.42, 1.318), (-1.05, 1.21), (-1.34, 1.07), (-1.39, .93)):
            p = tren_than(a, min(y, 1.39), .006)
            k.cau(TRANG, *p, .0085, muc=1)
    with mang(k, "phu"):
        for a, y in ((.44, 1.19), (-.42, 1.15), (.34, 1.07), (-.40, 1.035)):  # hoa văn chữ thọ tròn dệt chìm
            p = tren_than(a, y, .003)
            k.vanh(TRANG, *p, .030, .0014, rx=PI / 2, ry=a * .9, canh=14, ngang=3)
            k.cau(TRANG, *p, .009, .009, .0016, 1, xoay_=(0, a * .9, 0))
xong(k)
k = Khoi("ao-dai")
with k.theo(w_than):
    with mang(k, "ao"):
        than(k, .126, (.186, .136), .86, .55, ng=.017)
        co_dung(k)
        dai_vai(k, "#dcdcdc", [tren_than(a, y, .002) for a, y in muot([(-.05, 1.38), (-.5, 1.30), (-1.0, 1.23), (-1.35, 1.12), (-1.42, 1.0), (-1.45, .88)], 12)], .003)
    with mang(k, "phu"):
        ong_vai(k, [(1.428, .0650, .0635, .0675, 0, -.012), (1.435, .0650, .0635, .0675, 0, -.012)], 24, 2, cung=(.10, TAU - .10))
        for x, y, s in ((-.06, 1.25, .022), (.05, 1.215, .019), (-.02, 1.16, .018), (.07, 1.12, .015), (.02, 1.07, .015)):
            hoa_theu(k, x, y, z_than(y, x) + .001, s)
xong(k)
k = Khoi("ao-tu-than")
with k.theo(w_than):
    with mang(k, "phu"):  # yếm: mép trên ngang dưới xương đòn, dây vòng qua cổ
        than(k, .132, (.158, .118), .95, .4, ng=.012, cung=(-1.25, 1.25), tren=1.338, them_=-.006, ny=12)
        dai_vai(k, "#e2e2e2", [tren_than(a, 1.326, .001) for a in np.linspace(-.9, .9, 13)], .005)
        for q in (1, -1):
            k.ong("#e2e2e2", [tren_than(q * .42, 1.328, .003), (q * .050, 1.362, .066), (q * .066, 1.396, .010), (q * .055, 1.402, -.052), (0, 1.402, -.088)], .0028, 5)
    with mang(k, "ao"):  # áo mở phía trước
        than(k, .142, (.196, .146), .88, .8, ng=.016, cung=(.50, TAU - .50), tren=1.395)
        for s in (1, -1):
            dai_vai(k, "#d2d2d2", [tren_than(s * .53, y, .002) for y in np.linspace(1.392, .89, 13)], .010)
    with da(k):  # ngực trên, xương đòn, hõm cổ
        def don(a, y):
            b = np.abs(np.where(a > PI, a - TAU, a))
            return .0050 * np.exp(-((y - 1.360 + .006 * b) / .0065) ** 2) * chuyen(b, .10, .28) * (1 - chuyen(b, .9, 1.4)) - .0035 * np.exp(-((y - 1.374) / .007) ** 2) * (b < 1.2)
        ong_vai(k, [q for q in vong_than(.14, them_=-.0085, nu_=True) if q[0] > 1.28], 24, 15, don)
    with mang(k, "dai"):  # thắt lưng lụa quấn, nút buộc
        ong_vai(k, [(.940, .188, .148, .150), (.98, .176, .142, .138), (1.02, .166, .136, .126), (1.055, .166, .136, .124)], 24, 8, lambda a, y: .0035 * np.sin(y * 210 + 1.2 * np.sin(a * 2)), gau=.006)
        k.cau(TRANG, .03, .995, .152, .020, .017, .013, 2)
        for s in (1, -1):
            lon(k, [(.03 + s * .008, .998, .156), (.03 + s * .034, 1.012, .164), (.03 + s * .046, .990, .160), (.03 + s * .012, .990, .156)], .011, .3, (.6, 1, 1, .6), 1, ra=(0, 0, 1))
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
        than(k, .130, (.182, .134), .93, .5, ng=.019)
        co_dung(k)
    with mang(k, "dai"):
        ong_vai(k, [(.890, .200, .152, .154), (.93, .193, .148, .150), (.965, .182, .143, .142), (1.0, .170, .138, .130)], 26, 8, lambda a, y: .003 * np.sin(y * 230 + np.sin(a * 2)), gau=.006)
    with k.chat("thep"):
        for i in range(7):
            y = 1.350 - i * .050
            z = z_than(y) + .003
            for s in (1, -1):
                k.cau("#e2e6ea", s * .015, y + .005, z, .013, .007, .0025, 1, xoay_=(0, 0, s * .5)).cau("#cfd5da", s * .012, y - .006, z, .009, .005, .0025, 1)
            k.cau("#f4f6f8", 0, y, z + .002, .004, muc=1)
        q = np.linspace(-.5 * PI, .5 * PI, 15)
        k.ong("#dfe3e8", [(math.sin(a) * .088, 1.392 - .066 * math.cos(a), .022 + .078 * math.cos(a)) for a in q], .004, 6)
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
            return manh * (d + .006 * np.clip((1.0 - y) / .16, 0, 1) * np.cos(a * so + 1) * (so > 4)) * np.clip((1.29 - y) / .08, 0, 1)
        with k.theo(w_tay(i)):
            with mang(k, "ao"):
                lech = lambda y: -s * .021 * chuyen(y, .86, 1.22)  # vai thu vào sát thân, cánh tay hơi dang xuống bàn tay
                g = [(y, r, r * 1.04, r * 1.06, lech(y), 0) for y, r in vong[::-1]]
                g += [(1.245, r0 + .002, r0 * 1.06, r0 * 1.06, lech(1.3), 0)] + [(1.274 + .055 * math.sin(q), .0545 * math.cos(q), .056 * math.cos(q), .060 * math.cos(q), lech(1.3) - s * .010 * math.sin(q), -.003 * math.sin(q)) for q in (0, .5, .95, 1.3, 1.54)]
                ong_vai(k, g, 12, 18 if vong[-1][0] < 1 else 14, nhan, tam=(x, 0), gau=.012, dau=True)
            with da(k):
                g = [(.80, .0185, .0235, .0235), (.84, .0190, .0240, .0240), (.90, .0260, .029, .030), (.96, .0345, .037, .038), (1.005, .0355, .037, .038), (1.045, .0325, .033, .038), (1.09, .0360, .040, .038), (1.14, .0405, .046, .043), (1.19, .0410, .045, .045)]
                ong_vai(k, [(*q, -s * .021 * chuyen(q[0], .86, 1.22), 0) for q in g if q[0] <= da_tu], 12, 13 if da_tu > 1 else 5, tam=(x, 0))
        with k.theo(f"tay_{i}"):
            ban_tay(k, i, s)
    xong(k)


tay("tay-cut", [(1.2, .054), (1.14, .056), (1.085, .060)], da_tu=1.2)
tay("tay-dai", [(1.2, .053), (1.12, .049), (1.045, .044), (.985, .046), (.91, .039), (.835, .032)])
tay("tay-rong", [(1.2, .054), (1.06, .058), (.95, .068), (.87, .082), (.84, .088)], so=5)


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
            ong_vai(k, [(.752, .085, .066, .080), (.785, .160, .104, .116), (.84, .181, .122, .134), (.90, .177, .122, .130), (.968, .146, .108, .107)], 22, 9, lambda a, y: .003 * np.sin(y * 70 + 3 * np.abs(np.sin(a))), dau=True)
        for i, s in ((0, -1), (1, 1)):
            with k.theo(w_chan(i)):
                ong_vai(k, [(y, r, r * 1.05, r * 1.08, 0, 0) for y, r in ong_], 14, 14 if ong_[0][0] < .3 else 10, nhan_ong(1, rong), tam=(s * .1, 0), gau=.02)
    for i, s in ((0, -1), (1, 1)):
        with k.theo(w_chan(i)), da(k):
            chan_tran(k, s, ong_[0][0] > .3)
        dep(k, i, s)
    xong(k)


def chan_tran(k, s, dai=True):
    """Cẳng chân: mắt cá, bắp chân phía sau, xương bánh chè."""
    g = [(.06, .030, .034, .036), (.10, .0305, .032, .036), (.15, .032, .034, .038), (.24, .042, .040, .052), (.33, .047, .044, .058), (.40, .045, .045, .050), (.45, .047, .051, .046), (.52, .052, .054, .052)]
    ong_vai(k, g if dai else g[:4], 10, 11 if dai else 4, tam=(s * .1, 0))


quan("quan-gon", [(.10, .055), (.2, .058), (.34, .065), (.45, .070), (.52, .074), (.65, .085), (.80, .094)])
quan("quan-rong", [(.075, .114), (.2, .106), (.34, .097), (.45, .090), (.52, .088), (.65, .088), (.80, .095)], True)
quan("quan-dui", [(.40, .087), (.45, .085), (.52, .085), (.65, .088), (.80, .095)])

for ten, thai in (("vay-dai", False), ("vay-thai", True)):
    k = Khoi(ten)
    with k.theo(w_vay):
        with mang(k, "quan"):
            g = [(.09, .225, .205), (.2, .215, .192), (.45, .204, .172), (.7, .200, .152), (.86, .184, .136), (.98, .146, .110)] if thai else [(.075, .315, .30), (.2, .285, .268), (.45, .24, .215), (.7, .205, .165), (.86, .184, .138), (.98, .146, .110)]
            m = 5 if thai else 11
            sau = .006 if thai else .022
            ong_vai(k, [(y, a, b, b, 0, 0) for y, a, b in g], 40 if thai else 44, 9, lambda a, y: sau * np.clip((.98 - y) / .8, 0, 1) ** .7 * np.cos(a * m + .8 * np.sin(a * 2) + (1 - y)) + .002 * np.sin(a * 23 + y * 9), gau=.022)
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
def ta(k, vong, cung, so=7, nep=.012, canh=16, theu=()):
    """Tà áo: tấm vải cong có nếp rủ sâu dần xuống gấu, viền may ở mép."""
    y0, y1 = vong[0][0], vong[-1][0]
    nhan = lambda a, y: nep * np.clip((y1 - y) / (y1 - y0), 0, 1) ** 1.2 * np.cos(a * so + .9 * np.sin(a * 1.7 + y * 2)) + .0015 * np.sin(a * 17 + y * 14)
    v = [(y, a, b, b, 0, 0) for y, a, b in vong]
    M = muot(v, 10)
    diem = lambda a, y, d=0: (math.sin(a) * (np.interp(y, M[:, 0], M[:, 1]) + float(nhan(np.array([a]), y)[0]) + d), y, math.cos(a) * (np.interp(y, M[:, 0], M[:, 2]) + float(nhan(np.array([a]), y)[0]) + d))
    with mang(k, "ao"):
        ong_vai(k, v, canh, 10, nhan, cung=cung)
        for a in cung:
            k.ong("#d4d4d4", [diem(a, y) for y in M[:, 0]], .0028, 3)
        k.ong("#d4d4d4", [diem(a, y0) for a in np.linspace(*cung, canh)], .0028, 3)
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
ta_mot("ta-tu-sau", tu, (PI - 1.62, PI + 1.62), "sau", so=9, nep=.018, canh=24)

# ===== PHỤ KIỆN =====
k = Khoi("phu-khan-ran")
with k.theo("nguc"), k.chat("vai"):
    n, m = 28, 4
    R = lambda b: .092 + .032 * math.cos(b)
    for i in range(n):
        for j in range(8):
            V = [((R(b) + .012 * math.sin(a * 3)) * math.sin(a), 1.392 + .030 * math.sin(b) - .022 * math.cos(a), (R(b)) * math.cos(a) * .95 - .006) for a in (i * TAU / n, (i + 1) * TAU / n) for b in (j * TAU / 8, (j + 1) * TAU / 8)]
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
        n, V, C = 48, [], []  # mặt nón lợp lá xếp nan quạt, thành đứng, lòng nón có khua
        a = np.arange(n) * TAU / n
        for y, r, sg in ((-.030, .388, .75), (-.028, .398, .9), (.000, .400, 1), (.030, .398, 1.05), (.038, .385, .9), (.040, .30, 1.03), (.041, .20, .97), (.042, .10, 1.03), (.043, .012, .9), (.030, .010, .5), (.030, .38, .62), (-.030, .384, .7)):
            V.append(np.stack([np.sin(a) * r, y + .0016 * (np.arange(n) % 2) * (r > .05), np.cos(a) * r], 1))
            C.append(np.outer(sg * np.array([.92, 1.0, .96, 1.05])[np.arange(n) % 4], mau("#d9c48e")))
        with k.chat("phang"):
            k.them(np.concatenate(V), [[q * n + p, q * n + (p + 1) % n, (q + 1) * n + (p + 1) % n, (q + 1) * n + p] for q in range(11) for p in range(n)], np.concatenate(C))
        with k.chat("go-tron"):
            k.vanh("#a9803f", 0, .038, 0, .392, .0045, canh=30, ngang=4).vanh("#a9803f", 0, -.030, 0, .392, .0045, canh=30, ngang=4)
            k.tien("#b08a4c", [(.028, .125), (-.045, .118), (-.045, .112), (.028, .118)], 20, dau=False)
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
k = Khoi("mu-phot")  # mũ phớt nỉ: chóp bóp hai má, rãnh giữa, vành uốn, đai lụa
with k.theo("dau"):
    with mang(k, "mu"):
        ong_vai(k, [(1.712, .120, .130, .130, 0, -.012), (1.76, .117, .127, .127, 0, -.012), (1.808, .107, .117, .114, 0, -.014), (1.834, .092, .104, .100, 0, -.014), (1.843, .066, .080, .074, 0, -.014), (1.845, .035, .046, .042, 0, -.014), (1.845, .004, .006, .006, 0, -.014)], 32, 15, dau=True)
        V = k.V[-1]
        t = chuyen(V[:, 1], 1.75, 1.84)
        V[:, 0] *= 1 - .30 * t * np.exp(-((V[:, 2] - .085) / .055) ** 2)
        V[:, 1] += t * (.010 * np.clip(V[:, 2] / .1, -1, 1) - .026 * np.exp(-(V[:, 0] / .030) ** 2) * (np.abs(V[:, 2] + .012) < .085))
        ong_vai(k, [(1.712, .116, .126, .126, 0, -.012), (1.708, .150, .166, .160, 0, -.012), (1.7105, .182, .202, .190, 0, -.012), (1.713, .1835, .2035, .1915, 0, -.012), (1.7155, .181, .201, .189, 0, -.012), (1.713, .150, .166, .160, 0, -.012), (1.718, .118, .128, .128, 0, -.012)], 32)
        V = k.V[-1]
        q = np.clip((np.hypot(V[:, 0], V[:, 2]) - .12) / .07, 0, 1.2)
        V[:, 1] += q * (.020 * (V[:, 0] / .18) ** 2 - .016 * np.clip(V[:, 2] / .2, 0, 1) + .008 * np.clip(-V[:, 2] / .2, 0, 1))
    with k.chat("vai"):
        ong_vai(k, [(1.715, .1215, .1315, .1315, 0, -.012), (1.720, .1225, .1325, .1325, 0, -.012), (1.742, .1210, .1310, .1310, 0, -.012), (1.744, .1175, .1275, .1275, 0, -.012)], 28, c="#241c1a")
        k.hop("#2e2422", .1235, 1.731, .004, .006, .022, .030, vat=.002)
xong(k, dam=.4, ao=.05)
k = Khoi("mu-len")  # mũ len đan gân, gấp vành, quả bông
with k.theo("dau"), mang(k, "mu"):
    gan = lambda a, t: .0024 * np.cos(a * 22) + .008 * np.exp(-((t - .35) / .3) ** 2)
    vom(k, TRANG, ([0, 60, 110, 180], [1.715, 1.705, 1.675, 1.650]), .025, 88, 7, gan)
    n = 88
    a = np.arange(n) * TAU / n
    do = np.abs(np.degrees(np.where(a > PI, a - TAU, a)))
    V = []
    for dy, d in ((0, .018), (-.006, .027), (.000, .034), (.016, .036), (.034, .034), (.040, .029), (.036, .020)):  # vành gấp
        P = ep(np.stack([np.sin(a) * .104, np.interp(do, [0, 60, 110, 180], [1.703, 1.693, 1.662, 1.636]) + dy, np.cos(a) * .116 - .012], 1), d + .0026 * np.cos(a * 22))
        V.append(P)
    k.them(np.concatenate(V), [[q * n + p, q * n + (p + 1) % n, (q + 1) * n + (p + 1) % n, (q + 1) * n + p] for q in range(6) for p in range(n)], np.outer(np.tile(.90 + .12 * np.cos(a * 22), 7), np.ones(3)))
with k.theo("dau"), mang(k, "mu", "long-nhuom", .2):
    k.cau("#d8d8d8", 0, 1.822, -.022, .024, .022, .024, 2)
    for i in range(46):
        y = 1 - (i + .5) / 46 * 1.8
        b, r = i * 2.39996, math.sqrt(max(0, 1 - y * y))
        d = np.array((math.sin(b) * r, y, math.cos(b) * r))
        lon(k, [(0, 1.822, -.022) + d * q for q in (.016, .027, .034)], .0075, .8, (1, 1, .35), ra=(d[1], d[2], -d[0] + .01))
xong(k, dam=.4, ao=.04)
k = Khoi("mu-tai-tho")  # bờm lông tai thỏ: tai lòng máng, một bên gập nhẹ
with k.theo("dau"):
    for s in (1, -1):
        T = np.linspace(0, 1, 11)
        R = np.interp(T, [0, .12, .35, .62, .85, .96, 1], [.012, .018, .027, .030, .021, .010, .002])
        truc = cong_([(s * .046, 1.785, -.010), (s * .056, 1.85, -.016), (s * .066, 1.92, -.018), (s * .078, 1.985, .0 if s > 0 else -.026)], 11)
        U = np.linspace(-1, 1, 9)
        mat_ = lambda lop, h=1.0: np.array([[p[0] + u * r * h * math.cos(.35), p[1] + abs(u) * .002, p[2] - s * u * r * h * math.sin(.35) + (r * .42 * u * u - .002 if lop == 0 else r * .42 * u * u - .012 * (1 - u ** 4) * min(1, r / .012) - .002)] for p, r in zip(truc, R) for u in U])
        luoi_ = [[q * 9 + p, q * 9 + p + 1, q * 9 + p + 10, q * 9 + p + 9] for q in range(10) for p in range(8)]
        with mang(k, "mu", "long-nhuom", .2):
            k.them(mat_(0), luoi_, TRANG).them(mat_(1), [f[::-1] for f in luoi_], "#ececec")
        with k.chat("long-nhuom", .2):
            k.them(mat_(0, .68)[9:-9] + (0, 0, .0025), luoi_[:64], "#e79aab")
    with mang(k, "mu", "long-nhuom", .2):
        P = ep([(math.sin(a) * .1, 1.655 + math.cos(a) * .1, -.012) for a in np.linspace(-1.62, 1.62, 19)], .017)
        k.ong("#e6e6e6", P, [.004] + [.0085] * 17 + [.004], 7)
xong(k, dam=.3, ao=.04)
k = Khoi("mu-an-ten")  # hai cọng râu bắt sóng của Tí Sao: bờm nhựa, lò xo, quả cầu
with k.theo("dau"), k.chat("nhua"):
    k.ong("#3f8f68", ep([(math.sin(a) * .1, 1.655 + math.cos(a) * .1, -.012) for a in np.linspace(-1.55, 1.55, 19)], .016), .0055, 6)
    for s in (1, -1):
        g, n = np.array((s * .046, 1.785, -.012)), np.array((s * .30, 1, 0)) / math.hypot(.3, 1)
        b = np.array((n[1], -n[0], 0))
        k.ong("#c8ced2", [g + n * (.030 * q / 24) + b * math.cos(q * 1.05) * .0065 + np.array((0, 0, 1)) * math.sin(q * 1.05) * .0065 for q in range(25)], .0016, 4)
        k.cau("#3f8f68", *g, .009, .007, .009, 1)
        k.ong("#6fbf8f", cong_([g + n * .026, g + n * .085, g + n * .145 + (s * .014, 0, .010)], 7), [.0040, .0038, .0036, .0034, .0032, .0030, .0030], 6)
        k.cau("#e8b930", *(g + n * .158 + (s * .017, 0, .012)), .019, .019, .019, 2)
xong(k, dam=.2, ao=.04)
k = Khoi("mu-vuong-mien")  # vương miện: đai vàng liền các mũi nhọn, viền hạt, đá nhỏ
with k.theo("dau"):
    n = 64
    a = np.arange(n) * TAU / n
    mui = 1 - np.abs((a * 8 / TAU + .5) % 1 - .5) * 2  # 1 ở chân mũi, 0 ở kẽ
    mui = np.abs((a * 8 / TAU) % 1 - .5) * 2
    cao_ = 1.782 + .046 * mui ** 1.7
    V, C = [], []
    for h, d, sg in ((0, .000, .8), (0, .004, .95), (.12, .005, 1), (.16, .0025, .9), (.5, .0035, 1), (1, .0065, 1.05), (1, .0035, .9), (.5, .000, .6), (0, .000, .5)):
        V.append(np.stack([np.sin(a) * (.099 + d + .012 * h), 1.746 + (cao_ - 1.746) * h, np.cos(a) * (.106 + d + .012 * h) - .014], 1))
        C.append(np.outer(np.full(n, sg), mau("#e8b02c")))
    with k.chat("vang"):
        k.them(np.concatenate(V), [[q * n + p, q * n + (p + 1) % n, (q + 1) * n + (p + 1) % n, (q + 1) * n + p] for q in range(8) for p in range(n)], np.concatenate(C))
        for i in range(8):
            b = i * TAU / 8
            k.cau("#f0c04a", math.sin(b) * .1165, 1.831, math.cos(b) * .1235 - .014, .0052, muc=1)
    with k.chat("ngoc"):
        for i in range(16):
            b = i * TAU / 16
            r = .0068 if i % 2 == 0 else .0042
            k.cau(("#b8203a", "#f3ead6", "#1f5fa8", "#f3ead6")[i % 4], math.sin(b) * .1075, 1.768 if i % 2 == 0 else 1.762, math.cos(b) * .1145 - .014, r, r * 1.25, r, 1)
xong(k, dam=.2, ao=.04)
k = Khoi("mu-hoa")  # vòng hoa đội đầu: cành lá quấn, hoa năm cánh to nhỏ
with k.theo("dau"):
    vh = lambda a, d=0: np.array((math.sin(a) * (.1165 + d), 1.738 + .014 * math.cos(a), math.cos(a) * (.126 + d) - .014))
    with k.chat("vai-nhuom", .1):
        k.ong("#4a6b34", [vh(a, .002 * math.sin(a * 9)) for a in np.linspace(0, TAU, 33)], .0045, 5)
        for i in range(26):
            a = i * TAU / 26 + .1
            t = np.array((math.cos(a), 0, -math.sin(a)))
            k.la(("#4f7a3a", "#6b8f4a", "#3f6630")[i % 3], vh(a), t * (1 if i % 2 else -1) + (0, .9 if i % 4 < 2 else -.7, 0) + vh(a) * (.5, 0, .5) / .12, .034, .016, None, .2, len_=(math.sin(a), 0, math.cos(a)), dot=3)
        for i in range(13):
            a = i * TAU / 13
            r, c = ((.021, "#d9708c"), (.015, "#efe6da"), (.018, "#d9a03c"), (.014, "#c9584e"))[i % 4]
            r *= 1.4
            n = np.array((math.sin(a), .35, math.cos(a)))
            n /= np.linalg.norm(n)
            u = np.array((math.cos(a), 0, -math.sin(a)))
            v = np.cross(n, u)
            g = vh(a, .007) + (0, .004 * (i % 2), 0)
            for lop in (0, 1):
                for j in range(5):
                    b = j * TAU / 5 + lop * .63
                    d = u * math.cos(b) + v * math.sin(b)
                    k.la(tron(c, "#ffffff", .12 + .16 * lop), g + n * .003 * lop, d + n * (.12 + .45 * lop), r * (1.15 - .35 * lop), r * (1.05 - .3 * lop), tron(c, "#ffffff", .35), -.25, len_=n, dot=3)
            k.cau("#c98f28", *(g + n * .006), r * .26, muc=1)
xong(k, dam=.2, ao=.03)
k = Khoi("mu-tai-nghe")
with k.theo("dau"), k.chat("nhua"):
    P = [(math.sin(a) * .131, 1.640 + math.cos(a) * .160, -.014) for a in np.linspace(-1.48, 1.48, 19)]
    k.ong("#22252b", P, [.006] * 3 + [.0085] * 13 + [.006] * 3, 6)
    for s in (1, -1):
        k.ong("#8d9399", [(s * .131, 1.668, -.014), (s * .134, 1.640, -.014)], .0045, 5)
        with k.tai(s * .106, 1.618, -.016, rz=-s * PI / 2):
            with k.chat("cao-su"):
                k.tien("#1b1c1f", [(-.004, .026, .022), (.000, .041, .034), (.010, .044, .037), (.017, .041, .034)], 18)
            with k.o("mu"):
                k.tien(TRANG, [(.015, .036, .030), (.018, .040, .034), (.029, .038, .032), (.035, .030, .025), (.036, .012, .010)], 18)
            k.tien("#9aa0a6", [(.0355, .013), (.0385, .012), (.039, .004)], 12)
xong(k, dam=.3, ao=.05)
k = Khoi("mu-dau-bep")  # mũ đầu bếp: đai hồ cứng, chóp phồng xếp ly
with k.theo("dau"), mang(k, "mu"):
    ong_vai(k, [(1.706, .1270, .1340, .1360, 0, -.012), (1.74, .1265, .1340, .1360, 0, -.012), (1.778, .125, .134, .135, 0, -.012), (1.783, .121, .130, .131, 0, -.012)], 32, c="#f4f4f4", gau=.006)
    ong_vai(k, [(1.776, .114, .124, .124, 0, -.012), (1.795, .132, .142, .142, 0, -.012), (1.828, .158, .166, .168, 0, -.016), (1.862, .163, .170, .176, .004, -.020), (1.888, .142, .150, .156, .006, -.022), (1.900, .095, .102, .106, .006, -.022), (1.896, .040, .045, .045, .004, -.022), (1.892, .004, .005, .005, .004, -.022)], 72, 14,
            lambda a, y: (.0052 * np.cos(a * 18) + .006 * np.sin(a * 3 + 1) * np.clip((y - 1.80) / .05, 0, 1)) * np.clip((1.905 - y) / .03, .0, 1), dau=True)
xong(k, dam=.4, ao=.05)

for ten in ("ram", "tron", "sao"):
    k = Khoi(f"phu-kinh-{ten}")
    zk = lambda x: .1125 - 2.1 * x * x  # mặt kính uốn nhẹ theo mặt
    b = np.linspace(0, TAU, 20, endpoint=False)
    if ten == "ram":  # gọng to, trên bằng dưới bầu
        o_ = np.stack([np.sign(np.sin(b)) * np.abs(np.sin(b)) ** .7 * (.0285 + .0025 * np.cos(b)), np.sign(np.cos(b)) * np.abs(np.cos(b)) ** .75 * np.where(np.cos(b) > 0, .0175, .0225)], 1)
    elif ten == "tron":
        o_ = np.stack([np.sin(b), np.cos(b)], 1) * .0245
    else:
        r = np.where(np.arange(20) % 4 == 0, .0345, np.where(np.arange(20) % 4 == 2, .0185, .0255))
        o_ = np.stack([np.sin(b), np.cos(b)], 1) * r[:, None]
    gong, r_ = {"ram": ("#17181d", .0023), "tron": ("#7a5228", .0016), "sao": ("#d9307e", .0022)}[ten]
    with k.theo("dau"):
        for s in (1, -1):
            Q = np.array([(s * (.0385 + p), 1.6205 + q, zk(.0385 + p)) for p, q in o_])
            if ten != "tron":
                with k.chat("men"):
                    for d, lat in ((0, 0), (-.0012, 1)):
                        F = [[20, i, (i + 1) % 20] for i in range(20)]
                        k.them(np.r_[Q, [(s * .0385, 1.6205, zk(.0385) + .001)]] + (0, 0, d), F if (s < 0) != (not lat) else [f[::-1] for f in F],
                               np.array([mau({"ram": "#14171d", "sao": "#a83268"}[ten]) * (1 + .8 * max(0, y - 1.6205) / .02) for y in np.r_[Q[:, 1], 1.6205]]))
            with k.chat("nhua"):
                k.ong(gong, np.r_[Q, Q[:2]], r_, 5)
                x1 = .0385 + o_[:, 0].max()
                k.ong(gong, [(s * x1, 1.630, zk(x1)), (s * (x1 + .010), 1.631, zk(x1) - .008), (s * .1075, 1.629, .020), (s * .1085, 1.626, -.024), (s * .1045, 1.606, -.046)], [r_ * 1.3, r_ * 1.3, .0021, .0021, .0024], 5)
        with k.chat("nhua"):
            x1 = .0385 - o_[:, 0].max()
            k.ong(gong, [(-x1, 1.627, zk(x1)), (0, 1.6295, zk(0) + .0015), (x1, 1.627, zk(x1))], r_, 5)
    k.xong(dam=0)

k = Khoi("phu-ba-lo")
with k.theo("nguc"):
    with mang(k, "lung"):
        k.hop(TRANG, 0, 1.11, -.235, .3, .38, .17, vat=.05).hop("#dcdcdc", 0, 1.04, -.335, .22, .17, .06, vat=.025).cau("#efefef", 0, 1.29, -.235, .14, .05, .08, 2)
        for s in (1, -1):
            k.ong("#d0d0d0", [(s * .11, 1.28, -.145), (s * .116, 1.396, -.035), (s * .118, 1.375, .060), (s * .122, 1.30, .118), (s * .128, 1.19, .140), (s * .165, 1.06, .085), (s * .175, 1.0, -.02), (s * .13, .97, -.14)], .015, 6, det=.6)
    k.cau("#ffd23f", 0, 1.1, -.372, .016, muc=1)
xong(k, dam=.4)
k = Khoi("phu-canh-buom")  # bốn cánh mỏng: gân toả từ gốc, viền sẫm có chấm sáng
with k.theo("nguc"):
    m, n = 25, 8
    for s in (1, -1):
        #                     góc đầu, góc cuối, dài, chỗ dài nhất, độ tròn
        for g0, g1, dai_, dinh, tron_ in ((-.10, 1.28, .66, .68, .55), (-1.32, -.02, .45, .42, .50)):
            T = np.linspace(0, 1, m)
            R = dai_ * (.30 + .70 * np.clip(np.sin(PI * T ** (math.log(.5) / math.log(dinh))), 0, 1) ** tron_) * (1 - .025 * (np.cos(T * TAU * 6) > .3))
            V, C = [], []
            for h in np.linspace(.02, 1, n):
                for t, r in zip(T, R):
                    a, q = g0 + (g1 - g0) * t, r * h
                    gan_ = .5 + .5 * math.cos(t * TAU * 6)
                    V.append((s * (.030 + math.cos(a) * q), 1.18 + math.sin(a) * q, -.165 - .34 * q + .16 * q * q + .006 * gan_ * h))
                    vien = float(chuyen(np.array(h), .74, .88)) + float(chuyen(np.array(abs(t - .5)), .44, .49)) * .8
                    C.append(np.ones(3) * max(.10, (1 - .5 * gan_ ** 8) * (1.0 - .25 * (1 - h)) * (1 - min(1, vien) * .88)))
            F = [[q * m + p, q * m + p + 1, (q + 1) * m + p + 1, (q + 1) * m + p] for q in range(n - 1) for p in range(m - 1)]
            if s > 0:
                F = [f[::-1] for f in F]
            V = np.array(V)
            with mang(k, "lung", "vai-nhuom", .15):
                k.them(V, F, np.array(C)).them(V - (0, 0, .003), [f[::-1] for f in F], np.array(C))
            with k.chat("phang"):  # chấm sáng ở viền
                for t in range(4, m - 3, 4):
                    p = V[(n - 1) * m + t] * .10 + V[(n - 2) * m + t] * .90
                    k.cau("#efe6cc", *p, .0095, .0095, .0045, 1)
    with k.chat("vai"):  # thân đệm và dây đeo
        k.ong("#3a2a20", [(0, 1.29, -.150), (0, 1.22, -.165), (0, 1.12, -.160), (0, 1.03, -.140)], [.008, .018, .016, .005], 8)
        for s in (1, -1):
            k.ong("#3a2a20", [(s * .010, 1.26, -.150), (s * .10, 1.385, -.080), (s * .118, 1.396, -.02), (s * .125, 1.36, .070), (s * .165, 1.26, .100), (s * .200, 1.17, .02), (s * .15, 1.12, -.115), (s * .01, 1.13, -.155)], .005, 5)
xong(k, dam=.1)
k = Khoi("phu-ao-choang")


def w_choang(V):
    y = V[:, 1]
    a, b = chuyen(y, 1.12, 1.3), chuyen(y, .55, .8)
    return {"nguc": a, "ta_sau": (1 - a) * b, "ta_sau2": (1 - a) * (1 - b)}


with k.theo(w_choang), mang(k, "lung"):  # choàng qua vai, chụm ở cổ, rủ nếp sâu dần
    #    y    rx    rz    nửa cung (0 là sau lưng)
    B = muot([(1.428, .080, .096, 2.35), (1.404, .122, .116, 2.15), (1.376, .185, .128, 1.85), (1.335, .245, .142, 1.62), (1.26, .278, .180, 1.44), (1.10, .305, .240, 1.32), (.86, .310, .250, 1.20), (.62, .340, .290, 1.16), (.38, .372, .325, 1.14)], 19)
    m, V, C = 33, [], []
    U = np.linspace(-1, 1, m)
    for lop in (0, 1):
        for y, rx, rz, cu in B:
            h = min(1, max(0, (1.36 - y) / .9))
            nh = np.cos(U * 21 + .8 * np.sin(U * 5)) * .026 * h ** .7
            V.append(np.stack([np.sin(U * cu) * (rx + nh - lop * .004), y + .012 * np.cos(U * 3) * h , -.012 - np.cos(U * cu) * (rz + nh - lop * .004)], 1))
            C.append(np.outer((.92 + nh / .026 * .08) * (.55 if lop else 1), np.ones(3)))
    F, n = [], len(B)
    for lop in (0, 1):
        for q in range(n - 1):
            for p in range(m - 1):
                f = [lop * n * m + e for e in (q * m + p, q * m + p + 1, (q + 1) * m + p + 1, (q + 1) * m + p)]
                F.append(f if not lop else f[::-1])
    V = np.concatenate(V)
    k.them(V, F, np.concatenate(C), uv=np.stack([np.tile(U * .4, 2 * n), V[:, 1]], 1))
    ong_vai(k, [(1.412, .092, .082, .102, 0, -.012), (1.430, .084, .078, .097, 0, -.012), (1.446, .087, .081, .100, 0, -.012), (1.436, .077, .072, .090, 0, -.012)], 25, c="#e4e4e4", cung=(.62, TAU - .62))  # cổ đứng
with k.theo("nguc"), k.chat("vang"):  # móc cài và dây xích
    for s in (1, -1):
        k.cau("#d9a63a", s * .056, 1.398, .062, .011, .011, .006, 1)
    k.ong("#d9a63a", cong_([(-.056, 1.398, .064), (-.03, 1.366, .090), (.03, 1.366, .090), (.056, 1.398, .064)], 9), .0028, 5)
xong(k, dam=.3)
k = Khoi("phu-dan")  # đàn ghi ta đeo chéo sau lưng
with k.theo("nguc"):
    with k.tai(0, 1.08, -.23, rz=.6):
        with k.o("lung"):
            k.cau(TRANG, 0, -.16, 0, .17, .16, .05, 2).cau(TRANG, 0, .06, 0, .13, .13, .045, 2)
        k.cau("#2b1c14", 0, -.03, -.045, .05, .05, .012, 2).hop("#5a3a24", 0, .36, -.03, .045, .5, .03, vat=.008).hop("#2b1c14", 0, .64, -.03, .075, .12, .03, vat=.01)
        for x in (-.012, 0, .012):
            k.ong("#e8e8e8", [(x, -.2, -.062), (x, .6, -.052)], .002, 3)
    k.ong("#3a2a20", [(-.17, 1.3, -.14), (-.115, 1.396, -.03), (-.085, 1.350, .090), (.06, 1.16, .165), (.2, .98, .08), (.2, .96, -.12)], .015, 5)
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
    for i in range(17):  # mào liền: các lọn dày chồng nhau, cao nhất ở đỉnh, ngả ra sau
        a = -.98 + i * .155
        for x in (-.009, .009):
            b = a + (.06 if x > 0 else 0)
            p = ep([(x * 1.4, 1.655 + math.cos(b) * .1, -.012 - math.sin(b) * .1)], [-.002])[0]
            n = (p - GIUA_DAU) / np.linalg.norm(p - GIUA_DAU)
            cao = .066 - .020 * abs(b - .1) + rng.uniform(-.006, .006)
            lon(k, cong_([p, p + n * cao * .5 + (-x * .2, 0, -.003), p + n * cao + (-x * .9, 0, -.020)], 5), .0165, .62, (1, 1.15, .95, .22), ra=(math.copysign(1, x), 0, 0))
xong(k, ao=.03)

# ===== ÁO MỚI =====
k = Khoi("ao-hoodie")
with k.theo(w_ao):
    with mang(k, "ao"):
        than(k, .174, (.198, .150), .76, 1.3, them_=.008)
        ong_vai(k, [(.752, .208, .156, .160), (.785, .216, .163, .167), (.812, .219, .166, .170)], 40, 4, lambda a, y: .0022 * np.cos(a * 20), gau=.008, c="#dcdcdc")  # bo gấu len
        tui(k, 0, .925, .20, .13, "#e4e4e4", False)
        # mũ trùm gập sau gáy: cuộn vải dày sau, thon ra hai bên cổ, đuôi rủ xuống lưng
        k.nan([((0, 1.398, -.098), (.080, .036, .042), 0, TRANG), ((0, 1.350, -.128), (.082, .055, .026), 0, TRANG)] + [((q * x, y, z), (rx, .026, rz), 0, TRANG) for q in (1, -1) for x, y, z, rx, rz in ((.066, 1.398, -.060, .032, .045), (.076, 1.392, -.015, .022, .042), (.062, 1.380, .032, .020, .034), (.036, 1.364, .064, .022, .020))], .012, 4, .4)
    with mang(k, "phu"):
        for s in (1, -1):
            k.ong(TRANG, [(s * .036, y, z_than(y, .036) + (.014 if y > 1.35 else .005)) for y in (1.358, 1.33, 1.28, 1.23, 1.17)], .0035, 5)
        dai_vai(k, TRANG, [tren_than(a, 1.075, .004) for a in np.linspace(-.42, .42, 9)], .014)
xong(k)
k = Khoi("ao-vest")
with k.theo(w_ao):
    with k.chat("vai-nhuom", .12):  # ngực áo sơ mi trắng lộ trong ve áo; vải mịn, không lấy ảnh màu
        than(k, .150, (.140, .100), 1.0, .5, cung=(-.70, .70), them_=-.010, ny=16)
        co_be(k, "#f4f1ea", .009)
    with mang(k, "ao"):
        T, F = np.linspace(0, 1, 19), []
        than(k, .162, (.202, .150), .74, .6, cung=(.10, TAU - .10), them_=.006, tren=1.395)
        S = k.V[-1]  # hai vạt trước khép ở bụng, mở chữ V lên cổ
        a = np.tile(np.linspace(.10, TAU - .10, 27), len(S) // 27)
        a = np.where(a > PI, a - TAU, a)
        mo = np.interp(S[:, 1], [.74, .86, .99, 1.10, 1.36], [.20, .02, .0, .13, .62])
        moi = np.where(np.abs(a) < 1.2, np.sign(a) * (mo + (np.abs(a) - .10) / 1.10 * (1.2 - mo)), a)
        ban = np.hypot(S[:, 0], S[:, 2])
        for j in np.nonzero(np.abs(a) < 1.2)[0]:
            p = tren_than(float(moi[j]), float(S[j, 1]), 0)
            S[j, 0], S[j, 2] = p[0], p[2]
        for s in (1, -1):  # ve áo
            Y = np.linspace(1.385, 1.0, 8)
            m_ = np.interp(Y, [.99, 1.10, 1.36], [.0, .13, .62])
            w = np.array([.10, .20, .34, .40, .33, .24, .14, .03])
            V = [tren_than(s * (a_ + w_ * u), y, .003 + .004 * (u > 0)) for y, a_, w_ in zip(Y, m_, w) for u in (0, .5, 1)]
            Q = [[j * 3 + i, j * 3 + 3 + i, j * 3 + 4 + i, j * 3 + 1 + i] for j in range(7) for i in range(2)]
            k.them(V, Q if s > 0 else [f[::-1] for f in Q], "#e2e2e2")
            dai_vai(k, "#d2d2d2", [tren_than(s * q, .885, .004) for q in np.linspace(.50, 1.0, 5)], .011)
    with mang(k, "phu"):  # cà vạt
        k.cau(TRANG, 0, 1.366, z_than(1.366) + .004, .015, .014, .010, 2)
        lon(k, [(0, y, z_than(y) + .001) for y in np.linspace(1.358, 1.02, 8)], .022, .16, (.45, .7, 1, 1), 1, ra=(0, 0, 1))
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
