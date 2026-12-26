"""Đĩa bay lái được, bãi đáp, chuồng thú, cột bắt sóng, mảnh vỏ đĩa bay và hạt sao cho câu chuyện của Tí Sao.

Chạy: python3 dia_bay.py  rồi  python3 dong_goi.py
"""
from nhe import *

don_canh()
mac_dinh(nau="go-tron", xam="thep", trang="kim-loai")
XAM, XAM2, XAM3, NGOC, VANG, HONG, XANH = "#aeb4b8", "#7f868b", "#50565b", "#a5e8d8", "#f0c65a", "#e08aa8", "#8cc4de"

k = Khoi("dia-bay-nho")  # đĩa bay một người lái: rộng 5 m, bụng cao .55 m, buồng lái hở phía trên
k.mau_san = {"mau": "#8f9ea3"}
with k.o("mau"), k.chat("son"):
    k.tien("#ffffff", [(.62, .9), (.68, 1.2), (.78, 1.65), (.92, 2.15), (1.0, 2.38), (1.03, 2.44)], 40, dau=False)
    k.tien("#ffffff", [(1.13, 2.44), (1.17, 2.38), (1.27, 2.1), (1.4, 1.7), (1.5, 1.32), (1.55, 1.14)], 40, dau=False)
    with k.chi("gan"):  # khe ghép tấm vỏ
        for i in range(12):
            a = (i + .5) * TAU / 12
            c, s = math.cos(a), math.sin(a)
            for P in ([(1.172, 2.38), (1.272, 2.1), (1.402, 1.7), (1.502, 1.32)], [(.678, 1.2), (.778, 1.65), (.918, 2.15), (.998, 2.38)]):
                k.ong("#6a6a6a", [(c * r, y, s * r) for y, r in P], .007, 4)
        for r, y in ((1.7, 1.402),):
            k.vanh("#6a6a6a", 0, y, 0, r, .007, canh=40, ngang=4)
with k.chat("thep"):
    k.tien(XAM2, [(1.02, 2.43), (1.03, 2.5), (1.06, 2.56), (1.1, 2.56), (1.13, 2.5), (1.14, 2.43)], 40, dau=False)
    k.tien(XAM2, [(1.54, 1.15), (1.62, 1.16), (1.65, 1.1), (1.62, 1.03), (1.54, 1.01)], 36, dau=False)
    with k.chi("gan"):
        for i in range(36):
            a = i * TAU / 36
            k.cau(XAM3, math.cos(a) * 1.96, 1.313, math.sin(a) * 1.96, .016, muc=1)
    for s in (-1, 1):
        k.ong(XAM2, [(s * .78, 1.5, -.82), (s * .95, 2.05, -.95), (s * 1.0, 2.35, -1.0)], [.03, .018, .012], 8)
        k.tru(XAM3, s * .79, 1.52, -.83, .05, .06, .08, 12)
    for i in range(3):  # ba chân đáp có giảm xóc
        a = i * TAU / 3 + .52
        x, z = math.cos(a), math.sin(a)
        k.ong(XAM2, [(x * 1.2, .78, z * 1.2), (x * 1.45, .4, z * 1.45)], .06, 9).ong("#b9bfc2", [(x * 1.42, .44, z * 1.42), (x * 1.6, .1, z * 1.6)], .035, 8)
        k.ong(XAM2, [(x * 1.62, .74, z * 1.62), (x * 1.46, .36, z * 1.46)], .022, 6)
        k.tien(XAM3, [(0, .24), (.03, .25), (.07, .17), (.12, .07)], 16, tam=(x * 1.62, z * 1.62))
with k.chat("kim-loai"):
    k.tien(XAM3, [(.55, .02), (.56, .72)], 30, dau=False).tien(XAM3, [(.57, .9), (.63, .93)], 30, dau=False)
    for i in range(16):  # lá tản nhiệt dưới bụng
        a = i * TAU / 16
        k.hop("#3f4548", math.cos(a) * .4, .545, math.sin(a) * .4, .5, .03, .03, ry=-a, vat=.004)
