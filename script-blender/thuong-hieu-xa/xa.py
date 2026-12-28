"""Dựng bản nhẹ nhìn từ xa cho mô hình thương hiệu: một khối, một ảnh màu, một ảnh đèn.
blender -b --python xa.py -- <gốc có mo-hinh/thuong-hieu> <folder ảnh chụp 5 phía> <folder ra> [loai/ma ...]
Ảnh chụp do chup.html tạo ra. Ảnh ghép do xa_anh.py chuẩn bị trước (cần PIL)."""
import sys, json, struct, math, time, hashlib
from pathlib import Path
import numpy as np
import bpy, bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree

GOC, CHUP, RA, *CHI = sys.argv[sys.argv.index("--") + 1:]
GOC, CHUP, RA = Path(GOC), Path(CHUP), Path(RA)
O = {"F": (0, 0, .6, .52), "B": (.6, 0, 1, .52), "L": (0, .52, .36, 1), "R": (.36, .52, .72, 1), "T": (.72, .52, 1, 1)}
HUONG = {"F": (0, 0, 1), "B": (0, 0, -1), "L": (-1, 0, 0), "R": (1, 0, 0), "T": (0, 1, 0)}
NHA = {"ca-phe", "tra-sua", "an-nhanh", "pho-bun", "thoi-trang", "sieu-thi"}
nho = {}


def doc_glb(p):
    b = p.read_bytes()
    n = struct.unpack("<I", b[12:16])[0]
    return json.loads(b[20:20 + n]), b[28 + n:] if len(b) > 28 + n else b""


def luoi(p):
    """Trả về các phần (đỉnh theo toạ độ glTF, tam giác, tên vật liệu, alpha, thuộc ruột quán?)."""
    j, _ = doc_glb(p)
    B = []
    for b in j["buffers"]:
        q = (p.parent / b["uri"]).resolve()
        if q not in nho:
            nho[q] = q.read_bytes()
        B.append(nho[q])
    KT = {5126: ("<f4", 4), 5123: ("<u2", 2), 5125: ("<u4", 4), 5121: ("u1", 1)}

    def lay(i):
        a = j["accessors"][i]
        v = j["bufferViews"][a["bufferView"]]
        k = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[a["type"]]
        return np.frombuffer(B[v["buffer"]], KT[a["componentType"]][0], a["count"] * k, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k)
    ra = []

    def di(i, M, ruot):
        n = j["nodes"][i]
        L = np.eye(4)
        if "matrix" in n:
            L = np.array(n["matrix"]).reshape(4, 4).T
        else:
            x, y, z, w = n.get("rotation", (0, 0, 0, 1))
            L[:3, :3] = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]) * np.array(n.get("scale", (1, 1, 1)))
            L[:3, 3] = n.get("translation", (0, 0, 0))
        M = M @ L
        ruot = ruot or n.get("name", "").startswith("ruot-")
        if "mesh" in n:
            for q in j["meshes"][n["mesh"]]["primitives"]:
                m = j["materials"][q["material"]]
                V = lay(q["attributes"]["POSITION"]) @ M[:3, :3].T + M[:3, 3]
                F = lay(q["indices"]).reshape(-1, 3).astype(int)
                if np.linalg.det(M[:3, :3]) < 0:
                    F = F[:, ::-1]
                ra.append((V, F, m["name"], m.get("alphaMode"), ruot))
        for c in n.get("children", ()):
            di(c, M, ruot)
    for i in j["scenes"][0]["nodes"]:
        di(i, np.eye(4), False)
    return ra


def han(V, F, eps=1e-4):
    _, a, b = np.unique(np.round(V / eps).astype(np.int64), axis=0, return_index=True, return_inverse=True)
    F = b.ravel()[F]
    F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
    return V[a], F


def manh(n, F):
    """Số hiệu mảnh rời của từng tam giác."""
    c = np.arange(n)
    while True:
        m = c[F].min(1)
        d = c.copy()
        for k in range(3):
            np.minimum.at(d, F[:, k], m)
        d = d[d]
        if (d == c).all():
            return c[F[:, 0]]
        c = d


