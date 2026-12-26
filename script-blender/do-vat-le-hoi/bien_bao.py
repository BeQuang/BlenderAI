"""Bộ biển báo giao thông theo QCVN 41: biển cấm, hiệu lệnh, nguy hiểm, chỉ dẫn, biển tên đường, biển giá xăng.

Chạy: python script-blender/do-vat-le-hoi/bien_bao.py [tên mẫu ...]
"""
from chung import *

DO, XANH, VANG_B, TRANG, DEN_B, KEM_B = "#b3201f", "#1c4d94", "#e2ae24", "#e9e9e4", "#17181a", "#a7aaa8"
MAT = .068  # mặt tôn của biển nằm trước tim cột chừng này


# ===== NÉT VẼ TRÊN MẶT BIỂN =====
def dan(k, P, z, c, chat="son"):
    """Dán một đa giác phẳng nhìn về +z (lõm cũng được)."""
    from mathutils.geometry import tessellate_polygon
    P = [tuple(map(float, p)) for p in P]
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) < 0:
        P = P[::-1]
    T = [list(t) for t in tessellate_polygon([[Vector((*p, 0)) for p in P]])]
    cheo = lambda a, b, d: (P[b][0] - P[a][0]) * (P[d][1] - P[a][1]) - (P[b][1] - P[a][1]) * (P[d][0] - P[a][0])
    with k.chat(chat):
        k.them([(*p, z) for p in P], [t if cheo(*t) > 0 else t[::-1] for t in T], c)


def net(k, P, w, z, c):
    """Nét vẽ dày qua các điểm, đầu và khớp tròn. w: bề dày, một số hoặc danh sách theo điểm."""
    w = np.broadcast_to(np.asarray(w, float), (len(P),)) / 2
    P = [np.array(p, float) for p in P]
    for a, b, r, s in zip(P, P[1:], w, w[1:]):
        n = np.array([a[1] - b[1], b[0] - a[0]]) / np.linalg.norm(b - a)
        dan(k, [a - n * r, b - n * s, b + n * s, a + n * r], z, c)
    for p, r in zip(P, w):
        dan(k, tron_phang(r, 14, *p), z, c)


def mui_ten(k, P, w, z, c, dau=2.6):
    """Mũi tên gấp khúc: thân dày w, đầu nhọn ở điểm cuối, góc vuông sắc cạnh."""
    P = [np.array(p, float) for p in P]
    d = [(b - a) / np.linalg.norm(b - a) for a, b in zip(P, P[1:])]
    v = lambda t: np.array([-t[1], t[0]])
    co = P[-1] - d[-1] * w * dau * .82
    trai, phai = [P[0] + v(d[0]) * w / 2], [P[0] - v(d[0]) * w / 2]
    for i in range(1, len(P) - 1):
        m = v(d[i - 1]) + v(d[i])
        m = m / (m @ v(d[i])) * w / 2
        trai.append(P[i] + m)
        phai.append(P[i] - m)
    n = v(d[-1])
    dan(k, [*phai, co - n * w / 2, co - n * w * dau / 2, P[-1], co + n * w * dau / 2, co + n * w / 2, *trai[::-1]], z, c)


def chu_bien(k, s, x, y, z, cao, c, rong=None, dam=.022, o="goc", chat="son"):
    """Chữ nét đậm căn giữa tại (x, y), có cả trong bản nhẹ. cao: chiều cao chữ hoa."""
    cv = bpy.data.curves.new("chu", "FONT")
    cv.body, cv.resolution_u, cv.align_x, cv.offset = s, 2, "CENTER", dam
    ob = bpy.data.objects.new("chu", cv)
    me = ob.to_mesh()
    V = np.array([v.co for v in me.vertices]) * cao / .73
    F = [list(p.vertices) for p in me.polygons]
    ob.to_mesh_clear()
    bpy.data.objects.remove(ob)
    bpy.data.curves.remove(cv)
    ngang = min(1, rong / np.ptp(V[:, 0])) if rong else 1
    V = np.c_[(V[:, 0] - (V[:, 0].max() + V[:, 0].min()) / 2) * ngang + x, V[:, 1] - cao / 2 + y, V[:, 2] * 0 + z]
    F = [f if np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]])[2] > 0 else f[::-1] for f in F]
    with k.o(o), k.chat(chat):
        k.them(V, F, c)


