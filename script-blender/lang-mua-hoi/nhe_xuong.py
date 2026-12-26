"""Bản nhẹ cho mẫu có xương (dân và thú làng quê, nghê con, tướng cờ): rút lưới, giữ nguyên xương, trọng số và mọi động tác.

Màu lấy từ màu đỉnh nhân với màu trung bình của ảnh, như các bản nhẹ khác. Bộ người ghép nhan-vat/nguoi-ghep không có bản nhẹ:
dong_goi.py ưu tiên mo-hinh-xa/, làm bản nhẹ cho nó thì người trong game cũng thô theo.

Chạy sau tao_dan_lang_que.py, tao_nghe_con.py hoặc script tướng cờ: python3 nhe_xuong.py  (chỉ vài mẫu: CHI="trau vit")
"""
import json
import os
import struct
import sys
from pathlib import Path

import bpy
import bmesh  # phải sau bpy khi chạy bằng python thường
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import chat
from thu_vien import kho

KIEU = {5120: "i1", 5121: "u1", 5122: "<i2", 5123: "<u2", 5125: "<u4", 5126: "<f4"}
SO = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}
HAN = {"dong-vat": 1600, "nhan-vat": 2600}
HAN_RIENG = {"ga-trong": 3400, "nghe-con": 3200}  # nhiều lông, bờm rời không rút được, hạn thấp quá thì thân bị rút nát thay
TAY = ("nhan-vat/nguoi-ghep/",)


def doc(J, B, i):
    a = J["accessors"][i]
    v, t, k = J["bufferViews"][a["bufferView"]], np.dtype(KIEU[a["componentType"]]), SO[a["type"]]
    x = np.ndarray((a["count"], k), t, B, v.get("byteOffset", 0) + a.get("byteOffset", 0), (v.get("byteStride", t.itemsize * k), t.itemsize))
    return x.astype("f8") / np.iinfo(t).max if a.get("normalized") else x.copy()


def rut(P, F, C, W, O, han):
    """Rút lưới trong Blender. W: trọng số theo từng xương (đỉnh x xương); O: số vật liệu từng tam giác. Trả về các mảng theo góc."""
    me = bpy.data.meshes.new("m")
    me.from_pydata(P.tolist(), [], F.tolist())
    me.polygons.foreach_set("material_index", O)
    for _ in range(O.max() + 1):
        me.materials.append(None)
    me.color_attributes.new("Mau", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.c_[C, np.ones(len(C))].astype("f4").ravel())
    o = bpy.data.objects.new("m", me)
    bpy.context.scene.collection.objects.link(o)
    for j in range(W.shape[1]):
        n = o.vertex_groups.new(name=str(j))
        for i in np.nonzero(W[:, j] > 0)[0]:
            n.add([int(i)], float(W[i, j]), "REPLACE")
    b = bmesh.new()
    b.from_mesh(me)
    bmesh.ops.remove_doubles(b, verts=b.verts, dist=.0004)
    b.to_mesh(me)
    b.free()
    if len(me.polygons) > han:
        m = o.modifiers.new("a", "DECIMATE")
        m.ratio, m.use_collapse_triangulate = han / len(me.polygons), True
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.set_sharp_from_angle(angle=np.radians(55))
    me.calc_loop_triangles()

    def lay(a, ten, k, kieu="f4"):
        q = np.empty(len(a) * k, kieu)
        a.foreach_get(ten, q)
        return q.reshape(-1, k)
    vi, T = lay(me.loops, "vertex_index", 1, "i4").ravel(), lay(me.loop_triangles, "loops", 3, "i4")
    N, V, C = lay(me.corner_normals, "vector", 3), lay(me.vertices, "co", 3), lay(me.color_attributes["Mau"].data, "color", 4)[:, :3]
    W2 = np.zeros((len(V), W.shape[1]))
    for v in me.vertices:
        for g in v.groups:
            W2[v.index, g.group] = g.weight
    return V[vi], N, C[vi], W2[vi], T, lay(me.loop_triangles, "material_index", 1, "i4").ravel()


