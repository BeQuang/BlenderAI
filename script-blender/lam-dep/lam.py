"""Bản làm đẹp của xe và quán có thương hiệu: dựng hình, nướng ảnh, gắn màu và logo của hãng.

Kéo file này thả vào chay-script.bat để dựng cả hai mẫu thử. Dựng mẫu khác hoặc hãng khác:
  blender --background --factory-startup --python script-blender/lam-dep/lam.py -- canh-dieu suong-som
Hãng ô tô nào cũng dùng được thân xe này, hãng cà phê nào cũng dùng được quán này. Mỗi mẫu mất vài phút vì phải nướng ảnh.
"""
import json
import sys
from pathlib import Path

import bpy
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nuong as nu  # noqa: E402
import o_to  # noqa: E402
import quan_ca_phe  # noqa: E402
from nuong import ANH, CHAT_LIEU, VL, kho  # noqa: E402

LOGO = kho.GOC / "thuong-hieu"
NHANH = False  # True: nướng ảnh nhỏ, ít tia, để xem thử


def nap(f):
    return bpy.data.images.load(str(f), check_existing=True)


# ----- ô tô -----
XE = {  # tên: (màu, độ nhám, kim loại)
    "nhua": ("#1d1e20", .62, 0), "den-bong": ("#0b0c0e", .12, 0), "trong": ("#1b1a1a", .75, 0), "ghe": ("#a98662", .62, 0), "long-den": ("#1a1c20", .30, .6),
    "bac": ("#b9bcc0", .24, 1), "chrome": ("#e3e5e8", .10, 1), "mam": ("#a4a8ae", .27, 1), "lop": ("#1c1c1d", .86, 0), "mau": ("#ffffff", .36, .5), "nhan": ("#ffffff", .35, 0),
}
XE_RIENG = ("kinh", "kinh-den", "den-do", "den-trang", "den-hau", "guong", "huy-hieu", "ten-hang", "bien-so")


