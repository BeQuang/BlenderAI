"""Thung Lũng Khủng Long: bạo chúa, ba sừng, cổ dài, thằn lằn bay, khủng long con, trứng,
cổng công viên, nhà trưng bày, bộ xương, dương xỉ cổ, hàng rào, hố khai quật và hoá thạch.

Chạy: python3 khung_long.py  rồi  python3 dong_goi.py
Con nào cũng nhìn về +z. Chân, hàm, cổ, cánh tách riêng để game cử động.
"""
import con_vat
from con_vat import *
from giam_tai import giam
from mat_sau import cua_sau, ong_sau, so_sau

don_canh()
mac_dinh(tat="da-thu", trang="dat-nung", toi="da-thu", xanh_la="da-thu")
KEM, DEN = "#cfc09a", "#1b1b22"
GO, GO2, XUONG, DAT = "#7a5a3c", "#57402c", "#cbbd9c", "#a98558"


def muot_(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# truc=None: vân chiếu theo từng mặt, vì chân đứng nằm xa trục sống nên quấn quanh trục sẽ kéo sọc vân
_uv_goc = con_vat.uv_truc
con_vat.uv_truc = lambda V, truc: (None, 0) if truc is None else _uv_goc(V, truc)


def da_bo_sat(truc, nen, toi, bung, buoc=1.0, dam=.6, co=1.0, bien=.16):
    """Hàm tô da: lưng sẫm, bụng nhạt, vằn đứng loang ở sườn. truc: [(z, y tâm, nửa cao)] z tăng dần; buoc: khoảng cách hai vằn."""
    Z, Y, R = np.array(truc, float).T

    def to(V):
        x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]
        h = (y - np.interp(z, Z, Y)) / np.interp(z, Z, R)
        lech = np.sin(y * 3.1 / co + z * 1.3 / co) * .9 + np.sin(x * 5.3 / co + z * 2.9 / co) * .6
        v = muot_(.25, .85, np.sin(z * TAU / buoc + lech)) * muot_(-.25, .35, h) * dam
        v = np.maximum(v, muot_(.45, 1.0, h) * .75)[:, None]
        b = (muot_(.15, .75, -h + .12 * lech))[:, None]
        C = mau(nen) * (1 - v) + mau(toi) * v
        return (C * (1 - b) + mau(bung) * b) * loang(V, co * .8, bien, .07)[:, None]
    return to


def rang(k, ds, day="#8f7a55", ngon="#e6dcc0"):
    """Răng hình nón cong, chân răng ố vàng. ds: [(chân răng, chóp răng, bán kính)]."""
    with k.chat("men"):
        for a, b, r in ds:
            a, b = np.array(a, float), np.array(b, float)
            k.ong(day, [a, a + (b - a) * .5 + (0, 0, r * .25), b], [r, r * .72, r * .1], 6, c2=ngon)


def vuot_(k, goc, huong, dai, r, c="#2c2722", c2="#6b6152"):
    """Vuốt sừng cong xuống."""
    g, h = np.array(goc, float), np.array(huong, float)
    h /= np.linalg.norm(h)
    k.ong(c, [g - h * r, g + h * dai * .45 + (0, dai * .08, 0), g + h * dai * .85 - (0, dai * .12, 0), g + h * dai - (0, dai * .36, 0)], [r, r * .8, r * .42, r * .06], 7, c2=c2)


def vay_lung(k, P, c, r):
    """Hàng vảy sừng thấp chạy dọc sống lưng. P: [(y, z, cỡ)]."""
    for y, z, s in P:
        k.ong(c, [(0, y - r * s * .5, z + r * s * .5), (0, y + r * s * .35, z), (0, y + r * s * .9, z - r * s * .7)], [r * s * .8, r * s * .5, r * s * .06], 6, det=.45)


# ===== BẠO CHÚA: gốc ở hông, cao 3,1 m so với đất =====
B, B2, BB = "#75604a", "#3d3128", "#b3a07c"
BC = [(.6, -6.2, .02, .02, .02), (.55, -5.4, .09, .1, .1), (.45, -4.4, .2, .22, .22), (.3, -3.3, .33, .37, .38), (.16, -2.2, .46, .54, .55), (.05, -1.2, .62, .74, .74), (0, -.35, .74, .86, .86),
      (.0, .5, .8, .88, .98), (.16, 1.2, .8, .86, 1.0), (.55, 1.75, .62, .72, .86), (1.08, 2.08, .43, .54, .62), (1.52, 2.3, .38, .5, .5), (1.8, 2.55, .36, .4, .34)]
k = Khoi("kl-bc-than")
dau = loft([(1.88, 2.2, .2, .25, .25), (1.95, 2.42, .47, .55, .42), (1.95, 2.72, .54, .58, .41), (1.93, 3.0, .5, .54, .39), (1.9, 3.25, .37, .42, .36), (1.87, 3.6, .33, .37, .32), (1.83, 3.95, .3, .33, .28), (1.78, 4.22, .24, .26, .23), (1.74, 4.36, .15, .17, .19), (1.73, 4.4, .05, .08, .1)], 20, vuong=2.5)
tay = loft([(.5, .1, 1.55, .2, .22, .22), (.74, -.12, 1.78, .16, .17, .17), (.86, -.3, 2.0, .1, .11, .11), (.88, -.27, 2.3, .075, .08, .08), (.87, -.27, 2.5, .08, .06, .06)], 10)
ngon = [bau((.87 + j * .055, -.31, 2.58), (.04, .045, .11), (.3, 0, 0), 2) for j in (-1, 1)]
to0 = da_bo_sat([(-6.2, .6, .1), (-4.4, .45, .22), (-2.2, .16, .55), (-.35, 0, .86), (1.2, .1, .95), (1.75, .5, .85), (2.3, 1.5, .6), (2.7, 1.95, .5), (4.4, 1.8, .3)], B, B2, BB, 1.15, .62)


def to_bc(V):
    C, x, y, z = to0(V), np.abs(V[:, 0]), V[:, 1], V[:, 2]
    mieng = (muot_(1.62, 1.57, y) * muot_(2.75, 2.85, z) * muot_(.3, .25, x))[:, None]  # vòm miệng
    sam = (np.exp(-(((x - .42) / .12) ** 2 + ((y - 2.2) / .13) ** 2 + ((z - 3.12) / .2) ** 2)) * .7)[:, None]
    return (C * (1 - sam) + mau("#2c211b") * sam) * (1 - mieng) + mau("#5e2a26") * mieng


with k.chat("da-thu", co=1.5):
    V, F = hoa(k, [loft(BC, 22), dau, *doi(tay), *[q for n in ngon for q in doi(n)], *doi(bau((.42, -.1, -.1), (.42, .8, .75))), *doi(bau((.4, 1.95, 2.55), (.17, .32, .22))), *doi(bau((.46, .25, 1.45), (.3, .55, .42)))], .05, 6000,
        [(.6, -6.2), (.16, -2.2), (0, 0), (.16, 1.2), (1.5, 2.3), (1.9, 2.7), (1.75, 4.4)], to=to_bc, muot=3,
        tao=[((.42, 2.2, 3.1), (.12, .12, .15), -.11), ((.38, 2.36, 3.1), (.14, .07, .26), .1), ((.36, 1.95, 3.45), (.1, .15, .2), -.08), ((.17, 1.92, 4.24), (.06, .06, .08), -.06), ((.12, 2.2, 3.75), (.06, .06, .5), .04),
             ((.52, 1.85, 2.72), (.1, .22, .1), .05), ((.34, 1.62, 3.6), (.08, .06, .7), .035), ((.7, .35, .75), (.2, .6, .12), -.07), ((.75, .1, -.75), (.25, .6, .14), -.06)]
            + [((.45, 1.1 - .16 * i, 2.45 - .1 * i), (.35, .3, .05), -.035) for i in range(4)] + [((.78, -.1, .55 + i * .22), (.1, .5, .05), -.022) for i in range(4)])
mat(k, .425, 2.19, 3.12, .062, huong=(1, .1, .55), con="#b9842a", mi="#2c241e", mi_day=.3)
r_ = np.random.default_rng(4)
rang(k, [((s * (.31 - .06 * t - .1 * t ** 4), 1.6, 3.0 + 1.24 * t), (s * (.3 - .06 * t - .1 * t ** 4), 1.6 - l, 2.96 + 1.24 * t), .034 + .05 * l) for s in (1, -1) for t in np.linspace(0, 1, 11) for l in [(.13 + .16 * math.sin(math.pi * (t * .8 + .15))) * r_.uniform(.62, 1.05)]])
with k.chat("go-tron", co=.5):
    for s in (1, -1):
        for j in (-1, 1):
            vuot_(k, (s * .87 + j * .06, -.35, 2.67), (j * .15, -.35, 1), .17, .034)
    P = [(float(np.interp(z, [b[1] for b in BC], [b[0] + b[3] for b in BC])) - .03, z, .5 + .5 * math.sin(math.pi * (z + 6) / 8.6)) for z in np.linspace(-5.2, 1.9, 30)]
    vay_lung(k, P, "#40352a", .12)
k.xong(dam=0, tia=20, dat=False)

k = Khoi("kl-bc-ham")  # hàm dưới, gốc ở khớp hàm (0; 1,55; 2,75)
with k.chat("da-thu", co=1.0):
    def to_ham(V):
        m = (muot_(-.09, -.05, V[:, 1]) * muot_(.31, .24, np.abs(V[:, 0]) + V[:, 2] * .05))[:, None]
        b = muot_(-.15, -.26, V[:, 1])[:, None]
        return ((mau(B) * (1 - b) + mau(BB) * b) * (1 - m) + mau("#6b2f2a") * m) * loang(V, .5, .14, .06)[:, None]
    hoa(k, [loft([(-.15, -.14, .26, .12, .14), (-.15, .1, .37, .14, .19), (-.15, .5, .33, .13, .17), (-.15, 1.0, .25, .12, .15), (-.13, 1.35, .2, .11, .15), (-.1, 1.52, .13, .08, .12), (-.09, 1.58, .04, .04, .06)], 18, vuong=3)], .025, 1100, [(-.15, -.14), (-.1, 1.58)], to=to_ham, muot=3,
        tao=[((0, -.02, .8), (.16, .1, .7), -.05), ((.3, -.03, .7), (.05, .05, .7), .02)])
with k.chat("men"):
    k.nan([((0, -.05, .6), (.15, .05, .5), 0, "#96504a"), ((0, -.02, 1.05), (.12, .035, .25), 0, "#96504a")], .03, 4, .3)
