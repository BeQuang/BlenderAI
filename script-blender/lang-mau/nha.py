"""Nhà cửa của Làng mẫu: nhà ở, nhà phố có cửa hàng, trường, chợ, trạm xá, đình. Thiết kế gốc theo kiến trúc làng quê miền Bắc và miền Trung."""
import numpy as np

from khoi import Khoi, dv, mau, rng

GO, GO_DO, GO_XANH = "#7a5232", "#8a3a22", "#3f6d5c"
SAT, INOX, VOI_VANG, VOI_KEM, XANH_LO = "#5c6468", "#c9ced1", "#e3b764", "#efe3c6", "#9cc3bd"


# ---------- cửa ----------
def cua(k, kieu, w, h, day):
    """Cửa đặt trong lỗ tường, gốc ở giữa mép dưới, nhìn ra +z."""
    z = 0.0
    ten, _, tham = kieu.partition(":")
    if ten == "trong":
        return
    if ten in ("go", "chop", "kinh", "song"):  # cửa sổ
        c = tham or (GO_XANH if ten == "chop" else GO if ten == "go" else "#e9ebea")
        ch = "kim-loai" if ten == "kinh" else "go"
        for x in (-w / 2 + .03, w / 2 - .03):
            k.hop(ch, x, 0, z, .06, h, .1, c)
        for y in (0, h - .06):
            k.hop(ch, 0, y, z, w, .06, .1, c)
        k.hop("be-tong", 0, -.07, day / 2 + .03, w + .16, .07, .14)
        if ten == "kinh":
            k.hop("kim-loai", 0, 0, z, .05, h, .08, c)
            k.tam("kinh", (-w / 2, 0, z), (w / 2, 0, z), (w / 2, h, z), (-w / 2, h, z), "#1d2a2e", True)
        else:
            k.tam("nhua", (-w / 2, 0, -.08), (w / 2, 0, -.08), (w / 2, h, -.08), (-w / 2, h, -.08), "#15120f")
        if ten in ("song", "kinh"):  # song sắt
            for x in np.arange(-w / 2 + .14, w / 2 - .06, .13):
                k.ong("kim-loai", (x, 0, day / 2 - .02), (x, h, day / 2 - .02), .009, n=4, c="#d7d2c4" if ten == "kinh" else GO, nap=False)
            k.hop("kim-loai", 0, h * .5, day / 2 - .02, w, .02, .02, "#d7d2c4")
        if ten in ("go", "chop"):  # hai cánh mở ra ngoài
            for s in (-1, 1):
                with k.tai(s * w / 2, 0, day / 2, ry=s * float(rng.uniform(100, 155))):
                    b = w / 2
                    k.hop("go", -s * b / 2, .02, 0, b, h - .04, .035, c)
                    for y in ((.1, h * .55) if ten == "go" else ()):
                        k.hop("go", -s * b / 2, y, .02, b * .72, h * .34, .02, mau(c) * .85)
                    if ten == "chop":
                        for y in np.arange(.1, h - .12, .07):
                            with k.tai(-s * b / 2, y, .022, rx=-28):
                                k.hop("go", 0, 0, 0, b * .78, .055, .012, mau(c) * 1.05, bo="-x+x-z")  # lưng và hai đầu nan áp vào cánh, không ai thấy
    elif ten == "cuago":  # cửa đi hai cánh gỗ, mở hé
        c = tham or GO
        for x in (-w / 2 + .04, w / 2 - .04):
            k.hop("go", x, 0, 0, .08, h, day + .04, c)
        k.hop("go", 0, h - .08, 0, w, .08, day + .04, c)
        for s in (-1, 1):
            b = w / 2 - .08
            with k.tai(s * (w / 2 - .08), 0, -day / 2, ry=-s * 88):
                k.hop("go", -s * b / 2, .02, 0, b, h - .12, .045, c)
                for y, cao in ((.14, h * .28), (h * .42, h * .42)):
                    for zz in (.024, -.024):
                        k.hop("go", -s * b / 2, y, zz, b * .7, cao, .02, mau(c) * .82, vat=.006)
    elif ten == "buc":  # cửa bức bàn: nhiều cánh gỗ, đóng, phía trên con tiện
        c, n = tham or GO, max(2, round(w / .55))
        for i in range(n):
            x, b = -w / 2 + (i + .5) * w / n, w / n
            k.hop("go", x, 0, 0, b - .02, h * .62, .05, c)
            k.hop("go", x, .12, .03, b * .66, h * .2, .02, mau(c) * .8)
            k.hop("go", x, h * .37, .03, b * .66, h * .2, .02, mau(c) * .8)
            k.hop("go", x, h - .07, 0, b - .02, .07, .05, c)
            for u in np.linspace(-b * .34, b * .34, 4):
                k.ong("go", (x + u, h * .62, 0), (x + u, h - .07, 0), .016, n=5, c=mau(c) * .9, nap=False)
        k.tam("nhua", (-w / 2, h * .6, -.06), (w / 2, h * .6, -.06), (w / 2, h, -.06), (-w / 2, h, -.06), "#120d09")
    elif ten == "cuon":  # cửa cuốn đã kéo lên: hộp cuốn và ray
        k.hop("kim-loai", 0, h - .34, 0, w, .34, .3, tham or "#8fa3a6")
        for x in (-w / 2 + .03, w / 2 - .03):
            k.hop("kim-loai", x, 0, 0, .06, h - .3, .08, "#9aa3a3")
    elif ten == "cuondong":
        c = tham or "#8fa3a6"
        for i in range(int(h / .11)):
            k.hop("kim-loai", 0, i * .11, 0, w, .1, .05 if i % 2 else .035, c, bo="+y-y")


def mat(k, chat, a, b, cao, lo=(), day=.2, y=0, **t):
    """Bức tường có cửa: lo = [(từ, tới, chân, đỉnh, kiểu cửa)]."""
    k.tuong(chat, a, b, cao, day, y, lo, **t)
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = dv(b - a)
    for u0, u1, v0, v1, kieu in lo:
        p = a + d * (u0 + u1) / 2
        with k.tai(p[0], y + v0, p[1], ry=float(np.degrees(np.arctan2(-d[1], d[0])))):
            cua(k, kieu, u1 - u0, v1 - v0, day)


def bon_tuong(k, chat, w, d, cao, truoc=(), sau=(), trai=(), phai=(), **t):
    a, b = w / 2 - .1, d / 2 - .1
    mat(k, chat, (-a, b), (a, b), cao, truoc, **t)
    mat(k, chat, (a, b), (a, -b), cao, phai, **t)
    mat(k, chat, (a, -b), (-a, -b), cao, sau, **t)
    mat(k, chat, (-a, -b), (-a, b), cao, trai, **t)


