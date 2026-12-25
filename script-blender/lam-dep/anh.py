"""Vẽ các ảnh còn thiếu cho bản làm đẹp: gạch bông, vữa mịn (vào chat-lieu/), bảng menu, tranh, biển số (vào anh/).

    python script-blender/lam-dep/anh.py <folder chứa PatrickHand.ttf và Lora.ttf>
Hai phông này miễn phí, tải ở fonts.google.com. Ảnh vẽ xong đã có sẵn trong repo, chỉ cần chạy lại khi muốn đổi.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lang-mau"))
import chat_lieu as cl  # noqa: E402
from chat_lieu import N, X, Y, mau, muot, nen, nhieu, pha  # noqa: E402

RA = Path(__file__).resolve().parent / "anh"
PHONG = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")


def gach_bong():
    """Gạch bông 20 cm, 5 x 5 viên: hoa bốn cánh và cung tròn ở góc, tự vẽ."""
    k = 5
    u, v = X * k % 1 - .5, Y * k % 1 - .5
    i, j = np.floor(X * k).astype(int), np.floor(Y * k).astype(int)
    r, a = np.hypot(u, v), np.arctan2(v, u)
    goc = np.hypot(np.abs(u) - .5, np.abs(v) - .5)
    canh = r - .30 * np.abs(np.cos(2 * a)) ** .55 - .035
    kem, nau, vang, xanh = "#e9dfca", "#6b4633", "#c99544", "#7d8f84"
    m = .006
    c = nen(kem)
    c = pha(c, nen(xanh), 1 - muot(goc, .30, .30 + m))
    c = pha(c, nen(kem), 1 - muot(goc, .24, .24 + m))
    c = pha(c, nen(nau), 1 - muot(goc, .20, .20 + m))
    c = pha(c, nen(nau), 1 - muot(canh, 0, m))
    c = pha(c, nen(vang), 1 - muot(canh + .06, 0, m))
    c = pha(c, nen(kem), 1 - muot(r, .05, .05 + m))
    vien_ = np.random.default_rng(5).random((k, k))[j, i]
    mon, hat = nhieu(2.2, 301, 2), nhieu(.8, 302, 50)
    c = c * (.86 + .10 * vien_ + .08 * hat)[..., None]
    c = pha(c, c * mau("#c9bba3"), muot(mon, .5, .95) * .6)
    mach = muot(np.minimum(.5 - np.abs(u), .5 - np.abs(v)), .004, .012)
    c = pha(nen("#8a7f70"), c, mach)
    cl.luu("gach-bong", c, .6 * mach + .05 * hat, .30 + .28 * mon + .3 * (1 - mach), .8, khe=.7 + .3 * mach)


def vua_min():
    """Vữa sơn mịn, gần trắng để nhuộm màu: vệt bay rất nhẹ, loang nhẹ."""
    a, b, h = nhieu(2.6, 311, 1, 30), nhieu(1.7, 312, 6, sx=.6, sy=1.6), nhieu(.7, 313, 70)
    c = nen("#f6f3ec") * (.90 + .10 * a)[..., None] * (.97 + .03 * h)[..., None]
    c = pha(c, c * mau("#d8cfbb"), muot(nhieu(1.8, 314, 2, 160, sy=8), .68, .98) * .35)
    cl.luu("vua-min", c, .35 * b + .10 * h, .80 + .1 * a, .55)


def phong(ten, co):
    f = ImageFont.truetype(str(PHONG / f"{ten}.ttf"), co)
    return f


def phan(im, hat=3):
    """Cho nét trông như phấn viết bảng."""
    a = np.asarray(im.convert("RGB")).astype(float) / 255
    g = np.random.default_rng(hat).random(a.shape[:2])
    b = mau("#26231f") * (.92 + .16 * g[..., None] * .5)
    t = a.max(2)
    k = np.clip(t * (.72 + .5 * g), 0, 1)[..., None]
    q = Image.fromarray((np.clip(b * (1 - k) + a * k, 0, 1) * 255).astype("u1"))
    return q


def menu():
    im = Image.new("RGB", (1024, 512), 0)
    d = ImageDraw.Draw(im)
    kem, vang = "#f4ead6", "#e9b44c"
    d.text((512, 58), "Hôm nay uống gì?", fill=vang, font=phong("PatrickHand", 74), anchor="mm")
    d.line([(200, 104), (824, 104)], fill=kem, width=3)
    cot = [[("Phin đen đá", "25"), ("Phin sữa đá", "29"), ("Bạc xỉu", "32"), ("Cà phê muối", "35"), ("Cà phê trứng", "39")],
           [("Trà sen vàng", "38"), ("Trà vải nhài", "36"), ("Cacao nóng", "35"), ("Sữa chua đá", "30"), ("Bánh chuối nướng", "28")]]
    for i, c in enumerate(cot):
        x0 = 60 + i * 490
        for j, (t, g) in enumerate(c):
            y = 156 + j * 70
            f = phong("PatrickHand", 50)
            d.text((x0, y), t, fill=kem, font=f, anchor="lm")
            d.text((x0 + 415, y), g, fill=vang, font=f, anchor="rm")
            a, b = x0 + d.textlength(t, f) + 14, x0 + 355
            for q in range(int(a), int(b), 14):
                d.ellipse([q, y + 14, q + 3, y + 17], fill="#9a917f")
    phan(im).save(RA / "menu.png")
    im = Image.new("RGB", (384, 512), 0)
    d = ImageDraw.Draw(im)
    for y, t, co, m in ((70, "Mở cửa", 60, kem), (140, "từ sương sớm", 60, vang), (400, "Phin nóng 25k", 52, kem), (462, "mời bạn ghé!", 46, vang)):
        d.text((192, y), t, fill=m, font=phong("PatrickHand", co), anchor="mm")
    d.rounded_rectangle([120, 250, 230, 330], 14, outline=kem, width=6)
    d.arc([215, 262, 268, 314], -90, 90, fill=kem, width=6)
    d.line([(96, 344), (256, 344)], fill=kem, width=6)
    for x in (150, 176, 202):
        d.line([(x + 7 * np.sin(q / 6), 236 - q) for q in range(46)], fill=vang, width=5)
    phan(im, 4).save(RA / "bang-dung.png")


def tranh():
    """Ba tranh treo tường trong một ảnh: đồi cà phê, lá, mặt trời sớm."""
    im = Image.new("RGB", (768, 340), "#efe4cf")
    d = ImageDraw.Draw(im)
    for i in range(3):
        x = i * 256
        d.rectangle([x, 0, x + 255, 339], fill=("#f0dcb4", "#efe6d3", "#e8c9a0")[i])
        if i == 0:
            d.ellipse([x + 90, 60, x + 170, 140], fill="#d9773a")
            for k, m in enumerate(("#8f9f86", "#5f7a63", "#3b5343")):
                d.polygon([(x, 339), *[(x + t, 180 + k * 45 + 22 * np.sin(t / 44 + k * 1.9)) for t in range(0, 256, 8)], (x + 255, 180 + k * 45), (x + 255, 339)], fill=m)
        elif i == 1:
            d.line([(x + 128, 310), (x + 128, 60)], fill="#4a2c1d", width=5)
            for k in range(6):
                for s in (-1, 1):
                    y = 280 - k * 38
                    d.polygon([(x + 128, y), (x + 128 + s * 40, y - 44), (x + 128 + s * 86, y - 52), (x + 128 + s * 56, y - 14)], fill=("#4f6b45", "#7d8f5c")[(k + s) % 2])
        else:
            for r, m in ((92, "#c9632f"), (70, "#e0893f"), (46, "#f0b75c")):
                d.ellipse([x + 128 - r, 170 - r, x + 128 + r, 170 + r], fill=m)
            for k in range(5):
                d.rectangle([x, 196 + k * 26, x + 255, 204 + k * 26], fill="#4a2c1d")
    im.save(RA / "tranh.png")


def bien_so():
    im = Image.new("RGB", (512, 120), "#f3f3ee")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([5, 5, 506, 114], 12, outline="#16181c", width=5)
    d.text((256, 60), "LÀNG 2026", fill="#16181c", font=phong("Lora", 74), anchor="mm")
    im.save(RA / "bien-so.png")


if __name__ == "__main__":
    RA.mkdir(exist_ok=True)
    gach_bong(), vua_min(), menu(), tranh(), bien_so()
