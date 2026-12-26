"""Bộ Tết và cỗ bàn: bánh chưng, bánh tét, giò chả, xôi gấc, gà cúng, mâm cơm, mâm ngũ quả, lì xì, câu đối, bàn thờ, lư đồng, pháo, bình đào, tráp cưới.

Chạy: python script-blender/do-vat-le-hoi/tet.py [tên mẫu ...]
"""
from chung import *

LA_DONG, LA_DONG2, NEP, DAU_XANH, THIT = "#4c5c2a", "#6f7636", "#a9ad62", "#d3b04e", "#9a5a44"
DONG = "#a8823c"


# ===== MÓN ĂN: hàm dựng tại (x, y, z), dùng lại trong mâm cơm và bàn thờ =====
def banh_chung(k, x, y, z, s=.19, cao=.08, ry=0.0):
    """Bánh chưng còn lá, buộc lạt; đáy ở y."""
    a = s / 2
    with k.tai(x, y + cao / 2, z, ry=ry):
        with k.chat("la-xanh", co=.4):
            k.hop(LA_DONG2, 0, 0, 0, s, cao, s, vat=.009, chia=s / 6)
            k.C[-1] = k.C[-1] * loang(k.V[-1], .03, .22)[:, None]
            for d, c in ((1, "#5a6a30"), (-1, LA_DONG)):  # hai mép lá gấp chồng
                k.them([(-a * .95, cao / 2 + .001, d * a * .95), (a * .95, cao / 2 + .001, d * a * .95), (a * .9, cao / 2 + .003, -d * a * .1), (-a * .92, cao / 2 + .003, -d * a * .04)], [[0, 1, 2, 3][::d]], c)
        with k.chat("go-tron", co=.2):
            for q in (-a * .42, a * .42):
                k.hop("#b8a66c", q, .001, 0, .005, cao + .008, s + .006, vat=.001).hop("#a8945a", 0, .0015, q, s + .006, cao + .009, .005, vat=.001)
            with k.chi("gan"):
                k.ong("#b8a66c", [(-.02, cao / 2 + .004, .01), (-.015, cao / 2 + .02, .01), (.012, cao / 2 + .021, .012), (.02, cao / 2 + .004, .01)], .002, 5)


def mieng_banh(k, A, B, C, cao=.05):
    """Miếng bánh chưng tam giác, A là tâm bánh: hai mặt cắt A-B, A-C lộ nhân đậu và thịt, cạnh B-C là vỏ nếp."""
    A, B, C = (np.array(p, float) for p in (A, B, C))
    if np.cross(np.append(B - A, 0), np.append(C - A, 0))[2] > 0:  # cho A, B, C cùng chiều nhìn từ trên
        B, C = C, B
    d3 = lambda p, h: (p[0], h, p[1])
    lop = lambda u, v: NEP if u > .84 or v < .2 or v > .8 else THIT if .08 < u < .6 and .34 < v < .68 and math.sin(u * 23 + 1) > -.5 else DAU_XANH
    with k.chat("hat", co=.12):
        k.them([d3(p, cao) for p in (A, B, C)], [[0, 1, 2]], NEP).them([d3(p, 0) for p in (A, B, C)], [[2, 1, 0]], NEP)
        k.them([d3(B, 0), d3(C, 0), d3(C, cao), d3(B, cao)], [[0, 1, 2, 3][::-1]], "#8f9850")
        for D, chieu in ((B, -1), (C, 1)):
            V, F, M, m, n = [], [], [], 9, 6
            for i in range(m):
                for j in range(n):
                    o = len(V)
                    V += [d3(A + (D - A) * u / m, cao * v / n) for u, v in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]
                    F.append([o, o + 1, o + 2, o + 3][::-chieu])
                    M += [mau(lop((i + .5) / m, (j + .5) / n)) * rng.uniform(.9, 1.1)] * 4
            k.them(V, F, np.array(M))


def dia_banh_chung(k, x, y, z, r=.135, s=.16):
    """Bánh chưng cắt tám bằng lạt, một miếng đã gắp ra mép đĩa."""
    dia_su(k, x, y, z, r)
    h = s / 2
    goc = [(h, 0), (h, h), (0, h), (-h, h), (-h, 0), (-h, -h), (0, -h), (h, -h)]
    with k.tai(x, y + .0075, z, ry=.3):
        for i in range(8):
            B, C = np.array(goc[i]), np.array(goc[(i + 1) % 8])
            d = (B + C) / np.linalg.norm(B + C) * (.0016 if i != 1 else .034)
            mieng_banh(k, d, B + d, C + d)


def khoanh(k, r, day, c, c_vo, dom=None, chat="hat"):
    """Một khoanh tròn (giò, chả, bánh tét) dựng quanh trục y, đáy ở y = 0. dom: hàm (góc, bán kính) -> màu mặt cắt."""
    R = (r, r * .94, r * .78, r * .6, r * .42, r * .22, 0)
    n = 18
    a = np.arange(n) * TAU / n
    with k.chat(chat, co=.15):
        for y, s in ((day, 1), (0, -1)):
            V = np.concatenate([np.c_[np.sin(a) * q, 0 * a + y, np.cos(a) * q] for q in R[:-1]] + [[(0, y, 0)]])
            M = np.array([mau(c_vo if j == 0 else dom(b, q / r) if dom else c) * rng.uniform(.95, 1.05) for j, q in enumerate(R[:-1]) for b in a] + [mau(dom(0, 0) if dom else c)])
            F = [[j * n + i, j * n + (i + 1) % n, j * n + n + (i + 1) % n, j * n + n + i][::s] for j in range(5) for i in range(n)] + [[5 * n + i, 5 * n + (i + 1) % n, 6 * n][::s] for i in range(n)]
            k.them(V, F, M)
        tien_tho(k, c_vo, [(0, r), (day, r)], n)


def dom_tet(b, q):
    return NEP if q > .7 else DAU_XANH if q > .34 else THIT


def dia_gio(k, x, y, z, r=.115, cha=True):
    """Đĩa giò lụa và chả quế, khoanh cắt tư xếp xoè."""
    dia_su(k, x, y, z, r)
    q = r / .115
    for x0, n, c, vo in ((-.036, 8, "#dcc3ac", "#cdab8e"), (.038, 7, "#cfa27c", "#8a4a24"))[:2 if cha else 1]:
        for i in range(n):
            with k.tai(x + x0 * q, y + .026 * q, z + (i - (n - 1) / 2) * .017 * q, rx=1.02, ry=.04 * (-1) ** i, s=q):
                khoanh(k, .034, .009, c, vo)