# ---------- mái ----------
def doc_mai(k, chat, P, L, cao_doc, nu=1, c="#ffffff"):
    """Một dốc mái. P(s, t): điểm trên mặt mái, s dọc diềm 0..1, t từ diềm 0 lên nóc 1. L: dài diềm, cao_doc: dài dốc (m)."""
    buoc = 1.7 / 6 if chat == "ngoi" else .4 if chat == "tranh" else cao_doc
    n = max(1, round(cao_doc / buoc))
    nang = {"ngoi": .035, "tranh": .07}.get(chat, 0)
    S = {"ngoi": 1.7, "tranh": 2, "ton": 2.4}.get(chat, 2)
    ss = np.linspace(0, 1, nu + 1)
    tam = np.asarray(P(.5, .5))
    ph = dv(np.cross(np.asarray(P(.6, .5)) - tam, np.asarray(P(.5, .6)) - tam))
    if ph[1] < 0:
        ph = -ph
    V, F, U, C = [], [], [], []
    for i in range(n):
        sac = mau(c) * rng.uniform(.88, 1.06)
        for j in range(nu):
            q = [P(ss[j], i / n) + ph * nang, P(ss[j + 1], i / n) + ph * nang, P(ss[j + 1], (i + 1) / n), P(ss[j], (i + 1) / n)]
            o = len(V)
            V += q
            v0 = i / 6 if chat == "ngoi" else i * .2 if chat == "tranh" else 0
            v1 = v0 + (1 / 6 if chat == "ngoi" else .2 if chat == "tranh" else cao_doc / S)
            rongv = [np.dot(p - P(0, 0), dv(P(1, 0) - P(0, 0))) / S for p in q]
            U += [(rongv[0], v0), (rongv[1], v0), (rongv[2], v1), (rongv[3], v1)]
            C += [sac] * 4
            F.append([o, o + 1, o + 2, o + 3])
            if nang:  # mép dưới từng lớp
                o = len(V)
                V += [P(ss[j], i / n) - ph * .02, P(ss[j + 1], i / n) - ph * .02, q[1], q[0]]
                U += [(rongv[0], v0), (rongv[1], v0), (rongv[1], v0 + .03), (rongv[0], v0 + .03)]
                C += [sac * .6] * 4
                F.append([o, o + 1, o + 2, o + 3])
    # kiểm tra chiều mặt
    a = np.cross(V[1] - V[0], V[2] - V[0])
    if a @ ph < 0:
        F = [f[::-1] for f in F]
    k.luoi(chat, V, F, np.array(C), uv=U)
    # trần dưới mái
    m = 6 if nu > 1 else 1  # mái võng thì trần võng theo, trần phẳng sẽ trồi lên trên ngói
    D = [np.asarray(P(u, t)) - ph * .05 for t in np.linspace(0, 1, m + 1) for u in ss]
    G = [[a, a + 1, a + nu + 2, a + nu + 1] for i in range(m) for j in range(nu) for a in [i * (nu + 1) + j]]
    if np.cross(D[1] - D[0], D[nu + 2] - D[0]) @ ph > 0:
        G = [g[::-1] for g in G]
    k.luoi("go" if chat != "ton" else "kim-loai", D, G, "#5d4630" if chat != "ton" else "#8c9192")


def mai_hai_doc(k, w, d, y, len_, chat="ngoi", dua=.5, hoi=.35, c="#ffffff", tuong="voi", ct="#ffffff", lech=0.0):
    """Mái hai dốc, nóc chạy theo x. y: cao đầu tường, len_: nóc cao hơn đầu tường bao nhiêu."""
    a, b = w / 2 + hoi, d / 2 + dua
    dy = len_ * dua / (d / 2)
    for s in (1, -1):
        A, B, C, D = [np.array(p, float) for p in ((-a, y - dy, s * b), (a, y - dy, s * b), (a, y + len_, 0), (-a, y + len_, 0))]
        doc_mai(k, chat, lambda u, t: (A * (1 - u) + B * u) * (1 - t) + (D * (1 - u) + C * u) * t, 2 * a, float(np.hypot(len_ + dy, b)), c=c)
        k.hop("go", 0, y - dy - .13, s * (b - .03), 2 * a, .12, .03, "#5a4029") if chat != "ton" else k.hop("kim-loai", 0, y - dy - .1, s * (b + .04), 2 * a, .1, .1, "#a9adad")
    if chat == "ngoi":
        k.hop("voi", 0, y + len_ - .04, 0, 2 * a + .04, .17, .2, "#c9bda4", vat=.04)
        for s in (-1, 1):
            k.hop("voi", s * a, y + len_ - .04, 0, .22, .34, .26, "#c9bda4", vat=.04)
    elif chat == "ton":
        k.hop("kim-loai", 0, y + len_, 0, 2 * a, .03, .36, "#b0b4b2")
    else:
        k.duong("tranh", [(-a - .05, y + len_, 0), (a + .05, y + len_, 0)], [.16, .16], c="#c9b48a")
    if tuong:
        for s in (-1, 1):
            x = s * (w / 2 - .1)
            for e in (.1, -.1):
                P = [(x + e, y, d / 2), (x + e, y, -d / 2), (x + e, y + len_ - .03, 0)]
                k.luoi(tuong, P, [[0, 1, 2] if e > 0 else [2, 1, 0]], ct)


def mai_cong(k, w, d, y, len_, dua=1.0, vut=.55, c="#ffffff", noc=.42):
    """Mái đình bốn dốc, góc đao cong vút."""
    a, b, r = w / 2 + dua, d / 2 + dua, w / 2 * noc

    def diem(goc0, goc1, n0, n1):
        def P(u, t):
            e = goc0 * (1 - u) + goc1 * u
            e = e + [0, vut * abs(2 * u - 1) ** 4, 0]
            q = n0 * (1 - u) + n1 * u
            p = e * (1 - t) + q * t
            return p - np.array([0, .32 * len_ * np.sin(np.pi * t) * .5, 0])
        return P
    g = [np.array(p, float) for p in ((-a, y, b), (a, y, b), (a, y, -b), (-a, y, -b))]
    n = [np.array(p, float) for p in ((-r, y + len_, 0), (r, y + len_, 0))]
    for q, L, s in ((diem(g[0], g[1], n[0], n[1]), 2 * a, b), (diem(g[2], g[3], n[1], n[0]), 2 * a, b), (diem(g[1], g[2], n[1], n[1]), 2 * b, a - r), (diem(g[3], g[0], n[0], n[0]), 2 * b, a - r)):
        doc_mai(k, "ngoi", q, L, float(np.hypot(s, len_)), nu=10, c=c)
        for u in (0,):
            k.duong("voi", [q(u, t) + [0, .06, 0] for t in np.linspace(0, 1, 9)], [.09] * 9, n=6, c="#cdbf9f")
        e = q(0, 0)
        o = dv(np.array([e[0], 0, e[2]]))
        k.duong("voi", [e + [0, .05, 0], e + o * .22 + [0, .16, 0], e + o * .32 + [0, .42, 0]], [.08, .055, .02], n=6, c="#cdbf9f")
    k.hop("voi", 0, y + len_ - .1, 0, 2 * r + .3, .36, .24, "#cdbf9f", vat=.05)
    for s in (-1, 1):
        k.duong("voi", [(s * (r + .1), y + len_ + .1, 0), (s * (r + .3), y + len_ + .4, 0), (s * (r + .12), y + len_ + .66, 0), (s * (r - .1), y + len_ + .55, 0)], [.13, .1, .07, .03], n=7, c="#cdbf9f")
    k.cau("voi", 0, y + len_ + .45, 0, .2, c="#d8b45e")


