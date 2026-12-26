"""Kho mô hình: mỗi mô hình một file, xếp theo  loại/kiểu/tên,  ví dụ  xe-co/o-to/xe-con.

File  danh-muc.json  ghi tên tiếng Việt của các loại, và mô hình nào do bộ (script) nào dựng, nằm ở đâu.
Lệnh, chạy bằng Python thường:
  python script-blender/kho.py kiem-tra                            so danh mục với các file đang có
  python script-blender/kho.py chuyen xe-co/o-to/xe-con xe-co/xe-dich-vu    dời mô hình sang kiểu khác
"""
import json
import os
import struct
import sys
import tempfile
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
MO_HINH, BLEND, DANH_MUC = GOC / "mo-hinh", GOC / "file-blender", GOC / "danh-muc.json"
XA = GOC / "mo-hinh-xa"  # bản nhẹ để vẽ ở xa, cùng đường dẫn với mo-hinh/
CHUA_XEP = "chua-phan-loai"


def doc_danh_muc():
    return json.loads(DANH_MUC.read_text(encoding="utf-8"))


def ghi_danh_muc(d):
    DANH_MUC.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def duong(bo, ten):
    """Chỗ của mô hình trong kho. Mô hình mới chưa có trong danh mục thì vào chua-phan-loai/."""
    d = doc_danh_muc()
    ds = d["bo"].setdefault(bo, [])
    for p in ds:
        if p.rsplit("/", 1)[-1] == ten:
            return p
    p = f"{CHUA_XEP}/{ten}"
    if any(p in x for x in d["bo"].values()):
        raise SystemExit(f"Đã có mô hình khác tên {ten} trong {CHUA_XEP}/. Hãy dời nó sang loại khác trước.")
    ds.append(p)
    ghi_danh_muc(d)
    print(f"MỚI: {p}. Dời vào đúng loại bằng lệnh:  python script-blender/kho.py chuyen {p} <loại>/<kiểu>")
    return p


def ghi_file(f, noi_dung):
    """Ghi ra file tạm rồi đổi tên, để trang xem không đọc trúng file dở dang."""
    f.parent.mkdir(parents=True, exist_ok=True)
    tam = f.with_name("_" + f.name)
    tam.write_bytes(noi_dung)
    os.replace(tam, f)


# ----- tách một file .glb nhiều mô hình -----
def doc_glb(d):
    n = struct.unpack_from("<I", d, 12)[0]
    return json.loads(d[20:20 + n]), d[28 + n:]


def doc_dau(f):
    """Phần chữ của file .glb, không đọc cả file."""
    with open(f, "rb") as x:
        d = x.read(20)
        return x.read(struct.unpack_from("<I", d, 12)[0])


