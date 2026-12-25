"""Bộ mảnh ghép cho Bãi Đất Trống: vách, cửa, sàn, cầu thang, mái, cột, khối, nệm nhún, giàn pháo bông.

Mảnh nào cũng theo lưới 1,5 m, vách rộng 3 m cao 3 m, chân ở y = 0 để chồng tầng khớp nhau.
Chạy: python3 xay.py  rồi  python3 dong_goi.py
"""
from nhe import *
import kien_truc as kt

don_canh()
mac_dinh(nau="go", be="go", trang="voi", xam="be-tong", do="gach")
GO, GO2, GO3, XM, DA = "#6d4a30", "#8a6442", "#a5825a", "#a39c8e", "#8f8b82"
D = .18


def chan_tuong(k, a, b):
    """Len chân tường trát xi măng, hai mặt, gờ trên vát."""
    with k.chat("vua-min"):
        k.hop(XM, (a + b) / 2, .085, 0, b - a, .17, D + .03, vat=.006, chia=.75)


def dam_go(k, y=2.93, h=.14, w=3.0):
    """Đà gỗ gác đầu tường, có nẹp chỉ ở mép dưới."""
    with k.chat("go-tron"):
        k.hop(GO, 0, y, 0, w, h, D + .05, vat=.008)
        with k.chi("gan"):
            k.hop(tron(GO, "#000000", .2), 0, y - h / 2 - .012, 0, w, .024, D + .026, vat=.004)


def dinh(k, diem, r=.009, c="#4a4038"):
    """Đầu đinh, đầu bu lông; diem: [(x, y, z, trục)], trục 0, 1, 2 kèm dấu ở số thứ năm."""
    with k.chat("kim-loai"), k.chi("gan"):
        for x, y, z, t in diem:
            k.cau(c, x, y, z, *[r * (.45 if i == t else 1) for i in range(3)], muc=1)


def doc_ngoi(k, A, B, C, D, cot=.2, hang=9, c="#ffffff", day=.05, song=.038, bac=.022):
    """Một dốc mái lợp ngói máng từng viên. A, B: mép dưới từ trái qua phải khi nhìn từ ngoài; C, D: trên nóc."""
    A, B, C, D = (np.asarray(p, float) for p in (A, B, C, D))
    n = np.cross(B - A, (D + C - A - B)); n /= np.linalg.norm(n)
    so = max(3, round(np.linalg.norm(B - A) / cot))
    us = np.concatenate([[(i + f) / so for f in (0, .28, .72)] for i in range(so)] + [[1.0]])
    go = np.concatenate([[0, 1, 1]] * so + [[0]])  # mỗi viên ba mặt cong
    P = lambda u, t: (A + np.outer(u, B - A)) * (1 - t) + (D + np.outer(u, C - D)) * t
    V, M = [], []
    for i in range(hang + 1):
        for b in ((0, 1) if 0 < i < hang else (1,) if i == 0 else (0,)):
            lech = rng_uv.uniform(-.006, .006, so)  # viên không nằm thẳng tắp
            V.append(P(us, max(0, i / hang - .012 * b)) + np.outer(go * (song + bac * b + np.append(np.repeat(lech, 3), 0) * b), n))
            sac = np.append(np.repeat(rng_uv.uniform(.74, 1.1, so), 3), 1)
            reu = .3 * (1 - go) * rng_uv.random(len(us))
            M.append(np.outer((.66 + .34 * go) * sac * (1 if b else .72), mau(c)) * (1 - reu[:, None]) + np.outer(reu, mau("#4d4a34")) * .7)
    m, L = len(V), len(us)
    # hàng chẵn là mặt ngói; đầu mỗi viên chỉ bịt một miếng hình thang, phần thấp hơn đã bị viên dưới che
    F = [[a * L + j, a * L + j + 1, (a + 1) * L + j + 1, (a + 1) * L + j] for a in range(0, m - 1, 2) for j in range(L - 1)]
    dau = [a * L + j + q for a in range(2, m, 2) for j in range(0, L - 1, 3) for q in range(4)]
    F += [[m * L + i, m * L + i + 3, m * L + i + 2, m * L + i + 1] for i in range(0, len(dau), 4)]
    mep, V, M = V[0], np.concatenate(V), np.concatenate(M)
    V, M = np.concatenate([V, V[dau]]), np.concatenate([M, M[dau] * .62])
    up = n * song * .6
    k.them(V, F, M, nhe=([A + up, B + up, C + up, D + up], [[0, 1, 2, 3]], [1, L - 2, (m - 1) * L + L - 2, (m - 1) * L + 1]))
    d = n * day
    k.them(np.concatenate([mep, P(us[::3], 0) - d]), [[L + j, L + j + 1, 3 * j + 3, 3 * j] for j in range(so)] + [[3 * j, 3 * j + 3, 3 * j + 2, 3 * j + 1] for j in range(so)], mau(c) * .45)
    k.them([A - d, B - d, C - d, D - d], [[3, 2, 1, 0]], np.full(3, .3))


