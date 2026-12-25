"""Đình làng, nhà ba gian, nhà sàn, nhà ống, vỏ tiệm, cổng làng. Xuất nha-cua.glb."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kien_truc import *
from giam_tai import giam
from mat_sau import cua_sau, ong_sau, so_sau


don_canh()
mac_dinh(nau="go-tron", be="voi", trang="voi", xam="be-tong", xanh_la="la-xanh")
GO, GO_SAM, GO_SANG = "#7a3f1d", "#5a2e16", "#a8713d"
DA, DA_SAM = "#b9b1a2", "#978e7e"


def bac_da(k, w, h, d, y=0, chia=.9):
    k.hop(DA, 0, y + h / 2, 0, w, h, d, vat=.05, chia=chia)


def gach_op(k, w, d, y, h=.12):
    """Hàng đá kè quanh nền."""
    for s in (1, -1):
        n = round(w / .8)
        for i in range(n):
            k.hop(DA_SAM, -w / 2 + (i + .5) * w / n, y, s * d / 2, w / n - .04, h, .12, vat=.03, lech=.12)
        n = round(d / .8)
        for i in range(n):
            k.hop(DA_SAM, s * w / 2, y, -d / 2 + (i + .5) * d / n, .12, h, d / n - .04, vat=.03, lech=.12)


def cot(k, x, z, y0, h, r, c=GO, canh=12):
    k.tien(DA_SAM, [(y0, r * 1.65), (y0 + .1, r * 1.7), (y0 + .16, r * 1.25), (y0 + .2, r * 1.2)], canh, tam=(x, z))
    k.tien(c, [(y0 + .18, r * .92), (y0 + h * .35, r * 1.05), (y0 + h, r * .86)], canh, tam=(x, z))


def que(k, c, x, y, z, w, h, d, **kw):
    """Thanh hộp không vát, 12 tam giác: chấn song, ván mỏng, thứ nhìn gần cũng không thấy cạnh vát."""
    return hop_nhe(k, c, x, y, z, w, h, d, tren=(1, 1), day=True, **kw)


def buc_ban(k, x, y0, z, w, h, so=4, c="#6d3524", khung="#4a2318", song=.42, ry=0.0):
    """Cửa bức bàn: ngưỡng, khung, mỗi cánh có ván pano thụt và chấn song ở phần trên (song: tỉ lệ cao)."""
    with k.tai(x, y0, z, ry=ry):
        with k.chi("xa"):
            que(k, c, 0, h / 2, -.03, w, h, .06)
        for s in (1, -1):
            k.hop(khung, s * (w / 2 + .05), h / 2, 0, .12, h + .1, .18, vat=.012)
        k.hop(khung, 0, h + .04, 0, w, .12, .18, vat=.012).hop(khung, 0, .05, .02, w, .14, .2, vat=.015)
        b, hs = w / so, h * song
        for i in range(so):
            cx = -w / 2 + (i + .5) * b
            que(k, "#1c1310", cx, h - hs / 2, -.06, b, hs, .02)
            for s in (1, -1):
                k.hop(c, cx + s * (b / 2 - .045), h / 2 + .05, 0, .075, h - .1, .055, vat=.006, lech=.08)
            for yy, t in ((.19, .13), (h * .3, .08), (h - hs - .04, .09), (h - .06, .08)):
                que(k, c, cx, yy, 0, b - .16, t, .05)
            que(k, mau(c) * .82, cx, (h - hs) / 2 + .05, -.015, b - .16, h - hs - .1, .02)
            for yy, t in ((h * .3 / 2 + .1, h * .3 - .34), ((h * .3 + h - hs) / 2, h - hs - h * .3 - .24)):  # ô pano nổi
                k.hop(mau(c) * 1.12, cx, yy, .002, b - .24, t, .03, vat=.012)
            with k.chi("gan"):
                n = max(3, round((b - .16) / .11))
                for q in range(n):
                    que(k, mau(c) * .95, cx - (b - .16) / 2 + (q + .5) * (b - .16) / n, h - hs / 2 - .03, 0, .022, hs - .12, .022)


def la_cay(k, x, y, z, n=16, dai=.4, rong=.09, c="#33552a", c2="#6d8f42", dung=1.2, cong=.45, dot=3):
    """Khóm lá mọc từ một điểm."""
    with k.chat("la-xanh"):
        for i in range(n):
            a = i * 2.4
            k.la(c, (x + math.cos(a) * .04, y, z + math.sin(a) * .04), (math.cos(a), dung * (1.25 - i / n), math.sin(a)), dai * rng_uv.uniform(.75, 1.1), rong, c2, cong, dot=dot)


def hoa_giay(k, cum, n=70, c=("#a8326e", "#c04a86", "#93285f")):
    """Giàn hoa giấy: cum là các điểm dọc cành (x, y, z, bán kính). Mỗi bông ba cánh mỏng, chen lá xanh."""
    P = np.array(cum, float)
    with k.chat("go-tron"):
        k.ong("#5c4a38", P[:, :3], np.linspace(.022, .008, len(P)), 5)
    with k.chat("la-xanh"):
        for i in range(n):
            q = P[i % len(P)] if len(P) < 3 else P[int(rng_uv.integers(len(P)))]
            d = rng_uv.normal(size=3)
            d /= np.linalg.norm(d)
            p = q[:3] + d * q[3] * rng_uv.uniform(.5, 1)
            if i % 3 == 0:
                k.la("#36592c", p, d + (0, .1, 0), .1, .06, "#5f8340", .3, dot=2)
                continue
            m = c[i % 3]
            for j in range(3):
                a = j * TAU / 3 + i
                k.la(m, p, d * .6 + (math.cos(a), .2, math.sin(a)), .055, .055, mau(m) * 1.25, .1, dot=2)


def vai_soc(k, x0, x1, n, dang, c1, c2, o1="goc", o2="goc", diem=.16, chung=.015):
    """Mái bạt sọc. dang(t) -> (y, z), t: 0 mép trong .. 1 mép ngoài. Có mặt dưới, diềm rủ và khung sắt đỡ.

    o1, o2: ô màu của sọc chẵn, lẻ. Bạt hơi chùng giữa hai thanh khung."""
    ts, b = np.linspace(0, 1, 6), (x1 - x0) / n
    with k.chat("vai"):
        for i in range(n):
            xs = [x0 + i * b, x0 + (i + .5) * b, x0 + (i + 1) * b]
            V = []
            for t in ts:
                y, z = dang(t)
                V += [(x, y - .05 * math.sin(math.pi * t) * (1 - .3 * math.cos((x - x0) / (x1 - x0) * TAU * 2)) + (chung if e == 1 else 0), z) for e, x in enumerate(xs)]
            y, z = dang(1)
            for u, cat in ((.5, 0), (1, 1)):  # diềm lượn sóng
                V += [(x, y - diem * u * (.72 if cat and e != 1 else 1), z + .012 * math.sin(x * 9 + u * 3)) for e, x in enumerate(xs)]
            V, m = np.array(V), len(ts) + 2
            F = [[r * 3 + j + 1, r * 3 + j, r * 3 + j + 3, r * 3 + j + 4] for r in range(m - 1) for j in range(2)]
            with k.o(o2 if i % 2 else o1):
                c = c2 if i % 2 else c1
                k.them(V, F, c)
                k.them(V - (0, .006, .004), [f[::-1] for f in F], mau(c) * .62)
    with k.chat("son"):
        y0, z0 = dang(0)
        y1, z1 = dang(1)
        k.ong("#6f7471", [(x0 + .02, y1 - .02, z1 - .02), (x1 - .02, y1 - .02, z1 - .02)], .016, 5)
        for x in (x0 + .05, x1 - .05):
            k.ong("#6f7471", [(x, y0 - .03, z0), (x, y1 - .02, z1 - .02)], .014, 5).ong("#6f7471", [(x, y0 - .55, z0), (x, (y0 + y1) / 2 - .06, (z0 + z1) / 2)], .012, 5)


def gach_lo(k, x, y, z, w, h, ry=0.0, hat=0):
    """Mảng vữa bong lộ gạch, viền răng cưa, áp sát tường."""
    a = np.linspace(0, TAU, 13, endpoint=False)
    r = 1 + .28 * np.sin(a * 3 + hat) + .16 * np.cos(a * 5 + hat * 2)
    P = np.c_[np.cos(a) * w / 2 * r, np.sin(a) * h / 2 * r]
    with k.tai(x, y, z, ry=ry), k.chi("gan"):
        with k.chat("gach"):
            k.them(np.c_[P, np.full(13, .004)], [list(range(13))], "#8a5442")
        with k.chat("voi"):  # mép vữa vỡ
            V = np.concatenate([np.c_[P * 1.1, np.full(13, .001)], np.c_[P * 1.02, np.full(13, .014)], np.c_[P * .97, np.full(13, .004)]])
            k.them(V, [[r * 13 + j, r * 13 + (j + 1) % 13, (r + 1) * 13 + (j + 1) % 13, (r + 1) * 13 + j] for r in range(2) for j in range(13)], "#8f8570")


# ===== ĐÌNH LÀNG =====
# Đình cổ Bắc Bộ: nền đá, khung gỗ sơn son đã sậm, tường hồi quét vôi, hai tầng mái ngói rêu
k = Khoi("dinh")
giam(k, sai=.011, be=.2)
SON_SAM, SON_TOI, THEP_VANG, VUA = "#6e2a1f", "#46201a", "#a5813c", "#8b8374"
with k.chat("da"):
    bac_da(k, 17, .7, 10, chia=1.6)
    gach_op(k, 17, 10, .2, .3)
    for i in range(3):
        k.hop(DA, 0, .12 + i * .2, 6.3 - i * .42, 6.4 - i * .3, .24, .5, vat=.025, chia=1.6, lech=.05)
    for s in (1, -1):  # tay vịn bậc cuộn mây
        k.ong(DA, [(s * 3.35, .55 - .28 * t + .10 * math.sin(t * 3), 5.0 + t * 1.6) for t in np.linspace(0, 1, 7)], [.2, .2, .19, .18, .17, .16, .15], 6)
        k.vanh(DA, s * 3.35, .33, 6.72, .16, .1, rz=math.pi / 2, canh=10)
with k.chat("gach-san"):
    k.hop("#8f5442", 0, .705, .4, 16.4, .03, 8.6, vat=.008, chia=1.4)
for a, b in (((6, 1.4), (6, -3.8)), ((6, -3.8), (-6, -3.8)), ((-6, -3.8), (-6, 1.4))):
    lo = [(1.7, 3.5, 1.1, 2.6)] if a[1] != b[1] else []
    dat, ry = tuong(k, a, b, 4.5, .24, .7, lo=lo, c="#bb9a62", oc=1.1)
    for u0, u1, v0, v1 in lo:  # cửa sổ con tiện
        with k.chat("go-tron"):
            with k.tai(*dat((u0 + u1) / 2, (v0 + v1) / 2), ry=ry):
                que(k, "#1c1310", 0, 0, -.08, 1.8, 1.5, .02)
                for s in (1, -1):
                    k.hop(SON_TOI, s * .86, 0, .04, .1, 1.5, .16, vat=.01).hop(SON_TOI, 0, s * .71, .04, 1.62, .1, .16, vat=.01)
                for i in range(11):
                    k.ong(SON_SAM, [(-.75 + i * .15, -.68, .03), (-.75 + i * .15, 0, .03), (-.75 + i * .15, .68, .03)], [.02, .034, .02], 4)
with k.chat("da"):  # chân tường ốp đá
    k.hop(DA_SAM, 0, .95, -3.96, 12.3, .5, .12, vat=.02, chia=1.6)
    for s in (1, -1):
        k.hop(DA_SAM, s * 6.16, .95, -1.2, .12, .5, 5.3, vat=.02, chia=1.6)
with k.chat("go-tron"):
    k.hop(SON_TOI, 0, 4.35, 1.4, 12.2, 1.55, .2, vat=.02, chia=1.6)  # ván bưng trên cửa
    for x in (-3.6, -1.2, 1.2, 3.6, -5.95, 5.95):
        k.hop(SON_TOI, x, 2.2, 1.45, .28, 3.0, .3, vat=.02)
    for x in (-4.8, -2.4, 0, 2.4, 4.8):
        buc_ban(k, x, .72, 1.46, 1.96, 2.78, c=SON_SAM, khung=SON_TOI)
for x in (-6.4, -3.9, -1.6, 1.6, 3.9, 6.4):
    for z, r in ((3.5, .24), (-4.4, .2)):
        with k.chat("da"):
            k.tien(DA_SAM, [(.7, r * 1.7), (.8, r * 1.75), (.88, r * 1.35), (.92, r * 1.25)], 8, tam=(x, z))
        with k.chat("go-tron"):
            k.tien(SON_SAM, [(.9, r * .92), (.9 + 1.2, r * 1.05), (4.5, r * .85)], 8, tam=(x, z), lech=.06)
    with k.chat("go-tron"):  # kẻ hiên và bẩy đỡ mái
        k.hop(SON_TOI, x, 4.0, 2.45, .16, .3, 2.0, vat=.02)
        k.ong(SON_TOI, [(x, 3.55, 3.6), (x, 3.72, 4.25), (x, 3.98, 5.1), (x, 4.0, 5.5)], [.13, .13, .09, .05], 6)
with k.chat("go-tron"):
    k.hop(SON_TOI, 0, 4.12, 3.5, 13.4, .28, .2, vat=.02, chia=2)
    k.hop(SON_TOI, 0, 4.2, -4.4, 13.4, .24, .2, vat=.02, chia=2)
    for s in (1, -1):  # rui
        for i in range(24):
            x = -8.5 + i * 17 / 23
            que(k, "#54301f", x, 4.42, s * 4.55, .09, .1, 2.6, rx=s * .3)
        for i in range(17):
            que(k, "#54301f", s * 7.8, 4.46, -4 + i * .5, 2.4, .1, .09, rz=-s * .3)
with k.chat("vang"), k.chi("gan"):  # cửa võng chạm rồng mây, thếp vàng đã xỉn
    for a, b in ((-6.4, -3.9), (-3.9, -1.6), (-1.6, 1.6), (1.6, 3.9), (3.9, 6.4)):
        k.hop(THEP_VANG, (a + b) / 2, 3.95, 3.5, b - a - .4, .04, .06, vat=.008)
        n = round((b - a) / .36)
        for i in range(n):
            u = (i + .5) / n
            x, sau_, d = a + .22 + (b - a - .44) * u, abs(u - .5) * 2, 1 if u < .5 else -1
            h = .12 + .3 * sau_ ** 2
            t = np.linspace(0, 1, 6)
            k.ong(mau(THEP_VANG) * rng_uv.uniform(.75, 1.1), np.stack([x + d * .13 * np.cos(t * 7) * (1 - t * .7), 3.92 - h * .55 + h * .5 * np.sin(t * 7) * (1 - t * .7), np.full(6, 3.5)], 1), np.linspace(.03, .014, 6), 4)
with k.chat("go-tron"):  # hoành phi
    k.hop(SON_TOI, 0, 3.72, 3.8, 4.2, .82, .09, vat=.02, chia=9)
with k.chat("vang"):
    for s in (1, -1):
        k.hop(THEP_VANG, 0, 3.72 + s * .34, 3.85, 3.98, .07, .05, vat=.012, chia=9).hop(THEP_VANG, s * 1.96, 3.72, 3.85, .07, .61, .05, vat=.012)
    for i in range(4):  # nét chữ cách điệu
        x = -1.2 + i * .8
        for dx, dy, w, h, r in ((0, .15, .36, .035, .06), (0, .01, .28, .03, .04), (0, 0, .035, .36, 0), (-.1, -.12, .03, .17, -.5), (.1, -.12, .035, .17, .5), ((-1) ** i * .13, .08, .03, .12, .2)):
            que(k, THEP_VANG, x + dx, 3.72 + dy, 3.85, w, h, .02, rz=r)
MAI = "#8e4a35"
y1 = mai_ngoi(k, 19, 12, 2.5, 12.5, 4.15, up=1.15, cot=.66, hang=6, c1=MAI, o="goc", dau_dao=.95, bo=VUA)
with k.chat("go-tron"):  # cổ diêm giữa hai tầng mái
    k.hop(SON_TOI, 0, 6.35, 0, 12.2, .8, 5.2, vat=.02, chia=2)
    for s in (1, -1):
        for i in range(24):
            k.hop(SON_SAM, -5.75 + i * .5, 6.42, s * 2.62, .4, .42, .05, vat=.012)
        for i in range(10):
            k.hop(SON_SAM, s * 6.12, 6.42, -2.25 + i * .5, .05, .42, .4, vat=.012)
y2 = mai_ngoi(k, 13.6, 7.8, 2.6, 8.6, 6.55, up=.95, cot=.62, hang=5, c1=MAI, o="goc", dau_dao=.85, bo=VUA)
# lưỡng long chầu nhật đắp vữa gắn mảnh sành
with k.chat("dat-nung"):
    k.hop(VUA, 0, y2 + .32, 0, 8.7, .22, .26, vat=.03, chia=2)
    k.cau("#a8813f", 0, y2 + .95, 0, .36, .36, .12, 2)
    for i in range(9):
        a = i * TAU / 9
        k.ong("#8f5334", [(math.sin(a + e * .12) * r, y2 + .95 + math.cos(a + e * .12) * r, 0) for e, r in enumerate((.34, .5, .66))], [.08, .05, .012], 4, det=.6)
for s in (1, -1):
    t = np.linspace(0, 1, 26)
    P = np.stack([s * (.95 + t * 3.1), y2 + .42 + .2 * np.sin(t * 13 + .6) * (1 - t * .3) + .55 * np.clip(.16 - t, 0, 1) * 4 + .75 * np.clip(t - .8, 0, 1) * 3, np.zeros(26)], 1)
    r = .15 * np.clip(1.15 - t * .95, .14, 1)
    with k.chat("vay", co=.6):
        k.ong("#5f7a70", P, r, 6, c2="#8f8154")
    with k.chat("dat-nung"):
        for i in range(1, 25):  # vây lưng
            k.la("#8f5334", P[i] + (0, r[i] * .8, 0), (s * .5, 1, 0), .2, .13, "#a8894e", 0, len_=(0, 0, 1), dot=2)
        hx, hy = P[0][0], P[0][1]
        k.ong("#5f7a70", [(hx + s * .06, hy - .02, 0), (hx - s * .1, hy + .07, 0), (hx - s * .24, hy + .04, 0), (hx - s * .42, hy + .07, 0)], [.15, .19, .13, .07], 7)
        k.ong("#6d7f6a", [(hx - s * .12, hy - .1, 0), (hx - s * .36, hy - .1, 0)], [.09, .04], 5)
        for z in (.1, -.1):
            k.cau("#d8d0ba", hx - s * .2, hy + .16, z, .045, muc=1)
            k.ong("#a8894e", [(hx - s * .02, hy + .17, z), (hx + s * .18, hy + .4, z * 1.6), (hx + s * .4, hy + .44, z * 2)], [.04, .03, .01], 4)
            k.ong("#a8894e", [(hx - s * .38, hy + .08, z * .5), (hx - s * .5, hy + .26, z * 1.5), (hx - s * .4, hy + .4, z * 2)], [.015, .012, .005], 4)
            for i in (6, 15):  # chân
                k.ong("#5f7a70", [P[i], P[i] + (-s * .1, -.12, z * 1.8), P[i] + (-s * .02, -.3, z * 2)], [.07, .05, .03], 5)
        k.tien(VUA, [(y2 + .1, .2), (y2 + .55, .17), (y2 + .6, .22), (y2 + .7, .2), (y2 + .8, .06)], 6, tam=(s * 4.42, 0))
k.xong(ao=1.8, dam=.85)

# ===== NHÀ BA GIAN =====
k = Khoi("nha-ba-gian")
giam(k)
k.mau_san = {"tuong": "#d9c08a"}
with k.chat("be-tong"):
    bac_da(k, 9, .4, 7)
with k.chat("da"):
    gach_op(k, 9, 7, .12, .24)
    k.hop(DA, 0, .1, 3.85, 2.6, .2, .6, vat=.03)
with k.chat("gach-san"):
    k.hop("#a5604a", 0, .41, 2.55, 8.86, .03, 1.86, vat=.008)
tuong(k, (-4, 1.9), (4, 1.9), 2.9, .22, .36, lo=[(.78, 2.02, 1.0, 2.2), (3.0, 5.0, 0, 2.35), (5.98, 7.22, 1.0, 2.2)], o="tuong")
for a, b, lo in (((4, 1.9), (4, -2.7), [(2.0, 3.1, 1.1, 2.1)]), ((4, -2.7), (-4, -2.7), []), ((-4, -2.7), (-4, 1.9), [(1.5, 2.6, 1.1, 2.1)])):
    dat, ry = tuong(k, a, b, 2.9, .22, .36, lo=lo, o="tuong")
    for u0, u1, v0, v1 in lo:
        cua_so(k, *dat((u0 + u1) / 2, (v0 + v1) / 2), u1 - u0, v1 - v0, ry=ry, c=GO_CU, chat="go", song=True)
with k.chat("be-tong"):  # chân tường trát xi măng
    for x in (-2.52, 2.52):
        k.hop("#8f8878", x, .62, 1.98, 2.94, .5, .12, vat=.015)
    for x in (-4.08, 4.08):
        k.hop("#8f8878", x, .62, -.4, .1, .5, 4.8, vat=.015)
with k.chat("go-tron"):
    for x in (-3.6, -1.3, 1.3, 3.6):
        cot(k, x, 2.9, .4, 2.85, .13, "#5f3d27")
    k.hop("#5a3a25", 0, 3.12, 2.9, 8.2, .2, .16)
    for x in (-3.6, -1.3, 1.3, 3.6):  # kẻ hiên nối cột với tường
        k.hop("#5a3a25", x, 3.02, 2.4, .11, .2, 1.1, vat=.02)
    for x in np.linspace(-3.9, 3.9, 14):
        k.hop(GO_NAU, x, 3.2, 3.2, .08, .1, 1.5)
cua_di(k, 0, .4, 1.9, 1.96, 2.3, canh=4, c="#6d432a", kinh=.0)
with k.chat("go-tron"), k.chi("gan"):  # con tiện nửa trên của cửa bức bàn
    for i in range(16):
        x = -.84 + i * .112
        k.ong("#8a5a38", [(x, 1.55, 1.9), (x, 2.5, 1.9)], .014, 6)
for x in (-2.6, 2.6):
    cua_so(k, x, 1.96, 1.9, 1.24, 1.2, c="#5f4a36", chat="go", chop="#4c6a63", song=True)
y = mai_ngoi(k, 10.2, 8.4, 2.6, 6.6, 3.28, up=.22, cot=.34, hang=11, c1="#a5563a", o="goc", bo="#7d5442")
with k.chat("dat-nung"):
    for s in (1, -1):
        k.ong("#7d5442", [(s * 3.2, y + .1, 0), (s * 3.5, y + .28, 0), (s * 3.62, y + .55, 0)], [.14, .12, .04], 7)
    # chum nước, chậu hoa trước hiên
    k.tien("#7c4a31", [(.42, .2), (.6, .3), (.85, .33), (1.05, .24), (1.1, .27)], 14, tam=(-4.0, 3.0))
    for x in (3.0, -2.2):
        k.tien("#96583f", [(.42, .13), (.66, .2), (.7, .21)], 12, tam=(x, 3.05))
for x in (3.0, -2.2):
    with k.chat("la-xanh"):
        for i in range(34):
            a, e = i * 2.4, 1.5 - i * .03
            k.la("#35572a", (x + math.cos(a) * .05, .7, 3.05 + math.sin(a) * .05), (math.cos(a), e, math.sin(a)), .34, .085, "#6d8f42", .45)
    with k.chat("nhua"), k.chi("gan"):
        for i in range(7):
            for q in range(5):
                a = q * TAU / 5
                k.cau(("#c4473a", "#dcae45")[x > 0], x + math.cos(i * 2.4) * .15 + math.cos(a) * .022, 1.0 + i % 3 * .05, 3.05 + math.sin(i * 2.4) * .15 + math.sin(a) * .022, .02, muc=1)
# lưng nhà
for x in (-2.2, 2.2):
    so_sau(k, x, 2.0, -2.81, 1.0, 1.05, "van")
k.xong(ao=1.4, dam=.85)

# ===== NHÀ SÀN =====
# Nhà sàn Mường, Thái: cột kê đá, vách ván bạc màu, mái tranh dày
k = Khoi("nha-san")
k.mau_san = {"tuong": "#c49a6c"}
COT, VAN, TRE = "#5b4634", "#80674c", "#8d7a58"
for x in (-3.7, -1.25, 1.25, 3.7):
    for z in (-2.7, 0, 2.7):
        with k.chat("da"):
            k.tien("#8d877b", [(0, .27), (.1, .29), (.18, .2)], 7, tam=(x, z), lech=.1)
        with k.chat("go-tron"):
            k.ong(COT, [(x, .15, z), (x + rng_uv.uniform(-.03, .03), .9, z), (x, 1.6, z)], [.15, .135, .145], 7, lech=.1)
with k.chat("go-tron"):
    for z in (-2.7, 0, 2.7):  # dầm sàn và đầu dầm thò ra
        k.hop(COT, 0, 1.5, z, 8.5, .18, .16, vat=.02, chia=3)
    for i in range(9):
        k.hop(COT, -3.9 + i * .975, 1.54, 0, .1, .1, 6.8, vat=.01, chia=3, lech=.1)
    for i in range(24):  # ván sàn, đầu ván so le
        k.hop(VAN, -4.12 + i * .3583, 1.665, rng_uv.uniform(-.04, .04), .35, .06, 6.72, vat=.008, chia=2.4, lech=.16)
Z_LO = {(2, 3): (2.65, 3.55), (7, 8, 9): (1.70, 3.72), (13, 14): (2.65, 3.55)}


def van_vach(c, x, y0, y1, z, w, d):
    k.hop(c, x, (y0 + y1) / 2, z, w, y1 - y0, d, vat=.008, lech=.16)


with k.o("tuong"), k.chat("go-tron"):  # vách ván ghép đứng, chừa lỗ cửa
    for i in range(17):
        x = -3.57 + i * .446
        lo = next((v for q, v in Z_LO.items() if i in q), None)
        for a, b in ([(1.7, 4.3)] if not lo else [(1.7, lo[0]), (lo[1], 4.3)]):
            if b - a > .05:
                van_vach("#ffffff", x, a, b, 1.5, .438, .05)
        van_vach("#ffffff", x, 1.7, 4.3, -3.1, .438, .05)
    for i in range(10):
        for x in (-3.8, 3.8):
            van_vach("#ffffff", x, 1.7, 4.6, -2.87 + i * .46, .05, .452)
with k.chat("go-tron"):
    for z, zz in ((1.5, 1.54), (-3.1, -3.14)):  # nẹp ngang giữ ván
        for y in (1.82, 4.1):
            k.hop(COT, 0, y, zz, 7.6, .1, .06, vat=.01, chia=4) if z < 0 or y > 2 else [k.hop(COT, s * 2.25, y, zz, 3.1, .1, .06, vat=.01, chia=4) for s in (1, -1)]
    for s in (1, -1):
        for y in (1.82, 4.1):
            k.hop(COT, s * 3.84, y, -.8, .06, .1, 4.6, vat=.01, chia=4)
        for z in (1.5, -3.1):
            k.ong(COT, [(s * 3.8, 1.6, z), (s * 3.8, 4.6, z)], .095, 6)
    que(k, "#1b1511", 0, 2.72, 1.44, 1.34, 2.02, .02)
    for s in (1, -1):
        k.hop(COT, s * .7, 2.72, 1.53, .1, 2.1, .14, vat=.012)
        with k.tai(s * .65, 1.72, 1.55, ry=s * .35):  # hai cánh hé
            for q in range(3):
                k.hop("#6f573f", -s * (.1 + q * .205), .98, 0, .2, 1.92, .035, vat=.005, lech=.15)
            for y in (.35, 1.6):
                k.hop(COT, -s * .3, y, .03, .56, .08, .03, vat=.005)
    k.hop(COT, 0, 3.77, 1.53, 1.5, .12, .16, vat=.012).hop(COT, 0, 1.75, 1.53, 1.5, .1, .16, vat=.012)
    for s in (1, -1):  # cửa voóng: khung gỗ, chấn song, không kính
        x = s * 2.453
        que(k, "#1b1511", x, 3.1, 1.46, .9, .9, .02)
        for q in (1, -1):
            k.hop(COT, x + q * .46, 3.1, 1.53, .08, 1.0, .12, vat=.01).hop(COT, x, 3.1 + q * .46, 1.53, .86, .08, .12, vat=.01)
        for i in range(6):
            que(k, "#6f573f", x - .35 + i * .14, 3.1, 1.53, .035, .86, .035)
    for x in (-3.7, 3.7):  # cột hiên
        k.ong(COT, [(x, 1.7, 3), (x, 4.2, 3)], .085, 6)
    k.ong(COT, [(-3.95, 4.12, 3), (3.95, 4.12, 3)], .07, 6)
with k.chat("go-tron"):  # lan can tre
    for s in (1, -1):
        for y, r in ((2.42, .04), (2.12, .028), (1.86, .028)):
            k.ong(TRE, [(s * .85, y, 3.2), (s * 2.5, y + .01, 3.2), (s * 4.05, y, 3.2)], r, 5, lech=.1)
            k.ong(TRE, [(s * 4.0, y, 3.25), (s * 4.0, y, 1.5)], r, 5, lech=.1)
        for i in range(11):
            k.ong(TRE, [(s * (.9 + i * .31), 1.7, 3.2), (s * (.9 + i * .31), 2.42, 3.2)], .02 if i else .05, 5, lech=.15)
    for i in range(6):  # cầu thang
        k.hop(VAN, 0, .2 + i * .27, 4.55 - i * .24, 1.44, .055, .27, vat=.01, lech=.14)
    for s in (1, -1):
        k.hop(COT, .74 * s, .86, 3.92, .08, .16, 2.3, rx=.84, vat=.012)
# mái tranh: lớp trên phủ lớp dưới, mép xơ
W, D, H, R = 10.2, 8.6, 3.5, 6.2


def doc_mai(mat, u, t):
    X, Z = W / 2 * (1 - t) + R / 2 * t, D / 2 * (1 - t)
    a, b = [(u * X, Z), (X, -u * Z), (-u * X, -Z), (-X, u * Z)][mat]
    return np.array((a, 4.0 + H * t ** 1.1, b))


with k.chat("tranh"):
    lop = 7
    for i in range(lop):
        t0, t1 = i / lop, min(1, (i + 1.25) / lop)
        for mat in range(4):
            dai = (W, D, W, D)[mat] * (1 - t0) + (R, 0, R, 0)[mat] * t0
            n, X1 = max(4, int(dai / .2)), 0
            us = np.linspace(-1, 1, n + 1)
            xo = rng_uv.uniform(-.028, .012, n + 1) * (1 - np.abs(us) ** 8)
            V, C, U = [], [], []
            for r, (t, day_, sg) in enumerate(((t0, -.12, .3), (t0, .02, .8), (t0 + .3 / lop, .17, 1.0), (t1, .05, .75))):
                for u, x in zip(us, xo):
                    V.append(doc_mai(mat, u, max(0, t + (x if r < 2 else 0))) + (0, day_ + (x * 1.2 if r < 2 else 0), 0))
                    C.append(mau("#85714f") * sg * rng_uv.uniform(.78, 1.15))
                    U.append((u * dai / 2, (t + (0 if r else -.02)) * 5.6))
            L = n + 1
            Lx = max(1, n // 6)
            nh = [min(n, q * 6) if q < Lx else n for q in range(Lx + 1)]
            i1 = [r * L + q for r in (1, 3) for q in nh]
            k.them(V, [[r * L + j, r * L + j + 1, (r + 1) * L + j + 1, (r + 1) * L + j] for r in range(3) for j in range(n)], np.array(C), uv=U,
                   nhe=(np.array(V)[i1], [[j, j + 1, Lx + 2 + j, Lx + 1 + j] for j in range(Lx)], i1))
    k.them([doc_mai(m, u, 0) + (0, -.08, 0) for m in (0, 2) for u in (-1, 1)] + [doc_mai(m, u, .55) + (0, -.12, 0) for m in (0, 2) for u in (-1, 1)],
           [[4, 5, 1, 0], [6, 7, 3, 2], [5, 6, 2, 1], [7, 4, 0, 3], [7, 6, 5, 4]], "#3d3220")
    k.ong("#75634a", [(-3.35, 7.5, 0), (-1.5, 7.58, 0), (1.5, 7.58, 0), (3.35, 7.5, 0)], .24, 7)
    for sx in (1, -1):  # bó tranh phủ bốn góc mái
        for mat in (0, 2):
            k.ong("#7d6a4c", [doc_mai(mat, sx, t) + (0, .1, 0) for t in np.linspace(.0, 1, 7)], .12, 6)
with k.chat("go-tron"):
    for i in range(7):  # kẹp tre giữ nóc
        x = -2.7 + i * .9
        for z in (1, -1):
            k.ong(TRE, [(x, 7.95, -z * .12), (x + .1, 7.6, z * .24), (x + .2, 7.1, z * .72)], .024, 4)
    for s in (1, -1):  # khau cút trên nóc
        for z in (1, -1):
            k.ong(COT, [(3.15 * s, 7.2, -z * .3), (3.15 * s, 7.8, z * .15), (3.15 * s, 8.3, z * .5), (3.15 * s, 8.42, z * .28)], [.06, .06, .05, .025], 6)
    for r in range(3):  # đống củi
        for i in range(5 - r):
            zz = -1 + (i + r / 2) * .27
            k.ong("#6d5540", [(1.5 + rng_uv.uniform(0, .15), .13 + r * .22, zz), (2.9 - rng_uv.uniform(0, .15), .13 + r * .22, zz)], rng_uv.uniform(.1, .13), 6, lech=.25)
with k.chat("dat-nung"):
    k.tien("#6f4632", [(0, .22), (.25, .34), (.55, .38), (.78, .27), (.82, .25), (.86, .29)], 10, tam=(-2.4, .8))
    k.tien("#7f5a42", [(0, .16), (.2, .25), (.4, .24), (.5, .17), (.53, .19)], 10, tam=(-1.75, .4))
# lưng nhà
for x in (-1.9, 1.9):
    so_sau(k, x, 3.0, -3.12, .95, .8, "van", c=COT, canh=VAN, nguong=COT)
k.xong(ao=1.4, dam=.8)

# ===== NHÀ ỐNG: tầng trệt, một tầng lầu, mái =====
# Nhà phố Sài Gòn: tường quét sơn nước loang, cửa cuốn, cửa sổ sắt, đan bê tông thò ra ở mỗi sàn
SAN_BT, SAT_XANH = "#9c978b", "#3e5f5a"


def tang_nha(k, truoc):
    """Bốn bức tường một tầng 5 x 6,4 m, cửa sổ hông và sau như bản cũ. truoc: các lỗ cửa mặt tiền."""
    tuong(k, (-2.4, 2.9), (2.4, 2.9), 3, .2, lo=truoc, o="tuong")
    for a, b, lo in (((2.4, 2.9), (2.4, -3.3), [(3.7, 4.9, 1.05, 2.35)]), ((2.4, -3.3), (-2.4, -3.3), [(.6, 1.8, 1.05, 2.35), (3.0, 4.2, 1.05, 2.35)]), ((-2.4, -3.3), (-2.4, 2.9), [(1.3, 2.5, 1.05, 2.35)])):
        dat, ry = tuong(k, a, b, 3, .2, lo=lo, o="tuong", oc=1.1)
        for u0, u1, v0, v1 in lo:
            cua_so(k, *dat((u0 + u1) / 2, (v0 + v1) / 2), u1 - u0, v1 - v0, ry=ry, c="#6f7f7c", sang=.35, song=False)
            with k.chat("son"), k.chi("gan"), k.tai(*dat((u0 + u1) / 2, (v0 + v1) / 2, .11), ry=ry):  # khung bông sắt
                for i in range(7):
                    que(k, "#7a7f7b", -.51 + i * .17, 0, 0, .014, 1.3, .014)
                for y in (-.62, 0, .62):
                    que(k, "#7a7f7b", 0, y, 0, 1.2, .022, .012)
    with k.chat("be-tong"):
        k.hop(SAN_BT, 0, 3, -.2, 5.14, .16, 6.54, vat=.012, chia=1.4)


k = Khoi("nha-ong-tret")
k.mau_san = {"tuong": "#c9b98c"}
tang_nha(k, [(.225, 2.975, .16, 2.55), (3.42, 4.58, .16, 2.36)])
with k.chat("be-tong"):
    k.hop(SAN_BT, 0, .08, .1, 5.2, .16, 7, vat=.015, chia=1.4)
    for x, w in ((-2.38, .25), (.8, .43), (2.35, .3)):  # chân tường trát đá rửa
        k.hop("#827d74", x, .46, 3.0, w, .62, .05, vat=.008)
cua_cuon(k, -.8, .16, 2.92, 2.75, 2.39, c="#7f8886")
cua_di(k, 1.6, .16, 2.9, 1.16, 2.2, canh=2, c=SAT_XANH, chat="son", kinh=.55)
vai_soc(k, -2.5, 2.5, 10, lambda t: (2.86 - .5 * t ** 1.4, 3.03 + t * 1.22), "#4a7d74", "#d6cfbc", diem=.17)
mang_dien(k, .8, 1.75, 3.0, .26, .36)
with k.chat("nhua"):
    k.ong("#8f918b", [(2.42, .2, 3.04), (2.42, 2.95, 3.04)], .03, 6)
k.xong(ao=1.2, dam=.8)

k = Khoi("nha-ong-lau")
k.mau_san = {"tuong": "#c9b98c"}
k.bam_bui = .25  # xếp chồng: chân tầng trên không được ám đất
tang_nha(k, [(.6, 1.8, .11, 2.22), (2.73, 4.27, .78, 2.03)])
with k.o("tuong"), k.chat("voi"):
    for s in (1, -1):
        k.hop("#e4e2dc", 2.35 * s, 1.5, 3.05, .3, 2.88, .12, vat=.012, chia=1.4)
with k.chat("be-tong"):
    k.hop(SAN_BT, 0, .02, 3.45, 5.15, .18, 1.3, vat=.012, chia=1.3)
    k.hop(SAN_BT, 1.1, 2.24, 3.2, 1.95, .08, .42, vat=.012)  # ô văng
cua_di(k, -1.2, .11, 2.9, 1.2, 2.1, canh=2, c=SAT_XANH, chat="son", kinh=.6)
cua_so(k, 1.1, 1.405, 2.9, 1.54, 1.25, canh=3, c=SAT_XANH, sang=0)
may_lanh(k, -1.2, 2.3, 2.98)
with k.chat("son"):  # lan can sắt uốn
    LC = "#4a5452"
    k.hop(LC, 0, .95, 3.98, 5, .045, .06, vat=.01, chia=9).hop(LC, 0, .17, 3.98, 5, .025, .03, vat=.004, chia=9)
    for x in (-2.48, 0, 2.48):
        k.hop(LC, x, .53, 3.98, .035, .84, .035, vat=.004)
    for s in (1, -1):
        k.hop(LC, s * 2.48, .95, 3.5, .04, .045, 1.0, vat=.01)
        for i in range(6):
            que(k, LC, s * 2.48, .53, 3.1 + i * .15, .014, .82, .014)
    with k.chi("gan"):
        for i in range(20):  # song bụng bầu
            x = -2.36 + i * .2484
            k.ong(LC, [(x, .17, 3.98), (x, .32, 4.05), (x, .52, 4.06), (x, .75, 3.99), (x, .94, 3.98)], .011, 4)
with k.chat("dat-nung"):
    for s in (1, -1):
        k.tien("#8d5a42", [(.1, .11), (.32, .16), (.34, .175), (.38, .175)], 9, tam=(2.1 * s, 3.72))
la_cay(k, -2.1, .36, 3.72, 20, .46, .1)
hoa_giay(k, [(2.1, .36, 3.72, .12), (2.05, .7, 3.8, .2), (1.85, 1.0, 3.92, .24), (1.5, 1.0, 3.99, .2), (1.2, .85, 4.03, .17), (2.2, .7, 4.0, .2)], 90)
k.xong(ao=1.2, dam=.8)

k = Khoi("nha-ong-phoi")  # dây phơi quần áo ở ban công
with k.chat("thep"):
    k.ong("#9a9d9c", [(-1.6, 1.75, 3.95), (0, 1.71, 3.95), (1.6, 1.75, 3.95)], .012, 5)
AO = [(-.17, 0), (-.06, .02), (0, -.02), (.06, .02), (.17, 0), (.34, -.17), (.25, -.26), (.19, -.2), (.2, -.62), (-.2, -.62), (-.19, -.2), (-.25, -.26), (-.34, -.17)]
QUAN = [(-.17, 0), (.17, 0), (.2, -.3), (.21, -.6), (.035, -.6), (0, -.24), (-.035, -.6), (-.21, -.6), (-.2, -.3)]
KHAN = [(-.2, 0), (.2, 0), (.205, -.6), (-.195, -.62)]


def vai_treo(k, x, y, z, dang, c, hat):
    """Tấm vải treo: chia lưới trong hình bao rồi gấp nếp, dày 1 cm để thấy cả hai mặt."""
    P = np.array(dang)
    y1, y0 = P[:, 1].max(), P[:, 1].min()
    hang = np.linspace(y1 - .012, y0 + .004, 9)
    V, F, dem = [], [], []
    for yy in hang:  # cắt ngang hình bao ở từng độ cao: các đoạn [trái, phải]
        gd = []
        for a, b in zip(P, np.roll(P, -1, 0)):
            if (a[1] - yy) * (b[1] - yy) < 0:
                gd.append(a[0] + (b[0] - a[0]) * (yy - a[1]) / (b[1] - a[1]))
        gd = sorted(gd)
        dem.append((gd[0], gd[-1], gd[1:3] if len(gd) == 4 else None))
    m = 9
    for (a, b, ho), yy in zip(dem, hang):
        for i in range(m):
            u = i / (m - 1)
            xx = a + (b - a) * u
            if ho and yy < -.25:  # ống quần tách đôi
                xx = a + (ho[0] - a) * u * 2 if u < .5 else ho[1] + (b - ho[1]) * (u - .5) * 2 if u > .5 else (ho[0] + ho[1]) / 2
            V.append((xx, yy, .028 * math.sin(xx * 24 + hat) * min(1, (y1 - yy) * 3)))
    F = [[(r + 1) * m + i, (r + 1) * m + i + 1, r * m + i + 1, r * m + i] for r in range(len(hang) - 1) for i in range(m - 1)]
    V = np.array(V) + (x, y, z)
    k.them(V + (0, 0, .006), F, c); k.them(V - (0, 0, .006), [f[::-1] for f in F], mau(c) * .85)


for i, (c, d) in enumerate((("#8f3b34", AO), ("#d8d4ca", AO), ("#3f5f80", QUAN), ("#b99a55", KHAN), ("#6d7f6c", AO))):
    x = -1.0 + i * .5
    with k.chat("vai"):
        vai_treo(k, x, 1.69, 3.95, d, c, i * 1.7)
    with k.chat("thep"):
        if d is AO:  # móc áo
            k.ong("#9a9d9c", [(x, 1.735, 3.95), (x, 1.68, 3.95)], .005, 4)
        else:  # kẹp
            for s in (1, -1):
                k.hop("#a5604a", x + s * .14, 1.7, 3.95, .015, .06, .03, vat=.003)
k.xong(ao=.4, dam=.5, dat=False)

k = Khoi("nha-ong-mai")
k.mau_san = {"tuong": "#c9b98c"}
k.bam_bui = .25
with k.chat("be-tong"):
    k.hop(SAN_BT, 0, .1, 0, 5.24, .2, 7, vat=.012, chia=1.3)
    k.hop(SAN_BT, 0, .88, 3.35, 5.3, .08, .28, vat=.015, chia=2)
    for s in (1, -1):
        k.hop(SAN_BT, 2.52 * s, .6, 0, .2, .06, 6.6, vat=.012, chia=2)
    k.hop(SAN_BT, 0, .6, -3.38, 5.2, .06, .2, vat=.012, chia=2)
with k.chat("gach-san"):  # gạch tàu lát sân thượng
    k.hop("#8f5a48", 0, .205, 0, 4.9, .02, 6.55, vat=.004, chia=1.3)
with k.o("tuong"), k.chat("voi"):
    k.hop("#ffffff", 0, .52, 3.35, 5.2, .66, .16, vat=.012, chia=.9)
    for s in (1, -1):
        k.hop("#ffffff", 2.52 * s, .38, 0, .12, .4, 6.6, vat=.01, chia=1.2)
    k.hop("#ffffff", 0, .38, -3.38, 5.1, .4, .12, vat=.01, chia=1.2)
    # trán tường giật cấp, kiểu nhà phố thập niên 90
    X = [-1.0, -1.0, -.72, -.72, -.4, 0, .4, .72, .72, 1.0, 1.0]
    Y = [.9, 1.08, 1.08, 1.22, 1.33, 1.37, 1.33, 1.22, 1.08, 1.08, .9]
    V = [(x, y, 3.35 + d) for d in (.07, -.07) for x, y in zip(X, Y)]
    k.them(V, [list(range(11))[::-1], list(range(11, 22))] + [[j, j + 1, j + 12, j + 11] for j in range(10)], "#ffffff")
with k.chat("be-tong"):
    k.ong(SAN_BT, [(x * 1.02, y + .02, 3.35) for x, y in list(zip(X, Y))[2:9]], .05, 4)
    k.vanh(SAN_BT, 0, 1.12, 3.42, .13, .02, rx=math.pi / 2, canh=10)
    for s in (1, -1):  # trụ góc
        k.hop(SAN_BT, 2.45 * s, 1.0, 3.35, .24, .18, .26, vat=.015).tien(SAN_BT, [(1.08, .13), (1.12, .13), (1.2, .06), (1.3, .1), (1.42, .02)], 7, tam=(2.45 * s, 3.35))
bon_nuoc(k, 1.2, .2, -1.6)
with k.chat("nhua"):
    k.ong("#8d99a0", [(1.2, .72, -1.6), (1.2, .28, -1.6), (2.4, .28, -1.6), (2.4, .28, -3.2)], .025, 6)
with k.chat("thep"):  # ăng ten chảo cũ
    k.ong("#8d9092", [(-1.7, .2, -1), (-1.7, 1.95, -1)], .018, 6)
    k.ong("#8d9092", [(-1.7, 1.85, -1.4), (-1.7, 1.85, -.4)], .01, 4)
    for i in range(7):
        k.ong("#8d9092", [(-1.7 - (.42 - i * .035), 1.86, -1.38 + i * .15), (-1.7 + (.42 - i * .035), 1.86, -1.38 + i * .15)], .006, 4)
CHAU = ((-1.6, 2.2), (-.7, 2.4), (.4, 2.3), (1.6, 1.4))
with k.chat("nhua"):  # thùng xốp trồng rau
    for i, (x, z) in enumerate(CHAU):
        for a, b, w, d in ((0, .19, .64, .035), (0, -.19, .64, .035), (.3, 0, .035, .35), (-.3, 0, .035, .35)):
            k.hop(("#c9c7bd", "#8a5440")[i % 2], x + a, .37, z + b, w, .32, d, vat=.008)
with k.chat("dat"):
    for x, z in CHAU:
        k.hop("#4a382a", x, .46, z, .58, .05, .34, vat=.004)
for i, (x, z) in enumerate(CHAU):
    for dx in (-.17, .02, .19):
        la_cay(k, x + dx, .48, z, 9, (.2, .42)[i % 2], (.09, .05)[i % 2], "#456b2f", "#7f9f4a", 1.3, .4)
k.xong(ao=1, dam=.8)

# ===== TIỆM: vỏ (vào được) và mái =====
W, D, H = 9, 7, 3.2
for ten in ("tiem-vo-gach", "tiem-vo-go"):
    k = Khoi(ten)
    k.mau_san = {"tuong": "#c7b184"}
    with k.chat("be-tong"):
        k.hop("#96907f", 0, 0, 0, W + .3, .16, D + .3, vat=.015, chia=1.5)
    if "go" in ten:
        with k.chat("go"):
            k.hop("#8a6a4a", 0, .09, 0, W - .1, .04, D - .1, vat=.004, chia=.9)
    else:
        with k.chat("gach-bong"):  # gạch bông xi măng
            k.hop("#a8997f", 0, .09, 0, W - .1, .04, D - .1, vat=.004, chia=.9)
    X, Z = W / 2 - .12, D / 2
    for a, b, lo in (((X, Z), (X, -Z + .12), [(3.15, 4.65, 1.2, 2.4)]), ((X, -Z + .12), (-X, -Z + .12), []), ((-X, -Z + .12), (-X, Z), [(2.23, 3.73, 1.2, 2.4)])):
        dat, ry = tuong(k, a, b, H, .24, lo=lo, o="tuong", noi=bool(not lo), oc=.8)
        for u0, u1, v0, v1 in lo:
            p = dat((u0 + u1) / 2, (v0 + v1) / 2)
            cua_so(k, *p, 1.5, 1.2, ry=ry, canh=3, c="#5a4030", chat="go-tron", sang=0)
            with k.tai(*p, ry=ry):
                with k.chat("kinh"):
                    tam(k, KINH[0], 0, 0, -.055, 1.44, 1.14, math.pi)
                with k.chat("go-tron"):  # nẹp phía trong
                    for s in (1, -1):
                        k.hop("#5a4030", s * .8, 0, -.13, .1, 1.4, .03, vat=.005).hop("#5a4030", 0, s * .65, -.13, 1.5, .1, .03, vat=.005)
                    k.hop("#5a4030", 0, -.67, -.18, 1.74, .035, .12, vat=.006)
                with k.chat("be-tong"):
                    k.hop("#96907f", 0, .76, .22, 1.8, .07, .34, vat=.012)
    with k.chat("go-tron"):
        for s in (1, -1):  # chân tường ốp gỗ
            k.hop("#4e3526", s * (W / 2 - .265), .2, -.08, .03, .2, D - .4, vat=.008, chia=2.5)
            k.ong("#5b3a28", [(s * (W / 2 - .12), .2, D / 2 + .05), (s * (W / 2 - .12), 1.7, D / 2 + .05), (s * (W / 2 - .12), H, D / 2 + .05)], [.14, .15, .135], 8)
        k.hop("#4e3526", 0, .2, -D / 2 + .255, W - .5, .2, .03, vat=.008, chia=2.5)
        k.hop("#5b3a28", 0, 2.72, -D / 2 + .255, W - .5, .06, .035, vat=.008, chia=2.5)
    with k.chat("da"):
        for s in (1, -1):
            k.tien(DA_SAM, [(.06, .25), (.16, .26), (.24, .19), (.26, .17)], 9, tam=(s * (W / 2 - .12), D / 2 + .05))
    with k.chat("nhua"), k.chi("gan"):  # ổ điện, công tắc
        for x, y in ((-3.2, .55), (2.6, .55), (3.6, 1.35)):
            k.hop("#d5d1c5", x, y, -D / 2 + .247, .12, .085, .015, vat=.004)
    for x in (-2.3, 2.3):  # lưng nhà
        so_sau(k, x, 1.9, -D / 2, 1.2, 1.0, "van", c="#5a4030", canh="#4f6a5c")
    k.xong(ao=1.3, dam=.7)

k = Khoi("tiem-mai")
k.mau_san = {"mai": "#93503a", "mau": "#8b3f35"}
with k.chat("vua-min"):
    k.hop("#c9bea4", 0, H + .05, 0, W, .1, D, vat=.01, chia=1.5)
with k.chat("go-tron"):
    k.hop("#5b3a28", 0, H - .12, D / 2 + .02, W, .24, .16, vat=.015, chia=1.5)
    for i in range(23):  # đầu rui dưới mép mái
        for s in (1, -1):
            que(k, "#5b3a28", -4.62 + i * .42, H + .16, s * 3.85, .07, .09, .8, rx=s * .12)
    for i in range(16):
        for s in (1, -1):
            que(k, "#5b3a28", s * 4.8, H + .16, -3.3 + i * .44, .7, .09, .07, rz=-s * .12)
y = mai_ngoi(k, W + 1.2, D + 1.4, 2.0, 6.6, H + .2, up=.3, cot=.4, hang=8, o="mai", dau_dao=.4)
vai_soc(k, -4.5, 4.5, 12, lambda t: (H - .3 - .55 * t ** 1.3, D / 2 + .1 + t * 1.5), "#ffffff", "#d8d1be", o1="mau", diem=.22)
with k.chat("son"), k.o("goc"):
    for s in (1, -1):
        k.ong("#6f7471", [(4.4 * s, H - .85, D / 2 + 1.55), (4.4 * s, H - .45, D / 2 + .1)], .014, 5)
k.xong(ao=1.1, dam=.8, dat=False)

# ===== CỔNG LÀNG =====
# Cổng xây gạch vữa quét vôi vàng đã loang, vữa bong lộ gạch, câu đối đắp nổi
k = Khoi("cong-lang")
VOI_V, NAU_DO, VUA = "#c3a066", "#7d4736", "#8b8374"


def gio(k, c, x, y, z, w, d, bac):
    """Phào xây giật cấp: bac = [(cao, nhô)] từ dưới lên."""
    for h, nho in bac:
        k.hop(c, x, y + h / 2, z, w + nho * 2, h, d + nho * 2, vat=.012, chia=1.6)
        y += h


def nen_vom(k, c, r_x, y0, cao, tren, d):
    """Mảng tường trên vòm cuốn, có mặt bụng vòm."""
    a = np.linspace(0, math.pi, 17)
    P = np.c_[-r_x * np.cos(a), y0 + cao * np.sin(a) ** .8]
    n = len(P)
    for f in (1, -1):
        V = [(x, y, f * d / 2) for x, y in P] + [(x, tren, f * d / 2) for x, _ in P]
        k.them(V, [[j, j + 1, n + j + 1, n + j][::f] for j in range(n - 1)], c)
    k.them([(x, y, z) for z in (d / 2, -d / 2) for x, y in P], [[n + j, n + j + 1, j + 1, j] for j in range(n - 1)], mau(c) * .8)
    return P


for s in (1, -1):
    with k.tai(3.1 * s, 0, 0):
        with k.chat("da"):
            k.hop(DA, 0, .12, 0, 1.25, .24, 1.25, vat=.025, chia=9)
        with k.chat("voi"):
            gio(k, NAU_DO, 0, .24, 0, .9, .9, ((.26, .12), (.06, .08), (.05, .04)))
            k.hop(VOI_V, 0, 2.3, 0, .9, 3.5, .9, vat=.015, chia=.6)
            gio(k, NAU_DO, 0, 4.0, 0, .9, .9, ((.05, .04), (.06, .09), (.1, .15)))
        for f in (1, -1):
            with k.chat("voi"):  # khung câu đối đắp vữa
                for q in (1, -1):
                    k.hop(NAU_DO, q * .29, 2.3, .46 * f, .05, 3.0, .05, vat=.01, chia=9).hop(NAU_DO, 0, 2.3 + q * 1.48, .46 * f, .53, .05, .05, vat=.01)
                k.hop("#8a3a2c", 0, 2.3, .452 * f, .54, 2.94, .02, vat=.004, chia=.8)
            with k.chat("vang"), k.tai(0, 0, .464 * f, ry=0 if f > 0 else math.pi):
                for i in range(5):
                    y = 3.4 - i * .55
                    for dx, dy, w, h, r in ((0, .13, .3, .03, .07), (0, 0, .24, .028, .04), (0, 0, .032, .36, 0), (-.09, -.11, .028, .17, -.55), (.09, -.11, .032, .17, .55), ((-1) ** i * .11, .06, .028, .11, .25)):
                        que(k, "#ab8740", dx, y + dy, 0, w, h, .02, rz=r)
        with k.chat("voi"):  # trụ bên và búp sen
            gio(k, NAU_DO, 1.25 * s, 0, 0, .6, .6, ((.3, .06), (.05, .03)))
            k.hop(VOI_V, 1.25 * s, 1.4, 0, .6, 2.3, .6, vat=.015, chia=.8)
            gio(k, NAU_DO, 1.25 * s, 2.52, 0, .6, .6, ((.05, .04), (.09, .1)))
            k.tien("#a8705f", [(2.66, .15), (2.72, .19), (2.8, .13), (2.9, .24), (3.02, .26), (3.2, .17), (3.42, .015)], 9, tam=(1.25 * s, 0))
            for i in range(8):  # cánh sen úp
                a = i * TAU / 8
                k.la("#9a6656", (1.25 * s + math.sin(a) * .17, 2.8, math.cos(a) * .17), (math.sin(a) * .5, 1, math.cos(a) * .5), .32, .2, "#b98a78", .12, len_=(math.sin(a), 0, math.cos(a)), dot=3)
    gach_lo(k, 3.1 * s - .22, .95, .45, .34, .42, hat=s)
    gach_lo(k, 3.1 * s + .3, 3.75, .45, .2, .36, hat=s + 2)
    gach_lo(k, 4.35 * s, .8, .3, .36, .5, hat=s + 4)
    gach_lo(k, 3.1 * s, 1.3, -.45, .5, .6, ry=math.pi, hat=s + 1)
with k.chat("voi"):
    P = nen_vom(k, VOI_V, 2.66, 3.0, 1.25, 4.3, .5)
    for f in (.255, -.255):  # gờ viền vòm
        k.ong(NAU_DO, [(x * .985, y - .005, f) for x, y in P], .055, 4)
    k.hop(VOI_V, 0, 4.7, 0, 7.4, .9, .6, vat=.015, chia=1.0)
    for f in (1, -1):  # ô hộc đại tự và phào
        for x, w in ((0, 2.9), (-2.55, 1.6), (2.55, 1.6)):
            for q in (1, -1):
                k.hop(NAU_DO, x, 4.72 + q * .3, .31 * f, w, .05, .04, vat=.008, chia=9).hop(NAU_DO, x + q * (w / 2 - .02), 4.72, .31 * f, .05, .6, .04, vat=.008)
        for s in (1, -1):  # hoa dây đắp nổi hai ô bên
            t = np.linspace(0, 1, 13)
            for q in (1, -1):
                k.ong("#a88a5a", np.stack([s * 2.55 + q * (.08 + .55 * t), 4.72 + .15 * np.sin(t * 9) * (1 - t * .4), np.full(13, .312 * f)], 1), np.linspace(.03, .015, 13), 4)
            k.cau("#a88a5a", s * 2.55, 4.72, .31 * f, .1, .1, .03, 1)
    gio(k, NAU_DO, 0, 5.1, 0, 7.4, .6, ((.05, .05), (.06, .1)))
with k.chat("vang"):
    for f in (1, -1):
        with k.tai(0, 4.72, .31 * f, ry=0 if f > 0 else math.pi):
            for i in range(4):
                x = -1.02 + i * .68
                for dx, dy, w, h, r in ((0, .16, .4, .035, .06), (0, 0, .32, .032, .04), (0, 0, .038, .42, 0), (-.12, -.13, .032, .18, -.55), (.12, -.13, .036, .18, .55), ((-1) ** i * .14, .08, .03, .13, .25)):
                    que(k, "#ab8740", x + dx, dy, 0, w, h, .025, rz=r)
gach_lo(k, -1.75, 4.45, .3, .3, .26, hat=5)
y = mai_ngoi(k, 9.2, 2.8, 1.15, 6.4, 5.28, up=.55, cot=.3, hang=6, c1="#8e4a35", o="goc", dau_dao=.6, bo=VUA)
with k.chat("dat-nung"):
    k.hop(VUA, 0, y + .22, 0, 6.5, .14, .22, vat=.02, chia=2)
    k.cau("#a8813f", 0, y + .62, 0, .2, .2, .08, 2)
    for i in range(8):
        a = i * TAU / 8
        k.ong("#8f5334", [(math.sin(a + e * .15) * r, y + .62 + math.cos(a + e * .15) * r, 0) for e, r in enumerate((.18, .26, .34))], [.045, .028, .006], 4, det=.6)
    for s in (1, -1):
        t = np.linspace(0, 1, 20)
        P = np.stack([s * (.6 + t * 2.3), y + .36 + .12 * np.sin(t * 12) * (1 - t) + .4 * np.clip(t - .75, 0, 1) * 3 + .9 * np.clip(.12 - t, 0, 1), 0 * t], 1)
        r = .1 * (1.1 - t * .85)
        k.ong("#5f7a70", P, r, 5, c2="#8f8154")
        for i in range(1, 19):
            k.la("#8f5334", P[i] + (0, r[i] * .7, 0), (s * .5, 1, 0), .14, .1, "#a8894e", 0, len_=(0, 0, 1), dot=2)
        hx, hy = P[0][:2]
        k.ong("#5f7a70", [(hx + s * .04, hy, 0), (hx - s * .07, hy + .05, 0), (hx - s * .2, hy + .03, 0)], [.1, .12, .05], 6)
        for z in (.06, -.06):
            k.ong("#a8894e", [(hx, hy + .12, z), (hx + s * .12, hy + .27, z * 1.6), (hx + s * .26, hy + .3, z * 2)], [.025, .02, .006], 4)
            k.cau("#d8d0ba", hx - s * .1, hy + .11, z, .025, muc=0)
k.xong(ao=1.2, dam=.8)

xuat("nha-cua", 1.25)
