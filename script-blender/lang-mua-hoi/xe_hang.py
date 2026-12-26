"""Xe và xe đẩy cho game, rút gọn từ mô hình thương hiệu.

Mười ba mẫu xe đời đầu đã bỏ khỏi kho vì mẫu thương hiệu đẹp hơn. Game vẫn gọi chúng bằng tên cũ và tự gắn bánh, tự sơn màu,
nên script này lấy hình của xe thương hiệu, bỏ logo và bánh rời, đặt khớp trục bánh của game, rút còn vài nghìn tam giác rồi ghi vào
mo-hinh-xa/ dưới tên cũ. dong_goi.py đọc từ đó. Bảng tên nằm ở mục "thay_the" của danh-muc.json.

Chạy: python3 xe_hang.py  (hoặc thả vào chay-script.bat)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thu_vien import *

# tên cũ: (số tam giác, trục bánh trong game (x, z trước, z sau, y) hoặc None nếu bánh nằm luôn trong mẫu)
XE = {"xe-con": (6000, (.88, 1.3, -1.3, .36)), "xe-the-thao": (6000, (.92, 1.4, -1.35, .36)), "xe-mui-tran": (6000, (.9, 1.42, -1.42, .36)), "xe-jeep": (6000, (.9, 1.25, -1.25, .48)),
      "xe-buyt": (6000, (1.05, 2.9, -2.7, .48)), "xe-tai": (6000, (.95, 2.1, -2.2, .48))}
XE.update({t: (5000, None) for t in ("xe-may", "xe-tay-ga", "xe-dap", "quay-via-he", "xe-banh-mi", "xe-keo-bong", "xe-pho")})
BO = ("huy-hieu", "ten-hang", "tem-vuong", "tem-ngang", "bien-ngang", "bien-vuong", "trong")  # logo, và lớp kính trong


def o_mau(vl):
    """Ô màu của game theo tên vật liệu xe thương hiệu."""
    if vl in ("den-trang", "den-hau", "den", "den-do", "den-vang", "den-bong") and vl != "den-bong":
        return "den"
    return "mau" if vl in ("son-nen", "son-chinh") else "goc"


def mau_goc(me, vao=0):
    """Màu từng góc mặt: hệ số màu nhân với ảnh nướng tại đúng chỗ đó. `vao`: nhích điểm lấy màu vào giữa mặt, tránh vệt tối ở mép tường."""
    n = len(me.loops)
    mi = np.empty(len(me.polygons), "i4")
    me.polygons.foreach_get("material_index", mi)
    sl = np.empty(len(me.polygons), "i4")
    me.polygons.foreach_get("loop_total", sl)
    mi, C = np.repeat(mi, sl), np.ones((n, 3))
    dt = np.empty(len(me.polygons), "f4")
    me.polygons.foreach_get("area", dt)
    rong = np.repeat(dt > .25, sl)  # tam giác to mà lấy bóng khe ở đỉnh thì thành vệt chéo trên tường
    for i, m in enumerate(me.materials):
        g = np.nonzero(mi == i)[0]
        b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Base Color"]
        if not len(g):
            continue
        c, cho, khe = np.ones((len(g), 3)), [b], set()
        if vao:  # bóng khe nướng sẵn nằm ở nhóm "Occlusion" do bộ nhập glTF tạo
            khe = {l.from_node for x in m.node_tree.nodes if x.type == "GROUP" and "Occlusion" in x.inputs for l in x.inputs["Occlusion"].links}
            khe = {l.from_node if l.from_node.type == "TEX_IMAGE" else l.from_node.inputs[0].links[0].from_node for x in khe for l in [x.outputs[0].links[0] if x.type == "TEX_IMAGE" else x.inputs[0].links[0]]}
        cho += list(khe)
        while cho:
            s = cho.pop()
            if s in khe:
                x = s
            elif not s.is_linked:
                c = c * np.array(s.default_value)[:3]
                continue
            else:
                x = s.links[0].from_node
            if x.type == "TEX_IMAGE" and x.image:
                w, h = x.image.size
                q = np.empty(w * h * x.image.channels, "f4")
                x.image.pixels.foreach_get(q)
                q = q.reshape(h, w, -1)[..., :3]
                q = np.repeat(q[..., :1], 3, axis=2) if x in khe else np.where(q <= .04045, q / 12.92, ((q + .055) / 1.055) ** 2.4)
                lop = x.inputs[0].links[0].from_node.uv_map if x.inputs[0].is_linked and x.inputs[0].links[0].from_node.type == "UVMAP" else me.uv_layers[0].name
                uv = np.empty(n * 2, "f4")
                me.uv_layers[lop].data.foreach_get("uv", uv)
                uv = uv.reshape(-1, 2)
                if vao:
                    dau = np.cumsum(sl) - sl
                    uv = uv * (1 - vao) + np.repeat(np.add.reduceat(uv, dau) / sl[:, None], sl, axis=0) * vao
                uv = uv[g] % 1
                q = q[np.minimum((uv[:, 1] * h).astype(int), h - 1), np.minimum((uv[:, 0] * w).astype(int), w - 1)]
                c = c * (np.where(rong[g][:, None], 1, q) if x in khe else q)
            elif x.type == "MIX":
                cho += [x.inputs[6], x.inputs[7]]
            elif x.type in ("VERTEX_COLOR", "ATTRIBUTE") and me.color_attributes:
                a = me.color_attributes[(x.layer_name if x.type == "VERTEX_COLOR" else x.attribute_name) or 0]
                q = np.empty(len(a.data) * 4, "f4")
                a.data.foreach_get("color", q)
                q = q.reshape(-1, 4)[:, :3]
                if a.domain == "POINT":
                    vi = np.empty(n, "i4")
                    me.loops.foreach_get("vertex_index", vi)
                    q = q[vi]
                c = c * q[g]
        C[g] = c
    return C


def lam(ten, cu, hang):
    han, truc = XE[ten]
    don_canh()
    bpy.ops.import_scene.gltf(filepath=str(kho.MO_HINH / f"{hang}.glb"))
    bpy.context.view_layer.update()
    banh = [o for o in bpy.context.scene.objects if o.name.startswith("banh-") and (o.type == "MESH" or o.children)]
    V, F, O, C, k = [], [], [], [], 0
    tam_banh = [tuple(o.matrix_world.translation) for o in banh]
    cua_banh = {q for o in banh for q in (o, *o.children_recursive)}
    for o in bpy.context.scene.objects:
        if o.type != "MESH" or (truc and o in cua_banh):
            continue
        me = o.data
        c, son = mau_goc(me), {}
        P = np.array([o.matrix_world @ v.co for v in me.vertices])
        vl = [m.name.split(".")[0] for m in me.materials]
        for p in me.polygons:
            t = vl[p.material_index]
            if t in BO:
                continue
            F.append([i + k for i in p.vertices])
            O.append(o_mau(t))
            if o_mau(t) == "mau" and t not in son:  # mỗi lớp sơn chuẩn hoá riêng, để xe sơn sẫm cũng tô được màu sáng
                g = np.concatenate([c[list(q.loop_indices)] for q in me.polygons if vl[q.material_index] == t])
                son[t] = np.percentile(g, 90, axis=0).clip(.004)
            C.append(c[list(p.loop_indices)] / son.get(t, 1))
        V.append(P)
        k += len(P)
    V = np.concatenate(V)
    if truc:  # Blender: x ngang, -y là mũi xe
        T = np.array(tam_banh)
        x, zt, zs, y = truc
        yt, ys = T[:, 1].min(), T[:, 1].max()
        V[:, 1] = -zt + (V[:, 1] - yt) / (ys - yt) * (zt - zs)
        V[:, 0] *= min(1.08, max(.92, (x + .1) / np.abs(T[:, 0]).max()))
        V[:, 2] += y - T[:, 2].mean()
    me = bpy.data.meshes.new(ten)
    me.from_pydata(V.tolist(), [], F)
    ds = sorted(set(O), key=lambda s: (s != "goc", s))
    for s in ds:
        me.materials.append(vat_lieu(s))
    me.polygons.foreach_set("material_index", [ds.index(s) for s in O])
    a = me.color_attributes.new("Mau", "FLOAT_COLOR", "CORNER")
    C = np.concatenate(C)
    lap = np.repeat([s == "mau" for s in O], [len(f) for f in F])
    if lap.any():  # phần sơn để trắng cho game tô, chỉ giữ độ đậm nhạt của ảnh nướng
        C[lap] = np.clip(C[lap], 0, 1).mean(1, keepdims=True)
    a.data.foreach_set("color", np.c_[np.clip(C, 0, 1), np.ones(len(C))].astype("f4").ravel())
    me.color_attributes.active_color_name = "Mau"
    o = bpy.data.objects.new(ten, me)
    bpy.context.scene.collection.objects.link(o)
    import bmesh
    b = bmesh.new()
    b.from_mesh(me)
    bmesh.ops.remove_doubles(b, verts=b.verts, dist=.0008)
    b.to_mesh(me)
    tg = sum(len(p.vertices) - 2 for p in me.polygons)
    if tg > han:
        m = o.modifiers.new("a", "DECIMATE")
        m.ratio, m.use_collapse_triangulate = han / tg, True
        me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.set_sharp_from_angle(angle=math.radians(42))
    kho.ghi_file(kho.XA / f"{cu}.glb", bang_chat.ghi_glb(ten, _manh(me), 3, {"mau": "#8f2f28"}, xa=True))
    print("XONG", ten, "từ", hang, tg, "còn", sum(len(p.vertices) - 2 for p in me.polygons), "tam giác", flush=True)


if __name__ == "__main__":
    import thu_vien
    _manh = lambda me: thu_vien._manh_glb(me, True)
    for cu, hang in kho.doc_danh_muc()["thay_the"].items():
        if cu.rsplit("/", 1)[-1] in (os.environ.get("CHI", "").split() or XE):
            lam(cu.rsplit("/", 1)[-1], cu, hang)
