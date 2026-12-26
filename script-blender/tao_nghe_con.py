"""Tạo linh thú NGHÊ CON: tượng nghê đá đình làng Việt, có bộ xương và 3 động tác, rồi xuất sang trang xem.

Cách chạy: kéo file này thả vào  chay-script.bat.
Script ghi đè nghe-con trong  file-blender/  và  mo-hinh/  (dong-vat/linh-vat).
Hình viết theo trục của thu_vien (x ngang, y lên, z ra trước); xương và động tác theo trục Blender (mặt hướng -Y).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tao_dan_lang_que import HAI_BEN, Khoi, NhanVatThat, chuoi, cv, hai_ben, len_xuong, ma_mau, math, muot, np, pi, sin, tau, tv

# ===== BẢNG MÀU: đổi ở đây để ra chất đá khác =====
MAU = {"da": "#78726a", "sang": "#928b7c", "reu": "#5f6644", "khe": "#3b3833", "son": "#7c3b2c"}


def da_cu(V, nen=MAU["da"]):
    """Đá lâu năm: loang sẫm nhạt, rêu bám chỗ thấp, chỗ hay được xoa thì sáng."""
    C = ma_mau(nen) * cv.loang(V, .22, .16, .05)[:, None]
    r = np.clip(cv.loang(V, .13, 1.0) - 1.05 + .55 * len_xuong(.35, 0, V[:, 1]), 0, .55)[:, None]
    return C * (1 - r) + ma_mau(MAU["reu"]) * r


def xoan(k, tam, r, phai, len_tren, chieu=1, vong=1.45, day=.40, n=12):
    """Vân xoắn chạm nổi: hoa văn đặc trưng của nghê. Bắt đầu từ ngoài, cuộn vào tâm."""
    tam, phai, len_tren = (np.array(q, float) for q in (tam, phai, len_tren))
    phai /= np.linalg.norm(phai)
    len_tren -= phai * (len_tren @ phai)
    len_tren /= np.linalg.norm(len_tren)
    ngoai = np.cross(phai, len_tren)
    s = np.linspace(0, 1, n)
    goc, ban = chieu * s * vong * tau, r * (1 - .80 * s)
    P = tam + np.outer(ban * np.cos(goc), phai) + np.outer(ban * np.sin(goc), len_tren) + np.outer(-s * r * .30 * chieu, ngoai)
    k.ong(MAU["sang"], P, r * day * (1 - .30 * s) * np.clip(s * 5 + .25, 0, 1), 5)


def dung_hinh():
    k = Khoi("nghe-con")
    than = chuoi([("hong", None), ("nguc", lambda V: len_xuong(-.06, .10, V[:, 2])), ("dau", lambda V: len_xuong(.60, .70, V[:, 1]) * (V[:, 2] > -.05))])
    with k.chat("da-nhuom", co=.7):
        # Thân thon, ngực ưỡn, cổ to; đầu vuông, mõm rộng, mày và má nổi khối
        t = cv.loft([(.44, -.37, .05, .05, .06), (.45, -.29, .145, .12, .14), (.44, -.12, .150, .12, .135), (.46, .04, .175, .15, .165), (.52, .14, .175, .17, .18), (.62, .17, .150, .15, .155), (.72, .15, .15, .13, .14), (.78, .12, .11, .08, .08)], 20)
        d = cv.loft([(.82, .04, .10, .09, .10), (.85, .12, .19, .15, .16), (.86, .24, .215, .15, .17), (.83, .36, .195, .12, .145), (.80, .46, .175, .085, .125), (.785, .55, .160, .07, .115), (.775, .61, .125, .05, .085), (.77, .635, .06, .025, .04)], 22, vuong=2.5)
        ds = [t, d, *cv.doi(cv.bau((.105, .955, .375), (.085, .042, .070), (.2, .3, -.25))), *cv.doi(cv.bau((.165, .775, .36), (.075, .085, .105))),
              cv.bau((0, .865, .590), (.085, .045, .055)), *cv.doi(cv.bau((.060, .850, .600), (.045, .034, .040))), *cv.doi(cv.bau((.095, .50, .15), (.10, .13, .10)))]
        with k.theo(than):
            cv.hoa(k, ds, .012, 3800, [(.45, -.37), (.45, 0), (.62, .15), (.85, .2), (.78, .63)], muot=3, to=da_cu,
                   tao=[((.105, .895, .450), .050, -.022), ((.040, .845, .640), .018, -.016), ((0, .93, .47), (.03, .05, .05), -.012), ((0, .52, -.12), (.02, .2, .3), .010)]
                   + [((.15, .44, z), (.10, .12, .014), -.007) for z in (-.16, -.10, -.04, .02)])
        with k.theo("dau"):
            # Miệng ngậm: khe miệng cong, môi viền, hàng răng và bốn nanh
            u = np.linspace(-1, 1, 17)
            mieng = lambda y0, ra: [(.178 * sin(a * 1.32) / sin(1.32), y0 + .028 * a * a, .37 + (.265 + ra) * max(0, math.cos(a * 1.32)) ** .75) for a in u]
            k.ong(MAU["khe"], mieng(.735, .002), .017, 6)
            k.ong(MAU["sang"], mieng(.762, .008), .013, 6).ong(MAU["sang"], mieng(.708, .000), .013, 6)
            for x, y, z in mieng(.737, .012)[3:14]:
                k.hop(MAU["sang"], x, y, z, .022, .030, .012, ry=x * 5, vat=.004)
            for s, _ in HAI_BEN:
                k.ong(MAU["sang"], [(s * .108, .762, .600), (s * .112, .735, .612), (s * .118, .705, .606)], [.014, .012, .002], 6)
                xoan(k, (s * .150, 1.005, .385), .050, (s, .1, -.3), (0, 1, .2), s, 1.2, .42)  # mày cuộn
                xoan(k, (s * .222, .735, .330), .062, (0, .2, 1), (0, -1, 0), s, 1.3, .40)  # râu má
                xoan(k, (s * .205, .640, .250), .052, (0, .2, 1), (0, -1, 0), s, 1.2, .42)
                k.cau(MAU["son"], s * .040, .846, .640, .012, .010, .006, 1)
            for i in range(5):  # râu cằm
                x = (i - 2) * .034
                k.ong(MAU["sang"], [(x, .690, .565 - abs(x) * .6), (x * 1.1, .640, .580 - abs(x) * .6), (x * 1.2, .600 + abs(x) * .4, .550 - abs(x) * .6)], [.016, .014, .003], 6)
            # Ngọc trán và bờm: ba hàng vân xoắn
            k.cau(MAU["son"], 0, .985, .425, .030, .032, .020, 2)
            for z, bx, by, r, so, mo in ((.215, .222, .185, .072, 9, 112), (.090, .205, .190, .080, 8, 118), (-.020, .140, .150, .078, 5, 95)):
                for i in range(so):
                    a = math.radians(-mo + 2 * mo * i / (so - 1))
                    s = 1 if a >= 0 else -1
                    ra = np.array([sin(a), math.cos(a), 0])
                    xoan(k, (ra[0] * bx, .855 + ra[1] * by, z), r, ra, (math.cos(a) * s, -sin(a) * s, -.25), s)
        with k.theo(hai_ben("tai")):
            cv.tai(k, (.185, .955, .265), (.335, 1.015, .215), .115, huong=(.2, .2, 1), c=MAU["da"], c2=MAU["khe"], vong=.6, day=.016, sau=.3)
        for s, n in HAI_BEN:  # mắt lồi có con ngươi khoan lõm
            with k.theo(f"mat_{n}"), k.tai(s * .108, .895, .440, ry=s * .35):
                k.cau(MAU["sang"], 0, 0, 0, .046, .043, .040, 2)
                k.vanh(MAU["da"], 0, 0, .018, .043, .008, rx=pi / 2, canh=16, ngang=5)
                k.cau(MAU["khe"], 0, -.002, .0345, .016, .017, .008, 2)
        with k.theo("nguc"):  # vòng cổ hạt và lục lạc chạm liền khối
            for i in range(20):
                a = i * tau / 20
                k.cau(MAU["son"] if i % 5 == 0 else MAU["sang"], .178 * sin(a), .600 - .070 * math.cos(a), .155 + .180 * math.cos(a), .024, .024, .024, 1)
            k.cau(MAU["sang"], 0, .485, .350, .042, .044, .038, 2)
            k.hop(MAU["khe"], 0, .468, .384, .040, .008, .014, vat=.002)
        with k.theo("hong"):  # sống lưng: vây khum xếp dọc
            for i in range(7):
                z = -.02 - i * .050
                k.ong(MAU["sang"], [(0, .560 - i * .001, z + .02), (0, .600 - i * .002, z), (0, .606 - i * .003, z - .035)], [.030, .022, .004], 6, det=.6)
        # Chân: bắp cuộn vân lửa, khuỷu gọn, bàn chân to có ngón
        for s, n in HAI_BEN:
            for ten, x, z, sau in (("truoc", .15, .185, 0), ("sau", .165, -.215, 1)):
                with k.theo(f"chan_{ten}_{n}"):
                    if sau:
                        ds = [cv.loft([(.47, .02, .05, .06, .07), (.40, .01, .095, .13, .13), (.28, .01, .088, .11, .11), (.18, -.035, .058, .058, .062), (.10, -.035, .052, .055, .050), (.05, .0, .055, .06, .06)], 14)]
                    else:
                        ds = [cv.loft([(.46, .0, .05, .05, .05), (.40, .0, .085, .09, .09), (.28, -.005, .070, .070, .075), (.18, -.008, .056, .055, .060), (.10, .0, .054, .055, .055), (.05, .01, .055, .06, .06)], 14)]
                    ds += cv.ban_chan(0, .035, .070, 1.25)
                    with k.tai(s * x, 0, z):
                        cv.hoa(k, ds, .0095, 760, [(.45, 0), (0, 0)], muot=2, to=da_cu)
                        for i in range(4):
                            a = (i - 1.5) / 2
                            k.ong(MAU["khe"], [(a * .054, .034, .126 - .02 * a * a), (a * .056, .010, .134 - .02 * a * a)], [.010, .003], 5)
                        ngoai = .083 if sau else .072
                        xoan(k, (s * ngoai, .34, .0), .062 if sau else .050, (0, .3, 1), (0, 1, 0), s, 1.35, .36)
                        for j in range(3):  # đao lửa sau khuỷu
                            k.ong(MAU["sang"], [(s * .035, .22 - j * .045, -.055 - .02 * sau), (s * .038, .235 - j * .045, -.085 - .02 * sau), (s * .038, .265 - j * .045, -.105 - .02 * sau)], [.017, .014, .002], 5)
        # Đuôi: cán cong rồi xoè ba dải lửa cuộn
        k3 = [("duoi_1", [(0, .43, -.36), (0, .49, -.47), (0, .58, -.545)], [.060, .058, .056]), ("duoi_2", [(0, .56, -.535), (0, .70, -.590), (0, .84, -.560)], [.060, .075, .045])]
        for b, P, r in k3:
            with k.theo(b):
                k.ong(MAU["da"], P, r, 10)
        with k.theo("duoi_2"):
            for s, _ in HAI_BEN:
                xoan(k, (s * .080, .70, -.585), .082, (s, 0, -.3), (0, 1, 0), s, 1.35)
                xoan(k, (s * .055, .575, -.565), .058, (s, 0, -.3), (0, 1, 0), s, 1.2)
        with k.theo("duoi_3"):
            xoan(k, (0, .885, -.515), .110, (0, .1, -1), (0, 1, 0), 1, 1.35)
            for s, _ in HAI_BEN:
                k.ong(MAU["sang"], [(s * .035, .82, -.56), (s * .075, .92, -.59), (s * .060, 1.04, -.555), (s * .085, 1.10, -.52)], [.034, .036, .024, .003], 6)
            k.ong(MAU["sang"], [(0, .84, -.60), (0, .97, -.635), (0, 1.09, -.60), (0, 1.17, -.54)], [.034, .038, .026, .003], 6)
    return k


# ===== BỘ XƯƠNG =====
XUONG = {  # tên: (gốc, ngọn, xương cha)
    "goc": ((0, .05, 0), (0, .05, .15), None),
    "hong": ((0, .16, .42), (0, -.02, .44), "goc"),
    "nguc": ((0, -.02, .44), (0, -.16, .60), "hong"),
    "dau": ((0, -.14, .66), (0, -.20, 1.02), "nguc"),
    "duoi_1": ((0, .36, .43), (0, .53, .57), "hong"),
    "duoi_2": ((0, .53, .57), (0, .57, .82), "duoi_1"),
    "duoi_3": ((0, .57, .82), (0, .52, 1.0), "duoi_2"),
}
for s, ten in HAI_BEN:
    XUONG[f"chan_truoc_{ten}"] = ((s * .15, -.18, .38), (s * .15, -.20, .04), "nguc")
    XUONG[f"chan_sau_{ten}"] = ((s * .165, .21, .38), (s * .165, .20, .04), "hong")
    XUONG[f"tai_{ten}"] = ((s * .185, -.265, .955), (s * .335, -.215, 1.015), "dau")
    XUONG[f"mat_{ten}"] = ((s * .108, -.44, .895), (s * .108, -.44, .96), "dau")


# ===== DIỄN HOẠT =====
# Mỗi động tác đặt tư thế p tại thời điểm t (0 đến 1). Góc tính theo trục thế giới: x gật, y nghiêng, z xoay.
def dung_tho(p, t):
    h = sin(tau * t)
    p.gian("nguc", 1 + .025 * h, 1 + .02 * h)
    p.xoay("dau", .045 * sin(tau * t - .7), .05 * sin(tau * t), .06 * sin(tau * t))
    for i, b in enumerate(("duoi_1", "duoi_2", "duoi_3")):
        p.xoay(b, .05 * h, 0, .24 * sin(2 * tau * t - i * .7))
    for s, n in ((1, "T"), (-1, "P")):
        p.xoay(f"tai_{n}", 0, s * .13 * sin(tau * t - 1.1), 0)
        nham = max(0, 1 - abs(t - .62) / .035)  # chớp mắt
        p.gian(f"mat_{n}", 1, 1 - .92 * nham)


def chay(p, t):
    h = sin(tau * t)
    p.doi("goc", z=.07 * max(0, h))
    p.xoay("hong", .13 * sin(tau * t + .5))
    p.xoay("nguc", -.16 * sin(tau * t + .5))
    p.xoay("dau", .12 * sin(tau * t + .2) + .05)
    for n, le in (("T", 0), ("P", .5)):
        p.xoay(f"chan_truoc_{n}", .85 * sin(tau * t + le))
        p.xoay(f"chan_sau_{n}", .85 * sin(tau * t + pi + le))
    for i, b in enumerate(("duoi_1", "duoi_2", "duoi_3")):
        p.xoay(b, .30 * sin(tau * t - .8 - i * .6))
    for s, n in ((1, "T"), (-1, "P")):
        p.xoay(f"tai_{n}", 0, -s * (.35 + .40 * sin(tau * t - 1.2)), 0)


def an_mung(p, t):
    """Nhún lấy đà, nhảy xoay một vòng, đáp đất bẹp mình rồi lắc đuôi."""
    da = muot(0, .16, t) - muot(.16, .24, t)
    bay = min(1, max(0, (t - .22) / .33))
    cao = 4 * bay * (1 - bay)
    dap = muot(.54, .58, t) - muot(.58, .74, t)
    vui = muot(.70, .78, t) - muot(.92, 1, t)
    p.doi("goc", z=.45 * cao)
    p.gian("goc", 1 + .12 * da + .16 * dap - .07 * cao, 1 - .20 * da - .24 * dap + .10 * cao)
    p.xoay("goc", 0, 0, tau * muot(.24, .54, t))
    p.xoay("dau", -.30 * cao + .22 * da + .20 * dap, .16 * vui * sin(tau * t * 8))
    for n in "TP":
        p.xoay(f"chan_truoc_{n}", -.95 * cao)
        p.xoay(f"chan_sau_{n}", .85 * cao)
    for i, b in enumerate(("duoi_1", "duoi_2", "duoi_3")):
        tre = 4 * max(0, bay - .12 * (i + 1)) * (1 - bay)
        p.xoay(b, .40 * tre - .15 * dap, 0, .42 * vui * sin(tau * t * 8 - i * .8))
    for s, n in ((1, "T"), (-1, "P")):
        p.xoay(f"tai_{n}", 0, -s * (1.0 * cao * (1 if bay > .5 else .3) - .35 * dap), 0)
        p.gian(f"mat_{n}", 1, 1 - .85 * vui)  # híp mắt cười


if __name__ == "__main__":
    nv = NhanVatThat("Nghe con", "nghe-con/nghe-con", 1.06)
    nv.xuong = XUONG
    nv.nhap(dung_hinh(), giu=.70)
    nv.dung_xuong()
    nv.rig.name = "Bo xuong"
    nv.ghi("Dung tho", dung_tho, 72, 2)
    nv.ghi("Chay", chay, 14)
    nv.ghi("An mung", an_mung, 54)
    nv.luu()
