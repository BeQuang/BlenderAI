"""Bên trong quán, theo từng loại hàng, và đồ bày trước cửa. Phòng rộng 4,76 m, sâu 4,9 m, thềm cửa ở y = MT, đặt vừa vào mọi nhà trong nha*.py."""
import numpy as np
from do_quan import GO, GO_SANG, GO_TOI, KEM, MT, SAT, T1, Quan, mau
from khoi_mem import Gom, cau, chuan, ep, giam, hop, hop_bo, hop_lai, huong, luoi, que

SAU = .58  # tường sau


def phong(q, nen="gach-bong", mau_nen="#ffffff", tuong="vua-min", mau_tuong="#d9c39a", sau="vua-min", mau_sau="#d9c39a", tran="#e9dfca"):
    """Vỏ phòng: sàn, ba mặt tường, trần."""
    q.san(nen, -2.4, MT + .06, 2.4, .6, T1 + .002, mau_nen)
    q.san("vua-min", -2.4, MT + .1, 2.4, .6, 3.40, tran, -1)
    q.tuong(tuong, (-2.38, MT + .2), (-2.38, .6), T1, 3.4, c=mau_tuong, ban=.25)
    q.tuong(tuong, (2.38, .6), (2.38, MT + .2), T1, 3.4, c=mau_tuong, ban=.25)
    q.tuong(sau, (-2.4, SAU), (2.4, SAU), T1, 3.4, c=mau_sau, ban=.25)


def phong_gia(q, dy=0.0, dx=(0.0,)):
    """Hộp phòng trống, chỉ để khi nướng vỏ nhà thì có chỗ cho đèn trong quán hắt ra."""
    q.phu = Gom()
    for x in dx:
        for a in ((x, -1.85 + dy, .02, 4.7, 4.8, .10), (x, -1.85 + dy, 3.41, 4.7, 4.8, .03), (x, .62 + dy, .1, 4.7, .05, 3.3), (x - 2.39, -1.85 + dy, .1, .02, 4.8, 3.3), (x + 2.39, -1.85 + dy, .1, .02, 4.8, 3.3)):
            q.phu.them("phu", *hop_bo(*a, .002))
        for ex, ey in ((-1.3, -3.0), (1.3, -3.0), (0, -1.1)):
            q.den.append(((x + ex, ey + dy, 2.2), 22, .06))


def ca_phe():
    """Quầy gỗ, máy pha, tủ bánh, kệ hàng, băng ghế nệm, đèn đồng; ngoài hiên có bàn thấp và bảng đứng."""
    q = Quan()
    phong(q, sau="gach", mau_sau="#e6c9ae")
    z = T1
    for s in (-1, 1):  # lam gỗ ốp chân tường
        n = 26
        for i in range(n):
            q.ho("go", s * 2.36, MT + .42 + i * .172, z, .03, .15, 1.05, GO, "-z")
        q.hop("go", s * 2.35, -1.87, z + 1.05, .06, 4.5, .045, GO_TOI)
    for y in (-3.5, -2.4, -1.3, -.2):
        q.ho("go", 0, y, 3.20, 4.76, .11, .20, GO_TOI, "+z -x +x")
    # quầy
    q.hop("go", .95, -.98, z, 2.80, .62, 1.02, GO_TOI, .01)
    for i in range(27):
        q.hop("go", -.42 + i * .1035, -1.31, z + .10, .062, .03, .86, GO_SANG, .006)
    q.hop("go", .95, -1.30, z, 2.80, .02, .09, "#2f2018")
    q.hop("da-mai", .95, -.99, z + 1.02, 2.92, .74, .05, "#efe7d8", .012)
    # máy pha cà phê hai họng
    with q.tai(1.42, -.90, z + 1.07):
        q.hop("thep", 0, .04, .05, .78, .46, .10, r=.02)
        q.hop("son-bong", 0, .10, .15, .78, .34, .20, "nen", .025)
        q.hop("thep", 0, .02, .35, .80, .50, .08, r=.02)
        q.hop("thep", 0, -.07, .40, .74, .28, .012, r=.004)
        for x in (-.20, .20):
            q.tien("thep", [(.045, .25), (.045, .30), (.036, .34)], n=14, tam=(x, -.15, 0))
            q.ong("nhua", [(x, -.19, .262), (x, -.34, .250)], [.014, .017], "#1c1512", 7)
            q.ly(x, -.15, .152)
        for x in (-.35, .35):
            q.ong("thep", [(x, -.14, .34), (x, -.20, .31), (x, -.21, .19)], .007, n=6)
        for i in range(5):
            for j in range(2):
                q.ly(-.30 + i * .15, .10 - j * .13, .43)
        for x in (-.33, .33):
            for y in (-.12, .20):
                q.tien("nhua", [(.02, 0), (.025, .05)], "#1c1512", 8, (x, y, 0))
        q.tien("dong", [(.036, 0), (.036, .006), (0, .006)], n=16, tam=(0, -.075, .25), truc="z")
    with q.tai(.80, -.86, z + 1.07):  # máy xay
        q.hop("son-bong", 0, 0, 0, .17, .26, .34, "#26211d", .02)
        q.tien("kinh-ly", [(.05, .34), (.088, .47), (.09, .53)], n=14)
        q.tien("nhua", [(0, .345), (.05, .345), (.078, .44), (0, .455)], "#3a1f12", 14)
        q.tien("nhua", [(.094, .53), (.094, .55), (0, .56)], "#1c1512", 14)
    with q.tai(.10, -1.0, z + 1.07):  # tủ bánh
        q.hop("go", 0, 0, 0, .74, .46, .05, GO)
        q.hop("go", 0, 0, .40, .74, .46, .03, GO)
        for x in (-.355, .355):
            for y in (-.215, .215):
                q.hop("dong", x, y, .05, .016, .016, .35, r=.003)
        q.anh("kinh", 0, -.22, .225, .70, .35)
        q.ho("kinh-ly", 0, 0, .215, .69, .42, .008)
        for j, h in enumerate((.052, .225)):
            for i in range(5):
                x, y = -.27 + i * .135, -.05 + .02 * (i % 2)
                c = ("#c98a3e", "#8a4a24", "#e0b56a", "#b5642c", "#efe0c0")[(i + j * 2) % 5]
                q.tien("nhua", [(0, 0), (.044, 0), (.052, .018), (.040, .045), (0, .055)], c, 10, (x, y, h))
    with q.tai(-.18, -1.18, z + 1.07, 12):  # lọ ống hút và thực đơn nhỏ
        q.tien("nhua", [(0, 0), (.04, 0), (.045, .11), (.040, .11), (.036, .02), (0, .02)], "chinh", 12, gay=40)
    # kệ sau quầy
    for k, zk in enumerate((1.62, 2.02)):
        q.hop("go", 1.0, .43, z + zk - .30, 2.5, .27, .04, GO, .008)
        for x in (-.1, .55, 1.45, 2.1):
            q.hop("kim-loai", x, .46, z + zk - .40, .02, .20, .10, SAT, .003)
        x = -.12
        while x < 2.15:
            kieu = q.g.integers(0, 5)
            zz = z + zk - .26
            if kieu == 0:
                q.hop("giay", x + .06, .42, zz, .11, .07, .20, ("#e9d9b8", "nen", "chinh")[q.g.integers(3)], .01)
                q.hop("giay", x + .06, .383, zz + .06, .07, .003, .07, KEM, .001)
            elif kieu == 1:
                m = ("#4a2413", "#7a4322", "#d8b066", "#5d6b3e")[q.g.integers(4)]
                q.tien("nhua", [(0, .004), (.043, .004), (.043, .11), (0, .118)], m, 12, (x + .06, .42, zz))
                q.tien("kinh-ly", [(.048, 0), (.048, .14)], n=12, tam=(x + .06, .42, zz))
                q.tien("go", [(.046, .14), (.046, .165), (0, .165)], GO_SANG, 12, (x + .06, .42, zz))
            elif kieu == 2:
                for i in range(3):
                    q.ly(x + .06, .42, zz + i * .045)
            elif kieu == 3:
                q.tien("nhua", [(0, 0), (.03, 0), (.034, .15), (.013, .20), (.013, .26), (0, .26)], ("#6b3a1c", "#2f4a34", "#a8461f")[q.g.integers(3)], 10, (x + .05, .42, zz))
            else:
                q.chau(x + .07, .42, zz, .05, .09, KEM)
                q.tan(x + .07, .42, zz + .15, .08, .07, .08, 7, .13, 3)
            x += .155
    # bảng menu, tranh
    q.hop("go", 1.0, .545, z + 2.12, 2.12, .035, 1.06, GO_TOI, .01)
    q.anh("menu", 1.0, .525, z + 2.65, 2.0, .98)
    for i, y in enumerate((-3.3, -2.35, -1.4)):
        with q.tai(-2.35, y, z + 1.95, -90 + 180):
            q.hop("go", 0, -.01, -.36, .55, .03, .72, GO_TOI, .006)
            q.anh("tranh", 0, -.027, 0, .49, .66, (i / 3 + .002, 0, (i + 1) / 3 - .002, 1))
    # băng ghế dài bên trái có nệm và gối
    q.hop("go", -2.10, -2.0, z, .46, 3.3, .36, GO, .01)
    for i in range(4):
        q.hop("vai", -2.09, -3.24 + i * .82, z + .36, .46, .79, .09, "#7d8f84", .03)
        q.hop("vai", -2.27, -3.24 + i * .82, z + .48, .12, .74, .34, "#7d8f84", .04)
    for i, y in enumerate((-3.35, -2.0, -.75)):
        with q.tai(-2.14, y, z + .47, 90, -14, 0):
            q.hop("vai", 0, 0, 0, .36, .12, .34, ("chinh", "nen", "#c8623a")[i], .05)
    for y in (-3.05, -1.62):
        q.ban(-1.42, y)
        q.ghe(-.88, y + .05, -82)
    q.ban(1.45, -3.10)
    q.ghe(.93, -3.05, 95), q.ghe(1.98, -3.12, -88)
    # đèn thả
    for x, y, zz in ((-1.42, -3.05, 2.18), (-1.42, -1.62, 2.18), (1.45, -3.10, 2.18), (.25, -1.05, 2.25), (.95, -1.05, 2.25), (1.65, -1.05, 2.25)):
        q.den_tha(x, y, zz, 3.4)
    # cây trong góc
    q.chau(2.05, -2.05, z, .19, .38, "#e9dfca")
    q.ong("vo-cay", [(2.05, -2.05, z + .3), (2.02, -2.03, z + .9), (2.07, -2.08, z + 1.4)], [.02, .016, .01], n=6)
    q.tan(2.02, -2.08, z + 1.45, .30, .34, .42, 34, .36, 0)
    # ngoài hiên: bàn thấp, ghế đẩu, bảng đứng
    z = .12
    for x in (-1.32, 1.42):
        with q.tai(x, -5.12, z, 5 if x < 0 else -8):
            q.hop("go", 0, 0, .42, .52, .52, .035, GO, .01)
            for a in (-1, 1):
                for b in (-1, 1):
                    q.hop("go", a * .21, b * .21, 0, .04, .04, .42, GO_TOI, .004)
                q.hop("go", a * .21, 0, .33, .025, .40, .06, GO_TOI, .003)
            q.phin(-.08, .05, .455), q.ly(.10, -.06, .455, "#e9b44c", 16)
        q.ghe_dau(x - .50, -5.10, 12), q.ghe_dau(x + .50, -5.18, -7)
    # bảng đứng
    with q.tai(.76, -5.35, z, -14):
        for s in (-1, 1):
            with q.tai(0, 0, 0, 0 if s < 0 else 180):
                with q.tai(0, -.20, 0, 0, -13):
                    q.hop("go", 0, 0, 0, .52, .028, .86, GO, .008)
                    q.anh("bang-dung", 0, -.0155, .45, .44, .60)
        q.hop("kim-loai", 0, 0, .30, .44, .22, .008, SAT, .002)
    return q


