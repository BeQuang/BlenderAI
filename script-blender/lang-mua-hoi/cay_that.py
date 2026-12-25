"""Đồ trồng cây dùng chung: thân cành rẽ nhánh, tán bằng thẻ lá, dừa, thông, tre, cỏ, hoa, lá bản rộng.

Các script cây chỉ gọi hàm ở đây với tham số khác nhau rồi kết thúc bằng `xong(k)`.
Có bộ ngẫu nhiên riêng, nên thêm bớt cây không làm đổi dáng mô hình khác trong cùng script.
"""
import zlib

from thu_vien import *
from thu_vien import _cau

g = np.random.default_rng(3)
# ô trong hai bảng lá: (chất liệu, số ô, màu trung bình để tô bản xa)
TAN, PHUONG, LA_TRE, LA_KEP = ("la", 0, "#48622a"), ("la", 1, "#b03a20"), ("la", 2, "#7c8c36"), ("la", 3, "#46682b")
KIM, DAO, MAI, NHO = ("la-2", 0, "#355426"), ("la-2", 1, "#e29aa4"), ("la-2", 2, "#e4ac2c"), ("la-2", 3, "#4a6627")
VO, VO_XAM, VO_NAU = "#6a5a4a", "#7f776a", "#584234"
UP = np.array([0, 1.0, 0])
# hộp bao của từng mẫu (thấp nhất x, y, z rồi cao nhất), giữ đúng cỡ game đang dùng
BAO = {
    "cay-1": (-2.09, -0.14, -1.87, 2.08, 4.51, 1.90),
    "cay-2": (-1.84, -0.14, -1.73, 1.95, 4.68, 1.57),
    "cay-3": (-2.14, -0.14, -1.98, 2.03, 4.21, 1.98),
    "dua": (-1.99, -0.03, -2.41, 2.98, 6.46, 2.55),
    "tre": (-2.44, -0.00, -2.57, 2.54, 7.68, 2.47),
    "chuoi": (-1.02, 0.00, -1.12, 1.35, 2.52, 1.16),
    "dao": (-1.38, -0.09, -1.36, 1.42, 3.04, 1.37),
    "mai": (-1.38, -0.09, -1.36, 1.42, 3.03, 1.37),
    "bui-1": (-0.64, -0.12, -0.65, 0.90, 0.92, 0.60),
    "bui-2": (-0.64, -0.12, -0.65, 0.93, 0.97, 0.64),
    "la-dong": (-0.72, -0.01, -0.73, 0.73, 0.91, 0.70),
    "lua-xanh": (-0.31, -0.00, -0.34, 0.33, 0.67, 0.27),
    "lua-chin": (-0.45, -0.00, -0.45, 0.45, 0.82, 0.44),
    "co-1": (-0.17, -0.02, -0.19, 0.18, 0.22, 0.23),
    "co-2": (-0.24, -0.02, -0.25, 0.20, 0.24, 0.23),
    "co-3": (-0.25, -0.02, -0.28, 0.30, 0.27, 0.24),
    "hoa-1": (-0.15, -0.00, -0.20, 0.18, 0.36, 0.20),
    "hoa-2": (-0.15, -0.00, -0.20, 0.18, 0.36, 0.20),
    "hoa-3": (-0.15, -0.00, -0.20, 0.18, 0.36, 0.20),
    "hoa-4": (-0.15, -0.00, -0.20, 0.18, 0.36, 0.20),
    "la-sen": (-1.21, -0.01, -0.55, 1.37, 0.06, 1.31),
    "hoa-sen": (-0.24, -0.60, -0.24, 0.24, 0.71, 0.24),
    "da-1": (-0.58, -0.18, -0.45, 0.57, 0.59, 0.50),
    "da-2": (-0.45, -0.36, -0.41, 0.45, 0.73, 0.42),
    "da-3": (-0.80, -0.16, -0.58, 0.77, 0.54, 0.60),
    "cay-mam": (-1.43, 0.19, -0.88, 1.42, 0.38, 0.90),
    "cay-lua-lon": (-1.53, 0.20, -1.07, 1.59, 0.70, 1.12),
    "cay-lua-chin": (-1.68, 0.20, -1.32, 1.84, 0.85, 1.31),
    "cay-rau-lon": (-1.54, 0.23, -1.00, 1.52, 0.34, 0.98),
    "cay-rau-chin": (-1.65, 0.23, -1.17, 1.68, 0.49, 1.15),
    "cay-bap-lon": (-1.77, 0.19, -1.21, 1.70, 1.24, 1.19),
    "cay-bap-chin": (-1.77, 0.19, -1.23, 1.72, 1.87, 1.22),
    "cay-ca-chua-lon": (-1.62, 0.19, -1.08, 1.57, 1.19, 1.11),
    "cay-ca-chua-chin": (-1.60, 0.19, -1.06, 1.56, 1.19, 1.05),
    "cay-dua-hau-lon": (-1.67, 0.22, -1.19, 1.80, 0.32, 1.21),
    "cay-dua-hau-chin": (-1.75, 0.14, -1.23, 1.79, 0.68, 1.18),
    "cay-huong-duong-lon": (-1.53, 0.19, -1.09, 1.60, 1.24, 1.09),
    "cay-huong-duong-chin": (-1.64, 0.19, -1.05, 1.62, 1.99, 1.09),
    "cay-thanh-long-lon": (-1.80, 0.19, -1.28, 1.75, 1.42, 1.24),
    "cay-thanh-long-chin": (-1.88, 0.19, -1.34, 1.83, 1.42, 1.29),
    "cay-da-trang": (-5.94, -0.67, -5.81, 5.93, 10.45, 5.67),
    "chau-da": (-0.35, 0.00, -0.36, 0.35, 0.99, 0.36),
    "cay-ban": (-2.99, -0.32, -2.96, 3.01, 3.02, 3.01),
    "cay-nhe-1": (-2.08, -0.10, -1.68, 1.94, 4.94, 1.76),
    "cay-nhe-2": (-1.47, -0.11, -1.50, 1.58, 6.51, 1.49),
    "co-thu": (-5.61, -0.39, -5.65, 5.60, 12.39, 4.57),
    "dua-nhe": (-2.38, -0.03, -2.89, 3.38, 5.84, 2.81),
    "phuong-nhe": (-2.33, -0.10, -2.28, 2.27, 4.45, 2.29),
    "thong": (-1.94, -0.10, -1.84, 1.70, 7.00, 1.84),
    "tre-nhe": (-2.84, -0.01, -3.32, 3.36, 6.18, 2.84),
    "lua-khom": (-0.54, 0.00, -0.53, 0.49, 0.53, 0.64),
    "luong-che": (-3.00, -0.04, -0.66, 3.00, 0.82, 0.63),
    "ca-phe": (-3.11, 0.22, -0.67, 3.08, 1.36, 0.67),
    "cay-noel": (-4.73, -0.20, -4.66, 4.44, 14.85, 4.66),
    "thanh-long": (-0.88, 0.00, -0.88, 0.88, 1.93, 0.85),
    "thong-tuyet": (-1.94, -0.10, -1.84, 1.70, 7.00, 1.84),
    "xuong-rong": (-0.74, -0.10, -0.27, 0.74, 2.84, 0.27),
}


