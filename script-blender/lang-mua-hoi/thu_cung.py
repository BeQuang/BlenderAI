"""Thú cưng đi theo người chơi: chó Vàng, mèo Mun, vịt Bầu, nghé con, khủng long con Rột. Mỗi con gồm thân, một chân và cái đuôi rời để game cử động.

Hình dựng bằng con_vat.py: cùng giải phẫu với chó, mèo, vịt ngoài làng, khác màu lông và dáng.

Chạy: python3 thu_cung.py  (hoặc blender -b -P thu_cung.py)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from con_vat import *

don_canh()
mac_dinh(tat="long", toi="son")

# ----- Chó Vàng: cao 0,9 m, ngực trắng, tai cụp, vòng cổ đỏ -----
V, KEM = "#b9803f", "#e9dcc4"
LONG_CHO = [((0, .35, .1), (.09, .065, .4), KEM, .4), ((0, .45, .31), (.075, .16, .07), KEM, .35), ((0, .69, .53), (.045, .04, .09), KEM, .45), ((0, .6, -.1), (.05, .05, .35), "#8f5c2c", .6)]
k = Khoi("thu-cho-than")
cho_ta(k, V, LONG_CHO, o="goc", tai_cup=True, duoi=False)
gian(k, 1.12, y=(.25, .87))
nhe_xong(k, dam=.3, tia=8, dat=False)
k = Khoi("thu-cho-chan")
chan_cho(k, V, KEM, o="goc", dai=.358, s=1.05)
gian(k, 1.25, 1.1)
nhe_xong(k, dam=.2, tia=4, dat=False)
k = Khoi("thu-cho-duoi")
with k.chat("long", co=.7):
    duoi_long(k, [(0, 0, .0), (0, .11, -.09), (0, .22, -.1), (0, .3, -.05), (0, .325, .02)], [.03, .037, .038, .032, .01], c=V, c2=KEM, n=80, dai=.075)
gian(k, .9, .85, (-.02, .36))
nhe_xong(k, dam=0, dat=False)

# ----- Mèo Mun: đen tuyền, mắt vàng, ngực và chân trắng -----
M, M2, TR = "#2c2a2d", "#1b1a1c", "#ded8ce"
k = Khoi("thu-meo-than")
with k.tai(0, 0, -.02, s=1.24):
    meo_muop(k, M, M2, TR, o="goc", chan_lien=False, duoi=False, tron="#c9a033")
    with k.chat("vai", co=.3):
        k.vanh("#2f6b4c", 0, .385, .18, .049, .006, rx=.5, canh=22, ngang=6)
    with k.chat("dong"):
        k.cau("#c09a45", 0, .357, .227, .011, muc=2)
gian(k, 1.12, 1.04, (.2, .71))
nhe_xong(k, dam=.25, tia=8, dat=False)
k = Khoi("thu-meo-chan")
chan_cho(k, M, TR, o="goc", dai=.262, s=.78, tg=560)
gian(k, 1.18, 1.15)
nhe_xong(k, dam=0, dat=False)
k = Khoi("thu-meo-duoi")
with k.chat("long", co=.4):
    duoi_long(k, [(0, 0, 0), (0, .06, -.12), (0, .2, -.2), (0, .33, -.17), (0, .425, -.06)], [.022, .027, .027, .025, .007], c=M, c2=M2, n=70, dai=.045)
nhe_xong(k, dam=0, dat=False)

# ----- Vịt Bầu: trắng ngà, đeo nơ -----
NGA = "#ebe5d6"
k = Khoi("thu-vit-than")
with k.tai(0, 0, .0, s=1.22):
    gia_cam(k, "vit", o="goc", duoi=False, y=.232, nen=NGA, toi="#d5ccb8", mo_mau="#d18a2f")
    with k.chat("vai", co=.3):
        k.vanh("#3f6f94", 0, .405, .178, .041, .0055, rx=.12, canh=20, ngang=6)
        for s in (1, -1):  # nơ thắt trước cổ
            V, F = loft([(.0, .400, .222, .006, .008, .008), (s * .018, .401, .226, .008, .014, .013), (s * .043, .402, .222, .007, .021, .02), (s * .047, .402, .221, .003, .017, .016)], 10, 2)
            k.them(V, F, "#3f6f94")
        k.cau("#335d7e", 0, .4, .225, .009, .01, .008, 2)
gian(k, 1.02, .93, (.14, .75))
nhe_xong(k, dam=.25, tia=8, dat=False)
k = Khoi("thu-vit-chan")
with k.chat("son"):
    chan_chim(k, 0, 0, .17, .012, .1, c="#cf8a35", y0=-.156, mang=True)
gian(k, 1.25)
nhe_xong(k, dam=0, dat=False)
k = Khoi("thu-vit-duoi")
with k.chat("la-xanh"):
    duoi_chim(k, -.0, 0, .15, .55, NGA, "#ddd5c4", n=9, rong=.048, xoe=.42)
gian(k, y=(-.012, .1))
nhe_xong(k, dam=0, dat=False)

# ----- Nghé con: lông nâu xám, sừng mới nhú, đeo mõ gỗ -----
N = "#7a6a5e"
k = Khoi("thu-nghe-than")
nghe_con(k, N)
nhe_xong(k, dam=.3, tia=8, dat=False)
k = Khoi("thu-nghe-chan")
chan_trau(k, N, o="goc", dai=.48, s=.46, bung="#6b5b4f", tg=560)
nhe_xong(k, dam=.2, tia=4, dat=False)
k = Khoi("thu-nghe-duoi")
with k.chat("long", co=.8):
    k.ong(N, [(0, .02, .02), (0, -.06, -.06), (0, -.2, -.1), (0, -.35, -.11)], [.032, .024, .016, .011], 8)
    tum_long(k, (0, -.31, -.11), (0, -1, 0), .16, .018, 24, "#38302b", toe=.12, ru=0)
nhe_xong(k, dam=0, dat=False)

# ----- Khủng long con Rột: xanh rêu vằn đậm, bụng kem, gai lưng, khăn đỏ -----
k = Khoi("thu-long-than")
long_con(k)
with k.chat("vai", co=.5):
    k.vanh("#8f2b28", 0, .69, .15, .098, .017, rx=.35, canh=22, ngang=7)
    V, F = loft([(0, .675, .24, .055, .02, .012), (0, .63, .272, .05, .008, .006), (0, .56, .285, .026, .006, .005), (0, .525, .28, .004, .004, .004)], 12, 3)
    k.them(V, F, "#8f2b28")
gian(k, 1.05, 1.02, (.25, 1.045))
nhe_xong(k, dam=.3, tia=8, dat=False)
k = Khoi("thu-long-chan")
chan_long(k)
nhe_xong(k, dam=.2, tia=3, dat=False)
k = Khoi("thu-long-duoi")
duoi_long_con(k)
gian(k, 1.2, y=(-.15, .148))
nhe_xong(k, dam=0, tia=3, dat=False)

xuat("thu-cung", cach=3)