def tan_la(V, F, o):
    """Gom các tấm lá thành vài khối lồi, để từ xa vẫn ra tán cây."""
    V, F = han(V, F)
    P = V[np.unique(F)]
    k = np.floor(P / o).astype(int)
    RV, RF, n = [], [], 0
    for q in np.unique(k, axis=0):
        A = P[(k == q).all(1)]
        if len(A) < 8:
            continue
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1)
        bm.verts.index_update()
        RV.append(A.mean(0) + np.array([v.co for v in bm.verts]) * np.clip(A.std(0) * 1.75, o * .3, o * .8))
        RF.append(np.array([[v.index for v in f.verts] for f in bm.faces]) + n)
        n += len(bm.verts)
        bm.free()
    return (np.concatenate(RV), np.concatenate(RF)) if RV else (np.zeros((0, 3)), np.zeros((0, 3), int))


def rut(V, F, dich):
    """Rút lưới xuống khoảng dich tam giác."""
    if len(F) <= dich:
        return V, F
    me = bpy.data.meshes.new("t")
    me.from_pydata(V.tolist(), [], F.tolist())
    o = bpy.data.objects.new("t", me)
    bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o
    m = o.modifiers.new("d", "DECIMATE")
    m.ratio = dich / len(F)
    q = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
    e = q.to_mesh()
    e.calc_loop_triangles()
    A, B = np.array([v.co for v in e.vertices]), np.array([t.vertices[:] for t in e.loop_triangles])
    q.to_mesh_clear()
    bpy.data.objects.remove(o)
    bpy.data.meshes.remove(me)
    return A, B


def cat(V, F, giu):
    F = F[giu]
    u, i = np.unique(F, return_inverse=True)
    return V[u], i.reshape(-1, 3)


def mau_diem(t):
    """Vài điểm trên tam giác, tam giác càng to càng nhiều điểm."""
    d = max(np.linalg.norm(t[1] - t[0]), np.linalg.norm(t[2] - t[0]), np.linalg.norm(t[2] - t[1]))
    k = 1 if d < .15 else 3 if d < .6 else 6
    return [t[0] * a + t[1] * b + t[2] * (1 - a - b) for i in range(k) for j in range(k - i) for a, b in [((i + 1 / 3) / k, (j + 1 / 3) / k)]]


