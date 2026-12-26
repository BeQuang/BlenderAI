"""Đường Lên Mây: các bậc bay (lá sen, nón, mây, trống, cầu tre, bánh chưng), mâm quay, trạm nghỉ, đảo mây trên đỉnh, Cân Đẩu Vân.

Mặt đứng của mọi bậc nằm ở y = 0. Chạy: python3 duong_may.py  rồi  python3 dong_goi.py
"""
from nhe import *
import con_vat
from thu_vien import _cau as khoi_cau

don_canh()
mac_dinh(nau="go-tron", trang="hat", be="hat", xanh_la="la-xanh")
SEN, SEN2, HONG, NON, NON2, TRE, TRE2, DO, VANG, KEM = "#4f9a4a", "#2f7038", "#f08fb0", "#efdca6", "#c9a765", "#b9a24a", "#8f7a30", "#c0282c", "#f2b92e", "#fff6e4"
rng2 = np.random.default_rng(5)


def may(k, r, day, n=9, tg=4800, tg_xa=700, san=None):
    """Đám mây đỡ mặt đứng ở y = 0: trong bán kính san thì phẳng, ngoài đó búp mây trồi lên ôm mép; đáy phẳng ngả xám."""
    thuy = [((0, -day * .5, 0), (r * .8, day * .5, r * .8))]
    for i in range(n):
        a, s = i * TAU / n + rng2.random() * .3, r * (.30 + rng2.random() * .11)
        thuy.append(((r * .74 * math.cos(a), -day * (.42 + .16 * rng2.random()), r * .74 * math.sin(a)), (s, day * (.34 + .16 * rng2.random()), s)))

    def ep(V):
        tran = -.03 if san is None else -.1 + np.clip((np.hypot(V[:, 0], V[:, 2]) - san) / (r * .1), 0, 1) * (.1 + day * .16)
        du = np.maximum(V[:, 1] - (tran - .05), 0)
        return np.where(du > 0, tran - .05 + .05 * np.tanh(du / .25), V[:, 1])
    con_vat.may_bong(k, thuy, tg, tg_xa, r * .021, -day * .8, None, n, 13, ep)


def bong_sen(k, x, y, z, s=1.0, c="#c98a9c", ng="#9c4a66"):
    """Hoa sen nở: ba lớp cánh khum hai mặt, gương sen giữa."""
    with k.chat("vai", co=.5):
        for lop, (n, dai, ngua) in enumerate(((8, .34, .95), (7, .31, .55), (5, .26, .25))):
            for i in range(n):
                a = (i + lop * .5) * TAU / n
                d = (math.cos(a) * math.sin(ngua), math.cos(ngua), math.sin(a) * math.sin(ngua))
                p = (x + .05 * s * math.cos(a), y, z + .05 * s * math.sin(a))
                k.la(c, p, d, dai * s, .15 * s, ng, -.35, dot=4)
    with k.chat("son"):
        k.tien("#a8a04a", [(y + .02 * s, .02 * s), (y + .1 * s, .06 * s), (y + .11 * s, .001)], 9, tam=(x, z), dau=False)


def hai_lop(k, V, F, c, day=.006, **kw):
    """Tấm mỏng thấy cả hai phía."""
    V = np.asarray(V, float)
    k.them(V, F, c, **kw).them(V - (0, day, 0), [f[::-1] for f in F], c, **kw)


k = Khoi("bac-sen")  # lá sen r = 1,7: mép lượn, rốn lá trũng, gân toả, cuống có gai
n, rr = 48, [.02, .2, .5, .85, 1.2, 1.5, 1.7]
V, C = [], []
for i, r in enumerate(rr):
    t = r / 1.7
    for j in range(n):
        a = j * TAU / n
        gan = max(0, math.cos(a * 12)) ** 6
        y = -.05 * (1 - t) ** 3 - .012 * (1 - gan) * t + .07 * t ** 5 * math.sin(a * 5 + .6) * (1 - .3 * math.sin(a * 2)) - .02
        V.append((r * (1 + .025 * t ** 4 * math.sin(a * 9)) * math.sin(a), y, r * (1 + .025 * t ** 4 * math.sin(a * 9)) * math.cos(a)))
        C.append(tron("#4c7040", "#94a868", .55 * gan * (1 - .5 * t) + .12 * (1 - t)) * (1 - .1 * math.sin(a * 3 + r * 4)) if t < .97 else mau("#7d8248"))
F = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j][::-1] for i in range(len(rr) - 1) for j in range(n)]
F = [f[::-1] for f in F]
with k.chat("son"):
    hai_lop(k, V, F, np.array(C), .012)
    k.ong("#5f7a48", [(0, -.07, 0), (.08, -.6, 0), (.02, -1.2, .06), (-.05, -1.66, .1)], [.055, .05, .045, .03], 9)
    for j in range(12):  # gân nổi mặt dưới
        a = j * TAU / 12
        k.ong("#7d9458", [(.05 * math.sin(a), -.1, .05 * math.cos(a)), (.85 * math.sin(a), -.05, .85 * math.cos(a)), (1.5 * math.sin(a), -.035, 1.5 * math.cos(a))], [.03, .02, .006], 5)
bong_sen(k, 1.3, .02, 0, 1.0)
k.xong(dam=.2, tia=16, dat=False)

k = Khoi("bac-non")  # nón lá úp ngược thành đĩa, r = 1,1: vành tre, lá xếp múi, đường khâu
with k.chi("gan"):
    with k.chat("tranh"):
        n = 64
        vong = [(-.76, .012), (-.5, .42), (-.25, .78), (-.03, 1.1)]
        for lech, c, dao in ((0, "#c9b98c", 1), (.022, "#b8a878", -1)):
            V = np.array([(r * math.sin(j * TAU / n), y + lech, r * math.cos(j * TAU / n)) for y, r in vong for j in range(n)])
            C = np.array([mau(c) * (.8 + .2 * (j % 4 > 0) + .06 * math.sin(j * 2.7)) for _ in vong for j in range(n)])
            uv = [(j * 7 / n, r * 1.2) for _, r in vong for j in range(n)]
            k.them(V, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j][::dao] for i in range(3) for j in range(n)], C, uv=uv, vong=7)
    with k.chat("go-tron"):
        for i in range(12):  # vành tre lộ trong lòng nón
            t = (i + 1) / 12
            k.vanh("#a8854a", 0, -.735 + .705 * t, 0, 1.09 * t, .009, canh=32, ngang=4)
        k.vanh("#a8854a", 0, -.02, 0, 1.105, .022, canh=32, ngang=6)
        k.tien("#c9b98c", [(-.79, .001), (-.78, .04), (-.74, .06)], 10, dau=False)
    with k.chat("vai"):  # quai lụa bản mỏng
        for dz in (.035, -.035):
            k.ong("#8f2f35", [(-1.02, -.05, dz), (-.75, -.62, dz), (-.42, -1.16, dz * .8), (0, -1.4, dz * .5), (.42, -1.16, dz * .8), (.75, -.62, dz), (1.02, -.05, dz)], .03, 6, det=.3)
with k.chi("xa"):
    with k.chat("tranh"):
        k.tien("#c9b98c", [(-.76, .012), (-.03, 1.1), (0, 1.12), (-.02, 1.08), (-.70, .02)], 16, dau=False)
    with k.chat("vai"):
        k.ong("#8f2f35", [(-1.02, -.05, 0), (-.42, -1.16, 0), (0, -1.4, 0), (.42, -1.16, 0), (1.02, -.05, 0)], .025, 4)
k.xong(dam=.2, tia=16, dat=False)

k = Khoi("bac-may")  # mây tan, r = 1,6
may(k, 1.47, 1.22, tg=2600, tg_xa=600)
con_vat.may_sach(k, k.xong(ao=.4, dam=.15, tia=1, dat=False, xa=600))

