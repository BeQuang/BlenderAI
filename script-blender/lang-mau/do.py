"""Đồ vật, cây cối, xe và người của Làng mẫu."""
import numpy as np

from khoi import Khoi, dv, mau, rng
from nha import GO, HANG, INOX, ban_ghe, bien, chau, doc_mai, ghe, la_dai, mat


# ---------- chợ ----------
def dong(k, hinh, x, y, z, c, r, n, rong):
    """Đống rau quả xếp có ngọn."""
    for _ in range(n):
        g, q = rng.uniform(0, 6.28), rong * np.sqrt(rng.random())
        h = (1 - (q / rong) ** 2) * r * 2.2
        s, m = rng.uniform(.85, 1.12), mau(c) * rng.uniform(.8, 1.12)
        px, py, pz = x + np.cos(g) * q, y + r * .7 + h * rng.uniform(.6, 1), z + np.sin(g) * q
        if hinh == "tron":
            k.cau("nhua", px, py, pz, r * s, r * s * .92, r * s, 7, m)
        elif hinh == "dai":
            a = rng.uniform(0, 3.14)
            v = np.array([np.cos(a), .12, np.sin(a)]) * r * 2
            p = np.array([px, py, pz])
            k.duong("nhua", [p - v, p - v * .5, p + v * .5, p + v], [r * .15, r * .5, r * .45, r * .1], n=6, c=m, nap=False)
        else:
            for _ in range(3):
                la_dai(k, (px, py - r, pz), rng.uniform(0, 6.28), r * 2.4, r * 1.6, r * .55, m)


def ro(k, x, y, z, r, cao=.16):
    k.tien("tranh", [(r * .75, 0), (r, cao), (r * 1.04, cao + .02), (r * .96, cao), (r * .72, .03), (0, .03)], 14, "#b9a88a", x, y, z)


def sap(ten, hang, bat):
    k = Khoi(ten)
    for sx in (-1.1, 0, 1.1):
        for sz in (-.45, .45):
            k.hop("go", sx, 0, sz, .06, .62 + (.12 if sz < 0 else 0), .06, "#8a6240")
    with k.tai(0, .62, 0, rx=8):
        for i in range(8):
            k.hop("go", 0, 0, -.52 + i * .15, 2.4, .03, .13, mau("#b08a5e") * rng.uniform(.85, 1.1))
        for i, (h, c, r) in enumerate(hang):
            x, z = -.88 + (i % 4) * .59, .27 if i < 4 else -.27
            ro(k, x, .03, z, .25), dong(k, h, x, .07, z, c, r, int(min(34, .03 / r ** 2)), .2 - r * .4)
    k.va_hop(0, 0, 2.4, 1.1, 0, 1)
    if bat:
        for sx in (-1.3, 1.3):
            for sz, h in ((.85, 2.15), (-.75, 2.5)):
                k.ong("go", (sx, 0, sz), (sx, h, sz), .03, n=6, c="#c2a26a")
        n = 9
        g = lambda u, v: np.array([-1.5 + 3 * u, 2.15 + .4 * v - .14 * np.sin(np.pi * u) * np.sin(np.pi * v), 1.05 - 2.0 * v])
        P = [g(i / n, j / 4) for j in range(5) for i in range(n + 1)]
        F = [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in range(4) for i in range(n)]
        for q in range(n):
            k.luoi("vai", P, [f for i, f in enumerate(F) if i % n == q] + [f[::-1] for i, f in enumerate(F) if i % n == q], bat if q % 2 else "#ddd6c6")
    return k


RAU = [("la", "#5d8a34", .07), ("dai", "#4d7a2f", .05), ("tron", "#c4392a", .045), ("dai", "#d9792c", .05), ("la", "#86a84a", .08), ("tron", "#e6e2cf", .05), ("dai", "#6b3a6f", .055), ("tron", "#a3b85a", .06)]
QUA = [("tron", "#e0832a", .055), ("tron", "#b8301f", .06), ("dai", "#e3bf3b", .06), ("tron", "#7f9a3a", .08), ("tron", "#d9603a", .05), ("dai", "#8aa33f", .07), ("tron", "#6b2540", .045), ("tron", "#e8c65a", .07)]
CA = [("dai", "#9fb0b6", .07), ("dai", "#b98d7f", .06), ("dai", "#7c8a90", .08), ("tron", "#d8cbb8", .04), ("dai", "#c65c44", .045), ("dai", "#a9b6b4", .06), ("tron", "#caa78c", .05), ("dai", "#8d979a", .07)]
HOA = [("la", "#d8b13a", .07), ("tron", "#d45a7a", .045), ("la", "#c43a34", .07), ("tron", "#efe6d8", .045), ("la", "#8a5aa8", .07), ("tron", "#e08a3a", .045), ("la", "#6f8f3e", .08), ("tron", "#d9432f", .045)]


def ban_ghe_quan():
    k = Khoi("ban-ghe-quan-coc")
    ban_ghe(k, 0, 0, 0, "#2f6f9a")
    return k


