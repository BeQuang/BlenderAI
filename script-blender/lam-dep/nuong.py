"""Vật liệu, nướng bóng khe, bụi bẩn và ánh đèn vào ảnh, rồi xuất .glb và .blend."""
import json
import struct
import sys
from pathlib import Path

import bpy
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import kho  # noqa: E402

ANH = Path(__file__).resolve().parent / "anh"
CHAT_LIEU = kho.GOC / "chat-lieu"


def tuyen_tinh(h):
    c = np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)


class VL:
    """Một vật liệu Principled, viết ngắn. Các nút chọn theo cách mà bộ xuất glTF hiểu được."""

    def __init__(self, ten, mau=(1, 1, 1), nham=.5, kim=0.0, duc=1.0):
        self.v = bpy.data.materials.new(ten)
        self.v.use_nodes = True
        self.n, self.l = self.v.node_tree.nodes, self.v.node_tree.links
        self.p = next(x for x in self.n if x.type == "BSDF_PRINCIPLED")
        self.mau = (*(tuyen_tinh(mau) if isinstance(mau, str) else mau), 1)
        self.p.inputs["Base Color"].default_value = self.mau
        self.p.inputs["Roughness"].default_value, self.p.inputs["Metallic"].default_value = nham, kim
        self.p.inputs["Alpha"].default_value = duc
        if duc < 1:
            self.v.surface_render_method = "BLENDED"
        self.v.use_backface_culling = True

    def nut(self, loai, **k):
        x = self.n.new("ShaderNode" + loai)
        for a, b in k.items():
            setattr(x, a, b)
        return x

    def anh(self, im, uv=None, mau=True):
        t = self.nut("TexImage")
        t.image = im
        if not mau:
            im.colorspace_settings.name = "Non-Color"
        if uv:
            self.l.new(self.nut("UVMap", uv_map=uv).outputs[0], t.inputs[0])
        return t

    def nhan_mau(self, *cac):
        """Màu nền = tích của các nguồn (ổ cắm của nút, hoặc màu)."""
        a = cac[0]
        for b in cac[1:]:
            m = self.nut("Mix", data_type="RGBA", blend_type="MULTIPLY")
            m.inputs[0].default_value = 1
            for i, x in ((6, a), (7, b)):
                if isinstance(x, tuple):
                    m.inputs[i].default_value = x
                else:
                    self.l.new(x, m.inputs[i])
            a = m.outputs[2]
        self.l.new(a, self.p.inputs["Base Color"])

    def dinh(self):
        return self.nut("VertexColor", layer_name="Mau").outputs[0]

    def bong_khe(self, o):
        g = bpy.data.node_groups.get("glTF Material Output")
        if not g:
            g = bpy.data.node_groups.new("glTF Material Output", "ShaderNodeTree")
            g.interface.new_socket("Occlusion", in_out="INPUT", socket_type="NodeSocketFloat")
        x = self.nut("Group")
        x.node_tree = g
        self.l.new(o, x.inputs["Occlusion"])

    def sang(self, mau, manh):
        self.p.inputs["Emission Color"].default_value = (*mau[:3], 1)
        self.p.inputs["Emission Strength"].default_value = manh


