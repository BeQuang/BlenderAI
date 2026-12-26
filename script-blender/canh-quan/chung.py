"""Đồ nghề chung cho địa danh từng vùng. Mỗi vùng một script trong thư mục này:

    from chung import *
    k = Khoi("ngo-mon")                    # tên mô hình, không trùng tên nào đang có
    with k.o("goc.gach"): hop_nhe(k, "#a4523a", 0, 5, 0, 40, 10, 8)
    xong(k)                                # bóng khe thưa tia cho công trình lớn
    xuat_nhom("hue", {"ngo-mon": "cung-dinh"})

Chạy:  python3 script-blender/canh-quan/hue.py [--nhanh] [--game <thư mục game>]
`--nhanh` chỉ gói vào game để xem thử; không có thì lưu thêm từng file .glb, .blend vào kho và ghi danh-muc.json.

Ô màu có thể kèm chất liệu sau dấu chấm: "goc.da", "tuong.voi", "mai.ngoi". Màu đỉnh nhân với vân nên cứ chọn màu thật của vật.
Chất liệu có sẵn: voi be-tong gach ngoi da go tranh ton kim-loai gach-san gach-via nhua-duong vai vo-cay dat co cat bazan da-khoi
ngoi-ong vach-da luong san-da kinh. Tên không có chất liệu thì trơn (riêng tuong, mai, den tự lấy vôi, ngói, kính).
Mô hình đuôi `-xa` là bản nhìn xa: thật ít tam giác, cùng dáng và màu, game tự đổi.
"""
import fcntl
import gzip
import json
import struct
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path

DAY = Path(__file__).resolve().parent
sys.path.insert(0, str(DAY.parent / "lang-mua-hoi"))
sys.path.insert(0, str(DAY.parent))
from nhe import *  # noqa: E402,F403
import kho  # noqa: E402

GAME = Path(sys.argv[sys.argv.index("--game") + 1]) if "--game" in sys.argv else kho.GOC.parent / "game-mua-le-hoi"
NHANH = "--nhanh" in sys.argv
KIEU = {5120: "i1", 5121: "u1", 5122: "<i2", 5123: "<u2", 5125: "<u4", 5126: "<f4"}
SO = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}


def xong(k, ao=2.2, dam=.6, tia=10, **kw):
    return k.xong(ao=ao, dam=dam, tia=tia, **kw)


def goi(manh, ra):
    """Gói các .glb thành một file .bin cho game, cùng khuôn với lang-mua-hoi/dong_goi.py."""
    muc, khoi = {"xuong": [], "mau": {}}, []
    for ten, d in manh.items():
        J, B = kho.doc_glb(d)

        def doc(i):
            a = J["accessors"][i]
            v = J["bufferViews"][a["bufferView"]]
            t, n = np.dtype(KIEU[a["componentType"]]), SO[a["type"]]
            x = np.frombuffer(B, t, a["count"] * n, v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, n)
            return x.astype("f8") / np.iinfo(t).max if a.get("normalized") else x
        ds = []
        for q in J["nodes"]:
            for p in J["meshes"][q["mesh"]]["primitives"] if "mesh" in q else ():
                A = p["attributes"]
                P, N, C, I = doc(A["POSITION"]), doc(A["NORMAL"]), doc(A["COLOR_0"])[:, :3], doc(p["indices"]).ravel().astype("i8")
                lo, ro = P.min(0), np.maximum(np.ptp(P, 0), 1e-5)
                du = np.diff(np.round((P - lo) / ro * 65535).astype("i8"), axis=0, prepend=0) & 0xFFFF
                for j in range(3):
                    khoi += [(du[:, j] & 255).astype("u1").tobytes(), (du[:, j] >> 8).astype("u1").tobytes()]
                khoi += [np.round(np.clip(N[:, j], -1, 1) * 127).astype("i1").tobytes() for j in range(3)]
                khoi += [np.round(np.sqrt(np.clip(C[:, j], 0, 1)) * 255).astype("u1").tobytes() for j in range(3)]
                di = np.diff(I, prepend=0)
                zz = ((di << 1) ^ (di >> 63)).astype("u4")
                khoi += [((zz >> (8 * j)) & 255).astype("u1").tobytes() for j in range(3)]
                ds.append({"o": J["materials"][p["material"]]["name"], "v": len(P), "i": len(I), "lo": [round(float(x), 5) for x in lo], "ro": [round(float(x), 5) for x in ro]})
        muc["mau"][ten] = ds
    h = json.dumps(muc, separators=(",", ":")).encode()
    kho.ghi_file(ra, gzip.compress(struct.pack("<I", len(h)) + h + b"".join(khoi), 9, mtime=0))
    for t, ds in muc["mau"].items():
        print(f"  {t}: {sum(e['i'] for e in ds) // 3} tam giác, {len(ds)} chất liệu")
    print("GÓI", ra.name, ra.stat().st_size // 1024, "KB")


@contextmanager
def khoa():
    """Nhiều script cùng chạy thì lần lượt ghi danh mục."""
    with open(Path(tempfile.gettempdir()) / "danh-muc.khoa", "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        yield


def xuat_nhom(nhom, kieu):
    """Xuất mọi mô hình trong cảnh. `kieu`: {tên: kiểu trong loại nha-cua}, tên thiếu thì vào nha-cua/dia-danh."""
    with tempfile.TemporaryDirectory() as tam:
        f = Path(tam) / "bo.glb"
        bpy.ops.export_scene.gltf(filepath=str(f), export_format="GLB", export_apply=True, export_animations=False,
                                  export_vertex_color="ACTIVE", export_all_vertex_colors=False, export_texcoords=False)
        manh = kho.tach_glb(f.read_bytes())
    goi(manh, GAME / "src" / "assets" / f"canh-{nhom}.bin")
    if NHANH:
        return
    cho = {t: f"nha-cua/{kieu.get(t, 'dia-danh')}/{t}" for t in manh}
    with khoa():
        d = kho.doc_danh_muc()
        d["loai"]["nha-cua"]["kieu"].setdefault("dia-danh", "Địa danh")
        d["bo"][f"canh-{nhom}"] = list(cho.values())
        kho.ghi_danh_muc(d)
    for t, noi in manh.items():
        kho.ghi_file(kho.MO_HINH / f"{cho[t]}.glb", noi)
    kho.tach_blend(cho)
