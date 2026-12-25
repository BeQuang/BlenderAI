"""Vẽ bảng lá thứ hai chat-lieu/la-2-mau.png, 2 x 2 ô, nền trong suốt.

Trên trái: nhánh thông kim, cuống ở mép dưới. Trên phải: hoa đào, nụ và cành. Dưới trái: hoa mai. Dưới phải: lá nhỏ rậm (bụi, đa, chè).
Chạy bằng Python thường: python script-blender/lang-mua-hoi/bang_la.py
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RA = Path(__file__).resolve().parents[2] / "chat-lieu/la-2-mau.png"
S, N = 2048, 1024
H = S // 2
g = np.random.default_rng(29)
im = Image.new("RGBA", (S, S), (60, 80, 40, 0))
d = ImageDraw.Draw(im)


def mau(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


def pha(a, b, t=None):
    t = g.random() if t is None else t
    return mau(a) * (1 - t) + mau(b) * t


def m4(c, s=1.0):
    return (*[int(min(255, max(0, v * s))) for v in c], 255)


def trong_o(o, p, le=8):
    x, y = o[0] * H, o[1] * H
    return all(x + le < a < x + H - le and y + le < b < y + H - le for a, b in p)


def gay(o, x, y, goc, dai, day, c, cong=.35):
    """Cành ngoằn ngoèo, thon dần. Trả về các điểm trên cành."""
    p, n = [], 14
    for i in range(n):
        p.append((x, y, goc))
        goc += g.normal(0, cong / 3)
        x, y = x + math.cos(goc) * dai / n, y + math.sin(goc) * dai / n
    q = [(o[0] * H + a, o[1] * H + b) for a, b, _ in p]
    for i in range(n - 1):
        if trong_o(o, q[i:i + 2], 4):
            r = day * (1 - .75 * i / n)
            d.line(q[i:i + 2], m4(c, .75), int(r + 2))
            d.line([(a - r * .15, b - r * .2) for a, b in q[i:i + 2]], m4(c, 1.2), max(1, int(r * .5)))
    return p


def chiec(o, x, y, goc, dai, rong, c, gan=True, tu=.8):
    t = np.linspace(0, 1, 11)
    w = rong * np.sin(np.pi * t ** tu) ** .8
    cx, cy = o[0] * H + x + np.cos(goc) * dai * t, o[1] * H + y + np.sin(goc) * dai * t
    nx, ny = -np.sin(goc), np.cos(goc)
    a, b = [*zip(cx + nx * w, cy + ny * w)], [*zip(cx - nx * w, cy - ny * w)]
    if not trong_o(o, a + b):
        return
    giua = [*zip(cx, cy)]
    d.polygon(a + giua[::-1], m4(c, 1.08))  # hai nửa lá sáng tối khác nhau
    d.polygon(b + giua[::-1], m4(c, .88))
    if gan:
        d.line(giua, m4(c, 1.35), 2)


def thong():
    o = (0, 0)
    for sau in (0, 1):  # lớp sau tối, lớp trước sáng
        truc = [(H / 2, H - 14 - i * (H - 90) / 23, -math.pi / 2) for i in range(24)]
        nhanh = [(truc, 11)]
        for i in range(2, 21):
            ben = 1 if (i + sau) % 2 else -1
            L = (H * .47) * (1 - (i / 23) ** 1.6 * .8) * g.uniform(.85, 1.05)
            x, y, _ = truc[i]
            a = -math.pi / 2 + ben * g.uniform(.75, .98)
            nhanh.append(([(x + math.cos(a) * L * t, y + math.sin(a) * L * t + 30 * t * t, a) for t in np.linspace(0, 1, 15)], 7))
        for p, day in nhanh:
            q = [(a, b) for a, b, _ in p]
            d.line([v for v in q if trong_o(o, [v])], m4(mau("#5a4028")), int(day * .8))
            n = int(math.dist(q[0], q[-1]) / 5)
            for i in range(n):
                t = i / n
                j = min(len(p) - 2, int(t * (len(p) - 1)))
                f = t * (len(p) - 1) - j
                x, y, a = p[j][0] * (1 - f) + p[j + 1][0] * f, p[j][1] * (1 - f) + p[j + 1][1] * f, p[j][2]
                for ben in (-1, 1):
                    b, L = a + ben * g.uniform(.4, .95), g.uniform(44, 74) * (1 - .3 * t)
                    r = [(x, y), (x + math.cos(b) * L, y + math.sin(b) * L)]
                    if trong_o(o, r, 5):
                        d.line(r, m4(pha("#23421f", "#4f7434"), (.62 if sau == 0 else 1) * g.uniform(.85, 1.2)), 4)


def hoa(o, x, y, r, ngoai, trong, nhuy, det=1.0):
    """Hoa năm cánh tròn, lòng hoa sẫm, có nhị."""
    a0, ng = g.random() * 6.28, g.random() * 3.14
    X, Y = o[0] * H + x, o[1] * H + y

    def dat(u, v):  # hoa nghiêng thì dẹt lại theo một hướng
        u2, v2 = u * math.cos(ng) + v * math.sin(ng), (-u * math.sin(ng) + v * math.cos(ng)) * det
        return X + u2 * math.cos(ng) - v2 * math.sin(ng), Y + u2 * math.sin(ng) + v2 * math.cos(ng)
    if not trong_o(o, [(X - r * 1.1, Y - r * 1.1), (X + r * 1.1, Y + r * 1.1)]):
        return
    for lop, (tl, c) in enumerate(((1, ngoai * .86), (.95, ngoai), (.55, ngoai * .55 + trong * .45), (.3, trong))):
        for i in range(5):
            a = a0 + i * 1.2566
            v = []
            for t in np.linspace(0, 6.28, 15):
                px, py = r * tl * (.55 + .45 * math.cos(t)), r * tl * .40 * math.sin(t)
                v.append(dat(px * math.cos(a) - py * math.sin(a), px * math.sin(a) + py * math.cos(a)))
            d.polygon(v, m4(c, 1 + .05 * (i % 2)))
    for i in range(11):
        a = i * .571
        q = dat(math.cos(a) * r * .33, math.sin(a) * r * .33)
        d.line([(X, Y), q], m4(nhuy, .9), 2)
        d.ellipse([q[0] - 3, q[1] - 3, q[0] + 3, q[1] + 3], m4(nhuy, 1.15))


def canh_hoa(o, ngoai, ngoai2, trong, nhuy, nu, vo, la1, la2):
    """Cành khẳng khiu toả từ giữa ra, hoa bám dọc cành, đầu cành là nụ."""
    diem = []
    for i in range(9):
        a = i * .698 + g.normal(0, .15)
        p = gay(o, H / 2 + math.cos(a) * 20, H / 2 + math.sin(a) * 20, a, H * g.uniform(.36, .45), 13, mau(vo))
        diem += p[2:]
        for j in (5, 8, 10):
            diem += gay(o, p[j][0], p[j][1], p[j][2] + g.choice((-1, 1)) * g.uniform(.6, 1), H * .13, 6, mau(vo))[3:]
    for x, y, a in diem:
        if g.random() < .3:
            chiec(o, x, y, a + g.normal(0, .9), g.uniform(45, 80), g.uniform(8, 12), pha(la1, la2))
    for x, y, a in diem:
        if g.random() < .30:
            x2, y2 = x + math.cos(a + 1.2) * 22, y + math.sin(a + 1.2) * 22
            d.line([(o[0] * H + x, o[1] * H + y), (o[0] * H + x2, o[1] * H + y2)], m4(mau(la2), .8), 3)
            chiec(o, x2 - 6, y2 - 6, a + .8, 30, 11, pha(nu, ngoai), False)
    for i in g.permutation(len(diem)):
        x, y, a = diem[i]
        if g.random() < .30:
            hoa(o, x + g.normal(0, 18), y + g.normal(0, 18), g.uniform(62, 86), pha(ngoai, ngoai2), mau(trong), mau(nhuy), g.uniform(.55, 1))


def la_nho():
    o = (1, 1)
    for i in range(30):
        a = g.random() * 6.28
        gay(o, H / 2, H / 2, a, H * .42, 8, mau("#5d4a30"))
    for i in range(1000):
        t = i / 1000
        r, s = H * .455 * math.sqrt(g.random()), g.random() * 6.28
        # viền tán gồm nhiều chùm nhỏ nhô ra thụt vào, không tròn vo
        r *= .86 + .14 * math.sin(s * 7 + 1) * math.sin(s * 3)
        L = g.uniform(46, 78)
        chiec(o, H / 2 + math.cos(s) * r, H / 2 + math.sin(s) * r, s + g.normal(0, .9), L, L * g.uniform(.2, .27), pha("#33501f", "#6f9038") * (.55 + .55 * t), tu=.9)


thong()
canh_hoa((1, 0), "#e07b98", "#f6bccb", "#b93a62", "#f3dca0", "#c23c66", "#4a3428", "#55752f", "#86a04a")
canh_hoa((0, 1), "#eeb21c", "#f9d64a", "#cf8a12", "#b8561c", "#9aa53a", "#4b3a2b", "#6f7f2c", "#a07a35")
la_nho()
im = im.resize((N, N), Image.LANCZOS)
a = np.asarray(im).astype("f4") / 255
al = a[..., 3]


def loang(x, r):
    return np.asarray(Image.fromarray((np.clip(x, 0, 1) * 255).astype("u1")).filter(ImageFilter.GaussianBlur(r))) / 255


# lan màu lá ra vùng trong suốt để mép không viền; làm riêng từng ô để màu hoa không lem sang lá
ra = a[..., :3].copy()
for i in (0, 1):
    for j in (0, 1):
        c = np.s_[i * N // 2:(i + 1) * N // 2, j * N // 2:(j + 1) * N // 2]
        q, x = a[c][..., :3], al[c]
        tb = (q * x[..., None]).sum((0, 1)) / x.sum()
        print("ô", i, j, "phủ %.2f" % (x > .5).mean(), "màu trung bình", "#%02x%02x%02x" % tuple(int(v * 255) for v in tb))
        w = loang(x, 10)[..., None]
        ra[c] = np.where(x[..., None] > .5, q, np.where(w > .02, loang(q * x[..., None], 10) / np.maximum(w, .02), tb))
Image.fromarray((np.clip(np.dstack([ra, al]), 0, 1) * 255).astype("u1")).save(RA)
