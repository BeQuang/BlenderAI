"""Gắn thương hiệu lên xe và cửa hàng: sơn màu hãng, dán huy hiệu, treo biển.

Lấy mô hình gốc trong file-blender/, ghi bản có thương hiệu vào  thuong-hieu/<loại>/<mã>  của kho. Mô hình gốc giữ nguyên.
Hãng nào gắn lên mô hình nào: sửa  mo_hinh_goc  trong thuong-hieu/danh-sach.json rồi chạy lại.
Chạy tất cả: kéo file này thả vào chay-script.bat. Chạy vài hãng:
  blender --background --factory-startup --python script-blender/gan_thuong_hieu.py -- suong-som cuu-dinh
"""
import colorsys
import json
import sys
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kho  # noqa: E402

LOGO = kho.GOC / "thuong-hieu"
TRUOC, SAU, PHAI, TRAI = (0, 1, 0), (0, -1, 0), (-1, 0, 0), (1, 0, 0)  # hướng chiếu lên mặt đó của mô hình
TUONG = ("#f0e4cf", "#f3d08a", "#a9cdbf", "#e6b39a", "#dfe5e3", "#eec9b8")

# ("dan", ảnh, tâm, hướng chiếu, rộng, cao): tem ôm theo mặt cong. ("bien", ảnh, tâm, hướng, rộng, cao, dày): tấm biển phẳng.
def hai_ben(anh, x, y, z, rong, cao, kieu="dan", *them):
    return [(kieu, anh, (x, y, z), PHAI, rong, cao, *them), (kieu, anh, (-x, y, z), TRAI, rong, cao, *them)]


CHO = {
    "xe-con": [("dan", "huy-hieu", (0, -1.86, 2), (0, .25, -1), .5, .5), ("dan", "huy-hieu", (0, 3, .81), SAU, .19, .19)],
    "xe-mui-tran": [("dan", "huy-hieu", (0, -1.95, 2), (0, .25, -1), .46, .46), ("dan", "huy-hieu", (0, 3, .81), SAU, .19, .19)],
    "xe-the-thao": [("dan", "huy-hieu", (0, -2.3, 2), (0, .25, -1), .3, .3), ("dan", "huy-hieu", (0, 3, .75), SAU, .24, .24)],
    "xe-jeep": [("dan", "huy-hieu", (0, -3, .83), TRUOC, .27, .27), ("dan", "huy-hieu", (.55, 3, .95), SAU, .22, .22)],
    "xe-dien": [("dan", "logo-mau", (0, -3, .72), TRUOC, .56, .56), *hai_ben("dan-ngang", 2, .2, .6, 1.4, .35)],
    "xe-buyt": [*hai_ben("bien-ngang", 1.25, 1.5, 1.32, 4.4, 1.1, "bien", .04), ("dan", "logo-mau", (0, -6, 1.04), TRUOC, .6, .6), ("dan", "bien-vuong", (0, 6, 1.2), SAU, 1, 1)],
    "xe-tai": [*hai_ben("bien-ngang", 1.2, 1.05, 1.22, 3.6, .9, "bien", .09), ("dan", "logo-mau", (0, -5, 1.1), TRUOC, .5, .5), *hai_ben("logo-mau", 3, -1.75, 1.05, .5, .5)],
    "xe-may": [("dan", "huy-hieu", (0, -2, .86), TRUOC, .17, .17), *hai_ben("huy-hieu", 1, .5, .62, .17, .17)],
    "xe-tay-ga": [("dan", "huy-hieu", (0, -2, .82), TRUOC, .2, .2), *hai_ben("huy-hieu", 1, .5, .6, .2, .2)],
    "xe-dap": [("bien", "bien-vuong", (0, -.86, .86), TRUOC, .2, .2, .012)],
    "quay-via-he": [("bien", "bien-ngang", (0, -.43, .78), TRUOC, 1.5, .375, .03), ("bien", "bien-ngang", (0, .43, .78), SAU, 1.5, .375, .03)],
    "xe-banh-mi": [("bien", "bien-ngang", (0, -.5, .76), TRUOC, 1.64, .41, .03)],
    "xe-pho": [("bien", "bien-ngang", (0, -1.66, 2.5), TRUOC, 2.2, .55, .05), ("bien", "bien-ngang", (0, -.5, .62), TRUOC, 2, .5, .03)],
    "xe-keo-bong": [("bien", "bien-ngang", (0, -.6, .9), TRUOC, 1.1, .275, .03)],
    "nha-ong-tret": [("bien", "bien-ngang", (0, -4.34, 3.5), TRUOC, 4.6, 1.15, .1)],
    "nha-pho-bien": [("bien", "bien-ngang", (0, -4.8, 7.45), TRUOC, 7, 1.75, .16)],
}
for _p in ("pho-a", "pho-d", "pho-e"):
    CHO[_p] = [("bien", "bien-ngang", (0, -5.0, 3.22), TRUOC, 4.2, 1.05, .1),
               ("bien", "bien-vuong", (2.3, -5.45, 4.6), PHAI, .95, .95, .08), ("bien", "bien-vuong", (2.22, -5.45, 4.6), TRAI, .95, .95, .02)]


