"""Bộ đường phố: đèn tín hiệu, nhà chờ xe buýt, trạm biến áp treo, tủ điện, trụ cứu hoả, thùng thư, buồng điện thoại, cây ATM, gương cầu, cọc tiêu,
dải phân cách, ghế công viên, bảng quảng cáo, loa phường, nắp cống, rào công trường.

Chạy: python script-blender/do-vat-le-hoi/duong_pho.py [tên mẫu ...]
"""
from chung import *

DO, XANH, VANG_B, TRANG, DEN_B = "#b3201f", "#1c4d94", "#e2ae24", "#e9e9e4", "#17181a"
KEM_MA, KEM_TOI, BE_TONG, GANG, NHOM = "#a2a5a5", "#73787b", "#97948a", "#3b3c3e", "#b4b8b9"
NGANG = math.pi / 2  # k.tai(rx=NGANG): trục đứng của hình tiện quay ra +z


# ===== NÉT VẼ PHẲNG, CHỮ (cùng kiểu bien_bao.py) =====
def dan(k, P, z, c, chat="son"):
    """Dán một đa giác phẳng nhìn về +z (lõm cũng được)."""
    from mathutils.geometry import tessellate_polygon
    P = [tuple(map(float, p)) for p in P]
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) < 0:
        P = P[::-1]
    T = [list(t) for t in tessellate_polygon([[Vector((*p, 0)) for p in P]])]
    cheo = lambda a, b, d: (P[b][0] - P[a][0]) * (P[d][1] - P[a][1]) - (P[b][1] - P[a][1]) * (P[d][0] - P[a][0])
    with k.chat(chat):
        k.them([(*p, z) for p in P], [t if cheo(*t) > 0 else t[::-1] for t in T], c)


def o_dan(k, x0, x1, y0, y1, z, c, chat="son"):
    """Dán hình chữ nhật; c là một màu hoặc (màu dưới, màu trên)."""
    if isinstance(c, tuple):
        c = np.array([mau(c[0])] * 2 + [mau(c[1])] * 2)
    with k.chat(chat):
        k.them([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [[0, 1, 2, 3]], c)


def net(k, P, w, z, c, chat="son"):
    """Nét vẽ dày qua các điểm, đầu và khớp tròn. w: bề dày, một số hoặc danh sách theo điểm."""
    w = np.broadcast_to(np.asarray(w, float), (len(P),)) / 2
    P = [np.array(p, float) for p in P]
    for a, b, r, s in zip(P, P[1:], w, w[1:]):
        n = np.array([a[1] - b[1], b[0] - a[0]]) / np.linalg.norm(b - a)
        dan(k, [a - n * r, b - n * s, b + n * s, a + n * r], z, c, chat)
    for p, r in zip(P, w):
        dan(k, tron_phang(r, 10, *p), z, c, chat)


def chu_bien(k, s, x, y, z, cao, c, rong=None, dam=.022, o="goc", chat="son", muot=2):
    """Chữ nét đậm căn giữa tại (x, y), có cả trong bản nhẹ. cao: chiều cao chữ hoa."""
    cv = bpy.data.curves.new("chu", "FONT")
    cv.body, cv.resolution_u, cv.align_x, cv.offset = s, muot, "CENTER", dam
    ob = bpy.data.objects.new("chu", cv)
    me = ob.to_mesh()
    V = np.array([v.co for v in me.vertices]) * cao / .73
    F = [list(p.vertices) for p in me.polygons]
    ob.to_mesh_clear()
    bpy.data.objects.remove(ob)
    bpy.data.curves.remove(cv)
    ngang = min(1, rong / np.ptp(V[:, 0])) if rong else 1
    V = np.c_[(V[:, 0] - (V[:, 0].max() + V[:, 0].min()) / 2) * ngang + x, V[:, 1] - cao / 2 + y, V[:, 2] * 0 + z]
    F = [f if np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]])[2] > 0 else f[::-1] for f in F]
    with k.o(o), k.chat(chat):
        k.them(V, F, c)


def nguoi_di(k, x, y, s, z, c, chat="son"):
    """Người đi bộ bước sang trái, cao 1 đơn vị nhân s, gót ở y."""
    q = lambda *P: [(x + a * s, y + b * s) for a, b in P]
    dan(k, tron_phang(.085 * s, 16, *q((-.035, .915))[0]), z, c, chat)
    dan(k, q((-.1, .79), (.045, .8), (.1, .74), (.095, .46), (-.075, .46), (-.115, .72)), z, c, chat)
    net(k, q((.03, .47), (.12, .25), (.245, .06), (.2, .035)), np.array([.125, .1, .07, .05]) * s, z, c, chat)
    net(k, q((-.02, .47), (-.13, .27), (-.17, .04), (-.235, .03)), np.array([.125, .1, .07, .05]) * s, z, c, chat)
    net(k, q((-.075, .755), (-.2, .6), (-.285, .5)), np.array([.075, .06, .045]) * s, z, c, chat)
    net(k, q((.065, .745), (.17, .58), (.16, .43)), np.array([.075, .06, .045]) * s, z, c, chat)


def nguoi_dung(k, x, y, s, z, c, chat="son"):
    """Người đứng nghiêm nhìn thẳng, cao 1 đơn vị nhân s."""
    q = lambda *P: [(x + a * s, y + b * s) for a, b in P]
    dan(k, tron_phang(.088 * s, 16, *q((0, .91))[0]), z, c, chat)
    dan(k, q((-.13, .8), (.13, .8), (.115, .44), (-.115, .44)), z, c, chat)
    for t in (-1, 1):
        net(k, q((t * .14, .765), (t * .185, .58), (t * .18, .42)), np.array([.08, .065, .05]) * s, z, c, chat)
        net(k, q((t * .06, .46), (t * .058, .03)), np.array([.105, .085]) * s, z, c, chat)


BAY_DOAN = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg"}


def so_led(k, s, x, y, z, h, c, tat=None):
    """Dãy số đèn bảy đoạn căn giữa tại (x, y). tat: màu các đoạn không sáng."""
    w, t = h * .52, h * .13
    for i, q in enumerate(s):
        with k.tai(x + (i - (len(s) - 1) / 2) * w * 1.45, y):
            for d in "abcdefg" if tat else BAY_DOAN[q]:
                cx, cy, dung = {"a": (0, .5, 0), "g": (0, 0, 0), "d": (0, -.5, 0), "b": (.5, .25, 1), "c": (.5, -.25, 1), "e": (-.5, -.25, 1), "f": (-.5, .25, 1)}[d]
                L = (h / 2 if dung else w) / 2 - t * .12
                P = [(-L, 0), (-L + t / 2, -t / 2), (L - t / 2, -t / 2), (L, 0), (L - t / 2, t / 2), (-L + t / 2, t / 2)]
                with k.o("sang" if d in BAY_DOAN[q] else "goc"):
                    dan(k, [(cx * w + (-b if dung else a), cy * h + (a if dung else b)) for a, b in P], z, c if d in BAY_DOAN[q] else tat, "nhua")


def tia_set(k, x, y, s, z, c):
    """Hình tia sét cao s."""
    dan(k, [(x + a * s, y + b * s) for a, b in ((.1, .5), (-.2, -.06), (-.02, -.06), (-.12, -.5), (.22, .12), (.03, .12), (.24, .5))], z, c)


def bien_dien(k, s, z):
    """Tam giác vàng viền đen có tia sét, cạnh s, tâm ở gốc."""
    P = [(s * .577 * math.sin(a), s * .577 * math.cos(a)) for a in (0, -TAU / 3, TAU / 3)]
    dan(k, P, z, DEN_B)
    dan(k, [(a * .8, b * .8) for a, b in P], z + .001, VANG_B)
    tia_set(k, 0, .01 * s, s * .5, z + .002, DEN_B)


# ===== KẾT CẤU DÙNG LẠI =====
def cot_thep(k, cao, r0, r1, c=KEM_MA, bich=True, chat="kim-loai"):
    """Cột thép côn mạ kẽm, bích chân bắt bu lông trên bệ bê tông."""
    if bich:
        with k.chat("be-tong"):
            k.hop(BE_TONG, 0, .035, 0, r0 * 5, .07, r0 * 5, vat=.015)
        with k.chat(chat):
            k.hop(mau(c) * .85, 0, .08, 0, r0 * 3.7, .022, r0 * 3.7, vat=.003)
        with k.chat("kim-loai"), k.chi("gan"):
            for s in (-1, 1):
                for t in (-1, 1):
                    k.tru("#5c6063", s * r0 * 1.5, .105, t * r0 * 1.5, .013, .013, .035, 6)
            for i in range(4):
                with k.tai(ry=i * TAU / 4):
                    mieng(k, [(r0 * .9, .09), (r0 * 1.75, .09), (r0 * .9, .09 + r0 * 1.8)], -.004, .008, mau(c) * .85, "kim-loai")
    y0 = .085 if bich else 0
    with k.chat(chat):
        k.tien(c, [(y0 + (cao - y0) * t, r0 + (r1 - r0) * t) for t in (0, .33, .66, 1)] + [(cao + .02, r1 * .6)], 16)


def dai_om(k, y, r, c=KEM_TOI, cao=.05):
    """Đai thép ôm cột."""
    with k.chat("kim-loai"):
        tien_tho(k, c, [(y - cao / 2, r * .98), (y - cao / 2, r + .007), (y + cao / 2, r + .007), (y + cao / 2, r * .98)], 14)


def kinh(k, x, y, z, w, h, ry=0.0, rx=0.0, c="#b9cbcb"):
    """Tấm kính phẳng hai mặt, tâm ở (x, y, z)."""
    V = [(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)]
    with k.tai(x, y, z, ry=ry, rx=rx), k.chat("kinh-trong"):
        k.them(V, [[0, 1, 2, 3]], c).them(V, [[3, 2, 1, 0]], c)


def mat_den(k, x, y, r, c, sang, che=True):
    """Một mặt đèn tròn nhìn về +z: chao sẫm, thấu kính phồng, vành che nắng hở dưới. Mặt hộp ở z = 0."""
    with k.tai(x, y):
        with k.tai(rx=NGANG):
            with k.chat("nhua"):
                tien_tho(k, "#1b1d1f", [(0, r * 1.14), (.018, r * 1.12), (.018, r), (.004, r * .99)], 24)
            with k.o("sang" if sang else "goc"), k.chat("nhua" if sang else "men"):
                c = mau(c)
                tien_tho(k, [c * .75, c * .95, c * 1.1, c * 1.2], [(.006, r), (.02, r * .8), (.032, r * .45), (.036, 0)], 24)
        if che:
            goc = lambda u: (-.12 + 1.24 * u) * math.pi
            tam_cong(k, lambda u, v: (r * 1.1 * math.cos(goc(u)), r * 1.1 * math.sin(goc(u)), .012 + v * r * (.55 + .95 * max(0, math.sin(goc(u))))), 16, 1, "#1e2022", "nhua", .005)


def cum_den(k, r, sang=0, bang=True):
    """Cụm ba đèn đỏ vàng xanh dựng đứng, tâm ở gốc, lưng hộp ở z = 0. Trả về bề cao hộp."""
    b = r * 2.42
    with k.chat("nhua"):
        for i in range(3):
            k.hop("#26292b", 0, (1 - i) * b, r * .5, r * 2.5, b * .985, r, vat=.02)
    if bang:  # tấm nền đen viền trắng cho nổi đèn
        P = bo_goc(r * 4, b * 3 + r * 1.4, r * .4)
        mieng(k, P, r * .42, .008, "#1b1d1f", "son")
        dan(k, P, r * .42 + .010, TRANG)
        dan(k, bo_goc(r * 4 - .05, b * 3 + r * 1.4 - .05, r * .36), r * .42 + .012, "#1b1d1f")
    for i, (bat, tat) in enumerate((("#e2301f", "#5a1a16"), ("#eda81e", "#6a4c18"), ("#22b573", "#174a35"))):
        with k.tai(0, 0, r):
            mat_den(k, 0, (1 - i) * b, r, bat if i == sang else tat, i == sang)
    return b * 3


def su(k, x, y, z, h, r, n=4, c="#8f8a80", rx=0.0, rz=0.0):
    """Sứ cách điện nhiều tán, đáy ở (x, y, z)."""
    P = [(0, r * .45)]
    for i in range(n):
        a = h * (.08 + .8 * i / n)
        P += [(a, r * .45), (a + h * .02, r), (a + h * .1 / n * 4, r * .5)]
    with k.tai(x, y, z, rx=rx, rz=rz), k.chat("men"):
        tien_tho(k, c, P + [(h, r * .4), (h, 0)], 12)


