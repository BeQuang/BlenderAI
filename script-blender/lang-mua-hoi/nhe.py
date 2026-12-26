"""Hình nhẹ cho thế giới mở: hộp ít mặt, ô cửa sáng đèn, thân xe tiện dọc. Dùng chung với thu_vien.

Ô màu thêm: `den` là cửa kính sáng lên ban đêm, `mau` là màu sơn game tự chọn.
"""
from thu_vien import *

KINH = ("#5f8296", "#6f94a8", "#4f7085")


def hop_nhe(k, c, x, y, z, w, h, d, ry=0, day=False, tren=None, lech=0.0, rx=0, rz=0):
    """Hộp phẳng 5 mặt (bỏ đáy). `tren`: (tỉ lệ rộng, tỉ lệ sâu) của mặt trên để vuốt thon."""
    nho = min(w, h, d)
    if tren is None and nho > .012:  # vát cạnh để bắt sáng, bản xa vẫn là hộp trơn
        return k.hop(c, x, y, z, w, h, d, rx=rx, ry=ry, rz=rz, vat=min(.02, nho * .2), lech=lech)
    a, b = tren or (1, 1)
    V = [(sx * w / 2 * (a if sy > 0 else 1), sy * h / 2, sz * d / 2 * (b if sy > 0 else 1)) for sy in (-1, 1) for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
    F = [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 6, 7]] + ([[3, 2, 1, 0]] if day else [])
    V = (xoay(rx, ry, rz) @ np.array(V).T).T + (x, y, z)
    # mỗi mặt đỉnh riêng để cạnh sắc và bóng khe không loang
    return k.them(np.concatenate([V[f] for f in F]), [[4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3] for i in range(len(F))], c, lech=lech)


def tam(k, c, x, y, z, w, h, ry=0, rx=0):
    """Một tấm phẳng hướng +z."""
    V = np.array([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)])
    return k.them((xoay(rx, ry) @ V.T).T + (x, y, z), [[0, 1, 2, 3]], c)


def o_kinh(k, x, y, z, w, h, ry=0, sang=.55):
    """Ô kính; một phần sáng đèn khi trời tối."""
    with k.o("den" if rng.random() < sang else "goc"), k.chat("kinh"):
        tam(k, KINH[rng.integers(3)], x, y, z, w, h, ry)


def luoi_kinh(k, W, D, y0, y1, cot, hang, cot_ben=None, w=.7, h=.62, sang=.5, mat=(0, 1, 2, 3), ho=.03):
    """Lưới cửa sổ quanh khối hộp W x D."""
    for m in mat:
        L, xa, n = (W, D / 2, cot) if m % 2 == 0 else (D, W / 2, cot_ben or cot)
        ry = m * math.pi / 2
        for i in range(n):
            for j in range(hang):
                u, y = -L / 2 + (i + .5) * L / n, y0 + (j + .5) * (y1 - y0) / hang
                o_kinh(k, u * math.cos(ry) + (xa + ho) * math.sin(ry), y, -u * math.sin(ry) + (xa + ho) * math.cos(ry), L / n * w, (y1 - y0) / hang * h, ry, sang)


def vo(k, c, tram, n=4.0, canh=18, dau=True, lech_y=0):
    """Vỏ xe, vỏ thuyền: các mặt cắt bo góc nối dọc trục z. tram: [(z, nửa rộng, y dưới, y trên)]."""
    a = np.linspace(0, TAU, canh, endpoint=False) + TAU / canh / 2
    cx, sy = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** (2 / n), np.sign(np.sin(a)) * np.abs(np.sin(a)) ** (2 / n)
    V = np.concatenate([np.stack([cx * w, (y0 + y1) / 2 + sy * (y1 - y0) / 2, np.full(canh, z)], 1) for z, w, y0, y1 in tram])
    F = [[i * canh + j, (i + 1) * canh + j, (i + 1) * canh + (j + 1) % canh, i * canh + (j + 1) % canh] for i in range(len(tram) - 1) for j in range(canh)]
    if tram[0][0] < tram[-1][0]:
        F = [f[::-1] for f in F]
    if dau:
        q = list(range(canh))
        F += [q[::-1], [len(V) - canh + i for i in q]] if tram[0][0] < tram[-1][0] else [q, [len(V) - canh + i for i in q][::-1]]
    return k.them(V, F, c)


def mai_doc(k, c, x, y, z, w, d, h, ngang=True, nho=.35, day=.1, o="goc", song=0, c2=None, hoi=None):
    """Mái hai dốc. ngang: nóc chạy theo trục x. song: số gờ ngói mỗi dốc."""
    with k.tai(x, y, z, ry=0 if ngang else math.pi / 2):
        if not ngang:
            w, d = d, w
        X, Z = w / 2 + nho, d / 2 + nho
        dy = -nho * h / (d / 2)
        with k.o(o):
            for s in (1, -1):
                n = max(1, song)
                us = np.linspace(-X, X, n * 2 + 1)
                go = np.array([0.0, .07] * n + [0.0]) if song else np.zeros(3)
                if s < 0:
                    us = us[::-1]
                V = [(u, dy + g, s * Z) for u, g in zip(us, go)] + [(u, h + g, 0) for u, g in zip(us, go)]
                L = len(us)
                k.them(V, [[j, j + 1, L + j + 1, L + j] for j in range(L - 1)], np.array([mau(c) * (.82 + (.32 * (j % 2) if song else .1)) for j in range(L)] * 2))
                k.them([(us[0], dy - day, s * Z), (us[-1], dy - day, s * Z), (us[-1], dy, s * Z), (us[0], dy, s * Z)], [[0, 1, 2, 3]], mau(c) * .55)
                k.them([(us[0], dy - day, s * Z), (us[-1], dy - day, s * Z), (us[-1], h - day, 0), (us[0], h - day, 0)], [[3, 2, 1, 0]], mau(c) * .4)
        hop_nhe(k, c2 or mau(c) * .6, 0, h + .05, 0, w + nho * 2 + .1, .2, .28)
        if hoi:  # tường hồi
            with k.o(hoi):
                for s in (1, -1):
                    V = [(s * w / 2, -.02, s * d / 2), (s * w / 2, -.02, -s * d / 2), (s * w / 2, h - day, 0)]
                    k.them(V, [[0, 1, 2]], "#ffffff")
    return k


def nhe_xong(k, ao=1.4, dam=.7, tia=12, **kw):
    return k.xong(ao=ao, dam=dam, tia=tia, **kw)