# ---------- chi tiết dùng chung ----------
def lan_can(k, a, b, y, cao=.95, kieu="sat", c="#e8e4d8"):
    a, b = np.asarray(a, float), np.asarray(b, float)
    L = np.linalg.norm(b - a)
    p = lambda u, v: (*(a + (b - a) * u)[:1], y + v, (a + (b - a) * u)[1])
    if kieu == "sat":
        for v in (.08, cao):
            k.ong("kim-loai", p(0, v), p(1, v), .022, n=5, c=c)
        for u in np.linspace(0, 1, int(L / .13) + 1):
            k.ong("kim-loai", p(u, .08), p(u, cao), .009, n=4, c=c, nap=False)
    else:  # con tiện xi măng
        for v, r in ((0, .07), (cao - .05, .07)):
            k.ong("voi", p(0, v + .04), p(1, v + .04), r, n=4, c=c)
        for u in np.linspace(0, 1, int(L / .24) + 1):
            x, _, z = p(u, 0)
            k.tien("voi", [(.045, .06), (.075, .25), (.04, .45), (.07, .65), (.045, cao - .05)], 5, c, x, y, z)


def bac(k, x, z, w, n, cao=.15, sau=.3, chat="be-tong", c="#ffffff", ry=0):
    """Bậc thềm đi xuống về phía +z, bậc trên cùng cao n*cao."""
    with k.tai(x, 0, z, ry=ry):
        for i in range(n):
            k.hop(chat, 0, 0, (n - i - .5) * sau, w, cao * (i + 1), sau, c, bo="-y", toi=.25)
            k.nen(-w / 2, (n - i - 1) * sau, w / 2, (n - i) * sau, cao * (i + 1))


def bon_nuoc(k, x, y, z, ry=0):
    with k.tai(x, y, z, ry=ry):
        for u in (-.45, .45):
            k.hop("kim-loai", u, 0, 0, .06, .45, .8, "#7b8386")
        k.duong("thep", [(-.85, .92, 0), (-.8, .92, 0), (-.72, .92, 0), (.72, .92, 0), (.8, .92, 0), (.85, .92, 0)], [.2, .38, .48, .48, .38, .2], n=16, c="#dfe3e4")


def dieu_hoa(k, x, y, z, ry=0):
    with k.tai(x, y, z, ry=ry):
        k.hop("nhua", 0, 0, .16, .8, .56, .3, "#dcdbd2", vat=.03)
        k.ong("nhua", (-.12, .28, .3), (-.12, .28, .325), .2, n=14, c="#4a4e4f")


def chau(k, x, z, y=0, r=.2, cao=.35, c="#a65f3f"):
    k.tien("be-tong", [(r * .7, 0), (r, cao * .8), (r * 1.1, cao * .85), (r * 1.1, cao), (r * .9, cao), (r * .85, cao * .85), (0, cao * .85)], 10, c, x, y, z)
    for _ in range(9):
        s, n = rng.uniform(0, 6.28), rng.uniform(.8, 1.3)
        la_dai(k, (x, y + cao * .8, z), s, r * 2.2 * n, r * 2 * n, .05, "#58752f")


def la_dai(k, g, s, dai, cao, rong, c):
    """Một lá dài cong (chậu cảnh, lúa, chuối non)."""
    g, h, n = np.asarray(g, float), np.array([np.cos(s), 0, np.sin(s)]), np.array([-np.sin(s), 0, np.cos(s)])
    t = np.linspace(0, 1, 5)
    P = [g + h * dai * v + [0, cao * (1.7 * v - .9 * v * v), 0] + n * rong * np.sin(np.pi * (.12 + .88 * v)) * e for v in t for e in (-1, 1)]
    k.luoi("nhua", P, [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(4)] + [[2 * i + 2, 2 * i + 3, 2 * i + 1, 2 * i] for i in range(4)], c)


def bien(k, x, y, z, w, h, ry=0):
    """Bảng hiệu trống: vật liệu `bien`, trang map tự dán hình lên."""
    with k.tai(x, y, z, ry=ry):
        k.hop("kim-loai", 0, 0, -.05, w + .08, h + .08, .08, "#4b4f50")
        k.tam("bien", (-w / 2, .04, 0), (w / 2, .04, 0), (w / 2, h + .04, 0), (-w / 2, h + .04, 0), uv=[(0, 0), (1, 0), (1, 1), (0, 1)])


def ke_hang(k, x, z, w, ry, sac, tang=4):
    """Kệ hàng tạp hoá: chai lọ, hộp, gói đủ màu."""
    with k.tai(x, 0, z, ry=ry):
        k.hop("go", 0, 0, -.17, w, 2, .03, "#b8946a")
        for i in range(tang):
            y = .15 + i * .46
            k.hop("go", 0, y, 0, w, .03, .36, "#c9a577")
            u = -w / 2 + .08
            while u < w / 2 - .1:
                b, h, c = rng.uniform(.07, .16), rng.uniform(.14, .34), sac[rng.integers(len(sac))]
                if rng.random() < .45:
                    k.tien("nhua", [(b * .45, 0), (b * .45, h * .65), (b * .18, h * .85), (b * .18, h)], 7, c, u + b / 2, y + .03, .05)
                else:
                    k.hop("nhua", u + b / 2, y + .03, .04, b, h, .2, c, vat=.008)
                u += b + .015
        for u in (-w / 2, w / 2):
            k.hop("go", u, 0, 0, .03, 2, .36, "#b8946a")
        k.va_hop(0, 0, w, .4, 0, 2)


def ban_ghe(k, x, z, ry=0, c="#c8372d", cb="#c9ced1"):
    """Bàn inox và bốn ghế nhựa thấp kiểu quán vỉa hè."""
    with k.tai(x, 0, z, ry=ry):
        k.hop("thep", 0, .58, 0, .9, .03, .6, cb, vat=.01)
        for sx in (-1, 1):
            for sz in (-1, 1):
                k.ong("thep", (sx * .4, 0, sz * .25), (sx * .38, .58, sz * .24), .013, n=5, c=cb)
        k.tien("nhua", [(.035, 0), (.04, .1), (.02, .1)], 8, "#d9b04a", .25, .61, 0)
        k.ong("go", (.25, .62, 0), (.29, .84, .02), .012, n=4, c="#8a5a30")
        for u, v in ((-.25, .58), (.25, .58), (-.25, -.58), (.25, -.58)):
            ghe(k, u, v, c)
        k.va_hop(0, 0, .9, .6, 0, .6)


def ghe(k, x, z, c):
    k.hop("nhua", x, .4, z, .3, .03, .3, c, vat=.02)
    for sx in (-1, 1):
        for sz in (-1, 1):
            k.ong("nhua", (x + sx * .15, 0, z + sz * .15), (x + sx * .12, .41, z + sz * .12), .017, n=4, c=mau(c) * .9)


# ---------- nhà phố ----------
HANG = ["#d84f3a", "#f0c23b", "#3f8a5b", "#2f6fa8", "#f3efe4", "#8d4a9b", "#e58a2e", "#5fb7c9"]