# ===== ĐÈN TÍN HIỆU =====
@mau_vat("den-tin-hieu-can-dai", ao=.4)
def _(k):
    """Chân cột ở gốc, cần vươn sang trái 4,8 m; tủ điều khiển bên phải."""
    cot_thep(k, 6.25, .125, .085)
    with k.chat("kim-loai"):
        k.tien(KEM_TOI, [(6.24, .092), (6.27, .092), (6.3, .05)], 12)
        k.hop(mau(KEM_MA) * .82, 0, .75, .118, .13, .3, .02, vat=.004)  # cửa thăm dây
    y_can = lambda x: 5.72 + .52 * math.sin(min(1, -x / 4.8) * math.pi / 2)
    X = np.linspace(-.05, -4.85, 10)
    with k.chat("kim-loai"):
        k.ong(KEM_MA, [(x, y_can(x), 0) for x in X], np.linspace(.075, .042, 10), 10)
        k.ong(mau(KEM_MA) * .9, [(-.05, 5.05, 0), (-.5, y_can(-.5) - .27, 0), (-1.1, y_can(-1.1), 0)], .026, 8)
    for y in (5.05, 5.72):
        dai_om(k, y, .094, cao=.16)
    # cụm chính đèn 300 và đồng hồ đếm lùi trên cần
    with k.tai(-4.45, y_can(-4.45) + .02, .075):
        cum_den(k, .15)
    with k.tai(-3.62, y_can(-3.62) + .02, .075):
        with k.chat("nhua"):
            k.hop("#26292b", 0, 0, .05, .6, .6, .12, vat=.03)
        dan(k, bo_goc(.55, .55, .04), .112, "#0d0e10", "nhua")
        so_led(k, "25", 0, 0, .114, .36, "#e8301f", "#2a1311")
        with k.chat("nhua"):
            k.hop("#1e2022", 0, .31, .16, .6, .012, .14, vat=.003, rx=.12)
    with k.chat("kim-loai"):
        for x in (-4.45, -3.62):
            y = y_can(x)
            for d in (-.16, .18):
                k.hop(KEM_TOI, x, y + d, .055, .34, .04, .03, vat=.003)
            k.hop(KEM_TOI, x, y + .01, .058, .07, .42, .035, vat=.003)
            with k.chi("gan"):
                for t in (-.07, .07):
                    k.vanh(KEM_TOI, x + t, y, 0, .06, .008, rz=NGANG, canh=8)
    # cụm phụ đèn 200 ở thân
    with k.tai(0, 2.75, .17):
        h = cum_den(k, .1, bang=False)
    with k.chat("kim-loai"):
        for d in (-.2, .2):
            k.hop(KEM_TOI, 0, 2.75 + d, .14, .05, .035, .1, vat=.003)
    for d in (-.2, .2):
        dai_om(k, 2.75 + d, .111)
    with k.chat("cao-su"), k.chi("gan"):
        k.ong(DEN_B, [(.0, 2.75 + h / 2 - .01, .2), (.03, 2.75 + h / 2 + .1, .19), (.05, 2.75 + h / 2 + .12, .1)], .009, 5)
        k.ong(DEN_B, [(-4.45, y_can(-4.45) + .5, .1), (-4.3, y_can(-4.3) + .28, .06), (-4.05, y_can(-4.05) + .055, 0), (-3.7, y_can(-3.7) + .055, 0), (-3.62, y_can(-3.62) + .3, .06)], .009, 5)
    # tủ điều khiển
    with k.tai(.78, 0, -.02):
        vo_tu(k, .52, .92, .36, 1, .16)
        with k.tai(0, .78, .185):
            chu_bien(k, "TỦ ĐIỀU KHIỂN", 0, .1, .002, .034, XANH, .4)
            chu_bien(k, "ĐÈN TÍN HIỆU", 0, .03, .002, .034, XANH, .4)


def vo_tu(k, w, h, d, canh_=2, be=.12, c="#a3a89f"):
    """Vỏ tủ điện vỉa hè trên bệ bê tông: mái dốc, cánh cửa, khe thoáng, bản lề, tay khoá."""
    with k.chat("be-tong"):
        k.hop(BE_TONG, 0, be / 2, 0, w + .1, be, d + .1, vat=.015)
    with k.chat("son"):
        k.hop(mau(c) * .92, 0, be + h / 2, 0, w, h, d - .02, vat=.008)
        k.hop(c, 0, be + h + .022, .015, w + .07, .035, d + .09, vat=.008, rx=.05)
        k.hop(mau(c) * .5, 0, be + .03, .004, w + .012, .06, d - .004, vat=.004)
        cw = (w - .03) / canh_
        for i in range(canh_):
            x = (i - (canh_ - 1) / 2) * cw
            k.hop(c, x, be + h / 2 + .03, d / 2 - .004, cw - .012, h - .1, .018, vat=.004)
            with k.chi("gan"):
                for t in range(5):  # khe thoáng dập nổi
                    for v in (be + .15, be + h - .12) if h > 1 else (be + .15,):
                        k.hop(mau(c) * 1.02, x, v + t * .024 - .04, d / 2 + .007, cw * .55, .012, .012, vat=.002, rx=.5)
                        o_dan(k, x - cw * .27, x + cw * .27, v + t * .024 - .053, v + t * .024 - .046, d / 2 + .0062, "#2a2c2b")
        for s in (-1, 1):  # khe thoáng hai hông
            with k.tai(s * w / 2, be + h * .72, 0, ry=s * NGANG), k.chi("gan"):
                for t in range(6):
                    k.hop(c, 0, t * .026 - .06, .004, d * .55, .013, .012, vat=.002, rx=.5)
    with k.chat("kim-loai"):
        x = 0 if canh_ == 2 else w * .36
        k.hop("#4c5052", x + (.045 if canh_ == 2 else 0), be + h * .53, d / 2 + .012, .034, .15, .016, vat=.004)
        k.hop("#8d9192", x + (.045 if canh_ == 2 else 0), be + h * .55, d / 2 + .026, .016, .095, .016, vat=.004)
        with k.chi("gan"):
            for v in (.2, .5, .82):
                for s in ((-1, 1) if canh_ == 2 else (-1,)):
                    k.tru("#7d8284", s * (w / 2 - .012), be + h * v, d / 2 + .008, .008, .008, .07, 6)


@mau_vat("den-di-bo", ao=.3)
def _(k):
    cot_thep(k, 2.95, .057, .057, "#8f9599")
    with k.chat("kim-loai"):
        k.tien(KEM_TOI, [(2.95, .062), (2.975, .06), (2.995, .03)], 12)
    s, y0 = .3, 2.42
    with k.chat("nhua"):
        for i in (0, 1):
            k.hop("#26292b", 0, y0 + i * .315 + .02, .16, .33, .31, .15, vat=.02)
    for i, (c, ve, o) in enumerate((("#2fc27a", nguoi_di, "den"), ("#ea3a28", nguoi_dung, "sang"))):
        with k.tai(0, y0 + i * .315 + .02, .236):
            dan(k, bo_goc(.275, .262, .02), .001, "#0c0d0f", "nhua")
            with k.o(o):
                ve(k, .0, -.108, .222, .003, c, "nhua")
            r = .142
            with k.chat("nhua"):  # vành che vuông: nóc và hai má
                k.hop("#1e2022", 0, r - .004, .075, .3, .008, .15, vat=.002)
                for t in (-1, 1):
                    mieng_ngang(k, t * .146, [(-.08, 0), (r - .004, 0), (r - .004, .15), (.02, .1), (-.08, .03)], .007, "#1e2022")
    with k.chat("kim-loai"):
        for v in (y0 - .08, y0 + .42):
            k.hop(KEM_TOI, 0, v, .07, .05, .035, .06, vat=.003)
    for v in (y0 - .08, y0 + .42):
        dai_om(k, v, .057)
    # hộp nút bấm
    with k.tai(0, 1.12, .057):
        with k.chat("son"):
            k.hop(VANG_B, 0, 0, .035, .13, .25, .07, vat=.018)
        with k.tai(0, .06):
            dan(k, bo_goc(.105, .1, .01), .0715, XANH)
            nguoi_di(k, 0, -.04, .082, .0725, TRANG)
        with k.tai(0, -.055, .07, rx=NGANG):
            with k.chat("thep"):
                tien_tho(k, "#b9bcbc", [(0, .043), (.012, .041), (.014, .033), (.004, .032)], 20)
            with k.chat("nhua"):
                tien_tho(k, "#c12a20", [(.002, .032), (.016, .031), (.022, .024), (.024, 0)], 20)
    for v in (1.04, 1.2):
        dai_om(k, v, .057, cao=.025)
    with k.tai(0, 1.44, .06):
        mieng(k, bo_goc(.22, .26, .015), 0, .004, TRANG, "son")
        dan(k, bo_goc(.205, .245, .012), .005, XANH)
        for t, (s_, h) in enumerate((("BẤM NÚT", .034), ("CHỜ ĐÈN XANH", .024), ("RỒI SANG ĐƯỜNG", .021))):
            chu_bien(k, s_, 0, .07 - t * .06, .006, h, TRANG, .185)


def mieng_ngang(k, x, P, day, c, chat="nhua"):
    """Tấm mỏng trong mặt phẳng yz tại x: P = [(y, z)]."""
    with k.tai(x, 0, 0, ry=-NGANG):
        mieng(k, [(z, y) for y, z in P], -day / 2, day, c, chat)


# ===== NHÀ CHỜ, BUỒNG KÍNH =====
def xe_buyt(k, x, y, w, z, c, nen):
    """Hình xe buýt nhìn ngang, rộng w."""
    q = lambda P: [(x + a * w, y + b * w) for a, b in P]
    dan(k, q([(-.5, -.2), (.5, -.2), (.5, .12), (.45, .25), (-.47, .25), (-.5, .22)]), z, c)
    for i in range(4):
        a = -.44 + i * .205
        dan(k, q([(a, .02), (a + .17, .02), (a + .17, .17), (a, .17)]), z + .002, nen)
    dan(k, q([(.38, -.12), (.46, -.12), (.46, .1), (.42, .17), (.38, .17)]), z + .002, nen)
    for a in (-.28, .27):
        dan(k, tron_phang(.085 * w, 16, x + a * w, y - .2 * w), z + .002, nen)
        dan(k, tron_phang(.06 * w, 16, x + a * w, y - .2 * w), z + .004, c)


def tranh_pho_xanh(k, w, h, z):
    """Tranh cổ động: phố, cây xanh, mặt trời; tâm ở gốc."""
    o_dan(k, -w / 2, w / 2, -h / 2, h / 2, z, ("#e8dcb0", "#6fa9bd"))
    dan(k, tron_phang(w * .15, 24, w * .2, h * .12), z + .002, "#e9b54a")
    for i, (a, b, t) in enumerate(((-.5, .2, .1), (-.28, .16, .2), (-.1, .22, .04), (.14, .15, .16), (.31, .19, .07))):
        o_dan(k, w * a, w * (a + b), -h * .3, h * (t - .08), z + .004, ("#7f9fa4", "#5d858f") if i % 2 else ("#93afae", "#6f959b"))
    for x, y, r in ((-.33, -.2, .13), (-.1, -.23, .1), (.14, -.21, .12), (.36, -.2, .14)):
        o_dan(k, w * (x - .012), w * (x + .012), -h * .34, h * y, z + .006, "#6a4a30")
        dan(k, tron_phang(w * r, 14, w * x, h * y), z + .007, "#4d7c3c")
        dan(k, tron_phang(w * r * .62, 12, w * (x + .03), h * y + w * .03), z + .009, "#6f9c48")
    o_dan(k, -w / 2, w / 2, -h / 2, -h * .285, z + .008, "#2f6144")