with k.chat("son"):
    k.tien("#33383c", [(1.6, 1.04), (1.4, 1.0), (1.05, .95), (1.0, .9), (.99, .0)], 28, dau=False)  # lòng buồng lái
    k.hop("#3f4548", 0, 1.24, .74, 1.0, .42, .22, rx=.5, vat=.04)  # bàn điều khiển
    with k.chi("gan"):
        for i in range(5):
            with k.tai(-.32 + i * .16, 1.36, .69, rx=.5 - TAU / 4):
                k.tien("#1d2022", [(0, .05), (.016, .05), (.016, .04), (.01, 0)], 12)
with k.chat("vai"):  # ghế bọc
    k.hop("#4a4038", 0, 1.13, -.36, .62, .16, .56, vat=.05).hop("#4a4038", 0, 1.46, -.68, .6, .66, .15, rx=-.16, vat=.06)
    for s in (1, -1):
        k.hop("#3f362f", s * .3, 1.24, -.36, .09, .1, .5, vat=.03).hop("#3f362f", s * .27, 1.48, -.65, .1, .56, .17, rx=-.16, vat=.04)
with k.chat("cao-su"):
    k.ong(XAM3, [(0, 1.02, .42), (0, 1.3, .38), (0, 1.5, .3)], .022, 8).ong("#1c1d1f", [(0, 1.42, .335), (0, 1.55, .28)], .034, 9)
with k.o("sang"):
    k.tien(NGOC, [(.565, .74), (.545, .78), (.545, .86), (.57, .9)], 30, dau=False)
    for s in (-1, 1):
        k.cau(VANG, s * 1.0, 2.4, -1.0, .05, .06, .05, 2)
    for i in range(12):
        a = i * TAU / 12
        k.cau((VANG, "#f2e6c8", XANH)[i % 3], 2.13 * math.cos(a), 1.255, 2.13 * math.sin(a), .085, .035, .085, 2)
with k.chat("thep"):
    for i in range(12):
        a = i * TAU / 12
        k.vanh(XAM2, 2.13 * math.cos(a), 1.258, 2.13 * math.sin(a), .095, .016, rz=-.35 * math.cos(a), rx=.35 * math.sin(a), canh=12, ngang=4)
k.xong(ao=.8, dam=.55, tia=8, dat=False, xa=2400)

k = Khoi("bai-dap")  # bãi đáp tròn bê tông, rộng 9 m
with k.chat("be-tong"):
    k.tien("#85827a", [(0, 4.6), (.12, 4.55), (.17, 4.48), (.2, 4.36), (.2, 3.72)], 48, dau=False)
    m = 48  # mặt sân chia tấm, loang màu
    V, M = [], []
    for r in (3.72, 2.9, 2.0, 1.1, .02):
        for i in range(m):
            a = i * TAU / m
            V.append((r * math.cos(a), .225, r * math.sin(a))); M.append(mau("#98958c") * (.72 + .28 * min(1, r / 2.2)) * float(rng.uniform(.95, 1.04)))
    k.them(V, [[j * m + i, j * m + m + i, j * m + m + (i + 1) % m, j * m + (i + 1) % m] for j in range(4) for i in range(m)], np.array(M))
    k.tien("#6d6a63", [(.2, 3.76), (.226, 3.74), (.226, 3.7)], 48, dau=False)
with k.chat("son"), k.chi("gan"):
    for i in range(8):  # khe co giãn
        a = (i + .5) * TAU / 8
        k.hop("#4a4843", math.cos(a) * 2.3, .226, math.sin(a) * 2.3, 2.8, .004, .022, ry=-a, vat=.001)
def vach(c, r0, r1, a0, a1, y=.231):  # vạch sơn cung tròn
    n = max(2, round((a1 - a0) / .13))
    A = np.linspace(a0, a1, n + 1)
    k.them([(r * math.cos(a), y, r * math.sin(a)) for a in A for r in (r0, r1)], [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(n)], c)
with k.chat("voi"):
    for i in range(8):
        vach("#cfccc0", 2.5, 2.74, i * TAU / 8 + .03, (i + 1) * TAU / 8 - .03)
    for i in range(16):
        vach("#b9913a" if i % 2 else "#33332f", 3.42, 3.66, i * TAU / 16, (i + 1) * TAU / 16)
    vach("#cfccc0", .92, 1.06, 0, TAU)
    for ry in range(4):  # mũi tên chỉ tâm
        with k.tai(ry=ry * TAU / 4):
            k.them([(1.3, .231, 0), (1.75, .231, .24), (1.75, .231, .08), (2.3, .231, .08), (2.3, .231, -.08), (1.75, .231, -.08), (1.75, .231, -.24)], [[0, 1, 6], [2, 3, 4, 5]], "#cfccc0")
