"""Miền Bắc: Nhà hát Lớn, Văn Miếu Môn, Ô Quan Chưởng, cầu Thê Húc, tháp chùa Trấn Quốc, Ga Hà Nội, nhịp cầu Long Biên,
Đoan Môn, Nhà thờ Lớn, Phương Đình Phát Diệm, Lăng Chủ tịch Hồ Chí Minh, tháp nước Hàng Đậu."""
from bo_phan import *

don_canh()
mac_dinh()
REU = "#3b3c33"


# ===== HÀM RIÊNG =====
_tuong_that, _vien_that, _ruot_that, _hop_that = tuong_vom, vien_vom, ruot_vom, hop


def tho(k, o=4.0):
    """Công trình lớn: hộp to chỉ chia ô lưới cỡ o mét (tính theo toạ độ đang vẽ), thanh dài chia thưa."""
    k.tho, k.chia_ = o, o
    return k


def hop(k, c, x, y, z, w, h, d, **kw):
    if getattr(k, "tho", 0):
        kw = {"chia": max(k.tho, max(w, h, d) / 5)} | kw
    return _hop_that(k, c, x, y, z, w, h, d, **kw)


def tuong_vom(k, a, b, cao, lo=(), day=.3, y=0.0, c=VOI_VANG, chat="voi", oc=1.4, n=8, trong=True, c_trong=None, hoi=None, xa="to", c_lo="#2c2722"):
    """Như tuong_vom của bo_phan, nhưng bản nhẹ là một tấm liền. xa: "to" lỗ cửa tô màu tối, "that" khoét thật (cổng đi xuyên qua), None không có bản nhẹ."""
    with k.chi("gan"):
        r = _tuong_that(k, a, b, cao, lo, day, y, c, chat, oc, n, trong, c_trong, hoi)
    if xa == "that":
        with k.chi("xa"):
            _tuong_that(k, a, b, cao, lo, day, y, c, chat, 99, 4, trong, c_trong, hoi)
    elif xa:
        a_, L = np.asarray(a, float), math.dist(a, b)
        with k.chi("xa"), k.chat(chat), k.tai(a_[0], y, a_[1], ry=r[1]):
            P = [(0, 0), (L, 0), (L, cao)] + ([(L / 2, cao + hoi)] if hoi else []) + [(0, cao)]
            for z, d in ((day / 2, 1), (-day / 2, -1)):
                k.them([(u, v, z) for u, v in P], [list(range(len(P)))[::d]], c)
            k.them([(0, cao, day / 2), (L, cao, day / 2), (L, cao, -day / 2), (0, cao, -day / 2)], [[0, 1, 2, 3]], c)
            for q in lo:
                u, w, y0, h = q[:4]
                Q = [(u - w / 2, y0), (u + w / 2, y0)] + [(u + p, y0 + v) for p, v in _day_vom_xa(w, h, q[4] if len(q) > 4 else 1.0)]
                k.them([(p, v, day / 2 + .04) for p, v in Q], [list(range(len(Q)))], c_lo)
    return r


def _day_vom_xa(w, h, cao):
    return [(w / 2 * math.cos(a), h - w / 2 * cao * (1 - math.sin(a))) for a in np.linspace(0, PI, 5)] if cao else [(w / 2, h), (-w / 2, h)]


def vien_vom(k, *a, **kw):
    with k.chi("gan"):
        _vien_that(k, *a, **kw)


def ruot_vom(k, x, y0, z, w, h, cao=1.0, kieu="kinh", **kw):
    with k.chi("gan"):
        if kieu == "chop":
            chop_nhe(k, x, y0, z, w, h, cao, kw.get("chop") or "#3f5f4c")
        else:
            _ruot_that(k, x, y0, z, w, h, cao, kieu, **kw)


def chop_nhe(k, x, y0, z, w, h, cao=1.0, c="#3f5f4c", la=7):
    """Cửa chớp gỗ hai cánh khoảng 60 tam giác: nền, khung nổi và các lá chớp nghiêng gộp một mảnh."""
    c, r = mau(c), w / 2 * cao
    P = [(-w / 2, 0), (w / 2, 0)] + _day_vom_xa(w, h, cao)
    with k.chat("son"):
        k.them([(x + a, y0 + b, z) for a, b in P], [list(range(len(P)))], c * .7)
        for u, v, a, b in ((0, h / 2, .14, h), (-w / 2 + .05, (h - r) / 2, .1, h - r), (w / 2 - .05, (h - r) / 2, .1, h - r), (0, h - r, w, .12), (0, (h - r) * .42, w, .12)):
            op(k, c, x + u, y0 + v, z, a, b, .06)
        V, F = [], []
        for s in (-1, 1):
            for j in range(la):
                a, b, n = y0 + (j + .15) * (h - r) / la, y0 + (j + .85) * (h - r) / la, len(V)
                u, v = sorted((x + s * .07, x + s * (w / 2 - .1)))
                V += [(u, a, z + .05), (v, a, z + .05), (v, b, z + .01), (u, b, z + .01)]
                F.append([n, n + 1, n + 2, n + 3])
        k.them(V, F, c * .92)


def phong_hoa(k, manh=.35, chat=("voi", "be-tong", "da"), c=REU):
    """Vệt mưa rêu loang trên vữa cũ: tối dần ở phần trên từng mảng, theo từng dải đứng. Gọi ngay trước k.xong."""
    c = mau(c)
    for (_, _, f0, _, _, noi), V, C in zip(k.D, k.V, k.C):
        if k.H[f0] in chat:
            u, y = V[:, 0] * 1.0 + V[:, 2] * 1.31, V[:, 1]
            t = (y - y.min()) / max(np.ptp(y), .3)
            n = .5 + .3 * np.sin(u * 2.7 + 1) + .3 * np.sin(u * 6.1 + y * .7) + .2 * np.sin(u * 1.1 - y * 1.9)
            q = (np.clip(n * (.35 + .75 * t), 0, 1) * manh * (.35 if noi == "xa" else 1))[:, None]
            C[:] = C * (1 - q) + c * q


def mat_cua(k, a, b, cao, lo, y=0.0, c=VOI_VANG, vien="#efe6d0", day=.4, kieu="kinh", lui=.12, chat="voi", oc=2.4, n=6, trong=False, day_vien=.18, sau=.08, khoa=True, nguong=True, **kw):
    """Mảng tường có dãy cửa hoàn chỉnh. lo: [(u, w, y0, h, cao_vom[, kieu])]."""
    dat, ry = tuong_vom(k, a, b, cao, [q[:5] for q in lo], day, y, c, chat, oc, n, trong)
    for q in lo:
        u, w, y0, h, vm = q[:5]
        ki = q[5] if len(q) > 5 else kieu
        with k.tai(*dat(u, y0, day / 2), ry=ry):
            if ki:
                ruot_vom(k, 0, 0, -lui, w, h, vm, ki, n=n, **kw)
            if vien:
                with k.chat("voi" if chat == "voi" else "da"):
                    vien_vom(k, vien, 0, 0, 0, w, h, vm, day_vien, sau, n, khoa)
                    if nguong and y0 > .3:
                        op(k, vien, 0, -.09, 0, w + 2 * day_vien + .2, .18, sau * 2)
    return dat, ry