def dia_xoi(k, x, y, z, r=.12):
    """Xôi gấc đơm khum trên đĩa: hạt nếp đỏ cam bóng mỡ."""
    dia_su(k, x, y, z, r)
    n, m, R, H = 40, 12, r * .8, r * .5
    V, C = [], []
    for j in range(m + 1):
        t = j / m * math.pi / 2
        for i in range(n):
            a = i * TAU / n
            g = 1 + rng.uniform(-.03, .03) * math.cos(t) ** 2
            V.append((math.sin(a) * R * math.cos(t) ** .75 * g, H * math.sin(t) * g, math.cos(a) * R * math.cos(t) ** .75 * g))
            C.append(mau("#b5411c") * rng.uniform(.7, 1.2))
    with k.tai(x, y + .006, z), k.chat("hat", co=.1):
        k.them(V, [[j * n + i, j * n + (i + 1) % n, j * n + n + (i + 1) % n, j * n + n + i] for j in range(m) for i in range(n)], np.array(C))
        with k.chi("gan"):  # hạt nếp nổi lên
            for i in range(190):
                a, t = rng.uniform(0, TAU), rng.uniform(.03, 1.35)
                p = (math.sin(a) * R * math.cos(t) ** .75, H * math.sin(t), math.cos(a) * R * math.cos(t) ** .75)
                hat_nep(k, p, "#c4562a")


def hat_nep(k, p, c, L=.0062, r=.0021):
    """Một hạt nếp tám mặt, nằm nghiêng ngẫu nhiên."""
    d, e = rng.normal(size=3), rng.normal(size=3)
    d /= np.linalg.norm(d)
    e = np.cross(d, e); e /= np.linalg.norm(e)
    f, p = np.cross(d, e), np.array(p)
    k.them([p + d * L / 2, p + e * r, p + f * r, p - e * r, p - f * r, p - d * L / 2], [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 1], [5, 2, 1], [5, 3, 2], [5, 4, 3], [5, 1, 4]], mau(c) * rng.uniform(.8, 1.2))


def ga_cung(k, x, y, z, s=1.0, ry=0.0, dia=True):
    """Gà luộc cúng da vàng óng, cổ ngẩng, cánh khép, mỏ ngậm hoa hồng. Dài chừng 32 cm."""
    with k.tai(x, y, z, ry=ry, s=s):
        if dia:
            dia_su(k, 0, 0, 0, .185, .026)
        with k.tai(0, .012, 0):
            than = loft([(.075, -.135, .02, .02, .015), (.075, -.1, .055, .045, .05), (.075, -.03, .075, .06, .062), (.08, .05, .072, .06, .062), (.1, .1, .045, .045, .05)], 18, 3)
            co_ = loft([(.105, .085, .036, .035, .03), (.16, .108, .022, .02, .022), (.215, .108, .017, .017, .017), (.245, .115, .019, .017, .018), (.252, .14, .012, .011, .011), (.248, .152, .004, .004, .004)], 14, 3)
            ds = [than, co_, *doi(bau((.062, .05, -.045), (.03, .036, .055), (.5, 0, 0))), *doi(bau((.052, .03, .02), (.016, .017, .05), (-.3, -.3, 0))),
                  *doi(loft([(.074, .115, .07, .018, .018, .02), (.086, .088, .01, .02, .032, .03), (.084, .075, -.055, .014, .028, .024), (.06, .088, -.1, .007, .012, .012)], 10, 3))]
            nen = lambda V: to_mau(V, "#d9a53a", [((.0, .1, .03), (.09, .06, .12), "#e6b94e", .5), ((.06, .03, -.05), (.05, .03, .06), "#c98f2c", .5), ((0, .25, .115), (.03, .02, .04), "#d8a440", .3)], .05, .07)
            with k.chat("men"):
                hoa(k, ds, .0055, 3000, [(.08, -.14), (.08, .06), (.2, .11), (.25, .15)], to=nen, muot=5)
                for i, (py, pz, h) in enumerate(((.262, .098, .013), (.268, .11, .019), (.268, .122, .018), (.262, .134, .012))):  # mào
                    k.cau("#a5301f", 0, py + h * .2, pz, .0035, h, .009, muc=1)
                for t in (-1, 1):
                    k.cau("#a5301f", t * .006, .228, .139, .004, .011, .006, muc=1).cau("#2a1c10", t * .0165, .252, .122, .003, muc=1)
                k.ong("#c49a48", [(0, .247, .148), (0, .245, .162), (0, .24, .17)], [.007, .005, .001], 6)
                for t in (-1, 1):  # chân chặt gập, móng giấu dưới bụng
                    k.ong("#d3a03c", [(t * .05, .022, .05), (t * .045, .015, .105), (t * .03, .02, .13)], [.0085, .007, .004], 6)
            hoa_hong(k, (0, .24, .183), (0, .5, 1), .021)


def hoa_hong(k, tam_, huong, r, c="#b02a30"):
    """Bông hồng: nhiều lớp cánh khum, đài xanh."""
    tam_ = np.array(tam_, float)
    ct.bong(k, tam_, huong, r, 5, mau(c) * .85, c, rong=1.25, ngua=.45)
    for q, (s, g) in enumerate(((.78, .9), (.5, 1.7))):
        ct.bong(k, tam_ + np.array(huong) / np.linalg.norm(huong) * r * .12 * (q + 1), huong, r * s, 4, mau(c) * .7, mau(c) * 1.1, rong=1.3, ngua=g)


def dia_nem(k, x, y, z, r=.11):
    """Đĩa nem rán xếp hai tầng, vỏ rộp vàng nâu, kèm rau xà lách."""
    dia_su(k, x, y, z, r)
    with k.tai(x, y + .008, z):
        rau_xoe(k, 0, 0, 0, r * .78, 7, "#5f8a34")
        for t, n in ((0, 5), (1, 4), (2, 2)):
            for i in range(n):
                with k.tai((i - (n - 1) / 2) * .027, .017 + t * .021, rng.uniform(-.006, .006), ry=rng.uniform(-.06, .06)), k.chat("dat-nung", co=.3):
                    c = tron("#9a5a22", "#c08038", rng.uniform(0, 1))
                    k.ong(c, [(0, 0, -.046), (0, 0, -.043), (0, 0, -.02), (0, 0, .02), (0, 0, .043), (0, 0, .046)], [.006, .0115, .0135, .013, .0115, .006], 9)
                    k.C[-1] = k.C[-1] * loang(k.V[-1], .012, .3)[:, None]


def rau_xoe(k, x, y, z, r, n, c="#5f8a34", c2="#a3bf62"):
    """Lá xà lách xoè lót đĩa."""
    with k.tai(x, y, z):
        for i in range(n):
            a = i * TAU / n + rng.uniform(-.2, .2)
            ct.la(k, (math.sin(a) * r * .2, .004, math.cos(a) * r * .2), (math.sin(a), .16, math.cos(a)), r * .95, r * .75, c, c2, cong_=.05, dot=4, nhan=.12)