# ----- trải UV và nướng -----
def trai(vat, ten, bo, le=.0018, goc=62):
    """Trải cả nhóm vật vào một ảnh, bỏ qua các vật liệu trong `bo` (dồn ra ngoài ảnh)."""
    bpy.ops.object.select_all(action="DESELECT")
    for o in vat:
        o.data.uv_layers.active = o.data.uv_layers.get(ten) or o.data.uv_layers.new(name=ten)
        co = [o.data.materials[p.material_index].name.split(".")[0] not in bo for p in o.data.polygons]
        o.data.polygons.foreach_set("select", co)
        o.select_set(True)
    bpy.context.view_layer.objects.active = vat[0]
    bpy.context.tool_settings.mesh_select_mode = (False, False, True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.uv.smart_project(angle_limit=np.radians(goc), island_margin=le, area_weight=0, scale_to_bounds=False)
    bpy.ops.object.mode_set(mode="OBJECT")


def nuong(vat, ten_uv, bo, tao, co, mau, loai="EMIT", den=(), dat=True, loc=frozenset({"DIRECT", "INDIRECT"})):
    """Nướng lên ảnh co x co. bo: vật liệu không nướng và không che sáng. tao(tên vật liệu) trả về vật liệu tạm."""
    s = bpy.context.scene
    s.render.engine, s.cycles.samples, s.cycles.device = "CYCLES", mau, "CPU"
    s.cycles.max_bounces, s.cycles.diffuse_bounces, s.cycles.sample_clamp_indirect = 3, 3, 3
    im = bpy.data.images.new("nuong", co, co, float_buffer=True)
    im.colorspace_settings.name = "Non-Color"
    tam, vl = [], {}
    for o in vat:
        c = o.copy()
        c.data = o.data.copy()
        s.collection.objects.link(c)
        ten = [m.name.split(".")[0] for m in c.data.materials]
        import bmesh
        b = bmesh.new()
        b.from_mesh(c.data)
        bmesh.ops.delete(b, geom=[f for f in b.faces if ten[f.material_index] in bo], context="FACES")
        b.to_mesh(c.data)
        b.free()
        for i, t in enumerate(ten):
            if t in bo:
                continue
            if t not in vl:
                vl[t] = tao(t)
                n = vl[t].node_tree.nodes.new("ShaderNodeTexImage")
                n.image = im
                vl[t].node_tree.nodes.active = n
            c.data.materials[i] = vl[t]
        for i, t in enumerate(ten):  # ô vật liệu không còn mặt nào vẫn cần có ảnh để nướng
            if t in bo:
                c.data.materials[i] = next(iter(vl.values()))
        c.data.uv_layers.active = c.data.uv_layers[ten_uv]
        tam.append(c)
        o.hide_render = True
    phu = []
    if dat:
        bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, -.001))
        phu.append(bpy.context.object)
    for vi, w, r in den:
        l = bpy.data.lights.new("den", "POINT")
        l.energy, l.shadow_soft_size, l.color = w, r, (1, .66, .36)
        d = bpy.data.objects.new("den", l)
        d.location = vi
        s.collection.objects.link(d)
        phu.append(d)
    bpy.ops.object.select_all(action="DESELECT")
    for c in tam:
        c.select_set(True)
    bpy.context.view_layer.objects.active = tam[0]
    k = {"pass_filter": set(loc)} if loai == "DIFFUSE" else {}
    bpy.ops.object.bake(type=loai, margin=6, use_clear=True, **k)
    a = np.empty(co * co * 4, "f4")
    im.pixels.foreach_get(a)
    for x in tam + phu:
        bpy.data.objects.remove(x)
    for m in vl.values():
        bpy.data.materials.remove(m)
    bpy.data.images.remove(im)
    for o in vat:
        o.hide_render = False
    return a.reshape(co, co, 4)


def khu_hat(a, lan=1):
    """Lọc trung vị 3 x 3 cho hết hạt."""
    for _ in range(lan):
        q = np.pad(a, ((1, 1), (1, 1)) + ((0, 0),) * (a.ndim - 2), mode="edge")
        h, w = a.shape[:2]
        a = np.median(np.stack([q[i:i + h, j:j + w] for i in range(3) for j in range(3)]), 0)
    return a


def khu_nhieu(a):
    """Khử nhiễu bằng bộ lọc của Blender (OpenImageDenoise), chạy trên CPU."""
    co = a.shape[0]
    f = Path(bpy.app.tempdir) / "khu-nhieu.exr"
    im = bpy.data.images.new("nhieu", co, co, float_buffer=True)
    b = np.ones((co, co, 4), "f4")
    b[..., :3] = a
    im.pixels.foreach_set(b.ravel())
    s = bpy.data.scenes.new("khu-nhieu")
    g = s.compositing_node_group = bpy.data.node_groups.new("khu-nhieu", "CompositorNodeTree")
    g.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    i, d, o = g.nodes.new("CompositorNodeImage"), g.nodes.new("CompositorNodeDenoise"), g.nodes.new("NodeGroupOutput")
    i.image = im
    g.links.new(i.outputs[0], d.inputs[0]), g.links.new(d.outputs[0], o.inputs[0])
    may = bpy.data.objects.new("may", bpy.data.cameras.new("may"))
    s.collection.objects.link(may)
    s.camera = may
    r = s.render
    r.engine, r.compositor_device, r.resolution_x, r.resolution_y, r.resolution_percentage, r.filepath = "CYCLES", "CPU", co, co, 100, str(f)
    s.cycles.samples, r.image_settings.file_format, s.view_settings.view_transform = 1, "OPEN_EXR", "Raw"
    bpy.ops.render.render(write_still=True, scene=s.name)
    ra = bpy.data.images.load(str(f))
    q = np.empty(co * co * 4, "f4")
    ra.pixels.foreach_get(q)
    for x in (im, ra):
        bpy.data.images.remove(x)
    bpy.data.objects.remove(may)
    bpy.data.scenes.remove(s)
    return np.maximum(q.reshape(co, co, 4)[..., :3], 0)


def thanh_anh(ten, a, mau=False, chat=85):
    """Mảng 0..1 (đã đúng không gian màu của ảnh) thành ảnh JPEG đóng gói trong file."""
    h, w = a.shape[:2]
    im = bpy.data.images.new(ten, w, h)
    im.colorspace_settings.name = "sRGB" if mau else "Non-Color"
    b = np.ones((h, w, 4), "f4")
    b[..., :3] = a if a.ndim == 3 else a[..., None]
    im.pixels.foreach_set(np.clip(b, 0, 1).ravel())
    f = Path(bpy.app.tempdir) / f"{ten}.jpg"
    im.file_format = "JPEG"
    im.save(filepath=str(f), quality=chat)
    bpy.data.images.remove(im)
    im = bpy.data.images.load(str(f))
    im.name = ten
    im.colorspace_settings.name = "sRGB" if mau else "Non-Color"
    im.pack()
    return im


