"""Nhà phố hai tầng: cửa gỗ kính, mái hiên vải, ban công sắt, gạch thông gió, giàn hoa trên mái. Kiểu dáng tự nghĩ.

Đứng trên cùng chỗ và cùng cỡ với nhà phố cũ (pho-d) nên thay được ngay. Bên trong quán: xem ruot.py.
"""
import numpy as np
from do_quan import GO, GO_TOI, KEM, MT, SAT, T1, T2, T3, Quan, bong_gio, canh_cua, chop, khung_kinh, mai_hien
from khoi_mem import chuan, tien
from ruot import phong_gia


def khung_nha(q):
    b = "vua-min"
    # hai tường bên và tường sau
    cua_ben = [(2.0, 2.7, 5.1, 6.3), (4.6, 5.3, 5.1, 6.3), (4.6, 5.2, 1.7, 2.5)]
    q.tuong(b, (2.5, MT), (2.5, 4.5), .0, T3 + .72, cua_ben, "tuong", .12)
    q.tuong(b, (-2.5, 4.5), (-2.5, MT), .0, T3 + .72, [(8.8 - v1, 8.8 - v0, a, c) for v0, v1, a, c in cua_ben], "tuong", .12)
    q.tuong(b, (2.5, 4.5), (-2.5, 4.5), .0, T3 + .72, [(.7, 1.5, .16, 2.3), (2.9, 4.1, 1.2, 2.3), (.8, 2.0, 5.0, 6.3), (3.0, 4.2, 5.0, 6.3)], "tuong", .12)
    for s in (-1, 1):
        for y0, y1, z0, z1 in ((-2.3, -1.6, 5.1, 6.3), (.3, 1.0, 5.1, 6.3), (.3, .9, 1.7, 2.5)):
            with q.tai(s * 2.44, (y0 + y1) / 2, 0, 90 * s):
                w = y1 - y0
                khung_kinh(q, -w / 2, w / 2, z0, z1, 0, [0], [z0 + (z1 - z0) * .66], "cua", .05, .025, .05)
                q.anh("nhua", 0, .10, (z0 + z1) / 2, w, z1 - z0, c="#4b443a")
                q.hop("be-tong", 0, -.10, z0 - .06, w + .16, .16, .06, "#d8cdb8", .01)
                q.hop("vua-min", 0, -.14, z1 + .05, w + .24, .24, .06, "#e6d6b6", .01)
    with q.tai(0, 4.44, 0, 180):
        for x0, x1, z0, z1 in ((-1.8, -1.0, .16, 2.3), (.4, 1.6, 1.2, 2.3), (-1.7, -.5, 5.0, 6.3), (.5, 1.7, 5.0, 6.3)):
            if z0 < 1:
                q.hop("go", (x0 + x1) / 2, .02, z0, x1 - x0, .05, z1 - z0, GO_TOI)
            else:
                khung_kinh(q, x0, x1, z0, z1, 0, [(x0 + x1) / 2], [], "cua", .05, .03, .05)
                q.anh("nhua", (x0 + x1) / 2, .10, (z0 + z1) / 2, x1 - x0, z1 - z0, c="#4b443a")
    # chân tường ốp đá hai bên
    for s in (-1, 1):
        q.hop("da", s * 2.515, .1, 0, .07, 8.8, .42, "#b9ab98", .012)
    # nền, bậc thềm, vỉa hè
    q.ho("gach-via", 0, -5.12, 0, 5.4, 1.46, .12, "#d8d2c6", "-z")
    q.hop("da", 0, MT - .10, 0, 5.0, .36, T1, "#a59a8a", .015)
    # trụ hai bên mặt tiền
    for s in (-1, 1):
        q.hop(b, s * 2.34, MT + .06, 0, .36, .36, 3.66, "#f3e6c8", .012)
        q.hop("da", s * 2.34, MT + .05, 0, .42, .42, .55, "#8f8375", .015)
        q.hop(b, s * 2.34, MT + .04, 2.70, .42, .42, .06, KEM, .012)
    # sàn lầu, ban công, sàn mái
    q.ho("be-tong", 0, .1, 3.62, 4.98, 8.78, .40, "#d9cfbd", "-z")
    q.hop("be-tong", 0, -4.83, 3.84, 5.1, .94, .16, "#d5cab6", .015)
    q.hop(b, 0, -5.30, 3.80, 5.16, .07, .24, KEM, .015)
    q.san("gach-san", -2.5, -5.28, 2.5, MT, T2 - .017, "#e0cdbb")
    for x in (-2.32, 2.32):  # đỡ ban công
        q.hop(b, x, -4.62, 3.62, .12, .56, .22, KEM, .02)


