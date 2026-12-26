"""Khuôn và mẫu của hãng. Khuôn là mô hình đã nướng ảnh, dùng chung cho nhiều hãng; mẫu của hãng chỉ ghi màu, logo và dùng khuôn nào.

Nhờ vậy 100 mẫu không phải chép lại 100 lần lưới và ảnh: file .glb của hãng nặng vài chục KB, đọc lưới từ  mo-hinh/thuong-hieu/khuon/.
"""
import colorsys
import json
import struct

import bpy
import numpy as np
from nuong import VL, kho, tuyen_tinh

LOGO = kho.GOC / "thuong-hieu"
KHUON = "thuong-hieu/khuon"
# đuôi tên vật liệu cho biết phần đó sơn màu gì của hãng
MAU_HANG = {"nen": "#e8e4da", "chinh": "#8f8a80", "nhan": "#c9c2b4", "tuong": "#ecdfc4", "cua": "#5d6b62"}
# vật liệu mang logo: (ảnh, có nền trong, độ tự sáng ban đêm)
ANH_HANG = {"bien-ngang": ("bien-ngang", False, .38), "bien-vuong": ("bien-vuong", False, .38), "huy-hieu": ("huy-hieu", True, 0), "ten-hang": ("dan-ngang", True, 0), "tem-vuong": ("bien-vuong", False, 0), "tem-ngang": ("bien-ngang", False, 0)}


def duoi(ten):
    """Màu của hãng mà vật liệu `ten` dùng, hoặc None."""
    ten = ten.split(".")[0]
    k = ten.rsplit("-", 1)[-1]
    return k if k in MAU_HANG else None


def bang_mau(hang):
    """Năm màu của hãng, thêm màu tường và màu cửa suy ra từ màu hãng để các nhà cạnh nhau không giống hệt."""
    m = dict(hang["mau"])
    hsv = {k: colorsys.rgb_to_hsv(*(int(v[i:i + 2], 16) / 255 for i in (1, 3, 5))) for k, v in m.items()}
    # tường: màu pha nhiều trắng ngà; cửa: màu đậm và trầm
    h, s, _ = max(hsv.values(), key=lambda c: c[1] * (c[2] > .35))
    t = np.array(colorsys.hsv_to_rgb(h, min(s, .6) * .42, .93)) * .62 + np.array([.93, .87, .75]) * .38
    h, s, v = min(hsv.values(), key=lambda c: abs(c[2] - .42) - .25 * c[1])
    c = np.array(colorsys.hsv_to_rgb(h, min(s, .55), min(max(v, .22), .46)))
    for k, q in (("tuong", t), ("cua", c)):
        m[k] = hang.get(k) or "#" + "".join(f"{round(255 * x):02x}" for x in np.clip(q, 0, 1))
    return m


def anh_hang(hang, ten):
    return LOGO / hang["loai"] / hang["ma"] / f"{ten}.png"


