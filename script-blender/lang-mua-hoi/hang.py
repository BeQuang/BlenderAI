"""Hang Sơn Rồng: cửa hang, nhũ đá, măng đá, cột đá, rồng đá, đàn đá, xe goòng, ga goòng, dơi, nấm sáng, đèn bão.

Chạy: python3 hang.py  rồi  python3 dong_goi.py
"""
from con_vat import *
import cay_that as ct
import con_vat
from giam_tai import giam
from thu_vien import _cau as bau

def vua_bao(k, lo, hi):
    """Nắn từng phía quanh gốc cho vừa hộp bao mà game đang dùng (chỉ xê dịch vài phần trăm)."""
    co = np.concatenate([V for V, d in zip(k.V, k.D) if d[5] != "xa"])
    a, b = co.min(0), co.max(0)
    for V in k.V:
        for i in range(3):
            am = lo[i] / a[i] if lo[i] < -.005 and a[i] < -.005 else 1
            V[:, i] *= np.where(V[:, i] < 0, am, hi[i] / b[i])


don_canh()
mac_dinh(nau="go-tron", be="dat-nung", xam="da", trang="dat-nung", xanh_la="la-xanh", toi="da")
DA, DA2, DA3, KEM, REU, GO, GO2, SAT, VANG = "#8c8478", "#a89f8f", "#6a6459", "#d8ccb2", "#6f9a55", "#8a5a34", "#b07a48", "#5b6474", "#ffc933"


def tang_da(k, x, y, z, rx, ry, rz, c1=DA3, c2=DA2, muc=2, hat=0.0):
    P, F = bau(muc)
    go = 1 + .16 * np.sin(P[:, 0] * 3.1 + hat * 7) * np.cos(P[:, 2] * 3.7 + P[:, 1] * 2.3 + hat * 3) + .07 * np.sin(P[:, 1] * 8 + hat)
    k.them(P * go[:, None] * (rx, ry, rz) + (x, y, z), F, np.array([tron(mau(c1), mau(c2), float(t)) for t in np.clip((P[:, 1] + 1) / 2 + .1 * np.sin(P[:, 0] * 9 + hat), 0, 1)]))


def nhu(k, x, y, z, r, dai, chieu, c=KEM, c2=DA2, nghieng=0.0, canh=9):
    """Nhũ (chieu = -1) hoặc măng (chieu = 1): thân thắt ngấn như nến chảy."""
    n = 8
    d = [(x + nghieng * (i / n) ** 2 * dai, y + chieu * dai * i / n, z) for i in range(n + 1)]
    k.ong(c2, d, [max(.012, r * (1 - i / n) ** .8 * (1 + .14 * math.sin(i * 2.6 + x * 3))) for i in range(n + 1)], canh, c2=c)


# Cửa hang: vòm đá rộng 15 m, miệng tối cao 6 m, dây leo, bảng gỗ và hai đèn bão.
k = Khoi("mieng-hang")
for i in range(11):
    a = math.pi * i / 10
    r = 5.7 + .5 * math.sin(i * 2.3)
    tang_da(k, r * math.cos(a), .4 + 5.6 * math.sin(a), -1.2 + .5 * math.sin(i * 1.7), 2.5 + .5 * math.sin(i * 3.1), 2.2 + .4 * math.cos(i * 2.2), 3.0, hat=i)
for i, (x, y, z, r) in enumerate(((-4.6, 3.2, -4.6, 4.4), (4.4, 3.4, -4.8, 4.6), (0, 7.4, -4.4, 4.2), (-8, 1, -3, 2.6), (8.2, .9, -3.2, 2.8), (0, 3, -7.6, 5.2))):
    tang_da(k, x, y, z, r, r * .92, r, hat=20 + i, muc=3)
k.them([(-4.4, 0, -1.7), (4.4, 0, -1.7), (4.4, 4.2, -1.7), (2.4, 5.9, -1.7), (-2.4, 5.9, -1.7), (-4.4, 4.2, -1.7)], [(0, 1, 2, 3, 4, 5)], "#0b0a10")
for i in range(9):
    x = -3.6 + i * .9
    nhu(k, x, 5.7 - abs(x) * .33, .3 + .3 * math.sin(i * 2), .24 + .06 * (i % 3), .9 + .6 * abs(math.sin(i * 1.9)), -1)
for i in range(12):
    a = math.pi * (.12 + .76 * i / 11)
    x, y = 6.4 * math.cos(a), 1.2 + 6.8 * math.sin(a)
    tang_da(k, x, y, .2, .95, .36, .8, "#4f7f42", "#83b35a", 1, i)
    if i % 2:
        k.ong("#4f7f42", [(x * .82, y - .5, 1.5), (x * .8, y - 1.3, 1.75), (x * .82, y - 2.0 - .5 * math.sin(i), 1.7)], [.05, .045, .02], 5)
for s in (-1, 1):
    k.ong(GO, [(s * 4.6, 0, 2.6), (s * 4.6, 2.3, 2.6), (s * 4.1, 2.5, 2.6)], .07, 6)
    k.tru(SAT, s * 4.1, 2.38, 2.6, .05, .16, .12, 8).tru(SAT, s * 4.1, 1.94, 2.6, .15, .15, .05, 8)
    with k.o("sang"):
        k.tru("#e8791f", s * 4.1, 2.15, 2.6, .12, .12, .34, 8)
k.hop(GO, 6.6, .75, 2.6, .14, 1.5, .14); k.hop(GO2, 6.6, 1.5, 2.68, 2.1, .8, .1)
for i in range(3):
    k.hop("#5a3a20", 6.6, 1.68 - i * .19, 2.74, 1.5 - i * .3, .06, .03)