def tam_giac(canh, r, xuong=False, n=6):
    """Tam giác đều bo góc, tâm ở gốc; xuong: đỉnh chúc xuống."""
    R = canh / math.sqrt(3) - 2 * r
    s = -1 if xuong else 1
    P = []
    for i in range(3):
        a = math.pi / 2 + i * TAU / 3
        P += tron_phang(r, n, R * math.cos(a), R * math.sin(a), a - math.pi / 3, a + math.pi / 3)
    return [(s * x, s * y) for x, y in P]


# ===== CỘT VÀ TẤM BIỂN =====
def cot_bien(k, cao, r=.04, soc=.28):
    """Cột thép ống sơn khoanh trắng đỏ, chân đổ bê tông."""
    with k.chat("be-tong"):
        k.tien("#97948a", [(0, .15), (.03, .145), (.05, .12)], 18)
    with k.chat("son"):
        n = round(cao / soc)
        for i in range(n):
            tien_tho(k, (TRANG, DO)[(n - i) % 2], [(cao * i / n, r), (cao * (i + 1) / n, r)], 16)
        tien_tho(k, TRANG if n % 2 == 0 else DO, [(cao, r), (cao + .012, r * .8), (cao + .016, 0)], 16)
    with k.chat("kim-loai"):
        k.tien("#7d7f7e", [(.045, r * 1.35), (.075, r * 1.3), (.085, r * 1.02)], 16)


def kep(k, y, w, r=.04):
    """Gân tăng cứng nằm ngang ở lưng biển, đai ôm cột và bu lông."""
    with k.chat("kim-loai"):
        k.hop("#8d908f", 0, y, MAT - .018, w, .04, .026, vat=.003)
        tien_tho(k, "#7c7f7e", [(y - .016, r * 1.02), (y - .016, r * 1.12), (y + .016, r * 1.12), (y + .016, r * 1.02)], 16)
    with k.chat("kim-loai"), k.chi("gan"):
        for s in (-1, 1):
            k.hop("#8d908f", s * (r + .017), y, .012, .032, .032, .03, vat=.003)
            with k.tai(s * (r + .018), y, -.008, rx=math.pi / 2):
                k.tru("#63676a", 0, 0, 0, .0085, .0085, .012, 6)
            with k.tai(s * w * .4, y, MAT - .034, rx=math.pi / 2):
                k.tru("#63676a", 0, 0, 0, .009, .009, .01, 6)


def tam_bien(k, P, y, c, gan):
    """Tấm tôn cắt theo đa giác P, tâm ở cao độ y, mặt sơn màu c. gan: [(dy, bề rộng)] các gân lưng."""
    with k.tai(0, y):
        mieng(k, P, MAT - .005, .004, KEM_B, "kim-loai")
        dan(k, P, MAT, c)
    for dy, w in gan:
        kep(k, y + dy, w)


def bien_tron(k, nen, vien=DO, r=.4, day=.055, y=2.42):
    """Biển tròn; vien: màu viền, None thì không viền. Trả về z để vẽ hình."""
    cot_bien(k, y + r * .8)
    tam_bien(k, tron_phang(r, 48), y, TRANG, [(r * .5, r * 1.5), (-r * .5, r * 1.5)])
    with k.tai(0, y):
        dan(k, tron_phang(r * .985, 48), MAT + .002, vien or nen)
        if vien:
            dan(k, tron_phang(r - day, 48), MAT + .004, nen)
    return MAT + .006