rang(k, [((s * (.29 - .1 * t - .07 * t ** 4), -.05, .36 + 1.12 * t), (s * (.285 - .1 * t - .07 * t ** 4), -.05 + l, .33 + 1.12 * t), .028 + .05 * l) for s in (1, -1) for t in np.linspace(0, 1, 10) for l in [(.12 + .11 * math.sin(math.pi * t)) * r_.uniform(.65, 1)]])
k.xong(dam=0, tia=16, dat=False, xa=1300)


def chan_hai(k, P, ngon, s, to, luoi, tg, truc, co=1.0, lien=()):
    """Chân thú dữ đi hai chân: đùi to, cổ chân thắt, ba ngón có đệm, ngón cái nhỏ phía sau. ngon: (y bàn, z gốc, dài)."""
    y, z, l = ngon
    ds, v = [loft(P, 16), *lien], []
    for a, q in ((-.5, .9), (0, 1), (.5, .9)):
        d = np.array([math.sin(a), 0, math.cos(a)])
        for t, r in ((.35, .15), (.68, .125), (.95, .1)):
            ds.append(bau(d * l * q * t + (0, y + r * s * .95, z), (r * s, r * s * .95, l * .24), (0, a, 0), 2))
        v.append((d * l * q * 1.1 + (0, y + .11 * s, z), d))
    ds.append(bau((0, y + .16 * s, z), (.2 * s, .17 * s, .22 * s), muc=2))
    with k.chat("da-thu", co=co):
        hoa(k, ds, luoi, tg, truc, to=to, muot=3)
    with k.chat("go-tron", co=.5):
        for p, d in v:
            vuot_(k, p, d, .3 * s, .062 * s)


k = Khoi("kl-bc-chan")  # một chân, gốc ở hông, bàn chân ở y = -3,1
to1 = lambda V: to_mau(V, B, [((0, -3.1, .2), (.7, .5, .9), B2, .5), ((0, .2, -.1), (.5, .5, .5), "#62503e", .5), ((0, -.9, .6), (.3, .5, .2), BB, .6)], co=.6, bien=.2)
chan_hai(k, [(.55, 0, .2, .3, .32), (.2, .02, .38, .52, .52), (-.35, .06, .41, .56, .56), (-.85, .18, .35, .45, .46), (-1.25, .26, .26, .3, .36), (-1.6, .1, .21, .22, .3), (-2.0, -.16, .155, .16, .19), (-2.3, -.3, .14, .15, .16), (-2.6, -.2, .13, .14, .13), (-2.9, -.05, .16, .16, .15)],
         (-3.1, .02, .72), .95, to1, .04, 1900, [(.55, 0), (-.85, .18), (-2.3, -.3), (-3.1, 0)], 1.4)
k.xong(dam=0, tia=16, dat=False)

# ===== BA SỪNG: thân ở độ cao thật, bốn chân tách riêng, khớp hông ở y = 1,25 =====
S, S2, SB = "#7d7a5e", "#4a4a38", "#b8aa85"
BS = [(1.05, -3.5, .02, .02, .02), (1.12, -3.0, .1, .11, .11), (1.32, -2.35, .25, .27, .29), (1.48, -1.75, .46, .5, .5), (1.53, -1.05, .76, .77, .74), (1.53, -.25, .86, .8, .82), (1.48, .55, .77, .74, .76), (1.46, 1.15, .56, .62, .62), (1.5, 1.6, .44, .45, .48), (1.52, 1.8, .4, .4, .42)]
k = Khoi("kl-ba-sung")
dau = loft([(1.6, 1.5, .3, .3, .35), (1.62, 1.75, .45, .4, .46), (1.56, 2.05, .41, .4, .4), (1.46, 2.35, .29, .34, .31), (1.38, 2.62, .19, .28, .24), (1.3, 2.84, .12, .2, .19), (1.24, 2.95, .05, .1, .12)], 18, vuong=2.3)


def diem_diem(a, q, day):
    """Diềm cổ: a góc từ đỉnh, q 0..1 từ gốc ra mép; loe ra sau như yên ngựa, mép gợn sóng."""
    R = (1.3 - .16 * abs(math.sin(a)) ** 3) * (1 + .035 * math.cos(a * 15))
    r = .18 + (R - .18) * q
    x, y = math.sin(a) * r * 1.03, math.cos(a) * r
    lui = .34 * q * q - .12 * math.cos(2 * a) * q
    return x, 1.83 + y * .95 - lui * .3, 1.62 - y * .42 - lui * .45 - day


A, Q = np.linspace(-1.95, 1.95, 48), np.linspace(0, 1, 7)
VV, n = [], len(Q)
for m in (0, 1):
    VV += [diem_diem(a, q, m * (.17 - .08 * q)) for a in A for q in Q]
L = len(A) * n
FF = [f for i in range(len(A) - 1) for j in range(n - 1) for a, b, c_, d in [(i * n + j, i * n + j + 1, i * n + n + j + 1, i * n + n + j)] for f in ([a, b, c_, d][::-1], [L + a, L + b, L + c_, L + d])]
vien = [i * n + n - 1 for i in range(len(A))] + [(len(A) - 1) * n + j for j in range(n - 2, -1, -1)] + [i * n for i in range(len(A) - 2, -1, -1)] + list(range(1, n - 1))
FF += [[vien[i], vien[(i + 1) % len(vien)], L + vien[(i + 1) % len(vien)], L + vien[i]] for i in range(len(vien))]
to2 = da_bo_sat([(-3.5, 1.05, .1), (-1.75, 1.48, .5), (-.25, 1.53, .82), (1.15, 1.46, .62), (1.9, 1.5, .5), (2.9, 1.3, .25)], S, S2, SB, .7, .45, .7)


def to_bs(V):
    C, x, y, z = to2(V), np.abs(V[:, 0]), V[:, 1], V[:, 2]
    d = np.hypot(x, (y - 1.83) / .95)
    di = muot_(.5, .62, d) * (y > 1.45) * (z > .85) * (z < 1.75)
    qu = np.clip((d - .55) / .7, 0, 1)
    vet = muot_(.0, .5, np.sin(np.arctan2(V[:, 0], y - 1.83) * 9)) * muot_(.25, .5, qu) * muot_(1, .75, qu)
    D = mau("#8a7350") * (1 - vet[:, None] * .75) + mau("#7a3a26") * vet[:, None] * .75
    C = C * (1 - di[:, None]) + D * loang(V, .5, .15, .06)[:, None] * di[:, None]
    m = (muot_(2.62, 2.74, z))[:, None]  # mỏ sừng
    return C * (1 - m) + mau("#3b342b") * m


with k.chat("da-thu", co=1.0):
    hoa(k, [loft(BS, 22), dau, (np.array(VV), FF), *doi(bau((.38, 1.42, 2.02), (.15, .16, .2))), *doi(bau((.55, 1.45, .72), (.28, .5, .4))), *doi(bau((.52, 1.45, -.85), (.32, .55, .5)))], .036, 5600, [(1.05, -3.5), (1.5, -1.5), (1.5, 1.6), (1.25, 2.95)], to=to_bs, muot=3,
        tao=[((.4, 1.75, 2.08), .08, -.045), ((.36, 1.86, 2.06), (.12, .06, .14), .05), ((.17, 1.5, 2.66), (.05, .06, .07), -.04), ((.26, 1.3, 2.5), (.1, .02, .35), -.03), ((.8, 1.4, .1), (.15, .5, .06), -.025), ((.8, 1.4, -.3), (.15, .5, .06), -.025), ((.7, 1.5, -1.35), (.2, .4, .07), -.03), ((.5, 1.4, 1.2), (.2, .4, .06), -.04)])
with k.chat("go-tron", co=.6):
    for s in (1, -1):
        P = noi_suy([(s * .26, 1.85, 1.98, .13), (s * .34, 2.15, 2.2, .105), (s * .42, 2.42, 2.55, .07), (s * .43, 2.58, 3.06, .008)], 4)
        k.ong("#7d6f57", P[:, :3], P[:, 3], 10, c2="#d8ccad")
        k.ong("#8a7c62", [(s * .46, 1.4, 1.98), (s * .58, 1.3, 1.93), (s * .66, 1.22, 1.88)], [.08, .05, .008], 7, c2="#cdbf9e")
        for i in range(8):  # vảy sừng viền diềm
            a = s * (.21 + i * .23)
            p, q = np.array(diem_diem(a, .95, .05)), np.array(diem_diem(a, 1.13, .05))
            k.ong("#6d5f48", [p, (p + q) / 2, q], [.1, .075, .012], 6, c2="#b9aa86", det=.5)
    k.ong("#7d6f57", [(0, 1.68, 2.56), (0, 1.86, 2.68), (0, 2.0, 2.8)], [.11, .07, .01], 8, c2="#cfc3a3")
    vay_lung(k, [(float(np.interp(z, [b[1] for b in BS], [b[0] + b[3] for b in BS])) - .02, z, 1) for z in np.linspace(-3, -.95, 9)], "#4a4335", .07)
mat(k, .405, 1.755, 2.1, .043, huong=(1, .1, .5), con="#7a5526", mi="#38332a", mi_day=.28)


def quanh(z, a, ra):  # điểm trên lưng, a góc từ đỉnh
    y, r, t, d = (float(np.interp(z, [b[1] for b in BS], [b[i] for b in BS])) for i in (0, 2, 3, 4))
    return math.sin(a) * (r + ra), y + math.cos(a) * ((t if math.cos(a) > 0 else d) + ra), z


def tam_lung(c, z0, z1, a0, a1, ra, nz=5, na=17, chat="vai", co=.5):
    V = [quanh(z, a, ra) for z in np.linspace(z0, z1, nz) for a in np.linspace(a0, a1, na)]
    F = [[i * na + j, (i + 1) * na + j, (i + 1) * na + j + 1, i * na + j + 1] for i in range(nz - 1) for j in range(na - 1)]
    uv = [(a * .85, z) for z in np.linspace(z0, z1, nz) for a in np.linspace(a0, a1, na)]
    with k.chat(chat, co=co):
        k.them(V, F, c, uv=uv)


tam_lung("#b08a3c", -.68, .38, -1.36, 1.36, .042); tam_lung("#7a2c2c", -.62, .32, -1.3, 1.3, .05)  # chăn viền vàng
for z in (-.45, .1):
    tam_lung("#4b3222", z - .045, z + .045, -math.pi, math.pi, .062, 2, 33, "go-tron", .4)
with k.chat("go-tron", co=.4):  # yên da
    k.nan([((0, 2.36, -.17), (.3, .06, .4), 0, "#5d3b25"), ((0, 2.46, -.52), (.27, .1, .07), 0, "#4b2f1e"), ((0, 2.4, .2), (.17, .08, .06), 0, "#4b2f1e"), *[((s * .3, 2.27, -.15), (.14, .035, .24), -s * .5, "#5d3b25") for s in (1, -1)]], .03, 4, .4)
    k.ong(GO2, [(-.13, 2.42, .2), (-.11, 2.53, .22), (.11, 2.53, .22), (.13, 2.42, .2)], .022, 7)