k.xong(dam=.35, tia=2)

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


VOI, VOI2 = "#8f8570", "#cdbf9f"  # đá vôi: chỗ khô sẫm, chỗ nước chảy sáng


bau_tron, bau = bau, con_vat.bau  # đoạn cửa hang ở trên dùng lưới cầu, từ đây dùng bầu của con_vat


def khoi_nhu(k, x, y, z, r, dai, chieu, c=VOI2, c2=VOI, canh=13, n=15, chat="vua-min", hat_=0, dau=True):
    """Nhũ hoặc măng thật: thân lệch, ngấn không đều, sọc nước chảy dọc, chân loe nhập vào đá."""
    r_ = np.random.default_rng(int(abs(x * 97 + z * 57 + dai * 31) * 10) + hat_)
    T, q = np.linspace(0, 1, n + 1), np.linspace(0, TAU, canh, endpoint=False)
    p1, p2 = r_.uniform(0, 6, 2)
    ngan = 1 + .13 * np.sin(T * dai * 5 + p1) + .06 * np.sin(T * dai * 13 + p2)
    R_ = r * ((1 - T) ** .75 * .86 + .06 + .5 * np.exp(-T * 9)) * ngan
    R_[-1] = r * .015
    V, C = [], []
    for t, rr in zip(T, R_):
        mui = 1 + .11 * np.sin(q * 5 + p1 + t * 1.5) + .06 * np.sin(q * 8 + p2)
        V.append(np.stack([x + np.sin(q) * rr * mui + .05 * dai * t * t * math.cos(p1), 0 * q + y + chieu * dai * t, z + np.cos(q) * rr * mui + .05 * dai * t * t * math.sin(p1)], 1))
        C.append(tron(c2, c, np.clip(.25 + t * .75 + (mui - 1) * 3, 0, 1)) * r_.uniform(.9, 1.06))
    F = [[i * canh + j, i * canh + (j + 1) % canh, (i + 1) * canh + (j + 1) % canh, (i + 1) * canh + j][::chieu] for i in range(n) for j in range(canh)]
    with k.chat(chat, co=.8):
        k.them(np.concatenate(V), F, np.concatenate(C), uv=np.stack([np.tile(q * r, n + 1), np.repeat(T * dai, canh)], 1), vong=TAU * r)


def den_bao(k, x, y, z, h=.42):
    """Đèn bão: bầu dầu, bóng kính phình, khung ống, chụp thông khói, quai. y: đáy đèn."""
    s = h / .42
    with k.tai(x, y, z, s=s):
        with k.chat("kim-loai"):
            k.tien("#6a3a2c", [(0, .1), (.008, .115), (.05, .115), (.07, .1), (.08, .05), (.1, .055), (.115, .07), (.12, .05)], 18)
            k.tien("#6a3a2c", [(.3, .055), (.305, .075), (.33, .07), (.345, .045), (.37, .05), (.385, .07), (.4, .03), (.42, .01)], 18)
            for s_ in (1, -1):
                k.ong("#5c3a30", [(s_ * .1, .06, 0), (s_ * .13, .1, 0), (s_ * .13, .3, 0), (s_ * .09, .36, 0), (s_ * .04, .36, 0)], .011, 6)
            k.vanh("#7d7a74", 0, .2, 0, .095, .004, canh=16, ngang=4)
        with k.o("sang"), k.chat("nhua"):
            k.tien("#e0a050", [(.115, .05), (.15, .078), (.2, .09), (.25, .08), (.3, .05)], 16, dau=False)


k = Khoi("nhu-tran")  # chùm nhũ treo trần, gốc ở y = 0, thả xuống
ct.da(k, (1.5, .5, 1.35), (0, .1, 0), c=("#6f675a", "#a0937c"), muc_reu=0)
for i in range(14):
    a, r = i * 2.4, .33 * math.sqrt(i)
    khoi_nhu(k, r * math.cos(a), .0 if r < .9 else .1, r * math.sin(a), .34 - .017 * i, max(.5, 3.02 - .24 * i + .45 * math.sin(i * 3)), -1)
vua_bao(k, (-1.55, -3.05, -1.41), (1.57, 0.59, 1.49))
k.xong(dam=.55, tia=12, dat=False)

k = Khoi("mang-da")  # cụm măng đá
ct.da(k, (1.4, .34, 1.06), (0, .03, 0), c=("#6f675a", "#a0937c"), muc_reu=.1)
for i in range(9):
    a, r = i * 2.4 + .5, .38 * math.sqrt(i)
    khoi_nhu(k, r * math.cos(a), .12 if r < 1 else 0, r * math.sin(a), .42 - .034 * i, 2.38 - .25 * i, 1, canh=14)
vua_bao(k, (-1.37, -0.27, -1.09), (1.38, 2.5, 1.21))
k.xong(dam=.55, tia=12)