def tach_glb(d):
    """Trả về {tên: nội dung .glb}, mỗi vật ở ngoài cùng một file, đặt lại về gốc toạ độ. Số liệu giữ nguyên từng byte."""
    J, B = doc_glb(d)
    if J.get("skins") or J.get("animations"):
        raise ValueError("Bộ có xương thì phải giữ chung một file")
    ra = {}
    for goc in J["scenes"][J.get("scene", 0)]["nodes"]:
        K = {k: J[k] for k in ("asset", "extensionsUsed", "extensionsRequired") if k in J}
        so, bang = {}, bytearray()

        def lay(loai, i, sua):
            """Chép mục thứ i của bảng `loai` sang file mới, mỗi mục một lần."""
            if (loai, i) not in so:
                m = json.loads(json.dumps(J[loai][i]))
                sua(m)
                K.setdefault(loai, []).append(m)
                so[loai, i] = len(K[loai]) - 1
            return so[loai, i]

        def khuc(v):
            o = v.get("byteOffset", 0)
            bang.extend(b"\0" * (-len(bang) % 4))
            v["buffer"], v["byteOffset"] = 0, len(bang)
            bang.extend(B[o:o + v["byteLength"]])

        def so_lieu(a):
            a["bufferView"] = lay("bufferViews", a["bufferView"], khuc)

        def chat(m):
            if "textures" in J:
                raise ValueError("Chưa tách được mô hình có ảnh bề mặt")

        def luoi(m):
            for p in m["primitives"]:
                p["attributes"] = {k: lay("accessors", i, so_lieu) for k, i in p["attributes"].items()}
                if "indices" in p:
                    p["indices"] = lay("accessors", p["indices"], so_lieu)
                if "material" in p:
                    p["material"] = lay("materials", p["material"], chat)

        def nut(i):
            q = json.loads(json.dumps(J["nodes"][i]))
            if "mesh" in q:
                q["mesh"] = lay("meshes", q["mesh"], luoi)
            K.setdefault("nodes", []).append(q)
            cho = len(K["nodes"]) - 1
            if "children" in q:
                q["children"] = [nut(c) for c in q["children"]]
            return cho

        cho = nut(goc)
        K["nodes"][cho].pop("translation", None)
        K["scene"], K["scenes"] = 0, [{"name": J["nodes"][goc]["name"], "nodes": [cho]}]
        bang.extend(b"\0" * (-len(bang) % 4))
        K["buffers"] = [{"byteLength": len(bang)}]
        h = json.dumps(K, ensure_ascii=False, separators=(",", ":")).encode()
        h += b" " * (-len(h) % 4)
        ra[J["nodes"][goc]["name"]] = struct.pack("<4sII", b"glTF", 2, 28 + len(h) + len(bang)) + struct.pack("<I4s", len(h), b"JSON") + h + struct.pack("<I4s", len(bang), b"BIN\0") + bytes(bang)
    return ra


# ----- phần chạy trong Blender -----
def tach_blend(cho_luu):
    """Lưu từng vật của cảnh đang mở thành file .blend riêng. cho_luu: {tên vật: đường dẫn trong kho}."""
    import bpy
    with tempfile.TemporaryDirectory() as tam:
        for ten, p in cho_luu.items():
            o = bpy.data.objects[ten]
            canh = bpy.data.scenes.new("Canh")
            canh.collection.objects.link(o)
            vi_tri, o.location = o.location.copy(), (0, 0, 0)
            bpy.data.libraries.write(str(Path(tam) / f"{ten}.blend"), {canh}, compress=True)
            o.location = vi_tri
            bpy.data.scenes.remove(canh)
        for ten, p in cho_luu.items():  # mở lại rồi lưu, để thành file .blend bình thường có đủ giao diện
            f = BLEND / f"{p}.blend"
            f.parent.mkdir(parents=True, exist_ok=True)
            bpy.ops.wm.open_mainfile(filepath=str(Path(tam) / f"{ten}.blend"), load_ui=False)
            bpy.context.scene.name = "Scene"
            for im in bpy.data.images:  # ảnh dùng chung thì trỏ tương đối, để chép cả kho sang máy khác vẫn thấy
                if im.source == "FILE" and "chat-lieu" in im.filepath.replace("\\", "/"):
                    im.filepath = "//" + "../" * len(p.split("/")) + "chat-lieu/" + im.filepath.replace("\\", "/").rsplit("/", 1)[-1]
            bpy.context.preferences.filepaths.save_version = 0
            bpy.ops.wm.save_as_mainfile(filepath=str(f), compress=True, relative_remap=False)


