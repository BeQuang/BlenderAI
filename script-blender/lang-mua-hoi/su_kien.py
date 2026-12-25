"""Đồ cho các chuyện dọc đường: đĩa bay, đèn trời, bó hoa, chùm bóng bay, hoa gắn xe cưới, vịt con, ngọn lửa, giếng nước nhỏ.

Chạy: python3 su_kien.py  rồi  python3 dong_goi.py
"""
from con_vat import *
import cay_that as ct

def vua_bao(k, lo, hi):
    """Nắn từng phía quanh gốc cho vừa hộp bao mà game đang dùng (chỉ xê dịch vài phần trăm)."""
    co = np.concatenate([V for V, d in zip(k.V, k.D) if d[5] != "xa"])
    a, b = co.min(0), co.max(0)
    for V in k.V:
        for i in range(3):
            am = lo[i] / a[i] if lo[i] < -.005 and a[i] < -.005 else 1
            V[:, i] *= np.where(V[:, i] < 0, am, hi[i] / b[i])


don_canh()
mac_dinh(nau="go-tron", xam="kim-loai", xanh_la="la-xanh")
TRANG, HONG, HONG2, VANG, LA, DO, XAM = "#ece4d6", "#d9929f", "#b04a62", "#cf9a3a", "#4a6a36", "#a3242a", "#8d949c"

def long_xu(k, G, H, dai, rong, c, toe=.18, ru=.3, hat_=1, tam_=None):
    """Lông xù may viền: mỗi điểm gốc G, hướng H là một túm dẹt vót nhọn; chân túm tối, ngọn sáng. c: một màu hoặc danh sách màu.

    tam_: các túm quay mặt ra xa điểm này (game không vẽ mặt sau); bỏ trống thì quay lung tung."""
    r_, G, H = np.random.default_rng(hat_), np.asarray(G, float), np.asarray(H, float)
    n = len(G)
    d = H / np.linalg.norm(H, axis=1, keepdims=True) + r_.normal(0, toe, (n, 3))
    ng = np.cross(d, r_.normal(0, 1, (n, 3)))
    if tam_ is not None:
        ng = np.cross(d, G - np.asarray(tam_, float)) + r_.normal(0, .12, (n, 3)) * np.linalg.norm(G - tam_, axis=1, keepdims=True)
    ng /= np.linalg.norm(ng, axis=1, keepdims=True) + 1e-9
    L, w = (dai * r_.uniform(.7, 1.12, n))[:, None], (rong * r_.uniform(.6, 1.1, n))[:, None] / 2
    roi = np.array([0, 1.0, 0]) * L * ru
    m, t = G + d * L * .5 - roi * .28, G + d * L - roi
    V = np.stack([G - ng * w * .8, G + ng * w * .8, m + ng * w, m - ng * w, t], 1).reshape(-1, 3)
    F = [f for i in range(0, 5 * n, 5) for f in ([i, i + 1, i + 2, i + 3], [i + 3, i + 2, i + 4])]
    ds = np.stack([mau(q) for q in ([c] if isinstance(c, str) else c)])
    C = np.repeat(ds[r_.integers(0, len(ds), n)] * r_.uniform(.82, 1.08, (n, 1)), 5, 0) * np.tile([.62, .62, .9, .9, 1.05], n)[:, None]
    l1, w1 = L[:, 0], w[:, 0]
    uv = np.stack([np.stack([-w1, w1, w1, -w1, w1 * 0], 1), np.stack([l1 * 0, l1 * 0, l1 / 2, l1 / 2, l1], 1)], -1).reshape(-1, 2)
    with k.chat("long"):
        k.them(V, F, C, uv=uv)


def bong_hoa(k, tam_, huong, r, c, c2, lop=3):
    """Hoa hồng: nhiều lớp cánh khum chồng nhau, lõi cuộn."""
    h = np.array(huong, float); h /= np.linalg.norm(h)
    with k.chat("la-xanh"):  # đế nụ, để không nhìn xuyên qua kẽ cánh
        k.cau(mau(c2) * .8, *(np.array(tam_) + h * r * .1), r * .5, r * .42, r * .5, 1)
    for q in range(lop):
        ct.bong(k, np.array(tam_) + h * r * .22 * q, h + (.04 * q, 0, .03), r * (1 - .24 * q), 6 - q, c2 if q > lop - 2 else c, c, rong=.95, ngua=.25 + .42 * q)


