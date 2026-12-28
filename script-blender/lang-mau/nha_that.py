"""Nhà cửa Làng mẫu bản chân thực: chất liệu ảnh chụp Poly Haven (CC0), mái lợp từng viên ngói, thêm chân tường và mi cửa.
Dáng nhà, chỗ đứng, tường chắn lấy nguyên từ nha.py; mỗi nhà ra một file riêng thêm đuôi -that, bản cũ vẫn còn.

    python script-blender/lang-mau/nha_that.py [thư mục ảnh Poly Haven]     xuất .glb; có thư mục ảnh thì làm lại chat-lieu/that-*
    kéo file này thả vào chay-script.bat                                    xuất cả .blend
Mái ngói có hai phần: "gan" là từng viên ngói, "xa" là mái phẳng dùng khi đứng xa (lang.js tự đổi).
"""
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import khoi  # noqa: E402
import nha  # noqa: E402
import numpy as np  # noqa: E402
from khoi import Khoi, dv, mau  # noqa: E402

# tên chất liệu mới: (ảnh Poly Haven, cỡ thật một lần lặp tính bằng mét)
ANH = {"that-tuong": ("yellow_plaster", 2), "that-go": ("wood_table_001", 1.5), "that-voi": ("plastered_wall_05", 2.6), "that-san": ("terracotta_floor_tiles", 2.08), "that-ngoi": ("white_plaster_rough_02", 1.2)}
TONG = {"that-tuong": "#e0b67c", "that-go": "#80522f", "that-san": "#a86c50", "that-voi": "#ece8e0", "that-ngoi": "#d6c5ae"}
NHAM = {"that-go": .74, "that-san": .82, "that-voi": .9, "that-ngoi": .9}
for ten, (_, co) in ANH.items():
    khoi.CHAT[ten] = (co, 1, 0)
DOI = {"voi": "that-voi", "go": "that-go", "gach-san": "that-san"}
rng = np.random.default_rng(12)


def lam_anh(nguon):
    """Chép ảnh Poly Haven vào chat-lieu/ theo cách đặt tên của làng (arm = bóng khe, nhám, kim loại)."""
    from PIL import Image
    for ten, (f, _) in ANH.items():
        for duoi, ra in (("Diffuse", "mau"), ("nor_gl", "noi"), ("arm", "nham")):
            a = np.asarray(Image.open(Path(nguon) / f"{f}_{duoi}.jpg").convert("RGB").resize((1024, 1024)), float) / 255
            if ra == "mau" and ten in TONG:  # đưa màu trung bình về tông nhà quê, giữ nguyên vân
                a = np.clip(a ** 2.2 * mau(TONG[ten]) / (a ** 2.2).mean((0, 1)), 0, 1) ** (1 / 2.2)
            if ra == "nham" and ten in NHAM:
                a[..., 1] = NHAM[ten] + (a[..., 1] - a[..., 1].mean()) * .6
            Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype("u1")).save(khoi.kho.GOC / "chat-lieu" / f"{ten}-{ra}.jpg", quality=84, optimize=True)


class KhoiThat(Khoi):
    vang = False  # nhà ba gian dùng vữa vàng

    def luoi(self, chat, P, F, c="#ffffff", N=None, uv=None, doc=None):
        c = mau(c)
        ra = DOI.get(chat, chat)
        if chat == "go":
            tb = c.reshape(-1, 3).mean(0)
            if tb[0] > tb[1] > tb[2] and tb[0] > 1.7 * tb[2]:  # gỗ mộc: ảnh gỗ đã có màu, chỉ giữ chút khác biệt sáng tối
                c = np.clip(c / np.array([.2, .085, .035]), .35, 1.5) ** .7 * [.7, .66, .62]
            else:  # gỗ sơn màu giữ như cũ
                ra = "go"
        elif chat == "voi" and self.vang:
            ra, c = "that-tuong", np.clip(c / np.maximum(np.max(c), .75), 0, 1) ** 1.15
        elif chat == "gach-san":
            c = np.clip(c / np.maximum(np.max(c), .75), 0, 1) ** .6
        super().luoi(ra, P, F, c, N, uv, doc)

    def hop(self, chat, x, y, z, w, h, d, c="#ffffff", vat=0, bo="", toi=0.0):
        if chat == "go" and not vat and min(w, h, d) > .035:
            vat = min(.012, min(w, h, d) * .16)
        super().hop(chat, x, y, z, w, h, d, c, vat, bo if not vat else "", toi)

    def tuong(self, chat, a, b, cao, day=.2, y=0, lo=(), c="#ffffff", ban=.45, cham=True):
        t_ = super().tuong(chat, a, b, cao, day, y, lo, c, ban, cham)
        if chat == "voi" and cao > 2.2 and y + self.T[1] < .7:  # chân tường trát xi măng, mặt ngoài
            a, b = np.asarray(a, float), np.asarray(b, float)
            L = np.linalg.norm(b - a)
            t = (b - a) / L
            n = np.array([-t[1], t[0]])
            moc = sorted({0, L, *[v for q in lo if q[2] < .4 for v in q[:2]]})
            for p, q in zip(moc, moc[1:]):
                if q - p > .12 and not any(k[0] <= (p + q) / 2 <= k[1] and k[2] < .4 for k in lo):
                    g = a + t * (p + q) / 2 + n * (day / 2 + .012)
                    with self.tai(g[0], y, g[1], ry=float(np.degrees(np.arctan2(-t[1], t[0])))):
                        self.hop("be-tong", 0, 0, 0, q - p + .05, .36, .05, "#92877a", vat=.012)
        return t_