def bat_canh(k, x, y, z, loai="mang", r=.095):
    """Bát canh: "mang" là măng miến, "bong" là bóng bì thập cẩm."""
    bat_su(k, x, y, z, r, r * .68, nuoc="#a8803a" if loai == "mang" else "#c2a25a", day_=.8)
    with k.tai(x, y + r * .68 * .8, z), k.chat("men"):
        for i in range(16):
            a, q = i * 2.4, r * .68 * math.sqrt((i + .4) / 16)
            with k.tai(math.sin(a) * q, .001, math.cos(a) * q, ry=a * 1.7, rz=rng.uniform(-.2, .2)):
                if loai == "mang":
                    k.hop(("#c9a24e", "#b98c3a", "#8a5438")[i % 3], 0, 0, 0, .03, .007, .011, vat=.002)
                elif i % 3 == 0:
                    k.tru("#c8602a", 0, .002, 0, .011, .011, .005, 9)
                elif i % 3 == 1:
                    k.cau("#d8c48c", 0, 0, 0, .014, .006, .011, muc=1)
                else:
                    k.cau("#4f7a34", 0, .002, 0, .01, .007, .01, muc=1)
        with k.chi("gan"):
            for i in range(12):
                a, q = i * 1.9 + 1, r * .6 * math.sqrt((i + .5) / 12)
                k.tien("#5f9140", [(0, .004), (.004, .004)], 7, tam=(math.sin(a) * q, math.cos(a) * q))


def dua_hanh(k, x, y, z, r=.055, n=11):
    """Đĩa nhỏ dưa hành củ trắng hồng."""
    dia_su(k, x, y, z, r * 1.3, .014)
    with k.tai(x, y + .006, z):
        for i in range(n):
            a, q = i * 2.4, r * .8 * math.sqrt((i + .3) / n)
            cu_hanh(k, (math.sin(a) * q, .011 + (.012 if i < 3 else 0), math.cos(a) * q), rng.uniform(0, 6))


def cu_hanh(k, p, ry, r=.0125):
    with k.tai(*p, ry=ry, rz=1.2), k.chat("men"):
        k.tien(np.array([mau(c) for c in ("#cdbfa0", "#e0d6c4", "#e2c9c4", "#d9d2b4", "#a9b878")]), [(-r, r * .3), (-r * .6, r * .85), (0, r), (r * .8, r * .55), (r * 1.7, r * .2)], 9)


def doi_dua(k, x, y, z, ry=0.0, L=.235):
    with k.tai(x, y, z, ry=ry), k.chat("go-tron"):
        for s in (-1, 1):
            k.ong("#6a3a22", [(s * .005, .0035, -L / 2), (s * .0065, .0035, L / 2)], [.0022, .0038], 6)


def nai_chuoi(k, x, y, z, s=1.0, ry=0.0, n=9, c="#6d8a34", c2="#a8ac48"):
    """Nải chuối xanh ngửa như bàn tay đỡ các quả khác; quả cong ngóc lên."""
    with k.tai(x, y, z, ry=ry, s=s), k.chat("son"):
        for t in (0, 1):
            m = n - t
            for i in range(m):
                a = (i - (m - 1) / 2) * 1.9 / m
                R, h0 = .035 + .012 * t, .045 + .025 * t
                P = noi_suy([(math.sin(a) * (R + d), h0 + e, .0 + math.cos(a) * (R + d) - .06) for d, e in ((0, 0), (.035, -.012), (.085, -.006), (.125, .03), (.142, .075), (.143, .088))], 2)
                rr = np.interp(np.linspace(0, 1, len(P)), [0, .15, .35, .7, .9, 1], [.007, .011, .0185, .018, .009, .004])
                k.ong(tron(c, c2, rng.uniform(0, 1)), P, rr, 6)
                k.C[-1][-10:] = mau("#3a3020")
        k.ong("#6a7434", [(0, .035, -.075), (0, .06, -.04), (0, .075, -.03)], [.018, .026, .02], 8)


def qua_tron(k, x, y, z, r, c, cao=1.0, chat="men", cuong="#5a6a30", muc=3):
    with k.tai(x, y, z), k.chat(chat):
        k.cau(c, 0, 0, 0, r, r * cao, r, muc=max(1, muc - 1))
        k.C[-1] = k.C[-1] * loang(k.V[-1], r * .5, .09)[:, None]
        k.tru(cuong, 0, r * cao, 0, r * .05 + .001, r * .07 + .001, r * .16, 6)


def ngu_qua(k, x, y, z, s=1.0):
    """Mâm ngũ quả miền Bắc: nải chuối đỡ bưởi, thêm hồng, quất, thanh long, táo, ớt cài đỏ."""
    with k.tai(x, y, z, s=s):
        with k.chat("men"):  # đĩa bồng
            tien_tho(k, [SU, SU, LAM, SU, SU, SU, SU, LAM, SU, SU, SU], [(0, 0), (0, .085), (.008, .088), (.014, .075), (.045, .035), (.07, .04), (.085, .11), (.102, .172), (.105, .172), (.095, .14), (.09, 0)], 32)
        with k.tai(0, .085, 0):
            nai_chuoi(k, 0, .0, -.045, 1.12, n=10)
            with k.chat("da-thu", co=.3):  # bưởi còn cuống lá
                k.tien(np.array([tron("#8a9a3c", "#b8b052", t) for t in (0, .4, .8, 1, .7, .3, 0)]), [(.05, .02), (.06, .05), (.1, .078), (.14, .078), (.18, .056), (.21, .03), (.222, .008)], 24, tam=(0, .0))
            with k.chat("vo-cay"):
                k.ong("#5a5a30", [(0, .22, 0), (.004, .245, .003)], .004, 5)
            for a in (.4, 2.6, 4.4):
                ct.la(k, (0, .235, 0), (math.sin(a), .5, math.cos(a)), .075, .035, "#3f6428", "#5f8038", dot=3)
            for a, c, r, cao in ((-1.05, "#c4471c", .04, .82), (1.05, "#c4471c", .04, .82), (-2.0, "#a02a28", .038, .92), (2.0, "#a02a28", .038, .92), (3.14, "#c4471c", .04, .82)):
                qua_tron(k, math.sin(a) * .115, .05, math.cos(a) * .115 + .0, r, c, cao)
                if cao < .9:
                    for q in range(4):  # tai hồng
                        b = q * TAU / 4
                        ct.la(k, (math.sin(a) * .115, .05 + r * cao, math.cos(a) * .115), (math.sin(b), .1, math.cos(b)), .02, .014, "#6a6a38", "#7f7a48", dot=2)
            for i in range(16):
                a = i * 2.4
                R = .082 + .035 * (i % 3) / 2
                qua_tron(k, math.sin(a) * R, .098 - .022 * (i % 3), math.cos(a) * R, .0145, ("#d8781c", "#d98a24")[i % 2], .95)
            for a in (-.5, .5):  # thanh long
                with k.tai(math.sin(a) * .1, .125, math.cos(a) * .085, rz=-a * 1.2, rx=.5), k.chat("son"):
                    k.cau("#b02a56", 0, 0, 0, .034, .046, .034, muc=2)
                    for i in range(14):
                        b, h = i * 2.4, -.03 + i * .005
                        q = .034 * math.sqrt(max(.05, 1 - (h / .046) ** 2))
                        ct.la(k, (math.sin(b) * q * .9, h, math.cos(b) * q * .9), (math.sin(b) * .8, 1, math.cos(b) * .8), .028, .014, "#b8385e", "#8aa04a", dot=2, chat="son", cong_=-.1)
            for i in range(9):  # ớt chỉ thiên
                a = i * TAU / 9 + .2
                with k.chat("men"):
                    k.ong("#b3211c", [(math.sin(a) * .06, .17, math.cos(a) * .06), (math.sin(a) * .072, .195, math.cos(a) * .072), (math.sin(a) * .074, .215, math.cos(a) * .074)], [.005, .0045, .001], 5)