def no_lua(k, x, y, z, s, c, ry=0.0, duoi_=True):
    """Nơ lụa: hai quai phồng, nút thắt, hai đuôi chẻ."""
    with k.tai(x, y, z, ry=ry, s=s), k.chat("vai", co=.5):
        for b in (1, -1):
            T = np.linspace(0, TAU, 17)
            tim = np.stack([b * (.26 - .26 * np.cos(T)), .0 + .13 * np.sin(T) * (1 - .35 * np.cos(T)), 0 * T], 1)
            V = np.concatenate([tim + (0, .02, w) for w in (-.09, -.03, .03, .09)])
            w = np.repeat(np.array([-.09, -.03, .03, .09]), 17) * np.tile(.35 + .65 * np.sin(T / 2), 4)
            V[:, 2] = w
            F = [[j * 17 + i, j * 17 + i + 1, (j + 1) * 17 + i + 1, (j + 1) * 17 + i] for j in range(3) for i in range(16)]
            k.them(V, F, c); k.them(V, [f[::-1] for f in F], mau(c) * .8)
            if duoi_:
                D = [(b * .02, 0, 0), (b * .16, -.16, .05), (b * .22, -.34, .03), (b * .34, -.55, .06)]
                V = np.array([(px + e * .07 * (.5 + t), py, pz) for t, (px, py, pz) in zip((0, .4, .8, 1), D) for e in (-1, 1)])
                f = [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(3)]
                k.them(V, f, c); k.them(V, [q[::-1] for q in f], c)
        k.cau(c, 0, .0, 0, .055, .065, .07, 1)


k = Khoi("dia-bay")  # rộng 9 m, bụng ở y = 0
with k.chat("thep"):
    m = 32
    HINH = [(0, 1.2), (.3, 2.35), (.62, 3.3), (.92, 4.12), (1.08, 4.42), (1.16, 4.47), (1.24, 4.47), (1.32, 4.42), (1.52, 4.05), (1.74, 3.1), (1.93, 2.25), (2.05, 1.7)]
    q = np.arange(m) * TAU / m
    V = np.concatenate([np.stack([np.sin(q) * R_, 0 * q + y, np.cos(q) * R_], 1) for y, R_ in HINH])
    C = np.tile(mau("#9aa0a6"), (len(V), 1)) * loang(V, 3, .1)[:, None]
    k.them(V, [[j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i] for j in range(len(HINH) - 1) for i in range(m)], C)
with k.chat("kim-loai"):  # mạch ghép tấm, đinh tán, hốc thông gió
    for i in range(16):
        a = i * TAU / 16
        k.ong("#4d5359", [(math.sin(a) * R_ * 1.001, y + .008, math.cos(a) * R_ * 1.001) for y, R_ in HINH[7:]], .014, 4)
        k.ong("#4d5359", [(math.sin(a) * R_ * 1.001, y - .008, math.cos(a) * R_ * 1.001) for y, R_ in HINH[:5]], .014, 4)
    for R_, y in ((3.1, 1.745), (3.3, .615)):
        k.vanh("#4d5359", 0, y, 0, R_, .016, canh=40, ngang=4)
    k.vanh("#3c4248", 0, 1.2, 0, 4.47, .1, canh=40, ngang=7)
    for i in range(24):
        with k.tai(ry=i * TAU / 24):
            hop_nhe(k, "#5c636a", 0, 1.2, 4.52, .3, .13, .12)
    for i in range(8):
        with k.tai(ry=i * TAU / 8 + .2):
            for j in range(3):
                hop_nhe(k, "#33383d", 0, 1.68 + j * .07, 3.32 - j * .29, .5, .03, .12, rx=.22)
    k.tien("#5c636a", [(-.12, 1.0), (-.12, 1.25), (.02, 1.36), (.02, 1.2)], 32, dau=False)
    k.tien("#5c636a", [(2.0, 1.86), (2.06, 1.88), (2.12, 1.76), (2.1, 1.68)], 32, dau=False)
    with k.chi("gan"):
        for i in range(40):
            a = i * TAU / 40
            k.cau("#b0b4b8", 4.2 * math.cos(a), 1.46, 4.2 * math.sin(a), .032, muc=0)