@mau_vat("tram-xe-buyt", ao=.6)
def _(k):
    W, SON, DAM = 4.2, "#3f6d72", "#31474c"
    with k.chat("gach-via"):
        k.hop("#9c988c", 0, .06, 0, W + .3, .12, 1.75, vat=.02)
    X = (-W / 2 + .12, 0, W / 2 - .12)
    mai = lambda z: 2.42 + .3 * math.sin((z + .8) / 1.75 * 1.75)  # đường cong mái theo z
    with k.chat("son"):
        for x in X:
            k.hop(DAM, x, 1.27, -.55, .09, 2.32, .09, vat=.012)
            k.ong(DAM, [(x, mai(z) - .05, z) for z in np.linspace(-.76, .9, 8)], .032, 8)
            k.ong(DAM, [(x, 1.85, -.52), (x, 2.2, -.36), (x, mai(-.05) - .06, -.05)], .024, 8)
            k.hop(mau(DAM) * .85, x, .13, -.55, .2, .02, .2, vat=.004)
        for z in (-.55, .05, .6):
            k.hop(DAM, 0, mai(z) - .035, z, W + .1, .04, .05, vat=.005)
    tam_cong(k, lambda u, v: ((u - .5) * (W + .3), mai(.95 - v * 1.75), .95 - v * 1.75), 14, 12, lambda u, v: mau(SON) * (1.12 if round(u * 14) % 2 else .95), "son", .02)
    with k.chat("son"):
        for s in (-1, 1):
            k.ong(DAM, [(s * (W / 2 + .15), mai(z) - .01, z) for z in np.linspace(-.8, .95, 9)], .024, 6)
        k.hop(DAM, 0, mai(-.8) - .02, -.8, W + .32, .07, .05, vat=.01)
        k.hop("#2c5560", 0, mai(.95) - .02, .965, W + .32, .26, .06, vat=.012)
    with k.tai(0, mai(.95) - .02, .997):
        chu_bien(k, "TRẠM XE BUÝT", 0, 0, .001, .13, TRANG, o="den")
        for s in (-1, 1):
            xe_buyt(k, s * 1.05, 0, .3, .001, TRANG, "#2c5560")
    # lưng kính
    for i in (0, 1):
        x, w = (X[i] + X[i + 1]) / 2, X[i + 1] - X[i] - .1
        kinh(k, x, 1.27, -.55, w, 1.75)
        with k.chat("son"):
            for y in (.38, 2.16):
                k.hop(DAM, x, y, -.55, w, .045, .05, vat=.006)
        with k.chat("kim-loai"), k.chi("gan"):
            for s in (-1, 1):
                for y in (.75, 1.75):
                    k.hop(NHOM, x + s * w * .5, y, -.55, .06, .05, .035, vat=.004)
        for ry in (0, math.pi):  # dải mờ dán kính
            with k.tai(x, 1.62 if i else 1.0, -.55, ry=ry), k.chi("gan"):
                if i:
                    for t in range(12):
                        o_dan(k, -w * .46 + t * w * .077, -w * .46 + t * w * .077 + .07, -.03, .03, .004, "#d5dcda")
    # bảng lộ trình ở khoang trái
    with k.tai((X[0] + X[1]) / 2, 1.5, -.5):
        with k.chat("kim-loai"):
            k.hop(NHOM, 0, 0, 0, 1.3, 1.1, .05, vat=.01)
        with k.tai(0, 0, .026):
            o_dan(k, -.62, .62, -.52, .52, .001, "#e6e4da")
            o_dan(k, -.62, .62, .33, .52, .003, XANH)
            chu_bien(k, "TRẠM XE BUÝT", .1, .425, .005, .085, TRANG, .86)
            xe_buyt(k, -.49, .43, .17, .005, TRANG, XANH)
            for i, (so, ten, c) in enumerate((("01", "BẾN XE - CHỢ LỚN", "#a8372c"), ("08", "CÔNG VIÊN - BỆNH VIỆN", "#2f7a4c"), ("15", "NHÀ GA - ĐẠI HỌC", "#b87a22"))):
                y = .2 - i * .245
                dan(k, [(a - .51, b + y) for a, b in bo_goc(.15, .13, .02)], .003, c)
                chu_bien(k, so, -.51, y, .005, .07, TRANG)
                with k.chi("gan"):
                    chu_bien(k, ten, .1, y + .052, .003, .037, "#2a2d30", .98)
                    o_dan(k, -.38, .58, y - .047, y - .035, .003, c)
                    for t in range(8):
                        dan(k, tron_phang(.018, 10, -.38 + t * .137, y - .041), .005, c)
                        dan(k, tron_phang(.0095, 8, -.38 + t * .137, y - .041), .006, TRANG)
    # ghế inox đục lỗ
    with k.chat("thep"):
        for x0, x1 in ((-1.85, -.15), (.15, 1.6)):
            for t in range(4):
                k.ong("#b9bcbc", [(x0, .575 - .005 * (t == 0), -.36 + t * .1), (x1, .575 - .005 * (t == 0), -.36 + t * .1)], .024, 8)
            for x in (x0 + .25, x1 - .25):
                k.hop("#9ea2a3", x, .54, -.2, .05, .03, .4, vat=.004)
                k.ong("#9ea2a3", [(x, .53, -.2), (x, .12, -.2)], .028, 8)
                k.hop("#8d9192", x, .127, -.2, .15, .014, .15, vat=.003)
    # hộp đèn quảng cáo hai mặt đầu hồi phải
    with k.tai(W / 2 - .12, 1.24, .13):
        with k.chat("son"):
            k.hop(DAM, 0, 0, 0, .16, 2.0, 1.2, vat=.02)
            k.hop(mau(DAM) * .8, 0, -1.06, 0, .12, .14, 1.0, vat=.008)
        for ry in (NGANG, -NGANG):
            with k.tai(ry=ry), k.tai(0, 0, .081):
                with k.o("den"):
                    tranh_pho_xanh(k, 1.06, 1.84, .001)
                    chu_bien(k, "SỐNG XANH", 0, .73, .012, .125, TRANG, .9, o="den")
                    chu_bien(k, "ĐI XE BUÝT MỖI NGÀY", 0, .55, .012, .062, TRANG, .9, o="den")
                    chu_bien(k, "PHỐ PHƯỜNG SẠCH ĐẸP", 0, -.72, .012, .06, "#e8dcb0", .9, o="den")


# ===== ĐIỆN =====
@mau_vat("cot-dien-bien-ap", ao=.7)
def _(k):
    H, X = 10.0, 1.3
    r_ = lambda y: .175 - .075 * y / H
    with k.chat("be-tong"):
        for s in (-1, 1):
            k.tien("#a5a197", [(y, r_(y)) for y in np.linspace(0, H, 9)] + [(H + .01, .07)], 14, tam=(s * X, 0))
            k.hop(BE_TONG, s * X, .06, 0, .7, .12, .7, vat=.03)
    # xà thép: (cao, z, nửa dài)
    with k.chat("kim-loai"):
        for y, L in ((9.7, 1.75), (7.5, 1.65), (6.45, 1.65)):
            for t in (-1, 1):
                k.hop(KEM_TOI, 0, y, t * (r_(y) + .03), 2 * L, .075, .05, vat=.004)
        for t in (-1, 1):  # sàn đặt máy
            k.hop("#62676a", 0, 3.0, t * .25, 3.1, .14, .07, vat=.006)
            for s in (-1, 1):
                k.ong("#62676a", [(s * X, 2.45, t * .16), (s * .72, 2.95, t * .25)], .022, 6)
        for x in (-.62, -.2, .2, .62):
            k.hop("#6c7174", x, 3.085, 0, .07, .04, .72, vat=.004)
    for s in (-1, 1):
        with k.tai(s * X, 0, 0):
            for y in (9.7, 7.5, 6.45, 5.3, 3.0, 2.45):
                dai_om(k, y, r_(y), cao=.06)
    # máy biến áp dầu
    with k.tai(0, 3.1, 0):
        with k.chat("son"):
            MAY_, TOI_ = "#7f8a88", "#6d7876"
            k.hop(MAY_, 0, .5, 0, .86, .92, .46, vat=.03)
            k.hop(TOI_, 0, .97, 0, .98, .035, .58, vat=.006)
            for t in (-1, 1):
                for i in range(11):
                    k.hop(MAY_, -.4 + i * .08, .5, t * .29, .014, .72, .15, vat=.003)
                for i in range(5):
                    k.hop(MAY_, t * .5, .5, -.16 + i * .08, .15, .72, .014, vat=.003)
            with k.tai(-.36, 1.3, 0, rx=NGANG):  # bình dầu phụ
                k.tien(MAY_, [(-.33, .06), (-.31, .115), (.31, .115), (.33, .06)], 12)
            k.ong(TOI_, [(-.36, 1.2, .1), (-.36, .98, .1)], .03, 6)
            k.hop(TOI_, -.36, 1.09, -.2, .05, .22, .05, vat=.004)
        with k.tai(.12, 1.0, .1):
            for i in range(3):
                su(k, -.17 + i * .24, 0, -.14, .34, .055, 5, "#7a4a34")
        for i in range(4):
            su(k, -.12 + i * .15, .98, .2, .13, .035, 2, "#e0dcd0")
        with k.tai(0, .62, .366):
            mieng(k, bo_goc(.4, .27, .01), 0, .004, "#e6e4da", "son")
            chu_bien(k, "TRẠM BIẾN ÁP", 0, .07, .005, .042, XANH, .36)
            chu_bien(k, "400 kVA", 0, -.01, .005, .045, DO, .36)
            chu_bien(k, "22/0,4 kV", 0, -.085, .005, .036, "#2a2d30", .36)
    # sứ đỉnh, cầu chì rơi, chống sét, dây trung thế
    P3 = (-.6, 0, .6)
    for x in P3:
        su(k, x * 1.2, 9.74, .13, .26, .075, 3, "#7a4a34")
        su(k, x, 7.02, .2, .42, .06, 5, "#d8d3c6", rx=.25)
        su(k, x + .2, 6.05, .19, .36, .045, 6, "#7d7f80")
        with k.chat("kim-loai"):
            k.hop(KEM_TOI, x, 7.36, .2, .05, .3, .03, vat=.003).hop(KEM_TOI, x + .2, 6.42, .19, .04, .05, .06, vat=.003)
        with k.chat("nhua"):
            k.ong("#b08a4a", [(x + .02, 7.06, .36), (x + .02, 7.45, .4)], .018, 6)  # ống chì
    with k.chat("cao-su"):
        for i, x in enumerate(P3):
            k.ong("#4a4c4e", [(x * 1.2, 10.0, .13), (x * 1.13, 9.3, .34), (x * 1.02, 8.2, .42), (x + .02, 7.46, .4)], .011, 5)
            k.ong("#4a4c4e", [(x + .02, 7.05, .36), (x + .08, 6.75, .36), (x + .2, 6.42, .24), (x + .08, 5.9, .3), (x * .6 + .05, 5.2, .2), (-.05 + i * .24, 4.6, -.02), (-.05 + i * .24, 4.44, -.04)], .011, 5)
        day_vong(k, (-X, 9.98, 0), (X, 9.98, 0), .06, .008, "#4a4c4e", "cao-su")
        for i in range(4):  # cáp hạ thế xuống tủ
            k.ong(("#26272a", "#26272a", "#33302c", "#1f2023")[i], [(-.12 + i * .15, 4.2, .2), (-.1 + i * .16, 4.32, .36), (.34 + i * .07, 4.15, .5), (.56 + i * .03, 3.4, .5), (.5 - i * .03, 2.8, .4), (.32 - i * .05, 2.42, .16)], .019, 6)
    # tủ hạ thế treo dưới sàn
    with k.tai(.2, 1.9, .06):
        with k.chat("son"):
            k.hop("#9ea39a", 0, 0, 0, .8, 1.0, .36, vat=.012)
            k.hop("#a9ada3", 0, .52, .02, .88, .04, .46, vat=.008)
            for s in (-1, 1):
                k.hop("#a9ada3", s * .195, 0, .184, .375, .92, .014, vat=.004)
        with k.chat("kim-loai"):
            k.hop("#4c5052", .04, .02, .198, .03, .13, .018, vat=.004)
            for y in (-.42, .46):
                k.hop(KEM_TOI, -.2, y, -.16, 2.65, .06, .05, vat=.004)
        with k.tai(-.195, .22, .193):
            bien_dien(k, .24, .001)
        chu_bien(k, "CÓ ĐIỆN", -.195, .06, .193, .045, DO, .3)
    # biển nguy hiểm trên cột phải
    with k.tai(X, 2.15, r_(2.15) + .012):
        mieng(k, bo_goc(.5, .64, .02), 0, .006, TRANG, "son")
        dan(k, bo_goc(.47, .61, .015), .008, DO)
        dan(k, bo_goc(.44, .58, .01), .0095, TRANG)
        tia_set(k, 0, .13, .27, .011, DO)
        for t, s in enumerate(("NGUY HIỂM", "CHẾT NGƯỜI")):
            chu_bien(k, s, 0, -.09 - t * .115, .011, .068, DO, .4)
    # hộp công tơ trên cột trái
    with k.tai(-X, 0, .0):
        with k.chat("kim-loai"):
            for y in (1.95, 2.75):
                k.hop(KEM_TOI, 0, y, r_(2) + .01, .8, .045, .03, vat=.003)
        for i in range(2):
            for j in range(3):
                with k.tai(-.2 + i * .4, 1.86 + j * .42, .285):
                    with k.chat("nhua"):
                        k.hop("#c2c1b4" if (i + j) % 3 else "#a9aaa0", 0, 0, 0, .35, .385, .2, vat=.018)
                    for s in (-1, 1):
                        dan(k, [(a + s * .08, b + .07) for a, b in bo_goc(.12, .14, .012)], .101, "#26333a", "kinh")
                        with k.chi("gan"):
                            dan(k, tron_phang(.045, 14, s * .08, .07), .1022, "#d5d6cf")
                            o_dan(k, s * .08 - .03, s * .08 + .03, .075, .09, .1032, DEN_B)
                    with k.chi("gan"):
                        chu_bien(k, f"{j * 2 + i + 1:02d}", 0, -.09, .1015, .05, "#5a2a22")
                with k.chat("cao-su"):
                    x = -.2 + i * .4
                    k.ong("#26272a", [(x + .1, 1.7 + j * .42, .24), (x + .13, 1.62 + j * .42, .3), (x + (.2 if i else -.22), 1.75 + j * .42, .33), (x + (.2 if i else -.2), 2.6 + j * .1, .24), (.06 * i, 3.3 + j * .1, .16), (.0, 5.2, .15)], .009, 4)
    # mớ cáp hạ thế, cáp viễn thông giữa hai cột và búi cáp cuộn
    with k.chat("kim-loai"):
        for s in (-1, 1):
            for y in (5.3, 4.75):
                k.hop(KEM_TOI, s * X, y, .16, .3, .06, .06, vat=.004)
    MAU_CAP = ("#1c1d1f", "#232427", "#2b2a28", "#1c1d1f", "#33363a")
    for i in range(20):
        y = 5.45 - .045 * i + rng.uniform(-.03, .03)
        z = .17 + rng.uniform(-.02, .07)
        day_vong(k, (-X + rng.uniform(-.1, .1), y, z), (X + rng.uniform(-.1, .1), y + rng.uniform(-.08, .08), z), rng.uniform(.05, .38), rng.choice((.007, .01, .014)), MAU_CAP[i % 5], "cao-su", 9)
    for s, n, y0 in ((-1, 3, 5.0), (1, 5, 4.9)):
        with k.chat("cao-su"):
            for i in range(n):  # cuộn cáp dư treo ở cột
                R, q = rng.uniform(.2, .32), rng.uniform(-.25, .25)
                k.vanh(MAU_CAP[i % 5], s * X + rng.uniform(-.1, .1), y0 - R * .8 - rng.uniform(0, .2), .22 + .025 * i, R, .011, rx=NGANG + q * .4, rz=q, canh=14, ngang=4)
            for i in range(4):  # dây chạy dọc thân cột
                a = rng.uniform(-.9, .9)
                k.ong(MAU_CAP[i], [(s * X + math.sin(a + .15 * math.sin(y * 2 + i)) * (r_(y) + .012), y, math.cos(a + .15 * math.sin(y * 2 + i)) * (r_(y) + .012)) for y in np.linspace(5.0, .12 if s > 0 and i < 2 else 3.4, 7)], .01, 4)
            for i in range(5):  # đầu dây thừa thõng
                x, L = s * X + rng.uniform(-.2, .2), rng.uniform(.4, 1.0)
                k.ong(MAU_CAP[i], [(x, 4.9, .2), (x + rng.uniform(-.1, .1), 4.9 - L * .5, .27), (x + rng.uniform(-.15, .15), 4.9 - L, .24)], .006, 4)
        with k.chat("nhua"):  # măng xông, hộp chia cáp
            k.hop("#2a2c2e", s * (X - .12), 4.35, .26, .16, .3, .1, vat=.02)
    with k.chat("nhua"):
        k.ong("#232427", [(-.5, 5.02, .2), (-.45, 5.0, .2), (-.1, 4.97, .2), (-.05, 4.97, .2)], [.02, .055, .055, .02], 8)


