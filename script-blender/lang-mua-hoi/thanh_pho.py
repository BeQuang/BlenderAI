"""Phố Thị và Phố Cổ: nhà ống, cao ốc, chợ lớn, nhà thờ, công trình, đồ ngoài đường. Xuất thanh-pho.glb."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kien_truc import bon_nuoc, cua_cuon, cua_di, lan_can, ong_nuoc
from nhe import *

don_canh()
mac_dinh(mau_o={"mau": "#8d2f2a", "tuong": "#d9c49a"}, nau="go-tron", be="voi", trang="voi", xam="be-tong", do="dat-nung", vang="voi", xanh_la="son", xanh="son")
TR, XAM, DA = "#f7f2e6", "#8d949a", "#bdb5a6"
VUA, SAN_XM, NHOM_TRANG, NHOM_DEN, SAT = "#ddd6c6", "#a39c8e", "#d3d3cd", "#3a3d3f", "#474c4d"
rgb = np.random.default_rng(21)  # riêng cho vết bẩn và đồ đạc, để không xáo màu các mẫu khác


def bien_hieu(k, x, y, z, w, h, c, c2="#fff6dc", ry=0, chu=5):
    hop_nhe(k, c, x, y, z, w, h, .14, ry=ry, day=True)
    with k.tai(x, y, z, ry=ry), k.o("den"):
        n = max(2, int(w / h * 1.4))
        for i in range(n):
            tam(k, c2, -w * .42 + (i + .5) * w * .84 / n, 0, .08, w * .84 / n * .62, h * .5)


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
    us = np.concatenate([[(i + f) / n for f in (0, .28, .5, .72)] for i in range(n)] + [[1.0]])
    g = np.concatenate([[0, .7, 1, .7]] * n + [[0]])
    s = 1 if duoi[1] > tren[1] else -1
    us = us if s > 0 else 1 - us
    d = np.array([tren[0] - duoi[0], tren[1] - duoi[1]], float)
    P = lambda t, nang: np.stack([x0 + us * (x1 - x0), duoi[0] + d[0] * t + nang, np.full(len(us), duoi[1] + d[1] * t)], 1)
    V, C = [], []
    for i, t in enumerate(np.linspace(0, 1, hang + 1)):
        for b in ((0, 1) if 0 < i < hang else (0,)):
            V.append(P(t, g * go + (.03 if b or i == 0 else 0)))
            vien_ = np.append(np.repeat(rgb.uniform(.72, 1.15, n), 4), 1)[:, None]
            r = np.clip(reu * (1 - g * .7) * rgb.uniform(.2, 1, len(us)) * (1.15 - .5 * t), 0, 1)[:, None]
            C.append(np.outer(.6 + .4 * g, mau(c)) * vien_ * (1 - r) + r * mau("#4b4a36"))
    m, L = len(V), len(us)
    F = [[a * L + j, a * L + j + 1, (a + 1) * L + j + 1, (a + 1) * L + j] for a in range(m - 1) for j in range(L - 1)]
    lay = [r * L + int(j) for r in (0, m // 2, m - 1) for j in np.linspace(2, L - 3, 5).round()]
    Vx = np.concatenate([P(t, g * 0 + go * .8)[np.linspace(0, L - 1, 5).astype(int)] for t in (0, .5, 1)])
    with k.chat(chat), k.o(o):
        k.them(np.concatenate(V), F, np.concatenate(C), nhe=(Vx, [[a * 5 + j, a * 5 + j + 1, a * 5 + j + 6, a * 5 + j + 5] for a in range(2) for j in range(4)], lay))
        with k.chi("gan"):
            A, B = P(0, g * go + .03), P(0, g * 0 - .05)
            k.them(np.concatenate([A, B]), [[j + L, j + L + 1, j + 1, j] for j in range(L - 1)], mau(c) * .5)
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


# ===== NHÀ ỐNG THÀNH PHỐ: 5,6 m mặt tiền, sâu 9 m =====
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


def nha_ong(ten, tang, mai, tret, lau, chu_bien, mau_bien, xem, doc=None, khung=NHOM_TRANG, bat=("#2f5d74", "#d8d2c0"), rao="sat", go="#4d3527"):
    """Nhà ống. tret: mo (tiệm mở cửa), kinh, cuon, go. lau: kiểu mặt tiền từng lầu: ban-cong, lo-gia, cua-so, phap."""
    k = Nha(ten)
    k.mau_san = {"tuong": xem}
    k.doi = Nha.doi | {"voi": "vua-min", "vua-min": "vua-min"}  # nhà mới quét sơn nước, không tróc như vôi
    W, D, T = 5.6, 9, 3.1
    H, z = T * tang, D / 2
    lo, sau_nay = [], []
    mo = lambda x, w, y, h: lo.append((x - w / 2 + W / 2, x + w / 2 + W / 2, y, y + h))
    # --- tầng trệt
    if tret == "go":
        for x in (-1.7, 0, 1.7):
            mo(x, 1.3, .12, 2.35)
            cua_van(k, x, .12, z - .06, 1.3, 2.35, 2, go, "son", chop=True)
    elif tret == "cuon":
        mo(-.75, 3.3, .12, 2.4)
        cua_cuon(k, -.75, .12, z - .1, 3.3, 2.4, c="#7f8987")
        mo(1.85, 1.2, .12, 2.4)
        cua_di(k, 1.85, .12, z - .06, 1.2, 2.4, canh=1, c=go, chat="son", kinh=.45)
    elif tret == "kinh":
        mo(0, 4.8, .12, 2.4)
        o_cua(k, 0, 1.32, z, 4.8, 2.4, cot=4, hang=2, c=khung, sau=.12, sang=0, rem=.0, t=.07)
        with k.chat("thep"):
            for s in (1, -1):
                k.ong("#c9ccca", [(s * .12, .85, z - .03), (s * .12, 1.5, z - .03)], .018, 6)
    else:
        mo(0, 4.8, .12, 2.4)
        hoc(k, 0, .12, z - .2, 4.8, 2.4, 1.7)
        with k.chat("son"):
            k.hop("#7f8987", 0, 2.4, z - .1, 4.8, .3, .2, vat=.03)
            for i in range(4):
                thanh(k, "#7f8987", 0, 2.24 - i * .07, z - .12, 4.7, .06, .03)
            for j in range(4):  # kệ hàng
                thanh(k, "#6b5a45", -.5, .45 + j * .48, z - 1.72, 3.6, .035, .34)
                with k.chi("gan"):
                    x = -2.25
                    while x < 1.15:
                        w, h = rgb.uniform(.1, .28), rgb.uniform(.15, .38)
                        thanh(k, ("#8f3b30", "#b8904a", "#3e6276", "#4f7050", "#c9c2ae", "#7a4b62", "#a8693c")[rgb.integers(7)], x + w / 2, .47 + j * .48 + h / 2, z - 1.7, w * .92, h, .22)
                        x += w
            k.hop("#7b5c40", 1.55, .6, z - .75, 1.1, .95, .5, vat=.02)
            for i in range(3):  # thùng hàng bày ra cửa
                k.hop(("#9a7448", "#a5814f", "#4c6d78")[i], -1.9 + i * .62, .3, z - .42, .52, .36, .4, vat=.015)
        with k.o("den"), k.chat("kinh"):
            tam(k, "#e9e4d2", 0, 2.5, z - 1.0, 1.4, .12, rx=math.pi / 2)
    with k.chat("be-tong"):
        k.hop("#8f887b", 0, .06, z + .1, W, .12, .5, vat=.015)
        for s in (1, -1):  # chân trụ ốp đá
            k.hop("#77706a", s * (W / 2 - .15), .55, z + .08, .34, 1.1, .2, vat=.01)
    # --- các lầu
    for t, kieu in enumerate(lau, 1):
        y = t * T + .1
        with k.chat("be-tong"):
            k.hop(VUA, 0, y, z + .09, W + .06, .18, .2, vat=.02)
        if kieu == "phap":
            for x in (-1.6, 0, 1.6):
                mo(x, .94, y + .5, 2.0)
                o_cua(k, x, y + 1.5, z, .94, 2.0, cot=2, hang=2, c="#d9d2bf", sau=.16)
                with k.chat("be-tong"):
                    for s in (1, -1):
                        k.hop(VUA, x + s * .56, y + 1.5, z + .03, .12, 2.1, .08, vat=.012)
                    k.hop(VUA, x, y + 2.62, z + .06, 1.36, .14, .16, vat=.03).hop(VUA, x, y + .43, z + .08, 1.3, .1, .2, vat=.02)
                    k.hop(VUA, x, y + 2.74, z + .04, .3, .22, .12, vat=.03)
                with k.chat("son"):
                    for s in (1, -1):
                        with k.tai(x + s * .62, y + 1.5, z + .1, ry=-s * .16):
                            for e in (.03, .45):
                                thanh(k, go, s * e, 0, 0, .05, 1.96, .04)
                            for e in (-.95, 0, .95):
                                thanh(k, go, s * .24, e, 0, .4, .07, .04)
                            with k.chi("xa"):
                                tam(k, tron(go, "#1d2a25", .25), s * .24, 0, .01, .4, 1.9)
                            with k.chi("gan"):
                                for j in range(18):
                                    if j not in (8, 9):
                                        thanh(k, go, s * .24, -.88 + j * .1035, 0, .38, .07, .012, rx=.6)
        elif kieu == "ban-cong":
            mo(-.75, 2.9, y + .1, 2.4)
            o_cua(k, -.75, y + 1.3, z, 2.9, 2.4, cot=4, hang=2, c=khung, sau=.14, rem=.6)
            with k.chat("be-tong"):
                k.hop(VUA, 0, y + .02, z + .58, W - .1, .16, 1.1, vat=.02)
                k.hop("#8a8274", 0, y - .08, z + .56, W - .5, .05, .9, vat=.01)
            for a, b in (((-W / 2 + .1, z + 1.08), (W / 2 - .1, z + 1.08)), ((-W / 2 + .1, z + .12), (-W / 2 + .1, z + 1.08)), ((W / 2 - .1, z + 1.08), (W / 2 - .1, z + .12))):
                lan_can(k, a, b, .95, y + .1, rao if rao != "xen" else ("sat", "kinh")[t % 2])
            cuc_nong(k, 1.75, y + .35, z, 0)
            for i, x in enumerate((-2.35, 1.0, 2.3)[: 2 + t % 2]):
                chau_cay(k, x, y + .1, z + .85, .6 + .15 * (i % 2))
            if t % 2:  # dây phơi
                with k.chat("son"):
                    thanh(k, "#b9bab6", 0, y + 2.3, z + .8, 4.2, .02, .02)
                    for i, c in enumerate(("#8f4b45", "#d9d5c9", "#4a6076", "#b9a27a", "#d3cfc4")):
                        x, h = -1.5 + i * .55, (.7, .62, .85, .55, .75)[i]
                        V = [(x + u * .2 * (1 + .25 * v), y + 2.29 - v * h, z + .8 + .03 * math.sin(u * 5 + i + v)) for v in (0, 1) for u in (-1, -.33, .33, 1)]
                        k.them(V + V, [[4 + j, 5 + j, 1 + j, j] for j in range(3)] + [[8 + j, 9 + j, 13 + j, 12 + j] for j in range(3)], c)
        elif kieu == "lo-gia":
            mo(0, 4.8, y + .1, 2.6)
            hoc(k, 0, y + .1, z - .2, 4.8, 2.6, 1.0, "#cdc5b4", "#8b7a68")
            o_cua(k, -.9, y + 1.2, z - 1.12, 2.4, 2.2, cot=3, hang=2, c=khung, sau=.05, rem=.6)
            o_cua(k, 1.5, y + 1.5, z - 1.12, 1.2, 1.2, cot=2, c=khung, sau=.05)
            lan_can(k, (-2.4, z - .08), (2.4, z - .08), .95, y + .1, rao if rao != "xen" else "kinh")
            cuc_nong(k, 1.6, y + .12, z - 1.15)
            chau_cay(k, -2.0, y + .1, z - .45, .8)
            chau_cay(k, .55, y + .1, z - .4, .55)
        else:
            for x in (-1.35, 1.35):
                mo(x, 1.6, y + .85, 1.45)
                o_cua(k, x, y + 1.575, z, 1.6, 1.45, cot=2, c=khung, song=True, be=VUA)
                with k.chat("be-tong"):
                    k.hop(VUA, x, y + 2.42, z + .26, 1.95, .09, .56, vat=.015)
            cuc_nong(k, 0, y + .55, z)
    cao = H + .2 + (0 if mai == "ngoi" else 1.15 if tret == "go" else .95)
    cao_hong = H + (.2 if mai == "ngoi" else .86)
    vach(k, (-W / 2, z), (W / 2, z), cao, lo=lo, oc=.62, sau=.2, ban=.42)
    with k.chat("voi"), k.o("tuong"):
        for s in (1, -1):
            k.hop("#f3f3f3", s * (W / 2 - .15), H / 2 + .1, z + .05, .3, H + .2, .14, vat=.015)
    # --- hai bên hông và lưng
    for s in (1, -1):
        lh = [(q, q + .75, t * T + 1.3, t * T + 2.2) for t in range(1, tang) for q in ((2.0, 5.6) if t % 2 else (5.6,))]
        a, b = ((W / 2, z), (W / 2, -z)) if s > 0 else ((-W / 2, -z), (-W / 2, z))
        dat, ry = vach(k, a, b, cao_hong, lo=lh, oc=.9, ban=.6)
        for q in lh:
            o_cua(k, *dat((q[0] + q[1]) / 2, (q[2] + q[3]) / 2), .75, .9, ry, cot=1, hang=2, c=khung)
    ls = [(q, q + 1.0, t * T + 1.1, t * T + 2.2) for t in range(tang) for q in (.7, 3.6)]
    dat, ry = vach(k, (W / 2, -z), (-W / 2, -z), cao_hong, lo=ls, oc=.9, ban=.65)
    for i, q in enumerate(ls):
        o_cua(k, *dat((q[0] + q[1]) / 2, (q[2] + q[3]) / 2), 1.0, 1.1, ry, cot=2, c=khung)
        if i % 3 == 1:
            cuc_nong(k, *dat(2.6, q[2] - .1), ry, gon=True)
    ong_nuoc(k, W / 2 - .7, -z - .06, 0, H)
    ong_nuoc(k, W / 2 - .42, z + .17, 3.3, H, .04)
    with k.chat("son"), k.chi("gan"):  # bó dây điện thoại vắt ngang mặt tiền, hộp điện
        for i in range(4):
            k.ong("#26282a", [(x, 3.42 + i * .035 - (.12 + .03 * i) * math.sin((x / W + .5) * math.pi), z + .23 + i * .012) for x in np.linspace(-W / 2, W / 2, 7)], .012, 4)
        k.hop("#a3a7a1", W / 2 - .5, 3.62, z + .22, .3, .42, .14, vat=.012)
    # --- mái bạt, biển hiệu
    if tret != "go":
        bat_che(k, z, W - .2, *bat)
    else:
        with k.chat("be-tong"):
            k.hop(VUA, 0, 2.6, z + .5, W + .06, .1, 1.0, vat=.02)
            for s in (1, -1):
                k.hop(VUA, s * 2.3, 2.4, z + .3, .12, .3, .5, vat=.03)
    bien(k, chu_bien, 0, 2.92, z + .24, W - .3, .62, mau_bien)
    # --- mái
    if mai == "ngoi":
        mai_hai_doc(k, W, D, H + .2, 1.9, .3, .3, 12, c="#8f4e3a", vien="#8b6a55")
        with k.chat("son"):  # máng xối
            k.ong("#8f9692", [(-W / 2 - .25, H + .02, z + .33), (W / 2 + .25, H + .02, z + .33)], .055, 6)
    else:
        h = .95 if tret != "go" else 1.15
        with k.chat("be-tong"):
            k.hop("#8d8271", 0, H + .2, 0, W - .3, .06, D - .3, vat=.01)
        with k.chat("voi"), k.o("tuong"):
            for s in (1, -1):
                k.hop("#ececec", s * (W / 2 - .09), H + .5, 0, .16, .7, D - .02, vat=.01)
            k.hop("#ececec", 0, H + .5, -z + .09, W - .3, .7, .16, vat=.01)
            k.hop("#f6f6f6", 0, H + .2 + h / 2, z - .09, W - .02, h - .01, .16, vat=.01)
            k.hop("#f0f0f0", -.9, H + 1.2, -2.4, 3, 2.1, 3, vat=.01)
        with k.chat("be-tong"):
            for s in (1, -1):
                k.hop("#a8a091", s * (W / 2 - .08), H + .88, 0, .22, .06, D, vat=.015)
            k.hop("#a8a091", 0, H + .88, -z + .08, W, .06, .22, vat=.015)
            k.hop(VUA, 0, H + .24 + h, z - .06, W + .06, .1, .26, vat=.02)
        if tret == "go":  # trán tường kiểu Pháp
            a = np.linspace(0, math.pi, 13)
            with k.chat("voi"), k.o("tuong"):
                V = [(math.cos(q) * 1.3, H + 1.38 + math.sin(q) * .62, z + r) for r in (.02, -.14) for q in a]
                k.them(V, [list(range(13)), list(range(13, 26))[::-1]], "#f6f6f6")
            with k.chat("be-tong"):
                k.ong(VUA, [(math.cos(q) * 1.3, H + 1.38 + math.sin(q) * .62, z - .05) for q in a], .07, 6)
                for s in (1, -1):
                    k.tien(VUA, [(H + 1.35, .13), (H + 1.42, .16), (H + 1.55, .08), (H + 1.78, .17), (H + 1.9, .1), (H + 2.0, .02)], 8, tam=(s * 2.45, z - .06))
        # tum cầu thang, mái tôn che sân thượng, bồn nước
        with k.chat("son"):
            k.hop("#5f6d6c", -1.4, H + 1.2, -.88, .85, 1.95, .05, vat=.01)
        with k.chat("ton"):
            c = "#8a9a9c" if tret != "go" else "#8d6a5c"
            if tret != "go":
                k.hop(c, -.4, H + 2.2, .95, 4.7, .035, 4.4, rx=.05, vat=.005)
            k.hop(c, -.9, H + 2.33, -2.4, 3.3, .04, 3.3, rx=.02, vat=.005)
        if tret != "go":
            with k.chat("son"):
                for x in (-2.55, 1.8):
                    thanh(k, SAT, x, H + 1.2, 3.0, .06, 1.9, .06)
                    thanh(k, SAT, x, H + 2.15, .95, .05, .06, 4.3, rx=.05)
        bon_nuoc(k, 1.72, H + .24, -2.6, ry=math.pi / 2)
        for i in range(3):
            chau_cay(k, (2.2, 1.5, -2.3)[i], H + .24, 3.9 - (i == 1) * .1, .8, 20)
    if doc:  # biển dọc chìa ra đường trên hai tay sắt
        y = H * .62
        with k.chat("son"):
            k.hop("#b9bbb8", W / 2 - .1, y, z + 1.52, .16, 2.5, 1.0, vat=.015)
            for s in (1, -1):
                tam(k, doc[1], W / 2 - .1 + s * .083, y, z + 1.52, .92, 2.42, s * math.pi / 2)
            for q in (.8, -.8):
                thanh(k, SAT, W / 2 - .1, y + q, z + .55, .04, .04, 1.1)
        for s in (1, -1):
            for i, m in enumerate(doc[0]):
                chu(k, m, W / 2 - .1 + s * .09, y + 1.0 - (i + .3) * 2.2 / len(doc[0]), z + 1.52, min(.42, 1.5 / len(doc[0])), "#f4ecd8", .8, s * math.pi / 2)
    nhe_xong(k)


nha_ong("pho-a", 3, "bang", "mo", ("cua-so", "ban-cong"), "TẠP HOÁ CÔ BA", "#2d6350", "#cdbb92")
nha_ong("pho-b", 4, "ngoi", "kinh", ("ban-cong", "cua-so", "ban-cong"), "CÀ PHÊ PHỐ", "#4a3024", "#bcc4b6", (("TRÀ", "BÁNH"), "#8a2f28"), khung=NHOM_DEN, bat=("#5a3a2c", "#cfc4ac"), rao="kinh")
nha_ong("pho-c", 5, "bang", "cuon", ("cua-so", "ban-cong", "lo-gia", "ban-cong"), "SỬA ĐIỆN TỬ", "#29527a", "#d3cbb9", (("IN", "ẢNH"), "#8f2b26"), khung="#8a8f8e", bat=("#8c3b30", "#d8d2c0"), rao="xen")
nha_ong("pho-d", 2, "bang", "go", ("phap",), "TIỆM MAY ÁO DÀI", "#5b2a26", "#cfa95c", go="#3d5f55")
nha_ong("pho-e", 3, "ngoi", "cuon", ("lo-gia", "cua-so"), "CƠM TẤM", "#a8382c", "#b9c7c4", bat=("#a8482f", "#dcd2b4"), go="#54423a")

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


# ===== CHUNG CƯ =====
# Khu tập thể, chung cư kiểu thật: ban công xen lô gia, chuồng cọp cơi nới, đồ phơi, cục nóng, tường ố dọc ống nước
k = Nha("chung-cu")
k.mau_san = {"tuong": "#cdb98f"}
k.doi = Nha.doi | {"voi": "vua-min", "vua-min": "vua-min"}
W, D, H = 26, 11, 33
B = W / 8
QUANAO = ("#8f4b45", "#d9d5c9", "#4a6076", "#b9a27a", "#6d5470", "#c8c4b8", "#55705f")
for m in (1, -1):
    lo = []
    with k.tai(0, 0, 0, ry=0 if m > 0 else math.pi):
        z = D / 2
        for t in range(1, 11):
            y = t * 3 + .2
            for i in range(8):
                x = -W / 2 + (i + .5) * B
                if i % 2:  # ban công chìa
                    lo.append((x - 1.15 + W / 2, x + 1.15 + W / 2, y, y + 2.35))
                    o_cua(k, x, y + 1.175, z, 2.3, 2.35, cot=3, hang=1, c=(NHOM_TRANG, "#7c8a86")[rgb.integers(2)], sau=.18, rem=.55, sang=.1, gon=True)
                    cn = VUA if rgb.random() < .75 else ("#a9b8a8", "#c5a98a")[rgb.integers(2)]
                    with k.chat("be-tong"):
                        thanh(k, VUA, x, y - .06, z + .66, 2.75, .14, 1.42)
                        thanh(k, cn, x, y + .3, z + 1.33, 2.75, .6, .1)
                        for s in (1, -1):
                            thanh(k, cn, x + s * 1.33, y + .48, z + .66, .09, .96, 1.4)
                    chuong = rgb.random() < .28 and m > 0  # mặt sau ít ai nhìn, bớt chi tiết
                    with k.chat("son"):
                        cs = ("#4b5554", "#8a8d88", "#5a6f66")[rgb.integers(3)]
                        for v in ((.72, .96) if not chuong else (.96, 1.6, 2.5)):
                            thanh(k, cs, x, y + v, z + 1.33, 2.7, .04, .04)
                        if chuong:
                            for q in range(9):
                                thanh(k, cs, x - 1.3 + q * .325, y + 1.55, z + 1.33, .022, 1.9, .022)
                            for s in (1, -1):
                                thanh(k, cs, x + s * 1.32, y + 2.5, z + .68, .04, .04, 1.3)
                                thanh(k, cs, x + s * 1.32, y + 1.6, z + .68, .03, .03, 1.3)
                            k.hop(("#7d8a8c", "#8d6353")[rgb.integers(2)], x, y + 2.62, z + .75, 2.85, .03, 1.38, rx=.08, vat=.004)
                        elif rgb.random() < (.75 if m > 0 else .4):
                            thanh(k, "#b9bab6", x, y + 2.2, z + 1.05, 2.4, .02, .02)
                            Q, C, u = [], [], x - 1.1
                            while u < x + .8:
                                w, h = rgb.uniform(.3, .5), rgb.uniform(.5, 1.0)
                                c = mau(QUANAO[rgb.integers(7)])
                                Q.append([(u, y + 2.2 - h, z + 1.09), (u + w * .95, y + 2.2 - h, z + 1.03), (u + w * .85, y + 2.2, z + 1.05), (u + w * .1, y + 2.2, z + 1.05)])
                                C.append([c * .8, c * .7, c, c])
                                u += w + rgb.uniform(.02, .3)
                            lat(k, Q, C)
                    if rgb.random() < .4:
                        chau_cay(k, x + rgb.uniform(-1, 1), y + .62, z + 1.33, .5, 7)
                else:  # cửa sổ, cục nóng
                    lo.append((x - .85 + W / 2, x + .85 + W / 2, y + .85, y + 2.25))
                    o_cua(k, x, y + 1.55, z, 1.7, 1.4, cot=2, c=NHOM_TRANG, sau=.16, sang=.12, rem=.5, gon=True)
                    with k.chat("be-tong"):
                        thanh(k, VUA, x, y + 2.36, z + .24, 2.1, .08, .48)
                    if rgb.random() < .6:
                        cuc_nong(k, x + rgb.choice([-.5, .5]), y + .1, z, gon=True)
            with k.chat("be-tong"):
                thanh(k, VUA, 0, y - .07, z + .04, W, .16, .1)
        for i in range(1, 8):
            if i % 2 == 0:
                with k.chat("son"):
                    thanh(k, "#9a9a90", -W / 2 + i * B - .1, H / 2 + 1.5, z + .09, .11, H - 3, .11)
        vach(k, (-W / 2, z), (W / 2, z), H - 3.2, 3.2, [(a, b, c - 3.2, d - 3.2) for a, b, c, d in lo], oc=1.9, ban=.55)
for s in (1, -1):
    a, b = ((W / 2, D / 2), (W / 2, -D / 2)) if s > 0 else ((-W / 2, -D / 2), (-W / 2, D / 2))
    lo = [(q - .55, q + .55, t * 3 - 2.1 , t * 3 - .7) for t in range(1, 11) for q in (2.5, 5.5, 8.5)]
    dat, ry = vach(k, a, b, H - 3.2, 3.2, lo, oc=1.5, ban=.7)
    for u0, u1, v0, v1 in lo:
        o_cua(k, *dat((u0 + u1) / 2, (v0 + v1) / 2), 1.1, 1.4, ry, cot=2 if u0 < 4 or u0 > 6 else 1, sau=.16, sang=.12, rem=.4, gon=True)
# tầng trệt: hàng quán
lo = [(i * (W + .8) / 8 + .3, (i + 1) * (W + .8) / 8 - .3, 0, 2.6) for i in range(8)]
X, z = W / 2 + .4, D / 2 + .4
for m in (0, 1):
    with k.tai(0, 0, 0, ry=m * math.pi):
        for i, (u0, u1, _, _) in enumerate(lo):
            x = (u0 + u1) / 2 - X
            if i in (3, 4) or (i + m) % 3 == 0:
                o_cua(k, x, 1.3, z, u1 - u0, 2.6, cot=4, hang=2, c=NHOM_DEN, sau=.18, sang=.25, rem=.1)
            else:
                cua_cuon(k, x, 0, z - .14, u1 - u0, 2.6, c=("#7f8987", "#6f8290", "#8f8a7a")[i % 3])
            if i not in (3, 4):
                bien(k, ("BÚN CHẢ", "GIẶT LÀ", "TẠP HOÁ", "", "", "NHÀ THUỐC", "CẮT TÓC", "CƠM NHÀ")[i], x, 2.86, z + .08, 2.7, .46, ("#8f3b30", "#33607a", "#2d6350", "", "", "#2c6b4d", "#3a3d3f", "#a5662b")[i])
        vach(k, (-X, z), (X, z), 3.2, 0, lo, "#a39885", "be-tong", "goc", 1.0, ban=.4)
for s in (1, -1):
    a, b = ((X, z), (X, -z)) if s > 0 else ((-X, -z), (-X, z))
    vach(k, a, b, 3.2, 0, (), "#a39885", "be-tong", "goc", 1.2, ban=.5)
with k.chat("be-tong"):
    k.hop(VUA, 0, 3.25, 0, W + .9, .14, D + .9, vat=.02)
    k.hop("#8f887b", 0, .06, D / 2 + .55, W + .8, .12, .9, vat=.02)
    k.hop(VUA, 0, 3.12, D / 2 + .8, 6.2, .14, 1.2, vat=.02)  # mái sảnh
bien(k, "CHUNG CƯ HOÀ BÌNH", 0, 3.75, D / 2 + .55, 8, .85, "#2b5a55")
noc_nha(k, W, D, H, .8)
with k.chat("voi"), k.o("tuong"):
    k.hop("#e9e9e9", -6, H + 1.9, 0, 5, 3.4, 5, vat=.02)
with k.chat("be-tong"):
    k.hop(VUA, -6, H + 3.63, 0, 5.5, .14, 5.5, vat=.02)
for i in range(3):
    bon_nuoc(k, 2.2 + i * 3, H + .1, (1.6, -1.4)[i % 2], ry=.0)
with k.chat("son"):
    for x in (-1, 12):  # ăng ten
        k.ong("#7c7f7d", [(x, H, 3), (x, H + 3, 3)], .03, 5)
        for q in range(5):
            thanh(k, "#7c7f7d", x, H + 2.2 + q * .18, 3, 1.2 - q * .12, .02, .02)
nhe_xong(k, xa=5000)

# ===== CAO ỐC VĂN PHÒNG KÍNH =====
k = Nha("cao-oc-1")
W, D, H = 18, 18, 58
with k.chat("be-tong"):
    k.hop("#8f8c86", 0, .1, 0, 20, .2, 20, vat=.03)
    for s in (1, -1):  # cột ốp đá quanh sảnh
        for q in (1, -1):
            k.hop("#77736c", s * 9.4, 2.4, q * 9.4, 1.1, 4.4, 1.1, vat=.03)
    for ry, L, xa in bon_mat(20, 20):
        with k.tai(0, 0, 0, ry=ry):
            for x in (-4.7, 0, 4.7):
                if not (ry == 0 and x == 0):
                    k.hop("#8a867e", x, 2.2, xa - .35, .7, 4.2, .6, vat=.03)
            for i in range(8):  # tấm đá ốp dải trên sảnh, có khe
                k.hop("#a5a29a", -8.75 + i * 2.5, 4.35, xa - .35, 2.46, .9, .6, vat=.02, lech=.08)
    k.hop("#8d8982", 0, 4.6, 0, 19.4, .3, 19.4, vat=.03)
vach_kinh(k, 18.8, 18.8, .2, 3.9, 12, 1, c=NHOM_DEN, ran=0, sang=.3, doc=.08)
with k.chat("son"):  # mái đón kính thép ở cửa chính
    k.hop("#54595a", 0, 3.55, 9.4, 6.4, .18, 1.0, vat=.02)
    for x in (-1.5, -.5, .5, 1.5):
        k.ong("#c9ccca", [(x, 1.0, 9.58), (x, 1.9, 9.58)], .025, 6)
for y0, y1, t in ((4.75, 31, 8), (33, 57.2, 7)):
    vach_kinh(k, W - 1, W - 1, y0, y1, 11, t, c="#9fa6a8", doc=.2, ran=.26, trong="#86a9ba")
with k.chat("son"):
    for ry, L, xa in bon_mat(W - 1, W - 1):  # tầng kỹ thuật lam chớp
        with k.tai(0, 0, 0, ry=ry):
            tam(k, "#3a4042", 0, 32, xa - .1, L, 2)
            for i in range(9):
                thanh(k, "#878d8e", 0, 31.15 + i * .21, xa + .03, L, .05, .16, rx=.4)
for s in (1, -1):  # bốn góc ốp nhôm giật cấp
    for q in (1, -1):
        with k.chat("son"):
            k.hop("#b9bdbc", s * (W / 2 - .3), 31, q * (W / 2 - .3), .9, 52.6, .9, vat=.03, chia=5)
            for t in range(17):
                thanh(k, "#7d8384", s * (W / 2 - .3), 5.6 + t * 3.15, q * (W / 2 - .3), .94, .05, .94)
with k.chat("son"):
    k.hop("#b4b8b7", 0, 57.8, 0, W + .4, 1.2, W + .4, vat=.05, chia=5)
    k.hop("#8d9394", 0, 58.7, 0, W + .1, .6, W + .1, vat=.05, chia=5)
    for ry, L, xa in bon_mat(W, W):  # lam chắn mái
        with k.tai(0, 0, 0, ry=ry):
            for i in range(25):
                thanh(k, "#a9aeae", -L / 2 + .2 + i * (L - .4) / 24, 59.5, xa - .1, .08, 1.3, .3)
            thanh(k, "#a9aeae", 0, 60.15, xa - .1, L, .1, .34)
with k.chat("be-tong"):
    k.hop("#8d8a84", 0, 59.03, 0, W - .3, .06, W - .3, vat=.01)
vach_kinh(k, 10.4, 10.4, 59, 65.2, 6, 2, c="#9fa6a8", sang=.1, trong="#86a9ba")
with k.chat("son"):
    k.hop("#b4b8b7", 0, 65.6, 0, 11, .8, 11, vat=.05)
    for i in range(3):
        for s in (1, -1):
            k.ong("#a8443a", [(s * .8 * (1 - i / 3) + s * .1, 66, -.5), (0, 70, 0)], .05, 4)
    k.ong("#c9c4bb", [(0, 66, 0), (0, 70, 0)], [.24, .2], 8).ong("#a8443a", [(0, 70, 0), (0, 73, 0)], [.17, .12], 8).ong("#c9c4bb", [(0, 73, 0), (0, 75.9, 0)], [.09, .05], 6)
    with k.tai(2.6, 67, 2, rx=.9, ry=.6):  # chảo thu phát
        k.tien("#d3d3cd", [(-.25, .1), (-.18, .5), (0, .85), (.02, .85), (-.12, .45), (-.18, .05)], 10)
    k.ong("#6f7472", [(2.6, 66, 2), (2.6, 66.9, 2)], .08, 6)
    # cần treo gondola lau kính
    k.hop("#b98a35", 6.6, 59.6, 5, 1.6, 1.1, 1.2, vat=.03).ong("#b98a35", [(6.6, 60.1, 5), (6.9, 61.6, 6.5), (7.1, 61.4, 9.2)], .1, 6)
may_mai(k, -6.8, 59.05, -5, math.pi / 2)
may_mai(k, -6.8, 59.05, 0, math.pi / 2)
may_mai(k, -6.8, 59.05, 5, math.pi / 2)
with k.o("den"), k.chat("kinh"):
    k.cau("#ff5040", 0, 75.9, 0, .1, muc=1)
nhe_xong(k, ao=2.4, xa=4500)


# ===== CAO ỐC ỐP ĐÁ, KHÁCH SẠN =====
def mat_o_thut(k, W, D, y0, y1, cot, cot_ben, tang, c, w=.66, h=.66, bo=(), chat="vua-min", khung=NHOM_DEN):
    """Mặt tiền ốp đá, cửa sổ thụt sâu có má. bo: các cột mặt trước chừa cho lô gia. Trả về chiều cao tầng."""
    hf = (y1 - y0) / tang
    for i, (ry, L, xa) in enumerate(bon_mat(W, D)):
        n = cot if i % 2 == 0 else cot_ben
        b, lo, Q, C, QD, CD = L / n, [], [], [], [], []
        with k.tai(0, 0, 0, ry=ry):
            for t in range(tang):
                for j in range(n):
                    x = -L / 2 + (j + .5) * b
                    ya = t * hf + hf * (1 - h) * .55
                    if i == 0 and j in bo:  # lô gia
                        lo.append((x - b * .44 + L / 2, x + b * .44 + L / 2, t * hf + .15, (t + 1) * hf - .25))
                        continue
                    ww, hh = b * w, hf * h
                    lo.append((x - ww / 2 + L / 2, x + ww / 2 + L / 2, ya, ya + hh))
                    den = rgb.random() < .1
                    for s in (0, 1):
                        x0 = x - ww / 2 + s * ww / 2
                        (QD if den else Q).append([(x0, y0 + ya, xa - .3), (x0 + ww / 2, y0 + ya, xa - .3), (x0 + ww / 2, y0 + ya + hh, xa - .3), (x0, y0 + ya + hh, xa - .3)])
                        (CD if den else C).append(mau_kinh(.4))
                    with k.chat("son"), k.chi("gan"):
                        thanh_det(k, khung, x, y0 + ya + hh / 2, xa - .27, .07, hh, .06)
                        thanh_det(k, khung, x, y0 + ya + hh * .74, xa - .27, ww, .06, .05)
                        for s in (1, -1):
                            thanh_det(k, khung, x + s * (ww / 2 - .03), y0 + ya + hh / 2, xa - .27, .06, hh, .06)
                            thanh_det(k, khung, x, y0 + ya + hh / 2 + s * (hh / 2 - .03), xa - .27, ww, .06, .06)
            with k.chat("kinh"), k.chi("gan"):
                lat(k, Q, C)
                with k.o("den"):
                    lat(k, QD, CD)
            vach(k, (-L / 2, xa), (L / 2, xa), y1 - y0, y0, lo, c, chat, "goc", 2.4, .3, .22, den=.12)
    return hf


def sanh_kinh(k, W, D, da, cot, cot_ben, h=4.4):
    """Khối đế: kính cao hai bên cửa, trụ ốp đá, gờ mái."""
    vach_kinh(k, W - .5, D - .5, .2, h - .6, cot * 2, 1, cot_ben * 2, NHOM_DEN, ran=0, sang=.35, doc=.08)
    with k.chat("be-tong"):
        k.hop("#8f8c86", 0, .1, 0, W, .2, D, vat=.03)
        for i, (ry, L, xa) in enumerate(bon_mat(W, D)):
            n = cot if i % 2 == 0 else cot_ben
            with k.tai(0, 0, 0, ry=ry):
                for j in range(n + 1):
                    if not (i == 0 and n % 2 == 0 and j == n // 2):
                        x = -L / 2 + .3 + j * (L - .6) / n
                        k.hop(da, x, h / 2 - .1, xa - .28, .55, h - .3, .5, vat=.025, lech=.06)
                        k.hop(tron(da, "#3a3630", .4), x, .45, xa - .26, .62, .6, .56, vat=.02)
                k.hop(da, 0, h - .3, xa - .28, L - .02, .62, .54, vat=.03)
        k.hop(tron(da, "#ffffff", .2), 0, h - .02, 0, W, .12, D, vat=.02)


k = Nha("cao-oc-2")
k.doi = Nha.doi | {"vua-min": "vua-min"}
W, D, H = 22, 15, 44
sanh_kinh(k, W + 2, D + 2, "#93836c", 8, 6)
hf = mat_o_thut(k, W, D, 4.4, H, 8, 5, 12, "#c3ae8a")
with k.chat("be-tong"):
    for t in range(1, 13):
        for ry, L, xa in bon_mat(W, D):
            with k.tai(0, 0, 0, ry=ry):
                thanh(k, "#cfc3a8", 0, 4.4 + t * hf - .1, xa + (.17 if t % 4 else .3), L + (.68 if t % 4 else 1.1), .2 if t % 4 else .32, .34 if t % 4 else .6)
    for ry, L, xa in bon_mat(W, D):  # trụ nổi chạy suốt chiều cao
        with k.tai(0, 0, 0, ry=ry):
            n = 4 if L > 16 else 1
            for j in range(n + 1):
                k.hop("#b39f7d", (j / n - .5) * (L - .5), 24, xa + .12, .55, 39, .26, vat=.03, chia=5)
noc_nha(k, W + .4, D + .4, H, 1.2, "#cfc3a8")
with k.chat("vua-min"):
    k.hop("#b7a583", -4, H + 2.4, 0, 8, 4.6, 8, vat=.04)
with k.chat("be-tong"):
    k.hop("#cfc3a8", -4, H + 4.8, 0, 8.6, .3, 8.6, vat=.03)
with k.chat("son"):
    for i in range(10):
        thanh(k, "#7c7a72", -4, H + 2.2 + i * .2, 4.05, 5, .07, .12, rx=.4)
    for s in (1, -1):  # khung biển trên nóc
        k.ong("#6f7472", [(5 + s * 2.4, H, 6.6), (5 + s * 2.4, H + 3.6, 6.6)], .07, 5).ong("#6f7472", [(5 + s * 2.4, H, 5), (5 + s * 2.4, H + 3, 6.55)], .05, 5)
    k.ong("#8c8f8b", [(-6.5, H + 4.9, 2.5), (-6.5, H + 5.9, 2.5)], .05, 5)
bien(k, "TÀI CHÍNH", 5, H + 2.7, 6.75, 6, 1.4, "#27415a")
may_mai(k, 4, H + .06, -4)
may_mai(k, 7.6, H + .06, -4)
may_mai(k, 7, H + .06, 1.2, math.pi / 2)
bien(k, "NGÂN HÀNG PHƯƠNG NAM", 0, 4.0, D / 2 + 1.0, 8.6, .7, "#27415a")
nhe_xong(k, ao=2.4, xa=4500)

k = Nha("khach-san")
k.doi = Nha.doi | {"vua-min": "vua-min"}
W, D, H = 24, 13, 34
sanh_kinh(k, W + 2, D + 2, "#8c7258", 8, 5)
hf = mat_o_thut(k, W, D, 4.4, H, 8, 4, 9, "#d9c5a0", .52, .64, bo=(0, 1, 3, 4, 6, 7), khung="#54463a")
z, b = D / 2, W / 8
for t in range(9):
    y = 4.4 + t * hf
    for j in (0, 1, 3, 4, 6, 7):  # lô gia phòng khách sạn: cửa lùa, lan can kính, đèn vách
        x = -W / 2 + (j + .5) * b
        w = b * .88
        hoc(k, x, y + .15, z - .28, w, hf - .4, 1.0, "#c9b692", "#8b7a68", nu=2, nv=1)
        o_cua(k, x, y + .15 + 1.25, z - 1.2, w - .5, 2.5, cot=3, hang=1, c="#54463a", sau=.04, sang=.14, rem=.6, gon=True)
        with k.chat("be-tong"):
            thanh(k, "#e0d5bd", x, y + .06, z + .22, b - .06, .2, 1.0)
        with k.chat("kinh"):
            thanh(k, "#7d9a9d", x, y + .62, z + .66, b - .25, .82, .025)
            for s in (1, -1):
                thanh(k, "#7d9a9d", x + s * (b / 2 - .12), y + .62, z + .33, .025, .82, .62)
        with k.chat("son"):
            thanh(k, "#5b4c3e", x, y + 1.06, z + .66, b - .2, .05, .07)
            for s in (1, -1):
                with k.chi("gan"):
                    thanh(k, "#5b4c3e", x + s * (b / 2 - .12), y + .6, z + .66, .05, .9, .05)
                    thanh(k, "#5b4c3e", x + s * (b / 2 - .12), y + 1.06, z + .33, .06, .05, .66)
        if rgb.random() < .3:
            chau_cay(k, x + .8, y + .16, z + .3, .6, 8)
with k.chat("be-tong"):
    for x in (-W / 2 + .1, -b * 2, -b, b, b * 2, W / 2 - .1):  # vây đứng chia cụm ban công
        k.hop("#e6dcc6", x, 4.4 + (H - 4.4) / 2, z + .3, .24, H - 4.4, .9, vat=.03, chia=5)
    for ry, L, xa in bon_mat(W, D, (1, 2, 3)):
        with k.tai(0, 0, 0, ry=ry):
            for t in range(1, 10):
                thanh(k, "#e0d5bd", 0, 4.4 + t * hf, xa + .08, L + .1, .18, .18)
    k.hop("#e6dcc6", 0, H - .1, .3, W + .7, .3, D + .9, vat=.04, chia=4)
noc_nha(k, W + .4, D + .4, H, 1.1, "#e6dcc6")
with k.chat("vua-min"):
    k.hop("#cdb98f", -7, H + 1.6, -2.4, 5, 3, 5, vat=.03)
may_mai(k, 1, H + .06, -3)
may_mai(k, 5, H + .06, -3)
bon_nuoc(k, 9, H + .05, -3)
bon_nuoc(k, 9, H + .05, -1.2)
with k.chat("son"):  # chữ nổi trên khung sắt
    for x in np.linspace(-6.8, 6.8, 7):
        k.ong("#6a6f6e", [(x, H, z - .8), (x, H + 3.5, z - .6)], .05, 5).ong("#6a6f6e", [(x, H, z - 2.6), (x, H + 2.9, z - .65)], .04, 4)
    for v in (1.5, 2.3, 3.3):
        thanh(k, "#6a6f6e", 0, H + v, z - .62, 14, .07, .07)
chu(k, "KHÁCH SẠN BIỂN XANH", 0, H + 2.45, z - .52, 1.35, "#f0d9a0", 14, day=.12)
with k.chat("be-tong"):  # mái đón khách và thảm
    k.hop("#e6dcc6", 0, 3.95, D / 2 + 1.75, 9.4, .32, 2.2, vat=.04)
    for x in (-4.1, 4.1):
        k.tien("#8c7258", [(.1, .34), (.5, .34), (.55, .26), (3.6, .24), (3.8, .32)], 8, tam=(x, D / 2 + 2.45))
    k.hop("#9b9184", 0, .12, D / 2 + 1.85, 10, .24, 2.1, vat=.03)
with k.chat("son"):
    k.hop("#6e2a26", 0, .25, D / 2 + 1.9, 2.6, .02, 2.0, vat=.005)
    k.hop("#a9864a", 0, 3.95, D / 2 + 2.86, 9.4, .1, .03, vat=.005)
    for x in (-1.2, 1.2):
        k.ong("#b99a58", [(x, 1.0, D / 2 + .98), (x, 2.0, D / 2 + .98)], .03, 6)
with k.o("den"), k.chat("kinh"):
    for x in (-2.6, 0, 2.6):
        tam(k, "#fff0cf", x, 3.78, D / 2 + 1.8, .7, .7, rx=math.pi / 2)
chu(k, "KHÁCH SẠN BIỂN XANH", 0, 4.42, D / 2 + 2.7, .5, "#f0d9a0", 7, day=.06)
for x in (-3.2, 3.2):
    chau_cay(k, x, .24, D / 2 + 2.4, 1.3, 26, "#5b4a3c")
nhe_xong(k, ao=2.4, xa=5000)

# ===== THÁP BÚP SEN: biểu tượng thành phố, có sân bay trực thăng =====
k = Khoi("thap-sen")
hop_nhe(k, "#e9eef0", 0, 1.6, 0, 26, 3.2, 26)
luoi_kinh(k, 26, 26, .3, 3, 9, 1, w=.88, h=.85, sang=.95)
H, tang = 92, 46
R = lambda t: 9.4 * (.80 + .42 * math.sin(min(1, t * 1.08) * 2.5 + .25)) * (1 - .52 * t ** 2.6)
canh = 24
for i in range(tang):
    t0, t1 = i / tang, (i + .74) / tang
    y0, y1 = 3.2 + t0 * H, 3.2 + t1 * H
    a = np.linspace(0, TAU, canh, endpoint=False)
    dem = 1 + .05 * np.cos(a * 6)
    for j in range(canh):
        q = (j + 1) % canh
        V = [(math.sin(a[p]) * R(t) * dem[p], y, math.cos(a[p]) * R(t) * dem[p]) for (p, t, y) in ((j, t0, y0), (q, t0, y0), (q, t1, y1), (j, t1, y1))]
        with k.o("den" if rng.random() < .4 else "goc"):
            k.them(V, [[0, 1, 2, 3]], ("#4f86a6", "#5d97b5", "#74aac3")[(j + i) % 3])
    k.tien("#eef3f4", [(y1, R(t1) * 1.012), (3.2 + (i + 1) / tang * H, R((i + 1) / tang) * 1.012)], canh, dau=False)
k.tien("#eef3f4", [(H + 3.2, R(1)), (H + 5, R(1) * .7), (H + 7, 1.2), (H + 17, .15)], 16)
y = 3.2 + H * .72  # đĩa đáp
k.tien("#dfe6e8", [(y - .9, 5), (y - .1, 8.2), (y + .3, 8.4), (y + .3, 8.0)], 28, tam=(0, 11.5))
k.vanh("#ffd23f", 0, y + .32, 11.5, 5.2, .12, canh=28, ngang=4)
for x, z, w, d in ((-1.4, 0, .6, 4), (1.4, 0, .6, 4), (0, 0, 2.4, .6)):
    hop_nhe(k, "#ffd23f", x, y + .32, 11.5 + z, w, .06, d)
nhe_xong(k, ao=2, dam=.45, tia=8)

# ===== CHỢ LỚN =====
k = Khoi("cho-lon")
with k.o("goc"):
    hop_nhe(k, "#e8c987", 0, 2.6, 0, 32, 5.2, 26)
    hop_nhe(k, "#a8412a", 0, .4, 0, 32.3, .8, 26.3)
    for m in range(4):
        L, xa = (32, 13) if m % 2 == 0 else (26, 16)
        ry = m * math.pi / 2
        for i in range(8 if m % 2 == 0 else 6):
            n = 8 if m % 2 == 0 else 6
            u = -L / 2 + (i + .5) * L / n
            if m % 2 == 0 and i in (3, 4):
                continue
            with k.tai(0, 0, 0, ry=ry):
                hop_nhe(k, "#5a3a26", u, 1.7, xa + .02, L / n * .66, 3.0, .06)
                hop_nhe(k, ("#d9483b", "#2f8f86", "#e0a526")[i % 3], u, 3.5, xa + .8, L / n * .86, .1, 1.7, rx=.25)
                o_kinh(k, u, 4.4, xa + .03, L / n * .6, .8)
mai_doc(k, "#b5482a", 0, 5.2, 0, 32, 26, 5.4, nho=1.0, song=30)
with k.o("goc"):
    for s in (1, -1):
        k.them([(s * 16, 5.2, s * 13), (s * 16, 5.2, -s * 13), (s * 16, 10.4, 0)], [[0, 1, 2]], "#e8c987")
hop_nhe(k, "#b5482a", 0, 11, 0, 14, 1.6, 6)
mai_doc(k, "#b5482a", 0, 11.8, 0, 14, 6, 1.6, nho=.5, song=14)
# tháp đồng hồ
hop_nhe(k, "#f0d79a", 0, 5.2, 14, 7, 10.4, 5)
hop_nhe(k, "#4a3324", 0, 2, 16.55, 3.4, 4, .1)
hop_nhe(k, "#f0d79a", 0, 12.6, 14, 5, 4.6, 4.4)
for m in range(4):
    with k.tai(0, 12.6, 14, ry=m * math.pi / 2):
        xa = 2.24 if m % 2 == 0 else 2.54
        V = [(math.sin(a) * 1.5, math.cos(a) * 1.5, xa) for a in np.linspace(0, TAU, 20, endpoint=False)]
        with k.o("den"):
            k.them(V, [list(range(20))[::-1]], "#fff8e6")
        hop_nhe(k, "#33211a", 0, .4, xa + .04, .12, .95, .04, day=True)
        hop_nhe(k, "#33211a", .3, 0, xa + .04, .7, .12, .04, day=True)
hop_nhe(k, "#a8412a", 0, 15.1, 14, 6, .4, 5.4)
hop_nhe(k, "#b5482a", 0, 16.6, 14, 5.4, 2.6, 4.8, tren=(.12, .12))
bien_hieu(k, 0, 6.6, 16.6, 6.4, 1.3, "#8b2318", "#ffd98a")
nhe_xong(k, ao=2)

# ===== NHÀ THỜ =====
k = Khoi("nha-tho")
G = "#b9603f"
hop_nhe(k, "#a8a093", 0, .3, 0, 15, .6, 30)
hop_nhe(k, G, 0, 5, -3, 12, 9, 22)
mai_doc(k, "#8a4a38", 0, 9.4, -3, 12, 22, 5, ngang=False, nho=.4, song=14, hoi="goc")
for s in (1, -1):
    with k.tai(s * 4.6, 0, 9.4):
        hop_nhe(k, G, 0, 9, 0, 4.4, 17.4, 4.4)
        for m in range(4):
            with k.tai(0, 0, 0, ry=m * math.pi / 2):
                for y, h in ((5, 3), (10.5, 3), (15, 2.6)):
                    hop_nhe(k, "#e8d9b8", 0, y, 2.2, 1.7, h, .1)
                    o_kinh(k, 0, y, 2.28, 1.2, h - .5, sang=.8)
        hop_nhe(k, "#e8d9b8", 0, 17.9, 0, 5, .5, 5)
        hop_nhe(k, "#8f9aa0", 0, 22.6, 0, 4.4, 9, 4.4, tren=(.02, .02))
        hop_nhe(k, "#f7f2e6", 0, 27.8, 0, .16, 1.8, .16)
        hop_nhe(k, "#f7f2e6", 0, 28, 0, .9, .16, .16)
    for i in range(6):
        with k.tai(s * 6, 0, 5 - i * 3.6, ry=s * math.pi / 2):
            hop_nhe(k, "#e8d9b8", 0, 5.2, 0, 1.7, 4, .1)
            with k.o("den"):
                tam(k, ("#c9543a", "#3f8fc4", "#e0ae2c")[i % 3], 0, 5.2, .08, 1.2, 3.4)
        hop_nhe(k, "#a5543a", s * 6.5, 3.8, 3.2 - i * 3.6, 1, 7.6, .8, tren=(.5, 1))
hop_nhe(k, G, 0, 6, 9.2, 5, 11.4, 3.6)
hop_nhe(k, "#4a2a1c", 0, 2.4, 11.04, 2.6, 3.8, .1)
V = [(math.sin(a) * 1.7, 8.4 + math.cos(a) * 1.7, 11.06) for a in np.linspace(0, TAU, 16, endpoint=False)]
with k.o("den"):
    k.them(V, [list(range(16))[::-1]], "#d9744a")
mai_doc(k, "#8a4a38", 0, 11.7, 9.2, 5, 3.6, 2.4, ngang=False, nho=.1, hoi="goc")
nhe_xong(k, ao=2)

# ===== CÔNG AN PHƯỜNG, BỆNH VIỆN =====
def tru_so(ten, W, D, H, tang, cot, xem, c_bien, chu_bien, op, cua_xa="#36444a"):
    """Khối công sở hai tới bốn tầng: cửa sổ có ô văng, cục nóng, sảnh cột ốp đá, sàn mái thu nước. Trả về Khoi còn mở."""
    k = Nha(ten)
    k.doi = Nha.doi | {"vua-min": "vua-min"}
    z, hf, b = D / 2, H / tang, W / cot
    with k.chat("be-tong"):
        k.hop("#8f8a80", 0, .2, 0, W + 1.4, .4, D + 2, vat=.03)
        k.hop("#a09a8e", 0, .43, 1, W + .5, .06, D + .4, vat=.01)
    for i, (ry, L, xa) in enumerate(bon_mat(W, D)):
        n = cot if i % 2 == 0 else max(2, round(D / b))
        lo, q = [], L / n
        with k.tai(0, 0, 0, ry=ry):
            for t in range(tang):
                for j in range(n):
                    x = -L / 2 + (j + .5) * q
                    if i == 0 and t == 0 and abs(x) < 3.0:
                        continue
                    y0, w, h = t * hf + 1.0, min(1.9, q * .62), hf - 1.75
                    lo.append((x - w / 2 + L / 2, x + w / 2 + L / 2, y0, y0 + h))
                    o_cua(k, x, .4 + y0 + h / 2, xa, w, h, cot=2 if w < 1.7 else 3, hang=2, sau=.17, sang=.18, rem=.35, gon=True, c="#cfd2ce")
                    with k.chat("be-tong"):
                        thanh(k, "#d9d4c8", x, .4 + y0 + h + .1, xa + .22, w + .4, .09, .5)
                        thanh(k, "#c9c3b5", x, .4 + y0 - .05, xa + .05, w + .14, .07, .14)
                    if t and rgb.random() < (.35 if i == 0 else .5):
                        cuc_nong(k, x + w / 2 - .4, .4 + y0 - .72, xa, gon=True)
            if i == 0:  # cửa chính
                lo.append((L / 2 - 1.9, L / 2 + 1.9, 0, 2.75))
                o_cua(k, 0, 1.78, xa, 3.8, 2.75, cot=4, hang=2, sau=.18, sang=.5, rem=0, t=.07, c="#8f9694")
                with k.chat("thep"):
                    for s in (1, -1):
                        k.ong("#c9ccca", [(s * .12, 1.2, xa - .06), (s * .12, 1.9, xa - .06)], .02, 6)
            vach(k, (-L / 2, xa), (L / 2, xa), H, .4, lo, xem, "vua-min", "goc", 1.1, .22, .4, 1.3, cua_xa)
            with k.chat("be-tong"):
                for t in range(1, tang):
                    k.hop("#d9d4c8", 0, .4 + t * hf, xa + .06, L + .2, .2, .16, vat=.02, chia=4)
                k.hop(op, 0, .85, xa + .02, L + .06, .9, .06, vat=.01, chia=4) if i else None
                if i == 0:
                    for s in (1, -1):
                        k.hop(op, s * (L / 4 + .97), .85, xa + .02, L / 2 - 1.94, .9, .06, vat=.01, chia=4)
                for s in (1, -1):
                    k.hop("#d9d4c8", s * (L / 2 - .2), .4 + H / 2, xa + .06, .4, H, .14, vat=.02, chia=4)
            with k.chat("son"):
                thanh(k, "#9c9d95", L / 2 - q - .02, .4 + H / 2, xa + .07, .1, H, .1)
    noc_nha(k, W + .3, D + .3, H + .4, .5, "#d9d4c8", "#9a7f6b")
    with k.tai(0, 0, z):  # sảnh
        with k.chat("be-tong"):
            k.hop("#d9d4c8", 0, 3.72, 1.42, 6.4, .42, 2.96, vat=.04)
            k.hop("#b8b2a5", 0, 3.49, 1.42, 6.0, .05, 2.6, vat=.01)
            for i in range(3):
                k.hop("#9b9488", 0, .4 - i * .13, 1.3 + i * .32, 7 + i * .5, .13, 1.6, vat=.015)
            for x in (-2.8, 2.8):
                k.hop(op, x, 1.0, 2.45, .56, 1.2, .56, vat=.02).hop("#d9d4c8", x, 2.5, 2.45, .42, 2.1, .42, vat=.02)
        with k.o("den"), k.chat("kinh"):
            tam(k, "#f2efe2", 0, 3.45, 1.4, 1.6, .5, rx=math.pi / 2)
    return k


k = tru_so("benh-vien", 26, 12, 13, 4, 10, "#d9dcd6", "#a8302c", "", "#7f9a9a")
z = 6
bien(k, "BỆNH VIỆN ĐA KHOA", 0, 4.45, z + 2.72, 6.2, .95, "#a8302c")
bien(k, "CẤP CỨU", -8, 3.62, z + .3, 3.2, .7, "#a8302c")
with k.chat("be-tong"):  # mái và dốc xe cứu thương
    k.hop("#d9d4c8", -8, 3.1, z + .6, 4, .14, 1.1, vat=.02)
with k.chat("son"):
    for w, h in ((3, .95), (.95, 3)):
        k.hop("#d8dad6", 0, 15.35, z - .4, w + .16, h + .16, .26, vat=.02)
    for x in (-.35, .35):
        k.ong("#7c7f7d", [(x, 13.4, z - .5), (x, 14.2, z - .5)], .06, 5).ong("#7c7f7d", [(x, 13.4, z - 1.7), (x, 15, z - .55)], .04, 4)
    for s in (1, -1):  # tay vịn bậc sảnh
        k.ong("#b5b8b5", [(s * 3.5, .4, z + .9), (s * 3.5, 1.25, z + .9), (s * 3.5, 1.05, z + 2.5), (s * 3.5, .1, z + 2.5)], .03, 5)
with k.o("den"), k.chat("kinh"):
    k.hop("#c23a34", 0, 15.35, z - .25, 2.98, .92, .06, vat=.01).hop("#c23a34", 0, 15.35, z - .245, .92, 2.98, .06, vat=.01)
with k.chat("vua-min"):
    k.hop("#ced2cc", 7, 14.6, -2, 4.4, 2.3, 4.4, vat=.03, chia=1.5)
with k.chat("be-tong"):
    k.hop("#d9d4c8", 7, 15.8, -2, 4.8, .14, 4.8, vat=.02)
for i in range(3):
    bon_nuoc(k, -10.4 + i * 2.1, 13.45, -3.4)
may_mai(k, -3.5, 13.45, -3)
nhe_xong(k, ao=1.8, xa=3500)

k = tru_so("cong-an", 16, 10, 7, 2, 6, "#d2b56e", "#2b5a3c", "", "#8a6f56")
z = 5
bien(k, "CÔNG AN PHƯỜNG", 0, 4.45, z + 2.72, 6.2, .95, "#2b5a3c", "#e6c56a")
with k.chat("son"):
    k.ong("#c3c6c4", [(6, .4, z + 1.5), (6, 8.3, z + 1.5)], [.05, .03], 6).cau("#c9a24a", 6, 8.34, z + 1.5, .06, muc=1)
    n = 9  # cờ gợn sóng, hai mặt
    for ra in (1, -1):
        V = [(6 - i * .235, 8.2 - v * 1.25 - .04 * i * .4, z + 1.5 + .09 * math.sin(i * 1.1 + v) * min(1, i / 2) + ra * .003) for i in range(n) for v in (0, .5, 1)]
        k.them(V, [[i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3][::ra] for i in range(n - 1) for j in range(2)], "#b3261f")
        P = [(5.06 + math.sin(a) * q, 7.52 + math.cos(a) * q, z + 1.5 + .13 * ra) for a, q in [(i * TAU / 10, (.36, .15)[i % 2]) for i in range(10)]]
        k.them(P, [list(range(10))[::-ra]], "#e3bd3a")
    # bảng tin kính và ghế chờ trước hiên
    k.hop("#6c7472", -5.6, 1.7, z + .5, 2.2, 1.2, .1, vat=.015)
    tam(k, "#c9bf9f", -5.6, 1.7, z + .555, 2.04, 1.04)
    for i in range(6):
        tam(k, "#ece8dc", -6.35 + i % 3 * .74, 1.95 - i // 3 * .5, z + .56, .34, .42)
    for x in (-6.5, -4.7):
        thanh(k, "#6c7472", x, .8, z + .5, .06, 1.0, .06)
with k.chat("be-tong"):
    k.hop("#8f8a80", 6, .5, z + 1.45, .7, .24, .7, vat=.02)
bon_nuoc(k, -5.5, 7.45, -3)
nhe_xong(k, ao=1.8, xa=3000)

# ===== BƯU ĐIỆN =====
for ten, W, D, H, c, mau_b in (("buu-dien", 24, 11, 8, "#f0cf7a", "#1f5fa8"),):
    k = Khoi(ten)
    hop_nhe(k, DA, 0, .2, 0, W + 1.4, .4, D + 2)
    hop_nhe(k, c, 0, H / 2 + .2, 0, W, H, D)
    n = round(H / 3.4)
    luoi_kinh(k, W, D, 1, H, round(W / 2.6), n, 4, w=.55, h=.6, sang=.7)
    for t in range(1, n + 1):
        hop_nhe(k, TR, 0, .3 + t * H / n, 0, W + .5, .26, D + .5)
    hop_nhe(k, TR, 0, H + .5, 0, W + .3, .8, D + .3)
    hop_nhe(k, "#c98f6a", 0, H + .93, 0, W - .3, .05, D - .3)
    with k.tai(0, 0, D / 2):  # sảnh
        hop_nhe(k, TR, 0, 3.7, 1.4, 6.4, .5, 3)
        for x in (-2.8, 2.8):
            k.tru(TR, x, 1.9, 2.5, .22, .26, 3.4, 8)
        for i in range(2):
            o_kinh(k, -.9 + i * 1.8, 1.7, .06, 1.6, 2.7, sang=1)
        bien_hieu(k, 0, 4.7, 2.7, 6, 1.1, mau_b, "#ffe9a8")
    if ten == "buu-dien":
        V = [(math.sin(a) * 1.3, H + 1.6 + math.cos(a) * 1.3, D / 2 + .2) for a in np.linspace(0, TAU, 18, endpoint=False)]
        hop_nhe(k, c, 0, H + 1.5, D / 2 - .5, 5, 3.6, 1.2)
        with k.o("den"):
            k.them(V, [list(range(18))[::-1]], "#fff8e6")
        hop_nhe(k, "#33211a", 0, H + 1.95, D / 2 + .24, .1, .8, .04, day=True)
        hop_nhe(k, "#33211a", .25, H + 1.6, D / 2 + .24, .6, .1, .04, day=True)
    nhe_xong(k, ao=1.8)

# ===== CÂY XĂNG, GARA =====
def tru_bom(k, x, z):
    """Trụ bơm xăng hai mặt: màn số, vòi, ống cao su."""
    with k.tai(x, 0, z), k.chat("son"):
        k.hop("#c9ccc9", 0, 1.12, 0, .8, 1.55, .46, vat=.03).hop("#a8302c", 0, 2.02, 0, .84, .28, .5, vat=.03).hop("#5d6260", 0, .4, 0, .84, .12, .5, vat=.015)
        for s in (0, math.pi):
            with k.tai(0, 0, 0, ry=s):
                k.hop("#3a3f41", 0, 1.58, .235, .62, .42, .02, vat=.008)
                tam(k, "#a8302c", 0, .8, .232, .7, .5)
                for v in (1.66, 1.5):
                    with k.o("den"), k.chat("kinh"):
                        tam(k, "#b9c9a8", .02, v, .248, .42, .1)
                for q in (-.42, .42):
                    k.hop("#2d3032", q, 1.2, .1, .05, .3, .14, vat=.01)
                    k.ong("#1f2122", [(q, 1.75, .06), (q * 1.25, 1.45, .2), (q * 1.28, .75, .24), (q * 1.12, .62, .2), (q * 1.06, 1.1, .12)], .018, 5)
                    k.hop(("#3f6f4c", "#b98a35")[q > 0], q * 1.08, 1.26, .16, .05, .2, .07, rx=.35, vat=.01)


k = Nha("cay-xang")
with k.chat("be-tong"):
    for i in range(6):  # tấm bê tông đổ từng ô, có khe
        for j in range(4):
            k.hop("#a39f95", -7.5 + i * 3, .06, -4.5 + j * 3, 2.98, .12, 2.98, vat=.012, lech=.07)
with k.chat("son"):
    for x in (-4.5, 4.5):  # vết dầu và vạch dừng
        for dx in (-2.1, 2.1):
            tam(k, "#c9a63f", x + dx, .124, 1, .12, 6, rx=-math.pi / 2)
            for q in range(3):
                a = np.linspace(0, TAU, 12, endpoint=False)
                R = rgb.uniform(.15, .4) * (1 + .25 * np.sin(a * 3 + q))
                k.them(np.c_[x + dx * .55 + np.cos(a) * R, np.full(12, .1235 + q * .0004), -.8 + q * 1.5 - np.sin(a) * R * 1.4], [list(range(12))], "#6b675f")
    # mái che: khung diềm nhôm, dải đỏ, trần tôn có đèn
    k.hop("#dcdedb", 0, 5.02, 1, 15, .78, 9, vat=.04, chia=2.5)
    for ry, L, xa in bon_mat(15, 9):
        with k.tai(0, 5.0, 1, ry=ry):
            k.hop("#a8302c", 0, -.12, xa + .03, L + .16, .3, .1, vat=.02, chia=3)
            for i in range(1, round(L / 1.5)):
                thanh_det(k, "#a9aca9", -L / 2 + i * L / round(L / 1.5), .2, xa + .002, .02, .34, .01)
    for i in range(16):
        thanh(k, "#b5b8b4", -7 + i * .93, 4.625, 1, .03, .03, 8.8)
    for x in (-4.5, 4.5):
        k.hop("#d3d5d1", x, 2.5, 1, .46, 4.3, .46, vat=.03).hop("#a8302c", x, .95, 1, .5, .9, .5, vat=.02)
        for q in (1, -1):  # cọc chắn đầu đảo
            k.tien("#c9a63f", [(.3, .09), (1.0, .09), (1.05, .05)], 6, tam=(x, 1 + q * 2.2))
            k.tru("#33383a", x, .75, 1 + q * 2.2, .093, .093, .16, 6)
        for q in (-.4, 2.4):
            tru_bom(k, x, q)
        k.tien("#a8302c", [(.36, .08), (.8, .08), (.86, .04), (.92, .02)], 6, tam=(x + .45, 1))  # bình chữa cháy
    k.hop("#3c4144", 0, 6.0, 5.25, .1, .8, .1, vat=.01)
    for x in (-3, 3):
        k.hop("#6f7472", x, 5.7, 5.25, .1, .7, .1, vat=.01)
with k.chat("be-tong"):
    for x in (-4.5, 4.5):
        k.hop("#b5b0a4", x, .23, 1, 1.4, .24, 5.2, vat=.05)
bien(k, "XĂNG DẦU MIỀN TRUNG", 0, 6.0, 5.4, 7, 1.15, "#27496e")
with k.o("den"), k.chat("kinh"):
    for x in (-4.5, 0, 4.5):
        for q in (-1.4, 1, 3.4):
            tam(k, "#fbf8ec", x, 4.6, q + .7, 1.1, .5, rx=math.pi / 2)
nhe_xong(k)

k = Nha("gara")
k.mau_san = {"tuong": "#b9b6a8"}
with k.chat("be-tong"):
    for i in range(4):
        for j in range(3):
            k.hop("#8f8b82", -4.875 + i * 3.25, .05, -2.67 + j * 3.67, 3.23, .1, 3.65, vat=.01, lech=.08)
TU = (("a", (6.05, 3.7), (6.05, -2.65)), ("b", (6.05, -2.65), (-6.05, -2.65)), ("c", (-6.05, -2.65), (-6.05, 3.7)))
for ten, a, b in TU:  # vách ngoài và vách trong
    vach(k, a, b, 5.2, 0, oc=1.0, ban=.6)
    u = lambda p: (p[0] - math.copysign(.24, p[0]), p[1] + (.24 if p[1] < 0 else 0))
    vach(k, u(b), u(a), 5.2, 0, oc=1.0, ban=.5)
with k.chat("voi"), k.o("tuong"):
    for s in (1, -1):
        k.hop("#e6e6e6", s * 5.93, 2.6, 3.7, .3, 5.2, .3, vat=.02)
with k.chat("ton"):  # mái tôn trên vì kèo thép
    for i in range(6):
        k.hop(("#8d9a9e", "#83908f", "#98a3a4")[i % 3], -5.25 + i * 2.1, 5.36, .6, 2.12, .05, 7.2, rx=.012, vat=.008)
    k.hop("#7b8687", 0, 5.2, 4.18, 12.6, .3, .04, vat=.008)
with k.chat("son"):
    for z in (-2, .6, 3.4):
        thanh(k, "#7a3f33", 0, 5.18, z, 11.7, .1, .1)
        thanh(k, "#7a3f33", 0, 4.62, z, 11.7, .08, .08)
        for i in range(12):
            thanh(k, "#7a3f33", -5.35 + i * .97, 4.9, z, .05, .72, .05, rz=(.6, -.6)[i % 2])
    # cầu nâng hai trụ
    for s in (1, -1):
        k.hop("#2f5a80", s * 1.45 - .6, 1.75, .4, .3, 3.3, .36, vat=.02).hop("#3a3f41", s * 1.45 - .6, .14, .4, .7, .06, .9, vat=.01)
        k.hop("#c9a63f", s * 1.25 - .6, .62, .4, .2, .5, .42, vat=.02)
        for q in (1, -1):
            k.ong("#c9a63f", [(s * 1.2 - .6, .45, .4), (s * .55 - .6, .45, .4 + q * 1.1)], .06, 5)
            k.tru("#26282a", s * .55 - .6, .5, .4 + q * 1.1, .1, .1, .08, 6)
    k.hop("#2f5a80", -.6, 3.42, .4, 3.2, .14, .3, vat=.02)
    # tủ đồ nghề đỏ, bảng treo dụng cụ, bàn thợ
    k.hop("#8f2f29", 4.3, .78, -1.95, 1.5, 1.2, .62, vat=.02)
    for j in range(5):
        k.hop("#a23a33", 4.3, .34 + j * .22, -1.63, 1.4, .195, .03, vat=.01)
        thanh(k, "#b9bcb9", 4.3, .4 + j * .22, -1.605, 1.1, .02, .03)
    k.hop("#54605f", 1.6, 2.3, -2.36, 3.2, 1.3, .04, vat=.01)
    with k.chi("gan"):
        for i in range(17):
            h = rgb.uniform(.25, .75)
            thanh(k, ("#aeb2b0", "#8f2f29", "#2d3032", "#b98a35")[rgb.integers(4)], .2 + i * .175, 2.8 - h / 2, -2.32, .04, h, .03)
            thanh(k, "#aeb2b0", .2 + i * .175, 2.8 - h, -2.32, .085, .08, .03)
    for x in (.2, 3.0):
        for q in (-2.25, -1.6):
            thanh(k, "#4a5052", x, .5, q, .07, .8, .07)
    k.hop("#6f7371", 2.7, 1.0, -1.7, .24, .2, .2, vat=.03)
    # máy nén khí
    with k.tai(-2.7, .62, -1.9, rz=math.pi / 2):
        k.tien("#a23a33", [(-.65, .08), (-.6, .24), (-.5, .3), (.5, .3), (.6, .24), (.65, .08)], 10)
    k.hop("#3a3f41", -2.8, 1.06, -1.9, .5, .3, .34, vat=.03)
    for s in (1, -1):
        thanh(k, "#3a3f41", -2.7 + s * .4, .22, -1.9, .06, .26, .5)
    for i, (c, x) in enumerate((("#2f5a80", 5.3), ("#54605f", 5.35))):  # phuy dầu
        k.tien(c, [(.1, .28), (.12, .29), (.4, .285), (.42, .3), (.45, .285), (.7, .285), (.72, .3), (.75, .285), (.96, .29), (.98, .27)], 8, tam=(x, .2 + i * .75))
with k.chat("go-tron"):
    k.hop("#7a5c40", 1.6, .92, -1.92, 3.1, .09, .85, vat=.015)
with k.chat("cao-su"):
    for x, z, n in ((-4.7, -1.8, 5), (-5.2, -.5, 4), (-3.9, -2.0, 3)):
        for i in range(n):
            k.tien("#2a2c2d", [(.1 + i * .22, .2), (.105 + i * .22, .31), (.14 + i * .22, .345), (.27 + i * .22, .345), (.305 + i * .22, .31), (.31 + i * .22, .2), (.28 + i * .22, .19), (.13 + i * .22, .19), (.1 + i * .22, .2)], 9, dau=False, tam=(x + rgb.uniform(-.03, .03), z))
    a = np.linspace(0, TAU, 14, endpoint=False)
    for x, z, q in ((.2, 1.2, .5), (3.4, 2.4, .35), (-3.4, 3.0, .6)):  # vết dầu loang
        R = q * (1 + .2 * np.sin(a * 3 + x))
        k.them(np.c_[x + np.cos(a) * R, np.full(14, .102), z - np.sin(a) * R], [list(range(14))], "#4c4943")
bien(k, "SỬA XE Ô TÔ", 0, 6.05, 4.05, 10, 1.3, "#a5482f", phu="THAY NHỚT · VÁ LỐP · RỬA XE")
with k.chat("son"):
    for x in (-4.4, 0, 4.4):
        thanh(k, SAT, x, 5.75, 3.6, .06, .9, .06, rx=.5)
with k.o("den"), k.chat("kinh"):
    for z in (-.7, 2):
        for x in (-3, 3):
            thanh(k, "#f5efdc", x, 4.5, z, 1.8, .07, .12)
nhe_xong(k)

# ===== THÁP RÙA, TƯỢNG, ĐÀI PHUN NƯỚC, BÙNG BINH =====
k = Khoi("thap-rua")
k.tien("#7f9a58", [(-1.2, 5), (0, 4.4), (.3, 3.8)], 18)
for y, w, h in ((.2, 4.6, 2.6), (3, 3.6, 2.1), (5.3, 2.6, 1.6)):
    hop_nhe(k, "#c8bfa8", 0, y + h / 2, 0, w, h, w * .8)
    for m in range(4):
        with k.tai(0, 0, 0, ry=m * math.pi / 2):
            xa = (w * .4 if m % 2 == 0 else w / 2) + .02
            for x in ((-.9, 0, .9) if w > 3 else (0,)):
                with k.o("den"):
                    tam(k, "#4a4238", x * w / 4.6, y + h * .5, xa, .5, h * .55)
    hop_nhe(k, "#8f8672", 0, y + h + .1, 0, w + .4, .22, w * .8 + .4)
hop_nhe(k, "#a89f8a", 0, 7.7, 0, 2.4, 1.4, 2, tren=(.1, .1))
k.la("#5da047", (2.6, .3, 1), (.4, 1, .2), 1.6, .6, "#8fce52", .4)
nhe_xong(k)

k = Khoi("dai-phun")
DAF = "#b3aa98"
with k.chat("da"):
    k.tien(DAF, [(0, 4.7), (.12, 4.7), (.16, 4.55), (.52, 4.5), (.58, 4.68), (.72, 4.7), (.75, 4.66), (.75, 4.28), (.7, 4.22), (.3, 4.2)], 28, dau=False)
    k.tien("#7d8a85", [(.3, 4.25), (.3, .2)], 20, dau=False)
    with k.chi("gan"):
        for i in range(20):  # khe ghép phiến đá quanh thành bể
            a = i * TAU / 20
            thanh(k, "#8b8373", math.sin(a) * 4.5, .34, math.cos(a) * 4.5, .03, .36, .06, ry=a)
    # thân đài ba tầng tiện đá
    k.tien(DAF, [(.3, 1.1), (.62, 1.1), (.68, 1.0), (.75, .62), (.95, .5), (1.15, .3), (1.5, .24), (1.75, .3), (1.9, .42), (1.98, .62)], 14, dau=False)
    k.tien(DAF, [(1.93, .3), (1.98, .9), (2.1, 1.45), (2.26, 1.74), (2.36, 1.8), (2.4, 1.74), (2.33, 1.62), (2.2, 1.1), (2.16, .2)], 20, dau=False, nep=.035, so_nep=14)
    k.tien(DAF, [(2.16, .34), (2.4, .3), (2.55, .17), (2.85, .15), (3.05, .24), (3.12, .5), (3.24, .84), (3.34, .92), (3.38, .88), (3.3, .7), (3.24, .12)], 16, dau=False)
    k.tien(DAF, [(3.24, .16), (3.4, .13), (3.5, .2), (3.62, .2), (3.74, .1), (3.82, .04)], 10)
with k.chat("nuoc"):
    a = np.linspace(0, TAU, 41)[:-1]  # mặt nước lăn tăn
    R = (0.2, .9, 1.6, 2.3, 2.9, 3.5, 4.24)
    V = [(math.sin(q) * r_, .52 + .018 * math.sin(r_ * 7 + math.sin(q * 3) * 1.5) * (r_ < 4), math.cos(q) * r_) for r_ in R for q in a]
    C = np.array([mau("#7ba3a6") * (1.25 if 1.5 < r_ < 2.6 else .95) * rgb.uniform(.92, 1.08) for r_ in R for q in a])
    k.them(V, [[i * 40 + (j + 1) % 40, i * 40 + j, (i + 1) * 40 + j, (i + 1) * 40 + (j + 1) % 40][::1] for i in range(6) for j in range(40)], C)
    k.tien("#8fb3b5", [(2.31, 1.6), (2.315, .3)], 16, dau=False)
    k.tien("#8fb3b5", [(3.32, .74), (3.325, .12)], 12, dau=False)
    for i in range(12):  # tia phun vòng cung
        a = (i + .5) * TAU / 12
        t = np.linspace(0, 1, 9)
        P = [(math.sin(a) * (.12 + 2.55 * q), 3.7 + 1.75 * q - 4.95 * q * q + (.38 * math.sin(q * math.pi)), math.cos(a) * (.12 + 2.55 * q)) for q in t]
        k.ong("#dbe9ea", P, list(np.linspace(.012, .032, 9)), 5)
        with k.chi("gan"):
            for q in range(3):  # giọt văng nơi rơi xuống
                b = a + rgb.uniform(-.06, .06)
                rr = 2.65 + rgb.uniform(-.2, .25)
                k.cau("#dbe9ea", math.sin(b) * rr, .56 + rgb.uniform(0, .25), math.cos(b) * rr, .025, muc=1)
    k.ong("#dbe9ea", [(0, 3.8, 0), (0, 4.24, 0)], [.05, .015], 6)
    for i in range(26):  # rèm nước tràn từ hai đĩa
        a = i * TAU / 26 + rgb.uniform(-.06, .06)
        s, c = math.sin(a), math.cos(a)
        r0, y0, y1 = (1.78, 2.36, .52) if i % 13 < 8 else (.92, 3.36, 2.33)
        k.ong("#cfe0e1", [(s * r0, y0, c * r0), (s * (r0 + .1), y0 - .12, c * (r0 + .1)), (s * (r0 + .2), y1, c * (r0 + .2))], [.03, .022, .012], 4, det=.5)
nhe_xong(k)

# ===== NGOÀI ĐƯỜNG =====
k = Khoi("den-pho")  # đèn cao áp cần đơn
THEP_MA = "#8b9294"
with k.chat("be-tong"):
    k.hop("#8f8a7f", 0, .03, 0, .34, .06, .4, vat=.01)
with k.chat("kim-loai"):
    k.hop(THEP_MA, 0, .075, 0, .3, .03, .3, vat=.005)
    k.tien(THEP_MA, [(.09, .105), (.6, .1), (3.2, .083), (6.5, .062)], 6, dau=False)
    for i in range(4):
        with k.tai(0, .09, 0, ry=i * TAU / 4):
            k.hop(THEP_MA, 0, .09, .125, .012, .16, .06, vat=.003)
            with k.chi("gan"):
                k.tru("#5d6263", .11, .02, .11, .016, .016, .04, 6)
    k.hop("#7b8284", 0, .85, .092, .1, .34, .03, vat=.006)  # cửa đấu điện
    k.tru("#6d7375", 0, .85, .11, .012, .012, .012, 6)
    k.vanh("#7b8284", 0, 6.42, 0, .072, .016, canh=10, ngang=4)
    k.ong(THEP_MA, [(0, 6.4, 0), (0, 6.75, .06), (0, 6.98, .32), (0, 7.1, .8), (0, 7.17, 1.4), (0, 7.2, 1.72)], [.055, .05, .046, .042, .04, .038], 8)
with k.chat("son"):
    V = [(1.62, .05, 7.17, 7.25), (1.72, .1, 7.145, 7.27), (1.95, .165, 7.14, 7.275), (2.35, .17, 7.145, 7.26), (2.5, .13, 7.15, 7.23), (2.55, .07, 7.16, 7.2)]
    vo(k, "#6c7375", V, 5, 14)
    with k.chi("gan"):
        for i in range(6):
            thanh(k, "#596062", 0, 7.275, 1.9 + i * .06, .22, .02, .012)
with k.o("den"):
    tam(k, "#f4ead0", 0, 7.137, 2.13, .27, .46, rx=math.pi / 2)
nhe_xong(k, tia=6)

k = Khoi("den-giao-thong")
with k.chat("kim-loai"):
    k.hop("#6d7375", 0, .02, 0, .3, .04, .3, vat=.006)
    k.tien("#7d8486", [(.03, .09), (.5, .085), (.52, .07), (4.75, .055), (4.8, .03)], 6)
    k.hop("#6d7375", 0, .8, .07, .09, .26, .03, vat=.005)
    for y in (3.72, 4.68):
        k.hop("#5d6263", 0, y, .08, .07, .05, .16, vat=.006)
    for s in (1, -1):
        with k.chi("gan"):
            for q in (1, -1):
                k.tru("#5d6263", s * .11, .05, q * .11, .015, .015, .03, 6)
with k.chat("nhua"):
    for y in (3.8, 4.2, 4.6):  # ba hộp đèn ghép, mỗi hộp có vành và mũ che nắng
        k.hop("#24282a", 0, y, .19, .4, .385, .22, vat=.025)
        with k.tai(0, y, .3, rx=math.pi / 2):
            k.tien("#1b1e20", [(-.01, .175), (.025, .172), (.025, .142), (-.004, .14)], 12, dau=False)
        a = np.linspace(-.35, math.pi + .35, 12)
        P = [(math.cos(q) * r_, y + math.sin(q) * r_, zz) for r_, zz in ((.162, .315), (.17, .47), (.162, .47), (.152, .315)) for q in a]
        # mép mũ vát dần xuống hai bên
        P = [(x, yy, zz if zz < .4 else .36 + .13 * max(0, (yy - y) / .17 + .3) / 1.3) for x, yy, zz in P]
        k.them(P, [[i * 12 + j, (i + 1) * 12 + j, (i + 1) * 12 + j + 1, i * 12 + j + 1][::-1] for i in range(3) for j in range(11)], "#1f2325")
    k.hop("#24282a", 0, 4.81, .19, .3, .05, .18, vat=.015)
with k.chat("nhua"), k.chi("xa"):
    k.hop("#24282a", 0, 4.2, .19, .4, 1.25, .22)
nhe_xong(k, tia=6)
for ten, c, y in (("den-do", "#d8281e", 4.6), ("den-vang", "#e9a81e", 4.2), ("den-xanh", "#1fae5a", 3.8)):
    k = Khoi(ten)  # mặt đèn LED: chao lồi, chấm bóng xếp vòng
    with k.o("sang"), k.chat("nhua"), k.tai(0, y, .3, rx=math.pi / 2):
        m = mau(c)
        k.tien(m * .8, [(.012, .14), (.03, .132), (.045, .09), (.052, .04), (.053, .005)], 12, dau=False)
        with k.chi("gan"):
            for r_, n in ((.0, 1), (.036, 6), (.072, 12), (.108, 18)):
                for i in range(n):
                    a = i * TAU / n
                    h = .053 - r_ * r_ * 2.0
                    k.tien(np.clip(m * 1.3 + .12, 0, 1), [(h - .006, .014), (h + .006, .008)], 6, tam=(math.sin(a) * r_, math.cos(a) * r_))
    k.xong(dam=0)

k = Khoi("cot-dien")  # cột bê tông ly tâm, xà sắt, sứ, hộp công tơ, cáp quấn
with k.chat("be-tong"):
    k.tien("#a39e93", [(0, .2), (2.5, .18), (5, .158), (7.55, .135), (7.6, .1)], 8)
with k.chat("kim-loai"):
    for z in (.17, -.17):
        k.hop("#6f726c", 0, 7.05, z, 2.0, .08, .05, vat=.006)
    k.hop("#6f726c", 0, 6.45, .17, 1.3, .07, .05, vat=.006)
    for s in (1, -1):
        k.ong("#6f726c", [(s * .7, 7.02, .18), (s * .12, 6.5, .16)], .018, 5)
    for y in (6.45, 7.05, 5.75, 5.05):
        k.tru("#7d807a", 0, y, 0, .165, .168, .05, 8)
with k.chat("men"):
    for x in (-.9, -.45, .45, .9):  # sứ cách điện
        k.tien("#7a4a34", [(7.09, .03), (7.13, .055), (7.17, .035), (7.21, .055), (7.25, .035), (7.29, .045), (7.33, .02)], 6, tam=(x, .17))
    for x in (-.55, .55):
        k.tien("#d6d2c6", [(6.49, .03), (6.53, .045), (6.57, .03), (6.62, .02)], 6, tam=(x, .17))
with k.chat("son"):
    for i, (x, y) in enumerate(((-.17, 5.45), (.17, 5.45), (-.17, 4.95), (.17, 4.95))):
        k.hop(("#a9aca6", "#9a9d96")[i % 2], x, y, .32, .3, .42, .2, vat=.015)
        k.hop("#59686b", x, y + .06, .422, .18, .18, .012, vat=.004)
        k.tru("#d9d6ca", x, y + .06, .43, .07, .07, .005, 8)
    k.hop("#6f726c", 0, 5.2, .2, .62, .05, .05, vat=.005)
    k.hop("#c9a63f", 0, 2.2, .183, .2, .26, .01, vat=.003)  # biển nguy hiểm điện
    k.them([(-.06, 2.13, .19), (.06, 2.13, .19), (0, 2.25, .19)], [[0, 1, 2]], "#2a2c2d")
with k.chat("cao-su"):
    for i in range(7):  # cuộn cáp thừa treo trên cột
        k.vanh("#232526", .04 * math.sin(i * 2.1), 4.25 + .05 * math.cos(i * 1.7), .2 + i * .02, .3 + .035 * math.sin(i * 1.3), .014, rx=math.pi / 2 + .1 * math.sin(i), rz=.2 * math.cos(i), canh=14, ngang=4)
    for i in range(6):  # bó dây chạy dọc cột
        a = -.7 + i * .28
        k.ong("#232526", [(math.sin(a) * (.2 + .02 * (j % 2)), y, math.cos(a) * (.2 + .015 * (j % 2))) for j, y in enumerate((3.0, 4.0, 4.7, 5.6, 6.4, 7.0))], .013, 4)
    for i in range(9):  # dây võng từ xà xuống hộp công tơ và ra hai đầu xà
        x0, x1 = rgb.uniform(-.95, .95), rgb.uniform(-.25, .25)
        y1 = rgb.uniform(5.6, 6.2)
        k.ong("#2a2c2e", [(x0, 7.02, .2), (x0 * .8 + x1 * .2, 6.6 - rgb.uniform(0, .4), .26), (x1, y1 - .1, .3), (x1 * .6, y1 - .35, .24)], .009, 4)
nhe_xong(k, tia=6)

k = Khoi("tram-buyt")
with k.chat("gach-via"):
    k.hop("#a49e92", 0, .08, 0, 4.6, .16, 1.9, vat=.02)
SON_T = "#3b5a58"
with k.chat("son"):
    for x in (-2, 0, 2):
        k.hop(SON_T, x, 1.42, -.72, .1, 2.54, .1, vat=.012).hop("#4a5150", x, .175, -.72, .22, .03, .2, vat=.005)
        k.ong(SON_T, [(x, 2.35, -.68), (x, 2.6, -.4), (x, 2.7, .3), (x, 2.68, .85)], .035, 6)
        with k.chi("gan"):
            for s in (1, -1):
                k.tru("#8b8f8d", x + s * .08, .2, -.66, .012, .012, .025, 6)
    k.hop(SON_T, 0, 2.7, .92, 4.8, .16, .06, vat=.015).hop(SON_T, 0, 2.62, -.86, 4.8, .1, .06, vat=.012)
    for v in (.62, 2.2):
        k.hop(SON_T, 0, v, -.72, 3.9, .05, .05, vat=.008)
    for x in (-1.2, -.4, .4, 1.2):  # chân ghế
        k.hop("#4a5150", x, .38, -.36, .05, .44, .34, vat=.006)
    # bản đồ tuyến và áp phích trên vách
    for x, w, c in ((-1.0, 1.3, "#d8d2c0"), (1.0, 1.0, "#b9c6c0")):
        k.hop("#7d8583", x, 1.45, -.67, w, 1.15, .035, vat=.006)
        tam(k, c, x, 1.45, -.65, w - .08, 1.07)
    with k.chi("gan"):
        for i, c in enumerate(("#a8302c", "#33607a", "#4f7050", "#b98a35")):
            P = [(-1.55 + j * .18, 1.1 + i * .2 + .1 * math.sin(j * 1.3 + i * 2), -.645) for j in range(7)]
            k.ong(c, P, .012, 4)
            for p in P[::2]:
                k.cau("#f1eee4", *p, .02, muc=1)
        for i in range(5):
            tam(k, "#6f7a76", 1.0, 1.85 - i * .17, -.645, (.7, .82, .6, .8, .5)[i], .06)
with k.chat("ton"):
    k.hop("#8fa19f", 0, 2.78, .03, 4.8, .035, 1.86, rx=-.04, vat=.006)
with k.chat("kinh"):
    for x in (-1, 1):
        k.hop("#8aa3a6", x, 1.41, -.72, 1.84, 1.5, .012, vat=.002)
with k.chat("go-tron"):
    for i in range(4):
        k.hop("#8a623f", 0, .62, -.5 + i * .095, 3.2, .035, .08, vat=.006, lech=.08)
    for i in range(2):
        k.hop("#8a623f", 0, .86 + i * .13, -.6 - i * .02, 3.2, .09, .03, rx=-.12, vat=.006, lech=.08)
with k.chat("kim-loai"):  # cột biển dừng
    k.ong("#8b9092", [(2.38, .16, .55), (2.38, 2.66, .55)], .032, 8)
with k.o("den"), k.chat("nhua"):
    k.hop("#c99a2e", 2.38, 2.2, .55, .08, .62, .62, vat=.015)
chu(k, "BUS", 2.424, 2.27, .55, .17, "#2a3a55", .5, math.pi / 2, o="goc", chat="son")
chu(k, "BUS", 2.336, 2.27, .55, .17, "#2a3a55", .5, -math.pi / 2, o="goc", chat="son")
with k.chat("son"):
    for s in (1, -1):
        tam(k, "#f1eee4", 2.38 + s * .043, 2.03, .55, .5, .13, s * math.pi / 2)
nhe_xong(k, tia=8)

k = Khoi("thung-rac")  # thùng nhựa 240 lít có bánh
XR = "#39604a"
with k.chat("nhua"):
    V = [(.055, .235, .24, 0, .02), (.07, .25, .255, 0, .02), (.5, .28, .29, 0, .01), (.93, .31, .33, 0, 0), (.95, .335, .355, 0, 0), (1.0, .335, .355, 0, 0)]
    a = np.linspace(0, TAU, 28, endpoint=False) + .11
    e = lambda q: math.copysign(abs(q) ** .32, q)
    P = np.array([(e(math.cos(q)) * rx, y, e(math.sin(q)) * rz + dz) for y, rx, rz, _, dz in V for q in a])
    C = np.outer([(.75 + .3 * p[1]) * rgb.uniform(.92, 1.04) for p in P], mau(XR))
    n = 28
    k.them(P, [[i * n + (j + 1) % n, i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n] for i in range(5) for j in range(n)] + [list(range(n))], C)
    # nắp vồng có gờ, tay kéo sau, bản lề
    P = np.array([(e(math.cos(q)) * rx, y, e(math.sin(q)) * rz + .015) for y, rx, rz in ((1.0, .36, .375), (1.035, .36, .375), (1.06, .33, .345), (1.085, .2, .22), (1.09, .02, .02)) for q in a])
    k.them(P, [[i * n + (j + 1) % n, i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n] for i in range(4) for j in range(n)] + [list(range(4 * n, 5 * n))[::-1], list(range(n))], tron(XR, "#1d2f25", .25))
    k.ong("#2d4a39", [(-.24, .96, -.33), (-.24, 1.0, -.41), (.24, 1.0, -.41), (.24, .96, -.33)], .016, 6)
    for x in (-.2, .2):
        k.hop("#2d4a39", x, 1.03, -.36, .09, .05, .06, vat=.01)
    k.hop("#2d4a39", 0, .985, .4, .3, .03, .05, vat=.008)
    for x in (-.17, 0, .17):  # gân dọc thân
        k.hop(tron(XR, "#1d2f25", .15), x, .3, .286, .035, .36, .014, rx=.08, vat=.004)
    for s in (1, -1):
        with k.tai(s * .27, .1, -.25, rz=math.pi / 2):
            k.tien("#7d8280", [(-.028, .05), (.028, .05)], 6)
with k.chat("cao-su"):
    for s in (1, -1):
        with k.tai(s * .27, .1, -.25, rz=math.pi / 2):
            k.tien("#222425", [(-.025, .06), (-.025, .092), (-.015, .1), (.015, .1), (.025, .092), (.025, .06)], 8, dau=False)
    k.ong("#33383a", [(-.27, .1, -.25), (.27, .1, -.25)], .012, 6)
with k.chat("son"):  # nhãn tái chế
    tam(k, "#d9d6ca", 0, .66, .318, .26, .2, rx=.08)
    for i in range(3):
        with k.tai(0, .66, .3215, rx=.08, rz=i * TAU / 3):
            k.them([(-.045, .03, 0), (.02, .03, 0), (.02, .015, 0), (.05, .04, 0), (.02, .068, 0), (.02, .052, 0), (-.045, .052, 0)], [[0, 1, 5, 6], [2, 3, 4]], "#3f7a52")
nhe_xong(k, tia=6)

k = Khoi("ban-ghe-nhua")  # bàn ghế nhựa quán cóc: mặt có khe thoáng, chân máng chữ V
with k.chat("nhua"):
    def ghe(c, w, h, day_):
        m = mau(c)
        k.hop(m, 0, h - .012, 0, w, .024, w, vat=.01)
        for s in (0, 1, 2, 3):
            with k.tai(0, 0, 0, ry=s * math.pi / 2):
                k.hop(m * .9, 0, h - .045, w / 2 - .008, w - .03, .06, .012, vat=.004)
                thanh(k, m * .85, 0, h * .4, w / 2 + day_ * .55 - .006, w * .95, .025, .012)
                e, d = w / 2 - .005, w / 2 + day_  # chân: hai má vuông góc, choãi ra dưới
                t = w * .16
                P = [(e - t, h - .03, e), (e, h - .03, e), (e, h - .03, e - t), (d - t * .7, 0, d), (d, 0, d), (d, 0, d - t * .7)]
                k.them(P, [[3, 4, 1, 0], [4, 5, 2, 1]], m * .92)
                k.them(np.array(P) - (.008, 0, .008), [[0, 1, 4, 3], [1, 2, 5, 4]], m * .6)
        with k.chi("gan"):
            for i in range(5):
                thanh(k, m * .45, (i - 2) * w * .13, h + .0003, 0, w * .045, .001, w * .5)
    ghe("#a3322b", .7, .5, .03)
    for i in range(4):
        a = i * TAU / 4 + .78 * 2
        with k.tai(math.sin(a) * .82, 0, math.cos(a) * .82, ry=a + (.12, -.2, .07, -.1)[i]):
            ghe(("#33588c", "#33588c", "#3b6496", "#2e507f")[i], .3, .31, .028)
    k.tien("#b9b5a8", [(.5, .04), (.6, .045), (.605, .04), (.56, .036)], 6, dau=False, tam=(.2, -.18))  # ống đũa
    with k.chi("gan"):
        for i in range(7):
            k.ong("#b08c5c", [(.2 + .02 * math.cos(i), .52, -.18 + .02 * math.sin(i)), (.2 + .045 * math.cos(i * 1.9), .605 + .004 * i, -.18 + .045 * math.sin(i * 1.9))], .004, 4)
with k.chat("men"):
    for x, z in ((-.12, .14), (.16, .12)):
        k.tien("#e4e0d3", [(.5, .04), (.512, .045), (.54, .085), (.568, .1), (.57, .096), (.545, .08), (.53, .01)], 8, dau=False, tam=(x, z))
        k.tien("#9c5a34", [(.55, .084), (.552, .01)], 8, tam=(x, z))
    k.tien("#6d2f24", [(.5, .025), (.57, .027), (.59, .012), (.608, .012)], 6, tam=(.06, -.24))
nhe_xong(k, tia=6)

k = Khoi("rao-chan")  # rào chắn công trường: hai chân chữ A sắt góc, ván phản quang sọc chéo
with k.chat("son"):
    for y, h in ((.74, .24), (.4, .16)):
        n, w = 9, 2.0
        k.hop("#d9d5c9", 0, y, 0, w, h, .03, vat=.005)
        for ra in (1, -1):
            for i in range(-1, n):
                x0, b = -w / 2 + i * w / (n - .5), w / (n - .5) / 2
                P = np.clip([x0, x0 + b, x0 + b + h, x0 + h], -w / 2 + .006, w / 2 - .006)
                if P[2] - P[0] > .02:
                    k.them([(P[0], y - h / 2 + .006, ra * .0162), (P[1], y - h / 2 + .006, ra * .0162), (P[2], y + h / 2 - .006, ra * .0162), (P[3], y + h / 2 - .006, ra * .0162)], [[0, 1, 2, 3][::ra]], "#b5392c") if P[1] - P[0] > .01 and P[2] - P[3] > .01 else None
with k.chat("kim-loai"):
    for x in (-.75, .75):
        for s in (1, -1):
            k.hop("#5a6062", x, .43, s * .1, .045, .88, .03, rx=-s * .19, vat=.005)
            k.hop("#4a5052", x, .015, s * .175, .1, .03, .05, vat=.006)
        k.hop("#5a6062", x, .2, 0, .03, .03, .28, vat=.004)
        for y in (.74, .4):
            with k.tai(x, y, .03, rx=math.pi / 2), k.chi("gan"):
                k.tru("#8b9092", 0, 0, 0, .014, .016, .02, 6)
nhe_xong(k, tia=6)

k = Khoi("quay-via-he")  # xe đẩy hàng rong có ô
hop_nhe(k, "#d9a05a", 0, .75, 0, 1.6, .7, .8, day=True)
for x in (-.6, .6):
    k.vanh("#22252b", x, .3, .44, .26, .05, rx=math.pi / 2, canh=12, ngang=5)
k.ong("#e9eef0", [(0, 1, 0), (0, 2.5, 0)], .03, 5)
with k.o("mau"):
    for i in range(10):
        a, b = i * TAU / 10, (i + 1) * TAU / 10
        k.them([(0, 2.75, 0), (math.sin(a) * 1.4, 2.25, math.cos(a) * 1.4), (math.sin(b) * 1.4, 2.25, math.cos(b) * 1.4)], [[0, 1, 2]], ("#ffffff", "#e6e6e6")[i % 2])
for i in range(8):
    k.cau(("#ff9a1f", "#8fce52", "#e8442e")[i % 3], -.6 + i * .17, 1.18, .1 * (-1) ** i, .12, muc=1)
nhe_xong(k, tia=8)
k = Khoi("cong-dien-tu")  # cổng đường đua, mục tiêu bay
k.vanh("#ffffff", 0, 0, 0, 4, .22, rx=math.pi / 2, canh=28, ngang=6)
k.xong(dam=0)

# ===== PHỐ CỔ: nhà vàng ngói âm dương =====
def den_long(k, x, y, z, r, c, o="goc"):
    """Đèn lồng Hội An: gọng tre căng lụa nổi múi, tua chỉ."""
    with k.o(o), k.chat("son"):
        a = np.linspace(-1.2, 1.2, 9)
        V = [(y + math.sin(q) * r * .95, r * math.cos(q) ** .8) for q in a]
        n = 16
        P = np.array([(x + math.sin(j * TAU / n) * R * (1 if j % 2 else .93), yy, z + math.cos(j * TAU / n) * R * (1 if j % 2 else .93)) for yy, R in V for j in range(n)])
        f = np.array([(1 if j % 2 else .7) * (.75 + .35 * math.cos(q)) for q in a for j in range(n)])
        k.them(P, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(8) for j in range(n)], np.outer(f, mau(c)))
    with k.chat("go-tron"):
        for s in (1, -1):
            k.tien("#3b271b", [(y + s * r * .93 - .02, r * .42), (y + s * r * .93 + .02, r * .42)], 6, tam=(x, z))
        k.ong("#3b271b", [(x, y + r, z), (x, y + r * 1.5, z)], .008, 4)
        k.ong("#a8742e", [(x, y - r * .9, z), (x, y - r * 1.35, z), (x, y - r * 2.1, z)], [.012, .03, .038], 5)


for ten, tang, W, chu_bien, c_cua, vang in (("co-a", 1, 7, "TIỆM TRÀ", "#5b3a26", "#d3a24c"), ("co-b", 2, 7, "HIỆU VẢI", "#50614f", "#cf9a45"), ("co-c", 2, 9, "NHÀ CỔ PHÚC AN", "#4a3020", "#d8ac5a")):
    k = Nha(ten)
    k.mau_san = {"tuong": vang}
    D, T = 9, 3.2
    H, z = T * tang, D / 2
    n = 3 if W < 8 else 4
    GO, GO2 = "#4c3122", "#6b4730"
    with k.chat("da"):
        k.hop("#8f8778", 0, .1, .3, W + .2, .2, D + .8, vat=.03)
        for i in range(n):
            k.hop("#7f786b", -W / 2 + (i + .5) * W / n, .05, z + 1.0, W / n - .04, .12, .5, vat=.02)
    with k.chat("be-tong"):
        k.hop("#a37a5c", 0, .215, z + .33, W + .1, .03, .72, vat=.008)
    lo = []
    for i in range(n):  # cửa bức bàn, ván ghép
        x, w = -W / 2 + (i + .5) * W / n, W / n * .8
        lo.append((x - w / 2 + W / 2, x + w / 2 + W / 2, 0, 2.45))
        giua = i == n // 2
        if giua:  # gian giữa mở cửa nhìn vào nhà
            hoc(k, x, .22, z - .18, w, 2.43, 1.5, "#a8855a", "#7d5c48")
            with k.chat("go-tron"):
                for s in (1, -1):
                    k.hop(GO2, x + s * (w / 2 - .05), 1.42, z - .5, .05, 2.3, .62, vat=.01)
                    k.hop(GO, x + s * (w / 2 - .03), 1.42, z - .1, .08, 2.42, .16, vat=.01)
                k.hop(GO, x, .75, z - 1.35, 1.2, .9, .45, vat=.02).hop(GO, x, .28, z - .06, w, .12, .14, vat=.02)
                for q in range(5):
                    k.tien(("#c9c2ae", "#54748a", "#8a4a35")[q % 3], [(1.2, .06), (1.3, .09), (1.42, .05), (1.46, .06)], 6, tam=(x - .44 + q * .22, z - 1.35))
        else:
            cua_van(k, x, .2, z - .08, w, 2.45, 4, c_cua if tang > 1 else GO2)
        with k.chat("go-tron"):
            k.hop(GO, x, 2.72, z + .03, w + .1, .12, .1, vat=.015)
            for s in (1, -1):  # mắt cửa
                with k.tai(x + s * .22, 2.72, z + .09, rx=math.pi / 2):
                    k.tien("#a8742e", [(-.02, .075), (.02, .075), (.035, .03)], 6)
    # cột hiên kê đá, kèo, đòn tay
    with k.chat("go-tron"):
        for i in range(n + 1):
            x = min(max(-W / 2 + i * W / n, -W / 2 + .12), W / 2 - .12)
            k.tien(GO, [(.36, .085), (1.4, .095), (2.72, .08)], 6, dau=False, tam=(x, z + 1.0))
            k.hop(GO, x, 2.92, z + .62, .08, .16, 1.35, rx=.36, vat=.015)
            k.hop(GO2, x, 2.5, z + .5, .07, .13, 1.05, vat=.015)
        k.hop(GO, 0, 2.74, z + 1.02, W, .15, .1, vat=.015)
        for i in range(int(W / .42)):
            with k.chi("gan"):
                thanh(k, GO2, -W / 2 + .2 + i * (W - .4) / (int(W / .42) - 1), 3.0, z + .68, .05, .06, 1.42, rx=.36)
    with k.chat("da"):
        for i in range(n + 1):
            x = min(max(-W / 2 + i * W / n, -W / 2 + .12), W / 2 - .12)
            k.tien("#8d877a", [(.0, .17), (.14, .17), (.2, .15), (.3, .15), (.37, .11)], 6, tam=(x, z + 1.0))
    doc_ngoi(k, -W / 2 - .2, W / 2 + .2, (2.84, z + 1.42), (3.36, z), .28, 5, "#7d5743")
    if tang == 2:
        for i in range(n):
            x = -W / 2 + (i + .5) * W / n
            lo.append((x - .55 + W / 2, x + .55 + W / 2, T + .55, T + 2.55))
            cua_van(k, x, T + .75, z - .08, 1.1, 2.0, 2, "#40594d", kinh=.4)
        with k.chat("go-tron"):
            k.hop(GO2, 0, T + .4, z + .38, W, .1, .8, vat=.015)
            k.hop(GO, 0, T + 1.2, z + .72, W, .08, .09, vat=.015).hop(GO, 0, T + .56, z + .72, W, .06, .07, vat=.01)
            m = int(W / .16)
            with k.chi("xa"):  # con tiện nhìn xa chỉ còn một dải gỗ mờ
                thanh(k, "#5a4030", 0, T + .87, z + .72, W, .34, .02)
            for i in range(m + 1):
                x = -W / 2 + .04 + i * (W - .08) / m
                if i % 11 == 0:
                    k.hop(GO, x, T + .82, z + .72, .09, .84, .09, vat=.01)
                else:
                    with k.chi("gan"):
                        k.tien(GO2, [(T + .58, .014), (T + .7, .03), (T + .85, .017), (T + 1.0, .03), (T + 1.17, .014)], 5, dau=False, tam=(x, z + .72))
            for x in np.linspace(-W / 2 + .06, W / 2 - .06, n + 1):
                k.hop(GO, x, T + 1.9, z + .72, .09, 2.6, .09, vat=.012)
    vach(k, (-W / 2, z), (W / 2, z), H, .2, lo=lo, oc=.55, ban=.62, co=1.5, mx="#3d3128", den=0)
    for s in (1, -1):
        a, b = ((W / 2, z), (W / 2, -z)) if s > 0 else ((-W / 2, -z), (-W / 2, z))
        vach(k, a, b, H, .2, oc=.7, ban=.85, co=1.7)
    ls = [(q, q + .9, t * T + 1.1, t * T + 2.1) for t in range(tang) for q in (1.1, W - 2.0)]
    dat, ry = vach(k, (W / 2, -z), (-W / 2, -z), H, .2, lo=ls, oc=.7, ban=.8, co=1.7, mx="#3f4f42", den=0)
    with k.chat("go-tron"):
        for q in ls:
            with k.tai(*dat((q[0] + q[1]) / 2, (q[2] + q[3]) / 2, -.06), ry=ry):
                for s in (1, -1):
                    k.hop("#4d5f50", s * .225, 0, 0, .43, .98, .04, vat=.01)
                    for j in (-.3, .3):
                        thanh(k, "#40513f", s * .225, j, .025, .4, .06, .02)
    mai_hai_doc(k, W, D, H + .2, 2.1, .35, .28, 11, "#7d5743", "#a59c8a", ban=.8)
    with k.chat("be-tong"):  # đầu nóc đắp vữa cong
        for s in (1, -1):
            for q in (1, -1):
                k.ong("#a59c8a", [(s * W / 2 + s * .28, H + 2.36, 0), (s * W / 2 + s * .28, H + 2.18, q * .4), (s * W / 2 + s * .28, H + 1.95, q * .75)], [.13, .11, .07], 6)
            k.hop("#a59c8a", s * (W / 2 + .1), H + 2.42, 0, .55, .24, .2, vat=.06)
    with k.chat("go-tron"):  # hoành phi trên cửa giữa
        x = -W / 2 + (n // 2 + .5) * W / n
        k.hop("#3a231a", x, 2.42, z + 1.1, 1.9, .42, .06, vat=.012)
    chu(k, chu_bien, x, 2.42, z + 1.135, .19, "#c79a45", 1.65, o="goc", chat="son")
    for i in range(n):  # đèn lồng dưới hiên
        if i != n // 2:
            den_long(k, -W / 2 + (i + .5) * W / n, 2.2, z + 1.0, .19, ("#a83226", "#c98a2c", "#9c3a5c")[i % 3])
    # giàn hoa giấy leo góc hiên
    with k.chat("go-tron"):
        k.ong("#6d5a45", [(-W / 2 + .05, .1, z + 1.25), (-W / 2 + .12, 1.2, z + 1.2), (-W / 2 + .02, 2.3, z + 1.3), (-W / 2 + .3, 3.1, z + 1.2), (-W / 2 + 1.4, 3.45, z + .9)], [.05, .045, .04, .03, .015], 6)
    for i, (x, y, rx, ry_) in enumerate(((.25, 3.25, .5, .3), (.95, 3.38, .55, .28), (1.75, 3.35, .5, .22), (.05, 2.7, .28, .4))):
        tan_la(k, -W / 2 + x, y, z + 1.05 - (i == 1) * .2, rx, ry_, .42, (130, 130, 90, 80)[i], .16, hoa=("#b23a78", "#a8326e")[i % 2], ty=.6)
    chau_cay(k, W / 2 - .55, .2, z + .72, .75, 22, "#7f5a44")
    nhe_xong(k, xa=3600)

k = Khoi("day-den-long")  # dây đèn lồng giăng ngang phố, dài 9 m theo trục x
P = [(x, 4.4 + (x / 4.5) ** 2 * .9, 0) for x in np.linspace(-4.5, 4.5, 15)]
with k.chat("cao-su"):
    k.ong("#2a2624", P, .014, 5)
    k.ong("#2a2624", [(x, y + .03 + .02 * math.sin(i * 2.2), .015) for i, (x, y, _) in enumerate(P)], .007, 4)
for i, c in enumerate(("#b32d22", "#cf8f2a", "#a8386a", "#3f7f95", "#6f8f3f", "#cf8f2a", "#b32d22")):
    x = -3.6 + i * 1.2
    r_ = (.29, .25, .3, .27, .25, .3, .27)[i]
    y = 4.4 + (x / 4.5) ** 2 * .9 - r_ * 1.5
    den_long(k, x, y, 0, r_, c, "den")
nhe_xong(k, dam=.2, tia=6)

# ===== CHÙA CẦU =====
k = Khoi("chua-cau")
L = 18
for i in range(12):
    t0, t1 = i / 12, (i + 1) / 12
    f = lambda t: 1.1 * math.sin(math.pi * t)
    x0, x1 = -L / 2 + t0 * L, -L / 2 + t1 * L
    k.them([(x0, .3 + f(t0), 2.6), (x1, .3 + f(t1), 2.6), (x1, .3 + f(t1), -2.6), (x0, .3 + f(t0), -2.6)], [[0, 1, 2, 3]], "#8a5a3a", lech=.1)
    for s in (1, -1):
        k.them([(x0, -1.2, s * 2.6), (x1, -1.2, s * 2.6), (x1, .3 + f(t1), s * 2.6), (x0, .3 + f(t0), s * 2.6)], [[0, 1, 2, 3] if s > 0 else [3, 2, 1, 0]], "#c98a5c")
for s in (1, -1):
    for i in range(7):
        x = -7.5 + i * 2.5
        hop_nhe(k, "#7a2a1c", x, 2.6, s * 2.3, .28, 3.6, .28)
    hop_nhe(k, "#7a2a1c", 0, 1.9, s * 2.35, 15.4, .14, .12, day=True)
    hop_nhe(k, "#a8412a", 0, 1.3, s * 2.35, 15.4, .7, .06, day=True)
    for i in range(3):
        k.vanh("#5a3a2a", -5 + i * 5, -.2, s * 2.62, 1.0, .14, rx=math.pi / 2, canh=16, ngang=5)
hop_nhe(k, "#7a2a1c", 0, 4.4, 0, 16.4, .3, 5.4)
mai_ngoi(k, 18.4, 7.4, 1.9, 13, 4.5, up=.7, cot=.7, hang=3, c1="#8a5a42", o="goc", dau_dao=.6, bo="#cfe0d8")
hop_nhe(k, "#e8c987", 0, 2.8, -4.2, 6, 4, 3.4)
mai_ngoi(k, 7.4, 4.8, 1.4, 4, 5, up=.5, cot=.7, hang=3, c1="#8a5a42", o="goc", dau_dao=.4, bo="#cfe0d8")
nhe_xong(k, ao=1.6)

# ===== HỘI QUÁN =====
k = Khoi("hoi-quan")
hop_nhe(k, "#a8a093", 0, .3, 0, 17, .6, 13)
hop_nhe(k, "#e0b050", 0, 2.7, -1, 15, 4.2, 9)
for x in (-6, -2.6, 2.6, 6):
    k.tien("#9c2519", [(.6, .3), (.8, .24), (4.7, .22)], 8, tam=(x, 5))
    with k.o("den"):
        k.tien("#e8302a", [(3.4, .12), (3.6, .34), (3.9, .4), (4.2, .34), (4.4, .12)], 10, tam=(x * .7, 5.4))
for x in (-4.6, 0, 4.6):
    hop_nhe(k, "#7a1a12", x, 2.2, 3.55, 3 if x == 0 else 2.2, 3.1, .1)
    k.vanh("#e0ae2c", x, 2.6, 3.64, .5, .06, rx=math.pi / 2, canh=16, ngang=4)
mai_ngoi(k, 18, 13.4, 2.6, 11, 4.7, up=1.3, cot=.7, hang=4, c1="#3f7f6a", o="goc", dau_dao=1.1, bo="#e0ae2c")
for s in (1, -1):
    t = np.linspace(0, 1, 16)
    k.ong("#e8742a", np.stack([s * (1 + t * 4), 7.7 + .25 * np.sin(t * 12) + .8 * np.clip(t - .75, 0, 1) * 3, 0 * t], 1), .17 * (1.1 - t * .8), 6, c2="#f0c14b")
k.cau("#f2b72e", 0, 8, 0, .4, muc=2)
nhe_xong(k, ao=1.6)
xuat("thanh-pho", 1.2)