def mau(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


def son(luoi, hang, goc):
    """Đổi màu đỉnh. Phần `mau` lấy màu nền của hãng; mái hiên sọc và thùng xe đổi theo cặp màu nền, chính."""
    nen, chinh = mau(hang["mau"]["nen"]), mau(hang["mau"]["chinh"])
    tuong = mau(TUONG[sum(map(ord, hang["ma"])) % len(TUONG)])
    ten = [v.name.split(".")[0] for v in luoi.materials]
    thuoc = {}
    for p in luoi.polygons:
        for v in p.vertices:
            thuoc[v] = ten[p.material_index]
    diem = luoi.color_attributes["Mau"].data
    for i, v in enumerate(luoi.vertices):
        c = diem[i].color_srgb[:3]
        x, y, z = v.co
        h, s, _ = colorsys.rgb_to_hsv(*c)
        moi = None
        if thuoc.get(i) == "mau" and goc != "nha-pho-bien":
            moi, sang = nen, max(c)
        elif thuoc.get(i) in ("tuong", "mau"):
            moi, sang = tuong, max(c)
        else:
            if goc.startswith("pho-"):
                vung = y < -4.75 and 2.05 < z < 3.3 and abs(x) < 2.75
            elif goc == "nha-ong-tret":
                vung = y < -3.4 and 2 < z < 3.05 and abs(x) < 2.65
            elif goc == "nha-pho-bien":
                vung = y < -4.45 and 2.7 < z < 3.35
            elif goc in ("xe-banh-mi", "xe-pho"):
                vung = z > 1.95 and max(c) > .5
            elif goc == "xe-keo-bong":
                vung = z > 2.1 and y ** 2 + x ** 2 < 1.4
            else:
                vung = False
            than = (goc == "xe-banh-mi" and z < 1.15 and s > .5 and max(c) > .5) or (goc == "xe-keo-bong" and z < 1.25 and s > .25 and h > .85)
            if than or (vung and s > .25):
                moi, sang = nen, min(1, max(c) * 1.05)
            elif vung and s <= .25 and max(c) > .5:
                moi, sang = chinh, max(c)
        if moi:
            diem[i].color_srgb = (*(k * sang for k in moi), 1)


def vat_lieu_anh(hang, anh):
    ten = f"bien-{anh}"
    if ten in bpy.data.materials:
        return bpy.data.materials[ten]
    v = bpy.data.materials.new(ten)
    v.use_nodes = True
    n, noi = v.node_tree.nodes, v.node_tree.links
    s = next(x for x in n if x.type == "BSDF_PRINCIPLED")
    s.inputs["Roughness"].default_value = .35 if anh == "huy-hieu" else .6
    t = n.new("ShaderNodeTexImage")
    t.image = bpy.data.images.load(str(LOGO / hang["loai"] / hang["ma"] / f"{anh}.png"))
    t.image.pack()
    noi.new(t.outputs["Color"], s.inputs["Base Color"])
    if anh in ("huy-hieu", "dan-ngang", "logo-mau"):
        noi.new(t.outputs["Alpha"], s.inputs["Alpha"])
    v.use_backface_culling = True
    return v


class Tam:
    """Gom các tem và biển thành một lưới."""

    def __init__(self):
        self.d, self.m, self.uv, self.vl = [], [], [], []

    def mat(self, goc4, uv4, vl):
        n = len(self.d)
        self.d += goc4
        self.m.append((n, n + 1, n + 2, n + 3))
        self.uv += uv4
        self.vl.append(vl)


def truc(huong):
    """Trục ngang và dọc của ảnh khi nhìn theo `huong`."""
    f = Vector(huong).normalized()
    len_ = Vector((0, 0, 1)) if abs(f.z) < .9 else Vector((0, 1, 0))
    ngang = f.cross(len_).normalized()
    return f, ngang, ngang.cross(f)


def dan(tam, cay, vl, tai, huong, rong, cao):
    """Chiếu tem lên mặt mô hình, mỗi mắt lưới bám đúng chỗ tia chạm."""
    f, a, b = truc(huong)
    nx, ny = max(6, min(28, round(rong * 14))), max(6, min(14, round(cao * 14)))
    tai, luoi = Vector(tai), {}
    for i in range(nx + 1):
        for j in range(ny + 1):
            o = tai + a * rong * (i / nx - .5) + b * cao * (j / ny - .5)
            cham, phap, _, xa = cay.ray_cast(o, f)
            luoi[i, j] = None if cham is None else xa
    co = sorted(x for x in luoi.values() if x is not None)
    if len(co) < len(luoi) * .6:
        raise SystemExit(f"Tem ở {tuple(tai)} không chạm mô hình")
    giua = co[len(co) // 2]
    # Điểm trượt ra ngoài hoặc rơi vào khe thì lấy độ sâu ở giữa, để tem không bị xé.
    sau = {k: giua if x is None or abs(x - giua) > .16 + .5 * max(rong, cao) * abs(f.z) else x for k, x in luoi.items()}

    def diem(i, j):
        return tai + a * rong * (i / nx - .5) + b * cao * (j / ny - .5) + f * (sau[i, j] - .012)

    for i in range(nx):
        for j in range(ny):
            o4 = ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))
            tam.mat([diem(*q) for q in o4], [(p / nx, q / ny) for p, q in o4], vl)