def con_tien(k, c, a, b, y, cao=.9, buoc=.32, tru=0, day=.26, canh=4):
    """Lan can con tiện nhẹ từ a tới b (x, z); tru: số nhịp có trụ vuông."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    L = float(np.linalg.norm(b - a))
    with k.tai(a[0], y, a[1], ry=math.atan2(-(b - a)[1], (b - a)[0])):
        for v, h in ((0, .14), (cao - .14, .14)):
            hop(k, c, L / 2, v, 0, L, h, day, vat=0)
        with k.chi("xa"):
            hop(k, mau(c) * .72, L / 2, .14, 0, L, cao - .28, .08, vat=0)
        for i in range(tru + 1 if tru else 0):
            hop(k, c, i * L / tru, 0, 0, day * 1.4, cao + .08, day * 1.4, vat=0)
        n = max(2, round(L / buoc))
        with k.chi("gan"):
            for i in range(n):
                lang_tru(k, c, [(.14, .045), (.14 + (cao - .28) * .35, .09), (cao - .14, .04)], canh, x=(i + .5) * L / n, dau=False)


NET = [((0, .3, .8, .1), (0, 0, .6, .1), (0, -.34, .85, .1), (0, 0, .1, .8)), ((0, .36, .6, .1), (-.25, 0, .1, .6), (.25, 0, .1, .6), (0, .04, .5, .1), (0, -.3, .6, .1)),
       ((-.3, 0, .1, .85), (.12, .32, .55, .1), (.12, .02, .55, .1), (.12, -.3, .1, .3), (.12, -.38, .5, .1)), ((0, .4, .1, .2), (0, .26, .85, .1), (-.2, -.1, .1, .6), (.2, -.1, .1, .6), (0, -.12, .5, .1), (0, -.4, .85, .1))]


def han(k, c, x, y, z, co=.3, so=1, doc=False, cach=1.25, sau=.02):
    """Hàng chữ Hán gợi hình (nét ngang, sổ), chỉ có ở bản đầy đủ."""
    with k.chat("son"), k.chi("gan"):
        for i in range(so):
            t = (i - (so - 1) / 2) * co * cach
            for a, b, w, h in NET[(i * 3 + so) % 4]:
                op(k, c, x + (0 if doc else t) + a * co, y - (t if doc else 0) + b * co, z, w * co, h * co, sau)


def vach_tron(k, c, W, H, cy, R, z, x=0.0, y=0.0, n=24):
    """Vách phẳng rộng W cao H (từ y) quay mặt +z, khoét lỗ tròn bán kính R ở độ cao cy."""
    V, G = [], []
    for a in np.linspace(0, TAU, n, endpoint=False):
        dx, dy = math.cos(a), math.sin(a)
        t = min(W / 2 / abs(dx) if abs(dx) > 1e-6 else 99, ((H - cy) if dy > 0 else cy) / abs(dy) if abs(dy) > 1e-6 else 99)
        V.append((x + dx * R, y + cy + dy * R, z)), G.append([dx * t, cy + dy * t])
    for gx, gy in ((W / 2, H), (-W / 2, H), (-W / 2, 0), (W / 2, 0)):  # bắt đúng bốn góc
        i = min(range(n), key=lambda i: (G[i][0] - gx) ** 2 + (G[i][1] - gy) ** 2)
        G[i] = [gx, gy]
    V += [(x + a, y + b, z) for a, b in G]
    k.them(V, [[i, n + i, n + (i + 1) % n, (i + 1) % n] for i in range(n)], c)


def lan_can_hoa(k, c, a, b, y, cao=.8, nhip=1.6, day=.22, c2=None, kieu="cheo"):
    """Lan can gạch hoa kiểu ta: trụ vuông, ô hoa chéo hoặc ô chữ thọ, tay vịn dày."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    L = float(np.linalg.norm(b - a))
    n = max(1, round(L / nhip))
    with k.tai(a[0], y, a[1], ry=math.atan2(-(b - a)[1], (b - a)[0])):
        hop(k, c, L / 2, 0, 0, L, .14, day, vat=0), hop(k, c, L / 2, cao - .14, 0, L, .14, day * 1.25, vat=.02)
        for i in range(n + 1):
            hop(k, c, i * L / n, 0, 0, day * 1.2, cao, day * 1.2, vat=0)
        w, h = L / n - day * 1.2, cao - .28
        for i in range(n):
            u = (i + .5) * L / n
            with k.chi("xa"):
                hop(k, mau(c2 or c) * .55, u, .14, 0, w, h, day * .3, vat=0)
            with k.chi("gan"):
                m = max(2, round(w / h))
                for j in range(m):
                    x = u - w / 2 + (j + .5) * w / m
                    for s in (1, -1):
                        k.hop(c2 or c, x, .14 + h / 2, 0, .07, math.hypot(h, w / m), day * .45, rz=s * math.atan2(w / m, h), vat=0)


def tru_bieu(k, x, z, w, y0, h, c="#d8d4c8", c2="#c4bfb1", chu_han=8, bup=True):
    """Trụ biểu nghi môn: đế, thân có khung câu đối, đèn lồng vuông, mũ và búp. h: cao tới hết búp."""
    t = h - w * 2.6
    with k.tai(x, y0, z):
        with k.chat("voi"), k.chi("xa"):
            hop(k, c, 0, 0, 0, w, t, w), hop(k, c2, 0, t, 0, w * 1.25, w * 1.2, w * 1.25), lang_tru(k, c2, [(t + w * 1.2, w * .5), (t + w * 2.4, .02)], 4, dau=False)
        with k.chat("voi"), k.chi("gan"):
            hop(k, c2, 0, 0, 0, w * 1.35, w * .5, w * 1.35, vat=.02), hop(k, c, 0, w * .5, 0, w, t - w * .5, w, vat=.02)
            hop(k, c2, 0, t, 0, w * 1.3, w * .16, w * 1.3, vat=.02), hop(k, c, 0, t + w * .16, 0, w * .95, w * .85, w * .95, vat=.02)
            hop(k, c2, 0, t + w, 0, w * 1.25, w * .14, w * 1.25, vat=.02), hop(k, c2, 0, t + w * 1.14, 0, w * 1.5, w * .12, w * 1.5, vat=.02)
            lang_tru(k, c, [(t + w * 1.26, w * .6), (t + w * 1.45, w * .34)], 4)
            if bup:
                k.tien(c2, [(t + w * 1.4, w * .2), (t + w * 1.6, w * .42), (t + w * 1.9, w * .46), (t + w * 2.2, w * .25), (t + w * 2.6, .02)], 8)
            for q in bon_mat(k):
                with k.chi("gan"):
                    for s in (1, -1):
                        op(k, c2, s * w * .4, w * .7 + (t - w * .9) / 2, w / 2, w * .1, t - w * .9, .03)
                        op(k, c2, 0, t + w * .58 + s * w * .34, w * .475, w * .8, w * .1, .03), op(k, c2, s * w * .36, t + w * .58, w * .475, w * .1, w * .6, .03)
                    op(k, "#8d897d", 0, t + w * .58, w * .475, w * .3, w * .3, .02)
        if chu_han:
            for q in bon_mat(k):
                han(k, "#4a473f", 0, w * .7 + (t - w * .9) / 2, w / 2, w * .42, chu_han, True, (t - w * 1.3) / chu_han / (w * .42))

