"""Vẽ bộ vật liệu bán tả thực dùng chung cho Làng mẫu, lưu vào chat-lieu/.

Mỗi vật liệu có ba ảnh lặp được: <tên>-mau.jpg (màu), <tên>-noi.jpg (normal), <tên>-nham.jpg (xanh lá: độ nhám, xanh dương: kim loại, đỏ: bóng khe).
Mọi ảnh đều tính bằng công thức, không chép từ đâu cả. Chạy bằng Python thường, cần numpy và pillow:
    python script-blender/lang-mau/chat_lieu.py [tên vật liệu ...]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RA = Path(__file__).resolve().parents[2] / "chat-lieu"
N = 1024
Y, X = np.mgrid[0:N, 0:N] / N


def nhieu(mu=2.0, hat=0, thap=1, cao=N, sx=1.0, sy=1.0):
    """Nhiễu lặp được, lọc theo tần số: mu lớn thì mịn; sx, sy kéo dài vân. Trả về 0..1."""
    g = np.random.default_rng(hat)
    fx, fy = np.fft.rfftfreq(N, 1 / N) * sx, np.fft.fftfreq(N, 1 / N) * sy
    f = np.hypot(fx[None], fy[:, None])
    a = np.where((f >= thap) & (f <= cao), 1 / np.maximum(f, 1) ** (mu / 2 + .5), 0)
    z = np.fft.irfft2(np.fft.rfft2(g.standard_normal((N, N))) * a, s=(N, N))
    lo, hi = np.percentile(z, [1, 99])
    return np.clip((z - lo) / (hi - lo), 0, 1)


def muot(a, lo, hi):
    t = np.clip((a - lo) / (hi - lo), 0, 1)
    return t * t * (3 - 2 * t)


def mau(h):
    return np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])


def pha(a, b, t):
    return a * (1 - t[..., None]) + b * t[..., None]


def nen(h):
    return np.broadcast_to(mau(h), (N, N, 3)).copy()


def luu(ten, c, cao, nham, manh=2.0, kim=0.0, khe=None):
    """cao: độ cao 0..1, manh: độ gắt của normal."""
    dx = (np.roll(cao, -1, 1) - np.roll(cao, 1, 1)) * manh * N / 256
    dy = (np.roll(cao, -1, 0) - np.roll(cao, 1, 0)) * manh * N / 256
    n = np.dstack([-dx, dy, np.ones_like(dx)])
    n /= np.linalg.norm(n, axis=2, keepdims=True)
    khe = np.ones((N, N)) if khe is None else khe
    orm = np.dstack([np.broadcast_to(k, (N, N)) for k in (khe, nham, kim)])
    for duoi, a, q in (("mau", c, 86), ("noi", n * .5 + .5, 88), ("nham", orm, 80)):
        Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype("u1")).save(RA / f"{ten}-{duoi}.jpg", quality=q, subsampling=0 if duoi == "noi" else 2)
    print("xong", ten)


def o_gach(cot, hang, le=True, mach=.03):
    """Lưới gạch: trả về (mặt gạch 0..1, số ngẫu nhiên từng viên, toạ độ trong viên)."""
    v = Y * hang
    j = np.floor(v).astype(int)
    u = X * cot + (.5 * (j % 2) if le else 0)
    i = np.floor(u).astype(int) % cot
    fu, fv = u % 1, v % 1
    d = np.minimum(np.minimum(fu, 1 - fu) * hang / cot * (1 if hang > cot else 1) * (N / N), np.minimum(fv, 1 - fv))
    d = np.minimum(np.minimum(fu, 1 - fu) / cot, np.minimum(fv, 1 - fv) / hang) * cot
    r = np.random.default_rng(cot * 100 + hang).random((hang, cot))
    return muot(d, mach * .4, mach), r[j % hang, i], fu, fv


# ---------- từng vật liệu ----------
def voi():
    """Tường vôi cũ, gần trắng để nhuộm màu: loang nước, rạn chân chim, chỗ tróc lộ vữa."""
    a, b, h = nhieu(2.4, 1, 1, 40), nhieu(1.6, 2, 4), nhieu(1, 3, 40)
    chay = nhieu(1.8, 4, 2, 200, sx=1, sy=9)
    c = nen("#f4f1ea") * (0.86 + .14 * a)[..., None] * (0.95 + .05 * h)[..., None]
    c = pha(c, c * mau("#cfc6b0"), muot(chay, .62, .95) * .5)
    troc = muot(nhieu(2.2, 5, 3), .86, .9)
    c = pha(c, nen("#b8aa95") * (.85 + .3 * h)[..., None], troc * .8)
    ran = 1 - muot(np.abs(nhieu(2.3, 6, 3) - .5), 0, .006)
    ran *= muot(nhieu(2, 7, 2, 12), .55, .75)
    c *= (1 - .35 * ran)[..., None]
    luu("voi", c, .5 * b + .12 * h - .5 * troc - .4 * ran, .84 + .1 * a, 1.1)


def be_tong():
    a, b, h = nhieu(2.2, 11), nhieu(1.2, 12, 20), nhieu(.6, 13, 90)
    ro = muot(nhieu(1, 14, 50, 160), .93, .98)
    c = pha(nen("#8f8c85"), nen("#b9b5ab"), a) * (.9 + .16 * h)[..., None]
    c = pha(c, nen("#6d6a5e"), muot(nhieu(2.4, 15, 1, 30), .6, .95) * .45) * (1 - .4 * ro)[..., None]
    luu("be-tong", c, .4 * b + .3 * h - .6 * ro, .82 + .12 * b, 1.2)


def gach():
    m, r, fu, fv = o_gach(6, 18, mach=.07)
    a, h = nhieu(1.6, 21, 4), nhieu(.8, 22, 50)
    c = pha(nen("#8e4530"), nen("#b9694a"), r) * (.75 + .35 * a)[..., None] * (.9 + .15 * h)[..., None]
    c = pha(nen("#9d9484") * (.8 + .3 * h)[..., None], c, m)
    c = pha(c, nen("#cfc8b8"), muot(nhieu(2, 23, 2), .72, .95) * .35)
    luu("gach", c, .8 * m + .15 * r + .2 * a * m + .08 * h, .9 - .06 * m, 2.2, khe=.6 + .4 * m)


def gach_san():
    """Gạch đất nung vuông 30 cm, lát sân và nền nhà."""
    m, r, _, _ = o_gach(5, 5, le=False, mach=.022)
    a, h = nhieu(2, 31, 3), nhieu(.8, 32, 50)
    c = pha(nen("#96503a"), nen("#b8714f"), r * .7 + a * .3) * (.84 + .2 * h)[..., None]
    c = pha(c, nen("#6f5c4c"), muot(nhieu(2.2, 33, 1, 60), .55, .95) * .45)
    c = pha(nen("#5e554a"), c, m)
    luu("gach-san", c, .7 * m + .12 * r + .12 * a + .05 * h, .62 + .22 * a, 1.5, khe=.6 + .4 * m)


def gach_via():
    m, r, _, _ = o_gach(5, 10, mach=.03)
    a, h = nhieu(2, 41, 2), nhieu(.7, 42, 60)
    c = pha(nen("#8d877c"), nen("#aaa397"), r) * (.82 + .2 * a)[..., None] * (.9 + .16 * h)[..., None]
    c = pha(nen("#57534a"), c, m)
    c = pha(c, nen("#5d6446"), muot(nhieu(2, 43, 3), .7, .95) * (1 - .6 * m) * .7)
    luu("gach-via", c, .7 * m + .2 * r + .15 * h, .85 + .1 * h, 1.6, khe=.6 + .4 * m)


def ngoi():
    """Ngói âm dương: cột sóng dọc, xếp lớp ngang, rêu ở khe."""
    cot, hang = 8, 6
    r = np.random.default_rng(5).random((hang, cot))
    u, v = X * cot, Y * hang
    i, j, fu, fv = np.floor(u).astype(int) % cot, np.floor(v).astype(int) % hang, u % 1, v % 1
    song = np.sqrt(np.clip(1 - (2 * fu - 1) ** 2, 0, 1))
    mep = muot(fv, .0, .07)
    cao = .62 * song + .34 * fv * 1.0
    a, h = nhieu(1.7, 51, 3), nhieu(.8, 52, 40)
    c = pha(nen("#8a3f2a"), nen("#b8613f"), r[j, i]) * (.7 + .4 * a)[..., None] * (.9 + .16 * h)[..., None]
    c *= (.45 + .55 * muot(song, .05, .7))[..., None] * (.6 + .4 * mep)[..., None]
    reu = muot(nhieu(2, 53, 2), .5, .85) * (1 - .7 * song) + muot(nhieu(1.6, 54, 5), .8, .95) * .6
    c = pha(c, nen("#4c4d33") * (.7 + .5 * h)[..., None], np.clip(reu, 0, 1) * .75)
    luu("ngoi", c, cao + .05 * a + .03 * h, .86 + .08 * a, 2.6, khe=.5 + .5 * muot(song, 0, .5))


def ton():
    """Tôn sóng, gần trắng để nhuộm màu; vệt gỉ chảy dọc."""
    song = .5 + .5 * np.sin(X * 2 * np.pi * 12)
    a = nhieu(2, 61, 2)
    gi = muot(nhieu(1.8, 62, 2, 300, sx=1, sy=7), .7, .93) * muot(a, .3, .8)
    c = nen("#e6e8e8") * (.78 + .22 * a)[..., None] * (.82 + .18 * song)[..., None]
    c = pha(c, pha(nen("#6f3b1f"), nen("#a7602f"), nhieu(1.2, 63, 8)), gi * .85)
    luu("ton", c, song * .8 + .05 * a, .42 + .2 * a + .35 * gi, 2.0, .55 * (1 - gi))


def go():
    """Gỗ thớ dọc theo trục đứng của ảnh, màu trung tính để nhuộm."""
    van = nhieu(1.7, 71, 2, 400, sx=1, sy=14)
    min_ = nhieu(.8, 72, 30, 500, sx=1, sy=25)
    x = X * 6
    kh = muot(np.minimum(x % 1, 1 - x % 1), .008, .03)
    r = np.random.default_rng(7).random(6)[np.floor(x).astype(int) % 6]
    c = pha(nen("#8b6a4a"), nen("#c9a67c"), van * .7 + r * .3) * (.8 + .26 * min_)[..., None]
    c *= (.45 + .55 * kh)[..., None]
    c = pha(c, nen("#8a8478"), muot(nhieu(2, 73, 1, 50), .6, 1) * .35)
    luu("go", c, .6 * kh + .22 * van + .2 * min_, .68 + .18 * min_, 1.5, khe=.6 + .4 * kh)


def kim_loai():
    """Sắt sơn: nền sơn nhuộm màu, trầy xước, gỉ ở chỗ tróc."""
    a, h = nhieu(2, 81, 2), nhieu(.8, 82, 60)
    gi = muot(nhieu(1.5, 83, 4), .83, .9)
    c = pha(nen("#eceae6") * (.88 + .12 * a)[..., None], nen("#74452a") * (.7 + .6 * h)[..., None], gi)
    luu("kim-loai", c, .1 * h + .2 * a - .35 * gi, .38 + .15 * a + .4 * gi, .9, .0)


def vai():
    x, y = np.sin(X * 2 * np.pi * 150), np.sin(Y * 2 * np.pi * 150)
    a = nhieu(2.4, 91, 1, 60)
    c = nen("#f0eee9") * (.8 + .2 * a)[..., None] * (.93 + .035 * (x + y))[..., None]
    luu("vai", c, .12 * (x * (y > 0) + y * (x > 0)) + 1.2 * nhieu(2.8, 92, 1, 14), .9, .7)


def tranh():
    """Mái lá, rơm: sợi dọc xếp lớp."""
    s, t = nhieu(.9, 101, 20, 500, sx=1, sy=22), nhieu(1.4, 102, 6, 300, sx=1, sy=9)
    lop = (Y * 5) % 1
    c = pha(nen("#6b5738"), nen("#b59a66"), s * .6 + t * .4) * (.55 + .45 * muot(lop, 0, .35))[..., None]
    luu("tranh", c, .5 * s + .3 * t + .5 * lop, .95, 2.0, khe=.5 + .5 * muot(lop, 0, .3))


def da():
    a, b, h = nhieu(2, 111, 2), nhieu(1.3, 112, 8), nhieu(.7, 113, 60)
    c = pha(nen("#77746c"), nen("#a7a297"), a) * (.75 + .3 * b)[..., None] * (.9 + .15 * h)[..., None]
    c = pha(c, nen("#596043"), muot(nhieu(2, 114, 2), .68, .92) * .55)
    luu("da", c, .6 * b + .5 * a + .1 * h, .86, 1.7)


def vo_cay():
    r = nhieu(1.3, 121, 6, 300, sx=1, sy=4)
    nut = 1 - np.abs(2 * r - 1)
    h = nhieu(.8, 122, 40)
    c = pha(nen("#9a8a76"), nen("#4d4135"), muot(nut, .55, .95)) * (.8 + .3 * h)[..., None]
    c = pha(c, nen("#77805c"), muot(nhieu(2, 123, 1), .6, .95) * .5)
    luu("vo-cay", c, -nut + .2 * h, .93, 1.6)


def nhua_duong():
    a, h, k = nhieu(2.2, 131, 1, 80), nhieu(.4, 132, 90), nhieu(.3, 133, 200)
    da_ = muot(k, .72, .9)
    c = pha(nen("#4b4a48"), nen("#6b6964"), a) * (.8 + .3 * h)[..., None]
    c = pha(c, nen("#918d85"), da_ * .5)
    ran = 1 - muot(np.abs(nhieu(2.2, 134, 3) - .5), 0, .005)
    ran *= muot(nhieu(2, 135, 1, 10), .5, .8)
    c *= (1 - .5 * ran)[..., None]
    luu("nhua-duong", c, .4 * h + .4 * da_ - .6 * ran, .88 - .1 * a, 1.0)


def dat():
    a, b, h = nhieu(2.1, 141, 1), nhieu(1.2, 142, 12), nhieu(.6, 143, 70)
    soi = muot(nhieu(.8, 144, 50, 170), .9, .97)
    c = pha(nen("#7d6248"), nen("#ab8b67"), a) * (.78 + .3 * b)[..., None] * (.92 + .12 * h)[..., None]
    c = pha(c, nen("#a49a8a"), soi * .7)
    luu("dat", c, .5 * a + .5 * b + .7 * soi + .1 * h, .93, 1.4)


def co():
    """Mặt cỏ nhìn từ trên: nhiều lá ngắn chồng nhau."""
    g = np.random.default_rng(151)
    im, ca = Image.new("RGB", (N, N), "#3e4a22"), Image.new("L", (N, N), 30)
    d, e = ImageDraw.Draw(im), ImageDraw.Draw(ca)
    n = 26000
    for k in range(n):
        t = k / n
        x, y, s, l = g.random() * N, g.random() * N, g.random() * 6.28, g.uniform(10, 30)
        m = pha(mau("#4c5a26"), mau("#93a04c") if g.random() > .16 else mau("#b3a267"), np.array(g.random() * (.35 + .65 * t))).ravel()
        for ox in (0, -N, N) if not 40 < x < N - 40 else (0,):
            for oy in (0, -N, N) if not 40 < y < N - 40 else (0,):
                p = [(x + ox, y + oy), (x + ox + np.cos(s) * l, y + oy + np.sin(s) * l)]
                d.line(p, tuple(int(v * 255) for v in m), 2)
                e.line(p, int(60 + 190 * t), 2)
    c = np.asarray(im) / 255 * (.8 + .3 * nhieu(2.2, 152, 1, 40))[..., None]
    luu("co", c, np.asarray(ca) / 255, .92, .9)


def la():
    """Bảng lá có nền trong suốt, 2x2 ô: tán rộng, hoa phượng, tre, lá kép (nhãn, xoài)."""
    S, g = 2048, np.random.default_rng(161)
    im = Image.new("RGBA", (S, S), (70, 92, 38, 0))
    d = ImageDraw.Draw(im)
    H = S // 2

    def chiec(ox, oy, x, y, goc, dai, rong, m, gan=True):
        t = np.linspace(0, 1, 9)
        w = rong * np.sin(np.pi * t ** .8) ** .9
        cx, cy = x + np.cos(goc) * dai * t, y + np.sin(goc) * dai * t + dai * .12 * t * t
        nx, ny = -np.sin(goc), np.cos(goc)
        p = [(ox + a, oy + b) for a, b in [*zip(cx + nx * w, cy + ny * w), *zip((cx - nx * w)[::-1], (cy - ny * w)[::-1])]]
        if min(min(q) for q in p) < 6 or any(not (ox + 6 < a < ox + H - 6 and oy + 6 < b < oy + H - 6) for a, b in p):
            return
        d.polygon(p, (*[int(v * 255) for v in m], 255))
        if gan:
            d.line([(ox + a, oy + b) for a, b in zip(cx, cy)], (*[int(min(1, v * 1.25) * 255) for v in m], 255), 3)

    def sac(a, b):
        return pha(mau(a), mau(b), np.array(g.random())).ravel()

    for lop in range(330):  # tán rộng
        t = lop / 330
        r, s = H * .43 * np.sqrt(g.random()), g.random() * 6.28
        x, y = H / 2 + np.cos(s) * r * .8, H / 2 + np.sin(s) * r * .8
        chiec(0, 0, x, y, s + g.normal(0, .7), g.uniform(90, 150), g.uniform(22, 34), sac("#33471d", "#5d7a31") * (.65 + .5 * t))
    for lop in range(620):  # phượng: lá li ti rồi chùm hoa đỏ
        r, s = H * .42 * np.sqrt(g.random()), g.random() * 6.28
        x, y = H / 2 + np.cos(s) * r, H / 2 + np.sin(s) * r
        if lop < 330:
            for q in range(5):
                chiec(H, 0, x + q * 11, y + q * 5, s + 1.4, 46, 6, sac("#435a22", "#7d9440"), False)
        else:
            for q in range(4):
                chiec(H, 0, x, y, s + q * 1.57, g.uniform(26, 44), g.uniform(11, 17), sac("#a01c10", "#e2502a"), False)
    for lop in range(170):  # tre
        t = lop / 170
        x, y = H * g.uniform(.16, .84), H * g.uniform(.08, .7)
        chiec(0, H, x, y, g.normal(1.57, .75), g.uniform(170, 300), g.uniform(9, 15), sac("#50651f", "#9aa84a") * (.7 + .4 * t))
    for nh in range(26):  # lá kép
        s, x, y = nh / 26 * 6.28 + g.normal(0, .2), H / 2, H / 2
        dai = g.uniform(.28, .44) * H
        m = sac("#2c4419", "#587a2e") * (.7 + .45 * nh / 26)
        for q in range(4, 13):
            p = q / 13 * dai
            for ben in (-1, 1):
                chiec(H, H, x + np.cos(s) * p, y + np.sin(s) * p, s + ben * .8, 95, 17, m * g.uniform(.85, 1.15))
    im = im.resize((N, N), Image.LANCZOS)
    a = np.asarray(im).astype("f4") / 255  # lan màu ra vùng trong suốt để mép lá không bị viền
    rgb, al = a[..., :3] * a[..., 3:], a[..., 3]
    m1 = np.asarray(Image.fromarray((np.clip(rgb, 0, 1) * 255).astype("u1")).filter(ImageFilter.GaussianBlur(12))) / 255
    m2 = np.asarray(Image.fromarray((al * 255).astype("u1")).filter(ImageFilter.GaussianBlur(12))) / 255
    lan = np.where(al[..., None] > .5, a[..., :3], m1 / np.maximum(m2, .02)[..., None])
    Image.fromarray((np.clip(np.dstack([lan, al]), 0, 1) * 255).astype("u1")).save(RA / "la-mau.png")
    print("xong la")


TAT_CA = {"voi": voi, "be-tong": be_tong, "gach": gach, "gach-san": gach_san, "gach-via": gach_via, "ngoi": ngoi, "ton": ton, "go": go, "kim-loai": kim_loai,
          "vai": vai, "tranh": tranh, "da": da, "vo-cay": vo_cay, "nhua-duong": nhua_duong, "dat": dat, "co": co, "la": la}
if __name__ == "__main__":
    RA.mkdir(exist_ok=True)
    for t in sys.argv[1:] or TAT_CA:
        TAT_CA[t]()