def bien_tam_giac(k, xuong=False, canh=.9, day=.065):
    """Biển nguy hiểm nền vàng viền đỏ. Trả về (cao độ tâm, z để vẽ hình)."""
    y = 2.0 + canh / math.sqrt(3) * (.93 if xuong else .5)
    cot_bien(k, y + canh * (.2 if xuong else .4))
    tam_bien(k, tam_giac(canh, .04, xuong), y, TRANG, [(.17, .56), (-.1, .24)] if xuong else [(.14, .28), (-.17, .62)])
    with k.tai(0, y):
        dan(k, tam_giac(canh * .985, .036, xuong), MAT + .002, DO)
        dan(k, tam_giac(canh - 2 * math.sqrt(3) * day, .014, xuong), MAT + .004, VANG_B)
    return y, MAT + .006


def bien_vuong(k, w, h, c, y):
    """Biển chỉ dẫn nền xanh viền trắng mảnh. Trả về z để vẽ hình."""
    cot_bien(k, y + h * .42)
    tam_bien(k, bo_goc(w, h, .04), y, TRANG, [(h * .3, w * .86), (-h * .3, w * .86)])
    with k.tai(0, y):
        dan(k, bo_goc(w - .024, h - .024, .03), MAT + .002, c)
    return MAT + .004


def vach_cheo(k, r, w, z):
    """Vạch đỏ chéo từ trên trái xuống dưới phải."""
    a = np.array([-r, r]) / math.sqrt(2)
    n = np.array([1, 1]) / math.sqrt(2) * w / 2
    dan(k, [a - n, -a - n, -a + n, a + n], z, DO)


def nguoi_di(k, x, y, s, z, c=DEN_B):
    """Người đi bộ bước sang trái, cao 1 đơn vị nhân s, gót ở y."""
    q = lambda *P: [(x + a * s, y + b * s) for a, b in P]
    dan(k, tron_phang(.085 * s, 22, *q((-.035, .915))[0]), z, c)
    dan(k, q((-.1, .79), (.045, .8), (.1, .74), (.095, .46), (-.075, .46), (-.115, .72)), z, c)
    net(k, q((.03, .47), (.12, .25), (.245, .06), (.2, .035)), np.array([.125, .1, .07, .05]) * s, z, c)
    net(k, q((-.02, .47), (-.13, .27), (-.17, .04), (-.235, .03)), np.array([.125, .1, .07, .05]) * s, z, c)
    net(k, q((-.075, .755), (-.2, .6), (-.285, .5)), np.array([.075, .06, .045]) * s, z, c)
    net(k, q((.065, .745), (.17, .58), (.16, .43)), np.array([.075, .06, .045]) * s, z, c)


def tre_chay(k, x, y, s, z, gai=False, c=DEN_B):
    """Em nhỏ chạy sang trái, ngả người, một chân co phía sau. gai: tóc đuôi sam và váy."""
    q = lambda *P: [(x + a * s, y + b * s) for a, b in P]
    dan(k, tron_phang(.105 * s, 22, *q((-.13, .885))[0]), z, c)
    dan(k, q((-.18, .755), (-.04, .775), (.03, .7), (.09, .45), (-.08, .4), (-.17, .62)), z, c)
    net(k, q((-.04, .45), (-.2, .3), (-.2, .07), (-.29, .05)), np.array([.13, .1, .07, .055]) * s, z, c)
    net(k, q((.03, .47), (.13, .27), (.31, .27), (.34, .19)), np.array([.13, .1, .07, .055]) * s, z, c)
    net(k, q((-.13, .7), (-.27, .56), (-.39, .63)), np.array([.075, .06, .05]) * s, z, c)
    net(k, q((.0, .72), (.15, .62), (.25, .73)), np.array([.075, .06, .05]) * s, z, c)
    if gai:
        dan(k, q((-.12, .56), (.07, .58), (.23, .36), (-.17, .27)), z, c)
        net(k, q((-.04, .92), (.06, .93), (.13, .85)), np.array([.05, .06, .02]) * s, z, c)