def nha_pho(ten, w, d, tang, son, kieu, trong_=None, mai_="ban"):
    k = Khoi(ten)
    H, a, b = 3.5, w / 2, d / 2
    k.hop("gach-san", 0, 0, 0, w, .16, d, "#d8cfc2", bo="-y")
    k.nen(-a, -b, a, b, .16)
    bac(k, 0, b, w * .8, 1, .08, .35)
    phu = mau(son) * .9
    with k.tai(0, .16, 0):
        for i in range(tang):
            y = i * H
            cao = H
            if i == 0:
                truoc = [(.25, w - .45, 0, 2.85, "cuon")] if trong_ else [(.4, w * .52, .0, 2.5, "cuago"), (w * .62, w - .55, .9, 2.4, "kinh")]
            elif kieu == 0:
                truoc = [(w * .5 - .85, w * .5 + .65, .02, 2.4, "cuago:#6d4a2c"), ]
            elif kieu == 1:
                truoc = [(.45, w * .5 - .3, .9, 2.35, "chop"), (w * .5 + .1, w - .65, .9, 2.35, "chop")]
            else:
                truoc = [(.5, w - .7, .75, 2.5, "kinh")]
            z0 = 0
            mat(k, "voi", (-a + .1, b - .1), (a - .1, b - .1), cao, truoc, y=y, c=son, ban=.4 if i == 0 else .22)
            sau = [(w * .3, w * .3 + 1, .9, 2.1, "kinh")]
            mat(k, "voi", (a - .1, -b + .1), (-a + .1, -b + .1), cao, sau, y=y, c="#cfc9bb")
            for s, p, q in ((1, (a - .1, b - .1), (a - .1, -b + .1)), (-1, (-a + .1, -b + .1), (-a + .1, b - .1))):
                mat(k, "voi", p, q, cao, (), y=y, c="#b9b3a4", ban=.3)
            k.hop("be-tong", 0, y + H - .14, 0, w - .1, .14, d - .1, "#d8d4ca")
            # gờ chỉ và ban công
            k.hop("voi", 0, y + H - .2, b + .06, w + .04, .22, .16, phu, vat=.03)
            for s in (-1, 1):
                k.hop("voi", s * (a - .14), y, b + .02, .26, H - .2, .08, mau(son) * 1.08)
            if i > 0 and kieu != 2:
                k.hop("be-tong", 0, y - .02, b + .5, w, .14, 1.0, phu)
                lan_can(k, (-a + .06, b + .95), (a - .06, b + .95), y + .12, .9, "tien" if kieu == 1 else "sat", "#efe9da" if kieu == 1 else "#2f4b46")
                for s in (-1, 1):
                    lan_can(k, (s * (a - .06), b + .1), (s * (a - .06), b + .95), y + .12, .9, "sat", "#2f4b46" if kieu == 0 else "#efe9da")
                for x in (-a + .5, a - .5):
                    chau(k, x, b + .72, y + .12, .15, .26)
            if i > 0 and kieu == 2:
                if i > 1 or not trong_:
                    dieu_hoa(k, a - .7, y + .1, b)
                for x in np.arange(-a + .3, a - .2, .42):
                    k.hop("voi", x, y + 2.66, b + .06, .1, .5, .16, phu)
        y = tang * H
        if mai_ == "ban":  # sân thượng: tường chắn, mái tôn, bồn nước, dây phơi
            for p, q in (((-a + .1, b - .1), (a - .1, b - .1)), ((a - .1, b - .1), (a - .1, -b + .1)), ((a - .1, -b + .1), (-a + .1, -b + .1)), ((-a + .1, -b + .1), (-a + .1, b - .1))):
                k.tuong("voi", p, q, .9, .14, y, (), c=son, cham=False)
            for x in (-a + .3, a - .3):
                for z in (-b + .3, -b + 4.2):
                    k.hop("kim-loai", x, y, z, .08, 2.4 + (.4 if z < -b + 1 else 0), .08, "#8a9092")
            P0, P1, P2, P3 = [np.array(p) for p in ((-a, y + 2.4, -b + 4.6), (a, y + 2.4, -b + 4.6), (a, y + 2.85, -b), (-a, y + 2.85, -b))]
            doc_mai(k, "ton", lambda u, t: (P0 * (1 - u) + P1 * u) * (1 - t) + (P3 * (1 - u) + P2 * u) * t, w, 4.6, c="#8fb0b5")
            bon_nuoc(k, a - 1.2, y, 0, 90)
            for i_, x in enumerate(np.linspace(-a + .5, a - 2.2, 4)):
                k.tam("vai", (x, y + .75, 1.6), (x + .5, y + .75, 1.6), (x + .5, y + 1.6, 1.6), (x, y + 1.6, 1.6), HANG[i_ * 2 % 8], True)
            k.ong("kim-loai", (-a + .2, y + 1.6, 1.6), (a - 1.4, y + 1.6, 1.6), .008, n=4, c="#777777")
        else:
            mai_hai_doc(k, w, d, y, 1.7, "ngoi", .3, .1, ct="#d6d2c8", tuong="be-tong")
        if trong_:
            bien(k, 0, 2.98 if kieu == 2 else 3.36, b + (.16 if kieu == 2 else 1.1), min(w - .3, 4.4), min(w - .3, 4.4) / 4)
            # mái hiên bạt
            c = {"tap-hoa": "#2f7a56", "pho": "#b83a2a", "ca-phe": "#5b3d28", "vai": "#a23b62", "sua": "#2d5f93", "thuoc": "#2f8f7a", "toc": "#33508f"}[trong_]
            for s in range(int(w / .5)):
                x0, x1 = -a + .1 + s * (w - .2) / int(w / .5), -a + .1 + (s + 1) * (w - .2) / int(w / .5)
                k.tam("vai", (x0, 2.45, b + 1.5), (x1, 2.45, b + 1.5), (x1, 2.92, b + .08), (x0, 2.92, b + .08), c if s % 2 else "#e9e2d2", True)
                k.tam("vai", (x0, 2.25, b + 1.5), (x1, 2.25, b + 1.5), (x1, 2.45, b + 1.5), (x0, 2.45, b + 1.5), c if s % 2 else "#e9e2d2", True)
            for x in (-a + .15, a - .15):
                k.ong("kim-loai", (x, 2.45, b + 1.48), (x, 2.2, b + .05), .015, n=5, c="#8b8f8f")
            trong_nha(k, trong_, w, d)
        else:
            k.hop("go", 0, 0, -b + 1, 1.6, .75, .5, GO)
    return k