def quan_coc():
    k = Khoi("quan-coc-tra-da")
    k.hop("go", 0, .5, 0, 1.3, .04, .55, "#a87c4f")
    for x in (-.55, .55):
        k.hop("go", x, 0, 0, .05, .5, .45, "#83603c")
    for i in range(4):
        k.tien("kinh", [(.07, 0), (.08, .2), (.05, .23), (.05, .26)], 10, ["#c98a3a", "#b5402f", "#d8c9a0", "#5d8a4a"][i], -.45 + i * .22, .54, -.1)
    k.tien("nhua", [(.17, 0), (.19, .3), (.15, .36), (.1, .4), (0, .42)], 14, "#3b78a8", .42, .54, .02)
    for x, z in ((-.5, .75), (.1, .85), (.7, .7), (-.95, .2)):
        ghe(k, x, z, "#c8372d")
    k.ong("go", (-.75, 0, -.35), (-.75, 2.3, -.35), .025, n=6, c="#b08a5a")
    n = 8
    for i in range(n):
        a, b = 2 * np.pi * i / n, 2 * np.pi * (i + 1) / n
        P = [(-.75 + 1.35 * np.cos(a), 1.95, -.35 + 1.35 * np.sin(a)), (-.75, 2.42, -.35), (-.75 + 1.35 * np.cos(b), 1.95, -.35 + 1.35 * np.sin(b))]
        k.luoi("vai", P, [[0, 1, 2], [2, 1, 0]], "#c43a2c" if i % 2 else "#ead9b0")
    k.va_hop(0, 0, 1.3, .55, 0, .6)
    return k


# ---------- ngoài đường ----------
def cot_dien():
    k = Khoi("cot-dien-que")
    k.tien("be-tong", [(.17, 0), (.15, 3), (.11, 8.2), (0, 8.2)], 10, "#d4d0c6"), k.va_hop(0, 0, .3, .3, 0, 3)
    for y in (7.8, 7.2):
        k.hop("kim-loai", 0, y, 0, 1.6, .08, .08, "#7f8688")
        for x in (-.7, -.25, .25, .7):
            k.tien("nhua", [(.03, 0), (.05, .05), (.03, .09), (.05, .13), (.0, .17)], 7, "#e9e4d8", x, y + .08, 0)
    k.hop("kim-loai", .22, 2.6, 0, .3, .5, .25, "#8f9698", vat=.02)
    k.duong("kim-loai", [(0, 6.4, 0), (0, 6.8, .5), (0, 6.95, 1.2), (0, 6.9, 1.7)], [.03] * 4, n=6, c="#9aa0a2")
    k.hop("nhua", 0, 6.78, 1.85, .2, .1, .5, "#d5d6d2", vat=.03), k.hop("den", 0, 6.76, 1.85, .14, .025, .4, "#ffe9bd")
    return k


def ghe_da():
    k = Khoi("ghe-da-que")
    k.hop("be-tong", 0, .42, 0, 1.5, .08, .42, "#efeae0", vat=.02), k.hop("be-tong", 0, .55, -.2, 1.5, .4, .07, "#efeae0", vat=.02)
    for x in (-.55, .55):
        k.hop("be-tong", x, 0, 0, .1, .42, .36, "#ddd7ca"), k.hop("be-tong", x, .42, -.2, .1, .3, .08, "#ddd7ca")
    k.va_hop(0, 0, 1.5, .45, 0, .6)
    return k


def gieng():
    k = Khoi("gieng-khoi")
    k.tien("gach-san", [(1.7, 0), (1.7, .1), (0, .1)], 20, "#cfc4b6"), k.nen(-1.2, -1.2, 1.2, 1.2, .1)
    k.tien("gach", [(.75, .1), (.75, .82), (.8, .84), (.8, .94), (.6, .94), (.6, .3)], 20, "#d6c8bc"), k.tien("nuoc", [(.6, .45), (0, .45)], 14, "#1f3530")
    for s in (-1, 1):
        k.hop("go", s * .95, .1, 0, .1, 1.9, .1, GO)
    k.ong("go", (-1.05, 1.85, 0), (1.05, 1.85, 0), .06, n=8, c="#8a6240"), k.ong("tranh", (.1, 1.85, .06), (.1, 1.05, .2), .012, n=4, c="#c9b48a")
    k.tien("kim-loai", [(.1, 0), (.14, .24), (.13, .24), (.09, .02), (0, .02)], 12, "#a8b0b2", .1, .85, .7), k.va_hop(0, 0, 1.6, 1.6, 0, 1)
    return k


def lu():
    k = Khoi("lu-nuoc-que")
    for x, z, s in ((0, 0, 1), (.95, .15, .85), (.4, .8, .7)):
        with k.tai(x, 0, z, s=s):
            k.tien("be-tong", [(.25, 0), (.42, .22), (.46, .5), (.36, .82), (.27, .9), (.31, .96), (.28, .97), (.22, .88)], 16, "#9b6a4a"), k.tien("nuoc", [(.25, .84), (0, .84)], 12, "#233d38")
    k.va_hop(.45, .3, 1.7, 1.2, 0, 1)
    return k


def bang_tin():
    k = Khoi("bang-tin-que")
    for x in (-1.1, 1.1):
        k.ong("kim-loai", (x, 0, 0), (x, 2.2, 0), .04, n=8, c="#4f6f78")
    k.hop("kim-loai", 0, .9, 0, 2.3, 1.2, .06, "#4f6f78"), bien(k, 0, .94, .06, 2, 1), k.hop("ton", 0, 2.15, .1, 2.6, .04, .6, "#a34a38"), k.va_hop(0, 0, 2.3, .1, 0, 2)
    return k


