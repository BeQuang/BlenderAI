"""Hà Nội: Khuê Văn Các, Chùa Một Cột, Cột cờ Hà Nội."""
from bo_phan import *

don_canh()
mac_dinh()


def khue_van_cac():
    """Gác Khuê Văn ở Văn Miếu (1805): bốn trụ gạch vuông, gác gỗ sơn son bốn cửa tròn, hai tầng tám mái."""
    k = mo("khue-van-cac")
    with k.chat("gach-san"):
        hop(k, "#8d5a47", 0, 0, 0, 8.4, .36, 8.4)
        hop(k, "#8d5a47", 0, .36, 0, 6.8, .34, 6.8)
    with k.chat("da"):
        for q in bon_mat(k):
            op(k, DA_XAM, 0, .3, 4.2, 8.44, .13, .05), op(k, DA_XAM, 0, .64, 3.4, 6.84, .13, .05)
    for s in (1, -1):
        with k.tai(ry=0 if s > 0 else PI):
            bac(k, DA_XAM, 0, 0, 5.1, 2.6, .36, 3, .3), bac(k, DA_XAM, 0, .36, 3.98, 2.4, .34, 2, .3)
    T = 1.72  # tim trụ
    for sx in (1, -1):
        for sz in (1, -1):
            x, z = sx * T, sz * T
            with k.chat("voi"):
                hop(k, "#ddd6c4", x, .7, z, 1.06, .3, 1.06, vat=.02)
                hop(k, "#e4decf", x, 1.0, z, .92, 3.0, .92, vat=.02)
                hop(k, "#ddd6c4", x, 4.0, z, 1.04, .22, 1.04, vat=.02)
                with k.tai(x, 0, z):  # khung chữ nổi trên mặt trụ
                    for q in bon_mat(k):
                        for u in (-.33, .33):
                            op(k, "#cfc8b6", u, 2.5, .46, .06, 2.7, .035)
                        for v in (1.15, 3.85):
                            op(k, "#cfc8b6", 0, v, .46, .72, .06, .035)
            with k.tai(x, 0, z), k.chat("son"), k.chi("gan"):  # câu đối chữ Hán đắp nổi, vẽ gợi hình
                for q in bon_mat(k):
                    for i in range(7):
                        v = 3.5 - i * .33
                        for (a, b, w, h) in ((0, .08, .22, .03), (0, -.03, .28, .03), (-.02, 0, .03, .24), (.09, -.08, .03, .1), (-.1, -.08, .03, .1))[: 4 + i % 2]:
                            op(k, "#77705f", a, v + b, .46, w, h, .018)
    with k.chat("go-tron"):  # sàn gác, xà
        hop(k, "#7a2a1f", 0, 4.2, 0, 5.3, .2, 5.3, vat=.02)
        for q in bon_mat(k):
            op(k, "#b98b3a", 0, 4.3, 2.65, 5.32, .05, .03)
            for u in np.linspace(-2.3, 2.3, 9):
                k.hop("#6a2219", u, 4.1, 2.35, .12, .2, .55, vat=.01)
        # lan can con tiện
        for q in bon_mat(k):
            for v, h in ((4.98, .07), (4.52, .05)):
                k.hop(SON_SON, 0, v, 2.5, 5.0, h, .09, vat=.01)
            for u in (-2.5, -1.5, -.5, .5, 1.5):
                k.hop(SON_SON, u, 4.75, 2.5, .12, .72, .12, vat=.012), k.cau("#b98b3a", u, 5.15, 2.5, .055, muc=1)
            with k.chi("gan"):
                for u in np.arange(-2.4, 2.45, .16):
                    k.hop("#9c3426", u, 4.72, 2.5, .035, .4, .035, vat=0)
        for sx in (1, -1):
            for sz in (1, -1):
                cot(k, SON_SON, sx * 1.86, 4.4, sz * 1.86, 2.35, .13)
        # thân gác: vách ván, cửa tròn có tia
        for q in bon_mat(k):
            P = [(-1.8, 0), (1.8, 0), (1.8, 2.1), (-1.8, 2.1)]
            R, n = .74, 24
            vong = [(math.cos(a) * R, 1.08 + math.sin(a) * R) for a in np.linspace(0, TAU, n, endpoint=False)]
            goc = []
            for a, b in vong:  # chiếu ra khung chữ nhật
                dx, dy = a, b - 1.08
                t = min(1.8 / abs(dx) if abs(dx) > 1e-6 else 9, (1.02 if dy > 0 else 1.08) / abs(dy) if abs(dy) > 1e-6 else 9)
                goc.append((dx * t, 1.08 + dy * t))
            V = [(a, 4.4 + b, 1.8) for a, b in vong + goc]
            k.them(V, [[i, n + i, n + (i + 1) % n, (i + 1) % n] for i in range(n)], "#8a2c21")
            for (a, b) in ((-1.79, 5.4), (1.79, 5.4)):
                op(k, "#6d2018", a, 5.45, 1.8, .16, 2.1, .06)
            for v in (4.5, 6.42):
                op(k, "#6d2018", 0, v, 1.8, 3.6, .16, .06)
            k.vanh("#6d2018", 0, 5.48, 1.82, R, .06, rx=V2, canh=24, ngang=6)
            k.vanh("#a4412f", 0, 5.48, 1.8, .2, .035, rx=V2, canh=12, ngang=5)
            for i in range(12):
                a = i * TAU / 12
                thanh(k, "#a4412f", (math.cos(a) * .2, 5.48 + math.sin(a) * .2, 1.8), (math.cos(a) * R, 5.48 + math.sin(a) * R, 1.8), .045)
            with k.chi("gan"):
                for u in (-1.32, 1.32):  # ô chạm hai bên
                    op(k, "#a4412f", u, 4.95, 1.8, .55, .5, .03), op(k, "#b98b3a", u, 4.95, 1.83, .4, .35, .015)
                    op(k, "#a4412f", u, 6.02, 1.8, .55, .4, .03), op(k, "#b98b3a", u, 6.02, 1.83, .4, .25, .015)
            for u in np.linspace(-2.2, 2.2, 8):  # kẻ đỡ mái
                thanh(k, "#6d2018", (u * .85, 6.55, 1.85), (u, 6.62, 2.75), .09, .13)
        hop(k, "#6d2018", 0, 6.5, 0, 3.9, .2, 3.9)
        tam(k, "#5a1c14", 0, 6.45, 0, 3.7, 3.7, rx=V2)
    with k.chat("son"):  # biển Khuê Văn Các
        for s, ry in ((1, 0), (-1, PI)):
            with k.tai(ry=ry):
                k.hop("#7a1f18", 0, 6.72, 2.42, 1.5, .5, .06, rx=-.12, vat=.01), k.hop("#c79a3e", 0, 6.72, 2.41, 1.62, .62, .04, rx=-.12, vat=.01)
                with k.chi("gan"):
                    for u in (-.45, 0, .45):
                        for (a, b, w, h) in ((0, .1, .26, .03), (0, 0, .2, .03), (0, -.1, .28, .03), (0, 0, .03, .3), (.1, -.05, .03, .16), (-.1, -.05, .03, .16)):
                            op(k, "#d9b154", u + a, 6.72 + b, 2.45, w, h, .02)
    mai_dao(k, 0, 0, 3.05, 3.05, 1.75, 1.75, .95, 6.6, "#8f5a45", "#8d8372", up=.38, cot=.27, hang=4, dao=.5)
    with k.chat("go-tron"):
        hop(k, "#7a271d", 0, 7.45, 0, 3.0, .75, 3.0)
        for q in bon_mat(k):
            for u in (-1.45, -.5, .5, 1.45):
                op(k, "#5f1b14", u, 7.85, 1.5, .1, .6, .04)
    y = mai_dao(k, 0, 0, 2.35, 2.2, 1.35, .0, 1.25, 8.1, "#8f5a45", "#8d8372", up=.36, cot=.27, hang=5, dao=.5)
    with k.chat("dat-nung"):
        for s in (1, -1):
            k.ong("#8d8372", [(s * 1.2, y - .1, 0), (s * 1.5, y + .02, 0), (s * 1.66, y + .3, 0), (s * 1.5, y + .5, 0), (s * 1.38, y + .38, 0)], [.12, .12, .09, .06, .02], 7)
    rong_chau(k, 0, y - .02, 0, .62, "#8f8a78")
    k.xong(ao=1.4, dam=.7)