def lam(ma):
    loai, ten = ma.split("/")
    t0 = time.time()
    lo, hi = (np.array(x) for x in json.loads((CHUP / f"{loai}__{ten}__hop.json").read_text()))
    ds = luoi(GOC / f"mo-hinh/thuong-hieu/{ma}.glb")
    nha = (hi - lo)[1] > 3.3 and loai in NHA
    goc = sum(len(q[1]) for q in ds)
    # nhiều mẫu chung một hình khối, chỉ khác màu: tính một lần rồi cất lại
    q = hashlib.sha1(repr((nha, loai == "xe-may", lo.round(4).tolist(), hi.round(4).tolist())).encode())
    for V, F, vl, al, ruot in ds:
        q.update(V.astype("<f4").tobytes() + F.astype("<i4").tobytes() + repr((al, ruot, vl.startswith("kinh"), vl == "bong-khe")).encode())
    kho = CHUP / f"khoi-{q.hexdigest()[:16]}.npz"
    if kho.exists():
        k = np.load(kho)
        ghi(ma, k["V"], k["N"], k["U"], k["I"], .85 if nha else .3)
        return print(f"XA {ma} dung lai {len(k['I']) // 3}", flush=True)
    dac, la, n, m = [], [], 0, 0
    for V, F, vl, al, ruot in ds:
        if ruot or vl == "bong-khe":
            continue
        (la if al == "MASK" else dac).append((V, F))
    noi = lambda D: (np.concatenate([v for v, _ in D]), np.concatenate([f + k for (_, f), k in zip(D, np.cumsum([0] + [len(v) for v, _ in D[:-1]]))]))
    V, F = han(*noi(dac))
    # bỏ mảnh quá nhỏ
    c = manh(len(V), F)
    nguong = .22 if nha else .035 if loai == "xe-may" else .06
    u, inv = np.unique(c, return_inverse=True)
    a, b = np.full((len(u), 3), 1e9), np.full((len(u), 3), -1e9)
    for k in range(3):
        np.minimum.at(a, inv, V[F[:, k]])
        np.maximum.at(b, inv, V[F[:, k]])
    V, F = cat(V, F, (np.linalg.norm(b - a, axis=1) > nguong)[inv])
    # phông sau cửa: ảnh chụp mặt trước đã có sẵn cảnh trong quán
    ruot, phong = [v for v, _, _, _, r in ds if r], None
    if ruot:
        q = np.concatenate(ruot)
        a, b = q.min(0), q.max(0)
        k = [v[:, 2] for v, _, t, _, r in ds if not r and t.startswith("kinh")]
        z = (float(np.median(np.concatenate(k))) if k else b[2] - 1.6) - .35
        F = np.concatenate([F, np.array([[0, 1, 2], [0, 2, 3]]) + len(V)])
        phong = np.array([[a[0], a[1], z], [b[0], a[1], z], [b[0], b[1], z], [a[0], b[1], z]])
        V = np.concatenate([V, phong])
    # bỏ mặt không ai nhìn thấy từ ngoài
    cay = BVHTree.FromPolygons([tuple(v) for v in V], [tuple(map(int, f)) for f in F])
    T = V[F]
    N = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
    H = [np.array((math.sin(p) * math.cos(t), math.sin(t), math.cos(p) * math.cos(t))) for t in (.03, .3, .75) for p in np.arange(12) * math.tau / 12] + [np.array((0, 1., 0))]
    ra = np.zeros(len(F), bool)
    G = [mau_diem(t) for t in T]
    for i in range(len(F)):
        for h in H:
            s = N[i] @ h
            if abs(s) < .05:
                continue
            if any(cay.ray_cast(Vector(g + N[i] * math.copysign(.002, s) + h * .001), Vector(h))[0] is None for g in G[i]):
                ra[i] = True
                break
    if phong is not None:
        ra[-2:] = False
    V, F = cat(V, F, ra)
    dich = 3000 if nha else 4500
    con = len(F)
    V, F = rut(V, F, dich)
    if phong is not None:  # phông giữ nguyên, không rút
        F = np.concatenate([F, np.array([[0, 1, 2], [0, 2, 3]]) + len(V)])
        V = np.concatenate([V, phong])
    if la:
        L = tan_la(*noi(la), .5 if nha else .35)
        L = rut(*L, 900) if len(L[1]) else L
        F = np.concatenate([F, L[1] + len(V)])
        V = np.concatenate([V, L[0]])
    # chọn phía chụp cho từng mặt
    T = V[F]
    N = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    S = np.linalg.norm(N, axis=1)
    ok = S > 1e-9
    F, T, N = F[ok], T[ok], N[ok] / S[ok][:, None]
    cay = BVHTree.FromPolygons([tuple(v) for v in V], [tuple(map(int, f)) for f in F])
    G = [mau_diem(t) for t in T]
    P = np.empty(len(F), "U1")
    for i in range(len(F)):
        thu = sorted(HUONG, key=lambda k: -(N[i] @ np.array(HUONG[k])))
        P[i] = "F" if thu[0] == "T" else thu[0]
        for k in thu[:3]:
            h = np.array(HUONG[k])
            if N[i] @ h < .12:
                break
            if sum(cay.ray_cast(Vector(g + N[i] * .004 + h * .004), Vector(h))[0] is None for g in G[i]) * 3 >= len(G[i]):
                P[i] = k
                break
    s, g = hi - lo, 4 / 1024

    def uv(p, k):
        x, y, z = ((p - lo) / s).T
        a = {"F": (x, 1 - y), "B": (1 - x, 1 - y), "L": (z, 1 - y), "R": (1 - z, 1 - y), "T": (x, z)}[k]
        x0, y0, x1, y1 = O[k]
        return np.stack([x0 + g + np.clip(a[0], 0, 1) * (x1 - x0 - 2 * g), y0 + g + np.clip(a[1], 0, 1) * (y1 - y0 - 2 * g)], -1)
    # pháp tuyến: gộp các mặt kề lệch nhau dưới 45 độ
    ke = [[] for _ in V]
    for i, f in enumerate(F):
        for v in f:
            ke[v].append(i)
    A_ = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1)
    dinh, RV, RN, RU, RI = {}, [], [], [], []
    for i, f in enumerate(F):
        U = uv(V[f], P[i])
        for c_, v in enumerate(f):
            q = [e for e in ke[v] if N[e] @ N[i] > .7]
            nn = (N[q] * A_[q][:, None]).sum(0)
            nn /= np.linalg.norm(nn) + 1e-12
            k = (int(v), P[i], *np.round(nn * 40).astype(int))
            if k not in dinh:
                dinh[k] = len(RV)
                RV.append(V[v]); RN.append(nn); RU.append(U[c_])
            RI.append(dinh[k])
    RV, RN, RU, RI = (*(np.array(x, "<f4") for x in (RV, RN, RU)), np.array(RI, "<u2" if len(RV) < 65535 else "<u4"))
    np.savez(kho, V=RV, N=RN, U=RU, I=RI)
    ghi(ma, RV, RN, RU, RI, .85 if nha else .3)
    print(f"XA {ma} {goc} -> loc {con} -> {len(RI) // 3} tam giac, {len(RV)} dinh, {time.time() - t0:.1f}s", flush=True)