def mam_dong(k, x, y, z, r=.3, chan=.0):
    """Mâm đồng tròn thành thấp, lòng khắc vòng."""
    with k.tai(x, y, z), k.chat("dong"):
        c = [mau(DONG) * t for t in (.6, .7, .9, 1.1, 1.1, .9, .8, 1, .82, 1, 1, .9, 1)]
        tien_tho(k, c, [(.0, r * .86), (.006, r * .9), (.03, r * .985), (.034, r), (.036, r * .985), (.012, r * .91), (.0105, r * .88), (.0115, r * .87), (.0105, r * .85), (.0105, r * .5), (.0115, r * .49), (.0105, r * .47), (.0105, 0)], 48)
        if chan:
            k.tien(mau(DONG) * .8, [(-chan, r * .62), (-chan + .02, r * .6), (-chan * .5, r * .42), (-.0, r * .5)], 32)


# ===== LƯ ĐỒNG =====
def dinh_dong(k, x, y, z, s=1.0):
    """Đỉnh trầm ba chân, hai quai mây, nắp có con nghê."""
    with k.tai(x, y, z, s=s), k.chat("dong"):
        D, S = mau(DONG), mau("#caa04e")
        k.tien(D * .8, [(0, .115), (.012, .118), (.02, .105), (.035, .1), (.05, .108), (.058, .1)], 28)  # đế
        for i in range(3):
            a = i * TAU / 3 + math.pi / 3
            c_, s_ = math.sin(a), math.cos(a)
            k.ong(D, [(c_ * .055, .15, s_ * .055), (c_ * .078, .125, s_ * .078), (c_ * .07, .09, s_ * .07), (c_ * .08, .058, s_ * .08)], [.02, .021, .012, .016], 9)
        B = [(.12, .02), (.125, .06), (.145, .095), (.175, .108), (.205, .098), (.225, .078), (.235, .076), (.243, .09), (.252, .092), (.255, .085)]
        k.tien(np.array([D * .8, D * .85, D, S, D, D * .85, D * .7, S, S, D]), B, 32)
        k.tien(np.array([D * .8, S, D, D, S, D * .8, D]), [(.255, .082), (.262, .086), (.275, .074), (.292, .05), (.3, .03), (.306, .026), (.314, .034)], 28)
        with k.chi("gan"):  # hoa văn vòng bụng
            for i in range(24):
                a = i * TAU / 24
                k.cau(S, math.sin(a) * .108, .176, math.cos(a) * .108, .006, muc=1)
        for t in (-1, 1):  # quai uốn mây
            k.ong(S, [(t * .095, .165, 0), (t * .135, .165, 0), (t * .158, .2, 0), (t * .148, .25, 0), (t * .122, .262, 0), (t * .118, .24, 0), (t * .132, .232, 0)], [.009, .01, .0105, .01, .009, .007, .005], 8)
        # nghê ngồi trên nắp
        hoa(k, [bau((0, .335, -.008), (.022, .024, .03)), bau((0, .36, .014), (.019, .024, .017)), bau((0, .385, .024), (.02, .018, .02)), bau((0, .38, .042), (.013, .01, .012)), *doi(bau((.014, .33, .024), (.007, .02, .007))), *doi(bau((.02, .325, -.02), (.01, .015, .018))),
                *doi(bau((.014, .403, .016), (.005, .009, .004))), bau((0, .36, -.036), (.008, .028, .01), (.4, 0, 0))], .0035, 900, [(.33, -.03), (.36, .01), (.385, .05)], to=S, muot=3)


def chan_nen(k, x, y, z, s=1.0, nen=True):
    """Chân nến đồng tiện, cắm nến đỏ đang cháy."""
    with k.tai(x, y, z, s=s):
        D, S = mau(DONG), mau("#caa04e")
        with k.chat("dong"):
            P = [(0, .055), (.008, .058), (.016, .05), (.03, .03), (.05, .018), (.075, .014), (.085, .026), (.095, .014), (.13, .012), (.17, .017), (.185, .03), (.195, .016), (.215, .014), (.225, .042), (.232, .045), (.236, .04), (.232, .012)]
            k.tien(np.array([D * (.75 + .35 * (i % 3 == 1)) if i % 3 else S for i in range(len(P))]), P, 22)
        if nen:
            with k.chat("nhua"):
                k.tien("#b02a22", [(.23, .012), (.32, .011), (.325, .009), (.322, .001)], 12)
            with k.o("sang"), k.chat("nhua"):
                k.tien(np.array([mau(c) for c in ("#e07a1c", "#ffc24a", "#ffe39a", "#ffb03a")]), [(.326, .001), (.335, .006), (.348, .005), (.37, .0005)], 8)


def bat_huong(k, x, y, z, s=1.0, nhang=9):
    """Bát hương sứ men lam vẽ rồng cách điệu, cắm chân nhang đỏ và ba nén đang cháy."""
    with k.tai(x, y, z, s=s):
        with k.chat("men"):
            tien_tho(k, [SU, LAM, SU, SU, SU, LAM, LAM, SU, SU, SU], [(0, 0), (0, .06), (.012, .062), (.02, .056), (.07, .088), (.115, .094), (.123, .097), (.13, .097), (.13, .085), (.1, .08)], 32)
            with k.chi("gan"):  # rồng lượn vẽ lam quanh bụng
                a = np.linspace(-2.6, 2.6, 46)
                yy = .066 + .012 * np.sin(a * 5)
                rr = np.interp(yy, [.02, .07, .115], [.056, .088, .094]) + .0005
                k.ong(LAM, np.stack([np.sin(a) * rr, yy, np.cos(a) * rr], 1), .0035 * (1 - .5 * np.abs(a) / 2.6), 5, det=.5)
        with k.chat("dat"):
            tien_tho(k, "#7a6a58", [(.112, .083), (.116, .05), (.119, 0)], 20)
        with k.chat("go-tron"), k.chi("gan"):
            for i in range(nhang):
                a, q = i * 2.4, .045 * math.sqrt(i / nhang)
                k.ong("#a02a2a", [(math.sin(a) * q, .11, math.cos(a) * q), (math.sin(a) * q * 1.5, .16 + .02 * (i % 3), math.cos(a) * q * 1.5)], .0012, 3)
            for i in range(3):
                d = (i - 1) * .016
                k.ong("#a88a4a", [(d, .11, .02), (d * 1.6, .33 - .01 * i, .018)], .0016, 4)
                with k.o("sang"), k.chat("nhua"):
                    k.cau("#ff7a2a", d * 1.6, .331 - .01 * i, .018, .0026, muc=1)