def o_to_dep(hang):
    tam = {k: bpy.data.materials.new(k) for k in (*XE, *XE_RIENG)}
    vat = o_to.lap(o_to.dung(.42), tam)
    nuong_vat = vat[:2]  # bốn bánh chung một lưới, nướng một bánh là đủ
    nu.trai(nuong_vat, "Nen", XE_RIENG, .0012)
    co = 1024 if NHANH else 2048

    def bui(ten):
        def f(n, l):
            ao = n.new("ShaderNodeAmbientOcclusion")
            ao.samples, ao.inputs["Distance"].default_value = 16, .45
            t, g, m, nh = n.new("ShaderNodeNewGeometry"), n.new("ShaderNodeSeparateXYZ"), n.new("ShaderNodeMapRange"), n.new("ShaderNodeTexNoise")
            l.new(t.outputs["Position"], g.inputs[0])
            l.new(g.outputs[2], m.inputs[0])
            m.inputs[1].default_value, m.inputs[2].default_value, m.inputs[3].default_value, m.inputs[4].default_value = .12, .85, 1, 0
            l.new(t.outputs["Position"], nh.inputs["Vector"])
            nh.inputs["Scale"].default_value, nh.inputs["Detail"].default_value = 7, 6
            k = n.new("ShaderNodeMath")
            k.operation = "MULTIPLY"
            l.new(m.outputs[0], k.inputs[0]), l.new(nh.outputs[0], k.inputs[1])
            c = n.new("ShaderNodeCombineColor")
            l.new(ao.outputs["AO"], c.inputs[0]), l.new(k.outputs[0], c.inputs[1])
            c.inputs[2].default_value = XE[ten][1] + 10 * XE[ten][2]  # gói độ nhám và kim loại vào một kênh
            return c.outputs[0]
        return nu.nut_tam(ten, f)

    a = nu.nuong(nuong_vat, "Nen", XE_RIENG, bui, co, 2 if NHANH else 6)
    khe = nu.khu_hat(a[..., 0])
    dat = np.clip((a[..., 1] - .28) * 1.6, 0, 1) ** 1.4
    dat = np.clip(dat * .55 + np.clip(.55 - khe, 0, 1) * .5, 0, .8)  # bụi bám thấp và trong khe
    kim = np.floor(a[..., 2]) / 10
    nham = a[..., 2] % 1
    nham = nham + (.88 - nham) * dat * .8
    orm = nu.thanh_anh("xe-bong-khe", np.dstack([khe ** 1.15, nham, kim * (1 - .7 * dat)]), chat=88)
    do = 1 - dat[..., None] * (1 - np.array([.70, .62, .53]))
    do = do * (.62 + .38 * np.clip(khe * 1.5, 0, 1))[..., None]
    im_do = nu.thanh_anh("xe-bui", np.clip(do, 0, 1) ** (1 / 2.2), True, 82)

    # logo dùng UV của riêng nó, phần còn lại dùng UV vừa trải; gộp về một lớp cho nhẹ
    for o in nuong_vat:
        U, V = o.data.uv_layers["Anh"], o.data.uv_layers["Nen"]
        ten = [m.name for m in o.data.materials]
        for p in o.data.polygons:
            if ten[p.material_index] not in XE_RIENG:
                for i in p.loop_indices:
                    U.data[i].uv = V.data[i].uv
        o.data.uv_layers.remove(V)
        o.data.uv_layers.active = U

    vl = {}
    for k, (m, nh, kim) in XE.items():
        m = hang["mau"]["nen"] if k == "mau" else hang["mau"]["nhan"] if k == "nhan" else m
        v = vl[k] = VL(k, m, 1, kim)
        v.nhan_mau(v.anh(im_do).outputs[0], v.mau)
        t = v.nut("SeparateColor")
        v.l.new(v.anh(orm, mau=False).outputs[0], t.inputs[0])
        v.l.new(t.outputs[1], v.p.inputs["Roughness"]), v.l.new(t.outputs[2], v.p.inputs["Metallic"])
        v.bong_khe(t.outputs[0])
        if k == "mau":  # lớp sơn bóng phủ ngoài
            v.p.inputs["Coat Weight"].default_value, v.p.inputs["Coat Roughness"].default_value = 1, .03
        if k == "trong":
            v.v.use_backface_culling = False
    vl["kinh"] = VL("kinh", "#0a0e10", .03, 0, .42)
    vl["kinh-den"] = VL("kinh-den", "#dfe6ea", .03, 0, .14)
    vl["den-do"] = VL("den-do", "#7a0a0c", .08, 0, .78)
    vl["guong"] = VL("guong", "#dfe4e8", .02, 1)
    vl["den-trang"] = VL("den-trang", "#ffffff", .3)
    vl["den-trang"].sang((1, .97, .92), 2.6)
    vl["den-hau"] = VL("den-hau", "#ff2a1a", .3)
    vl["den-hau"].sang((1, .06, .03), 2.2)
    for k, f, nh in (("huy-hieu", LOGO / hang["loai"] / hang["ma"] / "huy-hieu.png", .3), ("ten-hang", LOGO / hang["loai"] / hang["ma"] / "dan-ngang.png", .3), ("bien-so", ANH / "bien-so.png", .5)):
        v = vl[k] = VL(k, nham=nh)
        t = v.anh(nap(f))
        v.nhan_mau(t.outputs[0])
        if k != "bien-so":
            v.l.new(t.outputs[1], v.p.inputs["Alpha"])
            v.v.surface_render_method = "BLENDED"
    for o in vat[:2]:
        for i, m in enumerate(o.data.materials):
            o.data.materials[i] = vl[m.name.split(".")[0]].v
    for o in vat[:2]:
        for i, m in enumerate(o.data.materials):
            m.name = next(k for k in vl if vl[k].v == m)
    for k in tam.values():
        bpy.data.materials.remove(k)
    for k, v in vl.items():
        v.v.name = k
    vat[0].name = vat[0].data.name = hang["ma"]


# ----- quán cà phê -----
QUAN = {  # vật liệu không có ảnh: (độ nhám, kim loại, độ đục)
    "kinh-ly": (.04, 0, .22), "kinh": (.03, 0, .16), "thep": (.26, .95, 1), "son-bong": (.25, 0, 1), "nhua": (.48, 0, 1), "giay": (.85, 0, 1), "da-mai": (.22, 0, 1), "trang-men": (.35, 0, 1), "dong": (.30, .95, 1), "den": (.5, 0, 1),
}
RIENG = {"menu": ANH / "menu.png", "tranh": ANH / "tranh.png", "bang-dung": ANH / "bang-dung.png"}