with k.o("sang"):
    with k.chat("kinh"):
        k.tien("#8fc9bd", [(2.08, 1.7), (2.35, 1.66), (2.7, 1.47), (3.0, 1.15), (3.22, .78), (3.36, .36), (3.4, .02)], 32)
    with k.chat("nhua"):
        k.tru("#b8e6d8", 0, -.16, 0, .98, .98, .06, 28)
        for i in range(12):
            a = i * TAU / 12
            k.cau(("#d9b050", "#c9607f", "#6fa8c4")[i % 3], 3.5 * math.cos(a), .68, 3.5 * math.sin(a), .19, .13, .19, 2)
with k.chat("kim-loai"):
    for i in range(12):
        a = i * TAU / 12
        k.vanh("#3c4248", 3.5 * math.cos(a), .69, 3.5 * math.sin(a), .2, .035, rx=0, canh=12, ngang=5)
    for i in range(6):  # khung vòm kính
        a = i * TAU / 6
        k.ong("#5c636a", [(math.sin(a) * R_ * 1.005, y, math.cos(a) * R_ * 1.005) for y, R_ in ((2.08, 1.7), (2.35, 1.66), (2.7, 1.47), (3.0, 1.15), (3.22, .78), (3.36, .36), (3.395, .02))], .03, 5)
k.xong(dam=.5, tia=12, dat=False, xa=1500)

k = Khoi("den-troi")  # đèn trời giấy dó khung tre, cao 1,1 m
with k.o("sang"):
    with k.chat("vai", co=.7):
        P = [(.0, .3), (.15, .35), (.45, .41), (.72, .418), (.92, .37), (1.05, .25), (1.1, .12), (1.12, .005)]
        q = np.arange(24) * TAU / 24
        V = np.concatenate([np.stack([np.sin(q) * R_ * (1 - .035 * (np.arange(24) % 6 == 0) + .008 * np.sin(q * 11 + y * 9)), 0 * q + y, np.cos(q) * R_ * (1 - .035 * (np.arange(24) % 6 == 0))], 1) for y, R_ in P])
        C = np.repeat(np.stack([mau(c) for c in ("#f0b860", "#eda04a", "#dc8238", "#cc6c2e", "#bc5c28", "#a84e24", "#a04a22", "#9a4620")]), 24, 0) * loang(V, .5, .08)[:, None]
        F = [[j * 24 + i, j * 24 + (i + 1) % 24, (j + 1) * 24 + (i + 1) % 24, (j + 1) * 24 + i] for j in range(7) for i in range(24)]
        k.them(V, F, C); k.them(V, [f[::-1] for f in F], C * 1.15)
    with k.chat("nhua"):
        for i in range(4):
            a = i * 1.7
            k.ong("#f0c060", [(.025 * math.cos(a), .02, .025 * math.sin(a)), (.045 * math.cos(a), .08, .045 * math.sin(a)), (.01, .2 - .03 * i, 0)], [.03, .035, .002], 6, c2="#fff0c0")
with k.chat("go-tron"):
    k.vanh("#a08045", 0, 0, 0, .3, .009, canh=24, ngang=5)
    for a in (0, math.pi / 2):
        k.ong("#6a6660", [(-.3 * math.cos(a), 0, -.3 * math.sin(a)), (.3 * math.cos(a), 0, .3 * math.sin(a))], .004, 4)
with k.chat("vai"):
    k.tru("#8a7a5c", 0, .0, 0, .045, .05, .05, 10)
k.xong(dam=.3, tia=12, dat=False)

k = Khoi("bo-hoa")
r_ = np.random.default_rng(3)
with k.chat("vai", co=.5):  # giấy gói hai lớp xếp nếp, mép lượn
    for lop, (c, R0) in enumerate((("#c9b894", 1.0), (TRANG, .86))):
        q = np.arange(36) * TAU / 36
        nep = 1 + .10 * np.sign(np.sin(q * 6 + lop)) * np.abs(np.sin(q * 6 + lop)) ** .5
        V = np.concatenate([np.stack([np.sin(q) * R_ * R0 * (nep if y > -.3 else 1 + (nep - 1) * .5), 0 * q + y + (.05 * np.sin(q * 3 + lop * 2) if y > 0 else 0), np.cos(q) * R_ * R0 * (nep if y > -.3 else 1)], 1) for y, R_ in ((-.5, .055), (-.32, .06), (-.12, .17), (.03 + lop * .03, .275))])
        F = [[j * 36 + i, j * 36 + (i + 1) % 36, (j + 1) * 36 + (i + 1) % 36, (j + 1) * 36 + i] for j in range(3) for i in range(36)]
        k.them(V, F, c); k.them(V, [f[::-1] for f in F], mau(c) * .85)