# ===== BIỂN CẤM =====
@mau_vat("bien-cam-nguoc-chieu")
def _(k):
    """P.102: nền đỏ, vạch ngang trắng."""
    z = bien_tron(k, DO, None)
    with k.tai(0, 2.42):
        dan(k, bo_goc(.58, .135, .008, 3), z, TRANG)


@mau_vat("bien-cam-do-xe")
def _(k):
    """P.131a: nền xanh viền đỏ, một vạch chéo đỏ."""
    z = bien_tron(k, XANH, day=.07)
    with k.tai(0, 2.42):
        vach_cheo(k, .345, .065, z)


@mau_vat("bien-cam-re-trai")
def _(k):
    """P.123a: nền trắng viền đỏ, mũi tên rẽ trái màu đen gạch chéo đỏ."""
    z = bien_tron(k, TRANG)
    with k.tai(0, 2.42):
        mui_ten(k, [(.1, -.22), (.1, .075), (-.225, .075)], .075, z, DEN_B)
        vach_cheo(k, .35, .05, z + .002)


@mau_vat("bien-dung-lai")
def _(k):
    """R.122: bát giác đỏ viền trắng, chữ STOP."""
    y, R = 2.42, .4 / math.cos(math.pi / 8)
    P = tron_phang(R, 8, a0=math.pi / 8, a1=TAU + math.pi / 8)
    cot_bien(k, y + .32)
    tam_bien(k, P, y, TRANG, [(.2, .62), (-.2, .62)])
    with k.tai(0, y):
        dan(k, [(a * .945, b * .945) for a, b in P], MAT + .002, DO)
        chu_bien(k, "STOP", 0, 0, MAT + .004, .25, TRANG, .64)


@mau_vat("bien-toc-do-50")
def _(k):
    """P.127: tốc độ tối đa cho phép 50 km/h."""
    z = bien_tron(k, TRANG)
    with k.tai(0, 2.42):
        chu_bien(k, "50", 0, 0, z, .31, DEN_B, .5, dam=.035)


# ===== BIỂN NGUY HIỂM =====
@mau_vat("bien-nhuong-duong")
def _(k):
    """W.208: giao nhau với đường ưu tiên, tam giác chúc đỉnh xuống."""
    bien_tam_giac(k, xuong=True)


@mau_vat("bien-nguy-hiem-tre-em")
def _(k):
    """W.225: hai em nhỏ chạy qua đường."""
    y, z = bien_tam_giac(k)
    with k.tai(0, y):
        tre_chay(k, -.045, -.175, .39, z)
        tre_chay(k, .155, -.175, .27, z, gai=True)


@mau_vat("bien-duong-sat")
def _(k):
    """W.210: giao nhau với đường sắt có rào chắn."""
    y, z = bien_tam_giac(k)
    with k.tai(0, y - .015):
        for i in range(4):
            x = (i - 1.5) * .092
            dan(k, [(x - .021, -.145), (x + .021, -.145), (x + .021, .08), (x, .108), (x - .021, .08)], z, DEN_B)
        for v in (-.085, .025):
            dan(k, [(-.19, v - .019), (.19, v - .019), (.19, v + .019), (-.19, v + .019)], z, DEN_B)


@mau_vat("bien-giao-nhau")
def _(k):
    """W.205a: đường giao nhau cùng cấp, ngã tư."""
    y, z = bien_tam_giac(k)
    with k.tai(0, y - .01):
        a, b = .036, .155
        dan(k, [(-a, -b), (a, -b), (a, -a), (b, -a), (b, a), (a, a), (a, b), (-a, b), (-a, a), (-b, a), (-b, -a), (-a, -a)], z, DEN_B)


