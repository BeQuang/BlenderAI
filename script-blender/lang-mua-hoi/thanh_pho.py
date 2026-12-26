"""Phố Thị và Phố Cổ: nhà ống, cao ốc, chợ lớn, nhà thờ, công trình, đồ ngoài đường. Xuất thanh-pho.glb."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kien_truc import bon_nuoc, cua_cuon, cua_di, lan_can, ong_nuoc
from pho_that import *
from giam_tai import giam
from mat_sau import cua_sau, ong_sau, so_sau

don_canh()
mac_dinh(mau_o={"mau": "#8d2f2a", "tuong": "#d9c49a"}, nau="go-tron", be="voi", trang="voi", xam="be-tong", do="dat-nung", vang="voi", xanh_la="son", xanh="son")
TR, XAM, DA = "#f7f2e6", "#8d949a", "#bdb5a6"


def bien_hieu(k, x, y, z, w, h, c, c2="#fff6dc", ry=0, chu=5):
    hop_nhe(k, c, x, y, z, w, h, .14, ry=ry, day=True)
    with k.tai(x, y, z, ry=ry), k.o("den"):
        n = max(2, int(w / h * 1.4))
        for i in range(n):
            tam(k, c2, -w * .42 + (i + .5) * w * .84 / n, 0, .08, w * .84 / n * .62, h * .5)


# ===== NHÀ ỐNG THÀNH PHỐ: 5,6 m mặt tiền, sâu 9 m =====
def nha_ong(ten, tang, mai, tret, lau, chu_bien, mau_bien, xem, doc=None, khung=NHOM_TRANG, bat=("#2f5d74", "#d8d2c0"), rao="sat", go="#4d3527"):
    """Nhà ống. tret: mo (tiệm mở cửa), kinh, cuon, go. lau: kiểu mặt tiền từng lầu: ban-cong, lo-gia, cua-so, phap."""
    k = giam(Nha(ten))
    k.mau_san = {"tuong": xem}
    k.doi = Nha.doi | {"voi": "vua-min", "vua-min": "vua-min"}  # nhà mới quét sơn nước, không tróc như vôi
    W, D, T = 5.6, 9, 3.1
    H, z = T * tang, D / 2
    lo, sau_nay = [], []
    mo = lambda x, w, y, h: lo.append((x - w / 2 + W / 2, x + w / 2 + W / 2, y, y + h))
    # --- tầng trệt
    if tret == "go":
        for x in (-1.7, 0, 1.7):
            mo(x, 1.3, .12, 2.35)
            cua_van(k, x, .12, z - .06, 1.3, 2.35, 2, go, "son", chop=True)
    elif tret == "cuon":
        mo(-.75, 3.3, .12, 2.4)
        cua_cuon(k, -.75, .12, z - .1, 3.3, 2.4, c="#7f8987")
        mo(1.85, 1.2, .12, 2.4)
        cua_di(k, 1.85, .12, z - .06, 1.2, 2.4, canh=1, c=go, chat="son", kinh=.45)
    elif tret == "kinh":
        mo(0, 4.8, .12, 2.4)
        o_cua(k, 0, 1.32, z, 4.8, 2.4, cot=4, hang=2, c=khung, sau=.12, sang=0, rem=.0, t=.07)
        with k.chat("thep"):
            for s in (1, -1):
                k.ong("#c9ccca", [(s * .12, .85, z - .03), (s * .12, 1.5, z - .03)], .018, 6)
    else:
        mo(0, 4.8, .12, 2.4)
        hoc(k, 0, .12, z - .2, 4.8, 2.4, 1.7)
        with k.chat("son"):
            k.hop("#7f8987", 0, 2.4, z - .1, 4.8, .3, .2, vat=.03)
            for i in range(4):
                thanh(k, "#7f8987", 0, 2.24 - i * .07, z - .12, 4.7, .06, .03)
            for j in range(4):  # kệ hàng
                thanh(k, "#6b5a45", -.5, .45 + j * .48, z - 1.72, 3.6, .035, .34)
                with k.chi("gan"):
                    x = -2.25
                    while x < 1.15:
                        w, h = rgb.uniform(.1, .28), rgb.uniform(.15, .38)
                        thanh(k, ("#8f3b30", "#b8904a", "#3e6276", "#4f7050", "#c9c2ae", "#7a4b62", "#a8693c")[rgb.integers(7)], x + w / 2, .47 + j * .48 + h / 2, z - 1.7, w * .92, h, .22)
                        x += w
            k.hop("#7b5c40", 1.55, .6, z - .75, 1.1, .95, .5, vat=.02)
            for i in range(3):  # thùng hàng bày ra cửa
                k.hop(("#9a7448", "#a5814f", "#4c6d78")[i], -1.9 + i * .62, .3, z - .42, .52, .36, .4, vat=.015)
        with k.o("den"), k.chat("kinh"):
            tam(k, "#e9e4d2", 0, 2.5, z - 1.0, 1.4, .12, rx=math.pi / 2)
    with k.chat("be-tong"):
        k.hop("#8f887b", 0, .06, z + .1, W, .12, .5, vat=.015)
        for s in (1, -1):  # chân trụ ốp đá
            k.hop("#77706a", s * (W / 2 - .15), .55, z + .08, .34, 1.1, .2, vat=.01)
    # --- các lầu
    for t, kieu in enumerate(lau, 1):
        y = t * T + .1
        with k.chat("be-tong"):
            k.hop(VUA, 0, y, z + .09, W + .06, .18, .2, vat=.02)
        if kieu == "phap":
            for x in (-1.6, 0, 1.6):
                mo(x, .94, y + .5, 2.0)
                o_cua(k, x, y + 1.5, z, .94, 2.0, cot=2, hang=2, c="#d9d2bf", sau=.16)
                with k.chat("be-tong"):
                    for s in (1, -1):
                        k.hop(VUA, x + s * .56, y + 1.5, z + .03, .12, 2.1, .08, vat=.012)
                    k.hop(VUA, x, y + 2.62, z + .06, 1.36, .14, .16, vat=.03).hop(VUA, x, y + .43, z + .08, 1.3, .1, .2, vat=.02)
                    k.hop(VUA, x, y + 2.74, z + .04, .3, .22, .12, vat=.03)
                with k.chat("son"):
                    for s in (1, -1):
                        with k.tai(x + s * .62, y + 1.5, z + .1, ry=-s * .16):
                            for e in (.03, .45):
                                thanh(k, go, s * e, 0, 0, .05, 1.96, .04)
                            for e in (-.95, 0, .95):
                                thanh(k, go, s * .24, e, 0, .4, .07, .04)
                            with k.chi("xa"):
                                tam(k, tron(go, "#1d2a25", .25), s * .24, 0, .01, .4, 1.9)
                            with k.chi("gan"):
                                for j in range(18):
                                    if j not in (8, 9):
                                        thanh(k, go, s * .24, -.88 + j * .1035, 0, .38, .07, .012, rx=.6)
        elif kieu == "ban-cong":
            mo(-.75, 2.9, y + .1, 2.4)
            o_cua(k, -.75, y + 1.3, z, 2.9, 2.4, cot=4, hang=2, c=khung, sau=.14, rem=.6)
            with k.chat("be-tong"):
                k.hop(VUA, 0, y + .02, z + .58, W - .1, .16, 1.1, vat=.02)
                k.hop("#8a8274", 0, y - .08, z + .56, W - .5, .05, .9, vat=.01)
            for a, b in (((-W / 2 + .1, z + 1.08), (W / 2 - .1, z + 1.08)), ((-W / 2 + .1, z + .12), (-W / 2 + .1, z + 1.08)), ((W / 2 - .1, z + 1.08), (W / 2 - .1, z + .12))):
                lan_can(k, a, b, .95, y + .1, rao if rao != "xen" else ("sat", "kinh")[t % 2])
            cuc_nong(k, 1.75, y + .35, z, 0)
            for i, x in enumerate((-2.35, 1.0, 2.3)[: 2 + t % 2]):
                chau_cay(k, x, y + .1, z + .85, .6 + .15 * (i % 2))
            if t % 2:  # dây phơi
                with k.chat("son"):
                    thanh(k, "#b9bab6", 0, y + 2.3, z + .8, 4.2, .02, .02)
                    for i, c in enumerate(("#8f4b45", "#d9d5c9", "#4a6076", "#b9a27a", "#d3cfc4")):
                        x, h = -1.5 + i * .55, (.7, .62, .85, .55, .75)[i]
                        V = [(x + u * .2 * (1 + .25 * v), y + 2.29 - v * h, z + .8 + .03 * math.sin(u * 5 + i + v)) for v in (0, 1) for u in (-1, -.33, .33, 1)]
                        k.them(V + V, [[4 + j, 5 + j, 1 + j, j] for j in range(3)] + [[8 + j, 9 + j, 13 + j, 12 + j] for j in range(3)], c)
        elif kieu == "lo-gia":
            mo(0, 4.8, y + .1, 2.6)
            hoc(k, 0, y + .1, z - .2, 4.8, 2.6, 1.0, "#cdc5b4", "#8b7a68")
            o_cua(k, -.9, y + 1.2, z - 1.12, 2.4, 2.2, cot=3, hang=2, c=khung, sau=.05, rem=.6)
            o_cua(k, 1.5, y + 1.5, z - 1.12, 1.2, 1.2, cot=2, c=khung, sau=.05)
            lan_can(k, (-2.4, z - .08), (2.4, z - .08), .95, y + .1, rao if rao != "xen" else "kinh")
            cuc_nong(k, 1.6, y + .12, z - 1.15)
            chau_cay(k, -2.0, y + .1, z - .45, .8)
            chau_cay(k, .55, y + .1, z - .4, .55)
        else:
            for x in (-1.35, 1.35):
                mo(x, 1.6, y + .85, 1.45)
                o_cua(k, x, y + 1.575, z, 1.6, 1.45, cot=2, c=khung, song=True, be=VUA)
                with k.chat("be-tong"):
                    k.hop(VUA, x, y + 2.42, z + .26, 1.95, .09, .56, vat=.015)
            cuc_nong(k, 0, y + .55, z)
    cao = H + .2 + (0 if mai == "ngoi" else 1.15 if tret == "go" else .95)
    cao_hong = H + (.2 if mai == "ngoi" else .86)
    vach(k, (-W / 2, z), (W / 2, z), cao, lo=lo, oc=.62, sau=.2, ban=.42)
    with k.chat("voi"), k.o("tuong"):
        for s in (1, -1):
            k.hop("#f3f3f3", s * (W / 2 - .15), H / 2 + .1, z + .05, .3, H + .2, .14, vat=.015)
    # --- hai bên hông và lưng
    for s in (1, -1):
        lh = [(q, q + .75, t * T + 1.3, t * T + 2.2) for t in range(1, tang) for q in ((2.0, 5.6) if t % 2 else (5.6,))]
        a, b = ((W / 2, z), (W / 2, -z)) if s > 0 else ((-W / 2, -z), (-W / 2, z))
        dat, ry = vach(k, a, b, cao_hong, lo=lh, oc=.9, ban=.6)
        for q in lh:
            o_cua(k, *dat((q[0] + q[1]) / 2, (q[2] + q[3]) / 2), .75, .9, ry, cot=1, hang=2, c=khung)
    ls = [(q, q + 1.0, t * T + 1.1, t * T + 2.2) for t in range(tang) for q in (.7, 3.6)]
    dat, ry = vach(k, (W / 2, -z), (-W / 2, -z), cao_hong, lo=ls, oc=.9, ban=.65)
    for i, q in enumerate(ls):
        o_cua(k, *dat((q[0] + q[1]) / 2, (q[2] + q[3]) / 2), 1.0, 1.1, ry, cot=2, c=khung)
        if i % 3 == 1:
            cuc_nong(k, *dat(2.6, q[2] - .1), ry, gon=True)
    ong_nuoc(k, W / 2 - .7, -z - .06, 0, H)
    ong_nuoc(k, W / 2 - .42, z + .17, 3.3, H, .04)
    with k.chat("son"), k.chi("gan"):  # bó dây điện thoại vắt ngang mặt tiền, hộp điện
        for i in range(4):
            k.ong("#26282a", [(x, 3.42 + i * .035 - (.12 + .03 * i) * math.sin((x / W + .5) * math.pi), z + .23 + i * .012) for x in np.linspace(-W / 2, W / 2, 7)], .012, 4)
        k.hop("#a3a7a1", W / 2 - .5, 3.62, z + .22, .3, .42, .14, vat=.012)
    # --- mái bạt, biển hiệu
    if tret != "go":
        bat_che(k, z, W - .2, *bat)
    else:
        with k.chat("be-tong"):
            k.hop(VUA, 0, 2.6, z + .5, W + .06, .1, 1.0, vat=.02)
            for s in (1, -1):
                k.hop(VUA, s * 2.3, 2.4, z + .3, .12, .3, .5, vat=.03)
    bien(k, chu_bien, 0, 2.92, z + .24, W - .3, .62, mau_bien)
    # --- mái
    if mai == "ngoi":
        mai_hai_doc(k, W, D, H + .2, 1.9, .3, .3, 12, c="#8f4e3a", vien="#8b6a55")
        with k.chat("son"):  # máng xối
            k.ong("#8f9692", [(-W / 2 - .25, H + .02, z + .33), (W / 2 + .25, H + .02, z + .33)], .055, 6)
    else:
        h = .95 if tret != "go" else 1.15
        with k.chat("be-tong"):
            k.hop("#8d8271", 0, H + .2, 0, W - .3, .06, D - .3, vat=.01)
        with k.chat("voi"), k.o("tuong"):
            for s in (1, -1):
                k.hop("#ececec", s * (W / 2 - .09), H + .5, 0, .16, .7, D - .02, vat=.01)
            k.hop("#ececec", 0, H + .5, -z + .09, W - .3, .7, .16, vat=.01)
            k.hop("#f6f6f6", 0, H + .2 + h / 2, z - .09, W - .02, h - .01, .16, vat=.01)
            k.hop("#f0f0f0", -.9, H + 1.2, -2.4, 3, 2.1, 3, vat=.01)
        with k.chat("be-tong"):
            for s in (1, -1):
                k.hop("#a8a091", s * (W / 2 - .08), H + .88, 0, .22, .06, D, vat=.015)
            k.hop("#a8a091", 0, H + .88, -z + .08, W, .06, .22, vat=.015)
            k.hop(VUA, 0, H + .24 + h, z - .06, W + .06, .1, .26, vat=.02)
        if tret == "go":  # trán tường kiểu Pháp
            a = np.linspace(0, math.pi, 13)
            with k.chat("voi"), k.o("tuong"):
                V = [(math.cos(q) * 1.3, H + 1.38 + math.sin(q) * .62, z + r) for r in (.02, -.14) for q in a]
                k.them(V, [list(range(13)), list(range(13, 26))[::-1]], "#f6f6f6")
            with k.chat("be-tong"):
                k.ong(VUA, [(math.cos(q) * 1.3, H + 1.38 + math.sin(q) * .62, z - .05) for q in a], .07, 6)
                for s in (1, -1):
                    k.tien(VUA, [(H + 1.35, .13), (H + 1.42, .16), (H + 1.55, .08), (H + 1.78, .17), (H + 1.9, .1), (H + 2.0, .02)], 8, tam=(s * 2.45, z - .06))
        # tum cầu thang, mái tôn che sân thượng, bồn nước
        with k.chat("son"):
            k.hop("#5f6d6c", -1.4, H + 1.2, -.88, .85, 1.95, .05, vat=.01)
        with k.chat("ton"):
            c = "#8a9a9c" if tret != "go" else "#8d6a5c"
            if tret != "go":
                k.hop(c, -.4, H + 2.2, .95, 4.7, .035, 4.4, rx=.05, vat=.005)
            k.hop(c, -.9, H + 2.33, -2.4, 3.3, .04, 3.3, rx=.02, vat=.005)
        if tret != "go":
            with k.chat("son"):
                for x in (-2.55, 1.8):
                    thanh(k, SAT, x, H + 1.2, 3.0, .06, 1.9, .06)
                    thanh(k, SAT, x, H + 2.15, .95, .05, .06, 4.3, rx=.05)
        bon_nuoc(k, 1.72, H + .24, -2.6, ry=math.pi / 2)
        for i in range(3):
            chau_cay(k, (2.2, 1.5, -2.3)[i], H + .24, 3.9 - (i == 1) * .1, .8, 20)
    if doc:  # biển dọc chìa ra đường trên hai tay sắt
        y = H * .62
        with k.chat("son"):
            k.hop("#b9bbb8", W / 2 - .1, y, z + 1.52, .16, 2.5, 1.0, vat=.015)
            for s in (1, -1):
                tam(k, doc[1], W / 2 - .1 + s * .083, y, z + 1.52, .92, 2.42, s * math.pi / 2)
            for q in (.8, -.8):
                thanh(k, SAT, W / 2 - .1, y + q, z + .55, .04, .04, 1.1)
        for s in (1, -1):
            for i, m in enumerate(doc[0]):
                chu(k, m, W / 2 - .1 + s * .09, y + 1.0 - (i + .3) * 2.2 / len(doc[0]), z + 1.52, min(.42, 1.5 / len(doc[0])), "#f4ecd8", .8, s * math.pi / 2)
    nhe_xong(k)


nha_ong("pho-a", 3, "bang", "mo", ("cua-so", "ban-cong"), "TẠP HOÁ CÔ BA", "#2d6350", "#cdbb92")
nha_ong("pho-b", 4, "ngoi", "kinh", ("ban-cong", "cua-so", "ban-cong"), "CÀ PHÊ PHỐ", "#4a3024", "#bcc4b6", (("TRÀ", "BÁNH"), "#8a2f28"), khung=NHOM_DEN, bat=("#5a3a2c", "#cfc4ac"), rao="kinh")
nha_ong("pho-c", 5, "bang", "cuon", ("cua-so", "ban-cong", "lo-gia", "ban-cong"), "SỬA ĐIỆN TỬ", "#29527a", "#d3cbb9", (("IN", "ẢNH"), "#8f2b26"), khung="#8a8f8e", bat=("#8c3b30", "#d8d2c0"), rao="xen")
nha_ong("pho-d", 2, "bang", "go", ("phap",), "TIỆM MAY ÁO DÀI", "#5b2a26", "#cfa95c", go="#3d5f55")
nha_ong("pho-e", 3, "ngoi", "cuon", ("lo-gia", "cua-so"), "CƠM TẤM", "#a8382c", "#b9c7c4", bat=("#a8482f", "#dcd2b4"), go="#54423a")

# ===== CHUNG CƯ =====
# Khu tập thể, chung cư kiểu thật: ban công xen lô gia, chuồng cọp cơi nới, đồ phơi, cục nóng, tường ố dọc ống nước
k = Nha("chung-cu")
giam(k, sai=.014, be=.16, chia=4)
k.mau_san = {"tuong": "#cdb98f"}
k.doi = Nha.doi | {"voi": "vua-min", "vua-min": "vua-min"}
W, D, H = 26, 11, 33
B = W / 8
QUANAO = ("#8f4b45", "#d9d5c9", "#4a6076", "#b9a27a", "#6d5470", "#c8c4b8", "#55705f")
for m in (1, -1):
    lo = []
    with k.tai(0, 0, 0, ry=0 if m > 0 else math.pi):
        z = D / 2
        for t in range(1, 11):
            y = t * 3 + .2
            for i in range(8):
                x = -W / 2 + (i + .5) * B
                if i % 2:  # ban công chìa
                    lo.append((x - 1.15 + W / 2, x + 1.15 + W / 2, y, y + 2.35))
                    o_cua(k, x, y + 1.175, z, 2.3, 2.35, cot=3, hang=1, c=(NHOM_TRANG, "#7c8a86")[rgb.integers(2)], sau=.18, rem=.55, sang=.1, gon=True)
                    cn = VUA if rgb.random() < .75 else ("#a9b8a8", "#c5a98a")[rgb.integers(2)]
                    with k.chat("be-tong"):
                        thanh(k, VUA, x, y - .06, z + .66, 2.75, .14, 1.42)
                        thanh(k, cn, x, y + .3, z + 1.33, 2.75, .6, .1)
                        for s in (1, -1):
                            thanh(k, cn, x + s * 1.33, y + .48, z + .66, .09, .96, 1.4)
                    chuong = rgb.random() < .28 and m > 0  # mặt sau ít ai nhìn, bớt chi tiết
                    with k.chat("son"):
                        cs = ("#4b5554", "#8a8d88", "#5a6f66")[rgb.integers(3)]
                        for v in ((.72, .96) if not chuong else (.96, 1.6, 2.5)):
                            thanh(k, cs, x, y + v, z + 1.33, 2.7, .04, .04)
                        if chuong:
                            for q in range(5):
                                thanh(k, cs, x - 1.3 + q * .65, y + 1.55, z + 1.33, .022, 1.9, .022)
                            for s in (1, -1):
                                thanh(k, cs, x + s * 1.32, y + 2.5, z + .68, .04, .04, 1.3)
                                thanh(k, cs, x + s * 1.32, y + 1.6, z + .68, .03, .03, 1.3)
                            k.hop(("#7d8a8c", "#8d6353")[rgb.integers(2)], x, y + 2.62, z + .75, 2.85, .03, 1.38, rx=.08, vat=.004)
                        elif rgb.random() < (.75 if m > 0 else .4):
                            thanh(k, "#b9bab6", x, y + 2.2, z + 1.05, 2.4, .02, .02)
                            Q, C, u = [], [], x - 1.1
                            while u < x + .8:
                                w, h = rgb.uniform(.3, .5), rgb.uniform(.5, 1.0)
                                c = mau(QUANAO[rgb.integers(7)])
                                Q.append([(u, y + 2.2 - h, z + 1.09), (u + w * .95, y + 2.2 - h, z + 1.03), (u + w * .85, y + 2.2, z + 1.05), (u + w * .1, y + 2.2, z + 1.05)])
                                C.append([c * .8, c * .7, c, c])
                                u += w + rgb.uniform(.02, .3)
                            lat(k, Q, C)
                    if rgb.random() < .16:
                        chau_cay(k, x + rgb.uniform(-1, 1), y + .62, z + 1.33, .5, 7)
                else:  # cửa sổ, cục nóng
                    lo.append((x - .85 + W / 2, x + .85 + W / 2, y + .85, y + 2.25))
                    o_cua(k, x, y + 1.55, z, 1.7, 1.4, cot=2, c=NHOM_TRANG, sau=.16, sang=.12, rem=.5, gon=True)
                    with k.chat("be-tong"):
                        thanh(k, VUA, x, y + 2.36, z + .24, 2.1, .08, .48)
                    if rgb.random() < .6:
                        cuc_nong(k, x + rgb.choice([-.5, .5]), y + .1, z, gon=True)
            with k.chat("be-tong"):
                thanh(k, VUA, 0, y - .07, z + .04, W, .16, .1)
        for i in range(1, 8):
            if i % 2 == 0:
                with k.chat("son"):
                    thanh(k, "#9a9a90", -W / 2 + i * B - .1, H / 2 + 1.5, z + .09, .11, H - 3, .11)
        vach(k, (-W / 2, z), (W / 2, z), H - 3.2, 3.2, [(a, b, c - 3.2, d - 3.2) for a, b, c, d in lo], oc=2.8, ban=.55)
for s in (1, -1):
    a, b = ((W / 2, D / 2), (W / 2, -D / 2)) if s > 0 else ((-W / 2, -D / 2), (-W / 2, D / 2))
    lo = [(q - .55, q + .55, t * 3 - 2.1 , t * 3 - .7) for t in range(1, 11) for q in (2.5, 5.5, 8.5)]
    dat, ry = vach(k, a, b, H - 3.2, 3.2, lo, oc=2.4, ban=.7)
    for u0, u1, v0, v1 in lo:
        o_cua(k, *dat((u0 + u1) / 2, (v0 + v1) / 2), 1.1, 1.4, ry, cot=2 if u0 < 4 or u0 > 6 else 1, sau=.16, sang=.12, rem=.4, gon=True)
# tầng trệt: hàng quán
lo = [(i * (W + .8) / 8 + .3, (i + 1) * (W + .8) / 8 - .3, 0, 2.6) for i in range(8)]
X, z = W / 2 + .4, D / 2 + .4
for m in (0, 1):
    with k.tai(0, 0, 0, ry=m * math.pi):
        for i, (u0, u1, _, _) in enumerate(lo):
            x = (u0 + u1) / 2 - X
            if i in (3, 4) or (i + m) % 3 == 0:
                o_cua(k, x, 1.3, z, u1 - u0, 2.6, cot=4, hang=2, c=NHOM_DEN, sau=.18, sang=.25, rem=.1)
            else:
                cua_cuon(k, x, 0, z - .14, u1 - u0, 2.6, c=("#7f8987", "#6f8290", "#8f8a7a")[i % 3])
            if i not in (3, 4):
                bien(k, ("BÚN CHẢ", "GIẶT LÀ", "TẠP HOÁ", "", "", "NHÀ THUỐC", "CẮT TÓC", "CƠM NHÀ")[i], x, 2.86, z + .08, 2.7, .46, ("#8f3b30", "#33607a", "#2d6350", "", "", "#2c6b4d", "#3a3d3f", "#a5662b")[i])
        vach(k, (-X, z), (X, z), 3.2, 0, lo, "#a39885", "be-tong", "goc", 1.0, ban=.4)
for s in (1, -1):
    a, b = ((X, z), (X, -z)) if s > 0 else ((-X, -z), (-X, z))
    vach(k, a, b, 3.2, 0, (), "#a39885", "be-tong", "goc", 1.2, ban=.5)
with k.chat("be-tong"):
    k.hop(VUA, 0, 3.25, 0, W + .9, .14, D + .9, vat=.02)
    k.hop("#8f887b", 0, .06, D / 2 + .55, W + .8, .12, .9, vat=.02)
    k.hop(VUA, 0, 3.12, D / 2 + .8, 6.2, .14, 1.2, vat=.02)  # mái sảnh
bien(k, "CHUNG CƯ HOÀ BÌNH", 0, 3.75, D / 2 + .55, 8, .85, "#2b5a55")
noc_nha(k, W, D, H, .8)
with k.chat("voi"), k.o("tuong"):
    k.hop("#e9e9e9", -6, H + 1.9, 0, 5, 3.4, 5, vat=.02)
with k.chat("be-tong"):
    k.hop(VUA, -6, H + 3.63, 0, 5.5, .14, 5.5, vat=.02)
for i in range(3):
    bon_nuoc(k, 2.2 + i * 3, H + .1, (1.6, -1.4)[i % 2], ry=.0)
with k.chat("son"):
    for x in (-1, 12):  # ăng ten
        k.ong("#7c7f7d", [(x, H, 3), (x, H + 3, 3)], .03, 5)
        for q in range(5):
            thanh(k, "#7c7f7d", x, H + 2.2 + q * .18, 3, 1.2 - q * .12, .02, .02)
nhe_xong(k, xa=5000)

# ===== CAO ỐC VĂN PHÒNG KÍNH =====
k = Nha("cao-oc-1")
W, D, H = 18, 18, 58
with k.chat("be-tong"):
    k.hop("#8f8c86", 0, .1, 0, 20, .2, 20, vat=.03)
    for s in (1, -1):  # cột ốp đá quanh sảnh
        for q in (1, -1):
            k.hop("#77736c", s * 9.4, 2.4, q * 9.4, 1.1, 4.4, 1.1, vat=.03)
    for ry, L, xa in bon_mat(20, 20):
        with k.tai(0, 0, 0, ry=ry):
            for x in (-4.7, 0, 4.7):
                if not (ry == 0 and x == 0):
                    k.hop("#8a867e", x, 2.2, xa - .35, .7, 4.2, .6, vat=.03)
            for i in range(8):  # tấm đá ốp dải trên sảnh, có khe
                k.hop("#a5a29a", -8.75 + i * 2.5, 4.35, xa - .35, 2.46, .9, .6, vat=.02, lech=.08)
    k.hop("#8d8982", 0, 4.6, 0, 19.4, .3, 19.4, vat=.03)
vach_kinh(k, 18.8, 18.8, .2, 3.9, 12, 1, c=NHOM_DEN, ran=0, sang=.3, doc=.08)
with k.chat("son"):  # mái đón kính thép ở cửa chính
    k.hop("#54595a", 0, 3.55, 9.4, 6.4, .18, 1.0, vat=.02)
    for x in (-1.5, -.5, .5, 1.5):
        k.ong("#c9ccca", [(x, 1.0, 9.58), (x, 1.9, 9.58)], .025, 6)
for y0, y1, t in ((4.75, 31, 8), (33, 57.2, 7)):
    vach_kinh(k, W - 1, W - 1, y0, y1, 11, t, c="#9fa6a8", doc=.2, ran=.26, trong="#86a9ba")
with k.chat("son"):
    for ry, L, xa in bon_mat(W - 1, W - 1):  # tầng kỹ thuật lam chớp
        with k.tai(0, 0, 0, ry=ry):
            tam(k, "#3a4042", 0, 32, xa - .1, L, 2)
            for i in range(9):
                thanh(k, "#878d8e", 0, 31.15 + i * .21, xa + .03, L, .05, .16, rx=.4)
for s in (1, -1):  # bốn góc ốp nhôm giật cấp
    for q in (1, -1):
        with k.chat("son"):
            k.hop("#b9bdbc", s * (W / 2 - .3), 31, q * (W / 2 - .3), .9, 52.6, .9, vat=.03, chia=5)
            for t in range(17):
                thanh(k, "#7d8384", s * (W / 2 - .3), 5.6 + t * 3.15, q * (W / 2 - .3), .94, .05, .94)
with k.chat("son"):
    k.hop("#b4b8b7", 0, 57.8, 0, W + .4, 1.2, W + .4, vat=.05, chia=5)
    k.hop("#8d9394", 0, 58.7, 0, W + .1, .6, W + .1, vat=.05, chia=5)
    for ry, L, xa in bon_mat(W, W):  # lam chắn mái
        with k.tai(0, 0, 0, ry=ry):
            for i in range(25):
                thanh(k, "#a9aeae", -L / 2 + .2 + i * (L - .4) / 24, 59.5, xa - .1, .08, 1.3, .3)
            thanh(k, "#a9aeae", 0, 60.15, xa - .1, L, .1, .34)
with k.chat("be-tong"):
    k.hop("#8d8a84", 0, 59.03, 0, W - .3, .06, W - .3, vat=.01)
vach_kinh(k, 10.4, 10.4, 59, 65.2, 6, 2, c="#9fa6a8", sang=.1, trong="#86a9ba")
with k.chat("son"):
    k.hop("#b4b8b7", 0, 65.6, 0, 11, .8, 11, vat=.05)
    for i in range(3):
        for s in (1, -1):
            k.ong("#a8443a", [(s * .8 * (1 - i / 3) + s * .1, 66, -.5), (0, 70, 0)], .05, 4)
    k.ong("#c9c4bb", [(0, 66, 0), (0, 70, 0)], [.24, .2], 8).ong("#a8443a", [(0, 70, 0), (0, 73, 0)], [.17, .12], 8).ong("#c9c4bb", [(0, 73, 0), (0, 75.9, 0)], [.09, .05], 6)
    with k.tai(2.6, 67, 2, rx=.9, ry=.6):  # chảo thu phát
        k.tien("#d3d3cd", [(-.25, .1), (-.18, .5), (0, .85), (.02, .85), (-.12, .45), (-.18, .05)], 10)
    k.ong("#6f7472", [(2.6, 66, 2), (2.6, 66.9, 2)], .08, 6)
    # cần treo gondola lau kính
    k.hop("#b98a35", 6.6, 59.6, 5, 1.6, 1.1, 1.2, vat=.03).ong("#b98a35", [(6.6, 60.1, 5), (6.9, 61.6, 6.5), (7.1, 61.4, 9.2)], .1, 6)
may_mai(k, -6.8, 59.05, -5, math.pi / 2)
may_mai(k, -6.8, 59.05, 0, math.pi / 2)
may_mai(k, -6.8, 59.05, 5, math.pi / 2)
with k.o("den"), k.chat("kinh"):
    k.cau("#ff5040", 0, 75.9, 0, .1, muc=1)
nhe_xong(k, ao=2.4, xa=4500)


# ===== CAO ỐC ỐP ĐÁ, KHÁCH SẠN =====
def mat_o_thut(k, W, D, y0, y1, cot, cot_ben, tang, c, w=.66, h=.66, bo=(), chat="vua-min", khung=NHOM_DEN):
    """Mặt tiền ốp đá, cửa sổ thụt sâu có má. bo: các cột mặt trước chừa cho lô gia. Trả về chiều cao tầng."""
    hf = (y1 - y0) / tang
    for i, (ry, L, xa) in enumerate(bon_mat(W, D)):
        n = cot if i % 2 == 0 else cot_ben
        b, lo, Q, C, QD, CD = L / n, [], [], [], [], []
        with k.tai(0, 0, 0, ry=ry):
            for t in range(tang):
                for j in range(n):
                    x = -L / 2 + (j + .5) * b
                    ya = t * hf + hf * (1 - h) * .55
                    if i == 0 and j in bo:  # lô gia
                        lo.append((x - b * .44 + L / 2, x + b * .44 + L / 2, t * hf + .15, (t + 1) * hf - .25))
                        continue
                    ww, hh = b * w, hf * h
                    lo.append((x - ww / 2 + L / 2, x + ww / 2 + L / 2, ya, ya + hh))
                    den = rgb.random() < .1
                    for s in (0, 1):
                        x0 = x - ww / 2 + s * ww / 2
                        (QD if den else Q).append([(x0, y0 + ya, xa - .3), (x0 + ww / 2, y0 + ya, xa - .3), (x0 + ww / 2, y0 + ya + hh, xa - .3), (x0, y0 + ya + hh, xa - .3)])
                        (CD if den else C).append(mau_kinh(.4))
                    with k.chat("son"), k.chi("gan"):
                        thanh_det(k, khung, x, y0 + ya + hh / 2, xa - .27, .07, hh, .06)
                        thanh_det(k, khung, x, y0 + ya + hh * .74, xa - .27, ww, .06, .05)
                        for s in (1, -1):
                            thanh_det(k, khung, x + s * (ww / 2 - .03), y0 + ya + hh / 2, xa - .27, .06, hh, .06)
                            thanh_det(k, khung, x, y0 + ya + hh / 2 + s * (hh / 2 - .03), xa - .27, ww, .06, .06)
            with k.chat("kinh"), k.chi("gan"):
                lat(k, Q, C)
                with k.o("den"):
                    lat(k, QD, CD)
            vach(k, (-L / 2, xa), (L / 2, xa), y1 - y0, y0, lo, c, chat, "goc", 2.4, .3, .22, den=.12)
    return hf


def sanh_kinh(k, W, D, da, cot, cot_ben, h=4.4):
    """Khối đế: kính cao hai bên cửa, trụ ốp đá, gờ mái."""
    vach_kinh(k, W - .5, D - .5, .2, h - .6, cot * 2, 1, cot_ben * 2, NHOM_DEN, ran=0, sang=.35, doc=.08)
    with k.chat("be-tong"):
        k.hop("#8f8c86", 0, .1, 0, W, .2, D, vat=.03)
        for i, (ry, L, xa) in enumerate(bon_mat(W, D)):
            n = cot if i % 2 == 0 else cot_ben
            with k.tai(0, 0, 0, ry=ry):
                for j in range(n + 1):
                    if not (i == 0 and n % 2 == 0 and j == n // 2):
                        x = -L / 2 + .3 + j * (L - .6) / n
                        k.hop(da, x, h / 2 - .1, xa - .28, .55, h - .3, .5, vat=.025, lech=.06)
                        k.hop(tron(da, "#3a3630", .4), x, .45, xa - .26, .62, .6, .56, vat=.02)
                k.hop(da, 0, h - .3, xa - .28, L - .02, .62, .54, vat=.03)
        k.hop(tron(da, "#ffffff", .2), 0, h - .02, 0, W, .12, D, vat=.02)


k = Nha("cao-oc-2")
k.doi = Nha.doi | {"vua-min": "vua-min"}
W, D, H = 22, 15, 44
sanh_kinh(k, W + 2, D + 2, "#93836c", 8, 6)
hf = mat_o_thut(k, W, D, 4.4, H, 8, 5, 12, "#c3ae8a")
with k.chat("be-tong"):
    for t in range(1, 13):
        for ry, L, xa in bon_mat(W, D):
            with k.tai(0, 0, 0, ry=ry):
                thanh(k, "#cfc3a8", 0, 4.4 + t * hf - .1, xa + (.17 if t % 4 else .3), L + (.68 if t % 4 else 1.1), .2 if t % 4 else .32, .34 if t % 4 else .6)
    for ry, L, xa in bon_mat(W, D):  # trụ nổi chạy suốt chiều cao
        with k.tai(0, 0, 0, ry=ry):
            n = 4 if L > 16 else 1
            for j in range(n + 1):
                k.hop("#b39f7d", (j / n - .5) * (L - .5), 24, xa + .12, .55, 39, .26, vat=.03, chia=5)
noc_nha(k, W + .4, D + .4, H, 1.2, "#cfc3a8")
with k.chat("vua-min"):
    k.hop("#b7a583", -4, H + 2.4, 0, 8, 4.6, 8, vat=.04)
with k.chat("be-tong"):
    k.hop("#cfc3a8", -4, H + 4.8, 0, 8.6, .3, 8.6, vat=.03)
with k.chat("son"):
    for i in range(10):
        thanh(k, "#7c7a72", -4, H + 2.2 + i * .2, 4.05, 5, .07, .12, rx=.4)
    for s in (1, -1):  # khung biển trên nóc
        k.ong("#6f7472", [(5 + s * 2.4, H, 6.6), (5 + s * 2.4, H + 3.6, 6.6)], .07, 5).ong("#6f7472", [(5 + s * 2.4, H, 5), (5 + s * 2.4, H + 3, 6.55)], .05, 5)
    k.ong("#8c8f8b", [(-6.5, H + 4.9, 2.5), (-6.5, H + 5.9, 2.5)], .05, 5)
bien(k, "TÀI CHÍNH", 5, H + 2.7, 6.75, 6, 1.4, "#27415a")
may_mai(k, 4, H + .06, -4)
may_mai(k, 7.6, H + .06, -4)
may_mai(k, 7, H + .06, 1.2, math.pi / 2)
bien(k, "NGÂN HÀNG PHƯƠNG NAM", 0, 4.0, D / 2 + 1.0, 8.6, .7, "#27415a")
nhe_xong(k, ao=2.4, xa=4500)

k = Nha("khach-san")
giam(k, sai=.009, be=.12, chia=3)
k.doi = Nha.doi | {"vua-min": "vua-min"}
W, D, H = 24, 13, 34
sanh_kinh(k, W + 2, D + 2, "#8c7258", 8, 5)
hf = mat_o_thut(k, W, D, 4.4, H, 8, 4, 9, "#d9c5a0", .52, .64, bo=(0, 1, 3, 4, 6, 7), khung="#54463a")
z, b = D / 2, W / 8
for t in range(9):
    y = 4.4 + t * hf
    for j in (0, 1, 3, 4, 6, 7):  # lô gia phòng khách sạn: cửa lùa, lan can kính, đèn vách
        x = -W / 2 + (j + .5) * b
        w = b * .88
        hoc(k, x, y + .15, z - .28, w, hf - .4, 1.0, "#c9b692", "#8b7a68", nu=2, nv=1)
        o_cua(k, x, y + .15 + 1.25, z - 1.2, w - .5, 2.5, cot=3, hang=1, c="#54463a", sau=.04, sang=.14, rem=.6, gon=True)
        with k.chat("be-tong"):
            thanh(k, "#e0d5bd", x, y + .06, z + .22, b - .06, .2, 1.0)
        with k.chat("kinh"):
            thanh(k, "#7d9a9d", x, y + .62, z + .66, b - .25, .82, .025)
            for s in (1, -1):
                thanh(k, "#7d9a9d", x + s * (b / 2 - .12), y + .62, z + .33, .025, .82, .62)
        with k.chat("son"):
            thanh(k, "#5b4c3e", x, y + 1.06, z + .66, b - .2, .05, .07)
            for s in (1, -1):
                with k.chi("gan"):
                    thanh(k, "#5b4c3e", x + s * (b / 2 - .12), y + .6, z + .66, .05, .9, .05)
                    thanh(k, "#5b4c3e", x + s * (b / 2 - .12), y + 1.06, z + .33, .06, .05, .66)
        if rgb.random() < .3:
            chau_cay(k, x + .8, y + .16, z + .3, .6, 8)
with k.chat("be-tong"):
    for x in (-W / 2 + .1, -b * 2, -b, b, b * 2, W / 2 - .1):  # vây đứng chia cụm ban công
        k.hop("#e6dcc6", x, 4.4 + (H - 4.4) / 2, z + .3, .24, H - 4.4, .9, vat=.03, chia=5)
    for ry, L, xa in bon_mat(W, D, (1, 2, 3)):
        with k.tai(0, 0, 0, ry=ry):
            for t in range(1, 10):
                thanh(k, "#e0d5bd", 0, 4.4 + t * hf, xa + .08, L + .1, .18, .18)
    k.hop("#e6dcc6", 0, H - .1, .3, W + .7, .3, D + .9, vat=.04, chia=4)
noc_nha(k, W + .4, D + .4, H, 1.1, "#e6dcc6")
with k.chat("vua-min"):
    k.hop("#cdb98f", -7, H + 1.6, -2.4, 5, 3, 5, vat=.03)
may_mai(k, 1, H + .06, -3)
may_mai(k, 5, H + .06, -3)
bon_nuoc(k, 9, H + .05, -3)
bon_nuoc(k, 9, H + .05, -1.2)
with k.chat("son"):  # chữ nổi trên khung sắt
    for x in np.linspace(-6.8, 6.8, 7):
        k.ong("#6a6f6e", [(x, H, z - .8), (x, H + 3.5, z - .6)], .05, 5).ong("#6a6f6e", [(x, H, z - 2.6), (x, H + 2.9, z - .65)], .04, 4)
    for v in (1.5, 2.3, 3.3):
        thanh(k, "#6a6f6e", 0, H + v, z - .62, 14, .07, .07)
chu(k, "KHÁCH SẠN BIỂN XANH", 0, H + 2.45, z - .52, 1.35, "#f0d9a0", 14, day=.12)
with k.chat("be-tong"):  # mái đón khách và thảm
    k.hop("#e6dcc6", 0, 3.95, D / 2 + 1.75, 9.4, .32, 2.2, vat=.04)
    for x in (-4.1, 4.1):
        k.tien("#8c7258", [(.1, .34), (.5, .34), (.55, .26), (3.6, .24), (3.8, .32)], 8, tam=(x, D / 2 + 2.45))
    k.hop("#9b9184", 0, .12, D / 2 + 1.85, 10, .24, 2.1, vat=.03)
with k.chat("son"):
    k.hop("#6e2a26", 0, .25, D / 2 + 1.9, 2.6, .02, 2.0, vat=.005)
    k.hop("#a9864a", 0, 3.95, D / 2 + 2.86, 9.4, .1, .03, vat=.005)
    for x in (-1.2, 1.2):
        k.ong("#b99a58", [(x, 1.0, D / 2 + .98), (x, 2.0, D / 2 + .98)], .03, 6)
with k.o("den"), k.chat("kinh"):
    for x in (-2.6, 0, 2.6):
        tam(k, "#fff0cf", x, 3.78, D / 2 + 1.8, .7, .7, rx=math.pi / 2)
chu(k, "KHÁCH SẠN BIỂN XANH", 0, 4.42, D / 2 + 2.7, .5, "#f0d9a0", 7, day=.06)
for x in (-3.2, 3.2):
    chau_cay(k, x, .24, D / 2 + 2.4, 1.3, 26, "#5b4a3c")
nhe_xong(k, ao=2.4, xa=5000)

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

# ===== TƯỜNG CÓ LỖ VÒM: dùng cho tháp, cầu đá, nhà thờ =====
def bien_vom(x, w, day, dung, kieu="tron", cao=None, n=6):
    """Đường bao lỗ vòm theo từng cột: xs, mép dưới, mép trên. kieu: tron, nhon (vòm nhọn), nguyet (lỗ tròn)."""
    if kieu == "nhon":
        r = .8 * w
        a = np.linspace(math.pi, math.pi - math.acos((r - w / 2) / r), n // 2 + 1)
        xs, h = r - w / 2 + r * np.cos(a), r * np.sin(a)
        xs, h = np.concatenate([xs, -xs[-2::-1]]), np.concatenate([h, h[-2::-1]])
    else:
        a = np.linspace(math.pi, 0, n + 1)
        xs, h = np.cos(a) * w / 2, np.sin(a) * (w / 2 if cao is None else cao)
    return x + xs, dung - h if kieu == "nguyet" else np.full(len(xs), float(day)), dung + h


def mat_vom(k, L, y0, y1, lo, c, chat, sau=.3, n=6, trong=False, vien=None, nen=None, vet=None, oc=.8, rong=False, xa="#30332f", sang_xa=1.0, o_xa="goc"):
    """Mặt tường rộng L (giữa ở x = 0, nhìn về +z) khoét lỗ vòm thật, có má lỗ. lo: (x, w, day, dung[, kieu[, cao]]). y1 có thể là hàm theo x.
    trong: có cả mặt trong. vien: (bề rộng, độ nổi, màu, chất) gờ quanh lỗ. nen: hàm(xs, yb, yt, z) vẽ phần lấp lỗ.
    vet: hàm(x, y, đỉnh) trả hệ số màu. rong: bản xa cũng khoét lỗ, còn lại bản xa dán ô màu xa."""
    dinh = y1 if callable(y1) else lambda x: np.full(np.shape(x), float(y1))
    vet = vet or (lambda x, y, d: np.ones((len(x), 3)))
    lo = sorted(lo)

    def ve(n, oc, trong):
        V, F = [], []

        def mieng(xs, a, b, m):
            r = np.linspace(0, 1, m + 1)
            g = sum(len(q) for q in V)
            V.append(np.stack([np.repeat(xs, m + 1), (a[:, None] + (b - a)[:, None] * r).ravel()], 1))
            F.extend([g + i * (m + 1) + j, g + (i + 1) * (m + 1) + j, g + (i + 1) * (m + 1) + j + 1, g + i * (m + 1) + j + 1] for i in range(len(xs) - 1) for j in range(m))
        B = [bien_vom(*q, n=n) for q in lo]
        moc = [-L / 2] + [v for q in B for v in (q[0][0], q[0][-1])] + [L / 2]
        for p, q in zip(moc[::2], moc[1::2]):
            if q - p > .004:
                xs = np.linspace(p, q, max(1, math.ceil((q - p) / oc)) + 1)
                mieng(xs, np.full(len(xs), float(y0)), dinh(xs), max(1, math.ceil((float(np.max(dinh(xs))) - y0) / oc)))
        for xs, yb, yt in B:
            mieng(xs, yt, dinh(xs), max(1, math.ceil(float(np.max(dinh(xs) - yt.max())) / oc)))
            if yb.max() > y0 + .01:
                mieng(xs, np.full(len(xs), float(y0)), yb, max(1, math.ceil((yb.max() - y0) / oc)))
        P = np.concatenate(V)
        C = mau(c) * vet(P[:, 0], P[:, 1], dinh(P[:, 0])) * (sang_xa if n == 4 else 1)
        k.them(np.c_[P, np.zeros(len(P))], F, C)
        if trong:
            k.them(np.c_[P, np.full(len(P), -sau)], [f[::-1] for f in F], C * .6)
        for xs, yb, yt in B:  # má lỗ
            vong = np.r_[np.c_[xs, yt], np.c_[xs, yb][::-1]]
            m = len(vong)
            Q = np.r_[np.c_[vong, np.zeros(m)], np.c_[vong, np.full(m, -sau)]]
            k.them(Q, [[i, m + i, m + (i + 1) % m, (i + 1) % m] for i in range(m) if np.abs(vong[i] - vong[(i + 1) % m]).sum() > 1e-4], np.outer(np.r_[np.full(m, .85), np.full(m, .6)], mau(c)))
        return B
    with k.chat(chat):
        with k.chi("gan"):
            B = ve(n, oc, trong)
        with k.chi("xa"):
            if rong:
                ve(4, 99, False)
            else:
                # hàng giữa lùi khỏi góc và gờ mái, để bóng khe ở mép không loang tối cả mảng tường
                xs = np.array([-.5, -.3, .3, .5]) * L
                k.them([(x, y0 + (d - y0) * e, 0) for x, d in zip(xs, dinh(xs)) for e in (0, .22, .68, 1)], [[i * 4 + j, i * 4 + j + 4, i * 4 + j + 5, i * 4 + j + 1] for i in range(3) for j in range(3)], mau(c) * sang_xa)
    if not rong:
        with k.chi("xa"):
            for q in lo:
                for b, zz, cc, ch in ([(vien[0], .03, vien[2], vien[3])] if vien else []) + [(0, .06, xa, "son")]:
                    s, yb, yt = bien_vom(q[0], q[1] + 2 * b, q[2], q[3], *q[4:5], n=4)
                    P = [*zip(s, yt)] + [*zip(s, yb)][::-1]
                    if q[4:5] == ("nguyet",):
                        P = P[:5] + P[6:9]
                    with k.chat(ch), k.o(o_xa if b == 0 else "goc"):
                        k.them([(x, y, zz) for x, y in P], [list(range(len(P)))[::-1]], cc)
    for q, (xs, yb, yt) in zip(lo, B):
        if vien:
            b, ra, cc, ch = vien
            P = np.c_[xs, yt] if q[4:5] == ("nguyet",) else np.r_[[(xs[0], yb[0])], np.c_[xs, yt], [(xs[-1], yb[-1])]]
            if q[4:5] == ("nguyet",):
                P = np.r_[P, np.c_[xs, yb][-2::-1]]
            d = np.gradient(P, axis=0)
            d /= np.linalg.norm(d, axis=1)[:, None]
            Q = P + np.c_[-d[:, 1], d[:, 0]] * b
            m = len(P)
            with k.chat(ch), k.chi("gan"):
                for i in range(m - 1):  # từng viên một sắc
                    A = [(*P[i], ra), (*P[i + 1], ra), (*Q[i + 1], ra), (*Q[i], ra), (*Q[i], 0), (*Q[i + 1], 0), (*P[i], 0), (*P[i + 1], 0)]
                    k.them(A, [[0, 1, 2, 3], [3, 2, 5, 4], [1, 0, 6, 7]][:3 if ra > .08 else 2], cc, lech=.09)
        if nen:
            with k.chi("gan"):
                nen(xs, yb, yt, .03 - sau)


def vanh_mai(k, c, w, d, ho, cong=0.0, n=9, vet=.0):
    """Gờ, mái chạy quanh khối w x d theo mặt cắt ho: (chìa ra, y, phần cong góc), đi từ dưới lên ở phía ngoài."""
    u = np.linspace(-1, 1, n)
    u = np.sign(u) * np.abs(u) ** .45 if cong else u
    for m in range(4):
        a, b = ((w, d), (d, w))[m % 2]
        V = np.array([(q * (a / 2 + o), y + cong * g * abs(q) ** 9, b / 2 + o) for o, y, g in ho for q in u])
        C = np.outer(1 - vet * rgb.uniform(0, 1, len(V)), mau(c))
        with k.tai(0, 0, 0, ry=m * math.pi / 2):
            k.them(V, [[i * n + j, i * n + j + 1, i * n + n + j + 1, i * n + n + j] for i in range(len(ho) - 1) for j in range(n - 1)], C)


def vong_det(k, c, x, y, z, r0, r1, n=16):
    """Vành đá dẹt áp mặt tường."""
    a = np.linspace(0, TAU, n + 1)[:-1]
    V = [(x + math.sin(q) * r_, y + math.cos(q) * r_, z) for r_ in (r0, r1) for q in a]
    k.them(V, [[i, n + i, n + (i + 1) % n, (i + 1) % n][::-1] for i in range(n)], c)


def lop(k, x0, x1, duoi, tren, xa, **kw):
    """doc_ngoi, riêng bản xa là mái trơn hai mặt đúng màu nhìn từ xa."""
    with k.chi("gan"):
        doc_ngoi(k, x0, x1, duoi, tren, **kw)
    with k.chi("xa"), k.chat("dat-nung"):
        V = [(x, duoi[0] + (tren[0] - duoi[0]) * t + .05, duoi[1] + (tren[1] - duoi[1]) * t) for t in (0, .5, 1) for x in np.linspace(x0, x1, 4)]
        F = [[a * 4 + j, a * 4 + j + 1, a * 4 + j + 5, a * 4 + j + 4][::1 if duoi[1] > tren[1] else -1] for a in range(2) for j in range(3)]
        k.them(V, F, xa)
        k.them(np.array(V) - (0, .1, 0), [f[::-1] for f in F], "#3b2a20")


# ===== NHÀ THỜ =====
k = Khoi("nha-tho")  # theo nhà thờ Đức Bà Sài Gòn: thân ba lòng, cánh ngang, cung thánh tròn, hai tháp chuông chóp kẽm
# Tỉ lệ tháp theo số thật: gạch 36,6 m, tới chân thánh giá 57,6 m, tới đỉnh 60,5 m; ở đây cao 28,7 m nên gạch hết ở 17,4 m.
giam(k, sai=.008)
G, DT, NG, KEM = "#9e5b48", "#cfc5b0", "#8a4d3a", "#737d82"
VI = (.2, .07, DT, "be-tong")
KM = ("#3f6f8f", "#8f3f36", "#b98d3c", "#4d7a56", "#4a4f86")


def vet_gach(x, y, d):
    """Gạch trần: sẫm dưới gờ mái và sát chân tường."""
    q = .5 + .5 * np.sin(x * 5.3 + 1.7 * np.sin(x * 2.1))
    return np.outer(1 - .22 * q * np.exp(-(d - y) / .8) - .25 * np.exp(-(y - .6) / .8) - .06 * rgb.uniform(0, 1, len(x)), (1, 1, 1))


def kinh_mau(xs, yb, yt, z):
    """Kính ghép màu có đố chì."""
    m = max(2, min(3, round((yt.max() - yb.min()) / 1.0)))
    with k.o("den"), k.chat("kinh"):
        for i in range(len(xs) - 1):
            for j in range(m):
                p = lambda e, r: (xs[e], yb[e] + (yt[e] - yb[e]) * r / m, z)
                k.them([p(i, j), p(i + 1, j), p(i + 1, j + 1), p(i, j + 1)], [[0, 1, 2, 3]], mau(KM[(i * 2 + j * 3 + min(i, len(xs) - 2 - i)) % 5]) * rgb.uniform(.5, .95))
    with k.chat("kim-loai"):
        x, h = (xs[0] + xs[-1]) / 2, yt.max() - yb.min()
        thanh(k, "#3a3835", x, yb.min() + h / 2, z + .03, .06, h, .05)
        for j in range(1, m):
            tam(k, "#3a3835", x, yb.min() + h * j / m, z + .03, (xs[-1] - xs[0]) * .96, .04)


def la_sach(xs, yb, yt, z):
    """Lá sách tháp chuông: nan nghiêng trước lòng tối."""
    x, w = (xs[0] + xs[-1]) / 2, xs[-1] - xs[0]
    with k.chat("go-tron"):
        k.them([(q, y, z) for q, y in [*zip(xs, yt)] + [*zip(xs, yb)][::-1]], [list(range(2 * len(xs)))[::-1]], "#1f1e1c")
        y = yb[0] + .15
        while y < yt.max() - .1:
            ww = w if y < yt[0] else 2 * math.sqrt(max(.01, (w / 2) ** 2 - (y - yt[0]) ** 2))
            tam(k, "#7a7468", x, y, z + .13, ww, .29, rx=-.7)
            y += .33


def cua_go(xs, yb, yt, z):
    """Cửa gỗ hai cánh, ô bán nguyệt kính phía trên."""
    x, w, y, h = (xs[0] + xs[-1]) / 2, xs[-1] - xs[0], yb[0], yt[0] - yb[0]
    with k.chat("go-tron"):
        for s in (1, -1):
            tam(k, "#4a3021", x + s * w / 4, y + h / 2, z, w / 2, h)
            for j in range(4):
                thanh(k, "#5d3e2a", x + s * w / 4, y + h * (j + .5) / 4, z + .03, w / 2 - .22, h / 4 - .14, .05)
        thanh(k, "#3a261b", x, y + h / 2, z + .04, .07, h, .07)
        thanh(k, "#3a261b", x, y + h, z + .05, w, .16, .1)
    with k.chat("go-tron"):
        for s in (1, -1):
            k.ong("#8b7a4e", [(x + s * .14, y + h * .42, z + .1), (x + s * .14, y + h * .52, z + .1)], .025, 5)
    kinh_mau(xs, np.full(len(xs), y + h + .08), np.maximum(yt, y + h + .09), z + .02)


def hoa_hong(xs, yb, yt, z):
    """Cửa sổ hoa hồng: kính màu, nan đá toả tròn."""
    x, y, r = (xs[0] + xs[-1]) / 2, yt[0], (xs[-1] - xs[0]) / 2
    a = np.linspace(0, TAU, 25)
    with k.o("den"), k.chat("kinh"):
        for r0, r1, lui in ((.03, .34, 0), (.34, .72, 2), (.72, 1.0, 1)):
            for i in range(24):
                P = [(x + math.sin(q) * e * r, y + math.cos(q) * e * r, z) for q, e in ((a[i], r0), (a[i], r1), (a[i + 1], r1), (a[i + 1], r0))]
                k.them(P, [[3, 2, 1, 0]], mau(KM[(i // 2 + lui) % 5]) * rgb.uniform(.55, 1))
    with k.chat("be-tong"):
        for i in range(12):
            q = i * TAU / 12
            with k.tai(x, y, z + .07, rz=q):
                tam(k, DT, 0, r * .66, .02, .1, r * .68)
        for e in (.34, .72):
            vong_det(k, DT, x, y, z + .1, r * e - .06, r * e + .06, 24)
        for i in range(12):
            q = (i + .5) * TAU / 12
            vong_det(k, DT, x + math.sin(q) * r * .86, y + math.cos(q) * r * .86, z + .08, r * .1, r * .15, 8)


def hoi_tuong(w, y, h, z=0.0, c=G):
    """Tường hồi tam giác, bờ đá trắng chạy hai mép."""
    with k.chat("gach"):
        k.them([(-w / 2, y, z), (w / 2, y, z), (0, y + h, z)], [[0, 1, 2]], mau(c) * .92)
    with k.chat("be-tong"):
        for s in (1, -1):
            thanh(k, DT, s * w / 4, y + h / 2 + .08, z, math.hypot(w / 2, h) + .2, .2, .5, rz=-s * math.atan2(h, w / 2))


def ap(k, c, x, y, z, w, h, d, mat=5):
    """Khối ốp vào tường, bỏ mặt lưng. mat: 3 = trước và hai bên, 4 = thêm mặt dưới, 5 = thêm mặt trên."""
    w, h, d = w / 2, h / 2, d / 2
    P = np.array([(-w, -h, -d), (w, -h, -d), (w, h, -d), (-w, h, -d), (-w, -h, d), (w, -h, d), (w, h, d), (-w, h, d)]) + (x, y, z)
    F = [[4, 5, 6, 7], [1, 2, 6, 5], [3, 0, 4, 7], [0, 1, 5, 4], [2, 3, 7, 6]][:mat]
    k.them(np.concatenate([P[f] for f in F]), [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(mat)], c)


def go_da(x, y, z, w, h, d):
    with k.chat("be-tong"):
        thanh(k, DT, x, y, z, w, h, d)


with k.chat("be-tong"):  # nền và bậc tam cấp
    k.hop("#8f897d", 0, .2, 0, 15, .4, 30, vat=.03)
    k.hop("#a29b8e", 0, .5, -.3, 14.3, .2, 28.6, vat=.02)
CD = lambda x, w, y, h, kieu="tron": (x, w, y, h, kieu)
for s in (1, -1):
    with k.tai(s * 4.6, 0, 9.4):  # tháp chuông
        for m in range(4):
            khuat = m == 2 or m == (3 if s > 0 else 1)  # mặt giáp thân nhà
            with k.tai(0, 0, 0, ry=m * math.pi / 2), k.tai(0, 0, 2.2):
                W = 4.4
                if m == 0:
                    mat_vom(k, W, .6, 6.4, [CD(0, 1.7, .6, 3.3)], G, "gach", .45, 8, vien=(.32, .1, DT, "be-tong"), nen=cua_go, vet=vet_gach, oc=2.2, xa="#4a3021")
                else:
                    mat_vom(k, W, .6, 6.4, [] if khuat else [CD(e * .85, .8, 2.2, 4.4) for e in (-1, 1)], G, "gach", vien=VI, nen=kinh_mau, o_xa="den", vet=vet_gach, oc=2.2, xa="#4b6374")
                mat_vom(k, W, 6.4, 11.2, [] if khuat else [CD(e * .8, .85, 7.3, 9.4) for e in (-1, 1)], G, "gach", vien=VI, nen=kinh_mau, o_xa="den", vet=vet_gach, oc=2.2, xa="#4b6374")
                mat_vom(k, W, 11.2, 16.9, [CD(e * .82, 1.15, 12.3, 15.2) for e in (-1, 1)], G, "gach", .4, vien=VI, nen=la_sach, vet=vet_gach, oc=2.2, xa="#4b4841")
                with k.chat("gach"):
                    for e in (-1, 1):
                        thanh(k, G, e * 1.98, 8.75, .06, .56, 16.3, .2)
                with k.chi("gan"):
                    if not khuat:
                        go_da(0, 7.2, .1, 3.0, .14, .26)
                    go_da(0, 12.2, .1, 3.2, .16, .28)
                    for e in (-1, 1):  # đá góc
                        for y in np.arange(12.6 if khuat else 1.6, 16.5, 2.4):
                            with k.chat("be-tong"):
                                ap(k, DT, e * 1.96, y, .09, .62, .16, .2, 4)
                    for e in range(7):  # con sơn dưới gờ mái
                        with k.chat("be-tong"):
                            ap(k, DT, -1.8 + e * .6, 16.7, .16, .18, .3, .3, 4)
        with k.chat("be-tong"), k.chi("xa"):
            for y, w, h in ((6.4, 4.8, .3), (11.2, 4.8, .3), (17.1, 5.04, .6)):
                hop_nhe(k, DT, 0, y, 0, w, h, w, tren=(1, 1))
        with k.chat("be-tong"), k.chi("gan"):
            for y in (6.4, 11.2):
                vanh_mai(k, DT, 4.4, 4.4, [(0, y - .16, 0), (.2, y - .06, 0), (.24, y + .08, 0), (0, y + .2, 0)], n=2)
            vanh_mai(k, DT, 4.4, 4.4, [(0, 16.8, 0), (.16, 16.9, 0), (.2, 17.1, 0), (.32, 17.16, 0), (.34, 17.35, 0), (-.1, 17.42, 0)], n=2)
        with k.chat("kim-loai"):  # chóp kẽm
            ho = [(.12, 17.35, 0), (.1, 17.5, 0), (-.32, 18.45, 0), (-.78, 20.4, 0), (-2.12, 26.95, 0)]
            vanh_mai(k, KEM, 4.4, 4.4, ho, n=5, vet=.18)
            with k.chi("gan"):
                for m in range(4):
                    with k.tai(0, 0, 0, ry=m * math.pi / 2):
                        k.ong("#8f999d", [(2.2 + o, y, 2.2 + o) for o, y, _ in ho], .07, 4)
                        for e in (-.5, 0, .5):  # gờ ghép tấm kẽm
                            k.ong("#616b70", [(e * (2.2 + o), y, 2.21 + o) for o, y, _ in ho[1:]], .03, 3)
            for m in range(4):  # cửa trổ chân chóp
                with k.tai(0, 0, 0, ry=m * math.pi / 2):
                    ap(k, "#7d868a", 0, 18.35, 1.78, 1.0, 1.5, .7, 3)
                    k.them([(-.66, 19.05, 2.2), (.66, 19.05, 2.2), (0, 20.0, 2.2), (0, 20.0, .8), (-.66, 19.05, 1.0), (.66, 19.05, 1.0)], [[0, 1, 2], [1, 5, 3, 2], [4, 0, 2, 3]], KEM)
                    tam(k, "#23272a", 0, 18.4, 2.14, .55, 1.0)
            k.tien("#5d666a", [(26.75, .16), (26.95, .2), (27.1, .08), (27.2, .06)], 8)
            k.hop("#c9c6ba", 0, 27.9, 0, .14, 1.6, .14, vat=.02).hop("#c9c6ba", 0, 28.1, 0, .92, .13, .13, vat=.02)
with k.tai(0, 0, 11.05):  # mặt tiền giữa
    mat_vom(k, 4.9, .6, 5.5, [CD(0, 2.3, .6, 3.4)], G, "gach", .6, 10, vien=(.42, .14, DT, "be-tong"), nen=cua_go, vet=vet_gach, oc=2.2, xa="#4a3021")
    mat_vom(k, 4.9, 5.5, 7.3, [CD(-1.6 + i * .8, .5, 5.85, 6.65) for i in range(5)], G, "gach", .25, vien=(.1, .06, DT, "be-tong"), nen=kinh_mau, o_xa="den", vet=vet_gach, oc=2.2, xa="#4b6374")
    mat_vom(k, 4.9, 7.3, 11.8, [CD(0, 3.1, 0, 9.5, "nguyet")], G, "gach", .4, 20, vien=(.3, .12, DT, "be-tong"), nen=hoa_hong, o_xa="den", vet=vet_gach, oc=2.2, xa="#7a5a58")
    for y in (5.5, 7.3, 11.75):
        go_da(0, y, .08, 4.8, .2, .4)
    hoi_tuong(4.9, 11.8, 2.5)
    with k.chat("be-tong"):  # đồng hồ trên đầu hồi
        vong_det(k, DT, 0, 12.75, .07, .54, .7)
    with k.o("den"), k.chat("kinh"):
        a = np.linspace(0, TAU, 17)[:-1]
        k.them(np.c_[np.sin(a) * .56, 12.75 + np.cos(a) * .56, np.full(16, .05)], [list(range(16))[::-1]], "#d9d3c2")
    with k.chat("kim-loai"), k.chi("gan"):
        tam(k, "#23211f", 0, 12.93, .08, .05, .4)
        tam(k, "#23211f", .13, 12.75, .08, .28, .06)
    with k.chat("be-tong"):
        k.hop(DT, 0, 14.75, 0, .14, 1.0, .14, vat=.02).hop(DT, 0, 14.9, 0, .6, .14, .14, vat=.02)
LOP = dict(cot=1.25, c=NG, go=.07, reu=.3, vien="#7a4535")
for s in (1, -1):
    with k.tai(0, 0, 0, ry=s * math.pi / 2):  # +x ở đây là mặt hông; dọc nhà là lx = -s * z
        for z0, z1, n in ((7.3, -3.3, 3), (-7.9, -10.9, 1)):
            q = abs(z1 - z0)
            with k.tai(-s * (z0 + z1) / 2, 0, 6):  # lòng bên
                mat_vom(k, q, .6, 6, [CD((i - (n - 1) / 2) * q / n, 1.35, 2.3, 4.3) for i in range(n)], G, "gach", .35, 6, vien=VI, nen=kinh_mau, o_xa="den", vet=vet_gach, oc=2.2, xa="#5a6d78")
                with k.chat("be-tong"):
                    k.hop("#8f897d", 0, .95, .04, q, .7, .16, vat=.03, chia=5)
                    k.hop(DT, 0, 5.85, .1, q, .26, .36, vat=.03, chia=5)
                for i in range(n + 1):  # trụ chống
                    x = (i - n / 2) * q / n
                    if abs(-s * (z0 + z1) / 2 + x + s * 7.3) < .1:
                        continue
                    with k.chat("gach"):
                        thanh(k, G, x, 2.4, .4, .7, 3.6, .8)
                        thanh(k, G, x, 4.7, .25, .6, 1.6, .5)
                    with k.chat("be-tong"):
                        thanh(k, DT, x, 4.2, .52, .78, .12, .66, rx=.7)
                        thanh(k, DT, x, 5.5, .32, .68, .12, .55, rx=.7)
            with k.tai(-s * (z0 + z1) / 2, 0, 3.6):  # cửa sổ tầng trên của lòng giữa
                mat_vom(k, q, 7.2, 10.5, [CD((i - (n - 1) / 2) * q / n + e * .55, .7, 8.1, 9.3) for i in range(n) for e in (-1, 1)], G, "gach", .25, vien=(.14, .06, DT, "be-tong"), nen=kinh_mau, o_xa="den", vet=vet_gach, oc=2.2, xa="#5a6d78")
                go_da(0, 10.4, .1, q, .24, .34)
            a, b = sorted((-s * z0, -s * z1))
            lop(k, a, b, (5.9, 6.4), (7.6, 3.55), "#955440", hang=4, **LOP)
        a, b = sorted((-s * 10.8, s * 11.1))
        lop(k, a, b, (10.35, 4.0), (14.3, 0), "#955440", hang=4, **LOP)
        with k.tai(s * 5.6, 0, 6.5):  # cánh ngang
            mat_vom(k, 4.6, .6, 10.5, [CD(0, 1.9, 2.6, 6.4)], G, "gach", .4, 10, vien=(.28, .1, DT, "be-tong"), nen=kinh_mau, o_xa="den", vet=vet_gach, oc=2.2, xa="#5a6d78")
            hoi_tuong(4.7, 10.5, 2.5)
            with k.chat("be-tong"):
                k.hop("#8f897d", 0, .95, .04, 4.6, .7, .16, vat=.03)
                k.hop(DT, 0, 10.45, .06, 4.7, .24, .3, vat=.03)
                vong_det(k, DT, 0, 11.35, .05, .4, .56)
            with k.chat("kinh"), k.o("den"):
                a = np.linspace(0, TAU, 13)[:-1]
                k.them(np.c_[np.sin(a) * .42, 11.35 + np.cos(a) * .42, np.full(12, .03)], [list(range(12))[::-1]], mau("#3f6f8f") * .8)
            with k.chat("gach"):
                for e in (1, -1):
                    thanh(k, G, e * 2.05, 5.4, .06, .5, 9.6, .2)
                    with k.tai(e * 2.3, 0, -1.45, ry=e * math.pi / 2):
                        mat_vom(k, 2.9, .6, 10.5, [], G, "gach", vet=vet_gach, oc=2.2)
    with k.tai(0, 0, -5.6):
        for e in (1, -1):
            a, b = sorted((s * 1.4, s * 6.55))
            lop(k, a, b, (10.35, e * 2.55), (12.95, 0), "#955440", hang=4, **LOP)
    with k.tai(s * 4.8, 0, -10.9, ry=math.pi):  # đầu lòng bên phía sau
        mat_vom(k, 2.4, .6, lambda x, s=s: 6.75 + s * np.asarray(x) * .66, [CD(0, .9, 2.4, 4.2)], G, "gach", vien=VI, nen=kinh_mau, o_xa="den", vet=vet_gach, oc=2.2, xa="#5a6d78")
with k.tai(0, 0, -10.9, ry=math.pi):
    mat_vom(k, 7.2, .6, 10.5, [], G, "gach", vet=vet_gach, oc=2.2)
    hoi_tuong(7.4, 10.5, 3.85)
with k.chat("dat-nung"):  # bờ nóc
    k.ong("#6f4032", [(0, 14.36, 11), (0, 14.36, -10.9)], .15, 6)
    k.ong("#6f4032", [(-6.6, 13.0, -5.6), (6.6, 13.0, -5.6)], .13, 6)
g = np.radians(np.linspace(-90, 90, 6))
for a, b in zip(g, g[1:]):  # cung thánh nhiều cạnh
    m, R = (a + b) / 2, 3.15
    q, xa_ = 2 * R * math.sin((b - a) / 2), R * math.cos((b - a) / 2)
    with k.tai(0, 0, -10.9, ry=math.pi + m):
        with k.tai(0, 0, xa_):
            mat_vom(k, q, .6, 8.6, [CD(0, .95, 3.2, 6.2)], G, "gach", vien=VI, nen=kinh_mau, o_xa="den", vet=vet_gach, oc=2.2, xa="#5a6d78")
            go_da(0, 8.5, .08, q + .1, .26, .36)
            with k.chat("be-tong"):
                k.hop("#8f897d", 0, .95, .04, q + .05, .7, .14, vat=.03)
            with k.chat("gach"):
                thanh(k, G, q / 2, 4.2, 0, .4, 7.2, .3)
        n = 4
        V, C = [], []
        for r in range(7):  # mái chóp quạt, từng hàng ngói
            for tt in (r / 7, (r + 1) / 7):
                for i in range(n + 1):
                    V.append(((i / n - .5) * (q + .22) * (1 - tt), 8.6 + 3.9 * tt + (.07 if tt == r / 7 else 0), (xa_ + .32) * (1 - tt)))
                    C.append(mau(NG) * rgb.uniform(.75, 1.08))
        with k.chat("dat-nung"):
            k.them(V, [[r * 10 + i, r * 10 + i + 1, r * 10 + 6 + i, r * 10 + 5 + i] for r in range(7) for i in range(4)], np.array(C), nhe=([V[0], V[4], V[-1]], [[0, 1, 2]], [0, 4, 40]))
nhe_xong(k, ao=2, xa=2400)

# ===== CÔNG AN PHƯỜNG, BỆNH VIỆN =====
def tru_so(ten, W, D, H, tang, cot, xem, c_bien, chu_bien, op, cua_xa="#36444a"):
    """Khối công sở hai tới bốn tầng: cửa sổ có ô văng, cục nóng, sảnh cột ốp đá, sàn mái thu nước. Trả về Khoi còn mở."""
    k = Nha(ten)
    k.doi = Nha.doi | {"vua-min": "vua-min"}
    z, hf, b = D / 2, H / tang, W / cot
    with k.chat("be-tong"):
        k.hop("#8f8a80", 0, .2, 0, W + 1.4, .4, D + 2, vat=.03)
        k.hop("#a09a8e", 0, .43, 1, W + .5, .06, D + .4, vat=.01)
    for i, (ry, L, xa) in enumerate(bon_mat(W, D)):
        n = cot if i % 2 == 0 else max(2, round(D / b))
        lo, q = [], L / n
        with k.tai(0, 0, 0, ry=ry):
            for t in range(tang):
                for j in range(n):
                    x = -L / 2 + (j + .5) * q
                    if i == 0 and t == 0 and abs(x) < 3.0:
                        continue
                    y0, w, h = t * hf + 1.0, min(1.9, q * .62), hf - 1.75
                    lo.append((x - w / 2 + L / 2, x + w / 2 + L / 2, y0, y0 + h))
                    o_cua(k, x, .4 + y0 + h / 2, xa, w, h, cot=2 if w < 1.7 else 3, hang=2, sau=.17, sang=.18, rem=.35, gon=True, c="#cfd2ce")
                    with k.chat("be-tong"):
                        thanh(k, "#d9d4c8", x, .4 + y0 + h + .1, xa + .22, w + .4, .09, .5)
                        thanh(k, "#c9c3b5", x, .4 + y0 - .05, xa + .05, w + .14, .07, .14)
                    if t and rgb.random() < (.35 if i == 0 else .5):
                        cuc_nong(k, x + w / 2 - .4, .4 + y0 - .72, xa, gon=True)
            if i == 0:  # cửa chính
                lo.append((L / 2 - 1.9, L / 2 + 1.9, 0, 2.75))
                o_cua(k, 0, 1.78, xa, 3.8, 2.75, cot=4, hang=2, sau=.18, sang=.5, rem=0, t=.07, c="#8f9694")
                with k.chat("thep"):
                    for s in (1, -1):
                        k.ong("#c9ccca", [(s * .12, 1.2, xa - .06), (s * .12, 1.9, xa - .06)], .02, 6)
            vach(k, (-L / 2, xa), (L / 2, xa), H, .4, lo, xem, "vua-min", "goc", 1.1, .22, .4, 1.3, cua_xa)
            with k.chat("be-tong"):
                for t in range(1, tang):
                    k.hop("#d9d4c8", 0, .4 + t * hf, xa + .06, L + .2, .2, .16, vat=.02, chia=4)
                k.hop(op, 0, .85, xa + .02, L + .06, .9, .06, vat=.01, chia=4) if i else None
                if i == 0:
                    for s in (1, -1):
                        k.hop(op, s * (L / 4 + .97), .85, xa + .02, L / 2 - 1.94, .9, .06, vat=.01, chia=4)
                for s in (1, -1):
                    k.hop("#d9d4c8", s * (L / 2 - .2), .4 + H / 2, xa + .06, .4, H, .14, vat=.02, chia=4)
            with k.chat("son"):
                thanh(k, "#9c9d95", L / 2 - q - .02, .4 + H / 2, xa + .07, .1, H, .1)
    noc_nha(k, W + .3, D + .3, H + .4, .5, "#d9d4c8", "#9a7f6b")
    with k.tai(0, 0, z):  # sảnh
        with k.chat("be-tong"):
            k.hop("#d9d4c8", 0, 3.72, 1.42, 6.4, .42, 2.96, vat=.04)
            k.hop("#b8b2a5", 0, 3.49, 1.42, 6.0, .05, 2.6, vat=.01)
            for i in range(3):
                k.hop("#9b9488", 0, .4 - i * .13, 1.3 + i * .32, 7 + i * .5, .13, 1.6, vat=.015)
            for x in (-2.8, 2.8):
                k.hop(op, x, 1.0, 2.45, .56, 1.2, .56, vat=.02).hop("#d9d4c8", x, 2.5, 2.45, .42, 2.1, .42, vat=.02)
        with k.o("den"), k.chat("kinh"):
            tam(k, "#f2efe2", 0, 3.45, 1.4, 1.6, .5, rx=math.pi / 2)
    return k


k = tru_so("benh-vien", 26, 12, 13, 4, 10, "#d9dcd6", "#a8302c", "", "#7f9a9a")
z = 6
bien(k, "BỆNH VIỆN ĐA KHOA", 0, 4.45, z + 2.72, 6.2, .95, "#a8302c")
bien(k, "CẤP CỨU", -8, 3.62, z + .3, 3.2, .7, "#a8302c")
with k.chat("be-tong"):  # mái và dốc xe cứu thương
    k.hop("#d9d4c8", -8, 3.1, z + .6, 4, .14, 1.1, vat=.02)
with k.chat("son"):
    for w, h in ((3, .95), (.95, 3)):
        k.hop("#d8dad6", 0, 15.35, z - .4, w + .16, h + .16, .26, vat=.02)
    for x in (-.35, .35):
        k.ong("#7c7f7d", [(x, 13.4, z - .5), (x, 14.2, z - .5)], .06, 5).ong("#7c7f7d", [(x, 13.4, z - 1.7), (x, 15, z - .55)], .04, 4)
    for s in (1, -1):  # tay vịn bậc sảnh
        k.ong("#b5b8b5", [(s * 3.5, .4, z + .9), (s * 3.5, 1.25, z + .9), (s * 3.5, 1.05, z + 2.5), (s * 3.5, .1, z + 2.5)], .03, 5)
with k.o("den"), k.chat("kinh"):
    k.hop("#c23a34", 0, 15.35, z - .25, 2.98, .92, .06, vat=.01).hop("#c23a34", 0, 15.35, z - .245, .92, 2.98, .06, vat=.01)
with k.chat("vua-min"):
    k.hop("#ced2cc", 7, 14.6, -2, 4.4, 2.3, 4.4, vat=.03, chia=1.5)
with k.chat("be-tong"):
    k.hop("#d9d4c8", 7, 15.8, -2, 4.8, .14, 4.8, vat=.02)
for i in range(3):
    bon_nuoc(k, -10.4 + i * 2.1, 13.45, -3.4)
may_mai(k, -3.5, 13.45, -3)
nhe_xong(k, ao=1.8, xa=3500)

k = tru_so("cong-an", 16, 10, 7, 2, 6, "#d2b56e", "#2b5a3c", "", "#8a6f56")
z = 5
bien(k, "CÔNG AN PHƯỜNG", 0, 4.45, z + 2.72, 6.2, .95, "#2b5a3c", "#e6c56a")
with k.chat("son"):
    k.ong("#c3c6c4", [(6, .4, z + 1.5), (6, 8.3, z + 1.5)], [.05, .03], 6).cau("#c9a24a", 6, 8.34, z + 1.5, .06, muc=1)
    n = 9  # cờ gợn sóng, hai mặt
    for ra in (1, -1):
        V = [(6 - i * .235, 8.2 - v * 1.25 - .04 * i * .4, z + 1.5 + .09 * math.sin(i * 1.1 + v) * min(1, i / 2) + ra * .003) for i in range(n) for v in (0, .5, 1)]
        k.them(V, [[i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3][::ra] for i in range(n - 1) for j in range(2)], "#b3261f")
        P = [(5.06 + math.sin(a) * q, 7.52 + math.cos(a) * q, z + 1.5 + .13 * ra) for a, q in [(i * TAU / 10, (.36, .15)[i % 2]) for i in range(10)]]
        k.them(P, [list(range(10))[::-ra]], "#e3bd3a")
    # bảng tin kính và ghế chờ trước hiên
    k.hop("#6c7472", -5.6, 1.7, z + .5, 2.2, 1.2, .1, vat=.015)
    tam(k, "#c9bf9f", -5.6, 1.7, z + .555, 2.04, 1.04)
    for i in range(6):
        tam(k, "#ece8dc", -6.35 + i % 3 * .74, 1.95 - i // 3 * .5, z + .56, .34, .42)
    for x in (-6.5, -4.7):
        thanh(k, "#6c7472", x, .8, z + .5, .06, 1.0, .06)
with k.chat("be-tong"):
    k.hop("#8f8a80", 6, .5, z + 1.45, .7, .24, .7, vat=.02)
bon_nuoc(k, -5.5, 7.45, -3)
nhe_xong(k, ao=1.8, xa=3000)

# ===== BƯU ĐIỆN =====
for ten, W, D, H, c, mau_b in (("buu-dien", 24, 11, 8, "#f0cf7a", "#1f5fa8"),):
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
        bien_hieu(k, 0, 4.7, 2.7, 6, 1.1, mau_b, "#ffe9a8")
    if ten == "buu-dien":
        V = [(math.sin(a) * 1.3, H + 1.6 + math.cos(a) * 1.3, D / 2 + .2) for a in np.linspace(0, TAU, 18, endpoint=False)]
        hop_nhe(k, c, 0, H + 1.5, D / 2 - .5, 5, 3.6, 1.2)
        with k.o("den"):
            k.them(V, [list(range(18))[::-1]], "#fff8e6")
        hop_nhe(k, "#33211a", 0, H + 1.95, D / 2 + .24, .1, .8, .04, day=True)
        hop_nhe(k, "#33211a", .25, H + 1.6, D / 2 + .24, .6, .1, .04, day=True)
    nhe_xong(k, ao=1.8)

# ===== CÂY XĂNG, GARA =====
def tru_bom(k, x, z):
    """Trụ bơm xăng hai mặt: màn số, vòi, ống cao su."""
    with k.tai(x, 0, z), k.chat("son"):
        k.hop("#c9ccc9", 0, 1.12, 0, .8, 1.55, .46, vat=.03).hop("#a8302c", 0, 2.02, 0, .84, .28, .5, vat=.03).hop("#5d6260", 0, .4, 0, .84, .12, .5, vat=.015)
        for s in (0, math.pi):
            with k.tai(0, 0, 0, ry=s):
                k.hop("#3a3f41", 0, 1.58, .235, .62, .42, .02, vat=.008)
                tam(k, "#a8302c", 0, .8, .232, .7, .5)
                for v in (1.66, 1.5):
                    with k.o("den"), k.chat("kinh"):
                        tam(k, "#b9c9a8", .02, v, .248, .42, .1)
                for q in (-.42, .42):
                    k.hop("#2d3032", q, 1.2, .1, .05, .3, .14, vat=.01)
                    k.ong("#1f2122", [(q, 1.75, .06), (q * 1.25, 1.45, .2), (q * 1.28, .75, .24), (q * 1.12, .62, .2), (q * 1.06, 1.1, .12)], .018, 5)
                    k.hop(("#3f6f4c", "#b98a35")[q > 0], q * 1.08, 1.26, .16, .05, .2, .07, rx=.35, vat=.01)


k = Nha("cay-xang")
with k.chat("be-tong"):
    for i in range(6):  # tấm bê tông đổ từng ô, có khe
        for j in range(4):
            k.hop("#a39f95", -7.5 + i * 3, .06, -4.5 + j * 3, 2.98, .12, 2.98, vat=.012, lech=.07)
with k.chat("son"):
    for x in (-4.5, 4.5):  # vết dầu và vạch dừng
        for dx in (-2.1, 2.1):
            tam(k, "#c9a63f", x + dx, .124, 1, .12, 6, rx=-math.pi / 2)
            for q in range(3):
                a = np.linspace(0, TAU, 12, endpoint=False)
                R = rgb.uniform(.15, .4) * (1 + .25 * np.sin(a * 3 + q))
                k.them(np.c_[x + dx * .55 + np.cos(a) * R, np.full(12, .1235 + q * .0004), -.8 + q * 1.5 - np.sin(a) * R * 1.4], [list(range(12))], "#6b675f")
    # mái che: khung diềm nhôm, dải đỏ, trần tôn có đèn
    k.hop("#dcdedb", 0, 5.02, 1, 15, .78, 9, vat=.04, chia=2.5)
    for ry, L, xa in bon_mat(15, 9):
        with k.tai(0, 5.0, 1, ry=ry):
            k.hop("#a8302c", 0, -.12, xa + .03, L + .16, .3, .1, vat=.02, chia=3)
            for i in range(1, round(L / 1.5)):
                thanh_det(k, "#a9aca9", -L / 2 + i * L / round(L / 1.5), .2, xa + .002, .02, .34, .01)
    for i in range(16):
        thanh(k, "#b5b8b4", -7 + i * .93, 4.625, 1, .03, .03, 8.8)
    for x in (-4.5, 4.5):
        k.hop("#d3d5d1", x, 2.5, 1, .46, 4.3, .46, vat=.03).hop("#a8302c", x, .95, 1, .5, .9, .5, vat=.02)
        for q in (1, -1):  # cọc chắn đầu đảo
            k.tien("#c9a63f", [(.3, .09), (1.0, .09), (1.05, .05)], 6, tam=(x, 1 + q * 2.2))
            k.tru("#33383a", x, .75, 1 + q * 2.2, .093, .093, .16, 6)
        for q in (-.4, 2.4):
            tru_bom(k, x, q)
        k.tien("#a8302c", [(.36, .08), (.8, .08), (.86, .04), (.92, .02)], 6, tam=(x + .45, 1))  # bình chữa cháy
    k.hop("#3c4144", 0, 6.0, 5.25, .1, .8, .1, vat=.01)
    for x in (-3, 3):
        k.hop("#6f7472", x, 5.7, 5.25, .1, .7, .1, vat=.01)
with k.chat("be-tong"):
    for x in (-4.5, 4.5):
        k.hop("#b5b0a4", x, .23, 1, 1.4, .24, 5.2, vat=.05)
bien(k, "XĂNG DẦU MIỀN TRUNG", 0, 6.0, 5.4, 7, 1.15, "#27496e")
with k.o("den"), k.chat("kinh"):
    for x in (-4.5, 0, 4.5):
        for q in (-1.4, 1, 3.4):
            tam(k, "#fbf8ec", x, 4.6, q + .7, 1.1, .5, rx=math.pi / 2)
nhe_xong(k)

k = Nha("gara")
k.mau_san = {"tuong": "#b9b6a8"}
with k.chat("be-tong"):
    for i in range(4):
        for j in range(3):
            k.hop("#8f8b82", -4.875 + i * 3.25, .05, -2.67 + j * 3.67, 3.23, .1, 3.65, vat=.01, lech=.08)
TU = (("a", (6.05, 3.7), (6.05, -2.65)), ("b", (6.05, -2.65), (-6.05, -2.65)), ("c", (-6.05, -2.65), (-6.05, 3.7)))
for ten, a, b in TU:  # vách ngoài và vách trong
    vach(k, a, b, 5.2, 0, oc=1.0, ban=.6)
    u = lambda p: (p[0] - math.copysign(.24, p[0]), p[1] + (.24 if p[1] < 0 else 0))
    vach(k, u(b), u(a), 5.2, 0, oc=1.0, ban=.5)
with k.chat("voi"), k.o("tuong"):
    for s in (1, -1):
        k.hop("#e6e6e6", s * 5.93, 2.6, 3.7, .3, 5.2, .3, vat=.02)
with k.chat("ton"):  # mái tôn trên vì kèo thép
    for i in range(6):
        k.hop(("#8d9a9e", "#83908f", "#98a3a4")[i % 3], -5.25 + i * 2.1, 5.36, .6, 2.12, .05, 7.2, rx=.012, vat=.008)
    k.hop("#7b8687", 0, 5.2, 4.18, 12.6, .3, .04, vat=.008)
with k.chat("son"):
    for z in (-2, .6, 3.4):
        thanh(k, "#7a3f33", 0, 5.18, z, 11.7, .1, .1)
        thanh(k, "#7a3f33", 0, 4.62, z, 11.7, .08, .08)
        for i in range(12):
            thanh(k, "#7a3f33", -5.35 + i * .97, 4.9, z, .05, .72, .05, rz=(.6, -.6)[i % 2])
    # cầu nâng hai trụ
    for s in (1, -1):
        k.hop("#2f5a80", s * 1.45 - .6, 1.75, .4, .3, 3.3, .36, vat=.02).hop("#3a3f41", s * 1.45 - .6, .14, .4, .7, .06, .9, vat=.01)
        k.hop("#c9a63f", s * 1.25 - .6, .62, .4, .2, .5, .42, vat=.02)
        for q in (1, -1):
            k.ong("#c9a63f", [(s * 1.2 - .6, .45, .4), (s * .55 - .6, .45, .4 + q * 1.1)], .06, 5)
            k.tru("#26282a", s * .55 - .6, .5, .4 + q * 1.1, .1, .1, .08, 6)
    k.hop("#2f5a80", -.6, 3.42, .4, 3.2, .14, .3, vat=.02)
    # tủ đồ nghề đỏ, bảng treo dụng cụ, bàn thợ
    k.hop("#8f2f29", 4.3, .78, -1.95, 1.5, 1.2, .62, vat=.02)
    for j in range(5):
        k.hop("#a23a33", 4.3, .34 + j * .22, -1.63, 1.4, .195, .03, vat=.01)
        thanh(k, "#b9bcb9", 4.3, .4 + j * .22, -1.605, 1.1, .02, .03)
    k.hop("#54605f", 1.6, 2.3, -2.36, 3.2, 1.3, .04, vat=.01)
    with k.chi("gan"):
        for i in range(17):
            h = rgb.uniform(.25, .75)
            thanh(k, ("#aeb2b0", "#8f2f29", "#2d3032", "#b98a35")[rgb.integers(4)], .2 + i * .175, 2.8 - h / 2, -2.32, .04, h, .03)
            thanh(k, "#aeb2b0", .2 + i * .175, 2.8 - h, -2.32, .085, .08, .03)
    for x in (.2, 3.0):
        for q in (-2.25, -1.6):
            thanh(k, "#4a5052", x, .5, q, .07, .8, .07)
    k.hop("#6f7371", 2.7, 1.0, -1.7, .24, .2, .2, vat=.03)
    # máy nén khí
    with k.tai(-2.7, .62, -1.9, rz=math.pi / 2):
        k.tien("#a23a33", [(-.65, .08), (-.6, .24), (-.5, .3), (.5, .3), (.6, .24), (.65, .08)], 10)
    k.hop("#3a3f41", -2.8, 1.06, -1.9, .5, .3, .34, vat=.03)
    for s in (1, -1):
        thanh(k, "#3a3f41", -2.7 + s * .4, .22, -1.9, .06, .26, .5)
    for i, (c, x) in enumerate((("#2f5a80", 5.3), ("#54605f", 5.35))):  # phuy dầu
        k.tien(c, [(.1, .28), (.12, .29), (.4, .285), (.42, .3), (.45, .285), (.7, .285), (.72, .3), (.75, .285), (.96, .29), (.98, .27)], 8, tam=(x, .2 + i * .75))
with k.chat("go-tron"):
    k.hop("#7a5c40", 1.6, .92, -1.92, 3.1, .09, .85, vat=.015)
with k.chat("cao-su"):
    for x, z, n in ((-4.7, -1.8, 5), (-5.2, -.5, 4), (-3.9, -2.0, 3)):
        for i in range(n):
            k.tien("#2a2c2d", [(.1 + i * .22, .2), (.105 + i * .22, .31), (.14 + i * .22, .345), (.27 + i * .22, .345), (.305 + i * .22, .31), (.31 + i * .22, .2), (.28 + i * .22, .19), (.13 + i * .22, .19), (.1 + i * .22, .2)], 9, dau=False, tam=(x + rgb.uniform(-.03, .03), z))
    a = np.linspace(0, TAU, 14, endpoint=False)
    for x, z, q in ((.2, 1.2, .5), (3.4, 2.4, .35), (-3.4, 3.0, .6)):  # vết dầu loang
        R = q * (1 + .2 * np.sin(a * 3 + x))
        k.them(np.c_[x + np.cos(a) * R, np.full(14, .102), z - np.sin(a) * R], [list(range(14))], "#4c4943")
bien(k, "SỬA XE Ô TÔ", 0, 6.05, 4.05, 10, 1.3, "#a5482f", phu="THAY NHỚT · VÁ LỐP · RỬA XE")
with k.chat("son"):
    for x in (-4.4, 0, 4.4):
        thanh(k, SAT, x, 5.75, 3.6, .06, .9, .06, rx=.5)
with k.o("den"), k.chat("kinh"):
    for z in (-.7, 2):
        for x in (-3, 3):
            thanh(k, "#f5efdc", x, 4.5, z, 1.8, .07, .12)
# lưng nhà
for x in (-3.6, 3.6):
    so_sau(k, x, 3.5, -2.65, 1.7, .8, "kinh", c="#6d7577", chat="son")
cua_sau(k, -.6, .1, -2.65, 1.0, 2.1, c="#6d7577", chat="son", canh="#5b7078", bac=None)
ong_sau(k, 5.7, -2.65, .15, 4.9, chat="son")
nhe_xong(k)

# ===== THÁP RÙA, TƯỢNG, ĐÀI PHUN NƯỚC, BÙNG BINH =====
k = Khoi("thap-rua")  # ba tầng cửa vòm nhọn, tầng ba có cửa tròn, trên cùng là vọng lâu; vôi xám ố rêu
# Mặt bằng bốn tầng theo số thật 6,28 x 4,54; 4,8 x 3,64; 2,97 x 1,9; 2 x 2 m, thu theo chiều cao 8,1 / 8,8 m.
giam(k, sai=.006)
VR, REU = "#a9a89c", mau("#4f5b3c") / mau("#a9a89c")
SAM = mau("#3c3f3a") / mau("#a9a89c")


def vet_reu(x, y, d):
    """Vệt mưa đen chảy từ gờ mái, rêu bám chân từng tầng."""
    y0 = y.min()
    s = np.clip(.5 + .35 * np.sin(x * 6.1 + d) + .35 * np.sin(x * 14.7 + 2 * d), 0, 1)
    a = np.clip(.95 * s * np.exp(-(d - y) / 1.1) + .3 * np.exp(-(d - y) / .2) + .2 * rgb.uniform(0, 1, len(x)) ** 2, 0, .85)[:, None]
    b = np.clip((.55 + .4 * (1 - s)) * np.exp(-(y - y0) / .5), 0, .8)[:, None]
    return (1 + (SAM - 1) * a) * (1 + (REU - 1) * b)


# gò đất: mặt cỏ gợn nhẹ, kè đá hộc quanh chân
a = np.linspace(0, TAU, 37)[:-1]
R = (0, 1.6, 2.7, 3.4, 3.95, 4.35, 4.5)
Y = (.3, .3, .3, .29, .2, .02, -.3)
V = [(math.sin(q) * r_ * (1 + .02 * math.sin(q * 5 + 1) * (r_ > 3)), y + (.03 * math.sin(q * 7 + r_ * 3) if 2.7 < r_ < 4.4 else 0), math.cos(q) * r_) for r_, y in zip(R, Y) for q in a]
C = np.array([mau("#5f6c3a") * (1 - t) + mau("#857f50") * t for r_ in R for q in a for t in [float(np.clip(.35 + .35 * math.sin(q * 3 + r_ * 2) + rgb.uniform(-.2, .3), 0, 1))]])
with k.chat("co"):
    k.them(V, [[(i + 1) * 36 + j, (i + 1) * 36 + (j + 1) % 36, i * 36 + (j + 1) % 36, i * 36 + j] for i in range(6) for j in range(36)], C)
with k.chat("da"):
    for che, c in (("gan", "#4f4d45"), ("xa", "#76786c")):  # lòng kè; bản xa thay cho cả hàng đá
        with k.chi(che):
            k.tien(c, [(-1.2, 4.86), (-.6, 4.66), (0, 4.38), (.02, 4.1)], 24, dau=False)
    for h, (y, r_, n) in enumerate(((-1.0, 4.78, 30), (-.6, 4.6, 29), (-.2, 4.4, 28))):
        for i in range(n):
            q = (i + h * .5 + rgb.uniform(-.12, .12)) * TAU / n
            w = TAU * r_ / n
            with k.chi("gan"):
                k.hop(("#7d786c", "#6d6a60", "#8a8475", "#66685a")[rgb.integers(4)], math.sin(q) * r_, y + rgb.uniform(-.03, .05), math.cos(q) * r_, w * rgb.uniform(.8, 1.02), rgb.uniform(.34, .44), .42, ry=q, rx=-.3 + rgb.uniform(-.1, .1), rz=rgb.uniform(-.1, .1), vat=.07)
    for w, d, y, h in ((6.3, 4.7, .36, .2), (6.04, 4.44, .53, .2)):
        k.hop("#8b8678", 0, y, 0, w, h, d, vat=.03, chia=4)
TANG = ((.62, 2.74, 5.78, 4.18, .95, 1.68, .98), (3.0, 4.86, 4.42, 3.35, .72, 1.3, .84), (5.12, 6.5, 2.73, 1.75, .5, .8, .6), (6.74, 7.5, 1.84, 1.84, .5, .8, .28))
for t, (y0, y1, w, d, cw, buoc, dung) in enumerate(TANG):
    for m in range(4):
        L, xa_ = ((w, d), (d, w))[m % 2]
        n = (3, 2)[m % 2] if t < 2 else 1
        lo = [((i - (n - 1) / 2) * buoc, cw, y0 + .02, y0 + dung, "nhon") for i in range(n)]
        if t == 2:  # tầng ba chỉ mở một cửa tròn ở mặt đông
            lo = [(0, .68, 0, y0 + .66, "nguyet")] if m == 0 else []
        with k.tai(0, 0, 0, ry=m * math.pi / 2), k.tai(0, 0, xa_ / 2):
            mat_vom(k, L, y0, y1, lo, VR, "voi", (.34, .3, .24, .18)[t], 8, trong=True, vien=((.1, .08, .07, .05)[t], .035, "#a39e8e", "voi"), vet=vet_reu, oc=.42, xa="#35352f", o_xa="den", sang_xa=np.array([1.2, 1.42, 1.6]))
            with k.chat("voi"):
                for e in (1, -1):  # trụ góc
                    k.hop("#a9a494", e * (L / 2 - .1), (y0 + y1) / 2, .01, .26 - t * .03, y1 - y0, .09, vat=.012)
                with k.chi("gan"):
                    thanh(k, "#8f8b7c", 0, y1 - .24, .02, L, .05, .07)
    with k.chat("voi"):
        with k.chi("gan"):
            tam(k, "#77736a", 0, y0 + .01, 0, w - .1, d - .1, rx=-math.pi / 2)
            with k.o("den"):  # trần hắt sáng ban đêm, thay cho ô cửa phát sáng cũ
                tam(k, "#5f5c54", 0, y1 - .06, 0, w - .1, d - .1, rx=math.pi / 2)
        if t < 3:  # gờ mái hắt, góc cong
            vao = -(w - TANG[t + 1][2]) / 2 - .06
            vanh_mai(k, "#8d897b", w, d, [(0, y1 - .16, 0), (.09, y1 - .13, 0), (.1, y1 - .04, 0), (.2, y1, .3), (.32, y1 + .03, 1), (.33, y1 + .1, 1), (.18, y1 + .15, .55), (0, y1 + .22, .1), (vao, y1 + .27, 0)], .2, 11, vet=.45)
        else:
            vanh_mai(k, "#858174", w, d, [(0, y1 - .1, 0), (.1, y1 - .06, .1), (.26, y1 - .02, 1), (.27, y1 + .05, 1), (.05, y1 + .14, .5), (-.35, y1 + .3, .1), (-.7, y1 + .5, 0), (-.9, y1 + .58, 0)], .22, 11, vet=.45)
            with k.tai(0, 8.25, 0, rx=math.pi / 2):  # mặt nguyệt trên bờ nóc, hai rồng chầu
                k.tien("#8d897b", [(-.04, .01), (-.04, .17), (.04, .17), (.04, .01)], 10)
            for e in (1, -1):
                k.ong("#8d897b", [(e * .95, 8.0, 0), (e * .72, 8.02, 0), (e * .52, 8.16, 0), (e * .36, 8.08, 0), (e * .26, 8.24, 0)], [.02, .05, .06, .055, .03], 5)
        with k.chi("gan"):  # đầu đao nhỏ
            for sx in (1, -1):
                for sz in (1, -1):
                    r_ = .3 if t < 3 else .24
                    y = y1 + (.26 if t < 3 else .22)
                    k.ong("#8d897b", [(sx * (w / 2 + r_ - .12), y - .06, sz * (d / 2 + r_ - .12)), (sx * (w / 2 + r_), y, sz * (d / 2 + r_)), (sx * (w / 2 + r_ + .05), y + .1, sz * (d / 2 + r_ + .05))], [.05, .04, .012], 5)
for x, z, r_, n in ((3.75, .9, .42, 60), (-3.7, -1.0, .45, 70), (-2.6, 2.85, .4, 50), (2.3, -3.1, .42, 50), (.4, 3.4, .3, 30)):
    tan_la(k, x, .3 + r_ * .6, z, r_, r_ * .85, r_ * .9, n, .24, "#33482a", "#5f7a40")
with k.chat("la-xanh"), k.chi("gan"):
    for i in range(130):  # cỏ mọc rìa kè và chân tháp
        q, r_ = rgb.uniform(0, TAU), rgb.uniform(3.6, 4.35)
        k.la("#54632f", (math.sin(q) * r_, .3 - max(0, r_ - 3.8) * .45, math.cos(q) * r_), (rgb.uniform(-.5, .5), 1, rgb.uniform(-.5, .5)), rgb.uniform(.15, .32), .035, "#8c8f52", .4, dot=2)
nhe_xong(k, xa=2400)

k = Khoi("dai-phun")
DAF = "#b3aa98"
with k.chat("da"):
    k.tien(DAF, [(0, 4.7), (.12, 4.7), (.16, 4.55), (.52, 4.5), (.58, 4.68), (.72, 4.7), (.75, 4.66), (.75, 4.28), (.7, 4.22), (.3, 4.2)], 28, dau=False)
    k.tien("#7d8a85", [(.3, 4.25), (.3, .2)], 20, dau=False)
    with k.chi("gan"):
        for i in range(20):  # khe ghép phiến đá quanh thành bể
            a = i * TAU / 20
            thanh(k, "#8b8373", math.sin(a) * 4.5, .34, math.cos(a) * 4.5, .03, .36, .06, ry=a)
    # thân đài ba tầng tiện đá
    k.tien(DAF, [(.3, 1.1), (.62, 1.1), (.68, 1.0), (.75, .62), (.95, .5), (1.15, .3), (1.5, .24), (1.75, .3), (1.9, .42), (1.98, .62)], 14, dau=False)
    k.tien(DAF, [(1.93, .3), (1.98, .9), (2.1, 1.45), (2.26, 1.74), (2.36, 1.8), (2.4, 1.74), (2.33, 1.62), (2.2, 1.1), (2.16, .2)], 20, dau=False, nep=.035, so_nep=14)
    k.tien(DAF, [(2.16, .34), (2.4, .3), (2.55, .17), (2.85, .15), (3.05, .24), (3.12, .5), (3.24, .84), (3.34, .92), (3.38, .88), (3.3, .7), (3.24, .12)], 16, dau=False)
    k.tien(DAF, [(3.24, .16), (3.4, .13), (3.5, .2), (3.62, .2), (3.74, .1), (3.82, .04)], 10)
with k.chat("nuoc"):
    a = np.linspace(0, TAU, 41)[:-1]  # mặt nước lăn tăn
    R = (0.2, .9, 1.6, 2.3, 2.9, 3.5, 4.24)
    V = [(math.sin(q) * r_, .52 + .018 * math.sin(r_ * 7 + math.sin(q * 3) * 1.5) * (r_ < 4), math.cos(q) * r_) for r_ in R for q in a]
    C = np.array([mau("#7ba3a6") * (1.25 if 1.5 < r_ < 2.6 else .95) * rgb.uniform(.92, 1.08) for r_ in R for q in a])
    k.them(V, [[i * 40 + (j + 1) % 40, i * 40 + j, (i + 1) * 40 + j, (i + 1) * 40 + (j + 1) % 40][::1] for i in range(6) for j in range(40)], C)
    k.tien("#8fb3b5", [(2.31, 1.6), (2.315, .3)], 16, dau=False)
    k.tien("#8fb3b5", [(3.32, .74), (3.325, .12)], 12, dau=False)
    for i in range(12):  # tia phun vòng cung
        a = (i + .5) * TAU / 12
        t = np.linspace(0, 1, 9)
        P = [(math.sin(a) * (.12 + 2.55 * q), 3.7 + 1.75 * q - 4.95 * q * q + (.38 * math.sin(q * math.pi)), math.cos(a) * (.12 + 2.55 * q)) for q in t]
        k.ong("#dbe9ea", P, list(np.linspace(.012, .032, 9)), 5)
        with k.chi("gan"):
            for q in range(3):  # giọt văng nơi rơi xuống
                b = a + rgb.uniform(-.06, .06)
                rr = 2.65 + rgb.uniform(-.2, .25)
                k.cau("#dbe9ea", math.sin(b) * rr, .56 + rgb.uniform(0, .25), math.cos(b) * rr, .025, muc=1)
    k.ong("#dbe9ea", [(0, 3.8, 0), (0, 4.24, 0)], [.05, .015], 6)
    for i in range(26):  # rèm nước tràn từ hai đĩa
        a = i * TAU / 26 + rgb.uniform(-.06, .06)
        s, c = math.sin(a), math.cos(a)
        r0, y0, y1 = (1.78, 2.36, .52) if i % 13 < 8 else (.92, 3.36, 2.33)
        k.ong("#cfe0e1", [(s * r0, y0, c * r0), (s * (r0 + .1), y0 - .12, c * (r0 + .1)), (s * (r0 + .2), y1, c * (r0 + .2))], [.03, .022, .012], 4, det=.5)
nhe_xong(k)

# ===== NGOÀI ĐƯỜNG =====
k = Khoi("den-pho")  # đèn cao áp cần đơn
THEP_MA = "#8b9294"
with k.chat("be-tong"):
    k.hop("#8f8a7f", 0, .03, 0, .34, .06, .4, vat=.01)
with k.chat("kim-loai"):
    k.hop(THEP_MA, 0, .075, 0, .3, .03, .3, vat=.005)
    k.tien(THEP_MA, [(.09, .105), (.6, .1), (3.2, .083), (6.5, .062)], 6, dau=False)
    for i in range(4):
        with k.tai(0, .09, 0, ry=i * TAU / 4):
            k.hop(THEP_MA, 0, .09, .125, .012, .16, .06, vat=.003)
            with k.chi("gan"):
                k.tru("#5d6263", .11, .02, .11, .016, .016, .04, 6)
    k.hop("#7b8284", 0, .85, .092, .1, .34, .03, vat=.006)  # cửa đấu điện
    k.tru("#6d7375", 0, .85, .11, .012, .012, .012, 6)
    k.vanh("#7b8284", 0, 6.42, 0, .072, .016, canh=10, ngang=4)
    k.ong(THEP_MA, [(0, 6.4, 0), (0, 6.75, .06), (0, 6.98, .32), (0, 7.1, .8), (0, 7.17, 1.4), (0, 7.2, 1.72)], [.055, .05, .046, .042, .04, .038], 8)
with k.chat("son"):
    V = [(1.62, .05, 7.17, 7.25), (1.72, .1, 7.145, 7.27), (1.95, .165, 7.14, 7.275), (2.35, .17, 7.145, 7.26), (2.5, .13, 7.15, 7.23), (2.55, .07, 7.16, 7.2)]
    vo(k, "#6c7375", V, 5, 14)
    with k.chi("gan"):
        for i in range(6):
            thanh(k, "#596062", 0, 7.275, 1.9 + i * .06, .22, .02, .012)
with k.o("den"):
    tam(k, "#f4ead0", 0, 7.137, 2.13, .27, .46, rx=math.pi / 2)
nhe_xong(k, tia=6)

k = Khoi("den-giao-thong")
with k.chat("kim-loai"):
    k.hop("#6d7375", 0, .02, 0, .3, .04, .3, vat=.006)
    k.tien("#7d8486", [(.03, .09), (.5, .085), (.52, .07), (4.75, .055), (4.8, .03)], 6)
    k.hop("#6d7375", 0, .8, .07, .09, .26, .03, vat=.005)
    for y in (3.72, 4.68):
        k.hop("#5d6263", 0, y, .08, .07, .05, .16, vat=.006)
    for s in (1, -1):
        with k.chi("gan"):
            for q in (1, -1):
                k.tru("#5d6263", s * .11, .05, q * .11, .015, .015, .03, 6)
with k.chat("nhua"):
    for y in (3.8, 4.2, 4.6):  # ba hộp đèn ghép, mỗi hộp có vành và mũ che nắng
        k.hop("#24282a", 0, y, .19, .4, .385, .22, vat=.025)
        with k.tai(0, y, .3, rx=math.pi / 2):
            k.tien("#1b1e20", [(-.01, .175), (.025, .172), (.025, .142), (-.004, .14)], 12, dau=False)
        a = np.linspace(-.35, math.pi + .35, 12)
        P = [(math.cos(q) * r_, y + math.sin(q) * r_, zz) for r_, zz in ((.162, .315), (.17, .47), (.162, .47), (.152, .315)) for q in a]
        # mép mũ vát dần xuống hai bên
        P = [(x, yy, zz if zz < .4 else .36 + .13 * max(0, (yy - y) / .17 + .3) / 1.3) for x, yy, zz in P]
        k.them(P, [[i * 12 + j, (i + 1) * 12 + j, (i + 1) * 12 + j + 1, i * 12 + j + 1][::-1] for i in range(3) for j in range(11)], "#1f2325")
    k.hop("#24282a", 0, 4.81, .19, .3, .05, .18, vat=.015)
with k.chat("nhua"), k.chi("xa"):
    k.hop("#24282a", 0, 4.2, .19, .4, 1.25, .22)
nhe_xong(k, tia=6)
for ten, c, y in (("den-do", "#d8281e", 4.6), ("den-vang", "#e9a81e", 4.2), ("den-xanh", "#1fae5a", 3.8)):
    k = Khoi(ten)  # mặt đèn LED: chao lồi, chấm bóng xếp vòng
    with k.o("sang"), k.chat("nhua"), k.tai(0, y, .3, rx=math.pi / 2):
        m = mau(c)
        k.tien(m * .8, [(.012, .14), (.03, .132), (.045, .09), (.052, .04), (.053, .005)], 12, dau=False)
        with k.chi("gan"):
            for r_, n in ((.0, 1), (.036, 6), (.072, 12), (.108, 18)):
                for i in range(n):
                    a = i * TAU / n
                    h = .053 - r_ * r_ * 2.0
                    k.tien(np.clip(m * 1.3 + .12, 0, 1), [(h - .006, .014), (h + .006, .008)], 6, tam=(math.sin(a) * r_, math.cos(a) * r_))
    k.xong(dam=0)

k = Khoi("cot-dien")  # cột bê tông ly tâm, xà sắt, sứ, hộp công tơ, cáp quấn
with k.chat("be-tong"):
    k.tien("#a39e93", [(0, .2), (2.5, .18), (5, .158), (7.55, .135), (7.6, .1)], 8)
with k.chat("kim-loai"):
    for z in (.17, -.17):
        k.hop("#6f726c", 0, 7.05, z, 2.0, .08, .05, vat=.006)
    k.hop("#6f726c", 0, 6.45, .17, 1.3, .07, .05, vat=.006)
    for s in (1, -1):
        k.ong("#6f726c", [(s * .7, 7.02, .18), (s * .12, 6.5, .16)], .018, 5)
    for y in (6.45, 7.05, 5.75, 5.05):
        k.tru("#7d807a", 0, y, 0, .165, .168, .05, 8)
with k.chat("men"):
    for x in (-.9, -.45, .45, .9):  # sứ cách điện
        k.tien("#7a4a34", [(7.09, .03), (7.13, .055), (7.17, .035), (7.21, .055), (7.25, .035), (7.29, .045), (7.33, .02)], 6, tam=(x, .17))
    for x in (-.55, .55):
        k.tien("#d6d2c6", [(6.49, .03), (6.53, .045), (6.57, .03), (6.62, .02)], 6, tam=(x, .17))
with k.chat("son"):
    for i, (x, y) in enumerate(((-.17, 5.45), (.17, 5.45), (-.17, 4.95), (.17, 4.95))):
        k.hop(("#a9aca6", "#9a9d96")[i % 2], x, y, .32, .3, .42, .2, vat=.015)
        k.hop("#59686b", x, y + .06, .422, .18, .18, .012, vat=.004)
        k.tru("#d9d6ca", x, y + .06, .43, .07, .07, .005, 8)
    k.hop("#6f726c", 0, 5.2, .2, .62, .05, .05, vat=.005)
    k.hop("#c9a63f", 0, 2.2, .183, .2, .26, .01, vat=.003)  # biển nguy hiểm điện
    k.them([(-.06, 2.13, .19), (.06, 2.13, .19), (0, 2.25, .19)], [[0, 1, 2]], "#2a2c2d")
with k.chat("cao-su"):
    for i in range(7):  # cuộn cáp thừa treo trên cột
        k.vanh("#232526", .04 * math.sin(i * 2.1), 4.25 + .05 * math.cos(i * 1.7), .2 + i * .02, .3 + .035 * math.sin(i * 1.3), .014, rx=math.pi / 2 + .1 * math.sin(i), rz=.2 * math.cos(i), canh=14, ngang=4)
    for i in range(6):  # bó dây chạy dọc cột
        a = -.7 + i * .28
        k.ong("#232526", [(math.sin(a) * (.2 + .02 * (j % 2)), y, math.cos(a) * (.2 + .015 * (j % 2))) for j, y in enumerate((3.0, 4.0, 4.7, 5.6, 6.4, 7.0))], .013, 4)
    for i in range(9):  # dây võng từ xà xuống hộp công tơ và ra hai đầu xà
        x0, x1 = rgb.uniform(-.95, .95), rgb.uniform(-.25, .25)
        y1 = rgb.uniform(5.6, 6.2)
        k.ong("#2a2c2e", [(x0, 7.02, .2), (x0 * .8 + x1 * .2, 6.6 - rgb.uniform(0, .4), .26), (x1, y1 - .1, .3), (x1 * .6, y1 - .35, .24)], .009, 4)
nhe_xong(k, tia=6)

k = Khoi("tram-buyt")
with k.chat("gach-via"):
    k.hop("#a49e92", 0, .08, 0, 4.6, .16, 1.9, vat=.02)
SON_T = "#3b5a58"
with k.chat("son"):
    for x in (-2, 0, 2):
        k.hop(SON_T, x, 1.42, -.72, .1, 2.54, .1, vat=.012).hop("#4a5150", x, .175, -.72, .22, .03, .2, vat=.005)
        k.ong(SON_T, [(x, 2.35, -.68), (x, 2.6, -.4), (x, 2.7, .3), (x, 2.68, .85)], .035, 6)
        with k.chi("gan"):
            for s in (1, -1):
                k.tru("#8b8f8d", x + s * .08, .2, -.66, .012, .012, .025, 6)
    k.hop(SON_T, 0, 2.7, .92, 4.8, .16, .06, vat=.015).hop(SON_T, 0, 2.62, -.86, 4.8, .1, .06, vat=.012)
    for v in (.62, 2.2):
        k.hop(SON_T, 0, v, -.72, 3.9, .05, .05, vat=.008)
    for x in (-1.2, -.4, .4, 1.2):  # chân ghế
        k.hop("#4a5150", x, .38, -.36, .05, .44, .34, vat=.006)
    # bản đồ tuyến và áp phích trên vách
    for x, w, c in ((-1.0, 1.3, "#d8d2c0"), (1.0, 1.0, "#b9c6c0")):
        k.hop("#7d8583", x, 1.45, -.67, w, 1.15, .035, vat=.006)
        tam(k, c, x, 1.45, -.65, w - .08, 1.07)
    with k.chi("gan"):
        for i, c in enumerate(("#a8302c", "#33607a", "#4f7050", "#b98a35")):
            P = [(-1.55 + j * .18, 1.1 + i * .2 + .1 * math.sin(j * 1.3 + i * 2), -.645) for j in range(7)]
            k.ong(c, P, .012, 4)
            for p in P[::2]:
                k.cau("#f1eee4", *p, .02, muc=1)
        for i in range(5):
            tam(k, "#6f7a76", 1.0, 1.85 - i * .17, -.645, (.7, .82, .6, .8, .5)[i], .06)
with k.chat("ton"):
    k.hop("#8fa19f", 0, 2.78, .03, 4.8, .035, 1.86, rx=-.04, vat=.006)
with k.chat("kinh"):
    for x in (-1, 1):
        k.hop("#8aa3a6", x, 1.41, -.72, 1.84, 1.5, .012, vat=.002)
with k.chat("go-tron"):
    for i in range(4):
        k.hop("#8a623f", 0, .62, -.5 + i * .095, 3.2, .035, .08, vat=.006, lech=.08)
    for i in range(2):
        k.hop("#8a623f", 0, .86 + i * .13, -.6 - i * .02, 3.2, .09, .03, rx=-.12, vat=.006, lech=.08)
with k.chat("kim-loai"):  # cột biển dừng
    k.ong("#8b9092", [(2.38, .16, .55), (2.38, 2.66, .55)], .032, 8)
with k.o("den"), k.chat("nhua"):
    k.hop("#c99a2e", 2.38, 2.2, .55, .08, .62, .62, vat=.015)
chu(k, "BUS", 2.424, 2.27, .55, .17, "#2a3a55", .5, math.pi / 2, o="goc", chat="son")
chu(k, "BUS", 2.336, 2.27, .55, .17, "#2a3a55", .5, -math.pi / 2, o="goc", chat="son")
with k.chat("son"):
    for s in (1, -1):
        tam(k, "#f1eee4", 2.38 + s * .043, 2.03, .55, .5, .13, s * math.pi / 2)
nhe_xong(k, tia=8)

k = Khoi("thung-rac")  # thùng nhựa 240 lít có bánh
XR = "#39604a"
with k.chat("nhua"):
    V = [(.055, .235, .24, 0, .02), (.07, .25, .255, 0, .02), (.5, .28, .29, 0, .01), (.93, .31, .33, 0, 0), (.95, .335, .355, 0, 0), (1.0, .335, .355, 0, 0)]
    a = np.linspace(0, TAU, 28, endpoint=False) + .11
    e = lambda q: math.copysign(abs(q) ** .32, q)
    P = np.array([(e(math.cos(q)) * rx, y, e(math.sin(q)) * rz + dz) for y, rx, rz, _, dz in V for q in a])
    C = np.outer([(.75 + .3 * p[1]) * rgb.uniform(.92, 1.04) for p in P], mau(XR))
    n = 28
    k.them(P, [[i * n + (j + 1) % n, i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n] for i in range(5) for j in range(n)] + [list(range(n))], C)
    # nắp vồng có gờ, tay kéo sau, bản lề
    P = np.array([(e(math.cos(q)) * rx, y, e(math.sin(q)) * rz + .015) for y, rx, rz in ((1.0, .36, .375), (1.035, .36, .375), (1.06, .33, .345), (1.085, .2, .22), (1.09, .02, .02)) for q in a])
    k.them(P, [[i * n + (j + 1) % n, i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n] for i in range(4) for j in range(n)] + [list(range(4 * n, 5 * n))[::-1], list(range(n))], tron(XR, "#1d2f25", .25))
    k.ong("#2d4a39", [(-.24, .96, -.33), (-.24, 1.0, -.41), (.24, 1.0, -.41), (.24, .96, -.33)], .016, 6)
    for x in (-.2, .2):
        k.hop("#2d4a39", x, 1.03, -.36, .09, .05, .06, vat=.01)
    k.hop("#2d4a39", 0, .985, .4, .3, .03, .05, vat=.008)
    for x in (-.17, 0, .17):  # gân dọc thân
        k.hop(tron(XR, "#1d2f25", .15), x, .3, .286, .035, .36, .014, rx=.08, vat=.004)
    for s in (1, -1):
        with k.tai(s * .27, .1, -.25, rz=math.pi / 2):
            k.tien("#7d8280", [(-.028, .05), (.028, .05)], 6)
with k.chat("cao-su"):
    for s in (1, -1):
        with k.tai(s * .27, .1, -.25, rz=math.pi / 2):
            k.tien("#222425", [(-.025, .06), (-.025, .092), (-.015, .1), (.015, .1), (.025, .092), (.025, .06)], 8, dau=False)
    k.ong("#33383a", [(-.27, .1, -.25), (.27, .1, -.25)], .012, 6)
with k.chat("son"):  # nhãn tái chế
    tam(k, "#d9d6ca", 0, .66, .318, .26, .2, rx=.08)
    for i in range(3):
        with k.tai(0, .66, .3215, rx=.08, rz=i * TAU / 3):
            k.them([(-.045, .03, 0), (.02, .03, 0), (.02, .015, 0), (.05, .04, 0), (.02, .068, 0), (.02, .052, 0), (-.045, .052, 0)], [[0, 1, 5, 6], [2, 3, 4]], "#3f7a52")
nhe_xong(k, tia=6)

k = Khoi("ban-ghe-nhua")  # bàn ghế nhựa quán cóc: mặt có khe thoáng, chân máng chữ V
with k.chat("nhua"):
    def ghe(c, w, h, day_):
        m = mau(c)
        k.hop(m, 0, h - .012, 0, w, .024, w, vat=.01)
        for s in (0, 1, 2, 3):
            with k.tai(0, 0, 0, ry=s * math.pi / 2):
                k.hop(m * .9, 0, h - .045, w / 2 - .008, w - .03, .06, .012, vat=.004)
                thanh(k, m * .85, 0, h * .4, w / 2 + day_ * .55 - .006, w * .95, .025, .012)
                e, d = w / 2 - .005, w / 2 + day_  # chân: hai má vuông góc, choãi ra dưới
                t = w * .16
                P = [(e - t, h - .03, e), (e, h - .03, e), (e, h - .03, e - t), (d - t * .7, 0, d), (d, 0, d), (d, 0, d - t * .7)]
                k.them(P, [[3, 4, 1, 0], [4, 5, 2, 1]], m * .92)
                k.them(np.array(P) - (.008, 0, .008), [[0, 1, 4, 3], [1, 2, 5, 4]], m * .6)
        with k.chi("gan"):
            for i in range(5):
                thanh(k, m * .45, (i - 2) * w * .13, h + .0003, 0, w * .045, .001, w * .5)
    ghe("#a3322b", .7, .5, .03)
    for i in range(4):
        a = i * TAU / 4 + .78 * 2
        with k.tai(math.sin(a) * .82, 0, math.cos(a) * .82, ry=a + (.12, -.2, .07, -.1)[i]):
            ghe(("#33588c", "#33588c", "#3b6496", "#2e507f")[i], .3, .31, .028)
    k.tien("#b9b5a8", [(.5, .04), (.6, .045), (.605, .04), (.56, .036)], 6, dau=False, tam=(.2, -.18))  # ống đũa
    with k.chi("gan"):
        for i in range(7):
            k.ong("#b08c5c", [(.2 + .02 * math.cos(i), .52, -.18 + .02 * math.sin(i)), (.2 + .045 * math.cos(i * 1.9), .605 + .004 * i, -.18 + .045 * math.sin(i * 1.9))], .004, 4)
with k.chat("men"):
    for x, z in ((-.12, .14), (.16, .12)):
        k.tien("#e4e0d3", [(.5, .04), (.512, .045), (.54, .085), (.568, .1), (.57, .096), (.545, .08), (.53, .01)], 8, dau=False, tam=(x, z))
        k.tien("#9c5a34", [(.55, .084), (.552, .01)], 8, tam=(x, z))
    k.tien("#6d2f24", [(.5, .025), (.57, .027), (.59, .012), (.608, .012)], 6, tam=(.06, -.24))
nhe_xong(k, tia=6)

k = Khoi("rao-chan")  # rào chắn công trường: hai chân chữ A sắt góc, ván phản quang sọc chéo
with k.chat("son"):
    for y, h in ((.74, .24), (.4, .16)):
        n, w = 9, 2.0
        k.hop("#d9d5c9", 0, y, 0, w, h, .03, vat=.005)
        for ra in (1, -1):
            for i in range(-1, n):
                x0, b = -w / 2 + i * w / (n - .5), w / (n - .5) / 2
                P = np.clip([x0, x0 + b, x0 + b + h, x0 + h], -w / 2 + .006, w / 2 - .006)
                if P[2] - P[0] > .02:
                    k.them([(P[0], y - h / 2 + .006, ra * .0162), (P[1], y - h / 2 + .006, ra * .0162), (P[2], y + h / 2 - .006, ra * .0162), (P[3], y + h / 2 - .006, ra * .0162)], [[0, 1, 2, 3][::ra]], "#b5392c") if P[1] - P[0] > .01 and P[2] - P[3] > .01 else None
with k.chat("kim-loai"):
    for x in (-.75, .75):
        for s in (1, -1):
            k.hop("#5a6062", x, .43, s * .1, .045, .88, .03, rx=-s * .19, vat=.005)
            k.hop("#4a5052", x, .015, s * .175, .1, .03, .05, vat=.006)
        k.hop("#5a6062", x, .2, 0, .03, .03, .28, vat=.004)
        for y in (.74, .4):
            with k.tai(x, y, .03, rx=math.pi / 2), k.chi("gan"):
                k.tru("#8b9092", 0, 0, 0, .014, .016, .02, 6)
nhe_xong(k, tia=6)

k = Khoi("cong-dien-tu")  # cổng đường đua, mục tiêu bay
k.vanh("#ffffff", 0, 0, 0, 4, .22, rx=math.pi / 2, canh=28, ngang=6)
k.xong(dam=0)

# ===== PHỐ CỔ: nhà vàng ngói âm dương =====
def den_long(k, x, y, z, r, c, o="goc"):
    """Đèn lồng Hội An: gọng tre căng lụa nổi múi, tua chỉ."""
    with k.o(o), k.chat("son"):
        a = np.linspace(-1.2, 1.2, 9)
        V = [(y + math.sin(q) * r * .95, r * math.cos(q) ** .8) for q in a]
        n = 16
        P = np.array([(x + math.sin(j * TAU / n) * R * (1 if j % 2 else .93), yy, z + math.cos(j * TAU / n) * R * (1 if j % 2 else .93)) for yy, R in V for j in range(n)])
        f = np.array([(1 if j % 2 else .7) * (.75 + .35 * math.cos(q)) for q in a for j in range(n)])
        k.them(P, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(8) for j in range(n)], np.outer(f, mau(c)))
    with k.chat("go-tron"):
        for s in (1, -1):
            k.tien("#3b271b", [(y + s * r * .93 - .02, r * .42), (y + s * r * .93 + .02, r * .42)], 6, tam=(x, z))
        k.ong("#3b271b", [(x, y + r, z), (x, y + r * 1.5, z)], .008, 4)
        k.ong("#a8742e", [(x, y - r * .9, z), (x, y - r * 1.35, z), (x, y - r * 2.1, z)], [.012, .03, .038], 5)


for ten, tang, W, chu_bien, c_cua, vang in (("co-a", 1, 7, "TIỆM TRÀ", "#5b3a26", "#d3a24c"), ("co-b", 2, 7, "HIỆU VẢI", "#50614f", "#cf9a45"), ("co-c", 2, 9, "NHÀ CỔ PHÚC AN", "#4a3020", "#d8ac5a")):
    k = giam(Nha(ten))
    k.mau_san = {"tuong": vang}
    D, T = 9, 3.2
    H, z = T * tang, D / 2
    n = 3 if W < 8 else 4
    GO, GO2 = "#4c3122", "#6b4730"
    with k.chat("da"):
        k.hop("#8f8778", 0, .1, .3, W + .2, .2, D + .8, vat=.03)
        for i in range(n):
            k.hop("#7f786b", -W / 2 + (i + .5) * W / n, .05, z + 1.0, W / n - .04, .12, .5, vat=.02)
    with k.chat("be-tong"):
        k.hop("#a37a5c", 0, .215, z + .33, W + .1, .03, .72, vat=.008)
    lo = []
    for i in range(n):  # cửa bức bàn, ván ghép
        x, w = -W / 2 + (i + .5) * W / n, W / n * .8
        lo.append((x - w / 2 + W / 2, x + w / 2 + W / 2, 0, 2.45))
        giua = i == n // 2
        if giua:  # gian giữa mở cửa nhìn vào nhà
            hoc(k, x, .22, z - .18, w, 2.43, 1.5, "#a8855a", "#7d5c48")
            with k.chat("go-tron"):
                for s in (1, -1):
                    k.hop(GO2, x + s * (w / 2 - .05), 1.42, z - .5, .05, 2.3, .62, vat=.01)
                    k.hop(GO, x + s * (w / 2 - .03), 1.42, z - .1, .08, 2.42, .16, vat=.01)
                k.hop(GO, x, .75, z - 1.35, 1.2, .9, .45, vat=.02).hop(GO, x, .28, z - .06, w, .12, .14, vat=.02)
                for q in range(5):
                    k.tien(("#c9c2ae", "#54748a", "#8a4a35")[q % 3], [(1.2, .06), (1.3, .09), (1.42, .05), (1.46, .06)], 6, tam=(x - .44 + q * .22, z - 1.35))
        else:
            cua_van(k, x, .2, z - .08, w, 2.45, 4, c_cua if tang > 1 else GO2)
        with k.chat("go-tron"):
            k.hop(GO, x, 2.72, z + .03, w + .1, .12, .1, vat=.015)
            for s in (1, -1):  # mắt cửa
                with k.tai(x + s * .22, 2.72, z + .09, rx=math.pi / 2):
                    k.tien("#a8742e", [(-.02, .075), (.02, .075), (.035, .03)], 6)
    # cột hiên kê đá, kèo, đòn tay
    with k.chat("go-tron"):
        for i in range(n + 1):
            x = min(max(-W / 2 + i * W / n, -W / 2 + .12), W / 2 - .12)
            k.tien(GO, [(.36, .085), (1.4, .095), (2.72, .08)], 6, dau=False, tam=(x, z + 1.0))
            k.hop(GO, x, 2.92, z + .62, .08, .16, 1.35, rx=.36, vat=.015)
            k.hop(GO2, x, 2.5, z + .5, .07, .13, 1.05, vat=.015)
        k.hop(GO, 0, 2.74, z + 1.02, W, .15, .1, vat=.015)
        for i in range(int(W / .42)):
            with k.chi("gan"):
                thanh(k, GO2, -W / 2 + .2 + i * (W - .4) / (int(W / .42) - 1), 3.0, z + .68, .05, .06, 1.42, rx=.36)
    with k.chat("da"):
        for i in range(n + 1):
            x = min(max(-W / 2 + i * W / n, -W / 2 + .12), W / 2 - .12)
            k.tien("#8d877a", [(.0, .17), (.14, .17), (.2, .15), (.3, .15), (.37, .11)], 6, tam=(x, z + 1.0))
    doc_ngoi(k, -W / 2 - .2, W / 2 + .2, (2.84, z + 1.42), (3.36, z), .28, 5, "#7d5743")
    if tang == 2:
        for i in range(n):
            x = -W / 2 + (i + .5) * W / n
            lo.append((x - .55 + W / 2, x + .55 + W / 2, T + .55, T + 2.55))
            cua_van(k, x, T + .75, z - .08, 1.1, 2.0, 2, "#40594d", kinh=.4)
        with k.chat("go-tron"):
            k.hop(GO2, 0, T + .4, z + .38, W, .1, .8, vat=.015)
            k.hop(GO, 0, T + 1.2, z + .72, W, .08, .09, vat=.015).hop(GO, 0, T + .56, z + .72, W, .06, .07, vat=.01)
            m = int(W / .16)
            with k.chi("xa"):  # con tiện nhìn xa chỉ còn một dải gỗ mờ
                thanh(k, "#5a4030", 0, T + .87, z + .72, W, .34, .02)
            for i in range(m + 1):
                x = -W / 2 + .04 + i * (W - .08) / m
                if i % 11 == 0:
                    k.hop(GO, x, T + .82, z + .72, .09, .84, .09, vat=.01)
                else:
                    with k.chi("gan"):
                        k.tien(GO2, [(T + .58, .014), (T + .7, .03), (T + .85, .017), (T + 1.0, .03), (T + 1.17, .014)], 5, dau=False, tam=(x, z + .72))
            for x in np.linspace(-W / 2 + .06, W / 2 - .06, n + 1):
                k.hop(GO, x, T + 1.9, z + .72, .09, 2.6, .09, vat=.012)
    vach(k, (-W / 2, z), (W / 2, z), H, .2, lo=lo, oc=.55, ban=.62, co=1.5, mx="#3d3128", den=0)
    for s in (1, -1):
        a, b = ((W / 2, z), (W / 2, -z)) if s > 0 else ((-W / 2, -z), (-W / 2, z))
        vach(k, a, b, H, .2, oc=.7, ban=.85, co=1.7)
    ls = [(q, q + .9, t * T + 1.1, t * T + 2.1) for t in range(tang) for q in (1.1, W - 2.0)]
    dat, ry = vach(k, (W / 2, -z), (-W / 2, -z), H, .2, lo=ls, oc=.7, ban=.8, co=1.7, mx="#3f4f42", den=0)
    with k.chat("go-tron"):
        for q in ls:
            with k.tai(*dat((q[0] + q[1]) / 2, (q[2] + q[3]) / 2, -.06), ry=ry):
                for s in (1, -1):
                    k.hop("#4d5f50", s * .225, 0, 0, .43, .98, .04, vat=.01)
                    for j in (-.3, .3):
                        thanh(k, "#40513f", s * .225, j, .025, .4, .06, .02)
    mai_hai_doc(k, W, D, H + .2, 2.1, .35, .28, 11, "#7d5743", "#a59c8a", ban=.8)
    with k.chat("be-tong"):  # đầu nóc đắp vữa cong
        for s in (1, -1):
            for q in (1, -1):
                k.ong("#a59c8a", [(s * W / 2 + s * .28, H + 2.36, 0), (s * W / 2 + s * .28, H + 2.18, q * .4), (s * W / 2 + s * .28, H + 1.95, q * .75)], [.13, .11, .07], 6)
            k.hop("#a59c8a", s * (W / 2 + .1), H + 2.42, 0, .55, .24, .2, vat=.06)
    with k.chat("go-tron"):  # hoành phi trên cửa giữa
        x = -W / 2 + (n // 2 + .5) * W / n
        k.hop("#3a231a", x, 2.42, z + 1.1, 1.9, .42, .06, vat=.012)
    chu(k, chu_bien, x, 2.42, z + 1.135, .19, "#c79a45", 1.65, o="goc", chat="son")
    for i in range(n):  # đèn lồng dưới hiên
        if i != n // 2:
            den_long(k, -W / 2 + (i + .5) * W / n, 2.2, z + 1.0, .19, ("#a83226", "#c98a2c", "#9c3a5c")[i % 3])
    # giàn hoa giấy leo góc hiên
    with k.chat("go-tron"):
        k.ong("#6d5a45", [(-W / 2 + .05, .1, z + 1.25), (-W / 2 + .12, 1.2, z + 1.2), (-W / 2 + .02, 2.3, z + 1.3), (-W / 2 + .3, 3.1, z + 1.2), (-W / 2 + 1.4, 3.45, z + .9)], [.05, .045, .04, .03, .015], 6)
    for i, (x, y, rx, ry_) in enumerate(((.25, 3.25, .5, .3), (.95, 3.38, .55, .28), (1.75, 3.35, .5, .22), (.05, 2.7, .28, .4))):
        tan_la(k, -W / 2 + x, y, z + 1.05 - (i == 1) * .2, rx, ry_, .42, (130, 130, 90, 80)[i], .16, hoa=("#b23a78", "#a8326e")[i % 2], ty=.6)
    chau_cay(k, W / 2 - .55, .2, z + .72, .75, 22, "#7f5a44")
    nhe_xong(k, xa=3600)

k = Khoi("day-den-long")  # dây đèn lồng giăng ngang phố, dài 9 m theo trục x
P = [(x, 4.4 + (x / 4.5) ** 2 * .9, 0) for x in np.linspace(-4.5, 4.5, 15)]
with k.chat("cao-su"):
    k.ong("#2a2624", P, .014, 5)
    k.ong("#2a2624", [(x, y + .03 + .02 * math.sin(i * 2.2), .015) for i, (x, y, _) in enumerate(P)], .007, 4)
for i, c in enumerate(("#b32d22", "#cf8f2a", "#a8386a", "#3f7f95", "#6f8f3f", "#cf8f2a", "#b32d22")):
    x = -3.6 + i * 1.2
    r_ = (.29, .25, .3, .27, .25, .3, .27)[i]
    y = 4.4 + (x / 4.5) ** 2 * .9 - r_ * 1.5
    den_long(k, x, y, 0, r_, c, "den")
nhe_xong(k, dam=.2, tia=6)

# ===== CHÙA CẦU =====
k = Khoi("chua-cau")  # cầu có mái: hai mố đầu mỗi mố hai vòm, giữa năm nhịp kê trên bốn trụ, sàn ván cong, hai gian đầu mái thấp, miếu nhỏ bên hông
giam(k, sai=.006)
f = lambda x: .3 + 1.1 * np.sin(math.pi * (np.asarray(x, float) / 18 + .5))
GO, GO2, VC = "#6b3a2a", "#4f2c21", "#c7b08c"
VOM = [(-1.0, 1.35, -1.2, -.5, "tron", .6), (.95, 1.25, -1.2, -.72, "tron", .5)]  # hai vòm của mố, tính từ giữa mố, phía lòng lạch trước
TRU = (-2.82, -.94, .94, 2.82)


def vet_da(x, y, d):
    """Đá ố nước: ngấn rêu chân mố, vệt đen dưới mép sàn."""
    s = np.clip(.5 + .5 * np.sin(x * 4.3 + 1.3 * np.sin(x * 1.7)), 0, 1)
    v = 1 - .35 * s * np.exp(-(d - y) / .35) - .1 * rgb.uniform(0, 1, len(x))
    b = (.6 * np.exp(-(y + 1.2) / .4))[:, None]
    return np.outer(v, (1, 1, 1)) * (1 - b) + b * np.array([.42, .5, .33])


for s in (1, -1):
    with k.tai(0, 0, 0, ry=0 if s > 0 else math.pi), k.tai(0, 0, 2.6):
        for e in (1, -1):
            with k.tai(e * 6.85, 0, 0):
                mat_vom(k, 4.3, -1.2, lambda x, e=e: f(np.asarray(x) + e * 6.85) - .16, [(e * q[0], *q[1:]) for q in VOM], "#a59a86", "da", 2.6, 10, vien=(.2, .06, "#8d8474", "da"), vet=vet_da, oc=.7, rong=True, sang_xa=np.array([.72, .82, .82]))
        # dầm mép sàn và tay vịn đi theo độ cong
        X = np.linspace(-9, 9, 19)
        for x0, x1 in zip(X, X[1:]):
            y0, y1 = f(x0), f(x1)
            with k.chat("go-tron"):
                thanh(k, GO2, (x0 + x1) / 2, (y0 + y1) / 2 - .1, .02, math.hypot(1, y1 - y0) + .02, .2, .16, rz=math.atan2(y1 - y0, x1 - x0))
with k.chat("da"):
    for x in TRU:  # bốn trụ giữa lạch, mũi rẽ nước hai đầu
        h = float(f(x)) - .42
        hop_nhe(k, "#93897a", x, (h - 1.2) / 2, 0, .5, h + 1.2, 4.7, tren=(1, 1))
        hop_nhe(k, "#8d8575", x, h - .06, 0, .66, .16, 5.0, tren=(1, 1), day=True)
        for s in (1, -1):
            k.them([(x - s * .25, -1.2, s * 2.35), (x, -1.2, s * 2.68), (x + s * .25, -1.2, s * 2.35), (x - s * .25, h - .3, s * 2.35), (x, h - .3, s * 2.68), (x + s * .25, h - .3, s * 2.35)], [[0, 1, 4, 3], [1, 2, 5, 4], [3, 4, 5]], "#8d8575")
    for s in (1, -1):  # mặt trong của mố
        tam(k, "#8a806f", s * 4.7, -.16, 0, 5.2, 2.08, ry=-s * math.pi / 2)
MOC = (-4.7, *TRU, 4.7)
with k.chat("go-tron"):
    for a, b in zip(MOC, MOC[1:]):  # dầm dọc kê trên trụ, mặt dưới sàn
        ya, yb = float(f(a)), float(f(b))
        with k.chi("gan"):
            for z in (-2.3, -.8, .8, 2.3):
                thanh(k, GO2, (a + b) / 2, (ya + yb) / 2 - .24, z, math.hypot(b - a, yb - ya), .28, .2, rz=math.atan2(yb - ya, b - a))
        k.them([(a, ya - .04, 2.6), (a, ya - .04, -2.6), (b, yb - .04, -2.6), (b, yb - .04, 2.6)], [[0, 1, 2, 3]], "#33241b")


def linh_thu(k, khi):
    """Tượng gỗ ngồi chầu cao 1,1 m kể cả bệ, mặt nhìn +z. khi: khỉ, ngược lại là chó."""
    c, c2 = ("#6e4a30", "#80583a") if khi else ("#74502f", "#5a3b25")
    with k.chat("da"):
        k.hop("#8d8577", 0, .11, 0, .5, .22, .62, vat=.02)
    with k.chat("go-tron"):
        with k.chi("xa"):
            k.tien(c, [(.2, .2), (.55, .17), (.82, .1), (.95, .13), (1.1, .04)], 5)
        with k.chi("gan"):
            than = [((0, .42, -.1), (.17, .2, .19), 0, c), ((0, .64, -.02), (.14, .22, .13), 0, c)]
            if khi:
                than += [((0, .93, .04), (.115, .125, .115), 0, c), ((0, .895, .13), (.07, .06, .07), 0, c2), ((0, .97, .125), (.075, .03, .04), 0, c2)]
                for s in (1, -1):
                    than += [((s * .12, .945, .03), (.03, .045, .02), 0, c2), ((s * .15, .43, .1), (.065, .075, .17), 0, c), ((s * .15, .32, .22), (.05, .14, .055), 0, c), ((s * .15, .245, .27), (.05, .03, .09), 0, c2),
                             ((s * .165, .66, .04), (.05, .14, .06), 0, c), ((s * .16, .55, .16), (.042, .05, .12), 0, c), ((s * .14, .52, .26), (.045, .035, .05), 0, c2)]
            else:
                than += [((0, .78, .05), (.095, .13, .1), 0, c), ((0, .94, .08), (.105, .1, .115), 0, c), ((0, .905, .2), (.055, .05, .1), 0, c2)]
                for s in (1, -1):
                    than += [((s * .085, 1.02, .04), (.032, .075, .025), 0, c2), ((s * .15, .36, -.02), (.07, .13, .16), 0, c), ((s * .16, .25, .12), (.045, .035, .12), 0, c),
                             ((s * .085, .55, .13), (.05, .14, .06), 0, c), ((s * .085, .36, .16), (.042, .15, .045), 0, c), ((s * .085, .25, .2), (.05, .032, .08), 0, c2)]
            k.nan(than, luoi=.022, muot=3, giu=.085)
            duoi = [(0, .27, -.26), (.12, .27, -.27), (.22, .3, -.14), (.24, .3, 0)] if khi else [(0, .3, -.26), (.03, .45, -.32), (.02, .6, -.27), (-.02, .66, -.18)]
            k.ong(c, duoi, [.035, .035, .03, .02], 5)
            for s in (1, -1):  # mắt
                k.cau("#1b1411", s * (.042 if khi else .055), .94 if khi else .965, .165 if khi else .172, .014, muc=1)


for s in (1, -1):  # đầu đông đôi khỉ, đầu tây đôi chó, ngồi hai bên lối vào
    for z in (1.93, -1.93):
        with k.tai(s * 7.55, float(f(7.55)) - .02, z, ry=s * math.pi / 2):
            linh_thu(k, s > 0)
for s in (1, -1):  # đầu mố
    with k.tai(s * 9, 0, 0, ry=s * math.pi / 2), k.chat("da"):
        tam(k, "#978d7b", 0, -.46, 0, 5.2, 1.5)
n = 72
X = np.linspace(-9, 9, n + 1)
with k.chat("go-tron"):  # ván sàn lát ngang, mỗi tấm một sắc
    V = [(x, float(f(x)), z) for a, b in zip(X, X[1:]) for x, z in ((a + .012, 2.6), (b - .012, 2.6), (b - .012, -2.6), (a + .012, -2.6))]
    k.them(V, [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(n)], np.repeat([mau("#7d6048") * rgb.uniform(.72, 1.12) for _ in range(n)], 4, 0),
           nhe=([(x, float(f(x)), z) for x in X[::9] for z in (2.6, -2.6)], [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(8)], [min(4 * n - 1, i * 36) for i in range(9) for _ in (0, 1)]))
    with k.chi("gan"):
        k.them([(x, float(f(x)) - .03, z) for x in X[::4] for z in (2.6, -2.6)], [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(n // 4)], "#2a1d16")
COT = [-8.5, -6.6] + [-6.6 + 13.2 * i / 7 for i in range(1, 7)] + [6.6, 8.5]
YM = lambda x, z: (4.55 + (3.95 - abs(z)) * .5) if abs(x) < 6.7 else (4.1 + (3.85 - abs(z)) * .5)  # mặt dưới mái
for i, x in enumerate(COT):
    y0 = float(f(x))
    for s in (1, -1):
        yt = YM(x, 2.35) - .1
        with k.chat("da"), k.chi("gan"):
            hop_nhe(k, "#8d8577", x, y0 + .06, s * 2.35, .4, .22, .4, tren=(.8, .8))
        with k.chat("go-tron"):
            with k.chi("gan"):
                k.tien(GO, [(y0 + .14, .125), (y0 + 1.2, .14), (yt, .12)], 8, dau=False, tam=(x, s * 2.35))
            with k.chi("xa"):
                hop_nhe(k, GO, x, (y0 + yt) / 2, s * 2.35, .26, yt - y0 + .1, .26, tren=(1, 1))
            with k.chi("gan"):  # kẻ đỡ mái hiên
                k.ong(GO2, [(x, yt - .75, s * 2.4), (x, yt - .4, s * 2.95), (x, YM(x, 3.5) - .1, s * 3.5)], [.06, .055, .04], 4)
    with k.chat("go-tron"):  # vì nóc chồng rường
        yb = YM(x, 2.35) - .22
        yn = YM(x, 0)
        thanh(k, GO2, x, yb, 0, .2, .26, 5.0)
        with k.chi("gan"):
            for h, w in ((.45, 2.9), (.85, 1.5)):
                thanh(k, GO2, x, yb + h, 0, .16, .2, w)
                for s in (1, -1):
                    thanh(k, GO, x, yb + h - .2, s * w * .38, .16, .22, .2)
            thanh(k, GO, x, (yb + yn) / 2 + .4, 0, .14, yn - yb - .8, .16)
for (a, b) in zip(COT, COT[1:]):  # lan can, ghế, xà dọc
    x, L = (a + b) / 2, b - a - .24
    ya, yb = float(f(a + .12)), float(f(b - .12))
    g, ym = math.atan2(yb - ya, L), (ya + yb) / 2
    for s in (1, -1):
        with k.chat("go-tron"):
            if abs(x) < 6.6:
                thanh(k, GO2, x, YM(x, 2.35) - .3, s * 2.35, b - a, .2, .14)
                with k.chi("gan"):
                    thanh(k, GO, x, YM(x, 2.35) - .62, s * 2.35, b - a, .12, .08)
            else:
                thanh(k, GO2, x, YM(x, 2.35) - .3, s * 2.35, b - a, .2, .14)
            if s < 0 and abs(x) < 2.9:
                continue  # gian giữa mở vào miếu
            with k.chi("gan"):
                for h, t_, d_ in ((.2, .1, .1), (.72, .07, .08), (1.05, .1, .13)):
                    thanh(k, GO, x, ym + h, s * 2.35, L, t_, d_, rz=g)
            with k.chi("xa"):
                k.them([(x + e * L / 2, ym + e * (yb - ya) / 2 + h, s * 2.33) for e, h in ((-1, .2), (1, .2), (1, 1.05), (-1, 1.05))] * 2, [[0, 1, 2, 3], [7, 6, 5, 4]], "#5a3225")
            with k.chi("gan"):
                thanh(k, "#74412e", x, ym + .46, s * 2.35, L, .46, .035, rz=g)
                m = max(4, round(L / .28))
                for j in range(m):
                    u = (j + .5) / m - .5
                    thanh(k, GO, x + u * L, ym + u * (yb - ya) + .88, s * 2.35, .04, .28, .04)
            if abs(x) < 6.6:  # ghế ván dọc cầu, chừa gian đầu cho tượng
                thanh(k, "#7b5a42", x, ym + .46, s * 1.95, L + .2, .06, .42, rz=g)
MN = dict(cot=.56, c="#7d6050", go=.065, reu=.6, vien="#a9a392", mep="#5a3b2a")
BO = "#aaa594"


def bo_noc(x0, x1, y, z=0.0, cong=.35, hai=(1, 1)):
    """Bờ nóc xây gạch trát vôi, hai đầu vểnh nhẹ."""
    u = np.linspace(-1, 1, 11)
    P = [((x0 + x1) / 2 + q * (x1 - x0) / 2, y + cong * abs(q) ** 4 * hai[int(q > 0)]) for q in u]
    with k.chat("voi"):
        V = [(x, yy + h, z + e) for x, yy in P for h, e in ((-.12, .13), (.2, .13), (.26, .17), (.34, .17), (.34, -.17), (.26, -.17), (.2, -.13), (-.12, -.13))]
        k.them(V, [[i * 8 + j, i * 8 + 8 + j, i * 8 + 9 + j, i * 8 + 1 + j] for i in range(10) for j in range(7)] + [list(range(8))[::-1], list(range(80, 88))], BO, lech=.05)


for x0, x1, zz, yd, yn, h in ((-6.95, 6.95, 3.95, 4.55, 6.525, 8), (-9.55, -6.7, 3.85, 4.1, 6.025, 7), (6.7, 9.55, 3.85, 4.1, 6.025, 7)):
    for s in (1, -1):
        lop(k, x0, x1, (yd, s * zz), (yn, 0), "#755d4d", hang=h, **MN)
    ra = (x0, x1) if x1 - x0 > 5 else (x0,) if x0 < 0 else (x1,)
    for x in ra:  # hồi bít ván, gian giữa trát vôi
        s = 1 if x > 0 else -1
        xx = x - s * (.3 if x1 - x0 > 5 else .75)
        with k.tai(xx, 0, 0, ry=s * math.pi / 2), k.chat("voi" if x1 - x0 > 5 else "go-tron"):
            b = (yn - yd) / zz
            w = 2.6
            k.them([(-w, yn - .06 - w * b, 0), (w, yn - .06 - w * b, 0), (0, yn - .06, 0)] * 2, [[0, 1, 2], [5, 4, 3]], VC if x1 - x0 > 5 else "#6f4a36")
            with k.chat("go-tron"):
                k.hop(GO2, 0, yn - .1 - w * b, .03, 2 * w, .22, .14, vat=.02)
bo_noc(-7.0, 7.0, 6.56, cong=.14)
bo_noc(-9.9, -6.65, 6.1, cong=.4, hai=(1, 0))
bo_noc(6.65, 9.9, 6.1, cong=.4, hai=(0, 1))
with k.chat("men"), k.chi("gan"):  # đĩa sứ gắn bờ nóc như phố cổ
    for x in np.linspace(-5.4, 5.4, 7):
        for s in (1, -1):
            with k.tai(x, 6.62, s * .135, rx=s * math.pi / 2):
                k.tien("#c9d3d6", [(0, .1), (.02, .09)], 6)
# miếu nhỏ thờ Bắc Đế Trấn Võ, dựa hông sau
z0, z1, yn = -2.62, -5.5, 1.3
with k.chat("da"):
    k.hop("#8d8575", 0, yn - .12, (z0 + z1) / 2 - .05, 6.2, .24, 3.0, vat=.03)
    for x in (-2.75, 2.75):
        k.hop("#978d7b", x, 0, z1 + .3, .7, 2.4, .6, vat=.04)
        k.hop("#978d7b", x, 0, -3.3, .6, 2.4, .5, vat=.04)
for q, ry, L, cua in (((0, z1), math.pi, 6, [(-1.7, .95, 0, 2.95, "nguyet"), (1.7, .95, 0, 2.95, "nguyet")]), ((3, (z0 + z1) / 2), math.pi / 2, 2.88, [(-.1, .8, 0, 2.95, "nguyet")]), ((-3, (z0 + z1) / 2), -math.pi / 2, 2.88, [(.1, .8, 0, 2.95, "nguyet")])):
    def mat_cua(xs, yb, yt, z):
        """Mắt cửa tròn sơn đỏ, chấn song gỗ."""
        x, y, r_ = (xs[0] + xs[-1]) / 2, yt[0], (xs[-1] - xs[0]) / 2
        with k.chat("go-tron"):
            k.them([(e, h, z) for e, h in [*zip(xs, yt)] + [*zip(xs, yb)][::-1]], [list(range(2 * len(xs)))[::-1]], "#241a15")
            for e in (-.6, -.2, .2, .6):
                thanh(k, "#7a3126", x + e * r_, y, z + .06, .05, 2 * r_ * math.sqrt(1 - e * e), .05)
    with k.tai(q[0], 0, q[1], ry=ry):
        b = 5.12 if L > 5 else (lambda x: 5.95 - np.abs(np.asarray(x)) * .55)
        mat_vom(k, L, yn, b, cua, VC, "voi", .16, 10, vien=(.09, .05, "#7a3126", "go-tron"), nen=mat_cua, vet=lambda x, y, d: vet_gach(x, y - yn + .6, d - yn + .6), oc=1.2, xa="#3a231c", sang_xa=np.array([1.35, 1.45, 1.5]))
        with k.chat("go-tron"):
            for e in (1, -1):
                k.hop(GO, e * (L / 2 - .08), (yn + 5) / 2, .02, .18, 5.0 - yn, .12, vat=.02)
with k.tai(0, 0, z0 + .1):  # mặt miếu quay vào lòng cầu
    with k.chat("go-tron"):
        tam(k, "#6a3f2e", 0, 3.2, -.06, 5.7, 3.8)
        with k.chi("gan"):
            for i in range(6):
                x = -2.3 + i * .92
                for y, h in ((1.95, .9), (3.0, 1.0)):
                    k.hop(("#7a3126", "#6d2d23")[i in (2, 3)], x, y, -.02, .76, h, .06, vat=.015)
            for x in (-2.76, -.92, .92, 2.76):
                k.hop(GO2, x, 2.7, 0, .12, 2.9, .12, vat=.015)
            k.hop("#5b2119", 0, 3.95, .1, 1.5, .5, .06, rx=.12, vat=.015)
    with k.chi("gan"):
        chu(k, "來遠橋", 0, 3.95, .15, .3, "#c9a24a", rong=1.2, o="goc", chat="son")
for a, b in (((4.9, -6.05), (6.2, -4.1)), ((4.98, -2.85), (6.2, -4.1))):
    lop(k, -3.45, 3.45, a, b, "#755d4d", hang=7 if a[1] < -4 else 4, **MN)
bo_noc(-3.5, 3.5, 6.26, -4.1, .25)
nhe_xong(k, ao=1.6, xa=2450)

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
# lưng nhà
for x in (-4.6, 4.6):
    so_sau(k, x, 2.8, -5.5, 1.9, 1.5, "song", c="#7a1a12", chat="go", nguong="#a8a093")
cua_sau(k, 0, .6, -5.5, 1.9, 2.7, c="#7a1a12", chat="go", canh="#6a1f16", so_canh=2, bac="#a8a093")
nhe_xong(k, ao=1.6)
xuat("thanh-pho", 1.2)