no_lua(k, 0, -.32, .075, .42, DO)
with k.chat("go-tron"):
    for i in range(7):
        k.ong("#5a6e3a", [(.03 * math.cos(i * 2.4), -.5, .03 * math.sin(i * 2.4)), (.02 * math.cos(i * 2.4), -.3, .02 * math.sin(i * 2.4)), (.13 * math.cos(i * 2.4), .1, .13 * math.sin(i * 2.4))], .008, 5)
for i in range(11):
    a, r = i * 2.4, .068 * math.sqrt(i)
    d = (math.cos(a) * r * 2.6, 1, math.sin(a) * r * 2.6)
    bong_hoa(k, (r * math.cos(a), .2 - r * .3, r * math.sin(a)), d, .1, (HONG, HONG2, TRANG)[i % 3], ("#c26a7e", "#7d2a42", "#e0cfae")[i % 3])
for i in range(12):
    a = i * 2.4 + .4
    ct.la(k, (.15 * math.cos(a), .06, .15 * math.sin(a)), (math.cos(a), .75, math.sin(a)), .2, .07, "#3f5f34", "#7a9058", cong_=.3, dot=3)
with k.chat("nhua"), k.chi("gan"):  # hoa bi trắng li ti
    for i in range(26):
        a, r = i * 2.4 + 1, .05 + .036 * math.sqrt(i)
        k.cau("#e8e2d2", r * math.cos(a), .2 - r * .35 + r_.uniform(0, .05), r * math.sin(a), .009, muc=0)
vua_bao(k, (-0.3, -0.5, -0.36), (0.38, 0.25, 0.36))
k.xong(dam=.5, tia=12, dat=False)

k = Khoi("chum-bong")  # tay cầm ở y = 0, bóng ở trên
for i, c in enumerate(("#b83a30", "#d9a83a", "#2f6fa8", "#3f8a4c", "#cf7f98", "#7d4a9c", "#cf6c2c")):
    a = i * TAU / 6
    r = 0 if i == 6 else .5
    x, z, y = r * math.cos(a), r * math.sin(a), 1.9 + .28 * (i % 2) + (.35 if i == 6 else 0)
    with k.chat("men"):  # bóng cao su căng hơi: đầu tròn, thắt dần về cuống
        k.tien(c, [(y - .36, .012), (y - .33, .035), (y - .25, .13), (y - .12, .235), (y + .02, .292), (y + .15, .288), (y + .26, .215), (y + .33, .11), (y + .355, .005)], 20, tam=(x, z))
        k.tien(c, [(y - .395, .026), (y - .375, .012), (y - .35, .012)], 8, tam=(x, z), dau=False)
    with k.chat("vai"):
        k.ong("#cfc8b8", [(x, y - .37, z), (x * .72, y * .62, z * .72), (x * .22, y * .3, z * .22), (0, .1, 0)], .004, 4)
with k.chat("vai"):
    k.ong("#cfc8b8", [(0, .12, 0), (.006, .06, 0), (0, 0, 0)], .012, 6)
no_lua(k, 0, .16, .012, .3, DO)
k.xong(dam=.35, tia=12, dat=False)

k = Khoi("hoa-xe")  # vòng hoa đặt trên nóc và nơ trước mũi xe con
for i in range(22):
    a = i * TAU / 22
    q = (.5 * math.cos(a), 1.6, .62 * math.sin(a) - .2)
    bong_hoa(k, q, (math.cos(a) * .35 * (-1) ** i, 1, math.sin(a) * .35 * (-1) ** i), .105, (HONG, TRANG, HONG2, TRANG)[i % 4], ("#c26a7e", "#e0cfae", "#7d2a42", "#e0cfae")[i % 4], 3)
    for s in (.75, -.75):
        ct.la(k, q, (math.cos(a) * s + .2, .15, math.sin(a) * s), .2, .07, "#3f5f34", "#7a9058", cong_=.25, dot=3)
with k.chat("tranh"):
    a = np.linspace(0, TAU, 25)
    k.ong("#5a5a34", np.stack([.5 * np.cos(a), 0 * a + 1.58, .62 * np.sin(a) - .2], 1), .035, 6)