def bien(tam, vl, vl_vien, tai, huong, rong, cao, day):
    f, a, b = truc(huong)
    t = Vector(tai)
    g = [t + a * rong * x + b * cao * y for x, y in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))]
    tam.mat(g, [(0, 0), (1, 0), (1, 1), (0, 1)], vl)
    s = [p + f * day for p in g]
    for i in range(4):
        k = (i + 1) % 4
        tam.mat([g[k], g[i], s[i], s[k]], [(0, 0)] * 4, vl_vien)
    tam.mat(s[::-1], [(0, 0)] * 4, vl_vien)


def lam(hang):
    goc = hang["mo_hinh_goc"].rsplit("/", 1)[-1]
    bpy.ops.wm.open_mainfile(filepath=str(kho.BLEND / f"{hang['mo_hinh_goc']}.blend"), load_ui=False)
    vat = next(o for o in bpy.context.scene.objects if o.type == "MESH")
    vat.name = vat.data.name = hang["ma"]
    son(vat.data, hang, goc)
    cay = BVHTree.FromObject(vat, bpy.context.evaluated_depsgraph_get())
    vien = bpy.data.materials.new("bien-vien")
    vien.use_nodes = True
    s = next(x for x in vien.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
    s.inputs["Base Color"].default_value = (*(k ** 2.2 * .7 for k in mau(hang["mau"]["nen"])), 1)
    s.inputs["Roughness"].default_value = .6
    vl, tam = [vien], Tam()

    def so(anh):
        v = vat_lieu_anh(hang, anh)
        if v not in vl:
            vl.append(v)
        return vl.index(v)

    cho = list(CHO[goc])
    if hang["loai"] == "van-tai" and goc == "xe-con":  # taxi: tên hãng hai bên cửa
        cho += hai_ben("dan-ngang", 2, .05, .62, 1.5, .375)
    if hang["ma"] == "ong-tho":  # thùng giao hàng sau yên
        for h, tai in ((TRUOC, (0, .5, 1.13)), (SAU, (0, .96, 1.13)), (PHAI, (.23, .73, 1.13)), (TRAI, (-.23, .73, 1.13))):
            cho.append(("bien", "bien-vuong", tai, h, .46, .46, .02))
        cho.append(("bien", "bien-vuong", (0, .73, 1.36), (0, 0, -1), .46, .46, .02))
    for kieu, anh, *x in cho:
        if kieu == "dan":
            dan(tam, cay, so(anh), *x)
        else:
            bien(tam, so(anh), 0, *x)

    luoi = bpy.data.meshes.new("bien-hieu")
    luoi.from_pydata(tam.d, [], tam.m)
    for v in vl:
        luoi.materials.append(v)
    luoi.polygons.foreach_set("material_index", tam.vl)
    lop = luoi.uv_layers.new(name="Anh")
    for i, q in enumerate(luoi.loops):
        lop.data[i].uv = tam.uv[q.vertex_index]
    luoi.update()
    b = bpy.data.objects.new("bien-hieu", luoi)
    bpy.context.scene.collection.objects.link(b)
    b.parent = vat

    p = f"thuong-hieu/{hang['loai']}/{hang['ma']}"
    glb = kho.MO_HINH / f"{p}.glb"
    glb.parent.mkdir(parents=True, exist_ok=True)
    tam_f = glb.with_name("_dang-xuat.glb")
    bpy.ops.export_scene.gltf(filepath=str(tam_f), export_format="GLB", export_apply=True, export_animations=False,
                              export_vertex_color="ACTIVE", export_all_vertex_colors=False)
    tam_f.replace(glb)
    f = kho.BLEND / f"{p}.blend"
    f.parent.mkdir(parents=True, exist_ok=True)
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(f), compress=True)
    print("XONG", p, glb.stat().st_size // 1024, "KB")
    return p


def main():
    chon = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ds = json.loads((LOGO / "danh-sach.json").read_text(encoding="utf-8"))
    la = set(chon) - {h["ma"] for h in ds}
    if la:
        raise SystemExit(f"Không có hãng: {', '.join(sorted(la))}")
    for h in ds:
        if not chon or h["ma"] in chon:
            lam(h)
    d = kho.doc_danh_muc()
    d["bo"]["thuong-hieu"] = [f"thuong-hieu/{h['loai']}/{h['ma']}" for h in ds if (kho.MO_HINH / f"thuong-hieu/{h['loai']}/{h['ma']}.glb").exists()]
    kho.ghi_danh_muc(d)


main()
