"""Bản nhẹ cho 100 mô hình thương hiệu và bộ Làng mẫu, để game vẽ khi đứng xa.

Mỗi cửa hàng có 20 tới 100 nghìn tam giác và hơn 40 vật liệu, đứng xa không cần tới. Script này lấy màu của ảnh gắn vào đỉnh,
bỏ mảnh nhỏ, rút lưới còn vài nghìn tam giác với một hoặc hai vật liệu, rồi ghi vào mo-hinh-xa/ cùng tên.
Biển hiệu chia ô lưới và lấy màu từng ô nên đứng xa vẫn nhận ra. Chạy lại sau lam-dep/lam.py hoặc lang-mau/dung.py.

Chạy: python3 nhe_hang.py  (chỉ vài mẫu: CHI="ngoc-lan vua-nang")
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thu_vien
from thu_vien import *
from xe_hang import mau_goc

XE = ("o-to-sang", "o-to-pho-thong", "xe-may", "van-tai")
BIEN = {"bien-ngang": (40, 10), "bien-vuong": (12, 12), "tem-ngang": (16, 5), "tem-vuong": (8, 8), "menu": (8, 6), "menu-pho": (8, 6)}  # số ô lưới lấy màu
BONG = {"thep": .42, "chrome": .42, "bac": .45, "mam": .5, "guong": .35, "dong": .6, "son-bong": .8}  # kim loại phản chiếu trời đất nên trông sẫm hơn màu gốc
HAN_NGOAI, HAN_TRONG = 3400, 500


def lay(a, ten, k, kieu="f4"):
    q = np.empty(len(a) * k, kieu)
    a.foreach_get(ten, q)
    return q.reshape(-1, k)


def tach_manh(P, T):
    """Số hiệu mảnh rời của từng tam giác; đỉnh trùng chỗ coi là một."""
    _, V = np.unique(np.round(P * 5000).astype("i8"), axis=0, return_inverse=True)
    F, s = V.ravel()[T], np.arange(V.max() + 1)
    while True:
        m = s[F].min(1)
        t = s.copy()
        for i in range(3):
            np.minimum.at(t, F[:, i], m)
        t = t[t]
        if (t == s).all():
            return s[F[:, 0]]
        s = t


def bien_mau(P, UV, anh, so, he):
    """Tấm biển phẳng chia ô: mỗi ô bốn đỉnh, màu lấy ở giữa ô."""
    nx, ny = so
    tam = P[:, :].mean(0)
    A = np.linalg.lstsq(np.c_[UV, np.ones(len(UV))], P, rcond=None)[0]  # vị trí theo UV
    (u0, v0), (u1, v1) = UV.min(0), UV.max(0)
    V, F, C, h, w = [], [], [], *anh.shape[:2]
    for i in range(nx):
        for j in range(ny):
            q = [(u0 + (u1 - u0) * (i + a) / nx, v0 + (v1 - v0) * (j + b) / ny) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
            o = anh[int(q[0][1] % 1 * h):max(int(q[2][1] % 1 * h), int(q[0][1] % 1 * h) + 1), int(q[0][0] % 1 * w):max(int(q[2][0] % 1 * w), int(q[0][0] % 1 * w) + 1)]
            F.append([len(V) + k for k in range(4)])
            V += [np.array([*k, 1]) @ A for k in q]
            C += [(o.reshape(-1, 3).mean(0) if o.size else anh.reshape(-1, 3).mean(0)) * he] * 4
    n = np.cross(V[1] - V[0], V[2] - V[0])
    return np.array(V), F, np.array(C), n, tam


def tan_la(P, c):
    """Thẻ lá cắt nền thành các khối tán phồng: gom tâm thẻ thành cụm, mỗi cụm một quả cầu méo."""
    tam = P.mean(1)
    so = int(np.clip(len(tam) / 14, 4, 16))
    G = tam[np.linspace(0, len(tam) - 1, so).astype(int)]
    for _ in range(12):
        gan = ((tam[:, None] - G) ** 2).sum(2).argmin(1)
        G = np.array([tam[gan == i].mean(0) if (gan == i).any() else G[i] for i in range(so)])
    V0, F0 = thu_vien._cau(1)
    the = np.linalg.norm(P - tam[:, None], axis=2).mean()
    ra, mau_ = [], []
    for i in range(so):
        if (gan == i).sum() < 3:
            continue
        r = tam[gan == i].std(0) * 1.35 + the * .45
        V = G[i] + V0 * r * (1 + .12 * np.sin(np.arange(len(V0)) * 2.4)[:, None])
        sang = .72 + .4 * np.clip((V[:, 2] - tam[:, 2].min()) / max(np.ptp(tam[:, 2]), .1), 0, 1)  # dưới tán tối hơn
        ra.append(V[np.array(F0)])
        mau_.append((np.median(c[gan == i].reshape(-1, 3), axis=0) * sang[:, None])[np.array(F0)])
    return np.concatenate(ra), np.concatenate(mau_)


def mau_la(m, UV):
    """Màu lá của từng thẻ: lấy vài điểm trong mỗi tam giác, bỏ điểm rơi vào nền trong suốt."""
    x = next((x for x in m.node_tree.nodes if x.type == "TEX_IMAGE" and x.image and x.image.channels == 4), None)
    if not x:
        return np.ones((len(UV), 3))
    w, h = x.image.size
    q = np.empty(w * h * 4, "f4")
    x.image.pixels.foreach_get(q)
    q = q.reshape(h, w, 4)
    B = np.random.default_rng(1).dirichlet((1, 1, 1), 24)
    D = np.einsum("bk,tkc->tbc", B, UV) % 1
    q = q[np.minimum((D[..., 1] * h).astype(int), h - 1), np.minimum((D[..., 0] * w).astype(int), w - 1)]
    a = (q[..., 3] > .5)[..., None]
    q = np.where(q[..., :3] <= .04045, q[..., :3] / 12.92, ((q[..., :3] + .055) / 1.055) ** 2.4)
    tb = (q * a).sum((0, 1)) / max(a.sum(), 1)
    return np.where(a.any(1), (q * a).sum(1) / np.maximum(a.sum(1), 1), tb)


def doc_anh(m):
    b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Base Color"]
    x = next((x for x in m.node_tree.nodes if x.type == "TEX_IMAGE" and x.image and any(l.to_socket.name in ("Base Color", "A", "B") for l in x.outputs["Color"].links)), None)
    if not x:
        return None
    w, h = x.image.size
    q = np.empty(w * h * x.image.channels, "f4")
    x.image.pixels.foreach_get(q)
    q = q.reshape(h, w, -1)[..., :3]
    return np.where(q <= .04045, q / 12.92, ((q + .055) / 1.055) ** 2.4)


def rut(V, F, C, O, han, ten, bo=.05):
    """Bỏ mảnh nhỏ tới gần hạn mức rồi rút lưới. V theo đỉnh, F tam giác, C màu theo góc, O tên ô theo tam giác."""
    s = tach_manh(V, F)
    so, vt, dem = np.unique(s, return_inverse=True, return_counts=True)
    Q = V[F]
    lo, hi = np.full((len(so), 3), 1e9), np.full((len(so), 3), -1e9)
    np.minimum.at(lo, vt, Q.min(1))
    np.maximum.at(hi, vt, Q.max(1))
    k = np.sort(hi - lo, axis=1)
    kich, co = np.sqrt(k[:, 2] * np.maximum(k[:, 1], .01)), np.ptp(V, axis=0).max()
    ng = co * .008
    while dem[kich >= ng].sum() > han * 2.2 and ng < co * bo:
        ng *= 1.2
    g = (kich >= ng)[vt]
    F, C, O = F[g], C[g], O[g]
    dung, F2 = np.unique(F, return_inverse=True)
    me = bpy.data.meshes.new(ten)
    me.from_pydata(V[dung].tolist(), [], F2.reshape(-1, 3).tolist())
    ds = sorted(set(O), key=lambda s: (s != "goc", s))
    for t in ds:
        me.materials.append(bpy.data.materials.get(t) or vat_lieu(t))
    me.polygons.foreach_set("material_index", [ds.index(t) for t in O])
    a = me.color_attributes.new("Mau", "FLOAT_COLOR", "CORNER")
    a.data.foreach_set("color", np.c_[np.clip(C.reshape(-1, 3), 0, 1), np.ones(len(C) * 3)].astype("f4").ravel())
    me.color_attributes.active_color_name = "Mau"
    import bmesh
    b = bmesh.new()
    b.from_mesh(me)
    bmesh.ops.remove_doubles(b, verts=b.verts, dist=.0008)
    b.to_mesh(me)
    b.free()
    tg = len(me.polygons)
    if tg > han:
        o = bpy.data.objects.new(ten, me)
        bpy.context.scene.collection.objects.link(o)
        m = o.modifiers.new("a", "DECIMATE")
        m.ratio, m.use_collapse_triangulate = han / tg, True
        me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.set_sharp_from_angle(angle=math.radians(40))
    o = bpy.data.objects.new(ten, me)  # mặt to quyết định pháp tuyến, nếu không mép vát làm cả bức tường loang bóng
    bpy.context.scene.collection.objects.link(o)
    m = o.modifiers.new("a", "WEIGHTED_NORMAL")
    m.keep_sharp, m.weight = True, 100
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    return thu_vien._manh_glb(me, True)


def lam(duong):
    loai, ten = duong.split("/")[1:]
    que = not duong.startswith("thuong-hieu")
    don_canh()
    bpy.ops.import_scene.gltf(filepath=str(kho.MO_HINH / f"{duong}.glb"))
    bpy.context.view_layer.update()
    noi_nha = duong.startswith("nha-cua")
    phan, bien, goc = {0: [], 1: [], 2: [], 3: []}, [], 0
    for o in bpy.context.scene.objects:
        if o.type != "MESH":
            continue
        me = o.data
        me.calc_loop_triangles()
        P = lay(me.vertices, "co", 3)
        M = np.array(o.matrix_world)
        P = P @ M[:3, :3].T + M[:3, 3]
        C, vi = mau_goc(me, .3), lay(me.loops, "vertex_index", 1, "i4").ravel()
        T, mi = lay(me.loop_triangles, "loops", 3, "i4"), lay(me.loop_triangles, "material_index", 1, "i4").ravel()
        vl = [m.name.split(".")[0] for m in me.materials]
        goc += len(T)
        for i, t in enumerate(vl):
            g = T[mi == i]
            if not len(g) or t in ("huy-hieu", "ten-hang", "trong"):
                continue
            if t in BIEN and (anh := doc_anh(me.materials[i])) is not None:
                uv = lay(me.uv_layers[0].data, "uv", 2)
                for q in range(0, len(g), 2):  # mỗi mặt biển hai tam giác
                    l = np.unique(g[q:q + 2])
                    V, F, c, n, _ = bien_mau(P[vi[l]], uv[l], anh, BIEN[t], 1)
                    that = np.cross(P[vi[g[q, 1]]] - P[vi[g[q, 0]]], P[vi[g[q, 2]]] - P[vi[g[q, 0]]])
                    bien.append((V, F if n @ that > 0 else [f[::-1] for f in F], c, that / np.linalg.norm(that)))
                continue
            trong = o.name.startswith("ruot-")
            if que and t == "la":
                a = me.color_attributes[0]
                q = lay(a.data, "color", 4)[:, :3]
                V, c = tan_la(P[vi[g]], (q[vi] if a.domain == "POINT" else q)[g] * mau_la(me.materials[i], lay(me.uv_layers[0].data, "uv", 2)[g])[:, None])
                phan[2].append((V, c, np.full(len(V), "goc")))
                continue
            c = C[g] * BONG.get(t, 1) * (.4 if trong else 1)  # trong nhà tối hơn ngoài nắng
            if t.startswith("kinh") and loai not in XE:
                if trong:
                    continue
                c = np.full_like(c, 1) * mau("#2b3236")  # kính cửa hàng thành tấm sẫm, đứng xa không nhìn xuyên
            if loai not in XE and t.startswith(("vua-min", "be-tong", "gach", "voi") if que else ("vua-min", "be-tong", "gach")):  # mảng tường, sàn to: để một màu, vì bóng khe ở góc cửa sổ rút lưới xong thành vệt chéo
                roi, c = tach_manh(P[vi[g]].reshape(-1, 3), np.arange(g.size).reshape(-1, 3)), c.copy()
                for r in np.unique(roi):
                    c[roi == r] = np.percentile(c[roi == r].reshape(-1, 3), 80, axis=0)
            if t == "la":  # thẻ lá mất phần cắt nền, để sẫm hơn cho đỡ bệt
                c = c * .75
            sang = t in ("den-trang", "den-hau", "den", "bang-den")
            if que and noi_nha:  # chi tiết vụn đứng xa không thấy thì bỏ; ô kính, nền tối sau cửa là tấm phẳng thì giữ nguyên, rút lưới sẽ mất nửa ô
                roi, giu, phang = tach_manh(P[vi[g]].reshape(-1, 3), np.arange(g.size).reshape(-1, 3)), np.ones(len(g), bool), np.zeros(len(g), bool)
                for r in np.unique(roi):
                    k = roi == r
                    q = P[vi[g[k]]].reshape(-1, 3)
                    d = np.sort(np.ptp(q, 0))
                    if d[2] < .3 or d[1] < .07 and d[2] < 1.2:
                        giu[k] = False
                    elif k.sum() <= 4 and d[0] < .02 and d[1] > .15:  # kể cả tấm hai mặt
                        phang[k] = True
                if phang.any():
                    phan[3].append((P[vi[g[phang]]], c[phang], np.full(phang.sum(), "goc")))
                g, c = g[giu & ~phang], c[giu & ~phang]
                if not len(g):
                    continue
            phan[2 if t in ("vai-nen", "vai-nhan") and not trong else int(trong)].append((P[vi[g]], c, np.full(len(g), "den" if sang else "goc")))
    ra = {}
    for k, han in ((0, (4500 if "/cong-cong/" in duong else 3200 if noi_nha else 700) if que else HAN_NGOAI if loai not in XE else 4500), (1, HAN_TRONG), (2, 1200), (3, 10 ** 6)):  # vải mái hiên có sọc, rút lưới là nát sọc
        if not phan[k]:
            continue
        V = np.concatenate([p[0] for p in phan[k]])
        m = rut(V.reshape(-1, 3), np.arange(len(V) * 3).reshape(-1, 3), np.concatenate([p[1] for p in phan[k]]), np.concatenate([p[2] for p in phan[k]]), han, ten, .012 if loai in XE else .05)
        for t, q in m.items():
            ra.setdefault(t, []).append(q)
    for V, F, c, n in bien:
        doi = lambda a: np.stack([a[:, 0], a[:, 2], -a[:, 1]], 1)
        ra.setdefault("goc", []).append((doi(V), doi(np.tile(n, (len(V), 1))), np.zeros((len(V), 2)), c, np.array([[f[0], f[1], f[2], f[0], f[2], f[3]] for f in F]).ravel()))
    gop = {}
    for t, ds in ra.items():
        d = np.cumsum([0] + [len(q[0]) for q in ds])
        gop[t] = tuple(np.concatenate([q[i] for q in ds]).astype("f4") for i in range(4)) + (np.concatenate([q[4] + d[i] for i, q in enumerate(ds)]),)
    kho.ghi_file(kho.XA / f"{duong}.glb", bang_chat.ghi_glb(ten, gop, 3, None, xa=True))
    print("XONG", duong, goc, "còn", sum(len(q[4]) // 3 for q in gop.values()), "tam giác", flush=True)


if __name__ == "__main__":
    chi = os.environ.get("CHI", "").split()
    ds = [f"thuong-hieu/{f.parent.name}/{f.stem}" for f in sorted((kho.MO_HINH / "thuong-hieu").glob("*/*.glb")) if f.parent.name != "khuon"]
    for p in ds + kho.doc_danh_muc()["bo"]["lang-mau"]:
        if not chi or p.rsplit("/", 1)[-1] in chi:
            lam(p)
