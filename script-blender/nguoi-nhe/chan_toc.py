"""Thêm lọn mảnh ở đường chân tóc trước trán cho người tóc dài, để mép khối tóc nền không còn là một đường cắt cứng.
Chỉ nối thêm vào lưới "Soi" của bản _nhe, không đụng .glb gốc."""
import io
import numpy as np
from PIL import Image
from cu_dong import KIEU, sm

don = lambda v: v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)
SO = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}


def them(j, B, ho_ngoi=False):
    """ho_ngoi: người tóc ngắn bị hở da đầu ở đầu đường ngôi, chỉ thêm ít lọn mái phủ xuống chỗ đó."""
    def doc(i):
        a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; k = SO[a["type"]]
        return np.frombuffer(B, KIEU[a["componentType"]], a["count"] * k, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k)

    L = {j["materials"][m["primitives"][0]["material"]]["name"].split(".")[0]: m["primitives"][0] for m in j["meshes"]}
    if "Soi" not in L or ("Mu toc" not in L and not ho_ngoi): return B, ""
    if ho_ngoi: L["Mu toc"] = L["Toc"]
    P = {k: doc(L[k]["attributes"]["POSITION"]).astype("f8") for k in ("Mu toc", "Da", "Mat", "Soi")}; my = P["Mat"][:, 1].mean(); dinh = P["Mu toc"][:, 1].max()
    T = []
    for k in ("Mu toc", "Da"):
        t = P[k][doc(L[k]["indices"]).ravel().astype(int).reshape(-1, 3)]; T.append(t[(t[:, :, 1] > my - .06).any(1)])
    la_toc = np.r_[np.ones(len(T[0]), bool), np.zeros(len(T[1]), bool)]; T = np.concatenate(T); A, E1, E2 = T[:, 0], T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]
    dau = P["Mu toc"][P["Mu toc"][:, 1] > dinh - .12]; c = np.array([0, dinh - .10, (dau[:, 2].min() + dau[:, 2].max()) / 2])

    def ngoai(d):
        """Điểm ngoài cùng của đầu theo hướng d: điểm, pháp tuyến, có phải tóc không."""
        if len(d) > 300: return tuple(np.concatenate(x) for x in zip(*[ngoai(d[i:i + 300]) for i in range(0, len(d), 300)]))  # chia nhỏ cho đỡ tốn bộ nhớ
        h = np.cross(d[:, None], E2[None]); det = (E1[None] * h).sum(2); f = 1 / np.where(abs(det) < 1e-14, 1e-14, det); s = c - A; u = f * (s[None] * h).sum(2); q = np.cross(s, E1); v = f * (d @ q.T); t = f * (E2 * q).sum(1)[None]
        t = np.where((u >= -1e-3) & (v >= -1e-3) & (u + v <= 1.001) & (t > .02) & (t < .25), t, -1); tt = np.where(la_toc, t, -1); i = np.where(tt.max(1) > t.max(1) - .0015, tt.argmax(1), t.argmax(1)); x = t[np.arange(len(d)), i]
        n = don(np.cross(E1[i], E2[i])); n = n * np.sign((n * d).sum(1))[:, None]; return c + d * x[:, None], n, la_toc[i] & (x > 0), x > 0

    r = np.random.default_rng(3); goc = []
    if ho_ngoi:
        for q in range(64): goc.append((r.uniform(-.27, .27), np.radians(r.uniform(35, 50)), 6))
    # đường chân tóc: ở mỗi góc quanh trán, quét từ dưới lên tới khi gặp khối tóc
    phi = np.radians(np.linspace(-62, 62, 63)); th = np.radians(np.arange(-12, 80, 1.)); G = np.stack([np.sin(phi)[:, None] * np.cos(th)[None], np.repeat(np.sin(th)[None], len(phi), 0), np.cos(phi)[:, None] * np.cos(th)[None]], 2)
    toc = ngoai(G.reshape(-1, 3))[2].reshape(len(phi), len(th))
    ria = np.array([next((k for k in range(len(th) - 6) if toc[i, k:k + 2].all()), -1) for i in range(len(phi))]); co = ria > 0; ria = np.interp(phi, phi[co], ria[co]) if co.sum() > 20 else None
    if ria is None: return B, "không thấy đường chân tóc"
    ria = np.median(np.lib.stride_tricks.sliding_window_view(np.pad(ria, 3, "edge"), 7), 1); ria = np.convolve(np.pad(ria, 2, "edge"), np.ones(5) / 5, "valid")
    for hang, (lui, so) in enumerate(() if ho_ngoi else ((23, 60), (15, 70), (8, 84), (3, 96), (-.8, 110))):  # từ sau ra trước, hàng sau nằm dưới
        for p in np.linspace(phi[0], phi[-1], so): goc.append((p + r.normal(0, .012), np.radians(np.interp(p, phi, ria) - 12 + lui + r.uniform(-1.2, 1.2)), hang))
    for q in range(0 if ho_ngoi else 70): goc.append((np.pi + r.normal(0, .16), np.radians(84 - q * .55 + r.normal(0, 1)), 5))  # chỗ ngôi hở sau đỉnh đầu
    p, t_, hang = np.array(goc).T; d = np.stack([np.sin(p) * np.cos(t_), np.sin(t_), np.cos(p) * np.cos(t_)], 1); N = len(d); m = 7
    dai = r.uniform(.045, .065, N) * (.62 if ho_ngoi else 1); rong = r.uniform(.0045, .0065, N); cot = np.where((r.uniform(size=N) < .35) | (hang == 4), r.integers(6, 8, N), r.integers(0, 6, N)); lech = r.normal(0, .10, N); lat = r.uniform(size=N) < .5; lop = .0022 + r.uniform(0, .0012, N)
    s, n, _, ok = ngoai(d); song = ok.copy(); X, Nn, U = [], [], []; sg = np.where(s[:, 0] >= 0, 1., -1.); huong = None
    for k in range(m + 1):
        g = k / m; tren = sm(dinh - .10, dinh - .03, s[:, 1]); ben = sm(.0, .05, abs(s[:, 0]))
        v = np.stack([sg * (1.0 - .55 * ben), .15 - 1.1 * ben * (1 - tren), -.75 + .1 * ben], 1) + np.stack([lech, 0 * lech, lech * .5], 1); v = np.where(hang[:, None] == 5, np.stack([sg * .22 + lech, -1 + 0 * lech, -.5 * tren], 1), v); v = np.where(hang[:, None] == 6, np.stack([sg * .45 + lech * 2, -.7 + 0 * lech, .7 + 0 * lech], 1), v); v = don(v - n * (v * n).sum(1)[:, None])
        huong = v if huong is None else don(huong * .5 + v * .5 - n * ((huong * .5 + v * .5) * n).sum(1)[:, None]); u = don(np.cross(huong, n)); w = rong * (1 - .3 * g ** 2) * (.7 if k == 0 else 1)
        nang = .0003 + lop * np.sin(np.pi * min(1, g * .8 + .06)) ** .7; q = s + n * nang[:, None]; nc = don(don(s - c) * .65 + n * .35)
        for z in (-1, 1): X.append(q + u * (z * w)[:, None]); Nn.append(don(nc + u * z * .28)); U.append(np.stack([(cot + np.where((z < 0) != lat, .03, .97)) / 8, np.full(N, .02 + .96 * g)], 1))
        s, n, _, ok = ngoai(don(s + huong * (dai / m)[:, None] - c)); song &= ok
    X, Nn, U = [np.stack(x, 1)[song] for x in (X, Nn, U)]; N = len(X); K = 2 * (m + 1); e = np.arange(N)[:, None] * K
    o = np.concatenate([np.stack([e + 2 * k, e + 2 * k + 1, e + 2 * k + 3, e + 2 * k, e + 2 * k + 3, e + 2 * k + 2], 2) for k in range(m)], 1).reshape(-1, 3); X, Nn, U = X.reshape(-1, 3), Nn.reshape(-1, 3), U.reshape(-1, 2)
    if ((np.cross(X[o[:, 1]] - X[o[:, 0]], X[o[:, 2]] - X[o[:, 0]]) * Nn[o[:, 0]]).sum(1) > 0).mean() < .5: o = o[:, ::-1]
    p = L["Soi"]; M = {k: doc(i) for k, i in p["attributes"].items()}; n0 = len(M["POSITION"]); mau = int(np.argmax(M["POSITION"][:, 1])); moi = {"POSITION": X, "NORMAL": Nn, "TEXCOORD_0": U}  # xương đầu: lấy theo điểm cao nhất
    if set(M) - {"POSITION", "NORMAL", "TEXCOORD_0", "JOINTS_0", "WEIGHTS_0"}: return B, "lưới lọn tóc có dữ liệu lạ"
    # màu: lọn thêm phải cùng màu với tóc quanh nó, không mang màu ngọn (đã nhuộm) lên đỉnh đầu
    im = j["bufferViews"][j["images"][j["textures"][j["materials"][p["material"]]["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]]["bufferView"]]; im = np.asarray(Image.open(io.BytesIO(B[im.get("byteOffset", 0):][:im["byteLength"]])).convert("RGBA")).astype("f8") / 255
    h = im[..., 3:]; tb = np.maximum((im[..., :3] ** 2.2 * h).sum(1) / np.maximum(h.sum(1), 1e-3), 1e-4); so = np.where(h[..., 0].sum(1) > 8)[0]; lay = lambda v: np.stack([np.interp(v * len(tb), so, tb[so, k]) for k in range(3)], 1)
    dung = lay(np.clip(.12 + (dinh - X[:, 1]) / .42, 0, .8)) / lay(U[:, 1]); mau_ = np.ones((n0 + len(X), 3), "<f4"); mau_[n0:] = np.clip(dung, .2, 2.5)
    ra = bytearray(B)

    def ghi(x, a, dich):
        while len(ra) % 4: ra.append(0)
        x = np.ascontiguousarray(x); j["bufferViews"].append({"buffer": 0, "byteOffset": len(ra), "byteLength": x.nbytes, "target": dich}); ra.extend(x.tobytes()); a = {**a, "bufferView": len(j["bufferViews"]) - 1, "count": len(x)}; a.pop("byteOffset", 0)
        if "min" in a: a["min"], a["max"] = x.min(0).tolist(), x.max(0).tolist()
        j["accessors"].append(a); return len(j["accessors"]) - 1

    for k, x in M.items(): p["attributes"][k] = ghi(np.concatenate([x, moi[k].astype(x.dtype) if k in moi else np.repeat(x[mau:mau + 1], len(X), 0)]), j["accessors"][p["attributes"][k]], 34962)
    p["attributes"]["COLOR_0"] = ghi(mau_, {"componentType": 5126, "type": "VEC3"}, 34962)
    i0 = doc(p["indices"]).ravel(); a = {**j["accessors"][p["indices"]], "componentType": 5125}; p["indices"] = ghi(np.concatenate([i0.astype("<u4"), (o + n0).ravel().astype("<u4")]), a, 34963)
    return bytes(ra), f"thêm {N} lọn chân tóc"