@mau_vat("tu-dien-pho", ao=.35)
def _(k):
    W, H, D, be = 1.1, 1.3, .42, .14
    vo_tu(k, W, H, D, 2, be)
    z = D / 2 + .0062
    with k.tai(-.27, be + .87, z):
        bien_dien(k, .27, 0)
    with k.tai(.27, be + .87, z):
        dan(k, bo_goc(.4, .25, .012), 0, TRANG)
        dan(k, bo_goc(.38, .23, .008), .001, DO)
        for t, s in enumerate(("CẤM LẠI GẦN", "CÓ ĐIỆN", "NGUY HIỂM")):
            chu_bien(k, s, 0, .068 - t * .068, .002, .04 if t else .034, TRANG, .33)
    with k.tai(-.27, be + .67, z):
        chu_bien(k, "TỦ SỐ 07", 0, 0, 0, .042, "#2a2d30", .34)
    with k.chi("gan"):  # giấy rao vặt và vết sơn phun ở hông
        for x, y, r, w, h, c, s in ((-.33, .47, .08, .2, .12, "#d9d2b8", "SỬA ĐIỆN NƯỚC"), (-.14, .44, -.1, .17, .11, "#c9d3cf", "CHO THUÊ NHÀ"), (.35, .46, -.05, .22, .13, "#d8c67a", "TUYỂN THỢ PHỤ")):
            with k.tai(x, be + y, z, rz=r):
                o_dan(k, -w / 2, w / 2, -h / 2, h / 2, 0, c)
                chu_bien(k, s, 0, .015, .001, .024, "#8a241c", w * .85)
                o_dan(k, -w * .35, w * .35, -h * .28, -h * .2, .001, "#5b5e60")
        with k.tai(W / 2 + .001, be + .45, 0, ry=NGANG):
            chu_bien(k, "KHOAN CẮT", 0, .05, 0, .055, "#8a2f28", .32)
            chu_bien(k, "BÊ TÔNG", 0, -.05, 0, .055, "#8a2f28", .3)
    with k.chat("nhua"):  # ống luồn cáp
        for i in range(3):
            k.ong("#b06a34", [(-.2 + i * .11, .0, -D / 2 - .1), (-.2 + i * .11, .2, -D / 2 - .09), (-.2 + i * .11, .29, -D / 2 + .02)], .035, 8)


# ===== VẬT NHỎ VỈA HÈ =====
@mau_vat("tru-cuu-hoa", ao=.25)
def _(k):
    C, C2 = "#ab2a20", "#8c2119"
    with k.chat("be-tong"):
        k.hop(BE_TONG, 0, .02, 0, .56, .04, .56, vat=.01)
    with k.chat("son"):
        P = [(.04, .19), (.07, .19), (.075, .115), (.12, .105), (.17, .105), (.172, .165), (.205, .165), (.207, .105), (.25, .1), (.56, .1), (.58, .112), (.62, .115), (.64, .135), (.665, .135), (.67, .12),
             (.71, .112), (.75, .09), (.78, .055), (.785, .035), (.8, .033)]
        k.tien(C, P, 20)
        k.tru(C2, 0, .825, 0, .024, .03, .055, 5)
        for i in range(8):  # gân nổi thân trụ
            a = (i + .5) * TAU / 8
            k.hop(C, math.sin(a) * .1, .4, math.cos(a) * .1, .014, .28, .014, ry=a, vat=.004)
        with k.tai(0, .47, 0, rx=NGANG):  # họng lớn phía trước
            tien_tho(k, C, [(.07, .1), (.12, .088), (.15, .086), (.15, .105), (.175, .105), (.175, .09)], 24)
        for s in (-1, 1):  # hai họng nhỏ hai bên
            with k.tai(0, .51, 0, rz=-s * NGANG):
                tien_tho(k, C, [(.07, .07), (.12, .056), (.145, .055), (.145, .07), (.165, .07), (.165, .055)], 20)
    with k.chat("kim-loai"):
        NAP = "#9b9d98"
        with k.tai(0, .47, 0, rx=NGANG):
            tien_tho(k, NAP, [(.172, .097), (.215, .095), (.225, .085), (.228, .03), (.228, .02), (.25, .018), (.252, 0)], 24)
            for i in range(6):
                a = i * TAU / 6
                k.hop(NAP, math.sin(a) * .098, .195, math.cos(a) * .098, .02, .035, .012, ry=a, vat=.003)
        for s in (-1, 1):
            with k.tai(0, .51, 0, rz=-s * NGANG):
                tien_tho(k, NAP, [(.163, .062), (.198, .06), (.206, .052), (.208, .02), (.228, .018), (.23, 0)], 20)
                for i in range(4):
                    a = i * TAU / 4
                    k.hop(NAP, math.sin(a) * .063, .182, math.cos(a) * .063, .016, .028, .01, ry=a, vat=.002)
        with k.chi("gan"):
            for y in (.076, .208, .668):  # bu lông mặt bích
                R = {.076: .165, .208: .143, .668: .127}[y]
                for i in range(8):
                    a = i * TAU / 8 + .2
                    k.tru("#6d6f6d", math.sin(a) * R, y + .006, math.cos(a) * R, .011, .011, .016, 6)
            for s in (-1, 1):  # xích giữ nắp
                M = [np.array([s * (.19 - .09 * t), .45 - .1 * math.sin(t * math.pi) - .03 * t, .02 + .085 * t]) for t in np.linspace(0, 1, 11)]
                for i, (a, b) in enumerate(zip(M, M[1:])):
                    d = b - a
                    with k.tai(*((a + b) / 2), ry=math.atan2(d[0], d[2]), rx=-math.asin(d[1] / np.linalg.norm(d))):
                        k.vanh("#7d7f7e", 0, 0, 0, .0095, .0026, rz=NGANG * (i % 2), canh=6, ngang=4)


@mau_vat("thung-thu", ao=.3)
def _(k):
    C, C2, w, h, d = "#d9a520", "#b8871a", .46, .66, .34
    with k.chat("be-tong"):
        k.hop(BE_TONG, 0, .03, 0, .42, .06, .36, vat=.012)
    with k.chat("son"):
        k.hop(C2, 0, .37, -.01, .17, .64, .13, vat=.012)
        k.hop(C2, 0, .07, -.01, .27, .022, .23, vat=.004)
        k.hop(C2, 0, .69, 0, .34, .035, .26, vat=.008)
        y0 = .7
        P = [(-w / 2, 0), (w / 2, 0)] + [(w / 2 * math.cos(a), h - .1 + .1 * math.sin(a)) for a in np.linspace(0, math.pi, 15)]
        with k.tai(0, y0, 0):
            mieng(k, P, -d / 2, d, C)
            for z in (-d / 2 - .006, d / 2 - .012):  # gờ viền trước, sau
                mieng(k, [(a * 1.035, (b - h / 2) * 1.02 + h / 2) for a, b in P], z, .018, C2)
        z = d / 2 + .0062
        with k.tai(0, y0, z):
            dan(k, [(a * .93, (b - h / 2) * .94 + h / 2) for a, b in P], .001, C)
            # miệng bỏ thư có nắp hắt nước
            with k.chat("son"):
                k.hop(C2, 0, .515, .012, .33, .07, .026, vat=.006)
                k.hop(C, 0, .547, .032, .35, .014, .06, vat=.004, rx=.3)
            o_dan(k, -.14, .14, .497, .521, .0262, DEN_B)
            chu_bien(k, "THÙNG THƯ", 0, .425, .003, .055, "#8a241c", .36)
            # cánh cửa lấy thư
            with k.chat("son"):
                k.hop(C, 0, .205, .003, .36, .31, .012, vat=.004)
            with k.tai(0, .265, .0095):
                o_dan(k, -.12, .12, -.06, .06, 0, "#e6e1cf")
                chu_bien(k, "GIỜ LẤY THƯ", 0, .037, .001, .018, "#8a241c", .2)
                with k.chi("gan"):
                    for i, s in enumerate(("SÁNG 8 GIỜ", "CHIỀU 16 GIỜ")):
                        chu_bien(k, s, 0, .003 - i * .03, .001, .015, "#2a2d30", .2)
            with k.tai(0, .11, .009):  # phong bì
                dan(k, [(-.06, -.036), (.06, -.036), (.06, .036), (-.06, .036)], .001, "#f0ead8")
                net(k, [(-.056, .032), (0, -.006), (.056, .032)], .005, .002, "#8a241c")
            with k.chat("thep"), k.tai(.145, .2, .008, rx=NGANG):
                tien_tho(k, "#a9acac", [(0, .014), (.008, .013), (.009, 0)], 12)


