"""Vẽ bảng lá thứ ba chat-lieu/la-3-mau.png cho cây lớn Việt Nam, 4 x 4 ô, nền trong suốt, cuống ở giữa mép dưới, ngọn hướng lên.

Hàng 1: nhánh tre, nhánh tre rủ, lá kép phượng, chùm hoa phượng. Hàng 2: lá đa (mít), lá xoài, chùm hoa bằng lăng, lá bằng lăng.
Hàng 3: cành hoa gạo, lá trầu, lá đước, lá thốt nốt (cuống ở tâm). Hàng 4: bốn tàu lá chuối nằm ngang (nguyên, rách, rách nhiều, khô), lá nhỏ rậm.
Chạy bằng Python thường: python script-blender/dong-vat-cay-coi/bang_la_3.py
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RA = Path(__file__).resolve().parents[2] / "chat-lieu/la-3-mau.png"
H, O = 1024, 512  # cỡ ô lúc vẽ và lúc ghi
g = np.random.default_rng(31)
PI = math.pi
LEN = -PI / 2


def mau(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float) if isinstance(h, str) else h


def pha(a, b, t=None):
    t = g.random() if t is None else t
    return mau(a) * (1 - t) + mau(b) * t


def m4(c, s=1.0):
    return (*[int(min(255, max(0, v * s))) for v in mau(c)], 255)


class To:
    """Tờ giấy một ô."""

    def __init__(self, w=H, h=H):
        self.w, self.h, self.im = w, h, Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)

    def lot(self, p, le=6):
        return all(le < a < self.w - le and le < b < self.h - le for a, b in p)

    def canh(self, p, day, c, cuoi=.3):
        """Cành theo đường điểm, thon dần, có mặt sáng."""
        n = len(p) - 1
        for s, k, lech in ((.62, 1.0, 0), (1.15, .45, -.18)):
            for i in range(n):
                r = day * (1 - (1 - cuoi) * i / n)
                a, b = [(x + lech * r, y + lech * r) for x, y in p[i:i + 2]]
                self.d.line([a, b], m4(c, s), max(2, int(r * k)))
                if k == 1:
                    self.d.ellipse([b[0] - r / 2, b[1] - r / 2, b[0] + r / 2, b[1] + r / 2], m4(c, s))

    def la(self, x, y, goc, dai, rong, c, tu=.8, cong=0.0, mu=.8, gan=1.32, phu=0, dam=.84, nhon=0.0):
        """Một lá: hai nửa sáng tối khác nhau, viền sau sẫm để tách lớp. cong: tổng góc uốn. phu: số cặp gân bên. nhon: mũi kéo dài."""
        t = np.linspace(0, 1, 15)
        a = goc + cong * t
        cx = x + np.r_[0, np.cumsum(np.cos(a[:-1]))] * dai / 14
        cy = y + np.r_[0, np.cumsum(np.sin(a[:-1]))] * dai / 14
        w = rong * np.maximum(0, np.sin(PI * t ** tu)) ** mu
        if nhon:
            w = np.where(t > 1 - nhon, np.maximum(w * .25, w * ((1 - t) / nhon) ** .6), w)
        nx, ny = -np.sin(a), np.cos(a)
        A, B, G = [*zip(cx + nx * w, cy + ny * w)], [*zip(cx - nx * w, cy - ny * w)], [*zip(cx, cy)]
        if not self.lot(A + B):
            return False
        self.d.line(A, m4(c, .5), 5)
        self.d.line(B, m4(c, .5), 5)
        self.d.polygon(A + G[::-1], m4(c, 1.1))
        self.d.polygon(B + G[::-1], m4(c, dam))
        for i in range(phu):
            j = int(1 + (i + .4) * 12 / phu)
            q = min(14, j + 2)
            for M, s in ((A, 1.28), (B, 1.05)):
                e = (G[q][0] * .15 + M[q][0] * .85, G[q][1] * .15 + M[q][1] * .85)
                self.d.line([G[j], e], m4(c, s), 2)
        if gan:
            self.d.line(G, m4(c, gan), max(2, int(rong * .12)))
        return True


def duong(x, y, goc, dai, n=14, cong=0.0, run=.05):
    """Đường cong: danh sách (x, y) và góc tại từng điểm."""
    p, a = [], []
    for i in range(n + 1):
        p.append((x, y))
        a.append(goc)
        x, y = x + math.cos(goc) * dai / n, y + math.sin(goc) * dai / n
        goc += cong / n + g.normal(0, run)
    return p, a


# ===== TRE =====
def tre(ru):
    """Nhánh tre rủ: cọng dài mảnh, lá hẹp như lưỡi lúa cùng xuôi về phía ngọn. Lá xuôi một chiều thì nhìn xa mới ra tre, xoè tròn là ra lá phong."""
    t, r = To(), np.random.default_rng(71 + ru)
    for lop in range(3):  # lớp sau tối, lớp trước sáng
        s = (.62, .84, 1.08)[lop]
        nhanh = [duong(H / 2 + (lop - 1) * 16, H - 8, LEN + (lop - 1) * .10, H * (.80 if ru else .72), 16, -(lop - 1) * .25, .02)]
        for i in range(1 + lop, 13, 3):
            ben = 1 if (i // 3 + lop) % 2 else -1
            nhanh.append(duong(*nhanh[0][0][i], nhanh[0][1][i] + ben * r.uniform(.40, .70 if ru else .85), H * .44 * (1 - i / 24) * r.uniform(.85, 1.1), 8, -ben * .35, .03))
        for j, (p, a) in enumerate(nhanh):
            t.canh(p, 8 if j == 0 else 5, pha("#8c8f45", "#a8a657"))
        for j, (p, a) in enumerate(nhanh):
            for i in range(2 + lop % 2, len(p), 2 if j else 3):
                cuoi = i >= len(p) - (2 if j else 3)
                for q in ((-.30, 0, .30) if cuoi else (-.42, .42)):
                    b = a[i] + q * r.uniform(.8, 1.25) + r.normal(0, .06)
                    c = pha("#c9b45c", "#b89a4a", r.random()) if r.random() < .04 else pha("#668a30", "#b0bd58", r.random())
                    t.la(*p[i], b, r.uniform(170, 245), r.uniform(12, 15), c * s * r.uniform(.9, 1.1), .5, -q * .5 + r.normal(0, .12), .9, 1.22)
    return t


# ===== PHƯỢNG =====
def la_phuong(t, x, y, goc, dai, c, cap=13, cong=.2, ngang=.40):
    """Lá kép lông chim hai lần: sống lá, các lá chét con mang hàng lá nhỏ li ti."""
    P, A = duong(x, y, goc, dai, cap + 2, cong, .012)
    t.canh(P, 9, "#8a9a4a")
    for i in range(2, len(P)):
        v = (i - 1) / (len(P) - 2)
        L = dai * ngang * math.sin(PI * min(.93, .22 + .72 * v)) ** .8
        for ben in (-1, 1):
            b = A[i] + ben * (1.15 - .45 * v)
            p, a = duong(*P[i], b, L, 12, -ben * .25, .01)
            t.d.line(p, m4(c, .7), 3)
            for j in range(1, 13):
                m = 34 * math.sin(PI * min(.95, .25 + .7 * j / 12)) ** .6 * dai / 900
                for ben2 in (-1, 1):
                    q = a[j] + ben2 * 1.1
                    e = p[j]
                    f = (e[0] + math.cos(q) * m, e[1] + math.sin(q) * m)
                    if t.lot([e, f], 8):
                        t.d.line([e, f], m4(c, (1.12 if ben2 * ben > 0 else .9) * g.uniform(.93, 1.07)), 13)


def hoa_phuong(t, x, y, r, c=None):
    a0, det, ng = g.uniform(0, 6.28), g.uniform(.6, 1), g.uniform(0, PI)
    c = pha("#d8341a", "#f2602c") if c is None else c

    def dat(u, v):
        u2, v2 = u * math.cos(ng) + v * math.sin(ng), (-u * math.sin(ng) + v * math.cos(ng)) * det
        return x + u2 * math.cos(ng) - v2 * math.sin(ng), y + u2 * math.sin(ng) + v2 * math.cos(ng)
    if not t.lot([(x - r * 1.15, y - r * 1.15), (x + r * 1.15, y + r * 1.15)]):
        return
    for to, s in ((1.08, .5), (1, 1)):
        for i in range(5):
            a, v = a0 + i * 1.2566, []
            cc = pha("#fbd09a", "#f79a4a") if i == 0 and s == 1 and a0 < 3 else c * (.86 + .09 * (i % 3))
            for w in np.linspace(0, 6.28, 17):  # cánh hình thìa: gốc hẹp, đầu tròn rộng
                px, py = r * to * (.60 + .42 * math.cos(w)), r * to * .34 * math.sin(w)
                py *= .55 + .55 * px / r
                v.append(dat(px * math.cos(a) - py * math.sin(a), px * math.sin(a) + py * math.cos(a)))
            t.d.polygon(v, m4(cc, s))
            if s == 1:
                t.d.line([dat(r * .15 * math.cos(a), r * .15 * math.sin(a)), dat(r * .85 * math.cos(a), r * .85 * math.sin(a))], m4(cc, .8), 2)
    for i in range(6):
        a = a0 + .5 + i * .35
        t.d.line([(x, y), dat(math.cos(a) * r * .7, math.sin(a) * r * .7)], m4("#8c1a14"), 3)


def phuong_la():
    """Đầu cành mang năm bảy tàu lá kép, tách nhau bằng khe hở."""
    t = To()
    P, A = duong(H / 2, H - 8, LEN, H * .55, 10, .1, .03)
    t.canh(P, 12, "#7d7a45")
    for i, b, L, s in ((2, -1.15, .50, .8), (3, 1.15, .50, .84), (6, -.85, .50, .95), (7, .8, .50, .98), (10, -.35, .42, 1.05), (10, .32, .43, 1.1)):
        la_phuong(t, *P[i], A[i] + b, H * L, pha("#527f2d", "#698f37") * s, 11, b * .35, .30)
    return t


def phuong_hoa():
    t = To()
    for b in (-1.0, 1.0, -.45, .5):
        la_phuong(t, H / 2, H - 10, LEN + b, H * .62, mau("#567f2e") * g.uniform(.75, 1), 11, b * .3)
    P, A = duong(H / 2, H - 10, LEN, H * .72, 10, 0, .02)
    t.canh(P, 13, "#6d6238")
    tam = [(x, y) for i in range(400) for x, y in [(H / 2 + g.normal(0, .19) * H, H * .43 + g.normal(0, .17) * H)] if (x - H / 2) ** 2 / .175 + (y - H * .43) ** 2 / .15 < H * H]
    tam = sorted(tam[:70], key=lambda q: -math.hypot(q[0] - H / 2, q[1] - H * .4) + g.normal(0, 120))
    for i, (x, y) in enumerate(tam):
        hoa_phuong(t, x, y, g.uniform(62, 84), pha("#d0301a", "#f56a34") * (.72 + .34 * i / 70))
    for i in range(12):  # nụ
        x, y = H / 2 + g.normal(0, .2) * H, H * .3 + g.normal(0, .12) * H
        t.d.ellipse([x - 12, y - 17, x + 12, y + 17], m4(pha("#c8402a", "#9aa040")))
    return t


# ===== CÀNH LÁ BẢN RỘNG =====
def canh_la(c1, c2, dai, rong, tang=3, so=9, xoe=.95, phu=5, non=None, vo="#7a6a4a", tu=.85, nhon=.0, mu=.75, cum=False, cong=.25, den=.8):
    """Cành có lá mọc cách (hoặc cụm ở đầu cành), ba lớp trước sau."""
    t = To()
    for lop in range(tang):
        s = np.linspace(.6, 1.05, tang)[lop]
        P, A = duong(H / 2, H - 8, LEN + (lop - (tang - 1) / 2) * .10, H * (.62 if cum else .74), 14, 0, .03)
        nh = [(P, A)]
        for i in (3, 5, 7, 9, 11):
            ben = 1 if (i // 2 + lop) % 2 else -1
            nh.append(duong(*P[i], A[i] + ben * g.uniform(.6, 1.0), H * .34 * (1.1 - i / 22), 7, -ben * .4, .04))
        for j, (p, a) in enumerate(nh):
            t.canh(p, 13 if j == 0 else 8, vo)
        ds = []
        for j, (p, a) in enumerate(nh):
            m = len(p) - 1
            if not cum:
                for i in range(2, m, 2 if j == 0 else 1):
                    ds.append((p[i], a[i] + (1 if i // (2 if j == 0 else 1) % 2 else -1) * xoe * g.uniform(.75, 1.15), 1.0))
            for q in range(so if cum else 3):
                e = (q - ((so if cum else 3) - 1) / 2) / max(1, (so if cum else 3) / 2)
                ds.append((p[m], a[m] + e * (1.7 if cum else .6) + g.normal(0, .1), 1.05 - .25 * abs(e)))
        g.shuffle(ds)
        ds.sort(key=lambda q: -q[0][1] + g.normal(0, 60), reverse=True)
        for (x, y), a, k in ds:
            c = pha(c1, c2)
            if non and g.random() < non[1]:
                c = pha(non[0], c2, .25)
            t.la(x, y, a, dai * k * g.uniform(.8, 1.12), rong * k * g.uniform(.85, 1.1), c * s * g.uniform(.88, 1.1), tu, g.normal(0, cong), mu, 1.4, phu, nhon=nhon)
    return t


# ===== BẰNG LĂNG =====
def hoa_bl(t, x, y, r, s=1.0):
    if not t.lot([(x - r * 1.1, y - r * 1.1), (x + r * 1.1, y + r * 1.1)]):
        return
    a0, det = g.uniform(0, 6.28), g.uniform(.7, 1)
    c = pha("#a24fc4", "#d08be0") * s
    for to, k in ((1.1, .5), (1, 1)):
        for i in range(6):
            a = a0 + i * 1.047
            v = []
            for w in np.linspace(0, 6.28, 19):  # cánh nhăn mép lượn
                q = 1 + .10 * math.sin(w * 6 + i)
                px, py = r * to * (.58 + .42 * math.cos(w) * q), r * to * .36 * math.sin(w) * q
                v.append((x + px * math.cos(a) - py * math.sin(a), y + (px * math.sin(a) + py * math.cos(a)) * det))
            t.d.polygon(v, m4(c, k * (.86 + .1 * (i % 3))))
    for i in range(9):
        a = i * .7
        u, w = x + math.cos(a) * r * .2, y + math.sin(a) * r * .2 * det
        t.d.ellipse([u - 4, w - 4, u + 4, w + 4], m4("#f0cf62"))


def bang_lang():
    """Chuỳ hoa dựng đứng trên vài lá."""
    t = To()
    for i in range(9):
        a = LEN + (i - 4) * .36 + g.normal(0, .06)
        t.la(H / 2 + (i - 4) * 9, H * .93 - abs(i - 4) * 4, a, g.uniform(300, 390), 78, pha("#4c7430", "#7a9a40") * (.7 + .3 * (i % 2)), .85, g.normal(0, .25), .8, 1.4, 6)
    for b, L in ((0, .80), (-.42, .62), (.42, .62), (-.8, .42), (.8, .42)):
        P, A = duong(H / 2, H * .93, LEN + b, H * L, 12, -b * .5, .03)
        t.canh(P, 10, "#7d8a48")
        ds = []
        for i in range(3, 13):
            for q in range(4):
                R = H * .115 * (1.25 - i / 13)
                ds.append((P[i][0] + g.normal(0, R), P[i][1] + g.normal(0, R * .6), 56 - i * 1.6))
        for j, (x, y, r) in enumerate(ds):
            hoa_bl(t, x, y, r * g.uniform(.85, 1.15), .72 + .36 * j / len(ds))
        for q in range(7):  # nụ tròn ở ngọn
            x, y = P[-1][0] + g.normal(0, 22), P[-1][1] + g.normal(0, 30) + 10
            if t.lot([(x, y)], 18):
                t.d.ellipse([x - 12, y - 12, x + 12, y + 12], m4(pha("#8a9a58", "#b07ab8")))
    return t


# ===== HOA GẠO =====
def hoa_gao():
    t = To()
    P, A = duong(H / 2, H - 8, LEN, H * .82, 14, .15, .05)
    nh = [(P, A)] + [duong(*P[i], A[i] + b * g.uniform(.6, .95), H * (.42 - i * .018), 7, -b * .5, .05) for i, b in ((3, 1), (5, -1), (8, 1), (10, -1))]
    for j, (p, a) in enumerate(nh):
        t.canh(p, 24 if j == 0 else 15, "#8f8272", .45)
    cho = []
    for j, (p, a) in enumerate(nh):
        for i in range(2 if j else 5, len(p), 2):
            cho.append((*p[i], a[i] + (1 if i // 2 % 2 else -1) * g.uniform(.3, 1.1)))
    for i, (x, y, a) in enumerate(cho):
        r = g.uniform(78, 104)
        x, y = x + math.cos(a) * 34, y + math.sin(a) * 34
        if not t.lot([(x - r, y - r), (x + r, y + r)], 2):
            continue
        if i % 5 == 4:
            t.la(x, y, a, 70, 24, mau("#7a3a24"), .7)
            continue
        c = pha("#cf2f1c", "#ee5a34")
        for to in (0, 1):  # năm cánh dày cong ngửa như chén
            for q in range(5):
                b = a + (q - 2) * (.62 if to == 0 else .52) + .1 * to
                t.la(x, y, b, r * (1.12 - .1 * to), r * .33, c * ((.72 if to == 0 else 1.0) + .05 * (q % 2)), .62, g.normal(0, .15), .7, .85)
        for q in range(9):
            b = a + g.normal(0, .3)
            t.d.line([(x, y), (x + math.cos(b) * r * .62, y + math.sin(b) * r * .62)], m4("#f3b27a"), 4)
        t.la(x - math.cos(a) * 30, y - math.sin(a) * 30, a, 52, 26, mau("#5a4a2a"), .6, gan=0)
    return t


# ===== TRẦU =====
def trau():
    t = To()

    def tim(x, y, a, r, c):  # lá hình tim, mũi nhọn, gân toả từ cuống
        w = np.linspace(-PI, PI, 41)
        R = r * (.62 + .30 * np.cos(w) ** 2 * (np.cos(w) > 0) + .55 * np.exp(-(w / .20) ** 2) * .55 - .42 * np.exp(-((abs(w) - PI) / .38) ** 2))
        v = [(x + math.cos(a) * r * .25 + math.cos(a + b) * q, y + math.sin(a) * r * .25 + math.sin(a + b) * q) for b, q in zip(w, R)]
        if not t.lot(v):
            return
        t.d.polygon([(p + 5, q + 8) for p, q in v], m4(c, .5))
        t.d.polygon(v[20:] + [v[0]], m4(c, 1.08))
        t.d.polygon(v[:21], m4(c, .86))
        for b in (-.9, -.45, 0, .45, .9):
            d = r * (1.02 if b == 0 else .72)
            t.d.line([(x, y), (x + math.cos(a + b * .6) * d, y + math.sin(a + b * .6) * d)], m4(c, 1.35), 5 if b == 0 else 3)
    for lop, s in enumerate((.6, .82, 1.05)):
        for x0 in (.36, .5, .64):
            P, A = duong(H * x0, H - 10, LEN + g.normal(0, .06), H * .9, 11, 0, .12)
            if lop == 0:
                t.canh(P, 9, "#6f7f3a")
            for i, (x, y) in enumerate(P[:-1]):
                ben = 1 if (i + lop) % 2 else -1
                tim(x + ben * 34 + g.normal(0, 16), y + g.normal(0, 14), PI / 2 - ben * g.uniform(.15, .75), g.uniform(74, 100), pha("#46762c", "#86ab42") * s * g.uniform(.9, 1.1))
    return t


# ===== THỐT NỐT =====
def thot_not():
    """Lá quạt tròn, gân xếp nếp, đầu xẻ thuỳ. Cuống cắm ở tâm ô."""
    t, n = To(), 46
    c0 = H / 2
    for i in np.argsort(np.abs(np.linspace(-1, 1, n)))[::-1]:
        e = -1 + 2 * i / (n - 1)
        a = LEN + e * 2.62
        R = H * .485 * (1 - .10 * abs(e) ** 2) * g.uniform(.93, 1.0)
        ho, w = .60 + g.uniform(-.04, .05), 2.62 * 2 / (n - 1) * .56
        c = pha("#5f8238", "#8ba44e") * g.uniform(.88, 1.08)
        mep = lambda b, r: (c0 + math.cos(b) * r, c0 + math.sin(b) * r)
        q = R * ho
        tip = mep(a + g.normal(0, .02), R)
        t.d.polygon([(c0, c0), mep(a - w, q), tip, mep(a, q * .5)], m4(c, .74))
        t.d.polygon([(c0, c0), mep(a, q * .5), tip, mep(a + w, q)], m4(c, 1.1))
        t.d.line([(c0, c0), mep(a, R * .9)], m4(c, 1.3), 4)
        if g.random() < .3:
            t.d.line([mep(a, R * .93), tip], m4("#b09a58"), 6)
    t.d.ellipse([c0 - 26, c0 - 26, c0 + 26, c0 + 26], m4("#8a9a4a"))
    return t


# ===== CHUỐI =====
def chuoi(rach, kho=False):
    """Tàu lá chuối nằm ngang, cuống ở mép trái. rach: số vết rách mỗi bên."""
    W, D = 2 * H, H // 2
    t = To(W, D)
    c1, c2 = ("#8f7443", "#b8995c") if kho else ("#5f8f34", "#8fb548")
    ben_ = lambda v: D * .455 * min(1, (v / .10) ** .55) * min(1, max(0, (1 - v) / .16)) ** .5
    for ben in (-1, 1):
        ho = sorted(g.uniform(.10, .96, rach))
        vet = [0, *ho, 1]
        for a, b in zip(vet, vet[1:]):  # từng mảnh giữa hai vết rách, đầu mảnh lệch nhau
            lui, s, co = g.uniform(.82, 1) if rach else 1, g.uniform(.88, 1.1), g.uniform(-.006, .012) if rach else 0
            v = np.linspace(a, b, max(3, int((b - a) * 60)))
            tren = []
            for i, q in enumerate(v):
                e = (q - a) / max(1e-6, b - a)
                r = ben_(q) * lui * (1 - .10 * rach / 12 * (abs(e * 2 - 1)) ** 3)
                nghieng = .030 * r / (D * .455)  # phiến chếch về ngọn
                tren.append((8 + (W - 18) * min(.999, q + nghieng + co * (1 if e > .5 else -1) * 0), D / 2 + ben * r))
            duoi = [(8 + (W - 18) * q, D / 2) for q in (a + .002, b - .002)]
            khe = 6 if rach else 0
            if khe and len(tren) > 2:
                tren[0] = (tren[0][0] + khe * 2.2, tren[0][1])
                tren[-1] = (tren[-1][0] - khe * 2.2, tren[-1][1])
            c = pha(c1, c2, g.uniform(.25, .7))
            t.d.polygon(duoi[:1] + tren + duoi[1:], m4(c, s * (1.08 if ben < 0 else .84)))
            for q in np.arange(a, b, .0085):  # gân song song
                r = ben_(q) * lui * .93
                x = 8 + (W - 18) * q
                t.d.line([(x, D / 2), (x + (W - 18) * .030 * r / (D * .455), D / 2 + ben * r)], m4(c, s * (1.08 if ben < 0 else .84) * g.choice((.88, 1.12))), 3)
            if rach and not kho and g.random() < .5:  # mép héo
                t.d.line(tren, m4("#a58a4a"), 5)
    x = np.linspace(4, W - 14, 30)
    for i in range(29):
        r = 21 * (1 - .8 * i / 29)
        t.d.line([(x[i], D / 2), (x[i + 1], D / 2)], m4("#a08850" if kho else "#b9c878"), int(r))
        t.d.line([(x[i], D / 2 + r * .35), (x[i + 1], D / 2 + r * .35)], m4("#7a6438" if kho else "#7f9a4a"), max(2, int(r * .3)))
    return t


def loang(x, r):
    return np.asarray(Image.fromarray((np.clip(x, 0, 1) * 255).astype("u1")).filter(ImageFilter.GaussianBlur(r))) / 255


def xong_o(t, ten):
    """Thu nhỏ, rồi lan màu lá ra vùng trong suốt để mép không viền."""
    im = t.im
    q = np.asarray(im).astype("f4") / 255
    q[..., :3] *= q[..., 3:]  # nhân trước độ đục để thu nhỏ không lẫn màu đen
    kenh = [np.asarray(Image.fromarray(q[..., i]).resize((t.w * O // H, t.h * O // H), Image.BOX)) for i in range(4)]
    al = kenh[3]
    c = np.stack(kenh[:3], -1)
    tb = c.sum((0, 1)) / al.sum()
    print("%-10s phủ %.2f  màu trung bình #%02x%02x%02x" % (ten, (al > .5).mean(), *[int(v * 255) for v in tb]))
    mau_ = np.clip(c / np.maximum(al, .02)[..., None], 0, 1)
    ra = np.broadcast_to(tb, c.shape).copy()
    for r in (12, 3):  # xa thì màu loang rộng, sát mép thì đúng màu mép
        w = loang(al, r)[..., None]
        ra = np.where(w > .03, loang(c, r) / np.maximum(w, .03), ra)
    ra = np.where(al[..., None] > .5, mau_, ra)
    al = np.clip((al - .5) * 1.2 + .52, 0, 1)  # lá mảnh nở thêm chút để nhìn xa không rụng
    return np.dstack([np.round(np.clip(ra, 0, 1) * 63) / 63, np.round(al * 15) / 15])  # bớt bậc màu cho file nhẹ


if __name__ == "__main__":
    ds = [("tre", tre(False)), ("tre ru", tre(True))]
    g = np.random.default_rng(32)
    ds += [
        ("phuong la", phuong_la()), ("phuong hoa", phuong_hoa()),
        ("da", canh_la("#3f6a2a", "#6f9438", 240, 62, 2, so=3, phu=6, nhon=.12, mu=.7)),
        ("xoai", canh_la("#3f6b2c", "#6c9040", 330, 38, 2, so=9, cum=True, phu=8, non=("#a8683c", .05), tu=.8, cong=.35)),
        ("bang lang", bang_lang()),
        ("la bl", canh_la("#4f7a30", "#86a544", 250, 55, 2, so=3, phu=7, non=("#b0643a", .06), nhon=.1)),
        ("hoa gao", hoa_gao()), ("trau", trau()),
        ("duoc", canh_la("#476f2c", "#84a244", 215, 50, 2, so=8, cum=True, phu=0, non=("#b9b24c", .08), tu=.9, mu=.65, cong=.1, vo="#8a6a4a")),
        ("thot not", thot_not()),
    ]
    B = np.zeros((4 * O, 4 * O, 4))
    for i, (ten, t) in enumerate(ds):
        B[i // 4 * O:(i // 4 + 1) * O, i % 4 * O:(i % 4 + 1) * O] = xong_o(t, ten)
    for i, (r, kho) in enumerate(((0, False), (7, False), (16, False), (13, True))):
        y, x = 3 * O + i % 2 * O // 2, i // 2 * 2 * O
        if x == 0 or i % 2 == 0:
            B[y:y + O // 2, x:x + 2 * O] = xong_o(chuoi(r, kho), "chuoi")
        else:
            B[y:y + O // 2, x:x + 2 * O] = xong_o(chuoi(r, kho), "chuoi kho")
    im = Image.fromarray((np.clip(B, 0, 1) * 255).astype("u1"))
    im.save(RA, optimize=True)
    print(RA.stat().st_size // 1024, "KB")
    nen = Image.new("RGBA", im.size, (170, 195, 210, 255))
    C = np.asarray(im).copy()
    C[..., 3] = np.where(C[..., 3] > 127, 255, 0)
    im = Image.fromarray(C)
    nen.alpha_composite(im)
    import sys
    if len(sys.argv) > 1:
        nen.convert("RGB").save(sys.argv[1])