def cot_co():
    k = Khoi("cot-co-truong")
    k.hop("be-tong", 0, 0, 0, 1.8, .25, 1.8, vat=.03), k.hop("gach-san", 0, .25, 0, 1.2, .25, 1.2, vat=.03), k.va_hop(0, 0, 1.8, 1.8, 0, 1)
    k.ong("thep", (0, .5, 0), (0, 9, 0), .05, .03, 10, "#d9dcdd"), k.cau("thep", 0, 9.05, 0, .07, c="#d9b45a")
    n = 10
    g = lambda u, v: np.array([.04 + 1.8 * u, 7.7 + 1.2 * v - .1 * u * u, .12 * np.sin(u * 7 + v) * u])
    P = [g(i / n, j / 4) for j in range(5) for i in range(n + 1)]
    F = [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in range(4) for i in range(n)]
    k.luoi("vai", P, F + [f[::-1] for f in F], "#c8171e")
    for e in (.015, -.015):  # sao vàng năm cánh
        sao = [g(.5 + (.24 if i % 2 == 0 else .095) * .66 * np.sin(i * np.pi / 5), .5 + (.24 if i % 2 == 0 else .095) * np.cos(i * np.pi / 5)) + [0, 0, e] for i in range(10)] + [g(.5, .5) + [0, 0, e]]
        k.luoi("nhua", sao, [[10, (i + 1) % 10, i][::1 if e > 0 else -1] for i in range(10)], "#f7d11e")
    return k


def tuong_rao(ten, kieu):
    """Một nhịp rào 3 m."""
    k = Khoi(ten)
    if kieu == "gach":
        k.tuong("voi", (-1.5, 0), (1.5, 0), 1.3, .14, 0, (), c="#dccba0", ban=.6), k.hop("voi", 0, 1.3, 0, 3, .07, .22, "#bfae8a")
        k.hop("gach", -1.5, 0, 0, .3, 1.65, .3, "#e3d4c6", toi=.3), k.hop("be-tong", -1.5, 1.65, 0, .4, .08, .4)
        for x in np.arange(-1.25, 1.4, .25):
            k.ong("kim-loai", (x, 1.37, 0), (x, 1.85, 0), .01, .002, 4, "#6b7475")
    elif kieu == "tre":
        for x in np.arange(-1.45, 1.5, .115):
            h = 1.15 + rng.uniform(-.1, .12)
            k.ong("go", (x, 0, rng.uniform(-.015, .015)), (x + rng.uniform(-.03, .03), h, 0), .017, n=5, c=mau("#cdbb7e") * rng.uniform(.75, 1.1))
        for y in (.3, .9):
            k.ong("go", (-1.5, y, .03), (1.5, y, .03), .02, n=5, c="#b9a468")
        k.va((-1.5, 0), (1.5, 0), .1, 0, 1.2)
    else:  # hàng dâm bụt
        for _ in range(260):
            p = np.array([rng.uniform(-1.5, 1.5), rng.uniform(.12, 1.25), rng.uniform(-.3, .3)])
            la_the(k, p, dv([p[0] * .1, .5, p[2] * 2]), .38, rng.choice([0, 3]), rng.uniform(.75, 1.25))
        for _ in range(12):
            p = (rng.uniform(-1.4, 1.4), rng.uniform(.6, 1.3), rng.choice([-1, 1]) * .36)
            k.cau("nhua", *p, .045, n=6, c="#d23a2c")
        k.va((-1.5, 0), (1.5, 0), .5, 0, 1.2)
    return k


def cong_nha():
    k = Khoi("cong-nha-que")
    for s in (-1, 1):
        k.hop("gach", s * 1.55, 0, 0, .45, 2.3, .45, "#e3d4c6", toi=.3), k.hop("voi", s * 1.55, 2.3, 0, .62, .12, .62, "#d8c79c", vat=.02), k.va_hop(s * 1.55, 0, .45, .45, 0, 3)
        chau(k, s * 1.55, 0, 2.42, .16, .24)
        with k.tai(s * 1.3, 0, 0, ry=-s * 78):  # cánh cổng sắt đang mở
            for y in (.12, 1.1, 1.9):
                k.hop("kim-loai", -s * .62, y, 0, 1.24, .05, .04, "#3d6b70")
            for u in np.linspace(.03, 1.21, 9):
                k.ong("kim-loai", (-s * u, .12, 0), (-s * u, 1.95 + .12 * np.sin(u * 2.5), 0), .012, n=5, c="#3d6b70")
            k.hop("kim-loai", -s * .62, .15, 0, 1.2, .7, .015, "#3d6b70")
    return k


def cau_xi_mang():
    k = Khoi("cau-xi-mang")
    n = 10
    for i in range(n):
        z0, z1 = -6 + 12 * i / n, -6 + 12 * (i + 1) / n
        h = lambda z: .12 + .75 * np.cos(z / 6 * np.pi / 2)
        k.luoi("be-tong", [(-2.2, h(z1), z1), (2.2, h(z1), z1), (2.2, h(z0), z0), (-2.2, h(z0), z0), (-2.2, h(z1) - .4, z1), (2.2, h(z1) - .4, z1), (2.2, h(z0) - .4, z0), (-2.2, h(z0) - .4, z0)],
               [[0, 1, 2, 3], [7, 6, 5, 4], [1, 5, 6, 2], [4, 0, 3, 7]])
        k.nen(-2.2, z0, 2.2, z1, float(h((z0 + z1) / 2)))
        for s in (-1, 1):
            k.hop("be-tong", s * 2.1, h((z0 + z1) / 2) - .05, (z0 + z1) / 2, .14, .95, .14, "#e9e4d8")
            for v in (.5, .85):
                k.ong("be-tong", (s * 2.1, h(z0) + v, z0), (s * 2.1, h(z1) + v, z1), .045, n=6, c="#e9e4d8")
    for s in (-1, 1):
        k.va((s * 2.1, -6), (s * 2.1, 6), .15, 0, 2)
        k.hop("be-tong", 0, -1.6, s * 2.6, 3.4, 2, .5)
    return k


