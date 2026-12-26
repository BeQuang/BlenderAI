"""Gói các mô hình Làng Mùa Hội thành một file nhỏ cho game: lang-mua-hoi.bin (chạy được bằng Python thường, cần numpy).

Trong file: dãy nén gzip gồm 4 byte độ dài, phần mục lục JSON, rồi các mảng số.
Toạ độ rút còn 16 bit, pháp tuyến và màu 8 bit; mắt thường không thấy khác mà nhẹ hơn khoảng 5 lần.
"""
import gzip
import json
import struct
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import chat  # noqa: E402
import kho  # noqa: E402

KIEU = {5120: "i1", 5121: "u1", 5122: "<i2", 5123: "<u2", 5125: "<u4", 5126: "<f4"}
SO = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}

muc, khoi, dai = {"xuong": [], "mau": {}}, [], 0


def ghi(a):
    global dai
    b = a.tobytes()
    khoi.append(b)
    dai += len(b)


BO = ("nha-cua", "cay-coi", "do-vat", "nhan-vat", "le-hoi", "thanh-pho", "vung-mien", "xe-co", "vui-choi", "the-thao", "vung-moi", "tro-choi", "trang-ram", "duoi-nuoc", "thu-cung", "vu-tru", "pho-phuong", "phim-truong", "truyen-bon", "duong-sat", "pho-vui", "cuu-lut", "phi-vu", "kinh-thanh", "bong-xe", "nong-trai", "vit-vang", "bao-tang", "noel", "duong-may", "su-kien", "gon", "bida", "dia-bay", "hang", "hoi-cho", "xay", "cuop-co", "tau-luon", "ghe-ngo", "nha-ma", "dien-thoai-ban", "pho-bien", "hoi-xuan", "khung-long", "dao-the-thao", "nhay-du", "truot-tuyet", "phuong-tien")
DM = kho.doc_danh_muc()["bo"]
# File gói không chứa ảnh, nên lấy bản nhẹ ở mo-hinh-xa/ (màu thật nằm sẵn ở đỉnh); mẫu có xương không có bản nhẹ thì lấy bản đủ.
# Xe đời đầu đã bỏ khỏi kho: game vẫn gọi tên cũ, lấy bản rút từ xe thương hiệu (xe_hang.py).
KHONG_GOI = set(kho.doc_danh_muc().get("khong_goi", []))  # mẫu còn trong kho nhưng game không gọi
for cho in [p for bo in BO for p in DM[bo] if p not in KHONG_GOI] + list(kho.doc_danh_muc()["thay_the"]):
    f = kho.XA / f"{cho}.glb"
    J, B = kho.doc_glb((f if f.exists() else kho.MO_HINH / f"{cho}.glb").read_bytes())

    def doc(i):
        a = J["accessors"][i]
        v = J["bufferViews"][a["bufferView"]]
        t, k = np.dtype(KIEU[a["componentType"]]), SO[a["type"]]
        o = v.get("byteOffset", 0) + a.get("byteOffset", 0)
        buoc = v.get("byteStride", t.itemsize * k)
        x = np.ndarray((a["count"], k), t, B, o, (buoc, t.itemsize))
        return x.astype("f8") / np.iinfo(t).max if a.get("normalized") else x

    if J.get("skins"):
        kh = J["skins"][0]
        cha = {c: i for i, q in enumerate(J["nodes"]) for c in q.get("children", [])}
        bi = doc(kh["inverseBindMatrices"]).reshape(-1, 4, 4)
        for j, m in zip(kh["joints"], bi):
            q = np.linalg.inv(m.T)[:3, 3]
            c = cha.get(j)
            muc["xuong"].append([J["nodes"][j]["name"], [round(float(x), 4) for x in q], kh["joints"].index(c) if c in kh["joints"] else -1])
    for q in J["nodes"]:
        if "mesh" not in q:
            continue
        assert q["name"] not in muc["mau"], f"trùng tên mô hình {q['name']}"
        manh = []
        for p in J["meshes"][q["mesh"]]["primitives"]:
            A = p["attributes"]
            P, N, C = doc(A["POSITION"]), doc(A["NORMAL"]), doc(A["COLOR_0"])[:, :3]
            o, _, chat_lieu = J["materials"][p["material"]]["name"].partition(".")
            C = C * chat.trung_binh(chat_lieu)
            I = doc(p["indices"]).ravel().astype("i8")
            lo, ro = P.min(0), np.maximum(np.ptp(P, 0), 1e-5)
            u = np.round((P - lo) / ro * 65535).astype("i8")
            du = np.diff(u, axis=0, prepend=0) & 0xFFFF
            for k in range(3):
                ghi((du[:, k] & 255).astype("u1"))
                ghi((du[:, k] >> 8).astype("u1"))
            for k in range(3):
                ghi(np.round(np.clip(N[:, k], -1, 1) * 127).astype("i1"))
            for k in range(3):
                ghi(np.round(np.sqrt(np.clip(C[:, k], 0, 1)) * 255).astype("u1"))
            di = np.diff(I, prepend=0)
            zz = ((di << 1) ^ (di >> 63)).astype("u4")
            for k in range(3):
                ghi(((zz >> (8 * k)) & 255).astype("u1"))
            e = {"o": o, "v": len(P), "i": len(I), "lo": [round(float(x), 5) for x in lo], "ro": [round(float(x), 5) for x in ro]}
            if "JOINTS_0" in A and J.get("skins"):
                e["x"] = 1
                W = doc(A["WEIGHTS_0"])
                w = np.round(W / W.sum(1, keepdims=True) * 255).astype("i8")
                w[:, 0] += 255 - w.sum(1)
                for k in range(4):
                    ghi(doc(A["JOINTS_0"])[:, k].astype("u1"))
                for k in range(4):
                    ghi(np.clip(w[:, k], 0, 255).astype("u1"))
            manh.append(e)
        muc["mau"][q["name"]] = manh
h = json.dumps(muc, separators=(",", ":")).encode()
ra = Path(sys.argv[1]) if len(sys.argv) > 1 else kho.GOC / "lang-mua-hoi.bin"
ra.write_bytes(gzip.compress(struct.pack("<I", len(h)) + h + b"".join(khoi), 9, mtime=0))
print("XONG", ra, ra.stat().st_size // 1024, "KB |", len(muc["mau"]), "mô hình,", sum(e["i"] for m in muc["mau"].values() for e in m) // 3, "tam giác")