# ===== MÔ HÌNH =====
@mau_vat("banh-chung-cat", ao=.12, dat=False)
def _(k):
    dia_banh_chung(k, 0, 0, 0)
    banh_chung(k, -.21, 0, -.06, .17, .068, .35)
    with k.chat("go-tron", co=.2):  # lạt đã tước để cắt bánh
        for i in range(3):
            k.ong("#b8a66c", [(-.1 + i * .02, .002, .16 + i * .012), (.0, .004 + i * .002, .175 + .01 * math.sin(i)), (.13, .002, .15 + i * .02)], .0018, 4, det=.5)


@mau_vat("banh-tet", ao=.12, dat=False)
def _(k):
    with k.chat("go"):
        k.hop(GO_SANG, 0, .01, 0, .46, .02, .28, vat=.006)
    for (x, z, ry, L) in ((-.04, -.075, .05, .26), (.0, .0, -.04, .2)):
        with k.tai(x, .062, z, ry=ry):
            with k.chat("la-xanh", co=.35):
                P = [(-L / 2, 0, 0), (-L / 2 + .006, 0, 0), (-L / 2 + .02, 0, 0), (-L / 4, 0, 0), (0, 0, 0), (L / 4, 0, 0), (L / 2 - .02, 0, 0), (L / 2 - .006, 0, 0), (L / 2, 0, 0)]
                k.ong(LA_DONG2, P, [.02, .034, .041, .042, .0415, .042, .041, .034, .02], 12)
                k.C[-1] = k.C[-1] * loang(k.V[-1], .03, .25)[:, None]
            with k.chat("tranh", co=.3):
                for i in range(7):
                    k.vanh("#b8a66c", (i - 3) * L / 8, 0, 0, .0425, .0016, rz=math.pi / 2, canh=18, ngang=4)
                for a in (.6, 2.4, 4.6):
                    k.ong("#b8a66c", [(-L / 2, math.sin(a) * .024, math.cos(a) * .024), (-L / 2 + .02, math.sin(a) * .043, math.cos(a) * .043), (L / 2 - .02, math.sin(a) * .043, math.cos(a) * .043), (L / 2, math.sin(a) * .024, math.cos(a) * .024)], .0015, 4)
                k.ong("#b8a66c", [(-L / 2, .0, 0), (-L / 2 - .03, .03, 0), (-L / 2 - .05, .0, .01), (-L / 2 - .02, -.01, .01), (-L / 2, .0, 0)], .0018, 4)
    for i in range(5):  # khoanh đã cắt ngả ra trước
        with k.tai(-.15 + i * .055, .026, .085, ry=.12, rx=.0):
            with k.tai(rx=math.pi / 2 - .5 - .05 * i):
                khoanh(k, .036, .017, NEP, "#8f9850", dom_tet)


@mau_vat("dia-gio-cha", ao=.1, dat=False)
def _(k):
    dia_gio(k, 0, 0, 0)
    with k.tai(-.2, .042, -.03, ry=.5):  # cây giò còn gói lá chuối
        with k.chat("la-xanh", co=.35):
            k.ong("#5f7034", [(-.1, 0, 0), (-.095, 0, 0), (-.05, 0, 0), (.05, 0, 0), (.095, 0, 0), (.1, 0, 0)], [.03, .039, .042, .042, .039, .03], 14)
            k.C[-1] = k.C[-1] * loang(k.V[-1], .025, .25)[:, None]
        with k.chat("tranh"):
            for i in range(5):
                k.vanh("#b8a66c", (i - 2) * .036, 0, 0, .0425, .0015, rz=math.pi / 2, canh=18, ngang=4)


@mau_vat("dia-xoi-gac", ao=.1, dat=False)
def _(k):
    dia_xoi(k, 0, 0, 0)


@mau_vat("ga-luoc-cung", ao=.12, dat=False)
def _(k):
    ga_cung(k, 0, 0, 0)


@mau_vat("dua-hanh", ao=.12, dat=False)
def _(k):
    with k.tai(-.1, 0, -.03):  # lọ thuỷ tinh muối dưa
        with k.chat("kinh-trong"):
            tien_tho(k, "#a9bcae", [(0, 0), (0, .055), (.01, .062), (.13, .064), (.15, .055), (.16, .047), (.172, .047)], 28)
        with k.chat("son"):
            k.tien("#a83228", [(.166, .051), (.17, .053), (.186, .053), (.19, .048)], 24)
        for i in range(44):
            a = i * 2.4
            cu_hanh(k, (math.sin(a) * .047 * math.sqrt((i % 7 + .5) / 7), .016 + i * .0026, math.cos(a) * .047 * math.sqrt((i % 7 + .5) / 7)), i * 1.3, .0115)
    dua_hanh(k, .075, 0, .03, .06, 13)


@mau_vat("hop-mut-tet", ao=.1, dat=False)
def _(k):
    R, H = .15, .045
    mon = (("#c9571e", "hat"), ("#8a5a34", "cu"), ("#d9cdb0", "dua"), ("#a8762e", "cu"), ("#3a2a20", "hat"), ("#cf9c3a", "lat"))
    with k.chat("son"):  # khay sơn mài sáu ngăn
        c = [mau(q) for q in ("#4a1612", "#7a1f18", "#8a241c", VANG, "#8a241c", "#5a1812", "#5a1812")]
        sau = lambda y, r: [(math.sin(a) * r, y, math.cos(a) * r) for a in np.arange(6) * TAU / 6]
        P = [(0, R * .92), (.006, R), (H * .85, R), (H, R * .995), (H, R * .95), (.01, R * .94), (.01, 0)]
        for (y0, r0), (y1, r1), a, b in zip(P, P[1:], c, c[1:]):
            A, B = sau(y0, max(r0, .001)), sau(y1, max(r1, .001))
            for i in range(6):
                j = (i + 1) % 6
                k.them([A[i], A[j], B[j], B[i]], [[0, 1, 2, 3]], np.array([a, a, b, b]))
        for i in range(6):
            a = i * TAU / 6
            k.hop("#7a1f18", math.sin(a) * R * .56, H * .5, math.cos(a) * R * .56, .005, H * .85, R * .76, ry=a, vat=.001)
        k.tien("#7a1f18", [(.008, R * .2), (H * .92, R * .2), (H * .92, R * .18), (.012, R * .17)], 20, dau=False)
    for i, (c, loai) in enumerate(mon):
        a0 = (i + .5) * TAU / 6
        for j in range(26 if loai == "hat" else 15):
            r_ = rng.uniform(.045, .118)
            a, y = a0 + rng.uniform(-.36, .36) * (1 - .015 / r_), .014 + j * (.0010 if loai == "hat" else .0016)
            with k.tai(math.sin(a) * r_, y, math.cos(a) * r_, ry=rng.uniform(0, 6), rx=rng.uniform(-.4, .4)), k.chat("son"):
                m = mau(c) * rng.uniform(.8, 1.15)
                if loai == "hat":
                    k.cau(m, 0, 0, 0, .0055, .0018, .0085, muc=0)
                elif loai == "dua":
                    k.ong(m, [(-.02, 0, 0), (-.007, .003, .004), (.007, 0, -.004), (.02, .003, 0)], .0036, 4, det=.35)
                elif loai == "cu":
                    k.cau(m, 0, 0, 0, .011, .0065, .008, muc=1)
                else:
                    k.hop(m, 0, 0, 0, .022, .006, .009, vat=.002)
    for j in range(9):  # ngăn giữa: ô mai
        a = j * 2.4
        with k.chat("hat", co=.1):
            k.cau("#6a3020", math.sin(a) * .013 * (j > 0), .016 + .003 * j, math.cos(a) * .013 * (j > 0), .0085, muc=1)
    # nắp dựng nghiêng phía sau, chữ Xuân vàng
    with k.tai(0, .137, -.2, rx=-.32), k.chat("son"):
        mieng(k, [(math.sin(a) * R * 1.02, math.cos(a) * R * 1.02) for a in np.arange(6) * TAU / 6], -.007, .014, "#8a241c")
        for r0, r1 in ((.93, .96), (.84, .85)):
            for i in range(6):
                a, b = i * TAU / 6, (i + 1) * TAU / 6
                k.them([(math.sin(q) * R * r, math.cos(q) * R * r, .0076) for q, r in ((a, r0), (a, r1), (b, r1), (b, r0))], [[0, 1, 2, 3][::-1]], VANG)
        chu(k, "XUÂN", 0, 0, .0076, .038, VANG, o="goc", chat="son", day=.001)
        for s in (-1, 1):
            for a in (.0, .5, 1.0, 1.5, 2.0):
                ct.bong(k, np.array([s * (.03 + .02 * a), .055 + .012 * math.sin(a * 3), .008]), (0, 0, 1), .012, 5, "#c8506a", "#e0a0a8", rong=.8, nhi=VANG)