def mat_truoc(q):
    y = MT + .10
    # dầm trên cửa
    q.hop("vua-min", 0, MT + .08, 2.78, 4.36, .30, .86, "#f3e6c8", .01)
    # cửa sổ trái và phải, bệ ốp gỗ nan
    for x0, x1, cot in ((-2.16, -.62, [-1.65, -1.13]), (.82, 2.16, [1.49])):
        q.hop("be-tong", (x0 + x1) / 2, y, T1, x1 - x0, .20, .46, "#8b7f70", .01)
        n = int((x1 - x0) / .118)
        for i in range(n):
            q.hop("go", x0 + (i + .5) * (x1 - x0) / n, y - .11, T1 + .02, .096, .03, .42, GO, .006)
        q.hop("go", (x0 + x1) / 2, y - .06, T1 + .46, x1 - x0 + .02, .34, .05, GO_TOI, .012)
        khung_kinh(q, x0, x1, T1 + .51, 2.18, y, cot, [], GO_TOI)
    # ô thoáng chạy suốt bên trên
    for x0, x1, k in ((-2.16, -.62, 4), (-.62, .82, 4), (.82, 2.16, 4)):
        khung_kinh(q, x0, x1, 2.18, 2.78, y, [x0 + (x1 - x0) * i / k for i in range(1, k)], [2.48], GO_TOI, .06, .028)
    # cửa giữa: khung, một cánh khép, một cánh mở
    for x in (-.58, .78):
        q.hop("go", x, y, T1, .08, .12, 2.02, GO_TOI, .008)
    with q.tai(-.54, y, T1 + .012, 0):
        canh_cua(q, .635, 1.99, GO)
    with q.tai(.74, y, T1 + .012, 180 - 98):
        canh_cua(q, .635, 1.99, GO)
    q.hop("vai", .1, MT - .42, .121, 1.05, .55, .014, "#6d5a45", .006)


def bien_hieu(q):
    w, h, z, y = 3.40, .85, 3.27, MT - .13
    q.hop("go", 0, y + .035, z - h / 2 - .05, w + .10, .07, h + .10, GO_TOI, .012)
    q.anh("bien-ngang", 0, y - .008, z, w, h)
    for s in (-1, 1):
        q.hop("dong", s * (w / 2 + .012), y - .005, z - h / 2 - .012, .024, .035, h + .024, r=.004)
        q.hop("dong", 0, y - .005, z + s * (h / 2 + .012) - .012, w, .035, .024, r=.004)
    for x in (-1.15, 0, 1.15):  # đèn rọi biển, gắn dưới ban công
        q.ong("kim-loai", [(x, -5.02, 3.84), (x, -5.02, 3.74)], .010, SAT, 6)
        with q.tai(x, -5.02, 3.70, 0, 52):
            q.tien("kim-loai", [(.034, -.07), (.034, .06), (.028, .07), (0, .07)], SAT, 12)
            q.tien("den", [(0, -.058), (.031, -.055)], "#ffd9a0", 12)
        q.den.append(((x, -4.98, 3.62), 5, .02))
    # biển vẫy
    with q.tai(2.42, -4.86, 4.62, 90):
        for s in (-1, 1):
            with q.tai(rz=0 if s < 0 else 180):
                q.anh("bien-vuong", 0, -.032, .36, .66, .66)
        q.hop("kim-loai", 0, 0, 0, .72, .055, .72, SAT, .012)
    q.ong("kim-loai", [(2.42, -4.42, 5.40), (2.42, -5.24, 5.40)], .014, SAT, 6)
    for y1 in (-4.66, -5.06):
        q.ong("kim-loai", [(2.42, y1, 5.40), (2.42, y1, 5.32)], .008, SAT, 5)