@mau_vat("guong-cau", ao=.3)
def _(k):
    """Gương cầu lồi đường kính 80 cm ở khúc cua, cột sơn khoanh cam trắng."""
    CAM, y, R = "#c8531f", 2.35, .4
    with k.chat("be-tong"):
        k.tien(BE_TONG, [(0, .17), (.04, .165), (.06, .13)], 18)
    with k.chat("son"):
        for i in range(9):
            tien_tho(k, (CAM, TRANG)[i % 2], [(.04 + i * .28, .038), (.04 + (i + 1) * .28, .038)], 16)
        tien_tho(k, CAM, [(2.56, .038), (2.575, .03), (2.58, 0)], 16)
    for dy in (-.13, .13):
        dai_om(k, y + dy, .038, cao=.04)
        with k.chat("kim-loai"):
            k.hop(KEM_TOI, 0, y + dy, .07, .05, .03, .1, vat=.004)
    with k.tai(0, y, .125, rx=.1):
        with k.tai(rx=NGANG), k.chat("nhua"):
            tien_tho(k, mau(CAM) * .8, [(-.03, 0), (-.03, .2), (.0, .37), (.012, R + .035), (.03, R + .04), (.045, R + .025), (.04, R)], 40)
        # mặt gương: phản chiếu trời, hàng cây, mặt đường cong
        n, m = 40, 12
        V, C = [], []
        for i in range(m + 1):
            q = i / m
            for j in range(n):
                a = j * TAU / n
                px, py = q * math.cos(a), q * math.sin(a)
                V.append((R * px, R * py, .04 + .085 * (1 - q * q)))
                troi = tron("#c9d6d8", "#7fa3b8", min(1, max(0, py)))
                dat = tron("#8d8f8c", "#6d706e", -py) if abs(px - .25 * py * py) < .16 + .75 * max(0, -py) else tron("#7f8a5c", "#5f6f42", -py)
                cay = mau("#5c6f4c") * (1 + .2 * math.sin(j * 5 + i * 3))
                C.append(troi if py > .16 + .06 * math.sin(px * 14) else cay if py > -.02 else dat)
        with k.chat("men"):
            k.them(V, [[i * n + (j + 1) % n, i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n] for i in range(m) for j in range(n)], np.array(C))
        # mái che trên vành
        goc = lambda u: math.pi * (.14 + .72 * u)
        tam_cong(k, lambda u, v: ((R + .035) * math.cos(goc(u)), (R + .035) * math.sin(goc(u)), .02 + v * (.05 + .13 * math.sin((goc(u) - .14 * math.pi) / .72))), 20, 2, CAM, "nhua", .006)


def non_giao_thong(k, x, z, h=.72, ry=0.0):
    """Nón nhựa cam có hai vòng phản quang trắng, đế cao su vuông."""
    r = lambda t: .135 * h / .72 * (1 - t) + .026 * t
    with k.tai(x, 0, z, ry=ry):
        with k.chat("cao-su"):
            k.hop("#2c2b2a", 0, .018, 0, .38 * h / .72, .036, .38 * h / .72, vat=.012)
        with k.chat("nhua"):
            T = [0, .02, .3, .3, .5, .5, .62, .62, .78, .78, 1]
            M = ["#c9501c"] * 3 + ["#e4e3dc"] * 2 + ["#c9501c"] * 2 + ["#e4e3dc"] * 2 + ["#c9501c"] * 2
            tien_tho(k, M, [(.036 + (h - .036) * t, r(t) + (.016 if t == 0 else .002 if c != "#c9501c" else 0)) for t, c in zip(T, M)], 22)
            tien_tho(k, "#7a3216", [(h, r(1)), (h, r(1) * .72), (h - .06, r(1) * .7), (h - .061, 0)], 22)