cua_cu = nha.cua


def cua_that(k, kieu, w, h, day):
    """Cửa cũ, thêm gờ vữa quanh cửa sổ và mi che mưa."""
    cua_cu(k, kieu, w, h, day)
    if kieu.partition(":")[0] in ("go", "chop", "kinh", "song") and w > .5:
        z = day / 2 + .02
        for x in (-w / 2 - .06, w / 2 + .06):
            k.hop("voi", x, -.02, z, .1, h + .1, .05, "#e9e2d2", vat=.01)
        k.hop("voi", 0, h + .02, z, w + .24, .1, .06, "#e9e2d2", vat=.01)
        k.hop("be-tong", 0, h + .13, z + .1, w + .4, .06, .27, "#b3aa9c", vat=.012)


def lop_ngoi(k, P, rong, dai, ho=.155, be=.2):
    """Lợp từng viên ngói mũi lên dốc mái P(s, t), s dọc diềm, t từ diềm lên nóc."""
    n, be0 = int(round(dai / ho)), be
    V, F, N, U, C = [], [], [], [], []
    mep = np.array([(-.485, 1.35), (-.485, .28), (-.27, .07), (0, 0), (.27, .07), (.485, .28), (.485, 1.35)]) * [1.025, 1]
    son = [mau(c) for c in ("#c9785a", "#b8694c", "#a95c43", "#c4836a", "#96523e", "#7f5546")]
    reu, bui = mau("#6b6a4a"), mau("#8a7d6c")
    f1, f2 = rng.uniform(0, 6, 2)
    for i in range(n):
        Lt = float(np.linalg.norm(P(1, i / n) - P(0, i / n)))
        if Lt < .15:
            continue
        m = max(1, int(round(Lt / be0)))
        be = Lt / m
        for j in range(m + i % 2):
            s, t = (j + .5 - .5 * (i % 2)) / m, i / n
            g, sx, st = P(s, t), P(min(s, .95) + .05, t) - P(min(s, .95), t), P(s, min(t, .97) + .03) - P(s, min(t, .97))
            u, v = dv(sx), dv(st)
            ph = np.cross(u, v)
            if ph[1] < 0:
                ph = -ph
            ng, xo, le = rng.normal(0, .016), rng.normal(0, .012), rng.normal(0, .004)
            nang = .034 + rng.uniform(-.003, .005)
            X, Y = mep[:, 0] * be, mep[:, 1] * ho
            if i % 2 and j in (0, m):  # viên nửa ở hai đầu hồi
                X = np.clip(X, 0, None) if j == 0 else np.clip(X, None, 0)
            tren = [g + u * (a + b * xo + le) + v * (b - .02) + ph * (nang * (1 - .75 * b / (1.35 * ho)) + a * ng) for a, b in zip(X, Y)]
            o = len(V)
            loang = .5 + .5 * np.sin(s * 9 + f1 + 2 * np.sin(t * 5 + f2)) * np.sin(t * 7 + s * 4 + f2)
            c = son[rng.choice(6, p=[.22, .26, .2, .14, .12, .06])] * rng.uniform(.8, 1.12)
            c = c + (reu - c) * np.clip((.75 - t * 1.1) * loang * .75 + rng.normal(0, .08), 0, .62)
            c = c + (bui - c) * np.clip(rng.normal(.1, .12), 0, .4)
            nn = dv(np.cross(tren[5] - tren[1], tren[0] - tren[1]))
            nn = nn if nn @ ph > 0 else -nn
            lu, lv = rng.random(2)
            V += tren
            N += [nn] * 7
            U += [((a + lu) / 1.2, (b + lv) / 1.2) for a, b in zip(X, Y)]
            C += [c * (.55 if q in (0, 6) else 1) for q in range(7)]  # phần khuất dưới hàng trên tối lại
            F += [[o, o + 1, o + 5, o + 6], [o + 1, o + 2, o + 4, o + 5], [o + 2, o + 3, o + 4]]
            for q in range(1, 5):  # cạnh dày của viên ngói
                e = len(V)
                a, b = tren[q], tren[q + 1]
                ra = dv(np.cross(b - a, ph))
                ra = ra if ra @ v < 0 else -ra
                V += [a - ph * .017, b - ph * .017, b, a]
                N += [ra] * 4
                U += [((lu + w) / 1.2, lv + h) for w, h in ((0, 0), (.05, 0), (.05, .014), (0, .014))]
                C += [c * .5, c * .5, c * .82, c * .82]
                F.append([e, e + 1, e + 2, e + 3])
    V, N = np.array(V), np.array(N)
    F = [f if np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]]) @ N[f[0]] > 0 else f[::-1] for f in F]
    k.luoi("that-ngoi", V, F, np.array(C), N, np.array(U))