def tang_lau(q):
    b = "vua-min"
    y = MT
    lo = [(1.62, 3.38, T2, 6.42), (.42, 1.22, 4.32, 6.42), (3.78, 4.58, 4.92, 6.42)]
    q.tuong(b, (-2.5, y), (2.5, y), 3.60, T3 + .10, lo, "tuong", .20)
    # cửa đi giữa mở vào trong, cánh chớp mở ra ngoài
    for x in (-.88, .88):
        q.hop("go", x - np.sign(x) * .035, y + .10, T2, .07, .12, 2.40, "cua")
    khung_kinh(q, -.85, .85, 6.02, 6.40, y + .10, [-.425, 0, .425], [], "cua", .05, .028)
    for s in (-1, 1):
        with q.tai(-.415 * s, y + .12, T2 + .01):
            khung_kinh(q, -.41, .41, 0, 1.99, 0, [0], [.55, 1.03, 1.51], "cua", .07, .028, .045)
        chop(q, s * 1.12, y - .035, T2 + .01, .46, 2.36, s)
    q.hop(b, 0, y - .06, 6.44, 2.10, .14, .10, KEM, .02)
    q.hop(b, 0, y - .10, 6.54, 2.26, .22, .05, KEM, .015)
    # rèm và nền tối phía sau
    q.ho(b, 0, y + 1.0, T2, 4.6, 1.5, 2.9, "#b79f78", "-y", trong=True)
    q.san("go", -2.3, y + .2, 2.3, y + 1.74, T2 + .01, GO)
    for s in (-1, 1):
        g = np.linspace(0, 1, 15)
        X = s * (.84 - .42 * g)
        Y = y + .30 + .035 * np.sin(g * 26)
        P = np.vstack([np.c_[X, Y, np.full(15, T2 + .05)], np.c_[X, Y, np.full(15, 6.36)]])
        T = np.array([t for i in range(14) for t in ([i, i + 1, i + 16], [i, i + 16, i + 15])])[:, ::-s]
        n = chuan(np.c_[-.035 * 26 * np.cos(g * 26) / .42 * -s * .5, np.full(15, -1), np.zeros(15)])
        q.dat("vai", P, T, np.vstack([n, n]), "#efe3cb")
    q.tien("den", [(0, 0), (.07, .02), (.10, .09), (.07, .17), (0, .19)], "#ffcf8a", 14, (0, y + 1.0, 6.0))
    q.den.append(((0, y + .9, 5.9), 18, .08))
    # gạch thông gió bên trái
    bong_gio(q, -2.08, -1.28, 4.32, 6.42, y + .10)
    # cửa sổ bên phải với bồn hoa
    khung_kinh(q, 1.28, 2.08, 4.92, 6.42, y + .10, [1.68], [5.92], "cua", .05, .028)
    q.hop(b, 1.68, y - .05, 4.84, .98, .16, .07, KEM, .015)
    q.hop(b, 1.68, y - .05, 6.44, .98, .14, .07, KEM, .015)
    q.anh("vai", 1.68, y + .28, 5.67, .8, 1.5, (0, 0, .6, 1.2), "#efe3cb")
    # lan can sắt: song đứng, vòng tròn trang trí
    yl = -5.24
    q.hop("go", 0, yl, 4.98, 5.0, .075, .05, GO, .012)
    q.hop("kim-loai", 0, yl, 4.12, 4.96, .03, .03, SAT, .003), q.hop("kim-loai", 0, yl, 4.76, 4.96, .025, .02, SAT, .003)
    for i in range(37):
        x = -2.45 + i * 4.9 / 36
        q.ong("kim-loai", [(x, yl, 4.0 if i % 6 == 0 else 4.13), (x, yl, 4.985)], .013 if i % 6 == 0 else .007, SAT, 6 if i % 6 == 0 else 5, nap=False)
    a = np.arange(14) * 2 * np.pi / 14
    for i in range(36):
        x = -2.45 + (i + .5) * 4.9 / 36
        q.ong("kim-loai", np.c_[x + .056 * np.cos(a), np.full(14, yl), 4.875 + .056 * np.sin(a)], .006, SAT, 4, kin=True, len_=(0, 1, 0))
    for s in (-1, 1):
        q.hop("go", s * 2.46, -4.77, 4.98, .075, .90, .05, GO, .012)
        for zz in (4.12, 4.76):
            q.hop("kim-loai", s * 2.46, -4.77, zz, .025, .90, .02, SAT, .003)
        for i in range(1, 7):
            q.ong("kim-loai", [(s * 2.46, yl + i * .135, 4.13), (s * 2.46, yl + i * .135, 4.985)], .007, SAT, 5, nap=False)
    # chậu cây treo lan can và trên ban công
    for x in (-1.85, -.62, .62, 1.85):
        q.hop("be-tong", x, -5.40, 4.70, .72, .20, .20, "#b5623f", .02)
        q.tan(x, -5.42, 4.98, .40, .16, .15, 22, .28, 0)
        q.tan(x, -5.48, 4.80, .36, .10, .22, 10, .26, 3)
        q.tan(x + .05, -5.45, 5.02, .32, .13, .10, 6, .17, 1, "#ffd9e6")
    q.chau(-1.30, -4.62, T2, .17, .30), q.tan(-1.30, -4.62, T2 + .72, .26, .26, .42, 26, .36, 3)
    q.chau(2.12, -4.60, T2, .15, .26, KEM), q.tan(2.12, -4.62, T2 + .55, .20, .20, .30, 18, .30, 2)


