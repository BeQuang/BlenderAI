"""Bộ phận nhà dùng chung cho các script nhà cửa: tường có lỗ, cửa sổ thụt vào tường, cửa đi, ban công, máy lạnh, ống nước.

Toạ độ như thu_vien: mặt tiền nhìn về +z. Mọi hàm nhận `k` (Khoi) trước tiên và tự đặt chất liệu.
"""
from nhe import *

GO_CU, GO_NAU, SAT_SON, NHOM, XI_MANG = "#6b4a32", "#4e3524", "#3c4442", "#a9adac", "#a39d90"


def tuong(k, a, b, cao, day=.2, y=0.0, lo=(), c="#ffffff", chat="voi", o="goc", oc=.7, noi=True):
    """Tường từ a tới b (x, z); đi từ a sang b thì mặt ngoài ở bên TRÁI, nên mặt tiền viết a = (-X, z), b = (X, z).

    lo: các lỗ cửa (u0, u1, y0, y1), u tính từ a, y tính từ chân tường. oc: cỡ ô lưới để bóng khe mềm.
    Trả về hàm dat(u, v, ra=0) cho vị trí trên tường, và góc ry để đặt cửa."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    L = float(np.linalg.norm(b - a))
    ry, day_ = math.atan2(-(b - a)[1], (b - a)[0]), day / 2 - .003 if noi else 0.0  # nối dài hai đầu cho kín góc nhà

    def chia_(moc):
        ra = [moc[0]]
        for p, q in zip(moc, moc[1:]):
            m = max(1, math.ceil((q - p) / oc))
            ra += [p + (q - p) * (i + 1) / m for i in range(m)]
        return ra
    us = chia_(sorted({-day_, L + day_, *[float(v) for q in lo for v in q[:2]]}))
    vs = chia_(sorted({0.0, float(cao), *[float(v) for q in lo for v in q[2:4]]}))
    trong = lambda u, v: any(q[0] < u < q[1] and q[2] < v < q[3] for q in lo)
    with k.tai(a[0], y, a[1], ry=ry), k.chat(chat), k.o(o):
        for ra in (1, -1):
            V = [(u, v, ra * day / 2) for u in us for v in vs]
            m, F = len(vs), []
            for i in range(len(us) - 1):
                for j in range(m - 1):
                    if not trong((us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2):
                        F.append([i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1][::ra])
            k.them(V, F, c)
        h = day / 2
        for u0, u1, v0, v1 in [q[:4] for q in lo]:  # bốn mặt trong của lỗ
            canh = [[(u0, v0, h), (u0, v0, -h), (u0, v1, -h), (u0, v1, h)], [(u1, v0, -h), (u1, v0, h), (u1, v1, h), (u1, v1, -h)], [(u0, v1, h), (u0, v1, -h), (u1, v1, -h), (u1, v1, h)]]
            if v0 > .01:
                canh.append([(u0, v0, -h), (u0, v0, h), (u1, v0, h), (u1, v0, -h)])
            for V in canh:
                k.them(V, [[3, 2, 1, 0]], c)
        k.them([(-day_, cao, h), (L + day_, cao, h), (L + day_, cao, -h), (-day_, cao, -h)], [[0, 1, 2, 3]], c)
        for u in (-day_, L + day_):
            V = [(u, 0, -h), (u, 0, h), (u, cao, h), (u, cao, -h)]
            k.them(V, [[0, 1, 2, 3]] if u < L / 2 else [[3, 2, 1, 0]], c)
    t, n = (b - a) / L, np.array([-(b - a)[1], (b - a)[0]]) / L

    def dat(u, v, ra=0.0):
        q = a + t * u + n * ra
        return q[0], y + v, q[1]
    return dat, ry


def cua_so(k, x, y, z, w, h, ry=0.0, canh=2, c=SAT_SON, chat="son", song=False, chop=None, nguong=True, sang=.5, hang=2, sau=.05):
    """Cửa sổ đặt trong lỗ w x h, (x, y, z) là tâm lỗ ở giữa bề dày tường. canh: số cánh; hang: số ô kính dọc mỗi cánh.

    song: song sắt trước cửa. chop: màu cánh chớp gỗ mở ra hai bên. nguong: bệ cửa xi măng."""
    with k.tai(x, y, z, ry=ry):
        with k.chat("kinh"), k.o("den" if rng.random() < sang else "goc"):
            tam(k, KINH[2], 0, 0, -sau, w, h)
        with k.chat(chat):
            t = .05
            for s in (1, -1):
                k.hop(c, s * (w / 2 - t / 2), 0, -sau + .02, t, h, .07, vat=.006).hop(c, 0, s * (h / 2 - t / 2), -sau + .02, w - t * 2, t, .07, vat=.006)
            b = (w - t * 2) / canh
            for i in range(canh):
                cx = -w / 2 + t + (i + .5) * b
                for s in (1, -1):
                    k.hop(c, cx + s * (b / 2 - .02), 0, -sau + .03, .036, h - t * 2, .045, vat=.005)
                with k.chi("gan"):
                    for j in range(1, hang):
                        k.hop(c, cx, -h / 2 + t + j * (h - t * 2) / hang, -sau + .03, b - .08, .026, .035, vat=.004)
        if song:
            with k.chat("kim-loai"), k.chi("gan"):
                m = max(3, round(w / .13))
                for i in range(m):
                    k.ong("#5d625f", [(-w / 2 + (i + .5) * w / m, -h / 2, .07), (-w / 2 + (i + .5) * w / m, h / 2, .07)], .008, 5)
                for j in (-.28, .28):
                    k.hop("#5d625f", 0, h * j, .07, w, .025, .012, vat=.002)
        if chop:
            with k.chat("go"):
                for s in (1, -1):
                    with k.tai(s * w / 2, 0, .12, ry=s * .22):
                        q = w / 2
                        for e in (0, 1):
                            k.hop(chop, s * (.03 + e * (q - .06)), 0, 0, .06, h, .035, vat=.005)
                            k.hop(chop, s * q / 2, (e - .5) * (h - .07), 0, q - .12, .07, .035, vat=.005)
                        m = max(5, round(h / .085))
                        for j in range(m):
                            k.hop(chop, s * q / 2, -h / 2 + .09 + (j + .5) * (h - .18) / m, 0, q - .11, .062, .01, rx=.55, vat=.002)
        if nguong:
            with k.chat("be-tong"):
                k.hop(XI_MANG, 0, -h / 2 - .035, .14, w + .16, .07, .2, vat=.012)


def cua_di(k, x, y, z, w, h, ry=0.0, canh=2, c=GO_NAU, chat="go", kinh=.0, o="goc", khung=None, sau=.03):
    """Cửa đi trong lỗ w x h, (x, y, z) là giữa mép dưới. Mỗi cánh có nẹp, ván thụt, tay nắm. kinh: phần trên lắp kính (0..1)."""
    with k.tai(x, y, z, ry=ry):
        with k.chat(chat):
            for s in (1, -1):
                k.hop(khung or c, s * (w / 2 - .03), h / 2, -sau, .06, h, .13, vat=.006)
            k.hop(khung or c, 0, h - .03, -sau, w - .12, .06, .13, vat=.006)
        b, cao = (w - .12) / canh, h - .06
        for i in range(canh):
            cx = -w / 2 + .06 + (i + .5) * b
            hk = cao * kinh
            with k.chat(chat), k.o(o):
                for s in (1, -1):
                    k.hop(c, cx + s * (b / 2 - .055), cao / 2, -sau, .1, cao - .01, .045, vat=.006)
                for yy, t in ((.09, .17), (cao - .055, .1), (cao - hk - .05 if hk else cao * .45, .1)):
                    k.hop(c, cx, yy, -sau, b - .2, t, .045, vat=.006)
                k.hop(c, cx, (cao - hk) / 2, -sau - .008, b - .19, cao - hk - .1, .018, vat=.003)
            if hk:
                with k.chat("kinh"):
                    tam(k, KINH[2], cx, cao - hk / 2, -sau, b - .19, hk - .02)
            with k.chat("thep"), k.chi("gan"):
                q = cx + (b / 2 - .06) * (1 if i < canh / 2 else -1) * (1 if canh > 1 else 1)
                k.hop("#b9a878", q, 1.0, -sau + .03, .035, .16, .012, vat=.004).ong("#b9a878", [(q, 1.02, -sau + .03), (q, 1.02, -sau + .075), (q - .09 * (1 if i < canh / 2 else -1), 1.02, -sau + .078)], .009, 6)


def cua_cuon(k, x, y, z, w, h, ry=0.0, c="#8d9594", mo=0.0):
    """Cửa cuốn sắt nhà phố. mo: phần đã kéo lên (0..1)."""
    with k.tai(x, y, z, ry=ry), k.chat("kim-loai"):
        k.hop(c, 0, h - .14, .02, w, .28, .26, vat=.02)
        for s in (1, -1):
            k.hop(c, s * (w / 2 - .03), h / 2, .02, .06, h, .08, vat=.005)
        y0 = (h - .28) * mo
        n = max(1, round((h - .28 - y0) / .09))
        d = (h - .28 - y0) / n
        V, F = [], []
        for i in range(n):
            for v, ra in ((0, 0), (.25, .022), (.75, .022), (1, 0)):
                V += [(-w / 2 + .06, y0 + (i + v) * d, ra), (w / 2 - .06, y0 + (i + v) * d, ra)]
        for i in range(len(V) // 2 - 1):
            F.append([2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2])
        k.them(V, F, c)
        k.hop(c, 0, y0 + .03, .01, w - .12, .06, .05, vat=.005)


def lan_can(k, a, b, cao=.95, y=0.0, kieu="sat", c="#39403f"):
    """Lan can từ a tới b (x, z). kieu: "sat" song đứng có hoa, "kinh" tấm kính, "con-tien" trụ tiện xi măng."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    L = float(np.linalg.norm(b - a))
    with k.tai(a[0], y, a[1], ry=math.atan2(-(b - a)[1], (b - a)[0])):
        if kieu == "con-tien":
            with k.chat("voi"):
                k.hop(c, L / 2, cao - .05, 0, L, .1, .2, vat=.015).hop(c, L / 2, .05, 0, L, .1, .2, vat=.015)
                n = max(2, round(L / .22))
                for i in range(n):
                    k.tien(c, [(.1, .055), (.16, .06), (.2, .035), (.34, .07), (cao * .55, .045), (cao - .2, .032), (cao - .16, .055), (cao - .1, .055)], 8, dau=False, tam=((i + .5) * L / n, 0))
            return
        with k.chat("son"):
            k.hop(c, L / 2, cao, 0, L, .045, .06, vat=.01)
            for u in np.linspace(0, L, max(2, round(L / 1.4) + 1)):
                k.hop(c, u, cao / 2, 0, .04, cao, .04, vat=.004)
            if kieu == "sat":
                k.hop(c, L / 2, .1, 0, L, .025, .025, vat=.003)
                n = max(2, round(L / .12))
                for i in range(1, n):
                    k.hop(c, i * L / n, cao / 2 + .05, 0, .014, cao - .1, .014, vat=.002)
                with k.chi("gan"):
                    for i in range(max(1, round(L / .5))):
                        k.vanh(c, (i + .5) * L / max(1, round(L / .5)), cao * .5, 0, .085, .008, rx=math.pi / 2, canh=12, ngang=4)
        if kieu == "kinh":
            with k.chat("kinh"):
                k.hop("#7fa0a8", L / 2, cao / 2, 0, L - .06, cao - .14, .012, vat=.002)