# ----- đồ dùng chung cho các loại quán -----
def bang_den(q, ten, x, z, w=2.0, h=.98, y=.545):
    """Bảng thực đơn dạng hộp đèn treo tường sau."""
    q.hop("kim-loai", x, y, z - h / 2 - .03, w + .06, .06, h + .06, SAT, .01)
    q.anh(ten, x, y - .034, z, w, h)


def quay(q, x, y, w, mat="son-bong", mau_mat="chinh", doc=True):
    """Quầy thu ngân: mặt đá, thân ốp nan bo, dải đèn hắt dưới mặt quầy."""
    z = T1
    q.hop("go", x, y, z, w, .60, 1.0, GO_TOI, .01)
    n = int(w / .105)
    for i in range(n if doc else 0):
        q.hop(mat, x - w / 2 + (i + .5) * w / n, y - .315, z + .10, w / n - .012, .035, .82, mau_mat, .014)
    if not doc:
        q.hop(mat, x, y - .31, z + .08, w - .02, .03, .86, mau_mat, .012)
    q.hop("den", x, y - .305, z + .945, w - .1, .012, .018, "#ffcf8a", .002)
    q.hop("da-mai", x, y - .01, z + 1.0, w + .10, .72, .05, "#f3ede2", .014)
    with q.tai(x + w * .28, y - .05, z + 1.05, 6):  # máy tính tiền
        q.hop("nhua", 0, 0, 0, .20, .20, .03, "#2a2a2c", .008), q.hop("nhua", 0, .03, .03, .04, .04, .12, "#2a2a2c", .008)
        with q.tai(0, 0, .14, 0, -18):
            q.hop("nhua", 0, 0, 0, .32, .025, .22, "#2a2a2c", .01), q.hop("den", 0, .0135, .015, .29, .003, .19, "#dfe9ee", .001)


def tu_lanh(q, x, y, rz=0, w=1.0, h=2.05, mau_="nen"):
    """Tủ mát cửa kính đầy chai lọ."""
    with q.tai(x, y, T1, rz):
        for sx in (-1, 1):
            q.hop("son-bong", sx * (w / 2 - .02), 0, 0, .04, .62, h, "#e9e9e6", .008)
        q.hop("son-bong", 0, .29, 0, w, .04, h, "#dcdcd8", .006), q.hop("son-bong", 0, 0, 0, w - .06, .60, .16, "#3b3d40", .008)
        q.hop("son-bong", 0, 0, h - .22, w - .04, .62, .22, mau_, .01), q.hop("den", 0, -.20, h - .245, w - .12, .03, .02, "#ffffff", .004)
        q.den.append((((q.R @ np.array([0, -.10, h - .30])) + q.t).tolist(), 5, .05))
        for j in range(4):
            zz = .20 + j * .41
            q.hop("thep", 0, .02, zz, w - .08, .50, .012, r=.003)
            x0 = -w / 2 + .09
            while x0 < w / 2 - .06:
                m = ("#c8362b", "#2f8f4a", "#e9a227", "#7a3b1d", "#d9e6ea", "#6a3d8f")[int(q.g.integers(6))]
                for k in range(2):
                    chai(q, x0, -.13 + k * .20, zz + .012, m, int(j % 2))
                x0 += .092
        for sx in (-1, 1):
            q.anh("kinh", sx * w / 4, -.318, h / 2 - .02, w / 2 - .05, h - .46)
            for a in (-1, 1):
                q.hop("kim-loai", sx * w / 4 + a * (w / 4 - .018), -.318, .17, .030, .03, h - .41, "#8d9092", .004)
            q.ong("thep", [(sx * .035, -.335, .85), (sx * .035, -.375, .88), (sx * .035, -.375, 1.27), (sx * .035, -.335, 1.30)], .009, n=6)


def chai(q, x, y, z, c, kieu=0):
    if kieu:
        q.tien("do-an", [(.030, 0), (.032, .005), (.032, .115), (.028, .125), (0, .126)], c, 9, (x, y, z))
    else:
        q.tien("do-an", [(.028, 0), (.031, .01), (.031, .15), (.013, .215), (.013, .25), (0, .252)], c, 9, (x, y, z))
        q.tien("do-an", [(.032, .05), (.032, .11)], KEM, 9, (x, y, z))