@mau_vat("mam-com-tet", ao=.16, dat=False)
def _(k):
    mam_dong(k, 0, .06, 0, .4, .06)
    y = .071
    ga_cung(k, 0, y, -.2, .88, math.pi / 2 - .3, True)
    for i, mon in enumerate((dia_banh_chung, dia_nem, dia_gio, dia_xoi)):
        a = (-1.15, 1.15, -2.02, 2.02)[i]
        mon(k, math.sin(a) * -.255, y, -math.cos(a) * -.255 * .95, *((.112, .132) if i == 0 else (.108,)))
    bat_canh(k, -.1, y, .25, "mang", .092)
    bat_canh(k, .1, y, .25, "bong", .092)
    dua_hanh(k, -.01, y, .085, .046, 9)
    with k.tai(.0, 0, -.02):
        bat_su(k, 0, y, 0, .04, .03, nuoc="#7a3a1a", day_=.7)  # chén nước mắm ớt
        with k.chat("men"), k.chi("gan"):
            for i in range(5):
                k.tru("#b3211c", math.sin(i * 2.4) * .018, y + .0215, math.cos(i * 2.4) * .018, .0035, .0035, .002, 6)


@mau_vat("mam-ngu-qua", ao=.16, dat=False)
def _(k):
    ngu_qua(k, 0, 0, 0)


@mau_vat("bao-li-xi", ao=.06, dat=False)
def _(k):
    kieu = (("PHÚC", SON_DO), ("LỘC", "#b83026"), ("THỌ", "#9c2820"), ("TẾT", SON_DO))
    for i, (s, c) in enumerate(kieu):
        with k.tai((i - 1.5) * .035, .0025 + i * .0032, .01 * math.sin(i * 2), ry=.5 - i * .33, rx=-math.pi / 2):
            with k.chat("vai", co=.15):
                mieng(k, bo_goc(.08, .165, .004, 3), 0, .0022, c)
                mieng(k, [(-.038, .081), (-.03, .052), (0, .044), (.03, .052), (.038, .081)][::-1], .0022, .0006, mau(c) * .82)
            with k.chat("vang"):
                k.vanh(VANG, 0, -.006, .0024, .027, .0007, rx=math.pi / 2, canh=24, ngang=4)
                for t in (-1, 1):
                    k.hop(VANG, 0, t * .075 - .002, .0024, .068, .0012, .0008, vat=.0002)
                mieng(k, tron_phang(.0065, 14, 0, .048), .0024, .0012, VANG)
                chu(k, s, 0, -.006, .0024, .016, VANG, rong=.046, o="goc", chat="son", day=.0008)
    with k.tai(.135, .001, .05, ry=.4):  # tờ tiền mới lấp ló và mấy đồng xu
        for i in range(3):
            with k.tai(i * .006, i * .0008, i * .004, ry=i * .08), k.chat("vai", co=.1):
                k.hop(("#8a5a78", "#5a7a8a", "#7a8a58")[i], 0, 0, 0, .065, .0005, .14, vat=.0001)
                k.hop("#d8cdb8", 0, .0004, .03, .05, .0002, .035, vat=.00005)


@mau_vat("cau-doi-tet", ao=.2, dat=False)
def _(k):
    """Hai liễn dài 1,5 m treo tường, lưng ở z = 0."""
    ve = ("NGÀY XUÂN HẠNH PHÚC BÌNH AN ĐẾN", "NĂM MỚI VINH HOA PHÚ QUÝ VỀ")
    for s, cau_ in zip((-1, 1), ve):
        with k.tai(s * .36, 0, .012):
            f = lambda u, v: ((u - .5) * .26, 1.44 * v + .06, .012 * math.sin(v * 7 + s) * (1 - v) * .8)
            def c(u, v):
                e = min(u * .26, (1 - u) * .26, v * 1.44, (1 - v) * 1.44)
                return SON_DO if e > .012 else VANG if e > .004 else "#7a1c16"
            us = np.array([0, .03, .06, .5, .94, .97, 1])
            tam_cong(k, lambda u, v: f(float(np.interp(u, np.linspace(0, 1, 7), us)), float(np.interp(v, np.linspace(0, 1, 25), np.r_[0, .004, .009, np.linspace(.04, .96, 19), .991, .996, 1]))), 6, 24,
                     lambda u, v: c(float(np.interp(u, np.linspace(0, 1, 7), us)), float(np.interp(v, np.linspace(0, 1, 25), np.r_[0, .004, .009, np.linspace(.04, .96, 19), .991, .996, 1]))), "vai", .002, .5)
            tu = cau_.split()
            for i, w in enumerate(tu):
                v = .93 - (i + .5) * .86 / len(tu)
                chu(k, w, 0, f(.5, v)[1], f(.5, v)[2] + .003, .062, VANG, rong=.2, o="goc", chat="son", day=.002)
            with k.chat("go-tron"):
                for y, r in ((1.51, .011), (.055, .013)):
                    k.ong(GU, [(-.155, y, 0), (.155, y, 0)], r, 9)
                    for t in (-1, 1):
                        k.cau(VANG, t * .16, y, 0, r * 1.35, muc=1)
            k.ong(SON_DO, [(-.12, 1.515, 0), (0, 1.6, 0), (.12, 1.515, 0)], .003, 5)
            for t in (-1, 1):
                tua(k, t * .14, .045, 0, .13, SON_DO, .009)