def trong_nha(k, loai, w, d):
    a, b = w / 2, d / 2
    k.hop("den", 0, 3.1, b - 2, 1.2, .05, .1, "#fff4d8")
    k.tuong("voi", (-a + .2, -.6), (a - .2, -.6), 3.3, .1, 0, (), c="#dfe5da")  # vách ngăn sau quầy
    if loai == "tap-hoa":
        for x, r in ((-a + .42, 90), (a - .42, -90)):
            ke_hang(k, x, b - 2.2, 3, r, HANG)
        ke_hang(k, 0, -.3, w - 1.4, 0, HANG)
        k.hop("go", .3, 0, b - 1.3, 1.5, .9, .5, "#b08a5c", vat=.01), k.va_hop(.3, b - 1.3, 1.5, .5, 0, 1)
        for i in range(5):
            k.tien("nhua", [(.07, 0), (.08, .2), (.05, .22), (.05, .25)], 8, HANG[i], -.2 + i * .22, .9, b - 1.3)
    elif loai in ("pho", "ca-phe"):
        c = "#c8372d" if loai == "pho" else "#7a4b2c"
        for x, z in ((-a / 2 + .05, b - 1.3), (a / 2, b - 2.6), (-a / 2 + .05, b - 3.6)):
            ban_ghe(k, x, z, float(rng.uniform(-6, 6)), c, INOX if loai == "pho" else "#8a5f3b")
        k.hop("thep" if loai == "pho" else "go", a - 1, 0, b - .75, 1.5, .85, .6, INOX if loai == "pho" else GO, vat=.02), k.va_hop(a - 1, b - .75, 1.5, .6, 0, 1)
        if loai == "pho":
            for u in (-.4, .3):
                k.tien("thep", [(.24, 0), (.25, .38), (.27, .4), (.05, .46), (0, .48)], 16, INOX, a - 1 + u, .85, b - .75)
        else:
            for i in range(4):
                k.tien("nhua", [(.05, 0), (.06, .16), (.045, .18), (.0, .19)], 8, "#3a2415", a - 1.5 + i * .3, .85, b - .75)
        ke_hang(k, 0, -.3, 2.4, 0, ["#5d3a22", "#d9c7a5", "#8d2f22", "#33573c"], 3)
    elif loai in ("vai", "toc"):
        for x in (-a + .5, a - .5):
            k.ong("thep", (x, 1.7, b - 3.4), (x, 1.7, b - .8), .015, n=6, c=INOX)
            for z in np.arange(b - 3.3, b - .9, .13):
                c = HANG[rng.integers(8)]
                k.hop("vai", x, .75, z, .42, .9, .05, c, vat=.012)
        k.hop("go", 0, 0, b - 3.4, 1.4, .85, .6, "#8c6239"), k.va_hop(0, b - 3.4, 1.4, .6, 0, 1)
        k.tam("thep", (-.5, .9, -.53), (.5, .9, -.53), (.5, 2.2, -.53), (-.5, 2.2, -.53), "#e8eef0")
    else:
        k.hop("kinh", 0, 0, b - 1.5, w - 1.4, 1, .5, "#9fc4c4", vat=.02), k.va_hop(0, b - 1.5, w - 1.4, .5, 0, 1)
        ke_hang(k, 0, -.3, w - 1, 0, ["#f4f4ee", "#74b9a6", "#d9e4e8", "#e2a13b", "#c84b4b"])


# ---------- nhà ở quê ----------
def nha_ba_gian():
    k = Khoi("nha-ba-gian-que")
    w, d, H = 11.4, 6.6, 2.9
    k.hop("gach", 0, 0, .7, w + .6, .45, d + 2, "#cfc4b8", bo="-y+y", toi=.35)
    k.hop("gach-san", 0, .43, .7, w + .6, .02, d + 2)
    k.nen(-w / 2 - .3, -d / 2 - .3, w / 2 + .3, d / 2 + 1.7, .45)
    bac(k, 0, d / 2 + 1.7, 3.2, 3, .15, .3, "gach", "#d8cdc0")
    with k.tai(0, .45, 0):
        bon_tuong(k, "voi", w, d, H, truoc=[(.5, 3.4, .75, 2.35, "song:#6d4527"), (3.9, 7.3, 0, 2.45, "trong"), (7.8, 10.7, .75, 2.35, "song:#6d4527")],
                  sau=[(2, 3, 1, 2, "go"), (8, 9, 1, 2, "go")], trai=[(2.6, 3.6, 1, 2.1, "go")], phai=[(2.6, 3.6, 1, 2.1, "go")], c="#ead9ac")
        for s in (-1, 1):  # cửa bức bàn giữa mở sang hai bên
            with k.tai(s * 1.62, 0, d / 2 - .1):
                with k.tai(0, 0, 0, ry=-s * 70):
                    with k.tai(-s * .42, 0, 0):
                        cua(k, "buc:#74492a", .84, 2.42, .1)
        k.hop("go", 0, 2.42, d / 2 - .1, 3.5, .1, .26, "#5f3b20")
        for x in (-w / 2 + .3, -1.9, 1.9, w / 2 - .3):  # cột hiên
            k.tien("da", [(.2, 0), (.22, .1), (.17, .16), (0, .16)], 12, "#ffffff", x, 0, d / 2 + 1.3)
            k.tien("go", [(.12, .16), (.14, 1.2), (.115, H - .5)], 12, "#7c4f2e", x, 0, d / 2 + 1.3)
            k.hop("go", x, H - .55, d / 2 + .6, .1, .2, 1.5, "#6b4326")
            k.va_hop(x, d / 2 + 1.3, .28, .28, 0, 3)
        k.hop("go", 0, H - .52, d / 2 + 1.3, w, .16, .12, "#6b4326")
        # mái: dốc trước kéo dài che hiên
        a, y = w / 2 + .45, H
        A = [np.array(p) for p in ((-a, y - .62, d / 2 + 1.75), (a, y - .62, d / 2 + 1.75), (a, y + 2.3, 0), (-a, y + 2.3, 0))]
        B = [np.array(p) for p in ((-a, y - .28, -d / 2 - .5), (a, y - .28, -d / 2 - .5), (a, y + 2.3, 0), (-a, y + 2.3, 0))]
        for Q in (A, B):
            doc_mai(k, "ngoi", lambda u, t, Q=Q: (Q[0] * (1 - u) + Q[1] * u) * (1 - t) + (Q[3] * (1 - u) + Q[2] * u) * t - np.array([0, .16 * np.sin(np.pi * t), 0]), 2 * a, float(np.linalg.norm(Q[3] - Q[0])))
        k.hop("voi", 0, y + 2.24, 0, 2 * a + .05, .2, .24, "#cbbfa6", vat=.04)
        for s in (-1, 1):
            k.hop("voi", s * a, y + 2.24, 0, .3, .42, .32, "#cbbfa6", vat=.05)
            for e in (.1, -.1):
                x = s * (w / 2 - .1) + e
                P = [(x, y, d / 2), (x, y, -d / 2), (x, y + 2.05, 0)]
                k.luoi("voi", P, [[0, 1, 2] if e > 0 else [2, 1, 0]], "#e2d1a4")
        # trong nhà: bàn thờ, bộ bàn ghế, phản
        k.hop("go", 0, .95, -d / 2 + .6, 2, .08, .7, "#6d3a20"), k.hop("go", 0, 0, -d / 2 + .6, 1.8, .95, .55, "#7b4526", vat=.02), k.va_hop(0, -d / 2 + .6, 2, .7, 0, 1.2)
        k.tien("nhua", [(.09, 0), (.13, .08), (.12, .16), (.1, .16)], 12, "#d6b35a", 0, 1.03, -d / 2 + .6)
        for s in (-1, 1):
            k.tien("nhua", [(.05, 0), (.08, .15), (.03, .3), (.05, .34)], 10, "#3d62a0", s * .6, 1.03, -d / 2 + .6)
            k.hop("go", s * 3.9, .35, -1, 1.9, .1, 2.6, "#8a5a35", vat=.02), k.va_hop(s * 3.9, -1, 1.9, 2.6, 0, .6)
            for z in (-2.1, .1):
                k.hop("go", s * 3.9, 0, z, 1.7, .35, .12, "#754a2a")
        k.hop("go", 0, .62, .2, 1.3, .06, .7, "#80502d", vat=.01), k.hop("go", 0, 0, .2, .9, .62, .1, "#6a4023"), k.va_hop(0, .2, 1.3, .7, 0, .7)
        for s in (-1, 1):
            k.hop("go", 0, .4, .2 + s * .72, 1.3, .05, .3, "#80502d"), k.hop("go", .5, 0, .2 + s * .72, .08, .4, .26, "#6a4023"), k.hop("go", -.5, 0, .2 + s * .72, .08, .4, .26, "#6a4023")
        for x in (-1.9, 1.9):
            k.tien("go", [(.13, 0), (.15, 1.4), (.12, 4)], 12, "#7c4f2e", x, 0, -.6), k.va_hop(x, -.6, .3, .3, 0, 3)
    return k