k.xong(dam=.35, tia=20)
to3 = lambda V: to_mau(V, S, [((0, .4, 0), (.5, .4, .5), "#6a684f", .5), ((0, -.8, .1), (.5, .3, .5), S2, .6)], co=.35, bien=.2)
k = Khoi("kl-ba-sung-dui")
with k.chat("da-thu", co=1.0):
    hoa(k, [loft([(.4, 0, .15, .2, .2), (.2, 0, .3, .37, .37), (-.1, 0, .33, .39, .39), (-.4, .02, .27, .3, .31), (-.62, .03, .23, .24, .25), (-.78, .03, .17, .18, .18)], 16)], .035, 800, [(.4, 0), (-.8, 0)], to=to3, muot=2, tao=[((0, -.5, .28), (.3, .04, .1), -.02), ((0, -.6, .28), (.3, .04, .1), -.02)])
k.xong(dam=0, tia=16, dat=False)
k = Khoi("kl-ba-sung-cang")
with k.chat("da-thu", co=1.0):
    hoa(k, [loft([(.12, 0, .16, .16, .16), (.0, 0, .235, .24, .24), (-.25, -.01, .205, .21, .21), (-.45, 0, .205, .21, .2), (-.62, .02, .25, .27, .23), (-.75, .02, .25, .27, .23)], 16)], .025, 800, [(.12, 0), (-.75, 0)], to=to3, muot=2, tao=[((0, y, .2), (.3, .025, .15), -.018) for y in (-.12, -.2, -.36, -.44)])
with k.chat("go-tron", co=.4):
    for a in (-.75, 0, .75):
        k.nan([((math.sin(a) * .22, -.69, .02 + math.cos(a) * .24), (.07, .075, .06), 0, "#8f836b")], .02, 2, .4)
k.xong(dam=0, tia=16, dat=False)

# ===== CỔ DÀI: thân 9 m, khớp cổ ở (0; 4,3; 2,2) =====
C, C2, CB = "#66665a", "#3d423c", "#948a72"
BD = [(2.2, -8.6, .02, .02, .02), (2.06, -7.6, .085, .09, .09), (2.14, -6.4, .17, .18, .19), (2.5, -5.1, .29, .32, .34), (2.95, -3.9, .48, .52, .56), (3.32, -2.8, .78, .8, .86), (3.5, -1.7, 1.18, 1.12, 1.25), (3.5, -.5, 1.42, 1.36, 1.5),
      (3.56, .7, 1.42, 1.38, 1.5), (3.8, 1.5, 1.14, 1.1, 1.3), (4.08, 2.1, .9, .86, 1.0), (4.3, 2.5, .7, .66, .75)]
k = Khoi("kl-cd-than")
ds = [loft(BD, 24)]
for z in (-1.25, 1.35):
    s = 1 if z < 0 else -1  # gối sau gập ra trước, khuỷu trước gập ra sau
    ds += doi(loft([(.72, 3.4, z, .5, .75, .75), (.86, 2.6, z, .5, .66, .66), (.9, 1.8, z + .08 * s, .42, .46, .46), (.9, 1.3, z + .1 * s, .36, .38, .38), (.9, .7, z, .32, .33, .34), (.9, .22, z + .02, .41, .44, .4), (.9, 0, z + .03, .44, .48, .42)], 18))
with k.chat("da-thu", co=1.7):
    hoa(k, ds, .07, 7600, None, muot=3,
        to=da_bo_sat([(-8.6, 2.2, .1), (-6.4, 2.14, .19), (-3.9, 2.95, .55), (-1.7, 3.2, 2.1), (.7, 3.2, 2.3), (1.9, 3.5, 2.0), (2.5, 4.0, 1.1)], C, C2, CB, 1.7, .35, 1.6, .2),
        tao=[((1.35, 3.3, -.4 + i * .42), (.3, .9, .08), -.045) for i in range(3)] + [((1.0, 2.9, z), (.5, .9, .13), -.09) for z in (-.55, .62)] + [((.9, y, z + .35), (.5, .05, .3), -.035) for z in (-1.25, 1.35) for y in (1.05, 1.2, 1.36, 1.5)] + [((1.25, 3.0, -1.3), (.3, .6, .4), .08), ((1.15, 3.1, 1.4), (.3, .6, .35), .07)])
with k.chat("go-tron", co=.6):
    for s in (1, -1):
        for z in (-1.25, 1.35):
            for a in (-.8, -.27, .27, .8):
                k.nan([((s * .9 + math.sin(a) * .39, .12, z + .03 + math.cos(a) * .43), (.095, .13, .075), 0, "#9d917a")], .035, 2, .35)
    vay_lung(k, [(float(np.interp(z, [b[1] for b in BD], [b[0] + b[3] for b in BD])) - .02, z, .55 + .45 * math.sin(math.pi * (z + 8) / 10)) for z in np.linspace(-7.6, 2.2, 34)], "#565647", .13)
k.xong(dam=.3, tia=20)

k = Khoi("kl-cd-co")
CO = [(-.35, -.55, .8, .75, .8), (.15, .1, .74, .68, .74), (.9, .72, .56, .54, .6), (2.0, 1.28, .42, .42, .47), (3.3, 1.72, .34, .34, .37), (4.6, 2.02, .28, .28, .3), (5.35, 2.25, .25, .25, .27), (5.6, 2.45, .24, .22, .25)]
dau = loft([(5.6, 2.3, .2, .2, .2), (5.65, 2.55, .31, .27, .31), (5.62, 2.85, .3, .27, .29), (5.52, 3.15, .235, .19, .23), (5.47, 3.45, .245, .14, .2), (5.45, 3.63, .2, .1, .16), (5.45, 3.72, .06, .04, .06)], 18, vuong=2.3)


def to_co(V):
    y, z = V[:, 1], V[:, 2]
    f = (z - np.interp(y, [b[0] for b in CO], [b[1] for b in CO])) / np.interp(y, [b[0] for b in CO], [b[2] for b in CO])
    d = y > 5.35
    b = np.where(d, muot_(5.5, 5.36, y) * (z > 2.6), muot_(.25, .85, f))[:, None]
    v = np.where(d, muot_(5.65, 5.85, y) * .5, np.maximum(muot_(.2, .9, np.sin(y * 4.4 + np.sin(y * 1.7 + V[:, 0] * 4))) * muot_(.4, -.2, f) * .4, muot_(-.3, -.9, f) * .7))[:, None]
    A_ = mau(C) * (1 - v) + mau(C2) * v
    return (A_ * (1 - b) + mau(CB) * b) * loang(V, 1.2, .2, .07)[:, None]


with k.chat("da-thu", co=1.7):
    hoa(k, [loft(CO, 20), dau, bau((0, 5.86, 2.88), (.11, .12, .27)), *doi(bau((.2, 5.74, 2.72), (.09, .07, .14)))], .04, 4200, [(-.35, -.55), (.9, .72), (3.3, 1.72), (5.5, 2.35), (5.45, 3.7)], to=to_co, muot=3,
        tao=[((.29, 5.66, 2.76), .07, -.045), ((.09, 5.83, 3.1), (.05, .05, .08), -.045), ((.24, 5.42, 3.3), (.1, .03, .45), -.03), ((.24, 5.62, 3.0), (.06, .07, .12), -.03)] + [((0, y, float(np.interp(y, [b[0] for b in CO], [b[1] for b in CO]))), (1.2, .07, 1.2), -.035) for y in (.45, .75, 1.05, 1.4, 1.8, 2.3, 2.9)])
mat(k, .272, 5.67, 2.77, .045, huong=(1, .1, .4), con="#5f4322", mi="#3a3a32", mi_day=.28)
k.xong(dam=0, tia=20, dat=False)

# ===== THẰN LẰN BAY: sải cánh 5 m =====
BAY, BAY2, BAYB = "#6e4f3c", "#3b2b24", "#cdb692"
k = Khoi("kl-bay-than")
with k.chat("da-thu", co=.45):
    tb = da_bo_sat([(-.9, -.05, .06), (-.3, 0, .2), (.3, .02, .22), (.7, .12, .14), (1.2, .22, .14)], BAY, BAY2, BAYB, .35, .3, .3)

    def to_bay(V):
        C, y, z = tb(V), V[:, 1], V[:, 2]
        m = (muot_(.36, .46, y) * muot_(1.15, 1.0, z))[:, None]  # mào đỏ gạch, chóp sẫm
        r = muot_(.35, .1, z)[:, None]
        return C * (1 - m) + (mau("#8f4530") * (1 - r) + mau("#40221c") * r) * m * loang(V, .2, .2)[:, None]
    than = loft([(-.05, -.72, .03, .03, .03), (-.03, -.55, .09, .09, .1), (0, -.25, .17, .17, .19), (.02, .1, .21, .2, .23), (.03, .38, .18, .17, .2), (.07, .58, .1, .1, .12), (.14, .75, .075, .075, .085), (.21, .9, .075, .08, .08)], 18)
    dau = loft([(.24, .82, .06, .06, .06), (.27, .95, .1, .1, .1), (.25, 1.1, .085, .1, .09), (.21, 1.27, .055, .07, .06)], 14)
    mao = loft([(.3, 1.12, .03, .05, .04), (.38, .98, .035, .075, .08), (.48, .72, .026, .07, .08), (.57, .42, .016, .045, .05), (.62, .2, .006, .012, .012)][::-1], 12)
    dui = loft([(.1, -.06, -.42, .07, .06, .06), (.15, -.12, -.62, .05, .045, .045), (.17, -.14, -.8, .025, .025, .025), (.17, -.13, -1.0, .014, .014, .014)][::-1], 10)
    hoa(k, [than, dau, mao, *doi(dui), *doi(bau((.16, .05, .3), (.1, .1, .15)))], .017, 3000, [(-.05, -.7), (0, 0), (.2, .85), (.2, 1.27)], to=to_bay, muot=2,
        tao=[((.09, .29, 1.03), .035, -.02), ((0, -.2, .15), (.03, .08, .3), .015)])
with k.chat("go-tron", co=.4):  # mỏ dài hai mảnh, hơi hở
    for q, c in (([(.235, 1.12, .066, .07, .012), (.19, 1.4, .042, .055, .008), (.125, 1.75, .02, .03, .006), (.07, 2.05, .003, .004, .003)], "#b9a075"), ([(.165, 1.1, .06, .012, .05), (.125, 1.4, .036, .008, .038), (.075, 1.7, .016, .005, .02), (.045, 1.94, .003, .003, .003)], "#a08760")):
        V, F = loft(q, 12, 3)
        k.them(V, F, tron(c, "#4a3527", np.clip((V[:, 2] - 1.5) / .5, 0, 1)))
    for s in (1, -1):
        for j in (-1, 0, 1):
            k.ong("#4a372a", [(s * .17, -.13, -.98), (s * (.17 + j * .03), -.135, -1.06)], [.01, .003], 5)
