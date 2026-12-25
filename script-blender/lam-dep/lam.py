"""Làm đẹp cả bộ thương hiệu: dựng khuôn (hình, ảnh nướng), rồi ghép khuôn với màu và logo của từng hãng.

Kéo file này thả vào chay-script.bat để ghép lại cả bộ từ các khuôn đã có (nhanh, vài giây mỗi hãng). Làm riêng vài hãng, hoặc dựng lại khuôn:
  blender --background --factory-startup --python script-blender/lam-dep/lam.py -- canh-dieu suong-som
  blender --background --factory-startup --python script-blender/lam-dep/lam.py -- khuon:xe-con khuon:nha-lau
Dựng một khuôn mất vài phút vì phải nướng ảnh. Hãng nào dùng khuôn nào: xem  bo_mau.py.
"""
import json
import sys
from pathlib import Path

import bpy
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bo_mau  # noqa: E402
import khuon as kh  # noqa: E402
import nuong as nu  # noqa: E402
from nuong import ANH, CHAT_LIEU, VL, kho  # noqa: E402

NHANH = False  # True: nướng ảnh nhỏ, ít tia, để xem thử


def nap(f):
    return bpy.data.images.load(str(f), check_existing=True)


# ----- ô tô -----
XE = {  # tên: (màu, độ nhám, kim loại)
    "nhua": ("#1d1e20", .62, 0), "den-bong": ("#0b0c0e", .12, 0), "trong": ("#1b1a1a", .75, 0), "ghe": ("#a98662", .62, 0), "long-den": ("#1a1c20", .30, .6),
    "bac": ("#b9bcc0", .24, 1), "chrome": ("#e3e5e8", .10, 1), "mam": ("#a4a8ae", .27, 1), "lop": ("#1c1c1d", .86, 0), "son-nen": ("#ffffff", .36, .5), "son-chinh": ("#ffffff", .36, .3), "son-nhan": ("#ffffff", .35, .2), "vai-chinh": ("#ffffff", .92, 0), "vai": ("#2b2a2b", .9, 0), "go": ("#8a5a34", .6, 0), "da": ("#5b3a26", .5, 0), "sat": ("#33353a", .5, .7), "bia": ("#b98a58", .85, 0), "trang": ("#f1efe9", .5, 0), "may": ("#c79a5b", .7, 0),
}
XE_RIENG = ("kinh", "kinh-den", "den-do", "den-trang", "den-hau", "den-vang", "guong", "bien-so", *kh.ANH_HANG)


def xe_dep(ten, ham, co=2048):
    """ham(vật liệu) trả về các vật của xe. Vật dùng chung một lưới (bốn bánh) chỉ nướng một lần."""
    tam = {k: bpy.data.materials.new(k) for k in (*XE, *XE_RIENG)}
    vat = ham(tam)
    nuong_vat = list({o.data: o for o in reversed(vat)}.values())[::-1]
    nu.trai(nuong_vat, "Nen", XE_RIENG, .0012)
    co = co // 2 if NHANH else co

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
        tv = [m.name.split(".")[0] for m in o.data.materials]
        for p in o.data.polygons:
            if tv[p.material_index] not in XE_RIENG:
                for i in p.loop_indices:
                    U.data[i].uv = V.data[i].uv
        o.data.uv_layers.remove(V)
        o.data.uv_layers.active = U

    vl = {}
    for k, (m, nh, kim) in XE.items():
        v = vl[k] = VL(k, m, 1, kim)
        v.nhan_mau(v.anh(im_do).outputs[0], v.mau)
        t = v.nut("SeparateColor")
        v.l.new(v.anh(orm, mau=False).outputs[0], t.inputs[0])
        v.l.new(t.outputs[1], v.p.inputs["Roughness"]), v.l.new(t.outputs[2], v.p.inputs["Metallic"])
        v.bong_khe(t.outputs[0])
        if k.startswith("son"):  # lớp sơn bóng phủ ngoài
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
    vl["den-vang"] = VL("den-vang", "#ff9a1f", .1, 0, .85)
    vl["bien-so"] = VL("bien-so", nham=.5)
    vl["bien-so"].nhan_mau(vl["bien-so"].anh(nap(ANH / "bien-so.png")).outputs[0])
    for k in kh.ANH_HANG:
        vl[k] = VL(k, nham=.3)
    for o in nuong_vat:
        for i, m in enumerate(o.data.materials):
            o.data.materials[i] = vl[m.name.split(".")[0]].v
    dung = {m for o in nuong_vat for m in o.data.materials}
    for m in tam.values():
        bpy.data.materials.remove(m)
    for k, v in list(vl.items()):
        if v.v not in dung:
            bpy.data.materials.remove(v.v)
            del vl[k]
    for k, v in vl.items():
        v.v.name = k
    vat[0].name = vat[0].data.name = ten
    return None, vl