def mai_nha(q):
    b = "vua-min"
    # gờ mái nhiều lớp
    for dy, z, h in ((.10, T3 - .10, .10), (.16, T3, .06), (.24, T3 + .06, .12), (.18, T3 + .18, .05)):
        q.hop(b, 0, MT - dy / 2, z, 5.0 + dy, dy + .02, h, KEM, .015)
    q.tuong(b, (-2.5, MT), (2.5, MT), T3 + .2, T3 + .80, (), "tuong")
    q.hop("be-tong", 0, MT + .06, T3 + .75, 5.12, .26, .10, "#d9cdb8", .015)
    for s in (-1, 1):
        q.hop("be-tong", s * 2.44, .1, T3 + .70, .24, 8.8, .06, "#d9cdb8", .015)
        q.tuong(b, *(((-2.38, MT + .1), (-2.38, 4.4)) if s < 0 else ((2.38, 4.4), (2.38, MT + .1))), T3, T3 + .72, (), "#d8c7a6")
    q.hop("be-tong", 0, 4.44, T3 + .70, 5.0, .24, .06, "#d9cdb8", .015)
    q.tuong(b, (2.4, MT + .16), (-2.4, MT + .16), T3, T3 + .8, (), "#d8c7a6")
    q.san("gach-san", -2.42, MT, 2.42, 4.42, T3 + .02, "#d9b9a4")
    # giàn gỗ và hoa giấy phủ góc mái
    for x in (-2.2, -.3):
        for y in (-3.9, -2.0):
            q.hop("go", x, y, T3, .10, .10, 1.28, GO, .01)
    for y in (-3.9, -2.0):
        q.hop("go", -1.25, y, T3 + 1.28, 2.5, .07, .13, GO, .01)
    for i in range(8):
        q.hop("go", -2.35 + i * .315, -2.95, T3 + 1.40, .05, 2.5, .08, GO, .008)
    q.ong("vo-cay", [(-2.25, -3.7, T3), (-2.18, -3.85, T3 + .7), (-2.28, -3.98, T3 + 1.35), (-1.8, -4.1, T3 + 1.5)], [.045, .038, .03, .02], n=7)
    for x, y, z, r, n in ((-2.0, -3.9, T3 + 1.45, .55, 30), (-1.35, -3.95, T3 + 1.45, .5, 26), (-2.15, -4.35, T3 + 1.05, .45, 26), (-1.6, -4.42, T3 + .85, .42, 24), (-2.3, -4.45, T3 + .45, .32, 16), (-1.0, -4.38, T3 + .92, .30, 12), (-.6, -3.5, T3 + 1.5, .45, 16)):
        q.tan(x, y, z, r, r * .55, r * .62, n, .40, 0)
        q.tan(x, y - .08, z + .06, r * 1.05, r * .6, r * .66, int(n * .8), .27, 1, "#ff9ad0")
    # bồn nước inox nằm trên chân sắt
    with q.tai(1.25, 1.2, T3):
        for x in (-.55, .55):
            for y in (-.33, .33):
                q.hop("kim-loai", x, y, 0, .05, .05, .5, "#7c7a74", .004)
        for y in (-.33, .33):
            q.hop("kim-loai", 0, y, .46, 1.3, .05, .05, "#7c7a74", .004)
        P, T, N = tien([(0, -.80), (.30, -.78), (.44, -.70), (.465, -.6), (.465, -.32), (.478, -.30), (.465, -.28), (.465, .28), (.478, .30), (.465, .32), (.465, .6), (.44, .70), (.30, .78), (0, .80)], 28, "x", (0, 0, .97))
        q.dat("thep", P, T, N)
        q.tien("thep", [(.16, 1.40), (.16, 1.47), (.13, 1.50), (0, 1.51)], n=18)
    q.ong("nhua", [(1.9, .9, T3 + .6), (2.2, .9, T3 + .6), (2.2, .9, T3 + .1)], .025, "#cfd4d6", 7)
    # buồng thang
    q.tuong(b, (-1.9, 1.6), (-.1, 1.6), T3, T3 + 1.45, (), "tuong")
    q.tuong(b, (-.1, 1.6), (-.1, 4.3), T3, T3 + 1.45, (), "tuong"), q.tuong(b, (-1.9, 4.3), (-1.9, 1.6), T3, T3 + 1.45, (), "tuong"), q.tuong(b, (-.1, 4.3), (-1.9, 4.3), T3, T3 + 1.45, (), "tuong")
    q.hop("be-tong", -1.0, 2.95, T3 + 1.42, 2.05, 2.95, .08, "#cfc4b0", .015)
    # cục nóng, ống nước và dây ở hông nhà
    for s, y, z in ((1, -.9, 4.4), (-1, 1.6, 4.5)):
        with q.tai(s * 2.5, y, z, 90 * s):
            q.hop("son-bong", 0, -.24, .06, .80, .28, .56, "#e4e2da", .02)
            for r in (.20, .15, .10, .05):
                a = np.arange(16) * 2 * np.pi / 16
                q.ong("nhua", np.c_[-.12 + r * np.cos(a), np.full(16, -.392), .34 + r * np.sin(a)], .005, "#55544f", 4, kin=True, len_=(0, 1, 0))
            for x in (-.28, .28):
                q.hop("kim-loai", x, -.21, 0, .035, .42, .035, "#8a8880", .003)
        q.ong("nhua", [(s * 2.53, y + .3, z + .2), (s * 2.53, y + .46, z + .1), (s * 2.53, y + .46, 3.2)], .018, "#e2ddd0", 6)
    for s in (-1, 1):
        q.ong("nhua", [(s * 2.56, 3.9, T3 + .1), (s * 2.56, 3.9, .1)], .045, "#c9c4b8", 8)
        for z in (1.2, 3.0, 4.8, 6.4):
            q.hop("kim-loai", s * 2.54, 3.9, z, .10, .13, .03, "#8a8880", .003)