mat(k, .089, .292, 1.035, .02, huong=(1, .1, .4), con="#b8731f", mi="#2f221c", mi_day=.28)
k.xong(dam=0, tia=16, dat=False)

k = Khoi("kl-bay-canh")  # cánh phải (+x), gốc ở vai
TR = noi_suy([(0, 0, .32), (.35, .05, .45), (.72, .09, .53), (1.1, .08, .51), (1.42, .05, .43), (1.85, .04, .2), (2.25, .02, -.07), (2.6, 0, -.35)], 4)
SA = noi_suy([(0, -.02, -.5), (.35, -.02, -.47), (.75, -.01, -.4), (1.15, 0, -.36), (1.55, 0, -.33), (1.95, .0, -.34), (2.3, 0, -.36), (2.6, 0, -.36)], 4)
nv = 9
with k.chat("da-thu", co=.55):
    W = np.array([a + (b - a) * v + (0, -.07 * math.sin(math.pi * v) * (1 - i / len(TR)) + .008 * math.sin(v * 5 + i * 1.9), 0) for i, (a, b) in enumerate(zip(TR, SA)) for v in np.linspace(0, 1, nv)])
    F = [[i * nv + j, i * nv + j + 1, i * nv + nv + j + 1, i * nv + nv + j] for i in range(len(TR) - 1) for j in range(nv - 1)]
    t = np.tile(np.linspace(0, 1, nv), len(TR))
    soi = 1 + .13 * np.where(np.arange(len(TR)) % 2, 1, -1)[:, None].repeat(nv, 1).ravel()  # gân sợi toả ra mép
    MC = tron("#8a5b40", "#c08a5e", np.clip(t * 1.3 - .1, 0, 1)) * (soi * np.where(t > .95, .6, 1) * loang(W, .5, .16))[:, None]
    uv = W[:, [0, 2]]
    k.them(W + (0, .004, 0), [f[::-1] for f in F] if np.cross(W[1] - W[0], W[nv] - W[0])[1] < 0 else F, MC, uv=uv)
    k.them(W - (0, .004, 0), F if np.cross(W[1] - W[0], W[nv] - W[0])[1] < 0 else [f[::-1] for f in F], MC * .85, uv=uv)
    x = TR[:, 0]
    r = np.interp(x, [0, .15, .4, .68, .78, 1.1, 1.36, 1.44, 1.52, 1.95, 2.0, 2.6], [.085, .075, .05, .052, .055, .038, .042, .045, .03, .024, .02, .006])
    k.ong(BAY, TR, r, 9, c2=BAY2)
with k.chat("go-tron", co=.3):
    for j in range(3):  # ba ngón vuốt ở cổ tay
        k.ong("#4b382c", [(1.38 + j * .04, .06, .45), (1.4 + j * .06, .07, .53), (1.42 + j * .065, .05, .59), (1.42 + j * .07, .01, .61)], [.016, .013, .01, .002], 5, c2="#241c17")
k.xong(dam=0, tia=16, dat=False)

# ===== KHỦNG LONG CON và TRỨNG =====
k = Khoi("kl-con")
BC2 = [(.47, -.85, .006, .006, .006), (.43, -.7, .03, .03, .03), (.405, -.5, .06, .062, .066), (.42, -.3, .11, .11, .125), (.44, -.1, .152, .15, .17), (.5, .06, .148, .14, .165), (.61, .145, .102, .1, .125), (.73, .165, .076, .078, .088), (.82, .15, .07, .07, .08)]
dau = loft([(.88, .03, .05, .05, .05), (.9, .11, .12, .1, .1), (.888, .23, .122, .095, .1), (.86, .35, .088, .06, .07), (.842, .46, .07, .04, .054), (.838, .52, .035, .022, .034)], 18)
ds = [loft(BC2, 18), dau, *doi(bau((.115, .39, -.05), (.08, .14, .125))), *doi(bau((.08, .965, .2), (.035, .02, .06))),
      *doi(loft([(.15, .4, -.03, .07, .1, .1), (.155, .29, .04, .055, .065, .07), (.158, .19, .0, .034, .036, .042), (.158, .11, -.045, .026, .027, .03), (.158, .03, -.01, .032, .036, .034)], 12)),
      *doi(loft([(.1, .56, .1, .04, .045, .045), (.18, .48, .14, .03, .032, .032), (.21, .44, .2, .02, .022, .022), (.215, .435, .25, .02, .018, .018)], 10))]
for a in (-.5, 0, .5):
    d = (math.sin(a), math.cos(a))
    ds += doi(bau((.158 + d[0] * .055, .02, .01 + d[1] * .06), (.019, .02, .05), (0, a, 0), 2))
with k.o("mau"), k.chat("da-thu", co=.28):
    hoa(k, ds, .0125, 3400, None, muot=2, to=da_bo_sat([(-.85, .47, .02), (-.5, .405, .065), (-.1, .44, .16), (.1, .56, .2), (.2, .87, .1), (.5, .84, .05)], "#cfcfcf", "#6e6e6e", "#ffffff", .13, .6, .15),
        tao=[((.112, .905, .27), .034, -.014), ((.032, .872, .5), .013, -.009), ((.08, .828, .38), (.03, .007, .13), -.01)])
    for y, z, s in [(1.0, .1, 1), (.965, .02, 1.1), (.84, .055, 1), (.74, .075, 1.1), (.67, .05, 1.2), (.635, -.02, 1.3), (.605, -.1, 1.3), (.565, -.2, 1.2), (.525, -.3, 1.1), (.485, -.42, 1), (.46, -.54, .8), (.455, -.65, .6)]:
        k.ong("#8a8a8a", [(0, y - .025, z + .01), (0, y + .016 * s, z - .008), (0, y + .042 * s, z - .035 * s)], [.02 * s, .014 * s, .002], 6, c2="#ffffff", det=.45)
mat(k, .112, .907, .272, .025, huong=(1, .1, .5), con="#b9822a", mi="#33302a", mi_day=.24)
with k.chat("go-tron", co=.3):
    for s in (1, -1):
        for a in (-.5, 0, .5):
            vuot_(k, (s * .158 + math.sin(a) * .1, .022, .01 + math.cos(a) * .108), (math.sin(a), 0, math.cos(a)), .045, .011)
        for j in (-1, 1):
            k.ong("#332c25", [(s * .215 + j * .011, .432, .262), (s * .215 + j * .014, .42, .29), (s * .215 + j * .014, .4, .298)], [.009, .006, .001], 5)
with k.chat("men"), k.chi("gan"):
    for s in (1, -1):
        for i in range(7):
            k.ong("#e5dcc4", [(s * (.083 - .002 * i - .0006 * i * i), .826, .36 + i * .02), (s * (.083 - .002 * i - .0006 * i * i), .806, .363 + i * .02)], [.0048, .0008], 4)
gian(k, 1.2, 1, (0, 1.12))
k.mau_san = {"mau": "#7f8a4e"}
k.xong(dam=.3, tia=16)