# ===== BIỂN HIỆU LỆNH, CHỈ DẪN =====
@mau_vat("bien-vong-xuyen")
def _(k):
    """R.303: nơi giao nhau chạy theo vòng xuyến, ba mũi tên trắng ngược chiều kim đồng hồ."""
    z = bien_tron(k, XANH, None)
    R, w = .215, .034
    with k.tai(0, 2.42):
        for i in range(3):
            a0 = math.pi / 2 + .3 + i * TAU / 3
            a1, a2 = a0 + 1.08, a0 + 1.62
            ngon = (R * .97 * math.cos(a2), R * .97 * math.sin(a2))
            canh = [((R + d) * math.cos(a1), (R + d) * math.sin(a1)) for d in (w * 2.35, -w * 2.35)]
            dan(k, [*tron_phang(R + w, 12, a0=a0, a1=a1), canh[0], ngon, canh[1], *tron_phang(R - w, 12, a0=a0, a1=a1)[::-1]], z, TRANG)


@mau_vat("bien-qua-duong")
def _(k):
    """I.423: đường người đi bộ sang ngang, người đi trên vạch trong tam giác trắng."""
    y = 2.4
    z = bien_vuong(k, .8, .8, XANH, y)
    with k.tai(0, y - .06):
        dan(k, tam_giac(.72, .012), z, TRANG)
        nguoi_di(k, .0, -.125, .36, z + .002)
        for i in range(5):  # vạch sang đường nhìn phối cảnh
            u = i - 2
            dan(k, [(u * .098 - .032, -.185), (u * .098 + .032, -.185), (u * .083 + .024, -.128), (u * .083 - .024, -.128)], z + .002, DEN_B)


@mau_vat("bien-cho-do-xe")
def _(k):
    """I.408: nơi đỗ xe, chữ P trắng nền xanh."""
    z = bien_vuong(k, .8, .8, XANH, 2.4)
    with k.tai(0, 2.4):
        chu_bien(k, "P", .01, 0, z, .52, TRANG, dam=.045)


@mau_vat("bien-chi-duong")
def _(k):
    """I.414: biển chỉ hướng đường cỡ lớn trên hai cột ống mạ kẽm, mép dưới cao 2,2 m."""
    W, H, y = 3.6, 1.9, 3.15
    with k.chat("be-tong"):
        for s in (-1, 1):
            k.hop("#97948a", s * 1.15, .06, 0, .5, .12, .5, vat=.02)
    with k.chat("kim-loai"):
        for s in (-1, 1):
            with k.tai(s * 1.15):
                k.hop("#83868a", 0, .13, 0, .3, .02, .3, vat=.004)
                k.tien("#a2a5a5", [(.13, .07), (H / 2 + y - .1, .07), (H / 2 + y - .09, .055)], 14)
                for a in range(4):  # gân chân cột
                    with k.tai(ry=a * TAU / 4 + .785), k.chi("gan"):
                        mieng(k, [(.06, .14), (.15, .14), (.06, .3)], -.005, .01, "#83868a", "kim-loai")
                        k.tru("#5c6063", .15, .15, 0, .013, .013, .03, 6)
        for v in (-.75, -.25, .25, .75):  # xà ngang sau biển
            k.hop("#8f9293", 0, y + v, .09, W * .96, .07, .045, vat=.004)
            with k.chi("gan"):
                for s in (-1, 1):
                    k.vanh("#6d7174", s * 1.15, y + v, 0, .074, .008)
    z = .125
    with k.tai(0, y):
        mieng(k, bo_goc(W, H, .07), .113, .01, KEM_B, "kim-loai")
        with k.chat("kim-loai"), k.chi("gan"):  # mí ghép ba tấm tôn ở lưng
            for s in (-1, 1):
                k.hop("#8f9293", s * .6, 0, .11, .03, H * .97, .008, vat=.002)
        dan(k, bo_goc(W, H, .07), z, XANH)
        for x0, x1, y0, y1 in ((-W / 2 + .05, W / 2 - .05, H / 2 - .085, H / 2 - .05), (-W / 2 + .05, W / 2 - .05, -H / 2 + .05, -H / 2 + .085),
                               (-W / 2 + .05, -W / 2 + .085, -H / 2 + .085, H / 2 - .085), (W / 2 - .085, W / 2 - .05, -H / 2 + .085, H / 2 - .085),
                               (-W / 2 + .085, W / 2 - .085, -.275, -.245), (-W / 2 + .085, W / 2 - .085, .405, .435)):
            dan(k, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z + .003, TRANG)
        with k.tai(0, .645):
            dan(k, bo_goc(.62, .27, .03), z + .003, TRANG)
            chu_bien(k, "QL.5", 0, 0, z + .006, .16, DEN_B)
        mui_ten(k, [(-1.0, .08), (-1.58, .08)], .1, z + .003, TRANG)
        chu_bien(k, "HÀ NỘI", -.18, .08, z + .003, .25, TRANG, 1.35)
        chu_bien(k, "25 km", 1.2, .08, z + .003, .21, TRANG, .75)
        mui_ten(k, [(1.0, -.57), (1.58, -.57)], .1, z + .003, TRANG)
        chu_bien(k, "HẢI PHÒNG", -.88, -.57, z + .003, .25, TRANG, 1.45)
        chu_bien(k, "80 km", .4, -.57, z + .003, .21, TRANG, .75)


