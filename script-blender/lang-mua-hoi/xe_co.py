"""Xe cộ, thuyền, máy bay lái được. Mũi xe hướng +z, bánh xe là mô hình riêng để game quay. Xuất xe-co.glb.

Ô `mau` là màu sơn, `den` là đèn pha và kính sáng ban đêm.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nhe import *
from xe_co_khuon import *
from xe_that import *
from pho_that import chu

CROM = "#c9d2d8"

don_canh()
mac_dinh(nau="go-tron", xam="kim-loai", be="go-tron")

# than: (z, nửa rộng, đáy, mặt trên). kinh: khoang kính.
xe("xe-con", [(-2.1, .72, .42, .86), (-1.9, .86, .34, .98), (-.9, .92, .3, 1.0), (.8, .92, .3, .98), (1.75, .86, .32, .84), (2.1, .7, .4, .7)],
   [(-1.75, .66, .9, 1.02), (-1.15, .76, .9, 1.46), (-.1, .79, .9, 1.55), (.45, .77, .9, 1.48), (1.15, .7, .88, 1.0)], .9)
xe("xe-the-thao", [(-2.15, .8, .42, .92), (-1.5, .98, .3, .96), (0, .97, .26, .86), (1.3, .96, .26, .78), (2.0, .82, .28, .6), (2.25, .5, .32, .48)],
   [(-1.7, .55, .84, .98), (-.7, .72, .82, 1.24), (.0, .74, .8, 1.28), (1.05, .62, .74, .84)], .95, den=(.66, .58), z0=-2.15, z1=2.2,
   them=lambda k: (hop_nhe(k, DEN, 0, 1.18, -1.98, 1.7, .06, .36, day=True), [hop_nhe(k, DEN, s * .6, 1.03, -1.95, .06, .3, .16) for s in (1, -1)], hop_nhe(k, "#ffffff", 0, .885, .9, .3, .01, 1.7, rx=.09)))


def jeep(k):
    k.vanh(DEN, 0, .95, -2.12, .32, .13, rx=math.pi / 2, canh=14, ngang=6)
    for x in (-.5, .5):
        hop_nhe(k, DEN, x, 1.93, -.4, .06, .06, 1.9, day=True)
    for z in (-1.2, .4):
        hop_nhe(k, DEN, 0, 1.97, z, 1.5, .06, .06, day=True)
    hop_nhe(k, "#c98f4e", 0, 2.1, -.5, 1.0, .24, 1.0, day=True)


xe("xe-jeep", [(-1.95, .86, .5, 1.16), (-1.5, .95, .46, 1.2), (.7, .95, .46, 1.18), (1.6, .9, .48, 1.1), (1.95, .82, .54, 1.0)],
   [(-1.8, .84, 1.1, 1.8), (-1.6, .86, 1.1, 1.86), (.3, .86, 1.1, 1.86), (.75, .8, 1.1, 1.2)], .93, den=(.64, .86), z0=-1.95, z1=1.95, them=jeep, bong=.42)


k = Xe("xe-cong-an")
def soc_xanh(v):
    soc(v, [[(-2.0, .66), (-2.0, .52), (1.9, .52), (1.86, .66)]], "#1d4f9e")
    soc(v, [[(-2.0, .69), (-2.0, .672), (1.86, .672), (1.86, .69)]], "#d8b23a")
sedan(k, soc_xanh)
k.mau_san = {"mau": "#eceeec"}
den_uu_tien(k, 1.70, -.35, 1.14)
with k.chat("nhua"):
    for s in (1, -1):
        k.hop("#1d1f22", s * .50, 1.53, -.35, .05, .16, .1, vat=.008)
for s in (1, -1):
    chu(k, "CẢNH SÁT", s * .921, .59, -.2, .085, "#f4f4ef", ry=s * math.pi / 2, o="goc", chat="son")
hoan(k)

k = Khoi("bien-taxi")  # mào taxi: hộp mica vàng trên đế nhựa
with k.chat("nhua"):
    k.hop("#1d1f22", 0, 1.582, -.2, .60, .03, .20, vat=.008)
with k.o("den"), k.chat("kinh"):
    k.them(*vo_doc([(-.31, .24, 1.60, 1.76, 4), (-.27, .30, 1.595, 1.785, 5), (-.13, .30, 1.595, 1.785, 5), (-.09, .24, 1.60, 1.76, 4)], 16, 2), "#f2b521")
for q in (0, 1):
    chu(k, "TAXI", 0, 1.69, -.085 if q == 0 else -.315, .095, "#1b1c1e", rong=.40, ry=q * math.pi, o="goc", chat="nhua")
k.xong(dam=0)

k = Khoi("xe-tai")
with k.o("mau"):
    vo(k, "#ffffff", [(1.2, 1.0, .5, 2.2), (1.5, 1.05, .45, 2.35), (2.5, 1.05, .45, 2.3), (2.95, .98, .5, 1.5), (3.05, .9, .5, 1.3)], 6, 24)
vo(k, KIN, [(1.75, 1.07, 1.45, 2.05), (2.45, 1.065, 1.45, 2.05)], 8, 12)
vo(k, KIN, [(2.5, .92, 1.45, 2.12), (2.86, .9, 1.42, 1.72)], 6, 12)
hop_nhe(k, DEN, 0, .55, -.9, 1.0, .24, 6, day=True)
hop_nhe(k, "#a8713d", 0, .84, -1.0, 2.2, .14, 4.3, day=True)
for s in (1, -1):
    for y in (1.12, 1.5):
        hop_nhe(k, "#2f7f79", s * 1.08, y, -1.0, .06, .28, 4.3, day=True)
    for z in (-3, -1.6, -.2, 1.0):
        hop_nhe(k, "#235f5a", s * 1.08, 1.25, z, .1, .9, .1)
for y in (1.12, 1.5):
    hop_nhe(k, "#2f7f79", 0, y, -3.12, 2.2, .28, .06, day=True)
for i in range(7):
    hop_nhe(k, ("#c98f4e", "#d9b04a", "#8fae4a")[i % 3], -.55 + (i % 2) * 1.05, 1.25 + (i // 4) * .7, -2.5 + (i % 4) * 1.0, .9, .7, .85, lech=.1)
den_pha(k, .75, .8, 3.02)
den_pha(k, .85, .7, -3.13, sau=True)
hop_nhe(k, CROM, 0, .52, 3.05, 2, .16, .14, day=True)
bien_so(k, .75, 3.1)
hoan(k)

k = Khoi("xe-buyt")
with k.o("mau"):
    vo(k, "#ffffff", [(-4.4, 1.12, .55, 2.75), (-4.2, 1.2, .42, 2.95), (4.0, 1.2, .42, 2.95), (4.4, 1.12, .5, 2.7)], 9, 24)
hop_nhe(k, "#f7f2e6", 0, 1.1, 0, 2.43, .24, 8.2, day=True)
for s in (1, -1):
    for i in range(7):
        with k.o("den"):
            tam(k, "#5f8296", s * 1.215, 1.95, -3.4 + i * 1.12, .98, .95, s * math.pi / 2)
    hop_nhe(k, DEN, s * 1.21, 1.45, 3.7, .02, 1.9, .7, day=True) if s > 0 else None
with k.o("den"):
    tam(k, "#5f8296", 0, 1.95, 4.42, 2, 1.1)
    tam(k, "#ffcf3f", 0, 2.68, 4.42, 1.6, .22)
tam(k, "#33454f", 0, 2, -4.42, 1.9, .9, math.pi)
den_pha(k, .85, .85, 4.4)
den_pha(k, .9, .95, -4.41, sau=True)
hop_nhe(k, DEN, 0, .5, 4.42, 2.2, .18, .1, day=True)
hop_nhe(k, "#dfe3e2", 0, 3.05, -1, 1.4, .25, 2.2)
hoan(k)

# ===== XE HAI, BA BÁNH =====
k = Khoi("xe-tay-ga")
with k.o("mau"):
    k.nan([((0, .62, -.5), (.18, .2, .42), 0, "#ffffff"), ((0, .72, -.75), (.13, .1, .25), 0, "#ffffff"), ((0, .7, .5), (.2, .34, .08), .0, "#ffffff"), ((0, 1.02, .44), (.15, .12, .11), 0, "#ffffff"), ((0, .36, .05), (.18, .06, .42), 0, "#ffffff"), ((0, .52, .7), (.1, .08, .22), 0, "#ffffff")], .04, 4, .4)
k.nan([((0, .84, -.52), (.16, .06, .34), 0, "#6b3a26"), ((0, .85, -.2), (.13, .05, .16), 0, "#6b3a26")], .035, 3, .5)
k.ong(DEN, [(-.34, 1.14, .28), (-.18, 1.16, .4), (.18, 1.16, .4), (.34, 1.14, .28)], .025, 5)
with k.o("den"):
    k.cau("#fff6d8", 0, 1.04, .54, .09, .08, .04, 1)
    k.cau("#ff4a3a", 0, .7, -.98, .09, .05, .03, 1)
for z in (-.62, .66):
    k.vanh(DEN, 0, .28, z, .21, .075, rz=math.pi / 2, canh=16, ngang=6)
    k.cau(CROM, 0, .28, z, .05, .14, .14, 1)
hoan(k)


def vanh_xe_dap(k, x, y, z, r, nan=18):
    """Bánh xe đạp: lốp mảnh, niềng thép, căm đan chéo, đùm."""
    with k.chat("cao-su"):
        k.vanh(CAO_SU, x, y, z, r, .021, rz=math.pi / 2, canh=28, ngang=5)
    with k.chat("thep"):
        k.vanh(CROM, x, y, z, r - .026, .013, rz=math.pi / 2, canh=28, ngang=4)
        k.ong("#9aa0a3", [(x - .05, y, z), (x + .05, y, z)], .022, 8)
        with k.chi("gan"):
            for i in range(nan):
                a = i * TAU / nan
                b = a + (.35 if i % 2 else -.35)
                k.ong("#aeb4b7", [(x + (.035 if i % 4 < 2 else -.035), y + math.sin(b) * .022, z + math.cos(b) * .022), (x, y + math.sin(a) * (r - .03), z + math.cos(a) * (r - .03))], .0028, 3)


def chan_bun(k, x, y, z, r, a0, a1, w=.075, c="#ffffff", o="mau"):
    a = np.linspace(a0, a1, 12)
    V = [(x + e * w / 2, y + math.sin(q) * (r + d), z + math.cos(q) * (r + d)) for q in a for e, d in ((-1, -.012), (-.6, .012), (.6, .012), (1, -.012))]
    F = [[4 * i + j, 4 * i + j + 1, 4 * i + j + 5, 4 * i + j + 4] for i in range(11) for j in range(3)]
    with k.o(o), k.chat("men"):
        k.them(V, [f[::-1] for f in F], c).them(V, F, "#8a8a88")


k = Khoi("xich-lo")  # khách ngồi trước, người đạp ngồi cao phía sau
for x in (-.55, .55):
    vanh_xe_dap(k, x, .40, .75, .375)
    chan_bun(k, x, .40, .75, .43, .25, 2.9)
vanh_xe_dap(k, 0, .40, -1.0, .375)
chan_bun(k, 0, .40, -1.0, .43, .5, 3.0)
with k.o("mau"), k.chat("men"):  # khung ống sơn
    k.ong("#ffffff", [(-.55, .40, .75), (.55, .40, .75)], .02, 7)
    for s in (1, -1):
        k.ong("#ffffff", [(s * .43, .40, .75), (s * .43, .50, 1.05), (s * .40, .30, 1.32)], .017, 6)
        k.ong("#ffffff", [(s * .43, .42, .75), (s * .43, .52, .15), (s * .20, .52, -.12), (0, .50, -.22)], .02, 7)
        k.ong("#ffffff", [(s * .035, .40, -1.0), (s * .045, .62, -.74), (0, .88, -.64)], .013, 6)
        k.ong("#ffffff", [(s * .035, .40, -1.0), (s * .03, .36, -.55)], .013, 6)
    k.ong("#ffffff", [(0, .50, -.22), (0, .34, -.52), (0, .62, -.60), (0, 1.0, -.72)], .022, 8)
    k.ong("#ffffff", [(0, .50, -.22), (0, .80, -.10), (0, 1.04, -.02)], .022, 8)
    # thùng ghế: hông, đáy, lưng
    k.hop("#ffffff", 0, .55, .52, .86, .03, .80, vat=.008)
    for s in (1, -1):
        P = [(.10, .56), (.94, .56), (.96, .72), (.80, .88), (.40, .92), (.20, 1.30), (.05, 1.30)]
        P = bo_goc(P, .06)
        n = len(P)
        V = [(s * (.43 + e), y, z) for e in (0, .025) for z, y in P]
        F = [list(range(n)), [n + i for i in range(n)][::-1]] + [[(i + 1) % n, i, n + i, n + (i + 1) % n] for i in range(n)]
        k.them(V, F if s > 0 else [f[::-1] for f in F], "#ffffff")
    k.hop("#ffffff", 0, .94, .10, .86, .74, .025, rx=-.12, vat=.008)
with k.chat("thep"):
    for s in (1, -1):  # tay vịn uốn, nẹp sáng
        k.ong(CROM, [(s * .455, .74, .98), (s * .455, .90, .86), (s * .455, .955, .55), (s * .455, .955, .28)], .012, 6)
    k.ong(CROM, [(-.36, 1.05, .02), (-.30, 1.12, -.02), (.30, 1.12, -.02), (.36, 1.05, .02)], .015, 7)
    k.ong(CROM, [(0, .34, -.52), (.10, .34, -.52)], .012, 6).ong(CROM, [(.075, .34, -.52), (.10, .48, -.46), (.16, .48, -.46)], .012, 5).ong(CROM, [(-.075, .34, -.52), (-.10, .20, -.58), (-.16, .20, -.58)], .012, 5)
    k.vanh("#8b9194", .06, .34, -.52, .085, .008, rz=math.pi / 2, canh=18, ngang=4)
with k.chat("cao-su"):
    k.ong("#2a2724", [(.06, .425, -.52), (.055, .43, -1.0)], .006, 4).ong("#2a2724", [(.06, .255, -.52), (.055, .37, -1.0)], .006, 4)
    for s in (1, -1):
        k.ong(CAO_SU, [(s * .30, 1.12, -.02), (s * .40, 1.02, .015)], .02, 7)
        k.hop(CAO_SU, s * .15, .34 + s * .14, -.52 + s * .06, .09, .022, .08, vat=.004)
with k.chat("da"):  # nệm da khâu múi, yên
    for i in range(5):
        k.cau("#7e2a22", -.32 + i * .16, .635, .56, .085, .058, .37, 2)
        k.cau("#7e2a22", -.32 + i * .16, .97, .175, .085, .30, .05, 2, xoay_=(-.12, 0, 0))
    k.nan([((0, 1.05, -.80), (.115, .04, .10), 0, "#3a2820"), ((0, 1.05, -.67), (.05, .035, .14), 0, "#3a2820")], .022, 3, .5)
with k.chat("go-tron"):
    for i in range(5):
        k.hop("#7a5232", 0, .315 + i * .001, 1.10 + i * .075, .78, .018, .066, vat=.004)
# mui xếp bằng bạt có gọng
a = np.linspace(-.42, 1.32, 9)
MX = [(.93 + math.cos(q) * .86, .33 + math.sin(q) * .74) for q in a]
V, C = [], []
for i, (y, z) in enumerate(MX):
    for x in np.linspace(-1, 1, 7):
        V.append((x * .475, y - .05 * x ** 4 - (.0 if i % 2 == 0 else .018), z)), C.append(mau("#ffffff") * (1 if i % 2 == 0 else .9))
F = [[7 * i + j, 7 * i + 7 + j, 7 * i + 8 + j, 7 * i + 1 + j] for i in range(8) for j in range(6)]
with k.o("mau"), k.chat("vai"):
    k.them(V, F, np.array(C)).them([(x, y - .006, z) for x, y, z in V], [f[::-1] for f in F], np.array(C) * .6)
    for s in (1, -1):  # hông mui
        P = [(s * .475, y - .05, z) for y, z in MX[:6]] + [(s * .465, .98, .26)]
        F = [[6, i, i + 1] for i in range(5)]
        k.them(P, F if s < 0 else [f[::-1] for f in F], "#e4e4e0").them([(x - s * .006, y, z) for x, y, z in P], F if s > 0 else [f[::-1] for f in F], "#8d8d88")
with k.chat("thep"):
    for i in (0, 2, 4, 6, 8):
        y, z = MX[i]
        k.ong("#8b9194", [(-.46, .95, .30), (-.462, y - .075, z), (0, y - .02, z), (.462, y - .075, z), (.46, .95, .30)], .008, 4)
k.mau_san = {"mau": "#2f6b52"}
hoan(k)

k = Xe("xe-lam")  # Lambro ba bánh: buồng lái mũi tròn, thùng ghế dọc, mui bạt
v = Vo(*vo_xe([(.40, .38, 1.32, .52, 3.4), (.52, .33, 1.44, .60, 3.2), (.85, .32, 1.475, .635, 3), (1.08, .32, 1.43, .635, 3), (1.45, .34, 1.20, .60, 3.2), (1.74, .37, 1.06, .56, 3.4), (1.83, .44, .94, .46, 3.4)], K=22, oc=.3))
for s in (1, -1):  # kính gió hai mảnh, đèn xi nhan
    v.cat("z+", bo_goc(vong_guong([(.025, 1.17), (.47, 1.17), (.43, 1.64), (.025, 1.67)], s)[::s], .05), KINH_XE, chat="kinh", sau=.01)
    v.cat("z+", tron_dg(s * .44, .72, .045, 12), "#f0912a", o="den", chat="kinh", sau=-.012)
v.cat("x", bo_goc([(.46, 1.16), (.94, 1.16), (.90, 1.64), (.46, 1.68)], .05), "#15191b", chat="kinh", sau=.03)
khe(v, "x", bo_goc([(.42, .50), (.93, .50), (1.0, 1.10), (.93, 1.70), (.42, 1.73)], .05))
v.cat("z+", tron_dg(0, .34, .21, 16), None, gioi=lambda T: T[:, 1] < .56)
for y in (.62, .655, .69):
    v.cat("z+", dg_hop(-.20, y, .20, y + .018, .006), "#151617", chat="nhua", sau=.008)
v.cat("x", [(.34, .80), (1.6, .80), (1.6, .835), (.34, .835)], "#d9d6cb", chat="men")
v.cat("z+", [(-.6, .80), (.6, .80), (.6, .835), (-.6, .835)], "#d9d6cb", chat="men")
v.ve(k)
den_tron(k, 0, .98, 1.455, .105)
chan_bun(k, 0, .28, 1.25, .33, .3, 2.6, .20)
with k.o("mau"), k.chat("men"):  # thùng sau: thành tôn dập gân, sàn
    k.hop("#ffffff", 0, .56, -.70, 1.36, .05, 2.05, vat=.008)
    for s in (1, -1):
        k.hop("#ffffff", s * .70, .82, -.70, .03, .52, 2.05, vat=.008)
        for i in range(6):
            k.hop("#ffffff", s * .722, .80, -1.60 + i * .36, .02, .42, .05, vat=.006)
    k.hop("#ffffff", 0, .90, .31, 1.36, .68, .03, vat=.008)
with k.chat("nhua"):
    for s in (1, -1):
        k.hop(NHUA_DEN, s * .60, .36, -1.0, .16, .08, .9)
        k.hop(NHUA_DEN, s * .655, .30, -1.42, .20, .30, .012, vat=.003)  # chắn bùn
with k.chat("kim-loai"):
    k.hop("#3a3c3e", 0, .48, -.6, .5, .12, 2.1).ong("#3a3c3e", [(-.62, .28, -1.0), (.62, .28, -1.0)], .035, 8)
    k.hop("#6d7072", 0, .36, -1.92 + .12, .8, .025, .20, vat=.005)  # bậc lên
with k.chat("thep"):
    for s in (1, -1):
        for z in (-1.68, -.68, .30):
            k.ong(CROM, [(s * .69, .9, z), (s * .69, 1.80, z)], .014, 7)
        k.ong(CROM, [(s * .69, 1.34, -1.68), (s * .69, 1.34, .30)], .012, 6)
        k.ong(CROM, [(s * .62, 1.18, .98), (s * .74, 1.24, 1.02)], .008, 5).cau("#9fb0b8", s * .745, 1.28, 1.02, .022, .065, .05, 1)
    k.ong(CROM, [(-.34, 1.68, -1.7), (-.34, 1.68, .2)], .011, 5).ong(CROM, [(.34, 1.68, -1.7), (.34, 1.68, .2)], .011, 5)
with k.chat("da"):
    for s in (1, -1):
        k.hop("#6b2f25", s * .50, 1.0, -.72, .33, .09, 1.95, vat=.03).hop("#6b2f25", s * .655, 1.20, -.72, .045, .24, 1.95, vat=.02)
with k.chat("kim-loai"):
    for s in (1, -1):
        for z in (-1.6, -.7, .2):
            k.hop("#4a4c4e", s * .42, .77, z, .03, .38, .03)
# mui bạt cong, vạt rủ hai bên
V, C = [], []
for i in range(7):
    z = -1.75 + i * 2.13 / 6
    for x, y in ((-.755, 1.70), (-.745, 1.81), (-.55, 1.885), (0, 1.94), (.55, 1.885), (.745, 1.81), (.755, 1.70)):
        V.append((x, y - (.012 if i % 2 else 0), z))
F = [[7 * i + j, 7 * i + 7 + j, 7 * i + 8 + j, 7 * i + 1 + j] for i in range(6) for j in range(6)]
with k.o("mau"), k.chat("vai"):
    k.them(V, F, "#f2f2ee").them([(x * .99, y - .008, z) for x, y, z in V], [f[::-1] for f in F], "#8f8f8a")
with k.chat("cao-su"):
    for x, z in ((0, 1.25), (.64, -1.0), (-.64, -1.0)):
        k.vanh(CAO_SU, x, .28, z, .222, .062, rz=math.pi / 2, canh=22, ngang=7)
with k.chat("thep"):
    for x, z in ((0, 1.25), (.64, -1.0), (-.64, -1.0)):
        for s in (1, -1):
            with k.tai(x, .28, z, rz=-math.pi / 2 * s):
                k.tien("#c3c7c8", [(.045, .165), (.035, .14), (.018, .10), (.05, .055), (.055, .001)], 9, dau=False)
with k.o("den"), k.chat("kinh"):
    for s in (1, -1):
        k.hop("#a81712", s * .62, .70, -1.735, .10, .07, .03, vat=.01)
k.hop("#e9e9e4", 0, .60, -1.74, .32, .16, .01, vat=.002)
chu(k, "KHÁCH", 0, 1.80, -1.755, .06, "#8a2a20", ry=math.pi, o="goc", chat="son")
k.mau_san = {"mau": "#3c7aa0"}
hoan(k)

# ===== BÁNH XE =====
k = Khoi("banh-xe")
lop(k, .36, .2, .66, 5)
k.xong(ao=.3, dam=.4, tia=8, dat=False)
k = Khoi("banh-to")
lop(k, .48, .3, .60, thep=True)
k.xong(ao=.3, dam=.4, tia=8, dat=False)


# ===== THUYỀN =====
def long_thuyen(k, tram, day=.05, ngoai="#ffffff", trong="#a07a50", o="mau", chat="men", chat2="go-tron", K=9, vien="#7a5638", son_day=None, muc=0.0):
    """Lòng thuyền hở: vỏ ngoài, vỏ trong, be gỗ. tram: (z, nửa rộng, y đáy, y mép, độ vuông). son_day: màu sơn dưới mức nước."""
    T = cong(np.array(tram, float), 3)
    a = np.linspace(0, math.pi, K * 2 - 1)

    def mat(lui):
        V = []
        for z, w, y0, y1, n in T:
            w1, y2 = max(.012, w - lui), min(y1 - .02, y0 + lui) if lui else y0
            x = -np.sign(np.cos(a)) * np.abs(np.cos(a)) ** (2 / n) * w1
            y = y1 - np.abs(np.sin(a)) ** (2 / n) * (y1 - y2)
            V.append(np.stack([x, y, np.full(len(a), z)], 1))
        return np.concatenate(V)
    L = len(a)
    F = [[i * L + j, i * L + j + 1, (i + 1) * L + j + 1, (i + 1) * L + j] for i in range(len(T) - 1) for j in range(L - 1)]
    A, B = mat(0), mat(day)
    C = np.array([mau(son_day if son_day and p[1] < muc else ngoai) for p in A])
    with k.o(o), k.chat(chat, huong="z" if chat.startswith("go") else None):
        k.them(A, [f[::-1] for f in F] if T[0, 0] > T[-1, 0] else F, C)
    with k.chat(chat2, huong="z"):
        k.them(B, F if T[0, 0] > T[-1, 0] else [f[::-1] for f in F], trong)
        for s in (0, L - 1):
            P = (A.reshape(-1, L, 3)[:, s] + B.reshape(-1, L, 3)[:, s]) / 2
            k.ong(vien, [tuple(p + (0, .008, 0)) for p in P[::2]] + ([tuple(P[-1])] if len(P) % 2 == 0 else []), day * .75, 6)
    for g, sau_ in ((0, False), (len(T) - 1, True)):  # bịt hai đầu
        P = A.reshape(-1, L, 3)[g]
        f = list(range(L))
        with k.o(o), k.chat(chat, huong="x" if chat.startswith("go") else None):
            k.them(P, [f if sau_ == (T[0, 0] < T[-1, 0]) else f[::-1]], C[g * L:g * L + L])
        with k.chat(chat2, huong="x"):
            k.them(P * (1, 1, .996), [f[::-1] if sau_ == (T[0, 0] < T[-1, 0]) else f], trong)
    q = T
    return lambda z: (float(np.interp(z, q[:, 0], q[:, 1])), float(np.interp(z, q[:, 0], q[:, 2])), float(np.interp(z, q[:, 0], q[:, 3])))


k = Xe("ca-no")  # ca nô vỏ composite, buồng lái hở, máy ngoài
B = long_thuyen(k, [(-2.6, .96, -.24, .66, 3.2), (-1, 1.05, -.36, .70, 2.7), (.8, 1.0, -.37, .80, 2.3), (2.1, .66, -.16, .96, 2.0), (2.8, .27, .22, 1.07, 1.9), (3.1, .03, .72, 1.12, 1.8)], .13, trong="#e6e4dc", chat2="men", vien="#dfe1df")
with k.chat("men"):
    k.hop("#e9e7df", 0, .22, -1.0, 1.72, .06, 3.1)
    k.hop("#e9e7df", 0, .45, -2.55, 1.84, .56, .10, vat=.03)
    # boong mũi vồng
    zs = np.linspace(.75, 3.02, 8)
    V = [(x * (B(z)[0] - .03), B(z)[2] + .06 * (1 - x * x) + .0, z) for z in zs for x in np.linspace(-1, 1, 7)]
    k.them(V, [[7 * i + j, 7 * i + 7 + j, 7 * i + 8 + j, 7 * i + 1 + j] for i in range(7) for j in range(6)], "#eceae3")
    k.hop("#dcd9cf", 0, .56, .72, 1.76, .60, .08, vat=.02)
    k.hop("#3a4348", -.42, .90, .62, .62, .20, .22, rx=-.4, vat=.03)
with k.chat("go-tron", huong="z"):
    for i in range(8):
        k.hop("#96704a", -.63 + i * .18, .255, -.95, .165, .018, 2.9, vat=.003)
with k.chat("nhua"):  # hai ghế lái, băng sau
    for x in (-.42, .42):
        k.hop("#efe6d2", x, .66, -.35, .52, .16, .50, vat=.05).hop("#efe6d2", x, .98, -.62, .52, .54, .13, rx=-.16, vat=.05).hop("#8a4b33", x, .98, -.565, .30, .44, .06, rx=-.16, vat=.025)
    k.hop("#efe6d2", 0, .55, -2.0, 1.56, .16, .55, vat=.05).hop("#efe6d2", 0, .82, -2.34, 1.56, .42, .13, rx=-.12, vat=.05)
with k.chat("men"):
    for x in (-.42, .42):
        k.tru("#c9c9c4", x, .42, -.35, .10, .16, .36, 10)
    k.hop("#dcd9cf", 0, .36, -2.0, 1.5, .24, .50)
with k.chat("kinh"):  # kính chắn gió ba mảnh
    V = [(-.88, .88, .55), (-.62, .96, 1.18), (.62, .96, 1.18), (.88, .88, .55), (-.76, 1.27, .30), (-.52, 1.36, .84), (.52, 1.36, .84), (.76, 1.27, .30)]
    F = [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6]]
    k.them(V, F, "#5f7884").them(V, [f[::-1] for f in F], "#4d646f")
with k.chat("thep"):
    k.ong(CROM, [V[4], V[5], V[6], V[7]], .014, 5)
    for i in (1, 2):
        k.ong(CROM, [V[i], V[i + 4]], .012, 5)
    k.vanh("#26292b", -.42, 1.0, .44, .16, .016, rx=1.1, canh=18, ngang=5)
    for s in (1, -1):  # lan can mũi
        P = [(s * (B(z)[0] - .06), B(z)[2] + .22, z) for z in (1.2, 1.7, 2.2, 2.65)] + [(0, 1.32, 2.95)]
        k.ong(CROM, [(P[0][0], P[0][1] - .22, 1.1)] + P, .013, 6)
        for p in P[1:4]:
            k.ong(CROM, [(p[0], p[1] - .2, p[2]), p], .010, 5)
        k.ong(CROM, [(s * .82, .72, -2.45), (s * .82, .80, -2.38), (s * .82, .72, -2.28)], .012, 5)
with k.o("mau"), k.chat("men"):  # nắp máy đuôi
    k.nan([((0, 1.02, -2.80), (.21, .20, .22), 0, "#ffffff"), ((0, .90, -2.84), (.19, .18, .20), 0, "#ffffff")], .04, 4, .35)
with k.chat("nhua"):
    k.hop("#202326", 0, .46, -2.82, .17, .62, .26, vat=.04).hop("#202326", 0, .02, -2.84, .10, .40, .20, vat=.03).hop("#202326", 0, .10, -2.90, .24, .025, .34)
    k.cau("#202326", 0, -.13, -2.86, .07, .07, .19, 2)
with k.o("den"), k.chat("kinh"):
    k.cau("#c22a20", -.10, 1.13, 2.72, .035, muc=1).cau("#2a9a4a", .10, 1.13, 2.72, .035, muc=1)
k.mau_san = {"mau": "#b03a2e"}
hoan(k, dat=False)

k = Khoi("ghe-ba-la")  # ghe tam bản gỗ
B = long_thuyen(k, [(-3, .20, .42, .76, 2.6), (-2.2, .60, .02, .60, 2.8), (0, .92, -.20, .48, 3.0), (2.1, .62, 0, .61, 2.8), (3.1, .16, .48, .86, 2.6)], .045, "#7d5a3c", "#93704c", "goc", "go", vien="#5a3f2a", son_day="#463426", muc=.0)
with k.chat("go-tron"):
    for z in (-1.9, -1.1, -.3, .5, 1.3, 2.0):  # cong ghe
        w, y0, y1 = B(z)
        k.ong("#6a4a30", [(-w + .05, y1 - .03, z), (-w * .86, y0 + .22, z), (-w * .5, y0 + .07, z), (w * .5, y0 + .07, z), (w * .86, y0 + .22, z), (w - .05, y1 - .03, z)], .028, 4)
with k.chat("go-tron", huong="z"):  # sạp giữa ghép ván, sàn mũi lái
    for i in range(6):
        k.hop("#a5835c", -.50 + i * .2, .02, 0, .185, .025, 2.9, vat=.004, lech=.08)
with k.chat("go-tron", huong="x"):
    for z, n in ((-2.75, 1), (2.75, 1)):
        for i in range(5):
            zz = z - n * z / abs(z) * i * .16
            w, _, y1 = B(zz)
            k.hop("#8f6c47", 0, y1 - .02, zz, w * 1.9, .03, .15, vat=.004, lech=.08)
    for z in (-1.4, 0, 1.3):
        w, _, y1 = B(z)
        k.hop("#9a764f", 0, y1 - .05, z, w * 1.92, .035, .24, vat=.006)
with k.chat("son"):  # mắt ghe vẽ hai bên mũi
    for s in (1, -1):
        w = B(2.55)[0]
        with k.tai(s * (w + .025), .56, 2.5, ry=s * (math.pi / 2 - .44), rz=0):
            for r, c, z in ((1, "#e8e2d2", .0), (.58, "#17181a", .008), (.2, "#e8e2d2", .014)):
                k.them([(math.cos(a) * .15 * r, math.sin(a) * .085 * (r if r == 1 else r * 1.35), z) for a in np.linspace(0, TAU, 16, endpoint=False)], [list(range(16))], c)
with k.chat("go-tron", huong="z"):  # cặp chèo gác dọc
    k.ong("#8a6642", [(.36, .53, -2.0), (.44, .55, 1.3)], .020, 6).hop("#8a6642", .345, .545, -2.35, .13, .02, .75, vat=.006)
hoan(k, dat=False)

k = Khoi("ghe-hang")  # ghe chợ nổi: mui lá, trái cây, cây bẹo
B = long_thuyen(k, [(-4, .42, .34, 1.12, 2.6), (-2.8, 1.02, -.06, .90, 3.0), (0, 1.33, -.28, .77, 3.2), (2.6, 1.0, -.08, .93, 2.8), (3.7, .52, .36, 1.22, 2.4), (4.2, .16, .78, 1.42, 2.2)], .06, "#5d6f52", "#8c6a48", "goc", "go", vien="#7c3f2c", son_day="#5a3328", muc=.12)
with k.chat("go-tron", huong="x"):
    for i in range(26):
        z = -3.6 + i * .28
        w, _, y1 = B(z)
        k.hop("#8f6d4a", 0, min(.72, y1 - .06) if abs(z) < 3 else y1 - .08, z, w * 1.88, .03, .265, vat=.004, lech=.1)
with k.chat("son"):
    for s in (1, -1):
        with k.tai(s * (B(3.45)[0] + .03), .98, 3.42, ry=s * (math.pi / 2 - .52)):
            for r, c, z in ((1.25, "#8f2f24", -.004), (1, "#e8e2d2", .006), (.55, "#17181a", .014), (.18, "#e8e2d2", .02)):
                k.them([(math.cos(a) * .25 * r, math.sin(a) * .14 * (r if r >= 1 else r * 1.35), z) for a in np.linspace(0, TAU, 18, endpoint=False)], [list(range(18))], c)
q = np.linspace(0, math.pi, 13)  # mui vòm lợp lá
for r, dao in ((1, 0), (.965, 1)):
    V = [(-math.cos(a) * 1.16 * r, .78 + math.sin(a) ** .85 * 1.28 * r + (.03 if i % 2 else 0) * r, z) for a in q for i, z in enumerate(np.linspace(-.35, -3.05, 7))]
    F = [[7 * i + j, 7 * i + 7 + j, 7 * i + 8 + j, 7 * i + 1 + j] for i in range(12) for j in range(6)]
    with k.chat("tranh", huong="z"):
        k.them(V, F if not dao else [f[::-1] for f in F], "#9c8156" if not dao else "#6f5a3c")
with k.chat("go-tron"):
    for z in (-.35, -1.7, -3.05):
        k.ong("#7d6238", [(-math.cos(a) * 1.17, .78 + math.sin(a) ** .85 * 1.30, z) for a in q[::2]], .026, 5)
    k.ong("#a08a58", [(0, .8, 3), (.04, 3, 3.1), (.1, 5, 3.2)], [.045, .036, .022], 7)
    k.ong("#7d6238", [(-.7, 1.05, -3.9), (-1.0, .9, -4.0)], .02, 5)
with k.chat("tranh"):  # sọt tre
    SOT = [(-.52, .75), (.45, .8), (-.50, 1.65), (.50, 1.72), (-.02, 2.35)]
    for x, z in SOT:
        k.tien("#a5854f", [(.74, .30), (.86, .36), (1.02, .39), (1.03, .36), (.90, .33)], 11, dau=False)
        k.V[-1][:, 0] += x; k.V[-1][:, 2] += z
TRAI = (("#d8842a", .085), ("#6f8f3a", .12), ("#a83a2a", .07), ("#c9a23a", .10), ("#557a33", .13))
with k.chat("son"):
    for (x, z), (c, r) in zip(SOT, TRAI):
        for i in range(int(.9 / r)):
            a, R0 = i * 2.4, .30 * math.sqrt((i + .5) / (.9 / r))
            k.cau(c, x + math.cos(a) * R0, .98 + (.30 - R0) * .55, z + math.sin(a) * R0, r, r * .92, r, 1, lech=.12)
    for i, (y, (c, r)) in enumerate(zip((4.75, 4.4, 4.0, 3.55, 3.1), TRAI)):  # hàng treo trên cây bẹo
        k.ong("#5a4a32", [(.09, y + .25, 3.18), (.16, y + .1, 3.22)], .006, 3)
        for j in range(3):
            k.cau(c, .16 + math.cos(j * 2.1) * r * .8, y - j * r * .7, 3.22 + math.sin(j * 2.1) * r * .8, r, muc=1, lech=.1)
hoan(k, dat=False)

k = Khoi("thuyen-rong")  # thuyền rồng đua: thân dài, đầu rồng chạm gỗ thếp vàng
SON, THEP = "#96231d", "#b98a34"
B = long_thuyen(k, [(-6, .24, .56, 1.0, 2.4), (-4.8, .54, .08, .66, 2.8), (0, .80, -.15, .50, 3.0), (4.8, .54, .08, .66, 2.8), (6, .22, .60, 1.05, 2.4)], .045, SON, "#8c6a48", "goc", "son", vien=THEP, son_day="#2f3a3a", muc=.08)
with k.chat("go-tron", huong="x"):
    for i in range(12):
        z = -4.2 + i * .74
        w, _, y1 = B(z)
        k.hop("#9a764f", 0, y1 - .07, z, w * 1.9, .035, .22, vat=.006)
with k.chat("son"):  # vảy vẽ dọc mạn
    for s in (1, -1):
        for i in range(26):
            z = -4.6 + i * .36
            w, y0, y1 = B(z)
            V = [(s * (B(z + d)[0] + .012 - .05 * (h < -.15)), y1 - .07 + h, z + d) for d, h in ((-.17, 0), (-.13, -.12), (0, -.19), (.13, -.12), (.17, 0))]
            k.them(V, [[0, 1, 2, 3, 4]] if s > 0 else [[4, 3, 2, 1, 0]], (THEP, "#2e6a5c")[i % 2])


rong(k, [(.72, 5.55, .22), (1.05, 6.0, .26), (1.5, 6.32, .25), (1.95, 6.42, .22), (2.35, 6.62, .20)], SON, "#a93a2a", THEP)
dau_rong(k, 0, 2.50, 6.86, 1.12, SON, THEP)
P = cong(np.array([(.82, -5.6, .20), (1.35, -6.05, .16), (1.95, -6.12, .11), (2.45, -5.95, .05), (2.7, -5.75, .01)]), 3)
with k.chat("son"):
    k.ong(SON, [(0, y, z) for y, z, r in P], list(P[:, 2]), 9)
    for i in range(7):
        y, z, r = P[2 + i]
        k.ong((THEP, "#2e6a5c")[i % 2], [(0, y, z), (0, y + .10, z - .22), (0, y + .38, z - .32)], [.07, .06, .004], 5, det=.5)
hoan(k, dat=False)

# ===== MÁY BAY, DIỀU LƯỢN, TRỰC THĂNG =====
k = Khoi("may-bay")  # máy bay cánh cao một động cơ
v = Vo(*vo_doc([(-4.3, .05, 1.10, 1.24, 2), (-3.2, .20, .90, 1.32, 2.2), (-1.8, .42, .66, 1.48, 2.6), (-.7, .58, .52, 1.74, 3.2), (.3, .60, .46, 1.80, 3.6), (1.0, .58, .46, 1.72, 3.6), (1.45, .56, .48, 1.30, 3.4), (2.3, .50, .54, 1.24, 3.0), (2.85, .36, .66, 1.18, 2.4), (3.0, .22, .78, 1.08, 2)], 20, 2))
v.cat("x", bo_goc([(1.28, 1.24), (1.0, 1.60), (.36, 1.66), (.36, 1.20)], .05), KINH_XE, chat="kinh", sau=.006)
v.cat("x", bo_goc([(.27, 1.20), (.27, 1.66), (-.48, 1.62), (-.48, 1.20)], .05), KINH_XE, chat="kinh", sau=.006)
v.cat("x", bo_goc([(-.57, 1.20), (-.57, 1.58), (-1.22, 1.40), (-1.22, 1.20)], .05), KINH_XE, chat="kinh", sau=.006)
v.cat("z+", bo_goc([(-.50, 1.30), (-.025, 1.32), (-.025, 1.70), (-.44, 1.64)], .04), KINH_XE, chat="kinh", sau=.006, gioi=lambda T: T[:, 2] < 1.55)
v.cat("z+", bo_goc([(.025, 1.32), (.50, 1.30), (.44, 1.64), (.025, 1.70)], .04), KINH_XE, chat="kinh", sau=.006, gioi=lambda T: T[:, 2] < 1.55)
khe(v, "x", bo_goc([(.36, .60), (1.05, .60), (1.32, 1.18), (1.02, 1.68), (.30, 1.70), (.30, .74)], .06))
khe(v, "x", [(1.52, .50), (1.50, .92), (1.52, 1.3)], kin=False)
soc(v, [[(-4.1, 1.10), (-4.1, 1.17), (1.2, 1.02), (2.9, .92), (2.9, .84), (1.2, .88)]], "#1f3f63")
soc(v, [[(-3.9, 1.05), (-3.9, 1.08), (1.2, .85), (2.9, .81), (2.9, .785), (1.2, .81)]], "#b8903a")
for s in (1, -1):
    v.cat("z+", dg_hop(min(s * .14, s * .34), .86, max(s * .14, s * .34), 1.00, .03), "#17181a", chat="nhua", sau=.02)
v.ve(k)
for s in (1, -1):
    canh_bay(k, [(s * .0, 1.80, 1.02, 1.60, .20), (s * 2.6, 1.84, 1.02, 1.60, .20), (s * 5.35, 1.90, .88, 1.16, .13), (s * 5.55, 1.92, .74, .90, .05)])
    canh_bay(k, [(s * .04, 1.18, -3.35, 1.0, .09), (s * 1.6, 1.19, -3.55, .72, .06), (s * 1.68, 1.19, -3.65, .55, .02)], K=7)
    with k.chat("nhua"), k.chi("gan"):  # khe cánh tà, cánh liệng
        for z0, x0, x1 in ((-.18, .7, 2.6), (-.13, 2.7, 5.1)):
            for h in (.075, -.05):
                k.ong("#33373a", [(s * x0, 1.865 + h * .9, z0), (s * x1, 1.865 + h * .8 + .03 * (x1 > 3), z0 + .06 * (x1 > 3))], .006, 3)
    with k.chat("men"), k.o("mau"):
        k.ong("#ffffff", [(s * .54, .62, .40), (s * 1.6, 1.18, .42), (s * 2.7, 1.80, .44)], .05, 8, det=.45)
        k.ong("#ffffff", [(s * .44, .56, .30), (s * .95, .34, .25)], .05, 6, det=.5)
        k.cau("#ffffff", s * 1.05, .34, .25, .115, .16, .40, 2)
    with k.chat("cao-su"):
        k.vanh(CAO_SU, s * 1.05, .20, .28, .135, .06, rz=math.pi / 2, canh=18, ngang=6)
    with k.o("den"), k.chat("kinh"):
        k.cau(("#2a9a4a", "#c22a20")[s < 0], s * 5.55, 1.92, .42, .05, .045, .10, 1)
canh_bay(k, [(1.10, 0, -3.0, 1.45, .10), (1.55, 0, -3.55, 1.0, .09), (2.42, 0, -4.02, .56, .06), (2.50, 0, -4.12, .40, .02)], dung=True)
with k.chat("nhua"):
    k.ong("#33373a", [(0, 1.3, -4.17), (0, 2.42, -4.42)], .012, 4)
with k.chat("men"), k.o("mau"):
    k.cau("#ffffff", 0, .32, 2.25, .105, .15, .32, 2).ong("#ffffff", [(0, .62, 2.3), (0, .40, 2.28)], .045, 6)
with k.chat("cao-su"):
    k.vanh(CAO_SU, 0, .175, 2.28, .115, .055, rz=math.pi / 2, canh=16, ngang=6)
with k.chat("thep"):
    k.ong("#8b9194", [(.22, .56, 2.4), (.24, .44, 2.2)], .025, 6)
    k.ong("#8b9194", [(0, 1.72, -.9), (0, 2.02, -1.02)], .006, 4)
    k.tru("#8b9194", 0, .93, 3.02, .06, .06, .001, 10)
chu(k, "VN 172", .53, 1.13, -1.75, .13, "#1f3f63", ry=math.pi / 2, o="goc", chat="son")
chu(k, "VN 172", -.53, 1.13, -1.75, .13, "#1f3f63", ry=-math.pi / 2, o="goc", chat="son")
k.mau_san = {"mau": "#e6e6e0"}
hoan(k)


def canh_quat(k, R, w, c, dau_c, n, y0=.0, xoan=.5, goc=.10):
    """Lá cánh quạt xoắn, đầu lá sơn vàng; nằm trong mặt xy, trục z."""
    t = np.linspace(goc, 1, 7)
    for i in range(n):
        with k.tai(rz=i * TAU / n):
            V, C = [], []
            for u in t:
                b = w * (.55 + 1.1 * u - 1.05 * u * u) * (1 if u < .99 else .6)
                g = xoan * (1.25 - u)
                for e, d in ((-1, 0), (-.3, .11), (.5, .10), (1, 0), (.5, -.05), (-.3, -.05)):
                    V.append((e * b / 2 * math.cos(g) - d * b * math.sin(g), u * R, e * b / 2 * math.sin(g) + d * b * math.cos(g)))
                    C.append(mau(dau_c if u > .9 else c))
            F = [[6 * a + j, 6 * a + (j + 1) % 6, 6 * a + 6 + (j + 1) % 6, 6 * a + 6 + j] for a in range(6) for j in range(6)] + [[5, 4, 3, 2, 1, 0], [36 + j for j in range(6)]]
            k.them(V, [f[::-1] for f in F], np.array(C))


k = Khoi("canh-quat")
with k.chat("nhua"):
    canh_quat(k, 1.05, .20, "#2b2d2f", "#c9a23a", 2)
with k.chat("men"), k.tai(0, 0, -.09, rx=math.pi / 2):
    k.tien("#d9dbd8", [(0, .175), (.06, .175), (.20, .14), (.32, .07), (.38, .002)], 12)
k.xong(dam=0)

k = Khoi("dieu-luon")  # diều lượn tam giác: buồm căng gọng, nẹp buồm, khung chữ A, đai nằm
n, m = 9, 5
for s in (1, -1):
    V, C = [], []
    for u in np.linspace(0, 1, n):
        for j, q in enumerate(np.linspace(0, 1, m)):
            zt, zs = 1.4 - u * 2.0, -1.0 - u * .75 + .10 * math.sin(u * math.pi * 7) ** 2
            phong = .30 * math.sin(math.pi * min(1, q * 1.25) ** .7) * (1 - u) ** .6 * (.75 + .25 * abs(math.sin(u * math.pi * 3.5)))
            V.append((s * u * 4.6, 2.6 - .20 * u + phong * .8, zt + (zs - zt) * q))
            C.append(mau("#ffffff") * (.62 if j == 0 else (1 if q < .7 else .9)))
    F = [[m * i + j, m * i + j + 1, m * i + m + j + 1, m * i + m + j] for i in range(n - 1) for j in range(m - 1)]
    F = F if s > 0 else [f[::-1] for f in F]
    with k.o("mau"), k.chat("vai"):
        k.them(V, [f[::-1] for f in F], np.array(C) * .72).them([(a, b + .008, c) for a, b, c in V], F, np.array(C))
    with k.chat("nhua"), k.chi("gan"):
        for i in (1, 2, 3, 4, 5, 6, 7):
            k.ong("#3a3d40", [np.array(V[m * i + j]) + (0, .014, 0) for j in range(m)], .008, 3)
    with k.chat("thep"):
        k.ong(CROM, [(0, 2.6, 1.4), (s * 2.3, 2.5, .4), (s * 4.6, 2.4, -.6)], .026, 6).ong(CROM, [(0, 2.52, .15), (s * 2.6, 2.46, .02)], .022, 5)
        k.ong(CROM, [(0, 2.56, .15), (s * .62, 1.05, .35)], .018, 6)
        for a, b in (((s * .62, 1.05, .35), (0, 2.6, 1.38)), ((s * .62, 1.05, .35), (0, 2.6, -1.35)), ((s * .62, 1.05, .35), (s * 2.6, 2.46, .02)), ((0, 2.92, .15), (s * 2.6, 2.48, .02))):
            k.ong("#9aa0a3", [a, b], .004, 3)
with k.chat("thep"):
    k.ong(CROM, [(0, 2.6, 1.4), (0, 2.58, -1.4)], .026, 6).ong(CROM, [(0, 2.6, .15), (0, 2.94, .15)], .016, 5)
    k.ong("#9aa0a3", [(0, 2.92, .15), (0, 2.6, 1.38)], .004, 3).ong("#9aa0a3", [(0, 2.92, .15), (0, 2.6, -1.35)], .004, 3)
with k.chat("cao-su"):
    k.ong("#1d1f22", [(-.62, 1.05, .35), (.62, 1.05, .35)], .019, 7)
    for s in (1, -1):
        k.vanh("#1d1f22", s * .62, 1.03, .35, .05, .018, rz=math.pi / 2, canh=12, ngang=5)
with k.chat("vai"):
    for s in (1, -1):
        k.ong("#2f3a46", [(0, 2.56, .0), (s * .16, 1.75, -.05)], .012, 4)
k.mau_san = {"mau": "#c8642e"}
k.xong(dam=0, dat=False)

k = Khoi("truc-thang")  # trực thăng dân dụng một động cơ
v = Vo(*vo_doc([(-6.0, .07, 1.62, 1.80, 2), (-4.0, .13, 1.50, 1.80, 2), (-2.2, .22, 1.34, 1.86, 2.2), (-1.5, .46, 1.05, 2.02, 2.6), (-.7, .86, .62, 2.12, 3.0), (.2, .97, .46, 2.14, 3.2), (.9, .93, .46, 2.04, 3.0), (1.6, .72, .52, 1.62, 2.6), (2.1, .44, .64, 1.26, 2.2), (2.35, .12, .82, 1.04, 2)], 20, 3))
tren = lambda T: T[:, 2] > -1.4
v.cat("x", bo_goc([(1.02, 1.12), (1.32, 1.16), (.98, 1.90), (.36, 1.98), (.36, 1.12)], .08), KINH_XE, chat="kinh", sau=.006, gioi=tren)
v.cat("x", bo_goc([(.24, 1.12), (.24, 1.98), (-.60, 1.98), (-.60, 1.12)], .08), KINH_XE, chat="kinh", sau=.006, gioi=tren)
for s in (1, -1):
    v.cat("z+", bo_goc(vong_guong([(.03, 1.14), (.60, 1.16), (.68, 1.50), (.55, 1.86), (.03, 1.96)], s)[::s], .07), KINH_XE, chat="kinh", sau=.006, gioi=lambda T: (T[:, 2] > .5))
    v.cat("z+", bo_goc(vong_guong([(.08, .66), (.30, .68), (.34, .84), (.08, .86)], s)[::s], .05), KINH_XE, chat="kinh", sau=.006)
khe(v, "x", bo_goc([(.30, .56), (1.20, .56), (1.44, 1.10), (1.05, 1.96), (.30, 2.04)], .08), gioi=tren)
khe(v, "x", bo_goc([(.18, .56), (.18, 2.04), (-.66, 2.04), (-.66, .72)], .08), gioi=tren)
soc(v, [[(-5.9, 1.68), (-5.9, 1.74), (-1.2, 1.18), (.2, .98), (2.2, .98), (2.2, .86), (.2, .82), (-1.2, 1.0)]], "#1f3f63")
v.ve(k)
with k.o("mau"), k.chat("men"):  # nắp máy, cánh đuôi
    k.them(*vo_doc([(-1.7, .10, 1.95, 2.10, 2.4), (-1.2, .30, 1.90, 2.36, 2.8), (-.3, .37, 1.95, 2.46, 3), (.45, .30, 1.95, 2.40, 2.8), (.80, .10, 1.98, 2.12, 2.4)], 14, 2), "#ffffff")
canh_bay(k, [(1.05, 0, -5.55, .62, .05), (1.72, 0, -5.35, .85, .08), (2.75, 0, -5.98, .58, .05), (2.86, 0, -6.08, .42, .02)], dung=True)
for s in (1, -1):
    canh_bay(k, [(s * .1, 1.66, -4.1, .46, .05), (s * .92, 1.66, -4.16, .40, .035)], K=6)
    canh_bay(k, [(1.42, s * .93, -4.05, .55, .03), (1.95, s * .93, -4.12, .50, .03)], K=6, dung=True)
with k.chat("nhua"):
    for s in (1, -1):
        k.them(*vo_doc([(.40, .02, 2.12, 2.18, 2), (.54, .07, 2.06, 2.26, 2.4)], 10, 1), "#17181a")
        k.V[-1][:, 0] += s * .20
        for z in (-.8, .8):
            k.ong("#2b2e31", [(s * .10, .52, z), (s * .55, .46, z), (s * .86, .26, z), (s * .95, .08, z)], .032, 7)
        k.ong("#2b2e31", [(s * .95, .06, -1.6), (s * .95, .045, 1.35), (s * .95, .09, 1.68), (s * .95, .25, 1.92)], .04, 8)
        k.hop("#2b2e31", s * .98, .10, .45, .14, .02, .30, vat=.004)
with k.chat("thep"):
    k.tru("#7d8284", 0, 2.62, -.1, .055, .075, .44, 12).tru("#5b6063", 0, 2.50, -.1, .13, .15, .06, 12)
    for i in range(3):
        a = i * TAU / 3
        k.ong("#8b9194", [(math.cos(a) * .12, 2.52, -.1 + math.sin(a) * .12), (math.cos(a) * .09, 2.78, -.1 + math.sin(a) * .09)], .011, 5)
    for s in (1, -1):
        k.ong("#6d7274", [(s * .20, 2.16, -1.25), (s * .27, 2.22, -1.55)], [.075, .085], 10)
        k.ong("#151617", [(s * .271, 2.221, -1.552), (s * .272, 2.222, -1.556)], .07, 10)
    k.ong("#8b9194", [(.06, 1.72, -5.9), (.26, 1.72, -5.9)], .03, 8)  # trục cánh quạt đuôi
with k.chat("nhua"), k.tai(.24, 1.72, -5.9, ry=math.pi / 2):
    canh_quat(k, .55, .10, "#2b2d2f", "#c9a23a", 2)
with k.o("den"), k.chat("kinh"):
    k.cau("#c22a20", 0, 2.90, -6.28, .045, muc=1).cau("#c22a20", 0, .47, .1, .05, muc=1)
    k.cau("#e8eef0", 0, .60, 1.72, .09, .06, .09, 1)
k.mau_san = {"mau": "#d8dad6"}
hoan(k)

k = Khoi("canh-quat-to")  # cánh nâng bốn lá, quay quanh trục y
with k.tai(rx=-math.pi / 2), k.chat("nhua"):
    canh_quat(k, 4.7, .26, "#2f3133", "#c9a23a", 4, xoan=.12, goc=.07)
with k.chat("thep"):
    k.tien("#6d7274", [(-.12, .10), (-.05, .19), (.03, .19), (.10, .09), (.12, .001)], 12)
    for i in range(4):
        with k.tai(ry=i * TAU / 4):
            k.hop("#5b6063", .28, 0, 0, .34, .06, .13, vat=.012)
k.xong(dam=0)

k = Xe("moto-nuoc")  # mô tô nước
v = Vo(*vo_xe([(-.21, -1.05, .75, .26, 2.6), (-.10, -1.36, 1.20, .44, 3), (.10, -1.40, 1.45, .53, 3), (.20, -1.40, 1.52, .545, 3), (lambda z: .30 + .10 * np.maximum(0, z) ** 1.5, -1.38, 1.52, .53, 3), (lambda z: .36 + .13 * np.maximum(0, z) ** 1.4, -1.34, 1.38, .46, 3)], K=22, oc=.3, noc=.02))
soc(v, [[(-1.5, .16), (1.7, .16), (1.7, .235), (-1.5, .235)]], "#1d1f22")
v.cat("y+", dg_hop(-.40, -1.28, -.23, .42, .05), "#26292b", chat="cao-su", gioi=lambda T: T[:, 1] > .3)
v.cat("y+", dg_hop(.23, -1.28, .40, .42, .05), "#26292b", chat="cao-su", gioi=lambda T: T[:, 1] > .3)
v.ve(k)
with k.o("mau"), k.chat("men"):
    k.them(*vo_doc([(-1.15, .10, .34, .50, 2.6), (-.7, .20, .32, .56, 3), (.0, .22, .32, .62, 3), (.35, .26, .34, .86, 2.6), (.75, .30, .36, .80, 2.6), (1.15, .20, .42, .64, 2.4), (1.38, .05, .48, .56, 2)], 16, 2), "#ffffff")
with k.chat("da"):
    k.nan([((0, .58, -.92), (.16, .07, .24), 0, "#26282b"), ((0, .63, -.62), (.17, .10, .24), 0, "#26282b"), ((0, .60, -.18), (.15, .09, .34), 0, "#26282b")], .045, 4, .4)
with k.chat("nhua"):
    k.ong(NHUA_DEN, [(0, .80, .42), (0, .94, .30)], [.07, .05], 7).hop("#26282b", 0, .95, .30, .20, .07, .14, rx=.4, vat=.02)
    k.ong(NHUA_DEN, [(-.38, 1.0, .22), (-.18, 1.0, .30), (.18, 1.0, .30), (.38, 1.0, .22)], .018, 6)
    for s in (1, -1):
        k.ong(CAO_SU, [(s * .37, 1.0, .223), (s * .25, 1.0, .27)], .024, 7)
        k.cau(NHUA_DEN, s * .32, .86, .66, .07, .05, .05, 1)
        k.ong(NHUA_DEN, [(s * .24, .76, .74), (s * .31, .85, .68)], .018, 5)
    k.ong(NHUA_DEN, [(0, -.02, -1.34), (0, -.02, -1.44)], .09, 10)
    V = [(-.24, .84, .72), (.24, .84, .72), (.17, 1.02, .52), (-.17, 1.02, .52)]
    k.them(V, [[0, 1, 2, 3]], "#2b3338").them(V, [[3, 2, 1, 0]], "#2b3338")
with k.chat("thep"):
    k.ong(CROM, [(-.13, .50, -1.16), (-.12, .62, -1.24), (.12, .62, -1.24), (.13, .50, -1.16)], .014, 6)
k.mau_san = {"mau": "#d0452f"}
hoan(k, dat=False)
xuat("xe-co", 1.3)
