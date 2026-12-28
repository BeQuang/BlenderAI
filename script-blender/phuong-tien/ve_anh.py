"""Vẽ các ảnh nhỏ dán lên xe: biển số bốn màu, bảng tuyến. Chạy bằng Python có Pillow: python ve_anh.py"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DAY = Path(__file__).resolve().parent


def bien(ten, chu, nen, mau, co=(512, 120), cao=84):
    im = Image.new("RGB", (co[0] * 2, co[1] * 2), nen)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 8, co[0] * 2 - 9, co[1] * 2 - 9), 22, outline=mau, width=7)
    f = ImageFont.truetype(str(DAY / "phong-chu.otf"), cao * 2)
    d.text((co[0], co[1]), chu, mau, f, "mm")
    im.resize(co, Image.LANCZOS).quantize(32).save(DAY / "anh" / f"{ten}.png")


# số trên biển là số bịa: chữ LV (Làng Vui) không có trong hệ biển số thật
bien("bien-xanh", "80LV-113.26", "#1553a8", "#f4f6f8")
bien("bien-trang", "26LV-012.34", "#f3f3ef", "#17181a")
bien("bien-vang", "26LV-567.89", "#f2b81e", "#17181a")
bien("bang-buyt", "26  BẾN CHỢ – LÀNG VUI", "#101214", "#ffab2e", (768, 96), 58)
bien("bang-khach", "SÀI GÒN – ĐÀ LẠT", "#101214", "#ffab2e", (640, 96), 62)
