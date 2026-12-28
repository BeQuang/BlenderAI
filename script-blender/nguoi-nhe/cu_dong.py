"""Thêm chớp mắt, liếc mắt, mở miệng, mỉm cười (morph target "nham", "liec", "noi", "cuoi") vào .glb nhân vật, chỉ dựa vào hình khối: không cần Blender, không sửa bản gốc."""
import heapq
import numpy as np

KIEU = {5121: "u1", 5123: "<u2", 5125: "<u4", 5126: "<f4"}
sm = lambda a, b, x: (lambda q: q * q * (3 - 2 * q))(np.clip((x - a) / (b - a), 0, 1))



def mieng(V, I, my):
    """Môi trên và môi dưới tách nhau theo quãng đường trên mặt lưới, tính từ đầu mũi và từ cằm. Trả về (mở, cười, màu) hoặc lời báo."""
    U, inv = np.unique(np.round(V, 5), axis=0, return_inverse=True); inv = inv.ravel(); T = inv[I.reshape(-1, 3)]; dau = (U[:, 1] > my - .16) & (U[:, 2] > 0)
    e = np.unique(np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), 1), axis=0); e = e[(e[:, 0] != e[:, 1]) & dau[e].all(1)]; L = np.linalg.norm(U[e[:, 0]] - U[e[:, 1]], axis=1); ke = [[] for _ in U]
    for (a, b), l in zip(e.tolist(), L.tolist()): ke[a].append((b, l)); ke[b].append((a, l))

    def xa(goc):
        d = np.full(len(U), 9.); d[goc] = 0; h = [(0., int(goc))]
        while h:
            q, a = heapq.heappop(h)
            if q > d[a]: continue
            for b, l in ke[a]:
                if q + l < d[b]: d[b] = q + l; heapq.heappush(h, (q + l, b))
        return d

    giua = np.where((abs(U[:, 0]) < .004) & (U[:, 1] > my - .11) & (U[:, 1] < my - .02))[0]; mui = giua[np.argmax(U[giua, 2])]; cam = giua[np.argmin(abs(U[giua, 1] - (my - .092)) + 2 * (U[giua, 2].max() - U[giua, 2]) * .3)]
    dt, dd = xa(mui), xa(cam); k = dt - dd
    # khe môi: hai điểm sát nhau nhưng một ở phía môi trên, một ở phía môi dưới
    # bản đồ độ sâu nhìn thẳng từ trước mặt: biết điểm nào lộ ra ngoài, điểm nào nằm trong miệng
    o = .0005; X0, Y0, nx, ny = -.045, my - .115, 180, 200; zb = np.full((nx, ny), -9.); F = T[(U[T][:, :, 2] > .03).all(1) & (abs(U[T][:, :, 0]) < .055).all(1) & (U[T][:, :, 1] > my - .125).all(1) & (U[T][:, :, 1] < my).all(1)]
    for f in U[F]:
        p = (f[:, :2] - [X0, Y0]) / o; a0, b0 = np.maximum(np.ceil(p.min(0) - .5), 0).astype(int); a1, b1 = np.minimum(np.floor(p.max(0) + .5), [nx - 1, ny - 1]).astype(int)
        if a1 < a0 or b1 < b0: continue
        gx, gy = np.meshgrid(np.arange(a0, a1 + 1), np.arange(b0, b1 + 1), indexing="ij"); q = (p[1, 0] - p[0, 0]) * (p[2, 1] - p[0, 1]) - (p[2, 0] - p[0, 0]) * (p[1, 1] - p[0, 1])
        if abs(q) < 1e-9: continue
        u = ((gx - p[0, 0]) * (p[2, 1] - p[0, 1]) - (p[2, 0] - p[0, 0]) * (gy - p[0, 1])) / q; v = ((p[1, 0] - p[0, 0]) * (gy - p[0, 1]) - (gx - p[0, 0]) * (p[1, 1] - p[0, 1])) / q; c = (u > -.02) & (v > -.02) & (u + v < 1.02)
        zb[gx[c], gy[c]] = np.maximum(zb[gx[c], gy[c]], (f[0, 2] + u * (f[1, 2] - f[0, 2]) + v * (f[2, 2] - f[0, 2]))[c])
    g_ = np.clip(np.round((U[:, :2] - [X0, Y0]) / o).astype(int), 0, [nx - 1, ny - 1]); che = zb[g_[:, 0], g_[:, 1]] - U[:, 2]
    m = np.where((abs(U[:, 0]) < .035) & (U[:, 1] > my - .088) & (U[:, 1] < my - .050) & (che < .0012) & (U[:, 2] > .05))[0]; a, b = m[k[m] < -.004], m[k[m] > .004]
    if len(a) < 6 or len(b) < 6: return "không thấy hai môi"
    D = np.linalg.norm(U[a][:, None] - U[b][None], axis=2); tach = k[b][None] - k[a][:, None] > .022
    for ngan in (.0015, .0025, .0035, .0045, .006, .008, .011):
        i, q = np.where((D < ngan) & tach)
        if len(i) >= 8 and np.ptp(U[a[i], 0]) > .030: break
    else: return "không thấy khe môi"
    cap = list(zip(a[i], b[q]))
    G = np.array([(U[x] + U[y]) / 2 for x, y in cap]); rong = np.abs(G[:, 0]).max(); ys = np.median(G[abs(G[:, 0]) < .012, 1]); yg = np.median(G[abs(G[:, 0]) > rong * .8, 1]); zg = G[abs(G[:, 0]) > rong * .8, 2].max(); zs = G[:, 2].max()
    if not .014 < rong < .036: return f"miệng rộng lạ {rong * 2000:.0f} mm"
    x, y, z = U.T; truoc = np.where(dau, sm(.0, .05, z), 0)
    w = sm(.002, .034, k) * sm(my - .150, my - .112, y) * truoc; truc = np.array([my - .03, .02]); g = np.radians(4.6)  # hàm dưới quay quanh trục gần tai
    ry, rz = y - truc[0], z - truc[1]; mo = np.zeros_like(U); mo[:, 1] = (ry * np.cos(g) - rz * np.sin(g) - ry) * w; mo[:, 2] = (rz * np.cos(g) + ry * np.sin(g) - rz) * w
    tren = np.exp(-((x / .016) ** 2 + ((y - ys - .004) / .007) ** 2)) * (k < 0) * (z > zs - .02); mo[:, 1] += tren * .0010
    cuoi = np.zeros_like(U)
    for sg in (1, -1):
        r = np.sqrt((x - sg * rong) ** 2 + (y - yg) ** 2 + ((z - zg) * .6) ** 2); h = np.exp(-(r / .0145) ** 2) * dau; ma = np.exp(-(((x - sg * (rong + .016)) / .018) ** 2 + ((y - yg - .022) / .016) ** 2)) * (z > zg - .035) * dau
        cuoi += h[:, None] * [sg * .0034, .0036, -.0016] + ma[:, None] * [sg * .0006, .0016, .0012]
    # trong miệng: tối lại, vì ảnh da không có phần này
    # loang từ họng ra tới viền môi: mọi điểm trong miệng, kể cả má trong, không lấn ra da ngoài
    lo = (che < .0012) & (abs(x) < .044) & (y > my - .114); hong = np.where((abs(x) < .012) & (abs(y - ys) < .02) & (che > .06) & (z > .02))[0]; trong = set(hong.tolist()); h = list(trong)
    while h:
        for b_, _ in ke[h.pop()]:
            if b_ not in trong and not lo[b_]: trong.add(b_); h.append(b_)
    tr = np.zeros(len(U), bool); tr[list(trong)] = True; ho = tr.sum() == 0 or (y[tr] < ys - .06).any() or (z[tr] < -.03).any()
    sau = np.where(tr, sm(.0012, .0045, che), 0) if not ho else sm(.0012, .0045, che) * sm(rong * 1.2, rong * .95, abs(x)) * (abs(y - ys) < .019) * (z > .02)
    mau = 1 - sau[:, None] * (1 - np.array([.10, .025, .025]))
    return mo[inv], cuoi[inv], mau[inv], f"miệng rộng {rong * 2000:.0f} mm, cách mắt {(my - ys) * 1000:.0f} mm, mở {-mo[b[np.argmin(np.abs(U[b, 0]) + abs(U[b, 1] - ys))], 1] * 1000:.1f} mm, trong miệng {tr.sum()} điểm{' (loang ra ngoài)' if ho else ''}"