# ----- file .glb của hãng -----
def ghep_glb(hang, phan, sau=3):
    """phan: [(tên khuôn, vị trí, góc xoay quanh trục đứng)]. Trả về nội dung .glb trỏ sang các khuôn."""
    J = {"asset": {"version": "2.0", "generator": "BlenderAI khuon.py"}, "scene": 0, "scenes": [{"name": hang["ma"], "nodes": [0]}], "nodes": [{"name": hang["ma"], "children": []}], "buffers": []}
    mau, dung = bang_mau(hang), {}
    ext = set()

    def noi(k, ds):
        J.setdefault(k, []).extend(ds)

    for ten, vi_tri, goc in phan:
        if ten not in dung:
            d = (kho.MO_HINH / KHUON / f"{ten}.glb").read_bytes()
            n = struct.unpack_from("<I", d, 12)[0]
            K, lech = json.loads(d[20:20 + n]), 28 + n
            s = {k: len(J.get(k, [])) for k in ("nodes", "meshes", "accessors", "bufferViews", "buffers", "materials", "textures", "images", "samplers")}
            J["buffers"].append({"uri": f"../khuon/{ten}.glb", "byteLength": lech + K["buffers"][0]["byteLength"]})
            for v in K["bufferViews"]:
                v["buffer"], v["byteOffset"] = s["buffers"], v.get("byteOffset", 0) + lech
            for a in K["accessors"]:
                a["bufferView"] += s["bufferViews"]
            for im in K.get("images", []):
                if "bufferView" in im:
                    im["bufferView"] += s["bufferViews"]
            for t in K.get("textures", []):
                t["source"] += s["images"]
                if "sampler" in t:
                    t["sampler"] += s["samplers"]

            def anh(x):
                """Dời số thứ tự của mọi ảnh trong vật liệu."""
                for k, v in x.items():
                    if isinstance(v, dict):
                        if k.endswith("Texture"):
                            v["index"] += s["textures"]
                        anh(v)
            for m in K["materials"]:
                anh(m)
            for m in K["meshes"]:
                for p in m["primitives"]:
                    p["attributes"] = {k: i + s["accessors"] for k, i in p["attributes"].items()}
                    p["indices"] += s["accessors"]
                    p["material"] += s["materials"]
            for k in ("bufferViews", "accessors", "images", "samplers", "textures", "materials", "meshes"):
                noi(k, K.get(k, []))
            ext |= set(K.get("extensionsUsed", []))
            dung[ten] = K, s
        K, s = dung[ten]
        lech = len(J["nodes"])
        for q in json.loads(json.dumps(K["nodes"])):
            if "mesh" in q:
                q["mesh"] += s["meshes"]
            if "children" in q:
                q["children"] = [c + lech for c in q["children"]]
            J["nodes"].append(q)
        goc_ = K["scenes"][K.get("scene", 0)]["nodes"]
        for i in goc_:  # Blender (x, y, z) thành glTF (x, z, -y)
            q = J["nodes"][i + lech]
            q["translation"] = [vi_tri[0], vi_tri[2], -vi_tri[1]]
            if goc:
                q["rotation"] = [0, float(np.sin(np.radians(goc) / 2)), 0, float(np.cos(np.radians(goc) / 2))]
            J["nodes"][0]["children"].append(i + lech)

    anh_da = {}

    def tai_anh(ten):
        if ten not in anh_da:
            J.setdefault("images", []).append({"uri": "../" * sau + f"thuong-hieu/{hang['loai']}/{hang['ma']}/{ten}.png"})
            J.setdefault("samplers", []).append({"magFilter": 9729, "minFilter": 9987, "wrapS": 33071, "wrapT": 33071})
            J.setdefault("textures", []).append({"source": len(J["images"]) - 1, "sampler": len(J["samplers"]) - 1})
            anh_da[ten] = len(J["textures"]) - 1
        return anh_da[ten]

    for m in J["materials"]:
        ten = m["name"].split(".")[0]
        if ten in ANH_HANG:
            f, trong, sang = ANH_HANG[ten]
            i = tai_anh(f)
            m.setdefault("pbrMetallicRoughness", {})["baseColorTexture"] = {"index": i}
            m["pbrMetallicRoughness"].pop("baseColorFactor", None)
            if trong:
                m["alphaMode"] = "BLEND"
            if sang:
                m["emissiveTexture"], m["emissiveFactor"] = {"index": i}, [sang] * 3
        elif duoi(ten):
            c = tuyen_tinh(mau[duoi(ten)])
            m["pbrMetallicRoughness"]["baseColorFactor"] = [*map(float, c), 1]
            if "emissiveTexture" in m:
                m["emissiveFactor"] = [*map(float, c)]
    if ext:
        J["extensionsUsed"] = sorted(ext)
    J = {k: v for k, v in J.items() if v != []}
    h = json.dumps(J, ensure_ascii=False, separators=(",", ":")).encode()
    h += b" " * (-len(h) % 4)
    return struct.pack("<4sII", b"glTF", 2, 20 + len(h)) + struct.pack("<I4s", len(h), b"JSON") + h