k = Khoi("cot-da")  # cột đá nối nền với trần, cao 10 m, kéo dài được
R = np.array([(0, 1.5), (.4, 1.18), (1.0, .95), (1.6, .82), (3, .68), (4.4, .6), (5.2, .57), (6.4, .66), (7.8, .86), (9.2, 1.22), (9.7, 1.42), (10, 1.62)])
Y, q = np.linspace(0, 10, 46), np.linspace(0, TAU, 40, endpoint=False)
R_ = np.interp(Y, R[:, 0], R[:, 1]) * (1 + .05 * np.sin(Y * 4.1) + .03 * np.sin(Y * 9.7 + 1))
V, C = [], []
for y, rr in zip(Y, R_):  # rèm nhũ: múi dọc sâu, uốn nhẹ, múi nhỏ chồng múi lớn
    mui = 1 + .11 * np.sin(q * 7 + .5 * math.sin(y * .7)) + .055 * np.sin(q * 13 + y * .5) + .03 * np.sin(q * 21 - y)
    V.append(np.stack([np.sin(q) * rr * mui, 0 * q + y, np.cos(q) * rr * mui], 1))
    C.append(tron(VOI, VOI2, np.clip(.5 + (mui - 1) * 3.2 + .15 * math.sin(y * 1.9), 0, 1)))
with k.chat("vua-min"):
    k.them(np.concatenate(V), [[i * 40 + j, i * 40 + (j + 1) % 40, (i + 1) * 40 + (j + 1) % 40, (i + 1) * 40 + j] for i in range(45) for j in range(40)], np.concatenate(C), uv=np.stack([np.tile(q * .8, 46), np.repeat(Y, 40)], 1), vong=TAU * .8)
for i in range(7):
    a = i * TAU / 7
    khoi_nhu(k, 1.18 * math.sin(a), 9.55, 1.18 * math.cos(a), .16, 1.5 + .7 * math.sin(i * 2.2), -1, canh=9, n=9)
    khoi_nhu(k, 1.25 * math.sin(a + .4), .02, 1.25 * math.cos(a + .4), .19, .6 + .3 * math.sin(i * 1.7), 1, canh=9, n=8)
gian(k, 1, 1, (0, 10))
k.xong(dam=.55, tia=12, dat=False)

# Rồng đá cuộn quanh viên ngọc, cao 11 m: đá xanh tạc, rêu phủ mặt trên.
k = giam(Khoi("rong-da"), sai=.01, be=.05, khuat=0)
RD, RD2, REU2 = "#7f7b70", "#a39d8e", "#59663c"


def mau_da(V, F):
    """Đá tạc lâu năm: mặt ngửa đọng rêu, khe tối."""
    N = phap_tuyen(V, F)
    w = np.clip((N[:, 1] - .45) * 2.2, 0, 1) * np.clip(loang(V, 1.3, .9) - .55, 0, 1)
    return tron(RD, RD2, np.clip(N[:, 1] * .35 + .5, 0, 1)) * loang(V, 1.6, .12)[:, None] * (1 - w[:, None]) + mau(REU2) * w[:, None]


than, day = [], []
for i in range(46):
    t = i / 45
    a = -.4 + t * TAU * 1.75
    r = 6.6 - 3.3 * t
    y = 1.0 + 1.5 * math.sin(t * TAU * 1.75 * 1.5) * (1 - t) * .5 + t ** 2.2 * 6.4
    than.append((r * math.cos(a), y, r * math.sin(a)))
    day.append(.25 + 1.0 * math.sin(min(1, t * 1.5 + .06) * math.pi / 2) - (.25 * max(0, t - .7) / .3))
B = noi_suy(np.c_[np.array(than), np.array(day)], 3)
P, R_, m = B[:, :3], B[:, 3], 20
tt = np.gradient(P, axis=0); tt /= np.linalg.norm(tt, axis=1, keepdims=True)
E = np.cross(tt, (0, 1.0, 0)); E /= np.linalg.norm(E, axis=1, keepdims=True)
U = np.cross(E, tt)
q = np.linspace(0, TAU, m, endpoint=False)  # 0 là bụng dưới, pi là sống lưng
V = []
for i in range(len(P)):  # vảy khắc nổi: gờ so le theo hàng, bụng phẳng có đốt ngang
    lung = np.clip((-np.cos(q) + .55) * 3, 0, 1)
    go = lung * .055 * np.where((np.arange(m) + i) % 2, 1, -1) + (1 - lung) * (.05 if i % 3 == 0 else 0)
    V.append(P[i] + (R_[i] * (1 + go))[:, None] * (np.outer(np.sin(q), E[i]) - np.outer(np.cos(q), U[i])))
V, n = np.concatenate(V), len(P)
F = [[i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(n - 1) for j in range(m)] + [list(range(m)), list(range((n - 1) * m, n * m))[::-1]]
if phap_tuyen(V, F)[m * 40] @ (V[m * 40] - P[40]) < 0:
    F = [f[::-1] for f in F]
C = mau_da(V, F)
k_ = np.tile(np.arange(m), n) + np.repeat(np.arange(n), m)
with k.chat("da", co=1.6):
    k.them(V, F, C * np.where(k_ % 2, 1.08, .8)[:, None], uv=np.stack([np.tile(q, n), np.repeat(np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))], m)], 1), vong=TAU)
    for i in range(5, n - 5, 4):  # vây lưng tạc dày, ngả về đuôi
        g = P[i] + U[i] * R_[i] * .9
        k.ong(RD, [g, g + U[i] * R_[i] * .45 - tt[i] * .2, g + U[i] * R_[i] * .85 - tt[i] * .62], [.34 * R_[i], .22 * R_[i], .02], 6, c2=RD2, det=.45)
