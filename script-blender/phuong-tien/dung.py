"""Dựng bộ phương tiện Việt Nam.

  python script-blender/phuong-tien/dung.py                    dựng lại tất cả
  python script-blender/phuong-tien/dung.py xe-cong-an xich-lo  chỉ dựng vài mẫu
  XEM=thu-muc NHANH=1 python .../dung.py xe-cong-an            dựng nháp, chỉ chụp ảnh vào thu-muc, không ghi vào kho

Cần Python có bpy, numpy; hoặc kéo file này thả vào chay-script.bat.
"""
import importlib
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nen  # noqa: E402
from nen import bpy, kho, nu  # noqa: E402

BO = "phuong-tien"
# script: các mẫu của nó nằm trong bảng MAU_XE = {đường dẫn trong kho: (hàm dựng, tuỳ chọn)}
SCRIPT = [f.stem for f in sorted(Path(__file__).resolve().parent.glob("*.py")) if f.stem not in ("nen", "dung", "ve_anh", "chup_glb")]


def bang():
    ra = {}
    for s in SCRIPT:
        ra |= importlib.import_module(s).MAU_XE
    return ra


def ghi_danh_muc(ds, goi=True):
    """goi: game Làng Mùa Hội có gọi mẫu này không; không thì ghi vào khong_goi để dong_goi.py bỏ qua."""
    khoa = kho.DANH_MUC.with_name("_danh-muc.khoa")  # nhiều tiến trình dựng cùng lúc thì chờ nhau
    for _ in range(300):
        try:
            os.close(os.open(khoa, os.O_CREAT | os.O_EXCL))
            break
        except FileExistsError:
            time.sleep(.1)
    try:
        _ghi(ds, goi)
    finally:
        khoa.unlink(missing_ok=True)


def _ghi(ds, goi):
    d = kho.doc_danh_muc()
    cu = d["bo"].setdefault(BO, [])
    for p in ds:
        if p not in cu:
            cu.append(p)
    for b, q in d["bo"].items():  # mẫu làm lại thì bộ này giữ, bộ cũ thôi
        if b != BO:
            d["bo"][b] = [p for p in q if p not in cu]
    d["khong_goi"] = sorted(set(d["khong_goi"]) - set(ds) | (set() if goi else set(ds)))
    kho.ghi_danh_muc(d)


def main():
    chon = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [a for a in sys.argv[1:] if not a.startswith("-") and not a.endswith(".py")]
    xem, tat_ca = os.environ.get("XEM"), bang()
    if la := set(chon) - {p.rsplit("/", 1)[-1] for p in tat_ca}:
        raise SystemExit(f"Không có: {', '.join(la)}")
    for p, (ham, tc) in tat_ca.items():
        ten = p.rsplit("/", 1)[-1]
        if chon and ten not in chon:
            continue
        t = time.time()
        bpy.ops.wm.read_factory_settings(use_empty=True)
        vat = nen.hoan_thien(ten, ham, tc.get("co", 1024), dat=tc.get("dat", True), bui=tc.get("bui", 1.0))
        tg = sum(len(o.data.polygons) for o in vat)
        if xem:
            Path(xem).mkdir(parents=True, exist_ok=True)
            for i, g in enumerate(tc.get("goc", ((-38, 12), (145, 16)))):
                nen.chup(Path(xem) / f"{ten}-{i}.jpg", vat, g, xa=tc.get("xa", .92))
        else:
            nu.xuat(p, None)
            tg_xa = nen.ban_nhe(p, **tc.get("nhe", {}))
            ghi_danh_muc([p], bool(tc.get("game")))
            print(f"    bản nhẹ {tg_xa} tam giác", flush=True)
        print(f"  {ten}: {tg} tam giác, {time.time() - t:.0f} giây", flush=True)


if __name__ == "__main__":
    main()
