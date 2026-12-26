"""Vẽ bảng hoa lá chat-lieu/la-4-mau.png: 8 x 8 ô vuông nhỏ, mỗi hình chiếm một hay nhiều ô (xem O). Nền trong suốt.

hoa_ruong.py đọc O để lấy UV. Chạy bằng Python thường: python script-blender/dong-vat-cay-coi/bang_la_4.py
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

# tên: (cột, hàng tính từ trên, rộng, cao)
O = {
    "lua-xanh": (0, 0, 2, 3), "lua-tro": (2, 0, 2, 3), "lua-chin": (4, 0, 2, 3), "canh-sen": (6, 0, 1, 2), "la-caphe": (7, 0, 1, 2),
    "mai": (6, 2, 1, 1), "dao": (7, 2, 1, 1), "la-sen": (0, 3, 2, 2), "giay-cum": (2, 3, 2, 2), "che": (4, 3, 2, 2), "la-bi": (6, 3, 2, 2),
    "la-cai": (0, 5, 2, 2), "la-daquy": (2, 5, 2, 2), "luc-binh": (4, 5, 1, 1), "caphe-hoa": (5, 5, 1, 1), "da-quy": (6, 5, 1, 1), "la-tieu": (7, 5, 1, 1),
    "loc": (4, 6, 1, 1), "giay": (5, 6, 1, 1), "caphe-qua": (6, 6, 1, 1), "tieu-qua": (7, 6, 1, 1), "la-che": (0, 7, 1, 1), "la-don": (1, 7, 1, 1),
    "canh-sung": (2, 7, 1, 1), "caphe-chum": (3, 7, 1, 1), "bui-nuoc": (4, 7, 1, 1),
    "hoa-lam": (5, 7, 3, 1),
}
# màu trung bình từng hình (in ra lúc vẽ), để tô bản xa
TB = {
    "lua-xanh": "#638631", "lua-tro": "#7f8b41", "lua-chin": "#a48d3f", "canh-sen": "#edb8c5", "la-caphe": "#44833c", "mai": "#ebbf30", "dao": "#e3698e",
    "la-sen": "#7ea260", "giay-cum": "#b83f81", "che": "#81a145", "la-bi": "#618c3e", "la-cai": "#81ac4e", "la-daquy": "#709443", "luc-binh": "#b19ad8",
    "caphe-hoa": "#ebebe1", "da-quy": "#e6ad17", "la-tieu": "#457c37", "loc": "#a6c05a", "giay": "#c13ba4", "caphe-qua": "#a83224", "tieu-qua": "#7d8a3a",
    "la-che": "#639740", "la-don": "#80a848", "canh-sung": "#d5aeda", "caphe-chum": "#e8e8df", "bui-nuoc": "#81a43e", "hoa-lam": "#3e5aa0",
}


def uv(ten, le=.004):
    """(u trái, v dưới, rộng, cao) của một hình, v tính từ dưới lên."""
    x, y, w, h = O[ten]
    return x / 8 + le / 2, 1 - (y + h) / 8 + le / 2, w / 8 - le, h / 8 - le


def ve():
    N, SS = 2048, 2
    U = N * SS // 8
    g = np.random.default_rng(41)
    im = Image.new("RGBA", (N * SS, N * SS), (0, 0, 0, 0))

    def mau(h):
        return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float) / 255 if isinstance(h, str) else np.asarray(h, float)

    def tr(a, b, t):
        t = np.clip(np.asarray(t, float), 0, 1)[..., None]
        return mau(a) * (1 - t) + mau(b) * t

    class To:
        """Tờ giấy riêng của một ô; toạ độ 0..1 theo bề ngang, y từ dưới lên."""

        def __init__(s, ten):
            s.ten = ten
            s.W, s.H = O[ten][2] * U, O[ten][3] * U
            s.im = Image.new("RGBA", (s.W, s.H), (0, 0, 0, 0))
            s.d = ImageDraw.Draw(s.im)
            s.cao = s.H / s.W

        def dan(s, x0, y0, rgb, al):
            """Dán mảng màu lên giấy tại (x0, y0) điểm ảnh, góc trên trái."""
            q = Image.fromarray((np.clip(np.dstack([rgb, al]), 0, 1) * 255).astype("u1"))
            nen = Image.new("RGBA", s.im.size, (0, 0, 0, 0))
            nen.paste(q, (x0, y0))
            s.im.alpha_composite(nen)
            s.d = ImageDraw.Draw(s.im)

        def canh(s, x, y, goc, L, W, dang, to, bong=.35, gon=0.0, cong=0.0):
            """Một cánh hoa hay chiếc lá: gốc (x, y), hướng goc, dài L, nửa bề rộng W. dang(t): bề rộng 0..1. to(t, s): màu."""
            if L * s.W < 2:
                return
            c, n = math.cos(goc), math.sin(goc)
            R = L + W + .02
            xa, xb = max(0, int((x - R) * s.W)), min(s.W, int((x + R) * s.W) + 1)
            ya, yb = max(0, int(s.H - (y + R) * s.W)), min(s.H, int(s.H - (y - R) * s.W) + 1)
            if xa >= xb or ya >= yb:
                return
            X, Y = np.meshgrid((np.arange(xa, xb) + .5) / s.W - x, (s.H - np.arange(ya, yb) - .5) / s.W - y)
            t = (X * c + Y * n) / L
            v = (-X * n + Y * c) - cong * L * t * t
            f = g.uniform(0, 6)
            w = W * np.where((t > 0) & (t < 1), dang(np.clip(t, 1e-4, 1 - 1e-4)), 0) * (1 + gon * np.sin(t * 37 + f) + gon * .7 * np.sin(t * 71 + f * 2))
            q = v / np.maximum(w, 1e-5)
            al = np.clip((w - np.abs(v)) * s.W * .7 + .5, 0, 1) * (w > 0)
            hop = np.nonzero(al.any(1))[0], np.nonzero(al.any(0))[0]
            if not len(hop[0]):
                return
            a, b, e, h = hop[0][0], hop[0][-1] + 1, hop[1][0], hop[1][-1] + 1
            al, q, t = al[a:b, e:h], np.clip(q[a:b, e:h], -1, 1), np.clip(t[a:b, e:h], 0, 1)
            if bong:  # bóng hắt xuống lớp dưới
                m = Image.fromarray((al * 255).astype("u1")).filter(ImageFilter.GaussianBlur(s.W * .006))
                r = int(s.W * .008)
                cu = np.asarray(s.im.crop((xa + e, ya + a + r, xa + h, ya + b + r))).astype(float) / 255
                k = 1 - bong * np.asarray(m)[..., None] / 255
                s.im.paste(Image.fromarray((np.clip(np.dstack([cu[..., :3] * k, cu[..., 3]]), 0, 1) * 255).astype("u1")), (xa + e, ya + a + r))
            lop = Image.fromarray((np.clip(np.dstack([to(t, q), al]), 0, 1) * 255).astype("u1"))
            s.im.alpha_composite(lop, (int(xa + e), int(ya + a)))
            s.d = ImageDraw.Draw(s.im)

        def soi(s, P, r, c, c2=None, lech=.8):
            """Sợi cong thon: P điểm, r nửa bề rộng từng điểm; nửa trái sáng nửa phải tối."""
            P = np.asarray(P, float)
            T = np.gradient(P, axis=0)
            T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9
            n = np.stack([-T[:, 1], T[:, 0]], 1) * np.broadcast_to(r, (len(P),))[:, None]
            for i in range(len(P) - 1):
                m = tr(c, c if c2 is None else c2, i / len(P))
                for ben, sg in ((1, 1.0), (-1, lech)):
                    v = [P[i], P[i] + n[i] * ben, P[i + 1] + n[i + 1] * ben, P[i + 1]]
                    s.d.polygon([(a * s.W, s.H - b * s.W) for a, b in v], tuple(int(min(1, max(0, z * sg)) * 255) for z in m) + (255,))

        def cham(s, x, y, r, c, r2=None):
            r2 = r2 or r
            s.d.ellipse([(x - r) * s.W, s.H - (y + r2) * s.W, (x + r) * s.W, s.H - (y - r2) * s.W], fill=tuple(int(v * 255) for v in np.clip(mau(c), 0, 1)) + (255,))

        def xong(s):
            x, y = O[s.ten][:2]
            im.paste(s.im, (x * U, y * U))

    # ----- dáng và cách tô -----
    bau = lambda t: np.sin(np.pi * t ** .9) ** .55
    trung = lambda t: (np.sin(np.pi * np.clip(t, 0, 1) ** 1.9)) ** .55  # cánh hoa: nở rộng gần đầu
    thuon = lambda t: np.sin(np.pi * t ** .8) ** .9
    nhon = lambda t: (np.sin(np.pi * t ** .62) ** .85) * (1 - .25 * t)
    nho = lambda t: np.sin(np.pi * t ** .75) ** .6

    def gan_la(c, c2, so=7, xien=.45, bongg=.22, giua=.05, sang=1.0, noi=.30):
        """Màu phiến lá có gân giữa, gân bên cong, phiến phồng giữa hai gân, vệt bóng."""
        f = g.uniform(0, 1)

        def to(t, q):
            a = np.abs(q)
            z = (t - a * xien * (1 - .35 * a)) * so + f
            ph = z - np.floor(z)
            phong = np.sin(np.pi * ph) ** .7
            m = tr(c, c2, .25 + .5 * t + .25 * a) * (.80 + noi * phong)[..., None] * sang
            m = m * np.where(q > 0, 1.07, .93)[..., None]
            ganb = np.exp(-((np.minimum(ph, 1 - ph)) / .055) ** 2) * (1 - a ** 3) * .55
            gang = np.exp(-(a / (giua * (1.6 - t))) ** 2)
            m = m + (mau("#c9d694") - m) * np.clip(ganb * .45 + gang * .85, 0, 1)[..., None]
            v = np.exp(-((q - .42) / .20) ** 2) * phong * np.sin(np.pi * t) * bongg
            return m + v[..., None]
        return to

    def canh_hoa(goc_, ngoai, vien=None, tia=.10, so=9):
        def to(t, q):
            m = tr(goc_, ngoai, t * 1.5)
            m = m * (1 - tia * (.5 + .5 * np.cos(q * so * np.pi)) * (1 - t * .7))[..., None]
            m = m * (1.03 - .16 * np.abs(q) ** 3 + .07 * q)[..., None]
            return m if vien is None else m + (mau(vien) - m) * (np.clip(t * 1.6 - .75, 0, 1) * .6)[..., None]
        return to

    # ----- lúa -----
    for ten in ("lua-xanh", "lua-tro", "lua-chin"):
        s = To(ten)
        chin, tro = ten == "lua-chin", ten == "lua-tro"
        n = 74 if not chin else 62
        for i in range(n):
            t0 = i / n
            x0 = .5 + g.normal(0, .035)
            u = np.linspace(0, 1, 22)
            while True:  # lá nào chạm mép ô thì gieo lại
                nga, L = g.normal(0, .19), g.uniform(.8, 1.46) * (1.02 if not chin else .94)
                ru = g.uniform(.05, .5) * (1.25 if chin else 1)
                sg = 1 if nga > 0 else -1
                x = x0 + L * (nga * u + sg * ru * .55 * u ** 2.6)
                if abs(x - .5).max() < .48:
                    break
            y = L * (u - ru * .62 * u ** 3.2)
            w = .0115 * g.uniform(.75, 1.2) * np.clip(np.minimum(.5 + u * 2.2, (1 - u ** 3)), .03, 1)
            sang = .55 + .5 * t0
            c, c2 = [("#4f7f2a", "#a8cf52"), ("#5d8030", "#b8c455"), ("#8a8a34", "#e2c25c")][1 * tro + 2 * chin]
            if g.random() < .16 and not ten == "lua-xanh":
                c, c2 = "#a08a3c", "#e6cf7c"
            s.soi(np.c_[x, y], w, mau(c) * sang, mau(c2) * sang * 1.05, .78)
            if (chin or tro) and i > n * .28 and i % (2 if chin else 3) == 0:  # bông
                sg = g.choice((-1, 1))
                nga, L = g.normal(0, .12), g.uniform(1.18, 1.46)
                do_ru = g.uniform(.30, .62) if chin else g.uniform(.02, .2)
                u = np.linspace(0, 1, 40)
                x = x0 + L * nga * u + sg * np.clip(u - .62, 0, 1) ** 1.6 * do_ru * 2.4
                y = L * (u - np.clip(u - .66, 0, 1) ** 1.8 * do_ru * 7.0)
                x = .5 + np.tanh((x - .5) / .45) * .45
                s.soi(np.c_[x, y], .0042, mau("#8c9440" if tro else "#b59a45") * sang)
                hat = 46 if chin else 40
                for j in range(hat):
                    v = .66 + .34 * j / hat
                    k = min(38, int(v * 39))
                    p = np.array([np.interp(v, u, x), np.interp(v, u, y)])
                    h = math.atan2(y[k + 1] - y[k], x[k + 1] - x[k])
                    b = (-1) ** j * g.uniform(.25, .75)
                    rr = .016 * math.sin(math.pi * min(.93, .15 + .8 * j / hat)) * g.uniform(.2, 1.3)
                    p = p + rr * np.array([-math.sin(h), math.cos(h)]) * (-1) ** j
                    cc = tr("#c8922c", "#f6d674", g.random()) if chin else tr("#9fb04a", "#e0e29a", g.random())
                    s.canh(p[0], p[1], h + b, .031, .0085, nho, lambda t, q, cc=cc: np.broadcast_to(cc, (*t.shape, 3)) * (1.02 - .38 * np.clip(-q, 0, 1))[..., None] * (.85 + .2 * t0), bong=.35 if j % 2 else 0)
        s.xong()

    # ----- sen, súng -----
    def kin(ten, fn):
        w, h = O[ten][2] * U, O[ten][3] * U
        a, b = np.meshgrid((np.arange(w) + .5) / w * 2 - 1, 1 - (np.arange(h) + .5) / h)
        q = Image.fromarray((np.clip(np.dstack([fn(b, a), np.ones_like(a)]), 0, 1) * 255).astype("u1"))
        im.paste(q, (O[ten][0] * U, O[ten][1] * U))

    def sen(t, q):
        """Cánh sen: gốc trắng ngà, hồng đậm dần ra đầu, gân dọc mảnh chụm về mũi."""
        m = tr("#fbf1dc", "#fbe3e6", t * 3)
        m = m + (mau("#ee86ac") - m) * (np.clip((t - .22) / .78, 0, 1) ** 1.35)[..., None]
        m = m + (mau("#d93f7c") - m) * (np.clip((t - .78) / .22, 0, 1) ** 1.6 * .75)[..., None]
        z = np.abs(((q * 8.5) % 1) - .5)
        gan = np.exp(-(z / .10) ** 2) * (.35 + .65 * t)
        m = m + (mau("#cf4b80") - m) * (gan * .34 * np.clip(t * 2, .15, 1))[..., None]
        ngang = np.exp(-(np.abs(((t * 26 + np.abs(q) * 3 + np.floor(q * 8.5) * .37) % 1) - .5) / .08) ** 2)
        m = m - .025 * ngang[..., None]
        return m * (1 - .10 * np.abs(q) ** 4)[..., None]
    kin("canh-sen", sen)

    def sung(t, q):
        m = tr("#f6eef4", "#d79ae0", t * 1.1)
        m = m + (mau("#b04fc4") - m) * (np.clip((t - .6) / .4, 0, 1) * .5)[..., None]
        gan = np.exp(-(np.abs(((q * 4.5) % 1) - .5) / .10) ** 2)
        return m * (1 - .13 * gan - .10 * np.abs(q) ** 3)[..., None]
    kin("canh-sung", sung)

    def la_sen(t, q):
        x, y = q, t * 2 - 1
        r, a = np.hypot(x, y), np.arctan2(y, x)
        so = 21
        z = (a / math.tau * so) % 1
        kc = np.minimum(z, 1 - z) / so * math.tau * r  # khoảng cách thật tới gân
        gan = np.exp(-(kc / (.017 * (1.25 - r))) ** 2)
        re = np.clip((r - .58) / .42, 0, 1)  # gân chẻ đôi ở ngoài
        kc2 = np.abs(np.minimum(z, 1 - z) - .24 * re) / so * math.tau * r
        gan = np.maximum(np.where(r < .60, gan, gan * .25), np.where(r >= .56, np.exp(-(kc2 / .007) ** 2), 0))
        nhom = np.sin(a * 3 + r * 5) * .25 + np.sin(x * 9 + 1) * np.sin(y * 8) * .35
        phong = np.sin(np.pi * z)
        m = tr("#3f7a48", "#86b468", .30 + .30 * r + .26 * nhom + .18 * phong)
        nh = np.sin(r * 95 + np.sin(a * so) * 2.5) * np.sin(a * 190) * .02
        m = m * (.90 + .16 * phong * np.clip(r * 2, 0, 1) + nh)[..., None]
        m = m + (mau("#cfe0a2") - m) * (gan * .72 * np.clip(r * 9, 0, 1))[..., None]
        m = m + (mau("#d8e2a8") - m) * (np.exp(-(r / .055) ** 4) * .9)[..., None]
        return m + (mau("#a88a4a") - m) * (np.clip((r - .955) / .03, 0, 1) * .55)[..., None]
    kin("la-sen", la_sen)

    # ----- hoa nhỏ nhìn thẳng -----
    def mai_hoa(ten, nghieng):
        s = To(ten)
        a0 = g.uniform(0, 6)
        for i in range(5):
            a = a0 + i * TAU / 5 + g.normal(0, .05)
            s.canh(.5, .5, a, .47 * g.uniform(.94, 1), .185, trung, canh_hoa("#f3a814", "#ffd42e", "#ffe465", .13, 7), .30, .045, g.uniform(-.12, .12))
        for lop, (n, r) in enumerate(((22, .175), (14, .115))):
            for i in range(n):
                a, q = i * TAU / n + g.uniform(-.1, .1), r * g.uniform(.8, 1.12)
                p = (.5 + math.cos(a) * q, .5 + math.sin(a) * q)
                s.soi([(.5, .5), p], .0055, "#e8b030", "#f7d860")
                s.cham(*p, .0155, "#8e3c12"); s.cham(p[0] - .003, p[1] + .004, .0095, "#e07a20")
        s.cham(.5, .5, .035, "#7a8a2a"); s.cham(.5, .505, .02, "#c2c860")
        s.xong()

    TAU = math.tau
    mai_hoa("mai", 0)
    for ten in ("dao",):
        s = To(ten)
        a0 = g.uniform(0, 6)
        for lop, (n, L, W) in enumerate(((7, .47, .165), (7, .40, .145), (6, .31, .12), (5, .21, .09))):  # hoa kép
            for i in range(n):
                sg = .84 + .06 * lop
                s.canh(.5, .5, a0 + lop * .45 + i * TAU / n + g.normal(0, .08), L * g.uniform(.92, 1), W, trung, canh_hoa(mau("#c41e58") * sg, mau("#f2598a") * sg * 1.05, "#fb9dbb", .12, 7), .38, .04, g.uniform(-.1, .1))
        for i in range(17):
            a, q = i * 2.4, .035 + .10 * math.sqrt(i / 17)
            p = (.5 + math.cos(a) * q, .5 + math.sin(a) * q)
            s.soi([(.5, .5), p], .004, "#f7b6c8")
            s.cham(*p, .012, "#f3cf6a")
        s.xong()

    def hoa_caphe(s, x, y, r):
        a0 = g.uniform(0, 6)
        for i in range(5 + g.integers(0, 2)):
            s.canh(x, y, a0 + i * 1.13, r, r * .20, nho, canh_hoa("#dfe6cf", "#ffffff", "#ffffff", .06, 3), .24, 0, g.uniform(-.15, .15))
        for i in range(6):
            a = a0 + .5 + i * 1.05
            s.soi([(x + math.cos(a) * r * .1, y + math.sin(a) * r * .1), (x + math.cos(a) * r * .5, y + math.sin(a) * r * .5)], r * .025, "#e7d9a6")
        s.cham(x, y, r * .1, "#cfd3a0")
    s = To("caphe-hoa"); hoa_caphe(s, .5, .5, .47); s.xong()
    s = To("caphe-chum")
    for i in range(17):
        a, q = i * 2.4, .30 * math.sqrt((17 - i) / 17)
        hoa_caphe(s, .5 + math.cos(a) * q, .5 + math.sin(a) * q, g.uniform(.15, .19))
    s.xong()

    tim = lambda t: np.clip(np.sin(np.pi * np.clip(t, 0, 1) ** .62), 0, 1) ** .62

    def hoa_giay(s, x, y, r, sang=1.0):
        a0 = g.uniform(0, 6)
        c, c2 = [("#b31577", "#ee4fb0"), ("#a01484", "#dc4cc0"), ("#c41c6e", "#f765a8")][g.integers(3)]
        for i in range(3):
            def to(t, q, c=c, c2=c2):
                a = np.abs(q)
                z = (t - a * .5) * 6
                ph = z - np.floor(z)
                m = tr(c, c2, .15 + t * .7 + .2 * np.sin(np.pi * ph))
                gan = np.exp(-(np.minimum(ph, 1 - ph) / .06) ** 2) * (1 - a ** 2) * .5 + np.exp(-(a / .045) ** 2)
                return (m + (mau("#8a1060") - m) * np.clip(gan * .5, 0, 1)[..., None]) * sang * np.where(q > 0, 1.06, .92)[..., None]
            s.canh(x, y, a0 + i * TAU / 3 + g.normal(0, .12), r * g.uniform(.9, 1), r * .43, tim, to, .4, .02, g.uniform(-.1, .1))
        for i in range(3):
            a = a0 + .5 + i * TAU / 3
            p = (x + math.cos(a) * r * .22, y + math.sin(a) * r * .22)
            s.soi([(x, y), p], r * .035, "#d8a0b0")
            s.cham(*p, r * .072, "#fbf3cf"); s.cham(*p, r * .03, "#e2c860")
    s = To("giay"); hoa_giay(s, .5, .5, .47); s.xong()
    s = To("giay-cum")
    for i in range(26):
        a, q = i * 2.4, .37 * math.sqrt(g.random())
        s.canh(.5 + math.cos(a) * q, .5 + math.sin(a) * q, g.uniform(0, 6.28), g.uniform(.10, .15), .036, thuon, gan_la("#3f6b28", "#6f9c3c"), .3)
    for i in range(62):
        a, q = i * 2.39996, .375 * math.sqrt((62 - i + .5) / 62) * (.88 + .16 * math.sin(i * 1.7))
        hoa_giay(s, .5 + math.cos(a) * q, .5 + math.sin(a) * q, g.uniform(.085, .115), .72 + .36 * i / 62)
    s.xong()

    s = To("da-quy")
    a0 = g.uniform(0, 6)
    for lop in (0, 1):
        for i in range(8 if lop == 0 else 7):
            s.canh(.5, .5, a0 + lop * .4 + i * TAU / (8 - lop) + g.normal(0, .05), .48 * g.uniform(.93, 1), .092, lambda t: np.clip(np.sin(np.pi * np.clip(t, 0, 1) ** 1.25), 0, 1) ** .6, canh_hoa("#e88a06", "#ffc414", "#ffd63c", .20, 4), .34, .01, g.uniform(-.08, .08))
    s.cham(.5, .5, .135, "#a85a0c"); s.cham(.5, .5, .125, "#c8780f")
    for i in range(120):
        a, q = i * 2.39996, .122 * math.sqrt(i / 120)
        s.cham(.5 + math.cos(a) * q, .5 + math.sin(a) * q, .0085, tr("#8a4a0a", "#f8b52a", .15 + .75 * i / 120 * g.uniform(.6, 1.2)))
    s.xong()

    s = To("luc-binh")
    for i in range(6):
        a = math.pi / 2 + math.pi + i * TAU / 6 + math.pi
        s.canh(.5, .47, a + g.normal(0, .04), .48, .155 if i else .185, lambda t: np.clip(np.sin(np.pi * np.clip(t, 0, 1) ** 1.3), 0, 1) ** .6, canh_hoa("#9a7fd2", "#c5aef0", "#dccbfa", .16, 5), .3, .02) if i else None
    s.canh(.5, .47, math.pi / 2, .49, .185, lambda t: np.clip(np.sin(np.pi * np.clip(t, 0, 1) ** 1.2), 0, 1) ** .6, canh_hoa("#8a6cc8", "#bfa6ee", "#dccbfa", .16, 5), .35, .02)
    s.canh(.5, .53, math.pi / 2, .29, .095, nho, lambda t, q: tr("#4a2a96", "#7a50c4", np.abs(q)), 0)
    s.canh(.5, .59, math.pi / 2, .16, .040, nho, lambda t, q: tr("#ffe23c", "#f2b81c", np.abs(q)), 0)
    for i in range(5):
        a = -1.2 + i * .6 - math.pi / 2 + 1.57
        s.soi([(.5, .47), (.5 + .1 * math.cos(a), .47 + .07 * math.sin(a))], .005, "#e9ddfa")
        s.cham(.5 + .1 * math.cos(a), .47 + .07 * math.sin(a), .011, "#6a56a0")
    s.xong()

    # ----- lá riêng từng loài -----
    s = To("la-caphe")
    s.canh(.5, .02, math.pi / 2, 1.95, .47, lambda t: np.clip(np.sin(np.pi * np.clip(t / .93, 0, 1) ** .86), 0, 1) ** .72 * (t < .93) + .04 * (t >= .90) * (1 - t) / .1, gan_la("#1f5424", "#3f8434", 9, .22, .34, .035, 1.0, .36), 0, .022)
    s.xong()
    s = To("la-che")
    s.canh(.5, .02, math.pi / 2, .96, .235, thuon, gan_la("#2f6a28", "#6fa03c", 8, .22, .28, .04), 0, .012)
    s.xong()
    s = To("la-don")
    s.canh(.5, .02, math.pi / 2, .96, .27, thuon, gan_la("#4a7a2c", "#93b84c", 7, .25, .18, .04), 0)
    s.xong()

    s = To("la-tieu")  # tim nhọn, gân cung chạy từ gốc tới mũi

    def to_tieu(t, q):
        a = np.abs(q)
        m = tr("#24592a", "#4c8a34", .2 + .5 * t + .3 * a)
        gan = sum(np.exp(-((a - v) / .035) ** 2) for v in (0, .36, .70))
        phong = np.abs(np.sin(a * np.pi / .355))
        m = m * (.82 + .26 * phong)[..., None] * np.where(q > 0, 1.06, .93)[..., None] + (np.exp(-((q - .52) / .1) ** 2) * np.sin(np.pi * t) * .22)[..., None]
        return m + (mau("#a9c274") - m) * np.clip(gan * .6 * (1 - t * .4), 0, 1)[..., None]
    s.canh(.5, .06, math.pi / 2, .92, .36, lambda t: np.clip(np.sin(np.pi * np.clip(t, 0, 1) ** .52), 0, 1) ** .70 * np.clip(1.08 - .3 * t, 0, 1), to_tieu, 0)
    for b in (-1, 1):
        pass
    s.xong()

    s = To("loc")  # nhánh lộc non
    s.soi([(.5, .02), (.49, .3), (.51, .55)], [.016, .013, .008], "#7a6a34")
    for x, y, a, L in ((.5, .16, 2.55, .36), (.5, .22, .55, .38), (.5, .34, 2.25, .40), (.5, .40, .85, .40), (.505, .5, 1.95, .40), (.505, .5, 1.30, .46)):
        s.canh(x, y, a, L, L * .20, thuon, gan_la("#6f9a34", "#c0d468", 6, .25, .12, .05), .25)
    s.xong()

    s = To("che")  # mặt tán chè: lá già tối bên dưới, búp non sáng bên trên
    for i in range(210):
        q, a = .385 * math.sqrt(g.random()), g.uniform(0, TAU)
        q *= .88 + .12 * math.sin(a * 5 + 1)
        t = i / 210
        s.canh(.5 + math.cos(a) * q, .5 + math.sin(a) * q, a + g.normal(0, .9), g.uniform(.11, .16), .027, thuon, gan_la(mau("#2c5a22") * (.6 + .5 * t), mau("#5d9034") * (.6 + .5 * t), 6, .25, .16), .4, .02)
    for i in range(34):
        q, a = .37 * math.sqrt((i + .5) / 34), i * 2.39996
        x, y, b = .5 + math.cos(a) * q, .5 + math.sin(a) * q, g.uniform(0, TAU)
        for e, L in ((b, .10), (b + 2.2, .09), (b + 1.1, .062), (b + 4.0, .075)):
            s.canh(x, y, e, L, L * .21, thuon, gan_la("#8fb83a", "#d3e56a", 5, .25, .12), .35)
    s.xong()

    # lá bí: tròn năm góc, gân chân vịt, đốm bạc nách gân
    def la_thuy(ten, tam, ban, huong, c, c2, dom, gon_=.02, rang=0):
        s = To(ten)
        X, Y = np.meshgrid((np.arange(s.W) + .5) / s.W, (s.H - np.arange(s.H) - .5) / s.W)
        x, y = X - tam[0], Y - tam[1]
        r, a = np.hypot(x, y), np.arctan2(x, y)  # a = 0 hướng lên ngọn
        f = np.array(huong)  # [(góc thuỳ, dài, bề rộng góc)]
        bk = np.max([L * np.exp(-(np.abs(a - q) / w) ** 2.2) for q, L, w in f], 0)
        bk = np.maximum(bk, ban * (np.abs(a) < 2.95))
        bk = bk * (1 + gon_ * np.sin(a * 47) + gon_ * .6 * np.sin(a * 83 + 1) + rang * np.abs(np.sin(a * 26)))
        al = np.clip((bk - r) * s.W * .7 + .5, 0, 1)
        gan, phu = np.zeros_like(r), np.zeros_like(r)
        for q, L, w in [v for i, v in enumerate(f) if v[0] or not i]:  # gân chính và gân bên
            u, v = x * math.sin(q) + y * math.cos(q), x * math.cos(q) - y * math.sin(q)
            gan = np.maximum(gan, np.exp(-(v / (.0085 * (1.2 - np.clip(u / L, 0, 1)))) ** 2) * (u > 0) * (u < L))
            z = (u - np.abs(v) * .9) / L * 6
            ph = np.abs(z - np.round(z))
            gb = np.exp(-(ph / .075) ** 2) * (np.abs(np.arctan2(v, u)) < w * .62) * (u > 0) * (z > .3)
            phu = np.maximum(phu, gb)
        nh = .5 + .5 * np.sin(x * 61 + np.sin(y * 43) * 2) * np.sin(y * 57 + np.sin(x * 39) * 2)
        m = tr(c, c2, .25 + .55 * r / .5 + .25 * nh) * (.86 + .20 * nh)[..., None]
        m = m + (mau("#cfe0b4") - m) * (dom * np.exp(-((r - .2) / .13) ** 2) * np.clip(nh * 2.2 - 1.1, 0, 1) * .30)[..., None]
        m = m + (mau("#c4d58c") - m) * np.clip(gan * .85 + phu * .36, 0, 1)[..., None]
        s.dan(0, 0, m, al)
        s.xong()
    la_thuy("la-bi", (.5, .42), .385, [(0, .54, .62), (1.15, .485, .56), (-1.15, .485, .56), (2.25, .44, .62), (-2.25, .44, .62)], "#35682a", "#6c9a3e", .8, .012)
    la_thuy("la-daquy", (.5, .10), .16, [(0, .88, .23), (.55, .68, .19), (-.55, .68, .19), (0, .50, .75), (1.15, .42, .34), (-1.15, .42, .34)], "#3a6a2a", "#7ba044", 0, .006, .02)

    s = To("la-cai")  # cải bẹ xanh: bẹ trắng xanh, phiến nhăn
    X, Y = np.meshgrid((np.arange(s.W) + .5) / s.W, (s.H - np.arange(s.H) - .5) / s.H)
    t, x = Y, np.abs(X - .5)
    W = .455 * np.clip(np.sin(np.pi * np.clip((t - .13) / .86, 0, 1) ** .95), 0, 1) ** .55
    W = W * (1 + .022 * np.sin(t * 41 + (X > .5) * 2) + .012 * np.sin(t * 83)) + .02
    be = .088 * (1 - t) ** 1.5 + .012
    al = np.clip((np.maximum(W * (t > .13), be) - x) * s.W * .7 + .5, 0, 1) * (t < .985)
    z = (t - x * .85) * 9
    ph = np.abs(z - np.round(z))
    nh = np.sin(X * 70 + np.sin(Y * 45) * 2.2) * np.sin(Y * 62 + np.sin(X * 50) * 2.2)
    m = tr("#4f8a2c", "#93c44c", .25 + .45 * t + .5 * x + .13 * nh) * (.93 + .07 * nh)[..., None]
    m = m + (mau("#dcebb4") - m) * (np.exp(-(ph / .07) ** 2) * .5 * (x > be))[..., None]
    k = np.clip((be - x) * s.W * .25 + .5, 0, 1)[..., None]
    m = m * (1 - k) + (tr("#e4efc0", "#b4d27a", t * 1.2) * (.92 + .08 * np.cos(x * 300))[..., None]) * k
    s.dan(0, 0, m, al)
    s.xong()

    s = To("bui-nuoc")  # đám bèo tấm
    for i in range(330):
        q, a = .46 * math.sqrt(g.random()), g.uniform(0, TAU)
        r = g.uniform(.010, .021)
        x, y = .5 + math.cos(a) * q * (.8 + .2 * math.sin(a * 4)), .5 + math.sin(a) * q * (.8 + .2 * math.sin(a * 3))
        c = tr("#5d8a2c", "#b4d058", g.random())
        for e in (0, 2.1, 4.2):
            s.cham(x + math.cos(e + i) * r * .9, y + math.sin(e + i) * r * .9, r, c * g.uniform(.85, 1.05), r * .85)
    s.xong()

    def hat_tron(s, x, y, r, c, rom=0):
        """Quả tròn bóng: tối viền, sáng chếch trên trái, đốm nắng."""
        s.canh(x - r, y, 0, 2 * r, r, lambda t: np.sqrt(np.clip(1 - (2 * t - 1) ** 2, 0, 1)),
               lambda t, q: mau(c) * (np.clip(1.50 - .62 * ((2 * t - .75) ** 2 + (q * np.sqrt(np.clip(1 - (2 * t - 1) ** 2, 0, 1)) - .28) ** 2), .55, 1.6))[..., None]
               + (.55 * np.exp(-(((2 * t - .72) ** 2 + (q * np.sqrt(np.clip(1 - (2 * t - 1) ** 2, 0, 1)) - .36) ** 2) / .035)))[..., None], .45)
        if rom:
            s.cham(x + r * .35, y - r * .4, r * .16, "#5a2a16")
    s = To("caphe-qua")
    for lop, (n, q, r) in enumerate(((11, .345, .118), (7, .20, .125), (2, .055, .13))):
        for i in range(n):
            a = i * TAU / n + lop * .4 + g.uniform(-.1, .1)
            c = ("#c4201c", "#b01618", "#d2331f", "#a41318", "#cf2a1e", "#de7a24", "#c4201c", "#86a03a")[g.integers(8)]
            hat_tron(s, .5 + math.cos(a) * q, .5 + math.sin(a) * q, r * g.uniform(.92, 1.06), mau(c) * (.88 + .08 * lop), 1)
    s.xong()
    s = To("tieu-qua")  # ba gié tiêu buông xuống
    for x, lech, dai_, chin in ((.24, -.04, .74, 0), (.76, .05, .80, 1), (.50, .0, .92, 0)):
        u = np.linspace(0, 1, 12)
        s.soi(np.c_[.5 + (x - .5) * np.minimum(1, u * 3 + .15) + lech * u, .99 - dai_ * u], .008, "#8a9a48")
        for j in range(15):
            v = .16 + .82 * j / 14
            for e in (-1, 1, 0):
                r = .038 * (1 - .35 * v ** 3)
                c = tr("#4f7a2a", "#8aa83c", g.random()) if g.random() > (.35 if chin else .06) else tr("#b8301c", "#de8a2c", g.random())
                hat_tron(s, .5 + (x - .5) * min(1, v * 3 + .15) + lech * v + e * r * 1.25, .99 - dai_ * v + (0 if e else r * .9), r, c)
    s.xong()

    s = To("hoa-lam")  # dải men lam quanh chậu: dây lá cuốn và hoa sen, lặp liền hai đầu
    lam, dam_, nhat = "#2b4da3", "#1a337c", "#7f9bd6"
    y0 = 1 / 6
    for y, r in ((.012, .007), (.030, .003), (.321, .007), (.303, .003)):
        s.soi([(0, y), (1, y)], r, lam)
    for i in range(24):  # cánh sen chân chậu và hồi văn trên miệng
        s.canh((i + .5) / 24, .034, math.pi / 2, .030, .017, trung, lambda t, q: tr(dam_, nhat, t), 0)
        s.canh((i + .5) / 24, .300, -math.pi / 2, .022, .015, trung, lambda t, q: tr(lam, nhat, t), 0)
    x = np.linspace(0, 1, 160)
    s.soi(np.c_[x, y0 + .040 * np.sin(x * TAU * 3)], .0042, dam_)
    for i in range(6):  # móc cuốn và lá hai bên dây
        for k_, xx in enumerate((i / 6 + .015, i / 6 + .055, i / 6 + .11, i / 6 + .15)):
            y = y0 + .040 * math.sin(xx * TAU * 3)
            sg = (-1) ** k_
            for e in (.5, 1.25):
                s.canh(xx, y, sg * e + (.0 if k_ < 2 else .3), .050, .011, thuon, lambda t, q: tr(dam_, nhat, np.abs(q) * .9 + t * .2), 0, 0, .1 * sg)
        u = np.linspace(0, 1, 26)
        cx, cy, sg = i / 6 + .0, y0, (-1) ** i
        r = .030 * (1 - u * .8)
        for lap in (0, 1):
            s.soi(np.c_[cx + lap + r * np.cos(u * 9 * sg), cy - sg * .060 + r * np.sin(u * 9 * sg)], .0032, lam)
    for i in range(6):  # bông sen lam ở mỗi bụng sóng
        cx, sg = (i + .5) / 6, (-1) ** i
        cy = y0 + sg * .012
        for a, L in ((0, .062), (.45, .060), (-.45, .060), (.95, .056), (-.95, .056), (1.5, .046), (-1.5, .046)):
            s.canh(cx, cy - .022, math.pi / 2 + a, L * 1.15, .0135, nho, lambda t, q: tr(nhat, dam_, .15 + t * .5 + np.abs(q) ** 2 * .8), 0)
        s.canh(cx, cy - .022, math.pi / 2, .050, .011, nho, lambda t, q: tr("#dfe8fa", lam, np.abs(q) ** 2 + t * .3), 0)
    s.xong()

    # ----- thu nhỏ, lan màu ra vùng trong suốt theo từng hình -----
    im = im.resize((N, N), Image.LANCZOS)
    A = np.asarray(im).astype("f4") / 255
    ra, al = A[..., :3].copy(), A[..., 3].copy()

    def loang(x, r):
        return np.asarray(Image.fromarray((np.clip(x, 0, 1) * 255).astype("u1")).filter(ImageFilter.GaussianBlur(r))) / 255
    TB = {}
    for ten, (x, y, w, h) in O.items():
        u = N // 8
        c = np.s_[y * u:(y + h) * u, x * u:(x + w) * u]
        q, e = A[c][..., :3], al[c]
        tb = (q * e[..., None]).sum((0, 1)) / max(e.sum(), 1)
        TB[ten] = "#%02x%02x%02x" % tuple(int(v * 255) for v in tb)
        lan = np.broadcast_to(tb, q.shape).copy()
        for r in (14, 4, 1.5):
            m = loang(e, r)[..., None]
            lan = np.where(m > .03, loang(q * e[..., None], r) / np.maximum(m, .03), lan)
        ra[c] = np.where(e[..., None] > .85, q, lan)
        print(ten, "phủ %.2f" % (e > .5).mean(), TB[ten])
    ra = np.clip(ra, 0, 1)
    f = Path(__file__).resolve().parents[2] / "chat-lieu/la-4-mau.png"
    # bớt mức màu cho nhẹ file, mắt không thấy khác
    q = (np.dstack([ra, al]) * 255).astype("u1")
    q[..., :3] = np.minimum(255, (q[..., :3].astype(int) + 2) // 4 * 4)
    Image.fromarray(q).save(f, optimize=True)
    print(f, f.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    ve()