# ----- nhà, quán, xe đẩy: bề mặt lặp theo mét, cộng ảnh nướng bóng khe và ánh đèn -----
QUAN = {  # vật liệu không có ảnh: (độ nhám, kim loại, độ đục)
    "kinh-ly": (.04, 0, .22), "kinh": (.03, 0, .16), "thep": (.26, .95, 1), "son-bong": (.25, 0, 1), "nhua": (.48, 0, 1), "giay": (.85, 0, 1), "da-mai": (.22, 0, 1), "trang-men": (.35, 0, 1), "dong": (.30, .95, 1), "den": (.5, 0, 1), "guong": (.03, 1, 1), "nuoc": (.05, 0, .72), "do-an": (.42, 0, 1), "may": (.72, 0, 1),
}
QUAN_RIENG = ("la", "kinh", "kinh-ly", "den", "nuoc")
CHU = {f.stem: f for f in ANH.glob("*.png") if f.stem != "bien-so"}  # bảng thực đơn, tranh
CHU_SANG = {"menu": .55, "menu-tra": .55, "menu-do-an": .55, "menu-pho": .45, "tranh": .22, "bang-dung": .10, "bao-bi": .16}


def goc_vl(ten):
    """Tên bề mặt, bỏ đuôi màu hãng."""
    ten = ten.split(".")[0]
    return ten.rsplit("-", 1)[0] if kh.duoi(ten) else ten


def thu_nho(o, nho, bo):
    """Phần ít người nhìn (tường hông, tường sau, mái): thu nhỏ ảnh của nó để dành chỗ cho mặt tiền và bên trong."""
    me = o.data
    me.uv_layers.active = me.uv_layers["Nen"]
    bpy.context.view_layer.objects.active = o
    bpy.context.tool_settings.use_uv_select_sync = True
    lop = me.uv_layers["Nen"].data
    for i in [i for p in me.polygons if nho(p.center, p.normal) for i in p.loop_indices]:
        lop[i].uv = lop[i].uv * .4
    for p in me.polygons:
        p.select = goc_vl(me.materials[p.material_index].name) not in bo
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.uv.pack_islands(rotate=False, scale=True, margin=.0008)
    bpy.ops.object.mode_set(mode="OBJECT")


