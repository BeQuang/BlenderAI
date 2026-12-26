"""Gộp chất liệu trong chat-lieu/ thành hai dải ảnh nhỏ cho game Làng Mùa Hội.

Game xếp các ô của dải thành một mảng ảnh (texture array) dùng chung cho cả thế giới, nên thêm bao nhiêu
mô hình cũng không tốn thêm bộ nhớ ảnh. Mỗi ô 512 điểm:
  chat-lieu-mau.jpg  màu chia cho màu trung bình (xám 128 là giữ nguyên màu đỉnh của mô hình)
  chat-lieu-cao.jpg  độ cao, để game tính bóng gồ ghề
Chạy bằng Python thường, cần numpy và pillow:
    python script-blender/canh-quan/gop_chat_lieu.py ../game-mua-le-hoi/src/assets
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lang-mau"))
import chat_lieu as cl  # noqa: E402

CO = 512
# Thứ tự ô phải trùng với bảng LOP trong src/world/ChatLieu.ts của game.
CO_SAN = ["voi", "be-tong", "gach", "ngoi", "da", "go", "tranh", "ton", "kim-loai", "gach-san", "gach-via", "nhua-duong", "vai", "vo-cay", "dat", "co"]

NHUOM = (3, 9, 19)  # ngói, gạch sân, ngói ống: hay được nhuộm sang màu khác


def nho(a):
    k = a.shape[0] // CO
    return a.reshape(CO, k, CO, k, -1).mean((1, 3)).squeeze()


def cao_tu_noi(ten):
    """Dựng lại độ cao từ ảnh normal bằng biến đổi Fourier."""
    n = np.asarray(Image.open(cl.RA / f"{ten}-noi.jpg").convert("RGB"), float) / 127.5 - 1
    z = np.maximum(n[..., 2], .2)
    gx, gy = -n[..., 0] / z, n[..., 1] / z
    f = np.fft.fftfreq(cl.N) * 2 * np.pi
    kx, ky = f[None], f[:, None]
    d = kx ** 2 + ky ** 2
    d[0, 0] = 1
    H = (-1j * kx * np.fft.fft2(gx) - 1j * ky * np.fft.fft2(gy)) / d
    H[0, 0] = 0
    return np.fft.ifft2(H).real


def vien_da(n, hat, mach):
    """Đá xếp không đều: khoảng cách tới hai tâm gần nhất, lặp được. Trả về (mặt đá, số của từng viên)."""
    g = np.random.default_rng(hat)
    i, j = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    P = np.stack([(i + .5 + g.uniform(-.36, .36, (n, n))) / n, (j + .5 + g.uniform(-.36, .36, (n, n))) / n], -1).reshape(-1, 2)
    so = g.random(len(P))
    a, b, ai = np.full((cl.N, cl.N), 9.), np.full((cl.N, cl.N), 9.), np.zeros((cl.N, cl.N), int)
    for q, (x, y) in enumerate(P):
        dx, dy = np.abs(cl.X - x), np.abs(cl.Y - y)
        d = np.hypot(np.minimum(dx, 1 - dx), np.minimum(dy, 1 - dy) * 1.35)
        gan = d < a
        b = np.where(gan, a, np.minimum(b, d))
        a, ai = np.where(gan, d, a), np.where(gan, q, ai)
    return cl.muot(b - a, 0, mach), so[ai]


def cat():
    a, h, u = cl.nhieu(2.2, 201, 1, 60), cl.nhieu(.6, 202, 60), cl.nhieu(2.4, 203, 2, 30)
    song = .5 + .5 * np.sin(2 * np.pi * (cl.Y * 14 + u * 1.6))
    return cl.nen("#d8c08c") * (.86 + .14 * a + .10 * song + .12 * (h - .5))[..., None], .6 * song + .25 * h


def bazan():
    m, r = vien_da(11, 210, .03)
    a, h = cl.nhieu(1.6, 211, 6), cl.nhieu(.8, 212, 50)
    return cl.nen("#5a5350") * (.30 + (.55 + .4 * r + .25 * a + .15 * h) * m)[..., None], m * (.7 + .3 * r) + .15 * a


def da_khoi():
    m, r, _, _ = cl.o_gach(3, 6, True, .035)
    a, h, v = cl.nhieu(2, 221, 2), cl.nhieu(.9, 222, 40), cl.nhieu(2.6, 223, 1, 10, 3, .5)
    return cl.nen("#b0a58e") * (.55 + (.30 + .16 * r + .16 * a + .08 * h) * m - .16 * v)[..., None], .8 * m + .12 * r + .2 * a


def ngoi_ong():
    """Ngói ống lợp cung đình, phố cổ: gờ tròn chạy dọc mái, mỗi viên một vạch ngang."""
    u, v = cl.X * 8 % 1, cl.Y * 5 % 1
    go = np.sqrt(np.clip(1 - ((u - .5) / .34) ** 2, 0, 1))
    mep = cl.muot(v, 0, .07)
    a, r = cl.nhieu(2, 231, 2), np.random.default_rng(232).random((5, 8))[(cl.Y * 5).astype(int), (cl.X * 8).astype(int)]
    reu = cl.muot(cl.nhieu(2, 233, 2), .66, .9)
    c = cl.pha(cl.nen("#b86a3a"), cl.nen("#6e6a48"), reu * .55) * ((.34 + .62 * go) * (.72 + .28 * mep) * (.84 + .2 * r + .14 * a))[..., None]
    return c, go * .9 + .22 * mep


def vach_da():
    """Vách núi đá vôi: rãnh nước chảy đứng, thớ ngang, rêu bám."""
    a, b, h = cl.nhieu(1.9, 241, 2, 512, .5, 2.4), cl.nhieu(2, 242, 2, 512, 2.2, .7), cl.nhieu(1.2, 243, 20)
    nut = cl.muot(np.abs(cl.nhieu(2, 244, 3, 300, .6, 2.2) - .5), 0, .05)
    reu = cl.muot(cl.nhieu(2, 245, 2), .58, .85)
    return cl.pha(cl.nen("#8f8d84"), cl.nen("#5f6b4a"), reu * .6) * ((.5 + .36 * a + .22 * b + .1 * h) * (.55 + .45 * nut))[..., None], .7 * a + .4 * b + .4 * nut


def luong():
    """Luống tỏi, luống rau: hàng cây xanh trên nền cát trắng."""
    d = np.abs((cl.X * 9 % 1) - .5) * 2
    g, h = cl.nhieu(.7, 251, 24), cl.nhieu(1, 252, 60)
    xanh = cl.muot(1.05 - d + (g - .5) * .9, .5, .72)
    c = cl.pha(cl.nen("#d9ccb0") * (.86 + .2 * h)[..., None], cl.nen("#5f8f45") * (.6 + .6 * g)[..., None], xanh)
    return c, xanh * (.5 + .5 * g)


def san_da():
    """Sân lát đá phiến, sân điện, vỉa hè."""
    m, r, _, _ = cl.o_gach(4, 4, False, .02)
    a, h = cl.nhieu(2, 261, 2), cl.nhieu(.8, 262, 50)
    return cl.nen("#a9a294") * (.5 + (.36 + .16 * r + .16 * a + .06 * h) * m)[..., None], .7 * m + .12 * r + .12 * a


THEM = [cat, bazan, da_khoi, ngoi_ong, vach_da, luong, san_da]
if __name__ == "__main__":
    ra = Path(sys.argv[1])
    o = [(np.asarray(Image.open(cl.RA / f"{t}-mau.jpg").convert("RGB"), float) / 255, cao_tu_noi(t)) for t in CO_SAN] + [f() for f in THEM]
    mau_, cao_ = [], []
    for i, (c, h) in enumerate(o):
        c, h = np.clip(nho(c), 0, 1) ** 2.2, nho(h)  # chia trong không gian tuyến tính
        c = c / c.mean((0, 1)) * .5
        xam = c.mean(2, keepdims=True)  # bớt lệch sắc, để ngói vàng hay ngói xanh nhuộm vào vẫn đúng màu
        c = xam + (c - xam) * (.35 if i in NHUOM else .8)
        lo, hi = np.percentile(h, [1, 99])
        mau_.append(np.clip(c, 0, 1) ** (1 / 2.2))
        cao_.append(np.clip((h - lo) / (hi - lo + 1e-9), 0, 1))
    for ten, a, q in (("mau", np.concatenate(mau_), 80), ("cao", np.concatenate(cao_), 82)):
        f = ra / f"chat-lieu-{ten}.jpg"
        Image.fromarray((a * 255 + .5).astype("u1")).save(f, quality=q)
        print(f, f.stat().st_size // 1024, "KB", len(o), "ô")