def dv(v):
    v = np.asarray(v, float)
    return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9)


def goc_xoe(n, nen=0.0, lech=.25):
    """n hướng toả quanh trục đứng, không đều tăm tắp."""
    a = nen + (np.arange(n) + g.uniform(-lech, lech, n)) * TAU / n
    return np.stack([np.cos(a), 0 * a, np.sin(a)], 1)


def huong_cau(n):
    i = np.arange(n) + .5
    y, a = 1 - 2 * i / n, i * 2.39996
    r = np.sqrt(1 - y * y)
    return np.stack([np.cos(a) * r, y, np.sin(a) * r], 1)


def bat_dau(ten):
    """Khối mới, gieo lại ngẫu nhiên theo tên: sửa mẫu này không đổi mẫu kia."""
    global g
    g = np.random.default_rng(zlib.crc32(ten.encode()))
    return Khoi(ten)


def xong(k, ao=.7, dam=.55, tia=16, goc_nhon=82, **kw):
    """Nắn từng phía cho vừa hộp bao cũ (chỉ xê dịch vài phần trăm) rồi xong."""
    if k.ten in BAO:
        b = np.array(BAO[k.ten])
        co = np.concatenate([V for V, d in zip(k.V, k.D) if d[5] != "xa"])
        lo, hi = co.min(0), co.max(0)
        am = np.where((lo < -.02) & (b[:3] < -.02), b[:3] / np.minimum(lo, -1e-6), 1)
        du = b[3:] / np.maximum(hi, 1e-6)
        am[1] = 1
        if max(am.max(), du.max()) > 1.2 or min(am.min(), du.min()) < .82:
            print("   !", k.ten, "nắn nhiều: âm", am.round(2), "dương", du.round(2))
        for ds in (k.V, [d[4][0] for d in k.D if d[4]]):
            for V in ds:
                V *= np.where(V < 0, am, du)
    return k.xong(ao=ao, dam=dam, tia=tia, goc_nhon=goc_nhon, **kw)


def cong(P, n):
    """Đường cong trơn đi qua các điểm P (Catmull-Rom), n đoạn."""
    P = np.asarray(P, float)
    if len(P) < 3:
        return P[0] + (P[-1] - P[0]) * np.linspace(0, 1, n + 1)[:, None]
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    ra = []
    for u in np.linspace(0, len(P) - 1, n + 1):
        i = min(int(u), len(P) - 2)
        t, (a, b, c, d) = u - i, Q[i:i + 4]
        ra.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(ra)