for i in range(8):
    a = i * TAU / 8
    x, z = 4.05 * math.cos(a), 4.05 * math.sin(a)
    with k.chat("kim-loai"):
        k.tien("#5a5f61", [(.2, .22), (.23, .22), (.24, .17), (.29, .16), (.3, .13)], 16, tam=(x, z))
        with k.chi("gan"):
            for q in range(4):
                b = q * TAU / 4 + .4
                k.ong("#6d7274", [(x + math.cos(b) * .15, .27, z + math.sin(b) * .15), (x + math.cos(b) * .13, .4, z + math.sin(b) * .13), (x, .45, z)], .009, 5)
    with k.o("sang"):
        k.tien((NGOC, VANG)[i % 2], [(.29, .115), (.36, .11), (.41, .07), (.43, 0)], 14, tam=(x, z))
k.xong(ao=.8, dam=.5, tia=8, xa=1400)

k = Khoi("cot-song")  # cột bắt sóng tự chế: tre, mâm đồng và dây đèn
TRE = "#a98f58"
def tre(P, r):
    P = np.array(P, float)
    k.ong(TRE, P, r, 10)
    with k.chi("gan"):  # đốt tre
        L = np.linalg.norm(P[-1] - P[0])
        for t in np.arange(.2, L, .34):
            p, h = P[0] + (P[-1] - P[0]) * t / L, (P[-1] - P[0]) / L
            q = r[0] + (r[-1] - r[0]) * t / L
            k.ong("#8a713f", [p - h * .012, p, p + h * .012], [q * 1.02, q * 1.14, q * 1.02], 10)
with k.chat("go-tron"):
    for i in range(3):
        a = i * TAU / 3
        tre([(.75 * math.cos(a), 0, .75 * math.sin(a)), (.05 * math.cos(a + .6), 2.75, .05 * math.sin(a + .6))], [.042, .03])
        b = a + TAU / 3
        tre([(.52 * math.cos(a), .85, .52 * math.sin(a)), (.52 * math.cos(b), .85, .52 * math.sin(b))], [.022, .02])
    tre([(0, 2.2, 0), (0, 3.12, 0)], [.04, .036])
with k.chat("vai"):  # dây thừng buộc
    for y in (2.5, 2.55, 2.6, 2.65):
        k.vanh("#8d7a55", 0, y, 0, .085, .014, canh=12, ngang=5)
    for i in range(3):
        a = i * TAU / 3
        k.cau("#8d7a55", .53 * math.cos(a), .85, .53 * math.sin(a), .055, .05, .055, 1)
with k.chat("dong"):  # mâm đồng gò, có vết búa
    k.tien("#a87a3a", [(3.62, 1.02), (3.36, .85), (3.2, .6), (3.13, .3), (3.12, 0)], 40, dau=False)
    k.tien("#7d5829", [(3.09, 0), (3.1, .3), (3.17, .61), (3.33, .87), (3.6, 1.04)], 40, dau=False)
    k.vanh("#b98c48", 0, 3.62, 0, 1.03, .022, canh=40, ngang=6)
    for r, y in ((.3, 3.135), (.6, 3.205), (.72, 3.275)):
        k.vanh("#8f6630", 0, y, 0, r, .008, canh=36, ngang=4)
with k.chat("thep"):
    k.ong(XAM, [(0, 3.1, 0), (0, 4.12, 0)], .014, 8)
    for i in range(3):
        a = i * TAU / 3
        k.ong(XAM2, [(.8 * math.cos(a), 3.34, .8 * math.sin(a)), (0, 3.85, 0)], .008, 5)
    for y, w in ((3.7, .2), (3.85, .15), (3.98, .1)):
        k.ong(XAM, [(-w, y, 0), (w, y, 0)], .007, 5)