with k.chat("vai", co=.6):  # dải ruy băng phẳng căng chéo từ nơ lên hai cột kính
    for s in (-1, 1):
        P = noi_suy([(0, 1.0, 2.0), (s * .3, 1.035, 1.55), (s * .52, 1.08, 1.2), (s * .72, 1.35, .75)], 3)
        V = np.concatenate([P + (-.045, 0, -.02), P + (.045, 0, .02)])
        n = len(P)
        f = [[i, i + n, i + n + 1, i + 1] for i in range(n - 1)]
        k.them(V, f, DO); k.them(V, [q[::-1] for q in f], DO)
no_lua(k, 0, 1.05, 2.05, .85, DO)
for i in range(5):  # lon thiếc buộc sau xe
    x, z = (i - 2) * .26, -2.78 - .1 * (i % 2)
    with k.chat("vai"):
        k.ong("#b0a890", [((i - 2) * .22, .35, -2.15), ((i - 2) * .24, .15, -2.5), (x, .115, z + .07)], .005, 4)
    with k.chat("thep"), k.tai(x, .115, z, rx=math.pi / 2, rz=.0):
        k.tien(("#a8aaa8", "#9a6a5a", "#a8aaa8")[i % 3], [(-.07, .03), (-.07, .058), (-.063, .062), (-.03, .058), (-.02, .061), (.02, .061), (.03, .058), (.063, .062), (.07, .058), (.065, .052)], 14)
k.xong(dam=.5, tia=12, dat=False)

k = Khoi("vit-con")  # vịt con cao 0,45 m, mỏ hướng +z
with k.chat("long", co=.5):
    than = loft([(.24, -.265, .02, .015, .02), (.215, -.2, .075, .05, .07), (.195, -.1, .125, .1, .12), (.19, .02, .135, .115, .125), (.215, .11, .105, .1, .11), (.27, .155, .07, .07, .08), (.33, .165, .058, .055, .06)], 20)
    dau = [bau((0, .385, .165), (.075, .078, .088)), *doi(bau((.03, .365, .195), (.045, .04, .045)))]
    VN, _ = hoa(k, [than, *dau, *doi(bau((.07, .13, .0), (.05, .06, .07)))], .0085, 2200, [(.22, -.26), (.19, 0), (.27, .15), (.42, .17)], muot=4,
        to=lambda V: to_mau(V, "#d9b04a", [((0, .3, -.12), (.16, .1, .2), "#a8803a", .5), ((0, .455, .13), (.05, .04, .09), "#a07a38", .5), ((0, .12, .1), (.12, .1, .12), "#e8cf80", .5)], co=.1, bien=.1))
    G = VN[np.random.default_rng(2).choice(len(VN), 420)]  # lông tơ bông xù
G = G[(G[:, 2] < .215) & (G[:, 1] > .1)]
H = (G - (0, .22, .0)) * (1, .7, .6) + (0, 0, -.12)
long_xu(k, G - H * .02, H, .024, .009, ["#d9b04a", "#e0c068", "#b8923e"], toe=.25, ru=.15, tam_=(0, .2, .02))
with k.chat("da-nguoi"):  # mỏ dẹt có lỗ mũi, sống mỏ gồ
    V, F = loft([(.385, .225, .03, .03, .012), (.368, .26, .03, .016, .01), (.358, .295, .034, .01, .008), (.354, .315, .026, .006, .006)], 14)
    k.them(V, F, "#c07a34")
    V, F = loft([(.36, .22, .024, .006, .012), (.348, .27, .027, .005, .008), (.346, .303, .025, .004, .005)], 12)
    k.them(V, F, "#a86428")
    for s in (-1, 1):
        k.cau("#3a2214", s * .013, .388, .25, .003, .002, .005, 1)
        k.ong("#c07a34", [(s * .06, .12, .0), (s * .062, .06, -.012), (s * .062, .018, .0)], [.018, .011, .012], 8)
        with k.tai(s * .062, .0, .0, ry=s * .15):  # bàn chân màng
            NG = [(-.045, .01, .085), (-.022, .006, .078), (0, .01, .1), (.022, .006, .078), (.045, .01, .085)]
            V = [(0, .02, -.012), *NG, (0, .004, -.012)]
            k.them(V, [[0, i + 2, i + 1][::-1] for i in range(4)] + [[6, i + 1, i + 2][::-1] for i in range(4)], "#b87030")
            for x in (-.045, 0, .045):
                k.ong("#c07a34", [(0, .014, -.01), (x * .55, .013, .045), (x, .007, .085 + .015 * (x == 0))], [.009, .007, .003], 6)
            k.ong("#c07a34", [(0, .012, 0), (0, .008, -.035)], [.007, .003], 5)