k = Khoi("x-tuong")
kt.tuong(k, (-1.5, 0), (1.5, 0), 3, D, o="tuong", oc=.5, noi=False)
chan_tuong(k, -1.5, 1.5); dam_go(k)
k.xong(dam=.12, tia=16, dat=False)

k = Khoi("x-tuong-cua")
kt.tuong(k, (-1.5, 0), (1.5, 0), 3, D, lo=[(.85, 2.15, 0, 2.36)], o="tuong", oc=.5, noi=False)
chan_tuong(k, -1.5, -.65); chan_tuong(k, .65, 1.5); dam_go(k)
with k.chat("go-tron"):  # khuôn cửa: đố, gờ chặn cánh, nẹp chỉ ngoài ôm mép vữa
    for s in (-1, 1):
        k.hop(GO, s * .625, 1.18, 0, .05, 2.36, D + .02, vat=.005)
        k.hop(GO, s * .592, 1.165, -.02, .018, 2.33, .05, vat=.003)
        for z in (-1, 1):
            k.hop(GO2, s * .685, 1.2, z * (D / 2 + .012), .085, 2.4, .024, vat=.006)
    k.hop(GO, 0, 2.335, 0, 1.3, .05, D + .02, vat=.005)
    for z in (-1, 1):
        k.hop(GO2, 0, 2.415, z * (D / 2 + .014), 1.5, .1, .028, vat=.006)
with k.chat("da"):
    k.hop(DA, 0, .012, 0, 1.22, .024, D + .04, vat=.006)
with k.chat("kim-loai"), k.chi("gan"):  # bản lề còn lại trên khuôn
    for y in (.35, 1.2, 2.05):
        k.hop("#5d5a55", -.598, y, .035, .006, .1, .05).tru("#5d5a55", -.592, y, .062, .008, .008, .11, 8)
k.xong(dam=.12, tia=16, dat=False)

k = Khoi("x-tuong-so")
kt.tuong(k, (-1.5, 0), (1.5, 0), 3, D, lo=[(.8, 2.2, 1.0, 2.3)], o="tuong", oc=.5, noi=False)
chan_tuong(k, -1.5, 1.5); dam_go(k)
kt.cua_so(k, 0, 1.65, 0, 1.4, 1.3, c="#55685c", chat="go-tron", song=False, nguong=False, sang=1, hang=3, sau=0)
with k.o("den"), k.chat("kinh"):  # mặt trong nhà cũng thấy kính
    tam(k, "#8fa3a4", 0, 1.65, -.012, 1.34, 1.24, ry=math.pi)
with k.chat("go-tron"):
    for z in (-1, 1):
        for s in (-1, 1):
            k.hop(GO2, s * .735, 1.65, z * (D / 2 + .01), .08, 1.32, .02, vat=.005)
        k.hop(GO2, 0, 2.35, z * (D / 2 + .012), 1.6, .09, .024, vat=.005)
    for x in (-.35, .35):
        k.hop("#55685c", x, 1.65, -.03, .028, 1.24, .03, vat=.004)
    for y in (1.43, 1.87):
        k.hop("#55685c", 0, y, -.03, 1.34, .028, .028, vat=.004)
    k.hop("#55685c", 0, 1.65, -.03, .09, 1.24, .036, vat=.004)
with k.chat("vua-min"):  # bệ cửa dốc nước
    k.hop(XM, 0, .985, 0, 1.56, .05, D + .06, vat=.008)
k.xong(dam=.12, tia=16, dat=False)