def nha_cap_bon(ten="nha-cap-bon", son="#a9cfc4", mai_="ton", cm="#a34a38"):
    k = Khoi(ten)
    w, d, H = 8.4, 7.4, 3.1
    k.hop("be-tong", 0, 0, .8, w + .3, .3, d + 1.6, bo="-y", toi=.3)
    k.nen(-w / 2 - .15, -d / 2, w / 2 + .15, d / 2 + 1.6, .3)
    bac(k, -1.2, d / 2 + 1.6, 2.2, 2, .15, .3)
    with k.tai(0, .3, 0):
        bon_tuong(k, "voi", w, d, H, truoc=[(2, 3.9, 0, 2.35, "cuago:#8a5a34"), (4.9, 6.8, .85, 2.2, "kinh")], sau=[(3, 4.2, 1, 2.1, "kinh")],
                  trai=[(3, 4.3, .9, 2.1, "chop:#4d7d87")], phai=[(3, 4.3, .9, 2.1, "chop:#4d7d87")], c=son)
        k.hop("gach-san", 0, 0, d / 2 - .02, w - .1, .35, .06, "#b8a08c")
        mai_hai_doc(k, w, d, H, 1.7, mai_, .45, .4, c=cm, ct=son)
        P0, P1, P2, P3 = [np.array(p) for p in ((-w / 2, 2.3, d / 2 + 1.8), (w / 2, 2.3, d / 2 + 1.8), (w / 2, 2.72, d / 2 + .02), (-w / 2, 2.72, d / 2 + .02))]
        doc_mai(k, "ton", lambda u, t: (P0 * (1 - u) + P1 * u) * (1 - t) + (P3 * (1 - u) + P2 * u) * t, w, 1.85, c="#7fa6ad")
        for x in (-w / 2 + .2, 0.9, w / 2 - .2):
            k.ong("kim-loai", (x, 0, d / 2 + 1.45), (x, 2.35, d / 2 + 1.45), .035, n=8, c="#dcd8cc"), k.va_hop(x, d / 2 + 1.45, .1, .1, 0, 2)
        k.hop("go", 2.3, .42, d / 2 + .5, 1.5, .05, .42, "#98693f")
        for u in (1.7, 2.9):
            k.hop("go", u, 0, d / 2 + .5, .06, .42, .36, "#7d5230")
        k.va_hop(2.3, d / 2 + .5, 1.5, .42, 0, .5)
        k.hop("go", 0, 0, -1.2, 2, .75, .8, GO), k.va_hop(0, -1.2, 2, .8, 0, .8)
    return k