def xich_du():
    k = Khoi("san-choi-que")
    for x in (-1.6, 1.6):
        for s in (-1, 1):
            k.ong("kim-loai", (x, 0, s * .8), (x, 2.3, 0), .04, n=8, c="#d8542f")
    k.ong("kim-loai", (-1.7, 2.3, 0), (1.7, 2.3, 0), .045, n=8, c="#e0b03a")
    for x in (-.75, .75):
        for u in (-.2, .2):
            k.ong("thep", (x + u, 2.3, 0), (x + u, .5, .05), .008, n=4, c="#9aa0a2", nap=False)
        k.hop("go", x, .46, .05, .5, .04, .2, "#a87c4f")
    with k.tai(3.4, 0, 0):  # cầu trượt
        k.hop("kim-loai", 0, 1.4, -1, .7, .05, .8, "#2f7f9a")
        g = [(1.42, -.6), (1.2, -.2), (.55, .8), (.22, 1.4), (.18, 1.8)]
        for (y0, z0), (y1, z1) in zip(g, g[1:]):
            k.tam("thep", (-.25, y1, z1), (.25, y1, z1), (.25, y0, z0), (-.25, y0, z0), "#d9dcdd", True)
            for s in (-1, 1):
                k.tam("nhua", (s * .25, y1, z1), (s * .25, y1 + .2, z1), (s * .25, y0 + .2, z0), (s * .25, y0, z0), "#d8542f", True)
        for x in (-.3, .3):
            for z in (-1.35, -.65):
                k.ong("kim-loai", (x, 0, z), (x, 2.2, z), .025, n=6, c="#e0b03a")
            for y in (.35, .7, 1.05):
                k.ong("kim-loai", (-.3, y, -1.37), (.3, y, -1.37), .018, n=5, c="#e0b03a")
    k.va_hop(3.4, .2, .8, 3, 0, 2)
    return k


