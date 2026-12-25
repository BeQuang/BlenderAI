"""Vẽ thêm các ảnh bề mặt trung tính (gần trắng, để nhuộm bằng màu đỉnh) mà bộ gốc trong chat-lieu/ chưa có.

Mỗi vật liệu ba ảnh 512 px lặp được, cùng quy ước với lang-mau/chat_lieu.py. Chạy bằng Python thường:
    python script-blender/lang-mua-hoi/chat_lieu_them.py [tên ...]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lang-mau"))
import chat_lieu as cl  # noqa: E402
from chat_lieu import N, X, Y, luu, muot, nen, nhieu, pha  # noqa: E402

CO = 512


def xam(a, thap=.62, cao=.98):
    """Ảnh xám gần trắng từ mảng 0..1."""
    return nen("#ffffff") * (thap + (cao - thap) * a)[..., None]


def go_tron():
    """Gỗ bào nhẵn, không có khe ván: đồ nội thất, cột, tượng gỗ. Thớ chạy dọc trục đứng của ảnh."""
    lech = nhieu(2.6, 201, 1, 8, sx=1, sy=5)
    van = .5 + .5 * np.sin((X * 7 + lech * 3.2) * 2 * np.pi)
    min_ = nhieu(.9, 202, 30, 500, sx=1, sy=26)
    a = .5 * van * .7 + .5 * min_ + .15 * nhieu(2, 203, 1, 20)
    luu("go-tron", xam(np.clip(a, 0, 1), .56, 1) * (1, .975, .94), .10 * van + .3 * min_, .5 + .22 * min_, .8)


def dat_nung():
    """Đất nung, gốm mộc, ngói rời, tường quét: hạt mịn, chấm sẫm, loang nhẹ."""
    a, b, h = nhieu(2.2, 211, 1), nhieu(1.3, 212, 12), nhieu(.5, 213, 60)
    ro = muot(nhieu(.9, 214, 50, 170), .93, .985)
    luu("dat-nung", xam(np.clip(.55 * a + .25 * b + .3 * h, 0, 1), .62, 1) * (1 - .3 * ro)[..., None], .35 * b + .25 * h - .5 * ro, .8 + .12 * b, .9)


def long():
    """Lông thú ngắn: sợi chạy dọc trục đứng, hơi rối."""
    g = nhieu(2.4, 221, 1, 10) * .05
    ix = ((X + g) * N).astype(int) % N
    s = nhieu(.7, 222, 24, 512, sx=1, sy=13)[(Y * N).astype(int), ix]
    t = nhieu(1.3, 223, 8, 200, sx=1, sy=6)[(Y * N).astype(int), ix]
    a = np.clip(.6 * s + .45 * t, 0, 1)
    luu("long", xam(a, .5, 1), a, .82 + .12 * (1 - a), 1.3, khe=.7 + .3 * a)


def vay():
    """Vảy cá, vảy rồng, vảy bò sát: xếp lớp so le."""
    cot, hang = 10, 14
    cao, r = np.zeros((N, N)), np.zeros((N, N))
    so = np.random.default_rng(231).random((hang, cot))
    for lop in (1, 0, -1):  # hàng trên phủ hàng dưới
        j = np.floor(Y * hang).astype(int) + lop
        u = X * cot + .5 * (j % 2)
        i, fu, fv = np.floor(u).astype(int) % cot, u % 1 - .5, Y * hang - j
        d = np.hypot(fu * 1.75, (fv - .55) * (1.0))
        trong = d < 1.0
        c = np.sqrt(np.clip(1 - d ** 2, 0, 1)) * .55 + .45 * np.clip(fv / 1.55, 0, 1)
        cao, r = np.where(trong, c, cao), np.where(trong, so[j % hang, i], r)
    h = nhieu(1, 232, 40)
    luu("vay", xam(np.clip(.2 + .55 * cao + .2 * r + .1 * h, 0, 1), .45, 1), cao + .04 * h, .42 + .25 * (1 - cao), 1.7, khe=.6 + .4 * muot(cao, 0, .4))


def da_thu():
    """Da dày có nếp nhăn: voi, trâu, tê giác, khủng long."""
    g = np.random.default_rng(241)
    P = [((i + .5 + .5 * (j % 2) + g.uniform(-.36, .36)) / 20, (j + .5 + g.uniform(-.36, .36)) / 22) for i in range(20) for j in range(22)]
    d1, d2 = np.full((N, N), 9.0), np.full((N, N), 9.0)
    for x, y in P:
        dx, dy = np.abs(X - x % 1), np.abs(Y - y % 1)
        d = np.hypot(np.minimum(dx, 1 - dx), np.minimum(dy, 1 - dy) * 1.35)
        d2 = np.where(d < d1, d1, np.minimum(d2, d))
        d1 = np.minimum(d1, d)
    khe = muot(d2 - d1, 0, .012)
    a, h = nhieu(2, 242, 2), nhieu(.8, 243, 50)
    luu("da-thu", xam(np.clip(.45 * khe + .4 * a + .2 * h, 0, 1), .5, 1), .7 * khe + .25 * a + .1 * h, .72 + .14 * a, 1.3, khe=.65 + .35 * khe)


def hat():
    """Cát, tuyết, đất mịn: hạt li ti và gợn thoải."""
    a, h = nhieu(2.3, 251, 1, 60), nhieu(.2, 252, 90)
    luu("hat", xam(np.clip(.6 * a + .4 * h, 0, 1), .7, 1), .5 * a + .22 * h, .9, .9)


def la_xanh():
    """Mặt lá to: gân giữa ở chính giữa ảnh, gân phụ xiên hai bên. Dùng cho lá chuối, lá sen, lá cây vẽ từng chiếc."""
    u = np.abs(X - .5) * 2
    gan = 1 - muot(u, .0, .035)
    phu = 1 - muot(np.abs(((Y * 14 - u * 2.6) % 1) - .5), .0, .10)
    a, h = nhieu(2, 261, 2), nhieu(.9, 262, 40)
    c = xam(np.clip(.35 * a + .2 * h + .45 * gan + .22 * phu, 0, 1), .62, 1)
    luu("la-xanh", c, .5 * gan + .28 * phu + .12 * a, .5 + .15 * a, 1.1)


def son():
    """Sơn mới, nhựa, sứ: gần phẳng, vệt lau và xước rất nhẹ trong độ nhám."""
    a, h = nhieu(2.2, 271, 1, 60), nhieu(.6, 272, 80)
    x = muot(nhieu(1, 273, 20, 400, sx=1, sy=18), .8, .99)
    luu("son", xam(np.clip(.8 + .2 * a - .1 * x, 0, 1), .84, 1), .05 * h - .03 * x, .34 + .14 * a + .12 * x, .5)


TAT_CA = {"go-tron": go_tron, "dat-nung": dat_nung, "long": long, "vay": vay, "da-thu": da_thu, "hat": hat, "la-xanh": la_xanh, "son": son}


def thu_nho(ten):
    for d in ("mau", "noi", "nham"):
        f = cl.RA / f"{ten}-{d}.jpg"
        im = Image.open(f).convert("RGB").resize((CO, CO), Image.LANCZOS)
        im.save(f, quality=88, subsampling=0 if d == "noi" else 2)


if __name__ == "__main__":
    for t in sys.argv[1:] or TAT_CA:
        TAT_CA[t]()
        thu_nho(t)
