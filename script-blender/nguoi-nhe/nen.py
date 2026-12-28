"""Bản nhẹ của nhân vật: giữ nguyên hình khối, đổi ảnh sang DXT (DDS) để card đọc thẳng, tốn khoảng 1/7 bộ nhớ; thêm chớp mắt, liếc mắt.
python nen.py <thư mục chứa .glb> [tên ...]      ra <thư mục>/_nhe/<tên>.glb, bỏ qua file đã mới hơn bản gốc."""
import io, json, struct, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import chan_toc, cu_dong
import numpy as np
from PIL import Image

LON = {"mau": 2048, "noi": 2048, "khac": 1024}  # cạnh lớn nhất theo loại ảnh


def khoi_nen(p, kieu, k, o=128):
    """Nén từng ô 128: bộ nén của Pillow tràn bộ nhớ với ảnh lớn. Khối 4x4 độc lập nên ghép lại không đổi kết quả."""
    w, h = p.size; ra = np.zeros((h // 4, w // 4, k), "u1")
    for y in range(0, h, o):
        for x in range(0, w, o):
            m = p.crop((x, y, min(w, x + o), min(h, y + o))); b = io.BytesIO(); m.save(b, "DDS", pixel_format=kieu)
            ra[y // 4:(y + m.size[1]) // 4, x // 4:(x + m.size[0]) // 4] = np.frombuffer(b.getvalue()[128:], "u1").reshape(m.size[1] // 4, m.size[0] // 4, k)
    return ra.tobytes()


def dds(im, trong):
    """Đủ các mức nhỏ dần. DXT1 khi không trong suốt, DXT5 khi có."""
    kieu, khoi = ("DXT5", 16) if trong else ("DXT1", 8); im = im.convert("RGBA" if trong else "RGB"); w0, h0 = im.size; ra, w, h, n = [], w0, h0, 0
    while True:
        m = im if n == 0 else im.resize((w, h), Image.LANCZOS)
        c = ((w + 3) // 4 * 4, (h + 3) // 4 * 4)  # lấp mép cho tròn khối 4x4
        p = Image.fromarray(np.pad(np.asarray(m), ((0, c[1] - h), (0, c[0] - w), (0, 0)), "edge"))
        ra.append(khoi_nen(p, kieu, khoi)); n += 1
        if w == h == 1: break
        w, h = max(1, w // 2), max(1, h // 2)
    dau = struct.pack("<4s7I44x", b"DDS ", 124, 0xA1007, h0, w0, len(ra[0]), 0, n) + struct.pack("<2I4s5I", 32, 4, kieu.encode(), 0, 0, 0, 0, 0) + struct.pack("<4I4x", 0x401008, 0, 0, 0)
    assert len(dau) == 128, len(dau); return dau + b"".join(ra)


HO_NGOI = {"nhat-kis", "thanh-tuan"}  # hở da đầu ở đầu đường ngôi
BUOC = {"thu-trang", "truc-linh", "nhu-ngoc"}  # tóc buộc: chân lọn lộ ra ở thái dương, cần so le nhiều hơn


def sua_toc(soi, nen, so_le):
    """Lọn tóc: bớt tương phản giữa các sợi, chân lọn so le thay vì cắt ngang. Khối tóc nền: cùng tông với lọn, khỏi lộ mảng đen."""
    a = np.asarray(soi.convert("RGBA")).astype("f4"); h, w = a.shape[:2]; d = a[..., 3:] / 255; tb = (a[..., :3] * d).sum(1, keepdims=True) / np.maximum(d.sum(1, keepdims=True), 1)
    tb = tb + (tb.mean(0, keepdims=True) - tb) * .15; a[..., :3] = tb + (a[..., :3] - tb) * .55
    r = np.random.default_rng(5); c = np.repeat(r.uniform(0, so_le, w // 3 + 1), 3)[:w] * r.uniform(.6, 1, w); y = np.linspace(0, 1, h)[:, None]; a[..., 3] *= np.clip((y - c[None]) / .035, 0, 1)
    b = np.asarray(nen.convert("RGBA")).astype("f4"); q = b[..., 3] > 128; g = tb[int(h * .1):int(h * .5)].mean((0, 1)); m = b[q][:, :3].mean(0); l = b[..., :3].mean(2, keepdims=True) / max(m.mean(), 1); b[..., :3] = g * .88 * np.clip(l, .55, 1.5)
    return [Image.fromarray(np.clip(x, 0, 255).astype("u1")) for x in (a, b)]


def mot(f):
    b = f.read_bytes(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); B, mat = cu_dong.them(j, b[28 + n:]); vai, trong = {}, set(); B, chan = chan_toc.them(j, B, f.stem in HO_NGOI); mat += f', {chan}' if chan else ''
    for m in j["materials"]:
        p = m.get("pbrMetallicRoughness", {})
        for k, o in (("mau", p.get("baseColorTexture")), ("khac", p.get("metallicRoughnessTexture")), ("noi", m.get("normalTexture")), ("khac", m.get("occlusionTexture")), ("mau", m.get("emissiveTexture"))):
            if o: i = j["textures"][o["index"]]["source"]; vai.setdefault(i, k); trong |= {i} if k == "mau" and m.get("alphaMode", "OPAQUE") != "OPAQUE" else set()
    co_mu = any(m["name"] == "Mu toc" for m in j["materials"])
    for m in j["materials"]:  # ba tên cũ của cùng một thứ
        g, *q = m["name"].split("."); m["name"] = {"Lon toc": "Soi", "Mu toc": "Toc", "Vo toc": "Toc"}.get(g, m["name"])
    toc = {m["name"].split(".")[0]: j["textures"][m["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"] for m in j["materials"] if m["name"].split(".")[0] in ("Soi", "Toc") and "baseColorTexture" in m.get("pbrMetallicRoughness", {})}; moi = {}
    if len(toc) == 2:
        k = [toc["Soi"], toc["Toc"]]; v = [j["bufferViews"][j["images"][i]["bufferView"]] for i in k]; moi = dict(zip(k, sua_toc(*[Image.open(io.BytesIO(B[x.get("byteOffset", 0):][:x["byteLength"]])) for x in v], .13 if co_mu or f.stem in BUOC else .04)))
    bv = {im["bufferView"]: i for i, im in enumerate(j["images"])}; ra, vi = bytearray(), 0
    for i, v in enumerate(j["bufferViews"]):
        d = B[v.get("byteOffset", 0):][:v["byteLength"]]
        if i in bv:
            k = bv[i]; im = moi.get(k) or Image.open(io.BytesIO(d)); L = LON[vai.get(k, "khac")]
            if max(im.size) > L: im = im.resize([x * L // max(im.size) for x in im.size], Image.LANCZOS)
            if any(x % 4 for x in im.size): im = im.resize([max(4, x // 4 * 4) for x in im.size], Image.LANCZOS)
            d = dds(im, k in trong); j["images"][k]["mimeType"] = "image/vnd-ms.dds"; vi += len(d)
        while len(ra) % 4: ra.append(0)
        v["byteOffset"], v["byteLength"] = len(ra), len(d); ra += d
    while len(ra) % 4: ra.append(0)
    j["buffers"] = [{"byteLength": len(ra)}]; j["extensionsUsed"] = sorted({*j.get("extensionsUsed", []), "BLENDERAI_dds"}); j["extensionsRequired"] = sorted({*j.get("extensionsRequired", []), "BLENDERAI_dds"})
    t = json.dumps(j, ensure_ascii=False).encode(); t += b" " * (-len(t) % 4); r = f.parent / "_nhe" / f.name; r.parent.mkdir(exist_ok=True); tam = r.with_suffix(".tam")
    tam.write_bytes(struct.pack("<III", 0x46546C67, 2, 28 + len(t) + len(ra)) + struct.pack("<II", len(t), 0x4E4F534A) + t + struct.pack("<II", len(ra), 0x004E4942) + ra); tam.replace(r)
    return f"{f.stem}: ảnh trên card {vi / 1e6:.0f} MB, file {r.stat().st_size / 1e6:.1f} MB, {mat}"


if __name__ == "__main__":
    g = Path(sys.argv[1]); ten = set(sys.argv[2:])
    ds = [f for f in sorted(g.glob("*.glb")) if (f.stem in ten if ten else not (g / f"{f.stem}-moi.glb").exists())]
    ds = [f for f in ds if not (r := g / "_nhe" / f.name).exists() or r.stat().st_mtime < max(x.stat().st_mtime for x in (f, Path(__file__), Path(cu_dong.__file__), Path(chan_toc.__file__)))]
    with ProcessPoolExecutor(3) as p:
        for s in p.map(mot, ds): print(s, flush=True)
    print(len(ds), "người")
