"""Ảnh mặt đất Làng mẫu bản chân thực, từ ảnh chụp Poly Haven (CC0).

Mỗi lớp hai ảnh: chat-lieu/nen-that-<lớp>-mau.jpg và nen-that-<lớp>-noi.jpg (đỏ, xanh lá: pháp tuyến; xanh dương: độ cao).
    python script-blender/lang-mau/dat_that.py <thư mục ảnh Poly Haven>
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

RA = Path(__file__).resolve().parents[2] / "chat-lieu"
LOP = {"co": ("forrest_ground_01", "#6f7a35"), "dat": ("dirt_floor", "#9a7a58"), "xi": ("dirty_concrete", "#9b958a"), "nhua": ("asphalt_02", "#66676a"), "gach": ("terracotta_floor_tiles", "#a5694e"),
       "ven": ("grass_path_2", "#867c56"), "bun": ("brown_mud_03", "#5a4a38")}
EM = {"xi": .55, "nhua": .7}
hx = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])

if __name__ == "__main__":
    ng = Path(sys.argv[1])
    doc = lambda f, k, m="RGB": np.asarray(Image.open(ng / f"{f}_{k}.jpg").convert(m).resize((1024, 1024)), float) / 255
    for ten, (f, tong) in LOP.items():
        a = doc(f, "Diffuse") ** 2.2
        xam = a.mean(2, keepdims=True)
        a = a * .75 + xam * a.mean((0, 1)) / a.mean() * .25
        if ten in EM:  # bớt đốm đậm để ảnh lặp lại không lộ
            a = a.mean((0, 1)) + (a - a.mean((0, 1))) * EM[ten]
        a = np.clip(a * hx(tong) ** 2.2 / a.mean((0, 1)), 0, 1) ** (1 / 2.2)
        n, h = doc(f, "nor_gl"), doc(f, "Displacement", "L")
        lo, hi = np.percentile(h, [1, 99])
        n[..., 2] = np.clip((h - lo) / (hi - lo + 1e-6), 0, 1)
        for d, q in (("mau", a), ("noi", n)):
            Image.fromarray((q * 255 + .5).astype("u1")).save(RA / f"nen-that-{ten}-{d}.jpg", quality=86, subsampling=0 if d == "noi" else 2, optimize=True)
        print("xong", ten)
