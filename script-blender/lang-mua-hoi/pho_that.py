"""Bộ phận nhà phố kiểu thật: tường có lỗ cửa và vết mưa, cửa nhôm, chữ Việt, biển hộp đèn, mái ngói âm dương, mặt dựng kính.

Dùng chung: from pho_that import * (kèm luôn nhe và thu_vien)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nhe import *

VUA, SAN_XM, NHOM_TRANG, NHOM_DEN, SAT = "#ddd6c6", "#a39c8e", "#d3d3cd", "#3a3d3f", "#474c4d"
rgb = np.random.default_rng(21)  # riêng cho vết bẩn và đồ đạc, để không xáo màu các mẫu khác


# ===== BỘ PHẬN MẶT TIỀN =====
class Nha(Khoi):
    """Khoi gộp các chất liệu gần giống nhau, để cả toà nhà không quá 8 lần vẽ."""
    doi = {"nhua": "son", "kim-loai": "son", "vua-min": "voi"}

    def chat(self, ten, co=1.0, huong=None):
        return super().chat(self.doi.get(ten, ten), co, huong)


def thanh(k, c, x, y, z, w, h, d, **kw):
    """Thanh hộp cạnh sắc 12 tam giác: khung nhôm, song sắt, gờ xa mắt không cần vát."""
    return hop_nhe(k, c, x, y, z, w, h, d, day=True, tren=(1, 1), **kw)


def chu(k, s, x, y, z, cao, c, rong=None, ry=0, o="den", chat="kinh", day=0.0):
    """Chữ thật căn giữa tại (x, y, z), cao là chiều cao chữ hoa, rong là bề rộng tối đa. Bản xa thay bằng một vạch màu."""
    cv = bpy.data.curves.new("chu", "FONT")
    cv.body, cv.resolution_u, cv.align_x, cv.extrude = s, 2, "CENTER", day / 2
    ob = bpy.data.objects.new("chu", cv)
    me = ob.to_mesh()
    V = np.array([v.co for v in me.vertices])
    F = [list(p.vertices) for p in me.polygons]
    ob.to_mesh_clear()
    bpy.data.objects.remove(ob)
    bpy.data.curves.remove(cv)
    t = cao / .73
    ngang = min(1, rong / (np.ptp(V[:, 0]) * t)) if rong else 1
    giua = (V[:, 0].max() + V[:, 0].min()) / 2
    V = np.c_[(V[:, 0] - giua) * t * ngang, V[:, 1] * t - cao / 2, V[:, 2] + day / 2]
    if not day:
        F = [f for f in F if np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]])[2] > 0] or [f[::-1] for f in F]
    with k.tai(x, y, z, ry=ry), k.o(o), k.chat(chat):
        with k.chi("gan"):
            k.them(V, F, c)
        with k.chi("xa"):
            tam(k, c, 0, 0, .01, np.ptp(V[:, 0]) * .94, cao * .55)


def bien(k, s, x, y, z, w, h, c, c2="#f4ecd8", ry=0, vien="#b9bbb8", phu=None):
    """Biển hộp đèn: khung nhôm, mặt bạt, chữ thật."""
    with k.tai(x, y, z, ry=ry):
        with k.chat("son"):
            k.hop(vien, 0, 0, 0, w, h, .14, vat=.01)
            tam(k, np.array([mau(c) * .82] * 2 + [mau(c)] * 2), 0, 0, .074, w - .07, h - .07)
        chu(k, s, 0, h * (.09 if phu else 0), .08, h * (.42 if phu else .5), c2, w * .88)
        if phu:
            chu(k, phu, 0, -h * .32, .08, h * .15, c2, w * .7)


def vach(k, a, b, cao, y=0.0, lo=(), c="#ffffff", chat="voi", o="tuong", oc=.8, sau=.2, ban=.4, co=1.0, mx="#36444a", den=.15):
    """Tường chỉ có mặt ngoài (bên trái khi đi từ a sang b), lỗ cửa có má thụt vào. lo: (u0, u1, v0, v1).

    ban: vết bẩn nhuộm theo đỉnh: vệt mưa chảy từ đỉnh tường và mép bệ cửa, chân tường ẩm.
    Bản xa là tường trơn dán ô cửa phẳng màu mx, một phần (den) sáng đèn đêm, để không bị thủng khi rút gọn. Trả về dat(u, v, ra) và ry."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    L = float(np.linalg.norm(b - a))
    ry = math.atan2(-(b - a)[1], (b - a)[0])

    def chia_(moc):
        ra = [moc[0]]
        for p, q in zip(moc, moc[1:]):
            if q - p > .004:
                m = max(1, math.ceil((q - p) / oc))
                ra += [p + (q - p) * (i + 1) / m for i in range(m)]
        return np.array(ra)
    us = chia_(sorted({0.0, L, *[float(v) for q in lo for v in q[:2]]}))
    vs = chia_(sorted({0.0, float(cao), *[float(v) for q in lo for v in q[2:4]]}))
    U, V = np.meshgrid(us, vs, indexing="ij")
    vet = rgb.uniform(0, 1, len(us))[:, None] ** 1.6
    d = ban * (.55 * vet * np.exp(-(cao - V) / 1.6) + .5 * (.5 + .5 * vet) * np.exp(-V / .45) + .22 * rgb.uniform(0, 1, U.shape) ** 2)
    for u0, u1, v0, v1 in lo:
        if v0 > .3:
            for u in (u0, u1):
                d += ban * .4 * (np.abs(U - u) < .02) * (V <= v0 + .01) * np.exp(-(v0 - V) / .9)
    m = len(vs)
    trong = np.zeros((len(us) - 1, m - 1), bool)
    um, vm = (us[1:] + us[:-1]) / 2, (vs[1:] + vs[:-1]) / 2
    for u0, u1, v0, v1 in lo:
        trong |= ((um > u0) & (um < u1))[:, None] & ((vm > v0) & (vm < v1))[None]
    F = [[i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1] for i, j in zip(*np.nonzero(~trong))]
    C = np.outer(1 - np.clip(d, 0, .7), mau(c)) * np.array([1, .985, .95]) ** (d.ravel()[:, None] * 4)
    with k.tai(a[0], y, a[1], ry=ry), k.chat(chat, co), k.o(o):
        with k.chi("gan"):
            k.them(np.stack([U.ravel(), V.ravel(), np.zeros(U.size)], 1), F, C)
            Q = []
            for u0, u1, v0, v1 in lo:
                Q += [(u0, v0, 0), (u0, v0, -sau), (u0, v1, -sau), (u0, v1, 0), (u1, v0, -sau), (u1, v0, 0), (u1, v1, 0), (u1, v1, -sau), (u0, v1, 0), (u0, v1, -sau), (u1, v1, -sau), (u1, v1, 0)]
                Q += [(u0, v0, -sau), (u0, v0, 0), (u1, v0, 0), (u1, v0, -sau)]
            if Q:
                k.them(Q, [[4 * i + 3, 4 * i + 2, 4 * i + 1, 4 * i] for i in range(len(Q) // 4)], mau(c) * .9)
        with k.chi("xa"):
            # viền giữ bóng khe ở mép; hàng giữa lùi khỏi bệ và mái để không bắt bóng tối rồi loang ra cả tường
            le, lv, f = 1.2 if L > 10 else min(.4, L * .2), min(1.5, cao * .36), 1.12 - ban * .3
            k.them([(u, v, 0) for u in (0, le, L - le, L) for v in (0, lv, cao - lv, cao)], [[i * 4 + j, i * 4 + j + 4, i * 4 + j + 5, i * 4 + j + 1] for i in range(3) for j in range(3)], mau(c) * f)
    if lo:
        with k.tai(a[0], y, a[1], ry=ry), k.chat("kinh"), k.chi("xa"):
            chon = rgb.random(len(lo)) < den
            for oo, bat_ in (("goc", False), ("den", True)):
                Q = [p for (u0, u1, v0, v1), q in zip(lo, chon) if q == bat_ for p in ((u0, v0, .02), (u1, v0, .02), (u1, v1, .02), (u0, v1, .02))]
                if Q:
                    with k.o(oo):
                        k.them(Q, [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(len(Q) // 4)], mau(mx))
    t, n = (b - a) / L, np.array([-(b - a)[1], (b - a)[0]]) / L

    def dat(u, v, ra=0.0):
        q = a + t * u + n * ra
        return q[0], y + v, q[1]
    return dat, ry


KINH_TOI = ("#3b4d55", "#45585f", "#334349", "#4c6068")
REM = ("#b7ae9b", "#a99f94", "#8fa09b", "#b89f86")


def mau_kinh(rem=.35):
    """Bốn góc một ô kính: chân tối, trên hắt trời; có ô kéo rèm."""
    c = mau(REM[rgb.integers(4)]) * .62 if rgb.random() < rem else mau(KINH_TOI[rgb.integers(4)])
    return np.array([c * .72, c * .72, c * 1.3, c * 1.3])


def thanh_det(k, c, x, y, z, w, h, d):
    """Chỉ mặt trước của thanh khung."""
    tam(k, c, x, y, z + d / 2, w, h)


def o_cua(k, x, y, z, w, h, ry=0.0, cot=2, hang=1, c=NHOM_TRANG, sau=.13, sang=.12, rem=.35, song=False, t=.05, be=None, gon=False):
    """Cửa sổ khung nhôm nhẹ trong lỗ w x h, (x, y, z) là tâm lỗ ở mặt ngoài tường. hang=2: có ô thoáng trên.
    gon: khung chỉ có mặt trước, cho nhà cao tầng nhiều cửa."""
    thanh = thanh_det if gon else globals()["thanh"]
    with k.tai(x, y, z, ry=ry), k.chi("gan"):
        moc = [-h / 2, h / 2] if hang == 1 else [-h / 2, h * .24, h / 2]
        with k.chat("kinh"), k.o("den" if rgb.random() < sang else "goc"):
            for i in range(cot):
                C = mau_kinh(rem)
                for p, q in zip(moc, moc[1:]):
                    tam(k, C, -w / 2 + (i + .5) * w / cot, (p + q) / 2, -sau, w / cot, q - p)
        with k.chat("son"):
            for s in (1, -1):
                thanh(k, c, s * (w / 2 - t / 2), 0, -sau + .03, t, h, .06)
                thanh(k, c, 0, s * (h / 2 - t / 2), -sau + .03, w - t * 2, t, .06)
            for i in range(1, cot):
                thanh(k, c, -w / 2 + i * w / cot, 0, -sau + .03, t, h - t * 2, .05)
            for v in moc[1:-1]:
                thanh(k, c, 0, v, -sau + .03, w - t * 2, t, .05)
            if song:
                with k.chi("gan"):
                    n = round(w / .14)
                    for i in range(n):
                        thanh(k, SAT, -w / 2 + (i + .5) * w / n, 0, -.03, .014, h, .014)
                    for v in (-.3, .3):
                        thanh(k, SAT, 0, v * h, -.03, w, .02, .012)
        if be:
            with k.chat("be-tong"):
                k.hop(be, 0, -h / 2 - .03, .05, w + .14, .06, .16, vat=.01)


def cua_van(k, x, y, z, w, h, canh=2, c="#5b3a26", chat="go-tron", ry=0.0, kinh=0.0, chop=False):
    """Cửa gỗ pa nô nhẹ mặt: mỗi cánh hai đố dọc, ba đố ngang, ván thụt. chop: nửa trên là nan chớp; kinh: phần trên lắp kính."""
    b = w / canh
    with k.tai(x, y, z, ry=ry), k.chi("gan"):
        for i in range(canh):
            cx, m = -w / 2 + (i + .5) * b, mau(c) * rgb.uniform(.85, 1.1)
            with k.chat(chat):
                for s in (1, -1):
                    thanh(k, m, cx + s * (b / 2 - .05), h / 2, 0, .085, h - .01, .05)
                for v, t in ((.1, .18), (h * .48, .1), (h - .06, .11)):
                    thanh(k, m, cx, v, 0, b - .17, t, .05)
                tam(k, m * .8, cx, h * .25, .008, b - .17, h * .46)
                if chop:
                    for j in range(12):
                        thanh(k, m, cx, h * .53 + (j + .5) * h * .43 / 12, 0, b - .18, .07, .012, rx=.6)
                elif not kinh:
                    tam(k, m * .8, cx, h * .73, .008, b - .17, h * .5)
                    with k.chi("gan"):
                        for v in (.25, .73):
                            thanh(k, m * .95, cx, h * v, .012, b - .3, h * .46 - .2, .016)
            if kinh:
                with k.chat("kinh"), k.o("den" if rgb.random() < .35 else "goc"):
                    tam(k, mau_kinh(.2), cx, h * .73, .0, b - .17, h * .5)
                with k.chat(chat):
                    thanh(k, m, cx, h * .73, .01, b - .17, .03, .025)
            with k.chat("son"), k.chi("gan"):
                q = cx + (b / 2 - .05) * (1 if i % 2 == 0 else -1)
                k.vanh("#8d7a4c", q, 1.05, .035, .035, .006, rx=math.pi / 2, canh=10, ngang=4)


def cuc_nong(k, x, y, z, ry=0.0, gon=False):
    """Cục nóng máy lạnh treo tường, bản ít mặt. gon: chỉ thùng và mặt quạt."""
    with k.tai(x, y, z, ry=ry), k.chat("son"):
        c = ("#cfcdc3", "#c5c4bb", "#d5d3ca")[rgb.integers(3)]
        (thanh if gon else hop_nhe)(k, c, 0, .28, .24, .8, .55, .3)
        for r, zz, cc in ((.21, .393, "#8d8f8b"), (.19, .396, "#303334"), (.05, .399, "#8d8f8b")):
            a = np.linspace(0, TAU, 9 if gon else 16, endpoint=False)
            k.them(np.c_[-.12 + np.cos(a) * r, .28 + np.sin(a) * r, np.full(len(a), zz)], [list(range(len(a)))], cc)
        with k.chi("gan"):
            for s in (1, -1):
                thanh(k, "#6a6c69", s * .3, -.02, .2, .035, .035, .4)
            if not gon:
                for i in range(6):
                    thanh(k, "#a7a9a4", -.12, .13 + i * .06, .402, .38, .006, .006)
                k.ong("#cfcabb", [(.34, .08, .2), (.42, -.1, .1), (.42, -.75, .03)], .02, 5)


def hoc(k, x, y, z, w, h, sau, c="#cfc8b8", san="#8c8478", chat="be-tong", nu=4, nv=3):
    """Hốc nhìn vào trong nhà: (x, y, z) giữa mép dưới ở mặt tường; năm mặt quay vào lòng."""
    X = w / 2
    with k.tai(x, y, z), k.chat(chat), k.chi("gan"):
        P = lambda a, b, cc: k.them(np.array([[(1 - u) * (1 - v) * np.array(a[0]) + u * (1 - v) * np.array(a[1]) + u * v * np.array(a[2]) + (1 - u) * v * np.array(a[3]) for v in np.linspace(0, 1, nv + 1)] for u in np.linspace(0, 1, nu + 1)]).reshape(-1, 3), [[i * (nv + 1) + j, (i + 1) * (nv + 1) + j, (i + 1) * (nv + 1) + j + 1, i * (nv + 1) + j + 1] for i in range(nu) for j in range(nv)], cc)
        P([(-X, 0, -sau), (X, 0, -sau), (X, h, -sau), (-X, h, -sau)], 0, c)
        P([(-X, 0, 0), (-X, 0, -sau), (-X, h, -sau), (-X, h, 0)], 0, c)
        P([(X, 0, -sau), (X, 0, 0), (X, h, 0), (X, h, -sau)], 0, c)
        P([(-X, 0, 0), (X, 0, 0), (X, 0, -sau), (-X, 0, -sau)], 0, san)
        P([(-X, h, -sau), (X, h, -sau), (X, h, 0), (-X, h, 0)], 0, c)


def chau_cay(k, x, y, z, cao=.7, n=16, c="#8f5a42"):
    """Chậu cây cảnh ban công."""
    with k.chat("be-tong"):
        k.tien(c, [(y, .1), (y + .2, .14), (y + .23, .15)], 6, tam=(x, z))
    with k.chat("la-xanh"):
        for i in range(n):
            a = i * 2.4
            k.la("#33502a", (x, y + .2, z), (math.cos(a), 1.8 - i * .09, math.sin(a)), cao * rgb.uniform(.7, 1.1), .1, "#6f9145", .5, dot=2)


def tan_la(k, x, y, z, rx, ry, rz, n, dai=.2, c="#34502a", c2="#688a42", hoa=None, ty=.5):
    """Lùm lá rời trong khối bầu dục; hoa: màu cánh, ty: tỉ lệ hoa. Bản xa thay bằng khối đặc."""
    with k.chat("la-xanh"):
        with k.chi("gan"):
            for i in range(n):
                p = rgb.normal(size=3)
                p /= np.linalg.norm(p)
                la_hoa = hoa and rgb.random() < ty
                h = p + rgb.normal(size=3) * .5
                k.la(hoa if la_hoa else c, (x + p[0] * rx * .8, y + p[1] * ry * .8, z + p[2] * rz * .8), tuple(h), dai * rgb.uniform(.7, 1.2), dai * .5, hoa if la_hoa else c2, .4, dot=2)
        with k.chi("xa"):
            k.cau(hoa if hoa and ty > .3 else c2, x, y, z, rx, ry, rz, muc=1)


def doc_ngoi(k, x0, x1, duoi, tren, cot=.26, hang=12, c="#8a5a42", o="goc", go=.06, reu=.45, vien="#8d8474", chat="dat-nung", mep="#6b4a34"):
    """Một dốc mái lợp ngói âm dương. duoi, tren: (y, z) của giọt nước và nóc. Hàng ngói so le, mỗi viên một sắc, khe đọng rêu."""
    n = max(3, round((x1 - x0) / cot))
    us = np.concatenate([[(i + f) / n for f in (0, .3, .7)] for i in range(n)] + [[1.0]])
    g = np.concatenate([[0, 1, 1]] * n + [[0]])  # mỗi viên ba mặt cong
    s = 1 if duoi[1] > tren[1] else -1
    us = us if s > 0 else 1 - us
    d = np.array([tren[0] - duoi[0], tren[1] - duoi[1]], float)
    P = lambda t, nang: np.stack([x0 + us * (x1 - x0), duoi[0] + d[0] * t + nang, np.full(len(us), duoi[1] + d[1] * t)], 1)
    V, C = [], []
    for i, t in enumerate(np.linspace(0, 1, hang + 1)):
        for b in ((0, 1) if 0 < i < hang else (0,)):
            V.append(P(t, g * (go + (.03 if b or i == 0 else 0))))
            vien_ = np.append(np.repeat(rgb.uniform(.72, 1.15, n), 3), 1)[:, None]
            r = np.clip(reu * (1 - g * .7) * rgb.uniform(.2, 1, len(us)) * (1.15 - .5 * t), 0, 1)[:, None]
            C.append(np.outer(.6 + .4 * g, mau(c)) * vien_ * (1 - r) + r * mau("#4b4a36"))
    m, L = len(V), len(us)
    # hàng chẵn là mặt ngói; đầu mỗi viên chỉ bịt một miếng hình thang, phần thấp hơn đã bị viên dưới che
    F = [[a * L + j, a * L + j + 1, (a + 1) * L + j + 1, (a + 1) * L + j] for a in range(0, m - 1, 2) for j in range(L - 1)]
    dau = [a * L + j + q for a in range(2, m, 2) for j in range(0, L - 1, 3) for q in range(4)]
    F += [[m * L + i, m * L + i + 3, m * L + i + 2, m * L + i + 1] for i in range(0, len(dau), 4)]
    V, C = np.concatenate(V), np.concatenate(C)
    V, C = np.concatenate([V, V[dau]]), np.concatenate([C, C[dau] * .62])
    lay = [r * L + int(j) for r in (0, m // 2, m - 1) for j in np.linspace(2, L - 3, 5).round()]
    Vx = np.concatenate([P(t, g * 0 + go * .8)[np.linspace(0, L - 1, 5).astype(int)] for t in (0, .5, 1)])
    with k.chat(chat), k.o(o):
        k.them(V, F, C, nhe=(Vx, [[a * 5 + j, a * 5 + j + 1, a * 5 + j + 6, a * 5 + j + 5] for a in range(2) for j in range(4)], lay))
        with k.chi("gan"):
            A, B = P(0, g * (go + .03)), P(0, g * 0 - .05)[::3]
            k.them(np.concatenate([A, B]), [[L + j, L + j + 1, 3 * j + 3, 3 * j] for j in range(n)] + [[3 * j, 3 * j + 3, 3 * j + 2, 3 * j + 1] for j in range(n)], mau(c) * .5)
        for x in (x0, x1):  # bờ chảy hai đầu hồi
            k.ong(vien, [(x, duoi[0] + .06, duoi[1]), (x, tren[0] + .06, tren[1])], .08, 6)
    with k.chat("go-tron" if chat == "dat-nung" else "son"):
        V = [(x, yy - .07, zz) for x in np.linspace(x0, x1, 8) for yy, zz in (duoi, tren)]
        k.them(V, [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2][::s] for i in range(7)], mau(mep) * .8)


def mai_hai_doc(k, W, D, y, h, nho=.35, cot=.28, hang=11, c="#8a5a42", vien="#8d8474", hoi="tuong", ban=.5, **kw):
    """Mái hai dốc nóc dọc trục x, có tường hồi loang vệt mưa."""
    Z = D / 2 + nho
    dy = -nho * h / (D / 2)
    for s in (1, -1):
        doc_ngoi(k, -W / 2 - nho, W / 2 + nho, (y + dy, s * Z), (y + h, 0), cot, hang, c, vien=vien, **kw)
        with k.o(hoi), k.chat("voi"):
            t = np.linspace(-1, 1, 13)
            V = np.concatenate([np.stack([np.full(13, s * W / 2), y - .02 + (h - .04) * (1 - np.abs(t)) * q, -s * t * D / 2], 1) for q in (0, .5, 1)])
            f = 1 - np.concatenate([ban * q * rgb.uniform(.1, .9, 13) for q in (.4, .7, 1)])
            k.them(V, [[a * 13 + j, a * 13 + j + 1, a * 13 + j + 14, a * 13 + j + 13] for a in range(2) for j in range(12)], np.outer(f, (1, 1, 1)), nhe=(V[[0, 12, 32]], [[0, 1, 2]], [18, 20, 19]))
    with k.chat("dat-nung"):
        k.hop(vien, 0, y + h + .06, 0, W + nho * 2, .22, .26, vat=.05)

def bat_che(k, z, w, c, c2):
    """Mái bạt kẻ sọc căng trên khung sắt, diềm lượn trước."""
    n, r = 14, 5
    with k.chat("son"):
        for i in range(n):
            x0, x1 = -w / 2 + i * w / n, -w / 2 + (i + 1) * w / n
            m = mau(c if i % 2 else c2)
            t = np.linspace(0, 1, r)
            P = [(x, 2.55 - .4 * q - .05 * math.sin(math.pi * q), z + .06 + 1.27 * q) for q in t for x in (x0, x1)]
            P += [(x0, 2.0, z + 1.34), (x1, 2.0, z + 1.34)]
            f = np.repeat(np.r_[.62, np.linspace(.8, 1, r - 1), .9], 2)[:, None]
            k.them(P, [[2 * j + 2, 2 * j + 3, 2 * j + 1, 2 * j] for j in range(r)], m * f)
            k.them(np.array(P) - (0, .012, .004), [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(r)], m * .45)
        for x in (-w / 2, 0, w / 2):
            thanh(k, SAT, x, 2.32, z + .7, .025, .025, 1.36, rx=.31)
        thanh(k, SAT, 0, 2.12, z + 1.32, w, .03, .03)

# ===== BỘ PHẬN NHÀ CAO TẦNG =====
def lat(k, Q, C):
    """Nhiều tấm bốn góc một lượt; C: màu tuyến tính từng góc (n, 4, 3)."""
    if len(Q):
        k.them(np.reshape(Q, (-1, 3)), [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(len(Q))], np.reshape(C, (-1, 3)))


def bon_mat(W, D, mat=(0, 1, 2, 3)):
    """(ry, bề rộng mặt, khoảng ra tới mặt) của các mặt khối hộp."""
    return [(m * math.pi / 2, (W, D)[m % 2], (D, W)[m % 2] / 2) for m in mat]


def vach_kinh(k, W, D, y0, y1, cot, tang, cot_ben=None, c=NHOM_TRANG, ngang=True, doc=.12, ran=.28, sang=.1, trong=None, mat=(0, 1, 2, 3)):
    """Mặt dựng kính: mỗi tầng một dải kính nhìn và một dải kính mờ che sàn (ran), nan nhôm nổi. Từng ô lệch sắc, lệch mặt một chút như thật."""
    hf = (y1 - y0) / tang
    for i, (ry, L, xa) in enumerate(bon_mat(W, D, mat)):
        n = cot if i % 2 == 0 else cot_ben or cot
        b, Q, C, QD, CD = L / n, [], [], [], []
        with k.tai(0, 0, 0, ry=ry):
            for t in range(tang):
                for j in range(n):
                    x0, x1, ya = -L / 2 + j * b, -L / 2 + (j + 1) * b, y0 + t * hf
                    r = rgb.uniform(-.02, .02, 4)
                    f = .8 + .5 * (t + .5) / tang
                    m = mau_kinh(.12) * f * rgb.uniform(.9, 1.35)
                    if trong is not None:
                        m = m * .5 + mau(trong) * .5 * f * rgb.uniform(.85, 1.15)
                    q = [(x0, ya + hf * ran, xa + r[0]), (x1, ya + hf * ran, xa + r[1]), (x1, ya + hf, xa + r[2]), (x0, ya + hf, xa + r[3])]
                    if rgb.random() < sang:
                        QD.append(q), CD.append(m)
                    else:
                        Q.append(q), C.append(m)
                    if ran:
                        Q.append([(x0, ya, xa), (x1, ya, xa), (x1, ya + hf * ran, xa), (x0, ya + hf * ran, xa)])
                        C.append(np.array([mau("#6d858d" if trong else "#5f7278") * f * .85] * 4))
            with k.chat("kinh"):
                lat(k, Q, C)
                with k.o("den"):
                    lat(k, QD, CD)
            with k.chat("son"):
                for j in range(0, n + 1):
                    thanh(k, c, -L / 2 + j * b, (y0 + y1) / 2, xa + doc / 2, .07, y1 - y0, doc)
                if ngang:
                    for t in range(tang):
                        for v in ((0, ran) if ran else (0,)):
                            thanh(k, c, 0, y0 + (t + v) * hf, xa + .03, L, .06, .06)


def may_mai(k, x, y, z, ry=0.0):
    """Dàn giải nhiệt trên nóc: thùng tôn có lam gió, hai quạt."""
    with k.tai(x, y, z, ry=ry), k.chat("son"):
        k.hop("#a9ada9", 0, .95, 0, 2.6, 1.5, 1.5, vat=.02)
        for s in (1, -1):
            for i in range(6):
                thanh(k, "#6f7472", 0, .4 + i * .2, s * .77, 2.3, .06, .04)
            k.tru("#8c918e", s * .65, 1.8, 0, .5, .52, .25, 8)
            k.tru("#33383a", s * .65, 1.925, 0, .44, .44, .02, 8)
            thanh(k, "#5d605e", s * 1.0, .1, 0, .1, .2, 1.4)


def noc_nha(k, W, D, y, cao=1.0, c=VUA, san="#8d8578"):
    """Tường chắn mái có nắp, sàn mái, ống thông hơi."""
    with k.chat("be-tong"), k.chi("xa"):  # đặt cao hơn mép tường để góc không dính bóng khe
        for s in (1, -1):
            thanh(k, c, 0, y + cao / 2 + .1, s * (D / 2 - .12), W, cao, .24)
            thanh(k, c, s * (W / 2 - .12), y + cao / 2 + .1, 0, .24, cao, D - .48)
        thanh(k, san, 0, y + .1, 0, W - .3, .2, D - .3)
    with k.chat("be-tong"), k.chi("gan"):
        k.hop(san, 0, y + .03, 0, W - .2, .06, D - .2, vat=.01)
        for s in (1, -1):
            k.hop(c, 0, y + cao / 2, s * (D / 2 - .12), W, cao, .24, vat=.02).hop(c, s * (W / 2 - .12), y + cao / 2, 0, .24, cao, D - .48, vat=.02)
            k.hop(tron(c, "#6f695e", .3), 0, y + cao + .04, s * (D / 2 - .12), W + .1, .08, .34, vat=.015).hop(tron(c, "#6f695e", .3), s * (W / 2 - .12), y + cao + .04, 0, .34, .08, D - .4, vat=.015)
    with k.chat("son"):
        for i in range(5):
            x, z = rgb.uniform(-W / 2 + 1, W / 2 - 1), rgb.uniform(-D / 2 + 1, D / 2 - 1)
            k.tru("#8b8d89", x, y + .35, z, .09, .09, .7, 6).tru("#77796f", x, y + .72, z, .15, .15, .08, 6)
