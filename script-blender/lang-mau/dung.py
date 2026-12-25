"""Dựng mọi mô hình của Làng mẫu ra mo-hinh/ và file-blender/.

    python script-blender/lang-mau/dung.py [tên mô hình ...]            chỉ xuất .glb (cần numpy)
    kéo file này thả vào chay-script.bat                                xuất cả .blend
Ảnh bề mặt phải có trước trong chat-lieu/ (xem chat_lieu.py).
"""
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import do  # noqa: E402
import khoi  # noqa: E402
import nha  # noqa: E402
import numpy as np  # noqa: E402

kho = khoi.kho
try:
    import bpy  # noqa: F401
except ImportError:
    bpy = None


def chay(chon):
    d, cho = kho.doc_danh_muc(), []
    khac = {p.rsplit("/", 1)[-1] for b, v in d["bo"].items() if b != "lang-mau" for p in v}
    cu = {p.rsplit("/", 1)[-1]: p for p in d["bo"].get("lang-mau", [])}
    for bo in (nha.tat_ca(), do.tat_ca()):
        for noi, ds in bo.items():
            for i, f in enumerate(ds):
                khoi.rng = nha.rng = do.rng = np.random.default_rng(zlib.crc32(f"{noi}{i}".encode()))
                k = f()
                assert k.ten not in khac, f"trùng tên {k.ten}"
                p = cu.get(k.ten, f"{noi}/{k.ten}")  # đã dời bằng kho.py thì theo chỗ mới
                cho.append(p)
                if chon and k.ten not in chon:
                    continue
                kho.ghi_file(kho.MO_HINH / f"{p}.glb", k.glb(len(p.split("/"))))
                if bpy:
                    k.blend(kho.BLEND / f"{p}.blend")
                print(f"{p:44} {k.tam_giac():7} tam giác")
    d["bo"]["lang-mau"] = cho
    kho.ghi_danh_muc(d)


if __name__ == "__main__":
    chay(set(a for a in (sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:] if not bpy or "blender" not in sys.argv[0].lower() else []) if not a.startswith("-")))