# ----- lệnh -----
def kiem_tra():
    d, loi = doc_danh_muc(), []
    co = {f.relative_to(MO_HINH).with_suffix("").as_posix() for f in MO_HINH.rglob("*.glb") if not f.name.startswith("_")}
    ghi = [p for ds in d["bo"].values() for p in ds]
    loi += [f"Ghi hai lần: {p}" for p in sorted(set(ghi)) if ghi.count(p) > 1]
    loi += [f"Thiếu file: mo-hinh/{p}.glb" for p in ghi if p not in co]
    loi += [f"Thiếu file: file-blender/{p}.blend" for p in ghi if not (BLEND / f"{p}.blend").exists()]
    # khuôn chung không bày ra cảnh; bộ người ghép cố ý không có bản nhẹ (xem nhe_xuong.py); địa danh có sẵn mẫu "-xa" đi kèm
    loi += [f"Thiếu bản nhẹ: mo-hinh-xa/{p}.glb" for p in ghi if p in co and not p.startswith(("thuong-hieu/khuon/", "nhan-vat/nguoi-ghep/")) and not p.endswith("-xa") and f"{p}-xa" not in co and not (XA / f"{p}.glb").exists()]
    loi += [f"Mục khong_goi ghi mẫu không có: {p}" for p in d.get("khong_goi", []) if p not in ghi]
    for cu, moi in d.get("thay_the", {}).items():  # xe đời đầu đã thay bằng xe thương hiệu
        loi += [f"Không có {moi} để thay cho {cu}"] * (moi not in co)
        loi += [f"Thiếu file: mo-hinh-xa/{cu}.glb, chạy lang-mua-hoi/xe_hang.py"] * (not (XA / f"{cu}.glb").exists())
    for p in sorted(co):  # mẫu của hãng đọc lưới từ khuôn chung, khuôn đổi mà chưa ghép lại thì hỏng
        f = MO_HINH / f"{p}.glb"
        for b in json.loads(doc_dau(f)).get("buffers", []):
            if "uri" in b and not ((k := f.parent / b["uri"]).exists() and k.stat().st_size == b["byteLength"]):
                loi.append(f"Khuôn đã đổi, cần ghép lại bằng lam-dep/lam.py: {p}")
    for p in sorted(co | set(ghi)):
        q = p.split("/")
        if len(q) != 3 or q[1] not in d["loai"].get(q[0], {}).get("kieu", {}):
            loi.append(f"Chưa xếp loại: {p}")
    print("\n".join(loi) or f"Ổn: {len(co)} mô hình, {len(d['loai'])} loại, {sum(len(x['kieu']) for x in d['loai'].values())} kiểu.")
    return not loi


def chuyen(tu, den):
    """Dời file .glb và .blend, rồi sửa danh mục để script và game vẫn tìm thấy."""
    tu = tu.replace("\\", "/").strip("/")
    den = den.replace("\\", "/").strip("/")
    d, moi = doc_danh_muc(), f"{den}/{tu.rsplit('/', 1)[-1]}"
    loai, _, kieu = den.partition("/")
    if kieu not in d["loai"].get(loai, {}).get("kieu", {}):
        raise SystemExit(f"Chưa có {den} trong danh-muc.json. Hãy thêm vào mục \"loai\" trước.")
    cap = [(g / f"{tu}{duoi}", g / f"{moi}{duoi}") for g, duoi in ((MO_HINH, ".glb"), (XA, ".glb"), (BLEND, ".blend"))]
    cap = [(a, b) for a, b in cap if a.exists()]
    if not cap:
        raise SystemExit(f"Không thấy mô hình {tu}")
    for a, b in cap:
        if b.exists():
            raise SystemExit(f"Đã có {b}")
    for a, b in cap:
        b.parent.mkdir(parents=True, exist_ok=True)
        os.replace(a, b)
    d["bo"] = {k: [moi if p == tu else p for p in v] for k, v in d["bo"].items()}
    d["khong_goi"] = [moi if p == tu else p for p in d.get("khong_goi", [])]
    ghi_danh_muc(d)
    print(f"Đã dời {tu} sang {moi}")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] == ["kiem-tra"]:
        sys.exit(0 if kiem_tra() else 1)
    elif len(sys.argv) == 4 and sys.argv[1] == "chuyen":
        chuyen(*sys.argv[2:])
    else:
        print(__doc__)
