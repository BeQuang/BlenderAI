"""Tạo DÂN LÀNG QUÊ: 3 người và 4 con vật miền quê Việt Nam, mỗi nhân vật có bộ xương và 3 động tác.

Cách chạy: kéo file này thả vào  chay-script.bat.
Muốn dựng riêng vài nhân vật thì điền tên vào CHON bên dưới, ví dụ  CHON = ["trau", "vit"].
Chú ý: script ghi đè các file cùng tên trong  file-blender/  và  mo-hinh/  (nhan-vat/lang-que, dong-vat/lang-que).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo_dung_hinh import HAI_BEN, Bau, Matrix, NhanVat, Que, Vector, cong, cos, muot, np, pi, sin, tau

CHON = []  # để trống là dựng tất cả

# ===== BẢNG MÀU: đổi ở đây để ra bộ đồ khác =====
MAU_BAC = {"da": "#c98a5e", "ao": "#6b4a35", "quan": "#3b3a42", "toc": "#4a4542", "rau": "#8d8782", "khan1": "#f4efe4", "khan2": "#2b2a33"}
MAU_CO = {"da": "#f0be98", "ao": "#d9628a", "quan": "#25222c", "toc": "#211a1e", "dep": "#a4552f"}
MAU_BE = {"da": "#d99c6c", "ao": "#8a5a3a", "quan": "#3f5f86", "toc": "#241c1b", "sao": "#c9a24c"}
MAU_NON = {"la1": "#f0dfae", "la2": "#e6d197", "vien": "#b58a4a", "quai": "#c8385a"}
MAU_TRAU = {"long": "#5d5a63", "bung": "#8b8289", "mom": "#a08f92", "mong": "#2d2a2e", "sung1": "#3a3536", "sung2": "#b9a98f", "khoang": "#cfc6c2", "day": "#c79a55"}
MAU_GA = {"than": "#a8341c", "co1": "#c4481a", "co2": "#f6b22e", "yem": "#28221f", "canh": "#7c2416", "canh2": "#1f6a5e", "duoi1": "#123d3c", "duoi2": "#2a8a72", "mao": "#e02a2a", "mo": "#f2b63c", "chan": "#eaa733"}
MAU_VIT = {"long": "#fbf6e8", "long2": "#e9dfc8", "mo": "#f59a23", "chan": "#ee8420"}
MAU_CHO = {"long": "#d9943f", "lung": "#b86f28", "bung": "#fbe6c0", "mom": "#5a3a2a", "mui": "#211a1a", "vong": "#cf2f2f"}
MAU_MAT = {"trong": "#241814", "sang": "#ffffff", "ma": "#ff8a72", "mieng": "#7d2f28"}


# ===================================================================
#                               NGƯỜI
# ===================================================================
VAI, KHUYU, CO_TAY, LONG_TAY = (.155, .0, .875), (.265, .012, .715), (.355, -.015, .555), (.385, -.025, .502)
HANG, GOI, CO_CHAN = (.088, 0, .53), (.098, -.022, .31), (.10, .005, .085)


def ben(s, d):
    return (s * d[0], d[1], d[2])


def xuong_nguoi():
    x = {
        "goc": ((0, 0, 0), (0, 0, .15), None),
        "hong": ((0, 0, .54), (0, 0, .68), "goc"),
        "nguc": ((0, 0, .68), (0, 0, .92), "hong"),
        "dau": ((0, 0, .95), (0, 0, 1.40), "nguc"),
    }
    for s, n in HAI_BEN:
        x[f"bap_tay_{n}"] = (ben(s, VAI), ben(s, KHUYU), "nguc")
        x[f"cang_tay_{n}"] = (ben(s, KHUYU), ben(s, LONG_TAY), f"bap_tay_{n}")
        x[f"dui_{n}"] = (ben(s, HANG), ben(s, GOI), "hong")
        x[f"cang_chan_{n}"] = (ben(s, GOI), ben(s, CO_CHAN), f"dui_{n}")
        x[f"ban_chan_{n}"] = (ben(s, CO_CHAN), (s * .105, -.12, .03), f"cang_chan_{n}")
        x[f"mat_{n}"] = ((s * .092, -.21, 1.165), (s * .092, -.21, 1.24), "dau")
    return x


def dau_nguoi(nv, M, may, cuoi=.05, mi=False):
    da = M["da"]
    d = nv.dau = nv.hoa([
        Bau((0, .005, 1.225), (.245, .232, .245), "dau", da),
        Bau((0, -.035, 1.115), (.208, .188, .150), "dau", da),
        Bau((.243, .015, 1.165), (.034, .050, .064), "dau", da),
        Bau((-.243, .015, 1.165), (.034, .050, .064), "dau", da),
        Bau((0, -.236, 1.120), (.031, .034, .027), "dau", da),
    ], .014, 5, .42)
    nv.ong([(0, 0, .86), (0, 0, .95), (0, -.01, 1.03)], [.066, .062, .07], [(0, "nguc"), (.5, "nguc"), (.8, "dau")], da, "da")
    for s, n in HAI_BEN:
        b = f"mat_{n}"
        nv.dan(d, (s * .092, -1, 1.165), (.034, .047, .016), b, MAU_MAT["trong"])
        nv.dan(d, (s * .092 + .011, -1, 1.184), (.0125, .0145, .021), b, MAU_MAT["sang"], chi_tiet=2)
        nv.dan(d, (s * .092 - .011, -1, 1.146), (.006, .007, .020), b, MAU_MAT["sang"], chi_tiet=2)
        nv.dan(d, (s * .143, -1, 1.092), (.034, .022, .005), "dau", MAU_MAT["ma"], vl="da")
        if mi:  # hàng mi cong
            nv.net(d, [(s * (.092 + a), -1, 1.165 + b_) for a, b_ in ((-.032, .034), (-.012, .050), (.014, .050), (.036, .034), (.052, .036))],
                   [.004, .006, .007, .006, .002], b, M["toc"], noi=.012)
        nv.net(d, [(s * a, -1, z) for a, z in ((.056, 1.262), (.092, 1.266), (.130, 1.243))], [may * .7, may, may * .4], "dau", M["toc"], noi=.002)
    u = np.linspace(-1, 1, 9)
    nv.net(d, [(cuoi * x, -1, 1.052 + .017 * x * x) for x in u], [.003] + [.0062] * 7 + [.003], "dau", MAU_MAT["mieng"], noi=.001)
    return d


def ao(nv, mau, gau=.50, co=.068, xoe=1.0):
    """Thân áo: chồng các vòng bầu dục từ gấu lên cổ."""
    vong = [(gau, .172 * xoe, .142 * xoe), (gau + .05, .168, .138), (.63, .158, .130), (.70, .156, .128), (.78, .166, .128),
            (.85, .166, .118), (.895, .140, .100), (.925, .100, .082), (.955, co, co)]
    vong = [(gau + .035, .150, .120)] + vong  # mép gấu gấp vào trong
    return nv.ong([(0, 0, z) for z, _, _ in vong], [(a, b) for _, a, b in vong],
                  [(0, "hong"), (.30, "hong"), (.52, "nguc")], mau, canh=24, ngang=(1, 0, 0))


def tay_ao(nv, s, n, mau, het=1.0, r=(.076, .064, .070)):
    """Ống tay áo từ vai; het=1 dài tới cổ tay, .5 tới khuỷu."""
    a, b, c = (np.array(ben(s, x)) for x in (VAI, KHUYU, CO_TAY))
    goc = a + (-s * .05, 0, .028)
    d = cong([goc, a, (a + b) / 2, b, (b + c) / 2, c], 21)
    d = d[: max(6, int(round(21 * (.25 + .75 * het))))]
    k = len(d)
    ban = [float(np.interp(i / 20, (0, .1, .55, 1), (r[0] * .75, r[0], r[1], r[2]))) for i in range(k)]
    L = 20 / (k - 1)
    moc = [(0, "nguc"), (.07 * L, "nguc"), (.24 * L, f"bap_tay_{n}")]
    if het > .55:
        moc += [(.50 * L, f"bap_tay_{n}"), (.68 * L, f"cang_tay_{n}")]
    nv.ong(d, ban, moc, mau, canh=14, mep=.010)
    return d[-1], ban[-1], np.array(d[-1]) - d[-2]


def tay_da(nv, s, n, da, nam=True, tu_khuyu=True):
    a, b, c = (np.array(ben(s, x)) for x in (VAI, KHUYU, CO_TAY))
    d = cong([a, (a + b) / 2, b, (b + c) / 2, c], 15)
    nv.ong(d, [.050] * 4 + [.046] * 7 + [.040, .037, .035, .034], [(0, f"bap_tay_{n}"), (.42, f"bap_tay_{n}"), (.60, f"cang_tay_{n}")], da, "da", 12)
    # Bàn tay: lòng tay, bốn ngón, ngón cái
    x = f"cang_tay_{n}"
    doc = np.array(ben(s, LONG_TAY)) - c
    doc /= np.linalg.norm(doc)
    truoc = np.array((0, -1.0, 0)) - doc * -doc[1]
    truoc /= np.linalg.norm(truoc)
    trong = np.cross(doc, truoc) * s
    if trong[0] * s > 0:
        trong = -trong
    tam = c + doc * .050
    ds = [Que(c, tam, .031, .040, x, da), Bau(tam, (.040, .044, .044), x, da)]
    for i, k in enumerate((-1.5, -.5, .5, 1.5)):
        g = tam + truoc * k * .021 + doc * .022
        dai = (.040, .050, .050, .042)[i]
        if nam:
            g2 = g + doc * .026
            ds += [Que(g, g2, .0145, .0145, x, da), Que(g2, g2 + trong * .036 - doc * .012, .0145, .013, x, da)]
        else:
            ds += [Que(g, g + doc * dai + truoc * k * .007, .0145, .012, x, da)]
    ds += [Que(tam + truoc * .025, tam + truoc * .056 + doc * .014 + trong * .012, .016, .014, x, da)]
    nv.hoa(ds, .0065, 3, .30)


def chan_nguoi(nv, s, n, M, ong_quan=1.0, dep=None):
    """ong_quan=1 dài tới mắt cá, .5 tới gối. Dưới ống quần là chân trần."""
    da = M["da"]
    h, g, c = (np.array(ben(s, x)) for x in (HANG, GOI, CO_CHAN))
    dui, cang, ban = f"dui_{n}", f"cang_chan_{n}", f"ban_chan_{n}"
    d = cong([h, (h + g) / 2, g, (g + c) / 2, c], 21)
    k = max(8, int(round(21 * ong_quan)))
    L = 20 / (k - 1)
    ban_kinh = [float(np.interp(i / 20, (0, .3, .55, 1), (.070, .080, .076, .082))) for i in range(k)]
    moc = [(0, "hong"), (.14 * L, dui), (.38 * L, dui)] + ([(.60 * L, cang)] if ong_quan > .6 else [])
    nv.ong(d[:k], ban_kinh, moc, M["quan"], canh=14, mep=.012)
    if ong_quan < .9:
        nv.ong(d[6:], [.052] * 6 + [.055, .057, .054, .050, .046, .042, .039, .038, .038], [(0, dui), (.12, dui), (.42, cang)], da, "da", 12)
        # vòng gấu xắn
        t = np.array(d[k - 1]) - d[k - 2]
        t /= np.linalg.norm(t)
        nv.ong([d[k - 1] - t * .034, d[k - 1] - t * .026, d[k - 1] - t * .006, d[k - 1] + t * .004], [.078, .092, .092, .076],
               cang if ong_quan > .6 else dui, M.get("xan", M["quan"]), canh=14)
    x, y = c[0], c[1]
    cao = .022 if dep else 0
    ds = [Que((x, y, .105), (x, y - .005, .055 + cao), .036, .040, ban, da), Bau((x, y - .055, .034 + cao), (.043, .085, .034), ban, da)]
    for i in range(5):
        ds.append(Bau((x + s * (i - 2) * -.0175, y - .132 + (.0, .003, .008, .015, .024)[i], .020 + cao),
                      (.0145 if i == 0 else .0095, .022, .015), ban, da))
    nv.hoa(ds, .0052, 3, .15)
    if dep:
        d = [(x, y - .052, .0), (x, y - .052, .006), (x, y - .052, .022), (x, y - .052, .025)]
        nv.ong(d, [(.050, .108), (.054, .112), (.054, .112), (.050, .108)], ban, dep, canh=20, ngang=(1, 0, 0))
        for k in (1, -1):
            nv.ong(cong([(x, y - .112, .052), (x + k * .026, y - .085, .078), (x + k * .046, y - .03, .040)], 7), .0075, ban, "#e9c65a", canh=6)


def non_la(nv, M=Matrix(), xuong="dau", r=.385, cao=.285, quai=True):
    """Nón lá: chóp nhọn, vành tre từng vòng, quai lụa."""
    so = 15
    ngoai = [(0, 0, cao * (1 - i / so)) for i in range(so + 1)]
    ban = [max(.003, r * i / so) for i in range(so + 1)]
    trong = [(0, 0, -.004), (0, 0, cao * .30), (0, 0, cao * .88)]
    nv.ong(ngoai + trong, ban + [r * .97, r * .62, .01], xuong,
           lambda i, j: MAU_NON["vien"] if i == so - 1 or i == so else MAU_NON["la1"] if i % 2 else MAU_NON["la2"], canh=36, ngang=(1, 0, 0), doi=M)
    nv.ong([(r * cos(a), r * sin(a), 0) for a in np.linspace(0, tau, 41)], .0075, xuong, MAU_NON["vien"], canh=6, doi=M)
    nv.cau(M @ Vector((0, 0, cao)), (.010, .010, .012), xuong, MAU_NON["vien"], "vai", chi_tiet=2)


def quai_non(nv, z=1.33):
    d = cong([(.262, -.02, z), (.258, -.055, 1.17), (.185, -.095, 1.03), (.0, -.125, .955), (-.185, -.095, 1.03), (-.258, -.055, 1.17), (-.262, -.02, z)], 25)
    nv.ong(d, [(.014, .005)] * 25, "dau", MAU_NON["quai"], canh=6, ngang=(0, -1, .01))


# ----- Động tác chung của người -----
def tho(p, t, tay=(1, 1)):
    h = sin(tau * t)
    p.gian("nguc", 1 + .018 * h, 1 + .014 * h)
    p.xoay("dau", .03 * sin(tau * t - .7), .035 * h, .05 * h)
    chop_mat(p, t)
    for (s, n), co_ in zip(HAI_BEN, tay):
        if co_:
            p.xoay(f"bap_tay_{n}", -.05, s * (.27 + .025 * h))
            p.xoay(f"cang_tay_{n}", -.22, s * .10)


def chop_mat(p, t, luc=(.62,)):
    dong = max(max(0, 1 - abs(t - x) / .035) for x in luc)
    for _, n in HAI_BEN:
        p.gian(f"mat_{n}", 1, 1 - .92 * dong)


def buoc_di(p, t, sai=.115, tay=(1, 1), nhun=.016):
    p.doi("goc", z=-.014 + nhun * cos(2 * tau * t + .6))
    p.xoay("hong", .05, .035 * sin(tau * t), .09 * cos(tau * t))
    p.xoay("nguc", .02, -.04 * sin(tau * t), -.16 * cos(tau * t))
    p.xoay("dau", -.05 + .02 * sin(2 * tau * t), 0, .07 * cos(tau * t))
    for (s, n), le, co_ in zip(HAI_BEN, (0, .5), tay):
        f = (t + le) % 1
        if f < .5:  # chân trụ, trượt về sau
            y, z, g = -sai + 4 * sai * f, 0, -.30 * (1 - muot(0, .10, f)) + .45 * muot(.36, .5, f)
        else:       # chân bước tới
            k = (f - .5) * 2
            y, z, g = sai - 2 * sai * muot(0, 1, k), .075 * sin(pi * k), .45 * (1 - muot(0, .45, k)) - .30 * muot(.55, 1, k)
        c = ben(s, CO_CHAN)
        p.voi(f"dui_{n}", f"cang_chan_{n}", (c[0], c[1] + y, c[2] + z + .06 * max(0, g)), (0, -1, 0))
        p.huong(f"ban_chan_{n}", g)
        if co_:
            p.xoay(f"bap_tay_{n}", .60 * cos(tau * (t + le)), s * .24)
            p.xoay(f"cang_tay_{n}", -.35 - .15 * cos(tau * (t + le)), s * .08)


def nam_que(diem, doc, phu, goc=(0, 0, 0), doc0=(0, 0, 1), phu0=(0, 1, 0)):
    """Phép biến đổi đưa một vật cầm tay (gốc, trục dọc, trục phụ lúc nghỉ) tới chỗ mới."""
    def khung(a, b):
        a = Vector(a).normalized()
        b = Vector(b)
        b = (b - a * b.dot(a)).normalized()
        return Matrix((a, b, a.cross(b))).transposed()
    R = khung(doc, phu) @ khung(doc0, phu0).inverted()
    return Matrix.Translation(diem) @ R.to_4x4() @ Matrix.Translation(-Vector(goc))


# ----- Bác nông dân -----
def bac_nong_dan():
    M = MAU_BAC
    nv = NhanVat("Bac nong dan", "dan-lang-que/bac-nong-dan", 1.08)
    d = dau_nguoi(nv, M, .012, .045)
    nv.hoa([Bau((0, .040, 1.245), (.250, .222, .240), "dau", M["toc"]), Bau((0, .13, 1.12), (.195, .125, .12), "dau", M["toc"])], .015, 4, .35, vl="vai")
    for s in (1, -1):  # ria mép và chòm râu
        nv.net(d, [(s * a, -1, z) for a, z in ((.006, 1.088), (.035, 1.086), (.066, 1.070), (.088, 1.046))], [.010, .014, .011, .003], "dau", M["rau"], vl="vai", noi=.003, canh=8)
        nv.net(d, [(s * a, -1, z) for a, z in ((.158, 1.205), (.172, 1.196), (.184, 1.184))], .0022, "dau", "#a5673f")
    nv.ong(cong([(0, -.165, 1.022), (0, -.182, .985), (0, -.186, .935)], 7), [.030, .033, .031, .026, .019, .011, .003], "dau", M["rau"], canh=10)
    non_la(nv, Matrix.Translation((0, .035, 1.345)) @ Matrix.Rotation(-.16, 4, "X"))
    a = ao(nv, M["ao"], .49)
    nv.net(a, [(0, -1, z) for z in np.linspace(.51, .90, 10)], .0055, [(0, "hong"), (.35, "hong"), (.62, "nguc")], "#4f3526", vl="vai", noi=.001)
    for z in (.56, .65, .74, .83):
        nv.dan(a, (.016, -1, z), (.010, .010, .006), "hong" if z < .64 else "nguc", "#d8c7a4", chi_tiet=2)
    nv.cau((0, 0, .53), (.146, .116, .085), "hong", M["quan"], "vai")
    for s, n in HAI_BEN:
        e, r, h = tay_ao(nv, s, n, M["ao"], .50)
        h = h / np.linalg.norm(h)  # tay áo xắn
        nv.ong([e - h * .030, e - h * .022, e - h * .002, e + h * .006], [r, r + .013, r + .013, r - .004], f"bap_tay_{n}", "#7d5a42", canh=14)
        tay_da(nv, s, n, M["da"])
        chan_nguoi(nv, s, n, {**M, "xan": "#4c4b55"}, .66)
    # Khăn rằn: quấn cổ, thả hai đầu trước ngực
    ran = lambda i, j: M["khan2"] if i % 2 and j % 2 else "#8a868c" if i % 2 or j % 2 else M["khan1"]
    nv.ong([(.108 * sin(g), .005 - .098 * cos(g), .950 - .016 * cos(g)) for g in np.linspace(0, tau, 45)], (((.036, .026),) * 45), "nguc", ran, canh=12)
    for s, z in ((1, .70), (-1, .745)):
        nv.ong(cong([(s * .030, -.105, .945), (s * .050, -.138, .88), (s * .062, -.152, .80), (s * .068, -.152, z)], 17),
               [(.020, .016)] + [(.022 + .014 * min(1, i / 6), .009) for i in range(16)], "nguc", ran, canh=12, ngang=(1, 0, 0))
    # Cuốc: lúc nghỉ đứng thẳng, lưỡi ở dưới
    nv.ong([(-.5, 0, z) for z in np.linspace(0, 1.12, 6)], [.0165, .016, .015, .015, .015, .016], "cuoc", ("#8f6234", "#c0905a"), canh=10)
    nv.cau((-.5, 0, .034), (.030, .034, .032), "cuoc", "#4a4d55", "bong")
    nv.ong([(-.5, y, z) for y, z in ((.015, .034), (.06, .031), (.13, .022), (.215, .004))], [(.040, .013), (.066, .010), (.076, .008), (.080, .0025)],
           "cuoc", lambda i, j: "#5b6069" if i < 2 else "#b9c0c8", "bong", canh=14, ngang=(1, 0, 0))
    nv.xuong = {**xuong_nguoi(), "cuoc": ((-.5, 0, 0), (-.5, 0, .4), "goc")}
    nv.dung_xuong()
    goc = (-.5, 0, 0)

    def vac(p):
        """Cuốc gác vai phải, lưỡi ở sau lưng."""
        tua, doc = Vector((-.150, .02, .962)), Vector((-.06, -.80, -.42)).normalized()
        m = p.bien("nguc") @ nam_que(tua - doc * .52, doc, (0, -.2, -1), goc)
        p.dat("cuoc", m)
        p.voi("bap_tay_P", "cang_tay_P", m @ Vector((-.5, 0, .845)), (-.7, .3, -1))

    def dung(p, t):
        tho(p, t, (1, 0))
        vac(p)

    def di(p, t):
        buoc_di(p, t, tay=(1, 0))
        vac(p)

    def cuoc(p, t):
        # nhấc cuốc lên cao, bổ xuống, kéo đất về
        len_ = muot(.05, .42, t) - muot(.46, .60, t)
        cham = muot(.52, .60, t) - muot(.78, 1, t)
        keo = muot(.62, .80, t) - muot(.84, 1, t)
        p.doi("goc", y=.02 * cham, z=-.045 - .035 * cham)
        p.xoay("hong", .16 + .20 * cham - .14 * len_)
        p.xoay("nguc", .12 + .16 * cham - .18 * len_, 0, -.10)
        p.xoay("dau", -.05 - .12 * cham + .02 * len_)
        for s, n in HAI_BEN:
            c = ben(s, CO_CHAN)
            p.voi(f"dui_{n}", f"cang_chan_{n}", (c[0] * 1.35, c[1] + (-.09 if s > 0 else .08), c[2]), (s * .25, -1, 0))
            p.huong(f"ban_chan_{n}", 0, 0, s * .2)
        thap, cao = Vector((-.01, -.80 + .09 * keo, .035)), Vector((-.03, -.62, 1.52))
        E = thap.lerp(cao, len_)
        E.y -= .16 * sin(pi * len_)
        E.z += .16 * (1 - cham) * (1 - len_)
        tay_ = Vector((-.02, -.30, .60)).lerp(Vector((-.02, -.30, .98)), len_)
        doc = (tay_ - E).normalized()
        m = nam_que(E, doc, (0, .55, -1), goc)
        p.dat("cuoc", m)
        k = (tay_ - E).length
        p.voi("bap_tay_P", "cang_tay_P", m @ Vector((-.5, 0, k - .10)), (-1, .3, -.6))
        p.voi("bap_tay_T", "cang_tay_T", m @ Vector((-.5, 0, k + .08)), (1, .3, -.6))
        chop_mat(p, t, (.56,))

    nv.ghi("Dung tho", dung, 72, 2)
    nv.ghi("Di bo", di, 28)
    nv.ghi("Cuoc dat", cuoc, 48)
    nv.luu()


# ----- Cô gái gánh hàng -----
def co_gai_ganh_hang():
    M = MAU_CO
    nv = NhanVat("Co gai ganh hang", "dan-lang-que/co-gai-ganh-hang", 1.04)
    d = dau_nguoi(nv, M, .006, .036, mi=True)
    nv.dan(d, (0, -1, 1.046), (.018, .009, .006), "dau", "#d8495a", vl="da", chi_tiet=2)
    # Tóc: chỏm, mái rẽ hai bên, tóc dài sau lưng
    nv.hoa([Bau((0, .035, 1.238), (.262, .236, .250), "dau", M["toc"]), Bau((0, .12, 1.10), (.215, .135, .15), "dau", M["toc"])], .015, 4, .35, vl="vai")
    for s in (1, -1):
        nv.ong(cong([(s * .015, -.205, 1.405), (s * .125, -.238, 1.325), (s * .215, -.165, 1.225), (s * .243, -.085, 1.08), (s * .222, -.055, .97)], 13),
               [(.020, .014), (.040, .020), (.052, .024), (.056, .026), (.052, .026), (.046, .025), (.041, .024), (.036, .022), (.031, .020), (.026, .017), (.020, .014), (.012, .009), (.003, .003)],
               "dau", M["toc"], canh=10, ngang=(0, -.6, 1))
    nv.ong(cong([(0, .16, 1.18), (0, .205, 1.02), (0, .175, .88), (0, .165, .74), (0, .17, .60)], 15),
           [(.15, .06), (.165, .062), (.160, .060), (.150, .056), (.135, .052), (.125, .048), (.118, .046), (.112, .044), (.106, .042), (.10, .040), (.092, .036), (.080, .032), (.062, .026), (.038, .018), (.006, .005)],
           [(0, "dau"), (.28, "dau"), (.50, "toc_1"), (.68, "toc_1"), (.90, "toc_2")], M["toc"], canh=16, ngang=(1, 0, 0))
    nv.ong([(.082 * cos(g), .168 + .050 * sin(g), .80) for g in np.linspace(0, tau, 21)], .010, "toc_1", MAU_NON["quai"], canh=6)
    non_la(nv, Matrix.Translation((0, .035, 1.352)) @ Matrix.Rotation(-.17, 4, "X"))
    quai_non(nv)
    # Áo bà ba: thân ôm, cúc giữa, hai túi trước
    a = ao(nv, M["ao"], .455, xoe=1.06)
    nv.net(a, [(0, -1, z) for z in np.linspace(.475, .90, 11)], .005, [(0, "hong"), (.42, "hong"), (.65, "nguc")], "#b8436c", vl="vai", noi=.001)
    for z in (.53, .60, .67, .74, .81, .88):
        nv.dan(a, (0, -1, z), (.0095, .0095, .009), "hong" if z < .66 else "nguc", "#fff0e2", chi_tiet=2)
    for s in (1, -1):
        nv.net(a, [(s * x, -1, z) for x, z in ((.045, .585), (.045, .515), (.115, .515), (.115, .585), (.045, .585))], .0045, "hong", "#b8436c", vl="vai", noi=.001)
    nv.ong([(.071 * sin(g), -.071 * cos(g), .950 - .010 * cos(g)) for g in np.linspace(0, tau, 25)], .009, "nguc", "#b8436c", canh=6)
    nv.cau((0, 0, .53), (.146, .116, .085), "hong", M["quan"], "vai")
    for s, n in HAI_BEN:
        tay_ao(nv, s, n, M["ao"], .93, (.070, .056, .070))
        tay_da(nv, s, n, M["da"], nam=s < 0)
        chan_nguoi(nv, s, n, M, 1.0, M["dep"])
    # Quang gánh: đòn tre trên vai phải, hai thúng treo bốn dây
    huong = np.array((-.30, -.955, 0))
    giua = np.array((-.150, .0, .972))
    dau_don = {k: giua + huong * k * .66 + (0, 0, -.035) for k in (1, -1)}
    don = cong([dau_don[-1], giua + huong * -.33 + (0, 0, -.006), giua, giua + huong * .33 + (0, 0, -.006), dau_don[1]], 21)
    nv.ong(don, [(.024 - .008 * abs(i - 10) / 10, .013) for i in range(21)], "don", lambda i, j: "#9c7a35" if i in (4, 9, 15) else "#cfa850", canh=8, ngang=(-.955, .30, 0))
    for k, x in ((1, "thung_truoc"), (-1, "thung_sau")):
        q = dau_don[k] - huong * k * .025
        day = np.array((q[0], q[1], .235))
        for i in range(4):
            g = i * tau / 4 + .5
            nv.ong([q + (0, 0, .018), q + (0, 0, -.03), day + (.178 * cos(g), .178 * sin(g), .115), day + (.10 * cos(g), .10 * sin(g), -.006)], .0052, x, "#a98549", canh=5)
        vong = [(0, .105), (.012, .125), (.045, .158), (.080, .176), (.108, .184), (.120, .192), (.132, .184), (.120, .172), (.075, .150)]
        nv.ong([day + (0, 0, z) for z, _ in vong], [r for _, r in vong], x,
               lambda i, j: "#8a6230" if i in (4, 5) else "#d8ae62" if (i + j) % 2 else "#b98a45", canh=28, ngang=(1, 0, 0))
        rnd = np.random.default_rng(3 + k)
        if k == 1:  # thúng trước: cà chua, bắp cải, hành
            for gx, gy, r, m in ((-.075, -.05, .062, "#d93a26"), (.055, -.085, .058, "#e2492b"), (-.02, -.125, .050, "#d93a26"), (.115, .005, .052, "#ef7a2b")):
                nv.cau(day + (gx, gy, .135), (r, r, r * .85), x, m, "bong")
                nv.cau(day + (gx, gy, .135 + r * .84), (.018, .018, .006), x, "#4c8a35", "vai", chi_tiet=2)
            nv.cau(day + (.0, .065, .150), (.082, .082, .074), x, "#a9cf6a", "vai")
            for i in range(6):
                g = i * tau / 6
                nv.cau(day + (.070 * cos(g), .065 + .070 * sin(g), .140), (.050, .018, .055), x, "#6fae46" if i % 2 else "#86bf56", "vai", (.35, 0, g + pi / 2), 2)
        else:  # thúng sau: xoài và sen
            for i in range(8):
                g, r = i * tau / 7, .098 if i < 7 else 0
                nv.cau(day + (r * cos(g), r * sin(g), .138 + (.035 if i == 7 else 0)), (.058, .042, .040), x, "#f2b430" if i % 3 else "#b9c545", "bong", (0, .2, rnd.uniform(0, 3)))
    x = xuong_nguoi()
    x["toc_1"] = ((0, .18, .94), (0, .165, .77), "dau")
    x["toc_2"] = ((0, .165, .77), (0, .17, .60), "toc_1")
    x["don"] = (tuple(giua), tuple(giua + (0, 0, .15)), "goc")
    x["thung_truoc"] = (tuple(dau_don[1]), tuple(dau_don[1] - (0, 0, .5)), "don")
    x["thung_sau"] = (tuple(dau_don[-1]), tuple(dau_don[-1] - (0, 0, .5)), "don")
    nv.xuong = x
    nv.dung_xuong()

    def ganh(p, lac, nhun=0):
        v = p.bien("nguc") @ Vector(giua)
        p.dat("don", Matrix.Translation(v - Vector(giua) + Vector((0, 0, nhun))))
        p.xoay("thung_truoc", lac, lac * .4)
        p.xoay("thung_sau", -lac * .8, lac * .4)
        p.voi("bap_tay_P", "cang_tay_P", p.bien("don") @ Vector(giua + huong * .27 + (0, 0, -.012)), (-.8, .2, -1))

    def toc(p, t, bien=.05):
        p.xoay("toc_1", bien * sin(tau * t - .8), 0, bien * .6 * sin(tau * t))
        p.xoay("toc_2", bien * 1.5 * sin(tau * t - 1.6), 0, bien * sin(tau * t - .8))

    def dung(p, t):
        tho(p, t, (1, 0))
        toc(p, t)
        ganh(p, .02 * sin(tau * t))

    def di(p, t):
        buoc_di(p, t, .095, (1, 0), .020)
        toc(p, 2 * t % 1, .07)
        ganh(p, .07 * sin(tau * t), .012 * cos(2 * tau * t - .5))

    def vay(p, t):
        tho(p, t, (0, 0))
        toc(p, t)
        gio = muot(0, .16, t) - muot(.84, 1, t)
        ganh(p, .02 * sin(tau * t))
        p.xoay("dau", .03, .13 * gio, .16 * gio)
        nghi_ = Vector(ben(1, LONG_TAY)) + Vector((-.10, -.05, -.01))
        cao = Vector((.43 + .055 * sin(tau * 5 * t), -.16, 1.13))
        d_ = nghi_.lerp(cao, gio)
        d_.y -= .10 * sin(pi * gio)
        p.voi("bap_tay_T", "cang_tay_T", d_, (.6, .5, -1))
        cuoi = muot(.25, .32, t) - muot(.70, .78, t)
        for _, n in HAI_BEN:
            p.gian(f"mat_{n}", 1, 1 - .90 * cuoi)

    nv.ghi("Dung tho", dung, 72, 2)
    nv.ghi("Ganh hang", di, 26)
    nv.ghi("Vay tay", vay, 72)
    nv.luu()


# ----- Cậu bé chăn trâu -----
def cau_be_chan_trau():
    M = MAU_BE
    nv = NhanVat("Cau be chan trau", "dan-lang-que/cau-be-chan-trau", .84)
    d = dau_nguoi(nv, M, .009, .056)
    # Tóc trái đào: chỏm trước và hai lọn hai bên trên đầu cạo
    nv.hoa([Bau((0, -.070, 1.425), (.120, .115, .055), "dau", M["toc"]), Bau((0, -.155, 1.385), (.108, .060, .052), "dau", M["toc"])]
           + [Que((x, -.185, 1.375), (x * 1.25, -.224, z), .036, .012, "dau", M["toc"]) for x, z in ((-.066, 1.325), (-.022, 1.305), (.026, 1.312), (.068, 1.330))],
           .010, 3, .35, vl="vai")
    for s in (1, -1):
        nv.hoa([Bau((s * .212, .03, 1.325), (.050, .072, .062), "dau", M["toc"]), Que((s * .235, .03, 1.30), (s * .262, .02, 1.235), .034, .014, "dau", M["toc"])], .010, 3, .35, vl="vai")
        nv.dan(d, (s * .045, -1, 1.107), (.004, .004, .003), "dau", "#a9683f", vl="da", chi_tiet=2)
        nv.dan(d, (s * .066, -1, 1.118), (.004, .004, .003), "dau", "#a9683f", vl="da", chi_tiet=2)
    a = ao(nv, M["ao"], .52)
    nv.net(a, [(0, -1, z) for z in np.linspace(.535, .90, 10)], .005, [(0, "hong"), (.30, "hong"), (.58, "nguc")], "#6b4229", vl="vai", noi=.001)
    for z in (.60, .70, .80):
        nv.dan(a, (.014, -1, z), (.010, .010, .007), "hong" if z < .64 else "nguc", "#e8d3a6", chi_tiet=2)
    nv.cau((0, 0, .53), (.146, .116, .085), "hong", M["quan"], "vai")
    for s, n in HAI_BEN:
        tay_ao(nv, s, n, M["ao"], .34, (.066, .066, .074))
        tay_da(nv, s, n, M["da"])
        chan_nguoi(nv, s, n, {**M, "xan": "#52749d"}, .52)
    # Sáo trúc: lúc nghỉ nằm ngang bên phải
    SAO = (-.6, 0, .5)
    nv.ong([(-.6 + x, 0, .5) for x in np.linspace(-.27, .06, 12)], [.0125 if i not in (3, 8) else .0145 for i in range(12)], "sao",
           lambda i, j: "#8c6426" if i in (3, 8) else M["sao"], "bong", canh=10, ngang=(0, 0, 1))
    for x in (0, -.085, -.11, -.135, -.16, -.185, -.21):
        nv.cau((-.6 + x, 0, .5125), (.0045, .0045, .0022), "sao", "#2e2015", chi_tiet=2)
    nv.xuong = {**xuong_nguoi(), "sao": (SAO, (-.45, 0, .5), "goc")}
    nv.dung_xuong()

    def cam_sao(p):
        """Sáo cầm dọc trong tay phải."""
        m = p.bien("cang_tay_P")
        g = m @ Vector(ben(-1, LONG_TAY))
        p.dat("sao", nam_que(g + Vector((0, -.10, .03)), (0, -1, .25), (0, .25, 1), SAO, (1, 0, 0), (0, 0, 1)))

    def thoi_sao(p, t, dau=True):
        h = sin(tau * t)
        if dau:
            p.xoay("dau", .06 + .03 * sin(2 * tau * t), .09 * h, -.12 + .07 * h)
        mieng = p.bien("dau") @ Vector((0, -.236, 1.040))
        truc = (p.bien("dau").to_3x3() @ Vector((1, .10, .06))).normalized()
        m = nam_que(mieng, truc, (0, -.5, 1), SAO, (1, 0, 0), (0, 0, 1))
        p.dat("sao", m)
        p.voi("bap_tay_T", "cang_tay_T", m @ Vector((-.6 - .095, -.018, .488)), (1, .1, -1))
        p.voi("bap_tay_P", "cang_tay_P", m @ Vector((-.6 - .195, -.018, .488)), (-1, .1, -1))

    def dung(p, t):
        tho(p, t)
        cam_sao(p)

    def di(p, t):
        buoc_di(p, t, .125, nhun=.024)
        cam_sao(p)

    def thoi(p, t):
        h = sin(tau * t)
        p.gian("nguc", 1 + .02 * sin(2 * tau * t), 1 + .014 * sin(2 * tau * t))
        p.xoay("hong", 0, .05 * h)
        p.doi("goc", .015 * h, 0, -.010 - .008 * cos(2 * tau * t))
        for s, n in HAI_BEN:
            p.voi(f"dui_{n}", f"cang_chan_{n}", ben(s, CO_CHAN), (0, -1, 0))
            nhip = max(0, sin(2 * tau * t * 2)) if s < 0 else 0  # gõ mũi chân theo nhịp
            p.huong(f"ban_chan_{n}", -.28 * nhip)
        thoi_sao(p, t)
        nham = muot(.15, .22, t) - muot(.80, .88, t)
        for _, n in HAI_BEN:
            p.gian(f"mat_{n}", 1, 1 - .85 * nham)

    def cuoi(p, t):
        """Ngồi dạng chân trên lưng trâu, vừa đung đưa chân vừa thổi sáo."""
        h = sin(tau * t)
        p.xoay("hong", .02, .03 * h)
        p.gian("nguc", 1 + .02 * sin(2 * tau * t), 1)
        for s, n in HAI_BEN:
            p.xoay(f"dui_{n}", -.95, s * -.75, s * .25)
            p.xoay(f"cang_chan_{n}", 1.0 + .16 * sin(tau * t + (0 if s > 0 else pi)), s * .55)
            p.xoay(f"ban_chan_{n}", .25)
        thoi_sao(p, t)
        chop_mat(p, t, (.4, .8))

    nv.ghi("Dung tho", dung, 72, 2)
    nv.ghi("Di bo", di, 24)
    nv.ghi("Thoi sao", thoi, 96, 2)
    nv.ghi("Cuoi trau thoi sao", cuoi, 72, 2)
    nv.luu()


# ===================================================================
#                              CON VẬT
# ===================================================================
def buoc_bon_chan(p, t, chan, sai, nhac, nhun, le=(0, .5, .25, .75)):
    """chan: [(xương trên, xương dưới, đích, hướng khớp), ...] theo thứ tự trước T, trước P, sau T, sau P."""
    p.doi("goc", z=-nhun + nhun * .6 * cos(2 * tau * t))
    for (tren, duoi, c, k), l in zip(chan, le):
        f = (t + l) % 1
        if f < .6:
            y, z = -sai + 2 * sai * f / .6, 0
        else:
            u = (f - .6) / .4
            y, z = sai - 2 * sai * muot(0, 1, u), nhac * sin(pi * u)
        p.voi(tren, duoi, (c[0], c[1] + y, c[2] + z), k)


def mat_thu(nv, o, x, z, r, ben_, huong=(0, 1, 0), tu_y=-3, trang=True):
    s, n = ben_
    b = f"mat_{n}"
    tu = (s * x, tu_y, z)
    h = (s * huong[0], huong[1], huong[2])
    nv.dan(o, tu, (r * .72, r, r * .42), b, MAU_MAT["trong"], h)
    nv.dan(o, (tu[0] + r * .24, tu[1], tu[2] + r * .40), (r * .27, r * .31, r * .54), b, MAU_MAT["sang"], h, chi_tiet=2)
    nv.dan(o, (tu[0] - r * .22, tu[1], tu[2] - r * .42), (r * .13, r * .15, r * .50), b, MAU_MAT["sang"], h, chi_tiet=2)
    vt, _ = nv.cham(o, tu, h)
    return (tuple(vt), tuple(vt + Vector((0, 0, r * 1.5))), "dau")


# ----- Con trâu -----
def trau():
    M = MAU_TRAU
    nv = NhanVat("Con trau", "dan-lang-que/trau", 1.15)
    L, B = M["long"], M["bung"]
    CT = [(.205, -.17, .66), (.215, -.19, .36), (.215, -.20, .10)]
    CS = [(.205, .62, .66), (.215, .66, .36), (.215, .64, .10)]
    ds = [
        Bau((0, .22, .79), (.375, .52, .355), "hong", L), Bau((0, -.12, .85), (.315, .32, .335), "nguc", L),
        Bau((0, .54, .82), (.325, .28, .315), "hong", L), Bau((0, .22, .59), (.285, .42, .190), "hong", B),
        Que((0, -.30, .90), (0, -.60, .98), .225, .185, "co", L),
    ]
    for s, n in HAI_BEN:
        for ten, c, r in (("truoc", CT, (.135, .098, .088)), ("sau", CS, (.155, .100, .088))):
            ds += [Que(ben(s, c[0]), ben(s, c[1]), r[0], r[1], f"{ten}_tren_{n}", L), Que(ben(s, c[1]), ben(s, c[2]), r[1], r[2], f"{ten}_duoi_{n}", B)]

    def khoang(P, mau):  # khoang trắng trước cổ, nét riêng của trâu Việt
        k = np.exp(-((P[:, 2] - (.80 - .55 * (P[:, 1] + .42))) / .030) ** 2) * (P[:, 1] < -.30) * (P[:, 1] > -.62) * np.clip((.90 - P[:, 2]) / .05, 0, 1)
        return mau * (1 - k[:, None]) + np.array([.62, .56, .53]) * k[:, None]

    nv.hoa(ds, .025, 9, .36, .04, .02, son=khoang)
    dau = nv.hoa([
        Bau((0, -.74, 1.06), (.215, .200, .200), "dau", L), Bau((0, -.86, .97), (.180, .180, .165), "dau", L),
        Bau((0, -1.00, .885), (.158, .135, .120), "dau", M["mom"]),
        Bau((0, -.96, .815), (.115, .105, .060), "ham", M["mom"]),
    ], .018, 7, .42, .012, .010)
    for s, n in HAI_BEN:
        # Tai
        nv.ong(cong([(s * .165, -.70, 1.11), (s * .27, -.70, 1.09), (s * .37, -.71, 1.05), (s * .44, -.72, 1.00)], 10),
               [(.030, .020), (.055, .024), (.074, .024), (.082, .022), (.082, .020), (.076, .018), (.064, .016), (.048, .013), (.028, .010), (.004, .004)], f"tai_{n}", L, "da", 12, (0, -.35, 1))
        nv.ong(cong([(s * .22, -.722, 1.092), (s * .32, -.732, 1.062), (s * .41, -.738, 1.012)], 8),
               [(.015, .010), (.036, .012), (.048, .012), (.050, .011), (.046, .010), (.036, .008), (.022, .006), (.003, .003)], f"tai_{n}", "#b98d8d", "da", 10, (0, -.35, 1))
        # Sừng cong lưỡi liềm có khía
        d = cong([(s * .105, -.70, 1.205), (s * .24, -.665, 1.262), (s * .40, -.60, 1.315), (s * .50, -.52, 1.42), (s * .485, -.45, 1.555), (s * .40, -.41, 1.655)], 26)
        nv.ong(d, [(.066 * (1 - (i / 25) ** 1.6) + .004 + (.0035 if i % 2 and i < 17 else 0)) for i in range(26)], "dau", (M["sung1"], M["sung2"]), "da", 12)
        # Móng
        for ten, c in (("truoc", CT), ("sau", CS)):
            x, y, _ = ben(s, c[2])
            for k in (1, -1):
                nv.ong([(x + k * .034, y - .014, 0), (x + k * .034, y - .014, .012), (x + k * .034, y - .006, .070), (x + k * .030, y, .098)],
                       [(.044, .078), (.047, .084), (.042, .074), (.034, .060)], f"{ten}_duoi_{n}", M["mong"], "da", 14, (1, 0, 0))
        nv.dan(dau, (s * .062, -3, .915), (.024, .030, .008), "dau", "#3b2f33", vl="da")
    x_mat = {f"mat_{b[1]}": mat_thu(nv, dau, .122, 1.050, .058, b) for b in HAI_BEN}
    for s, n in HAI_BEN:  # mí mắt trên hiền lành
        nv.net(dau, [(s * x, -3, z) for x, z in ((.078, 1.116), (.108, 1.126), (.142, 1.112), (.168, 1.078))], [.006, .011, .011, .005], "dau", "#47444c", noi=.008, canh=8)
    nv.net(dau, [(x, -3, .838 + 5 * x * x) for x in np.linspace(-.082, .082, 9)], [.003] + [.0065] * 7 + [.003], "dau", "#5b4348")
    for i, (x, y, z) in enumerate(((0, -.03, .10), (.05, 0, .07), (-.05, 0, .07), (.02, .05, .09), (-.03, .05, .08))):  # chỏm tóc trán
        nv.ong(cong([(x * .7, -.70 + y, 1.235), (x, -.75 + y, 1.235 + z * .5), (x * 1.5, -.83 + y, 1.225)], 6), [.024, .028, .024, .017, .010, .002], "dau", "#3a363c", canh=8)
    # Dây thừng xỏ mũi, vòng qua gáy
    nv.ong([(.030 * cos(g), -1.128 + .012 * sin(g), .892 + .034 * sin(g)) for g in np.linspace(0, tau, 17)], .0085, "dau", M["day"], canh=6)
    bao_mat = lambda tu, h: (lambda x: x[0] + x[1] * .004)(nv.cham(dau, tu, h))
    thung = lambda i, j: M["day"] if (i + j) % 2 else "#a87c3c"
    vong = []
    for g in np.linspace(0, tau, 33):
        h = Vector((sin(g), 0, cos(g)))
        vong.append(bao_mat(Vector((0, -1.0, .90)) + h * .6, -h))
    nv.ong(vong, .0105, "dau", thung, canh=6)
    for s in (1, -1):
        nv.ong([bao_mat((s * .6, y, z), (-s, 0, 0)) for y, z in zip(np.linspace(-.99, -.62, 14), np.linspace(.92, 1.03, 14))], .0105, "dau", thung, canh=6)
    # Đuôi
    nv.ong(cong([(0, .79, .93), (0, .875, .86), (0, .90, .68), (0, .89, .50)], 12), [.040, .038, .032, .027, .024, .022, .020, .018, .017, .016, .016, .016],
           [(0, "hong"), (.15, "duoi_1"), (.45, "duoi_1"), (.65, "duoi_2")], L, "da", 10)
    nv.ong(cong([(0, .892, .53), (0, .888, .46), (0, .885, .36)], 8), [.016, .030, .040, .043, .038, .028, .015, .002], "duoi_2", "#322f34", canh=10)
    x = {
        "goc": ((0, .2, 0), (0, .2, .2), None), "hong": ((0, .55, .82), (0, .10, .82), "goc"), "nguc": ((0, .10, .82), (0, -.28, .88), "hong"),
        "co": ((0, -.28, .90), (0, -.62, .98), "nguc"), "dau": ((0, -.62, 1.02), (0, -1.0, .92), "co"), "ham": ((0, -.84, .86), (0, -1.0, .80), "dau"),
        "duoi_1": ((0, .80, .92), (0, .90, .68), "hong"), "duoi_2": ((0, .90, .68), (0, .885, .40), "duoi_1"), **x_mat,
    }
    chan = []
    for ten, c, cha in (("truoc", CT, "nguc"), ("sau", CS, "hong")):
        for s, n in HAI_BEN:
            x[f"{ten}_tren_{n}"] = (ben(s, c[0]), ben(s, c[1]), cha)
            x[f"{ten}_duoi_{n}"] = (ben(s, c[1]), ben(s, c[2]), f"{ten}_tren_{n}")
            chan.append((f"{ten}_tren_{n}", f"{ten}_duoi_{n}", ben(s, c[2]), (0, -1, 0) if ten == "truoc" else (0, 1, 0)))
    for s, n in HAI_BEN:
        x[f"tai_{n}"] = ((s * .165, -.70, 1.11), (s * .44, -.72, 1.00), "dau")
    nv.xuong = x
    nv.dung_xuong()

    def duoi(p, t, k=1):
        p.xoay("duoi_1", .08, .30 * k * sin(tau * t), 0)
        p.xoay("duoi_2", 0, .45 * k * sin(tau * t - .9), 0)

    def dung(p, t):
        h = sin(tau * t)
        p.gian("nguc", 1 + .014 * h, 1)
        p.xoay("co", .02 * h, 0, .04 * h)
        p.xoay("dau", .03 * sin(tau * t - .6), .03 * h, .05 * h)
        p.xoay("ham", .09 * max(0, sin(3 * tau * t)))
        duoi(p, 2 * t)
        for s, n in HAI_BEN:
            vay = max(0, 1 - abs(t - .35) / .10) * sin(60 * t)
            p.xoay(f"tai_{n}", 0, s * .14 * h, s * .35 * vay)
        chop_mat(p, t, (.30, .75))

    def di(p, t):
        buoc_bon_chan(p, t, chan, .13, .085, .022)
        p.xoay("hong", 0, .025 * sin(tau * t), .03 * sin(tau * t))
        p.xoay("co", .05 + .05 * sin(2 * tau * t), 0, -.03 * sin(tau * t))
        p.xoay("dau", .04 * sin(2 * tau * t - .8))
        duoi(p, t, .7)
        for s, n in HAI_BEN:
            p.xoay(f"tai_{n}", 0, s * .16 * sin(2 * tau * t - 1))

    def an_co(p, t):
        cui = muot(0, .20, t) - muot(.82, 1, t)
        nhai = max(0, sin(tau * 7 * t)) * cui
        p.doi("goc", y=-.03 * cui, z=-.03 * cui)
        p.xoay("nguc", .16 * cui)
        for tren, d_, c, k in chan:
            p.voi(tren, d_, c, k)
        p.xoay("co", .78 * cui, 0, .10 * cui * sin(tau * 2 * t))
        p.xoay("dau", -.10 * cui + .05 * nhai, 0, .10 * cui * sin(tau * 2 * t - .4))
        p.xoay("ham", .16 * nhai)
        duoi(p, 2 * t)
        chop_mat(p, t, (.45, .7))

    nv.ghi("Dung tho", dung, 96, 2)
    nv.ghi("Di", di, 36)
    nv.ghi("Gam co", an_co, 120, 2)
    nv.luu()


# ----- Gà trống -----
def long_vu(nv, d, rong, day, xuong, mau, ngang, n=9, vl="vai"):
    """Một chiếc lông: dải dẹt phình giữa, nhọn đuôi."""
    r = [(rong * (.35 + .65 * sin(pi * min(1, (i / (n - 1)) * 1.25 + .12)) if i < n - 1 else .04), day * (1 if i < n - 1 else .3)) for i in range(n)]
    nv.ong(cong(d, n), r, xuong, mau, vl, 6, ngang)


def ga_trong():
    M = MAU_GA
    nv = NhanVat("Ga trong", "dan-lang-que/ga-trong", 1.0)
    than = nv.hoa([
        Bau((0, .02, .290), (.128, .165, .125), "hong", M["than"], (-.25, 0, 0)), Bau((0, -.075, .300), (.112, .110, .120), "hong", M["yem"]),
        Bau((0, .13, .345), (.080, .090, .080), "hong", M["than"]), Que((0, -.085, .37), (0, -.135, .52), .082, .056, "co", M["co1"]),
        Bau((.062, .015, .200), (.052, .062, .070), "hong", M["yem"]), Bau((-.062, .015, .200), (.052, .062, .070), "hong", M["yem"]),
    ], .010, 6, .36)
    dau = nv.hoa([Bau((0, -.150, .575), (.066, .072, .066), "dau", M["co1"]), Bau((0, -.182, .565), (.053, .050, .050), "dau", M["mao"])], .007, 4, .45)
    # Lông cổ: bốn tầng lông nhọn chuyển đỏ cam sang vàng
    for tang, (z, y, r, dai, so) in enumerate(((.385, -.090, .098, .100, 15), (.435, -.103, .086, .098, 14), (.485, -.118, .074, .090, 12), (.530, -.132, .064, .078, 10))):
        for i in range(so):
            a = tau * (i + .5 * (tang % 2)) / so
            h = np.array((sin(a), -cos(a), 0))
            g = np.array((0, y, z)) + h * r * .82
            long_vu(nv, [g, g + h * .030 + (0, 0, -dai * .45), g + h * .046 + (0, .008, -dai)], .021, .006, "co", (M["co1"], M["co2"]), (cos(a), sin(a), 0), 7)
    # Mào, tích, mỏ
    for y, z, c in ((-.212, .640, .030), (-.182, .662, .042), (-.146, .668, .048), (-.110, .655, .042), (-.080, .632, .030)):
        nv.ong([(0, y, z - .035), (0, y + .003, z), (0, y + .010, z + c * .6), (0, y + .016, z + c)], [(.020, .012), (.021, .012), (.014, .010), (.003, .003)], "dau", M["mao"], "da", 10, (0, 1, 0))
    for s in (1, -1):
        nv.cau((s * .022, -.205, .508), (.015, .019, .034), "dau", M["mao"], xoay=(.15, 0, 0))
        nv.cau((s * .062, -.150, .555), (.010, .016, .020), "dau", "#f5e3cf")
    nv.ong(cong([(0, -.215, .580), (0, -.250, .578), (0, -.283, .556)], 7), [(.026, .017), (.025, .017), (.022, .015), (.018, .013), (.013, .010), (.008, .006), (.002, .002)], "dau", M["mo"], "bong", 10, (1, 0, 0))
    nv.ong(cong([(0, -.212, .556), (0, -.240, .551), (0, -.264, .545)], 5), [(.021, .010), (.019, .010), (.015, .008), (.009, .006), (.002, .002)], "ham", "#d9962c", "bong", 10, (1, 0, 0))
    x_mat = {f"mat_{b[1]}": mat_thu(nv, dau, 1.0, .588, .023, b, (-1, .24, 0), -.40) for b in HAI_BEN}
    for s, n in HAI_BEN:
        # Cánh: vai đỏ thẫm, dải xanh, lông dài
        nv.cau((s * .122, .005, .318), (.030, .100, .072), f"canh_{n}", M["canh"], "vai", (-.30, 0, s * .06))
        for i in range(7):
            z = .352 - i * .021
            long_vu(nv, [(s * .130, -.045 + i * .010, z), (s * .146, .06, z - .012), (s * .118, .165 - i * .010, z - .030 + i * .004)], .017, .006, f"canh_{n}",
                    (M["canh"], M["co2"]) if i < 3 else (M["canh2"], M["duoi1"]), (0, .1, 1), 8)
        # Lông mã phủ lưng
        for i in range(5):
            y = .06 + i * .024
            long_vu(nv, [(s * .035, y, .408 - i * .002), (s * .098, y + .035, .372), (s * .120, y + .065, .285)], .016, .005, "hong", (M["co1"], M["co2"]), (0, 1, .2), 8)
        # Chân, cựa, ngón
        g, c = (s * .062, .015, .165), (s * .064, .030, .030)
        nv.ong([g, (s * .063, .024, .10), c], [.021, .0145, .0135], f"cang_{n}", M["chan"], "da", 10)
        for z in (.055, .075, .095, .115):
            nv.ong([(s * .0635, .026, z - .004), (s * .0635, .026, z), (s * .0635, .026, z + .004)], [.0135, .0165, .0135], f"cang_{n}", "#c98320", "da", 10)
        nv.ong([(s * .055, .035, .068), (s * .048, .060, .074), (s * .046, .078, .086)], [.009, .006, .001], f"cang_{n}", "#f3dfae", "da", 8)
        for a, dai in ((-.55, .078), (0, .092), (.55, .078), (pi, .046)):
            h = np.array((sin(a), -cos(a), 0))
            q = np.array(c) + (0, 0, -.012)
            nv.ong(cong([q, q + h * dai * .5 + (0, 0, .004), q + h * dai + (0, 0, -.008)], 6), [.013, .012, .011, .010, .009, .0075], f"ban_chan_{n}", M["chan"], "da", 8)
            nv.ong([q + h * (dai - .004) + (0, 0, -.004), q + h * (dai + .012) + (0, 0, -.009), q + h * (dai + .020) + (0, 0, -.016)], [.007, .005, .001], f"ban_chan_{n}", "#4a3522", "da", 6)
    # Đuôi: lông liềm cong vút xanh ánh lục
    for i, (cao, xa, x, dai) in enumerate(((.300, .165, 0, 1), (.285, .200, .022, 1), (.285, .200, -.022, 1), (.250, .225, .042, .95), (.250, .225, -.042, .95),
                                           (.205, .235, .058, .9), (.205, .235, -.058, .9), (.150, .225, .066, .85), (.150, .225, -.066, .85))):
        g = np.array((x * .5, .165, .370))
        d = [g, g + (x * .7, xa * .35, cao * .70), g + (x * 1.3, xa * .85, cao * .98), g + (x * 1.8, xa * 1.35 * dai, cao * .62), g + (x * 2, xa * 1.55 * dai, cao * .15)]
        m = (M["duoi1"], M["duoi2"]) if i % 3 else ("#1b5a4c", "#3fae86")
        long_vu(nv, d, .031, .006, [(0, "duoi_1"), (.35, "duoi_1"), (.65, "duoi_2")], m, (0, 1, -.6), 14, "da")
    for i in range(7):  # lông tơ gốc đuôi
        a = (i - 3) * .42
        long_vu(nv, [(sin(a) * .04, .15, .385), (sin(a) * .085, .21, .400 + cos(a) * .035), (sin(a) * .115, .265, .345 + cos(a) * .03)], .022, .007, "duoi_1", (M["co1"], M["co2"]), (cos(a), 0, -sin(a)), 7)
    x = {
        "goc": ((0, 0, 0), (0, 0, .1), None), "hong": ((0, .03, .25), (0, -.07, .34), "goc"), "co": ((0, -.075, .36), (0, -.135, .51), "hong"),
        "dau": ((0, -.135, .52), (0, -.15, .64), "co"), "ham": ((0, -.20, .56), (0, -.26, .546), "dau"),
        "duoi_1": ((0, .15, .37), (0, .24, .56), "hong"), "duoi_2": ((0, .24, .56), (0, .38, .60), "duoi_1"), **x_mat,
    }
    for s, n in HAI_BEN:
        x[f"canh_{n}"] = ((s * .118, -.06, .355), (s * .125, .10, .31), "hong")
        x[f"dui_{n}"] = ((s * .062, -.012, .235), (s * .062, .015, .165), "goc")
        x[f"cang_{n}"] = ((s * .062, .015, .165), (s * .064, .030, .030), f"dui_{n}")
        x[f"ban_chan_{n}"] = ((s * .064, .030, .030), (s * .064, -.04, .02), f"cang_{n}")
    nv.xuong = x
    nv.dung_xuong()

    def dung(p, t):
        h = sin(tau * t)
        ngo = muot(.18, .22, t) - muot(.48, .52, t)
        ngo2 = muot(.60, .64, t) - muot(.88, .92, t)
        p.gian("hong", 1 + .015 * h, 1 + .015 * h)
        p.xoay("co", .03 * h, 0, .18 * (ngo - ngo2))
        p.xoay("dau", 0, .10 * (ngo2 - ngo), .38 * (ngo - ngo2))
        p.xoay("duoi_1", .03 * h)
        p.xoay("duoi_2", .05 * sin(tau * t - .8))
        chop_mat(p, t, (.36, .76))

    def di(p, t):
        p.doi("goc", z=-.008 + .006 * cos(2 * tau * t))
        gat = sin(2 * tau * t)
        p.doi("co", 0, -.022 * gat, 0)
        p.xoay("co", .16 * gat)
        p.xoay("dau", -.16 * gat)
        p.xoay("duoi_1", .05 * sin(2 * tau * t - .8))
        p.xoay("duoi_2", .08 * sin(2 * tau * t - 1.6))
        for (s, n), le in zip(HAI_BEN, (0, .5)):
            f = (t + le) % 1
            if f < .5:
                y, z, g = -.055 + .22 * f, 0, 0
            else:
                u = (f - .5) * 2
                y, z, g = .055 - .11 * muot(0, 1, u), .055 * sin(pi * u), .9 * sin(pi * u)
            p.voi(f"dui_{n}", f"cang_{n}", (s * .064, .030 + y, .030 + z), (0, 1, .2))
            p.huong(f"ban_chan_{n}", g)

    def gay(p, t):
        lay = muot(.02, .16, t) - muot(.18, .30, t)
        gay_ = muot(.20, .32, t) - muot(.78, .92, t)
        rung = sin(tau * 14 * t) * gay_
        dap = (muot(.03, .08, t) - muot(.18, .26, t)) * (.5 + .5 * sin(tau * 14 * t))
        p.xoay("hong", .16 * lay - .30 * gay_)
        p.xoay("co", .30 * lay - .22 * gay_ + .012 * rung)
        p.gian("co", 1 - .04 * gay_, 1 + .16 * gay_ - .06 * lay)
        p.xoay("dau", -.10 * lay - .26 * gay_)
        p.xoay("ham", .62 * gay_ * (1 - .25 * muot(.55, .70, t)) + .03 * rung)
        p.xoay("duoi_1", -.12 * lay + .22 * gay_)
        p.xoay("duoi_2", .10 * gay_ + .02 * rung)
        for s, n in HAI_BEN:
            p.xoay(f"canh_{n}", .55 * dap, 0, -s * (1.0 * dap + .10 * gay_))
            p.voi(f"dui_{n}", f"cang_{n}", (s * .064, .030, .030), (0, 1, .2))
            p.huong(f"ban_chan_{n}")
            p.gian(f"mat_{n}", 1, 1 - .85 * gay_)

    nv.ghi("Dung tho", dung, 72)
    nv.ghi("Di", di, 24)
    nv.ghi("Gay", gay, 72)
    nv.luu()


# ----- Con vịt -----
def vit():
    M = MAU_VIT
    nv = NhanVat("Con vit", "dan-lang-que/vit")
    nv.hoa([
        Bau((0, .03, .205), (.120, .185, .110), "hong", M["long"], (-.10, 0, 0)), Bau((0, -.085, .215), (.105, .105, .108), "hong", M["long"]),
        Bau((0, .185, .265), (.062, .085, .042), "duoi", M["long2"], (-.55, 0, 0)), Que((0, -.120, .28), (0, -.150, .43), .062, .046, "co", M["long"]),
    ], .010, 7, .36)
    dau = nv.hoa([Bau((0, -.165, .470), (.075, .080, .072), "dau", M["long"]), Bau((0, -.195, .450), (.062, .055, .050), "dau", M["long"])], .008, 4, .5)
    # Mỏ dẹt
    nv.ong(cong([(0, -.225, .462), (0, -.275, .445), (0, -.325, .437), (0, -.352, .440)], 9), [(.036, .024), (.036, .021), (.036, .017), (.039, .014), (.043, .012), (.045, .010), (.043, .009), (.034, .007), (.012, .004)], "dau", M["mo"], "bong", 14, (1, 0, 0))
    nv.ong(cong([(0, -.222, .436), (0, -.275, .428), (0, -.335, .426)], 7), [(.030, .011), (.030, .010), (.032, .009), (.035, .008), (.036, .007), (.030, .006), (.010, .003)], "ham", "#d97a15", "bong", 12, (1, 0, 0))
    for s in (1, -1):
        nv.cau((s * .012, -.283, .4635), (.0035, .007, .003), "dau", "#8a4a10", xoay=(.25, 0, 0), chi_tiet=2)
        nv.dan(dau, (s * .060, -3, .444), (.014, .010, .004), "dau", "#ffb199", vl="da", chi_tiet=2)
    x_mat = {f"mat_{b[1]}": mat_thu(nv, dau, 1.0, .488, .020, b, (-1, .62, 0), -.80) for b in HAI_BEN}
    for s, n in HAI_BEN:
        nv.cau((s * .112, .005, .235), (.026, .110, .066), f"canh_{n}", M["long"], "vai", (-.15, 0, s * .05))
        for i in range(6):
            z = .268 - i * .019
            long_vu(nv, [(s * .122, -.03 + i * .012, z), (s * .136, .08, z - .004), (s * .098, .205 - i * .014, z + .022 - i * .003)], .017, .007, f"canh_{n}", (M["long"], M["long2"]), (0, -.1, 1), 8)
        g, c = (s * .060, .025, .120), (s * .064, .030, .028)
        nv.ong([g, (s * .062, .030, .07), c], [.018, .0125, .0125], f"cang_{n}", M["chan"], "da", 10)
        # Bàn chân màng
        q = np.array((c[0], c[1], .012))
        ngon = [q + (s * .0 + .072 * sin(a), -.092 * cos(a), -.004) for a in (-.62, 0, .62)]
        nv.ong([q + (0, .010, .002), q + (0, -.02, 0), q + (0, -.050, -.003), q + (0, -.074, -.005)], [(.012, .008), (.022, .007), (.037, .005), (.043, .003)], f"ban_chan_{n}", "#f6a14a", "da", 10, (1, 0, 0))
        for k in ngon:
            nv.ong([q + (0, .006, .004), (q + k) / 2 + (0, 0, .004), k], [.0105, .009, .007], f"ban_chan_{n}", M["chan"], "da", 8)
    # Lọn lông đuôi cong
    for s, k in ((1, .8), (0, 1), (-1, .8)):
        d = [(s * .022, .225, .285), (s * .030, .225 + .050 * k, .285 + .030 * k), (s * .032, .225 + .058 * k, .285 + .066 * k), (s * .028, .225 + .028 * k, .285 + .082 * k), (s * .024, .225 + .010 * k, .285 + .062 * k)]
        nv.ong(cong(d, 13), [.022, .022, .021, .020, .018, .017, .015, .013, .011, .009, .007, .004, .001], "duoi", M["long"], canh=8)
    for a, b_ in ((-.3, .030), (0, .045), (.3, .030)):  # chỏm lông đầu
        nv.ong(cong([(a * .03, -.150, .532), (a * .06, -.138, .532 + b_), (a * .09, -.108, .540 + b_)], 6), [.010, .011, .009, .007, .004, .001], "dau", M["long"], canh=6)
    x = {
        "goc": ((0, .02, 0), (0, .02, .08), None), "hong": ((0, .06, .18), (0, -.08, .23), "goc"), "co": ((0, -.115, .27), (0, -.150, .42), "hong"),
        "dau": ((0, -.150, .43), (0, -.165, .54), "co"), "ham": ((0, -.215, .438), (0, -.33, .428), "dau"), "duoi": ((0, .14, .24), (0, .26, .30), "hong"), **x_mat,
    }
    for s, n in HAI_BEN:
        x[f"canh_{n}"] = ((s * .105, -.075, .262), (s * .12, .12, .24), "hong")
        x[f"dui_{n}"] = ((s * .058, .000, .170), (s * .060, .025, .120), "goc")
        x[f"cang_{n}"] = ((s * .060, .025, .120), (s * .064, .030, .028), f"dui_{n}")
        x[f"ban_chan_{n}"] = ((s * .064, .030, .028), (s * .064, -.05, .012), f"cang_{n}")
    nv.xuong = x
    nv.dung_xuong()

    def dung(p, t):
        h = sin(tau * t)
        ngo = muot(.15, .25, t) - muot(.45, .55, t)
        p.gian("hong", 1 + .015 * h, 1 + .010 * h)
        p.xoay("co", .04 * h, 0, .25 * ngo)
        p.xoay("dau", 0, -.22 * ngo, .30 * ngo)
        ve = muot(.62, .66, t) - muot(.82, .86, t)
        p.xoay("duoi", 0, 0, .45 * ve * sin(tau * 10 * t))
        chop_mat(p, t, (.35, .8))

    def lach_bach(p, t):
        h = sin(tau * t)
        p.doi("goc", .012 * h, 0, -.012 + .008 * cos(2 * tau * t))
        p.xoay("hong", .03 * cos(2 * tau * t), .15 * h, .10 * cos(tau * t))
        p.xoay("co", .06 * sin(2 * tau * t), -.10 * h, -.08 * cos(tau * t))
        p.xoay("dau", -.05 * sin(2 * tau * t), -.05 * h)
        p.xoay("duoi", 0, 0, .35 * sin(tau * t - .5))
        for (s, n), le in zip(HAI_BEN, (0, .5)):
            f = (t + le) % 1
            if f < .5:
                y, z, g = -.045 + .18 * f, 0, 0
            else:
                u = (f - .5) * 2
                y, z, g = .045 - .09 * muot(0, 1, u), .036 * sin(pi * u), .7 * sin(pi * u)
            p.voi(f"dui_{n}", f"cang_{n}", (s * .064, .030 + y, .028 + z), (0, 1, .2))
            p.huong(f"ban_chan_{n}", g)
            p.xoay(f"canh_{n}", 0, 0, -s * (.08 + .06 * cos(2 * tau * t)))

    def vay_canh(p, t):
        mo = muot(.06, .20, t) - muot(.74, .90, t)
        dap = sin(tau * 9 * t)
        keu = mo * max(0, sin(tau * 4 * t))
        p.xoay("hong", -.38 * mo)
        p.xoay("co", .10 * mo + .04 * dap * mo)
        p.gian("co", 1, 1 + .08 * mo)
        p.xoay("dau", .14 * mo - .12 * keu)
        p.xoay("ham", .38 * keu)
        p.xoay("duoi", .1 * mo, 0, .3 * mo * dap)
        for s, n in HAI_BEN:
            p.xoay(f"canh_{n}", mo * (.45 + .60 * dap), 0, -s * 1.25 * mo)
            p.voi(f"dui_{n}", f"cang_{n}", (s * .064, .030, .028), (0, 1, .2))
            p.huong(f"ban_chan_{n}")
        chop_mat(p, t, (.5,))

    nv.ghi("Dung tho", dung, 84)
    nv.ghi("Di lach bach", lach_bach, 20)
    nv.ghi("Vay canh", vay_canh, 72)
    nv.luu()


# ----- Chó cỏ -----
def cho_co():
    M = MAU_CHO
    nv = NhanVat("Cho co", "dan-lang-que/cho-co")
    L, B = M["long"], M["bung"]
    CT = [(.075, -.115, .285), (.082, -.110, .160), (.082, -.120, .045)]
    CS = [(.078, .175, .290), (.088, .175, .165), (.086, .205, .045)]
    ds = [
        Bau((0, .02, .330), (.110, .175, .108), "hong", L), Bau((0, -.095, .335), (.118, .110, .130), "nguc", L), Bau((0, .150, .330), (.108, .105, .108), "hong", L),
        Bau((0, -.150, .310), (.080, .075, .100), "nguc", B), Bau((0, .03, .262), (.080, .150, .055), "hong", B),
        Que((0, -.135, .40), (0, -.185, .50), .090, .080, "co", L),
    ]
    for s, n in HAI_BEN:
        for ten, c, r in (("truoc", CT, (.050, .036, .032)), ("sau", CS, (.066, .036, .032))):
            ds += [Que(ben(s, c[0]), ben(s, c[1]), r[0], r[1], f"{ten}_tren_{n}", L), Que(ben(s, c[1]), ben(s, c[2]), r[1], r[2], f"{ten}_duoi_{n}", B),
                   Bau((s * c[2][0], c[2][1] - .018, .028), (.040, .052, .029), f"{ten}_duoi_{n}", B)]
    den_lung = lambda P, m: m * (1 - .75 * (k := np.clip((P[:, 2] - .385) / .05, 0, 1) * (P[:, 1] > -.12))[:, None]) + np.array([.30, .115, .022]) * .75 * k[:, None]
    nv.hoa(ds, .0115, 7, .36, .018, .008, son=den_lung)
    dau = nv.hoa([
        Bau((0, -.215, .590), (.140, .128, .125), "dau", L), Bau((.070, -.255, .545), (.068, .070, .062), "dau", B), Bau((-.070, -.255, .545), (.068, .070, .062), "dau", B),
        Bau((0, -.325, .553), (.062, .070, .046), "dau", M["mom"]), Bau((0, -.300, .515), (.052, .068, .026), "ham", B),
    ], .0095, 5, .42, .007, .006)
    nv.cau((0, -.392, .578), (.026, .018, .019), "dau", M["mui"], "bong")
    x_mat = {f"mat_{b[1]}": mat_thu(nv, dau, .064, .612, .030, b) for b in HAI_BEN}
    for s in (1, -1):
        nv.dan(dau, (s * .060, -3, .665), (.016, .011, .004), "dau", B, vl="da", chi_tiet=2)
        nv.net(dau, [(s * x, -3, z) for x, z in ((.002, .541), (.018, .530), (.036, .532), (.050, .543))], [.004, .0042, .004, .002], "dau", "#2e1d18", noi=.001)
    # Lưỡi
    nv.ong(cong([(0, -.318, .521), (0, -.375, .512), (0, -.392, .485), (0, -.390, .462)], 8), [(.016, .005), (.020, .005), (.022, .005), (.022, .005), (.022, .005), (.021, .005), (.016, .004), (.005, .002)], "luoi", "#f0707a", "bong", 10, (1, 0, 0))
    for s, n in HAI_BEN:
        # Tai dựng, chóp hơi cụp
        nv.ong(cong([(s * .080, -.190, .672), (s * .108, -.186, .745), (s * .130, -.205, .800), (s * .138, -.240, .812)], 10),
               [(.050, .024), (.050, .022), (.046, .020), (.041, .018), (.036, .016), (.030, .014), (.024, .012), (.018, .010), (.011, .007), (.002, .002)], f"tai_{n}", (L, M["lung"]), "da", 12, (1, 0, -.35 * s))
        nv.ong(cong([(s * .082, -.212, .684), (s * .108, -.206, .742), (s * .127, -.219, .785)], 7),
               [(.030, .007), (.032, .007), (.029, .007), (.024, .006), (.017, .006), (.010, .005), (.002, .002)], f"tai_{n}", "#f0b49a", "da", 10, (1, 0, -.35 * s))
        for ten, c in (("truoc", CT), ("sau", CS)):
            for k in (-1, 0, 1):
                nv.cau((s * c[2][0] + k * .021, c[2][1] - .060 + abs(k) * .006, .020), (.012, .016, .015), f"{ten}_duoi_{n}", B, chi_tiet=2)
    # Đuôi cong vòng trên lưng
    nv.ong(cong([(0, .235, .375), (0, .300, .430), (.005, .320, .515), (.015, .265, .575), (.028, .200, .555), (.034, .185, .505)], 18),
           [.026, .034, .040, .044, .047, .048, .048, .047, .046, .044, .042, .039, .035, .031, .026, .020, .012, .003],
           [(0, "duoi_1"), (.25, "duoi_1"), (.45, "duoi_2"), (.65, "duoi_2"), (.85, "duoi_3")], lambda i, j: B if i > 12 else L if i > 2 else M["lung"], "da", 12)
    # Vòng cổ và lục lạc
    vong = [(.100 * sin(g), -.160 - .096 * cos(g), .455 - .034 * cos(g)) for g in np.linspace(0, tau, 29)]
    nv.ong(vong, (((.015, .008),) * 29), "co", M["vong"], canh=8, ngang=(0, -.33, 1))
    nv.cau((0, -.268, .398), (.021, .020, .021), "co", "#f4c23a", "bong")
    nv.cau((0, -.287, .392), (.004, .004, .010), "co", "#3a2a18", chi_tiet=2)
    x = {
        "goc": ((0, .04, 0), (0, .04, .12), None), "hong": ((0, .18, .33), (0, -.02, .33), "goc"), "nguc": ((0, -.02, .33), (0, -.13, .38), "hong"),
        "co": ((0, -.13, .39), (0, -.185, .50), "nguc"), "dau": ((0, -.185, .515), (0, -.215, .70), "co"), "ham": ((0, -.235, .525), (0, -.36, .512), "dau"),
        "luoi": ((0, -.318, .521), (0, -.390, .470), "ham"), "duoi_1": ((0, .235, .375), (0, .315, .47), "hong"),
        "duoi_2": ((0, .315, .47), (.012, .285, .568), "duoi_1"), "duoi_3": ((.012, .285, .568), (.034, .185, .51), "duoi_2"), **x_mat,
    }
    chan = []
    for ten, c, cha in (("truoc", CT, "nguc"), ("sau", CS, "hong")):
        for s, n in HAI_BEN:
            x[f"{ten}_tren_{n}"] = (ben(s, c[0]), ben(s, c[1]), cha)
            x[f"{ten}_duoi_{n}"] = (ben(s, c[1]), ben(s, c[2]), f"{ten}_tren_{n}")
            chan.append((f"{ten}_tren_{n}", f"{ten}_duoi_{n}", ben(s, c[2]), (0, 1, 0) if ten == "truoc" else (0, -1, 0)))
    for s, n in HAI_BEN:
        x[f"tai_{n}"] = ((s * .080, -.190, .672), (s * .130, -.205, .80), "dau")
    nv.xuong = x
    nv.dung_xuong()

    def vay_duoi(p, t, so, bien):
        for i in range(3):
            p.xoay(f"duoi_{i + 1}", 0, bien * (.5 + .25 * i) * sin(tau * so * t - i * .5), 0)

    def dung(p, t):
        h = sin(tau * t)
        tho_ = sin(tau * 4 * t)
        p.gian("nguc", 1 + .012 * tho_, 1)
        p.xoay("dau", .02 * tho_, .10 * h, .08 * h)
        p.xoay("ham", .16 + .05 * tho_)
        p.xoay("luoi", .10 * tho_)
        vay_duoi(p, t, 5, .45)
        for s, n in HAI_BEN:
            p.xoay(f"tai_{n}", 0, s * .06 * sin(tau * t - .8))
        chop_mat(p, t, (.3, .72))

    def chay(p, t):
        buoc_bon_chan(p, t, chan, .085, .055, .018, (0, .5, .5, 0))
        p.xoay("hong", .05 * sin(2 * tau * t))
        p.xoay("nguc", -.06 * sin(2 * tau * t))
        p.xoay("dau", .06 * sin(2 * tau * t - .5))
        p.xoay("ham", .18)
        p.xoay("luoi", .25 * sin(2 * tau * t - 1))
        vay_duoi(p, t, 1, .30)
        for s, n in HAI_BEN:
            p.xoay(f"tai_{n}", -.25 - .20 * sin(2 * tau * t - 1), 0)

    def sua(p, t):
        """Chúi người mừng chủ, sủa ba tiếng."""
        moi = muot(0, .15, t) - muot(.85, 1, t)
        gau = sum(max(0, 1 - abs(t - x_) / .055) for x_ in (.30, .48, .66))
        p.doi("goc", y=.02 * moi, z=-.02 * moi + .022 * gau)
        p.xoay("hong", .16 * moi - .05 * gau)
        for tren, d_, c, k in chan:
            truoc = tren.startswith("truoc")
            p.voi(tren, d_, (c[0] * (1 + .15 * moi), c[1] - (.05 * moi if truoc else 0), c[2]), k)
        p.xoay("co", -.12 * moi - .14 * gau)
        p.xoay("dau", -.08 * moi - .16 * gau, .10 * moi * sin(tau * t))
        p.xoay("ham", .10 + .42 * gau)
        p.xoay("luoi", -.2 * gau)
        vay_duoi(p, t, 9, .55)
        for s, n in HAI_BEN:
            p.xoay(f"tai_{n}", -.30 * gau, 0)
            p.gian(f"mat_{n}", 1, 1 - .5 * min(1, gau))

    nv.ghi("Dung tho", dung, 72)
    nv.ghi("Chay", chay, 14)
    nv.ghi("Sua mung", sua, 60)
    nv.luu()


TAT_CA = {"bac-nong-dan": bac_nong_dan, "co-gai-ganh-hang": co_gai_ganh_hang, "cau-be-chan-trau": cau_be_chan_trau,
          "trau": trau, "ga-trong": ga_trong, "vit": vit, "cho-co": cho_co}

if __name__ == "__main__":
    chon = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else CHON
    for ten in chon or TAT_CA:
        TAT_CA[ten]()