mai_cu = nha.doc_mai


def mai_that(k, chat, P, L, cao_doc, nu=1, c="#ffffff"):
    if chat != "ngoi":
        return mai_cu(k, chat, P, L, cao_doc, nu, c)
    with k.bo_phan("xa", (0, 0, 0)):
        mai_cu(k, chat, P, L, cao_doc, nu, "#d8c0ae")
    with k.bo_phan("gan", (0, 0, 0)):
        lop_ngoi(k, P, L, cao_doc)
        ph = dv(np.cross(P(.6, .5) - P(.5, .5), P(.5, .6) - P(.5, .5)))
        ph = ph if ph[1] > 0 else -ph
        cot = 8 if nu > 1 else 1
        for i in range(12):  # ván lót dưới ngói, theo độ võng của mái
            for j in range(cot):
                a, b, u, v = i / 12, (i + 1) / 12, j / cot, (j + 1) / cot
                q = [P(u, a) - ph * .02, P(v, a) - ph * .02, P(v, b) - ph * .02, P(u, b) - ph * .02]
                if np.linalg.norm(q[3] - q[2]) < .01:
                    q = q[:3]
                m = list(range(len(q)))
                k.luoi("go", q, [m if np.cross(q[1] - q[0], q[2] - q[0]) @ ph < 0 else m[::-1]], "#2a1c12", doc=P(.5, 1) - P(.5, 0))
        if nu == 1:
            for s in np.linspace(.012, .988, max(4, int(L / .42))):  # rui
                for a, b in ((.005, .34), (.34, .67), (.67, .99)):
                    k.ong("go", P(s, a) - ph * .055, P(s, b) - ph * .055, .034, n=4, c="#6d4628", nap=a < .1)
            for t in (.3, .62):  # đòn tay
                k.ong("go", P(0.004, t) - ph * .14, P(.996, t) - ph * .14, .06, n=8, c="#5d3a20")