def ngoai_hien(q):
    z = .12
    # hai chậu cây cao hai bên cửa
    for x, o in ((-2.12, 0), (2.18, 3)):
        q.hop("be-tong", x, -4.86, z, .40, .40, .46, "#d8cdb8" if x < 0 else "#8d8577", .02)
        q.ong("vo-cay", [(x, -4.86, z + .4), (x + .03, -4.88, z + .9), (x - .02, -4.85, z + 1.25)], [.028, .022, .014], n=7)
        q.tan(x, -4.90, z + 1.35, .28, .30, .42, 36, .36, o)
        q.tan(x, -4.86, z + .52, .20, .20, .08, 10, .22, 0)
    # đèn áp trụ
    for s in (-1, 1):
        with q.tai(s * 2.34, MT - .12, 2.02):
            q.hop("kim-loai", 0, -.015, -.02, .09, .03, .22, SAT, .008)
            q.ong("kim-loai", [(0, -.03, .14), (0, -.10, .17), (0, -.13, .12)], .009, SAT, 6)
            q.tien("kim-loai", [(.075, .09), (.06, .115), (.02, .14), (0, .14)], SAT, 12, (0, -.13, 0))
            q.tien("den", [(0, -.055), (.032, -.045), (.045, 0), (.045, .05), (.03, .09)], "#ffcf8a", 12, (0, -.13, 0))
        q.den.append(((s * 2.34, MT - .36, 1.98), 3.5, .05))


def dung():
    q = Quan()
    for f in (khung_nha, mat_truoc, bien_hieu, mai_hien, tang_lau, mai_nha, ngoai_hien):
        f(q)
    q.nho = lambda c, n: (abs(c.x) > 2.485 and c.y > -4.2 and abs(n.x) > .9) or c.y > 4.35 or (c.z > 7.0 and c.y > -4.1) or (c.z > 3.45 and c.z < 7 and c.y > -3.0)
    phong_gia(q)
    return q