def thu_nho_ngoai(o):
    """Tường hông, tường sau và mái ít chi tiết: thu nhỏ phần ảnh của chúng để dành chỗ cho mặt tiền và bên trong."""
    me = o.data
    me.uv_layers.active = me.uv_layers["Nen"]
    for p in me.polygons:
        c = p.center
        p.select = bool((abs(c.x) > 2.485 and c.y > -4.2 and abs(p.normal.x) > .9) or c.y > 4.35 or (c.z > 7.0 and c.y > -4.1) or (c.z > 3.45 and c.z < 7 and c.y > -3.0))
    bpy.context.view_layer.objects.active = o
    bpy.context.tool_settings.use_uv_select_sync = True
    lop = me.uv_layers["Nen"].data
    nho = [i for p in me.polygons if p.select for i in p.loop_indices]
    for i in nho:
        lop[i].uv = lop[i].uv * .4
    bo = {"la", "kinh", "kinh-ly", "den"}
    for p in me.polygons:
        p.select = me.materials[p.material_index].name.split(".")[0] not in bo
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.uv.pack_islands(rotate=False, scale=True, margin=.0008)
    bpy.ops.object.mode_set(mode="OBJECT")


def quan_dep(hang):
    q = quan_ca_phe.dung(hang)
    tam = {k: bpy.data.materials.new(k) for k in q.vl}
    o = q.ra(hang["ma"], tam)
    bo = ("la", "kinh", "kinh-ly", "den")
    nu.trai([o], "Nen", bo, .0008, 50)
    thu_nho_ngoai(o)
    co = 1024 if NHANH else 2048
    rieng = {**RIENG, "bien-ngang": LOGO / hang["loai"] / hang["ma"] / "bien-ngang.png", "bien-vuong": LOGO / hang["loai"] / hang["ma"] / "bien-vuong.png"}

    def khe_(ten):
        def f(n, l):
            c, x = n.new("ShaderNodeCombineColor"), []
            for d in (.35, 5):
                ao = n.new("ShaderNodeAmbientOcclusion")
                ao.samples, ao.inputs["Distance"].default_value = 16, d
                x.append(ao.outputs["AO"])
            l.new(x[0], c.inputs[0]), l.new(x[1], c.inputs[1])
            return c.outputs[0]
        return nu.nut_tam(ten, f)

    a = nu.nuong([o], "Nen", bo, khe_, co, 2 if NHANH else 4)
    khe = nu.khu_hat(a[..., 0] ** .6 * a[..., 1] ** .8)
    im_khe = nu.thanh_anh("quan-bong-khe", np.clip(khe * 1.12, 0, 1), chat=82)

    def mau_that(ten):
        """Bề mặt khuếch tán đúng màu, để ánh đèn hắt ra màu của gỗ, gạch."""
        v = VL("tam-" + ten, nham=1)
        f = rieng.get(ten) or CHAT_LIEU / f"{ten}-mau.jpg"
        if f.exists():
            v.nhan_mau(v.dinh(), v.anh(nap(f), "Anh").outputs[0])
        else:
            v.nhan_mau(v.dinh())
        return v.v

    w = bpy.data.worlds.new("den-tat")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[1].default_value = 0
    bpy.context.scene.world = w
    # ánh sáng nướng riêng rồi khử nhiễu, sau đó mới nhân với màu bề mặt, để hoa văn gạch và thớ gỗ vẫn nét
    a = nu.nuong([o], "Nen", bo, mau_that, co, 12 if NHANH else 64, "DIFFUSE", q.den)
    be_mat = nu.nuong([o], "Nen", bo, mau_that, co, 2, "DIFFUSE", loc=("COLOR",))
    sang = nu.khu_nhieu(a[..., :3]) * be_mat[..., :3]
    im_sang = nu.thanh_anh("quan-anh-den", np.clip(sang * 1.0, 0, 1) ** (1 / 2.2), True, 82)

    vl = {}
    for k in q.vl:
        nh, kim, duc = QUAN.get(k, (.85, 0, 1))
        v = vl[k] = VL(k, nham=nh, kim=kim, duc=duc)
        f = rieng.get(k)
        if k in ("kinh", "kinh-ly"):
            v.p.inputs["Base Color"].default_value = (.02, .025, .025, 1) if k == "kinh" else (.55, .6, .6, 1)
            v.v.use_backface_culling = False
            continue
        if k == "den":
            v.sang((1, .62, .30), 4)
            continue
        if k == "la":
            t = v.anh(nap(CHAT_LIEU / "la-mau.png"), "Anh")
            v.nhan_mau(v.dinh(), t.outputs[0])
            r = v.nut("Math", operation="GREATER_THAN")
            r.inputs[1].default_value = .4
            v.l.new(t.outputs[1], r.inputs[0]), v.l.new(r.outputs[0], v.p.inputs["Alpha"])
            v.v.use_backface_culling = False
            continue
        if k == "dong":
            v.p.inputs["Base Color"].default_value = (*nu.tuyen_tinh("#c9954a"), 1)
        elif f:  # chữ và tranh tự sáng bằng chính ảnh của nó cho nét
            t = v.anh(nap(f), "Anh")
            v.nhan_mau(t.outputs[0])
            v.p.inputs["Roughness"].default_value = .55
            v.l.new(t.outputs[0], v.p.inputs["Emission Color"])
            v.p.inputs["Emission Strength"].default_value = {"menu": .55, "tranh": .22, "bang-dung": .10}.get(k, .38)
            continue
        elif k in QUAN:
            v.nhan_mau(v.dinh())
        else:
            v.nhan_mau(v.dinh(), v.anh(nap(CHAT_LIEU / f"{k}-mau.jpg"), "Anh").outputs[0])
            t, n = v.nut("SeparateColor"), v.nut("NormalMap", uv_map="Anh")
            v.l.new(v.anh(nap(CHAT_LIEU / f"{k}-nham.jpg"), "Anh", False).outputs[0], t.inputs[0])
            v.l.new(t.outputs[1], v.p.inputs["Roughness"]), v.l.new(t.outputs[2], v.p.inputs["Metallic"])
            v.l.new(v.anh(nap(CHAT_LIEU / f"{k}-noi.jpg"), "Anh", False).outputs[0], n.inputs["Color"])
            v.l.new(n.outputs[0], v.p.inputs["Normal"])
        v.l.new(v.anh(im_sang, "Nen").outputs[0], v.p.inputs["Emission Color"])
        v.p.inputs["Emission Strength"].default_value = 1.6
    for i, m in enumerate(o.data.materials):
        o.data.materials[i] = vl[m.name.split(".")[0]].v
    for m in tam.values():
        bpy.data.materials.remove(m)
    for k, v in vl.items():
        v.v.name = k
    o.data.uv_layers.active = o.data.uv_layers["Anh"]
    bpy.data.worlds.remove(w)
    return im_khe, {k: v for k, v in vl.items() if k not in bo and k not in rieng}


def main():
    global NHANH
    chon = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if "nhanh" in chon:
        NHANH = True
        chon.remove("nhanh")
    ds = {h["ma"]: h for h in json.loads((LOGO / "danh-sach.json").read_text(encoding="utf-8"))}
    for ma in chon or ["canh-dieu", "suong-som"]:
        if ma not in ds:
            raise SystemExit(f"Không có hãng: {ma}")
        ham = {"o-to-sang": o_to_dep, "o-to-pho-thong": o_to_dep, "ca-phe": quan_dep}.get(ds[ma]["loai"])
        if not ham:
            raise SystemExit(f"Chưa có bản đẹp cho loại {ds[ma]['loai']}")
        bpy.ops.wm.read_factory_settings(use_empty=True)
        khe = ham(ds[ma])
        p = f"thuong-hieu/ban-dep/{ma}-dep"
        nu.xuat(p, khe)
        d = kho.doc_danh_muc()
        d["loai"]["thuong-hieu"]["kieu"].setdefault("ban-dep", "Bản làm đẹp (thử)")
        bo = d["bo"].setdefault("ban-dep", [])
        if p not in bo:
            bo.append(p)
        kho.ghi_danh_muc(d)


main()