dau = np.array(than[-1])
goc = math.atan2(than[-1][0] - than[-3][0], than[-1][2] - than[-3][2])
with k.tai(*dau, ry=goc):
    with k.chat("da", co=1.4):
        ds = [loft([(.1, -.9, 1.0, 1.0, 1.0), (.2, -.1, 1.02, .9, .8), (.3, .8, .82, .72, .5), (.25, 1.5, .62, .42, .34), (.22, 2.2, .57, .32, .28), (.18, 2.75, .46, .24, .22), (.1, 3.0, .24, .12, .14)], 26),
              *doi(bau((.56, .8, .85), (.38, .28, .55))), *doi(bau((.78, .0, .3), (.38, .5, .65))), *doi(bau((.3, .46, 2.65), (.22, .2, .28))),
              loft([(-.35, -.2, .6, .3, .3), (-.62, .9, .56, .16, .22), (-.86, 1.9, .42, .14, .2), (-.95, 2.4, .25, .1, .14)], 18)]
        hoa(k, ds, .07, 4300, [(.1, -.9), (.3, .8), (.1, 3)], muot=3, to=lambda V: to_mau(V, RD2, [((0, 1.0, .3), (.8, .35, 1.6), REU2, .7), ((0, -.4, 1.2), (.8, .2, 1.4), "#5c584e", .6)], co=.9, bien=.16),
            tao=[((.72, .66, 1.18), (.22, .2, .22), -.14), ((.38, .5, 2.95), .1, -.12), ((.5, .3, 1.7), (.2, .1, .5), -.07), ((.0, .6, 2.0), (.1, .1, .7), .06)])
        for s in (-1, 1):
            for Q, rr in (([(s * .4, .9, .1), (s * .8, 1.7, -.8), (s * 1.2, 2.2, -2.0), (s * 1.1, 2.7, -3.0)], [.22, .17, .12, .03]), ([(s * .8, 1.7, -.8), (s * 1.3, 2.4, -.8), (s * 1.4, 3.0, -.6)], [.13, .09, .02])):
                W = noi_suy(np.c_[np.array(Q), rr], 4)
                k.ong(RD, W[:, :3], W[:, 3] * (1 + .06 * np.cos(np.arange(len(W)) * math.pi)), 9, c2=RD2)
            W = noi_suy([(s * .45, -.02, 2.75), (s * 1.3, .1, 3.15), (s * 2.0, -.6, 2.9), (s * 2.55, -.5, 2.2)], 5)
            k.ong(RD, W, np.linspace(.1, .02, len(W)), 7, c2=RD2)
            for i in range(6):  # răng tạc
                k.ong(RD2, [(s * (.56 - .03 * i), .02, 1.35 + i * .25), (s * (.53 - .03 * i), -.26 - (.12 if i == 4 else 0), 1.35 + i * .25)], [.085, .012], 6)
                if i < 5:
                    k.ong(RD2, [(s * (.5 - .045 * i), -.56 - .06 * i, 1.0 + i * .28), (s * (.47 - .045 * i), -.32 - .06 * i, 1.0 + i * .28)], [.075, .012], 6)
            for j in range(2):  # bờm cuộn sóng tạc nổi
                for i in range(6):
                    b = .3 + i * .42
                    g = np.array([s * math.sin(b) * .92, .15 + math.cos(b) * .85, -.1 - j * .5])
                    d = np.array([s * math.sin(b), math.cos(b), 0])
                    k.ong(RD, [g, g + d * .35 + (0, 0, -.45), g + d * .42 + (0, .08, -.95), g + d * .75 + (0, .12, -1.35)], [.17, .2, .13, .02], 7, c2=RD2, det=.55)
    with k.o("sang"), k.chat("ngoc"):
        for s in (-1, 1):
            k.cau("#2f9a86", s * .74, .66, 1.16, .17, .17, .17, 2)
for i in range(9):
    a = i * TAU / 9
    ct.da(k, (1.3, .8, 1.1), (7.4 * math.cos(a), .3, 7.4 * math.sin(a)), muc=2, c=("#5f5a50", "#958e7f"), muc_reu=.45)
with k.chat("da"):  # đài sen đỡ ngọc
    k.tien(RD, [(0, 2.2), (.12, 2.22), (.2, 2.05), (.5, 1.7), (.75, 1.35), (.95, 1.2), (1.1, 1.3)], 28)
    for lop, (y, R0, h) in enumerate(((.95, 1.22, .62), (1.05, 1.02, .75))):
        for i in range(12):
            a = (i + lop * .5) * TAU / 12
            d = np.array([math.sin(a), 0, math.cos(a)])
            k.ong(RD, [d * R0 * .85 + (0, y - .1, 0), d * (R0 + .16) + (0, y + h * .45, 0), d * (R0 + .02) + (0, y + h, 0)], [.2, .27, .02], 7, c2=RD2, det=.35)
with k.o("sang"), k.chat("ngoc"):
    k.cau("#3f8fb0", 0, 2.5, 0, 1.12, 1.12, 1.12, 3)
gian(k, 1, 1, (-.65, 10.41))
k.xong(dam=.55, tia=12, xa=3000)

k = Khoi("gia-dan")  # giá đàn đá: hai thanh gỗ kê rơm
with k.chat("go-tron"):
    for z in (-.42, .42):
        L = np.linspace(-2.9, 2.9, 9)
        k.ong(GO, np.stack([L, .55 + .012 * np.sin(L * 3), z + .012 * np.cos(L * 2)], 1), .085 + .006 * np.sin(L * 5), 9)
        for x in (-2.6, 0, 2.6):
            k.ong(GO2, [(x + .02, -.02, z * 1.5), (x, .3, z * 1.24), (x, .62, z * .95)], [.07, .065, .055], 8)
    for x in (-2.6, 0, 2.6):
        k.ong(GO2, [(x, .24, -.6), (x, .24, .6)], .042, 7)
