"""Đảo Trăng Rằm: cung trăng, cây đa chú Cuội, phố đèn Trung Thu, dinh thự và mê cung, con Lươn Máy của phần ba cốt truyện.

Chạy: python3 trang_ram.py  (hoặc blender -b -P trang_ram.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from con_vat import *
import cay_that as ct
from giam_tai import giam

def vua_bao(k, lo, hi):
    """Nắn từng phía quanh gốc cho vừa hộp bao mà game đang dùng (chỉ xê dịch vài phần trăm)."""
    co = np.concatenate([V for V, d in zip(k.V, k.D) if d[5] != "xa"])
    a, b = co.min(0), co.max(0)
    for V in k.V:
        for i in range(3):
            am = lo[i] / a[i] if lo[i] < -.005 and a[i] < -.005 else 1
            V[:, i] *= np.where(V[:, i] < 0, am, hi[i] / b[i])


don_canh()
mac_dinh(nau="vo-cay", be="vai", do="vai", vang="vai", trang="long", xanh_la="la-xanh", xam="da")
TRE, TRE2 = "#a08045", "#c4a565"
DO, VANG, TIM, XANH, HONG, GO, GO2, KEM = "#b8281f", "#d9a02c", "#6a3f80", "#2f7f9c", "#b83f72", "#5e3f2a", "#80583a", "#e8dfcb"
SAC = (DO, VANG, "#6c9c3e", XANH, HONG, "#cf6a2c")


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


def sao5(k, x, y, z, R, c, c2=VANG, day=.34, ry=0, vong=True):
    """Đèn ông sao: khung nan tre buộc chéo, giấy bóng kính căng hai mặt, vòng tròn viền tua giấy."""
    with k.tai(x, y, z, ry=ry):
        P = [(math.sin(i * TAU / 10) * R * (1 if i % 2 == 0 else .42), math.cos(i * TAU / 10) * R * (1 if i % 2 == 0 else .42), 0) for i in range(10)]
        with k.o("den"), k.chat("nhua"):
            for s in (1, -1):
                for i in range(10):  # mỗi múi giấy một sắc đậm nhạt
                    q = [P[(i + 1) % 10], P[i], (0, 0, s * R * day)]
                    k.them(q if s > 0 else [q[1], q[0], q[2]], [[0, 1, 2]], np.array([mau(c) * (.95 if i % 2 else .78)] * 2 + [tron(mau(c), mau(c2), .55)]))
        with k.chat("go-tron"):
            for i in range(10):
                k.ong(TRE, [P[i], P[(i + 1) % 10]], R * .02, 4)
            with k.chi("gan"):
                for i in range(0, 10, 2):
                    for s in (1, -1):
                        k.ong(TRE2, [P[i], (0, 0, s * R * day * 1.02)], R * .014, 4)
            if vong:
                k.vanh(TRE2, 0, 0, 0, R * 1.04, R * .022, rx=math.pi / 2, canh=20, ngang=4)
        if vong:
            with k.chat("nhua"), k.chi("gan"):  # tua giấy trang kim quấn vành
                n = 44
                a = np.arange(n) * TAU / n
                for s in (1, -1):
                    V = np.stack([np.stack([np.sin(a + d) * R * rr, np.cos(a + d) * R * rr, 0 * a + s * zz * R], 1) for d, rr, zz in ((-.05, 1.03, .012), (.05, 1.03, .012), (.03 * s, 1.1, .05))], 1).reshape(-1, 3)
                    k.them(V, [[3 * i, 3 * i + 1, 3 * i + 2][::-s] for i in range(n)], np.repeat(np.stack([mau(c2) if i % 2 else mau(c) for i in range(n)]), 3, 0))
    return k


def ca_chep(k, x, y, z, s, c="#c4482a", ry=0, ky=True):
    """Đèn cá chép: giấy bóng kính căng trên vành nan tre, vảy vẽ tay, vây có nan. ky: đủ nan và vảy (con to)."""
    tram = noi_suy([(.98, .05, .05), (.9, .13, .16), (.72, .2, .27), (.42, .27, .38), (.08, .3, .43), (-.26, .26, .38), (-.56, .18, .26), (-.8, .1, .16), (-.9, .07, .13)], 3 if ky else 1)
    with k.tai(x, y, z, ry=ry, s=s):
        with k.o("den"), k.chat("nhua"):
            V, F = loft([(0, *q, q[-1]) for q in tram], 20 if ky else 10, 1)
            v = np.sin(V[:, 2] * 34 + np.cos(np.arctan2(V[:, 0], V[:, 1]) * 9) * 1.1)
            C = tron(c, VANG, np.clip(.32 + v * .3 - (V[:, 1] + .1) * .9, 0, 1))
            C[V[:, 2] > .66] = mau(c) * .8
            k.them(V, F, C)
            for t in (1, -1):
                vay_quat(k, [(0, .1 * t, -.82), (0, .05 * t, -.9), (0, 0, -.9)], [(0, .62 * t, -1.32), (0, .42 * t, -1.36), (0, .1 * t, -1.1)], c, VANG, hang=2)
                vay_quat(k, [(t * .22, -.18, .34), (t * .24, -.2, .22), (t * .23, -.2, .1)], [(t * .6, -.42, .1), (t * .56, -.52, -.12), (t * .4, -.42, -.2)], c, VANG, hang=2)
            vay_quat(k, [(0, .36, .4), (0, .4, .1), (0, .34, -.25)], [(0, .72, .2), (0, .78, -.2), (0, .55, -.5)], c, VANG, hang=2)
        with k.chat("go-tron"):
            if ky:
                for q, rx_, ry_ in tram[3::3]:
                    a = np.linspace(0, TAU, 19)
                    k.ong(TRE2, np.stack([np.cos(a) * rx_ * 1.01, np.sin(a) * ry_ * 1.01, 0 * a + q], 1), .009, 4)
                for a in (0, .8, 2.35, math.pi, 3.95, 5.5):
                    k.ong(TRE2, [(math.cos(a) * q[1] * 1.01, math.sin(a) * q[2] * 1.01, q[0]) for q in tram[1:-1]], .008, 4)
        for t in (1, -1):
            with k.chat("nhua"):
                k.cau("#e6dfcf", t * .19, .09, .74, .03, .08, .08, 2 if ky else 1).cau("#16130f", t * .212, .09, .75, .018, .045, .045, 2 if ky else 1)
            with k.chat("go-tron"):
                k.ong(TRE2, [(t * .07, -.08, .94), (t * .2, -.12, 1.06), (t * .27, -.26, 1.1)], [.012, .009, .004], 5)
    return k


def cot_go(k, x, z, y0, y1, r=.14, c="#5c3b2c", ke=True):
    """Cột gỗ sơn đứng trên chân tảng đá."""
    with k.chat("go-tron"):
        k.tien(c, [(y0, r * .96), (y0 + (y1 - y0) * .35, r * 1.04), (y1, r * .88)], 12, tam=(x, z))
    if ke:
        with k.chat("da"):
            k.tien("#8d877c", [(y0 - .02, r * 1.5), (y0 + r * .5, r * 1.6), (y0 + r * .9, r * 1.2)], 12, tam=(x, z))


def cua_buc_ban(k, x, y, z, w, h, canh=4, ry=0.0, c="#5a3a2a"):
    """Bộ cửa bức bàn: mỗi cánh trên là song tiện để ánh đèn lọt ra, dưới là ván bưng."""
    with k.tai(x, y, z, ry=ry):
        with k.o("den"), k.chat("nhua"):
            tam(k, "#d9a860", 0, h * .68, .005, w * .98, h * .58)
        with k.chat("go"):
            hop_nhe(k, c, 0, .06, .03, w + .1, .12, .14)
            hop_nhe(k, c, 0, h - .05, .03, w + .1, .1, .12)
            b = w / canh
            for i in range(canh):
                cx = -w / 2 + b * (i + .5)
                for t in (-1, 1):
                    hop_nhe(k, c, cx + t * (b / 2 - .035), h / 2, .04, .06, h - .15, .05)
                hop_nhe(k, c, cx, h * .36, .04, b - .1, .07, .05)
                hop_nhe(k, c, cx, h * .2, .03, b - .12, h * .3, .025)
        with k.chat("go-tron"), k.chi("gan"):
            for i in range(canh):
                for j in range(4):
                    tam(k, c, -w / 2 + b * i + b * (j + 1) / 5, h * .67, .035, .03, h * .56)  # song mảnh chỉ thấy mặt trước


k = Khoi("cung-trang")  # trăng khuyết cao 20 m dựng trên mây, trong lòng trăng có thuỷ đình
R, n = 9.0, 72
with k.tai(0, 11.4, 0, rz=.5):
    mui_ = math.acos((R * R + 3.6 ** 2 - 7.1 ** 2) / (7.2 * R))  # góc hai mũi trăng, nơi vòng trong cắt vòng ngoài: chạy đúng từ mũi này sang mũi kia
    a = np.linspace(mui_ + .002, TAU - mui_ - .002, n)
    ngoai = np.stack([np.sin(a) * R, np.cos(a) * R], 1)
    d = ngoai - (0, 3.6)
    trong = d / np.linalg.norm(d, axis=1, keepdims=True) * 7.1 + (0, 3.6)
    ho = np.linalg.norm(trong, axis=1) < R * .995
    trong = np.where(ho[:, None], trong, ngoai * .985)
    m, b = 20, np.linspace(0, TAU, 20, endpoint=False)  # mặt cắt bầu dục nên trăng tròn đầy, không có gờ
    giua, nua = (ngoai + trong) / 2, (ngoai - trong) / 2
    gx, gy = giua[:, 0] * math.cos(.5) - giua[:, 1] * math.sin(.5), giua[:, 0] * math.sin(.5) + giua[:, 1] * math.cos(.5) + 11.4
    xa_ = np.clip((np.hypot(gx, gy - 5.2) - 3.2) / 3, 0, 1)  # chỗ thuỷ đình trăng mỏng lại, không nuốt mất vách và cột
    day = np.minimum(.72 + .78 * xa_ * xa_ * (3 - 2 * xa_), np.linalg.norm(nua, axis=1) * .62)
    V = np.concatenate([np.stack([giua[i, 0] + nua[i, 0] * np.cos(b), giua[i, 1] + nua[i, 1] * np.cos(b), day[i] * np.sin(b)], 1) for i in range(n)])
    r_ = np.random.default_rng(8)
    T, C = V.copy(), np.tile(mau("#cfc4a4"), (len(V), 1)) * loang(V, 3.2, .16)[:, None]
    for i in range(70):  # hố lõm có vành gồ, đáy sẫm
        q, rr = V[r_.integers(0, len(V))], r_.uniform(.35, 1.5) * (1 if i < 20 else .5)
        kc = np.linalg.norm(V - q, axis=1) / rr
        sau = np.where(kc < 1, -.16 * rr * (1 - kc ** 2), .05 * rr * np.exp(-((kc - 1.12) / .16) ** 2))
        tam_ = np.repeat(np.c_[giua, 0 * giua[:, 0]], m, 0)
        h = V - tam_
        T += h / (np.linalg.norm(h, axis=1, keepdims=True) + .3) * sau[:, None]
        C *= np.where(kc < 1, .72 + .2 * kc, 1 + .1 * np.exp(-((kc - 1.12) / .2) ** 2))[:, None]
    with k.o("sang"), k.chat("vua-min", co=2):
        k.them(T, [[(i + 1) * m + (j + 1) % m, (i + 1) * m + j, i * m + j, i * m + (j + 1) % m] for i in range(n - 1) for j in range(m)], C)
r_ = np.random.default_rng(4)
thuy = [((0, .9, 0), (4.6, 1.1, 2.6))] + [((math.cos(i * TAU / 11) * r_.uniform(4.0, 5.6), r_.uniform(.6, 1.3), math.sin(i * TAU / 11) * r_.uniform(2.2, 3.0)), (r_.uniform(1.4, 2.1), r_.uniform(.8, 1.4), r_.uniform(1.1, 1.5))) for i in range(11)]
may_bong(k, thuy, 4600, 800, .15, .1, ((-6.38, -0.64, -4.54), (7.29, 2.86, 4.1)), 4, 13, con=2)
with k.tai(.2, 4.2, 0):  # thuỷ đình ngồi trong lòng trăng
    with k.chat("da"):
        k.hop("#a8a294", 0, -.1, 0, 5.6, .5, 3.8).hop("#b5afa2", 0, .2, 0, 5.2, .22, 3.4)
    for x in (-2.1, -.75, .75, 2.1):
        for z in (-1.3, 1.3):
            cot_go(k, x, z, .3, 2.95, .1, "#7a2a20")
    with k.chat("go"):
        for z in (-1.3, 1.3):
            k.hop("#5c3b2c", 0, 2.75, z, 4.6, .18, .12)
    for s in (0, math.pi):
        for x in (-1.42, 0, 1.42):
            cua_buc_ban(k, x * (1 if s == 0 else -1), .3, .92 if s == 0 else -.92, 1.3, 2.4, 3, ry=s)
    with k.chat("go"):
        k.hop("#5c3b2c", 0, 1.55, 0, 4.2, 2.5, 1.78)
        k.hop("#6a4634", 0, 4.05, 0, 2.6, .8, 1.7)
    mai_ngoi(k, 5.9, 4.3, 1.15, 2.6, 2.9, up=.45, cot=.36, hang=5, c1="#5d5570", o="goc", bo="#8a8494")
    mai_ngoi(k, 3.6, 2.8, .95, 1.9, 4.4, up=.35, cot=.36, hang=4, c1="#5d5570", o="goc", bo="#8a8494", dau_dao=.25)
may_sach(k, nhe_xong(k, dam=.4, xa=2600))
VOM, mui_cu = [], ct.mui
def mui_gom(k, tam, r, c, c2, muc=3, go=.3):
    """Thay ct.mui: chỉ ghi lại vòm tán để dựng một khối chung; vẫn rút đủ số ngẫu nhiên để bản gần không đổi dáng."""
    for _ in range(4):
        ct.g.normal(0, 1, 3), ct.g.uniform(0, 6)
    VOM.append((np.asarray(tam, float), np.asarray(r, float) * np.ones(3), c, c2))


def tan_xa(k, O, muc=4):
    """Tán bản xa: một lưới cầu căng ra tới mặt ngoài của mọi vòm nên không có chỗ cắt nhau; khe giữa vòm sẫm, chỏm sáng."""
    from thu_vien import _cau
    P, F = _cau(muc)
    P, O = P / np.linalg.norm(P, axis=1, keepdims=True), np.asarray(O, float)
    R = []
    for t, r, *_ in VOM:  # khoảng cách từ O theo hướng P tới mặt ngoài từng vòm
        o, d = (O - t) / r, P / r
        A, B, D = (d * d).sum(1), (d * o).sum(1), (o * o).sum() - 1
        q = B * B - A * D
        R.append(np.where(q > 0, (-B + np.sqrt(np.maximum(q, 0))) / A, 0))
    R = np.array(R)
    xa = np.log(np.exp(R * 1.6).sum(0)) / 1.6  # nối mềm các vòm
    V0 = O + P * xa[:, None]
    n = sum(np.sin(V0 @ np.array(h) + p) for h, p in (((1.5, .7, .4), 0), ((-.5, 1.3, 1.4), 2), ((.9, -1.5, 1.2), 4))) / 3
    V = O + P * (xa * (1 + .035 * n))[:, None]
    ke = np.sort(R, 0)
    khe = np.clip((ke[-1] - ke[-2]) / 2.2, 0, 1)  # 0 ở chỗ hai vòm giáp nhau
    cao = np.clip((V[:, 1] - V[:, 1].min()) / np.ptp(V[:, 1]), 0, 1)
    s = np.clip(.02 + .5 * cao + .34 * khe * (P[:, 1] > -.35) + .42 * n, 0, 1)
    with k.chi("xa"), k.chat("phang"):
        k.them(V, F, tron(mau("#2c4a1c"), mau("#86ad45"), s))


k = ct.bat_dau("cay-da-cuoi")  # cây đa cao 22 m của chú Cuội, rễ phụ buông thành rèm
dang = [((math.cos(i * TAU / 8 + .3) * (6.6 + 1.5 * (i % 3)), 12.2 + 1.5 * (i % 3), math.sin(i * TAU / 8 + .3) * (6.6 + 1.5 * (i % 3))), (4.6, 3.0, 4.6)) for i in range(8)]
ct.mui = mui_gom
dang = [((0, 17.2, 0), (5.6, 4.4, 5.6))] + dang + [((3.4, 18, 2.4), (4, 3.2, 4)), ((-3.6, 18.2, -1.8), (4.2, 3.2, 4.2))]
ct.cay(k, [(0, -.5, 0), (.25, 3, .1), (0, 6.2, .1), (0, 8.2, 0)], [2.0, 1.55, 1.35, 1.2], dang, n=14, co=5.6, vo="#7d7264", vo2="#8f8474", re=9, xoe=1.1, canh=22, sac=("#d8e2bc", "#fffbd8"), nhanh=3, chum=6, sang=1.9)
ct.mui = mui_cu
tan_xa(k, (0, 14, 0))
ct.re_noi(k, 1.9, 3.6, 9, "#7d7264", 1.3)
r_ = np.random.default_rng(3)
for i in range(16):  # rễ phụ: rễ già chạm đất to như thân, bện nhiều sợi; rễ non lơ lửng
    a, L = i * 2.39996, r_.uniform(2.8, 7.4)
    x, z = math.cos(a) * L, math.sin(a) * L
    cham = i % 2 == 0
    for j in range(2 if cham else 1):
        dx, dz = r_.normal(0, .16, 2)
        ct.ong(k, "#85796a", [(x + dx, 11.4, z + dz), (x * 1.01 - dz, 7, z - dx), (x + dz * 1.3, 3, z + dx), (x * .98 + dx * 2.6, -.3 if cham else 1.8 + i * .2, z + dz * 2.6)], [.12, .09, .1, .2] if cham else [.07, .05, .03, .01], 5 if cham else 4, 4, xa=cham and j == 0)
    if not cham:
        for j in range(3):
            q = r_.normal(0, .7, 2)
            ct.ong(k, "#6f6253", [(x + q[0], 11, z + q[1]), (x + q[0] * 1.1, 7, z + q[1]), (x + q[0], r_.uniform(2.5, 6), z + q[1])], [.035, .025, .006], 3, 3, xa=False)
vua_bao(k, (-13.48, -0.52, -11.66), (14.61, 22.32, 16.01))
k.xong(ao=3, dam=.7, tia=10, goc_nhon=82, xa=1950)

k = Khoi("sap-den")  # sạp bán lồng đèn 4,4 x 2,6 m, mặt trước +z
with k.chat("go"):
    for i in range(14):  # quầy đóng ván đứng
        k.hop(GO2, -1.95 + i * .3, .5, 1.12, .285, .96, .03, lech=.12)
    for s in (-1, 1):
        k.hop(GO2, s * 2.08, .5, .7, .03, .96, .82, lech=.1)
    for z in (.32, .61, .9, 1.19):
        k.hop(GO, 0, 1.03, z - .06, 4.4, .045, .28, lech=.1)
    for i in range(4):  # kệ sau
        k.hop(GO2, 0, .5 + i * .55, -.92, 4.1, .04, .3, lech=.1)
with k.chat("vai"):  # phông vải đỏ xếp nếp
    u = np.linspace(0, 1, 49)
    V = np.concatenate([np.stack([-2.1 + 4.2 * u, 0 * u + y, -1.12 + .035 * np.sin(u * 75) * (1 if y < 2 else .4)], 1) for y in (.02, 1.3, 2.75)])
    F = [[j * 49 + i, j * 49 + i + 1, (j + 1) * 49 + i + 1, (j + 1) * 49 + i] for j in range(2) for i in range(48)]
    k.them(V, F, "#7d2a24"); k.them(V, [f[::-1] for f in F], "#6a231e")
with k.chat("go-tron"):
    for x in (-2.1, 2.1):
        for z, y1 in ((-1.15, 3.12), (1.2, 2.76)):
            k.ong(TRE, [(x, 0, z), (x, y1, z)], .042, 7)
    for z, y in ((-1.2, 3.12), (1.2, 2.76), (0, 2.94)):
        k.ong(TRE, [(-2.45, y, z), (3.12, y, z)], .032, 6)
    k.ong(TRE, [(-2.3, 2.5, 1.1), (2.3, 2.5, 1.1)], .02, 6)
with k.chat("vai"):  # mái bạt võng giữa hai xà, diềm hình răng sò
    u, w = np.linspace(0, 1, 33), np.linspace(0, 1, 9)
    M = np.array([[(-2.45 + 5.6 * a, 3.25 - .46 * b - .07 * abs(math.sin(b * TAU)) - .03 * math.sin(a * 5 * math.pi) ** 2, -1.4 + 3.06 * b) for a in u] for b in w]).reshape(-1, 3)
    F = [[(j + 1) * 33 + i, (j + 1) * 33 + i + 1, j * 33 + i + 1, j * 33 + i] for j in range(8) for i in range(32)]
    for t in range(2):
        f = [q for q in F if (q[3] % 33) // 4 % 2 == t]
        k.them(M, f, (DO, KEM)[t]); k.them(M - (0, .01, 0), [q[::-1] for q in f], ("#7d2a24", "#a89e88")[t])
    for i in range(16):
        x = -2.45 + i * .35
        a = np.linspace(0, math.pi, 6)
        P = [(x, 2.76, 1.68), (x + .35, 2.76, 1.68)] + [(x + .175 + .175 * math.cos(q), 2.6 - .13 * math.sin(q), 1.71) for q in a]
        for f in ([[1, 0, 7, 6, 5, 4, 3, 2]], [[2, 3, 4, 5, 6, 7, 0, 1]]):
            k.them(P, f, (DO, KEM)[i // 2 % 2])
for i, x in enumerate((-1.7, -.85, 0, .85, 1.7)):
    with k.chat("vai"), k.chi("gan"):
        k.ong("#4a3a2c", [(x, 2.5, 1.1), (x, 2.42, 1.1)], .006, 4)
    if i % 2:
        ca_chep(k, x, 2.12, 1.1, .34, ("#c4482a", HONG)[i // 2 % 2], ry=1.2, ky=False)
    else:
        sao5(k, x, 2.08, 1.1, .33, SAC[i], VANG if i else "#d9cdb4")
for i in range(6):  # đèn lồng lụa có gân trên quầy
    x = -1.7 + i * .68
    a = np.linspace(.32, math.pi - .32, 9)
    with k.o("den"), k.chat("vai", co=.4):
        k.tien(SAC[i], [(1.27 - .2 * math.cos(q), .18 * math.sin(q)) for q in a], 20, tam=(x, .7), nep=.006, so_nep=10, dau=False)
    with k.chat("go-tron"):
        for y in (1.075, 1.465):
            k.tru("#5e3f2a", x, y, .7, .062, .062, .03, 12)
    with k.chat("vai"), k.chi("gan"):
        k.ong(VANG, [(x, 1.48, .7), (x + .01, 1.62, .7)], .006, 4)
for i in range(4):
    sao5(k, -1.5 + i, 1.72, -.72, .27, SAC[(i + 2) % 6])
for i in range(9):  # hộp nến, mặt nạ giấy bồi trên kệ
    with k.chat("son"):
        k.hop(SAC[(i * 5) % 6], -1.75 + i * .43, .62, -.9, .28, .2, .2, lech=.1)
nhe_xong(k, dam=.4, tia=10, xa=2200)

k = Khoi("den-sao")  # cột đèn ông sao cao 5 m
with k.chat("be-tong"):
    k.tien("#8d897f", [(0, .3), (.1, .29), (.14, .22), (.3, .2)], 16)
with k.chat("kim-loai"):
    k.tien("#3b3a40", [(.28, .15), (.34, .15), (.38, .1), (.8, .085), (.86, .1), (.92, .072), (3.2, .055), (3.26, .075), (3.32, .055), (3.88, .05)], 14)
    for i in range(4):
        a = i * TAU / 4 + .78
        k.tru("#77736a", math.sin(a) * .125, .37, math.cos(a) * .125, .014, .014, .05, 6)
sao5(k, 0, 4.6, 0, .72, DO)
with k.chat("vai"):  # nơ lụa hồng buộc cổ cột, đuôi rủ
    for t in (1, -1):
        for z in (1, -1):
            P = np.array([(0, 3.86, .06 * z), (t * .1, 3.72, .09 * z), (t * .15, 3.45, .06 * z), (t * .1, 3.1, .08 * z)])
            V = np.concatenate([P - (.035, 0, 0), P + (.035, 0, 0)])
            f = [[i, i + 4, i + 5, i + 1] for i in range(3)]
            k.them(V, f, HONG); k.them(V, [q[::-1] for q in f], HONG)
    k.vanh(HONG, 0, 3.86, 0, .06, .02, canh=12, ngang=5)
nhe_xong(k, dam=.3, tia=8)

k = Khoi("den-ca")  # đèn cá chép khổng lồ dài 8 m trên giá tre
with k.chat("go-tron"):
    for x in (-1.3, 1.3):
        for z in (-1.8, 1.8):
            q = np.linspace(0, 1, 25)
            k.ong(TRE, np.c_[x * (1.4 - q), 3.3 * q, 0 * q + z], np.where(np.arange(25) % 4 == 2, .098, .084), 8, c2=TRE2)
    for z in (-1.8, 1.8):
        k.ong(TRE2, [(-1.4, 1.0, z), (1.4, 1.0, z)], .06, 7)
    for x in (-1.3, 1.3):
        k.ong(TRE2, [(x * 1.18, .75, -2), (x * 1.18, .75, 2)], .06, 7)
    k.ong(TRE, [(0, 3.25, -2.5), (0, 3.25, 2.5)], .1, 8)
with k.chat("tranh"):  # dây thừng buộc mối
    for z in (-1.8, 1.8):
        for j in range(4):
            k.vanh("#8a7448", 0, 3.18 + .03 * j, z + .04 * (j - 1.5), .15, .022, rx=1.57, canh=12, ngang=5)
ca_chep(k, 0, 5, 0, 4)
nhe_xong(k, dam=.35, tia=8)

k = Khoi("hang-rao")  # một đoạn rào cây xén 5,6 x 0,9 m, cao 2,3 m
with k.chat("gach-via"):
    k.hop("#8f897e", 0, .07, .46, 5.7, .18, .1).hop("#8f897e", 0, .07, -.46, 5.7, .18, .1)
with k.chat("dat"):
    hop_nhe(k, "#4a3c2e", 0, .07, 0, 5.66, .14, .86)
with k.chat("co", co=.7), k.o("goc"), k.chi("gan"):
    hop_nhe(k, "#2b3d20", 0, 1.18, 0, 5.5, 2.1, .66)  # lõi tối sau lớp lá
r_ = np.random.default_rng(6)
P, N = [], []
for s in (1, -1):
    for i in range(16):
        for j in range(4):
            P.append((-2.55 + i * .33 + .17 * (j % 2) + r_.normal(0, .1), .4 + j * .53 + r_.normal(0, .12), s * (.41 + r_.uniform(-.03, .03)))); N.append((r_.normal(0, .35), r_.normal(0, .3), s))
for i in range(12):
    for z in (-.2, .2):
        P.append((-2.5 + i * .455, 2.16 + r_.normal(0, .03), z)); N.append((r_.normal(0, .25), 1, r_.normal(0, .25)))
for s in (1, -1):
    for j in range(4):
        P.append((s * 2.66, .42 + j * .55, 0)); N.append((s, .2, 0))
ct.the(k, np.array(P), np.array(N), .78, ct.TAN, np.tile(mau("#c9d6ae"), (len(P), 1)) * r_.uniform(.8, 1.2, (len(P), 1)))
with k.chat("la-xanh"), k.chi("gan"):
    for i in range(7):
        for s in (1, -1):
            ct.bong(k, (-2.4 + i * .8, .7 + .55 * ((i + (s > 0)) % 3), .53 * s), (0, .3, s), .07, 5, ("#e6ddd0", HONG, VANG)[i % 3], "#f0e8d8")
with k.chi("xa"):
    # một vỏ kín cắt phẳng, mặt gợn nhẹ, mảng lá sáng tối loang
    m_ = [(.12, .40), (.65, .44), (1.2, .45), (1.75, .44), (2.2, .40), (2.34, .2), (2.34, -.2), (2.2, -.40), (1.75, -.44), (1.2, -.45), (.65, -.44), (.12, -.40)]
    n, m = 20, len(m_)
    V = np.array([(-2.7 + 5.4 * i / (n - 1), y + r_.normal(0, .035) * (y > .2), z + r_.normal(0, .035)) for i in range(n) for y, z in m_])
    C = np.array([tron("#2a421c", "#6d8d44", float(np.clip(.42 + r_.normal(0, .26) + .13 * (y - 1.2), 0, 1))) for i in range(n) for y, z in m_])
    F = [[i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1] for i in range(n - 1) for j in range(m - 1)]
    k.them(V, F + [list(range(m)), list(range((n - 1) * m, n * m))[::-1]], C)
vua_bao(k, (-2.85, 0, -0.54), (2.85, 2.42, 0.54))
k.xong(ao=.8, dam=.5, tia=10, goc_nhon=82, xa=620)

k = Khoi("dinh-nguyet")  # dinh thự Bà Nguyệt 24 x 10 m, mặt tiền +z có cửa tròn như trăng
giam(k)
with k.chat("da"):
    k.hop("#9d978b", 0, .25, 0, 25, .5, 12, vat=.03).hop("#b0aa9c", 0, .54, 0, 24.7, .12, 11.7, vat=.02)
    for i in range(3):
        k.hop("#a39d90", 0, .1 + i * .2, 7.0 - i * .35, 7, .2, .76, vat=.02)
with k.o("tuong"), k.chat("voi"):
    k.hop("#ffffff", 0, 3, 0, 22, 4.8, 8.98, vat=.02)
    k.hop("#ffffff", 0, 7.4, -.6, 13, 3.6, 7, vat=.02)
with k.chat("da"):
    k.hop("#8a857a", 0, .85, 0, 22.1, .5, 9.1, vat=.02)
for x in np.linspace(-10.4, 10.4, 8):
    if abs(x) > 2.5:
        cot_go(k, float(x), 5.25, .6, 5.35, .2, "#4a2f3a")
with k.chat("go"):
    k.hop("#4a2f3a", 0, 5.28, 5.25, 21.6, .3, .2, vat=.01)
    for x in np.linspace(-10.4, 10.4, 8):
        if abs(x) > 2.5:  # bẩy hiên chạm gỗ
            k.hop("#4a2f3a", float(x), 5.05, 4.95, .12, .22, 1.0, rx=.12)
for x in (-8.9, -5.9, 5.9, 8.9):
    cua_buc_ban(k, x, 1.1, 4.5, 2.2, 3.1, 4, c="#4a2f3a")
for x in (-4.6, -1.55, 1.55, 4.6):
    cua_buc_ban(k, x, 6.75, 2.9, 1.9, 1.9, 4, c="#4a2f3a")
for s in (1, -1):
    for z in (-2.6, .2, 3):
        cua_buc_ban(k, s * 11.0, 1.4, z, 1.6, 2.6, 3, ry=s * math.pi / 2, c="#4a2f3a")
for x in (-6.5, 0, 6.5):
    cua_buc_ban(k, x, 1.3, -4.5, 1.8, 2.7, 2, ry=math.pi, c="#4a2f3a")
with k.o("den"), k.chat("nhua"):  # cửa tròn như trăng rằm
    a = np.linspace(0, TAU, 40, endpoint=False)
    k.them([(math.cos(q) * 1.8, 2.7 + math.sin(q) * 1.8, 4.53) for q in a], [list(range(40))], "#d9b06a")
with k.chat("da"):
    k.vanh("#a39d90", 0, 2.7, 4.52, 1.95, .16, rx=math.pi / 2, canh=36, ngang=8)
with k.chat("go-tron"):
    k.vanh("#4a2f3a", 0, 2.7, 4.58, 1.76, .06, rx=math.pi / 2, canh=36, ngang=5)
    for i in range(-5, 6):  # song cửa hai bên lối vào
        x = i * .3
        if abs(x) > .8:
            h = math.sqrt(1.76 ** 2 - x * x)
            k.hop("#4a2f3a", x, 2.7, 4.57, .04, 2 * h, .04)
    for y in (3.35, 3.95):
        k.hop("#4a2f3a", 0, y, 4.57, 2 * math.sqrt(1.76 ** 2 - (y - 2.7) ** 2), .05, .05)
with k.chat("go"):
    for s in (1, -1):
        k.hop("#3f2830", s * .37, 1.95, 4.58, .72, 2.35, .06)
        with k.chat("go-tron"):
            k.vanh("#a8823a", s * .1, 1.95, 4.64, .07, .012, rx=1.57, canh=14, ngang=5)
mai_ngoi(k, 24.6, 12.4, 2.3, 14.5, 5.4, up=.55, cot=.95, hang=4, c1="#524a62", o="goc", bo="#8a8494")
mai_ngoi(k, 14.6, 8.6, 2.2, 9.6, 9.15, up=.6, cot=.95, hang=4, c1="#524a62", o="goc", bo="#8a8494", dau_dao=.6)
for x in (-9, 9, -4.2, 4.2):  # đèn lồng hiên
    a = np.linspace(.35, math.pi - .35, 7)
    with k.o("den"), k.chat("nhua"):
        k.tien("#c98a3a", [(4.5 - .3 * math.cos(q), .26 * math.sin(q)) for q in a], 16, tam=(x, 5.75), nep=.01, so_nep=8)
    with k.chat("go-tron"):
        k.ong("#7d2a24", [(x, 4.22, 5.75), (x, 3.9, 5.75)], [.03, .045], 6)
        k.ong("#3a3028", [(x, 4.78, 5.75), (x, 5.45, 5.75)], .012, 4)
with k.o("sang"), k.chat("nhua"):  # vầng trăng trên nóc
    k.vanh("#d9cda0", 0, 13.1, -.6, 1.2, .2, rx=math.pi / 2, canh=30, ngang=8)
with k.chat("da"):
    k.hop("#8a8494", 0, 11.6, -.6, .9, .7, .5)
nhe_xong(k, dam=.5, xa=3500)

k = Khoi("mam-co")  # mâm cỗ trông trăng dài 5 m
giam(k, sai=.0032, be=.06)
with k.chat("go"):
    for i in range(5):
        k.hop(GO2, 0, .745, -.68 + i * .34, 5, .05, .33, lech=.08)
    for z in (-.7, .7):
        k.hop(GO, 0, .66, z, 4.7, .12, .05)
    for x in (-2.2, 2.2):
        k.hop(GO, x, .66, 0, .05, .12, 1.4)
        for z in (-.65, .65):
            k.hop(GO, x, .36, z, .11, .72, .11)
with k.chat("vai"):  # khăn trải đỏ rủ mép
    u = np.linspace(0, 1, 61)
    H = [(-.88, .56), (-.875, .72), (-.85, .776), (.85, .776), (.875, .72), (.88, .56)]
    V = np.concatenate([np.stack([-2.25 + 4.5 * u, 0 * u + y + (0 if y > .6 else .02 * np.sin(u * 40)), z + 0 * u + np.sign(z) * (0 if y > .7 else .015 * np.sin(u * 55) - .015)], 1) for z, y in H])
    F = [[(j + 1) * 61 + i, (j + 1) * 61 + i + 1, j * 61 + i + 1, j * 61 + i] for j in range(5) for i in range(60)]
    k.them(V, F, "#8f2420"); k.them(V - (0, .004, 0), [f[::-1] for f in F], "#6a1c18")


def dia(x, z, r, y=.778):
    with k.chat("men"):
        k.tien("#dcd8cc", [(y, r * .55), (y + .012, r * .6), (y + .03, r * .92), (y + .042, r), (y + .036, r * .97), (y + .02, r * .6), (y + .018, .001)], 24, tam=(x, z), dau=False)


dia(-1.35, .2, .52)
for i in range(3):  # tháp bánh nướng: thành bánh khía cánh hoa, mặt có hoa văn
    for j in range((5, 3, 1)[i]):
        a = j * TAU / (5, 3, 1)[i] + i * .5
        x, z, y = -1.35 + math.cos(a) * (.31, .19, 0)[i], .2 + math.sin(a) * (.31, .19, 0)[i], .81 + i * .115
        with k.chat("dat-nung", co=.5):
            k.tien("#b0692c", [(y, .15), (y + .02, .165), (y + .085, .168), (y + .11, .155), (y + .104, .125), (y + .104, .001)], 12, tam=(x, z), nep=.006, so_nep=8, dau=False)
            for q in range(6 if (i == 2 or j < 2) else 0):
                k.cau("#8f4f20", x + math.cos(q * TAU / 6) * .065, y + .105, z + math.sin(q * TAU / 6) * .065, .03, .008, .018, 0, xoay_=(0, -q * TAU / 6, 0))
dia(0, 0, .42); dia(1.08, .08, .4); dia(-.45, -.42, .36)
with k.chat("nhua"):  # bưởi, quả dáng quả lê, vỏ sần
    for x, y, z, r, c in ((-.03, 1.06, .06, .235, "#9aa048"), (.2, .985, -.16, .16, "#a8a850")):
        k.tien(c, [(y - r, r * .15), (y - r * .85, r * .6), (y - r * .4, r * .97), (y, r), (y + r * .5, r * .82), (y + r * .9, r * .42), (y + r * 1.12, r * .16), (y + r * 1.1, .001)], 22, tam=(x, z), dau=False)
        k.ong("#5a4a2a", [(x, y + r * 1.08, z), (x + .01, y + r * 1.3, z)], .012, 5)
with k.chat("men"):  # hồng, cam, na
    for x, z, r, c in ((.92, .05, .12, "#c4561e"), (1.16, -.08, .115, "#b8401c"), (1.2, .2, .12, "#c4561e"), (1.0, .27, .11, "#b8401c"), (1.08, .1, .11, "#c96a22")):
        y = .82 + r * .8 + (.17 if x == 1.08 else 0)
        k.tien(c, [(y - r * .8, r * .3), (y - r * .5, r * .85), (y, r), (y + r * .5, r * .84), (y + r * .75, r * .4), (y + r * .68, .001)], 18, tam=(x, z), dau=False)
with k.chat("la-xanh"), k.chi("gan"):
    for x, z, y in ((.92, .05, .985), (1.16, -.08, .97), (1.2, .2, .985), (1.0, .27, .965), (1.08, .1, 1.145)):
        ct.bong(k, (x, y, z), (0, 1, 0), .05, 4, "#5a6a34", "#7a7a44", rong=.7, ngua=.2)
with k.chat("nhua"):  # nải chuối
    for t in range(2):
        for i in range(8):
            q = (i - 3.5) / 3.5
            g = np.array((-.45, .84 + t * .13, -.62 + t * .05))
            k.ong("#c9a838", [g, g + (q * .12, .03, .08), g + (q * .2, .035, .2), g + (q * .23, .09, .33), g + (q * .235, .13, .38)], [.014, .03, .034, .026, .008], 7, c2="#a8a040")
sao5(k, -2.1, 1.35, -.3, .3, DO)
with k.chat("go-tron"):
    k.ong(TRE, [(-2.1, .78, -.3), (-2.1, 1.1, -.3)], .012, 6)
    k.tien(GO, [(.775, .12), (.8, .12), (.82, .03)], 14, tam=(-2.1, -.3))
with k.tai(1.8, .775, .1, ry=-.6, s=.42):  # thỏ bột nặn: thỏ ngồi thật thu nhỏ
    tho_ngoi(k, tg=1900)
with k.chi("xa"):  # đồ trên mâm bé nên bản xa bỏ mất, dựng khối thay để đứng xa vẫn thấy mâm đầy
    with k.chat("son"):
        for x in (-2.2, 2.2):
            for z in (-.65, .65):
                k.hop(GO, x, .36, z, .11, .72, .11)
        for i in range(3):
            k.tien("#b0692c", [(.81 + i * .115, (.47, .35, .16)[i]), (.92 + i * .115, (.46, .34, .15)[i])], 10, tam=(-1.35, .2))
        for x, y, z, r, c in ((.2, .985, -.16, .16, "#a8a850"), (.92, .92, .05, .12, "#c4561e"), (1.16, .91, -.08, .115, "#b8401c"), (1.2, .92, .2, .12, "#c4561e"), (1.0, .91, .27, .11, "#b8401c"), (1.08, 1.08, .1, .11, "#c96a22")):
            k.cau(c, x, y, z, r, r, r, 1)
        k.cau("#c9a838", -.45, .9, -.46, .18, .1, .2, 1)
        k.cau("#efece6", 1.82, .92, .06, .09, .14, .13, 1).cau("#efece6", 1.75, 1.08, .16, .05, .09, .06, 1)
        k.tien(DO, [(1.08, .02), (1.35, .3), (1.62, .02)], 5, tam=(-2.1, -.3))
nhe_xong(k, dam=.4, tia=10, xa=2600)

k = Khoi("tho-ngoc")  # thỏ ngọc cao 1 m, mặt nhìn +z
tho_ngoi(k)
nhe_xong(k, dam=.3, tia=8)

k = Khoi("den-ong-sao")  # đèn ông sao cầm tay, cán ở gốc toạ độ
with k.chat("go-tron"):
    q = np.linspace(0, 1, 13)
    k.ong(TRE, np.c_[0 * q, .52 * q, .54 * q], np.where(np.arange(13) % 4 == 2, .0125, .0105), 7, c2=TRE2)
sao5(k, 0, .52, .56, .24, DO, day=.3)
nhe_xong(k, dam=.2)

k = Khoi("den-keo-quan")  # đèn kéo quân khổng lồ, quay quanh trục đứng
a = np.arange(8) * TAU / 8


def hinh_cat(P, c="#2c1518"):
    """Hình giấy cắt: đa giác phẳng, áp sát mặt giấy."""
    k.them([(x, y, 0) for x, y in P], [list(range(len(P)))], c)


NGUOI = [(-.13, 0), (-.05, 0), (.0, .42), (.07, 0), (.16, 0), (.1, .55), (.13, .95), (.3, 1.12), (.27, 1.18), (.08, 1.1), (.05, 1.16), (.1, 1.26), (.07, 1.38), (.18, 1.4), (0, 1.56), (-.18, 1.4), (-.07, 1.38), (-.1, 1.26), (-.05, 1.16), (-.16, 1.08), (-.24, .8), (-.18, .78), (-.12, .95), (-.12, .5)]
NGUA = [(-.42, 0), (-.36, 0), (-.3, .34), (-.2, .46), (.12, .46), (.24, .3), (.36, .1), (.42, .14), (.32, .36), (.34, .62), (.5, .84), (.62, .74), (.67, .8), (.52, 1.04), (.47, 1.13), (.42, 1.04), (.26, .84), (.1, .74), (-.3, .76), (-.44, .68), (-.55, .4), (-.6, .42), (-.52, .74), (-.38, .8), (-.42, .4)]
for i in range(8):
    q = a[i] + TAU / 16
    with k.tai(math.sin(q) * 1.85, 0, math.cos(q) * 1.85, ry=q):
        with k.o("den"), k.chat("vai", co=.8):
            hop_nhe(k, ("#d0954a", "#c98238")[i % 2], 0, 2.1, -.02, 1.52, 2.8, .02)
        with k.chat("go-tron"):  # khung nan chia ô
            for x in (-.62, .62):
                hop_nhe(k, "#7a2a1c", x, 2.1, .02, .035, 2.9, .035)
            for y in (.8, 1.05, 3.1, 3.4):
                hop_nhe(k, "#7a2a1c", 0, y, .02, 1.5, .035, .035)
            for x in (-.4, -.13, .13, .4):
                for y in (.92, 3.25):
                    hop_nhe(k, "#7a2a1c", x, y, .02, .03, .28, .03)
        with k.chat("vai"), k.tai(0, 1.12, .012, s=1.12 if i % 2 else 1.1):
            hinh_cat(NGUOI if i % 2 else NGUA)
            if i % 2 == 0:  # người cưỡi ngựa
                with k.tai(-.05, .12, .002, s=.62):
                    hinh_cat(NGUOI[8:])
with k.chat("go-tron"):
    for i in range(8):
        x, z = math.sin(a[i]) * 2, math.cos(a[i]) * 2
        k.tien("#7a2a1c", [(.55, .07), (.7, .085), (.78, .06), (3.4, .06), (3.5, .085), (3.6, .07)], 10, tam=(x, z))
    k.tien("#6a2418", [(.2, 1.35), (.24, 1.5), (.36, 1.5), (.4, 2.0), (.52, 2.18), (.62, 2.2), (.66, 2.1)], 8, dau=True)
    k.tien("#6a2418", [(3.55, 2.12), (3.6, 2.3), (3.7, 2.3), (3.72, 2.1)], 8)
with k.chat("vai"):  # chao giấy tám múi có gân
    k.tien("#8f2a20", [(3.7, 2.35), (3.86, 2.0), (4.12, 1.45), (4.44, .86), (4.7, .4), (4.8, .16)], 8)
with k.chat("go-tron"):
    for i in range(8):
        k.ong("#b08a3c", [(math.sin(a[i]) * r_ * 1.01, y + .01, math.cos(a[i]) * r_ * 1.01) for y, r_ in ((3.7, 2.35), (3.86, 2.0), (4.12, 1.45), (4.44, .86), (4.7, .4))], .028, 5)
        d = np.array([math.sin(a[i]), 0, math.cos(a[i])])
        k.ong("#b08a3c", [d * 2.25 + (0, 3.7, 0), d * 2.5 + (0, 3.76, 0), d * 2.6 + (0, 3.92, 0)], [.05, .04, .015], 6)
    k.tien("#b08a3c", [(4.76, .17), (4.82, .2), (4.86, .1), (4.93, .13), (5, .02)], 12)
with k.chat("vai"):  # tua chỉ
    for i in range(8):
        d = np.array([math.sin(a[i]), 0, math.cos(a[i])]) * 2.55
        k.ong(VANG, [d + (0, 3.8, 0), d + (0, 3.5, 0)], .01, 4).cau("#8f2a20", d[0], 3.48, d[2], .05, muc=1)
        k.tien(VANG, [(3.08, .055), (3.3, .045), (3.46, .02)], 9, tam=(d[0], d[2]))
nhe_xong(k, dam=.4, tia=10)

THEP, THEP2, DONG = "#4d5766", "#69737f", "#a07a34"


def dinh_tan(k, P, r=.045, c="#8b9097"):
    """Hàng đinh tán đầu tròn."""
    with k.chi("gan"):
        for x, y, z in P:
            k.cau(c, x, y, z, r, muc=1)


k = Khoi("luon-dau")  # đầu Lươn Máy dài 6 m bằng thép tán đinh, há miệng về +z, gáy ở z = -2.6
TREN = [(.0, -3.0, 1.1, 1.05, 1.0), (.05, -2.2, 1.58, 1.42, 1.4), (.15, -1.0, 1.7, 1.45, 1.35), (.35, 0, 1.62, 1.2, .8), (.5, 1.1, 1.42, .9, .42), (.55, 2.2, 1.12, .68, .34), (.52, 3.0, .72, .42, .28), (.5, 3.3, .3, .18, .15)]
with k.chat("kim-loai", co=1.4):
    V, F = loft(TREN, 32, 4, vuong=2.5)
    k.them(V, F, to_mau(V, THEP, [((0, 1.6, 0), (1.2, .9, 4), "#39424f", .4), ((0, -.6, -1), (1.8, .7, 2), THEP2, .4)], co=1.5, bien=.14))
    with k.tai(0, -.35, 0, rx=.34):
        V, F = loft([(-.5, -1.2, 1.2, .3, .5), (-.5, 0, 1.36, .3, .5), (-.45, 1.2, 1.18, .3, .46), (-.4, 2.2, .86, .28, .4), (-.36, 2.85, .5, .22, .26), (-.35, 3.02, .2, .1, .1)], 28, 4, vuong=2.8)
        k.them(V, F, to_mau(V, THEP, [((0, -.9, 1), (1.3, .35, 3), THEP2, .4)], co=1.5, bien=.14))
    for z in (-2.05, -1.0, .05):  # nẹp nối các tấm vỏ
        T = noi_suy(np.array(TREN), 8)
        y, zz, rg, tr, du = T[np.argmin(np.abs(T[:, 1] - z))]
        V, F = loft([(y, zz - .09, rg + .035, tr + .035, du + .035), (y, zz + .09, rg + .035, tr + .035, du + .035)], 32, 1, vuong=2.5)
        k.them(V, F[:32], THEP2)
        q = np.linspace(0, TAU, 28, endpoint=False)
        mu = lambda v: np.sign(v) * np.abs(v) ** .8
        dinh_tan(k, [(mu(math.cos(b)) * (rg + .05), y + mu(math.sin(b)) * ((tr if math.sin(b) > 0 else du) + .05), zz) for b in q], .04)
with k.chat("cao-su"):  # họng tối, lưỡi cao su
    V, F = loft([(-.15, -1.2, 1.3, .7, .7), (-.15, .3, 1.25, .55, .6), (-.05, .9, 1.0, .35, .4)], 20, 2)
    k.them(V, F, "#33161a")
    V, F = loft([(-.62, 0, .6, .14, .1), (-.85, 1.2, .62, .14, .1), (-1.05, 2.0, .4, .1, .08), (-1.1, 2.3, .15, .04, .04)], 14, 3)
    k.them(V, F, "#7a2632")
with k.chat("thep"):  # răng thép hình nêm
    with k.tai(0, -.35, 0, rx=.34):
        for i in range(8):
            for s in (1, -1):
                k.ong("#b8b6ac", [(s * (1.16 - .05 * i - .009 * i * i), -.22, .3 + i * .33), (s * (1.12 - .05 * i - .009 * i * i), .05, .32 + i * .33), (s * (1.02 - .05 * i - .009 * i * i), .32, .26 + i * .33)], [.13, .09, .008], 6)
    for i in range(8):
        for s in (1, -1):
            k.ong("#b8b6ac", [(s * (1.36 - .045 * i - .009 * i * i), .22 + .01 * i, .7 + i * .3), (s * (1.32 - .045 * i - .009 * i * i), -.02, .72 + i * .3), (s * (1.24 - .045 * i - .009 * i * i), -.24, .66 + i * .3)], [.12, .085, .008], 6)
for s in (1, -1):  # mắt đèn pha viền đồng, có chớp che
    with k.tai(s * 1.36, 1.0, 1.0, ry=s * .95, rx=-.1):
        with k.chat("dong"):
            k.vanh(DONG, 0, 0, .06, .42, .07, rx=math.pi / 2, canh=22, ngang=6)
            for i in range(8):
                b = i * TAU / 8
                k.cau(DONG, math.cos(b) * .42, math.sin(b) * .42, .13, .028, muc=1)
        with k.chat("kim-loai"), k.tai(rx=math.pi / 2):
            k.tien(THEP2, [(-.4, .5), (.03, .47)], 22, dau=False)
        with k.o("sang"), k.chat("men"):
            k.cau("#e0b040", 0, 0, .0, .39, .39, .2, 2)
        with k.chat("thep"):
            k.cau("#15161a", 0, 0, .17, .1, .27, .06, 2)
        with k.chat("kim-loai"):
            V, F = loft([(.2, -.1, .5, .34, .02), (.18, .12, .5, .3, .02), (.2, .26, .44, .2, .02)], 16, 2)
            k.them(V, F, "#39424f")
    with k.chat("ton", co=.5):  # vây tôn gân nổi, mép đồng
        vay_quat(k, [(s * 1.55, .3, -.7), (s * 1.62, 0, -1.2), (s * 1.6, -.3, -1.7)], [(s * 3.25, .75, -1.6), (s * 3.4, .1, -2.4), (s * 2.6, -.5, -2.9)], "#6a4a2c", "#a8702c", hang=3, gon=.07)
    with k.chat("kim-loai"):
        dinh_tan(k, [(s * 1.62, .32 - i * .12, -.75 - i * .19) for i in range(6)], .055, DONG)
with k.chat("ton", co=.5):  # mào lưng
    vay_quat(k, [(0, 1.42, .5), (0, 1.5, -.5), (0, 1.55, -1.4), (0, 1.35, -2.4)], [(0, 2.05, .1), (0, 2.42, -1.1), (0, 2.3, -2.1), (0, 1.8, -3.0)], "#6a4a2c", "#a8702c", hang=3, gon=.06)
with k.chat("kim-loai"):
    k.tien("#2f3238", [(1.2, .34), (2.3, .3), (2.32, .36), (2.44, .36), (2.44, .27), (2.2, .26)], 16, tam=(0, -.4), dau=False)
with k.chat("dong"):  # ống dẫn dầu hai bên hàm
    for s in (1, -1):
        k.ong(DONG, [(s * 1.5, -.5, -1.9), (s * 1.66, -.75, -1.0), (s * 1.42, -.95, -.2), (s * 1.2, -1.15, .7)], .07, 8)
nhe_xong(k, dam=.55, xa=2200)

k = Khoi("luon-dot")  # một đốt thân Lươn Máy, trục dọc theo z, dài 2 m
with k.chat("kim-loai", co=1.4), k.tai(rx=math.pi / 2):
    k.tien(THEP, [(-1.25, .9), (-1.15, 1.12), (-.72, 1.34), (-.7, 1.39), (-.1, 1.43), (.5, 1.4), (.52, 1.36), (.95, 1.3), (1.25, .95)], 30, dau=False)
with k.chat("cao-su"):
    q = np.linspace(0, TAU, 24, endpoint=False)
    for s in (1, -1):
        k.them([(math.cos(b) * .96, math.sin(b) * .96, s * 1.22) for b in q], [list(range(24))[::s]], "#26272a")
with k.chat("cao-su"), k.tai(rx=math.pi / 2):  # khớp xếp cao su hai đầu
    for y in (-1.12, -1.0, 1.02, 1.12):
        k.vanh("#26272a", 0, y, 0, 1.12, .07, canh=30, ngang=5)
with k.chat("dong"):
    k.vanh(DONG, 0, 0, .72, 1.32, .09, rx=math.pi / 2, canh=30, ngang=6)
with k.chat("kim-loai"):
    b = np.linspace(0, TAU, 14, endpoint=False)
    for z, r_ in ((-.55, 1.4), (.38, 1.41)):
        dinh_tan(k, [(math.cos(q) * r_, math.sin(q) * r_, z) for q in b], .042)
    for q in (0, math.pi, -math.pi / 2):  # nắp thăm dầu
        with k.tai(math.cos(q) * 1.4, math.sin(q) * 1.4, -.1, rz=q):
            k.hop("#39424f", 0, 0, 0, .06, .5, .42, vat=.02)
with k.chat("ton", co=.5):
    vay_quat(k, [(0, 1.38, .75), (0, 1.42, .1), (0, 1.32, -.6)], [(0, 1.95, .35), (0, 2.17, -.4), (0, 1.85, -1.1)], "#6a4a2c", "#a8702c", hang=3, gon=.07)
nhe_xong(k, dam=.5, tia=8)

xuat("trang-ram", cach=26)