def them(j, B):
    """Trả về phần dữ liệu đã nối thêm và ghi chú; j được sửa tại chỗ."""
    def doc(i):
        a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]
        return np.frombuffer(B, KIEU[a["componentType"]], a["count"] * 3, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, 3).astype("f8")

    L = {}
    for m in j["meshes"]: L.setdefault(j["materials"][m["primitives"][0]["material"]]["name"].split(".")[0].lower(), m)
    if not all(k in L for k in ("da", "mat", "mi")): return B, "không đủ lưới da, mắt, mi"
    P = {k: doc(L[k]["primitives"][0]["attributes"]["POSITION"]) for k in ("da", "mat", "mi")}; D = {k: np.zeros_like(P[k]) for k in P}; liec = np.zeros_like(P["mat"]); ho = []
    for s in (1, -1):
        e_ = P["mat"][:, 0] * s > 0; E = P["mat"][e_]; c = (E.min(0) + E.max(0)) / 2; rong = np.ptp(E[:, 0]) / 2
        # mặt trước con mắt: z theo x, y, khớp bậc hai trên lớp ngoài cùng
        F = E[E[:, 2] > np.quantile(E[:, 2], .3)]; bac = lambda x, y: np.stack([x * x, y * y, x, y, np.ones_like(x)], 1); k = np.linalg.lstsq(bac(F[:, 0] - c[0], F[:, 1] - c[1]), F[:, 2], rcond=None)[0]
        ze = lambda x, y: bac(np.clip(x - c[0], -rong, rong), np.clip(y - c[1], -rong, rong)) @ k
        O = np.array([c[0], c[1], E[:, 2].max() - .0125])
        V = P["da"]; gan = (abs(V[:, 0] - c[0]) < rong * 1.25) & (abs(V[:, 1] - c[1]) < .03) & (V[:, 2] > ze(V[:, 0], V[:, 1]) - .0015); X, tr, du = [], [], []
        for x in np.linspace(c[0] - rong * .75, c[0] + rong * .75, 13):  # khe mắt: khoảng trống dọc lớn nhất
            y = np.sort(V[gan & (abs(V[:, 0] - x) < .0022) & (abs(V[:, 1] - c[1]) < .016), 1])
            if len(y) < 4: continue
            i = np.argmax(np.diff(y)); X.append(x); du.append(y[i]); tr.append(y[i + 1])
        if len(X) < 7: return B, "không thấy khe mắt"
        X = np.array(X) - c[0]; ft, fd = np.polyfit(X, tr, 2), np.polyfit(X, du, 2); ho.append(np.polyval(ft, 0) - np.polyval(fd, 0))
        if not .003 < ho[-1] < .017: return B, f"khe mắt lạ {ho[-1] * 1000:.1f} mm"
        for t in ("da", "mi"):
            V = P[t]; x = V[:, 0] - c[0]; q = np.clip(x, X[0] * 1.12, X[-1] * 1.12); yt, yd = np.polyval(ft, q), np.polyval(fd, q); y = V[:, 1]; khe = np.clip(yt - yd, 0, None)
            cung = (V[:, 0] * s > 0) & (abs(x) < rong * 1.7) & (V[:, 2] > O[2])
            w = sm(rong * 1.65, rong * 1.05, abs(x)) * cung
            if t == "da": w = w * sm(yt + .0125, yt + .0005, y) * (y > (yt + yd) / 2)
            else: w = w * (y > yd + khe * .45)
            dy = -w * (khe * 1.06 + .0009); wd = sm(rong * 1.4, rong * .8, abs(x)) * cung * sm(yd - .008, yd, y) * (y < (yt + yd) / 2) * (t == "da")
            dy = dy + wd * khe * .06; ddz = ze(V[:, 0], y + dy) - ze(V[:, 0], y); D[t][:, 1] += dy; D[t][:, 2] += np.where(w + wd > 0, ddz + .0015 * np.maximum(w, wd), 0)
        g = np.radians(9); r = E - O; liec[e_] = np.c_[r[:, 0] * np.cos(g) + r[:, 2] * np.sin(g), r[:, 1], -r[:, 0] * np.sin(g) + r[:, 2] * np.cos(g)] - r
    p = L["da"]["primitives"][0]; a = j["accessors"][p["indices"]]; v = j["bufferViews"][a["bufferView"]]; I = np.frombuffer(B, KIEU[a["componentType"]], a["count"], v.get("byteOffset", 0) + a.get("byteOffset", 0)).astype(int)
    M = mieng(P["da"], I, (P["mat"][:, 1].min() + P["mat"][:, 1].max()) / 2); ds = [("da", "nham", D["da"])]
    if not isinstance(M, str): ds += [("da", "noi", M[0]), ("da", "cuoi", M[1]), ("da", "", M[2])]
    ra = bytearray(B)
    for t, ten, d in ds + [("mi", "nham", D["mi"]), ("mat", "liec", liec)]:
        while len(ra) % 4: ra.append(0)
        d = d.astype("<f4"); j["bufferViews"].append({"buffer": 0, "byteOffset": len(ra), "byteLength": d.nbytes}); ra += d.tobytes()
        j["accessors"].append({"bufferView": len(j["bufferViews"]) - 1, "componentType": 5126, "count": len(d), "type": "VEC3", "min": [float(x) for x in d.min(0)], "max": [float(x) for x in d.max(0)]})
        m = L[t]; i = len(j["accessors"]) - 1
        if not ten: m["primitives"][0]["attributes"]["COLOR_0"] = i; continue
        m["primitives"][0].setdefault("targets", []).append({"POSITION": i}); m.setdefault("weights", []).append(0); m.setdefault("extras", {}).setdefault("targetNames", []).append(ten)
    return bytes(ra), f"khe mắt {ho[0] * 1000:.1f}/{ho[1] * 1000:.1f} mm, {M if isinstance(M, str) else M[3]}"