with k.chat("tranh"):
    for z in (-.42, .42):
        for i in range(5):  # đệm rơm bó quanh thanh, buộc lạt
            x = -2.2 + i * 1.1
            with k.tai(x, .575, z, rz=math.pi / 2):
                k.tien("#b09a62", [(-.17, .09), (-.15, .115), (-.06, .13), (0, .115), (.06, .13), (.15, .115), (.17, .09)], 12)
                k.vanh("#7d6a40", 0, 0, 0, .118, .012, canh=6, ngang=4)
        for x in (-2.6, 0, 2.6):
            for j in range(2):
                k.vanh("#8a7448", x, .54 + j * .03, z, .098, .015, canh=6, ngang=4)
gian(k, 1, 1, (-.02, .71))
k.xong(dam=.55, tia=12)

k = Khoi("thanh-dan")  # một thanh đá: đổi màu, kéo dài được
k.mau_san = {"mau": "#7a7f7c"}
with k.o("mau"), k.chat("dat-nung", co=.8):  # phiến đá ghè: mép sứt từng mảng, mặt phẳng nhẵn vì gõ
    P, F = bau_tron(4)
    V = np.sign(P) * np.abs(P) ** .5 * (.41, .13, .92)
    r_ = np.random.default_rng(5)
    for i in range(34):
        d = np.array([r_.normal(), r_.normal() * .7, r_.normal()]); d /= np.linalg.norm(d)
        w = V @ d
        cat = w.max() - r_.uniform(.02, .055)
        V = V - np.outer(np.maximum(0, w - cat), d)
    V[:, 1] += .008 * np.sin(V[:, 0] * 14 + V[:, 2] * 11)
    V *= np.array([.43, .15, .95]) / np.abs(V).max(0)
    k.them(V, F, np.tile(mau("#ffffff"), (len(V), 1)) * loang(V, .4, .12)[:, None])
k.xong(dam=.45, tia=12, dat=False)

k = Khoi("xe-goong")  # xe goòng: mặt trước +z, sàn cao .62 m
k.mau_san = {"mau": "#8a5f3c"}
with k.o("mau"), k.chat("go"):  # thùng ván ghép
    for s in (-1, 1):
        for i in range(4):
            k.hop("#ffffff", s * (.665 + .034 * i), .71 + i * .19, 0, .05, .182, 2.0, rz=-.17 * s, lech=.1, vat=.006)
        for i in range(4):
            k.hop("#ffffff", 0, .71 + i * .19, s * 1.0, 1.34 + .068 * i, .182, .05, lech=.1, vat=.006)
with k.chat("go"):
    for i in range(6):
        k.hop(GO, -.55 + i * .22, .64, 0, .21, .05, 1.95, lech=.1, vat=.004)
    for x in (-.32, .32):
        k.hop("#5c3f2a", x, .53, 0, .14, .16, 2.3, vat=.01)
with k.chat("kim-loai"):
    for s in (-1, 1):
        k.hop(SAT, s * .79, 1.395, 0, .07, .035, 2.1, vat=.004).hop(SAT, s * .815, 1.36, 0, .02, .09, 2.1, vat=.004)
        k.hop(SAT, 0, 1.395, s * 1.03, 1.62, .035, .07, vat=.004)
        for z in (-.92, 0, .92):  # đai sắt dọc thành
            k.hop(SAT, s * .75, 1.0, z, .014, .8, .07, rz=-.17 * s, vat=.003)
        for x in (-.55, 0, .55):
            k.hop(SAT, x, 1.0, s * 1.032, .07, .8, .014, vat=.003)
        for y in (.72, .95, 1.2):
            for z in (-.92, 0, .92):
                k.cau("#8d9094", s * (.765 + (y - 1) * .17), y, z, .016, muc=1)
            for x in (-.55, 0, .55):
                k.cau("#8d9094", x, y, s * 1.043, .016, muc=1)
    for z in (-.68, .68):
        k.ong(SAT, [(-.76, .26, z), (.76, .26, z)], .034, 8)
        for s in (-1, 1):
            with k.tai(s * .62, .26, z, rz=-s * math.pi / 2):  # bánh sắt đúc có gờ ôm ray
                k.tien("#4a4d52", [(-.05, .06), (-.05, .2), (-.045, .275), (-.02, .28), (-.012, .235), (.05, .225), (.055, .19), (.03, .17), (.03, .08), (.075, .07), (.08, .03)], 22)
                for i in range(5):
                    b = i * TAU / 5
                    k.tru("#24262a", math.sin(b) * .125, .032, math.cos(b) * .125, .028, .028, .01, 8)
            k.hop(SAT, s * .42, .4, z, .1, .3, .16, vat=.01)  # ổ trục
    for s in (-1, 1):
        k.hop("#4a4d52", 0, .5, s * 1.13, .3, .16, .05, vat=.01)
    with k.tai(0, 1.02, 1.05, rx=math.pi / 2):  # đèn mỏ
        k.tien(SAT, [(0, .1), (.03, .15), (.13, .19), (.2, .2), (.22, .185), (.2, .17)], 20, dau=False)
    k.ong(SAT, [(0, .78, 1.05), (0, .8, 1.12), (0, .86, 1.14)], .025, 6)
with k.o("sang"), k.chat("kinh"):
    k.cau("#e0a850", 0, 1.02, 1.235, .165, .165, .06, 2)
gian(k, 1, 1, (-.02, 1.42))
k.xong(dam=.55, tia=12, dat=False)