def lam(duong):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    J, B = kho.doc_glb((kho.MO_HINH / f"{duong}.glb").read_bytes())
    dau = J["skins"][0]["joints"]
    ra, bv, ac, vl, truoc, sau = bytearray(), [], [], [], 0, 0

    def ghi(x, kieu, dich=None, chuan=False, **them):
        ra.extend(b"\0" * (-len(ra) % 4))
        x = np.ascontiguousarray(x)
        bv.append({"buffer": 0, "byteOffset": len(ra), "byteLength": x.nbytes, **({"target": dich} if dich else {})})
        ra.extend(x.tobytes())
        ma = next(k for k, t in KIEU.items() if np.dtype(t) == x.dtype)
        ac.append({"bufferView": len(bv) - 1, "componentType": ma, "count": len(x), "type": kieu, **({"normalized": True} if chuan else {}), **them})
        return len(ac) - 1

    doi = {}

    def chep(i):  # xương và động tác chép y nguyên
        if i not in doi:
            a = J["accessors"][i]
            doi[i] = ghi(doc(J, B, i) if not a.get("normalized") else doc(J, B, i).astype("f4"), a["type"], **{k: a[k] for k in ("min", "max") if k in a})
        return doi[i]

    for m in J["meshes"]:
        P, F, C, W, O, bat = [], [], [], [], [], 0
        for p in m["primitives"]:
            A, a = p["attributes"], J["materials"][p["material"]]
            o, _, ch = a["name"].partition(".")
            sang = a.get("emissiveFactor")
            o = "goc" if not ch and not sang else o  # tướng cờ đặt tên vật liệu kiểu cũ: gộp hết, chừa phần phát sáng
            if o not in [v["name"] for v in vl]:
                vl.append({"name": o, "doubleSided": True, "pbrMetallicRoughness": {"baseColorFactor": [1, 1, 1, 1], "roughnessFactor": .8, "metallicFactor": 0}, **({"emissiveFactor": sang} if sang else {})})
            x, f = doc(J, B, A["POSITION"]), a["pbrMetallicRoughness"].get("baseColorFactor", (1, 1, 1, 1))
            c = doc(J, B, A["COLOR_0"])[:, :3] * chat.trung_binh(ch) * np.array(f[:3])
            w, j, day = doc(J, B, A["WEIGHTS_0"]).astype("f8"), doc(J, B, A["JOINTS_0"]).astype("i8"), np.zeros((len(x), len(dau)))
            for k in range(4):
                np.add.at(day, (np.arange(len(x)), j[:, k]), w[:, k])
            i = doc(J, B, p["indices"]).ravel().astype("i8").reshape(-1, 3)
            P.append(x), C.append(np.clip(c, 0, 1)), W.append(day), F.append(i + bat), O.append(np.full(len(i), [v["name"] for v in vl].index(o)))
            bat += len(x)
        F = np.concatenate(F)
        V, N, C, W, T, O = rut(np.concatenate(P), F, np.concatenate(C), np.concatenate(W), np.concatenate(O), HAN_RIENG.get(duong.split("/")[-1], HAN[duong.split("/")[0]]))
        truoc, sau, m["primitives"] = truoc + len(F), sau + len(T), []
        for o in np.unique(O):
            g, t = np.unique(T[O == o], return_inverse=True)
            d = np.c_[V[g], N[g], C[g], W[g]].round(5)
            _, dai_dien, ve = np.unique(d, axis=0, return_index=True, return_inverse=True)  # đỉnh trùng hệt thì dùng chung
            g, t = g[dai_dien], ve.ravel()[t.ravel()]
            k = np.argsort(-W[g], 1)[:, :4]
            w = np.take_along_axis(W[g], k, 1)
            assert (w.sum(1) > 0).all(), f"{duong}: có đỉnh không gắn xương"
            w = (w / w.sum(1, keepdims=True)).astype("<f4")
            v = V[g].astype("<f4")
            m["primitives"].append({"attributes": {
                "POSITION": ghi(v, "VEC3", 34962, min=v.min(0).tolist(), max=v.max(0).tolist()), "NORMAL": ghi(N[g].astype("<f4"), "VEC3", 34962),
                "COLOR_0": ghi(np.round(np.c_[np.clip(C[g], 0, 1), np.ones(len(g))] * 65535).astype("<u2"), "VEC4", 34962, True),
                "JOINTS_0": ghi(np.where(w > 0, k, 0).astype("u1"), "VEC4", 34962), "WEIGHTS_0": ghi(w, "VEC4", 34962)},
                "indices": ghi(t.astype("<u2" if len(g) < 65536 else "<u4")[:, None], "SCALAR", 34963), "material": int(o)})
    for s in J["skins"]:
        s["inverseBindMatrices"] = chep(s["inverseBindMatrices"])
    for a in J.get("animations", []):
        for s in a["samplers"]:
            s["input"], s["output"] = chep(s["input"]), chep(s["output"])
    for k in ("images", "textures", "samplers", "extensionsUsed", "extensionsRequired"):
        J.pop(k, None)
    ra.extend(b"\0" * (-len(ra) % 4))
    J.update(materials=vl, accessors=ac, bufferViews=bv, buffers=[{"byteLength": len(ra)}])
    h = json.dumps(J, ensure_ascii=False, separators=(",", ":")).encode()
    h += b" " * (-len(h) % 4)
    kho.ghi_file(kho.XA / f"{duong}.glb", struct.pack("<4sII", b"glTF", 2, 28 + len(h) + len(ra)) + struct.pack("<I4s", len(h), b"JSON") + h + struct.pack("<I4s", len(ra), b"BIN\0") + bytes(ra))
    print("XONG", duong, truoc, "còn", sau, "tam giác,", (28 + len(h) + len(ra)) // 1024, "KB", flush=True)


if __name__ == "__main__":
    chi = os.environ.get("CHI", "").split()
    for p in sorted({p for ds in kho.doc_danh_muc()["bo"].values() for p in ds}):
        f = kho.MO_HINH / f"{p}.glb"
        if not p.startswith(TAY) and f.exists() and (not chi or p.rsplit("/", 1)[-1] in chi) and json.loads(kho.doc_dau(f)).get("skins"):
            lam(p)
