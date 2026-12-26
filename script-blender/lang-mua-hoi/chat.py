"""Bảng chất liệu dùng chung và phần ghi file .glb của bộ Làng Mùa Hội.

Mỗi chất liệu là ba ảnh lặp trong chat-lieu/ (<tên>-mau, -noi, -nham). Mô hình chỉ trỏ tới ảnh nên nhẹ, và cả thế giới dùng chung một bộ ảnh.
Tên vật liệu trong .glb là "<ô màu>.<chất liệu>", ví dụ "goc.go", "tuong.voi".
Màu đỉnh của bản đầy đủ đã chia cho màu trung bình của ảnh, để màu nhìn thấy (màu đỉnh x ảnh) đúng bằng màu ghi trong script.
"""
import json
import struct

import numpy as np

# tên: (cỡ một lần lặp ảnh, mét; màu trung bình tuyến tính; độ nhám; kim loại; độ gắt của vân nổi)
CO_ANH = {
    "voi": (3, (.705, .679, .623), 1, 0, .8), "be-tong": (3, (.334, .318, .278), 1, 0, 1), "gach": (1.35, (.305, .150, .102), 1, 0, 1),
    "gach-san": (1.5, (.325, .109, .056), 1, 0, 1), "gach-via": (2, (.243, .221, .183), 1, 0, 1), "gach-bong": (1.6, (.476, .393, .285), 1, 0, 1),
    "ngoi": (1.7, (.220, .057, .026), 1, 0, 1), "ton": (2.4, (.484, .486, .477), 1, 1, 1), "go": (1, (.334, .207, .108), 1, 0, 1),
    "kim-loai": (1.6, (.698, .681, .650), 1, 0, 1), "vai": (1.2, (.578, .571, .546), 1, 0, 1), "tranh": (2, (.241, .165, .068), 1, 0, 1),
    "da": (1.6, (.207, .195, .164), 1, 0, 1), "vo-cay": (1.3, (.186, .150, .103), 1, 0, 1), "nhua-duong": (4, (.103, .101, .092), 1, 0, 1),
    "dat": (4, (.253, .159, .085), 1, 0, 1), "co": (2.5, (.095, .122, .030), 1, 0, 1), "vua-min": (2.5, (.801, .776, .721), 1, 0, .7),
    "go-tron": (.9, (.586, .552, .511), 1, 0, .8), "dat-nung": (.8, (.631, .631, .631), 1, 0, .9), "long": (.45, (.547, .547, .547), 1, 0, 1),
    "vay": (.6, (.557, .557, .557), 1, 0, 1), "da-thu": (.7, (.644, .644, .644), 1, 0, 1), "hat": (1.2, (.718, .718, .718), 1, 0, 1),
    "la-xanh": (.5, (.505, .505, .505), 1, 0, .8), "son": (1.5, (.962, .962, .962), 1, 0, .5),
}
# không có ảnh: (độ nhám, kim loại)
CO_TRON = {"nhua": (.45, 0), "men": (.12, 0), "da-nguoi": (.6, 0), "kinh": (.06, 0), "kinh-trong": (.05, 0), "thep": (.28, .95), "vang": (.3, .9), "dong": (.42, .85), "cao-su": (.85, 0), "nuoc": (.04, 0), "ngoc": (.15, 0), "phang": (.75, 0)}
# bảng lá có nền trong suốt: (file, cắt nền)
CO_LA = {"la": "la-mau.png", "la-2": "la-2-mau.png"}
# màu nhuộm sẵn cho các ô để trắng, chỉ để xem; game tự đổi baseColorFactor
MAU_O = {"tuong": "#e9d3a4", "mai": "#b5563a", "mau": "#b8433a", "ao": "#8a3f4f", "quan": "#2c2b30", "toc": "#1f1815", "da": "#d9a67f", "mu": "#d8c08a", "phu": "#d6b35a", "dai": "#8f2a2a"}
DUC_KINH = .3  # độ đục của "kinh-trong"
TU_SANG = {"den": .35, "sang": .45}  # phần của màu trung bình tự phát ra; ban đêm game tăng emissiveIntensity


def tuyen_tinh(h):
    c = np.array([int(h.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)])
    return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)


def co_chat(ten):
    return ten in CO_ANH or ten in CO_TRON or ten in CO_LA


def trung_binh(ten):
    return np.array(CO_ANH[ten][1]) if ten in CO_ANH else np.ones(3)