def chua_mot_cot():
    """Chùa Một Cột: Liên Hoa Đài vuông 3 m trên cột đá 1,2 m giữa hồ sen, tám tay chống, mái đao bốn góc."""
    k = mo("chua-mot-cot")
    W = 6.6  # nửa cạnh hồ
    with k.chat("gach-san"):
        for q in bon_mat(k):  # bờ quanh hồ
            hop(k, "#8e5e4b", 0, 0, W + .75, 2 * W + 3, .3, 1.5)
    with k.chat("da"):
        for q in bon_mat(k):
            tam(k, "#77766a", 0, -.05, W, 2 * W, .75, ry=PI)
    mat_nuoc(k, 0, .08, 0, 2 * W, 2 * W, "#56694c")
    with k.chat("be-tong"):  # lan can gạch hoa quanh hồ
        for q in bon_mat(k):
            doan = [(-W, W)] if q else [(-W, -1.55), (1.55, W)]
            for a, b in doan:
                n = max(1, round((b - a) / 1.8))
                hop(k, "#c4beb0", (a + b) / 2, .3, W + .15, b - a, .14, .34, vat=.02), hop(k, "#cbc5b7", (a + b) / 2, .92, W + .15, b - a, .12, .36, vat=.02)
                for i in range(n + 1):
                    hop(k, "#cdc7b9", a + (b - a) * i / n, .3, W + .15, .28, .84, .4, vat=.02)
                for i in range(n):
                    u, w = a + (b - a) * (i + .5) / n, (b - a) / n - .28
                    with k.chi("xa"):
                        hop(k, "#8e8a7e", u, .44, W + .15, w, .48, .1)
                    with k.chi("gan"):
                        for e in np.linspace(-.5, .5, 7)[1:-1]:
                            k.hop("#7f9079", u + e * w, .68, W + .15, .05, .48, .1, vat=0)
                        k.hop("#7f9079", u, .68, W + .15, w, .05, .1, vat=0)
    # cột đá và tay chống
    with k.chat("be-tong"):
        k.tien("#b3ad9e", [(-.3, .66), (3.55, .62)], 20, dau=False)
        k.tien("#a29c8d", [(1.9, .635), (1.92, .64), (1.95, .635)], 20, dau=False)
    N = "#46302a"
    with k.chat("go-tron"):
        for i in range(8):
            a = i * TAU / 8
            if i % 2 == 0:
                e = (math.sin(a) * 1.75, math.cos(a) * 1.75)
            else:
                e = (math.sin(a) * 2.35, math.cos(a) * 2.35)
            b = (math.sin(a) * .55, math.cos(a) * .55)
            k.ong(N, [(b[0], 1.75, b[1]), (b[0] + (e[0] - b[0]) * .35, 2.05, b[1] + (e[1] - b[1]) * .35), (b[0] + (e[0] - b[0]) * .75, 2.75, b[1] + (e[1] - b[1]) * .75), (e[0], 3.6, e[1])], [.13, .16, .15, .13], 6)
            thanh(k, N, (b[0], 3.05, b[1]), (e[0] * 1.02, 3.05, e[1] * 1.02), .16, .2)
        for q in bon_mat(k):  # hệ dầm vuông
            k.hop(N, 0, 3.62, 1.72, 4.2, .24, .22, vat=.015)
            k.hop(N, 0, 3.05, 1.62, 3.5, .18, .16, vat=.015)
            for u in (-1.6, 0, 1.6):
                k.hop(N, u, 3.35, 1.66, .16, .6, .16, vat=.01)
        hop(k, "#573d30", 0, 3.72, 0, 4.3, .14, 4.3, vat=.015)
        for sx in (1, -1):  # 16 cột: 4 cột cái, 12 cột hiên
            for sz in (1, -1):
                cot(k, "#54342a", sx * 1.25, 3.86, sz * 1.25, 2.6, .13)
        for q in bon_mat(k):
            for u in (-1.98, -.7, .7):
                cot(k, "#54342a", u, 3.86, 1.98, 2.3, .1)
            trong = [(-2.0, 2.0)] if q else [(-2.0, -.72), (.72, 2.0)]
            for a, b in trong:  # lan can
                for v in (4.42, 4.08):
                    k.hop(N, (a + b) / 2, v, 2.0, b - a, .07, .07, vat=.008)
                with k.chi("gan"):
                    for u in np.arange(a + .12, b, .15):
                        k.hop(N, u, 4.15, 2.0, .03, .5, .03, vat=0)
            k.hop(N, 0, 6.1, 1.98, 4.2, .16, .13, vat=.01), k.hop(N, 0, 5.82, 1.98, 4.1, .08, .08, vat=.01)
            with k.chi("gan"):
                for u in np.arange(-1.9, 1.95, .19):
                    k.hop(N, u, 5.96, 1.98, .04, .22, .05, vat=0)
        # vách gian thờ, mở phía trước
        for q in bon_mat(k):
            if q == 0:
                for s in (1, -1):
                    k.hop("#5e3a2d", s * 1.02, 4.95, 1.25, .5, 2.15, .06, vat=.01)
                k.hop("#5e3a2d", 0, 5.95, 1.25, 2.4, .4, .06, vat=.01)
                continue
            k.hop("#5e3a2d", 0, 5.1, 1.25, 2.4, 2.45, .06, vat=.01)
            with k.chi("gan"):
                for u in (-.8, 0, .8):
                    op(k, "#4b2c22", u, 4.5, 1.28, .68, .9, .03), op(k, "#4b2c22", u, 5.6, 1.28, .68, 1.0, .03)
        hop(k, "#3b241c", 0, 6.4, 0, 3.6, .08, 3.6)
        # ban thờ sơn son và tượng Quan Âm trên toà sen
        k.hop("#9a2f22", 0, 4.3, -.5, 1.7, .85, .8, vat=.02)
        for v in (4.0, 4.6):
            op(k, "#c79a3e", 0, v, -.1, 1.7, .06, .02)
    with k.chat("vang"):
        k.tien("#c39a45", [(4.73, .3), (4.8, .36), (4.88, .26), (4.95, .3), (5.1, .2), (5.35, .17), (5.42, .08), (5.5, .1), (5.6, .09), (5.7, .03)], 10, tam=(0, -.55))
    with k.chat("go-tron"):  # hoành phi Liên Hoa Đài
        k.hop("#c79a3e", 0, 6.02, 2.08, 1.35, .46, .04, rx=-.15, vat=.01), k.hop("#7a1f18", 0, 6.02, 2.1, 1.22, .34, .04, rx=-.15, vat=.01)
        with k.chi("gan"):
            for u in (-.38, 0, .38):
                for (a, b, w, h) in ((0, .07, .22, .025), (0, -.02, .17, .025), (0, -.1, .22, .025), (0, 0, .025, .24)):
                    op(k, "#d9b154", u + a, 6.02 + b, 2.125, w, h, .015)
    # cầu thang gạch dẫn từ sân lên
    n, z0, z1, H = 13, 6.4, 2.15, 3.86
    with k.chat("gach-san"):
        for i in range(n):
            hop(k, "#94614c", 0, 0, z0 - (i + .5) * (z0 - z1) / n, 1.5, H * (i + 1) / n, (z0 - z1) / n + .02, vat=.012)
    with k.chat("voi"):
        for s in (1, -1):
            q = [(z0 + .5, .0), (z0 + .5, .95), (z0 - .1, 1.0), (z1 + .5, H + .72), (z1 - .1, H + .72), (z1 - .1, 0)]
            for e in (0, .3):
                V = [(s * (.75 + e), b, a) for a, b in q]
                k.them(V, [list(range(6))[::-1 if (e > 0) == (s > 0) else 1]], "#d8d2c3")
            for i in range(1, 5):
                (a, b), (c_, d) = q[i], q[(i + 1) % 6]
                if i < 4:
                    thanh(k, "#cfc8b8", (s * .9, b + .03, a), (s * .9, d + .03, c_), .4, .1)
            k.them([(s * .75, 0, q[0][0]), (s * 1.05, 0, q[0][0]), (s * 1.05, .95, q[0][0]), (s * .75, .95, q[0][0])], [[0, 1, 2, 3][::s]], "#d8d2c3")
            k.them([(s * .75, 0, q[5][0]), (s * 1.05, 0, q[5][0]), (s * 1.05, H + .72, q[5][0]), (s * .75, H + .72, q[5][0])], [[3, 2, 1, 0][::s]], "#d8d2c3")
            for z, y in ((z0 + .35, 1.0), (z1 + .2, H + .75)):
                hop(k, "#d8d2c3", s * .9, y, z, .4, .16, .4, vat=.02)
                k.tien("#c9c2b2", [(y + .16, .1), (y + .24, .17), (y + .36, .17), (y + .46, .08), (y + .55, .02)], 8, tam=(s * .9, z))
    # mái đao: bốn dốc cong, phần trên có hồi, nóc rồng chầu nguyệt
    y = mai_dao(k, 0, 0, 3.05, 3.05, 1.35, 1.45, 1.05, 6.25, "#8c5b46", "#a69a86", up=.62, cot=.25, hang=5, dao=.55, hoi=1.15)
    with k.chat("dat-nung"):
        for e in (1, -1):  # chạm hồi
            with k.tai(e * 1.36, 0, 0, ry=e * V2):
                k.vanh("#b9ab92", 0, 7.72, .02, .2, .035, rx=V2, canh=12, ngang=4), k.vanh("#b9ab92", 0, 7.72, .02, .08, .03, rx=V2, canh=8, ngang=4)
            k.ong("#a69a86", [(e * 1.3, y - .1, 0), (e * 1.52, y + .05, 0), (e * 1.62, y + .28, 0), (e * 1.48, y + .4, 0)], [.12, .11, .07, .02], 6)
    rong_chau(k, 0, y - .02, 0, .68, "#9a9580")
    for i in range(46):  # sen quanh hồ
        a, r = rng.uniform(0, TAU), rng.uniform(3.4, 6.9)
        x, z = max(-6.2, min(6.2, math.sin(a) * r * 1.2)), max(-6.2, min(6.2, math.cos(a) * r * 1.2))
        if not (abs(x) < 1.6 and z > 0):
            la_sen(k, x, .1, z, rng.uniform(.22, .42), hoa=i % 6 == 0)
    k.xong(ao=1.6, dam=.7)


