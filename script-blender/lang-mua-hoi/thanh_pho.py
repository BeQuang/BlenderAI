"""Phố Thị và Phố Cổ: nhà ống, cao ốc, chợ lớn, nhà thờ, công trình, đồ ngoài đường. Xuất thanh-pho.glb."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nhe import *

don_canh()
mac_dinh(mau_o={"mau": "#8d2f2a", "tuong": "#d9c49a"}, nau="go-tron", be="voi", trang="voi", xam="be-tong", do="dat-nung", vang="voi", xanh_la="son", xanh="son")
TR, XAM, DA = "#f7f2e6", "#8d949a", "#bdb5a6"


def lan_can(k, y, z, w, c="#4b5862"):
    hop_nhe(k, c, 0, y + .9, z, w, .07, .07)
    for i in range(int(w / .42) + 1):
        hop_nhe(k, c, -w / 2 + i * w / int(w / .42), y + .45, z, .04, .9, .04)


def bien_hieu(k, x, y, z, w, h, c, c2="#fff6dc", ry=0, chu=5):
    hop_nhe(k, c, x, y, z, w, h, .14, ry=ry, day=True)
    with k.tai(x, y, z, ry=ry), k.o("den"):
        n = max(2, int(w / h * 1.4))
        for i in range(n):
            tam(k, c2, -w * .42 + (i + .5) * w * .84 / n, 0, .08, w * .84 / n * .62, h * .5)


def dieu_hoa(k, x, y, z, ry=0):
    with k.tai(x, y, z, ry=ry):
        hop_nhe(k, "#dfe3e2", 0, 0, .18, .8, .55, .36, day=True)
        tam(k, "#7b868a", -.1, 0, .37, .42, .42)


# ===== NHÀ ỐNG THÀNH PHỐ: 5,6 m mặt tiền, sâu 9 m =====
for ten, tang, kieu in (("pho-a", 3, "bang"), ("pho-b", 4, "ngoi"), ("pho-c", 5, "bang"), ("pho-d", 2, "phap"), ("pho-e", 3, "ngoi")):
    k = Khoi(ten)
    W, D, T = 5.6, 9, 3.1
    H = T * tang
    with k.o("tuong"):
        hop_nhe(k, "#ffffff", 0, H / 2 + .1, 0, W, H + .2, D)
        for s in (1, -1):
            hop_nhe(k, "#ececec", s * (W / 2 - .16), H / 2, D / 2 + .06, .32, H, .2)
    # tầng trệt: cửa hàng
    hop_nhe(k, "#3d444c", 0, 1.35, D / 2 + .02, W - .8, 2.5, .08)
    if kieu == "phap":
        for x in (-1.6, 0, 1.6):
            hop_nhe(k, "#2f7f79", x, 1.25, D / 2 + .1, 1.1, 2.3, .06)
            hop_nhe(k, TR, x, 2.55, D / 2 + .12, 1.3, .2, .16)
    else:
        for i in range(3):
            o_kinh(k, -1.4 + i * 1.15, 1.35, D / 2 + .08, 1.0, 2.1, sang=.9)
        hop_nhe(k, "#7a4a2a", 2.0, 1.25, D / 2 + .1, .85, 2.3, .06)
    cm = ("#d9483b", "#2f8f86", "#e0a526", "#3f6d94", "#7a4fa0")[tang % 5]
    bien_hieu(k, 0, 2.92, D / 2 + .22, W - .3, .62, cm)
    V = [(sx * (W / 2 - .1), 2.55 - t * .5, D / 2 + .1 + t * 1.3) for t in (0, 1) for sx in (-1, 1)]
    for i in range(8):
        a, b = -W / 2 + .1 + i * (W - .2) / 8, -W / 2 + .1 + (i + 1) * (W - .2) / 8
        k.them([(a, 2.55, D / 2 + .1), (b, 2.55, D / 2 + .1), (b, 2.12, D / 2 + 1.35), (a, 2.12, D / 2 + 1.35)], [[3, 2, 1, 0]], (cm, "#f6f1e2")[i % 2])
    for t in range(1, tang):
        y = t * T + .1
        hop_nhe(k, TR, 0, y, D / 2 + .1, W + .06, .16, .36)
        if kieu == "phap":
            for x in (-1.6, 0, 1.6):
                hop_nhe(k, TR, x, y + 1.5, D / 2 + .03, 1.2, 2.1, .1)
                o_kinh(k, x, y + 1.45, D / 2 + .1, .8, 1.8)
                for s in (1, -1):
                    hop_nhe(k, "#2f7f79", x + s * .66, y + 1.45, D / 2 + .16, .42, 1.8, .05, ry=s * .35)
        elif (t + tang) % 2:
            hop_nhe(k, TR, 0, y + .04, D / 2 + .6, W - .2, .14, 1.1)
            lan_can(k, y + .1, D / 2 + 1.1, W - .3)
            o_kinh(k, -1.2, y + 1.3, D / 2 + .03, 1.7, 2.2)
            hop_nhe(k, "#8f4a22", 1.3, y + 1.25, D / 2 + .04, 1, 2.2, .06)
            for i in range(9):
                a = i * 2.4
                k.la("#3f8433", (1.9, y + .3, D / 2 + .9), (math.cos(a), 1, math.sin(a)), .55, .16, "#8fce52", .5, dot=2)
        else:
            for x in (-1.3, 1.3):
                hop_nhe(k, TR, x, y + 1.55, D / 2 + .03, 1.8, 1.65, .1)
                o_kinh(k, x, y + 1.55, D / 2 + .1, 1.5, 1.35)
            dieu_hoa(k, 0, y + .7, D / 2)
        for s in (1, -1):
            for z in (-2.6, .8):
                o_kinh(k, s * (W / 2 + .02), y + 1.6, z, .9, 1.1, s * math.pi / 2)
        for x in (-1.2, 1.2):
            o_kinh(k, x, y + 1.6, -D / 2 - .02, 1, 1.1, math.pi)
    if kieu == "ngoi":
        mai_doc(k, "#c2502f", 0, H + .2, 0, W, D, 1.9, ngang=True, nho=.3, song=9, hoi="tuong")
    else:
        for s in (1, -1):
            hop_nhe(k, TR, s * (W / 2 - .08), H + .5, 0, .16, .7, D)
        hop_nhe(k, TR, 0, H + .55, D / 2 - .08, W, .9, .16)
        hop_nhe(k, TR, 0, H + .5, -D / 2 + .08, W, .7, .16)
        hop_nhe(k, "#c98f6a", 0, H + .22, 0, W - .3, .06, D - .3)
        with k.o("tuong"):
            hop_nhe(k, "#ffffff", -.9, H + 1.3, -2.4, 3, 2.2, 3)
        k.ong("#c3ced5", [(.9, H + 1.1, -2.4), (2.4, H + 1.1, -2.4)], .5, 10)
        for i in range(5):
            a = i * 2.4
            k.la("#4f9a3c", (1.6, H + .3, 2.6), (math.cos(a), 1.3, math.sin(a)), .9, .22, "#9ed45f", .4, dot=2)
    if tang >= 4:  # biển dọc
        bien_hieu(k, W / 2 - .1, H * .62, D / 2 + .75, 2.6, .8, "#c92a2a", ry=math.pi / 2)
    nhe_xong(k)

# ===== CHUNG CƯ =====
k = Khoi("chung-cu")
W, D, H = 26, 11, 33
with k.o("tuong"):
    hop_nhe(k, "#ffffff", 0, H / 2, 0, W, H, D)
hop_nhe(k, "#d8c39a", 0, 1.6, 0, W + .8, 3.2, D + .8)
for t in range(1, 11):
    y = t * 3 + .2
    for m in (1, -1):
        hop_nhe(k, TR, 0, y, m * (D / 2 + .1), W + .1, .16, .3)
        for i in range(8):
            x = -W / 2 + (i + .5) * W / 8
            ry = 0 if m > 0 else math.pi
            if i % 2:
                hop_nhe(k, "#d9e1e0", x, y + .5, m * (D / 2 + .75), 2.7, 1, 1.3)
                o_kinh(k, x, y + 1.75, m * (D / 2 + .04), 2.4, 1.6, ry)
                if rng.random() < .5:
                    for q, c in enumerate(rng.choice(["#e8442e", "#f4f1ea", "#2f9ad6", "#ffcf3f", "#7a4fa0"], 3)):
                        tam(k, str(c), x - .8 + q * .8, y + 1.35, m * (D / 2 + 1.45), .55, .7, ry)
            else:
                o_kinh(k, x, y + 1.5, m * (D / 2 + .04), 1.7, 1.4, ry)
                if rng.random() < .6:
                    dieu_hoa(k, x + 1.3, y + .9, m * D / 2, ry)
    for s in (1, -1):
        for z in (-3, 0, 3):
            o_kinh(k, s * (W / 2 + .03), y + 1.5, z, 1.2, 1.4, s * math.pi / 2)
hop_nhe(k, XAM, 0, H + .4, 0, W, .8, D)
hop_nhe(k, "#c4beb0", -6, H + 2.2, 0, 5, 3, 5)
for x in (3, 6, 9):
    k.tru("#b7c4cb", x, H + 1.9, 0, 1.1, 1.1, 2.2, 14)
bien_hieu(k, 0, 3.7, D / 2 + .5, 9, 1, "#2f7f79")
nhe_xong(k)

# ===== CAO ỐC KÍNH =====
for ten, W, D, H, c, c2 in (("cao-oc-1", 18, 18, 58, "#7fa9bd", "#e9eef0"), ("cao-oc-2", 22, 15, 44, "#c9b28a", "#f7f2e6"), ("khach-san", 24, 13, 34, "#f0d9b0", "#fff6e0")):
    k = Khoi(ten)
    hop_nhe(k, c2, 0, 2.2, 0, W + 2, 4.4, D + 2)
    luoi_kinh(k, W + 2, D + 2, .3, 4, 7, 1, w=.86, h=.86, sang=.95)
    hop_nhe(k, c, 0, 4.4 + (H - 4.4) / 2, 0, W, H - 4.4, D)
    n = int((H - 5) / 3)
    if ten == "cao-oc-1":
        luoi_kinh(k, W, D, 5, H - 1, 8, n, w=.92, h=.82, sang=.42)
        for s in (1, -1):
            for q in (1, -1):
                hop_nhe(k, c2, s * W / 2, H / 2 + 2, q * D / 2, 1, H - 3, 1)
        hop_nhe(k, c2, 0, H + 1, 0, W + .6, 2, D + .6)
        hop_nhe(k, c, 0, H + 5, 0, W * .6, 6, D * .6)
        luoi_kinh(k, W * .6, D * .6, H + 2.4, H + 7.4, 4, 2, w=.9, h=.8)
        k.ong("#e8302a", [(0, H + 8, 0), (0, H + 18, 0)], [.22, .06], 6)
    else:
        luoi_kinh(k, W, D, 5, H - 1, 8, n, 5, w=.62, h=.6, sang=.5)
        for t in range(n + 1):
            hop_nhe(k, c2, 0, 5 + t * (H - 6) / n, 0, W + .7, .3, D + .7)
        hop_nhe(k, c2, 0, H + .6, 0, W + .8, 1.4, D + .8)
        if ten == "khach-san":
            bien_hieu(k, 0, H + 2.6, D / 2 - .5, 14, 2.4, "#8f2318", "#ffd98a")
            for i in range(6):
                hop_nhe(k, "#8f2318", -6 + i * 2.4, 4.9, D / 2 + 2, 1.9, .16, 1.8, rx=.2)
        else:
            hop_nhe(k, c, -4, H + 3, 0, 8, 4, 8)
            k.vanh("#e0ae2c", 5, H + 3.4, 0, 2.2, .3, rx=math.pi / 2, canh=20)
    nhe_xong(k, ao=2.4)

# ===== THÁP BÚP SEN: biểu tượng thành phố, có sân bay trực thăng =====
k = Khoi("thap-sen")
hop_nhe(k, "#e9eef0", 0, 1.6, 0, 26, 3.2, 26)
luoi_kinh(k, 26, 26, .3, 3, 9, 1, w=.88, h=.85, sang=.95)
H, tang = 92, 46
R = lambda t: 9.4 * (.80 + .42 * math.sin(min(1, t * 1.08) * 2.5 + .25)) * (1 - .52 * t ** 2.6)
canh = 24
for i in range(tang):
    t0, t1 = i / tang, (i + .74) / tang
    y0, y1 = 3.2 + t0 * H, 3.2 + t1 * H
    a = np.linspace(0, TAU, canh, endpoint=False)
    dem = 1 + .05 * np.cos(a * 6)
    for j in range(canh):
        q = (j + 1) % canh
        V = [(math.sin(a[p]) * R(t) * dem[p], y, math.cos(a[p]) * R(t) * dem[p]) for (p, t, y) in ((j, t0, y0), (q, t0, y0), (q, t1, y1), (j, t1, y1))]
        with k.o("den" if rng.random() < .4 else "goc"):
            k.them(V, [[0, 1, 2, 3]], ("#4f86a6", "#5d97b5", "#74aac3")[(j + i) % 3])
    k.tien("#eef3f4", [(y1, R(t1) * 1.012), (3.2 + (i + 1) / tang * H, R((i + 1) / tang) * 1.012)], canh, dau=False)
k.tien("#eef3f4", [(H + 3.2, R(1)), (H + 5, R(1) * .7), (H + 7, 1.2), (H + 17, .15)], 16)
y = 3.2 + H * .72  # đĩa đáp
k.tien("#dfe6e8", [(y - .9, 5), (y - .1, 8.2), (y + .3, 8.4), (y + .3, 8.0)], 28, tam=(0, 11.5))
k.vanh("#ffd23f", 0, y + .32, 11.5, 5.2, .12, canh=28, ngang=4)
for x, z, w, d in ((-1.4, 0, .6, 4), (1.4, 0, .6, 4), (0, 0, 2.4, .6)):
    hop_nhe(k, "#ffd23f", x, y + .32, 11.5 + z, w, .06, d)
nhe_xong(k, ao=2, dam=.45, tia=8)

# ===== CHỢ LỚN =====
k = Khoi("cho-lon")
with k.o("goc"):
    hop_nhe(k, "#e8c987", 0, 2.6, 0, 32, 5.2, 26)
    hop_nhe(k, "#a8412a", 0, .4, 0, 32.3, .8, 26.3)
    for m in range(4):
        L, xa = (32, 13) if m % 2 == 0 else (26, 16)
        ry = m * math.pi / 2
        for i in range(8 if m % 2 == 0 else 6):
            n = 8 if m % 2 == 0 else 6
            u = -L / 2 + (i + .5) * L / n
            if m % 2 == 0 and i in (3, 4):
                continue
            with k.tai(0, 0, 0, ry=ry):
                hop_nhe(k, "#5a3a26", u, 1.7, xa + .02, L / n * .66, 3.0, .06)
                hop_nhe(k, ("#d9483b", "#2f8f86", "#e0a526")[i % 3], u, 3.5, xa + .8, L / n * .86, .1, 1.7, rx=.25)
                o_kinh(k, u, 4.4, xa + .03, L / n * .6, .8)
mai_doc(k, "#b5482a", 0, 5.2, 0, 32, 26, 5.4, nho=1.0, song=30)
with k.o("goc"):
    for s in (1, -1):
        k.them([(s * 16, 5.2, s * 13), (s * 16, 5.2, -s * 13), (s * 16, 10.4, 0)], [[0, 1, 2]], "#e8c987")
hop_nhe(k, "#b5482a", 0, 11, 0, 14, 1.6, 6)
mai_doc(k, "#b5482a", 0, 11.8, 0, 14, 6, 1.6, nho=.5, song=14)
# tháp đồng hồ
hop_nhe(k, "#f0d79a", 0, 5.2, 14, 7, 10.4, 5)
hop_nhe(k, "#4a3324", 0, 2, 16.55, 3.4, 4, .1)
hop_nhe(k, "#f0d79a", 0, 12.6, 14, 5, 4.6, 4.4)
for m in range(4):
    with k.tai(0, 12.6, 14, ry=m * math.pi / 2):
        xa = 2.24 if m % 2 == 0 else 2.54
        V = [(math.sin(a) * 1.5, math.cos(a) * 1.5, xa) for a in np.linspace(0, TAU, 20, endpoint=False)]
        with k.o("den"):
            k.them(V, [list(range(20))[::-1]], "#fff8e6")
        hop_nhe(k, "#33211a", 0, .4, xa + .04, .12, .95, .04, day=True)
        hop_nhe(k, "#33211a", .3, 0, xa + .04, .7, .12, .04, day=True)
hop_nhe(k, "#a8412a", 0, 15.1, 14, 6, .4, 5.4)
hop_nhe(k, "#b5482a", 0, 16.6, 14, 5.4, 2.6, 4.8, tren=(.12, .12))
bien_hieu(k, 0, 6.6, 16.6, 6.4, 1.3, "#8b2318", "#ffd98a")
nhe_xong(k, ao=2)

# ===== NHÀ THỜ =====
k = Khoi("nha-tho")
G = "#b9603f"
hop_nhe(k, "#a8a093", 0, .3, 0, 15, .6, 30)
hop_nhe(k, G, 0, 5, -3, 12, 9, 22)
mai_doc(k, "#8a4a38", 0, 9.4, -3, 12, 22, 5, ngang=False, nho=.4, song=14, hoi="goc")
for s in (1, -1):
    with k.tai(s * 4.6, 0, 9.4):
        hop_nhe(k, G, 0, 9, 0, 4.4, 17.4, 4.4)
        for m in range(4):
            with k.tai(0, 0, 0, ry=m * math.pi / 2):
                for y, h in ((5, 3), (10.5, 3), (15, 2.6)):
                    hop_nhe(k, "#e8d9b8", 0, y, 2.2, 1.7, h, .1)
                    o_kinh(k, 0, y, 2.28, 1.2, h - .5, sang=.8)
        hop_nhe(k, "#e8d9b8", 0, 17.9, 0, 5, .5, 5)
        hop_nhe(k, "#8f9aa0", 0, 22.6, 0, 4.4, 9, 4.4, tren=(.02, .02))
        hop_nhe(k, "#f7f2e6", 0, 27.8, 0, .16, 1.8, .16)
        hop_nhe(k, "#f7f2e6", 0, 28, 0, .9, .16, .16)
    for i in range(6):
        with k.tai(s * 6, 0, 5 - i * 3.6, ry=s * math.pi / 2):
            hop_nhe(k, "#e8d9b8", 0, 5.2, 0, 1.7, 4, .1)
            with k.o("den"):
                tam(k, ("#c9543a", "#3f8fc4", "#e0ae2c")[i % 3], 0, 5.2, .08, 1.2, 3.4)
        hop_nhe(k, "#a5543a", s * 6.5, 3.8, 3.2 - i * 3.6, 1, 7.6, .8, tren=(.5, 1))
hop_nhe(k, G, 0, 6, 9.2, 5, 11.4, 3.6)
hop_nhe(k, "#4a2a1c", 0, 2.4, 11.04, 2.6, 3.8, .1)
V = [(math.sin(a) * 1.7, 8.4 + math.cos(a) * 1.7, 11.06) for a in np.linspace(0, TAU, 16, endpoint=False)]
with k.o("den"):
    k.them(V, [list(range(16))[::-1]], "#d9744a")
mai_doc(k, "#8a4a38", 0, 11.7, 9.2, 5, 3.6, 2.4, ngang=False, nho=.1, hoi="goc")
nhe_xong(k, ao=2)

# ===== CÔNG AN PHƯỜNG, BỆNH VIỆN, BƯU ĐIỆN =====
for ten, W, D, H, c, bien in (("cong-an", 16, 10, 7, "#f2d98a", "#1f5f3a"), ("benh-vien", 26, 12, 13, "#f4f7f6", "#d92b3a"), ("buu-dien", 24, 11, 8, "#f0cf7a", "#1f5fa8")):
    k = Khoi(ten)
    hop_nhe(k, DA, 0, .2, 0, W + 1.4, .4, D + 2)
    hop_nhe(k, c, 0, H / 2 + .2, 0, W, H, D)
    n = round(H / 3.4)
    luoi_kinh(k, W, D, 1, H, round(W / 2.6), n, 4, w=.55, h=.6, sang=.7)
    for t in range(1, n + 1):
        hop_nhe(k, TR, 0, .3 + t * H / n, 0, W + .5, .26, D + .5)
    hop_nhe(k, TR, 0, H + .5, 0, W + .3, .8, D + .3)
    hop_nhe(k, "#c98f6a", 0, H + .93, 0, W - .3, .05, D - .3)
    with k.tai(0, 0, D / 2):  # sảnh
        hop_nhe(k, TR, 0, 3.7, 1.4, 6.4, .5, 3)
        for x in (-2.8, 2.8):
            k.tru(TR, x, 1.9, 2.5, .22, .26, 3.4, 8)
        for i in range(2):
            o_kinh(k, -.9 + i * 1.8, 1.7, .06, 1.6, 2.7, sang=1)
        bien_hieu(k, 0, 4.7, 2.7, 6, 1.1, bien, "#ffe9a8")
    if ten == "benh-vien":
        for w, h in ((3, .9), (.9, 3)):
            with k.o("den"):
                hop_nhe(k, "#ff4a4a", 0, H + 2.6, D / 2 - .4, w, h, .3, day=True)
    if ten == "cong-an":
        k.ong("#d9dfe2", [(6, .4, 6.6), (6, 8.4, 6.6)], .07, 6)
        tam(k, "#da251d", 5.0, 7.6, 6.6, 1.9, 1.3).them([(5.0 + math.sin(a) * r, 7.6 + math.cos(a) * r, 6.63) for a, r in [(i * TAU / 10, (.36, .15)[i % 2]) for i in range(10)]], [list(range(10))[::-1]], "#ffde2e")
    if ten == "buu-dien":
        V = [(math.sin(a) * 1.3, H + 1.6 + math.cos(a) * 1.3, D / 2 + .2) for a in np.linspace(0, TAU, 18, endpoint=False)]
        hop_nhe(k, c, 0, H + 1.5, D / 2 - .5, 5, 3.6, 1.2)
        with k.o("den"):
            k.them(V, [list(range(18))[::-1]], "#fff8e6")
        hop_nhe(k, "#33211a", 0, H + 1.95, D / 2 + .24, .1, .8, .04, day=True)
        hop_nhe(k, "#33211a", .25, H + 1.6, D / 2 + .24, .6, .1, .04, day=True)
    nhe_xong(k, ao=1.8)

# ===== CÂY XĂNG, GARA, SHOWROOM =====
k = Khoi("cay-xang")
hop_nhe(k, "#c9c6bd", 0, .06, 0, 18, .12, 12)
hop_nhe(k, "#f4f7f6", 0, 5, 1, 15, .8, 9, day=True)
hop_nhe(k, "#d92b3a", 0, 5, 1, 15.2, .36, 9.2)
for x in (-4.5, 4.5):
    k.tru("#e9eef0", x, 2.4, 1, .25, .25, 4.7, 8)
    hop_nhe(k, "#a8a093", x, .2, 1, 1.4, .3, 4)
    for z in (-.4, 2.4):
        hop_nhe(k, "#d92b3a", x, 1.1, z, .8, 1.6, .5)
        with k.o("den"):
            tam(k, "#cfe8d8", x, 1.5, z + .26, .5, .4)
    with k.o("den"):
        tam(k, "#ffffff", x, 4.58, 1, 3, 2, rx=math.pi / 2)
bien_hieu(k, 0, 6, 5.4, 7, 1.2, "#1f5fa8")
nhe_xong(k)

k = Khoi("gara")
hop_nhe(k, "#c9c6bd", 0, .05, 1, 13, .1, 11)
with k.o("tuong"):
    hop_nhe(k, "#ffffff", 0, 2.6, -2.5, 12, 5.2, .3)
    for s in (1, -1):
        hop_nhe(k, "#ffffff", s * 5.9, 2.6, .5, .3, 5.2, 6.4)
hop_nhe(k, "#5b6770", 0, 5.3, .6, 12.6, .3, 7.2, day=True)
bien_hieu(k, 0, 6.1, 4, 10, 1.3, "#c9543a")
for i in range(4):
    k.vanh("#22252b", -4.6, .2 + i * .24, -1.6, .34, .13, canh=12, ngang=6)
hop_nhe(k, "#d92b3a", 4, .7, -1.8, 1.6, 1.3, .7)
hop_nhe(k, "#8d6b47", .5, .9, -1.9, 3, .1, .8)
with k.o("den"):
    tam(k, "#fff6dc", 0, 5.1, .6, 7, .4, rx=math.pi / 2)
nhe_xong(k)

# ===== THÁP RÙA, TƯỢNG, ĐÀI PHUN NƯỚC, BÙNG BINH =====
k = Khoi("thap-rua")
k.tien("#7f9a58", [(-1.2, 5), (0, 4.4), (.3, 3.8)], 18)
for y, w, h in ((.2, 4.6, 2.6), (3, 3.6, 2.1), (5.3, 2.6, 1.6)):
    hop_nhe(k, "#c8bfa8", 0, y + h / 2, 0, w, h, w * .8)
    for m in range(4):
        with k.tai(0, 0, 0, ry=m * math.pi / 2):
            xa = (w * .4 if m % 2 == 0 else w / 2) + .02
            for x in ((-.9, 0, .9) if w > 3 else (0,)):
                with k.o("den"):
                    tam(k, "#4a4238", x * w / 4.6, y + h * .5, xa, .5, h * .55)
    hop_nhe(k, "#8f8672", 0, y + h + .1, 0, w + .4, .22, w * .8 + .4)
hop_nhe(k, "#a89f8a", 0, 7.7, 0, 2.4, 1.4, 2, tren=(.1, .1))
k.la("#5da047", (2.6, .3, 1), (.4, 1, .2), 1.6, .6, "#8fce52", .4)
nhe_xong(k)

k = Khoi("dai-phun")
k.tien("#c9c0ae", [(0, 4.6), (.7, 4.7), (.75, 4.4), (.3, 4.2)], 28)
k.tien("#63b7cc", [(.5, 4.3), (.52, .1)], 28)
k.tien("#d6cdbb", [(.3, .9), (.8, .5), (2, .35), (2.2, 1.7), (2.4, 1.8), (2.3, .3), (3.3, .22), (3.4, .9), (3.55, .9), (3.5, .05)], 18)
for i in range(10):
    a = i * TAU / 10
    k.ong("#dff4fa", [(math.sin(a) * r, y, math.cos(a) * r) for r, y in ((.3, 3.6), (1, 4.2), (1.8, 3.2), (2.6, .7))], [.03, .05, .06, .1], 4)
nhe_xong(k)

# ===== NGOÀI ĐƯỜNG =====
k = Khoi("den-pho")  # đèn cao áp
k.tien("#5b6770", [(0, .2), (.5, .16), (.55, .1), (6.6, .07)], 6)
k.ong("#5b6770", [(0, 6.5, 0), (0, 7.1, .7), (0, 7.2, 1.9)], .06, 5)
hop_nhe(k, "#3d444c", 0, 7.2, 2.1, .34, .14, .9, day=True)
with k.o("den"):
    tam(k, "#fff1c4", 0, 7.12, 2.1, .3, .8, rx=math.pi / 2)
nhe_xong(k, tia=6)

k = Khoi("den-giao-thong")
k.tien("#4b5862", [(0, .16), (.4, .12), (4.6, .07)], 6)
hop_nhe(k, "#22252b", 0, 4.2, .2, .42, 1.3, .3, day=True)
nhe_xong(k, tia=6)
for ten, c, y in (("den-do", "#ff3b30", 4.6), ("den-vang", "#ffcc33", 4.2), ("den-xanh", "#39d353", 3.8)):
    k = Khoi(ten)
    with k.o("sang"):
        k.cau(c, 0, y, .36, .14, .14, .06, 1)
    k.xong(dam=0)

k = Khoi("cot-dien")  # cột điện chằng chịt
k.tien("#a8a297", [(0, .22), (7.6, .14)], 7)
hop_nhe(k, "#7d6a55", 0, 7, 0, 2, .14, .14, day=True)
hop_nhe(k, "#4b5862", .1, 5.4, .3, .6, .9, .4, day=True)
for i in range(5):
    k.vanh("#22252b", .05, 4.4 + i * .07, .2, .42, .035, rx=1.3, canh=10, ngang=4)
nhe_xong(k, tia=6)

k = Khoi("tram-buyt")
hop_nhe(k, "#c9c6bd", 0, .08, 0, 4.6, .16, 1.9)
for x in (-2, 2):
    hop_nhe(k, "#2f7f79", x, 1.4, -.7, .12, 2.6, .12)
hop_nhe(k, "#2f7f79", 0, 2.75, 0, 4.8, .14, 2, day=True, rx=.06)
hop_nhe(k, "#9ec4d1", 0, 1.5, -.75, 3.8, 1.6, .05, day=True)
hop_nhe(k, "#a8713d", 0, .6, -.35, 3.2, .1, .5, day=True)
with k.o("den"):
    hop_nhe(k, "#ffcf3f", 2.5, 2.2, .5, .1, 1, .7, day=True)
nhe_xong(k, tia=8)

k = Khoi("thung-rac")
hop_nhe(k, "#3f8f4a", 0, .55, 0, .6, .9, .6, tren=(1.15, 1.15))
hop_nhe(k, "#2f6f3a", 0, 1.05, .03, .75, .1, .75)
nhe_xong(k, tia=6)
k = Khoi("quay-via-he")  # xe đẩy hàng rong có ô
hop_nhe(k, "#d9a05a", 0, .75, 0, 1.6, .7, .8, day=True)
for x in (-.6, .6):
    k.vanh("#22252b", x, .3, .44, .26, .05, rx=math.pi / 2, canh=12, ngang=5)
k.ong("#e9eef0", [(0, 1, 0), (0, 2.5, 0)], .03, 5)
with k.o("mau"):
    for i in range(10):
        a, b = i * TAU / 10, (i + 1) * TAU / 10
        k.them([(0, 2.75, 0), (math.sin(a) * 1.4, 2.25, math.cos(a) * 1.4), (math.sin(b) * 1.4, 2.25, math.cos(b) * 1.4)], [[0, 1, 2]], ("#ffffff", "#e6e6e6")[i % 2])
for i in range(8):
    k.cau(("#ff9a1f", "#8fce52", "#e8442e")[i % 3], -.6 + i * .17, 1.18, .1 * (-1) ** i, .12, muc=1)
nhe_xong(k, tia=8)
k = Khoi("ban-ghe-nhua")
hop_nhe(k, "#d92b3a", 0, .48, 0, .7, .06, .7, day=True)
for i in range(4):
    a = i * TAU / 4 + .78
    hop_nhe(k, "#d92b3a", math.sin(a) * .36, .24, math.cos(a) * .36, .05, .46, .05)
    hop_nhe(k, "#2f6fd6", math.sin(a + .78) * .85, .28, math.cos(a + .78) * .85, .34, .06, .34, day=True)
    hop_nhe(k, "#2558ab", math.sin(a + .78) * .85, .13, math.cos(a + .78) * .85, .3, .26, .3, tren=(.85, .85))
k.tien("#f7f7f2", [(.52, .06), (.6, .13), (.61, .1)], 8)
nhe_xong(k, tia=6)
k = Khoi("rao-chan")
for i in range(5):
    hop_nhe(k, ("#e8442e", "#f7f7f2")[i % 2], -.8 + i * .4, .75, 0, .4, .26, .08, day=True)
for x in (-.75, .75):
    hop_nhe(k, "#4b5862", x, .4, 0, .08, .8, .4, tren=(1, .2))
nhe_xong(k, tia=6)
k = Khoi("cong-dien-tu")  # cổng đường đua, mục tiêu bay
k.vanh("#ffffff", 0, 0, 0, 4, .22, rx=math.pi / 2, canh=28, ngang=6)
k.xong(dam=0)

# ===== PHỐ CỔ: nhà vàng ngói âm dương =====
VANG = "#ffffff"
for ten, tang, W in (("co-a", 1, 7), ("co-b", 2, 7), ("co-c", 2, 9)):
    k = Khoi(ten)
    D, T = 9, 3.2
    H = T * tang
    hop_nhe(k, "#9a927f", 0, .12, .3, W + .2, .24, D + .8)
    with k.o("tuong"):
        hop_nhe(k, VANG, 0, H / 2 + .2, 0, W, H, D)
    n = 3 if W < 8 else 4
    for i in range(n):
        x = -W / 2 + (i + .5) * W / n
        hop_nhe(k, "#4a2f1d", x, 1.5, D / 2 + .03, W / n * .78, 2.5, .08)
        for s in (1, -1):
            hop_nhe(k, "#7a4a2a", x + s * W / n * .2, 1.45, D / 2 + .09, W / n * .34, 2.3, .05)
        hop_nhe(k, "#5a3620", -W / 2 + i * W / n + .12, 1.5, D / 2 + 1.0, .16, 2.7, .16)
    hop_nhe(k, "#5a3620", W / 2 - .12, 1.5, D / 2 + 1.0, .16, 2.7, .16)
    # mái hiên ngói
    m = W * 2
    for i in range(int(m)):
        a, b = -W / 2 - .2 + i * (W + .4) / m, -W / 2 - .2 + (i + 1) * (W + .4) / m
        k.them([(a, 3.35, D / 2), (b, 3.35, D / 2), (b, 2.82, D / 2 + 1.4), (a, 2.82, D / 2 + 1.4)], [[3, 2, 1, 0]], ("#8f6a4f", "#6f4f3b")[i % 2])
    hop_nhe(k, "#5a3620", 0, 2.78, D / 2 + 1.38, W + .4, .12, .08, day=True)
    if tang == 2:
        hop_nhe(k, "#6b4426", 0, T + .3, D / 2 + .35, W, .14, .8)
        for i in range(n):
            x = -W / 2 + (i + .5) * W / n
            hop_nhe(k, "#3f6a5a", x, T + 1.7, D / 2 + .04, 1.3, 1.9, .06)
            o_kinh(k, x, T + 1.7, D / 2 + .1, .9, 1.6, sang=.8)
        for i in range(int(W / .4) + 1):
            hop_nhe(k, "#6b4426", -W / 2 + .05 + i * (W - .1) / int(W / .4), T + .75, D / 2 + .7, .06, .8, .06)
        hop_nhe(k, "#6b4426", 0, T + 1.18, D / 2 + .7, W, .08, .1, day=True)
    mai_doc(k, "#8a5a42", 0, H + .2, 0, W, D, 2.1, nho=.35, song=int(W * 1.5), hoi="tuong")
    for s in (1, -1):
        hop_nhe(k, "#d9c39a", s * (W / 2 + .32), H + 2.3, 0, .16, .5, .8)
    k.ong("#c98f4e", [(-W / 2 + .5, 2.9, D / 2 + .3), (-W / 2 + .5, 3.0, D / 2 + .3)], .03, 4)
    # giàn hoa giấy
    for i in range(26):
        x = rng.uniform(-W / 2, -W / 2 + 2.4)
        k.cau(("#e6478f", "#d93a7c", "#4f9a3c")[i % 3], x, 3.25 - abs(x + W / 2 - .6) * .1 + rng.uniform(-.2, .35), D / 2 + rng.uniform(.5, 1.5), .2, .16, .2, 1)
    nhe_xong(k)

k = Khoi("day-den-long")  # dây đèn lồng giăng ngang phố, dài 9 m theo trục x
P = [(x, 4.4 + (x / 4.5) ** 2 * .9, 0) for x in np.linspace(-4.5, 4.5, 11)]
k.ong("#3a2a20", P, .02, 4)
for i, c in enumerate(("#e8302a", "#ffb02e", "#e6478f", "#39a0c4", "#7fc04a", "#ffb02e", "#e8302a")):
    x = -3.6 + i * 1.2
    y = 4.4 + (x / 4.5) ** 2 * .9 - .5
    with k.o("den"):
        k.tien(c, [(y - .3, .1), (y - .18, .27), (y, .34), (y + .18, .27), (y + .3, .1)], 10, tam=(x, 0))
    k.tien("#e0ae2c", [(y + .3, .1), (y + .38, .08)], 6, tam=(x, 0)).ong("#e0ae2c", [(x, y - .3, 0), (x, y - .6, 0)], .03, 4)
nhe_xong(k, dam=.2, tia=6)

# ===== CHÙA CẦU =====
k = Khoi("chua-cau")
L = 18
for i in range(12):
    t0, t1 = i / 12, (i + 1) / 12
    f = lambda t: 1.1 * math.sin(math.pi * t)
    x0, x1 = -L / 2 + t0 * L, -L / 2 + t1 * L
    k.them([(x0, .3 + f(t0), 2.6), (x1, .3 + f(t1), 2.6), (x1, .3 + f(t1), -2.6), (x0, .3 + f(t0), -2.6)], [[0, 1, 2, 3]], "#8a5a3a", lech=.1)
    for s in (1, -1):
        k.them([(x0, -1.2, s * 2.6), (x1, -1.2, s * 2.6), (x1, .3 + f(t1), s * 2.6), (x0, .3 + f(t0), s * 2.6)], [[0, 1, 2, 3] if s > 0 else [3, 2, 1, 0]], "#c98a5c")
for s in (1, -1):
    for i in range(7):
        x = -7.5 + i * 2.5
        hop_nhe(k, "#7a2a1c", x, 2.6, s * 2.3, .28, 3.6, .28)
    hop_nhe(k, "#7a2a1c", 0, 1.9, s * 2.35, 15.4, .14, .12, day=True)
    hop_nhe(k, "#a8412a", 0, 1.3, s * 2.35, 15.4, .7, .06, day=True)
    for i in range(3):
        k.vanh("#5a3a2a", -5 + i * 5, -.2, s * 2.62, 1.0, .14, rx=math.pi / 2, canh=16, ngang=5)
hop_nhe(k, "#7a2a1c", 0, 4.4, 0, 16.4, .3, 5.4)
mai_ngoi(k, 18.4, 7.4, 1.9, 13, 4.5, up=.7, cot=.7, hang=3, c1="#8a5a42", o="goc", dau_dao=.6, bo="#cfe0d8")
hop_nhe(k, "#e8c987", 0, 2.8, -4.2, 6, 4, 3.4)
mai_ngoi(k, 7.4, 4.8, 1.4, 4, 5, up=.5, cot=.7, hang=3, c1="#8a5a42", o="goc", dau_dao=.4, bo="#cfe0d8")
nhe_xong(k, ao=1.6)

# ===== HỘI QUÁN =====
k = Khoi("hoi-quan")
hop_nhe(k, "#a8a093", 0, .3, 0, 17, .6, 13)
hop_nhe(k, "#e0b050", 0, 2.7, -1, 15, 4.2, 9)
for x in (-6, -2.6, 2.6, 6):
    k.tien("#9c2519", [(.6, .3), (.8, .24), (4.7, .22)], 8, tam=(x, 5))
    with k.o("den"):
        k.tien("#e8302a", [(3.4, .12), (3.6, .34), (3.9, .4), (4.2, .34), (4.4, .12)], 10, tam=(x * .7, 5.4))
for x in (-4.6, 0, 4.6):
    hop_nhe(k, "#7a1a12", x, 2.2, 3.55, 3 if x == 0 else 2.2, 3.1, .1)
    k.vanh("#e0ae2c", x, 2.6, 3.64, .5, .06, rx=math.pi / 2, canh=16, ngang=4)
mai_ngoi(k, 18, 13.4, 2.6, 11, 4.7, up=1.3, cot=.7, hang=4, c1="#3f7f6a", o="goc", dau_dao=1.1, bo="#e0ae2c")
for s in (1, -1):
    t = np.linspace(0, 1, 16)
    k.ong("#e8742a", np.stack([s * (1 + t * 4), 7.7 + .25 * np.sin(t * 12) + .8 * np.clip(t - .75, 0, 1) * 3, 0 * t], 1), .17 * (1.1 - t * .8), 6, c2="#f0c14b")
k.cau("#f2b72e", 0, 8, 0, .4, muc=2)
nhe_xong(k, ao=1.6)
xuat("thanh-pho", 1.2)