# ----- file .blend của hãng: nối tới khuôn, chỉ giữ riêng màu và logo -----
def ghep_blend(hang, phan, f):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    f.parent.mkdir(parents=True, exist_ok=True)
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(f), compress=True)  # có chỗ rồi thì đường dẫn tương đối mới đúng
    goc = bpy.data.objects.new(hang["ma"], None)
    s.collection.objects.link(goc)
    mau, vl, thu_vien = bang_mau(hang), {}, {}

    def rieng(m):
        """Bản riêng của hãng cho vật liệu m, chỉ khi nó mang màu hoặc logo."""
        ten = m.name.split(".")[0]
        if m in vl:
            return vl[m]
        if ten in ANH_HANG:
            a, trong, sang = ANH_HANG[ten]
            v = VL(ten, nham=.45)
            t = v.anh(bpy.data.images.load(str(anh_hang(hang, a)), check_existing=True), "Anh")
            t.extension = "EXTEND"
            v.nhan_mau(t.outputs[0])
            if trong:
                v.l.new(t.outputs[1], v.p.inputs["Alpha"])
                v.v.surface_render_method = "BLENDED"
            if sang:
                v.l.new(t.outputs[0], v.p.inputs["Emission Color"])
                v.p.inputs["Emission Strength"].default_value = sang
            vl[m] = v.v
        elif duoi(ten):
            v = m.copy()
            for x in v.node_tree.nodes:
                if x.name.startswith("MAU-HANG"):
                    x.inputs[7].default_value = (*tuyen_tinh(mau[duoi(ten)]), 1)
            vl[m] = v
        else:
            vl[m] = m
        return vl[m]

    for ten, vi_tri, xoay in phan:
        if ten not in thu_vien:
            nguon = kho.BLEND / KHUON / f"{ten}.blend"
            with bpy.data.libraries.load(str(nguon), link=True, relative=True) as (a, b):
                b.objects = list(a.objects)
            thu_vien[ten] = list(b.objects)
        moi = {}
        for o in thu_vien[ten]:
            c = bpy.data.objects.new(o.name, o.data)
            s.collection.objects.link(c)
            moi[o] = c
            for i, q in enumerate(o.data.materials if o.data else ()):
                c.material_slots[i].link = "OBJECT"
                c.material_slots[i].material = rieng(q)
        for o, c in moi.items():
            c.parent = moi.get(o.parent, goc)
            c.location, c.rotation_euler, c.scale = o.location, o.rotation_euler, o.scale
            if o.parent is None:
                c.location, c.rotation_euler = vi_tri, (0, 0, np.radians(xoay))
    for im in bpy.data.images:
        if not im.library and im.source == "FILE":
            im.filepath = bpy.path.relpath(bpy.path.abspath(im.filepath), start=str(f.parent))
    for o in [o for o in bpy.data.objects if o.library and not o.users_scene]:
        bpy.data.objects.remove(o)
    bpy.data.orphans_purge(do_recursive=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(f), compress=True, relative_remap=False)


def lam_hang(hang, phan, blend=True):
    p = f"thuong-hieu/{hang['loai']}/{hang['ma']}"
    kho.ghi_file(kho.MO_HINH / f"{p}.glb", ghep_glb(hang, phan))
    if blend:
        ghep_blend(hang, phan, kho.BLEND / f"{p}.blend")
    print("XONG", p, (kho.MO_HINH / f"{p}.glb").stat().st_size // 1024, "KB")


def co_khuon(ten):
    return (kho.MO_HINH / KHUON / f"{ten}.glb").exists()


def nhan_mau_hang(v, ten):
    """Thêm nút màu hãng vào vật liệu, chỉ dùng cho file .blend (file .glb ghi màu thẳng vào hệ số)."""
    k = duoi(ten)
    for o in ("Base Color", "Emission Color") if k else ():
        s = v.p.inputs[o]
        if not s.is_linked:
            continue
        x = v.nut("Mix", data_type="RGBA", blend_type="MULTIPLY")
        x.name = "MAU-HANG-" + ("nen" if o == "Base Color" else "sang")
        x.inputs[0].default_value, x.inputs[7].default_value = 1, (*tuyen_tinh(MAU_HANG[k]), 1)
        v.l.new(s.links[0].from_socket, x.inputs[6])
        v.l.new(x.outputs[2], s)