k = Khoi("x-san")  # ván sàn lát so le trên đà gỗ, nhìn từ tầng dưới thấy đà
k.mau_san = {"mau": "#8a6243"}
with k.o("mau"), k.chat("go-tron"):
    for i in range(12):
        x = -1.5 + .125 + i * .25
        cat = (-.62, .35, -.1, .8)[i % 4]
        for z0, z1 in ((-1.5, cat), (cat, 1.5)):
            g = float(rng_uv.uniform(.6, 1.0))
            k.hop(np.array([g, g * .97, g * .93]), x, .158 - rng_uv.uniform(0, .004), (z0 + z1) / 2, .24, .04, z1 - z0 - .004, vat=.004)
    for z in (-1.46, -.75, 0, .75, 1.46):
        k.hop(np.full(3, .5), 0, .069, z, 2.99 if abs(z) > 1 else 2.84, .138, .075, vat=.006)
    for s in (-1, 1):
        k.hop(np.full(3, .5), s * 1.4625, .069, 0, .07, .137, 2.84, vat=.006)
k.xong(dam=.12, tia=16, dat=False)

k = Khoi("x-thang")  # đi lên về phía +z, độ cong khớp với sàn dốc trong game
k.mau_san = {"mau": "#5d4330"}
cao = lambda t: 3 * np.maximum(t, 0) ** 1.35
with k.chat("go-tron"):
    for i in range(12):
        z0, y = i / 12, float(cao((i + 1) / 12))
        k.hop(GO3, 0, y - .021, -1.5 + (z0 + 1 / 24) * 3 - .012, 1.36, .042, .285, vat=.007, lech=.08)
        yt = float(cao(i / 12))
        if y - yt > .15:  # ván dựng bậc
            k.hop(GO2, 0, (y + yt) / 2 - .02, -1.5 + (z0 + 1 / 12) * 3 - .165 - .09, 1.34, y - yt - .04, .018, lech=.08)
    t = np.linspace(0, 1, 15)
    for s in (-1, 1):  # cốn thang: tấm ván dày uốn theo bậc
        y1, y0 = cao(t) + .07, np.maximum(cao(t) - .24, -.02)
        z = -1.5 + t * 3
        V = np.concatenate([np.c_[np.full(15, s * .72 + dx), y, z] for dx, y in ((-.028, y0), (.028, y0), (.028, y1), (-.028, y1))])
        F = [[a * 15 + i, ((a + 1) % 4) * 15 + i, ((a + 1) % 4) * 15 + i + 1, a * 15 + i + 1] for a in range(4) for i in range(14)]
        F += [[45, 30, 15, 0], [29, 44, 59, 14]]
        V2 = V[np.concatenate(F)]  # tách đỉnh cho cạnh sắc
        k.them(V2, [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(len(F))], GO)
        with k.o("mau"):  # tay vịn bầu dẹt
            k.ong("#ffffff", [(s * .72, float(cao(u)) + .87, -1.5 + u * 3) for u in np.linspace(0, 1, 13)], .034, 10)
        for u in np.linspace(.04, .96, 12):
            tru_lon = u < .05 or u > .95
            h = .84 if not tru_lon else .92
            k.hop(GO if tru_lon else GO2, s * .72, float(cao(u)) + h / 2 + (.02 if not tru_lon else 0), -1.5 + u * 3, *((.075, h, .075) if tru_lon else (.03, h, .03)), vat=.004)
k.xong(dam=.15, tia=16, dat=False)

k = Khoi("x-mai")  # nửa mái ngói: thấp ở -z, cao ở +z
k.mau_san = {"mau": "#a9563b"}
with k.o("mau"), k.chat("dat-nung"):
    doc_ngoi(k, (1.6, .1, -1.62), (-1.6, .1, -1.62), (-1.6, 1.68, 1.6), (1.6, 1.68, 1.6), cot=.2, hang=12)
goc_mai = math.atan2(1.58, 3.22)
with k.chat("go-tron"):  # rui, mè đỡ ngói, diềm hai bên
    for x in (-1.2, -.4, .4, 1.2):
        k.hop(GO, x, .81, -.01, .06, .08, 3.5, rx=-goc_mai, vat=.004)
    for t in (.03, .25, .5, .75, .97):
        k.hop(GO2, 0, .055 + 1.58 * t, -1.62 + 3.22 * t, 3.16, .025, .045, rx=-goc_mai)
    for s in (-1, 1):
        k.hop(GO, s * 1.585, .85, -.01, .028, .13, 3.56, rx=-goc_mai, vat=.005)