def them_ba_gian(k):
    """Phần riêng của nhà ba gian: khuôn cửa sổ, kẻ hiên, con tiện, chum nước, đèn, bờ nóc ngói úp."""
    H = 2.9
    with k.tai(0, .45, 0):
        for s in (-1, 1):
            # khuôn cửa sổ nổi, bậu và mi cửa
            x = s * 3.75
            for dx, y, b, h in ((-1.51, .69, .12, 1.74), (1.51, .69, .12, 1.74), (0, 2.35, 3.14, .12), (0, .63, 3.3, .1)):
                k.hop("go", x + dx, y, 3.32, b, h, .1 if y != .63 else .2, "#6b4326")
            k.hop("voi", x, 2.52, 3.36, 3.4, .06, .16, "#e6d3a2", vat=.012)
            for dx in (-.725, 0, .725):  # đố chia song cửa
                k.hop("go", x + dx, .75, 3.28, .06, 1.6, .07, "#6b4326")
            for y in (1.2, 1.9):
                k.hop("go", x, y, 3.28, 2.9, .05, .06, "#6b4326")
        # kẻ hiên chạm bậc, xà và con sơn
        for x in (-5.4, -1.9, 1.9, 5.4):
            for i, (z, y, h, l) in enumerate(((3.72, 2.62, .24, .7), (4.05, 2.5, .2, .5), (4.45, 2.42, .16, .5), (4.82, 2.3, .13, .5))):
                k.hop("go", x, y - .1, z, .085, h, l, "#74492a")
            k.tien("go", [(.115, 0), (.135, .03), (.135, .07), (.115, .1)], 14, "#5d3a20", x, 2.3, 4.6)
        for x0, x1 in ((-5.4, -1.9), (-1.9, 1.9), (1.9, 5.4)):  # ván con tiện dưới xà
            k.hop("go", (x0 + x1) / 2, 2.12, 4.6, x1 - x0 - .2, .05, .05, "#6b4326")
            for x in np.arange(x0 + .22, x1 - .16, .16):
                k.tien("go", [(.012, 0), (.02, .05), (.011, .1), (.02, .15), (.012, .2)], 6, "#7a4d2c", x, 2.17, 4.6)
        # chum nước, bát, chổi rễ, dép
        k.tien("da-nguoi", [(.001, 0), (.2, 0), (.3, .18), (.35, .4), (.33, .6), (.25, .74), (.27, .78), (.24, .79), (.2, .74)], 24, "#5b3422", 5.1, 0, 3.95)
        k.va_hop(5.1, 3.95, .6, .6, 0, .8)
        k.tien("nuoc", [(.001, .7), (.22, .7)], 20, "#26322f", 5.1, 0, 3.95)
        k.ong("go", (-5.25, .02, 3.6), (-5.42, 1.25, 3.42), .013, n=6, c="#a98a55")
        for a in np.linspace(-.13, .13, 9):
            k.ong("tranh", (-5.24 + a * .1, .5, 3.6), (-5.2 + a, .0, 3.66 + abs(a) * .2), .012, .02, n=5, c="#9a8152", nap=False)
        # đèn hiên
        k.ong("kim-loai", (0, 2.75, 4), (0, 2.45, 4), .006, n=5, c="#222222", nap=False)
        k.tien("thep", [(.03, .1), (.13, .02), (.135, 0)], 16, "#3c4a44", 0, 2.36, 4), k.cau("den", 0, 2.33, 4, .045, n=12, c="#fff1d0")
    # bờ nóc: hai lớp ngói úp, thay cho dải vôi trơn
    y = H + .45 + 2.44
    for x in np.arange(-6, 6.01, .24):
        k.duong("that-ngoi", [(x - .14, y, 0), (x + .14, y + .012, 0)], [.115, .125], 10, mau("#a86249") * rng.uniform(.75, 1.05), True)


def that(f, noi, i):
    """Dựng lại một nhà của nha.py với bộ khối và mái mới."""
    global rng
    rng = np.random.default_rng(12 + i)
    khoi.rng = nha.rng = np.random.default_rng(zlib.crc32(f"{noi}{i}".encode()))
    giu = nha.doc_mai, nha.Khoi, nha.cua
    vang = f is nha.nha_ba_gian
    nha.doc_mai, nha.Khoi, nha.cua = mai_that, type("K", (KhoiThat,), {"vang": vang}), cua_cu if vang else cua_that
    try:
        k = f()
    finally:
        nha.doc_mai, nha.Khoi, nha.cua = giu
    if vang:
        them_ba_gian(k)
    k.ten += "-that"
    return k


if __name__ == "__main__":
    kho = khoi.kho
    tham = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    try:
        import bpy
    except ImportError:
        bpy = None
    if tham and not bpy:
        lam_anh(tham[0])
    d, cho = kho.doc_danh_muc(), []
    for noi, ds in nha.tat_ca().items():
        for i, f in enumerate(ds):
            k = that(f, noi, i)
            p = f"{noi}/{k.ten}"
            cho.append(p)
            if bpy:
                k.blend(kho.BLEND / f"{p}.blend")
            else:
                kho.ghi_file(kho.MO_HINH / f"{p}.glb", k.glb(len(p.split("/"))))
            print(f"{p:44} {k.tam_giac():7} tam giác")
    d["bo"]["lang-mau-that"] = cho + [p for p in d["bo"].get("lang-mau-that", []) if not p.startswith("nha-cua/")]
    d["bo"].pop("lang-mau-chan-thuc", None)
    kho.ghi_danh_muc(d)
