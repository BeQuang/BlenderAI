"""Điện thoại bàn quay số, hiện vật của mục Bạn chí cốt.

Chạy: python3 dien_thoai.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", vang="dong")
DO, DO2, KEM, DEN, VANG = "#c8362f", "#9c2622", "#f6ead0", "#2a2530", "#f2b53a"

k = Khoi("dien-thoai-ban")  # điện thoại quay số kiểu cũ, vỏ nhựa bakelit đỏ
with k.chat("men"):
    def than(y, w, d, z, n=5):  # vòng bo góc của vỏ máy
        a = np.linspace(0, TAU, 44, endpoint=False)
        e = 2 / n
        return [(np.sign(math.sin(t)) * abs(math.sin(t)) ** e * w, y, np.sign(math.cos(t)) * abs(math.cos(t)) ** e * d + z) for t in a]
    ds = [(.03, .62, .47, 0), (.05, .65, .5, 0), (.12, .65, .5, 0), (.15, .62, .47, -.005), (.17, .6, .45, -.01), (.3, .545, .385, -.055), (.45, .47, .29, -.125), (.58, .405, .205, -.18), (.64, .375, .175, -.19), (.665, .34, .15, -.19)]
    V = np.concatenate([than(*q) for q in ds]); n = 44; m = len(ds)
    k.them(V, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(m - 1) for j in range(n)] + [list(range((m - 1) * n, m * n))], "#8f2822")
    for s in (-1, 1):  # giá đỡ ống nghe
        k.hop("#8f2822", s * .3, .72, -.19, .1, .16, .26, vat=.025)
        for z in (-.31, -.07):
            k.hop("#8f2822", s * .3, .81, z, .1, .13, .045, vat=.018)
with k.tai(0, .345, .245, rx=.72):  # mặt số nằm trên dốc trước
    with k.chat("men"):
        k.tien("#8f2822", [(-.05, .27), (.03, .262), (.045, .25), (.045, .23)], 20, dau=False)
    with k.chat("son"):
        k.tien("#d9d2bd", [(.03, .245), (.0302, .001)], 20, dau=False)
    with k.chat("thep"):  # đĩa quay khoét mười lỗ
        n = 60
        C = [(.155 * math.sin(.75 + i * TAU / 12), .155 * math.cos(.75 + i * TAU / 12)) for i in range(10)]
        k.tien("#a9adad", [(.036, .222), (.052, .222), (.056, .216), (.056, .196)], 24, dau=False)
        k.tien("#a9adad", [(.056, .114), (.056, .082), (.05, .08)], 24, dau=False)
        for i in range(12):
            a0 = .75 + i * TAU / 12
            if i > 9:
                P = [(r * math.sin(a0 + b), .056, r * math.cos(a0 + b)) for r, bs in ((.197, (-.27, 0, .27)), (.113, (.27, 0, -.27))) for b in bs]
                k.them(P, [[0, 1, 4, 5], [1, 2, 3, 4]], "#a9adad")
                continue
            cx, cz = C[i]
            tr = [(cx + .036 * math.sin(a0 + q * TAU / 16), cz + .036 * math.cos(a0 + q * TAU / 16)) for q in range(16)]
            ng = []
            for q in range(16):  # chiếu tia ra mép ô hình quạt
                g = q * TAU / 16
                u, v = math.sin(g), math.cos(g)
                f = min(.042 / max(abs(v), 1e-6), 1 / max(abs(u), 1e-6) * .155 * TAU / 24)
                b, r = u * f / .155, .155 + v * f
                ng.append((r * math.sin(a0 + b), r * math.cos(a0 + b)))
            P = [(x, .056, z) for x, z in ng] + [(x, .056, z) for x, z in tr] + [(x, .034, z) for x, z in tr]
            k.them(P, [[h * 16 + q, h * 16 + (q + 1) % 16, h * 16 + 16 + (q + 1) % 16, h * 16 + 16 + q] for h in (0, 1) for q in range(16)], "#a9adad")
        k.ong("#8a8f90", [(.21, .05, .075), (.19, .075, .068), (.165, .07, .06)], .01, 6)  # móc chặn ngón
    with k.chat("son"), k.chi("gan"):
        for i, (x, z) in enumerate(C):
            k.hop("#2a2826", x, .0315, z, .006 if i == 0 else .018, .002, .026, vat=.0004)
    with k.chat("son"):
        k.tien("#d9d2bd", [(.052, .08), (.062, .076), (.064, .001)], 20, dau=False)
    with k.chat("dong"):
        k.tien("#a8823e", [(.06, .022), (.07, .02), (.072, .001)], 10, dau=False)
with k.chat("nhua"):  # ống nghe
    k.ong("#1f1d20", [(-.56, .93, -.19), (-.46, .97, -.19), (-.25, .985, -.19), (0, .985, -.19), (.25, .985, -.19), (.46, .97, -.19), (.56, .93, -.19)], [.075, .066, .056, .054, .056, .066, .075], 12)
    for s in (-1, 1):
        with k.tai(s * .57, .82, -.19, rz=s * .22):
            k.tien("#1f1d20", [(-.115, .001), (-.115, .13), (-.1, .16), (-.06, .165), (-.05, .158), (-.04, .165), (.02, .15), (.08, .11), (.13, .07), (.15, .001)], 16, dau=False)
            with k.chi("gan"):
                for i in range(7):
                    k.cau("#0c0b0c", .06 * math.cos(i * TAU / 6) * (i < 6), -.116, .06 * math.sin(i * TAU / 6) * (i < 6), .011, .004, .011, 1)
with k.chat("cao-su"):  # dây xoắn lò xo
    P = np.array([(-.6, .72, -.19), (-.7, .5, -.17), (-.82, .28, -.1), (-.9, .12, .06), (-.91, .06, .28), (-.8, .06, .48), (-.6, .06, .58), (-.4, .08, .46)])
    t = np.linspace(0, 40 * TAU, 321)
    B = np.stack([np.interp(np.linspace(0, 1, len(t)), np.linspace(0, 1, len(P)), P[:, i]) for i in range(3)], 1)
    B[:, 1] = np.maximum(B[:, 1], .055)
    k.ong("#1f1d20", B + np.stack([np.cos(t) * .032, np.sin(t) * .02, np.sin(t) * .026], 1), .009, 5)
    for x in (-.5, .5):
        for z in (-.35, .35):
            k.tru("#17181a", x, .017, z, .05, .055, .034, 9)
k.xong(ao=.4, tia=20)
xuat("dien-thoai-ban", 12)