k.xong(dam=.2, tia=16, dat=False)

k = Khoi("x-chop")  # mái chóp vuông 3 x 3
k.mau_san = {"mau": "#a9563b"}
R = 1.72
with k.o("mau"), k.chat("dat-nung"):
    for a in range(4):
        with k.tai(ry=a * math.pi / 2):
            doc_ngoi(k, (-R, .06, R), (R, .06, R), (.03, 1.98, .03), (-.03, 1.98, .03), cot=.25, hang=9)
            k.ong("#cfc6ba", [(R * (1 - t) + .03 * t, .11 + 1.92 * t, R * (1 - t) + .03 * t) for t in np.linspace(0, 1, 6)], .055, 8)
    k.tien("#d8cfc2", [(1.9, .13), (1.98, .14), (2.02, .08), (2.06, .06), (2.1, .1), (2.17, .125), (2.24, .1), (2.29, .045), (2.33, .012)], 14)
with k.chat("go-tron"):
    for a in range(4):
        with k.tai(ry=a * math.pi / 2):
            k.hop(GO, 0, .03, 1.5, 3.1, .1, .1, vat=.006)
            k.ong(GO, [(1.55, .13, 1.55), (.05, 1.8, .05)], .045, 6)
k.xong(dam=.2, tia=16, dat=False)

k = Khoi("x-cot")  # cột gỗ lim kê đá tảng
k.mau_san = {"mau": "#7a4a32"}
with k.o("mau"), k.chat("go-tron"):
    k.tien("#ffffff", [(.2, .148), (.24, .152), (.9, .168), (1.6, .166), (2.3, .154), (2.76, .142)], 14)
with k.chat("da"):
    k.hop("#8d897f", 0, .05, 0, .59, .1, .59, vat=.012)
    k.tien("#9a958a", [(.1, .24), (.125, .252), (.16, .235), (.19, .2), (.21, .185)], 14)
with k.chat("go-tron"):
    k.hop(GO, 0, 2.79, 0, .36, .09, .36, vat=.012).hop(GO2, 0, 2.87, 0, .46, .07, .46, vat=.01).hop(GO, 0, 2.953, 0, .58, .094, .58, vat=.01)
    with k.chi("gan"):  # đai gỗ dưới đấu
        k.tien(GO2, [(2.68, .15), (2.69, .16), (2.715, .16), (2.725, .15)], 14)
k.xong(dam=.12, tia=16, dat=False)

k = Khoi("x-lan-can")
k.mau_san = {"mau": "#6d452e"}
with k.o("mau"), k.chat("go-tron"):  # tay vịn có gờ
    k.hop("#ffffff", 0, .975, 0, 2.86, .045, .11, vat=.014).hop("#dcd6cc", 0, .935, 0, 2.84, .04, .06, vat=.004)
with k.chat("go-tron"):
    k.hop(GO, 0, .13, 0, 2.84, .06, .075, vat=.006)
    for i in range(11):
        k.tien(GO3, [(.15, .02), (.24, .021), (.265, .031), (.29, .019), (.42, .032), (.55, .027), (.76, .017), (.79, .028), (.82, .02), (.92, .02)], 7, tam=(-1.25 + i * .25, 0), lech=.07)
    for s in (-1, 1):
        k.hop(GO, s * 1.44, .49, 0, .11, .98, .11, vat=.008).hop(GO2, s * 1.44, 1.0, 0, .12, .035, .135, vat=.008)
        k.hop(GO, s * 1.44, 1.026, 0, .09, .025, .09, vat=.01)
k.xong(dam=.12, tia=16, dat=False)

k = Khoi("x-khoi")  # thùng gỗ đóng ván
k.mau_san = {"mau": "#7d5a3c"}
with k.o("mau"), k.chat("go"):
    for a in range(4):
        with k.tai(0, .5, 0, ry=a * math.pi / 2):
            for i in range(5):
                g = float(rng_uv.uniform(.72, 1))
                k.hop(np.array([g, g * .97, g * .92]), 0, -.372 + i * .186, .462, .9, .18, .022, vat=.004)
    for y in (.962, .038):
        for i in range(5):
            g = float(rng_uv.uniform(.72, 1))
            k.hop(np.array([g, g * .97, g * .92]), -.372 + i * .186, y, 0, .18, .022, .9, vat=.004)