def khung_anh(k, x, y, z, w, h, nam=True):
    """Ảnh thờ khung gỗ, bóng người mờ."""
    with k.tai(x, y, z, rx=-.12):
        with k.chat("go-tron"):
            k.hop(GU, 0, h / 2, 0, w, h, .02, vat=.005)
        with k.chat("son"):
            k.hop("#b9b2a2", 0, h / 2, .0095, w * .8, h * .84, .004, vat=.001)
            mieng(k, [(-w * .3, h * .09), (w * .3, h * .09), (w * .27, h * .3), (w * .1, h * .4), (-w * .1, h * .4), (-w * .27, h * .3)], .0115, .001, "#4a463f")
            mieng(k, tron_phang(w * .15, 16, 0, h * .52), .0115, .0015, "#a5937c")
            mieng(k, tron_phang(w * .165, 16, 0, h * (.56 if nam else .555), .15 if nam else -.35, math.pi - .15 if nam else math.pi + .35), .0115, .0018, "#35322d" if nam else "#6b665e")


@mau_vat("ban-tho-gia-tien", ao=.6)
def _(k):
    W, D, H = 1.75, .62, 1.12
    with k.chat("go"):  # sập thờ gỗ gụ
        k.hop(GU, 0, H - .02, 0, W, .04, D, vat=.01).hop("#3c2015", 0, H - .055, 0, W * .97, .03, D * .95, vat=.006)
        k.hop(GU, 0, H - .15, D / 2 - .035, W * .93, .16, .03, vat=.004).hop(GU, 0, H - .15, -D / 2 + .035, W * .93, .16, .03, vat=.004)
        for s in (-1, 1):
            k.hop(GU, s * (W / 2 - .06), H - .15, 0, .03, .16, D * .86, vat=.004)
            for t in (-1, 1):  # chân quỳ
                P = noi_suy([(s * (W / 2 - .09), H - .08, t * (D / 2 - .06)), (s * (W / 2 - .06), H - .3, t * (D / 2 - .045)), (s * (W / 2 - .085), .4, t * (D / 2 - .07)), (s * (W / 2 - .1), .14, t * (D / 2 - .08)), (s * (W / 2 - .065), .05, t * (D / 2 - .05)), (s * (W / 2 - .08), .0, t * (D / 2 - .06))], 3)
                k.ong("#54301f", P, np.interp(np.linspace(0, 1, len(P)), [0, .2, .6, .8, .93, 1], [.06, .062, .036, .034, .055, .04]), 8)
    with k.chat("vang"):  # diềm chạm thếp vàng
        for i in range(9):
            x = (i - 4) * W * .1
            k.ong(VANG, [(x + .06 * math.cos(q) * (1 - q / 9), H - .15 + .045 * math.sin(q) * (1 - q / 9), D / 2 - .018) for q in np.linspace(0, 7, 14)], .006, 5, det=.6)
        for y in (H - .078, H - .222):
            k.hop(VANG, 0, y, D / 2 - .019, W * .92, .006, .006, vat=.001)
    with k.chat("go"):  # yếm giữa
        mieng(k, [(-W * .42, H - .23), (W * .42, H - .23), (W * .3, H - .28), (W * .12, H - .27), (0, H - .34), (-W * .12, H - .27), (-W * .3, H - .28)], D / 2 - .05, .025, "#54301f")
        k.hop(GU, 0, H + .1, -D / 2 + .13, W * .72, .2, .22, vat=.008)  # bệ cấp sau
    y2 = H + .2
    bat_huong(k, 0, y2, -D / 2 + .13, 1.15)
    khung_anh(k, -.4, y2, -D / 2 + .1, .2, .28, True)
    khung_anh(k, .4, y2, -D / 2 + .1, .2, .28, False)
    dinh_dong(k, 0, H, .13, .72)
    for s in (-1, 1):
        chan_nen(k, s * .2, H, .16, .85)
        with k.tai(s * .74, H, -.06):  # lộc bình men lam cắm hoa
            loc_binh(k, .3)
            for i in range(9):
                a, q = i * 2.4, .03 + .035 * (i % 3)
                p = np.array([math.sin(a) * q, .42 + .05 * ((i * 2) % 3), math.cos(a) * q])
                k.ong("#4a6a30", [(0, .28, 0), tuple(p)], .0025, 4)
                ct.bong(k, p, (p[0] * 4, 1, p[2] * 4), .038, 12, "#c98a1e", "#e0b23a", rong=.42, ngua=.5, lop=2)
                ct.la(k, p * (.6, .85, .6), (math.sin(a + 1), .5, math.cos(a + 1)), .06, .025, "#3f6428", "#5f8038", dot=2)
    ngu_qua(k, -.47, H, .1, .72)
    dia_xoi(k, .4, H, .17, .085)
    banh_chung(k, .56, H, .06, .13, .055, .2); banh_chung(k, .56, H + .055, .06, .13, .055, .32)


def loc_binh(k, cao, c=SU, hv=LAM):
    """Bình sứ men lam cổ thắt: vai rộng, hai băng hoa văn."""
    s = cao / .3
    with k.tai(s=s), k.chat("men"):
        P = [(0, 0), (0, .036), (.006, .038), (.03, .034), (.08, .046), (.14, .068), (.18, .073), (.21, .062), (.235, .038), (.26, .029), (.28, .034), (.295, .047), (.3, .047), (.298, .04), (.26, .022)]
        P2 = noi_suy(P[2:13], 3)
        M = [hv if .012 > q[0] or .195 < q[0] < .212 or .288 < q[0] else tron(c, hv, .55 if .06 < q[0] < .075 else 0) for q in P2]
        tien_tho(k, [mau(c)] * 2 + [mau(m) for m in M] + [mau(c), mau(c) * .5], P[:2] + [tuple(q) for q in P2] + P[13:], 32)
        with k.chi("gan"):  # cành hoa vẽ quanh bụng
            for i in range(6):
                a0 = i * TAU / 6
                R = lambda y: np.interp(y, [.08, .14, .18, .21], [.046, .068, .073, .062]) + .0004
                q = np.linspace(0, 1, 9)
                yy, aa = .1 + .08 * q, a0 + .25 * np.sin(q * 6)
                k.ong(hv, np.stack([np.sin(aa) * R(yy), yy, np.cos(aa) * R(yy)], 1), .0011, 4, det=.5)
                for y, d in ((.12, .16), (.145, -.14), (.165, .13)):
                    a = a0 + d
                    n = np.array([math.sin(a), .15, math.cos(a)])
                    ct.bong(k, np.array([math.sin(a) * R(y), y, math.cos(a) * R(y)]), n, .011, 5, hv, "#5a78ac", rong=.9, ngua=.02, dot=1)


@mau_vat("bo-lu-dong", ao=.2)
def _(k):
    with k.chat("go"):
        k.hop(GU, 0, .015, 0, .78, .03, .28, vat=.008)
        for s in (-1, 1):
            for t in (-1, 1):
                k.hop("#3c2015", s * .34, -.0, t * .1, .05, .03, .05, vat=.006)
    dinh_dong(k, 0, .03, 0, 1.0)
    for s in (-1, 1):
        chan_nen(k, s * .28, .03, .02, 1.15)
    gian(k, y=(0, .45))