with k.chat("cao-su"):
    D = [(.62 * math.cos(i * TAU / 9) * (1 - i * .07), .6 + i * .2, .62 * math.sin(i * TAU / 9) * (1 - i * .07)) for i in range(9)]
    k.ong("#22262a", [(.5, .5, .5)] + D + [(0, 2.5, .05), (.03, 3.1, .03)], .007, 5)
    for x, y, z in D:
        k.tru("#22262a", x, y - .025, z, .016, .018, .04, 8)
with k.o("sang"):
    k.cau(HONG, 0, 4.18, 0, .05, .07, .05, 2)
    for i, (x, y, z) in enumerate(D):
        k.cau((VANG, "#f2e6c8", XANH)[i % 3], x, y - .07, z, .024, .034, .024, 1)
with k.chat("go"):  # thùng máy thu có loa, núm vặn
    k.hop("#6d5136", .55, .3, .55, .55, .6, .4, vat=.012)
with k.chat("son"):
    k.hop("#2a2e31", .55, .42, .752, .46, .24, .012, vat=.004).hop("#b3a37c", .55, .17, .752, .46, .2, .01, vat=.004)
    with k.chi("gan"):
        for i in range(8):
            k.hop("#5a4c34", .55, .09 + i * .023, .758, .42, .007, .006, vat=.001)
        for x in (.39, .55, .71):
            with k.tai(x, .37, .758, rx=TAU / 4):
                k.tien("#c2b48c", [(0, .03), (.024, .026), (.024, 0)], 12)
        k.hop("#d0c49c", .55, .47, .759, .36, .07, .004, vat=.001).hop("#a5302a", .6, .47, .762, .006, .07, .003, vat=.0005)
k.xong(ao=.6, dam=.6, tia=8, xa=1100)

k = Khoi("manh-dia-bay")  # mảnh vỏ đĩa bay cong, mép xé, lòng trong có gân, còn bóng đèn
r2 = np.random.default_rng(4)
n, m = 16, 8
xe = [float(r2.uniform(-.07, .07)) for _ in range(n + 1)]
def diem(i, j, d=0.0):
    t = j / m * 3 + (xe[i] * 1.6 if j == 0 else 0)
    a = -.55 + 1.08 * i / n + ((r2_[j] if i in (0, n) else 0))
    r = .9 + t * .28
    lom = -.035 * math.exp(-((i - 5) ** 2 + (j - 5) ** 2 * 1.5) / 5)  # vết móp
    return (r * math.sin(a), .14 + .16 * t - .035 * t * t + lom - d, r * math.cos(a) - 1.3)
r2_ = [float(r2.uniform(-.05, .05)) for _ in range(m + 1)]
N = lambda i, j: i * (m + 1) + j
V = [diem(i, j) for i in range(n + 1) for j in range(m + 1)]
U = [diem(i, j, .03) for i in range(n + 1) for j in range(m + 1)]
F = [[N(i, j), N(i, j + 1), N(i + 1, j + 1), N(i + 1, j)] for i in range(n) for j in range(m)]
C = np.array([mau("#9aa1a5") * float(r2.uniform(.86, 1.04)) * (.45 if j == 0 or i in (0, n) else 1) for i in range(n + 1) for j in range(m + 1)])  # mép cháy sém
with k.chat("kim-loai"):
    k.them(V, F, C).them(U, [f[::-1] for f in F], "#4a4f52")
    vien = [N(i, 0) for i in range(n + 1)] + [N(n, j) for j in range(1, m + 1)] + [N(i, m) for i in range(n - 1, -1, -1)] + [N(0, j) for j in range(m - 1, 0, -1)]
    W = [V[i] for i in vien] + [U[i] for i in vien]
    q = len(vien)
    k.them(W, [[i, q + i, q + (i + 1) % q, (i + 1) % q] for i in range(q)], "#6d7274").them(W, [[(i + 1) % q, q + (i + 1) % q, q + i, i] for i in range(q)], "#6d7274")
    with k.chi("gan"):  # khe tấm và đinh tán
        for i in (5, 11):
            k.ong("#4f5558", [np.array(V[N(i, j)]) + (0, .002, 0) for j in range(m + 1)], .005, 4)
            for j in range(1, m):
                for e in (-.035, .035):
                    k.cau("#7d8487", V[N(i, j)][0] + e, V[N(i, j)][1] + .003, V[N(i, j)][2], .01, .007, .01, 1)