with k.chat("go-tron"):
    for s in (-1, 1):
        for t in (-1, 1):
            k.hop(GO2, s * .462, .5, t * .462, .096, .83, .096, vat=.007, lech=.08)
            k.hop(GO3, 0, .5 + s * .462, t * .462, 1.02, .096, .096, vat=.007, lech=.08)
            k.hop(GO2, s * .462, .5 + t * .462, 0, .096, .096, .83, vat=.007, lech=.08)
    for a in range(4):  # nẹp chéo mỗi mặt
        with k.tai(0, .5, 0, ry=a * math.pi / 2):
            k.hop(GO3, 0, 0, .484, 1.1, .09, .022, rz=(math.pi / 4) * (-1) ** a, vat=.004, lech=.06)
dinh(k, [(x, y, z * .511, 2) for x in (-.46, .46) for y in (.02, .06, .94, .98) for z in (-1, 1)] + [(x * .511, y, z, 0) for z in (-.46, .46) for y in (.06, .94) for x in (-1, 1)])
k.xong(dam=.12, tia=16, dat=False)

k = Khoi("x-nem")  # bạt nhún khung thép
k.mau_san = {"mau": "#2f5f8f"}
THEP = "#a4a9ab"
with k.chat("kim-loai"):
    k.vanh(THEP, 0, .43, 0, 1.17, .03, canh=32, ngang=8)
    for i in range(6):
        a = i * TAU / 6
        c, s = math.cos(a), math.sin(a)
        with k.tai(ry=a):  # chân chữ U: hai ống đứng, một thanh tì đất
            k.ong(THEP, [(-.24, .41, 1.145), (-.24, .06, 1.17), (-.2, .022, 1.175), (.2, .022, 1.175), (.24, .06, 1.17), (.24, .41, 1.145)], .02, 7)
with k.o("mau"), k.chat("vai"):  # đệm che lò xo, may từng múi, phồng nhẹ
    n = 48
    V, C = [], []
    for r, y in ((1.215, .425), (1.225, .455), (1.16, .492), (1.05, .497), (.95, .478), (.935, .458)):
        for j in range(n):
            a = j * TAU / n
            q = 0 if j % 8 == 0 else 1
            V.append((r * math.sin(a), y - .010 * (1 - q) - .004 * math.cos(a * 11), r * math.cos(a))); C.append(np.full(3, .62 if q == 0 else .97))
    k.them(V, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(5) for j in range(n)], np.array(C))
with k.chat("cao-su"):
    k.tien("#1d1f22", [(.418, .0), (.417, .5), (.423, .93)], 32, dau=False)  # mặt dưới phải nằm dưới mặt trên
    k.tien("#24272a", [(.436, .955), (.425, .5), (.424, .002)], 32, dau=False)
with k.chat("son"), k.chi("gan"):  # vòng đích in trên bạt
    k.tien("#c9c6b8", [(.4285, .33), (.4285, .30)], 32, dau=False)
    for a in (0, math.pi / 2):
        with k.tai(ry=a):
            k.hop("#c9c6b8", 0, .427, 0, .3, .006, .025)
k.xong(dam=.2, tia=16, dat=False)

k = Khoi("x-phao")  # giàn pháo bông: ống phóng giấy ép cắm trong khay gỗ, dây ngòi nối tiếp
k.mau_san = {"mau": "#8f2f28"}
with k.chat("go"):
    for z in (-.325, .325):
        k.hop(GO2, 0, .18, z, 1.5, .28, .04, vat=.005, lech=.06)
    for x in (-.73, .73):
        k.hop(GO, x, .18, 0, .04, .28, .61, vat=.005)
    k.hop(GO3, 0, .3, 0, 1.42, .03, .61)
    for x in (-.5, .5):
        k.hop(GO, x, .02, 0, .09, .04, .7, vat=.005)
