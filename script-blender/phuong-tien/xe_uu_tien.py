"""Xe ưu tiên: công an, cứu thương, cứu hoả. Kiểu dáng tự nghĩ, không theo xe hay phù hiệu có thật. Mũi xe nhìn về -y."""
import numpy as np
import o_to
import van_tai as vt
from khung_xe import *
from dang_xe import XeSang
from khoi_mem import *
from nen import Dan, bo_vl, bpy, dai, den_uu_tien, doi_ten, nhuom, tam_chu, tam_day, them_xoay

LOGO = ("huy-hieu", "ten-hang")


def ngoi_sao(r, n=5, trong=.42, xoay=np.pi / 2):
    a = xoay + np.arange(2 * n) * np.pi / n
    k = np.where(np.arange(2 * n) % 2, r * trong, r)
    return np.c_[k * np.cos(a), k * np.sin(a)]


def tron(r, n=32):
    a = np.arange(n) * 2 * np.pi / n
    return np.c_[r * np.cos(a), r * np.sin(a)]


def trai_tim(r, n=40):
    t = np.arange(n) * 2 * np.pi / n
    return np.c_[16 * np.sin(t) ** 3, 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t) + 2] * r / 16


def chu_thap(c, d=.32):
    """Dấu cộng cao c, nét dày d phần của c. Đặt trong hình trái tim, không dùng dấu chữ thập đỏ vì dấu đó được luật bảo hộ."""
    a, b = c / 2, c * d / 2
    return [(-b, -a), (b, -a), (b, -b), (a, -b), (a, b), (b, b), (b, a), (-b, a), (-b, b), (-a, b), (-a, -b), (-b, -b)]


def xe_cong_an(vl):
    """Sedan tuần tra: trắng, dải xanh lượn từ đầu xe lên hông sau, chỉ vàng, dàn đèn nóc."""
    g = bo_vl(o_to.dung(XeSang), *LOGO)
    doi_ten(g, son_nen="son-trang", son_chinh="son-trang", son_nhan="sat", bien_so="bien-xanh", ghe="ghe-xam")
    tren = lambda y: .70 + .05 * buoc(y, .4, 1.9)
    nhuom(g, dai(lambda y: .50 + .025 * np.sin(y * .8), tren, -2.25, 2.30), "son-xanh")
    nhuom(g, dai(lambda y: tren(y) + .014, lambda y: tren(y) + .032, -2.10, 2.30), "son-vang")
    d = Dan(g)
    for p in ("trai", "phai"):
        d.chu("chu-trang", "CẢNH SÁT", (-.10 if p == "trai" else -.10, .600), .115, p, 1.15)
        d.chu("chu-trang", "113", (1.98, .655), .10, p)
        d.da_giac("chu-vang", ngoi_sao(.075), (-1.02, .60), p)
    d.chu("chu-xanh", "CẢNH SÁT", (0, -1.72), .13, "tren", 1.0)
    d.chu("chu-xanh", "CẢNH SÁT 113", (0, 1.015), .062, "sau", .8)
    den_uu_tien(g, .28, 1.545, 1.12)
    for s in (-1, 1):  # ăng ten trên nắp cốp
        g.them("nhua", *ong([(s * .5, 1.98, 1.05), (s * .5, 2.02, 1.10), (s * .5, 2.16, 1.62)], [.014, .008, .003], 6))
    return o_to.lap(g, vl)


def xe_cuu_thuong(vl):
    """Van cứu thương: trắng, dải đỏ, kính mờ khoang bệnh nhân, cáng và tủ thuốc bên trong."""
    g = Gom()
    x = Van(g)
    v = x.v
    x.mat_truoc(), x.kinh_cua()
    v.tach("kinh-xanh", lambda x, y, z: W((x > .5) & (z > 1.1), da_giac(y, z, [(-.30, 1.36), (.56, 1.36), (.56, 1.90), (-.30, 1.90)], .05)), 200, .008)
    v.tach("kinh-xanh", lambda x, y, z: W((x > .5) & (z > 1.1), da_giac(y, z, [(1.62, 1.36), (2.30, 1.36), (2.28, 1.90), (1.62, 1.90)], .05)), 200, .008)
    v.tach("son-trang", lambda x, y, z: W(x > .5, da_giac(y, z, [(-.42, .44), (.70, .44), (.70, 2.02), (-.42, 2.02)], .05)), 1300)
    tay_nam(g, v, -.30, 1.12)
    nep_hong(g, v, "nhua", np.linspace(.74, 2.35, 9), 1.22, .002, .010)
    x.duoi_xe(), x.xong()
    # khoang sau: cáng, ghế nhân viên, tủ
    g.them("trang", *hop_bo(-.72, .75, .40, .30, 1.9, 1.35, .02))
    g.them("chrome", *hop_bo(.15, 1.05, .62, .56, 1.85, .05, .02)), g.them("vai-cam", *hop_bo(.15, 1.05, .67, .52, 1.80, .10, .04)), g.them("trang", *hop_bo(.15, .35, .76, .40, .30, .09, .04))
    ghe_lai(g, .15, -.10, .66)
    nhuom(g, dai(.86, 1.07, -2.62, 2.7), "son-do")
    nhuom(g, dai(.80, .835, -2.62, 2.7), "son-xanh")
    d = Dan(g)
    for p in ("trai", "phai"):
        d.chu("chu-trang", "CẤP CỨU 115", (.92, .965), .135, p, 1.5)
        d.da_giac("chu-do", trai_tim(.17), (1.10, 1.62), p)
        d.da_giac("chu-trang", chu_thap(.13), (1.10, 1.625), p, .006)
    d.chu("chu-trang", "CẤP CỨU", (0, -2.36), .11, "tren", .9)
    d.chu("chu-do", "CẤP CỨU 115", (0, 2.095), .085, "sau", .9)
    den_uu_tien(g, -.62, 2.30, 1.40, .28, .13)
    den_uu_tien(g, 2.25, 2.25, 1.0, .18, .10)
    f = lambda P: giao(hop(P, (0, .95, 2.30), (.42, .52, .10), .07), 2.2 - P[:, 2], .01)
    g.mem("trang", f, (-.5, .35, 2.15), (.5, 1.55, 2.45), .03, 400)
    return x.lap("xe-cuu-thuong", vl)