def nha_bep():
    k = Khoi("bep-mai-tranh")
    w, d, H = 5, 3.6, 2.2
    k.hop("dat", 0, 0, 0, w + .3, .12, d + .3, "#d8c7b2", bo="-y"), k.nen(-w / 2, -d / 2, w / 2, d / 2, .12)
    bon_tuong(k, "gach", w, d, H, truoc=[(1.2, 2.3, 0, 1.95, "trong"), (3, 4.2, .9, 1.6, "song")], phai=[(1.3, 2.1, 1, 1.6, "song")], c="#e6d8cc", day=.18)
    mai_hai_doc(k, w, d, H, 1.5, "tranh", .55, .45, tuong="gach", ct="#d9cabb")
    k.hop("gach", 1.2, .12, -d / 2 + .5, 1.8, .55, .6, "#8d7c70"), k.va_hop(1.2, -d / 2 + .5, 1.8, .6, 0, 1)
    k.tien("nhua", [(.16, 0), (.24, .12), (.24, .24), (.2, .26), (.05, .3)], 14, "#1f1c1a", 1.2, .67, -d / 2 + .5)
    for i in range(16):
        k.ong("vo-cay", (-2 + rng.uniform(0, .1), .16 + i // 5 * .1, -1.4 + (i % 5) * .11), (-1.1, .16 + i // 5 * .1, -1.4 + (i % 5) * .11), .045, n=6)
    return k


# ---------- công trình chung ----------
def nha_cong(ten, w, d, tang, son, khac=0):
    """Trạm xá, bưu điện, uỷ ban: hiên cột, cửa kính, bảng tên."""
    k = Khoi(ten)
    H = 3.5
    k.hop("gach-san", 0, 0, 1, w + .4, .45, d + 2.2, bo="-y", toi=.2), k.nen(-w / 2 - .2, -d / 2, w / 2 + .2, d / 2 + 2.1, .45)
    bac(k, 0, d / 2 + 2.1, 3.6, 3, .15, .32, "gach-san")
    with k.tai(0, .45, 0):
        n = int(w / 3)
        for i in range(tang):
            lo = []
            for j in range(n):
                u = (j + .5) * (w - .2) / n
                lo.append((u - .8, u + .8, 0, 2.5, "cuago:#3f6d72") if j == n // 2 else (u - .75, u + .75, .85, 2.4, "kinh"))
            with k.tai(0, i * H, 0):
                bon_tuong(k, "voi", w, d, H, truoc=lo, sau=[(q[0], q[1], .9, 2.2, "kinh") for q in lo], phai=[(d / 2 - .8, d / 2 + .5, .9, 2.2, "kinh")], trai=[(d / 2 - .8, d / 2 + .5, .9, 2.2, "kinh")], c=son)
                k.hop("be-tong", 0, H - .12, .9, w, .14, d + 1.7, "#e3ddcd")
                for j in range(n + 1):
                    x = -w / 2 + .15 + j * (w - .3) / n
                    if abs(x) > 1 or i:
                        k.hop("voi", x, 0, d / 2 + 1.5, .26, H - .1, .26, "#f3ecda", vat=.03)
                        k.hop("voi", x, 0, d / 2 + 1.5, .36, .3, .36, mau(son) * .8, vat=.03)
                        k.va_hop(x, d / 2 + 1.5, .36, .36, 0, 3)
                if i:
                    lan_can(k, (-w / 2 + .2, d / 2 + 1.6), (w / 2 - .2, d / 2 + 1.6), .02, .95, "tien", "#f3ecda")
        y = tang * H
        if khac == 1:
            mai_hai_doc(k, w, d + 1.6, y, 2.1, "ngoi", .5, .4, ct=son)
        else:
            for p, q in (((-w / 2, d / 2 + 1.7), (w / 2, d / 2 + 1.7)), ((w / 2, d / 2 + 1.7), (w / 2, -d / 2)), ((w / 2, -d / 2), (-w / 2, -d / 2)), ((-w / 2, -d / 2), (-w / 2, d / 2 + 1.7))):
                k.tuong("voi", p, q, .8, .16, y, (), c=son, cham=False)
            bon_nuoc(k, w / 2 - 1.6, y, -1)
        k.tuong("voi", (-2.3, d / 2 + 1.72), (2.3, d / 2 + 1.72), 1.35, .2, y - .1, (), c=mau(son) * 1.05, cham=False)
        bien(k, 0, y + .1, d / 2 + 1.88, 3.8, .95)
        k.hop("go", 0, 0, -1, 2.4, .95, .6, "#a87c4f"), k.va_hop(0, -1, 2.4, .6, 0, 1)
        for x in (-w / 4, w / 4):
            k.hop("nhua", x, .42, -d / 2 + 1, 1.8, .05, .45, "#3e7f94"), k.hop("thep", x, 0, -d / 2 + 1, 1.6, .42, .06, "#9aa0a2")
    return k


def truong():
    k = Khoi("truong-lang")
    w, d, H, n = 36, 7.5, 3.6, 6
    k.hop("be-tong", 0, 0, 1.1, w + .4, .45, d + 2.4, bo="-y", toi=.2), k.nen(-w / 2 - .2, -d / 2, w / 2 + .2, d / 2 + 2.3, .45)
    for x in (-9, 0, 9):
        bac(k, x, d / 2 + 2.3, 3.4, 3, .15, .32)
    son = "#e6b85c"
    with k.tai(0, .45, 0):
        for i in range(2):
            with k.tai(0, i * H, 0):
                lo, b = [], (w - .2) / n
                for j in range(n):
                    u = j * b
                    lo += [(u + .5, u + 1.7, 0, 2.4, "cuago:#3d6f63"), (u + 2.2, u + 3.6, .95, 2.4, "chop:#3d6f63"), (u + 4.1, u + 5.5, .95, 2.4, "chop:#3d6f63")]
                bon_tuong(k, "voi", w, d, H, truoc=lo, sau=[(j * b + 1.6, j * b + 4.4, .95, 2.4, "kinh") for j in range(n)], c=son)
                for j in range(1, n):  # vách lớp
                    k.tuong("voi", (-w / 2 + j * b, d / 2 - .2), (-w / 2 + j * b, -d / 2 + .2), H, .15, 0, (), c="#e8ead8")
                for j in range(n):
                    x = -w / 2 + (j + .5) * b
                    if i == 0:  # bàn ghế, bảng
                        k.tam("nhua", (-w / 2 + j * b + .12, .9, 1.6), (-w / 2 + j * b + .12, .9, -1.6), (-w / 2 + j * b + .12, 2.1, -1.6), (-w / 2 + j * b + .12, 2.1, 1.6), "#24493a")
                        for u in (-.6, .7, 2):
                            for z in (-1.7, .9):
                                k.hop("go", x + u, .7, z, .45, .04, 1.9, "#b98d5c"), k.hop("go", x + u, 0, z, .3, .7, .05, "#8f6940"), k.hop("go", x + u + .42, .4, z, .25, .04, 1.9, "#b98d5c")
                k.hop("be-tong", 0, H - .14, 1, w, .16, d + 1.9, "#ddd6c4")
                for j in range(n + 1):
                    for x in ([-w / 2 + .15 + j * b] + ([-w / 2 + .15 + (j + .5) * b] if j < n else [])):
                        k.hop("voi", x, 0, d / 2 + 1.75, .28, H - .1, .28, "#f2e9d0", vat=.03), k.va_hop(x, d / 2 + 1.75, .28, .28, 0, 3)
                if i:
                    lan_can(k, (-w / 2 + .2, d / 2 + 1.85), (w / 2 - .2, d / 2 + 1.85), .02, .98, "tien", "#f2e9d0")
        mai_hai_doc(k, w, d + 1.9, 2 * H, 2.3, "ngoi", .5, .4, ct=son)
        k.tuong("voi", (-4, d / 2 + 2), (4, d / 2 + 2), 2.3, .25, 2 * H - .4, (), c="#eec26a", cham=False)
        k.hop("voi", 0, 2 * H + 1.85, d / 2 + 2, 8.3, .16, .4, "#f6eed8", vat=.03)
        bien(k, 0, 2 * H + .1, d / 2 + 2.18, 6, 1.5)
        k.ong("nhua", (3.5, 2 * H + .9, d / 2 + 2.12), (3.5, 2 * H + .9, d / 2 + 2.2), .4, n=20, c="#f5f3ea")
        for g, l in ((60, .2), (-30, .3)):
            k.ong("nhua", (3.5, 2 * H + .9, d / 2 + 2.21), (3.5 + l * np.cos(np.radians(g)), 2 * H + .9 + l * np.sin(np.radians(g)), d / 2 + 2.21), .015, n=4, c="#22252a")
    return k


def cho():
    import do  # do.py cũng dùng nha.py nên chỉ gọi ở đây
    hang = do.RAU + do.QUA + do.CA
    k = Khoi("cho-nha-long")
    w, d, H = 26, 15, 4.2
    k.hop("be-tong", 0, 0, 0, w + 1, .18, d + 1, bo="-y", toi=.2), k.nen(-w / 2 - .5, -d / 2 - .5, w / 2 + .5, d / 2 + .5, .18)
    with k.tai(0, .18, 0):
        xs, zs = np.linspace(-w / 2 + .4, w / 2 - .4, 6), (-d / 2 + .4, -d / 4 + .2, d / 4 - .2, d / 2 - .4)
        for x in xs:
            for z in zs:
                trong = abs(z) < d / 3
                k.hop("be-tong", x, 0, z, .3, .7, .3, "#d9c9a5", vat=.03), k.ong("kim-loai", (x, .7, z), (x, H + (1.9 if trong else 0), z), .075, n=10, c="#3f6f78"), k.va_hop(x, z, .3, .3, 0, 3)
            for s in (-1, 1):  # vì kèo
                p = [(x, H, s * d / 2), (x, H + 1.35, s * d / 4)]
                k.ong("kim-loai", *p, .045, n=6, c="#3f6f78"), k.ong("kim-loai", (x, H, s * d / 2), (x, H, s * d / 4), .035, n=6, c="#3f6f78")
                k.ong("kim-loai", (x, H, s * d * .375), (x, H + 1.35, s * d / 4), .025, n=5, c="#3f6f78")
                k.ong("kim-loai", (x, H + 1.9, s * d / 4), (x, H + 3.2, 0), .045, n=6, c="#3f6f78")
            k.ong("kim-loai", (x, H + 1.9, -d / 4), (x, H + 1.9, d / 4), .035, n=6, c="#3f6f78"), k.ong("kim-loai", (x, H + 1.9, 0), (x, H + 3.2, 0), .025, n=5, c="#3f6f78")
        a = w / 2 + .8
        for s in (-1, 1):
            for (y0, z0), (y1, z1) in (((H - .2, d / 2 + .9), (H + 1.42, d / 4 - .1)), ((H + 1.72, d / 4 + .8), (H + 3.28, 0))):
                A = [np.array(p) for p in ((-a, y0, s * z0), (a, y0, s * z0), (a, y1, s * z1), (-a, y1, s * z1))]
                doc_mai(k, "ton", lambda u, t, A=A: (A[0] * (1 - u) + A[1] * u) * (1 - t) + (A[3] * (1 - u) + A[2] * u) * t, 2 * a, float(np.linalg.norm(A[3] - A[0])), c="#b4583f")
            for z in np.linspace(d / 2, d / 4, 4):
                k.hop("kim-loai", 0, H + (d / 2 - z) / (d / 4) * 1.35 - .02, s * z, w, .05, .05, "#3f6f78")
        k.hop("kim-loai", 0, H + 3.26, 0, 2 * a, .05, .4, "#8c4431")
        for z in (-3.4, 3.4):  # hai dãy bệ bán hàng xây gạch
            for x in (-8.3, -3, 3, 8.3):
                k.hop("gach", x, 0, z, 4, .62, 1.3, "#d9c8bb", toi=.3, bo="+y"), k.hop("gach-san", x, .62, z, 4.1, .06, 1.4, "#efe6da"), k.va_hop(x, z, 4.1, 1.4, 0, 1)
                for i in range(12):  # hàng bày trên bệ
                    loai, mau_, r = hang[int(rng.integers(len(hang)))]
                    gx, gz = x - 1.65 + (i % 6) * .66, z + (.32 if i < 6 else -.32)
                    do.ro(k, gx, .68, gz, .27, n=9), do.dong(k, loai, gx, .72, gz, mau_, r, int(min(20, .03 / r ** 2)), .2 - r * .4, nhe=True)
        for x in (-7, 0, 7):
            k.hop("den", x, H + 1.3, 0, 1.3, .05, .1, "#fff1cf"), k.ong("kim-loai", (x, H + 1.35, 0), (x, H + 1.9, 0), .01, n=4, c="#333333")
        bien(k, 0, H - .1, d / 2 + 1.02, 6.4, 1.6)
        for x in (-2.9, 2.9):
            k.hop("kim-loai", x, 0, d / 2 + .95, .12, H, .12, "#3f6f78"), k.va_hop(x, d / 2 + .95, .15, .15, 0, 3)
    return k


def dinh_nho():
    k = Khoi("dinh-lang-que")
    w, d, H = 13, 7.6, 3.1
    k.hop("da", 0, 0, 0, w + 2.4, .6, d + 2.4, bo="-y", toi=.25), k.hop("gach-san", 0, .6, 0, w + 2.2, .02, d + 2.2), k.nen(-w / 2 - 1.2, -d / 2 - 1.2, w / 2 + 1.2, d / 2 + 1.2, .62)
    bac(k, 0, d / 2 + 1.2, 4, 4, .15, .32, "da")
    for s in (-1, 1):
        k.hop("da", s * 2.2, 0, d / 2 + 1.8, .3, .75, 1.4, vat=.05)
    with k.tai(0, .62, 0):
        a = w / 2
        bon_tuong(k, "voi", w - 2, d - 2, H, truoc=[(.3, 3.4, .0, 2.5, "buc:#7a2f1c"), (3.8, 7.0, 0, 2.6, "trong"), (7.4, 10.5, .0, 2.5, "buc:#7a2f1c")], c="#dcae62")
        for x in np.linspace(-a + .4, a - .4, 6):
            for z in (-d / 2 + .3, d / 2 - .3):
                k.tien("da", [(.25, 0), (.28, .1), (.2, .18), (0, .18)], 12, "#ffffff", x, 0, z)
                k.tien("go", [(.15, .18), (.175, 1.4), (.14, H + .1)], 14, "#8e2f1c", x, 0, z), k.va_hop(x, z, .4, .4, 0, 3)
                k.hop("go", x, H - .32, z * .87, .12, .24, 1.3, "#7a2a18")
        for z in (-d / 2 + .3, d / 2 - .3):
            k.hop("go", 0, H - .08, z, w - .4, .2, .16, "#7a2a18"), k.hop("go", 0, H - .36, z, w - .4, .1, .06, "#c1913f")
        mai_cong(k, w, d, H - .05, 3.1, .95)
        k.hop("go", 0, 0, -1.9, 2.4, 1.1, .8, "#8a2d1a", vat=.03), k.va_hop(0, -1.9, 2.4, .8, 0, 1.3)
        k.tien("nhua", [(.2, 0), (.14, .06), (.24, .2), (.22, .32), (.16, .32)], 14, "#a98a46", 0, 1.1, -1.9)
        for s in (-1, 1):
            k.tien("nhua", [(.09, 0), (.05, .1), (.05, .5), (.09, .54), (.03, .56), (.03, .7)], 10, "#c79a45", s * .8, 1.1, -1.9)
        bien(k, 0, 2.62, d / 2 - .85, 2.4, .5)
    return k


def cong_lang():
    k = Khoi("cong-lang-que")
    for s in (-1, 1):
        k.hop("da", s * 3.3, 0, 0, 1.5, .5, 1.5, vat=.05, toi=.2)
        k.tuong("voi", (s * 3.3 - .55, .55), (s * 3.3 + .55, .55), 4.6, .1, .5, (), c="#d9bd80", cham=False)
        k.hop("voi", s * 3.3, .5, 0, 1.1, 4.6, 1.1, "#d9bd80", toi=.3)
        k.hop("voi", s * 3.3, 5.1, 0, 1.4, .2, 1.4, "#cdbb95", vat=.05), k.va_hop(s * 3.3, 0, 1.5, 1.5, 0, 4)
        k.tam("nhua", (s * 3.3 - .28, 1.2, .62), (s * 3.3 + .28, 1.2, .62), (s * 3.3 + .28, 4.4, .62), (s * 3.3 - .28, 4.4, .62), "#8e2b1d")
        with k.tai(s * 3.3, 5.3, 0):
            mai_cong(k, 1.2, 1.2, 0, .7, .3, .16, noc=.3)
    k.hop("voi", 0, 4.3, 0, 5.6, 1.1, .7, "#d9bd80")
    k.hop("voi", 0, 5.4, 0, 6.2, .16, 1.1, "#cdbb95", vat=.04)
    with k.tai(0, 5.56, 0):
        mai_cong(k, 5, 1.4, .0, 1.2, .5, .3, noc=.7)
    bien(k, 0, 4.42, .42, 3.6, .8), bien(k, 0, 4.42, -.42, 3.6, .8, 180)
    return k


def tat_ca():
    p = lambda *a, **t: (lambda: nha_pho(*a, **t))
    return {
        "nha-cua/nha-o": [nha_ba_gian, nha_cap_bon, lambda: nha_cap_bon("nha-cap-bon-ngoi", "#e9c98a", "ngoi", "#ffffff"), p("nha-ong-que", 5.2, 11, 2, "#e8d3a0", 1, None, "ngoi"), nha_bep],
        "nha-cua/cua-hang": [p("pho-que-tap-hoa", 5.4, 11, 2, "#e9c572", 1, "tap-hoa"), p("pho-que-quan-pho", 5, 11, 2, "#dfe0d2", 0, "pho", "ngoi"), p("pho-que-ca-phe", 6, 11, 3, "#8fb9ad", 0, "ca-phe"),
                             p("pho-que-tiem-vai", 4.8, 11, 3, "#e3a38c", 1, "vai"), p("pho-que-tiem-sua", 5, 11, 2, "#c9d6dd", 2, "sua"), p("pho-que-thuoc", 4.8, 11, 3, "#efe9da", 2, "thuoc")],
        "nha-cua/cong-cong": [truong, cho, lambda: nha_cong("tram-xa-que", 14, 7, 1, "#eceadd", 1), lambda: nha_cong("buu-dien-que", 9.4, 6.5, 1, "#e9b94f"), lambda: nha_cong("uy-ban-que", 18, 8, 2, "#e7bd68", 1)],
        "nha-cua/dinh-chua": [dinh_nho],
        "nha-cua/cong-chao": [cong_lang],
    }