@mau_vat("bien-ten-duong")
def _(k):
    """Biển tên đường ở góc phố: hai tấm xanh hai mặt vuông góc trên cột ống sơn xám."""
    with k.chat("be-tong"):
        k.tien("#97948a", [(0, .16), (.035, .155), (.055, .13)], 18)
    with k.chat("son"):
        tien_tho(k, "#8b9094", [(.05, .06), (.4, .06), (.42, .045), (2.72, .038)], 16)
        k.tien("#7a7f84", [(2.71, .044), (2.735, .046), (2.75, .03), (2.765, .03)], 14)
        k.cau("#7a7f84", 0, 2.8, 0, .042)
        k.vanh("#7a7f84", 0, .42, 0, .05, .008)
    for ten, ry, y in (("HOA PHƯỢNG", 0, 2.44), ("BẰNG LĂNG", -math.pi / 2, 2.44)):
        w, h, x = .82, .42, .47
        with k.tai(0, y, 0, ry=ry):
            with k.chat("kim-loai"):
                mieng(k, [(x + a, b) for a, b in bo_goc(w, h, .035)], -.007, .014, "#c4c7c6", "kim-loai")
                for v in (-.13, .13):
                    k.hop("#74797c", .06, v, 0, .07, .035, .03, vat=.003)
                    k.tien("#74797c", [(v - .018, .045), (v + .018, .045)], 14)
            for mat_ in (0, math.pi):
                with k.tai(x, 0, 0, ry=mat_):
                    dan(k, bo_goc(w - .02, h - .02, .028), .0085, TRANG)
                    dan(k, bo_goc(w - .05, h - .05, .018), .0105, XANH)
                    chu_bien(k, "ĐƯỜNG", 0, .095, .0125, .062, TRANG)
                    chu_bien(k, ten, 0, -.055, .0125, .11, TRANG, .7)
                    with k.chi("gan"), k.chat("kim-loai"):
                        for sx in (-1, 1):
                            for sy in (-1, 1):
                                k.cau("#8d9092", sx * .385, sy * .185, .011, .007, .007, .004, muc=1)


BAY_DOAN = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg"}