# ===== THÂN, CÀNH =====
def ong(k, c, P, r, canh=6, doan=None, c2=None, chat="vo-cay", song=None, nut=0.0, xa=True):
    """Ống cong trơn, số cạnh đúng như ghi. song(a, t): hệ số bán kính để tạo múi, rễ, gờ. nut: độ sần của thân."""
    n = doan or max(1, len(P) - 1)
    r = np.interp(np.linspace(0, 1, n + 1), np.linspace(0, 1, len(np.atleast_1d(r))), np.atleast_1d(r))
    P = cong(P, n)
    t = dv(np.gradient(P, axis=0))
    e = np.cross(t[0], (0, 0, 1.0) if abs(t[0][2]) < .9 else (1.0, 0, 0))
    a, V, T = np.arange(canh) * TAU / canh, [], np.repeat(np.linspace(0, 1, n + 1), canh)
    for i in range(n + 1):
        e = dv(e - t[i] * (e @ t[i]))
        f = np.cross(t[i], e)
        q = r[i] * (1 + (nut * g.uniform(-1, 1, canh) if nut else 0)) * (song(a, i / n) if song else 1)
        V.append(P[i] + (np.cos(a) * q)[:, None] * e + (np.sin(a) * q)[:, None] * f)
    V = np.concatenate(V)
    F = [[i * canh + j, i * canh + (j + 1) % canh, (i + 1) * canh + (j + 1) % canh, (i + 1) * canh + j] for i in range(n) for j in range(canh)]
    F.append(list(range(n * canh, (n + 1) * canh)))
    cv = TAU * float(np.median(r))
    dai = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    uv = np.stack([np.tile(a / TAU * cv, n + 1), np.repeat(dai, canh)], 1)
    C = tron(c, c2 or c, T) * (1 + (g.uniform(-.12, .12, len(V)) if chat == "vo-cay" else 0 * T))[:, None]
    # bản xa: bớt một nửa số cạnh và số đốt
    b, m = (2, canh // 2) if canh % 2 == 0 and canh > 6 else (1, canh)
    if r.max() * k.S < .03:  # thân mảnh: bản xa ba cạnh, ba đốt
        b, m = max(1, canh // 3), 3
    hang = sorted({0, n // 2, n} if m == 3 else {0, n, *range(0, n, 2)})
    i2 = [i * canh + j * b for i in hang for j in range(m)]
    F2 = [[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j] for i in range(len(hang) - 1) for j in range(m)]
    with k.chat(chat), k.chi("gan") if not xa else k.chat(chat):
        k.them(V, F, C, uv=uv, vong=cv, nhe=(V[i2], F2, i2))
    return P


def goc_re(so, xoe, cao, phu=0.0):
    """Hàm múi rễ cho gốc cây: so múi phình ra ở chân, hết ở độ cao `cao` (phần của chiều dài thân)."""
    lech = g.uniform(0, 6)
    return lambda a, t: 1 + xoe * math.exp(-t / cao) * (.25 + np.maximum(0, np.cos(a * so + lech)) ** 1.5) + phu * np.cos(a * 3 + lech + t * 4)


def re_noi(k, r, xa, n, c=VO, cao=.35, nen=0.0):
    for d in goc_xoe(n, nen):
        L, b = xa * g.uniform(.75, 1.1), np.array([-d[2], 0, d[0]]) * g.uniform(-.25, .25)
        ong(k, c, [d * r * .3 + UP * cao, d * (r + L * .25) + UP * cao * .32, d * (r + L * .6) + b * L + UP * .03, d * (r + L) + b * L * 1.6 - UP * .1], [r * .42, r * .36, r * .2, r * .06], 6, 5)


# ===== TÁN LÁ =====
def the(k, P, N, co, loai, c=1.0, tam=None, truc=None, dai=1.0, cuong=False):
    """Loạt thẻ lá. P tâm (cuong: điểm gốc ở mép dưới), N hướng mặt thẻ, co bề rộng, truc hướng mép trên.

    tam: tâm tán, pháp tuyến từng đỉnh toả từ đó ra nên tán bắt sáng mềm như một khối."""
    P, N = np.atleast_2d(P).astype(float), dv(np.atleast_2d(N))
    n = len(P)
    if tam is not None:  # mặt trước luôn quay ra ngoài tán: mặt sau bị lật pháp tuyến nên xám xịt
        N = N * np.where((N * (P - np.asarray(tam) + UP * .2)).sum(1, keepdims=True) < 0, -1, 1)
    co = np.broadcast_to(co, (n,))[:, None]
    t = g.normal(0, 1, (n, 3)) if truc is None else np.broadcast_to(np.asarray(truc, float), (n, 3))
    t = dv(t - N * (t * N).sum(1, keepdims=True))
    b = np.cross(t, N)
    h = co * dai
    duoi, tren = (0, 1) if cuong else (-.5, .5)
    V = np.stack([P - b * co / 2 + t * h * duoi, P + b * co / 2 + t * h * duoi, P + b * co / 2 + t * h * tren, P - b * co / 2 + t * h * tren], 1).reshape(-1, 3)
    ten, o, _ = loai
    u, v, m = o % 2 / 2, .5 - o // 2 / 2, .004
    uv = np.tile([(u + m, v + m), (u + .5 - m, v + m), (u + .5 - m, v + .5 - m), (u + m, v + .5 - m)], (n, 1))
    phap = np.repeat(N, 4, 0) + UP * .3 if tam is None else dv(V - (np.repeat(np.atleast_2d(tam), 4 if len(np.atleast_2d(tam)) == n else 4 * n, 0))) + UP * .25
    c = np.broadcast_to(np.asarray(c, float), (n, 3)) if np.ndim(c) else np.full((n, 3), float(c))
    with k.chat(ten), k.chi("gan"):
        k.them(V, np.arange(4 * n).reshape(n, 4), np.repeat(c, 4, 0), dv(phap), uv=uv)


def qua(k, tam, r, c, chat="men", tam_xa=None):
    """Quả nhỏ mọc nhiều: 80 tam giác, bản xa còn 8. tam_xa: chỗ đặt ở bản xa, khi tán bản xa hẹp hơn."""
    tam, r = np.asarray(tam, float), np.broadcast_to(np.asarray(r, float), (3,))
    P, F = _cau(2)
    B = np.array([(1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0)], float)
    with k.chat(chat):
        with k.chi("gan"):
            k.them(P * r + tam, F, tron(mau(c) * .8, mau(c) * 1.15, P[:, 1] * .5 + .5), P)
        with k.chi("xa"):
            k.them(B * r * 1.15 + (tam if tam_xa is None else tam_xa), [[4, 2, 0], [4, 1, 2], [4, 3, 1], [4, 0, 3], [5, 0, 2], [5, 2, 1], [5, 1, 3], [5, 3, 0]], c)


def mui(k, tam, r, c, c2, muc=3, go=.30):
    """Khối tán nhiều múi, màu loang: chỉ có ở bản xa."""
    P, F = _cau(muc)
    n = sum(np.sin(P @ g.normal(0, 1, 3) * f + g.uniform(0, 6)) for f in (2.5, 4, 5.5, 7)) / 4
    V = P * (1 + go * n)[:, None] * r + tam
    s = np.clip((P[:, 1] + 1) / 2 * .8 + n * .35 + .1, 0, 1)
    with k.chi("xa"), k.chat("phang"):
        k.them(V, F, tron(mau(c) * .5, mau(c2) * 1.15, s))


def nhuom(sac, n):
    """n màu nhuộm nằm giữa hai màu của sac; 1,3 để bù phần bóng khe trong tán."""
    return tron(sac[0], sac[1], g.random(n))


def tan(k, tam, r, loai, n, co, sac=("#d8dcc8", "#fffbe0"), giua=None, chum=7, duoi=-.45, sang=1.3, xa=True, muc=3):
    """Một vòm tán gồm nhiều chùm nhỏ nhô ra thụt vào. Trả về tâm các chùm để nối cành tới."""
    tam, r = np.asarray(tam, float), np.broadcast_to(np.asarray(r, float), (3,))
    giua = tam if giua is None else np.asarray(giua, float)
    D = [d for d in dv(huong_cau(chum + 3) + g.normal(0, .16, (chum + 3, 3))) if d[1] > duoi]
    ngon, moi = [], max(3, n // len(D))
    P, N, C, T = [], [], [], []
    for d in D:
        o, m = tam + d * r * .60, nhuom(sac, 1)[0]
        ngon.append(o)
        e = dv(g.normal(0, 1, (moi, 3)) + d * .7)
        p = o + e * r * .46 * g.random((moi, 1)) ** .4
        cao = np.clip((p[:, 1] - tam[1]) / r[1] * .5 + .5, 0, 1)
        P.append(p)
        N.append(e * .7 + g.normal(0, .34, (moi, 3)) + d * .3 + UP * .12)
        C.append(m * ((.62 + .42 * cao) * g.uniform(.86, 1.14, moi) * sang)[:, None])
        T.append(np.tile(o * .45 + giua * .55 - UP * r[1] * .3, (moi, 1)))
    P = np.concatenate(P)
    the(k, P, np.concatenate(N), co * g.uniform(.8, 1.2, len(P)), loai, np.concatenate(C), np.concatenate(T))
    if xa:
        tb = mau(loai[2]) * max(1, sang / 1.3) ** 2.5  # tán sáng hơn thường thì bản xa sáng theo
        mui(k, tam, r * .93, tb * mau(sac[0]), tb * mau(sac[1]), muc)
    return ngon


def cay(k, than, r, dang, loai=TAN, n=260, co=.8, vo=VO, vo2=None, re=5, xoe=.8, ho=None, canh=10, sac=("#d8dcc8", "#fffbe0"), nhanh=5, chum=7, muc=3, re_dai=0, sang=1.3):
    """Cây tán rộng: thân có múi rễ, mỗi vòm trong `dang` một cành lớn, từ cành lớn toả cành nhỏ vào từng chùm lá.

    n: số thẻ lá mỗi vòm cỡ 1 m. ho: thân chẻ nhánh từ phần nào (0..1)."""
    than, r = [*than, np.array(dang[0][0]) - UP * dang[0][1][1] * .2], [*r, r[-1] * .35]  # thân chạy tiếp thành cành của vòm đầu
    P = ong(k, vo, than, r, canh, max(6, 3 * (len(than) - 1)), vo2, song=goc_re(re, xoe, .09, .05), nut=.04)
    if re_dai:
        re_noi(k, r[0] * .8, re_dai, re, vo, cao=r[0] * 1.1)
    giua = np.mean([t for t, _ in dang], 0)
    for i, (t, R) in enumerate(dang):
        t, R = np.array(t, float), np.array(R, float)
        ngon = tan(k, t, R, loai, int(n * R[0] * (R[1] + R[2]) / 2) + 12, co, sac, giua, chum, muc=muc, sang=sang)
        q = P[int((ho or .55) * (len(P) - 1)) + i % 2]
        ban = np.interp((ho or .55), np.linspace(0, 1, len(r)), r) * .62
        cuoi = t - UP * R[1] * .15
        giu = (q + cuoi) / 2 + (cuoi - q) * (.12, -.10, .12) + g.normal(0, .06, 3) * np.linalg.norm(cuoi - q)
        Q = P[-6:] if i == 0 else ong(k, vo, [q, giu, cuoi], [ban, ban * .7, ban * .28], 7, 5, vo2, nut=.05)
        for m, e in enumerate(ngon[:nhanh]):
            q2 = Q[2 + m % 3]
            ong(k, vo2 or vo, [q2, (q2 + e) / 2 - UP * .08 * R[1], e], [ban * .34, ban * .22, ban * .07], 5, 3, xa=False)
    return P


# ===== DỪA, CAU =====
def tau(k, goc, a, L, nang, ru, doi=26, dai=.6, rong=.05, c="#54702c", c2="#8a9a4a", dot=2, song=.03, xa=True, vat=.55):
    """Tàu lá dừa: sống lá cong rủ, hai hàng lá chét rũ xuống. nang: góc ngóc ban đầu, ru: tổng góc rủ (radian)."""
    h, ng = np.array([math.cos(a), 0, math.sin(a)]), np.array([-math.sin(a), 0, math.cos(a)])
    t = np.linspace(0, 1, 13)
    th = nang - ru * t ** 1.25
    S = goc + np.r_[np.zeros((1, 3)), np.cumsum((h * np.cos(th)[:, None] + UP * np.sin(th)[:, None])[:-1] * L / 12, 0)]
    ong(k, "#8a8748", S[::2], [song, song * .7, song * .25], 4, 6, "#6f7f3a", chat="son", xa=False)
    v = np.linspace(.13, .985, doi)
    p = np.stack([np.interp(v, t, S[:, i]) for i in range(3)], 1)
    tt = dv(np.stack([np.interp(v, t, np.gradient(S[:, i])) for i in range(3)], 1))
    tren = np.cross(ng, tt)
    tren *= np.where(tren[:, 1:2] < 0, -1, 1)
    w = dai * np.sin(np.pi * np.clip(.18 + v * .8, 0, .97)) ** .7
    V, F, C, N, U = [], [], [], [], []
    for b in (-1, 1):
        w1 = (w * g.uniform(.88, 1.1, doi))[:, None]
        d1 = dv(ng * b * (.95 - .4 * v[:, None]) + tt * (.45 + .5 * v[:, None]) + tren * .22 - UP * g.uniform(0, .25, (doi, 1)))
        d2 = dv(d1 - UP * (vat + g.uniform(-.1, .35, (doi, 1))))
        m1 = p + d1 * w1 * (.45 if dot == 2 else 1)
        ngon_ = m1 + d2 * w1 * .55 if dot == 2 else m1 - UP * w1 * vat * .4
        r = tt * rong / 2
        lop = [p - r * .7, p + r * .7] + ([m1 - r, m1 + r] if dot == 2 else []) + [ngon_]
        k0, m = sum(len(x) for x in V), len(lop)
        V.append(np.stack(lop, 1).reshape(-1, 3))
        for i in range(doi):
            j = k0 + i * m
            q = [[j, j + 1, j + 3, j + 2], [j + 2, j + 3, j + 4]] if dot == 2 else [[j, j + 1, j + 2]]
            F += q if b > 0 else [x[::-1] for x in q]
        s = g.uniform(.78, 1.18, (doi, 1))
        ti = [0, 0, .5, .5, 1] if dot == 2 else [0, 0, 1]
        C.append(np.stack([tron(c, c2, np.full(doi, e * .8)) * s for e in ti], 1).reshape(-1, 3))
        N.append(np.repeat(dv(tren + ng * b * .45 + UP * .5), m, 0))
        U.append(np.tile([(.1, 0), (.9, 0), (.1, .5), (.9, .5), (.5, 1)] if dot == 2 else [(.1, 0), (.9, 0), (.5, 1)], (doi, 1)))
    with k.chat("la-xanh"), k.chi("gan"):
        k.them(np.concatenate(V), F, np.concatenate(C), np.concatenate(N), uv=np.concatenate(U) * .5 / k.S)
    if xa:
        i = np.array([0, 4, 8, 12])
        W = np.array([.1, .7, .62, .08])[:, None] * dai * .75
        X = np.stack([S[i] - ng * W - UP * W * .55, S[i], S[i] + ng * W - UP * W * .55], 1).reshape(-1, 3)
        with k.chi("xa"), k.chat("la-xanh"):
            k.them(X, [[3 * j + m, 3 * j + m + 1, 3 * j + m + 4, 3 * j + m + 3] for j in range(3) for m in (0, 1)], np.repeat(tron(mau(c) * .85, mau(c2) * .8, np.linspace(0, 1, 4)), 3, 0) * np.tile([[1.1], [.7], [1.1]], (4, 1)))


def dua(k, than, r, tau_n=16, L=2.8, doi=26, dai=.6, dot=2, qua=7, canh=9, doan=22, rong=.05):
    """Cây dừa: gốc phình, thân có ngấn, tàu già rủ thấp tàu non dựng đứng, buồng quả."""
    P = ong(k, "#847866", than, r, canh, doan, "#a39880", song=lambda a, t: 1 + (.05 if int(round(t * doan)) % 2 else 0) + .5 * math.exp(-t * 22) * (1 + .15 * np.cos(a * 5)), nut=.02)
    top = P[-1]
    ong(k, "#7a6a4a", [top - UP * .1, top + UP * .22, top + UP * .45], [r[-1] * 1.05, r[-1] * 1.25, .03], 7, 3, "#7f8a48", chat="tranh")
    for i in range(tau_n):
        t = i / max(1, tau_n - 1)
        kho = i == 0 and dot == 2  # một tàu khô rủ sát thân
        tau(k, top + UP * (.1 + .25 * t), i * 2.39996 + g.uniform(-.15, .15), L * g.uniform(.9, 1.05) * (1 - .22 * t), -.15 + 1.35 * t ** .8, 1.05 + .5 * (1 - t) + g.uniform(-.1, .15), doi, dai,
            rong, *(("#8a6f42", "#b0935c") if kho else ("#4a662a", "#8c9c48")), dot, xa=not kho)
    for i in range(qua):
        a = i * 2.4
        q = top + np.array([math.cos(a) * r[-1] * 1.9, -.12 - (i % 3) * .13, math.sin(a) * r[-1] * 1.9])
        with k.chat("men" if dot == 2 else "son"):
            k.cau(("#7d8a3c", "#95984a", "#8a7440")[i % 3], *q, .115, .145, .115, muc=2 if dot == 2 else 1)


# ===== THÔNG =====
def thong(k, H, R, y0, tang, co=9.0, ban=.16, tuyet=False, sac=("#c4d2c4", "#f2f4d8"), moi=(8, 4), tru=0.0):
    """Cây lá kim: cành mọc quanh thân từng tầng, dưới dài và rủ, trên ngắn và chếch lên. co: cỡ thẻ lớn nhất (cành dài hơn thì ghép nhiều thẻ)."""
    ong(k, "#66523f", [(0, -.1 - tru, 0), (0, H * .3, 0), (.02, H * .7, 0), (0, H * .97, 0)], [ban * 1.15, ban * .8, ban * .45, .015], 8, 9, "#7a6450", song=goc_re(5, .5, .05), nut=.05)
    P, N, T, B, C, Q = [], [], [], [], [], []
    DV, DF, DU, DC, DN = [], [], [], [], []  # dải cành uốn
    for i in range(tang):
        t = i / (tang - 1)
        y, L = y0 + (H * .97 - y0) * t ** .92, R * (1 - t) ** .82 + R * .16
        n = int(round(moi[0] + (moi[1] - moi[0]) * t))
        for d in goc_xoe(n, i * 1.1, .3):
            # cành lệch cao thấp, chếch khác nhau: không thành từng đĩa
            l, nang, ru = L * g.uniform(.78, 1.08), .02 + .34 * t ** 1.3 + g.uniform(-.13, .13), (.62 - .42 * t) * g.uniform(.75, 1.2)
            goc, ng = UP * (y + g.uniform(-.5, .5) * (H - y0) / tang * (i > 0)) + d * ban * .3, np.cross(d, UP)

            def di(s):  # cành võng xuống vì nặng, đầu cành hất nhẹ lên
                return goc + d * l * s * (1 - .10 * s) + UP * l * (math.tan(nang) * s - ru * s ** 1.6 + ru * .42 * s ** 4)

            def tiep(s):
                return dv(di(min(s + .05, 1.05)) - di(s - .05))
            m = nhuom(sac, 1)[0] * (.8 + .4 * t) * g.uniform(.85, 1.15) * 1.35
            if l <= co:  # một dải ba nhịp gập mái nhà quanh gân, hai mép rủ
                bat, rong = sum(map(len, DV)), l * (.40 + .16 * t)
                tam_ = UP * (goc[1] - R * .5)
                for s in (0, .52, 1):
                    q, h = di(s), tiep(s)
                    e = dv(np.cross(ng, h))
                    V = np.array([q - ng * rong - e * rong * .42, q, q + ng * rong - e * rong * .42])
                    DV.append(V); DU.append([(u_, .504 + .492 * s) for u_ in (.004, .25, .496)])
                    DN.append(dv(dv(V - tam_) + e * .5 + np.outer((-1, 0, 1), ng) * .25)); DC.append(np.tile(m * (.5 + .3 * t + .5 * s), (3, 1)) * np.array([1.0, .82, 1.0])[:, None])
                DF += [[bat + 3 * a + b, bat + 3 * a + b + 1, bat + 3 * a + b + 4, bat + 3 * a + b + 3] for a in (0, 1) for b in (0, 1)]
            else:
                for j, s in enumerate(np.arange(.18 * l, l - co * .55, co * .42)):
                    q, h = di(s / l), tiep(s / l)
                    for ben in (-1, 1):  # nhánh con toả hai bên, rủ dần
                        P.append(q); B.append(min(co, (l - s) * .8 + co * .25) * g.uniform(.85, 1.1)); C.append(m * (.6 + .4 * s / l))
                        T.append(h + ng * ben * g.uniform(.6, 1) - UP * g.uniform(.15, .45)); N.append(np.cross(ng, h) + ng * ben * .3 + g.normal(0, .12, 3))
                for lan in (-1, 1):
                    P.append(di(1 - co / l)); T.append(tiep(1 - co / l * .5)); N.append(np.cross(ng, d) + ng * .3 * lan); B.append(co); C.append(m)
            Q.append((goc, (di(.86) - goc) / (.86 * l), ng, l))
            if tuyet:  # tuyết đọng thành gối trên lưng cành, chừa mép lá kim xanh
                s_, w = np.linspace(.3, .95, 5), np.array([.05, .17, .22, .16, .03]) * l * g.uniform(.6, 1.25, 5)
                V = np.concatenate([[di(a) - ng * b * g.uniform(.8, 1.2) - UP * .4 * b, di(a) + UP * (.03 + .16 * b), di(a) + ng * b * g.uniform(.8, 1.2) - UP * .4 * b] for a, b in zip(s_, w)])
                with k.chat("hat"), k.chi("gan"):
                    k.them(V, [[3 * j + m_, 3 * j + m_ + 1, 3 * j + m_ + 4, 3 * j + m_ + 3] for j in range(4) for m_ in (0, 1)], "#eef3f7", np.tile([d_ for d_ in (UP - ng * .7, UP, UP + ng * .7)], (5, 1)))
    if DV:
        with k.chat(KIM[0]), k.chi("gan"):
            k.them(np.concatenate(DV), DF, np.concatenate(DC), np.concatenate(DN), uv=np.concatenate(DU))
    if P:
        P, B = np.array(P), np.array(B)
        the(k, P, np.array(N), B, KIM, np.array(C), P * (0, 1, 0) - UP * R * .5, np.array(T), cuong=True)
    lop, m = max(6, int(tang * .6)), 16
    for i in range(lop):  # bản xa: các tầng nón mép răng cưa rủ xuống, trong tối ngoài sáng như bản gần
        t = i / lop
        y, r = y0 + (H * .93 - y0) * t ** .92, (R * (1 - t) ** .82 + R * .1) * (.86 if l <= co else 1.0)
        a, le = np.arange(m) * TAU / m + i * 1.3, np.arange(m) % 2
        rr = r * np.where(le, 1, .60) * g.uniform(.84, 1.08, m)
        V = np.c_[np.cos(a) * rr, y - r * (.40 - .22 * t) * np.where(le, 1, .55) + g.uniform(-.05, .05, m) * r, np.sin(a) * rr]
        d = np.c_[np.cos(a), .7 + 0 * a, np.sin(a)]
        tb = mau(KIM[2]) * (.62 + .2 * t)
        nhat = np.where((np.arange(m) % 4 == 1)[:, None], tb, mau("#d5dde4") * .8 + tb * .2) if tuyet else tb * 1.25
        with k.chi("xa"), k.chat("phang"):
            k.them(np.vstack([V, [[0, min(H, y + (H - y0) / lop * 1.7), 0]]]), [[(j + 1) % m, j, m] for j in range(m)], np.vstack([np.where(le[:, None], nhat, tb * (.7 if tuyet else .45)) * g.uniform(.85, 1.15, (m, 1)), [tb * .55]]), np.vstack([d, [UP]]))
    return Q


# ===== TRE =====
def tre(k, n, R, H, nga, the_moi, co=.9, canh=6, dot=10, ban=.05, mang=3):
    """Bụi tre: thân có mấu, cong dần ra ngoài, lá mọc thành chùm từ mấu trên."""
    for i in range(n):
        d = np.array([math.cos(i * 2.39996), 0, math.sin(i * 2.39996)])
        p0, h, ng = d * R * math.sqrt(i / n), H * g.uniform(.78, 1.05), nga * (.35 + .65 * math.sqrt(i / n)) * g.uniform(.7, 1.15)
        f = lambda s: p0 + d * ng * s ** 2.3 + UP * h * (s - .13 * s ** 5)
        c = ("#6f8038", "#8a9446", "#a39a58", "#5f7534")[i % 4]
        s = np.concatenate([[j / dot, j / dot + .012] for j in range(dot)] + [[1]]) if canh > 4 else np.linspace(0, 1, dot + 1)
        r = ban * g.uniform(.85, 1.15) * (1 - .72 * s) * np.where(np.arange(len(s)) % 2 == 0, 1.16 if canh > 4 else 1, 1)
        ong(k, c, [f(v) for v in s], r, canh, len(s) - 1, "#a8ab62", chat="son")
        v = g.uniform(.34, 1, the_moi) ** .8
        P = np.array([f(x) for x in v]) + dv(g.normal(0, 1, (the_moi, 3))) * (co * .38 * (1.25 - v))[:, None]
        for q, x in list(zip(P, v))[:the_moi // 2 if canh > 4 else 0]:
            ong(k, "#8d9650", [f(max(.2, x - .06)), q], [.012, .004], 3, 1, chat="son", xa=False)
        the(k, P, g.normal(0, .6, (the_moi, 3)) + d * .4 + UP * .15, co * g.uniform(.75, 1.2, the_moi), LA_TRE, nhuom(("#c8d4b0", "#fff8d8"), the_moi) * (1.15 * g.uniform(.8, 1.15, (the_moi, 1)) * (.7 + .4 * v[:, None])), P * (0, 1, 0) - UP * .8 + p0)
        if i % 2 == 0 or n < 8:
            q, nho = f(.74), max(.45, co * .75) * 1.35
            mui(k, q, (nho, h * .19, nho), mau(LA_TRE[2]) * .7, LA_TRE[2], 2, .25)
    for i in range(mang):
        a, b = i * 2.1 + .5, g.uniform(.35, .8)
        with k.tai(math.cos(a) * R * 1.02, -.03, math.sin(a) * R * 1.02), k.chat("tranh"):
            k.tien("#7d6440", [(0, ban * 1.5), (b * .5, ban * 1.25), (b, .006)], 7)


# ===== LÁ BẢN RỘNG, CỎ, HOA =====
DANG_LA = {
    "thuon": lambda t: np.sin(np.pi * np.clip(.06 + t * .92, 0, 1)) ** .85, "tim": lambda t: np.sin(np.pi * np.clip(.14 + .86 * t, 0, 1) ** .62) ** .8,
    "dai": lambda t: (1 - t ** 3) * np.minimum(1, .55 + t * 3), "xeng": lambda t: np.clip(.16 + 1.25 * t ** 1.4, 0, 1) * np.sqrt(np.clip(1.04 - t ** 6, 0, 1)),
}


def la(k, goc, h, dai, rong, c="#3f6428", c2="#7f9a48", cong_=.4, dot=4, nhan=0.0, long=.18, dang="thuon", phap=None, chat="la-xanh", len_=UP, ngoc=0.0):
    """Một chiếc lá bản rộng: gân giữa lõm (long), mép gợn sóng (nhan), đầu rủ theo cong_, ngóc lại theo ngoc."""
    goc, h = np.asarray(goc, float), dv(h)
    ng = np.cross(h, len_)
    ng = dv(ng) if np.linalg.norm(ng) > .05 else np.array([1.0, 0, 0])
    t = np.linspace(0, 1, dot + 1)
    G = goc + h * dai * t[:, None] - UP * (cong_ * dai * t ** 2 - ngoc * dai * t ** 4)[:, None]
    tt = dv(np.gradient(G, axis=0))
    up = np.cross(ng, tt)
    w = rong / 2 * DANG_LA[dang](t)
    w[-1] = min(w[-1], rong * .06) if dang != "xeng" else w[-1]
    pha = g.uniform(0, 6)
    V, C = [], []
    for i in range(dot + 1):
        for s in (-1, 0, 1):
            V.append(G[i] + ng * s * w[i] + up[i] * (abs(s) * w[i] * long * 2 + s * s * nhan * rong * math.sin(i * 2.2 + pha + s)))
            C.append(tron(c, c2, t[i] * .75 + .15 * abs(s)) * (1.18 if s == 0 else 1))
    F = [[3 * i + m, 3 * i + m + 1, 3 * i + m + 4, 3 * i + m + 3] for i in range(dot) for m in (0, 1)]
    uv = np.array([((s + 1) / 2, a) for a in t for s in (-1, 0, 1)]) * .5 / k.S
    N = np.repeat(up, 3, 0) if phap is None else np.tile(phap, (len(V), 1))
    N = N * np.where(N[:, 1:2] < -.2, -1, 1)
    j = 3 * int(np.argmax(w))
    i2 = [1, j, j + 2, 3 * dot + 1]  # bản xa: hai tam giác gập theo gân
    nhe = (V := np.array(V))[i2], [[0, 3, 1], [0, 2, 3]], i2
    with k.chat(chat):
        k.them(V, F, np.array(C) * g.uniform(.85, 1.15), N + np.tile([-ng * .25, 0 * ng, ng * .25], (dot + 1, 1)), uv=uv, nhe=nhe if dot > 1 else None)


def co(k, goc, a, cao, nga, rong, c, c2, dot=3, ru=.5, phap=.55, chat="la-xanh"):
    """Loạt lá mảnh (cỏ, lúa, mạ): goc (n, 3), a hướng ngả, nga độ ngả, ru độ rủ ở ngọn. Mọi lá trong một lưới."""
    goc = np.atleast_2d(np.asarray(goc, float))
    n = len(goc)
    cao, nga, ru, a = (np.broadcast_to(np.asarray(x, float), (n,)) for x in (cao, nga, ru, a))
    d = np.stack([np.cos(a), 0 * a, np.sin(a)], 1)
    ng = np.stack([-np.sin(a), 0 * a, np.cos(a)], 1)
    V, C, m = [], [], 2 * dot + 1
    s = g.uniform(.78, 1.2, (n, 1))
    for i in range(dot + 1):
        t = i / dot
        p = goc + d * (cao * (nga * t + ru * t ** 2.4))[:, None] + UP * (cao * (t - ru * .55 * t ** 3))[:, None]
        w = rong / 2 * (1 - t ** 2.2) * (.7 + .6 * t if t < .5 else 1)
        V += [p - ng * w, p + ng * w] if i < dot else [p]
        C += [tron(c, c2, np.full(n, t)) * s] * (2 if i < dot else 1)
    F = []
    for q in range(n):
        F += [[q * m + 2 * i, q * m + 2 * i + 1, q * m + 2 * i + 3, q * m + 2 * i + 2][::-1] for i in range(dot - 1)] + [[q * m + 2 * dot, q * m + 2 * dot - 1, q * m + 2 * dot - 2]]
    uv = np.array([v for i in range(dot) for v in ((.15, i / dot), (.85, i / dot))] + [(.5, 1)])
    with k.chat(chat):
        k.them(np.stack(V, 1).reshape(-1, 3), F, np.stack(C, 1).reshape(-1, 3), np.repeat(d * phap + UP, m, 0), uv=np.tile(uv, (n, 1)) * .5 / k.S)


def bong(k, tam, huong, r, n, c, c2, rong=.5, ngua=.35, chat="la-xanh", dot=2, nhi=None, lop=1):
    """Bông hoa: n cánh quanh trục `huong`, cánh thuôn khum; nhi: màu nhị."""
    h = dv(huong)
    u = dv(np.cross(h, (.3, .2, 1)))
    v = np.cross(h, u)
    for q in range(lop):
        for i in range(n):
            a = (i + q * .5) * TAU / n + g.uniform(-.08, .08)
            d = u * math.cos(a) + v * math.sin(a)
            R = r * (1 - .22 * q) * g.uniform(.92, 1.06)
            e, b = dv(d + h * (ngua + .35 * q)), np.cross(h, d)
            T = [(0, .16), (.55, 1), (1, .45)] if dot == 2 else [(0, .3), (1, .8)]
            V = np.concatenate([[tam + e * R * t - h * R * .25 * t * t - b * w * R * rong / 2, tam + e * R * t - h * R * .25 * t * t + b * w * R * rong / 2] for t, w in T])
            with k.chat(chat), k.chi("gan"):  # la-xanh vẽ hai mặt
                k.them(V, [[2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1] for j in range(len(T) - 1)], np.repeat(tron(c, c2, np.array([t for t, _ in T])), 2, 0) * g.uniform(.88, 1.1), np.tile(h + d * .25, (len(V), 1)))
    a = np.arange(6) * TAU / 6
    with k.chat(chat), k.chi("xa"):
        k.them(np.vstack([[tam], tam + r * .95 * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * v + h * ngua)]), [[0, 1 + i, 1 + (i + 1) % 6] for i in range(6)], np.vstack([[mau(nhi or c)], np.tile(tron(c, c2, .5), (6, 1))]), np.tile(h, (7, 1)))
    if nhi:
        with k.chat("hat"):
            k.cau(nhi, *(tam + h * r * .06), r * .24, r * .16, r * .24, muc=1)


def da(k, P_co, tam, cat=9, muc=4, c=("#5f5a50", "#a39c8c"), reu="#56663a", muc_reu=.35):
    """Tảng đá: khối cầu bị chẻ nhiều mặt, mặt đá sần, rêu bám mặt trên."""
    P, F = _cau(muc)
    s = np.full(len(P), 1.12)
    for q in dv(huong_cau(cat) + g.normal(0, .3, (cat, 3))):
        s = np.minimum(s, g.uniform(.74, .95) / np.maximum(P @ q, .05))
    n = sum(np.sin(P @ g.normal(0, 1, 3) * f + g.uniform(0, 6)) / f ** .7 for f in (4, 7, 11, 17, 26)) / 1.4
    V = P * (s * (1 + .055 * n))[:, None] * P_co + tam
    m = np.clip((P[:, 1] - .45) * 2 + n * .9 - 1 + muc_reu * 2, 0, 1)[:, None] * .85
    with k.chat("da"):
        k.them(V, F, tron(c[0], c[1], .45 + n * .5 + P[:, 1] * .2) * (1 - m) + mau(reu) * m)



def ban_gan(k):
    """Chi tiết nhỏ, bản xa bỏ."""
    return k.chi("gan")


def chum_lua(k, n, cao, chin, bong_=0, R=.05):
    """Một khóm lúa: lá mảnh toả từ gốc, lúa chín thì bông nặng hạt gục xuống."""
    a = np.arange(n) * 2.39996 + g.uniform(-.3, .3, n)
    goc = np.stack([np.cos(a), 0 * a, np.sin(a)], 1) * (R * np.sqrt(np.arange(n) / n))[:, None]
    co(k, goc, a, cao * g.uniform(.75, 1.05, n), g.uniform(.05, .3, n), .017, *(("#7d7a34", "#cdb25c") if chin else ("#47742a", "#93b04a")), 3, g.uniform(.1, .5, n))
    for i in range(bong_):
        b = i * TAU / bong_ + g.uniform(-.3, .3)
        d, ng = np.array([math.cos(b), 0, math.sin(b)]), np.array([-math.sin(b), 0, math.cos(b)])
        P = cong([d * .02, d * .07 + UP * cao * .75, d * .17 + UP * cao * 1.0, d * .30 + UP * cao * .9, d * .37 + UP * cao * .70], 14)
        w = np.linspace(.0045, .002, 15)[:, None]
        with k.chat("la-xanh"):
            k.them(np.stack([P - ng * w, P + ng * w], 1).reshape(-1, 3), [[2 * j + 1, 2 * j, 2 * j + 2, 2 * j + 3] for j in range(0, 14)], "#a89a4c", np.tile(UP + d * .3, (30, 1)))
        V, F = [], []
        for j in range(26):  # hạt thóc hình thoi xếp so le quanh bông
            t = 7.2 + j * .265
            p = np.array([np.interp(t, np.arange(15), P[:, q]) for q in range(3)])
            tt = dv(P[min(14, int(t) + 1)] - P[int(t)] if t < 14 else P[14] - P[13])
            r = dv(ng * math.cos(j * 2.4) + np.cross(tt, ng) * math.sin(j * 2.4))
            h, e = dv(tt + r * .55 - UP * .2) * .03, np.cross(tt, r) * .0065
            p = p + r * .006
            V += [p, p + h * .5 - e, p + h, p + h * .5 + e]
            F.append([4 * j, 4 * j + 1, 4 * j + 2, 4 * j + 3])
        with k.chat("la-xanh"):
            k.them(V, F, np.repeat(nhuom(("#c08d30", "#e8c568"), 26), 4, 0), np.tile(UP + d * .4, (104, 1)))


def tru_thanh_long(k, H, day, n, xoe, ru, so_qua, rong=.05):
    """Trụ bê tông, thân thanh long ba cạnh mép gợn bò lên rồi rủ quanh vòng đỡ, quả đỏ tai xanh ở ngọn."""
    with k.chat("be-tong"):
        k.hop("#97948a", 0, H / 2 - .03, 0, day * 2, H + .06, day * 2, vat=.006)
    with k.chat("cao-su"), ban_gan(k):
        k.vanh("#2c2b2a", 0, H + .01, 0, day * 2.6, day * .45, canh=12, ngang=6)
    for i in range(n):
        a = i * TAU / n + g.uniform(-.15, .15)
        d, x, L = np.array([math.cos(a), 0, math.sin(a)]), xoe * g.uniform(.75, 1.1), ru * g.uniform(.7, 1.1)
        c = ("#4a6a34", "#577a3c", "#64803f")[i % 3]
        m = 6
        P = cong([d * day * 1.2 + UP * H * (.25 if i % 4 == 0 else .8), d * day * 1.6 + UP * (H + .04), d * x * .6 + UP * (H + .13 * xoe / .36), d * x + UP * (H - ru * .15), d * x * 1.1 + UP * (H - L)], m)
        # tiết diện ba cánh mỏng: sáu đỉnh, ba đỉnh ngoài và ba đỉnh lõm; mép phình thắt theo từng mắt gai
        t = dv(np.gradient(P, axis=0))
        e = np.array([-d[2], 0, d[0]])
        V, C = [], []
        for j in range(m + 1):
            f = dv(np.cross(t[j], e))
            for q in range(6):
                b = q * TAU / 6 + i
                r = rong * ((1.12 if j % 2 else .86) if q % 2 == 0 else .34) * min(1, (m + .6 - j) / 2)
                V.append(P[j] + (e * math.cos(b) + f * math.sin(b)) * r)
                C.append(mau(c) * (1.25 if q % 2 == 0 else .72) * (1 + .25 * j / m))
        F = [[j * 6 + q, j * 6 + (q + 1) % 6, j * 6 + 6 + (q + 1) % 6, j * 6 + 6 + q] for j in range(m) for q in range(6)]
        i3 = [j * 6 + q for j in (0, 2, 4, 6) for q in (0, 2, 4)]
        with k.chat("la-xanh"):
            k.them(V, F, np.array(C), nhe=(np.array(V)[i3], [[j * 3 + q, j * 3 + (q + 1) % 3, j * 3 + 3 + (q + 1) % 3, j * 3 + 3 + q] for j in range(3) for q in range(3)], i3))
        if i < so_qua * 2 and i % 2 == 0:
            s = rong / .05 * 1.05
            p = P[-1] - UP * .055 * s
            qua(k, p, np.array([.046, .062, .046]) * s, "#b02a55", "son")
            for lop in range(3):  # tai quả
                for q in range(5):
                    b = q * TAU / 5 + lop * .6
                    h = np.array([math.cos(b), 0, math.sin(b)])
                    la(k, p + h * .038 * s + UP * (.03 - .03 * lop) * s, h * .8 - UP, .05 * s, .026 * s, "#b8325c", "#8f9a4a", -.15, 1, len_=h)