k = Khoi("ga-goong")  # sân ga gỗ dài 7 m, cao .5 m, đứng bên phải đường ray
with k.chat("go"):
    for i in range(24):
        k.hop((GO2, "#8a6038", "#7a5636")[i * 7 % 3], .01 * math.sin(i * 3), .48, -3.32 + i * .29, 2.58, .05, .275, lech=.12, vat=.006, ry=.006 * math.sin(i * 5))
    for x in (-1.1, 0, 1.1):
        k.hop("#6a4a30", x, .4, 0, .12, .12, 6.8, vat=.01)
    for x in (-1.1, 1.1):
        for z in (-3, 0, 3):
            k.hop("#6a4a30", x, .17, z, .15, .36, .15, vat=.012)
    for z in (-3, 3):
        k.hop("#6a4a30", 1.1, 1.55, z, .13, 2.1, .13, vat=.012)
        k.hop("#6a4a30", 1.1, 2.0, z - .3 * np.sign(z), .07, .75, .07, rx=.8 * np.sign(z), vat=.008)
    for i in range(3):  # bảng ghép ba ván
        k.hop("#8f6a44", 1.1, 2.18 + i * .21, 0, .05, .2, 5.6 if i == 2 else 3.6, lech=.1, vat=.006)
    for z in (-1.5, 1.5):
        k.hop("#6a4a30", 1.07, 2.38, z, .03, .56, .09, vat=.004)
    k.hop("#6a4a30", 1.1, 2.66, 0, .16, .08, 6.6, vat=.01)
    for z in (-1.0, 1.0):  # ghế chờ
        k.hop("#7a5636", .98, .93, z, .34, .04, 1.3, lech=.1, vat=.006)
        for dz in (-.5, .5):
            k.hop("#6a4a30", .98, .7, z + dz, .28, .42, .05, vat=.006)
with k.chat("son"):  # chữ GA GOÒNG quét sơn trắng ngà, nhìn từ đường ray
    NET = {"G": [((.55, .85), (.28, 1)), ((.28, 1), (0, .85)), ((0, .85), (0, .15)), ((0, .15), (.28, 0)), ((.28, 0), (.55, .15)), ((.55, .15), (.55, .48)), ((.55, .48), (.3, .48))], "A": [((0, 0), (.28, 1)), ((.28, 1), (.56, 0)), ((.1, .36), (.46, .36))],
           "O": [((0, .15), (0, .85)), ((0, .85), (.28, 1)), ((.28, 1), (.55, .85)), ((.55, .85), (.55, .15)), ((.55, .15), (.28, 0)), ((.28, 0), (0, .15))], "N": [((0, 0), (0, 1)), ((0, 1), (.55, 0)), ((.55, 0), (.55, 1))]}
    NET["Q"] = NET["O"] + [((.15, 1.3), (.35, 1.14))]
    with k.tai(1.07, 2.22, 0, ry=-math.pi / 2):
        x = -1.08
        for ch in "GA GOQNG":
            if ch == " ":
                x += .18; continue
            for (x0, y0), (x1, y1) in NET[ch]:
                k.hop("#d9ceb4", x + (x0 + x1) * .165, (y0 + y1) * .15, .004, .035, math.hypot((x1 - x0) * .33, (y1 - y0) * .3) + .03, .008, rz=-math.atan2((x1 - x0) * .33, (y1 - y0) * .3), vat=.001)
            x += .3
with k.chat("kim-loai"):
    for z in (-3, 3):
        k.ong("#4a4d52", [(1.1, 2.56, z), (.82, 2.56, z), (.8, 2.52, z), (.8, 2.46, z)], .014, 6)
        k.ong("#4a4d52", [(1.1, 2.36, z), (.92, 2.56, z)], .01, 5)
for z in (-3, 3):
    den_bao(k, .8, 2.04, z, .42)
gian(k, 1, 1, (-.01, 2.7))
k.xong(dam=.55, tia=12)

k = Khoi("nhu-vang")  # nhũ vàng: báu vật nhỏ
with k.o("sang"):
    for i in range(7):
        a, r = i * 2.4, .095 * math.sqrt(i)
        khoi_nhu(k, r * math.cos(a), .02, r * math.sin(a), .125 - .01 * i, .92 - .115 * i, 1, "#e0b04a", "#9a6418", canh=12, n=16, chat="vang")
ct.da(k, (.34, .11, .3), (0, 0, 0), muc=3, c=("#5f5a50", "#958e7f"), muc_reu=0)
vua_bao(k, (-0.34, -0.1, -0.29), (0.32, 0.95, 0.27))
k.xong(dam=.45, tia=12, dat=False)