def xe_cuu_hoa(vl):
    """Xe chữa cháy: cabin kép, khoang cửa cuốn, thang nhôm, súng phun, cuộn vòi, đồng hồ bơm."""
    g = Gom()
    R, sau = .50, 2.35
    h = DauXe(g, -3.95, 2.62, 2.70, "son-do", R, truc=-2.62)
    h.mat("chrome", 5, doi=True)
    h.xong(5200)
    y0, y1 = -1.24, 3.95
    khung_gam(g, -2.2, y1 - .1, .86, (-2.62, sau))
    than = lambda P: tru(giao(hop(P, (0, (y0 + y1) / 2, 1.62), (1.19, (y1 - y0) / 2, .96), .05), .66 - P[:, 2], .02),
                         giao(np.hypot(P[:, 1] - sau, P[:, 2] - R) - R - .11, .55 - np.abs(P[:, 0]), .02), .015)
    v = Vo(g, than, (-.03, y0 - .1, .55), (1.3, y1 + .1, 2.7), .022)
    khoang = [(-1.10, .02), (.14, 1.28), (3.02, 3.86)]
    for a, b in khoang:
        v.tach(None, lambda x, y, z: W(x > .8, da_giac(y, z, [(a, .82), (b, .82), (b, 2.36), (a, 2.36)], .03)), 0)
    a, b = 1.40, 2.90
    v.tach(None, lambda x, y, z: W(x > .8, da_giac(y, z, [(a, 1.36), (b, 1.36), (b, 2.36), (a, 2.36)], .03)), 0)
    v.tach(None, lambda x, y, z: W(y > 3.5, da_giac(x, z, [(-.5, .84), (.80, .84), (.80, 2.30), (-.5, 2.30)], .03)), 0)
    P, T = v.P, v.T
    v.tam("nhua", *cat(P, T, np.hypot(P[:, 1] - sau, P[:, 2] - R) - R - .1115), 300, 0)
    v.tam("son-do", *cat(P, T, .1115 + R - np.hypot(P[:, 1] - sau, P[:, 2] - R)), 3600, .03)
    for y, z0, z1 in [((a + b) / 2, .82, 2.36) for a, b in khoang] + [((a + b) / 2, 1.36, 2.36)]:  # cửa cuốn nhôm
        w = next((q[1] - q[0] for q in khoang if abs((q[0] + q[1]) / 2 - y) < .01), b - a)
        Z = np.arange(z0 + .03, z1 - .02, .062)
        for z in Z:
            g.hai_ben("nhom", *hop_bo(1.150, y, z - .028, .03, w - .012, .058, .012))
        g.hai_ben("nhua", *ong([(1.18, y - .16, z0 + .10), (1.20, y - .12, z0 + .10), (1.20, y + .12, z0 + .10), (1.18, y + .16, z0 + .10)], .014, 7))
    # khoang bơm phía sau: đồng hồ, họng nước, cuộn vòi
    g.them("nhom", *hop_bo(0, 3.60, .84, 1.6, .06, 1.46, .01))
    for x in (-.55, -.28, 0, .28, .55):
        g.them("chrome", *tien([(.085, 3.62), (.085, 3.67), (.075, 3.675)], 20, "y", (x, 0, 2.05)))
        g.them("trang", *tien([(.075, 3.668), (0, 3.6685)], 20, "y", (x, 0, 2.05)))
        g.them("chu-do", *ong([(x, 3.672, 2.05), (x + .035, 3.672, 2.095)], .004, 4))
    for x in (-.5, -.17, .17, .5):
        g.them("dong", *tien([(.052, 3.62), (.052, 3.74), (.068, 3.745), (.068, 3.80), (.05, 3.81), (0, 3.81)], 18, "y", (x, 0, 1.12)))
        g.them("son-do", *ong([(x - .07, 3.70, 1.24), (x + .07, 3.70, 1.24)], .012, 6)), g.them("bac", *ong([(x, 3.70, 1.15), (x, 3.70, 1.24)], .010, 6))
    g.them("sat", *tien([(.30, -.40), (.30, -.37), (.10, -.36), (.10, .36), (.30, .37), (.30, .40)], 24, "x", (0, 3.62, 1.60)))
    t = np.linspace(0, 9 * 2 * np.pi, 9 * 16)
    g.them("vai-kem", *ong(np.c_[np.linspace(-.33, .33, len(t)), 3.62 + .17 * np.cos(t), 1.60 + .17 * np.sin(t)], .038, 6, len_=(1, 0, 0)))
    g.them("nhom", *hop_bo(0, 4.02, .62, 2.3, .34, .05, .012))  # bậc sau
    # nóc: thang nhôm hai đoạn, súng phun, thành nóc
    for s in (-1, 1):
        g.them("nhom", *hop_bo(s * 1.10, (y0 + y1) / 2, 2.57, .05, y1 - y0 - .1, .16, .012))
    for x0, z, a, b in ((-.72, 2.78, -1.9, 3.9), (-.66, 2.88, -1.3, 4.05)):
        w = .44 if z < 2.8 else .34
        for s in (0, 1):
            g.them("nhom", *hop_bo(x0 + s * w, (a + b) / 2, z, .045, b - a, .075, .01))
        for y in np.arange(a + .15, b, .30):
            g.them("bac", *ong([(x0, y, z + .04), (x0 + w, y, z + .04)], .016, 7))
    for y in (-.8, 3.2):
        g.them("sat", *hop_bo(-.50, y, 2.58, .7, .06, .20, .01))
    g.them("sat", *tien([(.20, 2.58), (.20, 2.66), (.10, 2.70), (.09, 2.92), (0, 2.92)], 20, "z", (.52, .35, 0)))
    g.mem("son-do", lambda P: cau(P, (.52, .35, 2.98), (.13, .15, .12)), (.3, .1, 2.8), (.75, .6, 3.2), .025, 260)
    g.them("chrome", *ong([(.52, .25, 3.0), (.52, -.15, 3.06), (.52, -.55, 3.12), (.52, -.72, 3.145), (.52, -.80, 3.157)], [.075, .062, .045, .045, .065], 16))
    for s in (-1, 1):
        g.them("nhua", *ong([(.52 + s * .10, .42, 2.98), (.52 + s * .16, .62, 2.95), (.52 + s * .16, .76, 2.95)], .014, 7))
    for x in (.18, .86):  # cuộn vòi dự phòng trên nóc
        g.them("vai-do", *tien([(.05, -.06), (.24, -.06), (.24, .06), (.05, .06), (.05, -.06)], 24, "z", (x, 1.75, 2.65)))
    # hông dưới, chắn bùn, bình dầu, đèn
    g.hai_ben("nhom", *hop_bo(1.05, .55, .56, .26, 1.6, .11, .015))
    chan_bun(g, sau, R, .92, .60)
    den_hong(g, 1.195, (-1.0, .08, 2.96, 3.9), 2.44)
    cum_den_sau(g, .98, 3.95, .70, .34, .12)
    for x in (-.5, .5):
        g.them("den-quay-do", *hop_bo(x * 2.1, 3.9, 2.60, .16, .14, .13, .04))
    vt.tam_phang(g, "bien-trang", (0, 4.195, .645), .47, .055, "sau")
    nhuom(g, dai(1.03, 1.15, -3.95, 3.99), "son-trang", ("son-do",))
    nhuom(g, dai(1.17, 1.20, -3.95, 3.99), "son-vang", ("son-do",))
    d = Dan(g)
    for p in ("trai", "phai"):
        d.chu("chu-trang", "CHỮA CHÁY 114", (1.35, 2.475), .115, p, 2.4)
        d.chu("chu-trang", "114", (-1.62, .82), .17, p)
    d.chu("chu-trang", "CHỮA CHÁY", (0, 1.445), .068, "truoc", 1.2)
    den_uu_tien(g, -3.05, 2.72, 1.75, .30, .14)
    return vt.lap("xe-cuu-hoa", g, [(.98, -2.62, R, 1.45, "thep"), (.94, sau, R, 2.4, "thep")], vl)


UU_TIEN = "xe-co/xe-dich-vu/"
MAU_XE = {
    UU_TIEN + "xe-cong-an": (xe_cong_an, {"game": True, "nhe": {"han": 6000, "truc": (.88, 1.3, -1.3, .36), "o_mau": "son-trang"}}),
    UU_TIEN + "xe-cuu-thuong": (xe_cuu_thuong, {"game": True, "nhe": {"han": 6000, "truc": (.92, 1.6, -1.55, .36), "o_mau": "son-trang"}}),
    UU_TIEN + "xe-cuu-hoa": (xe_cuu_hoa, {"game": True, "nhe": {"han": 6000, "truc": (1.0, 2.25, -2.1, .48), "o_mau": "son-do"}}),
}