with k.chat("thep"):
    k.ong(XAM2, [V[N(i, m)] for i in range(0, n + 1, 2)], .016, 8)
    for x in (-.32, 0, .32):
        k.vanh(XAM2, x * 1.5, .325, 1.7 * math.cos(x * .9) - 1.36, .085, .014, rx=.12, canh=14, ngang=5)
with k.chat("cao-su"):
    for i, c in ((3, "#7a2a25"), (8, "#25282b"), (12, "#3f5a78")):  # dây điện đứt thò ra
        p = np.array(V[N(i, 0)])
        k.ong(c, [p + (0, -.02, .06), p + (.01, .0, -.05), p + (.04, .05, -.11), p + (.03, .03, -.16)], .008, 5)
with k.o("sang"):
    for q, x in enumerate((-.32, 0, .32)):
        k.cau((VANG, "#f2e6c8", XANH)[q], x * 1.5, .33, 1.7 * math.cos(x * .9) - 1.36, .075, .045, .075, 2)
k.xong(ao=.25, dam=.5, tia=8, dat=False, xa=420)

k = Khoi("hat-sao")  # hạt sao năm cánh: tinh thể vát cạnh phát sáng, nhiên liệu của đĩa bay
with k.o("sang"), k.chat("kinh"):
    R = lambda i, e: (math.sin(i * TAU / 10) * (.44 if i % 2 == 0 else .2) * e, .46 + math.cos(i * TAU / 10) * (.44 if i % 2 == 0 else .2) * e)
    for s in (1, -1):
        for i in range(10):
            a, b, c, d = R(i, 1), R(i + 1, 1), R(i, .5), R(i + 1, .5)
            c1, c2 = (("#f2c04a", "#fbe6a0"), ("#c98a24", "#eec660"))[i % 2]
            for P, m_ in (([(*a, s * .02), (*b, s * .02), (*d, s * .115), (*c, s * .115)], c1), ([(*c, s * .115), (*d, s * .115), (0, .46, s * .165)], c2)):
                k.them(P, [list(range(len(P)))[::-s]], m_)
            if s > 0:
                k.them([(*a, .02), (*a, -.02), (*b, -.02), (*b, .02)], [[0, 1, 2, 3]], "#fff0c0")
k.xong(dam=0, tia=1, dat=False)

k = Khoi("rao-go")  # một đoạn rào gỗ quanh chuồng, dài 2,6 m
with k.chat("go-tron"):
    for i, x in enumerate((-1.2, 0, 1.2)):  # cọc tròn đẽo, đầu vát, chân sẫm vì ẩm
        k.tien("#7d6448", [(-.03, .075), (.18, .07), (.6, .066), (1.04, .062), (1.1, .05), (1.13, .0)], 10, tam=(x, 0))
        k.tien("#4f3f2d", [(-.03, .078), (.1, .074), (.14, .0705)], 10, dau=False, tam=(x, 0))
with k.chat("go"):
    for j, (y, a) in enumerate(((.42, .012), (.86, -.009))):  # ván xẻ cong nhẹ, mép không đều
        n = 9
        V = []
        for i in range(n + 1):
            x = -1.35 + 2.7 * i / n
            y0 = y + a * x + .008 * math.sin(i * 1.7 + j)
            h = .065 + .006 * math.sin(i * 2.3 + j * 2)
            V += [(x, y0 - h, .058), (x, y0 - h, .092), (x, y0 + h, .092), (x, y0 + h, .058)]
        F = [[4 * i + q, 4 * i + 4 + q, 4 * i + 4 + (q + 1) % 4, 4 * i + (q + 1) % 4] for i in range(n) for q in range(4)] + [[0, 1, 2, 3], [4 * n + 3, 4 * n + 2, 4 * n + 1, 4 * n]]
        k.them(V, F, ("#8a7252", "#94795a")[j])
with k.chat("kim-loai"), k.chi("gan"):
    for x in (-1.2, 0, 1.2):
        for y in (.42, .86):
            for e in (-.025, .025):
                k.cau("#5a4a3c", x + e, y + e, .094, .009, .009, .005, 1)
k.xong(ao=.4, dam=.5, tia=8, xa=150)

xuat("dia-bay", 1.0)