@mau_vat("phao-day", ao=.12, dat=False)
def _(k):
    """Dây pháo treo, đầu dây ở y = 1,7, quả pháo to ở cuối."""
    n = 150
    with k.chat("go-tron"):
        k.ong(TRE, [(-.12, 1.68, 0), (.12, 1.68, 0)], .009, 7)
    k.ong(SON_DO, [(-.1, 1.685, 0), (0, 1.76, 0), (.1, 1.685, 0)], .0025, 4)
    k.ong("#8a8478", [(0, 1.68, 0), (.004, 1.2, 0), (0, .7, 0), (0, .28, 0)], .005, 5)
    with k.chat("vai", co=.1):
        for i in range(n):
            a, y = i * 2.39996, 1.6 - i * 1.28 / n
            d = np.array([math.sin(a), -.75 + rng.uniform(-.25, .25), math.cos(a)])
            d /= np.linalg.norm(d)
            p = np.array([d[0] * .012, y, d[2] * .012])
            L = rng.uniform(.062, .072)
            k.ong(mau(SON_DO) * rng.uniform(.8, 1.15), [p, p + d * L * .06, p + d * L * .94, p + d * L], [.007, .0095, .0095, .007], 6)
        k.tien(np.array([mau(c) for c in (VANG, SON_DO, SON_DO, VANG, VANG, SON_DO, SON_DO, VANG)]), [(.1, .034), (.108, .036), (.165, .036), (.166, .0365), (.184, .0365), (.185, .036), (.27, .036), (.28, .03)], 20)
    k.ong("#8a8478", [(0, .1, 0), (.01, .06, 0), (0, .02, .01)], .003, 4)


@mau_vat("binh-dao-tet", ao=.35, dam=.5)
def _(k):
    loc_binh(k, .46)
    g = np.random.default_rng(3)
    ngon = []

    def canh_dao(p, h, L, r, bac):
        P = [np.array(p, float)]
        h = np.array(h, float)
        for i in range(5):
            h = h / np.linalg.norm(h) + g.normal(0, .2, 3) * (.7, .35, .7) + (0, .06, 0)
            P.append(P[-1] + h / np.linalg.norm(h) * L / 5)
        with k.chat("vo-cay", co=.3):
            k.ong("#5a4236", P, np.linspace(r, r * .4, 6), 6 if bac < 2 else 4)
        for i in range(1, 6):
            if bac < 2:
                for _ in range(2 if bac else 1):
                    canh_dao(P[i], (P[i] - P[i - 1]) / np.linalg.norm(P[i] - P[i - 1]) + g.normal(0, .75, 3) * (1, .5, 1), L * g.uniform(.36, .54), r * .5, bac + 1)
            ngon.extend([(P[i] + g.normal(0, .006, 3), bac) for _ in range(1)])
    for h in ((-.35, 1, .1), (.4, 1, .1), (.0, 1, -.25)):
        canh_dao((h[0] * .03, .4, h[2] * .03), h, .85, .013, 0)
    for i, (p, b) in enumerate(ngon):
        if p[1] < .55:
            continue
        h = g.normal(size=3) + (0, .3, 0)
        if i % 4 == 3:
            with k.chat("son"):
                k.cau("#c25a78", *p, .008, .011, .008, muc=1)
        else:
            ct.bong(k, p, h, g.uniform(.022, .029), 5, "#c4486c", "#e2a2b0", rong=.95, ngua=.25, lop=1, dot=1 if i % 3 else 2, nhi="#d8a63a" if i % 3 == 0 else None)
        if i % 5 == 0:
            ct.la(k, p, h * (1, .5, 1) + (0, .8, 0), .035, .012, "#6f9040", "#a0b45a", dot=2)
    # thiệp chúc và bao lì xì treo cành
    for x, y, z in ((-.17, .86, .12), (.2, .78, .14), (.02, .95, .2)):
        with k.tai(x, y, z, ry=x * 2):
            k.ong(VANG, [(0, .06, 0), (0, 0, 0)], .001, 3)
            with k.chat("vai", co=.2):
                k.hop(SON_DO, 0, -.045, 0, .045, .09, .003, vat=.001)
            with k.chat("vang"):
                mieng(k, tron_phang(.013, 14, 0, -.045), .0015, .0008, VANG)
            tua(k, 0, -.09, 0, .045, VANG, .004)


@mau_vat("trap-cuoi", ao=.2, dat=False)
def _(k):
    """Tráp ăn hỏi: mâm son có chân, tháp trầu cau và cánh phượng, ruy băng nơ đỏ."""
    with k.chat("son"):
        c = [mau(q) for q in ("#7a1f18", "#8a241c", VANG, "#8a241c", "#8a241c", VANG, "#a82c22", "#8a241c", "#8a241c")]
        tien_tho(k, c, [(0, .12), (.015, .125), (.02, .12), (.06, .075), (.085, .1), (.09, .2), (.13, .215), (.13, .205), (.1, .19)], 40)
        tien_tho(k, "#8a241c", [(.1, .195), (.1, 0)], 40)
    for t in range(6):  # lá trầu têm xếp vòng, mỗi tầng nhỏ dần
        n, R, y = 18 - t * 2, .165 - t * .022, .115 + t * .05
        for i in range(n):
            a = (i + .5 * (t % 2)) * TAU / n
            ct.la(k, (math.sin(a) * R, y, math.cos(a) * R), (math.sin(a) * .5, 1, math.cos(a) * .5), .075, .055, "#33591f", "#5c8434", cong_=.25, dot=3, long=.25)
        with k.chat("men"):
            for i in range(n):
                a = (i + .5 * (t % 2) + .5) * TAU / n
                qua = (math.sin(a) * (R + .012), y - .003, math.cos(a) * (R + .012))
                k.cau(tron("#6a8a3a", "#93a050", rng.uniform(0, 1)), *qua, .0165, .021, .0165, muc=1)
    with k.chat("la-xanh"):
        k.tien("#3f6428", [(.1, .16), (.4, .035), (.44, .01)], 14)
    for i in range(7):
        a = i * TAU / 7
        hoa_hong(k, (math.sin(a) * .035 * (i > 0), .44 + .012 * (i == 0), math.cos(a) * .035 * (i > 0)), (math.sin(a) * .7 * (i > 0), 1, math.cos(a) * .7 * (i > 0)), .034)
    with k.tai(0, .11, .21, rx=-.1), k.chat("vai", co=.3):  # nơ
        for s in (-1, 1):
            tam_cong(k, lambda u, v: (s * (.01 + .085 * math.sin(u * math.pi) ** .8 * 1), (v - .5) * .05 * (.35 + math.sin(u * math.pi)) + .012 * math.sin(u * 3.1), .012 + .028 * math.sin(u * TAU)), 10, 3, SON_DO, "vai", .001, .3)
            tam_cong(k, lambda u, v: (s * (.008 + .05 * u + (v - .5) * .028), -.0 - .12 * u, .012 + .008 * math.sin(u * 5)), 6, 2, "#8a241c", "vai", .001, .3)
        k.cau(SON_DO, 0, 0, .018, .014, .017, .012, muc=1)


chay("dl-tet", goc_nhon=50)