def ghi_glb(ten, manh, sau, mau_o=None, xa=False):
    """manh: {tên vật liệu: (P, N, UV, C, tam giác)}. sau: số cấp folder tới gốc dự án. xa: bản nhẹ, không ảnh, không UV."""
    J = {"asset": {"version": "2.0", "generator": "BlenderAI lang-mua-hoi"}, "scene": 0, "scenes": [{"name": ten, "nodes": [0]}],
         "nodes": [{"name": ten, "mesh": 0}], "meshes": [{"name": ten, "primitives": []}], "materials": [], "accessors": [], "bufferViews": []}
    B, anh = bytearray(), {}

    def day(a, loai, kieu, dich, chuan=False, bien=False, buoc=0):
        v = {"buffer": 0, "byteOffset": len(B), "byteLength": a.nbytes, "target": dich}
        if buoc:
            v["byteStride"] = buoc
        B.extend(a.tobytes())
        B.extend(b"\0" * (-len(B) % 4))
        J["bufferViews"].append(v)
        q = {"bufferView": len(J["bufferViews"]) - 1, "componentType": loai, "count": len(a), "type": kieu}
        if chuan:
            q["normalized"] = True
        if bien:
            q["min"], q["max"] = [float(x) for x in a.min(0)], [float(x) for x in a.max(0)]
        J["accessors"].append(q)
        return len(J["accessors"]) - 1

    def tai(f):
        if f not in anh:
            J.setdefault("samplers", [{"magFilter": 9729, "minFilter": 9987, "wrapS": 10497, "wrapT": 10497}])
            J.setdefault("images", []).append({"uri": "../" * sau + "chat-lieu/" + f})
            J.setdefault("textures", []).append({"source": len(J["images"]) - 1, "sampler": 0})
            anh[f] = len(J["textures"]) - 1
        return {"index": anh[f]}

    luong_tu = False
    for vl, (P, N, U, C, F) in manh.items():
        o, _, chat = vl.partition(".")
        m = {"name": vl, "pbrMetallicRoughness": {}}
        r = m["pbrMetallicRoughness"]
        r["baseColorFactor"] = [round(float(x), 4) for x in tuyen_tinh((mau_o or {}).get(o) or MAU_O.get(o, "#ffffff"))] + [1]
        if xa:
            r["roughnessFactor"], r["metallicFactor"] = .8, 0
        elif chat in CO_ANH:
            r["roughnessFactor"], r["metallicFactor"] = CO_ANH[chat][2:4]
            r["baseColorTexture"], r["metallicRoughnessTexture"] = tai(f"{chat}-mau.jpg"), tai(f"{chat}-nham.jpg")
            m["normalTexture"] = tai(f"{chat}-noi.jpg") | {"scale": CO_ANH[chat][4]}
        elif chat in CO_LA:
            r["baseColorTexture"], r["roughnessFactor"], r["metallicFactor"] = tai(CO_LA[chat]), .75, 0
            m["alphaMode"], m["alphaCutoff"], m["doubleSided"] = "MASK", .5, True
        else:
            r["roughnessFactor"], r["metallicFactor"] = CO_TRON[chat]
        if chat == "la-xanh":
            m["doubleSided"] = True
        if chat == "kinh-trong" and not xa:  # ly, lọ, tủ kính nhìn thấy đồ bên trong
            m["alphaMode"], r["baseColorFactor"][3] = "BLEND", DUC_KINH
        if o in TU_SANG:
            m["emissiveFactor"] = [round(float(x) * TU_SANG[o] * (.3 if chat == "kinh" else 1), 4) for x in np.clip(C.mean(0), 0, 1)]
        J["materials"].append(m)
        A = {"POSITION": day(P.astype("<f4"), 5126, "VEC3", 34962, bien=True)}
        if xa:
            A["NORMAL"] = day(N.astype("<f4"), 5126, "VEC3", 34962)
        else:
            q = np.zeros((len(N), 4), "i1")
            q[:, :3] = np.round(np.clip(N, -1, 1) * 127)
            A["NORMAL"], luong_tu = day(q, 5120, "VEC3", 34962, chuan=True, buoc=4), True
            if chat in CO_ANH or chat in CO_LA:
                A["TEXCOORD_0"] = day(U.astype("<f4"), 5126, "VEC2", 34962)
        A["COLOR_0"] = day(np.round(np.c_[np.clip(C, 0, 1), np.ones(len(C))] * 65535).astype("<u2"), 5123, "VEC4", 34962, chuan=True)
        kieu = ("<u2", 5123) if len(P) < 65536 else ("<u4", 5125)
        J["meshes"][0]["primitives"].append({"attributes": A, "indices": day(np.asarray(F).ravel().astype(kieu[0]), kieu[1], "SCALAR", 34963), "material": len(J["materials"]) - 1})
    if luong_tu:
        J["extensionsUsed"] = J["extensionsRequired"] = ["KHR_mesh_quantization"]
    J["buffers"] = [{"byteLength": len(B)}]
    h = json.dumps(J, ensure_ascii=False, separators=(",", ":")).encode()
    h += b" " * (-len(h) % 4)
    return struct.pack("<4sII", b"glTF", 2, 28 + len(h) + len(B)) + struct.pack("<I4s", len(h), b"JSON") + h + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B)