def khoi_nha(k, x0, x1, z0, z1, y, h, tang, buoc=4.0, c=VOI_VANG, vien="#efe6d0", mat=(0, 1, 2, 3), le=0.0, chat="voi", **kw):
    """Khối nhà chữ nhật nhiều tầng cửa giống nhau. tang: [(y0, w, h, cao_vom[, kieu])], cùng w; mat: 0 trước, 1 phải, 2 sau, 3 trái."""
    P = {0: ((x0, z1), (x1, z1)), 1: ((x1, z1), (x1, z0)), 2: ((x1, z0), (x0, z0)), 3: ((x0, z0), (x0, z1))}
    for q in mat:
        a, b = P[q]
        L = math.dist(a, b)
        n = max(1, int((L - 2 * le) // buoc))
        us = [L / 2 + (i - (n - 1) / 2) * (L - 2 * le) / n for i in range(n)]
        mat_cua(k, a, b, h, [(u, t[1], t[0], t[2], t[3], *t[4:]) for u in us for t in tang], y, c, vien, chat=chat, **{"oc": 9, "n": 4, "khoa": False} | kw)


def vom_vuong(k, c, x, y, z, r, h, c2="#c9c2b0", n=4, dinh=True, goc=None):
    """Mái chuông lợp đá xanh kiểu Pháp trên mặt bằng vuông (hoặc n cạnh), có gân góc và chóp đèn."""
    H = [(0, 1), (.12, .985), (.3, .92), (.5, .79), (.68, .6), (.82, .4), (.92, .24), (1, .16)]
    with k.chat("dat-nung"):
        lang_tru(k, c, [(y + h * a, r * b) for a, b in H], n, x, z, goc, lech=.05)
        R, g = 1 / math.cos(PI / n), PI / n if goc is None else goc
        for i in range(n):
            a = g + i * TAU / n
            k.ong(mau(c) * .8, [(x + math.sin(a) * r * b * R, y + h * t, z + math.cos(a) * r * b * R) for t, b in H], r * .035, 5)
    if dinh:
        with k.chat("voi"):
            hop(k, c2, x, y + h - .02, z, r * .5, r * .09, r * .5, vat=.02)
            lang_tru(k, c2, [(y + h + r * .06, r * .16), (y + h + r * .4, r * .15), (y + h + r * .42, r * .23), (y + h + r * .5, r * .2), (y + h + r * .8, .03)], 8, x, z)
        with k.chat("son"):
            k.ong("#8b8f8c", [(x, y + h + r * .78, z), (x, y + h + r * 1.25, z)], r * .018, 5)


def oval(k, c, c2, x, y, z, w, h):
    """Cửa tròn mắt bò có viền trên mặt +z."""
    P = [(math.cos(a) * w / 2, math.sin(a) * h / 2) for a in np.linspace(0, TAU, 16, endpoint=False)]
    with k.chat("voi"):
        k.them([(x + a * m, y + b * m, z + d) for m, d in ((1.32, 0), (1.32, .12), (1, .12), (1, .02)) for a, b in P], [[j * 16 + i, j * 16 + (i + 1) % 16, j * 16 + 16 + (i + 1) % 16, j * 16 + 16 + i] for j in range(3) for i in range(16)], c)
    with k.chat("kinh"):
        k.them([(x + a, y + b, z + .02) for a, b in P], [list(range(16))], c2)


# ===== NHÀ HÁT LỚN =====
def nha_hat_lon():
    """Nhà hát Lớn Hà Nội (1911), thật 87 x 36 m, cao 26 m tới chóp vòm; mẫu thu còn 0,6: 52 x 22 m."""
    k = tho(mo("nha-hat-lon-ha-noi", sai=.012), 4)
    T, K, K2, NG, CH = "#dfb45f", "#f0e6cf", "#e2d6ba", "#59626a", "#5f7466"
    Y0, Y1, Y2 = .9, 6.6, 14.8  # nền, sàn lầu, chân diềm
    with k.tai(0, 0, 32, s=.6):
        with k.chat("da"):
            hop(k, "#a29d90", 0, 0, -43.5, 38, .3, 90), hop(k, "#b3ada0", 0, .3, -7.4, 37.2, .6, 14.4), hop(k, "#b3ada0", 0, .3, -51, 32.4, .6, 74)
        bac(k, "#bdb7a9", 0, 0, 4.4, 26, Y0, 6, .55, mat=3)
        # --- tầng trệt: đá giả ghép mạch ngang
        for s in (1, -1):
            a, b = sorted((s * 9.4, s * 18))
            mat_cua(k, (a, 0), (b, 0), Y1 - Y0, [(4.3, 2.0, .9, 3.5, 1)], Y0, T, K, nguong=True)
            mat_cua(k, *(((18, 0), (18, -14)) if s > 0 else ((-18, -14), (-18, 0))), 16.4 - Y0, [(u, 1.7, *v) for u in (3.4, 7, 10.6) for v in ((.9, 3.4, 1), (7.0, 4.2, 1))], Y0, T, K)
            with k.chat("voi"):
                hop(k, T, s * 9.6, Y0, -2.2, .5, Y1 - Y0, 4.6, vat=0)
        LO = [(3.76 * (i + .5), 2.3, 0, 4.4, 1) for i in range(5)]
        tuong_vom(k, (-9.4, -.7), (9.4, -.7), Y1 - Y0, LO, .7, Y0, T, oc=2)
        mat_cua(k, (-9.4, -4.2), (9.4, -4.2), Y1 - Y0, LO, Y0, T, K, kieu="go", c_go="#5b3a2a")
        with k.chat("voi"):
            for i in range(5):
                vien_vom(k, K, -7.52 + 3.76 * i, Y0, -.35, 2.3, 4.4, 1, .22, .1, 8)
            for v in (1.5, 2.3, 3.1, 3.9, 4.7):  # mạch ngang
                for s in (1, -1):
                    for a, b in ((9.4, 12.45), (14.95, 18.03)):
                        op(k, K2, s * (a + b) / 2, Y0 + v - .8, .2, b - a, .1, .07)
                for i in range(6):
                    w = 1.0 if 0 < i < 5 else .5
                    op(k, K2, max(-9.15, min(9.15, -9.4 + 3.76 * i)), Y0 + v - .8, -.35, w, .1, .07)
            hop(k, K, 0, Y1 - .35, -7, 37, .4, 15, vat=.04), hop(k, K2, 0, Y1 + .02, -7, 36.5, .2, 14.6, vat=.02)
        # --- lầu: hiên cột Ionic năm gian
        LO2 = [(3.76 * (i + .5), 1.9, 0, 4.6, 1) for i in range(5)]
        mat_cua(k, (-9.4, -4.2), (9.4, -4.2), Y2 - Y1, LO2, Y1 + .2, T, K)
        with k.chat("voi"):
            for i in range(5):
                op(k, K, -7.52 + 3.76 * i, Y1 + 6.4, -4.0, 1.5, 1.3, .08), op(k, "#d8a950", -7.52 + 3.76 * i, Y1 + 6.4, -3.92, 1.1, .9, .03)
            for i in range(6):
                x = -9.0 + 3.6 * i
                cot(k, K, x, Y1 + .2, -.7, Y2 - Y1 - .2, .52, "tay", K2)
                for s in (1, -1):  # cuộn xoắn Ionic
                    with k.chi("gan"):
                        k.vanh(K2, x + s * .5, Y2 - .5, -.16, .17, .09, rx=V2, canh=8, ngang=4)
            for i in range(5):
                con_tien(k, K, (-9.0 + 3.6 * i + .6, -.7), (-9.0 + 3.6 * (i + 1) - .6, -.7), Y1 + .2, 1.05, .42)
        # --- hai khối góc: cột đôi, cửa lớn có ban công
        for s in (1, -1):
            a, b = sorted((s * 9.4, s * 18))
            mat_cua(k, (a, 0), (b, 0), Y2 - Y1, [(4.3, 2.1, .1, 4.9, 1)], Y1 + .2, T, K)
            with k.chat("voi"):
                hop(k, T, s * 9.6, Y1 + .2, -2.2, .5, Y2 - Y1, 4.2, vat=0)
                for u in (9.95, 11.35, 16.05, 17.45):
                    cot(k, K, s * u, Y1 + .2, .55, Y2 - Y1 - .2, .47, "tay", K2)
                    hop(k, K, s * u, Y0, .5, 1.25, Y1 - Y0 - .2, .9, vat=.03)
                hop(k, K, s * 13.7, Y1 - .15, .75, 3.7, .35, 1.6, vat=.04)
                con_tien(k, K, (s * 13.7 - 1.75, 1.35), (s * 13.7 + 1.75, 1.35), Y1 + .2, 1.0, .4)
                da_giac(k, K, [(-1.9, 0), (1.9, 0), (0, .95)], .5, .5, s * 13.7, Y1 + 5.75)
                op(k, K, s * 13.7, Y1 + 7.15, .2, 2.2, .7, .08)
                for u in (12.75, 14.65):  # con sơn đỡ ban công
                    hop(k, K2, s * u, Y1 - .85, .6, .35, .75, .9, vat=.05)
        # --- diềm mái và lan can mái
        with k.chat("voi"):
            hop(k, K, 0, Y2, -6.9, 37.0, .7, 15.9, vat=.03), hop(k, T, 0, Y2 + .7, -6.95, 36.4, .75, 15.2, vat=0)
            phao(k, K, 0, Y2 + 1.4, -6.95, 36.6, 15.4, .75, .75)
            with k.chi("gan"):
                for i in range(46):
                    op(k, K, -17.8 + i * .79, Y2 + 1.3, .66, .3, .26, .45)
                for s in (1, -1):
                    with k.tai(0, 0, -6.95, ry=s * V2):
                        for i in range(18):
                            op(k, K, -7 + i * .82, Y2 + 1.3, 18.2, .3, .26, .4)
        Y3 = Y2 + 2.15
        con_tien(k, K, (-9.2, .1), (9.2, .1), Y3, 1.25, .5, 5, .36)
        for s in (1, -1):
            con_tien(k, K, (s * 18, 0), (s * 18, -13.5), Y3, 1.25, .55, 4, .36)
            x = s * 13.7
            with k.chat("voi"):  # chân vòm góc có mắt bò
                hop(k, K, x, Y3, -4.0, 8.6, .5, 8.6, vat=.04), hop(k, T, x, Y3 + .5, -4.0, 7.7, 1.9, 7.7, vat=.03), hop(k, K, x, Y3 + 2.4, -4.0, 8.4, .4, 8.4, vat=.06)
            with k.tai(x, Y3 + 1.45, -4.0):
                for q in bon_mat(k):
                    oval(k, K, "#2f3b42", 0, 0, 3.86, 1.5, 1.1)
                    with k.chat("voi"):
                        for u in (-3.3, 3.3):
                            op(k, K, u, 0, 3.85, .8, 1.9, .1)
            vom_vuong(k, NG, x, Y3 + 2.8, -4.0, 3.75, 4.6)
            with k.tai(x, Y3 + 4.3, -4.0):  # cửa mái
                for q in bon_mat(k):
                    with k.chat("voi"):
                        hop(k, K, 0, -.9, 3.2, 1.7, 1.7, 1.0, vat=.03), da_giac(k, K, [(-1.15, 0), (1.15, 0), (0, .75)], 3.85, 1.1, 0, .8)
                    with k.chat("kinh"):
                        tam(k, "#2f3b42", 0, -.05, 3.72, 1.0, 1.2)
        # vòm nhỏ giữa, cờ
        with k.chat("voi"):
            hop(k, T, 0, Y3, -7, 9, 2.0, 7, vat=.03), hop(k, K, 0, Y3 + 2.0, -7, 9.5, .35, 7.5, vat=.05)
        with k.tai(0, Y3 + 1.05, -7):
            for u in (-2.6, 0, 2.6):
                oval(k, K, "#2f3b42", u, 0, 3.5, 1.1, 1.1)
        vom_vuong(k, NG, 0, Y3 + 2.35, -7, 3.3, 3.2, dinh=False)
        co_to_quoc(k, 0, Y3 + 5.4, -7, 5.2, 3.2, .07)
        with k.chat("dat-nung"):  # mái dốc khối trước
            lang_tru(k, NG, [(Y3 - .05, 6.6), (Y3 + 1.5, 6.3)], 4, 0, -7)
        # --- khối khán phòng
        tang = [(1.0, 1.7, 3.3, 0), (6.6, 1.7, 4.0, 1)]
        khoi_nha(k, -16, 16, -53, -14, Y0, 13, tang, 4.3, T, K, (1, 3), kieu="chop", chop=CH)
        with k.chat("voi"):
            for y, h, r in ((Y1 - .2, .45, .3), (Y0, .7, .3), (Y0 + 12.3, .5, .35), (Y0 + 12.8, .4, .8)):
                hop(k, K, 0, y, -33.4, 32 + 2 * r + .4, h, 38.9, vat=.03)
            for s in (1, -1):
                with k.tai(0, 0, 0, ry=s * V2):
                    for i in range(10):
                        op(k, K, s * (33.5 + (i - 4.5) * 4.33), Y0 + 9, 16.2, .55, 6.6, .14)
        # tiền sảnh phụ hai hông có mái kính sắt
        for s in (1, -1):
            with k.tai(s * 16.2, 0, -33.5, ry=s * V2):
                bac(k, "#bdb7a9", 0, 0, 3.2, 7, Y0, 4, .5)
                with k.chat("son"):
                    k.hop("#3f4a46", 0, 5.2, 2.0, 9, .16, 3.6, rx=-.1, vat=.02)
                    for u in (-4.1, 4.1):
                        k.ong("#3f4a46", [(u, 0, 3.4), (u, 5.0, 3.4)], .09, 6)
                    with k.chi("gan"):
                        for u in np.linspace(-4.2, 4.2, 13):
                            op(k, "#cfd6d2", u, 4.85, 3.78, .4, .3, .03)
        y = mai_doc(k, NG, 0, -33.5, 16.6, 19.6, 3.0, 13.5, 6.2, Y0 + 13.2)
        with k.chat("voi"):
            for z in (-24, -33.5, -43):  # ống thoáng trên nóc
                hop(k, "#c9c2b0", 0, y - .1, z, 1.6, 1.3, 1.6, vat=.04), lang_tru(k, NG, [(y + 1.2, 1.1), (y + 1.9, .1)], 4, 0, z)
        # --- tháp sân khấu
        khoi_nha(k, -13.5, 13.5, -76, -53, Y0 + 12.8, 8.4, [(3.2, 1.6, 3.2, 1)], 4.4, T, K, oc=2.2)
        khoi_nha(k, -15.4, 15.4, -87, -53, Y0, 13, tang, 4.3, T, K, (1, 2, 3), kieu="chop", chop=CH)
        with k.chat("voi"):
            for y, h, r in ((Y1 - .2, .45, .3), (Y0, .7, .3), (Y0 + 12.3, .5, .35), (Y0 + 12.8, .4, .7)):
                hop(k, K, 0, y, -70, 30.8 + 2 * r, h, 34 + 2 * r, vat=.03)
            hop(k, K, 0, Y0 + 20.9, -64.5, 27.8, .5, 23.8, vat=.03), phao(k, K, 0, Y0 + 21.4, -64.5, 27.4, 23.4, .7, .5, 2)
            for sx in (1, -1):
                for z in (-53.2, -75.8):
                    hop(k, K, sx * 13.4, Y0 + 13, z, 1.1, 8, 1.1, vat=.03)
        mai_doc(k, NG, 0, -64.5, 14.2, 12.2, 5.5, 3.5, 5.2, Y0 + 21.9)
        with k.chat("voi"):
            hop(k, "#a9a08c", 0, Y0 + 13.1, -81.3, 30.4, .15, 10.4)
        con_tien(k, K, (15.4, -87), (-15.4, -87), Y0 + 13.2, 1.1, .6, 6, .36)
        with k.chat("go-tron"):  # cửa hậu đài
            op(k, "#54402f", 0, Y0 + 1.7, -87.45, 4.4, 3.4, -.1)
    k.xong(ao=2.4, dam=.7)


def mai_doc(k, c, x, z, X, Z, Xt, Zt, h, y, hang=6):
    """Mái bốn dốc phẳng lợp đá: mép dưới nửa cỡ X, Z; mép trên nửa cỡ Xt, Zt. Có gờ nóc và viền chì ở góc."""
    P = lambda t: [(x + sx * (X + (Xt - X) * t), y + h * t, z + sz * (Z + (Zt - Z) * t)) for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
    c = mau(c)
    with k.chat("dat-nung"):
        for i in range(hang):
            a, b = P(i / hang), P((i + 1) / hang)
            for q in range(4):
                A, B, C, D = (np.array(v) for v in (a[q], a[(q + 1) % 4], b[(q + 1) % 4], b[q]))
                n = max(2, round(np.linalg.norm(B - A) / 5))
                V = [A + (B - A) * j / n for j in range(n + 1)] + [D + (C - D) * j / n for j in range(n + 1)]
                k.them(V, [[j, j + 1, n + 2 + j, n + 1 + j] for j in range(n)], c * rng_uv.uniform(.86, 1.12, len(V))[:, None])
        k.them(P(1), [[0, 1, 2, 3]], c * .9)
        a, b = P(0), P(1)
        for q in range(4):
            k.ong(c * .75, [a[q], b[q]], .14, 5), k.ong(c * .75, [b[q], b[(q + 1) % 4]], .14, 5)
    return y + h


# ===== CẦU THÊ HÚC =====
def nan_mong(k, c, a, b, w=.045):
    """Nan lan can mảnh dọc trục z, tiết diện thoi 4 mặt, bỏ hai đầu (8 tam giác)."""
    a, b = np.array(a, float), np.array(b, float)
    t = (b - a) / np.linalg.norm(b - a)
    e = np.array((1.0, 0, 0))
    f = np.cross(t, e)
    G = [e * w / 2, f * w / 2, -e * w / 2, -f * w / 2]
    k.them([p + g for p in (a, b) for g in G], [[i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i] for i in range(4)], c)


def the_huc():
    """Cầu Thê Húc: cầu gỗ sơn son cong 15 nhịp, dài 45 m, rộng 2,6 m, 32 cột tròn; đầu đảo là cổng Đắc Nguyệt Lâu hai tầng, hồ nước quanh cầu."""
    k = mo("cau-the-huc", sai=.012)
    S1, S2, S3 = "#b32d1e", "#8f2419", "#c94630"
    L, Y = 45.0, lambda z: 1.55 + 1.05 * (1 - (z / 22.5) ** 2)
    N, z0 = 15, 8.0
    mat_nuoc(k, 0, .12, z0, 13, L + 5, "#4c6a52")
    with k.chat("da"):
        hop(k, "#77766a", 0, -.05, z0, 13, .1, L + 5)
    with k.tai(0, 0, z0):
        for i in range(N + 1):
            z = 22.5 - 3 * i
            y = Y(z)
            with k.chat("go-tron"):
                for s in (1, -1):
                    if i in (0, N):
                        continue
                    k.ong(S2, [(s * 1.12, .02, z), (s * 1.05, y - .3, z)], .15, 8)
                k.hop(S2, 0, y - .3, z, 3.0, .24, .26, vat=0)
                if 0 < i < N:
                    k.hop(S2, 0, y * .45, z, 2.3, .14, .14, vat=.01)
            for s in (1, -1):  # trụ lan can có búp
                with k.chat("go-tron"):
                    hop(k, S1, s * 1.36, y - .15, z, .16, 1.32, .16, vat=.01)
                    lang_tru(k, S3, [(y + 1.17, .1), (y + 1.24, .11), (y + 1.36, .02)], 4, s * 1.36, z)
        for i in range(N):
            za, zb = 22.5 - 3 * i, 19.5 - 3 * i
            ya, yb = Y(za), Y(zb)
            with k.chat("go-tron"):
                for s in (1, 0, -1):
                    thanh(k, S2, (s * 1.05, ya - .13, za), (s * 1.05, yb - .13, zb), .18, .2)
                m = 10
                for j in range(m):
                    t = (j + .5) / m
                    with k.chi("gan"):
                        k.hop("#a5402e" if j % 2 else "#983424", 0, ya + (yb - ya) * t + .01, za - 3 * t, 2.95, .08, 3 / m - .025, rx=math.atan2(yb - ya, 3), vat=0)
                with k.chi("xa"):
                    thanh(k, "#983424", (0, ya, za), (0, yb, zb), 2.9, .1)
                for s in (1, -1):
                    x = s * 1.36
                    for v, h in ((1.02, .1), (.74, .06), (.2, .07)):
                        thanh(k, S1, (x, ya + v, za), (x, yb + v, zb), .1, h)
                    with k.chi("gan"):
                        for j in range(1, 4):  # song đứng và ô chữ nhật lồng
                            t = j / 4
                            hop(k, S1, x, ya + (yb - ya) * t + .2, za - 3 * t, .07, .84, .07, vat=0)
                        for j in range(4):
                            a, b = (j + .24) / 4, (j + .76) / 4
                            for v in (.36, .6):
                                nan_mong(k, S3, (x, ya + (yb - ya) * a + v, za - 3 * a), (x, ya + (yb - ya) * b + v, za - 3 * b))
                            for t in (a, b):
                                nan_mong(k, S3, (x, ya + (yb - ya) * t + .36, za - 3 * t), (x, ya + (yb - ya) * t + .6, za - 3 * t))
    # hai mố bờ
    with k.chat("da"):
        hop(k, "#8d887a", 0, 0, z0 + 24.6, 8, 1.35, 4.2, vat=.06)
    bac(k, "#9d978a", 0, 0, z0 + 28.0, 3.2, 1.55, 6, .3, "da")
    with k.chat("voi"):
        for s in (1, -1):
            tru_bieu(k, s * 2.1, z0 + 24.0, .7, 1.35, 4.9, "#d9d3c4", "#bfb8a7", 4)
            lan_can_hoa(k, "#c9c3b4", (s * 3.9, z0 + 26.6), (s * 3.9, z0 + 22.6), 1.35, .8, 1.3)
    # đảo và Đắc Nguyệt Lâu
    zd = z0 - 22.5 - 3.9
    with k.chat("da"):
        for i in range(30):  # đá kè đảo
            a = i * TAU / 30
            x, z = math.sin(a) * 6.1, zd + math.cos(a) * 4.1
            if abs(x) > 1.6 or z < zd:
                r = rng.uniform(.55, .85)
                k.cau("#6f6d61", x, .45, z, r, r * 1.05, r, muc=1, lech=.15, xoay_=(rng.uniform(0, 3), rng.uniform(0, 3), 0))
        hop(k, "#8c877a", 0, 1.0, zd + 3.6, 3.6, .54, .9, vat=.03)
    with k.chat("dat"):
        lang_tru(k, "#7d745c", [(0, 4.6), (1.2, 4.3)], 4, 0, zd)
        hop(k, "#7d745c", 0, 0, zd, 11, 1.15, 6.4, vat=.3)
    with k.chat("gach-san"):
        hop(k, "#8d5f4d", 0, 1.1, zd, 6.6, .42, 6.6, vat=.02)
    with k.tai(0, 1.52, zd):
        A, B = "#dcd3bd", "#c2b69c"
        U, H = 2.45, 3.5
        for q in bon_mat(k):
            cua = q % 2 == 0
            tuong_vom(k, (-U, U - .2), (U, U - .2), H, [(U, 1.7, 0 if cua else 1.1, 2.6 if cua else 1.3, 1)], .4, 0, A, oc=1, n=10, xa="that" if cua else "to")
            with k.chat("voi"):
                vien_vom(k, B, 0, 0 if cua else 1.1, U, 1.7, 2.6 if cua else 1.3, 1, .18, .08, 10, khoa=False)
                for s in (1, -1):
                    op(k, B, s * 2.32, H / 2, U, .34, H, .1)
                    if cua:  # phù điêu Long Mã, Thần Quy trong ô
                        op(k, B, s * 1.6, 1.75, U, .75, 1.7, .05), op(k, "#a99c80", s * 1.6, 1.75, U + .05, .6, 1.5, .01)
                        with k.chi("gan"):
                            with k.tai(s * 1.6, 1.4, U + .07):
                                k.ong("#d6c7a2", [(-.2, -.3, 0), (.15, -.1, .02), (-.15, .15, .02), (.12, .4, .02), (0, .62, 0)], [.05, .09, .1, .08, .03], 6)
                                for v in (-.2, .1, .4):
                                    k.ong("#8f7f5e", [(0, v, .02), (.2, v + .1, .02)], [.04, .01], 4)
            if cua:
                with k.chat("son"):
                    op(k, "#8e2a1e", 0, 3.08, U, 1.9, .46, .07), op(k, "#d0a24a", 0, 3.08, U - .01, 2.0, .56, .05)
                han(k, "#e6c468", 0, 3.08, U + .07, .32, 3, cach=1.7)
        with k.chat("voi"):
            hop(k, "#b7ab90", 0, H - .08, 0, 4.6, .1, 4.6), phao(k, B, 0, H, 0, 4.9, 4.9, .18, .2, 2)
        y = mai_dao(k, 0, 0, 3.15, 3.15, 1.85, 1.85, .8, H + .16, "#8a5442", "#b3a68d", up=.45, cot=.29, hang=3, dao=.32)
        with k.chat("voi"):
            for q in bon_mat(k):
                vach_tron(k, A, 3.4, 2.15, 1.05, .62, 1.7, y=y - .12)
                k.vanh(B, 0, y + .93, 1.7, .66, .08, rx=V2, canh=20, ngang=5)
                for s in (1, -1):
                    op(k, B, s * 1.62, y + .9, 1.7, .22, 2.1, .08)
        with k.chat("go-tron"):
            for q in bon_mat(k):  # cửa sổ mặt trăng
                k.them([(math.cos(a) * .62, y + .93 + math.sin(a) * .62, 1.58) for a in np.linspace(0, TAU, 16, endpoint=False)], [list(range(16))], "#4b241b")
                with k.chi("gan"):
                    for i in range(-2, 3):
                        w = math.sqrt(.62 ** 2 - (i * .22) ** 2) * 2
                        op(k, "#8e3325", i * .22, y + .93, 1.58, .045, w, .04), op(k, "#8e3325", 0, y + .93 + i * .22, 1.58, w, .045, .04)
        with k.chat("voi"):
            phao(k, B, 0, y + 1.95, 0, 3.4, 3.4, .16, .2, 2)
        y = mai_dao(k, 0, 0, 2.35, 2.25, 1.3, 0, 1.15, y + 2.1, "#8a5442", "#b3a68d", up=.45, cot=.29, hang=4, dao=.32)
        with k.chat("dat-nung"):
            for s in (1, -1):
                k.ong("#a99c84", [(s * 1.2, y - .12, 0), (s * 1.48, y, 0), (s * 1.6, y + .28, 0), (s * 1.42, y + .42, 0)], [.11, .12, .08, .02], 7)
        rong_chau(k, 0, y - .02, 0, .58, "#a99c84")
        for s in (1, -1):  # tường thấp nối và cây
            with k.chat("voi"):
                lan_can_hoa(k, B, (s * 2.7, -.2) if s > 0 else (-5.0, -.2), (s * 5.0, -.2) if s > 0 else (-2.7, -.2), -.35, .95, 1.2, .22)
            cay_tron(k, s * 4.2, -.4, 1.6, .75, 1.5), cay_tron(k, s * 4.4, -.4, -1.8, .95, 2.2, "#476636")
    phong_hoa(k, .32)
    k.xong(ao=1.6, dam=.7)


# ===== THÁP CHÙA TRẤN QUỐC =====
def mai_nhieu_canh(k, c, y, r0, r1, h, up, n=6, bo="#93594a", day=.07):
    """Mái hiên nhỏ n cạnh, góc hất lên; r tính tới giữa cạnh, y là mép dưới."""
    R = math.tan(PI / n)
    us = np.linspace(-1, 1, 7)
    for i in range(n):
        with k.tai(ry=i * TAU / n):
            m = lambda r, yy, cong: [(u * r * R, yy + cong * abs(u) ** 3, r + cong * .35 * abs(u) ** 3) for u in us]
            V = m(r0, y, up) + m(r0, y + day, up) + m((r0 + r1) / 2, y + day + h * .38, up * .3) + m(r1, y + day + h, 0)
            F = [[a * 7 + j, a * 7 + j + 1, a * 7 + j + 8, a * 7 + j + 7] for a in range(3) for j in range(6)]
            k.them(V, F, np.repeat([mau(c) * .7, mau(c) * .85, mau(c), mau(c) * .9], 7, 0))
            D = m(r0, y, up) + m(r1, y - .02, 0)
            k.them(D, [[7 + j, 8 + j, j + 1, j] for j in range(6)], mau(c) * .55)
            with k.chi("gan"):
                e = r0 * R
                k.ong(bo, [(r1 * R, y + day + h, r1), ((r0 + r1) / 2 * R, y + day + h * .4 + up * .3, (r0 + r1) / 2 + up * .1), (e, y + day + up, r0 + up * .35), (e * 1.05, y + day + up * 1.6, (r0 + up * .35) * 1.05)], [.035, .04, .035, .01], 4)
                for u in np.linspace(-.8, .8, max(4, round(r0 * 4.4))):
                    k.ong(mau(c) * 1.08, [(u * r0 * R, y + day + up * abs(u) ** 3, r0 + .005), (u * r1 * R, y + day + h, r1)], .025, 4)


def tran_quoc():
    """Bảo tháp Lục Độ Đài Sen chùa Trấn Quốc (2003): lục lăng 11 tầng cao 15 m, gạch đỏ, mỗi mặt mỗi tầng một ô vòm có tượng A Di Đà trắng, đỉnh toà sen chín tầng."""
    k = mo("thap-tran-quoc", sai=.006)
    G, G2, D = "#95604f", "#7f4e41", "#a9a396"
    with k.chat("gach-san"):
        lang_tru(k, "#94604c", [(0, 4.2), (.18, 4.2)], 6)
    with k.chat("da"):
        lang_tru(k, D, [(.18, 3.0), (.42, 3.0)], 6), lang_tru(k, "#b7b1a3", [(.42, 2.6), (.55, 2.55), (.62, 2.3), (.9, 2.3), (.96, 2.5), (1.08, 2.5)], 6)
        for i in range(6):
            with k.tai(ry=i * TAU / 6), k.chi("gan"):
                for u in np.linspace(-1.1, 1.1, 5):  # cánh sen đế đá
                    P = [(-.2, 0), (.2, 0), (.24, .14), (0, .3), (-.24, .14)]
                    k.them([(u + a, .6 + b, 2.3 + .02 + .16 * b / .3) for a, b in P], [list(range(5))], "#c9c3b5")
    y, R6 = 1.08, math.tan(PI / 6)
    for t in range(11):
        r = 1.72 * (1 - t / 11 * .5)
        h = 1.24 * (1 - t / 11 * .32)
        th = h * .74
        with k.chat("gach"):
            lang_tru(k, G2, [(y, r + .1), (y + .1, r + .1), (y + .12, r - .1), (y + th, r - .1), (y + th + .02, r + .04), (y + th + .08, r + .08)], 6)
        for i in range(6):
            with k.tai(0, y, 0, ry=i * TAU / 6):
                w, rr = 2 * r * R6, r - .1
                wn, hn = w * .42, (th - .16) * .86
                with k.chat("gach"):
                    for s in (1, -1):  # trụ góc, vai vòm
                        op(k, G, s * (w / 2 - .1), .12 + (th - .12) / 2, rr, .2, th - .12, .1)
                        op(k, G, s * (wn / 2 + (w / 2 - .2 - wn / 2) / 2), .12 + (th - .12) / 2, rr, w / 2 - .2 - wn / 2, th - .12, .05)
                P = _day_vom_xa(wn, hn, 1)
                with k.chat("son"):
                    k.them([(a, .13 + b, rr + .055) for a, b in [(-wn / 2, 0), (wn / 2, 0)] + P], [list(range(len(P) + 2))], "#5c2418" if t % 2 else "#642a1b")
                with k.chat("voi"):
                    Pn = [(-wn / 2, 0)] + P[::-1] + [(wn / 2, 0)]
                    with k.chi("gan"):  # viền ô vòm, một dải liền
                        Q = [np.array((a * f, .13 + b * (f if b > 0 else 1), rr + .09)) for a, b in Pn for f in (.95, 1.09)]
                        Q += [q - (0, 0, .04) for q in Q[1::2]]
                        m = len(Pn)
                        k.them(Q, [[2 * j + 1, 2 * j, 2 * j + 2, 2 * j + 3] for j in range(m - 1)] + [[2 * m + j, 2 * j + 1, 2 * j + 3, 2 * m + j + 1] for j in range(m - 1)], "#dcc598")
                with k.chat("da-nguoi"):  # tượng đá trắng ngồi thiền trên toà sen
                    W = "#efece2"
                    c_ = hn * .8
                    with k.chi("gan"):
                        lang_tru(k, W, [(.13, c_ * .2), (.13 + c_ * .15, c_ * .28)], 6, 0, rr + .12)
                        lang_tru(k, W, [(.13 + c_ * .15, c_ * .3), (.13 + c_ * .3, c_ * .26), (.13 + c_ * .64, c_ * .17), (.13 + c_ * .73, c_ * .06)], 6, 0, rr + .11)
                        k.cau(W, 0, .13 + c_ * .84, rr + .12, c_ * .1, c_ * .125, c_ * .1, muc=1)
                    with k.chi("xa"):
                        op(k, W, 0, .13 + c_ * .45, rr + .06, c_ * .42, c_ * .9, .06)
        with k.chat("dat-nung"):
            mai_nhieu_canh(k, "#936050", y + th + .06, r + .34, r * .96, h * .15, .13)
        y += h
    with k.chat("gach"):
        lang_tru(k, G2, [(y, .8), (y + .2, .8), (y + .24, .6)], 6)
    with k.chat("da"):  # cửu phẩm liên hoa
        yy = y + .2
        k.tien("#c9c4b7", [(yy, .5), (yy + .1, .55), (yy + .2, .42)], 12)
        for j in range(9):
            r, v = .5 * (1 - j / 9 * .72), yy + .18 + j * .15
            k.tien("#d5d0c4", [(v, r * .55), (v + .07, r), (v + .1, r * .97), (v + .15, r * .5)], 12)
            with k.chi("gan"):
                for i in range(8):
                    a = i * TAU / 8 + j * .4
                    k.la("#e2ddd0", (math.sin(a) * r * .8, v + .03, math.cos(a) * r * .8), (math.sin(a), .9, math.cos(a)), r * .5, r * .42, None, -.3, dot=2)
        k.tien("#c9c4b7", [(yy + 1.5, .1), (yy + 1.62, .16), (yy + 1.78, .13), (yy + 1.95, .05), (yy + 2.15, .012)], 10)
        with k.chi("xa"):  # bản nhẹ: đỉnh tháp chín tầng sen là một chóp trơn
            lang_tru(k, "#b9b4a7", [(yy - .1, .55), (yy + .6, .42), (yy + 1.5, .16), (yy + 2.15, .02)], 6)
    # lan can đá quanh chân, bậc lên, đỉnh hương
    with k.chat("da"):
        for i in range(6):
            with k.tai(ry=i * TAU / 6):
                w = 2 * 3.7 * R6
                for a, b in (((-w / 2, -.75), (.75, w / 2)) if i == 0 else ((-w / 2, w / 2),)):
                    hop(k, "#b3ad9f", (a + b) / 2, .7, 3.7, b - a, .1, .16, vat=.015), hop(k, "#b3ad9f", (a + b) / 2, .18, 3.7, b - a, .12, .18, vat=.015)
                    n = max(1, round((b - a) / 1.3))
                    for j in range(n + 1):
                        x = a + (b - a) * j / n
                        hop(k, "#bfb9ab", x, .18, 3.7, .17, .78, .17, vat=.015), lang_tru(k, "#bfb9ab", [(.96, .06), (1.03, .1), (1.14, .01)], 6, x, 3.7)
                    with k.chi("gan"):
                        for j in range(n):
                            op(k, "#9b9587", a + (b - a) * (j + .5) / n, .5, 3.66, (b - a) / n - .25, .34, .07)
    bac(k, D, 0, 0, 4.75, 1.4, .18, 1, .4)
    with k.chat("dong"):
        k.tien("#8a6a3c", [(.42, .12), (.5, .2), (.72, .3), (.86, .28), (.9, .33), (.94, .33), (.94, .26)], 12, tam=(0, 2.85))
        for i in range(3):
            a = i * TAU / 3
            k.ong("#8a6a3c", [(math.sin(a) * .2, .55, 2.85 + math.cos(a) * .2), (math.sin(a) * .26, .42, 2.85 + math.cos(a) * .26)], [.05, .03], 5)
    for a in (.5, 1.55, 2.6, 3.7, 4.75, 5.8):
        cay_tron(k, math.sin(a) * 3.35, .18, math.cos(a) * 3.35, .22, .5)
    k.xong(ao=1.0, dam=.65)


# ===== VĂN MIẾU MÔN =====
def van_mieu_mon():
    """Cổng Văn Miếu Môn: tầng dưới 9,8 x 5,6 m có cổng vòm và bốn trụ biểu, vọng lâu ba cửa vòm mái đao, cao 10,8 m; hai cổng nhỏ và tường gạch hai bên, rộng 24 m."""
    k = mo("van-mieu-mon")
    A, B, D = "#dbd7cb", "#c2bdaf", "#8d887b"
    X, Z = 4.5, 2.5
    with k.chat("gach-san"):
        hop(k, "#8a5b49", 0, 0, 0, 25, .15, 11)
    with k.chat("da"):
        hop(k, D, 0, .15, 0, 10.6, .2, 6.6, vat=.03)
        for z in (3.5, -3.5):
            hop(k, D, 0, .15, z, 3.8, .1, .5, vat=.02)
    y0 = .35
    for ry in (0, PI):
        with k.tai(0, y0, 0, ry=ry):
            tuong_vom(k, (-X, Z), (X, Z), 4.3, [(X, 2.7, 0, 3.55, 1)], .5, 0, A, oc=1.1, n=12, xa="that")
            with k.chat("voi"):
                vien_vom(k, B, 0, 0, Z + .25, 2.7, 3.55, 1, .3, .1, 12, khoa=False)
                for s in (1, -1):
                    vien_u = s * 2.75  # ô chữ thọ chạm thủng
                    op(k, B, vien_u, 2.05, Z + .25, 1.5, 2.1, .05), op(k, "#6d695e", vien_u, 2.05, Z + .3, 1.16, 1.76, .01)
                    with k.chi("gan"):
                        for v in np.linspace(-.72, .72, 7):
                            op(k, A, vien_u, 2.05 + v, Z + .3, (1.0, .64)[round(v / .24) % 2], .09, .05)
                        for e in (-.5, -.2, .2, .5):
                            op(k, A, vien_u + e, 2.05, Z + .3, .08, 1.5 if abs(e) < .3 else 1.0, .05)
                    op(k, B, vien_u, .32, Z + .25, 2.9, .6, .07)
                op(k, B, 0, 3.95, Z + .25, 8.4, .12, .08)
            # cánh cửa gỗ mở, tấm chạm vòm
            with k.chat("go-tron"):
                for s in (1, -1):
                    k.hop("#6e2a20", s * 1.28, 1.15, Z - .95, .08, 2.3, 1.25, vat=.01)
                if ry == 0:
                    P = [(-1.35, 2.2), (1.35, 2.2)] + [(1.35 * math.cos(a), 2.2 + 1.35 * math.sin(a)) for a in np.linspace(0, PI, 13)[1:-1]]
                    k.them([(a, b, Z - .3) for a, b in P], [list(range(len(P)))], "#6b3022"), k.them([(a, b, Z - .34) for a, b in P], [list(range(len(P)))[::-1]], "#5a281d")
                    op(k, "#54241b", 0, 2.2, Z - .34, 2.7, .16, .1)
                    with k.chi("gan"):
                        for e in np.linspace(.3, PI - .3, 9):
                            op(k, "#b08a4a", math.cos(e) * .9, 2.32 + math.sin(e) * .85, Z - .3, .2, .1, .03, rz=e)
    for s in (1, -1):  # hai hông
        with k.tai(0, y0, 0, ry=s * V2):
            tuong_vom(k, (-Z, X), (Z, X), 4.3, (), .5, 0, A, trong=False, oc=1.1)
            with k.chat("voi"):
                op(k, B, 0, 2.1, X + .25, 3.4, 2.4, .05), op(k, A, 0, 2.1, X + .3, 3.0, 2.0, .02)
    with k.chat("voi"):
        hop(k, "#b5b0a2", 0, y0 + 3.75, 0, 2 * X - .2, .5, 2 * Z - .2)
        phao(k, B, 0, y0 + 4.2, 0, 2 * X + .5, 2 * Z + .5, .22, .34)
    y1 = y0 + 4.54
    with k.chat("gach-san"):
        hop(k, "#83705f", 0, y1, 0, 2 * X, .06, 2 * Z)
    with k.chat("voi"):
        for s in (1, -1):
            lan_can_hoa(k, B, (-X - .05, s * (Z + .1)), (X + .05, s * (Z + .1)), y1, .85, 1.5, c2="#aaa595")
            lan_can_hoa(k, B, (s * (X + .1), -Z), (s * (X + .1), Z), y1, .85, 1.7, c2="#aaa595")
    for sx in (1, -1):
        for sz in (1, -1):
            tru_bieu(k, sx * (X + .3), sz * (Z + .35), .82, .3, 7.6, A, B, 9)
    # vọng lâu
    U, W = 2.45, 1.55
    for ry in (0, PI):
        with k.tai(0, y1, 0, ry=ry):
            tuong_vom(k, (-U, W), (U, W), 3.3, [(.75, .85, .45, 1.75, 1), (U, 1.35, .3, 2.25, 1), (2 * U - .75, .85, .45, 1.75, 1)], .3, 0, A, oc=1, n=8)
            with k.chat("voi"):
                for x, w, a, h in ((0, 1.35, .3, 2.25), (-1.7, .85, .45, 1.75), (1.7, .85, .45, 1.75)):
                    vien_vom(k, B, x, a, W + .15, w, h, 1, .1, .06, 8, khoa=False)
                op(k, B, 0, .16, W + .15, 4.9, .3, .1)
                for u in (-2.42, 2.42):
                    op(k, B, u, 1.65, W + .15, .3, 3.3, .1)
                k.hop("#a8412f", 0, 2.93, W + .2, 2.5, .5, .06, vat=.01)
            han(k, "#e3cf93", 0, 2.93, W + .23, .34, 3, cach=1.9)
    for s in (1, -1):
        with k.tai(0, y1, 0, ry=s * V2):
            tuong_vom(k, (-W, U), (W, U), 3.3, [(W, 1.1, .45, 1.9, 1)], .3, 0, A, oc=1, n=8)
            with k.chat("voi"):
                vien_vom(k, B, 0, .45, U + .15, 1.1, 1.9, 1, .1, .06, 8, khoa=False)
    with k.chat("voi"):
        phao(k, B, 0, y1 + 3.15, 0, 2 * U + .3, 2 * W + .3, .2, .28)
        hop(k, "#a9a496", 0, y1 + 3.0, 0, 2 * U, .1, 2 * W)
    y = mai_dao(k, 0, 0, 3.25, 2.35, 2.35, 1.35, .62, y1 + 3.4, "#7f6a5c", "#b7b1a2", up=.45, cot=.3, hang=3, dao=.34, duoi="#a39d8e", hoi=None)
    with k.chat("voi"):
        hop(k, A, 0, y - .1, 0, 4.4, .6, 2.4, vat=.02)
        for q in (0, PI):
            with k.tai(ry=q), k.chi("gan"):
                for u in (-1.5, -.5, .5, 1.5):
                    op(k, B, u, y + .22, 1.2, .8, .34, .04)
    y = mai_dao(k, 0, 0, 2.75, 1.75, 1.9, 0, .95, y + .45, "#7f6a5c", "#b7b1a2", up=.45, cot=.3, hang=4, dao=.32, duoi="#a39d8e")
    with k.chat("dat-nung"):
        for s in (1, -1):
            k.ong("#a39e90", [(s * 1.75, y - .15, 0), (s * 2.1, y + .02, 0), (s * 2.25, y + .35, 0), (s * 2.02, y + .55, 0), (s * 1.9, y + .38, 0)], [.13, .15, .11, .07, .02], 7)
    rong_chau(k, 0, y - .02, 0, .8, "#aaa596")
    # hai cổng nhỏ, tường nối
    for s in (1, -1):
        x = s * 7.6
        for ry in (0, PI):
            with k.tai(x, .15, 0, ry=ry):
                tuong_vom(k, (-1.3, .45), (1.3, .45), 3.3, [(1.3, 1.15, 0, 2.3, .55)], .3, 0, A, oc=1.1, n=8)
                ruot_vom(k, 0, 0, .05, 1.15, 2.3, .55, "go", c_go="#7a2c21")
                with k.chat("voi"):
                    vien_vom(k, B, 0, 0, .6, 1.15, 2.3, .55, .14, .06, 8, khoa=False)
                    op(k, B, 0, 2.85, .6, 1.5, .42, .05)
                han(k, "#57534a", 0, 2.85, .65, .26, 3, cach=1.7)
        with k.chat("voi"):
            for e in (1, -1):
                with k.tai(x, .15, 0, ry=e * V2):
                    op(k, A, 0, 1.65, 1.28, 1.2, 3.3, .05)
            phao(k, B, x, 3.45, 0, 2.6, 1.2, .16, .24)
            for e in (1, -1):
                lan_can_hoa(k, B, (x - 1.25, e * .45), (x + 1.25, e * .45), 3.69, .55, 1.2, .16, "#aaa595")
                tru_bieu(k, x + e * 1.55, 0, .55, .15, 5.1, A, B, 0)
            tuong_vom(k, (s * 5.1, 0), (s * 5.75, 0) if s > 0 else (-5.75, 0), 3.2, (), .4, .15, A) if s > 0 else tuong_vom(k, (-5.75, 0), (-5.1, 0), 3.2, (), .4, .15, A)
        a, b = sorted((s * 9.4, s * 12.4))
        tuong_vom(k, (a, 0), (b, 0), 2.1, (), .45, .15, "#8f5a45", "gach", 1.2)
        with k.chat("voi"):
            hop(k, B, (a + b) / 2, 2.25, 0, b - a, .16, .7, vat=.03), hop(k, D, (a + b) / 2, 2.41, 0, b - a, .14, .45, vat=.04)
    phong_hoa(k, .42)
    k.xong(ao=1.6, dam=.7)


# ===== Ô QUAN CHƯỞNG =====
def o_quan_chuong():
    """Ô Quan Chưởng (Đông Hà Môn, 1749): cổng vòm gạch vồ sâu 7 m, hai cửa phụ, lan can hoa, vọng lâu mái cong; rộng 18 m, cao 10,6 m."""
    k = mo("o-quan-chuong")
    G, V, V2_, D = "#79503f", "#b8b1a0", "#9f9887", "#7f796c"
    Z = 3.4
    with k.chat("gach-san"):
        hop(k, "#77695f", 0, 0, 0, 19, .1, 9.4)
    LO = [(2.05, 2.2, 0, 3.3, .7), (9.3, 3.0, 0, 4.0, .9), (16.55, 2.2, 0, 3.3, .7)]
    for ry in (0, PI):
        with k.tai(0, .1, 0, ry=ry):
            tuong_vom(k, (-9.3, Z), (9.3, Z), 4.55, LO, .6, 0, G, "gach", 1.1, 10, xa="that")
            with k.chat("voi"):
                for u, w, _, h, vm in LO:
                    x = u - 9.3
                    vien_vom(k, V, x, 0, Z + .3, w, h, vm, .34 if w > 2.5 else .22, .1, 10, khoa=False)
                for a, b in ((-9.38, -2.7), (2.7, 9.38)):
                    op(k, V, (a + b) / 2, 4.42, Z + .3, b - a, .22, .14)
                # khung giữa trát vữa đề chữ
                op(k, V, 0, 5.05, Z + .3, 5.2, 1.5, .12)
                for s in (1, -1):
                    op(k, V2_, s * 2.4, 2.9, Z + .3, .5, 5.8, .22)
                op(k, V2_, 0, 5.0, Z + .42, 2.9, .86, .06), op(k, "#8b8475", 0, 5.0, Z + .48, 2.6, .62, .02)
            han(k, "#3d3a33", 0, 5.0, Z + .5, .48, 3, cach=1.75)
            if ry == 0:
                with k.chat("da"):  # bia lệnh cấm sách nhiễu dân, gắn tường
                    op(k, "#6f6c62", -4.6, 1.85, Z + .3, 1.0, 1.5, .1), op(k, "#8c897d", -4.6, 1.85, Z + .4, .8, 1.25, .02)
                with k.chat("son"), k.chi("gan"):
                    for i in range(6):
                        for j in range(8):
                            op(k, "#55524a", -4.6 + (i - 2.5) * .12, 1.85 + (j - 3.5) * .14, Z + .42, .07, .09, .008)
    for s in (1, -1):
        with k.tai(0, .1, 0, ry=s * V2):
            tuong_vom(k, (-Z, 9), (Z, 9), 4.55, (), .6, 0, G, "gach", 1.2, trong=False)
            with k.chat("voi"):
                op(k, V, 0, 4.42, 9.3, 2 * Z + .6, .22, .14)
    for x, w, h, vm in ((-7.25, 2.2, 3.3, .7), (0, 3.0, 4.0, .9), (7.25, 2.2, 3.3, .7)):  # lòng cổng
        for s in (1, -1):
            a, b = ((x - w / 2 - .1, Z - .3), (x - w / 2 - .1, -Z + .3)) if s > 0 else ((x + w / 2 + .1, -Z + .3), (x + w / 2 + .1, Z - .3))
            tuong_vom(k, a, b, h - w / 2 * vm + .12, (), .2, .1, "#7c4c3c", "gach", 1.3, trong=False)
        P = [(x + a, .1 + b) for a, b in ((-w / 2 * math.cos(t), h - w / 2 * vm + w / 2 * vm * math.sin(t)) for t in np.linspace(0, PI, 11))]
        with k.chat("gach"):
            k.them([(a, b, z) for a, b in P for z in (Z, 0, -Z)], [[3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3] for i in range(10) for j in range(2)], "#7c4c3c")
    with k.chat("go-tron"):  # cánh cửa gỗ lim cổng giữa có bánh xe
        for s in (1, -1):
            k.hop("#5e3027", s * 1.42, 1.55, Z - 1.4, .1, 2.85, 1.5, vat=.01)
            with k.chi("gan"):
                for e in (-.5, -.25, 0, .25, .5):
                    k.hop("#3e1f19", s * 1.365, 1.55, Z - 1.4 + e, .012, 2.8, .02, vat=0)
            for v in (.5, 2.4):
                k.hop("#4a251d", s * 1.35, v, Z - 1.4, .06, .14, 1.45, vat=.01)
    y1 = 4.65
    with k.chat("gach-san"):
        hop(k, "#74675a", 0, y1 - .1, 0, 17.8, .12, 6.8)
    with k.chat("voi"):
        for ry in (0, PI):
            with k.tai(ry=ry):
                for a, b in ((-9.1, -2.6), (2.6, 9.1)):
                    lan_can_hoa(k, V, (a, Z + .2), (b, Z + .2), y1, .95, 1.65, .26, V2_)
        for s in (1, -1):
            lan_can_hoa(k, V, (s * 9.1, -Z), (s * 9.1, Z), y1, .95, 1.7, .26, V2_)
        # khối giữa nhô cao đỡ vọng lâu
        hop(k, V, 0, y1, 0, 5.2, 1.25, 2 * Z + .5, vat=.02)
        phao(k, V2_, 0, y1 + 1.25, 0, 5.2, 2 * Z + .5, .2, .24, 2)
        y2 = y1 + 1.49
        for s in (1, -1):
            lan_can_hoa(k, V, (-2.65, s * (Z + .3)), (2.65, s * (Z + .3)), y2, .7, 1.3, .2, V2_), lan_can_hoa(k, V, (s * 2.65, -Z - .3), (s * 2.65, Z + .3), y2, .7, 1.4, .2, V2_)
    # bậc lên vọng lâu hai bên
    for s in (1, -1):
        with k.tai(ry=s * V2):
            bac(k, "#8f8877", 0, y1, 4.4, 1.3, 1.49, 7, .25, "gach-san")
    U = 1.55
    for q in bon_mat(k, 0, y2):
        tuong_vom(k, (-U, U - .13), (U, U - .13), 2.45, [(U, 1.0, .3 if q % 2 else 0, 1.75 if q % 2 else 2.05, 1)], .26, 0, V, oc=1, n=8)
        with k.chat("voi"):
            vien_vom(k, V2_, 0, .3 if q % 2 else 0, U, 1.0, 1.75 if q % 2 else 2.05, 1, .12, .06, 8, khoa=False)
            for s in (1, -1):
                op(k, V2_, s * 1.42, 1.2, U, .28, 2.4, .08)
    with k.chat("voi"):
        phao(k, V2_, 0, y2 + 2.35, 0, 3.1, 3.1, .22, .26)
    y = mai_dao(k, 0, 0, 2.2, 2.2, 1.2, 1.2, .6, y2 + 2.58, "#7a665a", "#a9a292", up=.5, cot=.29, hang=3, dao=.28, duoi="#968f80")
    with k.chat("voi"):
        hop(k, V, 0, y - .1, 0, 2.3, .5, 2.3, vat=.02)
    y = mai_dao(k, 0, 0, 1.7, 1.5, 1.05, 0, .75, y + .36, "#7a665a", "#a9a292", up=.42, cot=.29, hang=3, dao=.26, duoi="#968f80")
    with k.chat("dat-nung"):
        for s in (1, -1):
            k.ong("#a19a8a", [(s * .95, y - .12, 0), (s * 1.25, y, 0), (s * 1.38, y + .28, 0), (s * 1.2, y + .42, 0)], [.11, .12, .08, .02], 7)
        k.tien("#a19a8a", [(y - .05, .16), (y + .12, .2), (y + .28, .12), (y + .42, .02)], 8)
    phong_hoa(k, .55, ("voi", "gach"))
    k.xong(ao=1.8, dam=.75)


for ten, f in {"nha-hat-lon-ha-noi": nha_hat_lon, "van-mieu-mon": van_mieu_mon, "o-quan-chuong": o_quan_chuong,
               "cau-the-huc": the_huc, "thap-tran-quoc": tran_quoc}.items():
    if can(ten):
        f()
xuat_bo("vn-mien-bac")