k = Khoi("kl-trung")  # vỏ sần, lốm đốm như trứng chim
with k.o("mau"), k.chat("dat-nung", co=.35):
    P = noi_suy([(0, .0), (.012, .12), (.06, .215), (.2, .31), (.4, .328), (.58, .28), (.72, .195), (.8, .11), (.832, .045), (.84, .0)], 3)
    m, a = 40, np.linspace(0, TAU, 40, endpoint=False)
    V = np.array([(math.cos(q) * r, y, math.sin(q) * r) for y, r in np.maximum(P, 0) for q in a])
    F = [[i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(len(P) - 1) for j in range(m)]
    n = np.random.default_rng(7).random(len(V))
    dom = np.where(n > .86, .42, np.where(n > .72, .72, 1))
    k.them(V, F, mau("#ffffff") * (dom * loang(V, .25, .1, .04))[:, None], uv=np.array([(q * .3, y) for y, r in P for q in a]), vong=TAU * .3)
k.mau_san = {"mau": "#cdbb95"}
k.xong(dam=.3, tia=16)

k = Khoi("kl-o")  # ổ đất đắp, lót cành khô và lá mục
r_ = np.random.default_rng(11)
with k.chat("dat", co=.35):
    P = noi_suy([(0, 1.22), (.1, 1.16), (.26, 1.02), (.3, .92), (.24, .8), (.12, .62), (.08, .0)], 2)
    m = 30
    V = np.array([(math.cos(q) * r * s, y * (1 + .16 * math.sin(q * 5 + 1)) , math.sin(q) * r * s) for y, r in np.maximum(P, 0) for q in np.arange(m) * TAU / m for s in [1 + .035 * math.sin(q * 3) + .02 * math.sin(q * 11)]])
    k.them(V, [[i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(len(P) - 1) for j in range(m)], mau("#8a6b48") * loang(V, .5, .18, .08)[:, None])
with k.chat("vo-cay", co=.3):
    for i in range(46):
        a, r, y = r_.uniform(0, TAU), r_.uniform(.8, 1.08), r_.uniform(.24, .36)
        d = np.array((-math.sin(a), 0, math.cos(a))) + r_.normal(0, .3, 3) * (1, .35, 1)
        p, l = np.array((math.cos(a) * r, y, math.sin(a) * r)), r_.uniform(.22, .42)
        k.ong(("#7a6146", "#8f7655", "#5f4a36")[i % 3], [p - d * l, p + (0, .03, 0), p + d * l], [.018, .015, .006], 4)
with k.chat("la-xanh"):
    for i in range(44):
        a, r = r_.uniform(0, TAU), r_.uniform(.25, 1.0)
        k.la(("#8a7a45", "#a38a50", "#6f7040")[i % 3], (math.cos(a) * r, .1 + .24 * muot_(.5, .9, r), math.sin(a) * r), (r_.normal(), .18, r_.normal()), .34, .09, None, .35, dot=2)
k.xong(dam=.3, tia=16)

# ===== CÔNG VIÊN =====
def la_duong_xi(k, goc, huong, dai, rong, n=12, c="#3f6b30", c2="#7d9a48", cong=.6, r=.02):
    """Tàu lá dương xỉ: sống lá cong rủ, hai hàng lá chét ngắn dần về chóp."""
    h = np.array(huong, float)
    h /= np.linalg.norm(h)
    ng = np.cross(h, (0, 1, 0))
    ng /= np.linalg.norm(ng)
    diem = lambda t: np.array(goc, float) + h * dai * t - np.array((0, 1, 0)) * cong * dai * t * t
    k.ong("#5d5a34", [diem(t) for t in (0, .33, .66, 1)], [r, r * .8, r * .5, r * .15], 4)
    for i in range(n):
        t = .1 + .88 * (i + .5) / n
        l = rong * (math.sin(math.pi * min(1, t * .9 + .12)) ** .7 + .06)
        d = diem(min(1, t + .03)) - diem(t)
        d /= np.linalg.norm(d)
        for s in (1, -1):
            k.la(c, diem(t), s * ng + d * .45 - (0, .12, 0), l, dai / n * .82, c2, .22, dot=1, len_=(0, 1, 0))


def ngon_lua(k, x, y, z, s):
    with k.o("den"):
        for a, dx, h in ((0, 0, 1), (2, .07, .7), (4.2, -.06, .62)):
            k.tien("#ff9a2e", [(y, .0), (y + .1 * s, .15 * s * h), (y + .3 * s * h, .13 * s * h, .13 * s * h, .02, 0), (y + .6 * s * h, .06 * s * h, .06 * s * h, dx * .3, 0), (y + .95 * s * h, 0, 0, dx * .8, 0)], 8, tam=(x + dx * s, z + math.sin(a) * .06 * s))


k = Khoi("kl-cong")  # cổng rộng 12 m, bảng chữ ở y = 8,2 mặt +z
r_ = np.random.default_rng(21)
for s in (1, -1):
    x = s * 6.9
    with k.chat("da", co=1.2):
        hop_nhe(k, "#5f594e", x, 3.3, 0, 1.9, 6.6, 1.7)  # lõi vữa sẫm nhìn thấy ở khe đá
        for j in range(9):  # mỗi hàng đá xếp so le
            t, y = 1 - j * .028, .36 + j * .73
            w, d = 2.3 * t, 2.1 * t
            for mat_ in range(4):
                ngang, sau = (w, d) if mat_ % 2 == 0 else (d, w)
                cat = np.r_[0, np.sort((np.arange(1, 3) + r_.uniform(-.22, .22, 2)) / 3), 1] if (j + mat_) % 2 else np.r_[0, .5 + r_.uniform(-.14, .14), 1]
                with k.tai(x, y, 0, ry=mat_ * math.pi / 2):
                    for a, b in zip(cat[:-1], cat[1:]):
                        nho = r_.uniform(-.03, .06)
                        k.hop(("#8d8578", "#9a9181", "#7c7466", "#87806f")[r_.integers(4)], ((a + b) / 2 - .5) * ngang, 0, sau / 2 - .2 + nho, (b - a) * ngang - .035, .7, .4, rz=r_.uniform(-.012, .012), vat=.045)
        k.hop("#837b6c", x, 6.72, 0, 2.1, .26, 1.95, vat=.05)
    with k.chat("la-xanh"):  # dây leo bám trụ
        for i in range(90):
            y = r_.uniform(.2, 1) ** 1.3 * 6.4
            xx = x + math.sin(y * 1.6 + s) * .55 + r_.normal(0, .22)
            k.la(("#4a6b32", "#5e7d3b", "#3c5a2b")[i % 3], (xx, y, 1.05 * (1 - y * .036) + .05), (r_.normal(), -.8, .5), .3, .2, None, .3, dot=1, len_=(0, .3, 1))
    with k.chat("go-tron", co=1.2):
        k.ong(GO, [(x, 6.6, 0), (x + .04, 8, 0), (x, 9.9, 0)], [.36, .32, .29], 12)
        P = noi_suy([(x - s * .55, 6.6, .6, .25), (x - s * 1.35, 7.3, 1.25, .22), (x - s * 1.75, 8.3, 1.6, .16), (x - s * 1.55, 9.6, 1.35, .015)], 4)
        k.ong("#8f8063", P[:, :3], P[:, 3], 12, c2="#ddd2b4")
        k.ong(GO2, [(x + s * .2, 5.6, 1.0), (x + s * .2, 6.85, 1.27)], [.07, .09], 8)
    with k.chat("kim-loai"):
        k.tien("#33302d", [(6.75, .08), (6.85, .2), (7.1, .34), (7.12, .37), (7.16, .37), (7.14, .3), (6.95, .12)], 14, tam=(x + s * .2, 1.27))
        k.vanh("#33302d", x + s * .2, 6.1, 1.1, .1, .025, canh=10, ngang=4)
    ngon_lua(k, x + s * .2, 7.08, 1.27, .8)
    with k.chat("vai", co=.3):  # thừng buộc trụ với xà
        for y in (6.95, 9.35):
            for j in range(4):
                k.vanh("#a98f62", x, y - .12 + j * .08, 0, .37, .035, canh=12, ngang=4, rx=.12 * (j % 2))
    with k.chat("la-xanh"):
        for i in range(7):
            a = i * TAU / 7 + s
            la_duong_xi(k, (x, 6.9, 0), (math.cos(a), .75, math.sin(a)), 1.8, .46, 12, cong=.6, r=.03)
with k.chat("go-tron", co=1.4, huong="x"):
    k.ong(GO2, [(-7.8, 9.33, 0), (-2, 9.38, .02), (3, 9.34, 0), (7.8, 9.35, 0)], [.24, .28, .27, .23], 12)
    k.ong(GO2, [(-7.5, 6.93, 0), (0, 6.97, .02), (7.5, 6.93, 0)], [.21, .24, .2], 12)
with k.chat("go", co=1.6, huong="x"):  # bảng ghép bốn ván
    for i in range(4):
        k.hop(("#8a6644", "#7d5b3c", "#91704c", "#83603f")[i], r_.uniform(-.06, .06), 7.4 + i * .5, r_.uniform(-.008, 0), 9.2 + r_.uniform(-.14, .1), .485, .33, vat=.02)
with k.chat("go-tron", co=.8):
    for x in (-3.9, 0, 3.9):
        k.hop(GO2, x, 8.15, -.21, .26, 2.3, .12, vat=.02)
with k.chat("vai", co=.3):  # dây chão treo bảng lên xà
    for x in (-3.9, 3.9):
        k.ong("#a98f62", [(x, 9.1, .12), (x, 9.45, .29), (x, 9.68, 0), (x, 9.3, -.28)], .045, 6)
with k.chat("kim-loai"), k.chi("gan"):
    for x in (-3.9, 0, 3.9):
        for i in range(4):
            k.cau("#3d3833", x, 7.4 + i * .5, .17, .045, .045, .025, 1)
k.xong(dam=.3, tia=20)

k = Khoi("kl-nha")  # nhà trưng bày 15 x 11 m, mái vòm lợp tranh, mặt trước +z
with k.chat("da", co=1.3):
    k.hop("#8f8776", 0, .22, 0, 15.6, .44, 11.6, vat=.05)
    for x in np.arange(-7.4, 7.5, 1.06):  # viên bó nền
        k.hop(("#9b9280", "#857d6d")[int(x * 9) % 2], x, .24, 5.72, 1.03, .5, .3, vat=.03)
with k.chat("da"):
    hop_nhe(k, "#a59b88", 0, .47, 5.2, 14.8, .06, 1.2, day=True)
with k.o("tuong"), k.chat("voi"):
    hop_nhe(k, "#ffffff", 0, 2.4, -.3, 14, 4.2, 9.6)
with k.chat("da", co=1.1):
    for (x, z, w, d) in ((-4.3, 4.53, 5.5, .12), (4.3, 4.53, 5.5, .12), (-7.03, -.3, .12, 9.7), (7.03, -.3, .12, 9.7), (0, -5.13, 14.1, .12)):
        k.hop("#7d7566", x, .85, z, w, .7, d, vat=.02)
with k.chat("go-tron", co=1.2):
    for i in range(6):
        x = -6.9 + i * 2.76
        k.ong(GO, [(x, .5, 5.0), (x + .02, 2.5, 5.0), (x, 4.85, 5.0)], [.24, .21, .2], 12)
        for s in (1, -1):
            k.ong(GO2, [(x, 3.9, 5.0), (x + s * .62, 4.62, 5.0)], .08, 7)
    for x in (-7.02, 7.02):
        for z in (-4.95, -1.75, 1.25, 4.4):
            k.hop(GO2, x, 2.5, z, .2, 4.1, .24, vat=.02)
with k.chat("da"):
    for i in range(6):
        k.tien("#8b8373", [(.44, .36), (.7, .34), (.76, .27)], 10, tam=(-6.9 + i * 2.76, 5.0))
with k.chat("go-tron", co=1.2, huong="x"):
    k.ong(GO2, [(-7.7, 4.72, 5.0), (7.7, 4.72, 5.0)], .19, 10)


def cua_kinh(x, y, z, w, h, ry, cot=2, sang=.7):
    """Cửa sổ khung gỗ nhô khỏi tường, có đố và bậu."""
    with k.tai(x, y, z, ry=ry):
        o_kinh(k, 0, 0, .02, w, h, sang=sang)
        with k.chat("go-tron", co=.8):
            for s in (1, -1):
                k.hop(GO2, s * (w / 2 + .03), 0, .05, .13, h + .2, .14, vat=.012)
                k.hop(GO2, 0, s * (h / 2 + .03), .05, w + .2, .13, .14, vat=.012)
            for i in range(1, cot):
                k.hop(GO, (i / cot - .5) * w, 0, .04, .05, h, .06, vat=.008)
            k.hop(GO, 0, h * .18, .04, w, .05, .06, vat=.008)
            k.hop(GO, 0, -h / 2 - .1, .11, w + .36, .07, .28, vat=.012)


for s in (-1, 1):
    for i in range(3):
        cua_kinh(s * (2.7 + i * 1.95), 2.6, 4.5, 1.35, 2.2, 0)
        cua_kinh(s * 7.0, 2.6, -3.35 + i * 3.1, 1.7, 2.1, s * math.pi / 2)
cua_kinh(0, 1.98, 4.5, 2.4, 2.9, 0, 4, 1)
with k.chat("dong"):
    for s in (1, -1):
        k.ong("#a8853f", [(s * .12, 1.55, 4.62), (s * .12, 1.6, 4.7), (s * .12, 2.15, 4.7), (s * .12, 2.2, 4.62)], .025, 6)
a = np.linspace(0, math.pi, 25)
with k.chat("tranh", co=1.2):  # mái tranh bảy lớp so le, mép lớp trên chờm lớp dưới
    lop = 8
    Z = np.linspace(-6.2, 6.4, 15)
    cs = lambda q, ra, j: (math.cos(q) * (8.3 + ra), 4.35 + math.sin(q) * (3.6 + ra), Z[j])
    for i in range(lop):
        for s in (0, 1):
            q0, q1 = i / lop * math.pi / 2 - (.035 if i else .0), (i + 1) / lop * math.pi / 2 + .02
            V, U, CC = [], [], []
            for j in range(15):
                g = .02 * math.sin(j * 2.3 + i * 1.7 + s)
                for q, ra in ((q0 + g, -.08), (q0 + g, .1), ((q0 + q1) / 2, .06), (q1, .0)):
                    V.append(cs(math.pi - q if s else q, ra, j)); U.append((Z[j], q * 6 + ra)); CC.append((.62 if ra < 0 else .95) * r_.uniform(.88, 1.1))
            F = [[j * 4 + t, j * 4 + t + 1, j * 4 + 5 + t, j * 4 + 4 + t] for j in range(14) for t in range(3)]
            k.them(V, F if not s else [f[::-1] for f in F], mau("#a58a58") * np.array(CC)[:, None], uv=U)
    V = [(math.cos(q) * 8.2, 4.3 + math.sin(q) * 3.5, z) for z in (-6.2, 6.4) for q in a]  # mặt dưới mái
    k.them(V, [[i, i + 1, 26 + i, 25 + i] for i in range(24)], "#5c4a31")
    k.ong("#8b7146", [(0, 8.0, -6.3), (0, 8.03, 0), (0, 8.0, 6.5)], .2, 8, det=.5)
with k.chat("go", co=1.5, huong="y"):
    for z, d in ((-5.1, -1), (4.5, 1)):  # hồi nhà ván dọc
        V = [(math.cos(q) * 8.0, 4.4 + math.sin(q) * 3.35, z) for q in a]
        k.them(V, [list(range(25)) if d > 0 else list(range(25))[::-1]], "#9c7b54")
with k.chat("go-tron", co=1.2):
    for z in (-6.25, 6.45):
        k.ong(GO2, [(math.cos(q) * 8.25, 4.38 + math.sin(q) * 3.5, z) for q in a], .15, 8)
    for x in (-5.2, -2.6, 2.6, 5.2):  # chống hồi
        k.hop(GO2, x, 4.4 + 1.67 * math.sqrt(1 - (x / 8) ** 2), 4.56, .2, 3.35 * math.sqrt(1 - (x / 8) ** 2), .14, vat=.015)
    k.vanh(GO2, 0, 6.15, 4.55, .78, .1, rx=math.pi / 2, canh=22, ngang=6)
with k.chat("go-tron", co=.6):
    for i in range(6):
        k.hop(GO, 0, 5.62 + i * .21, 4.56, 2 * math.sqrt(max(.05, .55 - (i * .21 - .53) ** 2)), .15, .05, rx=.5, vat=.008)
# lưng nhà
for x in (-4.2, 4.2):
    so_sau(k, x, 2.7, -5.1, 1.9, 1.3, "kinh", c=GO, nguong=GO)
cua_sau(k, 0, .47, -5.19, 1.9, 2.5, c=GO, canh="#5f4a36", so_canh=2, bac=None)
k.xong(dam=.35, tia=20)


def xuong_dai(k, a, b, r, c=XUONG, cong=(0, 0, 0)):
    """Xương ống: hai đầu phình thành khớp, giữa thon."""
    a, b, g = np.array(a, float), np.array(b, float), np.array(cong, float)
    T = np.array([0, .06, .2, .55, .84, .95, 1])
    k.ong(c, [a + (b - a) * t + g * math.sin(math.pi * t) for t in T], r * np.array([1, 1.55, .95, .75, 1.1, 1.5, .9]), 6)


def so_thu_du(k, tg, luoi, rang_=9):
    """Sọ thú dữ dài 1 đơn vị (z 0..1), có hốc mắt, hốc trước mắt, lỗ mũi."""
    ho = [((.17, .37, .35), (.075, .08, .06), -.11), ((.11, .32, .57), (.07, .075, .1), -.1), ((.07, .34, .86), (.05, .04, .06), -.06), ((.2, .3, .14), (.08, .09, .07), -.11), ((.1, .52, .2), (.07, .05, .1), -.05)]

    def to(V):
        x = np.c_[np.abs(V[:, 0]), V[:, 1:]]
        t = np.zeros(len(V))
        for p, r, _ in ho:
            t = np.maximum(t, np.exp(-1.6 * (((x - p) / np.array(r)) ** 2).sum(1) ** 1.5))
        return tron(XUONG, "#3a2f24", t * .9) * loang(V, .2, .16, .05)[:, None]
    hoa(k, [loft([(.34, 0, .1, .1, .12), (.36, .1, .2, .17, .2), (.36, .27, .2, .19, .2), (.33, .45, .14, .18, .17), (.29, .65, .11, .15, .13), (.27, .85, .09, .13, .11), (.25, .96, .06, .09, .08), (.245, 1, .02, .03, .03)], 16, vuong=2.4), *doi(bau((.17, .46, .3), (.05, .035, .1)))], luoi, tg, [(.34, 0), (.36, .3), (.25, 1)], to=to, muot=2, tao=ho)
    rang(k, [((s * (.105 - .035 * t - .02 * t ** 4), .21, .42 + .52 * t), (s * (.105 - .035 * t - .02 * t ** 4), .175 - l, .405 + .52 * t), .016) for s in (1, -1) for i, t in enumerate(np.linspace(0, 1, rang_)) for l in [.075 + .035 * ((i * 7) % 3)]])


def dot_song(k, p, t, r, gai, ngang):
    """Một đốt sống: thân trống, gai trên lưng, hai mỏm ngang."""
    p, t = np.array(p, float), np.array(t, float) / np.linalg.norm(t)
    n = np.array((0, t[2], -t[1]))
    k.ong(XUONG, [p - t * r * .8, p, p + t * r * .8], [r, r * .72, r], 5)
    if gai:
        k.ong(XUONG, [p + n * r * .6, p + n * (r + gai) - t * gai * .3], [r * .5, r * .32], 4, det=.45)
    if ngang:
        k.ong(XUONG, [p + (-ngang, r * .5, 0), p + (0, r * .7, 0), p + (ngang, r * .5, 0)], [r * .2, r * .38, r * .2], 3)


k = Khoi("kl-xuong")  # bộ xương bạo chúa trên bệ, dài 8 m
giam(k, sai=.008, be=.05)
with k.chat("da", co=1.2):
    with k.chi("gan"):
        k.tien("#8a8272", [(0, 2.8), (.1, 2.8), (.14, 2.7), (.46, 2.7), (.5, 2.76), (.6, 2.76), (.62, 2.7), (.56, 2.62), (.56, 0)], 36)
    with k.chi("xa"):
        V = np.array([(r * math.sin(i * TAU / 20), y, r * math.cos(i * TAU / 20)) for y, r in ((0, 2.76), (.61, 2.74), (.61, 2.6)) for i in range(20)])
        k.them(V, [[a * 20 + i, a * 20 + (i + 1) % 20, a * 20 + 20 + (i + 1) % 20, a * 20 + 20 + i] for a in range(2) for i in range(20)], "#8a8272")
with k.chat("hat"):
    with k.chi("gan"):
        k.tien("#b79d72", [(.58, 2.62), (.6, 1.5), (.585, 0)], 24)
    with k.chi("xa"):
        k.them([(2.62 * math.sin(i * TAU / 20), .6, 2.62 * math.cos(i * TAU / 20)) for i in range(20)], [list(range(20))], "#b79d72")
with k.chat("dong"):
    k.hop("#a5813c", 0, .36, 2.74, 1.1, .3, .05, rx=-.05, vat=.01)
song = noi_suy([(3.3, -4.2, .03), (3.05, -3.2, .06), (3.05, -2.2, .1), (3.25, -1.1, .15), (3.42, -.2, .19), (3.6, .7, .18), (4.0, 1.45, .16), (4.6, 1.95, .14), (5.15, 2.42, .13)], 8)
L = np.r_[0, np.cumsum(np.hypot(*np.diff(song[:, :2], axis=0).T))]
with k.chat("dat-nung", co=.8):
    t, i = 0.0, 0
    while t < L[-1]:
        y, z, r = (float(np.interp(t, L, song[:, q])) for q in range(3))
        y2, z2 = (float(np.interp(min(t + .05, L[-1]), L, song[:, q])) for q in (0, 1))
        y1, z1 = (float(np.interp(max(t - .05, 0), L, song[:, q])) for q in (0, 1))
        dot_song(k, (0, y, z), (0, y2 - y1, z2 - z1), r, .05 + r * 1.35, r * 1.5 if z < 1.4 else r * .9)
        t += max(.09, r * 2.05)
    with k.chi("xa"):  # đốt sống bé quá nên bản xa bỏ hết, thay bằng một dải liền từ đuôi tới cổ
        S = song[::4]
        k.ong(XUONG, np.c_[S[:, 0] * 0, S[:, 0] + S[:, 2] * .5, S[:, 1]], S[:, 2] * 1.35, 4)
    for i in range(11):  # xương sườn cong ôm lồng ngực
        z = -.25 + i * .165
        y, f = float(np.interp(z, song[:, 1], song[:, 0])), math.sin(math.pi * (i + 2.2) / 13)
        for s in (1, -1):
            P = noi_suy([(s * .1, y + .06, z), (s * .62 * f, y - .12, z - .03), (s * .8 * f, y - .75 * f, z + .02), (s * .55 * f, y - 1.4 * f, z + .14), (s * .16, y - 1.62 * f, z + .26)], 2)
            k.ong(XUONG, P, np.linspace(.055, .024, len(P)), 4, det=.6)
    for s in (1, -1):
        k.nan([((s * .26, 3.52, -.42), (.045, .3, .62), 0, XUONG), ((s * .24, 3.3, -.3), (.07, .2, .22), 0, XUONG)], .045, 3, .35)  # cánh chậu
        xuong_dai(k, (s * .2, 3.2, -.15), (s * .12, 2.25, .3), .075); xuong_dai(k, (s * .2, 3.2, -.45), (s * .1, 2.45, -1.0), .06)
        g, c_, b = [(s * .5, 1.98, .38 * d + .12) for d in (1,)][0], (s * .5, 1.16, -.52), (s * .52, .74, -.12)
        xuong_dai(k, (s * .32, 3.25, -.35), g, .125, cong=(0, 0, .07)); xuong_dai(k, (g[0], g[1] - .05, g[2] - .04), c_, .095)
        xuong_dai(k, (s * .57, 1.9, .34), (s * .56, 1.2, -.5), .045)
        for a in (-.42, 0, .42):
            d = np.array((math.sin(a), 0, math.cos(a)))
            goc = np.array(b) + d * .08
            xuong_dai(k, np.array(c_) + (a * .1, -.04, .02), goc, .05)
            for j in range(3):
                xuong_dai(k, goc + d * (.05 + j * .2) - (0, .02 * j, 0), goc + d * (.22 + j * .2) - (0, .02 * j + .02, 0), .042 - j * .005)
            k.ong("#8d7b5c", [goc + d * .66 - (0, .05, 0), goc + d * .76 - (0, .05, 0), goc + d * .84 - (0, .11, 0)], [.04, .03, .004], 6)
        k.ong(XUONG, [(s * .42, 3.95, .75), (s * .5, 3.6, 1.15), (s * .42, 3.1, 1.6)], [.09, .06, .1], 7, det=.4)
        xuong_dai(k, (s * .44, 3.05, 1.6), (s * .58, 2.72, 1.42), .045); xuong_dai(k, (s * .58, 2.7, 1.44), (s * .54, 2.62, 1.72), .032)
        for j in (-1, 1):
            k.ong(XUONG, [(s * .54 + j * .03, 2.62, 1.75), (s * .54 + j * .05, 2.58, 1.88), (s * .54 + j * .05, 2.5, 1.94)], [.022, .018, .003], 5)
    with k.tai(0, 4.62, 2.38, s=1.7):
        so_thu_du(k, 1200, .02, 9)
        with k.tai(0, .16, .16, rx=.24):  # hàm dưới há nhẹ
            for s in (1, -1):
                V, F = loft([(s * .15, .0, 0, .02, .05, .05), (s * .14, -.03, .15, .024, .07, .06), (s * .1, -.03, .42, .024, .045, .05), (s * .055, -.02, .68, .024, .035, .05), (0, -.02, .78, .02, .03, .04)], 8)
                k.them(V, F, XUONG)
            rang(k, [((s * (.115 - .06 * t), .01, .34 + .38 * t), (s * (.115 - .06 * t), .085, .33 + .38 * t), .013) for s in (1, -1) for t in np.linspace(0, 1, 7)])
with k.chat("kim-loai"):  # giá thép đỡ
    k.ong("#35353a", [(0, .58, -.15), (0, 3.25, -.15)], .045, 8); k.ong("#35353a", [(0, .58, 1.3), (0, 3.7, 1.3)], .035, 8); k.ong("#35353a", [(0, .58, -2.1), (0, 2.95, -2.1)], .03, 8)
    for z in (-.15, 1.3, -2.1):
        k.tien("#35353a", [(.58, .16), (.61, .16), (.62, .06)], 12, tam=(0, z))
    with k.chi("xa"):
        for y, z in ((3.25, -.15), (3.7, 1.3), (2.95, -2.1)):
            k.ong("#35353a", [(0, .58, z), (0, y, z)], .045, 4)
k.xong(dam=.3, tia=16)

k = Khoi("kl-duong-xi")  # dương xỉ thân gỗ
r_ = np.random.default_rng(5)
with k.chat("vo-cay", co=.6):
    k.ong("#6b523d", [(0, 0, 0), (.06, .5, .02), (.1, 1.5, .05), (.09, 2.6, .03), (.05, 3.4, 0)], [.3, .21, .18, .16, .19], 10)
    for i in range(42):  # gốc cuống lá cũ xếp xoắn
        a, y = i * 2.4, .35 + i * .07
        g = np.array((np.interp(y, [0, 1.5, 3.4], [0, .1, .05]) + math.cos(a) * .15, y, math.sin(a) * .15))
        k.ong("#54402f", [g, g + (math.cos(a) * .09, .11, math.sin(a) * .09)], [.045, .02], 4)
with k.chat("la-xanh"):
    for i in range(15):
        a, tre = i * 2.4 + .3, i >= 10
        la_duong_xi(k, (.05, 3.4, 0), (math.cos(a), 1.35 if tre else .62 - .03 * (i % 4), math.sin(a)), (2.1 if tre else 2.95) * r_.uniform(.9, 1.04), .5 if tre else .62, 15, ("#3c6630", "#466f33", "#345a2c")[i % 3], "#7b9446", .5 if tre else .72, .03)
    for i in range(3):
        a = i * 2.1
        k.ong("#7d8a4a", [(.05, 3.4, 0), (.05 + math.cos(a) * .12, 3.8, math.sin(a) * .12), (.05 + math.cos(a) * .25, 4.0, math.sin(a) * .25), (.05 + math.cos(a) * .3, 3.88, math.sin(a) * .3)], [.03, .025, .03, .02], 5)  # đọt non cuộn
gian(k, .95, 1, (0, 3.95))
k.xong(dam=.3, tia=16)
k = Khoi("kl-bui")  # bụi dương xỉ thấp
with k.chat("la-xanh"):
    for i in range(10):
        a = i * 2.4
        la_duong_xi(k, (0, .03, 0), (math.cos(a), 1.25 + .55 * (i % 3), math.sin(a)), 1.4 * r_.uniform(.82, 1.05), .25, 15, ("#44702f", "#4d7a36", "#3a6129")[i % 3], "#88a04e", .42, .011)
k.xong(dam=.2, tia=16)

k = Khoi("kl-rao")  # rào khổng lồ, dài 6 m, cao 3,4 m
with k.chat("be-tong", co=.8):
    k.hop("#8f8c82", -3, .16, 0, .62, .32, .62, vat=.03)
with k.chat("kim-loai", co=.7):
    for s in (1, -1):  # cột thép chữ H
        k.hop("#5d625f", -3, 2.0, s * .13, .3, 3.5, .03, vat=.005)
    k.hop("#555a57", -3, 2.0, 0, .03, 3.5, .25, vat=.004)
    k.hop("#5d625f", -3, .34, 0, .44, .04, .44, vat=.006); k.hop("#4c504e", -3, 3.77, 0, .34, .04, .34, vat=.006)
    k.tru("#4c504e", -3, 3.82, 0, .07, .08, .08, 10)
with k.o("den"), k.chat("nhua"):
    k.cau("#d9483b", -3, 3.92, 0, .075, .09, .075, 2)
for i in range(6):
    y = .5 + i * .58
    with k.chat("men"):
        k.ong("#6b4a35", [(-3, y, .14), (-3, y, .2), (-3, y, .21), (-3, y, .27)], [.035, .035, .05, .03], 8)
    with k.chat("thep"):
        k.ong("#8b9094", [(-3, y, .24), (-1.5, y - .03, .24), (0, y - .045, .24), (1.5, y - .03, .24), (3, y, .24)], .017, 5)
with k.chat("thep"):
    for x in (-1, 1):
        k.ong("#7b8084", [(x, .44, .24), (x, 3.38, .24)], .012, 4)
with k.chat("kim-loai", co=.5):  # biển cảnh báo điện
    k.hop("#c9a227", 0, 1.96, .265, .56, .42, .012, vat=.004)
    k.hop("#2a2a28", 0, 1.82, .273, .42, .05, .006, vat=.002)
    k.them([(.03, 2.13, .274), (-.09, 1.98, .274), (-.01, 1.98, .274), (-.04, 1.87, .274), (.09, 2.03, .274), (.01, 2.03, .274)], [[0, 1, 2, 5], [5, 2, 3, 4]], "#2a2a28")
k.xong(dam=.2, tia=16)

k = Khoi("kl-leu")  # lều bạt của đội khai quật
with k.chat("go-tron", co=.6):
    for x in (-2, 2):
        for z in (-1.5, 1.5):
            k.ong(GO, [(x, 0, z), (x, 2.52, z)], [.055, .045], 8)
        k.ong(GO, [(x * .8, 2.4, 0), (x * .8, 3.27, 0)], .04, 7)
    k.ong(GO, [(-2.05, 2.4, 0), (2.05, 2.4, 0)], .035, 7); k.ong(GO, [(-1.62, 3.25, 0), (1.62, 3.25, 0)], .035, 7)
with k.o("mau"), k.chat("vai", co=.9):
    nu, nv = 17, 13
    U, Vv = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(-1, 1, nv), indexing="ij")
    vung = 1 - np.abs(Vv)
    X = U * (2.4 - .8 * vung)
    Y = 2.4 + .9 * vung - .13 * np.sin(math.pi * vung) * (.55 + .45 * np.cos(U * math.pi)) - .07 * (1 - U ** 2) * (vung < .01)
    G = np.stack([X, Y, Vv * 1.9], -1).reshape(-1, 3)
    F = [[i * nv + j, i * nv + j + 1, i * nv + nv + j + 1, i * nv + nv + j] for i in range(nu - 1) for j in range(nv - 1)]
    ban = mau("#ffffff") * loang(G, .8, .1, .03)[:, None]
    uv = np.stack([X.ravel(), Vv.ravel() * 2.2], 1)
    k.them(G, F, ban, uv=uv); k.them(G - (0, .012, 0), [f[::-1] for f in F], ban * .75, uv=uv)
    vien = [i * nv for i in range(nu)] + [(nu - 1) * nv + j for j in range(1, nv)] + [i * nv + nv - 1 for i in range(nu - 2, -1, -1)] + [j for j in range(nv - 2, 0, -1)]
    n = len(vien)  # diềm rủ quanh mép
    D = np.r_[G[vien], G[vien] - (0, .2, 0) + np.c_[np.zeros(n), .05 * np.abs(np.sin(np.arange(n) * 1.57)), np.zeros(n)]]
    F = [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
    k.them(D, F, "#e2ddd2"); k.them(D, [f[::-1] for f in F], "#c9c3b6")
k.mau_san = {"mau": "#b3a37c"}
with k.chat("vai", co=.2):
    for x in (-2, 2):
        for z in (-1.5, 1.5):
            k.ong("#b8a77f", [(x, 2.42, z), (x * 1.17, .02, z * 1.24)], .009, 4)
with k.chat("go", co=1, huong="x"):
    for i in range(4):
        k.hop(("#94734f", "#8a6a48")[i % 2], 0, .82, -.41 + i * .275, 2.4, .035, .265, vat=.005)
with k.chat("go-tron", co=.6):
    for x in (-.95, .95):  # chân mễ
        k.hop(GO2, x, .77, 0, .08, .07, 1.0, vat=.008)
        for s in (1, -1):
            k.ong(GO2, [(x, .76, s * .3), (x, 0, s * .48)], .032, 6)
        k.hop(GO2, x, .35, 0, .05, .05, .76, vat=.006)
with k.chat("dat-nung", co=.4):
    with k.tai(-.55, .765, -.2, s=.55, ry=.5):
        so_thu_du(k, 420, .035, 5)
    xuong_dai(k, (.3, .88, -.2), (.85, .88, .15), .035)
with k.chat("vai", co=.4):
    k.hop("#6d6a4c", .15, .87, .3, .34, .06, .24, ry=.3, vat=.01)
with k.chat("go-tron", co=.3):
    k.ong("#a37c4d", [(.62, .85, .38), (.8, .85, .3)], .012, 6)
k.xong(dam=.3, tia=16)

k = Khoi("kl-o-dat")  # một ô đất của hố khai quật, 1 x 1 m, mặt ở y = 0
r_ = np.random.default_rng(8)
with k.chat("dat", co=.4):
    m = 9
    V = [((i / (m - 1) - .5) * .96, 0 if 0 < i < m - 1 and 0 < j < m - 1 and (i + j) % 3 else -.012, (j / (m - 1) - .5) * .96) for i in range(m) for j in range(m)]
    V = np.array(V) + (0, 1, 0) * r_.uniform(-.018, .004, (m * m, 1))
    k.them(V, [[i * m + j, i * m + j + 1, i * m + m + j + 1, i * m + m + j] for i in range(m - 1) for j in range(m - 1)], mau(DAT) * (loang(V, .3, .16, .08))[:, None], uv=V[:, [0, 2]])
    vien = [i * m for i in range(m)] + [(m - 1) * m + j for j in range(1, m)] + [i * m + m - 1 for i in range(m - 2, -1, -1)] + list(range(m - 2, 0, -1))
    n = len(vien)
    W = np.r_[V[vien], V[vien] * (1, 0, 1) - (0, .4, 0)]
    F = [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
    k.them(W, F, tron("#8a6540", "#6b4c30", np.repeat([0, 1], n)))
with k.chat("da", co=.4), k.chi("gan"):
    for i in range(6):
        s = r_.uniform(.018, .04)
        k.cau(("#8c7f6b", "#75695a")[i % 2], *(r_.uniform(-.4, .4), .0, r_.uniform(-.4, .4)), s, s * .5, s * .8, 1)
k.xong(dam=0, tia=16, dat=False)
k = Khoi("kl-manh-so")  # mảnh hoá thạch: sọ
with k.chat("dat-nung", co=.5):
    with k.tai(0, -.03, -.31, s=.8):
        so_thu_du(k, 1100, .022, 7)
gian(k, 1.65, .88, (0, .5))
k.xong(dam=0, tia=16, dat=False)
k = Khoi("kl-manh-xuong")
with k.chat("dat-nung", co=.5):
    k.ong(XUONG, [(0, .1, -.34), (0, .1, -.27), (0, .115, -.12), (0, .12, .05), (0, .11, .26), (0, .1, .34)], [.075, .085, .055, .05, .075, .08], 10)
    for s in (1, -1):
        for x in (1, -1):
            k.cau(XUONG, x * .07, .1, s * .345, .082, .078, .085, 2)
    k.ong(XUONG, [(.03, .13, -.24), (.13, .14, -.31)], [.05, .055], 7)
k.xong(dam=0, tia=16, dat=False)
k = Khoi("kl-manh-suon")
with k.chat("dat-nung", co=.5):
    for i in range(7):
        dot_song(k, (0, .1, -.38 + i * .127), (0, 0, 1), .055, .06, .1)
    for i in range(5):
        z = -.32 + i * .16
        for s in (1, -1):
            f = 1 - abs(i - 2) * .1
            P = noi_suy([(s * .05, .13, z), (s * .22 * f, .21, z + .01), (s * .37 * f, .15, z + .03), (s * .42 * f, .03, z + .07)], 2)
            k.ong(XUONG, P, np.linspace(.024, .012, len(P)), 6, det=.65)
k.xong(dam=0, tia=16, dat=False)
k = Khoi("kl-manh-oc")  # cúc đá: ống xoắn có gờ
with k.chat("dat-nung", co=.4):
    # ba vòng xoắn áp sát nhau, rãnh nối sâu và sẫm; gờ toả ngang mỗi vòng, rốn lõm giữa
    n, m = 176, 11
    V, C = [], []
    for a in np.linspace(0, 6 * math.pi, n):
        R = .36 * math.exp(-.115 * a)
        r = R * .315
        gan_ = (.5 + .5 * math.cos(a * 17)) ** .7
        for j in range(m):
            b = j * TAU / m
            lung = .35 + .65 * max(0, math.cos(b * .5 if b < math.pi else (TAU - b) * .5))  # gờ rõ ở lưng, mờ dần vào rốn
            q = r * (1 + .15 * (gan_ - .5) * lung)
            V.append((math.cos(a) * (R + math.cos(b) * q), .11 + math.sin(b) * q * .86, math.sin(a) * (R + math.cos(b) * q)))
            ranh = max(0, abs(math.cos(b)) - .55) / .45  # chỗ hai vòng giáp nhau
            C.append(tron("#5c432c", "#c2a478", .15 + .85 * gan_) * (1 - .72 * ranh) * (.92 + .1 * math.sin(a * 2.3)))
    F = [[i * m + j, i * m + (j + 1) % m, i * m + m + (j + 1) % m, i * m + m + j] for i in range(n - 1) for j in range(m)]
    k.them(V, F, np.array(C)).them(V[:m], [list(range(m))[::-1]], "#4a3726")
gian(k, 1.08, 1.14)
k.xong(dam=.6, ao=.12, tia=16, dat=False, goc_nhon=70, xa=520)
k = Khoi("kl-khuc-go")  # khúc gỗ chắn đường, nằm ngang
r_ = np.random.default_rng(3)
m, X = 22, np.linspace(-1.27, 1.27, 13)
gan = r_.uniform(-.022, .022, m)
with k.chat("vo-cay", co=.8, huong="x"):
    V = np.array([(x, .375 + math.sin(q) * r, math.cos(q) * r + .03 * math.sin(x * 2)) for x in X for j, q in enumerate(np.arange(m) * TAU / m) for r in [.355 + .02 * math.sin(x * 3) + gan[j] + r_.uniform(-.008, .008) + .035 * math.exp(-((x - .45) / .2) ** 2) * (math.sin(q) > .3)]])
    k.them(V, [[i * m + j, i * m + m + j, i * m + m + (j + 1) % m, i * m + (j + 1) % m] for i in range(12) for j in range(m)], mau("#75593f") * loang(V, .5, .2, .08)[:, None], uv=np.array([(j * .102, x) for x in X for j in range(m)]), vong=m * .102)
    k.ong("#6b5038", [(.42, .6, .08), (.52, .88, .2), (.58, 1.02, .27)], [.13, .085, .075], 9)
with k.chat("go-tron", co=.5):  # mặt cưa có vòng năm
    for s, d in ((-1, 0), (1, 12 * m)):
        vg = [V[d:d + m] * (1, 0, 0) + ((V[d:d + m] - (0, .375, 0)) * (0, t, t)) + (0, .375, 0) for t in np.linspace(1, .1, 9)]
        c = np.concatenate([np.tile(mau("#5a422d" if i == 0 else "#b3926a" if i % 2 else "#94724d"), (m, 1)) for i in range(9)])
        F = [[i * m + j, i * m + (j + 1) % m, i * m + m + (j + 1) % m, i * m + m + j] for i in range(8) for j in range(m)] + [[8 * m + j for j in range(m)][::-1]]
        k.them(np.concatenate(vg), F if s < 0 else [f[::-1] for f in F], c)
    k.cau("#b3926a", .582, 1.02, .272, .07, .02, .07, 1, xoay_=(.5, 0, -.35))
with k.chat("co", co=.4):  # mảng rêu ôm lưng gỗ
    k.nan([((-.5, .7, .02), (.42, .055, .22), 0, "#5f7a3a"), ((-.2, .68, -.12), (.25, .05, .16), 0, "#6b8340"), ((-.8, .68, .1), (.2, .05, .14), 0, "#55703a")], .035, 3, .3)
k.xong(dam=.3, tia=16)
k = Khoi("kl-tang-da")
with k.chat("da", co=1.1):
    r_ = np.random.default_rng(14)

    def nut_(V):  # gọt thành các mặt phẳng nghiêng cho ra đá vỡ
        for _ in range(17):
            n = r_.normal(0, 1, 3)
            n /= np.linalg.norm(n)
            d = (V - (0, .45, 0)) @ n
            V = V - np.outer(np.maximum(d - np.quantile(d, .93), 0) * .85, n)
        return V
    hoa(k, [bau((0, .4, 0), (.92, .66, .76)), bau((.55, .3, .3), (.55, .46, .5)), bau((-.42, .65, -.1), (.5, .5, .46))], .06, 900, [(0, -1), (0, 1)], muot=1, sau=nut_,
        to=lambda V: tron("#8b8375", "#66763f", muot_(.85, 1.05, V[:, 1] + .12 * np.sin(V[:, 0] * 9) * np.cos(V[:, 2] * 8)) * .8) * loang(V, .5, .2, .05)[:, None])
k.xong(dam=.3, tia=16, goc_nhon=28)
k = Khoi("kl-thit")  # đùi thịt có xương
with k.chat("men"):
    def to_thit(V):
        z = V[:, 2]
        mo_ = muot_(.35, .9, np.sin(V[:, 1] * 26 + np.sin(V[:, 0] * 14) * 1.6 + z * 7)) * .55
        C = mau("#7e2f27") * (1 - mo_[:, None]) + mau("#c98f7c") * mo_[:, None]
        g = muot_(.3, .42, z)[:, None]
        return (C * (1 - g) + mau("#d3b39a") * g) * loang(V, .15, .18)[:, None]
    hoa(k, [loft([(.74, -.46, .1, .1, .1), (.75, -.34, .27, .24, .25), (.75, -.1, .36, .31, .32), (.75, .16, .29, .26, .27), (.75, .36, .17, .16, .16), (.75, .46, .1, .1, .1)], 18)], .035, 900, [(.75, -.46), (.75, .46)], to=to_thit, muot=2, tao=[((.2, .9, .05), (.05, .2, .3), -.03), ((.3, .65, -.1), (.1, .05, .3), -.025)])
with k.chat("dat-nung", co=.4):
    k.ong("#d9ccb0", [(0, .75, .3), (0, .75, .62), (0, .75, .84), (0, .75, .9)], [.06, .05, .065, .07], 9)
    for s in (1, -1):
        k.cau("#d9ccb0", s * .075, .75, .92, .085, .08, .08, 2)
k.xong(dam=0, tia=16, dat=False)
k = Khoi("kl-tia-chop")  # vệt tăng tốc
with k.o("den"):
    V = [(-.1, 1.5, 0), (.5, 1.5, 0), (.15, .95, 0), (.45, .95, 0), (-.3, .05, 0), (0, .7, 0), (-.35, .7, 0)]
    for f in ([0, 5, 1], [1, 5, 2], [6, 5, 0], [5, 3, 2], [5, 4, 3]):
        k.them(V, [f], "#ffd23f"); k.them(V, [f[::-1]], "#ffd23f")
k.xong(dam=0, tia=1, dat=False)
xuat("khung-long", 12)
