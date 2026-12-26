"""Lễ hội: con lân hai người múa, cá chép và rồng chở ông Táo. Mỗi khúc là một mô hình riêng để game tự cử động."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from con_vat import *
from thu_vien import *
from giam_tai import giam

DO, VANG, TRANG, LUC = "#a5201d", "#c98f2a", "#e9e1d0", "#2c6b45"
KEM = "#d9c9a4"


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


def vien_long(k, P, H, n, dai, rong, c, **kw):
    """Viền lông chạy theo đường P (vài điểm), hướng H nội suy theo đường."""
    t, u = np.linspace(0, 1, len(P)), np.linspace(0, 1, n)
    P, H = np.array(P, float), np.array(H, float)
    P, H = noi_suy(P, 4), noi_suy(H, 4)
    t = np.linspace(0, 1, len(P))
    long_xu(k, np.stack([np.interp(u, t, P[:, i]) for i in range(3)], 1), np.stack([np.interp(u, t, H[:, i]) for i in range(3)], 1), dai, rong, c, **kw)


def vay_quat(k, R, T, c, c2, gon=.05, hang=4, rach=.06, hat_=2):
    """Vây xoè: màng mỏng gợn theo tia, từ đường gốc R ra mép T, mép rách nhẹ."""
    r_ = np.random.default_rng(hat_)
    n = 2 * len(R) + 5
    u, t = np.linspace(0, 1, n), np.linspace(0, 1, len(R))
    R, T = (np.stack([np.interp(u, np.linspace(0, 1, len(q)), q[:, i]) for i in range(3)], 1) for q in (noi_suy(np.array(R, float), 5), noi_suy(np.array(T, float), 5)))
    d = T - R
    nn = np.cross(d[n // 2], T[-1] - T[0])
    nn /= np.linalg.norm(nn)
    L = np.linalg.norm(d, axis=1).mean()
    s = np.where(np.arange(n) % 2, 1, -1)[:, None]
    V = np.concatenate([R + d * (j / hang) * (1 + (j == hang) * r_.uniform(-rach, rach * .3, (n, 1)) + (j == hang) * s * rach * .4) + nn * s * L * gon * (.4 + .6 * j / hang) * .5 for j in range(hang + 1)])
    F = [[j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i] for j in range(hang) for i in range(n - 1)]
    tt = np.repeat(np.linspace(0, 1, hang + 1), n)
    C = tron(c, c2, tt) * np.where(np.tile(np.arange(n) % 2, hang + 1), 1.06, .8)[:, None]
    k.them(V, F, C)
    k.them(V, [f[::-1] for f in F], C)  # mặt bên kia


def vay_xep(k, r, hang, goc, rong, dai, c, c2, nho=.02, ti=1.0):
    """Vảy xếp lớp quanh ống trục z, chóp chỉ về -z. r(z): bán kính; hang: các z chân vảy; goc: nửa cung (radian)."""
    def matc(u, v, ra):
        R_ = r(v) + ra
        return (math.sin(u) * R_, math.cos(u) * R_ * ti, v)
    for j, z in enumerate(hang):
        m = int(goc * 2 * r(z) / rong)
        for i in range(m):
            u = ((i + .5 * (j % 2)) / m - .5) * 2 * goc
            R_ = r(z)
            long_vu(k, lambda a, b, ra: matc(u + a / R_, b, ra), (0, z), (0, -1), dai, rong * 1.16, c, c2, len_=nho, dot=3, nhon=.12, lech=.13, goc_rong=.8)


def vua_bao(k, lo, hi):
    """Nắn từng phía quanh gốc cho vừa hộp bao mà game đang dùng (chỉ xê dịch vài phần trăm)."""
    co = np.concatenate([V for V, d in zip(k.V, k.D) if d[5] != "xa"])
    a, b = co.min(0), co.max(0)
    for V in k.V:
        for i in range(3):
            am = lo[i] / a[i] if lo[i] < -.005 and a[i] < -.005 else 1
            V[:, i] *= np.where(V[:, i] < 0, am, hi[i] / b[i])


don_canh()
mac_dinh(nau="go-tron", trang="long", do="vai", vang="vai", xanh="vai", xanh_la="vai")

# ===== CON LÂN: sọ tre bồi giấy vẽ sơn, viền lông cừu; gốc của đầu ở cổ, mặt nhìn về +z =====
k = Khoi("lan-dau")
giam(k, sai=.004, be=.02)
so_ = loft([(.13, -.5, .4, .34, .34), (.16, -.28, .51, .47, .43), (.2, -.02, .54, .53, .42), (.2, .22, .47, .47, .34), (.13, .42, .41, .33, .24), (.05, .57, .42, .17, .15), (.01, .7, .42, .1, .12), (-.02, .8, .35, .06, .08)], 24)


def ve_mat(V):
    """Hoa văn vẽ tay: trán vàng, quầng mắt trắng viền lục, ngọn lửa chạy trên má."""
    C = to_mau(V, "#9c1c19", [((0, .52, .22), (.27, .2, .34), "#c58a28", .12), ((0, .56, .24), (.15, .13, .27), "#2c6b45", .1), ((.27, .2, .5), (.25, .245, .3), "#c9a04a", .1), ((.28, .2, .5), (.185, .185, .3), "#2a1c16", .06),
        ((0, .09, .8), (.2, .085, .13), "#2c6b45", .12), ((0, -.09, .7), (.5, .045, .3), "#c58a28", .25)], co=.3, bien=.1)
    return C


with k.chat("son"):
    V, _ = hoa(k, [so_, *doi(bau((.27, .2, .4), (.225, .225, .16))), *doi(bau((.4, .02, .4), (.15, .13, .2))), bau((0, .1, .74), (.12, .085, .1)), *doi(bau((.115, .07, .755), (.075, .06, .065)))],
        .018, 3300, [(.13, -.5), (.2, 0), (0, .8)], to=ve_mat, muot=4, tao=[((.12, .06, .83), .03, -.03), ((.2, -.02, .8), (.1, .012, .1), -.012)])
    Q = np.r_[V, V * (-1, 1, 1)]
    for s in (1, -1):  # dây kim tuyến uốn hình ngọn lửa trên má và trán
        for (x0, y0, z0), (x1, y1, z1), c in (((.5, .02, .3), (.5, .5, -.3), VANG), ((.52, -.1, .15), (.54, .3, -.42), "#d9cdb4"), ((.1, .6, .4), (.2, .68, -.35), "#d9cdb4"), ((.24, .5, .4), (.36, .6, -.35), VANG)):
            D = [len_da(Q, ((x0 + (x1 - x0) * t) * s, y0 + (y1 - y0) * t + .05 * math.sin(t * 13), z0 + (z1 - z0) * t)) for t in np.linspace(0, 1, 13)]
            k.ong(c, noi_suy(D, 2), .013, 5)
with k.chat("men"):  # răng tấm sơn trắng
    for i in range(10):
        a = (i - 4.5) / 4.5
        k.hop("#e6dcc4", a * .33, -.125, .775 - a * a * .15, .058, .075, .016, ry=a * .5)
with k.tai(0, .47, .56, rx=1.02):  # gương trừ tà
    with k.chat("dong"):
        k.tien(VANG, [(-.02, .13), (.02, .135), (.03, .12), (.022, .1)], 24)
    with k.chat("thep"):
        k.tru("#98a3a8", 0, .015, 0, .102, .102, .02, 24)
with k.chat("son"):  # sừng lục có ngấn
    P = noi_suy([(0, .6, .13, .125), (0, .82, .1, .092), (0, 1.0, -.01, .058), (0, 1.09, -.17, .014)], 5)
    P[:, 3] *= 1 + .06 * np.cos(np.arange(len(P)) * math.pi)
    k.ong("#2f7049", P[:, :3], P[:, 3], 10, c2="#7fa05a")
for s in (1, -1):
    with k.chat("men"):  # mắt gỗ tiện sơn bóng
        with k.tai(.28 * s, .21, .5, ry=.22 * s, rx=-.06):
            k.cau("#e8e0ce", 0, 0, 0, .165, .165, .15, 2)
            k.cau("#a8641c", 0, 0, .095, .092, .092, .068, 2).cau("#0d0a09", 0, 0, .125, .058, .058, .048, 2)
    with k.chat("vang"), k.tai(.28 * s, .21, .5, ry=.22 * s):
        k.vanh(VANG, 0, 0, .035, .168, .013, rx=1.57, canh=22, ngang=5)
    # Mí mắt và chân mày lông trắng, lông vàng ở lớp sau.
    A = np.linspace(-.35, 2.6, 7)
    vong = [((.28 + .185 * math.cos(a)) * s, .22 + .19 * math.sin(a), .53 - .03 * abs(math.cos(a))) for a in A]
    huong = [(math.cos(a) * .6 * s, math.sin(a) * .8 + .1, .5) for a in A]
    with k.chi("gan"):  # bản xa để dành tam giác cho nét mặt
        vien_long(k, vong, huong, 100, .095, .022, TRANG, hat_=3, tam_=(.28 * s, .1, .2))
        vien_long(k, [(x * 1.02, y + .03, z - .05) for x, y, z in vong], huong, 60, .14, .025, [VANG, "#e0b860"], hat_=4, tam_=(.28 * s, .1, .2))
    # Tai lá có lông viền.
    with k.chat("vai"):
        tai(k, (.47 * s, .38, 0), (.79 * s, .36, .03), .2, sau=.3, huong=(0, .1, 1), c=DO, c2="#c77a72")
    vien_long(k, [(.47 * s, .46, 0), (.62 * s, .47, .01), (.75 * s, .39, .03)], [(.1 * s, 1, .1), (.3 * s, 1, .1), (1 * s, .4, .1)], 40, .08, .02, TRANG, hat_=5, tam_=(.6 * s, .2, -.3))
    # Bông len trên cần lò xo thép.
    with k.chat("thep"):
        u = np.linspace(0, 1, 22)
        k.ong("#9a9a94", np.c_[(.2 + .19 * u) * s + .008 * np.cos(u * 60), .66 + .34 * u ** .8, .05 + .05 * u + .008 * np.sin(u * 60)], .0035, 4)
    r_ = np.random.default_rng(6)
    H = r_.normal(0, 1, (76, 3)); H /= np.linalg.norm(H, axis=1, keepdims=True)
    k.cau("#22608a", .39 * s, 1.04, .1, .05, muc=1)
    long_xu(k, np.array([.39 * s, 1.04, .1]) + H * .035, H, .055, .026, ["#2c78a8", "#3f93bd"], toe=.1, ru=0)
    with k.chat("vai"):
        k.ong(VANG, [(.4 * s, .0, .66), (.52 * s, .06, .68), (.6 * s, .19, .62)], [.028, .022, .004], 6)
    k.cau("#a8322a", .48 * s, .05, .42, .045, muc=1)
    long_xu(k, np.array([.48 * s, .05, .42]) + H[:44] * .03, H[:44], .05, .026, [VANG, "#dcae50"], toe=.1, ru=0)
vien_long(k, [(-.42, -.03, .56), (-.36, -.03, .74), (-.18, -.05, .81), (0, -.05, .83), (.18, -.05, .81), (.36, -.03, .74), (.42, -.03, .56)],
          [(-1, .3, .3), (-.6, .3, .8), (-.2, .3, 1), (0, .3, 1), (.2, .3, 1), (.6, .3, .8), (1, .3, .3)], 115, .06, .02, TRANG, ru=.5, hat_=7, tam_=(0, -.1, .4))
vien_long(k, [(-.2, .36, .56), (-.1, .32, .63), (0, .31, .66), (.1, .32, .63), (.2, .36, .56)], [(-.4, .3, 1), (-.2, .1, 1), (0, 0, 1), (.2, .1, 1), (.4, .3, 1)], 40, .07, .02, TRANG, hat_=8, tam_=(0, .2, .3))
for vong, (c, n, z, R, dai) in enumerate(((TRANG, 220, -.12, .5, .17), ([VANG, "#dcae50"], 200, -.2, .5, .19), ([DO, "#bf3a2c"], 190, -.28, .48, .21), (TRANG, 200, -.35, .43, .23))):  # bờm quanh cổ
    a = np.linspace(-2.6, 2.6, n)
    long_xu(k, np.stack([np.sin(a) * R, .15 + np.cos(a) * R * .93, 0 * a + z], 1), np.stack([np.sin(a), np.cos(a) * .92, 0 * a - .6 - vong * .16], 1), dai, .034, c, toe=.12, ru=.25, hat_=10 + vong, tam_=None if vong % 2 else (0, .1, -.45))
with k.chi("xa"):  # mắt cho bản nhẹ, vì mắt thật bị rút gọn mất
    for s in (1, -1):
        k.cau("#e8e0ce", .3 * s, .21, .59, .13, .13, .09, 1).cau("#0d0a09", .32 * s, .21, .67, .06, .06, .04, 1)
k.xong(ao=.5, dam=.55, dat=False, xa=2100)

k = Khoi("lan-ham")  # hàm dưới, bản lề ở phía sau
with k.chat("son"):
    V, F = loft([(.0, -.06, .33, .035, .06), (0, .1, .37, .045, .075), (0, .28, .36, .05, .08), (.005, .42, .3, .05, .07), (.01, .5, .2, .035, .045)], 20, vuong=2.6)
    k.them(V, F, to_mau(V, "#9c1c19", [((0, .06, .25), (.5, .035, .5), "#c58a28", .3)], co=.2))
with k.chat("da-nguoi"):
    V, F = loft([(.05, .02, .15, .02, .02), (.065, .2, .19, .03, .02), (.07, .36, .17, .028, .02), (.06, .45, .1, .016, .012)], 14)
    V[:, 1] -= .02 * np.exp(-(V[:, 0] / .03) ** 2)
    k.them(V, F, "#a8434a")
with k.chat("men"):
    for i in range(8):
        a = (i - 3.5) / 3.5
        k.hop("#e6dcc4", a * .27, .085, .445 - a * a * .14, .056, .075, .016, ry=a * .55)
MOI = [(-.36, .03, .1), (-.35, .03, .3), (-.22, .035, .47), (0, .035, .515), (.22, .035, .47), (.35, .03, .3), (.36, .03, .1)]
vien_long(k, MOI, [(-1, .1, 0), (-1, .1, .4), (-.4, .1, 1), (0, .1, 1), (.4, .1, 1), (1, .1, .4), (1, .1, 0)], 170, .035, .013, TRANG, ru=.5, hat_=1, tam_=(0, 0, .15))
for r in range(3):  # râu ba lớp
    vien_long(k, [(x * (1 - r * .1), -.03, z - r * .06) for x, _, z in MOI], [(x * .1, -1, .06 - r * .08) for x, _, z in MOI], 170, .27, .02, (TRANG, [VANG, "#dcae50"], TRANG)[r], toe=.06, ru=0, hat_=2 + r, tam_=(0, .2, .1))
vua_bao(k, (-0.38, -0.34, -0.07), (0.38, 0.14, 0.54))
k.xong(ao=.3, dam=.5, dat=False)

for so, (nen, van, van2) in enumerate(((DO, VANG, "#dba94a"), (VANG, "#8f1a18", "#b8322a"))):  # một khúc vải thân đính vảy kim sa
    k = Khoi(f"lan-than-{so + 1}")
    r = .47
    with k.chat("vai"), k.tai(rx=math.pi / 2):
        k.tien(nen, [(-.18, r + .012), (-.06, r + .022), (.08, r + .015), (.18, r), (.18, r - .012), (0, r - .004), (-.18, r - .01)], 30, dau=False, cung=(math.pi - 2.0, math.pi + 2.0))
    with k.chat("vai", co=.4):
        vay_xep(k, lambda z: r + .016, (.05, -.035, -.115), 1.98, .105, .115, van, van2, nho=.012)
    for z, c in ((.155, TRANG), (.115, [van, van2])):  # dải lông ngang thân
        a = np.linspace(-2.0, 2.0, 230)
        long_xu(k, np.stack([np.sin(a) * r, np.cos(a) * r, 0 * a + z], 1), np.stack([np.sin(a) * .5, np.cos(a) * .5, 0 * a - 1], 1), .07, .017, c, ru=.1, hat_=so + 3, tam_=(0, 0, .1))
    long_xu(k, [(0, r + .01, z) for z in np.linspace(-.17, .17, 60)], [(q, 1, -.4) for q in np.resize((-.35, 0, .35), 60)], .12, .02, [LUC, "#3f8a58"], ru=0, hat_=9)
    for s in (1, -1):  # diềm lông tua dưới mép vải
        goc = np.array((math.sin(2.0) * r * s, math.cos(2.0) * r, 0))
        long_xu(k, goc + np.c_[np.zeros(120), np.full(120, .02), np.linspace(-.18, .18, 120)], np.tile((.05 * s, -1, 0), (120, 1)), .23, .02, [TRANG, "#d9c08a"], toe=.05, ru=0, hat_=12, tam_=(0, 0, 0))
    k.xong(ao=.35, dam=.4, dat=False)

k = Khoi("lan-duoi")
with k.chat("vai"):
    k.ong(DO, [(0, 0, 0), (0, .1, -.06), (0, .2, -.1), (0, .32, -.12)], [.075, .065, .05, .03], 9)
u = np.linspace(0, 1, 520)
a = np.arange(520) * 2.39996
long_xu(k, np.stack([np.cos(a) * .045, .05 + u * .25, -.03 - u * .09 + np.sin(a) * .04], 1), np.stack([np.cos(a) * (.95 - u * .55), .6 + u * .75, np.sin(a) * .6 - .3], 1), .33, .024, [TRANG, TRANG, TRANG, VANG, "#dcae50", DO], toe=.12, ru=.25)
vua_bao(k, (-0.3, -0.04, -0.45), (0.34, 0.64, 0.1))
k.xong(ao=.3, dam=.4, dat=False)

for so, (c, v) in enumerate(((VANG, [DO, "#bf3a2c"]), (DO, [VANG, "#dcae50"]))):  # chân người múa: quần tua, giày; gốc ở hông
    k = Khoi(f"lan-chan-{so + 1}")
    with k.chat("vai"):
        k.tien(c, [(-.76, .085), (-.72, .115), (-.62, .145), (-.4, .155), (-.15, .145), (.02, .14), (.24, .12), (.3, .05)], 20, nep=.008, so_nep=9)  # cạp quần chui hẳn vào trong thân vải
    for j, y in enumerate((-.6, -.38, -.16)):
        for d, cc in ((0, TRANG), (-.045, v)):
            a = np.linspace(0, TAU, 130, endpoint=False)
            long_xu(k, np.stack([np.sin(a) * .147, 0 * a + y + d, np.cos(a) * .147], 1), np.stack([np.sin(a) * .45, 0 * a - 1, np.cos(a) * .45], 1), .11, .02, cc, toe=.12, ru=0, hat_=j, tam_=(0, y, 0))
    with k.chat("vai"):  # giày vải múa: mũi thuôn, đế cao su trắng, dây buộc
        V, F = loft([(-.76, -.095, .055, .05, .06), (-.755, -.03, .075, .075, .08), (-.785, .06, .08, .05, .055), (-.805, .16, .078, .032, .04), (-.815, .235, .05, .016, .025)], 16)
        V[:, 1] = np.maximum(V[:, 1], -.845)
        k.them(V, F, "#1d1b1e")
        for i in range(4):
            k.ong("#cfc8bb", [(-.05, -.735 - i * .012, .035 + i * .03), (0, -.717 - i * .014, .04 + i * .03), (.05, -.735 - i * .012, .035 + i * .03)], .006, 5)
    with k.chat("cao-su"):
        P, F = loft([(-.852, -.12, .06, .018, .018), (-.852, 0, .076, .018, .018), (-.852, .15, .088, .018, .018), (-.85, .25, .05, .016, .018)], 16, vuong=3)
        k.them(P, F, "#d8d3c8")
    k.xong(ao=.3, dam=.45, dat=False)

# ===== CÁ CHÉP: màu thân tô trong game (ô mau) =====
k = Khoi("ca-chep")
k.mau_san = {"mau": "#c4502c"}
with k.o("mau"), k.chat("vay", co=.42):
    hoa(k, [loft([(0, -.385, .03, .055, .055), (0, -.28, .05, .075, .075), (0, -.12, .092, .125, .115), (.0, .06, .13, .168, .15), (0, .2, .128, .155, .14), (-.005, .32, .1, .11, .1), (-.02, .405, .058, .055, .055), (-.025, .435, .035, .03, .03)], 24)],
        .012, 2400, [(0, -.38), (0, 0), (-.02, .43)], muot=2,
        to=lambda V: to_mau(V, "#ffffff", [((0, -.15, .05), (.13, .1, .42), "#fff3de", .5), ((0, .17, -.05), (.07, .07, .4), "#8f8a88", .6)], co=.1, bien=.12),
        tao=[((.118, -.01, .215), (.05, .1, .014), -.012), ((.115, .0, .245), (.05, .1, .02), .006), ((.05, -.045, .42), (.03, .008, .03), -.008), ((.03, .025, .42), .01, -.006)])
V1, V2 = "#a8431f", "#e2b98a"
with k.chat("nhua"):
    vay_quat(k, [(0, .16, .15), (0, .14, 0), (0, .09, -.16), (0, .065, -.24)], [(0, .28, .06), (0, .25, -.08), (0, .17, -.24), (0, .1, -.3)], V1, V2, hang=3)
    vay_quat(k, [(0, -.09, -.2), (0, -.07, -.26), (0, -.055, -.3)], [(0, -.185, -.27), (0, -.175, -.33), (0, -.11, -.37)], V1, V2, hang=3)
    for s in (1, -1):
        vay_quat(k, [(.115 * s, -.075, .2), (.115 * s, -.09, .17), (.11 * s, -.1, .14)], [(.34 * s, -.08, .12), (.32 * s, -.13, .02), (.2 * s, -.14, .0)], V1, V2, hang=3)
        vay_quat(k, [(.07 * s, -.12, 0), (.065 * s, -.12, -.03), (.06 * s, -.115, -.06)], [(.17 * s, -.18, -.07), (.14 * s, -.19, -.13), (.08 * s, -.17, -.15)], V1, V2, hang=3)
        k.ong(V2, [(.04 * s, -.045, .42), (.07 * s, -.075, .45), (.078 * s, -.105, .445)], [.006, .004, .001], 5)
        k.ong(V2, [(.045 * s, -.02, .41), (.075 * s, -.03, .435), (.09 * s, -.05, .43)], [.004, .003, .001], 5)
mat(k, .088, .03, .335, .02, huong=(1, .12, .3), con="#b98a32", mi="#5a3420", dai=1.15)
k.xong(ao=.2, dam=.35, dat=False)
k = Khoi("ca-duoi")  # gốc ở cuống đuôi, hai thuỳ
with k.chat("nhua"):
    for s in (1, -1):
        vay_quat(k, [(0, .045 * s, .04), (0, .025 * s, .02), (0, -.005 * s, 0)], [(.02, .335 * s, -.27), (0, .22 * s, -.27), (-.01, .1 * s, -.2), (0, 0, -.12)], V1, V2, hang=5, gon=.035)
k.xong(ao=.2, dam=.1, dat=False)

# ===== RỒNG VÀNG: đầu và ba kiểu khúc thân, nhìn về +z =====
RV, RC, DAM = "#b98a34", "#d6ab55", "#7a4f1c"
BOM = ["#8f2a18", "#a83c1c", "#6e1f16", "#b8562a"]
k = Khoi("rong-dau")


def ve_rong(V):
    C = to_mau(V, RV, [((0, -.3, .2), (.4, .2, 1.1), KEM, .3), ((0, .42, .1), (.2, .2, .9), DAM, .5), ((.3, .3, .36), (.2, .17, .2), DAM, .4), ((0, .12, 1.12), (.3, .1, .2), "#8a5a26", .5)], co=.3, bien=.13)
    return C


with k.chat("da-thu", co=.8):
    hoa(k, [loft([(-.02, -.6, .4, .36, .36), (.03, -.3, .47, .42, .4), (.06, 0, .46, .38, .32), (.07, .3, .36, .3, .22), (.05, .6, .27, .17, .15), (.05, .9, .25, .14, .13), (.03, 1.12, .2, .1, .1), (0, 1.2, .1, .05, .06)], 26),
            *doi(bau((.24, .33, .3), (.17, .13, .24))), *doi(bau((.34, -.04, .08), (.17, .22, .3))), *doi(bau((.13, .15, 1.08), (.1, .09, .12)))], .03, 5200, [(-.02, -.6), (.06, 0), (.0, 1.2)], muot=4, to=ve_rong,
        tao=[((.31, .27, .43), (.1, .09, .1), -.06), ((.17, .17, 1.19), .045, -.05), ((.22, .1, .75), (.1, .05, .25), -.03), ((.12, .2, .7), (.06, .05, .4), .03), ((0, .2, .9), (.05, .06, .3), .025)])
    with k.tai(0, -.24, .1, rx=.32):  # hàm dưới
        V, F = loft([(.02, -.2, .22, .08, .1), (0, .1, .25, .06, .1), (0, .4, .22, .05, .085), (0, .7, .19, .05, .085), (.01, .9, .14, .05, .08), (.01, .97, .07, .03, .05)], 20, 4, vuong=2.5)
        k.them(V, F, to_mau(V, RV, [((0, -.1, .4), (.25, .06, .7), KEM, .4)], co=.2, bien=.12))
with k.tai(0, -.24, .1, rx=.32):
    with k.chat("da-nguoi"):
        V, F = loft([(.05, 0, .12, .03, .02), (.08, .3, .13, .035, .02), (.1, .6, .11, .03, .02), (.14, .8, .06, .015, .015)], 12)
        V[:, 1] -= .02 * np.exp(-(V[:, 0] / .025) ** 2)
        k.them(V, F, "#97343a")
    with k.chat("men"):
        for s in (1, -1):
            for i in range(7):
                z = .2 + i * .105
                k.ong("#e0d3b0", [((.19 - i * .008) * s, .03, z), ((.195 - i * .008) * s, .1, z + .01), ((.185 - i * .008) * s, (.2 if i == 6 else .14), z - .01)], [.03, .02, .002], 6)
    A = np.linspace(-1, 1, 120)
    long_xu(k, np.stack([A * .19, 0 * A - .05, .86 - np.abs(A) * .5], 1), np.stack([A * .4, 0 * A - 1, 0 * A - .1], 1), .44, .035, BOM, toe=.12, ru=0, hat_=3)
for s in (1, -1):
    with k.chat("men"):
        for i in range(8):
            z = .35 + i * .098
            k.ong("#e0d3b0", [((.235 - .004 * i) * s, -.045, z), ((.24 - .004 * i) * s, -.11, z + .01), ((.225 - .004 * i) * s, (-.27 if i == 6 else -.16), z - .01)], [.035, .024, .002], 6)
    with k.chat("go-tron", co=.5):  # tai, sừng nai
        P = noi_suy([(.21 * s, .36, -.15, .085), (.29 * s, .7, -.42, .066), (.38 * s, 1.0, -.82, .046), (.37 * s, 1.2, -1.19, .008)], 4)
        k.ong("#8a7650", P[:, :3], P[:, 3] * (1 + .05 * np.cos(np.arange(len(P)) * math.pi)), 9, c2="#d8c9a0")
        for Q, rr in (([(.29 * s, .74, -.46), (.42 * s, .98, -.44), (.47 * s, 1.18, -.38)], .046), ([(.37 * s, .98, -.8), (.5 * s, 1.13, -.84), (.59 * s, 1.31, -.83)], .038)):
            k.ong("#9c8a62", Q, [rr, rr * .7, .005], 7, c2="#d8c9a0")
    with k.chat("da-thu", co=.6):
        tai(k, (.42 * s, .22, -.22), (.86 * s, .36, -.58), .24, sau=.45, huong=(.2 * s, .1, 1), c=RV, c2="#a8604a", day=.012)
        P = np.array([((.22 + .77 * t) * s, .06 + .28 * math.sin(t * 5.5), 1.1 - 1.0 * t * t) for t in np.linspace(0, 1, 16)])
        k.ong(RV, P, np.linspace(.036, .003, 16), 8, c2="#a83c1c")
    long_xu(k, np.array([.2 * s, .42, .36]) + np.c_[np.linspace(0, .24, 60) * s, np.linspace(.04, -.1, 60), np.linspace(.05, -.14, 60)], np.tile((.35 * s, .8, -.5), (60, 1)), .28, .035, BOM, toe=.16, hat_=5)
for vong in range(4):  # bờm
    a = np.linspace(-2.9, 2.9, 200)
    long_xu(k, np.stack([np.sin(a) * (.46 - vong * .02), .03 + np.cos(a) * .42, 0 * a - .22 - vong * .12], 1), np.stack([np.sin(a) * .75, np.cos(a) * .75 + .1, 0 * a - 1.0], 1), .52 + vong * .04, .038, BOM, toe=.12, ru=.25, hat_=20 + vong, tam_=None if vong % 2 else (0, 0, -.6))
mat(k, .305, .29, .455, .078, huong=(1, .12, .8), con="#c4701c", mi="#4a2e14", mi_day=.24)
with k.chi("xa"):
    for s in (1, -1):
        k.cau("#c4701c", .33 * s, .3, .48, .085, .085, .08, 1).cau("#0d0a09", .375 * s, .305, .53, .05, .05, .04, 1)
vua_bao(k, (-1.02, -0.93, -1.21), (1.02, 1.32, 1.24))
k.xong(ao=.5, dam=.45, dat=False, xa=1600)

for so in range(2):  # khúc thân bán kính 1, dài 1, game thu nhỏ dần về đuôi; khúc 2 có chân
    k = Khoi(f"rong-than-{so + 1}")
    BK = lambda z: float(np.interp(z, (-.62, -.35, 0, .35, .62), (.86, .95, .985, .96, .88)))
    with k.chat("nhua"), k.tai(rx=math.pi / 2):  # lõi tối, chỉ hở ở khe vảy
        k.tien("#3a2612", [(z, BK(z) - .02) for z in (-.62, -.35, 0, .35, .62)], 26)
    with k.chat("dat-nung", co=.7):
        vay_xep(k, BK, (.6, .4, .2, 0, -.2, -.4), 2.3, .3, .36, DAM, RC, nho=.035)
        for i, z in enumerate((.42, .14, -.14, -.42)):  # vảy bụng ngang, mép trước đè mép sau
            a = np.linspace(math.pi - .95, math.pi + .95, 13)
            V = np.concatenate([np.stack([np.sin(a) * rr, np.cos(a) * rr, 0 * a + zz], 1) for zz, rr in ((z + .2, BK(z) - .01), (z + .02, BK(z) + .03), (z - .16, BK(z) + .06), (z - .18, BK(z) - .01))])
            k.them(V, [[(j + 1) * 13 + i_, (j + 1) * 13 + i_ + 1, j * 13 + i_ + 1, j * 13 + i_] for j in range(3) for i_ in range(12)], tron(DAM, KEM, np.repeat([.2, .8, 1, .3], 13)))
    with k.chat("nhua"):
        vay_quat(k, [(0, .9, .6), (0, .94, .3), (0, .95, 0), (0, .92, -.3), (0, .86, -.55)], [(0, 1.3, .35), (0, 1.62, 0), (0, 1.5, -.2), (0, 1.58, -.48), (0, 1.25, -.62)], "#6e1f16", "#b8562a", hang=3, gon=.08, rach=.1)
    if so:
        with k.chat("da-thu", co=.8):
            ds = doi(loft([(.62, -.35, 0, .3, .4, .4), (1.05, -.55, .14, .24, .3, .28), (1.28, -.82, .2, .16, .19, .2), (1.24, -1.12, .06, .13, .15, .15), (1.24, -1.4, -.02, .1, .11, .11), (1.3, -1.62, .14, .12, .1, .12), (1.34, -1.7, .36, .1, .06, .07)], 16))
            hoa(k, [*ds], .035, 1900, [(-.3, 0), (-1.7, .2)], muot=3, to=lambda V: to_mau(V, RV, [((1.2, -1.0, .25), (.2, .6, .2), DAM, .5)], co=.25, bien=.15))
        for s in (1, -1):
            for i in range(4):
                b = (i - 1.5) * .42
                q = np.array([1.34 * s + math.sin(b) * .08, -1.7, .32])
                d = np.array([math.sin(b), 0, math.cos(b)])
                with k.chat("da-thu", co=.6):
                    k.ong(RV, [q, q + d * .14 + (0, .06, 0), q + d * .32 + (0, -.05, 0)], [.075, .066, .045], 8)
                with k.chat("men"):
                    k.ong("#6a5a42", [q + d * .29 + (0, -.03, 0), q + d * .42 + (0, -.07, 0), q + d * .5 + (0, -.2, 0)], [.045, .032, .003], 7, c2="#2e261c")
            G = np.array([1.3 * s, -.7, .0]) + np.c_[np.zeros(60), np.linspace(.1, -.6, 60), np.linspace(.04, -.1, 60)]
            long_xu(k, G, np.tile((.3 * s, .1, -1), (60, 1)), .42, .045, BOM, hat_=4)
    k.xong(ao=.8, dam=.35, dat=False)
k = Khoi("rong-duoi")
a = np.linspace(-1, 1, 420)
long_xu(k, np.stack([.03 * np.sin(a * 40), .06 * a, .1 - .25 * np.abs(np.sin(a * 23))], 1), np.stack([.04 * np.sin(a * 31), a * .56, 0 * a - 1], 1), .82, .045, BOM, toe=.025, ru=-.03)
k.xong(ao=.4, dam=.2, dat=False)

xuat("le-hoi", 1.2)