def so_led(k, s, x, y, z, h, c):
    """Dãy số đèn bảy đoạn căn giữa tại (x, y); dấu chấm chiếm nửa ô."""
    w, t = h * .52, h * .11
    rong = [w * (.45 if q == "." else 1.4) for q in s]
    x -= sum(rong) / 2
    for q, r in zip(s, rong):
        with k.o("sang"), k.tai(x + r / 2, y):
            if q == ".":
                dan(k, [(a, b - h / 2) for a, b in tron_phang(t * .65, 8)], z, c, "nhua")
            for d in BAY_DOAN.get(q, ""):
                cx, cy, dung = {"a": (0, .5, 0), "g": (0, 0, 0), "d": (0, -.5, 0), "b": (.5, .25, 1), "c": (.5, -.25, 1), "e": (-.5, -.25, 1), "f": (-.5, .25, 1)}[d]
                L = (h / 2 if dung else w) / 2 - t * .12
                P = [(-L, 0), (-L + t / 2, -t / 2), (L - t / 2, -t / 2), (L, 0), (L - t / 2, t / 2), (-L + t / 2, t / 2)]
                dan(k, [(cx * w + (-b if dung else a), cy * h + (a if dung else b)) for a, b in P], z, c, "nhua")
        x += r


@mau_vat("bien-tram-xang")
def _(k):
    """Trụ biển giá xăng dầu hai mặt, cao 4,6 m, số đèn đỏ."""
    W, D = 1.5, .32
    with k.chat("be-tong"):
        k.hop("#9b988e", 0, .09, 0, 2.0, .18, .85, vat=.03)
    with k.chat("son"):
        for s in (-1, 1):  # hai trụ vuông bọc nhôm
            k.hop("#8f9599", s * (W / 2 - .13), .62, 0, .16, .9, .2, vat=.015)
        k.hop("#d4d6d3", 0, 2.75, 0, W, 3.5, D, vat=.05)
        k.hop("#a62a22", 0, 4.02, 0, W + .06, .94, D + .05, vat=.05)
        k.hop("#1f4a80", 0, 1.13, 0, W + .06, .26, D + .05, vat=.04)
    for ry in (0, math.pi):
        with k.tai(ry=ry):
            z = D / 2 + .027
            with k.tai(0, 4.2):  # giọt xăng
                giot = [(0, .2)] + [(.1 * math.cos(a), -.03 + .1 * math.sin(a)) for a in np.linspace(.42, -math.pi - .42, 18)]
                dan(k, giot, z, "#e8c23a")
                dan(k, [(.066 * math.cos(a), -.03 + .066 * math.sin(a)) for a in np.linspace(-.1, -1.7, 8)] + [(.045 * math.cos(a), -.03 + .045 * math.sin(a)) for a in np.linspace(-1.7, -.1, 8)], z + .002, "#f4e6ae")
            chu_bien(k, "XĂNG DẦU", 0, 3.77, z, .19, TRANG, 1.3, o="den")
            chu_bien(k, "MỞ CỬA 24/24", 0, 1.13, z, .095, TRANG, 1.2, o="den")
            for i, (ten, gia, c) in enumerate((("RON 95-III", "20.150", "#2f6f45"), ("E5 RON 92", "19.480", "#2f5f96"), ("DẦU DO", "17.860", "#8a6a26"))):
                with k.tai(0, 3.18 - i * .69, D / 2):
                    with k.chat("son"):
                        k.hop("#5d6266", 0, 0, .0, W - .12, .62, .03, vat=.008)
                        k.hop(c, 0, .2, .012, W - .17, .17, .02, vat=.004)
                    with k.chat("nhua"):
                        k.hop("#151719", 0, -.1, .012, W - .17, .36, .02, vat=.004)
                    chu_bien(k, ten, -.28 if len(ten) > 7 else -.36, .2, .0245, .085, TRANG)
                    chu_bien(k, "đ/lít", .5, .195, .0245, .07, TRANG)
                    so_led(k, gia, 0, -.1, .0245, .23, "#e8361f")


chay("dl-bien-bao")