def quan_dep(ten, ham, co=2048, tia=32):
    """ham() trả về một Quan đã dựng xong. q.nho: hàm chọn mặt ít người nhìn. q.phu: khối chỉ để che và hắt sáng khi nướng."""
    q = ham()
    tam = {k: bpy.data.materials.new(k) for k in q.vl}
    o = q.ra(ten, tam)
    phu = q.phu.ra("phu", {k: bpy.data.materials.new("phu") for k in q.phu.vl}) if q.phu else None
    bo = {k for k in q.vl if goc_vl(k) in QUAN_RIENG}
    nu.trai([o], "Nen", bo, .0008, 50)
    if q.nho:
        thu_nho(o, q.nho, QUAN_RIENG)
    co = co // 2 if NHANH else co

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
    im_khe = nu.thanh_anh(f"{ten}-bong-khe", np.clip(khe * 1.12, 0, 1), chat=80)

    def mau_that(ten):
        """Bề mặt khuếch tán đúng màu, để ánh đèn hắt ra màu của gỗ, gạch."""
        v = VL("tam-" + ten, nham=1)
        k = goc_vl(ten)
        f = CHU.get(k) or CHAT_LIEU / f"{k}-mau.jpg"
        if f.exists():
            v.nhan_mau(v.dinh(), v.anh(nap(f), "Anh").outputs[0])
        else:
            v.nhan_mau(v.dinh())
        return v.v

    im_sang = None
    if q.den:
        w = bpy.data.worlds.new("den-tat")
        w.use_nodes = True
        w.node_tree.nodes["Background"].inputs[1].default_value = 0
        bpy.context.scene.world = w
        # ánh sáng nướng riêng rồi khử nhiễu, sau đó mới nhân với màu bề mặt, để hoa văn gạch và thớ gỗ vẫn nét
        a = nu.nuong([o], "Nen", bo, mau_that, co, 12 if NHANH else tia, "DIFFUSE", q.den)
        be_mat = nu.nuong([o], "Nen", bo, mau_that, co, 2, "DIFFUSE", loc=("COLOR",))
        sang = nu.khu_nhieu(a[..., :3]) * be_mat[..., :3]
        im_sang = nu.thanh_anh(f"{ten}-anh-den", np.clip(sang, 0, 1) ** (1 / 2.2), True, 80)
        bpy.data.worlds.remove(w)
    if phu:
        bpy.data.objects.remove(phu)

    vl = {}
    for ten_vl in q.vl:
        k = goc_vl(ten_vl)
        nh, kim, duc = QUAN.get(k, (.85, 0, 1))
        v = vl[ten_vl] = VL(ten_vl, nham=nh, kim=kim, duc=duc)
        if k in kh.ANH_HANG:
            v.p.inputs["Roughness"].default_value = .55
            continue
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
        if k in CHU:  # chữ và tranh tự sáng bằng chính ảnh của nó cho nét
            t = v.anh(nap(CHU[k]), "Anh")
            v.nhan_mau(t.outputs[0])
            v.p.inputs["Roughness"].default_value = .55
            v.l.new(t.outputs[0], v.p.inputs["Emission Color"])
            v.p.inputs["Emission Strength"].default_value = CHU_SANG[k]
            continue
        if k in QUAN:
            v.nhan_mau(v.dinh())
        else:
            v.nhan_mau(v.dinh(), v.anh(nap(CHAT_LIEU / f"{k}-mau.jpg"), "Anh").outputs[0])
            t, n = v.nut("SeparateColor"), v.nut("NormalMap", uv_map="Anh")
            v.l.new(v.anh(nap(CHAT_LIEU / f"{k}-nham.jpg"), "Anh", False).outputs[0], t.inputs[0])
            v.l.new(t.outputs[1], v.p.inputs["Roughness"]), v.l.new(t.outputs[2], v.p.inputs["Metallic"])
            v.l.new(v.anh(nap(CHAT_LIEU / f"{k}-noi.jpg"), "Anh", False).outputs[0], n.inputs["Color"])
            v.l.new(n.outputs[0], v.p.inputs["Normal"])
        if im_sang and k != "nuoc":
            v.l.new(v.anh(im_sang, "Nen").outputs[0], v.p.inputs["Emission Color"])
            v.p.inputs["Emission Strength"].default_value = 1.6
    for i, m in enumerate(o.data.materials):
        o.data.materials[i] = vl[m.name.split(".")[0]].v
    for m in tam.values():
        bpy.data.materials.remove(m)
    for k, v in vl.items():
        v.v.name = k
    o.data.uv_layers.active = o.data.uv_layers["Anh"]
    return (im_khe, {k: v for k, v in vl.items() if goc_vl(k) not in QUAN_RIENG and goc_vl(k) not in CHU and k not in kh.ANH_HANG}), vl


def lam_khuon(ten):
    kieu, ham, *k = bo_mau.KHUON[ten]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    khe, vl = {"xe": xe_dep, "quan": quan_dep}[kieu](ten, ham, *k)
    nu.xuat(f"{kh.KHUON}/{ten}", khe, lambda: [kh.nhan_mau_hang(v, k) for k, v in vl.items()])


def ghi_danh_muc(ds):
    d = kho.doc_danh_muc()
    d["loai"]["thuong-hieu"]["kieu"]["khuon"] = "Khuôn chung, chưa gắn hãng"
    d["bo"]["khuon"] = [f"{kh.KHUON}/{k}" for k in bo_mau.KHUON if kh.co_khuon(k)]
    d["bo"]["thuong-hieu"] = [f"thuong-hieu/{h['loai']}/{h['ma']}" for h in ds if (kho.MO_HINH / f"thuong-hieu/{h['loai']}/{h['ma']}.glb").exists()]
    kho.ghi_danh_muc(d)


def main():
    global NHANH
    chon = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if "nhanh" in chon:
        NHANH = True
        chon.remove("nhanh")
    ds = json.loads((kh.LOGO / "danh-sach.json").read_text(encoding="utf-8"))
    ma = {h["ma"]: h for h in ds}
    if la := [c for c in chon if c.removeprefix("khuon:") not in (bo_mau.KHUON if c.startswith("khuon:") else ma)]:
        raise SystemExit(f"Không có: {', '.join(la)}")
    for c in chon:
        if c.startswith("khuon:"):
            lam_khuon(c[6:])
    moi = {c[6:] for c in chon if c.startswith("khuon:")}
    for h in ds:
        phan = [(p, (0, 0, 0), 0) if isinstance(p, str) else p for p in bo_mau.ghep(h)]
        ten = {p[0] for p in phan}
        if h["ma"] in chon or not chon or moi & ten:  # khuôn đổi thì file .glb của các hãng dùng nó phải ghi lại
            if thieu := [k for k in ten if not kh.co_khuon(k)]:
                print(f"CHƯA GHÉP {h['ma']}: thiếu khuôn {', '.join(thieu)}")
            else:
                kh.lam_hang(h, phan, h["ma"] in chon or not chon)
    ghi_danh_muc(ds)


main()