# ---------- cây ----------
def la_the(k, p, n, co, o, sang=1.0, c="#ffffff"):
    """Một thẻ lá: quay ngẫu nhiên, pháp tuyến theo tán để bóng mềm."""
    u = dv(np.cross(n + rng.normal(0, .5, 3), rng.normal(0, 1, 3)))
    v = dv(np.cross(u, n + rng.normal(0, .35, 3)))
    if np.cross(u, v) @ n < 0:  # mặt phải quay ra ngoài tán, không thì máy lật pháp tuyến làm lá tối đen
        u = -u
    P = [p + (u * a + v * b) * co / 2 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    x, y, e = (o % 2) * .5, (o // 2) * .5, .004
    k.luoi("la", P, [[0, 1, 2, 3]], mau(c) * np.clip(sang, 0, 1.3), [n] * 4, [(x + e, y + .5 - e), (x + .5 - e, y + .5 - e), (x + .5 - e, y + e), (x + e, y + e)])


def tan(k, tam, r, n, co, o, c="#ffffff"):
    tam, r = np.asarray(tam, float), np.broadcast_to(r, 3)
    for _ in range(n):
        d = dv(rng.normal(0, 1, 3))
        q = rng.random() ** .4
        p = tam + d * r * q
        sang = (.5 + .5 * q) * (.72 + .28 * (d[1] + 1) / 2)
        hoa = o == 1  # phượng: hoa hứng nắng trên mặt tán nên sáng, lá xanh lộ ra bên dưới
        la_the(k, p, dv(d + [0, 1.5 if hoa else .45, 0]), co * rng.uniform(.8, 1.2), 3 if hoa and d[1] < -.3 else o, (1.05 * sang ** .4 if hoa else sang) * rng.uniform(.88, 1.1), c)


def cay_tan(ten, cao, r, o, n, goc=.28, xoe=.75, c="#ffffff", re=False):
    k = Khoi(ten)
    ngon = []

    def nhanh(p, h, dai, ban, cap):
        q = [p]
        for i in range(3):
            h = dv(h + rng.normal(0, .13, 3) + [0, .06, 0])
            q.append(q[-1] + h * dai / 3)
        k.duong("vo-cay", q, np.linspace(ban, ban * .62, 4), n=9 if cap == 0 else 6, nap=False)
        if cap == 2:
            return ngon.append(q[-1])
        m = 5 if cap == 0 else 3
        for i in range(m):
            g = 2 * np.pi * (i + rng.uniform(-.2, .2)) / m
            nhanh(q[-1] - h * dai * .06 * i, dv(h * .7 + np.array([np.cos(g), .15, np.sin(g)]) * xoe), dai * rng.uniform(.55, .72), ban * .5, cap + 1)
    k.duong("vo-cay", [(0, -.1, 0), (0, .12, 0), (.02, .5, 0)], [goc * 1.9, goc * 1.35, goc], n=9, nap=False)
    nhanh(np.array([0, .4, 0.]), np.array([0.03, 1, .02]), cao * .42, goc, 0)
    for p in ngon:
        tan(k, p + [0, r * .08, 0], [r * .42, r * .27, r * .42], n // len(ngon), min(1.25, r * .3), o, c)
    if re:  # rễ phụ cây đa
        for _ in range(26):
            g, q = rng.uniform(0, 6.28), rng.uniform(.5, r * .8)
            x, z, h = np.cos(g) * q, np.sin(g) * q, cao * rng.uniform(.5, .62)
            k.duong("vo-cay", [(x * .8, h, z * .8), (x * .95, h * .5, z * .95), (x, 0 if rng.random() < .6 else h * .3, z)], [.03, .025, .035], n=4, nap=False, c="#c9b8a0")
        for i in range(7):
            g = i * .9
            k.duong("vo-cay", [(np.cos(g) * goc * .6, 1.3, np.sin(g) * goc * .6), (np.cos(g) * goc * 1.6, .35, np.sin(g) * goc * 1.6), (np.cos(g) * goc * 3.2, -.05, np.sin(g) * goc * 3.2)], [goc * .5, goc * .35, .05], n=6, nap=False)
    k.va_hop(0, 0, goc * 2.2, goc * 2.2, 0, 3)
    return k


def tau_la(k, goc, s, dai, ru, rong, c, n=9):
    """Tàu lá dừa, cau: sống lá và hai hàng lá chét."""
    h, ng = np.array([np.cos(s), 0, np.sin(s)]), np.array([-np.sin(s), 0, np.cos(s)])
    f = lambda t: goc + h * dai * t * (1 - .12 * t) + np.array([0, dai * (.55 * t - ru * t * t), 0])
    t = np.linspace(0, 1, n)
    k.duong("nhua", [f(v) for v in t], np.linspace(.035, .006, n), n=4, c="#8a8a45", nap=False)
    for v in np.linspace(.1, .98, 26):
        p, w = f(v), rong * np.sin(np.pi * min(1, v * .85 + .12)) ** .6
        tt = dv(f(min(1, v + .02)) - f(v - .02))
        for b in (-1, 1):
            e = p + ng * b * w * .8 + tt * w * .45 - np.array([0, w * rng.uniform(.25, .5), 0])
            r = tt * .035
            k.luoi("nhua", [p - r, p + r, e], [[0, 1, 2], [2, 1, 0]], mau(c) * rng.uniform(.75, 1.2), np.array([dv([0, 1, 0] + ng * b * .4)] * 3))


def cay_dua():
    k = Khoi("dua-que")
    q = [(0, -.1, 0), (.05, .4, 0), (.35, 2.6, .1), (.95, 5.2, .2), (1.3, 7.4, .2)]
    k.duong("vo-cay", q, [.26, .19, .15, .13, .13], n=9, c="#d3c7b4")
    g = np.array(q[-1], float)
    for i in range(17):
        tau_la(k, g, i * 2.4, rng.uniform(2.9, 3.6), .45 + .75 * (i / 17), .62, "#6d8838")
    for i in range(7):
        a = i * .9
        k.cau("nhua", g[0] + np.cos(a) * .25, g[1] - .22, g[2] + np.sin(a) * .25, .13, .16, .13, 8, "#8a9a45")
    k.va_hop(0, 0, .4, .4, 0, 3)
    return k


def cay_cau():
    k = Khoi("cau-que")
    k.duong("vo-cay", [(0, 0, 0), (.02, 2, 0), (0, 4.2, .03), (.03, 6, 0)], [.1, .075, .07, .07], n=8, c="#d9d2c0")
    k.duong("nhua", [(.03, 6, 0), (.03, 6.7, 0)], [.085, .05], n=8, c="#7f9a50")
    for i in range(9):
        tau_la(k, np.array([.03, 6.65, 0]), i * 2.4, 1.6, .5 + .06 * i, .42, "#5f8036", 7)
    for i in range(30):
        k.cau("nhua", .03 + rng.normal(0, .12), 5.9 + rng.uniform(-.25, .1), rng.normal(0, .12), .028, n=5, c="#c98b34")
    k.va_hop(0, 0, .22, .22, 0, 3)
    return k


def cay_chuoi():
    k = Khoi("bui-chuoi")
    for x, z, s in ((0, 0, 1), (.8, .4, .75), (-.5, .7, .6), (.2, -.8, .85)):
        with k.tai(x, 0, z, s=s, ry=float(rng.uniform(0, 360))):
            k.duong("vo-cay", [(0, 0, 0), (.02, 1, 0), (.03, 2.1, 0)], [.15, .12, .08], n=9, c="#d8c890", c2="#a9bd68")  # bẹ khô nâu ở gốc, xanh dần lên
            for i in range(8):
                a, dai = i * 2.4, rng.uniform(1.5, 2)
                h, ng = np.array([np.cos(a), 0, np.sin(a)]), np.array([-np.sin(a), 0, np.cos(a)])
                ru = rng.uniform(.75, 1.35)
                f = lambda t: np.array([.03, 2.05, 0]) + h * dai * t * .85 + np.array([0, dai * (1.0 * t - ru * t * t), 0])
                for j in range(12):  # lá xé rách thành nhiều dải
                    t0, t1 = .12 + .88 * j / 12, .12 + .88 * (j + .93) / 12
                    w = .3 * np.sin(np.pi * (.1 + .88 * (j + .5) / 12)) ** .6
                    for b in (-1, 1):
                        P = [f(t0), f(t1), f(t1) + ng * b * w + [0, -.06 - rng.uniform(0, .1), 0], f(t0) + ng * b * w + [0, -.06, 0]]
                        k.luoi("nhua", P, [[0, 1, 2, 3], [3, 2, 1, 0]], mau("#4d7430" if j < 10 else "#7c8038") * rng.uniform(.75, 1.15), [dv(np.array([0, 1, 0]) + ng * b * .3)] * 4)
                k.duong("nhua", [f(t) + [0, .01, 0] for t in np.linspace(0, 1, 6)], np.linspace(.03, .006, 6), n=4, c="#92a052", nap=False)
    k.va_hop(.1, 0, .6, .6, 0, 2)
    return k


def bui_tre():
    k = Khoi("bui-tre-que")
    for i in range(24):
        g, q = rng.uniform(0, 6.28), 1.1 * np.sqrt(rng.random())
        x, z, H = np.cos(g) * q, np.sin(g) * q, rng.uniform(5.5, 8.5)
        ng = np.array([np.cos(g), 0, np.sin(g)]) * rng.uniform(.8, 2.4)
        f = lambda t: np.array([x, 0, z]) + ng * t ** 2.4 + np.array([0, H * (t - .14 * t ** 4), 0])
        t = np.linspace(0, 1, 9)
        k.duong("nhua", [f(v) for v in t], np.linspace(.045, .01, 9), n=6, c=mau("#8a9a48") * rng.uniform(.8, 1.2), nap=False)
        for v in np.linspace(.22, 1, 26):
            p = f(v) + rng.normal(0, .34, 3)
            la_the(k, p, dv(ng * .3 + [0, 1, 0] + rng.normal(0, .3, 3)), rng.uniform(.7, 1.1), 2, rng.uniform(.75, 1.15))
    k.va_hop(0, 0, 2, 2, 0, 3)
    return k


def bui_cay():
    k = Khoi("bui-ram-que")
    for x, z, r in ((0, 0, .7), (.7, .3, .5), (-.5, .4, .45)):
        tan(k, (x, r * .6, z), [r, r * .75, r], 120, r * .6, 0)
    return k


# ---------- xe ----------
def banh(k, tam, r, lop, nan, c="#c9cdd0"):
    x, y, z = tam
    g = np.linspace(0, 2 * np.pi, 29)
    vong = lambda R: [(x, y + np.cos(a) * R, z + np.sin(a) * R) for a in g]
    k.duong("nhua", vong(r - lop), [lop] * 29, n=8, c="#1b1b1c", nap=False), k.duong("thep", vong(r - lop * 2), [lop * .45] * 29, n=6, c=c, nap=False)
    k.ong("thep", (x - .05, y, z), (x + .05, y, z), .035, n=10, c=c)
    for i in range(nan):
        a = 2 * np.pi * i / nan
        k.ong("thep", (x + (.035 if i % 2 else -.035), y, z), (x, y + np.cos(a) * (r - lop * 2), z + np.sin(a) * (r - lop * 2)), .003, n=3, c=c, nap=False)


def xe_so(ten="xe-so-que", son="#7c1f22"):
    """Xe số phổ thông, thiết kế gốc, đầu xe nhìn về +z."""
    k = Khoi(ten)
    for z in (-.61, .61):
        banh(k, (0, .29, z), .29, .035, 24)
    D = lambda p, b, ch="nhua", c=son, n=12, det=(1, 1): k.duong(ch, p, b, n, c, det=det)
    # yếm và thân
    D([(0, .82, .44), (0, .7, .4), (0, .48, .33), (0, .36, .2)], [.1, .15, .15, .08], det=(1.15, .32))
    D([(0, .42, .24), (0, .43, 0), (0, .5, -.2)], [.075, .08, .1], det=(1, .9))
    D([(0, .5, -.12), (0, .62, -.3), (0, .7, -.6), (0, .76, -.86)], [.1, .135, .115, .04], det=(1, .75))
    D([(0, .74, .02), (0, .78, -.12), (0, .77, -.4), (0, .8, -.68), (0, .8, -.76)], [.06, .125, .125, .12, .05], c="#17171a", det=(1, .38))
    # đầu xe: tay lái, đèn, gương
    D([(0, .8, .42), (0, .92, .4), (0, 1.0, .38)], [.09, .115, .06], det=(1.05, .8))
    k.cau("kinh", 0, .92, .475, .075, .065, .045, 12, "#e9edf0")
    for s in (-1, 1):
        k.duong("thep", [(0, .97, .37), (s * .17, 1.0, .35), (s * .33, .98, .25)], [.014] * 3, n=7, c=INOX), k.ong("nhua", (s * .24, .993, .3), (s * .36, .975, .23), .02, n=8, c="#18181a")
        k.ong("thep", (s * .2, 1.0, .33), (s * .27, 1.18, .33), .006, n=5, c="#222222"), k.cau("nhua", s * .29, 1.21, .33, .06, .045, .015, 10, "#1b1b1c"), k.cau("kinh", s * .29, 1.21, .32, .052, .038, .012, 10, "#8fa3ad")
        k.ong("thep", (s * .06, .72, .43), (s * .07, .29, .61), .02, n=8, c=INOX), k.cau("nhua", s * .14, .84, .45, .035, .025, .035, 8, "#e08a2a")
        k.ong("thep", (s * .1, .3, -.61), (s * .11, .62, -.46), .02, n=8, c="#8e9395"), k.ong("nhua", (s * .1, .27, -.02), (s * .24, .27, -.02), .018, n=7, c="#1c1c1e")
        k.cau("nhua", s * .1, .72, -.84, .025, .02, .03, 7, "#e08a2a")
    D([(0, .57, .36), (0, .63, .55), (0, .59, .74), (0, .47, .87)], [.05, .06, .055, .035], det=(1, .4))
    D([(0, .62, -.52), (0, .63, -.72), (0, .5, -.92)], [.06, .06, .04], c="#1c1c1e", det=(1, .3)), k.cau("nhua", 0, .73, -.88, .055, .035, .03, 10, "#b51e1e")
    k.duong("kim-loai", [(0, .28, .14), (0, .3, 0), (0, .3, -.16)], [.07, .1, .09], n=12, c="#8c9193"), k.ong("thep", (0, .33, .1), (0, .37, .22), .055, n=10, c="#6d7275")
    k.duong("thep", [(.07, .3, .16), (.12, .2, .05), (.14, .2, -.3), (.15, .26, -.55), (.155, .3, -.82)], [.016, .018, .024, .042, .036], n=10, c="#d5d9da")
    k.duong("kim-loai", [(-.09, .28, -.1), (-.09, .29, -.61)], [.04, .035], n=8, c="#6d7275"), k.ong("thep", (.0, .24, -.05), (-.2, .01, .05), .01, n=5, c="#8a8f91")
    k.hop("nhua", 0, .47, -.93, .19, .14, .012, "#eceae2"), k.va_hop(0, 0, .5, 1.7, 0, 1)
    return k


def xe_dap():
    k = Khoi("xe-dap-que")
    c = "#2f5a52"
    for z in (-.53, .55):
        banh(k, (0, .33, z), .33, .017, 28)
    O = lambda a, b, r=.016, m=c: k.ong("kim-loai", a, b, r, n=7, c=m)
    O((0, .78, .36), (0, .33, .02)), O((0, .62, -.16), (0, .33, .02)), O((0, .86, .33), (0, .66, .4), .018), O((0, .62, -.16), (0, .72, .37))
    O((0, .33, .02), (0, .86, -.22))
    for s in (-1, 1):
        O((s * .045, .66, .4), (s * .045, .33, .55), .012), O((s * .045, .33, -.53), (s * .02, .7, -.17), .009), O((s * .045, .33, -.53), (s * .03, .33, .02), .01)
        k.duong("thep", [(0, .98, .32), (s * .13, 1.0, .34), (s * .25, .98, .2)], [.011] * 3, n=6, c=INOX), k.ong("nhua", (s * .24, .982, .23), (s * .26, .975, .1), .017, n=7, c="#2a2420")
        k.ong("thep", (s * .06, .33, .02), (s * .08, .33 - s * .15, .02), .009, n=5, c=INOX), k.hop("nhua", s * .12, .31 - s * .15, .02, .08, .02, .06, "#222222")
        k.ong("thep", (s * .06, .33, -.53), (s * .07, .72, -.6), .006, n=4, c=INOX)
    O((0, .84, .335), (0, .99, .32), .013, INOX), k.duong("nhua", [(0, .89, -.08), (0, .9, -.2), (0, .91, -.32)], [.025, .07, .1], n=9, c="#2a1d15", det=(1, .4))
    k.ong("thep", (.02, .33, .02), (.03, .33, .02), .09, n=16, c="#9aa0a2")
    for u in (-.05, 0, .05):
        k.ong("thep", (u, .73, -.3), (u, .73, -.75), .006, n=4, c=INOX)
    for z0, a0, a1 in ((-.53, -.2, 2.2), (.55, -.6, 1.3)):
        k.duong("kim-loai", [(0, .33 + np.cos(a) * .36, z0 - np.sin(a) * .36) for a in np.linspace(a0, a1, 9)], [.03] * 9, n=6, c=c, det=(1, .25))
    k.tien("tranh", [(.1, 0), (.15, .2), (.14, .2), (.09, .02), (0, .02)], 12, "#d3b57c", 0, .74, .62), k.va_hop(0, 0, .5, 1.7, 0, 1)
    return k


# ---------- người ----------
def nguoi(ten, ao, quan, toc="#17120f", non=False, nu=False, cao=1.0, ao_dai_tay=True):
    """Người làng dáng thật, tay chân là phần riêng để trang map cho đi lại. Nhìn về +z."""
    k = Khoi(ten)
    da = "#c08a64" if rng.random() < .5 else "#b27c57"
    v, e = (.155, .128) if nu else (.178, .142)
    with k.tai(s=cao):
        L = lambda ch, q, b, c, det=(1, 1), n=14: k.duong(ch, q, b, n, c, det=det)
        L("vai", [(0, .8, 0), (0, .9, 0), (0, 1.05, 0), (0, 1.22, .01), (0, 1.34, 0), (0, 1.405, -.005), (0, 1.43, -.005)], [.19, .182, e + .022, v * .99, v * .97, v * .74, .062], ao, (1.05, .68))
        k.duong("vai", [(0, .72, 0), (0, .82, 0)], [.196, .19], 14, ao, False, det=(1.05, .72))
        for y in (.95, 1.05, 1.15, 1.25):
            k.cau("nhua", 0, y, .107 + (.006 if y > 1.1 else 0), .007, n=6, c="#efe6d2")
        L("da-nguoi", [(0, 1.38, -.005), (0, 1.44, 0), (0, 1.5, .012)], [.062, .05, .052], da)
        # đầu: cằm, má, trán
        L("da-nguoi", [(0, 1.44, .045), (0, 1.462, .036), (0, 1.5, .022), (0, 1.555, .012), (0, 1.61, .004), (0, 1.655, -.006), (0, 1.685, -.012), (0, 1.697, -.012)], [.012, .042, .062, .075, .079, .068, .04, .01], da, (.92, 1.12), 18)
        k.duong("da-nguoi", [(0, 1.59, .088), (0, 1.565, .1), (0, 1.545, .107), (0, 1.537, .092)], [.008, .011, .016, .008], 8, da)
        for s in (-1, 1):
            k.cau("nhua", s * .029, 1.585, .077, .0135, .0085, .009, 10, "#efeae2"), k.cau("nhua", s * .028, 1.585, .083, .0065, .0072, .004, 8, "#1c120c")
            k.duong("nhua", [(s * .012, 1.603, .088), (s * .03, 1.609, .084), (s * .047, 1.602, .07)], [.003, .0045, .002], 5, toc), k.cau("da-nguoi", s * .073, 1.565, .0, .01, .026, .017, 8, da)
            k.duong("da-nguoi", [(s * .014, 1.596, .084), (s * .03, 1.5975, .082), (s * .044, 1.592, .071)], [.003, .0045, .002], 5, mau(da) * .85)
        k.duong("da-nguoi", [(-.022, 1.51, .081), (0, 1.511, .091), (.022, 1.51, .081)], [.003, .0065, .003], 6, "#a4584a" if nu else "#96594a")
        # tóc
        H = [(0, 1.565, -.035), (0, 1.61, -.022), (0, 1.66, -.016), (0, 1.695, -.016), (0, 1.712, -.016)]
        k.duong("nhua", H, [.074, .086, .077, .05, .008], 16, toc, det=(.98, 1.05))
        if nu:
            k.duong("nhua", [(0, 1.62, -.09), (0, 1.5, -.1), (0, 1.3, -.125), (0, 1.12, -.12)], [.05, .042, .03, .012], 9, toc)
        if non:
            k.tien("tranh", [(.215, 1.605), (.0, 1.795)], 28, "#e8d8ae"), k.tien("tranh", [(.0, 1.785), (.213, 1.6)], 28, "#b59f73"), k.duong("vai", [(-.075, 1.62, .02), (-.05, 1.47, .055), (0, 1.435, .06), (.05, 1.47, .055), (.075, 1.62, .02)], [.004] * 5, 5, "#a3445a")
        for s, t in ((1, "tay-trai"), (-1, "tay-phai")):
            with k.bo_phan(t, (s * v * 1.0, 1.36, 0)):
                x = s * v
                L("vai", [(x * .8, 1.372, 0), (x * 1.02, 1.335, 0), (x * 1.14, 1.2, 0)] + ([(x * 1.24, 1.08, .01), (x * 1.26, .9, .035)] if ao_dai_tay else [(x * 1.18, 1.12, 0)]), [.036, .053, .047] + ([.041, .043] if ao_dai_tay else [.05]), ao, n=11)
                L("da-nguoi", [(x * 1.22, 1.16, 0), (x * 1.24, 1.07, .01), (x * 1.26, .86, .045)], [.036, .034, .023], da, n=9)
                L("da-nguoi", [(x * 1.26, .87, .044), (x * 1.265, .83, .052), (x * 1.265, .78, .06), (x * 1.25, .735, .064)], [.022, .034, .033, .014], da, (.5, 1), 9)
                k.duong("da-nguoi", [(x * 1.22, .845, .075), (x * 1.18, .8, .09)], [.012, .008], 6, da)
        for s, t in ((1, "chan-trai"), (-1, "chan-phai")):
            with k.bo_phan(t, (s * .085, .84, 0)):
                x = s * .085
                L("vai", [(x * .85, .88, 0), (x, .74, 0), (x * 1.05, .46, .01), (x * 1.05, .28, 0), (x * 1.05, .1, -.005)], [.078, .088, .068, .068, .072], quan, n=11)
                L("da-nguoi", [(x * 1.05, .16, 0), (x * 1.05, .06, -.01)], [.034, .036], da, n=8)
                L("da-nguoi", [(x * 1.05, .042, -.05), (x * 1.05, .046, .0), (x * 1.1, .036, .09), (x * 1.12, .024, .15)], [.028, .038, .036, .014], da, (1, .62), 9)
                k.duong("nhua", [(x * 1.05, .008, -.075), (x * 1.05, .008, 0), (x * 1.1, .008, .1), (x * 1.12, .008, .16)], [.034, .042, .046, .02], 9, "#3b2f28", det=(1, .2))
    return k


def tat_ca():
    s = lambda *a, **t: (lambda: sap(*a, **t))
    n = lambda *a, **t: (lambda: nguoi(*a, **t))
    return {
        "do-vat/cho-que": [s("sap-rau-que", RAU, "#3a78a0"), s("sap-qua-que", QUA, "#c0452f"), s("sap-ca-que", CA, None), s("sap-hoa-que", HOA, "#3f8a5b"), ban_ghe_quan, quan_coc],
        "do-vat/duong-pho": [cot_dien, ghe_da, bang_tin, cot_co, cau_xi_mang],
        "do-vat/nong-cu": [gieng, lu],
        "do-vat/cong-trinh-do": [lambda: tuong_rao("rao-gach-que", "gach"), lambda: tuong_rao("rao-tre-que", "tre"), lambda: tuong_rao("rao-dam-but", "cay"), cong_nha],
        "vui-choi/cong-vien": [xich_du],
        "cay-coi/cay-lon": [lambda: cay_tan("cay-xoai-que", 5.6, 3.1, 3, 1150), lambda: cay_tan("cay-phuong-que", 6.6, 4.3, 1, 1300, .26, 1.1), lambda: cay_tan("cay-bang-que", 6.2, 3.2, 0, 1150, .22, .85), lambda: cay_tan("cay-da-que", 10.5, 7.4, 0, 3000, .85, .95, re=True)],
        "cay-coi/tre-dua-chuoi": [cay_dua, cay_cau, cay_chuoi, bui_tre],
        "cay-coi/bui-co": [bui_cay],
        "xe-co/xe-may-xe-dap": [xe_so, lambda: xe_so("xe-so-que-xanh", "#1f4a63"), xe_dap],
        "nhan-vat/lang-que": [n("co-ban-rau", "#7a4a78", "#1d1b1e", non=True, nu=True, cao=.95), n("chu-xe-om", "#4d6b86", "#3a3a40", ao_dai_tay=False), n("ba-ban-qua", "#8a5a3c", "#1b1a1c", "#6d6660", non=True, nu=True, cao=.93),
                              n("anh-tho", "#c9c3b4", "#2f3d52", ao_dai_tay=False, cao=1.02), n("hoc-sinh", "#f1f0ea", "#1f3350", nu=True, cao=.86, ao_dai_tay=False)],
    }