mat(k, .066, .398, .205, .011, huong=(1, .1, .35), mi="#7a5a2a", dai=1.15)
for s in (-1, 1):  # cánh non cụt
    with k.chat("long", co=.4):
        V, F = loft([(s * .128, .25, .06, .012, .03, .03), (s * .143, .235, .0, .016, .042, .045), (s * .14, .225, -.07, .012, .03, .032), (s * .125, .235, -.13, .004, .01, .01)], 12)
        k.them(V, F, "#c79c42")
gian(k, 1, 1, (0, .48))
k.xong(dam=.5, tia=14, dat=False)

k = Khoi("ngon-lua")  # đống lửa cao 1,6 m: lưỡi lửa mỏng xoắn, gốc trắng vàng, ngọn đỏ cam


def luoi(x, z, r, h, xoan, nx=0.0, nz=0.0, nong=0.0):
    """Lưỡi lửa: ống dẹt uốn chữ S, vặn dần, ngọn nhọn; màu theo độ cao."""
    T = np.linspace(0, 1, 11)
    P = np.stack([x * (1 - .5 * T) + nx * T ** 2 + r * .55 * np.sin(T * 5.5 + xoan) * T, h * T, z * (1 - .5 * T) + nz * T ** 2 + r * .55 * np.cos(T * 4.7 + xoan) * T], 1)
    R_ = r * np.array([.62, .92, 1, .95, .82, .66, .5, .36, .22, .1, .01])
    q = np.linspace(0, TAU, 9)[:-1]
    V, C = [], []
    for i, t in enumerate(T):
        b = q + xoan + t * 2.2
        e, f = np.array([math.cos(xoan + t * 1.8), 0, math.sin(xoan + t * 1.8)]), np.array([-math.sin(xoan + t * 1.8), 0, math.cos(xoan + t * 1.8)])
        V.append(P[i] + R_[i] * (np.outer(np.cos(q), e) + .42 * np.outer(np.sin(q), f)))
        g = np.clip(t * 1.25 - nong, 0, 1)
        C.append(np.tile(tron(tron("#ffe9a8", "#f0962c", min(1, g * 2)), "#b8330f", max(0, g * 2 - 1)), (8, 1)))
    k.them(np.concatenate(V), [[i * 8 + j, (i + 1) * 8 + j, (i + 1) * 8 + (j + 1) % 8, i * 8 + (j + 1) % 8] for i in range(10) for j in range(8)], np.concatenate(C))


r_ = np.random.default_rng(12)
with k.o("sang"), k.chat("phang"):
    luoi(0, 0, .24, 1.6, .4, -.1, .06, .25)
    for i in range(5):
        a = i * TAU / 5 + .5
        luoi(.2 * math.cos(a), .2 * math.sin(a), .17, 1.0 + .3 * r_.random(), a * 2, .12 * math.cos(a + 2), .12 * math.sin(a + 2), .1)
    for i in range(9):
        a = i * TAU / 9
        luoi(.42 * math.cos(a), .42 * math.sin(a), .12, .45 + .4 * r_.random(), a * 3, -.06 * math.cos(a), -.06 * math.sin(a), -.1)
    with k.chi("gan"):
        for i in range(9):  # tàn lửa bay
            k.cau("#f0a040", r_.uniform(-.35, .35), r_.uniform(.8, 1.5), r_.uniform(-.35, .35), .011, muc=0)
    for i in range(14):  # than hồng
        a, R_ = i * 2.4, .12 * math.sqrt(i)
        k.cau("#c8401a", R_ * math.cos(a), .04, R_ * math.sin(a), .07, .045, .06, 1)
with k.chat("vo-cay"):  # củi xếp chụm, đầu cháy đen
    for i in range(7):
        a = i * TAU / 7 + .2
        k.ong("#6a5240", [(.62 * math.cos(a), .03, .62 * math.sin(a)), (.3 * math.cos(a), .14, .3 * math.sin(a)), (-.04 * math.cos(a), .27, -.04 * math.sin(a))], [.055, .058, .045], 8, c2="#14100d")
        k.cau("#b08a5c", .622 * math.cos(a), .03, .622 * math.sin(a), .035, muc=1)
gian(k, 1, 1, (-.04, 1.6))
k.xong(dam=.2, tia=8, dat=False)
xuat("su-kien", .7)