k = Khoi("bac-trong")  # trống bật, r = 1,35: tang gỗ mít ghép, mặt da trâu, đinh tre
with k.chat("go-tron"):
    n, vong = 40, [(-1.3, .97), (-1.12, 1.14), (-.85, 1.28), (-.55, 1.34), (-.28, 1.31), (-.08, 1.24)]
    V = [(r * math.sin(j * TAU / n), y, r * math.cos(j * TAU / n)) for y, r in vong for j in range(n)]
    C = np.array([mau("#7d2a22") * (.78 + .22 * ((j // 2) * 7 % 5) / 4) for _ in vong for j in range(n)])
    k.them(V, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(5) for j in range(n)], C)
with k.chat("vua-min"):  # da bịt trùm xuống tang
    k.tien(np.array([mau(q) for q in ("#a08660", "#a88e68", "#bda680", "#c4ae88", "#cdb996", "#b39a72", "#b39a72")]), [(-.2, 1.296), (-.1, 1.265), (-.02, 1.225), (-.003, 1.18), (.002, .55), (.004, .52), (.006, .001)], 32, dau=False)
    k.tien("#a88e68", [(-1.31, .001), (-1.31, .95), (-1.2, 1.09)], 32, dau=False)
with k.chat("go-tron"):
    for i in range(36):  # đinh tre
        a = i * TAU / 36
        for y, r in ((-.15, 1.285), (-1.215, 1.085)):
            k.hop("#b59a62", r * math.sin(a), y, r * math.cos(a), .028, .028, .07, ry=a, vat=.004)
with k.chat("dong"):
    for i in range(4):  # khuyên đồng
        with k.tai(ry=i * math.pi / 2 + .4):
            k.cau("#a8823e", 0, -.6, 1.335, .07, .07, .025, 2)
            with k.tai(0, -.68, 1.365, rx=math.pi / 2):
                k.vanh("#a8823e", 0, 0, 0, .08, .013, canh=14, ngang=6)
k.xong(dam=.2, tia=16, dat=False)

k = Khoi("bac-tre")  # cầu tre dọc trục z, 6 x 0,9 m: thân tre có đốt, bó dây trên đà ngang
for i in range(5):
    x = -.38 + i * .19
    r0 = .088 + .008 * (i % 2)
    z, P, R_, C = -3.0, [], [], []
    while z < 2.98:  # mỗi đốt phồng ở mắt
        d = min(.42 + .05 * ((i * 3 + len(P)) % 4), 3 - z)
        for dz, h in ((0, 1.0), (.03, .95), (d - .03, .95)):
            P.append((x + .012 * math.sin(z * 1.4 + i), -.1 + .008 * math.sin(z + i * 2), z + dz)); R_.append(r0 * h)
        z += d
    P.append((P[-1][0], P[-1][1], 3)); R_.append(r0)
    with k.chat("go-tron"):
        k.ong(mau("#a8975a") * (.85 + .1 * (i % 3)), P, R_, 7)
        for s in (-1, 1):  # ruột ống ở đầu
            k.ong("#3a2d1a", [(P[0][0] if s < 0 else P[-1][0], -.1, s * 2.99), (P[0][0] if s < 0 else P[-1][0], -.1, s * 3.002)], r0 * .72, 7)
with k.chat("go-tron"):
    for z in (-2.5, -.85, .85, 2.5):
        k.ong("#8a7a45", [(-.49, -.235, z), (.49, -.235, z)], .055, 8)
with k.chat("vai"):
    for z in (-2.5, -.85, .85, 2.5):
        for i in range(5):
            x = -.38 + i * .19
            for q in (-.025, .025):
                k.ong("#7a6238", [(x - .1, -.2, z + q), (x - .085, -.05, z + q), (x, .004, z + q), (x + .085, -.05, z + q), (x + .1, -.2, z + q)], .012, 5)
k.xong(dam=.2, tia=16, dat=False)

k = Khoi("bac-banh")  # bánh chưng bay 2,8 m: lá dong gói lớp, gân lá, lạt giang buộc
with k.chat("son"):
    LA_ = "#4a6a3a"
    k.hop(LA_, 0, -.42, 0, 2.76, .8, 2.76, vat=.07)
    for i in range(6):  # các lá gói phủ mặt, mép lệch nhau
        k.hop(mau(LA_) * (.8 + .09 * (i % 4)), -1.15 + i * .46, -.018 - .004 * (i % 2), 0, .5, .02, 2.77, vat=.006, ry=.012 * (-1) ** i)
    for a in range(4):
        with k.tai(0, 0, 0, ry=a * math.pi / 2):
            k.them([(-1.36, -.8, 1.392), (1.36, -.8, 1.392), (.0, -.12, 1.396)], [[0, 1, 2]], mau(LA_) * .82)  # nếp gấp phong bì
            k.them([(-1.36, -.04, 1.39), (-1.36, -.8, 1.39), (-.05, -.1, 1.394)], [[0, 1, 2]], mau(LA_) * 1.12)
            with k.chi("gan"):
                for i in range(7):
                    k.ong(mau(LA_) * 1.35, [(-1.2 + i * .4, -.78, 1.395), (-1.05 + i * .35, -.08, 1.395)], .006, 4)
    with k.chi("gan"):
        for i in range(11):
            k.ong(mau(LA_) * 1.3, [(-1.27 + i * .254, -.005, -1.36), (-1.27 + i * .254, -.005, 1.36)], .009, 4)
with k.chat("go-tron"):
    for s in (-1, 1):  # lạt: dải mỏng ôm quanh bánh
        for ry in (0, math.pi / 2):
            with k.tai(ry=ry):
                k.hop("#b8a86a", s * .5, .004, 0, .07, .014, 2.8, vat=.003).hop("#b8a86a", s * .5, -.83, 0, .07, .014, 2.8, vat=.003)
                for q in (-1, 1):
                    k.hop("#b8a86a", s * .5, -.413, q * 1.4, .07, .84, .012, vat=.003)
    k.ong("#b8a86a", [(.5, .02, .5), (.62, .05, .58), (.8, .03, .56)], .025, 6, det=.3).ong("#b8a86a", [(.5, .02, .5), (.56, .06, .66), (.52, .03, .84)], .025, 6, det=.3)
for s in (-1, 1):
    k.cau("#ffffff", s * 1.0, -.97, 0, .7, .3, .8, 2)
k.xong(dam=.25, tia=16, dat=False)

k = Khoi("bac-mam")  # mâm quay sơn mài, r = 3,6, cẩn hoa sen đồng
with k.chat("son"):
    k.tien("#6d1f1a", [(-.3, 3.2), (-.24, 3.34), (-.12, 3.5), (-.06, 3.6), (.0, 3.6), (.02, 3.56), (.02, 3.5), (-.01, 3.46), (-.012, .001)], 40, dau=False)
    k.tien("#3a1614", [(-.3, .001), (-.3, 3.2)], 40, dau=False)
    k.tien("#2b1512", [(-.009, 2.7), (-.0085, .001)], 40, dau=False)
with k.chat("vang"):
    for r in (3.35, 2.72):
        k.tien("#a8823e", [(-.011, r), (-.003, r - .01), (-.003, r - .05), (-.011, r - .06)], 40, dau=False)
    for i in range(12):  # cánh sen cẩn quanh trụ
        with k.tai(0, 0, 0, ry=i * TAU / 12):
            for (r0, r1, w) in ((.8, 1.75, .2), (1.55, 2.5, .26)) if i % 2 else ((.8, 2.1, .24),):
                P = [(w * math.sin(math.pi * t ** .8), -.003, r0 + (r1 - r0) * t) for t in np.linspace(0, 1, 8)]
                P += [(-x, y, z) for x, y, z in P[-2:0:-1]]
                Q = [(x * .72, y, r0 + (r1 - r0) * (.1 + .78 * (z - r0) / (r1 - r0))) for x, y, z in P]
                m = len(P)
                k.them(P + Q, [[j, (j + 1) % m, m + (j + 1) % m, m + j][::-1] for j in range(m)], "#a8823e")
    k.tien("#a8823e", [(-.01, .5), (.03, .5), (.06, .42), (.12, .3), (.3, .2), (.55, .17), (.66, .24), (.7, .26), (.75, .22), (.85, .2), (1.05, .3), (1.2, .28), (1.32, .16), (1.36, .07), (1.4, .03), (1.401, .001)], 16, dau=False)
k.xong(dam=.2, tia=16, dat=False)
k = Khoi("thanh-quet")  # thanh quét dài 3,5 m dọc +z: cây gỗ sơn son, đai đồng, đầu bọc nệm vải
with k.chat("son"):
    k.ong("#7d2620", [(0, .38, .3), (0, .38, 3.25)], .13, 12)
    for i in range(6):  # khoang thếp giữa các đai
        k.ong("#b08a3e" if i % 2 else "#5a1c18", [(0, .38, .52 + i * .46), (0, .38, .72 + i * .46)], .134, 12)
with k.chat("dong"):
    for i in range(7):
        k.ong("#a8823e", [(0, .38, .32 + i * .46), (0, .38, .345 + i * .46), (0, .38, .385 + i * .46), (0, .38, .41 + i * .46)], [.14, .165, .165, .14], 12)
with k.chat("vai"):
    n, m = 32, 9
    V = [(math.sin(j * TAU / n) * r, .38 + math.cos(j * TAU / n) * r, 3.5 - .24 * math.cos(i * math.pi / (m - 1))) for i in range(m) for j in range(n) for r in [max(.002, .235 * math.sin(i * math.pi / (m - 1)) ** .7 * (1 - .07 * (j % 4 == 0)))]]
    k.them(V, [[i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n] for i in range(m - 1) for j in range(n)], np.array([mau("#b08a3e") * (.6 if j % 4 == 0 else 1) for i in range(m) for j in range(n)]))
k.xong(dam=.1, tia=16, dat=False)

k = Khoi("tram-may")  # trạm nghỉ 5 m: mây lớn, sàn đá lát, hai cọc đèn lồng
may(k, 2.76, 2.0, n=11, san=2.42)
with k.chat("da"):
    k.tien("#a39d90", [(-.1, 2.3), (-.02, 2.3), (.0, 2.27), (.0, .62)], 28, dau=False)
    k.tien("#8d877a", [(.002, .6), (.003, .001)], 28, dau=False)
with k.chat("vua-min"), k.chi("gan"):  # mạch đá
    for i in range(12):
        with k.tai(ry=i * TAU / 12):
            k.hop("#6b665c", 0, -.001, 1.45, .022, .006, 1.64, vat=.001)
    for r in (.61, 1.4):
        k.tien("#6b665c", [(.0025, r + .012), (.0026, r - .012)], 28, dau=False)
with k.chat("go-tron"):
    for sx in (-1, 1):
        k.ong("#5f3b24", [(sx * 2.1, 0, 0), (sx * 2.1, 2.62, 0)], [.07, .055], 9)
        k.tien("#5f3b24", [(0, .16), (.08, .16), (.12, .1), (.14, .07)], 9, tam=(sx * 2.1, 0))
        k.ong("#5f3b24", [(sx * 2.14, 2.5, 0), (sx * 1.95, 2.68, 0), (sx * 1.6, 2.72, 0)], [.045, .04, .03], 7)
for sx in (-1, 1):  # đèn lồng vải lụa có nan
    with k.o("sang"), k.chat("vai"):
        k.tien("#c8553c", [(2.0, .13), (2.06, .22), (2.17, .285), (2.3, .3), (2.43, .285), (2.54, .22), (2.6, .13)], 16, nep=.0, tam=(sx * 1.6, 0), dau=False)
    with k.chat("go-tron"):
        k.tru("#8a6a34", sx * 1.6, 2.615, 0, .13, .14, .04, 10).tru("#8a6a34", sx * 1.6, 1.985, 0, .14, .13, .04, 10)
        k.ong("#4a3a2a", [(sx * 1.6, 2.72, 0), (sx * 1.6, 2.63, 0)], .008, 5)
        with k.chi("gan"):
            for i in range(12):
                a = i * TAU / 12
                k.ong("#8a3a28", [(sx * 1.6 + r * math.sin(a), y, r * math.cos(a)) for y, r in ((2.0, .133), (2.06, .223), (2.17, .288), (2.3, .303), (2.43, .288), (2.54, .223), (2.6, .133))], .005, 4)
    with k.chat("vai"):
        k.tien("#b08a3e", [(1.7, .035), (1.88, .022), (1.92, .03), (1.96, .015)], 8, tam=(sx * 1.6, 0))
con_vat.may_sach(k, k.xong(dam=.2, tia=16, dat=False, xa=1300))

k = Khoi("dinh-may")  # đảo mây trên đỉnh, r = 9: thảm cỏ, sân đá, bụi hoa
may(k, 9.4, 5.5, n=14, san=8.3)
with k.chat("co"):
    k.tien("#6f8a48", [(-.3, 8.15), (-.05, 8.2), (.01, 8.0), (.02, 4.7)], 40, dau=False)
with k.chat("gach-san"):
    k.tien("#b5ab98", [(.035, 4.6), (.036, .001)], 40, dau=False)
with k.chat("da"):
    k.tien("#a39d90", [(.0, 4.85), (.1, 4.83), (.12, 4.78), (.12, 4.62), (.1, 4.58), (.03, 4.56)], 40, dau=False)
for i in range(9):
    a = i * TAU / 9 + .2
    x, z = 6.9 * math.cos(a), 6.9 * math.sin(a)
    with k.chi("gan"):
        with k.chat("la-xanh"):
            for j in range(34):
                b, e = rng2.uniform(0, TAU), rng2.uniform(.25, 1.35)
                k.la(mau("#42602f") * rng2.uniform(.75, 1.2), (x + .2 * math.cos(b), .02, z + .2 * math.sin(b)), (math.cos(b) * math.sin(e), math.cos(e), math.sin(b) * math.sin(e)), rng2.uniform(.55, .85), .16, "#7d9a50", .35, dot=2)
        with k.chat("vai", co=.4):
            for j in range(11):
                b, e = rng2.uniform(0, TAU), rng2.uniform(.1, 1.1)
                p = np.array([x + .62 * math.cos(b) * math.sin(e), .08 + .68 * math.cos(e), z + .62 * math.sin(b) * math.sin(e)])
                for q in range(5):
                    c = q * TAU / 5
                    k.la("#b8607c" if i % 2 else "#d2a8b0", p, (math.cos(c), .5, math.sin(c)), .12, .1, "#e0c4c8", .2, dot=1)
    with k.chi("xa"), k.chat("son"):
        k.cau("#5a7a40", x, .3, z, .62, .42, .62, 1)
        for j in range(4):
            k.cau("#b8607c" if i % 2 else "#d2a8b0", x + .35 * math.cos(j * 1.57), .58, z + .35 * math.sin(j * 1.57), .16, .1, .16, 0)
con_vat.may_sach(k, k.xong(dam=.2, tia=16, dat=False, xa=2200))

k = Khoi("can-dau-van")  # Cân Đẩu Vân: mây vàng cưỡi được, mũi hướng +z
with k.o("mau"):
    k.cau("#ffffff", 0, .1, 0, .95, .32, 1.35, 3)
    for x, z, r in ((-.6, .6, .5), (.6, .55, .5), (-.75, -.3, .55), (.75, -.35, .55), (0, 1.05, .5), (-.35, -1.0, .5), (.38, -1.05, .48)):
        k.cau("#ffffff", x, .06, z, r, .3, r, 2)
    for s in (-1, 1):
        P = [(s * (.2 + .32 * t * math.cos(5 * t)), .1, -1.5 - .9 * t) for t in np.linspace(0, 1, 8)]
        k.ong("#ffffff", P, list(np.linspace(.3, .05, 8)), 8)
k.xong(dam=.12, tia=1, dat=False)
xuat("duong-may", 1.4)