def goi(q, x, y, z, w, d, h, i, vl="giay"):
    """Gói hàng có nhãn in (một trong tám nhãn của ảnh bao-bi)."""
    c = ("#d8402f", "#2f6b4f", "#f0e2bd", "#8c2f3a", "#2e4d86", "#9dbb3c", "#f09a2e", "#3a2a24")[i % 8]
    q.ho(vl, x, y, z, w, d, h, c, "-z +y")
    u, v = i % 4 / 4, 1 - (i // 4 % 2 + 1) / 2
    q.anh("bao-bi", x, y - d / 2 - .0015, z + h * .52, w * .92, min(h * .92, w * 1.25), (u + .004, v + .008, u + .246, v + .492))


def ke_hang(q, x, y, rz=0, w=1.6, tang=4, cao=1.45, hai_mat=True, vl="kim-loai", mau_="#e8e4da"):
    """Kệ siêu thị xếp đầy gói, chai, hộp."""
    with q.tai(x, y, T1, rz):
        q.hop(vl, 0, 0, 0, w, .06, cao, mau_, .006), q.hop(vl, 0, 0, 0, w, .74 if hai_mat else .42, .10, "#5a5650", .008)
        for m in (1, -1) if hai_mat else (1,):
            with q.tai(rz=0 if m > 0 else 180):
                for j in range(tang):
                    zz, s = .10 + j * (cao - .10) / tang, .33 - .025 * j
                    q.hop(vl, 0, -s / 2 - .02, zz, w - .02, s, .022, mau_, .004)
                    q.hop("son-bong", 0, -s - .025, zz - .008, w - .02, .012, .042, "chinh", .003)
                    h0, x0, kieu = (cao - .10) / tang - .05, -w / 2 + .05, 0
                    while x0 < w / 2 - .10:
                        kieu = int(q.g.integers(8))
                        rong = (.11, .085, .13, .10)[kieu % 4]
                        for _ in range(int(q.g.integers(2, 4))):
                            if x0 + rong > w / 2 - .03:
                                break
                            if kieu == 1 or kieu == 6:
                                chai(q, x0 + rong / 2, -s * .72, zz + .024, ("#b5642c", "#c8362b", "#3c6b3a")[kieu % 3], 0 if h0 > .27 else 1)
                            else:
                                goi(q, x0 + rong / 2, -s * .60, zz + .022, rong * .92, s * .70, min(h0, (.20, .16, .24, .19)[kieu % 4]), kieu)
                            x0 += rong
                        x0 += .012


def qua(q, x, y, z, w, d, c, r=.045, tang=2, vl="do-an"):
    """Đống trái cây tròn trong khay."""
    for t in range(tang):
        nx, ny = max(1, int((w - t * r) / (2.05 * r))), max(1, int((d - t * r) / (2.05 * r)))
        for i in range(nx):
            for j in range(ny):
                k = r * q.g.uniform(.88, 1.06)
                q.tien(vl, [(0, -.94), (.62, -.72), (.97, -.1), (.86, .5), (.4, .87), (.06, .80), (0, .78)], mau(c) * q.g.uniform(.82, 1.08), 8,
                       (x + (i - (nx - 1) / 2) * 2.05 * r + q.g.uniform(-.004, .004), y + (j - (ny - 1) / 2) * 2.05 * r, z + r + t * r * 1.5), co=k)


def sot(q, x, y, z, w, d, h=.16, vl="may", c="#c79a5b"):
    """Sọt, khay chữ nhật để đựng hàng."""
    for s in (-1, 1):
        q.hop(vl, x + s * (w / 2 - .01), y, z, .02, d, h, c, .004), q.hop(vl, x, y + s * (d / 2 - .01), z, w, .02, h, c, .004)
    q.ho(vl, x, y, z + .005, w - .02, d - .02, .012, c, "-z")


TRAI_CAY = (("#e2622a", .045), ("#c42d2d", .042), ("#8fbf3a", .046), ("#f2c230", .044), ("#7b2f55", .034), ("#5e9a34", .060), ("#e8953a", .052), ("#d94f6a", .030))


def sap_trai_cay(q, x, y, rz=0, w=1.5, bac=2, z=.12):
    """Sạp nghiêng bày trái cây trước cửa."""
    with q.tai(x, y, z, rz):
        n = max(2, round(w / .42))
        for j in range(bac):
            zz, yy = .30 + j * .24, -.18 + j * .36
            for i in range(n):
                xx = -w / 2 + (i + .5) * w / n
                c, r = TRAI_CAY[(i + j * n) % 8]
                sot(q, xx, yy, zz, w / n - .02, .35, .12, "go", GO_SANG)
                qua(q, xx, yy, zz + .03, w / n - .08, .29, c, r)
                with q.tai(xx, yy - .185, zz + .10, 0, -12):
                    q.hop("giay", 0, 0, 0, .12, .004, .08, KEM, .001)
        for s in (-1, 1):
            for yy, h in ((-.34, .30), (-.18 + (bac - 1) * .36 + .17, .30 + (bac - 1) * .24)):
                q.hop("go", s * (w / 2 - .04), yy, 0, .05, .05, h, GO_TOI, .005)


def den_dia(q, x, y, z, tran=3.4, c="#f4efe2", r=.20, w=16):
    """Đèn thả chao tròn phẳng."""
    q.ong("nhua", [(x, y, tran), (x, y, z + .10)], .004, "#181512", 5)
    q.tien("trang-men", [(r, 0), (r * .98, .02), (r * .55, .075), (.05, .10), (.02, .12), (0, .12)], c, 22, (x, y, z))
    q.tien("den", [(0, .012), (r * .5, .012), (r * .55, .030)], "#ffe2b0", 16, (x, y, z))
    q.den.append(((x, y, z - .04), w, .06))


def ghe_dua(q, x, y, z=T1, c="chinh", h=.45):
    """Ghế đẩu nhựa quen thuộc của quán ăn."""
    with q.tai(x, y, z, q.g.uniform(-14, 14)):
        q.tien("nhua", [(.150, h - .035), (.155, h - .01), (.145, h), (.05, h - .004), (.045, h - .012), (0, h - .012)], c, 14)
        for a in np.radians([45, 135, 225, 315]):
            cs, s = np.cos(a), np.sin(a)
            q.ong("nhua", [(cs * .13, s * .13, h - .03), (cs * .185, s * .185, 0)], [.026, .018], c, 5, det=(1, .45), len_=(cs, s, 0))
        b = np.arange(16) * np.pi / 8
        q.ong("nhua", np.c_[.158 * np.cos(b), .158 * np.sin(b), np.full(16, h * .45)], .010, c, 4, kin=True, det=(.6, 1.4))


def bat(q, x, y, z, c="#f3ead8", trong="#b5651f", r=.085, rau=True):
    """Tô nước dùng có bánh, thịt, rau."""
    q.tien("trang-men", [(.035, 0), (.036, .008), (r * .72, .028), (r, .070), (r * .97, .070), (r * .80, .046)], c, 16, (x, y, z), gay=60)
    q.tien("do-an", [(r * .86, .054), (0, .056)], trong, 14, (x, y, z))
    for i in range(5):
        a = q.g.uniform(0, 6.28)
        q.tien("do-an", [(.022, 0), (.020, .008), (0, .009)], ("#8a4a32", "#efe3c8", "#a85a3c")[i % 3], 7, (x + .035 * np.cos(a), y + .035 * np.sin(a), z + .054))
    for i in range(7 if rau else 0):
        a, k = q.g.uniform(0, 6.28), q.g.uniform(0, .05)
        q.tien("do-an", [(.009, 0), (0, .006)], ("#4f8a34", "#79ad4a")[i % 2], 5, (x + k * np.cos(a), y + k * np.sin(a), z + .060))


def ly_nuoc(q, x, y, z, c="#c98a5a", kem="#f6ead6", h=.135, chau_=True, ong_="nen"):
    """Ly trà sữa: nước chuyển màu, trân châu, nắp vòm và ống hút."""
    q.tien("kinh-ly", [(.029, 0), (.041, h), (.043, h + .003)], n=12, tam=(x, y, z))
    q.tien("do-an", [(.027, .004), (.032, h * .45), (.036, h * .78)], c, 12, (x, y, z)), q.tien("do-an", [(.036, h * .78), (.0385, h * .93), (0, h * .94)], kem, 12, (x, y, z))
    q.tien("kinh-ly", [(.043, h), (.036, h + .028), (.014, h + .040)], n=12, tam=(x, y, z))
    q.ong("nhua", [(x + .004, y, z + h * .8), (x + .014, y, z + h + .10)], .006, ong_, 6)
    for i in range(7 if chau_ else 0):
        a = i * .9
        q.tien("do-an", [(0, -.007), (.007, 0), (0, .007)], "#1f100b", 5, (x + .0285 * np.cos(a), y + .0285 * np.sin(a), z + .013 + .011 * (i % 2)))


# ----- trà sữa, trà trái cây -----
def tra_sua():
    """Tường màu hãng, quầy pha chế bo tròn, kệ lọ trà, bàn tròn ghế đôn màu tươi, vách lá có đèn."""
    q, z = Quan(), T1
    phong(q, "vua-min", "#e4d5c4", mau_tuong="#f3e8dc", mau_sau="nen", tran="#fbf5ea")
    for s in (-1, 1):
        q.hop("vua-min", s * 2.355, -1.85, z, .05, 4.9, .95, "nen", .01), q.hop("go", s * 2.345, -1.85, z + .95, .075, 4.9, .04, GO_SANG, .008)
    quay(q, .95, -1.0, 2.7, "trang-men", "chinh")
    with q.tai(.10, -1.0, z + 1.05):  # khay topping có nắp kính
        q.hop("thep", 0, .02, 0, .86, .38, .10, r=.012)
        for i in range(6):
            x, y = -.30 + (i % 3) * .30, -.07 + (i // 3) * .17
            q.hop("do-an", x, y, .088, .25, .14, .016, ("#2a140d", "#7a1f2b", "#f0c23a", "#5f9a3a", "#f4e9d6", "#d9662c")[i], .004)
            q.ong("thep", [(x + .05, y, .10), (x + .11, y - .02, .20)], .006, n=5)
    for i, (c, k) in enumerate((("#c98a5a", "#f6ead6"), ("#e0632f", "#f7c24a"), ("#7fb04a", "#e9f2cf"), ("#d9627f", "#ffe3e6"), ("#b98ad0", "#f0e2f6"))):
        ly_nuoc(q, .72 + i * .115, -1.18 + .03 * (i % 2), z + 1.05, c, k, chau_=i % 2 == 0, ong_=("nen", "chinh", "nhan")[i % 3])
    with q.tai(1.98, -.92, z + 1.05):  # bình ủ trà, máy dập nắp
        for i, x in enumerate((-.16, .10)):
            q.tien("thep", [(.105, 0), (.108, .02), (.108, .34), (.112, .345), (.112, .37), (.08, .40), (.02, .41), (.02, .44), (0, .445)], n=20, tam=(x, .06, 0))
            q.ong("nhua", [(x, -.045, .07), (x, -.085, .07), (x, -.085, .045)], .010, "#1c1c1e", 6)
            q.hop("giay", x, -.050, .16, .09, .004, .10, KEM, .001)
    # kệ lọ
    for k, zk in enumerate((1.28, 1.66)):
        q.hop("go", 1.0, .43, z + zk, 2.7, .26, .035, GO_SANG, .008)
        x = -.24
        while x < 2.2:
            kieu = int(q.g.integers(4))
            if kieu < 2:
                m = ("#7a4a22", "#c98f45", "#5d7a3a", "#b5402f", "#e0c08a")[int(q.g.integers(5))]
                q.tien("do-an", [(0, .004), (.045, .004), (.045, .15), (0, .16)], m, 12, (x + .06, .42, z + zk + .035)), q.tien("kinh-ly", [(.050, 0), (.050, .18)], n=12, tam=(x + .06, .42, z + zk + .035)), q.tien("go", [(.052, .18), (.052, .21), (0, .21)], GO, 12, (x + .06, .42, z + zk + .035))
            elif kieu == 2:
                for i in range(4):
                    q.tien("nhua", [(.030, 0), (.044, .11), (.046, .112), (.040, .11), (.028, .01), (0, .01)], ("nen", "chinh")[int(q.g.integers(2))] if i == 3 else KEM, 12, (x + .06, .42, z + zk + .035 + i * .03), gay=60)
            else:
                goi(q, x + .06, .42, z + zk + .035, .11, .08, .19, int(q.g.integers(8)))
            x += .15
    bang_den(q, "menu-tra", 1.0, z + 2.55, 2.1, 1.02)
    # vách lá bên trái có vòng đèn
    q.hop("go", -2.30, -1.75, z + 1.05, .06, 2.5, 1.95, "#4c6b45", .01)
    for i in range(16):
        q.tan(-2.22, -2.85 + (i % 6) * .44, z + 1.25 + (i // 6) * .62, .10, .32, .36, 15, .34, (0, 3, 2)[i % 3])
    for i in range(12):
        q.tan(-2.14, -2.9 + q.g.random() * 2.3, z + 1.1 + q.g.random() * 1.8, .05, .10, .10, 3, .20, 1, ("#ffd2e2", "#fff2c8")[i % 2])
    a = np.arange(28) * np.pi / 14
    q.ong("den", np.c_[np.full(28, -2.06), -1.75 + .46 * np.cos(a), z + 1.98 + .46 * np.sin(a)], .018, "#fff0d8", 6, kin=True, len_=(1, 0, 0))
    q.den.append(((-1.90, -1.75, z + 1.98), 20, .25))
    # bàn ghế
    for x, y in ((-1.45, -3.05), (-1.45, -1.55), (1.35, -3.05)):
        q.tien("trang-men", [(0, .70), (.30, .70), (.32, .71), (.32, .73), (.30, .74), (0, .74)], KEM, 28, (x, y, z)), q.tien("son-bong", [(.20, 0), (.20, .012), (.035, .035), (.030, .70)], "chinh", 16, (x, y, z))
        for i in range(2 + (x < 0)):
            b = 1.0 + i * 2.15
            q.tien("vai", [(.16, 0), (.175, .03), (.175, .36), (.19, .38), (.185, .44), (.12, .455), (0, .455)], ("nen", "nhan", "chinh")[i], 20, (x + .56 * np.cos(b), y + .52 * np.sin(b), z))
        ly_nuoc(q, x - .08, y + .04, z + .74, "#c98a5a"), ly_nuoc(q, x + .10, y - .06, z + .74, "#e0632f", "#f7c24a", chau_=False)
    for x, y in ((-1.45, -3.05), (-1.45, -1.55), (1.35, -3.05), (.25, -1.1), (.95, -1.1), (1.65, -1.1)):
        den_dia(q, x, y, z + 2.15, c="nhan" if y < -1.2 else "#fbf3e4", w=15)
    # ngoài hiên: bàn cao, ghế, chậu cây, bảng
    with q.tai(z=.12 - T1):
        for x in (-1.35, 1.38):
            q.tien("trang-men", [(0, .66), (.24, .66), (.25, .675), (.24, .69), (0, .69)], KEM, 24, (x, -5.10, T1)), q.tien("kim-loai", [(.17, 0), (.17, .012), (.03, .03), (.024, .66)], SAT, 12, (x, -5.10, T1))
            for s, c in ((-1, "nen"), (1, "chinh")):
                q.tien("son-bong", [(.14, 0), (.15, .02), (.105, .20), (.145, .40), (.150, .425), (.13, .44), (0, .435)], c, 18, (x + s * .44, -5.12, T1))
            ly_nuoc(q, x + .06, -5.08, T1 + .69, "#7fb04a", "#e9f2cf", chau_=False)
    return q


# ----- đồ ăn nhanh -----
def an_nhanh():
    """Băng ghế nệm lưng cao, quầy gọi món có tủ giữ nóng, sàn ca-rô, hộp đèn thực đơn."""
    q, z = Quan(), T1
    phong(q, "da-mai", "#efe9dc", mau_tuong="#f4e6cf", mau_sau="chinh", tran="#efe6d6")
    for i in range(16):  # sàn ca-rô
        for j in range(16):
            q.san("da-mai", -2.4 + i * .30, MT + .08 + j * .30, -2.1 + i * .30, MT + .38 + j * .30, z + .004, "nen" if (i + j) % 2 else "#e9dfcc")
    for s in (-1, 1):
        q.hop("vua-min", s * 2.355, -1.85, z, .05, 4.9, 1.10, "nen", .01), q.hop("thep", s * 2.35, -1.85, z + 1.10, .07, 4.9, .03, r=.006)
    quay(q, .85, -1.05, 2.9, "son-bong", "nen", False)
    for i in range(3):  # vạch trang trí mặt quầy
        q.hop("son-bong", .85, -1.382, z + .28 + i * .13, 2.86, .012, .05, ("nhan", "chinh", "nhan")[i], .004)
    with q.tai(.05, -.98, z + 1.05):  # tủ giữ nóng
        q.hop("thep", 0, .05, 0, 1.0, .46, .05, r=.008), q.hop("thep", 0, .10, .46, 1.0, .40, .09, r=.012)
        for x in (-.48, .48):
            for y in (-.13, .24):
                q.hop("thep", x, y, .05, .02, .02, .42, r=.003)
        q.anh("kinh", 0, -.175, .27, .96, .38), q.ho("kinh-ly", 0, .05, .25, .95, .38, .008)
        q.hop("den", 0, .04, .448, .80, .05, .012, "#ffb45a", .003), q.den.append((((q.R @ np.array([0, -.02, .40])) + q.t).tolist(), 7, .05))
        for j, zz in enumerate((.05, .258)):
            for i in range(9):
                x, y = -.40 + i * .10, -.02 + .12 * (i % 2)
                if j:
                    keo_banh(q, x, y, zz) if i % 2 == 0 else khoai(q, x, y, zz)
                else:
                    dui_ga(q, x, y, zz + .02, q.g.uniform(0, 360))
                    dui_ga(q, x + .03, y + .07, zz + .045, q.g.uniform(0, 360))
    with q.tai(1.02, -1.16, z + 1.05, -4):
        khay(q)
    bang_den(q, "menu-do-an", .95, z + 2.50, 2.5, 1.02)
    for i in range(3):  # máy nước ngọt
        q.hop("son-bong", 1.62 + i * .19, .30, z + 1.0, .17, .30, .50, ("nen", "nhan", "chinh")[i], .02), q.ong("thep", [(1.62 + i * .19, .14, z + 1.32), (1.62 + i * .19, .10, z + 1.28)], .012, n=6)
    q.hop("thep", .95, .33, z, 2.9, .44, 1.0, r=.01)
    for i in range(6):
        q.tien("nhua", [(.030, 0), (.044, .12), (.046, .125)], ("nen", "chinh")[i % 2], 12, (.10 + .11 * i, .30, z + 1.0))
    # băng ghế nệm đối lưng
    for i, y in enumerate((-3.62, -2.52, -1.42)):
        with q.tai(-1.75, y, z):
            ban_vuong(q, 0, 0, 1.05, .56)
            khay(q, -.20, 0, .74, i % 2 == 1)
        for s in (-1, 1):
            with q.tai(-1.75, y + s * .43, z, 0 if s > 0 else 180):
                q.hop("go", 0, .02, 0, 1.12, .24, .20, GO_TOI, .008), q.hop("vai", 0, 0, .20, 1.12, .30, .22, "nen", .05), q.hop("vai", 0, .115, .40, 1.12, .10, .62, "nen", .045)
                for k in range(4):
                    q.hop("vai", -.42 + k * .28, .062, .46, .24, .03, .46, "chinh", .014)
    with q.tai(1.45, -3.05, z):
        ban_vuong(q, 0, 0, .70, .70)
        khay(q, 0, 0, .74)
        for a in (0, 180):
            with q.tai(rz=a):
                ghe_kim(q, 0, -.62)
    for x, y in ((-1.75, -3.62), (-1.75, -2.52), (-1.75, -1.42), (1.45, -3.05), (.2, -1.35), (1.0, -1.35), (1.8, -1.35)):
        q.den_tha(x, y, z + 2.10, 3.4, .19)
    with q.tai(z=.12 - T1):  # ngoài hiên
        for x in (-1.40, 1.42):
            with q.tai(x, -5.10, T1, 90):
                ban_vuong(q, 0, 0, .56, .56)
                for a in (0, 180):
                    with q.tai(rz=a):
                        ghe_kim(q, 0, -.50)
        with q.tai(-1.40, -5.10, T1):
            khay(q, 0, 0, .74)
    return q


def ban_vuong(q, x, y, w, d, h=.74, c=GO_SANG):
    q.hop("go", x, y, h - .035, w, d, .035, c, .012), q.hop("kim-loai", x, y, 0, .40, .40, .015, SAT, .005), q.ong("kim-loai", [(x, y, .01), (x, y, h - .04)], .030, SAT, 10)


def ghe_kim(q, x, y, c="chinh"):
    """Ghế sắt sơn màu, lưng cong. Người ngồi nhìn về +y."""
    with q.tai(x, y):
        q.hop("son-bong", 0, 0, .44, .36, .35, .02, c, .009)
        for sx in (-1, 1):
            q.ong("son-bong", [(sx * .15, .15, .44), (sx * .185, .19, 0)], .010, c, 6), q.ong("son-bong", [(sx * .185, -.20, 0), (sx * .155, -.16, .44), (sx * .150, -.20, .84)], .011, c, 6)
        u = np.linspace(-.150, .150, 7)
        for zz in (.62, .72, .83):
            q.ong("son-bong", np.c_[u, -.185 - (zz - .62) * .08 - .025 * np.cos(u * 10), np.full(7, zz)], .013, c, 6, det=(.5, 1.6))


def dui_ga(q, x, y, z, rz=0):
    with q.tai(x, y, z, rz):
        q.tien("do-an", [(0, -.045), (.026, -.032), (.035, -.005), (.026, .028), (.011, .055), (.009, .060)], "#c9762a", 9, truc="x"), q.tien("do-an", [(.008, .055), (.008, .088), (.013, .096), (0, .102)], "#f3e6cd", 7, truc="x")


def keo_banh(q, x, y, z, r=.047):
    for (a, b, c, k) in ((0, .016, "#c98a3e", 1), (.016, .024, "#5a2a17", 1.06), (.024, .028, "#f2b632", 1.10), (.028, .034, "#6fa83c", 1.10)):
        q.tien("do-an", [(r * k * .94, a), (r * k, (a + b) / 2), (r * k * .94, b), (0, b)], c, 12, (x, y, z))
    q.tien("do-an", [(r, .034), (r * 1.02, .044), (r * .75, .062), (0, .070)], "#d2934a", 12, (x, y, z))


def khoai(q, x, y, z):
    q.hop("giay", x, y, z, .065, .032, .070, "nen", .006)
    for i in range(9):
        q.hop("do-an", x - .026 + .0066 * i, y + .006 * (i % 3 - 1), z + .05, .008, .008, .055 + .018 * q.g.random(), "#ecb94a", .001)


def khay(q, x=0, y=0, z=0, ga=False):
    """Khay đồ ăn: bánh kẹp hoặc gà, khoai, ly nước."""
    with q.tai(x, y, z):
        q.hop("nhua", 0, 0, 0, .40, .28, .014, "chinh", .006), q.hop("giay", 0, 0, .012, .36, .24, .004, KEM, .001)
        for i in range(4) if ga else ():
            dui_ga(q, -.08 + .05 * i, -.02 + .05 * (i % 2), .045, i * 70)
        if not ga:
            keo_banh(q, -.08, -.03, .016, .055)
        khoai(q, .05, -.06, .016)
        q.tien("giay", [(.030, .016), (.040, .125), (.042, .13), (.040, .138), (0, .138)], "nen", 12, (.12, .06, 0)), q.ong("nhua", [(.12, .06, .13), (.135, .06, .20)], .004, "nhan", 5)


# ----- phở, bún, cơm -----
def pho_bun():
    """Quầy bếp có nồi nước dùng bốc khói ngay cửa, bàn gỗ dài, ghế nhựa, ống đũa, đèn nón lá."""
    q, z = Quan(), T1
    phong(q, "gach-bong", "#e6d8c6", mau_tuong="#eadbb8", mau_sau="#eadbb8", tran="#e6d8bb")
    for s in (-1, 1):
        q.hop("trang-men", s * 2.36, -1.85, z, .04, 4.9, 1.15, "cua", .008)
        for i in range(1, 9):
            q.hop("vua-min", s * 2.338, -1.85, z + i * .128, .004, 4.9, .006, KEM, .001)
        for i in range(24):
            q.hop("vua-min", s * 2.338, MT + .35 + i * .2, z, .004, .006, 1.15, KEM, .001)
    for y in (-3.4, -2.2, -1.0):
        q.ho("go", 0, y, 3.22, 4.76, .10, .18, GO_TOI, "+z -x +x")
    # quầy bếp
    q.hop("trang-men", 1.25, -2.95, z, 1.55, .72, .82, "nen", .012), q.hop("thep", 1.25, -2.95, z + .82, 1.62, .78, .04, r=.008)
    with q.tai(1.25, -2.95, z + .86):
        for x, r, h in ((-.48, .23, .42), (.06, .20, .36)):
            noi(q, x, .06, 0, r, h)
        q.hop("go", .56, -.12, 0, .40, .30, .035, GO_SANG, .008)
        for i in range(5):
            q.tien("do-an", [(0, 0), (.05, .004), (.045, .020), (0, .024)], "#9c4a36", 10, (.44 + .055 * i, -.14 + .03 * (i % 2), .035))
        sot(q, .56, .20, 0, .40, .26, .08), q.tan(.56, .20, .12, .16, .10, .06, 14, .15, 3, "#d5f0b0")
    # tủ kính bày đồ trên quầy, treo thịt
    q.hop("thep", 1.25, -3.28, z + 1.34, 1.55, .06, .03, r=.004)
    for x in (.50, 2.0):
        q.hop("thep", x, -3.28, z + .86, .03, .03, .50, r=.004)
    for i in range(6):
        x = .70 + i * .22
        q.ong("thep", [(x, -3.28, z + 1.34), (x, -3.28, z + 1.29)], .004, n=5), q.tien("do-an", [(0, -.17), (.030, -.15), (.045, -.08), (.030, -.02), (.008, 0)], ("#a8492e", "#c9803a", "#8c3626")[i % 3], 10, (x, -3.28, z + 1.29))
    # kệ tô, bếp sau
    q.hop("go", 1.0, .28, z, 2.6, .52, .88, GO, .012), q.hop("da-mai", 1.0, .28, z + .88, 2.66, .58, .04, "#d9d0c0", .01)
    for i in range(7):
        for j in range(6):
            q.tien("trang-men", [(.036, .0), (.062, .020), (.085, .062), (.080, .062)], (KEM, "#dfe8ea")[i % 2], 12, (-.12 + i * .19, .26, z + .92 + j * .022))
    noi(q, 1.62, .28, z + .92, .19, .30), noi(q, 2.05, .28, z + .92, .15, .24)
    q.hop("go", 1.0, .42, z + 1.55, 2.6, .24, .035, GO, .008)
    for i in range(15):
        c = ("#7a2f1c", "#c7892f", "#2f4a34", "#d9b25a")[int(q.g.integers(4))]
        chai(q, -.18 + i * .165, .42, z + 1.585, c, int(q.g.integers(2)))
    bang_den(q, "menu-pho", .95, z + 2.42, 2.1, 1.0)
    # bàn dài, ghế nhựa
    for i, (x, y) in enumerate(((-1.35, -3.15), (-1.35, -1.45), (.95, -1.35))):
        w = 1.35
        q.hop("go", x, y, z + .70, w, .66, .04, GO_SANG, .010)
        for sx in (-1, 1):
            for sy in (-1, 1):
                q.hop("go", x + sx * (w / 2 - .06), y + sy * .26, z, .06, .06, .70, GO, .006)
            q.hop("go", x + sx * (w / 2 - .06), y, z + .58, .04, .48, .08, GO, .005)
        for sx in (-1, 1):
            for sy in (-1, 1):
                ghe_dua(q, x + sx * .36, y + sy * .52)
        bat(q, x - .38, y - .14, z + .74, trong="#c98a3e"), bat(q, x + .34, y + .15, z + .74, trong="#a8431f")
        ong_dua(q, x, y, z + .74)
        q.tien("trang-men", [(.03, 0), (.085, .012), (.09, .016), (0, .010)], KEM, 14, (x + .06, y - .20, z + .74)), q.tan(x + .06, y - .20, z + .775, .06, .06, .02, 7, .10, 3)
    # đèn nón lá
    for x, y in ((-1.35, -3.15), (-1.35, -1.45), (.95, -1.35), (1.25, -2.95), (1.0, -.05)):
        q.ong("nhua", [(x, y, 3.4), (x, y, z + 2.24)], .004, "#181512", 5)
        for zz, r in ((0, .215), (.03, .185), (.07, .137), (.11, .09), (.15, .044)):
            q.tien("may", [(r, zz), (r * .985, zz + .006)], "#d2b06a", 22, (x, y, z + 2.05))
        q.tien("may", [(.215, 0), (0, .19)], "#e6cd90", 22, (x, y, z + 2.05)), q.tien("may", [(0, .185), (.210, 0)], "#efdcab", 22, (x, y, z + 2.05))
        q.tien("den", [(0, .02), (.032, .035), (.034, .06), (.012, .11), (0, .11)], "#ffcf8a", 10, (x, y, z + 2.05)), q.den.append(((x, y, z + 2.00), 17, .05))
    # tranh, quạt treo tường
    for i, y in enumerate((-3.1, -1.6)):
        with q.tai(-2.34, y, z + 1.95, 90):
            q.hop("go", 0, -.01, -.30, .50, .03, .60, GO_TOI, .006), q.anh("tranh", 0, -.027, 0, .44, .54, (i / 3 + .002, 0, (i + 1) / 3 - .002, 1))
    with q.tai(2.28, -1.9, z + 2.25, -90, 14):
        a = np.arange(24) * np.pi / 12
        for r in (.08, .14, .20):
            q.ong("thep", np.c_[r * np.cos(a), np.full(24, -.16 + .02 * (r > .15)), r * np.sin(a)], .004, n=4, kin=True, len_=(0, 1, 0))
        for k in range(4):
            with q.tai(0, -.10, 0, 0, 0, 90 * k):
                q.hop("nhua", .09, 0, -.05, .13, .012, .10, "chinh", .005)
        q.tien("nhua", [(.05, 0), (.05, .09), (0, .10)], KEM, 14, truc="y")
    # ngoài hiên: bàn thấp, ghế nhựa, bếp lò
    zz = .12
    for x in (-1.45, 1.55):
        q.hop("nhua", x, -5.10, zz + .46, .62, .62, .03, "chinh", .012)
        for sx in (-1, 1):
            for sy in (-1, 1):
                q.hop("nhua", x + sx * .26, -5.10 + sy * .26, zz, .045, .045, .46, "chinh", .008)
        bat(q, x - .12, -5.16, zz + .49, trong="#c98a3e"), bat(q, x + .15, -5.02, zz + .49, trong="#a8431f"), ong_dua(q, x + .02, -4.90, zz + .49)
        for sx in (-1, 1):
            ghe_dua(q, x + sx * .50, -5.12, zz, "nhan", .34)
    return q


def noi(q, x, y, z, r, h):
    """Nồi nước dùng inox có quai, nước sánh và váng mỡ."""
    q.tien("thep", [(r * .98, 0), (r, .012), (r, h), (r * 1.04, h + .006), (r * 1.04, h + .014), (r * .97, h + .012), (r * .97, h - .05)], "#c2c6c9", 26, tam=(x, y, z), gay=45)
    q.tien("nuoc", [(r * .97, h - .05), (0, h - .048)], "#a8662a", 22, (x, y, z))
    for i in range(9):
        a, k = q.g.uniform(0, 6.28), r * q.g.uniform(.1, .8)
        q.tien("do-an", [(.022, 0), (0, .006)], ("#d9a04a", "#5f8f3c", "#7a3b22")[i % 3], 7, (x + k * np.cos(a), y + k * np.sin(a), z + h - .05))
    for s in (-1, 1):
        q.ong("thep", [(x + s * r, y - .06, z + h * .75), (x + s * (r + .045), y - .05, z + h * .78), (x + s * (r + .045), y + .05, z + h * .78), (x + s * r, y + .06, z + h * .75)], .009, n=6)
    q.ong("go", [(x + r * .3, y, z + h - .04), (x + r * .9, y - .05, z + h + .22)], .009, GO_SANG, 6)


def ong_dua(q, x, y, z):
    q.tien("go", [(.034, 0), (.036, .11), (.030, .11), (.030, .02), (0, .02)], GO, 12, (x, y, z), gay=60)
    for i in range(8):
        a = i * .8
        q.ong("go", [(x + .012 * np.cos(a), y + .012 * np.sin(a), z + .03), (x + .026 * np.cos(a), y + .026 * np.sin(a), z + .23)], .0032, "#6d4527", 4)
    q.tien("nhua", [(.022, 0), (.024, .08), (.010, .10), (.010, .125), (0, .13)], "#c8301f", 10, (x + .09, y + .02, z)), q.tien("nhua", [(.022, 0), (.024, .08), (.010, .10), (.010, .125), (0, .13)], "#3a1c10", 10, (x - .09, y + .03, z))


# ----- thời trang -----
def ma_no_canh(q, x, y, rz, c, tay="#e8c9ae", quan_="#f4efe4", kieu=0):
    """Ma-nơ-canh mặc áo dài (0), váy xoè (1) hoặc áo khoác (2)."""
    with q.tai(x, y, T1 + .06, rz):
        q.tien("go", [(.18, -.06), (.18, -.035), (0, -.03)], GO_TOI, 24)

        def nguoi(P):
            d = cau(P, (0, 0, 1.58), (.072, .088, .108))
            for a, b, r in (((0, 0, 1.36), (0, 0, 1.50), .042), ((.05, .01, 1.33), (.15, .02, 1.28), .045), ((.17, .02, 1.26), (.22, .01, 1.00), .036), ((.22, .01, 1.00), (.20, -.07, .78), .028), ((.07, 0, .80), (.075, .01, .42), .062), ((.075, .01, .42), (.07, .02, .05), .040)):
                d = hop_lai(d, que(np.c_[np.abs(P[:, 0]), P[:, 1:]], a, b, r), .03)
            return hop_lai(d, cau(P, (0, 0, 1.12), (.135, .090, .26)), .05)

        def ao(P):
            x, y, z = P.T
            eo = 1 - .30 * np.exp(-((z - 1.08) / .10) ** 2)
            if kieu == 1:
                r = np.where(z > 1.05, .155 * eo, .118 + (1.05 - z) * .52)
                duoi = .56
            else:
                r = np.where(z > 1.0, .160 * eo, .150 + (1.0 - z) * (.10 if kieu == 0 else .12))
                duoi = .16 if kieu == 0 else .72
            a = np.arctan2(y, x)
            r = r * (1 + (.06 if kieu else .035) * np.sin(a * (11 if kieu == 1 else 6)) * np.clip(1.0 - z, 0, 1))
            d = np.hypot(x, y * (1.45 if kieu != 1 else np.where(z > 1.0, 1.45, 1.15))) - r
            d = np.maximum(d, np.maximum(duoi - z, z - 1.36))
            if kieu == 0:  # tà áo xẻ hai bên
                d = np.maximum(d, .022 - np.abs(y) - .5 * np.clip(z - .90, 0, 1))
            for s in (-1, 1):
                d = hop_lai(d, que(P, (s * .11, .015, 1.30), (s * .175, .02, 1.24), .058), .03)
                d = hop_lai(d, que(P, (s * .175, .02, 1.24), (s * .222, .01, 1.00 if kieu != 1 else 1.14), .048), .02)
                if kieu != 1:
                    d = hop_lai(d, que(P, (s * .222, .01, 1.00), (s * .203, -.06, .82), .043), .02)
            return d if kieu == 1 else hop_lai(d, que(P, (0, 0, 1.34), (0, 0, 1.43), .056), .02)
        for vl, f, lo, hi, n, m in (("da-mai", nguoi, (-.3, -.16, -.02), (.3, .16, 1.72), 1500, tay), ("vai", ao, (-.42, -.36, .1), (.42, .36, 1.5), 2200, c)):
            P, T = giam(*luoi(f, lo, hi, .014), n)
            P = ep(f, P)
            q.dat(vl, P, T, chuan(huong(f, P)), m)
        if kieu == 0:
            for s in (-1, 1):
                q.tien("vai", [(.085, .02), (.080, .45), (.075, .82)], quan_, 14, (s * .075, .005, 0))


def ao_treo(q, x, y, z, c, dai=.62, rz=0):
    """Áo treo trên móc: hai mặt vải có nếp, vai xuôi."""
    with q.tai(x, y, z, rz):
        q.ong("thep", [(0, 0, 0), (.0, 0, -.05), (0, .17, -.10)], .003, n=4), q.ong("thep", [(0, 0, -.05), (0, -.17, -.10)], .003, n=4)
        u, v = np.meshgrid(np.linspace(-1, 1, 9), np.linspace(0, 1, 6), indexing="ij")
        w = .20 + .035 * v
        Y, Z = u * w, -.055 - .055 * np.abs(u) - v * (dai - .05 * np.abs(u))
        for s in (-1, 1):
            X = s * (.018 + .010 * np.sin(u * 7 + v * 2) * v + .008 * (1 - u * u))
            P = np.stack([X, Y, Z], -1).reshape(-1, 3)
            T = np.array([t for i in range(8) for j in range(5) for a in [i * 6 + j] for t in ([a, a + 6, a + 7], [a, a + 7, a + 1])])
            n = np.stack([np.full(u.shape, float(s)), -.35 * np.cos(u * 7 + v * 2) * v * s, np.zeros(u.shape)], -1).reshape(-1, 3)
            n /= np.linalg.norm(n, axis=1, keepdims=True)
            if np.cross(P[T[0, 1]] - P[T[0, 0]], P[T[0, 2]] - P[T[0, 0]])[0] * s < 0:
                T = T[:, ::-1]
            q.dat("vai", P, T, n, c, P[:, [1, 2]] / 1.2)


def gia_treo(q, x, y, rz, w=1.3, cao=1.42, mau_=None):
    """Sào treo quần áo hai chân."""
    with q.tai(x, y, T1, rz):
        for s in (-1, 1):
            q.ong("dong", [(s * w / 2, 0, .02), (s * w / 2, 0, cao)], .013, n=8), q.ong("dong", [(s * w / 2, -.24, .02), (s * w / 2, .24, .02)], .013, n=8)
        q.ong("dong", [(-w / 2, 0, cao), (w / 2, 0, cao)], .013, n=8)
        n = int(w / .075)
        for i in range(n):
            c = (mau_ or ("nen", "chinh", "nhan", "#efe6d6", "#c9a98a", "#7f8f86"))[int(q.g.integers(len(mau_ or range(6))))]
            ao_treo(q, -w / 2 + .06 + i * (w - .1) / n, 0, cao, c, q.g.uniform(.55, .95), q.g.uniform(-6, 6))


def thoi_trang():
    """Tiệm nhỏ sáng đèn: sào treo đồ, ma-nơ-canh sau kính, bàn gấp vải, gương đứng, hộp trưng phụ kiện."""
    q, z = Quan(), T1
    phong(q, "go", "#d9b48c", mau_tuong="#f1e8da", mau_sau="nen", tran="#f7f0e4")
    for s in (-1, 1):  # phào tường
        for i in range(4):
            y0 = -3.75 + i * 1.12
            for zz, h in ((z + .18, .62), (z + .98, 1.55)):
                for a, b, c, d in ((y0, zz, .95, .02), (y0, zz + h, .95, .02), (y0 - .475, zz + h / 2, .02, h), (y0 + .475, zz + h / 2, .02, h)):
                    q.hop("vua-min", s * 2.372, a, b - (d / 2 if d > .1 else 0), .02, c, d, KEM, .004)
        q.hop("vua-min", s * 2.36, -1.85, z, .04, 4.9, .12, KEM, .008)
    # sau kính: ma-nơ-canh trên bục
    for x, c, k, m in ((-1.62, "nen", 0, KEM), (-1.05, "chinh", 1, KEM), (1.48, "nhan", 0, "#efe6d6")):
        ma_no_canh(q, x, MT + .62, (12, -8, -6)[k if x < 0 else 2], c, "#e3cdb6", m, k)
    # hai dãy sào hai bên, kệ trên
    for s in (-1, 1):
        gia_treo(q, s * 1.98, -2.05, 90, 1.55), gia_treo(q, s * 1.98, -.40, 90, 1.30)
        q.hop("go", s * 2.16, -1.25, z + 1.78, .34, 3.2, .035, GO_SANG, .008)
        for i in range(8):
            y = -2.65 + i * .40
            if i % 3 == 1:
                tui(q, s * 2.14, y, z + 1.815, ("nhan", "chinh", "#a9713f")[i % 3 if i < 4 else 2], 90 * -s)
            elif i % 3 == 2:
                q.tien("may", [(.17, 0), (.165, .008), (.085, .012), (.080, .06), (.06, .10), (0, .11)], "#d9b878", 20, (s * 2.12, y, z + 1.815)), q.tien("vai", [(.087, .012), (.084, .035)], "chinh", 20, (s * 2.12, y, z + 1.815))
            else:
                hop_giay(q, s * 2.14, y, z + 1.815, .22, .28, .13, "nen"), hop_giay(q, s * 2.14, y, z + 1.945, .20, .25, .10, KEM)
    # bàn giữa: vải gấp, giày
    q.hop("go", 0, -2.35, z + .68, 1.25, .72, .045, GO, .012)
    for sx in (-1, 1):
        for sy in (-1, 1):
            q.hop("go", sx * .55, -2.35 + sy * .29, z, .055, .055, .68, GO_TOI, .006)
    q.hop("go", 0, -2.35, z + .18, 1.10, .58, .03, GO, .008)
    for i in range(4):
        for j in range(4 - i % 2):
            q.hop("vai", -.45 + i * .27, -2.47, z + .725 + j * .038, .23, .28, .036, ("nen", "chinh", "#efe6d6", "nhan")[(i + j) % 4], .014)
    for i in range(3):
        doi_giay(q, -.40 + i * .36, -2.14, z + .725, ("chinh", "nhan", "nen")[i]), hop_giay(q, -.36 + i * .36, -2.35, z + .21, .30, .40, .15, ("nen", KEM, "chinh")[i])
    # quầy, tủ kính phụ kiện
    quay(q, .75, -.62, 1.7, "go", GO_SANG)
    with q.tai(.45, -.64, z + 1.05):
        q.hop("dong", 0, 0, 0, .62, .34, .02, r=.004), q.ho("kinh-ly", 0, 0, .02, .60, .32, .20, bo="-z")
        for i in range(5):
            a = np.arange(14) * np.pi / 7
            q.ong("dong", np.c_[-.22 + i * .11 + .030 * np.cos(a), -.02 + .030 * np.sin(a), np.full(14, .035)], .004, n=5, kin=True)
            q.tien("da-mai", [(0, 0), (.010, .004), (.007, .014), (0, .016)], ("nhan", "#f3f0ea")[i % 2], 8, (-.22 + i * .11, -.052, .034))
    q.hop("go", 1.0, .52, z + 1.0, 2.2, .06, 1.05, GO, .01)
    for i in range(3):
        for j in range(2):
            x, zz = .30 + i * .70, z + 1.05 + j * .50
            q.hop("go", x, .40, zz, .64, .22, .03, GO_SANG, .006)
            if (i + j) % 2:
                tui(q, x - .12, .38, zz + .03, ("nen", "chinh", "nhan")[i]), tui(q, x + .17, .38, zz + .03, "#a9713f")
            else:
                doi_giay(q, x - .14, .38, zz + .03, "chinh"), hop_giay(q, x + .16, .40, zz + .03, .22, .18, .24, "nen")
    # gương đứng, thảm, đèn chùm
    with q.tai(-1.15, .38, z, 0, -7):
        q.hop("dong", 0, 0, .02, .74, .04, 1.92, r=.016), q.anh("guong", 0, -.024, .98, .66, 1.82)
    a = np.arange(36) * np.pi / 18
    for r, c in ((.95, "chinh"), (.86, "nen"), (.60, KEM)):
        q.tien("vai", [(r, z + .004 + (.95 - r) * .02), (0, z + .005 + (.95 - r) * .02)], c, 36, (-.2, -1.35, 0))
    q.ong("dong", [(0, -2.35, 3.4), (0, -2.35, 2.72)], .008, n=6)
    for r, zz, n in ((.42, 2.70, 10), (.24, 2.86, 6)):
        q.ong("dong", np.c_[r * np.cos(a), -2.35 + r * np.sin(a), np.full(36, zz)], .010, n=6, kin=True)
        for i in range(n):
            b = i * 2 * np.pi / n
            q.tien("den", [(0, -.05), (.022, -.03), (.026, 0), (.012, .03), (0, .03)], "#ffe0b0", 8, (r * np.cos(b), -2.35 + r * np.sin(b), zz - .02))
    q.den.append(((0, -2.35, 2.50), 34, .20))
    for x, y in ((-1.9, -3.2), (1.9, -3.2), (-1.9, -1.2), (1.9, -1.2), (.7, -.3)):
        q.tien("kim-loai", [(.05, 3.20), (.05, 3.38)], KEM, 14, (x, y, 0)), q.tien("den", [(0, 3.205), (.044, 3.21)], "#ffe6c4", 12, (x, y, 0)), q.den.append(((x, y, 3.12), 17, .05))
    # ngoài hiên: ghế băng, sào nhỏ khuyến mãi
    q.hop("go", -1.35, -4.86, .12 + .40, 1.15, .36, .05, GO, .012)
    for s in (-1, 1):
        q.hop("kim-loai", -1.35 + s * .48, -4.86, .12, .04, .32, .40, SAT, .005)
    with q.tai(1.30, -5.0, .12 - T1, 8):
        gia_treo(q, 0, 0, 0, 1.0, 1.35)
    return q


def tui(q, x, y, z, c, rz=0):
    with q.tai(x, y, z, rz):
        q.hop("vai", 0, 0, 0, .26, .11, .19, c, .03), q.hop("vai", 0, -.050, .10, .25, .02, .09, c, .010), q.hop("dong", 0, -.064, .105, .035, .008, .022, r=.003)
        a = np.linspace(0, np.pi, 10)
        q.ong("vai", np.c_[.085 * np.cos(a), np.zeros(10), .18 + .10 * np.sin(a)], .008, c, 6)


def hop_giay(q, x, y, z, w, d, h, c):
    q.hop("giay", x, y, z, w, d, h * .78, c, .004), q.hop("giay", x, y, z + h * .70, w + .012, d + .012, h * .30, c, .005)


def doi_giay(q, x, y, z, c):
    for s in (-1, 1):
        with q.tai(x + s * .05, y, z, s * 5):
            q.hop("nhua", 0, 0, 0, .072, .235, .014, "#3a2a20", .006), q.tien("vai", [(0, -.115), (.026, -.105), (.036, -.06), (.030, .0), (.032, .06), (.024, .108), (0, .115)], c, 10, (0, 0, .024), truc="y")
            q.tien("nhua", [(.022, .03), (.026, .062)], "#2a1c16", 10, (0, .055, 0))


# ----- siêu thị, tạp hoá, cửa hàng tiện lợi -----
def sieu_thi():
    """Kệ hai mặt đầy hàng, tủ mát dọc tường, quầy tính tiền, sạp trái cây trước cửa."""
    q, z = Quan(), T1
    phong(q, "da-mai", "#efe9dc", mau_tuong="#f1ece0", mau_sau="#f1ece0", tran="#f7f3ea")
    q.hop("son-bong", 0, .56, z + 2.45, 4.7, .03, .42, "nen", .006), q.hop("son-bong", 0, .545, z + 2.38, 4.7, .03, .05, "chinh", .006)
    for s in (-1, 1):
        q.hop("son-bong", s * 2.36, -1.85, z + 2.45, .03, 4.9, .42, "nen", .006), q.hop("son-bong", s * 2.352, -1.85, z + 2.38, .03, 4.9, .05, "chinh", .006)
    for i in range(4):
        tu_lanh(q, -1.62 + i * 1.08, .24)
    ke_hang(q, -2.16, -1.75, 90, 2.9, 5, 1.95, False), ke_hang(q, 2.16, -1.55, -90, 2.4, 5, 1.95, False)
    ke_hang(q, -.55, -1.65, 90, 1.7), ke_hang(q, .85, -1.65, 90, 1.7)
    # quầy tính tiền gần cửa
    with q.tai(1.55, -3.35, 0, 0):
        q.hop("son-bong", 0, 0, z, 1.25, .55, .88, "nen", .02), q.hop("son-bong", 0, -.283, z + .55, 1.22, .01, .10, "chinh", .003), q.hop("da-mai", 0, 0, z + .88, 1.32, .62, .04, "#efeae0", .012)
        q.hop("nhua", .30, .06, z + .92, .28, .26, .06, "#2a2a2c", .01)
        with q.tai(.30, .10, z + .98, 170, -16):
            q.hop("nhua", 0, 0, 0, .30, .03, .22, "#2a2a2c", .01), q.hop("den", 0, -.017, .02, .27, .003, .18, "#dfe9ee", .001)
        for i in range(5):
            goi(q, -.50 + i * .11, -.12, z + .92, .10, .10, .12, i + 2)
        for i in range(3):
            q.tien("kinh-ly", [(.05, 0), (.058, .14), (.05, .16)], n=14, tam=(-.45 + i * .15, .12, z + .92)), q.tien("do-an", [(.046, .005), (.052, .11), (0, .13)], ("#e2622a", "#8fbf3a", "#d94f6a")[i], 10, (-.45 + i * .15, .12, z + .92))
    # giỏ xách chồng ở cửa, bao gạo
    for i in range(6):
        sot(q, -1.95, -3.75, z + i * .045, .40, .28, .20, "nhua", "chinh")
    for i, (x, y, zz) in enumerate(((-.95, -3.55, 0), (-.52, -3.58, 0), (-.74, -3.55, .20))):
        f = lambda P: hop(P, (0, 0, .11), (.24, .17, .10), .09) + .008 * np.sin(P[:, 0] * 26) * np.sin(P[:, 1] * 21)
        P, T = giam(*luoi(f, (-.28, -.22, -.02), (.28, .22, .25), .018), 420)
        P = ep(f, P)
        with q.tai(x, y, z + zz, 5 - 7 * i):
            q.dat("vai", P, T, chuan(huong(f, P)), "#efe4c8"), q.hop("giay", 0, -.02, .208, .22, .16, .004, "nen", .001)
    for x in (-1.35, .15, 1.65):  # đèn máng
        for y in (-3.2, -1.6, -.2):
            q.hop("son-bong", x, y, 3.30, .16, 1.15, .06, KEM, .012), q.hop("den", x, y, 3.288, .10, 1.10, .014, "#fff6e6", .003), q.den.append(((x, y, 3.22), 16, .25))
    # sạp trái cây và thùng nước ngoài hiên
    sap_trai_cay(q, -1.42, -4.92, 0, 1.45), sap_trai_cay(q, 1.62, -4.92, 0, 1.05)
    return q
