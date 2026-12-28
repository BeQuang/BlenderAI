"""Ảnh chụp 5 phía -> ảnh ghép nhỏ, viền trong suốt được tô lan bằng màu bên cạnh. python xa_anh.py <folder ảnh chụp>"""
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt as DT
O = [(0, 0, .6, .52), (.6, 0, 1, .52), (0, .52, .36, 1), (.36, .52, .72, 1), (.72, .52, 1, 1)]


def lam(p):
    p = Path(p)
    a = np.asarray(Image.open(p).convert("RGBA"), np.float32)
    n = a.shape[0]
    r = a[..., :3].copy()
    for x0, y0, x1, y1 in O:
        s = np.s_[round(y0 * n):round(y1 * n), round(x0 * n):round(x1 * n)]
        m = a[s][..., 3] > 250
        if m.any():
            i = DT(~m, return_distances=False, return_indices=True)
            r[s] = r[s][i[0], i[1]]
    c = 512 if p.stem.endswith("mau") else 256
    Image.fromarray(r.astype(np.uint8)).resize((c, c), Image.LANCZOS).save(p.parent / "nho" / f"{p.stem}.jpg", quality=88)


if __name__ == "__main__":
    d = Path(sys.argv[1])
    (d / "nho").mkdir(exist_ok=True)
    f = [str(p) for p in d.glob("*__*.png")]
    with ProcessPoolExecutor(3) as e:
        list(e.map(lam, f))
    print(len(f), "ảnh")