def cot_co():
    """Cột cờ Hà Nội (1812): ba tầng đế gạch vuông thu dần, thân bát giác có lỗ hoa, lầu vọng canh tám cửa."""
    k = mo("cot-co-ha-noi", sai=.015)
    G, G2, D = "#6f4a3c", "#5f4035", "#7f796a"
    tang = [(42.5, 0, 3.1), (27, 3.1, 3.7), (15, 6.8, 5.1)]
    for i, (w, y, h) in enumerate(tang):
        t = w - .9  # tường thoải nhẹ vào trong
        with k.chat("da" if i == 0 else "gach"):
            for q in bon_mat(k):
                # cửa tầng: tầng hai bốn cửa (Nghênh Húc, Hồi Quang, Hướng Minh, bắc để trống)
                n = round(w / 2.2)
                lo = 1.15 if i == 1 and q != 2 else 0
                us = sorted(set(np.round(np.linspace(-1, 1, n + 1), 4)))
                if lo:
                    us = sorted({-1, 1, *[u for u in us if abs(u) * w / 2 > lo + .4], -lo * 2 / w, lo * 2 / w})
                for a, b in zip(us, us[1:]):
                    giua = lo and abs(a + b) < 1e-6
                    v0 = 2.65 if giua else 0
                    m = 2 if giua else 3
                    V = [(e * (w / 2 + (t - w) / 2 * v / h), y + v, w / 2 + (t - w) / 2 * v / h) for e in (a, b) for v in np.linspace(v0, h, m + 1)]
                    x = np.array([p[0] for p in V]); yy = np.array([p[1] for p in V])
                    vet = np.clip(np.sin(x * 2.1 + q) + .6 * np.sin(x * 5.3 + i) - .2, 0, 1) * np.clip((yy - y) / h, 0, 1) ** 2 * .45
                    C = mau(D if i == 0 else G) * (1 - vet)[:, None] * rng_uv.uniform(.88, 1.1, len(V))[:, None] + mau("#37342d") * vet[:, None]
                    k.them(V, [[j, m + 1 + j, m + 2 + j, j + 1] for j in range(m)], C)
        with k.chat("gach-via"):
            hop(k, "#7e7663", 0, y + h, 0, t, .02, t)
        with k.chat("gach"):  # gờ và lan can hoa chanh
            for q in bon_mat(k):
                z = t / 2
                k.hop(G2, 0, y + h - .1, z + .05, t + .3, .24, .3, vat=.03)
                bo = [(-t / 2, t / 2)] if not (i < 2 and q in (1, 3) or i == 2 and q == 0) else [(-t / 2, -1.6), (1.6, t / 2)]
                for a, b in bo:
                    k.hop(G2, (a + b) / 2, y + h + .14, z - .15, b - a, .24, .32, vat=.02), k.hop(G2, (a + b) / 2, y + h + .95, z - .15, b - a, .16, .4, vat=.02)
                    n = max(1, round((b - a) / 1.9))
                    for j in range(n + 1):
                        k.hop(G, a + (b - a) * j / n, y + h + .55, z - .15, .4, .82, .38, vat=.02)
                    for j in range(n):
                        u, r = a + (b - a) * (j + .5) / n, (b - a) / n - .4
                        with k.chi("gan"):
                            m = 4
                            for e in range(m):
                                c = u - r / 2 + (e + .5) * r / m
                                for s in (1, -1):
                                    k.hop(G, c, y + h + .56, z - .15, .07, .72, .12, rz=s * .52, vat=0)
                        with k.chi("xa"):
                            k.hop("#5b3b30", u, y + h + .55, z - .15, r, .6, .1)
    with k.chat("gach"):  # cầu thang hai bên tầng một, tầng hai; mặt trước tầng ba
        for ry, w, y, h, n in ((V2, 42.5, 0, 3.1, 14), (-V2, 42.5, 0, 3.1, 14), (V2, 27, 3.1, 3.7, 16), (-V2, 27, 3.1, 3.7, 16), (0, 15, 6.8, 5.1, 22)):
            with k.tai(ry=ry):
                for j in range(n):
                    sau = .3 * (n - j)
                    hop(k, "#95614c", 0, y + j * h / n, w / 2 - .5 + sau / 2, 2.8, h / n, sau, vat=0)
                for s in (1, -1):
                    L = .3 * n
                    V = np.array([(s * 1.4, y, w / 2 - .5), (s * 1.4, y, w / 2 - .4 + L), (s * 1.4, y + .6, w / 2 - .4 + L), (s * 1.4, y + h + .6, w / 2 - .5)])
                    for e in (0, s * .35):
                        k.them(V + (e, 0, 0), [[3, 2, 1, 0][::s] if e else [0, 1, 2, 3][::s]], G2)
                    thanh(k, "#8d8672", (s * 1.58, y + .62, w / 2 - .4 + L), (s * 1.58, y + h + .62, w / 2 - .5), .45, .1)
                    k.hop(G2, s * 1.58, y + .3, w / 2 - .4 + L, .4, .62, .1, vat=0)
    with k.chat("da"):  # cửa vòm tầng hai
        for ry in (0, V2, -V2):
            with k.tai(ry=ry):
                if ry == 0:
                    vien_vom(k, "#a39c89", 0, 3.1, 13.42, 1.9, 2.6, day=.28, sau=.2)
                    ruot_vom(k, 0, 3.1, 12.9, 2.3, 2.65, kieu="go", c_go="#4b3326")
                    k.hop("#a39c89", 0, 6.15, 13.35, 2.2, .55, .12, vat=.02)
                    chu(k, "#4a4538", "HƯỚNG MINH", 0, 6.05, 13.41, .28, .03)
                else:
                    ruot_vom(k, 0, 3.1, 12.9, 2.3, 2.65, kieu="toi")
    # thân tháp bát giác thon
    y0, y1, r0, r1 = 11.9, 30.1, 2.75, 2.15
    m = 13
    with k.chat("gach"):
        lang_tru(k, G2, [(y0, r0 + .5), (y0 + .7, r0 + .42), (y0 + .75, r0 + .2), (y0 + 1.1, r0 + .1)], dau=False)
        ap = math.cos(TAU / 16)
        lang_tru(k, "#7d4a38", [(y0 + 1 + (y1 - y0 - 1) * j / m, (r0 + (r1 - r0) * j / m) * ap) for j in range(m + 1)], dau=False, lech=.13)
    for i in range(8):  # lỗ thông hơi hình hoa thị, hình quạt
        a = i * TAU / 8
        for j in range(5):
            v = (j + .6 + (i % 2) * .3) / 5.6
            r = (r0 + (r1 - r0) * v) * math.cos(TAU / 16)
            with k.tai(0, y0 + 1 + (y1 - y0 - 1) * v, 0, ry=a), k.tai(0, 0, r + .01):
                with k.chat("son"):
                    k.them([(math.cos(t) * .24, math.sin(t) * .24, .015) for t in np.linspace(0, TAU, 8, endpoint=False)], [list(range(8))], "#211a16")
                with k.chat("da"):
                    k.vanh("#a08f78", 0, 0, .02, .27, .05, rx=V2, canh=10, ngang=4)
                    with k.chi("gan"):
                        op(k, "#a08f78", 0, 0, .01, .44, .05, .04), op(k, "#a08f78", 0, 0, .01, .05, .44, .04)
    # lầu vọng canh
    y = 30.1
    with k.chat("gach"):
        lang_tru(k, G2, [(y - .5, r1 * ap), (y, r1 + .35), (y + .3, r1 + .4), (y + .35, r1 + .1)])
    R = 2.1
    for i in range(8):
        a = i * TAU / 8
        L = 2 * R * math.tan(TAU / 16)
        with k.tai(0, y + .3, 0, ry=a):
            tuong_vom(k, (-L / 2, R - .14), (L / 2, R - .14), 2.9, [(L / 2, .82, .9, 1.4, .5)], day=.28, c="#8d5a45", chat="gach", oc=1.5, n=5)
            with k.chat("da"):
                vien_vom(k, "#9c917b", 0, .9, R, .82, 1.4, .5, day=.1, sau=.06, n=5)
    with k.chat("gach"):
        lang_tru(k, G2, [(y + 3.15, R), (y + 3.35, R + .38), (y + 3.62, R + .42), (y + 3.7, R * .97), (y + 4.15, .7), (y + 4.3, .25)])
    with k.chi("xa"), k.chat("gach"):  # bản nhẹ: lầu vọng canh và cán cờ là khối trơn
        lang_tru(k, "#5a3a2e", [(y + .3, R), (y + 3.2, R)])
        k.ong("#c9c8c0", [(0, y + 4.2, 0), (0, y + 12.2, 0)], .12, 4)
    co_to_quoc(k, 0, y + 4.2, 0, 8, w=5.2, r=.09)
    k.xong(ao=2.6, dam=.7)


for ten, f in {"khue-van-cac": khue_van_cac, "chua-mot-cot": chua_mot_cot, "cot-co-ha-noi": cot_co}.items():
    if can(ten):
        f()
xuat_bo("vn-ha-noi")