def ghi(ma, V, N, U, I, nham):
    khuc, bv = b"", []

    def them(b, **k):
        nonlocal khuc
        khuc += b"\0" * (-len(khuc) % 4)
        bv.append(dict(buffer=0, byteOffset=len(khuc), byteLength=len(b), **k))
        khuc += b
        return len(bv) - 1
    a = [dict(bufferView=them(V.tobytes(), target=34962), componentType=5126, count=len(V), type="VEC3", min=V.min(0).tolist(), max=V.max(0).tolist()),
         dict(bufferView=them(N.tobytes(), target=34962), componentType=5126, count=len(V), type="VEC3"),
         dict(bufferView=them(U.tobytes(), target=34962), componentType=5126, count=len(V), type="VEC2"),
         dict(bufferView=them(I.tobytes(), target=34963), componentType=5123 if I.dtype.itemsize == 2 else 5125, count=len(I), type="SCALAR")]
    f = ma.replace("/", "__")
    anh = [dict(bufferView=them((CHUP / "nho" / f"{f}__{k}.jpg").read_bytes()), mimeType="image/jpeg", name=k) for k in ("mau", "den")]
    ten = ma.split("/")[1]
    j = dict(asset=dict(version="2.0", generator="BlenderAI thuong-hieu-xa"), scene=0, scenes=[dict(nodes=[0])], nodes=[dict(mesh=0, name=ten + "-xa")],
             meshes=[dict(name=ten + "-xa", primitives=[dict(attributes=dict(POSITION=0, NORMAL=1, TEXCOORD_0=2), indices=3, material=0)])], accessors=a, bufferViews=bv, buffers=[None],
             samplers=[dict(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)], images=anh, textures=[dict(source=0, sampler=0), dict(source=1, sampler=0)],
             materials=[dict(name="xa", pbrMetallicRoughness=dict(baseColorTexture=dict(index=0), metallicFactor=0, roughnessFactor=nham), emissiveTexture=dict(index=1), emissiveFactor=[1, 1, 1], extensions=dict(KHR_materials_emissive_strength=dict(emissiveStrength=2)))], extensionsUsed=["KHR_materials_emissive_strength"])
    khuc += b"\0" * (-len(khuc) % 4)
    j["buffers"] = [dict(byteLength=len(khuc))]
    J = json.dumps(j, separators=(",", ":")).encode()
    J += b" " * (-len(J) % 4)
    p = RA / f"{ma}.glb"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(struct.pack("<III", 0x46546C67, 2, 28 + len(J) + len(khuc)) + struct.pack("<II", len(J), 0x4E4F534A) + J + struct.pack("<II", len(khuc), 0x004E4942) + khuc)


for ma in CHI or [f"{h['loai']}/{h['ma']}" for h in json.loads((GOC / "thuong-hieu/danh-sach.json").read_text("utf-8"))]:
    lam(ma)