@mau_vat("coc-tieu", ao=.25)
def _(k):
    """Ba cọc tiêu bê tông nối xích nhựa, một cọc dẻo phản quang và hai nón cam."""
    X = (-1.1, 0, 1.1)
    for x in X:
        with k.tai(x, 0, -.2, rz=.012 * x):
            with k.chat("son"):
                a, h = .15, .72
                k.hop("#dddcd4", 0, h * .36, 0, a, h * .72, a, vat=.012)
                k.C[-1] = k.C[-1] * np.clip(.72 + k.V[-1][:, 1] * 2.2, .72, 1)[:, None]
                k.hop(DO, 0, h * .855, 0, a + .001, h * .28, a + .001, vat=.012)
                with k.tai(0, h - .004, 0, ry=math.pi / 4):
                    k.them([(math.sin(i * NGANG) * a * .62, 0, math.cos(i * NGANG) * a * .62) for i in range(4)] + [(0, .035, 0)], [[i, (i + 1) % 4, 4] for i in range(4)], DO)
            with k.chat("dat"):
                k.tien("#7d7462", [(0, .16), (.02, .13), (.035, .08)], 12)
            with k.chat("kim-loai"):
                k.vanh(KEM_TOI, 0, .62, .083, .016, .004, rz=NGANG, canh=10, ngang=4)
            with k.tai(0, .47, a / 2):
                o_dan(k, -.035, .035, -.05, .05, .001, "#d8b23a", "men")
    for x0, x1 in zip(X, X[1:]):  # xích nhựa đỏ trắng
        n = 26
        D = [np.array([x0 + (x1 - x0) * t, .62 - .16 * 4 * t * (1 - t), -.2 + .1]) for t in np.linspace(0, 1, n + 1)]
        with k.chat("nhua"):
            for i, (a, b) in enumerate(zip(D, D[1:])):
                with k.tai(*((a + b) / 2), rz=math.atan2(b[1] - a[1], b[0] - a[0])), k.tai(rx=NGANG * (i % 2)):
                    dai, q = np.linalg.norm(b - a) * .62, .011
                    P = [(dai * math.cos(t) * (1.0), 0, q * math.sin(t) * 1.25) for t in np.linspace(0, TAU, 9)]
                    k.ong(DO if i // 3 % 2 else TRANG, P, .0042, 4)
    non_giao_thong(k, -.55, .3, .72, .3)
    non_giao_thong(k, .52, .22, .72, -.2)
    with k.tai(1.0, 0, .32):  # cọc dẻo
        with k.chat("cao-su"):
            k.tien("#2c2b2a", [(0, .1), (.015, .1), (.035, .06), (.045, .045)], 20)
        with k.chat("nhua"):
            Y = (.04, .32, .32, .4, .4, .5, .5, .58, .58, .74)
            tien_tho(k, ["#c9501c" if i // 2 % 2 == 0 else "#e4e3dc" for i in range(10)] + ["#a8421a"] * 2, [(v, .036 + .001 * (i // 2 % 2)) for i, v in enumerate(Y)] + [(.752, .03), (.754, 0)], 20)


# ===== DẢI PHÂN CÁCH, GHẾ =====
@mau_vat("dai-phan-cach", ao=.4)
def _(k):
    """Một nhịp dài đúng 2,5 m theo x; thanh ngang chạm hai mép nên ghép liền nhau được."""
    L, SON_, TR = 2.5, "#2f5d86", "#d6d8d5"
    for x in (-.8, .8):
        with k.chat("be-tong"):
            P = [(-.27, 0), (.27, 0), (.27, .07), (.12, .24), (-.12, .24), (-.27, .07)]
            mieng_ngang(k, x, [(b, a) for a, b in P], .34, "#a29e93", "be-tong")
        with k.chat("son"):
            k.hop(SON_, x, .66, 0, .07, .9, .07, vat=.008)
            k.cau(SON_, x, 1.13, 0, .042)
    with k.chat("son"):
        for y, h in ((.33, .05), (.98, .05)):
            k.hop(TR, 0, y, 0, L, h, .045, vat=.001)
        for i in range(20):
            x = -L / 2 + (i + .5) * L / 20
            if min(abs(x - .8), abs(x + .8)) > .055:
                k.hop(TR, x, .655, 0, .022, .62, .022, vat=.003)
    for s in (0, math.pi):  # tấm phản quang đỏ trắng
        with k.tai(0, .655, 0, ry=s):
            with k.chat("son"):
                k.hop("#c9cbc8", 0, 0, .018, .62, .16, .008, vat=.002)
            for i in range(-3, 4):
                a = i * .1
                P = [(a - .055, -.07), (a - .005, -.07), (a + .055, .07), (a + .005, .07)]
                dan(k, [(min(.3, max(-.3, u)), v) for u, v in P], .0235, DO)
    # hai chậu hoa dài móc trên thanh
    for q, x in enumerate((-.36, .36)):
        for t in (-1, 1):
            with k.tai(x, .93, t * .115):
                with k.chat("nhua"):
                    for V, day_, c in ((.6, .13, "#8a4a34"), (.63, .03, "#9a5640")):
                        k.hop(c, 0, 0 if day_ > .1 else .065, 0, V, day_, .16 if day_ > .1 else .18, vat=.012)
                with k.chat("kim-loai"), k.chi("gan"):
                    for s in (-.2, .2):
                        k.hop(KEM_TOI, s, .03, -t * .095, .025, .12, .012, vat=.002)
                with k.chat("dat"):
                    k.hop("#5a4632", 0, .072, 0, .57, .015, .13, vat=.003)
                hoa_ = (("#a83a6a", "#d27a9c"), ("#7a3f8c", "#b48ac0"), ("#d8d2c8", "#efe9dc"), ("#b8402c", "#d87a4a"))[(q * 2 + (t > 0)) % 4]
                for i in range(30):
                    g = np.array([rng.uniform(-.26, .26), .075, rng.uniform(-.05, .05)])
                    h = np.array([rng.uniform(-.5, .5), rng.uniform(.5, 1.2), rng.uniform(-.5, 1.1) * t])
                    ct.la(k, g, h, rng.uniform(.1, .16), .042, "#476a2c", "#7d9a4c", cong_=.6, dot=2)
                for i in range(15):
                    p = np.array([-.25 + .5 * (i + .5) / 15 + rng.uniform(-.02, .02), rng.uniform(.12, .2), rng.uniform(-.06, .1) * t])
                    ct.bong(k, p, (rng.uniform(-.5, .5), .8, rng.uniform(.0, 1.1) * t), rng.uniform(.03, .038), 5, hoa_[0], hoa_[1], rong=1.15, ngua=.3)


def xoan(tam_, r0, r1, a0, a1, n=14):
    """Các điểm (z, y) của đường xoắn ốc, dùng cho hoa văn sắt uốn."""
    return [(tam_[0] + (r0 + (r1 - r0) * t) * math.cos(a0 + (a1 - a0) * t), tam_[1] + (r0 + (r1 - r0) * t) * math.sin(a0 + (a1 - a0) * t)) for t in np.linspace(0, 1, n)]


@mau_vat("ghe-cong-vien", ao=.4)
def _(k):
    W, G = 1.55, "#2c3431"
    # lưng ghế ngả: điểm (z, y) dưới lên
    lung = [(-.17, .43), (-.215, .56), (-.255, .7), (-.3, .85)]
    for x in (-W / 2 + .1, W / 2 - .1):
        g = lambda P, r, n=8: k.ong(G, [(x, y, z) for z, y in P], r, n, det=1.25)
        with k.chat("kim-loai"):
            g([(.3, .02), (.265, .08), (.235, .2), (.255, .33), (.25, .4), (.2, .425)], [.024, .018, .017, .02, .02, .016])  # chân trước
            g([(-.36, .02), (-.31, .08), (-.24, .22), (-.2, .36), (-.17, .43)] + lung[1:] + [(-.325, .9)], [.024, .018, .017, .02, .021, .018, .016, .014, .01])  # chân sau liền lưng
            g([(-.19, .4), (-.05, .385), (.1, .39), (.23, .41)], .019)  # đỡ mặt ngồi
            g([(-.255, .68), (-.12, .672), (.08, .672), (.2, .66)] + xoan((.2, .612), .048, .014, NGANG, NGANG - 1.55 * TAU, 16)[1:], [.015] * 4 + list(np.linspace(.015, .008, 15)))  # tay vịn cuộn
            g([(.25, .41), (.262, .5), (.232, .575)], .014)
            for P in (xoan((.02, .24), .115, .02, math.pi, math.pi - 1.6 * TAU, 22), xoan((-.115, .27), .07, .015, 0, 1.5 * TAU, 18), xoan((.06, .53), .1, .018, -NGANG, -NGANG + 1.6 * TAU, 20)):
                g(P, np.linspace(.012, .007, len(P)), 6)
            g([(-.26, .17), (-.12, .13), (.08, .125), (.238, .17)], .013)  # giằng chân
            for z in (.3, -.36):
                k.hop(G, x, .012, z, .075, .024, .1, vat=.008)
    with k.chat("kim-loai"):
        k.ong(G, [(-W / 2 + .1, .13, .0), (W / 2 - .1, .13, .0)], .012, 6)
    def nan_go(y, z, rx, i, h=.062):
        with k.chat("go", co=.8):
            k.hop(tron("#8a5530", "#a56f40", .5 + .5 * math.sin(i * 2.7)), 0, y, z, W, .026, h, rx=rx, vat=.006)
        with k.chat("thep"), k.chi("gan"):
            for s in (-1, 1):
                with k.tai(s * (W / 2 - .1), y, z, rx=rx):
                    k.cau("#8d9092", 0, .013, 0, .009, .004, muc=1)
    for i in range(6):  # mặt ngồi hơi võng
        z = .235 - i * .077
        nan_go(.424 + .35 * (z - .03) ** 2, z, -.7 * (z - .03), i)
    for i in range(5):  # tựa lưng
        t = .2 + i * .19
        j = min(2, int(t * 3))
        a, b, f = np.array(lung[j]), np.array(lung[j + 1]), t * 3 - j
        p, d = a + (b - a) * f, (b - a) / np.linalg.norm(b - a)
        nan_go(p[1] - d[0] * .032, p[0] + d[1] * .032, math.pi / 2 - math.atan2(-d[0], d[1]), i + 9, .06)


# ===== BẢNG QUẢNG CÁO =====
def dai_doi(k, f, day_, z, c1, c2, x0=-4.0, x1=4.0, n=40):
    """Dải đồi từ cao độ day_ lên đường f(x), màu c1 ở chân, c2 ở đỉnh."""
    X = np.linspace(x0, x1, n + 1)
    V = [(x, day_, z) for x in X] + [(x, max(day_ + .002, f(x)), z) for x in X]
    with k.chat("son"):
        k.them(V, [[i, i + 1, n + 2 + i, n + 1 + i] for i in range(n)], np.array([mau(c1)] * (n + 1) + [mau(c2)] * (n + 1)))


def tranh_que(k, W, H):
    """Phong cảnh cách điệu tâm ở gốc: trời sớm, núi xa, ruộng bậc thang, sông, cây đa, mái nhà."""
    e = .01
    for i in range(6):
        c = [tron("#efc98a", "#5f9cb8", (t / 6) ** .8) for t in (i, i + 1)]
        y = [-.6 + (H / 2 + .6) * t / 6 for t in (i, i + 1)]
        with k.chat("son"):
            X = np.r_[-W / 2, np.linspace(-W / 2 + .15, W / 2 - .15, 7), W / 2]  # chia nhỏ, kẻo bóng khe ở khung loang ra giữa trời
            k.them([(x, b, 0) for b in y for x in X], [[j, j + 1, j + 10, j + 9] for j in range(8)], np.array([c[0]] * 9 + [c[1]] * 9))
    dan(k, tron_phang(.62, 32, 1.75, .45), e * .5, "#f0d08c")
    dan(k, tron_phang(.46, 32, 1.75, .45), e, "#f2e2b4")
    for x, y, s in ((3.05, 1.5, .8), (2.3, 1.2, .6)):  # mây dải
        for a, b, w in ((0, 0, .8), (.25, .11, .5), (-.2, -.1, .55)):
            dan(k, [(x + (p + a) * s, y + (q + b) * s) for p, q in bo_goc(w * 1.4, .1, .05)], e * 1.3, "#eee3cf")
    dai_doi(k, lambda x: .28 + .5 * abs(math.sin(x * .9 + .6)) ** .8 + .13 * math.sin(x * 3.1), -.7, e * 1.6, "#a9bdb6", "#6f98a4")
    dai_doi(k, lambda x: -.05 + .5 * abs(math.sin(x * .7 + 2.1)) + .1 * math.sin(x * 2.3 + 1), -.9, e * 2.4, "#8fae8e", "#4a7d78")
    dai_doi(k, lambda x: -.45 + .28 * math.sin(x * .8 + 3.4) + .05 * math.sin(x * 3), -1.3, e * 3.2, "#7d9a4a", "#4d7a3e")
    for i in range(7):  # ruộng bậc thang
        g = lambda x, i=i: -.62 - i * .19 + (.3 - .02 * i) * math.sin(x * .62 + .5 + i * .13) + .05 * math.sin(x * 2.1 + i)
        dai_doi(k, lambda x: g(x) + .035, -H / 2, e * (4 + i * .9), "#8a7a34", "#5f7434")
        dai_doi(k, g, -H / 2, e * (4.45 + i * .9), ("#a9a03c", "#c9a83e")[i % 2], ("#d9bd54", "#b3b04a")[i % 2])
    z = e * 11
    S = [(2.0, -.72, .1), (1.3, -.95, .22), (1.9, -1.25, .42), (1.0, -1.6, .75), (1.3, -2.0, 1.2)]  # sông uốn
    X = noi_suy(np.array(S), 5)
    dan(k, [(a - w / 2, b) for a, b, w in X] + [(a + w / 2, b) for a, b, w in X[::-1]], z, "#e8dcae")
    dan(k, [(a - w * .42, b) for a, b, w in X] + [(a + w * .42, b) for a, b, w in X[::-1]], z + e * .5, "#6fa5b0")
    for x, y, s in ((-2.9, -.75, 1.0), (-2.2, -.95, .75)):  # nhà mái ngói
        o_dan(k, x - .3 * s, x + .3 * s, y, y + .24 * s, z, "#e4d6b4")
        o_dan(k, x - .06 * s, x + .06 * s, y, y + .18 * s, z + e * .5, "#5a3a28")
        dan(k, [(x - .42 * s, y + .22 * s), (x + .42 * s, y + .22 * s), (x + .28 * s, y + .48 * s), (x - .28 * s, y + .48 * s)], z + e * .5, "#a24a30")
    net(k, [(-3.55, -1.15), (-3.5, -.5), (-3.42, .1)], [.22, .14, .1], z, "#5a3c28")
    for a, b, r in ((-3.5, .35, .42), (-3.15, .12, .32), (-3.75, .05, .3), (-3.3, .6, .3)):
        dan(k, tron_phang(r, 18, min(a, r - 4 + .04 if a - r < -3.96 else a), b), z + e * .5, "#3f6b38")
        dan(k, tron_phang(r * .6, 14, max(a + .06, -3.96 + r * .6), b + .08), z + e, "#5d8a45")
    for x, y in ((2.75, .75), (3.05, .9), (3.2, .65)):  # cò bay
        net(k, [(x - .15, y + .05), (x - .05, y + .07), (x, y), (x + .05, y + .07), (x + .15, y + .05)], [.008, .03, .035, .03, .008], e * 3, "#f4efe2")
    chu_bien(k, "QUÊ HƯƠNG TƯƠI ĐẸP", -1.0, 1.52, e * 12, .4, "#f7f2e2", 4.7, o="den")
    chu_bien(k, "CÙNG NHAU GIỮ GÌN MÔI TRƯỜNG", -1.0, 1.08, e * 12, .17, "#f7f2e2", 3.9, o="den")


@mau_vat("bien-quang-cao", ao=1.0)
def _(k):
    """Bảng 8 x 4 m, mép dưới cao 4,5 m, hai chân cột thép giằng chữ X."""
    W, H, y0 = 8.0, 4.0, 4.5
    T, S = "#7f868a", "#646b70"
    with k.chat("be-tong"):
        for s in (-1, 1):
            k.hop(BE_TONG, s * 2.3, .15, -.35, 1.1, .3, 1.1, vat=.03)
    with k.chat("kim-loai"):
        for s in (-1, 1):
            k.hop(S, s * 2.3, .315, -.35, .62, .03, .62, vat=.005)
            k.tien(T, [(.33, .165), (2.5, .165), (5, .16), (y0 + H - .3, .15)], 16, tam=(s * 2.3, -.35))
            with k.chi("gan"):
                for a in range(8):
                    q = a * TAU / 8
                    k.tru("#4d5154", s * 2.3 + math.sin(q) * .25, .345, -.35 + math.cos(q) * .25, .02, .02, .05, 6)
        for (a, b), (c, d) in (((-1, .9), (1, 3.9)), ((1, .9), (-1, 3.9))):  # giằng chéo
            k.ong(S, [(a * 2.3, b, -.35), (c * 2.3, d, -.35)], .045, 8)
        for y in (.9, 3.95):
            k.ong(S, [(-2.3, y, -.35), (2.3, y, -.35)], .05, 8)
        for y in np.linspace(y0 + .25, y0 + H - .25, 4):  # xà ngang lưng bảng
            k.hop(S, 0, y, -.14, W - .1, .1, .09, vat=.006)
        for x in np.linspace(-W / 2 + .15, W / 2 - .15, 9):
            k.hop(S, x, y0 + H / 2, -.065, .06, H - .1, .05, vat=.005)
    with k.chat("ton"):
        k.hop("#a9adac", 0, y0 + H / 2, -.02, W, H, .03, vat=.004)
    with k.chat("son"):
        for s in (-1, 1):
            k.hop("#4f5a60", s * (W / 2 + .02), y0 + H / 2, .02, .09, H + .13, .16, vat=.01)
            k.hop("#4f5a60", 0, y0 + H / 2 + s * (H / 2 + .02), .02, W + .13, .09, .16, vat=.01)
    with k.tai(0, y0 + H / 2, 0):
        tranh_que(k, W, H)
    # sàn thao tác trước bảng, thang leo
    with k.chat("kim-loai"):
        for z in (.2, .72):
            k.hop(S, 0, y0 - .16, z, W, .07, .045, vat=.004)
        for i in range(33):
            k.hop(T, -W / 2 + .12 + i * (W - .24) / 32, y0 - .125, .46, .05, .012, .52, vat=.002)
        for x in np.linspace(-W / 2 + .3, W / 2 - .3, 5):
            k.hop(S, x, y0 - .2, .22, .05, .05, 1.1, vat=.004)
        with k.tai(2.3, 0, -.58):  # thang sau cột phải
            for s in (-1, 1):
                k.hop(S, s * .2, (y0 + 1.0) / 2 + .5, 0, .035, y0 + 1.0, .035, vat=.003)
            for i in range(17):
                k.ong(S, [(-.2, .7 + i * .31, 0), (.2, .7 + i * .31, 0)], .012, 5)
            for y in (1.0, 3.0, 5.2):
                k.hop(S, 0, y, .05, .42, .04, .12, vat=.003)
    # đèn pha hắt lên từ dưới
    for x in np.linspace(-3.2, 3.2, 5):
        with k.chat("kim-loai"):
            k.ong(S, [(x, y0 - .15, .7), (x, y0 - .1, 1.1), (x, y0 - .02, 1.3)], .022, 6)
        with k.tai(x, y0 + .06, 1.32, rx=-.75):
            with k.chat("son"):
                k.hop("#2f3437", 0, 0, .05, .34, .24, .1, vat=.02)
            with k.tai(ry=math.pi):
                with k.o("sang"):
                    dan(k, bo_goc(.29, .19, .015), .003, "#f2e6c2", "nhua")


# ===== LOA PHƯỜNG, NẮP CỐNG, RÀO CÔNG TRƯỜNG =====
def loa_nen(k, s=1.0):
    """Loa nén vành khăn miệng nhìn ra +z, tâm miệng ở gốc, dài chừng 45 cm."""
    C = "#b7bab4"
    with k.tai(rx=NGANG, s=s):
        with k.chat("son"):
            tien_tho(k, C, [(-.4, 0), (-.4, .075), (-.385, .085), (-.3, .085), (-.295, .06), (-.27, .055), (-.23, .062), (-.16, .09), (-.08, .145), (-.02, .215), (0, .25), (.008, .252)], 28)
            tien_tho(k, [C, C] + [mau(C) * q for q in (.85, .7, .5, .3)], [(.008, .252), (.012, .244), (-.02, .2), (-.08, .13), (-.15, .08), (-.17, .0)], 28)
            tien_tho(k, mau(C) * .8, [(-.17, .05), (-.1, .062), (-.07, .06), (-.045, .035), (-.04, 0)], 20)
        with k.chat("kim-loai"):
            tien_tho(k, "#5c6063", [(-.41, 0), (-.41, .05), (-.4, .05)], 14)
    with k.tai(s=s), k.chat("kim-loai"):  # quai chữ U
        k.ong(KEM_TOI, [(-.1, 0, -.27), (-.1, -.05, -.27), (-.1, -.12, -.27), (.1, -.12, -.27), (.1, -.05, -.27), (.1, 0, -.27)], .011, 6, det=.6)
        for t in (-1, 1):
            k.hop(KEM_TOI, t * .08, 0, -.27, .05, .03, .03, vat=.004)


@mau_vat("loa-phuong", ao=.35)
def _(k):
    H = 5.4
    cot_thep(k, H, .062, .045, "#9ca09f")
    with k.chat("kim-loai"):
        k.hop(KEM_TOI, 0, 5.06, 0, .9, .05, .05, vat=.005)
        for s in (-1, 1):
            k.ong(KEM_TOI, [(s * .05, 4.8, 0), (s * .34, 5.04, 0)], .012, 6)
    dai_om(k, 5.06, .047, cao=.08)
    dai_om(k, 4.8, .048)
    for s, a, b in ((-1, -.75, .1), (1, .6, .06)):
        with k.tai(s * .38, 5.215, 0, ry=a), k.tai(0, 0, .27, rx=b):
            loa_nen(k)
    # hộp thu, tăng âm có ăng ten
    with k.tai(0, 2.6, .13):
        with k.chat("son"):
            k.hop("#a7aca4", 0, 0, 0, .36, .5, .2, vat=.012)
            k.hop("#b1b6ae", 0, .262, .012, .41, .024, .26, vat=.006)
            k.hop("#b1b6ae", 0, -.01, .1, .33, .45, .012, vat=.004)
        with k.tai(0, 0, .1065):
            chu_bien(k, "TRUYỀN THANH", 0, .13, .001, .034, XANH, .28)
            chu_bien(k, "PHƯỜNG 5", 0, .07, .001, .036, DO, .28)
            with k.chi("gan"):
                for t in range(6):
                    o_dan(k, -.09, .09, -.13 - t * .014, -.124 - t * .014, .001, "#3a3d3c")
        with k.chat("kim-loai"):
            k.hop("#4c5052", .13, -.02, .112, .022, .07, .014, vat=.003)
            k.ong("#7d8284", [(-.14, .27, -.03), (-.14, .72, -.03)], .005, 5)
    for y in (2.42, 2.78):
        dai_om(k, y, .057)
    with k.chat("cao-su"):
        T = np.linspace(2.9, 4.95, 8)
        for i, s in enumerate((-1, 1)):
            r = lambda y: .064 - .003 * y + .004
            k.ong(DEN_B, [(.06 * s, 2.35, .1), (.07 * s, 2.24, .08), (.075 * s, 2.35, .02), *[(math.sin(s * (.5 + .2 * math.sin(y * 3))) * r(y), y, math.cos(s * (.5 + .2 * math.sin(y * 3))) * r(y)) for y in T], (s * .12, 5.1, .06), (s * .26, 5.1, .0), (s * .38, 5.3, -.17), (s * .37, 5.24, -.12)], .007, 5)
        with k.chi("gan"):
            for y in np.linspace(3.0, 4.7, 6):
                k.vanh(DEN_B, 0, y, 0, .068 - .003 * y, .004, canh=8, ngang=4)
        for i in range(2):  # búi dây thừa
            k.vanh(DEN_B, .02 + .015 * i, 4.35, .085 + .012 * i, .11 + .012 * i, .006, rx=NGANG, rz=.1 * i, canh=12, ngang=4)


@mau_vat("nap-cong", ao=.12, dat=False)
def _(k):
    """Nắp hố ga tròn 70 cm và song chắn rác, cao 4 cm, đặt sát mặt đường."""
    G, G2 = "#4a4b4c", "#5e5f5e"
    with k.tai(-.5, 0, 0):
        with k.chat("be-tong"):
            tien_tho(k, "#8f8b80", [(0, .5), (.02, .5), (.026, .49), (.026, .41)], 40)
        with k.chat("kim-loai"):
            tien_tho(k, G, [(.02, .425), (.036, .42), (.036, .378), (.012, .376)], 40)
            tien_tho(k, mau(G) * .55, [(.012, .378), (.012, .366)], 40)
            tien_tho(k, G, [(.012, .368), (.03, .365), (.03, 0)], 40)
            with k.tai(rx=-NGANG):
                def o_vong(r0, r1, n, ho, lech=0.0):  # một vòng gờ nổi chia n mảnh
                    for i in range(n):
                        a, b = (i + lech) * TAU / n + ho / 2 / r1, (i + 1 + lech) * TAU / n - ho / 2 / r1
                        m = max(2, int((b - a) * 6) + 1)
                        mieng(k, tron_phang(r1, m + 1, a0=a, a1=b) + tron_phang(r0, m + 1, a0=a, a1=b)[::-1], .029, .008, G2, "kim-loai")
                o_vong(.325, .352, 24, .012)
                o_vong(.272, .31, 24, .014, .5)
                o_vong(.216, .256, 18, .014)
                mieng(k, tron_phang(.2, 28), .029, .006, G, "kim-loai")
                o_vong(.186, .2, 1, 0)
                chu_bien(k, "THOÁT", 0, .055, .0365, .062, "#8b8c88", .27, chat="kim-loai")
                chu_bien(k, "NƯỚC", 0, -.055, .0365, .062, "#8b8c88", .25, chat="kim-loai")
                for s in (-1, 1):  # lỗ móc nắp
                    dan(k, [(a + s * .291, b) for a, b in bo_goc(.03, .06, .012)], .0385, "#131313")
    with k.tai(.55, 0, 0):
        W, D = .96, .5
        with k.chat("be-tong"):
            for s in (-1, 1):
                k.hop("#8f8b80", 0, .013, s * (D / 2 + .035), W + .14, .026, .07, vat=.006)
                k.hop("#8f8b80", s * (W / 2 + .035), .013, 0, .07, .026, D, vat=.006)
        with k.chat("phang"):
            k.them([(-W / 2, .004, D / 2), (W / 2, .004, D / 2), (W / 2, .004, -D / 2), (-W / 2, .004, -D / 2)], [[0, 1, 2, 3]], "#0e0e0e")
        with k.chat("kim-loai"):
            for s in (-1, 1):
                k.hop(G, 0, .018, s * (D / 2 - .02), W, .036, .04, vat=.005)
                k.hop(G, s * (W / 2 - .02), .018, 0, .04, .036, D - .08, vat=.005)
            k.hop(G, 0, .018, 0, .035, .036, D - .08, vat=.005)
            for i in range(20):
                x = -W / 2 + .063 + i * (W - .126) / 19
                if abs(x) > .02:
                    k.hop(G2, x, .02, 0, .02, .03, D - .07, vat=.005)
            for s in (-1, 1):
                k.hop(G, s * W / 4, .014, 0, W / 2 - .06, .02, .022, vat=.003)
    with k.chat("la-xanh"), k.chi("gan"):  # vài lá khô mắc song
        for x, z, a in ((.3, .1, .4), (.72, -.13, 2.0), (.48, .16, 3.3), (-.3, .43, 1.2)):
            ct.la(k, (x, .042, z), (math.sin(a), .05, math.cos(a)), .075, .034, "#8a6430", "#b08a4a", cong_=.12, dot=3)


@mau_vat("rao-cong-truong", ao=.6)
def _(k):
    """Hai tấm rào tôn sóng khung sắt, dài 4 m, cao 2 m, biển công trường và hai đèn chớp vàng."""
    W, H, y0 = 4.0, 1.9, .12
    TON, KH = "#3f6f94", "#8a8f91"
    song = lambda x: .017 * float(np.clip(1.9 * math.sin(x / .19 * TAU), -1, 1))
    for q in (-1, 1):
        x0 = q * W / 4

        def f(u, v):
            x = (u - .5) * (W / 2 - .03)
            return x0 + x, y0 + v * H, song(x) + .02
        n = 84
        gi = lambda u, v: tron(TON, "#7a5a40", max(0, .62 - v * 5) * (.6 + .4 * math.sin(u * 40 + q))) * (1 + .05 * math.sin(u * 9 + v * 4))
        tam_cong(k, f, n, 6, gi, "son", .003)
        with k.chat("son"):
            for y in (y0 + .02, y0 + H / 2, y0 + H - .02):
                k.hop(KH, x0, y, -.03, W / 2 - .02, .045, .04, vat=.004)
            for s in (-1, 1):
                k.hop(KH, x0 + s * (W / 4 - .035), y0 + H / 2, -.03, .045, H, .045, vat=.004)
            k.ong(KH, [(x0 - W / 4 + .06, y0 + .06, -.035), (x0 + W / 4 - .06, y0 + H - .06, -.035)], .014, 6)
            k.hop("#d3a62c", x0, y0 + H + .012, .01, W / 2 - .01, .05, .09, vat=.006)
    with k.chat("son"):
        for x in (-W / 2 + .06, 0, W / 2 - .06):  # chân chống sau
            k.hop(KH, x, y0 / 2 + .02, -.33, .05, .045, .72, vat=.004)
            k.ong(KH, [(x, 1.35, -.045), (x, .1, -.64)], .02, 8)
    with k.chat("be-tong"):
        for x in (-W / 2 + .2, 0, W / 2 - .2):
            k.hop(BE_TONG, x, .06, .0, .38, .12, .24, vat=.012)
    with k.chat("vai", co=.4):  # bao cát chặn chân
        for x, a in ((-W / 2 + .16, .1), (.05, -.15), (W / 2 - .16, .05)):
            with k.tai(x, .175, -.55, ry=a):
                V, F = loft([(0, -.27, .08, .02, .02), (0, -.24, .13, .05, .05), (0, -.1, .165, .078, .065), (0, .1, .165, .078, .065), (0, .24, .13, .05, .05), (0, .27, .08, .02, .02)], 12, 2)
                V = V @ xoay(0, NGANG, 0).T
                k.them(V, F, mau("#a09a80") * loang(V, .1, .14)[:, None])
    # biển
    with k.tai(0, 1.3, .045):
        with k.chat("son"):
            k.hop("#c9cbc8", 0, 0, 0, 2.1, .95, .03, vat=.006)
        o_dan(k, -1.03, 1.03, -.455, .455, .016, VANG_B)
        o_dan(k, -1.03, 1.03, .17, .455, .018, DO)
        chu_bien(k, "CÔNG TRƯỜNG", 0, .305, .02, .165, TRANG, 1.75)
        chu_bien(k, "ĐANG THI CÔNG", 0, .01, .02, .17, DEN_B, 1.75)
        chu_bien(k, "KHÔNG NHIỆM VỤ MIỄN VÀO", 0, -.24, .02, .075, DO, 1.75)
        for i in range(-11, 12):  # vạch chéo đen ở chân biển
            a = i * .1
            if i % 2:
                dan(k, [(min(1.03, max(-1.03, u)), v) for u, v in ((a - .08, -.455), (a + .02, -.455), (a + .08, -.36), (a - .02, -.36))], .018, DEN_B)
    for s in (-1, 1):  # dải phản quang đỏ trắng hai bên biển
        with k.tai(s * 1.52, 1.0, .042):
            with k.chat("son"):
                k.hop("#d9dad6", 0, 0, 0, .8, .17, .012, vat=.003)
            for i in range(-2, 3):
                a = i * .16
                dan(k, [(a - .08, -.08), (a, -.08), (a + .08, .08), (a, .08)], .0075, DO)
    for x in (-W / 2 + .12, W / 2 - .12):  # đèn chớp
        with k.tai(x, y0 + H + .037, .01):
            with k.chat("nhua"):
                k.hop("#2c2e30", 0, .035, 0, .15, .07, .09, vat=.012)
                k.tien("#c98a1e", [(.07, .06), (.08, .068), (.09, .068)], 16)
            with k.o("sang"), k.chat("nhua"):
                tien_tho(k, ["#d98a14", "#f0a21c", "#f6b63a", "#f9cc66"], [(.09, .062), (.15, .06), (.185, .042), (.198, 0)], 20)
            with k.chat("cao-su"), k.chi("gan"):
                k.ong(DEN_B, [(0, .02, -.04), (0, -.05, -.07), (-x * .08, -.12, -.07)], .006, 5)


# ===== BUỒNG ĐIỆN THOẠI, CÂY ATM =====
@mau_vat("bot-dien-thoai", ao=.45)
def _(k):
    """Buồng điện thoại thẻ mặt trước để trống, ba mặt kính, cao 2,4 m."""
    W, C, TOI = .95, "#2f6a86", "#24505f"
    a = W / 2 - .03
    with k.chat("be-tong"):
        k.hop(BE_TONG, 0, .04, 0, W + .16, .08, W + .16, vat=.015)
    with k.chat("cao-su"):
        k.hop("#4a4c4b", 0, .083, 0, W - .08, .008, W - .08, vat=.002)
    with k.chat("kim-loai"):
        for s in (-1, 1):
            for t in (-1, 1):
                k.hop(NHOM, s * a, 1.1, t * a, .055, 2.04, .055, vat=.01)
    for i, ry in enumerate((0, NGANG, math.pi, -NGANG)):
        with k.tai(ry=ry):
            if i:
                kinh(k, 0, 1.3, a, W - .11, 1.32)
                with k.chat("son"):
                    k.hop(C, 0, .36, a, W - .11, .54, .03, vat=.006)
                with k.chat("kim-loai"):
                    k.hop(NHOM, 0, .645, a, W - .11, .035, .045, vat=.004)
                    k.hop(NHOM, 0, 1.96, a, W - .11, .035, .045, vat=.004)
                if i != 2:  # dải dán kính
                    with k.tai(0, 1.0, a):
                        for ry2 in (0, math.pi):
                            with k.tai(ry=ry2):
                                o_dan(k, -.42, .42, -.022, .022, .004, "#d5dcda")
            with k.chat("son"):
                k.hop(C, 0, 2.115, a - .012, W + .0, .27, .1, vat=.02)
            with k.o("den"):
                o_dan(k, -.42, .42, 2.03, 2.2, a + .0395, "#e6e4d8")
            chu_bien(k, "ĐIỆN THOẠI THẺ", 0, 2.115, a + .041, .075, "#1c4a78", .76, o="den")
    with k.chat("son"):
        k.hop(C, 0, 2.27, 0, W + .1, .06, W + .1, vat=.02)
        k.hop(TOI, 0, 2.32, 0, W - .1, .06, W - .1, vat=.025)
        k.hop("#c9ccc6", 0, 2.0, 0, W - .1, .03, W - .1, vat=.004)
    with k.o("sang"), k.chat("nhua"):
        k.hop("#f3ecd2", 0, 1.98, 0, .4, .02, .14, vat=.006)
    # tấm lưng, máy điện thoại, kệ danh bạ
    with k.tai(0, 1.36, -a + .035):
        with k.chat("son"):
            k.hop("#c9ccc6", 0, .0, 0, .62, 1.05, .03, vat=.006)
        with k.tai(0, .1, .015):
            with k.chat("nhua"):
                k.hop("#33688c", 0, 0, .05, .3, .42, .1, vat=.02)
                k.hop("#2a2d30", -.09, 0, .102, .085, .36, .016, vat=.006)
            with k.chat("thep"):
                k.hop("#b4b7b7", .052, -.015, .102, .165, .35, .008, vat=.003)
            dan(k, [(u + .052, v + .115) for u, v in bo_goc(.13, .05, .005)], .107, "#8a9c72", "kinh")
            with k.chat("nhua"):
                for i in range(12):
                    k.hop("#26282a", .012 + (i % 3) * .04, .05 - (i // 3) * .034, .108, .028, .023, .01, vat=.003)
                k.hop("#1b1c1e", .052, -.115, .108, .11, .022, .014, vat=.003)
                k.hop("#d8c06a", .052, -.115, .125, .075, .003, .045, vat=.001)  # thẻ cắm dở
                # ống nghe gác dọc
                k.ong("#1d1f21", [(-.09, .13, .125), (-.09, .13, .15), (-.09, .11, .165), (-.09, .0, .17), (-.09, -.11, .165), (-.09, -.13, .15), (-.09, -.13, .125)], [.03, .032, .024, .017, .024, .032, .03], 8)
            with k.chat("thep"):
                k.ong("#a5a8a8", [(-.09, -.15, .15), (-.1, -.26, .16), (-.06, -.36, .15), (.0, -.35, .11), (.02, -.2, .06)], .007, 6)
        with k.chat("son"):
            k.hop("#c9ccc6", 0, -.36, .14, .6, .02, .28, vat=.005)
            for s in (-1, 1):
                mieng_ngang(k, s * .28, [(-.37, .015), (-.37, .26), (-.5, .015)], .012, "#a9ada8", "son")
        with k.chat("vai"):
            k.hop("#c9a83a", .17, -.325, .15, .17, .04, .22, ry=-.1, vat=.004)
        with k.tai(0, .42, .016):
            dan(k, bo_goc(.5, .13, .008), .001, XANH)
            chu_bien(k, "GỌI KHẨN CẤP", 0, .03, .002, .028, TRANG, .44)
            chu_bien(k, "113 - 114 - 115", 0, -.025, .002, .034, "#e8c94a", .44)


@mau_vat("cay-atm", ao=.6)
def _(k):
    """Buồng kính đặt máy rút tiền, cửa kính trước, cục nóng điều hoà sau lưng."""
    W, D, H, C, TOI = 1.8, 1.7, 2.45, "#1f6a72", "#1a4c54"
    a, b = W / 2 - .035, D / 2 - .035
    with k.chat("gach-via"):
        k.hop("#9c988c", 0, .07, .06, W + .12, .14, D + .24, vat=.015)
    with k.chat("gach-san"):
        k.hop("#b5b2a8", 0, .143, 0, W - .1, .01, D - .1, vat=.002)
    with k.chat("kim-loai"):
        for s in (-1, 1):
            for t in (-1, 1):
                k.hop(NHOM, s * a, .14 + H / 2, t * b, .07, H, .07, vat=.008)
            for y in (.18, 2.2):
                k.hop(NHOM, s * a, y, 0, .055, .06, D - .14, vat=.005)
            k.hop(NHOM, s * a, 1.2, 0, .045, .04, D - .14, vat=.005)
        k.hop(NHOM, 0, 2.2, b, W - .14, .06, .055, vat=.005)
        k.hop(NHOM, -.14, 1.18, b, .05, 2.0, .05, vat=.005)
        k.hop(NHOM, -.5, .18, b, .66, .06, .055, vat=.005)
    for s in (-1, 1):
        kinh(k, s * a, 1.19, 0, D - .14, 1.98, ry=NGANG)
    kinh(k, -.5, 1.19, b, .68, 1.98)
    kinh(k, .38, 1.18, b + .012, .96, 1.94)  # cánh cửa
    with k.chat("thep"):
        k.ong("#b9bcbc", [(-.02, .85, b + .012), (-.02, .85, b + .07), (-.02, 1.5, b + .07), (-.02, 1.5, b + .012)], .015, 8)
        for y in (.2, 2.15):
            k.hop("#a5a8a8", .8, y, b + .012, .1, .05, .03, vat=.004)
    with k.tai(0, .95, b):  # băng mờ và chữ dán kính
        for x0, x1, z in ((-.83, -.17, .004), (-.09, .85, .016)):
            o_dan(k, x0, x1, .0, .1, z, "#d5dcda")
        chu_bien(k, "KÉO", .1, .42, .016, .055, DO)
        chu_bien(k, "MỞ CỬA 24/24", -.5, .05, .006, .05, C, .56)
    for s in (-1, 1):
        with k.tai(s * a, 1.0, 0, ry=s * NGANG):
            o_dan(k, -.77, .77, -.05, .05, .004, "#d5dcda")
            o_dan(k, -.77, .77, .07, .09, .004, C)
    # vách lưng và mái
    with k.chat("son"):
        k.hop("#c6cac6", 0, 1.3, -b, W - .1, 2.3, .05, vat=.005)
        k.hop("#d3d6d1", 0, 2.42, 0, W - .1, .04, D - .1, vat=.005)
        k.hop(C, 0, 2.5, .03, W + .1, .5, D + .16, vat=.04)
        k.hop(TOI, 0, 2.77, .03, W - .05, .05, D, vat=.02)
        k.hop("#d8d3c0", 0, 2.27, .03, W + .11, .035, D + .17, vat=.008)
    with k.tai(0, 2.51, .03):
        chu_bien(k, "ATM 24H", 0, .0, D / 2 + .082, .27, "#f2eee0", 1.5, dam=.03, o="den")
        for s in (-1, 1):
            with k.tai(ry=s * NGANG):
                chu_bien(k, "ATM 24H", 0, 0, W / 2 + .052, .25, "#f2eee0", 1.4, dam=.03, o="den")
    with k.o("sang"), k.chat("nhua"):
        k.hop("#f4f0dc", 0, 2.39, .1, .9, .025, .3, vat=.006)
    # máy rút tiền
    with k.tai(.0, .148, -b + .42):
        with k.chat("son"):
            k.hop("#8d959a", 0, .42, 0, .62, .84, .66, vat=.02)
            k.hop("#8d959a", 0, 1.16, -.08, .62, .66, .5, vat=.02)
            k.hop(C, 0, 1.54, -.0, .64, .2, .62, vat=.03)
            k.hop("#767e83", 0, .45, .332, .5, .66, .012, vat=.004)
        chu_bien(k, "RÚT TIỀN", 0, 1.54, .312, .075, "#f2eee0", .5, o="den")
        with k.chat("nhua"):
            k.hop("#2a2e31", 0, 1.2, .172, .54, .5, .02, vat=.008)
        with k.tai(-.04, 1.26, .184):  # màn hình
            with k.o("sang"):
                dan(k, bo_goc(.33, .26, .01), 0, "#2f6fa0", "nhua")
            chu_bien(k, "XIN CHÀO", 0, .06, .002, .035, TRANG, .28)
            chu_bien(k, "MỜI ĐƯA THẺ", 0, -.0, .002, .026, TRANG, .28)
            for s in (-1, 1):
                for i in range(3):
                    o_dan(k, s * .115 - .04, s * .115 + .04, -.055 - i * .028, -.037 - i * .028, .002, "#d5dcda")
            with k.chat("thep"), k.chi("gan"):
                for s in (-1, 1):
                    for i in range(4):
                        k.hop("#a5a8a8", s * .188, .07 - i * .05, .004, .024, .02, .012, vat=.003)
        with k.chat("nhua"):
            k.hop("#2f8f5a", .2, 1.3, .19, .06, .07, .03, vat=.008)
            k.hop("#101112", .2, 1.3, .206, .045, .006, .004, vat=.001)
            k.hop("#c9ccc6", .2, 1.14, .186, .07, .02, .02, vat=.004)
        # bàn phím nghiêng và khe nhả tiền
        with k.tai(0, .87, .25, rx=.25):
            with k.chat("son"):
                k.hop("#7d868b", 0, .0, 0, .6, .07, .28, vat=.012)
            with k.chat("thep"):
                k.hop("#b4b7b7", -.09, .037, .02, .26, .008, .17, vat=.003)
                for i in range(16):
                    k.hop(("#c23a2c", "#d8b23a", "#3a8a54", "#8d9192")[i // 4] if i % 4 == 3 else "#d5d7d5", -.17 + (i % 4) * .053, .044, -.035 + (i // 4) * .037, .04, .01, .026, vat=.003)
        with k.chat("nhua"):
            k.hop("#1d1f21", 0, .755, .345, .32, .055, .03, vat=.008)
            k.hop("#2f8f5a", 0, .79, .342, .34, .012, .02, vat=.003)
    with k.tai(.62, 0, -.45):  # thùng rác nhỏ đựng hoá đơn
        with k.chat("thep"):
            k.tien("#9ea2a3", [(.148, .11), (.5, .12), (.51, .115), (.512, .09)], 16)
    with k.chat("son"):  # camera góc trần
        k.cau("#26282a", -.7, 2.36, .5, .05, muc=1)
    # cục nóng điều hoà sau lưng
    with k.tai(.3, 1.75, -b - .2, ry=math.pi):
        with k.chat("son"):
            k.hop("#cfd1ca", 0, 0, 0, .76, .54, .27, vat=.02)
        with k.tai(-.1, 0, .137):
            dan(k, tron_phang(.21, 28), .0005, "#2a2c2d")
            with k.chat("kim-loai"), k.chi("gan"):
                for r in (.05, .1, .15, .205):
                    k.vanh("#a5a8a4", 0, 0, .008, r, .004, rx=NGANG, canh=16, ngang=4)
                for i in range(4):
                    k.hop("#a5a8a4", 0, 0, .008, .41, .007, .006, rz=i * TAU / 8, vat=.001)
        with k.chat("kim-loai"):
            for s in (-1, 1):
                k.hop(KEM_TOI, s * .26, -.29, -.02, .035, .035, .42, vat=.003)
        with k.chat("nhua"):
            k.ong("#d5d3c8", [(-.4, .0, -.02), (-.46, .0, -.06), (-.46, .5, -.13), (-.46, .56, -.18)], .024, 7)


chay("dl-duong-pho")
