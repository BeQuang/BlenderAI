"""Cây cối, hoa, cỏ, đá. Xuất cay-coi.glb. Game tự cho lá đung đưa theo gió."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cay_that import *

don_canh()
mac_dinh(nau="vo-cay", be="tranh", vang="tranh", xam="da", xanh_la="la-xanh")


def _cau_nhan(m):
    from thu_vien import _cau
    return _cau(m)


# ===== CÂY LỚN (đa, nhãn): 3 dáng =====
DANG = [
    [((0, 3.35, 0), (1.35, 1.1, 1.3)), ((1.0, 2.65, .5), (.95, .75, .9)), ((-1.0, 2.8, -.35), (1.0, .8, .95)), ((.1, 2.6, -1.05), (.85, .7, .8)), ((-.3, 2.55, 1.0), (.85, .65, .8))],
    [((.2, 3.6, 0), (1.1, 1.0, 1.1)), ((.95, 2.8, -.3), (.95, .8, .9)), ((-.8, 2.95, .5), (1.0, .85, .95)), ((-.35, 2.35, -.9), (.8, .6, .75))],
    [((-.1, 3.2, .1), (1.5, .95, 1.45)), ((1.15, 2.7, .3), (.8, .65, .8)), ((-1.2, 2.75, .2), (.85, .7, .85)), ((.2, 2.5, 1.15), (.8, .6, .75)), ((0, 2.6, -1.15), (.85, .65, .8))],
]
KIEU = [(TAN, VO_XAM, ("#ccd6bc", "#fff6d4")), (LA_KEP, VO, ("#d4d8b8", "#fff4c8")), (NHO, VO_XAM, ("#c8d4bc", "#f8f8d8"))]
for i, (dang, (loai, vo, sac)) in enumerate(zip(DANG, KIEU)):
    k = bat_dau(f"cay-{i + 1}")
    cay(k, [[(0, -.12, 0), (.07, .5, .03), (-.05, 1.15, 0), (.03, 1.9, .02)], [(0, -.12, 0), (-.06, .6, .04), (.08, 1.3, -.03), (.02, 2.1, 0)], [(0, -.12, 0), (.1, .45, -.03), (-.02, 1.05, .05), (-.1, 1.7, 0)]][i],
        [.27, .2, .17, .13], dang, loai, 230, .62, vo, re=5 + i % 2, re_dai=.5, ho=.45, sac=sac)
    xong(k, xa=560)

# ===== DỪA =====
k = bat_dau("dua")
dua(k, [(0, -.03, 0), (.12, 1.2, 0), (.34, 3.2, .04), (.48, 5.45, 0)], [.2, .15, .125, .115], 17, 2.75, 30, .66, qua=8)
xong(k, xa=520)

# ===== TRE =====
k = bat_dau("tre")
tre(k, 20, .85, 7.3, 2.3, 26, .85)
xong(k, xa=600)

# ===== CHUỐI =====


def tau_chuoi(k, goc, a, dai, rong, nang, ru, kho=False):
    """Lá chuối: gân giữa to, phiến rách từng mảnh theo gân ngang, mép rủ."""
    h, ng = np.array([math.cos(a), 0, math.sin(a)]), np.array([-math.sin(a), 0, math.cos(a)])
    m = 11
    t = np.linspace(0, 1, m + 1)
    th = nang - ru * t ** 1.3
    S = np.asarray(goc, float) + np.r_[np.zeros((1, 3)), np.cumsum((h * np.cos(th)[:, None] + UP * np.sin(th)[:, None])[:-1] * dai / m, 0)]
    c, c2 = ("#7c6238", "#a88c58") if kho else ("#4d7a30", "#86a24a")
    ong(k, "#a8b06a" if not kho else c, S[::2], [.035, .022, .006], 5, 5, "#8fa050", chat="son", xa=False)
    for ben in (-1, 1):
        V, F, C, N, U = [], [], [], [], []
        xe = 0.0
        for i in range(1, m):
            if g.random() < .38:
                xe = g.uniform(.1, .35)  # mảnh rách rủ thấp hơn mảnh kề
            s = g.uniform(.86, 1.12)
            for q, e in ((i, .06 if xe else 0), (i + 1, 0)):
                w = rong / 2 * math.sin(math.pi * min(.985, .13 + .87 * q / (m + .3))) ** .55
                p = S[q] + (S[min(m, q + 1)] - S[q - 1]) * e
                for r, r2 in ((0, 0), (.55, .06), (1, .3 + xe)):
                    V.append(p + ng * ben * w * r + UP * w * (.16 * r - r2 * r))
                    C.append(tron(c, c2, .2 + .5 * r) * s)
                    N.append(UP + ng * ben * r * .5 + h * .2)
                    U.append((r * .5, q / m * 1.5))
            j = len(V) - 6
            f = [[j, j + 1, j + 4, j + 3], [j + 1, j + 2, j + 5, j + 4]]
            F += f if ben > 0 else [x[::-1] for x in f]
            xe *= .5
        with k.chat("la-xanh"), ban_gan(k):
            k.them(V, F, np.array(C), dv(N), uv=np.array(U) / k.S)
    i, w = [0, 4, 8, 11], np.array([.06, .5, .42, .04])[:, None] * rong
    with k.chi("xa"), k.chat("la-xanh"):
        k.them(np.stack([S[i] - ng * w - UP * w * .4, S[i], S[i] + ng * w - UP * w * .4], 1).reshape(-1, 3), [[3 * j + m, 3 * j + m + 1, 3 * j + m + 4, 3 * j + m + 3] for j in range(3) for m in (0, 1)], tron(c, c2, np.tile([.6, .1, .6], 4)))


k = bat_dau("chuoi")
for x, z, s in ((0, 0, 1), (.62, .35, .74), (-.48, .5, .52)):
    with k.tai(x, 0, z, ry=x * 5, s=s):
        ong(k, "#8a7d4c", [(0, -.02, 0), (.01, .9, 0), (.03, 1.75, 0)], [.17, .135, .085], 10, 7, "#93a052", chat="vai", nut=.03)
        for i in range(4):  # bẹ khô ôm thân
            a = i * 2.4
            la(k, (math.cos(a) * .13, 1.35 - i * .25, math.sin(a) * .13), (math.cos(a) * .35, -1, math.sin(a) * .35), .55, .13, "#7a5f3a", "#a58a58", .05, 2, chat="tranh", len_=(math.cos(a), .2, math.sin(a)))
        for i in range(9):
            tau_chuoi(k, (.03, 1.68, 0), i * 2.39996, 1.35 if i else 1.1, .48, .35 + .12 * i, 1.55 - .04 * i, i == 0)
        if s == 1:
            ong(k, "#7a8a45", [(.02, 1.7, 0), (.26, 1.93, .13), (.46, 1.7, .23), (.5, 1.05, .25)], [.04, .035, .028, .016], 6, 9, chat="son")
            for r in range(5):
                for i in range(10):
                    a, R = i * TAU / 10 + r * .3, .10 - r * .008
                    c_, s_ = math.cos(a), math.sin(a)
                    q = np.array([.485, 1.56 - r * .1, .245])
                    ong(k, "#93a13c", [q + (c_ * .02, 0, s_ * .02), q + (c_ * R, -.01, s_ * R), q + (c_ * R * 1.25, .085, s_ * R * 1.25)], [.012, .021, .006], 5, 3, "#b8b04a", chat="son", xa=False)
            with k.chat("son"):
                k.tien("#5e2338", [(.84, .006), (.9, .05), (.99, .062), (1.08, .02)], 9, tam=(.5, .25))
xong(k, xa=620)

# ===== ĐÀO, MAI =====


def hoa_nam_canh(k, ngon, loai, sac, mai):
    """Hoa đậu đều dọc cành: từng bông năm cánh tròn, nụ xen kẽ, ít lộc non. Thẻ ảnh hoa nhỏ chỉ để lấp phía sau."""
    c, c2, nhi = ("#d99a12", "#f3cc3c", "#a8641a") if mai else ("#d8809a", "#f4ccd6", "#a83a56")
    V, F, C, N = [], [], [], []
    for i, (p, d) in enumerate(ngon):
        for lan in range(2 if i % 3 else 1):
            h = dv(d * .5 + g.normal(0, .75, 3) + UP * .35)
            q = p + h * g.uniform(.015, .04) + (g.normal(0, .035, 3) if lan else 0)
            u = dv(np.cross(h, (.3, .2, 1))); v = np.cross(h, u)
            r, khum, xo, dam_ = g.uniform(.062, .08), g.uniform(.15, .5), g.uniform(0, 1.2), g.uniform(.88, 1.08)
            for m in range(5):
                a = m * TAU / 5 + xo
                e = u * math.cos(a) + v * math.sin(a); b = np.cross(h, e)
                o = len(V)
                V += [q + e * r * .08, q + (e * .55 + b * .42 + h * khum * .6) * r, q + (e * .98 + b * .24 + h * khum * .75) * r, q + (e * .98 - b * .24 + h * khum * .75) * r, q + (e * .55 - b * .42 + h * khum * .6) * r]
                F.append([o, o + 4, o + 3, o + 2, o + 1])
                C += [mau(c) * dam_ * .85, tron(c, c2, .7) * dam_, mau(c2) * dam_, mau(c2) * dam_, tron(c, c2, .7) * dam_]
                N += [h + e * .3] * 5
            o = len(V)  # nhị nhô giữa bông
            V += [q + h * r * .32] + [q + (u * math.cos(a) + v * math.sin(a)) * r * .2 + h * r * .1 for a in np.arange(3) * TAU / 3]
            F += [[o, o + 1, o + 2], [o, o + 2, o + 3], [o, o + 3, o + 1]]
            C += [mau(nhi)] * 4
            N += [h] * 4
    with k.chat("la-xanh"), k.chi("gan"):  # chất lá hiện cả hai mặt nên chỉ cần một lượt cánh
        k.them(V, F, np.array(C), N)
    chon = ngon[1::3]
    n = len(chon)
    Q = np.array([p for p, _ in chon]) + g.normal(0, .02, (n, 3))
    the(k, Q, dv(Q - (0, 1.4, 0)) * .5 + g.normal(0, .55, (n, 3)) + UP * .2, g.uniform(.2, .28, n), loai, nhuom(sac, n) * g.uniform(.85, 1.05, (n, 1)), (0, 1.0, 0))
    with k.chat("la-xanh"), k.chi("gan"):  # lộc non
        for p, d in ngon[::4]:
            k.la("#7a5a30" if mai else "#5f7a34", p, dv(d + g.normal(0, .6, 3) + UP * .6), .1, .035, "#93a048", .2, dot=2)
    with k.chi("xa"), k.chat("phang"):  # bản xa: đốm hoa rải theo cành, không thành khối tròn
        for p, d in ngon:
            h = dv(d * .5 + g.normal(0, .6, 3) + UP * .5)
            u = dv(np.cross(h, (.3, .2, 1))) * .062; v = np.cross(h, u)
            P_ = [p - u - v, p + u - v, p + u + v, p - u + v]
            k.them(P_, [[0, 1, 2, 3]], tron(c, c2, g.uniform(.3, 1)), [h] * 4)


for ten, loai, sac, vo in (("dao", DAO, ("#f4dcdc", "#ffffff"), "#4c3a30"), ("mai", MAI, ("#f4e4c8", "#ffffff"), "#54463a")):
    k = bat_dau(ten)
    P = ong(k, vo, [(0, -.06, 0), (.09, .3, .04), (-.08, .72, 0), (.06, 1.15, -.04), (.0, 1.6, 0), (.04, 2.05, .02)], [.15, .11, .095, .075, .05, .02], 9, 15, song=goc_re(4, .8, .06, .08), nut=.08)
    re_noi(k, .1, .28, 4, vo, .16)
    ngon = []
    for i in range(12):
        y = .72 + i * .098
        L = 1.12 - i * .055
        d = np.array([math.cos(i * 2.39996), 0, math.sin(i * 2.39996)])
        b = np.array([-d[2], 0, d[0]]) * g.uniform(-.2, .2)
        goc = P[int(np.argmin(np.abs(P[:, 1] - y)))]
        E = ong(k, vo, [goc, goc + d * L * .35 + UP * .12 + b, goc + d * L * .66 + UP * .42 - b, goc + d * L * .93 + UP * .8], [.045 - i * .002, .032, .02, .006], 6, 7, "#6b5142", nut=.12)
        for m in range(3, 8):
            ngon.append((E[m], d))
            e = E[m] + dv(d * .3 + g.normal(0, .8, 3) + UP * .35) * g.uniform(.2, .36)
            ong(k, "#5d4638", [E[m], (E[m] + e) / 2 + g.normal(0, .02, 3), e], [.012, .009, .003], 4, 2, xa=False)
            ngon += [(e, d), (e * .5 + E[m] * .5, d)]
    hoa_nam_canh(k, ngon, loai, sac, ten == "mai")
    a, R = np.arange(34) * 2.39996, .25 * np.sqrt(np.arange(34)) * .8 + .15  # cánh hoa rụng
    with ban_gan(k):
        for x, z, b in zip(np.cos(a) * R, np.sin(a) * R, a):
            u = np.array([math.cos(b * 3), 0, math.sin(b * 3)]) * .028
            w = np.array([-u[2], 0, u[0]]) * .8
            p = np.array([x, .02, z])
            k.them([p - u, p + w + UP * .006, p + u, p - w + UP * .006], [[0, 1, 2, 3]], loai[2], [UP] * 4)
    xong(k, xa=1500)

# ===== BỤI, LÁ DONG, LÚA, CỎ, HOA =====
for i, sac in enumerate((("#c4d4b8", "#fffadc"), ("#b8ccb4", "#eef4d4"))):
    k = bat_dau(f"bui-{i + 1}")
    for a in range(9):
        d = np.array([math.cos(a * 2.4), 0, math.sin(a * 2.4)])
        ong(k, "#5d4c3a", [(d[0] * .04, -.05, d[2] * .04), d * .22 + UP * .3, d * .4 + UP * .62], [.02, .014, .005], 4, 2, xa=False)
    tan(k, (0, .42, 0), (.6, .5, .56), NHO if i == 0 else TAN, 110, .36, sac, (.1, .1, 0), 8, -.6, muc=2)
    tan(k, (.48, .28, .16), (.4, .34, .38), NHO if i == 0 else TAN, 60, .32, sac, (.1, .1, 0), 6, -.6, muc=2)
    if i:  # bụi hoa
        D = np.array([d for d in huong_cau(46) if d[1] > -.15])
        Q = D * (.62, .5, .58) * g.uniform(.86, 1.02, (len(D), 1)) + (.12, .42, .04)
        the(k, Q, D + g.normal(0, .4, D.shape), g.uniform(.2, .3, len(D)), DAO, nhuom(("#ff9ab8", "#ffc4d4"), len(D)) * 1.2, (.1, .2, 0))
        with k.chi("xa"), k.chat("phang"):
            for q in Q[::3]:
                k.cau("#c96484", *q, .09, .07, .09, muc=1)
    xong(k, xa=240)

k = bat_dau("la-dong")
for i in range(13):
    a, h = i * 2.39996, .3 + i % 4 * .12
    d = np.array([math.cos(a), 0, math.sin(a)])
    P = ong(k, "#5c7a3a", [d * .02 - UP * .01, d * .07 + UP * h * .6, d * .15 + UP * h], [.012, .009, .006], 4, 3, "#7d9450", chat="son")
    la(k, P[-1], d + UP * g.uniform(.6, 1.1), g.uniform(.52, .68), .24, "#2c5526", "#6c9446", .62, 5, .03, .12)
xong(k, xa=230)

k = bat_dau("lua-xanh"); chum_lua(k, 30, .72, False); xong(k, ao=.4)
k = bat_dau("lua-chin"); chum_lua(k, 26, .78, True, 8); xong(k, ao=.4)

for i, (n, cao) in enumerate(((22, .2), (28, .23), (34, .26))):
    k = bat_dau(f"co-{i + 1}")
    a = np.arange(n) * 2.39996
    goc = np.stack([np.cos(a), 0 * a, np.sin(a)], 1) * (.09 * np.sqrt(np.arange(n) / n))[:, None] - UP * .02
    co(k, goc, a + g.normal(0, .5, n), cao * g.uniform(.45, 1.1, n), g.uniform(.1, .55, n), .011 + .002 * i, "#46602a", ("#8fa04c", "#a3a65a", "#7f9a44")[i], 2, g.uniform(.1, .5, n))
    xong(k, ao=.2)

# cúc trắng, cúc vàng, hoa mười giờ, dã quỳ cam: mỗi mẫu một khóm bốn bông
HOA = (("#e9e6da", "#ffffff", "#d9a21e", 13, .042, .2), ("#d99a14", "#f4c838", "#8a4f1a", 14, .042, .24), ("#b4558c", "#e2a0c8", "#e0b63c", 8, .042, .5), ("#c84a22", "#ec7c3e", "#5c3418", 11, .045, .28))
for i, (c, c2, nhi, so, r, rong) in enumerate(HOA):
    k = bat_dau(f"hoa-{i + 1}")
    n = 12
    a = np.arange(n) * 2.39996
    co(k, np.stack([np.cos(a), 0 * a, np.sin(a)], 1) * .035, a, g.uniform(.1, .2, n), .35, .02, "#3f5f28", "#7f9a48", 2, .5)
    for j in range(4):
        a = j * 2.39996 + 1
        x, z, h = math.cos(a) * .11 * math.sqrt(j), math.sin(a) * .11 * math.sqrt(j), .22 + j % 3 * .06
        ong(k, "#56713a", [(x * .3, 0, z * .3), (x * .8, h * .6, z * .8), (x, h, z)], [.004, .003, .003], 3, 2, chat="son")
        for q in range(2):
            la(k, (x * .7, h * (.3 + .25 * q), z * .7), (math.cos(a + q * 3), .7, math.sin(a + q * 3)), .075, .028, "#456628", "#7f9a48", .3, 2)
        bong(k, np.array([x, h, z]), (x * 2.5 + .1, 1, z * 2.5 + .25), r * g.uniform(.9, 1.1), so, c, c2, rong * 1.3, .22, nhi=nhi, dot=1 if so > 10 else 2)
    xong(k, ao=.2, xa=190)

# ===== SEN =====
k = bat_dau("la-sen")
for x, z, r in ((0, 0, .55), (.95, .35, .42), (.25, .95, .36), (-.75, .55, .46)):
    n = 26  # số gân toả từ rốn lá; mép lượn sóng, một khe chữ V
    a = np.linspace(.07, TAU - .07, n) + x * 3
    V, C = [(x, -.004, z)], [mau("#8f9f62")]
    for t, y in ((.12, .0), (.5, .008), (.86, .018), (1, .03)):
        for j, b in enumerate(a):
            q = r * t * (1 - .035 * (j % 2) * (t == 1)) * (1 + .03 * math.sin(b * 3))
            V.append((x + math.cos(b) * q, y + t ** 3 * .018 * math.sin(b * 5 + x), z + math.sin(b) * q))
            C.append(tron("#38623a", "#6b8f4c", t * .55 + .4 * (j % 2 == 0) - .1) * (1.3 if t == .12 else 1) if t < 1 else mau("#8a8c4a"))
    F = [[0, j + 2, j + 1] for j in range(n - 1)] + [[1 + q * n + j, 2 + q * n + j, 2 + q * n + n + j, 1 + q * n + n + j] for q in range(3) for j in range(n - 1)]
    with k.chat("la-xanh", co=.6):
        k.them(V, F, np.array(C), [UP] * len(V))
xong(k, ao=.2)

k = bat_dau("hoa-sen")
ong(k, "#5d7a42", [(0, -.6, 0), (.03, -.1, 0), (0, .42, 0)], [.013, .012, .011], 6, 4, chat="son")
for lop, (n, ng, L, W) in enumerate(((8, 1.12, .27, .18), (8, .74, .29, .19), (7, .4, .27, .17), (5, .2, .21, .13))):
    for i in range(n):
        a = i * TAU / n + lop * .42 + g.uniform(-.06, .06)
        d = np.array([math.cos(a) * math.sin(ng), math.cos(ng), math.sin(a) * math.sin(ng)])
        # cánh khum lòng thuyền, trắng ở gốc, hồng dần ra ngọn
        la(k, (d[0] * .02, .42, d[2] * .02), d, L, W, "#f3e4dc", "#d4688c", .28, 5, 0, .30, "thuon", dv((-d[0] * .3, 1, -d[2] * .3)), "vai", (math.cos(a), .2, math.sin(a)), .42)
with k.chat("son"):
    k.tien("#b9b04e", [(.42, .022), (.46, .04), (.495, .05), (.5, .046)], 12)
    with ban_gan(k):
        for i in range(8):
            k.cau("#8a8038", math.cos(i * 2.4) * .013 * math.sqrt(i), .5, math.sin(i * 2.4) * .013 * math.sqrt(i), .006, muc=1)
V = np.concatenate([[(math.cos(a) * .03, .43, math.sin(a) * .03), (math.cos(a) * r, .5, math.sin(a) * r), (math.cos(a + .12) * r, .505, math.sin(a + .12) * r)] for a, r in zip(np.arange(40) * TAU / 40, g.uniform(.06, .08, 40))])
with k.chat("la-xanh"), ban_gan(k):
    k.them(V, np.arange(120).reshape(-1, 3), "#e0b84a", np.tile(UP, (120, 1)))
xong(k, ao=.3, dat=False, xa=260)

# ===== ĐÁ, ĐỐNG RƠM =====
for i, (P_co, y) in enumerate((((.6, .42, .5), .18), ((.45, .55, .42), .18), ((.8, .36, .6), .18))):
    k = bat_dau(f"da-{i + 1}")
    da(k, P_co, (0, y, 0), 9 + i)
    xong(k, ao=.6, goc_nhon=30, xa=240)

# giữ nguyên dãy ngẫu nhiên cho đống rơm và núi ở dưới
s = rng.bit_generator.state
s["state"]["state"] = 296790094204928545282276872605471220355
rng.bit_generator.state = s

k = Khoi("dong-rom")
k.tien("#c99b3a", [(0, 1.25), (.5, 1.42), (1.2, 1.3), (1.9, .85), (2.4, .3), (2.55, .08)], 22, nep=.04, so_nep=7)
k.tru("#7b5030", 0, 2.6, 0, .05, .06, .9, 7)
for i in range(420):
    y = rng.uniform(0, 1) ** 1.1 * 2.35
    R = np.interp(y, [0, .5, 1.2, 1.9, 2.4], [1.27, 1.44, 1.32, .87, .32])
    a = rng.uniform(0, TAU)
    d = np.array([math.cos(a), 0, math.sin(a)])
    k.la("#d9ad45", d * R + (0, y, 0), d * rng.uniform(.2, .7) + (rng.normal(0, .4), -1, rng.normal(0, .4)), .42, .04, "#ffe28a", -.1, dot=2, phap=d + (0, .5, 0), len_=d)
k.xong(ao=.6, dam=.4, tia=12)
# ===== NÚI ĐÁ VÔI ngoài khơi =====
for i, ds in enumerate(([(0, 0, 9, 30), (9, 3, 7, 20), (-9, -2, 6, 15)], [(0, 0, 12, 20), (13, 2, 7, 27), (-10, 3, 8, 12), (22, 0, 5, 10)], [(0, 0, 8, 36), (-8, 2, 7, 18)])):
    k = Khoi(f"nui-{i + 1}")
    P, F = _cau_nhan(4)
    for x, z, r, h in ds:
        n = sum(np.sin(P @ rng.normal(0, 1, 3) * f + rng.uniform(0, 6)) / f for f in (2.5, 4, 6, 9, 14, 20))
        soc = np.sin(np.arctan2(P[:, 0], P[:, 2]) * 9 + n * 4) * .05 * (1 - np.abs(P[:, 1]))
        V = P * (1 + .16 * n + soc)[:, None] * (r, h, r * .8) + (x, 0, z)
        V[:, 1] = np.maximum(V[:, 1], -2)
        doc = P[:, 1] * 1.3 + n * .5 + rng.uniform(-.12, .12, len(P))
        # cây bám từng đám trên ngọn và trong khe, vách đứng trơ đá có vệt nước đen chảy dọc
        dam_ = np.sin(P @ (9, 5, 3) + n * 7) + np.sin(P @ (-4, 7, 11) + 1.7)
        doc = np.clip((doc - .42 + dam_ * .2 - soc * 3) * 2.6, 0, 1)
        vet = np.clip(np.sin(np.arctan2(P[:, 0], P[:, 2]) * 23 + n * 6) * 1.6 - .5, 0, 1) * .4
        A = tron("#8b887c", "#b9b3a2", np.clip(.5 + n, 0, 1)) * (1 - vet[:, None])
        X = tron("#33502a", "#5a7038", np.clip(.5 + dam_ * .3, 0, 1))
        with k.chat("da", co=max(r, h * .5) * .9):  # vân đá theo cỡ núi, không lặp lấm tấm
            C = A * (1 - doc[:, None]) + X * doc[:, None]
            with k.chi("gan"):
                k.them(V, F, C)
            with k.chi("xa"):  # không có ảnh đá nên hạ màu cho khớp bản gần
                k.them(V, F, C * .74)
    k.xong(ao=8, dam=.6, tia=12, dat=False, goc_nhon=60, xa=630)
xuat("cay-coi", 1.15)