k = Khoi("nam-sang")  # khóm nấm phát sáng
r_ = np.random.default_rng(9)
for i in range(9):
    a, r = i * 2.4 + (i > 4) * .9, (.15 * math.sqrt(i) if i < 5 else .24)
    h, s = (.55 - .08 * i if i < 5 else .16 - .015 * (i - 5)), (1 if i < 5 else .42)
    x, z = r * math.cos(a), r * math.sin(a)
    d = np.array([math.cos(a), 0, math.sin(a)]) * .1 * min(1, r * 3)
    T = np.array([x, h, z]) + d
    with k.chat("da-nguoi"):  # cuống cong, chân phình, có vòng cuống
        k.ong("#8f9c94", [(x, -.01, z), (x + d[0] * .2, h * .3, z + d[2] * .2), (x + d[0] * .7, h * .7, z + d[2] * .7), T + (0, .02, 0)], [.042 * s, .03 * s, .024 * s, .028 * s], 9, c2="#c9d2c4")
        if i < 5:
            k.tien("#b8c2b4", [(h * .66, .026), (h * .64, .05), (h * .67, .03)], 14, tam=(x + d[0] * .68, z + d[2] * .68), dau=False)
    c, c2 = (("#1f7f7c", "#8fd9cc"), ("#2f5f9c", "#9cc4e8"), ("#5f3f96", "#c0a4e0"))[i % 3]
    with k.o("sang"), k.chat("nhua"), k.tai(*T, rx=d[2] * 2.2, rz=-d[0] * 2.2, s=s):
        n = 22
        q = np.linspace(0, TAU, n, endpoint=False)
        HV = [(-.005, .03, .9), (-.02, .1, 1), (-.045, .18, .8), (-.03, .19, .25), (.02, .178, .1), (.07, .135, 0), (.105, .075, 0), (.12, .004, .15)]  # phiến dưới, mép cụp, mũ
        V = np.concatenate([np.stack([np.sin(q) * R_ * (1 + .03 * np.sin(q * 3 + i)), 0 * q + y - (.012 * (np.arange(n) % 2) if t > .8 else 0), np.cos(q) * R_ * (1 + .03 * np.sin(q * 3 + i))], 1) for y, R_, t in HV])
        C = np.concatenate([tron(c, c2, np.full(n, t)) * (np.where(np.arange(n) % 2, 1, .72)[:, None] if t > .5 else 1) for _, _, t in HV])
        k.them(V, [[j * n + b, j * n + (b + 1) % n, (j + 1) * n + (b + 1) % n, (j + 1) * n + b] for j in range(7) for b in range(n)], C)
        with k.chi("gan"):  # vảy mũ
            for j in range(7):
                b, R_ = j * 2.4, .05 * math.sqrt(j)
                k.cau(c2, math.sin(b) * R_, .118 - R_ * R_ * 3.6, math.cos(b) * R_, .011, .005, .011, 0)
ct.da(k, (.4, .06, .38), (-.05, .0, 0), muc=2, c=("#4f4a42", "#7a7466"), muc_reu=.8)
vua_bao(k, (-0.55, -0.01, -0.45), (0.38, 0.69, 0.45))
k.xong(dam=.35, tia=12, dat=False)

k = Khoi("den-bao")  # đèn bão treo cọc
with k.chat("go-tron"):
    k.ong("#6f5238", [(0, 0, 0), (.012, .6, .006), (-.006, 1.2, -.004), (0, 1.94, 0)], [.048, .043, .04, .034], 9)
    k.ong("#6f5238", [(-.03, 1.82, 0), (.2, 1.85, 0), (.38, 1.87, 0)], [.026, .024, .02], 8)
    k.ong("#6f5238", [(0, 1.56, 0), (.2, 1.84, 0)], .017, 7)
with k.chat("tranh"):
    for j in range(4):
        k.vanh("#8a7448", 0, 1.79 + j * .022, 0, .044, .011, canh=12, ngang=4)
with k.chat("kim-loai"):
    a = np.linspace(-.2, math.pi + .2, 9)
    k.ong("#4a4d52", np.stack([.32 + .1 * np.cos(a), 1.7 + .13 * np.sin(a), 0 * a], 1), .006, 5)
den_bao(k, .32, 1.38, 0, .42)
gian(k, 1, 1, (0, 1.94))
k.xong(dam=.5, tia=12)

k = Khoi("doi-than")  # thân dơi ngựa: mõm chó, tai lớn, lông nâu cổ vàng xỉn
with k.chat("long", co=.4):
    ds = [loft([(-.01, -.17, .03, .03, .03), (-.005, -.09, .07, .065, .07), (0, .02, .085, .075, .08), (.025, .1, .062, .06, .062)], 18), loft([(.05, .09, .055, .05, .05), (.065, .145, .056, .05, .045), (.055, .19, .035, .03, .028), (.045, .235, .02, .018, .018), (.042, .248, .01, .01, .01)], 16), *doi(bau((.055, .02, .05), (.04, .035, .05)))]
    VN, _ = hoa(k, ds, .0065, 1500, [(0, -.17), (0, .02), (.06, .14), (.045, .25)], muot=3, to=lambda V: to_mau(V, "#4a382e", [((0, .04, .075), (.09, .08, .045), "#8a6238", .5), ((0, .05, .22), (.04, .04, .05), "#2c2320", .4)], co=.08, bien=.15), tao=[((.03, .078, .185), .014, -.007)])
with k.chat("da-nguoi"):
    tai(k, (.03, .1, .135), (.055, .215, .115), .055, sau=.4, huong=(.35, 0, 1), c="#2f2622", c2="#6a4a40", day=.003)
    for s in (-1, 1):  # chân bám ngắn, móng quặp
        k.ong("#2f2622", [(s * .035, -.03, -.13), (s * .05, -.065, -.15), (s * .05, -.088, -.13)], [.012, .008, .006], 6)
        for i in range(3):
            k.ong("#1c1714", [(s * .05 + (i - 1) * .008, -.086, -.132), (s * .05 + (i - 1) * .011, -.1, -.115), (s * .05 + (i - 1) * .011, -.1, -.104)], [.004, .003, .0006], 5)
mat(k, .032, .078, .188, .0085, huong=(1, .15, .8), mi="#1b1512", dai=1.1)
k.xong(dam=.5, tia=12, dat=False, ao=.2)

