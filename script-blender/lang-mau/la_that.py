"""Vẽ bảng cành lá dùng cho cây bản chân thực: chat-lieu/la-that-mau.png (màu và độ trong) và la-that-noi.jpg (pháp tuyến).

Mỗi ô là một cành nhỏ, từng chiếc lá được tính riêng: dáng lá, gân, nửa sáng nửa tối, lá sau tối hơn lá trước.
    python script-blender/lang-mau/la_that.py
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

try:
    from PIL import Image
except ImportError:  # Blender không có pillow; cay_that.py chỉ cần bảng ô O
    Image = None

RA = Path(__file__).resolve().parents[2] / "chat-lieu"
S, N = 2, 512  # vẽ to gấp đôi rồi thu lại cho mịn
rng = np.random.default_rng(8)
hx = lambda h: (np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255) ** 2.2

# tên ô: (cột, hàng, rộng) tính theo ô 512 trong bảng 2048
O = {"xoai": (0, 0, 1), "bang": (1, 0, 1), "da": (2, 0, 1), "phuong": (3, 0, 1), "hoa-phuong": (0, 1, 1), "tre": (1, 1, 1), "dam-but": (2, 1, 1), "bui": (3, 1, 1),
     "dua": (0, 2, 2), "chuoi": (2, 2, 2), "cau": (0, 3, 2), "xoai-2": (2, 3, 1), "co": (3, 3, 1)}


class Bang:
    def __init__(self, rong=1):
        self.w, self.h = N * S * rong, N * S
        self.c, self.a, self.n = np.zeros((self.h, self.w, 3)), np.zeros((self.h, self.w)), np.zeros((self.h, self.w, 3)) + [0, 0, 1]

    def la(self, p, goc, dai, rong, mau, dang="thon", cong=0.0, gan=9, sang=1.0, gan_mau="#b9c27a", nghieng=None, rach=0):
        """p: cuống (0..1 theo chiều cao ô), goc: độ, 90 là hướng lên."""
        g, L, W = np.radians(goc), dai * self.h, rong * self.h
        t, n = np.array([np.cos(g), -np.sin(g)]), np.array([np.sin(g), np.cos(g)])
        p = np.array(p) * self.h
        G = [p + t * a * L + n * (cong * a * a * L + b * (W + 3)) for a in (0, .5, 1) for b in (-1, 1)]
        x0, y0 = np.floor(np.min(G, 0) - 2).astype(int)
        x1, y1 = np.ceil(np.max(G, 0) + 2).astype(int)
        x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, self.w), min(y1, self.h)
        if x1 <= x0 or y1 <= y0:
            return
        X, Y = np.meshgrid(np.arange(x0, x1) + .5 - p[0], np.arange(y0, y1) + .5 - p[1])
        u = (X * t[0] + Y * t[1]) / L
        v = (X * n[0] + Y * n[1]) - cong * L * u * u
        k = np.clip(u, 0, 1)
        bien = {"thon": np.sin(np.pi * k ** .8) ** .85, "trung": np.sin(np.pi * k ** 1.55) ** .7, "bau": np.sin(np.pi * k ** .75) ** .62, "dai": np.minimum(1, k * 9) ** .6 * (1 - k ** 3.2) ** .8,
                "canh-hoa": np.sin(np.pi * k ** 1.9) ** .55}[dang] * W + .4
        q = v / bien
        trong = (u > 0) & (u < 1) & (np.abs(q) < 1)
        if rach:
            trong &= ~((np.sin(k * rach + np.sign(v) * 1.7) > .93) & (np.abs(q) > .25))
        if not trong.any():
            return
        aa = np.clip((1 - np.abs(q)) * bien / 1.4, 0, 1) * trong
        ng = rng.normal(0, .35, 2) if nghieng is None else np.asarray(nghieng, float)
        nua = np.sign(v)
        # hai nửa lá gập nhẹ theo gân giữa
        nx = -nua * .42 * (1 - .5 * np.abs(q)) + ng[0]
        ny = ng[1] + (k - .4) * .6
        s = 1 / np.sqrt(1 + nx ** 2 + ny ** 2)
        gx, gy = nx * n[0] + ny * t[0], nx * n[1] + ny * t[1]
        den = np.clip((-gx * -.45 + -gy * .62 + .75) * s, .25, 1.4)
        phu = np.abs(((k * gan - np.abs(q) * 1.3) % 1) - .5) * 2
        vein = np.clip((phu - .86) / .14, 0, 1) * (.8 - .5 * np.abs(q)) * .22 * (gan > 0)
        giua = np.exp(-(v / max(1.1, W * .045)) ** 2) * (1 - .6 * k)
        c = np.broadcast_to(hx(mau) if isinstance(mau, str) else mau, (*u.shape, 3)) * rng.uniform(.8, 1.2) * (1 + rng.normal(0, .07, 3))
        c = c * (den * sang * (.86 + .2 * k + .1 * np.abs(q)))[..., None]
        gm = hx(gan_mau) * sang
        c = c * (1 - (vein + giua * .75)[..., None]) + gm * (vein + giua * .75)[..., None]
        o = (slice(y0, y1), slice(x0, x1))
        A = aa[..., None]
        self.c[o] = self.c[o] * (1 - A) + c * A
        self.n[o] = self.n[o] * (1 - A) + np.dstack([gx * s, -gy * s, s]) * A
        # bóng của lá này đổ lên lớp dưới đã được tính bằng `sang` tăng dần theo thứ tự vẽ
        self.a[o] = np.maximum(self.a[o], aa)

    def canh(self, D, ban, mau="#6b5a3e"):
        D = np.array(D, float)
        for a, b in zip(D, D[1:]):
            d = b - a
            self.la(a, np.degrees(np.arctan2(-d[1], d[0])), np.hypot(*d) * 1.15, ban, mau, "dai", gan=0, nghieng=(0, 0), gan_mau=mau)

    def xong(self):
        f = lambda q: q.reshape(self.h // S, S, self.w // S, S, -1).mean((1, 3))
        a = f(self.a[..., None])
        c = f(self.c * self.a[..., None]) / np.maximum(a, 1e-3)
        # tràn màu ra ngoài mép lá để ảnh thu nhỏ không bị viền đen
        w = (a > .15).astype(float)
        tb = (c * w).sum((0, 1)) / max(w.sum(), 1)
        d, e = c * w, w
        for _ in range(7):
            k = 1
            d = d + sum(np.roll(d, (i * k, j * k), (0, 1)) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))) * (e < .5)
            e = e + sum(np.roll(e, (i * k, j * k), (0, 1)) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))) * (e < .5)
            d, e = d / np.maximum(e, 1e-6) * (e > 0), (e > 0).astype(float)
        c = np.where(w > 0, c, np.where(e > 0, d, tb))
        return np.dstack([np.clip(c, 0, 1) ** (1 / 2.2), a]), f(self.n)


def chum(b, tam, so, goc0, xoe, dai, rong, mau, dang, thu=1.0, **k):
    """Chùm lá toả từ một điểm, lá sau vẽ trước và tối hơn."""
    for i in rng.permutation(so):
        g = goc0 + (i / max(1, so - 1) - .5) * xoe + rng.normal(0, 9)
        b.la(np.array(tam) + rng.normal(0, .012, 2), g, dai * rng.uniform(.72, 1.1), rong * rng.uniform(.85, 1.15), mau[rng.integers(len(mau))], dang, cong=rng.normal(0, .12), **k)


def canh_la(mau, dang, dai, rong, cum, so, xoe=300, gan=9, dam=5):
    b = Bang()
    goc = np.array([.5, .98])
    dau = []
    for i in range(cum):
        g = np.radians(90 + (i / (cum - 1) - .5) * 150 + rng.normal(0, 5))
        r = rng.uniform(.34, .56) if i % 2 else rng.uniform(.5, .66)
        dau.append(goc + [np.cos(g) * r * .72, -np.sin(g) * r])
    for lop in range(dam):
        s = .34 + .66 * (lop / (dam - 1)) ** 1.1
        if lop == 1:
            for q in dau:
                b.canh([goc, goc * .5 + q * .5 + rng.normal(0, .02, 2), q], .006)
        for q in dau:
            h = np.degrees(np.arctan2(-(q - goc)[1], (q - goc)[0]))
            chum(b, q + rng.normal(0, .05, 2), so, h, xoe, dai, rong, mau, dang, gan=gan, sang=s * rng.uniform(.9, 1.1))
    return b


def o_la(ten):
    if ten in ("xoai", "xoai-2"):
        return canh_la(["#3f6b22", "#4a7a28", "#38601f", "#5d8a30"] + (["#8a7a3a"] if ten == "xoai-2" else []), "thon", .27, .029, 7, 7, 280, 13)
    if ten == "bang":
        return canh_la(["#4f8a2c", "#5b9833", "#437a28", "#79a53c", "#9a5a2a"], "trung", .28, .075, 5, 7, 330, 8, 4)
    if ten == "da":
        return canh_la(["#33611f", "#3e7026", "#2c551c", "#558632"], "bau", .19, .048, 8, 6, 300, 9)
    if ten == "bui":
        return canh_la(["#3b6b24", "#4b7f2b", "#5f9434", "#2f581e"], "bau", .13, .033, 11, 7, 320, 7, 5)
    if ten == "dam-but":
        b = canh_la(["#3a6b23", "#487b2a", "#315a1e", "#5a8d33"], "bau", .15, .047, 9, 6, 320, 7, 4)
        for q in ((.34, .36), (.66, .5), (.55, .2)):
            for i in range(5):
                b.la(q, i * 72 + rng.uniform(0, 40), .1, .045, "#d0242a", "canh-hoa", gan=4, gan_mau="#7a0f1c", sang=rng.uniform(.8, 1.15))
            b.la(q, rng.uniform(40, 140), .085, .006, "#f0c040", "dai", gan=0, gan_mau="#f0c040", nghieng=(0, 0))
        return b
    if ten in ("phuong", "hoa-phuong"):
        b = Bang()
        for lop, (so, s) in enumerate(((5, .5), (5, .8), (4, 1.05))):
            for i in range(so):
                g = 90 + (i / (so - 1) - .5) * 140 + rng.normal(0, 7)
                L, r = rng.uniform(.62, .84), np.radians(g)
                cong = rng.normal(0, .12)
                f = lambda t: np.array([.5, .97]) + np.array([np.cos(r), -np.sin(r)]) * L * t * [.6, 1] + np.array([np.sin(r), np.cos(r)]) * cong * t * t
                b.canh([f(t) for t in np.linspace(0, 1, 5)], .004, "#7d8a40")
                for t in np.linspace(.18, 1, 13):
                    for d in (-1, 1):
                        w = .15 * np.sin(np.pi * min(1, t * .8 + .15)) ** .7
                        h = g + d * 62 - d * 20 * t
                        e = np.array([np.cos(np.radians(h)), -np.sin(np.radians(h))])
                        for q in np.linspace(.12, 1, 10):
                            for z in (-1, 1):
                                b.la(f(t) + e * w * q, h + z * 58, .017, .0048, ["#4c8428", "#5c9630", "#407422"][rng.integers(3)], "bau", gan=0, sang=s, gan_mau="#5c9630")
        if ten == "hoa-phuong":
            for lop, s in enumerate((.45, .75, 1.05)):
                for _ in range(30):
                    q = np.array([.5 + rng.normal(0, .17), .42 + rng.normal(0, .15)])
                    for i in range(5):
                        b.la(q, i * 72 + rng.uniform(0, 50), rng.uniform(.045, .065), .021, ["#d8321c", "#e4431f", "#c22417", "#e86a2a"][rng.integers(4)], "canh-hoa", gan=0, gan_mau="#a01510", sang=s)
        return b
    if ten == "tre":
        b = Bang()
        for lop, s in enumerate((.45, .7, .95, 1.15)):
            for i in range(6):
                g = np.radians(90 + rng.uniform(-75, 75))
                L = rng.uniform(.45, .8)
                f = lambda t: np.array([.5, .97]) + np.array([np.cos(g) * .62, -np.sin(g)]) * L * t + np.array([0, .16 * t ** 2.5])
                b.canh([f(t) for t in np.linspace(0, 1, 5)], .0035, "#8c9450")
                for t in np.linspace(.3, 1, 6):
                    for _ in range(2):
                        b.la(f(t), np.degrees(g) + rng.normal(0, 45) - 25 * np.sign(np.cos(g)), rng.uniform(.15, .24), .0125, ["#6f9438", "#82a544", "#5f842f", "#a3ac58"][rng.integers(4)], "thon", cong=rng.normal(0, .15), gan=0, sang=s, gan_mau="#a5b565")
        return b
    if ten in ("dua", "cau"):  # nửa tàu lá: sống lá chạy dọc mép dưới, lá chét toả lên; hai nửa ghép thành chữ V
        b = Bang(2)
        so = 62 if ten == "dua" else 44
        mau = ["#567f2a", "#648f31", "#4a7225", "#7c9c3c"] if ten == "dua" else ["#4a7a28", "#578a2f", "#3f6b22"]
        for lop, s in enumerate((.62, 1.0)):
            for i in range(so):
                t = (i + .5 * lop + rng.uniform(-.2, .2)) / so
                x = .04 + 1.9 * t
                L = (.92 if ten == "dua" else .86) * np.clip(np.sin(np.pi * min(1, t * .8 + .17)), .05, 1) ** .55
                b.la((x, .985), 74 - 42 * t + rng.normal(0, 3.5), L, .0135 if ten == "dua" else .022, mau[rng.integers(len(mau))], "dai", cong=rng.normal(.05, .04), gan=0, sang=s, gan_mau="#a9b861")
        b.la((0, .985), 0, 1.99, .016, "#93954c", "dai", gan=0, gan_mau="#b5b36a", nghieng=(0, 0))
        return b
    if ten == "chuoi":  # nửa phiến lá chuối: gân giữa ở mép dưới, rách theo gân phụ
        b = Bang(2)
        x, moc = .06, []
        while x < 1.94:
            w = rng.uniform(.05, .3)
            moc.append((x, min(1.95, x + w)))
            x += w + rng.choice([.004, .012, .03], p=[.5, .35, .15])
        X, Y = np.meshgrid((np.arange(b.w) + .5) / b.h, 1 - (np.arange(b.h) + .5) / b.h)
        x_ = X - .22 * Y  # gân phụ hơi xiên về ngọn
        cao = .93 * np.clip(np.sin(np.pi * np.clip((X + .04) / 2.0, 0, 1) ** .85), 0, 1) ** .55
        mau0, mau1 = hx("#587f2a"), hx("#759b3a")
        for x0, x1 in moc:
            k = (x_ > x0) & (x_ < x1) & (Y < cao * rng.uniform(.93, 1.0)) & (Y > .012)
            d = np.minimum(x_ - x0, x1 - x_)
            ng = rng.normal(0, .3)
            v = .5 + .5 * np.sin(x_ * 420 + np.sin(Y * 9) * .8)
            t = rng.uniform(0, 1)
            c = (mau0 * (1 - t) + mau1 * t) * (.82 + .16 * v + .2 * ng + .22 * (1 - Y))[..., None]
            kho = np.clip((Y / np.maximum(cao, .01) - .93) / .07, 0, 1) * rng.uniform(0, 1)
            c = c * (1 - kho[..., None]) + hx("#8a6a36") * kho[..., None]
            b.c[k], b.a[k] = c[k], np.clip(d[k] * b.h / 1.5, 0, 1)
            b.n[k] = np.dstack([np.full_like(X, ng) + .18 * np.cos(x_ * 420), np.full_like(X, .15), np.ones_like(X)])[k]
        b.la((0, .985), 0, 1.97, .02, "#a9bb63", "dai", gan=0, gan_mau="#c8d088", nghieng=(0, 0))
        return b
    if ten == "co":  # bụi cỏ cao, gốc ở mép dưới
        b = Bang()
        for lop, s in enumerate((.42, .62, .85, 1.1)):
            for i in range(26):
                x = rng.normal(.5, .16)
                b.la((np.clip(x, .1, .9), .995), 90 - (x - .5) * 95 + rng.normal(0, 13), rng.uniform(.4, .95) * (1 - abs(x - .5)), rng.uniform(.006, .012), ["#5d7f2e", "#6e8f37", "#4d6f28", "#93954a", "#a89a58"][rng.choice(5, p=[.3, .28, .25, .11, .06])], "dai", cong=rng.normal(0, .3), gan=0, sang=s, gan_mau="#8fa050")
        return b


def lam(t):
    global rng
    rng = np.random.default_rng(sum(map(ord, t)))
    return t, *o_la(t).xong()


if __name__ == "__main__":
    ds = sys.argv[1:] or list(O)
    M, P = np.zeros((2048, 2048, 4)), np.zeros((2048, 2048, 3)) + [0, 0, 1]
    if len(ds) < len(O) and (RA / "la-that-mau.png").exists():
        M = np.asarray(Image.open(RA / "la-that-mau.png"), float) / 255
        P = np.asarray(Image.open(RA / "la-that-noi.jpg"), float) / 255 * 2 - 1
    with ProcessPoolExecutor(4) as bay:
        for t, m, n in bay.map(lam, ds):
            c, h, w = O[t]
            M[h * 512:h * 512 + 512, c * 512:(c + w) * 512], P[h * 512:h * 512 + 512, c * 512:(c + w) * 512] = m, n
            print("xong", t, "phủ", round(float((m[..., 3] > .4).mean()), 2), flush=True)
    Image.fromarray((np.clip(M, 0, 1) * 255 + .5).astype("u1")).save(RA / "la-that-mau.png", optimize=True)
    P /= np.linalg.norm(P, axis=-1, keepdims=True) + 1e-9
    Image.fromarray(((P * .5 + .5) * 255 + .5).astype("u1")).save(RA / "la-that-noi.jpg", quality=86)
