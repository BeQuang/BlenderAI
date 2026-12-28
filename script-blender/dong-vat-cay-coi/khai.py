"""Ghi mô hình mới vào danh-muc.json."""
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import kho  # noqa: E402


def khai(bo, ten, cho):
    """Ghi mô hình mới vào danh-muc.json đúng loại. Có khoá, để vài script chạy cùng lúc không ghi đè nhau."""
    khoa = kho.GOC / "_danh-muc.khoa"
    for _ in range(400):
        try:
            os.close(os.open(khoa, os.O_CREAT | os.O_EXCL))
            break
        except FileExistsError:
            time.sleep(.05)
    try:
        d = kho.doc_danh_muc()
        ds = d["bo"].setdefault(bo, [])
        p = f"{cho}/{ten}"
        if p not in ds:
            ds[:] = sorted([q for q in ds if q.rsplit("/", 1)[-1] != ten] + [p])
            kho.ghi_danh_muc(d)
    finally:
        khoa.unlink(missing_ok=True)
    return p