def may_lanh(k, x, y, z, ry=0.0):
    """Cục nóng máy lạnh trên giá sắt."""
    with k.tai(x, y, z, ry=ry):
        with k.chat("son"):
            k.hop("#d9d8d0", 0, .3, .2, .82, .56, .3, vat=.02)
        with k.chat("nhua"):
            k.vanh("#8b8d8a", -.12, .3, .352, .2, .012, rx=math.pi / 2, canh=18, ngang=4)
            with k.tai(-.12, .3, .353, rx=math.pi / 2):
                k.tru("#2b2d2e", 0, 0, 0, .19, .19, .006, 16)
        with k.chi("gan"), k.chat("nhua"):
            for i in range(5):
                k.vanh("#a9aba7", -.12, .3, .358, .04 + i * .035, .003, rx=math.pi / 2, canh=16, ngang=3)
            k.ong("#cfcabb", [(.3, .06, .2), (.36, -.15, .1), (.36, -.7, .03)], .02, 6)
        with k.chat("kim-loai"):
            for s in (1, -1):
                k.hop("#6d6f6b", s * .3, 0, .18, .035, .035, .4, vat=.004)


def ong_nuoc(k, x, z, y0, y1, r=.045, c="#a8a79c"):
    with k.chat("nhua"):
        k.ong(c, [(x, y0 + .12, z + .06), (x, y0 + .2, z), (x, y1, z)], r, 8)
        with k.chi("gan"):
            for y in np.arange(y0 + 1, y1, 1.6):
                k.vanh(c, x, y, z, r + .004, .009, canh=10, ngang=4)


def bon_nuoc(k, x, y, z, ry=0.0):
    """Bồn nước inox nằm trên mái."""
    with k.tai(x, y, z, ry=ry):
        with k.chat("thep"), k.tai(0, .95, 0, rz=math.pi / 2):
            k.tien("#c3c7c8", [(-.72, .12), (-.68, .36), (-.6, .45), (-.3, .455), (-.28, .47), (-.25, .455), (.25, .455), (.28, .47), (.3, .455), (.6, .45), (.68, .36), (.72, .12)], 14)
        with k.chat("kim-loai"):
            for s in (1, -1):
                for q in (1, -1):
                    k.hop("#777a77", s * .45, .28, q * .3, .05, .56, .05, vat=.005)
                k.hop("#777a77", s * .45, .52, 0, .05, .05, .7, vat=.005)


def mang_dien(k, x, y, z, w=.36, h=.5):
    """Tủ điện, đồng hồ điện gắn tường."""
    with k.chat("son"), k.chi("gan"):
        k.hop("#8f9692", x, y, z + .06, w, h, .12, vat=.012).hop("#c9ccc6", x, y + h * .16, z + .125, w * .6, h * .3, .012, vat=.004)