for i in range(5):
    x = -.56 + i * .28
    c = ("#9c3a30", "#b8944a", "#3c6478", "#4f6e48", "#6d4a70")[i]
    with k.chat("dat-nung"):  # giấy ép cuộn, mép ống lộ màu giấy
        k.tien([mau(c)] * 3 + [mau("#b59a74")] * 3 + [mau("#2a221c")], [(.3, .105), (.7, .105), (1.105, .105), (1.107, .104), (1.112, .1), (1.112, .084), (.98, .08)], 12, dau=False, tam=(x, 0))
        k.tien("#17130f", [(.985, .082), (.985, .001)], 12, dau=False, tam=(x, 0))
    with k.chat("son"), k.chi("gan"):
        k.tien("#d9d0b8", [(.66, .1068), (.86, .1068)], 12, dau=False, tam=(x, 0))
        k.tien(c, [(.72, .1076), (.735, .1076)], 12, dau=False, tam=(x, 0)).tien(c, [(.79, .1076), (.82, .1076)], 12, dau=False, tam=(x, 0))
with k.chat("vai"), k.chi("gan"):
    k.ong("#6f7a5a", [(-.68 + j * .035, .36 + .035 * math.sin(j * 1.57) , .13 + .012 * math.sin(j * 2.3)) for j in range(40)], .006, 5)
with k.chat("go-tron"):
    k.hop(GO2, 0, .52, .125, 1.46, .05, .03, vat=.004).hop(GO2, 0, .52, -.125, 1.46, .05, .03, vat=.004)
    for x in (-.71, .71):
        k.hop(GO, x, .42, 0, .04, .26, .28, vat=.005)
with k.o("mau"), k.chat("son"):
    k.hop("#ffffff", 0, .18, .35, 1.3, .2, .012, vat=.004)
dinh(k, [(x, y, .347, 2) for x in (-.7, .7) for y in (.09, .27)])
k.xong(dam=.15, tia=16, dat=False)

k = Khoi("x-bang")  # bảng tên khu đất, mái ngói con che mưa
k.mau_san = {"mau": "#3f5a48"}
with k.chat("go-tron"):
    for s in (-1, 1):
        k.hop(GO, s * 1.1, 1.13, 0, .11, 2.26, .11, vat=.008)
        k.hop(GO, s * 1.1, 2.2, 0, .09, .09, 2.3, vat=.006)
        for z in (-1, 1):
            k.ong(GO, [(s * 1.1, 1.75, z * .04), (s * 1.1, 2.17, z * .62)], .035, 6)
    for z in (-1.1, 0, 1.1):
        k.hop(GO2, 0, 2.27, z, 2.4, .07, .07, vat=.005)
    for y in (1.13, 2.13):  # khung bảng
        k.hop(GO2, 0, y, .02, 2.1, .07, .1, vat=.006)
    for s in (-1, 1):
        k.hop(GO2, s * 1.015, 1.63, .02, .07, 1.0, .1, vat=.006)
with k.o("mau"), k.chat("go"):
    for i in range(5):
        k.hop(np.full(3, float(rng_uv.uniform(.85, 1))), 0, 1.255 + i * .188, .02, 1.98, .186, .05, vat=.003)
with k.chat("son"):
    for i, w in enumerate((1.5, 1.1, 1.3)):
        k.hop("#d8d0ba", 0, 1.9 - i * .25, .048, w, (.1, .055, .055)[i], .008, vat=.002)
with k.chat("be-tong"):
    for s in (-1, 1):
        k.hop(XM, s * 1.1, .05, 0, .3, .1, .3, vat=.02)
with k.chat("dat-nung"):
    N, H0, H1, M = 1.33, 2.27, 2.6, .5
    for s in (0, 1):
        with k.tai(ry=s * math.pi):
            doc_ngoi(k, (-N, H0, N), (N, H0, N), (M, H1, 0), (-M, H1, 0), c="#96523c", cot=.19, hang=6, song=.03, day=.03)
            doc_ngoi(k, (N, H0, N), (N, H0, -N), (M, H1, 0), (M, H1, 0), c="#96523c", cot=.19, hang=6, song=.03, day=.03)
            for z in (-1, 1):
                k.ong("#7d4634", [(N, H0 + .03, z * N), (M, H1 + .02, 0)], .035, 7)
    k.ong("#7d4634", [(-M, H1 + .02, 0), (M, H1 + .02, 0)], .04, 8)
k.xong(dam=.2, tia=16)
xuat("xay", 1.4)