def nut_tam(ten, tao):
    """Vật liệu tạm phát sáng theo `tao(nodes, links)` trả về ổ màu."""
    v = bpy.data.materials.new("tam-" + ten)
    v.use_nodes = True
    n, l = v.node_tree.nodes, v.node_tree.links
    n.clear()
    e, ra = n.new("ShaderNodeEmission"), n.new("ShaderNodeOutputMaterial")
    l.new(tao(n, l), e.inputs[0])
    l.new(e.outputs[0], ra.inputs[0])
    return v


# ----- xuất -----
def dung_anh_chung(glb, sau, khe=None):
    """Bỏ các ảnh chat-lieu/ nhúng trong .glb, trỏ ra folder chung để file nhẹ và mọi mô hình dùng chung.

    khe: (ảnh bóng khe dạng bytes, tên các vật liệu dùng nó). Gắn thẳng vào .glb, vì bộ xuất của Blender sẽ trộn nó với ảnh độ nhám thành ảnh mới rất nặng."""
    d = glb.read_bytes()
    n = struct.unpack_from("<I", d, 12)[0]
    J, B = json.loads(d[20:20 + n]), d[28 + n:]
    co = {f.stem: f.name for f in CHAT_LIEU.iterdir()}
    bo = set()
    for im in J.get("images", []):
        t = im.get("name", "").rsplit(".", 1)[0] if im.get("name", "").endswith((".jpg", ".png")) else im.get("name", "")
        if t in co:
            bo.add(im.pop("bufferView"))
            im.pop("mimeType", None)
            im["uri"] = "../" * sau + f"chat-lieu/{co[t]}"
    moi, so, ra = [], {}, bytearray()
    for i, v in enumerate(J["bufferViews"]):
        if i in bo:
            continue
        so[i] = len(moi)
        o = v.get("byteOffset", 0)
        v["byteOffset"] = len(ra)
        ra += B[o:o + v["byteLength"]]
        ra += b"\0" * (-len(ra) % 4)
        moi.append(v)
    J["bufferViews"] = moi
    if khe:
        moi.append({"buffer": 0, "byteOffset": len(ra), "byteLength": len(khe[0])})
        ra += khe[0] + b"\0" * (-len(khe[0]) % 4)
    for x in J["accessors"] + J.get("images", []):
        if "bufferView" in x:
            x["bufferView"] = so[x["bufferView"]]
    if khe:
        J["images"].append({"name": "bong-khe", "mimeType": "image/jpeg", "bufferView": len(moi) - 1})
        J["textures"].append({"source": len(J["images"]) - 1, "sampler": 0})
        for m in J["materials"]:
            if m["name"] in khe[1]:
                m["occlusionTexture"] = {"index": len(J["textures"]) - 1, "texCoord": 1}
    J["buffers"] = [{"byteLength": len(ra)}]
    h = json.dumps(J, ensure_ascii=False, separators=(",", ":")).encode()
    h += b" " * (-len(h) % 4)
    return struct.pack("<4sII", b"glTF", 2, 28 + len(h) + len(ra)) + struct.pack("<I4s", len(h), b"JSON") + h + struct.pack("<I4s", len(ra), b"BIN\0") + bytes(ra)


def xuat(p, khe=None, xong=None):
    """khe: (ảnh, {tên: VL}) cho mô hình có bóng khe ở lớp UV thứ hai. xong(): sửa thêm vật liệu trước khi lưu .blend."""
    glb = kho.MO_HINH / f"{p}.glb"
    glb.parent.mkdir(parents=True, exist_ok=True)
    tam = glb.with_name("_dang-xuat.glb")
    bpy.ops.export_scene.gltf(filepath=str(tam), export_format="GLB", export_apply=True, export_animations=False, export_vertex_color="MATERIAL", export_image_format="AUTO")
    kho.ghi_file(glb, dung_anh_chung(tam, len(p.split("/")), khe and (khe[0].packed_file.data, set(khe[1]))))
    tam.unlink()
    for v in khe[1].values() if khe else ():
        t = v.nut("SeparateColor")
        v.l.new(v.anh(khe[0], "Nen", False).outputs[0], t.inputs[0])
        v.bong_khe(t.outputs[0])
    if xong:
        xong()
    f = kho.BLEND / f"{p}.blend"
    f.parent.mkdir(parents=True, exist_ok=True)
    bpy.data.orphans_purge(do_recursive=True)
    for im in bpy.data.images:  # ảnh dùng chung thì trỏ tương đối, ảnh riêng thì gói vào file
        if im.source == "FILE" and Path(bpy.path.abspath(im.filepath)).parent == CHAT_LIEU:
            im.filepath = "//" + "../" * len(p.split("/")) + "chat-lieu/" + Path(im.filepath).name
        elif im.source == "FILE" and not im.packed_file:
            im.pack()
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(f), compress=True, relative_remap=False)
    print("XONG", p, glb.stat().st_size // 1024, "KB")
