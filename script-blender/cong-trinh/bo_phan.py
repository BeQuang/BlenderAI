"""Bộ phận dùng chung cho bộ mẫu Công trình Việt Nam: mái đao, tường cửa vòm, cột, phào, chữ, cờ, bậc thang.

    from bo_phan import *
    k = mo("khue-van-cac")                 # Khoi đã bật giảm tam giác
    with k.chat("gach"): hop(k, "#8a5a44", 0, 1, 0, 6, 2, 6)
    k.xong(ao=1.6)
    xuat_bo("vn-ha-noi")                   # vào nha-cua/cong-trinh-viet/, kèm bản nhẹ

Toạ độ: x sang phải, y lên trời, z ra phía mặt tiền; đơn vị mét; gốc ở giữa, chân công trình ở y = 0.
Chất liệu xem lang-mua-hoi/chat.py. Màu ghi trong script là màu nhìn thấy, ảnh chỉ thêm vân.
Chạy thử một mẫu:  CHI="khue-van-cac" KHONG_BLEND=1 python script-blender/cong-trinh/ha_noi.py
"""
import fcntl
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lang-mua-hoi"))
from kien_truc import *  # noqa: E402,F403
from giam_tai import giam  # noqa: E402
import thu_vien  # noqa: E402

PI, V2 = math.pi, math.pi / 2
KIEU, TEN_KIEU = "cong-trinh-viet", "Bộ mẫu công trình Việt Nam"
FONT = next((f for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf") if Path(f).exists()), None)
VOI_TRANG, VOI_KEM, VOI_VANG, DA_XANH, DA_XAM = "#e6e0d2", "#e2cf9e", "#d9ad54", "#8f918b", "#a59f90"
NGOI_CU, NGOI_DO, SON_SON, GO_LIM = "#8f4f38", "#a8512f", "#8c2b20", "#3f2a1e"


def mo(ten, sai=.008, **kw):
    """Mô hình mới. Các mẫu không có tên trong biến CHI vẫn chạy nhưng bỏ tính bóng khe."""
    k = Khoi(ten)
    giam(k, sai=sai, **kw)
    return k


def can(ten):
    """Mẫu này có cần dựng ở lần chạy này không: `if can("ten"): dung_ten()`."""
    chi = os.environ.get("CHI", "").split()
    return not chi or ten in chi


def xuat_bo(bo, kieu=None):
    """Ghi các mẫu trong cảnh vào danh mục rồi xuất. Mẫu mới mặc định không gói vào game (mục khong_goi)."""
    ten = [o.name for o in bpy.context.scene.objects if o.type == "MESH" and not o.parent and can(o.name)]
    with open(Path(tempfile.gettempdir()) / "danh-muc.khoa", "w") as f:  # nhiều script cùng chạy thì lần lượt ghi
        fcntl.flock(f, fcntl.LOCK_EX)
        d = kho.doc_danh_muc()
        d["loai"]["nha-cua"]["kieu"].setdefault(KIEU, TEN_KIEU)
        ds = d["bo"].setdefault(bo, [])
        for t in ten:
            p = f"nha-cua/{(kieu or {}).get(t, KIEU)}/{t}"
            if p not in ds:
                ds.append(p)
            if p not in d["khong_goi"]:
                d["khong_goi"].append(p)
        kho.ghi_danh_muc(d)
        thu_vien.xuat(bo)


# ===== KHỐI CƠ BẢN =====
def hop(k, c, x, y, z, w, h, d, **kw):
    """Hộp đặt theo mặt ĐÁY y (khác k.hop đặt theo tâm)."""
    return k.hop(c, x, y + h / 2, z, w, h, d, **kw)


def op(k, c, x, y, z, w, h, d=.05, rz=0.0, lech=0.0):
    """Thanh ốp lên mặt +z: tâm (x, y), z là mặt tường; chỉ mặt trước và bốn cạnh, rất nhẹ."""
    w, h = w / 2, h / 2
    P = np.array([(-w, -h, 0), (w, -h, 0), (w, h, 0), (-w, h, 0), (-w, -h, d), (w, -h, d), (w, h, d), (-w, h, d)])
    F = [[4, 5, 6, 7], [1, 2, 6, 5], [3, 0, 4, 7], [2, 3, 7, 6], [0, 1, 5, 4]]
    V = (xoay(0, 0, rz) @ np.concatenate([P[f] for f in F]).T).T + (x, y, z)
    return k.them(V, [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(5)], c, lech=lech)


def da_giac(k, c, P, z=0.0, day=0.0, x=0.0, y=0.0):
    """Hình phẳng (đa giác lồi hoặc lõm nhẹ, ngược chiều kim đồng hồ) dựng đứng quay mặt +z; day > 0 thì đùn dày về phía sau."""
    n, P = len(P), np.array([(x + a, y + b) for a, b in P])
    V = [(a, b, z) for a, b in P]
    k.them(V, [list(range(n))], c)
    if day:
        k.them([(a, b, z - day) for a, b in P], [list(range(n))[::-1]], c)
        for i in range(n):
            a, b = P[i], P[(i + 1) % n]
            k.them([(a[0], a[1], z), (a[0], a[1], z - day), (b[0], b[1], z - day), (b[0], b[1], z)], [[0, 1, 2, 3]], c)


def thanh(k, c, a, b, w, h=None):
    """Thanh chữ nhật nối hai điểm bất kỳ; w ngang, h đứng."""
    a, b, h = np.array(a, float), np.array(b, float), h or w
    t = (b - a) / np.linalg.norm(b - a)
    e = np.cross(t, (0, 1.0, 0) if abs(t[1]) < .95 else (0, 0, 1.0))
    e /= np.linalg.norm(e)
    f = np.cross(e, t)
    g = [a + e * sx * w / 2 + f * sy * h / 2 for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    q = [p + b - a for p in g]
    m = [[q[i], q[(i + 1) % 4], g[(i + 1) % 4], g[i]] for i in range(4)] + [g, q[::-1]]
    return k.them(np.concatenate(m), [[4 * i + j for j in range(4)] for i in range(6)], c)


def bon_mat(k, x=0, y=0, z=0):
    """Lặp quanh bốn mặt:  for q in bon_mat(k): ...  (mỗi vòng trục +z là mặt thứ q)."""
    for q in range(4):
        with k.tai(x, y, z, ry=q * V2):
            yield q


def phao(k, c, x, y, z, w, d, ra=.25, cao=.3, cap=3):
    """Gờ phào quanh khối w x d, nhô dần lên trên; y là đáy. Trả về y của mặt trên."""
    for i in range(cap):
        t = (i + 1) / cap
        hop(k, c, x, y + cao * i / cap, z, w + 2 * ra * t, cao / cap, d + 2 * ra * t, vat=.012)
    return y + cao


def bac(k, c, x, y0, z, w, cao, n, sau=.3, chat="da", mat=1):
    """Bậc tam cấp ngang x, đi lên về phía -z; z là mép ngoài bậc dưới cùng. mat=3: xoè cả hai bên."""
    with k.chat(chat):
        for i in range(n):
            m = (n - i) * sau
            hop(k, c, x, y0 + i * cao / n, z - n * sau + m / 2 - .02, w + (2 * (n - i - 1) * sau if mat == 3 else 0), cao / n, m + .04, vat=.015)


def cot(k, c, x, y, z, h, r, kieu="tron", c2=None):
    """Cột, y là chân. kieu: "tron" trụ gỗ thon, "tay" cột Pháp có đế và mũ, "vuong" trụ vuông có đế và mũ."""
    c2 = c2 or c
    if kieu == "tron":
        k.tien(c, [(y, r), (y + h * .4, r * 1.04), (y + h, r * .84)], 12, dau=False, tam=(x, z))
    elif kieu == "tay":
        hop(k, c2, x, y, z, r * 2.8, r * .5, r * 2.8, vat=.01)
        k.tien(c, [(y + r * .5, r * 1.35), (y + r * .8, r * 1.35), (y + r, r * 1.05), (y + r * 1.2, r), (y + h * .4, r), (y + h - r * 1.5, r * .84), (y + h - r * 1.3, r * .95), (y + h - r * 1.1, r * .86), (y + h - r * .5, r * 1.3)], 14, dau=False, tam=(x, z))
        hop(k, c2, x, y + h - r * .5, z, r * 2.8, r * .5, r * 2.8, vat=.01)
    else:
        hop(k, c2, x, y, z, r * 2.6, r * .9, r * 2.6), hop(k, c, x, y + r * .9, z, r * 2, h - r * 1.7, r * 2), hop(k, c2, x, y + h - r * .8, z, r * 2.6, r * .8, r * 2.6)


def lang_tru(k, c, vong, n=8, x=0.0, z=0.0, goc=None, dau=True, lech=0.0):
    """Khối n cạnh sắc (tháp bát giác, chóp). vong: [(y, r)], r tính tới GIỮA CẠNH; goc: hướng xoay, mặc định có một mặt nhìn +z. k.tien thì luôn làm tròn."""
    goc, R = PI / n if goc is None else goc, 1 / math.cos(PI / n)
    P = [[(x + math.sin(goc + i * TAU / n) * r * R, y, z + math.cos(goc + i * TAU / n) * r * R) for i in range(n)] for y, r in vong]
    c = mau(c)
    for a, b in zip(P, P[1:]):
        V = [p for i in range(n) for p in (a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])]
        C = np.repeat(1 + rng_uv.uniform(-lech, lech, n), 4)[:, None] * c
        k.them(V, [[4 * i + j for j in range(4)] for i in range(n)], C)
    if dau:
        k.them(P[-1], [list(range(n))], c)


def tan_da(k, c, x, z, r=.3, y=0.0):
    """Chân tảng đá dưới cột gỗ."""
    with k.chat("da"):
        hop(k, c, x, y, z, r * 2.3, .1, r * 2.3, vat=.015)
        k.tien(c, [(y + .1, r), (y + .18, r * 1.08), (y + .26, r * .92)], 12, tam=(x, z))


# ===== TƯỜNG CÓ CỬA VÒM =====
def _day_vom(w, h, n, cao):
    """Nửa trên cửa: [(dx, y)] từ chân vòm trái qua đỉnh. cao: tỉ lệ cao vòm trên nửa rộng (1 = bán nguyệt, 0 = ngang)."""
    r = w / 2
    if not cao:
        return [(-r, h), (r, h)]
    return [(-r * math.cos(a), h - r * cao + r * cao * math.sin(a)) for a in np.linspace(0, PI, n + 1)]


def tuong_vom(k, a, b, cao, lo=(), day=.3, y=0.0, c=VOI_VANG, chat="voi", oc=1.4, n=8, trong=True, c_trong=None, hoi=None):
    """Tường từ a tới b (x, z), mặt ngoài ở bên TRÁI khi đi từ a sang b (mặt tiền: a = (-X, z), b = (X, z)).

    lo: [(u, w, y0, h, cao_vom)], u tâm lỗ tính từ a, y0 chân lỗ, h cao cả vòm; cao_vom 1 bán nguyệt, .4 vòm dẹt, 0 cửa vuông (bỏ trống = 1).
    a, b là đường tâm tường. trong: có mặt trong. hoi: chiều cao tam giác hồi phía trên. Trả về dat(u, v, ra) và ry; đồ gắn vào mặt ngoài: with k.tai(*dat(u, v, day/2), ry=ry)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    L = float(np.linalg.norm(b - a))
    ry = math.atan2(-(b - a)[1], (b - a)[0])
    LO = sorted([(q[0], q[1], q[2], q[3], q[4] if len(q) > 4 else 1.0) for q in lo])
    # gom các lỗ chồng cùng cột u
    cot_, hang = [], {}
    for q in LO:
        hang.setdefault((round(q[0], 3), round(q[1], 3)), []).append(q)
    for (u, w), ds in sorted(hang.items()):
        assert not cot_ or u - w / 2 >= cot_[-1][0] + cot_[-1][1] / 2 - 1e-6, (k.ten, "hai lỗ cửa chồng nhau theo chiều ngang nhưng khác tâm hoặc khác rộng", cot_[-1][:2], (u, w))
        cot_.append((u, w, sorted(ds, key=lambda q: q[2])))
    tran = lambda u: cao + (hoi * (1 - abs(2 * u / L - 1)) if hoi else 0)

    def dai(us, d, t):
        """Dải tường giữa đường dưới d(u) và trên t(u), chia ô theo oc."""
        V, F = [], []
        m = max(1, math.ceil(max(tt - dd for dd, tt in zip(d, t)) / oc))
        for u, dd, tt in zip(us, d, t):
            V += [(u, dd + (tt - dd) * j / m) for j in range(m + 1)]
        for i in range(len(us) - 1):
            for j in range(m):
                q = [i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1]
                if max(V[q[2]][1] - V[q[1]][1], V[q[3]][1] - V[q[0]][1]) > 1e-4:
                    F.append(q)
        V = np.array(V)
        for ra in ((1, -1) if trong else (1,)):
            k.them(np.c_[V, np.full(len(V), ra * day / 2)], [f[::ra] for f in F], c if ra > 0 else c_trong or c)

    with k.tai(a[0], y, a[1], ry=ry), k.chat(chat):
        moc = [0.0] + [v for u, w, _ in cot_ for v in (u - w / 2, u + w / 2)] + [L]
        for p, q in zip(moc[::2], moc[1::2]):
            if q - p > 1e-4:
                us = np.linspace(p, q, max(1, math.ceil((q - p) / oc)) + 1)
                if hoi and p < L / 2 < q:
                    us = np.array(sorted(set(us.tolist()) | {L / 2}))
                dai(us, [0.0] * len(us), [tran(u) for u in us])
        for u, w, ds in cot_:
            duoi_u, duoi_v = [u - w / 2, u + w / 2], [0.0, 0.0]
            for _, _, y0, h, vm in ds:
                if y0 > min(duoi_v) + 1e-4:
                    dai(duoi_u, duoi_v, [y0] * len(duoi_u))
                P = _day_vom(w, h, n, vm)
                duoi_u, duoi_v = [u + p[0] for p in P], [y0 + p[1] for p in P]
                vien = [(u - w / 2, y0), *zip(duoi_u, duoi_v), (u + w / 2, y0)]
                if vm:
                    vien = [vien[0], *vien[1:-1], vien[-1]]
                for (p, r), (q, s) in zip(vien, vien[1:]):
                    if abs(p - q) + abs(r - s) > 1e-5:
                        k.them([(p, r, day / 2), (p, r, -day / 2), (q, s, -day / 2), (q, s, day / 2)], [[0, 1, 2, 3]], c)
                if y0 > .01:
                    k.them([(u - w / 2, y0, day / 2), (u + w / 2, y0, day / 2), (u + w / 2, y0, -day / 2), (u - w / 2, y0, -day / 2)], [[0, 1, 2, 3]], c)
            dai(duoi_u, duoi_v, [tran(v) for v in duoi_u])
        for u in (0, L):  # hai đầu và mặt trên
            V = [(u, 0, -day / 2), (u, 0, day / 2), (u, tran(u), day / 2), (u, tran(u), -day / 2)]
            k.them(V, [[0, 1, 2, 3][::1 if u == 0 else -1]], c)
        for p, q in (((0, L / 2), (L / 2, L)) if hoi else ((0, L),)):
            k.them([(p, tran(p), day / 2), (q, tran(q), day / 2), (q, tran(q), -day / 2), (p, tran(p), -day / 2)], [[0, 1, 2, 3]], c)
    t, nn = (b - a) / L, np.array([-(b - a)[1], (b - a)[0]]) / L * -1

    def dat(u, v, ra=0.0):
        p = a + t * u - nn * ra * -1
        return p[0], y + v, p[1]
    return dat, ry


def vien_vom(k, c, x, y0, z, w, h, cao=1.0, day=.16, sau=.08, n=8, khoa=True, chan=True):
    """Viền nổi quanh cửa vòm trên mặt +z; khoa: viên khoá vòm. (x, y0): giữa chân lỗ."""
    I = _day_vom(w, h, n, cao)
    O = _day_vom(w + 2 * day, h + day, n, (cao * w / 2 + day) / (w / 2 + day) if cao else 0)
    if chan:
        I, O = [(-w / 2, 0)] + I + [(w / 2, 0)], [(-w / 2 - day, 0)] + O + [(w / 2 + day, 0)]
    V, F = [], []
    for i in range(len(I) - 1):
        (a, b), (e, f), (p, q), (r, s) = I[i], I[i + 1], O[i], O[i + 1]
        for t in (((p, q, sau), (a, b, sau), (e, f, sau), (r, s, sau)), ((p, q, 0), (p, q, sau), (r, s, sau), (r, s, 0)), ((a, b, sau), (a, b, 0), (e, f, 0), (e, f, sau))):
            F.append(list(range(len(V), len(V) + 4)))
            V += t
    k.them(np.array(V) + (x, y0, z), F, c)
    if khoa and cao:
        op(k, c, x, y0 + h + day * .55, z, day * 1.3, day * 1.7, sau * 1.7)


def ruot_vom(k, x, y0, z, w, h, cao=1.0, kieu="kinh", c="#e4dcc8", sang=.5, n=8, do=2, c_go="#4a3426", chop=None, ngang=2):
    """Phần nằm trong lỗ cửa vòm, z là mặt phẳng cửa (thường lùi vào sau mặt tường .15-.25).

    kieu: "kinh" cửa kính có đố, "go" cửa gỗ ván, "chop" cửa chớp gỗ màu `chop`, "toi" lỗ tối."""
    P = [(-w / 2, 0), (w / 2, 0)] + _day_vom(w, h, n, cao)[::-1]
    V = [(x + a, y0 + b, z) for a, b in P]
    r = w / 2 * cao
    if kieu == "kinh":
        with k.chat("kinh"), k.o("den" if rng.random() < sang else "goc"):
            k.them(V, [list(range(len(V)))], KINH[2])
        with k.chat("son"):
            for i in range(1, do):
                op(k, c, x - w / 2 + i * w / do, y0 + h * .5 - (0 if do == 2 else r * .3), z, .06, h * (1 if do == 2 else 1) - (0 if do == 2 else r * .6), .04)
            op(k, c, x, y0 + h - r - .03, z, w, .07, .05)
            for s in (-1, 1):
                op(k, c, x + s * (w / 2 - .04), y0 + (h - r) / 2, z, .08, h - r, .05)
            with k.chi("gan"):
                for i in range(1, ngang + 1):
                    op(k, c, x, y0 + (h - r) * i / (ngang + 1), z, w, .04, .03)
    elif kieu == "toi":
        with k.chat("son"):
            k.them(V, [list(range(len(V)))], "#1d1a18")
    else:
        cc = c_go if kieu == "go" else chop or "#3f5f4c"
        with k.chat("go-tron" if kieu == "go" else "son"):
            k.them(V, [list(range(len(V)))], mau(cc) * .75)
            for s in (-1, 1):
                op(k, cc, x + s * (w / 2 - .06), y0 + (h - r) / 2, z, .12, h - r, .05), op(k, cc, x + s * .06, y0 + (h - r) / 2, z, .1, h - r, .05)
                for v in (.06, (h - r) * .42, h - r - .06):
                    op(k, cc, x + s * w / 4, y0 + v, z, w / 2 - .2, .12, .05)
                if kieu == "chop":
                    with k.chi("gan"):
                        m = max(5, int((h - r) / .16))
                        for j in range(m):
                            op(k, cc, x + s * w / 4, y0 + (j + .5) * (h - r) / m, z, w / 2 - .22, .07, .03)


# ===== MÁI =====
def mai_dao(k, x0, z0, X, Z, Xt, Zt, h, y, c=NGOI_CU, bo="#b9ab92", up=.5, cot=.34, hang=4, dao=.5, day=.12, vong=1.3, hoi=None, go=.06, duoi=GO_LIM, rong_bo=.12):
    """Mái ngói bốn dốc, góc đao cong. Mép dưới nửa cỡ X, Z; mép trên nửa cỡ Xt, Zt.

    Zt = 0: có bờ nóc dài 2 Xt. Zt > 0: mái hiên quanh tầng trên. hoi = chiều cao: thêm phần mái hai dốc có tam giác hồi ở trên (nóc dọc x, cần Zt > 0).
    c: màu ngói. bo: màu bờ. cot: bề rộng một viên. hang: số hàng ngói. Trả về y của nóc."""
    def diem(mat, u, t):
        s = 1 if mat < 2 else -1
        cao = h * t ** vong + up * np.abs(u) ** 5 * (1 - t) ** 2.2
        toe = up * .35 * np.abs(u) ** 6 * (1 - t) ** 2
        a, b = X * (1 - t) + Xt * t, Z * (1 - t) + Zt * t
        if mat % 2 == 0:
            return np.stack([x0 + s * (u * a + np.sign(u) * toe), y + cao, z0 + s * (b + toe)], -1)
        return np.stack([x0 + s * (a + toe), y + cao, z0 - s * (u * b + np.sign(u) * toe)], -1)
    with k.chat("dat-nung"):
        for mat in range(4):
            _mat_ngoi(k, lambda u, t, m=mat: diem(m, u, t), 2 * (X if mat % 2 == 0 else Z), c, cot, hang, go, day, duoi)
        n = 6
        t = np.linspace(0, 1, n)
        for sx in (1, -1):
            for sz in (1, -1):
                P = diem(0 if sz > 0 else 2, np.full(n, float(sx * sz)), t) + (0, rong_bo * .6, 0)
                R = [rong_bo] * n
                if dao:
                    d = (P[0] - P[1]) / np.linalg.norm(P[0] - P[1])
                    a = np.array([1, .75, .5, .25])[:, None]
                    P = np.concatenate([P[0] + d * dao * a * (1 - a * .35) + np.array([0, dao, 0]) * a ** 2, P])
                    R = [rong_bo * .25, rong_bo * .5, rong_bo * .75, rong_bo * .9] + R
                k.ong(bo, P, R, 6)
        if Zt == 0:
            hop(k, bo, x0, y + h, z0, 2 * Xt + .2, rong_bo * 2.6, rong_bo * 2.2, vat=.03)
            return y + h + rong_bo * 2.6
    if hoi:
        return mai_hoi(k, x0, z0, Xt, Zt, hoi, y + h, c, bo, cot, max(2, hang - 1), 0, go=go, duoi=duoi, rong_bo=rong_bo, tuong=duoi)
    with k.chat("dat-nung"):
        for s in (1, -1):
            hop(k, bo, x0, y + h - .02, z0 + s * Zt, 2 * Xt + rong_bo * 2, rong_bo * 1.8, rong_bo * 1.6, vat=.02), hop(k, bo, x0 + s * Xt, y + h - .02, z0, rong_bo * 1.6, rong_bo * 1.8, 2 * Zt, vat=.02)
    return y + h


def _mat_ngoi(k, diem, rong, c, cot, hang, go, day, duoi):
    """Một mặt mái lợp ngói ống nhẹ: diem(u, t) với u -1..1 dọc mép dưới, t 0 mép dưới .. 1 trên."""
    n = max(3, round(rong / cot))
    L = 2 * n + 1
    us, g, goc = np.linspace(-1, 1, L), np.arange(L) % 2, mau(c)
    V, C = [], []
    for i in range(hang + 1):
        for b in ((0, 1) if 0 < i < hang else (0,)):
            P = diem(us, np.full(L, i / hang)).copy()
            P[:, 1] += g * (go + (go * .55 if b or i == 0 else 0))
            V.append(P)
            vien = np.append(np.repeat(rng_uv.uniform(.8, 1.12, n), 2), 1)[:, None]
            reu = (.35 * (1 - g) * (.4 + .6 * rng_uv.random(L)))[:, None]
            C.append((.66 + .34 * g)[:, None] * goc * vien * (1 - reu) + reu * mau("#4d4a34") * .8)
    m = len(V)
    F = [[a * L + j, a * L + j + 1, (a + 1) * L + j + 1, (a + 1) * L + j] for a in range(0, m - 1, 2) for j in range(L - 1)]
    F += [[a * L + j, a * L + j + 2, (a + 1) * L + j + 1] for a in range(1, m - 1, 2) for j in range(0, L - 1, 2)]
    V.append(V[0][::2] - (0, day, 0)), C.append(np.tile(goc * .5, (n + 1, 1)))
    F += [[m * L + j, m * L + j + 1, 2 * j + 2, 2 * j] for j in range(n)] + [[2 * j, 2 * j + 2, 2 * j + 1] for j in range(n)]
    with k.chi("gan"):
        k.them(np.concatenate(V), F, np.concatenate(C))
        U = np.linspace(-1, 1, 7)  # mặt dưới mái
        W = np.concatenate([diem(U, np.full(7, t)) - (0, day, 0) for t in (0, .33, .7)])
        k.them(W, [[(a + 1) * 7 + j, (a + 1) * 7 + 1 + j, a * 7 + j + 1, a * 7 + j] for a in range(2) for j in range(6)], mau(duoi) * .8)
    with k.chi("xa"):
        U, T = np.linspace(-1, 1, 7), (0, .4, 1)
        W = np.concatenate([diem(U, np.full(7, t)) + (0, .06, 0) for t in T])
        k.them(W, [[a * 7 + j, a * 7 + j + 1, (a + 1) * 7 + j + 1, (a + 1) * 7 + j] for a in range(2) for j in range(6)], goc * .78)


def mai_hoi(k, x0, z0, X, Z, h, y, c=NGOI_CU, bo="#b9ab92", cot=.34, hang=5, nho=.3, go=.06, day=.12, duoi=GO_LIM, rong_bo=.12, tuong=None, ngang=True, vong=1.0, chat_tuong="go-tron", noc=True):
    """Mái ngói hai dốc: nửa dài X theo nóc, nửa sâu Z, cao h. nho: nhô ra hai đầu hồi. tuong: màu tường hồi tam giác (None: không có).
    ngang=False: nóc chạy theo z (X vẫn là nửa dài nóc). Trả về y của nóc."""
    with k.tai(x0, 0, z0, ry=0 if ngang else V2):
        A = X + nho
        with k.chat("dat-nung"):
            for s in (1, -1):
                _mat_ngoi(k, lambda u, t, s=s: np.stack([s * u * A, y + h * np.asarray(t) ** vong, s * Z * (1 - np.asarray(t))], -1), 2 * A, c, cot, hang, go, day, duoi)
            for e in (1, -1):  # bờ chảy hai đầu hồi
                for s in (1, -1):
                    k.ong(bo, [(e * (A - rong_bo * .5), y + h * t ** vong + rong_bo * .5, s * Z * (1 - t)) for t in np.linspace(0, 1, 2 if vong == 1 else 5)], rong_bo, 6)
            if noc:
                hop(k, bo, 0, y + h - .02, 0, 2 * A + .1, rong_bo * 2.6, rong_bo * 2.2, vat=.03)
        if tuong is not None:
            with k.chat(chat_tuong):
                for e in (1, -1):
                    T = [(e * X, y + h * t ** vong - day * .6, z * (1 - t)) for z, t in [(Z, 0), (Z, .5)] + [(0, 1)] + [(-Z, .5), (-Z, 0)]]
                    k.them(T, [list(range(5))[::e]], tuong)
    return y + h + rong_bo * 2.6 * noc


def rong_chau(k, x, y, z, co=1.0, c="#7d9a86", giua=True):
    """Lưỡng long chầu nguyệt trên bờ nóc: hai rồng cách tâm x, dài co mét mỗi con."""
    with k.chat("dat-nung"), k.chi("gan"):
        for s in (1, -1):
            P = [(x + s * co * u, y + co * v, z) for u, v in ((1.5, .02), (1.3, .2), (1.1, .08), (.88, .26), (.66, .12), (.48, .36), (.34, .42))]
            k.ong(c, P, [.02 * co, .05 * co, .07 * co, .085 * co, .085 * co, .07 * co, .05 * co], 6)
            for u, v in ((1.3, .2), (.88, .26), (.5, .36)):
                k.ong(c, [(x + s * co * u, y + co * v, z), (x + s * co * (u + .12), y + co * (v + .2), z)], [.03 * co, .006 * co], 4)
        if giua:
            k.cau("#c9793a", x, y + .32 * co, z, .13 * co, muc=2)
            for a in np.linspace(.3, PI - .3, 5):
                k.ong("#c9793a", [(x + math.cos(a) * .13 * co, y + (.32 + math.sin(a) * .13) * co, z), (x + math.cos(a) * .27 * co, y + (.32 + math.sin(a) * .27) * co, z)], [.035 * co, .005 * co], 4)


# ===== CHỮ, CỜ, ĐỒ NHỎ =====
def chu(k, c, loi, x, y, z, co, sau=.05, chat="son", noi="gan"):
    """Chữ nổi quay mặt +z, canh giữa; y là chân chữ, co là cỡ chữ (mét). Đọc được tiếng Việt có dấu."""
    d = bpy.data.curves.new("chu", "FONT")
    d.body, d.size, d.resolution_u, d.extrude, d.align_x = loi, co, 2, sau / 2, "CENTER"
    if FONT:
        d.font = bpy.data.fonts.load(FONT, check_existing=True)
    o = bpy.data.objects.new("chu", d)
    bpy.context.scene.collection.objects.link(o)
    me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    V, F = np.array([v.co for v in me.vertices]), [list(p.vertices) for p in me.polygons if p.area > 1e-7 and p.normal.z > -.5]
    bpy.data.objects.remove(o)
    dung = sorted({i for f in F for i in f})
    so = {i: j for j, i in enumerate(dung)}
    with k.tai(x, y, z), k.chat(chat), k.chi(noi):
        k.them(V[dung], [[so[i] for i in f] for f in F], c)


def co_to_quoc(k, x, y, z, cao, w=1.8, r=.04, gio=1):
    """Cột cờ cao `cao` mét từ y, cờ đỏ sao vàng rộng w bay về phía gio (+1: +x)."""
    with k.chat("son"):
        k.ong("#c9c8c0", [(x, y, z), (x, y + cao, z)], [r, r * .7], 8)
        k.cau("#d6a93a", x, y + cao + r, z, r * 1.6, muc=1)
    h, n = w * 2 / 3, 8
    song = lambda u: .07 * w * math.sin(u * 5.2) * u
    V = [(x + gio * u * w, y + cao - r - h + v * h - .05 * w * u, z + song(u)) for u in np.linspace(0, 1, n + 1) for v in (0, 1)]
    F = [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(n)]
    with k.chat("vai"):
        k.them(V, F, "#c1221c").them(np.array(V) - (0, 0, .004), [f[::-1] for f in F], "#c1221c")
        for e in (1, -1):
            S = []
            for i in range(10):
                a, q = PI / 2 + i * PI / 5, (.3, .118)[i % 2] * h
                u = .5 + math.cos(a) * q / w
                S.append((x + gio * u * w, y + cao - r - h / 2 + math.sin(a) * q - .05 * w * u, z + song(u) + e * .012))
            S.append((x + gio * .5 * w, y + cao - r - h / 2 - .025 * w, z + song(.5) + e * .012))
            k.them(S, [[10, i, (i + 1) % 10][::e * gio] for i in range(10)], "#efc52e")


def mat_nuoc(k, x, y, z, w, d, c="#4f6f5a"):
    with k.chat("nuoc"):
        tam(k, c, x, y, z, w, d, rx=-V2)


def la_sen(k, x, y, z, r=.3, hoa=False):
    with k.chat("la-xanh"), k.chi("gan"):
        a = np.linspace(.2, TAU - .2, 11)
        k.them([(x, y + .01, z)] + [(x + math.cos(t) * r, y + .03, z + math.sin(t) * r) for t in a], [[0, i + 2, i + 1] for i in range(10)], "#5c7f45", lech=.12)
        if hoa:
            for vg, (n, rr, h) in enumerate(((7, .16, .1), (6, .1, .2))):
                for i in range(n):
                    t = i * TAU / n + vg * .4
                    k.la("#dc8fa6", (x, y + .1, z), (math.cos(t), .7 + vg, math.sin(t)), .22, .1, "#f0c9d2", -.3, dot=3)


def cay_tron(k, x, y, z, r=.5, cao=1.2, c="#4f7038"):
    """Cây cảnh tán tròn nhỏ quanh công trình."""
    with k.chat("go-tron"):
        k.ong("#5b4636", [(x, y, z), (x, y + cao - r * .5, z)], [r * .12, r * .09], 6)
    with k.chat("la-xanh"):
        for i in range(4):
            a = i * 2.4
            k.cau(c, x + math.cos(a) * r * .32, y + cao + r * (.1 + .25 * (i % 2)), z + math.sin(a) * r * .32, r * .72, r * .62, r * .72, muc=1, lech=.12)