k = Khoi("doi-canh")  # một cánh, bản lề ở gốc, xoè về +x: xương ngón căng màng da mỏng
KH, CO_ = np.array((.2, .012, .17)), np.array((.36, .014, .185))  # khuỷu, cổ tay
NGON = [np.array(q) for q in ((.62, .004, .1), (.54, .0, -.1), (.37, .0, -.155), (.2, .0, -.165))]
GOC = [(0, .004, .1), KH, CO_]
MEP = [NGON[0], (.55, .004, -.01), NGON[1], (.44, .004, -.09), NGON[2], (.285, .004, -.115), NGON[3], (.1, .004, -.1), (0, 0, -.12)]
VM = [CO_, *MEP, (0, .004, .1), KH]
with k.chat("da-nguoi"):
    # chia màng thành quạt hai lớp quanh cổ tay để màng võng giữa các ngón
    G = np.array(VM[1:], float)
    n = len(G)
    V = np.concatenate([[CO_], *[CO_ + (G - CO_) * t + np.outer(np.where(np.arange(n) % 2, -1, 0) * .012 * math.sin(t * math.pi), (0, 1, 0)) for t in (.35, .7, 1)]])
    F = [[0, 1 + i, 2 + i] for i in range(n - 1)] + [[1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + i + 1, 1 + j * n + i + 1] for j in range(2) for i in range(n - 1)]
    C = tron("#5a4238", "#33261f", np.r_[0, np.repeat([.3, .7, 1], n)])
    k.them(V, F, C); k.them(V, [f[::-1] for f in F], C)
    k.ong("#3a2a22", [GOC[0], KH, CO_], [.016, .012, .009], 7)
    for q in NGON:
        k.ong("#3a2a22", [CO_, (CO_ + q) / 2 + (0, .012, .006), q], [.0065, .0045, .0015], 6)
    k.ong("#1c1714", [CO_, CO_ + (.012, .006, .016), CO_ + (.022, 0, .014)], [.005, .004, .0008], 5)
k.xong(dam=.35, tia=12, dat=False, ao=.2)

k = Khoi("khung-thap")  # khung gỗ thấp treo nhũ đá: xe goòng tới đây phải cúi đầu
with k.chat("go"):
    for s in (-1, 1):
        k.hop(GO, s * 1.75, 1.6, 0, .22, 3.2, .24, vat=.02, lech=.08)
        k.hop("#7a5636", s * 1.42, 2.72, 0, .12, .95, .14, rz=-.7 * s, vat=.012)
        k.hop("#6a4a30", s * 1.75, .05, 0, .36, .1, .4, vat=.015)
    k.hop(GO, 0, 3.15, 0, 3.9, .26, .28, vat=.025)
with k.chat("kim-loai"):  # đinh đỉa và bu lông
    for s in (-1, 1):
        for z in (-.15, .15):
            k.hop(SAT, s * 1.75, 2.98, z, .05, .34, .012, vat=.003)
            for y in (2.86, 3.12):
                k.cau("#8d9094", s * 1.75, y, z * 1.06, .022, muc=1)
for i in range(13):
    khoi_nhu(k, -1.36 + i * .227, 3.06, .05 * (-1) ** i, .12 + .03 * math.sin(i * 1.7), .75 + .5 * abs(math.sin(i * 2.1)), -1, canh=10, n=11)
with k.chat("vai"):  # vải đỏ cảnh báo buộc dưới xà
    for x in (-.9, 0, .9):
        u = np.linspace(-1, 1, 7)
        V = np.concatenate([np.stack([x + u * .17 * b, 0 * u + y - .04 * np.abs(u) * (y < 2.8), .185 + .014 * np.sin(u * 7 + y * 4)], 1) for y, b in ((3.24, 1), (3.0, .96), (2.75, 1.05))])
        f = [[(j + 1) * 7 + i, (j + 1) * 7 + i + 1, j * 7 + i + 1, j * 7 + i] for j in range(2) for i in range(6)]
        k.them(V, f, "#a83226"); k.them(V, [q[::-1] for q in f], "#7d261e")
gian(k, 1, 1, (0, 3.28))
k.xong(dam=.55, tia=12, dat=False)

k = Khoi("da-chan")  # đống đá lăn chắn ray, cao .55 m: phải nhảy qua
for x, z, r in ((-.62, 0, .36), (0, .08, .42), (.6, -.04, .38), (-.3, -.4, .28), (.36, .42, .26)):
    ct.da(k, (r, r * .86, r), (x, .16, z), muc=3, c=("#5f584c", "#9a907c"), muc_reu=.12)
for i in range(9):
    a = i * 2.4
    ct.da(k, (.09, .07, .08), (.72 * math.cos(a), .04, .5 * math.sin(a)), muc=1, c=("#5f584c", "#9a907c"), muc_reu=0)
with k.chat("go-tron"):
    k.ong("#7a5a3c", [(-1.25, 0, 0), (-1.24, .7, .005), (-1.25, 1.5, 0)], [.03, .027, .024], 8)
with k.chat("vai"):  # cờ đỏ vải sờn
    T = np.linspace(0, 1, 7)
    V = np.concatenate([np.stack([-1.23 + .54 * T, y + (1.28 - y) * T * .9, .03 * np.sin(T * 7) * T ** .5], 1) for y in (1.05, 1.28, 1.49)])
    f = [[j * 7 + i, j * 7 + i + 1, (j + 1) * 7 + i + 1, (j + 1) * 7 + i] for j in range(2) for i in range(6)]
    k.them(V, f, "#a83226"); k.them(V, [q[::-1] for q in f], "#94291f")
gian(k, 1, 1, (-.22, 1.5))
k.xong(dam=.5, tia=12, dat=False)

xuat("hang", 1.5)
