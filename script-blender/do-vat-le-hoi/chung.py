"""Đồ nghề chung của bộ Đồ vật và lễ hội. Mỗi script trong thư mục này là một bộ:

    from chung import *

    @mau_vat("phich-nuoc", dam=.6)          # tên mô hình; phần sau là tham số của k.xong()
    def _(k):
        with k.chat("son"): k.tien("#a83228", [(0, .07), (.3, .07)], 20)

    chay("dl-do-nha")                       # tên bộ trong danh-muc.json

Dựng cả bộ: python script-blender/do-vat-le-hoi/<bộ>.py       Chỉ vài mẫu: thêm tên mẫu phía sau.
Toạ độ: x sang phải, y lên trời, z ra mặt trước; đơn vị mét, đáy vật nằm ở y = 0.
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lang-mua-hoi"))
import thu_vien  # noqa: E402
from con_vat import *  # noqa: E402,F403
from pho_that import chu  # noqa: E402,F401
import cay_that as ct  # noqa: E402,F401

TRE, TRE_SANG, DAY, SON_DO, VANG, KEM = "#a89a52", "#c0b06c", "#a08a5c", "#a82c22", "#cf9a2e", "#ded3ba"
GO, GO_SAM, GO_SANG, GU, DEN = "#8a6240", "#5a3620", "#a8713d", "#4a2a1c", "#24262a"
INOX, SU, LAM = "#b9bcbc", "#e6e3da", "#2c4a86"
NGU_SAC = (SON_DO, VANG, "#3a7a4a", "#2f6a96", KEM)
_ds = {}


def mau_vat(ten, **kw):
    """Đăng ký hàm dựng một mô hình; kw chuyển cho k.xong()."""
    def nhan(f):
        assert ten not in _ds, f"Trùng tên {ten}"
        _ds[ten] = f, kw
        return f
    return nhan


def chay(bo, **mac):
    """Dựng và xuất các mẫu đã đăng ký. Mỗi mẫu gieo lại số ngẫu nhiên nên dựng riêng hay dựng cả bộ đều ra như nhau."""
    chi = sys.argv[1:] or os.environ.get("CHI", "").split() or list(_ds)
    if la_ := [t for t in chi if t not in _ds]:
        raise SystemExit(f"Không có mẫu {la_}. Bộ này có: {' '.join(_ds)}")
    os.environ["CHI"] = " ".join(chi)
    don_canh()
    mac_dinh(nau="go-tron", be="go-tron", xanh_la="son")
    for ten in chi:
        for g, hat in ((thu_vien.rng, 7), (thu_vien.rng_uv, 11), (ct.g, 5)):
            g.bit_generator.state = np.random.default_rng(hat).bit_generator.state
        f, kw = _ds[ten]
        k = Khoi(ten)
        f(k)
        # bản nhẹ rộng tay hơn mặc định một chút: đồ nhỏ nhiều chi tiết mà rút còn 220 tam giác thì vỡ hình
        co_, tg = max(np.ptp(np.concatenate(k.V), axis=0)), sum(len(q) - 2 for q in k.F)
        xa = int(max(np.clip(260 * co_ ** .9 + 120, 220, 3500), min(1500, tg * .1)))
        k.xong(**{"ao": .5, "dam": .6, "tia": 16, "xa": xa} | mac | kw)
    xuat(bo)


# ===== TRE, DÂY, VẢI =====
def cay_tre(k, a, b, r=.04, dot=7, cung=0.0, c=TRE, c2=TRE_SANG):
    """Cây tre: đốt có gờ và ngấn sẫm, thân hơi cong, thon về ngọn b."""
    a, b = np.array(a, float), np.array(b, float)
    t = (np.arange(dot + 1) / dot) ** .92
    T = np.unique(np.concatenate([[0, 1], *[(q - .006, q, q + .006) for q in t[1:-1]]]))
    P = a + (b - a) * T[:, None] + np.outer(np.sin(T * math.pi) * cung, np.cross(b - a, (.3, .1, 1.0)) / np.linalg.norm(b - a))
    la_dot = np.isin(T, t[1:-1])
    n = 10 if r > .045 else 7
    d = (b - a) / np.linalg.norm(b - a)
    e = np.cross(d, (0, 1.0, 0) if abs(d[1]) < .9 else (1.0, 0, 0))
    e /= np.linalg.norm(e)
    f, q = np.cross(d, e), np.linspace(0, TAU, n, endpoint=False)
    V = np.concatenate([p + r * (1 - .22 * u) * (1.13 if g else 1) * (np.outer(np.cos(q), e) + np.outer(np.sin(q), f)) for p, u, g in zip(P, T, la_dot)])
    C = np.stack([mau(c) * .55 if g else tron(c, c2, .5 + .5 * math.sin(i * 2.3)) for i, g in enumerate(la_dot)])
    m = len(P)
    F = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(m - 1) for j in range(n)] + [list(range(n))[::-1], list(range((m - 1) * n, m * n))]
    x1 = [0, 2, 4, 6] if n == 7 else [0, 2, 5, 7]
    lay = [*x1, *[(m - 1) * n + j for j in x1]]
    with k.chat("go-tron", co=1.3):
        k.them(V, F, np.repeat(C, n, 0), uv=np.stack([np.tile(q * r, m), np.repeat(T * np.linalg.norm(b - a), n)], 1), vong=TAU * r,
               nhe=(V[lay], [[j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j] for j in range(4)], lay))


def buoc(k, tam_, huong, r, vong=5, day=.006, c=DAY, chat="tranh"):
    """Mối dây quấn `vong` vòng quanh trục `huong`, bán kính r."""
    h = np.array(huong, float)
    h /= np.linalg.norm(h)
    e = np.cross(h, (0, 1.0, 0) if abs(h[1]) < .9 else (1.0, 0, 0))
    e /= np.linalg.norm(e)
    f, q = np.cross(h, e), np.linspace(0, vong * TAU, vong * 9 + 1)
    with k.chat(chat, co=.5):
        k.ong(c, np.array(tam_, float) + np.outer(np.cos(q), e) * r + np.outer(np.sin(q), f) * r + np.outer(np.linspace(-.5, .5, len(q)), h) * day * 2 * vong, day, 4)


def day_vong(k, a, b, vong, r=.004, c=DAY, chat="tranh", dot=10):
    """Dây treo võng từ a tới b, thấp nhất hạ xuống `vong`. Trả về hàm t -> điểm trên dây."""
    a, b = np.array(a, float), np.array(b, float)
    D = lambda t: a + (b - a) * t - np.array([0, vong * 4 * t * (1 - t), 0])
    with k.chat(chat):
        k.ong(c, [D(t) for t in np.linspace(0, 1, dot + 1)], r, 4)
    return D


def tam_cong(k, f, m, n, c, chat="vai", day=.004, co=1.0):
    """Mặt cong bất kỳ hai mặt (vải, giấy, tôn): f(u, v) -> điểm, u v chạy 0..1. c: màu, hoặc hàm (u, v) -> màu.
    Pháp tuyến phía trước là f_u x f_v. day: khoảng cách hai mặt."""
    U = [(i / m, j / n) for j in range(n + 1) for i in range(m + 1)]
    V = np.array([f(u, v) for u, v in U], float)
    F = [[j * (m + 1) + i, j * (m + 1) + i + 1, (j + 1) * (m + 1) + i + 1, (j + 1) * (m + 1) + i] for j in range(n) for i in range(m)]
    C = np.array([mau(c(u, v)) if callable(c) else mau(c) for u, v in U])
    L = V.reshape(n + 1, m + 1, 3)
    uv = np.stack([np.concatenate([np.zeros((n + 1, 1)), np.cumsum(np.linalg.norm(np.diff(L, axis=1), axis=2), 1)], 1).ravel(),
                   np.concatenate([np.zeros((1, m + 1)), np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=2), 0)], 0).ravel()], 1)
    N = phap_tuyen(V, F)
    with k.chat(chat, co=co):
        k.them(V, F, C, uv=uv)
        k.them(V - N * day, [q[::-1] for q in F], C * .9, uv=uv)


def tua(k, x, y, z, dai, c=VANG, r=.012, hat_=None):
    """Tua chỉ treo từ (x, y, z) xuống; hat_: màu hạt cườm ở cổ."""
    with k.chat("vai", co=.3):
        k.tien(c, [(y - dai, r * 1.25), (y - dai * .4, r), (y - dai * .22, r * .9), (y - dai * .18, r * .45)], 12, tam=(x, z), nep=.1, so_nep=6)
        k.ong(c, [(x, y - dai * .2, z), (x, y, z)], r * .14, 4)
    if hat_:
        with k.chat("men"):
            k.cau(hat_, x, y - dai * .13, z, r * .6, muc=1)


# ===== CHÉN ĐĨA, NỒI NIÊU =====
def bat_su(k, x, y, z, r=.07, h=.06, c=SU, vien=LAM, nuoc=None, day_=.7):
    """Bát sứ có chân đế, viền men lam. nuoc: màu canh, đầy tới `day_` chiều cao."""
    with k.tai(x, y, z), k.chat("men"):
        P = [(0, .42), (.12, .4), (.14, .46), (.3, .7), (.6, .9), (.9, .985), (1, 1)]
        tien_tho(k, [c, c, c, c, c, vien or c, c], [(a * h, b * r) for a, b in P], 24)
        tien_tho(k, [c, vien or c, c, c], [(h, r), (h * .985, r * .955), (h * .5, r * .8), (h * .2, .0)], 24)
        if nuoc:
            with k.chat("nuoc"):
                b = np.interp(day_, [.2, .5, .985], [0, .8, .955]) * r
                tien_tho(k, nuoc, [(h * day_, b), (h * day_ + .0005, 0)], 24)


def dia_su(k, x, y, z, r=.11, h=.018, c=SU, vien=LAM):
    """Đĩa sứ; mặt trong đĩa cao y + h * .35."""
    with k.tai(x, y, z), k.chat("men"):
        tien_tho(k, [c, c, c, vien or c, c, c, c], [(0, r * .55), (h * .2, r * .6), (h * .9, r * .98), (h, r), (h * .85, r * .93), (h * .38, r * .64), (h * .35, 0)], 28)


def ly_kinh(k, x, y, z, r=.032, h=.1, nuoc=None, day_=.75, c="#c4d2d2"):
    """Ly thuỷ tinh. nuoc: màu nước bên trong."""
    with k.tai(x, y, z):
        with k.chat("kinh-trong"):
            tien_tho(k, c, [(0, 0), (0, r * .78), (h * .06, r * .8), (h, r), (h, r * .92), (h * .8, r * .9)], 16)
        if nuoc:
            with k.chat("nuoc"):
                tien_tho(k, nuoc, [(h * .07, r * .82), (h * day_, r * .975), (h * day_ + .001, 0)], 16)


def noi_nhom(k, x, y, z, r, h, c=INOX, day_nuoc=None, quai=2, toi=.25):
    """Nồi nhôm hoặc inox có vành và quai. day_nuoc: (màu, mức 0..1). toi: đáy ám khói."""
    with k.tai(x, y, z), k.chat("thep"):
        P = [(0, r * .9), (h * .05, r * .97), (h * .5, r), (h * .96, r), (h * .97, r * 1.045), (h, r * 1.045), (h, r * .96), (h * .1, r * .93), (h * .08, 0)]
        tien_tho(k, [mau(c) * (1 - toi), mau(c) * (1 - toi), c, c, c, c, mau(c) * .8, mau(c) * .55, mau(c) * .5], P, 32)
        for i in range(quai):
            with k.tai(ry=i * math.pi + math.pi / 2):
                k.ong(c, [(-r * .22, h * .8, r * .98), (-r * .22, h * .82, r * 1.16), (r * .22, h * .82, r * 1.16), (r * .22, h * .8, r * .98)], r * .03 + .002, 6)
        if day_nuoc:
            with k.chat("nuoc"):
                tien_tho(k, day_nuoc[0], [(h * day_nuoc[1], r * .955), (h * day_nuoc[1] + .001, 0)], 32)


def ghe_dau_nhua(k, x, y, z, c="#b8382c", cao=.28, w=.27, ry=0.0):
    """Ghế đẩu nhựa vỉa hè: mặt vuông bo góc có lỗ tay cầm, bốn chân choãi có gân, giằng ngang."""
    with k.tai(x, y, z, ry=ry), k.chat("nhua"):
        a = w / 2
        k.hop(c, 0, cao - .012, 0, w * .92, .024, w * .92, vat=.011)
        k.hop(mau(c) * .85, 0, cao - .04, 0, w * .86, .045, w * .86, vat=.006)
        k.hop(mau(c) * .3, 0, cao + .0005, 0, w * .3, .002, .022, vat=.0005)
        for sx in (-1, 1):
            for sz in (-1, 1):
                k.ong(c, [(sx * a * .82, cao - .03, sz * a * .82), (sx * a, .0, sz * a)], [.021, .015], 5)
        for s in (-1, 1):
            k.hop(c, 0, cao * .36, s * a * .93, w * .86, .024, .008, vat=.002).hop(c, s * a * .93, cao * .36, 0, .008, .024, w * .86, vat=.002)


def ban_nhua(k, x, y, z, c="#2f5f9e", w=.55, d=.55, cao=.46, ry=0.0):
    """Bàn nhựa thấp vỉa hè, mặt có gờ viền."""
    with k.tai(x, y, z, ry=ry), k.chat("nhua"):
        k.hop(c, 0, cao - .012, 0, w, .024, d, vat=.01)
        k.hop(mau(c) * .92, 0, cao - .045, 0, w * .93, .05, d * .93, vat=.008)
        k.hop(mau(c) * 1.06, 0, cao + .001, 0, w * .88, .003, d * .88, vat=.001)
        for sx in (-1, 1):
            for sz in (-1, 1):
                k.ong(c, [(sx * w * .43, cao - .03, sz * d * .43), (sx * w * .47, 0, sz * d * .47)], [.032, .02], 5)
        for s in (-1, 1):
            k.hop(c, 0, cao * .3, s * d * .45, w * .86, .03, .01, vat=.003).hop(c, s * w * .45, cao * .3, 0, .01, .03, d * .86, vat=.003)


def banh_xe(k, x, y, z, r=.33, c="#8f9294", nan=20, lop=.022):
    """Bánh xe đạp dựng đứng, trục theo x."""
    with k.tai(x, y, z, rz=math.pi / 2):
        with k.chat("cao-su"):
            k.vanh("#26262a", 0, 0, 0, r - lop, lop, canh=28, ngang=8)
        with k.chat("thep"):
            k.vanh(c, 0, 0, 0, r - lop * 2.1, lop * .6, canh=28, ngang=6)
            k.tru(c, 0, 0, 0, .022, .022, .09, 10)
            with k.chi("gan"):
                for i in range(nan):
                    a, s = i * TAU / nan, (-1) ** i
                    k.ong(c, [(math.sin(a) * .02, s * .035, math.cos(a) * .02), (math.sin(a + .25 * s) * (r - lop * 2.2), 0, math.cos(a + .25 * s) * (r - lop * 2.2))], .0016, 3)


# ===== HÌNH PHẲNG =====
def mieng(k, P, z0, day, c, chat="son", c_canh=None):
    """Đùn một đa giác trong mặt phẳng xy (danh sách điểm ngược chiều kim đồng hồ, lõm cũng được) từ z0 dày `day` ra trước."""
    from mathutils.geometry import tessellate_polygon
    P = [tuple(map(float, p)) for p in P]
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) < 0:
        P = P[::-1]
    n = len(P)
    T = [list(t) for t in tessellate_polygon([[Vector((*p, 0)) for p in P]])]
    T = [t if (P[t[1]][0] - P[t[0]][0]) * (P[t[2]][1] - P[t[0]][1]) - (P[t[1]][1] - P[t[0]][1]) * (P[t[2]][0] - P[t[0]][0]) > 0 else t[::-1] for t in T]
    with k.chat(chat):
        k.them([(*p, z0 + day) for p in P], T, c)
        k.them([(*p, z0) for p in P], [t[::-1] for t in T], mau(c) * .85)
        if day > 1e-4:
            k.them([(*p, z0) for p in P] + [(*p, z0 + day) for p in P], [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)], mau(c_canh or c) * .9)


def tron_phang(r, n=32, x=0.0, y=0.0, a0=0.0, a1=TAU):
    """Các điểm trên đường tròn hoặc cung tròn, dùng cho mieng()."""
    kin = abs(a1 - a0 - TAU) < 1e-6
    return [(x + r * math.cos(a), y + r * math.sin(a)) for a in np.linspace(a0, a1, n, endpoint=not kin)]


def sao(r, r2=None, n=5, x=0.0, y=0.0):
    """Các điểm của ngôi sao n cánh, đỉnh hướng lên."""
    r2 = r2 or r * .382
    return [(x + (r if i % 2 == 0 else r2) * math.sin(i * math.pi / n), y + (r if i % 2 == 0 else r2) * math.cos(i * math.pi / n)) for i in range(2 * n)][::-1]


def bo_goc(w, h, r, n=5):
    """Hình chữ nhật bo góc tâm ở gốc, dùng cho mieng()."""
    return [(sx * (w / 2 - r) + r * math.cos(a), sy * (h / 2 - r) + r * math.sin(a)) for q, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))) for a in np.linspace(q * math.pi / 2, (q + 1) * math.pi / 2, n)]
